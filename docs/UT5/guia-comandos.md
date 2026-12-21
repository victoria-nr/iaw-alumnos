# UT5. Guía de comandos


Todos los comandos `lab.py` se ejecutan dentro de `departamento-web`. Los comandos Git de modificación se ejecutan en `departamento-web/proyecto`. El ayudante utiliza el nombre de proyecto `iaw_departamento`; no mezcles sus comandos con un `docker compose up` sin `-p`, porque crearía otro proyecto.


| Necesidad | Comando |
|---|---|
| Importar CSV preparado | `python3 lab.py wp eval-file /lab/scripts/importar-csv.php` |
| Exportar CSV | `python3 lab.py wp eval-file /lab/scripts/exportar-csv.php > salidas/avisos.csv` |
| Retirar solo tres avisos ficticios | `python3 lab.py wp eval-file /lab/scripts/limpiar-avisos.php` |
| Instalar importador WXR | `python3 lab.py wp plugin install wordpress-importer --activate` |
| Exportar WXR | `python3 lab.py wp export --post_type=post --post_status=publish --stdout > salidas/avisos.xml` |
| Importar WXR | `python3 lab.py wp import /lab/salidas/avisos.xml --authors=skip` |
| Copia completa de WordPress | `python3 lab.py copia` |
| Restaurar última copia en 8082 | `python3 lab.py restaurar` |
| Informe de accesos | `python3 lab.py informe` |
| Versiones efectivas | `python3 lab.py wp eval-file /lab/scripts/fijar-version.php` |

Crea primero `salidas` con `mkdir -p salidas`. `/lab` dentro del contenedor corresponde a `departamento-web` en el equipo. La redirección `>` guarda en el equipo la salida del comando.

RSS en navegador: `http://localhost:8080/?feed=rss2`. Consumo desde DokuWiki: `{{rss>http://wordpress/?feed=rss2 3}}`.

La copia incluye SQL y archivos de WordPress; no la wiki ni Forgejo. Recuperación independiente: proyecto distinto, volúmenes distintos y puerto 8082. Después de revisar, `python3 lab.py limpiar-recuperacion --confirmar` elimina solamente esa recuperación.
