# Práctica 1. Agenda básica con SQLite y PDO

## 1. Título

**Agenda básica de contactos con PHP, SQLite y PDO**

## 2. Sentido de la práctica

Esta práctica sirve para afianzar el patrón completo de acceso a datos con la mínima fricción posible.

La decisión de usar **SQLite** aquí es intencionada:

- elimina la complejidad de administrar un servidor de base de datos separado;
- permite centrar la atención en **PDO**;
- facilita comprender el ciclo CRUD completo antes de pasar a MariaDB/MySQL.

## 3. Objetivos

Al finalizar la práctica deberías ser capaz de:

- conectar PHP con una base de datos SQLite usando PDO;
- crear la tabla principal desde PHP;
- realizar altas, consultas, modificaciones y borrados;
- validar datos en servidor;
- usar consultas preparadas;
- mostrar resultados escapando la salida HTML.


## 4. Contexto funcional

Vas a construir una pequeña agenda web para guardar contactos personales o profesionales.

Cada contacto tendrá, como mínimo:

- nombre;
- email;
- teléfono;


## 5. Estructura sugerida

Deberás crear una nueva rama para esta práctica.

Reutiliza tu carpeta `ut1-entorno-web/` del tema 1 y copiala en `unidades/UT3/`. Cambia su nombre a `ut3-agenda`. 

Estructura de trabajo:

```text
ut3-agenda/
├── compose.yml
├── .env.example
├── .env                 # configuración local; no se entrega
├── .gitignore
├── php/
│   └── Dockerfile
├── nginx/
│   └── default.conf
├── sql/
│   └── init.sql
└── app/
    ├── index.php        # comprobación de la UT1
    └── agenda/
        ├── config/
        │   └── database.php
        ├── public/
        │   ├── index.php
        │   ├── crear.php
        │   ├── editar.php
        │   └── borrar.php
        ├── data/
        │   └── agenda.sqlite
        └── README.md
```

Aunque por el momento no vayamos a usar el contenedor de la base de datos, nos hará falta para la siguiente práctica, por tanto, mantenemos todo el entorno.

## 6. Requisitos obligatorios

### 6.1. Conexión con SQLite mediante PDO
La aplicación debe disponer de una función o archivo centralizado para la conexión (`database.php`).

### 6.2. Creación de tabla desde PHP
Debes crear la tabla `contactos` desde código PHP, no exclusivamente a mano. 
Lo puedes hacer al inicio de `index.php` con la sentencia SQL `CREATE TABLE IF NOT EXISTS ...` .

### 6.3. Operaciones CRUD completas
La aplicación debe permitir:

- crear un contacto (`crear.php`);
- listar contactos (`index.php`);
- editar un contacto (`editar.php`);
- borrar un contacto (`borrar.php`).

El borrado debe realizarse con un formulario POST que envíe el `id` en un campo oculto. `borrar.php` debe rechazar los demás métodos con una respuesta HTTP 405, sin ejecutar el borrado.

### 6.4. Validación en servidor
Como mínimo:

- nombre obligatorio;
- email obligatorio y válido;
- teléfono opcional con longitud razonable.

### 6.5. Consultas preparadas
Las operaciones con datos variables deben usar `prepare()` y `execute()`.

### 6.6. Salida escapada
Los datos mostrados en HTML deben imprimirse con `htmlspecialchars()` o equivalente.

## 7. Modelo de datos mínimo

Tabla: `contactos`

| Campo | Tipo orientativo | Restricciones |
|---|---|---|
| id | INTEGER | Clave primaria, autoincremental |
| nombre | TEXT | Obligatorio |
| email | TEXT | Obligatorio |
| telefono | TEXT | Opcional |


## 8. Fases de trabajo

## Fase 1. Preparar el proyecto

1. Crea la estructura de carpetas.
2. Prepara `config/database.php`.
3. Comprueba que PDO SQLite está disponible.
4. Asegúrate de que la carpeta `data/` existe y tiene los permisos adecuados para que se pueda escribir en ella. Recuerda que SQLite almacena la base de datos en un fichero que residirá en esta carpeta.

## Fase 2. Crear la conexión

Configura una conexión con:

- `PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION`
- `PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC`

## Fase 3. Crear la tabla

La tabla debe poder crearse desde PHP.  
Te recomiendo hacerlo al inicio de `index.php` con la sentencia SQL `CREATE TABLE IF NOT EXISTS ...` .



## Fase 4. Listado principal

En `index.php` muestra:

- listado de contactos;
- botón o enlace a “Nuevo contacto”;
- acciones de editar y borrar por cada fila de contactos.

## Fase 5. Alta de contacto

En `crear.php`:

1. muestra formulario con los campos correspondientes;
2. recoge datos mediante POST;
3. valida;
4. inserta en la base de datos con consulta preparada;
5. redirige al listado de contactos (`index.php`).

## Fase 6. Edición

En `editar.php`:

1. recibe el `id` del contacto que se quiere modificar;
2. carga el registro con los datos actuales;
3. muestra formulario precargado para que el usuario edite los campos que quiera;
4. se recogen los datos por POST y se validan;
5. se ejecuta `UPDATE` en la base de datos.

## Fase 7. Borrado

En `borrar.php`:

1. comprueba que la petición es POST; si no lo es, responde con HTTP 405 y termina sin borrar;
2. recibe por `$_POST` el `id` enviado en el campo oculto del formulario de `index.php`;
3. ejecuta `DELETE` con una consulta preparada;
4. redirige al listado de contactos (`index.php`).

El enlace de edición puede seguir utilizando GET para consultar el contacto y mostrar el formulario. El borrado debe tener un botón dentro de un formulario POST.

## 9. Evidencias a entregar

Entrega esta práctica dentro de tu repositorio privado del módulo, en `unidades/UT3/ut3-agenda/`, y deja accesible:

- código fuente completo;
- captura del listado con varios registros;
- captura de un alta correcta;
- captura o breve explicación de una validación fallida;
- `README.md` indicando:
  - cómo ejecutar el proyecto; 
  - dónde se configura la conexión;
  - cómo se crea la tabla y qué campos tiene;
  - qué validaciones has implementado;
- si has preparado un entorno aislado para ejecutarlo, los archivos necesarios para reproducirlo; si no, el `README.md` debe explicar con precisión el arranque.

No es necesario entregar una interfaz sofisticada. Lo importante es la lógica y la implantación.


## 10. Errores típicos que debes evitar

- usar rutas relativas incorrectas al fichero SQLite;
- olvidar crear la carpeta `data/`;
- mezclar lógica, HTML y SQL sin ningún orden;
- crear la tabla solo desde Adminer o phpMyAdmin;
- concatenar datos del formulario dentro del SQL, debes usar `prepare()` y `execute()`;
- no validar el email;
- borrar con `GET` por simple enlace;
- mostrar datos sin escapar, debes usar `htmlspecialchars()` o equivalente al imprimir datos en HTML;
- no controlar el caso de `id` inexistente.

## 11. Pistas útiles

### Pista 1
Haz primero que funcione el listado aunque esté vacío.

### Pista 2
Después implementa el alta.

### Pista 3
Cuando el alta funcione, editar y borrar serán más sencillos de completar.

### Pista 4
No intentes embellecer la interfaz antes de que el flujo CRUD funcione.

## 12. Ampliaciones opcionales

Si terminas pronto, añade una o varias de estas mejoras:

- añadir un buscador por nombre;
- ordenar por nombre;
- mostrar un mensaje de confirmación tras alta, edición o borrado;
- añadir el campo `notas`;
- evitar emails duplicados;
- pequeño diseño con CSS simple.

## 13. Qué se está evaluando realmente

Aunque parezca una agenda sencilla, esta práctica permite observar casi todo el RA6:

- identificación e integración del SGBD;
- conexión desde PHP;
- creación de tabla desde código;
- consulta y actualización de información;
- seguridad básica;
- verificación de funcionamiento.

## 14. Checklist del alumno antes de entregar

- [ ] La conexión funciona.  
- [ ] La tabla se crea desde PHP.  
- [ ] Puedo insertar un contacto.  
- [ ] Puedo listar contactos.  
- [ ] Puedo editar un contacto.  
- [ ] Puedo borrar un contacto mediante POST y se rechaza el borrado por GET.  
- [ ] He validado nombre y email en servidor.  
- [ ] He usado consultas preparadas.  
- [ ] Escapo la salida al mostrar datos.  
- [ ] He documentado en `README.md` cómo ejecutar la práctica.  
- [ ] He subido la práctica a mi repositorio privado del módulo.  
- [ ] Sé explicar qué hace PDO y por qué uso SQLite aquí.

## 15. Cierre de la práctica

Antes de darla por finalizada, responde en tu README a estas dos preguntas:

1. ¿Qué ventajas te ha dado SQLite para arrancar esta práctica?
2. ¿Qué parte crees que cambiaría si migraras la misma app a MariaDB/MySQL?
