# 🤝 Guía de contribución

¡Gracias por querer mejorar el programa! Toda contribución debe respetar el [Código de conducta](CODE_OF_CONDUCT.md).

## Formas de ayudar
- 🐞 Corregir errores de contenido, ortografía o enlaces.
- 📚 Aportar fuentes verificables (con fecha de consulta) a [`sources/`](sources/FUENTES.md).
- ✍️ Desarrollar una clase o ficha de atlas con contenido propio.
- 🧭 Proponer rutas, cargos o ejercicios.

## Dónde se edita cada cosa
| Quieres cambiar… | Edita | Luego |
|---|---|---|
| Una clase nueva o el orden | `scripts/curriculum_source.py` y `data/partes/NN.json` | `python3 scripts/renumerar.py` y luego `python3 scripts/build_curriculum.py` |
| El contenido de una clase | `data/clases/BB/CC.md` | `python3 scripts/check_clase.py BB CC` y `python3 scripts/build_curriculum.py` |
| Los glosarios | La tabla «Glosario» de la clase o `data/glosario/*.json` | `python3 scripts/build_curriculum.py` |
| Un premio, beca o convocatoria | `data/premios/*.json` | `python3 scripts/build_curriculum.py` y `python3 -m unittest discover -s tests` |
| Un rol (ficha) | `roles/<slug>.md`; catálogo en `data/roles.json` | `python3 scripts/audit.py` |
| Las partes que recorre una ruta | `data/paths.json` | `python3 scripts/build_curriculum.py` |
| Una pregunta de autoevaluación | `autoevaluaciones/preguntas.json` | `python3 scripts/audit.py` |
| Guías, rutas (texto), plantillas, atlas | El archivo correspondiente | `python3 scripts/audit.py` |

> No edites a mano `classes/`, `partes/`, `data/curriculum.*`, `data/manifest.json`, `docs/syllabus.md`, `docs/PROGRAMA-MAESTRO.md`, `roles/README.md` ni `paths/README.md`: se regeneran. El CI falla si hay diferencias sin regenerar.

## Numeración
Cada bloque numera sus clases desde 01, sin cantidad fija. Una clase se cita como **bloque.clase** (`07.34`), vive en `classes/07/34/` y, si está desarrollada, su fuente es `data/clases/07/34.md`.

- Añadir, insertar o mover clases dentro de un bloque solo cambia la numeración de ese bloque. `scripts/renumerar.py` mueve los archivos y actualiza las citas; ejecútalo **antes** de regenerar.
- Un bloque nuevo se agrega al final, para no alterar los demás.
- Para cambiar un título, actualiza a la vez `data/curriculum.json` y `data/partes/NN.json`: el título identifica la clase al renumerar.
- Escribe las citas como «clase BB.CC» o con un enlace cuyo texto empiece por BB.CC, para que la herramienta las reconozca.

- Se puede insertar un **bloque entero** en medio: `scripts/renumerar.py` identifica cada clase por el título de su bloque y el suyo. Revisa antes el plan con `python3 scripts/renumerar.py --simular`. Los enlaces a partes y los campos numéricos de `data/` se actualizan solos; las columnas con números sueltos (laboratorios, plantillas, atlas) se revisan a mano.

## Flujo
1. Abre un *issue* (usa las plantillas) o comenta uno existente.
2. Haz un *fork* y crea una rama: `git checkout -b mejora/clase-07-34`.
3. Cambia lo mínimo necesario y ejecuta la auditoría:
   ```bash
   python3 scripts/audit.py
   ```
4. Abre un *pull request* que explique qué cambia y por qué.

## Criterios de calidad
- **Fuentes primarias** o documentación oficial; las políticas comerciales llevan fecha de consulta.
- **No copiar** textos con derechos: se estudian mecanismos, no se reproducen voces ni obras.
- **Mantener la estructura** de cada clase: las secciones, las figuras y el mínimo de 5000 palabras que valida `scripts/clases.py` (`python3 scripts/check_clase.py BLOQUE CLASE`).
- **Declarar el uso de IA** (herramienta, propósito, verificación humana, decisión final).
- Español claro; no dejar numeraciones ni enlaces desactualizados.

## Licencia de las contribuciones
El contenido aportado se licencia bajo [CC BY-NC-SA 4.0](LICENSE-CONTENT.md); el código, bajo [MIT](LICENSE).
