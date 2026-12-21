# Práctica 2. Revisar, integrar y revertir el cambio

## Situación de partida

En la práctica 1 preparaste la versión 1.2.0 y comprobaste el estado de incidencia en WordPress. El código está en la rama `mejora/estado-incidencia`, enviada a Forgejo. Ahora debemos incorporarlo a la referencia estable del proyecto y demostrar que podemos retirarlo y recuperarlo de forma controlada.

La retirada es una simulación de mantenimiento: no hace falta provocar un fallo nuevo. Queremos comprobar que el historial explica lo sucedido y que somos capaces de hacer efectiva la versión elegida en el portal.

## Qué vas a aprender y cuánto tiempo tienes

**Duración: 1 hora y 30 minutos**, incluidas la revisión y las evidencias.

| Apartado | Tiempo |
|---|---:|
| Revisar e incorporar la propuesta | 25 minutos |
| Comprobar la reversión | 35 minutos |
| Recuperar la mejora y cerrar | 30 minutos |

Trabajarás con una pull request, identificarás el commit incorporado mediante squash y distinguirás la reversión del código de su instalación en WordPress. La revisión individual es suficiente: no necesitas coordinarte con otra persona ni configurar aprobaciones obligatorias.

## Antes de empezar

Comprueba que tienes:

- la rama `mejora/estado-incidencia` enviada a `departamento/portal`;
- las seis pruebas de la práctica 1 terminadas y anotadas;
- el WordPress original de `8080` con el plugin 1.2.0 activo;
- `CAMBIOS.md` actualizado y sin modificaciones pendientes en los fuentes;
- la plantilla de evidencias que continuarás completando aquí.

Ejecuta los comandos de Git de Forgejo y los de empaquetado desde **`departamento-web/proyecto`**. Las propuestas se gestionan en **Forgejo, `http://localhost:3000`**, con `tecnico`. Los ZIP se instalan en **WordPress, `http://localhost:8080`**, con su cuenta administradora.

Mantén la página con los seis casos durante toda la práctica. Su contenido no se cambiará al revertir el plugin; así podremos comparar cómo responde cada versión a las mismas entradas.

## 1. Revisar e incorporar la propuesta — 25 minutos

### 1.1. Abrir la pull request hacia la rama correcta

En Forgejo:

1. Entra en la organización `departamento` y abre el repositorio **`portal`**.
2. Ve a **Pull requests** o **Solicitudes de incorporación** y crea una nueva propuesta. También puedes utilizar el aviso que aparece al enviar una rama reciente.
3. Selecciona **`main` como rama de destino o base** y **`mejora/estado-incidencia` como rama de origen o comparación**.
4. Comprueba esa dirección antes de continuar: queremos incorporar la mejora a la versión estable.
5. Escribe el título **Añade estado de incidencia al portal**.

La descripción debe explicar brevemente la necesidad, los archivos y funciones afectados y los resultados de las pruebas. Puedes resumir la tabla que ya has completado; no hace falta redactar una segunda memoria. Si utilizas un enlace a `CAMBIOS.md`, comprueba que muestra la versión de la rama de mejora.

### 1.2. Revisar las diferencias con los requisitos delante

Abre la pestaña de archivos modificados o **diff**. Las líneas añadidas y retiradas permiten observar exactamente qué se incorporará.

Comprueba lo siguiente:

- el PHP admite `incidencia` y conserva los dos estados anteriores;
- la respuesta desconocida y el valor por defecto siguen presentes;
- se mantienen `esc_html` y `esc_attr`;
- la clase de incidencia tiene su regla CSS y las versiones indican 1.2.0;
- la documentación corresponde al cambio probado;
- no aparecen ZIP, credenciales ni datos del CMS.

Los fuentes iniciales ya se incorporaron a `main` al comienzo de la práctica 1. Por eso esta propuesta debe mostrar principalmente la **adaptación de 1.1.0 a 1.2.0**, no toda la instalación de WordPress.

Si descubres un fallo, corrígelo en la rama local de mejora, vuelve a probar lo afectado, confirma y envía el cambio a esa misma rama. La propuesta se actualizará. No la fusiones mientras la comprobación siga pendiente.

### 1.3. Fusionar mediante squash

Cuando la revisión y las pruebas sean correctas, utiliza el desplegable del botón de fusión y selecciona **squash**, que puede aparecer como «combinar commits» o una traducción equivalente. Confirma la operación y comprueba que la propuesta queda marcada como fusionada.

Esta opción incorpora los cambios mediante **un único commit nuevo en `main`**. No elijas una fusión con un commit de merge adicional: la secuencia de reversión de esta práctica utiliza el commit simple producido por squash.

Si no aparece el botón de fusión, comprueba la cuenta y los permisos del equipo `mantenimiento` sobre `portal`: necesita escritura en código y solicitudes de incorporación. La cuenta `responsable` puede revisar esa configuración; no es necesario convertir `tecnico` en propietario de la organización ni darle administración general.

### 1.4. Actualizar la copia local e identificar la incorporación

**Después de fusionar en Forgejo**, vuelve a la terminal:

```bash
git status
git switch main
git -c credential.helper= pull --ff-only
git log --oneline -3
```

El árbol de trabajo debe estar limpio antes de cambiar de rama. Tras descargar, abre el PHP local y comprueba la versión 1.2.0 y el nuevo estado. Así verificas que `main` local ya contiene la incorporación.

Anota en la plantilla el **hash del commit de incorporación que aparece en `main`**. Un hash es el identificador que Git muestra al principio de la línea del historial. Si el título coincide con la propuesta, eso ayuda a localizarlo; confirma también sus cambios en Forgejo o con `git show`.

En los comandos siguientes llamaremos a ese identificador **`HASH_MEJORA`**. Es una marca del enunciado: debes sustituirla por tu hash real, sin escribir las palabras `HASH_MEJORA` ni añadir signos `< >`. No utilices el hash del commit original de la rama de trabajo, porque squash ha creado otro commit.

**Qué has conseguido:** la mejora está incorporada en Forgejo y descargada en la rama principal local. El portal sigue ejecutando la copia 1.2.0 que instalaste en la práctica anterior; la fusión no realizó una instalación automática.

## 2. Comprobar la reversión — 35 minutos

### 2.1. Preparar la retirada en una rama nueva

Desde `main` actualizado y sin cambios pendientes, crea una rama de reversión. Sustituye la marca por el identificador anotado:

```bash
git switch -c reversion/estado-incidencia
git revert --no-edit HASH_MEJORA
git show --stat HEAD
git status
```

`git revert` crea un commit que aplica el cambio inverso al indicado. `--no-edit` conserva el mensaje propuesto por Git y evita abrir un editor de texto para confirmarlo. No borra el commit original.

Abre el PHP y el CSS locales. En esta rama deben haber vuelto a la versión 1.1.0: el mapa ya no admite incidencia y desaparece su regla específica. `CAMBIOS.md` también vuelve a su contenido anterior porque formaba parte del cambio revertido.

La plantilla de evidencias está fuera de esos fuentes y conserva tus resultados. Tampoco se elimina lo registrado en la pull request: el historial permite consultar la mejora aunque esté retirada.

### 2.2. Enviar y revisar la propuesta de retirada

Envía la rama:

```bash
git -c credential.helper= push -u origin reversion/estado-incidencia
```

Ahora ve a Forgejo. Crea una pull request de **`reversion/estado-incidencia` hacia `main`**, con un título como **Retira temporalmente el estado de incidencia**.

Indica que se trata de la comprobación de recuperación prevista en la práctica. Revisa que el diff retira la mejora y deja el punto de partida. Fusiona también mediante **squash** y espera a que la propuesta figure como fusionada.

### 2.3. Descargar y empaquetar la versión retirada

**Solo después de esa fusión**, ejecuta:

```bash
git switch main
git -c credential.helper= pull --ff-only
git log --oneline -3
python3 empaquetar.py
```

Anota el **hash del commit de reversión incorporado en `main`**. Lo llamaremos **`HASH_REVERSION`** y se utilizará para recuperar la mejora. De nuevo, es el hash resultante de squash, no el del commit que se creó en tu rama local.

El empaquetador ha sustituido `aviso-departamento.zip` por un paquete de los fuentes actuales, que deben indicar 1.1.0. El nombre del ZIP es el mismo que antes; su contenido es distinto.

### 2.4. Aplicar y verificar la retirada en WordPress

En el WordPress de `8080`, entra en **Plugins → Añadir nuevo plugin → Subir plugin**. Sube el ZIP que acabas de generar y confirma el reemplazo de la versión instalada, aunque la versión subida sea anterior. Comprueba que queda activo y que el panel muestra **1.1.0**.

Abre **Estado del servicio** mediante su enlace y recarga. El caso `incidencia` debe mostrar ahora **Estado no reconocido**, con el estilo neutro. Es el resultado correcto de la retirada: la versión inicial no conoce ese valor. Los bloques de la página siguen conteniendo las mismas entradas.

Anota el resultado en la fila **Revertir y reinstalar** de la plantilla y conserva una captura de esa comprobación. Puedes incluir en ella el rótulo del caso para identificar que el mensaje neutro corresponde a `incidencia`.

No hace falta crear otra tabla completa. Si el resultado no coincide, comprueba la rama empaquetada, el ZIP seleccionado, el puerto del portal y la versión instalada antes de concluir que ha fallado Git.

**Comprueba que lo entiendes:** ¿por qué la página podía seguir mostrando incidencia después de revertir en Git, pero antes de reemplazar el plugin? La explicación se incorporará a la plantilla, dentro del límite previsto.

## 3. Recuperar la mejora y cerrar — 30 minutos

### 3.1. Preparar la recuperación a partir de la retirada

La entrega debe terminar con el estado de incidencia funcionando. Para recuperarlo revertiremos el commit que retiró la mejora. No hace falta escribir otra vez las modificaciones a mano.

Desde `main`, con la reversión ya descargada y sin cambios pendientes, sustituye **`HASH_REVERSION`** por el identificador real anotado en el apartado anterior:

```bash
git switch -c recuperar/estado-incidencia
git revert --no-edit HASH_REVERSION
git show --stat HEAD
git -c credential.helper= push -u origin recuperar/estado-incidencia
```

Los fuentes deben volver a 1.2.0, incluida la documentación que había acompañado a la mejora. Esto sucede porque estamos aplicando el cambio inverso de la retirada, no porque Git reconozca o interprete los números de versión del plugin.

### 3.2. Incorporar la recuperación

En Forgejo, crea la propuesta de **`recuperar/estado-incidencia` hacia `main`**, con un título como **Recupera el estado de incidencia**. Explica que la retirada ya se ha comprobado en el portal y que se recupera la versión final de la práctica.

Revisa el diff, fusiona mediante **squash** y comprueba que la propuesta queda fusionada. Después vuelve a la terminal:

```bash
git switch main
git -c credential.helper= pull --ff-only
python3 empaquetar.py
```

No ejecutes este último bloque antes de fusionar: empaquetarías la versión que siguiera en `main` en ese momento.

### 3.3. Instalar la versión final y completar la documentación

En el Wordpress de  `8080` sustituye el plugin de aviso departamento por el ZIP recién generado, siguiendo el mismo procedimiento del apartado 2.4. Comprueba que figura activo como **1.2.0**, que incidencia vuelve a mostrar su mensaje y estilo y que los seis casos siguen dando los resultados de la tabla.

Completa la fila **Recuperar 1.2.0**. Conserva una única tabla de la versión final y las filas específicas de retirada y recuperación; no se piden tres memorias de pruebas.

Revisa `CAMBIOS.md`. Si falta explicar la reversión comprobada, añade unas líneas indicando el procedimiento y su resultado. Si lo has modificado, registra ese cierre desde `main`:

```bash
git add aviso-departamento/CAMBIOS.md
git commit -m "Documenta la reversion comprobada y la recuperacion"
git -c credential.helper= push
```

Este bloque solo es necesario si hay cambios de documentación. No debes crear un commit vacío. La corrección documental no cambia el comportamiento del plugin ya probado.

### 3.4. Preparar una única entrega

Obtén el historial final desde `proyecto`:

```bash
git log --oneline -8 > historial.txt
git rev-parse --short HEAD
```

La primera orden guarda las últimas ocho referencias de commits en un archivo. La segunda muestra el identificador del estado final; anótalo en el mismo `evidencias-UT6.md` de la práctica 1, junto con los hashes de incorporación y reversión. Si has añadido el cierre documental, ese será el último commit.

Prepara **un único ZIP de entrega** con:

- la carpeta de fuentes `aviso-departamento`, incluido su `CAMBIOS.md` final;
- `evidencias-UT6.md` completado;
- `historial.txt`;
- **máximo tres capturas en total**: resultados del plugin, propuesta de mejora fusionada y reversión comprobada.

`CAMBIOS.md` ya está dentro de la carpeta del plugin: no hace falta duplicarlo en la raíz de la entrega. El ZIP de entrega es distinto del ZIP instalable; el primero reúne evidencias y fuentes, mientras que el segundo sirve para instalar la extensión.

No incluyas `.git`, credenciales, toda la instalación de WordPress ni una copia de la base de datos. No añadas `historial.txt` al repositorio: es un extracto para la entrega, no un archivo necesario para ejecutar el proyecto.

Las dos explicaciones de la plantilla tienen un máximo de 80 palabras cada una. La incidencia principal y la ayuda utilizada se resumen en cuatro líneas. Si utilizaste IA, indica qué propuesta verificaste; no entregues conversaciones completas.

Vuelve a la raíz del repositorio de entregas y haz commit y push del `evidencias-UT6.md` completado en la rama `ut4-ut6-departamento-web`. Marca la pull request de GitHub como lista para revisión. Incluye la versión final de la plantilla y el `historial.txt` de Forgejo en el ZIP y sube el ZIP a la **tarea de UT6 en AULES**.

## Resultado esperado y problemas habituales

Al terminar, `main` y los fuentes finales contienen la mejora, WordPress ejecuta 1.2.0 y las evidencias permiten seguir su incorporación, retirada y recuperación. El historial conserva esas operaciones.

| Si observas… | Cómo actuar |
|---|---|
| Git indica que hay cambios locales pendientes | Lee `git status` y `git diff`; identifica y guarda el trabajo antes de cambiar de rama o revertir |
| `pull --ff-only` no puede avanzar | Revisa la rama y el historial; no sustituyas automáticamente la orden por una fusión ni un push forzado |
| El hash no existe | Comprueba que descargaste `main` y copiaste un identificador real, no la marca del enunciado |
| Git pide elegir un padre de merge | Revisa si incorporaste con merge en lugar de squash; pide ayuda antes de elegir opciones al azar |
| Aparece un conflicto durante `revert` | Identifica los archivos con `git status`; detén la secuencia y revisa el diff con ayuda |
| WordPress mantiene la versión anterior | Comprueba que generaste el ZIP después de actualizar `main` y que lo reemplazaste en `8080` |

Si necesitas cancelar una reversión que está detenida por conflictos, `git revert --abort` cancela esa operación en curso; no se utiliza para retirar una reversión ya completada. En la secuencia prevista no debería haber conflictos si se parte de las ramas indicadas y no se intercalan otros cambios.

No utilices `reset --hard` ni un push forzado para borrar el recorrido. La finalidad es demostrar qué ocurrió y qué versión ejecuta el portal, conservando una historia comprensible.
