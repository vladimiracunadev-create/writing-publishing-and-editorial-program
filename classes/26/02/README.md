<div align="center">

# 📗 Clase 26.02 — EPUB: estructura y paquete

**Bloque 26 · Digital publishing, EPUB y accesibilidad · clase 2 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 26.01](../../26/01/README.md) · [📘 Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.03 →](../../26/03/README.md)**

[⏮ Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [Bloque 27 ⏭](../../../partes/27-metadatos-identificadores-y-descubribilidad.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md) · [Especialista en accesibilidad editorial](../../../roles/especialista-accesibilidad.md) · [Especialista en metadatos e ONIX](../../../roles/especialista-metadatos-onix.md) · [Archivista y especialista en preservación digital](../../../roles/archivista-preservacion-digital.md)

## Antes de empezar

En Del libro físico al libro digital viste desde fuera que un EPUB describe qué es cada cosa y deja que el programa componga. Ahora vas a abrirlo. Traes de la parte 24 un primer contacto con Sigil y con HTML y CSS para EPUB; no necesitas saber programar, pero sí leer con paciencia unas líneas con etiquetas entre corchetes angulares. Si un nombre te asusta, recuerda que casi todos describen algo que ya conoces: una lista de archivos, un orden, una ficha del libro.

El caso es inventado. Lucía Ferrer, editora, recibe el EPUB de un libro de viajes titulado *Cuadernos del río*, de la autora ficticia Elena Soto. El índice anuncia siete capítulos, pero al pasar las pantallas se salta del tercero al quinto. El archivo del cuarto capítulo existe: alguien lo vio en la carpeta. La pregunta es dónde se perdió.

Vas a producir un archivo llamado `anatomia-epub.md` con un diagrama anotado de un EPUB real: contenedor, manifiesto, spine y navegación, con una frase por pieza que explique qué hace y qué pasaría si faltara. Trabaja siempre sobre una copia del libro.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Abrir un EPUB como archivo comprimido y reconocer sus carpetas y archivos principales.
2. Explicar qué hacen `mimetype`, `container.xml` y el documento del paquete.
3. Leer los metadatos, el manifiesto y el spine y relacionarlos entre sí mediante sus identificadores.
4. Distinguir un documento de contenido, una hoja de estilo y el documento de navegación.
5. Diagnosticar por qué un capítulo no aparece o no se puede alcanzar.
6. Volver a empaquetar un EPUB sin romper las reglas básicas del contenedor.

## Por qué importa

Las herramientas de producción ocultan la estructura, y eso es cómodo hasta que algo falla. Cuando una tienda rechaza un archivo, cuando un capítulo desaparece o cuando la portada no se muestra, quien solo sabe pulsar «exportar» queda sin recursos. Quien sabe qué hay dentro puede localizar la pieza que falta en pocos minutos, o al menos describir el fallo con precisión a quien lo arregla.

También importa para revisar el trabajo ajeno. Una editorial puede encargar la conversión a un proveedor. Abrir el archivo entregado y comprobar que el idioma está declarado, que el orden de lectura es el correcto y que no sobran restos de la maqueta es una forma de recibir el trabajo con criterio.

Y hay una razón de conservación. Un EPUB bien armado es un conjunto de formatos abiertos: texto, estilos e imágenes legibles sin un programa único. Eso facilita reutilizar el contenido años después.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Contenedor | Un comprimido con archivos en lugares acordados | Permite que cualquier programa sepa por dónde empezar |
| Documento del paquete | Ficha, lista de recursos y orden | Es el plano del libro |
| Manifiesto | Declara cada recurso con su tipo | Lo no declarado no forma parte del libro |
| Spine | Ordena los documentos de lectura | Decide qué se lee y en qué secuencia |
| Navegación | Enlaces a las partes del libro | Permite saltar y orientarse |

## La idea, paso a paso

### Un EPUB es un archivo comprimido con reglas

Un **EPUB** es, físicamente, un archivo ZIP cuyo nombre termina en `.epub`. Si haces una copia, cambias la extensión a `.zip` y la descomprimes, verás carpetas y archivos corrientes. No todo ZIP es un EPUB: la especificación pide ciertos archivos en ciertos lugares.

Una estructura típica, que puede variar en los nombres de carpetas, es esta:

```text
mimetype
META-INF/
    container.xml
OEBPS/
    content.opf
    nav.xhtml
    cap01.xhtml
    cap02.xhtml
    estilos/libro.css
    imagenes/portada.jpg
```

Dos cosas son de posición obligada: el archivo `mimetype` en la raíz y la carpeta `META-INF` con `container.xml`. La carpeta que aquí se llama `OEBPS` es una costumbre heredada; puede llamarse de otra manera o no existir, porque el contenedor indica dónde está lo importante.

El archivo `mimetype` contiene solo una línea, `application/epub+zip`, y sirve para identificar el tipo de archivo. En el ZIP debe ir el primero y sin compresión, de modo que un programa pueda reconocerlo leyendo el comienzo del archivo. Esta es la razón de que comprimir la carpeta a mano, con el menú del sistema, a menudo produzca un EPUB que la validación rechaza: el orden y la compresión no quedan como se piden.

### El contenedor señala la puerta de entrada

`container.xml` es muy corto. Su trabajo es decir dónde está el documento del paquete:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<container version="1.0"
    xmlns="urn:oasis:names:tc:opendocument:xmlns:container">
  <rootfiles>
    <rootfile full-path="OEBPS/content.opf"
        media-type="application/oebps-package+xml"/>
  </rootfiles>
</container>
```

El atributo `full-path` es la ruta desde la raíz del comprimido. Si alguien renombra la carpeta y no actualiza esta línea, el programa de lectura no encuentra nada, aunque todos los capítulos estén intactos. Es un buen ejemplo de fallo total con causa diminuta.

En la carpeta `META-INF` pueden aparecer otros archivos, por ejemplo uno relacionado con el cifrado o la ofuscación de fuentes. No los borres sin saber qué hacen.

### El documento del paquete es el plano

El **documento del paquete** suele tener la extensión `.opf`. Es un archivo XML con tres partes principales: metadatos, manifiesto y spine.

XML es un lenguaje de marcas estricto: cada etiqueta que se abre se cierra, los atributos van entre comillas y el documento tiene un solo elemento raíz. Un carácter suelto, como un signo «&» sin codificar en un título, rompe la lectura del archivo entero. Por eso un error tipográfico en los metadatos puede dejar un libro sin abrir.

### Metadatos: la ficha dentro del libro

Los **metadatos** son datos sobre el libro. Este es un ejemplo ficticio y reducido:

```xml
<metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
  <dc:identifier id="pub-id">urn:uuid:00000000-0000-4000-8000-000000000000</dc:identifier>
  <dc:title>Cuadernos del río</dc:title>
  <dc:language>es</dc:language>
  <dc:creator>Elena Soto</dc:creator>
  <meta property="dcterms:modified">2026-12-26T00:00:00Z</meta>
</metadata>
```

La especificación exige un identificador, un título, un idioma y la fecha de última modificación. El elemento raíz del paquete señala, mediante el atributo `unique-identifier`, cuál de los identificadores es el principal. Si ese atributo apunta a un `id` que no existe, el paquete está mal construido.

El **idioma** merece atención. No es un adorno de catálogo: ayuda a la voz sintética a pronunciar y al programa a partir palabras. Un libro en español declarado como inglés puede sonar ininteligible en voz alta.

El identificador del ejemplo es de relleno: en un libro real debe ser propio de la publicación. Un ISBN puede usarse como identificador cuando corresponde; la elección y los demás datos de catálogo se amplían en el bloque de metadatos.

### El manifiesto: todo lo que viaja en el paquete

El **manifiesto** es la lista de recursos. Cada uno se declara con un `item` que lleva tres datos: un `id` único, una ruta `href` relativa al documento del paquete y un `media-type` que dice qué clase de archivo es.

```xml
<manifest>
  <item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>
  <item id="c03" href="cap03.xhtml" media-type="application/xhtml+xml"/>
  <item id="c04" href="cap04.xhtml" media-type="application/xhtml+xml"/>
  <item id="c05" href="cap05.xhtml" media-type="application/xhtml+xml"/>
  <item id="css" href="estilos/libro.css" media-type="text/css"/>
  <item id="portada" href="imagenes/portada.jpg" media-type="image/jpeg" properties="cover-image"/>
</manifest>
```

El atributo `properties` marca funciones especiales. `nav` identifica el documento de navegación y debe haber exactamente uno. `cover-image` señala la imagen de portada. Existen otras, como las que avisan de que un documento contiene SVG, fórmulas MathML o código ejecutable.

Todo recurso que el libro usa debe aparecer aquí. Una imagen presente en la carpeta pero ausente del manifiesto es un error, y algunos programas simplemente no la mostrarán. El caso contrario también falla: un `item` que apunta a un archivo inexistente.

Las rutas distinguen mayúsculas. `Imagenes/Portada.JPG` y `imagenes/portada.jpg` pueden funcionar en tu computadora, cuyo sistema quizá no las distinga, y fallar en otra. La costumbre de usar nombres en minúsculas, sin espacios ni tildes, evita muchos dolores.

### El spine: el orden de lectura

El manifiesto dice qué hay; el **spine** dice en qué orden se lee. Es una lista de referencias a los `id` del manifiesto:

```xml
<spine>
  <itemref idref="c03"/>
  <itemref idref="c05"/>
</spine>
```

Observa el fallo de Lucía. El capítulo cuatro está en la carpeta y en el manifiesto, pero no en el spine. Para el programa de lectura no forma parte de la secuencia, así que al pasar del tres se llega al cinco. Basta añadir `<itemref idref="c04"/>` en su sitio.

Cada `itemref` puede llevar el atributo `linear`. Con `linear="no"` se indica contenido auxiliar, por ejemplo unas soluciones a las que se llega por enlace y que no interrumpen la lectura seguida. Si se omite, el valor es «sí». Debe haber al menos un elemento lineal y todo contenido no lineal tiene que poder alcanzarse de algún modo, con un enlace.

**Contraejemplo.** Cambiar el nombre de los archivos para «ordenarlos» no altera el orden de lectura. Un archivo llamado `cap02.xhtml` puede leerse el último si así lo dice el spine. El nombre ayuda a las personas; el spine manda para el programa.

![Cuatro niveles anidados que van del paquete comprimido al documento del capítulo pasando por el contenedor y el documento del paquete](../../../assets/diagramas/clases/26-02-1.svg)

La figura muestra el camino que sigue un programa: parte del archivo comprimido, lee el contenedor, llega al documento del paquete y, desde él, a los capítulos. La conclusión es que un fallo en un nivel exterior oculta todo lo de dentro. Deja de valer si imaginas una jerarquía de carpetas: los niveles son de dependencia, y los capítulos pueden estar en cualquier carpeta mientras el paquete los señale bien.

### Documentos de contenido en XHTML

Los capítulos son documentos **XHTML**, una forma de HTML que cumple las reglas estrictas de XML. Un capítulo mínimo se parece a esto:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<html xmlns="http://www.w3.org/1999/xhtml" xml:lang="es" lang="es">
  <head>
    <title>Capítulo 4. La barca</title>
    <link rel="stylesheet" type="text/css" href="estilos/libro.css"/>
  </head>
  <body>
    <h1>La barca</h1>
    <p>Salimos antes de que el agua tuviera color.</p>
  </body>
</html>
```

Cada etiqueta dice qué es el contenido: `h1` es un encabezado, `p` un párrafo, `ul` una lista, `blockquote` una cita larga. Un título compuesto como párrafo en negrita grande se ve igual, pero no es un título: no alimenta la navegación ni se anuncia como tal. Es la misma lección de los estilos de párrafo en un procesador de texto.

Dividir el libro en un documento por capítulo facilita el mantenimiento y suele ayudar a los programas a cargar con agilidad. No es obligatorio; es una decisión práctica. Un solo archivo enorme puede volverse lento, y cientos de archivos diminutos complican la revisión.

### Rutas relativas: la fuente silenciosa de enlaces rotos

Casi todas las referencias dentro de un EPUB son **rutas relativas**: se calculan desde el archivo que las contiene y no desde la raíz del paquete. Esta diferencia causa más fallos que cualquier otra.

Imagina que `content.opf` está en `OEBPS` y un capítulo está en `OEBPS/texto/cap04.xhtml`. Desde el paquete, el capítulo se declara como `texto/cap04.xhtml`. Desde el capítulo, la hoja de estilo que está en `OEBPS/estilos/libro.css` se enlaza como `../estilos/libro.css`, donde los dos puntos significan «sube un nivel». La misma imagen se escribe de una manera en el paquete y de otra en el capítulo, y las dos son correctas.

Cuando mueves un archivo de carpeta a mano, cambian todas las rutas que parten de él y todas las que llegan a él. Por eso conviene decidir la organización al principio y no reordenar después, o hacerlo con un editor que actualice las referencias solo. Si un capítulo se ve sin estilo mientras los demás lo tienen, lo primero que se mira es la ruta del `link`.

El nombre de un recurso también forma parte de la ruta. Un espacio, una tilde o una eñe pueden obligar a codificar el carácter dentro de la referencia, y algunas herramientas lo hacen de una manera y otras de otra. Nombrar `cap04.xhtml` y `mapa-rio.png` en lugar de «Capítulo cuatro (final).xhtml» no cuesta nada y ahorra una clase entera de errores.

### Los tres sistemas de identificadores

Dentro del paquete conviven varias cosas que parecen la misma. Vale la pena separarlas.

El atributo `id` de un `item` es un nombre interno del manifiesto. Solo sirve para que otras partes del paquete lo mencionen, como hace el spine con `idref`. No aparece en pantalla y puede ser cualquier nombre válido y único dentro del documento.

El atributo `href` es la ruta al archivo real. Es lo que el programa abre.

El identificador de la publicación, `dc:identifier`, es otra cosa por completo: nombra al libro ante el mundo, para distinguirlo de otras publicaciones en una biblioteca o en un sistema.

También hay `id` dentro de los capítulos, por ejemplo en un encabezado o en una nota, que permiten enlazar un punto concreto con `cap04.xhtml#nota-2`. Lo que va detrás del signo `#` es el fragmento. Si borras o renombras ese `id`, el enlace seguirá abriendo el archivo pero caerá al principio, y ese fallo discreto se escapa con facilidad en una revisión rápida. La especificación exige además que los `id` no se repitan dentro de un mismo documento; una plantilla copiada de un capítulo a otro no es un problema, pero dos notas con el mismo `id` en el mismo archivo sí.

### Qué hace el programa de lectura, en orden

Para diagnosticar, ayuda imaginar lo que ocurre cuando alguien toca la portada en su biblioteca. El programa abre el comprimido, lee el contenedor y localiza el paquete. De los metadatos toma el título, el autor y el idioma. Recorre el manifiesto para saber qué recursos existen. Toma el spine y prepara la secuencia. Lee el documento de navegación para construir su menú. Por último, al mostrar un capítulo, abre el XHTML, aplica las hojas de estilo y carga las imágenes que ese documento pide, combinando todo con los ajustes del lector.

Cada paso depende del anterior, pero no de todos en la misma medida. Un error en el contenedor impide abrir el libro. Un error en el menú deja el libro legible y sin índice útil. Una imagen mal referenciada deja un hueco en una página. Saber en qué paso ocurre tu síntoma reduce el campo de búsqueda.

Los programas difieren en su tolerancia. Algunos muestran un libro con errores de construcción y otros lo rechazan. Que tu aplicación lo abra no prueba que esté bien hecho, solo que esa aplicación lo perdona.

### Archivos de otros formatos y alternativas

La especificación define un grupo de formatos que los programas de lectura deben manejar, llamados **tipos de medios básicos**: entre las imágenes, los habituales son JPEG, PNG, GIF, SVG y, en las versiones recientes, algunos más; también hay reglas para audio, fuentes y hojas de estilo. Cuando se usa un recurso fuera de ese grupo, hay que ofrecer una alternativa, porque no se puede contar con que todos los programas lo abran.

El caso práctico es sencillo: una autora entrega un diagrama en un formato de su programa de dibujo. No se pega tal cual en el libro. Se exporta a PNG o a SVG, se declara en el manifiesto y se comprueba en un lector. La clase Imágenes, fuentes y multimedia en EPUB trata los formatos con detalle.

### Restos que viajan sin que nadie los pida

Los programas de conversión suelen dejar cosas. Puedes encontrar estilos con nombres generados automáticamente, documentos vacíos, imágenes duplicadas, marcadores de posición en los metadatos como «Sin título» o el nombre de usuario de una computadora en el campo de autor. Nada de esto rompe necesariamente el libro, pero sí afecta a lo que ve el público y a lo que pesa el archivo.

Revisar los metadatos antes de publicar es una comprobación de dos minutos con consecuencias grandes. Un autor equivocado se copia a las bibliotecas y a las aplicaciones, y corregirlo después obliga a distribuir un archivo nuevo. También conviene mirar el texto de los documentos por si arrastran comentarios del corrector o notas internas, que pueden estar ocultos en pantalla pero presentes en el código.

### Qué cambia y qué no al actualizar un libro

Si publicas una corrección, el identificador de la obra suele mantenerse y la fecha de modificación cambia. Así un sistema puede reconocer que es el mismo libro en una versión posterior. Cómo trata cada plataforma esa actualización depende de sus reglas, que conviene consultar en su documentación vigente; no asumas que quien ya compró el libro recibirá el cambio.

Lleva tu propio registro aparte: qué se corrigió, en qué fecha y con qué versión del archivo. El paquete guarda una fecha, no la historia.

### Marcar el papel de cada parte

Las etiquetas de HTML dicen qué es cada bloque en general, pero no distinguen un prólogo de un capítulo ni una nota de un párrafo cualquiera. Para eso existe el atributo `epub:type`, que añade un significado propio del libro, y en la web se usan además los roles de la iniciativa de accesibilidad para publicaciones digitales. Un capítulo puede marcarse como `chapter`, una nota como `footnote` y su llamada como `noteref`.

La utilidad es doble. El programa de lectura puede tratar de forma especial lo que reconoce, por ejemplo abriendo la nota en una ventana pequeña, y las tecnologías de apoyo pueden anunciarlo si el marcado adecuado está presente. El límite es que el reconocimiento varía entre programas: marca el significado porque es verdadero, no porque esperes un efecto visual concreto. La clase Estructura semántica y orden de lectura vuelve sobre ello.

Un contraejemplo ayuda a fijar la idea. Marcar como nota todo párrafo pequeño, para que «salga emergente», falsea la estructura: un lector con voz sintética recibe como notas cosas que no lo son y deja de poder confiar en la marca.

### Las hojas de estilo

La **hoja de estilo** (CSS) contiene las reglas de apariencia: márgenes, sangrías, tamaños relativos. Va separada del contenido y se enlaza desde cada documento. Si la borras, el libro sigue teniendo su texto y su estructura; se ve con el aspecto por defecto del programa. Esta es una buena prueba de calidad: un libro cuyo sentido se derrumba al quitar el estilo tiene la estructura en el sitio equivocado. La clase CSS para ebooks y compatibilidad en lectores la desarrolla.

### El documento de navegación

El **documento de navegación** es un XHTML especial que contiene la tabla de contenido mediante un elemento `nav` marcado como `toc`, y opcionalmente una lista de páginas y unos puntos de referencia llamados *landmarks*. Es obligatorio en EPUB 3.

```xml
<nav epub:type="toc">
  <h1>Contenido</h1>
  <ol>
    <li><a href="cap03.xhtml">El embarcadero</a></li>
    <li><a href="cap04.xhtml">La barca</a></li>
  </ol>
</nav>
```

Fíjate en que la navegación y el spine son cosas distintas. La primera ofrece saltos; el segundo ordena la lectura. Un capítulo puede estar en el índice y faltar en el spine, lo cual es un error porque los documentos enlazados desde la navegación deben figurar en él. Puede estar en el spine y faltar en el índice: se leerá, pero nadie podrá saltar directamente. La clase Navegación, tabla de contenido y landmarks se dedica a esto.

En muchos archivos verás además un fichero `toc.ncx`. Es la navegación de la versión anterior del formato, EPUB 2, que algunas cadenas de producción conservan por compatibilidad. No sustituye al documento de navegación de EPUB 3.

### Las versiones del formato

La especificación evoluciona. A la fecha de esta clase, EPUB 3.3 es Recomendación del W3C y la versión 3.4 figura como Recomendación Candidata, es decir, en una fase previa. Ambas pertenecen a la familia EPUB 3, y el atributo `version` del paquete se escribe `3.0`. No confundas ese número con la edición de la especificación. Consulta el estado vigente antes de afirmar qué versión cumple un libro.

### Diagnóstico: seguir la cadena

Ante un fallo, no abras archivos al azar. Sigue la cadena en el orden en que la sigue el programa.

![Secuencia de diagnóstico en cinco pasos: comprobar que el archivo existe, está en el manifiesto, en el spine, enlazado en la navegación y sin errores](../../../assets/diagramas/clases/26-02-2.svg)

El flujo ordena las preguntas de lo más básico a lo más fino. La conclusión es que un capítulo ausente casi siempre se explica por uno de estos eslabones. Deja de valer cuando el problema está en el propio programa de lectura o en el estilo: un bloque oculto por una regla CSS está en todas partes y aun así no se ve. Si la cadena está completa, prueba en otro lector y desactiva estilos.

### Volver a empaquetar

Después de editar a mano hay que reconstruir el comprimido respetando que `mimetype` vaya primero y sin compresión. Desde una terminal con la herramienta `zip`, dentro de la carpeta del libro, se hace en dos pasos:

```bash
zip -X0 ../libro-corregido.epub mimetype
zip -rX9 ../libro-corregido.epub . -x mimetype
```

La primera orden crea el archivo con `mimetype` sin comprimir; la segunda añade el resto. Si prefieres no usar la terminal, un editor de EPUB como Sigil empaqueta por ti y mantiene las listas sincronizadas. Sea cual sea el camino, valida el resultado.

**Límite.** Si el libro está protegido con gestión de derechos, no podrás ni deberás abrirlo para modificarlo. Trabaja con tus propios archivos o con obras cuya licencia permita la manipulación.

## Ejemplo guiado

Lucía diagnostica *Cuadernos del río*. Todos los datos son ficticios.

**Paso 1.** Copia el archivo, cambia la extensión de la copia y la descomprime. Encuentra `OEBPS/cap04.xhtml`. El archivo existe y tiene contenido.

**Paso 2.** Abre `container.xml`, que apunta a `OEBPS/content.opf`. Correcto.

**Paso 3.** En el manifiesto busca la ruta `cap04.xhtml` y la encuentra con `id="c04"`.

**Paso 4.** En el spine lee:

```xml
<itemref idref="c03"/>
<itemref idref="c05"/>
<itemref idref="c06"/>
```

Falta `c04`. Aquí está la causa.

**Paso 5.** Antes de corregir se pregunta cómo ocurrió. El proveedor había marcado el capítulo como borrador y lo sacó de la secuencia. Lucía confirma con la autora que la versión del archivo es la definitiva. Corregir sin preguntar habría podido publicar un texto no aprobado.

Antes:

```xml
<itemref idref="c03"/>
<itemref idref="c05"/>
```

Después:

```xml
<itemref idref="c03"/>
<itemref idref="c04"/>
<itemref idref="c05"/>
```

**Paso 6.** Actualiza `dcterms:modified`, reempaqueta, valida y recorre el libro desde el capítulo tres hasta el cinco. Comprueba además que el índice llevaba al cuarto y que la nota que había en él devuelve al lugar de origen. En su registro anota: síntoma, causa, cambio, quién confirmó el texto y resultado de la validación.

La lección del caso es doble. El arreglo técnico era una línea; la parte delicada fue saber si debía hacerse.

### Segundo caso: el libro que abre sin portada

El mismo libro llega a la biblioteca de una aplicación con un rectángulo gris. La imagen existe en `OEBPS/imagenes/portada.jpg` y se ve en la primera página. Lucía razona así: la portada de la primera página es un documento de contenido que muestra una imagen; la miniatura de la biblioteca la toma, en general, del recurso que el paquete señala como portada. Son dos cosas distintas.

Abre el manifiesto y encuentra:

```xml
<item id="portada" href="imagenes/portada.jpg" media-type="image/jpeg"/>
```

Falta `properties="cover-image"`. Lo añade, actualiza la fecha de modificación, reempaqueta y valida. Antes de dar el arreglo por bueno borra el libro de la aplicación y lo vuelve a añadir, porque algunas guardan la miniatura anterior y el cambio parece no haber surtido efecto.

Conclusión del caso: el síntoma «no hay portada» tenía su causa en una propiedad que no se ve en ninguna página. Si hubiera cambiado la imagen o el estilo, habría trabajado mucho sin resolver nada. También queda un límite: algunas plataformas piden la portada de la tienda como archivo aparte y no usan la del paquete. Esa es una política de cada una que hay que comprobar.

## Práctica

**Materiales.** Un EPUB propio o de libre uso y sin protección, un descompresor, un editor de texto que muestre el código, un lector de EPUB y, si la tienes instalada, EPUBCheck. Tiempo estimado: dos horas.

1. (10 minutos) Haz una copia y guárdala como `original.epub`. Trabaja solo sobre otra.
2. (20 minutos) Descomprime y dibuja el árbol de carpetas tal como está.
3. (20 minutos) Localiza `container.xml` y copia la ruta del documento del paquete.
4. (30 minutos) En el paquete, anota los metadatos obligatorios, cuenta los elementos del manifiesto y del spine y explica cualquier diferencia entre ambos números.
5. (20 minutos) Abre el documento de navegación y comprueba que cada enlace apunta a un archivo declarado.
6. (20 minutos) Provoca un fallo controlado: quita un `itemref`, reempaqueta, abre el libro y describe el síntoma. Restaura y vuelve a comprobar.

**Entregables.** `anatomia-epub.md` con el diagrama anotado, el árbol, la tabla de correspondencias entre `id` y archivo y el relato del fallo provocado. Incluye nombre y versión de las herramientas y la fecha.

## Ejercicios

**1. Nombrar piezas.** Ante una lista de archivos (`mimetype`, `container.xml`, `paquete.opf`, `nav.xhtml`, `cap1.xhtml`, `libro.css`), escribe en una frase qué hace cada uno. *Criterio de aceptación:* cada frase dice qué pasaría si faltara. *Pista:* piensa a quién deja de poder encontrar el programa.

**2. Cruzar listas.** Tienes un manifiesto con cinco documentos y un spine con cuatro. Indica qué preguntas harías antes de decidir si es un error. *Criterio de aceptación:* consideras el caso del documento de navegación y el del contenido auxiliar. *Solución comentada:* no todo documento declarado tiene que estar en la secuencia; sí debe poder alcanzarse si el lector lo necesita, y lo enlazado desde la navegación debe figurar en el spine.

**3. Encontrar el error de sintaxis.** Escribe `<dc:title>Pan & sal</dc:title>` y explica por qué el paquete no se lee. *Criterio de aceptación:* propones la codificación correcta del signo. *Pista:* en XML ese carácter inicia una referencia.

**4. Diagnosticar la portada.** La portada no aparece en la biblioteca de una aplicación. Lista tres causas posibles. *Criterio de aceptación:* al menos dos son comprobables en el paquete. *Pista:* declaración en el manifiesto, propiedad especial, ruta y formato de la imagen.

**5. Recibir un encargo.** Redacta una lista de seis comprobaciones para aceptar un EPUB entregado por un proveedor. *Criterio de aceptación:* cada una tiene un resultado observable. *Solución comentada:* idioma declarado, identificador, orden de lectura, enlaces, recursos declarados sin sobrantes y validación con informe.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| La tienda rechaza un archivo que abre bien | ZIP hecho a mano, `mimetype` comprimido o desordenado | Reempaquetar con el orden correcto y validar |
| Falta un capítulo al pasar páginas | No está en el spine | Añadir el `itemref` en su posición |
| Imagen rota en unos equipos | Mayúsculas distintas en ruta y nombre | Unificar nombres en minúsculas |
| El libro no abre tras editar | XML mal formado | Revisar cierres, comillas y el signo «&» |
| Voz sintética con pronunciación extraña | Idioma mal declarado | Corregir en el paquete y en los documentos |
| Aparecen restos de borradores | Archivos no usados dentro del paquete | Eliminarlos con sus declaraciones |

El error más traicionero es el ZIP hecho con el menú del sistema, porque el libro se abre en muchos lectores tolerantes y la falta no se nota hasta que otro lo rechaza. El segundo es «arreglar» sin preguntar: una pieza fuera del spine puede estar fuera a propósito.

## Autoevaluación

**1. ¿Qué hace `container.xml`?**

<details><summary>Respuesta</summary>

Indica dónde está el documento del paquete. Es la puerta de entrada: sin él, o con una ruta equivocada, el programa no sabe por dónde empezar.

</details>

**2. ¿En qué se diferencian manifiesto y spine?**

<details><summary>Respuesta</summary>

El manifiesto declara todos los recursos del libro. El spine toma algunos, los documentos de lectura, y fija su orden mediante sus identificadores.

</details>

**3. Un capítulo está en la carpeta pero no en el manifiesto. ¿Qué ocurre?**

<details><summary>Respuesta</summary>

No forma parte declarada de la publicación. No puede ir en el spine y el libro tiene un error de construcción, aunque algún programa lo tolere.

</details>

**4. ¿Qué metadatos exige la especificación como mínimo?**

<details><summary>Respuesta</summary>

Identificador, título, idioma y la fecha de última modificación. Uno de los identificadores se señala como principal desde el elemento raíz del paquete.

</details>

**5. ¿Renombrar los archivos cambia el orden de lectura?**

<details><summary>Respuesta</summary>

No. El orden lo fija el spine. Renombrar sin actualizar las referencias solo rompe enlaces.

</details>

**6. ¿Para qué sirve `linear="no"`?**

<details><summary>Respuesta</summary>

Para marcar contenido auxiliar que no se lee en la secuencia principal, como soluciones o notas aparte. Debe seguir siendo alcanzable.

</details>

**7. ¿Qué diferencia hay entre `toc.ncx` y el documento de navegación?**

<details><summary>Respuesta</summary>

El primero es la navegación propia de EPUB 2, conservada a veces por compatibilidad. EPUB 3 exige el documento de navegación en XHTML.

</details>

**8. Antes de añadir al spine un capítulo que falta, ¿qué compruebas?**

<details><summary>Respuesta</summary>

Que su ausencia no sea intencionada, que la versión del archivo sea la aprobada y que su posición sea la correcta. Después se valida y se recorre el libro.

</details>

**9. El libro abre sin índice en la aplicación, pero los capítulos se leen. ¿Dónde miras?**

<details><summary>Respuesta</summary>

En el documento de navegación: que esté declarado en el manifiesto con la propiedad que lo identifica, que tenga el elemento de navegación de tipo tabla de contenido y que sea XML bien formado. El spine parece estar funcionando, porque los capítulos se leen en orden.

</details>

**10. ¿Por qué un enlace puede abrir el archivo correcto y aun así fallar?**

<details><summary>Respuesta</summary>

Porque el fragmento que sigue al signo de almohadilla apunta a un identificador que ya no existe o cambió. El programa abre el documento y cae al principio en lugar del punto buscado.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Contenedor | container | Comprimido y archivos fijos que envuelven una publicación EPUB. |
| Documento del paquete | package document | Archivo XML con metadatos, manifiesto y orden de lectura. |
| Manifiesto | manifest | Lista de todos los recursos de la publicación y su tipo. |
| Spine | spine | Secuencia de documentos que define el orden de lectura. |
| Documento de contenido | content document | XHTML o SVG con el contenido que se lee. |
| Documento de navegación | navigation document | XHTML que ofrece la tabla de contenido y otras listas de enlaces. |
| Tipo de medio | media type | Etiqueta que identifica la clase de un archivo, como texto CSS o imagen JPEG. |
| XML bien formado | well-formed XML | Documento que respeta las reglas de cierre, anidación y comillas. |

## Evidencia y criterio de aceptación

El artefacto es `anatomia-epub.md`, con el diagrama anotado de un EPUB real.

Lista de verificación:

- Aparecen contenedor, documento del paquete, manifiesto, spine y navegación.
- Cada pieza tiene función y consecuencia si falta.
- La tabla cruza identificadores y archivos sin contradicciones.
- El fallo provocado está descrito con síntoma, causa y reparación.
- Constan herramientas, versiones y fecha.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Enumera archivos sin explicar cómo se relacionan. |
| Suficiente | Sigue la cadena del contenedor al capítulo y diagnostica un fallo. |
| Sólido | Además distingue errores de decisiones intencionadas y deja un registro que otra persona puede repetir. |

## Límites

La clase recorre la estructura común y no la especificación completa. No trata a fondo los recursos alternativos, la sincronización de audio, el código ejecutable ni el cifrado. Los nombres de carpetas y las plantillas varían entre herramientas; lo que se mantiene es el papel de cada pieza.

No es necesario escribir un EPUB a mano para producir libros. Sí conviene saber leerlo para revisar. Si empleas un asistente de inteligencia artificial para interpretar un fragmento, contrasta su explicación con la especificación y con la validación, y no le envíes textos inéditos sin permiso de quien tiene los derechos.

Sobre derechos y ética: abrir un archivo para aprender de tu propia publicación es distinto de desproteger o copiar la de otra persona. La legalidad de eludir protecciones depende de la ley aplicable; esto no es asesoría legal. Sobre accesibilidad: una estructura correcta es condición necesaria, no suficiente.

### ¿Conviene guardar la carpeta descomprimida?

Puede servir como área de trabajo, pero decide cuál es la versión que manda: la carpeta o el archivo que distribuyes. Si corriges en una y publicas la otra, los cambios se pierden. Lo habitual es conservar la fuente del texto en un solo sitio, generar desde ella y anotar cualquier retoque hecho a mano sobre el paquete, para repetirlo en la siguiente exportación.

### ¿Necesito la carpeta `OEBPS`?

No. Es una convención. Lo que cuenta es que `container.xml` señale el paquete y que las rutas del paquete sean coherentes con la disposición real.

### ¿Puedo usar un programa para no tocar el código?

Sí, y suele ser lo más seguro. Entender la estructura te permite revisar lo que el programa hizo y detectar cuando deja restos o marca mal un encabezado.

## Fuentes

- W3C, EPUB 3.3, Recomendación. Qué respalda: la estructura del contenedor, `mimetype`, `container.xml`, los metadatos obligatorios, el manifiesto, el spine y el documento de navegación (oficial, consultada el 2026-12-26).
- W3C, EPUB 3.4, borrador de Recomendación Candidata. Qué respalda: que existe una versión posterior en fase previa a Recomendación (oficial, consultada el 2026-12-26).
- W3C, documentación y repositorio de EPUBCheck. Qué respalda: la herramienta de validación (oficial, consultada el 2026-12-26).
- W3C, Extensible Markup Language (XML) 1.0. Qué respalda: la noción de documento bien formado (sugerida, no consultada en esta versión).
- Documentación del editor Sigil. Qué respalda: la edición de la estructura de un EPUB desde un programa (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Esta clase abre por dentro lo que en Del libro físico al libro digital viste desde fuera y da sentido técnico a lo que hiciste en Sigil. El documento de navegación reaparece en Navegación, tabla de contenido y landmarks y la comprobación sistemática en Validación con EPUBCheck. Antes, en EPUB reflowable y fixed layout, decidirás si el contenido de esos documentos debe fluir o quedar fijado en la página.

---

<div align="center">

**[← Clase 26.01](../../26/01/README.md) · [📘 Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.03 →](../../26/03/README.md)**

[⏮ Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [Bloque 27 ⏭](../../../partes/27-metadatos-identificadores-y-descubribilidad.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
