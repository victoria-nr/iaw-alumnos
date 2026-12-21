# Práctica 1. Poner en marcha el portal y la wiki del departamento

## Objetivo y tiempo

En esta práctica asumirás el papel de quien implanta los servicios web de un departamento de informática. Prepararás **un portal con WordPress y una wiki con DokuWiki**, y comprobarás que se pueden utilizar según los permisos previstos.

Dispones de **3 horas**, incluidas la lectura guiada, las comprobaciones y las anotaciones. Esta práctica y la siguiente forman **una única entrega de UT4**.

Al terminar debes poder explicar:

- qué necesidad resuelve cada CMS;
- qué componentes utiliza el laboratorio para ejecutarlo;
- qué parte de la instalación has completado tú;
- quién puede leer y modificar el contenido;
- qué prueba demuestra que ese contenido se conserva.

## El encargo del departamento

El departamento necesita presentar sus servicios y disponer de instrucciones de trabajo que no dependan de una persona concreta. Por ejemplo, quien consulta el portal debe poder saber dónde encontrar información, documentación y código; quien mantiene el servicio necesita un procedimiento para revisarlo.

El resultado de esta práctica será pequeño:

| Aplicación | Contenido que prepararás | Para qué sirve |
|---|---|---|
| WordPress | Página «Servicios del departamento» | Orientar a quien consulta los servicios |
| DokuWiki | Portada `start` y página `procedimiento` | Localizar y consultar los pasos de revisión |

No hace falta diseñar una web completa. La tarea es implantar dos formas de gestionar contenido y demostrar que su configuración funciona.

## Cómo se ha preparado el laboratorio

Recibirás un archivo `compose.yml` que describe el entorno. En él ya están elegidas las imágenes, las conexiones, los puertos y los volúmenes necesarios. Se proporciona esta preparación para que puedas dedicar el tiempo a comprender y configurar las aplicaciones.

El laboratorio contiene:

- **`wordpress`**, el portal, con su servidor web y PHP.
- **`db`**, el servicio MariaDB que utiliza WordPress.
- **`wiki`**, DokuWiki, que conserva su contenido en archivos.
- **`forgejo`**, el servicio de repositorios que configurarás en la práctica 2.
- **`cli`**, una herramienta para operaciones puntuales de WordPress que utilizaremos después; no es otro sitio web.

El ayudante `lab.py` es un programa python que se te proporciona para simplificar algunas tareas, es un programa que ejecuta las operaciones habituales de Compose con el nombre de proyecto `iaw_departamento`. También prepara las claves locales de base de datos. No tendrás que modificarlo, simplemente ejecutarlo cuando se te indique. Lee atentamente el README.md que se te proporciona, allí tienes las distintas formas de ejecutarlo.

### Qué se te proporciona y cuál es tu trabajo

| Preparación incluida | Trabajo que realizarás |
|---|---|
| Servicios definidos y conectados | Observar el Compose y relacionarlo con las aplicaciones |
| Puertos y almacenamiento previstos | Identificar las URL y qué datos deben conservarse |
| Software preparado para arrancar | Completar los asistentes y la configuración inicial |
| Plantilla para recoger resultados | Publicar contenido, probar los accesos y explicar los resultados |

**Arrancar el laboratorio no completa la práctica.** El software todavía necesita decisiones de configuración, contenido y comprobaciones. Esa es la parte de la implantación que vas a realizar.

## Materiales y forma de trabajo

Necesitas Docker iniciado, Compose v2, Git, Python 3.9 o posterior y un navegador. En Windows utiliza la terminal WSL2 preparada para trabajar con Docker.

### Cómo trabajar en UT4, UT5 y UT6

#### 1. Un laboratorio y una rama para las seis prácticas

Desde la raíz de tu repositorio privado de entregas en GitHub, actualiza `main` y crea la rama de trabajo al empezar UT4:

```bash
git switch main
git pull --ff-only
git switch -c ut4-ut6-departamento-web
```

Descarga [departamento-web.zip](recursos/departamento-web.zip), descomprímelo y coloca la carpeta en **`unidades/UT4/practicas/departamento-web/`**. `compose.yml` y `lab.py` deben quedar directamente dentro de esa carpeta. Usa el mismo laboratorio y la misma rama de GitHub durante las seis prácticas. Cuando vuelvas al laboratorio desde otra rama, entra en `ut4-ut6-departamento-web` con `git switch ut4-ut6-departamento-web`, desde la raíz de tu repositorio de entregas.

Si los recursos incluyen `images.lock.env`, déjalo junto a `compose.yml`. Si lo recibes por separado, cópialo a esa misma carpeta. `lab.py` usa automáticamente las referencias de imagen del archivo. Conserva el entorno durante las tres unidades.

#### 2. Registra el progreso con la plantilla de evidencias

Al empezar cada unidad, descomprime su plantilla y guarda `evidencias-UT4.md`, `evidencias-UT5.md` o `evidencias-UT6.md`, según corresponda, en `unidades/UT4/practicas/departamento-web/`, junto a `compose.yml`. Usa un solo archivo por unidad.

- **Al terminar la práctica 1**, guarda los resultados comprobados y deja pendientes los apartados de la práctica 2. Haz commit y push antes de empezar la segunda práctica.
- **Al terminar la práctica 2**, completa esa misma plantilla. Haz otro commit y push en la misma rama y usa esa versión final del Markdown para preparar el ZIP de AULES.

Ejecuta estos comandos desde la **raíz de tu repositorio privado de entregas**. Antes del primer commit, comprueba las exclusiones del apartado siguiente y añade también los archivos base del laboratorio. El primer envío se hace con `git push -u origin ut4-ut6-departamento-web`. En los siguientes basta con `git push`.

Por ejemplo, al terminar la práctica 1 de UT5:

```bash
git status
git add -- unidades/UT4/practicas/departamento-web/evidencias-UT5.md
git diff --cached --stat
git commit -m "UT5 P1: registra las pruebas de administración del portal"
git push
```

Tras el primer envío, abre en GitHub **una única pull request en borrador** desde `ut4-ut6-departamento-web` hacia `main`. Los envíos siguientes actualizarán esa misma propuesta. Al finalizar UT6, márcala como lista para revisión y espera la indicación de la profesora para fusionarla.

#### 3. Comprueba en qué repositorio estás trabajando

Para el seguimiento en **GitHub**, trabaja desde la raíz de tu repositorio de entregas. Para los ejercicios de **Forgejo**, usa `departamento-web/proyecto` cuando se indique en el enunciado. Allí se crea un repositorio Git propio en UT4, práctica 2, que se usa de nuevo en UT6 con las ramas de Forgejo indicadas en cada paso.

Antes del primer `git add` en GitHub, abre el `.gitignore` de `departamento-web`, junto a `compose.yml`. Comprueba que incluye estas dos líneas y añádelas si faltan:

```gitignore
/proyecto/
/prueba-lectura/
```

Así, el repositorio de Forgejo y el clon de prueba se quedan fuera del Git de entregas. Respeta las exclusiones existentes, como `.env`, `copias/` y `salidas/`. Revisa con `git status` qué vas a incluir antes de cada commit.

#### 4. Entrega un ZIP en AULES al acabar cada unidad

Al terminar la **práctica 2 de cada unidad**, prepara un único ZIP con la plantilla final y los archivos y capturas que enumera el enunciado. Sube el ZIP a la tarea correspondiente de **AULES**. Puedes guardarlo en `salidas/`, que se queda fuera del repositorio de GitHub. En la plantilla puedes indicar el nombre del archivo o de la captura que acredita cada resultado. Conserva las credenciales fuera de la plantilla y de la entrega.

El README del laboratorio sirve como referencia técnica. Este enunciado explica el recorrido de aprendizaje. Las preguntas de «Comprueba que lo entiendes» se responden durante el trabajo o se comentan en clase; **no generan una entrega adicional**.

## 1. Observar el laboratorio y arrancarlo — 35 minutos

### 1.1. Reconocer los archivos antes de ejecutar órdenes

Abre la carpeta `departamento-web` en VS Code. Localiza:

| Archivo o carpeta | Para qué lo utilizaremos |
|---|---|
| `compose.yml` | Descripción de servicios, conexiones y almacenamiento |
| `lab.py` | Ayudante de arranque, parada y otras operaciones |
| `.env.example` | Ejemplo de variables; no contiene tus claves reales |
| `proyecto/README.md` | Documento que completarás y después enviarás a Forgejo |
| `datos/` y `scripts/` | Recursos preparados para tareas de las siguientes unidades |

Los archivos que empiezan por punto pueden no aparecer en algunas vistas del explorador. No confundas `.env.example` con `.env`: el segundo lo creará el ayudante con valores propios de tu instalación.

### 1.2. Hacer una lectura dirigida del Compose

Abre `compose.yml` y recorre las claves que aparecen debajo de `services:`. No necesitas comprender todas las opciones. Busca estas cinco relaciones:

1. **Aplicación y base de datos:** en `wordpress`, localiza `WORDPRESS_DB_HOST: db:3306`. Busca después el servicio `db`. ¿Por qué la conexión utiliza ese nombre?
2. **Acceso desde el navegador:** localiza `ports` de WordPress y DokuWiki. Relaciona 8080 con el portal y 8081 con la wiki. El último número de cada línea es el puerto interno del contenedor.
3. **Datos persistentes:** encuentra `wp_data`, `db_data` y `wiki_data`. ¿Cuál guarda la base de datos y cuál los archivos del portal?
4. **Orden de preparación:** observa `depends_on` y `healthcheck`. WordPress espera a que MariaDB esté preparada para responder.
5. **Herramientas del conjunto:** localiza Forgejo y el perfil `herramientas` de `cli`. Forgejo se iniciará ya, aunque su configuración corresponda a la siguiente práctica. `cli` no tiene que permanecer en ejecución.

Puedes consultar la explicación de estas claves en los [apuntes](apuntes.md). Deja el Compose tal como se proporciona: el objetivo de esta lectura es comprenderlo, no cambiar puertos o servicios para esta actividad.

### 1.3. Iniciar y comprobar

Abre una terminal **dentro de `departamento-web`**, donde están `lab.py` y `compose.yml`. Ejecuta una orden cada vez y observa qué ocurre:

```bash
python3 lab.py iniciar
```

Esta orden crea `.env` con claves locales de base de datos si todavía no existe. No crea tus cuentas de WordPress o DokuWiki. Evita mostrar el contenido de ese archivo en capturas o entregas.

```bash
python3 lab.py arrancar
```

Esta orden solicita a Docker Compose que cree o arranque los servicios del escenario. La primera vez puede descargar las imágenes. Ver actividad en la terminal indica que el entorno se está preparando; todavía no significa que las aplicaciones estén configuradas para el departamento.

```bash
python3 lab.py estado
```

Comprueba que los servicios habituales aparecen iniciados. MariaDB puede necesitar un breve tiempo de preparación. La herramienta `cli` no tiene que aparecer como un servicio permanente.

```bash
python3 lab.py parar
```

Esta orden solicita a Docker Compose que detenga los contenedores conservando los datos. Cuando no quieras seguir trabajando **recuerda ejecutar esta orden** para que los contenedores se detengan correctamente y que los volúmenes queden en un estado correcto. **No apagues simplemente el ordenador**.

**Comprueba que lo entiendes:** ¿qué parte hemos preparado hasta ahora y qué falta para que una persona pueda consultar una página del departamento? ¿Por qué el navegador no necesita conectarse directamente a MariaDB?

## 2. Completar la implantación de WordPress — 45 minutos

### 2.1. Pasar del software al portal del departamento

Abre <http://localhost:8080>. El contenedor proporciona el software y la conexión a la base de datos; el asistente te permite identificar el sitio y crear su primera cuenta administradora.

Completa el asistente con:

- título **Departamento de informática**;
- una cuenta administradora propia para este laboratorio;
- correo ficticio `admin@example.test`;
- una contraseña que no reutilices de tus cuentas personales y que guardes solo en tu equipo.

El correo es un dato de prueba. Esta práctica no requiere configurar envío de correo. Si el asistente ya se completó anteriormente, accede con la cuenta creada y revisa los ajustes; no reinstales para repetirlo.

### 2.2. Decidir cómo se utilizará el sitio

Desde el panel, entra en **Ajustes → Generales**. Comprueba el título, conserva las URL `http://localhost:8080` y verifica que el registro libre está desactivado.

El título identifica el portal. Las URL se utilizan para generar enlaces y redirecciones. Desactivar el registro libre permite que el alta de usuarios quede bajo control de quien administra la aplicación.

Mantén los enlaces permanentes simples. Nos permiten acceder a las páginas sin añadir una configuración de direcciones más compleja. No necesitas instalar temas ni plugins en esta práctica.

### 2.3. Publicar una página con una finalidad concreta

En **Páginas → Añadir nueva**, crea **Servicios del departamento**. Puedes utilizar este contenido inicial y adaptarlo con tus palabras:

> **Portal:** información y avisos del departamento.  
> **Documentación:** procedimientos para revisar y mantener los servicios.  
> **Código:** archivos e historial del proyecto gestionados por el equipo técnico.

Publica la página y utiliza **Ver página** para abrirla. Anota su URL. Crear una página no significa que se convierta automáticamente en portada: estamos comprobando su dirección concreta.

Retira la entrada de ejemplo «Hola, mundo» si existe y vacía la papelera de esa entrada. Así dejamos preparado el portal para trabajar después con nuestros avisos. Conserva la página de servicios.

### 2.4. Observar el portal como lo haría otra persona

Abre la URL de la página en una ventana privada, sin sesión iniciada. Debes poder leerla, pero no editarla como administradora. Comprueba también que el acceso al panel desde esa sesión requiere autenticación.

Esta comparación permite diferenciar **publicación** y **edición**. El contenido puede ser legible sin que todo el mundo tenga permiso para modificarlo.

**Comprueba que lo entiendes:** ¿qué diferencia hay entre guardar un borrador y publicar? ¿Qué estás verificando al usar una sesión de visitante en lugar de la cuenta administradora?

## 3. Completar la implantación de DokuWiki — 40 minutos

### 3.1. Preparar el espacio de documentación

Abre <http://localhost:8081/install.php>. El objetivo de esta segunda aplicación es disponer de procedimientos enlazados. No necesita utilizar el servicio MariaDB de WordPress: conservará su información en el volumen de la wiki.

En el asistente:

1. Pon **Documentación del departamento** como nombre.
2. Habilita las **ACL**, las reglas que controlan quién puede leer y modificar páginas.
3. Crea una cuenta administradora local y guarda sus credenciales. Es una cuenta de DokuWiki, independiente de la de WordPress.
4. Selecciona la opción que permita **lectura para todo el mundo y escritura para usuarios autorizados**. El texto exacto de la opción puede variar con el idioma de la interfaz. Desactiva el autorregistro.
5. Elige una licencia para los textos ficticios que vas a publicar. Anótala por separado de la licencia de DokuWiki: una corresponde al contenido y otra al programa.

### 3.2. Crear una portada que lleve a un procedimiento

Entra con tu cuenta y edita la página inicial `start`. Puedes utilizar este texto:

```text
====== Documentación del departamento ======

Aquí puedes consultar los procedimientos de revisión de los servicios.

[[procedimiento|Procedimiento de revisión]]
```

Los signos `======` crean un título en la sintaxis de DokuWiki. El enlace apunta a una página llamada `procedimiento`. Guarda la portada, sigue el enlace y crea esa página con un título y tres pasos breves:

1. Abrir la dirección del portal.
2. Comprobar que la página de servicios se puede consultar como visitante.
3. Si no responde, comprobar el estado del servicio y revisar el mensaje de error.

Estos tres pasos son el contenido que estamos documentando, no una tarea adicional. Regresa a `start` y verifica que el enlace permite llegar al procedimiento.

### 3.3. Configurar acceso y probarlo

Desde la administración de ACL, revisa las reglas generales de la wiki:

- `@ALL`: lectura, sin escritura para visitantes.
- `@user` o el grupo autorizado: los permisos necesarios para escribir; distingue **editar una página existente** de **crear una nueva** si el panel ofrece ambos niveles. Como los permisos son acumulativos, escoge **crear**, ya que este permiso permite crear y editar.

Si el autorregistro está habilitado, desactívalo en la configuración, en la opción de acciones deshabilitadas, mediante `register`. Esto evita que cualquiera obtenga permisos de escritura simplemente creando su propia cuenta.

Abre la wiki en una sesión privada sin autenticar. Comprueba que se puede leer el procedimiento y que no se permite guardarlo modificado. Una wiki de lectura pública puede tener la escritura restringida.

Comprueba también que `install.php` no permite volver a instalar una wiki ya configurada. Basta observar el aviso correspondiente; no intentes eliminar la configuración.

**Comprueba que lo entiendes:** ¿qué problema habría si restringimos escritura a usuarios registrados, pero permitimos que cualquiera se registre? ¿Por qué DokuWiki sigue necesitando persistencia aunque no tenga un servicio separado de base de datos?

## 4. Comprobar persistencia y documentar — 60 minutos

### 4.1. Antes y después de parar

Hasta ahora hemos comprobado contenido y acceso. Ahora queremos comprobar que la información permanece entre paradas del entorno.

Antes de detenerlo, identifica la página de servicios y el procedimiento que acabas de crear. Ejecuta desde `departamento-web`:

```bash
python3 lab.py parar
python3 lab.py arrancar
```

Espera a que los servicios estén preparados y vuelve a abrir **las mismas URL**. Comprueba que siguen existiendo ambos contenidos y que las restricciones de edición se mantienen.

No vuelvas a completar los asistentes ni a escribir las páginas para que aparezcan: precisamente queremos comprobar que la configuración y los datos anteriores se han conservado. Los comandos utilizados detienen e inician; no borran los volúmenes ni realizan una copia de seguridad.

### 4.2. Preparar un inventario útil

Completa `proyecto/README.md` con una fila por CMS. Recoge finalidad, tipo de aplicación, licencia del software y persistencia. La fila de Forgejo se completará en la práctica 2.

El inventario debe permitir responder, por ejemplo, dónde se conserva el contenido de WordPress y por qué DokuWiki no utiliza el mismo servicio de base de datos. Incluye la licencia elegida para los textos de la wiki como una anotación separada.

### 4.3. Recoger las evidencias necesarias

Descomprime la [plantilla de entrega](recursos/plantilla-entrega-UT4.zip), guarda `evidencias-UT4.md` junto a `compose.yml` en `unidades/UT4/practicas/departamento-web/` y rellena los apartados de esta práctica con resultados observados. Una prueba realizada no debe figurar simplemente como «bien»: indica qué acción hiciste y qué ocurrió.

Conserva **dos capturas**: una de la página publicada en WordPress y otra de la wiki como visitante. Recoge en la tabla las comprobaciones de permisos y persistencia. No hace falta una captura por cada paso ni adjuntar los resultados de todas las preguntas de reflexión.

Desde la raíz de tu repositorio de entregas, haz commit y push de `evidencias-UT4.md` y los archivos base del laboratorio en `ut4-ut6-departamento-web`. Conserva las capturas para el ZIP que entregarás al terminar la práctica 2.

## Criterios de éxito

La práctica está completada cuando:

- los dos CMS responden en sus URL y muestran el contenido solicitado;
- puedes relacionar cada uno con su servicio y almacenamiento en Compose;
- una persona visitante puede leer y no guardar cambios sin permiso;
- el contenido y la configuración se conservan al parar y arrancar;
- el inventario distingue la finalidad de cada herramienta y la licencia del software de la del contenido.

Lo que has aprendido a hacer es **completar y verificar una implantación a partir de una infraestructura proporcionada**. Conserva el laboratorio para la práctica 2 y las siguientes unidades.

## Si algo falla

| Síntoma | Primera comprobación y motivo |
|---|---|
| El ayudante indica que Docker no responde | Comprueba que el motor Docker está iniciado; el problema es anterior al CMS |
| No se encuentra `lab.py` | Comprueba que la terminal está en `departamento-web` |
| El puerto está ocupado | Puede haber otro laboratorio usando 8080, 8081 o 3000; identifica y detén el entorno que no necesitas |
| WordPress no conecta a la base de datos | Revisa el estado de `db` y conserva `db:3306`; no lo sustituyas por localhost |
| No ves la página publicada | Abre la URL de «Ver página»; no presupongas que es la portada |
| No puedes escribir en la wiki | Comprueba la cuenta y sus ACL; no concedas escritura a todos para resolverlo |
| La página sigue visible al parar | Puede ser una copia ya cargada en el navegador; recarga para comprobar una petición nueva |

Si llevas unos 15 minutos sin avanzar en una incidencia, anota el mensaje y las comprobaciones realizadas para pedir ayuda concreta. 
