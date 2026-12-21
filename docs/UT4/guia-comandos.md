# UT4. Guía de comandos


Todos los comandos `lab.py` se ejecutan dentro de `departamento-web`. Los comandos Git de modificación se ejecutan en `departamento-web/proyecto`. El ayudante utiliza el nombre de proyecto `iaw_departamento`; no mezcles sus comandos con un `docker compose up` sin `-p`, porque crearía otro proyecto.


| Necesidad | Comando |
|---|---|
| Crear claves locales una sola vez | `python3 lab.py iniciar` |
| Arrancar todo el escenario | `python3 lab.py arrancar` |
| Ver estado | `python3 lab.py estado` |
| Detener conservando datos | `python3 lab.py parar` |
| Ver logs WordPress | `docker compose -p iaw_departamento logs --tail=40 wordpress` |
| Ver archivos a confirmar | `git status` |
| Revisar cambios | `git diff` |
| Preparar archivo | `git add README.md` |
| Confirmar | `git commit -m "Documenta el portal"` |
| Enviar solicitando credenciales | `git -c credential.helper= push` |
| Ver últimos commits | `git log --oneline -5` |

`127.0.0.1:8080:80`: puerto 8080 del equipo hacia 80 del contenedor. `db:3306`: dirección de MariaDB desde WordPress. `http://localhost:3000/departamento/portal.git`: repositorio del laboratorio local, sin contraseñas en la URL.

Un commit es local. Un push lo envía al remoto. Un volumen conserva datos; una imagen contiene software de partida. `.env` no se añade a Git.
