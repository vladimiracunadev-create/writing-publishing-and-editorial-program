# Historial de cambios

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/) y [Versionado Semántico](https://semver.org/lang/es/). Mientras la versión sea `0.x`, la estructura puede cambiar entre entregas.

## [Sin publicar]

### Añadido
- **Bloque 23 — Premios literarios, certámenes internacionales y oportunidades profesionales del escritor:** 26 clases desarrolladas con figuras SVG y guía del bloque.
- **Atlas de premios literarios y certámenes** y catálogo en JSON y CSV, con fecha de consulta y nivel de verificación; consultas con `scripts/premios.py`.
- **Ruta 30**, nueve plantillas de investigación y postulación, competencias en catorce fichas de rol y preguntas de autoevaluación.
- Pruebas automatizadas de renumeración y del catálogo, ejecutadas en CI.

### Cambiado
- **Bloques 23 a 50 renumerados como 24 a 51.** La [tabla de equivalencias](docs/EQUIVALENCIAS-BLOQUES.md) indica el código nuevo de cada clase; los enlaces a las direcciones anteriores dejan de funcionar.
- **Numeración propia por bloque:** cada bloque numera sus clases desde 01; una clase se cita como bloque.clase y vive en `classes/BB/CC/`. Se actualizaron rutas, roles, guías, índices y navegación. Los enlaces a las direcciones antiguas dejan de funcionar; la [tabla de equivalencias](docs/EQUIVALENCIAS-NUMERACION.md) indica la nueva de cada clase.
- Navegación de cada clase: clase anterior y siguiente, bloque anterior y siguiente, bloque, índice e inicio.
- Orden interno: en el bloque 19, las pruebas de imprenta, los archivos digitales y la corrección asistida pasan antes de la relación con el autor; en el bloque 45, el pitch pasa antes del simulador.
- El glosario enlaza cada término con su bloque y sus clases.

### Contenido
- **Glosarios:** simple, profesional, vocabulario del oficio, conceptos frente a frente, términos que se confunden, inglés–español, voces en inglés, siglas, cargos, diccionario por letra y glosario de cada bloque.
- **1123 clases desarrolladas** (bloques 01 a 51), cada una con al menos 5.000 palabras, ejemplo guiado, práctica, ejercicios, autoevaluación, evidencia, fuentes y figuras SVG. Fuente en `data/clases/`, validada por `scripts/clases.py`.
- Fichas y clases de Affinity Publisher y Sigil actualizadas (consulta del 2026-12-25).

### Pendiente
- Buena parte de las fuentes de las clases está marcada como sugerida y no consultada; falta verificarlas y hacer una revisión experta y de estilo.

## [0.1.0] — 2026-12-20
Primera versión pública del programa.

### Contenido
- **Currículo de tamaño variable:** 50 partes de 12 a 39 clases (1097 clases en total), con título temático propio por clase. No hay un número cerrado: se amplía en [`scripts/curriculum_source.py`](scripts/curriculum_source.py).
- **57 roles profesionales** en 8 familias ([`roles/`](roles/README.md)), con ficha detallada, ruta de formación y progresión: escritores, guionistas, editores, gerentes editoriales, productores, directores, actores, diseño, datos, comunidad y legal.
- Partes para los roles de dirección y gerencia editorial, guion y dramaturgia audiovisual, y escena, pantalla y producción de obras, además de periodismo, poesía, humor, metadatos, publicación científica, bibliotecología, localización, accesibilidad, ética y evaluación.
- 29 rutas numeradas (01–29, de 150 a 170 líneas cada una: objetivo, perfiles, etapas con clases, proyectos con criterio de aceptación, errores y cierre) más la ruta de adaptación transmedia; 3 atlas con fichas-resumen de autores, obras y movimientos.
- **50 bloques navegables** ([`partes/`](partes/README.md)): cada parte tiene guía propia con de qué trata, lugar en la ruta, mapa de clases en SVG, qué se estudia en cada clase, conceptos, ejemplos guiados, errores frecuentes, glosario, criterio de cierre, propuestas de clases nuevas y fuentes (estado «sugerida» u «oficial»). Contenido en `data/partes/NN.json`, validado por `scripts/partes_schema.py` (mínimo de 5.000 caracteres de narrativa por bloque).

### Documentación y gobierno
- 39 guías temáticas en `docs/` (de 100 a 140 líneas) y banco inicial de 51 preguntas con `scripts/quiz.py`.
- README, syllabus, rúbrica, examen por familia de roles, glosario, FAQ, estado, roadmap, guía de credenciales y fuentes.
- 12 plantillas de evidencia y trabajo editorial ([`templates/`](templates/README.md)) y definición de laboratorios.
- `AGENTS.md`, ética e integridad, `SECURITY`, `SUPPORT`, `CONTRIBUTING`, `CODE_OF_CONDUCT`, `CITATION.cff`.
- Licencias separadas (MIT para scripts; CC BY-NC-SA 4.0 para contenido), `DATA_LICENSES`, `ASSET_LICENSES`, `LICENSING_AUDIT`, `NOTICE`, `THIRD_PARTY_NOTICES`, `TRADEMARKS`.

### Herramientas
- `scripts/build_curriculum.py` genera clases, partes, datos, syllabus e índice de roles; `scripts/audit.py` valida estructura, roles, enlaces y UTF-8.
- CI de auditoría y verificación de archivos generados, `markdownlint`, escaneo de secretos (`gitleaks`) y Dependabot.

### Limitaciones conocidas
- Las clases son fichas de estudio con plantilla común; falta su contenido específico y la revisión por especialistas.
- Laboratorios y banco de autoevaluación definidos, no implementados.
- Atlas en formato de fichas-resumen.

> Las etiquetas internas anteriores (v4/v5/v6 de la planificación) fueron versiones de trabajo previas a la publicación; no se publicaron.

[0.1.0]: https://github.com/vladimiracunadev-create/writing-publishing-and-editorial-program/releases
