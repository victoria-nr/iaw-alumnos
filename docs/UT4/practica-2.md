# Práctica 2. Organizar el proyecto y comprobar sus permisos en Forgejo

## Objetivo y tiempo

El portal y la wiki ya tienen contenido. Ahora necesitamos un lugar donde conservar la documentación técnica del proyecto y, más adelante, el código de sus adaptaciones.

En esta práctica prepararás ese espacio en **Forgejo**. Aprenderás a relacionar cuentas, organización, equipos y repositorio; enviarás un primer cambio con Git y comprobarás que una cuenta de lectura no puede modificar el repositorio compartido.

Dispones de **2 horas**, incluida la lectura guiada y la evidencia. Continúa con el laboratorio de la práctica 1. Las dos prácticas forman una única entrega de UT4.

## El encargo del departamento

El departamento quiere que sus técnicos puedan actualizar el proyecto, mientras otras personas solo necesitan consultar sus archivos. Compartir la cuenta administradora no permitiría representar esa diferencia.

Simularemos tres responsabilidades mediante cuentas ficticias:

| Cuenta | Función en el escenario | Acceso previsto |
|---|---|---|
| `responsable` | Preparar la instancia y organizar el trabajo | Administración y propiedad de la organización |
| `tecnico` | Mantener los archivos del proyecto | Escritura en el repositorio asignado |
| `lector` | Consultar la documentación del proyecto | Lectura, sin escritura en el repositorio compartido |

Un mismo alumno realizará las tres pruebas cambiando de cuenta. No necesitas coordinarte con otros compañeros para completar la práctica.

El repositorio se llamará `portal`, pero **no contendrá toda la instalación de WordPress**. Comenzará con `README.md` y `.gitignore`. En UT6 guardaremos también el código de una adaptación. Las páginas, los usuarios y los archivos del CMS seguirán en sus volúmenes.

## Qué está preparado y qué vas a hacer

El servicio `forgejo` ya está definido en `compose.yml` y se inició con el laboratorio. Antes de abrirlo, localiza ese bloque y observa tres decisiones proporcionadas:

- el navegador accederá mediante el puerto 3000;
- `DB_TYPE: sqlite3` selecciona una base de datos integrada, sin otro servidor de base de datos;
- `forgejo_data:/data` conserva los datos y repositorios de la aplicación.

También se ha desactivado el registro libre. El alta de las cuentas de prueba quedará bajo control de la cuenta administradora. No necesitas modificar el Compose.

Tu trabajo será completar la configuración inicial, organizar los accesos y probarlos. Que el contenedor esté iniciado no crea automáticamente la organización, los equipos o el repositorio.

Necesitas el laboratorio funcionando, Git y la carpeta `departamento-web/proyecto` de la práctica anterior. Las preguntas de reflexión se utilizan durante el trabajo; no se entregan por separado.

## 1. Completar Forgejo y organizar las cuentas — 30 minutos

### 1.1. Configuración inicial

Abre <http://localhost:3000>. Aquí puedes observar todos los parámetros con sus valores por defecto. Léelos atentamente.  Conserva **SQLite** y la URL del servidor `http://localhost:3000/`. Esa URL debe coincidir con la que utilizas para acceder y con la que aparecerá en los enlaces del proyecto.

En el apartado de configuración de la cuenta de administrador del instalador, crea `responsable` con un correo ficticio y una contraseña local. Guarda sus datos de acceso sin añadirlos al repositorio ni a la entrega.

Si ya has completado el instalador, accederás directamente con la cuenta administradora que creaste.

El laboratorio ya tiene deshabilitados el registro público y Actions mediante compose.yml. Localiza las dos opciones en el servicio forgejo y observa sus valores; no necesitas modificarlas ni buscarlas en el panel web.


### 1.2. Crear las cuentas que usaremos para comprobar permisos

Desde **Administración del sitio  → Identidad y acceso → Cuentas de usuario**, crea `tecnico` y `lector` como cuentas normales, **sin permisos de administración del sitio**. Utiliza correos ficticios como `tecnico@example.test` y `lector@example.test`.

Si aparece la opción de obligar a cambiar la contraseña en el primer acceso, puedes desmarcarla para estas identidades de prueba. En cualquier caso, inicia sesión una vez con cada cuenta y completa cualquier requisito inicial antes de utilizar Git.

Cuando cambies de identidad, cierra la sesión anterior. Verifica qué cuenta aparece activa: una prueba realizada por error con `responsable` no demostraría los permisos del lector.

### 1.3. Crear organización, repositorio y equipos

Vuelve a entrar en Forgejo como `responsable`. Vamos a preparar un espacio compartido para el departamento y a decidir quién puede consultar y modificar su proyecto.

Conviene distinguir tres elementos:

- **Organización:** agrupa los proyectos y los miembros del departamento.
- **Repositorio:** contiene los archivos y el historial de un proyecto.
- **Equipo:** agrupa usuarios y les concede permisos sobre determinados repositorios.

En nuestro escenario tendremos una organización, un repositorio y dos equipos de trabajo.

#### Paso 1. Crear la organización `departamento`

Utiliza la opción de crear una organización e introduce **`departamento`** como nombre de usuario o identificador de la organización. Si aparece un campo separado para el nombre completo, puedes escribir **Departamento de informática**.

Conserva el resto de parámetros por defecto y termina la creación.

La organización será el espacio común donde alojaremos el proyecto. La cuenta `responsable`, que la ha creado, quedará como propietaria y podrá administrar sus miembros, equipos y repositorios.

#### Paso 2. Crear el repositorio privado `portal`

Desde la organización, utiliza la opción de crear un repositorio y revisa estos campos:

| Campo | Valor que debes seleccionar |
|---|---|
| Propietario | `departamento` |
| Nombre del repositorio | `portal` |
| Visibilidad | Privada |
| Inicializar repositorio | Desactivado |
| README | No añadir |
| Plantilla `.gitignore` | Ninguna |
| Licencia | Ninguna |

**Comprueba especialmente el propietario:** el repositorio debe pertenecer a la organización `departamento`, no a la cuenta personal `responsable`.

Dejamos el repositorio vacío porque ya tenemos los archivos iniciales en nuestro equipo. En el siguiente apartado crearemos su primera versión con Git y la enviaremos a Forgejo.

No seleccionar una licencia en este formulario significa que no generaremos ese archivo ahora; no concede automáticamente una licencia al proyecto.

Al terminar, debes estar en el repositorio **`departamento/portal`**. Es normal que Forgejo muestre instrucciones para enviar un repositorio existente en lugar de una lista de archivos.

#### Paso 3. Crear el equipo `mantenimiento`

Regresa a la organización **`departamento`**, abre su apartado **Equipos** y utiliza la opción para crear un equipo.

Configúralo de esta forma:

| Campo | Valor |
|---|---|
| Nombre del equipo | `mantenimiento` |
| Acceso al repositorio | Repositorios específicos |
| Permiso | Acceso personalizado |

Seleccionamos **Repositorios específicos** porque queremos conceder acceso al proyecto `portal`, sin darlo automáticamente a todos los repositorios que pueda tener la organización.

Seleccionamos **Acceso personalizado** porque este equipo necesita trabajar sobre el proyecto, pero no administrar el repositorio.

En la lista de funcionalidades, ajusta los permisos:

| Funcionalidad | Permiso |
|---|---|
| Código | Escribir |
| Solicitudes de incorporación / Pull requests | Escribir |
| Resto de funcionalidades | Leer |

El permiso de escritura sobre **Código** permite consultar el código y enviar cambios. El de **Pull requests** prepara el equipo para trabajar con propuestas de cambio en UT6.

Guarda el equipo.

#### Paso 4. Añadir el miembro y asignar el repositorio

Abre el equipo `mantenimiento` y completa estas dos asociaciones:

1. En su apartado de **Miembros**, añade la cuenta **`tecnico`**.
2. En su apartado de **Repositorios**, añade **`portal`**.

Si el formulario de creación ya te permitió realizar alguna de estas asociaciones, comprueba que aparece guardada.

**Crear un equipo no basta:** necesita tener miembros y un repositorio asignado para que esos permisos sirvan a nuestro propósito.

El resultado debe ser:

> La cuenta `tecnico` pertenece a `mantenimiento`, y ese equipo tiene permiso para escribir código y trabajar con propuestas de cambio en `departamento/portal`.

#### Paso 5. Crear el equipo `consulta`

Desde el apartado **Equipos** de la organización, crea otro equipo con esta configuración:

| Campo | Valor |
|---|---|
| Nombre del equipo | `consulta` |
| Acceso al repositorio | Repositorios específicos |
| Permiso | Acceso personalizado |

Configura sus funcionalidades a ** Leer **.

Guarda el equipo y, desde sus apartados correspondientes:

1. Añade **`lector`** como miembro.
2. Añade **`portal`** como repositorio asignado.

El resultado debe ser:

> La cuenta `lector` pertenece a `consulta` y puede consultar y clonar `departamento/portal`, pero no enviar cambios a ese repositorio.

El lector podrá modificar los archivos de su copia local. La restricción se aplicará cuando intente enviar esos cambios al repositorio compartido.

#### Paso 6. Revisar la configuración final

Antes de continuar, comprueba que el resultado coincide con esta tabla:

| Equipo | Miembro | Repositorio asignado | Código | Pull requests |
|---|---|---|---|---|
| `mantenimiento` | `tecnico` | `portal` | Escribir | Escribir |
| `consulta` | `lector` | `portal` | Leer | Leer |

Comprueba también que:

- `portal` pertenece a `departamento` y tiene visibilidad privada.
- `responsable` continúa como propietario de la organización.
- `tecnico` y `lector` no pertenecen al equipo de propietarios, que puede aparecer como **Owners**.
- `lector` no pertenece también a `mantenimiento`, porque recibiría sus permisos de escritura.
- Las cuentas `tecnico` y `lector` siguen siendo usuarios normales, sin administración del sitio.

En los siguientes apartados verificaremos estos permisos mediante operaciones reales: el técnico enviará un cambio y el lector intentará una operación que debe ser rechazada.

**Comprueba que lo entiendes:** ¿por qué necesitamos asignar el repositorio a cada equipo? ¿Qué diferencia hay entre tener acceso a un repositorio privado y tener permiso para modificarlo?


## 2. Registrar y enviar el primer cambio — 35 minutos

### 2.1. Preparar la documentación que se va a compartir

En VS Code, abre `departamento-web/proyecto/README.md`. Completa la fila del inventario correspondiente a Forgejo: finalidad, tipo de herramienta, licencia y persistencia. Revisa también que las direcciones del portal, la wiki y Forgejo sean correctas.

Ese README explica el proyecto a una persona que lo consulta por primera vez. Debe contener información de uso y organización, nunca contraseñas.

Abre una terminal en **`departamento-web/proyecto`**. Si estás en `departamento-web`, entra con:

```bash
cd proyecto
```

### 2.2. Crear el historial local

Estos comandos crean y preparan el repositorio Git que usarás con Forgejo. Para registrar el avance en GitHub al final de esta práctica, volverás a la raíz del repositorio de entregas.

Dentro de la carpeta `proyecto` ejecuta:

```bash
git init -b main
git config user.name "Tecnico del departamento"
git config user.email "tecnico@example.test"
```

`git init` prepara el repositorio local y llama `main` a su rama inicial. El nombre y el correo identifican la autoría de los commits. **No autentican la conexión a Forgejo ni conceden permisos.**

Ahora revisa y prepara los archivos:

```bash
git status
git add README.md .gitignore
git commit -m "Documenta los servicios del departamento"
```

`git add` selecciona los archivos que quieres registrar y `git commit` guarda su primera versión en el historial **local**. En este momento Forgejo todavía no tiene ese cambio.

Se añaden archivos concretos para evitar incluir por accidente contenido ajeno al proyecto. `.gitignore` recoge exclusiones, pero siempre debemos revisar qué estamos confirmando.

### 2.3. Conectar con el repositorio compartido

Ejecuta:

```bash
git remote add origin http://localhost:3000/departamento/portal.git
git -c credential.helper= push -u origin main
```

La primera orden registra el destino remoto con el nombre `origin`. La segunda envía la rama `main`; `-u` deja configurada su relación con la rama del servidor para los siguientes envíos.

Cuando Git solicite credenciales, utiliza **`tecnico`** y su contraseña local. La opción `-c credential.helper=` evita reutilizar credenciales guardadas de otra cuenta durante esta prueba. No escribas la contraseña dentro de la URL.

Accede después a Forgejo como `tecnico` y abre `departamento/portal`. Debes ver el README y el commit enviado. Así comprobamos una operación autorizada: un miembro del equipo con escritura puede actualizar el proyecto.

**Comprueba que lo entiendes:** si el commit aparece en tu terminal pero no en Forgejo, ¿qué diferencia debes revisar entre guardar localmente y enviar? ¿Por qué escribir «Tecnico del departamento» en `git config` no basta para tener permiso de escritura?

## 3. Comprobar que el lector no puede escribir — 35 minutos

### 3.1. Predecir el resultado antes de probar

Una cuenta de lectura debe poder consultar el proyecto y obtener una copia. También puede editar archivos y crear commits en su propio equipo: esas son operaciones locales. Lo que debe rechazarse es el envío de sus cambios al repositorio compartido.

| Operación del lector | Dónde actúa | Resultado esperado |
|---|---|---|
| Clonar el repositorio privado | Servidor y nueva copia local | Permitido por su acceso de lectura |
| Editar el README y hacer commit | Su copia local | Permitido |
| Hacer push al repositorio compartido | Forgejo | Rechazado por falta de escritura |

El rechazo final será un resultado correcto de la prueba, no una incidencia que debamos resolver concediendo más permisos.

### 3.2. Crear una copia identificada como lector

Desde `departamento-web/proyecto`, vuelve a la carpeta del laboratorio:

```bash
cd ..
git -c credential.helper= clone http://lector@localhost:3000/departamento/portal.git prueba-lectura
cd prueba-lectura
git config user.name "Lector de prueba"
git config user.email "lector@example.test"
git switch -c comprobacion/lector
```

Utiliza la contraseña de `lector` cuando se solicite. La URL incluye su nombre para identificar con qué cuenta se está haciendo la prueba; no incluye su contraseña.

El clon crea la carpeta `prueba-lectura` con una copia del proyecto. La rama `comprobacion/lector` separa esta modificación de prueba de `main`. No necesitamos todavía trabajar un proceso completo de revisión de ramas.

Si el clon falla por contraseña incorrecta o falta de lectura, resuelve primero ese acceso. Un fallo de autenticación no demuestra que los permisos de escritura estén bien configurados.

### 3.3. Intentar una operación que debe denegarse

Abre **el README de `prueba-lectura`**, no el de `proyecto`, y añade una frase como «Cambio local para comprobar permisos». Guarda y ejecuta:

```bash
git add README.md
git commit -m "Prueba de escritura de cuenta lectora"
git -c credential.helper= push origin comprobacion/lector
```

Introduce la clave de `lector` si se solicita. El commit local debe haberse creado, pero el push debe ser rechazado por falta de escritura.

**Lee el mensaje**: debe corresponder a una denegación de acceso al envío, no a que el servidor esté apagado, la contraseña sea incorrecta o la rama no exista. Si el push se acepta, revisa los equipos, la cuenta usada y los permisos efectivos del lector. No lo registres como prueba superada.

Conserva el resultado y vuelve a la carpeta de trabajo habitual:

```bash
cd ../proyecto
```

No necesitas enviar ni entregar `prueba-lectura`. La hemos utilizado para aislar la comprobación sin modificar los archivos de trabajo originales.

**Comprueba que lo entiendes:** ¿por qué el lector ha podido editar y hacer commit, pero no debería poder hacer push? ¿Qué hemos aprendido que no podríamos comprobar utilizando solo la cuenta administradora?

## 4. Cerrar la implantación y preparar la entrega — 20 minutos

### 4.1. Revisar el resultado del conjunto

En este momento debes tener:

- portal y wiki con el contenido y las restricciones comprobados en la práctica 1;
- organización y repositorio privado en Forgejo;
- documentación inicial enviada por una cuenta con escritura;
- una prueba de lectura permitida y escritura denegada con `lector`.

El departamento dispone ya de información publicada, procedimientos y un lugar donde mantener el proyecto. Las aplicaciones conservan sus propios usuarios y datos; este escenario no configura una cuenta única para entrar en todas ellas.

### 4.2. Completar una sola evidencia de UT4

Termina el mismo `evidencias-UT4.md` que empezaste en la práctica 1, situado junto a `compose.yml` en `unidades/UT4/practicas/departamento-web/`. Completa la tabla y las dos explicaciones breves. Puedes apoyarte en las reflexiones realizadas; no tienes que adjuntarlas todas.

Añade una captura de Forgejo donde se vea el commit y, si hace falta, otra que muestre el rechazo del lector. El máximo para **toda la UT4 es de cuatro capturas**, incluidas las dos de la práctica 1.

Prepara un único ZIP con:

- `compose.yml`, el proporcionado, que ahora puedes interpretar;
- `proyecto/README.md` y `proyecto/.gitignore`;
- `evidencias-UT4.md`;
- las capturas elegidas.

No incluyas `.env`, contraseñas, volúmenes, copias completas del CMS, la carpeta `.git` ni `prueba-lectura`. El objetivo de la entrega es mostrar y explicar las comprobaciones, no trasladar todo el entorno a la profesora.

Una dirección `localhost` solo funciona desde el equipo correspondiente. Por eso las evidencias deben entenderse sin suponer que la profesora podrá abrir tu instalación desde su ordenador.

Vuelve a la raíz del repositorio de entregas y haz commit y push del `evidencias-UT4.md` completado en la rama `ut4-ut6-departamento-web`. Incluye esa versión del Markdown en el ZIP y sube el ZIP a la **tarea de UT4 en AULES**.

## Criterios de éxito

La práctica está completada cuando puedes demostrar y explicar que:

- la organización tiene un repositorio privado y equipos con accesos diferenciados;
- el técnico puede enviar cambios y el lector puede consultar, pero no enviarlos;
- el README y su historial aparecen en Forgejo;
- distingues autoría del commit, autenticación en el servidor y autorización para escribir;
- sabes qué archivos pertenecen al proyecto y qué datos siguen almacenados en los CMS.

Has preparado una forma de mantener el proyecto y controlar quién puede cambiarlo. En UT6 aprovecharemos esta base para revisar una modificación real del código.

## Si algo falla

| Situación | Qué revisar |
|---|---|
| Forgejo no responde en 3000 | Comprueba el estado del laboratorio y que utilizas la URL prevista |
| El primer push dice que el remoto contiene trabajo | Es posible que hayas inicializado archivos desde Forgejo; no fuerces el envío. Clona ese repositorio en una carpeta nueva y copia allí tus archivos antes de confirmar y enviar |
| Git indica que falta nombre o correo | Revisa `git config` en el repositorio local; es un problema de autoría del commit |
| Forgejo rechaza las credenciales | Revisa usuario y contraseña; no cambies el rol para resolver un fallo de autenticación |
| El lector puede escribir | Comprueba la cuenta utilizada, sus equipos y que no tenga permisos de propietario o administrador |
| No sabes qué README has modificado | Comprueba si estás en `proyecto` o `prueba-lectura`; son copias distintas |

Si ya tienes commits o un remoto configurado al repetir la actividad, revisa primero `git status` y `git remote -v`. No borres la historia ni uses un push forzado para empezar otra vez.
