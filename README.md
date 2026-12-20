<div align="center">

# 📚 Programa Integral del Libro y la Edición

![Portada del programa](assets/portada.svg)

## **1097 clases · 50 partes · 57 roles · 29 rutas · 3 atlas**

**Programa de aprendizaje en español para leer, escribir, editar, publicar y profesionalizarse en el ecosistema del libro: de escritor/a, corrector/a y editor/a a gerente editorial, guionista, actor/actriz, director/a y productor/a de adaptaciones.**

[![CI](https://github.com/vladimiracunadev-create/writing-publishing-and-editorial-program/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/vladimiracunadev-create/writing-publishing-and-editorial-program/actions/workflows/ci.yml)
[![Seguridad](https://github.com/vladimiracunadev-create/writing-publishing-and-editorial-program/actions/workflows/security.yml/badge.svg?branch=main)](https://github.com/vladimiracunadev-create/writing-publishing-and-editorial-program/actions/workflows/security.yml)

[![Versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=for-the-badge)](CHANGELOG.md)
[![Clases](https://img.shields.io/badge/clases-1097-1f6feb?style=for-the-badge)](classes/README.md)
[![Partes](https://img.shields.io/badge/partes-50-7c5cff?style=for-the-badge)](partes/README.md)
[![Roles](https://img.shields.io/badge/roles-57-2e8b57?style=for-the-badge)](roles/README.md)
[![Rutas](https://img.shields.io/badge/rutas-29-e67e22?style=for-the-badge)](paths/README.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=for-the-badge)](README.md)
[![Contenido](https://img.shields.io/badge/contenido-CC%20BY--NC--SA%204.0-7c5cff?style=for-the-badge)](LICENSE-CONTENT.md)
[![Código](https://img.shields.io/badge/código-MIT-3fb950?style=for-the-badge)](LICENSE)

[![Markdown](https://img.shields.io/badge/Markdown-contenido-000000?style=flat-square&logo=markdown&logoColor=white)](classes/README.md)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)](scripts/audit.py)
[![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-CI-2088FF?style=flat-square&logo=githubactions&logoColor=white)](.github/workflows/ci.yml)
[![EPUB](https://img.shields.io/badge/EPUB3-accesible-2e8b57?style=flat-square)](partes/README.md)

[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) ·
[📋 Clases](classes/README.md) ·
[🗂️ Partes](partes/README.md) ·
[👥 Roles](roles/README.md) ·
[🧭 Rutas](paths/README.md) ·
[🗺️ Atlas](atlas/AUTORES.md) ·
[📅 Syllabus](docs/syllabus.md) ·
[📊 Rúbrica](docs/rubrica-evaluacion.md) ·
[🧰 Plantillas](templates/README.md) ·
[📖 Glosario](docs/GLOSARIO.md) ·
[📎 Fuentes](sources/README.md) ·
[📊 Estado](docs/ESTADO.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md) ·
[🗺️ Roadmap](ROADMAP.md) ·
[🤝 Contribuir](CONTRIBUTING.md)

</div>

---

> [!IMPORTANT]
> **Versión 0.1.0 (inicial).** El temario, los roles, las rutas y la documentación están completos y auditados; **cada clase es hoy una ficha de estudio** (propósito, taller, laboratorio de errores, ejercicios, evidencia y evaluación) con título, posición y roles propios. El **contenido específico** de cada clase y la **revisión por especialistas** aún no están hechos. Consulta el [estado honesto](docs/ESTADO.md) y el [roadmap](ROADMAP.md).

> [!NOTE]
> **Aviso:** es material educativo. No es asesoría legal ni garantiza empleo o ingresos. Las plantillas de derechos y contratos son didácticas. Lee [ética e integridad](ETICA_E_INTEGRIDAD.md).

## 🎯 Qué es esto

Un currículo **secuencial, abierto y trazable** que lleva de los fundamentos de lectura, escucha y escritura hasta la carrera editorial, la crítica, la innovación y un proyecto final (*capstone*). Cada parte tiene el tamaño que exige su tema —de 12 a 39 clases—: **no hay una cuota cerrada** y el programa crece añadiendo clases en una única [fuente de verdad](scripts/curriculum_source.py).

- 📖 **Oficio:** lengua, narrativa, géneros, poesía, humor, periodismo, ensayo, corrección y edición.
- 🏭 **Industria:** editorial tradicional, autopublicación, producción física y digital, cadena de suministro, ventas y marketing.
- 🧾 **Negocio y derechos:** autor profesional, propiedad intelectual, la editorial como empresa, dirección y gerencia, datos y economía.
- 🎬 **Escena, pantalla y audio:** guion, dramaturgia, actuación, dirección, producción y transmedia.
- 🤖 **Tecnología:** software editorial, metadatos, EPUB accesible, JATS, IA aplicada con registro auditable.
- 🌍 **Cultura:** historia del libro y del lenguaje, literatura mundial, textos sagrados como objeto histórico, atlas de autores.

## 🧩 Cómo está organizado

| Nivel | Qué es | Cantidad |
|---|---|--:|
| 📦 **Programa** | Todo el recorrido | 1 |
| 🗂️ **Parte** | Bloque temático de tamaño variable (12–39 clases) con su [mapa de aprendizaje](partes/README.md) | 50 |
| 📄 **Clase** | Documento de estudio con evidencia obligatoria | 1097 |
| 👥 **Rol** | Perfil profesional con ficha, ruta de formación y progresión | 57 |
| 🧭 **Ruta** | Itinerario ordenado de partes para una especialización | 29 |
| 🗺️ **Atlas** | Autores, obras, tradiciones/textos/movimientos | 3 |

```mermaid
flowchart LR
    A["📚 1097 clases<br/>50 partes"] --> B["🧭 29 rutas"]
    A --> R["👥 57 roles<br/>8 familias"]
    A --> C["🗺️ 3 atlas"]
    B --> D["🎓 Capstone<br/>manuscrito → publicación"]
    R --> D
    C --> D
    E["📎 Fuentes<br/>versionables"] --> A
    T["🧰 Plantillas<br/>y evidencia"] --> D
```

## 📋 Las 50 partes (tamaño variable)

Cada parte tiene tantas clases como exige su tema. Índice completo: [classes/README.md](classes/README.md) · mapas: [partes/](partes/README.md).

<!-- partes:inicio -->
| # | Parte | Clases | Total |
|--:|---|---|--:|
| 01 | Fundamentos de lectura y escucha | [0001–0014](classes/0001/README.md) | 14 |
| 02 | Fundamentos de escritura | [0015–0030](classes/0015/README.md) | 16 |
| 03 | Lengua: gramática, ortografía y puntuación | [0031–0060](classes/0031/README.md) | 30 |
| 04 | Semántica, pragmática y registro | [0061–0076](classes/0061/README.md) | 16 |
| 05 | Lectura crítica y comprensión | [0077–0098](classes/0077/README.md) | 22 |
| 06 | Oficio de escribir | [0099–0124](classes/0099/README.md) | 26 |
| 07 | Narrativa, storytelling y personajes | [0125–0158](classes/0125/README.md) | 34 |
| 08 | Géneros y tipos de libros | [0159–0197](classes/0159/README.md) | 39 |
| 09 | Poesía y antipoesía | [0198–0217](classes/0198/README.md) | 20 |
| 10 | Humor y comedia | [0218–0231](classes/0218/README.md) | 14 |
| 11 | Periodismo | [0232–0253](classes/0232/README.md) | 22 |
| 12 | Artículos, ensayo y no ficción | [0254–0269](classes/0254/README.md) | 16 |
| 13 | Autores, obras y escuelas | [0270–0302](classes/0270/README.md) | 33 |
| 14 | Literatura mundial y tradiciones | [0303–0334](classes/0303/README.md) | 32 |
| 15 | La Biblia y los textos sagrados como objeto histórico-literario | [0335–0346](classes/0335/README.md) | 12 |
| 16 | Historia del lenguaje y de la escritura | [0347–0362](classes/0347/README.md) | 16 |
| 17 | Escritura avanzada y voz propia | [0363–0380](classes/0363/README.md) | 18 |
| 18 | Oratoria y entrevista | [0381–0398](classes/0381/README.md) | 18 |
| 19 | Corrección y edición profesional | [0399–0434](classes/0399/README.md) | 36 |
| 20 | Construcción integral de un libro | [0435–0457](classes/0435/README.md) | 23 |
| 21 | Editorial tradicional y cargos | [0458–0485](classes/0458/README.md) | 28 |
| 22 | Autor profesional y negocio | [0486–0505](classes/0486/README.md) | 20 |
| 23 | Autopublicación y plataformas online | [0506–0530](classes/0506/README.md) | 25 |
| 24 | Software y producción editorial | [0531–0559](classes/0531/README.md) | 29 |
| 25 | Tipografía, diseño y producción física | [0560–0583](classes/0560/README.md) | 24 |
| 26 | Digital publishing, EPUB y accesibilidad | [0584–0605](classes/0584/README.md) | 22 |
| 27 | Metadatos, identificadores y descubribilidad | [0606–0627](classes/0606/README.md) | 22 |
| 28 | Publicación científica y editorial académica | [0628–0657](classes/0628/README.md) | 30 |
| 29 | Revistas y publicaciones seriadas | [0658–0671](classes/0658/README.md) | 14 |
| 30 | Bibliotecología, catalogación y preservación | [0672–0695](classes/0672/README.md) | 24 |
| 31 | Localización, traducción e internacionalización | [0696–0715](classes/0696/README.md) | 20 |
| 32 | IA aplicada al ecosistema editorial | [0716–0741](classes/0716/README.md) | 26 |
| 33 | Investigación y documentación | [0742–0759](classes/0742/README.md) | 18 |
| 34 | Psicología del lector | [0760–0777](classes/0760/README.md) | 18 |
| 35 | Audiolibro y oralidad | [0778–0795](classes/0778/README.md) | 18 |
| 36 | Propiedad intelectual y derechos | [0796–0817](classes/0796/README.md) | 22 |
| 37 | La editorial como empresa | [0818–0841](classes/0818/README.md) | 24 |
| 38 | Dirección y gerencia editorial | [0842–0863](classes/0842/README.md) | 22 |
| 39 | Cadena de suministro, distribución y ventas | [0864–0879](classes/0864/README.md) | 16 |
| 40 | Marketing del libro y comunidad | [0880–0905](classes/0880/README.md) | 26 |
| 41 | Historia del libro y de la edición | [0906–0927](classes/0906/README.md) | 22 |
| 42 | Datos, analítica y economía editorial | [0928–0945](classes/0928/README.md) | 18 |
| 43 | Crítica y teoría literaria | [0946–0963](classes/0946/README.md) | 18 |
| 44 | Adaptación, transmedia y narrativa multiformato | [0964–0983](classes/0964/README.md) | 20 |
| 45 | Guion, dramaturgia y escritura audiovisual | [0984–1007](classes/0984/README.md) | 24 |
| 46 | Escena, pantalla y producción de obras | [1008–1035](classes/1008/README.md) | 28 |
| 47 | Edición educativa, técnica y especializada | [1036–1052](classes/1036/README.md) | 17 |
| 48 | Ética, sostenibilidad y responsabilidad editorial | [1053–1066](classes/1053/README.md) | 14 |
| 49 | Evaluación, portafolio y simuladores | [1067–1078](classes/1067/README.md) | 12 |
| 50 | Carrera, innovación y proyecto final | [1079–1097](classes/1079/README.md) | 19 |
<!-- partes:fin -->

## 👥 Roles profesionales

57 roles en 8 familias, cada uno con ficha detallada: qué es y qué no es, un día en el cargo, qué decide, entregables, competencias, diferencias con roles vecinos, ruta de formación en este programa, progresión y errores frecuentes. → **[Catálogo de roles](roles/README.md)**

| Familia | Roles (ejemplos) |
|---|---|
| ✍️ Creación y autoría | [Escritor/a de ficción](roles/escritor-ficcion.md) · [Poeta](roles/poeta.md) · [Guionista](roles/guionista-cine-tv.md) · [Dramaturgo/a](roles/dramaturgo.md) · [Autor/a independiente](roles/autor-independiente.md) |
| 📝 Edición y texto | [Editor/a de adquisiciones](roles/editor-adquisiciones.md) · [Editor/a de desarrollo](roles/editor-desarrollo.md) · [Corrector/a](roles/corrector-ortotipografico.md) · [Traductor/a](roles/traductor-literario.md) |
| 🏢 Dirección y gestión | [Gerente editorial](roles/gerente-editorial.md) · [Gerente de producción](roles/gerente-produccion-editorial.md) · [Derechos y licencias](roles/gerente-derechos-licencias.md) · [Agente literario](roles/agente-literario.md) · [Publisher](roles/publisher-microeditor.md) |
| 🎨 Diseño y producción | [Diseño editorial](roles/disenador-editorial-maquetador.md) · [Ilustrador/a](roles/ilustrador.md) · [Ingeniero/a EPUB](roles/ingeniero-publicacion-digital.md) · [Accesibilidad](roles/especialista-accesibilidad.md) |
| 🗃️ Datos y conocimiento | [Metadatos/ONIX](roles/especialista-metadatos-onix.md) · [Bibliotecario/a](roles/bibliotecario-catalogador.md) · [Analista de datos](roles/analista-datos-editoriales.md) · [IA editorial](roles/especialista-ia-editorial.md) |
| 🎭 Audio, escena y pantalla | [Actor/actriz](roles/actor-actriz.md) · [Director/a](roles/director-teatro-cine.md) · [Productor/a](roles/productor-audiovisual-escenico.md) · [Showrunner](roles/showrunner.md) · [Narrador/a](roles/narrador-audiolibros.md) |
| 📣 Comunidad y difusión | [Librero/a](roles/librero.md) · [Prensa y RR. PP.](roles/jefe-prensa-relaciones-publicas.md) · [Crítico/a](roles/critico-literario.md) · [Tallerista](roles/docente-tallerista-escritura.md) |
| ⚖️ Legal | [Asesor/a de propiedad intelectual](roles/asesor-propiedad-intelectual.md) |

## 🧭 Rutas por especialización

Cada ruta ordena las partes que debes recorrer. [Ver todas →](paths/README.md)

| Versión | Rutas | Foco |
|---|---|---|
| **Núcleo** | 01–13 | Lector crítico · Escritor/a de ficción · No ficción · Corrección · Edición · Autor independiente · Gerencia editorial · Diseño y maquetación · Producción · IA editorial · Audiolibro y podcast · Derechos · Traducción |
| **V4** | 14–22 | Publicación científica · Bibliotecología · Metadatos · Digital Publishing · Producción física · Seriadas · Editorial científica · Accesibilidad · Internacionalización |
| **V5** | 23–29 | Periodismo · Artículos/no ficción · Marketing del libro · Humor/comedia · Poesía/antipoesía · Historia del lenguaje/escritura · Oratoria/entrevista |
| **Destacada** | — | **Libro → cine → serie → teatro → cómic → audio → videojuego → transmedia**, con camino inverso de novelización: [ruta](paths/ADAPTACION-AUDIOVISUAL-ESCENICA-TRANSMEDIA.md) |

## 🔬 Qué contiene cada clase

1. 🎯 **Propósito** y **resultados de aprendizaje verificables**.
2. ❓ **Pregunta guía** y **marco conceptual** en cuatro capas (lenguaje, oficio, criterio, industria).
3. 🔁 **Secuencia de estudio:** observar → leer → comprender → desmontar → practicar → producir → feedback → corregir → justificar → transferir.
4. 🛠️ **Taller guiado** y **laboratorio de errores** (síntoma → causa → impacto → corrección → prevención → evidencia).
5. ✍️ **Ejercicios** en cinco niveles, de reconocer a transferir.
6. 📎 **Evidencia obligatoria:** una clase no se completa por leerla.
7. ✅ **Evaluación** ponderada (aprobación 70/100 sin error crítico) y **registro de uso de IA**.
8. 👥 **Roles** que más usan la parte y navegación anterior/siguiente.

## 📖 De dónde sale el material

El programa se apoya en **fuentes primarias y normas vigentes**: RAE/ASALE y manuales de estilo, ISO (ISBN, ISSN, DOI), ONIX/Thema/BISAC, MARC/BIBFRAME/RDA, EPUB 3 y WCAG (W3C), JATS (NISO), Convenio de Berna, Creative Commons y COPE, entre otras. Las políticas comerciales (Amazon KDP, IngramSpark…) se registran con **fecha de consulta** y no se tratan como estándares. Detalle: [sources/README.md](sources/README.md) · [FUENTES.md](sources/FUENTES.md).

## 👩‍🏫 Para instructores

- 📅 [Syllabus y cronograma](docs/syllabus.md) — horas por parte y plan orientativo.
- 📊 [Rúbrica de evaluación](docs/rubrica-evaluacion.md) — cómo puntuar evidencias y proyectos.
- 🎓 [Examen final por familia de roles](docs/examen-final-por-rol.md).
- 🧰 [Plantillas](templates/README.md) — evidencia, informes, hoja de estilo, metadatos, derechos, lanzamiento.
- 🎖️ [Credenciales y formación](docs/CREDENCIALES.md).

## 🚀 Cómo usar el programa

1. **Elige un punto de partida:** [Empieza aquí](docs/EMPIEZA-AQUI.md), una [ruta](paths/README.md) o un [rol](roles/README.md).
2. **Sigue el orden de la parte:** su [mapa](partes/README.md) explica el recorrido clase por clase.
3. **Produce evidencia** en cada clase con las [plantillas](templates/README.md).
4. **Autoevalúate** con la [rúbrica](docs/rubrica-evaluacion.md) y arma tu portafolio.
5. **Declara el uso de IA** cuando lo haya ([plantilla](templates/declaracion-uso-ia.md)).

## 🗂️ Estructura del repositorio

```text
.
├── classes/      1097 clases (0001–…), una carpeta por clase, e índice
├── partes/       mapa de aprendizaje de cada parte
├── roles/        57 fichas de rol + catálogo y matriz de confusiones
├── paths/        29 rutas por especialización
├── atlas/        autores · obras · tradiciones, textos y movimientos
├── docs/         programa maestro, syllabus, rúbrica, glosario, FAQ, estado…
├── templates/    plantillas de evidencia y trabajo editorial
├── labs/         laboratorios y simuladores (definidos)
├── sources/      fuentes y normas de referencia
├── data/         currículo (JSON/CSV), roles y manifiesto
├── scripts/      fuente del currículo, generador y auditoría (Python estándar)
├── assets/       portada y recursos gráficos
└── .github/      CI, seguridad, plantillas de issues y PR
```

## ✅ Calidad y CI

Cada `push` y cada PR pasan por integración continua:

| ⚙️ Workflow | Qué cubre |
|---|---|
| 🧪 [ci.yml](.github/workflows/ci.yml) | auditoría del currículo, roles y enlaces; verificación de que los archivos generados están al día; `markdownlint` |
| 🔒 [security.yml](.github/workflows/security.yml) | escaneo de secretos (`gitleaks`), semanal y en cada cambio |
| 🤖 [dependabot](.github/dependabot.yml) | actualización de acciones |

Local:

```bash
python3 scripts/audit.py             # valida currículo, roles, enlaces, UTF-8
python3 scripts/build_curriculum.py  # regenera clases, partes, datos y documentos derivados
```

## 🎯 Qué es y qué no es este programa

<table>
<tr>
<td valign="top" width="50%">

### ✅ Lo que sí es

- 📚 un currículo **abierto y ordenado** de 1097 clases con tamaño variable por parte;
- 👥 un **catálogo de 57 roles** con ruta de formación y progresión;
- 🧰 un conjunto de **plantillas** para producir evidencia real;
- 🧭 rutas por especialización y **atlas** de autores, obras y movimientos;
- 🔎 un proyecto **transparente** sobre su estado: dice qué está hecho y qué no.

</td>
<td valign="top" width="50%">

### ❌ Lo que no es

- 🚫 un título, una certificación ni un sustituto de formación oficial;
- 🚫 asesoría legal, fiscal ni de inversión;
- 🚫 una promesa de empleo o de ingresos;
- 🚫 una colección de textos copiados: se estudian **mecanismos**, no voces;
- 🚫 (todavía) un curso con cada clase desarrollada: es la versión **0.1.0**.

</td>
</tr>
</table>

## 💡 Idea fuerza

> No se aprende a editar, escribir o producir solo leyendo: se aprende **dejando evidencia, justificando decisiones y recibiendo corrección**. Este programa ordena ese camino y es honesto sobre lo que ya existe.

## 🤝 Comunidad

[Contribuir](CONTRIBUTING.md) · [Código de conducta](CODE_OF_CONDUCT.md) · [Seguridad](SECURITY.md) · [Ética e integridad](ETICA_E_INTEGRIDAD.md) · [Soporte](SUPPORT.md) · [Cómo citar](CITATION.cff) · [Historial](CHANGELOG.md) · [AGENTS](AGENTS.md)

## 📄 Licencias y propiedad intelectual

- **Contenido educativo** (clases, partes, roles, rutas, atlas, plantillas, documentación): [CC BY-NC-SA 4.0](LICENSE-CONTENT.md).
- **Código y scripts**: [MIT](LICENSE).
- **Datos y activos**: [DATA_LICENSES.md](DATA_LICENSES.md) · [ASSET_LICENSES.md](ASSET_LICENSES.md).
- **Terceros y marcas**: [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) · [TRADEMARKS.md](TRADEMARKS.md) · [auditoría](LICENSING_AUDIT.md).

Copyright © 2026 **Vladimir Acuña** (`vladimiracunadev-create`).

---

<div align="center">

**Hecho para quien quiere aprender el oficio del libro en serio, de principio a fin.**

[⬆️ Empezar por el índice de clases](classes/README.md)

[![GitHub stars](https://img.shields.io/github/stars/vladimiracunadev-create/writing-publishing-and-editorial-program?style=social)](https://github.com/vladimiracunadev-create/writing-publishing-and-editorial-program/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/vladimiracunadev-create/writing-publishing-and-editorial-program?style=social)](https://github.com/vladimiracunadev-create/writing-publishing-and-editorial-program/network/members)

Hecho con 🧠 y ☕ por [Vladimir Acuña](https://github.com/vladimiracunadev-create)

</div>
