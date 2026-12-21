# UT6. Guía de comandos y funciones


Todos los comandos `lab.py` se ejecutan dentro de `departamento-web`. Los comandos Git de modificación se ejecutan en `departamento-web/proyecto`. El ayudante utiliza el nombre de proyecto `iaw_departamento`; no mezcles sus comandos con un `docker compose up` sin `-p`, porque crearía otro proyecto.


| Necesidad | Comando o función |
|---|---|
| Crear rama | `git switch -c mejora/estado-incidencia` |
| Ver diferencias | `git diff` |
| Confirmar fuentes | `git add aviso-departamento` y `git commit -m "Añade estado de incidencia"` |
| Enviar rama | `git -c credential.helper= push -u origin mejora/estado-incidencia` |
| Volver a estable | `git switch main` y `git pull --ff-only` |
| Ver hashes | `git log --oneline -8` |
| Revertir un commit normal | `git revert HASH` |
| Empaquetar desde proyecto | `python3 empaquetar.py` |
| Valor por defecto | `shortcode_atts` |
| Comprobar una clave del mapa | `array_key_exists` |
| Escape de texto HTML | `esc_html` |
| Escape de atributo HTML | `esc_attr` |
| Registrar shortcode | `add_shortcode` |
| Cargar CSS con versión | `wp_enqueue_style` |

El hash para revertir es el del commit squash de incorporación en `main`. Empaquetar genera un ZIP; subirlo e instalarlo aplica el cambio en WordPress. Ninguna de estas acciones ocurre automáticamente por hacer push.
