# UT6. Modificar una función y gestionar el cambio

## 1. Una petición pequeña que recorre un proceso completo

### 1.1. El departamento necesita comunicar una situación nueva

El portal del departamento tiene avisos, páginas informativas y un plugin que muestra el estado de un servicio. En UT5 aprendiste a instalarlo, activarlo y actualizarlo. Su versión 1.1.0 reconoce dos estados: `operativo` y `mantenimiento`.

Imagina que se ha programado una intervención en el servidor de archivos para el viernes por la tarde. Durante ese periodo tiene sentido mostrar **Servicio en mantenimiento**. En cambio, si el servidor deja de responder inesperadamente un martes, ese mensaje puede dar una impresión equivocada: parece una intervención prevista.

La petición consiste en distinguir esa segunda situación mediante **Servicio con incidencia**. El mensaje tendrá un estilo propio, pero seguirá formando parte del mismo aviso. No hace falta sustituir WordPress ni crear otro portal.

El plugin no consulta el servidor ni averigua su estado. Quien edita la página escribe el valor del shortcode y la extensión lo representa. Estamos adaptando una herramienta de comunicación; la detección automática de averías tendría otros requisitos.

### 1.2. Configurar y modificar código

En UT5 utilizamos funciones existentes: instalar una extensión, activar un tema o elegir un perfil de usuario. Ahora la lista de estados admitidos está escrita dentro del PHP del plugin. No hay un ajuste del panel que permita añadir una opción.

| Necesidad | Operación apropiada en este escenario |
|---|---|
| Usar el aviso que ya proporciona la extensión | Instalar y activar el plugin |
| Mostrar un mantenimiento en una página | Escribir el shortcode con ese valor |
| Incorporar un estado que el plugin todavía no reconoce | Modificar su código y su CSS |
| Hacer efectiva la versión modificada | Empaquetarla, instalarla y probarla |

Antes de programar conviene buscar si la aplicación ya ofrece la función mediante configuración. Aquí la modificación está justificada y es pequeña: ampliar una decisión existente y su presentación.

### 1.3. Qué debemos conservar

El requisito nuevo no elimina los anteriores. El estado operativo debe seguir funcionando; el mantenimiento debe conservar su mensaje; un valor desconocido debe tener una respuesta previsible. Tampoco queremos introducir código arbitrario en la página ni perder la posibilidad de volver atrás.

Por eso el trabajo incluye leer, modificar, probar, registrar y documentar. La extensión se proporciona para centrar el tiempo en ese proceso. No se espera que desarrolles todo el plugin desde cero ni que prepares herramientas de automatización adicionales.

## 2. Localizar el lugar adecuado para cambiar

### 2.1. Los archivos de un CMS tienen funciones distintas

WordPress utiliza código, configuración, recursos visuales y contenido almacenado en la base de datos. Aunque todo contribuye al mismo sitio, no se modifica ni se protege de la misma manera.

| Ruta dentro de WordPress | Naturaleza y función | Ejemplo |
|---|---|---|
| `wp-admin/` | Código del núcleo para la administración | Pantallas del panel |
| `wp-includes/` | Bibliotecas y funciones del núcleo | Tratamiento interno del contenido |
| `wp-config.php` | Configuración de la instalación | Datos de conexión a la base de datos |
| `wp-content/plugins/` | Código y recursos de extensiones | Aviso del departamento |
| `wp-content/themes/` | Plantillas, funciones y estilos del tema | Presentación general del portal |
| `wp-content/uploads/` | Archivos incorporados a la biblioteca multimedia | Imagen de una noticia |
| `wp-content/mu-plugins/`, si existe | Extensiones que WordPress carga automáticamente | Ajuste del feed interno del laboratorio |

Las entradas, páginas, usuarios y muchos ajustes se guardan en la base de datos. Una página que contiene un shortcode no es, normalmente, un archivo PHP con el nombre de esa página. WordPress obtiene su contenido de la base de datos y genera la respuesta utilizando el código de la aplicación.

En el contenedor del laboratorio, la raíz de WordPress es `/var/www/html`. Por tanto, el plugin instalado se encuentra bajo `/var/www/html/wp-content/plugins/aviso-departamento/`. Esa ruta pertenece al contenedor; no es la carpeta `proyecto` de tu equipo.

### 2.2. Por qué modificamos una extensión

La nueva necesidad pertenece al aviso del departamento. Su código está concentrado en un plugin, de modo que podemos adaptar esa función sin modificar el núcleo de WordPress ni la presentación completa del tema.

Cambiar directamente `wp-includes` dificultaría el mantenimiento: una actualización del CMS podría sustituir el archivo y la modificación quedaría mezclada con código que mantiene otro proyecto. Del mismo modo, cambiar el tema para decidir qué estados existen mezclaría la presentación general del sitio con una función específica del aviso.

Si en UT5 añadiste el ajuste del feed RSS en `mu-plugins`, déjalo en su sitio. Resuelve la comunicación interna con la wiki y es independiente de **Aviso del departamento**. No forma parte de los fuentes que vas a modificar ni del ZIP de esta unidad.

### 2.3. Los recursos de nuestra modificación

En `departamento-web/proyecto` trabajaremos con estos elementos:

| Archivo o carpeta local | Qué contiene | Qué haremos |
|---|---|---|
| `aviso-departamento/aviso-departamento.php` | Registro del plugin, decisiones y construcción del aviso | Leerlo y ampliar el estado admitido |
| `aviso-departamento/assets/estilo.css` | Reglas visuales del aviso | Incorporar el estilo de incidencia |
| `aviso-departamento/CAMBIOS.md` | Explicación del cambio | Anotar necesidad, recursos, pruebas y reversión |
| `empaquetar.py` | Programa auxiliar proporcionado | Ejecutarlo para obtener el paquete |
| `aviso-departamento.zip` | Copia empaquetada de los archivos del plugin | Instalarla en WordPress |

Los tres primeros son fuentes y documentación que conservaremos en Git. El ZIP se puede volver a generar a partir de ellos: es un producto del trabajo, no el lugar donde editamos el código.

**Mini ejercicio 1.** Localiza la configuración de conexión, una imagen subida y el código del shortcode. Indica qué tipo de archivo es cada uno y cuál tocarías para añadir un estado.

## 3. Comprender el recorrido del shortcode

### 3.1. Una instrucción dentro del contenido

Un shortcode es una marca que WordPress sustituye por el resultado de una función registrada. En una página escribimos, por ejemplo:

```text
[estado_servicio estado="mantenimiento"]
```

`estado_servicio` identifica el shortcode; `estado` es el nombre de un atributo y `mantenimiento` su valor. La persona que edita la página no necesita escribir el HTML del aviso. El plugin decide cómo producirlo a partir de ese dato.

Cuando alguien visita la página, WordPress procesa su contenido en el servidor. El navegador recibe el HTML resultante y aplica los estilos. No ejecuta las funciones PHP del plugin.

```mermaid
flowchart TD
    P["Página con shortcode"] --> W["WordPress llama a la función registrada"]
    W --> A["Atributos y valor por defecto"]
    A --> D{"¿Estado admitido?"}
    D -->|Sí| M["Mensaje y clase del estado"]
    D -->|No| N["Mensaje y clase neutros"]
    M --> H["HTML con salida escapada"]
    N --> H
    H --> V["Aviso visible en el navegador"]
    C["Hoja CSS del plugin"] --> V
```

### 3.2. Registrar una función no es ejecutarla inmediatamente

El plugin contiene esta instrucción:

```php
add_shortcode('estado_servicio', 'iaw_estado_shortcode');
```

WordPress queda informado de qué función debe utilizar cuando encuentre ese shortcode. El segundo argumento es el nombre de una función que se llamará en ese momento; por eso aparece como texto y sin paréntesis de ejecución.

La función devuelve una cadena con HTML mediante `return`. WordPress puede colocarla en el lugar del shortcode. Si utilizáramos `echo` directamente, imprimiríamos contenido durante el procesamiento y podríamos perder el control sobre su posición.

También encontrarás una comprobación de `ABSPATH` al comienzo del archivo. Esa constante se define al cargar WordPress; la comprobación evita continuar si alguien intenta ejecutar directamente el archivo del plugin fuera de ese contexto. No necesitamos modificarla para incorporar el estado.

### 3.3. Atributo omitido y valor desconocido

La línea siguiente combina los atributos recibidos con los valores por defecto que reconoce el plugin:

```php
$atributos = shortcode_atts(['estado' => 'operativo'], $atributos, 'estado_servicio');
```

Si se escribe `[estado_servicio]`, falta el atributo `estado` y se utiliza `operativo`. Si se escribe `estado="otro"`, el atributo sí existe: su valor sigue siendo `otro`. La función no lo convierte automáticamente en una opción válida.

Esta distinción es importante. **Un valor por defecto resuelve una ausencia; una comprobación de valores admitidos resuelve una entrada no reconocida.** También un atributo presente pero vacío necesita pasar por la decisión posterior: no equivale a haberlo omitido.

### 3.4. El mapa de estados

La función `iaw_estado_datos` recibe el valor y consulta un array asociativo. En la versión inicial aparece este fragmento:

```php
$estados = [
    'operativo' => 'Servicio operativo',
    'mantenimiento' => 'Servicio en mantenimiento',
];
if (array_key_exists($estado, $estados)) {
    return ['clase' => $estado, 'texto' => $estados[$estado]];
}
return ['clase' => 'desconocido', 'texto' => 'Estado no reconocido'];
```

Cada clave de `$estados` representa un valor admitido. Su valor asociado es el mensaje que se mostrará. Con `mantenimiento`, la búsqueda encuentra la clave y la función devuelve dos datos: la clase `mantenimiento` y el texto `Servicio en mantenimiento`.

Con `otro`, la búsqueda no encuentra una clave y se utiliza la segunda respuesta: clase `desconocido` y texto `Estado no reconocido`. No se añade el contenido recibido a la página como mensaje libre.

El array devuelto permite separar la decisión de su presentación. Una función decide qué texto y clase corresponden; otra construye el párrafo HTML. Para añadir un estado debemos ampliar el mapa y proporcionar el estilo correspondiente, conservando el comportamiento de las entradas desconocidas.

**Mini ejercicio 2.** Explica qué devuelve la función para `mantenimiento` y para `otro`. ¿Cuál es la diferencia entre «atributo omitido» y «valor no reconocido»?

## 4. Validar entradas y escapar salidas

### 4.1. Dos preguntas diferentes

Validar significa comprobar si un dato cumple las condiciones que admite la aplicación. En este ejemplo preguntamos: «¿Este valor está en nuestra lista de estados?». El mapa proporciona una lista cerrada y una respuesta para cualquier valor no reconocido.

Escapar significa preparar un dato para insertarlo de forma segura en un contexto de salida. Preguntamos: «¿Cómo debe representarse este dato dentro del HTML para que sus caracteres no se interpreten como código?». El contexto importa: texto entre etiquetas y valor de un atributo son posiciones distintas.

| Operación | En el plugin | Finalidad |
|---|---|---|
| Comprobar el valor admitido | `array_key_exists` sobre el mapa | Elegir un estado conocido o la respuesta neutra |
| Escapar el texto | `esc_html` | Insertarlo como texto del párrafo |
| Escapar un atributo | `esc_attr` | Insertar la parte correspondiente de la clase |

La validación no sustituye al escape, ni el escape decide qué estados tienen sentido para el departamento. Son responsabilidades complementarias.

### 4.2. Cómo se construye el aviso

La función del shortcode utiliza los datos ya seleccionados:

```php
return '<p class="estado-servicio estado-servicio--' . esc_attr($datos['clase']) . '">'
    . esc_html($datos['texto']) . '</p>';
```

El punto concatena fragmentos de texto en PHP. La primera parte abre un párrafo y su atributo `class`; la segunda incorpora el mensaje y la última cierra la etiqueta. Para mantenimiento, el resultado será equivalente a:

```html
<p class="estado-servicio estado-servicio--mantenimiento">Servicio en mantenimiento</p>
```

La clase común permite dar una forma compartida a todos los avisos. La clase que termina en `--mantenimiento` permite aplicar la variante visual. El navegador recibe ese HTML, no las llamadas a `esc_attr` o `esc_html`.

### 4.3. Qué ocurre con una entrada que contiene etiquetas

Si el valor recibido es `<b>otro</b>`, no coincide con ninguna clave admitida. El plugin debe producir el mensaje neutro, sin convertir esas etiquetas en parte del aviso.

En este caso la lista cerrada ya sustituye la entrada por datos conocidos. Aun así conservamos el escape en el punto donde se produce la salida. Esta organización facilita mantener una protección adecuada si en el futuro los mensajes dejan de ser constantes.

La prueba con etiquetas comprueba el comportamiento de este recorrido. No demuestra por sí sola que toda la aplicación sea segura. Además, el editor de WordPress puede filtrar ciertos contenidos según la cuenta utilizada; si cambia lo que has escrito, comprueba el contenido realmente guardado antes de interpretar el resultado.

Nuestra adaptación no añade formularios administrativos ni operaciones sobre datos. Esas funciones necesitarían controles adicionales, como permisos y protección de las peticiones, que no se resuelven únicamente escapando texto.

**Mini ejercicio 3.** Un compañero propone devolver `'<p>' . $estado . '</p>'` para simplificar. Explica qué pierde respecto a la lista de valores y a la salida escapada.

## 5. Apariencia del aviso y versiones

### 5.1. Dos clases, dos responsabilidades

En el CSS proporcionado, `.estado-servicio` establece propiedades comunes: espacio interior, borde, esquinas y texto destacado. Las reglas específicas cambian la combinación de fondo y color según el estado.

Por ejemplo:

```css
.estado-servicio--mantenimiento {
    background: #fff3d0;
    color: #604500;
}
```

El punto inicial indica que el selector se aplica a una clase. Ese punto aparece en el CSS, pero no se escribe dentro del atributo `class` del HTML. Los nombres deben coincidir exactamente: una diferencia entre `incidencia` e `incidencias` impediría aplicar la regla prevista.

El nuevo aviso necesita un fondo rojizo suave y un texto oscuro legible. También debe decir **Servicio con incidencia**: el color ayuda a reconocerlo, pero no puede ser el único portador de la información. No todas las personas distinguen los colores de la misma manera y una captura puede perder parte de ese contraste.

### 5.2. Cargar el CSS desde WordPress

La extensión utiliza `wp_enqueue_style` para solicitar la carga de su hoja de estilo. `plugins_url` construye la dirección del recurso respecto al archivo del plugin. Esta integración evita tener que escribir una dirección fija como `localhost:8080` dentro del código.

La llamada se registra mediante `add_action('wp_enqueue_scripts', 'iaw_estado_estilos')`: WordPress ejecuta la función cuando prepara los recursos de la parte pública. No hay que llamar manualmente a esa función desde la página de estado.

### 5.3. Dos números de versión que debemos mantener coherentes

El plugin inicial tiene `Version: 1.1.0` en su cabecera y utiliza `1.1.0` como versión de la hoja de estilo. Al preparar la mejora actualizaremos ambos a **1.2.0**.

La cabecera identifica la versión de la extensión en el panel. El argumento de versión del CSS ayuda a que su URL cambie y el navegador solicite el recurso actualizado. No modifica el contenido de la hoja ni garantiza por sí solo que desaparezca cualquier caché intermedia.

Si aparece el texto nuevo con el aspecto anterior, debemos comprobar, por este orden, que la regla existe, que la clase coincide, que el CSS está incluido en el paquete instalado y que el navegador ha recargado el recurso. Cambiar solo el número visible de versión no demuestra que la función esté bien implementada.

## 6. Fuentes, paquete e instalación

### 6.1. El mismo plugin puede tener copias diferentes

Durante el trabajo habrá varios lugares relacionados con el código. Confundirlos explica muchos resultados aparentemente contradictorios.

| Lugar | Qué representa | Cómo se actualiza |
|---|---|---|
| Carpeta local `proyecto/aviso-departamento` | Archivos que estás editando | Editor, cambio de rama o actualización con Git |
| Repositorio de Forgejo | Commits enviados y ramas compartidas | `push` y fusión de propuestas |
| `proyecto/aviso-departamento.zip` | Paquete generado en un momento concreto | `python3 empaquetar.py` |
| Plugin instalado en WordPress | Código que ejecuta el portal | Subir y reemplazar el paquete desde el panel |

Editar el PHP local no cambia automáticamente el ZIP que ya generaste. Crear un ZIP nuevo no sustituye el plugin instalado. Enviar una rama a Forgejo tampoco instala sus archivos en WordPress.

### 6.2. Qué hace el empaquetador proporcionado

`empaquetar.py` recorre la carpeta `aviso-departamento` y crea un ZIP con esa carpeta y sus archivos. La estructura permite que WordPress identifique dónde va la extensión. Cada ejecución sustituye el ZIP anterior del proyecto.

El programa toma los archivos que existen en ese momento en la carpeta de trabajo, incluidos cambios todavía no confirmados en Git. No consulta Forgejo, no comprueba el PHP y no realiza la instalación. Por eso debemos saber en qué rama estamos y revisar qué vamos a empaquetar.

Conservaremos los fuentes y el empaquetador en Git. Excluiremos el ZIP generado mediante `.gitignore`, puesto que podemos reconstruirlo y no facilita la revisión de líneas de código. La exclusión se registrará con el punto de partida para que siga presente durante la reversión.

### 6.3. Pruebas sobre el portal correcto

La adaptación se instala en el **WordPress original, `http://localhost:8080`**. La recuperación de UT5 en `8082` es otro entorno y no se actualiza por instalar un plugin en el original.

Para abrir **Estado del servicio**, utiliza **Páginas → Todas las páginas → Ver**. El tema sencillo del laboratorio puede mostrar las últimas entradas en la portada sin incluir un menú de páginas. Esa ausencia no significa que la página se haya borrado ni impide probarla desde su enlace.

En este laboratorio podemos instalar y probar nuestra rama de mejora antes de fusionarla: estamos comprobando un cambio en un entorno de aprendizaje. En un servicio real con usuarios se prepararía un entorno de pruebas y una autorización de publicación acorde con su funcionamiento.

## 7. Registrar y revisar el cambio en Forgejo

### 7.1. Un punto de partida y una rama de trabajo

La rama `main` conserva la referencia estable del proyecto. Primero incorporaremos los fuentes proporcionados de la versión 1.1.0. Después crearemos `mejora/estado-incidencia` para realizar la adaptación.

Una rama permite trabajar sobre una línea de cambios sin incorporar inmediatamente cada modificación a `main`. No crea otra instalación de WordPress. Al cambiar de rama, Git actualiza los archivos de trabajo correspondientes; el plugin instalado sigue igual hasta que lo sustituyamos.

Un commit registra un conjunto de cambios y tiene un identificador o **hash**. `git status` permite saber qué archivos están pendientes; `git diff` muestra las diferencias todavía no preparadas; `git diff --cached` muestra las que se han seleccionado mediante `git add` para el siguiente commit.

El mensaje debe permitir reconocer la intención, por ejemplo «Añade aviso de incidencia y sus pruebas documentadas». Es más útil que «cambios» porque orienta a quien consulte el historial.

### 7.2. Qué aporta una pull request

Después de enviar la rama, abriremos una **pull request**, o propuesta de incorporación, hacia `main`. Forgejo reúne el cambio de código, una descripción y la posibilidad de revisarlo antes de integrarlo.

La revisión relacionará tres preguntas: qué necesita el departamento, qué archivos cambian y qué pruebas respaldan el resultado. Mirar únicamente el número de líneas modificadas o una captura del aviso no basta para comprobar esa relación.

La actividad puede hacerse individualmente. Revisar tu propia propuesta con una lista de comprobación permite practicar el proceso; no equivale a una revisión independiente, pero evita depender del horario de otra persona para terminar. No se exige configurar aprobaciones obligatorias ni automatizaciones.

### 7.3. Incorporación mediante squash

Usaremos la opción de fusión **squash**. Forgejo reunirá el cambio de la propuesta en un único commit nuevo sobre `main`. Ese commit tendrá un hash distinto de los commits originales de la rama de trabajo.

Esta elección facilita retirar después la mejora como una unidad. Debemos anotar el identificador del commit incorporado en `main`, porque es la referencia que utilizaremos en la reversión. No basta con copiar el último hash que recordemos de la rama de mejora.

Después de fusionar en la web, la copia local de `main` todavía debe actualizarse con `pull`. El modificador `--ff-only` permite avanzar cuando el historial local puede actualizarse directamente y detiene la operación si han aparecido cambios divergentes que necesitan revisión.

**Mini ejercicio 4.** La pull request se ha fusionado y Forgejo muestra 1.2.0, pero WordPress muestra 1.1.0. ¿Qué falta hacer y cómo comprobarías que se ha aplicado?

## 8. Probar el cambio y conservar lo anterior

### 8.1. Una prueba necesita un resultado esperado

«He abierto la página y funciona» es una observación demasiado general. Una comprobación útil indica la entrada, lo que debería ocurrir y lo que realmente se ha observado. Si el resultado no coincide, debemos anotarlo y corregir antes de dar el cambio por terminado.

La tabla de la unidad contiene seis casos:

| Entrada | Qué comprueba | Resultado esperado en 1.2.0 |
|---|---|---|
| `operativo` | Función anterior | Servicio operativo |
| `mantenimiento` | Función anterior | Servicio en mantenimiento |
| `incidencia` | Función nueva | Servicio con incidencia y estilo propio |
| `otro` | Valor desconocido | Estado no reconocido |
| Atributo omitido | Valor por defecto | Servicio operativo |
| Valor con etiquetas | Entrada no admitida | Respuesta neutra sin interpretar las etiquetas |

Las dos primeras son pruebas de **regresión**: detectan si al añadir algo hemos estropeado un comportamiento que ya funcionaba. La tercera comprueba la mejora y las restantes exploran decisiones que no se ven en el caso habitual.

### 8.2. Texto, clase y apariencia

Hay que comprobar el mensaje y su presentación. Un texto correcto puede llevar una clase mal escrita; una clase correcta puede no tener una regla CSS cargada. Con **Inspeccionar** en el navegador podemos identificar el párrafo y observar las reglas aplicadas.

No se exige una investigación completa de las herramientas de desarrollo. Basta con relacionar la clase específica del aviso con la regla que hemos añadido. Esa relación ayuda a localizar un fallo sin cambiar a la vez PHP, CSS y configuración del CMS.

La comprobación como visitante confirma que el resultado también aparece fuera de la sesión administradora. Abriremos la URL de la página en una ventana privada sin iniciar sesión; abrir únicamente la portada no sirve si allí se muestran las noticias en lugar de la página de pruebas.

### 8.3. Qué demuestra cada comprobación

Una revisión de sintaxis puede detectar una llave o un punto y coma que faltan. No demuestra que el texto sea el pedido, que el estilo se cargue o que un valor desconocido se trate correctamente. El número de versión tampoco sustituye esas pruebas.

Usaremos una sola tabla de evidencias. Los seis bloques pueden estar en la misma página, identificados mediante títulos breves, para comparar sus resultados sin producir seis capturas. Documentar de manera breve no significa omitir la comprobación: significa seleccionar información que permita entenderla.

**Mini ejercicio 5.** Solo se ha probado `incidencia`. Escribe dos casos más que puedan descubrir una regresión o una decisión incorrecta por defecto.

## 9. Revertir y recuperar sin borrar la historia

### 9.1. Retirar una mejora también es un cambio

Puede ser necesario retirar una versión aunque se haya revisado: aparece un problema, cambia una decisión o necesitamos comprobar que la recuperación está preparada. En esta práctica simularemos una retirada controlada, no provocaremos una avería nueva.

`git revert` prepara un cambio inverso al introducido por el commit indicado y, en el uso que haremos, lo registra en un commit nuevo. El cambio original sigue en la historia, junto con la información de que se retiró. No se borra lo ocurrido ni se obliga a otras copias del repositorio a sustituir su historial.

Trabajaremos desde `main` actualizado y sin modificaciones pendientes. Abriremos una rama de reversión, revertiremos el commit de incorporación de la mejora y enviaremos una nueva propuesta. También la fusionaremos mediante squash.

### 9.2. Historia y comportamiento son dos cosas distintas

La secuencia puede representarse así. Las letras son etiquetas explicativas; Git mostrará hashes reales:

| Momento en `main` | Cambio registrado | Código resultante | Portal después de instalar ese código |
|---|---|---|---|
| Base | Fuentes iniciales | Versión 1.1.0 | Incidencia no reconocida |
| A | Incorporación de la mejora | Versión 1.2.0 | Incidencia reconocida |
| B | Reversión de A | Versión 1.1.0 | Incidencia no reconocida |
| C | Reversión de B | Versión 1.2.0 | Incidencia reconocida de nuevo |

Después de registrar B, el historial contiene más commits, pero el código ha recuperado el comportamiento anterior. El número de commits no indica que todas las funciones añadidas sigan activas.

WordPress conservará la versión que tenía instalada mientras no la reemplacemos. Para comprobar B hay que actualizar los fuentes locales desde `main`, volver a empaquetar, instalar y observar que `incidencia` se trata como desconocido. Cambiar de rama en el equipo no sustituye ese despliegue.

### 9.3. Recuperar la mejora

Para terminar con la versión 1.2.0, revertiremos el commit B ya incorporado a `main`. Deshacer el cambio que retiró la mejora permite recuperarla sin reescribirla a mano. Se hará de nuevo en una rama, con propuesta, incorporación e instalación.

La secuencia está diseñada para evitar conflictos: no añadiremos otras modificaciones entre estas operaciones. Si aparecen, debemos revisar el estado y los archivos afectados; no resolverlos aceptando todo de forma automática. Una reversión depende de los cambios concretos y del estado del código, no solo del número de versión.

### 9.4. Qué no recupera Git

El repositorio contiene nuestros fuentes, no las entradas, cuentas o ajustes completos de WordPress. En este plugin no hay migraciones de base de datos: volver al código anterior es suficiente para recuperar su comportamiento.

Una extensión que cambiara tablas o transformara datos podría requerir medidas adicionales. Esa es una razón por la que la copia de UT5 y el historial de UT6 se complementan. Tampoco debemos incluir contraseñas o una copia completa del CMS en Git para intentar resolverlo.

**Mini ejercicio 6.** Has ejecutado `git revert` y el portal mantiene el estado nuevo. Explica por qué puede ser correcto y qué falta comprobar antes de concluir que Git ha fallado.

## 10. Documentar lo necesario para continuar

La documentación debe permitir que otra persona entienda la necesidad y sepa comprobar o retirar el cambio. `CAMBIOS.md` ya proporciona los apartados: necesidad, archivos y funciones afectados, comportamiento, pruebas y procedimiento de vuelta atrás.

Una anotación útil explica, por ejemplo, que el PHP decide el estado y el CSS le da su presentación, y señala dónde están los resultados de las pruebas. No es necesario copiar el código completo ni narrar cada clic realizado.

La plantilla de evidencias contiene la tabla, dos explicaciones breves y las referencias de incorporación, reversión y estado final. Los hashes conectan la explicación con los commits concretos; las capturas apoyan resultados visibles, pero no sustituyen los fuentes ni la tabla.

Si utilizas IA, comprueba las propuestas antes de aplicarlas. Un fragmento que muestra el mensaje nuevo puede eliminar la respuesta neutra o cambiar el nombre del shortcode sin que lo adviertas. Debes poder seguir la relación entre entrada, decisión, HTML, CSS y versión instalada.

La entrega es breve y común a las dos prácticas. La prueba controlada comprobará esa comprensión con un caso parecido; no exige memorizar cada pantalla del panel. El objetivo es que puedas explicar qué estás modificando y cómo sabes que el servicio está ejecutando el cambio correcto.

## Referencias para ampliar

Estas referencias son de consulta; no añaden lecturas obligatorias al tiempo de la unidad.

- [Shortcodes de WordPress](https://developer.wordpress.org/plugins/shortcodes/basic-shortcodes/).
- [Escape de salida en WordPress](https://developer.wordpress.org/apis/security/escaping/).
- [Carga de hojas de estilo: wp_enqueue_style](https://developer.wordpress.org/reference/functions/wp_enqueue_style/).
- [Git: revert](https://git-scm.com/docs/git-revert).
- [Forgejo: pull requests y flujo de trabajo](https://forgejo.org/docs/latest/user/collaboration/pull-requests-and-git-flow/).
