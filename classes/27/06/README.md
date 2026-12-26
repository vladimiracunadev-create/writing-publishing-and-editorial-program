<div align="center">

# 📗 Clase 27.06 — ONIX para libros

**Bloque 27 · Metadatos, identificadores y descubribilidad · clase 6 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 27.05](../../27/05/README.md) · [📘 Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 27.07 →](../../27/07/README.md)**

[⏮ Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [Bloque 28 ⏭](../../../partes/28-publicacion-cientifica-y-editorial-academica.md)

</div>

---

**Roles que más usan esta parte:** [Redactor/a y copywriter](../../../roles/redactor-copywriter.md) · [Indexador/a y documentalista](../../../roles/indexador-documentalista.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md) · [Especialista en metadatos e ONIX](../../../roles/especialista-metadatos-onix.md) · [Bibliotecario/a y catalogador/a](../../../roles/bibliotecario-catalogador.md)

## Antes de empezar

Ya tienes los ingredientes: identificadores, materias y el criterio de que cada dato vive en una ficha maestra. Esta clase responde al problema de cómo llegan a decenas de receptores sin que alguien los teclee decenas de veces. Ayuda haber visto alguna vez un archivo XML, es decir, un texto con etiquetas que abren y cierran; no necesitas programar.

El caso conductor es inventado. Julia Sandoval, de Ediciones Tres Orillas, envía cada semana a su distribuidora un archivo con los cambios del catálogo. Un lunes, la distribuidora contesta que un producto fue rechazado y que otro «se publica con el precio equivocado». El archivo, abierto con un editor de texto, es una pared de etiquetas. Julia solo sabe leer las primeras líneas.

Al terminar habrás leído y anotado un registro ONIX de un título, identificando cada bloque y explicando con tus palabras qué dice cada campo importante.

## Resultados de aprendizaje

Al terminar podrás:

1. Explicar qué es ONIX para libros y qué problema resuelve.
2. Describir la estructura de un mensaje: cabecera, productos y bloques.
3. Leer un campo codificado y buscar su significado en la lista de códigos.
4. Identificar en un registro el identificador, la forma del producto, el título, la autoría, la materia, la publicación, el suministro y el precio.
5. Distinguir un error de estructura de un error de sentido.
6. Explicar por qué se registran la versión de la norma y la de las listas de códigos.
7. Proponer una corrección en la ficha maestra, no en el archivo aislado.

## Por qué importa

Sin un formato común, cada tienda pide su propia hoja: la columna «autor» de una se llama «creador» en otra, y el precio aparece con moneda, sin moneda o con impuestos sin decirlo. Un formato compartido permite que la editorial describa una vez y que muchos receptores interpreten de la misma manera. A cambio exige disciplina: un código mal puesto no se ve como error a simple vista, y el receptor lo aplica literalmente.

Saber leer ONIX, aunque no lo escribas a mano, te permite contestar la pregunta que de verdad importa cuando algo falla: ¿el dato está mal en mi origen, en la conversión o en el receptor?

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| XML | Etiquetas anidadas con contenido | Permite estructurar y validar |
| Producto | Un registro por artículo vendible | Cada formato se describe por separado |
| Bloques | Agrupan datos por función | Facilitan leer y actualizar |
| Códigos | Listas oficiales y versionadas | Evitan que cada uno escriba a su manera |
| Validación | Comprobar contra el esquema | Detecta parte de los errores, no todos |

## La idea, paso a paso

### Qué es ONIX

**ONIX for Books** es un estándar de intercambio en formato XML para describir productos del comercio del libro y su suministro. Lo mantiene EDItEUR, con la participación de grupos nacionales del sector. No es una base de datos ni una aplicación: es un **acuerdo sobre cómo escribir** la información para que un sistema pueda leerla y otro generarla.

La versión en uso es la de la serie 3. En la fecha de consulta de esta clase, la publicación vigente es la 3.1.3 y la lista de códigos es la emisión número 75. Existió una serie 2.1 que EDItEUR dejó de documentar, aunque algunas organizaciones la siguieron usando durante años. No des por hecho qué versión acepta un receptor: pregúntalo.

El sufijo «para libros» conviene tenerlo presente: hay otras familias ONIX para publicaciones periódicas y derechos. Aquí solo hablamos de libros y productos relacionados.

### XML en cinco minutos

XML es texto con **elementos**. Cada elemento abre con una etiqueta, contiene algo y cierra. Los elementos pueden contener otros, formando un árbol. Un atributo es una información escrita dentro de la etiqueta de apertura.

```xml
<Contributor>
  <SequenceNumber>1</SequenceNumber>
  <ContributorRole>A01</ContributorRole>
  <PersonName>Berta Ocaña</PersonName>
</Contributor>
```

Se lee: hay un colaborador, es el primero, su función tiene el código A01 (que en la lista de funciones significa autoría) y su nombre es Berta Ocaña. El ejemplo es ficticio y está simplificado.

Dos reglas prácticas. Primera, el orden importa: el esquema define qué elementos van antes que otros, y un archivo con los elementos correctos en orden equivocado puede ser rechazado. Segunda, los caracteres especiales del texto, como el signo que abre etiquetas o el ampersand, deben escaparse, o el archivo deja de ser XML bien formado. Las herramientas lo hacen por ti; escribir a mano es donde aparecen estos fallos.

ONIX admite dos formas de nombrar las etiquetas: nombres de referencia legibles, como `PersonName`, y etiquetas cortas. Significan lo mismo; lo que cambia es la legibilidad y el tamaño del archivo. En los ejemplos usaremos las legibles.

### El mensaje y el producto

Un envío es un **mensaje** (`ONIXMessage`) con una cabecera (`Header`) y uno o más productos (`Product`). La cabecera dice quién envía, a quién y cuándo. Cada producto corresponde a **un artículo que se vende**: la tapa blanda es un producto, el EPUB otro.

![Capas anidadas de un mensaje ONIX: el mensaje, el producto, los bloques temáticos y los campos con sus códigos](../../../assets/diagramas/clases/27-06-1.svg)

Las capas muestran que el mensaje contiene productos, que los productos contienen bloques y que los bloques contienen campos. La conclusión es que, para encontrar un dato, bajas por las capas en lugar de buscar una palabra en toda la pantalla. Deja de valer si imaginas que cada bloque es independiente: algunos campos solo tienen sentido leyendo otros, como un precio que depende del territorio y del canal donde se aplica.

Cada producto lleva una **referencia de registro** (`RecordReference`), un identificador del envío que la editorial mantiene constante para ese producto, de modo que una actualización se asocia con el registro anterior. No es el ISBN, aunque a veces se construya a partir de él. Lleva también un **tipo de notificación** (`NotificationType`) que dice si es un aviso anticipado, la información confirmada, una actualización parcial o una retirada. Si te equivocas aquí, el receptor puede ignorar el envío o borrar algo.

### Los bloques

Los datos de un producto se agrupan en bloques. Los que más usarás:

- **Descriptivo** (`DescriptiveDetail`): forma del producto, medidas, título, colaboradores, lengua, extensión y materias.
- **Colateral** (`CollateralDetail`): textos de apoyo como la descripción, recursos como la cubierta y otros materiales.
- **Contenido** (`ContentDetail`): la estructura interna, como capítulos, cuando se quiere describir.
- **Publicación** (`PublishingDetail`): sello, editorial, estado de publicación, fechas y derechos de venta.
- **Material relacionado** (`RelatedMaterial`): obras o productos vinculados, como otras ediciones.
- **Suministro** (`ProductSupply`): quién abastece, disponibilidad, precios y condiciones por mercado.

El orden de arriba sigue a grandes rasgos el orden en el archivo. No todos los bloques son obligatorios en todos los envíos; depende del tipo de producto y del receptor, que puede exigir más que la norma.

### Los códigos

Una gran parte de los campos no contiene palabras sino **códigos** de listas numeradas, con un valor y un significado. Por ejemplo, un tipo de identificador 15 corresponde a ISBN-13 y 03 a GTIN-13; un código de forma de producto BC indica libro en rústica, BB tapa dura, y ED una descarga digital. El formato del archivo digital se precisa en un campo de detalle, como E101 para EPUB o E107 para PDF. Estos valores corresponden a las listas de códigos vigentes y **siempre** se comprueban en la lista actual antes de usarlos.

La ventaja de codificar es que el receptor no interpreta palabras sueltas. La desventaja es que un código equivocado parece tan legítimo como uno correcto. La costumbre de leer el significado junto al número evita muchos errores: anota en tu registro comentado «BC, rústica», no solo «BC».

Las listas se actualizan varias veces al año: se añaden códigos, se precisan descripciones y a veces se marcan como obsoletos. Por eso se registra **qué emisión** usaste.

### Un registro leído bloque a bloque

El siguiente fragmento es ficticio, resumido y no está completo. No lo envíes como está.

```xml
<Product>
  <RecordReference>ES-TRESORILLAS-9788400990015</RecordReference>
  <NotificationType>03</NotificationType>
  <ProductIdentifier>
    <ProductIDType>15</ProductIDType>
    <IDValue>9788400990015</IDValue>
  </ProductIdentifier>
  <DescriptiveDetail>
    <ProductComposition>00</ProductComposition>
    <ProductForm>BC</ProductForm>
    <TitleDetail>
      <TitleType>01</TitleType>
      <TitleElement>
        <TitleElementLevel>01</TitleElementLevel>
        <TitleText>La sal de los tejados</TitleText>
        <Subtitle>Una novela de puerto</Subtitle>
      </TitleElement>
    </TitleDetail>
    <Contributor>
      <SequenceNumber>1</SequenceNumber>
      <ContributorRole>A01</ContributorRole>
      <PersonName>Berta Ocaña</PersonName>
    </Contributor>
    <Language>
      <LanguageRole>01</LanguageRole>
      <LanguageCode>spa</LanguageCode>
    </Language>
    <Extent>
      <ExtentType>00</ExtentType>
      <ExtentValue>224</ExtentValue>
      <ExtentUnit>03</ExtentUnit>
    </Extent>
    <Subject>
      <MainSubject/>
      <SubjectSchemeIdentifier>93</SubjectSchemeIdentifier>
      <SubjectCode>FV</SubjectCode>
    </Subject>
  </DescriptiveDetail>
  <PublishingDetail>
    <Publisher>
      <PublishingRole>01</PublishingRole>
      <PublisherName>Ediciones Tres Orillas</PublisherName>
    </Publisher>
    <PublishingStatus>04</PublishingStatus>
    <PublishingDate>
      <PublishingDateRole>01</PublishingDateRole>
      <Date>20260404</Date>
    </PublishingDate>
  </PublishingDetail>
  <ProductSupply>
    <SupplyDetail>
      <Supplier>
        <SupplierRole>01</SupplierRole>
        <SupplierName>Ediciones Tres Orillas</SupplierName>
      </Supplier>
      <ProductAvailability>20</ProductAvailability>
      <Price>
        <PriceType>02</PriceType>
        <PriceAmount>18.00</PriceAmount>
        <CurrencyCode>EUR</CurrencyCode>
      </Price>
    </SupplyDetail>
  </ProductSupply>
</Product>
```

Leamos. La **referencia** identifica el registro. La notificación 03 indica información confirmada. El **identificador** dice que el número que sigue es un ISBN-13. En la **descripción**, ProductComposition 00 indica un artículo de un solo componente y BC, rústica. El **título** tiene tipo 01 (título distintivo) y nivel 01 (nivel del producto); el subtítulo va en su propio campo. La **colaboradora** con función A01 es la autora, primera en orden. La **lengua** 01 es la del texto, con el código de tres letras para castellano. La **extensión** 00 con unidad 03 significa páginas de contenido principal. La **materia** principal está en el esquema 93, que identifica las categorías de Thema, con el código FV, ficción histórica.

En **publicación**, la función 01 es editorial; el estado 04, activo; la fecha 20260404 sigue el patrón año, mes y día. En **suministro**, se indica quién abastece, que el producto está disponible (20) y un precio de tipo 02, que en la lista corresponde al precio de venta recomendado con impuestos incluidos, en euros.

Observa lo que **no** dice este fragmento: ni territorios de venta, ni impuestos detallados, ni medidas, ni descripción. Un receptor podría exigirlos.

### Precio, territorio y fecha: donde más se rompe

El precio es el campo con más condiciones ocultas. El **tipo** dice si incluye impuestos y si es recomendado o fijo; la **moneda** evita confundir pesos con euros; el **territorio** limita dónde aplica; y puede haber precios distintos para distintos mercados o periodos. Un precio sin moneda es ambiguo y muchos receptores lo rechazan. Las reglas sobre precio fijo del libro e impuestos dependen de la ley de cada país; consulta a quien corresponda y no lo deduzcas del formato.

Las fechas también tienen formato y **función**: publicación, fecha de embargo, fecha de puesta a la venta, fecha desde la que rige un precio. Confundir la de puesta a la venta con la de publicación produce librerías que anuncian un libro que no pueden vender.

La **disponibilidad** cambia a menudo y debe actualizarse: próximo, disponible, agotado, fuera de catálogo. Un libro que sigue apareciendo como disponible cuando no lo está genera pedidos que no se pueden servir.

### Varios colaboradores y sus funciones

Los libros rara vez tienen una sola persona detrás. Autoría, traducción, ilustración, prólogo y edición crítica son funciones distintas, y ONIX las expresa con códigos diferentes en `ContributorRole`. Cada colaborador ocupa su propio elemento `Contributor`, con un número de secuencia que indica el orden en que deben aparecer. No escribas dos nombres en el mismo campo: un receptor tratará la cadena entera como una sola persona y perderás la búsqueda por cualquiera de las dos.

El orden no es decorativo. En muchas tiendas el primero es el que se muestra junto al título, de modo que si la traductora figura antes que la autora por error, el libro se presentará como suyo. La función determina además a quién se agrupa: un buscador que une las obras de una ilustradora necesita saber que ilustró, no que escribió.

Cuando hay un identificador de persona, como un ISNI, se puede añadir junto al nombre. No es obligatorio, pero ayuda a no confundir homónimos. Si la persona no quiere que figure, respétalo.

### Forma del producto, medidas y detalle

La **forma del producto** dice qué se vende; el **detalle de forma** precisa. Dos EPUB con y sin protección pueden compartir la forma general y diferir en otros campos, por ejemplo en los que describen restricciones técnicas. Las medidas y el peso se declaran en un conjunto de elementos de medida: cada uno lleva un tipo (alto, ancho, grosor, peso), un valor y una unidad. Declarar el valor sin la unidad, o mezclar milímetros con pulgadas en el mismo registro, produce medidas absurdas en la ficha de una tienda.

Verifica las medidas contra el objeto real, no contra el diseño previsto. La diferencia entre el formato solicitado a imprenta y el entregado suele ser pequeña, pero el grosor depende del papel y puede alterar el cálculo de envío.

### Textos, cubierta y recursos

El bloque colateral transporta la descripción y otros textos mediante elementos que indican **tipo de texto** y **audiencia**, además del texto. Una misma ficha puede incluir una descripción corta y una larga como tipos diferentes. Los textos admiten a veces formato interno, pero solo si se declara el tipo de formato; pegar etiquetas de una página web sin indicarlo produce símbolos visibles en la tienda.

Por último, recuerda que las imágenes, como la cubierta, no viajan dentro del XML: se declara un recurso con una dirección donde descargarlo, su tipo y a veces sus fechas de validez. Si la dirección deja de funcionar o el archivo cambia sin aviso, los receptores muestran una cubierta antigua o ninguna. Es otra forma de identificador que requiere mantenimiento.

Toda reseña o elogio que incluyas debe tener autorización y atribución. Que el formato tenga un campo para citas no significa que puedas reproducirlas.

### Obras relacionadas y series

El mismo libro puede tener hermanos: la edición anterior, el EPUB, la traducción. El bloque de material relacionado permite enlazarlos diciendo qué relación hay. Esto ayuda a una tienda a mostrar «disponible también en» y a una biblioteca a agruparlos. El error típico es declarar una relación equivocada, como marcar como sustitución lo que es solo otro formato.

Para series y colecciones hay un espacio propio, dentro de la descripción, con el nombre de la serie y el número del volumen. No escribas la serie en el subtítulo: se mostrará duplicada o desordenada, y el número no se podrá usar para ordenar.

### Accesibilidad y restricciones

ONIX permite declarar rasgos de accesibilidad de un producto digital mediante códigos específicos, así como restricciones de uso. No se declara «accesible» a secas: se declaran rasgos verificados, como la existencia de textos alternativos o la navegación estructurada, según las listas vigentes. Declarar lo que el archivo no cumple es un error grave para quien compra para una institución. La evidencia se guarda junto a la ficha; el tema se desarrolla en Metadatos de accesibilidad y de derechos.

### Varios mercados, varios precios

Cuando un libro se vende en más de un país, el bloque de suministro puede repetirse con condiciones distintas. Cada uno declara territorio, quién abastece, disponibilidad y precios. Sin territorio explícito, el receptor puede interpretar que un precio vale en todas partes, o rechazarlo. Cuida también las fechas: un precio nuevo con una fecha de inicio futura debe convivir con el actual sin borrarlo.

La regla de trabajo es escribir en la ficha maestra, para cada mercado, qué precio, qué moneda, desde cuándo y con o sin impuestos. El archivo solo traduce esas decisiones; si la ficha no las contiene, la exportación inventará por ti o dejará huecos.

### Actualizaciones y borrados

Cada vez que cambia algo, se envía de nuevo el producto o el bloque que corresponda, según las reglas que tu receptor admita. La regla práctica es no suponer que el silencio conserva: hay receptores que, al recibir un producto completo sin un campo, lo vacían. Antes de enviar cambios parciales, comprueba cómo los interpreta quien los recibe.

La **retirada** de un registro tiene su propio tipo de notificación y no equivale a «agotado». Un libro agotado sigue existiendo en catálogos; un registro borrado por error puede desaparecer de tiendas y romper historiales.

### Cómo se valida

![Secuencia de seis pasos desde la ficha maestra hasta la comprobación de lo publicado, con validación antes de enviar](../../../assets/diagramas/clases/27-06-2.svg)

El flujo coloca la validación de estructura y la revisión de sentido como pasos separados. La conclusión es que ninguna sustituye a la otra y que se comprueba después lo publicado. Deja de valer si se cree que un receptor que acepta un archivo lo da por correcto: aceptar significa que pudo leerlo, no que los datos sean ciertos.

EDItEUR publica esquemas para validar la estructura; hay versiones más estrictas que comprueban además algunas reglas de uso. Un programa puede abrir el archivo y decir que falta un elemento o que un código no existe. No puede saber si la tapa blanda cuesta 18 o 81 euros.

![Dos columnas que comparan los errores que detecta un validador de esquema con los que solo detecta una revisión de sentido](../../../assets/diagramas/clases/27-06-3.svg)

Las columnas resumen la diferencia. La conclusión es que la revisión humana de campos críticos (identificador, forma, título, fecha, precio, disponibilidad) sigue siendo necesaria. Deja de valer como división tajante: una validación con reglas de negocio puede detectar algunos errores de sentido, como una fecha de publicación anterior al año en que se fundó la editorial, pero nunca todos.

### El cabezal: pequeño y decisivo

La cabecera del mensaje parece un trámite, pero determina cómo se interpreta lo que sigue. Indica quién envía, a veces quién recibe, la fecha y hora de envío y, opcionalmente, valores por defecto, como la moneda o la lengua que se aplicarán cuando un producto no los especifique. Los valores por defecto ahorran repetición y también esconden sorpresas: un producto sin moneda heredará la de la cabecera, aunque en su ficha maestra fuera otra. Si usas valores por defecto, documéntalos y revísalos; si tu catálogo mezcla mercados, puede ser más seguro declarar cada dato en su producto.

La fecha de envío permite al receptor ordenar actualizaciones cuando llegan dos en desorden. Comprueba que el reloj y la zona horaria de tu sistema sean correctos; un mensaje con fecha atrasada puede ser descartado como obsoleto.

### Cómo pedir una corrección a un receptor

Cuando lo publicado difiere de lo enviado, el mensaje útil incluye el identificador del producto, la fecha y hora del envío, el nombre del campo o elemento, el valor que enviaste, el valor que se muestra y una captura con fecha. Pregunta de forma concreta si su sistema transforma ese campo, si lo sobrescribe otra fuente y cuándo se actualizará. Si hay varias fuentes, pide saber cuál tiene prioridad. Con esas respuestas sabrás si debes corregir tu archivo, tu mapeo o simplemente esperar.

### Quién hace qué

La **editorial** es dueña de los datos; la **distribuidora** puede transformarlos y añadir los de suministro; la **tienda** decide qué muestra; el **proveedor de software** genera el XML. Cuando hay un error, pregunta en qué tramo se introdujo comparando el origen con el archivo enviado y con lo publicado. Sin esa comparación, cada parte culpa a otra.

### Qué no hace ONIX

No almacena tus datos por ti, no los corrige, no garantiza que todos los receptores los usen y no sustituye acuerdos comerciales. Tampoco es el formato de las bibliotecas, que usan MARC y otros modelos, aunque haya correspondencias.

### Leer un archivo grande sin perderse

Un envío real puede contener cientos de productos. No lo leas de arriba abajo. Busca primero el identificador del producto que te interesa; ubica la etiqueta de apertura del producto que lo contiene y su cierre; copia solo ese fragmento en un documento aparte. Si tu editor permite plegar elementos, pliega los bloques y ábrelos uno a uno. Anota junto a cada uno su función en una frase. Así convierte una pared de etiquetas en una lista de preguntas: ¿qué producto es?, ¿cómo se llama?, ¿quién lo creó?, ¿está disponible?, ¿cuánto cuesta y dónde?

Si no tienes un editor que resalte XML, la mayoría de navegadores muestra los archivos con su estructura al abrirlos, lo que ayuda a comprobar que el archivo está bien formado, porque mostrarán un error cuando una etiqueta queda sin cerrar.

### De la hoja al XML: qué se pierde

El mapeo de una hoja de cálculo a ONIX no es automático. Una columna «autor» con dos nombres separados por comas debe convertirse en dos colaboradores, cada uno con su función y orden. Una columna «precio» con el símbolo de la moneda debe separarse en importe y código de moneda, y hay que decidir el tipo de precio. Una columna «categoría» en texto libre debe traducirse a un código de un esquema declarado. Escribe esas reglas en un documento de mapeo; sin él, cada exportación improvisa.

### El registro como contrato de lectura entre sistemas

Cuando envías un registro, no hablas con una persona sino con un programa que aplicará tus valores al pie de la letra. Si pones el código de tapa dura, el sistema puede calcular el envío como tapa dura y ofrecerla como tal, aunque el subtítulo diga «rústica». Los textos libres no corrigen los códigos. Esta es la razón por la que conviene mirar, antes de enviar, las parejas de campos que se deben confirmar mutuamente: forma del producto con medidas y peso; fecha de publicación con estado; disponibilidad con precio; territorio con moneda. Cuando una pareja no cuadra, no hay que adivinar cuál es la cierta: hay que volver a la ficha maestra y decidir.

También conviene recordar que el receptor conserva historia. Lo que enviaste el mes pasado puede seguir en su sistema aunque hoy envíes algo distinto, según cómo procese las actualizaciones. Si quieres que un dato desaparezca, comprueba la forma en que ese receptor lo admite en lugar de dejar de enviarlo y esperar.

### Cuando tu receptor pide un perfil propio

Muchos receptores no aceptan cualquier archivo que cumpla la norma, sino un **perfil**: un subconjunto de elementos obligatorios, unos códigos preferidos y unas reglas adicionales. Dos archivos igualmente válidos para EDItEUR pueden ser aceptado uno y rechazado otro. Pide el documento del perfil, léelo y añade sus exigencias a tu lista de comprobación. Anota la fecha de la versión que seguiste, porque también cambian.

Cuando las exigencias de dos receptores sean incompatibles, no alteres tus datos de origen para satisfacer a uno. Deja la ficha maestra con la verdad y resuelve la diferencia en la transformación hacia ese destino, documentando la regla.

## Ejemplo guiado

### Caso 1: el precio equivocado

Todo ficticio. La distribuidora dice que la tapa blanda aparece a 8 euros.

**Paso 1: localizar.** Julia busca el identificador en el envío y aísla el producto.

**Paso 2: leer el bloque de suministro.** El precio dice `8.00`, tipo 02, EUR. En su ficha maestra dice 18,00.

**Paso 3: averiguar dónde nació.** La exportación de la hoja convirtió «18,00» con coma decimal en un valor mal leído por un paso intermedio que esperaba punto. El error está en la conversión.

**Paso 4: corregir.** Ajusta la regla de exportación para convertir la coma en punto, vuelve a generar y compara.

**Antes y después.**

> Antes: `PriceAmount` 8.00.
>
> Después: `PriceAmount` 18.00, con la comprobación automática «precio entre los mínimos y máximos razonables de la colección».

**Paso 5: verificar lo publicado.** Dos días después, mira la web del distribuidor, no solo la respuesta de aceptación.

### Caso 2: el producto rechazado

El rechazo dice «elemento inesperado». El archivo tiene el subtítulo antes del título en ese producto. La estructura es la culpable: el orden importa. Se corrige la plantilla de generación y se valida contra el esquema antes de enviar. Julia anota que la validación previa habría evitado el rechazo.

### Caso 3: una traducción mal presentada

Ficticio. Una tienda muestra como autor de un ensayo al nombre de la traductora. Julia abre el producto y ve dos elementos `Contributor`: el primero, la traductora, con función de traducción; el segundo, el autor, con función de autoría. Ambos códigos son correctos, pero el orden de secuencia está invertido: la traductora figura con el número 1.

**Análisis.** La tienda muestra el primer colaborador. El dato individual era cierto y el conjunto engañaba.

**Corrección.** En la ficha maestra, el orden se define como campo: autoría primero, traducción después. Se regenera el archivo y se pide a la tienda la actualización.

**Lección.** Algunos errores no están en un valor, sino en la relación entre valores. La revisión de sentido debe incluir el orden y la composición.

## Práctica

### Taller: leer y anotar un registro

**Materiales.** El fragmento de arriba o un registro real de práctica de tu distribuidora, un editor de texto, la lista de códigos vigente y una hoja para anotaciones.

**Tiempo.** Unos 90 minutos.

1. **Copiar (10 min).** Aísla un producto.
2. **Marcar bloques (15 min).** Indica dónde empieza y acaba cada uno.
3. **Traducir códigos (30 min).** Para cada campo codificado, anota lista, código y significado consultado.
4. **Comparar (15 min).** Contrasta con tu ficha maestra y marca diferencias.
5. **Huecos (10 min).** Lista tres datos que faltan y que un receptor podría pedir.
6. **Versión (10 min).** Registra la versión de ONIX y de las listas y la fecha.

**Entregables.** `registro-onix-anotado.xml` (con comentarios) o un `.md` con tabla, y `faltantes.md`.

## Ejercicios

### 1. Localiza

En el fragmento, escribe el número de bloque donde están la autoría, el precio y el estado de publicación.

**Criterio de aceptación:** los tres bien ubicados. **Solución comentada:** autoría en el descriptivo, precio en suministro y estado en publicación.

### 2. Traduce códigos

Explica BC, 15, A01 y 93 sin mirar el texto y compruébalos después.

**Criterio:** cuatro significados correctos con su lista. **Pista:** los tipos de identificador, forma de producto, función y esquema son listas distintas.

### 3. Errores sembrados

Introduce en una copia: un ISBN con un dígito cambiado, un precio sin moneda y una etiqueta sin cerrar. Di cuáles detecta un validador de estructura.

**Criterio:** distingue estructura y sentido. **Pista:** el ISBN alterado pasa la estructura.

### 4. Orden

Reordena elementos de un bloque y predice qué pasará.

**Criterio:** explica por qué el orden forma parte del esquema. **Pista:** valida contra el esquema antes de concluir.

### 5. Retirada o agotado

Un título deja de venderse temporalmente. ¿Qué envías?

**Criterio:** actualizas disponibilidad, no borras el registro. **Pista:** borrar tiene efectos en catálogos.

### 6. Mapeo

Escribe cinco reglas para pasar de tu hoja a ONIX.

**Criterio:** cada regla dice origen, destino, transformación y qué se pierde.

### 7. Dos colaboradores

Escribe en tu propio lenguaje la estructura de un producto con autora e ilustrador, indicando orden y función.

**Criterio de aceptación:** dos elementos separados, secuencia correcta y función distinta para cada uno. **Pista:** piensa cuál debe mostrarse primero en la tienda.

### 8. Dirección de cubierta

La tienda muestra la cubierta antigua aunque enviaste la nueva. Propón las comprobaciones.

**Criterio:** incluye dirección del recurso, fecha de validez, si el archivo se cambió bajo la misma dirección y qué receptor lo descargó. **Pista:** puede que el receptor conserve una copia.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Rechazo por elemento inesperado | Orden o etiqueta incorrectos | Validar contra el esquema antes de enviar |
| Precio disparatado | Separador decimal mal convertido | Regla de conversión y comprobación de rango |
| Código que parece bien y significa otra cosa | Se escribe de memoria | Consultar la lista vigente y anotar el significado |
| Productos que desaparecen | Notificación de borrado por error | Revisar el tipo antes de enviar |
| Descripción vacía tras actualizar | Envío completo sin el campo | Confirmar cómo trata el receptor las actualizaciones |
| Cambios hechos a mano en el XML | Se corrige el archivo y no la fuente | Corregir la ficha y regenerar |

El más traicionero es el código plausible pero erróneo, porque pasa toda validación y solo se nota en la tienda. El más habitual es corregir el XML a mano: la siguiente exportación restituye el error.

## Autoevaluación

**1. ¿Qué es ONIX y qué no es?**

<details><summary>Respuesta</summary>

Es un estándar XML para intercambiar datos de productos del libro. No es una base de datos ni corrige datos, y los receptores pueden aplicar sus reglas.

</details>

**2. ¿Para qué sirve la referencia de registro?**

<details><summary>Respuesta</summary>

Para que las actualizaciones se asocien con el mismo registro del emisor. No es el ISBN, aunque pueda construirse con él.

</details>

**3. ¿Qué cambia si escribes mal el tipo de notificación?**

<details><summary>Respuesta</summary>

El receptor puede tratar una actualización como retirada o ignorarla, con efectos en la visibilidad del producto.

</details>

**4. ¿Un validador detecta un precio equivocado?**

<details><summary>Respuesta</summary>

En general no: comprueba estructura y códigos; la verdad del dato exige compararlo con la fuente.

</details>

**5. ¿Por qué registrar la emisión de las listas?**

<details><summary>Respuesta</summary>

Porque los códigos cambian; un código válido con una emisión puede no existir o haber cambiado en otra.

</details>

**6. ¿Cómo diagnosticas dónde nació un error?**

<details><summary>Respuesta</summary>

Comparando ficha maestra, archivo enviado y dato publicado.

</details>

**7. ¿Por qué cada formato es un producto?**

<details><summary>Respuesta</summary>

Porque se identifica, se precia y se suministra por separado; el registro describe artículos vendibles.

</details>

**8. ¿Qué pasa si el orden de los elementos es incorrecto?**

<details><summary>Respuesta</summary>

El archivo puede no validar y ser rechazado, aunque el contenido sea correcto.

</details>

**9. ¿Por qué dos colaboradores deben ir en elementos separados?**

<details><summary>Respuesta</summary>

Porque cada uno tiene función y orden propios. Juntos en un solo campo, los receptores los tratan como una sola persona y la búsqueda falla.

</details>

**10. ¿Qué es un perfil de receptor?**

<details><summary>Respuesta</summary>

Un conjunto de elementos, códigos y reglas que un receptor exige además de la norma. Un archivo válido puede ser rechazado si no lo cumple.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| ONIX | ONIX for Books | Estándar XML para datos de productos del libro. |
| Mensaje | message | Archivo con cabecera y productos. |
| Producto | Product | Registro de un artículo vendible. |
| Bloque | block | Grupo de datos con una función. |
| Lista de códigos | code list | Valores permitidos y su significado. |
| Esquema de validación | schema | Reglas que comprueban estructura y códigos. |
| Feed | feed | Envío periódico de datos. |
| Notificación | notification | Indica la naturaleza del envío de un registro. |
| Mapeo | mapping | Correspondencia entre campos de origen y destino. |

## Evidencia y criterio de aceptación

El artefacto es un registro ONIX de un título leído y anotado con cada bloque identificado.

Lista de verificación:

- Cada bloque delimitado y nombrado.
- Códigos traducidos con su lista y significado.
- Versión de ONIX, emisión de listas y fecha anotadas.
- Diferencias con la ficha maestra registradas.
- Se distinguen errores de estructura y de sentido.
- Los datos inventados están marcados como tales.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Lectura | Bloques confundidos | Bloques y campos principales | Explica relaciones entre campos |
| Códigos | De memoria | Comprobados en la lista | Anota emisión y obsoletos |
| Diagnóstico | Corrige en el XML | Corrige en el origen | Añade comprobación que lo prevenga |

## Límites

No es una guía completa de la norma, que es extensa y detallada: consulta la especificación y las notas de uso de EDItEUR, y las exigencias particulares de cada receptor. El ejemplo está incompleto y no debe usarse en producción. No trata derechos, impuestos ni precio fijo en profundidad: dependen de la ley aplicable y esto no es asesoría legal.

Las herramientas de IA pueden generar XML que parece válido con códigos inventados; valida siempre contra el esquema y comprueba los códigos en la lista oficial, y declara su uso. No compartas envíos con datos comerciales no autorizados.

### ¿Necesito escribir ONIX a mano?

No en el trabajo diario: lo genera el sistema o el distribuidor. Sí conviene saber leerlo para diagnosticar y pedir correcciones.

### ¿ONIX sustituye a mi ficha maestra?

No. Es una salida de ella. La ficha contiene también datos internos que no se envían.

### ¿Qué hago cuando un receptor rechaza sin explicar?

Valida el archivo contra el esquema oficial de la versión que dices usar, envía un solo producto de prueba y pide el motivo por escrito con el nombre del elemento y la regla. Compara con un producto que sí aceptaron: la diferencia suele señalar la causa. Guarda la respuesta junto a la ficha y convierte la regla descubierta en una comprobación de tu generador, para que no se repita con el siguiente título.

### ¿Cómo practico sin un distribuidor real?

Escribe en un editor de texto el producto de un libro tuyo a partir del fragmento de la clase, con datos ficticios marcados como tales. Valídalo contra el esquema oficial si tienes una herramienta; si no, comprueba al menos que esté bien formado abriéndolo en un navegador. Luego pídele a otra persona que lea tu archivo y conteste, sin preguntarte nada: qué se vende, quién lo creó, cuánto cuesta y cuándo sale. Las preguntas que no pueda contestar son tus huecos. Repite con la siguiente versión y compara cuántos quedan.

Este ejercicio enseña algo que ninguna validación mide: si el registro se entiende. Un archivo puede pasar todas las reglas y aun así no contar con claridad qué se ofrece, por una descripción pobre o una materia mal elegida. Por eso vale la pena cerrar cada envío con una lectura humana de una muestra pequeña: elige tres productos al azar, léelos como lo haría quien nunca vio el libro y anota lo que te confunda. Esa nota, breve y repetida cada semana, suele detectar lo que ningún esquema de validación puede ver y da al equipo un hábito compartido de mirar lo publicado, no solo lo generado. Con el tiempo verás que los huecos se repiten y que conviene convertirlos en reglas de tu plantilla, para que el siguiente título salga completo desde el primer envío y nadie tenga que recordarlo de memoria la próxima vez que publique otro título.

## Fuentes

- EDItEUR, ONIX for Books, especificación de la publicación 3.1 (revisión 3.1.3). Qué respalda: estructura del mensaje y bloques (oficial, consultada el 2026-12-26 la página de descargas; la especificación completa no se revisó en esta versión).
- EDItEUR, listas de códigos ONIX for Books, emisión 75. Qué respalda: la existencia de listas versionadas de valores (oficial, consultada el 2026-12-26 la página de descargas; los códigos citados deben comprobarse uno a uno).
- EDItEUR, esquemas de validación de ONIX. Qué respalda: la validación de estructura (sugerida, no consultada en esta versión).
- W3C, Extensible Markup Language (XML) 1.0. Qué respalda: reglas de buena formación (sugerida, no consultada en esta versión).
- BookNet Canada, avisos sobre nuevas emisiones de listas de códigos. Qué respalda: que las listas se actualizan varias veces al año (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Esta clase se apoya en ISBN: estructura, asignación y errores y en Clasificaciones temáticas: BISAC, Thema, CDU, Dewey, y es la base de Metadatos para librerías y distribuidores y del Simulador: corregir un feed ONIX defectuoso.

El siguiente paso es Registros MARC. Pasarás del mundo del comercio al de las bibliotecas, donde la pregunta no es cómo vender, sino cómo describir y encontrar durante décadas.

---

<div align="center">

**[← Clase 27.05](../../27/05/README.md) · [📘 Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 27.07 →](../../27/07/README.md)**

[⏮ Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [Bloque 28 ⏭](../../../partes/28-publicacion-cientifica-y-editorial-academica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
