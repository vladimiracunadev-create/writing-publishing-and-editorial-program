<div align="center">

# 📗 Clase 26.10 — Accesibilidad: principios WCAG y EPUB Accessibility

**Bloque 26 · Digital publishing, EPUB y accesibilidad · clase 10 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 26.09](../../26/09/README.md) · [📘 Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.11 →](../../26/11/README.md)**

[⏮ Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [Bloque 27 ⏭](../../../partes/27-metadatos-identificadores-y-descubribilidad.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md) · [Especialista en accesibilidad editorial](../../../roles/especialista-accesibilidad.md) · [Especialista en metadatos e ONIX](../../../roles/especialista-metadatos-onix.md) · [Archivista y especialista en preservación digital](../../../roles/archivista-preservacion-digital.md)

## Antes de empezar

En las clases anteriores arreglaste problemas concretos: un capítulo que no aparecía en el orden de lectura, una hoja de estilo que impedía ampliar la letra, un PDF sin etiquetas. Quizá te preguntaste cómo saber si lo has visto todo. Una colección de arreglos no dice qué falta. Para eso se necesita un marco: un conjunto ordenado de preguntas que sirva para cualquier contenido digital y que permita decir, con evidencia, qué se cumple y qué no.

El caso de esta clase es ficticio. Ediciones Ladera prepara un libro de divulgación sobre huertos urbanos, con texto, fotografías, un par de gráficos, un calendario de siembra en tabla y, en la versión digital, un pequeño cuestionario al final de cada capítulo. La editora, Nora Vidal, recibe una petición de una biblioteca: quiere comprarlo para su servicio de préstamo y pregunta «qué nivel de accesibilidad tiene». Nora no sabe contestar. No porque el libro sea malo, sino porque nadie ha mirado con un criterio que permita contestar.

Vas a producir un archivo `lista-wcag-epub.md`: una lista de comprobación para un EPUB propio o de práctica, con criterios aplicables, resultado, evidencia de cada uno y una declaración breve y veraz. Necesitas el EPUB que has venido trabajando u otro libro breve que tengas derecho a usar.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar los cuatro principios de las pautas de accesibilidad con un ejemplo de libro para cada uno.
2. Distinguir principio, pauta, criterio de conformidad y técnica, y decir cuál sirve para evaluar.
3. Interpretar los niveles A, AA y AAA sin convertirlos en una nota de calidad.
4. Relacionar las pautas web con la especificación de accesibilidad de EPUB y decir qué añade esta.
5. Construir una lista de comprobación con criterios aplicables y evidencia reproducible.
6. Redactar una declaración de accesibilidad que diga lo comprobado y lo pendiente.

## Por qué importa

Sin un marco, la accesibilidad se convierte en intuición: cada persona revisa lo que se le ocurre, casi siempre lo que ella misma necesitaría. Quien ve bien no prueba la ampliación; quien usa ratón no prueba el teclado; quien oye no piensa en las transcripciones. Los principios obligan a preguntar por capacidades y situaciones que no son las tuyas.

Además, el marco ofrece un idioma común. Una biblioteca, una tienda, un autor y un desarrollador pueden hablar de lo mismo cuando dicen que un libro cumple cierto criterio o no lo cumple. Ese idioma es también el que usan muchas normas y contratos, aunque las obligaciones concretas dependan de la ley aplicable.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Perceptible | La información llega por más de un canal o se puede transformar | Si no se percibe, nada de lo demás ocurre |
| Operable | Todo se puede recorrer y activar sin depender de un gesto concreto | Un cuestionario solo de arrastre excluye |
| Comprensible | Lenguaje, idioma y comportamiento previsibles | La tecnología puede leer algo que nadie entiende |
| Robusto | Código válido y componentes identificables | El libro debe sobrevivir a lectores distintos |
| Niveles | Conjuntos acumulativos de criterios | Permiten fijar objetivos realistas y verificables |
| EPUB Accessibility | Aplica las pautas al libro y exige metadatos | Traduce la web a la publicación y la hace localizable |

## La idea, paso a paso

### Qué son las pautas y qué no son

Las **Pautas de Accesibilidad para el Contenido Web**, conocidas por las siglas en inglés WCAG, las publica el consorcio que mantiene los estándares de la web. La versión 2.2 es recomendación y fue publicada en diciembre de 2024; amplía las versiones 2.1 y 2.0 y conserva compatibilidad con ellas. Antes de citar una versión en un contrato o en una ficha, comprueba cuál está vigente.

Aunque su nombre diga «web», sus preguntas sirven para cualquier contenido compuesto por los mismos materiales: texto, imágenes, enlaces, formularios, audio y vídeo. Un EPUB está hecho precisamente de documentos web empaquetados, así que las pautas le encajan de forma natural. Lo que no son: una receta de diseño, una lista completa de todas las necesidades humanas ni un certificado que se obtiene por usar cierto programa. Puedes cumplir todos los criterios de un nivel y seguir teniendo un libro incómodo para alguien concreto.

### La estructura de las pautas: cuatro alturas

Para no perderse, conviene ver las cuatro alturas. Arriba están los **principios**, que son cuatro. Debajo, las **pautas**, objetivos generales como ofrecer alternativas textuales o hacer que todo sea accesible por teclado. Debajo, los **criterios de conformidad**, frases que se pueden evaluar como verdaderas o falsas respecto de un contenido, cada una con su nivel. Y al fondo, las **técnicas**, formas concretas de cumplirlos, que son orientativas: puedes usar otras si consiguen el criterio.

La distinción tiene consecuencias. Cuando evalúas, evalúas criterios, no técnicas. Si no usaste la técnica que un tutorial recomienda pero el criterio se cumple, se cumple. Si la usaste mecánicamente y el resultado no sirve, no se cumple.

![Cuatro niveles anidados que van del principio general a la pauta, el criterio de conformidad y la técnica comprobable en un archivo concreto](../../../assets/diagramas/clases/26-10-2.svg)

La figura ordena las cuatro alturas como capas, de lo general a lo comprobable. Sostiene que una buena lista de comprobación se escribe en la tercera altura y se demuestra en la cuarta: «las imágenes informativas tienen una alternativa que cumple el mismo propósito» es evaluable; «el libro es inclusivo» no. Deja de valer si se entiende que las capas superiores sobran: cuando aparece un caso que ningún criterio describe bien, el principio es lo que te permite razonar sobre él.

### Primer principio: perceptible

**Perceptible** significa que la información y los componentes de la interfaz se presentan de modo que la persona pueda percibirlos con los sentidos que tiene disponibles. No significa que todos perciban lo mismo de la misma forma, sino que exista un camino.

El criterio más conocido exige que el contenido que no es texto tenga una alternativa textual que cumpla el mismo propósito, con excepciones como lo puramente decorativo. En el libro de huertos, la fotografía de una plaga necesita una descripción que permita reconocer lo que la foto enseña a reconocer: manchas, color, ubicación en la hoja. La orla vegetal que adorna el comienzo de capítulo no necesita nada más que marcarse como decorativa.

Perceptible incluye también que la estructura no dependa solo de la vista. Los encabezados, listas y tablas deben estar marcados de forma que un programa pueda determinarlos, y cuando el orden afecta al significado, la secuencia debe ser correcta. Si el calendario de siembra es una imagen con colores, la información solo existe para quien distingue esos colores y ve esa imagen.

El contraste es otra parte. Las pautas fijan, en su nivel AA, una relación mínima de contraste de 4,5 a 1 para el texto normal y de 3 a 1 para el texto grande, que definen como de al menos 18 puntos, o 14 puntos en negrita, con equivalencias para otras escrituras. Los logotipos y el texto incidental quedan exceptuados. Si la portada interior lleva letras blancas sobre una foto clara, la relación puede caer por debajo sin que nadie lo note en un monitor bueno.

Finalmente, la presentación debe poder adaptarse. El texto tiene que poder ampliarse hasta el 200 por ciento sin perder contenido ni función, y el contenido debe reajustarse para leerse sin desplazamiento en dos direcciones en un ancho estrecho, con excepciones como tablas de datos, mapas o diagramas. También se pide que la persona pueda aumentar el espaciado entre líneas, párrafos, letras y palabras hasta ciertos mínimos sin que nada se rompa. Un EPUB de texto fluido bien hecho parte con ventaja; una maqueta fija parte con desventaja.

**Contraejemplo.** Nora activa la orientación horizontal obligatoria en el cuestionario «porque se ve mejor». Quien usa un soporte fijo en la silla de ruedas no puede girar el dispositivo. Una decisión estética se ha convertido en barrera.

### Segundo principio: operable

**Operable** significa que los componentes y la navegación se pueden usar. La pregunta central es si todo lo que se hace con el ratón o el dedo se puede hacer también con teclado, y por extensión con los dispositivos que emulan un teclado: conmutadores, control por voz y otros.

En un libro lineal esto parece trivial, hasta que hay elementos interactivos. El cuestionario de Ladera pide arrastrar cada hortaliza al mes de siembra. Si no hay otra forma, una persona que no puede arrastrar no puede responder, ni tampoco quien usa lector de pantalla. La solución no es eliminar el ejercicio, sino ofrecer el mismo objetivo con controles operables: un desplegable por hortaliza, o casillas.

Operable incluye no atrapar el foco, es decir, que quien entra en un componente con el teclado pueda salir; que el foco visible se distinga para saber dónde estás; que no haya límites de tiempo sin posibilidad de ajuste; que lo que se mueve pueda detenerse; y que no haya destellos con una frecuencia que pueda provocar reacciones físicas. Incluye además la navegación: encabezados claros, más de una forma de encontrar contenido y enlaces cuyo propósito se entiende.

Un detalle de libro: la tabla de contenido, la lista de páginas y los enlaces de nota son operabilidad. Si el enlace a la nota lleva al final y no hay forma de volver al punto de lectura, la persona queda desorientada. La clase de navegación te mostró cómo resolverlo.

### Tercer principio: comprensible

**Comprensible** significa que la información y el funcionamiento de la interfaz se pueden entender. No obliga a simplificar todo texto literario; sí a no poner obstáculos evitables.

Lo primero es el idioma. El idioma del documento debe estar declarado, y los pasajes en otra lengua marcados, para que la voz sintética pronuncie bien. En el libro de huertos, los nombres en latín de las plantas y alguna expresión en otra lengua merecen su marca si el programa lo permite.

Lo segundo es la previsibilidad. La navegación se mantiene donde está, los componentes que se repiten se llaman igual y nada cambia de contexto de forma inesperada. Si al elegir una opción en un desplegable el cuestionario salta solo a la página siguiente, desorienta a cualquiera y especialmente a quien no ve el salto.

Lo tercero es la ayuda para introducir datos: instrucciones claras, errores identificados con texto y sugerencia de corrección, posibilidad de revisar antes de enviar. «Respuesta incorrecta» en rojo no dice qué ocurrió ni qué hacer.

Las pautas piden además definir términos poco comunes y abreviaturas en sus niveles más altos. Como editora, puedes adoptar esa práctica aunque no la persigas como requisito: un glosario enlazado ayuda a mucha gente.

### Cuarto principio: robusto

**Robusto** significa que el contenido puede ser interpretado de manera fiable por una amplia variedad de programas, incluidas las tecnologías de apoyo. Es el principio más técnico y el menos vistoso.

En la práctica exige marcado válido y coherente, identificadores que no se repiten, y que cualquier componente propio, como un botón hecho con código, exponga su nombre, su función y su estado. Un botón construido con un contenedor genérico y un dibujo puede parecer un botón y ser invisible para el lector de pantalla. Si usas los elementos nativos, el botón, la lista desplegable, la casilla, obtienes buena parte de la robustez sin trabajo adicional.

Para un EPUB, la validación con EPUBCheck ayuda, porque detecta estructura rota. No es una prueba de accesibilidad. Un archivo puede ser válido y tener todas las imágenes sin alternativa.

![Cuatro cuadrantes con los principios perceptible, operable, comprensible y robusto, cada uno formulado como pregunta sobre el libro](../../../assets/diagramas/clases/26-10-1.svg)

La matriz convierte cada principio en una pregunta sobre tu libro. La conclusión que sostiene es que conviene recorrer las cuatro antes de dar por terminada una revisión, porque los fallos suelen concentrarse en el cuadrante que no miraste. No vale como clasificación rígida de cada problema: un cuestionario solo arrastrable falla en operable y, si además el color es la única señal de acierto, también en perceptible.

### Niveles A, AA y AAA

Cada criterio tiene un **nivel de conformidad**: A, AA o AAA. Para declarar el nivel AA hay que cumplir todos los criterios A y AA. Los niveles son acumulativos y se refieren al conjunto del contenido declarado, no a un porcentaje.

El nivel A contiene requisitos sin los cuales hay personas que no pueden usar el contenido. El AA es el objetivo más habitual en normas y contratos. El AAA incluye requisitos más exigentes, que las propias pautas no recomiendan imponer como política general a sitios enteros, porque algunos contenidos no pueden cumplirlos todos.

Dos errores frecuentes. Primero, tratar el nivel como una calificación: «este libro es un 90 por ciento AA» no significa nada, porque un solo criterio incumplido puede dejar fuera a un grupo entero. Segundo, confundir nivel con calidad de lectura: un libro AA puede tener descripciones pobres que cumplen la letra. El nivel fija un suelo, no una aspiración.

### Qué añade EPUB Accessibility

Las pautas web no hablan de cómo se organiza un libro ni de cómo se anuncia lo que ofrece. Para eso está la especificación **EPUB Accessibility**, cuya versión 1.1 es recomendación del mismo consorcio desde octubre de 2024. Hay trabajo posterior de revisión, así que comprueba qué versión rige cuando declares conformidad.

La especificación pide, como mínimo, conformidad con WCAG 2.0 en nivel A, y recomienda con firmeza usar la versión más reciente de las pautas y alcanzar el nivel AA. Exige que toda la publicación cumpla el nivel declarado, cada documento de contenido por completo, y que no se use el mecanismo de sustitución de EPUB para esconder una versión alternativa en lugar de hacer conforme el contenido.

Añade además dos cosas propias del libro. Los **metadatos de accesibilidad**, obligatorios en parte, que informan de los modos de acceso, las características y los posibles peligros; tienen su propia clase. Y los requisitos sobre **paginación**: cuando el libro digital equivale a una edición impresa o fija, conviene incluir lista de páginas y marcas de salto, de modo que un estudiante pueda ir a la «página 84» que se cita en clase. Si se declara conformidad, se indica quién la evaluó.

La cadena de declaración tiene una forma fija, del tipo «EPUB Accessibility 1.1 - WCAG 2.2 Level AA», en un metadato específico. No la escribas si no puedes respaldarla.

### Traducir principios a decisiones

El paso difícil es convertir un principio en una decisión sobre tu libro. Un método útil es recorrer los materiales que contiene y preguntar por cada uno los cuatro principios.

**Texto.** ¿Se amplía y reajusta? ¿Tiene contraste? ¿Está el idioma declarado? **Encabezados y listas.** ¿Están marcados de verdad? **Imágenes.** ¿Tienen alternativa adecuada o están marcadas como decorativas? ¿Alguna contiene texto? **Gráficos.** ¿Se puede obtener el dato sin verlos? **Tablas.** ¿Cabeceras identificadas? ¿Se entienden leídas celda a celda? **Enlaces y notas.** ¿Se entiende el destino y se puede volver? **Audio y vídeo.** ¿Hay transcripción o subtítulos? ¿Se pueden detener? **Interacciones.** ¿Teclado, foco, errores explicados, sin atrapar? **Paquete.** ¿Válido, con metadatos veraces?

Este recorrido tiene una ventaja sobre leer la lista de criterios de principio a fin: te obliga a mirar tu libro. Después, cada pregunta se ancla en el criterio que corresponde.

### Aplicabilidad: «no aplica» también se justifica

Muchos criterios no aplican a un libro concreto. Si no hay audio, los criterios sobre subtítulos no aplican. Registrarlo importa: «no aplica porque la publicación no contiene audio ni vídeo» es información; dejar la casilla en blanco es ambiguo. Ten cuidado con las ausencias aparentes: un libro sin vídeo puede tener una animación incrustada que sí cuenta.

### Evidencia: qué hace reproducible una comprobación

Una comprobación es evidencia cuando otra persona puede repetirla y obtener lo mismo. Para eso necesita: qué archivo y versión, dónde, con qué herramienta o programa, qué se hizo y qué se observó. «Contraste correcto» no es evidencia. «Capítulo 2, rótulo de las tablas, color del texto y del fondo medidos con una herramienta de contraste, relación obtenida por encima de 4,5 a 1» lo es.

Las herramientas automáticas, como la comprobación de accesibilidad para EPUB que mantiene el consorcio DAISY, conocida como Ace, o los analizadores del navegador, detectan una parte de los problemas. El resto exige inspección y uso: escuchar, navegar con teclado, ampliar. Anota siempre qué vino de máquina y qué de persona.

### El mismo principio en tres formatos

Para afianzar la idea, mira cómo un solo principio se traduce de modo distinto según el soporte. Tomemos «perceptible» aplicado al calendario de siembra del libro.

En un EPUB de texto fluido, la traducción es una tabla con cabeceras, o una lista por hortaliza, que se reajusta al ancho y hereda los colores que el lector elija. En un PDF, la misma tabla necesita etiquetas y cabeceras identificadas, y además un contraste fijado de antemano porque el lector casi no podrá cambiarlo. En un audiolibro, la tabla deja de existir: hay que decidir cómo se narra, quizá agrupando por mes y leyendo cada grupo como una frase, y ofrecer el material aparte para quien quiera consultarlo. El principio es el mismo y la decisión cambia.

Esto explica por qué una lista de comprobación copiada de otro proyecto falla. Puede estar bien escrita y preguntar por cosas que tu formato resuelve solo, mientras omite la que tu formato rompe.

### Qué hacer cuando dos necesidades chocan

A veces una mejora para alguien complica a otra persona. Una descripción muy extensa ayuda a quien quiere todos los detalles y cansa a quien avanza deprisa. Un tema de alto contraste forzado ayuda a unos y deslumbra a otros. La respuesta habitual es ofrecer control en lugar de elegir por todos: descripción breve en la alternativa y larga en el texto, colores que el lector puede sustituir, animaciones que se pueden detener. Cuando no sea posible, registra la decisión y su razón, y vuelve a revisarla cuando tengas datos de personas usuarias.

### Quién responde de cada principio

En una editorial pequeña, los cuatro principios caen en manos distintas. La corrección de estilo puede cuidar el lenguaje y el idioma; el diseño, el contraste y la adaptación; la producción, el marcado y la validez; la autora o el autor, lo que cada imagen debe decir. Asignar responsables evita que la accesibilidad sea la tarea de la última persona que toca el archivo, cuando ya no queda plazo. Nora puede escribirlo en una tabla de una página y revisarla en cada proyecto.

### Cómo se lee un criterio: tres pasadas

Los criterios son frases densas, y leerlos una sola vez lleva a errores. Conviene hacer tres pasadas. En la primera, identifica el **sujeto**: ¿de qué contenido habla? Puede ser texto, imágenes de texto, componentes de interfaz, contenido que se mueve. En la segunda, identifica la **exigencia**: qué debe ocurrir, con qué umbral y en qué condiciones. En la tercera, identifica las **excepciones**: casos que la frase deja fuera, y lee las definiciones enlazadas, porque palabras corrientes como «grande», «mecanismo» o «esencial» tienen un sentido fijado.

Prueba con el criterio de redimensionar texto. Sujeto: el texto, salvo los subtítulos y las imágenes de texto. Exigencia: poder ampliarlo hasta el 200 por ciento sin tecnología de apoyo y sin perder contenido ni función. Excepciones: las ya dichas. Ahora aplícalo a tu EPUB: aumenta la letra al máximo que permita tu aplicación y mira si algo se corta, se superpone o desaparece. Un recuadro con altura fija es el sospechoso habitual, porque el texto crece y la caja no.

Haz lo mismo con el criterio sobre la secuencia con significado. Sujeto: cualquier contenido cuyo orden afecte al sentido. Exigencia: que la secuencia correcta se pueda determinar por programa. Lo que no dice es que todo deba tener un orden único: dos recetas independientes colocadas una al lado de otra pueden leerse en cualquier orden. Lo que no puede pasar es que los pasos de una receta se intercalen con los ingredientes de la otra.

Y con el uso del color. Sujeto: la información que se transmite, las acciones que se indican o los elementos que se distinguen. Exigencia: que el color no sea el único medio visual. Fíjate en que no prohíbe el color; pide una segunda señal. Un gráfico de líneas con colores distintos y, además, trazos o etiquetas distintas cumple y sigue siendo atractivo.

### Contenido de terceros y piezas heredadas

Un libro suele contener cosas que no hiciste: un mapa de otra institución, una infografía cedida, un reproductor de vídeo incrustado, una fuente comprada. La conformidad se declara sobre lo que el lector recibe, no sobre lo que tú produjiste. Si un mapa ajeno no tiene alternativa, el libro tiene una carencia, aunque la culpa no sea tuya.

Las soluciones son editoriales: pedir al titular una versión accesible o permiso para añadir descripción, sustituir el material, o acompañarlo de un texto que dé la misma información. Negocia esto al pedir los permisos, cuando todavía puedes elegir. Y revisa la fuente tipográfica: si su licencia permite incrustarla y sus caracteres se extraen bien.

En los libros heredados, el catálogo de años anteriores que se vuelve a vender, no suele ser posible arreglarlo todo de golpe. Ordena por uso y por demanda, documenta el estado de cada título y atiende primero lo que bloquea la lectura: texto extraíble, estructura, idioma y navegación. Un plan escrito con fechas es más útil que una promesa general.

### Diseño fijo frente a los principios

Un EPUB de diseño fijo conserva la posición de cada elemento, y eso tensa tres de los cuatro principios. En perceptible, el texto no se reajusta y el espaciado no se puede cambiar. En operable, ampliar obliga a desplazar la vista en dos direcciones. En comprensible, el orden de lectura de una doble página con textos dispersos puede no ser evidente. Algunas medidas ayudan, como mantener texto real, declarar un orden lógico, describir las ilustraciones y ofrecer narración o una versión de texto fluido, pero no convierten la página fija en un texto adaptable. Si el libro es un álbum ilustrado, la decisión puede ser razonable; lo que no lo es consiste en usar diseño fijo para una novela y prometer accesibilidad.

### Límites de las pautas y lo que hay más allá

Las pautas no cubren todas las necesidades, sobre todo algunas cognitivas y de aprendizaje, aunque ofrecen orientaciones adicionales. Cumplir no garantiza comprensión. Por eso las clases sobre pruebas con usuarios y sobre dislexia y baja visión complementan el marco con personas reales.

También hay que evitar el extremo contrario: esperar a la perfección para mejorar. Un libro con encabezados correctos, alternativas y contraste ya ayuda a muchas personas, aunque queden pendientes. Lo importante es decirlo con precisión.

![Secuencia de cinco pasos para evaluar una publicación: definir alcance, elegir criterios aplicables, probar, registrar evidencia y declarar con límites](../../../assets/diagramas/clases/26-10-3.svg)

El flujo resume la evaluación: el alcance va antes de las pruebas, porque sin decidir qué se evalúa no hay forma de terminar, y la declaración va al final, limitada por la evidencia. La conclusión es que la declaración es consecuencia del registro y no un texto publicitario redactado aparte. No vale como proceso de una sola pasada: cada corrección obliga a repetir las pruebas afectadas.

## Ejemplo guiado

### Caso 1: la respuesta de Nora a la biblioteca

El caso y los datos son inventados.

**Paso 1, alcance.** Nora escribe: «EPUB de texto fluido del libro sobre huertos, versión 1.2, objetivo WCAG 2.2 nivel AA según EPUB Accessibility 1.1. Incluye texto, veintidós fotografías, dos gráficos, una tabla de calendario y cuestionarios».

**Paso 2, materiales y preguntas.** Recorre el inventario. Fotografías: diez muestran síntomas de plagas, doce ambientan. Gráficos: barras de rendimiento por recipiente. Tabla: meses en columnas, hortalizas en filas, el momento de siembra marcado solo con color verde. Cuestionarios: arrastrar y soltar.

**Paso 3, probar.** Valida: el paquete es correcto. La herramienta automática señala ocho imágenes sin alternativa y un documento sin idioma. Con teclado, el cuestionario no responde. Escuchando la tabla, se oye «celda vacía» doce veces por fila, porque el color no dice nada. El contraste del texto de las leyendas, en gris claro, resulta por debajo del mínimo.

**Paso 4, registrar.** En su archivo escribe, por criterio: contenido no textual, no cumple, ocho imágenes sin alternativa, lista de archivos; uso del color, no cumple, calendario; teclado, no cumple, cuestionario del capítulo uno; contraste mínimo, no cumple, leyendas; idioma, no cumple, un documento; subtítulos, no aplica, no hay audio ni vídeo.

**Paso 5, corregir.** Añade alternativas y marca las ambientales como decorativas. En el calendario, escribe en cada celda la palabra «siembra» además del color. Cambia el cuestionario a desplegables nativos. Oscurece las leyendas. Declara el idioma.

**Paso 6, declarar.** Repite las pruebas. Quedan sin resolver las descripciones largas de los dos gráficos. A la biblioteca le escribe:

> «El EPUB se ha evaluado con criterios de WCAG 2.2 nivel AA según EPUB Accessibility 1.1, mediante validación automática, revisión manual y pruebas con teclado y lector de pantalla. Pendiente: descripciones extensas de dos gráficos, previstas para la próxima versión. Todavía no declaramos conformidad».

**Antes y después.** Antes, Nora habría escrito «es accesible» o no habría contestado. Después, la biblioteca sabe qué compra y Nora sabe qué debe terminar.

### Caso 2: un criterio bien leído y uno mal leído

Ficticio. Un colaborador propone: «El criterio de contraste no nos afecta porque el lector puede cambiar el tema». Nora lo analiza. Es cierto que muchas aplicaciones permiten cambiar colores, pero el criterio se aplica al contenido tal como se entrega, y un estilo que fija el color del texto puede no responder a los temas, o hacerlo dejando texto oscuro sobre fondo oscuro. La prueba es abrir en modo claro y oscuro. El resultado fue que las leyendas fijadas en gris desaparecían en el modo oscuro. La objeción estaba mal razonada y la comprobación la resolvió.

Segundo argumento del colaborador: «La tabla es una excepción de reajuste». Aquí tiene parte de razón: las tablas de datos están exceptuadas del requisito de no desplazarse en dos direcciones. Pero la excepción no alcanza a las cabeceras ni al uso del color. Leer una excepción significa leer qué cubre exactamente y nada más.

## Práctica

### Taller: tu lista de comprobación

**Materiales.** Un EPUB propio o de práctica con al menos imágenes, una tabla y enlaces; un lector de EPUB; un validador; una herramienta de contraste; si puedes, una herramienta de comprobación de accesibilidad y un lector de pantalla.

**Tiempo.** Unas tres horas.

1. **Alcance (15 min).** En `lista-wcag-epub.md` escribe título, versión, nivel perseguido y versión de las pautas.
2. **Inventario (20 min).** Cuenta imágenes, tablas, enlaces, notas, interacciones, audio y vídeo.
3. **Selección de criterios (30 min).** Elige al menos doce criterios, de los cuatro principios, consultando el texto oficial. Marca los que no aplican con razón.
4. **Pruebas automáticas (20 min).** Valida y pasa la herramienta disponible. Copia los hallazgos.
5. **Pruebas manuales (60 min).** Teclado, ampliación al 200 por ciento, modo oscuro, escucha de una tabla y de un capítulo.
6. **Registro y corrección (30 min).** Para cada criterio: cumple, no cumple o no aplica, evidencia y acción.
7. **Declaración (10 min).** Redacta un párrafo con alcance, método y pendientes.

**Entregables.** `lista-wcag-epub.md` y, si corregiste algo, el EPUB actualizado con nombre de versión distinto.

### Variante de revisión cruzada

Intercambia la lista con una compañera y repite tres de sus comprobaciones solo con lo que ella escribió. Cada vez que no puedas, falta evidencia.

## Ejercicios

### 1. Un problema, un principio

Clasifica: (a) una infografía sin alternativa; (b) un menú que solo se abre al pasar el ratón; (c) instrucciones como «pulsa el botón verde»; (d) un botón dibujado que el lector de pantalla no anuncia; (e) un capítulo en inglés declarado como español.

**Criterio:** principio y razón. **Solución comentada:** (a) perceptible; (b) operable, y también perceptible si el contenido queda oculto; (c) perceptible, porque depende del color; (d) robusto; (e) comprensible.

### 2. Reescribir un criterio

Elige tres criterios y explícalos con un ejemplo de libro, sin copiar el texto oficial.

**Criterio:** otra persona identifica un caso que cumple y otro que no. **Pista:** si no puedes imaginar el que no cumple, todavía no lo entiendes.

### 3. No aplica

Escribe cuatro justificaciones de «no aplica» para un libro solo de texto.

**Criterio:** cada una nombra el elemento ausente. **Pista:** revisa que no haya imágenes de separación con texto.

### 4. Detectar la excepción

Busca en el texto oficial el criterio de reajuste y enumera qué contenidos exceptúa.

**Criterio:** la lista coincide con la fuente y das un ejemplo de algo que parece exceptuado y no lo está. **Pista:** una cuadrícula de maquetación de una revista no es una tabla de datos.

### 5. Declaración mal redactada

Corrige: «Libro 100 por cien accesible para todos».

**Criterio:** incluye alcance, método, nivel o su ausencia y pendientes. **Solución:** algo como «Evaluado con los criterios indicados; pendiente la descripción de dos gráficos; escríbenos si encuentras una barrera».

### 6. Priorizar

Ordena cinco fallos imaginarios por gravedad.

**Criterio:** la gravedad se justifica por el efecto en una persona y una tarea, no por el esfuerzo de arreglo. **Pista:** un cuestionario imposible de responder pesa más que un título de ventana incompleto.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| «El libro cumple porque el validador no da errores» | Confundir validez con accesibilidad | Probar criterios con inspección y uso |
| Se declara AA con criterios sin revisar | El nivel se toma como etiqueta | Revisar todos los A y AA aplicables o no declararlo |
| Lista llena de «sí» sin explicación | Falta evidencia | Anotar lugar, método y resultado |
| Se ignoran las interacciones | Se evalúa como libro de texto | Inventariar antes de elegir criterios |
| Se citan versiones de memoria | La norma cambia | Consultar la fuente y anotar fecha |
| Se da por hecha una excepción | Lectura parcial del criterio | Leer qué cubre exactamente |

El error más grave es declarar un nivel que no se puede respaldar. Además de engañar a quien compra, puede tener consecuencias contractuales o legales según el caso. El segundo es revisar solo lo que se te ocurre: el inventario de materiales y los cuatro principios existen para corregir ese sesgo.

## Autoevaluación

**1. ¿Cuáles son los cuatro principios y qué pregunta hace cada uno?**

<details><summary>Respuesta</summary>

Perceptible, si la información llega a los sentidos disponibles; operable, si se puede usar sin depender de un medio concreto; comprensible, si se entiende y se comporta de forma previsible; robusto, si los programas lo interpretan de manera fiable.

</details>

**2. ¿Por qué se evalúan criterios y no técnicas?**

<details><summary>Respuesta</summary>

Porque los criterios describen el resultado exigible y las técnicas son formas posibles de lograrlo. Se puede cumplir por otro camino o aplicar una técnica sin conseguir el resultado.

</details>

**3. ¿Qué se necesita para declarar nivel AA?**

<details><summary>Respuesta</summary>

Cumplir todos los criterios de nivel A y AA aplicables al contenido completo declarado. Un porcentaje no sirve.

</details>

**4. ¿Qué añade EPUB Accessibility sobre las pautas web?**

<details><summary>Respuesta</summary>

Aplicación al conjunto de la publicación, metadatos de accesibilidad, requisitos de paginación cuando hay equivalente impreso y reglas para declarar conformidad e identificar al evaluador.

</details>

**5. Un libro no tiene audio. ¿Cómo registras los criterios de subtítulos?**

<details><summary>Respuesta</summary>

Como no aplica, con la razón: la publicación no contiene audio ni vídeo. Dejarlo vacío no informa.

</details>

**6. Un calendario usa solo color. ¿Qué principio se rompe y cómo se arregla?**

<details><summary>Respuesta</summary>

Perceptible, porque la información depende de percibir el color. Se añade una palabra, símbolo con texto equivalente o patrón, de modo que el dato exista también sin color.

</details>

**7. ¿Cumplir las pautas garantiza que cualquier persona pueda leer el libro?**

<details><summary>Respuesta</summary>

No. Las pautas fijan un suelo y no cubren todas las necesidades. Las pruebas con personas usuarias revelan problemas que los criterios no anticipan.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Principio | principle | Cada una de las cuatro grandes cualidades que debe tener un contenido accesible. |
| Pauta | guideline | Objetivo general dentro de un principio. |
| Criterio de conformidad | success criterion | Afirmación evaluable con un nivel asignado. |
| Nivel de conformidad | conformance level | Conjunto acumulativo de criterios: A, AA o AAA. |
| Técnica | technique | Forma orientativa de cumplir un criterio. |
| EPUB Accessibility | EPUB Accessibility | Especificación que aplica las pautas al libro y exige metadatos. |
| Declaración de conformidad | conformance claim | Afirmación formal de que la publicación cumple un estándar y nivel. |
| Foco | focus | Elemento que recibe en ese momento las acciones del teclado. |

## Evidencia y criterio de aceptación

El artefacto es `lista-wcag-epub.md`.

Lista de verificación:

- Indica título, versión, alcance y versión de las pautas.
- Incluye un inventario de materiales del libro.
- Contiene criterios de los cuatro principios.
- Cada resultado tiene evidencia reproducible.
- Los «no aplica» están justificados.
- La declaración final no supera la evidencia.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Selección | Criterios genéricos sin relación con el libro | Aplicables y de los cuatro principios | Además justifica exclusiones y excepciones |
| Evidencia | Solo «sí» y «no» | Lugar, método y resultado | Repetible por otra persona sin preguntas |
| Declaración | Publicitaria o absoluta | Alcance, método y pendientes | Añade plan de mejora con prioridades |

## Límites

La clase resume y no sustituye la lectura de las especificaciones. Los criterios tienen definiciones, excepciones y notas que importan, y la redacción en inglés es la de referencia; si usas una traducción, contrástala. Las versiones cambian: anota la fecha de consulta.

Las obligaciones legales dependen de la ley aplicable y del tipo de servicio, y esto no es asesoría legal. La clase sobre normativa ofrece un panorama, también orientativo.

Sobre la inteligencia artificial: una herramienta puede ayudarte a explicar un criterio o a redactar una lista, pero a veces inventa números de criterios o niveles. Comprueba cada referencia en la fuente oficial y declara el uso. Sobre ética, no presentes una declaración como certificación independiente si la evaluaste tú. Sobre derechos, evalúa obras ajenas solo con permiso o licencia que lo permita cuando vayas a difundir el informe.

### ¿Puedo declarar conformidad yo mismo?

La especificación admite que se indique quién evaluó, sin exigir un tercero. Aun así, di que es una autoevaluación y con qué método. Algunos clientes o programas pueden pedir certificación externa.

## Fuentes

- W3C, *Web Content Accessibility Guidelines (WCAG) 2.2*, https://www.w3.org/TR/WCAG22/ . Qué respalda: principios, criterios citados, umbrales de contraste y reajuste, niveles (oficial, consultada el 2026-12-26).
- W3C, *EPUB Accessibility 1.1*, https://www.w3.org/TR/epub-a11y-11/ . Qué respalda: mínimo de conformidad, metadatos, paginación y declaración (oficial, consultada el 2026-12-26).
- W3C, *EPUB Accessibility 1.2*, historial de publicación, https://www.w3.org/standards/history/epub-a11y-12/ . Qué respalda: que existe una versión posterior en fase de recomendación candidata; comprueba cuál está vigente antes de declarar conformidad (oficial, consultada el 2026-12-26 mediante búsqueda web).
- W3C, Web Accessibility Initiative, *Accessibility Principles*, https://www.w3.org/WAI/fundamentals/accessibility-principles/ . Qué respalda: la explicación de los cuatro principios (oficial, consultada el 2026-12-26).
- W3C, *Understanding Success Criterion 1.4.3: Contrast (Minimum)*, https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html . Qué respalda: la definición de texto grande (oficial, consultada el 2026-12-26).
- DAISY Consortium, *Ace by DAISY*. Qué respalda: la existencia de una herramienta de comprobación automática de accesibilidad para EPUB (sugerida, no consultada en esta versión).
- ISO/IEC 40500, directrices de accesibilidad para el contenido web. Qué respalda: la adopción de las pautas como norma internacional; comprobar a qué versión corresponde la edición vigente (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Esta clase organiza lo que ya hiciste en CSS para ebooks y compatibilidad en lectores, Navegación, tabla de contenido y landmarks, Validación con EPUBCheck y PDF accesible, y prepara las que siguen: Estructura semántica y orden de lectura, Lectores de pantalla y pruebas con usuarios, Metadatos de accesibilidad y Normativa de accesibilidad: European Accessibility Act y otras.

La siguiente es Texto alternativo y descripciones de imágenes. Es el criterio que todos conocen y el que más se cumple solo de nombre. Guarda tu lista: el apartado de imágenes será el primero que revisarás con más exigencia.

---

<div align="center">

**[← Clase 26.09](../../26/09/README.md) · [📘 Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.11 →](../../26/11/README.md)**

[⏮ Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [Bloque 27 ⏭](../../../partes/27-metadatos-identificadores-y-descubribilidad.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
