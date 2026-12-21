# Práctica 1. Añadir un estado al plugin del departamento

## Situación de partida

El portal ya muestra si un servicio está operativo o en mantenimiento. El departamento necesita distinguir una **incidencia inesperada** de una intervención programada. Tu tarea es adaptar el plugin para que reconozca ese estado y lo presente con un mensaje y un estilo propios.

Partirás de los fuentes de **Aviso del departamento 1.1.0**, la versión que instalaste al terminar UT5. La estructura y las funciones ya están preparadas. Tú debes identificar dónde se toma la decisión, ampliar el comportamiento, adaptar el CSS y demostrar que lo anterior sigue funcionando.

## Qué vas a aprender y cuánto tiempo tienes

**Duración: 3 horas**, incluidas la lectura, las comprobaciones y la preparación de evidencias.

| Apartado | Tiempo |
|---|---:|
| Identificar y registrar el punto de partida | 35 minutos |
| Realizar la mejora | 65 minutos |
| Empaquetar, instalar y probar | 60 minutos |
| Revisar y confirmar | 20 minutos |

Practicarás la relación entre requisito, código y resultado visible. También distinguirás los archivos que editas, los que registras en Git y los que instala WordPress. La práctica 2 continuará desde la rama que dejarás preparada aquí.

## Antes de empezar

Necesitas el laboratorio anterior en funcionamiento y estos elementos:

- WordPress original en [http://localhost:8080](http://localhost:8080), con **Aviso del departamento 1.1.0** activo.
- La página **Estado del servicio**, creada en UT5. Ábrela desde **Páginas → Todas las páginas → Ver**; el tema sencillo puede no mostrar un menú en la portada.
- Forgejo en [http://localhost:3000](http://localhost:3000), con el repositorio privado `departamento/portal` y la cuenta `tecnico` con los permisos de UT4.
- La copia local del repositorio en `departamento-web/proyecto`.
- El ZIP instalable de la versión 1.1.0 que utilizaste en UT5, conservado como referencia para una posible recuperación.

Trabaja con la cuenta administradora de **WordPress** para sustituir plugins y con `tecnico` en **Forgejo**. Son cuentas de aplicaciones distintas. No necesitas activar Akismet ni Hello Dolly para esta tarea.

Descarga [inicio-ut6.zip](recursos/inicio-ut6.zip) y la [plantilla de evidencias de UT6](recursos/plantilla-entrega-UT6.zip). Descomprime la plantilla y guarda `evidencias-UT6.md` junto a `compose.yml` en `unidades/UT4/practicas/departamento-web/`. Rellenarás el mismo archivo a lo largo de las dos prácticas.

La rama `mejora/estado-incidencia` que crearás en `departamento-web/proyecto` se enviará a Forgejo. Para los commits de la plantilla en GitHub, sigue usando `ut4-ut6-departamento-web` según la [metodología de trabajo de UT4, UT5 y UT6](../UT4/practica-1.md#como-trabajar-en-ut4-ut5-y-ut6).

## 1. Identificar y registrar el punto de partida — 35 minutos

### 1.1. Preparar la copia local antes de incorporar archivos

Abre una terminal en **`departamento-web/proyecto`** y comprueba:

```bash
git status
git remote -v
```

Debes estar dentro del repositorio de Forgejo que creaste en UT4 y `origin` debe apuntar a `departamento/portal`. Si Git indica que no es un repositorio, revisa la carpeta actual; no ejecutes `git init` para crear otro repositorio dentro del existente.

Si quedan cambios de una tarea anterior, identifica y guarda ese trabajo antes de continuar. Cuando la copia esté preparada, sitúate en la rama principal y descarga su estado:

```bash
git switch main
git -c credential.helper= pull --ff-only
```

Cuando se soliciten credenciales de Forgejo, utiliza `tecnico`. La opción `-c credential.helper=` evita reutilizar las credenciales de otra cuenta que hayan quedado almacenadas durante las pruebas de permisos de UT4. El nombre configurado como autor de Git no sustituye a la cuenta que autoriza la conexión.

### 1.2. Incorporar el material proporcionado

Descomprime el contenido de `inicio-ut6.zip` **dentro de `departamento-web/proyecto`**, junto al README que ya existía. No debe quedar una carpeta intermedia `inicio-ut6` entre `proyecto` y los siguientes archivos:

| Ruta respecto a `proyecto` | Contenido |
|---|---|
| `aviso-departamento/aviso-departamento.php` | Código del plugin 1.1.0 |
| `aviso-departamento/assets/estilo.css` | Presentación inicial |
| `aviso-departamento/CAMBIOS.md` | Guion de documentación |
| `empaquetar.py` | Generador del ZIP instalable |

Abre los tres archivos del plugin en VS Code. Localiza la cabecera de versión, `iaw_estado_datos`, la función del shortcode y la carga del CSS. Todavía no añadas el estado nuevo: primero queremos registrar una referencia de partida conocida.

Abre también `.gitignore` del proyecto y añade esta línea, sin quitar las que ya contiene:

```text
/aviso-departamento.zip
```

Ese ZIP se generará después. Lo excluimos porque conservamos los fuentes que permiten reconstruirlo. Registramos la exclusión ahora para que siga existiendo cuando retiremos temporalmente la mejora.

### 1.3. Relacionar los fuentes con la instalación

En una terminal situada en **`departamento-web`**, donde están `compose.yml` y `lab.py`, observa los directorios de WordPress:

```bash
docker compose -p iaw_departamento exec wordpress ls /var/www/html
docker compose -p iaw_departamento exec wordpress ls /var/www/html/wp-content
docker compose -p iaw_departamento exec wordpress ls /var/www/html/wp-content/plugins/aviso-departamento
```

Identifica núcleo, configuración, temas, plugins y subidas usando la tabla de los apuntes. Estos comandos muestran nombres; no es necesario abrir `wp-config.php` ni copiar sus credenciales en las evidencias.

La carpeta del contenedor contiene la **copia instalada**. Editaremos los **fuentes locales** y luego instalaremos un paquete generado con ellos. Si existe `mu-plugins/iaw-feed-interno.php`, conserva ese ajuste del RSS: no pertenece al plugin de esta práctica.

**Comprueba que lo entiendes:** ¿por qué la nueva opción se incorpora a esta extensión y no a `wp-includes`? Relaciona la respuesta con los recursos afectados en `CAMBIOS.md`; no hace falta una entrega separada.

### 1.4. Registrar la base y abrir la rama de mejora

Vuelve a la terminal de **`proyecto`**:

```bash
git add .gitignore aviso-departamento empaquetar.py
git diff --cached --stat
git commit -m "Incorpora fuentes del plugin 1.1.0"
git -c credential.helper= push
git switch -c mejora/estado-incidencia
git status
```

Antes de confirmar, comprueba que la lista corresponde a los archivos previstos. El primer commit conserva la versión inicial; la nueva rama será el lugar de trabajo de la adaptación. Al terminar debes ver `mejora/estado-incidencia` como rama actual y no tener modificaciones pendientes.

Si ya habías registrado exactamente esos fuentes en un intento anterior, Git puede indicar que no hay nada que confirmar. Revisa el historial y la rama antes de repetir pasos; no crees commits vacíos ni borres trabajo para reproducir literalmente los mensajes del enunciado.

## 2. Realizar la mejora — 65 minutos

### 2.1. Traducir la petición en requisitos comprobables

La versión 1.2.0 debe cumplir lo siguiente:

| Requisito | Resultado que debemos observar |
|---|---|
| Admitir `incidencia` | Mensaje **Servicio con incidencia** |
| Distinguir visualmente ese estado | Clase específica, fondo rojizo suave y texto oscuro legible |
| Conservar `operativo` y `mantenimiento` | Mismos mensajes y estilos que antes |
| Conservar la respuesta desconocida | **Estado no reconocido** para valores no admitidos |
| Conservar el valor por defecto | Sin atributo, **Servicio operativo** |
| Mantener la salida controlada | Conservar la lista de valores y `esc_html`/`esc_attr` |
| Identificar la versión | Cabecera del plugin y versión del CSS en **1.2.0** |

No se pide detectar averías automáticamente ni añadir un formulario de configuración. El estado seguirá introduciéndose en el shortcode de la página.

### 2.2. Adaptar el PHP y el CSS

En `aviso-departamento.php`, sigue primero el recorrido de una llamada con `mantenimiento`: atributo, consulta del mapa y construcción del párrafo. Después amplía el mapa de `iaw_estado_datos` para la nueva opción 'incidencia'.

Conserva las claves existentes y la respuesta final para estados desconocidos. No necesitas reescribir `iaw_estado_shortcode` ni utilizar directamente el dato recibido como HTML. Mantén las comas, comillas y llaves de la estructura PHP.

En `assets/estilo.css`, añade la regla de la clase **`.estado-servicio--incidencia`**. El párrafo seguirá utilizando también `.estado-servicio`, de modo que conservará la forma común del aviso. Elige colores legibles para background y color.

Actualiza a `1.2.0` los dos lugares correspondientes del PHP: la cabecera `Version` y el argumento de versión de `wp_enqueue_style`. El primero identifica la extensión; el segundo ayuda a solicitar la hoja de estilo actualizada.

Guarda los archivos. 

### 2.3. Explicar la decisión

Completa los apartados de necesidad, recursos afectados y comportamiento de `CAMBIOS.md`. Identifica la función que decide el estado y la regla que lo presenta. Deja las pruebas pendientes hasta haber observado sus resultados; no marques un caso como correcto solo porque esperas que funcione.

**Qué estás aprendiendo:** una petición se convierte en decisiones concretas sobre archivos y funciones. La separación entre PHP y CSS permite comprobar la lógica y la presentación sin rehacer todo el portal.

## 3. Empaquetar, instalar y probar — 60 minutos

### 3.1. Crear el paquete de los archivos actuales

En **`proyecto`**, ejecuta:

```bash
python3 empaquetar.py
```

El resultado será `proyecto/aviso-departamento.zip`. El programa copia los archivos actuales del plugin al paquete, aunque aún no estén confirmados en Git. No instala nada y no comprueba que PHP o CSS sean correctos.

Si corriges un archivo después, debes ejecutar de nuevo el empaquetador antes de volver a instalar. Reutilizar un ZIP anterior hará que pruebes otra versión del código.

### 3.2. Sustituir la extensión en WordPress

En el **WordPress de `8080`**, con una cuenta administradora:

1. Abre **Plugins → Añadir nuevo plugin → Subir plugin**.
2. Selecciona el ZIP que acabas de generar en `proyecto`, no el ZIP inicial descargado ni el de UT5.
3. Pulsa **Instalar ahora**. Cuando WordPress indique que el plugin ya existe, elige reemplazar la versión instalada por la subida.
4. Vuelve a **Plugins instalados**. Comprueba que **Aviso del departamento** está activo y muestra **1.2.0**. Si ha quedado desactivado, actívalo.

El reemplazo afecta a la extensión; no borra las páginas. El número de versión confirma qué paquete declara estar instalado, pero todavía debemos comprobar su función.

**Si aparecen errores de escritura o una petición de datos FTP:** en este laboratorio PHP se ejecuta como `www-data`. Si los archivos de WordPress pertenecen a `root`, puede fallar la escritura o la comprobación de propiedad con la que WordPress decide cómo instalar. Si ya lo corregiste en UT5 y ahora funciona, no repitas ninguna reparación.

Si reaparece ese problema con la misma instalación del laboratorio, ejecuta desde **`departamento-web`**:

```bash
docker compose -p iaw_departamento exec --user root wordpress chown -R www-data:www-data /var/www
```

La orden ajusta el propietario de los archivos de esta instalación al usuario que ejecuta PHP. Después vuelve a subir el ZIP. No introduzcas credenciales FTP, no apliques permisos `777` y no cambies el Compose para esta práctica. Si persiste el error, conserva el mensaje exacto para revisarlo.

### 3.3. Preparar seis casos en la página de estado

Ve a **Páginas → Todas las páginas → Estado del servicio → Editar**. Reutiliza esa página; no necesitas crear un menú ni cambiar la portada de últimas entradas.

Prepara **seis bloques de tipo Shortcode**, uno por caso. Puedes poner un pequeño encabezado antes de cada bloque para saber qué estás probando. Introduce cada línea siguiente en su bloque correspondiente, sin las marcas del bloque de código del enunciado:

```text
[estado_servicio estado="operativo"]
[estado_servicio estado="mantenimiento"]
[estado_servicio estado="incidencia"]
[estado_servicio estado="otro"]
[estado_servicio]
[estado_servicio estado="<b>otro</b>"]
```

Actualiza la página y ábrela con **Ver página**. Comprueba los resultados contra la tabla de `evidencias-UT6.md`. El caso con etiquetas debe producir la respuesta neutra, sin mostrar «otro» en negrita como resultado del aviso. Si el editor ha alterado el contenido, comprueba qué valor quedó realmente guardado.

### 3.4. Observar y registrar los resultados

Abre la misma URL en una ventana privada sin iniciar sesión. Revisa los seis mensajes y sus estilos. En el aviso de incidencia, usa **Inspeccionar** y comprueba que el párrafo incluye `estado-servicio--incidencia` y que se aplica su regla CSS.

Completa las seis filas de la tabla con lo observado. Si un caso falla, corrígelo, vuelve a empaquetar e instalar y repite las comprobaciones afectadas. Conserva **una captura** que permita ver los resultados; forma parte del máximo de tres capturas de toda la unidad.

Resume las pruebas en `CAMBIOS.md`, sin duplicar una memoria extensa. La tabla de evidencias seguirá siendo el registro principal de resultados.

## 4. Revisar y confirmar — 20 minutos

En **`proyecto`**, revisa y selecciona los cambios del plugin:

```bash
git status
git diff
git add aviso-departamento
git diff --cached
```

Debes ver el nuevo estado, su regla CSS, las dos referencias de versión y la documentación. No deben aparecer contraseñas, archivos del CMS o el ZIP generado. Si detectas algo inesperado, revísalo antes de confirmar.

Cuando la revisión sea correcta:

```bash
git commit -m "Añade aviso de incidencia y sus pruebas documentadas"
git -c credential.helper= push -u origin mejora/estado-incidencia
git status
```

La opción `-u` relaciona esta rama local con su rama remota. Entra en Forgejo y selecciona `mejora/estado-incidencia` para comprobar los archivos enviados. `main` seguirá conservando la base hasta que realices la práctica 2.

**Comprueba que lo entiendes:** en este momento el portal puede ejecutar 1.2.0 mientras `main` sigue en 1.1.0. ¿Qué operación actualizó cada uno de esos lugares?

## Resultado esperado y problemas habituales

Al terminar tendrás el plugin 1.2.0 activo en el original, los seis casos comprobados y la rama de mejora enviada. Conserva la tabla y la captura para la entrega conjunta de las dos prácticas.

Una vez enviada la rama de mejora a Forgejo, vuelve a la raíz del repositorio de entregas. Haz commit y push de `evidencias-UT6.md` con los seis resultados en la rama `ut4-ut6-departamento-web` de GitHub.

| Si observas… | Comprueba primero… |
|---|---|
| La página muestra el shortcode como texto | Que el plugin esté activo y el nombre del shortcode sea correcto |
| Incidencia continúa como desconocido | Que empaquetaste después de guardar y reemplazaste el ZIP en `8080` |
| El texto es correcto pero el color no | Nombre de la clase, regla CSS, paquete y recarga del navegador |
| La página no aparece en la portada | Ábrela desde el listado de páginas; el tema no necesita un menú para probarla |
| Git no envía la rama | Cuenta `tecnico`, URL de `origin` y permisos del equipo sobre `portal` |

Si una modificación PHP deja el portal o el panel inaccesible, puedes desactivar únicamente este plugin desde **`departamento-web`**:

```bash
python3 lab.py wp plugin deactivate aviso-departamento --skip-plugins --skip-themes
```

Las opciones evitan cargar los plugins ordinarios y el tema durante esa operación. Después entra en el panel, reinstala el ZIP conocido de la versión 1.1.0 y actívalo para recuperar el servicio mientras corriges los fuentes. No borres el CMS ni reinicialices los volúmenes. Registra la incidencia brevemente y vuelve a instalar y comprobar la mejora antes de continuar.
