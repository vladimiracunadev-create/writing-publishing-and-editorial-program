<div align="center">

# 📚 Programa Integral del Libro y la Edición

![Portada del programa](assets/portada.svg)

## **1123 clases · 51 partes · 57 roles · 30 rutas · 4 atlas**

**Programa de aprendizaje en español para leer, escribir, editar, publicar y profesionalizarse en el ecosistema del libro: de escritor/a, corrector/a y editor/a a gerente editorial, guionista, actor/actriz, director/a y productor/a de adaptaciones.**

[![CI](https://github.com/vladimiracunadev-create/writing-publishing-and-editorial-program/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/vladimiracunadev-create/writing-publishing-and-editorial-program/actions/workflows/ci.yml)
[![Seguridad](https://github.com/vladimiracunadev-create/writing-publishing-and-editorial-program/actions/workflows/security.yml/badge.svg?branch=main)](https://github.com/vladimiracunadev-create/writing-publishing-and-editorial-program/actions/workflows/security.yml)

[![Versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=for-the-badge)](CHANGELOG.md)
[![Clases](https://img.shields.io/badge/clases-1123-1f6feb?style=for-the-badge)](classes/README.md)
[![Partes](https://img.shields.io/badge/partes-51-7c5cff?style=for-the-badge)](partes/README.md)
[![Roles](https://img.shields.io/badge/roles-57-2e8b57?style=for-the-badge)](roles/README.md)
[![Rutas](https://img.shields.io/badge/rutas-30-e67e22?style=for-the-badge)](paths/README.md)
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
> **Versión 0.1.0 (inicial).** El temario, los roles, las rutas y la documentación están completos y auditados, y **las 1123 clases están desarrolladas** (mínimo 5.000 palabras cada una, con figuras SVG). Faltan la **verificación de las fuentes** y la **revisión por especialistas**: muchas referencias figuran como sugeridas y no consultadas. Consulta el [estado honesto](docs/ESTADO.md) y el [roadmap](ROADMAP.md).

> [!NOTE]
> **Aviso:** es material educativo. No es asesoría legal ni garantiza empleo o ingresos. Las plantillas de derechos y contratos son didácticas. Lee [ética e integridad](ETICA_E_INTEGRIDAD.md).

## 🎯 Qué es esto

Un currículo **secuencial, abierto y trazable** que lleva de los fundamentos de lectura, escucha y escritura hasta la carrera editorial, la crítica, la innovación y un proyecto final (*capstone*). Cada parte tiene el tamaño que exige su tema —de 12 a 39 clases—: **no hay una cuota cerrada** y el programa crece añadiendo clases en una única [fuente de verdad](scripts/curriculum_source.py).

- 🏆 **Oportunidades:** premios, concursos, becas y fondos: cómo investigarlos, leer sus bases y decidir antes de publicar ([atlas](atlas/PREMIOS-LITERARIOS-Y-CERTAMENES.md)).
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
| 🗂️ **Parte** | Bloque temático de tamaño variable (12–39 clases) con su [mapa de aprendizaje](partes/README.md) | 51 |
| 📄 **Clase** | Documento de estudio con evidencia obligatoria | 1123 |
| 👥 **Rol** | Perfil profesional con ficha, ruta de formación y progresión | 57 |
| 🧭 **Ruta** | Itinerario ordenado de partes para una especialización | 30 |
| 🗺️ **Atlas** | Autores, obras, tradiciones/textos/movimientos y premios literarios | 4 |

```mermaid
flowchart LR
    A["📚 1123 clases<br/>51 partes"] --> B["🧭 30 rutas"]
    A --> R["👥 57 roles<br/>8 familias"]
    A --> C["🗺️ 4 atlas"]
    B --> D["🎓 Capstone<br/>manuscrito → publicación"]
    R --> D
    C --> D
    E["📎 Fuentes<br/>versionables"] --> A
    T["🧰 Plantillas<br/>y evidencia"] --> D
```

## 📚 Los 51 bloques

Cada **bloque** (parte) es una guía navegable: de qué trata, por qué está en ese lugar, mapa de clases en SVG, qué se estudia en cada clase, conceptos, ejemplos, errores frecuentes, glosario, criterio de cierre y fuentes. Tienen el tamaño que exige su tema (12 a 39 clases). **📘** = guía completa · **📝** = resumen · **✅ clases** = todas las clases del bloque desarrolladas (mínimo 5.000 palabras cada una, con figuras; revisión experta pendiente). [Índice de bloques](partes/README.md) · [Todas las clases](classes/README.md).

<!-- partes:inicio -->
| Bloque | Tema | Qué se aprende | Clases | Guía |
|--:|---|---|--:|---|
| **01** | [Fundamentos de lectura y escucha](partes/01-fundamentos-de-lectura-y-escucha.md) | Aprender a leer y escuchar con atención, método y registro, y a conocerte como lector antes de escribir o editar. | [14](classes/01/01/README.md) | 📘 ✅ clases |
| **02** | [Fundamentos de escritura](partes/02-fundamentos-de-escritura.md) | Aprendes a escribir con método: hábito, borradores, claridad, destinatario, reescritura, feedback y ética de la autoría, hasta producir un texto breve en tres versiones. | [16](classes/02/01/README.md) | 📘 ✅ clases |
| **03** | [Lengua: gramática, ortografía y puntuación](partes/03-lengua-gramatica-ortografia-y-puntuacion.md) | Dominar las normas del español escrito (ortografía, puntuación, gramática y estilo) y saber consultarlas y aplicarlas con criterio editorial. | [30](classes/03/01/README.md) | 📘 ✅ clases |
| **04** | [Semántica, pragmática y registro](partes/04-semantica-pragmatica-y-registro.md) | Aprenderás cómo las palabras significan, cómo el contexto cambia su sentido y cómo elegir el registro adecuado para cada texto. | [16](classes/04/01/README.md) | 📘 ✅ clases |
| **05** | [Lectura crítica y comprensión](partes/05-lectura-critica-y-comprension.md) | Pasas de entender un texto a evaluarlo: argumentos, sesgos, falacias, fuentes, datos, paratextos, y la lectura profesional de manuscritos, contratos e informes. | [22](classes/05/01/README.md) | 📘 ✅ clases |
| **06** | [Oficio de escribir](partes/06-oficio-de-escribir.md) | Aprenderás el oficio de escribir textos largos: partir de una idea, planificar, escribir escenas, pulir la frase y revisar con método. | [26](classes/06/01/README.md) | 📘 ✅ clases |
| **07** | [Narrativa, storytelling y personajes](partes/07-narrativa-storytelling-y-personajes.md) | Aprenderás a construir historias completas: estructura, trama, personajes, mundos, tema, narradores y formas narrativas, hasta una sinopsis y escaleta de novela. | [34](classes/07/01/README.md) | 📘 ✅ clases |
| **08** | [Géneros y tipos de libros](partes/08-generos-y-tipos-de-libros.md) | Recorres los géneros y tipos de libro, de la novela al manual, y aprendes qué promete cada uno al lector, cómo se hace y cómo se publica. | [39](classes/08/01/README.md) | 📘 ✅ clases |
| **09** | [Poesía y antipoesía](partes/09-poesia-y-antipoesia.md) | Aprenderás a leer, escribir, ordenar y difundir poesía: de la métrica y la imagen a la antipoesía, el poemario y su circulación editorial. | [20](classes/09/01/README.md) | 📘 ✅ clases |
| **10** | [Humor y comedia](partes/10-humor-y-comedia.md) | Aprendes cómo funciona el humor, cómo escribirlo, editarlo y traducirlo, y dónde están sus límites éticos, hasta producir una pieza cómica analizada. | [14](classes/10/01/README.md) | 📘 ✅ clases |
| **11** | [Periodismo](partes/11-periodismo.md) | Aprender los géneros, el método y la ética del periodismo, desde la noticia hasta el reportaje con dossier de fuentes. | [22](classes/11/01/README.md) | 📘 ✅ clases |
| **12** | [Artículos, ensayo y no ficción](partes/12-articulos-ensayo-y-no-ficcion.md) | Aprendes a escribir, citar y editar textos de no ficción: ensayo, artículo, reseña y propuesta de libro, con tesis clara y aparato crítico. | [16](classes/12/01/README.md) | 📘 ✅ clases |
| **13** | [Autores, obras y escuelas](partes/13-autores-obras-y-escuelas.md) | Aprenderás a estudiar autores, obras y movimientos como material de oficio: leer con método, situar en su contexto y producir fichas sin copiar voces. | [33](classes/13/01/README.md) | 📘 ✅ clases |
| **14** | [Literatura mundial y tradiciones](partes/14-literatura-mundial-y-tradiciones.md) | Recorrerás las grandes tradiciones literarias del mundo, de la oralidad antigua a la literatura digital, y aprenderás a compararlas con método. | [32](classes/14/01/README.md) | 📘 ✅ clases |
| **15** | [La Biblia y los textos sagrados como objeto histórico-literario](partes/15-la-biblia-y-los-textos-sagrados-como-objeto-historico-litera.md) | Estudiar la Biblia y otros textos sagrados como objetos históricos, literarios y editoriales: cómo se formaron, se copiaron, se tradujeron y se editan hoy. | [12](classes/15/01/README.md) | 📘 ✅ clases |
| **16** | [Historia del lenguaje y de la escritura](partes/16-historia-del-lenguaje-y-de-la-escritura.md) | Entenderás cómo surgieron las lenguas y la escritura, cómo llegó el español a ser lo que es y cómo cambiaron los soportes del texto. | [16](classes/16/01/README.md) | 📘 ✅ clases |
| **17** | [Escritura avanzada y voz propia](partes/17-escritura-avanzada-y-voz-propia.md) | Aprenderás a consolidar tu voz y tu estilo, sostener un libro largo, revisarlo a fondo y llevarlo a convocatorias, agentes y editoriales con criterio. | [18](classes/17/01/README.md) | 📘 ✅ clases |
| **18** | [Oratoria y entrevista](partes/18-oratoria-y-entrevista.md) | Aprendes a hablar en público y a entrevistar: preparar el discurso, usar la voz, escuchar, conducir una conversación y publicarla con ética. | [18](classes/18/01/README.md) | 📘 ✅ clases |
| **19** | [Corrección y edición profesional](partes/19-correccion-y-edicion-profesional.md) | Aprendes a distinguir los tipos de edición y corrección, a aplicarlos con método y a entregar informes y textos limpios que el autor pueda usar. | [36](classes/19/01/README.md) | 📘 ✅ clases |
| **20** | [Construcción integral de un libro](partes/20-construccion-integral-de-un-libro.md) | Aprendes a convertir un manuscrito en un libro completo: estructura, paratextos, diseño interior y cubierta, archivos de imprenta y digitales, metadatos y control final. | [23](classes/20/01/README.md) | 📘 ✅ clases |
| **21** | [Editorial tradicional y cargos](partes/21-editorial-tradicional-y-cargos.md) | Aprendes cómo funciona una editorial tradicional: sus tipos, cargos, procesos, contratos, dinero y calendario, y cómo se coordinan sus equipos para publicar. | [28](classes/21/01/README.md) | 📘 ✅ clases |
| **22** | [Autor profesional y negocio](partes/22-autor-profesional-y-negocio.md) | Aprendes a trabajar como autor profesional: marca, plataforma, propuestas, contratos, ingresos, impuestos, tiempo, comunidad y un plan de carrera sostenible. | [20](classes/22/01/README.md) | 📘 ✅ clases |
| **23** | [Premios literarios, certámenes internacionales y oportunidades profesionales del escritor](partes/23-premios-literarios-certamenes-internacionales-y-oportunidade.md) | Aprendes a encontrar, verificar y elegir premios, becas y convocatorias, a leer sus bases, preparar expedientes y sostener un plan anual sin prometer resultados. | [26](classes/23/01/README.md) | 📘 ✅ clases |
| **24** | [Autopublicación y plataformas online](partes/24-autopublicacion-y-plataformas-online.md) | Decidir, preparar y operar la publicación independiente de un libro en plataformas online, comparando formatos, canales, costos, riesgos y controles de calidad. | [25](classes/24/01/README.md) | 📘 ✅ clases |
| **25** | [Software y producción editorial](partes/25-software-y-produccion-editorial.md) | Aprendes a elegir y combinar herramientas de escritura, edición, maquetación, conversión y gestión para producir un libro con un flujo ordenado y verificable. | [29](classes/25/01/README.md) | 📘 ✅ clases |
| **26** | [Tipografía, diseño y producción física](partes/26-tipografia-diseno-y-produccion-fisica.md) | Entender la tipografía, el diseño y la producción física del libro para decidir, especificar y presupuestar un impreso con criterio. | [24](classes/26/01/README.md) | 📘 ✅ clases |
| **27** | [Digital publishing, EPUB y accesibilidad](partes/27-digital-publishing-epub-y-accesibilidad.md) | Aprendes a producir libros digitales bien construidos y accesibles: EPUB, PDF, Kindle, validación, pruebas con usuarios, metadatos y normativa de accesibilidad. | [22](classes/27/01/README.md) | 📘 ✅ clases |
| **28** | [Metadatos, identificadores y descubribilidad](partes/28-metadatos-identificadores-y-descubribilidad.md) | Aprendes a describir un libro con datos fiables (ISBN, ONIX, clasificaciones, MARC) para que librerías, bibliotecas y buscadores lo encuentren y lo traten bien. | [22](classes/28/01/README.md) | 📘 ✅ clases |
| **29** | [Publicación científica y editorial académica](partes/29-publicacion-cientifica-y-editorial-academica.md) | Comprender cómo se evalúa, edita, produce, indexa y conserva la publicación científica y académica, con integridad y acceso abierto. | [30](classes/29/01/README.md) | 📘 ✅ clases |
| **30** | [Revistas y publicaciones seriadas](partes/30-revistas-y-publicaciones-seriadas.md) | Aprendes a concebir, planificar, producir y sostener una revista, un boletín o un fanzine, desde la línea editorial hasta el archivo de números. | [14](classes/30/01/README.md) | 📘 ✅ clases |
| **31** | [Bibliotecología, catalogación y preservación](partes/31-bibliotecologia-catalogacion-y-preservacion.md) | Aprendes cómo las bibliotecas y los archivos organizan, describen, conservan y dan acceso a libros y documentos, y qué debe hacer una editorial para encajar en ese sistema. | [24](classes/31/01/README.md) | 📘 ✅ clases |
| **32** | [Localización, traducción e internacionalización](partes/32-localizacion-traduccion-e-internacionalizacion.md) | Aprendes a llevar un libro a otro idioma y mercado: traducir, revisar, negociar derechos, adaptar el formato y la tipografía, y decidir con criterio el papel de la IA. | [20](classes/32/01/README.md) | 📘 ✅ clases |
| **33** | [IA aplicada al ecosistema editorial](partes/33-ia-aplicada-al-ecosistema-editorial.md) | Aprendes dónde la IA ayuda en el trabajo editorial, dónde falla, cómo registrar y auditar su uso, y cómo proteger derechos, confidencialidad y calidad. | [26](classes/33/01/README.md) | 📘 ✅ clases |
| **34** | [Investigación y documentación](partes/34-investigacion-y-documentacion.md) | Aprendes a formular preguntas, buscar y evaluar fuentes, citar sin plagiar, verificar datos y dejar un rastro que lleve de cada nota al texto final. | [18](classes/34/01/README.md) | 📘 ✅ clases |
| **35** | [Psicología del lector](partes/35-psicologia-del-lector.md) | Comprender cómo leen, sienten, deciden y abandonan los lectores, y usar esa comprensión para editar, publicar y estudiar a un público con método y ética. | [18](classes/35/01/README.md) | 📘 ✅ clases |
| **36** | [Audiolibro y oralidad](partes/36-audiolibro-y-oralidad.md) | Aprendes a pasar un texto al oído: adaptarlo, narrarlo, grabarlo, entregarlo con estándares técnicos y publicarlo respetando derechos, accesibilidad y costos. | [18](classes/36/01/README.md) | 📘 ✅ clases |
| **37** | [Propiedad intelectual y derechos](partes/37-propiedad-intelectual-y-derechos.md) | Entender los derechos que recaen sobre una obra y manejarlos con método: titularidad, contratos, licencias, permisos, límites, infracciones y datos personales. | [22](classes/37/01/README.md) | 📘 ✅ clases |
| **38** | [La editorial como empresa](partes/38-la-editorial-como-empresa.md) | Aprendes a ver una editorial como empresa: modelo, costos, precios, caja, impuestos, riesgos y equipo, hasta formular un plan de negocio con números coherentes. | [24](classes/38/01/README.md) | 📘 ✅ clases |
| **39** | [Dirección y gerencia editorial](partes/39-direccion-y-gerencia-editorial.md) | Aprendes a dirigir una editorial: fijar estrategia, gobernar el catálogo, liderar equipos, controlar presupuesto y riesgos, y sostener la calidad y la continuidad. | [22](classes/39/01/README.md) | 📘 ✅ clases |
| **40** | [Cadena de suministro, distribución y ventas](partes/40-cadena-de-suministro-distribucion-y-ventas.md) | Entender el recorrido del libro desde el autor hasta el lector y diseñar un plan de distribución con canales, condiciones, logística y datos. | [16](classes/40/01/README.md) | 📘 ✅ clases |
| **41** | [Marketing del libro y comunidad](partes/41-marketing-del-libro-y-comunidad.md) | Aprendes a dar a conocer un libro con honestidad: definir público, preparar textos de venta, planificar el lanzamiento, usar canales, formar comunidad y medir resultados. | [26](classes/41/01/README.md) | 📘 ✅ clases |
| **42** | [Historia del libro y de la edición](partes/42-historia-del-libro-y-de-la-edicion.md) | Aprenderás cómo el libro cambió de soporte, técnica y negocio, desde las tablillas hasta lo digital, y qué enseña esa historia sobre las decisiones editoriales de hoy. | [22](classes/42/01/README.md) | 📘 ✅ clases |
| **43** | [Datos, analítica y economía editorial](partes/43-datos-analitica-y-economia-editorial.md) | Aprenderás a reunir, leer y presentar datos del libro, y a usarlos con prudencia para decidir sobre catálogo, precio, tirada y carrera de autor. | [18](classes/43/01/README.md) | 📘 ✅ clases |
| **44** | [Crítica y teoría literaria](partes/44-critica-y-teoria-literaria.md) | Aprenderás a leer una obra con herramientas teóricas, a argumentar con rigor y a escribir reseñas y ensayos críticos fundamentados. | [18](classes/44/01/README.md) | 📘 ✅ clases |
| **45** | [Adaptación, transmedia y narrativa multiformato](partes/45-adaptacion-transmedia-y-narrativa-multiformato.md) | Aprendes a llevar una obra a otros medios, cine, serie, teatro, cómic, juego, podcast, y a construir universos transmedia con sus derechos, pitch y documentos. | [20](classes/45/01/README.md) | 📘 ✅ clases |
| **46** | [Guion, dramaturgia y escritura audiovisual](partes/46-guion-dramaturgia-y-escritura-audiovisual.md) | Aprendes a escribir guiones y textos para cine, series, teatro, audio, cómic y videojuegos, y a presentarlos, protegerlos y desarrollarlos. | [24](classes/46/01/README.md) | 📘 ✅ clases |
| **47** | [Escena, pantalla y producción de obras](partes/47-escena-pantalla-y-produccion-de-obras.md) | Aprendes a dirigir, actuar y producir una obra escénica, audiovisual o sonora: del texto al ensayo, al rodaje, al presupuesto y a la distribución. | [28](classes/47/01/README.md) | 📘 ✅ clases |
| **48** | [Edición educativa, técnica y especializada](partes/48-edicion-educativa-tecnica-y-especializada.md) | Aprendes a editar libros educativos, técnicos y especializados, con criterios de exactitud, uso real y público, desde el aula hasta el manual y la cartografía. | [17](classes/48/01/README.md) | 📘 ✅ clases |
| **49** | [Ética, sostenibilidad y responsabilidad editorial](partes/49-etica-sostenibilidad-y-responsabilidad-editorial.md) | Aprendes a decidir y actuar con criterios éticos en edición: autoría, representación, transparencia, IA, sostenibilidad, trabajo justo y corrección de errores. | [14](classes/49/01/README.md) | 📘 ✅ clases |
| **50** | [Evaluación, portafolio y simuladores](partes/50-evaluacion-portafolio-y-simuladores.md) | Aprendes a evaluar competencias con evidencia, armar portafolios profesionales, mejorar de forma continua y practicar con simuladores y auditorías del oficio editorial. | [12](classes/50/01/README.md) | 📘 ✅ clases |
| **51** | [Carrera, innovación y proyecto final](partes/51-carrera-innovacion-y-proyecto-final.md) | Planificar tu carrera en el mundo del libro, explorar tendencias y emprender, y cerrar el programa con un proyecto editorial completo. | [19](classes/51/01/README.md) | 📘 ✅ clases |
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

<!-- rutas:inicio -->
Una **ruta** es un itinerario: dice qué partes del programa estudiar, y en qué orden, para lograr un objetivo.

1. Busca en la primera columna lo que quieres hacer.
2. Abre la ruta: tiene etapas, proyectos y la forma de saber que terminaste.
3. Si todavía no dominas lectura y escritura básicas, empieza por las [partes 01 a 06](partes/README.md).

Las horas suman todas las clases de las partes de cada ruta (2 h por clase); puedes avanzar a tu ritmo.

### 📖 Leer y entender la lengua

| Elígela si quieres… | Ruta | Partes | Horas aprox. |
|---|---|--:|--:|
| Juzgar un libro con argumentos y recomendar lecturas | [Lector crítico y mediador de lectura](paths/01-lector-critico.md) | 5 | 238 |
| Entender de dónde vienen la lengua, la escritura y el libro | [Historia del lenguaje, escritura y español](paths/28-historia-lenguaje.md) | 5 | 224 |

### ✍️ Escribir

| Elígela si quieres… | Ruta | Partes | Horas aprox. |
|---|---|--:|--:|
| Escribir novela, cuento o relato | [Escritor/a de ficción](paths/02-escritor-ficcion.md) | 7 | 392 |
| Escribir ensayo o libros de no ficción | [Escritor/a de no ficción y ensayista](paths/03-escritor-no-ficcion.md) | 6 | 248 |
| Escribir y leer poesía | [Poesía, oralidad y antipoesía](paths/27-poesia-antipoesia.md) | 5 | 266 |
| Escribir humor, sátira o parodia | [Humor, comedia, sátira y parodia](paths/26-humor-comedia.md) | 5 | 208 |
| Informar y verificar hechos | [Periodismo, noticias y fact-checking](paths/23-periodismo.md) | 6 | 220 |
| Publicar artículos, columnas o críticas | [Artículos, columnas, crítica y no ficción](paths/24-articulos.md) | 6 | 280 |
| Hablar en público, entrevistar y escribir para el oído | [Oratoria, discurso, entrevista y escritura para el oído](paths/29-oratoria-entrevista.md) | 5 | 192 |

### 🚀 Publicar y difundir tu obra

| Elígela si quieres… | Ruta | Partes | Horas aprox. |
|---|---|--:|--:|
| Presentarte a premios, concursos y becas | [Escritor/a profesional y participación en certámenes literarios](paths/30-escritor-certamenes.md) | 15 | 710 |
| Autopublicar tu libro | [Autor/a independiente (autopublicación)](paths/06-autor-independiente.md) | 9 | 420 |
| Dar a conocer un libro y llegar a sus lectores | [Marketing del libro y autor](paths/25-marketing-libro.md) | 5 | 196 |
| Proteger tu obra y negociar contratos | [Derechos y propiedad intelectual editorial](paths/12-derechos-propiedad-intelectual.md) | 4 | 164 |

### 🏢 Trabajar en la edición de libros

| Elígela si quieres… | Ruta | Partes | Horas aprox. |
|---|---|--:|--:|
| Editar libros dentro o fuera de una editorial | [Editor/a profesional](paths/05-edicion-editorial.md) | 6 | 310 |
| Corregir estilo y ortotipografía | [Corrector/a de estilo y ortotipográfico](paths/04-correccion.md) | 5 | 268 |
| Traducir literatura | [Traducción literaria y localización](paths/13-traduccion-literaria.md) | 5 | 248 |
| Llevar un libro a otros idiomas y países | [Internacionalización y localización](paths/22-localizacion.md) | 5 | 236 |
| Diseñar y maquetar libros | [Diseño editorial y maquetación](paths/08-diseno-maquetacion.md) | 4 | 196 |
| Coordinar la producción de un libro | [Producción editorial integral](paths/09-produccion-editorial.md) | 5 | 240 |
| Imprimir libros: papel, preprensa y tiradas | [Producción física e impresión](paths/18-produccion-fisica.md) | 5 | 232 |
| Dirigir una editorial o un sello | [Gerente editorial y publisher](paths/07-gerencia-editorial.md) | 7 | 312 |
| Usar inteligencia artificial de forma verificable y ética | [IA aplicada a la edición](paths/10-ia-editorial.md) | 4 | 160 |

### 🔬 Publicaciones digitales, académicas y bibliotecas

| Elígela si quieres… | Ruta | Partes | Horas aprox. |
|---|---|--:|--:|
| Construir libros electrónicos de calidad | [Digital Publishing Engineer](paths/17-digital-publishing.md) | 5 | 248 |
| Hacer libros que cualquier persona pueda leer | [Accesibilidad editorial profesional](paths/21-accesibilidad.md) | 5 | 214 |
| Lograr que un libro se encuentre en catálogos y tiendas | [Metadatos e infraestructura editorial](paths/16-metadatos.md) | 5 | 230 |
| Catalogar y preservar colecciones | [Bibliotecología, catalogación y descubrimiento](paths/15-bibliotecologia.md) | 5 | 200 |
| Fundar o producir revistas y boletines | [Revistas, magazines y publicaciones seriadas](paths/19-seriadas.md) | 5 | 264 |
| Publicar y comunicar investigación | [Publicación y comunicación científica](paths/14-publicacion-cientifica.md) | 7 | 304 |
| Dirigir una revista o editorial científica | [Gestión de revista y editorial científica](paths/20-editorial-cientifica.md) | 6 | 284 |

### 🎬 Audio, escena y pantalla

| Elígela si quieres… | Ruta | Partes | Horas aprox. |
|---|---|--:|--:|
| Producir audiolibros, podcast o ficción sonora | [Audiolibro, podcast y ficción sonora](paths/11-audiolibro-podcast.md) | 5 | 220 |
| Adaptar un libro a cine, serie, teatro, cómic o videojuego | [Adaptación audiovisual, escénica y transmedia](paths/ADAPTACION-AUDIOVISUAL-ESCENICA-TRANSMEDIA.md) | 9 | 460 |

[Ver las partes que recorre cada ruta →](paths/README.md)
<!-- rutas:fin -->

## 🏆 Premios, becas y certámenes

El [bloque 23](partes/23-premios-literarios-certamenes-internacionales-y-oportunidade.md) se estudia antes de la autopublicación, porque muchos concursos exigen obra inédita. Lo acompañan:

- el [atlas de premios literarios y certámenes](atlas/PREMIOS-LITERARIOS-Y-CERTAMENES.md), con la fecha de consulta y el nivel de verificación de cada entrada;
- el catálogo en [JSON](data/premios-literarios.json) y [CSV](data/premios-literarios.csv), consultable con `python3 scripts/premios.py --help`;
- la [ruta 30](paths/30-escritor-certamenes.md) y las [plantillas](templates/README.md) de investigación, análisis de bases y postulación.

> Las convocatorias cambian en cada edición. Antes de enviar nada, abre las bases oficiales.

## 📖 Glosarios

[![Los glosarios del programa](assets/glosarios.svg)](docs/GLOSARIO.md)

Los [glosarios](docs/GLOSARIO.md) reúnen los términos que definen las clases: simple y profesional, vocabulario del oficio, conceptos frente a frente, inglés–español, siglas, por letra y por bloque.

## 🔬 Qué contiene cada clase

Cada clase tiene al menos 5000 palabras, dos o tres figuras SVG y estas secciones:

1. 🎯 **Antes de empezar**, **resultados de aprendizaje** y **por qué importa**.
2. 🧠 **La idea, paso a paso** y un **ejemplo guiado**.
3. 🛠️ **Práctica**, **ejercicios** y **errores comunes**.
4. ✅ **Autoevaluación** y **glosario**.
5. 📎 **Evidencia y criterio de aceptación:** una clase no se completa por leerla.
6. ⚖️ **Límites** y **fuentes**, con indicación de cuáles no se consultaron.
7. 🔗 **Conexiones y siguiente paso**, roles relacionados y navegación anterior/siguiente.

## 📖 De dónde sale el material

El programa se apoya en **fuentes primarias y normas vigentes**: RAE/ASALE y manuales de estilo, ISO (ISBN, ISSN, DOI), ONIX/Thema/BISAC, MARC/BIBFRAME/RDA, EPUB 3 y WCAG (W3C), JATS (NISO), Convenio de Berna, Creative Commons y COPE, entre otras. Las políticas comerciales (Amazon KDP, IngramSpark…) se registran con **fecha de consulta** y no se tratan como estándares. Detalle: [sources/README.md](sources/README.md) · [FUENTES.md](sources/FUENTES.md).

## 👩‍🏫 Para instructores

- 📅 [Syllabus y cronograma](docs/syllabus.md) — horas por parte y plan orientativo.
- 📊 [Rúbrica de evaluación](docs/rubrica-evaluacion.md) — cómo puntuar evidencias y proyectos.
- 🎓 [Examen final por familia de roles](docs/examen-final-por-rol.md).
- 🧰 [Plantillas](templates/README.md) — evidencia, informes, hoja de estilo, metadatos, derechos, lanzamiento y postulación a premios.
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
├── classes/      1123 clases en classes/BB/CC (bloque/clase) e índice
├── partes/       mapa de aprendizaje de cada parte
├── roles/        57 fichas de rol + catálogo y matriz de confusiones
├── paths/        30 rutas por especialización
├── atlas/        autores · obras · tradiciones y movimientos · premios literarios
├── docs/         programa maestro, syllabus, rúbrica, glosario, FAQ, estado…
├── templates/    plantillas de evidencia y trabajo editorial
├── labs/         laboratorios y simuladores (definidos)
├── sources/      fuentes y normas de referencia
├── data/         currículo (JSON/CSV), roles, glosarios, premios y manifiesto
├── scripts/      fuente del currículo, generador y auditoría (Python estándar)
├── tests/        pruebas de las herramientas
├── assets/       portada y recursos gráficos
└── .github/      CI, seguridad, plantillas de issues y PR
```

## ✅ Calidad y CI

Cada `push` y cada PR pasan por integración continua:

| ⚙️ Workflow | Qué cubre |
|---|---|
| 🧪 [ci.yml](.github/workflows/ci.yml) | auditoría del currículo, roles y enlaces; pruebas de las herramientas; verificación de que los archivos generados están al día; `markdownlint` |
| 🔒 [security.yml](.github/workflows/security.yml) | escaneo de secretos (`gitleaks`), semanal y en cada cambio |
| 🤖 [dependabot](.github/dependabot.yml) | actualización de acciones |

Local:

```bash
python3 scripts/audit.py             # valida currículo, roles, enlaces, UTF-8
python3 scripts/build_curriculum.py  # regenera clases, partes, datos y documentos derivados
python3 -m unittest discover -s tests  # pruebas de renumeración y del catálogo
python3 scripts/premios.py --abiertas  # convocatorias del catálogo aún sin cerrar
```

## 🎯 Qué es y qué no es este programa

<table>
<tr>
<td valign="top" width="50%">

### ✅ Lo que sí es

- 📚 un currículo **abierto y ordenado** de 1123 clases con tamaño variable por parte;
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
- 🚫 (todavía) un curso revisado por especialistas: las 1123 clases están redactadas, pero sus fuentes están sin verificar en buena parte.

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
