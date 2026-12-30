<div align="center">

# 📗 Clase 24.09 — Precio, impresión y regalías

**Bloque 24 · Autopublicación y plataformas online · clase 9 de 25**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 24.08](../../24/08/README.md) · [📘 Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.10 →](../../24/10/README.md)**

[⏮ Bloque 23](../../../partes/23-premios-literarios-certamenes-internacionales-y-oportunidade.md) · [Bloque 25 ⏭](../../../partes/25-software-y-produccion-editorial.md)

</div>

---

**Roles que más usan esta parte:** [Autor/a independiente (autopublicado)](../../../roles/autor-independiente.md) · [Publisher y fundador/a de microeditorial](../../../roles/publisher-microeditor.md)

## Antes de empezar

Ya sabes preparar formatos, archivos, identificadores y metadatos. Ahora llega la pregunta que más curiosidad despierta: «¿Cuánto voy a ganar?». La respuesta honesta empieza por otra: «¿Cuánto queda de cada venta y cuántas ventas harías falta para recuperar lo que invertiste?».

El caso es ficticio. Alejandro Ortiz escribió un libro de ejercicios de escritura de 180 páginas. Su idea inicial era poner el precio «como los demás» porque había visto libros parecidos a un valor que le pareció razonable. Cuando hizo la cuenta, descubrió que por ejemplar recibiría menos de lo que creía y que, sumando corrector, diseñador y pruebas, necesitaría vender varios cientos para recuperar lo gastado. No era una mala noticia; era la primera información útil.

Vas a producir una **hoja de costos y regalías con tres escenarios de precio** en `precios-regalias.csv` o una hoja equivalente, acompañada de `decision-precio.md`. Todas las cifras de esta clase son inventadas. Los porcentajes, costos de impresión e impuestos reales se consultan en la fuente oficial y se anotan con fecha.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Descomponer el precio de un libro en impuestos, parte del canal, costo de producción y regalía.
2. Calcular la regalía en modelos de porcentaje sobre precio de lista y de descuento mayorista.
3. Obtener el precio mínimo de un formato impreso y explicar qué significa.
4. Calcular el punto de equilibrio de tu inversión con supuestos explícitos.
5. Comparar tres escenarios de precio considerando lector, mercado y costos.
6. Planificar la revisión del precio con fechas y criterios.

## Por qué importa

El precio es la única decisión que se traduce directamente en dinero, y la que más se toma sin cuentas. Un precio demasiado bajo puede no cubrir la impresión; uno demasiado alto puede frenar la venta; y uno copiado puede ignorar que tu libro tiene más páginas, color o tapa dura. Además, el precio comunica: un valor muy lejano a lo habitual hace que el lector se pregunte qué pasa.

Las plataformas presentan la regalía como un porcentaje. El porcentaje solo no dice nada: importa sobre qué base se aplica y qué se resta después. Dos porcentajes distintos pueden dar el mismo dinero o uno mayor resultar peor.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Base de cálculo | Precio con o sin impuestos, con o sin descuento | Cambia el resultado aunque el porcentaje sea igual |
| Costo de impresión | Parte fija más parte por página | Marca el piso del precio impreso |
| Entrega digital | Algunos canales descuentan según tamaño | Afecta libros con muchas imágenes |
| Costos propios | Se pagan una vez, vendas lo que vendas | Determinan cuántas ventas necesitas |
| Mercado | Otros libros y expectativas | Limita lo que el lector aceptará |

## La idea, paso a paso

### El viaje del dinero

![Secuencia del dinero desde el precio que paga el lector, pasando por impuestos, comisión e impresión, hasta la regalía y los costos propios](../../../assets/diagramas/clases/24-09-1.svg)

La figura sigue el dinero en orden. Lo que se ve es que la regalía no es el último escalón: debajo quedan tus costos y tus impuestos. La conclusión es que un número de regalía alto no significa ganancia. El orden puede variar según el canal: en algunos, la tienda aplica su porcentaje al precio con impuestos ya descontados; en otros, la operación es distinta. Por eso la figura es un mapa de preguntas, no una fórmula única.

Para no perderte, define las palabras. El **precio de lista** (o PVP) es el precio que fijas como referencia. El **precio neto** es el que queda tras restar el impuesto al consumo, como el IVA en los países que lo aplican. La **comisión** o **parte del canal** es lo que la tienda o distribuidor retiene. El **costo de impresión** es lo que cuesta fabricar cada ejemplar bajo demanda. La **regalía** es lo que te liquidan por cada venta.

### Modelo 1: regalía sobre el precio de lista

Muchas plataformas de autopublicación calculan así el impreso:

> regalía = porcentaje × precio de lista sin impuestos − costo de impresión

Y en el ebook, con frecuencia:

> regalía = porcentaje × precio de lista sin impuestos − costo de entrega, si existe

Ejemplo **inventado**. Precio 16,00 sin impuestos; porcentaje 60 %; impresión 5,10. La parte del porcentaje es 9,60; menos 5,10, la regalía es 4,50.

Atención al orden. Restar primero la impresión y aplicar después el porcentaje daría (16,00 − 5,10) × 0,60 = 6,54. Es otra cuenta y otro resultado. Antes de fiarte de cualquier cifra, lee cómo describe el canal su cálculo y reproduce el ejemplo que ofrezca.

Algunas plataformas tienen dos opciones de porcentaje para ebook según el rango de precio y el territorio, y cambian las condiciones: los libros fuera del rango pueden recibir el porcentaje menor. También puede haber un porcentaje distinto para impreso según el precio, o para ventas en canales ampliados. Verifica vigencia y no memorices cifras.

### Modelo 2: descuento al mayorista o librería

Cuando tu libro llega a librerías a través de un distribuidor, lo habitual es fijar un **descuento**: la parte del precio de lista que se concede a quien compra para revender. La cuenta típica es:

> regalía = precio de lista × (1 − descuento) − costo de impresión

Ejemplo inventado: precio 16,00; descuento 45 %; impresión 5,10. El librero paga 8,80 y tu regalía es 3,70. Con un descuento del 30 % sería 11,20 − 5,10 = 6,10. El descuento mayor no solo te cuesta dinero: puede ser condición para que una librería acepte encargarlo. La clase sobre IngramSpark lo desarrolla.

![Comparación entre regalía sobre precio de lista menos impresión y modelo de descuento mayorista en el que recibes precio menos descuento menos impresión](../../../assets/diagramas/clases/24-09-2.svg)

Los dos modelos de la figura tienen apariencia distinta y la misma lógica: una parte para quien vende y otra para fabricar. Sirve para no comparar porcentajes que significan cosas opuestas. En el primero, el porcentaje es lo que **recibes** antes de imprimir; en el segundo, el descuento es lo que **cedes**. Deja de valer si un canal combina ambos o añade tarifas, así que siempre lee la definición.

### El costo de impresión

En impresión bajo demanda, el costo por ejemplar suele tener una parte fija y otra variable por página, que dependen de tinta (blanco y negro o color), tipo de papel, tamaño y país de fabricación. De ahí salen tres consecuencias.

Primera: **el número de páginas importa**. Un interior con márgenes generosos o letra grande tiene más páginas y cuesta más. Es una decisión de legibilidad con efecto económico; no reduzcas la letra hasta que cueste leer solo para ahorrar unas décimas.

Segunda: **el color multiplica el costo**. Un libro con algunas fotografías en color puede pagar color en todas las páginas, según las opciones del servicio.

Tercera: **el país de fabricación cambia el costo**. El mismo libro puede imprimirse más caro en un mercado que en otro, y tu regalía por mercado será distinta aunque fijes precios equivalentes.

El **precio mínimo** es el que hace cero la regalía. En el primer modelo, impresión dividida por porcentaje: 5,10 / 0,60 = 8,50. En el segundo, impresión dividida por (1 − descuento): 5,10 / 0,55 ≈ 9,27. No es el precio que debes poner; es la línea bajo la cual pierdes.

### Impuestos en el precio

En muchos países el impuesto al consumo está incluido en el precio que ve el lector; en otros se añade al pagar. En los primeros, tu porcentaje se calcula sobre el precio sin impuesto. Si fijas 17,00 con un impuesto ficticio del 10 %, el precio neto es 17,00 / 1,10 ≈ 15,45, y la regalía al 60 % con impresión 5,10 sería 9,27 − 5,10 = 4,17.

No restes el porcentaje de impuesto al precio (17,00 − 10 % = 15,30): la operación correcta, cuando el impuesto va incluido, es dividir. Las tasas y cuáles aplican a libros impresos o digitales dependen de la ley de cada país y cambian. Esto no es asesoría tributaria.

### Monedas y precios por mercado

Las plataformas permiten fijar precios por mercado o convertirlos automáticamente desde uno. La conversión automática puede producir cifras raras, como 14,87, y desactualizarse con el tipo de cambio. Revisa cada mercado importante y ajusta a los usos locales de precios, cuidando que cada uno cubra su propio costo de impresión y su impuesto.

Ten presente además que recibirás pagos en una moneda que quizá no sea la tuya: el banco puede aplicar su tipo de cambio y comisiones. Tu regalía en la pantalla no es lo que llegará a tu cuenta.

### Tus costos propios

La regalía es por ejemplar; tu inversión se paga una vez. Incluye lo que gastes en corrección, edición, portada, maquetación, ilustraciones, permisos, códigos ISBN, pruebas, envíos y promoción. También conviene anotar tus horas aunque no las pagues, porque te dicen si el proyecto es sostenible.

El **punto de equilibrio** es el número de ejemplares que recupera esa inversión:

> ejemplares para recuperar = costos propios / regalía por ejemplar

Ejemplo inventado: costos 900,00; regalía 4,50; se necesitan 200 ejemplares. Si la regalía es 3,70, hacen falta 244 (redondea siempre hacia arriba). Si el precio sube y la regalía llega a 5,40, serían 167, siempre que las ventas no bajen.

Observa la trampa de esa última condición. Subir el precio reduce el número de ventas necesarias, pero también puede reducir las que consigues. El punto de equilibrio no predice la demanda; solo te dice cuánto tienes que vender. La comparación honesta es: «¿Es razonable que este libro venda 244 ejemplares a ese precio, con el público que puedo alcanzar?».

### Tres escenarios, no uno

Un solo precio oculta la incertidumbre. Trabaja con tres, por ejemplo bajo, medio y alto, y para cada uno calcula regalía, equivalencia y una estimación de ventas **declarada como supuesto**. Con supuestos inventados:

| Precio | Regalía (60 %, impresión 5,10) | Para recuperar 900,00 | Ventas supuestas | Resultado antes de impuestos |
| --- | --- | --- | --- | --- |
| 12,00 | 2,10 | 429 | 350 | 735,00 − 900,00 = −165,00 |
| 16,00 | 4,50 | 200 | 260 | 1.170,00 − 900,00 = 270,00 |
| 21,00 | 7,50 | 120 | 130 | 975,00 − 900,00 = 75,00 |

Las ventas supuestas no son datos: son hipótesis que debes poder defender. La tabla muestra algo interesante dentro de este ejemplo: el precio bajo vende más pero pierde; el alto deja más por ejemplar y menos en total. El precio intermedio gana en este supuesto, y cambiaría si las ventas estimadas fueran otras. Por eso conviene una prueba de sensibilidad: repite con ventas 30 % menores en cada fila y mira cuál sigue en positivo.

![Cuatro cuadrantes que cruzan margen alto o bajo por ejemplar con ventas altas o bajas para interpretar un precio](../../../assets/diagramas/clases/24-09-3.svg)

La matriz ayuda a interpretar lo que ves después de publicar. Sirve para no atribuir todo al precio: margen bajo y pocas ventas indica que bajar más no ayudará. Deja de valer si se usa como diagnóstico automático; una ficha mala, una temporada o la falta de difusión producen el mismo cuadrante.

### Qué mirar en el mercado

Para situar el precio, busca libros comparables por formato, extensión, público y tipo de editor. Anota precio, páginas y si es autopublicado o de editorial. Evita comparar tu rústica de 180 páginas con un manual de 500 en color o con una novela de bolsillo de una gran editorial con grandes tiradas. No copies el precio; identifica el rango en que se mueve tu categoría y decide dónde te sitúas y por qué.

El precio también tiene un efecto de percepción. Muy barato puede sugerir poca calidad en un libro práctico o profesional. Caro respecto del rango exige razones visibles: más contenido, mejor material o especialización.

### Ebook: gratis, barato y el costo de entrega

El ebook no tiene costo de impresión, pero algunos canales cobran un costo de entrega según el tamaño del archivo en ciertas condiciones. Un libro con muchas imágenes pesadas puede perder parte de la regalía. Comprime con criterio.

Fijar un precio muy bajo o regalar el primer libro de una serie puede servir para atraer lectores a los siguientes; es una apuesta que funciona solo si hay siguientes y si la muestra gusta. No todos los canales permiten precio cero directamente, y algunos tienen reglas de coherencia de precio entre tiendas: si vendes más barato en otra parte, la plataforma puede ajustar el tuyo. Verifica vigencia antes de planear promociones.

### Venta directa y ejemplares de autor

Si vendes tú mismo, en ferias o por tu sitio, la cuenta cambia: pagas la impresión de un ejemplar, envío si lo hay, comisiones de pago y tu tiempo, y conservas el resto. Los **ejemplares de autor** se compran a costo de impresión más envío, según las condiciones. Recuerda que estas ventas también generan obligaciones tributarias que dependen de la ley aplicable, y que quizá no suman en los rankings de las tiendas.

### Cuándo se cobra

La regalía no llega el día de la venta. Las plataformas liquidan por periodos y pagan con un desfase que puede ser de semanas o meses, a veces con un monto mínimo para emitir el pago y con retenciones si corresponde. Planifica tus gastos sin contar con dinero que todavía no existe y verifica las fechas y mínimos vigentes.

### Precio de lanzamiento, cambios y revisión

Un precio de lanzamiento rebajado puede impulsar ventas iniciales y reseñas, pero debes decir hasta cuándo y cumplirlo. Cambiar el precio a menudo confunde. Define un calendario de revisión, por ejemplo a los tres y seis meses, y qué dato te haría subir o bajar. Si cambias varias cosas a la vez (precio, portada, descripción), no sabrás cuál influyó.

Las leyes de algunos países regulan el precio de los libros, por ejemplo con precio fijo o límites al descuento. Si vendes allí, revisa la normativa vigente antes de publicar o promocionar. Depende de la ley aplicable; no es asesoría legal.

### Devoluciones y reembolsos

La regalía que ves puede reducirse después. Muchas tiendas permiten devolver ebooks dentro de ciertas condiciones, y en el circuito de librerías algunos distribuidores admiten que las librerías devuelvan ejemplares no vendidos. En ese caso la venta que creías cerrada se revierte y, según el acuerdo, puede cargarte además el costo del ejemplar o del envío de vuelta.

La consecuencia para tu hoja es añadir una fila de **ventas netas**: ejemplares vendidos menos devueltos. Si no tienes datos, usa un supuesto prudente y decláralo. Ejemplo inventado: 200 ejemplares enviados a librerías con un 15 % de devoluciones son 170 ventas netas; si la devolución te cobra la impresión de 5,10 por cada uno de los 30 devueltos, hay además 153,00 de costo. El resultado cambia bastante respecto de la cuenta ingenua. Las reglas de devolución son del distribuidor elegido y debes leerlas antes de activar la opción.

### Cuántas veces vale la pena un descuento o una promoción

Una promoción reduce la regalía por unidad y solo compensa si las ventas suben lo suficiente. La pregunta se puede calcular. Si la regalía normal es 4,50 y en promoción baja a 2,10, necesitas vender 4,50 / 2,10 ≈ 2,14 veces más durante el periodo para ganar lo mismo. Con 20 ventas normales, necesitas al menos 43 en promoción.

Esa cuenta deja fuera dos efectos posibles que conviene nombrar. A favor: nuevos lectores pueden comprar otros libros tuyos o dejar opiniones. En contra: parte de quienes compraron habrían pagado el precio normal más adelante, así que no son ventas adicionales. Por eso decide de antemano qué buscas con la promoción y cómo sabrás si lo lograste.

### Varios formatos a la vez

Cada formato tiene su cuenta, pero el libro tiene una sola bolsa de costos. Si gastas 900,00 en preparar texto y portada, ese monto se recupera con las ventas de ebook y rústica juntas, no dos veces. Añade a la hoja la **mezcla de ventas**: qué proporción esperas de cada formato.

Ejemplo inventado: regalía de rústica 4,50, de ebook 4,80 y de tapa dura 3,60, con una mezcla supuesta de 50 %, 40 % y 10 %. La regalía media es 4,50 × 0,50 + 4,80 × 0,40 + 3,60 × 0,10 = 2,25 + 1,92 + 0,36 = 4,53. Con costos totales de 900,00 más 200,00 adicionales de la tapa dura, 1.100,00, necesitas unas 243 ventas en total. Si la mezcla cambia hacia el formato de menor margen, el número sube. Esta es la razón por la que no conviene añadir formatos sin calcular su aporte: cada uno trae sus propios costos fijos.

### Diseñar la hoja para que no te engañe

Una hoja de cálculo útil separa las **entradas** (precio, porcentaje, impresión, impuesto, costos propios, ventas supuestas) de los **resultados** (neto, regalía, equilibrio, total). Pinta las entradas de un color y protege las fórmulas. Cada entrada lleva al lado su fuente y su fecha. Si mañana cambia el costo de impresión, modificas una celda y todo lo demás se actualiza.

Añade comprobaciones: que la regalía no sea negativa, que el precio sea mayor que el mínimo y que la mezcla de formatos sume 100 %. Haz una fila de prueba con números redondos cuyo resultado conozcas de antemano: precio 10,00, 50 % y impresión 3,00 debe dar 2,00. Si la hoja no lo da, hay un error antes de que afecte a una decisión real.

No olvides la moneda de cada columna. Mezclar precios de un mercado con costos de otro es un error frecuente y muy difícil de ver, porque las cifras parecen plausibles. Si conviertes monedas, anota el tipo de cambio y la fecha.

### Cuándo la respuesta es «no publicar así»

La cuenta puede decir que ningún precio razonable cubre lo necesario. No es un fracaso: es un resultado. Puedes reducir costos sin perder calidad (una portada más sencilla pero bien hecha), cambiar el producto, buscar una preventa o financiación, aceptar que será un proyecto sin recuperación y decirlo, o no publicarlo por ahora. Lo que no conviene es ocultar el problema con supuestos de ventas generosos para que la hoja cierre.

También puede ocurrir lo contrario: la cuenta dice que un libro pequeño y barato de producir puede sostenerse con muy pocas ventas. Es un buen candidato para probar un público antes de invertir en uno mayor.

### Explicar el precio a quien te ayuda

Si trabajas con un coautor, una ilustradora o una pequeña editorial, pon la cuenta sobre la mesa antes de publicar. Quien recibe una parte de la regalía debe saber sobre qué base se calcula, qué costos se descuentan antes del reparto y cada cuánto se paga. Un acuerdo que dice «mitad de las ganancias» sin definir qué es ganancia produce discusiones previsibles. Escribe la fórmula en el acuerdo, con un ejemplo numérico, y revisa con un profesional si el monto lo justifica; los efectos legales dependen de la ley aplicable.

La misma transparencia sirve contigo. Una hoja que distingue lo que entra de lo que se queda evita presentarte a ti mismo un éxito que no existe, y te deja ver a tiempo cuándo un proyecto necesita otro canal, otro formato u otro ritmo.

## Ejemplo guiado

### Caso 1: la hoja de Alejandro

Todos los datos son ficticios.

**Paso 1, datos.** 180 páginas, rústica en blanco y negro. Impresión consultada (ficticia) 5,10. Porcentaje 60 %. Costos propios: corrección 350,00, portada 250,00, maquetación 180,00, pruebas 70,00, promoción 50,00. Total 900,00.

**Paso 2, precio mínimo.** 5,10 / 0,60 = 8,50.

**Paso 3, escenarios.** 12,00; 16,00; 21,00, como en la tabla. Alejandro añade una columna de horas propias, 120, que no paga pero anota.

**Paso 4, mercado.** Recoge seis comparables de ejercicios de escritura de extensión similar. Su rango imaginado va de 13,00 a 19,00. 21,00 queda por encima y requeriría razones; 12,00 queda por debajo.

**Paso 5, sensibilidad.** Con ventas 30 % menores: a 16,00 vende 182 ejemplares y la regalía total es 819,00; no alcanza los 900,00. A 21,00 vende 91 y suma 682,50. Ninguno recupera. Alejandro aprende que su plan depende de vender al menos 200 unidades y que debe tener una forma de llegar a ese público.

**Paso 6, decisión.** Escribe:

> Fijo 16,00 en el mercado principal. Si en seis meses vendo menos de 100 ejemplares, reviso primero la ficha y la difusión, no el precio. Recuperar la inversión es un objetivo, no una promesa.

**Paso 7, segundo formato.** Calcula también el ebook: precio 7,00, porcentaje ficticio 70 %, entrega 0,10: regalía 4,80. Ve que el ebook aporta una regalía similar a la de la rústica con menor precio, y anota que esto depende de las condiciones del canal.

El cambio de Alejandro no fue subir o bajar el precio, sino saber qué necesitaba que ocurriera para que la decisión fuera buena.

### Caso 2: el recetario en color

Valeria Salas, personaje inventado, publica un recetario de 120 páginas a color. La impresión ficticia cuesta 14,00 y con 60 % el mínimo es 23,34. Para que la regalía sea 3,00 debe cobrar (14,00 + 3,00) / 0,60 ≈ 28,34.

Su público esperaría algo cercano a 20,00. No hay precio que haga compatibles ambas cosas. Tiene tres salidas: interior en blanco y negro con las fotografías seleccionadas, reducir páginas o producir una tirada tradicional, con su riesgo de inventario. La cuenta no le dice cuál elegir, pero le impide publicar un libro que perdería dinero o que nadie pagaría. Esa es información valiosa antes de gastar en diseño a color.

### Caso 3: el mismo libro por dos canales

Cifras y personajes inventados. Camila Torres quiere vender su rústica de 200 páginas directamente en una tienda y también a librerías mediante un distribuidor. En la tienda, con precio 18,00, porcentaje 60 % e impresión 5,60, la regalía es 10,80 − 5,60 = 5,20. Por el distribuidor, con descuento 50 %, la librería paga 9,00 y su regalía es 9,00 − 5,60 = 3,40.

Podría pensar que el segundo canal «paga mal» y descartarlo. La pregunta correcta es qué ventas añade. Si la librería vende ejemplares a personas que nunca habrían comprado en línea, cada venta de 3,40 es ingreso nuevo. Si en cambio solo desplaza compras que antes hacía en la tienda, pierde 1,80 por cada una. Ninguna hoja puede saberlo de antemano; lo que puede hacer es mostrar cuántas ventas nuevas necesita para compensar las desplazadas: por cada ejemplar que cambia de canal, hace falta aproximadamente medio ejemplar nuevo por la librería (1,80 / 3,40 ≈ 0,53).

Camila decide activar el distribuidor con un precio igual, para que no haya incoherencias, y revisar en seis meses. Anota que el descuento elegido debe ser aceptable para las librerías a las que quiere llegar, algo que conviene preguntarles antes, y que las devoluciones, si las permite, cambiarían la cuenta.

### El precio como mensaje

Las personas no calculan la regalía; comparan. Un precio se lee junto a los de al lado, y también junto a la imagen que el libro ofrece: la portada, la extensión, la autoría, el formato. Un libro bien presentado puede sostener un precio en la parte alta del rango, y uno descuidado parece caro incluso barato. Antes de tocar la cifra, mira la ficha completa.

Algunos usan precios acabados en nueve y otros prefieren números redondos. No hay una regla universal: prueba lo que sea habitual en tu mercado y género y no prometas que una terminación concreta aumentará tus ventas. Lo que sí es claro es la necesidad de coherencia: si tus tres libros de una serie tienen precios muy distintos sin razón visible, el lector se preguntará por qué.

## Práctica

### Taller: costos y regalías

**Materiales.** Datos de tu libro o ficticios, una hoja de cálculo, las condiciones oficiales de un canal y seis libros comparables.

**Tiempo.** Unos 90 minutos.

1. **Costos propios (15 min).** Lista cada gasto, real o estimado, y tus horas.
2. **Condiciones (20 min).** Anota porcentaje, base de cálculo, costo de impresión o entrega, impuestos y pagos, con fecha.
3. **Fórmulas (15 min).** Escribe en la hoja la fórmula para cada formato con celdas separadas para precio, porcentaje, impresión e impuesto. No escribas números dentro de las fórmulas.
4. **Precio mínimo y escenarios (15 min).** Calcula tres precios por formato.
5. **Punto de equilibrio y sensibilidad (15 min).** Añade ventas supuestas y repítelo con menos 30 %.
6. **Decisión (10 min).** Redacta precio, razones, fecha de revisión y criterio.

**Entregables.** `precios-regalias.csv` (o la hoja en su formato) y `decision-precio.md` con las fuentes y fechas.

Para comprobar la hoja, haz a mano una sola fila y compara. Si no coincide, busca un porcentaje mal referenciado o un impuesto restado en lugar de dividido.

## Ejercicios

### 1. Regalía simple

Precio 14,00 sin impuestos, 60 %, impresión 4,80. ¿Regalía y precio mínimo?

**Criterio de aceptación:** muestra las operaciones. **Solución comentada:** 0,60 × 14,00 = 8,40; menos 4,80 es 3,60. Mínimo: 4,80 / 0,60 = 8,00.

### 2. Impuesto incluido

Precio con impuesto 22,00, tasa ficticia 10 %, 60 %, impresión 6,00.

**Criterio:** calcula primero el neto. **Solución:** 22,00 / 1,10 = 20,00; 0,60 × 20,00 = 12,00; menos 6,00 es 6,00.

### 3. Descuento

Precio 18,00, impresión 5,00: compara descuentos del 30 % y del 50 %.

**Criterio:** explica qué puede justificar el descuento mayor. **Pista:** 12,60 − 5,00 = 7,60; 9,00 − 5,00 = 4,00; piensa en librerías.

### 4. Equilibrio

Costos propios 1.200,00 y regalía 3,75. ¿Ejemplares necesarios?

**Criterio:** redondea hacia arriba. **Solución:** 320.

### 5. Sensibilidad

Toma tus escenarios y busca el porcentaje de caída de ventas a partir del cual el precio elegido deja de recuperar la inversión.

**Criterio:** lo expresas con la fórmula. **Pista:** ventas mínimas divididas por ventas supuestas.

### 6. Explica a otra persona

Escribe en cinco frases por qué tu regalía no es tu ganancia.

**Criterio:** menciona impuestos, costos propios y desfase de pagos. **Pista:** usa tu propia tabla.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Regalía inflada en la hoja | Aplicar el porcentaje después de restar impresión | Seguir la definición del canal |
| Ignorar el impuesto incluido | Calcular sobre el precio bruto | Dividir por uno más la tasa |
| Precio bajo el mínimo | No se calculó el piso | Obtenerlo antes de fijar |
| Creer que la regalía es ganancia | Olvidar costos propios | Calcular equilibrio |
| Un solo escenario | Optimismo | Tres precios y sensibilidad |
| Precio copiado | Comparar libros distintos | Comparables de mismo formato y público |
| Contar con pagos inmediatos | Desconocer calendario | Revisar plazos y mínimos |

El error más grave es el primero porque se esconde en una celda y contamina todas las decisiones. El más frecuente, contar con ventas que son deseos. Obliga a cada supuesto de ventas a declarar de dónde viene.

## Autoevaluación

**1. ¿Por qué el porcentaje por sí solo no permite comparar canales?**

<details><summary>Respuesta</summary>

Porque importa la base (con o sin impuestos, precio de lista o neto), los descuentos, el costo de impresión y las tarifas. El mismo porcentaje puede dar cifras distintas.

</details>

**2. ¿Qué significa el precio mínimo?**

<details><summary>Respuesta</summary>

El precio al que la regalía es cero en un modelo dado. Es un límite inferior, no una recomendación.

</details>

**3. Precio 20,00, 60 %, impresión 7,00. ¿Regalía?**

<details><summary>Respuesta</summary>

12,00 menos 7,00, es decir 5,00, si el precio no incluye impuestos.

</details>

**4. ¿Qué no te dice el punto de equilibrio?**

<details><summary>Respuesta</summary>

No predice cuántos ejemplares venderás. Solo dice cuántos necesitas a una regalía dada.

</details>

**5. ¿Cuándo un precio alto no conviene aunque deje más por ejemplar?**

<details><summary>Respuesta</summary>

Cuando reduce tanto las ventas que el total baja, o queda fuera de lo que el público de la categoría acepta.

</details>

**6. ¿Por qué un libro en color puede volverse inviable?**

<details><summary>Respuesta</summary>

Porque el costo de impresión eleva el precio mínimo por encima de lo que el lector pagará. La solución pasa por cambiar el producto o el método de producción, no solo el precio.

</details>

**7. ¿Qué fecha debe acompañar cada dato de la hoja?**

<details><summary>Respuesta</summary>

La de consulta en la fuente oficial, porque porcentajes, costos e impuestos cambian.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Precio de lista | list price | Precio de referencia fijado para el producto. |
| Regalía | royalty | Importe liquidado al autor o editor por venta. |
| Descuento | trade discount | Parte del precio concedida a quien revende. |
| Costo de impresión | printing cost | Costo de fabricar cada ejemplar bajo demanda. |
| Precio mínimo | minimum price | Precio que hace cero la regalía. |
| Punto de equilibrio | break-even point | Ventas que recuperan la inversión. |
| Sensibilidad | sensitivity analysis | Prueba de cómo cambia el resultado al variar un supuesto. |
| Liquidación | payment statement | Informe periódico de ventas e importes. |

## Evidencia y criterio de aceptación

El artefacto es la hoja de cálculo de costos y regalías con tres escenarios de precio.

Lista de verificación:

- Cada formato tiene su fórmula y celdas separadas.
- Condiciones del canal con fecha de consulta.
- Impuestos tratados correctamente o marcados como pendientes.
- Precio mínimo y tres escenarios.
- Costos propios y punto de equilibrio.
- Ventas supuestas declaradas como supuestos y probadas con caída.
- Decisión con fecha de revisión.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Cálculo | Cifras sueltas | Fórmulas correctas | Además varios mercados |
| Supuestos | Ocultos | Declarados | Probados con sensibilidad |
| Decisión | «Me parece» | Justificada | Con criterio de revisión |

## Límites

Esta clase no ofrece tarifas, porcentajes ni impuestos reales: cambian y dependen del canal y del país. No es asesoría financiera ni tributaria; para tu caso conviene un profesional. Tampoco modela campañas de publicidad, que añaden costos variables y un análisis propio.

Las convenciones varían: en algunos mercados el precio incluye impuestos, hay precio fijo de libro o la librería trabaja con devoluciones. Sobre ética: no anuncies un falso precio original para aparentar una rebaja, y cumple los plazos de las promociones. Sobre accesibilidad: un precio accesible puede ser una decisión social legítima; decídela sabiendo su costo. Sobre inteligencia artificial: un modelo puede calcular mal o inventar porcentajes; verifica cada número contra la fuente oficial.

### ¿Debo subir el precio si hay muchas ventas?

No automáticamente. Puedes probar, con un solo cambio y una fecha, y volver si las ventas caen más de lo que aumenta el margen.

### ¿Qué hago si cambian los costos de impresión?

Ocurre. Actualiza la celda de entrada con la nueva cifra y su fecha, revisa que el precio siga por encima del mínimo en cada mercado y mira cuánto se movió el punto de equilibrio. Si la regalía queda muy estrecha, decide entre subir el precio, reducir páginas en una futura edición o aceptar un margen menor durante un tiempo. Conviene revisar las condiciones de tus canales en fechas fijas y no solo cuando llega un aviso, porque los mensajes se pierden. Guarda la versión anterior de la hoja para explicar más adelante por qué cambiaste.

### ¿Debo contar mis horas como costo?

No es obligatorio para saber si recuperas el dinero gastado, pero sí para saber si el proyecto te conviene. Calcula ambas versiones, con horas y sin ellas, y di cuál estás usando cuando compartas el resultado con alguien.

### ¿Puedo poner precios distintos en cada país?

En muchos canales sí, mercado por mercado. Cuida que cada uno cubra su costo e impuesto y revisa las reglas sobre coherencia de precios entre tiendas, además de la normativa local sobre el precio de los libros.

### ¿La regalía del ebook siempre es mayor?

No. Depende del porcentaje, del precio y de los costos de cada canal.

## Fuentes

- Amazon Kindle Direct Publishing, páginas oficiales de regalías y costos de impresión. Qué respalda: cómo calcula un canal concreto (oficial; verificada: https://kdp.amazon.com/en_US/help/topic/G201834330 , https://kdp.amazon.com/en_US/help/topic/G201834340; consultada el 2026-12-25).
- IngramSpark, documentación oficial de precios, descuentos y compensación. Qué respalda: el modelo de descuento mayorista (oficial; verificada: https://www.ingramspark.com/blog/why-should-i-discount-my-book , https://www.ingramspark.com/pricing; consultada el 2026-12-25).
- Servicio de Impuestos Internos de Chile, información sobre IVA. Qué respalda: el tratamiento del impuesto en Chile (oficial; verificada: https://www.sii.cl/preguntas_frecuentes/impuestos_mensuales/001_130_0572.htm; consultada el 2026-12-25; confirma la tasa general de IVA del 19 %).
- Alison Baverstock, *How to Market Books*. Qué respalda: la fijación de precio como decisión de mercado (ficha confirmada: https://lccn.loc.gov/2019002620; consultada el 2026-12-25; contenido no consultado).
- Giles Clark y Angus Phillips, *Inside Book Publishing*. Qué respalda: la economía de costos, descuentos y punto de equilibrio en editorial (ficha confirmada: https://lccn.loc.gov/2013047921; consultada el 2026-12-25; contenido no consultado).

## Conexiones y siguiente paso

Esta clase se apoya en Paperback y POD y en Hardcover y POD, que determinan el costo de fabricación, y prepara POD versus tirada, donde el punto de equilibrio incorpora inventario, y Comparativa de plataformas, donde el dinero es un criterio entre varios.

El siguiente paso es KDP Select y exclusividad: a veces un canal ofrece ventajas a cambio de no vender en otros, y ahora sabrás calcular qué ganas y qué pierdes.

---

<div align="center">

**[← Clase 24.08](../../24/08/README.md) · [📘 Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.10 →](../../24/10/README.md)**

[⏮ Bloque 23](../../../partes/23-premios-literarios-certamenes-internacionales-y-oportunidade.md) · [Bloque 25 ⏭](../../../partes/25-software-y-produccion-editorial.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
