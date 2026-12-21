# Práctica 2. Recuperar el portal y comprobar una actualización

## Objetivo y tiempo

El portal ya tiene usuarios, páginas, avisos y una extensión configurada. Ahora debemos demostrar que podemos conservar ese trabajo y recuperarlo antes de introducir un cambio.

En esta práctica crearás una copia de WordPress, la restaurarás en un entorno independiente, comprobarás una actualización del plugin y obtendrás un informe básico de accesos.

Dispones de **2 horas y 30 minutos**, incluidas la lectura guiada, las pruebas y la preparación de la entrega. Continúa con el resultado de la práctica 1. **No borres el portal original para simular una avería**: comprobaremos la recuperación en otro entorno.

## El encargo del departamento

El departamento ha detectado un defecto en el aviso de estado: la versión 1.0.0 muestra «Servicio operativo» cuando recibe un valor desconocido. Hay una versión 1.1.0 que corrige ese caso.

Antes de aplicarla queremos responder a tres preguntas:

- ¿Tenemos una copia que incluya tanto los datos como los archivos del portal?
- ¿Podemos utilizar esa copia para recuperar una instalación que funcione por separado?
- ¿La actualización corrige el defecto y mantiene lo que ya funcionaba?

Al terminar revisaremos también las respuestas HTTP del servidor. No buscamos un panel de estadísticas avanzado, sino un informe sencillo que sepamos interpretar.

## Qué está preparado y qué vas a hacer

`lab.py` ya implementa las operaciones de copia, recuperación e informe. Se proporciona para evitar que tengas que construir esas herramientas en una unidad de ocho horas. Tu trabajo consiste en comprender su alcance, comprobar los archivos y validar la aplicación recuperada y el cambio realizado.

| Operación proporcionada | Comprobación que realizarás |
|---|---|
| Exportar SQL y comprimir archivos | Identificar qué contiene la copia y qué queda fuera |
| Crear el proyecto de recuperación | Comprobar contenido, inicio de sesión y almacenamiento independiente |
| Instalar el ZIP del plugin | Comparar el defecto antes y después y probar un estado válido |
| Contar códigos de respuesta | Interpretar las peticiones sin confundirlas con visitantes |

Necesitas el portal original funcionando, los tres avisos publicados, la cuenta `editor`, el tema Departamento activo y el plugin **1.0.0**. Ten a mano el ZIP **1.1.0** descargado en la práctica anterior, la contraseña del editor y la misma plantilla `evidencias-UT5.md`.

Ejecuta los comandos del laboratorio desde **`departamento-web`**. Conserva `.env`, `compose.yml` y, si está presente, `images.lock.env`. No cambies las claves ni las imágenes a mitad del proceso.

Las reflexiones ayudan a completar las dos explicaciones breves de la plantilla; no se entregan por separado.

## 1. Crear una copia coherente de WordPress — 25 minutos

### 1.1. Identificar qué vamos a proteger

Antes de copiar, abre el portal original en <http://localhost:8080> y comprueba que puedes leer uno de los avisos.

Después, desde **Páginas → Todas las páginas**, localiza **Estado del servicio** y pulsa **Ver** para abrir su versión publicada. Comprueba que muestra el aviso de mantenimiento.

El tema Departamento proporcionado no incorpora un menú de navegación. Por eso las páginas pueden estar publicadas y funcionar correctamente aunque no aparezcan enlazadas desde la portada. No necesitas cambiar los ajustes de la página de inicio para realizar esta comprobación.

En el panel, verifica que el plugin declara **1.0.0**. Estos serán puntos de comparación después de restaurar.

La copia debe conservar dos componentes: la base de datos, con publicaciones y cuentas, y los archivos, con el programa, los plugins, el tema y los contenidos subidos. Exportar solo el WXR de la práctica 1 no conservaría todo eso.

Termina cualquier edición pendiente y evita usar otros comandos que modifiquen WordPress mientras se realiza la copia. El ayudante hará una breve parada del servicio web.

### 1.2. Ejecutar y entender la copia

Desde la raíz del laboratorio:

```bash
python3 lab.py copia
```

El proceso detiene WordPress, exporta la base de datos, comprime sus archivos y vuelve a arrancarlo. **MariaDB permanece activa** porque debe responder a la orden que exporta el SQL. Parar también la base de datos impediría realizar esa exportación de la misma manera.

Espera al mensaje de finalización. Si el comando informa de un error, no des por válida una carpeta solo porque se haya creado: puede contener una copia incompleta. Comprueba el mensaje y que el portal vuelve a responder.

### 1.3. Inspeccionar el resultado

Abre la carpeta indicada por el ayudante dentro de `copias`. Debes encontrar:

| Archivo | Qué representa |
|---|---|
| `wordpress.sql` | La base de datos exportada |
| `wordpress.tar.gz` | Los archivos del portal comprimidos |
| `copia.json` | Fecha, proyecto, alcance y huellas SHA-256 de los dos archivos |

Abre `copia.json` en VS Code y reconoce esos campos. No necesitas calcular las huellas a mano ni leer todo el SQL. El ayudante las comprobará antes de restaurar.

En `salidas/ultima-copia.txt` encontrarás la ruta de la copia que utilizará por defecto la restauración. Conserva completa su carpeta, sin renombrar ni modificar sus archivos.

Esta copia **solo incluye WordPress**. No incluye la wiki ni los repositorios de Forgejo. Conserva aparte los archivos de configuración del laboratorio, especialmente `.env`, y las imágenes o sus referencias de versión. Las credenciales y los datos completos permanecen en tu equipo, no en la entrega.

**Comprueba que lo entiendes:** ¿por qué detenemos WordPress y mantenemos MariaDB activa? ¿Qué podría faltar si solo conserváramos `wordpress.sql`? ¿Qué demuestra una suma de comprobación y qué queda por probar?

## 2. Restaurar y demostrar la independencia — 45 minutos

### 2.1. Preparar una recuperación separada

Ejecuta:

```bash
python3 lab.py restaurar
```

Sin indicar una ruta adicional, el ayudante utiliza la última copia registrada. Comprueba sus huellas, crea los servicios necesarios para recuperar WordPress y restaura la base de datos y los archivos. También adapta la URL del CMS a su nuevo puerto.

Espera a que termine antes de abrir la aplicación. La primera preparación de la base de datos puede tardar: que un contenedor exista no significa que ya esté listo para recibir los datos.

| Entorno | Proyecto Compose | URL | Almacenamiento |
|---|---|---|---|
| Original | `iaw_departamento` | `http://localhost:8080` | Volúmenes originales |
| Recuperación | `iaw_recuperacion` | `http://localhost:8082` | Volúmenes independientes |

El original sigue funcionando. La recuperación no contiene otra wiki ni otro Forgejo: aquí estamos recuperando únicamente WordPress.

### 2.2. Comprobar la aplicación recuperada

Abre <http://localhost:8082> y vigila la barra de direcciones durante las pruebas. **Debe seguir en 8082**; si acaba en 8080, podrías estar viendo el original.

Realiza estas comprobaciones:

1. **Contenido:** localiza uno de los tres avisos y compara título y texto con el original. Si no aparece en la portada, búscalo en Entradas desde el panel y utiliza Ver.
2. **Función y presentación:** abre la página Estado del servicio. Debe mostrar el aviso de mantenimiento con el plugin y el tema recuperados.
3. **Cuenta:** inicia sesión como `editor` en <http://localhost:8082/wp-admin/> con su contraseña de la práctica 1. La cuenta debe existir porque estaba incluida en la base de datos copiada.

No crees de nuevo el usuario ni reinstales el plugin para hacer que la prueba salga bien. Queremos comprobar que se recuperan desde la copia. Si falta algo, identifica qué componente no se ha restaurado como esperabas.

Los dos portales comparten el nombre de host `localhost`. Si al alternar entre ellos el navegador cambia o pierde la sesión, utiliza dos navegadores distintos para las comprobaciones y autentícate en cada uno. No cambies los roles ni crees cuentas adicionales para resolver una confusión de sesión.

### 2.3. Demostrar que los datos son independientes

Con la cuenta editora en **8082**, modifica el título de uno de los avisos. Por ejemplo, añade «— prueba de recuperación» al final de «Mantenimiento del aula». Guarda el cambio.

Después abre esa misma publicación en **8080**, recarga y comprueba que conserva su título original. Este resultado demuestra algo que no podríamos deducir únicamente de ver dos puertos distintos: las aplicaciones están utilizando datos separados.

Completa las filas **Recuperación 8082** y **Aislamiento** de la plantilla. Puedes recoger ambas ventanas, con sus URL y el título correspondiente, en una captura conjunta. Si utilizas dos capturas para esta comparación, habrás completado el máximo de cuatro de toda la unidad contando las dos de la práctica 1; las pruebas siguientes pueden documentarse por escrito en la tabla.

### 2.4. Si ya existe una recuperación

El ayudante no sobrescribe una recuperación existente. Ese aviso protege el trabajo que pudiera contener. Si ya la has comprobado y necesitas repetir desde la copia, puedes eliminar **solo el entorno de recuperación** con:

```bash
python3 lab.py limpiar-recuperacion --confirmar
```

Esta orden borra los contenedores y volúmenes de `iaw_recuperacion`, incluidos los cambios hechos en 8082. No borra el original ni la carpeta local de copias. Después puedes volver a ejecutar `restaurar`.

No es un paso obligatorio: si la recuperación funciona y ya has recogido las pruebas, puedes conservarla y continuar. Tampoco es un comando para reiniciar todo el laboratorio.

**Comprueba que lo entiendes:** ¿por qué no basta con cambiar el puerto para tener una copia independiente? ¿Qué hemos demostrado al modificar un título solo en 8082? ¿Por qué una redirección al original invalidaría la comprobación?

## 3. Actualizar el plugin y verificar el cambio — 35 minutos

### 3.1. Volver al original y observar el defecto

Ahora trabaja en el **portal original de 8080**, con su cuenta administradora. Comprueba la URL antes de instalar nada. Los comandos `lab.py wp` también actúan sobre el original; no cambian de destino porque estés viendo 8082 en el navegador.

En el panel, abre la página **Estado del servicio** y cambia temporalmente el shortcode a:

```text
[estado_servicio estado="otro"]
```

Guarda y abre la página publicada. Con la versión **1.0.0**, debe aparecer **Servicio operativo**. Este es el defecto: `otro` no es un estado reconocido y, sin embargo, el plugin comunica que el servicio está operativo.

Anota el resultado antes de actualizar. Si ya tienes 1.1.0, no puedes utilizar su comportamiento como evidencia de la versión inicial: revisa la versión y, si necesitas repetir, utiliza el ZIP 1.0.0 proporcionado antes de comparar.

### 3.2. Instalar la versión corregida

Como administrador, entra en **Plugins → Añadir nuevo → Subir plugin** y selecciona `aviso-departamento-1.1.0.zip`.

WordPress debe reconocer que el plugin ya existe y ofrecer sustituirlo por el que subes. Revisa que estás pasando de **1.0.0 a 1.1.0** y acepta reemplazar la versión anterior. Comprueba después en el listado que sigue activo y declara 1.1.0.

No borres primero el plugin ni instales los dos ZIP como si fueran extensiones diferentes. Estamos actualizando el mismo componente. Tampoco actualices ahora el núcleo de WordPress ni otras extensiones: necesitamos aislar el cambio para poder interpretarlo.

### 3.3. Comprobar el defecto y una función anterior

Utiliza la misma página del original:

| Prueba | Qué hacer | Resultado esperado con 1.1.0 |
|---|---|---|
| Corrección del defecto | Mantener `estado="otro"` y recargar | **Estado no reconocido** |
| Regresión | Cambiar a `estado="mantenimiento"`, guardar y recargar | **Servicio en mantenimiento**, con su estilo |

La primera comprueba la mejora; la segunda, que el cambio no ha roto una función que ya utilizábamos. Deja finalmente la página con `mantenimiento` y el plugin **1.1.0 activo**, preparado para UT6.

Registra versión anterior, versión nueva y ambos resultados en las filas **Actualización** y **Regresión** de la plantilla. No basta escribir «actualizado correctamente».

### 3.4. Identificar la vía de reversión

Conserva el ZIP 1.0.0. Este plugin no modifica tablas ni migra datos, por lo que reinstalar esa versión recuperaría su código anterior. Conserva también la copia completa realizada al comenzar.

No es obligatorio deshacer la actualización: el resultado final debe quedarse en 1.1.0. Lo que debes saber es qué recurso permitiría volver atrás y por qué esa posibilidad es sencilla en este caso concreto.

La recuperación de 8082 seguirá teniendo **1.0.0**, porque se creó antes de actualizar el original. No es un fallo: refleja el estado que guardaste en la copia. Además, la copia anterior no incluye modificaciones posteriores, como el título cambiado solo en la recuperación.

**Comprueba que lo entiendes:** ¿qué aporta probar `mantenimiento` además de probar `otro`? Si una actualización hubiera transformado la base de datos, ¿bastaría siempre con reinstalar el ZIP antiguo?

## 4. Interpretar el informe y cerrar la entrega — 45 minutos

### 4.1. Generar peticiones con resultados conocidos

En el portal original, abre la portada y recarga para solicitarla de nuevo. Después visita:

<http://localhost:8080/archivo-inexistente-iaw.txt>

No crees ese archivo. Precisamente queremos provocar una petición a un recurso inexistente para reconocer una respuesta 404 en el informe. La página puede mostrar un mensaje de «no encontrado» con el aspecto del tema o del servidor.

Desde `departamento-web`, ejecuta:

```bash
python3 lab.py informe
```

El ayudante lee los logs conservados del contenedor WordPress original, cuenta respuestas por código y guarda el resultado en **`salidas/accesos.md`**. No está analizando visitas de la wiki, de Forgejo ni de la recuperación.

### 4.2. Interpretar los datos sin inventar conclusiones

Abre el informe y localiza las filas correspondientes a respuestas correctas, como **200**, y a **404**. Relaciónalas con las peticiones que acabas de realizar, teniendo en cuenta que el informe también contiene otras peticiones conservadas.

No esperes cantidades fijas ni que haya exactamente un 404: el navegador puede solicitar recursos adicionales y ya puede haber registros previos. La tabla agrupa códigos; no identifica por sí sola la ruta ni la persona responsable de cada petición.

En la fila **Accesos** de la plantilla anota lo observado. En la explicación correspondiente indica:

- por qué una persona puede generar varias peticiones;
- que el periodo cubre los logs conservados del contenedor actual;
- que el 404 provocado tiene una causa conocida, pero no permite atribuir todos los demás a esa misma causa.

No añadas un documento independiente para responder a estas cuestiones. Integra lo esencial en los campos ya previstos, respetando la extensión de la plantilla.

### 4.3. Registrar las versiones efectivas

Ejecuta:

```bash
python3 lab.py wp eval-file /lab/scripts/fijar-version.php
```

Aunque el archivo se llama `fijar-version.php`, **solo informa de las versiones de WordPress y PHP**; no instala ni fija una versión. Anota la versión de WordPress en el encabezado de la plantilla. Comprueba la del plugin desde **Plugins**, donde debe aparecer 1.1.0.

Esta información describe el entorno que has probado. No necesitas cambiar imágenes ni ejecutar `fijar-imagenes` para completar la práctica.

### 4.4. Preparar una sola entrega de UT5

Completa el mismo `evidencias-UT5.md` de la práctica 1, situado junto a `compose.yml`, incluidas sus dos explicaciones de **máximo 80 palabras cada una**. Utiliza resultados reales. Si hubo una incidencia, resume el problema, qué comprobaste y cómo lo resolviste; si utilizaste IA, indica qué propuesta verificaste, sin adjuntar la conversación.

Prepara un único ZIP con los archivos siguientes:

| Archivo | De dónde obtenerlo |
|---|---|
| `evidencias-UT5.md` | Plantilla completada con ambas prácticas |
| `avisos.csv` | `salidas/avisos.csv` |
| `avisos.xml` | `salidas/avisos.xml` |
| `accesos.md` | `salidas/accesos.md` |
| `copia.json` | Carpeta de la copia que has restaurado |
| Hasta cuatro capturas en total | Las seleccionadas entre ambas prácticas |

**No adjuntes** `wordpress.sql`, `wordpress.tar.gz`, `.env`, contraseñas ni los archivos completos del CMS. Conserva esos datos en tu equipo. La profesora revisará las pruebas y explicaciones, no necesita recibir toda tu instalación.

Las direcciones `localhost` solo permiten acceder desde el equipo correspondiente. Por eso una evidencia debe poder entenderse sin que la profesora abra tu portal. La prueba controlada posterior comprobará individualmente la comprensión del proceso.

Vuelve a la raíz del repositorio de entregas y haz commit y push del `evidencias-UT5.md` completado en la rama `ut4-ut6-departamento-web`. Incluye esa versión del Markdown en el ZIP y sube el ZIP a la **tarea de UT5 en AULES**.

## Criterios de éxito

La práctica está completada cuando puedes demostrar que:

- la copia incluye la base de datos y los archivos de WordPress;
- la recuperación funciona en 8082 con contenido, plugin e inicio de sesión;
- cambiar una publicación recuperada no cambia el original;
- el plugin 1.1.0 corrige el estado desconocido y mantiene el estado de mantenimiento;
- interpretas el informe como un recuento de peticiones del periodo disponible;
- la entrega reúne las evidencias de ambas prácticas sin datos privados ni archivos innecesarios.

Conserva el portal original y la versión 1.1.0 del plugin para UT6. Haber completado la actualización significa haber probado un cambio y disponer de una recuperación, además de haber instalado un ZIP.

## Si algo falla

| Situación | Qué revisar y por qué |
|---|---|
| La copia termina con un error | Lee el mensaje y comprueba el estado del portal; una carpeta creada no garantiza una copia completa |
| No se encuentra la última copia | Comprueba que la copia finalizó y que existe `salidas/ultima-copia.txt` con una ruta válida |
| La integridad no coincide | No alteres las huellas para forzar la restauración; revisa si los archivos se modificaron o quedaron incompletos |
| Ya existe `iaw_recuperacion` | Revisa esa recuperación antes de decidir si la eliminas para repetir |
| 8082 redirige a 8080 | No valides la prueba; revisa el resultado del ajuste de URL de la restauración |
| Faltan imágenes o el plugin | Comprueba que se recuperaron archivos además del SQL |
| La sesión cambia al alternar puertos | Usa navegadores separados y verifica cuenta y URL antes de actuar |
| El original sigue con el defecto tras actualizar | Revisa que trabajas en 8080, que el plugin activo es 1.1.0 y que has recargado la página publicada |
| No hay datos en el informe | Genera peticiones nuevas contra 8080 y comprueba que el contenedor original responde |

Si una incidencia bloquea el avance, anota el mensaje y las comprobaciones realizadas para pedir ayuda concreta. No borres el original ni ejecutes una limpieza general de volúmenes para resolver un problema de recuperación.
