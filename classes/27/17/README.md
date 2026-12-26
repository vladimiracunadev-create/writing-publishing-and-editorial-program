<div align="center">

# 📗 Clase 27.17 — Metadatos en EPUB y PDF

**Bloque 27 · Metadatos, identificadores y descubribilidad · clase 17 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 27.16](../../27/16/README.md) · [📘 Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 27.18 →](../../27/18/README.md)**

[⏮ Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [Bloque 28 ⏭](../../../partes/28-publicacion-cientifica-y-editorial-academica.md)

</div>

---

**Roles que más usan esta parte:** [Redactor/a y copywriter](../../../roles/redactor-copywriter.md) · [Indexador/a y documentalista](../../../roles/indexador-documentalista.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md) · [Especialista en metadatos e ONIX](../../../roles/especialista-metadatos-onix.md) · [Bibliotecario/a y catalogador/a](../../../roles/bibliotecario-catalogador.md)

## Antes de empezar

Sabes qué es un EPUB por el bloque de publicación digital, y en este bloque has visto Dublin Core, ONIX y los metadatos de accesibilidad y de derechos. Hasta aquí la mayoría de los datos vivían fuera del libro: en fichas, formularios y catálogos. Ahora miras los que viajan dentro del archivo.

El caso es inventado. Claudia Márquez publica un manual de encuadernación artesanal en EPUB y en PDF. Todo parece en orden hasta que un lector le envía una captura: en su biblioteca digital el libro se llama «maquetacion_final_revisada2», el autor es «Usuario» y el idioma aparece como inglés. La tienda, en cambio, muestra los datos correctos. Claudia no sabía que había dos juegos de datos.

Vas a producir una copia corregida de un EPUB y de un PDF, con sus metadatos internos comprobados en un visor, y un registro `metadatos-internos.md` que anote qué había, qué pusiste y cómo lo verificaste.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Distinguir metadatos internos de externos y predecir quién lee cada uno.
2. Localizar el documento de paquete de un EPUB y leer sus elementos obligatorios.
3. Leer las propiedades de un PDF y reconocer valores heredados del proceso de producción.
4. Corregir los datos en la fuente y regenerar sin romper el archivo.
5. Comprobar el resultado con un validador y con al menos un visor.
6. Detectar contradicciones entre lo que dice el archivo y lo que dice la ficha comercial.

No necesitas programar. Sí necesitas paciencia para abrir un archivo de texto con etiquetas y leerlo despacio.

## Por qué importa

El archivo sobrevive a la tienda. Alguien lo descarga, lo guarda, lo copia a otro dispositivo, lo abre en un programa de biblioteca personal, lo sube a una plataforma de una institución. En todos esos sitios, la ficha de la tienda no viaja: viajan los datos de dentro.

Además, algunos sistemas leen esos datos para rellenar los suyos. Si el archivo dice que el título es «prueba3», eso puede acabar siendo el título en otro catálogo. Y los datos internos pueden revelar cosas que no querías contar, como el nombre de usuario de un ordenador o la ruta de una carpeta.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Paquete EPUB | Un documento declara metadatos y contenido | Es lo que leen los sistemas de lectura |
| Elementos obligatorios | Identificador, título, idioma y fecha de modificación | Sin ellos el archivo no es conforme |
| Propiedades del PDF | Diccionario de información y XMP | Pueden diferir entre sí |
| Fuente de producción | El programa exporta lo que tiene configurado | Allí nacen los errores repetidos |
| Verificación | Validar y abrir en un visor | Distingue lo escrito de lo mostrado |

## La idea, paso a paso

### Dentro y fuera

![Comparación entre los metadatos internos que viajan con el archivo y los externos que viven en catálogos y tiendas](../../../assets/diagramas/clases/27-17-3.svg)

La comparación separa lo que viaja con el archivo de lo que vive en los sistemas comerciales y bibliotecarios. Sostiene que cambiar uno no cambia el otro: corregir el título en la tienda no toca el archivo ya descargado, y corregir el archivo no actualiza la tienda hasta que se vuelve a subir. No vale como regla sin excepciones, porque algunas plataformas modifican el archivo al recibirlo, añadiendo o sustituyendo datos, y entonces lo que entregan no es exactamente lo que enviaste.

La consecuencia práctica es que hay que comprobar los dos, y también el archivo que recibe el comprador cuando sea posible.

### Qué es un EPUB por dentro

Un **EPUB** es un archivo comprimido, del mismo tipo que un ZIP, con una estructura fijada por la especificación. Si haces una copia y la abres como comprimido, verás carpetas y archivos de texto: los capítulos en XHTML, las hojas de estilo, las imágenes y unos archivos de control.

Uno de ellos, el **contenedor**, indica dónde está el **documento de paquete**, habitualmente un archivo con extensión `.opf`. Ese documento tiene tres partes principales: los metadatos, el **manifiesto**, que enumera los recursos, y el **lomo**, o `spine`, que fija el orden de lectura. La especificación vigente consultada es EPUB 3.3, recomendación del W3C de enero de 2026.

![Cuatro capas anidadas: el archivo comprimido, el contenedor, el documento de paquete y los elementos de metadatos](../../../assets/diagramas/clases/27-17-1.svg)

Las capas muestran cómo se llega desde el archivo que ves hasta el dato concreto. Sostiene que leer los metadatos de un EPUB no exige ningún programa especial, solo abrir en orden. Deja de valer para archivos protegidos con DRM, que pueden no dejarte acceder al contenido, y para formatos propios de algunas plataformas que no son EPUB aunque procedan de uno.

### Los elementos obligatorios

La especificación exige en el documento de paquete al menos un **identificador**, un **título** y un **idioma**, expresados con los elementos `dc:identifier`, `dc:title` y `dc:language`, que proceden de Dublin Core, y además una fecha de **última modificación** con la propiedad `dcterms:modified`. Un fragmento ilustrativo del caso ficticio:

```xml
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="pub-id">
  <metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
    <dc:identifier id="pub-id">urn:isbn:9789569990021</dc:identifier>
    <dc:title>Encuadernar en casa</dc:title>
    <dc:language>es</dc:language>
    <meta property="dcterms:modified">2027-02-10T09:30:00Z</meta>
    <dc:creator>Claudia Márquez</dc:creator>
    <dc:publisher>Márquez Ediciones</dc:publisher>
  </metadata>
</package>
```

El fragmento está recortado y el ISBN es ficticio. Un paquete real incluye además el manifiesto y el orden de lectura.

Observa el atributo `unique-identifier` del elemento raíz: apunta, por su `id`, al identificador principal del paquete. Si hay varios identificadores, ese atributo dice cuál manda.

### El identificador del paquete

El identificador puede ser un ISBN escrito como URN, un identificador aleatorio de tipo UUID u otro. Lo importante es que sea estable para esa publicación. Algunos programas generan uno nuevo en cada exportación, de modo que un sistema de lectura puede tratar la versión corregida como otro libro y perder las anotaciones del lector.

**Decisión.** Si usas el ISBN, recuerda que cada formato tiene el suyo: el del EPUB no es el de la tapa blanda. Si una plataforma te asignó su propio código, no lo metas en el paquete como si fuera un ISBN. Si no tienes ISBN, un UUID fijo, que copies siempre igual, es una buena solución.

**Contraejemplo.** Claudia copió la plantilla de su libro anterior y el paquete conservaba el ISBN antiguo. El archivo era válido. Era el identificador de otro libro.

### La fecha de modificación

La fecha `dcterms:modified` indica cuándo se modificó por última vez el paquete, en un formato con fecha y hora en tiempo universal, como el del ejemplo. Ayuda a distinguir versiones. No es la fecha de publicación, que puede expresarse con `dc:date`. Si corriges una errata, actualiza la fecha de modificación y conserva la de publicación de la edición.

Muchos programas la escriben solos. Comprueba que lo hagan: una herramienta que no la cambia deja dos archivos distintos indistinguibles por sus metadatos.

### Título, autoría e idioma

El **título** interno debe coincidir con el de la portada y la ficha. Si hay subtítulo, el programa puede ponerlo en un segundo elemento de título con una propiedad que indique su tipo, o unirlo al principal; prueba cómo lo muestra cada lector, porque no todos tratan igual varios títulos.

La **autoría** va en `dc:creator`. Cada persona en su elemento, en el orden que corresponda. La especificación permite añadir la función de cada uno y una forma para ordenar, con apellidos delante. Sin esa forma, algunos programas ordenan a «Claudia Márquez» por la C.

El **idioma** se expresa con una etiqueta normalizada como `es` o `es-MX`. No es un detalle: la usan los lectores de pantalla para elegir la voz. Un libro en español marcado como `en` se escucha leído con pronunciación inglesa. Además del paquete, los documentos de contenido llevan su propio atributo de idioma, y los fragmentos en otra lengua conviene marcarlos.

### Descripción, materia, derechos y cubierta

Puedes incluir `dc:description`, `dc:subject` y `dc:rights`. Úsalos con datos estables: una descripción que no mencione precios ni promociones, materias que describan el libro, un aviso de derechos que coincida con los créditos. Lo que cambia a menudo no debería ir dentro del archivo, porque actualizarlo obliga a volver a distribuirlo.

La **imagen de cubierta** se señala en el manifiesto con una propiedad específica. Si no está marcada, el lector puede mostrar una página en blanco o la primera imagen que encuentre. Los metadatos de accesibilidad que viste en la clase anterior también van aquí, en el mismo bloque de metadatos.

### El PDF tiene dos lugares

Un PDF puede guardar metadatos en el **diccionario de información** del documento, con campos como título, autor, asunto, palabras clave, creador y fechas, y en un bloque **XMP**, un conjunto de metadatos en XML incrustado en el archivo. Las versiones recientes de la norma PDF favorecen XMP y dan por obsoleta buena parte del diccionario, pero muchos programas siguen leyendo el antiguo.

El problema aparece cuando no dicen lo mismo. Editas el título en un programa que solo actualiza uno de los dos, y según quién lo abra verá un valor u otro. Por eso la comprobación debe mirar ambos, o usar una herramienta que muestre todo, y la corrección debe escribirse en los dos.

Hay además una preferencia de visualización que indica si la barra de la ventana muestra el título del documento o el nombre del archivo. La accesibilidad pide lo primero. Puedes rellenar el título correctamente y seguir viendo el nombre del archivo en la pestaña si no activas esa opción al exportar.

### De dónde salen los errores del PDF

El PDF hereda datos de la cadena que lo fabricó. El procesador de textos usa como autor el nombre de la cuenta del ordenador. El título puede ser el de la primera línea de la plantilla o el nombre del archivo. El asunto puede conservar el de un documento reciclado. El programa de maquetación escribe su nombre como aplicación creadora.

El remedio está en la **fuente**: rellena las propiedades del documento en el programa que exporta, y revisa las opciones de exportación. Si corriges solo el PDF final, la próxima exportación reproducirá el error.

### Privacidad: lo que el archivo cuenta sin que lo pidas

Antes de distribuir, mira todo lo que hay dentro. Pueden quedar nombres de usuario, rutas de carpetas, comentarios de revisión, datos de ubicación en las fotografías, capas ocultas o historial. Algunas cosas son metadatos y otras contenido escondido, pero ambas salen con el archivo.

Elimina lo que no aporta al lector. Conserva lo que identifica la obra y declara sus derechos. Si borras metadatos con una herramienta, comprueba después que no hayas borrado también el título, el idioma o la información de accesibilidad.

### Herramientas y sus límites

Para leer un EPUB basta abrir una copia como comprimido y un editor de texto. Para validarlo existe **EPUBCheck**, el comprobador oficial de conformidad, que informa de elementos ausentes o mal formados. Para un PDF, el propio visor suele mostrar las propiedades principales; hay programas de línea de órdenes como `pdfinfo` o ExifTool que enseñan más.

Ninguno sabe si el dato es cierto. EPUBCheck aprueba un paquete con el ISBN de otro libro. La validación descarta errores de forma; la exactitud la compruebas tú.

Cuidado al editar a mano dentro del comprimido: la especificación tiene requisitos sobre cómo se empaqueta, entre ellos el primer archivo del contenedor. Comprimir de nuevo con un programa cualquiera puede producir un EPUB inválido. Cuando puedas, corrige en el programa de origen o en un editor pensado para EPUB y vuelve a validar.

### Lo que hacen los lectores

Cada aplicación de lectura decide qué metadatos muestra, cuáles ignora y cuáles sustituye. Algunas permiten que el usuario los cambie en su biblioteca personal, sin modificar el archivo. Otras guardan en caché los datos de la primera apertura, así que tras una corrección parece que nada cambió hasta que se elimina y se vuelve a añadir.

Por eso la verificación debe hacerse importando el archivo nuevo en un entorno limpio, idealmente en dos aplicaciones distintas, y anotando cuáles fueron.

### Coherencia con la ficha externa

Construye una tabla con cuatro columnas: campo, valor en la ficha maestra, valor en el EPUB, valor en el PDF. Título, autoría, idioma, editorial, identificador, derechos y materia. Lo que difiera debe tener explicación, como que cada formato tiene su ISBN. Lo que difiera sin explicación es un error.

El mapeo entre Dublin Core y ONIX que viste sirve aquí: te dice qué campo comparar con cuál y qué no tiene equivalencia dentro del archivo, como el precio, que nunca debería buscarse ahí.

### Plantillas y exportaciones en serie

El error de un libro suele ser el error de la plantilla. Si tu plantilla de maquetación trae un título de ejemplo, un autor genérico o un idioma fijo, cada libro nuevo los heredará hasta que alguien lo note. Revisa la plantilla y deja esos campos vacíos o con un texto que salte a la vista, como «RELLENAR TÍTULO», y añade al proceso de cierre una comprobación que impida publicar mientras aparezca.

Si generas los archivos a partir de un texto marcado con alguna herramienta de conversión, los metadatos suelen declararse en una cabecera o en un archivo aparte. Haz que esa cabecera se rellene desde la ficha maestra y no a mano. Así el dato tiene un solo origen y cada exportación lo repite igual. La clase Gestión de metadatos a escala desarrolla esta idea.

Conserva además cada versión distribuida con su fecha y una nota de qué cambió. Cuando un lector informe de un problema, podrás saber qué archivo tiene mirando su fecha de modificación.

### El procedimiento para corregir sin romper

![Secuencia de cinco pasos para corregir metadatos internos: copiar, leer, corregir en la fuente, regenerar y comprobar](../../../assets/diagramas/clases/27-17-2.svg)

La secuencia ordena el trabajo en cinco pasos, y el orden importa. Se ve que leer precede a corregir, para tener constancia de lo que había, y que validar no es el último paso: después todavía se mira con un visor. Sostiene que la mayoría de los disgustos vienen de saltarse el primero o el último. Deja de valer cuando no conservas la fuente, por ejemplo con un libro antiguo del que solo queda el EPUB final; entonces tendrás que editar el paquete con una herramienta adecuada, extremar la validación y anotar que la próxima edición deberá partir de una fuente reconstruida.

El paso de copiar parece obvio y se omite con frecuencia. Nombra la copia con la fecha y conserva también la versión que está distribuyéndose. Si algo sale mal, podrás volver atrás y responder a quien tenga aquel archivo.

### Refinar los elementos en EPUB 3

Los elementos básicos dicen poco sobre el papel de cada dato. EPUB 3 permite añadir información con elementos `meta` que **refinan** otro, señalándolo por su identificador. Así se puede indicar que un creador es autor y no ilustrador, cuál es la forma de ordenación de un nombre o qué título es el principal y cuál el subtítulo.

Un fragmento ilustrativo, también del caso ficticio:

```xml
<dc:creator id="autora">Claudia Márquez</dc:creator>
<meta refines="#autora" property="role" scheme="marc:relators">aut</meta>
<meta refines="#autora" property="file-as">Márquez, Claudia</meta>
<dc:title id="t1">Encuadernar en casa</dc:title>
<meta refines="#t1" property="title-type">main</meta>
<dc:title id="t2">Cuadernos cosidos a mano</dc:title>
<meta refines="#t2" property="title-type">subtitle</meta>
```

Los códigos de función como `aut` proceden de una lista de relaciones usada en bibliotecas. No todos los sistemas de lectura tienen en cuenta estos refinamientos: algunos muestran solo el primer título y el primer creador. Ponlos en el orden que quieras que se vea, y prueba.

Lo mismo ocurre con las **series**. El paquete puede declarar que la publicación pertenece a una colección, con su nombre y su posición en ella. Si tu libro forma parte de una serie, escribe el nombre igual que en la ficha comercial. Un número de volumen mal puesto desordena la biblioteca del lector, que es justamente donde más se nota.

### Fechas dentro del archivo

Conviven al menos tres: la de publicación, la de modificación y las que el programa o el sistema operativo asignan al archivo. La última no forma parte de los metadatos de la publicación y cambia al copiarlo, así que no la uses como prueba de nada.

Para la publicación, `dc:date` admite una fecha completa o solo el año, según la práctica que sigas. Que coincida con la de la ficha maestra y con los créditos. Si reeditas, decide qué fecha describe esta edición y no conserves la antigua por inercia. Para la modificación, comprueba que el programa la actualice en cada exportación y que no se quede fija en la de la plantilla.

En el PDF hay fechas de creación y de modificación que el programa escribe solo. Son útiles para reconocer versiones, pero pueden reflejar la hora del ordenador, mal configurado o en otra zona.

### Leer un paquete con calma

La primera vez, un documento de paquete intimida. Se lee mejor con un método. Empieza por el elemento raíz y anota qué versión declara y qué identificador señala como principal. Baja al bloque de metadatos y copia en una lista cada elemento con su valor, sin interpretar todavía. Separa los elementos `dc` de los `meta`, y para cada `meta` que refine otro, escríbelo debajo del que refina. Así reconstruyes frases como «esta creadora, con función de autora, se ordena por Márquez».

Después mira lo que falta. ¿Están el identificador, el título, el idioma y la fecha de modificación? ¿Hay algún elemento vacío? ¿Aparece dos veces un dato que debería ser único? Por último, contrasta con el manifiesto: la cubierta señalada existe, el documento de navegación está declarado, no hay recursos que sobren con nombres reveladores como «borrador_con_notas».

No necesitas entender cada atributo para sacar provecho. Lo que no entiendas, anótalo y búscalo en la especificación antes de tocarlo. Borrar una línea que parece inútil es la forma más rápida de convertir un archivo válido en uno que no abre.

### Comprobar el PDF sin fiarte de un solo visor

Abre las propiedades del documento en tu visor y anota título, autor, asunto, palabras clave, aplicación y fechas. Si puedes, pasa además una herramienta que liste todos los metadatos, porque ahí aparece el bloque XMP y a veces datos que el visor no muestra, como el historial de versiones o rutas de archivos vinculados. Compara ambas lecturas.

Revisa también la pestaña o la barra de la ventana: ¿muestra el título o el nombre del archivo? Cambia el nombre del archivo en una copia y vuelve a abrir; si lo que se ve arriba cambia con él, la preferencia de mostrar título no está activa. Comprueba el idioma declarado del documento, que muchos visores enseñan en las propiedades avanzadas, y que los marcadores de navegación existan si el documento es largo. No son metadatos en sentido estricto, pero quien lee los necesita y se revisan en el mismo momento.

Un PDF protegido con restricciones puede impedir extraer texto o usar la voz. Si tú pusiste esas restricciones, pregúntate qué evitan de verdad y a quién perjudican, y refléjalo en la declaración de uso y accesibilidad.

### Lo que se hereda al convertir

Muchos archivos pasan por conversiones: de un procesador de textos a EPUB, de EPUB a un formato de plataforma, de maquetación a PDF. Cada paso puede perder, añadir o reescribir metadatos. Una conversión puede sustituir tu identificador por uno propio, insertar el nombre del programa como contribuyente o eliminar los refinamientos que no entiende.

La regla es comprobar después de cada conversión, no solo al principio. Si el circuito es largo, inspecciona el archivo final que vaya a llegar al lector y anota en qué paso se perdió cada dato. Saber dónde ocurre es la mitad de la solución: quizá baste cambiar una opción de exportación, o quizá haya que aplicar los metadatos al final de la cadena con un paso automático.

### Imágenes y otros recursos con datos propios

Las fotografías incrustadas pueden llevar sus propios metadatos: autor, fecha, equipo, coordenadas del lugar. Al incluirlas en el libro, esos datos viajan con ellas si el programa no los elimina. Para un libro de fotografía puede interesar conservar la autoría; para uno con fotos tomadas en casas particulares, las coordenadas son un riesgo.

Decide una política por tipo de dato y aplícala al preparar las imágenes, antes de maquetar. Conservar el crédito del fotógrafo y retirar la ubicación es un compromiso razonable en muchos casos, siempre de acuerdo con los permisos que tengas. Recuerda que el crédito visible en la página es el que la persona lectora verá; el dato escondido en la imagen no sustituye a ese reconocimiento.

### Revisar muchos archivos

Con un libro, la inspección se hace a mano. Con un fondo de cientos, conviene extraer los metadatos de todos a una tabla y revisarla: títulos que parecen nombres de archivo, autores genéricos, idiomas inesperados, identificadores repetidos. Hay programas que leen metadatos en lote; prueba primero con pocos archivos que conoces para comprobar que extraen lo que dicen.

Esa tabla permite también detectar lo que un caso suelto no muestra, como que todos los libros exportados antes de cierta fecha declaran el mismo autor. Se corrige la causa, se vuelve a exportar en orden de importancia, empezando por los que más se descargan, y se anota la versión sustituida.

### Cuándo dar por cerrado un archivo

Conviene tener un punto final explícito. Un archivo está listo para distribuirse cuando sus metadatos obligatorios están y son los correctos, el título y la autoría coinciden con la portada, el idioma es el del texto, no quedan datos personales que no quieras publicar, el validador no informa errores y alguien lo ha abierto en al menos un visor distinto del programa que lo creó.

Escribe esa lista junto al calendario de producción y márcala en cada versión, no solo en la primera. Las correcciones de última hora son las que más a menudo se saltan la comprobación, porque parecen pequeñas y urgentes. Si cambias una sola letra del interior, el archivo es otro y la lista se repite, aunque en versión reducida: validar, abrir, mirar título, autoría e idioma, y anotar la fecha. Cinco minutos bastan y evitan descubrir el problema por la captura de un lector, como le pasó a Claudia.

## Ejemplo guiado

### Caso: el manual de Claudia

Todo es ficticio.

**Paso 1, copiar.** Claudia duplica los dos archivos y añade al nombre la fecha. No toca los originales.

**Paso 2, leer.** Abre el EPUB como comprimido y localiza el paquete. Encuentra:

> Título: maquetacion_final_revisada2. Creador: Usuario. Idioma: en. Identificador: el ISBN de su libro anterior. Modificación: hace ocho meses.

En el PDF, el visor muestra como título el nombre del archivo y como autor la cuenta de su ordenador. Las palabras clave están vacías.

**Paso 3, causa.** Exportó desde un documento creado a partir del libro anterior, con las propiedades sin rellenar.

**Paso 4, corregir en la fuente.** Rellena en el programa título, autora, idioma español, asunto y editorial; asigna el identificador correcto del EPUB, distinto del de la tapa; activa la opción de mostrar el título en la ventana del PDF.

**Paso 5, regenerar y validar.** Exporta. EPUBCheck informa un error porque una imagen de cubierta no está declarada en el manifiesto. Lo corrige y vuelve a exportar hasta que no hay errores.

**Paso 6, comprobar.** Importa el EPUB en dos lectores limpios. En uno, el autor aparece bien; en el otro ordena por «Claudia». Añade la forma de ordenación al creador y repite. Activa la voz: lee en español.

**Paso 7, registrar.** Antes y después, en una tabla:

| Campo | Antes | Después |
| --- | --- | --- |
| Título | maquetacion_final_revisada2 | Encuadernar en casa |
| Autoría | Usuario | Claudia Márquez |
| Idioma | en | es |
| Identificador | ISBN de otro libro | ISBN ficticio del EPUB |

**Paso 8, distribuir.** Sube la versión nueva a la tienda. Avisa a los compradores si la plataforma lo permite y comprueba, unos días después, qué archivo se descarga.

El caso muestra que el mismo origen produjo los errores en los dos formatos, y que la corrección en el origen los resuelve a la vez para las siguientes exportaciones.

### Caso breve: el PDF para imprenta y el PDF para leer

Claudia genera además un PDF para la imprenta y otro para vender en pantalla. El primero no llega al lector; sus metadatos sirven a la imprenta para identificar el trabajo, y conviene que digan título, edición y versión. El segundo sí llega, y necesita título visible, idioma, autoría y estructura. Comparten contenido, pero no el propósito. Claudia anota en el nombre y en las propiedades de cada uno para qué es, de modo que nadie venda por error el de imprenta, con marcas de corte incluidas.

### Caso: la biblioteca que no puede ordenar

Otro caso inventado. Una biblioteca escolar compra seis EPUB de una misma colección y el catálogo los reparte en tres «autores»: «Elena Ríos», «E. Ríos» y «Ríos, Elena». La editorial revisa los paquetes y encuentra tres formas distintas en el elemento de creador, procedentes de tres personas que exportaron en años diferentes.

La solución no consiste en pedir a la biblioteca que lo arregle. La editorial fija una forma de presentación, «Elena Ríos», y una forma de ordenación, «Ríos, Elena», las incorpora a la ficha maestra, vuelve a generar los seis archivos con el mismo identificador de cada uno y fecha de modificación nueva, y avisa a la biblioteca de que puede sustituirlos. Después comprueba en una de las aplicaciones de la biblioteca que los seis se reúnen.

El caso adelanta la clase siguiente. El problema no estaba en el formato, sino en que no había una decisión compartida sobre el nombre.

## Práctica

### Taller: cirugía de metadatos

**Materiales.** Un EPUB y un PDF que hayas creado tú o que puedas modificar, sin protección; un editor de texto; un visor de PDF; EPUBCheck si puedes instalarlo desde su fuente oficial o el comprobador integrado de tu programa; dos aplicaciones de lectura.

**Tiempo.** Unos 90 minutos.

1. **Copia (5 min).** Duplica los archivos.
2. **Lectura (25 min).** Localiza el paquete del EPUB y las propiedades del PDF. Anota todos los valores.
3. **Comparación (10 min).** Contrasta con tu ficha maestra.
4. **Corrección (25 min).** Corrige en la fuente y regenera.
5. **Validación (10 min).** Pasa el comprobador y resuelve lo que indique.
6. **Visores (15 min).** Abre en dos aplicaciones y anota qué muestra cada una.

**Entregables.** Los dos archivos corregidos y `metadatos-internos.md` con la tabla de antes y después y las comprobaciones.

## Ejercicios

### 1. Encuentra el paquete

Describe los pasos para llegar al título interno de un EPUB sin programa de edición.

**Criterio:** copia, apertura como comprimido, contenedor, documento de paquete, elemento de título. **Pista:** el contenedor está en una carpeta llamada `META-INF`.

### 2. Qué está mal

Un paquete declara `dc:language` como `español` y no tiene fecha de modificación. Explica.

**Criterio:** la etiqueta debe ser normalizada, como `es`, y la fecha es obligatoria. **Solución comentada:** un comprobador señalará al menos la ausencia; la etiqueta errónea afecta además a la voz sintética.

### 3. Dos títulos

El visor A muestra un título y el B otro para el mismo PDF. Propón la causa.

**Criterio:** discrepancia entre diccionario de información y XMP, o caché. **Pista:** importa en limpio antes de concluir.

### 4. Versión nueva

Corriges tres erratas. ¿Qué metadatos cambian y cuáles no?

**Criterio:** cambia la fecha de modificación; se mantienen identificador, título y fecha de publicación. **Pista:** revisa si las reglas de tu agencia consideran esto una nueva edición.

### 5. Limpieza con cuidado

Haz una lista de datos que eliminarías y que conservarías antes de distribuir un PDF.

**Criterio:** justifica cada uno y menciona una comprobación posterior. **Solución comentada:** fuera rutas, comentarios y cuentas personales; dentro título, idioma, autoría, derechos y etiquetas de accesibilidad.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Título igual al nombre del archivo | Propiedades sin rellenar o preferencia desactivada | Rellenar en la fuente y mostrar título |
| Autor «Usuario» | Cuenta del ordenador heredada | Declarar autoría en las propiedades |
| Voz que lee con otro acento | Idioma mal declarado | Corregir en paquete y contenidos |
| El lector cree que es otro libro tras corregir | Identificador regenerado | Fijar un identificador estable |
| EPUB inválido tras editar a mano | Reempaquetado incorrecto | Usar la fuente o un editor de EPUB |
| La corrección «no aparece» | Caché del lector | Importar en limpio |

El más extendido es corregir solo el archivo exportado. La siguiente exportación devuelve los valores antiguos y nadie lo mira, porque se supone que ya se arregló. Apunta en tu lista de cierre que las propiedades se comprueban en cada exportación.

El más peligroso es el que expone datos personales. Un nombre, una ruta o un comentario de revisión con opiniones sobre alguien no se pueden retirar de las copias ya descargadas.

## Autoevaluación

**1. ¿Qué cuatro datos exige la especificación en el paquete de un EPUB 3?**

<details><summary>Respuesta</summary>

Identificador, título, idioma y fecha de última modificación.

</details>

**2. ¿Para qué sirve `unique-identifier`?**

<details><summary>Respuesta</summary>

Señala, por su id, cuál de los identificadores es el principal del paquete.

</details>

**3. ¿Por qué un PDF puede mostrar títulos distintos en dos programas?**

<details><summary>Respuesta</summary>

Porque puede guardar el dato en el diccionario de información y en XMP, y no coincidir, o por caché.

</details>

**4. ¿Un EPUB validado sin errores tiene metadatos correctos?**

<details><summary>Respuesta</summary>

No necesariamente. La validación comprueba forma y estructura, no que el ISBN o la autoría sean los de ese libro.

</details>

**5. ¿Debe ir el precio en los metadatos internos?**

<details><summary>Respuesta</summary>

No. Cambia con frecuencia y depende del canal; vive en los metadatos comerciales.

</details>

**6. ¿Cómo confirmas que la corrección llegó al comprador?**

<details><summary>Respuesta</summary>

Descargando lo que entrega la plataforma, cuando es posible, e inspeccionándolo, además de importar en limpio tu copia.

</details>

**7. ¿Qué riesgo tiene borrar todos los metadatos de una vez?**

<details><summary>Respuesta</summary>

Eliminar título, idioma, derechos o datos de accesibilidad que sí hacen falta.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Documento de paquete | package document | Archivo del EPUB con metadatos, manifiesto y orden de lectura. |
| Manifiesto | manifest | Lista de recursos de la publicación. |
| Orden de lectura | spine | Secuencia en que se presentan los documentos. |
| Diccionario de información | document information dictionary | Conjunto antiguo de propiedades de un PDF. |
| XMP | Extensible Metadata Platform | Metadatos en XML incrustados en un archivo. |
| UUID | universally unique identifier | Identificador generado para ser único. |
| Validador | validator | Programa que comprueba la conformidad de un archivo. |

## Evidencia y criterio de aceptación

El artefacto es un archivo EPUB y un PDF con metadatos internos corregidos y comprobados con un visor, más `metadatos-internos.md`.

Lista de verificación:

- Hay copia del original y tabla de antes y después.
- El EPUB tiene identificador, título, idioma y fecha de modificación correctos.
- El PDF muestra el título y sus propiedades no contienen datos heredados.
- Se ha pasado un validador y se anota su resultado.
- Se comprobó en al menos un visor, idealmente dos.
- No hay datos personales innecesarios.
- Los valores coinciden con la ficha maestra o la diferencia se explica.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Lectura | Solo lo que muestra la tienda | Paquete y propiedades leídos | Además XMP y contenidos revisados |
| Corrección | Parche en el archivo final | Corrección en la fuente | Plantilla y proceso corregidos |
| Verificación | Sin comprobar | Validador y visor | Dos entornos limpios y archivo entregado |

## Límites

No enseña a construir un EPUB ni un PDF accesible, ni cubre formatos propietarios de plataformas. Las especificaciones se actualizan; comprueba la versión vigente. El comportamiento de los lectores cambia con sus versiones.

No modifiques archivos protegidos ni retires protecciones: puede estar prohibido por la ley aplicable y no es asesoría legal. No edites metadatos de archivos ajenos para redistribuirlos.

Si usas inteligencia artificial para redactar descripciones que irán dentro del archivo, comprueba cada dato y declara el uso. No subas manuscritos inéditos a servicios sin permiso. En accesibilidad, el idioma y el título no son adornos: afectan directamente a quien usa lectores de pantalla. En privacidad, revisa también las imágenes.

### ¿Tengo que volver a distribuir el archivo por un error de metadatos?

Depende del efecto. Un idioma erróneo o un título equivocado lo justifican. Una coma en la descripción puede esperar a la siguiente actualización. Decide con la escala de gravedad de la auditoría.

### ¿Qué hago si no tengo el programa con el que se creó el archivo?

Para un EPUB, un editor pensado para ese formato permite cambiar el paquete y validar. Para un PDF, los programas que editan propiedades sirven para título, autor y asunto, pero no arreglan la estructura de accesibilidad. En ambos casos, documenta que la corrección se hizo sobre el archivo final y que la fuente sigue conteniendo el error, para que nadie lo reexporte sin saberlo. Si vas a reeditar el libro, reconstruir la fuente suele compensar.

### ¿Los metadatos internos ayudan a que me encuentren en buscadores?

Poco y de forma indirecta. Un PDF publicado en una web puede mostrar su título interno en los resultados, y por eso importa que sea el correcto. Para un EPUB vendido en tiendas, lo que se busca son los datos de la ficha comercial. Haz los internos bien por coherencia, accesibilidad y conservación, no como técnica de posicionamiento.

## Fuentes

- W3C, EPUB 3.3, recomendación del 13 de enero de 2026 (https://www.w3.org/TR/epub-33/). Qué respalda: el documento de paquete y los elementos obligatorios de identificador, título e idioma (oficial, consultada el 2026-12-26; la obligatoriedad de la fecha de modificación no se volvió a leer en la consulta).
- W3C, EPUB Accessibility 1.1 (https://www.w3.org/TR/epub-a11y-11/). Qué respalda: los metadatos de accesibilidad del paquete (oficial, consultada el 2026-12-26).
- W3C, EPUBCheck, comprobador oficial de conformidad. Qué respalda: la validación descrita (sugerida, no consultada en esta versión).
- ISO 32000-2, norma del formato PDF 2.0. Qué respalda: la relación entre XMP y el diccionario de información (sugerida, no consultada en esta versión).
- Dublin Core Metadata Initiative, conjunto de elementos Dublin Core. Qué respalda: el origen de los elementos `dc` (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Esta clase aterriza Dublin Core y esquemas simples dentro de los archivos y continúa Metadatos de accesibilidad y de derechos. Los datos corregidos deben coincidir con los de Metadatos para librerías y distribuidores y con la ficha maestra del proyecto que viene al final del bloque.

El siguiente paso es Datos de autoridad y control de nombres. Has visto que un programa puede ordenar a una autora por su nombre de pila; allí verás cómo fijar una forma de cada nombre para que todos los sistemas reúnan lo que pertenece a la misma persona.

---

<div align="center">

**[← Clase 27.16](../../27/16/README.md) · [📘 Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 27.18 →](../../27/18/README.md)**

[⏮ Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [Bloque 28 ⏭](../../../partes/28-publicacion-cientifica-y-editorial-academica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
