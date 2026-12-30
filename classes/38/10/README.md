<div align="center">

# 📗 Clase 38.10 — Gestión de inventario y devoluciones

**Bloque 38 · La editorial como empresa · clase 10 de 24**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 38.09](../../38/09/README.md) · [📘 Bloque 38](../../../partes/38-la-editorial-como-empresa.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 38.11 →](../../38/11/README.md)**

[⏮ Bloque 37](../../../partes/37-propiedad-intelectual-y-derechos.md) · [Bloque 39 ⏭](../../../partes/39-direccion-y-gerencia-editorial.md)

</div>

---

**Roles que más usan esta parte:** [Editor/a de adquisiciones](../../../roles/editor-adquisiciones.md) · [Editor/a de colección o serie](../../../roles/editor-coleccion.md) · [Gerente / director/a editorial](../../../roles/gerente-editorial.md) · [Gerente comercial y de ventas](../../../roles/gerente-comercial-ventas.md) · [Publisher y fundador/a de microeditorial](../../../roles/publisher-microeditor.md) · [Productor/a audiovisual y escénico](../../../roles/productor-audiovisual-escenico.md)

## Antes de empezar

En la proyección de caja viste que las devoluciones reducen y retrasan los cobros, y en el presupuesto que una novedad puede vender menos de lo previsto. Ahora mirarás lo que queda: los libros guardados en bodega, los que están en librerías y los que vuelven. Necesitas tus hojas de costos, de reparto y el presupuesto.

El caso es Editorial Arrayán, ficticia, al cierre de un año. Todas las cifras son inventadas, en unidades monetarias (um). Tomás Rey lleva el registro de existencias y la editora Inés Valdés decide qué hacer con cada título.

Vas a producir `inventario.md`: un informe de inventario con rotación, ejemplares inmovilizados, provisión de devoluciones y una decisión por título. No necesitas un sistema especializado; con una hoja de cálculo y disciplina basta para una casa pequeña.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Contar las existencias reales por ubicación y explicar las diferencias.
2. Calcular rotación y meses de stock de cada título.
3. Distinguir venta firme de consignación y registrar cada una correctamente.
4. Estimar una provisión de devoluciones y revisarla con datos.
5. Decidir qué hacer con ejemplares de baja venta comparando costo y alternativas.
6. Redactar un informe de inventario que permita actuar.

## Por qué importa

Los libros en bodega no son un tesoro inmóvil: ocupan espacio, requieren cuidado, pueden dañarse y representan dinero que no se puede usar. Los libros en librerías tampoco son dinero hasta que se venden y se liquidan. Y los que vuelven pueden cambiar las cuentas de un año que parecía bueno.

Una editorial que no mira su inventario descubre tarde que reimprimió lo que ya tenía, que dejó sin existencias un título que se pedía o que contó como ingreso libros que regresaron. Mirarlo cada cierto tiempo permite decidir con datos.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Existencias | Ejemplares por ubicación | Sin conteo no hay decisión |
| Rotación | Ventas respecto del stock | Muestra qué se mueve |
| Consignación | Entrega que se paga al vender | No es ingreso hasta liquidar |
| Provisión | Estimación de lo que volverá | Evita sobreestimar el resultado |
| Liquidación de stock | Decisión sobre sobrantes | Libera espacio y capital |

## La idea, paso a paso

### Qué es el inventario

El **inventario** son los ejemplares que la editorial posee y no ha vendido definitivamente, además de, en su caso, materiales y obras en curso. Para nuestro propósito, lo importante son los libros terminados: en la bodega propia, en la distribuidora, en consignación en librerías, en préstamo a ferias o en poder de vendedores.

El primer trabajo es saber dónde están. Un número total sin ubicación no sirve: 400 ejemplares repartidos en veinte librerías no son lo mismo que 400 en tu estantería.

### El conteo y la conciliación

Cada periodo conviene hacer un **conteo físico** de lo que está en tu poder y compararlo con los registros. Lo que no coincide se investiga: un envío sin anotar, un daño, una pérdida o un error de conteo.

La **conciliación** de un título se puede escribir así: tirada impresa, más reimpresiones, menos vendidos, menos entregados sin cargo, menos destruidos o donados, debe igualar las existencias más lo que está en manos de terceros. Si queda una diferencia, se documenta.

**Ejemplo.** De 1.000 ejemplares del ensayo: 430 vendidos confirmados, 40 de cortesía, 6 dañados, 200 en librerías en consignación y 320 en bodega. Suman 996. Faltan 4. Puede ser un envío sin registrar; se revisa antes de cerrar.

### El recorrido del ejemplar

![Secuencia del recorrido de un ejemplar: imprenta, bodega, envío a librería, venta o devolución, revisión y destino final](../../../assets/diagramas/clases/38-10-1.svg)

La secuencia muestra que el ejemplar cambia de estado varias veces antes de generar un ingreso definitivo. La conclusión es que entregar no es vender y que el inventario se extiende hasta las librerías. La secuencia deja de valer en la venta directa, donde la venta ocurre al entregar, salvo devoluciones del comprador según la ley aplicable.

### Cuánto cuesta guardar

Guardar libros tiene costos visibles e invisibles. Visibles: arriendo del espacio o tarifa de almacenamiento, seguro, transporte entre lugares. Invisibles: el capital que está en esos ejemplares y no se puede usar en otro proyecto, el deterioro por humedad o luz, las horas de contar y ordenar.

Para estimarlo, suma el costo del espacio y lo que valoras el capital inmovilizado. Si 600 ejemplares con costo de 2,40 um cada uno representan 1.440 um, y el dinero te cuesta un 1 % mensual, son unas 14 um al mes solo en capital, además del espacio. Con esos números, un libro que no se mueve deja de ser gratis.

### Rotación y meses de stock

La **rotación** mide cuántas veces se vende y repone el stock en un periodo. Se calcula, en unidades, dividiendo lo vendido en un año por el stock promedio. Si vendiste 600 y el stock promedio fue 400, la rotación es 1,5.

Los **meses de stock** responden algo más directo: con las ventas actuales, ¿cuántos meses duran las existencias? Stock dividido por venta mensual promedio. Si quedan 320 y se venden 20 al mes, hay 16 meses.

Ambas cifras son promedios y pueden engañar. Un libro que se vende casi todo en diciembre tiene un promedio anual que no sirve para julio. Mira el ritmo de los últimos meses y el mismo periodo del año anterior.

### Ejemplares inmovilizados

Llamaremos **inmovilizados** a los ejemplares que, al ritmo actual, no se venderán en un plazo que la casa considera razonable. El plazo es una decisión: 18 meses, 24 meses u otro. Fíjalo y aplícalo a todos, con excepciones escritas.

Para Arrayán, con plazo de 24 meses: si un título tiene 500 ejemplares y vende 10 al mes, en 24 meses saldrán 240; 260 quedan inmovilizados. A 2,40 de costo, son 624 um.

### Consignación y venta firme

En la **consignación**, la librería recibe los libros y paga solo los que venda, devolviendo los demás en las condiciones acordadas. En la **venta firme**, paga lo que compra, con o sin derecho a devolución según lo pactado.

![Comparación entre venta firme, donde el comprador paga, y consignación, donde se paga solo lo vendido y el resto vuelve](../../../assets/diagramas/clases/38-10-3.svg)

La comparación muestra cuándo nace el ingreso en cada caso. En consignación, contar la entrega como venta infla el resultado. La figura deja de valer en acuerdos híbridos, como venta firme con derecho de devolución, que en la práctica se comportan como una venta con riesgo de retorno. Los términos dependen de cada acuerdo y la ley aplicable.

**Contraejemplo.** En diciembre, Arrayán entrega 300 ejemplares en consignación y anota 300 × 5,40 = 1.620 um como ingreso del año. En marzo vuelven 180. El año anterior queda con un resultado que no existió y la caja nunca recibió ese dinero.

Para registrar bien, lleva una cuenta de consignación por librería: entregados, vendidos informados, devueltos, saldo en tienda y fecha del último informe. Pide informes periódicos y reclama los atrasados.

### Provisión de devoluciones

Una **provisión** es una estimación de algo probable que todavía no ha ocurrido, y que se resta del resultado para no sobreestimarlo. En devoluciones, se estima qué parte de lo vendido con derecho a retorno volverá.

Se calcula con la experiencia propia: devueltos entre colocados en periodos anteriores, por tipo de título y canal. Sin experiencia, se usa un supuesto prudente declarado. Si las ventas con posibilidad de devolución son 3.000 um y esperas un 20 %, provisionas 600. Cuando llega la devolución real, se ajusta.

**Ejemplo.** Arrayán colocó novedades por 5.000 um en noviembre y diciembre. Históricamente volvió un 18 % de lo de esa temporada. Provisiona 900. En marzo vuelven 700; la diferencia de 200 mejora el periodo en que se conoce.

El tratamiento contable de las ventas con derecho de devolución y del inventario está regulado en las normas que aplique cada empresa. La NIIF 15 trata el ingreso de contratos con clientes, incluyendo importes variables, y la NIC 2 mide los inventarios al menor entre costo y valor neto realizable. Tu informe de gestión usa la misma prudencia, pero el registro legal lo define quien lleva la contabilidad.

### El valor de lo que queda

El inventario no vale lo que dice su precio de tapa. Como máximo vale lo que costó producirlo, y menos si no se podrá vender a un precio que cubra ese costo y los gastos de venta. Si el libro está dañado o desactualizado, el valor baja. Reconocerlo a tiempo evita una contabilidad que muestra riqueza donde hay cajas.

### Decidir qué hacer con lo que no se mueve

Cada título inmovilizado tiene varias salidas. **Mantener**, si hay un motivo de demanda futura. **Promover**, con ferias, presentaciones o propuestas a escuelas. **Rebajar**, cuando la ley y los acuerdos lo permiten. **Vender en lote** a un librero de saldos. **Donar** a bibliotecas u organizaciones, que puede tener beneficios o requisitos según la ley. **Reciclar o destruir**, cuando no hay otra opción. **Ofrecer al autor**, si el contrato lo prevé.

![Cuadrantes que cruzan rotación alta o baja con existencias altas o bajas para decidir reimprimir, mantener, promover o liquidar](../../../assets/diagramas/clases/38-10-2.svg)

La matriz cruza rotación y cantidad de existencias. Indica la primera dirección para cada caso. Deja de valer cuando hay razones no comerciales, como mantener disponible una obra de misión; entonces la decisión incluye el costo de esa permanencia.

La comparación justa entre opciones considera cuánto ingresa cada una, cuánto cuesta y qué efecto tiene en la reputación y en las relaciones. Liquidar en lote a 1 um puede ser mejor que guardar dos años un libro que no se venderá.

### Reimprimir o dejar agotar

Antes de reimprimir, compara ritmo de venta, costo de la nueva tirada y si el libro cumple una función. La impresión digital en tiradas cortas reduce el riesgo. Anota el **punto de reposición**: el nivel de existencias en que hay que decidir, teniendo en cuenta cuánto tarda la imprenta. Si vende 20 al mes y la imprenta tarda dos meses, con 60 ya conviene decidir.

### Controles sencillos

Un registro fiable necesita reglas simples: cada salida se anota el mismo día, cada devolución se revisa al llegar y se clasifica como vendible o dañada, cada envío a feria se registra con quién y cuándo vuelve. Un responsable y una revisión mensual bastan para una casa pequeña. Sin reglas, el mejor sistema se llena de errores.

### Registrar movimientos sin perder el hilo

El inventario de una casa pequeña se mantiene con un libro de movimientos: cada línea dice la fecha, el título, la cantidad, el origen, el destino y el motivo. Con eso se reconstruye cualquier saldo. Las cantidades en poder de cada librería o distribuidor son solo sumas de movimientos.

Conviene usar un conjunto cerrado de motivos, como producción, venta firme, envío en consignación, venta informada en consignación, devolución vendible, devolución dañada, cortesía, muestra, donación y baja. Si cada persona escribe el motivo a su manera, la hoja no se puede resumir. Un desplegable basta.

Anota también quién hace el movimiento cuando la mercadería cambia de manos. Una caja que sale a una feria con una colaboradora y vuelve a medias, sin registro, es el origen habitual de las diferencias que aparecen en el conteo. El registro no es desconfianza: es que dos personas no recuerdan igual.

### Estimar la devolución sin historia propia

Cuando no hay datos, se parte de un supuesto, se dice que lo es y se corrige pronto. Puedes preguntar a la distribuidora cómo se comporta el tipo de libro, mirar lo que ocurre con libros similares que conozcas de primera mano y distinguir entre temporada y género. Un libro de regalo de temporada suele volver más que un título de fondo que las librerías piden según su venta.

Usa un porcentaje para cada combinación relevante y no uno solo para todo. Las primeras cifras serán gruesas; en dos o tres temporadas tendrás las tuyas. Registra junto al porcentaje la fecha y la fuente, y cambia la provisión cuando la realidad difiera. Una provisión que nunca se revisa termina siendo un número de adorno.

### La liquidación de la distribuidora

La distribuidora suele enviar un informe con envíos, ventas, devoluciones, descuentos, comisiones y el monto a pagar. Ese informe es la fuente principal del inventario de terceros y conviene compararlo con tus registros cada vez.

Comprueba cuatro cosas: que las cantidades enviadas coincidan con tus guías, que las devoluciones correspondan a las cajas que recibiste, que el descuento aplicado sea el pactado y que no aparezcan cargos sin explicación. Si algo no cuadra, pregunta por escrito y dentro del plazo que fije el acuerdo, porque los plazos para reclamar pueden ser cortos. Anota la diferencia como pendiente y no la borres para que la hoja cuadre.

### Los ejemplares dañados

Los libros que vuelven no siempre vuelven como salieron. Puede haber cubiertas dobladas, etiquetas pegadas, humedad o marcas. Decide de antemano qué es vendible a precio completo, qué puede ofrecerse rebajado o como segunda calidad, según las reglas aplicables, y qué no se recupera. Revisa cada devolución al llegar; si las cajas esperan meses sin abrirse, los daños se descubren cuando ya no se puede reclamar.

La tasa de daño es un dato útil. Si un título vuelve dañado con frecuencia, puede que el acabado, el embalaje o la manipulación necesiten cambiar. Ese aprendizaje se traduce en la especificación de la siguiente tirada.

### Inventario y calendario

El stock no se mira solo al final del año. Antes de planificar una novedad, pregunta cuánto queda de la colección y de los libros anteriores del mismo autor: una novedad puede reactivar el fondo, pero si no hay existencias, esa venta se pierde. Antes de una feria, separa los ejemplares que irán y compruébalos al volver. Antes de una campaña escolar, mira si el tiraje de reposición llega a tiempo.

También conviene mirar el inventario antes de fijar la tirada siguiente. Si tres títulos de la misma línea tienen dos años de existencias, la tirada de la siguiente debería ser menor, y la diferencia en el costo unitario no justifica repetir el exceso.

### El costo de oportunidad

El **costo de oportunidad** es lo que dejas de hacer con un recurso por tenerlo en otra cosa. El dinero invertido en 480 ejemplares que venden 10 al mes no está disponible para la corrección del próximo libro ni para cubrir el valle de septiembre. El espacio tampoco. No aparece en ninguna factura, pero influye en las decisiones.

Una forma honesta de compararlo es preguntar: si hoy tuviera ese dinero en la cuenta, ¿volvería a gastarlo en estos ejemplares? Si la respuesta es no, sostenerlos es una decisión que conviene defender con otra razón, como el valor de la obra o un convenio.

### Informar con honestidad al autor

El inventario también es información para el autor. Si quedan muchos ejemplares, la casa puede conversar sobre actividades de promoción o sobre la compra a precio reducido si el contrato la prevé. Si el título se descataloga, el autor debe saberlo y conocer sus opciones, según lo pactado y la ley. No presentes la compra de sobrantes como una oportunidad que el autor no puede rechazar, ni condiciones otros pagos a que compre.

### Lo que el informe debe decir

Un informe de inventario útil cabe en una o dos páginas. Empieza con un resumen: total de ejemplares, valor al costo, cuántos están inmovilizados, riesgo estimado de devolución y las tres decisiones más urgentes. Sigue con la tabla por título y termina con supuestos y diferencias pendientes. Quien lo lee debe poder saber qué hacer el lunes.

Evita el informe que solo describe. «El título tiene muchos ejemplares» no es una decisión. «Quedan 480, a este ritmo duran 48 meses; propongo presentación en abril y revisar en octubre; si no superamos 20 al mes, ofrecemos 240 en lote» sí lo es.

### El libro digital no tiene bodega, pero sí control

Un libro electrónico no ocupa estantes, pero tiene versiones, archivos y condiciones de venta que conviene inventariar. Anota qué formatos existen de cada título, en qué tiendas están, qué versión es la vigente, con qué identificador y qué permisos cubren. Si se corrige una errata en el archivo, hay que saber dónde se ha actualizado y dónde no.

El riesgo no es el exceso de stock sino la confusión: vender una versión antigua, publicar un formato sin derechos o perder el archivo maestro. Guarda el archivo maestro en dos lugares y registra quién puede modificarlo.

### Ferias y préstamos

Las ferias mueven ejemplares de forma intensa y con poco papel. Prepara una guía de salida por cada feria, con cantidad por título, quién la lleva y quién la recibe. Al volver, cuenta juntos, separa dañados y registra ventas. Si se vende en efectivo, el registro del momento y la conciliación del dinero son parte del inventario.

Los préstamos a presentaciones o a librerías sin consignación formal son otra fuente de pérdidas. Trátalos como movimientos, con fecha de retorno.

### Decidir con un criterio por adelantado

Las decisiones sobre sobrantes se vuelven más difíciles cuando se toman con la caja delante y el apego presente. Define una regla al principio del año: por ejemplo, revisar en junio y diciembre los títulos con más de 24 meses de stock; probar una acción de promoción con plazo y meta; y, si no se cumple, elegir entre lote, donación o baja. La regla no sustituye el juicio, pero evita que la decisión se posponga indefinidamente.

Documenta las excepciones. Un título de misión puede tener stock para cinco años y estar justificado. Lo que no debe ocurrir es que todos se vuelvan excepciones.

### Cuándo pedir ayuda

Si el inventario es grande o la distribución compleja, puede convenir pedir asesoría a quien conozca la logística editorial, o revisar el acuerdo con la distribuidora. Si aparecen diferencias repetidas que no se explican, también conviene revisar los procesos y, en caso de posible pérdida o fraude, hacerlo con las garantías que correspondan.

### Valorar el inventario en el informe

Muestra dos cifras: unidades y valor al costo. Las unidades dicen cuánto espacio y trabajo hay; el valor dice cuánto capital está en juego. Si el valor neto realizable de un título es menor que su costo, por ejemplo porque solo se podrá vender en lote a 1 um y costó 2,55, anota esa rebaja. En el ejemplo de la traducción, 240 ejemplares a 2,55 cuestan 612 um; si solo se venderán a 1,20 y venderlos cuesta 0,10 cada uno, su valor neto realizable es 264 um, y la diferencia de 348 es una pérdida que conviene reconocer cuando se sabe, no cuando se vende.

### Cuánto imprimir la próxima vez

El inventario es la mejor fuente para la siguiente tirada. Si el título anterior de la colección vendió 500 ejemplares en el primer año y quedaron 480, imprimir de nuevo 1.000 repetiría el exceso. Mira el ritmo real, no la tirada anterior, y calcula la nueva cantidad con la demanda de un plazo definido, por ejemplo doce meses, más una reserva de seguridad pequeña para no agotar antes de que llegue la reposición.

Toma el caso del ensayo: vende unos 36 al mes en el primer año, pero el ritmo suele bajar después de la novedad. Si esperas 20 al mes durante el segundo año, son 240 ejemplares; con dos meses de plazo de imprenta y un colchón de un mes, 60 más. Una tirada de 300 es razonable si las 200 unidades en consignación no vuelven en masa. Si volvieran 100, habría 100 extras y bastaría imprimir 200. Esa cuenta se hace con la tabla delante, no con la memoria de que «se vendió bien».

### El cierre del periodo

Antes de cerrar un año, haz tres cosas en orden. Primero, registra todos los movimientos pendientes y solicita los informes atrasados de librerías y distribuidora. Segundo, cuenta lo que está en tu poder y concilia. Tercero, calcula provisión y rebajas de valor y anótalas con su justificación. Si el orden se invierte, se calculan provisiones sobre cifras que luego cambian.

Guarda una copia del conteo con fecha y quién lo hizo. El año siguiente, la comparación de ambos cierres dirá si el inventario crece más que las ventas, una señal de que se imprime demasiado o se promueve poco. Si las existencias crecen dos años seguidos, lleva la conversación al plan editorial: menos títulos, tiradas menores o más trabajo en los libros que ya existen.

### Un mismo libro en varios estados

Una fuente frecuente de confusión es que la palabra «stock» se usa para cosas distintas. Para producción son los ejemplares físicos en algún sitio; para ventas, lo que aún puede venderse; para contabilidad, lo que la empresa posee y tiene un valor. Un ejemplar en consignación está en el inventario de la editorial aunque no esté en su estante. Uno dañado puede estar en el estante y no valer nada. Cuando hables con otras personas, di a cuál te refieres.

### Cómo saber si el control está funcionando

Un sistema de inventario se prueba con sus resultados. Cuenta cuántas diferencias aparecen en cada conteo y cuánto tardas en explicarlas. Mira cuántas veces faltó un título que alguien quería comprar y cuántas reimpresiones se pidieron con existencias en otro lugar. Si las diferencias bajan, si las decisiones se toman en las fechas previstas y si ya no aparecen devoluciones que nadie esperaba, el control está sirviendo.

Si no mejora, no añadas más columnas. Pregunta dónde se rompe el registro: en la salida de la bodega, en el informe de la librería, en la feria o en la devolución. Arreglar ese punto con quien lo hace suele rendir más que cambiar de herramienta. Y acuerda una fecha para volver a mirar, porque un control que solo se revisa cuando hay un problema no permite distinguir un descuido aislado de una falla repetida.

### Un criterio para el conjunto del catálogo

Además de mirar cada título, mira el conjunto. Ordena los libros por valor inmovilizado y observa cuántos concentran la mayor parte del dinero atrapado. Con frecuencia unos pocos explican casi todo, y allí es donde conviene actuar primero. Ordenar por valor y no por unidades evita dedicar horas a libros baratos que ocupan poco mientras un título caro y lento sigue esperando una decisión.

### Cuando dos personas cuentan distinto

Si dos conteos del mismo estante no coinciden, no promedies. Cuenten de nuevo juntas, separando por título y estado, y revisen cajas abiertas, muestras y ejemplares apartados para pedidos. Las diferencias suelen venir de reglas distintas sobre qué contar, por ejemplo si los ejemplares reservados o dañados entran. Escribe la regla y vuelve a contar con ella; el número correcto es el que sigue la regla acordada y se puede repetir.

Haz el conteo en un momento sin salidas ni entradas, o anota las que ocurran mientras cuentas. Un envío que sale a mitad del conteo puede parecer una pérdida.

## Ejemplo guiado

### Caso 1: el informe de fin de año de Arrayán

El caso es ficticio. Tomás arma la tabla de tres títulos con venta anual, existencias, consignación y costo.

| Título | Ventas 12 meses | Bodega | En consignación | Meses de stock | Costo unitario |
| --- | --- | --- | --- | --- | --- |
| Ensayo del estero | 430 | 320 | 200 | 8,9 | 2,40 |
| Cuentos de Soto | 500 | 80 | 60 | 1,9 | 2,40 |
| Novela traducida | 120 | 480 | 90 | 48 | 2,55 |

Los meses de stock se calculan con bodega sobre venta mensual: 320 entre 35,8 son 8,9; 80 entre 41,7, 1,9; 480 entre 10, 48. La consignación se muestra aparte porque puede volver a la bodega.

**Paso 1, ensayo.** Rota bien. Mantener y revisar en tres meses; hay 200 en librerías que pueden volver.

**Paso 2, cuentos.** Quedan menos de dos meses en bodega. El punto de reposición ya se alcanzó. Cotizar reimpresión de 400 a 2,30, previo informe de consignación.

**Paso 3, traducción.** A 10 al mes, los 480 duran 48 meses. Con plazo de 24, quedan 240 inmovilizados, que valen 612 um al costo. Opciones: preparar una presentación con la traductora, proponer a una universidad, vender en lote a 1,20 los 240, que da 288 um, o dejarlos hasta el segundo año. Inés elige probar la promoción durante seis meses y, si la venta no llega a 20 al mes, ofrecer el lote.

**Paso 4, provisión.** En consignación hay 350 ejemplares en total. Con un retorno histórico del 25 % en este tipo de acuerdo, se prevén 88 devueltos que bajarán las ventas confirmadas futuras. Como la venta solo se registra al informarse, la provisión aquí es de espacio y de expectativa, no de ingreso ya contado.

**Paso 5, informe.** Una página: rotación, inmovilizados, riesgo de devolución, decisión por título, fecha de revisión y responsable.

### Caso 2: la venta que se devuelve

En noviembre se vendieron a una cadena 400 ejemplares con derecho de devolución, por 5,40 netos cada uno: 2.160 um. La casa provisionó el 20 %, 432. En febrero vuelven 110 ejemplares, 594 um. La diferencia de 162 se reconoce en el periodo actual y el porcentaje para la siguiente temporada se revisa a 25 %. Tomás guarda el dato: títulos de regalo en cadena vuelven más que en librerías independientes.

### Caso 3: la diferencia que apareció en el conteo

Al contar la bodega, Tomás encuentra 298 ejemplares del ensayo cuando la hoja dice 320. Faltan 22. No ajusta la cifra de inmediato. Primero revisa las guías de envío del trimestre y encuentra una remesa de 15 a una feria que volvió con 12, sin registrar las 3 vendidas en efectivo. Después, un envío de 10 a una librería de la zona que no estaba en la cuenta de consignación. Quedan 9 sin explicar.

Registra las tres ventas de feria con su fecha aproximada, suma las 10 a consignación y anota las 9 restantes como diferencia sin explicar, con un ajuste de inventario y una nota. Después cambia la regla: nadie saca libros de la bodega sin línea en el libro de movimientos, y quien los trae de vuelta los cuenta con otra persona. El conteo siguiente encuentra una diferencia de 1.

## Práctica

### Taller: informe de inventario

**Materiales.** Registro de existencias de tres títulos (real o inventado), ventas de doce meses, condiciones de consignación y costos unitarios.

**Tiempo.** Unos 90 minutos.

1. **Ubicaciones (10 min).** Lista dónde está cada título.
2. **Conciliación (15 min).** Verifica tirada contra salidas y existencias.
3. **Rotación y meses (20 min).** Calcula y anota el ritmo reciente.
4. **Inmovilizados (10 min).** Define plazo y calcula.
5. **Provisión (15 min).** Estima devoluciones con origen del porcentaje.
6. **Decisiones (20 min).** Para cada título, opción, razón, fecha y responsable.

**Entregables.** `inventario.md` e `inventario.csv`.

### Ensayo con error

Introduce una diferencia de 10 ejemplares y comprueba que la conciliación la detecta. Si no la detecta, falta una columna de salidas.

Antes de entregar el informe, pregunta si cada decisión tiene dinero, espacio y persona. Una promoción sin presupuesto es una intención; una liquidación en lote sin comprador es un deseo; una donación sin destinatario ni transporte es un problema que se aplaza. Si alguna de las tres cosas falta, escribe la fecha en que se resolverá.

Comunica las decisiones a quienes deben ejecutarlas, con fecha. Una resolución de liquidar o promover que solo vive en el informe no cambia nada en la bodega, y en la siguiente revisión encontrarás los mismos ejemplares en el mismo lugar, con seis meses más de espera.

Cuando repitas el informe en el siguiente periodo, usa las mismas columnas y el mismo plazo de inmovilización. Cambiar el criterio entre un cierre y otro hace imposible saber si el inventario mejoró o si solo se midió de otra manera.

## Ejercicios

### 1. Rotación

Vendidos 360, stock promedio 240. ¿Rotación?

**Criterio:** unidades. **Solución comentada:** 1,5.

### 2. Meses de stock

Stock 150, ventas mensuales 25. ¿Cuántos meses?

**Criterio:** explica. **Solución comentada:** 6.

### 3. Consignación

Entregados 100, vendidos informados 40, devueltos 10. ¿Cuántos siguen en la librería y cuánto ingresas con 5 um netos?

**Criterio:** ingreso solo por vendidos. **Solución comentada:** 50 en librería; 200 um.

### 4. Provisión

Ventas con derecho de devolución 4.000 um, retorno esperado 15 %. Provisión.

**Criterio:** con origen del porcentaje. **Solución comentada:** 600.

### 5. Decisión

Un título tiene 700 ejemplares y vende 5 al mes. Propón dos opciones y compáralas.

**Criterio:** cuantifica ingreso y costo. **Pista:** calcula meses de stock: 140.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Entrega contada como venta | Se confunde consignación | Registrar venta al informarse |
| Devoluciones que sorprenden | Sin provisión | Estimar y revisar |
| Inventario al precio de tapa | Se valora por lo que se quisiera cobrar | Usar costo o menos |
| Reimpresión sobre stock existente | No se cuenta lo de terceros | Conciliar antes |
| Nunca se liquida | Apego | Plazo y decisión escritos |
| Sin conteo físico | Se confía en la hoja | Conciliar periódicamente |

El más dañino es el primero, porque falsea el resultado y la caja a la vez. La corrección es simple: una columna de entregados y otra de vendidos, y solo la segunda genera ingreso.

## Autoevaluación

**1. ¿Qué diferencia hay entre consignación y venta firme?**

<details><summary>Respuesta</summary>

En consignación se paga lo vendido y el resto vuelve; en venta firme se paga lo comprado, salvo derechos de devolución pactados.

</details>

**2. ¿Por qué provisionar?**

<details><summary>Respuesta</summary>

Para no sobreestimar el resultado cuando es probable que parte de las ventas vuelva.

</details>

**3. ¿Qué indican los meses de stock?**

<details><summary>Respuesta</summary>

Cuánto durarán las existencias al ritmo actual; no dicen nada de la estacionalidad.

</details>

**4. ¿A qué valor máximo se mide un ejemplar en inventario según la NIC 2?**

<details><summary>Respuesta</summary>

Al menor entre su costo y su valor neto realizable, para quienes aplican esa norma.

</details>

**5. ¿Cuándo conviene dejar agotar un título?**

<details><summary>Respuesta</summary>

Cuando la demanda no justifica una nueva tirada y no cumple una función que valga su costo; informando según el contrato.

</details>

**6. ¿Qué es el punto de reposición?**

<details><summary>Respuesta</summary>

El nivel de existencias en el que hay que decidir reimprimir, según ritmo y plazo de imprenta.

</details>

**7. ¿Qué registras cuando vuelve un libro?**

<details><summary>Respuesta</summary>

Cantidad, librería, fecha y estado, clasificándolo como vendible o dañado.

</details>

**8. ¿Por qué el stock cuesta aunque no haya arriendo?**

<details><summary>Respuesta</summary>

Porque inmoviliza capital, ocupa espacio y se deteriora.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Inventario | inventory | Ejemplares de la editorial no vendidos definitivamente. |
| Rotación de inventario | inventory turnover | Ventas respecto del stock en un periodo. |
| Meses de stock | months of supply | Duración de las existencias al ritmo actual. |
| Consignación | consignment | Entrega que se paga solo al venderse. |
| Provisión | provision | Estimación de una pérdida o ajuste probable. |
| Devolución | return | Ejemplar que regresa de la cadena. |
| Saldo | remainder | Venta a precio reducido de sobrantes. |
| Punto de reposición | reorder point | Nivel de existencias que activa la decisión. |

## Evidencia y criterio de aceptación

El artefacto es `inventario.md`: informe de inventario con rotación, ejemplares inmovilizados, provisión de devoluciones y decisión por título.

Lista de verificación:

- Existencias por ubicación y conciliadas.
- Rotación y meses de stock.
- Inmovilizados según un plazo escrito.
- Provisión con origen del porcentaje.
- Decisión por título con fecha y responsable.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Datos | Totales sin ubicación | Conciliados | Revisados con conteo |
| Análisis | Sin ritmo | Rotación y meses | Estacionalidad y provisión |
| Decisión | «Ver» | Acción y fecha | Comparación de opciones |

## Límites

No trata la valoración contable ni fiscal del inventario, que dependen de las normas aplicables, ni los requisitos legales de donación, destrucción o rebaja, que pueden variar. La logística, los almacenes de la distribuidora y la venta se ven en Cadena de suministro, distribución y ventas.

Las cifras son inventadas; los retornos y ritmos cambian por país, género y canal. Verifica las condiciones de cada acuerdo.

Sobre ambiente: destruir libros tiene un impacto; antes de hacerlo, considera reducir la tirada y explorar otras salidas. Sobre ética con autores: informa la descatalogación según el contrato. Sobre inteligencia artificial: puede ayudar a detectar patrones, pero las existencias se comprueban con conteos.

### ¿Cada cuánto debo contar?

Al menos una vez al año y, para títulos de alta rotación, con más frecuencia.

### ¿Vale la pena un sistema especializado?

Cuando el número de títulos y canales hace que la hoja falle. Antes, ordena las reglas.

### ¿Qué hago con ejemplares dañados?

Primero clasifícalos al llegar y anota la causa probable. Después decide según las reglas y acuerdos aplicables: algunos pueden reclamarse a quien los transportó, otros rebajarse o donarse y el resto darse de baja. No vuelvas a ponerlos en la venta a precio completo sin revisarlos, porque un comprador que recibe un libro dañado vuelve a ser un costo, y la librería también lo recuerda.

### ¿Debo retener reserva de stock para reemplazos?

Suele ser prudente guardar unas pocas unidades para reemplazar ejemplares defectuosos, para prensa tardía o para un pedido pequeño inesperado. Anótalas como reserva para que no parezcan inmovilizadas ni disponibles para otra cosa. La cantidad debe ser pequeña y justificada por la experiencia.

## Fuentes

- IFRS Foundation, NIC 2 Inventarios, https://www.ifrs.org/issued-standards/list-of-standards/ias-2-inventories/. Qué respalda: la medición al menor entre costo y valor neto realizable y los métodos de asignación de costo (oficial, consultada el 2026-12-26).
- IFRS Foundation, NIIF 15, https://www.ifrs.org/issued-standards/list-of-standards/ifrs-15-revenue-from-contracts-with-customers/. Qué respalda: el modelo de reconocimiento de ingresos, con estimación de importes variables (oficial, consultada el 2026-12-26).
- John B. Thompson, *Merchants of Culture*, Polity Press. Qué respalda: el problema de las devoluciones en la edición comercial (sugerida, no consultada en esta versión).
- Charles T. Horngren, Srikant M. Datar y Madhav V. Rajan, *Contabilidad de costos*, Pearson. Qué respalda: costos de inventario y rotación (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Se apoya en Punto de equilibrio y tirada, porque la tirada crea el stock; en Flujo de caja editorial, porque las devoluciones retrasan los cobros; y en Anticipos y regalías: impacto financiero, porque las devoluciones afectan las liquidaciones. Continuará en Cadena de suministro, distribución y ventas.

El siguiente paso es Impuestos y obligaciones legales: verás qué registros, plazos y responsables necesita la casa y por qué el inventario y los pagos a autores también generan obligaciones.

---

<div align="center">

**[← Clase 38.09](../../38/09/README.md) · [📘 Bloque 38](../../../partes/38-la-editorial-como-empresa.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 38.11 →](../../38/11/README.md)**

[⏮ Bloque 37](../../../partes/37-propiedad-intelectual-y-derechos.md) · [Bloque 39 ⏭](../../../partes/39-direccion-y-gerencia-editorial.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
