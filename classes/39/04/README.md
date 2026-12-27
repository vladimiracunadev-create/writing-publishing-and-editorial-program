<div align="center">

# 📗 Clase 39.04 — Consignación, devolución y descuentos

**Bloque 39 · Cadena de suministro, distribución y ventas · clase 4 de 16**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 39.03](../../39/03/README.md) · [📘 Bloque 39](../../../partes/39-cadena-de-suministro-distribucion-y-ventas.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 39.05 →](../../39/05/README.md)**

[⏮ Bloque 38](../../../partes/38-direccion-y-gerencia-editorial.md) · [Bloque 40 ⏭](../../../partes/40-marketing-del-libro-y-comunidad.md)

</div>

---

**Roles que más usan esta parte:** [Gerente comercial y de ventas](../../../roles/gerente-comercial-ventas.md) · [Especialista en preprensa y producción gráfica](../../../roles/especialista-preprensa.md) · [Analista de datos editoriales](../../../roles/analista-datos-editoriales.md) · [Librero/a](../../../roles/librero.md) · [Organizador/a de ferias y festivales](../../../roles/organizador-ferias-festivales.md)

## Antes de empezar

En las clases anteriores viste por qué camino llega un libro al lector, qué hace un distribuidor y cómo decide una librería. Tres palabras han aparecido varias veces sin explicación completa: **consignación**, **devolución** y **descuento**. Ellas determinan cuánto dinero entra, cuándo entra y quién pierde si el libro no encuentra comprador. Aquí las vas a calcular.

Usaremos el caso ficticio de *Huertos en poco espacio*, de la editorial Faro Chico: precio al público de 15.000 u.m., 1.000 ejemplares impresos, de los cuales 600 van al distribuidor. Supondremos un descuento de librería del 40 % del precio al público, un servicio de distribución del 18 %, una regalía del 10 % sobre el precio y un costo de impresión de 3.000 u.m. por ejemplar. Todas las cifras son de ejercicio. No son condiciones de mercado.

Vas a producir `escenarios-ingresos.csv` con su explicación: una simulación de ingresos de una tirada con tres escenarios de devolución y descuento. No necesitas conocimientos contables; basta una hoja de cálculo y paciencia con las restas.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar la diferencia entre venta en firme, venta en firme con devolución y consignación, en términos de pago, riesgo y propiedad del inventario.
2. Calcular el ingreso por ejemplar a partir de descuentos sobre distintas bases.
3. Estimar el efecto de las devoluciones en los ingresos, las regalías y la caja.
4. Construir tres escenarios y declarar sus supuestos.
5. Calcular una provisión prudente para devoluciones y explicar cuándo revisarla.
6. Redactar las condiciones de un acuerdo con una librería sin ambigüedades que cuesten dinero.

## Por qué importa

Una historia frecuente en editoriales pequeñas, contada aquí de forma ficticia, es esta: el primer trimestre se colocan 600 ejemplares, se celebra, se calcula el ingreso multiplicando por el precio que corresponde a la editorial y se gasta en el siguiente libro. Tres trimestres después vuelven 240 ejemplares, con el descuento correspondiente en la liquidación, y la cuenta queda en rojo justo cuando hay que pagar la imprenta del nuevo título. Nadie engañó a nadie. Faltó distinguir lo enviado de lo vendido y prever lo que volvería.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Modalidad | Define cuándo nace la obligación de pago | Decide el riesgo y la caja |
| Descuento | Resta del precio la parte de cada eslabón | Determina el margen por ejemplar |
| Devolución | El ejemplar regresa y revierte el ingreso | Puede borrar el margen y dejar costos |
| Provisión | Se aparta dinero para retornos probables | Evita gastar lo que puede irse |
| Condiciones escritas | Fijan plazos, estados y responsables | Impiden discusiones costosas |

## La idea, paso a paso

### La venta en firme

En una **venta en firme**, la librería compra el ejemplar: el pedido genera una deuda que debe pagarse en el plazo acordado, se venda o no el libro. El riesgo de no vender pasa a la librería. Por eso suele pedir un descuento mayor y pedir menos ejemplares.

Conviene separar dos hechos que a menudo se confunden. Que la venta sea en firme no significa que el pago sea inmediato: puede haber un plazo de treinta, sesenta o más días. Y tampoco significa que no pueda devolverse, porque muchos acuerdos llamados «en firme» incluyen un derecho de devolución. La etiqueta importa menos que las cláusulas.

**Ejemplo.** Una tienda compra diez ejemplares sin derecho a devolución con un 45 % de descuento. Paga 8.250 u.m. por cada uno, 82.500 en total, al vencimiento. Si solo vende cuatro, seguirá debiendo los diez, y es probable que la próxima vez pida menos o que rebaje lo que le sobra, con las consecuencias de precio que correspondan.

### Firme con derecho a devolución

Es una fórmula habitual en muchos mercados del libro. La librería paga el pedido, pero puede devolver ejemplares dentro de ciertos plazos y en buen estado, recibiendo un **abono** o crédito que se descuenta de compras posteriores o de la siguiente liquidación. El proveedor cobra antes y se expone a tener que devolver.

La clave es que el dinero recibido no es todavía definitivo. Contablemente y en la práctica, una parte de ese cobro está en disputa con el futuro. Si la editorial actúa como si ya fuera suyo, se compromete con gastos que dependen de que no haya retornos.

### La consignación

En la **consignación**, se entregan ejemplares para que la librería los venda, y esta paga solo por los que venda. Los demás siguen perteneciendo, en el sentido comercial del acuerdo, a quien los entregó, y pueden retirarse. El riesgo de inventario no se mueve: la librería pone espacio y trabajo, y el proveedor pone los libros y el capital.

La consignación facilita que una tienda pruebe un título desconocido. A cambio, obliga a llevar el control: cuántos hay en cada tienda, cuántos se vendieron, cuándo se liquida y en qué estado regresan. Sin ese control, los ejemplares se pierden por olvido, por rotura o por el paso del tiempo. Quién responde por un robo o un daño en la tienda debe escribirse; la respuesta por defecto depende de la ley aplicable y esto no es asesoría legal.

![Comparación de venta en firme, firme con derecho a devolución y consignación según el momento del pago y quién asume el ejemplar no vendido](../../../assets/diagramas/clases/39-04-1.svg)

La comparación muestra que la diferencia principal entre las tres es el momento en que el dinero se vuelve definitivo. Con ella se entiende que las condiciones se negocian en bloque: más riesgo para quien vende suele ir con más descuento. No es una regla sin excepciones; hay acuerdos mixtos, como una parte en firme y otra en consignación, o plazos de devolución que cambian según la época.

### El descuento y su base

El **descuento** es lo que se resta al precio al público para obtener el precio al que se vende al eslabón siguiente. Un 40 % sobre 15.000 deja un precio de 9.000 para la librería. El nombre no dice nada del reparto entre eslabones: en algunos acuerdos el porcentaje del distribuidor se calcula sobre el precio al público, en otros sobre el precio a librería, y en otros el descuento «total» incluye ambos.

Compara. Un distribuidor cobra «18 % del precio al público»: 2.700 u.m. Otro cobra «30 % del precio a librería», es decir, 30 % de 9.000: también 2.700. Y un tercero ofrece «descuento total del 58 %» que ya incluye la librería: deja 6.300 a la editorial, igual que los anteriores. Tres frases distintas con el mismo resultado. Y la misma frase, «30 %», puede significar 4.500 o 2.700 según la base. Antes de comparar ofertas, tradúcelas todas a unidades de dinero por ejemplar.

Hay además **descuentos por volumen**, por temporada o por campaña, y bonificaciones como el ejemplar adicional gratis por cada cierta cantidad. Ese regalo es un descuento disfrazado: diez pagados y uno de regalo equivale a repartir el ingreso de diez entre once.

### Fórmulas mixtas y descuentos condicionados

Entre los modelos puros hay combinaciones. Una librería puede tomar cinco ejemplares en firme y diez en consignación, de modo que comparte una parte del riesgo y obtiene un descuento intermedio. Otra puede empezar en consignación y pasar a firme cuando el título demuestre que rota. También hay condiciones que cambian con la fecha: devolución amplia durante la temporada de lanzamiento y más restringida después.

El **descuento por pronto pago** premia a quien paga antes del vencimiento. Si ofreces un 2 % por pagar a diez días en lugar de sesenta, renuncias a 180 u.m. por cada 9.000 cobradas a cambio de recibir el dinero cincuenta días antes. Solo tiene sentido si ese adelanto te ahorra un costo mayor, por ejemplo un crédito caro o el aplazamiento de una reimpresión que ya no puede esperar. Calcúlalo en vez de ofrecerlo por cortesía.

El **descuento escalonado** aumenta con la cantidad: cierto porcentaje hasta nueve ejemplares y otro mayor desde diez. Puede animar pedidos más grandes, pero cuidado con su interacción con las devoluciones: si la tienda pide diez solo para alcanzar el escalón y devuelve cuatro, habrás dado mejor precio y recibido además un retorno. Algunos acuerdos prevén recalcular el descuento según la cantidad finalmente retenida; si no está escrito, no lo des por hecho.

La regla para cualquier fórmula es la misma: tradúcela a dinero, momento y riesgo, y comprueba que la persona que la administra en tu editorial pueda registrarla sin memoria prodigiosa. Una condición brillante que nadie sabe aplicar termina en errores de facturación.

### El control de una consignación

La consignación vive de su registro. Para cada tienda y título necesitas una línea con la fecha de entrega, la cantidad, las ventas informadas, los retiros y el saldo teórico. El **saldo teórico** es lo entregado menos lo vendido menos lo retirado. De vez en cuando hay que compararlo con el **conteo físico**, porque las diferencias aparecen: un ejemplar vendido y no anotado, uno prestado al personal, uno extraviado o dañado.

Cuando el conteo no coincide, conviene una regla pactada de antemano. Una posible es que la tienda pague como vendidos los faltantes; otra, que se compartan; otra, que se analice caso por caso. Ninguna es automática. Lo peor es descubrirlo un año después, cuando nadie recuerda nada. Una revisión periódica, por ejemplo cada trimestre, mantiene las diferencias pequeñas y explicables.

Hay además una consecuencia contable y tributaria: la emisión de documentos en una entrega en consignación y en la venta posterior tiene reglas en cada país. Pregunta a un contador antes de la primera entrega, no después.

### El ingreso por ejemplar y lo que sale de él

Con los supuestos del caso, el ingreso de la editorial por ejemplar vendido es 15.000 menos 6.000 de librería menos 2.700 de distribución: 6.300 u.m. De ahí la regalía de 1.500 deja 4.800. Luego viene la impresión, que no se paga por ejemplar vendido sino por ejemplar fabricado: 3.000 por cada uno de los 600 destinados al distribuidor, o sea 1.800.000 en total.

Para que la colocación de esos 600 recupere la impresión, sin contar edición ni estructura, hacen falta 1.800.000 divididos entre 4.800: 375 ejemplares vendidos. Ese es el primer **punto de equilibrio** del canal. Si se venden menos, el canal pierde; si se venden más, contribuye a pagar lo demás.

### La devolución

Una **devolución** es el retorno de ejemplares no vendidos, o defectuosos, desde el punto de venta al proveedor, según las condiciones pactadas. Desde la óptica del ingreso, la venta que se había anotado se revierte. Desde la óptica de la operación, el libro vuelve con un viaje pagado por alguien, ocupa bodega y quizá ya no se pueda vender como nuevo.

![Secuencia de cinco momentos de un ejemplar que se envía a una tienda, no se vende y regresa a la editorial con sus costos](../../../assets/diagramas/clases/39-04-2.svg)

El recorrido muestra que el retorno tiene costos en cada paso, aunque el libro no genere ingreso. La conclusión es que una devolución es peor que no haber enviado el ejemplar. No implica que haya que evitar siempre la devolución: sin esa posibilidad muchas tiendas no aceptarían libros nuevos. El objetivo es colocar cantidades sensatas.

La **tasa de devolución** se calcula dividiendo los ejemplares devueltos por los enviados. Es una cifra que se conoce tarde. A los tres meses de un lanzamiento, una tasa del 5 % puede ser solo el comienzo. Por eso conviene seguir cada tirada o cada colocación durante un periodo largo y no confundir la tasa provisional con la final.

### Tres escenarios

Un **escenario** es un conjunto coherente de supuestos para ver qué ocurriría. No es una predicción. Para *Huertos* con 600 ejemplares colocados, y suponiendo que al final del periodo cada ejemplar o se vendió o volvió, construimos tres.

**Escenario A, favorable:** devolución del 15 % y descuento de librería del 40 %. Se venden 510. Ingreso: 510 por 6.300, igual a 3.213.000 u.m. Regalías: 765.000. Impresión: 1.800.000. Resultado del canal: 648.000. Si cada devolución cuesta 400 u.m. de transporte y manipulación, los 90 retornos restan 36.000 y quedan 612.000.

**Escenario B, intermedio:** devolución del 30 % con el mismo descuento. Se venden 420. Ingreso: 2.646.000. Regalías: 630.000. Impresión: 1.800.000. Resultado: 216.000, o 144.000 tras los 72.000 de retornos.

**Escenario C, adverso:** devolución del 30 % y descuento de librería del 50 %, por una campaña exigida por una cadena. El ingreso por ejemplar baja a 4.800 u.m. Con 420 vendidos son 2.016.000. Regalías: 630.000. Impresión: 1.800.000. Resultado: una pérdida de 414.000, que llega a 486.000 con los retornos.

La lección no está en las cifras, sino en la sensibilidad: pasar de A a B reduce el resultado en tres cuartas partes sin cambiar el precio ni el costo, y el descuento adicional lo vuelve negativo. Quien solo presupuesta el escenario A se expone a una sorpresa previsible.

![Cuatro cuadrantes que cruzan descuento bajo o alto con devolución baja o alta y muestran cómo cambia el resultado del título](../../../assets/diagramas/clases/39-04-3.svg)

El cuadro ayuda a situar cualquier oferta antes de calcularla: pregunta en qué cuadrante probable cae. Sostiene que descuento y devolución se combinan y no se suman de forma simple. Deja de valer como herramienta de decisión cuando hay costos fijos grandes o un canal que mueve poco volumen; entonces manda la tabla numérica.

### La provisión para devoluciones

Una **provisión** es una parte del ingreso que se aparta porque probablemente habrá que devolverla. No es una multa ni un gasto extra, sino una forma de no gastar lo que aún no es seguro. Si Faro Chico cobra por 600 ejemplares colocados, 3.780.000 u.m., y estima un retorno del 25 %, debería apartar 945.000 y considerar disponible 2.835.000, antes de regalías y otros pagos.

¿Cómo estimar el porcentaje? Con datos propios de libros parecidos, si existen; con la experiencia declarada por el distribuidor, anotando su fuente; o, a falta de ambos, con un supuesto prudente escrito como tal. La provisión se revisa cada periodo: si las ventas confirmadas avanzan, se libera una parte; si las devoluciones suben, se amplía. El tratamiento contable y fiscal formal de las provisiones tiene reglas propias en cada país; consulta a un profesional.

### El calendario: caja frente a resultado

Un mismo escenario puede ser rentable y, a la vez, dejar sin dinero. Supón que la imprenta cobra la mitad al encargar y la mitad a la entrega, y que las liquidaciones del distribuidor llegan cuatro meses después del cierre del periodo. La editorial ha pagado 1.800.000 antes de recibir un solo peso. Por eso, junto al escenario de resultado, construye un calendario mensual de entradas y salidas. El mes en que el saldo acumulado es más bajo es la cantidad que necesitas financiar.

### La regalía también se ajusta

Si la autora cobra por ejemplar vendido, la devolución reduce la regalía. Si se le paga un anticipo sobre regalías futuras, los ejemplares devueltos quedan sin cubrirlo. Muchos contratos prevén que se retenga una parte de la regalía como reserva contra devoluciones; debe estar escrito, con porcentaje y plazo de liberación. Sin eso, la editorial puede haber pagado regalías por ventas que se anularon y la autora recibir luego un saldo negativo que no esperaba. La clase Liquidaciones y auditoría de regalías, del bloque de derechos, trata el control de esos informes.

### Ejemplares defectuosos, dañados y no vendibles

No todo retorno es igual. Un **defecto de fabricación**, como páginas en blanco, pliegos repetidos o un lomo que se abre, es responsabilidad que la editorial puede reclamar a la imprenta si conserva la prueba: fotografías, cantidad afectada, lote y fecha de recepción. Un **daño de transporte** se reclama a quien transportaba o a su seguro, casi siempre dentro de un plazo breve desde la entrega. Un **desgaste en tienda**, como una cubierta marcada por el sol o por el uso, es el caso más discutido, y por eso conviene definir de antemano qué se considera vendible.

Cada categoría debe registrarse por separado. Si todas entran en la casilla de «devoluciones», la editorial no sabrá si el problema es la demanda, el embalaje, la imprenta o la tienda, y aplicará el remedio equivocado. Un aumento de retornos dañados pide revisar las cajas; un aumento de retornos en buen estado pide revisar las cantidades colocadas. Los ejemplares con defectos menores pueden venderse como tales en una feria, con aviso claro al comprador, si la normativa de precio y de consumo lo permite.

### Las condiciones que hay que escribir

Un acuerdo claro responde a preguntas concretas. ¿Qué modalidad es? ¿Qué descuento y sobre qué base? ¿Cuál es el plazo de pago y desde cuándo se cuenta? ¿Hasta cuándo se puede devolver, contado desde qué fecha? ¿En qué estado deben llegar los ejemplares y quién decide si son vendibles? ¿Quién paga el transporte de ida y de vuelta? ¿Cómo se registra el daño o la pérdida en tienda? ¿Qué pasa al cerrar la relación?

Las condiciones comerciales cambian con el país, el acuerdo y la época. Verifica la vigencia de cada una y anota la fecha. No tomes los porcentajes de esta clase como referencia de ninguna librería.

### Reducir devoluciones sin frenar la venta

Se puede actuar antes, durante y después. **Antes**, colocar según demanda plausible y no según optimismo, y evitar que un descuento alto empuje pedidos grandes que nadie venderá. **Durante**, seguir ventas por tienda, reponer donde rota y mover ejemplares de donde no. **Después**, decidir qué hacer con lo vuelto: reingresar al stock lo que esté en buen estado, ofrecer en ferias lo que se permita, donar con criterio o reciclar. Destruir ejemplares es una decisión con costos y con dimensión ambiental que se discute en Trazabilidad y sostenibilidad logística.

### El calendario de caja en una tabla

Veamos cómo se construye el calendario con el caso. Supongamos la impresión de los 1.000 ejemplares, 3.000.000 u.m., pagada la mitad en el mes 1 y la mitad en el mes 2. La edición, 1.500.000, se paga entre los meses 0 y 1. Las ventas directas empiezan a ingresar en el mes 3, unas 900.000 en los meses 3 a 6 en total. El distribuidor liquida en los meses 6, 9 y 12, con 1.000.000, 900.000 y 600.000 antes de retornos.

El saldo acumulado parte en 1.500.000 negativos en el mes 0, baja a 3.000.000 en el mes 1 y a 4.500.000 en el mes 2. Desde ahí sube lentamente: tras las ventas directas queda en 3.600.000 negativos, en el mes 6 en 2.600.000, en el mes 9 en 1.700.000 y en el mes 12 en 1.100.000. A un año, el título todavía no ha devuelto lo invertido, aunque pueda hacerlo después.

Nada de esto significa que sea un mal libro. Significa que la editorial necesita disponer de unos 4.500.000 u.m. durante meses, y que si planea otro título en el mes 3 tendrá que financiarlo aparte. Dibujar el saldo acumulado cambia preguntas como «¿publicamos dos libros a la vez?» de una cuestión de entusiasmo a una de dinero disponible. Si hay devoluciones, réstalas del mes en que se descuenten, no del mes en que se envió el libro.

### Comparar propuestas que parecen iguales

Dos librerías piden «40 %». Una compra en firme y paga a treinta días; la otra lo toma en consignación y liquida cada seis meses. El porcentaje idéntico esconde riesgos y cajas opuestos. Para compararlas, calcula para cada una el ingreso esperado, ponderando cuánto crees que venderás, y el momento en que lo cobrarás. No hace falta finanzas sofisticadas: una línea por mes y una columna por tienda muestran la diferencia.

## Ejemplo guiado

### Caso 1: el trimestre que se volvió negativo

Todo es ficticio.

**Situación.** En el primer trimestre, Faro Chico envió 600 ejemplares al distribuidor, quien facturó a librerías y le liquidó como si fueran ventas en firme con derecho a devolución: 3.780.000 u.m. La editorial pagó regalías sobre 600, es decir, 900.000, e invirtió el resto en el siguiente título.

**El retorno.** En el tercer trimestre volvieron 240. El distribuidor descontó 1.512.000 de la liquidación, pero las ventas nuevas de ese trimestre fueron solo 50 ejemplares, o 315.000. El saldo quedó en 1.197.000 en contra.

**Paso 1, identificar el error.** No fue el retorno, que estaba permitido, sino tratar el primer pago como definitivo y no registrar colocados frente a vendidos.

**Paso 2, reconstruir.** Colocados 600; devueltos 240; vendidos netos al cierre, 360 más 50 de reposiciones, según el detalle que la editorial pidió.

**Paso 3, corregir.** Desde ahora se provisiona el 30 % de cada cobro, se paga la regalía sobre ventas netas con reserva escrita y se exige reporte por título.

**Paso 4, mensaje a la autora**, como muestra ficticia:

> «Elisa: parte de lo que te liquidamos en el primer trimestre correspondía a ejemplares que las librerías devolvieron después. Te enviamos el detalle por periodo. En adelante retendremos una reserva del porcentaje que acordemos y la liberaremos cuando las ventas queden confirmadas».

El mensaje es honesto, muestra datos y propone una regla, pero la regla solo vale si el contrato lo permite o si las partes la acuerdan por escrito.

### Caso 2: la condición que faltaba

Cláusula ficticia: «Se aceptan devoluciones». Faltan plazo, estado, transporte y forma de abono. Una librería podría devolver a los dos años ejemplares descoloridos, a cargo de la editorial. Una redacción mejor, que un profesional debe revisar: «Se aceptan devoluciones de ejemplares en estado vendible dentro de los doce meses siguientes a la entrega; el transporte lo paga quien devuelve; el abono se aplica en la liquidación del periodo de recepción».

### Caso 3: negociar la exigencia de una cadena

Situación inventada. Librerías Andén ofrece colocar 120 ejemplares de *Huertos* en sus tiendas si la editorial acepta un descuento del 50 % en lugar del 40 %, con devolución libre durante nueve meses.

**Paso 1, calcular el ingreso por ejemplar.** Con 50 % de librería y 18 % de distribución, la editorial recibe 4.800 u.m., y tras la regalía, 3.300. Con 40 % recibiría 6.300 y 4.800.

**Paso 2, estimar ventas netas.** La editorial no tiene datos propios de la cadena. Plantea tres supuestos: devolución del 20, 40 y 60 %. Las ventas netas serían 96, 72 y 48 ejemplares.

**Paso 3, calcular el aporte.** Los 120 ejemplares cuestan 360.000 en impresión. Con el 20 % de retorno, el aporte antes de retornos es 96 por 3.300, 316.800: ya es negativo, menos 43.200. Con 40 %, 237.600 frente a 360.000: pierde 122.400. Con 60 %, pierde 201.600.

**Paso 4, compararlo con la alternativa.** Si esos ejemplares se quedaran en bodega no costarían más, porque ya están impresos, pero tampoco ingresarían. La pregunta correcta cambia según si la tirada ya existe. Si la impresión es un costo hundido, cada ejemplar vendido a 3.300 netos de regalía aporta algo que no habría de otro modo, menos el costo de envío y retorno. Si hay que imprimirlos para este pedido, el aporte debe cubrir los 3.000 de cada ejemplar fabricado.

**Paso 5, proponer.** La editorial responde, como muestra ficticia:

> «Podemos entregar 60 ejemplares al 45 % con devolución a seis meses y revisar a los tres meses para reponer según ventas».

La contraoferta limita el inventario expuesto y compra información. El caso enseña dos cosas: el costo hundido y el costo nuevo no se analizan igual, y una cantidad menor con revisión puede ser mejor que una grande que impresiona.

## Práctica

### Taller: simulación con tres escenarios

**Materiales.** Hoja de cálculo; datos de tu título real o simulado; las fichas de librerías de la clase anterior.

**Tiempo.** Unos 90 minutos.

1. **Supuestos (15 min).** Escribe en una pestaña precio, costo por ejemplar, tirada, ejemplares por canal, descuentos, regalía y costo de un retorno, cada uno como «supuesto» o «verificado» con fecha.
2. **Ingreso por ejemplar (10 min).** Calcúlalo en una celda referida a los supuestos.
3. **Tres escenarios (25 min).** Favorable, intermedio y adverso, variando devolución y descuento.
4. **Punto de equilibrio (10 min).** Ejemplares vendidos netos para recuperar impresión y edición.
5. **Calendario (20 min).** Entradas y salidas por mes durante un año, con el saldo acumulado.
6. **Provisión (10 min).** Decide un porcentaje, justifícalo y di cuándo lo revisarás.

**Entregables.** `escenarios-ingresos.csv` (o la hoja equivalente) y `supuestos.md` con una página que explique qué escenario usarás para decidir y por qué.

### Comprobación

Cambia un supuesto, por ejemplo el descuento, y verifica que todos los totales se actualizan solos. Si tienes que reescribir cifras a mano, la hoja tiene un error esperando.

## Ejercicios

### 1. Traducir descuentos

Con precio 12.000, traduce a u.m. por ejemplar: a) 40 % de librería y 20 % de distribución sobre precio al público; b) 40 % de librería y 30 % del precio a librería para el distribuidor.

**Criterio de aceptación:** ingreso final de la editorial en ambos casos. **Solución:** a) 12.000 − 4.800 − 2.400 = 4.800; b) precio a librería 7.200, distribuidor 2.160, editorial 5.040.

### 2. Punto de equilibrio

Si la edición costó 1.500.000 y la impresión 3.000.000 por 1.000 ejemplares, con 4.800 u.m. de margen tras regalía, ¿cuántos vendidos netos cubren ambos?

**Criterio:** muestra la división. **Solución:** 4.500.000 entre 4.800 son 937,5: hacen falta 938 de 1.000. El dato avisa que con este canal el título casi no tiene holgura, y obliga a pensar en precio, tirada u otros canales.

### 3. Bonificación

Una tienda paga diez ejemplares y recibe uno gratis con 40 % de descuento. ¿Cuál es el descuento real por ejemplar?

**Criterio:** porcentaje con cálculo. **Solución:** se cobran 90.000 por 11 ejemplares cuyo precio total es 165.000: el descuento efectivo es cerca del 45,5 %.

### 4. Saldo mensual

Imprenta paga 1.800.000 en el mes 1; el distribuidor liquida 1.200.000 en el mes 5 y 1.000.000 en el mes 8. ¿Cuál es el saldo más bajo?

**Criterio:** serie acumulada. **Solución:** el saldo es −1.800.000 entre los meses 1 y 4; ese es el dinero que hay que tener disponible, aunque el resultado final sea positivo.

### 5. Redacta la condición

Escribe en cinco líneas las condiciones de una consignación para una tienda nueva.

**Criterio:** incluye descuento, liquidación, plazo de revisión, daños y retiro. **Pista:** define desde qué fecha se cuenta cada plazo.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Ingreso inflado | Se cuentan colocados como vendidos | Separar columnas y confirmar con reportes |
| Comparaciones engañosas | Porcentajes sobre bases distintas | Traducir todo a dinero por ejemplar |
| Solo un escenario | Optimismo presupuestario | Calcular también uno adverso |
| Saldo negativo en liquidación | Sin provisión | Apartar un porcentaje y revisarlo |
| Disputas por daños | No se definió el estado vendible | Escribirlo y fotografiar la entrega |
| Regalías pagadas de más | Sin reserva contra retornos | Pactarla en el contrato |

El error más grave es gastar el dinero provisional. Todos los demás pueden detectarse al conciliar; este se manifiesta cuando ya no hay con qué corregirlo. El segundo es comparar porcentajes sin base: es la forma más fácil de elegir la oferta peor creyendo que es la mejor, porque el número más pequeño puede aplicarse a una cantidad mayor.

## Autoevaluación

**1. ¿En qué se diferencia la consignación de la venta en firme con devolución?**

<details><summary>Respuesta</summary>

En la consignación se paga solo lo vendido; en la firme con devolución se paga el pedido y luego se abona lo que vuelve. El flujo de dinero y el riesgo de impago son distintos.

</details>

**2. ¿Por qué un 30 % puede significar dos cifras distintas?**

<details><summary>Respuesta</summary>

Porque depende de la base: sobre el precio al público o sobre el precio a librería. Hay que pedir la definición por escrito.

</details>

**3. ¿Qué costos genera un ejemplar devuelto además de la venta anulada?**

<details><summary>Respuesta</summary>

Transporte, manipulación, revisión, bodega y posible pérdida por daño, más la regalía que haya que ajustar.

</details>

**4. ¿Para qué sirve una provisión?**

<details><summary>Respuesta</summary>

Para no comprometer dinero que probablemente habrá que revertir por devoluciones. Se estima, se declara su base y se revisa.

</details>

**5. ¿Por qué el escenario adverso del caso da pérdida aunque se venden 420 ejemplares?**

<details><summary>Respuesta</summary>

Porque el descuento mayor reduce el ingreso por ejemplar a 4.800 y el costo de impresión de los 600 ya está pagado; regalías y retornos completan la diferencia.

</details>

**6. ¿Qué diferencia hay entre resultado y caja?**

<details><summary>Respuesta</summary>

El resultado compara ingresos y gastos totales; la caja mira cuándo entra y sale el dinero. Un título rentable puede exigir financiamiento durante meses.

</details>

**7. ¿Qué condiciones mínimas pondrías en una devolución?**

<details><summary>Respuesta</summary>

Plazo y desde cuándo, estado de los ejemplares, quién paga transporte, forma de abono y quién decide si el libro es vendible.

</details>

**8. ¿Es la tasa de devolución a los tres meses la definitiva?**

<details><summary>Respuesta</summary>

No. Las devoluciones pueden seguir llegando durante mucho tiempo, así que es un valor provisional.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Venta en firme | firm sale | Compra que obliga a pagar el pedido según el plazo acordado. |
| Consignación | consignment | Entrega en la que se paga lo vendido y se puede retirar lo restante. |
| Abono | credit note | Documento o crédito que revierte total o parcialmente un cobro. |
| Tasa de devolución | return rate | Ejemplares devueltos divididos por ejemplares enviados. |
| Provisión | reserve for returns | Dinero apartado por retornos probables. |
| Punto de equilibrio | break-even point | Ventas netas necesarias para recuperar los costos considerados. |
| Venta neta | net sales | Ventas después de restar devoluciones. |
| Escenario | scenario | Conjunto coherente de supuestos para calcular un resultado posible. |

## Evidencia y criterio de aceptación

El artefacto es `escenarios-ingresos.csv` con `supuestos.md`: simulación de ingresos de una tirada con tres escenarios de devolución y descuento.

Lista de verificación:

- Cada supuesto está declarado como tal o fechado como verificado.
- Los descuentos están traducidos a dinero por ejemplar.
- Hay tres escenarios que cambian devolución y descuento.
- Aparecen regalías, impresión y costo de los retornos.
- Se calcula el punto de equilibrio.
- Hay un calendario de caja y una provisión justificada.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Cálculo | Totales escritos a mano | Fórmulas correctas y rastreables | Sensibilidad de cada supuesto |
| Escenarios | Uno solo o casi iguales | Tres coherentes | Incluye un caso adverso creíble y su respuesta |
| Caja | No aparece | Calendario básico | Identifica el máximo de financiamiento |

## Límites

El modelo supone que al final del periodo cada ejemplar o se vendió o volvió, algo que la realidad no cumple: queda stock en tiendas durante meses. No incluye impuestos, cambio de moneda, costos financieros ni reimpresiones. Las reglas contables, tributarias y contractuales dependen de la normativa aplicable y no hay aquí asesoría legal ni contable.

Las condiciones comerciales varían y cambian; verifica su vigencia. Si usas inteligencia artificial para construir fórmulas, revisa cada una con un ejemplo calculado a mano y declara el uso. Los datos de ventas de librerías son confidenciales en muchos acuerdos; no los publiques sin permiso.

### ¿Cómo sé si una devolución se está acercando?

No siempre se puede saber, pero hay señales: un título que dejó de pedir reposición, tiendas que informan pocas ventas pese a tener ejemplares, el final de una temporada o el cambio de campaña en una cadena. Preguntar por las existencias en tienda cada cierto tiempo permite ampliar la provisión antes de recibir las cajas. También puedes ofrecer alternativas antes de que devuelvan, como mover ejemplares a una tienda donde el libro sí rota, si el acuerdo y el proveedor lo permiten.

### ¿Qué hago si la liquidación descuenta retornos que no reconozco?

Pide el detalle por título, fecha, tienda y estado de los ejemplares, y compáralo con tu registro de envíos. Haz la consulta por escrito y dentro del plazo de reclamo que tenga el acuerdo, si lo tiene. No des por hecho que hay mala fe: un identificador mal cargado puede atribuirte libros de otra edición.

### ¿Debo rechazar siempre las devoluciones?

No. Rechazarlas puede impedir que tu libro entre en la tienda. Lo sensato es pactar condiciones claras y colocar con moderación.

### ¿Qué porcentaje de devolución es normal?

Depende del mercado, del género, de la época y del canal. No des por buena una cifra sin fuente; usa la de tus datos cuando los tengas.

## Fuentes

- Giles Clark y Angus Phillips, *Inside Book Publishing*, varias ediciones. Qué respalda: la existencia de ventas con derecho a devolución y su efecto en el negocio (sugerida, no consultada en esta versión).
- John B. Thompson, *Merchants of Culture*, 2010. Qué respalda: el peso de descuentos y devoluciones en la economía editorial (sugerida, no consultada en esta versión).
- CERLALC, estudios sobre comercio del libro en Iberoamérica. Qué respalda: contexto de las prácticas comerciales de la región (sugerida, no consultada en esta versión).
- International Publishers Association, informes y notas sobre el mercado editorial. Qué respalda: la discusión internacional sobre las devoluciones (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Esta clase da cifras a lo que viste en Distribuidores y mayoristas y en Librerías: independientes, cadenas y online. La provisión y el calendario reaparecen en Gestión de stock y reimpresiones y en el bloque Datos, analítica y economía editorial. Las regalías y sus reportes se profundizan en Liquidaciones y auditoría de regalías.

El siguiente paso es Logística y almacenaje. Cada ejemplar que sale y cada uno que vuelve tiene un costo físico que aquí redujimos a una cifra supuesta de 400 u.m. En la próxima clase calcularás de dónde sale y cuánto puede pesar. Guarda `escenarios-ingresos.csv`: cambiarás ese supuesto por un cálculo.

---

<div align="center">

**[← Clase 39.03](../../39/03/README.md) · [📘 Bloque 39](../../../partes/39-cadena-de-suministro-distribucion-y-ventas.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 39.05 →](../../39/05/README.md)**

[⏮ Bloque 38](../../../partes/38-direccion-y-gerencia-editorial.md) · [Bloque 40 ⏭](../../../partes/40-marketing-del-libro-y-comunidad.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
