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
| Una clase nueva, un título o el orden | `scripts/curriculum_source.py` | `python3 scripts/build_curriculum.py` |
| Un rol (ficha) | `roles/<slug>.md`; catálogo en `data/roles.json` | `python3 scripts/audit.py` |
| Las partes que recorre una ruta | `data/paths.json` | `python3 scripts/build_curriculum.py` |
| Una pregunta de autoevaluación | `autoevaluaciones/preguntas.json` | `python3 scripts/audit.py` |
| Guías, rutas (texto), plantillas, atlas | El archivo correspondiente | `python3 scripts/audit.py` |

> No edites a mano `classes/`, `partes/`, `data/curriculum.*`, `data/manifest.json`, `docs/syllabus.md`, `docs/PROGRAMA-MAESTRO.md`, `roles/README.md` ni `paths/README.md`: se regeneran. El CI falla si hay diferencias sin regenerar.

## Flujo
1. Abre un *issue* (usa las plantillas) o comenta uno existente.
2. Haz un *fork* y crea una rama: `git checkout -b mejora/clase-123`.
3. Cambia lo mínimo necesario y ejecuta la auditoría:
   ```bash
   python3 scripts/audit.py
   ```
4. Abre un *pull request* que explique qué cambia y por qué.

## Criterios de calidad
- **Fuentes primarias** o documentación oficial; las políticas comerciales llevan fecha de consulta.
- **No copiar** textos con derechos: se estudian mecanismos, no se reproducen voces ni obras.
- **Mantener la estructura** de cada clase (propósito, resultados, taller, errores, ejercicios, evidencia, evaluación).
- **Declarar el uso de IA** (herramienta, propósito, verificación humana, decisión final).
- Español claro; no renumerar clases ni romper enlaces.

## Licencia de las contribuciones
El contenido aportado se licencia bajo [CC BY-NC-SA 4.0](LICENSE-CONTENT.md); el código, bajo [MIT](LICENSE).
