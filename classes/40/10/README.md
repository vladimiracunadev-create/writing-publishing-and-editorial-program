<div align="center">

# 📗 Clase 40.10 — Ebooks y distribución digital

**Bloque 40 · Cadena de suministro, distribución y ventas · clase 10 de 16**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 40.09](../../40/09/README.md) · [📘 Bloque 40](../../../partes/40-cadena-de-suministro-distribucion-y-ventas.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 40.11 →](../../40/11/README.md)**

[⏮ Bloque 39](../../../partes/39-direccion-y-gerencia-editorial.md) · [Bloque 41 ⏭](../../../partes/41-marketing-del-libro-y-comunidad.md)

</div>

---

**Roles que más usan esta parte:** [Gerente comercial y de ventas](../../../roles/gerente-comercial-ventas.md) · [Especialista en preprensa y producción gráfica](../../../roles/especialista-preprensa.md) · [Analista de datos editoriales](../../../roles/analista-datos-editoriales.md) · [Librero/a](../../../roles/librero.md) · [Organizador/a de ferias y festivales](../../../roles/organizador-ferias-festivales.md)

## Antes de empezar

En Exportación e importación de libros viste el costo de llevar ejemplares a otro país. El libro digital no viaja en cajas ni pasa por la aduana con su peso, pero necesita igualmente alguien que lo entregue, lo describa, lo venda y rinda cuentas. En Cadena del libro: autor a lector dijimos que el digital no elimina la cadena, sino que cambia su forma. Ahora vas a recorrerla.

El caso ficticio es el de *Huertos en poco espacio*, de la editorial Faro Chico. La editorial quiere una edición electrónica además de la impresa: que se pueda comprar en tiendas, pedir en bibliotecas y vender desde su web. El libro tiene calendarios, fichas con tablas e ilustraciones, lo que complica la conversión. Las condiciones económicas de este caso son supuestos; las de las plataformas reales cambian y deben verificarse.

Vas a producir `plan-digital.md`: un plan de distribución digital de un título con canales, formatos y metadatos.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Elegir formatos de archivo según el contenido y los canales.
2. Comparar la carga directa en tiendas con el uso de un agregador.
3. Describir los modelos de venta, licencia y préstamo en el mundo digital.
4. Preparar metadatos coherentes, incluidos identificador, precios por territorio y accesibilidad.
5. Explicar qué hace el DRM, qué no hace y qué consecuencias tiene para quien lee.
6. Planificar la comprobación y el mantenimiento de las fichas tras publicar.

## Por qué importa

Publicar en digital parece cuestión de subir un archivo. Y lo es, la primera vez. Después llegan las preguntas: la tabla se rompe en el teléfono, una tienda rechaza el archivo, el precio en otra moneda quedó absurdo, el libro aparece sin autora, una biblioteca pide un modelo de licencia que no habías pensado. Cada canal tiene sus reglas y sus plazos.

Lo más caro suele ser la incoherencia. Si la descripción, el precio o el identificador difieren entre canales, los compradores se confunden y los reportes no se pueden sumar. Un solo dato mal cargado puede dejar el libro fuera de una tienda durante días.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Formato | El archivo define cómo se muestra el contenido | Afecta lectura, accesibilidad y aceptación |
| Agregador | Envía a varias tiendas desde una carga | Ahorra trabajo y añade un intermediario |
| Licencia | Define qué puede hacer quien compra o presta | Determina ingresos y experiencia |
| Metadatos | Datos que describen y venden | Deciden visibilidad y coherencia |
| DRM | Restricciones técnicas de uso | Equilibra protección y comodidad |

## La idea, paso a paso

### Qué se distribuye

En digital se distribuye un **archivo**, o el acceso a un archivo, junto con sus datos y un derecho de uso. El comprador no recibe un objeto que pueda revender como un libro de papel; recibe normalmente una licencia con condiciones. Esa diferencia recorre toda la clase.

El mismo contenido puede venderse como archivo descargable, como acceso en la plataforma de una tienda, como préstamo de biblioteca o como parte de una suscripción. Cada forma tiene un precio, una duración y un reporte distintos.

### Impreso y digital: dos productos, una obra

La tentación es pensar la edición digital como una copia sin costo del libro impreso. Es más útil tratarla como un segundo producto de la misma obra. Tiene su propio archivo, su identificador, su precio, su ficha, sus reseñas y su calendario. Puede llegar a lectores distintos: quien vive lejos de una librería, quien necesita agrandar la letra, quien compra por impulso de noche o quien lee mientras trabaja en el balcón.

También puede restar ventas al impreso o sumar. No hay una respuesta general, y los estudios disponibles dependen del mercado y del periodo. Lo que puedes hacer es observar tu caso: comparar ventas por formato en el tiempo y preguntar a tus lectores. Y decidir el formato digital por su utilidad, no porque cueste poco subirlo. Para un libro práctico como *Huertos*, la pregunta es si alguien consultará el calendario en el teléfono mientras siembra. Si la respuesta es sí, la adaptación vale el trabajo.

### Formatos

Los formatos principales del libro electrónico son dos en la práctica de muchas editoriales. **EPUB**, un formato abierto basado en tecnologías web, permite que el texto **se adapte** a la pantalla y al tamaño de letra: es el texto refluible. La especificación EPUB 3.3 es una recomendación del W3C; al consultarla para esta clase, la página mostraba la fecha del 13 de enero de 2026. El **PDF** conserva la página tal como se diseñó, útil en libros muy visuales, pero incómodo en pantallas pequeñas y con más barreras de accesibilidad si no está bien preparado.

Existe además el EPUB de **diseño fijo**, que mantiene posiciones, para libros infantiles ilustrados o cómics, a costa de perder parte de la adaptación. Algunas plataformas convierten los archivos a sus propios formatos.

Para *Huertos*, el texto es adecuado para EPUB refluible. Las tablas de calendario son el problema: una tabla de doce columnas se vuelve ilegible en un teléfono. La solución es rediseñarla, por ejemplo una lista por mes, no fotografiar la tabla e insertarla como imagen, porque una imagen de texto no se puede agrandar bien ni leer con un lector de pantalla.

### Adaptar el contenido no es copiar la maqueta

La edición impresa organiza la información en páginas fijas: una figura junto al párrafo que la explica, una tabla a doble página, una nota al margen. En una pantalla que se reorganiza nada de eso está garantizado. Antes de convertir, haz un **inventario de elementos problemáticos**: tablas anchas, columnas, cuadros flotantes, texto dentro de imágenes, referencias como «en la página 42», sangrías que significan algo, color que transmite información y tipografías con signos especiales.

Para cada elemento decide una solución. «Véase la página 42» se convierte en un enlace a la sección. El color que distingue plantas de sol y de sombra necesita además una palabra o un símbolo con texto. Un diagrama de la maceta lleva texto alternativo que dice lo que enseña, no «imagen de una maceta». Una ficha de planta en dos columnas puede convertirse en una lista con etiquetas: luz, riego, siembra, cosecha.

Este inventario tiene un costo en horas, y conviene calcularlo antes de prometer una fecha. Un libro de prosa corrida se convierte en poco tiempo; un libro práctico con muchas fichas puede exigir rehacer parte del contenido. Si el presupuesto no alcanza, es mejor una edición digital más sencilla y correcta que una que imita la impresa y falla.

### La calidad del archivo

Un buen archivo tiene una **estructura** con encabezados reales, un **índice navegable**, **texto alternativo** en las imágenes que aportan información, idioma declarado, enlaces que funcionan y tablas simples. Se **valida** con una herramienta que comprueba el formato, como EPUBCheck para EPUB, y además se **prueba** abriéndolo en al menos dos aplicaciones y en una pantalla pequeña, porque un archivo puede ser válido y verse mal.

La conversión automática desde el diseño impreso suele arrastrar saltos de línea, guiones de corte y números de página sueltos. Revisar el texto completo del EPUB, no solo la portada, es parte del trabajo.

### Cómo probar un archivo

La validación automática revisa la estructura del formato, no la experiencia. Una prueba humana mínima recorre una lista: abrir en un teléfono y en una pantalla grande; aumentar la letra al máximo; cambiar el fondo a oscuro; usar el índice para saltar entre capítulos; tocar varios enlaces; mirar las imágenes; revisar la primera y la última página de cada capítulo; escuchar un fragmento con un lector de pantalla si es posible.

Anota los fallos con su ubicación, corrígelos en el origen y vuelve a generar el archivo. Si corriges a mano el archivo final y luego lo regeneras, perderás los cambios. Numera cada versión y guarda cuál se envió a cada canal, para saber qué tiene cada comprador cuando aparezca una reclamación.

Una prueba con otra persona descubre cosas que tú no ves. Pídele una tarea concreta, como encontrar cuándo sembrar lechuga, y observa sin ayudar. Si tarda o se rinde, el problema está en el archivo y no en ella.

### La accesibilidad no es un extra

Un libro digital **accesible** puede leerse con lector de pantalla, ampliarse, navegar por secciones y entender las imágenes. Existen pautas y metadatos para declarar características de accesibilidad. En la Unión Europea, la Directiva 2019/882, conocida como Ley Europea de Accesibilidad, incluye los libros electrónicos entre los productos y servicios que debe cubrir, con aplicación desde 2025 y con excepciones, entre ellas para algunas microempresas. Verifica la norma vigente y su transposición en el país donde vendas; esto no es asesoría legal.

Más allá de la ley, un archivo accesible sirve a más lectores. Declara solo lo que hayas comprobado. Anunciar «accesible» un archivo sin textos alternativos engaña precisamente a quien más necesita la información.

### Canales: tiendas, bibliotecas y venta directa

Los canales habituales son las **tiendas de libros electrónicos** de plataformas y librerías, las **plataformas de préstamo** para bibliotecas, las **suscripciones** de lectura y la **venta directa** desde la web de la editorial, que exige entregar el archivo y decidir cómo proteger. Cada uno tiene requisitos de formato, portada, metadatos y cobro.

### Cuentas, impuestos y pagos

Abrir un canal no es solo subir un archivo. Se suele pedir identificar a la persona o empresa, declarar datos tributarios, indicar una cuenta para cobrar y aceptar las condiciones. En plataformas extranjeras pueden existir formularios fiscales y retenciones en origen, cuyos efectos dependen de tu país y de los acuerdos entre Estados. Consúltalo con un contador antes, porque una retención mal entendida cambia el ingreso real por venta.

Decide quién es el titular de las cuentas: la editorial y no una persona particular, para que el catálogo no dependa de la contraseña de alguien que puede irse. Activa las medidas de seguridad disponibles, guarda el acceso en un lugar controlado y lleva una lista de canales, usuarios autorizados y fecha de aceptación de condiciones. Cuando las condiciones cambien, alguien debe leerlas.

Los pagos pueden tener un mínimo para emitirse. Con pocas ventas en muchos canales, parte del dinero puede quedar retenido mucho tiempo en cada uno. Es otra razón para no abrir más canales de los que puedes atender.

### Carga directa y agregadores

La **carga directa** significa abrir una cuenta en cada tienda y subir allí el libro. Se tiene más control, acceso a promociones propias y, a veces, mejor porcentaje, a cambio de gestionar muchas cuentas, pagos, impuestos y reportes. El **agregador** recibe el archivo y los datos una vez y los distribuye a varias tiendas y bibliotecas; cobra una comisión o un porcentaje y actúa como intermediario, con sus plazos. Las clases Draft2Digital y Smashwords y Streetlib y otros agregadores, en Autopublicación y plataformas online, comparan proveedores concretos.

Una combinación frecuente es subir directamente a la tienda con más ventas esperadas y usar un agregador para las demás. Cuida que no se duplique la oferta en la misma tienda: dos fichas del mismo libro dividen reseñas y confunden. Las plataformas suelen tener reglas sobre exclusividad y sobre qué hacer con títulos ya publicados.

![Comparación entre cargar el libro directamente en cada tienda y usar un agregador que lo envía a varias](../../../assets/diagramas/clases/40-10-2.svg)

La comparación resume el intercambio central: control frente a trabajo. Sostiene que la decisión depende del número de canales y del tiempo disponible. No indica que un agregador llegue a todas las tiendas ni que la carga directa sea siempre posible en todos los países.

### El tiempo de cada canal

Cada canal tiene su propio ritmo. Algunas tiendas publican en pocas horas; otras tardan días o semanas, sobre todo las que pasan por un intermediario. Un cambio de precio puede aparecer en una antes que en otra, y por unos días el libro tendrá precios distintos. Para un lanzamiento, carga con anticipación y con fecha de publicación programada cuando el canal lo permita, y deja margen para corregir.

La **preventa digital** existe en algunas plataformas, con reglas propias sobre qué archivo subir y hasta cuándo se puede cambiar. Léelas antes, porque un incumplimiento puede tener consecuencias para tu cuenta. Sincroniza las fechas con la edición impresa o explica la diferencia.

Lleva un calendario de canales con tres columnas: fecha de envío, fecha de publicación comprobada y problemas pendientes. Después de dos o tres títulos sabrás cuánto tarda realmente cada uno, que es más útil que cualquier promesa de plazo.

### Precio y regalías

El precio digital no se calcula como el impreso: no hay impresión ni flete, pero sí conversión, control, comisiones y soporte. Cada plataforma fija porcentajes y condiciones. Por ejemplo, la ayuda de Amazon KDP consultada para esta clase describe dos opciones de regalía para libros electrónicos, 35 % y 70 %, con requisitos adicionales para la segunda, entre ellos que el precio sea al menos un 20 % inferior al de la edición en papel en Amazon, y descuenta en el 70 % un costo de entrega según el tamaño del archivo. Las condiciones pueden haber cambiado cuando leas esto; verifícalas.

Calculemos con supuestos: precio 8.000, plataforma que paga 60 % del precio sin impuestos, sin más cargos: 4.800 por venta. Si la regalía de la autora en digital fuera 25 % de lo que recibe la editorial, son 1.200 y quedan 3.600. No hay costo de impresión, pero sí el de convertir y mantener: si la conversión cuesta 180.000, hacen falta 50 ventas para recuperarla. La base de la regalía depende del contrato.

Los **precios por territorio** importan. Muchas plataformas permiten fijar el precio en cada moneda o convertir automáticamente. La conversión automática puede producir cifras poco naturales o incompatibles con leyes de precio fijo que incluyan el libro electrónico en algunos países; por ejemplo, México extendió su precio único al libro electrónico en una reforma, según las fuentes secundarias que hallamos. Verifica la ley del país de destino.

### Modelos de acceso

La compra por un lector suele dar acceso permanente según las condiciones de la tienda. En bibliotecas, los modelos varían. La documentación de OverDrive para desarrolladores, consultada para esta clase, describe que los editores determinan cómo circula el contenido y menciona, entre otros: un ejemplar para un usuario a la vez, sin vencimiento; acceso medido, que expira por tiempo o por préstamos; pago por préstamo; y suscripción. Las condiciones de cada plataforma cambian.

![Cuatro cuadrantes que cruzan acceso permanente o temporal con un lector a la vez o varios simultáneos](../../../assets/diagramas/clases/40-10-3.svg)

El cuadro ordena los modelos por dos preguntas: cuánto dura y cuántos pueden leer a la vez. Ayuda a entender por qué un precio de biblioteca puede ser distinto al de venta. No agota las variantes, como paquetes por aula o licencias de campus, ni define derechos concretos: eso lo hace cada contrato.

### Suscripciones y pago por uso

En las suscripciones de lectura, quien paga una cuota accede a un catálogo, y el editor cobra según reglas de la plataforma, que pueden basarse en páginas leídas, tiempo, préstamos o una parte de un fondo común. Los ingresos por libro son difíciles de predecir y pueden cambiar cuando la plataforma cambia sus fórmulas. Además, algunas exigen o premian exclusividad, lo que limita los otros canales.

Antes de entrar, pregunta cómo se calcula el pago, con qué frecuencia se informa, si puedes retirar el título y con cuánto aviso, qué exclusividad se pide y qué dice tu contrato con la autora sobre este tipo de explotación. No todos los contratos antiguos previeron estas formas de ingreso. Si no está claro, aclara antes de publicar.

Una manera prudente de evaluar es elegir un título, fijar un periodo y comparar ingreso y ventas con los meses anteriores, teniendo presente que la temporada y la promoción también cambian los resultados.

### DRM

**DRM** significa gestión digital de derechos: medidas técnicas que restringen la copia o el uso de un archivo, por ejemplo ligándolo a una cuenta. Puede dificultar la copia masiva y la piratería casual, pero no la impide del todo, y puede complicar la lectura legítima, incluida la de personas que usan tecnologías de apoyo o cambian de dispositivo. Hay alternativas como la marca de agua personalizada, que identifica al comprador sin bloquear el archivo.

La decisión es editorial y contractual. Considera quién es tu público, qué pide la autora, qué permite cada tienda y qué costo tiene. Y escríbela, porque cambiarla después puede no ser sencillo.

### Identificadores y metadatos

Cada **formato** del libro que se vende por separado suele llevar su propio identificador: el ISBN de la rústica no es el del EPUB. Algunas plataformas asignan además sus códigos internos. Lleva una tabla que relacione cada identificador con formato, edición y canal.

Los **metadatos** digitales incluyen título, subtítulo, autora, colaboradores, editorial, descripción, materias, palabras clave, idioma, fecha, precio por territorio, territorios de venta, formato, características de accesibilidad y portada. El estándar **ONIX for Books**, mantenido por EDItEUR, permite enviar esta información de forma estructurada entre editoriales, distribuidores y minoristas; su versión 3.1 tiene la revisión 3.1.3, según la página consultada. No necesitas escribirlo a mano: muchas herramientas y distribuidores lo generan, pero conviene entender que cada campo tiene un significado.

El **registro maestro** evita el caos: una sola hoja donde se corrige primero y desde donde se actualizan los canales. La clase Metadatos, identificadores y descubribilidad desarrolla los campos.

### El recorrido de publicación

![Secuencia de seis pasos de la distribución digital: preparar el archivo, validarlo, describirlo, entregarlo, comprobar la publicación y cobrar reportes](../../../assets/diagramas/clases/40-10-1.svg)

La secuencia recuerda que publicar no termina al entregar. La comprobación de la ficha publicada es un paso propio: las tiendas pueden tardar, recortar la descripción, cambiar la categoría o mostrar el precio anterior. No representa los tiempos, que varían de horas a semanas según el canal.

### Reportes y conciliación

Cada canal informa a su manera: unos en unidades, otros en importes, unos en la moneda del comprador y otros convertidos, con plazos de semanas o meses. El agregador entrega un reporte que ya resume varias tiendas, a veces con menos detalle. Para conciliar necesitas un formato propio con columnas comunes: periodo de venta, periodo de pago, canal, identificador, unidades, ingreso bruto, comisión, ingreso neto, moneda y tasa de cambio usada.

Compara lo informado con lo que efectivamente llega a tu cuenta. Las diferencias pueden deberse a impuestos retenidos, umbrales mínimos de pago o conversión de moneda. Los umbrales significan que algunas ventas pequeñas quedan acumuladas sin pagarse hasta superar un monto. Ten presente que un reporte de ventas puede corregirse después por devoluciones.

Sobre esta base se calcula la regalía. La clase Datos de ventas: fuentes y uso se ocupa de unificar estas fuentes; aquí basta con no perder ningún archivo original y con nombrarlos por canal y periodo.

### Mantener

Un título digital se corrige, cambia de precio, recibe nuevas reseñas y puede necesitar un archivo actualizado. Define quién revisa cada canal y cada cuánto. Al publicar una corrección, comprueba que los compradores anteriores la reciban según las reglas de la plataforma, que no siempre actualiza automáticamente. Y al retirar un título, por fin de derechos, hazlo en todos los canales y anota la fecha.

### La portada y la descripción en pantalla pequeña

En una tienda digital la cubierta se ve del tamaño de un sello. Un título fino o un subtítulo largo se vuelven ilegibles. Prueba la imagen reducida en el teléfono antes de subirla y, si no se lee, adapta la composición para la versión digital. Las plataformas publican requisitos de tamaño y proporción; consúltalos vigentes.

La descripción también se corta. Las primeras líneas son las que aparecen antes de pulsar «ver más», así que deben decir para quién es el libro y qué resuelve, sin empezar por la biografía ni por una cita. Para *Huertos*: «¿Tienes un balcón o una ventana con sol? Aprende qué sembrar en cada estación y cómo cuidar veinte plantas en macetas». Lo demás puede venir después.

Las muestras gratuitas suelen mostrar el comienzo del archivo. Si el libro abre con muchas páginas de créditos, dedicatoria e índice largo, quien mira la muestra no llegará al contenido. Ordena el comienzo pensando en esa lectura, respetando las convenciones que exige el canal.

### Venta directa de archivos

Vender el EPUB desde tu web es tentador: casi sin costos variables. Pero implica entregar de forma segura, resolver descargas fallidas, ayudar con la instalación en distintos lectores, emitir documentos y cumplir las normas sobre contenidos digitales, que pueden tratar la devolución de forma distinta al libro impreso. Calcula el soporte: un minuto de explicación por venta es mucho cuando hay cientos.

### Qué hacer cuando algo falla en una tienda

Tarde o temprano aparecerá un problema: el libro no se publica, se publica con datos antiguos, desaparece sin aviso o un comprador dice que no puede abrirlo. Conviene tener un orden de actuación. Primero, comprueba tú el síntoma y toma una captura con fecha. Segundo, revisa tu registro maestro y el último envío: muchos errores están en el dato de origen. Tercero, mira si la plataforma envió un aviso a la cuenta o al correo. Cuarto, escribe al soporte del canal o del agregador con el identificador, lo esperado, lo observado y las pruebas. Quinto, anota la respuesta y la fecha de la próxima revisión.

Evita cambiar varias cosas a la vez, porque no sabrás cuál resolvió el problema. Y no subas un archivo nuevo para forzar una actualización sin saber qué efecto tendrá sobre quienes ya compraron o sobre las reseñas. Si el fallo es del archivo, corrígelo en el origen, valida, prueba y solo entonces vuelve a enviar. Si un lector escribe directamente, respóndele con una solución posible y un plazo, sin culpar a la tienda aunque el origen esté allí.

## Ejemplo guiado

### Caso 1: el plan de Huertos

Todo es ficticio.

**Paso 1, contenido.** Rediseña el calendario: en vez de tabla de doce columnas, una lista por estación con las plantas de cada mes. Añade texto alternativo a las ilustraciones que enseñan, como la de la maceta con drenaje.

**Paso 2, formato.** EPUB refluible, validado y probado en teléfono y en un lector con letra grande.

**Paso 3, identificador.** ISBN propio para el EPUB, anotado junto al de la rústica.

**Paso 4, canales.** Carga directa en la tienda con más ventas esperadas, agregador para otras tiendas y plataforma de bibliotecas, y sin venta directa en el primer semestre para no sumar soporte.

**Paso 5, precio.** 8.000 u.m. donde sea posible; precios por país revisados a mano en los tres mercados principales.

**Paso 6, DRM.** Lo decide con la autora: sin DRM fuerte donde la tienda lo permita, con aviso de uso personal. Se deja por escrito.

**Paso 7, comprobación.** A los tres días se busca el libro por título, autora y «huerto en balcón» en cada tienda.

### Caso 2: la ficha rota

Muestra ficticia de lo encontrado: la tienda muestra «Huertos en poco espacio», autora «Mardones, E.», sin descripción, en la categoría «Agricultura industrial», precio 8.000 en una moneda y un número extraño en otra. Se corrige en el registro maestro, se reenvía y se anota la fecha. Cinco días después la categoría sigue mal: se escribe al soporte de la tienda con el identificador y la captura. El caso enseña que corregir requiere seguimiento, no solo envío.

### Caso 3: elegir el modelo para bibliotecas

Caso ficticio. Una red de bibliotecas pide *Huertos* en digital. La plataforma ofrece dos opciones: comprar un ejemplar de uso perpetuo, un lector a la vez, a un precio supuesto de 16.000, o una licencia de 24 meses, hasta 26 préstamos, a 9.000. La editorial recibe en ambos casos el 60 %.

**Paso 1, ingreso.** La perpetua deja 9.600 una vez; la medida, 5.400 cada vez que la biblioteca vuelva a comprarla.

**Paso 2, uso probable.** Si el libro se presta mucho, 26 préstamos pueden agotarse en menos de dos años y la biblioteca recompraría; si se presta poco, la licencia vence sin usarse del todo y quizá no se renueve.

**Paso 3, público.** A las bibliotecas pequeñas les puede convenir el precio menor; a las grandes, la permanencia. No hay datos propios de préstamo.

**Paso 4, decisión.** Ofrecer ambos si la plataforma lo permite, con revisión a los doce meses y sin presupuestar recompras hasta verlas. La autora recibe la explicación de que los ingresos de biblioteca dependen de decisiones de cada red y no pueden anticiparse.

El ejercicio muestra que el precio de un modelo solo tiene sentido junto con su duración y su límite de uso.

## Práctica

### Taller: plan de distribución digital

**Materiales.** Un título real o simulado, un archivo de prueba o su maqueta, una hoja de cálculo y las páginas de ayuda vigentes de las plataformas que elijas.

**Tiempo.** Unos 120 minutos.

1. **Contenido (20 min).** Revisa qué elementos se romperán en pantalla pequeña y cómo los adaptas.
2. **Formato y calidad (20 min).** Elige formato y escribe tu lista de comprobación, con accesibilidad.
3. **Canales (20 min).** Tres canales, con forma de carga, condiciones consultadas y fecha.
4. **Metadatos (30 min).** Completa la ficha maestra y los identificadores.
5. **Precios y territorios (15 min).** Precio por país principal y justificación.
6. **DRM y mantenimiento (15 min).** Decisión y calendario de revisión.

**Entregables.** `plan-digital.md` y `metadatos-digital.csv`.

### Prueba de lectura

Pide a otra persona que abra el archivo en su teléfono, aumente la letra y busque la ficha de una planta. Anota dónde se atasca.

## Ejercicios

### 1. Elegir formato

Para un recetario con fotos grandes, un ensayo y un cómic, di qué formato usarías.

**Criterio de aceptación:** una razón por caso. **Solución comentada:** el ensayo, EPUB refluible; el cómic, diseño fijo; el recetario depende de la maqueta: si las recetas se leen en la cocina con el teléfono, mejor refluible con fotos adaptadas.

### 2. Recuperar la conversión

Conversión 240.000, margen por venta 3.200. ¿Cuántas ventas?

**Criterio:** cálculo. **Solución:** 75.

### 3. Ficha maestra

Escribe la ficha de tu título con al menos doce campos.

**Criterio:** identificadores por formato y descripción corta y larga. **Pista:** incluye accesibilidad.

### 4. Comparar canales

Compara carga directa y agregador con tus horas y una comisión supuesta del 10 % sobre lo que paga la tienda.

**Criterio:** números y razón. **Pista:** el 10 % de 4.800 son 480 por venta; compáralo con las horas ahorradas.

### 5. Préstamo

Explica a la autora en cinco líneas qué diferencia hay entre venta a lector y licencia a biblioteca.

**Criterio:** sin jerga y sin prometer ingresos.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Tabla ilegible en el teléfono | Se trasladó la maqueta impresa | Rediseñar para refluible |
| Rechazo de la tienda | Archivo no válido o portada incorrecta | Validar y revisar requisitos |
| Dos fichas del mismo libro | Carga directa y agregador en la misma tienda | Elegir una vía por tienda |
| Precios absurdos en el extranjero | Conversión automática sin revisión | Fijar precios principales |
| Reportes que no suman | Identificadores mezclados | Tabla de identificadores |
| «Accesible» sin serlo | Declaración no comprobada | Probar antes de declarar |

El error más grave es publicar sin probar el archivo como lo leería un comprador. Lo demás se corrige con un reenvío; una mala experiencia produce reseñas que permanecen. El más persistente es la incoherencia de datos: aparece cuando cada canal se edita a mano por separado y nadie sabe cuál es la versión correcta.

## Autoevaluación

**1. ¿Qué diferencia hay entre EPUB refluible y PDF?**

<details><summary>Respuesta</summary>

El EPUB refluible adapta el texto a la pantalla y al tamaño de letra; el PDF conserva la página diseñada y suele leerse mal en pantallas pequeñas.

</details>

**2. ¿Qué aporta y qué quita un agregador?**

<details><summary>Respuesta</summary>

Ahorra cargas y gestiones; añade comisión, plazos y menos control sobre cada tienda.

</details>

**3. ¿Por qué cada formato puede necesitar su identificador?**

<details><summary>Respuesta</summary>

Porque son productos distintos en la cadena y deben poder pedirse, venderse y reportarse por separado.

</details>

**4. ¿Qué no hace el DRM?**

<details><summary>Respuesta</summary>

No impide por completo la copia, ni sustituye una buena oferta; además puede dificultar usos legítimos.

</details>

**5. ¿Qué es un modelo de un ejemplar, un usuario?**

<details><summary>Respuesta</summary>

La biblioteca presta a una persona a la vez cada copia adquirida; para más lectores simultáneos necesita más copias.

</details>

**6. ¿Qué compruebas después de publicar?**

<details><summary>Respuesta</summary>

Que la ficha aparezca, con autora, descripción, categoría, precio y portada correctos, y que el archivo se abra bien.

</details>

**7. ¿Puede el precio de Amazon KDP citado darse por vigente?**

<details><summary>Respuesta</summary>

No sin verificar; es una condición comercial que cambia. Debe consultarse en la página vigente con fecha.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| EPUB | EPUB | Formato abierto de publicaciones digitales basado en tecnologías web. |
| Refluible | reflowable | Texto que se reorganiza según pantalla y tamaño de letra. |
| Diseño fijo | fixed layout | Publicación que conserva la posición de sus elementos. |
| Agregador | aggregator | Intermediario que envía un título a varias tiendas. |
| DRM | digital rights management | Restricciones técnicas de uso y copia. |
| Metadatos | metadata | Datos que describen, venden y localizan un producto. |
| Licencia | license | Permiso de uso con condiciones. |
| Texto alternativo | alt text | Descripción textual de una imagen para quien no la ve. |

## Evidencia y criterio de aceptación

El artefacto es `plan-digital.md` con `metadatos-digital.csv`: plan de distribución digital de un título con canales, formatos y metadatos.

Lista de verificación:

- Formato elegido con razones y adaptaciones de contenido.
- Lista de comprobación de calidad y accesibilidad.
- Canales con forma de carga y condiciones fechadas.
- Metadatos completos e identificadores por formato.
- Precio por territorio y decisión de DRM.
- Calendario de comprobación y mantenimiento.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Formato | Sin razón | Adecuado al contenido | Probado en dispositivos |
| Canales | Lista | Condiciones y fechas | Análisis de duplicidad y trabajo |
| Metadatos | Incompletos | Coherentes | Registro maestro y plan de cambios |

## Límites

No se enseña a producir un EPUB ni a programar. Las condiciones de tiendas, agregadores y bibliotecas cambian; verifícalas. Las cifras del caso son inventadas, salvo lo que se atribuye a páginas consultadas.

La fiscalidad de las ventas digitales, los precios obligatorios, la accesibilidad y las licencias dependen de la ley aplicable; no es asesoría legal. En ética, no declares funciones que el archivo no tiene. Si usas inteligencia artificial para textos alternativos o descripciones, revisa cada una contra la imagen y el libro: un texto alternativo inventado engaña a quien no puede comprobarlo. Declara su uso.

### ¿Qué pasa con la edición digital si termina el contrato?

Depende de lo pactado. Lo habitual es retirar el título de los canales a partir del fin de los derechos, pero los lectores que ya compraron pueden conservar el acceso según las condiciones de cada tienda, y las bibliotecas, según su licencia. Prevé en el contrato con la autora qué ocurre con las copias ya vendidas, con los reportes que lleguen después y con el plazo para retirar el archivo de todas partes, y lleva una lista de dónde está publicado para no olvidar ninguno.

### ¿Se necesita un ISBN para el digital?

Depende del canal y de la norma del país. Algunas tiendas no lo exigen y asignan un código propio, pero sin identificador estándar es más difícil seguir el título entre canales y venderlo a bibliotecas o distribuidores. Consulta a la agencia ISBN de tu país.

### ¿Qué hago con las erratas que aparecen después?

Acumúlalas en un solo documento con su ubicación y decide cuándo publicar una versión corregida, salvo que alguna cambie el sentido o la seguridad de una instrucción, en cuyo caso conviene actuar de inmediato. Cada actualización pide validar y probar de nuevo, subir a todos los canales y anotar el número de versión. Comunica a quienes compraron en tu web cómo obtener el archivo corregido. En la edición impresa esas mismas erratas esperan a la siguiente reimpresión, así que anota en el registro qué correcciones lleva cada versión de cada formato, para que nadie confunda cuál es la vigente.

### ¿Cada cuánto reviso las fichas?

Al publicar, a la semana y, después, con un ritmo que puedas cumplir, por ejemplo cada trimestre y antes de cada campaña. Revisa precio, disponibilidad, descripción, portada y que los enlaces que difundes sigan funcionando. Anota la fecha de cada revisión en el registro maestro, porque una ficha que nadie mira puede estar meses con un error.

### ¿Debo lanzar impreso y digital a la vez?

Puede convenir para evitar que quien prefiere un formato espere o no lo encuentre. Pero si la conversión no está revisada, es mejor un digital posterior y bien hecho que uno simultáneo y roto.

### ¿Puedo usar el mismo archivo para bibliotecas y tiendas?

A menudo sí técnicamente, pero las condiciones y los metadatos pueden diferir. Comprueba los requisitos de cada plataforma.

## Fuentes

- W3C, EPUB 3.3, recomendación. Qué respalda: la existencia y el estado del estándar EPUB (oficial, consultada el 2026-12-26).
- EDItEUR, ONIX for Books, versión 3.1, revisión 3.1.3, página de descargas. Qué respalda: el estándar de intercambio de metadatos (oficial, consultada el 2026-12-26).
- OverDrive, documentación para desarrolladores sobre modelos de préstamo. Qué respalda: los modelos de acceso para bibliotecas descritos (oficial, consultada el 2026-12-26).
- Amazon Kindle Direct Publishing, ayuda sobre regalías de libros electrónicos. Qué respalda: las opciones de 35 % y 70 % y sus requisitos mencionados (oficial, consultada el 2026-12-26).
- Unión Europea, Directiva (UE) 2019/882 sobre requisitos de accesibilidad de productos y servicios. Qué respalda: la inclusión de los libros electrónicos y sus excepciones (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Esta clase se apoya en Cadena del libro: autor a lector y completa la visión de Autopublicación y plataformas online, con Draft2Digital y Smashwords y Streetlib y otros agregadores. Los metadatos se amplían en Metadatos, identificadores y descubribilidad.

El siguiente paso es Comercio electrónico y marketplace. Allí se venden objetos físicos, y a veces digitales, en plataformas con muchos vendedores, con comisiones y reglas propias. Lleva tu registro maestro: es la base de cualquier ficha que publiques.

---

<div align="center">

**[← Clase 40.09](../../40/09/README.md) · [📘 Bloque 40](../../../partes/40-cadena-de-suministro-distribucion-y-ventas.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 40.11 →](../../40/11/README.md)**

[⏮ Bloque 39](../../../partes/39-direccion-y-gerencia-editorial.md) · [Bloque 41 ⏭](../../../partes/41-marketing-del-libro-y-comunidad.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
