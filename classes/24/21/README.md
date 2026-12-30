<div align="center">

# 📗 Clase 24.21 — Distribución multicanal

**Bloque 24 · Autopublicación y plataformas online · clase 21 de 25**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 24.20](../../24/20/README.md) · [📘 Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.22 →](../../24/22/README.md)**

[⏮ Bloque 23](../../../partes/23-premios-literarios-certamenes-internacionales-y-oportunidade.md) · [Bloque 25 ⏭](../../../partes/25-software-y-produccion-editorial.md)

</div>

---

**Roles que más usan esta parte:** [Autor/a independiente (autopublicado)](../../../roles/autor-independiente.md) · [Publisher y fundador/a de microeditorial](../../../roles/publisher-microeditor.md)

## Antes de empezar

Llegas a esta clase con dos herramientas ya construidas. De Comparativa de plataformas traes una matriz que puntúa canales con criterios ponderados. De las clases sobre Amazon KDP, IngramSpark, Draft2Digital, las tiendas directas y los agregadores traes la idea de cómo funciona cada puerta. También traes lo que viste en ISBN, ASIN, sello y ediciones, en Precio, impresión y regalías y en Territorios e idiomas. Aquí juntas esas piezas en un sistema que funcione a la vez.

El caso conductor es inventado. Tomás Ferreira publica un manual práctico, «Huertos en balcones pequeños», en tres formatos: ebook, tapa blanda y una tapa dura para regalo. Quiere que se compre en las grandes tiendas digitales, que una librería de su ciudad pueda pedirlo y que las bibliotecas tengan alguna vía para adquirirlo. Trabaja solo y dispone de unas pocas horas por semana para mantener todo.

Vas a producir un archivo llamado `esquema-distribucion.md`: una tabla de canal por formato, una ficha maestra de datos, reglas de precio y metadatos, y un procedimiento para cambiar algo sin que las tiendas queden contradiciéndose.

Una advertencia que vale para toda la clase: las condiciones de las plataformas (comisiones, requisitos, exclusividades, plazos) cambian. No se reproducen en esta clase. Cuando aquí se describe cómo suele funcionar un canal, tómalo como hipótesis de trabajo que debes comprobar en la fuente oficial, anotando la fecha de consulta.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Dibujar un esquema de distribución que asigne a cada edición y tienda una sola vía de entrada.
2. Detectar conflictos de identificador, de ficha duplicada, de precio y de exclusividad antes de publicar.
3. Decidir entre distribuir directo, a través de un intermediario o combinando ambos, con criterios explícitos.
4. Construir una ficha maestra de metadatos que sirva de fuente única para todos los canales.
5. Redactar reglas de precio por formato y moneda, con la forma de revisarlas.
6. Planificar cómo entrar y salir de un canal sin perder reseñas, datos ni control.

## Por qué importa

Imagina que Tomás sube su ebook a una tienda de forma directa y, semanas después, activa en un agregador la casilla que dice «distribuir a todas las tiendas». El agregador envía el mismo libro a la tienda donde ya estaba. El resultado verosímil es una ficha duplicada o rechazada, dos precios visibles, reseñas repartidas y un intercambio de correos con soporte que puede tardar. Nadie hizo nada malintencionado: faltaba un mapa.

Distribuir en varios canales no consiste en marcar muchas casillas. Consiste en mantener una sola verdad sobre tu libro repartida en muchos lugares que no se hablan entre sí.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Canal por formato | Cada edición entra a cada tienda por una sola vía | Evita fichas duplicadas y pagos confusos |
| Identificadores | El ISBN distingue edición y formato | Permite que librerías y bases de datos sepan qué piden |
| Precios | Cada panel fija un precio que la tienda muestra | Una diferencia puede incumplir condiciones o molestar al lector |
| Metadatos | La misma descripción viaja a muchos catálogos | Las contradicciones confunden y restan descubribilidad |
| Exclusividad | Algunos programas prohíben vender en otro sitio | Un descuido puede sancionar la cuenta |
| Salida | Retirar un libro no borra su rastro | Entrar es fácil; salir requiere plan |

## La idea, paso a paso

### Qué es distribuir y qué no es

**Distribuir** es poner una edición concreta al alcance de quien puede comprarla o prestarla, a través de intermediarios que la catalogan, la venden, la imprimen o la entregan. No es lo mismo que publicar, que es el acto de hacer pública la obra, ni que promocionar, que es lograr que alguien la mire. Puedes estar distribuido en cientos de tiendas y no vender nada, porque nadie sabe que existes. La distribución abre puertas; no trae gente a ellas.

Conviene separar cuatro actores. El **canal directo** es una tienda donde tú tienes la cuenta, subes los archivos y cobras de ella. El **agregador** es un intermediario digital al que subes una vez y que reparte a varias tiendas, quedándose una parte o cobrando una tarifa. El **distribuidor o mayorista** pone libros impresos o digitales a disposición de librerías y bibliotecas, con su propio catálogo y condiciones comerciales. Y la **venta propia** es la que haces tú, desde tu sitio o en una presentación, sin tienda ajena de por medio.

Los límites entre ellos se mezclan. Una misma empresa puede ser tienda, impresora bajo demanda y distribuidora. Por eso, en tu plan, no anotes solo el nombre de la empresa: anota qué función cumple para ti en cada formato.

### La unidad de decisión es la pareja edición y tienda

La pregunta útil no es «¿en qué plataformas estoy?», sino «para esta edición y esta tienda, ¿quién entrega los datos?». La respuesta debe ser una sola. Si el ebook llega a una tienda desde tu cuenta directa y además desde un agregador, hay dos entregas compitiendo por el mismo lugar.

De aquí sale la regla principal del esquema: **una pareja edición y tienda, una sola vía**. Se puede representar como una cuadrícula. En las filas pones tus ediciones; en las columnas, las tiendas o grupos de tiendas. En cada casilla escribes quién la alimenta: directo, agregador concreto, distribuidor, nadie. Una casilla vacía es una decisión, no un olvido, así que escribe «no se ofrece» y el motivo.

![Cuatro capas anidadas: el título y sus derechos, las ediciones por formato, los canales que venden cada edición y los datos que deben coincidir](../../../assets/diagramas/clases/24-21-1.svg)

La figura muestra el orden en que se construye el plan: primero la obra y los derechos, después las ediciones, luego los canales y por último los datos que deben coincidir. La conclusión es que un problema en una capa externa suele nacer en una interna: si no sabes qué derechos tienes, no puedes elegir territorios; si no sabes qué ediciones tienes, no puedes asignar canales. Deja de valer si la lees como un proceso que se hace una sola vez. Las capas se revisan cada vez que añades una edición o cambia un contrato.

### Antes del canal, los derechos

Solo puedes distribuir lo que tienes derecho a distribuir. Parece obvio, y sin embargo es donde fallan proyectos que incluyen fotografías, ilustraciones, traducciones o textos que antes publicó otra persona. Una licencia de imagen puede estar limitada a un número de copias, a un territorio, a un soporte o a un plazo. Si licenciaste una foto solo para la edición impresa, el ebook no la puede llevar.

Antes de rellenar la cuadrícula, prepara una lista corta con cada material ajeno, su titular, lo que se te permite y lo que no. Lo mismo con tus propios contratos: si cediste la traducción a una editorial, no puedes subir tu versión en otro idioma. Depende de la ley aplicable y del contrato concreto; no es asesoría legal.

### Identificadores: una edición, un identificador

El ISBN identifica una edición en un formato determinado. El ebook, la tapa blanda y la tapa dura de Tomás son tres productos distintos para una librería, y cada uno lleva su ISBN cuando se decide asignarlo. Algunas tiendas digitales usan su propio identificador interno y no exigen ISBN, y algunas plataformas ofrecen uno gratuito que suele quedar asociado a su sello o a su uso dentro de su sistema. Las condiciones de esos identificadores gratuitos cambian y deben leerse antes de aceptarlos.

El conflicto multicanal típico es este: usas un ISBN gratuito de una plataforma para la tapa blanda y luego quieres que otra empresa distribuya ese mismo libro a librerías. Si el identificador gratuito no puede usarse fuera, tendrás que crear una segunda edición con otro ISBN, y entonces existirán dos fichas del mismo libro. La decisión sobre el ISBN se toma, por tanto, antes de abrir la primera cuenta, y no en el momento de subir el archivo.

Hay una segunda regla: no reutilices un ISBN para una edición sustancialmente distinta. Cambiar de formato, de idioma o de contenido de forma relevante pide identificador nuevo. Corregir erratas, en general, no. Las agencias ISBN publican criterios; consulta el de la tuya.

### Imprimir en dos sitios

Un esquema frecuente consiste en usar una plataforma de impresión bajo demanda para venderla en su propia tienda y otra para llegar a librerías. El motivo práctico es que cada una tiene fuerza en un lugar: la primera cuida mejor la disponibilidad en su tienda, la segunda ofrece a los libreros descuentos y condiciones de catálogo que ellos esperan. No es la única forma ni siempre la mejor.

Si sigues ese esquema, vigila tres puntos. Primero, que el ISBN sea tuyo, para que las dos impresiones se reconozcan como la misma edición. Segundo, que en la primera plataforma quede desactivada cualquier opción de distribución ampliada que envíe el libro a los mismos catálogos que la segunda. Tercero, que los archivos se ajusten a las plantillas de cada una: el lomo puede variar de ancho porque el papel no es idéntico, así que la cubierta se calcula dos veces. Un ejemplo verosímil: el interior se ve igual, pero en la segunda imprenta el título del lomo aparece corrido hacia la contraportada. Se resuelve con una plantilla de cubierta propia para cada impresor y con una prueba física de cada uno.

**Contraejemplo.** Tomás piensa: «es el mismo PDF, así que las dos impresiones serán idénticas». Se equivoca. Cambian el gramaje, el tono del papel, el acabado de la cubierta y las tolerancias de corte. Para el lector es el mismo libro, pero tú debes probar ambos.

### Tres formas de armar la red

![Comparación entre un canal único, un esquema híbrido con tienda directa y agregador, y un esquema de varios canales directos](../../../assets/diagramas/clases/24-21-2.svg)

La figura compara tres esquemas. El canal único concentra el trabajo y también el riesgo: si la tienda cambia una condición o suspende la cuenta, todas las ventas dependen de ella. El híbrido reparte: cuentas directas donde esperas vender más y un intermediario para el resto. El esquema todo directo da más control sobre precios y datos, a cambio de mantener varios paneles. La comparación deja de valer si se lee como una escala de mejor a peor: para quien publica un solo libro familiar, el canal único puede ser la decisión razonable.

Para elegir, mide cuatro cosas. **Ingreso neto esperado**, es decir, lo que te queda tras comisiones, impresión e impuestos retenidos; calcula con supuestos escritos, no con la cifra del anuncio. **Tiempo de mantenimiento**, porque cada panel tiene su propio calendario de cambios, sus informes y su soporte. **Control**, o sea, cuán rápido puedes corregir un precio o retirar un archivo. Y **dependencia**, que es cuánto perderías si ese canal desapareciera mañana.

Un intermediario cuesta dinero a cambio de tiempo. Si vendes pocas copias por canal, la comisión extra del agregador puede ser menor que el valor de las horas que te ahorra. Si vendes muchas en una tienda concreta, ahí compensa abrir cuenta directa. Puedes empezar con intermediario y migrar después, pero la migración tiene costos, como verás.

### Exclusividad: la casilla que cambia todo

Algunos programas ofrecen beneficios a cambio de que una edición, normalmente la digital, se venda o se lea solo en su ecosistema durante un periodo. En la clase KDP Select y exclusividad viste el mecanismo. Aquí importa su efecto sobre el mapa: si marcas exclusividad, en la fila del ebook todas las demás casillas deben decir «no se ofrece», incluida tu web. Y si tu texto apareció por entregas en una plataforma de lectura o en un boletín, hay que comprobar si esa muestra cuenta como distribución.

La exclusividad suele afectar a un formato y no a los demás, pero no lo supongas: léelo en las condiciones vigentes y anota la fecha. Y anota también la fecha de renovación, porque algunos programas se renuevan solos si no lo desactivas.

### Precios coherentes sin ser idénticos

Cada formato tiene su precio, y es razonable que difieran: la tapa dura cuesta más de producir. Lo que conviene evitar es que la **misma edición** aparezca con precios muy distintos en dos tiendas sin motivo. Algunas plataformas tienen reglas sobre el precio de tu libro en otros lugares, y en algunos países existen leyes de precio fijo del libro que obligan a vender al mismo precio en todos los puntos de venta durante un tiempo. Depende de la ley aplicable; averigua si te afecta.

Hay dos modelos de fijación que conviene distinguir. En uno, tú propones el precio de venta y la tienda te paga un porcentaje o una parte. En otro, tú fijas un precio de lista y ofreces un descuento al canal, y el vendedor decide el precio final. En el segundo no controlas lo que el comprador ve. Anota en tu esquema cuál aplica en cada casilla.

Las monedas añaden otra capa. Un precio convertido de forma automática puede quedar con una cifra extraña y moverse con el tipo de cambio. Muchas tiendas permiten fijar un precio por mercado. Define una regla: por ejemplo, «fijo los precios principales a mano y los demás se convierten, y los reviso cada trimestre». La regla concreta importa menos que tenerla escrita.

Cuidado con las promociones. Si bajas el ebook durante una semana en tu tienda principal y olvidas las otras, o si la tienda principal iguala un precio más bajo que detectó en otro sitio, el resultado puede ser un precio que no decidiste. Planifica las promociones con fechas de inicio y fin para todos los canales, y comprueba el retorno al precio normal.

### La ficha maestra

La **ficha maestra** es un documento propio, fuera de cualquier plataforma, con el dato oficial de cada campo: título y subtítulo exactos, nombre de autor tal como se escribe, descripción corta y larga, palabras clave, categorías, idioma, número de edición, fecha de publicación, ISBN por formato, precios, peso y medidas, biografía y enlaces.

Sirve por una razón mecánica. Si cada panel es la única copia de sus datos, el primer cambio deja versiones distintas y nadie sabe cuál es la buena. Con la ficha, el cambio se escribe una vez y después se propaga. La ficha también es lo que te permite abrir un canal nuevo en minutos y recuperar tu catálogo si pierdes una cuenta.

No todos los campos caben igual en todas partes. Las categorías usan sistemas distintos, los límites de caracteres varían y algunas tiendas no admiten formato en la descripción. Guarda en la ficha una versión corta y una larga, y anota las categorías elegidas en cada sistema. Coherentes no significa calcadas: significa que dicen lo mismo del mismo libro.

### Propagar un cambio

![Ciclo de mantenimiento: cambiar la ficha maestra, propagar el cambio, comprobar cada tienda, registrar y revisar periódicamente](../../../assets/diagramas/clases/24-21-3.svg)

El ciclo muestra el mantenimiento como una rutina: primero se cambia la fuente, después los canales, luego se mira la tienda como la ve un lector y finalmente se registra. La conclusión es que un cambio no está hecho cuando pulsas guardar, sino cuando lo ves publicado. Deja de valer para urgencias graves, como un archivo con un error que puede dañar a alguien o una infracción de derechos: en ese caso se retira primero lo que causa daño y se documenta después.

Los tiempos de actualización difieren. Una tienda puede reflejar el cambio en poco tiempo y un catálogo de librería tardar mucho más, o conservar una descripción antigua que copió de otra fuente. No prometas al lector que «ya está en todas partes». Comprueba con una lista y una fecha.

### Entrar y salir de un canal

Entrar parece fácil: subir archivos y aceptar condiciones. Antes de hacerlo, pregunta cómo se sale. ¿Se puede retirar el libro? ¿Queda la ficha visible como no disponible? ¿Se conservan las reseñas si vuelves a subirlo por otra vía? ¿Hay un plazo de permanencia? ¿Qué pasa con las ventas pendientes de pago? Las respuestas varían y conviene tenerlas por escrito.

La migración desde un agregador a una cuenta directa requiere una secuencia: preparar la cuenta directa y sus archivos, retirar en el agregador la tienda concreta, esperar a que la ficha antigua deje de estar activa y publicar la nueva. Hacerlo al revés crea el duplicado que querías evitar. Usa el mismo ISBN y los mismos datos, porque así la tienda tiene más posibilidades de reconocer el libro, pero no des por hecho que las reseñas se traspasan.

### Librerías y bibliotecas no son una casilla

Que un libro figure en el catálogo de un distribuidor no significa que una librería lo vaya a pedir. El librero mira el descuento, las condiciones de devolución, el plazo de entrega y si tiene lectores que lo pidan. Un libro impreso bajo demanda sin derecho a devolución y con descuento bajo puede estar «disponible» y ser poco atractivo para la tienda. Permitir devoluciones puede mejorar las posibilidades y también traerte cargos cuando los ejemplares regresan.

Las bibliotecas, por su parte, compran a través de proveedores y plataformas con reglas propias, y las de préstamo digital tienen modelos de licencia distintos de una venta. Si tu plan incluye bibliotecas, averigua qué proveedor usan las de tu zona. Los detalles se tratan en Distribuidores y mayoristas, en el bloque de cadena de suministro.

### La venta propia como canal

Vender desde tu web o en mano te da la relación directa con quien compra y un margen mayor por copia. También te da tareas que las tiendas hacen por ti: cobrar, entregar, atender devoluciones, proteger datos personales y cumplir obligaciones tributarias. Si recoges correos, necesitas consentimiento y una política de privacidad. La venta propia no es gratis: cambia comisión por trabajo y responsabilidad.

### Fichas que ya existen y que no creaste

Al revisar las tiendas puedes encontrar tu libro descrito de formas que no escribiste: una ficha antigua de una edición retirada, un vendedor de segunda mano que ofrece tu tapa blanda a un precio extraño, un catálogo que copió la descripción de hace un año. No todo está bajo tu control, y conviene separar los casos antes de reaccionar.

Si es una edición tuya descatalogada, lo normal es que la ficha permanezca como no disponible, porque los catálogos conservan memoria de lo que existió. Si es un ejemplar usado, quien lo compró puede revenderlo según la ley aplicable, y eso no es un fallo de tu distribución. Si es un vendedor que anuncia ejemplares nuevos a un precio alto, puede tratarse de un intermediario que pedirá la copia al mayorista solo cuando venda. Y si es una copia no autorizada de tu archivo, estás ante una infracción, que se gestiona por los canales de denuncia de la tienda y, si corresponde, con asesoría legal.

Anota cada hallazgo con su dirección, su fecha y su tipo. Así evitas pedir la retirada de algo legítimo y concentras el esfuerzo en lo que de verdad daña al lector o a ti.

### Versiones del archivo a través de los canales

La coherencia también es de contenido. Cuando corriges el interior, cada canal debe recibir el archivo nuevo, y mientras tanto convivirán lectores con versiones distintas. Para saber cuál es cuál, nombra tus archivos con un número de versión y la fecha, por ejemplo `huertos-ebook-v03`, y lleva una nota breve con lo que cambió. Dentro del libro, la página de créditos puede indicar la revisión.

Esto permite responder a un lector que informa de una errata: preguntas qué versión tiene y sabes si ya está resuelta. También impide un fallo discreto y frecuente, que es actualizar la tienda principal y dejar un intermediario sirviendo el archivo antiguo durante meses. Si la corrección es grande, hasta el punto de cambiar lo que el libro ofrece, ya no es una revisión silenciosa: valora si es una edición nueva, con su identificador y un aviso claro.

### Informes y conciliación

Cada canal informa ventas a su ritmo, con monedas, plazos de pago y deducciones distintos. Sin una hoja que los reúna no sabrás qué funciona. Usa columnas simples: fecha del informe, canal, edición, unidades, ingreso bruto, comisiones, impresión, retención, neto, moneda y fecha de pago. Al agregar por canal y por edición verás cuáles justifican su mantenimiento. Un canal que vende una copia al año y exige actualizaciones mensuales puede cerrarse sin culpa.

## Ejemplo guiado

Aplicamos todo a Tomás. Sus datos son inventados.

### Paso 1: inventario de derechos

Las fotos del huerto son suyas. Cuatro ilustraciones las encargó a Luciana Benítez con un acuerdo escrito que permite usarlas en «ediciones del libro, en cualquier formato, sin límite de tiempo». No dice nada de traducciones. Tomás anota la duda para consultarla antes de pensar en otro idioma. No hay textos ajenos extensos.

### Paso 2: ediciones e identificadores

Tiene tres ediciones: ebook, tapa blanda y tapa dura. Decide usar ISBN propios para los tres, porque quiere que la tapa blanda llegue a librerías por una segunda impresora. Deja en la ficha maestra un espacio para cada número.

### Paso 3: la cuadrícula

El primer borrador que escribe es este: «Ebook: tienda A directo y agregador a todas las tiendas. Tapa blanda: tienda A con distribución ampliada y distribuidor B. Tapa dura: tienda A».

Ese borrador tiene dos choques. En el ebook, el agregador volvería a enviar el libro a la tienda A. En la tapa blanda, la distribución ampliada de A y el distribuidor B competirían por los mismos catálogos de librería. La versión corregida queda así:

| Edición | Tienda A | Otras tiendas digitales | Librerías y bibliotecas | Web propia |
| --- | --- | --- | --- | --- |
| Ebook | Directo | Agregador, con la tienda A desmarcada | Agregador, si ofrece esa vía | No se ofrece el primer año |
| Tapa blanda | Directo, sin distribución ampliada | Llega por el distribuidor B | Distribuidor B | Presentaciones, copias compradas al impresor |
| Tapa dura | Directo | No se ofrece | No se ofrece | Presentaciones |

Las celdas «no se ofrece» tienen motivo anotado: la tapa dura es un producto de regalo con pocas ventas previstas, y mantenerla en más lugares no compensa todavía.

### Paso 4: precios

Tomás define una regla: el mismo precio de ebook en todas las tiendas, la misma cifra de tapa blanda en su moneda principal y conversiones revisadas cada tres meses. Para la tapa blanda con distribuidor, calcula el neto con el descuento que piensa ofrecer a librerías y comprueba que cubre la impresión. Si no la cubre, sube el precio de lista o reduce el descuento, sabiendo que lo segundo la hará menos atractiva.

### Paso 5: ficha maestra, antes y después

Antes, la descripción en la tienda A decía: «El mejor libro de huertos. Aprende todo». En el agregador decía: «Manual para cultivar en casa, con fotos». Son dos libros distintos a ojos de un lector.

Después, la ficha maestra fija una versión corta: «Cómo cultivar hortalizas en un balcón de pocos metros: macetas, riego y calendario, con fotografías del autor». La larga desarrolla lo mismo. Cada canal usa la versión que le cabe.

### Paso 6: ensayo de un cambio

Para probar el sistema, simula que detecta una errata en la portada interior. Escribe en el registro: archivo corregido, canales afectados (A directo para ebook, tapa blanda y tapa dura; agregador; distribuidor B), orden de subida, fecha y columna «visto en tienda». Al terminar descubre que no sabe cuánto tarda el distribuidor. Lo deja como pregunta para soporte, en vez de inventar un plazo.

### Un segundo caso: cuando la respuesta es simplificar

Valentina Ríos, también inventada, publicó una colección de cuentos y la activó en todas las vías que encontró. Un año después tiene cuatro paneles, tres descripciones distintas y casi todas sus ventas en una sola tienda. Los otros canales suman unas pocas copias.

Su primer impulso es cerrar todo menos esa tienda. Antes de hacerlo, revisa dos cosas. Una es que un canal pequeño puede tener un valor que la cifra no muestra: ahí compran unas lectoras de un país donde la tienda principal no opera bien. La otra es que cerrar un canal tiene pasos, y si lo hace sin orden quedarán fichas como no disponibles sin explicación.

Su decisión queda escrita así: mantiene la tienda principal directa, concentra el resto en un solo agregador, retira las dos cuentas directas que no rinden y revisa el esquema a los seis meses. Redacta además una condición de reapertura: si un canal retirado recibe peticiones repetidas de lectores, lo vuelve a estudiar. Simplificar no es renunciar a la distribución amplia, sino pagar solo el mantenimiento que puedes sostener.

## Práctica

**Taller: tu esquema de distribución.** Tiempo orientativo: unas dos horas y media. Materiales: la matriz de Comparativa de plataformas, tu tabla de identificadores, una hoja de cálculo y acceso a las páginas oficiales de condiciones.

1. (20 minutos) Haz el inventario de derechos en `derechos.md`: cada material ajeno, titular, soportes, territorios y plazo permitidos.
2. (15 minutos) Enumera tus ediciones y su ISBN o la decisión de no usarlo, con el motivo.
3. (30 minutos) Construye la cuadrícula edición por tienda. Ninguna casilla queda vacía.
4. (30 minutos) Lee las condiciones oficiales de dos canales y anota, en `condiciones.md`, lo relativo a exclusividad, precio y retirada, con fecha de consulta.
5. (25 minutos) Crea `ficha-maestra.md` con todos los campos, incluidas versión corta y larga de la descripción.
6. (20 minutos) Simula un cambio de precio y rellena `registro-cambios.md`.
7. (10 minutos) Reúne la cuadrícula, las reglas y el procedimiento en `esquema-distribucion.md`.

No abras cuentas ni aceptes condiciones para hacer el taller. Basta con leer las páginas públicas; donde algo solo se vea dentro de una cuenta, márcalo como pendiente.

## Ejercicios

### 1. Encuentra el duplicado

Una autora tiene su ebook en la tienda A de forma directa y en un agregador con «todas las tiendas» marcado. Escribe qué puede ocurrir y cómo corregirlo.

**Criterio de aceptación:** identificas la pareja edición y tienda repetida y propones una sola vía, con el orden de los pasos. **Pista:** piensa qué se retira primero.

### 2. Cuadrícula mínima

Haz la cuadrícula para un poemario que solo tiene ebook y tapa blanda, sin exclusividad.

**Criterio de aceptación:** todas las casillas dicen quién alimenta o por qué no se ofrece. **Solución comentada:** una respuesta válida usa directo en la tienda principal y agregador para el resto; lo importante es que la principal quede excluida del agregador.

### 3. Regla de precios

Escribe una regla de precio de cinco líneas que cubra moneda, revisión y promociones.

**Criterio de aceptación:** dice quién fija cada precio, cada cuánto se revisa y cómo se vuelve al precio normal tras una promoción. **Pista:** no olvides la fecha de fin.

### 4. Exclusividad y entregas

Un autor publicó tres capítulos en un boletín público y ahora quiere inscribir el ebook en un programa exclusivo. Describe qué debe comprobar.

**Criterio de aceptación:** planteas preguntas sobre muestra permitida, extensión, plazos y retirada, y no afirmas una respuesta sin leer las condiciones vigentes. **Solución comentada:** la respuesta correcta termina en «consultar y anotar la fecha», y prevé qué hacer si la muestra no está permitida.

### 5. Plan de salida

Redacta los pasos para pasar una tienda del agregador a una cuenta directa.

**Criterio de aceptación:** aparece la preparación previa, la retirada, la comprobación de que la ficha antigua no está activa, la publicación nueva y un aviso sobre reseñas no garantizadas. **Pista:** el orden es la mitad de la respuesta.

### 6. Canal que no rinde

Con una tabla inventada de doce meses, decide qué canal cerrar.

**Criterio de aceptación:** comparas neto y horas de mantenimiento, nombras un límite de tus datos y explicas qué te haría cambiar de opinión.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Dos fichas del mismo libro | Dos vías alimentan una tienda o dos ISBN describen una edición | Cuadrícula de una vía por casilla y decidir el ISBN antes |
| Precio inesperado en una tienda | Conversión automática, promoción sin cierre o igualación | Regla escrita, fechas de fin y revisión periódica |
| Sanción por exclusividad | El libro seguía disponible en otro sitio | Retirar antes de inscribir y comprobarlo en la tienda |
| Lomo descuadrado en la segunda imprenta | Se reutilizó la cubierta de otro papel | Plantilla propia y prueba física por impresor |
| Descripciones contradictorias | Cada panel se editó por separado | Ficha maestra como fuente única |
| Librería que no pide el libro | Descuento, devoluciones o plazo poco atractivos | Preguntar a libreros y revisar condiciones |
| Reseñas perdidas al migrar | Se dio por hecho que se traspasan | Consultar antes y aceptar el riesgo por escrito |

Los dos errores más caros son la exclusividad incumplida y el ISBN decidido tarde. El primero puede afectar a toda tu cuenta, no solo a un título. El segundo no se arregla cambiando un campo: obliga a crear una edición nueva y convivir con la antigua en catálogos que no puedes limpiar a voluntad. Ambos se previenen con el mismo gesto: leer las condiciones y completar la cuadrícula antes de subir el primer archivo.

## Autoevaluación

1. ¿Cuál es la unidad de decisión de un esquema de distribución?

<details><summary>Respuesta</summary>

La pareja edición y tienda. Para cada una debe haber una sola vía que entregue datos y archivos, o una decisión escrita de no ofrecerla.

</details>

2. ¿Por qué el ISBN se decide antes de abrir cuentas?

<details><summary>Respuesta</summary>

Porque un identificador asociado a una plataforma puede no servir para distribuir por otra, y cambiarlo después crea una segunda edición con su propia ficha.

</details>

3. ¿Estar disponible en un catálogo de librerías garantiza que una librería pida el libro?

<details><summary>Respuesta</summary>

No. La disponibilidad permite pedirlo; el librero valora descuento, devoluciones, plazo y demanda.

</details>

4. ¿Qué diferencia hay entre coherencia e identidad de metadatos?

<details><summary>Respuesta</summary>

Coherencia significa que todos describen el mismo libro sin contradecirse. No exige el mismo texto, porque los límites y sistemas de categorías cambian entre canales.

</details>

5. ¿Cuándo un agregador puede ser mejor que varias cuentas directas?

<details><summary>Respuesta</summary>

Cuando las ventas por canal son bajas y el tiempo de mantener varios paneles vale más que la comisión adicional. Se revisa si un canal crece.

</details>

6. ¿Cuál es el orden correcto al migrar una tienda desde un intermediario a una cuenta directa?

<details><summary>Respuesta</summary>

Preparar la cuenta y los archivos, retirar la tienda en el intermediario, comprobar que la ficha antigua no esté activa, publicar la nueva y registrar. Las reseñas no se dan por traspasadas.

</details>

7. ¿Qué revisarías antes de imprimir el mismo libro en dos empresas?

<details><summary>Respuesta</summary>

Que el ISBN sea propio, que ninguna opción de distribución se solape, que cada cubierta respete la plantilla y el lomo de su impresor, y que haya prueba física de ambos.

</details>

8. ¿Qué hace falta para decidir si un canal se mantiene?

<details><summary>Respuesta</summary>

Datos de ingreso neto por edición, horas de mantenimiento y el valor estratégico que no aparece en la venta, como llegar a bibliotecas. Con pocos datos conviene decir que la conclusión es provisional.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Distribución multicanal | Multichannel distribution o wide distribution | Venta de una obra por varias vías coordinadas |
| Canal directo | Direct channel | Tienda donde quien publica tiene cuenta propia y cobra de ella |
| Agregador | Aggregator | Intermediario que recibe un archivo y lo envía a varias tiendas |
| Ficha maestra | Master metadata record | Registro propio que actúa como fuente única de los datos del libro |
| Exclusividad | Exclusivity | Compromiso de no ofrecer una edición fuera de un ecosistema |
| Precio de lista | List price | Precio de referencia sobre el que se aplican descuentos al canal |
| Descuento comercial | Trade discount | Parte del precio de lista que se deja al vendedor |
| Conciliación | Reconciliation | Comparación y suma de informes y pagos de distintos canales |

## Evidencia y criterio de aceptación

El artefacto es `esquema-distribucion.md`, acompañado de la ficha maestra.

Lista de verificación:

- Cada edición tiene identificador o motivo para no tenerlo.
- La cuadrícula no tiene casillas vacías ni dos vías en una misma.
- Las exclusividades tienen fecha de inicio, renovación y salida.
- Hay reglas de precio con moneda, revisión y promociones.
- Cada condición consultada lleva fuente oficial y fecha; lo no comprobado está marcado como pendiente.
- Existe un procedimiento de cambio y uno de retirada.

Rúbrica:

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Lista de plataformas sin asignación por edición o con vías duplicadas |
| Suficiente | Cuadrícula sin choques, ficha maestra y reglas básicas de precio |
| Sólido | Además, condiciones fechadas, plan de migración, conciliación y motivos de cada ausencia |

## Límites

Esta clase no dice qué plataforma es mejor ni reproduce sus condiciones, porque cambian y no se reproducen en esta clase. Tampoco cubre la negociación con distribuidores tradicionales, que se trata en el bloque de cadena de suministro, ni la tributación, que es la clase siguiente.

Las convenciones varían: el precio fijo del libro existe en unos países y no en otros; las bibliotecas compran de formas distintas; los sistemas de categorías no son equivalentes. Lo jurídico depende de la ley aplicable y esto no es asesoría legal.

Si usas inteligencia artificial para adaptar descripciones a cada canal, revisa que no invente premios, cifras ni promesas, y decláralo con la plantilla de uso de IA. Comprueba las políticas de cada tienda sobre contenido generado por IA y anota la fecha.

Sobre accesibilidad: al elegir canales, comprueba que el EPUB conserve texto alternativo, orden de lectura y metadatos de accesibilidad, porque un intermediario puede convertir el archivo. Descarga o previsualiza el resultado cuando sea posible.

### ¿Tengo que estar en todas partes?

No. Cada canal cuesta atención. Es preferible un esquema pequeño que mantienes bien a uno amplio con datos viejos. Puedes crecer cuando tengas evidencia de demanda.

### ¿Puedo usar el mismo ISBN en dos impresores?

Si el ISBN es tuyo y el producto es la misma edición en el mismo formato, suele poder usarse, pero las condiciones de cada impresor y el criterio de tu agencia mandan. Verifícalo.

## Fuentes

- International ISBN Agency, manual de usuarios del ISBN. Qué respalda: asignación de identificadores por edición y formato. (oficial; verificada: https://www.isbn-international.org/sites/default/files/ISBN%20International%20Users%20Manual%20-%207th%20edition_absolutely_final.docx; consultada el 2026-12-25).
- EDItEUR, norma ONIX for Books. Qué respalda: estructura de los metadatos que se intercambian entre editores, distribuidores y tiendas. (verificada: https://www.editeur.org/8/ONIX/; consultada el 2026-12-25).
- Book Industry Study Group, encabezados temáticos BISAC. Qué respalda: existencia de un sistema de categorías comerciales. (ficha confirmada: https://www.editeur.org/151/Thema/; consultada el 2026-12-25; contenido no consultado; la página de EDItEUR confirma la existencia de las materias BISAC; el sitio de BISG bloqueó la consulta).
- EDItEUR, esquema temático Thema. Qué respalda: clasificación temática de uso internacional. (verificada: https://www.editeur.org/151/Thema/; consultada el 2026-12-25).
- Documentación de ayuda de Amazon KDP, IngramSpark y Draft2Digital. Qué respalda: condiciones de distribución, exclusividad y retirada de cada servicio; cambian y deben consultarse con fecha. (verificada: https://kdp.amazon.com/en_US/help/topic/G200798990 , https://www.ingramspark.com/how-it-works/distribute , https://draft2digital.com/terms-of-service/; consultada el 2026-12-25).
- W3C, EPUB Accessibility. Qué respalda: requisitos de accesibilidad de publicaciones EPUB. (verificada: https://www.w3.org/TR/epub-a11y-11/; consultada el 2026-12-25).

## Conexiones y siguiente paso

Esta clase se apoya en Comparativa de plataformas, en KDP Select y exclusividad, en ISBN, ASIN, sello y ediciones y en Territorios e idiomas. Más adelante, Distribuidores y mayoristas profundiza en la relación con librerías.

Cuando tu libro se venda en varios sitios, cobrarás desde varios países y con retenciones distintas. La clase siguiente, Impuestos y retenciones en plataformas, ordena qué documentos guardar y qué preguntar a un contador.

---

<div align="center">

**[← Clase 24.20](../../24/20/README.md) · [📘 Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.22 →](../../24/22/README.md)**

[⏮ Bloque 23](../../../partes/23-premios-literarios-certamenes-internacionales-y-oportunidade.md) · [Bloque 25 ⏭](../../../partes/25-software-y-produccion-editorial.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
