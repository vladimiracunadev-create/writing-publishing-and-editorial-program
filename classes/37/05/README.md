<div align="center">

# 📗 Clase 37.05 — Precio de venta y márgenes

**Bloque 37 · La editorial como empresa · clase 5 de 24**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 37.04](../../37/04/README.md) · [📘 Bloque 37](../../../partes/37-la-editorial-como-empresa.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 37.06 →](../../37/06/README.md)**

[⏮ Bloque 36](../../../partes/36-propiedad-intelectual-y-derechos.md) · [Bloque 38 ⏭](../../../partes/38-direccion-y-gerencia-editorial.md)

</div>

---

**Roles que más usan esta parte:** [Editor/a de adquisiciones](../../../roles/editor-adquisiciones.md) · [Editor/a de colección o serie](../../../roles/editor-coleccion.md) · [Gerente / director/a editorial](../../../roles/gerente-editorial.md) · [Gerente comercial y de ventas](../../../roles/gerente-comercial-ventas.md) · [Publisher y fundador/a de microeditorial](../../../roles/publisher-microeditor.md) · [Productor/a audiovisual y escénico](../../../roles/productor-audiovisual-escenico.md)

## Antes de empezar

En Costos de producción de un libro construiste una tabla con los fijos del título, los variables por ejemplar y el costo unitario para tres tiradas. Ahora pasas al otro lado de la cuenta: cuánto dinero llega a la editorial por cada libro vendido. Necesitas tener esa tabla y la ficha de viabilidad de la clase anterior.

El caso sigue siendo Editorial Arrayán, ficticia, y su ensayo «Cuadernos del estero». Tirada en estudio: 1.000 ejemplares, con 3.000 um de fijos, 2,00 um de impresión por ejemplar y 0,40 um de logística. Inés Valdés está pensando en un precio de 12 um. Todos los porcentajes de reparto son supuestos inventados para aprender el método; en la vida real los fija cada acuerdo.

Vas a producir `reparto.md`: el cálculo del reparto del precio de tapa entre cuatro actores, librería, distribuidor, autor y editorial, para un título y un canal, con su margen y una comparación con otro canal.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Descomponer un precio de tapa en lo que se queda cada actor de la cadena.
2. Calcular el precio neto que recibe la editorial y distinguirlo del precio al público.
3. Diferenciar margen por ejemplar, margen porcentual y ganancia de un título.
4. Comparar la rentabilidad de distintos canales con sus costos propios.
5. Fijar un precio combinando costos, mercado y reparto, y explicar la decisión.
6. Reconocer cómo cambian la regalía y los impuestos según la base pactada.

## Por qué importa

El precio es la única cifra que el lector ve, y una de las pocas que la editorial decide. Muy bajo, no cubre los costos; muy alto, se vende menos o el lector lo percibe como excesivo. Y el mismo precio produce resultados muy distintos según dónde se venda el libro.

Muchas sorpresas vienen de pensar que si el libro cuesta 2 um imprimirlo y se vende a 12, la editorial gana 10. No es así. Entre el lector y la editorial hay personas y empresas que cobran por su trabajo: la librería que exhibe y vende, el distribuidor que coloca, factura y cobra, y el autor que escribió la obra. Entender el reparto evita promesas imposibles y permite negociar con argumentos.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Precio de tapa | Precio al público indicado | Es la base de muchos porcentajes |
| Descuento de canal | Parte que retiene quien vende o distribuye | Define cuánto llega a la casa |
| Precio neto | Lo que la editorial cobra | Es el ingreso real para cubrir costos |
| Margen | Neto menos costos variables | Paga los fijos y después genera ganancia |
| Base de la regalía | Sobre qué importe se calcula el porcentaje | Cambia mucho lo que recibe el autor |

## La idea, paso a paso

### Tres precios que se confunden

El **precio de tapa**, o precio de venta al público, es el indicado para el lector. En algunos países existe un régimen de precio fijo del libro que obliga a venderlo a ese precio, con excepciones reguladas; en otros, el vendedor puede cambiarlo. Esto depende de la ley aplicable y conviene verificarlo.

El **precio neto** es lo que la editorial recibe por cada ejemplar después de descuentos y comisiones de la cadena. Es la cifra con la que se pagan la impresión, la regalía y los gastos.

El **precio de costo** o costo unitario es lo que cuesta producir y entregar el ejemplar, visto en la clase anterior. Ninguno de los tres es el otro, y la mayor parte de los errores de esta clase vienen de tratarlos como si fueran intercambiables.

### Los actores de la cadena

En la venta a través de librería con distribuidor participan al menos cuatro actores que se reparten el precio.

La **librería** pone espacio, personal, exhibición y atención al comprador. Se queda con un porcentaje del precio, a menudo llamado descuento de librería, porque la editorial o el distribuidor le venden el libro más barato que al público.

El **distribuidor** lleva los libros a las librerías, administra pedidos, factura, cobra y gestiona devoluciones. Su parte suele ser un porcentaje del precio, a veces calculado junto con el de la librería en un solo descuento que el distribuidor reparte.

El **autor** recibe una regalía, un porcentaje pactado sobre una base que puede ser el precio de tapa o el ingreso neto de la editorial.

La **editorial** recibe lo que queda del precio tras la librería y el distribuidor, y de eso paga al autor, la imprenta, la logística y sus costos fijos.

### El reparto, paso a paso

Para «Cuadernos del estero» supondremos, sin referencia de mercado, un precio de tapa de 12 um sin impuestos, un 35 % para la librería, un 20 % para el distribuidor y una regalía del 10 % del precio de tapa.

- Librería: 35 % de 12 = 4,20.
- Distribuidor: 20 % de 12 = 2,40.
- Editorial cobra: 12 − 4,20 − 2,40 = 5,40.
- Autor: 10 % de 12 = 1,20, que la editorial paga de sus 5,40.
- Editorial conserva: 5,40 − 1,20 = 4,20.

![Capas que muestran el precio de tapa de doce unidades repartido entre librería, distribuidor, autor, costo del libro y margen de la editorial](../../../assets/diagramas/clases/37-05-1.svg)

Las capas muestran los cuatro actores y que la parte de la editorial no es la primera capa sino la última. Se ve que de 12 um la casa conserva 4,20 antes de pagar el libro. La figura deja de valer si se toma como norma: los porcentajes cambian con el acuerdo, el país, el tipo de libro y el volumen, y en la venta directa algunas capas desaparecen y aparecen otras.

Falta restar la impresión y la logística: 4,20 − 2,00 − 0,40 = 1,80 um. Ese es el **margen por ejemplar** vendido por librería. Todavía no es ganancia: con esos 1,80 hay que recuperar los 3.000 um de fijos. La clase Punto de equilibrio y tirada calcula cuántos ejemplares hacen falta.

### Margen, porcentaje y ganancia

El **margen** se puede expresar en dinero o en porcentaje. En dinero, 1,80 um por ejemplar. En porcentaje, hay que decir sobre qué: 1,80 sobre el precio de tapa de 12 es 15 %; sobre el neto de 5,40, 33 %. Decir «tenemos un margen del 33 %» sin aclarar la base puede engañar a quien escucha y a ti.

La **ganancia** del título es otra cosa: es el resultado después de cubrir todos los costos, incluidos los fijos. Con 1.000 ejemplares vendidos, la contribución sería 1.800 um, y los fijos son 3.000: el título pierde 1.200 um, a pesar de tener un margen positivo en cada venta.

![Comparación entre el margen por ejemplar, que descuenta costos variables, y la ganancia, que además descuenta los costos fijos](../../../assets/diagramas/clases/37-05-2.svg)

La comparación separa dos cifras que suelen llamarse igual en la conversación. El margen por ejemplar puede ser positivo y la ganancia negativa. La distinción deja de importar solo en un caso extremo, cuando no hay costos fijos, algo que casi nunca ocurre en un libro.

### La base de la regalía cambia todo

La misma cifra de «10 %» puede significar pagos muy distintos. Sobre el precio de tapa de 12 um, son 1,20 um por ejemplar. Sobre el neto de 5,40, son 0,54. Para el autor, la diferencia es grande; para la editorial también.

Ninguna base es la correcta en abstracto. Algunos acuerdos usan precio de tapa porque el autor puede comprobarlo; otros usan ingreso neto porque acompaña a las condiciones reales de cada venta. Lo importante es que el contrato diga sin ambigüedad la base, qué se descuenta antes de aplicarla y cómo se tratan las ventas con descuentos especiales. La definición de «neto» varía entre contratos, y esto depende de lo pactado y de la ley aplicable; no es asesoría legal.

**Ejemplo.** En la venta a una biblioteca con 30 % de descuento sobre 12 um, el neto de la editorial es 8,40. Una regalía del 10 % sobre tapa sigue siendo 1,20; sobre neto, 0,84.

**Contraejemplo.** Una editorial promete «10 % de regalía» en una conversación y calcula sobre neto. El autor entendió tapa. El malentendido aparece en la primera liquidación y daña la relación. El error no está en la base elegida, sino en no haberla explicado.

### Impuestos en el precio

En muchos países la venta de libros tributa un impuesto al consumo, a veces con una tasa reducida o exención. Cuando el precio al público incluye impuesto, esa parte no es ingreso de la editorial ni de la librería. Conviene calcular el reparto sobre el precio sin impuesto, o aclarar que se calcula con impuesto incluido. Las reglas sobre libros impresos, electrónicos y audiolibros pueden diferir. Verifica la tasa vigente con un profesional; en este ejemplo, los precios se dan sin impuestos para no inventar una tasa.

### Cada canal reparte distinto

El mismo libro vendido en una feria, en la web o a una institución deja cifras muy diferentes. Vale la pena ponerlas en una tabla con sus costos propios.

| Canal | Cobra la editorial | Regalía | Impresión | Logística y venta | Margen |
| --- | --- | --- | --- | --- | --- |
| Librería con distribuidor | 5,40 | 1,20 | 2,00 | 0,40 | 1,80 |
| Web propia | 12,00 | 1,20 | 2,00 | 1,90 | 6,90 |
| Feria | 12,00 | 1,20 | 2,00 | 1,40 | 7,40 |
| Institución, 30 % de descuento | 8,40 | 1,20 | 2,00 | 0,40 | 4,80 |

Las cifras son inventadas. En la web, la logística y venta incluyen embalaje, envío asumido en parte y comisión del medio de pago. En la feria incluyen una parte del costo del puesto. Si esos costos no se anotan, la venta directa parece mejor de lo que es.

La venta directa deja más margen por ejemplar, pero exige trabajo: atender, empaquetar, enviar, llevar la caja y conseguir que el comprador llegue. Si una venta web consume una hora de una persona, hay que contarla. Además, la venta directa puede molestar a librerías si la editorial vende más barato que ellas; muchas casas evitan descuentos propios por esa razón y por las reglas de precio fijo donde existen.

### Descuentos especiales y ofertas

No todas las ventas se hacen con el mismo descuento. Las librerías grandes pueden pedir condiciones distintas, las ventas al mayor a veces exigen un precio especial y las campañas pueden incluir rebajas. Antes de aceptar, calcula el margen con ese descuento. Si es negativo, cada ejemplar vendido aumenta la pérdida, y solo tiene sentido como decisión deliberada, por ejemplo, para saldar existencias que de otro modo costarían más almacenar.

**Ejemplo.** Una cadena pide un 50 % de descuento de librería, más el 20 % del distribuidor. La editorial cobraría 12 − 6 − 2,40 = 3,60. Menos regalía sobre tapa 1,20, impresión 2,00 y logística 0,40, el margen es 0. Cada ejemplar vendido no contribuye nada a los fijos. La oferta solo tendría sentido si eliminara riesgo, por ejemplo con compra firme, o si sirviera a otro objetivo escrito.

### Compra firme y consignación

Las condiciones de pago cambian el valor de un precio. En una **compra firme**, el comprador paga los ejemplares y, en principio, no los devuelve salvo lo que se pacte. En **consignación**, la librería recibe los libros y paga solo lo que venda, devolviendo el resto. Con consignación, el margen calculado solo se realiza con ventas confirmadas. Un descuento algo mayor en compra firme puede ser preferible a una consignación generosa que acaba en cajas de vuelta. La clase Gestión de inventario y devoluciones lo desarrolla.

### Fijar el precio con tres miradas

El precio no sale de una sola operación. Conviene mirar el costo, el mercado y el reparto.

El **piso** es el precio por debajo del cual cada venta pierde. Con 2,40 de costos variables y el reparto del ejemplo, el neto de 45 % del precio menos la regalía del 10 % deja 35 % del precio para cubrirlos. El piso es 2,40 / 0,35 ≈ 6,86 um. Por debajo de eso, vender más empeora el resultado. Por encima, falta todavía cubrir los fijos.

El **mercado** marca un rango razonable según libros comparables: formato, extensión, imágenes, género y público. Para el ensayo, Inés observó libros parecidos entre 11 y 13 um. Ese dato no prueba cuánto venderías a cada precio, pero sitúa la expectativa.

El **reparto** muestra qué le toca a cada canal. Un precio que funciona en la web puede no funcionar en librería.

![Secuencia para fijar el precio combinando piso de costos, rango de mercado, reparto del canal y comprobación de escenarios](../../../assets/diagramas/clases/37-05-3.svg)

La secuencia combina las tres miradas y termina en una decisión escrita. Muestra que el costo solo da un límite inferior, no el precio. Deja de valer cuando la editorial no fija el precio: en un encargo, lo que se negocia es el precio total del proyecto; en algunos canales digitales, la plataforma impone rangos o condiciones que hay que verificar.

### Precio y número de ventas

Subir el precio suele reducir ventas, pero nadie sabe cuánto sin datos. En vez de asumirlo, prueba dos escenarios. A 12 um, el ensayo deja 1,80 por ejemplar; a 15, con el mismo reparto, la editorial cobra 6,75 y la regalía es 1,50, así que el margen es 6,75 − 1,50 − 2,40 = 2,85. Si a 12 vendes 850 y a 15 vendes 700, la contribución sería 1.530 frente a 1.995 um. Si a 15 vendes solo 500, sería 1.425. El resultado depende de una cifra que no tienes. Dilo, pregunta a libreros, mira comparables y, si puedes, prueba con una preventa.

### Precio del libro digital y el audiolibro

Los formatos digitales no tienen impresión ni almacén, pero sí comisiones de plataforma, costos de conversión y, en el audio, de narración y producción. Algunas tiendas aplican un porcentaje según el precio o el territorio y esas condiciones cambian: verifica la vigencia en la fuente oficial de cada plataforma antes de calcular. El margen se calcula igual, lo que cambia son los actores: la tienda o el agregador ocupan el lugar de librería y distribuidor.

### Qué se negocia y con quién

El reparto no es una ley natural. La editorial puede conversar el descuento de una librería según el volumen o las devoluciones permitidas, la comisión del distribuidor según los servicios que presta, y la regalía con el autor según el anticipo, el formato y las escalas. Negociar con la hoja delante permite ofrecer algo a cambio: una librería puede aceptar menos descuento si el pedido es firme y la editorial asume el envío; un autor puede aceptar un porcentaje menor en un canal de bajo margen si recibe más en los de alto margen.

La negociación tiene límites éticos y, en algunos países, legales. No se trata de trasladar todo el riesgo a la parte más débil, ni de presionar a proveedores pequeños con condiciones que no pueden sostener.

### Escalas de regalía

Algunos contratos usan **escalas**: un porcentaje hasta cierto número de ejemplares y uno mayor después. La idea es que la editorial recupere primero sus fijos y que el autor participe más cuando el libro funciona. Por ejemplo, 8 % hasta 2.000 ejemplares y 10 % a partir de ahí. Al calcular el margen, usa la tasa que corresponde a cada tramo; promediar sin mirar puede esconder que las primeras ventas dejan más margen y las últimas menos.

Una escala es un acuerdo que ambas partes deben entender. Explica con un ejemplo numérico qué recibirá el autor con 1.000, 3.000 y 5.000 ejemplares, y sobre qué base. Si el contrato también contempla descuentos especiales con una tasa reducida, di a partir de qué descuento se aplica y por qué, porque esa cláusula suele ser la que más sorpresas produce.

### El precio y lo que comunica

El precio no solo cubre costos: también dice algo sobre el libro. Un volumen pequeño a un precio alto puede parecer caro aunque sea difícil de producir; un libro muy barato puede sugerir que es descartable o provisional. El lector compara con lo que ya conoce, y lo que conoce son otros libros de su género, su librería habitual y su presupuesto.

Por eso conviene decidir el precio junto con el formato. Si el costo obliga a un precio por encima del rango, puedes cambiar el formato, el papel o la extensión, o puedes ofrecer algo que justifique la diferencia, como un mapa, una edición cuidada o un prólogo. Lo que no conviene es disimular: un precio alto con una edición pobre se descubre al abrir el libro.

El precio de una colección también importa. Si los libros de «Orillas» se parecen en extensión y diseño, el lector espera precios cercanos. Un volumen que cuesta el doble que el anterior exige una explicación visible, o se percibe como error.

Y cuidado con el redondeo. Pasar de 12 a 11,90 o a 12,50 puede parecer un detalle, pero sobre una tirada de mil ejemplares y un neto del 45 % cada unidad monetaria de precio de tapa son 450 um de ingreso. Cambia el precio con intención y deja anotada la razón.

### Precio de un libro de fondo

Un título publicado hace tres años no tiene por qué conservar el mismo precio para siempre. Los costos de impresión, la moneda y los precios de los libros parecidos cambian. Al reimprimir, recalcula el reparto con la cotización nueva y compara con lo que hoy acepta el mercado.

Subir el precio de un libro de fondo tiene riesgos: las librerías con existencias antiguas, las etiquetas, las fichas en tiendas y los catálogos deben actualizarse. Donde exista precio fijo, los cambios pueden requerir procedimientos o plazos determinados por la ley aplicable. Anuncia el cambio a la distribuidora con tiempo y no dejes que convivan dos precios sin explicación.

Bajar el precio también es una decisión. Puede servir para vender existencias paradas, pero devalúa los ejemplares ya vendidos a quien pagó el precio anterior y puede molestar a quien no lo sabe. Antes de hacerlo, calcula si el margen sigue siendo positivo y si las reglas vigentes lo permiten.

### El reparto cuando el autor participa en el riesgo

Hay acuerdos en los que el autor aporta dinero o compra ejemplares a precio reducido. En ese caso, los cuatro actores cambian de posición: quien arriesga y quien cobra ya no coinciden con el reparto clásico. Conviene escribir dos tablas, una para la venta ordinaria y otra para las ventas al autor, y decir con claridad si sobre estas últimas se paga regalía.

Si el autor compra cien ejemplares a la mitad del precio de tapa, la editorial cobra 600 um en el ejemplo del ensayo, menos la impresión y la logística, sin librería ni distribuidor. Es una venta favorable, pero no es la misma que vender cien ejemplares a lectores desconocidos: puede que el autor luego los venda él mismo y compita con las librerías. Las condiciones de esa compra deben estar en el contrato y explicarse antes de firmar.

### Revisar el reparto cuando ya hay ventas

El cálculo de antes de publicar es una hipótesis; las primeras liquidaciones la ponen a prueba. Cuando llegue la primera, compara por canal lo previsto y lo ocurrido: cuántos ejemplares pasaron por librerías y cuántos por venta directa, qué descuento se aplicó de verdad, qué comisiones adicionales aparecieron y cuánto volvió como devolución. Puede que un canal que parecía secundario aporte la mayor parte del margen, o que un descuento especial que aceptaste «por una vez» se haya repetido en varios pedidos.

Ese repaso cambia decisiones concretas: cuánto reimprimir, en qué canal poner esfuerzo y si el precio debe revisarse. Anota la diferencia en el mismo archivo del reparto, con la fecha de la liquidación. Si las cifras reales se apartan mucho de las previstas, el problema puede estar en el supuesto de descuento, en la mezcla de canales o en un costo que no contaste, y conviene saber cuál antes de repetir la cuenta en el siguiente libro.

### Cómo presentar el precio a quien decide contigo

Una cifra sola invita a opinar; una cifra con su cuenta invita a revisar. Cuando lleves el precio a una reunión, muestra en una sola hoja cuánto paga el lector, cuánto retiene cada actor, cuánto cuesta el ejemplar, cuánto queda y cuántos habría que vender. Añade dos precios alternativos calculados del mismo modo, para que la conversación compare opciones en lugar de defender una. Indica qué porcentajes están confirmados por escrito y cuáles son supuestos.

Si la persona que escucha no está habituada a las cifras, traduce el reparto a diez ejemplares: de 120 um que pagan diez lectores, la librería retiene 42, el distribuidor 24, el autor 12 y la editorial recibe 42, de los cuales 24 pagan impresión y logística. Quedan 18 um para recuperar la edición. Dicho así, nadie necesita saber qué es un margen para entender por qué hacen falta muchos lectores.

## Ejemplo guiado

### Caso 1: el reparto del ensayo

Este caso es ficticio. Inés prepara la hoja `reparto.md` para su reunión con la autora y con el distribuidor.

**Paso 1, el precio.** 12 um sin impuestos, elegido tras observar comparables entre 11 y 13.

**Paso 2, el canal.** Librerías mediante distribuidor, con 35 % y 20 % como supuestos que todavía no están firmados.

**Paso 3, la tabla de actores.**

| Actor | Base | Porcentaje | Monto por ejemplar |
| --- | --- | --- | --- |
| Librería | Precio de tapa | 35 % | 4,20 |
| Distribuidor | Precio de tapa | 20 % | 2,40 |
| Autor | Precio de tapa | 10 % | 1,20 |
| Editorial (antes de costos) | Resto | 35 % | 4,20 |

La suma es 12, que es la comprobación básica: si los montos no suman el precio, falta un actor o hay una base mal aplicada.

**Paso 4, costos variables.** 2,00 de impresión y 0,40 de logística. Margen: 1,80, un 15 % del precio de tapa.

**Paso 5, lectura.** Con 1.000 ejemplares vendidos, 1.800 um de contribución frente a 3.000 de fijos: pérdida de 1.200. La editorial no puede contar solo con librerías.

**Paso 6, alternativas.** Añadir venta web y feria para una parte de la tirada; buscar el apoyo de 2.000 um de la ficha de viabilidad; o subir el precio a 15, sabiendo que la venta puede bajar. Inés anota que decidirá con el apoyo confirmado y revisará el precio antes de imprimir la cubierta.

### Caso 2: la oferta de la cadena

Una cadena de librerías, inventada, ofrece pedir 300 ejemplares a consignación con 45 % de descuento. Tomás calcula: la editorial cobraría 12 − 5,40 − 2,40 = 4,20; menos regalía 1,20, impresión 2,00 y logística 0,40, el margen es 0,60. Además, por ser consignación, solo se cobra lo vendido y los devueltos pueden volver dañados. Si vende 200 de los 300, aporta 120 um de contribución y 100 ejemplares regresan.

Inés responde con una contraoferta: compra firme de 150 ejemplares al 45 %, con el mismo margen de 0,60 pero sin riesgo de devolución, o consignación al 35 %. La cadena acepta la compra firme de 120. Es menos volumen, pero es cierto. Inés registra la decisión con su razón, para no reabrirla por la tentación de «colocar más».

### Caso 3: el encargo tiene otra cuenta

La municipalidad pide un libro de 300 ejemplares. Aquí no se divide un precio de tapa entre cadena: se cotiza el proyecto completo. Tomás suma fijos de 3.800, impresión de 300 ejemplares a 4,50 y entrega, 200: total 5.350. Para cubrir además la estructura y el riesgo de cambios de alcance, propone 6.400 um con pagos en tres partes. El margen del encargo es 1.050 um antes de estructura. No hay regalía si la obra se produce como trabajo por encargo con derechos pactados, pero eso debe decir el contrato y la ley aplicable determina los efectos.

### Caso 4: dos precios, la misma mesa

En la reunión, el distribuidor propone 13 um para el ensayo y la autora prefiere 11, porque teme que sus vecinos no lo compren. Inés no vota: trae la tabla. A 11 um, la editorial cobra 4,95, paga 1,10 de regalía y conserva 3,85; menos 2,40 de impresión y logística, el margen es 1,45. A 13 um, cobra 5,85, paga 1,30 y conserva 4,55; el margen es 2,15.

Para que ambos precios aporten la misma contribución total, las ventas a 13 um pueden ser cerca de un tercio menores que a 11, porque 2,15 entre 1,45 es cerca de 1,48: vender 850 ejemplares a 11 equivale en contribución a unos 573 a 13. Ese número convierte la discusión en una pregunta verificable: ¿de verdad creemos que al subir dos unidades se perdería un tercio de las ventas? La autora propone preguntar en la librería local y hacer la preventa a 12. Se acuerda 12 um, con la razón escrita y la revisión a los seis meses.

## Práctica

### Taller: reparto y comparación de canales

**Materiales.** Tu `costos.csv`, una hoja de cálculo, precios observados de libros parecidos con fecha y, si es posible, condiciones reales de una librería o distribuidor (sin divulgar datos confidenciales).

**Tiempo.** Unos 90 minutos.

1. **Precio inicial (10 min).** Elige un precio y anota los comparables que lo apoyan.
2. **Actores (20 min).** Para el canal principal, anota porcentaje, base y monto de cada uno; marca cuáles son supuestos.
3. **Margen (15 min).** Resta impresión, logística y regalía; calcula el margen en dinero y sobre precio y neto.
4. **Segundo canal (15 min).** Repite para venta directa con sus costos de cobro y envío.
5. **Piso y rango (10 min).** Calcula el precio piso y compáralo con el rango del mercado.
6. **Decisión (20 min).** Elige precio y canales, escribe la razón, qué revisarías y cuándo.

**Entregables.** `reparto.md` con la tabla de actores, el margen y la decisión, y `canales.csv` con canal, neto, regalía, costos y margen.

### Comprobaciones

Verifica que los montos de los actores suman el precio. Cambia el descuento de librería en cinco puntos y observa el efecto sobre el margen: si el margen desaparece, anota qué descuento máximo puede aceptar la casa.

## Ejercicios

### 1. Reparto básico

Precio 20 um, librería 30 %, distribuidor 25 %, regalía 10 % sobre tapa, impresión 4 um y logística 0,50. ¿Cuál es el margen?

**Criterio:** tabla de actores y comprobación de suma. **Solución comentada:** librería 6, distribuidor 5, neto 9; regalía 2; margen 9 − 2 − 4 − 0,50 = 2,50 um.

### 2. Base de la regalía

Con los mismos datos, calcula la regalía y el margen si el 10 % fuera sobre el neto.

**Criterio:** explica quién gana y quién pierde. **Solución comentada:** regalía 0,90; margen 3,60. La editorial conserva 1,10 más y el autor recibe 1,10 menos por ejemplar.

### 3. Precio piso

Costos variables 3 um, la editorial cobra el 45 % del precio y paga 8 % de regalía sobre tapa. ¿Cuál es el precio piso?

**Criterio:** plantea la desigualdad. **Solución comentada:** 3 / (0,45 − 0,08) = 3 / 0,37 ≈ 8,11 um.

### 4. Oferta negativa

Encuentra un descuento total con el que el margen del ejemplo del ensayo sea cero.

**Criterio:** usa 12 um, regalía 1,20 y variables 2,40. **Solución comentada:** la editorial necesita cobrar 3,60, así que el descuento total es 8,40, es decir 70 %.

### 5. Explicar al autor

Escribe cinco líneas que expliquen a una autora por qué de 12 um no salen «10 um de ganancia».

**Criterio:** menciona los actores, los costos y los fijos sin atribuir avaricia a nadie. **Pista:** usa la tabla y dilo con un ejemplo de diez ejemplares.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| «Ganamos 10 por libro» | Se resta solo la impresión | Restar descuentos, regalía, logística y fijos |
| Margen en porcentaje sin base | No se aclara sobre qué | Indicar precio de tapa o neto |
| Venta directa sobreestimada | No se cuentan envío, cobro y horas | Añadir costos propios del canal |
| Descuentos aceptados sin cuenta | Se valora el volumen | Calcular margen antes de responder |
| Precio fijado solo con costos | Se ignora al lector | Contrastar con comparables y probar |
| Regalía malentendida | Base no escrita | Fijarla en contrato y explicarla con ejemplo |

El error más serio es el segundo, porque permite discutir sin darse cuenta de que se habla de cosas distintas. Dos personas pueden defender «el 30 % de margen» con bases diferentes y llegar a decisiones contrarias. Exige siempre la base junto al porcentaje.

## Autoevaluación

**1. ¿En qué se diferencia el precio de tapa del neto?**

<details><summary>Respuesta</summary>

El de tapa es el que paga el lector; el neto es lo que cobra la editorial tras los descuentos de la cadena. Solo el neto está disponible para pagar regalía y costos.

</details>

**2. ¿Por qué un margen positivo puede convivir con pérdidas?**

<details><summary>Respuesta</summary>

Porque el margen no descuenta los fijos. Si la suma de márgenes de las unidades vendidas es menor que los fijos, el título pierde.

</details>

**3. ¿Qué cambia si la regalía se calcula sobre neto?**

<details><summary>Respuesta</summary>

El monto por ejemplar se reduce y varía con el descuento de cada venta. Debe quedar definido qué es «neto».

</details>

**4. ¿Por qué la venta directa no es automáticamente mejor?**

<details><summary>Respuesta</summary>

Porque tiene costos de cobro, envío, embalaje y trabajo, y requiere atraer compradores. Además puede afectar la relación con librerías.

</details>

**5. ¿Qué es el precio piso?**

<details><summary>Respuesta</summary>

El precio bajo el cual cada venta no cubre sus costos variables y la regalía. No garantiza cubrir los fijos.

</details>

**6. ¿Cómo comprobarías que el reparto está bien?**

<details><summary>Respuesta</summary>

Sumando lo de cada actor y lo que queda a la editorial: debe dar el precio de tapa sin impuestos.

</details>

**7. ¿Cuándo aceptarías un margen cero?**

<details><summary>Respuesta</summary>

Solo como decisión deliberada, con una razón escrita, como liberar existencias cuyo almacenaje cuesta más, y sin que desplace ventas mejores.

</details>

**8. ¿Qué dato falta para saber si subir el precio conviene?**

<details><summary>Respuesta</summary>

Cuánto cambian las ventas. Sin datos, solo puedes probar escenarios y buscar indicios.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Precio de tapa | cover price | Precio de venta al público indicado para el libro. |
| Precio neto | net receipts | Lo que la editorial cobra tras descuentos. |
| Descuento de canal | trade discount | Parte del precio que retienen librería o distribuidor. |
| Margen | margin | Neto menos costos variables y regalía. |
| Regalía | royalty | Porcentaje de las ventas que corresponde al autor. |
| Precio piso | price floor | Precio mínimo que cubre lo que cuesta vender un ejemplar más. |
| Compra firme | firm sale | Venta en la que el comprador no puede devolver salvo pacto. |
| Consignación | consignment | Entrega que se paga solo por lo vendido. |

## Evidencia y criterio de aceptación

El artefacto es `reparto.md`: el cálculo del reparto del precio de tapa entre cuatro actores para un título y un canal.

Lista de verificación:

- Cada actor tiene porcentaje, base y monto.
- La suma iguala el precio sin impuestos.
- Se calculan margen en dinero y porcentaje con su base.
- Hay un segundo canal con sus costos propios.
- La decisión de precio incluye razón, supuestos y fecha de revisión.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Reparto | Faltan actores | Cuatro actores y suma correcta | Con bases explícitas y supuestos marcados |
| Margen | Confundido con ganancia | Margen y ganancia separados | Análisis de descuento máximo aceptable |
| Precio | Elegido por intuición | Costo y mercado | Escenarios de ventas y revisión prevista |

## Límites

Esta clase usa porcentajes inventados. Los descuentos, las comisiones y las regalías reales varían por país, tamaño de la casa, tipo de libro y acuerdo, y deben verificarse. No calcula el punto de equilibrio, que tiene su clase, ni trata en detalle la distribución, que se ve en Cadena de suministro, distribución y ventas.

El precio fijo del libro, los impuestos y las reglas de competencia dependen de la ley aplicable; no es asesoría legal ni fiscal. En particular, acordar precios entre competidores puede estar prohibido.

Sobre ética: explica a los autores cómo se calcula su pago y no uses bases ambiguas. Sobre accesibilidad: un formato accesible no debería cobrarse más caro por serlo sin razón, y conviene revisar las obligaciones aplicables. Sobre la inteligencia artificial: puede ayudarte a armar la hoja, pero revisa las fórmulas una a una y declara el uso.

### ¿Debo publicar el mismo precio en todos los canales?

En muchos casos conviene, por las reglas vigentes y por la relación con librerías. Las diferencias que hagas deben ser legales y deliberadas.

### ¿Cuánto descuento máximo puedo ofrecer?

El que deje margen suficiente según tu objetivo. Calcúlalo una vez por título y anótalo; así negocias con un límite claro.

## Fuentes

- Albert N. Greco, Clara E. Rodríguez y Robert M. Wharton, *The Culture and Commerce of Publishing in the 21st Century*, Stanford University Press. Qué respalda: la formación del precio y el reparto en la cadena (sugerida, no consultada en esta versión).
- John B. Thompson, *Merchants of Culture*, Polity Press. Qué respalda: el papel de los descuentos y las cadenas de venta en la economía editorial (sugerida, no consultada en esta versión).
- Charles T. Horngren, Srikant M. Datar y Madhav V. Rajan, *Contabilidad de costos*, Pearson. Qué respalda: el margen de contribución y su diferencia con la utilidad (sugerida, no consultada en esta versión).
- Centro Regional para el Fomento del Libro en América Latina y el Caribe (CERLALC), publicaciones sobre precio del libro. Qué respalda: la existencia de distintos regímenes de precio en la región (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Esta clase usa los datos de Costos de producción de un libro y se relaciona con lo que verás en Cadena de suministro, distribución y ventas. La regalía y el contrato se desarrollan en Anticipos y regalías: impacto financiero, y las devoluciones en Gestión de inventario y devoluciones.

El siguiente paso es Punto de equilibrio y tirada. Con el margen por ejemplar y los fijos en la mano, calcularás cuántos libros hay que vender para no perder y cómo elegir una tirada que no dependa de vender todo.

---

<div align="center">

**[← Clase 37.04](../../37/04/README.md) · [📘 Bloque 37](../../../partes/37-la-editorial-como-empresa.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 37.06 →](../../37/06/README.md)**

[⏮ Bloque 36](../../../partes/36-propiedad-intelectual-y-derechos.md) · [Bloque 38 ⏭](../../../partes/38-direccion-y-gerencia-editorial.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
