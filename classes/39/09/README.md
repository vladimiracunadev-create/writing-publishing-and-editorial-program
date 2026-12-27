<div align="center">

# 📗 Clase 39.09 — Exportación e importación de libros

**Bloque 39 · Cadena de suministro, distribución y ventas · clase 9 de 16**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 39.08](../../39/08/README.md) · [📘 Bloque 39](../../../partes/39-cadena-de-suministro-distribucion-y-ventas.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 39.10 →](../../39/10/README.md)**

[⏮ Bloque 38](../../../partes/38-direccion-y-gerencia-editorial.md) · [Bloque 40 ⏭](../../../partes/40-marketing-del-libro-y-comunidad.md)

</div>

---

**Roles que más usan esta parte:** [Gerente comercial y de ventas](../../../roles/gerente-comercial-ventas.md) · [Especialista en preprensa y producción gráfica](../../../roles/especialista-preprensa.md) · [Analista de datos editoriales](../../../roles/analista-datos-editoriales.md) · [Librero/a](../../../roles/librero.md) · [Organizador/a de ferias y festivales](../../../roles/organizador-ferias-festivales.md)

## Antes de empezar

En Logística y almacenaje aprendiste a calcular lo que cuesta mover libros dentro de tu país. Al cruzar una frontera, el problema no solo crece en kilómetros: aparecen la aduana, la moneda, los impuestos de otro país, los plazos inciertos y la pregunta de si tienes derecho a vender allí. En Ferias del libro y eventos pudo surgir un distribuidor extranjero interesado. Esta clase te permite responderle con un cálculo y no con un «creo que sí».

El caso es ficticio. Un distribuidor de un país vecino inventado, Librerías del Sur, pide 500 ejemplares de *Huertos en poco espacio* a la editorial Faro Chico. Pregunta precio, plazo y quién paga el envío. La editorial nunca ha exportado. Las cifras, porcentajes de impuestos y tarifas de la clase son supuestos de ejercicio: ningún país real se describe.

Vas a producir `costo-llegada.csv` y `documentos-exportacion.md`: una simulación del costo de llegada de un envío internacional con los documentos requeridos. Conviene pedir, si puedes, una cotización real a un agente de carga, con su fecha.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Verificar si tienes derecho a vender un título en el territorio de destino.
2. Explicar qué definen y qué no definen las reglas Incoterms en una compraventa internacional.
3. Identificar documentos habituales y preguntar cuáles exige cada país.
4. Calcular el costo de llegada total y por ejemplar con distintos modos de transporte.
5. Estimar plazos con márgenes y prever riesgos de cambio, impago y retención en aduana.
6. Comparar exportar con imprimir en destino o licenciar la edición.

## Por qué importa

Un envío internacional mal calculado puede costar más que los libros que lleva. La editorial acepta un precio pensando en el flete y descubre impuestos, gastos de agente, almacenaje en el puerto y una devolución imposible. O envía sin un documento y las cajas quedan retenidas semanas, justo antes del lanzamiento del distribuidor. O vende en un territorio donde la autora había cedido los derechos a otra casa.

Y sin embargo, exportar puede ser la vía para llegar a lectores que comparten lengua y no encuentran el libro. La diferencia entre una oportunidad y un problema está en calcular antes y en poner por escrito quién asume cada costo y cada riesgo.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Derechos territoriales | El contrato limita dónde se puede vender | Sin ellos no hay exportación lícita |
| Incoterms | Reparten costos, riesgos y obligaciones de entrega | Evitan malentendidos sobre quién paga |
| Aduana | El país de destino clasifica y grava | Puede cambiar el precio final y retrasar |
| Costo de llegada | Suma de todo hasta que el libro está disponible | Decide si el negocio tiene sentido |
| Pago y moneda | Plazos y tipo de cambio | Afectan cuánto cobras realmente |

## La idea, paso a paso

### Exportar e importar

**Exportar** es vender o enviar mercancía desde un país a otro; **importar** es recibirla. El mismo envío es exportación para quien lo manda e importación para quien lo recibe, y cada lado tiene reglas, documentos y costos. En una editorial, la palabra puede aplicarse a libros terminados, pero también a papel, a servicios de imprenta en otro país o a derechos, que no son mercancía y se tratan por contrato.

### Lo primero: los derechos

Antes de calcular un flete, lee los contratos. ¿Autoriza la autora la venta en ese territorio? ¿Hay una licencia previa a otra editorial para ese país o idioma? ¿Las imágenes, ilustraciones o citas incluidas tienen permiso solo para ciertos países? Una edición puede estar perfectamente en regla en tu país y no poder venderse en otro.

El bloque de Propiedad intelectual y derechos explica cesiones y licencias, y la clase Territorios e idiomas de Autopublicación y plataformas online trata cómo se declaran en plataformas. El alcance jurídico depende de la ley aplicable y del contrato; esto no es asesoría legal.

Comprueba también el idioma y la adecuación del contenido. Un manual de huertos con calendario pensado para un hemisferio dará consejos erróneos en el otro. Eso no es un problema de aduana, pero puede hacer inútil el libro y producir devoluciones.

### Elegir el mercado antes de elegir el flete

No todos los países donde se habla tu idioma son un buen destino para un título. Antes de cotizar conviene hacer algunas preguntas sobre el mercado, igual que antes de elegir una librería. ¿Hay lectores para este tema? ¿Qué libros parecidos se venden allí y a qué precio? ¿Quién los vende? ¿El precio de tu ejemplar, con los costos de llegada encima, queda en un rango razonable comparado con lo local?

El último punto descarta muchas ideas. Supón que el distribuidor extranjero necesita aplicar su propio margen sobre un costo de llegada de 8.000 u.m. Si en su mercado un libro práctico comparable se vende al equivalente de 14.000, apenas queda espacio para su descuento a librerías. El libro puede ser excelente y no tener precio posible. En ese caso, otras vías, como imprimir en destino o licenciar, pueden tener más sentido que exportar.

Las fuentes para responder son las tiendas en línea del país, una conversación con un librero o un distribuidor, y las estadísticas de organismos del sector cuando existen. Cada una tiene límites: un precio en línea no dice cuánto se vende, y una opinión es una opinión. Anota fecha y origen de cada dato.

### Conocer a quien compra

Antes de enviar a alguien que no conoces, averigua lo que puedas con respeto. Que exista la empresa, que tenga dirección y contacto verificables, qué editoriales representa y, si es posible, una referencia de otra editorial. Desconfía de pedidos grandes, urgentes, con pago aplazado y datos vagos, y de correos cuyo dominio imita el de una empresa real. Las estafas con pedidos internacionales existen, y el remedio habitual es simple: confirmar por un canal conocido y cobrar antes de entregar.

El acuerdo por escrito debe decir quién compra, quién recibe, quién importa y quién paga. A veces son tres empresas distintas, y el documento de la aduana tiene que coincidir con la realidad.

### Los Incoterms

Las reglas **Incoterms**, publicadas por la Cámara de Comercio Internacional, son términos estándar que se incorporan a un contrato de compraventa internacional de mercancías para repartir entre vendedor y comprador obligaciones, costos y riesgos. La versión consultada para esta clase es la de 2020. Según la página de la Cámara, no son el contrato de compraventa: no determinan cuándo se transfiere la propiedad, el precio, el modo de pago, las consecuencias de un incumplimiento ni la ley aplicable. Todo eso se pacta aparte.

Algunas reglas frecuentes para una editorial pequeña, resumidas en lenguaje sencillo: en **EXW**, el vendedor pone la mercancía a disposición en su local y el comprador hace casi todo; en **FCA**, el vendedor la entrega despachada para exportación al transportista que nombra el comprador; en **DAP**, la entrega en el lugar convenido lista para descargar; en **DDP**, el vendedor asume además los trámites e impuestos de importación. Hay otras, y las exclusivas de transporte marítimo como FOB o CIF. Consulta el texto oficial antes de elegir.

La elección no es un detalle. Con DDP, la editorial debe conocer la importación del país de destino y quizá no pueda actuar como importadora allí. Con EXW, el comprador debe gestionar la exportación en tu país, lo que puede ser impracticable. Para un primer envío, FCA o DAP suelen ser puntos de partida razonables para conversar, pero la elección depende de quién está en mejor posición para cada tarea.

![Secuencia de seis etapas de un envío internacional: acuerdo, documentos, salida, transporte, aduana de destino y entrega](../../../assets/diagramas/clases/39-09-1.svg)

La secuencia muestra el orden general de un envío. Sostiene que el acuerdo y los documentos van antes que las cajas. No representa los tiempos ni los pasos particulares de cada aduana, que pueden incluir inspecciones, autorizaciones previas o registros del importador.

### Los documentos

Los documentos habituales son la **factura comercial**, con vendedor, comprador, descripción, cantidad, valor, moneda e Incoterm; la **lista de empaque**, que dice qué va en cada caja, con pesos y medidas; y el **documento de transporte**, como el conocimiento de embarque en el mar, la guía aérea o la carta de porte terrestre. Según el caso se piden **certificado de origen**, que puede permitir un trato preferencial bajo un acuerdo comercial, seguro, declaraciones de exportación e importación y permisos especiales.

Si el envío va sobre **pallets de madera**, existe una norma internacional fitosanitaria, conocida como NIMF 15, para el embalaje de madera en el comercio; muchos países exigen que el pallet esté tratado y marcado. Pregunta al agente de carga antes de armar los bultos.

La regla práctica: pide al importador, por escrito, la lista de documentos que su aduana exige y en qué formato, y confírmala con tu agente. Una discrepancia entre factura y lista de empaque puede detener el envío.

### Un documento coherente

La aduana compara documentos, y las incoherencias detienen envíos. La factura dice 500 ejemplares y la lista de empaque 480; la descripción dice «material impreso» y el transporte dice «libros»; el peso declarado no coincide con el pesado. Antes de despachar, revisa cuatro cosas en todos los papeles: nombres y datos de las partes, descripción, cantidades y pesos, y valor y moneda.

La descripción debe ser comprensible y suficiente: «libros impresos en castellano sobre jardinería, rústica, ISBN tal» ayuda más que «mercancía varia». Si el envío lleva además material promocional, como marcapáginas o carteles, se declara aparte, porque puede clasificarse de otra forma.

Guarda copia de todo y anota quién preparó cada documento. Si la operación se repite, este expediente es la base de la siguiente y ahorra muchas horas; si hay un reclamo, es la prueba de lo que se envió.

### Clasificación y arancel

Las aduanas clasifican la mercancía con un código. El **Sistema Armonizado** de la Organización Mundial de Aduanas reúne los libros impresos en la partida 49.01, que cada país desagrega en sus propios códigos. La clasificación determina el **arancel**, el impuesto a la importación, que en muchos casos para libros es bajo o nulo, pero no lo des por hecho: depende del país, del origen, de los acuerdos y del tipo de producto. Un libro con juguete o kit puede clasificarse de otra manera.

Existe además un instrumento de la UNESCO, el Acuerdo de Florencia de 1950, por el que los países parte se comprometieron a facilitar la importación de materiales educativos, científicos y culturales, libros incluidos, sin derechos de aduana. Comprueba si el país de destino es parte y cómo lo aplica.

El arancel no es el único impuesto. Muchos países cobran un **impuesto al valor agregado** o equivalente a la importación, a veces con tasa reducida para libros. Quién lo paga y si se puede recuperar depende del importador. Ninguna cifra de esta clase es una tasa real: verifica la vigente en la autoridad aduanera o tributaria.

### Seguro

El transporte internacional expone la carga a golpes, humedad, robo y pérdida. El **seguro de carga** cubre lo que su póliza dice, y hay que leerla: qué riesgos, qué exclusiones, qué deducible, sobre qué valor y en qué plazo se reclama. La responsabilidad del transportista sin seguro suele estar limitada, y esos límites se calculan a veces por kilo, lo que para libros puede quedar muy por debajo de su valor.

Quién contrata el seguro depende del Incoterm y de lo acordado. Si tu regla no obliga a ninguna parte a asegurar, decide tú si te conviene hacerlo por el tramo en que el riesgo es tuyo. Ante un daño, anota la observación en el documento de recepción, fotografía las cajas antes de abrirlas y avisa dentro del plazo, porque una firma sin reserva puede debilitar el reclamo.

### Valor en aduana

La aduana necesita un **valor** sobre el cual calcular los impuestos, que suele partir del precio pagado y sumar ciertos costos, como flete y seguro hasta la entrada, según la regla de cada país. Declarar menos de lo pagado para ahorrar impuestos es una infracción. Si envías ejemplares gratis, por ejemplo de muestra, igual pueden tener un valor que declarar.

### El costo de llegada

El **costo de llegada** es lo que cuesta que un ejemplar esté disponible en manos del importador en el país de destino. Suma el valor de la mercancía, el flete internacional, el seguro, los impuestos de importación, los honorarios del agente de aduana, el almacenaje y los gastos de puerto, el transporte local y los imprevistos.

![Capas anidadas del costo de llegada desde el valor de los libros hasta los impuestos, gestiones y transporte final en destino](../../../assets/diagramas/clases/39-09-2.svg)

Las capas muestran que el valor de los libros es solo el núcleo. La consecuencia es que comparar precios de venta sin sumar lo demás produce decisiones equivocadas. La figura no dice quién paga cada capa: eso lo determinan el Incoterm y el contrato.

**Cálculo ficticio.** 500 ejemplares de 260 gramos pesan 130 kilos; con cajas, unos 145. Valor pactado: 6.000 u.m. por ejemplar, 3.000.000. **Aéreo:** flete supuesto 5.000 por kilo, 725.000; seguro 0,5 % del valor más flete, 18.625; valor en frontera 3.743.625. Arancel supuesto 0. Impuesto a la importación supuesto 19 %: 711.289. Agente, 150.000. Transporte local, 90.000. Sin contar el impuesto, el costo es 3.983.625, o 7.967 por ejemplar; contándolo, 4.694.914, o 9.390.

**Marítimo consolidado:** flete supuesto 450.000; seguro 17.250; valor en frontera 3.467.250; impuesto, 658.778. Sin impuesto, 3.707.250, o 7.415 por ejemplar; con él, 4.366.028, o 8.732.

El ahorro marítimo parece modesto, unos 550 por ejemplar sin impuesto, y puede costar semanas. Con más volumen la diferencia crece. Si el impuesto es recuperable para el importador, no debe entrar en el costo de la misma forma; pregúntaselo.

### Modos de transporte

La **mensajería** es simple y cara por kilo; sirve para muestras y pedidos pequeños. El **aéreo** es rápido y caro. El **marítimo** es lento y económico por kilo para volúmenes grandes, ya sea en contenedor completo o consolidado, donde compartes espacio con otras cargas y pagas por el volumen o peso que ocupas. El **terrestre** es habitual entre países vecinos. Cada uno cobra con sus propios factores de peso y volumen.

Un **contenedor** completo solo tiene sentido con muchos ejemplares. Para 500 libros, unas trece cajas de 40, no se justifica: el consolidado o el aéreo son las opciones. Pide al agente de carga cotizaciones para dos modos y compara costo y plazo.

### El embalaje de exportación

Las cajas viajan muchas veces, se apilan y sufren humedad en bodegas y bodegas de barco. El embalaje para exportar suele necesitar cartón más resistente, protección contra la humedad y, en volúmenes grandes, pallets envueltos y sujetos. Marca cada caja con su número, por ejemplo «3 de 13», el destinatario y el contenido, y que esa numeración coincida con la lista de empaque.

No sobrecargues las cajas. Un peso moderado protege a quien las manipula y a los libros del fondo. Si el agente indica un máximo, respétalo. Y prueba: una caja que se deforma al apilar tres en tu oficina no resistirá un almacén de puerto. El costo del embalaje y del pallet entra en el cálculo de llegada, igual que el tiempo de prepararlo.

### Plazos y márgenes

El plazo de un envío internacional suma preparación, documentos, retiro, espera de salida, tránsito, aduana y entrega. La aduana es lo menos predecible. Da un rango y no un día, y añade margen. Si el distribuidor tiene una campaña con fecha, trabaja hacia atrás y deja holgura de semanas, no de días.

### El precio para un distribuidor extranjero

El precio que ofreces a un distribuidor de otro país no tiene por qué calcularse igual que el local. Parte de tus costos reales, que incluyen impresión, regalía según la cláusula que rija las exportaciones, preparación, trámites y el riesgo de cobro, y comprueba que quede un margen que justifique el trabajo. Después mira el otro extremo: con ese precio, sumados flete e impuestos, ¿puede el distribuidor vender a un precio razonable en su mercado y pagar a sus librerías?

Si las dos cuentas no caben, no la fuerces con un precio que no cubre tus costos. Puedes revisar la cantidad, porque un volumen mayor abarata la impresión y el flete por unidad; cambiar de modo de transporte; o proponer una licencia. Fija además hasta cuándo vale la oferta, porque el flete, el papel y el tipo de cambio se mueven, y un precio sin fecha de vencimiento puede obligarte meses después en condiciones que ya no convienen.

### Pago y moneda

Con clientes nuevos, la prudencia suele pedir **pago anticipado**, total o parcial. Otros instrumentos, como la cobranza documentaria o la carta de crédito, tienen costos que quizá no se justifiquen en montos pequeños. Define la **moneda** y quién asume el cambio. Si facturas en la moneda del comprador y esta se debilita antes del pago, recibirás menos. Las transferencias internacionales tienen comisiones que hay que asignar.

Algunos países controlan la salida de divisas o exigen registros al exportador. Consulta a tu banco y a un contador antes.

### Seguimiento del envío

Desde que las cajas salen, alguien debe saber dónde están. Pide el número de seguimiento o de reserva, anota las fechas previstas de salida y llegada, y acuerda con el agente qué avisos enviará. Si una fecha pasa sin noticia, pregunta ese mismo día: los problemas de aduana se resuelven más barato cuando todavía no se acumulan cargos por almacenaje.

Comparte con el importador los documentos antes de la llegada, para que pueda prever el pago de impuestos y cualquier autorización. Al recibir, pide una confirmación por escrito con el conteo y el estado de las cajas, y fotografías si hay daños. Esa confirmación cierra la entrega y permite facturar el saldo. Sin ella, dos meses después la discusión sobre cuántos libros llegaron no tendrá con qué resolverse.

Por último, registra los plazos reales de cada tramo. La próxima vez que un cliente pregunte cuándo llegarán los libros, responderás con lo que ocurrió y no con lo que dice una tabla optimista.

### Devoluciones desde el extranjero

Devolver libros a través de una frontera suele costar más que su valor y puede generar impuestos o trámites de reingreso. Por eso muchas exportaciones se venden **en firme**, con un descuento mayor, o se pacta que los no vendidos se rematen o reciclen en destino. Deja la regla escrita antes de enviar, como en Consignación, devolución y descuentos.

### Imprimir en el país de destino

Imprimir allí reduce flete y tiempo, y puede evitar impuestos de importación sobre libros terminados, aunque pueden aplicar otros a los servicios o a los derechos. Exige encontrar una imprenta, enviar archivos, aprobar pruebas a distancia, asegurar el papel y el acabado, coordinar la entrega y pagar en otra moneda. Sin alguien de confianza en el lugar, un defecto de encuadernación puede descubrirse cuando ya está en las tiendas.

La impresión bajo demanda a través de una plataforma con centros en varios países es otra vía: evita tiradas y aduana visible para ti, a cambio de un costo unitario mayor y menos control de acabado. La clase POD versus tirada, de Autopublicación y plataformas online, compara ambas modalidades. Lee las condiciones vigentes de la plataforma y verifica en qué países imprime antes de contar con ella.

Licenciar la edición a una editorial local es la tercera vía: ella invierte, adapta, imprime y vende, y te paga anticipo y regalías. Ganas menos por ejemplar y arriesgas menos. Es derecho subsidiario y requiere que la autora lo permita.

### Cuando el envío es una muestra

Antes del pedido grande, el distribuidor suele pedir algunos ejemplares. Trátalos como una exportación pequeña y no como un paquete informal. Declara que son muestras, con un valor realista, confirma qué exige el país y decide quién paga flete e impuestos, que en envíos chicos pueden superar el valor de los libros. Pide al receptor que confirme la llegada y el estado, y aprovecha ese envío para medir el plazo real, probar el embalaje y detectar problemas de documentación cuando corregirlos todavía cuesta poco. Si la muestra tarda un mes en llegar, ese dato cambia el calendario que ibas a proponer para los quinientos ejemplares.

### Importar

La misma lógica vale cuando tú compras fuera: ejemplares de una imprenta extranjera, un título de otra editorial para distribuir, papel o insumos. Allí eres tú quien paga aduana e impuestos, y el costo de llegada se suma al costo unitario del libro. Antes de imprimir fuera porque el precio por ejemplar parece bajo, calcula flete, impuestos, plazo, control de calidad y qué harás si llega defectuoso.

![Comparación entre exportar ejemplares impresos, imprimir en destino y licenciar la edición a una editorial local](../../../assets/diagramas/clases/39-09-3.svg)

La comparación resume tres caminos para que un libro llegue a otro país. Cada uno traslada inversión y riesgo de manera distinta. No indica cuál es mejor: depende de la cantidad, del idioma, de los derechos y de tu capacidad de control.

## Ejemplo guiado

### Caso 1: la respuesta al distribuidor

Ficticio.

**Paso 1, derechos.** El contrato de Elisa autoriza la venta en castellano en todo el mundo, y no hay licencias previas para el país de destino. Faro Chico lo verifica en el contrato y lo anota.

**Paso 2, contenido.** El calendario usa estaciones del mismo hemisferio; se revisa que las plantas mencionadas se cultiven allí y se añade una nota.

**Paso 3, precio.** Ofrece 6.000 u.m. por ejemplar, venta en firme, con FCA en su ciudad. La editorial cubre la preparación y la exportación; Librerías del Sur paga flete, seguro e importación.

**Paso 4, respuesta.** Muestra ficticia:

> «Podemos suministrar 500 ejemplares a 6.000 cada uno, FCA nuestra ciudad, con pago del 50 % al confirmar y el resto antes del retiro. Venta en firme. Los libros estarán listos quince días después del primer pago. Para preparar documentos necesitamos sus datos de importador y la lista de requisitos de su aduana».

**Paso 5, cuenta propia.** Ingreso 3.000.000. Costos: impresión 1.500.000, regalía 10 % sobre el precio de venta de la editorial, 300.000 (según el contrato; verificar la base), preparación y exportación 80.000. Queda 1.120.000.

**Paso 6, verificación.** La base de la regalía en exportación puede ser distinta de la local; el contrato lo decide.

### Caso 2: el envío retenido

Caso inventado. Una editorial envió 200 libros con una factura que decía «material promocional, sin valor». La aduana detuvo las cajas, pidió factura con valor, cobró almacenaje y la entrega llegó después de la feria para la que estaban destinados. La corrección habría sido declarar valor real o de referencia, indicar que eran muestras y confirmar con el agente antes de despachar qué exige el país para envíos gratuitos.

### Caso 3: comparar tres caminos

Caso inventado. El distribuidor vuelve a escribir: cree que podría vender 1.500 ejemplares en tres años. Faro Chico compara tres caminos.

**Exportar.** Tres envíos de 500 en firme a 6.000 cada ejemplar. Margen por envío: 1.120.000, según el caso 1. Total 3.360.000 si se concretan los tres pedidos, con riesgo de que solo llegue el primero. La inversión en cada tanda es la impresión más la preparación.

**Licenciar.** Una editorial local paga un anticipo supuesto de 1.000.000 y una regalía del 8 % sobre su precio de venta al público, que suponemos equivalente a 15.000. Por 1.500 ejemplares vendidos serían 1.800.000 de regalías, de los que se descuenta el anticipo ya pagado. Faro Chico debe repartir con la autora según el contrato; si es por mitades, le quedan 900.000. No invierte en impresión ni en envíos.

**Imprimir allí por cuenta propia.** Ahorra flete, pero exige proveedor, control y distribuidor; con los datos disponibles no puede estimarlo y lo deja como pendiente de cotización.

**Lectura.** Exportar promete más dinero y concentra riesgo y trabajo. Licenciar da menos, con poca inversión y sin control sobre la promoción. La decisión depende de la caja disponible, de la confianza en la demanda y de cuánto quiera la editorial dedicarse a ese mercado. No hay respuesta correcta sin esos datos, y el ejercicio consiste en mostrarlos.

El primer paso acordado es prudente: enviar un pedido de 200, a condiciones conocidas, y revisar a los seis meses con ventas reales. Con un envío menor el costo por ejemplar subirá, porque los gastos fijos de agente y trámites se reparten entre menos libros, así que hay que recalcularlo antes de prometer el mismo precio. Esa diferencia es el precio de comprar información en lugar de apostar la tirada completa, y conviene escribirla en la decisión para que nadie la interprete después como un error de cálculo.

## Práctica

### Taller: simulación de llegada

**Materiales.** Un título real o simulado con peso; una hoja de cálculo; fuentes oficiales de aduana o impuestos del país elegido, o supuestos marcados; si puedes, una cotización de agente de carga.

**Tiempo.** Unos 120 minutos.

1. **Destino y derechos (15 min).** Elige país y comprueba qué autoriza el contrato.
2. **Pedido (10 min).** Cantidad, peso, cajas.
3. **Incoterm (15 min).** Elige uno y escribe quién paga qué.
4. **Transporte (20 min).** Dos modos, con costo y plazo.
5. **Impuestos (20 min).** Clasificación probable, arancel e impuesto, con fuente y fecha o marcados como supuestos.
6. **Cálculo (20 min).** Costo total y por ejemplar.
7. **Documentos y calendario (20 min).** Lista, responsable y plazo.

**Entregables.** `costo-llegada.csv` y `documentos-exportacion.md`.

### Contraste

Compara tu cálculo con lo que cobraría un distribuidor local que ya importa. Si no puedes conseguir su precio, anótalo como pendiente.

## Ejercicios

### 1. Peso total

Calcula el peso de 800 ejemplares de 260 gramos con 10 % de embalaje.

**Criterio de aceptación:** cálculo. **Solución:** 208 kilos más 20,8, 228,8 kilos.

### 2. Incoterm

El comprador quiere que los libros lleguen a su bodega sin ocuparse de nada. ¿Qué regla se acerca y qué debes comprobar?

**Criterio:** nombre y condiciones. **Solución:** DDP; comprueba que puedas actuar como importador o contratar quien lo haga, y que conoces los impuestos.

### 3. Costo por ejemplar

Valor 2.000.000, flete 400.000, seguro 12.000, agente 150.000, local 60.000, 400 ejemplares, sin impuestos.

**Criterio:** suma y división. **Solución:** 2.622.000; 6.555 por ejemplar.

### 4. Cambio

Cobrarás 1.000 unidades de moneda extranjera. Al pactar valía 900 u.m. cada una y al pagar 855. ¿Cuánto pierdes?

**Criterio:** cálculo y medida de protección. **Solución:** 45.000; se puede cobrar anticipado o pactar en tu moneda.

### 5. Lista de documentos

Escribe la lista para un envío terrestre de libros y marca cuáles confirmarás con el importador.

**Criterio:** al menos cinco, con responsable. **Pista:** incluye el documento de transporte terrestre.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Vender donde no hay derechos | No se leyó el contrato | Verificar territorio antes de cotizar |
| «Envío incluido» sin saber qué | Sin Incoterm | Pactar regla y lugar |
| Costo final mucho mayor | Impuestos y gestiones omitidos | Calcular costo de llegada |
| Cajas retenidas | Documentos incompletos o incoherentes | Confirmar lista y revisar datos |
| Impago | Crédito a cliente desconocido | Pedir anticipo |
| Devolución imposible | No se previó | Pactar firme o destino de sobrantes |

El error más grave es exportar sin derechos, porque puede convertir un buen negocio en un conflicto legal con la autora o con otro licenciatario. El más caro en dinero suele ser no calcular los gastos en destino: cada uno parece pequeño y juntos pueden superar el valor de la mercancía en envíos chicos.

## Autoevaluación

**1. ¿Qué no determina un Incoterm?**

<details><summary>Respuesta</summary>

La transferencia de propiedad, el precio, la forma de pago, las consecuencias del incumplimiento ni la ley aplicable. Se pactan aparte.

</details>

**2. ¿Qué diferencia práctica hay entre FCA y DDP?**

<details><summary>Respuesta</summary>

En FCA el vendedor entrega despachado para exportación al transportista del comprador; en DDP asume además el transporte hasta destino y la importación con sus impuestos.

</details>

**3. ¿Qué incluye el costo de llegada?**

<details><summary>Respuesta</summary>

Valor, flete, seguro, impuestos, agente, gastos de puerto y almacenaje, transporte local e imprevistos.

</details>

**4. ¿Por qué no puede darse por sentado que los libros no pagan arancel?**

<details><summary>Respuesta</summary>

Depende del país, del origen, de los acuerdos y de cómo se clasifique el producto. Hay que verificar la norma vigente.

</details>

**5. ¿Por qué se suele vender en firme al exportar?**

<details><summary>Respuesta</summary>

Porque devolver a través de una frontera es caro y con trámites; la venta en firme con mayor descuento evita ese costo.

</details>

**6. ¿Qué revisarías de derechos?**

<details><summary>Respuesta</summary>

Territorio e idioma cedidos, licencias previas y permisos de imágenes y citas.

</details>

**7. ¿Cuándo consideras un contenedor completo?**

<details><summary>Respuesta</summary>

Cuando el volumen llena una parte suficiente para que sea más económico que consolidar, según cotización.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Incoterms | Incoterms | Reglas de la Cámara de Comercio Internacional sobre entrega, costos y riesgos. |
| Arancel | customs duty | Impuesto a la importación. |
| Sistema Armonizado | Harmonized System | Nomenclatura internacional para clasificar mercancías. |
| Costo de llegada | landed cost | Todo lo que cuesta poner la mercancía disponible en destino. |
| Factura comercial | commercial invoice | Documento de venta con datos y valor para la aduana. |
| Lista de empaque | packing list | Contenido, peso y medidas de cada bulto. |
| Agente de carga | freight forwarder | Intermediario que organiza el transporte internacional. |
| Carga consolidada | less than container load | Carga que comparte contenedor con otras. |

## Evidencia y criterio de aceptación

El artefacto es `costo-llegada.csv` con `documentos-exportacion.md`: simulación del costo de llegada de un envío internacional con documentos requeridos.

Lista de verificación:

- Se comprobó el derecho a vender en el territorio.
- Se indica Incoterm, lugar y quién paga cada costo.
- Hay dos modos de transporte comparados.
- Impuestos con fuente y fecha, o marcados como supuestos.
- Costo total y por ejemplar, con y sin impuesto recuperable.
- Lista de documentos con responsable y calendario.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Costo | Solo flete | Costo de llegada completo | Escenarios por modo y cambio |
| Documentos | Lista genérica | Con responsables | Confirmada con importador o agente |
| Riesgos | Ausentes | Identificados | Con medida y decisión |

## Límites

La clase es una introducción. No sustituye a un agente de aduana, ni describe los requisitos de ningún país. Tampoco trata el régimen de envíos de libros entre particulares, las zonas de libre comercio, los seguros de crédito a la exportación ni los apoyos públicos, que existen en algunos países con condiciones que cambian de una convocatoria a otra. Si alguno de ellos te interesa, búscalo en el organismo oficial de promoción de exportaciones de tu país y lee sus bases antes de incluirlo en tus números como ingreso o ahorro. Aranceles, impuestos, acuerdos, restricciones de contenido, sanciones y requisitos cambian y deben verificarse en fuentes oficiales vigentes. Las reglas Incoterms tienen un texto protegido que conviene consultar directamente; aquí solo se resumen.

Lo jurídico, lo cambiario y lo tributario dependen de la ley aplicable; no es asesoría legal ni contable. En ética, no declares valores falsos ni desvíes mercancía. En sostenibilidad, el transporte aéreo suele tener mayor impacto que el marítimo por unidad y distancia; es un factor para decidir, junto con el plazo. Si usas inteligencia artificial para buscar códigos o tasas, no confíes en su respuesta sin verificarla en la fuente oficial y declara el uso.

### ¿Puedo enviar libros por correo como paquete normal?

Para cantidades pequeñas, a menudo sí, con las declaraciones que el correo y el país de destino exijan. Verifica los límites de peso y la documentación; un envío comercial no se vuelve particular por ir en un paquete.

### ¿Quién debería asumir la devolución de cajas rechazadas en aduana?

Debe estar escrito antes de enviar. Si el rechazo se debe a un documento mal hecho por el vendedor, lo lógico es que lo asuma él; si se debe a un requisito de importación que correspondía al comprador, el comprador. En la práctica hay casos mixtos, y por eso conviene confirmar la lista de requisitos entre las dos partes. A veces regresar la carga cuesta más que abandonarla o destruirla en destino, con sus propios costos y permisos: pregunta al agente qué opciones existen antes de necesitarlas.

### ¿Y vender en digital al extranjero?

No hay aduana física, pero sí derechos territoriales, impuestos sobre servicios digitales y reglas de cada plataforma. Se trata en Ebooks y distribución digital.

## Fuentes

- Cámara de Comercio Internacional, página sobre las reglas Incoterms 2020. Qué respalda: el alcance de las reglas y la lista de términos resumidos (oficial, consultada el 2026-12-26).
- Organización Mundial de Aduanas, Sistema Armonizado de Designación y Codificación de Mercancías, capítulo 49. Qué respalda: la clasificación de los libros impresos (sugerida, no consultada en esta versión).
- UNESCO, Acuerdo para la importación de objetos de carácter educativo, científico o cultural (Florencia, 1950). Qué respalda: el compromiso de facilidades de importación para libros entre países parte (sugerida, no consultada en esta versión).
- FAO, Convención Internacional de Protección Fitosanitaria, NIMF 15. Qué respalda: los requisitos para embalaje de madera (sugerida, no consultada en esta versión).
- CERLALC, estudios de comercio exterior del libro en Iberoamérica. Qué respalda: el contexto regional de exportaciones e importaciones (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Esta clase amplía Logística y almacenaje y usa las condiciones de Consignación, devolución y descuentos. Los derechos se ven en Propiedad intelectual y derechos; la adaptación del contenido, en Localización, traducción e internacionalización.

El siguiente paso es Ebooks y distribución digital. Allí no hay cajas ni aduanas, pero sí territorios, formatos, precios por país y datos que deben estar correctos en cada tienda. Compara tu cálculo con lo que costaría llegar a ese mismo país solo en digital.

---

<div align="center">

**[← Clase 39.08](../../39/08/README.md) · [📘 Bloque 39](../../../partes/39-cadena-de-suministro-distribucion-y-ventas.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 39.10 →](../../39/10/README.md)**

[⏮ Bloque 38](../../../partes/38-direccion-y-gerencia-editorial.md) · [Bloque 40 ⏭](../../../partes/40-marketing-del-libro-y-comunidad.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
