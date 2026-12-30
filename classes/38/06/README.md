<div align="center">

# 📗 Clase 38.06 — Punto de equilibrio y tirada

**Bloque 38 · La editorial como empresa · clase 6 de 24**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 38.05](../../38/05/README.md) · [📘 Bloque 38](../../../partes/38-la-editorial-como-empresa.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 38.07 →](../../38/07/README.md)**

[⏮ Bloque 37](../../../partes/37-propiedad-intelectual-y-derechos.md) · [Bloque 39 ⏭](../../../partes/39-direccion-y-gerencia-editorial.md)

</div>

---

**Roles que más usan esta parte:** [Editor/a de adquisiciones](../../../roles/editor-adquisiciones.md) · [Editor/a de colección o serie](../../../roles/editor-coleccion.md) · [Gerente / director/a editorial](../../../roles/gerente-editorial.md) · [Gerente comercial y de ventas](../../../roles/gerente-comercial-ventas.md) · [Publisher y fundador/a de microeditorial](../../../roles/publisher-microeditor.md) · [Productor/a audiovisual y escénico](../../../roles/productor-audiovisual-escenico.md)

## Antes de empezar

En Costos de producción de un libro separaste los costos fijos de los variables. En Precio de venta y márgenes calculaste cuánto cobra la editorial y cuánto deja cada ejemplar vendido. Hoy unes ambas cosas para responder una pregunta muy concreta: ¿cuántos ejemplares hay que vender para no perder? Necesitas tus tablas `costos.csv` y `reparto.md`.

El caso es el mismo ensayo de Editorial Arrayán, «Cuadernos del estero», ficticio. Los datos, inventados y en unidades monetarias (um), son: fijos del título, 3.000; impresión, 2,60 por ejemplar con 500, 2,00 con 1.000 y 1,70 con 2.000; logística de 0,40 por ejemplar vendido; precio de 12, del que la editorial cobra 5,40 en librería; y regalía del 10 % del precio, 1,20.

Vas a producir `equilibrio.csv`: una hoja de cálculo con el punto de equilibrio de un título para tres tiradas y un análisis escrito. La hoja alimentará Flujo de caja editorial, porque el equilibrio dice cuánto vender y el flujo dice cuándo llega el dinero.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Definir el punto de equilibrio y explicar qué pregunta responde y cuál no.
2. Calcularlo en unidades y en ingresos, con y sin tirada ya pagada.
3. Comparar tres tiradas por su equilibrio, su inversión y su riesgo.
4. Calcular el efecto de cambiar precio, costos, canal o apoyo sobre el equilibrio.
5. Traducir el equilibrio en un porcentaje de la tirada y en un plazo creíble.
6. Elegir una tirada con una razón escrita y un criterio de reimpresión.

## Por qué importa

La intuición dice que, si vendes todo, ganas. No siempre. En el caso del ensayo, imprimir 500 ejemplares y venderlos todos en librería deja una pérdida, porque ni toda la tirada alcanza a cubrir los fijos. Y la intuición contraria, imprimir mucho para que salga barato, es peor: el costo por ejemplar baja en la tabla mientras el dinero invertido sube.

El punto de equilibrio obliga a mirar el número de lectores que hacen falta, y ese número sí se puede discutir: ¿hay quinientas personas en este circuito?, ¿mil?, ¿cuánto tardarían en comprar? Sirve para elegir la tirada, no solo para predecir.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Equilibrio | Ventas donde ingresos igualan costos | Marca el umbral entre perder y ganar |
| Contribución | Lo que deja cada venta tras sus costos | Es el divisor del cálculo |
| Tirada pagada | Impresión que se gasta se venda o no | Sube el umbral cuando imprimes más |
| Margen de seguridad | Distancia entre ventas esperadas y umbral | Muestra cuánto se puede fallar |
| Plazo | Tiempo en que se venderían esos ejemplares | Afecta caja y almacén |

## La idea, paso a paso

### Qué es el punto de equilibrio

El **punto de equilibrio** es el nivel de ventas en el que los ingresos igualan los costos del título. Por debajo, el libro pierde; por encima, gana. No es una meta ni un pronóstico: es un umbral. Nada asegura que lo alcances; solo dice dónde está.

Hay que aclarar qué costos se incluyen. Lo habitual en un título es contar los fijos del título, los variables y la regalía. Los costos estructurales de la editorial, como sueldos generales y arriendo, pueden añadirse prorrateados o dejarse para el presupuesto anual. Di cuál usas, porque el umbral cambia mucho.

### La contribución, el divisor de todo

Cada ejemplar vendido aporta un ingreso y genera costos que no existirían sin esa venta. La diferencia es la **contribución**: lo que queda para cubrir lo que ya se gastó.

En librería, la editorial cobra 5,40 um. De ahí resta la regalía, 1,20, y la logística, 0,40. La contribución antes de la impresión es 3,80 um. La impresión merece un tratamiento aparte, porque depende de cómo se produzca.

### Primera forma: la impresión como costo por venta

Si cada venta paga su propio ejemplar, como ocurre en la impresión bajo demanda o en un cálculo simplificado, se resta también la impresión. Con 2,00 um por ejemplar, la contribución es 3,80 − 2,00 = 1,80. El equilibrio es:

> &emsp;equilibrio = costos fijos / contribución por ejemplar = 3.000 / 1,80 ≈ 1.667 ejemplares

Se redondea hacia arriba, porque no se vende una fracción de libro. Esta forma sirve cuando el costo de imprimir crece con cada venta y no hay inventario pagado de antemano.

### Segunda forma: la tirada ya pagada

En una tirada tradicional, la imprenta se paga completa, se vendan o no los libros. Entonces la impresión pertenece a lo que ya se gastó, junto con los fijos, y cada venta solo resta la regalía y la logística:

> &emsp;equilibrio = (costos fijos + impresión de toda la tirada) / (neto − regalía − logística)

Para 1.000 ejemplares: (3.000 + 2.000) / 3,80 = 1.316 ejemplares. Es decir, hay que vender más libros de los que existen. El título no puede alcanzar el equilibrio solo por librería.

![Comparación entre el equilibrio con la impresión como costo por venta y el equilibrio con la tirada ya pagada por completo](../../../assets/diagramas/clases/38-06-2.svg)

La comparación muestra que la misma cifra de costos produce dos umbrales según cuándo se gaste la impresión. Para una tirada pagada, la forma correcta es la segunda. La primera fórmula no deja de ser útil: indica el umbral al que tendería el libro si pudieras reimprimir a pedido sin costo de arranque, algo que casi nunca se cumple del todo.

### Tres tiradas, tres umbrales

Aplica la segunda forma a las tres tiradas:

| Tirada | Fijos | Impresión | Total a recuperar | Equilibrio | % de la tirada |
| --- | --- | --- | --- | --- | --- |
| 500 | 3.000 | 1.300 | 4.300 | 1.132 | 226 % |
| 1.000 | 3.000 | 2.000 | 5.000 | 1.316 | 132 % |
| 2.000 | 3.000 | 3.400 | 6.400 | 1.685 | 84 % |

Se calcula con contribución de 3,80 um y se redondea hacia arriba. Fíjate en lo que dice la tabla. Con 500 es imposible, porque necesitas vender más del doble de lo impreso. Con 1.000 también. Con 2.000 es posible en el papel, pero exige vender el 84 %, casi 1.700 ejemplares de un ensayo local, y gastar 6.400 um antes de vender el primero.

El resultado sorprende: la tirada que «más sale» no es la que conviene, y la que parece prudente no puede equilibrarse. Ambas cosas indican que el problema está en el precio, los costos, los canales o el apoyo, y no en la tirada.

### Equilibrio en ingresos

Se puede expresar el umbral en dinero. Es el número de ejemplares multiplicado por el neto que cobra la editorial. En la tirada de 2.000: 1.685 × 5,40 = 9.099 um de ventas netas. Si prefieres en precio al público, 1.685 × 12 = 20.220 um. Las dos cifras describen lo mismo desde lados distintos; di cuál usas, porque se diferencian mucho.

![Secuencia de cinco pasos para obtener el punto de equilibrio: separar costos, calcular neto, restar costos por venta, dividir y contrastar con la demanda](../../../assets/diagramas/clases/38-06-1.svg)

La secuencia resume el método: separar, calcular, restar, dividir y contrastar. El último paso es el que más se omite. Un número de ejemplares no significa nada hasta que lo comparas con lectores posibles y plazos. La secuencia deja de valer si se aplica mecánicamente a un catálogo de encargos, donde el ingreso se pacta y la pregunta es si el precio cubre el costo.

### Qué mueve el umbral

Hay cuatro palancas, y conviene moverlas de a una para entender su efecto.

**Precio.** Con 15 um, la editorial cobra 6,75 y la regalía es 1,50, así que la contribución es 6,75 − 1,50 − 0,40 = 4,85. Con 1.000 ejemplares: 5.000 / 4,85 = 1.031. Sigue por encima de la tirada. Con 2.000: 6.400 / 4,85 = 1.320. Subir el precio baja el umbral, pero puede bajar las ventas.

**Costos fijos.** Si recortas 500 um de fijos sin dañar la calidad, el umbral de 1.000 baja de 1.316 a (4.500 / 3,80) = 1.185. Útil, insuficiente.

**Canal.** Una venta directa en feria deja 12 − 1,20 − 0,40 − 1,00 = 9,40 um, casi dos veces y media la contribución de librería. Cada venta directa sustituye unas 2,5 de librería en términos de contribución.

**Apoyo.** Un fondo o una fundación que aporte 2.000 um reduce lo que hay que recuperar. Con 1.000 ejemplares: (5.000 − 2.000) / 3,80 = 790. Ahora sí es alcanzable, al 79 % de la tirada.

### Mezclar canales

En la realidad se vende por varios canales con contribuciones distintas. Para calcular, supón una **mezcla** y usa la contribución media ponderada. Si el 80 % va a librería a 3,80 y el 20 % a venta directa a 9,40, la media es 0,8 × 3,80 + 0,2 × 9,40 = 4,92. Con 1.000 ejemplares: 5.000 / 4,92 = 1.017, apenas por encima de la tirada. Con 70 % y 30 %, la media es 5,48 y el umbral, 913.

La mezcla es un supuesto y debe escribirse, porque el resultado depende mucho de ella. Si no consigues vender directo el 30 %, el umbral vuelve a subir.

### El margen de seguridad

El **margen de seguridad** es la distancia entre las ventas esperadas y el equilibrio. Con apoyo de 2.000 um y tirada de 1.000, el umbral es 790; si el escenario probable es 850, el margen es 60 ejemplares, un 7 %. Es muy estrecho: basta con que una librería devuelva un lote para perder.

Un margen de seguridad amplio no garantiza nada, pero protege de errores de estimación. Anótalo junto al umbral; dos proyectos con el mismo equilibrio pueden tener riesgos muy distintos según cuánto confíes en sus ventas.

![Cuadrantes que cruzan si el equilibrio es alto o bajo respecto de la tirada con si la demanda esperada lo supera, para decidir qué hacer](../../../assets/diagramas/clases/38-06-3.svg)

La matriz cruza el umbral con la demanda creíble. Muestra la casilla en que la respuesta es cambiar el proyecto: demanda menor y equilibrio alto. No vale como sentencia automática, porque la demanda es incierta y porque un libro puede publicarse como título de misión sabiendo que no llegará al equilibrio, siempre que se sepa cuánto costará.

### El tiempo también cuenta

Vender 850 ejemplares en doce meses es distinto de venderlos en cinco años. El dinero queda inmovilizado, el almacén cuesta y el libro pierde novedad. Junto al umbral conviene poner un **plazo**: cuántos ejemplares esperas vender cada trimestre y cuándo cruzarías el equilibrio.

Supón un escenario probable de 450 ventas en los primeros seis meses, 250 en los seis siguientes y 150 en el segundo año. Con apoyo y umbral de 790, el título cruza el equilibrio en el segundo año, no en el primero. La editorial debe tener caja para ese periodo.

### Tirada y riesgo de exceso

Elegir tirada es equilibrar dos riesgos. Imprimir poco puede agotar el libro y obligar a reimprimir con un costo unitario mayor y ventas perdidas en el intervalo. Imprimir mucho inmoviliza dinero, ocupa almacén y deja sobrantes que terminan saldados o destruidos.

Una regla prudente: imprime lo que esperas vender en un plazo razonable, más un margen, y prevé la reimpresión. La impresión digital en tiradas cortas o bajo demanda permite reponer sin grandes inversiones, a cambio de un costo unitario mayor. El **criterio de reimpresión** se escribe antes: por ejemplo, reimprimir cuando queden menos de dos meses de ventas y las del último trimestre lo justifiquen.

**Contraejemplo.** Una editorial imprime 3.000 ejemplares para bajar el unitario. Vende 700. El resto ocupa estantes, se salda y el costo por ejemplar vendido termina siendo varias veces el que figuraba en la tabla.

### El equilibrio de la casa entera

Un título puede superar su umbral y la editorial seguir en pérdidas, porque sus contribuciones no cubren los gastos estructurales. Para la casa, se suma la contribución de todos los títulos y encargos y se compara con los costos fijos del año. Si la estructura cuesta 24.000 um anuales y cada novedad deja en promedio 1.200 um tras sus fijos, harían falta veinte novedades así solo para sostenerla. Ese número obliga a volver al modelo de negocio: fondo, encargos y venta directa existen porque las novedades solas, muchas veces, no alcanzan.

### Unidades vendidas, unidades cobradas y devoluciones

El umbral se mide en ejemplares **vendidos de verdad**, no en ejemplares enviados. Si colocas 900 libros en librerías y vuelven 150, has vendido 750. Los enviados sirven para planificar el inventario, pero no para cantar victoria.

Las devoluciones afectan el cálculo de dos formas. La primera, evidente, es que reducen las ventas. La segunda es que cuestan: transporte de ida y vuelta, manipulación y ejemplares dañados que no vuelven a venderse. Si cada ejemplar devuelto cuesta 0,30 um y esperas que vuelva el 20 % de lo enviado, ese gasto se suma a los costos por venta. En el ensayo, por cada cien ejemplares vendidos hacen falta ciento veinticinco enviados, de los que vuelven veinticinco: 7,50 um adicionales, 0,075 por ejemplar vendido. Parece poco y con márgenes estrechos no lo es.

También hay ejemplares que no se venden nunca porque se regalan. Los cuarenta de cortesía y prensa se restan de la tirada antes de comparar el umbral con las existencias: de 1.000 impresos, solo 960 pueden venderse. Si el umbral es 970, es imposible aunque parezca quedar holgura.

### Cuando no hay libro: la impresión digital y los formatos sin tirada

En el libro electrónico no hay papel ni almacén. El equilibrio se calcula con los fijos propios de conversión y, si se quiere repartir, con una parte de los de edición, divididos por lo que deja cada venta tras la comisión de la plataforma y la regalía. Sin costo variable físico, el umbral puede parecer muy bajo, y aun así no alcanzarse, porque descubrir el libro entre millones de títulos es el verdadero límite.

En la impresión bajo demanda, la primera fórmula es la correcta: cada venta paga su ejemplar. El umbral suele ser más alto que en una tirada grande, porque cada ejemplar cuesta más, pero no hay dinero atrapado en existencias. Comparar ambas opciones con la demanda esperada ayuda a elegir: con poca demanda incierta conviene no atar dinero; con demanda firme y alta, la tirada tradicional baja el costo.

### Lo que el equilibrio no dice

El equilibrio no mide el valor del libro ni el costo del capital, no distingue vender en un mes o en cinco años, y no considera que el dinero invertido podría haberse usado en otro título. Tampoco incluye el riesgo de que el precio tenga que bajar. Úsalo como una luz, no como el único criterio.

### Equilibrio con un autor que asume parte

Algunos acuerdos reparten el riesgo: el autor aporta dinero, compra ejemplares o renuncia a cobrar regalía hasta cierto número de ventas. Cada opción cambia la hoja de un modo distinto. Un aporte en dinero actúa como un apoyo: reduce lo que hay que recuperar. Una compra de ejemplares es una venta adelantada, con su propio precio y sus costos. Una regalía diferida sube la contribución de las primeras ventas y la baja después del umbral acordado.

Supón que el autor del ensayo renuncia a la regalía de los primeros 500 ejemplares. En ese tramo, la contribución sube de 3,80 a 5,00 um, porque ya no se restan 1,20. Con la tirada de 1.000 y sin apoyo, hay que recuperar 5.000: los primeros 500 aportan 2.500 y quedan 2.500, que a 3,80 piden 658 ventas más. El equilibrio pasa a 1.158 ejemplares, todavía más que la tirada. La renuncia ayuda, pero no basta.

Antes de proponer algo así, explica al autor exactamente a qué renuncia y qué ocurre si el libro no alcanza el umbral. Un acuerdo que traslada el riesgo sin informarlo no es una negociación justa, y sus efectos legales dependen del contrato y de la ley aplicable.

### Leer el equilibrio trimestre a trimestre

El umbral acumulado puede ocultar un año difícil. Una tabla por trimestres muestra cuánto falta en cada momento. Con las ventas probables del escenario, el ensayo recibe contribuciones de la siguiente forma, con 3,80 um por ejemplar: 225 ventas en el primer trimestre aportan 855 um; 225 en el segundo, otras 855; 125 en el tercero, 475; 125 en el cuarto, 475; y 150 durante el segundo año, 570. Al cierre del primer año se acumulan 2.660 um. Con apoyo, había que recuperar 3.000, así que faltan 340, que llegan en los primeros meses del segundo año.

Ese detalle permite planificar la caja y anticipar la conversación con quien financia. Si en el segundo trimestre las ventas reales son la mitad de lo previsto, lo sabrás a tiempo para reforzar la venta directa, pedir presentaciones o ajustar el calendario de la siguiente novedad.

### Sensibilidad: qué supuesto pesa más

No todos los supuestos influyen igual. Cambia cada uno un 10 % y observa cuánto se mueve el umbral. Con la tirada de 1.000 y sin apoyo, subir los fijos de 3.000 a 3.300 lleva el equilibrio de 1.316 a 1.395. Subir la impresión de 2,00 a 2,20 lo lleva a 1.369. Bajar el precio de 12 a 10,80 hace que la editorial cobre 4,86 y la contribución caiga a 3,38, con lo que el umbral sube a 1.480. El precio es la palanca que más pesa en este caso, porque actúa sobre el neto entero.

La sensibilidad indica dónde poner el esfuerzo de verificación. Si el precio es la variable crítica, conviene comprobar comparables y conversar con libreros; si fueran los fijos, habría que pedir presupuestos firmes. Y si un cambio pequeño convierte un proyecto viable en inviable, el proyecto es frágil, aunque la cuenta central parezca cuadrar.

### Cómo explicar el umbral sin tecnicismos

Quien decide a veces no quiere una fórmula. Traduce el resultado a una frase con personas, tiempo y consecuencia: «Para no perder dinero con este libro hay que vender unos 790 ejemplares, y creemos que venderemos 850 en año y medio; si vendemos 700, perderemos unas 340 unidades monetarias». La frase permite preguntar de dónde salen los 850 y qué haríamos si fueran 700. Una cifra sola no invita a esas preguntas.

### Cuando el libro no necesita llegar al equilibrio

No todo título tiene que recuperar su costo por sí solo. Un libro de misión puede publicarse sabiendo que quedará por debajo del umbral, siempre que se diga de antemano cuánto y quién cubrirá la diferencia. En esos casos el equilibrio sigue siendo útil, porque mide el tamaño del compromiso. Si el ensayo sobre tejedoras exige 1.400 ventas y se esperan 500, la brecha de 900 ejemplares por 3,80 um son 3.420 um que alguien tiene que poner: un fondo, la venta de otros títulos, una institución o la propia casa.

Escribir esa cifra evita que el compromiso crezca sin que nadie lo decida. También permite reducirlo. La casa puede buscar un apoyo mayor, imprimir menos, vender parte en preventa o cambiar el formato. Cada una de esas opciones se calcula con la misma hoja, y la que se elija queda registrada con su razón. Lo que no conviene es confiar en que las ventas «irán apareciendo» para cubrir una brecha que se conocía desde el principio.

### El equilibrio de un encargo

En un encargo, la pregunta se invierte. El ingreso está pactado y los ejemplares no se venden al público. El equilibrio es el precio mínimo que cubre todos los costos, incluida una parte de la estructura y un margen para cambios. Si la memoria municipal cuesta 5.350 um en costos propios y la casa necesita que aporte 1.000 um a la estructura, el precio mínimo es 6.350. Cobrar 6.400 deja 50 de holgura, que una sola ronda extra de correcciones puede consumir. Por eso el contrato debe fijar cuántas rondas de cambios incluye el precio y cuánto cuesta cada ronda adicional.

Las ventas posteriores al público, si las hay, cambian el cálculo, pero no conviene contar con ellas salvo que estén pactadas y sean razonables.

### Guardar las versiones de la hoja

Cada vez que cambie un supuesto importante, guarda una copia fechada de la hoja en lugar de sobrescribirla. Así podrás ver cómo se movió el umbral desde la primera ficha hasta la imprenta: quizá empezó en 1.316, bajó a 790 con el apoyo y subió a 1.000 cuando el apoyo se redujo. Esa historia muestra qué decisiones se tomaron, con qué información y cuándo.

Sirve además para aprender. Al año, compara el umbral previsto, las ventas reales y el plazo en que se cruzó. Si tus libros alcanzan el equilibrio sistemáticamente más tarde de lo estimado, el problema no está en la fórmula sino en la forma de estimar la demanda o la colocación, y conviene corregirlo en las próximas fichas. Si se cruza antes, tal vez estás imprimiendo demasiado poco y perdiendo ventas por falta de ejemplares, algo que también cuesta dinero.

### Errores de unidad en la hoja

Un tipo de fallo muy común no es de razonamiento sino de unidades. Se divide una cifra en precio al público por una contribución neta, se mezclan ejemplares vendidos con enviados, o se suman fijos con montos que ya estaban repartidos por unidad. Rotula cada columna con su unidad, como «um», «um por ejemplar» o «ejemplares», y revisa que cada división tenga sentido: dinero entre dinero por ejemplar da ejemplares. Si una fórmula produce algo que no puedes nombrar, probablemente mezclaste dos cosas. Una prueba rápida es calcular a mano el caso de 1.000 ejemplares y comparar con la celda.

Una última costumbre útil es revisar el umbral antes de cada reimpresión y no solo antes de la primera tirada. El precio de la imprenta, el ritmo de ventas y el descuento habrán cambiado, y la cuenta que justificó la primera edición puede no justificar la segunda. Si el número de ventas necesario ya no parece creíble, es mejor saberlo antes de pagar.

## Ejemplo guiado

### Caso 1: la hoja del ensayo

El caso es ficticio. Tomás arma la hoja con celdas separadas para fijos, impresión por tirada, neto, regalía, logística y apoyo. Las fórmulas leen esas celdas.

**Paso 1.** Fijos 3.000. Contribución en librería, 3,80.

**Paso 2.** Para 500, 1.000 y 2.000, calcula el total a recuperar: 4.300, 5.000 y 6.400.

**Paso 3.** Divide: 1.132, 1.316 y 1.685.

**Paso 4.** Compara con el escenario probable de la ficha, 850 ventas. Ninguna tirada alcanza el equilibrio.

**Paso 5.** Simula un apoyo de 2.000 um: 605, 790 y 1.158. Ahora 1.000 es alcanzable con 790, el 79 %; 500 exige 606, imposible; 2.000 exige 1.158, más que el escenario probable.

**Paso 6.** Simula además 20 % de venta directa. La media de contribución es 4,92 y los umbrales, con apoyo, 468, 610 y 895.

Antes: «imprimamos 2.000, sale a 1,70». Después: «con 1.000 y el apoyo de 2.000 um, el umbral es 790 si todo va por librería y 610 si vendemos directo el 20 %; las ventas probables son 850». La conclusión de Inés: 1.000 ejemplares, con apoyo confirmado y un plan de venta directa, y criterio de reimpresión.

### Caso 2: el precio que no salva

Alguien propone subir a 18 um para «resolver el equilibrio». Tomás calcula: la editorial cobra 8,10, la regalía es 1,80, la contribución 8,10 − 1,80 − 0,40 = 5,90. Con 1.000: 5.000 / 5,90 = 848. Numéricamente resuelve. Pero Inés observa que los ensayos comparables están entre 11 y 13 um, y que un 50 % más de precio reduciría las ventas probables de 850 a quizá 500. Con 500 ventas, los ingresos netos son 500 × 8,10 = 4.050 um; menos regalía y logística, 2.950 de contribución frente a 5.000 de costos: pierde 2.050. El cálculo del umbral sin contrastar la demanda habría llevado a una decisión peor.

### Caso 3: el libro que se reimprime

El ensayo agota su primera tirada de 1.000 ejemplares en catorce meses y las librerías siguen pidiéndolo. Inés piensa reimprimir. Ahora la hoja cambia: los fijos ya se pagaron, así que solo entran la nueva impresión, la logística y la regalía. Una reimpresión de 500 ejemplares cuesta 2,60 um cada uno, es decir, 1.300 um. Con 3,80 um de contribución por venta en librería, hay que vender 1.300 / 3,80 = 343 ejemplares para recuperar la impresión.

La demanda observada es de unos 20 ejemplares al mes. En diecisiete o dieciocho meses se recuperaría la inversión y quedaría un resto para dos años más de ventas. Inés considera además imprimir 250 bajo demanda o tirada corta a 3,40, que cuesta 850 um y requiere 224 ventas. Gana menos por unidad y arriesga menos. Elige la segunda por el ritmo lento, y anota que revisará el ritmo al llegar a los 150 vendidos.

## Práctica

### Taller: equilibrio en tres tiradas

**Materiales.** Tus `costos.csv` y `reparto.md`, una hoja de cálculo y la ficha de viabilidad con sus escenarios.

**Tiempo.** Unos 90 minutos.

1. **Celdas de supuestos (15 min).** Una celda por dato, con etiqueta de origen.
2. **Contribución (10 min).** Calcula la de librería y la de venta directa.
3. **Tres tiradas (20 min).** Total a recuperar y equilibrio en unidades, en porcentaje de la tirada y en ventas netas.
4. **Palancas (20 min).** Cambia precio, fijos, mezcla y apoyo, de a una, y anota el efecto.
5. **Demanda y plazo (15 min).** Contrasta con los tres escenarios y distribuye las ventas por trimestres.
6. **Decisión (10 min).** Tirada, razón, margen de seguridad y criterio de reimpresión.

**Entregables.** `equilibrio.csv` y `equilibrio-analisis.md`, de una página.

### Prueba de la hoja

Pon los fijos en cero y comprueba que el equilibrio en la primera forma es cero. Pon un precio muy bajo y observa que la contribución se vuelve negativa: la hoja debe advertirlo y no mostrar un equilibrio negativo como si fuera un resultado.

Comparte el resultado con la persona autora en términos que pueda seguir. Contarle cuántos ejemplares hacen falta y por qué se eligió esa tirada evita que confunda prudencia con falta de fe en su obra, y abre la posibilidad de que ayude a encontrar lectores donde la casa no llega.

Repite esta comprobación cada vez que cambie la mezcla de canales, porque un peso mayor de la venta directa o de las librerías mueve el umbral aunque los precios sigan iguales.

## Ejercicios

### 1. El umbral básico

Fijos 4.000, contribución 5 um. ¿Cuántos ejemplares?

**Criterio:** con unidades y redondeo. **Solución comentada:** 800.

### 2. Tirada pagada

Fijos 2.500, tirada 800 a 2,50 um, contribución antes de impresión 4,50. ¿Se puede equilibrar?

**Criterio:** muestra el total. **Solución comentada:** 2.500 + 2.000 = 4.500; 4.500 / 4,50 = 1.000. No, pide 1.000 ventas y solo hay 800.

### 3. Mezcla

Contribución 4 en librería y 10 en directo, 75 % y 25 %, a recuperar 6.600. Calcula el umbral.

**Criterio:** media ponderada primero. **Solución comentada:** 0,75 × 4 + 0,25 × 10 = 5,5; 6.600 / 5,5 = 1.200.

### 4. Apoyo necesario

A recuperar 5.000, contribución 3,80, ventas probables 850. ¿Qué apoyo mínimo necesitas para llegar al equilibrio?

**Criterio:** despeja. **Solución comentada:** 850 × 3,80 = 3.230; 5.000 − 3.230 = 1.770 um.

### 5. Redactar la decisión

Escribe en cinco líneas la elección de tirada del ensayo para alguien que no lee hojas de cálculo.

**Criterio:** dice cuántos hay que vender, en cuánto tiempo y qué pasa si no. **Pista:** evita «margen de seguridad» sin explicarlo.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Creer que vender todo es ganar | No se suman fijos e impresión | Comparar equilibrio con la tirada |
| Usar el costo unitario como contribución | Se mezclan fijos repartidos | Restar solo costos por venta |
| Precio alto que «resuelve» | No se mira la demanda | Contrastar escenarios de venta |
| Ignorar la mezcla de canales | Se usa el mejor canal | Escribir la mezcla como supuesto |
| Umbral sin plazo | Se piensa que da igual cuándo | Distribuir las ventas por periodo |
| Tirada sin criterio de reimpresión | Se decide una sola vez | Definir cuándo y cuánto reponer |

El primero es el más grave porque la hoja de cálculo puede dar números ordenados y falsos. Si el equilibrio supera la tirada, no hay demanda que lo arregle: hay que cambiar el proyecto antes de imprimir.

## Autoevaluación

**1. ¿Qué pregunta responde el punto de equilibrio?**

<details><summary>Respuesta</summary>

Cuántas ventas hacen que los ingresos igualen los costos. No dice si se lograrán ni en cuánto tiempo.

</details>

**2. ¿Cuándo usar la fórmula con la impresión en el divisor?**

<details><summary>Respuesta</summary>

Cuando cada venta paga su propio ejemplar, como en impresión bajo demanda. Con tirada pagada, la impresión va en lo que hay que recuperar.

</details>

**3. Un equilibrio de 132 % de la tirada, ¿qué significa?**

<details><summary>Respuesta</summary>

Que ni vendiendo todo se cubren los costos. Hay que cambiar precio, costos, canales, tirada o apoyo, o no publicar.

</details>

**4. ¿Por qué subir el precio puede no ayudar?**

<details><summary>Respuesta</summary>

Porque reduce el umbral pero puede reducir aún más las ventas. Hay que contrastar ambos efectos.

</details>

**5. ¿Qué es el margen de seguridad?**

<details><summary>Respuesta</summary>

La distancia entre ventas esperadas y equilibrio; muestra cuánto puedes fallar antes de perder.

</details>

**6. ¿Qué dato falta en un equilibrio sin plazo?**

<details><summary>Respuesta</summary>

Cuándo se alcanzaría, que afecta la caja, el almacén y la vigencia del libro.

</details>

**7. ¿Por qué una casa puede perder con todos sus libros en equilibrio?**

<details><summary>Respuesta</summary>

Porque el equilibrio de título no cubre necesariamente la estructura. Las contribuciones sumadas deben superar los gastos fijos anuales.

</details>

**8. ¿Qué es un criterio de reimpresión?**

<details><summary>Respuesta</summary>

Una regla escrita de cuándo y cuánto reponer, según existencias y ritmo de ventas.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Punto de equilibrio | break-even point | Ventas en que ingresos igualan costos. |
| Contribución | contribution margin | Lo que deja cada venta para cubrir lo ya gastado. |
| Tirada | print run | Ejemplares impresos de una vez. |
| Margen de seguridad | margin of safety | Distancia entre ventas previstas y equilibrio. |
| Mezcla de canales | channel mix | Proporción de ventas en cada canal. |
| Reimpresión | reprint | Nueva tirada de un título ya publicado. |
| Sobrante | overstock | Ejemplares que exceden la demanda. |
| Criterio de reimpresión | reorder rule | Regla escrita para reponer existencias. |

## Evidencia y criterio de aceptación

El artefacto es `equilibrio.csv` con análisis: punto de equilibrio de un título para tres tiradas.

Lista de verificación:

- Los supuestos están en celdas separadas y con origen.
- Se calculan unidades, porcentaje de tirada y ventas netas.
- Se distingue tirada pagada de costo por venta.
- Hay al menos tres palancas analizadas de a una.
- La decisión incluye tirada, razón, plazo y reimpresión.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Cálculo | Fórmula mal aplicada | Correcto en tres tiradas | Además, mezcla y apoyo |
| Análisis | Solo números | Explica la elección | Contrasta con demanda y plazo |
| Robustez | Sin variaciones | Cambia supuestos | Identifica el supuesto que más pesa |

## Límites

El punto de equilibrio es un modelo lineal: supone precios y contribuciones constantes, y en la realidad hay descuentos variables, costos escalonados y devoluciones. No incorpora el valor del dinero en el tiempo ni impuestos a las ganancias, que dependen de la jurisdicción; no es asesoría contable ni fiscal.

Las cifras son inventadas. Los costos de impresión, los descuentos y el comportamiento del lector varían por país y momento, por lo que cada hoja debe usar datos fechados. Si usas una inteligencia artificial para construir fórmulas, verifica cada una con un caso calculado a mano.

Sobre sostenibilidad y ética: destruir sobrantes tiene un costo ambiental que conviene considerar al fijar la tirada, y no debe inducirse al autor a comprar ejemplares para «completar» el equilibrio sin informarle con claridad.

### ¿Debo incluir mis sueldos en el equilibrio del título?

Si quieres saber si el libro paga su parte de la estructura, sí, con un prorrateo escrito. Si solo quieres saber si cubre lo propio, no, pero entonces revisa el equilibrio de la casa aparte.

### ¿Cómo sé si mi demanda estimada es creíble?

Compara con lo que has vendido antes de títulos parecidos, pregunta a quienes venden cuántos esperan colocar y observa la respuesta de una preventa. Ninguna de esas señales es segura, pero juntas ayudan a descartar cifras que solo existen en la hoja. Si tu historia propia es corta, usa escenarios amplios y elige tiradas que puedas corregir con una reimpresión.

### ¿Qué hago cuando las ventas van por debajo del umbral?

Primero, mira el ritmo y la causa probable: si el libro no está en las librerías, el problema es de colocación; si está y no se mueve, puede ser de comunicación o de precio. Después decide con fecha qué probarás y cuándo volverás a mirar. Bajar el precio es la última opción y debe calcularse; puede convertir una pérdida pequeña en una grande si la contribución se vuelve casi nula.

## Fuentes

- Charles T. Horngren, Srikant M. Datar y Madhav V. Rajan, *Contabilidad de costos*, Pearson. Qué respalda: el análisis costo-volumen-utilidad y el margen de contribución (sugerida, no consultada en esta versión).
- Albert N. Greco, Clara E. Rodríguez y Robert M. Wharton, *The Culture and Commerce of Publishing in the 21st Century*, Stanford University Press. Qué respalda: la relación entre tirada, costos y riesgo en la edición (sugerida, no consultada en esta versión).
- John B. Thompson, *Merchants of Culture*, Polity Press. Qué respalda: la incertidumbre de ventas y las devoluciones en el sector (sugerida, no consultada en esta versión).
- IFRS Foundation, NIC 2 Inventarios, https://www.ifrs.org/issued-standards/list-of-standards/ias-2-inventories/. Qué respalda: que el inventario se mide al menor entre costo y valor neto realizable, lo que importa cuando sobran ejemplares (oficial, consultada el 2026-12-26).

## Conexiones y siguiente paso

Esta clase junta Costos de producción de un libro y Precio de venta y márgenes, y se conecta con la ficha de Selección de títulos y análisis de viabilidad. La tirada y los sobrantes vuelven en Gestión de inventario y devoluciones, y las ventas directas que reducen el umbral se relacionan con lo que verás en la venta y la distribución.

El siguiente paso es Flujo de caja editorial. Ya sabes cuántos libros hacen falta; ahora verás cuándo entra y sale el dinero, por qué una editorial puede ganar en el papel y no poder pagar la imprenta, y cómo detectar los meses de tensión antes de que lleguen.

---

<div align="center">

**[← Clase 38.05](../../38/05/README.md) · [📘 Bloque 38](../../../partes/38-la-editorial-como-empresa.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 38.07 →](../../38/07/README.md)**

[⏮ Bloque 37](../../../partes/37-propiedad-intelectual-y-derechos.md) · [Bloque 39 ⏭](../../../partes/39-direccion-y-gerencia-editorial.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
