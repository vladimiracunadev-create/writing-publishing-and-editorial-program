<div align="center">

# 📗 Clase 24.20 — Sigil

**Bloque 24 · Software y producción editorial · clase 20 de 29**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 24.19](../../24/19/README.md) · [📘 Bloque 24](../../../partes/24-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.21 →](../../24/21/README.md)**

[⏮ Bloque 23](../../../partes/23-autopublicacion-y-plataformas-online.md) · [Bloque 25 ⏭](../../../partes/25-tipografia-diseno-y-produccion-fisica.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Jefe/a de proyectos editoriales](../../../roles/jefe-proyectos-editoriales.md) · [Diseñador/a editorial y maquetador/a](../../../roles/disenador-editorial-maquetador.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Director/a de audiolibro y productor/a de audio](../../../roles/director-produccion-audio.md)

## Antes de empezar

Hasta aquí has generado libros digitales desde un procesador, desde herramientas guiadas y desde un programa de maquetación. En todos los casos el programa escribía los archivos y tú mirabas el resultado. Cuando algo salía mal, corregías en el origen y volvías a exportar. Esta clase te enseña a **mirar dentro** y a corregir un EPUB directamente.

No necesitas saber programar. Te ayudará recordar que los estilos declaran la función de cada párrafo y que un libro reajustable no tiene páginas fijas. En el bloque siguiente de este tema profundizarás en HTML y CSS para EPUB; aquí verás solo lo necesario para reparar y entender.

El caso conductor es ficticio. Sergio Campos ha recibido el EPUB de «Atlas de oficios perdidos», un libro de divulgación que otra persona preparó y ya no está disponible. La tabla de contenido no navega bien: algunas entradas llevan al capítulo anterior, un apartado no aparece y en la lista figura una línea que no es un título. No tiene el documento original.

Vas a producir un EPUB corregido con una tabla de contenido funcional y una lista de los cambios que hiciste en el código. La herramienta es **Sigil**, un editor de EPUB de código abierto. Su interfaz y sus funciones cambian entre versiones; descárgalo del sitio oficial del proyecto y consulta su documentación.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Describir las piezas de un EPUB y para qué sirve cada una.
2. Abrir un EPUB en Sigil y orientarte entre archivos, código y presentación.
3. Distinguir el manifiesto, el orden de lectura y la tabla de contenido.
4. Corregir una tabla de contenido arreglando sus causas en el marcado.
5. Editar estilos y marcado sin romper la sintaxis.
6. Validar el archivo y probarlo fuera del editor.
7. Registrar los cambios de forma que otra persona pueda revisarlos o repetirlos.

## Por qué importa

La tabla de contenido es la forma principal de moverse por un libro digital. Si falla, el lector no puede volver al capítulo donde estaba, no puede consultar y, si usa un lector de pantalla, pierde una de sus herramientas esenciales de navegación. Es además un fallo muy visible, que una tienda puede señalar y que un lector menciona.

Saber abrir un EPUB también cambia tu relación con las herramientas. Deja de ser una caja cerrada. Cuando un conversor produce algo raro, puedes ver qué escribió y decidir si arreglas el origen, los ajustes o el archivo.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Paquete | Un ZIP con estructura definida | Todo el libro viaja junto |
| Manifiesto | Lista de todos los recursos | Lo que falta o sobra causa errores |
| Orden de lectura | Secuencia de documentos | Determina qué viene después |
| Navegación | Documento con enlaces a destinos | Es la tabla de contenido |
| Marcado semántico | Etiquetas según la función | Permite índice, accesibilidad y estilos |

## La idea, paso a paso

### Un EPUB es un conjunto de archivos

Un archivo EPUB es, por dentro, un **archivo comprimido** de tipo ZIP que reúne varios documentos con una organización establecida por la especificación. Si haces una copia y la abres con un descompresor, verás carpetas y archivos legibles.

![Niveles anidados de un EPUB: el paquete comprimido, el archivo de paquete con su manifiesto y orden, los documentos XHTML y sus estilos e imágenes](../../../assets/diagramas/clases/24-20-1.svg)

Los niveles muestran que el texto está en el interior y que alrededor hay archivos que dicen qué es cada cosa. La figura simplifica dos piezas: en la raíz hay un archivo llamado `mimetype`, que identifica el tipo, y una carpeta `META-INF` con `container.xml`, que señala dónde está el documento de paquete. No conviene descomprimir y volver a comprimir con cualquier programa: el archivo `mimetype` debe ir el primero y sin compresión, y un compresor corriente puede no respetarlo. Un editor de EPUB se ocupa de ello.

El **documento de paquete**, que suele llamarse `content.opf`, tiene tres partes que te importan. Los **metadatos**: título, autor, idioma, identificador. El **manifiesto**: una lista de cada recurso del libro, con un identificador, su ruta y su tipo. Y el **orden de lectura**, llamado en inglés *spine*: la secuencia de documentos que se recorren al pasar de pantalla.

Así, en forma reducida y con datos inventados:

```xml
<manifest>
  <item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>
  <item id="c01" href="Text/cap01.xhtml" media-type="application/xhtml+xml"/>
  <item id="c02" href="Text/cap02.xhtml" media-type="application/xhtml+xml"/>
</manifest>
<spine>
  <itemref idref="c01"/>
  <itemref idref="c02"/>
</spine>
```

Manifiesto y orden son listas distintas. El manifiesto dice qué hay; el orden dice en qué secuencia se lee. Un archivo en el manifiesto y fuera del orden existe pero no se alcanza pasando páginas. Un archivo usado y no declarado es un error.

### La navegación

En EPUB 3 la tabla de contenido vive en un **documento de navegación**, un XHTML marcado como tal en el manifiesto, con un bloque `nav` de tipo `toc` que contiene una lista ordenada de enlaces. En EPUB 2 se usaba un archivo aparte, el NCX, y muchos libros incluyen ambos para aparatos antiguos. Si corriges uno y no el otro, distintos lectores mostrarán índices distintos.

```xml
<nav epub:type="toc" id="toc">
  <h1>Contenido</h1>
  <ol>
    <li><a href="Text/cap01.xhtml#afilador">El afilador</a></li>
    <li><a href="Text/cap02.xhtml#aguador">El aguador</a></li>
  </ol>
</nav>
```

Cada enlace apunta a un archivo y, opcionalmente, a un punto dentro de él mediante el símbolo `#` seguido de un **identificador**. Ese identificador es un atributo `id` en algún elemento del documento de destino. Si el identificador no existe, el lector suele llevarte al principio del archivo. Si está en el lugar equivocado, al lugar equivocado. Aquí están dos de las causas del fallo de Sergio.

### Orientarse en Sigil

Al abrir un EPUB, Sigil muestra un panel con los archivos, organizados por tipo: texto, estilos, imágenes, fuentes y otros. Al seleccionar uno, aparece su contenido. La ventana principal permite ver y editar el código, y hay un panel de vista previa que muestra una presentación aproximada.

Una nota sobre materiales antiguos. Versiones anteriores de Sigil tenían una vista de libro en la que se editaba como en un procesador; versiones posteriores la retiraron y dejaron la edición en código con vista previa, y existe un editor visual aparte del mismo proyecto. Si un tutorial muestra botones que no ves, puede ser por eso. Comprueba lo que ofrece tu versión.

Dato consultado el 25 de diciembre de 2026: el sitio oficial de Sigil indica que la retirada de la vista de libro es definitiva, y ofrece PageEdit como editor visual aparte (sigil-ebook.com, «Tips» y «PageEdit»).

![Comparación entre editar el código de un EPUB y mirar su presentación, con lo que cada vista permite descubrir](../../../assets/diagramas/clases/24-20-3.svg)

La comparación indica qué pregunta responde cada vista. La presentación te dice si algo se ve raro; el código te dice por qué. La vista de presentación no es un lector de verdad: usa su propio motor y no reproduce las preferencias de cada aparato. Por eso nunca es la última comprobación.

### Leer XHTML sin ser programador

El texto está en documentos **XHTML**, que son HTML escrito con reglas estrictas. Cada elemento se abre con una **etiqueta** y se cierra. Las etiquetas se anidan sin cruzarse. Las que más verás:

- `<h1>` a `<h6>`: encabezados, por niveles.
- `<p>`: párrafo.
- `<em>` y `<strong>`: énfasis e importancia.
- `<ul>`, `<ol>`, `<li>`: listas.
- `<blockquote>`: cita en bloque.
- `<img>`: imagen, con su atributo `alt`.
- `<a>`: enlace.

Los **atributos** dan información extra: `class` para aplicar un estilo, `id` para nombrar un punto, `href` para enlazar. La regla estricta tiene consecuencias: una etiqueta sin cerrar puede impedir que el documento se abra. Sigil suele avisar y ofrecer reparar. **No aceptes una reparación automática sin mirar qué cambió**, porque puede cerrar etiquetas en un lugar que no era.

### De dónde sale la tabla de contenido

Sigil puede **generar la tabla de contenido a partir de los encabezados**. Recorre los documentos en el orden de lectura, recoge los `<h1>`, `<h2>` y siguientes que correspondan y crea las entradas, añadiendo identificadores si hacen falta.

De esto se deduce el método: **si el índice está mal, lo normal es que el marcado esté mal**. Editar a mano el documento de navegación arregla el síntoma, y la siguiente regeneración lo deshace.

Las causas habituales:

- Un título marcado como párrafo con letra grande, que no aparece.
- Un párrafo que no es título marcado como encabezado, que sobra.
- Niveles incoherentes, como un capítulo en `h2` y otro en `h1`.
- Un título partido en dos encabezados, que produce dos entradas.
- Un identificador repetido o puesto antes del final del capítulo anterior.
- Dos capítulos en un mismo archivo sin identificadores.

![Seis pasos en secuencia para arreglar una tabla de contenido que no navega: copiar, reproducir, localizar, corregir en los encabezados, regenerar y validar](../../../assets/diagramas/clases/24-20-2.svg)

El recorrido pone la reproducción del fallo antes de tocar nada. Sin ella no sabrás si lo arreglaste. El penúltimo paso regenera y el último comprueba fuera del editor. El esquema no cubre un índice deliberadamente distinto de los encabezados, por ejemplo con textos abreviados; en ese caso hay que mantenerlo a mano y anotarlo como paso fijo.

### Encabezados: una jerarquía, no un tamaño de letra

El fallo de Sergio tiene una raíz frecuente: alguien eligió las etiquetas por cómo se veían. Si quería letra grande, ponía un encabezado; si le parecía demasiado grande, usaba un párrafo con una clase. El resultado visual podía ser correcto y la estructura, falsa.

Los niveles de encabezado expresan **subordinación**. En un libro con partes y capítulos, la parte puede ser `h1`, el capítulo `h2` y el apartado `h3`. En un libro sin partes, el capítulo puede ser `h1`. Lo que importa es la coherencia en todo el libro y no saltar niveles sin motivo. Un apartado marcado como `h3` directamente bajo un `h1` deja a quien navega por encabezados preguntándose qué falta.

Separa siempre las dos preguntas. La primera es qué es esto, y la respondes con la etiqueta. La segunda es cómo debe verse, y la respondes en la hoja de estilo. Cuando las mantienes separadas puedes cambiar todo el aspecto del libro sin tocar su índice.

Hay casos límite que piden decisión. Un título con subtítulo, como «El sereno» seguido de «guardián de la noche», son una sola entrada: no uses dos encabezados. Puedes poner el subtítulo dentro del mismo encabezado, separado por un salto o en un elemento interior con su estilo, o en un párrafo aparte justo después. Comprueba cómo aparece en el índice generado, porque un salto dentro del encabezado puede pegar las dos partes sin espacio en la entrada.

Un capítulo que solo tiene número, «VII», produce entradas poco útiles. Si el libro lo permite, el texto de la entrada puede incluir el número y las primeras palabras, o un título descriptivo. Eso ya es una decisión editorial que debe aprobar quien responde del libro.

### Semántica más allá del índice

El documento de navegación puede contener además otras listas. La de **puntos de referencia** (*landmarks*) señala lugares como la tabla de contenido o el comienzo del cuerpo, y ayuda a que un lector abra el libro donde empieza la lectura. La **lista de páginas** relaciona posiciones del libro digital con las páginas de una edición impresa, útil cuando un grupo cita por páginas de papel. No las inventes: una lista de páginas solo tiene sentido si corresponde a una edición concreta, que además conviene identificar en los metadatos.

Algunos elementos admiten un atributo que declara su función, como `epub:type` para marcar un capítulo, una nota o el propio bloque de navegación. Los roles de accesibilidad cumplen un papel parecido. No los repartas al azar: un atributo equivocado informa mal, y eso es peor que no informar. Añádelos cuando sepas qué declaran y el validador no proteste.

El idioma se declara en los metadatos y también en los documentos mediante el atributo de idioma. Un fragmento en otra lengua, como una cita en gallego o un término en inglés, puede marcarse con su propio idioma para que una voz sintética lo pronuncie mejor y la partición sea correcta, en la medida en que el lector lo respete.

### Notas, imágenes y enlaces internos

Una **nota** en un EPUB es un par de enlaces: la llamada en el texto apunta al identificador de la nota, y la nota apunta de vuelta al identificador de la llamada. Cuando un libro se ha dividido o unido, o ha pasado por un conversor, es habitual que la ida funcione y la vuelta no. Comprueba las dos.

```xml
<p>El sereno cantaba las horas.<a id="ref1" href="notas.xhtml#n1" epub:type="noteref">1</a></p>
```

```xml
<aside id="n1" epub:type="footnote"><p><a href="cap01.xhtml#ref1">1.</a> No en todas las localidades.</p></aside>
```

Los identificadores deben ser únicos dentro de su documento, y es buena práctica que no se repitan en el libro, porque al unir archivos chocarían. Nombres como `n1` repetidos en cada capítulo son una bomba de tiempo; `c03-n1` evita el problema.

Las **imágenes** se declaran en el manifiesto y se insertan con `img`. Cada una necesita un atributo `alt`: con descripción si aporta información, vacío si es puramente decorativa, para que el lector de pantalla la salte. Un `alt` que diga «imagen» o el nombre del archivo es ruido. Si Sergio encuentra cuarenta imágenes con `alt` igual a «img», no puede arreglarlas con un reemplazo global: cada una pide que alguien la mire.

Si sustituyes una imagen, usa la función del editor para reemplazar el recurso o cuida que la ruta y el tipo declarado sigan coincidiendo. Cambiar la extensión de un archivo no cambia su formato.

### Cómo actúa la hoja de estilo

Cuando una regla parece no hacer nada, casi siempre hay otra más específica que la vence. En CSS, un selector con clase pesa más que uno de solo etiqueta, y uno con identificador pesa más que uno de clase. Entre dos de igual peso gana el que aparece después. Los libros convertidos suelen traer decenas de clases con nombres sin sentido, como `calibre7`, cada una con sus propias propiedades.

Antes de añadir reglas, mira qué clase lleva el elemento y busca esa clase en las hojas. Es preferible corregir la regla que molesta que añadir otra encima. Si decides limpiar clases, hazlo por grupos, con copia, y mirando el resultado en varios capítulos, porque dos clases con nombres distintos pueden tener el mismo aspecto y funciones diferentes.

Usa unidades relativas, como `em` o porcentajes, para tamaños y márgenes. Un tamaño fijo en puntos o píxeles puede impedir que el texto se adapte a lo que el lector ha elegido. Y no fuerces colores de texto: un negro declarado sobre el fondo oscuro de un lector puede dejar el libro ilegible.

### Dividir y unir documentos

Cada documento suele empezar en pantalla nueva. Por eso es habitual un archivo por capítulo. Sigil permite **dividir** un documento en el punto del cursor y **unir** varios. Al hacerlo actualiza el manifiesto, el orden y, por lo general, los enlaces internos, pero comprueba siempre los enlaces y las notas después, porque es el punto donde se rompen.

### Estilos

El aspecto se define en hojas **CSS**. Una regla dice a qué elementos se aplica y con qué propiedades:

```css
p { text-indent: 1.2em; margin: 0; }
p.primero { text-indent: 0; }
h1 { text-align: left; margin: 2em 0 1em; }
```

La primera sangra los párrafos; la segunda quita la sangría a los de clase `primero`; la tercera trata los títulos de primer nivel. Cambia estilos en la hoja y no con atributos en cada párrafo. Ten presente que los lectores respetan las hojas de estilo de forma desigual y que las preferencias del usuario pueden imponerse.

### Buscar y reemplazar con prudencia

Sigil permite buscar en todos los documentos, incluso con **expresiones regulares**, que describen patrones. Son potentes: convertir cien falsos títulos en párrafos lleva un instante. Y destruirlo todo, también. Guarda una copia, busca primero sin reemplazar, revisa los resultados, reemplaza y vuelve a mirar. Evita patrones que puedan abarcar de más, como los que toman «cualquier cosa» entre dos etiquetas sin límite.

### Validar

**EPUBCheck** es el validador de referencia del formato. Comprueba que el archivo cumpla la especificación: rutas, identificadores, tipos, marcado. Sigil puede usarlo mediante un complemento, o puedes ejecutarlo aparte. Lee los mensajes de arriba abajo: un solo error de sintaxis puede producir muchos mensajes derivados.

Un EPUB válido no es necesariamente un buen libro. El validador no sabe que un enlace lleva al capítulo equivocado si el destino existe. Eso solo lo descubres pulsando.

### Leer los mensajes del validador

Un mensaje de validación suele indicar un código, un archivo, una línea y una descripción. Empieza por el archivo y la línea. Si el mensaje dice que un fragmento de enlace no está definido, el enlace apunta a un identificador que no existe. Si dice que un recurso no está declarado, falta en el manifiesto. Si habla de un elemento no permitido en ese lugar, el anidamiento es incorrecto, por ejemplo un párrafo dentro de otro.

Corrige un grupo de mensajes, guarda y vuelve a validar. No intentes resolver ochenta a la vez. Los errores de sintaxis van primero, porque ocultan y multiplican otros. Distingue **error** de **advertencia**: el primero incumple la especificación; la segunda señala algo dudoso que debes entender antes de aceptar. Anota las advertencias aceptadas con su razón.

Sigil ofrece además informes sobre el contenido del libro, como qué archivos usan qué clases o imágenes. Sirven para encontrar recursos sin usar y estilos huérfanos. Antes de borrar nada, comprueba que no se use de una forma que el informe no vea, y vuelve a validar después.

### Libros antiguos y versiones

Puede que el EPUB de Sergio sea de la versión 2. Lo reconoces en el documento de paquete, que declara la versión, y en la presencia del NCX como único índice. Un EPUB 2 sigue abriéndose en muchos lectores. Convertirlo a la versión 3 es posible con complementos o herramientas, pero es un cambio mayor: decide si tu encargo es reparar o actualizar, y no mezcles ambas cosas en una misma entrega sin decirlo. Qué versión acepta cada canal depende de sus requisitos vigentes.

### Metadatos

Al abrir el paquete, revisa título, autor, idioma e identificador. El idioma afecta la partición de palabras y la voz sintética. No cambies el identificador sin motivo: algunos sistemas lo usan para reconocer el libro. Sigil tiene un editor de metadatos que evita escribir el XML a mano.

### Un orden de trabajo para reparar

Cuando un libro ajeno llega con problemas, la tentación es arreglar lo primero que se ve. Conviene un orden, porque algunas reparaciones deshacen otras.

Primero, **valida el original** tal como llegó y guarda el resultado. Es tu punto de partida y demuestra qué errores ya estaban. Segundo, arregla lo que impide que los documentos se abran: sintaxis y archivos que faltan o no están declarados. Tercero, decide la división en documentos, porque cambiarla después mueve identificadores. Cuarto, corrige los encabezados. Quinto, regenera la tabla de contenido. Sexto, repasa notas y enlaces internos. Séptimo, toca el aspecto. Al final, valida de nuevo y prueba.

El aspecto va casi al final a propósito. Si empiezas por los estilos, cada cambio de etiqueta posterior puede obligarte a repetirlos. Y si el encargo es solo el índice, resiste el impulso de rediseñar. Anota lo demás que veas como hallazgos para quien te lo pidió, con su gravedad, y deja que decida si quiere que lo arregles. Un arreglo no pedido puede alterar algo que alguien había aprobado.

Entrega con el archivo un resumen de pocas líneas: qué se pidió, qué se corrigió, qué se vio y no se tocó, qué se probó y en qué lectores. Quien reciba el libro no tendrá que leer el código para saber en qué estado está.

### Cambios que se pueden revisar

Guarda una copia del original con nombre distinto y no la toques. Anota cada cambio: archivo, qué había, qué quedó y por qué. Si usaste reemplazo global, escribe el patrón y cuántos casos afectó. Puedes incluso descomprimir las dos versiones y compararlas con una herramienta de diferencias, o ponerlas bajo control de versiones como texto.

Ten presente una limitación de fondo: si el libro tiene un original en otro sitio, tus arreglos en el EPUB se perderán en la siguiente exportación. Aquí Sergio no lo tiene, y por eso el EPUB corregido pasa a ser la fuente. Decídelo y déjalo escrito.

### Permisos sobre el archivo

Editar un EPUB que preparaste o que te han encargado es legítimo. Modificar un libro ajeno, redistribuirlo o eliminar protecciones anticopia puede no serlo; depende de la ley aplicable y de los contratos, y esto no es asesoría legal. Sergio trabaja con autorización de la editorial titular.

## Ejemplo guiado

El caso es inventado.

**Paso 1. Copia y reproducción.** Sergio guarda `atlas-original.epub` y trabaja en `atlas-corr.epub`. Abre el original en un lector y anota: «"El aguador" lleva al final del capítulo anterior; falta "El pregonero"; aparece la entrada "Recuadro: herramientas"».

**Paso 2. Mirar.** En Sigil, abre el documento del segundo capítulo y encuentra:

```xml
<p class="final">…y así se fue apagando el oficio.</p>
<p id="aguador"></p>
<h2 class="titulo">El aguador</h2>
```

El identificador está en un párrafo vacío que pertenece, por la división de archivos, al final del texto anterior. En el tercer capítulo, el título es un párrafo:

```xml
<p class="titulo-grande">El pregonero</p>
```

Y el recuadro usa un encabezado:

```xml
<h2 class="recuadro">Recuadro: herramientas</h2>
```

**Paso 3. Corregir.** Después:

```xml
<h1 class="titulo" id="aguador">El aguador</h1>
```

```xml
<h1 class="titulo">El pregonero</h1>
```

```xml
<p class="recuadro-titulo">Recuadro: herramientas</p>
```

Además, divide el documento para que «El aguador» empiece el suyo. Unifica los capítulos en `h1` y ajusta la hoja de estilo para que `h1.titulo` conserve el aspecto anterior, y da a `.recuadro-titulo` negrita.

**Paso 4. Regenerar.** Genera la tabla de contenido desde los encabezados y revisa: doce entradas, en orden. Actualiza también el NCX si el libro lo incluye, para que ambos coincidan.

**Paso 5. Validar.** El validador señala un identificador repetido en dos documentos de notas y una imagen en el manifiesto que ya no existe. Corrige ambos y repite hasta que no hay errores; queda un aviso que investiga y documenta.

**Paso 6. Probar.** En dos lectores, pulsa las doce entradas una por una. Comprueba las notas y el paso de capítulo.

**Registro.** `cambios.md` lista: tres encabezados, un documento dividido, una clase añadida al CSS, dos identificadores, una entrada del manifiesto, tabla de contenido regenerada y resultado de la validación.

### Segundo caso: la nota que no vuelve

Al probar, Sergio descubre otro problema en el mismo libro inventado. La nota del capítulo del sereno abre, pero el número de la nota no devuelve al texto. En el código:

```xml
<a href="../Text/cap01.xhtml#ref1">1.</a>
```

El capítulo se había dividido y la llamada vive ahora en `cap01b.xhtml`. El enlace apunta a un archivo que existe, pero el identificador ya no está en él. El validador lo señala como fragmento no definido. Sergio cambia la ruta:

```xml
<a href="cap01b.xhtml#ref1">1.</a>
```

Luego busca el mismo patrón en el resto de notas: hay tres más afectadas. No usa un reemplazo global, porque no todas las llamadas se movieron. Revisa una por una, valida y pulsa cada par de ida y vuelta. Añade a su lista de pruebas un punto permanente: después de dividir o unir, comprobar notas.

La lección es que un arreglo puede crear otro fallo en un sitio distinto. Por eso la prueba final recorre el libro y no solo lo que tocaste.

## Práctica

**Materiales.** Un EPUB propio o generado por ti desde el texto de prueba, Sigil instalado desde su sitio oficial, EPUBCheck (como complemento o aparte) y dos lectores. Si tu EPUB no tiene fallos, introdúcelos tú en una copia: un título como párrafo, un párrafo como encabezado y un identificador mal situado.

**Tiempo estimado.** Unas tres horas.

1. **Copia y exploración (20 minutos).** Identifica paquete, manifiesto, orden y navegación. Anótalo en `mapa.md`.
2. **Reproducir (20 minutos).** Describe cada fallo del índice.
3. **Corregir el marcado (60 minutos).**
4. **Regenerar índice (20 minutos).**
5. **Estilos (20 minutos).** Ajusta una regla y comprueba su efecto.
6. **Validar (20 minutos).** Guarda `validacion.txt`.
7. **Probar y registrar (30 minutos).** Redacta `cambios.md`.

**Entregables.** EPUB original, EPUB corregido, `mapa.md`, `validacion.txt` y `cambios.md`.

## Ejercicios

**1. Mapa del paquete.** Localiza el documento de paquete y lista tres elementos del manifiesto y su posición en el orden.

*Criterio de aceptación:* señalas uno declarado que no está en el orden, si existe, y para qué sirve.

*Pista:* hojas de estilo e imágenes están en el manifiesto y no en el orden.

**2. Entrada sobrante.** Convierte un falso encabezado en párrafo conservando su aspecto.

*Criterio de aceptación:* el índice regenerado no lo incluye y se ve igual o casi.

*Solución comentada:* cambia la etiqueta, asigna una clase y define en el CSS tamaño y peso.

**3. Destino equivocado.** Mueve un identificador a un lugar incorrecto, pulsa el enlace y corrige.

*Criterio de aceptación:* explicas qué hacía el lector antes y después.

**4. Niveles.** Organiza un índice con partes y capítulos en dos niveles.

*Criterio de aceptación:* la lista anidada refleja la jerarquía del libro y los encabezados la respetan.

*Pista:* parte como `h1`, capítulo como `h2`, sin saltar niveles.

**5. Patrón seguro.** Escribe una búsqueda que encuentre párrafos con una clase concreta y cuenta resultados antes de reemplazar.

*Criterio de aceptación:* indicas cuántos revisaste y por qué el patrón no abarca otros.

**6. Validación y lectura.** Introduce un enlace que apunte a un capítulo equivocado pero existente, valida y observa.

*Criterio de aceptación:* explicas por qué no lo detecta el validador y qué control lo detecta.

*Solución comentada:* el destino existe, así que cumple la regla; solo una persona sabe que no es el pretendido.

**7. La regla que no obedece.** En una copia, añade una regla de estilo para párrafos y observa uno que ya tenga una clase con la misma propiedad.

*Criterio de aceptación:* explicas cuál gana y por qué, y propones el cambio más pequeño que logre el aspecto deseado.

*Pista:* mira la clase del elemento antes de mirar tu regla.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Entrada que lleva a otro sitio | Identificador mal colocado | Ponerlo en el encabezado de destino |
| Falta un capítulo | Título marcado como párrafo | Marcarlo como encabezado y regenerar |
| Entradas de más | Recuadros como encabezados | Cambiar etiqueta y conservar estilo |
| Índice que vuelve a fallar | Se editó la navegación y no el marcado | Corregir los encabezados |
| Dos índices distintos | NAV y NCX sin sincronizar | Regenerar o actualizar ambos |
| El libro no abre | Etiqueta sin cerrar o ZIP rehecho a mano | Validar y guardar con el editor |
| Arreglos perdidos | Se volvió a exportar desde el origen | Fijar la fuente y documentarlo |

El más engañoso es el índice que se arregla a mano: funciona hoy y vuelve roto en la próxima edición. El más destructivo es un reemplazo global sin copia. Ambos se evitan con el mismo hábito: copiar, cambiar poco, mirar.

## Autoevaluación

**1. ¿En qué se diferencian manifiesto y orden de lectura?**

<details><summary>Respuesta</summary>

El manifiesto enumera todos los recursos; el orden indica la secuencia de documentos al leer.

</details>

**2. ¿Por qué no rehacer el ZIP con cualquier compresor?**

<details><summary>Respuesta</summary>

Porque la especificación exige que el archivo de tipo vaya primero y sin comprimir, y un compresor corriente puede incumplirlo.

</details>

**3. Una entrada lleva al principio del archivo en vez de al apartado. ¿Qué miras?**

<details><summary>Respuesta</summary>

Si el identificador del enlace existe en el documento de destino y está en el elemento correcto.

</details>

**4. ¿Por qué arreglar encabezados en vez del índice?**

<details><summary>Respuesta</summary>

Porque el índice se genera desde ellos y porque también sirven para la accesibilidad y los estilos.

</details>

**5. ¿Qué no detecta un validador?**

<details><summary>Respuesta</summary>

Que el contenido sea correcto: un enlace a un destino existente pero equivocado, un texto alternativo inútil o un capítulo en mal orden.

</details>

**6. ¿Qué debe contener la lista de cambios?**

<details><summary>Respuesta</summary>

Archivo, estado anterior, estado nuevo, razón, patrones usados y resultado de la validación y las pruebas.

</details>

**7. ¿Cuándo conviene corregir en el origen y no en el EPUB?**

<details><summary>Respuesta</summary>

Siempre que exista y se vaya a volver a exportar desde él.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| documento de paquete | package document | Archivo con metadatos, manifiesto y orden |
| manifiesto | manifest | Lista de los recursos del libro |
| orden de lectura | spine | Secuencia de documentos del libro |
| documento de navegación | navigation document | XHTML que contiene la tabla de contenido |
| NCX | Navigation Control file for XML | Índice usado en EPUB 2 |
| identificador | id | Nombre único de un elemento, usado como destino |
| marcado semántico | semantic markup | Etiquetas que declaran la función del contenido |
| validador | validator | Programa que comprueba el cumplimiento de una especificación |
| expresión regular | regular expression | Patrón de búsqueda |

## Evidencia y criterio de aceptación

El artefacto es un EPUB corregido con tabla de contenido funcional y la lista de cambios en el código.

Lista de verificación:

- El original se conserva sin modificar.
- Cada entrada del índice lleva a su destino en dos lectores.
- Los encabezados reflejan la estructura del libro.
- Navegación y NCX, si hay, coinciden.
- La validación no muestra errores; los avisos están explicados.
- La lista de cambios permite repetirlos.
- Consta la autorización para editar el archivo.

Rúbrica:

- **Insuficiente:** índice parcheado a mano sin causa identificada o sin validación.
- **Suficiente:** índice funcional, archivo válido y cambios registrados.
- **Sólido:** además, causas explicadas, estilos conservados, pruebas en dos lectores y plan para no perder los arreglos.

## Límites

La clase no es un curso de XHTML ni de CSS, ni cubre EPUB de diseño fijo, audio sincronizado ni programación dentro del libro. Los nombres de menús y complementos de Sigil cambian entre versiones; verifícalos. La especificación EPUB también evoluciona: consulta la versión vigente del W3C.

El soporte de estilos y funciones varía entre lectores, y las convenciones de índice, como incluir o no los preliminares, varían entre editoriales.

Un asistente de IA puede explicarte un mensaje de validación o proponer un patrón, pero revisa su efecto en una copia y no subas un libro inédito o ajeno. Declara su uso.

En accesibilidad, encabezados correctos, idioma declarado, texto alternativo y orden lógico son básicos; un índice funcional no basta para declarar un libro accesible. En derechos, edita solo lo que estés autorizado a editar y no retires protecciones anticopia.

### Preguntas frecuentes

**¿Puedo crear un libro desde cero en Sigil?** Sí, aunque escribir un libro largo en él es incómodo. Su punto fuerte es revisar y reparar.

**¿Sirve para archivos de otras plataformas?** Sigil trabaja con EPUB. Otros formatos requieren sus propias herramientas o una conversión, con posibles pérdidas.

**¿Puedo editar en Sigil un EPUB que generé con Pandoc?** Puedes, y es una buena forma de estudiar lo que escribió. Pero si vas a volver a generarlo, lleva el arreglo al origen, a la hoja de estilo o a las opciones de conversión. Sigil te sirve entonces para diagnosticar y el origen para corregir.

**¿Cómo pruebo el libro si solo tengo un aparato?** Usa además una aplicación de lectura de otro proveedor en el ordenador o el teléfono. Dos motores distintos descubren más que uno. Anota cuáles usaste, con su versión y la fecha, para que quien revise sepa hasta dónde llegó la prueba y qué entornos quedaron sin mirar.

**¿Qué hago si no sé la causa de un fallo?** Reduce el libro. En una copia, elimina capítulos hasta dejar el mínimo en el que el problema sigue apareciendo. Con tres archivos es mucho más fácil ver qué está mal que con cuarenta, y si necesitas pedir ayuda podrás describir el caso sin compartir el libro, sustituyendo el texto por frases inventadas.

**¿Cuándo está terminada la reparación?** Cuando el encargo está cumplido, el archivo valida, las entradas del índice llegan a su destino en los lectores que anotaste y lo que no arreglaste consta por escrito. Seguir puliendo sin un criterio de cierre suele acabar introduciendo cambios que nadie pidió ni revisará.

**¿Qué hago si el archivo tiene protección anticopia?** No intentes eliminarla. Pide el archivo sin protección a quien tenga los derechos.

## Fuentes

- W3C, EPUB 3.3. Respalda el paquete, el manifiesto, el orden de lectura y el documento de navegación. (oficial; verificada: https://www.w3.org/TR/epub-33/; consultada el 2026-12-25).
- W3C, HTML, sintaxis XML. Respalda las reglas del marcado XHTML. (oficial; verificada: https://html.spec.whatwg.org/multipage/ , https://www.w3.org/TR/xml/; consultada el 2026-12-25; la sintaxis XML de HTML la define hoy el estándar de WHATWG).
- W3C, especificaciones de CSS. Respalda las hojas de estilo. (oficial; verificada: https://www.w3.org/Style/CSS/; consultada el 2026-12-25).
- Documentación oficial de EPUBCheck. Respalda la validación y sus mensajes. (verificada: https://www.w3.org/publishing/epubcheck/; consultada el 2026-12-25).
- Documentación oficial de Sigil. Respalda paneles, generación de índice y búsqueda. (ficha confirmada: https://sigil-ebook.com/sigil/guide/; consultada el 2026-12-25; contenido no consultado; la página confirma la guía oficial; no se revisó su contenido).
- W3C, EPUB Accessibility 1.1. Respalda los requisitos de accesibilidad de publicaciones digitales. (oficial; verificada: https://www.w3.org/TR/epub-a11y-11/; consultada el 2026-12-25).

## Conexiones y siguiente paso

Se relaciona con EPUB: estructura y paquete y Tabla de contenido, navegación y semántica, del bloque de publicación digital, y con Pandoc y conversión de formatos, que genera muchos de los archivos que acabarás revisando. Prepara HTML/CSS para EPUB.

La siguiente, Calibre, mira el libro digital desde fuera: cómo organizar una colección, editar metadatos y convertir entre formatos, y por qué una conversión automática puede exigir después exactamente la clase de reparación que acabas de aprender.

---

<div align="center">

**[← Clase 24.19](../../24/19/README.md) · [📘 Bloque 24](../../../partes/24-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.21 →](../../24/21/README.md)**

[⏮ Bloque 23](../../../partes/23-autopublicacion-y-plataformas-online.md) · [Bloque 25 ⏭](../../../partes/25-tipografia-diseno-y-produccion-fisica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
