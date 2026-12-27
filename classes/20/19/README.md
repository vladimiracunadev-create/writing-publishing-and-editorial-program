<div align="center">

# 📗 Clase 20.19 — Ficha del libro y metadatos

**Bloque 20 · Construcción integral de un libro · clase 19 de 23**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 20.18](../../20/18/README.md) · [📘 Bloque 20](../../../partes/20-construccion-integral-de-un-libro.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 20.20 →](../../20/20/README.md)**

[⏮ Bloque 19](../../../partes/19-correccion-y-edicion-profesional.md) · [Bloque 21 ⏭](../../../partes/21-editorial-tradicional-y-cargos.md)

</div>

---

**Roles que más usan esta parte:** [Autor/a independiente (autopublicado)](../../../roles/autor-independiente.md) · [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Jefe/a de proyectos editoriales](../../../roles/jefe-proyectos-editoriales.md) · [Diseñador/a editorial y maquetador/a](../../../roles/disenador-editorial-maquetador.md) · [Ilustrador/a](../../../roles/ilustrador.md) · [Diseñador/a de cubiertas](../../../roles/disenador-cubiertas.md)

## Antes de empezar

Llegas a esta clase con un libro casi construido. En Portada, contraportada y solapas redactaste los textos externos; en Páginas preliminares armaste la página de derechos; en Archivos digitales: EPUB y PDF viste que un archivo puede llevar datos dentro. Ahora toca reunir en un solo lugar lo que describe al libro desde fuera, para quien todavía no lo tiene en la mano.

El caso conductor es ficticio. Tomás Villaseñor ha terminado *El huerto en el balcón*, una guía práctica para cultivar hortalizas en macetas en pisos con poco sol. La publicará con un sello diminuto que lleva con una socia. Cuando abre el formulario de la distribuidora le piden título, subtítulo, sinopsis corta, sinopsis larga, materias, palabras clave, idioma, formato, dimensiones, páginas, precio y fecha. Lo rellena de memoria en veinte minutos. Dos semanas después descubre que en una tienda el libro aparece como «jardinería ornamental», en otra con un subtítulo antiguo y en su propia web con otro precio.

Nada de eso es un defecto del libro. Es un defecto de la descripción del libro, y vas a aprender a evitarlo. Producirás dos archivos: `ficha-libro.md`, con todos los campos, su valor, su fuente y su fecha; y `registro-canales.md`, con lo que aparece publicado en cada sitio y las diferencias pendientes.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar qué son los metadatos de un libro y a quién sirve cada grupo de datos.
2. Construir una ficha maestra con campos descriptivos, técnicos y comerciales, indicando la fuente de cada uno.
3. Redactar una sinopsis corta y una larga que digan de qué trata el libro, para quién es y qué encontrará.
4. Elegir categorías en una clasificación temática y justificar por qué se descartan las vecinas.
5. Seleccionar palabras clave que describan el libro y usen el lenguaje de quien busca.
6. Detectar y corregir inconsistencias entre canales mediante un registro de comprobación.

## Por qué importa

Un libro que nadie puede encontrar existe solo para quien ya sabía de él. En una librería física, la portada y la mesa de novedades hacen parte del trabajo de presentación. En un catálogo, un buscador o un sistema de biblioteca no hay mesa: hay campos. Lo que esos campos digan, o dejen de decir, decide en qué listas entra el libro, con qué otros se compara y qué ve alguien antes de decidir si hace clic.

También importa para la confianza. Si la tienda promete 180 páginas a color y llega un ejemplar de 120 en blanco y negro, el problema no se arregla con una buena prosa en el interior. La ficha es una promesa verificable.

Y hay una razón de economía de trabajo. Los mismos datos se piden una y otra vez: la imprenta, la distribuidora, la plataforma, la prensa, la agencia del ISBN, la web. Si cada vez los escribes de memoria, cada vez introduces una variante. Si existen en un único documento, copiar es rápido y corregir se hace una sola vez.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Ficha maestra | Un origen único del que se copian todos los canales | Evita versiones distintas del mismo libro |
| Sinopsis | Resume contenido, público y utilidad | Convierte un resultado de búsqueda en una decisión |
| Categorías | Sitúan el libro en un árbol temático compartido | Determinan junto a qué libros aparece |
| Palabras clave | Añaden el vocabulario que el título no trae | Permiten llegar desde la pregunta del lector |
| Datos técnicos y comerciales | Describen el objeto y sus condiciones de venta | Un error genera devoluciones, reclamos o bloqueos |
| Comprobación | Se compara lo publicado con lo enviado | Lo que cargaste no siempre es lo que se muestra |

## La idea, paso a paso

### Qué es un metadato

Un **metadato** es un dato que describe otra cosa. El texto de *El huerto en el balcón* es el contenido; que su autor es Tomás Villaseñor, que está en español, que tiene tapa blanda y que trata de cultivo en macetas son datos sobre ese contenido.

La palabra suena técnica, pero la práctica es antigua. Una ficha de biblioteca en cartulina era un conjunto de metadatos: autor, título, año, materia y una signatura para encontrar el ejemplar en la estantería. Lo que cambia hoy es que la ficha no la lee solo una persona. La leen programas que la reparten, la filtran y la ordenan, y esos programas no adivinan. Si el campo de idioma está vacío, el libro puede quedar fuera de un filtro «en español» aunque cada una de sus páginas lo esté.

De aquí sale la primera regla: un metadato sirve cuando está en el campo que le corresponde, escrito de la forma que ese campo espera. Poner «tapa blanda, 2.ª edición» dentro del título no informa mejor; ensucia el título y deja vacíos los campos de formato y edición.

### Tres familias de datos

Para no perderte, agrupa los campos en tres familias. La división no es una norma oficial; es una ayuda de trabajo.

Los datos **descriptivos** dicen qué es la obra: título, subtítulo, autoría y demás contribuciones, sinopsis, biografía, materias, palabras clave, idioma, público y colección. Los decide sobre todo quien conoce el contenido.

Los datos **técnicos** describen el objeto o el archivo: formato, encuadernación, dimensiones, número de páginas, peso, ilustraciones, tipo de archivo digital y características de accesibilidad. Salen de la producción, y no deben estimarse cuando ya se pueden medir.

Los datos **comerciales y administrativos** dicen en qué condiciones se ofrece: precio y moneda, fecha de publicación, disponibilidad, territorios de venta, editorial o sello, identificador de la edición. Los fija quien publica y cambian con más frecuencia.

La consecuencia práctica de separar las familias es que cada una tiene un responsable y un momento. La sinopsis se puede escribir antes de maquetar. El número de páginas solo es firme cuando la maqueta está cerrada. El precio puede cambiar meses después. Si todo se rellena de golpe, algunos datos se inventan «provisionalmente» y sobreviven así hasta la tienda.

### La ficha maestra

La **ficha maestra** es el documento único donde vive cada dato. Puede ser una hoja de cálculo o un archivo de texto; lo importante no es el programa sino la disciplina. Cada fila tiene cuatro columnas: campo, valor, fuente y fecha de la última comprobación.

La columna de fuente es la que distingue una ficha de una lista de deseos. «Páginas: 144. Fuente: PDF de interior, versión 7». «Dimensiones: 15 × 21 cm. Fuente: presupuesto confirmado por la imprenta». «Precio: pendiente. Fuente: falta cerrar el coste». Un campo marcado como pendiente es honesto; un número plausible sin fuente es peligroso, porque nadie recordará que era provisional.

De la ficha se copia hacia fuera y nunca al revés. Si alguien detecta un error en una tienda, se corrige primero la ficha y después cada canal. Corregir solo la tienda deja el error dormido en el origen, listo para reaparecer en la siguiente carga.

![Secuencia de cinco pasos: ficha maestra, envío a canales, lectura por los sistemas, búsqueda del lector y revisión de lo publicado](../../../assets/diagramas/clases/20-19-1.svg)

La figura muestra el recorrido de un dato desde la ficha hasta el lector y de vuelta. Sostiene una idea sencilla: publicar metadatos no termina al pulsar el botón de envío, porque entre tu archivo y la pantalla del lector hay sistemas que recortan, traducen códigos o priorizan otros datos. Deja de valer como descripción exacta cuando un canal toma información de una tercera fuente, por ejemplo de un agregador o de un registro antiguo; en ese caso corregir tu envío puede no bastar y hay que pedir el cambio a quien conserva el dato.

### Título y subtítulo

El **título** se escribe tal como aparece en la cubierta y en la portadilla. No lleva el nombre de la colección ni adjetivos de venta. El **subtítulo** completa: a menudo es el lugar donde una obra de no ficción dice qué resuelve.

Compara. «El huerto en el balcón» evoca, pero no dice si es una novela, un diario o un manual. «El huerto en el balcón. Hortalizas en macetas para pisos con poco sol» añade tema, método y límite. Ese límite es valioso: quien tiene un patio soleado sabrá que hay libros más adecuados, y quien tiene un balcón sombrío se reconocerá.

**Contraejemplo.** «El huerto en el balcón: huerto urbano, macetas, tomates, lechugas, guía fácil y rápida». Es una lista de palabras clave disfrazada de subtítulo. Se lee mal, no coincide con la cubierta y algunas plataformas rechazan o recortan este tipo de relleno según sus normas, que conviene verificar en su versión vigente.

El límite de todo esto es la literatura. Un poemario o una novela no necesitan explicarse en el subtítulo; su descubrimiento depende más de autoría, materias, sinopsis y recomendaciones.

### Autoría y contribuciones

Un libro suele tener más de una mano: autora, coautor, traductora, ilustrador, prologuista, editora de una antología. Cada contribución se declara con su función. No es cortesía: es información que permite buscar «libros ilustrados por» o «traducidos por», y refleja acuerdos que probablemente constan en un contrato.

Fija la forma del nombre y repítela siempre igual. Si en un libro firmas «Tomás Villaseñor», en otro «T. Villaseñor R.» y en la web «Tomi Villaseñor», algunos sistemas los tratarán como tres personas. La consistencia del nombre es un metadato en sí mismo. Si usas seudónimo, úsalo entero y decide por separado qué datos civiles quedan reservados a los trámites que los exijan.

La **biografía** de la ficha no tiene por qué ser la de la solapa. Conviene una versión breve, en tercera persona, centrada en lo que autoriza a escribir este libro. «Cultiva en un balcón orientado al norte desde hace años y coordina un taller vecinal» ayuda más que una lista de estudios sin relación. Solo se afirma lo comprobable.

### La sinopsis de catálogo

La **sinopsis** de la ficha responde tres preguntas: de qué trata, para quién es y qué obtendrá quien lo lea. No es el índice reescrito ni una colección de elogios.

Conviene tener dos longitudes. La corta, de una o dos frases, aparece en listados y en correos a librerías. La larga, de unos pocos párrafos, aparece en la página del libro. Cada canal impone sus límites de caracteres y conviene verificarlos; por eso ayuda escribir la larga de modo que las primeras frases se sostengan solas si el resto queda oculto tras un «leer más».

Para una obra práctica funciona este orden: el problema del lector, la respuesta que ofrece el libro, lo que contiene y el límite. Para ficción: protagonista, situación que se rompe, lo que está en juego y el tono, sin contar el desenlace.

**Contraejemplo.** «Una obra imprescindible que cambiará tu forma de ver las plantas. Un viaje apasionante». No hay ni un dato. Podría describir mil libros distintos, así que no describe ninguno. Además promete un efecto que nadie puede garantizar.

Fíjate en una diferencia con la contraportada. La contraportada acompaña a un objeto que ya se ve y se toca; puede permitirse sugerir. La sinopsis de catálogo puede llegar sola a una pantalla, sin cubierta al lado y leída por alguien que no sabe nada del autor. Tiene que ser autosuficiente.

![Comparación entre la contraportada, la sinopsis de catálogo y las palabras clave según su lector y su función](../../../assets/diagramas/clases/20-19-3.svg)

En la comparación se ve que los tres textos no compiten: cada uno tiene un lector y un trabajo. Permite concluir que copiar la contraportada en todos los campos deja sin atender a quien busca y a los sistemas. No vale como regla absoluta: en algunos libros la contraportada ya es clara y completa, y puede servir de sinopsis con pequeños ajustes.

### Materias o categorías

Las **categorías**, o materias, sitúan el libro en una clasificación temática compartida, con forma de árbol: un área general, una división y a veces una subdivisión. En el comercio del libro se usan esquemas como Thema, de alcance internacional, y BISAC, de uso extendido sobre todo en América del Norte. Las bibliotecas trabajan con sus propios sistemas de clasificación y de encabezamientos de materia. Cada canal te pedirá el suyo o una versión propia.

La decisión central es elegir por el contenido real, no por el deseo de estar en una sección con más público. Tomás duda entre tres: jardinería general, cultivo de hortalizas y vida sostenible. Su libro enseña a cultivar comestibles en recipientes. La principal será la más específica que sea cierta, la relativa a hortalizas o huerto en contenedor según el árbol disponible. Vida sostenible puede ser secundaria si el libro dedica espacio a ese enfoque; si solo lo menciona en el prólogo, no.

¿Por qué la más específica? Porque el sistema suele poder deducir lo general a partir de lo concreto, pero no al revés. Un libro clasificado solo como «jardinería» compite con manuales de rosales y de césped, y quien los busca no lo quiere.

La consecuencia de elegir mal es doble: no te encuentra quien te necesita y te encuentra quien no. El segundo caso es peor de lo que parece, porque produce compras decepcionadas.

Además de la materia principal, algunos esquemas permiten **calificadores**: lugar, época, lengua, público o finalidad. Sirven para una novela ambientada en un puerto concreto o para un manual dirigido a docentes. Úsalos cuando el rasgo sea central, no anecdótico.

### Palabras clave

Las **palabras clave** son términos o frases que se añaden para que el buscador relacione el libro con consultas que el título y las categorías no cubren. Su función es traducir el lenguaje del libro al de quien pregunta.

El autor escribe «cultivo en contenedor de especies hortícolas». El lector escribe «qué puedo plantar en un balcón sin sol». Las buenas palabras clave salen de la segunda voz: «balcón con sombra», «hortalizas en maceta», «huerto en piso pequeño».

Para reunirlas, apunta las preguntas que te han hecho sobre el tema, mira cómo titulan sus consultas las personas en foros y talleres, observa las sugerencias que ofrece el propio buscador de una tienda y revisa cómo se describen libros cercanos. Ninguna de esas fuentes garantiza volumen de búsqueda ni ventas: son indicios de vocabulario.

![Cuatro cuadrantes que cruzan si un término describe de verdad el libro con si el lector lo usa al buscar](../../../assets/diagramas/clases/20-19-2.svg)

La matriz cruza dos preguntas que conviene separar: si el término es verdad sobre el libro y si alguien lo usaría. Sostiene que la popularidad nunca compensa la falta de correspondencia. Su límite es que ambas respuestas son graduales: un término puede describir solo un capítulo, y ahí tienes que juzgar cuánto peso tiene ese capítulo antes de prometerlo.

Hay usos que debes evitar aunque atraigan búsquedas: nombres de otros autores, títulos ajenos, marcas, premios que el libro no tiene y afirmaciones como «el mejor». Además de engañar, pueden infringir las normas del canal o derechos de terceros, según la ley aplicable.

### Datos técnicos

El **formato** y la encuadernación dicen qué recibe el comprador: tapa blanda, tapa dura, EPUB, PDF, audio. Cada formato es un producto distinto con su propia ficha, aunque comparta texto. Las **dimensiones** se declaran en el orden y la unidad que pida el canal; invertir ancho y alto es un error común que describe un libro apaisado que no existe.

El **número de páginas** merece una aclaración, porque puede significar cosas distintas: las páginas impresas totales, la última numerada o las que el canal calcula para un digital. Elige un criterio, anótalo en la columna de fuente y sé coherente. El **peso** importa para los envíos y sale de un ejemplar o de la estimación de la imprenta.

En digital, añade las características de **accesibilidad** que hayas comprobado: texto adaptable, índice navegable, descripciones de imágenes. No declares conformidad con una norma si no la has evaluado. Es mejor decir lo que el archivo tiene que usar una etiqueta que no puedes respaldar.

### Datos comerciales

El **precio** se indica con su moneda y, cuando corresponda, con o sin impuestos. En algunos países existen regímenes de precio fijo para el libro; si tu mercado es uno de ellos, infórmate en la fuente oficial, porque esta clase no lo evalúa.

La **fecha de publicación** es aquella desde la que el libro se vende. No es la fecha de impresión ni la del archivo. Si anuncias preventa, la fecha tiene que ser alcanzable: moverla varias veces deteriora la relación con canales y lectores. La **disponibilidad** dice si se puede pedir ahora, si está por salir o si está agotado, y es el dato que más envejece.

Los **territorios** indican dónde puedes vender esa edición. Dependen de los derechos que tengas, sobre todo en traducciones. No marques «todo el mundo» por comodidad si tu contrato dice otra cosa.

### Identificadores y normas de intercambio

El **identificador** de cada edición, normalmente el ISBN, permite que distintos sistemas sepan que hablan del mismo producto. La clase siguiente lo estudia en detalle. En la ficha basta con un campo por formato y la indicación de pendiente mientras no exista.

Cuando el volumen de libros crece, los datos ya no se teclean en formularios: se envían en archivos estructurados. **ONIX for Books**, mantenido por EDItEUR, es un formato de intercambio muy usado entre editoriales, distribuidoras y librerías. No necesitas aprenderlo para esta clase. Sí conviene saber que existe y por qué: cada dato viaja etiquetado y con códigos controlados, de modo que «tapa blanda» no depende de cómo lo escribió cada persona. Si tu ficha maestra está ordenada campo por campo, pasar después a un envío estructurado es traducir, no reconstruir.

Las bibliotecas, por su parte, catalogan con sus propias normas y formatos, como la familia MARC. Lo que tú envías puede servirles de punto de partida, pero su registro es trabajo suyo y puede diferir en la forma del nombre o en las materias.

### Metadatos dentro del archivo

El EPUB y el PDF llevan datos en su interior: título, autoría, idioma. No sustituyen a la ficha comercial, pero la contradicen si están mal. Un PDF exportado desde una plantilla puede conservar como título el nombre de otro proyecto, y eso es lo que verá quien lo abra o use un lector de pantalla. Abre las propiedades del archivo final y compáralas con la ficha.

### Consistencia entre canales y mantenimiento

**Consistencia** significa que el mismo dato dice lo mismo en todas partes. No exige textos idénticos cuando los límites difieren: la sinopsis recortada de un canal puede ser más breve, pero no puede prometer otra cosa.

La forma de sostenerla es un registro de canales: una tabla con el nombre del canal, fecha de carga, fecha de comprobación, diferencias observadas y estado. La comprobación se hace mirando la página pública, sin la sesión de administración, porque el panel interno muestra lo que enviaste y no siempre lo que se ve.

Revisa al menos tres momentos: poco después de publicar, ante cualquier cambio de precio, edición o disponibilidad, y de forma periódica, con la frecuencia que puedas cumplir. Mejorar una sinopsis o una palabra clave meses después es legítimo. Cambiar el título o la autoría de un producto ya identificado no es una simple mejora y puede exigir una nueva edición o gestiones con el canal.

Cuando cambies algo, registra qué había antes, qué pusiste y por qué. Si observas después un efecto, podrás relacionarlo con el cambio, aunque sin certeza: las visitas y ventas dependen de muchas cosas a la vez, y una subida posterior a un retoque no prueba que el retoque la causara.

## Ejemplo guiado

### Caso 1: la ficha de Tomás

Todo lo siguiente es ficticio.

**Paso 1, el borrador de memoria.** Esto es lo que Tomás cargó la primera vez.

> Título: El Huerto En El Balcón - ¡La guía definitiva!
> Sinopsis: Un libro precioso para los amantes de la naturaleza.
> Categoría: Jardinería.
> Palabras clave: plantas, libro, jardín, ecología, naturaleza.
> Páginas: unas 150.

**Paso 2, diagnóstico.** El título lleva un reclamo y mayúsculas que no usa el español. La sinopsis no dice qué se cultiva ni dónde. La categoría es la más amplia posible. Las palabras clave son genéricas: nadie que escriba «plantas» está buscando este libro en particular. Las páginas están estimadas.

**Paso 3, escribir con las tres preguntas.** Tomás anota: trata del cultivo de hortalizas en macetas con pocas horas de sol; es para quien vive en un piso y empieza; obtendrá un criterio para elegir especies, recipientes y riego. Con eso redacta.

> Corta: Cómo cultivar hortalizas en macetas en un balcón con poco sol, pensado para quien empieza.
>
> Larga: ¿Tu balcón recibe sol solo unas horas y crees que no da para un huerto? Este manual ayuda a quien empieza a elegir qué hortalizas tienen posibilidades en esas condiciones, qué recipientes y sustrato usar y cómo regar sin encharcar. Incluye una ficha por cultivo y un calendario orientativo que deberás ajustar a tu clima. No trata el cultivo en terreno abierto ni el huerto de interior con luz artificial.

La última frase es una decisión: declarar lo que no está evita compras equivocadas.

**Paso 4, materias.** Elige como principal la materia de cultivo de hortalizas o huerto en recipientes del esquema que pide la distribuidora, y como secundaria la de jardinería en espacios pequeños. Anota que descartó ecología porque solo la toca de pasada.

**Paso 5, palabras clave.** De las preguntas del taller vecinal salen: «balcón con sombra», «hortalizas en macetas», «huerto en piso», «qué plantar con poco sol», «huerto para principiantes». Descarta «cultivo hidropónico», muy buscado en el taller, porque el libro no lo trata.

**Paso 6, datos técnicos y comerciales.** Mide el PDF final: 144 páginas. Pide a la imprenta las dimensiones confirmadas. El precio queda como pendiente hasta cerrar costes, con fecha límite para decidirlo.

**Paso 7, después.** La ficha deja de ser un texto suelto y pasa a ser una tabla con fuentes. El formulario se rellena copiando. Dos semanas después, Tomás mira cada página pública y anota que una tienda muestra el subtítulo cortado: decide que las palabras esenciales, «hortalizas» y «poco sol», deben ir al principio si algún canal recorta.

### Caso 2: la ficha de una novela

Luisa Ferrán, personaje ficticio, publica *La hora de las lanchas*, una novela. Su primera sinopsis contaba la historia completa, incluido quién hundió la barca. La segunda no contaba nada: «Una historia sobre el silencio y la memoria».

La tercera dice: «Cuando su padre no vuelve de una salida nocturna, Inés, que nunca quiso saber del mar, tiene que hacerse cargo de la lancha y de las deudas. En el puerto todos parecen saber algo que no dicen». Hay protagonista, ruptura, apuesta y tono, y el desenlace queda intacto.

En materias, Luisa duda entre novela literaria, intriga y saga familiar. Su libro tiene un misterio, pero no se resuelve como una investigación. Si lo coloca como policial, atraerá a lectores que esperan pistas y solución, y se sentirán estafados. Elige novela literaria como principal y una materia de relaciones familiares como secundaria. Las palabras clave describen ambiente y conflicto: «novela de puerto», «padre e hija», «pueblo pesquero». No pone el nombre de ningún autor famoso con el que la hayan comparado.

## Práctica

### Taller: ficha maestra y comprobación

**Materiales.** El proyecto de libro que has ido construyendo en el bloque, o un relato o capítulo propio; las páginas públicas de tres libros cercanos; una hoja de cálculo o un archivo de texto; la plantilla de declaración de uso de IA si la necesitas.

**Tiempo.** Unos 90 minutos, más una revisión posterior de 20.

1. **Inventario de campos (10 min).** Haz la tabla con cuatro columnas: campo, valor, fuente y fecha. Lista al menos quince campos repartidos en las tres familias.
2. **Datos comprobables (15 min).** Rellena solo lo que puedas medir o confirmar. Marca el resto como pendiente, con quién debe resolverlo.
3. **Sinopsis (25 min).** Responde las tres preguntas en frases sueltas. Redacta la corta y la larga. Comprueba que las dos primeras frases de la larga se entienden solas.
4. **Libros cercanos (10 min).** Anota en qué categorías aparecen tres libros parecidos y qué términos usan. No copies sus textos.
5. **Materias (10 min).** Elige una principal y hasta dos secundarias. Escribe una línea por cada categoría descartada.
6. **Palabras clave (15 min).** Reúne veinte candidatas, pásalas por la matriz de la segunda figura y conserva las que describan y se busquen.
7. **Prueba con otra persona (5 min).** Que lea solo la sinopsis corta y el subtítulo y te diga qué espera encontrar. Anota la diferencia con el libro real.
8. **Revisión posterior (20 min).** Si publicas la ficha en una web propia o de prueba, mira la versión pública y completa `registro-canales.md`. Si no publicas, simula dos canales con límites de texto distintos y adapta.

**Entregables.** `ficha-libro.md` y `registro-canales.md`.

## Ejercicios

### 1. Cada dato en su campo

Separa en campos esta línea ficticia: «Mareas, de Julia Ortega, con dibujos de R. Sanz, 2.ª ed. revisada, rústica, novela juvenil».

**Criterio de aceptación:** título, autoría, ilustración con su función, número y tipo de edición, encuadernación, materia o público, cada uno por separado. **Pista:** la palabra «rústica» no describe la obra, sino el objeto.

### 2. Sinopsis sin humo

Reescribe: «Un ensayo necesario y brillante que no dejará indiferente a nadie».

**Criterio:** la nueva versión dice tema, público y aporte sin adjetivos de valoración. **Solución comentada:** no puedes reescribirla sin inventar un libro; esa es la lección. La frase original no contiene información que conservar. Elige un tema ficticio y declara que lo has inventado.

### 3. Categoría con descarte

Para un libro de recetas de conservas caseras con historias de familia, propón una materia principal y explica por qué no eliges «memorias».

**Criterio:** la razón se basa en qué ocupa más el libro y en qué espera quien busca en cada sección. **Pista:** pregunta qué pasaría si quitaras las historias y qué pasaría si quitaras las recetas.

### 4. Palabras de lector

Toma tres expresiones especializadas de un tema que conozcas y escribe para cada una dos formas en que las preguntaría alguien sin formación.

**Criterio:** ninguna de las seis repite el término técnico y todas siguen siendo verdad sobre el contenido. **Pista:** formula la pregunta completa y luego recórtala.

### 5. Auditoría de tres canales

Busca un libro cualquiera en tres sitios y compara título, subtítulo, páginas, fecha y materia.

**Criterio:** una tabla con las diferencias y, para cada una, una hipótesis de origen marcada como hipótesis. **Pista:** ediciones distintas explican muchas diferencias; comprueba primero el identificador.

### 6. Cambio de edición

Tu libro pasa a una segunda edición ampliada con 30 páginas más. Enumera qué campos cambian y cuáles no.

**Criterio:** se distinguen los campos técnicos, el identificador, la sinopsis y la fecha, y se explica qué se hace con la ficha anterior. **Pista:** la ficha antigua no se sobrescribe; se conserva con su estado.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| El título aparece con reclamos | Se intenta vender desde el campo de título | Dejar el título como en la cubierta y llevar el argumento a la sinopsis |
| Sinopsis que sirve para cualquier libro | Adjetivos en lugar de tema, público y contenido | Responder las tres preguntas antes de redactar |
| Libro en una sección equivocada | Categoría elegida por tamaño del público | Elegir la más específica que sea cierta y anotar descartes |
| Palabras clave genéricas | Se piensa en el libro y no en la consulta | Partir de preguntas reales de lectores |
| Distintos datos según la tienda | No hay origen único y se teclea de memoria | Crear la ficha maestra y copiar siempre desde ella |
| Páginas o medidas que no coinciden | Se declararon estimaciones | Medir el archivo final y confirmar con la imprenta |
| Error corregido que reaparece | Se cambió el canal pero no el origen | Corregir primero la ficha maestra y volver a comprobar |
| Autor duplicado en un catálogo | El nombre se escribió de varias formas | Fijar una forma y usarla en todo |

El error más costoso es la categoría oportunista, porque sus efectos tardan en verse y se confunden con falta de interés. Un libro colocado junto a obras que responden a otra expectativa puede recibir visitas y casi ninguna compra, o compras seguidas de quejas. Antes de reescribir el interior, mira dónde lo has puesto.

El segundo es la ficha sin fuentes. No produce síntomas el día que se escribe. Los produce meses después, cuando nadie sabe si el peso, la fecha o el territorio eran datos confirmados o suposiciones.

## Autoevaluación

**1. ¿Por qué no conviene escribir el formato dentro del título?**

<details><summary>Respuesta</summary>

Porque cada dato tiene su campo y los sistemas filtran por campos. El título dejaría de coincidir con la cubierta y el campo de formato seguiría vacío o contradictorio.

</details>

**2. ¿Qué aporta la columna de fuente de la ficha maestra?**

<details><summary>Respuesta</summary>

Permite saber si un valor se midió, se confirmó o se supuso, y a quién acudir para actualizarlo. Sin ella, las estimaciones se confunden con datos firmes.

</details>

**3. Un término muy buscado no corresponde al libro. ¿Lo incluyes?**

<details><summary>Respuesta</summary>

No. Atraería a quien busca otra cosa, generaría decepción y podría incumplir las normas del canal. La correspondencia con el contenido es condición previa a la popularidad.

</details>

**4. ¿En qué se diferencia la sinopsis de catálogo de la contraportada?**

<details><summary>Respuesta</summary>

La sinopsis puede leerse sin el objeto delante y la procesan sistemas; debe ser autosuficiente y decir tema, público y contenido. La contraportada acompaña a un libro visible y puede apoyarse más en la sugerencia.

</details>

**5. Una tienda muestra un subtítulo antiguo. ¿Qué pasos sigues?**

<details><summary>Respuesta</summary>

Comprobar que la ficha maestra tiene el vigente, verificar a qué edición e identificador corresponde esa página, reenviar o pedir la corrección al canal o a quien conserve el dato, anotarlo en el registro y volver a mirar la página pública.

</details>

**6. ¿Por qué se prefiere la materia específica a la general?**

<details><summary>Respuesta</summary>

Porque sitúa el libro junto a los que responden a la misma necesidad. La general lo mezcla con temas que el lector no busca. La condición es que la específica sea verdadera.

</details>

**7. ¿Puedes declarar que tu EPUB cumple una norma de accesibilidad porque tiene índice navegable?**

<details><summary>Respuesta</summary>

No. Un rasgo no equivale a la conformidad con una norma completa. Puedes describir lo que comprobaste y dejar la declaración de conformidad para cuando exista una evaluación.

</details>

**8. ¿Qué datos de la ficha envejecen más deprisa?**

<details><summary>Respuesta</summary>

La disponibilidad y el precio, y en preventa también la fecha. Por eso el registro de canales necesita revisiones y no una sola comprobación.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Metadato | metadata | Dato que describe una obra o un producto, como autoría, idioma o formato. |
| Ficha maestra | master record | Documento único del que se copian los datos hacia todos los canales. |
| Sinopsis | book description | Texto que informa de tema, público y contenido del libro. |
| Materia o categoría | subject category | Posición del libro en una clasificación temática compartida. |
| Palabra clave | keyword | Término o frase añadido para relacionar el libro con consultas de búsqueda. |
| Contribución | contributor role | Función que cumple una persona en la obra: autoría, traducción, ilustración. |
| ONIX | ONIX for Books | Formato de intercambio estructurado de información sobre libros. |
| Disponibilidad | availability | Estado que indica si el producto puede pedirse y cuándo. |
| Descubribilidad | discoverability | Posibilidad de que un libro sea encontrado por quien puede interesarse en él. |

## Evidencia y criterio de aceptación

El artefacto es `ficha-libro.md`, acompañado de `registro-canales.md`. Debe incluir la ficha completa del libro con sinopsis, categorías y palabras clave.

Lista de verificación:

- Cada campo tiene valor o la marca de pendiente con responsable.
- Los valores firmes indican fuente y fecha.
- La sinopsis existe en versión corta y larga y no revela lo que no debe.
- Hay materia principal justificada y descartes anotados.
- Las palabras clave describen el contenido y no usan nombres ni títulos ajenos.
- Los datos internos del EPUB o del PDF coinciden con la ficha.
- Se ha comprobado al menos la versión pública o simulada en dos canales.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Completitud | Faltan campos esenciales | Campos completos o pendientes declarados | Cada dato con fuente, fecha y responsable |
| Descripción | Genérica o publicitaria | Dice tema, público y contenido | Además declara límites y se probó con otra persona |
| Clasificación | Sin razones | Principal justificada | Compara alternativas y libros cercanos |
| Consistencia | No se comprobó | Comparación en dos canales | Registro con correcciones y revisión prevista |

## Límites

Esta clase enseña a construir y mantener una ficha, no a garantizar visibilidad ni ventas. Cómo ordena sus resultados cada tienda no es público en detalle y cambia; desconfía de las recetas que prometen posiciones.

Los campos, los límites de caracteres, las clasificaciones admitidas y las normas sobre títulos y palabras clave difieren entre canales y países. Verifica la documentación vigente de cada uno. El estudio a fondo de normas e identificadores corresponde al bloque Metadatos, identificadores y descubribilidad.

Si usas inteligencia artificial para proponer sinopsis o palabras clave, trátalas como borradores: suelen añadir virtudes que el libro no tiene y temas que no toca. Comprueba cada afirmación contra el texto y declara el uso. No le entregues un manuscrito inédito a un servicio sin conocer sus condiciones.

En cuanto a derechos, no copies sinopsis ajenas ni frases de reseñas sin permiso o sin base legal, y no atribuyas elogios que no existen. En cuanto a accesibilidad, una sinopsis de frases claras y párrafos cortos se entiende mejor también con lector de pantalla.

### ¿Cuántas palabras clave hacen falta?

Las que describan consultas distintas y ciertas, dentro del límite del canal. Diez variantes de la misma idea aportan menos que cinco caminos diferentes hacia el libro.

### ¿Puedo cambiar la ficha después de publicar?

Muchos campos descriptivos sí, y conviene hacerlo si detectas confusión. Los que definen el producto, como título, autoría o formato, pueden implicar una nueva edición o un nuevo identificador. Consulta las reglas de tu agencia y de cada canal.

## Fuentes

- EDItEUR, *ONIX for Books*, documentación de la norma de intercambio. Qué respalda: la existencia de campos estructurados y códigos controlados para describir libros. (oficial; verificada: https://www.editeur.org/83/Overview/; consultada el 2026-12-25)
- EDItEUR, *Thema*, esquema de clasificación temática para el comercio del libro. Qué respalda: la clasificación por materias y calificadores. (oficial; verificada: https://www.editeur.org/151/Thema/; consultada el 2026-12-25)
- Book Industry Study Group, *BISAC Subject Headings*. Qué respalda: el uso de una lista controlada de materias en el comercio. (sin confirmar)
- Library of Congress, documentación de los formatos MARC. Qué respalda: la catalogación estructurada en bibliotecas. (verificada: https://www.loc.gov/marc/; consultada el 2026-12-25)
- Dublin Core Metadata Initiative, *DCMI Metadata Terms*. Qué respalda: la noción de elementos descriptivos normalizados. (verificada: https://www.dublincore.org/specifications/dublin-core/dcmi-terms/; consultada el 2026-12-25)
- W3C, especificación *EPUB 3*. Qué respalda: los metadatos que van dentro del archivo digital. (oficial; verificada: https://www.w3.org/TR/epub-33/; consultada el 2026-12-25)

## Conexiones y siguiente paso

Esta clase recoge los textos de Portada, contraportada y solapas y los datos de Páginas preliminares: portada, legales, dedicatoria, y los ordena para que puedan viajar. Alimentará el Dossier de producción y la Lista de verificación final antes de publicar, y más adelante el cargo de Responsable de metadatos y el bloque Metadatos, identificadores y descubribilidad.

El siguiente paso es ISBN y depósito legal. En tu ficha hay un campo que quizá dice «pendiente»: allí verás qué identifica exactamente ese número, cuántos necesitas y qué trámites pueden acompañar la publicación en tu país.

---

<div align="center">

**[← Clase 20.18](../../20/18/README.md) · [📘 Bloque 20](../../../partes/20-construccion-integral-de-un-libro.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 20.20 →](../../20/20/README.md)**

[⏮ Bloque 19](../../../partes/19-correccion-y-edicion-profesional.md) · [Bloque 21 ⏭](../../../partes/21-editorial-tradicional-y-cargos.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
