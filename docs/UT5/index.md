# UT5. Administración de CMS

## Presentación de la unidad

En UT4 implantaste los servicios del departamento: un portal en WordPress, una wiki en DokuWiki y un repositorio en Forgejo. Comprobaste que respondían y que sus usuarios tenían los permisos previstos. Ahora el departamento empieza a utilizarlos y aparecen nuevas necesidades.

Una persona debe publicar noticias sin administrar toda la instalación. El portal necesita mostrar el estado de un servicio. Hay avisos preparados que queremos incorporar sin escribirlos uno a uno. Además, debemos conservar los datos antes de cambiar una extensión y demostrar que podemos recuperarlos.

Estas tareas forman parte de la **administración de una aplicación web**. El objetivo es mantener el servicio útil, controlar los cambios y proteger la información que se va acumulando.

Continuaremos con el mismo laboratorio. WordPress será la aplicación principal; DokuWiki mostrará sus novedades mediante un feed. Conservaremos Forgejo para gestionar la adaptación del código en UT6. No hace falta comenzar otra instalación.

---

## Pregunta guía de la unidad

> **¿Cómo podemos adaptar y mantener el portal del departamento sin perder sus contenidos ni dar permisos innecesarios?**

Para responder, no basta con conseguir que una actualización termine. También debemos saber qué cambiamos, qué datos conservamos y qué pruebas demuestran que el resultado es correcto.

---

## Resultado de aprendizaje trabajado

### RA3. Administra gestores de contenidos adaptándolos a los requerimientos y garantizando la integridad de la información.

### Criterios de evaluación del RA

1. Se han adaptado y configurado los módulos del gestor de contenidos.
2. Se han creado y gestionado usuarios con perfiles diferentes.
3. Se han integrado módulos atendiendo a requerimientos de funcionalidad.
4. Se han realizado copias de seguridad de los contenidos.
5. Se han importado y exportado contenidos en diferentes formatos.
6. Se han gestionado plantillas.
7. Se han integrado funcionalidades de sindicación.
8. Se han realizado actualizaciones.
9. Se han obtenido informes de acceso.

Trabajaremos estos criterios con cambios pequeños y comprobables sobre el portal que ya tenemos. Los programas auxiliares se proporcionan para dedicar el tiempo a comprender la administración y validar sus resultados.

---

## Qué vas a aprender

Al terminar esta unidad deberías ser capaz de:

- elegir un rol que permita publicar contenido sin administrar extensiones;
- comprobar una operación permitida y otra denegada con la cuenta adecuada;
- distinguir instalar, activar y configurar un plugin;
- relacionar una función del portal con la extensión que la proporciona;
- diferenciar tema, plantilla y contenido;
- importar y exportar avisos mediante CSV y WXR, comprobando lo que se conserva;
- explicar por qué una exportación de contenido no sustituye una copia completa;
- mostrar las novedades del portal en la wiki mediante RSS;
- identificar qué datos de WordPress están en la base de datos y cuáles en archivos;
- restaurar una copia en un entorno independiente y probar su funcionamiento;
- verificar una actualización comparando el comportamiento anterior y el nuevo;
- interpretar un informe de peticiones HTTP sin confundirlas con personas.

---

## Relación con el módulo

### Vienes de la UT4

Ya tienes un entorno con servicios, persistencia, contenido inicial y cuentas. Esa base permite comprender que cambiar un tema, crear una entrada o hacer una copia afecta a componentes diferentes.

### Ahora, en la UT5

Asumes las tareas de mantenimiento del portal. Utilizas el panel y herramientas de administración para organizar usuarios, incorporar funciones, mover contenido y comprobar una recuperación.

### Después, en la UT6

Adaptarás el código de la pequeña extensión que aquí aprenderás a instalar y actualizar. Forgejo servirá para registrar y revisar esa modificación. Conserva el laboratorio, los archivos de trabajo y la versión 1.1.0 del plugin instalada al terminar esta unidad.

---

## Duración y organización

- **8 horas en centro**.
- **4 sesiones de 2 horas**.

La distribución incluye lectura, explicaciones, prácticas, comprobaciones y evidencias:

| Trabajo | Tiempo |
|---|---:|
| Fundamentos y seis mini ejercicios | 90 minutos |
| Práctica 1: usuarios, módulos y formatos de contenido | 180 minutos |
| Práctica 2: recuperación, actualización e informe | 150 minutos |
| Autoevaluación, dudas, incidencias y cierre | 60 minutos |
| **Total** | **480 minutos** |

Secuencia orientativa de trabajo:

1. Comprender las necesidades de administración y empezar las pruebas de roles y extensiones.
2. Continuar con el tema y el recorrido de importación y exportación de contenido.
3. Completar la integración RSS y crear y restaurar la copia del portal.
4. Comprobar la actualización, interpretar el informe y cerrar la entrega y la autoevaluación.

En semipresencial, este mismo recorrido organiza la dedicación individual. La lectura de los enunciados y las reflexiones están incluidas en los tiempos; no se añade una memoria extensa ni trabajo obligatorio fuera de esas ocho horas. Los apuntes también sirven como consulta durante las prácticas.

---

## Contenidos de la unidad

1. Administración de un CMS y necesidades del departamento.
2. Usuarios, roles y pruebas de permisos.
3. Plugins, shortcodes, temas y plantillas.
4. Herramientas de administración: panel, WP-CLI y ayudante del laboratorio.
5. Importación y exportación de contenidos: CSV y WXR.
6. Sindicación RSS entre WordPress y DokuWiki.
7. Copias de seguridad: base de datos, archivos e integridad.
8. Restauración en un entorno independiente.
9. Actualización controlada y comprobación de funciones anteriores.
10. Informes de acceso y límites de su interpretación.

---

## Idea clave: un cambio termina cuando se ha comprobado

```mermaid
flowchart TD
    N["Necesidad del departamento"] --> P["Preparar el cambio y su recuperación"]
    P --> C["Aplicar la configuración o actualización"]
    C --> V{"¿Funcionan el cambio y las funciones previas?"}
    V -->|Sí| D["Registrar el resultado"]
    V -->|No| R["Revisar o recuperar el estado anterior"]
    R --> P
```

### Conclusión importante

Que un comando finalice o aparezca un número de versión nuevo solo demuestra una parte del proceso. Hay que comprobar el resultado desde la aplicación y con los datos y usuarios pertinentes.

Del mismo modo, tener un archivo de copia no demuestra que podamos recuperar el portal. La restauración y sus pruebas aportan esa evidencia.

---

## Herramientas que usaremos

- **WordPress**, para administrar usuarios, contenido, temas y extensiones.
- **Plugin Aviso del departamento**, en versiones 1.0.0 y 1.1.0, proporcionadas para comparar un cambio de comportamiento.
- **Tema Departamento**, una presentación sencilla que permite observar la separación entre contenido y plantillas.
- **DokuWiki**, para mostrar las novedades del portal mediante RSS.
- **WP-CLI**, para ejecutar tareas de WordPress desde la terminal.
- **Docker Compose y MariaDB**, como infraestructura que ya utiliza el laboratorio.
- **`lab.py`**, para ejecutar WP-CLI, realizar la copia, preparar la recuperación y resumir los accesos.
- **VS Code, terminal y navegador**, para leer archivos y comprobar resultados.

Forgejo permanece en el escenario, pero esta unidad no exige nuevas tareas de administración en la forja.

---

## Qué no vamos a hacer todavía

En esta unidad no vamos a desarrollar una extensión desde cero, diseñar una web completa ni configurar una plataforma avanzada de monitorización. Tampoco vamos a actualizar todas las aplicaciones del laboratorio ni a automatizar copias con tareas programadas.

La actualización obligatoria se limita al plugin suministrado. Así podemos observar un cambio concreto dentro del tiempo disponible y comparar resultados sin depender de las actualizaciones publicadas el día de clase.

La ampliación es voluntaria, queda fuera de las ocho horas y no es necesaria para alcanzar la máxima calificación.

---

## Qué serás capaz de construir al final

Al terminar tendrás un portal con:

- una cuenta editora con permisos comprobados;
- una página que muestra el estado de un servicio mediante un plugin;
- un tema aplicado y comparado con otro;
- tres avisos que has exportado e importado en dos formatos;
- novedades visibles también desde la wiki;
- una copia de WordPress y una recuperación independiente probada;
- una extensión actualizada con su comportamiento verificado;
- un informe sencillo de peticiones HTTP interpretado.

Por ejemplo, podrás explicar por qué una noticia ha vuelto a aparecer tras importarla y por qué ese resultado no demuestra que hayas recuperado también los usuarios y los plugins del sitio.

---

## Productos de trabajo de la unidad

### Práctica 1

Administración y circulación de contenido:

- pruebas del rol Editor;
- instalación y configuración del plugin y del tema;
- exportación e importación de tres avisos en CSV y WXR;
- integración de las novedades mediante RSS.

[Acceder a la práctica 1](practica-1.md).

### Práctica 2

Mantenimiento con comprobaciones:

- copia de la base de datos y los archivos de WordPress;
- restauración en otro proyecto y verificación de su independencia;
- actualización del plugin y pruebas del cambio;
- informe de accesos y preparación de evidencias.

[Acceder a la práctica 2](practica-2.md).

Las dos prácticas forman **una única entrega de UT5**. Utiliza la [plantilla de evidencias](recursos/plantilla-entrega-UT5.zip). El ZIP final debe contener la plantilla completada, CSV, WXR, informe, metadatos de copia y **un máximo de cuatro capturas en total**. La copia completa se conserva en tu equipo.

---

## Errores típicos que vamos a combatir

- dar permisos de administración a quien solo necesita editar noticias;
- probar restricciones utilizando por error la sesión administradora;
- confundir un plugin instalado con uno activo y comprobado;
- pensar que cambiar la portada ha borrado el contenido;
- ejecutar comandos sin distinguir las rutas del equipo y del contenedor;
- atribuir al formato CSV la prevención de duplicados que realiza el importador;
- confundir exportación, sindicación y copia de seguridad;
- copiar solo SQL y olvidar los archivos del CMS;
- probar una recuperación que en realidad redirige al portal original;
- dar una actualización por válida sin probar su función;
- interpretar un total de peticiones como un número de visitantes.

---

## Cómo se evaluará

La evaluación combinará:

- mini ejercicios y autoevaluación para detectar dudas, sin una nota adicional;
- una entrega práctica que reúne las dos prácticas de UT4;
- prueba aplicada (examen).

Se valorará especialmente que el alumnado:

- **configure** usuarios y funciones de acuerdo con una necesidad;
- **distinga** los componentes y los formatos con los que trabaja;
- **compruebe** contenido, permisos, recuperación y cambios;
- **interprete** los resultados sin atribuirles más de lo que demuestran;
- **explique** brevemente las decisiones y las incidencias.


---

## Consejo de trabajo para esta UT

Antes de ejecutar una tarea, piensa en este orden:

1. ¿Qué necesidad del departamento estoy resolviendo?
2. ¿Estoy cambiando contenido, permisos, código o presentación?
3. ¿Trabajo en el original de 8080 o en la recuperación de 8082?
4. ¿Qué se conservará si tengo que volver atrás?
5. ¿Qué resultado espero y cómo voy a comprobarlo?

Consulta los [apuntes](apuntes.md) para entender el proceso y la [guía de comandos](guia-comandos.md) para recordar una orden. Anota resultados cuando los observes, en lugar de reconstruirlos al final a partir de capturas.

---

## Resultado esperado al finalizar

Deberías poder mostrar el portal a otra persona y explicar quién puede administrarlo, cómo se incorporan sus funciones, qué contienen sus exportaciones y cómo has comprobado su recuperación. Esa base te permitirá modificar una función en UT6 sabiendo qué debes conservar y qué necesitas probar después.
