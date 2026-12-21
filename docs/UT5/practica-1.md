# Práctica 1. Administrar usuarios, funciones y contenidos del portal

## Objetivo y tiempo

En UT4 dejaste el portal preparado para utilizarse. Ahora el departamento necesita repartir el trabajo de publicación, mostrar un aviso de estado e incorporar noticias que ya están preparadas en un archivo.

En esta práctica crearás una cuenta editora, instalarás un plugin y un tema, comprobarás dos recorridos de exportación e importación y mostrarás las novedades del portal desde la wiki.

Dispones de **3 horas**, incluidas la lectura guiada, las comprobaciones y las anotaciones. Esta práctica y la siguiente forman **una única entrega de UT5**. Continúa con el laboratorio de UT4: no vuelvas a instalar las aplicaciones ni borres sus datos.

## El encargo del departamento

| Necesidad | Qué prepararás | Qué debes demostrar |
|---|---|---|
| Delegar la publicación de noticias | Cuenta `editor` | Publica y no puede instalar plugins |
| Mostrar el estado de un servicio | Plugin y página de estado | El shortcode produce el mensaje esperado |
| Aplicar una presentación sencilla | Tema Departamento | Cambia la presentación y conserva el contenido |
| Incorporar y recuperar avisos | CSV y WXR | Los tres avisos se recuperan correctamente |
| Consultar novedades desde la documentación | Feed en DokuWiki | La wiki muestra publicaciones del portal |

No necesitas crear más contenido ni diseñar una web completa. Las pruebas deben permitir explicar qué función aporta cada componente.

## Qué está preparado y qué vas a hacer

El laboratorio ya incluye `datos/avisos.csv` y los scripts que importan, exportan y retiran los avisos de prueba. También dispone del servicio `cli`, que ejecuta WP-CLI usando los archivos y la base de datos del portal.

Se proporcionan esos programas para que puedas centrarte en **administrar e interpretar resultados**. No tendrás que escribir los importadores, modificar el Compose ni programar el plugin. Tu trabajo consiste en elegir y comprobar el rol, configurar la función del aviso, observar el efecto del tema y verificar que los datos circulan correctamente.

Descarga estos recursos y conserva los ZIP:

- [Plugin Aviso del departamento 1.0.0](recursos/aviso-departamento-1.0.0.zip): lo instalarás en esta práctica.
- [Plugin Aviso del departamento 1.1.0](recursos/aviso-departamento-1.1.0.zip): resérvalo para la actualización de la práctica 2.
- [Tema Departamento](recursos/tema-departamento.zip).
- [Plantilla de evidencias de UT5](recursos/plantilla-entrega-UT5.zip). Descomprímela y guarda `evidencias-UT5.md` junto a `compose.yml` en `unidades/UT4/practicas/departamento-web/`. Usarás el mismo archivo en ambas prácticas.

Continúa en la rama `ut4-ut6-departamento-web` de GitHub con el mismo laboratorio. Consulta la [metodología de trabajo de UT4, UT5 y UT6](../UT4/practica-1.md#como-trabajar-en-ut4-ut5-y-ut6).

Necesitas las credenciales de administración de WordPress y de edición de DokuWiki, Docker iniciado y conexión para descargar WordPress Importer. No necesitas una cuenta en WordPress.com.

Antes de comenzar, comprueba que puedes abrir el portal en <http://localhost:8080> y la wiki en <http://localhost:8081>. Si habías parado el laboratorio, ejecuta desde **`departamento-web`**:

```bash
python3 lab.py arrancar
python3 lab.py estado
```

Ejecuta los comandos del laboratorio en esa carpeta, donde está `lab.py`. Las preguntas de reflexión no generan otra entrega; te ayudan a completar las explicaciones de la plantilla.

## 1. Delegar la publicación mediante el rol Editor — 25 minutos

### 1.1. Crear la cuenta adecuada

Entra con la cuenta administradora de **WordPress** en <http://localhost:8080/wp-admin/>. Utiliza **Usuarios → Añadir nuevo** y prepara:

| Campo | Valor |
|---|---|
| Nombre de usuario | `editor` |
| Correo | Uno ficticio, como `editor@example.test` |
| Contraseña | Una contraseña local que conservarás para las pruebas |
| Perfil o rol | **Editor** |

Si aparece la opción de enviar una notificación al usuario, puedes desmarcarla: no utilizaremos correo real en el laboratorio. Si la cuenta ya existe porque repites la actividad, revisa su rol en lugar de crear otra.

La cuenta debe poder gestionar contenido, pero no administrar extensiones. No la conviertas en administradora para evitar una denegación: esa restricción forma parte del resultado buscado.

### 1.2. Probar lo permitido y lo denegado

1. Conserva la sesión administradora en la ventana normal y abre una ventana privada.
2. Inicia sesión en WordPress como `editor` y comprueba la identidad activa.
3. Desde **Entradas → Añadir nueva**, crea una entrada breve titulada «Prueba de edición». Publica y abre su enlace para comprobar que existe.
4. Comprueba que esa cuenta no dispone de la instalación de plugins. Para verificar también el acceso directo, abre en esa misma sesión <http://localhost:8080/wp-admin/plugin-install.php>.
5. Debes obtener una denegación de acceso a esa pantalla. Si te pide iniciar sesión, autentícate como `editor` y repite: estar desconectado no prueba los permisos del rol.
6. Borra la entrada de prueba al terminar. Mantén la página «Servicios del departamento» de UT4.

Anota en la fila **Editor** de la plantilla la acción permitida y la rechazada. Una captura de la cuenta en el listado no sustituye a esas pruebas.

**Comprueba que lo entiendes:** ¿por qué necesitamos probar con `editor` aunque la cuenta administradora pueda realizar ambas acciones? ¿Qué capacidad estaríamos concediendo de más si utilizáramos Administrador?

## 2. Incorporar el aviso y aplicar el tema — 35 minutos

### 2.1. Instalar y activar la extensión inicial

Vuelve a la sesión administradora de WordPress:

1. En **Plugins → Añadir nuevo → Subir plugin**, selecciona `aviso-departamento-1.0.0.zip`.
2. Instálalo y actívalo.
3. En el listado de plugins, comprueba que **Aviso del departamento** está activo y declara la versión **1.0.0**.

No instales todavía 1.1.0. Necesitamos observar el comportamiento de la versión inicial antes de actualizarla en la práctica 2.

#### Si aparecen problemas de permisos al instalar el plugin

Durante la instalación pueden aparecer dos situaciones:

- Un error indicando que no se puede crear el directorio `wp-content/uploads/...`.
- Una pantalla de **Datos de conexión** que solicita servidor, usuario y contraseña FTP.

En nuestro laboratorio no necesitas configurar FTP ni introducir esas credenciales. Estos síntomas pueden deberse a la propiedad de los archivos de WordPress.

**¿Por qué puede ocurrir?**

Hay dos niveles de permisos distintos:

- **Dentro de WordPress**, tu cuenta administradora puede instalar plugins.
- **Dentro del contenedor**, PHP se ejecuta como el usuario Linux `www-data`, que necesita poder escribir los archivos.

Si los directorios pertenecen a `root` y solo su propietario puede escribir, PHP no podrá crear las carpetas necesarias.

Además, para elegir la instalación mediante escritura directa, WordPress comprueba que el propietario de sus archivos coincide con el de los archivos que crea PHP. Por eso corregir únicamente la carpeta de subidas puede resolver el primer error, pero dejar pendiente la solicitud de FTP.

**1. Comprueba los propietarios**

Desde una terminal de tu equipo, situada en **`departamento-web`**, ejecuta:

```bash
docker compose -p iaw_departamento exec wordpress \
  ls -ld /var/www/html/wp-content /var/www/html/wp-admin/includes/file.php
```

Observa las columnas de propietario y grupo. Si aparecen como `root root`, los archivos afectados pertenecen a `root`, mientras que PHP trabaja como `www-data`.

**2. Corrige la propiedad en este laboratorio**

Para nuestro escenario, en el que instalamos temas y plugins desde el panel, asignaremos a `www-data` la propiedad de los archivos de WordPress:

```bash
docker compose -p iaw_departamento exec --user root wordpress \
  chown -R www-data:www-data /var/www
```

- `--user root` permite realizar el cambio de propietario dentro del contenedor.
- `www-data:www-data` establece el propietario y el grupo.
- `-R` aplica el cambio a los archivos y subdirectorios.

La orden no borra publicaciones ni cambia contraseñas. Tampoco modifica el rol de tu cuenta de WordPress.

**3. Comprueba la escritura y repite la instalación**

Ejecuta la prueba con el usuario que utiliza PHP:

```bash
docker compose -p iaw_departamento exec --user www-data wordpress \
  sh -c 'mkdir /var/www/html/wp-content/.prueba-escritura && rmdir /var/www/html/wp-content/.prueba-escritura && echo "Escritura correcta"'
```

Si muestra `Escritura correcta`, vuelve a **Plugins → Añadir nuevo → Subir plugin**, selecciona de nuevo el ZIP e instálalo. Después, actívalo.

No necesitas reiniciar WordPress, borrar volúmenes ni utilizar `chmod -R 777`.

Si los propietarios ya eran `www-data` o el problema continúa, conserva el mensaje y pide ayuda antes de aplicar más cambios. No necesitas añadir una captura adicional a la entrega.

**Comprueba que lo entiendes:** ¿por qué ser administrador de WordPress no garantiza que PHP tenga permiso para escribir archivos dentro del contenedor?

### 2.2. Crear la página que utiliza la función

Desde **Páginas → Añadir nueva**, crea **Estado del servicio**. Añade un bloque llamado **Shortcode** o **Código corto** y escribe:

```text
[estado_servicio estado="mantenimiento"]
```

Publica la página y ábrela con **Ver página**. Debes ver **Servicio en mantenimiento**, con el estilo del aviso. No debe verse la marca entre corchetes.

El atributo `estado` configura lo que muestra la función. En este ejercicio lo elegimos manualmente: el plugin no está comprobando si Docker o el servidor tienen una avería.

Si el texto aparece literalmente, revisa que el bloque no sea **Código** y que el plugin esté activo. No cambies el tema para resolver un plugin que todavía no se está ejecutando.

### 2.3. Observar qué cambia al activar un tema

1. Como administrador, entra en **Apariencia → Temas → Añadir nuevo → Subir tema**.
2. Instala `tema-departamento.zip` y activa **Departamento**.
3. Vuelve a abrir la página de estado y observa su presentación.
4. Activa temporalmente otro tema que ya estuviera instalado. Comprueba la página desde su enlace y verifica en **Páginas** que sigue existiendo.
5. Vuelve a activar **Departamento** para continuar.

No necesitas descargar un tercer tema ni configurar un menú. El tema proporcionado es sencillo y la portada puede no mostrar todas las páginas como esperas; utiliza **Ver página** para llegar al contenido que quieres comprobar.

Puedes inspeccionar una copia descomprimida del ZIP en tu equipo para localizar `departamento/index.php`, la plantilla principal. Basta reconocer que obtiene y muestra el contenido mediante funciones de WordPress; no hay que editarla ni adjuntar un análisis de código.

Completa la fila **Tema y módulo** y conserva una captura de la página de estado. Anota que la función procede del plugin y la estructura general de presentación del tema.

**Comprueba que lo entiendes:** ¿por qué el aviso depende de una extensión, aunque su apariencia pueda cambiar? Si la portada es diferente al activar un tema, ¿qué revisarías antes de afirmar que han desaparecido las páginas?

## 3. Importar CSV y comprobar el recorrido de vuelta — 40 minutos

### 3.1. Mirar qué datos vamos a incorporar

Abre `datos/avisos.csv` en VS Code. Contiene la cabecera `slug,titulo,contenido` y tres avisos:

| Slug | Título |
|---|---|
| `bienvenida` | Bienvenida al departamento |
| `mantenimiento` | Mantenimiento del aula |
| `contacto` | Contacto del departamento |

El importador utilizará el slug para reconocer si un aviso ya existe. Mantén la cabecera, las comas y la codificación; no lo guardes desde una hoja de cálculo cambiando el separador.

En `compose.yml`, observa el montaje `./:/lab:ro` del servicio `cli`. Explica por qué el script se nombra con `/lab/scripts/...` en el comando, aunque tú lo veas en `scripts/` dentro del laboratorio. No modifiques el Compose.

### 3.2. Importar y listar

Desde una terminal en **`departamento-web`**, ejecuta una orden cada vez:

```bash
mkdir -p salidas
python3 lab.py wp eval-file /lab/scripts/importar-csv.php
python3 lab.py wp post list --post_type=post --post_status=publish --fields=ID,post_title,post_name
```

- `mkdir -p salidas` prepara la carpeta donde guardaremos resultados; no borra lo que ya exista.
- `wp eval-file` ejecuta el script PHP dentro de WordPress mediante WP-CLI.
- `post list` muestra las entradas publicadas, con ID, título y slug.

Comprueba que aparecen los tres títulos y abre alguno desde **Entradas** para verificar su texto. Las páginas «Servicios del departamento» y «Estado del servicio» no aparecen en ese listado: el filtro selecciona entradas, no páginas.

### 3.3. Exportar antes de retirar datos

```bash
python3 lab.py wp eval-file /lab/scripts/exportar-csv.php > salidas/avisos.csv
```

`>` guarda la salida del comando en un archivo de tu equipo. Abre `salidas/avisos.csv` y comprueba cabecera, títulos y textos **antes de continuar**. Si está vacío o contiene errores, no retires los avisos: primero resuelve la exportación.

El script exporta las entradas publicadas. Si conservas otra entrada anterior, puede aparecer también; no es necesario borrarla. Comprueba la presencia de los tres avisos solicitados, no un número total rígido de entradas en el sitio.

Ahora ejecuta:

```bash
python3 lab.py wp eval-file /lab/scripts/limpiar-avisos.php
```

Este script borra **definitivamente solo los tres avisos identificados por sus slugs**. No borra páginas ni otras publicaciones. Actualiza el listado de Entradas y comprueba que esos avisos han desaparecido. Estamos preparando una recuperación de contenido pequeña y controlada.

### 3.4. Recuperar y comprobar duplicados

El importador lee siempre `datos/avisos.csv`. Para demostrar que utilizamos lo exportado, copia `salidas/avisos.csv` sobre ese archivo. Puedes hacerlo con el explorador o, desde la raíz del laboratorio, con:

```bash
cp salidas/avisos.csv datos/avisos.csv
python3 lab.py wp eval-file /lab/scripts/importar-csv.php
python3 lab.py wp post list --post_type=post --post_status=publish --fields=ID,post_title,post_name
```

La copia sustituye el archivo de entrada; el archivo exportado sigue en `salidas`. Revisa que los tres avisos se han recuperado con sus títulos y textos.

Repite **solo la orden de importación** una vez más y comprueba que los tres avisos no se duplican. El script debe localizar los mismos slugs y actualizar esas entradas. No necesitas que mantengan el ID que tenían antes de borrarlas.

Completa la fila **CSV** de la plantilla y conserva `salidas/avisos.csv` para entregar.

**Comprueba que lo entiendes:** ¿qué parte del proceso evita los duplicados? ¿Por qué comprobar el archivo exportado antes del borrado es más importante que ver un mensaje de finalización?

## 4. Exportar e importar en formato WXR — 40 minutos

### 4.1. Preparar el importador y obtener el XML

Ahora realizaremos el recorrido con el formato de contenido propio de WordPress. Es otra forma de trasladar publicaciones; todavía no estamos haciendo una copia completa del portal.

Con los avisos recuperados del apartado anterior, ejecuta:

```bash
python3 lab.py wp plugin install wordpress-importer --activate
python3 lab.py wp export --post_type=post --post_status=publish --stdout > salidas/avisos.xml
```

La primera orden descarga y activa **WordPress Importer**, necesario para importar WXR. Requiere conexión. La segunda exporta las entradas publicadas: `--stdout` envía el XML a la salida estándar y `>` lo guarda en tu equipo.

Si el importador ya está instalado porque repites el trabajo, comprueba que está activo desde el panel. No hace falta desinstalarlo para empezar de nuevo.

### 4.2. Revisar la exportación antes de recuperar

Abre `salidas/avisos.xml` con VS Code. Debe contener XML y los títulos de los avisos. Busca uno de ellos para reconocer la información; no es necesario interpretar todas las etiquetas.

También puede incluir otras entradas publicadas, igual que el CSV. Las páginas quedan fuera del filtro utilizado. No añadas usuarios, imágenes ni más contenido para ampliar esta prueba.

Si el archivo contiene avisos de error mezclados con XML, revisa los mensajes del comando antes de continuar. No des por válido un archivo solo por su extensión ni retires datos hasta tener una exportación utilizable.

### 4.3. Retirar los avisos y recuperarlos desde el WXR

Retira únicamente los mismos tres avisos:

```bash
python3 lab.py wp eval-file /lab/scripts/limpiar-avisos.php
```

Después recupera el contenido y lista el resultado:

```bash
python3 lab.py wp import /lab/salidas/avisos.xml --authors=skip
python3 lab.py wp post list --post_type=post --post_status=publish --fields=ID,post_title,post_name
```

`/lab/salidas/avisos.xml` es la ruta del mismo archivo vista desde el contenedor. `--authors=skip` evita crear cuentas de autores al importar. La prueba se centra en el contenido.

Comprueba que los tres avisos vuelven a aparecer, que sus textos son correctos y que no tienes copias duplicadas de esos avisos. Los ID internos pueden cambiar. Si el importador avisa de que otra publicación ya existe, distingue esa publicación de los tres avisos que acababas de retirar.

Completa la fila **WXR** y conserva `salidas/avisos.xml`.

**Comprueba que lo entiendes:** recuperar estos avisos, ¿demuestra también que podríamos recuperar los archivos del plugin, las contraseñas y toda la configuración? ¿Por qué la práctica 2 necesitará otro tipo de copia?

## 5. Mostrar las novedades en la wiki y preparar evidencias — 40 minutos

### 5.1. Comprobar qué publica WordPress

Abre <http://localhost:8080/?feed=rss2> en el navegador. Puede mostrar XML o descargarlo; en ambos casos puedes inspeccionar su contenido y localizar los títulos de los avisos.

Es el **feed** del portal: un documento preparado para que otras aplicaciones puedan consultar sus novedades. No hace falta crear otro archivo RSS a mano.

### 5.2. Integrarlo en DokuWiki

Queremos que la portada de la wiki muestre las novedades publicadas en WordPress, sin tener que copiarlas manualmente.

La consulta la realizará **DokuWiki desde su contenedor**. Por eso debemos distinguir estas direcciones:

| Desde dónde accedemos | Dirección del feed |
|---|---|
| Navegador de nuestro equipo | `http://localhost:8080/?feed=rss2` |
| Contenedor de DokuWiki | `http://wordpress/?feed=rss2` |

Dentro de la red de Docker, `wordpress` identifica el servicio y la conexión utiliza su puerto interno **80**. El puerto **8080** es el que Docker publica para acceder desde nuestro equipo.

#### Preparar WordPress para la consulta interna

WordPress conoce la dirección pública de su instalación y puede redirigir las peticiones para ajustarlas a ella. En este laboratorio, la consulta interna del feed puede recibir una redirección a:

```text
http://wordpress:8080/?feed=rss2
```

Esa dirección combina el nombre interno del servicio con el puerto externo. DokuWiki no podrá obtener el feed porque WordPress no escucha en el puerto 8080 dentro de su contenedor.

Para evitarlo, utilizaremos un pequeño ajuste proporcionado: desactivar esa redirección **solo cuando se consulta un feed mediante el nombre interno `wordpress`**. La dirección pública del portal seguirá siendo `http://localhost:8080`.

El ajuste se guarda como un **mu-plugin**: un archivo que WordPress carga automáticamente desde `wp-content/mu-plugins`, sin necesidad de activarlo en el panel. Es independiente del plugin Aviso del departamento y del tema.

No tienes que programarlo ni memorizar su código. Debes comprender qué problema resuelve y comprobar el resultado.

Desde una terminal situada en **`departamento-web`**, ejecuta estas órdenes por separado.

**1. Crea la carpeta:**

```bash
docker compose -p iaw_departamento exec --user www-data wordpress mkdir -p /var/www/html/wp-content/mu-plugins
```

**2. Crea el archivo del ajuste:**

Copia el bloque completo como una sola orden, aunque se muestre repartido en varias líneas por el ancho de la pantalla.

```bash
printf '%s\n' '<?php' '/* Plugin Name: IAW - Feed interno */' 'add_filter("redirect_canonical", function ($destino, $solicitada) {' '    $host = wp_parse_url($solicitada, PHP_URL_HOST);' '    if (is_feed() && $host === "wordpress") {' '        return false;' '    }' '    return $destino;' '}, 10, 2);' | docker compose -p iaw_departamento exec -T --user www-data wordpress tee /var/www/html/wp-content/mu-plugins/iaw-feed-interno.php > /dev/null
```

Es normal que no aparezca ningún mensaje si termina correctamente.

**3. Comprueba la sintaxis del archivo:**

```bash
docker compose -p iaw_departamento exec wordpress php -l /var/www/html/wp-content/mu-plugins/iaw-feed-interno.php
```

Debe aparecer **`No syntax errors detected`**. Esto comprueba la sintaxis del PHP; la prueba de funcionamiento será ver las noticias en la wiki.

No necesitas reiniciar WordPress ni activar este ajuste desde el panel.

#### Añadir las novedades a la portada

Entra en DokuWiki, en <http://localhost:8081>, con una cuenta autorizada para editar.

Edita `start` y, conservando el contenido de UT4 y su enlace al procedimiento, añade:

```text
===== Novedades del portal =====
{{rss>http://wordpress/?feed=rss2 3}}
```

Guarda y comprueba que aparecen títulos de publicaciones del portal. Sigue uno y verifica que abre la noticia en WordPress mediante su dirección pública.

El número `3` indica cuántos elementos recientes mostrar. Si tienes otras entradas más recientes, pueden ocupar alguno de esos lugares.

No intentes comprobar la dirección `http://wordpress/...` directamente desde el navegador del equipo: ese nombre se resuelve dentro de la red de Docker.

#### Si sigue apareciendo un error anterior

Si intentaste integrar el feed antes de preparar el ajuste, DokuWiki puede conservar en su caché el resultado fallido y mostrar:

> An error occurred while fetching this feed.

Abrir una ventana de incógnito no elimina esa caché, porque está guardada en el servidor de la wiki.

Para solicitar el feed con una URL nueva, sustituye temporalmente su línea por:

```text
{{rss>http://wordpress/?feed=rss2&prueba=2 3}}
```

Guarda y abre:

<http://localhost:8081/doku.php?id=start&purge=true>

El parámetro `prueba=2` diferencia la URL del feed respecto a la consulta anterior. `purge=true` pide a DokuWiki que regenere la página.

Si ahora aparecen las noticias, puedes dejar esa línea durante la práctica: sigue consultando el mismo feed. Si el error continúa, anota el mensaje y pide ayuda antes de cambiar puertos o direcciones del sitio.

**Comprueba que lo entiendes:** ¿por qué utilizamos una dirección desde el navegador y otra desde DokuWiki? ¿Por qué una redirección al puerto 8080 puede funcionar desde el equipo y fallar entre contenedores?

### 5.3. Recoger solo las evidencias necesarias

Completa las filas de esta práctica en `evidencias-UT5.md`. Describe resultados observados, no solo acciones. Por ejemplo: «Tras repetir la importación, cada uno de los tres slugs sigue apareciendo una sola vez».

Conserva:

- `salidas/avisos.csv` y `salidas/avisos.xml`;
- una captura de la página con el aviso;
- una captura de la wiki con las novedades integradas.

Son **dos capturas** para esta práctica. El máximo conjunto de UT5 sigue siendo cuatro. No entregues las preguntas de reflexión por separado ni una captura de cada pantalla.

Desde la raíz del repositorio de entregas, haz commit y push de `evidencias-UT5.md` en `ut4-ut6-departamento-web` antes de empezar la práctica 2. Guarda las capturas y las exportaciones para el ZIP final de UT5.

## Criterios de éxito

La práctica está completada cuando puedes demostrar que:

- `editor` publica contenido y no instala plugins;
- el plugin 1.0.0 está activo y el shortcode muestra el estado solicitado;
- cambiar de tema modifica la presentación sin borrar las publicaciones;
- los recorridos CSV y WXR recuperan los tres avisos;
- repetir la importación CSV no duplica esos avisos;
- la wiki muestra novedades procedentes del portal.

Deja activo el tema Departamento, conserva el plugin **1.0.0** y mantén los avisos publicados. Este será el estado del que partirá la copia de la práctica 2.

## Si algo falla

| Situación | Qué revisar y por qué |
|---|---|
| El editor puede instalar plugins | Comprueba la identidad activa y su rol; quizá estás usando la sesión administradora |
| Se ven los corchetes del shortcode | Revisa que el plugin esté activo y que el bloque sea Shortcode, no Código |
| El tema no muestra un enlace a la página | Ábrela desde Páginas → Ver; una navegación distinta no demuestra pérdida de contenido |
| No se encuentra `lab.py` o `salidas` | Revisa la carpeta actual y que hayas creado `salidas` |
| El CSV tiene una cabecera incorrecta | Comprueba nombres, orden y separador; utiliza un editor de texto |
| Hay más de tres entradas en el listado | Identifica los tres slugs de prueba; puede haber publicaciones anteriores válidas |
| El XML está vacío o incluye errores | Revisa la exportación antes de ejecutar la limpieza |
| No se encuentra el archivo al importar | Distingue `salidas/...` en el equipo de `/lab/salidas/...` en el contenedor |
| La wiki no puede consultar el feed | Comprueba `http://wordpress/?feed=rss2` y que el servicio responda |

Si una incidencia te bloquea durante unos 15 minutos, anota el mensaje y las comprobaciones realizadas para pedir ayuda concreta. No borres el laboratorio para resolver una duda sobre un archivo o una cuenta.
