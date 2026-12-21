# UT4. Implantación de CMS: del servicio que necesitamos a la aplicación que funciona

## 1. Empezamos por una necesidad real

### 1.1. Qué cambia respecto a las unidades anteriores

Hasta ahora hemos trabajado con los componentes de una aplicación web: un servidor recibe una petición, ejecuta código y, cuando hace falta, consulta una base de datos. Hemos escrito parte de ese código para comprender cómo se produce la respuesta.

En muchas organizaciones, el trabajo del administrador de sistemas empieza con una petición diferente: «Necesitamos publicar información y que varias personas puedan mantenerla». No siempre resulta razonable programar desde cero el editor, los usuarios, las contraseñas y cada pantalla. Podemos elegir una aplicación que ya resuelva esas funciones y ocuparnos de ponerla en servicio.

**Implantar una aplicación** significa prepararla para un uso concreto: comprobar sus requisitos, instalarla, configurarla, organizar los accesos y verificar su funcionamiento. La elección de la herramienta y las comprobaciones forman parte del trabajo, tanto como su instalación.

### 1.2. El departamento de informática

Imagina un departamento que mantiene las aulas y los servicios informáticos de un centro. Actualmente los avisos se envían por mensajes, los procedimientos están en documentos sueltos y el código se comparte en carpetas con nombres como `portal_final` y `portal_final_nuevo`.

Esto plantea problemas distintos:

| Situación | Problema que aparece | Qué necesitamos |
|---|---|---|
| Se anuncia una revisión de los equipos del aula | Parte del alumnado no encuentra el aviso | Un lugar estable donde consultar noticias y servicios |
| Una técnica nueva debe revisar el portal | Los pasos solo los conoce quien lo instaló | Documentación que se pueda consultar, enlazar y actualizar |
| Dos técnicos modifican el mismo archivo | Cuesta saber qué cambió y cuál es la versión válida | Un historial de cambios y permisos de acceso al proyecto |

Por ejemplo, ante un mantenimiento del aula podríamos preparar tres piezas de información:

- **Aviso:** «El viernes, de 10:00 a 10:20, se revisarán los equipos del aula 2».
- **Procedimiento:** «Comprobar el servicio, realizar la revisión y verificar el acceso al terminar».
- **Cambio del proyecto:** «Actualizar el código del aviso de estado del portal y registrar qué se ha cambiado».

El aviso se dirige a quienes utilizan el servicio. El procedimiento ayuda a quienes lo mantienen. El cambio de código necesita un historial técnico. Esta diferencia explica por qué utilizaremos tres herramientas.

Los ejemplos muestran la finalidad del conjunto. En UT4 crearemos solo una página de servicios, dos páginas breves de wiki y la documentación inicial del repositorio. Los avisos y la adaptación del código se desarrollarán en las siguientes unidades.

## 2. Qué es un CMS y qué aporta

**CMS** son las siglas de *Content Management System*, o **sistema de gestión de contenidos**. Es una aplicación que permite crear, organizar, modificar y publicar contenidos mediante una interfaz de administración.

Piensa en una noticia que contiene un título, un texto y una imagen. En una web escrita manualmente, alguien podría modificar un archivo HTML para publicarla. En un CMS, una persona autorizada introduce esos datos en un editor y la aplicación se ocupa de guardarlos y mostrarlos.

Para entenderlo conviene distinguir tres elementos:

| Elemento | Qué decide | Ejemplo |
|---|---|---|
| Contenido | Qué información se publica | El texto de un aviso de mantenimiento |
| Presentación | Cómo se muestra | Tipografía, estructura de página y colores |
| Permisos | Quién puede actuar sobre ella | Un editor publica; un visitante consulta |

Esta separación permite cambiar el aspecto de un portal sin reescribir todas las noticias y permitir que alguien publique sin darle control completo del servidor.

Un CMS sigue siendo una aplicación web. Necesita un entorno de ejecución, almacena información y debe mantenerse. Instalarlo no elimina las tareas de seguridad, actualización o copia. Las funciones adicionales también introducen dependencias que habrá que revisar.

La elección depende del uso. Para una única página que apenas cambia puede bastar una web estática. Si varias personas publican contenido con frecuencia y necesitan permisos distintos, un CMS puede ahorrar mucho trabajo. Una wiki, a su vez, organiza el contenido pensando en documentación enlazada y edición continuada.

## 3. Las herramientas de nuestro escenario

### 3.1. WordPress: el portal del departamento

WordPress es un CMS con el que podemos construir un portal de páginas y publicaciones. En nuestro escenario será el lugar que consulta una persona para saber qué ofrece el departamento y leer sus avisos.

Tiene dos espacios que conviene distinguir:

- **La parte visible del sitio**, que visita quien consulta una página o una noticia.
- **El panel de administración**, donde una cuenta autorizada crea contenido y configura el sitio.

Estar en el panel o tener una sesión iniciada puede hacer que aparezcan botones y barras que un visitante no ve. Por eso comprobar la página como administradora no sustituye a verla como visitante.

WordPress distingue, entre otros contenidos, **páginas** y **entradas**. Una página suele contener información estable, como los servicios del departamento. Una entrada suele ser una publicación vinculada a un momento, como un aviso de mantenimiento. Ambas se pueden editar desde el CMS.

**Ejemplo de contenido del portal** —es una representación del resultado, no una captura de la interfaz—:

> **Departamento de informática**  
> **Servicios del departamento**  
> Portal: consulta de información y avisos.  
> Documentación: procedimientos para mantener los servicios.  
> Código: archivos y cambios del proyecto gestionados por el equipo técnico.

Más adelante podría aparecer una entrada con el título «Mantenimiento del aula 2». La página de servicios seguiría siendo información estable y la entrada comunicaría esa intervención concreta.

El **tema** determina buena parte de la presentación y los **plugins o extensiones** incorporan funciones. Por ejemplo, una extensión podría mostrar un aviso de estado. En UT4 utilizaremos las funciones básicas; la administración y adaptación de estos componentes se trabajarán después.

En este laboratorio, WordPress ejecuta PHP y utiliza MariaDB. El texto de las publicaciones, los usuarios y muchas opciones se guardan en la base de datos. Los archivos del programa, las extensiones y los archivos subidos tienen su propio almacenamiento.

El siguiente recorrido conecta el CMS con lo aprendido sobre aplicaciones web:

```mermaid
sequenceDiagram
    actor E as Editora
    participant W as WordPress
    participant B as MariaDB
    actor V as Visitante
    E->>W: Guarda una página desde el panel
    W->>W: Comprueba sesión y permisos
    W->>B: Guarda el contenido
    B-->>W: Confirma la operación
    V->>W: Solicita la página publicada
    W->>B: Consulta el contenido
    B-->>W: Devuelve los datos
    W-->>V: Envía la página generada
```

La editora no escribe una instrucción SQL para cada página. El CMS realiza esa operación. El navegador recibe el resultado de la aplicación, igual que ocurría con nuestras páginas PHP.

### 3.2. DokuWiki: la documentación de trabajo

Una **wiki** es un sitio organizado en páginas enlazadas que pueden editar las personas autorizadas. Su utilidad está en mantener conocimiento que evoluciona: cómo revisar un servicio, resolver una incidencia o incorporar a alguien al equipo.

DokuWiki es la aplicación que utilizaremos para ese propósito. Permite crear páginas, relacionarlas mediante enlaces y consultar revisiones. Su formato de edición utiliza una sintaxis propia para indicar títulos, listas y enlaces; no es necesario escribir una página HTML completa.

Por ejemplo, la portada podría contener:

> **Documentación del departamento**  
> Aquí puedes consultar los procedimientos de revisión.  
> **Procedimiento de revisión** → pasos para comprobar el portal.

Al seguir ese enlace llegaríamos a otra página con tres pasos numerados. La portada orienta y el procedimiento explica una tarea concreta. Si un paso cambia, se actualiza la página correspondiente sin repartir otra copia del documento entre todas las personas.

Esta instrucción del editor de DokuWiki crea un enlace interno:

```text
[[procedimiento|Procedimiento de revisión]]
```

`procedimiento` identifica la página de destino y `Procedimiento de revisión` es el texto del enlace que verá el lector. Si el destino todavía no existe, una persona con permiso para crearlo puede seguir el enlace y comenzar su edición.

A diferencia de WordPress, **DokuWiki no necesita un servidor de base de datos para su funcionamiento habitual**: guarda el contenido en archivos. Eso no significa que no almacene datos ni que no necesite copias. Significa que la forma de conservarlos es distinta. Esta comparación nos ayudará a entender por qué no todas las aplicaciones web tienen la misma arquitectura.

### 3.3. Forgejo: el proyecto y su historial

Forgejo es una **forja de desarrollo**: una aplicación web que permite alojar repositorios Git y organizar el trabajo sobre ellos. Puede gestionar incidencias, propuestas de cambio y permisos de colaboración.

Un **repositorio Git** guarda archivos de un proyecto y la historia de sus cambios. Ese historial permite consultar qué se modificó, comparar versiones y recuperar cambios anteriores. Forgejo ofrece el acceso compartido y una interfaz web para trabajar con esos repositorios.

Si ya has utilizado GitHub, la idea te resultará familiar. En este caso instalaremos nuestra propia instancia de Forgejo en el laboratorio. **Git y Forgejo son herramientas diferentes:** Git gestiona el control de versiones; Forgejo aloja repositorios y añade funciones de colaboración.

En la web de Forgejo, un ejemplo de organización del proyecto sería:

| Lugar | Qué encontraría el equipo |
|---|---|
| Organización `departamento` | El espacio compartido del equipo |
| Repositorio `portal` | Los archivos del proyecto y su historial |
| Archivo `README.md` | Qué hace el proyecto y cómo localizar sus servicios |
| Historial de commits | Cambios registrados en esos archivos |
| Propuestas de cambio | Modificaciones que se quieren revisar e integrar |

Una **incidencia** (*issue*) puede describir una necesidad o un problema. Una **propuesta de cambio** (*pull request*) permite revisar una modificación del código antes de integrarla. Por ejemplo: «Añadir un aviso cuando el servicio tenga una incidencia». En UT4 prepararemos el repositorio y sus permisos; en UT6 utilizaremos el recorrido de revisión del código.

Forgejo no será el editor de las noticias del portal. En él guardaremos la documentación técnica y, más adelante, el código que adaptaremos. Las noticias y las cuentas de WordPress seguirán perteneciendo al CMS.

### 3.4. Cómo encajan las tres aplicaciones

| Herramienta | Pregunta a la que responde | Ejemplo de uso |
|---|---|---|
| WordPress | ¿Qué información ofrece el departamento? | Leer sus servicios y avisos |
| DokuWiki | ¿Cómo se realiza una tarea? | Consultar un procedimiento |
| Forgejo | ¿Qué cambió en el proyecto y quién puede modificarlo? | Revisar el historial de un archivo |

Son aplicaciones independientes dentro del mismo escenario. **No comparten automáticamente usuarios, contraseñas ni contenidos.** Crear una cuenta en WordPress no crea otra en Forgejo. En esta unidad comparten el equipo y la infraestructura de laboratorio, además del propósito de trabajo.

WordPress y DokuWiki representan dos tipos de gestión de contenidos. Forgejo aporta la gestión del proyecto. Aunque algunas funciones puedan solaparse —Forgejo también ofrece documentación asociada a repositorios—, aquí usamos cada herramienta con una finalidad concreta y limitada.

**Mini ejercicio 1.** El departamento quiere noticias, un manual de recuperación y revisión del código PHP. Asigna cada necesidad a una herramienta y explica una decisión en dos frases.

## 4. Antes de instalar: uso, mantenimiento y licencias

Una vez sabemos qué problema resuelve cada herramienta, tenemos que decidir **cómo vamos a utilizarla y bajo qué condiciones**. Esto explica por qué las licencias forman parte de la selección de una aplicación.

Podemos instalar el software en un equipo que administramos o utilizar un servicio alojado por un proveedor. En una instalación propia asumimos la configuración, las actualizaciones y la conservación de los datos. En un servicio alojado, parte de ese trabajo lo realiza el proveedor según las condiciones contratadas. En el laboratorio utilizaremos instalaciones propias.

Una **licencia de software** establece condiciones para utilizar, estudiar, modificar o distribuir un programa. El software libre permite esas libertades conforme a su licencia, pero no implica que alojarlo, mantenerlo o recibir soporte no cueste dinero.

WordPress utiliza GPLv2 o posterior; DokuWiki se distribuye bajo GPLv2; las versiones actuales de Forgejo utilizadas en este escenario emplean GPLv3 o posterior. No necesitas memorizar cláusulas: debes identificar la licencia del programa y saber que una modificación o redistribución puede implicar condiciones que hay que respetar.

Ahora imagina que el departamento publica una fotografía y un procedimiento. La licencia del CMS **no decide por sí sola** si otras personas pueden reutilizar esa fotografía o ese texto. Hay dos decisiones distintas:

| Decisión | A qué afecta | Ejemplo |
|---|---|---|
| Licencia del programa | El software que instalamos | Condiciones de uso y distribución de DokuWiki |
| Licencia del contenido | Los textos, imágenes y documentos publicados | Condiciones para reutilizar un procedimiento propio |

Esta diferencia aparecerá en el instalador de DokuWiki, que permite seleccionar una licencia para el contenido. Estaremos tomando una decisión sobre los textos de nuestra wiki; no cambiando la licencia del programa.

Por tanto, el inventario del laboratorio recogerá la finalidad de la herramienta, su licencia de software y dónde conserva la información. La licencia elegida para los textos de la wiki se anotará por separado. Utilizaremos contenido ficticio y propio para centrarnos en estos conceptos.

**Mini ejercicio 2.** Una aplicación es GPL y se ofrece como servicio de pago. ¿Es contradictorio? ¿Qué deberías mirar antes de reutilizar una imagen publicada en su portal?

## 5. Qué hay debajo de las aplicaciones

### 5.1. Aplicación, servidor y almacenamiento

Al abrir una URL vemos una aplicación, pero para que responda necesitan colaborar varios componentes. El servidor recibe la petición; la aplicación decide qué hacer; el almacenamiento conserva la información que se necesita entre peticiones.

En nuestro laboratorio estos componentes se distribuyen así:

| Aplicación | Cómo se ejecuta en el laboratorio | Dónde conserva sus datos |
|---|---|---|
| WordPress | Contenedor con servidor web y PHP; consulta otro servicio llamado `db` | MariaDB y archivos de WordPress |
| DokuWiki | Contenedor con servidor web, PHP y la wiki | Archivos de contenido y configuración |
| Forgejo | Contenedor con el servicio web de Forgejo | Repositorios, configuración y base de datos SQLite |

**MariaDB** es un sistema gestor de bases de datos que funciona como un servicio separado. **SQLite** es un motor de base de datos integrado en la aplicación que guarda la base de datos en un archivo. En Forgejo elegimos SQLite para este laboratorio pequeño; no necesitamos levantar otro servidor de base de datos.

Que Forgejo y DokuWiki no tengan un contenedor separado de base de datos no significa que sus datos estén solo en memoria. Siguen necesitando almacenamiento persistente.

### 5.2. Un mapa del laboratorio

```mermaid
flowchart TD
    N["Navegador del equipo"] -->|"localhost:8080"| W["WordPress"]
    N -->|"localhost:8081"| K["DokuWiki"]
    N -->|"localhost:3000"| F["Forgejo"]
    W -->|"db:3306 · red interna"| D["MariaDB"]
    W --> A["Archivos de WordPress"]
    D --> B["Datos de MariaDB"]
    K --> C["Páginas y configuración de la wiki"]
    F --> G["Repositorios, SQLite y configuración"]
```

Las flechas del navegador representan acceso HTTP. La conexión de WordPress a MariaDB es una comunicación interna distinta. Los cuatro destinos inferiores representan información que debemos conservar; en el laboratorio se almacena en volúmenes.

### 5.3. Puertos: la entrada al servicio

Varios servicios pueden funcionar en el mismo equipo. El **puerto** permite distinguir a cuál se dirige una conexión. En `http://localhost:8080`, `localhost` identifica el equipo desde el que se hace la petición y `8080` indica el puerto al que se conecta el navegador.

Dentro de un contenedor, el servicio puede utilizar otro puerto. Docker permite publicar un puerto del equipo y dirigir sus conexiones al puerto interno del contenedor.

Por ejemplo:

```yaml
ports:
  - '127.0.0.1:8080:80'
```

Se interpreta de izquierda a derecha:

| Parte | Significado |
|---|---|
| `127.0.0.1` | La publicación queda limitada al propio equipo |
| `8080` | Puerto del equipo al que se conecta el navegador |
| `80` | Puerto donde escucha el servicio dentro del contenedor |

WordPress y la wiki no tienen por qué escuchar en el mismo puerto interno. La imagen de DokuWiki que usamos escucha en 8080, por eso su publicación es `127.0.0.1:8081:8080`.

Estos accesos son **locales**. Que una página sea legible por un visitante sin iniciar sesión no significa que sea accesible desde Internet. Son dos dimensiones diferentes: alcance de red y permiso de lectura.

Si el laboratorio se ejecuta en un servidor remoto, `localhost` en el navegador de tu portátil seguirá señalando a tu portátil. Haría falta preparar acceso a ese servidor, por ejemplo con un túnel. Las prácticas suponen que navegador y laboratorio se utilizan en el equipo local con la configuración proporcionada.

### 5.4. La red interna y el significado de localhost

Compose crea una red para los servicios del proyecto. En esa red se pueden localizar por su nombre de servicio. Por eso WordPress utiliza `db:3306` para conectarse a MariaDB.

`localhost` siempre se refiere al entorno desde el que se hace la conexión. Desde el navegador del equipo es el propio equipo. Desde el contenedor WordPress, es ese contenedor. Usar `localhost:3306` dentro de WordPress buscaría allí la base de datos, aunque MariaDB esté en otro contenedor.

MariaDB no necesita publicar un puerto al equipo para que WordPress la consulte por la red interna. El navegador accede al CMS; es el CMS el que accede a sus datos.

**Mini ejercicio 3.** Si WordPress usa `localhost:3306` como servidor de base de datos y ambos servicios están en contenedores distintos, ¿qué cambiarías y por qué?

### 5.5. Imágenes, contenedores y volúmenes

Una **imagen** contiene el software de partida para crear un contenedor. Un **contenedor** es una instancia de ejecución creada a partir de esa imagen. Los contenidos que añadimos mientras trabajamos no se incorporan automáticamente a la imagen.

Un **volumen** permite conservar datos independientemente del ciclo de vida del contenedor. En el laboratorio aparecen estos nombres:

| Volumen | Qué conserva |
|---|---|
| `db_data` | Base de datos de WordPress |
| `wp_data` | Archivos de WordPress, temas, plugins y archivos subidos |
| `wiki_data` | Contenido y configuración persistente de la wiki |
| `forgejo_data` | Repositorios y datos de Forgejo, incluida SQLite |

Detener un contenedor no borra esos volúmenes. Incluso cuando un contenedor se sustituye, puede volver a utilizar el mismo volumen. Por eso una publicación debería seguir existiendo al parar y arrancar el laboratorio.

Esa persistencia no equivale a una copia de seguridad. Si eliminamos o dañamos el volumen, los datos pueden perderse. En UT5 trabajaremos las copias y su recuperación. De momento comprobaremos que la configuración conserva la información entre paradas.

## 6. Qué recibimos preparado y qué hacemos nosotros

### 6.1. El laboratorio como punto de partida

Para desplegar todo desde cero habría que elegir imágenes, conectar servicios, preparar almacenamiento y resolver detalles de cada aplicación. Ya hemos trabajado fundamentos de despliegue en UT1. Ahora recibimos esa preparación para dedicar el tiempo a **implantar y comprender las aplicaciones**.

El reparto de trabajo es el siguiente:

| Se proporciona | Debes comprender o realizar |
|---|---|
| Archivo Compose con servicios y volúmenes | Identificar las aplicaciones, sus conexiones y su persistencia |
| Configuración para comunicarse con MariaDB | Explicar por qué WordPress se conecta a `db` |
| Puertos de acceso local | Relacionar cada URL con su servicio |
| Ayudante para iniciar y detener | Saber qué operación estás solicitando y comprobar su resultado |
| Software de las aplicaciones | Completar asistentes, crear cuentas y configurar su uso |
| Plantillas de documentación | Publicar contenido, verificar permisos y registrar resultados |

No se espera que escribas todo el Compose ni que memorices todos sus parámetros. Sí se espera que puedas leer las partes que explican el funcionamiento del escenario.

### 6.2. Cómo leer compose.yml sin perderse

El archivo está escrito en **YAML**, un formato de configuración que utiliza la indentación para organizar información. Dentro de `services:` aparecen los servicios. Las claves que están debajo de cada uno describen su configuración.

En nuestro archivo encontrarás cinco servicios, pero no cinco aplicaciones que tengas que administrar:

| Servicio | Función |
|---|---|
| `db` | MariaDB para WordPress |
| `wordpress` | Portal |
| `wiki` | DokuWiki |
| `forgejo` | Forja de desarrollo |
| `cli` | Herramienta de línea de comandos para tareas puntuales de WordPress |

`cli` pertenece al perfil `herramientas`. No queda funcionando como otro sitio web al arrancar normalmente el laboratorio. Se utilizará para operaciones concretas en unidades posteriores. `wiki` y `forgejo` están agrupados bajo el perfil `completo`, que activa el ayudante de arranque.

En una primera lectura céntrate en estas claves:

| Clave | Qué debes buscar |
|---|---|
| `image` | Software con el que se crea el contenedor |
| `environment` | Valores de configuración que recibe el servicio |
| `ports` | Accesos publicados al equipo |
| `volumes` | Datos persistentes y rutas donde los utiliza la aplicación |
| `depends_on` | Dependencias que condicionan el arranque |
| `healthcheck` | Comprobación automática del estado de un servicio |

WordPress espera a que `db` cumpla su comprobación de salud. Es una forma de evitar que la aplicación intente utilizar una base de datos que todavía se está preparando. Aun así, un servicio marcado como saludable no demuestra que nuestros contenidos y permisos estén correctamente configurados: eso lo comprobaremos nosotros.

El siguiente fragmento reúne **algunas líneas** del servicio WordPress del laboratorio; no sustituye al archivo completo:

```yaml
wordpress:
  image: ${WP_IMAGE:-wordpress:php8.3-apache}
  environment:
    WORDPRESS_DB_HOST: db:3306
    WORDPRESS_DB_NAME: wordpress
    WORDPRESS_DB_USER: wordpress
    WORDPRESS_DB_PASSWORD: ${DB_PASSWORD}
  ports:
    - '127.0.0.1:${WP_PORT:-8080}:80'
  volumes:
    - wp_data:/var/www/html
```

`wp_data:/var/www/html` significa que el volumen llamado `wp_data` se utiliza en esa ruta del contenedor. `${DB_PASSWORD}` toma el valor de una variable. `${WP_PORT:-8080}` utiliza `WP_PORT` y, si no tiene valor, emplea 8080. En el archivo completo también verás `&wp_env` y `*wp_env`: sirven para reutilizar un bloque de configuración y no repetirlo. Basta con reconocer su función.

### 6.3. Qué hace lab.py

`lab.py` es un pequeño programa que se ejecuta en tu equipo y reúne operaciones repetidas. Utiliza Docker Compose; no es otro servidor ni una aplicación web del departamento.

| Comando | Qué hace | Qué no demuestra por sí solo |
|---|---|---|
| `python3 lab.py iniciar` | Crea `.env` con claves locales de base de datos si no existe | Que las aplicaciones estén instaladas y configuradas |
| `python3 lab.py arrancar` | Solicita a Compose que cree o arranque los servicios del escenario | Que todos sus asistentes y permisos estén preparados |
| `python3 lab.py estado` | Muestra el estado de los contenedores | Que las funciones de las aplicaciones sean correctas |
| `python3 lab.py parar` | Detiene los servicios conservando los datos | Que exista una copia de seguridad |

El nombre del proyecto Compose es `iaw_departamento`. Permite agrupar contenedores, red y volúmenes de este laboratorio. Usaremos el ayudante para mantener ese nombre y evitar crear por error otro entorno mediante órdenes distintas.

Las claves de `.env` sirven para conectar los servicios con la base de datos. **No son las cuentas administradoras** que crearás en WordPress, DokuWiki y Forgejo. Cada aplicación gestiona sus propias cuentas.

Si la profesora proporciona `images.lock.env`, el ayudante lo utiliza para trabajar con imágenes concretas ya seleccionadas. Ese archivo identifica versiones de imágenes; no tienes que generarlo para realizar la práctica.

## 7. Completar la implantación: configuración, publicación y seguridad

### 7.1. Del contenedor al servicio utilizable

Al arrancar un contenedor tenemos el software ejecutándose. Puede faltar todavía indicar el nombre del sitio, crear la primera cuenta, decidir quién puede registrarse y publicar contenido.

Los asistentes iniciales realizan parte de esa configuración. Algunas opciones afectan a la presentación, como el título del sitio; otras determinan su funcionamiento, como la URL o el tipo de almacenamiento; otras afectan al acceso, como el registro libre.

Una URL incorrecta puede hacer que los enlaces o las redirecciones apunten a otro destino. Un permiso demasiado amplio puede permitir cambios a quien solo debería consultar. Por eso hay que comprender qué representa cada opción antes de aceptar el asistente.

### 7.2. Publicar contenido

Publicar una página significa hacerla disponible para quienes tengan permiso para consultarla. Un **borrador** puede estar guardado y ser visible para quien lo edita sin estar publicado para los visitantes.

En WordPress crearemos una página de servicios y la publicaremos. En DokuWiki crearemos una portada y un procedimiento enlazado. La prueba será abrir sus direcciones sin sesión administrativa y comprobar que se ve el contenido esperado.

Hay que separar dos ideas: publicar contenido dentro de una aplicación y exponer esa aplicación en una red. Aquí el servicio responde por HTTP en nuestro equipo; no estamos configurando un despliegue público en Internet.

### 7.3. Autenticación, autorización y registro

La **autenticación** identifica a la persona que accede: por ejemplo, mediante usuario y contraseña. La **autorización** determina qué puede hacer una vez identificada. Una cuenta válida puede tener permiso para leer y carecer de permiso para escribir.

El **registro** es la posibilidad de crear una cuenta. Si una wiki permite escribir a cualquier usuario registrado y además cualquiera puede registrarse, la restricción de escritura es mucho más débil de lo que quizá pretendíamos. Por eso revisaremos tanto los permisos como el registro libre.

DokuWiki utiliza **ACL**, siglas de *Access Control List* o lista de control de acceso. Son reglas que relacionan usuarios o grupos con permisos sobre páginas. `@ALL` representa a todo el mundo, incluidos visitantes; `@user` es el grupo habitual de usuarios registrados. El permiso concedido a ese grupo se debe ajustar a la tarea que van a realizar.

El principio de **mínimo privilegio** consiste en conceder solo los permisos necesarios. Leer un procedimiento no exige poder modificarlo; editar un archivo del proyecto no exige administrar todo Forgejo.

### 7.4. Cómo comprobar un permiso

Una **prueba positiva** comprueba que una operación permitida funciona. Una **prueba negativa** comprueba que una operación no permitida se rechaza.

| Caso | Cuenta o sesión | Resultado esperado |
|---|---|---|
| Publicar una página del portal | Administradora | Se publica |
| Leer esa página | Visitante | Se puede consultar |
| Guardar cambios sin permiso | Visitante | La operación no se permite |
| Enviar código al repositorio | Técnico con escritura | El envío se acepta |
| Enviar código al repositorio | Usuario con lectura | El envío se rechaza |

La cuenta administradora suele tener muchos permisos y no sirve para comprobar todas las restricciones. Una ventana privada permite consultar sin utilizar la sesión de la ventana normal. No supongas que dos ventanas privadas mantienen cuentas separadas: pueden compartir la misma sesión privada. Cierra sesión cuando cambies de usuario de prueba.

**Mini ejercicio 4.** Una captura muestra que la administradora puede editar una página. Propón una segunda prueba que aporte información sobre seguridad y escribe el resultado esperado.

## 8. Preparar el proyecto en Forgejo

### 8.1. Cuenta, organización, equipo y repositorio

Estos nombres designan elementos diferentes:

| Elemento | Qué representa | Ejemplo |
|---|---|---|
| Cuenta | Una identidad que puede iniciar sesión | `tecnico` |
| Organización | Un espacio que agrupa proyectos y miembros | `departamento` |
| Equipo | Un grupo de miembros con permisos sobre proyectos asignados | `mantenimiento` |
| Repositorio | Archivos e historial de un proyecto | `portal` |

Crearemos una cuenta `responsable` para administrar el laboratorio y dos cuentas normales: `tecnico` y `lector`. Son identidades ficticias para probar comportamientos diferentes; un mismo alumno realizará las pruebas cambiando de cuenta.

El equipo `mantenimiento` tendrá escritura sobre `portal`. El equipo `consulta` tendrá lectura. El repositorio será privado, de modo que no bastará con conocer su URL para consultarlo sin autorización.

### 8.2. El archivo README y el proyecto local

Un `README.md` explica el proyecto a quien llega por primera vez. La extensión `.md` indica Markdown, un formato de texto que permite escribir títulos, listas y enlaces. Forgejo lo presenta de forma legible en la página del repositorio.

Nuestra carpeta `proyecto` contendrá ese README y, más adelante, los fuentes de la adaptación del portal. No será una copia de todos los contenedores ni de los datos del CMS.

Conviene distinguir el **repositorio local**, situado en tu carpeta de trabajo, del **repositorio remoto**, alojado en Forgejo. En este laboratorio ambos están en el mismo equipo físico, pero siguen siendo repositorios distintos: uno está en tu carpeta y otro lo sirve la aplicación Forgejo.

### 8.3. Guardar y enviar cambios

Cuando editas un archivo, cambia tu copia de trabajo. `git add` prepara los cambios que quieres registrar. `git commit` crea un registro local. `git push` envía los commits al repositorio remoto.

```mermaid
sequenceDiagram
    participant A as Archivo de trabajo
    participant P as Cambios preparados
    participant L as Historial Git local
    participant F as Repositorio en Forgejo
    A->>P: git add
    P->>L: git commit
    L->>F: git push
    F-->>L: Acepta o rechaza según permisos
```

Un **commit** incluye una descripción del cambio y un identificador. No equivale a enviarlo al servidor. Un **clone** crea una copia local de un repositorio remoto con su historial.

Una cuenta con lectura puede clonar y modificar sus archivos locales. Puede incluso hacer commits en esa copia. Lo que no debe poder hacer es enviar esos cambios al repositorio compartido si no tiene escritura. Esta diferencia será la base de la prueba negativa de la práctica 2.

Además, el nombre y correo configurados con `git config` identifican la autoría de los commits; no son las credenciales de acceso a Forgejo. La autenticación se realiza cuando Git se comunica con el servidor y este solicita usuario y contraseña.

### 8.4. Qué información no debe entrar en Git

El proyecto no debe contener `.env`, contraseñas ni copias completas del CMS. `.gitignore` indica archivos que Git debe ignorar cuando todavía no están versionados. No elimina del historial algo que ya se haya confirmado.

Antes de hacer commit, `git status` muestra los archivos afectados y `git diff` permite revisar los cambios. Si una clave se publica por error, borrarla de la última versión no elimina su exposición en la historia: habrá que sustituirla.

El historial del proyecto tampoco sustituye a una copia de WordPress. Una noticia guardada en MariaDB no aparece en Git simplemente porque tengamos un repositorio llamado `portal`.

**Mini ejercicio 5.** Un alumno tiene tres commits en su equipo y Forgejo muestra solo dos. ¿Qué operación puede faltar? ¿Por qué no debes responder «copia la carpeta del servidor»?

## 9. Saber si la implantación está preparada

### 9.1. Comprobar por capas

Cuando algo falla, ayuda identificar qué parte estamos observando:

| Comprobación | Qué permite averiguar |
|---|---|
| ¿Docker responde y el contenedor está iniciado? | Si existe un problema de ejecución |
| ¿La URL llega al servicio correcto? | Si el puerto y la dirección son coherentes |
| ¿La aplicación muestra el contenido esperado? | Si la configuración y publicación funcionan |
| ¿Cada cuenta realiza solo las operaciones permitidas? | Si la autorización responde al requisito |
| ¿El contenido permanece al parar y arrancar? | Si se conserva entre esas operaciones |

Los **logs** son registros de mensajes y operaciones que pueden ayudar a localizar un fallo. Por ejemplo, que el navegador no conecte al puerto requiere una comprobación distinta de que WordPress responda con un error de acceso a la base de datos.

Una captura de la portada aporta una evidencia concreta, pero no prueba todos esos puntos. Para saber que un permiso funciona debemos usar la cuenta adecuada y realizar la operación que queremos comprobar.

### 9.2. Documentar para otra persona

La documentación mínima debe permitir saber qué aplicaciones se han implantado, en qué direcciones se utilizan, dónde conservan sus datos y qué pruebas se han realizado.

Una tabla de pruebas útil indica **acción, resultado esperado y resultado observado**. «Funciona todo» no permite saber qué se ha comprobado. «El lector pudo clonar y recibió una denegación al intentar hacer push» identifica una conducta concreta.

En las prácticas recogeremos esa información en el inventario y en una plantilla breve. Las reflexiones de los enunciados te ayudarán a entender las decisiones; no necesitas convertir cada una en otro documento.

**Mini ejercicio 6.** Ordena estas acciones y justifica la última: publicar una página, comprobar como visitante, instalar el CMS, configurar los permisos. ¿Qué añade comprobar de nuevo después de reiniciar?

## Referencias para consultar

- [WordPress: características y funciones](https://wordpress.org/about/features/).
- [WordPress: documentación](https://wordpress.org/documentation/).
- [DokuWiki: información del proyecto](https://www.dokuwiki.org/dokuwiki) e [imagen Docker oficial](https://github.com/dokuwiki/docker).
- [Forgejo: documentación](https://forgejo.org/docs/) e [instalación mediante Docker](https://forgejo.org/docs/v15.0/admin/installation/docker/).
- Licencias: [WordPress](https://wordpress.org/about/license/), [DokuWiki](https://www.dokuwiki.org/license) y [Forgejo](https://forgejo.org/faq/).

Son referencias de consulta. La lectura obligatoria y las tareas se organizan con estos apuntes y las prácticas de la unidad.
