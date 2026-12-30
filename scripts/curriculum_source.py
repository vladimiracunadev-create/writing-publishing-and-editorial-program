"""Fuente de verdad del currículo: partes de tamaño variable y sus clases.

Cada parte declara sus clases en orden pedagógico. El número de clases de una
parte depende de su alcance, no de una cuota. Para añadir una clase basta con
insertar una línea y ejecutar `python3 scripts/build_curriculum.py`.
"""

PARTS = [
("Fundamentos de lectura y escucha", "Lectura, oralidad y escucha como base del oficio.", """
Qué es leer: decodificar, comprender, interpretar
Escucha activa y atención sostenida
Lectura lenta, lectura rápida y relectura
Tipos de lector: curioso, estudiante, crítico, profesional
Vocabulario y mundo conceptual del lector
Lectura en voz alta y prosodia
Anotar, subrayar y registrar lo leído
Lectura de ficción versus lectura de no ficción
Lectura en pantalla, papel y audio
Lectura en lengua materna y en segunda lengua
Hábito lector: tiempo, lugar y metas
Bitácora de lectura y ficha de obra
Desmontar un texto: estructura, voz y propósito
Proyecto: diagnóstico personal de lector
"""),
("Fundamentos de escritura", "Primeros hábitos, herramientas y procesos de escritura.", """
Por qué escribir y para quién
Hábito de escritura y rutinas sostenibles
Escritura libre, borrador y versión
Proceso de escritura: planificar, escribir, revisar
La frase, el párrafo y el texto
Claridad, concisión y precisión
Tono, registro y destinatario
Tipos de texto: narrar, describir, exponer, argumentar
Bloqueo de escritor y cómo trabajarlo
Escritura a mano y escritura digital
Copiar, imitar y transformar: aprendizaje por modelos
Reescritura como método
Feedback: pedirlo, recibirlo y usarlo
Portafolio inicial de escritura
Ética básica: autoría, citas y plagio
Proyecto: texto breve con tres versiones
"""),
("Lengua: gramática, ortografía y puntuación", "Normas y criterios de la lengua española aplicados a la edición.", """
Fonética y fonología para escribir mejor
Ortografía: acentuación y tilde diacrítica
Ortografía: b/v, g/j, h, c/s/z, ll/y
Mayúsculas y minúsculas
Abreviaturas, siglas y acrónimos
Números, cifras y fechas
Signos de puntuación: punto, coma y punto y coma
Dos puntos, raya, paréntesis y comillas
Signos de interrogación, exclamación y puntos suspensivos
Morfología: sustantivo, adjetivo y artículo
Morfología: verbo, tiempos y modos
Morfología: adverbio, preposición y conjunción
Concordancia y régimen preposicional
Sintaxis de la oración simple
Sintaxis de la oración compuesta
Orden de palabras y énfasis
Oraciones largas, cortas y ritmo
Voz activa, voz pasiva y construcciones impersonales
Queísmo, dequeísmo, laísmo, leísmo y loísmo
Gerundio, infinitivo y participio: usos y abusos
Barbarismos, extranjerismos y calcos
Neologismos y préstamos
Lenguaje inclusivo y decisiones editoriales
Variedades del español: Chile, Latinoamérica, España
Normas de la RAE y ASALE: cómo consultarlas
Diccionarios, corpus y manuales de estilo
Errores frecuentes del español escrito
Ejercicio de normalización de un texto
Proyecto: guía de estilo personal
Evaluación: diagnóstico lingüístico
"""),
("Semántica, pragmática y registro", "Significado, intención y contexto en el discurso.", """
Significado, sentido y referencia
Sinonimia, antonimia y campos semánticos
Polisemia y ambigüedad
Denotación y connotación
Figuras retóricas y su función
Metáfora y metonimia
Implicaturas e intención del hablante
Actos de habla
Cortesía y registro formal e informal
Marcadores discursivos
Coherencia y cohesión textual
Anáfora, deixis y referencia textual
Texto, discurso y género discursivo
Ironía, sarcasmo y humor verbal
Léxico especializado y terminología
Proyecto: análisis pragmático de un texto
"""),
("Lectura crítica y comprensión", "De entender a evaluar lo que se lee.", """
Niveles de comprensión: literal, inferencial, crítico
Idea principal, tesis y argumentos
Inferencias y supuestos implícitos
Estructura textual y organizadores
Lectura de textos expositivos
Lectura de textos argumentativos
Detectar sesgos y posicionamiento del autor
Falacias y razonamiento defectuoso
Evaluar fuentes y su fiabilidad
Desinformación, noticias falsas y verificación
Lectura de datos, tablas y gráficos
Lectura de imágenes, portadas e ilustraciones
Lectura de paratextos: prólogos, notas y epígrafes
Lectura comparada de dos obras
Resumen, síntesis y reseña breve
Ficha de lectura profesional
Club de lectura y discusión guiada
Lectura de manuscritos ajenos
Lectura de contratos y condiciones editoriales
Lectura de informes de lectura editorial
Proyecto: dossier de lectura crítica
Evaluación: comprensión crítica
"""),
("Oficio de escribir", "Técnicas centrales del escritor profesional.", """
Idea, premisa y propuesta
Investigación previa a escribir
Planificación: esquema, mapa y tratamiento
Escribir escenas y bloques
Descripción: detalle, selección y economía
Diálogo: función, ritmo y subtexto
Voz, estilo y tono
Punto de vista y distancia narrativa
Tiempo verbal y manejo del tiempo
Ritmo y estructura del capítulo
Aperturas y cierres
Transiciones y conexión entre partes
Mostrar y contar
Subtexto y sugerencia
Lenguaje sensorial
Metáforas propias y clichés
Precisión léxica
Edición en frío del propio texto
Revisión por capas: estructura, escena, frase
Plazos, metas y gestión del proceso creativo
Colaborar con coautores
Escribir por encargo
Escribir con restricciones
Taller de escritura: dinámica y retroalimentación
Proyecto: capítulo pulido
Evaluación: oficio narrativo
"""),
("Narrativa, storytelling y personajes", "Construcción de historias, mundos y personajes.", """
Qué es una historia: acontecimiento, conflicto y cambio
Estructura en tres actos
Viaje del héroe y monomito
Estructuras alternativas: en cinco actos, kishōtenketsu, mosaico
Trama y subtrama
Conflicto interno y externo
Tensión, suspenso y sorpresa
Escena y secuencia
Personaje: deseo, necesidad y miedo
Arco de transformación
Protagonista, antagonista y secundarios
Personajes complejos y ambiguos
Caracterización directa e indirecta
Voz del personaje
Relaciones entre personajes
Construcción de mundo
Worldbuilding de fantasía y ciencia ficción
Ambientación y atmósfera
Tema y mensaje
Motivos y símbolos
Narrador fiable y no fiable
Narración coral y multiperspectiva
Estructura no lineal y flashbacks
Giros, revelaciones y anticlímax
Final: cierre, final abierto y resonancia
Storytelling no literario: marca, discurso y educación
Narrativa breve: cuento, microrrelato y flash fiction
Novela corta y novela larga
Serie y sagas: continuidad y arcos
Narrativa interactiva y ramificada
Narrativa oral y mito
Errores de trama frecuentes
Análisis narrativo de una obra completa
Proyecto: sinopsis y escaleta de una novela
"""),
("Géneros y tipos de libros", "Convenciones, mercado y lectores de cada género.", """
Qué es un género y cómo se negocia
Novela realista y literaria
Novela histórica
Novela policial y negra
Thriller y suspenso
Misterio clásico
Terror y gótico
Fantasía
Ciencia ficción
Realismo mágico y literatura fantástica
Romance y novela sentimental
Aventuras
Distopía y utopía
Novela juvenil (Young Adult)
Literatura infantil y álbum ilustrado
Libros de imágenes y primeros lectores
Cómic, manga y novela gráfica
Cuento y antología
Teatro y dramaturgia publicada
Memoria, autobiografía y biografía
Crónica y reportaje largo
Ensayo
Divulgación científica
Libros de divulgación histórica
Autoayuda y desarrollo personal
Negocios y liderazgo
Libros prácticos y de cocina
Libros de viajes
Libros de arte y fotografía
Libros de texto y educativos
Libros técnicos y manuales
Libros académicos y monografías
Libros religiosos y espirituales
Libros de poesía
Libros de humor
Libros por encargo e institucionales
Libros de regalo y beautiful books
Fan fiction y literatura derivada
Libros híbridos y experimentales
"""),
("Poesía y antipoesía", "Lectura, escritura y edición de poesía.", """
Qué es poesía: definiciones y debates
Verso, estrofa y ritmo
Métrica española: medida y acentuación
Rima, asonancia y consonancia
Verso libre y prosa poética
Imagen y metáfora poética
Formas clásicas: soneto, décima, romance
Haiku, tanka y formas breves
Poesía visual y concreta
Vanguardias: creacionismo, surrealismo, ultraísmo
Antipoesía: Nicanor Parra y su legado
Poesía chilena: Mistral, Neruda, Huidobro, De Rokha
Poesía latinoamericana contemporánea
Poesía oral, performance y slam
Poesía y música: canción y letra
Traducir poesía
Editar un poemario: orden, ciclos y ritmo
Lectura pública y recitación
Mercado de la poesía: editoriales, premios y circulación
Proyecto: poemario breve con criterio editorial
"""),
("Humor y comedia", "Mecanismos del humor escrito y su edición.", """
Teorías del humor: incongruencia, superioridad, alivio
Tipos de humor: ironía, parodia, sátira, absurdo
Timing, ritmo y economía cómica
Estructura del chiste y del remate
Humor en la narrativa
Comedia de situación y de personajes
Sátira política y social
Parodia y pastiche
Humor gráfico y viñeta
Escribir monólogos y stand-up
Límites, ética y daño en el humor
Humor y traducción
Editar libros de humor
Proyecto: pieza cómica con análisis de mecanismos
"""),
("Periodismo", "Géneros, método y ética periodística.", """
Qué es el periodismo y para qué sirve
Noticia: valor noticioso y pirámide invertida
Fuentes: tipos, verificación y protección
Entrevista periodística
Crónica
Reportaje
Perfil
Opinión y columna
Editorial y línea editorial
Periodismo de investigación
Periodismo de datos
Verificación de hechos (fact-checking)
Titulares, bajadas y copetes
Estilo periodístico y manual de estilo
Fotografía y fotoperiodismo
Periodismo digital y SEO
Periodismo narrativo y no ficción creativa
Ética, errores y rectificaciones
Derecho a la información y límites legales
Redacción: roles y flujo de trabajo
Periodismo cultural y reseña
Proyecto: reportaje con dossier de fuentes
"""),
("Artículos, ensayo y no ficción", "Escritura argumentativa, divulgativa y de no ficción.", """
Qué es un artículo y qué es un ensayo
Tesis, argumento y estructura
Ensayo personal
Ensayo crítico y académico
Artículo de divulgación
Artículo de opinión
Artículo científico: estructura IMRyD
Reseña de libro
Texto de no ficción narrativa
Ensayo visual y fotoensayo
Citas, referencias y bibliografía
Estilos de citación: APA, Chicago, MLA, Vancouver
Notas al pie y aparato crítico
Escribir una propuesta de libro de no ficción
Edición de no ficción: verificación y estructura
Proyecto: ensayo de 3.000 palabras con aparato crítico
"""),
("Autores, obras y escuelas", "Panorama de autores y escuelas como material de estudio.", """
Cómo estudiar a un autor sin copiarlo
Canon, canonicidad y debates sobre el canon
Autores clásicos de la tradición grecolatina
Cervantes y el Siglo de Oro
Romanticismo y realismo
Modernismo y generación del 98
Vanguardias del siglo XX
Boom latinoamericano
Postboom y narrativa reciente
Borges
García Márquez
Cortázar
Vargas Llosa
Rulfo
Gabriela Mistral
Pablo Neruda
Vicente Huidobro
Nicanor Parra
María Luisa Bombal
Manuel Rojas
José Donoso
Roberto Bolaño
Isabel Allende
Autoras latinoamericanas contemporáneas
Narrativa chilena actual
Literatura de pueblos originarios
Narrativa anglosajona clave
Narrativa francesa, alemana y rusa clave
Literatura africana, asiática y árabe contemporánea
Atlas: cómo construir una ficha de autor
Atlas: cómo construir una ficha de obra
Atlas: cómo construir una ficha de movimiento
Proyecto: ficha de autor con lectura guiada
"""),
("Literatura mundial y tradiciones", "Grandes tradiciones literarias y textuales.", """
Oralidad y epopeya antigua
Literatura mesopotámica y egipcia
Literatura griega: épica, tragedia y filosofía
Literatura latina
Literatura hebrea y bíblica
Literatura india: Mahabharata, Ramayana y Panchatantra
Literatura china clásica
Literatura japonesa: Heian, haiku y novela moderna
Literatura persa y árabe: Las mil y una noches
Edad Media europea
Renacimiento y humanismo
Barroco y Siglo de Oro
Ilustración
Romanticismo
Realismo y naturalismo
Simbolismo y modernismo
Vanguardias
Literatura posmoderna
Literatura poscolonial
Literatura de la diáspora
Literatura africana
Literatura latinoamericana: panorama
Literatura de pueblos originarios de América
Literatura de mujeres: historia y reaparición
Literatura LGBTQ+
Literatura infantil y juvenil mundial
Ciencia ficción y fantasía en el mundo
Literatura digital y electrónica
Traducción y circulación de la literatura mundial
Premios literarios y canon contemporáneo
Atlas de tradiciones, textos y movimientos
Proyecto: mapa comparado de dos tradiciones
"""),
("La Biblia y los textos sagrados como objeto histórico-literario", "Estudio histórico, textual y editorial, sin proselitismo.", """
Cómo estudiar un texto sagrado como objeto histórico
Formación del canon bíblico
Manuscritos antiguos y crítica textual
Septuaginta, Vulgata y versiones antiguas
Traducciones modernas de la Biblia al español
Géneros literarios bíblicos
Historia de la edición bíblica: del códice a la imprenta
Biblia de Gutenberg y la imprenta
Aparato crítico y ediciones de estudio
Otros textos fundacionales: Corán, Vedas, Tripiṭaka
Edición contemporánea de textos sagrados
Proyecto: ficha comparada de dos ediciones
"""),
("Historia del lenguaje y de la escritura", "Origen y evolución de las lenguas y los sistemas de escritura.", """
Origen del lenguaje
Familias lingüísticas
Del latín al español
Historia del español en América
Lenguas originarias de Chile y América
Pictogramas e ideogramas
Cuneiforme y jeroglíficos
Alfabetos: fenicio, griego, latino
Escrituras asiáticas
Soportes de la escritura: arcilla, papiro, pergamino, papel
Del rollo al códice
Escribas, copistas y scriptoria
Ortografía y estandarización
Imprenta y lengua estándar
Escritura digital y nuevas formas
Proyecto: línea de tiempo comentada
"""),
("Escritura avanzada y voz propia", "Consolidar estilo, proyecto y obra.", """
Qué es la voz y cómo se encuentra
Estilo: sintaxis, léxico y música de la prosa
Influencias y diálogo con la tradición
Obsesiones temáticas y proyecto de obra
Escribir un libro de principio a fin
Disciplina de proyecto largo
Estructuras complejas y experimentación
Autoficción y escritura del yo
Escritura colaborativa y coescritura
Escribir para series y universos
Intertextualidad, cita y apropiación
Revisión profunda del manuscrito
Talleres, residencias y comunidades de escritores
Concursos, convocatorias y becas
Cómo leer y usar una devolución editorial
Gestionar el rechazo
Escribir carta de presentación y sinopsis
Proyecto: manuscrito de 30 páginas con carpeta de revisión
"""),
("Oratoria y entrevista", "Hablar, presentar y entrevistar con rigor.", """
Fundamentos de la oratoria
Voz, respiración y dicción
Estructura de un discurso
Retórica clásica: inventio, dispositio, elocutio
Argumentación oral y refutación
Presentación de libros y lecturas públicas
Hablar ante cámara y micrófono
Gestión del nervio escénico
Debate y moderación
Storytelling oral
Preparar una entrevista
Tipos de pregunta y escucha en entrevista
Entrevistar a autores
Ser entrevistado: mensajes y límites
Entrevista radial, podcast y televisiva
Transcribir y editar una entrevista
Ética de la entrevista: consentimiento y citas
Proyecto: entrevista publicada con dossier
"""),
("Corrección y edición profesional", "Del texto crudo al texto publicable.", """
Qué es editar: tipos de edición
Edición de desarrollo
Edición de estructura
Edición de línea
Corrección de estilo
Corrección ortotipográfica
Corrección de pruebas
Cotejo y lectura de confrontación
Lectura beta y lectura de dictamen
Informe de lectura editorial
Informe de edición para el autor
Marcas de corrección y símbolos
Corrección sobre papel y en pantalla
Control de cambios en Word y Google Docs
Consistencia: nombres, cronología, datos
Verificación de datos y citas
Uso de la hoja de estilo editorial
Diccionarios y recursos de consulta del corrector
Normas de la RAE y consultas lingüísticas
Tipografía para correctores: comillas, rayas, espacios
Corrección de notas, bibliografía e índices
Corrección de tablas, listas y elementos gráficos
Corrección de poesía y teatro
Corrección de literatura infantil
Corrección de textos técnicos
Corrección de traducciones
Corrección en lengua inclusiva y sensible
Corrección de pruebas de imprenta
Corrección de ebooks y archivos digitales
Corrección asistida por herramientas
Cómo negociar cambios con el autor
Tarifas, plazos y presupuesto del corrector
Contratos y condiciones de trabajo freelance
Errores graves: riesgos legales y de integridad
Simulador: corregir un manuscrito con errores sembrados
Proyecto: informe de edición completo
"""),
("Construcción integral de un libro", "Del manuscrito al objeto libro, paso a paso.", """
Anatomía del libro: partes y paratextos
De la idea al manuscrito final
Estructura de un libro de ficción
Estructura de un libro de no ficción
Portada, contraportada y solapas
Páginas preliminares: portada, legales, dedicatoria
Índice, tabla de contenido y paginación
Prólogo, introducción, epílogo y notas
Bibliografía, glosario y apéndices
Tamaño, formato y papel
Maquetación: mancha, márgenes y retícula
Jerarquía tipográfica interior
Ilustraciones, figuras y permisos
Diseño de cubierta
Cubierta: briefing con el diseñador
Pruebas de color y ploteado
Originales para imprenta: PDF/X
Archivos digitales: EPUB y PDF
Ficha del libro y metadatos
ISBN y depósito legal
Dossier de producción
Lista de verificación final antes de publicar
Proyecto: maqueta completa de un libro
"""),
("Editorial tradicional y cargos", "Cómo funciona una editorial y quién hace qué.", """
Panorama de la industria editorial
Tipos de editorial: grande, independiente, universitaria, institucional
Organigrama editorial
Editor/a y director/a editorial
Editor de adquisiciones y comité de lectura
Editor de producción y gestor de proyectos
Corrector y revisor
Diseñador/a editorial y maquetador/a
Ilustrador/a y portadista
Agente literario
Traductor/a literario
Responsable de derechos
Responsable de marketing y comunicación
Responsable de ventas y distribución
Prensa y relaciones públicas
Community manager editorial
Responsable de metadatos
Bibliotecario/a editorial y documentalista
Líneas y colecciones editoriales
Catálogo: planificación y rotación
Recepción de manuscritos y comité
Contrato de edición
Anticipos, regalías y liquidaciones
Calendario de producción
Edición de colecciones y series
Edición de coediciones
Cultura de equipo y comunicación editorial
Proyecto: plan de colección editorial
"""),
("Autor profesional y negocio", "Vivir y trabajar como autor.", """
El autor como profesional
Marca de autor y posicionamiento
Plataforma de autor: sitio, boletín y redes
Propuesta de libro y carta a editoriales
Agentes: cómo buscarlos y qué ofrecen
Contratos: cláusulas clave
Derechos y licencias subsidiarias
Ingresos del autor: regalías, becas, talleres, charlas
Fiscalidad del autor
Anticipos y flujo de caja
Gestión del tiempo creativo
Ferias, festivales y presentaciones
Relación con lectores y comunidad
Reseñas, prensa y reputación
Seudónimos y múltiples marcas
Escribir como oficio freelance
Crowdfunding y mecenazgo
Autor híbrido: tradicional y autopublicado
Salud, hábitos y sostenibilidad del escritor
Plan de carrera a cinco años
"""),
("Premios literarios, certámenes internacionales y oportunidades profesionales del escritor", "Conocer, verificar y elegir premios, concursos, becas y fondos antes de decidir cómo publicar.", """
Ecosistema mundial de premios y certámenes literarios
Clasificación de premios, reconocimientos, becas y subvenciones
Premios literarios de España
Premios literarios de Chile
Premios literarios de Argentina, Uruguay y Paraguay
Premios literarios de México y Centroamérica
Premios literarios de Colombia, Venezuela, Ecuador, Perú y Bolivia
Premios literarios del Caribe hispanohablante
Premios internacionales y participación transfronteriza
Certámenes de novela y narrativa extensa
Concursos de cuento, relato breve y microrrelato
Certámenes de poesía y antipoesía
Premios de ensayo, filosofía, pensamiento y no ficción
Premios de investigación y divulgación científica y tecnológica
Premios de periodismo, crónica y reportaje
Literatura infantil, juvenil, cómic y novela gráfica
Premios de dramaturgia, guion y adaptaciones
Becas de creación, residencias y fondos culturales
Investigación de convocatorias y verificación de fuentes oficiales
Análisis comparado de bases, elegibilidad y restricciones
Jurados, criterios de evaluación y selección de manuscritos
Preparación profesional del expediente de postulación
Autoría, inteligencia artificial, originalidad e ineditud
Dotaciones, anticipos, regalías, contratos y fiscalidad internacional
Estrategia anual, seguimiento, rechazos y gestión posterior al premio
Proyecto integrador: portafolio profesional y plan internacional de postulaciones
"""),
("Autopublicación y plataformas online", "Publicar de forma independiente.", """
Autopublicación: panorama y decisiones
Amazon KDP: flujo, políticas, ventajas y desventajas
Kindle y ebook
Paperback y POD
Hardcover y POD
ISBN, ASIN, sello y ediciones
EPUB, PDF y archivos
Metadatos y descubribilidad
Precio, impresión y regalías
KDP Select y exclusividad
IngramSpark
Draft2Digital
Apple Books, Kobo y Google Play Books
Smashwords, Streetlib y otros agregadores
Plataformas de lectura por suscripción
Wattpad, Substack y publicación por entregas
POD versus tirada
Pruebas físicas y QA
Territorios e idiomas
Comparativa de plataformas
Distribución multicanal
Impuestos y retenciones en plataformas
Reseñas, ranking y algoritmos
Auditoría prepublicación
Proyecto de autopublicación
"""),
("Software y producción editorial", "Herramientas de escritura, edición y maquetación.", """
Elegir herramientas: criterios y flujo de trabajo
Word y estilos
Google Docs
LibreOffice
Scrivener
Obsidian
Markdown
Pandoc y conversión de formatos
LaTeX
Control de versiones con Git para textos
Reedsy Studio
Atticus
Vellum y herramientas de maquetación sencillas
Adobe InDesign
Affinity Publisher
Scribus y alternativas libres
Photoshop, GIMP y tratamiento de imagen
Illustrator, Inkscape y vectores
Kindle Create
Sigil
Calibre
HTML/CSS para EPUB
Automatización editorial: macros, scripts y plantillas
Sistemas de gestión editorial y DAM
Gestión de proyectos editoriales: Notion, Trello, Airtable
Colaboración y control de cambios
QA digital
Copias de seguridad y gestión de archivos
Proyecto EPUB + PDF
"""),
("Tipografía, diseño y producción física", "El libro como objeto impreso.", """
Anatomía de la letra y familias tipográficas
Clasificación tipográfica
Legibilidad y lectura continua
Tipografía para texto, títulos y notas
Espaciado: interletra, interlínea, justificación
Retícula, mancha y márgenes
Jerarquías y estilos de párrafo
Cubierta: composición, color y lectura
Color: RGB, CMYK y Pantone
Resolución, formatos de imagen y PDF/X
Papel: tipos, gramaje y volumen
Formatos y tamaños de libro
Encuadernación: rústica, tapa dura, cosido, hot-melt
Acabados: laminado, barniz, estampado
Offset, digital y tirada corta
Impresión bajo demanda
Preprensa: sangrado, trazado y troquel
Pruebas de color y pruebas de máquina
Cálculo de costos de producción
Cotización y trato con imprentas
Autopsia de un libro físico defectuoso
Sostenibilidad: papel, tintas y logística
Libros accesibles impresos: braille y letra grande
Proyecto: especificación técnica para imprenta
"""),
("Digital publishing, EPUB y accesibilidad", "Publicación digital y lectura para todas las personas.", """
Del libro físico al libro digital
EPUB: estructura y paquete
EPUB reflowable y fixed layout
CSS para ebooks y compatibilidad en lectores
Navegación, tabla de contenido y landmarks
Imágenes, fuentes y multimedia en EPUB
Validación con EPUBCheck
Ebooks en Kindle y conversión
PDF accesible
Accesibilidad: principios WCAG y EPUB Accessibility
Texto alternativo y descripciones de imágenes
Estructura semántica y orden de lectura
Lectores de pantalla y pruebas con usuarios
Dislexia, baja visión y otras necesidades
Metadatos de accesibilidad
Normativa de accesibilidad: European Accessibility Act y otras
Audiolibros accesibles y sincronización
Libros interactivos y enriquecidos
DRM, marca de agua y protección
Apps de lectura y plataformas de préstamo digital
Proyecto: EPUB3 accesible validado
Auditoría de accesibilidad de un libro existente
"""),
("Metadatos, identificadores y descubribilidad", "Que los libros sean encontrables y trazables.", """
Qué son los metadatos y por qué importan
ISBN: estructura, asignación y errores
ISSN, DOI, ORCID y otros identificadores
ISNI, GTIN y códigos de barras
Clasificaciones temáticas: BISAC, Thema, CDU, Dewey
ONIX para libros
Registros MARC
BIBFRAME y datos enlazados
Dublin Core y esquemas simples
Palabras clave y categorías en tiendas
Sinopsis, texto de ventas y SEO
Metadatos para plataformas de autopublicación
Metadatos para librerías y distribuidores
Metadatos para bibliotecas
Calidad de metadatos y auditoría
Metadatos de accesibilidad y de derechos
Metadatos en EPUB y PDF
Datos de autoridad y control de nombres
Descubribilidad en buscadores y catálogos
Gestión de metadatos a escala
Proyecto: ficha de metadatos completa multicanal
Simulador: corregir un feed ONIX defectuoso
"""),
("Publicación científica y editorial académica", "Revistas, monografías y comunicación del conocimiento.", """
Ecosistema de la publicación científica
Tipos de revistas, libros y actas
Revisión por pares: modelos y ética
Acceso abierto: vías, licencias y políticas
Editorial universitaria y de investigación
Estructura de un artículo científico
Preparar un manuscrito para revisión
Cartas de respuesta a revisores
Gestión de revisiones y decisiones editoriales
Plataformas editoriales: OJS y otras
JATS XML: fundamentos
Flujo de producción con XML
Citas, referencias y gestores bibliográficos
Estilos de referencia y normalización
Figuras, tablas y datos suplementarios
Datos abiertos y reproducibilidad
Indexación: Scopus, Web of Science, DOAJ, SciELO, Redalyc
Indicadores bibliométricos y su crítica
Integridad: plagio, fabricación y revistas depredadoras
Retractaciones y correcciones
Derechos de autor y licencias Creative Commons en ciencia
Repositorios institucionales
Preprints y ciencia abierta
Libros académicos: propuesta, evaluación y producción
Edición de actas y volúmenes colectivos
Edición crítica y aparato filológico
Humanidades digitales y edición digital académica
Traducción científica
Comunicación científica y divulgación
Proyecto: dossier editorial de un artículo hasta su publicación
"""),
("Revistas y publicaciones seriadas", "Gestión de publicaciones periódicas.", """
Qué es una publicación seriada
Línea editorial y consejo editorial
Periodicidad, números y volúmenes
Convocatorias y calendarios
Gestión de colaboraciones y evaluación
Producción de un número
Diseño de revista
Revistas culturales y literarias
Newsletters y boletines
Fanzines y publicación independiente
Financiamiento, suscripciones y publicidad
Indexación y visibilidad de revistas
Archivo y preservación de números anteriores
Proyecto: plan editorial de una revista
"""),
("Bibliotecología, catalogación y preservación", "Organización y conservación del conocimiento.", """
Qué es una biblioteca y qué hace
Tipos de bibliotecas y repositorios
Sistemas de clasificación: Dewey y CDU
Encabezamientos de materia y tesauros
Catalogación descriptiva: RDA e ISBD
Registros MARC en la práctica
Control de autoridades
Catálogos en línea (OPAC) y descubrimiento
Colecciones: selección, desarrollo y expurgo
Préstamo, circulación y derechos de acceso
Bibliotecas digitales y repositorios
Depósito legal y bibliotecas nacionales
Indexación de libros: índices analíticos
Indexación automática y asistida
Archivística básica para editoriales
Preservación física: conservación y restauración
Preservación digital: formatos, migración y OAIS
Persistencia de enlaces y URN
Gestión de fondos editoriales históricos
Bibliotecas escolares y fomento lector
Bibliotecas y editoriales: compras y licencias
Ética bibliotecaria: censura y libre acceso
Proyecto: catalogar una colección pequeña
Simulador: auditoría de un catálogo
"""),
("Localización, traducción e internacionalización", "Llevar un libro a otros idiomas y mercados.", """
Traducción literaria: panorama y oficio
Traducir ficción
Traducir no ficción y textos técnicos
Revisión de traducción y cotejo
Traducción y derechos: licencias y contratos
Cómo vender derechos de traducción
Ferias internacionales de derechos
Localización de libros: más allá de traducir
Tipografía multilingüe y codificación Unicode
Escrituras de derecha a izquierda (RTL)
Escrituras CJK
Idiomas con alfabetos no latinos
Metadatos y precios internacionales
Subtitulado y adaptación cultural
Traducción asistida (TAO) y memorias de traducción
Traducción con IA: límites y revisión humana
Ética de la traducción: fidelidad y visibilidad del traductor
Mercados y territorios editoriales
Proyecto: dossier de localización
Simulador: lanzar un título en tres idiomas
"""),
("IA aplicada al ecosistema editorial", "Uso crítico y auditable de la inteligencia artificial.", """
IA y edición: panorama y vocabulario
IA asistida vs generada
Ideación con IA
Investigación con IA
Consistencia con IA
Análisis semántico con IA
Corrección asistida
Edición asistida
Alucinaciones y fact-checking
Traducción + revisión humana
Imagen y portada con IA
Voz sintética
Marketing con IA
Agentes editoriales
Pipeline multiagente + humano
Copyright, procedencia y privacidad
Políticas de plataformas sobre IA
Humano vs IA vs humano+IA
Auditoría de obra asistida
Sesgos y representación en modelos
Datos de entrenamiento y licencias
Detección de texto generado: límites
Evaluación y métricas de calidad editorial con IA
Seguridad y confidencialidad de manuscritos
Registro de procedencia de intervenciones
Proyecto humano+IA auditable
"""),
("Investigación y documentación", "Método para investigar, citar y documentar.", """
Preguntas de investigación
Tipos de fuente: primaria, secundaria, terciaria
Búsqueda en catálogos y bases de datos
Búsqueda avanzada y operadores
Archivos, hemerotecas y fuentes orales
Evaluación de fuentes
Gestión de notas y bibliografía
Zotero y gestores de referencias
Citas, paráfrasis y plagio
Verificación de datos y cifras
Documentación para novela histórica
Investigación para no ficción
Entrevistas como fuente
Derechos de uso de fuentes y archivos
Dossier de documentación
Trazabilidad: de la nota al texto final
Revisión sistemática y estado del arte
Proyecto: dossier de investigación para un libro
"""),
("Psicología del lector", "Cómo leen, deciden y se vinculan las personas con los libros.", """
Cognición de la lectura
Atención, memoria y comprensión
Emoción y empatía en la lectura
Motivación y hábito lector
Lectura infantil y desarrollo
Lectura adolescente
Lectura adulta y de por vida
Neurodiversidad y lectura
Decisión de compra: portada, título y sinopsis
Gustos, identidad y comunidad lectora
Lectura social: reseñas y recomendaciones
Fatiga y abandono de lectura
Lectura digital: atención y pantallas
Bibliotecas, escuela y mediación lectora
Investigación de lectores y encuestas
Perfil de lector: personas objetivo
Pruebas con lectores y grupos de enfoque
Proyecto: estudio de lector para un título
"""),
("Audiolibro y oralidad", "Producción, narración y distribución de audio.", """
Historia del audiolibro
Mercado y plataformas de audiolibros
Adaptar un texto para el oído
Narración: voz, interpretación y ritmo
Dirigir una narración
Guion de grabación y preparación del texto
Estudio, equipo y acústica
Grabación, edición y masterización
Estándares técnicos de entrega (ACX y otros)
Metadatos y archivos de audio
Podcast narrativo y ficción sonora
Radioteatro y dramatización
Voces sintéticas: ventajas, riesgos y ética
Derechos de audio y contratos con narradores
Costos y modelos de negocio
Accesibilidad en audio
Marketing de audiolibros
Proyecto: capítulo de audiolibro producido
"""),
("Propiedad intelectual y derechos", "Autoría, licencias y gestión de derechos.", """
Derecho de autor: principios
Derechos morales y patrimoniales
Obra, titularidad y obra por encargo
Plazos de protección y dominio público
Excepciones y límites: cita, parodia, educación
Contrato de edición: cláusulas
Cesión, licencia y reversión de derechos
Derechos subsidiarios: traducción, audio, adaptación
Derechos audiovisuales y derivados
Copyright, copyleft y Creative Commons
Registros de obra y depósito
Gestión colectiva y sociedades de autores
Permisos de imágenes, textos y música
Plagio, apropiación e inspiración
Marcas, títulos y nombres
Piratería y gestión de infracciones
Derechos y plataformas digitales
Derechos e inteligencia artificial
Protección de datos de autores y lectores
Derecho a la información, difamación y privacidad
Contratos modelo y negociación
Proyecto: matriz de derechos de un título
"""),
("La editorial como empresa", "Estrategia, finanzas y operación de una editorial.", """
Modelo de negocio editorial
Plan editorial y de catálogo
Selección de títulos y análisis de viabilidad
Costos de producción de un libro
Precio de venta y márgenes
Punto de equilibrio y tirada
Flujo de caja editorial
Anticipos y regalías: impacto financiero
Presupuesto anual
Gestión de inventario y devoluciones
Impuestos y obligaciones legales
Financiamiento y fondos concursables
Alianzas, coediciones y distribución
Contratación de freelancers y proveedores
Gestión de proyectos y equipos
Indicadores clave de una editorial (KPI)
Gobernanza y toma de decisiones
Riesgo editorial y reputación
Crisis: errores, retiradas y fe de erratas
Editorial independiente: casos y modelos
Emprender una microeditorial
Formación de equipos y cultura editorial
Plan de negocio editorial
Proyecto: plan de negocio de una editorial
"""),
("Dirección y gerencia editorial", "Liderar una editorial: estrategia, equipos, portafolio y gobierno.", """
El rol del gerente editorial: mandato y alcance
Estrategia editorial de tres a cinco años
Gestión de portafolio de títulos y colecciones
Comité editorial: diseño, reglas y decisiones
Gestión de presupuestos y control de gestión
Liderazgo de equipos editoriales
Contratación, onboarding y desarrollo de talento
Gestión de autores clave y relaciones de largo plazo
Negociación con autores, agentes y distribuidores
Gestión de proveedores: imprentas, diseño, traducción
Calendario maestro y gestión de capacidad
Gestión de riesgos editoriales y legales
Indicadores de gestión y tablero directivo
Transformación digital de la editorial
Gestión del cambio y comunicación interna
Gestión de crisis y reputación
Política de calidad editorial y procesos
Gobernanza de datos y metadatos en la organización
Alianzas, coediciones y fusiones
Sucesión, continuidad y gestión del conocimiento
Ética directiva y cumplimiento
Proyecto: plan de dirección editorial a 12 meses
"""),
("Cadena de suministro, distribución y ventas", "Cómo llega el libro al lector.", """
Cadena del libro: autor a lector
Distribuidores y mayoristas
Librerías: independientes, cadenas y online
Consignación, devolución y descuentos
Logística y almacenaje
Ventas directas y suscripciones
Ventas institucionales y compras públicas
Ferias del libro y eventos
Exportación e importación de libros
Ebooks y distribución digital
Comercio electrónico y marketplace
Precios fijos y políticas de descuento
Gestión de stock y reimpresiones
Datos de ventas: fuentes y uso
Trazabilidad y sostenibilidad logística
Proyecto: plan de distribución de un título
"""),
("Marketing del libro y comunidad", "Visibilidad, lanzamiento y relación con lectores.", """
Marketing editorial: principios
Público objetivo y posicionamiento
Título, subtítulo y portada como marketing
Sinopsis, solapas y textos de venta
Dossier de prensa y nota de prensa
Relaciones con medios y reseñistas
Lanzamiento: calendario y plan
Presentaciones y eventos
Ferias, festivales y circuitos literarios
Booktubers, bookstagram y booktok
Redes sociales para libros
Newsletter y marketing de correo
Sitio web y SEO
Publicidad paga: Amazon Ads, Meta y otras
Reseñas y prelectores (ARC)
Comunidad de lectores y clubes
Alianzas con librerías y bibliotecas
Premios y reconocimientos
Marketing de fondo y largo plazo
Marketing de no ficción y autoridad
Marketing de literatura infantil
Marketing de poesía y nichos
Merchandising y extensiones de marca
Ética del marketing: reseñas falsas y manipulación
Medición de campañas
Proyecto: plan de marketing de lanzamiento
"""),
("Historia del libro y de la edición", "Del manuscrito a la edición digital.", """
Orígenes: tablillas, rollos y papiros
Códice y libro manuscrito
Scriptoria, copistas y bibliotecas medievales
Papel y su difusión
Gutenberg y la imprenta de tipos móviles
Incunables y primeros impresores
Edición renacentista y Aldo Manuzio
Libro, Reforma y censura
Imprenta en América
Del siglo XVIII al XIX: prensa y alfabetización
Industrialización del libro
Edición moderna: colecciones y bolsillo
Editoriales latinoamericanas y chilenas: historia
Edición en el siglo XX: grandes casas
Libro de bolsillo y revolución del paperback
Edición independiente y contracultura
Edición digital y Kindle
Autopublicación y plataformas
Historia de la censura y del índice
Historia de las bibliotecas
Historia de los derechos de autor
Futuro del libro: escenarios
"""),
("Datos, analítica y economía editorial", "Decidir con evidencia.", """
Fuentes de datos editoriales
Indicadores de ventas y rotación
Análisis de mercado del libro
Estudios de lectura y hábitos
Panel de control editorial
Analítica de plataformas de autopublicación
Analítica web y de campañas
Hojas de cálculo para editores
Visualización de datos editoriales
Estadística básica para decisiones editoriales
Pronóstico de ventas y de tirada
Elasticidad de precios
Análisis de catálogo y portafolio
Economía de la industria del libro
Economía del autor
Economía de plataformas y algoritmos
Ética y privacidad de datos
Proyecto: informe de analítica de un catálogo
"""),
("Crítica y teoría literaria", "Herramientas para analizar y valorar obras.", """
Qué es la crítica literaria
Teoría literaria: panorama
Formalismo y estructuralismo
Narratología
Estilística y estilometría
Hermenéutica y recepción
Psicoanálisis y literatura
Crítica marxista y sociología de la literatura
Feminismo y estudios de género
Estudios poscoloniales
Ecocrítica
Literatura comparada
Intertextualidad y teoría del canon
Lingüística de corpus
Retórica, argumentación y falacias
Escribir una reseña
Escribir un ensayo crítico
Proyecto: lectura crítica de una obra con marco teórico
"""),
("Adaptación, transmedia y narrativa multiformato", "Del libro a otros medios y de otros medios al libro.", """
Adaptar no es copiar: fidelidad, transformación y medio
Del libro al cine: lenguaje audiovisual y núcleo dramático
Novela a largometraje: tratamiento, secuencias y guion
Libro a serie: biblia, piloto, episodios y temporadas
Libro a teatro: dramaturgia, actos, escena y espacio
Libro a musical, animación y formatos híbridos
Libro a cómic y novela gráfica
Libro a videojuego: narrativa interactiva y agencia
Libro a podcast y ficción sonora
Novelización: cine, serie, juego o podcast hacia libro
Transmedia: un universo, múltiples medios
Derechos audiovisuales, opción, adaptación y derivados
Industria y cargos de cine, TV, teatro y transmedia
Guion: formato, escena y diálogo
Storyboard y lenguaje visual
Adaptación y lengua: subtítulos y doblaje
Adaptar un clásico: dominio público y reescrituras
Pitch de adaptación, dossier, tratamiento y paquete
Simulador: adaptar una misma obra a tres medios
Proyecto: biblia transmedia de un universo
"""),
("Guion, dramaturgia y escritura audiovisual", "Escribir para cine, series, teatro, audio, cómic y videojuegos.", """
Lenguaje audiovisual para escritores
Formato de guion cinematográfico
Estructura del largometraje
Escena, secuencia y transiciones visuales
Diálogo cinematográfico y subtexto
Personaje y casting en el guion
Guion de cortometraje
Guion de series: biblia y arco de temporada
Sala de guionistas y trabajo colaborativo
Showrunner: rol y responsabilidades
Guion de animación
Guion documental
Guion publicitario y de contenido corporativo
Dramaturgia teatral: estructura y espacio
Dramaturgia para el hecho escénico contemporáneo
Guion radiofónico y audiodrama
Guion de podcast narrativo
Guion de cómic y novela gráfica
Diseño narrativo de videojuegos
Narrativa interactiva: ramificación, estados y agencia
Reescrituras, notas de producción y desarrollo
Registro y protección del guion
Pitch, logline y dossier de guion
Proyecto: guion de un cortometraje con carpeta de desarrollo
"""),
("Escena, pantalla y producción de obras", "Dirigir, actuar y producir obras escénicas, audiovisuales y sonoras.", """
Del texto a la puesta en escena
Dirección teatral: concepto, ensayo y montaje
Dirección de actores
Actuación para teatro: voz, cuerpo y texto
Actuación para cámara
Actuación de voz y doblaje
Lectura dramatizada y recital
Casting y audiciones
Dirección cinematográfica: decupaje y puesta en cámara
Dirección de fotografía y arte para adaptaciones
Montaje y postproducción
Música, sonido y diseño sonoro
Dirección de producción y plan de rodaje
Producción ejecutiva y financiamiento
Presupuestos audiovisuales y escénicos
Fondos concursables, coproducción e incentivos
Contratos de actores, directores y equipo técnico
Derechos musicales y de imagen en producción
Seguros, seguridad y gestión de riesgos en rodaje y escena
Producción de teatro: sala, gira y público
Producción de podcast y audiodrama
Producción de audiolibro dirigida
Festivales, mercados y distribución audiovisual
Plataformas de streaming y ventas de formato
Producción transmedia: coordinación de medios
Accesibilidad en escena y pantalla: subtítulos y audiodescripción
Ética en el set y la sala de ensayo
Proyecto: carpeta de producción de una adaptación
"""),
("Edición educativa, técnica y especializada", "Libros de texto, manuales y ediciones de nicho.", """
Edición educativa: currículo, aula y evaluación
Libros de texto: estructura y didáctica
Material para docentes y recursos digitales
Edición para lectura inicial y alfabetización
Edición técnica: manuales y documentación
Documentación de software y APIs
Edición jurídica y legislativa
Edición médica y sanitaria
Edición de libros de cocina y estilo de vida
Edición de arte, catálogos y exposiciones
Edición de libros de música y partituras
Edición de mapas, atlas y cartografía
Edición de diccionarios y obras de referencia
Edición de libros ilustrados y álbumes
Edición de libros para personas con discapacidad
Edición institucional y corporativa
Proyecto: manual técnico o texto educativo completo
"""),
("Ética, sostenibilidad y responsabilidad editorial", "Criterios para publicar bien.", """
Ética editorial: principios
Integridad académica y autoría
Representación, diversidad e inclusión
Sensibilidad cultural y lectores sensibles
Censura, autocensura y libertad de expresión
Conflictos de interés
Transparencia y trato con autores
Transparencia en el uso de IA
Sostenibilidad ambiental del libro
Condiciones laborales en la cadena editorial
Bibliodiversidad y pluralidad editorial
Lenguas minoritarias y pueblos originarios en edición
Gestión de errores y rectificación pública
Política institucional de ética editorial
"""),
("Evaluación, portafolio y simuladores", "Cómo demostrar y medir competencias.", """
Evaluación por competencias L0–L10
Rúbricas de evidencia
Portafolio profesional del editor
Portafolio profesional del escritor
Autoevaluación y coevaluación
Registro de errores y mejora continua
Simulador: dirigir una editorial por un año
Simulador: crisis editorial
Simulador: manuscrito problemático
Simulador: lanzamiento de un libro
Auditoría de proyecto editorial
Certificación interna de competencias
"""),
("Carrera, innovación y proyecto final", "Integrar todo y proyectarse profesionalmente.", """
Mapa de carreras del sector del libro
Elegir una ruta de especialización
Currículum, portafolio y presencia profesional
Búsqueda de trabajo y freelance en edición
Redes profesionales y comunidades
Formación continua y certificaciones
Tendencias: lectura, tecnología y mercados
Nuevos formatos: suscripción, serialización, audio, interactivo
Innovación editorial y experimentación
Emprendimiento editorial
Liderazgo y gestión de equipos
Capstone: planificación del proyecto
Capstone: manuscrito, versiones y fuentes
Capstone: informe editorial y corrección
Capstone: cubierta, interior, EPUB y PDF de impresión
Capstone: metadatos, ISBN modelado y costos
Capstone: contrato modelo, plan multicanal y marketing
Capstone: accesibilidad, declaración de IA y derechos
Capstone: analítica, preservación y presentación final
"""),
]
