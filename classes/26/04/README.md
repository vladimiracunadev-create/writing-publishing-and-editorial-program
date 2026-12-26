<div align="center">

# 📗 Clase 26.04 — CSS para ebooks y compatibilidad en lectores

**Bloque 26 · Digital publishing, EPUB y accesibilidad · clase 4 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 26.03](../../26/03/README.md) · [📘 Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.05 →](../../26/05/README.md)**

[⏮ Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [Bloque 27 ⏭](../../../partes/27-metadatos-identificadores-y-descubribilidad.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md) · [Especialista en accesibilidad editorial](../../../roles/especialista-accesibilidad.md) · [Especialista en metadatos e ONIX](../../../roles/especialista-metadatos-onix.md) · [Archivista y especialista en preservación digital](../../../roles/archivista-preservacion-digital.md)

## Antes de empezar

Traes de HTML/CSS para EPUB la sintaxis básica: un selector elige elementos y unas propiedades dicen cómo se ven. De EPUB: estructura y paquete sabes que la hoja de estilo es un archivo aparte, declarado en el manifiesto y enlazado desde cada capítulo. Y de EPUB reflowable y fixed layout sabes que, en un libro que fluye, el programa de lectura recompone el texto. Esta clase trata de cómo escribir un estilo que sobreviva a esa recomposición.

El caso es inventado. Javier Torres, maquetador de una editorial ficticia, ha copiado al EPUB la hoja de estilo de la versión impresa de un libro de cuentos, *Las luces del puerto*, de la autora Elena Soto. En su computadora se ve igual que el papel. La correctora Lucía Ferrer lo abre en su lector de tinta electrónica, sube la letra y descubre que los párrafos siguen diminutos, los títulos se montan sobre el texto y la sangría ocupa media pantalla.

Vas a producir un archivo `ebook.css` probado en tres lectores y una tabla `diferencias.md` con lo que cambió entre ellos. Trabaja sobre una copia de tu libro de prueba, que debe incluir al menos un título de dos niveles, una cita, unos versos, una tabla pequeña, una nota y una imagen.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar cómo se combinan los estilos del programa, del libro y de la persona que lee.
2. Sustituir medidas fijas por unidades relativas en letra, márgenes y sangrías.
3. Escribir un CSS mínimo para párrafos, títulos, citas, versos, imágenes y tablas.
4. Pedir saltos y evitar cortes feos sin depender de que se cumplan.
5. Comprobar la hoja de estilo en varios lectores y registrar las diferencias.
6. Retirar reglas que estorban la adaptación o el contraste.

## Por qué importa

La hoja de estilo es el punto donde muchas editoriales pierden la batalla con el soporte. Una regla escrita con buenas intenciones, por ejemplo fijar el tamaño de letra para que «se vea bonito», puede impedir que una persona con baja visión la agrande. Otra, un color gris suave para las notas, puede desaparecer en modo oscuro. Otra, un margen grande para imitar el papel, puede dejar tres palabras por renglón en un teléfono.

Además, el CSS de un libro no se comporta como el de una web moderna. Cada programa implementa una parte, algunos imponen sus reglas y otros ignoran propiedades enteras. Quien escribe CSS complejo para un ebook suele estar escribiendo para un solo programa, sin saberlo.

La respuesta no es rendirse ni dejar el libro sin estilo. Es escribir pocas reglas, con unidades que crezcan, que expresen la jerarquía del libro y que no se rompan si alguna no se aplica.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Cascada | Varias fuentes de reglas compiten y ganan según su origen | Explica por qué tu regla a veces no se ve |
| Unidades relativas | Las medidas se calculan sobre la letra vigente | Permiten ampliar sin descuadrar |
| Cortes de pantalla | Se piden propiedades de salto y de líneas sueltas | Evitan títulos abandonados y páginas vacías |
| Preferencias | La persona cambia letra, fondo y márgenes | Deciden quién puede leer |
| Pruebas | Cada lector interpreta de forma distinta | Sin ver no se sabe |

## La idea, paso a paso

### De dónde salen las reglas que ves

Cuando un programa muestra un párrafo, las propiedades que aplica vienen de varias fuentes. El programa tiene sus **estilos por defecto**: un título se ve más grande, un párrafo tiene cierta separación. Tu libro aporta **su hoja de estilo**. Y la persona que lee puede elegir **ajustes**: tamaño, tipografía, márgenes, interlineado, fondo y a veces la alineación.

La combinación se llama **cascada**. En principio, una regla tuya pisa la por defecto y los ajustes de la persona pisan las tuyas en lo que el programa permite. Dentro de tu hoja, una regla más específica pesa más que una general, y entre dos iguales gana la última.

La consecuencia práctica es doble. Primero, no puedes dar por hecho que algo se aplicará. Segundo, no conviene forzar las cosas con `!important`, una marca que sube la prioridad de una declaración. Forzar el tamaño de letra o el color quita a la persona el control que necesita.

![Capas que muestran cómo los estilos por defecto del programa, los del libro y los ajustes del lector se superponen en una pantalla](../../../assets/diagramas/clases/26-04-1.svg)

La figura muestra las tres capas superpuestas. La conclusión es que tu hoja propone y la persona que lee dispone, así que debes escribir reglas que sigan teniendo sentido cuando las de arriba cambien. Deja de valer como descripción exacta de cada programa: algunos ponen sus reglas por encima de las tuyas en aspectos que no esperas, y solo la prueba lo revela.

### Unidades relativas: la regla más rentable

Una unidad **absoluta**, como el píxel o el punto en este contexto, fija una medida. Una unidad **relativa** se calcula respecto de otra cosa. La más útil en un libro es el `em`, que equivale al tamaño de letra del elemento, y el `rem`, que toma como referencia el tamaño de la raíz del documento. El porcentaje es otra forma de decir lo mismo en propiedades de tamaño.

Compara. Javier escribió esto:

```css
body { font-size: 11pt; }
h1 { font-size: 24px; margin-top: 80px; }
p { line-height: 15pt; text-indent: 24px; }
```

Con la letra por defecto quizá se ve bien. Al subirla, algunos programas no pueden cambiar los tamaños fijados, y el interlineado de quince puntos se queda pequeño para letras grandes, que se enciman. La versión corregida:

```css
h1 { font-size: 1.6em; margin: 2em 0 1em 0; }
p { margin: 0; text-indent: 1.5em; line-height: 1.4; }
```

El `body` no fija tamaño: se respeta el de la persona. Los títulos son proporcionales. La sangría crece con la letra. Y el interlineado sin unidad, `1.4`, se multiplica por el tamaño de cada elemento, por lo que no se queda corto.

Hay un matiz con `em` anidados: se multiplican entre sí. Si una lista tiene `font-size: 0.9em` y dentro hay otra igual, la interior es más pequeña todavía. Por eso conviene asignar tamaños a pocos elementos o usar `rem` donde quieras evitar la acumulación, sabiendo que no todos los programas lo tratan igual.

Las unidades relativas respetan también el criterio de accesibilidad sobre ampliación. Las pautas WCAG piden que el texto pueda agrandarse hasta el doble sin perder contenido ni función. Un libro que se descuadra al ampliar no lo cumple, aunque la regla se haya escrito con la mejor intención.

![Comparación entre fijar tamaños en píxeles y expresarlos en unidades relativas cuando la persona agranda la letra](../../../assets/diagramas/clases/26-04-2.svg)

La comparación muestra qué le pasa a cada estrategia cuando la persona cambia el tamaño. La conclusión es que las medidas relativas conservan la jerarquía porque la describen como proporción. Deja de valer para algunos elementos, como un filete fino de un píxel o el borde de una tabla, donde una medida fija no molesta porque no afecta a la lectura del texto.

### Párrafos: sangría o espacio, no los dos

En español, como en muchas tradiciones tipográficas, los párrafos de narrativa se distinguen por sangría de primera línea, sin espacio entre ellos. En textos informativos es habitual el espacio entre párrafos sin sangría. Usar las dos señales a la vez desperdicia pantalla y da aspecto de documento mal compuesto.

El primer párrafo tras un título no necesita sangría. Puedes indicarlo así:

```css
p { margin: 0; text-indent: 1.5em; }
h1 + p, h2 + p, .primero { text-indent: 0; }
```

El selector `h1 + p` elige el párrafo inmediatamente posterior a un título. No todos los programas lo interpretan igual, así que añadir una clase de respaldo como `primero` es prudente si tu herramienta lo permite.

La **justificación** merece una decisión. Justificar da un borde derecho recto, pero con líneas cortas y letra grande abre huecos entre palabras. Los ríos de espacio dificultan la lectura, en particular a personas con dislexia. La opción más segura es alinear a la izquierda o dejar que la persona elija, sin forzar la justificación. La partición de palabras con `hyphens: auto` ayuda, siempre que el idioma del documento esté declarado y el programa la admita.

### Títulos y jerarquía

El título debe verse como título por contraste de tamaño, espacio y peso, y además estar marcado como encabezado en el XHTML. Las dos cosas, porque el estilo lo ven y la marca lo entiende el programa.

Evita mayúsculas escritas directamente en el texto para lograr efecto. Si quieres versalitas o mayúsculas, hazlo con CSS sobre un texto escrito con normalidad: así la voz sintética no deletrea y la búsqueda funciona. `text-transform: uppercase` y `font-variant: small-caps` son opciones, sabiendo que no todos los programas las respetan.

Evita también los títulos hechos con varias líneas en blanco delante. En digital el aire se pide con márgenes. Un margen superior amplio puede quedar en la parte alta de una pantalla y verse como un hueco, por eso conviene que sea moderado.

### Citas, versos y epígrafes

Una cita larga se marca como `blockquote` y se distingue con margen lateral moderado. Un margen de varios `em` a ambos lados puede dejar muy poco ancho en un teléfono con letra grande. Prueba el caso extremo.

El verso es el caso que más pone a prueba el estilo. Cada verso es una línea lógica. Cuando no cabe, el programa la parte, y conviene que la continuación se reconozca. La técnica habitual es la sangría francesa:

```css
.verso {
  margin: 0 0 0 2em;
  text-indent: -2em;
}
.estrofa { margin: 0 0 1em 0; }
```

El margen izquierdo empuja todo el bloque y la sangría negativa devuelve la primera línea a su sitio: las continuaciones quedan metidas. Cada verso es un elemento, por ejemplo un párrafo o un fragmento con clase. No uses saltos de línea sueltos si quieres controlar la sangría de cada verso.

### Imágenes y tablas

La regla mínima para imágenes es impedir que desborden:

```css
img { max-width: 100%; height: auto; }
figure { margin: 1em 0; }
figcaption { font-size: 0.9em; }
```

No fijes anchos en píxeles. Las tablas son más delicadas: una tabla de muchas columnas no cabe en una pantalla estrecha y el programa la corta o la encoge. Mejor diseñar tablas estrechas, dividir las anchas o convertirlas en listas. Si añades bordes, que sean finos; si fijas colores de fondo para filas alternas, comprueba que el texto se lea en modo oscuro.

### Saltos de pantalla y líneas sueltas

No hay páginas fijas, pero sí puedes pedir dónde no cortar. Las propiedades de salto se usan para que un capítulo empiece en pantalla nueva o para que un título no quede solo al final:

```css
h1 { page-break-before: always; break-before: page; }
h2, h3 { page-break-after: avoid; break-after: avoid; }
p { orphans: 2; widows: 2; }
```

Las propiedades `orphans` y `widows` piden un mínimo de líneas de un párrafo al final o al comienzo de una pantalla. Se escriben las dos formas de salto, la antigua y la moderna, porque los programas difieren. Ninguna de estas peticiones está garantizada. Si un capítulo nuevo es esencial, dividirlo en un documento propio es la forma más robusta, ya que cada documento suele comenzar en pantalla nueva.

Los separadores de escena plantean una trampa. Tres líneas en blanco pueden desaparecer o quedar en el borde de la pantalla sin verse. Un separador con contenido visible, como un asterisco o un signo, y marcado como tal, sobrevive en cualquier parte. Puedes usar `hr` y estilarlo.

### Color, fondo y modo oscuro

Muchos programas ofrecen fondo negro o sepia. Si tu CSS pone texto en un gris oscuro concreto, en fondo negro puede no leerse. La prudencia consiste en no fijar el color del texto principal ni el del fondo, y en usar color solo como refuerzo, nunca como única señal. Las pautas WCAG piden un contraste mínimo de cuatro y medio a uno para texto normal y de tres a uno para texto grande, y ayuda conocerlo aunque el programa modifique tus colores.

Si usas color para distinguir dos voces, añade otra señal. Quien no distingue colores, o lee en una pantalla en blanco y negro, necesita otra pista.

### Tipografías: proponer sin imponer

Puedes incrustar una fuente con la regla `@font-face`, siempre que la licencia lo permita, y declararla en el manifiesto. Aun así, la persona puede elegir otra. Deja una familia genérica como respaldo:

```css
.titulo { font-family: "Mi Fuente", serif; }
```

No conviertas en imposible la lectura para quien prefiera una fuente de mayor legibilidad. Las licencias y los formatos se tratan en la clase Imágenes, fuentes y multimedia en EPUB.

### Una hoja mínima robusta

Reuniendo lo anterior, un punto de partida razonable:

```css
h1, h2, h3 { line-height: 1.2; page-break-after: avoid; break-after: avoid; }
h1 { font-size: 1.6em; margin: 2em 0 1em 0; page-break-before: always; }
h2 { font-size: 1.25em; margin: 1.5em 0 0.5em 0; }
p { margin: 0; text-indent: 1.5em; line-height: 1.4; orphans: 2; widows: 2; }
h1 + p, h2 + p, p.primero { text-indent: 0; }
blockquote { margin: 1em 1.5em; }
img { max-width: 100%; height: auto; }
hr { border: 0; text-align: center; margin: 1em 0; }
```

Es un comienzo, no una ley. Cada libro pide decisiones propias. Lo que importa es que cada línea tenga una razón y que puedas borrarla si falla sin que se hunda el resto.

### Por qué tu regla a veces pierde

Cuando una regla no se ve, la causa suele estar en la competencia entre reglas. Los selectores tienen distinta fuerza. Un selector de etiqueta como `p` es débil. Un selector de clase como `.cita` pesa más. Uno de identificador, `#portada`, pesa todavía más. Entre reglas de la misma fuerza gana la escrita después.

Mira este caso ficticio. Javier declaró `p { text-indent: 1.5em; }` y más abajo, para la cita, `.cita { text-indent: 0; }`. La cita está marcada así: un `blockquote` con clase `cita` que contiene un párrafo. La sangría sigue apareciendo dentro de la cita. La regla de la clase se aplica al `blockquote`, pero el párrafo tiene su propia regla, directa, que pisa lo heredado. La solución es apuntar al párrafo: `.cita p { text-indent: 0; }`.

Este es el mecanismo de la **herencia**: algunas propiedades, como la sangría o el color, pasan del elemento a sus hijos si nada las define directamente; otras, como el margen, no se heredan. Cuando algo no se comporte, pregunta quién tiene la regla más directa sobre ese elemento.

Las herramientas de inspección del navegador ayudan: abre el XHTML suelto y examina qué reglas se aplican. Recuerda que un lector de ebooks no es ese navegador, así que sirven para entender tu hoja y no para predecir todos los programas.

### Listas, notas, enlaces y texto largo sin espacios

Las **listas** se marcan con sus etiquetas, no con guiones escritos. Una lista de ingredientes hecha con guiones y saltos de línea se ve parecida y suena como un párrafo largo. Ajusta los márgenes con moderación; las sangrías anidadas se comen el ancho.

Las **llamadas de nota** suelen ir en superíndice. Un superíndice puede alterar el interlineado y dejar una línea más separada que las demás. Puedes reducir su tamaño y fijar el interlineado de ese elemento en cero para que no empuje:

```css
sup { font-size: 0.75em; line-height: 0; }
```

Los números muy pequeños son difíciles de tocar con el dedo. Deja el enlace con un espacio alrededor suficiente para acertarle y comprueba en un teléfono.

Las **direcciones web** largas y las cadenas sin espacios pueden desbordar la pantalla. Permite que se partan con `overflow-wrap: anywhere` en el contexto que las contenga, o sustituye la dirección visible por un texto descriptivo que enlace. Esta segunda opción además se escucha mejor: una voz que lee letra por letra una dirección de cien caracteres cansa a cualquiera.

El **código** de un manual técnico presenta el mismo problema. Un bloque preformateado que no se parte obliga a desplazar. Puedes permitir el ajuste con `white-space: pre-wrap`, aceptando que la continuación se distinga, y revisar que las sangrías que significan algo se conserven.

### El idioma, la partición y las comillas

La partición de palabras, `hyphens: auto`, necesita saber en qué idioma está el texto. Si el documento declara español, el programa que la admite usa sus reglas; si no declara nada, puede no partir o partir mal. Cuando un capítulo incluye una cita en otro idioma, márcala con su propio atributo de idioma: ayuda a la partición y a la pronunciación.

Las comillas, las rayas de diálogo y los espacios finos pertenecen al texto, no al estilo. No intentes crearlos con reglas. Revisa que la raya de diálogo quede pegada a la palabra que abre la intervención, porque un espacio de más puede dejar la raya sola al final de un renglón. Un espacio de no separación resuelve los casos en que dos elementos no deben separarse, como una cifra y su unidad.

### Lo que conviene no usar

Evita posicionamiento absoluto y flotantes complejos en un libro que fluye; se comportan de manera impredecible. Evita alturas fijas, que cortan texto al ampliar. Evita rejillas o columnas múltiples salvo que hayas comprobado cada destino. Evita definir el ancho de la página. No escondas contenido con estilos sin pensar en la voz: algo oculto visualmente puede seguir leyéndose, o desaparecer también para quien lo necesita.

### Respetar las preferencias de quien lee

Respetar las preferencias no es una cortesía abstracta: se traduce en cosas que se pueden comprobar. La persona debe poder cambiar el tamaño de letra y ver que todo el texto cambia, incluidas notas, pies de foto y tablas. Debe poder cambiar la tipografía y seguir distinguiendo lo que distinguías. Debe poder cambiar el fondo sin perder contraste. Debe poder aumentar el interlineado, la separación entre letras y entre palabras sin que se corten líneas ni desaparezca texto.

Ese último punto tiene un criterio concreto en las pautas WCAG sobre espaciado del texto, que describe cuánto se puede aumentar el interlineado, el espacio entre párrafos, entre letras y entre palabras sin que se pierda contenido. Las alturas fijas y los desbordamientos ocultos son las causas habituales de fallo. Un libro no suele tener herramientas propias para eso, pero tú puedes simularlo cambiando los ajustes del lector o aplicando temporalmente una hoja de prueba en un navegador.

Piensa también en quien no usa los ajustes porque no sabe que existen. La hoja por defecto debe ser cómoda: un interlineado suficiente, márgenes moderados, una jerarquía clara. Tu responsabilidad no termina en permitir que cambien; empieza en que no sea necesario cambiar para leer con comodidad.

Hay un equilibrio con la identidad visual de la colección. Una editorial puede querer que sus libros se reconozcan. Eso se logra con decisiones que resisten: una forma constante de abrir capítulo, un separador propio con su significado, el tratamiento de las citas. Lo que no resiste es exigir una tipografía y un cuerpo concretos en la pantalla de cada persona.

Cuando alguien te pida «que se vea como el libro impreso», separa qué del impreso es identidad y qué es consecuencia del papel. El espacio generoso antes de un capítulo puede ser identidad. El número de líneas por página es consecuencia del papel y no tiene sentido perseguirlo. Decirlo así evita discusiones estériles y dirige el esfuerzo hacia lo que sí se puede conservar.

### Mantener la hoja a lo largo del tiempo

Una hoja de estilo que crece sin orden se vuelve un problema. Cada corrección de última hora añade una regla que nadie se atreve a borrar. Para evitarlo, agrupa las reglas por tipo de elemento, escribe un comentario breve encima de las que respondan a un fallo concreto, indicando en qué programa apareció, y revisa la hoja cuando pases de un libro al siguiente.

```css
/* Cita: el selector apunta al párrafo para vencer la regla general */
.cita p { text-indent: 0; }
```

Conviene tener una hoja base de la editorial y pocas reglas propias de cada título. Así un arreglo descubierto en un libro llega a los demás. Guarda también las capturas de la última prueba de cada versión: cuando una actualización de un programa cambie el comportamiento, sabrás qué era normal antes.

No reutilices a ciegas. Una regla que corregía un defecto de un programa antiguo puede causar otro en el actual. Si no recuerdas por qué existe, pruébala quitándola.

### Cómo probar de forma que sirva

Una prueba útil es repetible. Define el **caso de prueba**: un capítulo corto con todo lo difícil. Define los **lectores**: al menos tres, distintos en familia, por ejemplo una aplicación de escritorio, una de teléfono y un aparato de tinta electrónica o la vista previa de una plataforma. Define los **ajustes**: letra por defecto, letra máxima, fondo oscuro y orientación. Anota versión y fecha.

![Ciclo de cuatro pasos para probar la hoja de estilo en varios lectores, registrar diferencias, simplificar y volver a probar](../../../assets/diagramas/clases/26-04-3.svg)

El ciclo muestra que la prueba no es un trámite final. La conclusión es que cada corrección exige volver a probar en los tres, porque arreglar un lector puede romper otro. Deja de valer si las diferencias son tantas que perseguirlas no compensa: en ese punto conviene aceptar una apariencia distinta, siempre que el contenido y la jerarquía se conserven.

### Leer los resultados con criterio

No toda diferencia es un fallo. Clasifica cada una en tres tipos. **Aceptable**: la sangría es distinta, el título usa otra fuente. **Molesta**: hay un hueco grande antes de cada capítulo. **Grave**: el texto se monta, desaparece o no se puede ampliar. Las graves se arreglan; las molestas, si el arreglo no compromete otros lectores; las aceptables se anotan y se dejan.

Este criterio también sirve para hablar con quien espera una copia exacta del papel. Puedes mostrar la tabla y decir qué se ve diferente, por qué y qué se ha corregido.

## Ejemplo guiado

Lucía y Javier rehacen la hoja de *Las luces del puerto*. Todo es ficticio.

**Antes.** La regla de Javier:

```css
body { font-size: 11pt; color: #444444; background: #ffffff; }
p { text-align: justify; line-height: 15pt; text-indent: 24px; }
h1 { font-size: 24px; margin-top: 120px; }
.cita { margin: 0 80px; }
```

**Síntomas observados** en el lector de tinta, con letra grande: las líneas se tocan; la cita queda en una columna estrechísima; el título aparece a media pantalla, con un hueco arriba. En modo oscuro de la aplicación del teléfono, el fondo blanco forzado deja un rectángulo brillante.

**Diagnóstico.** Lucía une cada síntoma a una regla: interlineado fijo, margen en píxeles, margen superior excesivo y colores forzados.

**Después.**

```css
p { margin: 0; line-height: 1.4; text-indent: 1.5em; }
h1 { font-size: 1.6em; margin: 2em 0 1em 0; }
.cita { margin: 1em 1.5em; }
```

Se eliminan el color y el fondo del cuerpo y la justificación forzada.

**Comprobación.** En los tres lectores, con la letra al máximo, los renglones no se tocan y la cita conserva ancho suficiente. El título deja un aire moderado. En la aplicación de teléfono, el modo oscuro funciona.

**Registro.** En `diferencias.md` anota: en el lector de tinta, la sangría se ve más ancha; en la aplicación de escritorio, la partición de palabras no se activa; en la de teléfono, la clase `primero` se respeta. Las dos primeras son aceptables. Javier acepta que el libro no será igual que el papel y añade, para futuras hojas, la lista de reglas que ya no escribirá.

### Segundo caso: un recetario con listas y una tabla

Lucía prueba la misma hoja en un recetario ficticio y aparecen problemas nuevos. Las cantidades están en una tabla de cuatro columnas: ingrediente, gramos, tazas y notas. En el teléfono con letra grande, la tabla se sale por la derecha y la columna de notas no se ve.

Javier propone reducir el tamaño de letra de la tabla. Lucía lo rechaza: obligaría a ampliar toda la página para leerla. Plantea dos cambios. Primero, las notas salen de la tabla y pasan a un párrafo debajo. Segundo, la columna de tazas se elimina de la tabla y se ofrece como equivalencia en la línea de cada ingrediente.

Antes, una tabla de cuatro columnas. Después, una tabla de dos columnas, ingrediente y cantidad, con encabezados marcados como celdas de cabecera y una nota a continuación. Con la letra al máximo cabe. La voz anuncia cada cantidad con el nombre de su columna, lo que en la versión anterior no hacía porque faltaban las cabeceras.

También las instrucciones estaban numeradas a mano, «1.», «2.», escritas como texto. Las convierten en una lista ordenada. El número deja de ser parte de la frase y el programa sabe cuántos pasos hay. La lección del caso: cuando el estilo no alcanza, el problema suele estar en la estructura del contenido.

## Práctica

**Materiales.** El libro de prueba con los elementos pedidos, un editor de texto o de EPUB, tres lectores distintos y EPUBCheck para confirmar que el archivo sigue siendo válido. Tiempo estimado: tres horas.

1. (20 minutos) Escribe la hoja mínima y enlázala desde cada documento. Declárala en el manifiesto.
2. (30 minutos) Aplica estilos a citas, versos, tabla, imagen y separador de escena.
3. (20 minutos) Valida y corrige lo que aparezca.
4. (60 minutos) Prueba en los tres lectores con cuatro ajustes: por defecto, letra máxima, fondo oscuro y orientación apaisada.
5. (20 minutos) Clasifica cada diferencia como aceptable, molesta o grave.
6. (30 minutos) Corrige las graves, repite la prueba en los tres y anota el antes y el después.

**Entregables.** `ebook.css`, `diferencias.md` con la tabla y una carpeta de capturas. Incluye versiones de los programas y fecha.

## Ejercicios

**1. Traducir medidas.** Convierte estas reglas a relativas: `margin-top: 48px`, `text-indent: 12pt`, `font-size: 9pt` para notas. *Criterio de aceptación:* usas `em` o porcentaje y explicas respecto de qué se calculan. *Pista:* el texto de nota suele ser algo menor que el cuerpo, sin bajar tanto que cueste leerlo.

**2. Diagnosticar.** Una persona dice que al agrandar la letra «se come» la última línea de un recuadro. Propón la causa. *Criterio de aceptación:* señalas una altura fija o un desbordamiento oculto. *Solución comentada:* quita la altura y deja que el recuadro crezca con su contenido.

**3. Componer un poema.** Escribe cuatro versos, uno muy largo, y aplícales sangría de continuación. *Criterio de aceptación:* con la letra máxima se distingue dónde empieza cada verso. *Pista:* cada verso es un elemento.

**4. Probar el modo oscuro.** Crea una clase con texto gris claro y compruébala en tres fondos. *Criterio de aceptación:* muestras en cuál falla y propones alternativa. *Solución comentada:* lo mejor suele ser no fijar color y marcar con otra señal.

**5. Informar.** Redacta para un autor, en ciento cincuenta palabras, por qué su libro no tendrá las mismas líneas por página. *Criterio de aceptación:* explicas la cascada sin jerga y muestras qué sí se conserva. *Pista:* jerarquía, distinción y orden.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| La letra no se agranda | Tamaños fijos o `!important` | Usar unidades relativas y quitar la marca |
| Líneas encimadas | Interlineado en medida absoluta | Usar un número sin unidad |
| Huecos entre palabras | Justificación forzada con líneas cortas | Alinear a la izquierda o no forzar |
| Texto ilegible en modo oscuro | Color de texto o fondo fijado | Quitar colores del cuerpo |
| Título solo al pie | Sin petición de evitar el salto | Declarar las propiedades de salto y probar |
| Tabla cortada | Demasiadas columnas | Dividir o convertir en lista |

El error más grave es impedir la ampliación, porque excluye. El más frecuente es copiar la hoja de la versión impresa: se trae medidas pensadas para un papel que no existe. Empieza la hoja digital desde cero y trae solo las decisiones de jerarquía.

## Autoevaluación

**1. ¿Qué es la cascada?**

<details><summary>Respuesta</summary>

El modo en que se combinan reglas de distintos orígenes: las del programa, las del libro y los ajustes de la persona, según origen, especificidad y orden.

</details>

**2. ¿Por qué se prefiere un interlineado sin unidad?**

<details><summary>Respuesta</summary>

Porque se multiplica por el tamaño de letra de cada elemento, de modo que crece cuando crece la letra y no provoca líneas encimadas.

</details>

**3. ¿Qué diferencia hay entre `em` y `rem`?**

<details><summary>Respuesta</summary>

El `em` toma como referencia la letra del elemento y puede acumularse al anidar; el `rem` toma la de la raíz y no se acumula. El soporte puede variar.

</details>

**4. ¿Pedir un salto garantiza que ocurra?**

<details><summary>Respuesta</summary>

No. Es una petición que cada programa atiende a su manera. Separar capítulos en documentos distintos es una forma más robusta de iniciar pantalla nueva.

</details>

**5. ¿Por qué no fijar el color del texto?**

<details><summary>Respuesta</summary>

Porque la persona puede cambiar el fondo y el color fijado puede quedar sin contraste. Sin fijarlo, el programa ajusta texto y fondo.

</details>

**6. ¿Cómo se distingue un verso partido?**

<details><summary>Respuesta</summary>

Con sangría francesa: margen en el bloque y sangría negativa en la primera línea, de modo que la continuación quede metida.

</details>

**7. Un título aparece en mayúsculas escritas en el texto. ¿Qué cambiarías?**

<details><summary>Respuesta</summary>

Escribirlo con mayúsculas normales y aplicar la transformación por estilo, para que la voz y la búsqueda funcionen bien.

</details>

**8. Una diferencia entre dos lectores, ¿siempre se corrige?**

<details><summary>Respuesta</summary>

No. Se clasifica por gravedad. Las que no afectan la comprensión ni el acceso se anotan y se aceptan.

</details>

**9. Una sangría sigue apareciendo dentro de una cita aunque la desactivaste en la clase. ¿Por qué?**

<details><summary>Respuesta</summary>

Porque el párrafo dentro de la cita tiene su propia regla, más directa que lo heredado del contenedor. Hay que seleccionar el párrafo dentro de la clase.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Hoja de estilo | style sheet | Archivo CSS con las reglas de apariencia del libro. |
| Cascada | cascade | Mecanismo que decide qué regla gana cuando varias compiten. |
| Selector | selector | Parte de una regla que elige a qué elementos se aplica. |
| Unidad relativa | relative unit | Medida calculada respecto de otra, como el tamaño de letra. |
| Viuda | widow | Línea final de un párrafo que queda sola al comienzo de una pantalla. |
| Huérfana | orphan | Primera línea de un párrafo que queda sola al final de una pantalla. |
| Sangría francesa | hanging indent | Disposición en que las líneas siguientes quedan más adentro que la primera. |
| Fuente de respaldo | fallback font | Tipografía que se usa cuando la preferida no está disponible. |

## Evidencia y criterio de aceptación

El artefacto es la hoja de estilo probada en tres lectores, con la tabla de diferencias.

Lista de verificación:

- Ningún tamaño de texto principal está en medida absoluta.
- El libro se puede ampliar sin encimarse ni cortarse.
- Versos, citas y separadores se distinguen con la letra máxima.
- No hay colores de texto ni fondo forzados en el cuerpo.
- La tabla de diferencias indica lector, versión, ajuste y gravedad.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Hoja copiada del impreso, sin pruebas. |
| Suficiente | Unidades relativas, pruebas en tres lectores y errores graves corregidos. |
| Sólido | Además justifica cada regla, clasifica las diferencias y simplifica lo que no aporta. |

## Límites

No es un curso de CSS completo ni cubre animaciones, rejillas o diseño fijo. El soporte cambia con cada versión de cada programa: registra tus resultados con fecha y no los presentes como universales. Las plataformas de tienda pueden transformar el CSS al convertir, como verás al estudiar Kindle.

La accesibilidad no se agota en el estilo. Contraste y ampliación son necesarios, pero la estructura, las descripciones y la navegación se trabajan en otras clases. Las preferencias de lectura varían entre personas, así que ninguna recomendación tipográfica sirve a todas.

Sobre derechos: las tipografías tienen licencia, y no toda permite incrustarlas en un libro. Sobre inteligencia artificial: un asistente puede proponer reglas que no existen o que no funcionan en tu programa; pruébalas antes de aceptarlas y declara el uso.

### ¿Uso una hoja de reinicio que borre los estilos por defecto?

En la web es común. En un ebook, borrar todo puede quitar señales que el programa da por buenas y que la persona espera. Es preferible ajustar lo que necesitas.

### ¿Y si el libro se ve bien sin ninguna hoja?

Es buena señal: indica que la estructura hace el trabajo. Aun así, unas pocas reglas suelen mejorar la lectura, como la sangría de los versos o el margen de las citas. Parte de esa base y añade solo lo que resuelva un problema que hayas visto.

### ¿Puedo escribir reglas solo para un aparato?

Algunos programas permiten condiciones, pero el soporte es irregular. Cuantas menos reglas específicas haya, más fácil será mantener el libro.

### ¿Cuándo doy por terminada una hoja de estilo?

Cuando tu caso de prueba se lee bien en los tres lectores con los cuatro ajustes, las diferencias restantes están clasificadas y anotadas, y puedes explicar para qué sirve cada regla. Ese estado no es definitivo: una actualización de un programa o un libro con elementos nuevos, como una tabla grande o una fórmula, justifica volver a probar. Cierra la versión con su fecha y guárdala junto al libro que la usa, para que quien venga después sepa qué se comprobó y qué no.

## Fuentes

- W3C, EPUB 3.3, Recomendación. Qué respalda: que las publicaciones pueden usar hojas de estilo CSS y las restricciones que la especificación establece (oficial, consultada el 2026-12-26).
- W3C, Web Content Accessibility Guidelines (WCAG) 2.2. Qué respalda: el cambio de tamaño del texto hasta el doble, el espaciado de texto y los contrastes mínimos (oficial, consultada el 2026-12-26).
- W3C, CSS Fragmentation Module. Qué respalda: las propiedades de salto y el control de líneas sueltas (sugerida, no consultada en esta versión).
- W3C, CSS Values and Units Module. Qué respalda: las unidades relativas y absolutas (sugerida, no consultada en esta versión).
- Robert Bringhurst, *The Elements of Typographic Style*. Qué respalda: criterios tipográficos sobre sangrías, justificación y jerarquía (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Esta clase convierte en reglas lo que en EPUB reflowable y fixed layout entendiste como libertad del lector, y retoma HTML/CSS para EPUB. Las preferencias de tipo y contraste vuelven en Dislexia, baja visión y otras necesidades. En la siguiente, Navegación, tabla de contenido y landmarks, te ocuparás de que quien lee no solo vea bien el texto, sino que pueda moverse por él.

---

<div align="center">

**[← Clase 26.03](../../26/03/README.md) · [📘 Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.05 →](../../26/05/README.md)**

[⏮ Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [Bloque 27 ⏭](../../../partes/27-metadatos-identificadores-y-descubribilidad.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
