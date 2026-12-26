<div align="center">

# 📗 Clase 26.12 — Estructura semántica y orden de lectura

**Bloque 26 · Digital publishing, EPUB y accesibilidad · clase 12 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 26.11](../../26/11/README.md) · [📘 Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.13 →](../../26/13/README.md)**

[⏮ Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [Bloque 27 ⏭](../../../partes/27-metadatos-identificadores-y-descubribilidad.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md) · [Especialista en accesibilidad editorial](../../../roles/especialista-accesibilidad.md) · [Especialista en metadatos e ONIX](../../../roles/especialista-metadatos-onix.md) · [Archivista y especialista en preservación digital](../../../roles/archivista-preservacion-digital.md)

## Antes de empezar

A lo largo del bloque apareció una idea una y otra vez: un programa no ve tu página. El navegador de un lector electrónico, un lector de pantalla o una línea braille trabajan sobre la estructura que declaras, y esa estructura puede estar ausente aunque el libro se vea perfecto. Ya la tocaste al preparar el paquete EPUB, al construir la navegación y al etiquetar un PDF. Ahora la estudiarás como un tema propio, porque de ella dependen casi todas las demás cosas.

El caso es inventado. Gabriel Fuentes edita un manual de jardinería de ciento veinte páginas que su autor escribió en un procesador de texto. Cada título está hecho a mano: negrita, mayor tamaño, a veces centrado, a veces con un color. Las listas son guiones tecleados. Las notas al pie fueron escritas como números pequeños y un párrafo al final de la página. En pantalla el documento es agradable. Cuando Gabriel lo convierte a EPUB y alguien prueba con un lector de pantalla, la lista de encabezados está vacía y las notas aparecen en medio de una frase.

Al terminar tendrás un capítulo con semántica verificada y un archivo `mapa-estructura.md` con su árbol de encabezados, su orden de lectura y las pruebas que lo respaldan. Necesitas un capítulo propio, un editor que te permita ver el marcado, como Sigil o un editor de texto, y un lector de pantalla o la vista de estructura de tu programa.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar la diferencia entre aspecto y significado y por qué un programa necesita el segundo.
2. Construir una jerarquía de encabezados coherente y corregir una defectuosa.
3. Marcar listas, tablas, citas, figuras, notas y énfasis con los elementos apropiados.
4. Usar roles y tipos semánticos para las partes de un libro sin sustituir a los elementos nativos.
5. Determinar y comprobar el orden de lectura de un capítulo con elementos secundarios.
6. Producir un mapa verificable de encabezados y orden.

## Por qué importa

Leer con la vista permite saltar, hojear y reconocer de un vistazo que algo es un título o una nota. Quien escucha o lee en braille hace esas mismas cosas a través de comandos: saltar al siguiente encabezado, recorrer una lista, ir a la tabla, abrir una nota y volver. Si la estructura no está declarada, esos comandos no encuentran nada y la única opción es escuchar el libro desde el principio.

La estructura también mejora el libro para todos. Un índice se genera solo, los estilos se cambian de una vez, la conversión a otros formatos falla menos y la accesibilidad deja de depender de parches.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Elemento semántico | Declara qué es un contenido | El programa puede tratarlo según su función |
| Encabezados | Jerarquía que forma un mapa | Permiten orientarse y saltar |
| Listas y tablas | Grupos y relaciones explícitas | Informan de cuántos hay y a qué pertenece cada dato |
| Notas y referencias | Enlaces con ida y vuelta | No interrumpen ni hacen perder el sitio |
| Roles | Indican la función de una sección | Distinguen índice, glosario o bibliografía |
| Orden de lectura | Secuencia del contenido en el archivo | Si es erróneo, el texto se vuelve incomprensible |

## La idea, paso a paso

### Aspecto y significado son dos decisiones

Cuando haces un título grande y negro, tomas una decisión de aspecto. Cuando dices «esto es un encabezado de nivel dos», tomas una decisión de significado. En el diseño de un libro impreso se confunden porque el ojo deduce una de la otra. En el archivo digital están separadas: la estructura vive en el marcado y el aspecto en la hoja de estilo.

El principio de diseño es sencillo: **primero di qué es cada cosa y después decide cómo se ve**. Si decides que todos los apartados se ven en azul, cambias una línea de la hoja de estilo y el libro entero cambia. Si cada título lo formateaste a mano, cambiarás cientos de ellos y dejarás alguno olvidado.

La consecuencia para la accesibilidad es directa. El criterio de las pautas sobre información y relaciones pide que la estructura transmitida visualmente pueda determinarse por programa o esté disponible en texto. Un título hecho solo con negrita transmite algo visual que no está determinado.

![Comparación de un título hecho con negrita y tamaño frente a un título marcado como encabezado, iguales en pantalla pero distintos para la tecnología de apoyo](../../../assets/diagramas/clases/26-12-1.svg)

La comparación enseña lo que no se percibe mirando: los dos títulos pueden ser idénticos en pantalla. La conclusión es que no puedes comprobar la semántica con los ojos y necesitas otra prueba, sea mirar el marcado, sacar la lista de encabezados o escuchar. No vale decir que cualquier texto grande deba ser un encabezado: una frase destacada puede ser grande y no abrir ninguna sección.

### El elemento nativo como primera opción

El lenguaje en que está escrito un EPUB ofrece elementos que ya significan algo: párrafo, encabezados de seis niveles, lista ordenada y desordenada, lista de definiciones, tabla, cita en bloque, figura con su pie, navegación, sección, nota al margen. Usarlos da comportamiento gratis: los programas saben anunciarlos y recorrerlos.

La alternativa, usar contenedores genéricos y darles apariencia con clases, obliga a reconstruir a mano lo que se perdió, y suele reconstruirse mal. La regla: si existe un elemento para lo que quieres decir, úsalo. Los atributos de rol sirven para cuando no basta, no para reemplazar lo que ya existe.

### Encabezados: el mapa del libro

Los **encabezados** forman una jerarquía. En una publicación, lo habitual es que cada documento de contenido tenga un encabezado principal que nombra el capítulo o la parte, y que los apartados desciendan de uno en uno. Saltar de nivel uno a nivel cuatro porque te gusta su aspecto deja al lector preguntándose qué se perdió.

Tres reglas prácticas. El encabezado debe **nombrar**: «Introducción» repetido en cada capítulo orienta menos que «Introducción: el suelo». Debe **abrir** contenido: un encabezado sin nada debajo es un título suelto o una decoración. Y la jerarquía debe reflejar la relación real: si «Podas de invierno» y «Podas de verano» son hermanos, tienen el mismo nivel.

El caso del subtítulo merece cuidado. Un título con una línea secundaria no son dos encabezados: el subtítulo forma parte del mismo encabezado o es un párrafo asociado. Marcarlo como nivel dos inventa una sección que no existe.

**Contraejemplo.** En el manual de Gabriel hay una caja titulada «Consejo» que se repite treinta veces. Si cada una es un encabezado de nivel dos, la lista de encabezados se llena de ruido y los capítulos se pierden. Si el consejo es un aparte, puede marcarse como contenido complementario y con un título de nivel inferior que lo identifique, o sin encabezado y con la palabra «Consejo» al inicio. La decisión depende de si alguien querría saltar a él.

### Listas

Una **lista** declara que ciertos elementos pertenecen juntos y cuántos son. El lector anuncia «lista de seis elementos» y avisa al salir. Ordenada cuando el orden importa, como los pasos para injertar; desordenada cuando no. Lista de definiciones para términos y explicaciones, como un pequeño glosario.

Los errores más comunes son los guiones tecleados, los números escritos a mano y las listas partidas en dos por un párrafo intercalado, que reinician la numeración. Para anidar, la lista interior va dentro del elemento al que pertenece, no después como lista independiente.

### Tablas

Una **tabla** es para datos con dos dimensiones, no para colocar cosas. Lleva un título o descripción que diga de qué trata, celdas de cabecera identificadas y, cuando hay cabeceras en ambos sentidos, su alcance. El lector de pantalla puede entonces anunciar, al moverse por celdas, a qué columna y fila corresponde cada dato.

Las tablas complejas con varios niveles de cabeceras y celdas fusionadas son difíciles de recorrer y conviene simplificarlas. Si la tabla es demasiado ancha para una pantalla pequeña, considera dividirla por tema o convertirla en una lista por fila. Una tabla de maquetación, usada solo para alinear fotografías, confunde porque se anuncia como datos.

### Citas, figuras, apartes y preformato

La **cita en bloque** marca texto tomado de otra voz. No la uses para sangrar un párrafo. La atribución va junto a ella. La **figura** agrupa la imagen con su pie y hace que se entiendan como una unidad. El **aparte** señala contenido relacionado pero separable, como un recuadro. En poesía o código, donde los saltos de línea significan, usa estructuras que los preserven sin recurrir a espacios repetidos para alinear; un verso se marca como línea dentro de la estrofa, y la estrofa como grupo.

### Notas al pie y finales

Las **notas** son el clásico problema. En papel están al pie y el ojo decide cuándo bajar. En digital no hay pie de página estable, así que el patrón que funciona es una referencia en el texto que enlaza con la nota, y la nota que enlaza de vuelta. La nota se identifica como tal, y algunas aplicaciones la muestran como ventana emergente. Los tipos semánticos propios de EPUB y los roles de publicación permiten declarar qué es referencia y qué es nota; comprueba su soporte en tus aplicaciones de destino.

El número de referencia debe tener un texto que se entienda. Un enlace cuyo único contenido es un asterisco se oye como «asterisco» o no se oye. Numerar es mejor, y un rol adecuado ayuda a que se anuncie como referencia de nota.

### Roles y tipos semánticos

Además de los elementos, hay dos vocabularios para señalar partes de un libro. El atributo de **tipo** propio de EPUB, que declara por ejemplo que una sección es un capítulo, un glosario o un índice; y los roles de publicación digital, un módulo de atributos de accesibilidad con nombres como capítulo, glosario, bibliografía, referencia de nota. El primero lo aprovechan sobre todo las aplicaciones de lectura; los segundos son los que la tecnología de apoyo del navegador reconoce. A menudo se usan juntos.

Dos cautelas. Un rol mal puesto es peor que ninguno, porque promete un comportamiento falso: declarar como botón algo que no responde engaña. Y los roles no crean la estructura: un párrafo con rol de capítulo no se convierte en sección con encabezado.

### Puntos de referencia y navegación

Ya viste el documento de navegación, la tabla de contenido y los puntos de referencia llamados landmarks, que señalan la portada, el inicio del texto o el índice. Aquí conviene ver la relación: la tabla de contenido es la versión externa de tu jerarquía de encabezados. Si no coinciden, alguno miente. La lista de páginas, cuando existe una edición impresa, permite ir a un número concreto.

### Énfasis, idioma y abreviaturas

Dentro de la frase también hay significado. La cursiva puede indicar énfasis, título de obra, voz extranjera o pensamiento; solo la primera se corresponde con el elemento de énfasis. El énfasis fuerte indica importancia. Para palabras extranjeras, declara el idioma en el fragmento para que la voz lo pronuncie bien; para títulos, usa un elemento o clase propios que no prometa énfasis que no hay. Las abreviaturas menos conocidas se desarrollan la primera vez en el texto.

![Jerarquía anidada de un capítulo: libro, sección de capítulo, apartado, elementos de bloque y elementos dentro de la frase](../../../assets/diagramas/clases/26-12-2.svg)

Las capas muestran la estructura de afuera adentro. Sostienen que el trabajo se hace ordenadamente: primero las grandes partes, luego los apartados, luego los bloques y al final los detalles de frase. No significa que cada libro tenga todos los niveles; una novela breve puede no tener apartados, y no hay que inventarlos para llenar el esquema.

### Orden de lectura

El **orden de lectura** es la secuencia en que se entrega el contenido. En EPUB tiene dos niveles. El primero, entre documentos, lo fija el orden de lectura del paquete, que viste al estudiar su estructura: capítulo uno, capítulo dos. Los elementos declarados fuera de la lectura lineal, como una ampliación opcional, se alcanzan por enlace. El segundo, dentro de cada documento, lo fija el orden en que aparece el contenido en el marcado.

La hoja de estilo puede mover visualmente una caja arriba, al lado o abajo, y el orden en el archivo no cambia. Esa es la causa de muchas discrepancias. La regla: escribe el contenido en el orden en que quieres que se lea y usa el estilo para colocarlo. No uses posiciones absolutas para recomponer páginas.

El contenido secundario necesita una decisión. Un recuadro que amplía el párrafo puede ir después de él. Una biografía que no se relaciona con ningún punto concreto puede ir al final del apartado. Una figura, cerca de donde se menciona. Nunca en medio de una frase.

### Diseño fijo y maquetas complejas

En el diseño fijo y en las páginas muy compuestas, como las de un libro de actividades, el orden visual es el que manda para el ojo y el archivo puede estar ensamblado de cualquier manera. Ahí el orden hay que declararlo conscientemente y comprobarlo con el lector: elemento por elemento, a veces página por página. Es una de las razones por las que el diseño fijo cuesta más.

### Verificar, no suponer

La estructura se comprueba de cinco maneras. Sacar la **lista de encabezados** con el lector de pantalla o una herramienta, y ver si parece el índice. **Desactivar los estilos** y leer el archivo: si sigue siendo comprensible y ordenado, la estructura es buena. **Recorrer en orden** escuchando o tabulando. **Probar tablas y notas** navegando por celdas y volviendo desde la nota. Y **validar** el paquete, que detecta identificadores repetidos o marcado roto, sin juzgar si la jerarquía tiene sentido.

![Secuencia de cinco pruebas para verificar la estructura: listar encabezados, leer sin estilos, recorrer en orden, saltar a tablas y notas y corregir en el origen](../../../assets/diagramas/clases/26-12-3.svg)

El flujo ordena las pruebas de la más reveladora y barata a la más exigente, y termina donde conviene corregir: en el origen. La conclusión es que una sola pasada no basta. No vale para detectar todo: una jerarquía coherente puede estar mal en el sentido, por ejemplo con un título que no describe su apartado, y eso solo lo ve un lector.

### Ejemplos de marcado que conviene reconocer

No hace falta que escribas código de memoria, pero sí que lo leas. Un apartado correcto se parece a esto:

```html
<section role="doc-chapter" epub:type="chapter">
  <h1>Cuidar el suelo</h1>
  <p>Antes de sembrar, observa el color y la textura.</p>
  <h2>Pruebas en casa</h2>
  <ol>
    <li>Toma un puñado húmedo.</li>
    <li>Aprieta y abre la mano.</li>
  </ol>
</section>
```

Fíjate en que no hay una sola instrucción de aspecto. El tamaño del título, el color y la sangría irán en la hoja de estilo. Ahora compara con la versión defectuosa que Gabriel encontró al exportar: un párrafo con clase «titulo grande», seguido de otros párrafos que empiezan con un guion. Para el ojo el resultado puede ser idéntico. Para el programa hay cinco párrafos sin relación.

Para reconocer una tabla bien marcada, busca las celdas de cabecera declaradas con su alcance, y un título de tabla; para una nota, la pareja de enlaces con identificadores que no se repiten. Si dos notas comparten identificador, el enlace de vuelta lleva al sitio equivocado y el validador lo señalará.

### Del estilo del procesador al elemento del libro

La mayoría de los libros nacen en un procesador de texto, y la estructura se gana o se pierde ahí. La idea es que cada estilo tenga un destino conocido: Título 1 se convierte en encabezado principal; Título 2, en apartado; el estilo de cita, en cita en bloque; las listas automáticas, en listas. Los estilos personalizados de decoración, como «Párrafo con sangría especial», no necesitan equivalente semántico y no deben parecer uno.

Acuerda con el autor una plantilla con pocos estilos bien nombrados y pide que no use formato directo. No siempre lo cumplirá, así que incluye una pasada de normalización antes de convertir: busca párrafos en negrita y tamaño distinto, guiones al inicio de línea, números tecleados y dobles espacios usados para alinear. Es un trabajo aburrido y es el más rentable del proceso.

Al convertir, revisa el resultado en el editor EPUB. Algunas conversiones envuelven el texto en contenedores genéricos con clases ininteligibles o trasladan el formato directo como estilos pegados a cada párrafo. No hace falta limpiar todo a mano si el marcado esencial está bien, pero sí asegurar que la jerarquía, las listas y las notas quedaron como elementos.

### Libros que no encajan en el modelo

La poesía, el teatro y los libros con disposición expresiva plantean excepciones. Un poema visual, donde las palabras forman una figura, no se puede reducir a párrafos sin perder su efecto; puede ofrecerse como imagen con descripción, o como texto real ordenado con una nota sobre la disposición, o ambas. En teatro conviene distinguir de forma coherente el nombre del personaje, la acotación y el diálogo, para que quien escucha sepa quién habla: si el nombre se indica solo con mayúsculas o color, el lector puede oírlo como parte del parlamento. Marcarlo de manera consistente y empezar cada intervención con el nombre escrito resuelve la mayor parte del problema.

En estos casos la semántica disponible no dice todo. Haz las decisiones explícitas y documéntalas en el mapa de estructura, para que la siguiente edición no las rompa.

### Glosarios, índices y bibliografías

Las partes de consulta tienen estructuras propias que merecen cuidado, porque se usan de forma distinta que un capítulo. En un **glosario**, la persona busca un término, lee su definición y vuelve. La estructura natural es una lista de definiciones, en la que cada término y su explicación forman pareja. Si el glosario está hecho con párrafos donde el término va en negrita, el programa no puede saltar entre términos ni saber dónde termina cada definición. Cuando además el término del texto enlaza con su entrada, ofrece también el camino de regreso.

Un **índice analítico** es una lista de entradas, algunas con subentradas, que remiten a lugares del libro. En un libro de texto fluido no hay páginas fijas, así que las remisiones deben ser enlaces con un texto que signifique algo. Una entrada como «poda, 12, 45, 87» funciona en papel y en digital solo si esos números llevan a alguna parte y se distinguen entre sí. Una solución es enlazar a los apartados con su nombre; otra, conservar los números de la edición impresa apoyándose en la lista de páginas.

Una **bibliografía** agradece una lista, porque permite saber cuántas referencias hay y saltar entre ellas. El orden alfabético debe ser el mismo en el archivo que en la vista, y los enlaces de las citas dentro del texto hacia la referencia, con regreso, ayudan a quien estudia.

### Encabezados implícitos, portadillas y páginas sin texto

Hay elementos del libro impreso que no son contenido estructurado: una portadilla que solo repite el título, una página en blanco, una cita de apertura aislada, un número de parte enorme que precede al título de capítulo. Al trasladarlos sin pensar al EPUB aparecen encabezados vacíos o repetidos, y la lista de encabezados se llena de entradas como «2» o «Parte».

La regla práctica es preguntar qué querría saltar a encontrar un lector. La parte se nombra junto con su número en un solo encabezado: «Parte dos: el suelo». La portadilla puede integrarse en la sección de inicio sin encabezado propio. La cita de apertura se marca como cita y se lee antes del título o después, según lo que el autor quiera, pero no como sección. Las páginas en blanco no tienen razón de existir en un texto que se reajusta.

### El título del documento y los metadatos de cada archivo

Cada documento de contenido tiene, además de su contenido visible, un título propio en la cabecera. Muchos programas lo anuncian al abrir el archivo o lo muestran en alguna lista, así que no conviene dejarlo como el nombre técnico generado por la conversión. Ponlo coherente con el encabezado principal. Declara también el idioma en cada documento y en el paquete; si la conversión lo dejó en otra lengua, la voz pronunciará todo mal hasta que se corrija.

### Comprobar la estructura con una herramienta propia

Si trabajas con muchos capítulos, una pequeña comprobación repetible ahorra tiempo: un listado de los encabezados de todos los documentos en orden, con su nivel. Cualquier editor con buscador permite localizarlos, y algunas herramientas generan la lista. Lo que buscas son tres patrones: saltos de nivel, encabezados repetidos sin distinción y capítulos sin ninguno. Si tienes treinta capítulos, mirar la lista de una sentada es más eficaz que abrirlos uno a uno, y delata las inconsistencias entre autores.

Guarda ese listado junto al mapa de estructura. Cuando haya una nueva edición, compáralo con el anterior: un cambio inesperado suele ser una conversión defectuosa o un estilo mal aplicado.

### Cómo pedir estructura a un autor

La mayoría de los autores no piensan en estructura, y no tienen por qué hacerlo si tú se la explicas con palabras suyas. Entrégales una hoja de una página con cuatro peticiones concretas: usar los estilos de título de la plantilla y ninguno más; escribir las listas con la función de lista; crear las notas con la función de notas; y no alinear nada con espacios o tabuladores. Acompaña cada petición con la razón en una frase: «así el índice sale solo y quien usa lector de pantalla puede saltar entre apartados».

Cuando recibas el original, revisa antes de editar. Una muestra de tres páginas basta para saber si siguieron la plantilla. Si no, decide si conviene devolverlo o normalizarlo tú, y deja constancia del tiempo que costó: es el argumento más persuasivo para el siguiente libro. Evita culpar al autor por una plantilla que nunca le explicaron.

### Lo que la estructura no arregla

Un libro puede tener una jerarquía impecable y ser difícil. Un encabezado que dice «Más cosas» no orienta aunque esté bien marcado. Un apartado de treinta páginas sin subdivisiones obliga a escuchar mucho antes de encontrar algo. Una lista de cuarenta elementos cansa. La estructura hace visible la organización del texto, pero no la mejora por sí sola: a veces la consecuencia de verificar es volver al autor y proponer que divida, titule mejor o reordene.

Esta es una de las conexiones más útiles del trabajo editorial con la accesibilidad. La pregunta «¿cómo encontraría alguien esta información sin verla?» es casi la misma que «¿está bien organizado este libro?».

## Ejemplo guiado

### Caso 1: el manual de Gabriel

Los textos y el caso son ficticios.

**Paso 1, diagnosticar.** Gabriel abre el EPUB en el lector de pantalla. La lista de encabezados está vacía. La revisión del marcado confirma que los títulos son párrafos con una clase que los agranda.

**Paso 2, inventariar.** En el capítulo sobre podas encuentra un título principal, tres apartados, dos subapartados, cuatro listas de guiones, una tabla de fechas hecha con tabulaciones, dos recuadros y tres notas.

**Paso 3, restaurar en el origen.** En el procesador aplica estilos de título según la jerarquía. Convierte los guiones en listas. Reemplaza las tabulaciones por una tabla con fila de cabecera. Usa la función de notas, no números tecleados. Recuadros: les asigna un estilo que la conversión traduce a contenido complementario.

**Paso 4, exportar y revisar el marcado.** En el editor EPUB comprueba que los encabezados tienen niveles correctos, que las notas enlazan de ida y vuelta, y corrige a mano la cabecera de la tabla, que la conversión dejó como celdas comunes. Anota ese ajuste, porque se repetirá en la próxima exportación y conviene automatizarlo o listarlo.

**Antes y después.** El fragmento antes:

> PODAS DE INVIERNO (párrafo en negrita, 18 puntos)  
> - desinfectar la herramienta (párrafo con guion)  
> - cortar en bisel (párrafo con guion)

Después: un encabezado de nivel dos «Podas de invierno» y una lista ordenada con dos pasos. Con el lector, Gabriel salta a «Podas de invierno», oye «lista de dos elementos» y al terminar «fin de lista».

**Paso 5, mapa.** Escribe el árbol: Cómo podar (1), Herramientas (2), Podas de invierno (2), Rosales (3), Frutales (3), Podas de verano (2). Comprueba que la tabla de contenido del EPUB refleja los niveles uno y dos, y decide no incluir el tres porque alargaría demasiado la lista; la decisión queda anotada.

**Paso 6, orden.** Escucha el capítulo entero. El recuadro «Consejo» aparecía antes del apartado que ilustra por una posición visual fijada en el estilo. Reubica el contenido en el archivo.

### Caso 2: un poema mal estructurado

Poema inventado:

> La regadera duerme  
> junto al muro,  
> y el agua que no usó  
> se vuelve cielo.

Primera versión: cuatro párrafos con saltos forzados y sangrías hechas con espacios. El lector anuncia pausas arbitrarias y al ampliar la letra las líneas se rompen mal. Segunda versión: la estrofa es un grupo y cada verso una línea dentro de él, con sangría por estilo. Si el verso se parte por el ancho, la continuación se sangra para que no parezca otro verso. Los dos archivos se ven iguales a letra normal; con letra grande, solo el segundo conserva la forma del poema.

## Práctica

### Taller: un capítulo con semántica verificada

**Materiales.** Un capítulo de cinco a quince páginas con al menos tres niveles de título, una lista, una tabla, una nota y un recuadro. Un editor EPUB o de texto, el validador y un lector de pantalla.

**Tiempo.** Entre dos y tres horas.

1. **Diagnóstico (20 min).** Exporta tal como está y saca la lista de encabezados. Guarda el resultado.
2. **Plan (20 min).** Dibuja el árbol deseado y marca los elementos secundarios.
3. **Marcado (60 min).** Corrige en el origen o en los documentos de contenido; no dupliques los arreglos.
4. **Roles (15 min).** Añade los tipos y roles que aporten: capítulo, referencias de nota. Comprueba que no sustituyen elementos.
5. **Pruebas (40 min).** Lista de encabezados, sin estilos, escucha, tablas y notas, validación.
6. **Mapa (15 min).** Escribe `mapa-estructura.md` con el árbol, el orden y las pruebas.

**Entregables.** `capitulo-semantico.xhtml` o el EPUB, y `mapa-estructura.md`.

## Ejercicios

### 1. Aspecto o significado

Para diez decisiones, di cuál es de cada tipo: color azul, encabezado, sangría, cita, cursiva por título de obra, lista ordenada.

**Criterio:** explica qué cambiaría si se cambiara solo el estilo. **Solución:** color y sangría son de aspecto; encabezado, cita y lista son de significado; la cursiva es aspecto de un significado, el título de obra.

### 2. Reparar una jerarquía

Recibes: 1, 3, 3, 2, 4, 1. Propón una correcta.

**Criterio:** no se salta niveles y los hermanos tienen el mismo. **Pista:** decide primero qué contiene a qué según el sentido, no según el número original.

### 3. Tabla por tabulaciones

Convierte una pequeña tabla hecha con tabuladores en una real.

**Criterio:** el lector anuncia la columna y la fila de cada dato. **Pista:** si la primera columna contiene nombres, probablemente es cabecera de fila.

### 4. Recuadros

Decide dónde colocar tres recuadros respecto del texto.

**Criterio:** ninguno corta una frase y cada ubicación se justifica. **Pista:** pregunta a qué párrafo sirve.

### 5. Notas

Crea una nota con ida y vuelta.

**Criterio:** activando la referencia llegas a la nota y vuelves al mismo lugar. **Pista:** dale un identificador único a cada referencia.

### 6. Sin estilos

Desactiva la hoja de estilo de un capítulo y anota qué deja de entenderse.

**Criterio:** cada problema se atribuye a una estructura ausente. **Pista:** si al quitar el estilo una palabra se vuelve ambigua, el estilo cargaba significado.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Lista de encabezados vacía | Títulos hechos con formato a mano | Aplicar estilos y elementos de encabezado |
| Saltos de nivel | Se eligen por tamaño | Ajustar el tamaño en la hoja de estilo |
| Guiones que se oyen uno a uno | Listas simuladas | Usar lista real |
| Cifras sin contexto en una tabla | Cabeceras no identificadas | Declarar cabeceras y alcance |
| La nota interrumpe la frase | Texto de nota en el flujo | Enlazar referencia y nota con vuelta |
| Recuadro leído antes de su tema | Posición solo visual | Ordenar el marcado |
| Roles añadidos para reparar | Se intenta parchear estructura | Usar el elemento correcto |

El error más extendido es maquetar con los ojos. No se nota hasta que alguien lo prueba, y entonces el arreglo es masivo. El segundo es añadir roles como si fueran etiquetas mágicas: un rol no construye una sección, solo declara lo que ya debería estar construido.

## Autoevaluación

**1. ¿Por qué un título en negrita no basta?**

<details><summary>Respuesta</summary>

Porque la negrita es aspecto. El programa no sabe que abre una sección, no lo incluye en la lista de encabezados ni permite saltar a él.

</details>

**2. ¿Qué problema crea saltar de nivel uno a nivel cuatro?**

<details><summary>Respuesta</summary>

Sugiere niveles intermedios que no existen y confunde la orientación. La jerarquía debe reflejar la relación del contenido.

</details>

**3. ¿Qué determina el orden de lectura dentro de un documento EPUB?**

<details><summary>Respuesta</summary>

El orden en que aparece el contenido en el marcado. La hoja de estilo puede moverlo visualmente sin cambiar la secuencia leída.

</details>

**4. ¿Para qué sirven los roles de publicación?**

<details><summary>Respuesta</summary>

Para declarar la función de partes como capítulo, glosario o nota a la tecnología de apoyo, sin reemplazar los elementos nativos.

</details>

**5. ¿Cómo se comprueba una tabla?**

<details><summary>Respuesta</summary>

Recorriéndola celda a celda con el lector y verificando que se anuncian las cabeceras correspondientes.

</details>

**6. ¿Qué dice que las pruebas sin estilos son útiles?**

<details><summary>Respuesta</summary>

Que revelan cuánto significado descansaba en el aspecto: lo que deja de entenderse no estaba declarado.

</details>

**7. ¿Qué no detecta el validador?**

<details><summary>Respuesta</summary>

Si la jerarquía y el orden tienen sentido. Detecta errores de formato y marcado, no el propósito de tus encabezados.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Semántica | semantics | Declaración del significado o función de cada contenido. |
| Encabezado | heading | Título de una sección con un nivel jerárquico. |
| Orden de lectura | reading order | Secuencia en que el contenido se entrega. |
| Rol | role | Atributo que declara la función de un elemento a la tecnología de apoyo. |
| Tipo semántico EPUB | epub:type | Atributo que describe la función de una parte del libro. |
| Cabecera de tabla | table header | Celda que identifica una fila o columna de datos. |
| Referencia de nota | noteref | Enlace en el texto que conduce a una nota. |
| Contenido complementario | complementary content | Material relacionado pero separable del flujo principal. |

## Evidencia y criterio de aceptación

El artefacto es el capítulo marcado y `mapa-estructura.md`.

Lista de verificación:

- La lista de encabezados refleja el índice del capítulo.
- No hay saltos de nivel sin justificación.
- Listas y tablas son elementos reales con cabeceras.
- Las notas enlazan de ida y vuelta.
- El orden de lectura se comprobó escuchando.
- El paquete valida sin errores.
- El mapa registra las pruebas y las decisiones.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Encabezados | Formato a mano | Jerarquía coherente | Además refleja el índice y nombra bien |
| Elementos | Simulados | Nativos correctos | Roles añadidos con prueba de soporte |
| Verificación | Solo visual | Dos pruebas documentadas | Recorrido completo con hallazgos corregidos |

## Límites

No se cubre la marcación avanzada de matemática, música o lenguas de escritura vertical, ni la creación de componentes interactivos. El soporte de roles y notas emergentes varía entre aplicaciones; prueba en las que uses y anota la versión. Las especificaciones se actualizan, verifica vigencia.

Las convenciones de estructura dependen del género: un ensayo, un recetario y una obra de teatro organizan su contenido de maneras distintas. Sobre inteligencia artificial: puede sugerir marcado, pero tiende a inventar roles o niveles; revisa y declara su uso. No introduzcas cambios en obras ajenas sin permiso. La estructura es una condición de acceso, no la garantiza por sí sola.

### ¿Puedo tener varios encabezados de nivel uno?

Lo habitual es uno por documento de contenido, que nombra la unidad. Si tu libro tiene un solo documento, la jerarquía puede organizarse de otro modo, pero decide una regla y aplícala igual en todo el libro.

### ¿Una frase destacada debe ser un encabezado?

No, si no abre una sección. Es una repetición o un énfasis visual del texto, y marcarla como encabezado ensucia la lista que la persona usa para orientarse. Decide si aporta algo al lector que escucha: si repite una oración del párrafo, puede quedar fuera del recorrido o colocarse después de él como cita destacada; si aporta una idea nueva, se integra como contenido del apartado, en el lugar donde tiene sentido leerla.

### ¿Y si mi aplicación de lectura muestra bien un libro mal marcado?

Muchas aplicaciones perdonan defectos visuales y ocultan el problema. La prueba no es cómo se ve en tu pantalla, sino qué información recibe un programa. Saca la lista de encabezados, escucha el texto y abre el marcado antes de dar el archivo por bueno.

## Fuentes

- W3C, *EPUB 3.3*, https://www.w3.org/TR/epub-33/ . Qué respalda: el paquete, el documento de navegación y el orden de lectura de la publicación (oficial, consultada el 2026-12-26).
- W3C, *WCAG 2.2*, https://www.w3.org/TR/WCAG22/ . Qué respalda: información y relaciones determinables y secuencia con significado (oficial, consultada el 2026-12-26).
- W3C, *Digital Publishing WAI-ARIA Module*. Qué respalda: los roles de publicación como capítulo, glosario y referencia de nota (sugerida, no consultada en esta versión).
- W3C, *EPUB 3 Structural Semantics Vocabulary*. Qué respalda: los valores del tipo semántico de EPUB (sugerida, no consultada en esta versión).
- WHATWG, *HTML Living Standard*. Qué respalda: el significado de los elementos nativos usados en los documentos de contenido (sugerida, no consultada en esta versión).
- DAISY Consortium, *Accessible Publishing Knowledge Base*. Qué respalda: prácticas de estructura en EPUB accesible (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Se apoya en EPUB: estructura y paquete, Navegación, tabla de contenido y landmarks, CSS para ebooks y compatibilidad en lectores y PDF accesible, y en las clases sobre Word y estilos y HTML y CSS para EPUB del bloque de herramientas editoriales.

La siguiente es Lectores de pantalla y pruebas con usuarios. Todo lo que has construido aquí se comprueba de verdad cuando lo usa alguien que depende de ello. Lleva tu capítulo y tu mapa: serán el material de la primera sesión.

---

<div align="center">

**[← Clase 26.11](../../26/11/README.md) · [📘 Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.13 →](../../26/13/README.md)**

[⏮ Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [Bloque 27 ⏭](../../../partes/27-metadatos-identificadores-y-descubribilidad.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
