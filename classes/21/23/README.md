<div align="center">

# 📗 Clase 21.23 — Anticipos, regalías y liquidaciones

**Bloque 21 · Editorial tradicional y cargos · clase 23 de 28**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 21.22](../../21/22/README.md) · [📘 Bloque 21](../../../partes/21-editorial-tradicional-y-cargos.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 21.24 →](../../21/24/README.md)**

[⏮ Bloque 20](../../../partes/20-construccion-integral-de-un-libro.md) · [Bloque 22 ⏭](../../../partes/22-autor-profesional-y-negocio.md)

</div>

---

**Roles que más usan esta parte:** [Editor/a de adquisiciones](../../../roles/editor-adquisiciones.md) · [Lector/a editorial y dictaminador/a](../../../roles/lector-editorial-dictaminador.md) · [Editor/a de colección o serie](../../../roles/editor-coleccion.md) · [Editor/a de revista y publicaciones seriadas](../../../roles/editor-revista.md) · [Gerente / director/a editorial](../../../roles/gerente-editorial.md) · [Publisher y fundador/a de microeditorial](../../../roles/publisher-microeditor.md)

## Antes de empezar

En Contrato de edición leíste las cláusulas sobre dinero: anticipo, porcentaje, base y periodicidad. Esta clase hace las cuentas. Verás cómo un libro que «ha vendido» puede no generar ningún pago, por qué se retiene una parte y cómo se comprueba un informe sin ser contable.

El caso conductor es ficticio. Darío Menéndez publicó una novela, *El invierno del farero*, con la editorial Piedra Alta. Recibió un anticipo. Un año después le llega una página llena de columnas. Arriba dice que se han distribuido más de mil ejemplares. Abajo, que el saldo a pagar es cero. Darío cree que hay un error o algo peor. Vamos a leer esa hoja línea por línea.

Vas a producir `liquidacion-simulada.csv` y `liquidacion-comentada.md`: una liquidación inventada con ventas, devoluciones, reserva y saldo, donde cada cifra tiene su cálculo explicado. Todos los importes de la clase son ficticios y se expresan en unidades monetarias, abreviadas «u.m.», para no sugerir precios de ningún mercado.

Solo necesitas sumar, restar y calcular porcentajes. Una hoja de cálculo ayuda, pero conviene hacer el primer periodo a mano para ver de dónde sale cada número.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar qué es un anticipo y cómo se recupera contra las regalías.
2. Calcular regalías sobre precio de venta y sobre ingreso neto y comparar el resultado.
3. Distinguir ejemplares enviados, devueltos, vendidos netos y en reserva.
4. Construir una liquidación de dos periodos con arrastre de saldos.
5. Detectar en un informe lo que falta, no cuadra o necesita explicación.
6. Redactar una consulta clara y respetuosa sobre una liquidación.

## Por qué importa

El dinero es donde la relación entre autoría y editorial se vuelve comprobable, y donde más malentendidos nacen. Quien escribe suele creer que cada ejemplar impreso es un ejemplar vendido y que cada venta se cobra. Quien edita suele dar por entendidos términos que nadie explicó.

Saber leer una liquidación permite distinguir tres situaciones que desde fuera parecen iguales: que no se deba nada porque el anticipo aún no se recuperó, que se deba algo que está retenido y llegará después, y que exista un error. Cada una pide una respuesta distinta.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Anticipo | Pago a cuenta de regalías futuras | Explica que un periodo pueda cerrar sin pago |
| Base de cálculo | Precio o ingreso neto | Cambia la cifra con el mismo porcentaje |
| Devoluciones | Ejemplares que regresan | Corrigen ventas que parecían hechas |
| Reserva | Retención temporal de regalías | Cubre devoluciones que aún no llegaron |
| Arrastre | Saldos que pasan al periodo siguiente | Une cada informe con el anterior |
| Verificación | Contraste con contrato y datos | Permite corregir errores a tiempo |

## La idea, paso a paso

### La regalía

Una **regalía** es la parte de cada venta que corresponde a la autoría según lo pactado. Puede ser un porcentaje o, en algunos acuerdos, una cantidad fija por ejemplar. No es un salario: depende de lo que ocurra con el libro.

La fórmula básica es sencilla: ejemplares vendidos, por base, por porcentaje. Si *El invierno del farero* tiene un precio sin impuestos de 20 u.m. y la regalía es del diez por ciento sobre precio, cada venta genera 2 u.m. Cien ventas generan 200.

Lo que complica las cosas no es la multiplicación, sino saber qué significa cada factor. Qué cuenta como venta, qué precio se toma si hubo cambios, qué impuestos se excluyen, qué porcentaje rige en cada canal. Todo eso está, o debería estar, en el contrato.

A veces el porcentaje es **escalonado**: uno hasta cierta cantidad de ejemplares y otro superior a partir de ella. Ejemplo ficticio: ocho por ciento hasta tres mil y diez a partir de ahí. El tres mil uno cobra el porcentaje nuevo; los anteriores no se recalculan, salvo que el contrato diga lo contrario. Comprueba también si el escalón cuenta ventas acumuladas de todos los formatos o de cada uno.

### Dos bases

![Comparación entre calcular la regalía sobre el precio de venta al público y calcularla sobre el ingreso neto de la editorial](../../../assets/diagramas/clases/21-23-3.svg)

La comparación resume la elección más influyente. Sobre **precio de venta** la autora puede calcular su regalía mirando la etiqueta. Sobre **ingreso neto** depende de lo que la editorial cobra después de descuentos a distribuidores y librerías, y de las deducciones que el contrato permita. La figura no dice cuál es mejor: un porcentaje alto sobre neto puede superar a uno bajo sobre precio.

Con cifras inventadas: precio sin impuestos 20; la editorial cobra 9 por ejemplar. Diez por ciento sobre precio: 2,00. Diez por ciento sobre neto: 0,90. Quince por ciento sobre neto: 1,35. Para que el neto igualara los 2,00 haría falta algo más del veintidós por ciento. La cuenta que conviene hacer antes de firmar es precisamente esa.

El neto exige una definición cerrada. Si dice «ingresos percibidos menos gastos», pregunta qué gastos. Si la editorial puede descontar promoción, transporte o gastos generales, el neto deja de ser predecible.

### El anticipo

El **anticipo** es dinero que la editorial paga antes de que existan las ventas, a cuenta de las regalías que se generen. Suele pagarse en partes. No es un préstamo que la autora devuelva de su bolsillo cuando el libro vende poco, si el contrato así lo establece, pero tampoco es un regalo aparte: se **recupera** restándolo de las regalías antes de pagar más.

Darío recibió 1.500 u.m. Con 2 u.m. por ejemplar, necesita 750 ventas netas para recuperarlo. A eso se le llama a menudo **punto de recuperación**. No es el punto en que la editorial recupera su inversión, que incluye producción, distribución y otros costes; son dos cuentas distintas.

De ahí sale una frase que conviene retener: un libro puede no haber recuperado el anticipo y ser ya rentable para la editorial, o haberlo recuperado y no serlo todavía. Depende de la estructura de cada caso.

Un anticipo mayor no siempre es mejor en todo. Da seguridad y compromete a la casa a vender; puede ir acompañado de más derechos cedidos o porcentajes más bajos. Además, en algunos contratos el anticipo de un libro puede compensarse con las ventas de otro, lo que se llama **compensación cruzada**. Esa cláusula permite que un título que va mal absorba lo que genera uno que va bien. Búscala.

### Enviado no es vendido

En muchos mercados las librerías reciben libros con derecho a devolver los no vendidos. La editorial envía, factura y más tarde abona lo que vuelve. Por eso se distinguen cuatro cantidades: **enviados**, los que salieron; **devueltos**, los que regresaron; **netos**, la diferencia; y **en reserva**, los que, aunque contados como netos, se retienen por si vuelven.

Las devoluciones de un periodo pueden corresponder a envíos del anterior. Es posible incluso tener un periodo con ventas netas negativas, si vuelve más de lo que sale. Eso no significa que la autora deba pagar, pero sí que se compensará con lo futuro según lo pactado.

### La reserva

La **reserva para devoluciones** es la parte de las regalías generadas que la editorial no paga todavía. Se justifica porque pagar sobre envíos que luego regresan obligaría a reclamar dinero a la autora.

Que sea razonable no quiere decir que sea ilimitada. Un buen contrato dice qué porcentaje puede reservarse, durante cuántos periodos y cuándo se libera. La liberación debe aparecer como línea en una liquidación posterior. Una reserva que crece o nunca se libera merece una pregunta.

Ejemplo: se generan 1.000 u.m. y el contrato permite reservar el veinte por ciento. Se consideran 800 en el periodo y 200 quedan retenidas. Dos periodos después, las devoluciones reales asociadas suman el equivalente a 80; se liberan 120.

### La liquidación

La **liquidación** o estado de cuentas es el informe periódico. Puede ser semestral o anual, según contrato y ley, y llegar semanas o meses después del cierre. Debería identificar obra, edición y formato, periodo, ejemplares enviados y devueltos, precio o ingreso base, porcentaje, regalía generada, reserva retenida y liberada, anticipo pendiente, otros ingresos por derechos y saldo.

![Secuencia de seis pasos que lleva desde los ejemplares enviados hasta la cantidad que se paga al autor en una liquidación](../../../assets/diagramas/clases/21-23-1.svg)

La secuencia ordena las operaciones en el orden habitual, aunque el contrato puede fijar otro, y el orden importa: calcular la reserva antes o después de compensar el anticipo puede dar resultados distintos. Por eso no basta con conocer las fórmulas; hay que leer cómo las encadena el acuerdo.

Los ingresos por derechos subsidiarios, como una traducción, suelen aparecer aparte, con el porcentaje de reparto. Comprueba si se aplican contra el anticipo y en qué periodo se informan.

### Cada periodo arrastra al siguiente

![Ciclo de cuatro momentos que se repite en cada periodo de liquidación y arrastra reserva y anticipo pendientes](../../../assets/diagramas/clases/21-23-2.svg)

El ciclo muestra que una liquidación aislada no se entiende. El saldo de anticipo y la reserva del informe anterior son el punto de partida del nuevo. Guarda todos. El dibujo supone un libro que sigue a la venta; al terminar el contrato habrá un cierre con reglas propias sobre reservas y existencias.

### Impuestos, retenciones y moneda

El importe de la liquidación puede no ser el que llega a la cuenta. Según el país pueden aplicarse retenciones o impuestos, y si hay dos países puede haber convenios, certificados y cambios de moneda. Estas reglas son fiscales, cambian y dependen de cada situación: consulta a quien sepa. En tu simulación anótalas como línea aparte o declara que no las incluyes.

### Cómo verificar sin ser contable

Empieza por la coherencia interna: ¿netos es enviados menos devueltos?, ¿la regalía es netos por base por porcentaje?, ¿el anticipo pendiente es el anterior menos lo aplicado? Luego contrasta con el contrato: porcentaje, base, escalones, reserva máxima, plazos. Después mira lo que falta: un formato que sabes publicado, una traducción anunciada, la reserva de hace un año.

Lo que no puedes comprobar solo con la hoja son las cantidades de origen. Para eso algunos contratos conceden un derecho de **auditoría** o revisión de cuentas, con aviso, horario y reparto del coste. Antes de invocarlo, pregunta. La mayoría de las dudas se resuelven con un desglose.

### El lado de la editorial

Quien prepara liquidaciones necesita datos de distribución, ventas directas, plataformas digitales y licencias, que llegan en formatos y fechas diferentes. Conviene un registro por título con las condiciones del contrato cargadas una sola vez, controles de suma y una revisión por segunda persona en una muestra. Un error sistemático, como un porcentaje mal copiado, se repite en todos los periodos.

Pagar puntualmente y explicar con claridad es parte de la reputación del sello. Una liquidación que solo entiende quien la hizo genera correos, desconfianza y horas perdidas.

### Formatos distintos, cuentas distintas

La edición digital y el audio suelen tener porcentajes propios y, con frecuencia, base de ingreso neto, porque la plataforma retiene una parte. Las ventas digitales no tienen devoluciones de almacén, aunque puede haber reembolsos. Los modelos de suscripción pagan de formas que no se parecen a una venta por unidad, y las condiciones comerciales cambian; verifica su vigencia. La liquidación debe separar cada formato. Sumarlos en una línea impide comprobar nada.

### Ventas con condiciones especiales

No todos los ejemplares se venden en las mismas condiciones, y los contratos suelen reflejarlo. Una venta a un club de lectores, a una institución que compra cientos de ejemplares o a un cliente con un descuento muy superior al habitual puede pagar un porcentaje menor. La razón que se da es que la editorial cobra menos por unidad. Puede ser cierta, pero la autora necesita saber dónde está la frontera.

Fíjate en la palabra **umbral**. Si la regalía se reduce cuando el descuento supera cierto nivel, y el canal principal de la casa trabaja justo por encima de ese nivel, la excepción se convierte en la regla. Ejemplo inventado: el contrato paga diez por ciento sobre precio, pero cinco cuando el descuento al cliente supera el cincuenta por ciento. En la liquidación aparecen 700 ejemplares al cinco y 300 al diez. Con precio 20, son 700 más 600, es decir, 1.300 u.m., cuando Darío esperaba 2.000. No hay error: había una cláusula que no calculó.

Los **saldos**, la venta de existencias a precio muy bajo cuando el título se retira, suelen pagar poco o nada si el precio de venta está por debajo del coste. Las **promociones**, los ejemplares para prensa y los regalados normalmente no generan regalía, y el contrato puede limitar su número. Si ves una cantidad alta en «sin cargo», pregunta a quién fueron. Los ejemplares dañados o destruidos tienen su propia línea y tampoco son ventas.

### Los ingresos por licencias

Cuando la editorial autoriza a un tercero, el cálculo cambia de forma. Ya no hay ejemplares por porcentaje, sino una suma recibida y un reparto. Ejemplo ficticio: una editorial extranjera paga 3.000 u.m. de anticipo por traducir la novela y el contrato de Darío reparte esos ingresos por mitades. A él le corresponden 1.500. La pregunta siguiente es si se le pagan o se aplican primero al anticipo pendiente de la edición original. La respuesta está en el contrato y puede cambiar por completo el resultado del periodo.

Pregunta además sobre qué cifra se reparte. Si antes se descuenta la comisión de una agencia intermediaria o una retención del país de origen, la mitad se calcula sobre menos. Lo razonable es que la liquidación muestre el importe bruto de la licencia, las deducciones una a una, la base repartida y tu parte. Las regalías que la otra editorial genere por encima de su anticipo llegarán, si llegan, mucho después, porque atraviesan dos cadenas de informes.

### Leer lo que la hoja no dice

Algunas omisiones son más informativas que las cifras. Si el libro se publicó en digital y no hay línea digital, puede que no hubiera ventas, pero la línea debería decir cero. Si hubo una reimpresión, tal vez cambió el precio y la regalía unitaria. Si el informe anterior dejaba una reserva y este no la menciona, no sabes si se liberó, se mantiene o se perdió por el camino.

Compara también con lo que observas, sin convertir observaciones en prueba. Que hayas visto el libro en muchas librerías no dice cuántos se vendieron. Que una tienda lo muestre como agotado no demuestra que no haya existencias. Las posiciones en listas de una plataforma no se traducen en unidades. Son motivos para preguntar, no para acusar.

Hay un límite honesto. Aun con un informe correcto en todas sus sumas, la autora confía en las cantidades de origen. Por eso importan el derecho de revisión, la regularidad de los informes y la reputación de quien los emite.

### Prever sin prometer

Con las mismas herramientas se puede simular el futuro, pero una simulación no es un pronóstico. Si Darío quiere saber cuándo cobrará de nuevo, puede construir tres escenarios: ventas netas bajas, medias y altas por semestre, con la misma reserva. Verá qué escenarios liberan pagos y cuáles no, y sobre todo cuánto depende el resultado de una cifra que nadie conoce.

La editorial hace algo parecido antes de ofrecer un anticipo: estima cuántos ejemplares podría vender, calcula las regalías que generarían y decide cuánto está dispuesta a arriesgar. Un anticipo no es una medida objetiva del valor de un libro. Recoge una expectativa, una competencia con otras ofertas y la capacidad de la casa. Confundirlo con un juicio literario lleva a conclusiones equivocadas en los dos sentidos.

Para quien vive de escribir, la consecuencia práctica es no gastar lo que aún no se ha liquidado. Para quien dirige un sello, registrar como deuda las regalías generadas y no pagadas, incluida la reserva, porque ese dinero no es margen disponible.

### Preparar las liquidaciones sin errores

Desde dentro de la casa, el proceso se puede resumir en cinco comprobaciones antes de enviar. Que las unidades de la liquidación coincidan con las del informe de distribución para el mismo periodo, o que la diferencia esté explicada. Que las condiciones aplicadas sean las del contrato vigente, incluidas sus modificaciones. Que el saldo inicial sea exactamente el saldo final anterior. Que las reservas tengan fecha de liberación. Y que alguien distinto de quien calculó revise al menos los títulos con cifras mayores o cambios bruscos.

Cuando aparece un error ya enviado, se corrige con un informe que muestre la cifra anterior, la nueva y el motivo, y se paga o compensa según corresponda. Reescribir en silencio un periodo pasado destruye la confianza y hace imposible reconstruir la serie.

El lenguaje también cuenta. Un encabezado como «DEV. PROV.» no significa nada fuera de quien lo creó. Una columna «devoluciones estimadas, reserva» y una nota de dos líneas evitan la mitad de las consultas.

### Cuándo llega el dinero

Una cosa es que una cantidad se haya generado y otra que se haya pagado. Entre ambas hay varios relojes. El periodo se cierra en una fecha; la editorial tiene un plazo para preparar el informe; puede haber otro plazo para el pago, y a veces se exige que la autora envíe un documento de cobro antes. Si sumas todo, una venta hecha en enero puede convertirse en dinero muchos meses después, y la parte reservada bastante más tarde.

Dibuja esa línea de tiempo una vez con las condiciones de tu contrato ficticio: venta, cierre de periodo, informe, pago y liberación de reserva. Con un periodo semestral que termina en junio, informe en septiembre y pago en octubre, lo vendido en enero tarda nueve meses en llegar. No es un incumplimiento, es la estructura pactada, y conocerla evita tanto la alarma como la resignación ante un retraso real.

Algunos contratos fijan además un **mínimo de pago**: si el saldo no alcanza cierta cantidad, se acumula hasta el periodo siguiente. Busca si existe, porque explica informes con saldo positivo y sin transferencia. Y mira qué pasa con ese acumulado cuando el contrato termina; lo sensato es que se pague entero en el cierre.

Si la fecha de envío pasa sin noticias, escribe con la cláusula a mano: indica el periodo, la fecha en que correspondía y pide el informe en un plazo concreto. Guarda el mensaje. La mayoría de los retrasos tienen explicación, pero una secuencia de retrasos sin explicación es información sobre la relación y puede tener efectos previstos en el propio acuerdo.

### Cuando cambia el precio a mitad de camino

El precio de un libro puede subir en una reimpresión o bajar en una campaña. Si la regalía se calcula sobre precio, cada tramo debe aparecer con su propio valor: tantos ejemplares a un precio y tantos a otro. Aplicar el precio nuevo a todo el periodo, o el antiguo, produce un error pequeño por unidad y apreciable al sumar.

Ejemplo ficticio: en un semestre se venden 200 ejemplares a 20 y 100 a 22, al diez por ciento. La regalía es 400 más 220, igual a 620. Con un solo precio habría salido 600 o 660. Las devoluciones añaden una dificultad: un ejemplar devuelto debe restarse al valor con que se sumó, y el distribuidor no siempre permite saber de qué tirada venía. Pregunta qué criterio usa la casa y comprueba que lo aplique igual en las dos direcciones.

Algo semejante ocurre con los impuestos incluidos en el precio. Si el contrato dice «sin impuestos» y la etiqueta los incluye, la base es menor que la cifra que ves en la librería. Las tasas sobre los libros difieren entre países y entre formatos, así que toma la del caso concreto y no la supongas.

## Ejemplo guiado

### El primer periodo de Darío

Datos ficticios del contrato: anticipo 1.500; diez por ciento sobre precio sin impuestos de 20; reserva del veinticinco por ciento sobre la regalía generada en el periodo, que se libera dos periodos después; liquidación semestral; la reserva se descuenta antes de aplicar el anticipo.

Datos del periodo uno: enviados 1.100; devueltos 100.

Netos: 1.100 menos 100, igual a 1.000. Regalía generada: 1.000 por 2, igual a 2.000. Reserva: veinticinco por ciento de 2.000, igual a 500. Disponible: 1.500. Anticipo pendiente: 1.500. Se aplican 1.500 y queda cero. Saldo a pagar: 0.

Darío no ha cobrado nada nuevo, y sin embargo su anticipo está recuperado y tiene 500 en reserva. La hoja que recibió decía «distribuidos 1.100» y «saldo 0». Faltaba la historia entre una cosa y otra.

### El segundo periodo

Enviados 250; devueltos 180. Netos: 70. Regalía: 140. Reserva de este periodo: 35. Disponible: 105. Anticipo pendiente: 0. No toca liberar la reserva anterior, porque el plazo es de dos periodos. Saldo a pagar: 105. Reserva acumulada: 535.

### El tercer periodo

Enviados 60; devueltos 90. Netos: menos 30. Regalía: menos 60. No se retiene nueva reserva sobre una cifra negativa. Se libera la reserva del periodo uno, 500. Saldo: 500 menos 60, igual a 440. Reserva que queda: 35, la del periodo dos.

Comprobación global: netos acumulados, 1.000 más 70 menos 30, igual a 1.040. Regalía total: 2.080. Entregado o aplicado: 1.500 de anticipo, 105 y 440 pagados, suman 2.045. Falta 35, que es la reserva. Cuadra: 2.045 más 35 son 2.080. Este cierre de control es la herramienta más útil que puedes aprender hoy.

### La misma hoja sobre neto

Si la base hubiera sido el ingreso neto de 9 con el mismo diez por ciento, el primer periodo habría generado 900. Con reserva de 225, quedarían 675 para aplicar al anticipo, que seguiría pendiente en 825. Mismo libro, mismas ventas, resultado muy distinto.

### Leer la hoja en voz alta

Antes de dar por entendida una liquidación, cuéntala en una sola frase por línea, como si hablaras con alguien ajeno al oficio. Para el primer periodo de Darío: «Salieron 1.100 libros y volvieron 100; los 1.000 que quedan generan 2.000; la editorial guarda 500 por si vuelven más; con los otros 1.500 quedo en paz con el anticipo; hoy no me pagan nada». Si en alguna línea te trabas, ahí está tu pregunta.

### Dos formatos y una licencia

Segundo caso, también inventado. En el cuarto semestre, Darío recibe tres bloques. Impreso: enviados 90, devueltos 20, netos 70, diez por ciento sobre 20, igual a 140. Digital: 200 descargas vendidas, ingreso neto de 4 por unidad y regalía del veinticinco por ciento sobre neto, es decir, 1 por unidad e igual a 200. Licencia de audio: la editorial cobró 800 y el reparto es la mitad, 400.

El primer paso es no mezclar. Cada bloque tiene su base, y sumar unidades impresas y digitales no diría nada. El segundo es aplicar la reserva solo donde corresponde: el contrato ficticio la limita al impreso, de modo que se retiene el veinticinco por ciento de 140, 35, y no se toca el resto. El tercero es recoger los arrastres: del segundo periodo quedaban 35 retenidas, que ahora toca liberar, porque han pasado dos.

El saldo es 105 del impreso, más 200 digitales, más 400 de audio, más 35 liberadas: 740 u.m. No queda anticipo pendiente. La reserva viva son las 35 nuevas.

Cambia ahora una sola condición. Si la cuenta del audio no se hubiera separado y la editorial hubiera tenido compensación cruzada con un segundo libro de Darío, cuyo anticipo sigue sin recuperar, los 400 podrían haber desaparecido en esa otra cuenta. La hoja correcta debería mostrarlo como una línea, con nombre de la obra y saldo resultante. Una compensación que no se ve es indistinguible de un error.

### La consulta

El primer borrador de Darío, ficticio, fue este:

> Antes: «No entiendo cómo he vendido mil libros y no me pagáis. Quiero una explicación ya.»
>
> Después: «He revisado la liquidación del primer semestre. Entiendo 1.000 ejemplares netos y 2.000 u.m. de regalía, y que se aplicaron 1.500 al anticipo. ¿Podéis confirmar que las 500 restantes están en reserva, en qué liquidación corresponde liberarlas y si hay ventas digitales en este periodo? No las veo desglosadas.»

La segunda muestra su cálculo, pregunta tres cosas contestables y no supone mala fe.

## Práctica

**Materiales:** hoja de cálculo y unas condiciones de contrato inventadas. **Tiempo:** unos 100 minutos.

1. **Condiciones, 10 minutos.** Fija precio, ingreso neto, porcentajes impreso y digital, anticipo, reserva y periodicidad.
2. **Datos, 10 minutos.** Inventa tres periodos con enviados, devueltos y ventas digitales, incluyendo uno con devoluciones altas.
3. **Cálculo, 40 minutos.** Construye `liquidacion-simulada.csv` con una columna por periodo y filas para netos, regalía, reserva retenida, reserva liberada, anticipo pendiente y saldo.
4. **Control, 15 minutos.** Añade el cierre: regalía total igual a anticipo aplicado más pagos más reserva pendiente.
5. **Comentario, 25 minutos.** Explica cada línea en `liquidacion-comentada.md` y redacta una consulta.

Cambia después un solo dato, por ejemplo la base, y anota qué filas cambian. Si usas inteligencia artificial para revisar fórmulas, decláralo y rehaz a mano un periodo.

## Ejercicios

### 1. Punto de recuperación

Anticipo 900, precio 15, ocho por ciento sobre precio.

**Criterio de aceptación:** muestras la regalía unitaria y los ejemplares. **Solución:** 1,20 por ejemplar; 750 netos.

### 2. Dos bases

Mismo libro, ingreso neto 7, doce por ciento sobre neto.

**Criterio de aceptación:** comparas regalía y punto de recuperación. **Solución comentada:** 0,84 por ejemplar; hacen falta 1.072 netos, redondeando hacia arriba.

### 3. Devoluciones mayores que envíos

Enviados 40, devueltos 70, regalía 2, sin reserva disponible.

**Criterio de aceptación:** calculas el periodo y dices qué pasa con el negativo. **Pista:** menos 60; según lo pactado se arrastra contra lo siguiente.

### 4. Escalón

Ocho por ciento hasta 2.000 netos, diez después, precio 10, ventas acumuladas previas 1.800, periodo actual 500.

**Criterio de aceptación:** separas los dos tramos. **Solución:** 200 ejemplares a 0,80 son 160; 300 a 1,00 son 300; total 460.

### 5. Encuentra el error

Un informe dice: netos 500, regalía unitaria 2, reserva veinte por ciento, anticipo pendiente 600, saldo 400.

**Criterio de aceptación:** rehaces la cuenta. **Solución:** 1.000 menos 200 de reserva son 800; menos 600 quedan 200. El saldo está mal o falta una línea sin mostrar; hay que preguntar.

### 6. La línea de tiempo

Periodo semestral de enero a junio, informe a los noventa días del cierre, pago treinta días después y mínimo de 50 u.m. El saldo del periodo es 30 y el siguiente genera 45.

**Criterio de aceptación:** fechas aproximadas de informe y pago y explicación de cuándo cobra. **Solución comentada:** el primer informe llega hacia finales de septiembre sin transferencia, porque 30 no alcanza el mínimo; con el segundo se acumulan 75 y se paga hacia finales de abril del año siguiente.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| «Vendí mil y no cobro» | Se ignora el anticipo | Calcular el punto de recuperación |
| Ventas contadas dos veces | Se suman enviados sin restar devueltos | Trabajar con netos |
| Cifra esperada muy superior | Se confunde precio con neto | Releer la base en el contrato |
| Reserva olvidada | No se sigue entre periodos | Registro acumulado con fecha de liberación |
| Cuentas que no cierran | Falta el control global | Sumar anticipo, pagos y reserva |
| Reclamo airado sin datos | No se rehace el cálculo | Mostrar la cuenta y preguntar puntos concretos |

El error más grave en la casa es un dato del contrato mal cargado, porque se repite sin que nada lo delate. En la autoría, el más común es presupuestar la vida con regalías futuras como si fueran seguras.

## Autoevaluación

**1. ¿El anticipo se paga además de las regalías?**

<details><summary>Respuesta</summary>

No en términos generales: es un pago a cuenta que se recupera de ellas. El contrato dice si hay algún supuesto de devolución.

</details>

**2. ¿Por qué existe la reserva?**

<details><summary>Respuesta</summary>

Porque parte de los ejemplares enviados puede volver después de cerrado el periodo, y así se evita pagar sobre ventas que se anulan.

</details>

**3. ¿Puede un periodo tener regalía negativa?**

<details><summary>Respuesta</summary>

Sí, si las devoluciones superan los envíos. Suele compensarse con reserva o con periodos posteriores, según el contrato.

</details>

**4. ¿Qué diferencia hay entre recuperar el anticipo y que el libro sea rentable?**

<details><summary>Respuesta</summary>

El anticipo se recupera con la cuenta de regalías; la rentabilidad depende de todos los ingresos y costes de la editorial.

</details>

**5. ¿Cuál es el control más rápido de una serie de liquidaciones?**

<details><summary>Respuesta</summary>

Que la regalía total generada coincida con anticipo aplicado más pagos más reserva pendiente, considerando otros descuentos explícitos.

</details>

**6. ¿Qué pedirías si solo aparece una cifra de «ingresos digitales»?**

<details><summary>Respuesta</summary>

El desglose por formato y canal, las unidades, la base y el porcentaje aplicado.

</details>

**7. ¿Qué es la compensación cruzada?**

<details><summary>Respuesta</summary>

Usar lo generado por una obra para recuperar el anticipo de otra. Aumenta el riesgo de la autora y debe negociarse de forma consciente.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Regalía | royalty | Parte pactada por cada venta |
| Anticipo | advance | Pago a cuenta de regalías futuras |
| Liquidación | royalty statement | Informe periódico de ventas y saldo |
| Ventas netas | net sales | Enviados menos devueltos |
| Reserva | reserve against returns | Retención temporal ante devoluciones |
| Ingreso neto | net receipts | Cobro de la editorial tras deducciones definidas |
| Punto de recuperación | earn out | Momento en que las regalías cubren el anticipo |
| Compensación cruzada | cross-collateralisation | Recuperar un anticipo con ingresos de otra obra |
| Auditoría | audit | Revisión de las cuentas que sustentan el informe |

## Evidencia y criterio de aceptación

La evidencia es una liquidación simulada con ventas, devoluciones, reserva y saldo, con cálculo comentado.

- [ ] Las condiciones de partida están escritas.
- [ ] Hay al menos tres periodos con arrastre.
- [ ] Netos, regalía, reserva y anticipo se calculan de forma repetible.
- [ ] El control global cuadra.
- [ ] Cada línea tiene explicación en lenguaje llano.
- [ ] La consulta es concreta y respetuosa.
- [ ] Las cifras se declaran ficticias.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Cifras sin fórmula o sin contrato de referencia |
| Suficiente | Cálculo correcto de varios periodos, comentado |
| Sólido | Además compara bases, controla el total y señala qué no puede verificarse |

## Límites

No se tratan impuestos, contabilidad de la editorial ni liquidaciones de gestión colectiva. La periodicidad, las reservas y los plazos dependen del contrato y de la ley aplicable; esto no es asesoría legal ni fiscal. Las condiciones de plataformas digitales cambian y hay que verificar su vigencia. Los importes son inventados y no indican lo que se paga en ningún mercado. Tampoco es consejo sobre tus finanzas personales.

Una liquidación contiene datos económicos y personales. No la subas a herramientas externas sin necesidad ni permiso, y si la envías, procura que sea legible: tabla con encabezados, importes alineados y explicación de abreviaturas, accesible también para quien usa lector de pantalla.

### Preguntas frecuentes

#### ¿Tengo que devolver el anticipo si el libro no vende?

Depende del contrato. Muchos prevén que no se devuelve por bajas ventas, y sí en casos de no entrega. Léelo.

#### ¿Por qué el informe llega tan tarde?

Los datos de distribuidores llegan con retraso y el contrato fija un plazo tras el cierre. Si se incumple, pregunta.

#### ¿Cómo sé si me conviene aceptar la compensación cruzada?

Escribe con números qué pasaría si una obra va bien y la otra no, con las cuentas unidas y separadas. Si la diferencia te importa, pide que cada contrato tenga su propio anticipo y su propio saldo. La editorial puede tener razones para pedir lo contrario, como haber arriesgado en un conjunto de libros; escúchalas y decide sabiendo que asumes parte de ese riesgo.

## Fuentes

- John B. Thompson, *Merchants of Culture*, Polity. Qué respalda: la lógica de anticipos y devoluciones en la edición comercial. (ficha confirmada: http://catalogue.bnf.fr/ark:/12148/cb42456652t; consultada el 2026-12-25; contenido no consultado)
- The Society of Authors (Reino Unido), guías sobre liquidaciones de regalías. Qué respalda: partidas habituales y preguntas de verificación. (sin confirmar)
- The Authors Guild (Estados Unidos), modelo de contrato, cláusula de liquidaciones. Qué respalda: las reservas contra devoluciones en las liquidaciones. (verificada: https://go.authorsguild.org/contract_sections/13; consultada el 2026-12-25)
- Thomas Woll, *Publishing for Profit*, Chicago Review Press. Qué respalda: la cuenta de costes e ingresos desde la editorial. (ficha confirmada: http://catalogue.bnf.fr/ark:/12148/cb423120379; consultada el 2026-12-25; contenido no consultado)
- Organización Mundial de la Propiedad Intelectual, materiales sobre derecho de autor en la edición. Qué respalda: la remuneración como parte del acuerdo de explotación. (ficha confirmada: https://www.wipo.int/en/web/copyright/; consultada el 2026-12-25; contenido no consultado)

## Conexiones y siguiente paso

Esta clase completa Contrato de edición y se relaciona con Anticipos y flujo de caja, donde la mirada es la de quien vive de escribir, con Responsable de ventas y distribución, por el origen de envíos y devoluciones, y con Catálogo: planificación y rotación.

Para que haya ventas tiene que haber libro a tiempo. En Calendario de producción aprenderás a calcular hacia atrás desde la fecha de salida.

---

<div align="center">

**[← Clase 21.22](../../21/22/README.md) · [📘 Bloque 21](../../../partes/21-editorial-tradicional-y-cargos.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 21.24 →](../../21/24/README.md)**

[⏮ Bloque 20](../../../partes/20-construccion-integral-de-un-libro.md) · [Bloque 22 ⏭](../../../partes/22-autor-profesional-y-negocio.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
