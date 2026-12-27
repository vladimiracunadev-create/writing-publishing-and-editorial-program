<div align="center">

# 📗 Clase 42.14 — Economía de la industria del libro

**Bloque 42 · Datos, analítica y economía editorial · clase 14 de 18**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 42.13](../../42/13/README.md) · [📘 Bloque 42](../../../partes/42-datos-analitica-y-economia-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 42.15 →](../../42/15/README.md)**

[⏮ Bloque 41](../../../partes/41-historia-del-libro-y-de-la-edicion.md) · [Bloque 43 ⏭](../../../partes/43-critica-y-teoria-literaria.md)

</div>

---

**Roles que más usan esta parte:** [Gerente comercial y de ventas](../../../roles/gerente-comercial-ventas.md) · [Gerente de marketing editorial](../../../roles/gerente-marketing-editorial.md) · [Analista de datos editoriales](../../../roles/analista-datos-editoriales.md)

## Antes de empezar

La clase anterior miró el catálogo de una editorial. Ahora abres el precio de un solo ejemplar y sigues el dinero: quién cobra, cuánto, por qué función y con qué riesgo. De cadena de suministro, distribución y ventas traes los canales; de la editorial como empresa, la diferencia entre ingreso, costo y margen; de la historia de las grandes casas, la idea de que la concentración cambia el poder de negociación.

El caso conductor es la editorial inventada **Ediciones Faro de Tinta**. Lucía Paredes recibe una pregunta de una autora ficticia, Camila Rojas: «El libro cuesta 22 y a mí me tocan 2. ¿Quién se queda con el resto?». Lucía quiere contestar con un diagrama honesto, no con una defensa ni con una queja.

Vas a producir `reparto.md`: un **diagrama de reparto del precio de un libro con supuestos explícitos y fuente de cada porcentaje**. Los porcentajes de esta clase son supuestos de ejercicio, inventados. No describen el mercado de ningún país. En tu entregable, cada uno debe tener su fuente real o decir claramente que es un supuesto.

## Resultados de aprendizaje

Al terminar la clase podrás:

1. Seguir el dinero de un ejemplar desde el precio de venta hasta cada participante.
2. Distinguir descuento comercial, comisión, costo directo, costo fijo, regalía y margen.
3. Explicar qué cambian la venta en firme, la consignación y las devoluciones.
4. Calcular el margen de una tirada y su punto de equilibrio en ejemplares.
5. Comparar el reparto entre canales y formatos con supuestos declarados.
6. Explicar la concentración y el poder de negociación sin afirmar más de lo que los datos permiten.

## Por qué importa

Quien no sabe cómo se reparte el precio toma malas decisiones: fija precios que no cubren costos, promete condiciones que no puede cumplir, acusa a un eslabón de quedarse con todo o ignora el riesgo que otro asume. El reparto no es una tarta que alguien corta a voluntad: cada porción paga una función, y las funciones se negocian.

Además, el porcentaje por sí solo engaña. Una librería que retiene 40 % no gana 40 %: con eso paga local, personal, caja y los libros que no vende. Una editorial que recibe 9 de cada 22 tampoco gana 9.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Precio de venta | Lo que paga el lector | Es el punto de partida |
| Descuento | Parte que retiene quien vende | Define lo que recibe la editorial |
| Distribución | Servicio de almacén, envío y cobro | Tiene costo propio |
| Regalía | Pago a la autoría según contrato | Depende de la base |
| Devoluciones | Ejemplares que regresan | Trasladan riesgo |
| Concentración | Pocos actores con mucho volumen | Cambia la negociación |

## La idea, paso a paso

### Precio de venta al público

El **precio de venta al público**, o PVP, es lo que paga quien compra. En algunos países lo fija la editorial por ley y en otros lo decide cada vendedor. Además puede incluir un impuesto sobre el consumo, con tasas y exenciones que cambian de un país a otro y entre formatos. Averigua la regla aplicable antes de calcular; no es asesoría tributaria.

En el caso inventado, el PVP es de 22 unidades monetarias e incluye un impuesto supuesto del 10 %. Sin impuesto, el precio es de 20: 22 dividido por 1,10. El impuesto son 2 y no pertenece a ningún participante de la cadena.

Un error frecuente es calcular «el 10 % del impuesto» como 2,2, restando sobre el precio con impuesto. Si el impuesto se suma sobre el neto, se divide; no se resta el porcentaje al total.

### La librería y su descuento

La editorial o su distribuidora suelen vender a la librería con un **descuento** sobre el precio sin impuesto. Si el descuento es 40 %, la librería paga 12 por un libro que vende a 20 más impuesto, y retiene 8 como margen bruto. Con ese margen paga arriendo, sueldos, electricidad, sistemas, mermas y el costo de tener libros que pasan meses en la estantería.

El descuento no es fijo. Depende del volumen, del tipo de establecimiento, de las condiciones de devolución, del plazo de pago y de la negociación. No copies una cifra de otro país.

### La distribución

La **distribuidora** almacena, prepara pedidos, transporta, atiende a las librerías, factura y cobra. Suele pagarse con un porcentaje o con tarifas por servicio. En el caso, supuesto, retiene 15 % del precio sin impuesto: 3. La editorial recibe entonces 20 menos 8 menos 3, es decir 9.

Algunas distribuidoras incluyen el descuento de librería dentro de un único porcentaje total; otras separan. Léelo en el contrato para no restar dos veces.

### La regalía y su base

La **regalía** es la parte que corresponde a la autoría por cada ejemplar, según el contrato de edición. Lo decisivo es la **base**: puede calcularse sobre el precio de venta sin impuesto, sobre lo que recibe la editorial o sobre otra cifra definida. El mismo porcentaje sobre bases distintas da resultados muy distintos.

En el caso, 10 % sobre el precio sin impuesto, 20, da 2. Si el contrato dijera 10 % sobre lo que recibe la editorial, 9, serían 0,9. La frase «tengo un 10 %» no dice nada si no se sabe de qué.

El **anticipo** es un pago adelantado a cuenta de regalías futuras. Mientras las regalías no lo superen, la autora no cobra más por las ventas; según el contrato, puede no tener que devolverlo si el libro vende poco. Es un riesgo que asume la editorial. Las condiciones exactas dependen del contrato y la ley; no es asesoría legal.

### La producción por ejemplar

Imprimir, encuadernar y transportar tiene un costo que crece con cada ejemplar. En el caso, 3 por unidad para una tirada de 1.500. Ese costo se paga por todos los ejemplares impresos, se vendan o no. Esa es la diferencia clave con la regalía, que en general se devenga por ejemplar vendido.

El costo unitario de impresión baja al aumentar la tirada, porque los gastos de preparación se reparten. Esa baja tienta a imprimir de más; la clase de pronóstico mostró que el ahorro se puede perder en ejemplares que no salen.

### Los costos editoriales fijos

Editar, corregir, diseñar, maquetar, traducir, gestionar derechos y hacer difusión cuesta lo mismo, o casi, se vendan 300 o 3.000 ejemplares. Son **costos fijos** del título. Para expresarlos por ejemplar hay que suponer cuántos se venderán. En el caso, 3.000 de costos fijos sobre 1.500 ejemplares son 2 por ejemplar. Si solo se venden 750, son 4.

Por eso un diagrama de reparto que muestre «costos editoriales: 2» sin decir para cuántas ventas es engañoso.

### El margen

Lo que queda para la editorial después de regalía, impresión y costos fijos es el **margen** del título. En el caso: 9 menos 2 menos 3 menos 2 son 2. Antes de llamarlo ganancia, recuerda que todavía falta cubrir los gastos generales de la casa y que no hubo devoluciones en este cálculo.

### El diagrama completo

Del PVP de 22 salen: impuesto 2, librería 8, distribución 3, regalía 2, impresión 3, costos editoriales 2 y margen 2. Suman 22. En porcentaje del PVP, con un decimal: impuesto 9,1; librería 36,4; distribución 13,6; regalía 9,1; impresión 13,6; editorial 9,1; margen 9,1.

Si sumas tus porciones y no dan el precio total, falta algo o hay algo contado dos veces. Es la primera verificación de tu entregable.

![Secuencia del dinero de un ejemplar vendido: el lector paga, se separa el impuesto, cobra la librería, cobra la distribuidora y la editorial reparte lo que recibe](../../../assets/diagramas/clases/42-14-1.svg)

El flujo ordena los descuentos en el sentido en que se aplican. La conclusión que sostiene es que cada porción se calcula sobre una base concreta. Deja de valer cuando hay varios intermediarios o cuando un solo actor cumple dos funciones: la secuencia se acorta o se alarga según el canal.

### Fuente de cada porcentaje

Junto a cada cifra escribe de dónde sale: contrato firmado, factura, tarifa publicada con fecha, ley, respuesta de un proveedor o supuesto. Una tabla con columnas «concepto, base, valor, fuente, fecha» basta. Un supuesto declarado es legítimo para un ejercicio; un porcentaje repetido de memoria como si fuera un dato del sector no lo es.

### La venta en firme y la consignación

En la **venta en firme**, el comprador adquiere los ejemplares y los paga; puede o no tener derecho a devolverlos según el pacto. En la **consignación**, los libros se entregan para vender y se liquida lo que sale; lo no vendido sigue siendo de la editorial y puede regresar.

![Comparación entre venta en firme, donde el comprador asume el ejemplar, y consignación, donde la editorial conserva el riesgo de devolución](../../../assets/diagramas/clases/42-14-2.svg)

La comparación muestra dónde queda el riesgo. La conclusión que sostiene es que el mismo libro, en la misma librería, puede significar ingresos muy distintos según la condición. Deja de valer si se toma el nombre como garantía: algunos acuerdos llamados «en firme» admiten devoluciones amplias, así que hay que leer las cláusulas.

### Las devoluciones

Una **devolución** reduce la venta neta. Si la editorial ya contó esos ejemplares como vendidos, debe corregir. Además puede pagar el transporte de regreso y recibir libros dañados que no puede revender.

Con el caso: se imprimen 1.500 y se entregan todos. Si se venden 1.500, la editorial recibe 13.500; paga 4.500 de impresión, 3.000 de regalías y 3.000 de costos fijos; quedan 3.000. Si 30 % regresa, se venden 1.050: recibe 9.450, paga la misma impresión de 4.500, 2.100 de regalías y los 3.000 fijos; el resultado es −150. Una devolución del 30 % convirtió una ganancia en pérdida. El 30 % es inventado; la proporción real varía mucho.

### El punto de equilibrio de un título

Cada ejemplar vendido deja 9 menos 2 de regalía: 7. Los costos que no dependen de las ventas son la impresión de 1.500 ejemplares, 4.500, y los fijos, 3.000: 7.500. El **punto de equilibrio** es 7.500 entre 7, unos 1.072 ejemplares vendidos netos. Vender 1.050 quedaba justo debajo, coherente con el resultado de −150.

Este cálculo ignora anticipos no recuperados, gastos generales y el plazo en que se cobra. Si el dinero tarda seis meses en llegar, la editorial necesita financiar la impresión mientras tanto.

### El tiempo y la caja

La cadena no paga al instante. La imprenta suele cobrar antes de que se venda el primer ejemplar; las librerías y distribuidoras liquidan con plazos; la autora recibe su liquidación en fechas fijadas por contrato. Una editorial puede ser rentable sobre el papel y quedarse sin dinero para la siguiente tirada. Dibuja una línea de tiempo junto al diagrama: cuándo sale cada pago y cuándo entra cada cobro.

### La venta directa

Si la editorial vende en su web o en una feria, desaparecen el descuento de librería y la distribución, pero aparecen otros costos: comisión del medio de pago, embalaje, envío, plataforma, stand y horas de trabajo. Supuesto: comisión del 5 % sobre los 22, es decir 1,1. La editorial retiene 20 menos 1,1, 18,9; menos regalía 2 e impresión 3 quedan 13,9 para cubrir fijos, envíos no cobrados, tienda y tiempo. No son 13,9 de ganancia.

La venta directa también puede molestar a las librerías si se hace con descuentos agresivos. El canal propio es una relación, no solo un margen.

### El libro digital

En digital no hay impresión ni devoluciones físicas, pero hay comisiones de plataforma, conversión, metadatos y soporte. Supuesto inventado: PVP 11 con impuesto del 10 %, 10 sin impuesto; la plataforma retiene 30 %, 3; llegan 7 a la editorial; si el contrato fija 25 % de regalía sobre lo recibido, la autora cobra 1,75 y la editorial conserva 5,25 para costos fijos y margen. Las comisiones y regalías reales dependen de cada plataforma y contrato; verifica su vigencia.

### Concentración y poder de negociación

Cuando pocas empresas concentran gran parte de las ventas o de la distribución, pueden imponer condiciones más exigentes: mayor descuento, plazos largos, devoluciones amplias, pagos por visibilidad. Una editorial pequeña negocia con menos fuerza. Esto es un mecanismo, no una acusación: para afirmar que en tu país ocurre necesitas datos de cuotas, contratos o estudios localizables.

### El riesgo y quién lo asume

![Capas del riesgo en la cadena del libro: producción y anticipo en la editorial, espacio en la librería, logística en la distribución y tiempo en la autoría](../../../assets/diagramas/clases/42-14-3.svg)

Las capas recorren la cadena. Sostienen que un porcentaje mayor puede corresponder a un riesgo o un costo mayor. Deja de valer como justificación automática: no toda porción grande responde a un riesgo grande, y eso se discute con datos de cada caso.

La editorial adelanta dinero; la librería arriesga espacio y caja; la distribución carga con logística y cobro; quien escribe ha puesto meses de trabajo que quizá la regalía nunca compense.

### Ayudas, coediciones y otros ingresos

No todo sale del precio de venta. Hay compras institucionales, fondos públicos, patrocinios, venta de derechos de traducción o adaptación y coediciones que reparten costos. Aparecen como ingresos o reducciones de costo del título. Si los incluyes, sepáralos: un libro que solo se sostiene con una ayuda tiene una economía distinta de uno que se sostiene con ventas.

### Margen bruto, costo y ganancia

Conviene separar tres palabras que se usan como sinónimos. El **ingreso** es el dinero que entra. El **margen bruto** es el ingreso menos el costo directo de lo vendido. La **ganancia** o resultado es lo que queda tras restar todos los costos, incluidos los generales. Cuando alguien dice que una librería «gana el 40 %», está hablando en realidad de un margen bruto sobre el precio neto. La ganancia puede ser una fracción pequeña de eso, o negativa.

La misma distinción vale para la editorial: que reciba 9 y gaste 7 en costos directos y del título no significa que haya ganado 2; todavía faltan los gastos de la casa.

### Gastos generales

Los **gastos generales** son los que no pertenecen a un título: arriendo, sueldos administrativos, contabilidad, seguros, programas, sitio web. Se pagan con la suma de los márgenes de todos los libros. En el caso, supuesto, los gastos generales de Faro de Tinta son 24.000 al año y cada título típico deja 2.000 de margen antes de ellos; harían falta doce títulos así solo para cubrirlos. Un catálogo con varios fracasos necesita que otros compensen.

Si repartes gastos generales por ejemplar en el diagrama, dilo, porque es una convención y cambia con el volumen. Otra opción es dejar el margen antes de generales y explicar que todavía debe cubrirlos.

### El efecto de la tirada

Con más tirada, el costo unitario baja. Supuesto: imprimir 500 ejemplares cuesta 4 por unidad; 1.500, 3; 3.000, 2,5. El diagrama de un ejemplar cambia en cada caso, pero el costo total también: 2.000, 4.500 y 7.500. Con las mismas 1.000 ventas, la tirada grande deja menos resultado porque se pagaron ejemplares que no salieron. El diagrama «por ejemplar vendido» debe cargar el costo de los ejemplares no vendidos, no solo el de los vendidos.

Con 1.500 impresos y 1.050 vendidos, la impresión por ejemplar vendido no es 3 sino 4,29. Esa sola cifra explica buena parte de la diferencia entre el diagrama optimista y la liquidación real.

### Ejemplares que no generan venta

No todo ejemplar impreso está a la venta. Hay copias para la autoría según contrato, para prensa y reseñas, para depósito legal, donaciones y ejemplares dañados. Si de 1.500, unos 80 se destinan a esos fines, como máximo se pueden vender 1.420. Restarlos cambia el punto de equilibrio en la práctica: necesitas los mismos 1.072 vendidos, ahora de un máximo menor. Anota estas cantidades en una línea aparte.

### Los descuentos especiales

Además del descuento ordinario, puede haber ventas con condiciones distintas: compras de instituciones, clubes de lectura, ferias, ventas en volumen, saldos o exportación. Cada una tiene su propio reparto. Un saldo a 3 por ejemplar, cuando la impresión fue de 3, apenas recupera el costo de imprimir y no paga nada más. Si tu análisis promedia todas las ventas en un solo porcentaje, pierdes la información que dice qué canal sostiene el título y cuál lo vacía.

### Exportación y tipo de cambio

Vender fuera del país añade transporte, seguros, aduanas cuando las haya, impuestos distintos y moneda. Una liquidación en otra moneda cambia de valor entre la venta y el cobro. Registra el tipo de cambio de la fecha de cobro y no el del día en que hiciste el diagrama. Algunas editoriales prefieren vender la licencia a una editorial local en lugar de exportar ejemplares; entonces el ingreso llega como regalía o anticipo de derechos y el reparto se rige por otro contrato.

### Derechos subsidiarios

Las licencias de traducción, audio, adaptación o ediciones especiales generan ingresos sin imprimir ejemplares propios. El contrato de edición suele indicar qué parte corresponde a la autoría. Pueden cambiar mucho la economía de un título, pero son inciertas: no las metas en el presupuesto como si fueran seguras. Muéstralas en un escenario separado, con la probabilidad declarada como juicio y no como dato.

### Trabajo no pagado y costos ocultos

En editoriales pequeñas y en la autoedición, hay horas que nadie cobra: corrección hecha por un amigo, maquetación en noches, envíos personales. Si el diagrama las omite, la actividad parece sostenible cuando depende de trabajo gratuito. Anótalas con horas y, si quieres, con un valor de referencia declarado. No para exigir que se pague de inmediato, sino para que la decisión de continuar sea consciente.

### El diagrama como herramienta de decisión

Con el reparto hecho, puedes preguntar qué cambia si negocias. Supón que la librería acepta 38 % en lugar de 40 %: retiene 7,6 y la editorial recibe 0,4 más por ejemplar, 420 sobre 1.050 vendidos. Ese aumento basta para pasar de −150 a 270. Pero un descuento menor puede hacer que la librería pida menos o exhiba peor el libro, y eso se ve en las unidades, no en el diagrama.

Haz el mismo ejercicio con el precio: subirlo a 24,2 con el mismo impuesto da 22 netos; cada porcentaje sobre neto sube en proporción, y la demanda puede bajar, como viste en la clase de elasticidad. El diagrama dice qué pasa con cada ejemplar, no cuántos ejemplares habrá.

### Comparar formatos sin mezclar

Coloca en columnas paralelas el impreso, el digital y el audio si existe, con sus costos y porcentajes propios. No promedies. Un lector que compra el digital no es necesariamente el mismo que habría comprado el impreso, y la canibalización se discute aparte. La tabla paralela muestra dónde queda más por ejemplar y dónde hay más costo previo, por ejemplo el de grabación en un audiolibro.

### Pagos por visibilidad y otras condiciones

Además del descuento, algunos acuerdos incluyen aportes para exhibición, catálogos o campañas, penalizaciones logísticas o descuentos por pronto pago. No siempre aparecen en el porcentaje principal y sí en la liquidación. Pide la lista completa de cargos y súmalos como porciones propias del diagrama. Si no tienes el dato, escribe «pendiente» en lugar de suponer que no existen. Lo que se cobra, cuándo y por qué concepto se averigua leyendo facturas reales, no solo tarifas.

### De la liquidación al diagrama

Una **liquidación** es el informe periódico que dice qué se vendió, a qué precio, con qué descuento, qué se devolvió y cuánto se paga. Es la fuente más fiable del diagrama. Léela línea por línea: identifica el periodo, el canal, las devoluciones de periodos anteriores, los cargos y la moneda. Una devolución que aparece este mes puede corresponder a una venta de hace medio año, así que un mes suelto puede parecer peor o mejor de lo que fue. Para un título, suma un periodo largo y anota qué queda abierto.

Algunas editoriales retienen una parte de la regalía como reserva contra devoluciones futuras, si el contrato lo permite. Para la autora eso significa que la cifra pagada no coincide con los ejemplares informados como vendidos. Es otra cláusula que conviene conocer antes, no descubrir en la primera liquidación.

### Verificar el diagrama con quien cobra

Antes de publicar el reparto, pide a cada parte que sea posible que confirme su porción: la distribuidora las condiciones, la imprenta la cotización, la contabilidad los costos fijos. Quien paga o cobra conoce cargos que no aparecen en el resumen. Registra qué confirmó cada uno y en qué fecha, y marca lo no confirmado. El diagrama gana más con una porción marcada como dudosa que con siete cifras que parecen exactas.

### Cuando hay dos modelos de pago para la autoría

No todo contrato paga por ejemplar. Algunos acuerdan una suma única, otros reparten las ganancias después de recuperar costos, y en la coedición o la autoedición asistida la autora puede aportar dinero. Cada modelo cambia quién asume el riesgo. Con suma única, la editorial paga aunque no venda y conserva el exceso si vende mucho. Con reparto de ganancias, hace falta definir qué costos se descuentan antes, porque esa definición decide cuánto queda. Si se pide dinero a la autora, el diagrama debe mostrarlo como un ingreso de la editorial que procede de ella, no esconderlo, y conviene distinguir un servicio de publicación claro de una promesa de edición tradicional.

### El diagrama a escala de la editorial

Cuando tengas varios libros diagramados, súmalos en valores absolutos, no en porcentajes. El promedio de porcentajes de un libro que vende 100 y otro que vende 10.000 no representa nada. La suma de ingresos, costos y márgenes sí dice cuánto dinero pasó por la casa, cuánto quedó y qué parte cubrió los gastos generales. Compara esa suma con la contabilidad del año: si difieren mucho, algo falta en los diagramas.

### Historia y cambio de las condiciones

El reparto actual no es una ley natural. Ha cambiado con las formas de imprimir, con la aparición de cadenas y de tiendas en línea, con las devoluciones como práctica y con la lectura digital. Lo que hoy parece fijo puede renegociarse o desaparecer. Por eso cada diagrama lleva fecha: describe un acuerdo concreto en un momento concreto. Si lo vuelves a usar dentro de dos años, revisa cada porción antes de citarlo, y si no puedes, dilo en el pie de la figura.

### Presentarlo a lectores no especialistas

Un reparto explicado al público debe usar palabras corrientes y decir qué paga cada parte. Evita barras que solo se distingan por color y no empieces por los porcentajes: empieza por el precio y el recorrido. Acompaña cada porción de una frase sobre su función, como «impresión y transporte» o «local y personal de la librería». Con esa información, quien lee puede formarse una opinión sin que tú la dictes.

### Tres preguntas antes de opinar sobre un porcentaje

Cuando alguien diga que una porción es excesiva, pregunta tres cosas. ¿Sobre qué base se calcula? ¿Qué función y qué costos cubre? ¿Qué riesgo asume quien la recibe y qué pasa si el libro no se vende? Con las respuestas, la discusión puede seguir siendo crítica, pero sobre hechos. Y si nadie puede responder la segunda, ese es un hallazgo que merece quedar escrito: una porción sin función explicada es un punto de negociación.

Aplica las mismas preguntas a la porción de tu propia editorial o a la tuya como autor. Es fácil examinar los márgenes ajenos y dar por justificado el propio. El diagrama es útil cuando somete a todos al mismo examen.

### Guardar versiones del diagrama

Conserva cada versión con su fecha y la razón del cambio: nueva tarifa, liquidación recibida, cambio de precio. Comparar la versión inicial, hecha con supuestos, con la última, hecha con liquidaciones, muestra cuánto te equivocaste y en qué porción. Esa diferencia es el mejor punto de partida para estimar el siguiente libro con menos optimismo y más datos propios.

### Un reparto que cambia con el tiempo

El primer mes de un libro y su tercer año no se parecen: al principio pesan los costos de producción y difusión; después, casi solo el costo de reponer ejemplares. Un diagrama del libro ya amortizado mostrará más margen, y conviene decir en qué momento de su vida está.

### Lo que el diagrama no dice

Un reparto por ejemplar es una foto media. No muestra la dispersión entre títulos, la compensación entre éxitos y fracasos del catálogo ni el trabajo no pagado. Sirve para conversar con datos, no para dictaminar quién es justo.

## Ejemplo guiado

### Caso: la respuesta a Camila

Ficticio.

**Antes.** «Tú cobras 2 y nosotros 20. Así funciona la industria». La frase es falsa: la editorial no recibe 20 y «así funciona» no explica nada.

**Paso 1: fijar el PVP y el impuesto.** 22 con 10 % supuesto; neto de impuesto, 20.

**Paso 2: canal.** Librería con distribuidora, en consignación.

**Paso 3: tabla.**

| Concepto | Base | Valor | % del PVP | Fuente |
| --- | --- | --- | --- | --- |
| Impuesto | 10 % sobre neto | 2 | 9,1 | Supuesto |
| Librería | 40 % del neto | 8 | 36,4 | Supuesto |
| Distribución | 15 % del neto | 3 | 13,6 | Supuesto |
| Regalía | 10 % del neto | 2 | 9,1 | Contrato simulado |
| Impresión | 3 por ejemplar | 3 | 13,6 | Cotización simulada |
| Editorial | 3.000 entre 1.500 | 2 | 9,1 | Presupuesto simulado |
| Margen | Resto | 2 | 9,1 | Calculado |

**Paso 4: sensibilidad.** Con 30 % de devolución, el resultado total pasa de 3.000 a −150.

**Paso 5: respuesta.**

> «De los 22 que paga el lector, 2 son impuesto. La librería y la distribuidora retienen 11 y con eso pagan sus costos. A la editorial le llegan 9: 2 son tu regalía, 3 la impresión, 2 la edición si vendemos los 1.500, y 2 quedan como margen. Si vuelven 450 ejemplares, el margen desaparece. Los porcentajes son los de este ejercicio; los de tu contrato están en la cláusula de liquidación».

**Después.** Camila pregunta por la base de su regalía y la frecuencia de liquidación, dos preguntas que antes no podía hacer.

### La sensibilidad, tabla a tabla

Lucía completa el entregable con tres columnas: sin devoluciones, con 15 % y con 30 %. Con 15 % se venden 1.275 ejemplares: la editorial recibe 11.475, paga 4.500 de impresión, 2.550 de regalías y 3.000 fijos, y quedan 1.425. La columna intermedia muestra que la relación no es caprichosa: cada ejemplar que regresa quita 7 al resultado. Camila puede ver así que las dos cifras que más mueven la historia son las ventas netas y el costo de lo ya impreso, no su regalía.

Escribe además en qué fecha espera Lucía la primera liquidación. Hasta entonces, el diagrama describe un plan y no un resultado.

### Caso breve: la feria

Ignacio Reyes, ficticio, autor y editor de su propio libro, vende en una feria a 15 sin impuesto aplicable en su supuesto. Cada ejemplar cuesta 4 imprimir y el pago con tarjeta retiene 3 %, 0,45. Le quedan 10,55 por ejemplar. El puesto cuesta 200. Necesita vender 19 ejemplares solo para cubrir el puesto, sin contar sus horas ni el transporte. Con 30 vendidos, el resultado es 116,5.

## Práctica

### Taller: el diagrama de reparto

**Materiales.** Un libro con su precio, contratos o condiciones reales si las tienes y están autorizadas, o supuestos; hoja de cálculo.

**Tiempo.** 120 minutos.

1. **Elegir libro y canal (10 min).** Uno solo al principio.
2. **Buscar reglas (25 min).** Impuesto, precio y condiciones, con fuente y fecha.
3. **Tabla (25 min).** Concepto, base, valor, porcentaje, fuente.
4. **Comprobación (10 min).** La suma debe dar el PVP.
5. **Diagrama (20 min).** Barras o flujo con etiquetas de texto.
6. **Sensibilidad (20 min).** Devolución y ventas menores.
7. **Límites (10 min).** Qué falta y qué es supuesto.

**Entregables.** `reparto.md`, la hoja y el diagrama.

**Revisión por pares.** Entrega la tabla a alguien sin tu diagrama y pídele que reconstruya la suma y señale de qué base sale cada porcentaje. Si no puede, falta una columna o una explicación.

## Ejercicios

Escribe en cada respuesta la base sobre la que calculas. La mayor parte de los errores de reparto nacen de cambiar de base sin decirlo.

### 1. Separar el impuesto

PVP 33 con impuesto del 10 %. ¿Cuál es el neto?

**Criterio de aceptación:** división, no resta. **Solución comentada:** 30; el impuesto es 3.

### 2. Base de la regalía

Neto 30, la editorial recibe 14. Calcula 10 % sobre cada base.

**Criterio:** ambas cifras. **Solución comentada:** 3 y 1,4; la diferencia es más del doble.

### 3. Devolución

Se entregan 800, se devuelven 200, la editorial recibe 8 por vendido. ¿Ingreso?

**Criterio:** venta neta. **Solución comentada:** 600 por 8, 4.800.

### 4. Equilibrio

Costos fijos 2.000, impresión de 1.000 ejemplares a 2,5, ingreso 9 y regalía 1,5 por vendido.

**Criterio:** fórmula visible. **Solución comentada:** 4.500 entre 7,5, 600 ejemplares.

### 5. Comparar canales

Calcula el neto de un libro propio en librería y en venta directa, con todos los costos del canal.

**Criterio:** ninguna comparación omite costos. **Pista:** envío y horas.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Porcentajes que no suman el PVP | Bases mezcladas | Una columna de base |
| «La librería gana 40 %» | Confundir margen bruto con ganancia | Restar sus costos |
| Impuesto restado mal | Porcentaje sobre el total | Dividir entre uno más la tasa |
| Regalía sin base | Contrato no leído | Citar la cláusula |
| Ignorar devoluciones | Se cuenta lo entregado | Usar venta neta |
| Cifra «del sector» sin fuente | Memoria | Fuente y fecha o supuesto |

El error que más daña las conversaciones es presentar un supuesto como costumbre universal. El que más daña la caja es olvidar que lo entregado no es lo vendido.

## Autoevaluación

**1. ¿El impuesto de un PVP de 22 al 10 % es 2,2?**

<details><summary>Respuesta</summary>

No. El neto es 22 entre 1,10, 20; el impuesto es 2.

</details>

**2. ¿Qué paga la librería con su descuento?**

<details><summary>Respuesta</summary>

Local, personal, sistemas, mermas y el costo de tener libros sin vender; no es toda ganancia.

</details>

**3. ¿Por qué importa la base de la regalía?**

<details><summary>Respuesta</summary>

Porque el mismo porcentaje sobre precio neto o sobre ingreso editorial da importes muy distintos.

</details>

**4. ¿Qué diferencia hay entre venta en firme y consignación?**

<details><summary>Respuesta</summary>

En firme el comprador adquiere; en consignación se liquida lo vendido y lo demás puede regresar. Las cláusulas precisan los derechos.

</details>

**5. ¿Por qué una devolución del 30 % pesa tanto?**

<details><summary>Respuesta</summary>

Porque los costos de impresión y fijos no disminuyen, pero el ingreso sí.

</details>

**6. ¿Cómo se calcula el punto de equilibrio de una tirada ya impresa?**

<details><summary>Respuesta</summary>

Costos que no dependen de las ventas entre lo que deja cada ejemplar vendido.

</details>

**7. ¿Qué escribes junto a un porcentaje inventado?**

<details><summary>Respuesta</summary>

Que es un supuesto, con su razón.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Precio de venta al público | list price | Lo que paga quien compra. |
| Descuento comercial | trade discount | Rebaja sobre el precio que recibe el vendedor. |
| Distribuidora | distributor | Empresa que almacena, envía y cobra. |
| Regalía | royalty | Pago a la autoría según el contrato. |
| Anticipo | advance | Pago adelantado a cuenta de regalías. |
| Consignación | consignment | Entrega con liquidación de lo vendido. |
| Devolución | return | Ejemplares que regresan sin venderse. |
| Costo fijo | fixed cost | No cambia con los ejemplares vendidos. |
| Punto de equilibrio | break-even point | Ventas con las que no se gana ni se pierde. |

## Evidencia y criterio de aceptación

**Artefacto:** diagrama de reparto del precio de un libro con supuestos explícitos y fuente de cada porcentaje.

Lista de verificación:

- PVP e impuesto separados correctamente.
- Cada porción con base, valor y fuente o la palabra «supuesto».
- La suma coincide con el precio.
- Canal y condiciones descritos.
- Escenario con devoluciones.
- Límites escritos.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Porcentajes sin base ni fuente |
| Suficiente | Diagrama completo con supuestos declarados |
| Sólido | Además, comparación de canales, equilibrio, devoluciones y línea de tiempo |

## Límites

Las condiciones comerciales, los impuestos y las reglas de precio cambian entre países, canales y contratos. Esta clase enseña la estructura, no las cifras. No es asesoría legal, tributaria ni contable. Los contratos pueden tener cláusulas de confidencialidad: no publiques condiciones que no puedas compartir.

Al hablar de reparto, evita culpar a personas por una estructura que no decidieron solas. Presenta el diagrama con etiquetas y valores escritos, sin depender del color, para que se lea con lector de pantalla. Si usas inteligencia artificial, no le entregues contratos sin autorización, comprueba las sumas y declara el uso.

### ¿Cuál es el porcentaje normal de una librería?

No hay uno universal. Pregunta las condiciones que te aplican y anota la fecha.

### ¿Por qué el libro no baja de precio si la imprenta es barata?

Porque la impresión es una de varias porciones. En el ejemplo son 3 de 22; reducirla a 2 cambia poco el precio y mucho la tentación de imprimir de más.

### ¿Quién decide el reparto?

Los contratos y la negociación entre las partes, dentro de la ley. Ningún diagrama lo fija: lo describe.

### ¿Qué hago si no consigo ninguna cifra real?

Haz el diagrama entero con supuestos declarados y marca cuáles cambiarían la conclusión. Luego escribe a quién preguntarías cada uno. El ejercicio sigue valiendo como mapa de lo que hay que averiguar.

### ¿Puedo publicar las condiciones de mi distribuidora?

Depende del contrato. Muchas incluyen confidencialidad. Publica rangos o supuestos declarados si no tienes permiso.

### ¿La autoedición elimina los porcentajes?

Elimina algunos intermediarios y traslada sus funciones y costos a quien publica.

## Fuentes

- Contrato de edición, condiciones de distribución y tarifas de proveedores que te apliquen, con fecha (sugerida, no consultada en esta versión).
- Legislación tributaria y de precio del libro de tu país (sugerida, no consultada en esta versión).
- Cámara Chilena del Libro: publicaciones sobre el sector en Chile (sugerida, no consultada en esta versión).
- CERLALC: estudios sobre el mercado del libro en Iberoamérica (sugerida, no consultada en esta versión).
- John B. Thompson, Merchants of Culture: descuentos, devoluciones y concentración en la edición comercial angloamericana (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Se apoya en Cadena de suministro, distribución y ventas, en La editorial como empresa y en Edición en el siglo XX: grandes casas. Los indicadores de ventas y el pronóstico aportan las cantidades.

La siguiente clase, Economía del autor, cambia de silla: qué ingresa y qué gasta quien escribe, y cuántos ejemplares hacen falta para recuperar lo invertido.

---

<div align="center">

**[← Clase 42.13](../../42/13/README.md) · [📘 Bloque 42](../../../partes/42-datos-analitica-y-economia-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 42.15 →](../../42/15/README.md)**

[⏮ Bloque 41](../../../partes/41-historia-del-libro-y-de-la-edicion.md) · [Bloque 43 ⏭](../../../partes/43-critica-y-teoria-literaria.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
