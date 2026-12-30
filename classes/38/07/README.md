<div align="center">

# 📗 Clase 38.07 — Flujo de caja editorial

**Bloque 38 · La editorial como empresa · clase 7 de 24**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 38.06](../../38/06/README.md) · [📘 Bloque 38](../../../partes/38-la-editorial-como-empresa.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 38.08 →](../../38/08/README.md)**

[⏮ Bloque 37](../../../partes/37-propiedad-intelectual-y-derechos.md) · [Bloque 39 ⏭](../../../partes/39-direccion-y-gerencia-editorial.md)

</div>

---

**Roles que más usan esta parte:** [Editor/a de adquisiciones](../../../roles/editor-adquisiciones.md) · [Editor/a de colección o serie](../../../roles/editor-coleccion.md) · [Gerente / director/a editorial](../../../roles/gerente-editorial.md) · [Gerente comercial y de ventas](../../../roles/gerente-comercial-ventas.md) · [Publisher y fundador/a de microeditorial](../../../roles/publisher-microeditor.md) · [Productor/a audiovisual y escénico](../../../roles/productor-audiovisual-escenico.md)

## Antes de empezar

Has calculado costos, precio, márgenes y punto de equilibrio. Todo eso responde si un libro puede ganar. Hoy la pregunta cambia: ¿habrá dinero en la cuenta cuando haya que pagar? Puedes tener un título que supera su equilibrio y, aun así, no poder pagar la imprenta del siguiente. Necesitas tus hojas de costos y de equilibrio, y el calendario de tu plan editorial.

El caso es Editorial Arrayán, ficticia, con sus seis novedades anuales, sus encargos y su venta directa. Todas las cifras son inventadas, en unidades monetarias (um). En la clase de modelo de negocio viste que la casa espera ingresar 78.000 um al año; aquí verás en qué meses llegan.

Vas a producir `caja.csv`: una proyección de caja de doce meses con los meses críticos marcados y opciones para cubrirlos. Servirá para el presupuesto anual y para el plan de negocio final.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar la diferencia entre ganancia y dinero disponible con un ejemplo de un libro.
2. Construir una tabla mensual de cobros y pagos con saldo inicial y final.
3. Situar cada ingreso y cada gasto en el mes en que se mueve el dinero, no en el que se produce.
4. Detectar meses de tensión y calcular la necesidad máxima de financiamiento.
5. Comparar opciones para cubrir un déficit por costo, plazo, riesgo y efecto.
6. Actualizar la proyección con lo ocurrido y revisar sus supuestos.

## Por qué importa

Una editorial paga antes de cobrar. Paga a quienes preparan el libro, paga la imprenta, envía los ejemplares y después espera. La distribuidora puede liquidar semanas o meses más tarde, descontando devoluciones. Entretanto hay que pagar sueldos, arriendo y el siguiente título.

Muchas empresas viables cierran no porque sus libros sean malos ni porque sus cuentas anuales den pérdida, sino porque en un mes concreto no pueden pagar. Proyectar la caja convierte esa sorpresa en una fecha que se conoce con antelación y que se puede preparar.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Saldo | Dinero disponible en una fecha | Si es negativo, no se puede pagar |
| Desfase | Los cobros llegan después que los pagos | Obliga a financiar el intervalo |
| Estacionalidad | Las ventas se concentran en ciertos meses | Crea valles previsibles |
| Devoluciones | Parte de lo colocado vuelve y se descuenta | Reduce y retrasa el cobro |
| Reserva | Dinero guardado para imprevistos | Compra tiempo para decidir |

## La idea, paso a paso

### Qué es el flujo de caja

El **flujo de caja** es el movimiento de dinero que entra y sale en un periodo. Las **entradas** son los cobros; las **salidas**, los pagos. El **saldo** es lo que queda: saldo inicial, más entradas, menos salidas.

Se organiza por fechas, normalmente por meses y, cuando la situación es ajustada, por semanas. La clave es anotar cada movimiento en el mes en que el dinero cambia de cuenta. Una venta de marzo que la distribuidora paga en julio va en julio. Una imprenta de marzo que se paga en abril va en abril.

### Ganancia y caja no son lo mismo

El **resultado** de un periodo compara ingresos y costos que corresponden a ese periodo, se cobren o no. La caja mira solo lo cobrado y pagado.

**Ejemplo.** En marzo, Arrayán entrega libros a la distribuidora por 3.000 um netas y paga 2.000 de imprenta. En el resultado, marzo puede mostrar una ganancia. En la caja, salen 2.000 y no entra nada: los 3.000 llegan en julio. Si además hay que pagar 2.300 de gastos fijos, marzo cierra con menos dinero que al comienzo.

![Comparación entre el resultado, que mide si se gana o se pierde en el periodo, y la caja, que mide si hay dinero en cada fecha](../../../assets/diagramas/clases/38-07-2.svg)

La comparación muestra dos preguntas distintas. El resultado responde si la actividad crea valor; la caja, si puedes seguir operando mañana. La distinción desaparecería solo si cobraras y pagaras al contado en el mismo momento, algo que en la edición casi nunca ocurre.

### El ciclo del dinero

El libro recorre un ciclo. Se paga la preparación durante meses, se paga la imprenta, se entregan los ejemplares, se espera la liquidación y finalmente se cobra, para volver a invertir.

![Ciclo en el que la editorial paga la preparación, imprime, entrega a la cadena, espera la liquidación y cobra antes de invertir de nuevo](../../../assets/diagramas/clases/38-07-1.svg)

El ciclo enseña por qué el crecimiento puede ahogar: si publicas más títulos, inviertes más antes de cobrar los anteriores. La figura deja de valer cuando cambia la dirección del dinero, como en suscripciones o preventas, donde el cliente paga antes de que la editorial produzca.

El tiempo entre pagar y cobrar se llama a menudo **ciclo de conversión de efectivo**. Cuanto más largo, más dinero propio o prestado necesitas para sostener la misma actividad.

### Saber cuándo cobra cada canal

Antes de proyectar, averigua las condiciones de cada fuente. ¿Cuándo liquida la distribuidora y con qué descuentos? ¿Retiene una parte contra devoluciones? ¿Cuándo pagan las ferias, el mismo día o después de cerrar caja? ¿Cuándo pagan los encargos, al firmar, en hitos o a la entrega, y cuánto tarda el trámite del cliente? ¿Cuándo entra un fondo y en cuántas cuotas? Anota las respuestas como supuestos si no están firmadas.

### Los pagos, uno por uno

Los pagos se agrupan en unos pocos bloques. La **estructura**: sueldos, arriendo, servicios, contabilidad y herramientas; suele ser constante. La **preparación de títulos**: edición externa, corrección, diseño, maqueta, traducción. La **imprenta**. La **logística**. Las **regalías y anticipos**, que se pagan en fechas pactadas. Los **costos de los encargos**. Los **impuestos** y las obligaciones laborales, con su calendario propio. Y las **deudas**, con sus cuotas.

Los pagos grandes e irregulares son los que rompen la caja. Ponlos primero en la tabla.

### La tabla de doce meses

Arrayán parte con un saldo de 6.000 um. Sus gastos de estructura son 2.000 um al mes y la logística, 300. La preparación de cada libro cuesta 3.000 um y se paga el mes anterior a imprenta; la impresión, 2.000, se paga el mes siguiente. Las seis novedades se imprimen en marzo, abril, junio, agosto, septiembre y octubre. Los costos de encargos, 11.000, se pagan en marzo, abril y septiembre; las regalías, 6.000, en marzo y septiembre.

Las entradas: las librerías liquidan con tres meses de desfase y suman 30.000 en el año; la venta directa, 10.000; los encargos, 26.000, con anticipos y saldos; los derechos, 3.000; los fondos, 9.000 en dos cuotas.

| Mes | Saldo inicial | Entradas | Salidas | Saldo final |
| --- | --- | --- | --- | --- |
| Enero | 6.000 | 2.900 | 2.300 | 6.600 |
| Febrero | 6.600 | 7.500 | 5.300 | 8.800 |
| Marzo | 8.800 | 2.000 | 12.300 | −1.500 |
| Abril | −1.500 | 6.700 | 7.300 | −2.100 |
| Mayo | −2.100 | 3.600 | 7.300 | −5.800 |
| Junio | −5.800 | 11.000 | 2.300 | 2.900 |
| Julio | 2.900 | 3.400 | 7.300 | −1.000 |
| Agosto | −1.000 | 7.900 | 5.300 | 1.600 |
| Septiembre | 1.600 | 3.200 | 14.300 | −9.500 |
| Octubre | −9.500 | 8.400 | 4.300 | −5.400 |
| Noviembre | −5.400 | 7.200 | 4.300 | −2.500 |
| Diciembre | −2.500 | 14.200 | 2.300 | 9.400 |

Comprueba la tabla sumando: las entradas del año son 78.000 um y las salidas, 74.600. El saldo final de diciembre, 9.400, es el inicial más la diferencia de 3.400. En el papel, un buen año. En el camino, siete meses en negativo y un valle de 9.500 en septiembre.

### Leer los meses críticos

Un **mes crítico** es el que cierra con saldo negativo o por debajo de un mínimo que la casa fija. Aquí son marzo, abril, mayo, julio, septiembre, octubre y noviembre. El peor es septiembre, con −9.500. Esa cifra es la **necesidad máxima de caja**: lo que habría que tener, sumado al saldo mínimo deseado, para no incumplir.

El mes crítico no llega de sorpresa: en este caso se explica por tres cosas. En septiembre coinciden la preparación de un título, la imprenta del anterior, los costos de un encargo y las regalías. Además, la venta por librerías todavía no refleja las novedades del verano. El problema es de calendario, no solo de monto.

### El saldo mínimo y la reserva

Conviene fijar un **saldo mínimo**, por ejemplo dos meses de gastos fijos. Para Arrayán serían 4.600 um. La necesidad de financiamiento es entonces el peor saldo más ese mínimo: 9.500 + 4.600 = 14.100 um. El mínimo protege de una liquidación que se atrasa o de una factura que no estaba prevista.

La **reserva** es dinero apartado que no se gasta en la operación normal. Construirla requiere excedentes de años buenos. Si no existe, el plan debe decir de dónde saldrá el dinero en el peor mes.

### Opciones para cubrir un déficit

![Secuencia de decisiones ante un mes crítico: confirmar la cifra, mover pagos, adelantar cobros, financiar y recortar o aplazar](../../../assets/diagramas/clases/38-07-3.svg)

La secuencia ordena las medidas desde las que no cuestan nada, como corregir un error, hasta las que cambian el plan. Muestra que financiar es la cuarta opción, no la primera. Deja de valer en una urgencia real, en la que hay que combinar varias a la vez y hablar con los acreedores antes del vencimiento, nunca después.

Cada opción tiene un precio. **Negociar cuotas** con la imprenta puede costar un precio algo mayor. **Pedir anticipo** en un encargo exige que el cliente acepte y que la casa cumpla los hitos. **Una preventa** adelanta dinero, pero es una promesa al comprador. **Un crédito** tiene intereses, comisiones y garantías que dependen de la entidad y la ley. **Aplazar** una novedad reduce el gasto y también el ingreso futuro, y puede afectar contratos.

**Ejemplo de opciones.** Para septiembre, Inés puede: pedir a la imprenta dos cuotas, lo que mueve 2.000 a octubre; negociar que el segundo encargo pague 4.800 a la firma en agosto y no en septiembre; retrasar un título de octubre a enero, lo que evita 3.000 de preparación en septiembre; o usar una línea de crédito de 10.000. Cada medida se prueba en la tabla antes de decidir.

### Regalías y anticipos en la caja

Un anticipo sale en la firma o en hitos, mucho antes de que el libro genere ventas. Las regalías se liquidan en fechas pactadas y a veces con retención por devoluciones. Si varias liquidaciones coinciden con un valle, la casa se enfrenta a la tentación de retrasarlas. No lo hagas sin acuerdo: el autor tiene derecho a cobrar según su contrato, y el incumplimiento tiene consecuencias. La clase Anticipos y regalías: impacto financiero lo desarrolla.

### Impuestos y obligaciones

Los impuestos y las cargas laborales tienen vencimientos propios que no dependen de las ventas. Un impuesto al consumo puede recaudarse hoy y pagarse el mes siguiente; si se usa ese dinero para pagar la imprenta, habrá un hueco cuando venza. Anota cada obligación con su fecha, que depende del país, y pídela a quien lleve la contabilidad.

### La proyección es un instrumento vivo

Cada mes, sustituye la proyección por lo real y mueve lo demás. Si la distribuidora paga 2.000 en lugar de 2.500, cambia el saldo de los meses siguientes. Compara lo previsto con lo ocurrido y anota la razón: un pedido que no llegó, una devolución mayor, un proveedor que facturó antes.

Proyecta siempre **doce meses hacia adelante**, aunque pasen los primeros. Y prueba escenarios: ¿qué pasa si las ventas por librería son un 20 % menores?, ¿si el encargo se atrasa dos meses? El escenario prudente muestra cuán frágil es la caja.

### Las preguntas de una proyección honesta

Antes de dar por buena la tabla, pregunta: ¿cada cobro tiene un origen y una fecha realistas?, ¿están las devoluciones?, ¿están los impuestos?, ¿hay algún mes con pagos que dependen de que alguien pague a tiempo?, ¿qué haría si el peor cliente paga tarde? Una tabla que solo funciona si todo ocurre como se desea no es una proyección, es una esperanza.

### Cómo se arma una fila sin equivocarse

Cada mes de la tabla tiene la misma lógica, y conviene comprobarla con uno. Febrero empieza con 6.600 um, el saldo que dejó enero. Entran 7.500: 1.500 de librerías, que corresponden a ventas de meses anteriores; 400 de venta directa; y 5.600 del anticipo del primer encargo. Salen 5.300: 2.000 de estructura, 300 de logística y 3.000 de preparación del libro que se imprime en marzo. El saldo final es 6.600 + 7.500 − 5.300 = 8.800.

El detalle que más se equivoca aquí es el origen de los cobros de librerías. Los 1.500 de febrero no son ventas de febrero: son liquidaciones de libros vendidos a finales del año anterior. Por eso una editorial que empieza, sin fondo previo, tendrá meses enteros sin cobrar nada de librerías aunque venda desde el primer día. Ese vacío inicial es una de las razones por las que un proyecto nuevo necesita más capital del que sugiere su resultado anual.

El mismo razonamiento vale al final del año. Las ventas de noviembre y diciembre se cobrarán en febrero y marzo del siguiente. Una proyección que termina en diciembre debe recordar que esos cobros existen, y el plan del año siguiente debe incluirlos al comienzo.

### Vigilar semanas cuando el margen es estrecho

La tabla mensual oculta lo que ocurre dentro del mes. Si la estructura se paga el día 5, la imprenta vence el 10 y la distribuidora liquida el 28, el saldo mensual puede parecer correcto y la cuenta quedar vacía tres semanas. Cuando un mes cierra cerca de cero, conviene descomponerlo por semanas, con cada pago y cobro en su fecha.

En el ejemplo, marzo pasa de 8.800 a −1.500. Semana a semana podría ocurrir que la cuenta quede negativa desde el día 12, cuando se paga el costo del encargo, hasta que llegue la liquidación a fin de mes. La medida útil entonces no es pedir más dinero, sino negociar la fecha de ese pago o de la factura de imprenta.

No hace falta una tabla semanal permanente. Úsala en los meses críticos y vuelve a la mensual cuando pasen.

### Qué hacer con los excedentes

Un saldo alto en junio o diciembre no es dinero libre. Parte de él cubrirá el valle siguiente y parte puede estar comprometida: impuestos recaudados por pagar, regalías devengadas, anticipos de encargos que aún hay que ejecutar. Antes de gastar un excedente, resta lo comprometido y conserva el saldo mínimo.

Si queda dinero libre, las opciones son distintas en riesgo y efecto: formar reserva, amortizar deuda, pagar mejor a colaboradores, adelantar una novedad o invertir en venta directa. Elegir requiere mirar el plan, no el saldo de un día.

### Encargos y anticipos del cliente

El anticipo que paga una institución mejora la caja, pero genera una obligación. Ese dinero ya tiene destino: financia la preparación, la imprenta y el trabajo del encargo. Si se usa para cubrir la estructura general y el encargo se alarga, la casa puede quedar sin recursos para terminarlo. Conviene anotar al lado de cada anticipo lo que todavía hay que gastar para cumplir.

Las consecuencias de no cumplir un encargo dependen del contrato: devolución de anticipos, penalidades o pérdida del cliente. Lee esas cláusulas antes de contar el dinero como disponible.

### Estacionalidad y fondo

Muchas editoriales venden de forma desigual a lo largo del año: fin de año, ferias, inicio escolar. La tabla debe reflejar esa forma, no repartir ventas en doce partes iguales. Si repartes 30.000 um de librerías en 2.500 cada mes, el valle de febrero parecerá menor y el de octubre también; la realidad puede ser mucho más dura.

Para estimar la forma, usa tu historia de ventas mes a mes. Si no tienes, pregunta a la distribuidora cómo se concentran las ventas en tu tipo de libro y marca la respuesta como supuesto. El fondo suele vender de forma más pareja que las novedades, y es un amortiguador valioso de los meses flojos.

### Ordenar los pagos sin engañarse

Cuando falta dinero, hay que decidir qué pagar primero, y conviene haberlo pensado antes. Las obligaciones con consecuencias legales, como impuestos y remuneraciones, tienen prioridades que la ley puede fijar; las deudas con garantías, las suyas; y los proveedores y autores, los plazos pactados. No es una lista que puedas inventar en el momento, y las reglas dependen de la jurisdicción. Con anticipación, casi siempre hay margen para acordar fechas; sin ella, solo quedan atrasos.

Lo que nunca conviene es ocultar la situación. Un proveedor avisado a tiempo suele aceptar un calendario; uno que se entera cuando el pago no llega deja de confiar, y en un mercado pequeño esa confianza tarda en recuperarse.

### Escenarios de caja

El mismo modelo de hoja permite tres versiones. En la probable, se usan las fechas pactadas o habituales. En la prudente, las ventas por librería bajan un 20 %, un cobro grande se atrasa dos meses y aparece un gasto imprevisto. En la severa, falla un encargo completo. La pregunta no es si el escenario severo ocurrirá, sino qué harías si ocurriera y cuánto tiempo tendrías para reaccionar.

Con las cifras de Arrayán, perder el segundo encargo, 12.000 um de ingresos y digamos 5.000 de costos, restaría 7.000 um de saldo al final del año y empeoraría los meses centrales. La casa debería saber esto antes de firmar un compromiso de imprenta que no pueda anular.

### Indicios de que la caja se está tensando

Antes del saldo negativo suelen aparecer señales: pagos que se piden con más plazo, liquidaciones que se posponen, proveedores que exigen adelanto, una línea de crédito que se usa todos los meses, anticipos nuevos que se gastan en gastos viejos. Ninguna prueba un problema por sí sola, pero varias juntas justifican sentarse con la tabla y decir con claridad cuánto falta y cuándo.

### Qué pasa con las devoluciones en la caja

Una devolución puede llegar meses después de la venta y descontarse de una liquidación posterior. En la tabla aparece como un cobro menor, no como un pago, y por eso es fácil olvidarla. Si la distribuidora retiene una parte contra devoluciones, el efectivo que entra es menor que el neto que calculaste, y el resto puede liberarse más tarde.

Para proyectar, estima la devolución como porcentaje de lo colocado, réstalo de la liquidación del mes en que normalmente se descuenta y anota la retención liberada en la fecha esperada. Si tu experiencia es corta, usa un porcentaje prudente y sustitúyelo en cuanto tengas liquidaciones reales. Una novedad colocada en muchas librerías en noviembre puede volver en febrero; la caja de febrero debe saberlo.

### Un tablero mínimo de caja

Para seguir la caja sin abrir toda la tabla, basta un resumen de cuatro números que revises cada mes: el saldo de hoy, el saldo más bajo de los próximos seis meses y en qué mes ocurre, los cobros que vencen en los próximos treinta días y los pagos grandes del mismo periodo. Con ellos puedes decidir si hoy conviene firmar una imprenta, aceptar un proyecto que exige adelantar dinero o posponer un gasto.

Un tablero no sustituye el detalle. Cuando alguno de esos números sorprenda, vuelve a la tabla y busca la fila que lo explica.

### Quién actualiza la proyección

En una casa de dos personas, la tabla suele quedar a cargo de una. Conviene que ambas sepan leerla y que la editora conozca los meses críticos antes de firmar contratos o comprometer fechas. Acordar una reunión breve al cierre de cada mes, con los saldos reales y los cambios previstos, evita que una decisión editorial se tome sin conocer su efecto financiero.

También ayuda anotar quién gestiona cada cobro: quién envía la factura del encargo, quién reclama un pago atrasado, quién confirma con la distribuidora la fecha de liquidación. Un ingreso que nadie persigue suele llegar tarde, y la tabla no lo corrige por sí sola.

### Cómo contar la historia de la tabla

Quien financia o decide contigo no quiere recorrer doce filas sin guía. Acompaña la proyección con un párrafo que diga cuál es el peor mes, cuánto falta, por qué ocurre, qué medidas propones y cuáles de ellas ya están acordadas. Distingue con claridad lo que está firmado de lo que todavía es una conversación. Un anticipo «hablado» no es un cobro, y una línea de crédito «probable» no es una línea concedida. Esa franqueza evita que la siguiente decisión se apoye en dinero que todavía no existe.

Deja además constancia de las decisiones de caja que tomaste y su resultado: si la imprenta aceptó cuotas, si el cliente cumplió el hito, si la línea se usó y cuánto costó. Al preparar la proyección del año siguiente, esas notas dicen qué medidas funcionaron de verdad y cuáles solo parecían buenas en la hoja, y evitan volver a confiar en un acuerdo que ya falló una vez.

## Ejemplo guiado

### Caso 1: cerrar el valle de septiembre

El caso es ficticio. Inés y Tomás buscan una combinación que mantenga todos los meses por encima de cero.

**Paso 1, verificar.** Revisan fechas. Descubren que la venta directa de septiembre estaba bien, pero que los costos de encargo de septiembre incluían 1.000 um que en realidad vencen en octubre. La cifra baja a 3.000 en septiembre y sube 1.000 en octubre.

**Paso 2, negociar pagos.** La imprenta acepta cobrar la mitad de cada factura al mes siguiente y la mitad dos meses después. En septiembre se paga 1.000 en lugar de 2.000; el resto se traslada. Para no complicar el ejemplo, aquí solo se recalcula el mes de septiembre; en la hoja completa hay que mover también las cuotas de los demás meses.

**Paso 3, adelantar cobros.** El segundo encargo ya paga un 40 % en agosto y el resto en diciembre. Inés propone añadir un hito: el 20 % del total contra la primera maqueta, en septiembre. La institución acepta, y 2.400 um que llegaban en diciembre pasan a septiembre, con el saldo de diciembre reducido en la misma cantidad.

**Paso 4, recalcular.** Septiembre mejora en 1.000 (costo movido), 1.000 (imprenta) y 2.400 (hito): 4.400. El saldo pasa de −9.500 a −5.100.

**Paso 5, financiar el resto.** Mayo sigue en −5.800 y septiembre, en −5.100. Inés pide una línea de 8.000 um. Añade el costo de intereses y comisiones como supuesto, 400 um al año, y la cuota de devolución en diciembre.

**Antes y después.** Antes: «el año cierra con 9.400 um, estamos bien». Después: «el año cierra bien, pero necesitamos hasta 6.000 um en mayo y en septiembre, con una línea de 8.000 y dos acuerdos de pago que hay que firmar en febrero».

### Caso 2: cuando la distribuidora se atrasa

En julio, la distribuidora avisa que liquidará en septiembre, no en agosto. Tomás mueve 2.500 um de agosto a septiembre. Agosto queda en −900 en lugar de 1.600 y septiembre sigue igual, porque allí entra lo que antes entraba en agosto. El problema se concentra en un mes ya conocido y se puede cubrir adelantando una venta institucional o usando la línea. Sin la tabla, la noticia habría llegado el día de pagar la factura de agosto.

### Caso 3: una tirada que se paga antes de tiempo

Una oferta de la imprenta propone un descuento del 6 % si la factura de octubre se paga al contado en el momento del pedido, en septiembre. La factura normal es de 2.000 um; con descuento serían 1.880 y se ahorran 120.

Tomás mira la tabla. Septiembre ya es el mes peor: adelantar 1.880 um lo llevaría de −9.500 a −11.380, sin contar las medidas anteriores. El ahorro de 120 es menor que el costo de financiar ese adelanto si la casa usa la línea a la tasa supuesta. Inés rechaza la oferta y la anota para un año con más caja. La misma oferta, en junio, habría sido razonable. Un descuento no es bueno o malo por sí solo: depende de cuándo hay que pagar y de qué cuesta el dinero que se adelanta.

Antes de cerrar la proyección, vuelve a leerla con una sola pregunta: si dentro de tres meses la realidad fuera un poco peor que lo previsto, ¿sabrías qué hacer el primer día? Si la respuesta es no, escribe ahora esa primera acción, quién la ejecuta y en qué fecha se revisa. Es más fácil decidirlo con calma que con una factura vencida sobre la mesa.

## Práctica

### Taller: doce meses de caja

**Materiales.** Tu plan editorial, costos, reparto y equilibrio; una hoja de cálculo; condiciones de cobro y pago, reales o supuestas.

**Tiempo.** Unos 120 minutos.

1. **Fuentes y plazos (20 min).** Lista cada ingreso con el mes en que se cobra y su origen.
2. **Pagos (25 min).** Estructura, títulos, imprenta, logística, regalías, encargos, impuestos y deudas, por mes.
3. **Tabla (25 min).** Saldo inicial, entradas, salidas y saldo final con fórmulas.
4. **Meses críticos (10 min).** Marca los negativos y los que caen bajo el mínimo; calcula la necesidad máxima.
5. **Opciones (25 min).** Prueba tres medidas y calcula su efecto y su costo.
6. **Escenario prudente (15 min).** Reduce ventas un 20 % y atrasa un cobro grande dos meses.

**Entregables.** `caja.csv` y `caja-analisis.md` con meses críticos, medidas elegidas y supuestos.

### Comprobaciones

Verifica que el saldo final de cada mes sea igual al inicial del siguiente y que la suma de entradas menos salidas explique la variación anual. Si no cuadra, hay una fila fuera de la fórmula.

Anota también el nombre de quien revisó la proyección y la fecha. Una segunda mirada suele encontrar un cobro situado un mes antes o un impuesto que faltaba.

## Ejercicios

### 1. Caja o resultado

Se vende en enero por 5.000 um, se cobra en abril y la imprenta, 2.000, se paga en enero. ¿Qué muestra la caja de enero y de abril?

**Criterio:** fechas correctas. **Solución comentada:** enero −2.000; abril +5.000. El resultado del primer trimestre puede mostrar ganancia mientras la caja está negativa.

### 2. Encuentra el valle

Saldo inicial 1.000; entradas por mes: 2.000, 1.000, 500, 6.000; salidas: 2.500, 2.000, 2.000, 2.000. ¿Cuál es el peor saldo?

**Criterio:** tabla mensual. **Solución comentada:** 500, −500, −2.000, 2.000; el peor es −2.000 en el tercer mes.

### 3. Necesidad máxima

Con el valle anterior y un saldo mínimo de 1.500, ¿cuánto necesitas financiar?

**Criterio:** explica el mínimo. **Solución comentada:** 2.000 + 1.500 = 3.500 um.

### 4. Costo de una medida

Una línea de crédito cobra 2 % mensual sobre 3.500 um durante tres meses. ¿Cuánto cuesta aproximadamente en intereses simples?

**Criterio:** muestra la cuenta. **Solución comentada:** 3.500 × 0,02 × 3 = 210 um, sin comisiones. Las condiciones reales dependen de la entidad.

### 5. Plan de atraso

Escribe qué harás si un cliente de encargo paga dos meses tarde.

**Criterio:** orden de medidas y quién habla con quién. **Pista:** primero confirma la causa y la nueva fecha por escrito.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Se cuenta la venta el mes de la entrega | Se confunde con el cobro | Anotar en el mes en que entra el dinero |
| Faltan impuestos y cuotas | No se piden a contabilidad | Incluir el calendario de obligaciones |
| Saldo anual positivo y meses negativos ocultos | Solo se mira el total | Mirar cada mes y el mínimo |
| Todo depende de que paguen a tiempo | No hay escenario prudente | Atrasar un cobro grande y ver |
| Financiamiento sin costo | Se olvida el interés | Sumar intereses, comisiones y devolución |
| Tabla que no se actualiza | Se hace una vez al año | Revisar cada mes con datos reales |

El error más caro es mirar solo el total. Un saldo de fin de año amplio puede esconder meses en que no hay dinero para pagar sueldos. La tabla mensual no promete que no ocurrirá, pero impide que te tome por sorpresa.

## Autoevaluación

**1. ¿Por qué puede una editorial rentable quedarse sin dinero?**

<details><summary>Respuesta</summary>

Porque paga antes de cobrar. El resultado cuenta ingresos devengados, la caja solo lo cobrado; el desfase puede dejar saldo negativo.

</details>

**2. ¿En qué mes se anota una venta liquidada a noventa días?**

<details><summary>Respuesta</summary>

En el mes en que se recibe el dinero, no en el de la entrega.

</details>

**3. ¿Qué es la necesidad máxima de caja?**

<details><summary>Respuesta</summary>

El peor saldo proyectado, al que conviene sumar el saldo mínimo deseado.

</details>

**4. ¿Por qué financiar no es la primera opción?**

<details><summary>Respuesta</summary>

Porque cuesta dinero y a veces garantías; antes conviene corregir errores, negociar pagos y adelantar cobros.

</details>

**5. ¿Qué efecto tiene aplazar una novedad?**

<details><summary>Respuesta</summary>

Reduce salidas ahora y también ingresos futuros, y puede afectar contratos y fechas con clientes.

</details>

**6. ¿Qué probarías en un escenario prudente?**

<details><summary>Respuesta</summary>

Ventas menores, un cobro grande atrasado y devoluciones mayores, para ver cuánto aguanta la casa.

</details>

**7. ¿Por qué el crecimiento puede ahogar la caja?**

<details><summary>Respuesta</summary>

Porque cada título nuevo exige inversión antes de que se cobren los anteriores.

</details>

**8. ¿Cómo compruebas que la tabla está bien armada?**

<details><summary>Respuesta</summary>

El saldo final de cada mes es el inicial del siguiente y la diferencia total entre entradas y salidas explica el cambio anual.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Flujo de caja | cash flow | Movimiento de dinero que entra y sale en un periodo. |
| Saldo | balance | Dinero disponible en una fecha. |
| Resultado | profit and loss | Diferencia entre ingresos y costos de un periodo. |
| Devengar | accrue | Reconocer un ingreso o gasto cuando corresponde, se cobre o no. |
| Mes crítico | cash shortfall month | Mes que cierra bajo cero o bajo el mínimo. |
| Saldo mínimo | minimum balance | Colchón que la casa decide mantener. |
| Liquidación | settlement | Rendición y pago periódico de ventas. |
| Línea de crédito | credit line | Préstamo disponible hasta un límite, con costo. |

## Evidencia y criterio de aceptación

El artefacto es `caja.csv`: proyección de caja de doce meses con meses críticos marcados y opciones para cubrirlos.

Lista de verificación:

- Saldo inicial, entradas, salidas y saldo por mes.
- Cada cobro en el mes en que se recibe.
- Impuestos, regalías y deudas incluidos.
- Meses críticos marcados y necesidad máxima calculada.
- Al menos tres opciones con efecto y costo.
- Un escenario prudente.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Temporalidad | Ventas y pagos sin fecha real | Meses correctos | Condiciones documentadas |
| Análisis | Total anual | Meses críticos | Causas y necesidad máxima |
| Respuesta | «Pedir crédito» | Opciones comparadas | Plan con responsables y fechas |

## Límites

La proyección no es un estado contable. La Norma Internacional de Contabilidad 7 regula cómo presentar el estado de flujos de efectivo, separando actividades de operación, inversión y financiación, para quienes aplican esas normas; la proyección de gestión que haces aquí usa la misma idea de fondo pero no sustituye a la contabilidad ni a su auditoría. Tampoco calcula impuestos ni ofrece asesoría financiera.

Las condiciones de cobro, los intereses y los plazos cambian por país, entidad y acuerdo; verifícalos. Las cifras del caso son inventadas.

Sobre ética: no financies un déficit reteniendo regalías o pagos a proveedores sin acuerdo. Sobre datos: la hoja puede contener información sensible de la empresa y de las personas; limita quién la ve. Si usas inteligencia artificial para armarla, no introduzcas datos confidenciales sin permiso y revisa cada fórmula.

### ¿Con qué frecuencia reviso la caja?

Mensualmente como mínimo; semanalmente cuando los saldos estén cerca de cero o haya pagos grandes en camino.

### ¿Qué hago si no puedo pagar?

Habla con el acreedor antes del vencimiento, propón un calendario realista, busca asesoría y no asumas nuevos compromisos que no puedas cumplir.

### ¿Cuánto capital necesita empezar?

La proyección responde esta pregunta mejor que cualquier cifra general. Arma la tabla desde el primer mes, con saldo inicial cero, incluyendo los meses en que todavía no hay ventas que cobrar. El punto más bajo de la línea de saldos, más el saldo mínimo que quieras conservar, es el capital que hace falta, sea propio, prestado o aportado por un apoyo. Si ese número es mayor de lo que puedes conseguir, no hay que empezar así: cambia el calendario, los canales o el modelo.

Suma además un margen para lo que no salió como esperabas. Un proyecto nuevo tiene menos información propia y más probabilidad de equivocarse en plazos y ventas que una editorial con varios años de registros.

### ¿Qué diferencia hay entre una preventa y un anticipo?

Ambos adelantan dinero, pero de distinta forma. La preventa la paga el comprador por un libro que todavía no existe; si no se publica, hay que devolver o compensar según lo pactado y la ley. El anticipo del cliente de un encargo lo paga quien encargó el trabajo, con condiciones contractuales. En ninguno de los dos casos el dinero es ganancia hasta que cumplas lo prometido.

## Fuentes

- IFRS Foundation, NIC 7 Estado de flujos de efectivo, https://www.ifrs.org/issued-standards/list-of-standards/ias-7-statement-of-cash-flows/. Qué respalda: la clasificación de flujos en operación, inversión y financiación y la distinción entre movimientos de efectivo y otras transacciones (oficial, consultada el 2026-12-26).
- Richard A. Brealey, Stewart C. Myers y Franklin Allen, *Principios de finanzas corporativas*, McGraw-Hill. Qué respalda: el valor de la liquidez y el financiamiento del capital de trabajo (sugerida, no consultada en esta versión).
- John B. Thompson, *Merchants of Culture*, Polity Press. Qué respalda: el desfase entre inversión y cobro y el peso de las devoluciones en la edición (sugerida, no consultada en esta versión).
- Albert N. Greco, Clara E. Rodríguez y Robert M. Wharton, *The Culture and Commerce of Publishing in the 21st Century*, Stanford University Press. Qué respalda: la economía del capital de trabajo en editoriales (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Esta clase usa los costos de Costos de producción de un libro, el reparto de Precio de venta y márgenes y el umbral de Punto de equilibrio y tirada. El flujo se vuelve plan en Presupuesto anual, y las devoluciones se tratan en Gestión de inventario y devoluciones. Los fondos y créditos aparecen en Financiamiento y fondos concursables.

El siguiente paso es Anticipos y regalías: impacto financiero. Verás cómo un anticipo sale de la caja mucho antes de recuperarse, cómo se liquidan las regalías con devoluciones y cómo explicar un estado de cuenta a un autor.

---

<div align="center">

**[← Clase 38.06](../../38/06/README.md) · [📘 Bloque 38](../../../partes/38-la-editorial-como-empresa.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 38.08 →](../../38/08/README.md)**

[⏮ Bloque 37](../../../partes/37-propiedad-intelectual-y-derechos.md) · [Bloque 39 ⏭](../../../partes/39-direccion-y-gerencia-editorial.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
