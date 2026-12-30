<div align="center">

# 📗 Clase 40.16 — Proyecto: plan de distribución de un título

**Bloque 40 · Cadena de suministro, distribución y ventas · clase 16 de 16**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 40.15](../../40/15/README.md) · [📘 Bloque 40](../../../partes/40-cadena-de-suministro-distribucion-y-ventas.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 41.01 (otro bloque) →](../../41/01/README.md)**

[⏮ Bloque 39](../../../partes/39-direccion-y-gerencia-editorial.md) · [Bloque 41 ⏭](../../../partes/41-marketing-del-libro-y-comunidad.md)

</div>

---

**Roles que más usan esta parte:** [Gerente comercial y de ventas](../../../roles/gerente-comercial-ventas.md) · [Especialista en preprensa y producción gráfica](../../../roles/especialista-preprensa.md) · [Analista de datos editoriales](../../../roles/analista-datos-editoriales.md) · [Librero/a](../../../roles/librero.md) · [Organizador/a de ferias y festivales](../../../roles/organizador-ferias-festivales.md)

## Antes de empezar

Este es el proyecto que cierra el bloque. Traes la cadena de Cadena del libro: autor a lector, las condiciones de Distribuidores y mayoristas, el trato con Librerías: independientes, cadenas y online, los efectos de Consignación, devolución y descuentos, la logística, los canales directos, institucionales, digitales y de exportación, el precio, el stock, los datos y la trazabilidad. Ahora todo tiene que caber en un solo documento que no se contradiga.

El caso sigue siendo *Huertos en poco espacio*, de la editorial ficticia Faro Chico: tres personas, un libro en rústica de 160 páginas y unos 260 gramos, precio de 15.000 u.m. y primera tirada de 1.000 ejemplares. La autora, Elisa Mardones, tiene una lista de correo de unas 1.200 personas. Todas las cifras son inventadas para practicar.

Vas a producir `plan-distribucion.md`, `simulacion-ingresos.csv` y `calendario-lanzamiento.csv`: un plan de distribución completo con simulación de ingresos y calendario de lanzamiento. Puedes usar un título real propio, siempre que no publiques datos ajenos sin permiso.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Elegir canales para un título y justificar por qué se incluyen o se descartan.
2. Reunir condiciones comerciales con fecha de consulta y distinguir acuerdos de supuestos.
3. Construir una simulación de ingresos con devoluciones y varios escenarios.
4. Integrar precio, logística y stock sin contradicciones entre canales.
5. Elaborar un calendario de lanzamiento con dependencias y responsables.
6. Definir qué datos se medirán, qué riesgos existen y cuándo se cambiará el plan.

## Por qué importa

Cada decisión de este bloque parece razonable por separado. El problema aparece al juntarlas: la tienda propia ofrece un descuento que las librerías ven como competencia, la preventa promete un envío antes de que la imprenta entregue, el plan cuenta como ingreso de marzo un pago que llega en junio, o los ejemplares asignados suman más que la tirada. Un plan sirve para que esas colisiones ocurran en el papel, donde corregirlas es barato.

El proyecto también obliga a una honestidad poco frecuente. Si el resultado del primer año es negativo, el plan debe decirlo y mostrar qué habría que cambiar, no retocar supuestos hasta que salga positivo.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Canales | Cada uno con condiciones, riesgo y trabajo | Determina alcance y margen |
| Coherencia | Un precio y un inventario para todos | Evita promesas incompatibles |
| Simulación | Escenarios con devoluciones | Muestra el rango, no un deseo |
| Calendario | Dependencias con fecha y responsable | Convierte la intención en trabajo |
| Seguimiento | Datos, umbrales y revisión | Permite corregir a tiempo |

## La idea, paso a paso

### Qué es un plan de distribución

Un **plan de distribución** es el documento que dice cómo un título concreto llegará a sus lectores, en qué condiciones, con qué dinero y trabajo, y cómo se sabrá si funciona. No es un catálogo de canales posibles ni un plan de marketing, aunque se apoye en él. El marketing busca que alguien quiera el libro; la distribución busca que, cuando lo quiera, pueda conseguirlo. Si uno avanza sin el otro, hay campaña sin ejemplares o cajas sin demanda.

Sus lectores son quienes van a ejecutar y aprobar: tú, la socia que maneja el dinero, quizá la autora. Debe poder leerse en quince minutos y consultarse durante un año.

![Secuencia de seis pasos para construir un plan de distribución desde el lector hasta la revisión con datos](../../../assets/diagramas/clases/40-16-1.svg)

La secuencia empieza en el lector porque los canales se eligen por dónde está, no por cuál es conocido. Sostiene que un cambio en un paso obliga a revisar los siguientes: otro descuento cambia la simulación y quizá el stock. No es lineal en la práctica; es normal volver atrás varias veces.

### La estructura del documento

Un orden que funciona es este: una primera página con la decisión pedida, el resultado esperado en cada escenario y los tres riesgos principales; después lector y objetivo, canales, condiciones, precio e inventario, simulación, operación, calendario, seguimiento y anexos. Quien aprueba lee la primera página; quien ejecuta, el calendario y la operación; quien revisa las cifras, los anexos.

Cada sección termina en una decisión, no en una descripción. «Los viveros son un canal con público afín» describe. «Entregaremos 100 ejemplares en consignación a tres viveros, con liquidación mensual, y revisaremos en el mes cuatro» decide. Si una sección no puede terminar así porque falta un dato, escríbelo como pendiente, con quién lo conseguirá y antes de qué fecha.

Pon en la cabecera la versión y la fecha. Un plan cambia, y dos personas trabajando sobre copias distintas con descuentos distintos es un modo frecuente de equivocarse. Conserva las versiones anteriores para poder explicar qué se sabía cuando se decidió.

### Empezar por el lector y el objetivo

Escribe quién es el lector y en qué situación busca el libro. Para *Huertos*, supón: personas en departamentos que quieren cultivar en balcones, que compran en viveros, buscan en línea en primavera y, algunas, siguen a la autora. De ahí salen los canales candidatos.

Escribe también un objetivo que se pueda comprobar. «Vender mucho» no sirve. «Colocar y vender al menos 600 ejemplares en doce meses sin caja negativa mayor de lo que la editorial puede financiar» sí, porque tiene cantidad, plazo y restricción. Di cuánto puedes perder como máximo; sin ese límite, ningún escenario es inaceptable.

El objetivo también ordena las prioridades cuando algo falla. Si la restricción es la caja, preferirás canales que paguen pronto aunque vendan menos; si es dar a conocer a la autora, aceptarás más consignación y más trabajo. Dos planes distintos pueden ser correctos para el mismo libro, siempre que cada uno diga qué está buscando y qué sacrifica. Lo que no funciona es querer a la vez el máximo alcance, el mínimo riesgo y el cobro inmediato sin reconocer que compiten.

### Elegir y descartar canales

Para cada canal responde cinco preguntas: ¿llega a mi lector?, ¿qué condiciones pide?, ¿cuánto deja por ejemplar?, ¿cuánto trabajo y capital exige?, ¿qué riesgo conservo? Luego decide incluir, probar con poca cantidad o descartar, y escribe el motivo.

El descarte es parte del plan. La compra pública puede ser atractiva y exigir inscripción, documentos y plazos que una editorial de tres personas no alcanzará para este lanzamiento; la exportación, igual. Anota «no en el primer año, revisar en el mes nueve». Así nadie los improvisa a mitad de camino.

### Condiciones con fecha

Una **condición comercial** incluye descuento, base sobre la que se calcula, quién paga el transporte, derecho y plazo de devolución, plazo de pago, reportes y duración. Cada una lleva fuente y fecha de consulta, porque las tarifas de plataformas, las cotizaciones y las políticas cambian. Si la cifra viene de una web, guarda la dirección y una copia; si viene de una conversación, pide confirmación escrita.

![Capas anidadas que clasifican los números del plan según su respaldo, desde documentos firmados hasta apuestas sin base](../../../assets/diagramas/clases/40-16-2.svg)

Las capas ordenan la confianza. Sostiene que un número de la capa exterior, un supuesto, puede usarse, pero debe verse como tal. Que algo esté acordado no garantiza que ocurra: un distribuidor puede pagar tarde. La clasificación informa sobre el respaldo, no sobre el resultado.

Conviene tener además una **hoja de negociación** por canal relevante: qué pides, qué estás dispuesto a ceder y en qué punto dices que no. Con el distribuidor, quizá aceptes un porcentaje algo mayor a cambio de reportes mensuales; con una librería, un descuento algo menor en compra firme que en consignación. El límite sale del piso de precio y de tu caja, no del entusiasmo del momento. Cuando una condición cambie en la conversación, actualiza la simulación antes de aceptar, aunque eso signifique contestar al día siguiente.

### Un precio para todos los canales

El **precio al público** se decide una vez, sobre el piso calculado en Precios fijos y políticas de descuento, y se refleja igual en ficha, cubierta, tienda y catálogo, salvo los descuentos que la ley y los acuerdos permitan. Si tu país tiene precio fijo, la venta directa y las ferias tienen límites propios. Esto depende de la ley aplicable; no es asesoría legal.

Revisa además las ofertas ocultas: envío gratis, regalos, paquetes, preventa rebajada. Para una librería pueden equivaler a un descuento, y para la ley de algunos lugares también. La edición digital tiene su precio y sus reglas, que conviene definir en la misma tabla.

La versión digital merece su propia fila aunque salga después. Indica formato, plataformas o proveedores, precio, parte que recibe la editorial y quién revisa el archivo y los metadatos, como viste en Ebooks y distribución digital. No sumes sus ventas a las impresas: no consumen ejemplares de la tirada, sus condiciones son otras y la cifra conjunta escondería cuál de las dos sostiene el título. Si el contrato con la autora no cubre ese formato, la fila queda bloqueada hasta firmarlo.

### El inventario único

Los 1.000 ejemplares se reparten una sola vez. Asignación inicial: 600 al distribuidor, 100 a viveros, 150 a venta directa y eventos, 100 de reserva y 50 para autora, prensa, depósito y promoción. La suma es 1.000. La reserva es lo que permite mover ejemplares al canal que rote más.

Si la preventa vende 90, salen de los 150 de venta directa, no de la nada. Si una institución pide 80, se sabe de qué bolsa saldrían y qué deja de poder atenderse.

Planifica también el movimiento de la reserva. Escribe qué condición permite sacarla, quién lo decide y cómo se registra. Por ejemplo: se entrega a un vivero cuando le queden menos de tres ejemplares y la venta directa del mes no los necesite. Sin regla, la reserva se consume en el primer pedido que llega y no queda nada para el canal que mejor responda en primavera. Revisa además los ejemplares no destinados a venta: si prensa o la autora necesitan más de 50, el aumento sale de la reserva y se anota.

### La simulación de ingresos

Una **simulación** calcula qué pasaría con distintos supuestos. No predice. Separa tres bloques. **Ingresos**: unidades vendidas por canal multiplicadas por lo que recibe la editorial. **Costos variables**: regalía, gestión de devoluciones, comisiones. **Costos fijos del título**: edición, impresión de la tirada, lanzamiento, transporte y almacenaje.

La impresión es fija una vez decidida la tirada: se paga por los ejemplares fabricados, se vendan o no. Restarla solo por los vendidos hace que todo plan parezca rentable.

Arma al menos tres escenarios, y que difieran en algo que importe: cuánto se devuelve, cuánto se vende por cada canal y qué descuento termina pidiendo el mercado. El bajo no debe ser apocalíptico, sino un mal resultado verosímil.

### Construir la hoja para que se pueda cambiar

La simulación vale si al cambiar un supuesto se recalcula todo. Separa una pestaña o un bloque de **supuestos**, con nombre, valor, unidad, respaldo y fecha, y otro de **cálculo** que solo tome datos de allí. No escribas un número dentro de una fórmula: la regalía, el descuento o el número de ejemplares deben estar una sola vez.

Una fila por canal y escenario basta: asignados, devueltos, vendidos, ingreso unitario, ingreso, regalía y gestión. Debajo, los costos fijos y el resultado. Añade tres controles que avisen: que la asignación sume la tirada, que ningún canal venda más de lo asignado y que los vendidos más los que quedan más los no destinados a venta vuelvan a dar la tirada. En el caso central, 615 vendidos, 50 no destinados a venta y 335 en existencia suman 1.000.

El archivo `simulacion-ingresos.csv` guarda la tabla de resultados; como un CSV no conserva fórmulas, anota en el plan cómo se calcula cada columna o conserva también la hoja original.

### Devoluciones, ingresos y caja

Un ejemplar enviado no es un ejemplar vendido. Resta los retornos antes de contar el ingreso y suma el costo de gestionarlos. Separa además **resultado** y **caja**: el resultado dice si el título gana o pierde en el periodo; la caja, cuándo entra y sale el dinero. Un título puede terminar ganando y dejar tres meses sin fondos para pagar la imprenta.

### Sensibilidad: qué supuesto pesa más

Un análisis de **sensibilidad** cambia un solo supuesto y mira cuánto se mueve el resultado. Sirve para saber dónde conviene confirmar antes. En el caso central, pasar la devolución de 30 % a 45 % empeora el resultado en 468.000. Subir el precio a 16.000 manteniendo las mismas unidades lo mejora en 280.050, de -1.217.250 a -937.200, porque el distribuidor entregaría 6.720, el vivero 10.400, la venta directa 14.470 y la regalía subiría a 1.600.

La segunda cifra esconde un supuesto fuerte: que se venden los mismos ejemplares con un precio más alto. Puede que no. La sensibilidad muestra cuánto importa un número, no qué probable es que cambie. Combínala con lo que sabes: la devolución depende en parte de cuántos ejemplares coloques, y colocar menos puede reducirla y también reducir las ventas.

### Logística, stock y datos

El plan dice quién guarda, quién despacha, en qué días, con qué embalaje y a qué costo. Fija el punto de reimpresión y las fechas de revisión, como en Gestión de stock y reimpresiones. Asigna código de lote a la tirada, como en Trazabilidad y sostenibilidad logística. Y define, con lo visto en Datos de ventas: fuentes y uso, qué se medirá, de qué fuente, cada cuánto y con qué umbral se actuará.

### Qué se mide y cuándo se actúa

Elige pocos indicadores ligados a decisiones. Ventas directas acumuladas, cada mes, desde la tienda y el registro de eventos: si al mes tres van menos de 40, se revisa la comunicación y no se amplía el stock propio. Devoluciones informadas por el distribuidor, cada trimestre: si superan el 20 % de lo enviado en el primer informe, se habla con las tiendas y se frena la reposición. Disponible total, cada mes: con unas 51 ventas mensuales en el caso central, un plazo de mes y medio y un colchón de 40, el aviso de reimpresión está cerca de 117 ejemplares. Saldo de caja, cada mes: si baja del mínimo acordado, se posterga todo gasto no comprometido.

Los umbrales son del ejercicio. Lo importante es que estén escritos antes, para que la revisión no consista en buscar razones por las que la mala noticia todavía no cuenta.

### Riesgos

![Cuatro cuadrantes que cruzan la probabilidad de cada riesgo con el daño que causaría al plan de distribución](../../../assets/diagramas/clases/40-16-3.svg)

El cuadro ayuda a repartir la atención. La conclusión es que no todos los riesgos piden un plan, pero los probables y graves sí, antes de lanzar. La posición de cada riesgo es un juicio; discútelo y revísalo con lo que vaya pasando.

Cada riesgo se escribe con su **señal** y su **respuesta**: «si al mes cuatro el distribuidor informa más de 20 % de retornos, se frena la reposición y se habla con las tres tiendas que más devuelven».

Las respuestas se preparan según lo que se pueda revertir. Frenar una reposición o cancelar un anuncio es fácil; recuperar ejemplares enviados o deshacer un descuento público, no tanto. Ante señales débiles, empieza por lo reversible y fija una nueva fecha de lectura. Reserva las decisiones difíciles de deshacer para cuando tengas un dato de buena calidad.

### Acuerdos con quienes no escriben el plan

El plan compromete a terceros que quizá no lo lean: la imprenta, el distribuidor, los viveros y la autora. Antes de darlo por aprobado, confirma con cada uno la parte que le toca, en un mensaje corto con cantidades y fechas. A la autora, por ejemplo, qué se espera de su lista de correo, en qué semana y con qué enlaces de compra, incluyendo los de librerías y viveros además de la tienda propia. A los viveros, cuántos ejemplares, cómo se cuentan y cuándo se liquidan. Lo que alguien no ha confirmado sigue en la capa de supuestos, aunque figure en el calendario.

También decide quién puede cambiar el plan. Si cualquiera promete un descuento o aparta ejemplares, la coherencia se pierde en pocas semanas. Una regla sencilla: toda condición nueva pasa por quien mantiene la hoja, que la anota, revisa la asignación y responde.

### El calendario

El calendario se construye hacia atrás desde la fecha de lanzamiento. Primero lo que no se puede mover, como la temporada; luego lo que depende de terceros: imprenta, registro en el distribuidor, ficha en tiendas, con sus plazos reales. Cada tarea tiene responsable, fecha, dependencia y entregable. Deja holgura donde otro decide por ti.

## Ejemplo guiado

### Caso 1: canales y condiciones de Huertos

Todo ficticio; condiciones supuestas con fecha 2026-12-26, pendientes de confirmar por escrito.

| Canal | Ejemplares | Recibe la editorial | Cobro | Devolución |
| --- | --- | --- | --- | --- |
| Distribuidor a librerías | 600 | 6.300 (40 % librería, 18 % distribución) | Trimestral | Sí |
| Viveros en consignación | 100 | 9.750 (35 % de descuento) | Mensual | Sí |
| Directa y eventos | 150 | 13.500 (tras 450 de cobro y 1.050 de preparación) | Inmediato | Reclamos |
| Reserva | 100 | según destino | - | - |
| Autora, prensa, depósito | 50 | 0 | - | - |

A todos los ejemplares vendidos se descuenta después la regalía de 1.500. Se descartan para el primer año la compra pública y la exportación; la edición digital se prepara en el mes tres.

**Cómo se lee la tabla.** La columna de cobro explica por qué la venta directa, con solo 150 ejemplares, pesa tanto en los primeros meses. La de devolución recuerda que 700 ejemplares pueden volver y que sus ingresos son provisionales. Ninguna columna muestra el trabajo, así que el plan añade una estimación: si cada pedido directo pide 20 minutos y la hora de una persona se valora en 6.000 u.m., preparar 120 pedidos de un ejemplar son 40 horas, 240.000 u.m. La simulación no las resta porque supone que se hacen con la estructura existente; el plan lo dice expresamente. Si se restaran, el resultado central bajaría a -1.457.250.

### Caso 2: la simulación a doce meses

**Costos fijos del título.** Edición 1.500.000; impresión 3.000.000; lanzamiento 300.000; transporte inicial al distribuidor 60.000; almacenaje 30.000 al mes, 360.000 al año. Total: 5.220.000.

**Escenarios.** En el favorable, 15 % de devolución del distribuidor, viveros venden 90 y la venta directa 150. En el central, 30 % de devolución, viveros 75 y directa 120. En el bajo, 30 % de devolución, librerías con 50 % de descuento (la editorial recibe 4.800), viveros 60 y directa 90.

| Concepto | Favorable | Central | Bajo |
| --- | --- | --- | --- |
| Vendidos por distribuidor | 510 | 420 | 420 |
| Vendidos en total | 750 | 615 | 570 |
| Ingreso distribuidor | 3.213.000 | 2.646.000 | 2.016.000 |
| Ingreso viveros | 877.500 | 731.250 | 585.000 |
| Ingreso directa | 2.025.000 | 1.620.000 | 1.215.000 |
| Ingreso total | 6.115.500 | 4.997.250 | 3.816.000 |
| Regalía | 1.125.000 | 922.500 | 855.000 |
| Gestión de retornos (400) | 36.000 | 72.000 | 72.000 |
| Costos fijos | 5.220.000 | 5.220.000 | 5.220.000 |
| Resultado | -265.500 | -1.217.250 | -2.331.000 |
| Ejemplares al cierre | 200 | 335 | 380 |

**Lectura.** Ningún escenario recupera todo en doce meses. Sin contar la edición, el favorable deja 1.234.500, el central 282.750 y el bajo -831.000. Los ejemplares restantes tienen un valor posible, no seguro, y no se cuentan como ingreso.

**Qué faltaría.** En el favorable, unos 23 ejemplares más en venta directa, que dejan 12.000 cada uno tras regalía, o 56 por distribuidor, a 4.800. En el central, 102 directos o 254 por distribuidor. La editorial no tiene evidencia de que pueda vender 102 directos adicionales.

**Decisión.** El plan se aprueba solo si la editorial puede sostener una pérdida como la del caso central. Las alternativas son reducir costo de edición o lanzamiento, buscar un apoyo o una compra anticipada confirmada, revisar el precio con el efecto en la demanda, o no publicar todavía. Cada una se simula en su propia columna.

**La caja del escenario central, por trimestre.** Se supone que la autora cobra la regalía al cierre del año y que el distribuidor paga dentro del año todo lo vendido, lo cual es optimista.

| Periodo | Entradas | Salidas | Saldo acumulado |
| --- | --- | --- | --- |
| Antes del lanzamiento | 0 | 4.710.000 | -4.710.000 |
| Trimestre 1 | 1.053.750 | 240.000 | -3.896.250 |
| Trimestre 2 | 1.923.000 | 90.000 | -2.063.250 |
| Trimestre 3 | 1.104.750 | 126.000 | -1.084.500 |
| Trimestre 4 | 915.750 | 126.000 | -294.750 |
| Cierre: regalía | 0 | 922.500 | -1.217.250 |

El saldo final coincide con el resultado, lo que sirve de control. El punto más bajo está antes de vender: la editorial necesita disponer de 4.710.000, no solo de la diferencia final.

### Caso 3: el calendario

| Momento | Tarea | Depende de | Responsable |
| --- | --- | --- | --- |
| Mes -4 | Precio, condiciones por escrito, ISBN y ficha | Cotizaciones | Dirección |
| Mes -3 | Alta en distribuidor y aviso a viveros | Ficha completa | Ventas |
| Mes -2 | Archivos finales y orden a imprenta; 50 % del pago | Pruebas aprobadas | Producción |
| Mes -1 | Recepción, conteo, lote; envío a distribuidor | Imprenta | Ventas |
| Mes -1 | Preventa con fecha de envío posterior a recepción | Fecha confirmada | Comunicación |
| Mes 0 | Lanzamiento, primer despacho, evento | Stock en tiendas | Todos |
| Mes +1 | Primera revisión de directa y viveros | Registro | Dirección |
| Mes +4 | Primer informe trimestral y cobro supuesto a 45 días | Distribuidor | Administración |
| Mes +6 | Decisión sobre reimpresión y edición digital | Datos | Dirección |
| Mes +12 | Cierre: resultado, stock y lecciones | Todo lo anterior | Todos |

**Caja.** Antes de cobrar una sola venta del distribuidor, la editorial ha pagado edición e impresión, 4.500.000, más parte del lanzamiento. Las ventas directas y la preventa alivian los primeros meses, pero no los cubren. El plan debe decir de dónde sale ese dinero.

### Caso 4: una oferta que llega a mitad de camino

Ficticio. En el mes dos, una cadena de tiendas de jardinería pide 150 ejemplares con 50 % de descuento, pago a noventa días y derecho a devolución total.

**Paso 1, inventario.** La reserva tiene 100 ejemplares. Faltan 50, que saldrían de viveros o de venta directa, o de una reimpresión.

**Paso 2, dinero.** A 7.500 por ejemplar, sin distribuidor, menos 1.500 de regalía, quedan 6.000 por venta antes del transporte. Los ejemplares ya están impresos, de modo que cada venta mejora la caja futura; cada devolución agrega el costo de traerla.

**Paso 3, coherencia.** Se revisa el contrato con el distribuidor, que podría tener exclusividad en librerías o cadenas, y el efecto sobre los viveros que ya venden el libro cerca.

**Paso 4, decisión.** Se contraofertan 60 ejemplares de la reserva, con devolución limitada a seis meses. Si la cadena acepta, se actualizan asignación, simulación y punto de reimpresión, y se guarda la versión anterior del plan.

**Lo que muestra.** Una buena oferta también es un cambio de plan. Se evalúa con las mismas tablas, no con la cifra grande del pedido.

La cadena también pregunta si puede recibir los ejemplares antes que las librerías del distribuidor. Aceptarlo daría una ventaja visible a un solo comprador y podría dañar la relación con los demás, así que Faro Chico propone la misma fecha para todos. Esa conversación se anota junto a la oferta, porque explica por qué se rechazó una condición que no aparece en ninguna cifra.

## Práctica

### Taller: tu plan de distribución

**Materiales.** Un título real o el simulado, las tablas que hiciste en el bloque y una hoja de cálculo.

**Tiempo.** Entre cuatro y cinco horas, en dos sesiones.

1. **Lector y objetivo (20 min).** Con límite de pérdida.
2. **Canales (40 min).** Tabla de inclusión y descarte.
3. **Condiciones (40 min).** Con fuente, fecha y tipo de respaldo.
4. **Precio e inventario (25 min).** Piso, política y asignación que sume la tirada.
5. **Simulación (60 min).** Tres escenarios con devoluciones, resultado y caja mensual.
6. **Operación (35 min).** Logística, lote, punto de reimpresión.
7. **Calendario (30 min).** Hacia atrás desde el lanzamiento.
8. **Datos y riesgos (30 min).** Indicadores, umbrales y respuestas.

**Entregables.** `plan-distribucion.md`, `simulacion-ingresos.csv` y `calendario-lanzamiento.csv`.

### Plantilla de una ficha de supuesto

Para cada número dudoso, completa: nombre del supuesto, valor, unidad, por qué ese valor, qué capa de respaldo tiene, quién lo confirmará, antes de qué fecha y qué parte del plan cambia si resulta distinto. Muestra inventada: «Devolución del distribuidor, 30 %, porcentaje de lo enviado; sin historia propia; supuesto declarado; se pedirá referencia al distribuidor antes de firmar; si supera 45 %, se reduce el envío inicial y se rehace la caja».

No hace falta una ficha para cada celda. Hazla para los cinco o seis valores que más mueven el resultado según tu sensibilidad. Las demás cifras pueden ir en la tabla de supuestos con su origen en una línea.

### Revisión cruzada

Entrega el plan a otra persona y pídele que encuentre un número sin origen, dos cifras que se contradigan y una tarea sin responsable. Corrige antes de dar por cerrado.

## Ejercicios

### 1. Asignación

Una tirada de 800 con 500 al distribuidor, 120 a tiendas propias, 150 a directa y 60 para prensa y autora. ¿Es posible?

**Criterio de aceptación:** suma y corrección. **Solución:** suman 830; sobran 30 asignados que no existen. Hay que recortar o imprimir más y recalcular.

### 2. Escenario nuevo

En el caso central, la devolución sube a 45 % con las mismas ventas en viveros y directa. Calcula el resultado.

**Criterio:** ingresos, regalía, retornos y resultado. **Solución:** el distribuidor vende 330, ingresa 2.079.000; total 4.430.250; regalía 787.500; retornos 270 por 400, 108.000; resultado -1.685.250.

### 3. Origen del número

Clasifica: «40 % de librería», «la imprenta tarda cinco semanas», «venderemos 150 en eventos».

**Criterio:** capa y qué falta para subir de capa. **Pista:** pregunta qué documento o registro lo respalda.

### 4. Coherencia

El plan ofrece 20 % de descuento en la preventa web y envía a librerías en la misma fecha. ¿Qué revisas?

**Criterio:** ley, acuerdos y relación comercial. **Solución comentada:** si el descuento es legal en tu país, si el distribuidor o las tiendas lo restringen y qué verá una librería; una alternativa es un beneficio que no sea precio, como una firma.

### 5. Señal y respuesta

Escribe tres riesgos con señal medible, fecha y acción.

**Criterio:** cada señal se puede comprobar con una fuente del plan. **Pista:** «si va mal» no es una señal.

### Primera revisión con datos

Cuando llegue el mes tres, no rehagas el plan de memoria. Pon al lado de cada indicador el valor esperado y el observado, con su fecha de corte y su calidad. Explica las diferencias grandes con lo que sabes y marca lo que no sabes. Después elige: mantener, ajustar o detener. Si ajustas, cambia los supuestos en su pestaña, guarda una versión nueva y anota qué decisión se tomó y quién la aprobó. Ese registro será el punto de partida del plan del siguiente título, donde ya tendrás menos supuestos y más datos propios.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Todo plan sale positivo | Impresión restada solo por vendidos | Restar la tirada completa |
| Ingresos inflados | Envíos contados como ventas | Aplicar devoluciones |
| Canales que chocan | Precio decidido por separado | Una tabla de precios |
| Más ejemplares asignados que impresos | Bolsas sin suma | Inventario único |
| Sin dinero antes de cobrar | Solo se miró el resultado | Caja mes a mes |
| Fechas incumplidas | Plazos supuestos | Confirmar y dejar holgura |
| Nadie revisa | Sin fecha ni responsable | Ponerlos en el calendario |

El peor error es ajustar los supuestos hasta obtener el resultado deseado. Se reconoce porque el escenario central es más optimista que cualquier dato disponible. El antídoto es fijar y justificar los supuestos antes de mirar el resultado y guardar las versiones.

## Autoevaluación

**1. ¿Qué distingue un plan de distribución de uno de marketing?**

<details><summary>Respuesta</summary>

El primero asegura que el libro pueda conseguirse, con condiciones, inventario y dinero; el segundo busca que alguien lo quiera.

</details>

**2. ¿Por qué la tirada completa es un costo fijo en la simulación?**

<details><summary>Respuesta</summary>

Porque se paga por lo fabricado, se venda o no.

</details>

**3. ¿Qué acompaña cada condición comercial?**

<details><summary>Respuesta</summary>

Fuente, fecha de consulta, base de cálculo y si está acordada o es un supuesto.

</details>

**4. ¿Qué diferencia resultado y caja?**

<details><summary>Respuesta</summary>

El resultado compara ingresos y costos del periodo; la caja muestra cuándo se mueve el dinero.

</details>

**5. ¿Qué haces si el escenario central pierde?**

<details><summary>Respuesta</summary>

Declararlo y simular alternativas, decidir si la pérdida es asumible o posponer.

</details>

**6. ¿Para qué sirve la reserva de ejemplares?**

<details><summary>Respuesta</summary>

Para atender reposiciones y mover libros al canal que rote más.

</details>

**7. ¿Qué es un buen riesgo escrito?**

<details><summary>Respuesta</summary>

El que tiene señal comprobable, fecha, responsable y respuesta.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Plan de distribución | distribution plan | Cómo un título llegará a sus lectores y en qué condiciones. |
| Escenario | scenario | Conjunto coherente de supuestos que se simula. |
| Supuesto | assumption | Valor adoptado sin confirmación, que se revisa. |
| Costo fijo del título | fixed title cost | El que no depende de cuántos ejemplares se vendan. |
| Flujo de caja | cash flow | Entradas y salidas de dinero en el tiempo. |
| Punto de equilibrio | break-even point | Nivel de ventas en que ingresos y costos se igualan. |
| Hito | milestone | Fecha con un resultado comprobable. |

## Evidencia y criterio de aceptación

El artefacto es `plan-distribucion.md` con `simulacion-ingresos.csv` y `calendario-lanzamiento.csv`: plan de distribución completo con simulación de ingresos y calendario de lanzamiento. El criterio central es que cada número tenga su fuente o esté marcado como supuesto, y que haya calendario.

Lista de verificación:

- Lector, objetivo y límite de pérdida escritos.
- Canales incluidos y descartados con motivo.
- Condiciones con fuente y fecha de consulta.
- Precio y descuentos coherentes entre canales.
- Asignación que suma exactamente la tirada.
- Tres escenarios con devoluciones, resultado y caja.
- Logística, lote y punto de reimpresión.
- Calendario con responsables y dependencias.
- Datos a medir, umbrales y riesgos con respuesta.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Números | Sin origen | Con fuente o supuesto | Clasificados por respaldo y con plan de confirmación |
| Coherencia | Cifras que se contradicen | Un precio y un inventario | Cambios que se propagan en la hoja |
| Simulación | Un solo caso optimista | Tres escenarios | Sensibilidad, caja y alternativas |
| Seguimiento | Sin fechas | Indicadores y revisiones | Umbrales con acciones decididas |

## Límites

El ejemplo deja fuera impuestos, costo financiero, sueldos de estructura y la valoración contable de las existencias; un plan real debe incorporarlos con ayuda de un profesional. Tampoco modela ventas posteriores al primer año ni el efecto del precio sobre la demanda. Las condiciones, plazos y porcentajes varían por país, canal y negociación, y cambian con el tiempo.

Sobre ética y derechos: no presentes una simulación como promesa de ventas a la autora ni a un financiador; verifica que el contrato autorice los formatos, territorios y canales del plan; protege los datos de compradores y de tu lista de correo, que solo puede usarse según el consentimiento dado. Considera la accesibilidad de la tienda y de la edición digital. Si usas inteligencia artificial para redactar o calcular, revisa cada cifra contra la hoja, no le entregues contratos ni datos personales sin revisar condiciones y declara el uso. Nada de esto es asesoría legal ni financiera.

Tampoco sustituye el criterio editorial: un título puede tener razones de catálogo o de servicio a una comunidad que justifiquen publicarlo con un resultado ajustado. Esa razón se escribe junto a la cifra, con quién asume la diferencia, para que sea una decisión y no un accidente.

### ¿Puedo presentar solo el escenario favorable a un financiador?

No conviene ni es honesto. Muestra los tres, di cuál consideras central y por qué, y explica qué harás si ocurre el bajo. Ocultar escenarios puede tener además consecuencias legales según el tipo de acuerdo; consulta antes de comprometer dinero ajeno.

### ¿Cuántos escenarios son suficientes?

Tres suelen bastar para ver el rango. Añade uno cuando haya una decisión concreta que probar, como un precio distinto o una tirada menor.

### ¿Qué hago si no tengo datos para ningún supuesto?

Dilo, usa rangos amplios, reduce el tamaño de la apuesta y diseña el primer trimestre para obtener esos datos.

### ¿El plan sirve para un segundo título?

La estructura sí; los supuestos, no sin revisarlos. Copia las tablas, vacía los valores y rellena cada uno con su respaldo actual. Lo aprendido con el primer título entra como dato medido por la editorial, indicando de qué libro y periodo proviene, porque otro tema, precio o temporada pueden comportarse de manera distinta.

## Fuentes

- Ley 10/2007, de la lectura, del libro y de las bibliotecas, España, artículos 9 a 11. Qué respalda: que en ese país el precio de venta al público tiene reglas y límites de descuento que un plan debe respetar (oficial, consultada el 2026-12-26).
- International Chamber of Commerce, reglas Incoterms 2020. Qué respalda: el reparto de obligaciones de entrega si el plan incluye exportación (oficial, consultada el 2026-12-26).
- Giles Clark y Angus Phillips, *Inside Book Publishing*, varias ediciones. Qué respalda: la relación entre ventas, distribución, tirada y finanzas de un título (sugerida, no consultada en esta versión).
- Thomas Woll, *Publishing for Profit*, varias ediciones. Qué respalda: la elaboración de presupuestos y proyecciones por título (sugerida, no consultada en esta versión).
- John B. Thompson, *Merchants of Culture*, 2010. Qué respalda: las relaciones entre editoriales, distribución y venta minorista (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

El proyecto reúne todo el bloque, desde Cadena del libro: autor a lector hasta Trazabilidad y sostenibilidad logística, y enlaza con POD versus tirada. Se amplía en Dirección y gerencia editorial, donde el plan de un título se suma a un catálogo; en Marketing del libro y comunidad, que crea la demanda que este plan atiende, y en Datos, analítica y economía editorial.

El siguiente paso es poner el plan en revisión. Acuerda desde ya la primera fecha, lleva a ella las ventas reales junto a los escenarios y escribe qué supuesto estaba equivocado.

---

<div align="center">

**[← Clase 40.15](../../40/15/README.md) · [📘 Bloque 40](../../../partes/40-cadena-de-suministro-distribucion-y-ventas.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 41.01 (otro bloque) →](../../41/01/README.md)**

[⏮ Bloque 39](../../../partes/39-direccion-y-gerencia-editorial.md) · [Bloque 41 ⏭](../../../partes/41-marketing-del-libro-y-comunidad.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
