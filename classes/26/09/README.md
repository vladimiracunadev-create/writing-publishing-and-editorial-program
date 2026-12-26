<div align="center">

# 📗 Clase 26.09 — PDF accesible

**Bloque 26 · Digital publishing, EPUB y accesibilidad · clase 9 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 26.08](../../26/08/README.md) · [📘 Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.10 →](../../26/10/README.md)**

[⏮ Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [Bloque 27 ⏭](../../../partes/27-metadatos-identificadores-y-descubribilidad.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md) · [Especialista en accesibilidad editorial](../../../roles/especialista-accesibilidad.md) · [Especialista en metadatos e ONIX](../../../roles/especialista-metadatos-onix.md) · [Archivista y especialista en preservación digital](../../../roles/archivista-preservacion-digital.md)

## Antes de empezar

En las clases anteriores de este bloque trabajaste sobre el EPUB: abriste su paquete, ordenaste el manifiesto y el orden de lectura, construiste una navegación y validaste el resultado. Allí el formato te ayudaba, porque un EPUB está hecho de documentos web que ya distinguen un encabezado de un párrafo. El PDF es otra criatura. Nació para que una página se viera igual en cualquier pantalla e impresora, y esa virtud es precisamente su dificultad cuando alguien no puede ver la página.

El caso que nos acompañará es inventado. La Fundación Arroyo, una entidad cultural pequeña, publica cada año una memoria de sesenta páginas con textos, tablas de actividades, fotografías, un gráfico de asistencia y un formulario de inscripción al final. La coordinadora, Lucía Ferrer, recibe un correo de un socio ciego, Hernán: «Mi lector de pantalla me lee "documento sin título", después un número suelto y luego todo el índice de corrido; en la tabla de actividades no sé a qué fecha pertenece cada sala». Lucía abre el PDF y lo ve perfecto. Ese es el punto de partida: un archivo impecable para los ojos e inservible para otra forma de lectura.

Al terminar habrás producido dos cosas: un PDF etiquetado a partir de un documento propio, y un archivo `informe-pdf.md` que registre qué comprobó la herramienta, qué comprobaste tú y qué correcciones hiciste. No necesitas saber programar. Sí conviene que tengas a mano el programa con el que sueles maquetar o redactar y un lector de PDF con opciones de accesibilidad.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar por qué un PDF que se ve bien puede ser ilegible para una persona que usa tecnología de apoyo.
2. Distinguir texto real, etiquetas, orden de lectura y datos del documento, y decir qué falla si falta cada uno.
3. Preparar un documento de origen con estructura para que la exportación genere etiquetas correctas.
4. Exportar un PDF etiquetado e interpretar el informe de una herramienta de comprobación.
5. Revisar a mano lo que ninguna herramienta puede decidir: sentido de las descripciones, orden, tablas y contraste.
6. Decidir cuándo conviene ofrecer, además del PDF, un formato que reorganice el texto.

Todos son observables: podrás mostrar el archivo antes y después y explicar la diferencia a quien te pregunte.

## Por qué importa

El PDF sigue siendo el formato habitual de catálogos, memorias, manuales, libros de texto, informes, convocatorias y pruebas de imprenta. Muchas editoriales y entidades lo distribuyen como versión digital sin haberlo preparado para ser leído. El problema no se nota desde dentro, porque quien lo produce lee con los ojos y ve exactamente lo que diseñó.

Para una persona que usa un lector de pantalla, un PDF sin estructura puede ser una sucesión plana de palabras donde no se sabe dónde empieza un capítulo ni qué columna de una tabla corresponde a cada dato. Para alguien que amplía mucho, un PDF rígido obliga a desplazarse de lado a lado en cada línea. Para quien usa teclado, un formulario mal construido puede ser imposible de completar. Además, en varios países hay normas de accesibilidad que alcanzan documentos digitales; la clase sobre normativa las presenta, y en cada caso depende de la ley aplicable.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Texto real | Las letras se codifican como caracteres, no como dibujo | Sin texto no hay lectura en voz alta, búsqueda ni copia fiable |
| Etiquetas | Un árbol paralelo declara qué es cada fragmento | Permite saltar entre títulos, recorrer listas y entender tablas |
| Orden de lectura | La secuencia de las etiquetas guía a la tecnología de apoyo | Un orden equivocado mezcla columnas, pies y notas |
| Texto alternativo | Cada imagen informativa lleva una descripción | Sin ella se pierde lo que la imagen aporta |
| Idioma y título | Datos del documento que ajustan la voz y la ventana | La voz pronuncia mal y la persona no sabe qué abrió |
| Comprobación | Máquina para lo medible, persona para el sentido | Ningún informe verde demuestra que se entienda |

## La idea, paso a paso

### Un PDF es un plano de página

Un documento de texto en un procesador guarda la información de que una línea es un encabezado porque le aplicaste un estilo. Un PDF, en su forma básica, no necesita saberlo. Guarda instrucciones de dibujo: coloca estas formas de letra en estas coordenadas, con esta tipografía y este tamaño, y aquí pon esta imagen. Para el ojo es suficiente, porque una persona ve una línea grande y negra al comienzo y concluye que es un título.

Un programa no concluye nada por sí solo. Si quiere saber que aquello es un título, alguien tiene que haberlo dicho, o el programa tiene que adivinarlo a partir del tamaño y la posición. Las adivinaciones funcionan en documentos sencillos de una columna y se derrumban en cuanto hay cajas laterales, pies de foto, notas, tablas o dos columnas.

De aquí sale la regla que ordena toda la clase: accesibilidad en PDF significa añadir, al lado del dibujo, una descripción legible por máquina de lo que ese dibujo representa. Todo lo demás son maneras de construir bien esa descripción. Fíjate también en la consecuencia práctica: como son dos capas distintas, pueden contradecirse. La página puede mostrar tres títulos y la estructura declarar uno, o mostrar un texto y contener otro.

### Texto real: la primera puerta

Antes de hablar de etiquetas hay que comprobar que haya texto. Un libro escaneado sin reconocimiento de caracteres es una colección de fotografías de páginas. Se ve igual que cualquier otro, pero al intentar seleccionar una palabra solo se selecciona la imagen entera. Un lector de pantalla no encuentra nada que leer y suele anunciar que la página está vacía o que es un gráfico.

El reconocimiento óptico de caracteres, conocido como OCR, analiza la imagen e intenta recuperar las letras. Es útil, pero produce errores propios: confunde «rn» con «m», «l» con «1», pierde tildes, parte palabras en el guion de final de línea. Un texto reconocido sin revisar puede leerse en voz alta y decir cosas que el original no dice. En una receta, convertir «1/2» en «12» es grave.

Además del escaneado hay un fallo más sutil. Una tipografía puede dibujar correctamente una letra y no informar a qué carácter corresponde esa forma. El resultado es que se ve «oficina» y al copiar sale una secuencia extraña, o la ligadura «fi» desaparece. Ocurre con algunas fuentes antiguas, decorativas o mal incrustadas. La prueba es sencilla: copia varios párrafos en un editor de texto plano y léelos. Si faltan letras, sobran espacios entre cada carácter o aparecen símbolos raros, la tecnología de apoyo oirá lo mismo.

**Decisión.** Si partes del original digital, exporta desde él y no escanees la versión impresa. Si solo existe el papel, aplica OCR, revisa el resultado contra la imagen y registra en el informe que el texto proviene de reconocimiento. **Contraejemplo.** Convertir un titular en curvas vectoriales para que «no se mueva» en la imprenta está bien en un archivo de cubierta para impresión; en el PDF de lectura deja sin texto ese titular.

### Etiquetas: el árbol de la estructura

Un **PDF etiquetado** incluye un árbol de estructura: una jerarquía paralela que señala qué fragmentos del dibujo forman un título, un párrafo, una lista o una celda. La raíz suele ser una etiqueta de documento; debajo cuelgan las secciones y los bloques.

Las etiquetas más frecuentes son reconocibles. Los encabezados de nivel uno, dos o tres; el párrafo; la lista con sus elementos, y dentro de cada uno la viñeta o número y el cuerpo; la tabla con filas, celdas de cabecera y celdas de datos; la figura y su pie; el enlace; el índice y sus entradas; la nota. No necesitas memorizar los nombres internos, pero sí saber que cada objeto visual de tu libro debería tener un equivalente.

Hay además una categoría que no es una etiqueta de contenido y conviene conocer: el **artefacto**. Se marca como artefacto aquello que forma parte del dibujo de la página y no del contenido, como los folios repetidos, las cornisas con el título del libro, los filetes decorativos, las marcas de corte o las manchas de color de fondo. Si no se marcan, el lector de pantalla interrumpe una frase partida entre dos páginas para decir «capítulo tres, memoria anual, 27».

El árbol puede estar presente y ser malo. Un programa puede etiquetar automáticamente una página convirtiendo cada línea en un párrafo independiente, o marcar todo como figura. El archivo dirá que está etiquetado y la experiencia será casi tan mala como sin etiquetas. Por eso la pregunta útil no es si tiene etiquetas, sino si las etiquetas dicen la verdad.

![Cinco capas anidadas de un PDF: aspecto visual, texto extraíble, árbol de etiquetas, orden de lectura y datos del documento como idioma y título](../../../assets/diagramas/clases/26-09-1.svg)

La figura representa las capas como envolturas sucesivas: el dibujo es lo que ves, y encima se apoyan el texto, la estructura, el orden y los datos del documento. La conclusión que sostiene es de diagnóstico: cuando algo falla en la lectura asistida, conviene revisar desde la capa más básica, porque no sirve ordenar etiquetas de un texto que no se puede extraer. Deja de valer si se lee como niveles que se completan uno tras otro y se olvidan: al corregir las etiquetas puedes alterar el orden, y al reordenar puedes separar un pie de su figura, así que conviene volver a comprobar.

### Orden de lectura

El orden de lectura es la secuencia en que la tecnología de apoyo entrega el contenido. En una página de una sola columna suele coincidir con la posición visual. En una maqueta compleja no. El programa de maquetación puede haber dibujado primero la caja lateral, luego el pie de página y después el cuerpo, porque ese fue el orden en que el diseñador creó los marcos. El ojo no lo nota; el oído sí.

En el archivo conviven tres órdenes que pueden no coincidir: el de dibujo del contenido, que afecta a algunas vistas de reajuste; el del árbol de etiquetas, que es el que debe usar la tecnología de apoyo que respeta la estructura; y el visual, que es el que tú ves. La buena práctica es que el árbol refleje el sentido y que los otros dos no lo contradigan de manera grosera.

¿Qué es un orden con sentido? El que una persona elegiría si leyera la página en voz alta a otra. El título antes que el texto; el párrafo entero antes de saltar al recuadro; el pie junto a su imagen; la nota donde el autor la llama o agrupada al final, pero nunca en medio de una frase ajena. Cuando hay dos columnas, la primera completa y después la segunda. Cuando una tabla ocupa el ancho, se lee por filas con sus cabeceras.

**Ejemplo.** En la memoria de la Fundación Arroyo, cada página tiene una frase destacada en grande al lado del texto. Si esa frase queda en medio del párrafo en el árbol, Hernán oye media oración, una cita repetida y la otra media. La decisión razonable es colocarla después del párrafo que la contiene o, si es pura repetición decorativa, marcarla como artefacto.

### Encabezados, listas y enlaces

Los **encabezados** son el mapa. Quien escucha no hojea; salta de título en título. Para que funcione, la jerarquía debe ser coherente: un nivel uno para el título del documento o del capítulo, niveles dos para sus partes, tres para las subdivisiones, sin saltos arbitrarios. Elegir un nivel porque «se ve mejor» desordena el mapa. El tamaño se cambia en el estilo, no degradando el nivel.

Las **listas** deben declararse como listas. Si escribes guiones y sangrías a mano, el lector no anuncia «lista de cinco elementos», y la persona no sabe cuántos quedan ni cuándo termina. Parece un detalle hasta que la lista contiene los requisitos de una convocatoria.

Los **enlaces** necesitan un texto que diga a dónde llevan. Una sucesión de «aquí», «más información» y «ver» no orienta a quien extrae la lista de enlaces del documento. También conviene que la dirección escrita completa, cuando aparezca, no sea un monstruo de caracteres que el lector deletrea; es mejor un texto descriptivo que funcione como enlace y, si el documento se imprimirá, la dirección corta en una nota.

### Tablas: cuando la posición es significado

Una tabla es el ejemplo más claro de información que vive en la posición. Que el número «14» signifique catorce asistentes en marzo en la sala norte depende de la fila y la columna. Para que un lector de pantalla pueda anunciar «sala norte, marzo, catorce», las celdas de cabecera tienen que estar marcadas como cabeceras y, en tablas con cabeceras en dos direcciones, hay que indicar su alcance, es decir, si encabezan una columna o una fila.

Las tablas que más fallan son las que se usan para maquetar, las que combinan celdas de forma complicada, las que tienen varios niveles de cabeceras y las que se insertan como imagen. La primera decisión es editorial antes que técnica: ¿esta tabla puede simplificarse? Dos tablas claras suelen servir mejor que una con seis celdas combinadas. Si la tabla es una imagen, hay que reconstruirla como tabla real; una descripción textual larga de cuarenta datos no permite consultarlos.

**Límite.** Una tabla muy ancha seguirá siendo incómoda con mucha ampliación, por bien etiquetada que esté. Puedes ofrecer además los datos en una hoja de cálculo o en texto resumido, sin que eso sustituya a la tabla accesible.

### Imágenes, gráficos y figuras

Cada imagen exige una decisión: informa o decora. Si informa, lleva texto alternativo; si decora, se marca como artefacto para que no se anuncie. La clase dedicada a texto alternativo desarrolla cómo escribirlo; aquí basta con tres avisos propios del PDF.

El primero: un gráfico dibujado con muchos trazos vectoriales puede quedar fragmentado en decenas de elementos. Hay que agruparlo como una sola figura con una sola descripción. El segundo: el pie de figura no sustituye a la alternativa, porque suele decir qué es y no qué muestra. El tercero: el texto que está dentro de la imagen, por ejemplo un cartel fotografiado, no existe para la máquina; si es importante, hay que transcribirlo en la alternativa o en el cuerpo.

### Datos del documento: idioma, título, marcadores y páginas

Cuatro datos pequeños cambian mucho la experiencia. El **idioma** del documento permite que la voz sintética use las reglas de pronunciación adecuadas; si falta, un texto en español puede leerse con fonética de otra lengua. Los pasajes en otro idioma se marcan aparte. El **título** del documento, que es un dato del archivo y no el encabezado de la primera página, debe mostrarse en la barra de la ventana en lugar del nombre del fichero. «Memoria de actividades 2025» orienta; «v3_final_ok.pdf» no.

Los **marcadores** son el índice navegable del visor, útiles para todos en un documento largo; suelen generarse a partir de los encabezados. Las **etiquetas de página** permiten que la numeración del visor coincida con la impresa, de modo que «ve a la página 12» signifique lo mismo para quien usa el archivo y para quien tiene el papel, aunque haya portada y preliminares en números romanos.

A esto se suma un ajuste que a veces se activa sin pensar: las restricciones de seguridad. Si un PDF está protegido de forma que impide extraer contenido, algunos programas de apoyo pueden quedar bloqueados según cómo apliquen la restricción. Antes de proteger, comprueba que la lectura asistida sigue funcionando.

### Formularios

Un formulario accesible tiene campos reales, no líneas dibujadas donde alguien imagina que escribirá. Cada campo necesita un nombre que la tecnología de apoyo anuncie, normalmente mediante el texto de ayuda o información del campo; el orden de tabulación debe seguir la lógica de la lectura; los campos obligatorios se indican con palabras y no solo con color; y los errores se explican. Las casillas agrupadas deben anunciar la pregunta a la que pertenecen, o Hernán oirá «casilla, sí» sin saber sí a qué.

Cuando un formulario es importante, pregúntate si no sería mejor un formulario web bien construido y el PDF solo como copia imprimible. La respuesta depende de tu público y de tus medios, y la decisión debe quedar escrita.

### La accesibilidad empieza en el origen

Se puede reparar un PDF después de exportarlo, con las herramientas de etiquetado de un programa especializado. Funciona, y es inevitable con archivos heredados. Pero cada vez que vuelvas a exportar desde el original, las reparaciones se pierden. Por eso el trabajo rentable está antes.

En un procesador de texto: usa estilos de título, listas automáticas, tablas reales con fila de encabezado marcada para repetirse, texto alternativo en las imágenes, idioma del documento y título en las propiedades. Al exportar, activa la opción de PDF etiquetado. En un programa de maquetación como el que viste en el bloque de herramientas editoriales: asocia cada estilo de párrafo con su etiqueta de exportación, ordena los contenidos en el panel de estructura o de artículos, define textos alternativos en los objetos y marca los elementos de página maestra como artefactos.

Hay una trampa muy común: usar «imprimir a PDF» en lugar de «exportar» o «guardar como PDF». La impresora virtual recibe un dibujo para papel y suele descartar la estructura. El archivo se ve idéntico y ha perdido todo.

![Secuencia de seis pasos: estructurar el origen, describir imágenes, exportar con etiquetas, comprobar con herramienta, revisar a mano y corregir en el origen](../../../assets/diagramas/clases/26-09-2.svg)

El flujo muestra seis pasos y, sobre todo, a dónde vuelve el último: las correcciones se hacen en el origen para que sobrevivan a la siguiente exportación. La conclusión es que la herramienta de comprobación está en medio y no al final, porque detectar no es lo mismo que resolver. No vale tal cual cuando solo tienes el PDF, sin archivo de origen: entonces la reparación se hace sobre el propio PDF, se guarda una versión maestra y se documenta para no repetirla a ciegas.

### Normas y comprobadores

Existe una norma internacional específica para PDF accesible, conocida como PDF/UA. La primera parte, ISO 14289-1, se apoya en PDF 1.7; la segunda, ISO 14289-2, publicada en 2024, se apoya en PDF 2.0. Además, las pautas WCAG, que verás en la clase siguiente, se aplican como marco general a documentos digitales, y algunas obligaciones legales remiten a ellas o a normas derivadas. PDF/UA habla de cómo debe estar construido el archivo; WCAG habla de lo que la persona debe poder percibir y hacer. No se sustituyen.

Para comprobar hay varias herramientas: el comprobador integrado de Acrobat Pro, PAC y veraPDF, entre otras. Sus capacidades y las versiones de la norma que revisan cambian, así que anota siempre cuál usaste y en qué versión. La comunidad de la PDF Association publicó el protocolo Matterhorn, una lista de condiciones de fallo para PDF/UA-1 que distingue las que una máquina puede verificar de las que necesitan juicio humano. Esa distinción es la clave.

Una máquina puede saber si una figura tiene un texto alternativo. No puede saber si «imagen 4» describe la fotografía. Puede saber que hay encabezados y no si el que pusiste como nivel dos es en realidad un pie de foto. Los comprobadores de Acrobat marcan el orden de lectura y el contraste como pendientes de revisión manual, precisamente porque no los resuelven. Un informe sin errores es una condición necesaria y nunca suficiente.

### Cómo leer un informe sin perderte

Los informes agrupan hallazgos por categorías: documento, contenido de página, formularios, texto alternativo, tablas, listas, encabezados. Antes de corregir nada, clasifica cada hallazgo. Hay **bloqueantes**, que impiden leer: falta de etiquetas, página sin texto, campos sin nombre. Hay **graves**, que confunden: orden alterado, tablas sin cabeceras, figuras sin alternativa. Hay **menores**, que molestan: un marcador con texto incompleto. Y hay **falsos positivos** o avisos que, revisados, no afectan; se registran con su justificación y no se borran sin más.

Corrige primero los que se repiten por una sola causa. Si cuarenta figuras carecen de alternativa porque el programa no la traslada, resolver la causa arregla las cuarenta. Después vuelve a exportar y compara informes: a veces una corrección crea un problema nuevo.

![Comparación de tres archivos visualmente idénticos: escaneado como imagen, con texto pero sin etiquetas y con texto y etiquetas revisadas](../../../assets/diagramas/clases/26-09-3.svg)

La comparación pone lado a lado tres archivos que en pantalla resultan indistinguibles. Lo que sostiene es que la apariencia no es evidencia de accesibilidad y que hay que mirar dentro. No sirve como escala completa: el tercero, aunque esté bien etiquetado, puede seguir siendo difícil en un teléfono o con mucha ampliación, porque la página sigue siendo una página.

### Cuándo el PDF no basta

El PDF conserva la maqueta. Algunos visores ofrecen un modo de reajuste que reorganiza el texto cuando se amplía, y funciona mejor si las etiquetas son buenas, pero no está disponible en todos los programas ni se comporta igual. Para una persona que necesita letra muy grande, un EPUB de texto fluido o una página web suelen ser más cómodos.

La decisión editorial razonable es preguntar para qué sirve cada formato. Si el documento es para imprimir y conservar la disposición, PDF. Si es para leer largamente en pantallas variadas, ofrece además EPUB o web. Ofrecer una alternativa no autoriza a dejar el PDF sin etiquetar cuando es el que se distribuye; la alternativa amplía las opciones.

### Contraste, color y tipografía dentro del PDF

La estructura no arregla lo que no se ve. Un PDF puede estar impecablemente etiquetado y tener texto gris claro sobre fondo crema que muchas personas no distinguen. Como el PDF fija los colores, el lector tiene pocas posibilidades de cambiarlos, y algunas opciones de alto contraste del visor producen resultados imprevisibles con fondos e imágenes. La decisión se toma en el diseño: texto oscuro sobre fondo claro y liso, sin texto corrido encima de fotografías, y color nunca como único portador de información.

Lo mismo vale para el cuerpo y la composición. Un libro de sesenta páginas compuesto en letra diminuta para ahorrar papel obliga a ampliar, y ampliar un PDF desplaza la línea fuera de la pantalla. Si sabes que la versión digital se leerá mucho, puede convenir una maqueta específica, de una columna y letra generosa, distinta de la de imprenta. No es duplicar el trabajo si los estilos del origen están bien definidos: cambias la plantilla y la estructura se conserva.

**Contraejemplo.** Resaltar en rojo las actividades canceladas en la tabla de la memoria parece claro para quien distingue ese color. En una impresión en gris, para una persona con dificultad para percibir el rojo o para Hernán, la cancelación no existe. Escribir «cancelada» en la celda resuelve los tres casos a la vez.

### El coste de reparar y el de diseñar bien

Conviene que quien dirige un proyecto entienda por qué la accesibilidad del PDF se presupuesta al principio. Preparar estilos, definir alternativas y ordenar contenidos en el programa de origen es un trabajo que se hace una vez y se reaprovecha. Reparar un PDF terminado exige recorrer página por página, y cada nueva edición lo repite. En un documento de sesenta páginas con tablas, la reparación posterior puede consumir más tiempo que la maqueta misma, aunque la proporción depende del caso y no conviene prometer cifras sin haberlas medido.

Hay además un reparto de responsabilidades. El autor suele saber qué muestra cada gráfico; el diseñador controla el orden de los marcos; el editor decide si una tabla se puede simplificar; alguien tiene que comprobar. Si nadie tiene la comprobación asignada, no la hace nadie, y el aviso llega, como a Lucía, desde un lector.

## Ejemplo guiado

### Caso 1: la memoria de la Fundación Arroyo

Todo el caso es ficticio. Lucía reúne el archivo del procesador con el que se redactó la memoria, el PDF distribuido y el correo de Hernán.

**Paso 1, diagnosticar.** Intenta seleccionar texto en el PDF: se selecciona. Hay texto real, salvo en la página del gráfico, que es una imagen. Abre las propiedades: el documento no tiene título ni idioma. Mira el panel de etiquetas: no hay árbol. Entra en el origen y descubre la causa: se generó con «imprimir a PDF».

**Paso 2, preparar el origen.** Los títulos se habían hecho con negrita de 16 puntos. Lucía aplica estilos de título de nivel uno a las secciones y de nivel dos a cada actividad. Sustituye guiones manuales por listas. La tabla de actividades tenía la primera fila como texto en negrita: la marca como fila de encabezado y separa en dos una tabla que mezclaba talleres y conferencias.

**Paso 3, describir.** El pie del gráfico decía «Asistencia anual». Lucía escribe la alternativa: «Gráfico de barras de asistentes por trimestre: 120 en el primero, 180 en el segundo, 95 en el tercero y 210 en el cuarto; el verano es el período más bajo». Las cifras son inventadas para el ejemplo. Las fotografías de ambiente sin información quedan marcadas como decorativas; las que muestran a las personas premiadas llevan nombre y situación, con su autorización.

**Paso 4, exportar y comprobar.** Exporta con la opción de etiquetas y pasa el comprobador. Aparecen tres hallazgos: título no mostrado en la ventana, un enlace sin texto descriptivo y dos cabeceras de tabla sin alcance. Los clasifica como menor, menor y grave. Corrige en el origen lo que puede y ajusta en el visor profesional lo que el origen no permite, anotando cada cambio.

**Paso 5, revisar a mano.** Recorre el árbol y detecta que la frase destacada de la página ocho interrumpe un párrafo. La mueve. Activa un lector de pantalla y salta de título en título: el mapa coincide con el índice. Entra en la tabla y escucha «conferencias, 12 de marzo, sala norte». Antes oía «conferencias 12 marzo norte taller 14 marzo sur» de corrido.

**Antes y después.** Antes: documento sin título, sin idioma, sin estructura; gráfico mudo; formulario dibujado. Después: título e idioma declarados, encabezados navegables, tablas anunciadas con cabeceras, gráfico descrito. El formulario sigue pendiente, y Lucía lo escribe así en el informe: se sustituirá por un formulario web en la siguiente edición, y mientras tanto se ofrece inscripción por correo.

### Caso 2: un catálogo heredado sin archivo de origen

También inventado. Una librería de viejo quiere distribuir un catálogo de 2009 del que solo conserva el papel. Lo escanea y obtiene un PDF de imágenes. Aplica OCR y copia un párrafo de prueba: «Prirnera edición, encuademación en tela». Revisa página por página contra la imagen, porque en un catálogo los años, precios y estados de conservación son el dato que importa. Después etiqueta: encabezado por sección, cada ficha como elemento de lista, números de página como artefacto. Declara en la primera página que el texto procede de reconocimiento revisado y ofrece un correo para avisar de errores.

La lección no es que todo archivo antiguo deba rehacerse a fondo. Es que hay que decidir con criterio: cuánto se usa, quién lo pide, qué riesgo tiene un error y qué se puede sostener. Lo que no vale es anunciar como accesible un escaneado sin revisar.

## Práctica

### Taller: de documento propio a PDF comprobado

**Materiales.** Un documento propio de cinco a diez páginas que tenga al menos dos niveles de título, una lista, una tabla pequeña, dos imágenes y un enlace. El programa en el que lo escribiste, un visor de PDF, una herramienta de comprobación disponible para ti y, si puedes, un lector de pantalla gratuito o el integrado en tu sistema.

**Tiempo.** Entre dos horas y media y tres horas.

1. **Línea base (15 min).** Exporta tal como está. Intenta copiar dos párrafos, mira si hay etiquetas, pasa el comprobador y guarda el informe como `informe-inicial.pdf` o en texto. No corrijas todavía.
2. **Plan de estructura (15 min).** En `informe-pdf.md`, escribe una lista de los encabezados con su nivel, las imágenes con la decisión «informa» o «decora» y las tablas con sus cabeceras.
3. **Preparar el origen (40 min).** Aplica estilos, listas, cabeceras de tabla, textos alternativos, idioma y título.
4. **Exportar etiquetado (10 min).** Guarda como `documento-accesible.pdf`. Anota la opción exacta que activaste.
5. **Comprobar (20 min).** Pasa la herramienta y clasifica cada hallazgo en bloqueante, grave, menor o falso positivo, con justificación.
6. **Revisión manual (30 min).** Recorre el árbol de etiquetas de arriba abajo. Navega solo con teclado. Escucha al menos una página completa, la tabla y una figura.
7. **Corregir y volver a comprobar (20 min).** Corrige en el origen, exporta de nuevo y compara.
8. **Cierre (10 min).** Escribe qué queda sin resolver, por qué y qué alternativa ofreces.

**Entregables.** `documento-accesible.pdf` y `informe-pdf.md` con herramienta, versión, fecha, hallazgos, correcciones y pendientes.

### Variante sin herramienta de comprobación

Si no tienes un comprobador, haz las pruebas manuales: seleccionar y copiar, revisar el panel de etiquetas si tu visor lo tiene, navegar con teclado y escuchar. Declara en el informe que no hubo verificación automática. Es una limitación honesta y no un fracaso.

## Ejercicios

### 1. Tres archivos, tres diagnósticos

Consigue o fabrica tres PDF: uno escaneado sin OCR, uno exportado con «imprimir a PDF» y uno exportado con etiquetas, todos del mismo texto.

**Criterio de aceptación:** una tabla que diga, para cada uno, si se puede seleccionar texto, si hay etiquetas y qué se oye. **Pista:** el segundo puede parecer correcto al escuchar una sola columna; añade una tabla para que se delate.

### 2. Etiqueta o artefacto

Clasifica: número de página, pie de foto, filete separador, título de capítulo, cornisa con el nombre del libro, firma de un autor al final de un prólogo, marca de agua que dice «borrador».

**Criterio:** cada decisión con una razón basada en si aporta información. **Solución comentada:** el folio, el filete y la cornisa son artefactos; el pie, el título y la firma son contenido. La marca «borrador» informa del estado del documento: conviene que ese dato esté en el contenido o en el título, y que la repetición visual en cada página sea artefacto.

### 3. Reparar una tabla

Toma una tabla con dos niveles de cabecera y celdas combinadas. Rediséñala como una o varias tablas simples.

**Criterio:** cada dato se entiende diciendo en voz alta su fila y su columna. **Pista:** si una cabecera combina dos ideas, probablemente necesitas una columna más.

### 4. Ordenar una página compleja

Dibuja una página con dos columnas, una caja lateral, una foto con pie y una nota. Numera el orden de lectura que propondrías.

**Criterio:** nadie oiría una frase partida, y el pie va junto a su foto. **Solución comentada:** título, columna izquierda, columna derecha, caja, foto con pie y nota en su llamada o al final; si la caja ilustra un párrafo concreto, puede ir justo después de él.

### 5. Informe honesto

Redacta cinco líneas que acompañen un PDF que tiene todo correcto salvo un gráfico complejo pendiente.

**Criterio:** dice qué se comprobó, con qué, qué falta y cómo pedir ayuda, sin la palabra «totalmente». **Pista:** compara tu texto con la frase «documento accesible» y observa cuánta información pierde la frase corta.

### 6. Comparar PDF y EPUB

Amplía al 300 por ciento tu PDF y la versión EPUB o web del mismo texto en un teléfono.

**Criterio:** anotas cuántos desplazamientos horizontales exige cada uno para leer un párrafo y qué decisión tomas. **Pista:** prueba con y sin el modo de reajuste del visor.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| El lector dice que la página está vacía | Escaneado sin reconocimiento | Exportar desde el original o aplicar OCR y revisar |
| Desaparece toda la estructura al exportar | Se usó «imprimir a PDF» | Usar la función de exportar con etiquetas |
| Los títulos no se pueden recorrer | Se simularon con negrita y tamaño | Aplicar estilos de encabezado en el origen |
| Se oyen folios y cornisas en medio de frases | Elementos repetidos sin marcar | Marcarlos como artefactos |
| La voz pronuncia como en otra lengua | Falta el idioma del documento | Declararlo en propiedades y marcar pasajes en otra lengua |
| Las correcciones desaparecen en la edición siguiente | Se reparó el PDF y no el origen | Trasladar cada arreglo al archivo fuente |
| Informe verde y usuario perdido | Se confió solo en la máquina | Escuchar, navegar y revisar el árbol a mano |

El error más costoso es el último, porque crea una falsa seguridad que además suele convertirse en una afirmación pública. Si escribes «PDF accesible» porque el comprobador no señaló errores, estás afirmando algo sobre la experiencia de personas que nunca has observado. La formulación prudente dice qué se comprobó y cómo.

El segundo es reparar solo el archivo final. Funciona una vez y obliga a repetirlo en cada edición, con el riesgo de que la segunda vez alguien lo olvide. Cada arreglo que puedas subir al origen es trabajo que no tendrás que volver a hacer.

## Autoevaluación

**1. ¿Por qué un PDF puede verse perfecto y ser ilegible con lector de pantalla?**

<details><summary>Respuesta</summary>

Porque lo visual y la estructura son capas distintas. El dibujo puede mostrar títulos, columnas y tablas sin que exista ninguna descripción legible por máquina, o sin que haya texto en absoluto, como en un escaneado.

</details>

**2. ¿Qué prueba rápida revela un problema de codificación de caracteres?**

<details><summary>Respuesta</summary>

Copiar varios párrafos en un editor de texto plano. Si faltan letras, aparecen símbolos o espacios entre cada carácter, la tecnología de apoyo recibirá el mismo texto defectuoso.

</details>

**3. ¿Qué es un artefacto y por qué hay que marcarlo?**

<details><summary>Respuesta</summary>

Es un elemento del dibujo que no forma parte del contenido, como cornisas, folios o adornos. Marcado como artefacto no se anuncia y no interrumpe la lectura.

</details>

**4. El comprobador no muestra errores. ¿Qué no puedes afirmar todavía?**

<details><summary>Respuesta</summary>

Que las descripciones tengan sentido, que el orden sea lógico, que el contraste sea suficiente ni que una persona pueda completar sus tareas. Esas cosas exigen revisión humana.

</details>

**5. ¿Por qué conviene corregir en el archivo de origen?**

<details><summary>Respuesta</summary>

Porque la siguiente exportación sustituye el PDF y borra las reparaciones hechas sobre él. En el origen la mejora se conserva.

</details>

**6. Una tabla de horarios se insertó como imagen con una alternativa de tres líneas. ¿Qué harías?**

<details><summary>Respuesta</summary>

Reconstruirla como tabla real con celdas de cabecera. Una alternativa resume, pero no permite consultar un dato concreto por fila y columna.

</details>

**7. ¿Qué diferencia hay entre PDF/UA y WCAG?**

<details><summary>Respuesta</summary>

PDF/UA especifica cómo debe construirse un PDF accesible; WCAG formula criterios sobre lo que las personas deben poder percibir, operar y comprender, con independencia del formato. Se complementan.

</details>

**8. ¿Cuándo ofrecerías además un EPUB?**

<details><summary>Respuesta</summary>

Cuando el texto se vaya a leer largo tiempo en pantallas pequeñas o con mucha ampliación. El EPUB de texto fluido se reorganiza; el PDF conserva la página. Ofrecerlo no exime de etiquetar el PDF que se distribuye.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| PDF etiquetado | tagged PDF | PDF con un árbol interno que declara títulos, párrafos, listas, tablas y figuras. |
| Árbol de estructura | structure tree | Jerarquía de etiquetas paralela al dibujo de las páginas. |
| Artefacto | artifact | Elemento de la página que no es contenido y la tecnología de apoyo debe ignorar. |
| Orden de lectura | reading order | Secuencia en que se entrega el contenido a quien no lo recorre visualmente. |
| OCR | optical character recognition | Recuperación automática de texto a partir de una imagen; requiere revisión. |
| PDF/UA | PDF/UA | Familia de normas ISO 14289 sobre accesibilidad universal del PDF. |
| Etiqueta de página | page label | Numeración que el visor muestra y que puede coincidir con la impresa. |
| Alcance de cabecera | header scope | Indicación de si una celda de cabecera se aplica a una fila o a una columna. |
| Reajuste | reflow | Modo de algunos visores que reorganiza el texto para evitar el desplazamiento lateral. |

## Evidencia y criterio de aceptación

El artefacto es el par formado por `documento-accesible.pdf` y `informe-pdf.md`.

Lista de verificación:

- Todo el texto se puede seleccionar y copiar correctamente.
- El documento declara idioma y muestra un título descriptivo.
- Los encabezados forman una jerarquía sin saltos arbitrarios.
- Las tablas tienen celdas de cabecera identificadas.
- Cada imagen tiene alternativa o está marcada como artefacto.
- El orden de lectura se revisó a mano y quedó registrado.
- El informe nombra herramienta, versión y fecha, y lista lo pendiente.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Estructura | No hay etiquetas o son automáticas sin revisar | Encabezados, listas y tablas correctos | Además, artefactos, idioma parcial y páginas resueltos |
| Comprobación | Solo se miró en pantalla | Herramienta y revisión manual registradas | Incluye escucha completa de tareas y comparación antes y después |
| Honestidad | Se declara accesible sin evidencia | Indica alcance y pendientes | Propone plazo y alternativa para cada pendiente |

## Límites

Esta clase no convierte a nadie en especialista en remediación de PDF. Los documentos científicos con fórmulas complejas, los mapas, las partituras y los formularios con lógica exigen conocimientos y herramientas que van más allá. El PDF 2.0 y PDF/UA-2 introducen posibilidades nuevas, por ejemplo para matemáticas, cuyo soporte en visores y lectores de pantalla es desigual; compruébalo antes de depender de él.

Las interfaces de los programas cambian de versión en versión, y los nombres de menús que hayas aprendido pueden moverse. Por eso se han descrito funciones y no rutas. Las obligaciones legales dependen de la ley aplicable, del tipo de entidad y del servicio; nada de lo dicho es asesoría legal.

Si usas una herramienta de inteligencia artificial para proponer descripciones o revisar etiquetas, trata sus resultados como borrador: puede inventar lo que hay en una imagen o declarar correcta una estructura que no ha examinado. Declara su uso y no subas documentos con datos personales sin permiso. En las fotografías de personas, describe lo pertinente sin atribuir identidades o rasgos que no puedas confirmar. Sobre derechos, etiquetar un PDF ajeno no te autoriza a redistribuirlo.

### ¿Un PDF firmado se puede reparar?

Modificar un archivo firmado digitalmente suele invalidar la firma. Prepara la accesibilidad antes de firmar y consulta el procedimiento de tu entidad si ya está firmado.

### ¿Basta con ofrecer la versión en texto plano?

El texto plano pierde encabezados, tablas y enlaces, así que no equivale al original. Puede servir como ayuda adicional mientras resuelves el archivo principal, y conviene decirlo así.

## Fuentes

- International Organization for Standardization, ISO 14289-1 e ISO 14289-2:2024, *PDF/UA*. Qué respalda: la existencia de dos partes de la norma de PDF accesible, ligadas a PDF 1.7 y PDF 2.0 (sugerida, no consultada en esta versión; datos de publicación verificados en materiales de la PDF Association).
- PDF Association, *Matterhorn Protocol 1.1*. Qué respalda: la distinción entre comprobaciones automatizables y comprobaciones humanas en PDF/UA-1 (sugerida, no consultada en esta versión).
- W3C, *Web Content Accessibility Guidelines (WCAG) 2.2*, https://www.w3.org/TR/WCAG22/ . Qué respalda: los criterios de alternativas textuales, estructura, secuencia y contraste (oficial, consultada el 2026-12-26).
- Adobe, ayuda de Acrobat sobre creación y verificación de PDF accesibles. Qué respalda: que orden de lectura y contraste quedan para revisión manual (sugerida, no consultada en esta versión; verificar vigencia).
- veraPDF Consortium, documentación de veraPDF. Qué respalda: la existencia de un validador de perfiles PDF/A y PDF/UA (sugerida, no consultada en esta versión).
- DAISY Consortium, materiales sobre publicaciones accesibles. Qué respalda: buenas prácticas de estructura y descripción (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Esta clase se apoya en Adobe InDesign, del bloque de herramientas editoriales, para la exportación desde maqueta, y en Del libro físico al libro digital para entender por qué una página fija limita al lector. La estructura que aquí construiste se estudia a fondo en Estructura semántica y orden de lectura, y las descripciones en Texto alternativo y descripciones de imágenes. En el bloque de publicación científica reaparecerá con fórmulas, tablas densas y repositorios.

La siguiente clase es Accesibilidad: principios WCAG y EPUB Accessibility. Hasta aquí has resuelto problemas concretos de un formato; ahora verás los principios que permiten reconocer un problema de accesibilidad en cualquier formato, incluso en uno que todavía no conoces. Guarda `informe-pdf.md`: allí probarás a clasificar tus propios hallazgos según esos principios.

---

<div align="center">

**[← Clase 26.08](../../26/08/README.md) · [📘 Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.10 →](../../26/10/README.md)**

[⏮ Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [Bloque 27 ⏭](../../../partes/27-metadatos-identificadores-y-descubribilidad.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
