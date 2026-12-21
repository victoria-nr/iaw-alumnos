# UT5. Administración de CMS: mantener el portal y conservar su información

## 1. De una aplicación instalada a un servicio que se mantiene

### 1.1. Qué cambia respecto a UT4

En UT4 dejamos las aplicaciones preparadas para utilizarse: completamos sus asistentes, publicamos contenido y comprobamos accesos. Una vez que el departamento empieza a trabajar, el portal deja de ser una instalación vacía. Acumula publicaciones, usuarios, configuración y archivos que necesitamos conservar.

**Administrar un CMS** significa organizar su uso y mantener su funcionamiento a lo largo del tiempo. Incluye decidir quién puede publicar, incorporar una función, mover contenido, actualizar componentes, realizar copias e interpretar lo que ocurre cuando llegan peticiones.

Imagina que la persona que publicaba noticias deja de hacerlo y otra asume esa tarea. Compartir la contraseña administradora resolvería el acceso inmediato, pero también daría a esa persona capacidad para instalar código y cambiar la configuración. Administrar con criterio exige separar la necesidad de publicar de la necesidad de controlar la instalación.

Lo mismo ocurre con los cambios: si una extensión se actualiza, queremos saber qué mejora y qué debemos probar. Si se pierde contenido, necesitamos distinguir si basta con importarlo o si hay que recuperar toda la aplicación.

### 1.2. Las nuevas necesidades del departamento

| Petición | Trabajo de administración | Comprobación que aporta valor |
|---|---|---|
| «Otra persona publicará avisos» | Crear una cuenta editora | Publica y no puede instalar extensiones |
| «Queremos indicar si el servicio está en mantenimiento» | Instalar y configurar un plugin | La página muestra el estado solicitado |
| «Tenemos avisos preparados en un archivo» | Importar y exportar contenido | Los títulos y textos se conservan sin duplicados |
| «Queremos ver las novedades desde la wiki» | Consumir el feed del portal | La wiki muestra las publicaciones recientes |
| «Antes de actualizar, aseguremos los datos» | Copiar y restaurar | La recuperación funciona y es independiente |
| «Queremos saber si hay respuestas inesperadas» | Consultar un informe de accesos | Interpretamos códigos HTTP dentro de su contexto |

Trabajaremos con un resultado pequeño: una cuenta editora, una página de estado, tres avisos, una integración RSS y una recuperación. El propósito es comprender el proceso, no crear un portal con muchas secciones.

WordPress seguirá siendo el portal; DokuWiki, la documentación; Forgejo, el lugar donde se conserva el proyecto y su historial. En esta unidad nos centraremos en WordPress y utilizaremos la wiki para mostrar sus novedades. Las aplicaciones siguen teniendo usuarios y almacenamiento propios.

## 2. Organizar usuarios y comprobar sus permisos

### 2.1. Una cuenta identifica; un rol reúne capacidades

Una **cuenta** representa una identidad que puede iniciar sesión. Un **rol** reúne permisos o capacidades para realizar tareas. Dos cuentas pueden tener el mismo rol y conservar identidades diferentes.

En la instalación habitual de WordPress de nuestro laboratorio encontramos estos perfiles:

| Rol | Uso principal |
|---|---|
| Administrador | Gestionar el sitio, sus usuarios, temas y plugins |
| Editor | Publicar y gestionar contenido, incluido el de otros autores |
| Autor | Publicar y gestionar principalmente sus propias entradas |
| Colaborador | Preparar entradas propias para que alguien autorizado las publique |
| Suscriptor | Mantener su perfil, sin capacidades editoriales ordinarias |

Un visitante sin sesión puede leer los contenidos publicados que sean públicos. No necesita una cuenta de suscriptor para hacerlo. Tampoco una cuenta editora de WordPress recibe por ello acceso al repositorio de Forgejo.

Estos son los roles de partida; una extensión puede modificar capacidades. Por eso comprobar el comportamiento de nuestra instalación es más útil que darlo por supuesto únicamente por el nombre del rol.

### 2.2. Elegir según la tarea

El departamento necesita una persona que publique avisos y pueda corregir los de otros autores. El rol Editor encaja con ese trabajo. No necesita instalar extensiones, cambiar el tema ni gestionar todas las cuentas.

Aplicamos **mínimo privilegio**: conceder los permisos necesarios para la tarea. No significa impedir todo lo posible, sino ajustar el acceso a la responsabilidad. Un administrador tiene capacidad para introducir código mediante plugins; es un alcance distinto al de corregir una noticia.

En el laboratorio utilizaremos identidades ficticias. En un servicio real, las cuentas individuales también permiten retirar el acceso de una persona sin cambiar una contraseña compartida por todo el equipo.

### 2.3. La prueba positiva y la negativa

Ver «Editor» junto a una cuenta confirma una configuración, pero no demuestra por sí solo el resultado. Debemos iniciar sesión con ella y probar:

- **Una operación permitida:** publicar una entrada.
- **Una operación denegada:** acceder a la instalación de plugins.

La segunda prueba no consiste en provocar un fallo de contraseña. El usuario debe estar correctamente identificado y recibir una denegación para una tarea que no le corresponde.

Podemos conservar la sesión administradora en una ventana normal y utilizar una ventana privada para el editor. Antes de probar, comprobamos qué cuenta está activa. Varias ventanas privadas pueden compartir sesión; no basta con abrir otra para garantizar una identidad distinta.

**Mini ejercicio 1.** Una persona necesita publicar y corregir noticias de otros autores, pero no modificar extensiones. Selecciona un rol y propón una prueba positiva y otra negativa.

## 3. Incorporar funciones y cambiar la presentación

### 3.1. Por qué necesitamos distinguir los componentes

El departamento pide mostrar un aviso como «Servicio en mantenimiento». Podríamos escribir ese texto directamente en una página, pero una función reutilizable permite elegir un estado y obtener siempre su mensaje y estilo correspondientes.

WordPress permite incorporar esa función mediante un **plugin o extensión**. El **tema** organiza la presentación general del sitio. Dentro de un tema, las **plantillas** determinan cómo se compone la salida para mostrar el contenido. CSS define aspectos visuales como los colores o los márgenes.

| Elemento | Qué aporta en nuestro caso | Ejemplo |
|---|---|---|
| Contenido | Información guardada en el CMS | Página «Estado del servicio» |
| Plugin | Una función que procesa un estado | Elegir el mensaje correspondiente a mantenimiento |
| Plantilla del tema | Estructura con la que se presenta el contenido | Cabecera, artículos y pie |
| CSS | Apariencia de los elementos | Color y borde del aviso |

Un plugin también puede incluir su propio CSS, como ocurre con el aviso del departamento. Por tanto, no todo el aspecto visual depende exclusivamente del tema.

### 3.2. Instalar, activar y configurar

Son tres acciones diferentes:

1. **Instalar:** incorporar los archivos de la extensión al sitio.
2. **Activar:** permitir que WordPress cargue la extensión.
3. **Configurar o utilizar su función:** indicar el comportamiento que necesitamos y comprobarlo.

Un ZIP descargado todavía no está instalado. Un plugin instalado puede estar inactivo. Y uno activo puede no mostrar nada hasta que lo utilicemos en una página.

Antes de instalar una extensión debemos conocer su finalidad, procedencia y compatibilidad. Añadir muchas «por si acaso» aumenta los componentes que habrá que mantener. En esta unidad utilizamos ZIP proporcionados, con código pequeño y una finalidad concreta.

### 3.3. El shortcode del aviso

El plugin **Aviso del departamento** reconoce esta marca:

```text
[estado_servicio estado="mantenimiento"]
```

Un **shortcode** es una instrucción breve dentro del contenido que WordPress puede procesar mediante una función registrada. Aquí `estado_servicio` identifica la función y el atributo `estado` proporciona el valor que debe interpretar.

Cuando se muestra la página, el plugin convierte ese valor en un mensaje y devuelve HTML. El visitante ve «Servicio en mantenimiento» con su estilo, no los corchetes. El valor se configura manualmente: **este plugin no consulta el estado real de un servidor ni realiza monitorización automática**.

```mermaid
sequenceDiagram
    actor V as Visitante
    participant W as WordPress
    participant P as Plugin del aviso
    V->>W: Solicita la página de estado
    W->>W: Obtiene el contenido guardado
    W->>P: Procesa estado_servicio con mantenimiento
    P-->>W: Devuelve el mensaje como HTML
    W-->>V: Envía la página con el aviso
```

Para introducir la marca en el editor de WordPress utilizaremos un bloque **Shortcode** o **Código corto**. Un bloque **Código** sirve para mostrar código como texto y no es el que necesitamos aquí. Si aparecen los corchetes literalmente, revisaremos el bloque y la activación del plugin.

### 3.4. El tema y su plantilla principal

El tema **Departamento** se proporciona para observar la presentación sin aprender un constructor visual. Su archivo `index.php` actúa como plantilla general: muestra cabecera, contenido y pie. Utiliza funciones de WordPress para obtener los textos guardados; no contiene una copia escrita a mano de cada noticia.

Cambiar de tema puede modificar la portada, la navegación y la disposición de los elementos. Las entradas y páginas siguen almacenadas en la base de datos. Por eso una portada diferente no demuestra que se haya perdido contenido: debemos mirar el listado del panel y abrir la URL de una publicación conocida.

En la práctica activaremos temporalmente otro tema instalado y después volveremos a Departamento. No editaremos PHP ni CSS todavía. La modificación del código pertenece a UT6.

**Mini ejercicio 2.** Al activar otro tema cambia la portada, pero las noticias siguen en el panel. ¿Qué componente ha cambiado? ¿Qué tendría que comprobarse antes de concluir que el contenido se ha perdido?

## 4. Administrar desde el panel y desde la terminal

### 4.1. Qué es WP-CLI

El panel web permite realizar tareas mediante formularios y botones. **WP-CLI** ofrece comandos para administrar WordPress desde una terminal. Por ejemplo, puede listar entradas, exportar contenido o instalar una extensión.

En el laboratorio no necesitas instalar WP-CLI en tu equipo: el servicio `cli` de Compose contiene la herramienta. El ayudante `lab.py` crea un contenedor temporal para ejecutar cada orden y lo elimina al terminar. Ese contenedor utiliza los archivos y la base de datos del portal original; **no es otra instalación de WordPress**.

Esta orden pide el listado de entradas publicadas:

```bash
python3 lab.py wp post list --post_type=post --post_status=publish --fields=ID,post_title,post_name
```

El comienzo `python3 lab.py wp` solicita al ayudante ejecutar WP-CLI. El resto indica la tarea y sus filtros. `post_type=post` selecciona entradas, no páginas; `post_status=publish`, las publicadas; `fields` elige las columnas que veremos.

No se espera que memorices todos los parámetros. Sí debes identificar sobre qué datos actúa cada orden y comprobar su salida. Los comandos no utilizan la sesión del navegador: no sirven para demostrar los permisos de la cuenta editora.

### 4.2. Dos rutas para los mismos recursos

En UT4 dejamos preparadas las carpetas `datos` y `scripts`. Ahora las usaremos. Compose presenta la carpeta del laboratorio dentro de `cli` mediante el montaje `./:/lab:ro`.

| En tu equipo, dentro de `departamento-web` | Dentro del contenedor `cli` |
|---|---|
| `datos/avisos.csv` | `/lab/datos/avisos.csv` |
| `scripts/importar-csv.php` | `/lab/scripts/importar-csv.php` |
| `salidas/avisos.xml` | `/lab/salidas/avisos.xml` |

`ro` significa solo lectura desde ese montaje. Protege los recursos del equipo frente a escrituras realizadas por el contenedor a través de `/lab`. El contenedor sí puede modificar el CMS mediante sus otros accesos: el volumen de WordPress y MariaDB.

Cuando ejecutamos `wp eval-file /lab/scripts/importar-csv.php`, WP-CLI carga WordPress y ejecuta el script PHP indicado. Así, el script puede usar funciones del CMS para crear publicaciones. No se trata de abrir ese PHP en el navegador.

### 4.3. Dónde se guarda una exportación

La redirección `>` la interpreta la terminal de tu equipo. En una orden como esta:

```bash
python3 lab.py wp eval-file /lab/scripts/exportar-csv.php > salidas/avisos.csv
```

el script escribe el CSV en la salida estándar y tu terminal guarda esa salida en `salidas/avisos.csv`. Esto explica por qué podemos guardar el archivo aunque `/lab` sea de solo lectura dentro del contenedor.

La carpeta `salidas` debe existir y la terminal debe estar en `departamento-web`. Además, `>` sustituye el contenido de un archivo con el mismo nombre: debemos comprobar el resultado antes de darlo por válido o de borrar los datos que queremos recuperar.

## 5. Mover contenido: CSV y WXR

### 5.1. Exportar e importar con un propósito

**Exportar** consiste en sacar determinados datos de una aplicación en un formato que podamos guardar o utilizar en otra. **Importar** consiste en interpretar ese archivo e incorporar los datos al destino.

El formato y la herramienta determinan qué se conserva. Un archivo que contiene títulos y textos no conserva automáticamente usuarios, contraseñas, extensiones y configuración. Antes de elegirlo debemos preguntarnos qué queremos trasladar.

En nuestra práctica exportaremos e importaremos en el mismo sitio para comprobar el recorrido de ida y vuelta. Retiraremos únicamente los tres avisos ficticios preparados para esa prueba, después de comprobar la exportación. No borraremos el portal ni el resto de sus publicaciones.

### 5.2. CSV: datos organizados en filas y columnas

**CSV** significa *Comma-Separated Values*: valores separados por comas. Es texto tabular. Una fila representa un registro y la cabecera identifica sus campos. Otras herramientas pueden utilizar separadores distintos, por lo que debemos acordar el formato con el importador.

Nuestro archivo empieza así:

```csv
slug,titulo,contenido
bienvenida,Bienvenida al departamento,Este portal reúne los avisos del equipo de sistemas.
```

El importador suministrado espera exactamente esos tres nombres, en ese orden, separados por comas. Si una hoja de cálculo cambia el separador a punto y coma o modifica la cabecera, puede dejar de reconocerlo. Para inspeccionarlo utilizaremos un editor de texto y conservaremos la codificación UTF-8.

El **slug** es un identificador legible, como `mantenimiento`. No es el título completo ni el ID numérico que asigna WordPress. El script busca una entrada con ese slug: si existe, la actualiza; si no existe, la crea.

Por eso repetir la importación de nuestros tres avisos no debe crear otros tres. **La prevención de duplicados la realiza el script; no es una propiedad automática del formato CSV.**

El script utiliza funciones de WordPress para guardar el contenido. No construye instrucciones SQL contra las tablas de MariaDB. Esto permite trabajar con las reglas de la aplicación sin depender directamente del nombre de cada tabla.

### 5.3. Qué alcance tienen nuestros scripts

| Recurso | Comportamiento |
|---|---|
| `importar-csv.php` | Lee `datos/avisos.csv` y crea o actualiza entradas por slug |
| `exportar-csv.php` | Exporta las entradas publicadas con las columnas acordadas |
| `limpiar-avisos.php` | Borra definitivamente solo las entradas con slugs `bienvenida`, `mantenimiento` y `contacto` |

Si quedan otras entradas publicadas, como una de bienvenida de la instalación, también pueden aparecer en la exportación. Nuestra comprobación se centra en que los tres avisos estén y no se dupliquen. No necesitamos eliminar contenido ajeno para obtener un total de tres entradas en todo el sitio.

La limpieza es deliberadamente limitada, pero es un borrado real: no envía esos avisos a la papelera. Se realiza solo después de disponer de una exportación comprobada. El mensaje de que un script ha terminado no sustituye a revisar el listado y el contenido resultantes.

### 5.4. WXR: contenido de WordPress descrito en XML

**WXR** significa *WordPress eXtended RSS*. Es el formato XML de exportación de contenido de WordPress. XML representa datos mediante etiquetas y estructuras anidadas; permite describir más información y relaciones que nuestras tres columnas CSV.

Un WXR puede recoger publicaciones y datos asociados, como categorías, comentarios o referencias a adjuntos, según el alcance elegido. En la práctica exportamos entradas publicadas. Una etiqueta de título dentro del XML describe contenido; no significa que el archivo sea una página web que debamos publicar.

El archivo **no incorpora los archivos binarios de las imágenes ni constituye una copia de la configuración completa del sitio**. Una referencia a una imagen no es la imagen misma. Tampoco contiene el código instalado de los plugins y temas.

WP-CLI utiliza WordPress Importer para importar el WXR. Con `--authors=skip` evitamos crear cuentas de autores a partir de esa importación. Los identificadores internos de las entradas recuperadas pueden cambiar: debemos comparar títulos, texto y presencia del contenido, no exigir que cada ID sea idéntico.

### 5.5. Tres operaciones diferentes

| Operación | Finalidad | Ejemplo del laboratorio |
|---|---|---|
| Exportación e importación | Trasladar contenido seleccionado | Recuperar avisos desde CSV o WXR |
| Sindicación | Mostrar novedades que publica otro servicio | Ver avisos del portal desde la wiki |
| Copia y restauración | Recuperar el estado de la aplicación dentro del alcance previsto | Recuperar datos y archivos de WordPress |

Un CSV correcto debe tener su cabecera y datos; un WXR debe ser XML válido. Un archivo vacío o con mensajes de error no es una exportación útil aunque termine en `.csv` o `.xml`.

**Mini ejercicio 3.** Te entregan solo un WXR y afirman que puedes recuperar íntegramente un servidor averiado. Nombra dos elementos que debes comprobar que se conservan por otra vía.

## 6. Compartir novedades mediante sindicación

### 6.1. Publicar un feed y consumirlo

La **sindicación** permite que una aplicación publique novedades en un formato que otras puedan consultar. Un **feed RSS** es un documento estructurado con elementos como títulos, enlaces y fechas de publicaciones.

En el departamento interesa que quien consulta los procedimientos en la wiki pueda ver los avisos recientes del portal. En lugar de escribir los mismos títulos en las dos aplicaciones, DokuWiki consulta el feed de WordPress y los muestra.

WordPress actúa como **productor** del feed; DokuWiki, como **consumidor**. Eso no crea una sincronización completa entre aplicaciones: no copia todos los usuarios, permisos, archivos y opciones. La wiki sigue siendo una aplicación independiente.

### 6.2. Qué dirección utiliza cada participante

Desde el navegador del equipo abrimos:

```text
http://localhost:8080/?feed=rss2
```

Sin embargo, la consulta del feed integrado la realiza el servidor de DokuWiki. Dentro de su contenedor, `localhost` señala a la propia wiki. Para llegar a WordPress utiliza el nombre del servicio en la red de Compose:

```text
http://wordpress/?feed=rss2
```

```mermaid
sequenceDiagram
    actor N as Navegador del equipo
    participant K as DokuWiki
    participant W as WordPress
    N->>K: Solicita la portada por localhost:8081
    K->>W: Consulta el feed por el nombre wordpress
    W-->>K: Devuelve las novedades RSS
    K-->>N: Muestra la página con los títulos
    N->>W: Sigue un enlace por localhost:8080
```

En el editor de DokuWiki escribiremos:

```text
{{rss>http://wordpress/?feed=rss2 3}}
```

El número `3` limita los elementos mostrados; no filtra por los tres slugs de la práctica. Si existen otras entradas más recientes, pueden ocupar alguno de esos lugares. Los enlaces a las noticias utilizan la URL del portal configurada para el navegador.

La wiki puede conservar en caché el resultado durante un tiempo. No ver una modificación inmediatamente no demuestra que se haya roto la conexión. Conviene distinguir un retraso de actualización de un error al alcanzar el servicio.

## 7. Conservar datos mediante una copia coherente

### 7.1. La persistencia no basta

Los volúmenes mantienen información entre paradas del contenedor. Pero si borramos un dato por error o se daña el almacenamiento, el volumen conserva ese problema. Una **copia de seguridad** guarda información que podemos utilizar para recuperar un estado anterior.

WordPress distribuye su información entre dos componentes:

| Lugar | Qué encontramos |
|---|---|
| Base de datos | Entradas, páginas, usuarios, opciones y relaciones entre datos |
| Archivos | Programa, temas, plugins, configuración en archivos y contenidos subidos |

Por ejemplo, la base de datos puede conservar el texto de una noticia y la referencia a su imagen. El archivo de esa imagen estará entre los contenidos subidos. Recuperar solo SQL puede hacer que vuelva el texto, pero que la imagen falte.

En nuestro laboratorio `db_data` conserva MariaDB y `wp_data` los archivos de WordPress. Una copia de esos datos no incluye por ello los volúmenes de DokuWiki y Forgejo. Siempre hay que indicar el **alcance** de una copia.

### 7.2. Por qué hacemos una breve parada

Una copia debe reunir datos compatibles entre sí. Si alguien publica mientras copiamos, podríamos obtener la base de datos de un momento y los archivos de otro: por ejemplo, una referencia a una imagen que aún no se había incluido en el archivo comprimido.

En un laboratorio pequeño podemos aceptar una breve interrupción. El ayudante realiza este recorrido:

1. Detiene el servicio web de WordPress para evitar la edición ordinaria.
2. Exporta la base de datos mientras MariaDB sigue funcionando.
3. Comprime el árbol de archivos de WordPress.
4. Vuelve a iniciar WordPress y, si la copia termina correctamente, registra los metadatos.

Durante el proceso tampoco debemos ejecutar otros comandos que modifiquen el CMS. La parada del servicio web no impediría por sí sola una escritura hecha desde otra herramienta administrativa.

No copiamos sin más los archivos internos de MariaDB mientras el servidor escribe: el ayudante le solicita una exportación SQL. Así obtenemos instrucciones con las que reconstruir la base de datos.

### 7.3. Qué contiene la copia del laboratorio

| Archivo | Función |
|---|---|
| `wordpress.sql` | Exportación de la base de datos |
| `wordpress.tar.gz` | Archivo comprimido con los archivos de WordPress |
| `copia.json` | Fecha, proyecto, alcance y sumas de comprobación |

El ayudante deja cada copia en una carpeta de `copias` y guarda la ruta de la última en `salidas/ultima-copia.txt`. Para recuperar también necesitamos conservar por separado la configuración del laboratorio, `.env` y las referencias de las imágenes utilizadas.

Los archivos de copia pueden contener datos de cuentas y configuración. No se adjuntan a la entrega ni se suben al repositorio. Para la evidencia bastan los metadatos y las pruebas solicitadas.

En esta actividad guardamos la copia localmente para aprender el procedimiento. Eso no la protege frente a perder todo el equipo. En un servicio real se necesitaría otra ubicación y una política de conservación; aquí no añadiremos esa infraestructura.

### 7.4. Integridad y utilidad no son lo mismo

Una suma **SHA-256** es una huella calculada a partir de los bytes de un archivo. Si el archivo cambia, su huella normalmente cambia. El ayudante registra las huellas del SQL y del comprimido y las compara antes de restaurar.

Esto ayuda a detectar una alteración respecto a la copia registrada. No demuestra que estuvieran todos los datos necesarios ni que la aplicación pueda arrancar. Tampoco equivale a una firma que proteja frente a alguien que modifique los archivos y sus huellas.

La prueba decisiva consiste en **restaurar y utilizar la aplicación recuperada**.

## 8. Recuperar sin confundir la copia con el original

### 8.1. Qué significa restaurar

Restaurar es utilizar una copia para reconstruir los datos y archivos en un destino. En lugar de borrar el portal para simular una avería, crearemos un entorno distinto. Nos permite comparar ambos resultados sin destruir el trabajo anterior.

| Elemento | Portal original | Recuperación |
|---|---|---|
| Proyecto Compose | `iaw_departamento` | `iaw_recuperacion` |
| Dirección del navegador | `http://localhost:8080` | `http://localhost:8082` |
| Datos | Volúmenes del original | Volúmenes separados |
| Punto de partida | Estado actual del portal | Estado guardado en la copia elegida |

El nombre de proyecto permite que Compose cree recursos separados en esta configuración. El puerto distinto permite acceder a los dos servicios desde el mismo equipo. **Cambiar solo el puerto manteniendo el mismo almacenamiento no crearía una recuperación independiente.**

### 8.2. El recorrido del ayudante

`lab.py restaurar` utiliza por defecto la última copia registrada. Comprueba sus huellas y se niega a sobrescribir una recuperación existente. Después prepara MariaDB en el nuevo proyecto, importa el SQL, recupera los archivos y ajusta las direcciones del sitio a 8082.

Este último paso importa porque WordPress también guarda su URL. Si el sitio recuperado conserva una dirección incorrecta, puede redirigirnos al original. Ver nuestra noticia después de esa redirección no demostraría que la restauración funciona.

```mermaid
flowchart TD
    O["Original: base de datos y archivos"] --> C["Copia SQL y archivos comprimidos"]
    C --> I["Comprobar integridad"]
    I --> R["Restaurar en volúmenes separados"]
    R --> U["Ajustar URL a localhost:8082"]
    U --> P["Probar contenido, plugin e inicio de sesión"]
    P --> A["Cambiar un título solo en la recuperación"]
    A --> V["Verificar que el original no cambia"]
```

### 8.3. Qué debemos comprobar

No basta con ver una portada. Abriremos una entrada conocida, comprobaremos el aviso del plugin y su estilo e iniciaremos sesión con la cuenta editora recuperada. Utilizaremos la contraseña que tenía cuando se creó la copia.

Después cambiaremos un título **solo en 8082** y comprobaremos que en 8080 sigue igual. Esto prueba el aislamiento del almacenamiento. Hay que vigilar la barra de direcciones: los dos sitios pueden tener el mismo aspecto y mostrar el mismo contenido inicial.

La recuperación representa el momento de la copia. Si después actualizamos el original, es normal que la recuperación conserve la versión anterior hasta que hagamos otra copia y otro proceso de recuperación.

**Mini ejercicio 4.** La copia contiene SQL, pero falta `wp-content/uploads`. ¿Qué puede fallar? ¿Qué prueba demostraría mejor la recuperación que mirar el tamaño del SQL?

## 9. Actualizar con un cambio observable

### 9.1. Qué estamos sustituyendo

Actualizar una extensión significa instalar una versión distinta de su código. Puede corregir fallos, incorporar funciones o cambiar datos que utiliza. Antes necesitamos conocer el motivo, conservar una forma de recuperación y decidir las pruebas.

Usaremos dos versiones del plugin didáctico. La versión 1.0.0 reconoce los estados `operativo` y `mantenimiento`. Su defecto es que un valor desconocido también devuelve «Servicio operativo», como si hubiéramos indicado un estado válido.

La versión 1.1.0 corrige ese caso y muestra «Estado no reconocido». Los ZIP se proporcionan para comparar un cambio real sin depender de que aparezca una actualización externa durante la clase.

| Valor de `estado` | Versión 1.0.0 | Versión 1.1.0 |
|---|---|---|
| `operativo` | Servicio operativo | Servicio operativo |
| `mantenimiento` | Servicio en mantenimiento | Servicio en mantenimiento |
| `otro` | Servicio operativo: respuesta incorrecta | Estado no reconocido |

### 9.2. Probar lo nuevo y lo que ya funcionaba

Primero comprobaremos el defecto con 1.0.0. Después instalaremos 1.1.0 y repetiremos el mismo caso. Es una comparación controlada: misma página y mismo valor, distinta versión del plugin.

También comprobaremos que `mantenimiento` sigue funcionando. Una **prueba de regresión** revisa una función que ya era correcta para detectar si el cambio la ha estropeado. La prueba del defecto y la de regresión responden a preguntas diferentes y ambas son necesarias.

Ver 1.1.0 en la lista de plugins confirma la versión declarada. No sustituye a comprobar la página desde el navegador.

### 9.3. Conservar una forma de volver atrás

El plugin de este laboratorio no crea tablas ni migra datos entre versiones. En este caso, reinstalar el ZIP 1.0.0 permitiría recuperar el comportamiento anterior del código, incluido su defecto. También conservamos la copia previa del portal.

No debemos generalizar este procedimiento a cualquier aplicación. Si una actualización transforma la base de datos, sustituir solo los archivos puede dejar código y datos incompatibles. La recuperación debe corresponder al alcance del cambio.

Una restauración de una copia antigua tampoco conserva automáticamente las publicaciones hechas después de ella. Esa es otra razón para conocer cuándo se creó la copia y controlar el momento de mantenimiento.

### 9.4. Imagen, aplicación y extensión tienen versiones distintas

La imagen Docker aporta el software inicial del contenedor. WordPress y sus plugins tienen sus propias versiones y parte de sus archivos se conserva en un volumen. Cambiar una etiqueta de imagen no equivale por sí solo a comprobar qué versión de cada componente está instalada.

En la práctica registraremos las versiones efectivas. El script proporcionado `fijar-version.php`, pese a su nombre, **solo muestra las versiones de WordPress y PHP**; no fija, actualiza ni bloquea nada. La versión del plugin se consulta en su ficha del panel.

El archivo opcional `images.lock.env` identifica las imágenes elegidas para el laboratorio. No tendrás que generarlo ni cambiar imágenes durante estas actividades.

**Mini ejercicio 5.** El plugin muestra 1.1.0 en el panel, pero nadie ha probado un valor desconocido. ¿Qué parte de la actualización falta validar? Escribe entrada y salida esperada.

## 10. Obtener e interpretar un informe de acceso

### 10.1. Qué registra el servidor

Un **log de acceso** registra peticiones que recibe el servidor web. Puede contener fecha, recurso solicitado, método HTTP, código de respuesta y otros datos. No es lo mismo que un registro de errores de la aplicación, aunque ambos pueden ayudar a investigar una incidencia.

Los códigos HTTP describen el resultado de cada petición. En esta unidad nos interesan especialmente:

| Código | Interpretación básica | Ejemplo |
|---|---|---|
| 200 | Respuesta correcta | Solicitar una página que existe |
| 404 | Recurso no encontrado | Solicitar el archivo inexistente de nuestra prueba |
| 500 | Error del servidor | Un fallo al procesar una petición que habría que investigar |

No todos los códigos distintos de 200 significan una avería. Por ejemplo, una redirección puede formar parte del funcionamiento normal. Hay que conocer la petición y su contexto.

### 10.2. Qué hace el informe del laboratorio

`lab.py informe` lee los logs conservados del contenedor WordPress original, reconoce líneas de acceso y cuenta sus códigos. Guarda una tabla en `salidas/accesos.md`.

Un ejemplo **ilustrativo**, no un resultado obligatorio, sería:

| Estado | Peticiones |
|---|---:|
| 200 | 30 |
| 404 | 5 |

Eso significa que se han contado esas respuestas en los registros analizados. No significa que hayan entrado 35 personas: una visita puede pedir HTML, CSS e imágenes; una persona puede recargar varias veces y un programa también puede hacer peticiones.

El periodo corresponde a los **logs conservados del contenedor actual**. No es necesariamente «hoy», «desde que instalamos el portal» ni todo el historial del servicio. Si se recrea el contenedor o se limita la conservación de logs, cambia la información disponible.

### 10.3. Lo que podemos concluir y lo que falta investigar

En la práctica generaremos un acceso correcto y otro a una ruta inexistente. Después veremos si aparecen los códigos esperados en el agregado. El informe no muestra qué línea exacta corresponde a cada acción ni permite atribuir todos los 404 a una causa.

Para investigar un problema real revisaríamos las rutas y los momentos de las peticiones en los registros. Un 404 puede deberse a un enlace incorrecto, a un recurso retirado o a la prueba que acabamos de realizar. Su presencia aislada no demuestra un ataque.

No necesitamos direcciones personales ni historiales individuales para este ejercicio. La tarea es interpretar la información disponible y reconocer sus límites.

**Mini ejercicio 6.** Hay 30 respuestas 200 y 5 respuestas 404. ¿Puedes concluir que han visitado la web 35 personas? ¿Qué investigarías antes de atribuir los 404 a un fallo?

## 11. Trabajar con comprobaciones breves y útiles

Cada tarea termina con una evidencia concreta. «Se ejecutó el comando» describe una acción; «los tres títulos reaparecen sin duplicados» describe un resultado. «La copia pesa varios megabytes» no demuestra lo mismo que «he iniciado sesión y editado una entrada en una recuperación independiente».

En las prácticas registraremos esas observaciones en una única plantilla, junto con dos explicaciones breves y un máximo de cuatro capturas. No hace falta una captura por cada clic ni entregar por separado las reflexiones o los mini ejercicios.

El procedimiento que estamos aprendiendo puede aplicarse a otros CMS: identificar el componente, preparar el cambio, conservar lo necesario, actuar y comprobar. Las herramientas concretas pueden variar, pero estas preguntas siguen siendo útiles para administrar un servicio.

## Referencias para consultar

- [WordPress: roles y capacidades](https://wordpress.org/documentation/article/roles-and-capabilities/).
- [WP-CLI: exportación WXR](https://developer.wordpress.org/cli/commands/export/) e [importación WXR](https://developer.wordpress.org/cli/commands/import/).
- [DokuWiki: sintaxis de agregación RSS](https://www.dokuwiki.org/wiki:syntax#rssatom_feed_aggregation).

El funcionamiento de los ayudantes, los scripts CSV, el tema y el plugin se explica a partir de los recursos proporcionados con el laboratorio. Estas referencias son de consulta; no añaden lecturas obligatorias a las ocho horas de la unidad.
