# UT4. Implantación de CMS

## Presentación de la unidad

En las unidades anteriores has preparado un entorno web, programado páginas con PHP y trabajado con información almacenada en una base de datos. Ahora utilizaremos esos conocimientos para **implantar aplicaciones web que ya existen y adaptarlas a una necesidad concreta**.

Imagina que formas parte del equipo de sistemas de un departamento de informática. El departamento necesita:

- un portal donde publicar sus servicios y avisos;
- una wiki donde consultar procedimientos de trabajo;
- un espacio donde guardar el código del portal y controlar quién puede modificarlo.

Trabajaremos con **WordPress, DokuWiki y Forgejo**, respectivamente. Las tres aplicaciones formarán un escenario común que conservaremos en UT5 y UT6.

Recibirás un laboratorio preparado con Docker Compose. Tu trabajo consistirá en interpretar su organización, completar la instalación de las aplicaciones, configurarlas, publicar contenido y comprobar sus permisos y su funcionamiento. La unidad se centra en comprender qué hace que una aplicación esté preparada para que otras personas la utilicen.

---

## Pregunta guía de la unidad

> **¿Qué debemos decidir, configurar y comprobar para que una aplicación web responda a las necesidades de una organización?**

Que aparezca una pantalla de bienvenida es solo el comienzo. También debemos saber qué servicio estamos ofreciendo, quién puede utilizarlo y dónde se conserva su información.

---

## Resultado de aprendizaje trabajado

### RA2. Implanta gestores de contenidos seleccionándolos y estableciendo la configuración de sus parámetros.

### Criterios de evaluación del RA

1. Se ha valorado el uso y la utilidad de los gestores de contenidos.
2. Se han clasificado según la funcionalidad principal del sitio web que permiten gestionar.
3. Se han instalado diferentes tipos de gestores de contenidos.
4. Se han diferenciado sus características, como el uso y la licencia.
5. Se han personalizado y configurado los gestores de contenidos.
6. Se han activado y configurado los mecanismos de seguridad proporcionados por los propios gestores de contenidos.
7. Se han realizado pruebas de funcionamiento.
8. Se han publicado los gestores de contenidos.

WordPress y DokuWiki permiten trabajar con dos tipos de CMS. Forgejo complementa el escenario como herramienta de gestión del proyecto y de su código.

---

## Qué vas a aprender

Al terminar esta unidad deberías ser capaz de:

- explicar qué aporta un CMS frente a crear y modificar cada página mediante código;
- distinguir un portal, una wiki y una forja de desarrollo;
- relacionar cada herramienta con una necesidad del departamento;
- diferenciar la licencia de un programa de la licencia de los contenidos que publicamos con él;
- reconocer los servicios, las conexiones y los datos persistentes de un laboratorio Compose;
- completar los asistentes de instalación y configurar las aplicaciones;
- publicar una página y comprobar cómo la ve una persona sin sesión iniciada;
- establecer permisos de lectura y escritura y verificar que se cumplen;
- enviar un pequeño proyecto a Forgejo y distinguir sus archivos de los datos del CMS;
- documentar una implantación con información breve y útil para otra persona.

---

## Relación con el módulo

### Vienes de las UT1, UT2 y UT3

Has trabajado con la infraestructura de una aplicación web, el procesamiento en el servidor y el almacenamiento en una base de datos. Esto te permite entender por qué WordPress necesita PHP y un servicio de base de datos, o por qué parar un contenedor no debería borrar las páginas publicadas.

### Ahora, en la UT4

Asumes el papel de quien implanta una solución existente. Lees su configuración, completas su puesta en marcha y compruebas que responde a los requisitos de uso y acceso.

### Después, en las UT5 y UT6

En UT5 administrarás el portal: usuarios, módulos, contenidos, copias, recuperación y actualizaciones. En UT6 modificarás una pequeña función y gestionarás el cambio mediante Forgejo. Conserva el laboratorio: el trabajo de esta unidad será el punto de partida de las siguientes.

---

## Duración y organización

- **8 horas en centro**.
- **4 sesiones de 2 horas**.

La distribución prevista incluye lectura, explicaciones, prácticas, comprobaciones y preparación de evidencias:

| Trabajo | Tiempo |
|---|---:|
| Fundamentos y seis mini ejercicios | 90 minutos |
| Práctica 1: portal y wiki | 180 minutos |
| Práctica 2: proyecto en Forgejo | 120 minutos |
| Autoevaluación, dudas, incidencias y cierre | 90 minutos |
| **Total** | **480 minutos** |

Secuencia orientativa de trabajo:

1. Comprender el escenario, los tipos de aplicaciones y la arquitectura del laboratorio; comenzar la práctica 1.
2. Completar la instalación y configuración del portal y la wiki; publicar sus contenidos iniciales.
3. Terminar las comprobaciones de la práctica 1 y preparar cuentas, equipos y repositorio en Forgejo.
4. Comprobar los permisos de Forgejo, terminar la entrega conjunta y resolver dudas mediante la autoevaluación.

En semipresencial, este mismo recorrido sirve para organizar la dedicación. Los mini ejercicios y las preguntas de reflexión forman parte del trabajo previsto; no requieren una entrega adicional ni una memoria extensa.

---

## Contenidos de la unidad

1. Necesidades de una organización y elección de aplicaciones web.
2. Gestión de contenidos: contenido, presentación y permisos.
3. WordPress, DokuWiki y Forgejo: utilidad y ejemplos de uso.
4. Licencias de software y de contenido; instalación propia y servicio alojado.
5. Arquitectura del laboratorio: servicios, puertos, red y persistencia.
6. Lectura de `compose.yml` y función del ayudante `lab.py`.
7. Instalación, configuración inicial y publicación.
8. Autenticación, autorización, registro y pruebas de acceso.
9. Repositorios, equipos y operaciones básicas de Git en Forgejo.
10. Comprobaciones y documentación de la implantación.

---

## Idea clave: una aplicación en marcha necesita configuración y comprobaciones

```mermaid
flowchart TD
    N["Necesidad del departamento"] --> D["Elegir y preparar la aplicación"]
    D --> C["Configurar contenido y permisos"]
    C --> P["Probar lectura, escritura y persistencia"]
    P --> V{"¿Cumple lo previsto?"}
    V -->|Sí| U["Servicio preparado para utilizarse"]
    V -->|No| C
```

### Conclusión importante

- El laboratorio proporciona los componentes técnicos para empezar.
- Tú completas la implantación y compruebas el comportamiento de las aplicaciones.
- Un resultado correcto debe poder explicarse y verificarse, además de verse en el navegador.

---

## Herramientas que usaremos

- **WordPress**, para el portal del departamento.
- **DokuWiki**, para la documentación de procedimientos.
- **Forgejo**, para alojar el repositorio y gestionar el acceso al proyecto.
- **Docker y Docker Compose**, para ejecutar los servicios del laboratorio.
- **MariaDB y SQLite**, como formas de almacenar datos utilizadas por las aplicaciones del escenario.
- **Git**, para registrar y enviar cambios del proyecto.
- **VS Code, terminal y navegador**, para observar la configuración, realizar tareas y comprobar resultados.
- **Python**, únicamente para ejecutar el ayudante proporcionado; no tendrás que programarlo.

---

## Qué no vamos a hacer todavía

En esta unidad todavía no vamos a:

- escribir desde cero toda la infraestructura del laboratorio;
- diseñar una web completa ni instalar numerosas extensiones;
- programar un CMS propio;
- configurar un servidor público en Internet con dominio y HTTPS;
- preparar automatizaciones de integración continua;
- realizar las copias, actualizaciones y modificaciones previstas para UT5 y UT6.

El alcance es una implantación pequeña que puedas comprender, configurar y comprobar dentro de las ocho horas disponibles.

---

## Qué serás capaz de construir al final

Al terminar tendrás un entorno local con:

- una página del portal que explica los servicios del departamento;
- una wiki con una portada y un procedimiento enlazado;
- un repositorio privado con la documentación inicial del proyecto;
- cuentas y permisos diferenciados para administrar, modificar o consultar;
- pruebas que demuestran acceso, restricciones de escritura y conservación del contenido.

Por ejemplo, una persona podrá leer el procedimiento sin poder modificarlo, mientras un técnico autorizado podrá enviar una actualización del README a Forgejo.

---

## Productos de trabajo de la unidad

### Práctica 1

Un portal y una wiki implantados a partir del laboratorio proporcionado, con:

- configuración inicial y contenido publicado;
- restricciones de edición verificadas;
- comprobación de persistencia;
- inventario de las aplicaciones y de sus datos.

[Acceder a la práctica 1](practica-1.md).

### Práctica 2

Una organización y un repositorio en Forgejo, con:

- equipos de lectura y escritura;
- un primer cambio enviado mediante Git;
- una prueba de escritura rechazada para la cuenta lectora;
- documentación y evidencias breves del conjunto.

[Acceder a la práctica 2](practica-2.md).

Las dos prácticas forman **una única entrega de UT4**. Utiliza la [plantilla de evidencias](recursos/plantilla-entrega-UT4.zip) y un máximo de cuatro capturas para toda la unidad.

---

## Errores típicos que vamos a combatir

- confundir un CMS con el servidor web o con la base de datos que utiliza;
- creer que las tres herramientas comparten automáticamente usuarios y contenidos;
- ejecutar el laboratorio sin identificar qué servicios se están iniciando;
- confundir el puerto del equipo con el puerto del contenedor;
- interpretar `localhost` como si siempre señalara al mismo equipo;
- considerar que un visitante puede editar porque puede leer una página;
- probar todos los permisos únicamente con la cuenta administradora;
- confundir un commit local con un cambio ya enviado al servidor;
- guardar contraseñas o copias del CMS en el repositorio;
- dar por terminada una instalación sin comprobar su persistencia.

---

## Cómo se evaluará

La evaluación combinará:

- mini ejercicios y autoevaluación para detectar dudas, sin una nota adicional;
- una entrega práctica que reúne las dos prácticas de UT4;
- prueba aplicada (examen).


Se valorará especialmente que el alumnado:

- **entienda** qué necesidad resuelve cada aplicación;
- **explique** la configuración y las conexiones principales;
- **compruebe** tanto las operaciones permitidas como las denegadas;
- **interprete** los resultados y localice errores básicos;
- **documente** lo necesario para que otra persona pueda revisar la implantación.

---

## Consejo de trabajo para esta UT

Antes de ejecutar una tarea, piensa en este orden:

1. ¿Qué necesidad del departamento estoy resolviendo?
2. ¿En qué aplicación o componente estoy trabajando?
3. ¿Qué configuración o dato voy a cambiar?
4. ¿Con qué cuenta debo hacerlo?
5. ¿Qué resultado espero y cómo voy a comprobarlo?

Los [apuntes](apuntes.md) explican los fundamentos. La [guía de comandos](guia-comandos.md) te servirá como consulta cuando necesites recordar una operación.

---

## Resultado esperado al finalizar

Al terminar la unidad deberías poder enseñar el entorno a otra persona y explicar para qué sirve cada aplicación, cómo se relacionan sus componentes, quién puede realizar cambios y qué pruebas has hecho. Esa comprensión te permitirá administrar y adaptar el mismo escenario en las dos unidades siguientes.
