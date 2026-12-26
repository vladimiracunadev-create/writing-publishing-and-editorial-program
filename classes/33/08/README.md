<div align="center">

# 📗 Clase 33.08 — Zotero y gestores de referencias

**Bloque 33 · Investigación y documentación · clase 8 de 18**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 33.07](../../33/07/README.md) · [📘 Bloque 33](../../../partes/33-investigacion-y-documentacion.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 33.09 →](../../33/09/README.md)**

[⏮ Bloque 32](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md) · [Bloque 34 ⏭](../../../partes/34-psicologia-del-lector.md)

</div>

---

**Roles que más usan esta parte:** [Escritor/a de no ficción y ensayista](../../../roles/escritor-no-ficcion-ensayista.md) · [Periodista y cronista](../../../roles/periodista-cronista.md) · [Divulgador/a científico](../../../roles/divulgador-cientifico.md) · [Editor/a académico y científico](../../../roles/editor-academico-cientifico.md)

## Antes de empezar

Vienes de Gestión de notas y bibliografía, donde aprendiste a hacer fichas con código, a separar cita, paráfrasis y comentario y a anotar localizadores. Todo aquello puede hacerse con una tabla. Un gestor de referencias automatiza parte del trabajo, pero no el juicio. Si no entendiste para qué sirve cada dato, el programa solo hará más rápido el desorden.

El caso conductor es el de Diego Montes, personaje inventado, que escribe un ensayo sobre las bibliotecas rurales. Ha importado sesenta referencias con un clic desde páginas y catálogos. Al pedir la bibliografía, aparece una autora con el nombre al revés, dos veces el mismo libro, un título en mayúsculas y un artículo que dice ser de una revista que no existe. Diego pensó que el programa lo comprobaba.

Vas a producir una biblioteca de referencias con veinte entradas revisadas, etiquetadas y exportadas en un estilo de cita elegido, más un breve `registro-gestor.md` con los errores que corregiste.

## Resultados de aprendizaje

Al terminar podrás:

1. Explicar qué hace un gestor de referencias y qué no hace.
2. Capturar referencias por varias vías y saber cuál es más fiable.
3. Revisar y corregir metadatos contra el documento.
4. Organizar con colecciones, etiquetas, notas y adjuntos.
5. Insertar citas en un procesador y cambiar de estilo sin reescribir.
6. Detectar y fusionar duplicados sin perder datos.
7. Exportar y respaldar tu biblioteca en un formato que puedas reutilizar.

## Por qué importa

La bibliografía es la parte del libro que más sufre con las prisas. Puntuación desigual, fechas que no cuadran, apellidos al revés: cualquier lector informado lo nota y deduce que el resto quizá se hizo igual. Un gestor permite que los datos se escriban una vez y se presenten como exija cada editorial. Y si el estilo cambia al final, no hay que rehacer cien notas a mano.

El riesgo contrario es la confianza ciega. Los metadatos automáticos vienen de páginas, catálogos y archivos de calidad muy distinta. Un error importado se multiplica en cada cita que generes.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Captura | El programa extrae datos de una página o identificador | Ahorra tecleo, no verifica |
| Revisión | Comparar con el documento | Evita propagar errores |
| Estilo | Un archivo de reglas presenta los datos | Cambiar de norma sin reescribir |
| Organización | Colecciones y etiquetas | Recuperar por proyecto o tema |
| Exportación | Formatos estándar | No quedar atrapado en un programa |

## La idea, paso a paso

### Qué es un gestor de referencias

Un **gestor de referencias** es un programa que guarda los datos de tus fuentes como registros estructurados (autor, título, fecha, etc.), permite adjuntar archivos y notas, y genera citas y bibliografías en distintos estilos, a menudo conectándose con tu procesador de textos. Zotero es uno de ellos, de código abierto; existen otros con funciones parecidas y condiciones distintas.

Lo esencial es la separación entre **datos** y **presentación**. Tú guardas que el libro es de 2019 y de tal editorial. Que aparezca como (Apellido, 2019) o como nota al pie con la editorial entre paréntesis lo decide el estilo. Por eso, si el dato está bien y el estilo cambia, no hay que tocar el dato.

### Qué no hace

No decide si una fuente es fiable. No sabe si el libro que importaste es la edición que leíste. No comprueba que la cita diga lo que dice la fuente. No protege del plagio: puedes insertar una referencia correcta bajo una frase copiada sin comillas. Y no escribe tus notas ni piensa por ti. Es un archivo muy bien ordenado.

### Instalar y configurar

Las instrucciones de instalación y las funciones cambian; consulta la documentación oficial vigente. En líneas generales necesitarás el programa, un complemento para el navegador que capture referencias y, si vas a citar mientras escribes, el complemento para tu procesador. La guía de inicio de Zotero describe el conector del navegador, los elementos con notas, archivos y enlaces, las colecciones y etiquetas, los complementos para Word, LibreOffice y Google Docs, y la sincronización.

Antes de cargar datos importantes, haz una prueba con tres referencias: captura, corrige, cita en un documento vacío y exporta. Así descubres problemas cuando aún son pequeños.

### Cuatro vías de captura

**Desde una página de catálogo o artículo**, con el botón del conector. Suele ser la más cómoda; la calidad depende de cómo la página declare sus datos.

**Por identificador**: escribir un ISBN, un DOI, un identificador de PubMed o de arXiv. Según la documentación oficial, Zotero obtiene los datos de catálogos y registros como la Biblioteca del Congreso, WorldCat, CrossRef y PubMed. Es precisa para identificar el objeto, aunque los datos del registro pueden tener errores.

**Desde un archivo PDF**: se añade el documento y el programa intenta recuperar los metadatos. Funciona bien con muchos artículos académicos y peor con informes, documentos escaneados y libros antiguos.

**A mano**: crear el elemento y escribir los campos. La documentación recomienda recurrir a ello solo cuando la fuente no está disponible en línea, pero a veces es lo correcto, por ejemplo para un documento de archivo o una entrevista.

### Revisar: el paso que no se salta

Tras cada captura, compara con el documento: tipo de elemento (libro, capítulo, artículo, web, documento), autores en el orden y la forma correctos, título exacto, mayúsculas, fecha, editorial y lugar, volumen, número y páginas, identificadores y dirección con fecha de consulta.

La documentación de Zotero advierte de errores habituales: nombres de revista incorrectos, autores ausentes o mal ordenados, nombres en mayúsculas. Y recomienda guardar los títulos con mayúscula solo inicial (sentence case) para que el estilo los transforme si hace falta.

![Secuencia de cinco pasos: capturar, revisar, organizar, citar en el texto y exportar la bibliografía](../../../assets/diagramas/clases/33-08-1.svg)

El flujo muestra la vida de una referencia. Sostiene que la revisión va entre la captura y el uso, no al final, cuando ya se ha citado cuarenta veces. Deja de valer si se entiende como un recorrido de una sola vez: cada vez que consultas el documento puedes corregir un dato, y el cambio se refleja en las citas.

### Tipos de elemento

El tipo determina qué campos existen y cómo se cita. Un capítulo de libro colectivo no es un libro: necesita autor del capítulo, título del capítulo, título del libro, editores y páginas. Un artículo de periódico no es un artículo de revista. Una tesis, un informe, una norma, una entrevista, una fotografía tienen sus propios campos. Si el programa puso el tipo equivocado, cámbialo y vuelve a revisar, porque algunos campos pueden quedar vacíos.

### Autores e instituciones

Separa nombre y apellidos en sus campos. En los nombres hispanos con dos apellidos, ambos van en el campo de apellidos; no dejes uno en el nombre. Para instituciones como autoras, usa el campo de un solo nombre, para que no se inviertan las palabras. Conserva las grafías que use el documento y anota variantes en una nota si afectan a la búsqueda.

### Fechas y ediciones

Anota la fecha del ejemplar que consultaste. Si citas una reedición, puedes necesitar además el año original, según el estilo. Para páginas web, anota fecha de publicación o revisión si la hay y siempre la de consulta. No inventes: si no hay fecha, el estilo tiene una manera de decirlo.

### Colecciones, etiquetas y notas

Las **colecciones** son como carpetas por proyecto o capítulo; en Zotero un mismo elemento puede estar en varias sin duplicarse. Las **etiquetas** describen temas o estados: «verificada», «pendiente», «sin ver». Las **notas** de cada elemento sirven para la evaluación, el código de la fuente y las citas con página. No conviertas las etiquetas en un segundo índice de cientos de términos: con pocas y bien definidas basta.

Haz que el código de fuente de tus notas coincida con algo del gestor (una etiqueta o el campo extra), para que la referencia y la nota se encuentren mutuamente.

### Adjuntos

Puedes guardar el PDF o una captura de la página junto a la referencia. Cuida los derechos: guardar para tu estudio es distinto de compartir. Las bibliotecas de grupo y la sincronización pueden poner archivos en servidores; revisa las condiciones, el espacio disponible y quién ve los datos. No subas grabaciones ni documentos confidenciales a una biblioteca compartida sin permiso.

### Duplicados

Capturar la misma obra dos veces es común. Zotero marca posibles duplicados comparando título, DOI e ISBN y, si no basta, año y autor, y permite fusionarlos conservando colecciones y etiquetas. La fusión no es automática a ciegas: elige qué versión de cada campo es la correcta. Dos ediciones distintas de un libro no son duplicados aunque se parezcan.

### Citar mientras escribes

El complemento del procesador inserta una cita vinculada al registro. Añade el localizador (la página) en la ventana de inserción, no a mano en el texto, para que el estilo lo formatee. Si editas a mano el texto de una cita vinculada, el programa puede sobrescribirlo al actualizar. Para cambiar la redacción, usa las opciones de prefijo y sufijo.

La bibliografía se genera al final del documento y se actualiza. Antes de entregar, haz una copia del documento y desvincula las citas si la editorial lo pide, conservando siempre la versión con vínculos.

### Elegir un estilo

Un **estilo de cita** es un conjunto de reglas. Los hay de autor y año, de notas y bibliografía y numéricos. La elección depende de la disciplina, del público y de la editorial. Zotero usa un lenguaje de estilos abierto (CSL) y su guía de inicio habla de miles de estilos para revistas y editoriales, además de los grandes manuales. Verifica que el archivo de estilo que uses corresponda a la edición vigente del manual que te piden.

![Comparación entre los datos guardados en el gestor y el estilo que los presenta en la cita o bibliografía](../../../assets/diagramas/clases/33-08-2.svg)

La comparación separa los datos del estilo. Sostiene que una corrección de dato beneficia a todos los estilos y que cambiar de estilo no corrige un dato. Deja de valer en casos límite en los que un estilo exige información que no guardaste, como el año original o el número de la edición; entonces vuelve al documento.

### Exportar y no quedar atrapado

Exporta tu biblioteca periódicamente en formatos de intercambio como BibTeX, RIS o CSL JSON; Zotero documenta que puede importar estos y otros. Guarda una copia con los adjuntos si la función lo permite. Comprueba de vez en cuando que la copia se abre en un programa vacío. Las condiciones y funciones de cualquier gestor cambian; tus datos deben sobrevivir a la herramienta.

### Cuando no quieres un programa

Para un libro con quince referencias, una tabla basta. Un gestor compensa cuando hay muchas, se reutilizan en varios proyectos o cambiará el estilo. Elegir no usarlo es legítimo si mantienes el mismo control: ficha, código, localizador y revisión.

![Cuatro cuadrantes que cruzan la calidad de la fuente de metadatos con el peso de la referencia para decidir cuánto revisarla](../../../assets/diagramas/clases/33-08-3.svg)

La matriz calibra la revisión. Sostiene que la exigencia sube cuando el origen de los metadatos es dudoso y la referencia importa. Deja de valer si se usa para dejar sin revisar las referencias «de poco peso»: el lector no distingue, y un error en cualquiera resta confianza.

### Citas de fuentes que el programa no conoce

Entrevistas, documentos de archivo, correos y materiales propios exigen crear el elemento a mano y decidir qué campos usar. Escribe la descripción, la persona, la fecha, el archivo y la signatura en los campos que más se acerquen y completa en la nota lo que no quepa. Prueba cómo queda en el estilo elegido antes de usarlo veinte veces.

### Anatomía de un registro

Conviene mirar un registro por dentro una vez. Tiene un **tipo** que decide los campos; unos **creadores** con funciones (autor, editor, traductor, ilustrador); un **título** y a veces un título de contenedor (el libro que contiene el capítulo, la revista que contiene el artículo); datos de **publicación** (lugar, editorial, año, volumen, número, páginas); **identificadores**; **acceso** (dirección, fecha de consulta, biblioteca y signatura); y campos libres para notas y condiciones.

La función del creador importa mucho. Si pones a un traductor como autor, la cita atribuirá la obra a quien la tradujo. Si omites al editor de un volumen colectivo, el lector no podrá hallarlo. Antes de aceptar un registro, pregunta de cada nombre qué hizo en esa obra y comprueba que la función coincide con la portada.

### El capítulo dentro del libro

El caso que más errores produce es el capítulo de un libro colectivo. La parte que leíste la firma una persona y el volumen lo dirige otra. El registro correcto es de tipo capítulo: autor del capítulo, título del capítulo, título del libro, editores, páginas, editorial y año. Si capturas el libro entero y citas el capítulo, la referencia dirá que lo escribieron los editores.

Cuando cites varios capítulos del mismo volumen, cada uno tiene su registro, con los datos del libro repetidos. Revisa que sean idénticos entre sí, porque una coma distinta en el título del volumen hará que la bibliografía muestre dos libros donde hay uno.

### Documentos institucionales y normas

Los informes, normas y documentos de organismos tienen autores colectivos, números de identificación y versiones. Anota el número o código del documento, la versión o fecha y la institución responsable. Si el organismo publica una versión nueva, la anterior sigue siendo la que citaste: no sustituyas el registro, crea otro y marca cuál usaste. Una afirmación apoyada en una versión antigua puede haber dejado de ser válida, y solo si sabes qué versión era podrás comprobarlo.

### Obras antiguas y ediciones modernas

Para una obra clásica leída en una edición reciente, lo que consultaste es la edición moderna. Algunos estilos permiten indicar además el año original. Anota los dos datos aunque hoy no los necesites. Así el lector sabe qué texto viste y cuándo fue escrito. Si el texto difiere entre ediciones, dilo en una nota; no presentes las palabras de una edición modernizada como si fueran las del autor.

### Contrastar con la portada y la página de créditos

El mejor árbitro de un registro es el documento mismo: la portada dice título, subtítulo y autor como los quiso presentar la editorial; la página de créditos dice año, edición, lugar, editorial e ISBN. Fotografía ambas cuando tengas el libro en la mano, con el permiso que corresponda, y guárdalas como adjunto. Semanas después, cuando surja una duda sobre una fecha, no tendrás que volver a la biblioteca.

Desconfía de las diferencias entre portada y cubierta, porque las cubiertas simplifican títulos y omiten subtítulos. Manda la portada interior.

### Trabajo compartido

Las bibliotecas de grupo permiten que varias personas añadan y editen. Antes de usarla, acordad quién revisa las entradas nuevas y con qué etiqueta se marcan las verificadas. Sin una norma, cada uno añadirá lo suyo y la biblioteca acumulará duplicados y campos inconsistentes. La documentación de detección de duplicados indica que la búsqueda automática se hace dentro de una sola biblioteca, de modo que entre la tuya y la de grupo puede haber repeticiones que no verás solo.

### Cuando importas una lista entera

Importar un archivo de referencias de otra persona es tentador y arriesgado. Sus errores pasan a ser tuyos y, además, tú no has leído esas obras. Importa a una colección separada, etiquétala como «ajena, sin ver» y traslada una a una las que consultes. Nunca generes la bibliografía de tu libro desde esa colección sin revisión.

Lo mismo vale para las bibliografías que ofrecen algunas webs y asistentes. Antes de dar por bueno un título, verifica que existe en un catálogo y que sus datos coinciden. Las referencias inventadas tienen un aspecto impecable y suelen mezclar autores reales con títulos que no escribieron.

### Publicaciones retiradas y corregidas

Algunas publicaciones se retiran o se corrigen tras su aparición. Varios gestores y bases lo señalan, pero no todos ni siempre. Para las fuentes que sostienen afirmaciones centrales, busca antes de entregar si hay corrección o retirada en la página de la revista o del editor y anota la fecha de la comprobación en el registro. Citar un trabajo retirado sin advertirlo es un error que un lector especializado detecta enseguida.

### Flujo de trabajo semanal

Reserva un rato fijo para el mantenimiento. Completa los registros marcados como pendientes, fusiona duplicados, revisa la colección de «sin ver» y decide qué hacer con cada elemento, y exporta la copia. Son veinte o treinta minutos que evitan una semana de limpieza al final, cuando la prisa hace que se acepten datos sin comprobar.

Un truco útil: antes de cerrar cada sesión de lectura, abre el registro de lo leído y añade dos líneas de evaluación en sus notas. Es el momento en que mejor recuerdas qué valía y qué no.

### El gestor y el estilo de la editorial

Las editoriales suelen tener normas propias de cita: orden de elementos, uso de cursivas, abreviaturas, tratamiento de direcciones web. Pídelas antes de elegir estilo. Compara tres referencias de tipos distintos generadas por el programa con los ejemplos de la norma. Si difieren, decide si adaptas el estilo, si haces un ajuste final a mano en una copia sin vínculos o si acuerdas con la editorial una excepción. Deja escrito lo decidido para que la próxima edición no empiece de cero.

### Qué datos pedir a una persona

Cuando la fuente es una entrevista, un correo o una fotografía cedida, los datos no vienen de un catálogo: los tienes que pedir. Nombre tal como quiere figurar, fecha, lugar o medio, soporte, condiciones de uso y persona que conserva el material. Anota en el registro qué consintió y qué no. Sin ese dato, meses después no sabrás si puedes citarla con nombre.

Para una fotografía cedida, además del titular, pide el título o la descripción, la fecha aproximada y, si la sabe, quién la hizo. La persona que la conserva no siempre es quien tiene derecho a autorizar su publicación. Esa distinción se desarrolla en la clase sobre derechos de uso.

### Las direcciones web y el enlace que desaparece

Una referencia en línea necesita dirección y fecha de consulta, pero las direcciones cambian. Prefiere identificadores persistentes como el DOI cuando existan, porque apuntan al objeto y no a una ubicación concreta. Para lo demás, guarda una captura o copia en el propio registro cuando sea lícito y comprueba antes de entregar que los enlaces siguen abriendo lo que abriste. Un enlace roto no invalida tu consulta, pero deja al lector sin modo de comprobarla.

Si el enlace lleva parámetros de seguimiento o una sesión personal, límpialo: deja la dirección que otra persona pueda abrir. Verifica que al quitar parámetros siga llevando al mismo documento.

### Sincronizar, compartir y privacidad

La sincronización es cómoda para trabajar en dos aparatos, pero implica que datos y quizá archivos se guardan en servidores de terceros. Antes de activarla, pregunta qué hay en tu biblioteca: notas con nombres de testigos, copias de documentos restringidos, fotografías privadas. Puedes dejar esos adjuntos fuera de la sincronización o guardarlos aparte y enlazarlos. Las opciones disponibles varían, así que consulta la documentación vigente.

Si entregas tu biblioteca a la editorial o a un colaborador, revisa antes las notas. Las anotaciones personales, con dudas o juicios sobre personas, no deberían viajar sin que lo decidas.

### Comprobar la bibliografía impresa

Antes de entregar el manuscrito, imprime o visualiza la bibliografía entera y léela de principio a fin como si no fuera tuya. Busca repeticiones, mayúsculas sueltas, fechas imposibles, apellidos duplicados, lugares de edición faltantes y direcciones que se cortan mal. Comprueba que cada obra citada en el texto está en la lista y que la lista no incluye obras que no se citan, salvo que hayas decidido ofrecer una bibliografía de consulta.

Pide a otra persona que escoja cinco referencias al azar y las localice con los datos impresos. Si no lo logra en pocos minutos, falta información, y es preferible saberlo antes de que lo descubra un lector.

### Qué guardar sobre cómo llegaste a la fuente

Los datos bibliográficos dicen qué es la obra; también conviene saber cómo la encontraste y dónde la viste. Un campo de nota con la consulta, la biblioteca o la web de origen y la fecha te permite repetir el camino y explica por qué un registro es como es. Si el dato vino de una reproducción digital con defectos, anótalo, para no atribuir al autor lo que puede ser un error de la copia.

Esta información no suele aparecer en la bibliografía publicada, pero alimenta el dossier de documentación y la trazabilidad, que se tratan en las últimas clases del bloque.

### Límites de la automatización

Cada mejora de los programas reduce el tecleo y puede aumentar la sensación de que todo está hecho. Los sistemas que extraen datos de un PDF o proponen referencias a partir de un texto son útiles como borrador. El dato que importa es el que tú has visto en el documento. Si una herramienta propone una referencia que no puedes abrir, no entra. Y si el programa cambió automáticamente una fecha o un nombre al actualizar un registro, revisa el cambio antes de aceptarlo.

### Una prueba de salud de la biblioteca

Cada cierto tiempo, hazte cinco preguntas sobre tu biblioteca. ¿Cuántas entradas no tienen fecha? ¿Cuántas carecen de autor o institución? ¿Cuántas están sin verificar? ¿Cuántas tienen el tipo «documento» o «página web» siendo otra cosa? ¿Cuándo hiciste la última exportación y la abriste? Las respuestas se obtienen ordenando columnas, y en pocos minutos revelan dónde está el trabajo pendiente.

No persigas la perfección absoluta en entradas que nunca usarás. Sí en las que sostienen el libro. Un criterio escrito, por ejemplo «toda referencia citada tiene autor, fecha, tipo correcto y localizador», convierte la revisión en algo que se puede comprobar, no en un sentimiento de que todo está más o menos bien.

### Cuándo conviene crear la ficha desde el documento

A veces corregir un registro importado cuesta más que hacerlo desde cero. Si más de dos campos están mal, el tipo es erróneo o el registro mezcla datos de dos obras, borra y crea uno nuevo con el documento delante. Arrastrar un registro dañado deja restos que reaparecen en la bibliografía, como un lugar de publicación que pertenece a otra edición o un autor de más.

Antes de borrar, comprueba que no está vinculado a citas en tu documento; si lo está, edita el registro en lugar de eliminarlo para no romper los vínculos.

### Cambiar de herramienta sin perder el trabajo

Puede que dentro de unos años uses otro programa o que tu editorial pida otro formato. Haz de vez en cuando una exportación de tu biblioteca a un formato de intercambio común y comprueba que se abre en otra herramienta o, al menos, en un editor de texto. Revisa qué se conserva: los datos básicos suelen viajar mejor que las notas, las etiquetas o los adjuntos. Guarda los adjuntos con nombres reconocibles para que no dependan del programa. Si descubres que algo se pierde, decide ahora cómo conservarlo, cuando todavía tienes tiempo y memoria para reconstruirlo.

También conviene anotar, en un documento aparte y breve, las convenciones que has usado: qué significan tus colecciones y etiquetas, qué estilo de cita elegiste y por qué, y qué campos rellenas de forma especial. Quien herede la biblioteca, o tú mismo más adelante, sabrá interpretarla sin adivinar. Esa media página vale más que cualquier función avanzada.

## Ejemplo guiado

Diego arregla su biblioteca. Todo es inventado.

**Paso 1.** Ordena por título y encuentra dos entradas de «Bibliotecas en el campo». Una es la edición de 2004 y otra la de 2012 revisada: no son duplicados. Las deja ambas, con la edición en su campo.

**Paso 2.** Busca autores con nombre y apellidos cambiados: «Gil, María del Carmen» aparece como «Carmen, María del Gil». Corrige.

**Paso 3.** Un artículo atribuido a la «Revista de Estudios Rurales Avanzados» no aparece en ningún catálogo. La referencia venía de una web de terceros. Va a la etiqueta «sin verificar» y no la cita hasta verla.

**Paso 4.** Un informe importado como «página web» es un informe de una institución. Cambia el tipo y añade número de informe y año.

**Paso 5.** Elige un estilo de notas porque su editorial lo pide. Inserta tres citas con página. Cambia después a autor y año en una copia para comprobar que no se rompe nada.

| Entrada | Error detectado | Corrección | Cómo se comprobó |
| --- | --- | --- | --- |
| R04 | Autora invertida | Nombre y apellidos en sus campos | Portada del libro |
| R11 | Título en mayúsculas | Mayúscula solo inicial | Portada y catálogo |
| R17 | Tipo equivocado | Informe en lugar de web | Cabecera del documento |
| R23 | Revista inexistente | Etiqueta «sin verificar» | Catálogos consultados |
| R31 y R32 | Misma edición duplicada | Fusión con datos de la portada | Comparación de páginas |

Antes, la bibliografía tenía 60 entradas; después, 54, con seis retiradas o marcadas. Es más corta y mucho más fiable.

**Qué aprende Diego de sus errores.** Los agrupa por origen: casi todos los de nombres vinieron de una misma web de terceros; los de fecha, de registros de librerías; los de tipo, de documentos PDF. Decide que desde esa web no capturará más y que todo PDF institucional se revisará campo por campo. Anota la regla al principio de `registro-gestor.md`. La siguiente tanda de veinte referencias tiene tres errores en lugar de once.

**La comprobación final.** Antes de exportar, pide a una compañera que localice cinco entradas con los datos de la bibliografía. Encuentra cuatro enseguida; la quinta carece de lugar de edición y la biblioteca. Diego completa el registro y vuelve a generar la lista. No la corrige a mano en el documento, para que la próxima actualización no deshaga el arreglo.

Un segundo caso: una autora importa un libro antiguo por identificador y el programa le devuelve la fecha de una reimpresión moderna. La cita diría que escribió en un año en que ya había muerto. Comparando con la portada de su ejemplar, anota la edición consultada y el año original en el campo correspondiente.

## Práctica

**Materiales:** un gestor de referencias (o una tabla), veinte fuentes, el documento donde vayas a citar y los originales o copias; dos a tres horas.

**Paso 1 (20 minutos).** Instala y prueba con tres referencias de tipos distintos.

**Paso 2 (40 minutos).** Captura diecisiete más por al menos tres vías distintas.

**Paso 3 (40 minutos).** Revisa cada una contra su documento y anota los errores en `registro-gestor.md`.

**Paso 4 (20 minutos).** Crea dos colecciones y cuatro etiquetas y aplica.

**Paso 5 (20 minutos).** Fusiona duplicados y marca las no verificadas.

**Paso 6 (30 minutos).** Cita cinco en un documento, genera bibliografía en el estilo elegido, exporta en un formato abierto y ábrelo en otro lugar.

**Qué mirar al terminar.** Compara la bibliografía generada con dos o tres ejemplos de la norma que pide tu editorial. Si algo difiere, decide si el problema está en el dato, en el tipo de elemento o en el estilo, y corrige donde corresponda. Anota cuál fue el origen; la próxima vez lo encontrarás antes.

**Entregables:** archivo exportado de la biblioteca, documento con citas y bibliografía, y `registro-gestor.md`.

## Ejercicios

**Ejercicio 1.** Clasifica cinco fuentes en su tipo de elemento. Criterio: justificas el capítulo frente al libro y el informe frente a la web. Pista: mira quién firma la parte que usas.

**Ejercicio 2.** Captura el mismo libro por identificador y desde un catálogo y compara. Criterio: anotas diferencias y decides cuál es correcta con la portada.

**Ejercicio 3.** Corrige un nombre institucional mal invertido. Criterio: la cita generada ya no lo parte.

**Ejercicio 4.** Cambia el estilo en una copia del documento. Criterio: dices qué cambió y qué dato faltaba. Solución: suele faltar edición o año original.

**Ejercicio 5.** Exporta y vuelve a importar en una biblioteca vacía. Criterio: enumeras qué se conservó y qué no.

**Ejercicio 6.** Redacta las reglas de etiquetas de tu proyecto en cinco líneas. Criterio: cada etiqueta tiene una definición única.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Bibliografía con mayúsculas raras | Títulos importados sin revisar | Mayúscula inicial y revisión |
| Autora invertida | Campo único o mal separado | Separar nombre y apellidos |
| Mismo libro dos veces | Captura repetida | Fusionar, sin unir ediciones distintas |
| Página pegada a mano | Cita no vinculada | Usar el campo de localizador |
| Cambios que se sobrescriben | Edición manual del campo | Usar prefijo y sufijo |
| Biblioteca perdida | Sin copia | Exportación periódica |

El más serio es citar lo que se importó y no se vio. El gestor vuelve verosímil cualquier referencia: con formato perfecto, una obra inexistente parece real. La etiqueta «sin verificar» y la regla de no citar lo no visto lo evitan.

El segundo es confiar en que el estilo seleccionado es exactamente el que pide la editorial. Lee sus normas y compara dos o tres referencias generadas antes de dar por buena la bibliografía entera.

## Autoevaluación

1. ¿Qué diferencia hay entre datos y estilo?

<details><summary>Respuesta</summary>

Los datos describen la fuente y se corrigen una vez; el estilo define cómo se muestran en citas y bibliografía y se puede cambiar.

</details>

2. ¿Por qué revisar tras importar?

<details><summary>Respuesta</summary>

Los metadatos pueden venir incompletos o erróneos y el programa no los comprueba.

</details>

3. ¿Qué vías de captura existen?

<details><summary>Respuesta</summary>

Desde la página con el conector, por identificador, desde un PDF y a mano.

</details>

4. ¿Cuándo dos entradas parecidas no son duplicados?

<details><summary>Respuesta</summary>

Cuando son ediciones, traducciones o formatos distintos.

</details>

5. ¿Dónde pones la página de una cita?

<details><summary>Respuesta</summary>

En el campo de localizador al insertarla, para que el estilo la formatee.

</details>

6. ¿Para qué exportar en formatos abiertos?

<details><summary>Respuesta</summary>

Para conservar los datos aunque cambie o desaparezca la herramienta.

</details>

7. ¿Cómo tratas un documento de archivo?

<details><summary>Respuesta</summary>

Creando el elemento a mano con descripción, fecha, archivo y signatura, y probando cómo sale en el estilo.

</details>

8. ¿Qué no puede hacer un gestor?

<details><summary>Respuesta</summary>

Evaluar la fiabilidad, comprobar que la cita es fiel ni evitar el plagio.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Gestor de referencias | reference manager | Programa que guarda fuentes y genera citas |
| Metadatos | metadata | Datos que describen un documento |
| Estilo de cita | citation style | Reglas para presentar citas y bibliografía |
| Identificador | identifier | Código como ISBN o DOI que señala un objeto |
| Colección | collection | Agrupación de referencias en el gestor |
| Etiqueta | tag | Palabra que marca tema o estado |
| Duplicado | duplicate | Dos entradas del mismo documento |
| Exportación | export | Guardar los datos en un formato reutilizable |

## Evidencia y criterio de aceptación

Entrega la biblioteca exportada con veinte entradas revisadas y etiquetadas, el documento con citas en un estilo elegido y el `registro-gestor.md`.

Lista de verificación:

- Cada entrada se cotejó con el documento o se marca como no verificada.
- Los tipos de elemento son correctos.
- Las etiquetas tienen definición.
- La bibliografía se genera sin editarla a mano.
- Existe una exportación en formato abierto.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Importaciones sin revisar ni estilo. |
| Suficiente | Veinte entradas revisadas, etiquetadas y exportadas. |
| Sólido | Además, registro de errores, duplicados resueltos y prueba de cambio de estilo. |

## Límites

Las funciones, los precios, el espacio de sincronización y las condiciones de Zotero y de otros programas cambian; verifica su vigencia en la documentación oficial. Los manuales de estilo tienen ediciones distintas. Los libros, revistas y personas del caso son inventados.

No compartas bibliotecas que contengan datos personales o copias sin permiso; los derechos y la privacidad dependen de la ley aplicable y esto no es asesoría legal. Las funciones de inteligencia artificial que proponen referencias pueden inventarlas; declara su uso y verifica cada una. Si publicas bibliografías en formato digital, comprueba que sean legibles con lector de pantalla y que los enlaces tengan texto comprensible.

### Preguntas frecuentes

**¿Se puede empezar con un gestor a mitad del libro?** Sí. Migra primero las referencias que ya has citado, revisándolas, y después el resto cuando las uses.

**¿Qué hago si el estilo de mi editorial no existe en el programa?** Usa el más cercano y ajusta al final, o pide a alguien que adapte el archivo de estilo. Anota la diferencia.

**¿Sirve para libros impresos antiguos?** Sí, con entrada manual cuidadosa y añadiendo en una nota la biblioteca y la signatura del ejemplar.

**¿Cuánto debo revisar si tengo cientos de referencias?** Prioriza por uso: primero las citadas en el manuscrito, luego las que sostienen afirmaciones centrales y por último el resto. Lo que no hayas revisado y no cites puede quedarse fuera del libro sin culpa.

**¿Y si dos personas usan programas distintos?** Acordad un formato de intercambio, por ejemplo RIS o BibTeX, y una sola biblioteca de referencia que sea la que manda. Las copias deben ser de consulta, no de edición.

## Fuentes

- Zotero, documentación: guía de inicio. Qué respalda: capturas con el conector, adjuntos, colecciones, etiquetas, estilos CSL y complementos para procesadores. (oficial, consultada el 2026-12-26) https://www.zotero.org/support/quick_start_guide
- Zotero, documentación: añadir elementos. Qué respalda: captura por identificador y PDF, entrada manual y revisión de metadatos. (oficial, consultada el 2026-12-26) https://www.zotero.org/support/adding_items_to_zotero
- Zotero, documentación: detección de duplicados. Qué respalda: criterios de duplicado y fusión. (oficial, consultada el 2026-12-26) https://www.zotero.org/support/duplicate_detection
- Zotero, documentación: importación de formatos estándar. Qué respalda: los formatos que se pueden importar. (oficial, consultada el 2026-12-26) https://www.zotero.org/support/kb/importing_standardized_formats
- Chicago Manual of Style y Publication Manual de la American Psychological Association, ediciones vigentes. Qué respalda: convenciones de estilo. (sugerida, no consultada en esta versión)

## Conexiones y siguiente paso

Tu biblioteca ya es fiable. La clase Citas, paráfrasis y plagio entra en lo que el programa no puede hacer: decidir qué es tuyo y qué es de otro en cada frase. Más adelante, Trazabilidad: de la nota al texto final unirá las referencias con las afirmaciones del manuscrito.

---

<div align="center">

**[← Clase 33.07](../../33/07/README.md) · [📘 Bloque 33](../../../partes/33-investigacion-y-documentacion.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 33.09 →](../../33/09/README.md)**

[⏮ Bloque 32](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md) · [Bloque 34 ⏭](../../../partes/34-psicologia-del-lector.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
