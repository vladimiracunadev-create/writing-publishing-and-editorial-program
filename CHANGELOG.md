# Historial de cambios

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/) y [Versionado Semántico](https://semver.org/lang/es/).

## [6.0.0] — 2026-12-20
### Cambiado (⚠️ renumeración)
- El currículo deja de ser un número cerrado: pasa de **25 partes × 20 clases = 500** a **47 partes de tamaño variable (12–39 clases) = 1.023 clases**, con tamaño según el alcance de cada tema.
- Cada clase tiene ahora un **título temático propio** (antes 20 etiquetas genéricas repetidas en cada parte).
- Los IDs pasan a 4 dígitos (`0001`–`1023`). Los IDs 001–500 anteriores **no se conservan**; los `PROMPT-MAESTRO-V4/V5` son históricos.
- `data/manifest.json` alineado a V5/V6: 29 rutas, 3 atlas, versión y distribución de tamaños.
- Cada ruta enumera las partes y rangos de clases que recorre.

### Añadido
- Partes nuevas, antes sin clases propias pese a tener ruta: periodismo, artículos/ensayo, humor, poesía y antipoesía, Biblia como objeto histórico-literario, historia del lenguaje, oratoria y entrevista, tipografía y producción física, EPUB y accesibilidad, metadatos e identificadores, publicación científica, revistas seriadas, bibliotecología, localización, cadena de suministro, marketing, edición educativa/técnica, ética y sostenibilidad, evaluación y simuladores.
- `scripts/curriculum_source.py` (fuente de verdad) y `scripts/build_curriculum.py` (generador).
- `classes/README.md`: índice completo de clases.

## [5.0.0] — 2026-12-20
### Añadido
- Publicación pública del repositorio con documentación profesional: README con portada y diagramas, índice de documentación, estado, roadmap, guía de contribución, código de conducta, seguridad, soporte, cita (`CITATION.cff`) y licencias.
- Plantillas de issues y de pull request; CI de auditoría estructural.
- `scripts/audit.py`: verifica 500 clases, 25 partes, CSV/JSON alineados y enlaces relativos.

### Contenido del programa (V5)
- 500 clases · 29 rutas · 3 atlas. Se añaden periodismo, artículos/no ficción, marketing del libro, humor/comedia, poesía/antipoesía, Biblia como objeto histórico-literario, historia del lenguaje/escritura y oratoria/entrevista, sin perder IA ni V4.

## [4.0.0]
- Rutas 14–22: publicación científica, bibliotecología, metadatos, digital publishing, producción física, seriadas, editorial científica, accesibilidad e internacionalización.

[5.0.0]: https://github.com/vladimiracunadev-create/writing-publishing-and-editorial-program/releases
