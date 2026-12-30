# Estándar permanente de desarrollo pedagógico

Estas reglas se aplican a toda creación, revisión o ampliación de partes, clases, rutas y roles. Valen para personas y para asistentes de IA que colaboren en el repositorio.

## Principio central
El repositorio es un **programa profesional de aprendizaje**, no un índice temático ni una colección de resúmenes. Cada clase debe permitir comprender, razonar, practicar y verificar el tema sin afirmaciones vacías ni conocimiento implícito.

## Fuente de verdad
- El currículo vive en [`scripts/curriculum_source.py`](scripts/curriculum_source.py); los roles, en [`data/roles.json`](data/roles.json) y [`roles/`](roles/README.md).
- Todo lo derivado (`classes/`, `classes/README.md`, `partes/`, `data/*`, `docs/PROGRAMA-MAESTRO.md`, `docs/syllabus.md`) se regenera con `python3 scripts/build_curriculum.py`. **No edites a mano los archivos generados**: se sobrescriben.
- El contenido de cada clase vive en `data/clases/BB/CC.md`; `scripts/clases.py` lo valida y el generador solo publica las clases válidas (ver [CONTRIBUTING](CONTRIBUTING.md)).

## Numeración por bloque
Cada bloque numera sus clases desde 01 y la cantidad es la que el tema necesite. Se citan como **bloque.clase** (`07.34`); no existe numeración acumulada. Tras añadir o mover clases, ejecuta `python3 scripts/renumerar.py` antes de regenerar (ver [CONTRIBUTING](CONTRIBUTING.md#numeración)).

## Contenido clase a clase
- Explicar qué es, cómo funciona, por qué importa, cómo se relaciona con lo anterior, cómo se aplica y cuáles son sus límites.
- Desarrollar causas, decisiones y consecuencias; no limitarse a enumerar herramientas, siglas o recomendaciones.
- Incluir ejemplos razonados, casos reales o verosímiles y errores frecuentes con su corrección.
- Práctica reproducible, criterios de verificación y una **evidencia** concreta (artefacto) por clase.
- Definir términos en contexto y alimentar el [glosario](docs/GLOSARIO.md); sin definiciones circulares.
- Eliminar contradicciones, absolutos y frases publicitarias.

## Profundidad
Toda clase tiene un mínimo de 5000 palabras (sin contar código ni fuentes) y puede ser más larga según la complejidad, los prerrequisitos y los riesgos. Cumplir el mínimo no basta: se evalúa por comprensión lograda y capacidad de aplicar, sin relleno ni repeticiones.

## Fuentes y veracidad
- No inventar datos, normas, versiones, cifras ni consenso profesional.
- Priorizar fuentes primarias: normas, especificaciones, leyes, documentación oficial de plataformas, obras localizables.
- Las políticas comerciales (Amazon KDP, IngramSpark, etc.) llevan **fecha de consulta**; cambian.
- Distinguir hecho documentado, inferencia pedagógica, ejemplo hipotético y práctica que depende del contexto.
- Una fuente comercial documenta cómo funciona un producto; no prueba su superioridad.

## Premios y convocatorias
- La fuente es `data/premios/*.json`; el atlas, el JSON y el CSV se generan (ver [CONTRIBUTING](CONTRIBUTING.md)).
- Cada entrada declara su nivel de verificación y la fecha de consulta. Lo no visto queda vacío: no se inventan fechas, importes ni requisitos.
- Una edición nueva se **añade**; no se sobrescribe la anterior. Nunca se presenta una convocatoria pasada como vigente.
- No se enseñan métodos para ocultar el uso de IA ni para incumplir bases, y ninguna herramienta postula en nombre de nadie.

## Derechos, ética e IA
- Se estudian **mecanismos**, no se copian voces ni se reproducen obras con derechos. Citas breves y justificadas.
- La IA no es fuente primaria. Todo uso se registra con la [declaración de uso de IA](templates/declaracion-uso-ia.md).
- Ver [ETICA_E_INTEGRIDAD.md](ETICA_E_INTEGRIDAD.md).

## Roles
Las fichas de [`roles/`](roles/README.md) describen puestos reales del ecosistema del libro, la escena y la pantalla. No prometen empleo ni ingresos; no incluyen cifras salariales sin fuente.

## Publicación
- Validar antes de publicar: `python3 scripts/audit.py` y `python3 scripts/build_curriculum.py` sin diferencias inesperadas en `git diff`.
- Un cambio temático por commit; mensajes en formato convencional (`feat:`, `fix:`, `docs:`).
- No mezclar cambios ajenos ni archivos locales.
