<div align="center">

# 📗 Clase 43.12 — Elasticidad de precios

**Bloque 43 · Datos, analítica y economía editorial · clase 12 de 18**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 43.11](../../43/11/README.md) · [📘 Bloque 43](../../../partes/43-datos-analitica-y-economia-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 43.13 →](../../43/13/README.md)**

[⏮ Bloque 42](../../../partes/42-historia-del-libro-y-de-la-edicion.md) · [Bloque 44 ⏭](../../../partes/44-critica-y-teoria-literaria.md)

</div>

---

**Roles que más usan esta parte:** [Gerente comercial y de ventas](../../../roles/gerente-comercial-ventas.md) · [Gerente de marketing editorial](../../../roles/gerente-marketing-editorial.md) · [Analista de datos editoriales](../../../roles/analista-datos-editoriales.md)

## Antes de empezar

En la clase anterior pronosticaste la demanda suponiendo un precio fijo. Ahora preguntas qué pasa cuando ese precio cambia. De economía de la industria del libro traerás más adelante el reparto del precio; por ahora te basta saber que el editor no recibe el precio de venta completo y que cada ejemplar tiene un costo. De estadística básica traes la prudencia ante diferencias pequeñas.

El caso conductor es el de una autora inventada, **Camila Rojas**, que vende en digital un libro de relatos publicado hace tres años. Baja el precio de 8 a 6 unidades monetarias durante un mes. Las unidades suben de 200 a 300. ¿Fue buena idea? El ingreso total subió, pero cada venta deja menos, hubo una mención en un boletín durante ese mismo mes y no sabe cuánto de la subida se debe al precio.

Vas a producir `elasticidad.md`: un **análisis de un cambio de precio con unidades, ingresos antes y después y una conclusión con límites**. Las cifras son ficticias. Las condiciones de precios y comisiones de las plataformas cambian y deben verificarse.

## Resultados de aprendizaje

Al terminar la clase podrás:

1. Explicar qué es la elasticidad de precio de la demanda y distinguir demanda sensible y poco sensible.
2. Calcular una elasticidad aproximada con dos observaciones, por el método simple y por el de punto medio.
3. Comparar ingreso bruto, ingreso neto y margen antes y después de un cambio de precio.
4. Determinar cuántas unidades adicionales hacen falta para compensar una rebaja.
5. Identificar factores distintos del precio que pueden explicar la diferencia observada.
6. Redactar una conclusión con límites y diseñar una prueba mejor.

## Por qué importa

El precio es una de las pocas palancas que se pueden mover en un día, y por eso tienta. Bajarlo parece un remedio para las ventas lentas; subirlo, una forma de mejorar el margen. Ambas cosas pueden salir mal. Una rebaja puede vender más y ganar menos; una subida puede no afectar a lectores fieles o alejar a quienes compraban por impulso.

La elasticidad ofrece una manera de pensarlo: cuánto cambia lo que la gente compra cuando cambia lo que cuesta. No es una constante de la naturaleza y no se lee en una etiqueta; se estima, con mucha incertidumbre, a partir de lo que ha ocurrido.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Elasticidad | Variación de unidades frente a variación de precio | Orienta si subir o bajar |
| Ingreso total | Precio por unidades | Puede subir o bajar tras un cambio |
| Margen | Ingreso menos costo por unidad | Es lo que queda, no lo que se vende |
| Factores de confusión | Promoción, temporada, novedad | Distorsionan la estimación |
| Pruebas | Cambios controlados y comparables | Mejoran la evidencia |
| Límites | Público y formato distintos | La cifra no se transfiere sola |

## La idea, paso a paso

### La relación entre precio y cantidad

En la mayoría de los bienes, cuando el precio baja la gente compra más y cuando sube compra menos. La relación entre precio y cantidad se llama **demanda**. No es igual para todos los libros ni para todas las personas. Un lector que necesita un manual para un curso comprará casi igual si sube un poco; quien busca una novela para el fin de semana puede irse a otra si el precio le parece alto.

Hay excepciones aparentes: un precio muy bajo puede hacer dudar de la calidad y un objeto caro puede atraer como regalo. No supongas que la relación es siempre limpia.

### Qué es la elasticidad

La **elasticidad de precio de la demanda** mide cuánto cambia, en proporción, la cantidad comprada cuando cambia, en proporción, el precio. Se calcula dividiendo la variación porcentual de unidades por la variación porcentual de precio. Como suelen moverse en sentidos opuestos, el resultado es negativo.

En el ejemplo, el precio pasa de 8 a 6: una caída del 25 %. Las unidades pasan de 200 a 300: un aumento del 50 %. La elasticidad simple es 50 / −25 = −2. En valor absoluto es mayor que 1: la demanda respondió más que proporcionalmente.

Se usa esta clasificación: si el valor absoluto es mayor que 1, la demanda es **elástica**; si es menor que 1, **inelástica**; si es igual a 1, **unitaria**. Son categorías sobre un intervalo y un momento, no propiedades permanentes del libro.

![Comparación de dos libros ante una baja de precio: en uno las unidades crecen mucho y en otro casi no se mueven](../../../assets/diagramas/clases/43-12-1.svg)

La comparación contrapone las dos respuestas posibles. La conclusión que sostiene es que una misma rebaja puede ser una buena idea en un libro y una pérdida en otro. Deja de valer si se trata como etiqueta fija: el mismo título puede ser sensible en una campaña y no en otra, según quién lo vea.

### El método del punto medio

El cálculo simple da resultados distintos según desde qué punto midas. De 8 a 6 es −25 %, pero de 6 a 8 es +33 %. El **método del punto medio** usa como base el promedio de ambos valores: la variación de unidades es 100 / 250 = 40 % y la del precio es −2 / 7, cerca de −28,6 %. La elasticidad es 0,40 / −0,286, aproximadamente −1,4.

Ambos resultados dicen que la demanda fue elástica en ese intervalo, pero con magnitudes distintas. Declara qué método usaste. Y no presentes la cifra con muchos decimales: con dos observaciones y un mes, «alrededor de −1,4 a −2» es mucho más honesto que «−1,400».

### Ingreso total

El **ingreso total** es precio por unidades. Antes: 8 × 200 = 1.600. Después: 6 × 300 = 1.800. Subió 200. Con demanda elástica, bajar el precio aumenta el ingreso total; con demanda inelástica, lo reduce. La relación es automática: si el porcentaje de aumento de unidades supera al de la rebaja, el producto crece.

Pero el ingreso total no es lo que se queda la autora. Si la plataforma retiene una parte, lo que llega es otra cifra.

### Ingreso neto y margen

Supón que la plataforma retiene un 30 % del precio; es un número inventado para el ejemplo, porque las condiciones reales varían y deben verificarse. Antes, cada venta deja 5,60 y el ingreso neto es 1.120. Después, cada venta deja 4,20 y el ingreso neto es 1.260. Sigue subiendo, en 140.

En papel, además, hay costo de impresión o de producción por ejemplar. Si el libro impreso tiene un costo unitario de 3 y la autora vende a 12, el margen es 9 menos comisiones; una rebaja a 10 reduce el margen en 2, una proporción mayor que la rebaja sobre el precio. Cuando hay costos por unidad, la rebaja pesa más de lo que parece.

### Unidades necesarias para compensar

Una pregunta muy práctica: ¿cuántas unidades tendría que vender al nuevo precio para ganar lo mismo que antes? Se calcula dividiendo el margen total anterior por el margen unitario nuevo. Antes: 200 ventas × 5,60 = 1.120. Con margen de 4,20, hacen falta 1.120 / 4,20, unas 267 unidades. Se vendieron 300, así que superó ese umbral en 33.

Calcula este umbral **antes** de bajar el precio. Luego pregunta si es realista vender un tercio más. Si la historia muestra que las rebajas anteriores subieron las ventas un 10 %, no tiene sentido esperar un 33 %.

### Un contraejemplo inelástico

Supón un libro de texto especializado: a 16 se venden 100 y a 14, 105. El precio baja 12,5 % y las unidades suben 5 %. La elasticidad simple es −0,4. El ingreso total pasa de 1.600 a 1.470: baja. El lector de ese libro compra porque lo necesita; la rebaja regala dinero sin atraer a muchos nuevos. La decisión sensata puede ser no rebajar, o incluso revisar si el precio anterior era bajo, sin olvidar el acceso de quienes lo necesitan.

### Separar el precio de lo demás

El ejemplo del temario pone la dificultad: ¿la subida se debe al precio? Ese mes también hubo una mención en un boletín. Pudo haber un cambio de temporada, una novedad del mismo autor, una mejora de la posición en la tienda, una campaña de pago o simplemente variación aleatoria.

![Secuencia para analizar un cambio de precio: registrar lo que ocurrió, aislar otros factores, calcular unidades e ingreso y concluir con límites](../../../assets/diagramas/clases/43-12-2.svg)

La secuencia obliga a registrar las condiciones y buscar otros factores antes de concluir. Sostiene que la cifra de elasticidad es tan buena como el control de esos factores. Deja de valer si no hay periodo de comparación limpio: entonces el resultado es solo una descripción de dos meses.

Para acercarte a un efecto del precio: compara periodos de igual duración; elige un mes anterior sin promociones; anota todas las acciones; repite la prueba en otro momento; y si puedes, compara con un título parecido al que no le cambiaste el precio. Si el título de control también subió, una parte de la subida no fue el precio.

### El corto plazo y el largo

Una rebaja puede adelantar compras: quienes iban a comprar más adelante compran ahora. Entonces las ventas caen después y el balance de todo el periodo es menor. Mira al menos las semanas posteriores al cambio. También puede ocurrir lo contrario, que la rebaja traiga lectores que después compran otros títulos; es una hipótesis que requiere seguir a quién compró, algo que rara vez permiten los datos.

### Precio de referencia y percepción

Los lectores comparan el precio con lo que esperan pagar. Si tu libro suele estar a 8, verlo a 6 puede parecer oportunidad; si tu libro está siempre en rebaja, 6 se convierte en el precio real y volver a 8 parece subir. Las rebajas frecuentes erosionan la expectativa. Decide cuántas veces al año harás rebajas y con qué motivo.

### Precios en impreso y sus reglas

El libro impreso tiene restricciones que el digital no: en algunos países existen regulaciones sobre el precio de venta, y las librerías y distribuidoras tienen acuerdos sobre descuentos. Si cambias el precio de un libro ya en el mercado, considera las etiquetas, los ejemplares en manos de librerías y los contratos. Verifica la ley y los acuerdos aplicables; no es asesoría legal.

### Digital: comisiones y tramos

Las plataformas de libros digitales suelen aplicar porcentajes distintos según el precio o el mercado. Cuando eso ocurre, una rebaja puede cambiar de tramo y dejar un porcentaje menor, con un efecto sobre el margen mucho mayor que la rebaja. Antes de mover un precio, lee las condiciones vigentes en la fecha de la prueba y calcula el margen con ellas. No las recuerdes de memoria: cambian.

### Probar precios de forma responsable

Puedes hacer pruebas: cambiar el precio durante un periodo definido, escribiendo antes qué resultado esperas y qué harás. No muestres precios distintos a personas en la misma tienda al mismo tiempo de forma engañosa o discriminatoria; además de problemas de confianza, puede haber normas sobre ello. Anuncia las ofertas con fecha de inicio y fin verdaderas. Las urgencias inventadas son engaño.

### El desplazamiento desde otros formatos y títulos

Una rebaja del digital puede quitar ventas al papel: quien iba a comprar el impreso compra el archivo porque ahora la diferencia es mayor. Las unidades digitales suben y las impresas bajan, y el balance total puede ser menor. Lo mismo ocurre entre títulos del mismo autor: la oferta de uno puede restar a otro. Se llama **canibalización** y conviene mirar la obra completa, no solo el formato que cambiaste.

Con datos inventados: el digital pasa de 200 a 300 unidades y el impreso de 40 a 30 en el mismo mes. Si el margen del impreso es de 8 por ejemplar, se perdieron 80 de margen en papel. La ganancia neta del digital de 140 se reduce a 60. No sabes si la caída del impreso se debió a la rebaja o al azar, con cifras tan pequeñas, pero registrarla evita presentar un balance incompleto.

### Segmentos distintos, respuestas distintas

El precio no afecta igual a todos. Estudiantes, regaladores, lectores fieles y compradores casuales reaccionan de modo diferente, y el peso de cada grupo cambia con la temporada. Por eso una elasticidad medida en un momento de regalos puede no repetirse en otro. Cuando no puedas separar segmentos, que es lo habitual, recuerda que tu cifra es un promedio de reacciones opuestas.

Hay además efectos de acceso. Para quien tiene poco presupuesto, una rebaja puede ser la diferencia entre leer o no. Decidir el precio solo por el ingreso ignora a esos lectores. Puedes atenderlos con ofertas en fechas específicas, ediciones económicas, préstamo en bibliotecas o condiciones para instituciones, según lo que permitan tus contratos.

### Una serie de cambios, no un solo punto

Con dos observaciones solo puedes dibujar un segmento. Si has probado tres o cuatro precios en momentos distintos y comparables, verás la forma de la relación. Con datos inventados: a 10, 150 ventas; a 8, 200; a 6, 300; a 4, 330. El ingreso total sería 1.500, 1.600, 1.800 y 1.320. Las unidades siguen creciendo cuando el precio baja, pero entre 6 y 4 crecen poco y el ingreso cae. Nada obliga a que la elasticidad sea la misma en cada tramo. En este ejemplo, el ingreso total es mayor alrededor de 6, antes de comisiones.

Las pruebas en distintos momentos no son comparables del todo, así que la forma es orientativa. Aun así, enseña a no extrapolar: que rebajar de 8 a 6 haya funcionado no implica que de 6 a 4 funcione.

### El ingreso que más importa

Si quieres el precio con mayor resultado, mira el margen total, no el ingreso total. Con un costo por ejemplar de 0 y comisión del 30 %, el margen es proporcional al ingreso, y el máximo coincide. Con costo por ejemplar, por ejemplo 2 en papel, el margen por unidad se reduce proporcionalmente más en los precios bajos y el máximo se desplaza hacia arriba. Con los precios 10, 8, 6 y 4, margen unitario de 5, 3,6, 2,2 y 0,8 (7, 5,6, 4,2 y 2,8 de neto menos 2), el margen total sería 750, 720, 660 y 264: el máximo está en 10, no en 6. El mismo comportamiento de la demanda da otra decisión cuando hay costos.

### Comunicación de los cambios

Cuando cambies un precio, piensa en quienes ya compraron. Una rebaja muy poco después de un lanzamiento puede molestar a los primeros compradores. Una subida merece una razón clara, como una edición revisada. Anuncia las ofertas con plazos reales y no anuncies un «precio anterior» que nunca estuvo vigente: es engañoso y puede estar prohibido por la ley de tu país.

### El precio en la relación con los canales

Cambiar un precio afecta a quienes venden tu libro. Las librerías con existencias pueden verse obligadas a remarcar; las distribuidoras, a actualizar catálogos; las bibliotecas e instituciones, a renegociar presupuestos. Avisa con antelación cuando corresponda y coordina la fecha. Un precio distinto en la web propia y en las librerías puede tensar la relación y, según la normativa local, puede no estar permitido.

### Registrar el historial de precios

Lleva una tabla con fecha de cada cambio, precio, tienda, motivo y acciones simultáneas. Sin ella, dentro de un año nadie podrá reconstruir por qué un mes vendió más. Es el mismo hábito de trazabilidad que usaste con las fuentes, aplicado a una palanca que se mueve con facilidad y se olvida con la misma rapidez.

### Precio de lanzamiento y precio de fondo

Un libro nuevo y uno de hace tres años no están en la misma situación. En el lanzamiento hay atención, reseñas y un público que espera; en el fondo, las compras llegan por búsqueda y recomendación. Un precio más bajo al inicio puede facilitar que la gente se anime y luego subir, o ser el mismo desde el principio. Lo que importa es decidirlo antes y decirlo cuando corresponda, para que nadie sienta que fue engañado.

En el caso de Camila, el libro tiene tres años. Una rebaja puede servirle para que lectores nuevos lo descubran, con un precio que no espera sostener. Si su meta es esa, la medida no es solo el ingreso del mes sino, quizá, cuántas de esas personas vuelven a buscar su obra. Esa segunda medida no la tiene, así que no puede usarla para justificar nada todavía.

### Ofertas, paquetes y lectura por suscripción

No solo se cambia el precio de un ejemplar. Se puede ofrecer el libro en un paquete con otros, incluirlo en una suscripción, regalar un capítulo o dar una oferta a quienes ya están en el boletín. Cada forma cambia qué se mide. En un paquete, el precio de cada obra es una asignación convencional; en una suscripción, la compra se sustituye por lectura. No mezcles estos resultados con la elasticidad del precio de venta unitaria: son otras cosas y necesitan sus propios indicadores.

### Elasticidad cruzada: cuando manda el precio de otro

La demanda de tu libro también depende del precio de libros que compiten. Si un título comparable rebaja fuerte durante tu prueba, tus ventas pueden caer sin que hayas cambiado nada. Se llama elasticidad cruzada y rara vez puedes medirla. Basta con anotar, al hacer tu prueba, si observas cambios notorios de precio en los comparables de tu segmento, igual que anotas un feriado o una reseña.

### Redondear y el precio psicológico

Se suele decir que un precio terminado en 9 vende más que uno redondo. Puede tener efecto en algunos contextos y no en otros. No lo des por hecho ni bases en ello una decisión grande. Si te interesa, pruébalo como cualquier otro cambio, con periodos comparables y la conclusión limitada a tu caso.

### El tiempo que tarda en verse el efecto

Una rebaja puede no notarse el primer día: las plataformas actualizan precios con demora, las listas de correo responden en varios días y las tiendas muestran el cambio a distinto ritmo. Antes de decidir que no funcionó, espera al menos hasta cubrir un ciclo completo y comprueba que el precio nuevo estuviera realmente visible. Un cambio que nunca llegó a mostrarse no dice nada sobre la demanda.

### Cómo leer la variación antes de atribuirla

Antes de llamar efecto a una diferencia de unidades, compárala con la oscilación habitual del libro. Si en los seis meses anteriores las ventas mensuales variaron entre 170 y 230 sin ningún cambio, un mes de 300 está muy por encima del rango y apunta a que algo ocurrió. Si hubieran variado entre 120 y 310, 300 no diría nada. La misma regla de la clase de estadística básica vale aquí: primero la historia, después la explicación.

Aun cuando el salto sea claro, «algo ocurrió» no equivale a «fue el precio». El salto indica que hay que buscar la causa entre las condiciones que cambiaron, y la mención en el boletín es una candidata tan seria como la rebaja. Por eso la prueba siguiente debe separar ambas.

### Una decisión que se puede deshacer

El precio digital se cambia en poco tiempo y se revierte igual de rápido, y eso permite experimentar. El precio de un libro impreso ya distribuido es más difícil de mover, porque hay ejemplares en manos de otros, etiquetas y acuerdos. Ajusta el tamaño del experimento a la reversibilidad: prueba libremente en lo que puedes deshacer y piensa dos veces antes de tocar lo que no.

### Escribir la regla antes del resultado

Define por adelantado tres cosas: qué resultado te haría mantener el precio nuevo, cuál te haría volver al anterior y cuál te haría repetir la prueba. Con esas tres líneas, la conversación posterior se centra en si se cumplieron las condiciones y no en lo que a cada uno le gustaría que hubiera pasado.

### Costos de producir y costos de vender

El precio debe cubrir en algún plazo lo que costó hacer el libro, pero esos costos ya gastados no cambian con la demanda. Si la corrección y la portada se pagaron hace tres años, no deben influir en cuánto rebajar hoy; lo que sí influye es el margen que cada venta adicional aporta. Confundir ambos lleva a mantener precios altos «porque costó mucho» a un libro que ya casi no se mueve, o a rechazar una rebaja que habría sumado.

Los costos que sí crecen con cada venta, como comisiones, impresión o envío, entran en el cálculo del margen. Haz la lista de cuáles son de cada tipo y revisa que la tabla del margen solo reste los segundos. La recuperación de la inversión se evalúa aparte, con el total de margen acumulado.

### Leer la curva sin extrapolar

Una curva dibujada con cuatro puntos inspira confianza excesiva. Solo conoces lo que ocurrió entre el precio más bajo y el más alto que probaste, y en ciertos momentos. No sabes qué pasaría a 15 ni a 2, y no tienes derecho a prolongar la línea. Marca en el gráfico el rango observado y escribe que fuera de él no hay datos.

Lo mismo aplica a otro formato o a otro público: la elasticidad del digital no dice nada seguro sobre el impreso, ni la de los lectores de tu boletín sobre quienes llegan por una tienda. Cada extrapolación es una nueva hipótesis.

### Cuando el precio no es la razón

A menudo un libro se vende poco y la causa no es el precio. Puede que nadie lo encuentre, que la portada no comunique el contenido, que la descripción no diga para quién es o que simplemente haya pocos interesados. Bajar el precio en esos casos regala margen sin arreglar el problema. Antes de rebajar, pregunta si las personas que llegan a la ficha compran: si casi nadie llega, el problema está en la visibilidad; si llegan y no compran, puede estar en la propuesta o en el precio, y las dos se pueden probar por separado.

### Comunicar la conclusión a quien decide

Quien decide el precio no necesita la fórmula, sino las consecuencias. Presenta en tres líneas qué pasó, cuánto del cambio puede atribuirse al precio y qué pasaría con el ingreso neto en los escenarios que consideras plausibles. Evita decir «la elasticidad es −2» sin explicar que proviene de dos meses y una mención ajena. Si hay un número que cambia la decisión, como el umbral de unidades, ponlo delante: es lo que la persona puede comprobar contra la realidad cuando llegue el siguiente mes.

Incluye también lo que se haría si la nueva prueba contradice la primera. Saberlo de antemano evita defender la primera conclusión por orgullo.

### Preguntas que conviene hacerse antes de rebajar

Cuatro preguntas ordenan la decisión. ¿Qué quiero lograr: ingreso este mes, lectores nuevos, vaciar existencias o dar acceso? ¿Qué número miraré para saberlo y cuándo? ¿Cuál es el peor resultado razonable y puedo asumirlo? ¿Cómo volveré atrás si no funciona? Si no puedes contestar la primera, cualquier resultado parecerá bueno o malo según quién lo mire. Si no puedes contestar la última, la rebaja no es una prueba sino un cambio permanente disfrazado, y merece tratarse con el cuidado que exige uno.

Anota las respuestas junto al registro de precios. Cuando vuelvas a plantearte una rebaja, tendrás delante lo que pensaste la vez anterior y lo que pasó después.

### Guardar la evidencia de la prueba

Conserva las ventas diarias de todo el periodo, no solo los totales. Con ellas podrás rehacer el análisis si cambias de método, excluir una semana anómala con criterio o comparar con la siguiente prueba. Los totales mensuales, en cambio, no permiten volver atrás y esconden justamente los detalles, como una mención o un feriado, que explican la mitad de las diferencias.

### Cuando no hay suficientes ventas

Con diez o veinte ventas al mes, la variación aleatoria es tan grande que una prueba de precio casi nunca decide. Si las unidades pasan de 12 a 15, no puedes hablar de elasticidad. En ese caso, fija el precio con criterio: comparables, costos, valor para el lector y coherencia con tu catálogo, y revisa en un plazo largo.

### El precio también es una promesa

El precio comunica algo sobre el libro y sobre la relación con quienes lo compran. Maximizar el ingreso de un mes no es siempre lo correcto. Bibliotecas, escuelas y lectores con menos recursos merecen consideración; a veces una edición más económica o un préstamo digital cumplen ese fin mejor que rebajar para todos.

![Cuatro cuadrantes que cruzan sensibilidad de la demanda alta o baja con margen por ejemplar alto o bajo para orientar la decisión de precio](../../../assets/diagramas/clases/43-12-3.svg)

El cuadro cruza la sensibilidad con el margen. La conclusión que sostiene es que la decisión requiere ambas cosas. Deja de valer como regla automática: las categorías son aproximaciones y el contexto, como la competencia o el valor cultural, puede pesar más.

## Ejemplo guiado

### Caso: la rebaja de Camila

Ficticio.

**Antes.** «Bajé el precio y vendí 50 % más. Elasticidad −2. Dejo el precio en 6».

**Paso 1: registro.** Precio 8 durante el mes anterior; 6 durante el mes de prueba. Sin otras promociones pagadas; una mención en un boletín ajeno en la segunda semana.

**Paso 2: cálculo.** Elasticidad simple −2; punto medio −1,4. Ingreso total 1.600 a 1.800. Neto, con la comisión supuesta del 30 %, 1.120 a 1.260.

**Paso 3: umbral.** Para ganar lo mismo, 267 ventas. Vendió 300.

**Paso 4: factores.** La mención pudo traer parte de las 100 adicionales. En la semana de la mención se vendieron 112 ejemplares, 16 al día; en los otros 23 días, 188, unos 8,2 al día. Eso sugiere que la mención pesó.

**Paso 5: estimar sin la mención.** Si el exceso de esa semana sobre el ritmo del resto, unos 55 ejemplares, se atribuye a la mención, quedarían cerca de 245 unidades por precio y ruido. Es una suposición gruesa: 245 queda por debajo del umbral de 267.

**Paso 6: conclusión.**

> «Con el precio en 6 las ventas fueron 300 frente a 200 el mes anterior. Parte puede deberse a una mención en un boletín. Si se descuenta la semana de la mención, las ventas quedan cerca de 245, bajo el umbral de 267 para mantener el ingreso neto. No puedo afirmar que la rebaja fuera rentable. Repetiré la prueba en un mes sin menciones».

**Después.** Camila vuelve a 8, programa la segunda prueba para un mes corriente y anota el plazo de observación posterior.

### La segunda prueba, planificada

Para la repetición, Camila deja escrito lo siguiente. Precio 6 durante cuatro semanas sin menciones programadas ni publicidad; comparación con las cuatro semanas anteriores a precio 8; umbral de 267 ventas para mantener el ingreso neto; observación de las tres semanas posteriores. Si aparece una mención inesperada, anota las fechas y analiza el periodo con y sin ella. Si las ventas quedan entre 240 y 290, dirá que no puede distinguir con ese volumen y mantendrá el precio anterior. Fijar ese margen de indecisión antes de ver el resultado impide que cualquier cifra cercana al umbral se lea como victoria.

### Caso breve: el manual que no se mueve

Ignacio Reyes, ficticio, vende un manual de jardinería de 20 a 18 y las ventas pasan de 40 a 42. La elasticidad simple es −0,5 y, con ventas tan pequeñas, las dos unidades son indistinguibles del azar. Conclusión: no hay evidencia de respuesta y la rebaja cuesta dinero. Vuelve a 20.

## Práctica

### Taller: análisis de un cambio de precio

**Materiales.** Ventas diarias o semanales antes y después de un cambio real o inventado, hoja de cálculo.

**Tiempo.** 100 minutos.

1. **Registro (10 min).** Precios, fechas, tienda, condiciones.
2. **Comparabilidad (15 min).** Elige periodos y anota otras acciones.
3. **Cálculo (20 min).** Unidades, ingreso bruto y neto, margen.
4. **Elasticidad (10 min).** Ambos métodos.
5. **Umbral (10 min).** Unidades necesarias para compensar.
6. **Factores (20 min).** Lista y, si puedes, control.
7. **Conclusión (15 min).** Con límites y próxima prueba.

**Entregables.** `elasticidad.md` y la hoja con datos.

**Si no tienes un cambio propio.** Inventa un mes anterior y uno posterior con ventas diarias, introduce en el posterior una segunda causa sin decírsela a quien revise y pídele que descubra qué parte del aumento no puede atribuirse al precio. El ejercicio enseña por qué conviene registrar las condiciones desde el primer día.

## Ejercicios

En cada ejercicio escribe el método, los porcentajes y una frase sobre lo que el número no permite afirmar.

### 1. Elasticidad simple

Precio de 10 a 9; unidades de 500 a 560. Calcula.

**Criterio de aceptación:** porcentajes visibles. **Solución comentada:** +12 % / −10 % = −1,2, elástica.

### 2. Ingreso

Con los datos anteriores, ¿sube el ingreso total?

**Criterio:** dos ingresos. **Solución comentada:** 5.000 a 5.040; sube 40, muy poco.

### 3. Umbral

Margen unitario pasa de 6 a 5 y antes vendías 300. ¿Cuántas necesitas?

**Criterio:** cálculo. **Solución comentada:** 1.800 / 5 = 360.

### 4. Confusión

Propón tres factores distintos del precio que podrían explicar una subida en diciembre.

**Criterio:** cada uno comprobable. **Pista:** regalos, promociones, novedades.

### 5. Prueba mejor

Diseña una prueba de precio para un libro con 60 ventas al mes. Di si es posible concluir.

**Criterio:** reconoces el ruido. **Pista:** la raíz de 60 es cerca de 8.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| «Vendí más, gané más» | Solo se miran unidades | Calcula neto y margen |
| Atribuir todo al precio | No se registran otros factores | Lista y compara con control |
| Extrapolar a otro libro | Elasticidad tratada como constante | Mide cada caso |
| Ignorar tramos de comisión | Se usa una regla recordada | Verifica condiciones vigentes |
| Rebajas continuas | Se busca el pico inmediato | Plan anual y valor de referencia |
| Decidir con diez ventas | Ruido | Declara que no se puede concluir |

El error más común es celebrar más unidades sin contar el dinero que queda. El más dañino a largo plazo es convertir la rebaja en hábito, porque baja el precio que los lectores consideran normal.

## Autoevaluación

**1. ¿Qué significa una elasticidad de −2?**

<details><summary>Respuesta</summary>

Que, en ese intervalo, las unidades cambian en proporción el doble que el precio y en sentido contrario.

</details>

**2. ¿Por qué hay dos métodos?**

<details><summary>Respuesta</summary>

Porque el porcentaje depende de la base; el punto medio usa el promedio para que el resultado no dependa del sentido del cambio.

</details>

**3. ¿Cuándo baja el ingreso total al rebajar?**

<details><summary>Respuesta</summary>

Cuando la demanda es inelástica: las unidades crecen menos en proporción que la rebaja.

</details>

**4. ¿Por qué el ingreso total no basta?**

<details><summary>Respuesta</summary>

Porque importa lo neto tras comisiones y costos por unidad; el margen puede caer aunque el ingreso suba.

</details>

**5. Margen antes 4 y 250 ventas; después 3. ¿Umbral?**

<details><summary>Respuesta</summary>

1.000 / 3, unas 334 ventas.

</details>

**6. ¿Cómo distinguir precio de una promoción simultánea?**

<details><summary>Respuesta</summary>

Comparando con periodos sin promoción, con un título de control o repitiendo la prueba sin ella.

</details>

**7. ¿Qué mirarías después de una rebaja?**

<details><summary>Respuesta</summary>

Las semanas posteriores, por si la rebaja adelantó compras.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Demanda | demand | Relación entre precio y cantidad comprada. |
| Elasticidad de precio | price elasticity | Variación porcentual de cantidad entre la de precio. |
| Elástica | elastic | Valor absoluto mayor que uno. |
| Inelástica | inelastic | Valor absoluto menor que uno. |
| Ingreso total | total revenue | Precio por unidades. |
| Ingreso neto | net receipts | Lo que queda tras comisiones. |
| Margen unitario | unit margin | Neto menos costo por ejemplar. |
| Precio de referencia | reference price | Precio que el comprador espera pagar. |
| Grupo de control | control group | Sin el cambio, para comparar. |

## Evidencia y criterio de aceptación

**Artefacto:** análisis de un cambio de precio con unidades, ingresos antes y después y una conclusión con límites.

Lista de verificación:

- Precios, fechas y condiciones registrados.
- Unidades e ingreso bruto y neto, antes y después.
- Elasticidad con método declarado.
- Umbral de unidades compensatorias.
- Factores alternativos discutidos.
- Conclusión con límites y próxima prueba.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Solo unidades o causalidad sin reserva |
| Suficiente | Cálculos correctos y conclusión prudente |
| Sólido | Además, control de factores, efecto posterior y diseño de una prueba |

## Límites

La estimación con pocas observaciones es muy imprecisa. Los modelos de demanda serios usan más datos y técnicas que aquí no se enseñan. Las reglas de precios, comisiones y regulaciones cambian por país y plataforma; verifica su vigencia. La ley sobre competencia, precio fijo u ofertas puede limitar lo que se puede hacer: no es asesoría legal.

Considera la equidad y el acceso antes de subir precios que afecten a estudiantes o bibliotecas. No uses datos personales para mostrar precios distintos sin base legal y sin transparencia. Si usas inteligencia artificial para calcular, comprueba las fórmulas y declara el uso.

### ¿Puedo usar una elasticidad que leí en un estudio?

Solo como contexto. Corresponde a otro mercado, formato y momento; no la apliques a tu libro sin comprobar.

### ¿Y si el libro casi no tiene costo por ejemplar?

En digital sin costo variable, maximizar el ingreso neto y el margen coincide salvo por tramos de comisión. Aun así, quedan el valor percibido, la relación con lectores y la compatibilidad con la edición impresa.

### ¿Debo subir el precio si la demanda es inelástica?

No automáticamente. Piensa en el valor para el lector, en el acceso, en la relación con las librerías y en la competencia. La elasticidad estimada es frágil, así que una subida grande sobre una base débil puede salir mal. Si decides probar, hazlo en un tramo moderado, con plazo de revisión y una razón que puedas explicar.

### ¿Cuánto debe durar una prueba?

Lo suficiente para cubrir el ciclo semanal y acumular ventas; con poco volumen, meses.

## Fuentes

- Manuales introductorios de microeconomía sobre demanda y elasticidad: definiciones y cálculo por punto medio (sugerida, no consultada en esta versión).
- Amazon KDP, ayuda sobre KDP Reports: confirma que las regalías estimadas pueden no coincidir con lo que se paga y cuándo se actualizan (oficial, consultada el 2026-12-26).
- Condiciones de precios y comisiones de cada plataforma que uses, con fecha de consulta (sugerida, no consultada en esta versión).
- Normativa sobre precio de venta del libro y ofertas en tu país (sugerida, no consultada en esta versión).
- John B. Thompson, Merchants of Culture: contexto sobre precios y descuentos en la edición comercial angloamericana (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Se une a Economía de la industria del libro, a Economía del autor y a Analítica de plataformas de autopublicación. Alimenta la recomendación de tirada de la clase de pronóstico.

La siguiente clase, Análisis de catálogo y portafolio, mira el conjunto de tus títulos para decidir cuáles sostienen la editorial, cuáles revisar y cuáles retirar.

---

<div align="center">

**[← Clase 43.11](../../43/11/README.md) · [📘 Bloque 43](../../../partes/43-datos-analitica-y-economia-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 43.13 →](../../43/13/README.md)**

[⏮ Bloque 42](../../../partes/42-historia-del-libro-y-de-la-edicion.md) · [Bloque 44 ⏭](../../../partes/44-critica-y-teoria-literaria.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
