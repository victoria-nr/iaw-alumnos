# Departamento web — laboratorio UT4, UT5 y UT6

Requisitos: Docker con Compose v2, Git y Python 3.9 o posterior. En Windows, trabajar dentro de WSL2. Terminal situada en esta carpeta; no en su carpeta superior.

1. `python3 lab.py iniciar`: crea dos contraseñas aleatorias locales en `.env`.
2. `python3 lab.py arrancar`: arranca WordPress, MariaDB, DokuWiki y Forgejo.
3. WordPress: <http://localhost:8080>; DokuWiki: <http://localhost:8081/install.php>; Forgejo: <http://localhost:3000>.
4. Completa los asistentes según la práctica UT4. Elige credenciales propias ficticias, sin reutilizar claves personales.
5. `python3 lab.py estado` comprueba contenedores.
6. `python3 lab.py parar` los detiene conservando datos.

Los puertos se limitan al propio equipo. En una máquina remota se necesita un túnel hacia esos puertos; localhost en el navegador es el equipo donde se ejecuta el navegador. El laboratorio no configura TLS ni exposición a Internet.

`lab.py` no sustituye los conceptos de Docker: concentra los comandos repetidos, genera contraseñas y protege la recuperación para que puedas centrarte en el CMS. Las prácticas explican los pasos que realiza.

## Archivos y datos

- `compose.yml`: servicios, puertos y volúmenes. No contiene contraseñas.
- `.env`: contraseñas locales, nunca se entrega ni se añade a Git.
- `images.lock.env`: referencias de imágenes por digest, generado por la profesora durante el pilotaje. Puede distribuirse, no contiene secretos.
- `datos/`: tres avisos ficticios. `scripts/`: importación, exportación y prueba.
- `proyecto/`: única carpeta que se versiona en Forgejo.
- `copias/`: copia privada de WordPress. `salidas/`: informes locales.
- Volúmenes Docker: contenido persistente. Parar un contenedor no los borra.

## Copia y recuperación

`python3 lab.py copia` para WordPress, exporta SQL y comprime sus archivos, calcula SHA-256 y vuelve a iniciarlo incluso si la copia falla. No incluye DokuWiki ni Forgejo. Copias y `.env` son privados.

`python3 lab.py restaurar` verifica la última copia, crea un proyecto nuevo `iaw_recuperacion`, importa datos y cambia las URL a <http://localhost:8082>. Se niega a sobrescribir una recuperación existente. Requiere conservar las mismas claves locales y las imágenes del laboratorio. La recuperación completa de un servidor fuera de este laboratorio exigiría además conservar configuración, secretos y versiones de forma segura.

Tras comprobar la recuperación: `python3 lab.py limpiar-recuperacion --confirmar` elimina exclusivamente sus contenedores y volúmenes. Nunca ejecutes `down -v` sobre el proyecto original.

## Imágenes y pilotaje

Se usan etiquetas oficiales de WordPress PHP 8.3, WP-CLI PHP 8.3, MariaDB 11.4, DokuWiki stable y Forgejo 15.0.12. Las etiquetas móviles pueden cambiar. Antes de clase, la profesora ejecuta `python3 lab.py fijar-imagenes`, comprueba el laboratorio y distribuye `images.lock.env`. El ayudante lo incorpora automáticamente. No se han incluido imágenes de cientos de MB en este ZIP.
