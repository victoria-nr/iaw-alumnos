# UT6. Modificación de CMS

## Presentación de la unidad

El portal del departamento ya está instalado y administrado. En UT4 preparaste sus servicios y permisos; en UT5 incorporaste contenido, extensiones y una presentación sencilla, y comprobaste cómo recuperar una copia. Ahora aparece una necesidad que la configuración del plugin no permite resolver por sí sola.

El aviso del portal distingue entre un servicio **operativo** y uno **en mantenimiento**. Sin embargo, un mantenimiento planificado no es lo mismo que una avería inesperada. El departamento pide añadir un tercer estado: **Servicio con incidencia**, con un aspecto propio que permita reconocerlo.

La petición requiere modificar unas pocas líneas de código. Aprovecharemos ese cambio para recorrer un proceso profesional: localizar los archivos adecuados, entender su funcionamiento, preparar la modificación, comprobar sus efectos y registrar cómo se puede retirar si fuera necesario.

Continuaremos con el laboratorio de UT4 y UT5. WordPress ejecutará el plugin y Forgejo conservará la historia de su adaptación. DokuWiki y el resto de los servicios permanecen en el escenario; esta unidad no exige volver a instalarlos.

---

## Pregunta guía de la unidad

> **¿Cómo incorporamos una mejora pequeña al portal y demostramos que funciona, conserva lo anterior y se puede revertir?**

Responder implica algo más que conseguir que aparezca el mensaje nuevo. Debemos relacionar la necesidad con los archivos modificados, identificar qué versión estamos probando y comprobar qué ocurre cuando volvemos temporalmente a la versión anterior.

---

## Resultado de aprendizaje trabajado

### RA7. Realiza modificaciones en gestores de contenidos adaptando su apariencia y funcionalidades.

### Criterios de evaluación del RA

1. Se ha identificado la estructura de directorios del gestor de contenidos.
2. Se ha reconocido la funcionalidad de los ficheros que utiliza y su naturaleza —código, imágenes, configuración, entre otros—.
3. Se han seleccionado las funcionalidades que hay que adaptar e incorporar.
4. Se han identificado los recursos afectados por las modificaciones.
5. Se ha modificado el código de la aplicación para incorporar nuevas funcionalidades y adaptar otras existentes.
6. Se ha verificado el correcto funcionamiento de los cambios realizados.
7. Se han documentado los cambios realizados.

Trabajaremos estos criterios con una extensión pequeña y proporcionada. La dificultad se concentra en comprender y verificar la adaptación, dentro de las ocho horas disponibles.

---

## Qué vas a aprender

Al terminar esta unidad deberías ser capaz de:

- localizar núcleo, configuración, plugins, temas y archivos subidos en WordPress;
- explicar por qué la mejora pertenece al plugin y qué archivos necesita;
- seguir el recorrido de un shortcode desde el contenido de una página hasta el HTML que recibe el navegador;
- interpretar el mapa de estados, el valor por defecto y la respuesta a una entrada desconocida;
- distinguir la validación de una entrada del escape de una salida;
- adaptar una función y su CSS manteniendo los comportamientos anteriores;
- distinguir los fuentes, el paquete instalable y la copia que está ejecutando el CMS;
- registrar una mejora en una rama y revisar sus diferencias antes de incorporarla;
- preparar una pull request con una explicación breve y pruebas concretas;
- comprobar una reversión en Git y en la aplicación;
- dejar documentación suficiente para que otra persona pueda continuar el mantenimiento.

---

## Relación con el módulo

### Vienes de la UT4 y la UT5

Ya conoces el escenario de servicios y el repositorio `departamento/portal`. También has instalado y actualizado el plugin **Aviso del departamento** hasta la versión 1.1.0. Has observado su resultado desde WordPress y has trabajado con copias de seguridad.

### Ahora, en la UT6

Leerás el código de esa extensión y prepararás su versión 1.2.0. Reutilizarás PHP, arrays, funciones y HTML trabajados anteriormente, aplicados a una modificación acotada dentro de un CMS.

### Al cerrar este bloque

Relacionarás implantación, administración y modificación: un servicio necesita un entorno que lo ejecute, una gestión que conserve sus datos y cambios de código que puedan comprobarse y seguirse en el tiempo. Una copia de seguridad y un historial Git resuelven necesidades diferentes y se complementan.

---

## Duración y organización

- **8 horas en centro**.
- **4 sesiones de 2 horas**.

La distribución incluye la lectura, las explicaciones, el trabajo práctico y las evidencias:

| Trabajo | Tiempo |
|---|---:|
| Fundamentos y seis mini ejercicios | 90 minutos |
| Práctica 1: adaptación del plugin | 180 minutos |
| Práctica 2: revisión, reversión y recuperación | 90 minutos |
| Autoevaluación, dudas, incidencias y cierre | 60 minutos |
| Prueba aplicada conjunta UT4–UT6 | 60 minutos |
| **Total** | **480 minutos** |

Distribución orientativa por sesiones:

1. Fundamentos y mini ejercicios —90 minutos— y comienzo de la práctica 1 —30 minutos—.
2. Continuación de la práctica 1 —120 minutos—.
3. Final de la práctica 1 —30 minutos— y práctica 2 —90 minutos—.
4. Autoevaluación y cierre —60 minutos— y prueba conjunta —60 minutos—.

La prueba se realiza una sola vez para el conjunto UT4–UT6. En semipresencial, este recorrido organiza la misma dedicación individual. Las explicaciones ampliadas sirven también como consulta durante las prácticas: no suponen actividades adicionales ni una memoria extensa.

---

## Contenidos de la unidad

1. Necesidades de adaptación y alcance de una modificación.
2. Estructura de WordPress y naturaleza de sus archivos.
3. Funcionamiento del plugin: shortcode, atributos, funciones y respuesta.
4. Valores admitidos, comportamiento por defecto y escape de salida.
5. Apariencia del aviso: HTML, clases CSS y versiones.
6. Fuentes, paquetes instalables y despliegue en el CMS.
7. Ramas, commits, revisión de diferencias y pull requests.
8. Pruebas de la función nueva y de los comportamientos anteriores.
9. Incorporación mediante squash, reversión y recuperación.
10. Documentación breve y trazabilidad del cambio.

---

## Idea clave: modificar, registrar e instalar son acciones diferentes

```mermaid
flowchart TD
    F["Fuentes del plugin en el equipo"] --> G["Commits y rama en Forgejo"]
    G --> R["Revisión e incorporación a main"]
    R -->|Actualizar la copia local| F
    F --> Z["ZIP de la versión elegida"]
    Z --> W["Plugin instalado en WordPress"]
    W --> P{"¿Coincide con lo esperado?"}
    P -->|Sí| E["Registrar las pruebas"]
    P -->|No| F
```

### Conclusión importante

Una mejora puede estar registrada en Forgejo y seguir sin aparecer en el portal. También es posible probarla en el laboratorio antes de incorporarla a `main`. En cada momento debemos saber qué código hay en cada lugar.

La misma distinción se aplica al volver atrás: revertir un commit modifica el código del repositorio; para comprobar el comportamiento anterior en WordPress hay que empaquetar e instalar esa versión.

---

## Herramientas que usaremos

- **WordPress**, para instalar la extensión y observar sus resultados en el portal original de `http://localhost:8080`.
- **Aviso del departamento**, cuyo código de la versión 1.1.0 se proporciona como punto de partida.
- **PHP, HTML y CSS**, para interpretar la función y adaptar su presentación.
- **VS Code**, para leer y modificar los fuentes y la documentación.
- **Git**, para registrar cambios, trabajar en ramas y preparar la reversión.
- **Forgejo**, para revisar e incorporar las propuestas al repositorio `departamento/portal`.
- **`empaquetar.py`**, para generar el ZIP instalable sin preparar su estructura a mano.
- **Navegador y sus herramientas de desarrollo**, para comprobar mensajes y estilos.

Docker Compose mantiene el laboratorio existente. No necesitamos cambiar sus servicios ni los puertos para realizar esta adaptación.

---

## Qué no vamos a hacer todavía

No vamos a desarrollar un CMS ni una extensión completa desde cero, añadir un sistema de monitorización o diseñar una interfaz de administración. El estado se indica en el shortcode; el plugin no detecta automáticamente si un servidor está fallando.

Tampoco configuraremos un runner, Actions o un despliegue automático. El empaquetado y la instalación manual permiten observar con claridad la relación entre el código y la aplicación.

La ampliación es voluntaria, queda fuera de las ocho horas y no es necesaria para alcanzar la máxima calificación.

---

## Qué serás capaz de construir al final

Tendrás una versión 1.2.0 del plugin que distingue un servicio operativo, un mantenimiento planificado y una incidencia. Conservará una respuesta neutra para valores no reconocidos y un estado por defecto cuando no se indique ninguno.

Además, podrás mostrar la propuesta incorporada en Forgejo, las comprobaciones realizadas y el recorrido que permitió retirar temporalmente la mejora y recuperarla. El portal terminará con la versión 1.2.0 instalada y funcionando.

Por ejemplo, podrás explicar por qué un mensaje nuevo aparece con el color anterior y decidir si debes revisar el CSS, el ZIP instalado o la caché, en lugar de modificar archivos sin una comprobación previa.

---

## Productos de trabajo de la unidad

### Práctica 1

Adaptación del plugin:

- identificación y registro de los fuentes de partida;
- incorporación del estado de incidencia y de su presentación;
- empaquetado, instalación y seis pruebas;
- documentación y envío de la rama de mejora.

[Acceder a la práctica 1](practica-1.md).

### Práctica 2

Revisión y control del cambio:

- pull request e incorporación mediante squash;
- reversión registrada y comprobada en WordPress;
- recuperación de la mejora y cierre de evidencias.

[Acceder a la práctica 2](practica-2.md).

Las dos prácticas forman **una única entrega de UT6**. Usa la [plantilla de evidencias](recursos/plantilla-entrega-UT6.zip). Entregarás los fuentes, `CAMBIOS.md`, la plantilla completada, un historial breve y **un máximo de tres capturas en total**. No debes entregar la instalación completa, las credenciales ni la carpeta `.git`.

---

## Errores típicos que vamos a combatir

- modificar el núcleo cuando la función pertenece a una extensión;
- editar la copia instalada y olvidar registrar el cambio en los fuentes;
- confundir un atributo omitido con un valor desconocido;
- utilizar directamente la entrada como HTML o como clase CSS;
- depender únicamente del color para comunicar el estado;
- dar por correcta una mejora sin probar las funciones anteriores;
- generar un ZIP y asumir que ya se ha instalado;
- fusionar en Forgejo y olvidar actualizar la copia local;
- revertir el commit de la rama original en lugar del commit incorporado mediante squash;
- borrar historia para ocultar un cambio que se quiere retirar;
- concluir que la reversión ha fallado sin reinstalar el código anterior.

---

## Cómo se evaluará

La evaluación combinará los seis mini ejercicios y la autoevaluación de ocho preguntas en AULES —sin una nota adicional—, una entrega práctica y el bloque de UT6 de la prueba aplicada conjunta.

La entrega representa el **30 %** y la prueba controlada el **70 %** de la calificación correspondiente a la parte de RA7 evaluada en el centro. La parte de empresa se conserva por separado según la programación.

La prueba dura 60 minutos para las tres unidades. Incluye cuatro preguntas cerradas de caso y un microcaso por unidad. Se permiten la hoja común de consulta y los datos del enunciado; no IA ni búsquedas externas. Cada RA conserva su calificación propia.

Se valorará especialmente que el alumnado:

- **identifique** los directorios, archivos y funciones implicados;
- **relacione** la modificación con una necesidad concreta;
- **adapte** la función y su presentación conservando lo anterior;
- **verifique** los seis casos y la reversión efectiva en el portal;
- **documente** el cambio y sus referencias de forma breve y comprensible.

Puedes utilizar apoyo durante las prácticas, incluida IA si sigues las indicaciones del centro. Debes verificar lo que aplicas y poder explicar y resolver individualmente un caso parecido en la prueba controlada.

---

## Consejo de trabajo para esta UT

Antes de cambiar un archivo o ejecutar un comando, piensa:

1. ¿Qué comportamiento necesito conseguir?
2. ¿En qué archivo se decide ese comportamiento?
3. ¿Estoy trabajando en los fuentes, en Forgejo o en la instalación?
4. ¿Qué versión debería estar activa después de este paso?
5. ¿Qué resultado concreto demostrará que lo he hecho bien?

Consulta los [apuntes](apuntes.md) para entender el proceso y la [guía de comandos](guia-comandos.md) como recordatorio. Anota los resultados al observarlos y conserva una sola tabla de evidencias.

---

## Resultado esperado al finalizar

Deberías poder enseñar el aviso nuevo y explicar de dónde sale, qué archivos lo producen, qué pruebas conservan la confianza en el cambio y cómo comprobaste su retirada y recuperación. Esa relación entre necesidad, código y servicio en funcionamiento es el objetivo de la unidad.
