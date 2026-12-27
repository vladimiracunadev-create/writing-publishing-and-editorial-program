<div align="center">

# 📗 Clase 25.19 — Cálculo de costos de producción

**Bloque 25 · Tipografía, diseño y producción física · clase 19 de 24**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 25.18](../../25/18/README.md) · [📘 Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 25.20 →](../../25/20/README.md)**

[⏮ Bloque 24](../../../partes/24-software-y-produccion-editorial.md) · [Bloque 26 ⏭](../../../partes/26-digital-publishing-epub-y-accesibilidad.md)

</div>

---

**Roles que más usan esta parte:** [Corrector/a ortotipográfico y de pruebas](../../../roles/corrector-ortotipografico.md) · [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Diseñador/a editorial y maquetador/a](../../../roles/disenador-editorial-maquetador.md) · [Ilustrador/a](../../../roles/ilustrador.md) · [Diseñador/a de cubiertas](../../../roles/disenador-cubiertas.md) · [Especialista en preprensa y producción gráfica](../../../roles/especialista-preprensa.md)

## Antes de empezar

Has recorrido las piezas físicas del libro: formato, papel, encuadernación, acabados, métodos de impresión y preprensa. Cada una apareció con un «encarece» o un «abarata» al lado. En esta clase dejas los adjetivos y los conviertes en una cuenta que otra persona pueda revisar. De Offset, digital y tirada corta traes la distinción entre coste fijo y variable, que aquí se desglosa partida por partida.

El caso conductor es el de Domitila Huenchumán, personaje inventado, que coordina las publicaciones de una fundación ficticia. Va a imprimir *Oficios del río*, un libro de 200 páginas en una tinta, rústica fresada y cubierta a color con laminado. Su directora le pide un número: «¿cuánto cuesta cada libro?». Domitila sabe que la respuesta honrada empieza con otra pregunta: ¿cuántos?

Vas a producir una **hoja de cálculo con desglose de costos y tres escenarios de tirada con sus supuestos**. Todas las cifras de la clase son inventadas, están en unidades monetarias imaginarias, u. m., y no sirven como tarifa. Cuando hagas tu propio cálculo, sustitúyelas por cotizaciones fechadas. Los precios cambian y deben verificarse con cada proveedor.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Desglosar el coste de fabricación en partidas con su unidad de medida.
2. Separar costes fijos, variables y escalonados.
3. Estimar el papel necesario a partir de páginas, pliegos y merma.
4. Calcular el coste total y unitario de tres tiradas.
5. Distinguir coste unitario, coste marginal y capital inmovilizado.
6. Analizar cómo cambia el resultado al mover un supuesto cada vez.
7. Presentar un cálculo con supuestos, exclusiones y fecha.

## Por qué importa

El coste unitario alimenta casi todas las decisiones posteriores: el precio de venta, el descuento que se puede ofrecer a una librería, la cantidad que conviene imprimir y la viabilidad misma del proyecto. Un número mal construido no avisa. Parece exacto, con sus dos decimales, y se copia de un documento a otro.

Los errores típicos no son de aritmética sino de alcance. Se olvida el flete. Se ignora que una parte de los ejemplares llega dañada. Se divide por los libros impresos cuando muchos se regalarán. Se compara un número que incluye diseño con otro que no. Saber qué entra y qué queda fuera es más importante que la fórmula, que es una suma y una división.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Coste fijo | No cambia con la tirada | Se reparte: baja el unitario al crecer |
| Coste variable | Se suma por ejemplar | Marca el suelo del unitario |
| Coste escalonado | Salta por tramos | Rompe la proporción |
| Merma | Material y piezas que no llegan a libro | Aumenta lo que se compra |
| Flete | Depende de peso, volumen y destino | Puede alterar la comparación |
| Sensibilidad | Cambiar un supuesto y recalcular | Muestra qué datos conviene afinar |

## La idea, paso a paso

### Antes del número, la pregunta

«Cuánto cuesta el libro» puede significar cosas distintas. Puede ser cuánto cobra la imprenta, cuánto cuesta tenerlo en tu bodega, cuánto se ha gastado en crearlo o cuánto supone el proyecto entero, incluida la difusión y una parte del alquiler. Ninguna es la correcta en abstracto. Lo incorrecto es no decir cuál usas.

![Cuatro niveles anidados que van desde la fabricación en taller hasta el coste completo del proyecto editorial](../../../assets/diagramas/clases/25-19-1.svg)

La figura ordena esas respuestas como capas, cada una contenida en la siguiente. Esta clase calcula las dos interiores: fabricación y coste puesto en destino. Las exteriores se nombran para que no se confundan. Los límites entre capas no son universales; cada organización clasifica a su modo, y por eso tu hoja debe decirlo con palabras.

### La especificación como punto de partida

No se puede costear un libro «más o menos como este». Necesitas formato, número de páginas, tintas del interior y de la cubierta, papel con gramaje, encuadernación, acabados, cantidad y lugar de entrega. Cambiar cualquiera cambia el resultado. Por eso la primera pestaña de la hoja es la especificación, y todo cálculo apunta a ella.

*Oficios del río* queda así en nuestro ejemplo: 200 páginas, una tinta, papel interior de 80 gramos por metro cuadrado, cubierta a cuatro tintas por una cara con laminado, rústica fresada, entrega en la sede de la fundación.

### Las partidas

Una **partida** es cada línea de gasto. Conviene que tenga cuatro datos: nombre, unidad, importe y origen. El origen puede ser «cotización de tal fecha», «estimación propia» o «supuesto de ejercicio».

Las habituales en la fabricación son estas. **Preimpresión:** revisión de archivos, imposición y pruebas. **Preparación de máquina:** planchas y ajuste en offset. **Papel** del interior. **Impresión** del interior. **Cubierta:** su cartulina e impresión. **Acabados:** laminado, barniz u otros, con sus utillajes si los hay. **Encuadernación:** alzado, fresado o cosido, pegado de tapa y corte. **Empaque:** cajas, film, etiquetado. **Flete:** transporte hasta donde los necesitas.

Muchas imprentas cotizan un precio global y no dan este detalle. No pasa nada: puedes trabajar con totales de dos o tres tiradas, como aprendiste antes. El desglose sirve para entender de dónde sale el total, para estimar cambios y para detectar que una oferta omite algo.

### Fijos, variables y escalonados

Un coste **fijo** se paga una vez por trabajo, sea cual sea la cantidad: la prueba de color, las planchas, el ajuste. Un coste **variable** se suma con cada ejemplar: el papel, la encuadernación, el material del laminado.

Hay un tercer comportamiento, el **escalonado**. El flete no suele crecer libro a libro: cuesta una cantidad mientras la carga cabe en cierto vehículo o palé y salta cuando necesita otro. El almacén funciona igual. En nuestro ejemplo el flete ficticio es de 100 u. m. para 500 ejemplares, 160 para 1 000 y 240 para 2 000.

La clasificación vale dentro de una repetición concreta. Si reimprimes, los costes fijos de máquina se vuelven a pagar, aunque los de maquetación no. Y si la tirada crece mucho, puede cambiar la máquina y con ella todo el esquema.

### El papel: de las páginas a los kilos

El papel suele ser una de las partidas grandes, y merece un cálculo propio. Se hace en cuatro pasos.

Primero, cuántas páginas salen de una hoja grande, contando las dos caras. Lo determinan el formato, el tamaño del pliego y la máquina; la imprenta lo sabe. Supón que de cada hoja de 70 por 100 centímetros salen 32 páginas.

Segundo, cuántas hojas por libro: 200 entre 32 son 6,25 hojas. Para 1 000 libros, 6 250 hojas netas.

Tercero, la merma. Con un 4 % sobre las hojas netas se añaden 250, en total 6 500.

Cuarto, el peso. Una hoja de 0,70 por 1,00 metros tiene 0,7 metros cuadrados. A 80 gramos por metro cuadrado pesa 56 gramos. Las 6 500 hojas pesan 364 kilos. Con un precio ficticio de 4 u. m. por kilo, el papel cuesta 1 456 u. m.

Si divides, son 1,456 u. m. por libro: 1,40 de papel que acaba dentro del libro y la parte proporcional de la merma. Este cálculo simplifica. El papel puede venderse en resmas completas o con mínimos, lo que obliga a comprar más de lo que usas, y el cuarto de hoja sobrante en cada libro supone que la máquina puede resolverlo sin desperdicio adicional. Pregunta cómo lo hará.

### La merma

**Merma** es todo lo que se consume y no llega a ser ejemplar bueno: hojas de arranque, pliegos manchados, cubiertas mal laminadas, libros mal cortados. No es descuido; es parte de cualquier proceso. Lo que sí debes evitar es contarla dos veces o ninguna.

Si la imprenta te da un precio cerrado por ejemplar entregado, su merma ya está dentro. Si compras tú el papel y lo entregas al taller, tienes que preguntar cuántas hojas de más necesita. Y declara la base del porcentaje: no es lo mismo un 4 % sobre las hojas que sobre el coste total. La merma de arranque, además, se parece más a un fijo que a un porcentaje, porque en tiradas cortas pesa mucho. Usar un 4 % único es una simplificación de este ejercicio.

### La suma del caso

Con la merma del 4 % aplicada a todas las partidas variables, por simplicidad, estas son las cifras inventadas.

| Partida variable | Por ejemplar |
| --- | --- |
| Papel interior | 1,40 |
| Impresión interior | 0,50 |
| Cubierta impresa | 0,40 |
| Laminado | 0,10 |
| Encuadernación y empaque | 0,60 |
| Subtotal | 3,00 |
| Merma del 4 % | 0,12 |
| Variable total | 3,12 |

Los fijos son 200 u. m. de preimpresión y pruebas y 400 de preparación de máquina: 600 en total.

| Concepto | 500 | 1 000 | 2 000 |
| --- | --- | --- | --- |
| Fijos | 600 | 600 | 600 |
| Variables | 1 560 | 3 120 | 6 240 |
| Flete | 100 | 160 | 240 |
| Total | 2 260 | 3 880 | 7 080 |
| Unitario | 4,52 | 3,88 | 3,54 |

![Secuencia de seis pasos para calcular el coste unitario partiendo de la especificación y terminando en la sensibilidad](../../../assets/diagramas/clases/25-19-2.svg)

El recorrido de la figura es el que acabas de hacer. Su último paso, mover supuestos, todavía falta y es el que convierte una suma en una herramienta. El flujo presupone que la especificación está cerrada; si cambia a mitad de camino, hay que volver al principio, no parchear el total.

### Leer la tabla

El unitario baja de 4,52 a 3,88 al pasar de 500 a 1 000, y a 3,54 con 2 000. Cada duplicación abarata menos que la anterior, porque los 600 fijos ya pesan poco y queda el variable, que es de 3,12. Por muchos ejemplares que imprimas en este modelo, el unitario no bajará de esa cifra más el flete por libro.

Ahora mira el **capital inmovilizado**: el dinero que sale de la caja y no vuelve hasta que se vende. Para 500 son 2 260; para 1 000, 3 880. Pasar de una a otra ahorra 0,64 por libro y exige 1 620 más.

Esos 1 620 repartidos entre los 500 libros adicionales dan 3,24 cada uno. Es el **coste marginal** de ampliar la tirada: lo que de verdad cuesta cada libro extra. Es bajo, y eso tienta. La pregunta es si esos libros extra tendrán comprador antes de que el dinero haga falta para otra cosa.

### Tres denominadores

![Comparación entre dividir el gasto por ejemplares encargados, por ejemplares útiles o por ejemplares vendidos](../../../assets/diagramas/clases/25-19-3.svg)

El mismo gasto puede dividirse por tres cantidades distintas. La primera es la que usan las imprentas. La segunda importa cuando hay defectuosos o se entrega menos de lo encargado: si de 1 000 recibes 980 útiles, el unitario sube de 3,88 a cerca de 3,96. La tercera es la que decide si el proyecto se sostiene.

Supón que la fundación distribuirá 600 ejemplares y no habrá más demanda en varios años. Con tirada de 500, cada libro distribuido cuesta 4,52 y quedan 100 personas sin atender. Con 1 000, son 3 880 entre 600, unas 6,47, y sobran 400. Con 2 000, 11,80, y sobran 1 400. La comparación de la figura no dice cuál denominador es el verdadero: cada uno responde a una pregunta. El error es usar la respuesta de una para otra.

Los ejemplares de obsequio, depósito legal donde exista, prensa o autoría también salen de la tirada y no generan ingreso. Réstalos antes de calcular lo que queda para vender.

### Análisis de sensibilidad

Un supuesto es un número que has tomado por bueno. La **sensibilidad** mide cuánto cambia el resultado cuando ese número cambia. Se mueve uno cada vez, dejando los demás quietos.

| Escenario | 500 | 1 000 | 2 000 |
| --- | --- | --- | --- |
| Base | 4,52 | 3,88 | 3,54 |
| Papel 20 % más caro | 4,81 | 4,17 | 3,83 |
| Preparación 750 en vez de 600 | 4,82 | 4,03 | 3,62 |

El papel afecta casi igual a las tres tiradas en términos de unitario, unas 0,29 más, porque es variable. La preparación golpea a la tirada corta, con 0,30 más, y apenas roza la larga, con 0,08. De aquí sale una prioridad práctica: si vas a imprimir 500, pelea la preparación; si vas a imprimir 2 000, afina el papel y la encuadernación.

Prueba también la merma. Si fuera del 8 %, el variable pasaría a 3,24 y la tirada de 1 000 costaría 4 000, a 4,00 por libro.

### Los costes que no están en la tabla

Nuestra tabla llega hasta el coste puesto en la fundación. Fuera quedan la edición, la corrección, la maquetación, el diseño de cubierta, las imágenes y permisos, los derechos de autoría, la difusión, el almacenamiento, los envíos a compradores, las devoluciones, los impuestos y el trabajo de quien coordina.

Algunos son fijos del título, como la maquetación, y no se repiten en una reimpresión. Otros son proporcionales a las ventas, como un porcentaje de derechos, y no deben repartirse sobre los libros impresos. Mezclarlos todos en un solo unitario produce un número que no sirve ni para comparar imprentas ni para fijar precios.

Tampoco deduzcas un precio de venta multiplicando el coste por un factor oído en algún sitio. El precio depende del canal, los descuentos, los impuestos, lo que el público paga por libros parecidos y los objetivos de la organización. El coste marca un límite que conviene conocer, no la respuesta.

### Cambios de especificación

Los supuestos de precio no son lo único que se mueve. También cambia el libro. El caso más frecuente es la paginación: llega un prólogo, se añade un índice o las fotografías piden más aire.

Supón que *Oficios del río* pasa de 200 a 232 páginas, un 16 % más. El papel y la impresión interior crecen en esa proporción: el papel pasa de 1,40 a 1,624 y la impresión de 0,50 a 0,58. La cubierta, el laminado y, en este ejemplo simplificado, la encuadernación no cambian. El variable sube 0,304 antes de merma y 0,316 después. Para 1 000 ejemplares son 316 u. m. más: el total llega a 4 196 y el unitario a 4,20.

La cuenta no termina ahí. Un libro más grueso necesita un lomo más ancho, así que la cubierta se vuelve a montar. Pesa más, lo que puede llevar el flete al tramo siguiente. Y si el nuevo número de páginas no encaja bien en los pliegos, habrá un parcial que el modelo proporcional no refleja. Por eso un cambio de especificación se consulta a la imprenta; la regla de tres sirve para decidir si vale la pena preguntar.

El mismo razonamiento funciona al revés. Si el presupuesto no alcanza, hay palancas que puedes mover: reducir páginas con una maqueta más compacta sin sacrificar lectura, cambiar a un formato que aproveche mejor el pliego, elegir un papel de catálogo del taller o prescindir de un acabado. Calcula cada palanca por separado y anota qué pierde el lector con ella. Un ahorro que vuelve el texto incómodo no es gratis.

### Almacenar también cuesta

Los ejemplares que no salen ocupan sitio. Aunque la fundación tenga una sala disponible, ese espacio podría usarse para otra cosa, y los libros pueden sufrir humedad, luz o golpes.

Para verlo, supón una tarifa ficticia de 40 u. m. al mes por el espacio de un tramo de hasta 500 libros. Si de una tirada de 1 000 quedan 400 guardados durante dos años, el almacén suma 960 u. m. Equivale casi a la cuarta parte de lo que costó la tirada entera. No aparece en el presupuesto de la imprenta y sí en las cuentas.

No todos pagan almacén, y no conviene inventar una cifra donde no la hay. Lo que sí conviene es escribir la línea: «almacenamiento: sin coste directo, ocupa la sala de reuniones» ya es una información útil para quien decide.

### Cuándo se paga

El total no dice en qué fechas sale el dinero. Una imprenta puede pedir un anticipo al encargar y el resto a la entrega o a cierto plazo; eso se acuerda en cada caso. La fundación, además, puede recibir los aportes que financian el libro meses después.

Añade a la hoja un calendario sencillo con tres columnas: fecha prevista, pago o ingreso y saldo. Si en algún momento el saldo queda en negativo, tienes un problema de caja aunque el proyecto se cubra al final. A veces una tirada menor con reimpresión resuelve ese problema a cambio de un gasto total algo mayor.

### Comparar lo previsto con lo real

El cálculo no muere cuando se aprueba. Al recibir las facturas, anota el gasto real junto al previsto y explica cada diferencia. Este ejemplo inventado corresponde a una tirada de 1 000.

| Concepto | Previsto | Real | Causa anotada |
| --- | --- | --- | --- |
| Preimpresión y pruebas | 200 | 260 | Segunda prueba de cubierta |
| Papel con merma | 1 456 | 1 540 | Subida entre cotización y pedido |
| Flete | 160 | 210 | Entrega en dos viajes |
| Resto | 2 064 | 2 064 | Sin cambios |
| Total | 3 880 | 4 074 | Diferencia de 194 |

Además llegaron 985 ejemplares útiles. El unitario real es 4 074 entre 985, cerca de 4,14, frente a los 3,88 previstos.

Ese cuadro no sirve para buscar culpables. Sirve para que el siguiente presupuesto incluya una segunda prueba como posibilidad, pida precio de papel con vigencia explícita y acuerde de antemano cuántas entregas habrá. Tres proyectos anotados así valen más que cualquier porcentaje genérico, porque describen cómo trabajas tú con tus proveedores.

### Una reserva para imprevistos

Algunas organizaciones añaden al presupuesto una reserva. Es legítimo si se muestra como línea propia, con su porcentaje y su motivo, y si no se confunde con la merma. Sumar un margen escondido dentro de cada partida impide saber después qué falló. No hay un porcentaje correcto para todos los casos: depende de cuánto de tu hoja está cotizado y cuánto es estimación.

### Cuando todavía no hay cotización

Al principio de un proyecto quizá solo tengas la idea. Aun así puedes calcular, siempre que no disfraces la estimación. Usa tres fuentes, en este orden: facturas propias de trabajos parecidos, con su fecha; una consulta orientativa a un taller, dejando claro que no es una oferta; y, si no hay otra cosa, un supuesto tuyo.

En el último caso trabaja con un intervalo y no con un punto. Si no sabes cuánto costará el flete, calcula con 100 y con 250 y mira si la decisión cambia. Cuando no cambia, puedes avanzar. Cuando cambia, ya sabes cuál es la primera llamada que tienes que hacer. Marca esas celdas como pendientes y sustitúyelas en cuanto llegue el dato.

### Redondeos y unidades

Calcula con todos los decimales y redondea solo al presentar. En una tirada de 2 000, medio céntimo por unidad son 10 u. m. Anota la moneda, si los importes incluyen impuestos y, cuando haya monedas distintas, el tipo de cambio usado y su fecha. Una hoja sin fecha envejece sin que nadie lo note.

### Construir la hoja

Una estructura sencilla basta. Una pestaña de especificación, otra de supuestos, otra de cálculo y otra de escenarios. Las celdas de supuestos se escriben una sola vez y las fórmulas las referencian; nunca escribas 3,12 a mano dentro de una fórmula. Marca con un color las celdas que se pueden cambiar. Y añade una fila de control: el total dividido por el unitario debe devolver la cantidad.

## Ejemplo guiado

El caso es inventado. La directora de la fundación pide a Domitila una recomendación entre 500, 1 000 y 2 000.

**Paso 1. Demanda.** Domitila revisa lo ocurrido con publicaciones anteriores de la fundación y consulta a las bibliotecas asociadas. Anota 250 ejemplares comprometidos, una expectativa de 350 más en dos años y 50 destinados a autores, archivo y prensa. Total probable: 650.

**Paso 2. Cálculo base.** Usa la tabla: 2 260, 3 880 y 7 080.

**Paso 3. Ajuste de la primera opción.** Con 500 no llega a los 650. Calcula una reimpresión de 250 dentro de un año: preparación de máquina de nuevo, 400; variables, 250 por 3,12, que son 780; flete supuesto de 80. Total 1 260. No repite la preimpresión porque el archivo no cambia. La suma de ambas tandas es 3 520 por 750 ejemplares.

**Paso 4. Comparación.** La tirada única de 1 000 cuesta 3 880 y produce 1 000. El plan de 500 más 250 cuesta 3 520 y produce 750, suficiente para la demanda probable. Ahorra 360 y deja 100 de margen en lugar de 350.

**Paso 5. Otra alternativa.** Pide también a la imprenta una cifra para 700 en una sola tanda. Con el modelo lineal sería 600 más 2 184 más un flete supuesto de 130: 2 914. Es la opción más económica para 650, con solo 50 de margen. Domitila señala que el flete de 130 es una suposición y que la cotización debe confirmarlo.

**Paso 6. Riesgo de quedarse corto.** Si la demanda llega a 900, el plan de 700 exige reimprimir 200: 400 más 624 más 80, es decir, 1 104. El total sería 4 018, algo más que los 3 880 de imprimir 1 000 de una vez.

**Paso 7. Texto de la recomendación.** Primera versión: «Cada libro cuesta 3,88». Versión revisada:

«Recomiendo encargar 700 ejemplares. Con supuestos ficticios fechados el día del cálculo, el coste puesto en la sede sería de 2 914 u. m., unas 4,16 por ejemplar. No incluye edición, diseño, derechos, difusión ni envíos posteriores. Cubre la demanda probable de 650. Si la demanda llegara a 900, habría que reimprimir y el gasto total superaría en unas 138 u. m. al de una tirada única de 1 000. Antes de aprobar hay que confirmar el precio para 700 y el flete».

La versión revisada tiene un unitario peor que la primera y es mucho más útil. Dice qué se paga, qué no, por qué esa cantidad y cuánto costaría equivocarse hacia arriba.

**Paso 8. Un contraejemplo.** Una colega propone 2 000 porque «a 3,54 es la mejor oferta». Esa frase compara unitarios e ignora que la tirada exige 4 166 u. m. más que la de 700 para fabricar 1 300 libros sin destino conocido. No es una oferta mejor para este proyecto, aunque lo sería para uno con 2 000 lectores previstos.

### Quién revisa la hoja

Antes de entregar la cifra, pide a otra persona que la recorra con una sola instrucción: «intenta encontrar un gasto que no esté». Quien no hizo el cálculo suele preguntar por lo que el autor da por sabido: quién descarga las cajas, si el envío llega hasta el piso o solo hasta la puerta, si la prueba impresa se cobra aparte o qué pasa con los ejemplares que llegan dañados.

Después haz tú una comprobación rápida de coherencia. El unitario de la tirada grande debe ser menor que el de la pequeña, salvo que un escalón lo explique. Ningún unitario puede quedar por debajo del variable. Y la diferencia entre dos totales, dividida por los ejemplares de diferencia, debe parecerse al variable más la parte de flete. Si una de las tres falla, hay una fórmula mal referida o un supuesto que cambiaste sin querer.

### Segundo caso: dos cifras que no coinciden

También es ficticio. El tesorero de la fundación afirma que cada libro costará 3,88 y la diseñadora dice que costará 6,45. Los dos tienen la hoja delante y ambos sumaron bien.

El tesorero tomó el total puesto en la sede, 3 880, y lo dividió entre 1 000. La diseñadora sumó a ese total 2 000 u. m. de edición, maquetación y diseño, obtuvo 5 880, y lo dividió entre 912 ejemplares: los 1 000 menos 88 reservados para obsequio y archivo. El resultado es 6,45.

Domitila no elige un ganador. Reescribe las dos líneas: «fabricación y flete por ejemplar impreso: 3,88» y «coste del libro listo por ejemplar disponible para distribuir: 6,45». La primera sirve para comparar imprentas. La segunda, para hablar de cuánto hay que recuperar o subvencionar. La discusión, que parecía sobre números, era sobre el alcance y el denominador.

Observa además que la segunda cifra cambiará mucho con una reimpresión, porque edición y diseño ya estarán pagados. Conviene presentarlos por separado y decir a qué tirada se cargan. Cargar todo a la primera es prudente; repartirlo entre tiradas futuras supone que habrá tiradas futuras, y eso es otro supuesto que debe quedar escrito.

## Práctica

**Materiales:** hoja de cálculo, un libro de referencia para tomar la especificación y, si los tienes, presupuestos reales fechados.

**Tiempo orientativo:** dos horas y media.

1. **Especificación (20 minutos).** Completa todos los campos en una pestaña llamada especificación.
2. **Partidas (25 minutos).** Lista cada gasto con unidad, importe y origen.
3. **Papel (25 minutos).** Calcula hojas, merma y kilos. Anota cuántas páginas por hoja y quién te dio el dato.
4. **Tres escenarios (30 minutos).** Total, unitario, capital y coste marginal.
5. **Sensibilidad (25 minutos).** Mueve tres supuestos, uno cada vez.
6. **Demanda (15 minutos).** Calcula el coste por ejemplar distribuido en cada tirada.
7. **Nota de decisión (10 minutos).** Diez líneas con recomendación, exclusiones y pendientes.

**Entregables:** `costos-produccion.xlsx` y `nota-tirada.md`. Pide a otra persona que cambie el precio del papel. Si tiene que tocar más de una celda, revisa la hoja.

## Ejercicios

**1. Clasificar partidas.** Clasifica como fijo, variable o escalonado: prueba de color, pegado de tapa, transporte en palés, planchas, laminado, alquiler de bodega. *Aceptación:* cada una con su razón. *Pista:* pregunta qué ocurre al imprimir un ejemplar más.

**2. Unitario.** Fijos 300, variable 2,50, flete 75. Calcula para 250 y 750. *Aceptación:* operación visible. *Solución:* para 250, 300 más 625 más 75 da 1 000, es decir 4,00; para 750, con el mismo flete supuesto, 2 250, es decir 3,00.

**3. Papel.** Un libro de 160 páginas, 32 por hoja, 600 ejemplares y 5 % de merma. *Aceptación:* hojas totales. *Solución:* 5 hojas por libro, 3 000 netas, 3 150 con merma.

**4. Coste marginal.** Una tirada de 800 cuesta 3 200 y una de 1 200 cuesta 4 200. *Aceptación:* cifra e interpretación. *Solución:* 1 000 entre 400 son 2,50 por libro adicional, frente a unitarios de 4,00 y 3,50.

**5. Ejemplares útiles.** Pagas 2 910 y recibes 970 útiles de 1 000. *Aceptación:* unitario y acción. *Pista:* divide por los útiles y revisa qué dice el acuerdo sobre faltantes.

**6. Auditoría de una cifra.** Alguien afirma que un libro «cuesta 2 u. m.». Escribe cinco preguntas. *Aceptación:* cubren alcance, cantidad, fecha, especificación y exclusiones.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| El total real supera el previsto | Faltan flete, pruebas o empaque | Usar una lista fija de partidas y marcar las que no aplican |
| La merma aparece dos veces | La cotización ya la incluía | Preguntar qué abarca cada precio |
| Se elige la tirada mayor | Solo se miró el unitario | Comparar capital y coste por distribuido |
| Los escenarios no cambian bien | Números escritos dentro de fórmulas | Referenciar celdas de supuestos |
| Dos cifras no coinciden | Alcances distintos | Rotular qué incluye cada una |
| El presupuesto caducó | No se anotó fecha ni vigencia | Registrar ambas y pedir confirmación |
| El lomo no corresponde | Se cambió el papel para abaratar | Recalcular grosor y rehacer la cubierta |

El error de alcance es el más dañino porque es invisible: la suma está bien hecha y aun así engaña. El antídoto es una frase obligatoria debajo de cada total: «incluye… no incluye…». El de elegir por unitario es el más caro, y se evita poniendo junto a cada unitario el dinero total que hay que adelantar.

## Autoevaluación

1. ¿Por qué baja el unitario al aumentar la tirada?

<details><summary>Respuesta</summary>

Porque los costes fijos se reparten entre más ejemplares. El variable por unidad se mantiene en este modelo.

</details>

2. ¿Qué diferencia hay entre unitario y marginal?

<details><summary>Respuesta</summary>

El unitario es el total entre la cantidad. El marginal es el gasto adicional entre los ejemplares adicionales al comparar dos tiradas.

</details>

3. ¿Qué es un coste escalonado?

<details><summary>Respuesta</summary>

Uno que se mantiene dentro de un tramo y salta al superarlo, como el transporte o el espacio de almacén.

</details>

4. ¿Por qué declarar la base de la merma?

<details><summary>Respuesta</summary>

Porque el mismo porcentaje aplicado a hojas, a variables o al total da importes distintos, y puede duplicarse si la imprenta ya lo incluyó.

</details>

5. ¿Sirve el unitario de fabricación para fijar el precio de venta?

<details><summary>Respuesta</summary>

Es un dato necesario pero insuficiente: faltan costes editoriales, descuentos, impuestos, mercado y objetivos.

</details>

6. ¿Qué enseña el análisis de sensibilidad?

<details><summary>Respuesta</summary>

Qué supuestos mueven más el resultado en cada tirada y, por tanto, cuáles conviene confirmar o negociar primero.

</details>

7. ¿Cuándo una tirada con peor unitario es mejor decisión?

<details><summary>Respuesta</summary>

Cuando la mayor no tendría compradores suficientes y la menor cubre la demanda con menos dinero inmovilizado.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Partida | Cost item | Línea de gasto identificada dentro de un presupuesto |
| Coste fijo | Fixed cost | Gasto que no varía con la tirada |
| Coste variable | Variable cost | Gasto que crece con cada ejemplar |
| Coste escalonado | Step cost | Gasto que cambia por tramos |
| Coste unitario | Unit cost | Gasto total dividido por una cantidad declarada |
| Coste marginal | Marginal cost | Gasto adicional por cada ejemplar añadido |
| Merma | Waste | Material y piezas consumidos que no llegan a ser producto útil |
| Capital inmovilizado | Tied-up capital | Dinero gastado que aún no se ha recuperado |
| Sensibilidad | Sensitivity analysis | Estudio de cómo cambia un resultado al variar un supuesto |

## Evidencia y criterio de aceptación

**Artefacto:** hoja de cálculo con desglose de costos y tres escenarios de tirada con supuestos.

**Lista de verificación:**

- La especificación está completa.
- Cada partida tiene unidad, origen y fecha o la marca de supuesto.
- Fijos, variables y escalonados están separados.
- Hay total y unitario para tres tiradas.
- Se declara qué incluye y qué excluye el total.
- Se prueban al menos tres cambios de supuestos.
- Las fórmulas referencian celdas editables.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Un unitario sin desglose, cantidad o alcance |
| Suficiente | Tres escenarios correctos con supuestos visibles |
| Sólido | Añade sensibilidad, coste marginal, demanda y una nota que dice cuándo revisar |

## Límites

No es un curso de contabilidad de costes ni de finanzas. No trata amortizaciones, reparto de gastos generales, valoración de inventarios ni fiscalidad, que dependen de normas y de la organización; para eso consulta a quien lleve las cuentas. No es asesoría financiera ni legal.

El modelo supone que el variable es constante, que la merma es proporcional y que hay un solo envío. En la realidad hay tramos, mínimos de compra y cambios de máquina. Las tarifas y condiciones de imprentas, papeleras, transportes y plataformas cambian; ninguna se consultó para esta clase, así que revisa las tuyas y anota la fecha.

Una inteligencia artificial puede ayudarte a escribir fórmulas, pero comprueba a mano un escenario completo y declara el uso. No aceptes de ella precios ni porcentajes de merma como si fueran datos.

En lo ético, no ocultes exclusiones para que un proyecto parezca viable ni presentes estimaciones como cotizaciones. En accesibilidad, presupuesta desde el principio las variantes previstas, como una edición en letra grande o los archivos accesibles, para que no dependan de lo que sobre. En derechos, incluye los permisos y las remuneraciones acordadas en la capa de coste que corresponda.

### Preguntas frecuentes

**¿Incluyo mi propio trabajo?** Depende de la pregunta. Para comparar imprentas, no. Para saber si el proyecto es viable, omitirlo da una imagen falsa: anótalo aunque no se pague aparte.

**¿Cuántos decimales uso?** Todos en el cálculo y dos al presentar, salvo que la moneda pida otra cosa.

## Fuentes

- Thomas Woll, *Publishing for Profit*, Chicago Review Press. Qué respalda: uso de costes y escenarios en decisiones de una editorial (ficha confirmada: https://lccn.loc.gov/2003270597; consultada el 2026-12-25; contenido no consultado).
- Giles Clark y Angus Phillips, *Inside Book Publishing*, Routledge. Qué respalda: relación entre producción, tirada y economía del libro (ficha confirmada: https://lccn.loc.gov/2013047921; consultada el 2026-12-25; contenido no consultado).
- Adrian Bullock, *Book Production*, Routledge. Qué respalda: partidas de fabricación y estimación de costes (ficha confirmada: https://lccn.loc.gov/2011050219; consultada el 2026-12-25; contenido no consultado).
- Kaj Johansson, Peter Lundberg y Robert Ryberg, *A Guide to Graphic Print Production*, Wiley. Qué respalda: procesos que originan cada partida (ficha confirmada: https://lccn.loc.gov/2013474412; consultada el 2026-12-25; contenido no consultado).
- ISO 216, formatos de papel de escritura e impresos, series A y B. Qué respalda: existencia de tamaños normalizados de hoja final (ficha confirmada: https://committee.iso.org/standard/36631.html; consultada el 2026-12-25; contenido no consultado; las fichas respaldan la atribución general).

## Conexiones y siguiente paso

Esta clase reúne Papel: tipos, gramaje y volumen, Formatos y tamaños de libro, Acabados y Offset, digital y tirada corta. Se continúa en La editorial como empresa, donde el coste de fabricación convive con el resto de gastos e ingresos.

Tu hoja contiene supuestos que necesitan confirmación. La siguiente clase, Cotización y trato con imprentas, enseña a convertirlos en precios reales: cómo pedirlos, compararlos sobre la misma base y negociar sin perder calidad.

---

<div align="center">

**[← Clase 25.18](../../25/18/README.md) · [📘 Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 25.20 →](../../25/20/README.md)**

[⏮ Bloque 24](../../../partes/24-software-y-produccion-editorial.md) · [Bloque 26 ⏭](../../../partes/26-digital-publishing-epub-y-accesibilidad.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
