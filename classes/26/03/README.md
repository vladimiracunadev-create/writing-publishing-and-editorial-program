<div align="center">

# 📗 Clase 26.03 — EPUB reflowable y fixed layout

**Bloque 26 · Digital publishing, EPUB y accesibilidad · clase 3 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 26.02](../../26/02/README.md) · [📘 Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.04 →](../../26/04/README.md)**

[⏮ Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [Bloque 27 ⏭](../../../partes/27-metadatos-identificadores-y-descubribilidad.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md) · [Especialista en accesibilidad editorial](../../../roles/especialista-accesibilidad.md) · [Especialista en metadatos e ONIX](../../../roles/especialista-metadatos-onix.md) · [Archivista y especialista en preservación digital](../../../roles/archivista-preservacion-digital.md)

## Antes de empezar

En las dos clases anteriores viste qué cambia al pasar a digital y qué hay dentro de un EPUB. Sabes que el paquete declara recursos y un orden de lectura, y que los capítulos son documentos XHTML con estilos. Ahora toca una decisión que condiciona todo lo demás: si el contenido va a **fluir** o si cada página va a quedar **fijada**.

El caso es inventado. La ilustradora Marina Ortiz y el autor Andrés Ortega, personajes ficticios, preparan *La nube que no quería llover*, un álbum infantil de treinta y dos páginas. En muchas de ellas el texto rodea el dibujo, sube con la lluvia o está escrito sobre el cielo. La pequeña editorial que lo publica también tiene en catálogo un ensayo sin imágenes sobre la memoria del barrio y un manual de cocina con fotos paso a paso. Lucía Ferrer, la editora, quiere un criterio que sirva para los tres libros y no una intuición distinta para cada uno.

Vas a producir un archivo llamado `criterio-formato.md` con tu regla de decisión por tipo de libro y dos muestras probadas, una que fluye y otra de diseño fijo, con lo que observaste en cada una. Te servirá para el proyecto de EPUB accesible al final del bloque.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar cómo se compone un EPUB que fluye y uno de diseño fijo.
2. Identificar, en un libro concreto, qué parte del significado depende de la posición.
3. Elegir formato justificando el contenido, el público y los dispositivos.
4. Reconocer en el paquete las propiedades que declaran el diseño fijo.
5. Enumerar los costes del diseño fijo en adaptación, accesibilidad y compatibilidad.
6. Proponer alternativas que conserven la función de un diseño sin fijar todo el libro.

## Por qué importa

La elección de formato parece un detalle técnico y es una decisión editorial. Determina si una abuela con la vista cansada podrá agrandar la letra del cuento que lee a su nieto, si el libro podrá escucharse, si se verá en un teléfono y cuánto costará corregir una errata. También determina en qué tiendas y aparatos funcionará bien, porque el soporte del diseño fijo es desigual.

Equivocarse en una dirección produce un álbum desarmado: el texto se separa del dibujo que lo explica. Equivocarse en la otra produce una novela atrapada en páginas diminutas, que obliga a ampliar y desplazarse en cada renglón. El segundo error es frecuente cuando alguien convierte un PDF de imprenta «para que quede igual» sin preguntarse qué significa igual en una pantalla.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Texto que fluye | El programa reparte el contenido según pantalla y ajustes | Permite adaptar la lectura a la persona |
| Diseño fijo | Cada documento tiene dimensiones y posiciones declaradas | Conserva composiciones donde la posición significa |
| Propiedades de diseño | El paquete declara cómo presentar cada documento | El programa no adivina la intención |
| Pantalla de lectura | La página fija se escala, no se recompone | En pantallas pequeñas la letra se vuelve ilegible |
| Accesibilidad | El orden y el texto real deben existir bajo el diseño | Un dibujo con letras no se puede escuchar |

## La idea, paso a paso

### Lo que hace un EPUB que fluye

En un EPUB que fluye, llamado en inglés *reflowable*, el documento describe contenido en orden: un título, un párrafo, una imagen, otro párrafo. El programa de lectura coloca cada cosa a continuación de la anterior, parte las líneas según el ancho disponible y reparte todo en pantallas o en un desplazamiento continuo. Si el lector sube la letra, el texto ocupa más pantallas, y nada se rompe porque nada tenía un lugar fijo.

El editor controla la jerarquía, el orden y una propuesta de estilo. No controla dónde acaba cada pantalla. Puede pedir que un capítulo empiece en pantalla nueva o que un título no se separe de su primer párrafo, pero son peticiones que el programa atiende en mayor o menor medida, como verás en la clase sobre estilo.

Las imágenes en un libro que fluye se comportan como un bloque más. Se les pide que no superen el ancho de la pantalla y que acompañen al texto que las menciona. Puede que aparezcan al final de una vista, con el pie en la siguiente, si no se cuida.

### Lo que hace un EPUB de diseño fijo

En el **diseño fijo** cada documento de contenido corresponde a una página, con unas dimensiones declaradas. Los elementos se colocan con coordenadas: esta frase aquí, este dibujo detrás. El programa no recompone; escala la página completa para que quepa en la pantalla, como si ajustaras el zoom de una lámina.

En el paquete, esto se declara con la propiedad `rendition:layout` con valor `pre-paginated`. El valor por defecto, cuando no se dice nada, es el que fluye. Puede declararse para todo el libro o variarse documento por documento, de modo que la mayor parte fluya y unas páginas concretas queden fijas.

```xml
<meta property="rendition:layout">pre-paginated</meta>
<meta property="rendition:spread">landscape</meta>
```

Cada documento XHTML de diseño fijo indica su tamaño con una etiqueta `viewport`:

```xml
<meta name="viewport" content="width=1200, height=1600"/>
```

Las cifras del ejemplo son ilustrativas. Lo importante es que la proporción corresponda a la del arte original y que todas las coordenadas se calculen sobre ella. Si el documento es SVG, sus medidas se toman del atributo `viewBox`.

La segunda propiedad del ejemplo, `rendition:spread`, orienta sobre cuándo mostrar dos páginas enfrentadas. Con ella y con propiedades que indican qué página va a la izquierda o a la derecha puedes recuperar, donde el aparato lo permita, la doble página del papel. La palabra clave es «orienta»: un teléfono en vertical mostrará normalmente una sola página.

### Por qué las dos opciones tienen costes distintos

El texto que fluye paga con apariencia. No puedes asegurar dónde caerá un corte, qué tipografía se verá ni cuántas líneas habrá junto a un dibujo. El diseño fijo paga con adaptación. La persona que lee no puede agrandar solo la letra: agranda la página entera y entonces debe desplazarse. Y el paquete tiene más trabajo de producción, porque cada página se compone, se revisa y se corrige por separado.

Hay un coste menos visible. Si el texto está en capas absolutas, su orden en el código puede no coincidir con el orden visual. Una voz sintética lee el código, no la vista. Una página donde la frase de abajo está escrita primero en el archivo sonará al revés. Con el texto que fluye ese riesgo es menor, porque el orden visual suele seguir al del documento.

También hay diferencias de **compatibilidad**. El soporte del diseño fijo varía entre programas y aparatos, y algunas tiendas aplican sus propias condiciones. Antes de producir un libro así, hay que probar en los destinos previstos y consultar la documentación vigente de cada plataforma.

![Comparación entre el EPUB que fluye, cuyo texto se recompone según el lector, y el de diseño fijo, que conserva posiciones](../../../assets/diagramas/clases/26-03-1.svg)

La figura contrapone dos promesas. La primera se cumple repartiendo, la segunda conservando. La conclusión es que no son mejoras una de otra, sino respuestas a necesidades distintas. Deja de valer en los libros mixtos, donde unas páginas fluyen y otras se fijan, y en los libros donde la imagen única con texto transcrito resuelve ambas cosas a la vez.

### Preguntar qué significa la posición

El criterio central es este: ¿la posición de los elementos **transmite** algo que se perdería al reordenar?

En el ensayo sobre la memoria del barrio, no. Que un párrafo empiece a mitad de página no quiere decir nada. Puede fluir con toda tranquilidad.

En el manual de cocina, parcialmente. Las fotos ilustran pasos y deben quedar junto a ellos. Pero la relación «paso y foto» se puede expresar con orden y con pies de foto, sin necesidad de posiciones. El lector que agranda la letra seguirá viendo la foto del paso tres antes o después del paso tres. Para este libro, fluir bien diseñado suele ser mejor que fijar.

En el álbum, sí en varias páginas. Cuando la nube dice «me quedo arriba» y las palabras están arriba del todo, y en la página siguiente caen en diagonal con la lluvia, la disposición es parte del relato. Si el texto fluye, las palabras que caían quedan en un párrafo recto y la escena pierde su gracia. Esa es una razón legítima para el diseño fijo.

Fíjate en que «hay muchas imágenes» no basta como argumento. Un libro de divulgación lleno de fotografías puede fluir perfectamente. Lo que pide fijar es que las imágenes y el texto dependan de su relación espacial.

![Cuatro cuadrantes que cruzan la dependencia de la posición con la cantidad de texto para orientar la elección de formato](../../../assets/diagramas/clases/26-03-2.svg)

La matriz cruza dos variables: cuánto depende el significado de la posición y cuánto texto hay. La conclusión es que el diseño fijo tiene su terreno natural donde la posición importa mucho y el texto es breve. Deja de valer como regla automática: el público, el aparato y la accesibilidad pueden desplazar un libro de cuadrante, por ejemplo un álbum que se leerá sobre todo en teléfonos.

### El cómic y los formatos intermedios

El cómic plantea un caso particular. La página es una composición de viñetas y el orden de lectura es parte del lenguaje. Suele entregarse como diseño fijo o como secuencia de imágenes. Algunas plataformas ofrecen una lectura guiada que amplía viñeta por viñeta. Esa función depende de la plataforma y no la garantiza el formato por sí solo.

El problema es la accesibilidad. Un globo de diálogo dentro de un dibujo es una imagen para el programa. Para que pueda escucharse hace falta un texto asociado, en orden, que describa la viñeta y transcriba los diálogos. Es un trabajo editorial serio y rara vez se hace sin planificarlo.

Los libros mixtos permiten otra salida: texto que fluye para casi todo y unas láminas fijas donde hacen falta. Ten presente que la mezcla exige probar la transición en cada lector, porque algunos la manejan mal.

### La pantalla es parte de la composición

En papel, el formato de página lo eliges tú. En digital, la página fija se encaja en pantallas que no elegiste. Cuando la proporción de tu página no coincide con la del aparato, sobran franjas vacías arriba y abajo o a los lados. Una página muy alargada se ve cómoda en un teléfono en vertical y pequeña en una tableta apaisada, y con una doble página ocurre lo contrario.

No existe una proporción que sirva para todo. Lo razonable es elegir la que corresponda al aparato principal de tu público y aceptar las franjas en los demás. Si el álbum se va a leer en tabletas, la proporción puede acercarse a la del libro impreso. Si la mayoría leerá en teléfono, quizá el diseño fijo no sea la respuesta.

La **orientación** también se declara. Puedes indicar que una publicación se prefiere en horizontal o en vertical, pero no puedes girar el aparato de nadie. En una prueba, pide a alguien que abra la muestra sin instrucciones y observa si se pregunta cómo girar el teléfono. Si tiene que adivinarlo, la composición no está ayudando.

Las dobles páginas exigen un cuidado extra con el **lomo** virtual, la línea central donde se juntan las dos mitades. En un aparato que las muestra juntas, un dibujo que cruza ambas puede quedar con una ligera separación o perfectamente unido según el programa. No pongas en esa línea un rostro ni una palabra que no se pueda partir.

### Probar la voz en una página fija

El caso de la voz merece un ejemplo, porque es donde más se nota el descuido. Supongamos una página ficticia con tres elementos: una frase de la nube arriba, el dibujo en el centro y la respuesta del jardín abajo. En el archivo, por cómo se fue construyendo, están así: primero la respuesta, después el dibujo, después la pregunta. Visualmente la página está bien. Al escucharla, el jardín contesta antes de que la nube hable.

La corrección es reordenar los elementos en el documento para que el orden del código sea el orden de lectura, y dejar que el estilo los coloque donde van. Es el mismo principio que en la estructura semántica: la posición visual se pone con CSS y la secuencia lógica con el orden del contenido.

Después hay que escuchar otra vez. No basta con confiar en el código, porque algunos programas tratan los elementos posicionados de forma particular. La prueba es el criterio. Anota qué aplicación usaste, qué voz y qué escuchaste exactamente.

El texto alternativo de la imagen también se escucha. Si repite la frase de la nube, la oirás dos veces. Si describe la escena en tres párrafos, interrumpe el cuento. Una frase breve que aporte lo que el texto no dice, por ejemplo que el jardín está agrietado y la nube es gris, suele bastar. El bloque de accesibilidad enseña a decidirlo.

### Alternativas antes de fijar todo

Antes de decidir por el diseño fijo conviene recorrer las alternativas. Muchas veces la función se conserva sin posiciones.

**Imagen y texto en bloques.** La ilustración ocupa el ancho de la pantalla y el texto va debajo, como un párrafo real. El lector agranda la letra sin tocar el dibujo. Se pierde que las palabras «caigan», pero la escena se entiende y puede escucharse.

**Imagen única con texto transcrito.** La composición completa se entrega como imagen, con una descripción y el texto en párrafos a continuación. Se conserva la vista y se ofrece una vía legible. A cambio se duplica contenido.

**Rediseñar la disposición.** Un recuadro lateral se convierte en recuadro después del párrafo. Dos columnas se convierten en dos secciones. Una tabla ancha se divide. Aquí se cambia la forma y se guarda la relación.

**Ofrecer dos ediciones.** Una fija para tabletas y una que fluye para lectores pequeños o con voz. Es una solución honesta y cara: duplica producción, pruebas y correcciones. Solo vale si hay capacidad de mantener las dos.

### Qué se rompe al fijar y cómo se nota

La mejor manera de medir los costes es mirar. Toma una página fija con texto superpuesto a un dibujo y ábrela en un teléfono. Si el ancho de la página es mayor que el de la pantalla, el programa la reduce y la letra se hace pequeña. Si amplías para leer, pierdes el dibujo completo y tienes que moverte. Un niño o una persona con baja visión pueden abandonar ahí.

Luego activa la voz del sistema. Puede que no lea nada, porque el texto está dibujado en la imagen. O que lea las frases en un orden extraño. O que anuncie «imagen» sin más. Cada uno de estos síntomas señala un trabajo pendiente: texto real en el documento, orden lógico en el código y descripciones para las imágenes.

Un truco de comprobación: desactiva los estilos en un navegador de escritorio al abrir el XHTML suelto. Lo que veas, en ese orden, es aproximadamente lo que recibirá una tecnología que ignore la disposición. Si el texto aparece desordenado, el orden del archivo necesita trabajo.

### Cómo se produce un diseño fijo sin perder el texto

La manera cuidadosa de fijar una página es separar capas. El dibujo va como imagen de fondo sin letras. El texto se coloca encima como texto real, con posiciones en el estilo. Así las palabras se pueden seleccionar, buscar y leer en voz alta, y se corrigen sin rehacer el dibujo.

```xml
<div class="pagina">
  <img src="../imagenes/p07.jpg" alt="Una nube gris mira un jardín seco desde arriba."/>
  <p class="voz">Me quedo aquí, dijo la nube.</p>
</div>
```

El ejemplo es ilustrativo: en una obra real la hoja de estilo colocaría el párrafo sobre el cielo. El texto alternativo describe lo que el dibujo aporta y no repite la frase que ya está escrita.

Muchos programas de diseño exportan diseño fijo directamente. La exportación suele ser cómoda y puede dejar cientos de fragmentos de texto, uno por línea o por letra, que la voz lee a trozos. Abre el resultado y revisa. La clase EPUB: estructura y paquete te dio los medios para hacerlo.

![Secuencia de cinco preguntas para elegir entre texto que fluye y diseño fijo, con una prueba en pantalla pequeña antes de decidir](../../../assets/diagramas/clases/26-03-3.svg)

El flujo ordena las preguntas y termina con una prueba. La conclusión es que la decisión no se toma en la mesa sino con una muestra en el aparato de destino. Deja de valer si las respuestas ya vienen impuestas por un contrato o por la plataforma, y entonces sirve para informar de lo que se perderá.

### Hablar con quien ilustra y con quien diseña

La decisión de formato se comparte, y conviene ponerla sobre la mesa antes de que exista el arte final. Una conversación útil cubre cuatro preguntas: qué páginas dependen de la posición, en qué aparatos se leerá, si el texto irá dibujado o separado y quién describirá las imágenes. Con esas respuestas, el diseño puede planificarse con márgenes de seguridad y la ilustración puede prever zonas libres.

También hay que hablar de expectativas. Quien ilustra puede preferir el control total y con razón: cada página es una obra. Quien edita tiene que defender además a quien no puede ver bien o lee en un aparato pequeño. No se trata de que alguien gane. Se trata de decir los costes con claridad y decidir juntos, dejando por escrito la razón.

Si el contrato de ilustración fija la entrega en capas, con el texto aparte, se evita una discusión meses después. Qué debe figurar en un contrato depende de cada caso y de la ley aplicable; esto no es asesoría legal.

### Decisiones y consecuencias a largo plazo

Elegir formato también es elegir cuánto costará mantener el libro. Una errata en un libro que fluye se corrige en el texto y se vuelve a exportar. Una errata en un diseño fijo puede obligar a mover líneas para que no se salgan del globo o del recuadro. Una traducción al mismo formato multiplica el trabajo, porque el texto traducido suele ocupar más o menos espacio y las posiciones dejan de cuadrar.

Por eso conviene que las cajas de texto tengan holgura, que el arte se entregue sin letras incrustadas y que se guarde el archivo de origen por capas. Son decisiones que se toman antes de ilustrar y son mucho más baratas en ese momento. Una ilustradora informada dibuja dejando aire donde irá el texto y no pinta palabras dentro de las nubes.

## Ejemplo guiado

Lucía aplica el criterio a los tres libros. Todo es ficticio.

**Ensayo sobre la memoria del barrio.** Posición sin significado, mucho texto. Decisión: texto que fluye. Muestra: capítulo dos, probado con letra mínima y máxima. Observación: las citas largas se distinguen por margen y espacio; los números de nota siguen llevando y devolviendo.

**Manual de cocina.** Primera idea de la diseñadora: fijar las páginas de receta, porque «la foto va junto al paso». Lucía pregunta qué significa ese «junto». Significa que cada foto ilustra un paso y debe aparecer cerca. Propone esto:

- Antes: página fija con dos columnas, foto a la derecha, pasos a la izquierda.
- Después: cada paso como elemento de una lista numerada, seguido de su foto con texto alternativo; lista de ingredientes como bloque previo.

En la prueba en teléfono, la versión que fluye se lee sin mover la página y la voz anuncia los pasos en orden. La pérdida es que ya no se ven ingredientes y pasos a la vez. La editorial añade un enlace desde cada paso a los ingredientes.

**Álbum.** Posición con significado en doce de las treinta y dos páginas. Se evalúan dos caminos. Primero, imagen y texto en bloques: la historia se entiende pero la lluvia de palabras desaparece. Segundo, diseño fijo con capas: el juego se conserva. Se decide el segundo para la edición destinada a tabletas, con texto real sobre el dibujo, orden comprobado con voz y descripciones. Y se escribe una nota para la ficha del libro:

> «Edición de diseño fijo: conserva la composición de las páginas y está pensada para tabletas. La letra no se puede agrandar sin ampliar la página.»

La nota es una frase ficticia de ejemplo, y es importante porque evita que alguien compre el libro pensando que funcionará igual en un lector pequeño. Lo que Lucía no promete es la conformidad de accesibilidad: hasta que se pruebe, no la declara.

### Segundo caso: la guía de aves

Lucía recibe otra consulta. Un naturalista ficticio, Javier Torres, quiere publicar una guía de aves con una ficha por especie: dibujo, mapa, nombre, descripción y calendario. En el papel cada especie ocupa una página. Javier asume que la versión digital debe conservar esa página.

Lucía aplica el criterio. La posición no transmite nada: las cinco piezas forman una ficha y su orden puede ser cualquiera que se mantenga estable. El público consultará en el campo, con el teléfono en la mano y quizá con sol. La letra ampliable y el buen contraste importan más que la composición. Decide texto que fluye con una sección por especie, enlaces a un índice de nombres y el calendario como tabla con encabezados.

Javier objeta que con el texto fluyendo no verá el mapa junto a la descripción. Es cierto, y Lucía lo reconoce. Le ofrece colocar el mapa inmediatamente después del nombre, con un pie que diga la zona en palabras, de modo que el dato exista aunque el mapa no se vea. Prueban con la letra al máximo y la ficha se recorre de arriba abajo sin desplazamiento lateral. Se anota la pérdida, la visión simultánea, y se acepta.

El contraste con el álbum muestra la regla en acción: dos libros muy ilustrados y dos decisiones opuestas, porque en uno la posición es parte del relato y en el otro es solo una forma de organizar.

## Práctica

**Materiales.** Dos o tres páginas de un libro con imágenes (propias o con licencia), un editor de EPUB o de código, un teléfono o una tableta, un lector de EPUB de escritorio y la voz del sistema. Tiempo estimado: tres horas.

1. (20 minutos) Describe por escrito qué significa la posición en cada página. Si no puedes decir qué aporta, escribe «nada».
2. (40 minutos) Construye una versión que fluye: texto en párrafos, imagen con texto alternativo y orden lógico.
3. (60 minutos) Construye una versión fija de la página más difícil: dimensiones en el `viewport`, texto real encima de la imagen y la declaración en el paquete.
4. (30 minutos) Abre ambas en dos dispositivos. Anota letra, desplazamiento, orientación y doble página.
5. (20 minutos) Activa la voz y anota el orden en que lee.
6. (20 minutos) Rellena una ficha por página con la decisión y la pérdida aceptada.

**Entregables.** `criterio-formato.md` con la regla de decisión, las dos muestras (`muestra-fluye.epub` y `muestra-fija.epub`) y las capturas. Anota aplicaciones, versiones y fecha.

## Ejercicios

**1. Clasificar.** Ubica en la matriz un poemario con caligramas, una biografía con láminas al final, un libro de actividades para colorear y una guía de viajes con mapas. *Criterio de aceptación:* cada uno lleva una razón y una duda. *Pista:* algunos pertenecen a dos cuadrantes según el público.

**2. Traducir sin fijar.** Elige una composición que dependa de la posición y propón cómo conservar su función en texto que fluye. *Criterio de aceptación:* nombras la función y lo que se pierde. *Solución comentada:* un diálogo en dos columnas enfrentadas puede convertirse en turnos con el nombre del personaje; se pierde la simultaneidad, que puedes anunciar en una línea inicial.

**3. Leer el paquete.** Dado un EPUB que declara `pre-paginated` para todo el libro, pero con un capítulo de texto largo al final, propón el cambio. *Criterio de aceptación:* usas el ajuste por documento. *Pista:* cada elemento del orden de lectura puede declarar su propia presentación.

**4. Escribir la ficha honesta.** Redacta la nota para una tienda que describa una edición fija. *Criterio de aceptación:* menciona el tipo de aparato recomendado y lo que no se puede ajustar. *Pista:* no prometas lo que no comprobaste.

**5. Estimar el mantenimiento.** Calcula en horas, con tus propios datos de práctica, cuánto costó corregir una errata en cada versión. *Criterio de aceptación:* los números salen de tu cronómetro y explicas la diferencia. *Solución comentada:* lo habitual es que la fija cueste más porque hay que revisar la disposición, pero informa lo que mediste.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Novela con letra diminuta en el teléfono | Se fijó un libro de texto corrido | Producir texto que fluye desde el manuscrito |
| La voz no lee nada | Texto dibujado dentro de la imagen | Separar arte y texto real |
| La voz lee en desorden | El orden del código no sigue el visual | Reordenar el documento y volver a probar |
| Frases que se salen del globo | Traducción o fuente distinta sin holgura | Ampliar cajas y probar con la letra final |
| Doble página partida en teléfono | Se asumió vista de dos páginas | Diseñar cada página para leerse sola |
| Álbum desarmado | Se hizo fluir una composición que significaba | Fijar esas páginas o entregar imagen con texto |

El primer error es el más común y el más fácil de evitar: preguntar antes de convertir. El segundo es el más grave para quien lee, porque el libro no existe para esa persona aunque se vea perfecto en pantalla.

## Autoevaluación

**1. ¿Cuál es la diferencia esencial entre los dos tipos?**

<details><summary>Respuesta</summary>

En el texto que fluye el programa decide dónde cae cada línea según la pantalla y los ajustes. En el diseño fijo cada página tiene dimensiones y posiciones declaradas y se escala entera.

</details>

**2. ¿Cómo se declara el diseño fijo en el paquete?**

<details><summary>Respuesta</summary>

Con la propiedad `rendition:layout` y el valor `pre-paginated`, para todo el libro o por documento, y con las dimensiones de cada documento en su etiqueta de ventana gráfica o en el `viewBox` si es SVG.

</details>

**3. ¿Que un libro tenga muchas fotos exige diseño fijo?**

<details><summary>Respuesta</summary>

No. Lo exige que el significado dependa de la relación espacial. Las fotos que acompañan pasos pueden fluir si el orden y los pies conservan la relación.

</details>

**4. ¿Qué riesgo de accesibilidad es típico del diseño fijo?**

<details><summary>Respuesta</summary>

Que el texto esté dentro de la imagen o que el orden del código no coincida con el visual, de modo que una voz sintética no lea o lea mal. Además no se puede agrandar solo la letra.

</details>

**5. ¿Qué puede hacer la propiedad de doble página?**

<details><summary>Respuesta</summary>

Orientar al programa sobre cuándo mostrar dos páginas enfrentadas, según orientación y aparato. No obliga: en pantallas pequeñas lo habitual es una página.

</details>

**6. ¿Cuándo tendría sentido ofrecer dos ediciones?**

<details><summary>Respuesta</summary>

Cuando hay públicos o aparatos que una sola no sirve y existe capacidad para producir, probar y corregir las dos sin que diverjan.

</details>

**7. ¿Por qué conviene dibujar sin texto?**

<details><summary>Respuesta</summary>

Porque permite usar texto real, corregir y traducir sin rehacer la ilustración, y hace posible la búsqueda y la lectura en voz alta.

</details>

**8. Una autora insiste en «que se vea igual que el papel». ¿Qué le preguntas?**

<details><summary>Respuesta</summary>

Qué elementos de la disposición significan algo y en qué aparatos quiere que se lea. Con eso decides qué conservar, qué traducir y qué coste aceptar, y le muestras muestras probadas.

</details>

**9. ¿Por qué la proporción de la página fija importa?**

<details><summary>Respuesta</summary>

Porque la página se escala para caber en la pantalla. Si las proporciones no coinciden quedan franjas vacías y el contenido se ve más pequeño. Conviene elegirla según el aparato principal del público y probar en los demás.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Texto que fluye | reflowable | Contenido que el programa redistribuye según pantalla y ajustes. |
| Diseño fijo | fixed layout | Presentación con dimensiones y posiciones declaradas por página. |
| Presentación por defecto | default rendition | Forma de mostrar el libro que declara el paquete si no se indica otra cosa. |
| Ventana gráfica | viewport | Declaración de ancho y alto con la que se calcula la disposición de un documento. |
| Doble página sintética | synthetic spread | Dos páginas que el programa muestra juntas en una pantalla. |
| Lectura guiada | guided view | Función de algunas plataformas que amplía una zona de la página tras otra. |
| Capa de texto | text layer | Texto real colocado sobre el arte en una página fija. |

## Evidencia y criterio de aceptación

El artefacto es `criterio-formato.md`: criterio de decisión por tipo de libro con un ejemplo probado de cada formato.

Lista de verificación:

- La regla nombra el significado de la posición, el público y los aparatos.
- Hay una muestra que fluye y otra fija, abiertas en al menos dos dispositivos.
- Se anotan orden de lectura con voz y ampliación.
- Cada decisión declara qué se pierde.
- No se declaran conformidades que no se comprobaron.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Elige por gusto o por costumbre, sin muestra probada. |
| Suficiente | Justifica cada tipo de libro y prueba ambas muestras. |
| Sólido | Además plantea alternativas al diseño fijo, registra la voz y el coste de corrección y redacta la advertencia para quien compra. |

## Límites

La clase no enseña a maquetar un diseño fijo completo ni cubre los formatos propietarios de cada plataforma. No trata en profundidad las obras con sonido sincronizado ni los libros interactivos, que tienen clases propias.

El soporte varía. Una propiedad descrita en la especificación puede no respetarse en un programa concreto, y las condiciones de las tiendas cambian: verifica la vigencia antes de producir. Las observaciones de tu práctica valen para las versiones que probaste.

Sobre accesibilidad: el diseño fijo no impide por sí mismo que haya texto real y orden lógico, pero suele dejar sin ajuste a parte del público. Sé transparente. Sobre derechos: no uses ilustraciones de terceros sin permiso; las licencias de una imagen pueden limitar el formato o la tirada. Sobre inteligencia artificial: si generas descripciones o maquetas con ella, revísalas página por página y declara el uso.

### ¿Puedo convertir mi PDF de imprenta a EPUB fijo?

Se puede con algunas herramientas, pero el resultado suele arrastrar texto partido en fragmentos y orden incorrecto. Conviene partir del original de diseño y revisar.

### ¿Puedo cambiar de formato después de publicar?

Sí en lo técnico, pero tiene consecuencias. Un cambio de diseño fijo a texto que fluye, o al revés, produce un libro distinto para quien ya lo compró: puede perder marcas, posiciones de lectura y la sensación de continuidad. Algunas plataformas tratan el cambio como una publicación nueva y otras como una actualización, según sus reglas vigentes. Antes de decidirlo, consulta la documentación de cada canal, avisa de qué cambia y conserva la versión anterior en tu archivo para poder compararlas.

### ¿Cómo sé qué aparato usa mi público?

Pregunta en lugar de suponer. Una encuesta corta a lectores anteriores, lo que cuentan las librerías o bibliotecas con las que trabajas y los datos que ofrezcan tus canales de venta dan pistas. Ninguna fuente es completa, así que prueba siempre en el aparato más pequeño que te parezca razonable: si el libro funciona ahí, funcionará en los grandes con menos problemas.

### ¿El diseño fijo es «menos EPUB»?

No. Es parte del formato. Es una elección con ventajas y costes, y la honestidad consiste en decirlos.

## Fuentes

- W3C, EPUB 3.3, Recomendación. Qué respalda: la propiedad `rendition:layout`, sus valores, las dimensiones por documento, la orientación y la doble página (oficial, consultada el 2026-12-26).
- W3C, EPUB Accessibility 1.1. Qué respalda: que las publicaciones declaren sus características de accesibilidad y que el contenido cumpla las pautas en su totalidad (oficial, consultada el 2026-12-26).
- W3C, Web Content Accessibility Guidelines (WCAG) 2.2. Qué respalda: los criterios sobre cambio de tamaño y redistribución del contenido (oficial, consultada el 2026-12-26).
- Amazon KDP, ayuda sobre vías de preparación de contenido; política comercial, verificar vigencia. Qué respalda: que las ediciones de réplica de página no permiten redimensionar el texto y que el formato cómic o infantil con lectura guiada no admite lectores de pantalla (oficial, consultada el 2026-12-26).
- DAISY Consortium, materiales sobre publicaciones accesibles. Qué respalda: buenas prácticas para libros ilustrados accesibles (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

La decisión de hoy se apoya en la estructura que viste en EPUB: estructura y paquete y prepara Libros interactivos y enriquecidos, donde la disposición se combina con acciones. Los tipos de libro que distinguiste en Literatura infantil y álbum ilustrado y en Cómic, manga y novela gráfica encuentran aquí su traducción digital. En la siguiente clase, CSS para ebooks y compatibilidad en lectores, aprenderás a proponer estilos que aguanten la libertad del lector en los libros que fluyen.

---

<div align="center">

**[← Clase 26.02](../../26/02/README.md) · [📘 Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.04 →](../../26/04/README.md)**

[⏮ Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [Bloque 27 ⏭](../../../partes/27-metadatos-identificadores-y-descubribilidad.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
