# Práctica 2. Adaptación de la agenda a MySQL/MariaDB con PDO

## 1. Título

**Adaptación de la agenda de contactos de PHP y SQLite a MySQL/MariaDB mediante PDO**

## 2. Sentido de la práctica

Esta práctica continúa la práctica 1. Vas a adaptar la agenda que ya funciona con SQLite para que utilice el servidor de base de datos del entorno web de la UT1.

**Aunque hablamos de MySQL, ese entorno utiliza MariaDB 11, no una imagen de MySQL. No obstante, nos referiremos al servidor MySQL para simplificar.** Para esta práctica se mantienen el controlador PDO MySQL (`mysql:`) y la sintaxis SQL de la adaptación, ya que son compatibles con este servidor MariaDB.

La idea es modificar lo mínimo de la aplicación:

- sustituir la conexión al fichero SQLite por una conexión al servidor MySQL;
- adaptar la creación de la tabla a la sintaxis de MySQL;
- comprobar que las mismas operaciones CRUD siguen funcionando.

**No debes crear otra aplicación agenda desde cero.** Parte de los ficheros de la práctica 1 y conserva sus formularios, validaciones y organización.

PDO mantiene una forma común de trabajar con la conexión y las consultas, pero no convierte automáticamente el SQL de un SGBD a otro.

## 3. Objetivos

Al finalizar la práctica deberías ser capaz de:

- conectar PHP con MySQL usando PDO y el controlador PDO MySQL;
- identificar servidor, puerto, base de datos, usuario y contraseña de la conexión;
- configurar esos valores mediante variables de entorno, sin escribir sus valores de despliegue en `database.php`;
- crear la tabla principal desde PHP con sintaxis válida para MySQL;
- reutilizar las operaciones de alta, consulta, modificación y borrado de la práctica 1;
- mantener las validaciones, las consultas preparadas y el escape de la salida HTML;
- explicar qué cambia y qué se conserva al sustituir SQLite por MySQL.

## 4. Contexto funcional

Vas a adaptar la misma agenda web de la práctica 1.

Cada contacto conservará los mismos campos:

- nombre;
- email;
- teléfono.

El funcionamiento para el usuario será el mismo. Cambiará dónde se almacenan los datos: pasarán de un fichero SQLite a una base de datos gestionada por un servidor MySQL.

**No se exige trasladar los contactos que ya había en SQLite.** Puedes empezar con la base de datos MySQL vacía y crear contactos de prueba.

## 5. Estructura sugerida

Deberás crear una nueva rama para esta práctica.

Copia tu carpeta de la práctica anterior `ut3-agenda/` y cambia su nombre a `ut3-agenda-mysql/`. Si hubiese alguna otra carpeta dentro de UT3 la puedes eliminar. Las dos prácticas de esta UT residirán en: `ut3-agenda/` y  `ut3-agenda-mysql/`.

Estructura de trabajo (misma que en la anterior práctica):

```text
ut3-agenda-mysql/
├── compose.yml
├── .env.example
├── .env                 # configuración local; no se entrega
├── .gitignore
├── php/
│   └── Dockerfile
├── nginx/
│   └── default.conf
├── sql/
│   └── init.sql
└── app/
    ├── index.php        # comprobación de la UT1
    └── agenda/
        ├── config/
        │   └── database.php
        ├── public/
        │   ├── index.php
        │   ├── crear.php
        │   ├── editar.php
        │   └── borrar.php
        └── README.md
```

Dentro del repositorio privado del módulo, entrega esta práctica en `unidades/UT3/`.

**El único `.env` se sitúa junto a `compose.yml`. 

No necesitas cambiar `compose.yml`, `php/Dockerfile`, `nginx/default.conf` ni `sql/init.sql`: ya proporcionan los servicios, el controlador y la conexión necesarios.

Los datos de la agenda se guardarán en el volumen `db_data` del servidor MariaDB. La agenda MySQL/MariaDB no utiliza `agenda.sqlite` ni una carpeta `data/` propia.

## 6. Requisitos obligatorios

### 6.1. Conexión con MySQL mediante PDO

Mantén la función de conexión de `config/database.php` y adapta únicamente su configuración al entorno de la UT1.

| Parámetro | Valor en este entorno |
| --- | --- |
| Controlador PDO | `mysql:` |
| Host visto desde PHP | `db` |
| Puerto interno | `3306` |
| Base de datos | La indicada en `DB_NAME`; `ut1db` en el ejemplo de la UT1 |
| Usuario y contraseña | `DB_USER` y `DB_PASSWORD` del `.env` del entorno |
| Juego de caracteres de conexión | `utf8mb4` |

Lee `DB_HOST`, `DB_NAME`, `DB_USER` y `DB_PASSWORD` mediante `getenv()`. Conserva `DB_PORT` como lectura opcional y `3306` como puerto por defecto: el Compose original no define `DB_PORT` y no hace falta añadirla.

No utilices `DB_DATABASE`: el nombre que ya emplea la UT1 es `DB_NAME`.

El Compose obtiene los valores del `.env` de su carpeta y los pasa a PHP mediante el bloque `environment` existente. **No añadas `env_file` ni otro `.env` a la aplicación.**

En una inicialización nueva, el servicio `db` prepara la base de datos y el usuario con las variables `MARIADB_*` que ya están configuradas. Si reutilizas un volumen inicializado, conserva las credenciales de ese entorno: editar `.env` no cambia automáticamente los usuarios ni las bases de datos que ya existen en el volumen.

No necesitas crear una base de datos `agenda` ni un usuario nuevo para esta práctica.

### 6.2. Creación de tabla desde PHP

Mantén la creación de `contactos` desde `public/index.php` mediante `CREATE TABLE IF NOT EXISTS ...`.

Adapta el autoincremento: SQLite utiliza `AUTOINCREMENT` y MySQL utiliza `AUTO_INCREMENT`.

Crear previamente la base de datos no sustituye este requisito: **la tabla debe seguir creándose desde PHP**.

### 6.3. Operaciones CRUD completas

Comprueba que la aplicación sigue permitiendo:

- crear un contacto (`crear.php`);
- listar contactos (`index.php`);
- editar un contacto (`editar.php`);
- borrar un contacto (`borrar.php`).

El borrado debe realizarse con un formulario POST que envíe el `id` en un campo oculto. `borrar.php` debe rechazar los demás métodos con una respuesta HTTP 405, sin ejecutar el borrado.

Reutiliza las consultas de la práctica 1. No cambies las que ya son compatibles con MySQL.

### 6.4. Validación en servidor

Conserva las validaciones de la práctica 1 y comprueba que siguen funcionando:

- nombre obligatorio;
- email obligatorio y válido;
- teléfono opcional.

Si ya habías limitado la longitud del teléfono, conserva también esa validación. No se pide añadir nuevas validaciones por el cambio de SGBD.

### 6.5. Consultas preparadas

Mantén el uso de `prepare()` y `execute()` en las operaciones con datos variables.

No sustituyas PDO por otra API ni concatentes los datos del formulario dentro del SQL.

### 6.6. Salida escapada

Mantén `htmlspecialchars()` o equivalente al mostrar los datos en HTML.

## 7. Modelo de datos mínimo

Tabla: `contactos`

| Campo | Tipo orientativo | Restricciones |
|---|---|---|
| id | INTEGER | Clave primaria, AUTO_INCREMENT |
| nombre | TEXT | Obligatorio |
| email | TEXT | Obligatorio |
| telefono | TEXT | Opcional |

Para realizar la adaptación mínima puedes mantener los campos `TEXT` de la práctica 1. No es necesario sustituirlos por `VARCHAR`.

## 8. Fases de trabajo

## Fase 1. Preparar el proyecto

1. Crea la rama y copia tu carpeta de la práctica anterior `ut3-agenda/` y cambia su nombre a `ut3-agenda-mysql/`.
2. Entra con la terminal en tu carpeta `ut3-agenda-mysql/`, donde está `compose.yml`.
3. Si ya tienes un `.env` de la UT1, consérvalo. Solo si no existe, créalo con `cp .env.example .env`.
4. Comprueba sus valores. El ejemplo de la UT1 contiene:

```dotenv
DB_NAME=ut1db
DB_USER=ut1user
DB_PASSWORD=ut1pass
DB_ROOT_PASSWORD=rootpass
DB_HOST=db
```

Son credenciales de laboratorio. Usa las de tu entorno si ya lo habías inicializado con otras.

5. Añade `.env` al `.gitignore` de `ut3-agenda-mysql/`. Si ya estaba versionado, añadirlo a `.gitignore` no lo retira del seguimiento.
6. Arranca el entorno desde esa carpeta:

```bash
docker compose up -d --build
docker compose ps
```

7. Comprueba el controlador de PHP:

```bash
docker compose exec php php -r 'print_r(PDO::getAvailableDrivers());'
```

Debe aparecer `mysql`, ya que `php/Dockerfile` ya lo instala con `docker-php-ext-install pdo_mysql`.

8. Abre `http://localhost:8080/` y comprueba la página original de la UT1. Debe indicar que PHP y la conexión funcionan. En una inicialización nueva, la tabla `prueba` contiene el registro inicial; si reutilizas datos, no tiene por qué conservar exactamente un registro.

**Reutiliza la carpeta y el proyecto Compose que ya utilizabas.** Si arrancas una copia con otro nombre de proyecto, puedes estar creando otro volumen en lugar de recuperar los datos anteriores.

Dentro de la red Docker se conecta a `db:3306`. Desde un cliente instalado en tu equipo se usa `127.0.0.1:3307`. No uses `3307` para la conexión desde el contenedor PHP.

En el primer arranque, MariaDB puede tardar unos segundos en inicializarse. Si la página aún indica conexión KO, consulta `docker compose logs db`, espera a que el servidor esté preparado y vuelve a solicitar la página.

## Fase 2. Crear la conexión

Modifica `app/agenda-mysql/config/database.php`:

1. sustituye la ruta del fichero SQLite por la lectura de `DB_HOST`, `DB_NAME`, `DB_USER` y `DB_PASSWORD` con `getenv()`;
2. utiliza `getenv('DB_PORT') ?: '3306'` para el puerto opcional;
3. comprueba que los parámetros obligatorios estén definidos, sin introducir una contraseña alternativa en el código;
4. utiliza un DSN con el formato `mysql:host=...;port=...;dbname=...;charset=utf8mb4`;
5. pasa el usuario y la contraseña obtenidos del entorno al constructor de PDO.

El servicio `php` del Compose ya contiene este bloque, que **no tienes que añadir ni duplicar**:

```yaml
environment:
    DB_HOST: ${DB_HOST}
    DB_NAME: ${DB_NAME}
    DB_USER: ${DB_USER}
    DB_PASSWORD: ${DB_PASSWORD}
```

PHP no lee directamente `.env`: Compose sustituye esas referencias con los valores de configuración y los introduce en el contenedor. Después PHP los obtiene con `getenv()`.

`DB_ROOT_PASSWORD` solo se utiliza para configurar el administrador de MariaDB; no debe usarse en la aplicación ni pasarse al servicio PHP.

Si has cambiado las variables que recibe PHP, recrea ese servicio desde `ut3-agenda-mysql/`:

```bash
docker compose up -d --force-recreate php
```

Esto no cambia las credenciales ya guardadas en MariaDB. No borres el volumen para intentar resolver una discrepancia.

Conserva estas opciones:

- `PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION`
- `PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC`

## Fase 3. Crear la tabla

Modifica la sentencia `CREATE TABLE IF NOT EXISTS` de `index.php` para utilizar `AUTO_INCREMENT`.

Abre primero `http://localhost:8080/agenda-mysql/public/index.php` para que PHP cree la tabla `contactos` en la base de datos configurada por `DB_NAME`.

La URL incluye `public/` porque Nginx publica `app/` como `/var/www/html`. No es necesario modificar su configuración.

La tabla `prueba` del entorno y la tabla `contactos` de la agenda son diferentes y conviven en la misma base de datos. No modifiques `sql/init.sql` para crear `contactos`: esa tabla debe seguir creándola PHP.

No crees manualmente la tabla como sustituto de este paso.

## Fase 4. Listado principal

Comprueba en `index.php`:

- que puede mostrar el listado vacío sin errores;
- que se mantiene el enlace a “Nuevo contacto”;
- que aparecen los contactos creados en MySQL;
- que se mantienen las acciones de editar y borrar.

## Fase 5. Alta de contacto

En `crear.php` conserva el flujo de la práctica 1:

1. muestra el formulario;
2. recibe los datos mediante POST;
3. valida;
4. inserta en la base de datos con una consulta preparada;
5. redirige al listado de contactos (`index.php`).

Crea al menos dos contactos y comprueba que MySQL genera sus identificadores. Incluye un nombre con tilde o ñ para comprobar la codificación.

## Fase 6. Edición

En `editar.php` comprueba que:

1. se recibe el `id` del contacto que se quiere modificar;
2. se carga el registro de MySQL;
3. se muestra el formulario con los datos actuales;
4. se validan los cambios recibidos por POST;
5. se ejecuta el mismo `UPDATE` y se conserva el cambio.

Comprueba también que se mantiene el tratamiento de un contacto inexistente que ya tenía tu solución.

## Fase 7. Borrado

En `borrar.php` comprueba que:

1. se comprueba que la petición es POST;
2. se recibe el `id` por `$_POST` desde el campo oculto del formulario;
3. el `DELETE` elimina el contacto en MySQL;
4. se vuelve al listado (`index.php`).

Comprueba también que abrir `borrar.php?id=...` mediante GET devuelve HTTP 405 y no elimina el contacto. Es decir, se conserva el mismo flujo de borrado por POST de la práctica 1.

## 9. Evidencias a entregar

Entrega la práctica dentro de tu repositorio privado del módulo, en `unidades/UT3/ut3-agenda-mysql/`, y deja accesible:

- código fuente adaptado;
- captura del listado con varios registros;
- captura de un alta correcta;
- captura o breve explicación de una validación fallida;
- **evidencia de que la tabla y los registros están en MySQL**;
- `README.md` indicando:
  - cómo ejecutar el proyecto y preparar la base de datos;
  - dónde se configura la conexión y cómo se proporcionan las variables de entorno;
  - cómo se crea la tabla y qué campos tiene;
  - qué validaciones se conservan;
  - qué archivos y líneas has cambiado respecto a la práctica 1;
- la configuración reutilizada de la UT1: `compose.yml`, `php/Dockerfile`, `nginx/default.conf`, `sql/init.sql` y el `.env.example` de su raíz, junto a las instrucciones de arranque.

Entrega `.env.example`, pero no el `.env` con tu configuración local. Utiliza credenciales de práctica. No incluyas contraseñas de otros servicios.

No es necesario entregar una interfaz sofisticada. Lo importante es la adaptación y la implantación.

## 10. Errores típicos que debes evitar

- mantener el DSN `sqlite:` en la versión MySQL;
- confundir la base de datos `ut1db` (o la indicada en `DB_NAME`) con la tabla `contactos`;
- intentar conectar antes de crear la base de datos;
- disponer de PDO pero no de `pdo_mysql`;
- utilizar un host, puerto, usuario o contraseña incorrectos;
- escribir las credenciales directamente en `database.php` o subir el `.env` local al repositorio;
- colocar `.env` dentro de `app/` o crear otro `.env` dentro de la agenda;
- añadir `env_file` innecesariamente o confundir `DB_NAME` con `DB_DATABASE`;
- usar el puerto publicado `3307` en la conexión entre PHP y `db`;
- cambiar las credenciales en `.env` esperando que se actualicen las cuentas ya creadas en MariaDB;
- ejecutar `docker compose down -v` y perder los datos del volumen;
- borrar mediante GET o comprobar el método después de ejecutar el `DELETE`;
- usar `localhost` para llegar a otro contenedor;
- mantener `AUTOINCREMENT` en el SQL de MySQL;
- crear la tabla únicamente desde Adminer o phpMyAdmin;
- rehacer los formularios y las consultas CRUD sin necesidad;
- perder las validaciones o el escape HTML al copiar el proyecto;
- pensar que los contactos de SQLite se trasladan automáticamente a MySQL.

## 11. Pistas útiles

### Pista 1

Empieza por comparar `database.php` e `index.php` con la práctica 1: son los puntos que dependen directamente del cambio de SGBD.

### Pista 2

Haz primero que funcione el listado vacío y que se cree la tabla.

### Pista 3

Después prueba alta, edición y borrado. Si sus consultas ya son compatibles, no necesitas reescribirlas.

### Pista 4

Distingue los errores de conexión de los errores SQL. Por ejemplo, “could not find driver” apunta al controlador de PHP; un error sobre `AUTOINCREMENT` apunta a la sintaxis de creación de la tabla.

## 12. Ampliaciones opcionales

Si terminas pronto, realiza una o varias de estas comprobaciones o mejoras:

- añadir un buscador por nombre;
- ordenar por nombre;
- mostrar un mensaje de confirmación tras alta, edición o borrado;
- añadir el campo `notas`;
- evitar emails duplicados;
- comparar los tipos `TEXT` y `VARCHAR` y justificar una posible elección.

Estas ampliaciones no forman parte de la migración mínima.

## 13. Qué se está evaluando realmente

La práctica permite observar aspectos del RA6:

- identificación e integración de MySQL en el entorno;
- conexión desde PHP mediante PDO;
- adaptación de la creación de la tabla;
- consulta y actualización de información;
- mantenimiento de consultas preparadas y salida escapada;
- verificación y explicación de los cambios.

Se valora reutilizar el trabajo anterior y comprender qué partes dependen del SGBD.

## 14. Checklist del alumno antes de entregar

- [ ] He partido de los archivos de la práctica 1.
- [ ] He reutilizado los servicios `nginx`, `php` y `db` de la UT1, con MariaDB y la base de datos existente.
- [ ] PHP tiene disponible el controlador PDO MySQL.
- [ ] La conexión usa `mysql:` y `utf8mb4`.
- [ ] Los parámetros se leen del entorno con `getenv()`.
- [ ] He usado el `.env` situado junto a `compose.yml` y las variables `DB_HOST`, `DB_NAME`, `DB_USER` y `DB_PASSWORD` que ya recibe PHP.
- [ ] He entregado el `.env.example` del entorno y he excluido `.env` de Git.
- [ ] La tabla se crea desde PHP y utiliza `AUTO_INCREMENT`.
- [ ] Puedo insertar un contacto.
- [ ] Puedo listar contactos.
- [ ] Puedo editar un contacto.
- [ ] Puedo borrar un contacto mediante POST y se rechaza el borrado por GET.
- [ ] Se conservan las validaciones y las consultas preparadas.
- [ ] Se conserva el escape de la salida HTML.
- [ ] He documentado la ejecución y los cambios en `README.md`.
- [ ] He subido la práctica a mi repositorio privado.
- [ ] Sé explicar qué aporta PDO y qué he tenido que adaptar a MySQL.

## 15. Cierre de la práctica

Antes de darla por finalizada, responde en tu README a estas dos preguntas:

1. ¿Qué diferencias hay entre conectar con el fichero SQLite y conectar con el servidor MySQL?
2. ¿Qué archivos has cambiado y por qué los formularios y las consultas CRUD se han podido reutilizar?
