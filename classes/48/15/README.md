<div align="center">

# 📗 Clase 48.15 — Edición de libros para personas con discapacidad

**Bloque 48 · Edición educativa, técnica y especializada · clase 15 de 17**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 48.14](../../48/14/README.md) · [📘 Bloque 48](../../../partes/48-edicion-educativa-tecnica-y-especializada.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 48.16 →](../../48/16/README.md)**

[⏮ Bloque 47](../../../partes/47-escena-pantalla-y-produccion-de-obras.md) · [Bloque 49 ⏭](../../../partes/49-etica-sostenibilidad-y-responsabilidad-editorial.md)

</div>

---

**Roles que más usan esta parte:** [Mediador/a lector y bibliotecario/a escolar](../../../roles/mediador-lector-bibliotecario-escolar.md) · [Docente y tallerista de escritura](../../../roles/docente-tallerista-escritura.md)

## Antes de empezar

En Edición de libros ilustrados y álbumes pensaste en dónde mira el lector. Esta clase pregunta algo previo: qué pasa si no puede mirar, o si mira pero no distingue, o si le cuesta sostener el libro, o si entiende mejor con otra forma de texto. Se apoya en Digital publishing, EPUB y accesibilidad, en Texto alternativo y descripciones de imágenes, en Lectores de pantalla y pruebas con usuarios y en Dislexia, baja visión y otras necesidades.

El caso conductor es inventado. La biblioteca de Valdemar quiere publicar una guía de huertos comunitarios y que puedan leerla personas ciegas, con baja visión, con dificultades de lectura y con movilidad reducida en las manos. La editora Estela Ríos recibe una maqueta atractiva con texto sobre fotografías, tablas convertidas en imagen y una sección final titulada «Versión accesible: pendiente». Ramiro Benítez, usuario de lector de pantalla, escribe: «Si me mandas un PDF de fotos, no es un libro para mí».

Vas a producir un archivo llamado `informe-accesibilidad.md`: el informe de accesibilidad de un libro con formatos previstos, pruebas realizadas, pendientes y responsables.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Describir distintas necesidades de acceso sin reducirlas a una sola discapacidad.
2. Elegir formatos (letra grande, lectura fácil, braille, audio, EPUB accesible) según personas, tareas y recursos.
3. Explicar el principio de diseño universal y en qué se diferencia de adaptar al final.
4. Preparar una fuente estructurada con descripciones de imágenes útiles.
5. Organizar pruebas con personas usuarias y pagar y acreditar su participación.
6. Declarar con honestidad qué se cumple, qué falta y cómo informarlo.
7. Planificar el presupuesto y el mantenimiento de los formatos.

## Por qué importa

Un libro que una persona no puede leer no existe para ella. La accesibilidad no es un favor ni un extra decorativo; es una condición para que la información llegue. Además, muchas decisiones que benefician a personas con discapacidad benefician a otras: texto real que se puede buscar, estructura que permite saltar, contraste que se ve al sol.

En algunos mercados existen además obligaciones legales, como las que se tratan en Normativa de accesibilidad: European Accessibility Act y otras. No las supongas ni las improvises; verifica qué se aplica al producto y al país.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Formatos | Ofrecen distintas vías al contenido | Una sola no sirve a todos |
| Estructura | Marca títulos, listas y orden | Permite navegar con tecnología de apoyo |
| Descripción | Traduce imagen a información | Sin ella, se pierde contenido |
| Prueba con usuarios | Observa uso real | Las listas no detectan todo |
| Declaración | Informa lo que hay y falta | Permite decidir y no engaña |

## La idea, paso a paso

### Qué entendemos por accesible

Una obra es **accesible** cuando personas con distintas capacidades y tecnologías pueden percibirla, recorrerla, entenderla y usarla. No es un estado binario ni un sello que se pega al final. Depende de quién lee, qué quiere hacer y con qué herramientas. Un libro puede ser accesible para escuchar y no para consultar una tabla.

Los cuatro principios de las pautas WCAG, perceptible, operable, comprensible y robusto, son una buena lista de preguntas también fuera de la web: ¿se puede percibir?, ¿se puede manejar?, ¿se entiende?, ¿funciona con las tecnologías previstas?

### Las necesidades no son categorías cerradas

![Cuatro cuadrantes de necesidades de acceso: ver, oír, comprender y manipular, con los formatos o ajustes que suelen ayudar en cada caso](../../../assets/diagramas/clases/48-15-1.svg)

La figura agrupa necesidades por lo que se hace con un libro: ver, oír, comprender, manipular. Lo que se ve es que cada tipo de dificultad admite varios apoyos. La conclusión es que una persona puede necesitar más de uno, como letra grande y audio. La figura es un mapa de partida y no una clasificación clínica; las personas son expertas en lo que les funciona y hay que preguntarles.

No escribas «para discapacitados». Nombra la necesidad y, cuando la comunidad tenga preferencias de lenguaje, respétalas.

### Diseño universal y ajustes

El **diseño universal** busca que productos y entornos sirvan a la mayor cantidad posible de personas sin necesidad de adaptaciones posteriores. No elimina los ajustes específicos: braille o lectura fácil pueden requerir versiones propias. La idea es que la base esté bien hecha para que los ajustes sean posibles.

![Comparación entre añadir accesibilidad al final y diseñarla desde el inicio en coste, calidad y cobertura](../../../assets/diagramas/clases/48-15-3.svg)

La comparación muestra que añadir al final obliga a reconstruir información que se perdió, como la estructura de una tabla convertida en imagen. Sostiene la decisión de planear desde el manuscrito. Deja de valer en obras ya publicadas, donde remediar es lo único posible; ahí conviene declarar lo alcanzado y priorizar.

### La fuente estructurada

La base de casi todo formato accesible es un archivo con estructura real: títulos con niveles, listas como listas, tablas con encabezados, notas enlazadas, idioma declarado, orden de lectura lógico. De esa fuente se producen EPUB, PDF etiquetado, letra grande y, con trabajo especializado, braille y audio navegable. Si la maqueta es una colección de cajas de texto flotantes, cada salida se rehace a mano.

En el caso de los huertos, las tablas de calendario de siembra deben ser texto con encabezados de fila y columna. Un lector de pantalla necesita saber que «abril» y «tomate» se cruzan en «sembrar en almácigo».

### EPUB accesible

El estándar **EPUB Accessibility 1.1**, recomendación del W3C publicada el 17 de octubre de 2024, se apoya en las pautas WCAG y añade requisitos propios de publicaciones, como la navegación por páginas y la sincronización de texto y audio. Exige que el paquete incluya metadatos de accesibilidad, como `accessMode`, `accessibilityFeature` y `accessibilityHazard`, y recomienda un resumen y los modos suficientes. Los metadatos no hacen accesible un libro; informan de lo que tiene. Un metadato falso es peor que su ausencia.

La especificación fija como mínimo WCAG 2.0 nivel A y recomienda con fuerza la versión más reciente en nivel AA. Verifica la versión vigente antes de declarar conformidad. Las herramientas de validación automática encuentran una parte de los problemas; no juzgan si una descripción tiene sentido.

### PDF: cuidado

Un PDF puede ser accesible si está etiquetado correctamente, con orden de lectura, alternativas y estructura. Un PDF hecho de imágenes no lo es. Si la guía se distribuye en PDF, se revisa con lector de pantalla y herramientas, y se ofrece además un formato que permita reorganizar el texto, porque ampliar un PDF de página fija obliga a desplazarse de lado a lado.

### Letra grande

La **letra grande** no es ampliar la página. Requiere recomponer: cuerpo generoso, interlineado, alineación a la izquierda, contraste alto, sin texto sobre imagen, tablas que quepan sin reducir, márgenes para sostener. El libro crece en páginas y peso, lo que afecta al precio y a la comodidad. Los tamaños recomendados varían según guía y público; pruébalos con personas y no presentes una cifra como universal.

### Lectura fácil

La **lectura fácil** redacta y presenta información para quienes tienen dificultades de comprensión lectora, y su buena práctica incluye que personas de ese público validen el texto. No es resumir ni infantilizar. Frases cortas, una idea por línea, vocabulario conocido con explicación de términos necesarios, orden claro y apoyo visual pertinente. Puede perder matices; por eso se indica qué versión es y dónde está la completa.

### Braille

El **braille** es un sistema táctil de puntos que requiere transcripción especializada. No es sustituir letras automáticamente: las tablas, las imágenes, las notas y la maquetación se rediseñan. Un documento digital bien estructurado puede leerse en una línea braille, pero un libro impreso en braille necesita transcriptores, corrección por lectores braille y producción específica. Cuenta con entidades especializadas y con su calendario. Las imágenes pueden convertirse en gráficos táctiles con un diseño propio.

### Audio

Un audiolibro puede ser humano o sintético. Para un libro de consulta, la navegación importa más que la voz: poder saltar al capítulo, a la sección de plagas, y volver. Las tablas, figuras y siglas requieren un guion de cómo se leen. El formato DAISY, mantenido por el consorcio DAISY, se creó para libros hablados digitales que combinan audio sincronizado con texto e imágenes, pensados para personas ciegas o con dificultades de acceso a lo impreso. Un archivo de audio largo sin capítulos es poco útil para consultar.

### Descripciones de imágenes

Una **descripción alternativa** transmite la función de la imagen en ese contexto. La guía de imágenes del W3C distingue imágenes informativas, decorativas, funcionales, de texto, complejas y en grupo. Una foto decorativa puede quedar oculta a la tecnología de apoyo; un esquema de rotación de cultivos necesita la relación completa en texto. Describe lo que importa para el propósito: en una guía de huertos, de una plaga importa la forma de las manchas y en qué parte de la hoja aparecen, no el encuadre artístico.

Escribe las descripciones con quien conoce el contenido y revisa con usuarios. Las generadas por herramientas automáticas suelen describir lo superficial y a veces inventan.

### Color, contraste y tipografía

La información no puede depender solo del color. El contraste debe ser suficiente y se verifica; las pautas WCAG definen proporciones mínimas para contenido digital. La tipografía debe tener formas distinguibles. No hay una familia que «resuelva» la dislexia; la posibilidad de ajustar tamaño, interlineado y fuente en digital es más útil que imponer una elección.

### Manipulación física

Quien tiene poca fuerza o movilidad en las manos puede necesitar un libro liviano, que se quede abierto, con páginas fáciles de pasar, o una versión digital con control por teclado, voz o conmutador. Un libro de tapa dura y gran formato puede ser hermoso e inmanejable.

### Probar con personas usuarias

Las listas y los validadores no dicen si alguien encuentra lo que busca. Pide a personas con distintas necesidades que hagan tareas reales: hallar el calendario de abril, identificar una plaga, abrir el índice. Trabaja con su tecnología y no con la tuya. Paga su tiempo y sus gastos, pide consentimiento, acredita la colaboración si lo desean y devuelve lo que se cambió. Una sola persona no representa a su grupo; aun así su observación vale más que una suposición.

### Declarar con honestidad

El informe dice qué formatos existen, qué se probó, con qué herramientas, qué falla y cuándo se revisará. «Totalmente accesible» casi nunca es una afirmación sostenible. «EPUB con navegación y descripciones; las tablas del anexo aún no se han revisado con lector de pantalla» permite decidir. Indica un contacto para reportar barreras y responde.

### Presupuesto y calendario

La accesibilidad cuesta: descripciones, transcripción, audio, pruebas, reparaciones. Presupuéstala desde el inicio como parte de la obra. Si el dinero no alcanza para todo, prioriza con los usuarios y declara lo pendiente con plazo. Lo que no puede pasar es dejarlo todo «para después» sin fecha.

### Derechos y excepciones

El Tratado de Marrakech, adoptado en 2013, establece excepciones al derecho de autor para facilitar el acceso a obras publicadas a personas ciegas, con discapacidad visual o con otras dificultades para acceder al texto impreso. Cómo se aplica depende de la legislación de cada país y de quién puede producir y distribuir las copias. No confundas esa excepción con un permiso general para copiar.

### El recorrido de un proyecto

![Secuencia de seis pasos para un proyecto accesible: conocer lectores, decidir formatos, estructurar, describir, probar con usuarios e informar](../../../assets/diagramas/clases/48-15-2.svg)

La secuencia ordena las decisiones: primero conocer a quienes leerán, después elegir formatos, estructurar la fuente, describir, probar e informar. Lo que se ve es que la prueba y la declaración no son el final decorativo, sino la forma de saber si lo anterior funcionó. La conclusión es que las decisiones tempranas condicionan todo: si no se conoce a los lectores, se eligen formatos por costumbre. La figura deja de valer como línea recta porque la prueba devuelve al diseño, y eso es exactamente lo que debe pasar.

Fija en el calendario una revisión temprana con un capítulo de muestra. Descubrir en el primer capítulo que las tablas no se leen cuesta una tarde; descubrirlo en el último cuesta rehacer el libro.

### Orden de lectura

El **orden de lectura** es la secuencia en que una tecnología de apoyo presenta el contenido. No siempre coincide con lo que se ve: en una página de dos columnas con recuadros, el lector de pantalla puede saltar del primer párrafo al recuadro y del recuadro a la mitad de la segunda columna. Define en la fuente qué va primero y comprueba. Los recuadros que interrumpen conviene ubicarlos donde una persona querría oírlos: después del párrafo que los menciona, no en medio de una frase.

Las notas al pie deben poder abrirse y volver. Una nota leída en mitad de una oración rompe la comprensión; una que no se puede encontrar, la pierde.

### Navegación y puntos de entrada

Quien ve hojea; quien escucha necesita saltar. Los títulos con niveles coherentes, un índice enlazado y una lista de tablas e ilustraciones permiten llegar. En una guía de consulta, además, conviene que los nombres de las secciones usen las palabras que la persona buscaría: «Plagas del tomate» y no «Enemigos en la mesa». La búsqueda es otra puerta y solo funciona con texto real.

### Lengua y abreviaturas

Declara el idioma del documento y marca los fragmentos en otra lengua, para que la voz sintética los pronuncie de forma razonable. Expande las siglas en su primera aparición y revisa cómo se leen en voz alta: unidades como «cm» o signos como «x» entre medidas pueden leerse de manera confusa. Escucha el capítulo completo al menos una vez; los oídos encuentran problemas que los ojos no ven, como cifras leídas dígito a dígito o enumeraciones que no anuncian cuántos elementos tienen.

### Gráficos complejos

Un gráfico de rotación de cultivos o un mapa del huerto no caben en una frase. Ofrece un resumen que diga qué muestra y la conclusión, y después el detalle en una tabla o lista. Así la persona decide cuánto escuchar. La descripción no debe añadir información que no está en la imagen ni omitir la que sí importa. Si hay un dato dudoso en el gráfico, se arregla en la fuente, no se disimula en la descripción.

### Trabajar con entidades y personas expertas

Las organizaciones de personas ciegas, las de lectura fácil y las bibliotecas especializadas conocen necesidades y formatos que el equipo editorial no. Contáctalas pronto, con el plan y preguntas concretas. No pidas una validación gratuita a último momento. Acuerda plazos, coste, alcance y cómo se recogerán las observaciones. Sus aportes pueden cambiar la jerarquía de prioridades: quizá la versión más pedida no sea la que supusiste.

### El contrato y la cesión de formatos

Para publicar en audio, braille o lectura fácil hay que revisar qué derechos se tienen. Un contrato de edición impresa puede no incluir audio, y la ilustración o la fotografía pueden tener licencias limitadas a ciertos formatos. Antes de prometer una versión, comprueba los permisos de texto, imágenes y voz, y deja en los acuerdos la posibilidad de producir formatos accesibles. Existen excepciones legales en muchos países, pero no amparan cualquier uso ni a cualquiera.

### Mantener los formatos

Cada corrección del libro debe propagarse a todos los formatos. Si la corrección de un calendario llega al impreso y no al audio, las personas que escuchan siembran con la información vieja. La fuente única ayuda, pero cada salida se vuelve a probar en lo que cambió. Anota la versión en cada archivo y en la declaración.

### Preguntar antes de decidir

Una consulta breve al principio ahorra meses. No preguntes «¿quieres un libro accesible?», porque todos dirán que sí. Pregunta cómo leen ahora libros parecidos, con qué aparato y programa, qué hacen cuando algo no se puede leer, qué parte del libro usarían primero y qué formato ya tienen. Las respuestas suelen cambiar las prioridades: una persona con baja visión quizá prefiera un archivo que pueda ampliar en su tableta a un impreso en letra grande; otra, al revés, porque la pantalla le fatiga. No hay un formato mejor, hay uno que funciona para alguien en una situación.

Registra las respuestas sin datos personales innecesarios, con consentimiento y diciendo para qué se usarán. Devuelve al grupo lo que decidiste y por qué, incluidas las peticiones que no pudiste atender.

### Accesibilidad en el proceso, no solo en el producto

Quienes colaboran en el libro también pueden tener necesidades de acceso: una autora que usa lector de pantalla, un revisor que necesita letra grande. Si las pruebas, los contratos y las correcciones se envían como imágenes escaneadas, se les excluye del trabajo. Usa documentos con texto real y comentarios accesibles, ofrece plazos realistas y pregunta cómo prefieren recibir las marcas. La coherencia entre lo que se publica y cómo se trabaja también es parte del compromiso.

### Seguridad de los archivos y protección

Algunas protecciones de archivos impiden que la tecnología de apoyo lea el texto o que se amplíe. Antes de aplicar una restricción, comprueba su efecto con un lector de pantalla. El bloque sobre DRM y protección explica las opciones; la decisión debe considerar que una protección mal configurada puede convertir un formato accesible en inútil.

### Cómo se comprueba con tus propias manos

Antes de invitar a personas usuarias, haz tú una revisión básica; así su tiempo se gasta en lo que solo ellas pueden descubrir. Recorre el documento solo con el teclado y mira si siempre se ve dónde estás. Aumenta el texto y comprueba que no se corte ni se superponga. Pásalo a escala de grises. Activa el lector de pantalla de tu sistema y escucha dos páginas con los ojos cerrados. Intenta encontrar una tabla y leer una celda concreta. Cada tropiezo va a una lista con la página y lo que esperabas que pasara.

Esta revisión no certifica nada. Quien no usa un lector de pantalla a diario lo hace de forma muy distinta de quien sí, y puede pasar por alto barreras enormes o creer que algo es grave cuando tiene solución sencilla. Úsala como limpieza previa.

### Qué pasa con las imágenes decorativas

No toda imagen necesita descripción. Una línea ornamental o una fotografía puesta para dar ambiente, si no añade información, debe quedar marcada para que la tecnología de apoyo la ignore. Describirlo todo, incluido cada adorno, llena la lectura de ruido y obliga a la persona a escuchar cosas sin valor antes de llegar a lo que buscaba. La decisión se toma caso por caso: la misma foto de un huerto puede ser decorativa en la portada de un capítulo y esencial en la sección que enseña a reconocer un diseño de bancales. Anota la decisión en la ficha de imagen para que quien mantenga el libro no la cambie por error.

### Idiomas y culturas de la comunidad sorda

Para muchas personas sordas la lengua de señas es su primera lengua y el texto escrito en otra lengua puede resultarles menos accesible de lo que se supone. Si el libro va dirigido a esa comunidad, considera versiones en vídeo en lengua de señas, realizadas por personas competentes, y consúltalo con organizaciones de la comunidad. No presentes el texto escrito como solución universal para quien no oye.

### Tablas que de verdad se pueden usar

Las tablas concentran muchos fallos. Cada una necesita encabezados marcados como tales, un título que diga qué contiene y una estructura sin celdas unidas de forma caprichosa. Si una tabla tiene dos niveles de encabezado, pregunta si conviene dividirla en dos más sencillas. No uses tablas para colocar elementos en columnas cuando no hay relación entre filas y columnas, porque la tecnología de apoyo las anunciará como datos y confundirá. En la guía de huertos, el calendario de doce meses y veinte cultivos puede ser enorme: ofrece además una vista por cultivo, «el tomate se siembra en almácigo en tal mes», que se escucha y se lee sin buscar coordenadas.

Comprueba también la versión impresa en letra grande. Una tabla que no cabe no se reduce: se reorganiza, se divide o se gira la página, con los encabezados repetidos en cada parte.

### Enlaces y remisiones

Un enlace que dice «aquí» no informa cuando se lee en una lista de enlaces, que es como muchas personas los recorren. Escribe el destino en el texto del enlace: «calendario de siembra de primavera». En el impreso, las remisiones deben decir la página o el apartado, y no solo «arriba» o «al lado», posiciones que dejan de existir en otros formatos.

### Audio que se puede consultar

Si la guía tiene audio, piensa en cómo se usará en el huerto, con las manos ocupadas. Capítulos cortos, con nombres claros al inicio de cada uno, permiten ir a la sección que se necesita. Al empezar un bloque, anuncia cuántos elementos tiene una lista. Si hay un número importante, como una distancia entre plantas, díselo dos veces o de una forma que se recuerde, y ofrece el mismo dato en el texto.

### Priorizar cuando no alcanza para todo

Con recursos limitados, ordena el trabajo por el daño que causa no hacerlo. Primero, lo que impide usar el libro: texto que no es texto, orden de lectura roto, información que solo está en una imagen o en un color. Después, lo que obliga a un esfuerzo desproporcionado: navegación deficiente, tablas confusas. Al final, lo que mejora la comodidad. Cruza ese orden con lo que las personas consultadas van a hacer antes: si todas buscan el calendario, el calendario va primero aunque sea lo más laborioso.

Escribe la lista con su coste estimado y la decisión de cada punto: se hace ahora, se hace en tal fecha o no se hará y por qué. Un «no se hará» explícito permite a la persona buscar otra vía, y obliga al equipo a defender la decisión.

### Responder a una barrera reportada

Cuando alguien avisa de que no puede leer algo, contesta pronto, aunque todavía no tengas solución. Pide lo mínimo para reproducir el problema: qué formato, qué aparato y programa, qué intentaba hacer. No pidas que demuestre su discapacidad. Ofrece una alternativa inmediata, como enviar el dato en texto, mientras se corrige el archivo. Cuando esté resuelto, avisa y agradece. Cada reporte es una prueba gratuita que alguien te regaló; regístralo junto a las demás y revisa si el mismo fallo está en otros libros del catálogo.

### La ficha de accesibilidad para quien compra

Antes de comprar o pedir un libro en préstamo, una persona necesita saber si le servirá. Redacta una ficha corta junto a la descripción comercial y a la del catálogo: formatos disponibles, si el texto se puede ampliar y reorganizar, si tiene navegación por títulos, si las imágenes están descritas, si hay audio y de qué tipo, y qué queda fuera. Usa palabras que la persona entienda, no solo códigos. Los metadatos estructurados sirven a las máquinas y a las tiendas; la frase clara sirve a quien decide. Ambos deben decir lo mismo, y deben actualizarse cuando cambie el archivo. La clase de Metadatos de accesibilidad desarrolla cómo se codifican.

### Aprender de lo que no se logró

Al cerrar el proyecto, reserva una reunión para anotar qué barreras aparecieron tarde, qué decisión las causó y qué se hará distinto. Guarda la plantilla de descripción, la lista de comprobación y los contactos para el siguiente libro. La accesibilidad mejora cuando la experiencia pasa de un proyecto a otro y no vive solo en la memoria de una persona que puede marcharse.

### Accesibilidad de los anexos y materiales que acompañan

Las láminas, los códigos, las plantillas descargables y la web del libro forman parte de la obra. Si el calendario imprimible es una imagen o el enlace lleva a un formulario que solo funciona con ratón, la persona se queda fuera en el último paso. Inclúyelos en el inventario desde el principio y pruébalos como cualquier capítulo. Un anexo que no se pueda hacer accesible a tiempo debe declararse con la alternativa que se ofrece.

### Un contraejemplo de accesibilidad de fachada

Un libro anuncia en su cubierta un sello de «accesible», incluye un archivo digital con un título único para todo el texto, imágenes sin descripción y un botón de audio que lee la página como una sola masa. Cumple la apariencia y no permite hacer nada. La persona pierde tiempo comprando, probando y reclamando. Una declaración modesta con pocas cosas bien hechas es preferible a una promesa vacía.

## Ejemplo guiado

### Caso 1: la guía de huertos

Todos los datos son ficticios.

**Antes** (nota de la maqueta): «Versión accesible: pendiente».

**Después**, el plan:

| Formato | Para quién | Estado | Responsable |
| --- | --- | --- | --- |
| EPUB con estructura | Lector de pantalla y ajuste de letra | En producción | Estela |
| Letra grande impresa | Baja visión | Prototipo | Diseño |
| Audio con capítulos | Quien prefiere o necesita escuchar | Presupuestado | Biblioteca |
| Lectura fácil | Dificultad de comprensión | Selección de capítulos | Equipo con validadores |
| Braille | Quien lo pida | Contacto con transcriptores | Biblioteca |

**Descripción.** Una foto de hojas con manchas. Antes: «foto de una planta». Después: «Hoja de tomate con manchas circulares marrones con borde amarillo, más numerosas en las hojas bajas; así suele verse esta plaga según la guía».

La frase «según la guía» evita presentar el diagnóstico como certeza de la imagen.

**Prueba.** Ramiro busca el calendario de abril. La tabla es navegable pero el encabezado de columna no se anuncia. Se corrige el marcado y se repite: lo encuentra. Una persona con temblor no puede pasar las hojas del prototipo en letra grande; se cambia la encuadernación a una que quede abierta.

### Caso 2: la declaración

**Antes:** «Este libro es completamente accesible».

**Después:**

> Disponemos de EPUB con índice navegable y descripciones en las imágenes informativas, probado por una persona usuaria de lector de pantalla el 27 de diciembre de 2026. La versión en lectura fácil cubre dos capítulos. No hay todavía versión braille; puede pedirla a la biblioteca. Si encuentra una barrera, escríbanos.

Cada frase puede comprobarse.

### Caso 3: el calendario que se leía mal

Tras la primera corrección, Ramiro informa que la tabla ya anuncia los encabezados, pero que las celdas vacías se leen como silencio y no sabe si no hay siembra o si falta el dato. La diferencia importa. Estela pide a la autora que complete cada celda: «no sembrar» cuando corresponda y «sin dato» cuando no lo haya. Además, en el original impreso las casillas de color se traducen por palabras. La tabla queda igual de compacta para quien ve y deja de ser ambigua para quien escucha. El cambio se anota en el informe y se replica en la versión en letra grande, porque el mismo problema habría afectado a quien lee con dificultad las casillas pálidas.

## Práctica

### Taller: informe de accesibilidad

**Materiales.** Un libro o documento propio o público que puedas analizar, un lector de pantalla disponible en tu equipo, una herramienta de contraste y, si es posible, una persona usuaria.

**Tiempo.** Unas tres horas.

1. **Lectores y tareas (20 min).**
2. **Inventario (30 min).** Títulos, tablas, imágenes, notas.
3. **Recorrido (30 min).** Con lector de pantalla y solo con teclado.
4. **Descripciones (30 min).** Tres imágenes según su función.
5. **Formatos (20 min).** Cuáles, para quién y con qué coste.
6. **Declaración (20 min).** Honesta y corta.
7. **Plan (30 min).** Pendientes, responsables y fechas.

**Entregables.** `informe-accesibilidad.md`, `descripciones.md` y `plan-pendientes.md`.

## Ejercicios

### 1. Función antes que apariencia

Describe la misma imagen para dos libros con propósitos distintos.

**Criterio de aceptación:** las dos descripciones difieren por su función. **Pista:** pregunta qué perdería quien no la ve.

### 2. Tabla a texto

Convierte un calendario en tabla accesible y en una lista.

**Criterio:** ambas permiten responder la misma pregunta. **Solución comentada:** la lista sirve cuando las dimensiones son pocas.

### 3. Recorrido con lector de pantalla

Anota cinco barreras en un documento.

**Criterio:** cada una con tarea, síntoma y arreglo propuesto. **Pista:** salta por títulos y tablas.

### 4. Declaración sincera

Reescribe «libro accesible para todos».

**Criterio:** enumera qué hay, qué falta y cómo se probó. **Pista:** evita «todos».

### 5. Presupuesto priorizado

Con recursos limitados, ordena cinco mejoras.

**Criterio:** justifica el orden con usuarios y tareas. **Pista:** lo que bloquea el acceso va antes que lo que lo incomoda.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| PDF de imágenes | Se pensó solo en la vista | Texto real y etiquetado |
| «Accesible» sin pruebas | Se confió en validador | Probar con personas |
| Descripciones genéricas | Sin contexto de función | Escribir según propósito |
| Letra grande como ampliación | No se recompuso | Rediseñar la página |
| Lectura fácil sin validar | Atajo de redacción | Validar con destinatarios |
| Metadatos que prometen de más | Copiados de una plantilla | Declarar solo lo verificado |

Los dos errores más graves son la promesa falsa, que hace perder tiempo y confianza a quien más necesita certeza, y dejar la accesibilidad para una versión que nunca llega.

## Autoevaluación

**1. ¿Por qué un validador no basta?**

<details><summary>Respuesta</summary>

Detecta parte de los problemas técnicos, pero no si las descripciones tienen sentido ni si la tarea se puede completar.

</details>

**2. ¿Qué diferencia letra grande de ampliar un PDF?**

<details><summary>Respuesta</summary>

La letra grande recompone la página; ampliar obliga a desplazarse y no resuelve tablas ni imágenes.

</details>

**3. ¿Es la lectura fácil un resumen?**

<details><summary>Respuesta</summary>

No. Reescribe y presenta para mejorar la comprensión, con validación de destinatarios, indicando qué versión es.

</details>

**4. ¿Qué requisito de estructura facilita varios formatos?**

<details><summary>Respuesta</summary>

Una fuente con títulos, listas, tablas y orden reales, no cajas sueltas.

</details>

**5. ¿Qué describen los metadatos de accesibilidad de un EPUB?**

<details><summary>Respuesta</summary>

Los modos de acceso, las características y los riesgos; informan de lo que hay, no lo crean.

</details>

**6. ¿Qué permite el Tratado de Marrakech?**

<details><summary>Respuesta</summary>

Excepciones al derecho de autor para producir y distribuir copias accesibles a ciertas personas, según la legislación que lo implemente.

</details>

**7. ¿Qué debe incluir una declaración honesta?**

<details><summary>Respuesta</summary>

Formatos, pruebas realizadas, limitaciones, plazos y un contacto para reportar barreras.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Accesibilidad | accessibility | Capacidad de una obra de usarse con distintas capacidades y tecnologías. |
| Diseño universal | universal design | Enfoque que sirve a la mayor cantidad de personas desde el inicio. |
| Tecnología de apoyo | assistive technology | Herramientas como lector de pantalla o línea braille. |
| Texto alternativo | alt text | Texto que transmite la función de una imagen. |
| Lectura fácil | easy-to-read | Redacción y diseño comprensibles validados con destinatarios. |
| Braille | braille | Sistema de lectura táctil mediante puntos. |
| DAISY | DAISY | Formato de libro hablado digital navegable. |
| Metadatos de accesibilidad | accessibility metadata | Datos que informan características de acceso. |

## Evidencia y criterio de aceptación

El artefacto es `informe-accesibilidad.md`: informe de un libro con formatos previstos y pruebas realizadas.

Lista de verificación:

- Se identifican lectores y tareas.
- Los formatos tienen responsable, estado y fecha.
- Las imágenes informativas tienen descripción.
- Hay registro de pruebas con herramienta y persona o se declara que faltan.
- La declaración es precisa.
- Hay canal de reporte.
- Los pendientes tienen plazo.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Alcance | Un formato supuesto | Varios justificados | Priorizados con usuarios |
| Pruebas | Solo automáticas | Recorrido manual | Con personas usuarias pagadas y cambios |
| Honestidad | «Totalmente accesible» | Límites declarados | Límites con plan y fecha |

## Límites

No aprendes transcripción braille, producción de audio profesional ni auditoría completa de conformidad. Esos trabajos requieren especialistas. La aplicación de normas y excepciones depende del país y no es asesoría legal. Los estándares y herramientas cambian; comprueba versiones.

Las herramientas de inteligencia artificial pueden ayudar con borradores de descripciones o transcripciones, que siempre deben revisarse; no introduzcas datos personales de colaboradores. No imites con voz sintética a una persona sin permiso.

### ¿Basta con publicar en digital para ser accesible?

No. Un archivo digital puede ser tan cerrado como una foto. Lo que cuenta es la estructura, las alternativas, la navegación y el comportamiento con las tecnologías que se usan.

### ¿Accesibilidad significa que el libro se vea feo?

No. Un buen diseño puede ser claro y atractivo. Lo que se descarta son decisiones que dejan fuera a alguien por estética, como texto fino sobre una fotografía.

## Fuentes

- W3C, *EPUB Accessibility 1.1*, recomendación del 17 de octubre de 2024, https://www.w3.org/TR/epub-a11y-11/. Qué respalda: metadatos obligatorios y relación con WCAG (oficial, consultada el 2026-12-27).
- W3C, *Web Content Accessibility Guidelines (WCAG) 2.2*, https://www.w3.org/TR/WCAG22/. Qué respalda: principios y criterios de accesibilidad digital (oficial, consultada el 2026-12-27).
- W3C Web Accessibility Initiative, tutorial de imágenes, https://www.w3.org/WAI/tutorials/images/. Qué respalda: clases de imagen y alternativas de texto (oficial, consultada el 2026-12-27).
- Consorcio DAISY, información sobre el estándar DAISY, https://www.daisy.org/activities/standards/daisy/. Qué respalda: el propósito del formato de libro hablado digital (oficial, consultada el 2026-12-27).
- OMPI, Tratado de Marrakech, https://www.wipo.int/treaties/en/ip/marrakesh/. Qué respalda: la existencia, fecha y beneficiarios de las excepciones (oficial, consultada el 2026-12-27).
- Inclusion Europe, lectura fácil, https://www.inclusion-europe.eu/easy-to-read/. Qué respalda: qué es la lectura fácil (oficial, consultada el 2026-12-27).

## Conexiones y siguiente paso

Se une a Digital publishing, EPUB y accesibilidad, a EPUB accesible validado en la clase Proyecto: EPUB3 accesible validado, a Auditoría de accesibilidad de un libro existente y a Accesibilidad en escena y pantalla: subtítulos y audiodescripción.

El siguiente paso es Edición institucional y corporativa, donde la presión ya no viene del formato sino de quien paga el libro y quiere que diga ciertas cosas.

---

<div align="center">

**[← Clase 48.14](../../48/14/README.md) · [📘 Bloque 48](../../../partes/48-edicion-educativa-tecnica-y-especializada.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 48.16 →](../../48/16/README.md)**

[⏮ Bloque 47](../../../partes/47-escena-pantalla-y-produccion-de-obras.md) · [Bloque 49 ⏭](../../../partes/49-etica-sostenibilidad-y-responsabilidad-editorial.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
