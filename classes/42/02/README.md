<div align="center">

# 📗 Clase 42.02 — Indicadores de ventas y rotación

**Bloque 42 · Datos, analítica y economía editorial · clase 2 de 18**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 42.01](../../42/01/README.md) · [📘 Bloque 42](../../../partes/42-datos-analitica-y-economia-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 42.03 →](../../42/03/README.md)**

[⏮ Bloque 41](../../../partes/41-historia-del-libro-y-de-la-edicion.md) · [Bloque 43 ⏭](../../../partes/43-critica-y-teoria-literaria.md)

</div>

---

**Roles que más usan esta parte:** [Gerente comercial y de ventas](../../../roles/gerente-comercial-ventas.md) · [Gerente de marketing editorial](../../../roles/gerente-marketing-editorial.md) · [Analista de datos editoriales](../../../roles/analista-datos-editoriales.md)

## Antes de empezar

En la clase anterior construiste un inventario de fuentes y separaste la venta a lector de la entrega a canal. Ahora vas a transformar esos registros en números que se puedan comparar. De la clase sobre la cadena de suministro traes la idea de consignación y devolución; de la clase sobre la editorial como empresa, la diferencia entre ingreso, costo y margen.

El caso conductor es otra vez la editorial inventada **Ediciones Faro de Tinta**. En la reunión de los lunes, Lucía Paredes, su editora ficticia, presenta dos títulos que «vendieron lo mismo»: *Faros del sur* y *Mareas lentas*. A ambos la distribuidora les pidió 800 ejemplares en el semestre. La gerencia quiere reimprimir los dos. Al preguntar cuántos volvieron, el panorama cambia: uno devolvió 80 y el otro 320. Las mismas entregas escondían dos situaciones opuestas.

Vas a producir `indicadores.md` con una **tabla de indicadores para tres títulos**: fórmulas, valores, periodo y una lectura de cada diferencia. Todo el dinero de los ejemplos está en una moneda ficticia, que llamaremos «unidades monetarias», para que te fijes en la mecánica y no en precios reales.

## Resultados de aprendizaje

Al terminar la clase podrás:

1. Calcular ventas brutas, devoluciones, tasa de devolución y ventas netas de un título en un periodo.
2. Obtener ingreso neto del editor y margen de contribución por ejemplar y por título.
3. Calcular e interpretar la rotación de inventario y los días de stock, diciendo qué mira cada uno.
4. Comparar títulos con periodos, antigüedades y canales distintos sin mezclar peras con manzanas.
5. Proponer una decisión de reimpresión a partir de los días de stock y del plazo de reposición.
6. Explicar qué no muestra un indicador y qué dato faltaría para saberlo.

## Por qué importa

El dinero de una editorial pequeña se atasca en tres lugares: ejemplares que nadie pide y ocupan bodega, ejemplares que salieron a las librerías y van a volver, y títulos que se agotan cuando todavía se venden. Cada uno se detecta con un indicador distinto. Si solo miras cuánto se entregó, no ves ninguno de los tres.

Además, los indicadores son el idioma con el que se discute. Un editor que dice «este libro funciona» y un gerente que responde «no, este no funciona» pueden estar mirando cosas diferentes: unidades, ingreso o margen. Poner la fórmula sobre la mesa permite discutir hechos y supuestos en lugar de impresiones.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Ventas brutas y netas | Se restan las devoluciones de las entregas | Evita celebrar libros que van a volver |
| Ingreso neto | Se aplica el precio que recibe el editor | Unidades iguales pueden dar dinero distinto |
| Margen | Se restan costos atribuibles | Decide qué título sostiene a la casa |
| Rotación | Ventas del periodo frente a inventario promedio | Muestra cuán rápido circula el stock |
| Días de stock | Stock actual frente a venta diaria | Avisa de roturas y de excesos |
| Comparabilidad | Mismo periodo, canal y definición | Sin ella la diferencia es un artefacto |

## La idea, paso a paso

### Qué es un indicador y qué no es

Un **indicador** es un número construido a partir de datos para comparar o seguir un aspecto del negocio. Tiene una fórmula, una fuente, un periodo y una dirección de lectura: qué significa que suba o baje. Sin esas cuatro cosas es solo un número con nombre.

Un indicador no explica nada por sí mismo. Si la tasa de devolución sube, el número señala dónde mirar, no por qué pasó. Puede ser un exceso de entrega inicial, un cambio en la política de una cadena, una portada que no funcionó en mesa o simplemente que terminó una temporada. La causa hay que averiguarla. Esta distinción te ahorra una mala costumbre: corregir lo que indica el número sin saber qué lo mueve.

### Ventas brutas, devoluciones y ventas netas

Las **ventas brutas** son todas las unidades que salieron hacia los puntos de venta en el periodo. Las **devoluciones** son las unidades que volvieron. Las **ventas netas** son la resta.

Para *Faros del sur*: 800 brutas menos 80 devueltas dan 720 netas. Para *Mareas lentas*: 800 menos 320 dan 480 netas. La **tasa de devolución** es devoluciones dividido por brutas: 80 / 800 = 10 % en el primero y 320 / 800 = 40 % en el segundo.

Hay dos cuidados que no son menores. El primero es el tiempo: las devoluciones llegan meses después de las entregas. Si calculas la tasa de un libro que salió hace seis semanas, casi seguro saldrá baja, porque las librerías aún no han devuelto. Conviene marcar esa cifra como provisional. El segundo es la correspondencia: una devolución recibida en marzo puede venir de una entrega de octubre. Si divides devoluciones de un mes por entregas del mismo mes, el resultado puede superar el 100 % y no significar nada. Para comparar, usa periodos largos o asigna cada devolución a su lanzamiento.

Contraejemplo. «Mareas lentas vendió 800 ejemplares el semestre pasado». La frase es falsa respecto del lector y peligrosa respecto de la caja: 320 ejemplares regresaron y el resto incluye libros todavía en mesas, que pueden volver.

Tampoco las ventas netas son siempre ventas a lector. En consignación, un ejemplar no devuelto puede seguir esperando comprador. Las netas son «unidades que no han vuelto», una buena aproximación cuando el periodo es largo y una mala cuando es corto.

### De unidades a dinero: el ingreso neto

El **precio de venta al público** (PVP) no es lo que recibe la editorial. El distribuidor y la librería se quedan con una parte acordada, el **descuento**. El **ingreso neto del editor** por ejemplar es lo que queda tras ese descuento; según el país, también hay impuestos incluidos en el precio que no son ingreso de nadie en la cadena.

En el ejemplo, el PVP es 20 unidades monetarias y el descuento total del 50 %, de modo que la editorial recibe 10 por ejemplar neto. El ingreso de *Faros del sur* es 720 × 10 = 7.200. El de *Mareas lentas*, 480 × 10 = 4.800. La diferencia de 2.400 no existía en las entregas.

Los descuentos varían según canal. Una venta directa en feria puede ingresar casi todo el precio, mientras que una venta por distribuidora ingresa la mitad o menos. Por eso dos títulos con las mismas netas pueden dar ingresos muy distintos según dónde se vendieron. Si trabajas con canales mezclados, calcula el ingreso por canal y luego suma.

### Del ingreso al margen

El **margen de contribución** es el ingreso menos los costos que crecen con cada ejemplar vendido: impresión unitaria, regalías, comisiones, envío. En el ejemplo, imprimir cuesta 3 y la regalía es del 10 % del PVP, es decir 2. El margen por ejemplar es 10 − 3 − 2 = 5.

*Faros del sur*: 720 × 5 = 3.600 de margen de contribución. *Mareas lentas*: 480 × 5 = 2.400. Pero cada título tuvo además **costos fijos** que no dependen de cuántos ejemplares se vendan: corrección, diseño, maqueta, algunas acciones de difusión. Si ambos costaron 2.000 en costos fijos, el resultado es 1.600 para el primero y 400 para el segundo.

Faltan todavía dos cosas. La impresión se paga por toda la tirada, no solo por lo vendido: los ejemplares en bodega representan dinero gastado que aún no vuelve. Y las devoluciones tienen costo de transporte y a veces de reposición, porque muchos regresan dañados. Anota esas partidas si las conoces y declara que faltan si no.

El tercer título, *Cuaderno de boyas*, entregó 300 ejemplares, devolvió 15 y tuvo costos fijos de 900. Sus netas son 285, su ingreso 2.850, su margen de contribución 1.425 y su resultado 525. Vende mucho menos que *Faros del sur* y deja más que *Mareas lentas*. La comparación por unidades lo habría escondido.

![Secuencia que parte de las unidades brutas enviadas, resta devoluciones, obtiene netas, calcula ingreso y llega al margen del título](../../../assets/diagramas/clases/42-02-1.svg)

La secuencia recorre el camino que acabas de calcular y muestra que cada paso elimina algo: primero ejemplares que volvieron, luego la parte que no es del editor, finalmente los costos. Sostiene la conclusión de que «cuántos salieron» es el punto de partida y no la respuesta. Deja de valer si se toma como un estado de resultados completo: faltan costos generales de la editorial, como arriendo o sueldos, que no se asignan a un título sin un criterio discutible.

### Precio medio e ingreso por ejemplar

Cuando un título se vende por varias vías, el **ingreso medio por ejemplar** es el ingreso total dividido por las netas totales. Es útil para ver si un canal está erosionando el precio. Si en el semestre vendiste 100 ejemplares en ferias a 18 de ingreso y 620 por distribuidora a 10, el ingreso medio es (1.800 + 6.200) / 720, aproximadamente 11,1.

Observa que el promedio está ponderado por cantidades. Promediar 18 y 10 sin ponderar daría 14, que no describe nada. Esta es una de las equivocaciones más repetidas en hojas de cálculo.

### Rotación de inventario

La **rotación** indica cuántas veces se renueva el inventario en un periodo, o de forma equivalente, cuán rápido sale. Una fórmula habitual en unidades es: ventas netas del periodo divididas por el inventario promedio del periodo. El inventario promedio se puede aproximar como (inventario inicial + inventario final) / 2, aunque con variaciones bruscas conviene promediar varios cortes mensuales.

*Faros del sur* comenzó el semestre con 500 ejemplares en bodega y terminó con 360. El promedio es 430 y la rotación 720 / 430, cerca de 1,7 vueltas en seis meses. *Mareas lentas* pasó de 700 a 600: promedio 650 y rotación 480 / 650, cerca de 0,74. *Cuaderno de boyas* pasó de 450 a 400: promedio 425 y rotación 285 / 425, cerca de 0,67.

Estos números suponen que en el semestre entraron reimpresiones que explican cómo se despachó más de lo que había al inicio. Si no las registras, el inventario no cuadrará. Una regla de control útil es: inventario final = inventario inicial + entradas − brutas entregadas + devoluciones reingresadas − mermas. Si la igualdad falla, hay un error de registro antes de haber un error de análisis.

También existe la rotación en dinero, con costo de lo vendido dividido por inventario valorado. Es la que usan los contadores. No mezcles ambas en la misma tabla sin decir cuál es cuál.

### Días de stock

Los **días de stock** responden a una pregunta que mira hacia delante: si la venta sigue al ritmo reciente, ¿cuántos días dura lo que queda? Se calcula dividiendo el stock actual por la venta neta diaria del periodo de referencia.

Con 182 días en el semestre, *Faros del sur* vende 720 / 182, unos 3,96 ejemplares al día. Con 360 en stock le quedan unos 91 días. *Mareas lentas* vende unos 2,64 al día; 600 ejemplares le duran unos 228 días. *Cuaderno de boyas* vende 1,57 al día; con 400 le duran unos 255 días.

Los días de stock dependen mucho del periodo que elijas. Si usas solo diciembre, el ritmo de un libro de regalo saldrá inflado y creerás que te quedas sin ejemplares. Si usas un año entero, suavizas la temporada pero puedes no ver que el título está cayendo. La elección es una decisión que se escribe.

![Dos formas de mirar el inventario: la rotación cuenta vueltas en un periodo pasado y los días de stock proyectan cuánto durará lo que queda](../../../assets/diagramas/clases/42-02-2.svg)

La comparación muestra dos preguntas que se parecen y no son la misma: cuántas vueltas dio el inventario y cuánto durará el que queda. Lo que se ve es que una usa el periodo pasado completo y la otra proyecta un ritmo. Sostiene la recomendación de mirar ambas antes de reimprimir. Deja de valer cuando el ritmo pasado no anticipa el futuro, por ejemplo en lanzamientos, en libros escolares o tras una mención en un medio.

### Decidir una reimpresión

El temario pone el foco en una decisión: cuándo reimprimir. La idea es comparar los días de stock con el **plazo de reposición**, es decir, cuánto tarda desde que pides hasta que el libro está disponible: presupuesto, confirmación, impresión, encuadernación, transporte y recepción.

Supón que el plazo es de 42 días. A 3,96 ejemplares diarios, durante la espera saldrán unos 166. Si además reservas un colchón de 60 para una semana fuerte o un retraso, conviene pedir cuando queden unos 226 ejemplares. Ese umbral se llama **punto de pedido**. *Faros del sur* tiene 360, así que todavía no, pero quedan pocas semanas: (360 − 226) / 3,96, unos 34 días.

El cálculo no decide cuántos pedir. Eso depende del costo por tirada, del dinero disponible, de la probabilidad de que el ritmo baje y de cuánto cuesta quedarse sin libros. Lo retomarás en la clase de pronóstico. Lo que ya sabes es que *Mareas lentas* no necesita reimpresión: tiene más de siete meses de stock y una devolución alta. Pedir más sería acumular.

### Comparar sin engañarse

Comparar dos títulos exige que compartan cuatro cosas. El **periodo**: seis meses contra seis meses, no un año contra un trimestre. La **antigüedad**: un libro en su primer mes suele tener una curva distinta de uno en su tercer año. El **canal**: distribuidora, ferias y digital se comportan de forma distinta. La **definición**: brutas contra brutas, netas contra netas.

Cuando no puedas igualarlas, dilo. Una forma honesta de comparar libros de distinta antigüedad es medir los **primeros seis meses de vida** de cada uno, en lugar de los últimos seis meses del calendario. Otra es comparar cada título con su propio pasado.

Contraejemplo: poner en el mismo ranking un manual escolar que se vende en marzo y un libro de cuentos que se vende en diciembre, con datos de enero a junio. El manual parecerá un éxito y el de cuentos un fracaso, por el calendario y no por ellos.

### Unidades equivalentes y formatos

Cuando una obra existe en papel, EPUB y audio, surge la tentación de sumar todo en «ejemplares». Es legítimo como recuento de adquisiciones si lo dices así, pero cada formato tiene ingreso, costo y riesgo diferentes. Una tabla útil lleva una fila por formato y una fila de total de la obra, con el ingreso sumado en dinero, que sí es comparable, y las unidades mostradas por separado. Así ves, por ejemplo, que un formato aporta muchas unidades y poco dinero, o que otro apenas circula y sostiene una parte relevante del ingreso. Si más tarde cambias un precio o una condición de plataforma, sabrás en qué fila mirar.

El ingreso de un audiolibro puede además llegar por modalidades distintas, como venta unitaria o reparto de una suscripción. No las conviertas a «unidades» sin una regla escrita.

### Indicadores complementarios

Tres indicadores más resultan útiles sin complicar el panel. El **porcentaje de tirada vendida** divide las netas por la tirada impresa: indica cuánto del riesgo inicial ya volvió. Si *Faros del sur* tuvo una tirada de 1.200, vendió el 60 %; si *Mareas lentas* tuvo 1.500, el 32 %. La **concentración de ventas** mide qué parte del ingreso viene de los pocos títulos principales; será el tema de la clase de catálogo. La **antigüedad del stock** ordena los ejemplares según cuándo se imprimieron y avisa de libros que pueden envejecer o desactualizarse.

### Indicadores en digital y en bajo demanda

El libro digital no tiene bodega ni devoluciones físicas en el mismo sentido, y la impresión bajo demanda casi no tiene stock. Eso cambia qué indicadores importan. Para un EPUB, la rotación carece de sentido; pesan las unidades, el ingreso neto tras la comisión de la tienda y los reembolsos. Para la impresión bajo demanda, el costo unitario es más alto y el riesgo de inventario bajo: compara margen por ejemplar frente a la tirada tradicional, no rotación.

Las plataformas de lectura por suscripción informan a veces páginas leídas en lugar de unidades. No sumes páginas con ejemplares. Preséntalos como indicadores separados y explica cómo se convierten en ingreso según las condiciones vigentes, que debes verificar.

### Variaciones porcentuales sin trampas

Muchas reuniones se llenan de frases como «subió un 50 %». La **variación porcentual** es la diferencia entre el valor nuevo y el anterior, dividida por el anterior. Si un título pasa de 40 a 60 ejemplares en un mes, sube 20 sobre 40, es decir 50 %. Si pasa de 4 a 6, también sube 50 %, pero la diferencia es de dos ejemplares. El porcentaje sin la base esconde el tamaño.

Hay dos efectos que conviene conocer. El primero es la asimetría: una caída del 50 % no se recupera con una subida del 50 %. De 100 se baja a 50, y 50 más la mitad son 75. El segundo es el de los puntos porcentuales: si la tasa de devolución pasa de 10 % a 15 %, subió cinco **puntos porcentuales**, y en términos relativos un 50 %. Ambas frases son ciertas y suenan muy distinto. Di cuál usas.

Acompaña siempre el porcentaje con los dos valores absolutos. «Las devoluciones pasaron de 80 a 120 ejemplares sobre entregas iguales» no deja lugar a la interpretación interesada.

### Acumulados, ritmos y curvas de vida

Un mismo título puede mirarse por **periodo** (cuánto vendió este mes) o por **acumulado** (cuánto lleva desde que salió). El acumulado solo puede subir o quedarse quieto, por lo que una gráfica acumulada casi siempre parece un éxito. Para saber si un libro se está apagando necesitas la serie por periodo.

Una representación útil es la **curva de vida**: ventas netas mes a mes contadas desde el lanzamiento, no desde enero. Permite poner lado a lado un libro de marzo y otro de octubre. En el ejemplo de Faro de Tinta, si *Faros del sur* vendió en sus seis primeros meses 260, 150, 100, 80, 70 y 60, suma 720. La caída del primer al segundo mes es normal en muchas novedades; lo que interesa es dónde se estabiliza. Si el ritmo se asienta en torno a 60, el punto de pedido y la tirada deben calcularse con ese ritmo y no con el promedio de 120, que está inflado por el arranque.

Aquí hay un aviso importante sobre los cálculos que hiciste antes: los días de stock de *Faros del sur* usaron el promedio del semestre, 3,96 al día. Con el ritmo del último mes, 60 ejemplares en 30 días, serían 2 al día y los 360 en bodega durarían unos 180 días. El mismo stock dura 91 o 180 días según la referencia. Ninguna es la verdad: son escenarios, y el prudente es mirar ambos antes de pedir.

### Indicadores por canal

Un indicador agregado puede esconder dos realidades opuestas. Si la devolución total es del 10 %, quizá las librerías independientes devuelven casi nada y una cadena devuelve el 35 %. Cuando los datos lo permitan, calcula cada indicador por canal y por territorio antes de sumar. La decisión que surge es distinta: no «imprimir menos», sino «entregar menos a ese cliente» o «acordar plazos con él».

No fragmentes hasta el punto de que cada casilla tenga tres ejemplares. Con cifras muy pequeñas, un solo pedido cambia todos los porcentajes. Como regla práctica de trabajo, si una casilla tiene tan pocas unidades que una devolución altera la tasa en varios puntos, agrúpala y dilo. Volverás sobre esta cuestión en la clase de estadística.

### Controles antes de publicar una tabla

Un indicador mal calculado se cree con la misma facilidad que uno bueno. Antes de compartir la tabla, haz cuatro controles que llevan pocos minutos.

El **control de sumas**: el total de la columna por título debe coincidir con el total de la fuente. Si la distribuidora informa 1.900 ejemplares y tu tabla suma 1.780, hay filas fuera del filtro o títulos escritos de dos maneras. El **control de signos**: una devolución anotada como venta positiva duplica el error, porque suma donde debía restar. El **control de rangos**: una tasa superior al 100 %, un stock negativo o un margen mayor que el precio son señales de que algo se cruzó. El **control de periodo**: la fecha de corte de la venta, de las devoluciones y del stock debe ser la misma o, si no lo es, constar en una nota.

Cuando un control falle, resiste la tentación de «cuadrarlo» con una fila de ajuste sin explicación. Encuentra la causa o escribe la diferencia como tal, con su tamaño. Una tabla que declara que faltan 20 ejemplares por conciliar es más fiable que una que coincide al milímetro porque alguien la retocó.

### La lectura de una diferencia

Una diferencia entre dos títulos es una pregunta abierta. Antes de concluir, repasa: ¿son comparables los periodos?, ¿el canal es el mismo?, ¿hubo promoción en uno?, ¿la tirada inicial fue muy distinta?, ¿el precio cambió?, ¿el dato de devoluciones está completo? Una tabla con los números y una columna de lectura, con causas probables y lo que haría falta para confirmarlas, vale más que una conclusión tajante.

![Ciclo de cuatro pasos: definir la fórmula, calcular con datos cerrados, interpretar la diferencia y decidir una acción revisable](../../../assets/diagramas/clases/42-02-3.svg)

El ciclo recuerda que el indicador no termina en el cálculo: hay que interpretar y comprobar la acción. La conclusión que sostiene es que una definición escrita permite revisar la decisión después. Deja de valer si el ciclo se recorre cada día con datos que solo cambian cada trimestre: en ese caso se gasta esfuerzo sin información nueva.

## Ejemplo guiado

### Caso: la reunión de los lunes

Datos ficticios, semestre de 182 días.

| Indicador | Faros del sur | Mareas lentas | Cuaderno de boyas |
| --- | --- | --- | --- |
| Brutas | 800 | 800 | 300 |
| Devoluciones | 80 | 320 | 15 |
| Tasa de devolución | 10 % | 40 % | 5 % |
| Netas | 720 | 480 | 285 |
| Ingreso (10 por ejemplar) | 7.200 | 4.800 | 2.850 |
| Margen de contribución (5) | 3.600 | 2.400 | 1.425 |
| Costos fijos | 2.000 | 2.000 | 900 |
| Resultado del título | 1.600 | 400 | 525 |
| Rotación en el semestre | 1,7 | 0,74 | 0,67 |
| Días de stock | 91 | 228 | 255 |

**Antes.** La primera propuesta de Lucía, redactada deprisa: «Los dos principales vendieron 800, hay que reimprimir ambos».

**Paso 1.** Separa brutas, devoluciones y netas. La igualdad de entregas desaparece.

**Paso 2.** Pasa a dinero. La brecha de margen entre ambos es de 1.200 y, tras los costos fijos, de 1.200 también, porque sus costos fijos son iguales.

**Paso 3.** Mira el inventario. *Faros del sur* tiene unos tres meses y un plazo de reposición de seis semanas. *Mareas lentas* tiene más de siete.

**Paso 4.** Busca causas antes de juzgar. Lucía revisa con la distribuidora y anota, como hipótesis, que la entrega inicial de *Mareas lentas* fue alta por una campaña que se canceló. No lo afirma: dice que habrá que confirmarlo.

**Después.** «*Faros del sur*: preparar la reimpresión; el punto de pedido llega en aproximadamente un mes. *Mareas lentas*: no reimprimir; investigar la devolución del 40 % y revisar la entrega inicial. *Cuaderno de boyas*: mantener; rinde poco volumen con devolución baja y stock suficiente. Las devoluciones del último trimestre pueden aumentar».

Observa que la segunda redacción no es más larga por adorno: cada frase tiene un número detrás y una acción delante.

### Caso breve: un autor con bajo demanda

Caso ficticio. Ignacio Reyes publica un libro de relatos con impresión bajo demanda y en digital. En un trimestre vende 45 ejemplares en papel y 120 ebooks, con dos reembolsos del digital. Quiere saber «si rota bien».

La pregunta está mal planteada para su modelo: no tiene inventario que rotar. Los indicadores pertinentes son otros. Netas digitales: 118. Supón, solo para el ejercicio, que recibe 3 unidades monetarias por ebook y 4 por ejemplar en papel. Ingreso digital 354, ingreso en papel 180, total 534. Ahora puede preguntar lo que importa: cuánto gastó en corrección y portada, y cuántos meses a este ritmo necesita para recuperarlo. Si gastó 900 y en el primer trimestre ingresó 534, le faltan 366. Al mismo ritmo los recuperaría en menos de otro trimestre, pero ese «mismo ritmo» casi nunca puede darse por seguro, porque los primeros meses suelen concentrar más ventas. Si la venta cae a un tercio, serían unos dos trimestres más.

La lección es que un indicador se elige por el modelo de negocio. Trasladar la rotación a un libro sin stock produce una cifra sin sentido, aunque la fórmula de la hoja la calcule sin protestar.

## Práctica

### Taller: tres títulos

**Materiales.** Hoja de cálculo. Datos de tres títulos, propios o inventados, con: entregas, devoluciones, inventario inicial y final, entradas, precio, descuento, costo unitario, regalía, costos fijos y tirada.

**Tiempo.** 75 minutos.

1. **Definiciones (10 min).** En una hoja llamada «reglas», escribe cada fórmula, su fuente y su periodo.
2. **Datos (10 min).** Ingresa los datos en una hoja sin fórmulas y comprueba la igualdad de inventario.
3. **Cálculo (20 min).** En otra hoja, calcula brutas, devoluciones, tasa, netas, ingreso, margen, resultado, rotación, días de stock y porcentaje de tirada vendida.
4. **Comprobación (10 min).** Recalcula a mano un título completo con calculadora. Si no coincide, corrige.
5. **Lectura (15 min).** Por cada diferencia mayor, escribe una causa probable y el dato que la confirmaría.
6. **Decisión (10 min).** Una frase por título con verbo, plazo y condición.

**Entregables.** `indicadores.xlsx` u hoja equivalente, e `indicadores.md` con las fórmulas, la tabla de valores y las lecturas.

Si usaste un asistente de inteligencia artificial para construir fórmulas, anótalo y comprueba cada una con el cálculo a mano del paso 4.

## Ejercicios

### 1. Netas y tasa

Un título ficticio entregó 1.150 ejemplares y recibió 207 de vuelta. Calcula netas y tasa de devolución.

**Criterio de aceptación:** resultado con la fórmula visible. **Solución comentada:** netas 943; tasa 207 / 1.150 = 18 %. La tasa se calcula sobre brutas, no sobre netas.

### 2. Ingreso medio ponderado

Vendes 150 ejemplares en directo con 17 de ingreso y 450 por distribuidora con 9. ¿Cuál es el ingreso medio?

**Criterio:** ponderar por unidades. **Solución comentada:** (150 × 17 + 450 × 9) / 600 = 11. Promediar sin ponderar daría 13, incorrecto.

### 3. Punto de pedido

Un libro vende 2 al día, el plazo de reposición es de 35 días y quieres un colchón de 30. ¿A cuántos ejemplares debes pedir?

**Criterio:** muestra la suma. **Solución comentada:** 2 × 35 + 30 = 100.

### 4. Una tasa que no vale

Explica por qué dividir las devoluciones de abril por las entregas de abril puede dar 140 % y qué harías en su lugar.

**Criterio:** menciona el desfase temporal y propone asignar devoluciones a su entrega o usar un periodo largo. **Pista:** piensa en de dónde vienen los ejemplares devueltos en abril.

### 5. El ranking injusto

Construye un ejemplo inventado de dos libros cuyo orden por netas se invierta al medir sus primeros seis meses en lugar de los últimos seis.

**Criterio:** tablas con ambas mediciones y una frase sobre cuál responde mejor a la pregunta. **Pista:** usa estacionalidad o antigüedad.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Se reimprime un título que luego devuelven | Se miraron brutas | Separa brutas, devoluciones y netas antes de decidir |
| La tasa de devolución de una novedad parece excelente | Aún no han vuelto ejemplares | Márcala como provisional y revisa a los meses |
| Ingreso medio erróneo | Promedio simple de canales | Pondera por unidades |
| El inventario no cuadra | Falta registrar entradas, mermas o devoluciones | Aplica la igualdad de control antes de analizar |
| Días de stock alarmantes en enero | Periodo de referencia estacional | Usa un periodo que represente el ritmo normal |
| Se compara un libro nuevo con uno de fondo | Antigüedades distintas | Compara los primeros meses de cada uno |

El error más costoso es reimprimir sobre ventas brutas: el dinero se gasta en ejemplares que se suman a los que van a volver. El segundo es el ranking sin comparabilidad, porque orienta mal qué se promueve y qué se abandona. Ambos se evitan escribiendo, junto a cada número, de qué periodo y de qué canal es.

## Autoevaluación

**1. ¿Qué diferencia hay entre ventas brutas y netas?**

<details><summary>Respuesta</summary>

Las brutas son lo que salió hacia el canal; las netas descuentan las devoluciones. En consignación la distinción es decisiva, y las netas tampoco garantizan que el lector haya comprado todos los ejemplares no devueltos.

</details>

**2. Dos títulos tienen las mismas netas. ¿Pueden dar ingresos distintos?**

<details><summary>Respuesta</summary>

Sí, si tienen precios, descuentos o mezcla de canales diferentes. Por eso se calcula el ingreso por canal y luego se suma.

</details>

**3. ¿Qué mide la rotación y qué miden los días de stock?**

<details><summary>Respuesta</summary>

La rotación compara las ventas de un periodo pasado con el inventario promedio de ese periodo. Los días de stock proyectan cuánto dura el inventario actual al ritmo reciente.

</details>

**4. ¿Por qué el margen de contribución no es el resultado del título?**

<details><summary>Respuesta</summary>

Porque faltan los costos fijos del título y, para la editorial, sus gastos generales. Además, la impresión se paga por la tirada completa, incluidos los ejemplares no vendidos.

</details>

**5. Un libro tiene 120 días de stock y el plazo de reposición es de 150. ¿Qué significa?**

<details><summary>Respuesta</summary>

Que al ritmo actual se agotará antes de que llegue la reimpresión, incluso si la pides hoy. Hay que decidir ya, valorar la impresión bajo demanda como puente o avisar al canal.

</details>

**6. ¿Qué harías antes de afirmar que una devolución alta se debe a la portada?**

<details><summary>Respuesta</summary>

Buscar otras causas: entrega inicial excesiva, temporada, cambio de política de un cliente. Comparar con títulos parecidos y preguntar a quien devolvió. La portada es una hipótesis hasta que haya evidencia.

</details>

**7. ¿Tiene sentido la rotación para un ebook?**

<details><summary>Respuesta</summary>

No, porque no hay inventario físico que renovar. Importan unidades, ingreso neto, reembolsos y, si aplica, páginas leídas como indicador aparte.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Venta bruta | gross sales | Unidades entregadas al canal en un periodo. |
| Devolución | return | Ejemplar que vuelve sin venderse. |
| Venta neta | net sales | Ventas brutas menos devoluciones. |
| Tasa de devolución | return rate | Devoluciones divididas por brutas. |
| Ingreso neto | net receipts | Lo que recibe el editor tras el descuento. |
| Margen de contribución | contribution margin | Ingreso menos costos variables. |
| Rotación de inventario | inventory turnover | Ventas del periodo frente al inventario promedio. |
| Días de stock | days of inventory | Días que dura el inventario al ritmo actual. |
| Punto de pedido | reorder point | Nivel de stock en el que conviene pedir más. |
| Plazo de reposición | lead time | Tiempo entre pedir y disponer de los ejemplares. |

## Evidencia y criterio de aceptación

**Artefacto:** tabla de indicadores para tres títulos con fórmulas, valores y una lectura de cada diferencia.

Lista de verificación:

- Cada indicador tiene fórmula, fuente y periodo escritos.
- La igualdad de inventario cuadra o se explica el desajuste.
- Un título está recalculado a mano.
- Las lecturas distinguen hecho, hipótesis y dato que faltaría.
- Hay una decisión por título con plazo.
- Los datos inventados están marcados.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Solo unidades entregadas o fórmulas sin explicar |
| Suficiente | Indicadores correctos, comparables y con una lectura por título |
| Sólido | Además, punto de pedido, hipótesis verificables y límites de cada cifra |

## Límites

Los indicadores de esta clase son una versión para aprender. La contabilidad formal de inventarios, la valoración de existencias y el tratamiento fiscal de las devoluciones dependen de normas contables y de la ley aplicable; consulta a quien lleve la contabilidad. Los descuentos, plazos y condiciones de devolución son acuerdos comerciales que varían entre países, distribuidoras y librerías.

No hay un valor universal de «buena» rotación o de devolución aceptable. Un libro de arte lento puede ser una decisión sana de catálogo; uno de actualidad con la misma rotación puede ser un fracaso. El indicador se juzga contra el plan del título.

Si usas inteligencia artificial para escribir fórmulas o resumir tablas, declara el uso y verifica los cálculos: un asistente puede equivocarse con seguridad aparente. En accesibilidad, acompaña las tablas con encabezados claros y no uses solo colores para señalar problemas.

### ¿Cuántos indicadores debo seguir?

Los que correspondan a decisiones que de verdad tomas. Para una editorial pequeña, netas, devolución, margen y días de stock cubren la mayoría de los casos.

### ¿Debo calcular todo en moneda o en unidades?

En ambos, pero sin mezclarlos. Las unidades dicen cuánto circula el libro y sirven para decidir stock; el dinero dice si sostiene a la editorial. Un libro de pocas unidades y precio alto puede aportar más que uno popular y barato, y otro puede moverse mucho sin dejar margen.

### ¿Qué hago si no conozco las devoluciones?

Pídelas a la distribuidora con periodicidad acordada. Mientras tanto, trabaja con las brutas rotuladas como tales y evita decisiones irreversibles.

## Fuentes

- Amazon KDP, ayuda sobre KDP Reports: respalda que los pedidos, las páginas leídas y las estimaciones de regalías se actualizan con plazos distintos; verificar vigencia (oficial, consultada el 2026-12-26).
- Google Play Books Partner Center, ayuda sobre informes: respalda que los informes de ventas y de ingresos usan definiciones y fechas distintas (oficial, consultada el 2026-12-26).
- John B. Thompson, Merchants of Culture: contexto sobre devoluciones, descuentos y riesgo en la edición comercial angloamericana (sugerida, no consultada en esta versión).
- Manuales de contabilidad de costos sobre margen de contribución y rotación de existencias: base de las fórmulas, que varían según el criterio contable (sugerida, no consultada en esta versión).
- Documentación de la hoja de cálculo que utilices: define las funciones empleadas en el taller (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Retoma Cadena de suministro, distribución y ventas, que explica la consignación, y La editorial como empresa, donde se discuten costos y márgenes. Alimentará Panel de control editorial, Pronóstico de ventas y de tirada y Análisis de catálogo y portafolio.

La siguiente clase, Análisis de mercado del libro, levanta la vista desde tus títulos hacia el espacio donde compiten: segmentos, canales y competidores. Lleva contigo los tres títulos, porque te preguntarás en qué mercado juega cada uno.

---

<div align="center">

**[← Clase 42.01](../../42/01/README.md) · [📘 Bloque 42](../../../partes/42-datos-analitica-y-economia-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 42.03 →](../../42/03/README.md)**

[⏮ Bloque 41](../../../partes/41-historia-del-libro-y-de-la-edicion.md) · [Bloque 43 ⏭](../../../partes/43-critica-y-teoria-literaria.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
