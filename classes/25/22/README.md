<div align="center">

# 📗 Clase 25.22 — HTML/CSS para EPUB

**Bloque 25 · Software y producción editorial · clase 22 de 29**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 25.21](../../25/21/README.md) · [📘 Bloque 25](../../../partes/25-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 25.23 →](../../25/23/README.md)**

[⏮ Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [Bloque 26 ⏭](../../../partes/26-tipografia-diseno-y-produccion-fisica.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Jefe/a de proyectos editoriales](../../../roles/jefe-proyectos-editoriales.md) · [Diseñador/a editorial y maquetador/a](../../../roles/disenador-editorial-maquetador.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Director/a de audiolibro y productor/a de audio](../../../roles/director-produccion-audio.md)

## Antes de empezar

Vienes de editar un EPUB con Sigil y de convertir libros con Calibre. En ambos casos viste archivos con etiquetas entre signos angulares y hojas con reglas entre llaves. Probablemente cambiaste alguna por imitación y funcionó, o no. Esta clase te explica qué estabas leyendo. No pretende convertirte en desarrollador web: quiere que puedas construir un capítulo limpio, controlar lo que importa de su aspecto y saber por qué dos lectores muestran el mismo archivo de dos maneras.

El caso que nos acompañará es el de Celeste Arriaga, personaje inventado, que prepara un libro breve de crónicas de mercado. Cada crónica tiene un título, un epígrafe, párrafos corridos, algún diálogo, una lista de precios inventados, una fotografía con pie y, al final, una receta. En el documento de texto todo se distingue a simple vista. En la primera conversión automática, el epígrafe quedó pegado al primer párrafo, la lista perdió el sangrado y el pie de la foto parecía una frase más del relato.

Vas a producir dos archivos: `cronica.xhtml`, con la estructura de un capítulo, y `estilo.css`, con su hoja de estilo, además de `pruebas-lectores.md`, donde anotarás qué respetó cada lector.

Te basta un editor de texto plano. No uses un procesador de textos para escribir código: puede cambiar las comillas rectas por tipográficas y romper las reglas sin que lo notes.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar la diferencia entre estructura y presentación y decidir en cuál de las dos va cada decisión.
2. Escribir un documento XHTML bien formado con encabezados, párrafos, listas, citas, figuras y enlaces.
3. Usar clases solo cuando la etiqueta no expresa la distinción necesaria.
4. Escribir reglas CSS con selectores sencillos y prever cuál gana cuando dos se contradicen.
5. Elegir unidades que respeten las preferencias de quien lee.
6. Probar un capítulo en dos lectores, registrar las diferencias y decidir qué simplificar.

## Por qué importa

El EPUB es, en su interior, un conjunto de documentos web empaquetados. Quien no entiende su lenguaje queda a merced de lo que genere cada programa. No puede arreglar un epígrafe pegado ni distinguir un defecto de su archivo de una limitación del lector.

Además, la estructura bien marcada sirve a más personas. Un lector de pantalla permite saltar de encabezado en encabezado solo si hay encabezados de verdad. El índice se genera bien solo si la jerarquía es real. El modo oscuro funciona solo si no impusiste colores.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Estructura semántica | Cada etiqueta declara qué es un fragmento | Alimenta índice, accesibilidad y conversión |
| Clases | Un nombre distingue casos del mismo elemento | Permiten estilos propios sin duplicar etiquetas |
| Selectores y cascada | Reglas que compiten se ordenan por criterios | Explican por qué un cambio no hace efecto |
| Unidades relativas | Las medidas dependen del tamaño de letra | El libro se adapta a cada lectura |
| Diferencias de lectores | Cada aplicación interpreta a su modo | Obliga a probar y a diseñar con tolerancia |

## La idea, paso a paso

### Dos lenguajes, dos preguntas

**HTML** responde a la pregunta «¿qué es esto?». Un título, un párrafo, una cita, un elemento de lista. **CSS** responde a «¿cómo debe verse?». Sangrado, espacio, alineación, peso de la letra. En un EPUB se usa la variante **XHTML**, que es HTML escrito con las reglas estrictas de XML.

La separación tiene una consecuencia práctica enorme. Si decides que las citas llevarán más margen, cambias una regla y todas las citas del libro cambian. Si hubieras conseguido el margen con espacios o con líneas vacías, tendrías que buscarlos uno por uno. Es la misma idea de los estilos del procesador, llevada a archivos de texto.

El contraejemplo típico es marcar un título como un párrafo con letra grande. En pantalla puede verse idéntico a un encabezado. Pero el índice no lo encuentra, el lector de pantalla lo lee como una frase cualquiera y, si alguien cambia la hoja de estilo, desaparece la única señal de que era un título.

### Elementos, etiquetas y atributos

Un **elemento** suele tener una etiqueta de apertura, un contenido y una etiqueta de cierre. Puede llevar **atributos**, que añaden información.

```html
<p class="entrada">El puesto abre antes que el sol.</p>
<img src="../images/puesto.jpg" alt="Puesto de fruta al amanecer"/>
```

En la primera línea, `p` es el elemento párrafo y `class` un atributo con el valor `entrada`. En la segunda, la imagen no tiene contenido, así que se cierra sobre sí misma. En XHTML esto es obligatorio: toda etiqueta se cierra, los atributos van entre comillas, los elementos se anidan sin cruzarse y las mayúsculas importan. El carácter `&` suelto en el texto debe escribirse como `&amp;`.

El rigor tiene un motivo. Un navegador web suele perdonar errores y adivinar. Un lector de libros puede negarse a mostrar un capítulo mal formado, o mostrarlo cortado donde está el fallo. Por eso un capítulo que «se ve bien» en el navegador no está necesariamente bien para un EPUB.

### El esqueleto de un capítulo

Todo documento de un EPUB tiene la misma armazón: una declaración, el elemento raíz, una cabecera con los datos del documento y un cuerpo con el contenido.

```html
<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml"
      xmlns:epub="http://www.idpf.org/2007/ops"
      lang="es" xml:lang="es">
<head>
  <title>La primera fruta</title>
  <link rel="stylesheet" type="text/css" href="../styles/estilo.css"/>
</head>
<body>
  <section epub:type="chapter">
    <h1>La primera fruta</h1>
    <p>El puesto abre antes que el sol.</p>
  </section>
</body>
</html>
```

La lengua declarada no es un adorno. De ella dependen la partición de palabras al final de línea y la pronunciación de un lector de voz. Si el libro tiene una frase en otra lengua, se marca ese fragmento con su propio atributo de lengua.

La ruta de la hoja de estilo es relativa al documento. Los dos puntos significan «sube un nivel de carpeta». Si mueves archivos y no actualizas las rutas, el capítulo aparece sin estilo, que es uno de los fallos más fáciles de diagnosticar.

### Los elementos que de verdad usarás

Para la mayoría de los libros basta un repertorio pequeño.

Los **encabezados**, de `h1` a `h6`, expresan jerarquía y no tamaño. Un capítulo usa `h1` o `h2` según la convención que adoptes para todo el libro, y sus apartados el nivel siguiente. No saltes niveles para conseguir una letra más pequeña: la letra se ajusta en la hoja de estilo.

El **párrafo**, `p`, es la unidad del texto corrido. Cada intervención de un diálogo es un párrafo, con su raya.

El **énfasis** tiene dos parejas que conviene distinguir. `em` señala énfasis en la voz y `strong` importancia; `i` y `b` marcan cambios tipográficos sin ese valor, como el título de una obra o un término en otra lengua. Si la cursiva significa algo, usa una etiqueta, nunca solo un estilo.

Las **listas** son `ul` cuando el orden no importa, `ol` cuando importa y `li` para cada elemento. Una receta tiene una lista sin orden de ingredientes y otra ordenada de pasos.

La **cita en bloque** es `blockquote`. Un epígrafe puede ser una cita en bloque con una clase. No uses `blockquote` solo para sangrar algo que no es una cita.

La **figura** agrupa imagen y pie con `figure` y `figcaption`. Así el pie queda ligado a su imagen y no flota como una frase del relato.

El **enlace** es `a` con un atributo `href`. Para las notas, un enlace lleva a la nota y otro vuelve al punto de partida. Si falta el de vuelta, quien lee queda perdido al final del capítulo.

Las **tablas** usan `table`, `tr`, `th` y `td`, y solo sirven para datos tabulares. Una tabla ancha se lee mal en un teléfono; a veces conviene reescribirla como lista.

Por último, `div` y `span` son contenedores sin significado, el primero para bloques y el segundo para fragmentos en línea. Son útiles, pero son el último recurso: antes pregúntate si existe una etiqueta que diga lo que quieres decir.

### Clases: nombrar lo que la etiqueta no distingue

Celeste tiene párrafos corrientes, un primer párrafo sin sangría, un epígrafe y una firma. Todos son párrafos o citas. La **clase** les da un nombre para poder tratarlos distinto.

Nombra por función, no por aspecto. `class="epigrafe"` seguirá teniendo sentido si mañana el epígrafe deja de ir en cursiva. `class="cursiva-derecha"` mentirá en cuanto cambies el diseño. Evita también acentos y espacios en los nombres: un espacio separa dos clases distintas.

El identificador, el atributo `id`, es otra cosa. Debe ser único en el documento y sirve como destino de enlaces y del índice. La clase se repite; el identificador, no.

Cuidado con la proliferación. Los archivos exportados desde un procesador suelen traer decenas de clases casi iguales, una por cada retoque manual. Un capítulo sano suele necesitar un puñado.

### Reglas, selectores y declaraciones

Una regla CSS tiene un **selector**, que dice a qué elementos se aplica, y un bloque de **declaraciones**, cada una con una propiedad y un valor.

```css
p {
  margin: 0;
  text-indent: 1.3em;
}
h1 + p, .sin-sangria {
  text-indent: 0;
}
```

La primera regla dice que los párrafos no tienen margen y llevan sangría de primera línea. La segunda la quita al párrafo que sigue inmediatamente a un título y a cualquier elemento con la clase `sin-sangria`. El punto señala una clase; el signo más, «el hermano que viene justo después»; la coma, «y también».

La distinción entre margen y sangría ilustra una convención editorial: en prosa corrida se separan los párrafos con sangría o con espacio, rara vez con ambos. Si tu libro es un manual con bloques cortos, puede convenirte el espacio. Decide según la lectura.

### La cascada: por qué tu regla no hace nada

Cuando dos reglas se contradicen, el navegador o el lector resuelve con criterios ordenados, que en conjunto se llaman **cascada**. Simplificando: pesa el origen de la regla y su marca de importancia, después la **especificidad** del selector y, a igualdad, gana la que aparece más tarde. Un selector con clase es más específico que uno con solo el nombre del elemento, y uno con identificador lo es más aún. Algunas propiedades, además, se **heredan**: si fijas la lengua o la alineación en el cuerpo, los descendientes la reciben, salvo que otra regla diga otra cosa.

![Cuatro capas de estilo que se superponen en un lector: valores del sistema, hoja del libro, ajustes del lector y correcciones de la aplicación](../../../assets/diagramas/clases/25-22-1.svg)

La figura recuerda que tu hoja no es la única voz. El lector tiene valores propios, puede imponer reglas que tu archivo no controla y la persona que lee elige letra, tamaño y fondo. La conclusión es que diseñas una propuesta, no una página fija. La figura deja de valer como orden exacto: cada aplicación combina estas capas de modo distinto, y algunas ofrecen un modo «original del editor» y otro que sustituye casi todo.

Cuando una regla no hace efecto, sigue este orden: comprueba que la hoja está enlazada; revisa que no haya un error de sintaxis antes de tu regla, como una llave sin cerrar; busca otra regla más específica; y prueba en otro lector para saber si es tu archivo o la aplicación.

Resiste el recurso a `!important`. Obliga a otra declaración aún más fuerte para corregirlo y, si el lector respeta esa marca, puede pisar las preferencias de quien lee.

### Unidades: quién manda en el tamaño

![Comparación entre medidas relativas, que escalan con la letra elegida, y medidas fijas, que no se adaptan bien a la pantalla](../../../assets/diagramas/clases/25-22-3.svg)

La comparación muestra dos familias de medidas. Las relativas se calculan a partir del tamaño de letra o del contenedor, así que acompañan cuando alguien agranda el texto. Las fijas pretenden un tamaño absoluto que la pantalla interpretará como pueda. La conclusión es usar `em` para sangrías y márgenes, porcentajes para anchos y no fijar el tamaño del texto corrido. Deja de valer en la maqueta fija, donde cada elemento tiene una posición calculada y las medidas absolutas tienen sentido.

Un `em` equivale al tamaño de letra del elemento. Con letra grande, una sangría de 1.3em crece en proporción. Una sangría de 18 píxeles se quedará igual y parecerá cada vez más pequeña. Para las imágenes, un ancho máximo evita que se salgan de la pantalla:

```css
img { max-width: 100%; height: auto; }
```

El interlineado se expresa mejor sin unidad, como `line-height: 1.4`, porque así se multiplica por el tamaño de cada elemento. Muchos lectores permiten cambiarlo, y conviene no imponerlo en el cuerpo sin motivo.

### Color y fondo

La tentación de poner el texto en gris oscuro o el fondo en crema es fuerte. En un aparato con modo oscuro, un color de texto forzado puede quedar negro sobre negro. Si usas color, que sea como apoyo y no como única señal, y prueba sobre fondo claro y oscuro. En el texto corrido, lo más seguro es no declarar color alguno.

### Saltos de página y control de líneas

El EPUB reajustable no tiene páginas fijas, pero puedes sugerir dónde no cortar y dónde empezar de nuevo. Las propiedades `break-before`, `break-after` y `break-inside`, junto con sus formas antiguas `page-break-before` y similares, expresan esa intención. Sirven, por ejemplo, para pedir que un título no quede solo al final de la pantalla o que una figura no se separe de su pie.

```css
h1, h2 { page-break-after: avoid; break-after: avoid; }
figure { page-break-inside: avoid; break-inside: avoid; }
```

Se escriben ambas formas porque no todos los lectores entienden la misma. Aun así, es una petición: algunos la ignoran. La manera más fiable de empezar un capítulo en pantalla nueva es que cada capítulo sea un archivo distinto en el orden de lectura. Las propiedades `widows` y `orphans`, que limitan líneas sueltas, tienen un apoyo desigual y no debes contar con ellas.

### Imágenes, texto alternativo y pies

Toda imagen con contenido lleva un atributo `alt` que describe lo que aporta, no su nombre de archivo. El pie, en `figcaption`, puede contextualizar y el texto alternativo describir: no tienen por qué repetirse. Si una imagen es puramente decorativa, el atributo se deja vacío para que el lector de voz la omita. Nunca pongas como imagen un fragmento de texto, como un poema escaneado: no se agranda con la letra ni puede leerse en voz alta.

### Fuentes incrustadas

Puedes incluir una tipografía en el paquete y declararla con `@font-face`. Antes pregúntate dos cosas: si la licencia permite incrustarla en un libro digital y si aporta algo que la fuente elegida por la persona no daría, como caracteres especiales. Muchos aparatos permiten sustituirla. Si la incrustas, el texto debe seguir siendo correcto cuando no se use.

### Lo que los lectores suelen respetar

No existe una lista universal válida para todas las aplicaciones y versiones. Como regla de prudencia, la estructura, la sangría, la alineación básica, la cursiva, la negrita y los márgenes moderados suelen comportarse de forma razonable. Los posicionamientos absolutos, los diseños con columnas, los elementos flotantes complejos y ciertos selectores avanzados dan resultados más desiguales. No lo tomes como garantía: pruébalo.

La estrategia que de ahí resulta es la **degradación aceptable**: diseña para que, si el lector ignora una regla, el texto siga entendiéndose. Un epígrafe que pierde la alineación a la derecha sigue siendo un epígrafe si está marcado como cita y separado. Una columna simulada que se desarma puede volver ilegible una página.

### Poesía, diálogos y otros textos con forma

La prosa corrida es la parte fácil. Los problemas aparecen cuando la disposición del texto forma parte de lo que dice. En un poema, el final de cada verso lo decide quien lo escribió, no la pantalla. Si la línea no cabe en un teléfono, el lector la partirá, y conviene que se note que la continuación pertenece al mismo verso y no es un verso nuevo.

El recurso habitual es tratar cada estrofa como un bloque y cada verso como un elemento propio con **sangría francesa**: la primera línea sale hacia la izquierda respecto de las siguientes.

```css
.estrofa { margin: 0 0 1em; }
.verso { margin: 0 0 0 2em; text-indent: -2em; }
```

Con estas dos reglas, un verso largo se parte y su continuación queda desplazada. La causa es simple: el margen mueve todo el bloque hacia la derecha y la sangría negativa devuelve solo la primera línea a su sitio. El límite es que un lector que ignore sangrías negativas mostrará los versos desplazados, lo cual sigue siendo legible.

El contraejemplo es componer el poema con espacios seguidos para alinear cada línea. Varios espacios se reducen a uno al interpretar el documento, así que la forma desaparece. Los espacios de no separación evitan la reducción, pero calculan la alineación para un tamaño de letra concreto y se desbaratan al cambiarlo.

En el diálogo en español, la raya se escribe como carácter, no se dibuja con estilos ni se convierte en lista. Cada intervención es un párrafo corriente. Si quieres evitar que la raya quede separada de la primera palabra, basta escribirlas sin espacio, como pide la convención ortográfica habitual.

El separador de escena merece una decisión explícita. Una línea en blanco es invisible cuando coincide con el final de la pantalla. Un elemento propio, como la etiqueta `hr` o un párrafo centrado con tres asteriscos, sobrevive al reajuste y puede anunciarse a quien escucha el libro.

### Tablas y datos en pantallas estrechas

Una tabla de dos columnas cortas funciona casi en cualquier sitio. Una de seis columnas con frases dentro no funciona en un teléfono: se comprime, se sale de la pantalla o se vuelve diminuta. No hay regla de estilo que arregle un contenido que necesita anchura.

Las salidas son editoriales antes que técnicas. Puedes dividir la tabla en dos, convertir cada fila en un bloque con su título o resumir en el texto lo que la tabla demuestra y dejarla completa en un apéndice. Si la conservas como tabla, marca las celdas de encabezado con `th` para que la relación entre dato y columna no dependa solo de la posición, y añade un título con el elemento `caption`. Una tabla convertida en imagen no es una solución: no se puede leer en voz alta ni agrandar con la letra.

### Notas: estructura y comportamiento

El esquema básico de una nota son dos enlaces que se apuntan mutuamente. EPUB permite además declarar su función con el atributo `epub:type`, de modo que algunas aplicaciones la muestran en una ventana emergente.

```html
<p>Se vende por cajón.<a id="ref1" href="#nota1" epub:type="noteref">1</a></p>
<aside id="nota1" epub:type="footnote">
  <p><a href="#ref1">1.</a> Medida usada en este mercado ficticio.</p>
</aside>
```

El comportamiento emergente no está garantizado, y algunas aplicaciones ocultan el contenido marcado como nota hasta que se pulsa la llamada. Por eso hay que probar los dos recorridos: pulsar la llamada y regresar. Si una nota es larga o imprescindible para entender la frase, quizá su sitio sea el texto principal.

### Ordenar la hoja para poder mantenerla

Una hoja de estilo crece. Si cada arreglo se añade al final, en seis meses habrá tres reglas para el mismo elemento y ninguna persona sabrá cuál manda. El remedio es un orden fijo: primero los elementos generales, como cuerpo y párrafo; después los encabezados; luego los bloques especiales, como epígrafe, verso o carta; al final imágenes, tablas y notas. Un comentario breve encabeza cada grupo.

```css
/* Bloques especiales */
.carta { margin: 1em 1.5em; }  /* carta citada dentro del relato */
```

Los comentarios explican el motivo, sobre todo cuando una regla existe para sortear el comportamiento de un lector concreto. Anota cuál y en qué versión lo observaste. Sin esa nota, nadie se atreverá a borrarla cuando deje de hacer falta.

Cuando recibas un libro con una hoja enorme generada por un exportador, no intentes entenderla entera. Elige un elemento que se vea mal, localiza su clase en el documento, busca esa clase en la hoja y lee solo las reglas que la afectan. Las herramientas de edición suelen permitir saltar desde un fragmento a sus estilos. Si hay decenas de clases equivalentes, unificarlas es un trabajo de limpieza que conviene hacer en una copia y por tandas, comparando el resultado después de cada una.

### Cómo se prueba

Probar es abrir el paquete en al menos dos lectores distintos y recorrer las mismas paradas: título, epígrafe, primer párrafo, lista, figura, nota de ida y vuelta, final. En cada uno, cambia el tamaño de letra al máximo y al mínimo, pasa a fondo oscuro y gira la pantalla si el aparato lo permite. Anota lo observado con el nombre y la versión de la aplicación. Para saber además si el archivo cumple el formato, existe el validador EPUBCheck; es una comprobación distinta, que no dice nada sobre si el libro se ve bien.

![Cinco pasos ordenados para construir el archivo: inventariar elementos, marcar estructura, nombrar clases, escribir reglas y probar en lectores](../../../assets/diagramas/clases/25-22-2.svg)

El flujo resume el orden de trabajo. Primero se inventaría, después se marca, luego se nombran clases, se escriben reglas y se prueba. La conclusión es que la hoja de estilo llega tarde a propósito: si empiezas por el aspecto, acabas retorciendo la estructura. El flujo deja de ser lineal en la práctica, porque una prueba suele devolverte a marcar mejor un elemento.

### Comillas, rayas y caracteres en el código

El documento se guarda en UTF-8, así que puedes escribir directamente tildes, eñes, rayas y comillas angulares, sin sustituirlas por códigos. Solo unos pocos signos tienen un papel en la sintaxis y necesitan su entidad cuando aparecen como texto: el ampersand y el signo de menor que, sobre todo. El espacio de no separación, útil entre una cifra y su unidad, puede escribirse con su referencia numérica, `&#160;`, que funciona en XHTML sin declaraciones adicionales. Muchos nombres de entidad habituales en páginas web no están definidos en XML, y un capítulo que los use puede no abrirse.

## Ejemplo guiado

El texto y los datos de este caso son ficticios.

Celeste parte de este fragmento tal como salió de una conversión automática:

```html
<p class="c7">LA PRIMERA FRUTA</p>
<p class="c3">Quien madruga elige. &#8212; dicho del mercado</p>
<p class="c2">El puesto de Amalia abre antes que el sol.</p>
<p class="c2">&#160;&#160;- ciruela: 3</p>
<p class="c2">&#160;&#160;- higo: 5</p>
```

Todo es párrafo. El título está en mayúsculas escritas a mano, el epígrafe se mezcla con el relato y la lista está fingida con espacios y guiones. Un lector de voz leería «guion ciruela» y el índice no hallaría el capítulo.

Primero hace el inventario: título de capítulo, epígrafe con fuente, párrafos de relato, lista de precios, figura con pie y receta. Después marca cada cosa:

```html
<section epub:type="chapter">
  <h1 id="cap01">La primera fruta</h1>
  <blockquote class="epigrafe">
    <p>Quien madruga elige.</p>
    <p class="fuente">Dicho del mercado</p>
  </blockquote>
  <p>El puesto de Amalia abre antes que el sol.</p>
  <ul class="precios">
    <li>Ciruela: 3</li>
    <li>Higo: 5</li>
  </ul>
  <figure>
    <img src="../images/amalia.jpg" alt="Una mujer ordena higos en cajas"/>
    <figcaption>Amalia separa los higos maduros.</figcaption>
  </figure>
</section>
```

El título se escribe en minúsculas normales. Si quiere verlo en mayúsculas, lo pide en la hoja, y así el índice conserva la grafía correcta.

Ahora la hoja, empezando con poco:

```css
h1 { text-align: center; text-transform: uppercase; font-size: 1.4em; margin: 2em 0 1.5em; }
p { margin: 0; text-indent: 1.3em; }
h1 + p, blockquote + p, ul + p { text-indent: 0; }
.epigrafe { margin: 0 0 1.5em 30%; font-style: italic; }
.epigrafe p { text-indent: 0; }
.fuente { text-align: right; font-style: normal; }
.precios { margin: 1em 0 1em 1.5em; }
figure { margin: 1em 0; text-align: center; break-inside: avoid; }
img { max-width: 100%; height: auto; }
figcaption { font-size: 0.9em; }
```

Celeste abre el paquete en dos aplicaciones, que anota como lector A y lector B. En A todo se ve como esperaba. En B el epígrafe aparece pegado al margen izquierdo: ese lector no respetó el margen en porcentaje de la cita. Ella no lucha con la aplicación. Comprueba que el epígrafe sigue distinguiéndose por la cursiva y el espacio inferior, y decide dejarlo así. Lo anota como variación aceptable.

Encuentra además un defecto propio: en ambos lectores la línea de la fuente del epígrafe sale en cursiva. La causa es que la cursiva se declaró en el contenedor y se hereda, y la regla de `.fuente` sí dice `normal`, pero había escrito `class="Fuente"` con mayúscula en el documento. El selector no coincidía. Corrige la mayúscula y se resuelve. La lección vale más que el arreglo: antes de añadir una regla más fuerte, comprobó que la que tenía se aplicaba.

El antes era un bloque de párrafos indistintos con clases numeradas. El después tiene un encabezado real, una cita, una lista y una figura, con diez reglas legibles. Otra persona puede mantenerlo.

### Qué revisar cuando entregas la hoja a otra persona

Celeste envía su capítulo a la diseñadora que terminará el libro, también ficticia, y añade una página de notas. En ella no explica lo evidente. Dice qué clases existen y para qué sirve cada una, qué diferencia observada entre lectores decidió aceptar y por qué, y qué no probó: una tableta grande y un lector de voz. Esta última línea es la más útil. Quien recibe el archivo sabe dónde mirar primero y no supone comprobado lo que nadie comprobó.

Adopta esa costumbre. Una hoja de estilo sin notas obliga a la siguiente persona a adivinar qué es intencionado. Con media página, puede cambiar el diseño sin deshacer las soluciones que costaron una tarde de pruebas.

## Práctica

### Materiales

Un editor de texto plano, el capítulo de prueba del bloque, una imagen propia o libre de uso, Sigil u otra herramienta para empaquetar y dos lectores de EPUB distintos.

### Pasos y tiempos

**1. Inventario (15 minutos).** Lista todos los tipos de elemento del capítulo en `inventario.md`. Junto a cada uno escribe la etiqueta elegida y por qué.

**2. Estructura (30 minutos).** Escribe `cronica.xhtml` sin ninguna regla de estilo. Ábrelo y comprueba que se entiende. Si algo se confunde sin estilo, revisa el marcado.

**3. Índice (10 minutos).** Añade identificadores a los encabezados y genera o escribe la tabla de contenido.

**4. Hoja de estilo (30 minutos).** Crea `estilo.css` empezando con cinco reglas. Añade una cada vez y anota qué problema resuelve.

**5. Empaquetado (10 minutos).** Inserta ambos archivos en un EPUB de prueba. Verifica las rutas de la hoja y de la imagen.

**6. Pruebas (25 minutos).** En dos lectores, con letra mínima y máxima y fondo claro y oscuro, completa una tabla con elemento, lector, resultado y decisión.

**7. Depuración (15 minutos).** Introduce a propósito un error, como una etiqueta sin cerrar, observa qué hace cada herramienta y corrígelo.

### Entregables

`inventario.md`, `cronica.xhtml`, `estilo.css`, el EPUB de prueba y `pruebas-lectores.md`.

## Ejercicios

**Ejercicio 1. Elegir etiqueta.** Decide cómo marcar: un título de apartado, una palabra en otra lengua, una advertencia importante, los pasos de una receta y un verso dentro de una cita. Criterio: cada decisión justificada por lo que el fragmento es. Pista: los versos pueden ir como líneas dentro de un párrafo por estrofa, con saltos de línea o con un elemento por verso y clase.

**Ejercicio 2. Arreglar lo mal formado.** Corrige este fragmento: `<p class=nota>Pan & vino <em><strong>hoy</em></strong>`. Criterio: el resultado es XHTML bien formado. Solución comentada: faltan las comillas del atributo, el signo ampersand debe escribirse como entidad, las etiquetas están cruzadas y el párrafo no se cierra.

**Ejercicio 3. Quién gana.** Tienes `p { text-indent: 1em; }`, después `.primero { text-indent: 0; }` y al final `p { text-indent: 2em; }`. ¿Qué sangría tiene un párrafo con clase `primero`? Criterio: respuesta y razón. Pista: compara especificidad antes que posición.

**Ejercicio 4. Unidades.** Reescribe una hoja que fija márgenes, sangría y tamaño en píxeles. Criterio: con la letra al máximo se conservan las proporciones. Pista: el tamaño del cuerpo se puede eliminar sin reemplazo.

**Ejercicio 5. Degradación.** Toma tu hoja y desactívala por completo. Criterio: el capítulo sigue siendo comprensible y explicas qué señal se perdió y cómo la reforzarías en la estructura.

**Ejercicio 6. Nota de ida y vuelta.** Implementa una nota con enlace al final del capítulo y regreso al punto exacto. Criterio: ambos enlaces funcionan en dos lectores. Pista: cada extremo necesita su identificador único.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| El capítulo aparece sin ningún estilo | Ruta de la hoja equivocada o archivo no declarado | Revisar la ruta relativa y el manifiesto |
| Capítulo cortado o ilegible a partir de un punto | Etiqueta sin cerrar o carácter `&` suelto | Validar el XHTML y corregir en el punto señalado |
| Una regla no tiene efecto | Selector mal escrito o superado por otro | Comprobar nombres y especificidad antes de forzar |
| Texto invisible en modo oscuro | Color de texto declarado sin fondo | Quitar el color o probar ambos fondos |
| El índice no recoge capítulos | Títulos hechos con párrafos | Usar encabezados con identificadores |
| La sangría no crece con la letra | Medidas en píxeles | Usar unidades relativas |

El error de fondo es diseñar para una sola pantalla. Quien ajusta hasta que todo encaja en su aparato suele producir un libro frágil. El segundo en gravedad es copiar hojas de estilo largas de internet sin entenderlas: traen reglas contradictorias que luego no sabrás desactivar.

## Autoevaluación

**1. ¿Qué diferencia hay entre `h2` y un párrafo con letra grande?**

<details><summary>Respuesta</summary>

El primero declara un nivel de jerarquía que usan el índice y las ayudas técnicas. El segundo solo cambia el aspecto y, sin la hoja de estilo, no se distingue de otro párrafo.

</details>

**2. ¿Cuándo usar una clase?**

<details><summary>Respuesta</summary>

Cuando varios elementos del mismo tipo deben tratarse distinto y no existe una etiqueta que exprese la diferencia. El nombre debe describir la función.

</details>

**3. ¿Qué es la especificidad?**

<details><summary>Respuesta</summary>

Es la medida de lo preciso que es un selector y sirve para decidir entre reglas contradictorias. Un selector de clase supera a uno de elemento; a igual especificidad, gana la regla posterior.

</details>

**4. ¿Por qué un capítulo puede verse bien en un navegador y fallar en un lector?**

<details><summary>Respuesta</summary>

Porque el navegador tolera errores de marcado y el lector puede exigir XML bien formado. Además, cada aplicación admite propiedades distintas.

</details>

**5. ¿Qué pones en el texto alternativo de una foto que informa?**

<details><summary>Respuesta</summary>

Una descripción breve de lo que la imagen aporta en ese contexto. No el nombre del archivo ni una repetición mecánica del pie.

</details>

**6. ¿Qué garantiza `break-inside: avoid`?**

<details><summary>Respuesta</summary>

Nada de forma absoluta: expresa una preferencia que el lector puede atender o no. Si el elemento es más alto que la pantalla, además, el corte es inevitable.

</details>

**7. ¿Por qué no fijar el tamaño del texto corrido?**

<details><summary>Respuesta</summary>

Porque quita a la persona que lee la posibilidad de ajustarlo con comodidad, lo que afecta a la lectura y a la accesibilidad.

</details>

**8. ¿Qué diferencia hay entre validar y probar?**

<details><summary>Respuesta</summary>

Validar comprueba reglas del formato. Probar comprueba que en un lector real el contenido se entiende y se ve razonablemente. Un archivo puede superar una y fallar la otra.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| XHTML | XHTML | Variante de HTML que sigue las reglas estrictas de XML |
| Elemento | element | Unidad de marcado con su etiqueta, atributos y contenido |
| Semántica | semantics | Significado que la etiqueta atribuye a un fragmento |
| Selector | selector | Parte de una regla CSS que indica a qué se aplica |
| Cascada | cascade | Criterios que resuelven conflictos entre reglas |
| Especificidad | specificity | Grado de precisión de un selector |
| Herencia | inheritance | Paso de ciertas propiedades de un elemento a sus descendientes |
| Unidad relativa | relative unit | Medida que depende de otra, como el tamaño de letra |
| Texto alternativo | alt text | Descripción que sustituye a una imagen para quien no la ve |

## Evidencia y criterio de aceptación

El artefacto es el par `cronica.xhtml` y `estilo.css` dentro de un EPUB de prueba, con `pruebas-lectores.md`. Lista de verificación:

- El XHTML está bien formado y declara la lengua.
- La jerarquía de encabezados es correcta y el índice navega.
- No hay listas, sangrías ni separaciones fingidas con espacios.
- Las imágenes tienen texto alternativo adecuado.
- La hoja usa unidades relativas y no fuerza color del texto.
- Se probó en dos lectores, con dos tamaños y dos fondos.
- Cada diferencia observada tiene una decisión.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | El archivo tiene errores de marcado o todo son párrafos con clases de aspecto |
| Suficiente | Estructura correcta, estilos básicos y pruebas anotadas |
| Sólido | Degrada bien sin estilos, explica las diferencias y la hoja es breve y mantenible |

## Límites

No se tratan la maqueta fija, los elementos interactivos, el sonido, los guiones ni las notas emergentes, ni los requisitos completos de accesibilidad. La parte sobre publicación digital profundiza en compatibilidad, accesibilidad y validación.

El apoyo de cada propiedad cambia entre aplicaciones y versiones; lo dicho aquí es orientación y se comprueba probando. Las exigencias de formato de cada tienda también cambian, no se consultaron para esta versión y debes revisarlas en su documentación, anotando la fecha de consulta. Si incrustas fuentes o imágenes ajenas, necesitas permiso o licencia compatible. Si pides a una IA reglas de estilo, pruébalas una a una y declara el uso: pueden sugerir propiedades que los lectores no admiten.

### Preguntas frecuentes

**¿Tengo que escribir todo el libro a mano?** No. Puedes generarlo desde Markdown o desde un documento con estilos y usar lo aprendido para revisar el resultado y aportar tu propia hoja.

**¿Una sola hoja para todo el libro?** Suele ser lo más fácil de mantener. Si una sección es muy distinta, puedes añadir una segunda hoja pequeña.

## Fuentes

- W3C, especificación EPUB 3: respalda el uso de XHTML y CSS dentro del paquete (oficial; verificada: https://www.w3.org/TR/epub-33/; consultada el 2026-12-25).
- WHATWG, HTML Living Standard: respalda el significado de los elementos citados (oficial; verificada: https://html.spec.whatwg.org/multipage/; consultada el 2026-12-25).
- W3C, especificaciones de CSS: respaldan selectores, cascada, unidades y fragmentación (oficial; verificada: https://www.w3.org/Style/CSS/; consultada el 2026-12-25).
- W3C, Extensible Markup Language (XML) 1.0: respalda las reglas de buena formación (oficial; verificada: https://www.w3.org/TR/xml/; consultada el 2026-12-25).
- W3C, Web Content Accessibility Guidelines: respaldan el texto alternativo, la jerarquía y el uso del color (oficial; verificada: https://www.w3.org/TR/WCAG22/; consultada el 2026-12-25).

## Conexiones y siguiente paso

Se apoya en Markdown, que genera buena parte de estas etiquetas; en Sigil, donde puedes editarlas; y en Calibre, cuya conversión ya sabes inspeccionar. Se amplía en CSS para ebooks y compatibilidad en lectores, de la parte de publicación digital.

Ahora que puedes leer y escribir la estructura, notarás que muchas tareas se repiten: quitar dobles espacios, renombrar archivos, envolver epígrafes. La siguiente clase, Automatización editorial: macros, scripts y plantillas, te enseña a delegar esos pasos sin perder el control de lo que cambia.

---

<div align="center">

**[← Clase 25.21](../../25/21/README.md) · [📘 Bloque 25](../../../partes/25-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 25.23 →](../../25/23/README.md)**

[⏮ Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [Bloque 26 ⏭](../../../partes/26-tipografia-diseno-y-produccion-fisica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
