<div align="center">

# 📗 Clase 37.08 — Anticipos y regalías: impacto financiero

**Bloque 37 · La editorial como empresa · clase 8 de 24**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 37.07](../../37/07/README.md) · [📘 Bloque 37](../../../partes/37-la-editorial-como-empresa.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 37.09 →](../../37/09/README.md)**

[⏮ Bloque 36](../../../partes/36-propiedad-intelectual-y-derechos.md) · [Bloque 38 ⏭](../../../partes/38-direccion-y-gerencia-editorial.md)

</div>

---

**Roles que más usan esta parte:** [Editor/a de adquisiciones](../../../roles/editor-adquisiciones.md) · [Editor/a de colección o serie](../../../roles/editor-coleccion.md) · [Gerente / director/a editorial](../../../roles/gerente-editorial.md) · [Gerente comercial y de ventas](../../../roles/gerente-comercial-ventas.md) · [Publisher y fundador/a de microeditorial](../../../roles/publisher-microeditor.md) · [Productor/a audiovisual y escénico](../../../roles/productor-audiovisual-escenico.md)

## Antes de empezar

En Flujo de caja editorial viste que el dinero sale antes de entrar. Hay dos pagos al autor que hacen visible ese desfase: el anticipo, que sale antes de que exista una sola venta, y las regalías, que llegan según las ventas y las fechas pactadas. Hoy aprenderás a registrarlos, a calcularlos con devoluciones y a explicarlos.

Necesitas saber qué es el precio neto y la base de la regalía, vistos en Precio de venta y márgenes. El caso es Editorial Arrayán, ficticia. La autora del ensayo «Cuadernos del estero», Lucía Ferrer, también ficticia, firmó un anticipo de 900 um y una regalía del 10 % sobre el precio de tapa de 12 um, es decir, 1,20 um por ejemplar. Todas las cifras son inventadas.

Vas a producir `liquidacion.md`: un modelo de liquidación de regalías con anticipo, ventas, devoluciones y saldo para un autor. Lo que digamos sobre cláusulas es de orden práctico y no es asesoría legal: lo que se paga, cuándo y cómo depende del contrato y de la ley aplicable.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar qué es un anticipo y qué significa que sea a cuenta de regalías.
2. Calcular regalías sobre distintas bases, con escalas y descuentos.
3. Construir una liquidación con ventas, devoluciones, reserva, anticipo y saldo.
4. Registrar el efecto de anticipos y regalías sobre la caja y sobre el resultado.
5. Decidir un anticipo según las ventas esperadas y el riesgo de no recuperarlo.
6. Explicar un estado de cuenta a un autor en lenguaje claro.

## Por qué importa

Para quien escribe, la liquidación es a menudo el único contacto con la economía de su libro. Si no la entiende, sospecha. Para la editorial, anticipos y regalías son dinero comprometido que afecta la caja, el margen y la relación con las personas cuyas obras sostienen el catálogo. Un error de cálculo, o una fecha incumplida, se recuerda durante años.

Además, el anticipo cambia la forma de decidir. Un anticipo alto puede atraer a una autora, pero es dinero que se paga sin saber si el libro venderá. La casa puede recuperarlo o quedarse con una pérdida silenciosa, repartida entre varios títulos.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Anticipo | Pago previo a cuenta de regalías futuras | Sale de la caja antes de vender |
| Regalía | Porcentaje sobre una base pactada | Define la participación del autor |
| Recuperación | Las regalías compensan lo anticipado | Hasta completarla no hay pagos nuevos |
| Reserva | Retención por devoluciones previsibles | Evita pagar lo que luego vuelve |
| Liquidación | Estado de cuenta periódico | Es la prueba de lo que se debe |

## La idea, paso a paso

### La regalía

Una **regalía** es la parte de las ventas que corresponde al autor por la explotación de su obra. Se define por tres cosas: una **tasa**, un porcentaje; una **base**, sobre qué importe se aplica; y las **condiciones**, cuándo se calcula y qué ventas cuentan.

Con la base «precio de tapa», 10 % de 12 es 1,20 por ejemplar, aunque se venda con descuento, salvo que el contrato diga otra cosa. Con la base «ingreso neto», se aplica el 10 % sobre lo que la editorial cobró: 0,54 si cobró 5,40; 1,20 si vendió directo a 12. Las escalas suben la tasa al superar ciertos niveles de venta, y muchos contratos fijan tasas distintas para formatos o ventas especiales. Ninguna de estas formas es la «normal» en todas partes: hay que leer lo pactado.

### El anticipo

Un **anticipo** es un pago que la editorial hace antes, normalmente en la firma, en la entrega o en la publicación, a cuenta de las regalías que se generarán. No es un regalo ni un préstamo común. En la práctica editorial frecuente, si las ventas no alcanzan a cubrirlo, el autor no lo devuelve; pero esto no es automático: depende del contrato y de la ley aplicable, por ejemplo si la obra no se entrega o no cumple lo pactado.

El anticipo tiene dos funciones. Da al autor un ingreso mientras escribe o espera, y señala el compromiso de la casa. A cambio, la editorial asume el riesgo de no recuperarlo.

### Recuperación

Las regalías generadas se restan del anticipo antes de pagar nada nuevo. A eso se le llama **recuperar** o compensar. Si el anticipo fue 900 y las regalías generadas suman 672, quedan 228 sin recuperar y el autor no recibe pago en esa liquidación. Cuando las regalías superan 900, el exceso se paga.

![Comparación entre un título cuyas regalías superan el anticipo y genera pagos nuevos y otro cuyas regalías quedan por debajo del anticipo](../../../assets/diagramas/clases/37-08-2.svg)

La comparación muestra los dos casos. En el primero, el anticipo resulta un adelanto de dinero que el autor habría ganado. En el segundo, parte del anticipo es un costo real para la editorial. La figura deja de valer cuando el contrato cruza regalías de varios libros del mismo autor en una sola cuenta, práctica llamada a veces compensación cruzada, que debe pactarse de forma expresa y que puede cambiar mucho lo que recibe el autor.

El **punto de recuperación del anticipo** es el número de ejemplares cuyas regalías igualan lo anticipado: 900 / 1,20 = 750. Si esperas vender 850, recuperarás; si esperas 500, no. No confundas este número con el punto de equilibrio del título, que incluye los demás costos.

### Devoluciones

En muchos mercados los libros que no se venden pueden volver. Si se paga regalía sobre lo enviado y luego vuelve, la editorial habrá pagado por ventas que no existieron. Para evitarlo se usa una **reserva por devoluciones**: una parte de la regalía se retiene temporalmente.

![Ciclo en que se retiene una parte de la regalía, se observan las devoluciones reales y se libera o compensa en la liquidación siguiente](../../../assets/diagramas/clases/37-08-3.svg)

El ciclo muestra que la reserva no es un descuento definitivo: es una retención que se libera o compensa cuando se conocen las devoluciones reales. Deja de valer en ventas que no admiten devolución, como muchas ventas directas, donde retener no tiene razón salvo que lo diga el contrato.

El porcentaje de reserva debe estar en el contrato, con el plazo para liberarlo. Una reserva indefinida o sin explicación perjudica al autor y daña la confianza.

### La liquidación

Una **liquidación** es el estado de cuenta periódico que informa ventas, devoluciones, reserva, regalía generada, anticipo pendiente y pago. Debe poder comprobarse.

![Secuencia de una liquidación de regalías: ventas enviadas, devoluciones, retención, unidades pagables, regalía generada, anticipo recuperado y pago](../../../assets/diagramas/clases/37-08-1.svg)

La secuencia muestra el orden de cálculo: se parte de unidades, no de dinero, y el anticipo se resta al final. Cambiar el orden, por ejemplo calcular la reserva después de compensar el anticipo, produce cifras distintas. La figura deja de valer si la base es el ingreso neto: en ese caso hay que sumar el importe cobrado por canal, no solo contar unidades.

### Dos liquidaciones completas

**Primera liquidación**, seis meses. La editorial colocó 800 ejemplares y volvieron 100. Ventas netas: 700. El contrato retiene el 20 % de las netas: 140 unidades. Unidades pagables: 560. Regalía: 560 × 1,20 = 672 um. Anticipo pendiente: 900. Se compensan 672. Saldo sin recuperar: 228. Pago: 0.

**Segunda liquidación**, seis meses después. Colocados 300, devueltos 60. Netas: 240. Se libera la reserva anterior de 140 unidades y se retiene el 20 % de las netas nuevas: 48. Pagables: 240 − 48 + 140 = 332. Regalía: 332 × 1,20 = 398,40. Primero se recuperan los 228 pendientes. Pago: 170,40 um.

Comprueba el conjunto: netas acumuladas, 940; reserva retenida al final, 48; pagables, 892; regalía acumulada, 892 × 1,20 = 1.070,40. Es lo que la autora recibe en total: 900 de anticipo más 170,40. La comprobación del total es la mejor forma de detectar errores.

Nota que en la primera liquidación las 100 devoluciones ya se habían restado de las netas, y la reserva es además sobre lo que podría volver después. Si el contrato calcula la reserva sobre lo colocado en lugar de las netas, las cifras cambian. Léelo antes de calcular.

### El efecto en la caja

El anticipo sale en el mes en que se paga, aunque el libro tarde un año en salir. Las regalías salen en la fecha de liquidación, no cuando se vende. En la caja de Arrayán, un anticipo de 900 en marzo y otro de 1.500 en septiembre son salidas fijas que no dependen de ventas. La primera liquidación con pago 0 no toca la caja; la segunda saca 170,40.

Proyecta los pagos esperados con un escenario prudente. Si el libro vende más de lo previsto, las regalías serán mayores, lo cual es buena noticia, pero hay que tener el dinero cuando venzan, porque la cadena puede tardar en liquidar más que el contrato con el autor. Este desfase inverso, deber antes de cobrar, ocurre.

### El efecto en el resultado

En el resultado, las regalías generadas por las ventas del periodo son costo de esas ventas. El anticipo no es gasto el día que se paga; es un saldo a recuperar. Si queda claro que no se recuperará, la parte perdida debe reconocerse como costo, con los criterios que use la contabilidad de la casa. No mantengas como activo un anticipo que sabes que no volverá: sobrestima la situación de la empresa. El tratamiento contable depende de las normas aplicables; consulta a quien lleve la contabilidad.

### Cuánto anticipar

El anticipo razonable se relaciona con las ventas esperadas. Una regla de partida es comparar el anticipo con las regalías del escenario probable y del prudente. Para el ensayo, con 850 ventas probables, las regalías serían 1.020; con 550 prudentes, 660. Un anticipo de 900 se recupera en el probable y no en el prudente, que dejaría 240 sin recuperar.

Decide según el riesgo que la casa puede asumir y la caja. Puedes repartir el anticipo en hitos, ofrecer una tasa más alta en lugar de un anticipo mayor o acordar un anticipo bajo con escala generosa. Lo que no conviene es ofrecer anticipos que solo se recuperan con ventas que nadie cree.

### Los formatos y los derechos cedidos

Cuando la casa vende el libro en papel, digital y audio, cada formato puede tener su tasa. Cuando cede derechos a un tercero, por ejemplo una traducción, suele repartirse con el autor el ingreso de la licencia según un porcentaje pactado. La liquidación debe separar cada línea. El contrato debe decir qué formatos y usos cubre; lo no cedido no se puede licenciar.

**Ejemplo.** Una editorial extranjera paga 1.000 um por los derechos de traducción; el contrato con la autora reparte la mitad. La liquidación muestra 500 como ingreso de licencias para la autora, con la fecha del cobro, separado de las ventas de ejemplares. Si el contrato permite que ese monto compense el anticipo pendiente, debe decirlo.

### Explicar el estado de cuenta

La parte difícil no es calcular, sino explicar. Una liquidación clara tiene: periodo, libro y contrato; unidades colocadas, devueltas y netas por canal; base y tasa de cada línea; reserva retenida y liberada; regalía generada; anticipo pagado, recuperado y pendiente; monto a pagar y fecha; y una nota en lenguaje corriente.

La nota puede decir: «En este periodo se vendieron 700 ejemplares después de devoluciones. Retuvimos 140 por posibles devoluciones y generaste 672 um. Como recibiste un anticipo de 900 um, todavía quedan 228 por compensar, así que no hay pago esta vez». Con eso, quien no conoce el término «reserva» puede seguir la cuenta.

### Errores que dañan la confianza

Los más comunes son cambiar la base sin aviso, mezclar unidades colocadas y vendidas, no liberar la reserva a tiempo, omitir ventas directas, retrasar pagos y enviar hojas que nadie puede leer. Lo que no sabes, dilo: una distribuidora que informa tarde obliga a marcar cifras provisionales y a corregirlas.

### Verificación y derecho a revisar

Muchos contratos permiten al autor pedir información o revisar registros. Guarda los documentos que sustentan cada liquidación: informes de la distribuidora, registros de ventas directas y devoluciones. Si aparece un error, corrígelo en la siguiente liquidación con una explicación y, si es relevante, antes. La transparencia es más barata que una disputa.

### Definir las ventas antes de calcular

La palabra «venta» parece clara y no lo es. Para un contrato puede significar ejemplares facturados a librerías, ejemplares cobrados, ejemplares vendidos al público o ejemplares no devueltos pasado un plazo. Cada definición da cifras distintas en el mismo periodo. Si la distribuidora informa colocaciones y el contrato habla de ejemplares efectivamente vendidos al público, la casa no tiene todavía el dato que necesita y deberá pedirlo o acordar una estimación con ajuste posterior.

También hay salidas que no son ventas. Los ejemplares de cortesía, los enviados a prensa, los depositados en bibliotecas, los dañados y los que el autor recibe gratis suelen quedar fuera de la regalía, pero conviene que el contrato lo diga y que la liquidación los muestre aparte. Si no aparecen, el autor puede notar que se imprimieron 1.000 y solo se le informan 700 vendidos, y preguntará, con razón, dónde están los demás.

Una tabla de conciliación resuelve la duda: tirada impresa, menos entregados gratis, menos en almacén, menos en manos de librerías, menos vendidos, debe dar cero o una diferencia explicada. Si queda una diferencia sin explicación, hay que investigarla antes de enviar la liquidación.

### Ejemplo con dos bases y dos canales

Toma la primera liquidación de la autora y añade que, además de las librerías, la casa vendió 120 ejemplares en ferias a 12 um. Con base sobre precio de tapa, la regalía de esas 120 unidades es 144 um, igual que si hubieran salido por librería, aunque la editorial cobrara mucho más. Con base sobre ingreso neto, cada venta de feria pagaría 1,20 y cada venta por librería 0,54.

En la base neta, los 700 ejemplares netos de librería generan 378 um y los 120 de feria, 144: en total 522. En la base de tapa generan 840 y 144, total 984, antes de aplicar la reserva a las ventas de librería. El mismo libro, las mismas ventas y dos pagos muy distintos. Por eso la liquidación debe mostrar cada canal en su propia línea, con su base, para que cualquiera pueda rehacer la cuenta.

### Escalas en la práctica

Imagina una escala con 8 % sobre precio de tapa hasta 1.000 ejemplares netos acumulados y 12 % a partir del 1.001. En un primer periodo se venden 700: la regalía es 700 × 0,96 = 672. En el segundo se venden 500 más, para un total de 1.200. Los primeros 300 de este periodo completan los 1.000 y pagan 0,96 cada uno, 288; los otros 200 pagan 1,44, 288. Total del periodo: 576.

El error frecuente es aplicar la tasa nueva a todas las ventas del periodo en que se cruza el umbral, o reiniciar el contador en cada liquidación. La escala suele referirse a ventas acumuladas, pero eso debe estar escrito. Lleva en la hoja un contador acumulado de ejemplares y una fórmula que reparta cada periodo entre tramos.

### La reserva vista con datos

El porcentaje de reserva no debe ser el mismo para siempre si la experiencia muestra otra cosa. Si durante tres periodos las devoluciones fueron el 8 % de lo colocado y la casa retiene el 25 %, está demorando dinero que casi con seguridad corresponde al autor. Algunos contratos prevén que la reserva disminuya con el tiempo, por ejemplo más alta en la primera liquidación y más baja después, porque la mayor parte de las devoluciones ocurre en los primeros meses.

Anota en la liquidación cuánto se retuvo, cuánto volvió de verdad y cuánto se liberó. Con esa serie de datos se puede negociar y ajustar en el contrato siguiente con argumentos, no con impresiones.

### Anticipos por hitos

En lugar de pagar todo en la firma, muchos acuerdos reparten el anticipo en varios momentos: una parte al firmar, otra al entregar el original aceptado y otra al publicar. Para la caja, esto aplaza salidas y las acerca al momento en que el libro empieza a generar ingresos. Para la autora, ofrece certidumbre en cada etapa.

Los hitos deben definirse con precisión. «Al entregar el original» puede significar el primer borrador, la versión revisada o la que la editorial aprueba. Si la aceptación depende de la editorial, conviene decir en cuánto tiempo responde y qué ocurre si no responde. Un hito ambiguo acaba en discusión justo cuando la autora está esperando el pago.

### El efecto de varios anticipos a la vez

Un anticipo de 900 um no pone en riesgo a una casa. Seis anticipos de 1.500 um firmados el mismo año son 9.000 um comprometidos antes de vender nada, más que el peor saldo que viste en la proyección de Arrayán. Lleva un registro de todos los anticipos pagados y pendientes, con su fecha, el título, el escenario de recuperación y el saldo, y revísalo antes de firmar el siguiente.

Ese registro también muestra qué parte de la cartera no se recuperará. Si la suma de saldos sin recuperar crece cada año, la casa está pagando de más por las obras o sobreestimando las ventas, y la conversación debe volver a la ficha de viabilidad.

### Qué hace el autor con la liquidación

Ayuda pensar la hoja desde quien la recibe. Quiere saber tres cosas: cuánto vendió, cuánto ganó y cuándo le pagan. Ponlas arriba, en lenguaje llano, y el detalle debajo. Si usas siglas o términos técnicos, explícalos la primera vez. Envía un formato que se pueda conservar y comparar entre periodos, con las mismas columnas en el mismo orden.

Y prevé la conversación difícil: el primer año, muchas liquidaciones no traen pago. Anunciarlo al firmar, con un ejemplo, evita que el autor lo descubra como una sorpresa. Una autora que entiende por qué no cobra hoy y cuándo podría cobrar es una autora que vuelve a confiar.

### Retenciones de impuestos en el pago

En muchos países, quien paga regalías debe retener una parte del monto como impuesto y entregarla a la autoridad en nombre del autor. La tasa, los casos exentos y los documentos requeridos dependen de la ley aplicable y, cuando el autor vive en otro país, también de los convenios entre ambos. No es algo que debas suponer ni calcular de memoria.

Lo práctico es que la liquidación muestre tres cifras: la regalía generada a pagar, la retención aplicada con su concepto y el monto neto transferido. Así el autor puede comprobar y usar el certificado que corresponda en su declaración. Si la retención falta en la proyección de caja, habrá un pago adicional al fisco que no estaba previsto. Pide a quien lleve la contabilidad que confirme la tasa y los plazos antes de la primera liquidación de cada autor, y anótalo en el expediente.

### Cuando el autor es también de otro país

Con un autor extranjero, a las retenciones se suman la moneda de pago, el tipo de cambio que se aplica y las comisiones bancarias. El contrato debe decir quién asume esas comisiones y en qué fecha se toma el tipo de cambio. Una diferencia pequeña repetida en varias liquidaciones se nota, y la confianza depende de que ambas partes sepan cómo se calcula. Si vendes derechos a una editorial de otro país, ocurre el camino inverso: el dinero que recibes puede llegar con retención en origen, y debes reflejarlo antes de calcular la parte del autor.

### Obras con más de un autor

En una obra con texto de una persona e ilustraciones de otra, o una antología con varios, la regalía puede repartirse en porcentajes o pagarse por separado a cada quien. Cada acuerdo necesita su propia cuenta: un anticipo de uno no debe compensarse con las ventas de otro. Una antología puede pagar honorarios fijos a cada colaborador en lugar de regalías, lo que simplifica la administración pero elimina la participación en el éxito. La elección es legítima si se explica.

### Guardar el expediente de cada obra

Cada título debería tener un expediente con el contrato firmado y sus anexos, las fechas de pago del anticipo, los informes de ventas y devoluciones, cada liquidación enviada y la correspondencia relevante sobre cifras. Parece burocracia hasta que alguien pregunta por una venta de hace tres años o cambia la persona que llevaba las cuentas. Con el expediente, quien llega puede rehacer cualquier cálculo; sin él, hay que confiar en la memoria.

Anota además las decisiones que no están en el contrato: que se acordó no retener reserva en las ventas directas, que un descuento especial se aplicó con conocimiento del autor, que se movió una fecha de liquidación. Cada acuerdo verbal que afecta un pago conviene confirmarlo por escrito, aunque sea en un mensaje breve, porque la memoria de las dos partes suele diferir justo en los detalles que cuestan dinero.

### El momento de cerrar una obra

Cuando un título deja de venderse, la cuenta no desaparece sola. Puede quedar anticipo sin recuperar, reserva sin liberar y ejemplares en almacén. Decide con fecha qué se hace con cada cosa: liberar la reserva, reconocer la pérdida del anticipo según tus criterios contables, ofrecer al autor las existencias y revisar si los derechos le vuelven según el contrato. Comunica la decisión con la última liquidación, con cifras finales, para que nadie quede esperando un pago que no llegará.

### Lo que una fórmula no resuelve

Una hoja bien armada calcula sin error lo que le pidas, incluso si la regla que escribiste no es la del contrato. Antes de automatizar, rehaz a mano una liquidación completa con el texto del acuerdo delante y compara. Vuelve a hacerlo cuando cambie un contrato, un canal o un formato. Y pide que otra persona revise una muestra: quien escribió las fórmulas tiende a leer lo que quiso decir y no lo que dice la celda. Si hay una diferencia, la solución correcta está en el contrato, no en la hoja.

### Antes de firmar el siguiente anticipo

Vuelve a mirar tres cosas: cuánto está pendiente de recuperar en toda la cartera, qué meses de la caja se verán afectados por el nuevo pago y cuántos ejemplares tendría que vender el libro para cubrirlo. Si las tres respuestas caben en el plan, firma con la confianza de saber lo que arriesgas. Si alguna no cabe, propón otra estructura antes de decir que sí: hitos más repartidos, un monto menor con mejor escala o una fecha posterior.

Explica esa conversación al autor como una forma de cuidar la relación. Un anticipo que la casa puede pagar a tiempo vale más que uno grande que después se retrasa o se discute.

## Ejemplo guiado

### Caso 1: la liquidación de Lucía Ferrer

El caso es ficticio. Tomás prepara la primera liquidación del ensayo.

**Paso 1, reunir datos.** Informe de distribuidora: 800 colocados, 100 devueltos. Ventas directas: ninguna en el periodo. Contrato: 10 % sobre precio de tapa, reserva del 20 % sobre netas, anticipo de 900 pagado en dos partes, liquidación semestral.

**Paso 2, calcular.** Netas 700, reserva 140, pagables 560, regalía 672.

**Paso 3, compensar.** 672 contra 900: pendiente 228, pago 0.

**Paso 4, escribir la nota.** Explica en tres frases y da la fecha de la siguiente.

**Paso 5, anotar en caja.** No hay salida. La próxima liquidación se estima entre 0 y 200 según ventas.

Lucía pregunta por qué no cobra si se vendieron 700. Tomás le muestra los números: el anticipo ya adelantó 900 de lo que habría generado, y 672 todavía no lo cubre. Antes de la liquidación, ella había entendido que el anticipo era un pago aparte; ahora ve la cuenta completa. Tomás anota que el contrato nuevo llevará un ejemplo numérico.

### Caso 2: el anticipo que no se recupera

Una novela, también ficticia, recibió 2.000 um de anticipo con regalía de 1,40 por ejemplar. Vendió 600 en dos años: regalía 840. Quedan 1.160 um sin recuperar. La editorial no los pide de vuelta, porque el contrato no lo prevé y la autora cumplió. En su contabilidad reconoce la pérdida y en la ficha de viabilidad revisa el supuesto: se esperaban 1.500. Decide que los anticipos futuros no superen las regalías del escenario prudente para autores sin historial, salvo decisión escrita de Inés.

### Caso 3: el error que se corrige a tiempo

Al preparar la segunda liquidación, Tomás descubre que en la primera contó como colocados 820 ejemplares, cuando el informe de la distribuidora decía 800; los 20 adicionales eran muestras de prensa. La primera liquidación real habría sido la que se calculó con 800, pero la que se envió usaba 820: netas 720, reserva 144, pagables 576, regalía 691,20 y saldo 208,80.

No espera a la siguiente sin decir nada. Escribe a Lucía, explica la diferencia, adjunta la versión corregida, con netas 700 y saldo 228, y dice que el pago de este periodo se calculará con las cifras correctas. Como el error había favorecido el saldo pero no produjo ningún pago, no hay dinero que devolver. Añade a la hoja un control: la suma de colocados, cortesías y existencias debe cuadrar con la tirada antes de cerrar cualquier liquidación.

Para preparar la siguiente liquidación, anota al terminar cada periodo qué dato tardó en llegar, qué pregunta te hizo el autor y qué celda tuviste que corregir. Esa lista es corta y vale mucho: suele señalar el punto exacto donde el proceso falla, como un informe de distribuidora que llega con diferente formato cada vez o una venta directa que nadie registra en el momento. Corregir la causa una vez evita repetir el mismo arreglo en cada liquidación.

## Práctica

### Taller: un modelo de liquidación

**Materiales.** Hoja de cálculo, un contrato ficticio con tasa, base, reserva, plazo y anticipo, y datos de ventas y devoluciones de dos periodos.

**Tiempo.** Unos 90 minutos.

1. **Contrato (10 min).** Escribe las reglas en una tabla: tasa, base, reserva, anticipo, plazo.
2. **Datos (10 min).** Colocados, devueltos y ventas directas de dos periodos.
3. **Cálculo (30 min).** Construye las dos liquidaciones con fórmulas.
4. **Comprobación (10 min).** Verifica que el total pagado coincide con la regalía acumulada menos la reserva.
5. **Nota (15 min).** Redacta la explicación en lenguaje corriente.
6. **Caja (15 min).** Sitúa anticipos y pagos en la proyección de doce meses.

**Entregables.** `liquidacion.md` con las tablas y la nota, y `liquidacion.csv` con las fórmulas.

### Prueba con lector

Da la nota a alguien que no conozca el término «reserva» y pídele que explique cuánto cobra el autor y por qué. Si no puede, reescribe.

Antes de dar la práctica por terminada, compara tu liquidación con las reglas que escribiste al principio y señala cada línea con la cláusula ficticia que la justifica. Si una cifra no tiene regla que la respalde, falta una decisión en el contrato o sobra un cálculo, y en ambos casos conviene saberlo antes de enviar nada a una persona real.

## Ejercicios

### 1. Recuperación

Anticipo 1.200, regalía 1,50. ¿Cuántos ejemplares recuperan el anticipo?

**Criterio:** con unidades. **Solución comentada:** 800.

### 2. Base

Precio 16, neto 7,20, tasa 10 %. Compara la regalía sobre cada base.

**Criterio:** dos montos y la diferencia. **Solución comentada:** 1,60 y 0,72; 0,88 de diferencia por ejemplar.

### 3. Liquidación

Colocados 500, devueltos 50, reserva 20 % sobre netas, regalía 1 um, anticipo 300. Calcula pago y saldo.

**Criterio:** tabla por pasos. **Solución comentada:** netas 450; reserva 90; pagables 360; regalía 360; recupera 300; pago 60.

### 4. Segundo periodo

Con lo anterior, segundo periodo: colocados 100, devueltos 30, reserva 20 %. Calcula el pago.

**Criterio:** libera la reserva anterior. **Solución comentada:** netas 70; reserva 14; pagables 70 − 14 + 90 = 146; pago 146.

### 5. Explicar

Escribe en cuatro frases a una autora por qué no hay pago.

**Criterio:** cifras y fecha de la próxima liquidación. **Pista:** empieza por las ventas, no por el anticipo.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Pagos sobre libros devueltos | No se retiene ni se ajusta | Aplicar la reserva pactada |
| Reserva que nunca se libera | Sin plazo en la práctica | Liberarla según contrato y mostrarlo |
| Anticipo tratado como gasto ya perdido | Confusión contable | Registrarlo como saldo a recuperar |
| Anticipos según entusiasmo | No se comparan con ventas | Comparar con escenario prudente |
| Liquidaciones ilegibles | Se envía la hoja interna | Añadir nota en lenguaje corriente |
| Base cambiada sin aviso | Malentendido del contrato | Aplicar la base escrita y explicarla |

El error más dañino es el de la reserva sin liberar, porque el autor no tiene forma de saber que esperan dinero suyo. Anota la fecha de liberación en el calendario.

## Autoevaluación

**1. ¿El anticipo se devuelve si el libro vende poco?**

<details><summary>Respuesta</summary>

En la práctica frecuente no, si el autor cumplió, pero depende del contrato y de la ley aplicable. No lo supongas.

</details>

**2. ¿Por qué se retiene una reserva?**

<details><summary>Respuesta</summary>

Porque parte de lo colocado puede volver, y evita pagar regalías por ventas que no se concretaron.

</details>

**3. ¿Qué es recuperar el anticipo?**

<details><summary>Respuesta</summary>

Compensar las regalías generadas contra lo ya pagado hasta igualarlo; recién después hay pagos nuevos.

</details>

**4. ¿Cuándo afecta el anticipo a la caja y cuándo al resultado?**

<details><summary>Respuesta</summary>

A la caja, cuando se paga. Al resultado, a medida que se consume con ventas o cuando se reconoce que no se recuperará, según las normas contables aplicables.

</details>

**5. ¿Cómo compruebas dos liquidaciones seguidas?**

<details><summary>Respuesta</summary>

Sumando las netas, restando la reserva vigente y multiplicando por la tasa: debe igualar anticipo más pagos.

</details>

**6. ¿Qué diferencia hay entre el punto de recuperación y el de equilibrio?**

<details><summary>Respuesta</summary>

El de recuperación solo mide cuándo las regalías cubren el anticipo; el de equilibrio incluye todos los costos del título.

</details>

**7. ¿Qué debe decir un contrato sobre la reserva?**

<details><summary>Respuesta</summary>

El porcentaje, la base sobre la que se calcula y el plazo de liberación.

</details>

**8. ¿Cómo tratas los ingresos de una licencia?**

<details><summary>Respuesta</summary>

Se muestran aparte, con el reparto pactado y la fecha de cobro, sin mezclarlos con ventas de ejemplares.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Regalía | royalty | Participación del autor en las ventas según contrato. |
| Anticipo | advance | Pago previo a cuenta de regalías futuras. |
| Recuperación | earn out | Cubrir el anticipo con las regalías generadas. |
| Reserva por devoluciones | reserve against returns | Retención temporal por ventas que podrían volver. |
| Liquidación | royalty statement | Estado de cuenta periódico al autor. |
| Base de cálculo | royalty base | Importe sobre el que se aplica la tasa. |
| Escala | escalator | Subida de tasa al superar niveles de venta. |
| Licencia | license | Permiso para que un tercero explote un derecho. |

## Evidencia y criterio de aceptación

El artefacto es `liquidacion.md`: modelo de liquidación con anticipo, ventas, devoluciones y saldo para un autor.

Lista de verificación:

- Reglas contractuales escritas.
- Ventas, devoluciones y reserva por periodo.
- Anticipo pagado, recuperado y pendiente.
- Dos periodos con comprobación acumulada.
- Nota comprensible y efecto en caja.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Cálculo | Faltan devoluciones | Correcto en dos periodos | Comprobación acumulada |
| Claridad | Solo cifras | Nota con explicación | Lector ajeno la entiende |
| Riesgo | No se analiza | Compara anticipo y ventas | Regla de anticipos escrita |

## Límites

Esta clase no redacta cláusulas ni determina derechos: la cesión, la base, los plazos, la compensación cruzada y la entrega dependen del contrato y la ley aplicable, y conviene revisarlos con un profesional. Las prácticas varían entre países y sectores, por ejemplo en la existencia de devoluciones.

El tratamiento contable de anticipos y regalías depende de las normas de cada jurisdicción. La norma internacional NIIF 15 establece un modelo para reconocer ingresos de contratos con clientes para quienes la aplican; no la uses para decidir sin asesoría cómo registrar tu casa.

Sobre ética: paga en las fechas pactadas, informa los errores y no escondas ventas. Sobre datos personales: las liquidaciones contienen información sensible del autor; restringe su acceso. Sobre inteligencia artificial: no subas contratos ni datos a servicios sin permiso, y declara su uso.

### ¿Puedo compensar regalías entre libros del mismo autor?

Solo si el contrato lo permite expresamente y conforme a la ley aplicable. Explica al autor el efecto antes de firmar.

### ¿Qué hago si la distribuidora informa tarde?

Envía la liquidación con cifras marcadas como provisionales, explica la causa y corrige en cuanto llegue el informe. No retrases sin avisar.

### ¿Puedo ofrecer una liquidación anual en lugar de semestral?

El plazo es parte del acuerdo. Una liquidación anual reduce trabajo administrativo, pero alarga la espera del autor y puede tensar la relación. Si ofreces un plazo más largo, compensa con informes parciales claros o con anticipos más repartidos, y respeta lo que diga la ley aplicable sobre periodos mínimos de rendición.

### ¿Cómo presento un periodo sin ventas?

Envía igualmente la hoja, con ceros, el saldo pendiente del anticipo y la reserva si la hay. El silencio parece olvido y obliga al autor a preguntar; un estado breve muestra que la cuenta sigue viva y evita que pequeñas dudas crezcan.

## Fuentes

- IFRS Foundation, NIIF 15 Ingresos de actividades ordinarias procedentes de contratos con clientes, https://www.ifrs.org/issued-standards/list-of-standards/ifrs-15-revenue-from-contracts-with-customers/. Qué respalda: que el ingreso se reconoce al transferir bienes o servicios comprometidos, por el importe esperado, incluyendo estimar importes variables (oficial, consultada el 2026-12-26).
- Organización Mundial de la Propiedad Intelectual, página del Convenio de Berna, https://www.wipo.int/treaties/en/ip/berne/. Qué respalda: que los autores tienen derechos sobre el uso de sus obras, con niveles mínimos de protección entre países parte (oficial, consultada el 2026-12-26).
- John B. Thompson, *Merchants of Culture*, Polity Press. Qué respalda: el papel de los anticipos en la competencia por obras y su riesgo (sugerida, no consultada en esta versión).
- Albert N. Greco, Clara E. Rodríguez y Robert M. Wharton, *The Culture and Commerce of Publishing in the 21st Century*, Stanford University Press. Qué respalda: regalías y economía del autor (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Se apoya en Precio de venta y márgenes para la base de la regalía y en Flujo de caja editorial para el efecto de los pagos. La mirada del autor está en Autor profesional y negocio. Las devoluciones se tratan a fondo en Gestión de inventario y devoluciones, y los contratos con terceros, en Alianzas, coediciones y distribución.

El siguiente paso es Presupuesto anual, donde anticipos, regalías, costos e ingresos se juntan en un solo plan con reservas y revisiones trimestrales.

---

<div align="center">

**[← Clase 37.07](../../37/07/README.md) · [📘 Bloque 37](../../../partes/37-la-editorial-como-empresa.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 37.09 →](../../37/09/README.md)**

[⏮ Bloque 36](../../../partes/36-propiedad-intelectual-y-derechos.md) · [Bloque 38 ⏭](../../../partes/38-direccion-y-gerencia-editorial.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
