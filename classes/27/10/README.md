<div align="center">

# 📗 Clase 27.10 — Palabras clave y categorías en tiendas

**Bloque 27 · Metadatos, identificadores y descubribilidad · clase 10 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 27.09](../../27/09/README.md) · [📘 Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 27.11 →](../../27/11/README.md)**

[⏮ Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [Bloque 28 ⏭](../../../partes/28-publicacion-cientifica-y-editorial-academica.md)

</div>

---

**Roles que más usan esta parte:** [Redactor/a y copywriter](../../../roles/redactor-copywriter.md) · [Indexador/a y documentalista](../../../roles/indexador-documentalista.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md) · [Especialista en metadatos e ONIX](../../../roles/especialista-metadatos-onix.md) · [Bibliotecario/a y catalogador/a](../../../roles/bibliotecario-catalogador.md)

## Antes de empezar

Ya sabes clasificar un libro con materias codificadas y enviar datos en ONIX. Ahora bajas al terreno de la tienda en línea, donde además de las materias existen categorías propias y campos de palabras clave que quien publica rellena en texto libre. No necesitas herramientas de pago ni conocer publicidad.

El caso conductor es inventado. Sofía Bermúdez publica su recetario *Cocina de huerta sin prisas* en una tienda digital. En el campo de palabras clave ha escrito: «el mejor recetario, gratis, cocina, libro, Sofía Bermúdez, vegano, superventas». Dos semanas después su libro no aparece cuando alguien busca «recetas de temporada sin carne», y una de sus entradas fue rechazada por la tienda. Julia, su editora, le propone volver a empezar pensando en quien cocina.

Al terminar tendrás una lista justificada de siete palabras clave y dos categorías para un título, con la fecha de consulta de las reglas que aplicaste.

## Resultados de aprendizaje

Al terminar podrás:

1. Distinguir materia codificada, categoría de tienda y palabra clave.
2. Construir palabras clave a partir de cómo busca una persona concreta.
3. Elegir categorías coherentes con el contenido.
4. Identificar términos repetidos, engañosos o prohibidos.
5. Consultar y fechar las reglas vigentes de una tienda.
6. Evaluar resultados sin atribuirles causas que no puedes demostrar.
7. Documentar cambios para poder deshacerlos.

## Por qué importa

Quien no conoce tu libro no lo busca por su título. Busca por lo que necesita: «recetas para aprovechar calabaza», «novela sobre contrabando en un puerto», «libro para aprender a encuadernar en casa». Las palabras clave y las categorías son la forma de conectar ese lenguaje con tu obra. Si prometen lo que el libro no da, la persona llega, se decepciona y se va; y la tienda puede sancionar el registro.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Categoría | Estante fijado por la tienda | Decide junto a qué libros te muestran |
| Palabra clave | Frase libre relacionada con la búsqueda | Acerca el libro a quien describe su necesidad |
| Veracidad | Ajuste al contenido | Evita engaño y sanciones |
| Reglas | Políticas que cambian | Obligan a fechar y verificar |
| Seguimiento | Registro de cambios | Permite aprender sin adivinar |

## La idea, paso a paso

### Tres cosas que parecen lo mismo

![Tres columnas que comparan la materia codificada, la categoría de una tienda y la palabra clave que escribe quien publica](../../../assets/diagramas/clases/27-10-1.svg)

Las columnas muestran que comparten una intención, ayudar a encontrar, y difieren en quién define el vocabulario y para quién. La conclusión es que no basta con una de las tres. Deja de valer si se cree que las categorías de una tienda son las materias que enviaste: muchas tiendas traducen códigos a sus propios estantes con reglas internas, y añaden campos que no existen en tus datos.

La **materia** es la que viste en Thema o BISAC: estable, codificada, compartida. La **categoría** es el estante de una tienda: nombres locales, jerarquía propia, número máximo de selecciones que la tienda permite. La **palabra clave** es texto que tú escribes, pensado para que coincida con lo que teclea una persona; las reglas sobre cómo puede escribirse las fija cada tienda.

### Qué hace una tienda con tus términos

No conoces el funcionamiento interno de los buscadores de las tiendas, y conviene no afirmar lo que nadie ha publicado. Sí sabes lo que la tienda declara. La ayuda de Amazon KDP, consultada el 26 de diciembre de 2026, indica que puedes usar hasta siete palabras o frases clave y desaconseja o prohíbe varias cosas: repetir información ya presente en otros metadatos como el título o los nombres de quienes contribuyen; repetir palabras que ya están en las categorías; afirmaciones subjetivas de calidad; referencias temporales como «nuevo» o «en oferta»; términos demasiado comunes como «libro»; faltas de ortografía; variantes de espacios, puntuación, mayúsculas o plural; contenido engañoso, como nombres de autores sin relación; marcas ajenas; comillas; nombres de programas de la tienda; y etiquetas de código. La misma fuente advierte de tolerancia cero hacia los metadatos pensados para promocionar o engañar.

La ayuda también indica que puedes elegir **tres categorías** por libro, que las categorías disponibles cambian según el mercado y el formato y que los cambios se revisan antes de publicarse y pueden tardar hasta 72 horas. Verifica vigencia: estas condiciones pueden cambiar y otras tiendas tienen reglas distintas.

Esta clase pide dos categorías, menos del máximo, para obligarte a priorizar. Añadir una tercera solo tiene sentido si es tan cierta como las otras.

### Empezar por la persona

La lista no empieza por tus palabras favoritas sino por quien busca. Describe en una frase a la persona y su situación: «alguien que acaba de recibir una caja de verduras de una huerta y no sabe qué hacer con la calabaza». De ahí salen frases naturales: «recetas con calabaza», «cocina de temporada», «aprovechar verduras de la huerta». No son las palabras que usarías en una contracubierta, sino las que alguien teclea con prisa.

Haz lo mismo con dos o tres perfiles distintos: quien busca un regalo para alguien que empezó a comer sin carne; quien cocina para niñas; quien quiere menús sencillos entre semana. Cada perfil aporta un par de frases; luego se filtran.

![Secuencia de seis pasos para construir una lista de palabras clave a partir de situaciones reales de búsqueda](../../../assets/diagramas/clases/27-10-2.svg)

El flujo pone la verificación contra el libro antes de cargar. La conclusión es que una frase atractiva que el libro no cumple es peor que no tenerla. Deja de valer si se considera un proceso único: la lista se revisa cuando cambian el libro, las reglas o el comportamiento de la demanda.

### Frases antes que palabras sueltas

Una palabra suelta como «cocina» compite con una enorme cantidad de libros y dice poco. Una frase como «recetas vegetarianas de temporada» describe una intención y filtra mejor. La ayuda de KDP señala además que combinar palabras en el orden lógico importa: se busca «ciencia ficción militar» y no al revés. No fuerces un orden raro por incluir más términos.

Cada caja tiene un límite de caracteres que puede cambiar; consulta la pantalla actual. No uses comas como atajo para meter diez temas en una caja sin saber cómo la interpreta la tienda.

### Qué descartar y por qué

![Cuatro cuadrantes que cruzan si un término es específico con si describe de verdad el libro, para decidir qué conservar](../../../assets/diagramas/clases/27-10-3.svg)

El cuadro cruza especificidad y veracidad. La conclusión es que la veracidad es la condición previa: lo falso se elimina aunque sea muy buscado. No vale para ordenar entre términos veraces y específicos, donde decide la prioridad de tu lectora.

En la lista original de Sofía, «el mejor recetario» es una afirmación subjetiva; «gratis» puede ser falso y además temporal; «libro» es genérico; «Sofía Bermúdez» ya está en la autoría; «superventas» es una afirmación sin fuente; y «vegano» era impreciso como único término si no todas las recetas lo son. Quedan sin representar temporada, huerta y aprovechamiento, que es lo que su libro ofrece.

### Elegir categorías

La categoría define la compañía. Antes de elegir, mira qué libros aparecen en ese estante y pregúntate si el tuyo encajaría. Si es un recetario vegetariano, una categoría de cocina vegetariana es coherente; una de salud no, a menos que el libro trate la salud con fundamento.

Elegir un estante poco concurrido solo por destacar es una tentación; si no describe el contenido, engaña. Algunas tiendas revisan y mueven los libros que no corresponden.

En libros híbridos, elige una categoría principal según la función y una segunda que represente otro uso real. Si el recetario contiene relatos familiares breves, una categoría de memorias no describe la función.

### El mercado y el idioma

Las categorías y las búsquedas cambian entre países. «Verduras» y «hortalizas» pueden no usarse igual; «coche» y «auto» tampoco. Si vendes en varios mercados, construye la lista por mercado y con su lengua, sin traducir mecánicamente. Pregunta a una persona de allí cuando puedas.

### Sin atajos: no uses nombres ni marcas ajenas

Poner el nombre de otra autora o el título de un libro famoso para atraer a sus lectores es una mala práctica y, en la fuente consultada, está expresamente desaconsejada. Además del riesgo de sanción, puede tener consecuencias legales según la ley aplicable; esto no es asesoría legal. Las comparaciones honestas («para quienes disfrutan la cocina de temporada») pertenecen a la descripción y deben cumplir las reglas del canal.

### Aprender sin adivinar

Cambiar la lista y observar ventas no demuestra causa: también influyen precio, estación, reseñas, promoción y distribución. Para aprender algo, cambia pocas cosas cada vez, anota la fecha, espera un periodo razonable y compara con cuidado. Si no tienes datos suficientes, di que no puedes concluir. Las cifras de volumen de búsqueda que ofrecen algunas herramientas de terceros son estimaciones; no las trates como datos oficiales de la tienda.

### Registro de cambios

Lleva una hoja: fecha, mercado, campo, valor anterior, valor nuevo, razón, fuente de la regla y resultado observado. Esa hoja permite volver atrás y explicar a una autora por qué se cambió algo.

### Qué pide cada rol

La autora conoce a sus lectores y las palabras que usan; la editora verifica que se cumplan; quien comercializa conoce el canal y sus reglas; la librera puede decir cómo preguntan las personas en el mostrador, una fuente de lenguaje natural que muchas veces se desperdicia.

### De la palabra al momento de lectura

Además del tema, las personas buscan por **situación**: para aprender desde cero, para regalar, para leer en el transporte, para cocinar en poco tiempo. Las palabras de situación son valiosas cuando el libro las cumple de verdad. Un recetario con muchos platos de horno largo no es «rápido» aunque algunas recetas lo sean; un manual avanzado no es «para principiantes». Antes de usar una palabra de situación, mira el índice y cuenta qué proporción del libro la cumple. Si es minoritaria, quizá merezca mención en la descripción, no una caja completa.

Del mismo modo, el **público** debe declararse con cuidado. Poner «niños» porque una niña podría ayudar a cocinar no hace infantil el libro. La edad y el público objetivo suelen tener campos propios, y las tiendas pueden restringir categorías según ellos.

### Cómo comprobar la lista antes de cargarla

Pide a una persona que no haya leído el libro que escriba las frases con las que buscaría algo así, sin ver tu lista. Compara: las coincidencias son buenas señales; las frases que ella usa y tú no, candidatas; las tuyas que nadie usaría, sospechosas. Con dos o tres personas tendrás un contraste útil, sin presentar esas pocas respuestas como si fueran una muestra representativa del mercado.

También puedes escribir tus candidatas en la barra de búsqueda de la tienda y observar qué sugerencias ofrece y qué libros salen. Las sugerencias dependen de tu historial, ubicación y momento, así que usa una ventana sin sesión si puedes y anota las condiciones. Sirven para descubrir lenguaje, no para prometer resultados.

### Cuando la tienda rechaza o modifica

Si la tienda rechaza una palabra clave o cambia tu categoría, lee el aviso completo y compara tu texto con la regla citada. No respondas cambiando sinónimos hasta que pase: si la palabra era engañosa, un sinónimo engaña igual. Corrige el fondo, registra el cambio y, si crees que la regla no aplica, usa el canal de reclamación que la tienda ofrezca, explicando con datos del libro.

### Escuchar el lenguaje de la librería y de la biblioteca

Los mejores términos rara vez salen de una pantalla. Una librera que atiende el mostrador oye cómo piden las cosas quienes no saben el título: «algo para aprender a cocinar verduras sin aburrirme», «una novela de época que transcurra junto al mar». Una bibliotecaria oye preguntas parecidas y conoce cómo se formulan en distintas edades. Pide cinco minutos de conversación y anota las frases tal como se dicen, sin corregirlas. Luego distingue la frase de la persona de su intención: tal vez diga «algo ligero» y quiera decir capítulos cortos, no un tema frívolo.

Las reseñas y preguntas públicas sobre libros parecidos también muestran vocabulario, pero úsalas con prudencia. No copies frases de otras personas, no recojas datos personales y no traslades a tu ficha elogios ajenos. Lo que te interesa es entender qué cosas las personas consideran relevantes.

### El título, el subtítulo y las palabras clave no compiten

El título es la identidad del libro y debe reproducir lo que figura en la cubierta. No lo conviertas en un contenedor de términos: la ayuda de la plataforma consultada indica que el campo de título debe contener solo el título real y prohíbe palabras genéricas repetidas y referencias promocionales. El subtítulo puede aclarar el contenido si el libro lo lleva realmente, y título y subtítulo juntos tienen un límite de longitud en esa plataforma. Un subtítulo inventado para atraer búsquedas, que no está en la cubierta, crea una ficha que contradice al objeto.

Por tanto, el trabajo de búsqueda se hace en las palabras clave, las categorías y la descripción. Cada espacio tiene su función, y cuando intentas resolver todo en el título acabas con un título ilegible y una ficha que la tienda puede rechazar.

### Palabras que no son palabras de búsqueda

Algunos términos son metadatos, pero de otra clase. El formato, el número de páginas, el público, la lengua y la serie tienen sus propios campos. Repetirlos como palabras clave rara vez aporta. Las afirmaciones sobre premios deben tener su lugar previsto y ser verificables. Los descuentos y fechas no se escriben en palabras clave, porque caducan y la tienda lo desaconseja.

Antes de añadir una frase, pregunta: ¿está ya en otro campo?, ¿es cierta?, ¿alguien la teclearía?, ¿ayuda a distinguir este libro de muchos otros? Cuatro preguntas cortas eliminan la mayoría del ruido.

### Ética de la descubribilidad

Descubrir es ayudar a que quien necesita algo lo encuentre, no atraer a cualquiera. Cada persona que llega buscando otra cosa pierde tiempo y confianza. Además, los trucos, como insertar nombres de moda ajenos al libro, dañan a otras autoras y al conjunto del catálogo. El éxito de una lista no se mide en visitas, sino en que las personas que llegan reconozcan lo que esperaban. Si una descripción y una lista son honestas, las reseñas tenderán a hablar de lo que el libro ofrece y no de lo que prometía y no dio.

Cuando el libro trata temas sensibles, como salud, infancia o dinero, extrema la prudencia: no sugieras que cura, que garantiza o que sustituye a un profesional. Una palabra clave como «dieta para curar» en un recetario sería una afirmación sanitaria sin base.

### Cuántas veces y cuándo revisar

Revisa la lista cuando: se publique una edición nueva; cambien las reglas de la tienda; el libro pierda o gane contenido; o detectes que las frases no se corresponden con lo que se pregunta. Programa además una revisión periódica, por ejemplo cada seis meses, para comprobar vigencia. No cambies todo a la vez ni por impulso después de una semana sin ventas: los cambios frecuentes impiden aprender algo.

### Un método para priorizar

Cuando tengas veinte candidatas, puntúa cada una en tres criterios del uno al tres: qué tan cierta es para el libro entero, qué tan probable es que alguien la escriba y qué tan bien distingue tu libro de otros. No es una medición científica, sino una forma de explicar tus preferencias. Elimina cualquiera con un uno en veracidad. Entre el resto, escoge siete que cubran perfiles distintos en lugar de siete variantes de la misma idea. Si tres de las candidatas son «recetas de otoño», «cocina de otoño» y «platos otoñales», conserva una y libera dos espacios para otras necesidades.

### El libro físico y el escaparate digital

Las mismas frases pueden servir a una librería física que publica su catálogo en línea, pero ahí cambian las reglas. Muchas tiendas propias de librerías toman los datos que les envía la distribuidora, sin campo de palabras clave a tu alcance. En ese caso, tu influencia pasa por la materia, el subtítulo real y la descripción. Antes de dedicar horas a una lista, pregunta qué canales aceptan palabras clave y cuáles solo reciben lo que ya viaja en tus envíos. Ese inventario evita trabajo que nunca llegará a ninguna parte.

También hay canales donde el libro no se vende, como un catálogo universitario o una guía de actividades. Allí las palabras clave pueden tener otra finalidad, ayudar a investigadores o docentes, y conviene un lenguaje distinto, más técnico, sin perder la claridad.

### Qué aprender de las preguntas que llegan

Cada mensaje de una lectora, cada pregunta en una presentación o en el puesto de una feria, es una pista sobre cómo se entiende tu libro. Si varias personas preguntan si las recetas llevan gluten y el libro lo indica, ese dato merece presencia clara, donde corresponda, y no como reclamo si es parcial. Si preguntan algo que el libro no ofrece, anota que la lista y la descripción deben evitar sugerirlo. Lleva un cuaderno de preguntas y revísalo antes de cada actualización. Es la fuente más barata y más honesta de lenguaje que tendrás.

### Un ejemplo de juicio difícil

Imagina un libro de jardinería que incluye un capítulo de diez páginas sobre abejas. «Apicultura» sería un término específico y atractivo. ¿Debe entrar? Si alguien busca apicultura y encuentra diez páginas sobre cómo atraer abejas al jardín, se sentirá engañado. La respuesta prudente es usar «flores para atraer abejas» o «jardín para polinizadores», que describe el contenido real, y reservar la palabra «apicultura» para libros que la enseñen. Fíjate en que la diferencia está en la promesa: una frase que dice qué encontrará la persona es mejor que una que nombra un campo entero.

### Cuando la autora insiste en una palabra

Con frecuencia la autora pide una palabra de moda que no encaja. No la descartes con un gesto: explica qué espera encontrar quien la teclea y compara con el índice. Si aun así insiste, propón una prueba de lectura: tres personas leen el índice y dicen si esa palabra les parece justa. Cuando el desacuerdo persiste, la responsabilidad del registro es de quien publica, que debe poder justificar cada término ante la tienda y ante la lectora.

### Relacionar los tres campos

Revisa en conjunto la materia, las categorías y las palabras clave. Si la materia dice cocina vegetariana, las categorías apuntan a cocina vegetariana y las palabras hablan de temporada y aprovechamiento, el conjunto cuenta una historia coherente. Si la materia dice memorias y las palabras dicen dietas, algo está mal. Una prueba rápida: lee las tres líneas seguidas a una persona que no conoce el libro y pregúntale de qué trata. Si su respuesta coincide con la realidad, el conjunto funciona; si no, busca el campo que la desvió.

### Qué no hacer cuando las ventas no llegan

La ansiedad empuja a cambiar la lista cada semana y a probar términos cada vez más amplios, hasta acabar con una ficha que no describe nada. Antes de tocar las palabras, comprueba lo básico: ¿el libro está disponible y con precio correcto?, ¿la cubierta se ve bien en miniatura?, ¿la descripción explica qué es en las primeras líneas?, ¿las categorías son las que pensabas?, ¿alguien fuera de tu círculo sabe que existe? Si alguna respuesta es no, el problema probablemente no está en las palabras clave. Ninguna lista compensa un libro que no está donde se busca o que nadie conoce todavía.

Cuando decidas cambiar, anota la hipótesis: «creo que las frases sobre temporada no se usan; las sustituyo por frases sobre ingredientes». Una hipótesis escrita permite aprender aunque el resultado sea nulo, porque sabes qué probaste y puedes descartar la idea.

### La lista como parte de la ficha maestra

Guarda la lista dentro de tu ficha maestra, con una columna por mercado y por canal, y con la fecha de la última revisión. Si usas un envío ONIX o una plataforma que admite palabras, genera la versión desde allí, para que una corrección no se quede solo en un sitio. Cuando cambie el libro, por ejemplo al añadir un capítulo, revisa la lista en el mismo acto que actualizas la descripción y las materias. Así los tres campos envejecen juntos y no se contradicen.

Si trabajan varias personas, decidid quién aprueba los cambios. Sin un responsable, cada quien añade su palabra favorita y la lista deja de tener criterio.

### Cómo presentar la lista a una autora

Entrega la tabla con tres columnas visibles: la frase, la situación de la lectora a la que responde y la prueba en el libro, como el número de recetas o el capítulo. Añade una cuarta con lo descartado y la razón. Así la conversación deja de ser «me gusta» o «no me gusta» y pasa a ser «¿es cierto y a quién ayuda?». Muchas propuestas de la autora resultan valiosas cuando se traducen a una frase que describe una situación real; otras caen solas cuando se busca la prueba y no aparece.

Explica también lo que la lista no puede hacer. No garantiza posiciones, no sustituye la promoción ni las reseñas y no puede anticipar cambios en las reglas. Dicho al principio, evita decepciones después y protege la relación de trabajo.

### Revisión por una segunda persona

Antes de cargar, pide a alguien del equipo que actúe como abogada del diablo: que busque en cada frase la promesa más fuerte que podría entenderse y pregunte si el libro la cumple. «Fáciles» se entiende como accesibles para principiantes; «rápidas», como listas en poco tiempo; «completas», como que no falta nada importante. Cada una es una promesa. Quien escribe la lista tiende a leer sus palabras con benevolencia; la segunda lectora, no. Ese contraste, de pocos minutos, evita buena parte de los problemas.

### Un ejercicio de diez minutos antes de cada actualización

Antes de guardar cambios, lee la ficha como si fueras alguien que nunca oyó hablar del libro. ¿Qué crees que vas a recibir? Escribe la respuesta en dos líneas y compárala con lo que el libro entrega de verdad. Si hay distancia, ajusta la palabra, la categoría o la descripción que la causó. Este gesto, sencillo y barato, detecta promesas excesivas que una lista de reglas no captura, porque las reglas dicen qué está prohibido, pero no si el conjunto engaña un poco por acumulación.

Apunta también la fecha del ejercicio. Si dentro de seis meses alguien pregunta por qué una frase está ahí, podrá ver que se comprobó contra el libro y no se puso por costumbre ni por copiar la ficha de otro título parecido del mismo catálogo. Esa memoria del criterio es lo que hace que la lista siga siendo tuya cuando otra persona la herede y tenga que defender cada término ante la tienda o ante la autora sin tener que recurrir a la memoria de nadie.

## Ejemplo guiado

### Caso 1: el recetario de Sofía

Todo es ficticio.

**Paso 1: perfiles.** (a) Persona con una caja de verduras semanal; (b) persona que dejó la carne y quiere platos caseros; (c) quien quiere cocinar según la estación.

**Paso 2: frases.** «recetas con verduras de temporada», «cocina vegetariana casera», «aprovechar verduras de la huerta», «recetas de otoño sin carne», «menús sencillos vegetarianos», «recetas con calabaza y legumbres», «cocina de la abuela con verduras», «platos veganos fáciles».

**Paso 3: contraste.** Cuarenta y ocho de ochenta recetas son veganas, así que «veganos» es verdad para una parte y puede usarse si no se presenta como libro entero vegano. «Cocina de la abuela» es cierto en los relatos, pero la frase es poco buscada en su mercado según la librera; se descarta. «Menús sencillos» requiere comprobar: el libro no tiene menús semanales. Se descarta.

**Paso 4: siete palabras clave.**

| Palabra clave | Razón |
| --- | --- |
| recetas con verduras de temporada | Describe la estructura por estaciones |
| cocina vegetariana casera | Tono y función del libro |
| aprovechar verduras de huerta | Problema de la persona con la caja semanal |
| recetas de otoño sin carne | Intención concreta de una parte del libro |
| platos veganos fáciles | Cierto para muchas recetas, sin decir «todo vegano» |
| legumbres y calabaza | Ingredientes centrales del índice |
| cocina de estación para principiantes | Se comprobó que las técnicas son básicas |

**Paso 5: dos categorías.** Cocina vegetariana (principal) y cocina de temporada o por ingredientes, según existan en la tienda del mercado; se anota el nombre exacto que muestre la pantalla.

**Paso 6: fecha y fuente.** Reglas consultadas el 26 de diciembre de 2026 en la ayuda de la plataforma.

**Antes y después.**

> Antes: el mejor recetario, gratis, cocina, libro, Sofía Bermúdez, vegano, superventas.
>
> Después: siete frases que describen lo que el libro contiene y quién lo usaría.

### Caso 2: un resultado que no se puede interpretar

Ficticio. Dos semanas después del cambio, las ventas suben. Sofía concluye que fueron las palabras. Julia revisa el calendario: en la misma semana salió una entrevista en la radio local. No puede separar los efectos. Anota: «cambio de palabras el día tal; entrevista el día tal; sin conclusión sobre causa». Seguirá observando con menos cambios simultáneos.

### Caso 3: el mismo libro en otro mercado

Ficticio. Sofía quiere vender en un segundo país hispanohablante. Copia la lista y la carga sin cambios. Una lectora de allí le dice que «verduras de huerta» se entiende, pero que «legumbres» suele buscarse como «menestras» en su entorno cotidiano.

**Análisis.** La lista no era falsa, pero perdía un término que la gente usa. Sofía no asume que todo el país habla igual: pregunta a dos personas más y consulta recetarios publicados allí.

**Corrección.** Para ese mercado sustituye una de las siete frases por una con «menestras» y deja constancia de la fuente. Mantiene la otra lista para su mercado original.

**Lección.** Traducir de forma mecánica entre variantes de una misma lengua también es un error. Los metadatos se preparan por mercado.

## Práctica

### Taller: lista y categorías

**Materiales.** Un libro (real o ficticio), acceso a la ayuda vigente de una tienda, una hoja de cálculo.

**Tiempo.** Unos 80 minutos.

1. **Reglas (15 min).** Lee las reglas vigentes de palabras clave y categorías y anota la fecha.
2. **Perfiles (15 min).** Tres personas y sus situaciones.
3. **Frases (20 min).** Al menos veinte candidatas.
4. **Filtro (15 min).** Veracidad, especificidad, duplicados, prohibiciones.
5. **Selección (10 min).** Siete palabras y dos categorías, con razón.
6. **Registro (5 min).** Hoja de cambios.

**Entregables.** `palabras-clave.md` con la tabla y la fecha de consulta, y `descartes.md` con lo eliminado y por qué.

## Ejercicios

### 1. Limpia la lista

Limpia: «cocina, libro, nuevo, bestseller, recetas, Recetas, el autor famoso de la tele».

**Criterio de aceptación:** cada eliminación con razón y regla. **Pista:** hay genéricos, temporales, afirmaciones, variantes y nombres ajenos.

### 2. De la persona a la frase

Para una guía de senderismo con niños, escribe tres perfiles y dos frases por cada uno.

**Criterio:** frases naturales y ciertas para un libro concreto. **Solución comentada:** «rutas fáciles con niños pequeños» solo si hay rutas señaladas como fáciles.

### 3. Categorías

Elige dos categorías para una novela histórica de puerto y explica qué dejas fuera.

**Criterio:** compatibles con el contenido. **Pista:** no pongas misterio si no hay un crimen que resolver.

### 4. Mercados

Adapta dos frases para dos países de habla hispana.

**Criterio:** justifica con un hablante o fuente. **Pista:** evita traducir mecánicamente.

### 5. Diseña una prueba

Planifica un cambio para aprender algo sin mezclar variables.

**Criterio:** un cambio, fecha, periodo, métrica y límites de la conclusión.

### 6. Rechazo

La tienda rechaza tu categoría. Redacta los pasos.

**Criterio:** leer el aviso, comparar con la regla, corregir o reclamar con datos.

### 7. Puntúa

Puntúa diez candidatas de un libro tuyo con los tres criterios y explica qué siete eliges.

**Criterio de aceptación:** ninguna con veracidad baja y perfiles distintos cubiertos. **Pista:** evita variantes de una misma idea.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Palabras repetidas del título | Se quiere reforzar | Usar esas cajas para otras búsquedas |
| Afirmaciones de calidad | Se confunde promoción | Quitar y dejar a las reseñas su sitio |
| Categoría ajena al contenido | Buscar menos competencia | Elegir por contenido |
| Lista copiada de otro libro | Atajo | Partir de tus lectores |
| Sin fecha de consulta | Se supone estable | Anotar fecha y fuente |
| Conclusión causal apresurada | Ventas suben tras un cambio | Aislar cambios o decir que no se sabe |

El error más dañino es el nombre ajeno o la promesa falsa, porque afecta a la confianza y puede sancionar el registro. El más frecuente, repetir título y autoría, desperdicia las cajas.

## Autoevaluación

**1. ¿Qué diferencia una categoría de una palabra clave?**

<details><summary>Respuesta</summary>

La categoría es un estante definido por la tienda; la palabra clave es texto libre que escribe quien publica y busca coincidir con la búsqueda.

</details>

**2. ¿Cuántas palabras y categorías admite KDP según la consulta de esta clase?**

<details><summary>Respuesta</summary>

Hasta siete palabras o frases clave y tres categorías, según la ayuda consultada el 26 de diciembre de 2026; hay que verificar vigencia.

</details>

**3. ¿Por qué no repetir el título?**

<details><summary>Respuesta</summary>

Ya está en los metadatos y la ayuda lo desaconseja; desperdicia un espacio que podría describir otra necesidad.

</details>

**4. ¿Qué haces antes de usar «para principiantes»?**

<details><summary>Respuesta</summary>

Comprobar en el índice y las recetas que las técnicas y el nivel lo justifican.

</details>

**5. ¿Las ventas que suben prueban que la lista funciona?**

<details><summary>Respuesta</summary>

No por sí solas; influyen precio, estación, promoción y otros factores.

</details>

**6. ¿Qué hacer ante un rechazo?**

<details><summary>Respuesta</summary>

Leer el aviso, comparar con la regla, corregir el fondo y reclamar con datos si procede.

</details>

**7. ¿Por qué construir listas por mercado?**

<details><summary>Respuesta</summary>

Porque el vocabulario y las categorías varían entre países.

</details>

**8. ¿Por qué un subtítulo inventado es un problema?**

<details><summary>Respuesta</summary>

Porque el campo debe reflejar el libro real; añadir términos para buscar contradice la cubierta y la plataforma puede rechazarlo.

</details>

**9. ¿Cómo eliges entre tres frases casi iguales?**

<details><summary>Respuesta</summary>

Se conserva una y se liberan espacios para otras necesidades o perfiles distintos.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Palabra clave | keyword | Término o frase libre que describe el libro en el lenguaje de quien busca. |
| Categoría | category | Estante de una tienda. |
| Materia | subject | Código temático de un esquema compartido. |
| Intención de búsqueda | search intent | Lo que la persona quiere resolver al buscar. |
| Metadato engañoso | misleading metadata | Dato que promete lo que el producto no ofrece. |
| Mercado | marketplace | Versión de una tienda para un país o región. |
| Registro de cambios | change log | Historial de modificaciones con razón. |

## Evidencia y criterio de aceptación

El artefacto es una lista justificada de siete palabras clave y dos categorías con fecha de consulta.

Lista de verificación:

- Siete frases, cada una con razón.
- Sin repeticiones de título, autoría ni categorías.
- Sin afirmaciones subjetivas, temporales ni nombres ajenos.
- Dos categorías coherentes.
- Reglas citadas con fecha.
- Descartes documentados.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Veracidad | Promete de más | Todo se cumple | Se verificó con el índice |
| Lenguaje | Palabras sueltas | Frases naturales | Contrastadas con personas |
| Trazabilidad | Sin fecha | Fecha y fuente | Hoja de cambios con plan |

## Límites

No promete posiciones ni ventas: el funcionamiento de los buscadores de las tiendas no es público en detalle y cambia. Las reglas citadas corresponden a una plataforma y una fecha; verifica vigencia y consulta las de cada tienda. No trata publicidad de pago. Las cuestiones sobre marcas y nombres dependen de la ley aplicable; no es asesoría legal.

Un asistente de IA puede proponer palabras genéricas o inventar datos de búsqueda; úsalo como lluvia de ideas, filtra tú y declara su uso. Accesibilidad: no sustituyas los datos descriptivos por palabras ocultas ni trucos de texto.

### ¿Puedo usar sinónimos regionales?

Sí, si los usa tu público y el libro los cumple, sin repetir lo mismo en varias cajas.

### ¿Cada cuánto reviso la lista?

Cuando cambien el libro, las reglas o el contexto; una revisión periódica sirve, pero sin cambiar por cambiar.

### ¿Puedo usar el nombre de una técnica o un ingrediente poco común?

Sí, si el libro lo trata con sustancia y una parte de tu público lo busca por ese nombre. Explica en la descripción qué es para quien no lo conozca y evita ponerlo solo porque suena atractivo. Si la técnica aparece una vez en una receta, no merece una caja: el espacio es escaso y el lector que llegue buscándola esperará algo que no encontrará. Comprueba en el índice cuántas veces aparece antes de decidir.

### ¿Qué hago si la tienda no tiene la categoría que busco?

Elige la más cercana que sea verdadera y refuerza lo concreto en las palabras clave y la descripción. No fuerces un estante que no corresponde por tener pocos libros. Anota en tu hoja que es una aproximación y revisa cuando la tienda actualice sus estantes. Algunas tiendas permiten pedir cambios de categoría por sus canales de ayuda; si lo haces, explica con datos del índice por qué el libro encaja y guarda la respuesta. Mientras no haya contestación, no presentes la categoría como definitiva a la autora ni la uses en el material de promoción como si fuera un logro.

Si tu libro combina dos mundos y la tienda obliga a elegir, pregunta qué persona se sentiría mejor servida en cada estante y decide por la función principal, como hiciste con la materia codificada.

## Fuentes

- Amazon Kindle Direct Publishing, ayuda sobre palabras clave. Qué respalda: máximo de siete términos y usos desaconsejados o prohibidos (oficial, consultada el 2026-12-26).
- Amazon Kindle Direct Publishing, ayuda sobre categorías. Qué respalda: máximo de tres categorías y reglas de ajuste (oficial, consultada el 2026-12-26).
- EDItEUR, Thema. Qué respalda: la diferencia entre materia codificada y lenguaje libre (sugerida, no consultada en esta versión para este punto).
- Book Industry Study Group, BISAC Subject Headings. Qué respalda: los encabezados de materia del comercio (sugerida, no consultada en esta versión).
- Documentación de ayuda de otras tiendas donde publiques. Qué respalda: sus reglas propias (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Se conecta con Clasificaciones temáticas: BISAC, Thema, CDU, Dewey y prepara Descubribilidad en buscadores y catálogos y Metadatos para plataformas de autopublicación.

El siguiente paso es Sinopsis, texto de ventas y SEO. Las palabras clave abren la puerta; la sinopsis decide si la persona entra.

---

<div align="center">

**[← Clase 27.09](../../27/09/README.md) · [📘 Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 27.11 →](../../27/11/README.md)**

[⏮ Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [Bloque 28 ⏭](../../../partes/28-publicacion-cientifica-y-editorial-academica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
