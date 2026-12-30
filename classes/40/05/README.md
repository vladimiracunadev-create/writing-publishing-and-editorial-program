<div align="center">

# 📗 Clase 40.05 — Logística y almacenaje

**Bloque 40 · Cadena de suministro, distribución y ventas · clase 5 de 16**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 40.04](../../40/04/README.md) · [📘 Bloque 40](../../../partes/40-cadena-de-suministro-distribucion-y-ventas.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 40.06 →](../../40/06/README.md)**

[⏮ Bloque 39](../../../partes/39-direccion-y-gerencia-editorial.md) · [Bloque 41 ⏭](../../../partes/41-marketing-del-libro-y-comunidad.md)

</div>

---

**Roles que más usan esta parte:** [Gerente comercial y de ventas](../../../roles/gerente-comercial-ventas.md) · [Especialista en preprensa y producción gráfica](../../../roles/especialista-preprensa.md) · [Analista de datos editoriales](../../../roles/analista-datos-editoriales.md) · [Librero/a](../../../roles/librero.md) · [Organizador/a de ferias y festivales](../../../roles/organizador-ferias-festivales.md)

## Antes de empezar

Hasta aquí el libro se ha movido en diagramas: flechas de la imprenta al distribuidor y de este a las librerías. En Consignación, devolución y descuentos usaste una cifra supuesta de 400 u.m. por cada ejemplar devuelto. En esta clase vas a averiguar de qué está hecha una cifra así, porque mover libros cuesta dinero, tiempo y atención, y esos costos cambian mucho según cómo se agrupen los pedidos.

El caso sigue siendo *Huertos en poco espacio*, de la editorial ficticia Faro Chico: 160 páginas, unos 260 gramos, formato mediano, tirada de 1.000 ejemplares. Tiene que entregar parte de la tirada a un distribuidor, enviar pedidos de un solo libro a compradores de su web y cajas pequeñas a viveros y librerías cercanas. Todas las tarifas y tiempos que verás son inventados para practicar.

Vas a producir `costo-logistico.csv` con su explicación: un cálculo de costo logístico por ejemplar para dos tipos de pedido. Conviene tener a mano una balanza de cocina, una regla y, si es posible, las tarifas publicadas de un transportista real de tu país, con la fecha de consulta.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Describir las operaciones logísticas de un libro y los costos asociados a cada una.
2. Calcular peso y volumen de un envío, y explicar por qué un transportista puede cobrar por cualquiera de los dos.
3. Estimar el costo logístico por ejemplar para pedidos de distinto tamaño.
4. Identificar costos ocultos: almacenaje, seguro, errores, daños y capital inmovilizado.
5. Fijar condiciones de envío que no destruyan el margen, como mínimos de pedido o cobro al comprador.
6. Medir y registrar datos logísticos para mejorarlos.

## Por qué importa

Una pequeña editorial abre una tienda en su web, ofrece envío gratis para animar las ventas y recibe su primer pedido: un libro, a la otra punta del país. El embalaje, la preparación y el transporte suman más que lo que queda después de la impresión y la regalía. La venta, que parecía una buena noticia, pierde dinero. Si el pedido se repite cien veces, la pérdida se repite cien veces.

El error no estaba en vender un solo libro, sino en no saber cuánto costaba enviarlo. La logística tiene una particularidad: los costos fijos por envío pesan mucho cuando el pedido es pequeño. Entenderlo permite decidir precios de envío, mínimos, puntos de retiro, cajas y calendarios con algo más que intuición.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Almacenaje | Los ejemplares ocupan espacio y se deterioran | Determina daños y costos que crecen con el tiempo |
| Embalaje | Protege y también pesa y cuesta | Un mal embalaje produce devoluciones |
| Transporte | Se cobra por peso, volumen, distancia y servicio | Cambia el margen según el destino |
| Agrupación | Varios ejemplares reparten costos fijos | Explica por qué los pedidos pequeños pierden |
| Registro | Medir permite comparar y corregir | Sin datos no hay mejora |

## La idea, paso a paso

### Qué incluye la logística

Llamamos **logística** al conjunto de operaciones que hacen que el producto esté donde debe, en el estado correcto y en el momento acordado. En un libro impreso incluye recibir la tirada, guardarla, preparar pedidos, embalar, transportar, entregar, gestionar incidencias y recibir lo que vuelve. Parece simple y lo es en cada paso, pero la suma de pasos pequeños es donde se pierden tiempo y dinero.

Todas estas operaciones pueden hacerse en casa, subcontratarse a un operador logístico, o dejarse a un distribuidor. La elección no cambia los pasos; cambia quién los ejecuta, qué se cobra y qué información recibes.

### La recepción

Cuando la imprenta entrega, el primer gesto es **recibir**: contar cajas, comparar con el documento de entrega, abrir algunas al azar, mirar cubiertas, pliegos y lomo, y anotar cualquier daño antes de firmar, si es posible. Un reclamo presentado semanas después cuesta mucho más que una nota en la recepción. El registro del **lote**, con fecha, cantidad e identificación de la tirada, permitirá saber más tarde qué ejemplares salieron de cuál, algo que se retoma en Trazabilidad y sostenibilidad logística.

Para *Huertos*, si las cajas traen 40 ejemplares, la tirada de 1.000 son 25 cajas de algo más de 10 kilos cada una: 260 gramos por 40 son 10,4 kilos, más el cartón. No es un volumen enorme, pero tampoco es poco: hay que tener dónde ponerlas y alguien que pueda levantarlas sin lesionarse. Si pides las cajas a la imprenta, especifica cuántos ejemplares y qué peso máximo admiten.

### El almacenaje

Guardar libros parece no costar nada si caben en un cuarto de la casa. Cuesta, aunque no se facture: ocupan un espacio que tiene alquiler, se dañan con la humedad, la luz y los golpes, atraen insectos, y obligan a contar. En una bodega contratada el costo aparece como cargo por metro, por pallet o por unidad de espacio, y suele haber cargos por entrada y salida.

Las condiciones importan. El papel absorbe humedad y se deforma; el calor y la luz alteran cubiertas. No apoyes cajas directamente en el piso, no las apiles más allá de lo que resista el cartón, y aleja de ventanas y tuberías. Ordena por título y edición y marca las cajas abiertas.

**El tiempo multiplica.** Supón que Faro Chico paga 30.000 u.m. al mes por un espacio donde caben sus 1.000 ejemplares. Si el promedio almacenado durante el año es de 500, el costo anual de 360.000 equivale a 720 u.m. por ejemplar medio guardado. Guardar un libro tres años puede costar más que imprimirlo. Este razonamiento vuelve en Gestión de stock y reimpresiones.

### La preparación del pedido

**Preparar** es localizar el título, contar, comprobar que la edición sea la correcta y juntar lo que corresponde al destinatario. Para pedidos pequeños, el tiempo por ejemplar es alto: imprimir la etiqueta, buscar la caja, pegar, anotar. Si tardas seis minutos en un pedido de un libro y veinte en uno de veinte libros, el segundo consume un minuto por ejemplar y el primero seis.

El tiempo de una persona tiene costo aunque sea tu propia hora. Elige un valor y úsalo con coherencia. En este ejercicio supondremos 6.000 u.m. por hora, es decir, 100 por minuto.

### El embalaje

El **embalaje** tiene tres tareas: proteger de golpes y humedad, identificar el envío y no desperdiciar material ni peso. Un libro que llega con las esquinas dobladas genera una devolución o una queja, y el costo total de reemplazarlo suele superar lo que habría costado protegerlo. Un sobre acolchado o una caja ajustada con un cartón rígido suelen bastar para un ejemplar; para varios, una caja sin huecos, porque los libros que bailan dentro se golpean entre sí.

El exceso también cuesta. Una caja grande para un libro pequeño paga volumen, material y relleno. La elección correcta se puede probar: dejar caer desde poca altura un paquete con un ejemplar de prueba y mirar las esquinas es una comprobación barata y reveladora.

### Peso y volumen

Muchos transportistas calculan el precio por el **peso real** o por el **peso volumétrico**, y cobran el mayor. El peso volumétrico se obtiene multiplicando largo, ancho y alto de la caja y dividiendo por un factor que cada empresa publica. La idea es sencilla: una caja liviana y grande ocupa espacio en el vehículo que también hay que pagar.

**Ejemplo.** Una caja de 40 por 30 por 25 centímetros tiene 30.000 centímetros cúbicos. Con un factor hipotético de 5.000, su peso volumétrico es 6 kilos. Si el contenido pesa 3 kilos, se cobrará por 6. Con los libros, que son densos, suele ganar el peso real, pero un embalaje holgado puede invertirlo. Antes de elegir cajas, pregunta a tu transportista cómo calcula.

### El transporte

El precio depende de la distancia, el peso tarifable, la urgencia, el tipo de entrega, el seguro y a veces de zonas remotas. Puede haber recargos por combustible, por intento fallido o por devolución al remitente. La tarifa publicada puede diferir de la que obtienes con un contrato. Pide cotización por escrito y anota su fecha de validez.

Los transportistas ofrecen distintos niveles: entrega a domicilio, retiro en sucursal, puntos de recogida, entrega programada. El retiro en un punto puede ser más barato y evitar intentos fallidos. Para viveros cercanos, a veces una ruta semanal en persona cuesta menos que cinco envíos, pero hay que contar el tiempo y el traslado.

![Secuencia de seis operaciones logísticas desde la recepción de la tirada en bodega hasta la confirmación de entrega al destinatario](../../../assets/diagramas/clases/40-05-1.svg)

La secuencia muestra que cada pedido atraviesa las mismas operaciones, sea grande o pequeño. La conclusión es que un error en una etapa temprana, como una recepción sin contar, aparece después como faltante sin explicación. No representa la devolución, que recorre varios de estos pasos en sentido contrario, ni la venta digital, donde casi todos desaparecen.

### La dirección, los datos y la etiqueta

Un envío falla a menudo antes de salir. La dirección está incompleta, falta el número de departamento, el nombre no coincide o el teléfono está mal. Cada error se paga con un segundo intento, un retorno al remitente o un paquete perdido. La corrección más barata ocurre en el formulario de compra: campos separados, comuna o municipio obligatorio, teléfono de contacto y un resumen que el comprador revisa antes de pagar.

La **etiqueta** debe ser legible, resistente y única. Si reutilizas cajas, tapa las etiquetas antiguas: un código viejo puede desviar el paquete. Anota en la caja, además, algo que te permita saber qué lleva sin abrirla, como el número de pedido. Guarda el comprobante de entrega al transportista, porque es la prueba de que el paquete salió de tus manos si hay reclamo.

Trata los datos con medida. Pide solo lo necesario para entregar y cobrar, no los copies en hojas que circulan sin control y borra o anonimiza lo que ya no necesites según la norma aplicable. Una lista de direcciones es un activo sensible, y también una responsabilidad.

### Preparación por lotes

Cuando varios pedidos llegan a la vez, preparar uno por uno obliga a repetir cada gesto: ir a buscar el libro, cortar la protección, imprimir la etiqueta. Agrupar tareas reduce el tiempo por pedido. Primero se imprimen todas las etiquetas, luego se cuentan todos los libros, después se embalan en serie y finalmente se verifica cada paquete contra la lista antes de cerrarlo.

La verificación final no debe eliminarse para ganar velocidad. Un libro equivocado cuesta un envío de ida, otro de vuelta, uno nuevo y la paciencia del comprador. Una segunda mirada de pocos segundos evita la mayor parte. Si trabajas en pareja, que quien verifica no sea quien preparó; si trabajas solo, deja un rato entre preparar y revisar.

Con una preventa grande esto es decisivo. Ciento cincuenta pedidos de un libro, a seis minutos cada uno, son quince horas. Si por lotes bajan a tres minutos, son siete y media. La diferencia es un día de trabajo, que puede ser justo el que falta antes del lanzamiento.

### La logística de vuelta

Las devoluciones de librerías y las de compradores particulares recorren el camino al revés y suelen estar peor organizadas. Al recibir un retorno hay que registrarlo, inspeccionarlo y decidir: vuelve al stock vendible, se separa como dañado o se descarta. Si todo entra a la misma caja, en unos meses nadie sabrá cuántos ejemplares vendibles hay.

El costo de vuelta incluye flete si lo pagas, tiempo de revisión y, a veces, reembalaje. Para un comprador particular, el derecho a devolver en ventas a distancia depende de la normativa de cada país; escribe tu política con claridad y revisa que no contradiga la ley. Pide fotografías ante un daño: ayudan a decidir si el problema fue el embalaje, el transporte o el propio libro.

Considera cuándo no conviene pedir que el libro vuelva. Si el retorno cuesta más que el ejemplar, puede ser razonable reponerlo y permitir que el comprador conserve o done el dañado. Esa decisión debe estar prevista, para no improvisarla cada vez y para evitar abusos.

### Subcontratar: qué preguntar

Antes de contratar un operador que almacene y despache, pide por escrito cuánto cobra por recibir, por guardar, por preparar cada pedido y cada unidad, por material y por devolución; cuál es el mínimo mensual; en qué plazo despacha; cómo informa existencias y errores; qué seguro tiene; y cómo se sale. Calcula con esas tarifas los dos pedidos de esta clase y compáralos con hacerlo tú.

No olvides que un operador no decide por ti. Si cargas una dirección mal, la enviará mal; si no le avisas de una edición nueva, mezclará ambas. El registro maestro de productos, con identificador, peso, medidas y edición, sigue siendo tu responsabilidad.

### Seguridad de quien mueve cajas

Una caja de libros pesa más de lo que parece. Levantar muchas veces al día, desde el suelo y girando el tronco, produce lesiones. Usa cajas de peso moderado, levanta con las piernas, evita apilar a una altura que obligue a estirarse y usa un carro cuando sea posible. Mantén pasillos libres y salidas despejadas, y no guardes papel cerca de fuentes de calor. Si hay personas contratadas, las obligaciones de seguridad laboral están reguladas en cada país.

Este punto parece ajeno al plan de distribución, y no lo es. Una lesión detiene despachos y afecta a una persona. La distribución que funciona es la que se puede sostener sin que nadie se rompa la espalda.

### El costo por ejemplar

La unidad útil es el **costo logístico por ejemplar**: la suma de los costos de un pedido dividida entre los libros que lleva. Mirar solo el total mensual engaña, porque crece con las ventas y no dice si se vende bien o mal.

Tomemos dos pedidos inventados. **Pedido 1**, un ejemplar a un particular: sobre protector 450, preparación de seis minutos 600, transporte 3.500. Total: 4.550 u.m. para un solo libro. **Pedido 2**, una caja con veinte ejemplares para una librería: caja y protección 900, preparación de veinte minutos 2.000, transporte 7.000. Total: 9.900 u.m., o 495 por ejemplar.

La diferencia es de casi nueve veces por ejemplar. No porque la librería sea «mejor cliente», sino porque los costos de cada envío se reparten entre veinte. Si Faro Chico vende un libro directo a 15.000 y paga 3.000 de impresión, 1.500 de regalía y 4.550 de logística, le quedan 5.950 antes de comisiones de cobro. Si no cobra envío y el destino es caro, la cifra se estrecha.

![Comparación entre el envío de un ejemplar a un particular y el envío de una caja de veinte a una librería según el costo por ejemplar](../../../assets/diagramas/clases/40-05-2.svg)

La comparación ilustra el efecto de la agrupación. Sirve para decidir dónde poner mínimos y qué canal merece envío gratis. Deja de valer si el pedido grande implica costos propios, como una paletización, una cita de entrega o la devolución de parte de la caja, que también deben sumarse.

### Costos que no se ven en la factura

El flete es lo visible. Debajo hay capas. El **material** y el **trabajo** ya los contamos. El **almacenaje** y el **seguro** son periódicos y no acompañan a ningún pedido concreto, así que hay que repartirlos. Los **errores** cuestan: dirección mal escrita, libro equivocado, faltante, paquete perdido; cada uno exige un segundo envío y atención. Y el **capital inmovilizado** es el dinero invertido en ejemplares que todavía no se venden, que no está disponible para otra cosa.

![Capas anidadas de costos logísticos desde el flete visible hasta los costos de errores, seguros y capital inmovilizado](../../../assets/diagramas/clases/40-05-3.svg)

Las capas enseñan que lo que primero se mira no es lo único que se paga. La conclusión útil es añadir al costo directo un porcentaje o una cantidad por errores y almacenaje, declarada como supuesto. No son capas que se sumen de forma exacta: algunas solo aparecen en ciertos meses y otras se solapan, así que conviene llevarlas en la contabilidad y no en la intuición.

**Seguro.** Averigua qué cubre el transportista por defecto, hasta qué monto y en qué plazo hay que reclamar, y si tu bodega tiene seguro de contenidos. Lo que cubre una póliza depende de su texto y de la ley aplicable.

### Plazos de entrega

El plazo que promete la tienda no es solo el tiempo en camión. Incluye el día en que se procesa el pago, la preparación, el retiro, el tránsito y posibles fines de semana. Promete un plazo que puedas cumplir en una semana mala, no en tu mejor semana. Para una fecha de lanzamiento, calcula hacia atrás: fecha de venta, tránsito a tiendas, preparación en el distribuidor, recepción en bodega y entrega de la imprenta, con margen.

### Cómo calcular hacia atrás una fecha

Supongamos que Faro Chico quiere que *Huertos* esté en las librerías el 15 de septiembre, al inicio de la temporada de siembra. No sirve contar desde el día en que se termine el diseño. Hay que caminar al revés. Las librerías necesitan recibir unos días antes: fecha límite de llegada, 10 de septiembre. El distribuidor necesita recibir, registrar y preparar: supongamos diez días hábiles, así que la tirada debe estar en su bodega a fines de agosto. La imprenta necesita su plazo de fabricación y transporte: si promete tres semanas, los archivos aprobados deben entregarse a comienzos de agosto. Y la aprobación de pruebas requiere otra semana.

El resultado es que la fecha de cierre de diseño cae en julio. Cada plazo es un supuesto que debe confirmarse con su responsable. Conviene añadir un margen explícito, por ejemplo una semana, y decidir qué se hace si la imprenta se atrasa: mover la fecha, lanzar en tiendas cercanas con una primera parte o comunicar la nueva fecha a los canales con anticipación. Anunciar una fecha que no se puede cumplir daña la confianza de las librerías mucho más que anunciar una posterior.

### Imprimir y entregar en varios puntos

La imprenta puede entregar en una sola dirección o repartir entre la bodega, el distribuidor y la oficina. Dividir puede ahorrar un segundo transporte, pero cuesta más si cada punto se cobra aparte y complica el control. Pide cotización para ambas opciones y suma el costo de volver a mover los ejemplares. En el caso, si 600 van directo al distribuidor y 400 a la oficina, evitas trasladar 600 libros, unos 160 kilos, desde un cuarto que además no tiene espacio para ellos.

Acuerda por escrito quién comprueba cada entrega y qué documento se firma. Sin una persona responsable en cada destino, una caja puede quedar sin contar durante semanas y el faltante aparecerá cuando ya no sea reclamable.

### Condiciones de envío que protegen el margen

Hay varias herramientas. **Cobrar el envío** al comprador, con una tarifa clara antes de pagar. **Envío gratis a partir de un monto**, que anima a comprar dos libros y reparte costos. **Mínimo de pedido** para tiendas, como diez ejemplares. **Días fijos de despacho**, que agrupan la preparación. **Retiro en eventos o puntos**, sin flete. **Paquetes** con dos títulos.

Ninguna es gratis en términos comerciales: el envío cobrado puede disuadir y el mínimo puede alejar a una librería pequeña. Elige según tu público y revisa los resultados. Las obligaciones de informar precios y plazos, y el derecho de desistimiento en ventas a distancia, dependen de la normativa de cada país.

### Medir para mejorar

Sin registro, la mejora es opinión. Anota por pedido: fecha, cantidad, peso, destino, costo del transporte, material, minutos y resultado, incluidas incidencias. Con un mes de datos sabrás tu costo medio por ejemplar y por tipo de pedido. Con tres, verás qué destinos cuestan más, qué errores se repiten y si cambiar de caja ahorró algo.

Cuida los datos personales: direcciones y nombres de compradores se usan para lo que se pidieron y se conservan lo necesario, según la norma de protección de datos aplicable.

### Qué indicadores mirar cada mes

No necesitas un tablero complejo. Cuatro cifras bastan para una editorial pequeña. El **costo logístico por ejemplar**, separado entre pedidos individuales y en caja. El **plazo de despacho**, días entre el pago y la entrega al transportista. La **proporción de envíos con incidencia**, que incluye daños, errores y pérdidas. Y las **existencias disponibles** frente a lo que dice el registro, comprobadas con un conteo parcial.

Cada cifra debe tener una definición escrita para que no cambie según quién la calcule. ¿El costo por ejemplar incluye el almacenaje o no? ¿El plazo cuenta fines de semana? Cuando compares meses, asegúrate de que la definición sea la misma, y mira el tamaño de la muestra: con ocho pedidos, una sola pérdida parece una crisis que no es.

Las cifras sirven para preguntar, no para sentenciar. Si el costo sube, busca si cambió la tarifa, el destino o el tamaño de los pedidos antes de concluir que alguien trabaja peor. Anota junto a cada dato lo que pasó ese mes, como una campaña o un cambio de caja, y el registro explicará solo buena parte de las variaciones.

## Ejemplo guiado

### Caso 1: el costo por ejemplar de dos pedidos

Datos ficticios.

**Paso 1, pesar y medir.** Un ejemplar pesa 260 gramos; en sobre protector, el paquete pesa 320 gramos. La caja de veinte pesa 5,6 kilos con relleno y mide 35 por 25 por 18 centímetros, 15.750 centímetros cúbicos. Con factor 5.000, su peso volumétrico es 3,15 kilos: se cobra el real.

**Paso 2, costos directos.** Pedido 1: 450 más 600 más 3.500, 4.550. Pedido 2: 900 más 2.000 más 7.000, 9.900.

**Paso 3, incidencias.** Supongamos que dos de cada cien envíos individuales requieren reenvío. El costo esperado adicional por envío individual es 2 % de 4.550 más un ejemplar de reposición: 91 más 2 % de 3.000, o 60. Total aproximado: 151.

**Paso 4, almacenaje.** Con el costo anual de 360.000 y 800 ejemplares salidos en el año, el reparto es 450 por ejemplar.

**Paso 5, total.** Pedido 1: 4.550 más 151 más 450, 5.151 u.m. por libro. Pedido 2: 495 más 450 más un pequeño margen por daños, unos 970.

**Decisión.** La editorial cobrará el envío individual, ofrecerá envío gratis a partir de dos ejemplares solo si la tarifa del destino lo permite, y pedirá a los viveros un mínimo de diez. No decide nada definitivo sobre almacenaje hasta tener tres meses de datos.

### Caso 2: un mensaje que ahorra dinero

La primera confirmación de pedido decía solo «Gracias por tu compra». La nueva, ficticia, es esta:

> «Recibimos tu pedido de 1 ejemplar. Despachamos los martes y viernes. Revisa que esta dirección esté completa, con número de departamento; si no, responde a este correo antes del lunes».

El cambio evita reenvíos por direcciones incompletas. No garantiza nada, pero traslada la verificación al momento en que corregir es gratis.

### Caso 3: la semana de la preventa

Caso inventado. Faro Chico tiene 150 pedidos de preventa de un ejemplar, que deben salir la semana en que llegan los libros.

**Paso 1, estimar.** A seis minutos por pedido son 900 minutos, quince horas. Materiales: 150 sobres a 450, 67.500 u.m. Transporte a 3.500 en promedio, 525.000. Trabajo valorado a 100 por minuto, 90.000.

**Paso 2, preparar antes.** Antes de que lleguen los libros se imprimen etiquetas, se arman sobres, se valida cada dirección y se ordenan los pedidos por destino. El tiempo de la semana crítica baja, en este supuesto, a tres minutos por pedido: 450 minutos.

**Paso 3, planificar el retiro.** Se acuerda con el transportista un retiro grande en un día fijo en vez de ir varias veces a la sucursal, y se pregunta si el volumen permite una tarifa distinta. No se supone el descuento: se pide por escrito.

**Paso 4, comunicar.** A los compradores se les escribe: «Los libros llegan a la editorial el lunes. Despacharemos entre el martes y el jueves. Si tu dirección cambió, responde antes del domingo». El texto es ficticio y concreto, y avisa una semana antes.

**Paso 5, controlar.** Cada paquete se marca en la lista al cerrarse y otra vez al entregarse al transportista. Al final, pedidos, paquetes y comprobantes deben coincidir. Si faltan dos, se sabe el mismo día y no tres semanas después, cuando el comprador pregunte.

El resultado del ejercicio es que la preventa, que parecía solo dinero por adelantado, exige una semana de trabajo organizado. Ese costo debe figurar en la propuesta de venta directa.

## Práctica

### Taller: costo logístico de dos pedidos

**Materiales.** Tu libro o una maqueta del mismo formato, balanza, regla, sobre o caja, una hoja de cálculo y una tarifa de transportista con fecha, o tarifas inventadas y marcadas como tales.

**Tiempo.** Unos 90 minutos.

1. **Medidas (10 min).** Pesa y mide el libro y dos embalajes.
2. **Materiales (10 min).** Anota precio de cada material, con origen.
3. **Tiempo (15 min).** Prepara de verdad un paquete individual y simula una caja de veinte; cronometra.
4. **Transporte (20 min).** Cotiza dos destinos, uno cercano y uno lejano, con peso real y volumétrico.
5. **Ocultos (15 min).** Añade almacenaje, incidencias y seguro como supuestos.
6. **Resultado (10 min).** Costo total y por ejemplar para ambos pedidos.
7. **Condiciones (10 min).** Define mínimos, cobro de envío y días de despacho.

**Entregables.** `costo-logistico.csv` y `condiciones-envio.md`.

### Prueba del paquete

Deja caer el paquete individual desde la altura de una mesa sobre una esquina y revisa el libro. Si se marca, cambia la protección y repite.

## Ejercicios

### 1. Peso volumétrico

Una caja mide 30 por 30 por 30 y contiene 4 kilos. Con factor 5.000, ¿qué peso se cobra?

**Criterio de aceptación:** cálculo completo. **Solución:** 27.000 entre 5.000 son 5,4 kilos; se cobra 5,4.

### 2. Margen de un envío gratis

Precio 15.000, impresión 3.000, regalía 1.500, logística 5.151. ¿Cuánto queda?

**Criterio:** resta y comentario. **Solución:** 5.349 u.m. antes de comisiones de cobro, costos de la web e impuestos. No es pérdida, pero es menor que lo que sugiere el precio.

### 3. Mínimo de pedido

Un envío cuesta 2.900 en material y preparación más 7.000 de flete, sin importar si lleva 5 o 20. ¿Cuál es el costo por ejemplar en cada caso?

**Criterio:** dos cifras y una decisión. **Solución:** 1.980 y 495. Un mínimo entre ambos puede equilibrar costo y disposición de la tienda a comprar.

### 4. Ruta propia

Cinco viveros a lo largo de una ruta de 40 kilómetros; envío por transportista 4.000 cada uno. Calcula la alternativa de ir en persona con tus propios supuestos de tiempo y traslado.

**Criterio:** incluye horas valoradas y no solo combustible. **Pista:** una visita también sirve para contar existencias y cobrar.

### 5. Checklist de recepción

Redacta una lista de ocho puntos para recibir la tirada.

**Criterio:** cubre cantidad, estado, lote, documento, fotos y plazo de reclamo. **Pista:** pregunta a la imprenta ese plazo antes de la entrega.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Envío gratis que pierde dinero | No se calculó el costo por ejemplar | Cobrar envío o fijar umbral |
| Libros dañados al llegar | Embalaje holgado o débil | Probar y ajustar la protección |
| Costo de flete mayor de lo previsto | No se consideró el volumen | Calcular peso volumétrico |
| Faltantes sin explicación | No se contó al recibir | Registrar lote y conteo |
| Reenvíos frecuentes | Direcciones incompletas | Validar antes de despachar |
| Bodega llena de títulos que no salen | Tirada optimista | Revisar cobertura y decidir destino |

El error más grave es no conocer el costo por ejemplar de los pedidos pequeños, porque cuanto mejor funciona la tienda, más se pierde. El más fácil de corregir son las direcciones incompletas, y sin embargo se repite en muchas tiendas nuevas. Un campo obligatorio y una confirmación clara ahorran dinero desde el primer día.

## Autoevaluación

**1. ¿Por qué un ejemplar solo cuesta mucho más de enviar que uno dentro de una caja?**

<details><summary>Respuesta</summary>

Porque los costos de cada envío, como preparación, material y parte del flete, no crecen en proporción y se reparten entre más libros en la caja.

</details>

**2. ¿Qué es el peso volumétrico y cuándo importa?**

<details><summary>Respuesta</summary>

Un peso calculado a partir de las dimensiones con un factor del transportista. Importa cuando el paquete es grande y liviano, porque se cobra el mayor.

</details>

**3. ¿Cómo repartirías el almacenaje?**

<details><summary>Respuesta</summary>

Dividiendo el costo del periodo entre los ejemplares salidos o guardados según un criterio declarado, y revisando el criterio con datos.

</details>

**4. ¿Qué comprobarías al recibir una tirada?**

<details><summary>Respuesta</summary>

Cantidad de cajas y ejemplares, estado de cubiertas, encuadernación y pliegos en una muestra, documento de entrega y registro de lote, anotando daños de inmediato.

</details>

**5. ¿Por qué el tiempo propio debe entrar en el costo?**

<details><summary>Respuesta</summary>

Porque esas horas no se dedican a otra cosa. Valorarlas en cero hace que canales caros parezcan rentables.

</details>

**6. ¿Qué límite tiene el envío gratis por monto?**

<details><summary>Respuesta</summary>

Anima a comprar más, pero puede perder en destinos caros o si el umbral es bajo. Hay que calcularlo por zona y revisarlo.

</details>

**7. ¿Qué datos registrarías por pedido?**

<details><summary>Respuesta</summary>

Fecha, cantidad, peso, destino, costos, minutos e incidencias, respetando la protección de datos personales.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Logística | logistics | Operaciones que llevan el producto a su destino en buen estado y a tiempo. |
| Almacenaje | warehousing | Guarda de existencias y los costos asociados. |
| Preparación de pedidos | picking and packing | Selección, verificación y embalaje de lo pedido. |
| Peso volumétrico | dimensional weight | Peso calculado desde las dimensiones para tarificar. |
| Flete | freight | Precio del transporte de la mercancía. |
| Lote | batch | Conjunto de ejemplares de una misma producción o entrega. |
| Incidencia | incident | Error, daño o pérdida que exige acción adicional. |
| Operador logístico | third-party logistics provider | Empresa que almacena y despacha por cuenta de otra. |

## Evidencia y criterio de aceptación

El artefacto es `costo-logistico.csv` con `condiciones-envio.md`: cálculo del costo logístico por ejemplar para dos tipos de pedido.

Lista de verificación:

- Aparecen dos pedidos de tamaño distinto.
- Cada costo indica su origen: medido, cotizado con fecha o supuesto.
- Se calcula peso real y volumétrico.
- Se incluyen almacenaje, incidencias y tiempo.
- Hay costo total y por ejemplar.
- Las condiciones de envío se derivan de los números.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Cálculo | Solo flete | Costos directos y ocultos | Con sensibilidad a destino y cantidad |
| Evidencia | Cifras sin origen | Marcadas y fechadas | Medidas propias y cotizaciones reales |
| Decisión | No hay | Condiciones coherentes | Plan de medición y revisión |

## Límites

Las tarifas, factores volumétricos, seguros y servicios cambian entre transportistas y países, y con el tiempo. Los valores de esta clase son inventados. No se cubren transporte internacional, que se trata en Exportación e importación de libros, ni manejo de grandes volúmenes en pallets con sus requisitos específicos.

La venta a distancia tiene obligaciones de información, plazos y devolución que dependen de la ley aplicable; no hay aquí asesoría legal. En accesibilidad, considera que etiquetas e instrucciones legibles y opciones de retiro cercanas facilitan la compra a más personas. En ética y seguridad, respeta límites de peso y levantamiento. Si usas inteligencia artificial para estimar tarifas, no le des crédito: cotiza con la fuente real y declara el uso.

### ¿Conviene contratar un operador logístico?

Depende del volumen, de tu tiempo y de cómo cobra. Compara su costo por pedido con tu costo calculado, incluidas tus horas, y pregunta por integraciones, reportes y salida.

### ¿Qué hago si un paquete se pierde?

Primero confirma con el comprador que no lo recibió un vecino o la conserjería y revisa el seguimiento. Pide también que compruebe los datos que escribió al comprar, porque un número de casa equivocado explica bastantes extravíos y cambia a quién corresponde el costo del reenvío según tu política publicada. Después abre el reclamo ante el transportista dentro de su plazo, con el comprobante de entrega. Al comprador no lo hagas esperar el resultado de ese reclamo: decide de antemano si reenvías o devuelves el dinero, según tu política y la normativa aplicable, y comunícalo con una fecha. Registra el caso como incidencia, porque varias pérdidas en la misma zona o con el mismo servicio son una señal para cambiar de opción.

### ¿Vale la pena imprimir bolsas o cajas con marca?

Puede ayudar a la imagen, pero sube el costo y el inventario de material. Prueba primero con un sello o una tarjeta, y mide si cambia algo.

## Fuentes

- Giles Clark y Angus Phillips, *Inside Book Publishing*, varias ediciones. Qué respalda: la distribución física como función de la editorial o del distribuidor (sugerida, no consultada en esta versión).
- Organización Internacional de Normalización, normas sobre embalaje y ensayos de transporte. Qué respalda: que existen métodos formales para probar embalajes (sugerida, no consultada en esta versión).
- Cámara Chilena del Libro, información sectorial. Qué respalda: punto de partida para consultar proveedores del sector en Chile (sugerida, no consultada en esta versión).
- Cámara de Comercio Internacional, reglas Incoterms 2020. Qué respalda: que las responsabilidades, costos y riesgos del transporte pueden pactarse en el contrato de compraventa (oficial, consultada el 2026-12-26).

## Conexiones y siguiente paso

Esta clase pone costo físico a lo que viste en Consignación, devolución y descuentos y se conecta con Distribuidores y mayoristas, que pueden asumir estas tareas. El almacenaje vuelve en Gestión de stock y reimpresiones, y el impacto del transporte en Trazabilidad y sostenibilidad logística.

El siguiente paso es Ventas directas y suscripciones. Allí el costo del pedido individual que acabas de calcular deja de ser un detalle y pasa a decidir si un canal directo es viable. Lleva `costo-logistico.csv` y úsalo como primera línea de tu plan operativo.

---

<div align="center">

**[← Clase 40.04](../../40/04/README.md) · [📘 Bloque 40](../../../partes/40-cadena-de-suministro-distribucion-y-ventas.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 40.06 →](../../40/06/README.md)**

[⏮ Bloque 39](../../../partes/39-direccion-y-gerencia-editorial.md) · [Bloque 41 ⏭](../../../partes/41-marketing-del-libro-y-comunidad.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
