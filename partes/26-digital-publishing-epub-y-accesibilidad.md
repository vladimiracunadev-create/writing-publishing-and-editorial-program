<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 26 — Digital publishing, EPUB y accesibilidad

**Programa Integral del Libro y la Edición · 50 bloques · 1097 clases · versión 0.1.0**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../CHANGELOG.md) [![bloque](https://img.shields.io/badge/bloque-26%2F50-7c5cff?style=flat-square)](README.md) [![clases](https://img.shields.io/badge/clases%20del%20bloque-22-1f6feb?style=flat-square)](#-las-clases) [![horas](https://img.shields.io/badge/horas%20aprox.-44-2e8b57?style=flat-square)](../docs/syllabus.md) [![estado](https://img.shields.io/badge/clases-fichas%20(plantilla)-e67e22?style=flat-square)](../docs/ESTADO.md) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) · [👋 Empieza](../docs/EMPIEZA-AQUI.md) · [📚 Los 50 bloques](../README.md#-los-50-bloques) · [📋 Clases](../classes/README.md) · [👥 Roles](../roles/README.md) · [🧭 Rutas](../paths/README.md) · [📖 Glosario](../docs/GLOSARIO.md) · [📎 Fuentes](../sources/README.md) · [❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

**[← 25 Tipografía, diseño y producción física](25-tipografia-diseno-y-produccion-fisica.md) · [📚 Todos los bloques](../README.md#-los-50-bloques) · [🏠 README principal](../README.md) · [27 Metadatos, identificadores y descubribilidad →](27-metadatos-identificadores-y-descubribilidad.md)**

</div>

---
<!-- cabecera:fin -->

![Mapa de las 22 clases del bloque 26](../assets/diagramas/partes/26-mapa.svg)

> **En una frase:** Aprendes a producir libros digitales bien construidos y accesibles: EPUB, PDF, Kindle, validación, pruebas con usuarios, metadatos y normativa de accesibilidad.

## 🧭 De qué trata

Este bloque enseña a publicar libros digitales que funcionen en muchos dispositivos y puedan ser leídos por todas las personas. Un libro digital no es una fotocopia en pantalla: es un conjunto de archivos con estructura, estilo y datos que un programa interpreta. Aquí aprendes cómo se organiza ese conjunto, cómo se comprueba y qué hace falta para que lo lea quien usa un lector de pantalla, una ampliación o una tipografía especial.

La primera mitad cubre la técnica del libro digital. Parte de las diferencias entre el libro físico y el digital, y estudia la estructura y el paquete del EPUB, los formatos reflowable y de diseño fijo, el CSS para ebooks, la navegación y los landmarks, y el manejo de imágenes, fuentes y multimedia. Después trata la validación con EPUBCheck, los ebooks en Kindle y la conversión, y el PDF accesible.

La segunda mitad se centra en la accesibilidad. Presenta los principios de las pautas WCAG y de EPUB Accessibility, el texto alternativo, la estructura semántica y el orden de lectura, las pruebas con lectores de pantalla y con usuarios, y las necesidades de personas con dislexia o baja visión. Añade los metadatos de accesibilidad y la normativa aplicable, como el European Accessibility Act.

El bloque termina con formatos y modelos afines: audiolibros accesibles, libros interactivos, DRM y protección, y apps de lectura y préstamo digital. Cierra con dos entregas: un EPUB3 accesible validado y la auditoría de accesibilidad de un libro existente. No te convierte en jurista: la normativa varía por país y se explica de manera orientativa, sin que sea asesoría legal.

## 📍 Por qué está en ese lugar de la ruta

![Lugar del bloque 26 en el programa](../assets/diagramas/partes/26-contexto.svg)

Este bloque sigue a la parte 20, Construcción integral de un libro, que introduce los archivos digitales, y a la parte 24, Software y producción editorial, que presenta las herramientas. Da por sabido que manejas estructura y estilos de un texto, y que has visto cómo se genera un EPUB básico. Aquí se pasa de producir un archivo que funciona a producir uno bien construido, validado y accesible.

Habilita la parte 27, Metadatos, identificadores y descubribilidad, que amplía los datos que acompañan al libro; la parte 35, Audiolibro y oralidad, que retoma lo sonoro; la parte 36, Propiedad intelectual y derechos, para el contexto de DRM y licencias; y la parte 48, Ética, sostenibilidad y responsabilidad editorial, donde la accesibilidad se asume como una responsabilidad del oficio.

## 🎒 Antes de empezar

Necesitas un texto con estructura, que incluya encabezados, listas, una tabla, imágenes y notas, y las herramientas básicas de la parte 24: un editor de texto o de EPUB, un conversor y acceso a EPUBCheck. Conviene tener instalado al menos un lector de pantalla gratuito del sistema y dos aplicaciones de lectura distintas para probar. Descarga los programas solo de sus sitios oficiales.

Trabaja siempre sobre copias y registra la versión de cada herramienta y la fecha de consulta de las normas, porque cambian. Usa las plantillas del repositorio para el informe de auditoría y la declaración de uso de IA. Si empleas IA para generar descripciones de imágenes o texto alternativo, revisa cada una: puede equivocarse, inventar detalles o ignorar el contexto. Lo ideal es probar con personas reales que usen tecnologías de apoyo.

## 🗺️ Mapa del bloque

El bloque tiene **22 clases** en **3 fases**. La figura muestra cada fase y el rango de clases que cubre; el mapa del principio muestra cada clase en su orden.

![Fases del bloque 26](../assets/diagramas/partes/26-fases.svg)

```mermaid
flowchart LR
  F0["Fundamentos técnicos del libro digital<br/>clases 1–9"]
  F1["Accesibilidad: principios, pruebas y normativa<br/>clases 10–16"]
  F2["Formatos afines, plataformas y proyectos<br/>clases 17–22"]
  F0 --> F1 --> F2
```

## 📋 Las clases

| # | Clase | Evidencia que deja | Estado |
|--:|---|---|---|
| 1 | [26.01 · Del libro físico al libro digital](../classes/26/01/README.md) | Cuadro comparativo de un mismo capítulo en papel, PDF y EPUB con ventajas y límites. | 📝 ficha (por desarrollar) |
| 2 | [26.02 · EPUB: estructura y paquete](../classes/26/02/README.md) | Diagrama anotado de un EPUB real con contenedor, manifiesto, spine y navegación. | 📝 ficha (por desarrollar) |
| 3 | [26.03 · EPUB reflowable y fixed layout](../classes/26/03/README.md) | Criterio de decisión por tipo de libro con ejemplo de cada formato probado. | 📝 ficha (por desarrollar) |
| 4 | [26.04 · CSS para ebooks y compatibilidad en lectores](../classes/26/04/README.md) | Hoja de estilo para ebook probada en tres lectores con tabla de diferencias. | 📝 ficha (por desarrollar) |
| 5 | [26.05 · Navegación, tabla de contenido y landmarks](../classes/26/05/README.md) | Documento de navegación con tabla de contenido, landmarks y prueba de enlaces. | 📝 ficha (por desarrollar) |
| 6 | [26.06 · Imágenes, fuentes y multimedia en EPUB](../classes/26/06/README.md) | EPUB con imágenes optimizadas, fuente incrustada con licencia y ficha de pesos. | 📝 ficha (por desarrollar) |
| 7 | [26.07 · Validación con EPUBCheck](../classes/26/07/README.md) | Informe de EPUBCheck con errores clasificados, correcciones aplicadas y segunda validación. | 📝 ficha (por desarrollar) |
| 8 | [26.08 · Ebooks en Kindle y conversión](../classes/26/08/README.md) | Registro de una conversión a Kindle con vista previa, diferencias y correcciones. | 📝 ficha (por desarrollar) |
| 9 | [26.09 · PDF accesible](../classes/26/09/README.md) | PDF etiquetado con informe de comprobación de accesibilidad y correcciones registradas. | 📝 ficha (por desarrollar) |
| 10 | [26.10 · Accesibilidad: principios WCAG y EPUB Accessibility](../classes/26/10/README.md) | Lista de comprobación de accesibilidad de un EPUB con criterios y evidencia de cada uno. | 📝 ficha (por desarrollar) |
| 11 | [26.11 · Texto alternativo y descripciones de imágenes](../classes/26/11/README.md) | Conjunto de descripciones de diez imágenes de distinto tipo con criterio de cada una. | 📝 ficha (por desarrollar) |
| 12 | [26.12 · Estructura semántica y orden de lectura](../classes/26/12/README.md) | Capítulo con semántica verificada y mapa de encabezados y orden de lectura. | 📝 ficha (por desarrollar) |
| 13 | [26.13 · Lectores de pantalla y pruebas con usuarios](../classes/26/13/README.md) | Protocolo y resultados de una sesión de prueba con tareas, hallazgos y correcciones. | 📝 ficha (por desarrollar) |
| 14 | [26.14 · Dislexia, baja visión y otras necesidades](../classes/26/14/README.md) | Guía de decisiones de diseño con necesidades, efecto y ajuste aplicado a un EPUB. | 📝 ficha (por desarrollar) |
| 15 | [26.15 · Metadatos de accesibilidad](../classes/26/15/README.md) | Bloque de metadatos de accesibilidad completo y respaldado por pruebas. | 📝 ficha (por desarrollar) |
| 16 | [26.16 · Normativa de accesibilidad: European Accessibility Act y otras](../classes/26/16/README.md) | Resumen de normas aplicables a un caso con fecha de consulta y fuente oficial. | 📝 ficha (por desarrollar) |
| 17 | [26.17 · Audiolibros accesibles y sincronización](../classes/26/17/README.md) | Plan de un audiolibro accesible con formato, estructura, sincronización y pruebas. | 📝 ficha (por desarrollar) |
| 18 | [26.18 · Libros interactivos y enriquecidos](../classes/26/18/README.md) | Prototipo de un elemento interactivo con alternativa accesible y pruebas en dos lectores. | 📝 ficha (por desarrollar) |
| 19 | [26.19 · DRM, marca de agua y protección](../classes/26/19/README.md) | Análisis de pros y contras de tres modelos de protección para un título concreto. | 📝 ficha (por desarrollar) |
| 20 | [26.20 · Apps de lectura y plataformas de préstamo digital](../classes/26/20/README.md) | Matriz de apps y plataformas con formatos admitidos, condiciones y pruebas realizadas. | 📝 ficha (por desarrollar) |
| 21 | [26.21 · Proyecto: EPUB3 accesible validado](../classes/26/21/README.md) | EPUB3 validado con informe de pruebas, metadatos de accesibilidad y declaración de IA. | 📝 ficha (por desarrollar) |
| 22 | [26.22 · Auditoría de accesibilidad de un libro existente](../classes/26/22/README.md) | Informe de auditoría con alcance, método, hallazgos con evidencia y plan priorizado. | 📝 ficha (por desarrollar) |

## 📖 Clase por clase

Cada descripción responde a la pregunta de la clase, su idea central, un ejemplo, lo que suele costar y con qué se conecta. Las clases de este bloque son hoy **fichas de estudio** con plantilla común; su contenido propio está en el [ROADMAP](../ROADMAP.md).

### 01. Del libro físico al libro digital

¿Qué cambia cuando un libro deja de ser una página fija? La clase compara papel, PDF y EPUB: paginación frente a flujo, control del autor frente a control del lector, tipografía ajustable, búsqueda y enlaces. Un ejemplo: una novela cuyo diseño depende de números de página que no existen en un lector que cambia el tamaño de letra. Cuesta aceptar que el autor deja de controlar el aspecto exacto. Se conecta con Archivos digitales: EPUB y PDF, de la parte 20, con EPUB: estructura y paquete y con Accesibilidad: principios WCAG y EPUB Accessibility.

**Evidencia:** Cuadro comparativo de un mismo capítulo en papel, PDF y EPUB con ventajas y límites. · [Abrir la clase →](../classes/26/01/README.md)

### 02. EPUB: estructura y paquete

¿Qué hay dentro de un archivo EPUB? La clase abre un EPUB como archivo comprimido y recorre el contenedor, el documento del paquete, el manifiesto, el orden de lectura o spine, los documentos de contenido en XHTML, las hojas de estilo y el documento de navegación. Un ejemplo: encontrar por qué un capítulo no aparece, porque falta en el spine. Cuesta leer la estructura sin miedo al código. Se conecta con Sigil, de la parte 24, con Navegación, tabla de contenido y landmarks y con Validación con EPUBCheck.

**Evidencia:** Diagrama anotado de un EPUB real con contenedor, manifiesto, spine y navegación. · [Abrir la clase →](../classes/26/02/README.md)

### 03. EPUB reflowable y fixed layout

¿Cuándo el texto debe fluir y cuándo la página debe fijarse? La clase distingue el EPUB reflowable, que se adapta al dispositivo, del de diseño fijo, que conserva la maqueta, y explica sus usos: novela y ensayo en el primero, libro ilustrado o cómic en el segundo. Un ejemplo: un álbum infantil que necesita fixed layout y por ello pierde adaptabilidad. Cuesta ver que fixed layout complica la accesibilidad y la compatibilidad. Se conecta con CSS para ebooks y compatibilidad en lectores, con Libros interactivos y enriquecidos y con la parte 8, Géneros y tipos de libros.

**Evidencia:** Criterio de decisión por tipo de libro con ejemplo de cada formato probado. · [Abrir la clase →](../classes/26/03/README.md)

### 04. CSS para ebooks y compatibilidad en lectores

¿Cómo se da estilo a un libro que cada lector interpreta a su manera? La clase presenta un CSS mínimo robusto: unidades relativas, sangrías, saltos de página, control de viudas y huérfanas y respeto a las preferencias del lector. Un ejemplo: reemplazar tamaños en píxeles por unidades relativas para que la letra se pueda ampliar. Cuesta que lo que funciona en un lector falla en otro; hay que probar. Se conecta con HTML/CSS para EPUB, de la parte 24, con EPUB reflowable y fixed layout y con Dislexia, baja visión y otras necesidades.

**Evidencia:** Hoja de estilo para ebook probada en tres lectores con tabla de diferencias. · [Abrir la clase →](../classes/26/04/README.md)

### 05. Navegación, tabla de contenido y landmarks

¿Cómo se mueve el lector dentro del libro? La clase explica el documento de navegación, la tabla de contenido, la lista de páginas, los landmarks que indican portada, inicio de lectura o índice, y los enlaces internos y de notas. Un ejemplo: una tabla de contenido que lista solo capítulos y omite apartados necesarios para consulta. Cuesta mantener los enlaces correctos tras editar. Se conecta con Índice, tabla de contenido y paginación, de la parte 20, con EPUB: estructura y paquete y con Estructura semántica y orden de lectura.

**Evidencia:** Documento de navegación con tabla de contenido, landmarks y prueba de enlaces. · [Abrir la clase →](../classes/26/05/README.md)

### 06. Imágenes, fuentes y multimedia en EPUB

¿Qué se debe vigilar al incluir imágenes, tipografías, audio o vídeo? La clase trata formatos de imagen, peso y resolución, SVG, incrustación de fuentes con sus licencias, y multimedia con alternativas. Un ejemplo: una imagen de varios megabytes que ralentiza la carga y se sustituye por una versión optimizada. Cuesta equilibrar calidad y tamaño. Se conecta con Photoshop, GIMP y tratamiento de imagen y con Illustrator, Inkscape y vectores, de la parte 24, con Texto alternativo y descripciones de imágenes y con la parte 36.

**Evidencia:** EPUB con imágenes optimizadas, fuente incrustada con licencia y ficha de pesos. · [Abrir la clase →](../classes/26/06/README.md)

### 07. Validación con EPUBCheck

¿Cómo se sabe si un EPUB cumple la especificación? La clase enseña a ejecutar EPUBCheck, a leer sus mensajes de error y advertencia, y a distinguir problemas que impiden publicar de avisos menores. Un ejemplo: un identificador duplicado que invalida el archivo y se corrige. Cuesta interpretar mensajes técnicos. Validar no basta: hay que abrir el archivo en lectores. Se conecta con QA digital, de la parte 24, con EPUB: estructura y paquete y con Proyecto: EPUB3 accesible validado.

**Evidencia:** Informe de EPUBCheck con errores clasificados, correcciones aplicadas y segunda validación. · [Abrir la clase →](../classes/26/07/README.md)

### 08. Ebooks en Kindle y conversión

¿Cómo llega un libro a los dispositivos y aplicaciones de Kindle? La clase explica cómo se procesan y convierten los archivos, qué formatos admite la plataforma y qué problemas son frecuentes, como estilos ignorados o imágenes mal ajustadas. Un ejemplo: subir un EPUB y comparar la vista previa con el original. Cuesta que las especificaciones cambian; verificar la documentación oficial vigente. Se conecta con Kindle Create y Calibre, de la parte 24, con la parte 23, Autopublicación y plataformas online, y con Apps de lectura y plataformas de préstamo digital.

**Evidencia:** Registro de una conversión a Kindle con vista previa, diferencias y correcciones. · [Abrir la clase →](../classes/26/08/README.md)

### 09. PDF accesible

¿Qué hace que un PDF se pueda leer con tecnología de apoyo? La clase trata el PDF etiquetado, el orden de lectura, los encabezados, el texto alternativo, el idioma, las tablas y los formularios, y las comprobaciones de accesibilidad. Un ejemplo: un PDF escaneado como imagen que no se puede leer en voz alta y se rehace con texto real. Cuesta que lo accesible empieza en el archivo de origen. Se conecta con Adobe InDesign, de la parte 24, con Estructura semántica y orden de lectura y con la parte 28, Publicación científica y editorial académica.

**Evidencia:** PDF etiquetado con informe de comprobación de accesibilidad y correcciones registradas. · [Abrir la clase →](../classes/26/09/README.md)

### 10. Accesibilidad: principios WCAG y EPUB Accessibility

¿Cuáles son los principios que organizan la accesibilidad digital? La clase presenta los cuatro principios de WCAG, perceptible, operable, comprensible y robusto, y el estándar EPUB Accessibility, que los adapta al libro, con niveles de conformidad. Un ejemplo: aplicar contraste suficiente y navegación por teclado a un libro interactivo. Cuesta traducir los principios a decisiones concretas. Verificar versión vigente de las pautas. Se conecta con Texto alternativo y descripciones de imágenes, con Metadatos de accesibilidad y con Normativa de accesibilidad: European Accessibility Act y otras.

**Evidencia:** Lista de comprobación de accesibilidad de un EPUB con criterios y evidencia de cada uno. · [Abrir la clase →](../classes/26/10/README.md)

### 11. Texto alternativo y descripciones de imágenes

¿Cómo se describe una imagen para quien no la ve? La clase distingue imágenes decorativas, informativas y complejas como gráficos, y enseña a escribir descripciones breves, útiles y adaptadas al contexto, con descripciones largas cuando haga falta. Un ejemplo: describir un gráfico de barras con su tendencia y no con cada color. Cuesta decidir cuánto decir y no repetir la leyenda. Se conecta con Imágenes, fuentes y multimedia en EPUB, con Ilustraciones, figuras y permisos, de la parte 20, y con la parte 32, IA aplicada al ecosistema editorial.

**Evidencia:** Conjunto de descripciones de diez imágenes de distinto tipo con criterio de cada una. · [Abrir la clase →](../classes/26/11/README.md)

### 12. Estructura semántica y orden de lectura

¿Por qué importa que el libro esté marcado según su significado? La clase explica encabezados jerárquicos, listas, tablas con cabeceras, notas, citas, roles de navegación y un orden de lectura lógico, de modo que un lector de pantalla recorra el libro con sentido. Un ejemplo: títulos hechos con negrita y tamaño que el lector de pantalla no reconoce como títulos. Cuesta resistir el formato visual sin estructura. Se conecta con Word y estilos y HTML/CSS para EPUB, de la parte 24, con Navegación, tabla de contenido y landmarks y con PDF accesible.

**Evidencia:** Capítulo con semántica verificada y mapa de encabezados y orden de lectura. · [Abrir la clase →](../classes/26/12/README.md)

### 13. Lectores de pantalla y pruebas con usuarios

¿Cómo se comprueba que el libro funciona de verdad? La clase enseña a probar con un lector de pantalla, con teclado y con ampliación, y a organizar pruebas con personas que usan tecnologías de apoyo, con consentimiento, tareas claras y compensación justa. Un ejemplo: pedir a una persona usuaria que encuentre un capítulo y una nota y observar dónde se atasca. Cuesta escuchar sin defender el trabajo propio. Se conecta con QA digital, de la parte 24, con la parte 34, Psicología del lector, y con Auditoría de accesibilidad de un libro existente.

**Evidencia:** Protocolo y resultados de una sesión de prueba con tareas, hallazgos y correcciones. · [Abrir la clase →](../classes/26/13/README.md)

### 14. Dislexia, baja visión y otras necesidades

¿Qué necesitan distintos lectores para leer con comodidad? La clase repasa dislexia, baja visión, daltonismo, discapacidad motriz y cognitiva, y fatiga visual, y propone decisiones: texto ajustable, contraste, espaciado, ancho de línea y no depender solo del color. Un ejemplo: permitir que el lector cambie fuente y tamaño sin que el libro lo anule. Cuesta evitar recetas únicas, pues las necesidades varían de persona a persona. Se conecta con CSS para ebooks y compatibilidad en lectores, con Tipografía de la parte 25 y con la parte 34, Psicología del lector.

**Evidencia:** Guía de decisiones de diseño con necesidades, efecto y ajuste aplicado a un EPUB. · [Abrir la clase →](../classes/26/14/README.md)

### 15. Metadatos de accesibilidad

¿Cómo se informa al lector y a las tiendas de qué accesibilidad ofrece un libro? La clase explica los metadatos de accesibilidad del EPUB: modos de acceso, características, peligros, resumen y conformidad, y por qué deben ser veraces y no una etiqueta publicitaria. Un ejemplo: declarar que las imágenes tienen alternativa solo si las tienen todas. Cuesta no sobredeclarar. Se conecta con Ficha del libro y metadatos, de la parte 20, con la parte 27, Metadatos, identificadores y descubribilidad, y con Accesibilidad: principios WCAG y EPUB Accessibility.

**Evidencia:** Bloque de metadatos de accesibilidad completo y respaldado por pruebas. · [Abrir la clase →](../classes/26/15/README.md)

### 16. Normativa de accesibilidad: European Accessibility Act y otras

¿Qué obligaciones legales afectan a los libros digitales? La clase presenta, a modo de panorama, el European Accessibility Act y otras normas nacionales o internacionales sobre accesibilidad de productos y servicios, y qué suelen implicar para editores y plataformas, sin sustituir la lectura del texto legal. Un ejemplo: un sello que revisa si su catálogo digital entra en el ámbito de la norma. Cuesta la variación por país y los plazos. Depende de la ley aplicable; no es asesoría legal. Se conecta con la parte 36 y la parte 48.

**Evidencia:** Resumen de normas aplicables a un caso con fecha de consulta y fuente oficial. · [Abrir la clase →](../classes/26/16/README.md)

### 17. Audiolibros accesibles y sincronización

¿Cómo se combinan el sonido y el texto? La clase trata los audiolibros, las narraciones sincronizadas con el texto, los formatos y metadatos relacionados, y cómo un audiolibro bien construido ayuda a personas con discapacidad visual o dislexia. Un ejemplo: un EPUB con narración sincronizada que resalta cada frase. Cuesta producir y probar la sincronía. Verificar la compatibilidad de lectores y plataformas. Se conecta con la parte 35, Audiolibro y oralidad, con Libros interactivos y enriquecidos y con Metadatos de accesibilidad.

**Evidencia:** Plan de un audiolibro accesible con formato, estructura, sincronización y pruebas. · [Abrir la clase →](../classes/26/17/README.md)

### 18. Libros interactivos y enriquecidos

¿Cuándo aporta valor añadir interacción a un libro? La clase evalúa audio, vídeo, animación, cuestionarios y scripts dentro de EPUB, y sus riesgos de accesibilidad y compatibilidad. Un ejemplo: un libro de texto con ejercicios interactivos que necesita alternativas operables con teclado. Cuesta justificar la interacción por el aprendizaje y no por el efecto. Se conecta con EPUB reflowable y fixed layout, con la parte 44, Adaptación, transmedia y narrativa multiformato, y con la parte 47, Edición educativa, técnica y especializada.

**Evidencia:** Prototipo de un elemento interactivo con alternativa accesible y pruebas en dos lectores. · [Abrir la clase →](../classes/26/18/README.md)

### 19. DRM, marca de agua y protección

¿Cómo se protege un libro digital y a qué precio? La clase compara el DRM, que restringe el uso con cifrado y licencias, y la marca de agua social, que identifica sin restringir, y expone sus efectos sobre accesibilidad, préstamo y experiencia del lector. Un ejemplo: un DRM que impide el uso de un lector de pantalla preferido. Cuesta decidir entre protección y libertad de uso. Depende de la plataforma y la ley aplicable. Se conecta con la parte 36, Propiedad intelectual y derechos, con Apps de lectura y plataformas de préstamo digital y con Normativa de accesibilidad.

**Evidencia:** Análisis de pros y contras de tres modelos de protección para un título concreto. · [Abrir la clase →](../classes/26/19/README.md)

### 20. Apps de lectura y plataformas de préstamo digital

¿Dónde y cómo leen los lectores los libros digitales? La clase repasa aplicaciones de lectura, tiendas, suscripciones y plataformas de préstamo bibliotecario, con sus formatos, condiciones y diferencias de soporte. Un ejemplo: un EPUB que funciona en una app pero pierde estilos en otra. Cuesta que las condiciones comerciales cambian; verificar vigencia. Se conecta con la parte 30, Bibliotecología, catalogación y preservación, con la parte 39, Cadena de suministro, distribución y ventas, y con Ebooks en Kindle y conversión.

**Evidencia:** Matriz de apps y plataformas con formatos admitidos, condiciones y pruebas realizadas. · [Abrir la clase →](../classes/26/20/README.md)

### 21. Proyecto: EPUB3 accesible validado

Esta clase integra la técnica y la accesibilidad. Se entrega un EPUB3 de un libro breve con estructura semántica, navegación, hoja de estilo, imágenes con texto alternativo, metadatos de accesibilidad y metadatos generales. Criterio de aceptación: pasa EPUBCheck sin errores, se lee con un lector de pantalla en un recorrido de tareas, funciona en al menos tres lectores, los metadatos son veraces y se adjunta un informe y la declaración de IA. Cuesta cerrar todos los detalles. Reúne EPUB: estructura y paquete, Validación con EPUBCheck, Texto alternativo y descripciones de imágenes y Metadatos de accesibilidad.

**Evidencia:** EPUB3 validado con informe de pruebas, metadatos de accesibilidad y declaración de IA. · [Abrir la clase →](../classes/26/21/README.md)

### 22. Auditoría de accesibilidad de un libro existente

Esta clase aplica lo aprendido a un libro ya publicado, con permiso o de licencia abierta. Se entrega un informe de auditoría: alcance, método, herramientas, pruebas con lector de pantalla, hallazgos por criterio, gravedad, recomendaciones priorizadas y un plan de corrección. Criterio de aceptación: cada hallazgo tiene evidencia reproducible, está vinculado a un principio y a una acción concreta, y las conclusiones distinguen lo comprobado de lo supuesto. Cuesta ser riguroso sin exagerar. Reúne Estructura semántica y orden de lectura, Lectores de pantalla y pruebas con usuarios y Normativa de accesibilidad: European Accessibility Act y otras.

**Evidencia:** Informe de auditoría con alcance, método, hallazgos con evidencia y plan priorizado. · [Abrir la clase →](../classes/26/22/README.md)

## 🔑 Conceptos clave paso a paso

### Libro digital como estructura

Un EPUB es un conjunto de archivos web empaquetados: texto en XHTML, estilos en CSS, imágenes y datos de navegación. Esto significa que el libro describe qué es cada cosa, y el programa de lectura decide cómo mostrarla. Entender esto explica por qué no se controla el aspecto exacto y por qué la buena estructura es la base de todo lo demás: del estilo, de la navegación y de la accesibilidad.

### Diseño que fluye

En un libro reflowable, el texto se reparte en pantalla según el tamaño, la tipografía y las preferencias del lector. El diseñador define reglas, no páginas. Usar unidades relativas, evitar posiciones absolutas y respetar los ajustes del lector hace que el libro se adapte. El diseño fijo se reserva a casos donde la posición es parte del contenido y exige un trabajo extra de accesibilidad.

### Perceptible, operable, comprensible, robusto

Son los cuatro principios de WCAG. Perceptible: la información se puede captar por más de un sentido. Operable: se puede usar con teclado y otros dispositivos. Comprensible: el contenido y la interfaz son claros. Robusto: funciona con tecnologías de apoyo actuales y futuras. Sirven como lista de preguntas para revisar cada decisión sobre un libro digital.

### Texto alternativo

Es una descripción breve de una imagen que se lee en voz alta o se muestra cuando la imagen no está disponible. Una buena descripción responde a qué función cumple la imagen en ese contexto. Una imagen decorativa no necesita descripción; un gráfico necesita su mensaje principal, y a veces una descripción larga con los datos. No se repite lo que el texto ya dice.

### Validar y probar

La validación automática comprueba reglas técnicas; la prueba con lectores de pantalla y personas comprueba el uso real. Un EPUB puede pasar la validación y ser incómodo de usar, o parecer correcto y tener errores de estructura. Combinar ambas, y registrar los resultados, es la manera de afirmar con honestidad que un libro cumple lo que declara.

### Declaración veraz

Los metadatos de accesibilidad y las declaraciones de conformidad deben reflejar lo que se comprobó. Declarar más de lo cierto engaña al lector y puede tener consecuencias legales según la normativa aplicable. Mejor declarar menos con evidencia y publicar un plan de mejora que presentar una etiqueta vacía.

## 🧪 Ejemplos guiados

### Ejemplo: encontrar un error con EPUBCheck

Caso: un EPUB de ensayo abre bien en un lector pero falla al subirlo a una tienda. 1) Se ejecuta EPUBCheck y se lee el informe. 2) Aparece un error por un identificador duplicado en dos capítulos y una advertencia por una imagen sin tipo declarado en el manifiesto. 3) Se corrige el identificador y se declara el tipo. 4) Se vuelve a validar hasta que no queden errores. 5) Se abre el archivo en tres lectores y se prueba la tabla de contenido. 6) Se guarda el informe. Conclusión: la validación localiza el problema con precisión, pero solo la prueba en lectores confirma que el libro se ve bien; ambas se registran.

### Ejemplo: texto alternativo para un gráfico

Caso: un libro de divulgación incluye un gráfico de barras sobre la evolución de lectores en cinco años, con datos ficticios. 1) Se pregunta qué función cumple: mostrar una tendencia al alza. 2) Se redacta un texto alternativo corto: «Gráfico de barras que muestra un aumento del número de lectores entre el primer y el quinto año». 3) Se añade una descripción larga o una tabla con los valores cerca de la figura. 4) Se evita repetir información ya contenida en el pie. 5) Se prueba con un lector de pantalla para comprobar que se lee en orden. Conclusión: describir es traducir la función de la imagen, no enumerar su apariencia.

### Ejemplo: auditar un capítulo con un lector de pantalla

Caso: se audita un capítulo de un libro con licencia abierta. 1) Se define el alcance: un capítulo, una tabla y dos imágenes. 2) Se activa un lector de pantalla y se recorre con teclado, anotando qué se anuncia. 3) Se detecta que los títulos no se anuncian como encabezados y que la tabla no tiene cabeceras. 4) Se clasifica cada hallazgo por gravedad y se vincula a un principio de WCAG. 5) Se redactan recomendaciones concretas, como usar etiquetas de encabezado y celdas de cabecera. 6) Se comprueba la corrección. Conclusión: una auditoría útil tiene método, evidencia y prioridades, y no se queda en una lista de quejas.

## ⚠️ Errores frecuentes y malentendidos

| Error frecuente | Por qué ocurre | Cómo corregirlo |
|---|---|---|
| Dar formato visual sin estructura | Se usa tamaño y negrita para simular títulos y listas. | Marcar cada elemento con su etiqueta semántica y dar el aspecto con la hoja de estilo. |
| Fijar tamaños en píxeles | Se busca controlar el aspecto como en un PDF. | Usar unidades relativas y respetar los ajustes del lector, y probar con distintos tamaños de letra. |
| Confiar solo en el validador | Se cree que un EPUB sin errores técnicos está listo. | Abrir el archivo en varios lectores y probar con un lector de pantalla y con teclado. |
| Escribir descripciones de imágenes genéricas | Se rellena el texto alternativo por cumplir, por ejemplo con «imagen». | Describir la función de cada imagen en su contexto y marcar las decorativas como tales. |
| Declarar accesibilidad que no se comprobó | Se rellenan los metadatos con la mejor intención o por presión comercial. | Declarar solo lo verificado, citar el método de comprobación y publicar un plan de mejora. |
| Usar color como único indicador | Se olvida que algunos lectores no distinguen ciertos colores. | Añadir otra señal, como texto, símbolo o patrón, y comprobar el contraste. |
| Subir a Kindle sin revisar la vista previa | Se supone que la conversión será fiel. | Revisar la vista previa en varios dispositivos y consultar las especificaciones vigentes de la plataforma. |
| Aplicar DRM sin medir sus efectos | Se prioriza la protección sin considerar a lectores con tecnologías de apoyo. | Evaluar alternativas, como la marca de agua, y comprobar la compatibilidad con lectores de pantalla. |

## 📖 Glosario del bloque

| Término | Inglés | Definición |
|---|---|---|
| **EPUB** | EPUB | Formato abierto de libro digital formado por archivos web empaquetados en un contenedor. |
| **reflowable** | reflowable | Dicho de un libro digital cuyo texto se reorganiza según el tamaño de pantalla y los ajustes del lector. |
| **diseño fijo** | fixed layout | Formato digital que conserva la posición exacta de los elementos en cada página. |
| **EPUBCheck** | EPUBCheck | Herramienta que comprueba si un archivo EPUB cumple la especificación. |
| **spine** | spine | Lista del paquete EPUB que fija el orden de lectura de los documentos. |
| **landmark** | landmark | Marca de navegación que señala un lugar importante del libro, como el inicio de la lectura. |
| **WCAG** | WCAG | Pautas internacionales de accesibilidad del contenido web, que sirven de base para otros formatos. |
| **texto alternativo** | alt text | Descripción textual de una imagen para quien no puede verla. |
| **lector de pantalla** | screen reader | Programa que lee en voz alta o en braille lo que aparece en pantalla. |
| **tecnología de apoyo** | assistive technology | Producto o programa que ayuda a una persona con discapacidad a acceder o usar un contenido. |
| **DRM** | DRM | Sistema de gestión de derechos digitales que restringe el uso de un archivo mediante cifrado. |
| **PDF etiquetado** | tagged PDF | PDF con estructura interna que identifica títulos, párrafos, tablas e imágenes para tecnologías de apoyo. |

Glosario general: [docs/GLOSARIO.md](../docs/GLOSARIO.md).

## ✅ Al terminar podrás

- Podrás explicar qué cambia entre un libro físico, un PDF y un EPUB.
- Podrás abrir un EPUB y reconocer contenedor, manifiesto, spine y navegación.
- Podrás escribir una hoja de estilo robusta y probarla en varios lectores.
- Podrás validar un EPUB con EPUBCheck e interpretar el informe.
- Podrás preparar un libro para Kindle y revisar la conversión.
- Podrás crear un PDF etiquetado y comprobar su accesibilidad.
- Podrás redactar texto alternativo adecuado al contexto.
- Podrás probar un libro con un lector de pantalla y con usuarios, con método y consentimiento.
- Podrás completar metadatos de accesibilidad veraces.
- Podrás auditar un libro existente y proponer un plan de corrección.

## 🧵 El hilo entre las clases

El bloque comienza explicando que un libro digital es otra cosa que un libro en pantalla, y a partir de ahí construye el aprendizaje técnico. Primero se abre el EPUB y se ve cómo está hecho; luego se decide entre texto que fluye y diseño fijo; después se da estilo, se organiza la navegación y se incorporan imágenes y fuentes. La validación cierra esta etapa con una pregunta práctica: ¿cumple la especificación?

Con la técnica asentada, el relato pasa a la accesibilidad, que aquí no es un añadido sino una forma de mirar lo anterior. Los principios dan el marco; el texto alternativo, la semántica y el orden de lectura lo convierten en decisiones; las pruebas con lectores de pantalla y personas lo verifican, y los metadatos y la normativa lo comunican y lo sitúan en el marco legal.

El tramo final amplía la mirada hacia audiolibros, libros interactivos, protección y plataformas de lectura, donde la accesibilidad puede ganarse o perderse. Los dos proyectos integran todo: construir un EPUB3 accesible validado y auditar uno existente, que es la prueba de que sabes mirar tu trabajo y el de otros con rigor.

## 💬 Debates abiertos y límites

Hay un debate entre el diseño cuidadoso y el control del lector. Algunos editores quieren mantener la apariencia del libro; el enfoque de este bloque privilegia que el lector pueda ajustarla. Para libros muy visuales, el equilibrio es difícil y exige decidir con criterio, sabiendo que más control del diseño suele costar accesibilidad.

También se discuten el DRM y las restricciones de uso. Sus defensores señalan la protección de ingresos y obras; sus críticos, los efectos en lectores, bibliotecas y accesibilidad. No hay una respuesta única, y la elección depende de la obra, del mercado y de la normativa.

Los límites son importantes. La normativa de accesibilidad, como el European Accessibility Act y las leyes nacionales, cambia, tiene ámbitos y plazos distintos y debe consultarse en su fuente oficial; lo que aquí se dice no es asesoría legal. Las pautas WCAG y las especificaciones de EPUB tienen versiones: verifica la vigente. Las plataformas comerciales modifican sus requisitos; confirma su vigencia. Y la accesibilidad completa no se garantiza con una herramienta: requiere pruebas con personas.

## 🎓 Cómo estudiar el bloque

Estudia con un libro breve que sea tuyo o de licencia abierta y lo conviertas en EPUB desde el principio. Cada clase añade una capa: estructura, estilo, navegación, imágenes, validación, accesibilidad. Guarda una copia por etapa para poder comparar. Un ritmo de una o dos clases por semana deja tiempo para probar en dispositivos reales.

Si algo se resiste, como un error de validación, reduce el problema: crea un EPUB mínimo con un capítulo y añade elementos hasta que el error aparezca. Para las pruebas con lector de pantalla, empieza con los lectores gratuitos del sistema y practica los atajos básicos. Las personas que usan estas tecnologías cada día ven cosas que tú no verás: escucha su experiencia y agradece su tiempo.

Usa la evidencia de cada clase como autoevaluación: ¿alguien más podría repetir tu prueba y llegar a los mismos hallazgos? Antes de cerrar, repasa los criterios de la lista y vuelve a las clases donde falte evidencia. Declara el uso de IA y revisa personalmente cada texto alternativo.

Plantillas útiles: [evidencia de clase](../templates/evidencia-de-clase.md) · [declaración de uso de IA](../templates/declaracion-uso-ia.md) · [todas las plantillas](../templates/README.md). Evaluación: [rúbrica](../docs/rubrica-evaluacion.md) · [autoevaluación](../autoevaluaciones/README.md).

## 🏁 Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando se cumplan **todas** estas condiciones:

- [ ] Tienes un EPUB de prueba cuya estructura puedes explicar.
- [ ] Has comparado el mismo contenido en reflowable y en diseño fijo, con la decisión justificada.
- [ ] Tu EPUB pasa EPUBCheck sin errores y se ha abierto en al menos tres lectores.
- [ ] Has revisado una conversión a Kindle según la documentación oficial vigente.
- [ ] Has generado un PDF etiquetado y registrado su comprobación.
- [ ] Has probado un capítulo con lector de pantalla y registrado los hallazgos.
- [ ] Los metadatos de accesibilidad de tu proyecto son veraces y están respaldados.
- [ ] Has entregado el EPUB3 accesible validado y una auditoría de un libro existente, con declaración de uso de IA.

## 👥 Roles que más usan este bloque

- [Gerente de producción editorial](../roles/gerente-produccion-editorial.md)
- [Ingeniero/a de publicación digital (EPUB)](../roles/ingeniero-publicacion-digital.md)
- [Especialista en XML/JATS](../roles/especialista-xml-jats.md)
- [Especialista en accesibilidad editorial](../roles/especialista-accesibilidad.md)
- [Especialista en metadatos e ONIX](../roles/especialista-metadatos-onix.md)
- [Archivista y especialista en preservación digital](../roles/archivista-preservacion-digital.md)

## 🧩 Propuestas para completar el bloque

Tras el análisis del bloque, estas clases ampliarían su cobertura. Se registran como propuestas y se incorporan al currículo cuando se desarrollan ([cómo proponer](../CONTRIBUTING.md)).

| Clase propuesta | Motivo | Iría después de |
|---|---|---|
| Accesibilidad en libros ilustrados, cómics y fixed layout | Los libros con diseño fijo plantean problemas de accesibilidad específicos que merecen una clase propia. | Estructura semántica y orden de lectura |
| Declaración de accesibilidad y comunicación con el lector | Falta enseñar a redactar una declaración pública comprensible y veraz sobre el nivel de accesibilidad alcanzado. | Metadatos de accesibilidad |

## 📚 Referencias y fuentes

Cómo leer el estado: **oficial** = norma, ley u organismo de referencia; **sugerida** = obra de partida **no consultada directamente en esta versión**: verifica la edición y la vigencia antes de citarla. Política general: [sources/README.md](../sources/README.md).

| Fuente | Qué respalda en este bloque | Estado |
|---|---|---|
| W3C, Web Content Accessibility Guidelines (WCAG) | Principios y criterios de accesibilidad del contenido digital. | oficial |
| W3C, EPUB 3 y EPUB Accessibility | Especificación del formato y requisitos de accesibilidad para publicaciones EPUB. | oficial |
| W3C, EPUBCheck, documentación del proyecto | Validación técnica de archivos EPUB. | oficial |
| Unión Europea, Directiva (UE) 2019/882 sobre requisitos de accesibilidad de productos y servicios (European Accessibility Act) | Marco normativo europeo con impacto en libros electrónicos y servicios relacionados. | oficial |
| ISO/IEC 40500, Tecnología de la información: Directrices de accesibilidad para el contenido web | Norma internacional equivalente a WCAG 2.0. | oficial |
| DAISY Consortium, materiales sobre publicaciones accesibles | Buenas prácticas y recursos sobre libros accesibles. | sugerida |
| Documentación oficial de Amazon KDP sobre formatos y conversión (verificar vigencia) | Requisitos de la plataforma para ebooks en Kindle. | oficial |

Licencia del contenido educativo original: CC BY-NC-SA 4.0 ([LICENSE-CONTENT.md](../LICENSE-CONTENT.md)).

<!-- pie:inicio -->
---

<div align="center">

**[← 25 Tipografía, diseño y producción física](25-tipografia-diseno-y-produccion-fisica.md) · [📚 Todos los bloques](../README.md#-los-50-bloques) · [🏠 README principal](../README.md) · [27 Metadatos, identificadores y descubribilidad →](27-metadatos-identificadores-y-descubribilidad.md)**

**[Inicio](../README.md)** · **[Clases](../classes/README.md)** · **[Roles](../roles/README.md)** · **[Rutas](../paths/README.md)** ·
**[Glosario](../docs/GLOSARIO.md)** · **[Fuentes](../sources/README.md)** · **[Estado](../docs/ESTADO.md)** ·
**[Cambios](../CHANGELOG.md)** · **[Contribuir](../CONTRIBUTING.md)** · **[Seguridad](../SECURITY.md)** ·
**[Ayuda](../SUPPORT.md)** · **[Licencias](../LICENSING_AUDIT.md)**

<br>

Material educativo. No es asesoría legal ni garantiza empleo o ingresos.

**¿Te resulta útil? ⭐ Dale una estrella al repositorio.**

[![GitHub stars](https://img.shields.io/github/stars/vladimiracunadev-create/writing-publishing-and-editorial-program?style=social)](https://github.com/vladimiracunadev-create/writing-publishing-and-editorial-program/stargazers)

Hecho con 📚 y ☕ por [Vladimir Acuña](https://github.com/vladimiracunadev-create)

</div>
<!-- pie:fin -->
