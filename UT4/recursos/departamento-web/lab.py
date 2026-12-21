#!/usr/bin/env python3
"""Ayudante de laboratorio. Python 3.9+, Docker Compose v2; sin librerías externas."""
import argparse, collections, datetime, hashlib, json, os, re, secrets, subprocess, sys, time
from pathlib import Path
BASE = Path(__file__).resolve().parent
MAIN = 'iaw_departamento'
REC = 'iaw_recuperacion'

def call(args, **kw):
    return subprocess.run(args, check=True, cwd=BASE, **kw)

def dc(args, project=MAIN, **kw):
    command = ['docker', 'compose', '-p', project, '--env-file', str(BASE/'.env')]
    if (BASE/'images.lock.env').exists():
        command += ['--env-file', str(BASE/'images.lock.env')]
    command += ['-f', str(BASE/'compose.yml')]
    env = os.environ.copy()
    if project == REC:
        env['WP_PORT'] = '8082'
    return call(command + args, env=env, **kw)

def wp(args, project=MAIN, **kw):
    return dc(['run', '--rm', '-T', 'cli'] + args, project, **kw)

def init():
    p = BASE/'.env'
    if not p.exists():
        fd = os.open(p, os.O_WRONLY|os.O_CREAT|os.O_EXCL, 0o600)
        with os.fdopen(fd, 'w') as f:
            f.write('DB_PASSWORD='+secrets.token_hex(18)+'\nDB_ROOT_PASSWORD='+secrets.token_hex(18)+'\nWP_PORT=8080\n')
    print('Configuración local lista. No incluir .env ni copias en la entrega.')

def check_backup(folder):
    meta = json.loads((folder/'copia.json').read_text())
    if meta.get('proyecto') != MAIN or meta.get('formato') != 1:
        raise ValueError('Copia de otro proyecto o formato no reconocido')
    for name in ('wordpress.sql','wordpress.tar.gz'):
        if hashlib.sha256((folder/name).read_bytes()).hexdigest() != meta['sha256'][name]:
            raise ValueError('Integridad incorrecta: '+name)
    return meta

def backup():
    stamp = datetime.datetime.now().strftime('%Y%m%d-%H%M%S-%f')
    target = BASE/'copias'/stamp
    target.mkdir(parents=True, mode=0o700)
    os.chmod(target, 0o700)
    # Solo WordPress: wiki y Forgejo no forman parte de esta copia.
    dc(['stop', 'wordpress'])
    try:
        with (target/'wordpress.sql').open('wb') as f:
            dc(['exec','-T','db','sh','-c',
                'exec mariadb-dump -uroot -p"$MARIADB_ROOT_PASSWORD" --single-transaction --routines --triggers wordpress'], stdout=f)
        with (target/'wordpress.tar.gz').open('wb') as f:
            dc(['run','--rm','-T','--no-deps','--user','0:0','--entrypoint','tar','cli',
                '-czf','-','-C','/var/www/html','.'], stdout=f)
    finally:
        dc(['start','wordpress'])
    meta={'formato':1,'proyecto':MAIN,'fecha':stamp,
          'alcance':'Base de datos y árbol completo de WordPress; sin wiki ni Forgejo',
          'sha256':{n:hashlib.sha256((target/n).read_bytes()).hexdigest() for n in ('wordpress.sql','wordpress.tar.gz')}}
    (target/'copia.json').write_text(json.dumps(meta,indent=2,ensure_ascii=False)+'\n')
    (BASE/'salidas').mkdir(exist_ok=True)
    (BASE/'salidas/ultima-copia.txt').write_text(str(target)+'\n')
    print('Copia terminada:',target)
    print('Conserva .env e imágenes usadas por separado: se necesitan para recuperar. No entregues los datos privados.')

def restore(folder):
    check_backup(folder)
    # Un nombre de proyecto distinto aísla redes/volúmenes; puerto distinto aísla HTTP.
    for resource in ('ps','volume'):
        cmd=['docker','ps','-aq'] if resource=='ps' else ['docker','volume','ls','-q']
        found=call(cmd+['--filter',f'label=com.docker.compose.project={REC}'],capture_output=True,text=True).stdout.strip()
        if found:
            raise ValueError('Ya existe iaw_recuperacion. No se sobrescribe. Usa primero limpiar-recuperacion si has terminado de revisarla.')
    dc(['up','-d','db'],REC)
    # Espera limitada al healthcheck; no confundir contenedor creado con BD lista.
    for _ in range(60):
        cid=dc(['ps','-q','db'],REC,capture_output=True,text=True).stdout.strip()
        health=call(['docker','inspect','--format','{{.State.Health.Status}}',cid],capture_output=True,text=True).stdout.strip()
        if health=='healthy':break
        time.sleep(2)
    else:raise RuntimeError('La base de datos de recuperación no está preparada')
    with (folder/'wordpress.sql').open('rb') as f:
        dc(['exec','-T','db','sh','-c','exec mariadb -uroot -p"$MARIADB_ROOT_PASSWORD" wordpress'],REC,stdin=f)
    with (folder/'wordpress.tar.gz').open('rb') as f:
        dc(['run','--rm','-T','--no-deps','--user','0:0','--entrypoint','tar','cli',
            '-xzf','-','-C','/var/www/html'],REC,stdin=f)
    wp(['search-replace','http://localhost:8080','http://localhost:8082','--all-tables-with-prefix','--skip-columns=guid'],REC)
    wp(['option','update','home','http://localhost:8082'],REC)
    wp(['option','update','siteurl','http://localhost:8082'],REC)
    dc(['up','-d','wordpress'],REC)
    print('Recuperación independiente: http://localhost:8082. El original sigue en 8080.')

def report():
    output=dc(['logs','--no-color','--no-log-prefix','wordpress'],capture_output=True,text=True).stdout
    codes=collections.Counter()
    # Solo líneas de acceso Apache; no contar mensajes de arranque como visitas.
    for line in output.splitlines():
        m=re.search(r'"(?:GET|POST|HEAD|PUT|DELETE|OPTIONS|PATCH) [^"\r\n]* HTTP/\d(?:\.\d)?" (\d{3}) ',line)
        if m:codes[m.group(1)]+=1
    text='# Informe de accesos HTTP\n\nPetición HTTP no equivale a persona ni a sesión. Periodo: logs conservados del contenedor actual.\n\n| Estado | Peticiones |\n|---|---:|\n'
    text+='\n'.join(f'| {k} | {v} |' for k,v in sorted(codes.items()))
    if not codes:text+='\n\nNo se han encontrado líneas de acceso: genera peticiones y comprueba los logs.\n'
    target=BASE/'salidas/accesos.md';target.parent.mkdir(exist_ok=True);target.write_text(text+'\n')
    print(text)

def freeze():
    dc(['--profile','completo','--profile','herramientas','pull'])
    config=json.loads(dc(['--profile','completo','--profile','herramientas','config','--format','json'],capture_output=True,text=True).stdout)
    keys={'db':'DB_IMAGE','wordpress':'WP_IMAGE','cli':'CLI_IMAGE','wiki':'WIKI_IMAGE','forgejo':'FORGEJO_IMAGE'}
    lines=[]
    for service,key in keys.items():
        img=config['services'][service]['image']
        item=json.loads(call(['docker','image','inspect',img],capture_output=True,text=True).stdout)[0]
        digests=item.get('RepoDigests',[])
        if not digests:raise ValueError('No hay digest para '+img)
        lines.append(key+'='+digests[0])
    (BASE/'images.lock.env').write_text('\n'.join(lines)+'\n')
    print('Imágenes fijadas en images.lock.env. Distribuir este archivo al grupo tras el pilotaje.')

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('accion',choices=['iniciar','arrancar','parar','estado','wp','copia','restaurar','informe','fijar-imagenes','limpiar-recuperacion'])
    p.add_argument('args',nargs=argparse.REMAINDER)
    a=p.parse_args()
    if a.accion=='iniciar':init();return
    if not (BASE/'.env').exists():raise ValueError('Primero: python3 lab.py iniciar')
    if a.accion=='arrancar':dc(['--profile','completo','up','-d']);return
    if a.accion=='parar':dc(['--profile','completo','stop']);return
    if a.accion=='estado':dc(['--profile','completo','ps']);return
    if a.accion=='wp':wp(a.args);return
    if a.accion=='copia':backup();return
    if a.accion=='restaurar':
        folder=Path(a.args[0]) if a.args else Path((BASE/'salidas/ultima-copia.txt').read_text().strip())
        restore(folder.resolve());return
    if a.accion=='informe':report();return
    if a.accion=='fijar-imagenes':freeze();return
    if a.accion=='limpiar-recuperacion':
        if a.args!=['--confirmar']:raise ValueError('Borra SOLO iaw_recuperacion. Repite con --confirmar si has terminado de comprobarla.')
        dc(['down','--volumes'],REC)

if __name__=='__main__':
    try:main()
    except (subprocess.CalledProcessError,ValueError,RuntimeError,FileNotFoundError,KeyError) as e:
        print('ERROR:',e,file=sys.stderr);sys.exit(1)
