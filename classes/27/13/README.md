<div align="center">

# 📗 Clase 27.13 — Metadatos para librerías y distribuidores

**Bloque 27 · Metadatos, identificadores y descubribilidad · clase 13 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 27.12](../../27/12/README.md) · [📘 Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 27.14 →](../../27/14/README.md)**

[⏮ Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [Bloque 28 ⏭](../../../partes/28-publicacion-cientifica-y-editorial-academica.md)

</div>

---

**Roles que más usan esta parte:** [Redactor/a y copywriter](../../../roles/redactor-copywriter.md) · [Indexador/a y documentalista](../../../roles/indexador-documentalista.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md) · [Especialista en metadatos e ONIX](../../../roles/especialista-metadatos-onix.md) · [Bibliotecario/a y catalogador/a](../../../roles/bibliotecario-catalogador.md)

## Antes de empezar

Vienes de preparar la ficha maestra de un libro y de adaptarla a dos plataformas de autopublicación. También sabes qué es un ISBN, cómo se convierte en código de barras y cómo ONIX transporta los datos de un producto. Ahora cambia el destinatario. Ya no rellenas tú el formulario de una tienda: envías información a empresas que van a comprar, almacenar, mover y revender un objeto con tamaño y peso.

El caso conductor es ficticio. Ediciones del Molino, una editorial de dos personas, va a publicar *Oficios del río*, un libro de fotografías y entrevistas en tapa blanda. Su distribuidora, a la que llamaremos Norte Libros, le pide «la ficha completa del producto antes de que acabe el mes». Rosa Quintero, la editora, envía un correo con el título, el precio y una frase sobre el contenido. Dos días después recibe una respuesta con ocho preguntas. Todas eran previsibles.

Vas a producir `ficha-distribucion.md`, una ficha de producto lista para enviar, con identificador, formato, medidas, peso, precio, condiciones comerciales, fechas y disponibilidad, acompañada de un registro de cambios.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar qué decisiones toman una librería y una distribuidora con cada dato del producto.
2. Medir y declarar dimensiones, peso y número de páginas de un ejemplar físico con método y unidades.
3. Distinguir precio de venta al público, precio neto y descuento, sin confundirlos en una ficha.
4. Diferenciar estado editorial, disponibilidad de suministro y fecha de publicación, y actualizarlos cuando cambian.
5. Redactar un aviso de cambio que el destinatario pueda aplicar sin preguntar.
6. Detectar incoherencias en una ficha de producto antes de enviarla.

No se trata de memorizar un formulario de distribución, que variará de una empresa a otra. Se trata de entender para qué sirve cada dato, porque eso te permite contestar preguntas que ningún formulario anticipa.

## Por qué importa

Una librería no lee tu libro antes de pedirlo, o no siempre. Mira una ficha en la pantalla de su programa de gestión: título, autoría, editorial, formato, precio, descuento, disponibilidad y una descripción breve. Con eso decide si pide dos ejemplares, veinte o ninguno. Una distribuidora, por su parte, necesita saber dónde guardará cada ejemplar, cuánto costará enviarlo y en qué fecha puede servirlo.

Cuando un dato falla, el coste no se queda en la pantalla. Un peso equivocado altera el precio del transporte. Una fecha adelantada provoca pedidos que nadie puede servir. Un precio antiguo genera un cobro que luego hay que deshacer con el cliente delante. Y la confianza se gasta: una librería que ha sufrido fichas erróneas de una editorial pide con más cautela la siguiente vez.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Identificador | El ISBN enlaza pedido, existencia y factura | Un dígito mal enlaza otro producto |
| Medidas y peso | Alimentan almacén y transporte | Determinan coste y manipulación |
| Precio y descuento | Fijan cuánto paga cada parte | Un error se traslada a cobros reales |
| Fechas | Ordenan pedidos previos y lanzamiento | Una promesa incumplida pierde ventas |
| Disponibilidad | Dice si se puede pedir hoy | Evita pedidos imposibles o ventas perdidas |

## La idea, paso a paso

### Dos destinatarios con preguntas distintas

Una **distribuidora** es una empresa que almacena y sirve los libros de una o varias editoriales a los puntos de venta, y a menudo gestiona facturas y devoluciones. Una **librería** vende al público. En algunos mercados hay además mayoristas, que compran para revender a otras librerías. Los nombres y las funciones exactas cambian según el país, así que conviene preguntar a cada interlocutor qué hace.

Las preguntas de cada uno son distintas. La distribuidora pregunta: ¿qué es exactamente este objeto?, ¿cuánto ocupa y pesa?, ¿cuántos vienen en una caja?, ¿cuándo entrará en mi almacén?, ¿en qué condiciones me lo entregas?, ¿puedo devolverlo? La librería pregunta: ¿a quién le interesará?, ¿cuánto cuesta al público?, ¿qué margen me deja?, ¿cuándo lo tendré?, ¿puedo pedirlo ya?, ¿en qué estante lo pongo?

**Consecuencia.** Una ficha pensada solo para el lector, con una sinopsis excelente y sin medidas ni fecha, no sirve a la cadena. Y una ficha llena de datos logísticos sin materia ni descripción deja a la librería sin saber a quién ofrecer el libro. Necesitas las dos capas.

### Identificar el producto, no la obra

El distribuidor maneja **productos**: cada formato y cada edición es un artículo distinto, con su ISBN, sus medidas y su precio. *Oficios del río* en tapa blanda es un producto; si más adelante sale en tapa dura, será otro; la versión electrónica, otro más.

El identificador es la llave de todo. Con él se crea el artículo en el sistema, se hace el pedido, se descuenta la existencia y se emite la factura. Por eso se comprueba el dígito de control antes de enviarlo y se verifica que el número impreso en la cubierta coincida con el de la ficha. El código de barras, como viste en la clase sobre GTIN, representa ese mismo número para que un lector óptico lo reconozca.

Junto al ISBN van los datos que permiten a una persona confirmar que el artículo es el que cree: título, subtítulo, autoría, sello, edición y formato. Si el librero pide «el de las fotos del río» y la ficha solo dice «Oficios», la búsqueda falla.

**Contraejemplo.** Rosa piensa reutilizar el ISBN cuando reimprima con una cubierta nueva. Si el contenido y el formato no cambian, una reimpresión normalmente conserva el número; si cambia lo suficiente como para ser otra edición o un producto distinto, necesita uno nuevo. La frontera la marcan las reglas de tu agencia del ISBN. Lo que la distribuidora sí agradecerá saber es que habrá cubiertas distintas en circulación.

### Formato y encuadernación

«Libro» no es una descripción de producto. La ficha indica si es tapa dura, tapa blanda, grapado, en espiral, de cartón para primeros lectores, con solapas o acompañado de otros objetos. También si incluye un desplegable, un marcapáginas o una lámina suelta.

Estos detalles no son decorativos. Un libro en espiral se apila mal y su lomo no se lee en la estantería. Un libro con piezas sueltas puede requerir retractilado. Un libro de cartón pesa más de lo que su tamaño sugiere. La librería que no lo sabe lo coloca mal, y la distribuidora lo embala mal.

En los formatos de intercambio, el formato se declara con códigos. En ONIX, por ejemplo, la forma del producto tiene un código propio y puede precisarse con códigos de detalle. No hace falta que los memorices: hace falta que tu ficha diga en palabras lo que el objeto es, para que quien codifique no tenga que adivinar.

### Medir un ejemplar

Las **dimensiones** de un libro se declaran habitualmente como alto, ancho y grosor, este último correspondiente al lomo. El orden importa, y cada sistema lo pide con su etiqueta, así que escribe siempre cuál es cuál: «alto 240 mm, ancho 170 mm, grosor 12 mm». Escribir «170 x 240» sin más obliga a suponer si el libro es vertical o apaisado.

Declara la **unidad**. Milímetros y gramos son habituales en muchos mercados; otros usan pulgadas y libras. Un número sin unidad es un error esperando su turno.

El **peso** se mide sobre un ejemplar terminado, con cubierta y todo lo que lo acompaña. Antes de que exista el ejemplar solo puedes estimarlo, y la ficha debe decirlo. Una estimación razonable parte del gramaje del papel: multiplicas el área de una hoja en metros cuadrados por el gramaje y por el número de hojas, y sumas la cubierta.

**Ejemplo con datos inventados.** *Oficios del río* mide 0,24 por 0,17 metros y tiene 160 páginas, es decir, 80 hojas, en papel de 130 gramos por metro cuadrado. El área de una hoja es 0,0408 metros cuadrados; por 130 gramos da unos 5,3 gramos por hoja; por 80 hojas, unos 424 gramos. La cubierta, con solapas, añadiría unas decenas de gramos. La estimación ronda los 460 gramos. Cuando llegue la primera prueba física, Rosa la pesa y sustituye la cifra estimada por la medida.

**Límite.** La estimación ignora tintas, humedad y acabados. Sirve para planificar, no para declarar como definitivo.

El **número de páginas** tiene su propia ambigüedad. Puede contar las páginas numeradas, todas las páginas del interior o las del archivo de impresión, con páginas en blanco al final. Elige un criterio, escríbelo en la ficha maestra y úsalo en todos los canales.

### Embalaje y cantidades

La distribuidora quiere saber cuántos ejemplares caben en la caja que envía la imprenta y cuánto pesa esa caja. Con eso organiza el almacén y los pedidos por múltiplos. Si no lo sabes aún, pídelo a la imprenta junto con el presupuesto. No inventes la cifra a partir del grosor: el fabricante decide cómo embala.

### Precio, descuento y lo que recibe cada quien

El **precio de venta al público** es el que paga quien compra en la tienda. Puede estar fijado por la editorial y regulado por ley, o ser un precio recomendado que cada tienda puede modificar. Depende del país, y conviene informarse antes de suponerlo; esto no es asesoría legal.

El **descuento** es el porcentaje que la editorial concede sobre ese precio a quien compra para revender. El **precio neto** es lo que queda una vez aplicado. No son lo mismo y confundirlos tiene consecuencias inmediatas.

**Ejemplo ficticio.** *Oficios del río* tiene un precio de 20 unidades monetarias sin impuestos. Con un descuento del 30 por ciento para la librería, esta paga 14 y, si vende al precio indicado, conserva 6 antes de sus gastos. La distribuidora cobra a la editorial un porcentaje por su servicio, que se calcula según el contrato. Si Rosa escribe «14» en la casilla de precio al público, la tienda venderá el libro a lo que a ella le costó servirlo.

Toda cifra de dinero lleva **moneda** e indicación de **impuestos**: incluidos o excluidos, y con qué tipo. «20» no es un precio; «20, moneda del mercado, impuestos incluidos» sí. Los formatos de intercambio tienen códigos para el tipo de precio; en la lista de tipos de precio de ONIX consultada, por ejemplo, se distinguen el precio recomendado sin impuestos, el recomendado con impuestos, el fijo sin y con impuestos y varias formas de precio neto. Que existan tantas variantes es una señal de cuánto se equivoca quien envía un número suelto.

Si vendes en varios países, cada uno necesita su precio y su territorio. Convertir con el tipo de cambio del día produce cifras extrañas y que envejecen mal; decide tú los precios por mercado y revísalos con un calendario.

### Condiciones comerciales

La ficha de producto suele acompañarse de condiciones que no describen el libro, sino el trato: descuento, plazo de pago, si la venta es en firme o en depósito, si se admiten devoluciones y en qué estado, pedido mínimo y quién paga el transporte. En la venta en firme la librería compra y asume el riesgo; en el depósito paga cuando vende y devuelve lo que no. Los plazos y porcentajes se pactan; no existe un valor universal que puedas copiar.

Conviene separar estas condiciones de la ficha del libro, porque pueden variar por cliente. Guárdalas en el acuerdo y en la configuración de cada cuenta, y deja en la ficha solo lo que es igual para todos, como la admisión general de devoluciones si la has decidido así.

### Fechas que no son la misma fecha

Hay al menos cuatro fechas que conviene distinguir. La de **entrada en almacén**, cuando la distribuidora recibe los ejemplares. La de **publicación**, a partir de la cual el libro se considera publicado. La de **puesta a la venta**, si impides vender antes de un día concreto aunque la tienda ya tenga ejemplares. Y la de **impresión**, que aparece a veces en los créditos y no coincide con ninguna de las anteriores.

Anunciar con antelación permite que las librerías pidan antes y que los catálogos tengan la ficha lista. El precio de anunciar pronto es el compromiso: si la fecha se mueve, hay que comunicarlo. Una fecha honesta y algo tardía es mejor que una optimista que cambias tres veces.

**Decisión.** Fija la fecha de publicación contando hacia atrás desde los plazos reales: imprenta, transporte, carga en el sistema de la distribuidora y margen para imprevistos. Si el libro se vende bajo demanda, la lógica cambia: no hay almacén que llenar, pero la ficha debe estar cargada a tiempo en quien fabrica.

### Estado editorial y disponibilidad

Son dos preguntas distintas. El **estado editorial** dice qué pasa con el producto para la editorial: próximo, activo, descatalogado. La **disponibilidad** dice si un proveedor concreto puede servirlo hoy: en existencias, bajo pedido, agotado temporalmente, en reimpresión, no disponible.

ONIX separa ambas en listas de códigos distintas. En la lista de estado editorial consultada figuran, entre otros, próximo, activo, descatalogado y retirado de la venta; en la de disponibilidad del producto, aún no disponible, disponible, en existencias, bajo pedido, temporalmente no disponible, en reimpresión y varias formas de no disponible. Un libro puede estar activo y, a la vez, agotado en un proveedor porque se está reimprimiendo. Declararlo descatalogado sería un error grave: la librería dejaría de pedirlo para siempre.

![Ciclo de cuatro estados de un libro: anunciado, a la venta, sin existencias en reimpresión y de nuevo disponible](../../../assets/diagramas/clases/27-13-2.svg)

El ciclo muestra los estados por los que puede pasar un título vivo. Cada flecha es un momento en que alguien tiene que enviar un dato; si no lo envía, los sistemas siguen en el estado anterior. Sostiene que la disponibilidad no se declara una vez. Deja de valer para los libros que terminan su vida, que salen del ciclo hacia el descatalogado, y para la fabricación bajo demanda, donde el agotamiento por existencias no se produce de la misma forma.

### El circuito completo

![Secuencia de cinco etapas: la editorial prepara la ficha, el distribuidor la carga, la librería la consulta, el lector pide y el almacén envía](../../../assets/diagramas/clases/27-13-1.svg)

La secuencia sigue el dato desde la editorial hasta el paquete que sale del almacén. Se ve que cada etapa usa campos distintos: la carga necesita identificador y campos obligatorios, la consulta necesita precio y descripción, el envío necesita peso y código. La conclusión es que un fallo temprano reaparece más tarde y en manos de quien no puede corregirlo. No representa todos los circuitos: en la venta directa o bajo demanda algunas etapas se fusionan o desaparecen.

### Comunicar cambios

Los datos cambian: sube el precio, se retrasa la fecha, se agota la tirada. La forma del aviso decide si se aplica. Un buen aviso identifica el producto por ISBN y título, dice qué campo cambia, el valor anterior, el nuevo, la **fecha a partir de la cual rige** y el motivo si ayuda a entenderlo.

Compara. «Hola, subimos el precio del libro del río, gracias». Frente a: «ISBN 9789569990014, Oficios del río, tapa blanda. Precio con impuestos: antes 20, ahora 22, moneda sin cambios. Rige desde el 1 de abril. Motivo: aumento del coste de papel en la segunda tirada». El segundo puede aplicarse sin preguntar y deja constancia. El ISBN del ejemplo es ficticio.

Los cambios de precio se avisan con antelación suficiente; cuánta depende del acuerdo y, en algunos mercados, de la ley. Los envíos automáticos permiten actualizar sin correos, pero entonces el aviso es el propio dato, y un error se propaga igual de rápido.

### Una ficha que la máquina y la persona entienden

Muchas distribuidoras piden los datos en ONIX; otras en una hoja de cálculo propia. En ambos casos, escribe valores que no requieran interpretación: fechas en un formato inequívoco como 2027-03-15, decimales con un separador coherente, códigos cuando el sistema los use y unidades en la cabecera de la columna. Cuidado con las hojas de cálculo, que a veces convierten un ISBN en notación científica o le quitan ceros: guarda esas columnas como texto y revisa después de exportar.

La descripción que envías a la cadena no tiene por qué ser la misma que la de la tienda. Una librera agradece tres líneas que digan qué es, para quién y por qué podría venderlo en su zona. «Entrevistas y fotografías sobre quienes viven del río; interesa a lectores de fotografía documental y de historia local» es útil. «Una obra imprescindible» no le dice nada.

### Devoluciones y libros que dejan de venderse

El recorrido del producto no termina cuando sale del almacén. En muchos acuerdos la librería puede devolver ejemplares, y la distribuidora necesita saber si aceptas devoluciones, hasta cuándo y en qué estado. Un ejemplar devuelto se identifica por el mismo ISBN; si hubo dos cubiertas con el mismo número, conviene haberlo avisado para que nadie crea que hay un error.

Cuando decides dejar de publicar un título, el dato que cambia es el estado editorial, y la disponibilidad acompaña según queden o no existencias. Avisa antes, con una fecha, para que las librerías decidan si hacen un último pedido. Si el libro será sustituido por una edición nueva, dilo y da el identificador del sustituto cuando lo tengas: en la lista de disponibilidad de ONIX existe precisamente la situación de no disponible porque otro producto lo reemplaza. Sin ese vínculo, una librera que busca el libro antiguo concluye que se ha perdido y no descubre el nuevo.

No borres la ficha del libro descatalogado. Sigue haciendo falta para las facturas, para las devoluciones pendientes y para las bibliotecas y catálogos que lo conservan. Se marca como lo que es y se mantiene.

### Comprobar la coherencia antes de enviar

Una ficha puede tener todos los campos llenos y aun así ser imposible. La completitud dice que no hay huecos; la **coherencia** dice que los valores pueden ser ciertos a la vez. Conviene revisar relaciones, no solo casillas.

Las primeras relaciones son físicas. El grosor crece con las páginas y con el gramaje; el peso crece con el área, las páginas y la encuadernación. Si reimprimes en un papel más grueso, cambian el lomo, el peso y quizá el diseño de la cubierta, y tres campos de la ficha quedan viejos de una vez. No existe una cifra de grosor «correcta» para todos los papeles, pero sí puedes comparar con tus libros anteriores y sospechar cuando un valor se aparta mucho.

Las segundas son temporales. La entrada en almacén precede a la puesta a la venta. Un libro que todavía no se ha publicado no debería figurar como en existencias sin explicación. Un estado de próxima aparición con una fecha ya pasada es una ficha que nadie actualizó.

Las terceras son comerciales. El precio neto es menor que el precio al público. El precio de la tapa dura suele superar al de la blanda; si no es así, quizá sea una decisión, pero merece una segunda mirada. Un descuento del 100 por ciento solo tiene sentido si de verdad entregas ejemplares gratuitos, y entonces conviene tratarlos como otra cosa.

Las cuartas son de identidad: el título de la ficha coincide con el de la cubierta, la edición declarada coincide con la de los créditos y el número del código de barras coincide con el del campo ISBN.

![Cuatro cuadrantes que relacionan errores de identificación, medidas, dinero y tiempo con la persona afectada](../../../assets/diagramas/clases/27-13-3.svg)

El cuadro agrupa los fallos por familia y señala a quién alcanzan primero. Sostiene un criterio de revisión: identificación y dinero se comprueban siempre porque bloquean la operación o la tuercen; medidas y tiempo se comprueban contra la realidad porque ninguna pantalla puede saber si son ciertos. Deja de valer como orden de importancia universal: en un libro pesado que viaja lejos, las medidas pueden pesar más que cualquier otra cosa.

Muchas de estas comprobaciones se pueden automatizar con fórmulas sencillas en una hoja: que la fecha de publicación no sea anterior a la de almacén, que el peso esté dentro de un intervalo que tú fijes para cada formato, que el ISBN tenga trece dígitos. La regla avisa; la decisión sigue siendo tuya. Un aviso que se ignora siempre deja de ser un control, así que ajusta los intervalos cuando produzcan falsas alarmas.

## Ejemplo guiado

### Caso: las ocho preguntas de Norte Libros

Todos los datos son ficticios.

El primer correo de Rosa decía: «Os mando los datos de Oficios del río. Sale en marzo. Cuesta 20. Es un libro precioso sobre la gente del río, con muchas fotos».

Las preguntas de vuelta fueron: ISBN, formato, medidas, peso, día de publicación, si el precio incluye impuestos, descuento y cuándo entran los ejemplares.

**Paso 1.** Rosa toma su ficha maestra y completa lo que ya sabe: ISBN 9789569990014 (ficticio), tapa blanda con solapas, 240 por 170 milímetros.

**Paso 2.** Para el grosor, pide a la imprenta una maqueta en blanco con el papel elegido; mide 14 milímetros y pesa 472 gramos con la cubierta. Sustituye sus estimaciones y anota que proceden de la maqueta, no del libro impreso.

**Paso 3.** Fija la fecha: la imprenta entrega el 26 de febrero; la distribuidora pide dos semanas para recibir y registrar; Rosa fija publicación el 18 de marzo, lo que le deja margen.

**Paso 4.** Escribe el precio completo y separa las condiciones comerciales en el anexo del acuerdo.

**Paso 5.** Revisa la coherencia. Descubre que la cubierta dice «edición ampliada», expresión heredada de un diseño anterior; el libro es primera edición. Lo corrige antes de imprimir. La ficha la salvó de un producto que contradecía a su propia descripción.

La ficha enviada queda así, como tabla resumida:

| Campo | Valor | Origen |
| --- | --- | --- |
| ISBN | 9789569990014 | Asignación de la editorial (ficticio) |
| Formato | Tapa blanda con solapas | Presupuesto de imprenta |
| Alto, ancho, grosor | 240, 170, 14 mm | Diseño y maqueta en blanco |
| Peso | 472 g, provisional | Maqueta en blanco |
| Páginas | 160, todas las del interior | Archivo final previsto |
| Precio al público | 20, impuestos incluidos, moneda local | Decisión editorial |
| Publicación | 2027-03-18 | Calendario de producción |
| Estado y disponibilidad | Próximo; aún no disponible | Situación actual |

**Paso 6, el cambio.** La imprenta avisa de un retraso de diez días. Rosa no espera: comunica el mismo día la nueva fecha, 2027-03-29, con el ISBN y el motivo, actualiza la ficha maestra y revisa que la plataforma donde anunció la preventa muestre lo mismo. El registro de cambios guarda ambas fechas.

### Caso: la librera que no encuentra el libro

También ficticio. Tres semanas después del lanzamiento, una librera escribe: «Me piden el libro del río y mi programa dice que no existe».

Rosa no contesta que sí existe. Pide lo que la librera ve: qué término buscó y de qué proveedor procede su catálogo. La búsqueda había sido «oficios río fotos», y el programa consultaba una base cargada antes del retraso, con la fecha antigua y sin disponibilidad. El dato de la distribuidora estaba bien; la copia que usaba la librería, no.

La solución tiene dos partes. La inmediata es dar el ISBN, con el que la librera puede pedir directamente. La de fondo es avisar a quien suministra la base para que la actualice, con la evidencia: identificador, valor mostrado, valor correcto y fecha del cambio enviado. Rosa anota además que su ficha no incluía ninguna palabra sobre fotografía en el título ni en el subtítulo, y añade la materia y los términos de búsqueda donde corresponde.

El caso muestra que corregir en el origen no garantiza que la corrección haya llegado. Hay que mirar el destino, y dejar tiempo entre el envío y la comprobación según lo que tarde cada sistema en actualizarse, algo que se pregunta y no se supone.

## Práctica

### Taller: ficha de producto para distribución

**Materiales.** Un libro físico cualquiera, propio o de tu estantería; una regla; una balanza de cocina; la ficha maestra de la clase anterior o una nueva; una hoja de cálculo.

**Tiempo.** Unos 75 minutos.

1. **Medir (15 min).** Mide alto, ancho y grosor en milímetros y pesa el ejemplar en gramos. Repite la medida y anota la diferencia.
2. **Estimar (10 min).** Calcula el peso a partir de un gramaje supuesto y compáralo con la balanza. Escribe de dónde puede venir la diferencia.
3. **Completar (20 min).** Crea `ficha-distribucion.md` con identificación, objeto, dinero, fechas, estado y disponibilidad. En cada campo, añade el origen.
4. **Condiciones (10 min).** En una sección aparte, redacta condiciones comerciales hipotéticas y márcalas como tales.
5. **Cambio (10 min).** Inventa una subida de precio y redacta el aviso completo en `cambio-01.md`.
6. **Revisión cruzada (10 min).** Pide a otra persona que intente «pedir» el libro solo con tu ficha y apunte cada duda.

**Entregables.** `ficha-distribucion.md`, `cambio-01.md` y la lista de dudas con su resolución.

## Ejercicios

### 1. Ordena las fechas

Para un libro que la imprenta entrega el 3 de mayo, propón fechas de entrada en almacén, publicación y puesta a la venta.

**Criterio:** el orden es posible y los márgenes están justificados. **Pista:** la puesta a la venta no puede anteceder a que las librerías tengan ejemplares.

### 2. Precio, neto y descuento

Precio al público sin impuestos: 18. Descuento: 35 por ciento. Calcula el neto y explica qué casilla recibe cada cifra.

**Criterio:** neto de 11,70 y el 18 en la casilla de precio al público. **Solución comentada:** el descuento es una condición del trato, no un precio del producto; si el formulario no tiene casilla para él, va en el acuerdo.

### 3. Estado o disponibilidad

Clasifica: «se está reimprimiendo», «no volveremos a publicarlo», «sale en junio», «el proveedor no tiene existencias hoy».

**Criterio:** cada frase se asigna a estado, disponibilidad o ambos, con razón. **Pista:** pregúntate si la frase habla del producto en general o de lo que un proveedor puede servir.

### 4. Aviso defectuoso

Reescribe: «El libro de recetas ahora vale un poco más, cambiadlo cuando podáis».

**Criterio:** incluye identificador, campo, valores, moneda, impuestos y fecha de efecto. **Pista:** si el destinatario tendría que contestar con una pregunta, falta algo.

### 5. Caza incoherencias

Una ficha dice: tapa dura, 96 páginas, lomo 40 mm, peso 90 g, fecha de publicación 2027-02-30. Señala los problemas.

**Criterio:** tres hallazgos explicados. **Solución comentada:** un lomo de 40 mm es muy improbable para 96 páginas y 90 gramos es muy poco para un libro en tapa dura de ese grosor, de modo que hay que volver a medir; la fecha no existe. Los dos primeros son sospechas que se verifican; el tercero es un error seguro.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Transporte cobrado de más o de menos | Peso estimado declarado como medido | Pesar el ejemplar y actualizar la ficha |
| Librería pide y no recibe | Fecha no actualizada tras un retraso | Avisar el mismo día con la nueva fecha |
| Precio de coste mostrado al público | Se confundió neto con precio de venta | Separar precio y condiciones comerciales |
| Libro dado por muerto mientras se reimprime | Se mezcló estado y disponibilidad | Declarar activo y el proveedor en reimpresión |
| Ancho y alto intercambiados | Cifras sin etiqueta | Escribir cada dimensión con su nombre y unidad |
| ISBN deformado en la hoja de cálculo | Columna numérica | Guardar como texto y revisar al exportar |

El más dañino suele ser el dato que era cierto y dejó de serlo. No se detecta leyendo la ficha, porque nada en ella parece mal; solo se detecta comparándola con la realidad. Por eso cada dato cambiante necesita un responsable y un momento de revisión: la fecha hasta la publicación, la disponibilidad de forma periódica, el precio en cada reimpresión.

El segundo es declarar como definitivo lo estimado. No hay nada malo en estimar antes de fabricar. Lo malo es olvidar que lo hiciste. Escribir «provisional» junto a la cifra cuesta una palabra.

## Autoevaluación

**1. ¿Por qué un libro en tapa dura y en tapa blanda son dos productos para la distribuidora?**

<details><summary>Respuesta</summary>

Porque tienen identificador, medidas, peso y precio distintos, y se piden, almacenan y facturan por separado aunque contengan la misma obra.

</details>

**2. ¿Qué le falta a «precio: 25»?**

<details><summary>Respuesta</summary>

La moneda, si incluye impuestos, qué tipo de precio es y en qué territorio rige.

</details>

**3. ¿Puede un libro activo no estar disponible?**

<details><summary>Respuesta</summary>

Sí. La editorial lo mantiene en catálogo y un proveedor puede carecer de existencias, por ejemplo mientras se reimprime.

</details>

**4. ¿Qué harías si aún no existe ningún ejemplar y piden el peso?**

<details><summary>Respuesta</summary>

Estimarlo a partir del papel y la cubierta, o mejor pesar una maqueta en blanco, declararlo como provisional y sustituirlo al recibir los ejemplares.

</details>

**5. ¿Por qué no conviene mezclar el descuento con los datos del libro?**

<details><summary>Respuesta</summary>

Porque es una condición de cada trato y puede variar por cliente, mientras que los datos del producto son iguales para todos.

</details>

**6. ¿Qué seis elementos lleva un buen aviso de cambio?**

<details><summary>Respuesta</summary>

Identificador y título, campo, valor anterior, valor nuevo, fecha de efecto y, cuando ayuda, motivo.

</details>

**7. ¿Qué revisarías tras exportar una hoja con varios ISBN?**

<details><summary>Respuesta</summary>

Que conserven los trece dígitos como texto, que no aparezcan en notación científica y que el dígito de control siga siendo válido.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Distribuidora | distributor | Empresa que almacena y sirve libros de editoriales a puntos de venta. |
| Precio de venta al público | retail price | Importe que paga quien compra el libro. |
| Precio neto | net price | Importe que paga quien compra para revender, tras el descuento. |
| Depósito | consignment | Entrega en la que se paga lo vendido y se devuelve el resto. |
| Estado editorial | publishing status | Situación del producto para quien lo publica. |
| Disponibilidad | product availability | Posibilidad de que un proveedor sirva el producto en un momento dado. |
| Puesta a la venta | on-sale date | Día desde el cual se permite vender el libro. |
| Gramaje | grammage | Peso del papel por metro cuadrado. |

## Evidencia y criterio de aceptación

El artefacto es `ficha-distribucion.md`: una ficha de producto lista para enviar a un distribuidor, con dimensiones, peso, precio y fecha.

Lista de verificación:

- El ISBN está verificado y coincide con el del objeto o su diseño.
- Las tres dimensiones llevan nombre y unidad; el peso dice si es medido o estimado.
- El precio lleva moneda, impuestos, tipo y territorio.
- Las fechas son posibles, están en formato inequívoco y su orden tiene sentido.
- Estado editorial y disponibilidad figuran por separado.
- Las condiciones comerciales están aparte y marcadas.
- Hay un ejemplo de aviso de cambio completo.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Completitud | Faltan medidas, precio o fecha | Todos los campos con unidad | Además origen y estado de cada dato |
| Coherencia | Contradicciones sin detectar | Sin contradicciones | Comprobaciones documentadas |
| Mantenimiento | No prevé cambios | Aviso de cambio correcto | Responsables y momentos de revisión |

## Límites

Esta clase no explica contratos de distribución, fiscalidad, aduanas ni regulación del precio del libro; todo ello depende de la ley aplicable y de cada acuerdo, y no es asesoría legal. Tampoco enseña a operar el programa de ninguna librería o distribuidora.

Las plantillas, los campos obligatorios, los plazos de aviso y las unidades varían entre países y empresas. Las listas de códigos de ONIX se actualizan por entregas; anota la que uses. La fabricación bajo demanda cambia el sentido de existencias y plazos.

Si empleas inteligencia artificial para completar o revisar fichas, no le permitas rellenar medidas, pesos, precios ni fechas: son hechos que se miden o se deciden. Declara su uso. En accesibilidad, envía la ficha en un formato legible con lectores de pantalla, con cabeceras claras en las tablas. En derechos, no incluyas fotografías ni textos de reseña sin permiso. En datos personales, no adjuntes contactos ni datos bancarios a la ficha de producto.

### ¿Tengo que usar ONIX si soy una editorial muy pequeña?

No necesariamente. Muchas empresas aceptan hojas de cálculo o formularios. Lo que conviene es que tu ficha maestra tenga campos separados y valores limpios, de modo que pasar a ONIX más adelante sea una traducción y no una reconstrucción.

### ¿Y si la tienda muestra datos distintos de los que envié?

Comprueba primero cuál es el proveedor de su dato: una tienda puede combinar fuentes. Reclama a quien corresponda con el ISBN, el valor correcto y la evidencia, y anota la gestión.

### ¿Cuánto antes del lanzamiento conviene enviar la ficha?

No hay un plazo válido para todos. Cada distribuidora y cada plataforma de librerías tiene su calendario de carga y de preparación de novedades. Pregúntalo al empezar el proyecto y ponlo en el calendario de producción como una fecha más. Es preferible enviar pronto una ficha con campos marcados como provisionales, si el destinatario lo admite, que enviar tarde una completa. Lo que no conviene es enviar provisionales sin marcarlos.

## Fuentes

- EDItEUR, lista de códigos 65 de ONIX, disponibilidad del producto, emisión 75 (https://ns.editeur.org/onix/en/65). Qué respalda: las situaciones de suministro citadas (oficial, consultada el 2026-12-26).
- EDItEUR, lista de códigos 64 de ONIX, estado editorial (https://ns.editeur.org/onix/en/64). Qué respalda: la distinción entre estados como próximo, activo o descatalogado (oficial, consultada el 2026-12-26).
- EDItEUR, lista de códigos 58 de ONIX, tipos de precio (https://ns.editeur.org/onix/en/58). Qué respalda: las variantes de precio con y sin impuestos y netos (oficial, consultada el 2026-12-26).
- EDItEUR, especificación ONIX para libros. Qué respalda: el modelo de producto y suministro (sugerida, no consultada en esta versión).
- Agencia Internacional del ISBN, manual del usuario del ISBN. Qué respalda: cuándo una edición o formato requiere identificador propio (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Esta clase aplica ONIX para libros a la conversación real entre quien publica y quien vende, y usa lo visto en ISBN: estructura, asignación y errores y en ISNI, GTIN y códigos de barras. Prepara Gestión de metadatos a escala, donde los cambios de precio y disponibilidad se hacen en cientos de títulos, y conecta con el bloque de Cadena de suministro, distribución y ventas.

El siguiente paso es Metadatos para bibliotecas. La biblioteca también adquiere tu libro, pero no pregunta por el descuento del mismo modo ni organiza por novedades: quiere describirlo para que pueda encontrarse y conservarse durante décadas. Guarda tu ficha, porque vas a mirar la página de créditos con esos otros ojos.

---

<div align="center">

**[← Clase 27.12](../../27/12/README.md) · [📘 Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 27.14 →](../../27/14/README.md)**

[⏮ Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [Bloque 28 ⏭](../../../partes/28-publicacion-cientifica-y-editorial-academica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
