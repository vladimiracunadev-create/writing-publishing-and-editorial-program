<div align="center">

# 📗 Clase 40.01 — Cadena del libro: autor a lector

**Bloque 40 · Cadena de suministro, distribución y ventas · clase 1 de 16**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 39.22 (otro bloque)](../../39/22/README.md) · [📘 Bloque 40](../../../partes/40-cadena-de-suministro-distribucion-y-ventas.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 40.02 →](../../40/02/README.md)**

[⏮ Bloque 39](../../../partes/39-direccion-y-gerencia-editorial.md) · [Bloque 41 ⏭](../../../partes/41-marketing-del-libro-y-comunidad.md)

</div>

---

**Roles que más usan esta parte:** [Gerente comercial y de ventas](../../../roles/gerente-comercial-ventas.md) · [Especialista en preprensa y producción gráfica](../../../roles/especialista-preprensa.md) · [Analista de datos editoriales](../../../roles/analista-datos-editoriales.md) · [Librero/a](../../../roles/librero.md) · [Organizador/a de ferias y festivales](../../../roles/organizador-ferias-festivales.md)

## Antes de empezar

Llegas a este bloque con tres cosas aprendidas. De Autopublicación y plataformas online traes la idea de que publicar es una serie de decisiones y no un solo clic. De Propiedad intelectual y derechos, que antes de vender conviene saber quién puede autorizar qué, en qué territorio y por cuánto tiempo. De La editorial como empresa, que cada título es una pequeña inversión con costos, ingresos y un momento de caja que puede llegar mucho después del gasto.

Ahora el libro ya existe, o está a punto de existir. La pregunta cambia: ¿por qué camino llega a una persona que quiera leerlo? Esta clase dibuja ese camino completo. Las clases que siguen se detendrán en cada tramo, de modo que aquí importa ver el conjunto y entender cómo se conectan las piezas.

El caso conductor será inventado y nos acompañará durante todo el bloque. La editorial Faro Chico, un sello pequeño de tres personas, va a publicar *Huertos en poco espacio*, de la autora Elisa Mardones. Es un libro práctico de 160 páginas en rústica, de tamaño medio, con un peso aproximado de 260 gramos. La editorial planea una primera tirada de 1.000 ejemplares y un precio al público de 15.000 unidades monetarias. Usaremos «u.m.» para que ninguna cifra se confunda con un precio de mercado real: son números de ejercicio.

Vas a producir un archivo llamado `cadena-del-titulo.md` con un diagrama propio de la cadena de un título, que muestre los actores, el recorrido de los ejemplares, el recorrido del dinero y quién carga con cada riesgo. Puedes usar el título ficticio del caso o uno tuyo, real o simulado. Ese diagrama será la base sobre la que colgarás las condiciones, los costos y los datos de las clases siguientes.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Nombrar los actores habituales de la cadena del libro y decir qué función cumple cada uno, sin confundir función con nombre de empresa.
2. Dibujar por separado el recorrido de los ejemplares, del dinero y de la información de un título.
3. Calcular, a partir de un precio al público y unos descuentos supuestos, cuánto recibe cada eslabón.
4. Identificar quién soporta el costo de un ejemplar que no se vende y en qué momento lo descubre.
5. Reconocer las variantes de la cadena: venta directa, impresión bajo demanda, bibliotecas y libro digital.
6. Argumentar qué eslabones convendría acortar o conservar para un título concreto, y qué trabajo habría que asumir a cambio.

El último resultado es el más importante. Cualquiera puede recitar una lista de actores; lo valioso es poder decir qué pasaría si uno de ellos desapareciera y quién tendría que hacer su trabajo.

## Por qué importa

Imagina que Elisa Mardones pregunta a la editorial: «Si el libro cuesta 15.000 y a mí me pagan el diez por ciento, ¿quién se queda con lo demás?». La respuesta espontánea suele ser «la editorial», y casi siempre es falsa. Entre el precio que paga el lector y lo que queda en la cuenta del editor hay descuentos, comisiones, impresión, transporte, devoluciones e impuestos. Quien no ve ese reparto toma decisiones a ciegas: fija un precio que no cubre los costos, promete una tirada que no puede financiar o rechaza a un distribuidor cuyo trabajo tendrá que hacer con sus propias manos.

El problema también es del lector. Un libro puede estar impreso, bien editado y perfectamente guardado en una bodega sin que nadie pueda encontrarlo. La existencia física no es disponibilidad. Para que alguien lo compre tiene que aparecer en algún lugar donde esa persona busque, con datos correctos y con alguien dispuesto a entregarlo.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Actores | Cada uno asume una función concreta | Permite saber a quién pedir qué y quién responde si falla |
| Flujo de libros | Los ejemplares avanzan y a veces regresan | Determina costos de transporte, plazos y daños |
| Flujo de dinero | El precio se reparte con descuentos y plazos | Decide el margen y cuándo se puede pagar a la imprenta |
| Flujo de información | Metadatos, pedidos y reportes circulan | Sin datos correctos el libro no se encuentra ni se cobra |
| Riesgo | Alguien paga el ejemplar no vendido | Explica por qué los porcentajes no son iguales |

## La idea, paso a paso

### Qué es una cadena del libro

Llamamos **cadena del libro** al conjunto de personas y organizaciones que hacen posible que una obra pase de la cabeza de quien la escribe a las manos, la pantalla o los oídos de quien la recibe. La palabra «cadena» sugiere una fila ordenada en la que cada uno entrega algo al siguiente. Es una buena primera imagen, y también una simplificación: en la práctica hay atajos, ramas, retornos y actores que cumplen dos funciones a la vez.

Conviene por eso pensar en **funciones** antes que en empresas. Alguien tiene que crear, alguien que seleccionar e invertir, alguien que dar forma, alguien que fabricar o alojar el archivo, alguien que guardar, alguien que ofrecer, alguien que cobrar y alguien que atender al comprador. Una sola persona autopublicada puede hacer casi todas. Un grupo editorial grande puede tener departamentos o empresas propias para varias. La función no desaparece porque cambie quién la ejecuta: si eliminas al distribuidor, la tarea de cobrar a veinte librerías sigue ahí y ahora es tuya.

Esta distinción entre función y actor es la herramienta principal de la clase. Cuando evalúes una oferta que promete «sin intermediarios», pregunta qué funciones quedan cubiertas, por quién y a qué precio.

### El autor y quien lo representa

La cadena empieza con una obra y con una persona que, en principio, tiene derechos sobre ella. El **autor** puede negociar directamente con la editorial o hacerlo a través de un **agente literario**, que representa sus intereses, ofrece la obra a editoriales, revisa contratos y suele cobrar un porcentaje de lo que el autor recibe. No todos los libros ni todos los mercados usan agente; en libros prácticos de un sello pequeño, como el de nuestro caso, lo habitual puede ser el trato directo.

Lo que la editorial recibe del autor no es el manuscrito como objeto, sino una autorización para explotarlo en condiciones determinadas: formatos, territorios, idiomas, plazo. Esa autorización limita todo lo que viene después. Si el contrato de Elisa solo permite la edición impresa en castellano para su país, Faro Chico no puede enviar un archivo digital a una tienda internacional ni vender ejemplares a un distribuidor extranjero sin comprobar antes el alcance. Qué derechos se presumen cedidos y cuáles no depende de la ley aplicable; esto no es asesoría legal.

**Contraejemplo.** Una editorial prepara un envío a una feria en otro país con la intención de vender allí ejemplares, y descubre tarde que los derechos para ese territorio se habían cedido antes a otra casa. Los libros eran legítimos en origen y problemáticos en destino. La cadena no empieza en la imprenta: empieza en el permiso.

### La editorial: invertir y responder

La **editorial** selecciona la obra, financia su preparación, coordina edición, diseño y fabricación, fija normalmente el precio al público donde la ley lo permite o lo exige, y decide por qué canales saldrá. Su rasgo distintivo no es corregir ni maquetar, tareas que puede contratar fuera. Es **asumir el riesgo** de haber gastado antes de saber si habrá compradores.

En nuestro caso, supongamos que Faro Chico gasta 1.500.000 u.m. en edición, corrección, diseño e ilustraciones y 3.000.000 u.m. en imprimir 1.000 ejemplares. Son 4.500.000 u.m. comprometidas antes de vender el primero. El dinero volverá poco a poco, y una parte quizá no vuelva. De aquí salen muchas decisiones prudentes que a un autor le pueden parecer tímidas: tiradas pequeñas, reimpresiones escalonadas, preventas.

La editorial también responde por el objeto. Si hay un error grave, un problema de derechos o una partida mal encuadernada, las consecuencias la alcanzan, aunque luego reclame al proveedor. Y es quien mantiene vivo el registro del título: su identificador, su ficha, su disponibilidad.

### La imprenta y los archivos

La **imprenta** fabrica ejemplares a partir de los archivos que recibe. No suele decidir nada sobre la venta, pero condiciona mucho: el plazo de fabricación, la cantidad mínima, el costo por unidad según la tirada y el lugar de entrega. Una tirada mayor suele abaratar cada ejemplar y encarecer el total, además de ocupar más espacio. La **impresión bajo demanda** rompe parcialmente esta lógica, porque fabrica un ejemplar cuando hay un pedido, con un costo unitario más alto y sin inventario grande.

En el libro digital no hay imprenta, pero sí hay un equivalente: alguien convierte, valida y aloja el archivo. La función de producir una copia utilizable permanece, aunque el costo de cada copia adicional sea muy pequeño.

### El distribuidor y el mayorista

El **distribuidor** se ocupa de que los libros estén disponibles para los puntos de venta. Recibe los ejemplares, los almacena, los presenta a las librerías, toma pedidos, factura, envía, cobra y gestiona las devoluciones. A cambio retiene una parte del precio. El **mayorista** compra o mantiene existencias de muchas editoriales y sirve pedidos a quien los haga, normalmente sin el trabajo comercial de presentar cada novedad. La frontera varía entre países y empresas; lo prudente es preguntar qué hace exactamente cada proveedor y no fiarse del nombre.

¿Por qué existe este eslabón? Porque sin él cada editorial tendría que abrir una cuenta, enviar paquetes y perseguir cobros con cada librería. Veinte librerías y diez editoriales pequeñas producen doscientas relaciones posibles; con un distribuidor común, cada parte necesita una sola. El intermediario reduce la cantidad de tratos, y por esa razón puede abaratar el sistema incluso cobrando por su trabajo. La clase Distribuidores y mayoristas analiza cuándo ese cobro compensa.

### Librerías, cadenas y plataformas

El **punto de venta** es donde el libro se encuentra con quien compra. Puede ser una librería independiente, una cadena, una sección de una gran superficie, una tienda en línea generalista o una especializada. Exhibe, recomienda, procesa el pago y entrega. Retiene un **descuento** sobre el precio al público, que es la diferencia entre lo que cobra al lector y lo que paga al proveedor.

No son intercambiables. Una librería de barrio puede leer el libro, hablar de él y recomendarlo a quien pregunta por jardinería. Una tienda en línea puede ofrecerlo a cualquier hora y a cualquier distancia, y lo mostrará según sus datos y sus reglas. Que el título esté «en todas partes» no significa que alguien lo vea en alguna. Las clases Librerías: independientes, cadenas y online y Comercio electrónico y marketplace desarrollan esa diferencia.

### Las bibliotecas y otros caminos al lector

No todo lector compra. Las **bibliotecas** adquieren libros para prestarlos, y con ello amplían el acceso. Para la editorial son un cliente, a veces mediante compras directas, a veces a través de proveedores o de programas públicos. En digital, el préstamo suele regirse por licencias con condiciones propias.

Existen además otros intermediarios: escuelas que piden lecturas, instituciones que compran ejemplares para un programa, clubes y suscripciones, ferias, museos o tiendas especializadas que venden unos pocos títulos afines. Y existen caminos que no pasan por una venta, como el préstamo entre amigos o el mercado de segunda mano, que mueven lectura sin generar un nuevo ingreso editorial.

![Secuencia de seis eslabones que recorre un libro impreso: autor, editorial, imprenta, distribuidor, librería y lector](../../../assets/diagramas/clases/40-01-1.svg)

La figura presenta el recorrido más conocido del libro impreso, de izquierda a derecha en el tiempo. Sirve para recordar qué funciones se encadenan y para situar cualquier problema: un atraso, un cobro que no llega, un dato mal escrito. Deja de valer si la tomas como el único camino. En la venta directa desaparecen el distribuidor y la librería; en la impresión bajo demanda, imprenta y distribuidor pueden fundirse; y en las devoluciones los libros viajan en sentido contrario.

### Tres flujos distintos

Cuando alguien dice «el libro va a las librerías», mezcla tres movimientos que conviene separar.

El **flujo de ejemplares** es físico: de la imprenta a la bodega, de la bodega a la tienda, de la tienda al lector. Tiene peso, volumen, plazos, daños y un camino de vuelta cuando hay devoluciones.

El **flujo de dinero** corre en sentido contrario y con otro ritmo. El lector paga hoy; la librería quizá liquide al distribuidor al cabo de semanas o meses; el distribuidor paga a la editorial según su propio calendario; la editorial liquida al autor en las fechas del contrato. La imprenta, en cambio, suele pedir su pago mucho antes. Ese desfase es una de las causas frecuentes de que un título que se vende bien genere problemas de caja.

El **flujo de información** va en ambas direcciones. Hacia el mercado circulan los **metadatos**: título, autora, identificador, precio, materia, descripción, fecha, disponibilidad. De vuelta llegan pedidos, ventas, devoluciones y consultas. Si la ficha dice que el libro tiene otra cantidad de páginas o figura como no disponible, la información falla aunque los ejemplares estén en la estantería.

![Tres columnas que comparan el flujo de libros, el flujo de dinero y el flujo de información por la misma cadena](../../../assets/diagramas/clases/40-01-2.svg)

La comparación muestra que los tres flujos usan la misma cadena y no el mismo calendario. La conclusión práctica es que hay que controlar cada uno con su propio registro. La separación es analítica: en la vida real un solo documento, como una liquidación, mezcla ejemplares, dinero e información, y por eso hay que leerlo con cuidado.

### Cómo se reparte el precio

Aquí está el corazón del asunto. Partamos del precio al público de 15.000 u.m. y supongamos, solo para el ejercicio, que no hay impuestos incluidos, que la librería trabaja con un descuento del 40 % sobre ese precio y que el distribuidor cobra un 18 % del precio al público por su servicio. Estas cifras son hipótesis para aprender a calcular. Las condiciones reales varían según país, acuerdo y época, y hay que verificarlas.

La librería retiene 6.000 u.m. El distribuidor, 2.700. A la editorial le llegan 6.300 por ejemplar vendido. De ahí salen la impresión, que en nuestro caso cuesta 3.000 por ejemplar fabricado, y las regalías de la autora. Si el contrato de Elisa fija un 10 % del precio al público, son 1.500 u.m. Quedan 1.800 u.m. por ejemplar vendido para recuperar los gastos de edición, pagar la estructura y obtener algún excedente.

Hay un detalle decisivo. La impresión se paga por los 1.000 ejemplares fabricados, mientras que los 6.300 llegan solo por los vendidos. Si se venden 600, ingresan 3.780.000 u.m.; las regalías son 900.000; la impresión ya costó 3.000.000 y la edición 1.500.000. El resultado es una pérdida de 1.620.000 u.m. Si se venden los 1.000, ingresan 6.300.000, las regalías son 1.500.000 y queda un excedente de 300.000. Con la misma cadena y el mismo precio, el resultado cambia de signo según cuántos libros encuentran lector.

Haz la prueba con los impuestos: si el precio incluyera un impuesto a las ventas, habría que quitarlo antes de repartir. El tratamiento tributario del libro difiere entre países; consulta la norma vigente o a un profesional contable.

### El riesgo del ejemplar no vendido

Un porcentaje no se entiende sin saber qué riesgo compra. Cuando la librería recibe libros en **consignación**, paga solo lo vendido y puede devolver el resto: el riesgo del inventario queda en quien los entregó. Cuando compra en **firme** y sin derecho a devolución, el riesgo pasa a la librería, que a cambio suele pedir mejor descuento. Entre ambos extremos hay fórmulas intermedias que se ven en Consignación, devolución y descuentos.

El riesgo no solo es económico en el momento. Un ejemplar devuelto puede llegar dañado, haber ocupado meses un estante y haber costado dos transportes. Además se descubre tarde: la editorial puede creer durante un trimestre que colocó 500 libros y enterarse después de que 200 vuelven. **Colocar no es vender**. Este es probablemente el error más costoso de quien empieza.

![Cuatro cuadrantes que cruzan el trabajo que realiza un eslabón con el riesgo económico que asume por un ejemplar no vendido](../../../assets/diagramas/clases/40-01-3.svg)

El cuadro cruza trabajo y riesgo para explicar por qué dos actores que reciben porcentajes parecidos pueden estar en situaciones muy distintas. Sostiene que antes de juzgar un margen hay que preguntar qué se hace por él y qué se pierde si el libro no sale. No es una clasificación fija: el mismo distribuidor pasa a arriesgar mucho si compra en firme, y la misma editorial arriesga poco si imprime solo lo ya pedido.

### Dónde se rompe la cadena

Las fallas rara vez están en un actor aislado; suelen aparecer en las entregas entre uno y otro. La imprenta entrega en una dirección distinta de la que esperaba el distribuidor. La editorial anuncia una fecha de venta antes de que los ejemplares estén recibidos y registrados. La tienda tiene la ficha antigua con otro precio. La librería pide por un identificador que corresponde a una edición agotada. La liquidación llega con un formato que nadie concilia.

Para cada entrega conviene preguntar cuatro cosas: qué se entrega, con qué dato se identifica, quién confirma la recepción y qué pasa si no llega. Quien documenta esas cuatro respuestas tiene ya un sistema rudimentario de control, que las clases de logística, stock y datos irán afinando.

El identificador merece una mención. El **ISBN** distingue una edición y un formato determinados de un libro; en el producto impreso suele aparecer además como código de barras de trece dígitos. La rústica, la tapa dura y el libro electrónico se tratan como productos distintos. Si la cadena comparte un identificador correcto, un pedido hecho en una ciudad y un reporte recibido meses después hablan del mismo objeto.

### Cadenas cortas, cadenas largas

No hay una cadena óptima. Una **cadena larga** con distribuidor y librerías da alcance y servicios, a cambio de margen y control. Una **cadena corta**, como la venta desde la web propia o en presentaciones, deja más dinero por ejemplar y relación directa con el lector, pero obliga a cobrar, embalar, enviar, responder reclamos y atraer visitas. La comparación justa no es entre porcentajes, sino entre lo que queda después de pagar, con dinero o con horas, todas las funciones.

Supongamos que Faro Chico vende un ejemplar en su web a 15.000 u.m. y paga 500 de comisión de cobro y 700 de embalaje y preparación, con el envío cobrado aparte. Recibe 13.800 en lugar de 6.300. Parece irresistible hasta que se pregunta cuántos ejemplares puede vender así, cuántas horas cuesta cada pedido y qué pasa con las librerías si la editorial compite con ellas con promociones. Una estrategia razonable suele combinar varios caminos y decidir cuál sirve para qué.

El libro digital acorta la parte física y añade otros eslabones: agregadores que envían el archivo a muchas tiendas, plataformas que fijan sus condiciones y bibliotecas con licencias. No desaparece la cadena; cambia su forma. Los **agregadores** cumplen en digital una función parecida a la del distribuidor.

### La cadena como mapa de dependencias

Cada flecha del diagrama es una dependencia y, por tanto, algo que se negocia. Con el autor se negocian derechos y regalías. Con la imprenta, precio, plazo y lugar de entrega. Con el distribuidor, territorio, exclusividad, porcentaje, liquidaciones y devoluciones. Con la librería, descuento, modalidad y visibilidad. Con el lector no se negocia un contrato, pero sí se cumple o se incumple una promesa sobre lo que recibirá y cuándo.

Este mapa también ayuda a repartir la responsabilidad ambiental y social: cada envío, devolución o ejemplar destruido ocurre en algún tramo concreto y lo decide alguien. La clase Trazabilidad y sostenibilidad logística retoma ese punto.

### Cómo se construye el diagrama

Empieza por el final. Escribe quién es tu lector probable y dónde buscaría un libro como el tuyo: una librería de barrio, un vivero, una biblioteca, una búsqueda en internet. Desde cada uno de esos lugares retrocede preguntando quién le entrega el libro, hasta llegar a la imprenta o al archivo. Dibujar hacia atrás evita un vicio común, que es diseñar la cadena que resulta cómoda para producir y descubrir después que no llega a donde está el público.

Después añade los flujos de dinero con sus plazos y, por último, marca en cada eslabón quién asume el ejemplar no vendido. Si no sabes una cifra o un plazo, escribe «supuesto» o «por verificar». Un diagrama con huecos declarados es más útil que uno completo e inventado.

## Ejemplo guiado

### Caso 1: la cadena de Huertos en poco espacio

Todos los datos y personas de este caso son ficticios.

**Paso 1. El lector.** Faro Chico describe a su lector: alguien que vive en un departamento, quiere cultivar en el balcón y compra ocasionalmente libros prácticos. Puede encontrar el título en una librería, en una tienda de jardinería, en una biblioteca o buscando en línea.

**Paso 2. Los caminos.** La editorial anota cuatro: distribuidor a librerías; venta directa en la web propia; venta en consignación en tres viveros, gestionada por la propia editorial; y compra por bibliotecas a través de un proveedor.

**Paso 3. Reparto de la tirada.** De 1.000 ejemplares, asigna como plan 600 al distribuidor, 100 a viveros, 150 a venta directa y eventos, 100 como reserva y 50 para autora, prensa, depósito y promoción. Esta asignación es una hipótesis que habrá que revisar con ventas.

**Paso 4. Dinero por camino.** Con las condiciones supuestas, un ejemplar por distribuidor deja 6.300 u.m.; uno en vivero, con un descuento del 35 %, deja 9.750 antes del costo de llevarlo; uno directo, 13.800.

**Paso 5. Riesgo y plazo.** En el camino del distribuidor, la editorial conserva el riesgo de devolución y cobra meses después. En viveros, lo conserva y además debe contar existencias en persona. En venta directa, no hay devolución del canal, pero sí reclamos de compradores y ejemplares sin vender en casa.

**Paso 6. El diagrama en texto.** La primera versión queda así.

> Autora → Faro Chico (contrato: impreso, castellano, territorio nacional; verificar)
> Faro Chico → imprenta (1.000 ejemplares, pago anticipado parcial)
> Imprenta → bodega del distribuidor (600) y oficina de Faro Chico (400)
> Distribuidor → librerías → lector (dinero regresa: lector, librería, distribuidor, editorial)
> Oficina → viveros → lector (liquidación mensual; verificar con cada vivero)
> Oficina → web propia → lector (cobro inmediato menos comisión)
> Proveedor bibliotecario → bibliotecas → lectores (préstamo)

**Lo que revela.** La editorial pensaba que su canal principal era la librería. El diagrama muestra que 400 ejemplares dependen de trabajo propio: preparar pedidos, visitar viveros, cargar stands. Nadie había estimado esas horas. La decisión posterior es reducir los viveros a dos en el primer semestre y registrar el tiempo que consume cada uno.

### Caso 2: la pregunta de la autora

Elisa pregunta por qué recibe 1.500 u.m. si el libro cuesta 15.000. Una respuesta defensiva diría «así es el negocio». Una respuesta basada en el diagrama puede ser esta, redactada como muestra ficticia:

> «De cada ejemplar vendido en librería, una parte paga a la tienda que lo exhibe y otra al distribuidor que lo almacena, lo envía y lo cobra. Con lo que llega a la editorial pagamos la impresión de todos los ejemplares, también de los que quizá no se vendan, tu regalía y el trabajo de edición. Te mostramos las cifras supuestas y cómo cambian si se venden 600 o 1.000».

La respuesta no promete que el reparto sea justo ni inmutable. Explica el mecanismo y abre la puerta a discutirlo con números.

## Práctica

### Taller: tu diagrama de cadena

**Materiales.** Los datos de un título real o simulado (formato, páginas, peso aproximado, precio sugerido, tirada, público), papel grande o un programa de dibujo, y una hoja de cálculo.

**Tiempo.** Unos 90 minutos.

1. **Lector y lugares (10 min).** Describe al lector en tres líneas y enumera cinco lugares donde podría encontrar el libro.
2. **Actores y funciones (15 min).** Para cada lugar, retrocede hasta la producción y anota quién cumple cada función. Si eres tú, escríbelo.
3. **Flujo de ejemplares (10 min).** Dibuja flechas continuas y señala los retornos posibles.
4. **Flujo de dinero (20 min).** Con líneas discontinuas, anota para cada camino cuánto recibe cada parte de un ejemplar. Marca cada porcentaje como supuesto o verificado, y en el segundo caso la fecha y la fuente.
5. **Información (10 min).** Anota qué datos debe recibir cada actor y qué reportes esperas de vuelta.
6. **Riesgo (10 min).** Colorea el eslabón que paga el ejemplar no vendido en cada camino.
7. **Escenarios (15 min).** Calcula el resultado con 50 %, 70 % y 100 % de la tirada vendida por un solo camino.

**Entregables.** `cadena-del-titulo.md`, con el diagrama (imagen o esquema de texto) y una tabla de actores, y `reparto.csv` u hoja equivalente con los cálculos.

### Comprobación final

Entrega el diagrama a otra persona sin explicarlo. Pídele que responda quién cobra primero, quién paga a la imprenta y quién pierde si un ejemplar vuelve dañado. Cada respuesta que no encuentre es una mejora pendiente.

## Ejercicios

### 1. Función y actor

Para una autora que se autopublica en papel bajo demanda y en digital, enumera ocho funciones de la cadena y di quién cumple cada una.

**Criterio de aceptación:** ninguna función queda sin responsable y al menos tres recaen en la propia autora. **Pista:** no olvides atención al comprador, promoción y control de datos.

### 2. El reparto con otro precio

Con descuento de librería del 40 % y servicio de distribución del 18 %, calcula cuánto llega a la editorial si el precio baja a 12.000 u.m. Mantén la impresión en 3.000 y la regalía en 10 % del precio.

**Criterio:** muestra cada resta. **Solución comentada:** librería 4.800, distribuidor 2.160, editorial 5.040; menos impresión 3.000 y regalía 1.200, quedan 840. Una rebaja del 20 % redujo lo que resta por ejemplar de 1.800 a 840, es decir, a menos de la mitad.

### 3. Colocados y vendidos

La editorial envió 500 ejemplares, se vendieron 280 y se devolvieron 90. ¿Cuántos siguen en tiendas y qué ingreso puede reconocer si cobra 6.300 por vendido?

**Criterio:** distingue las tres cantidades. **Pista:** quedan 130 en tiendas; el ingreso por lo vendido es 1.764.000, y los 130 todavía pueden volver.

### 4. Elimina un eslabón

Quita al distribuidor de tu diagrama y lista las tareas que aparecen, con horas estimadas al mes.

**Criterio:** al menos seis tareas, cada una con una hipótesis de tiempo y cómo se medirá. **Pista:** facturar y cobrar no son lo mismo.

### 5. Una pregunta difícil

Una librería te dice: «Si vendes en tu web con 20 % de rebaja, no pondré el libro en mi mesa». Redacta una respuesta y la decisión que tomarías.

**Criterio:** reconoce el interés de la librería, verifica si existe norma de precio aplicable y propone una alternativa concreta. **Pista:** hay incentivos de venta directa que no son una rebaja, como una dedicatoria o un material complementario; su licitud también depende de la norma local.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Creer que la editorial gana el precio menos la impresión | No se restaron descuentos, servicios ni regalías | Calcular el reparto eslabón por eslabón |
| Celebrar los ejemplares colocados como ventas | Confusión entre envío y venta final | Registrar por separado colocados, vendidos y devueltos |
| Diagrama sin fechas de cobro | Se ignoró el flujo de dinero en el tiempo | Anotar el plazo de cada pago, verificado o supuesto |
| Eliminar un intermediario sin plan | Se miró el porcentaje y no la función | Listar tareas, costo y responsable antes de decidir |
| Ficha distinta en cada tienda | No hay una fuente única de metadatos | Mantener un registro maestro y actualizar desde él |
| Planes sin lector | La cadena se diseñó desde la producción | Empezar por dónde busca el público |

El error más grave es el segundo. Cuando los envíos se cuentan como ventas, se reimprime antes de tiempo, se prometen regalías que no existen y se gasta un ingreso que puede evaporarse con las devoluciones. La corrección es un hábito contable simple: tres columnas que nunca se suman entre sí. El tercero es menos visible y daña igual: una editorial puede ser rentable sobre el papel y no tener con qué pagar la reimpresión porque el dinero llega cuatro meses después.

## Autoevaluación

**1. ¿Por qué conviene describir la cadena por funciones y no solo por empresas?**

<details><summary>Respuesta</summary>

Porque un mismo actor puede cumplir varias y una función no desaparece cuando se elimina a quien la hacía. Pensar en funciones obliga a preguntar quién la asume y con qué costo.

</details>

**2. ¿Qué distingue a la editorial de un proveedor de servicios editoriales?**

<details><summary>Respuesta</summary>

La editorial invierte y asume el riesgo del título, decide precio y canales y responde por él. Un proveedor presta un trabajo a cambio de un pago, aunque haga tareas que también hacen las editoriales. Los acuerdos concretos pueden mezclar ambas cosas y conviene leerlos.

</details>

**3. ¿Por qué un libro que se vende bien puede generar problemas de caja?**

<details><summary>Respuesta</summary>

Porque los pagos a imprenta y colaboradores suelen preceder en meses a los cobros que vuelven desde las tiendas a través del distribuidor. Vender más puede exigir reimprimir antes de haber cobrado.

</details>

**4. Con los supuestos de la clase, ¿por qué vender 600 ejemplares produce pérdida?**

<details><summary>Respuesta</summary>

Porque la impresión de los 1.000 y los gastos de edición ya están pagados, mientras el ingreso llega solo por los 600. Los ingresos menos regalías no alcanzan a cubrirlos.

</details>

**5. ¿Qué flujo falla si el libro está en la bodega y la tienda en línea lo muestra como no disponible?**

<details><summary>Respuesta</summary>

El de información. Los ejemplares existen, pero el dato de disponibilidad no llegó o no se actualizó, y sin ese dato no habrá pedido.

</details>

**6. ¿Es siempre mejor la venta directa?**

<details><summary>Respuesta</summary>

No. Deja más por ejemplar, pero exige atraer compradores, cobrar, preparar, enviar y atender. Conviene según el volumen alcanzable, las horas disponibles y la relación con los otros canales.

</details>

**7. ¿Qué cambia para el riesgo entre consignación y compra firme sin devolución?**

<details><summary>Respuesta</summary>

En consignación el riesgo del ejemplar no vendido permanece en el proveedor; en compra firme pasa a quien compra, que por eso suele pedir condiciones distintas. Lo que se aplica depende de cada acuerdo.

</details>

**8. ¿Por qué el libro electrónico no elimina la cadena?**

<details><summary>Respuesta</summary>

Porque siguen haciendo falta derechos, producción del archivo, envío a tiendas o bibliotecas, datos, cobro y reportes. Cambian los actores y desaparecen costos físicos, no las funciones.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Cadena del libro | book supply chain | Conjunto de funciones y actores que llevan una obra hasta quien la recibe. |
| Distribuidor | distributor | Intermediario que almacena, ofrece, envía, factura y cobra por cuenta de editoriales. |
| Mayorista | wholesaler | Proveedor que mantiene existencias de muchas editoriales y sirve pedidos. |
| Descuento | trade discount | Parte del precio al público que retiene quien revende. |
| Consignación | consignment | Entrega en la que se paga lo vendido y se puede retornar el resto según acuerdo. |
| Metadatos | metadata | Datos que describen el producto y permiten encontrarlo, pedirlo y reportarlo. |
| Agregador | aggregator | Servicio que envía libros digitales o bajo demanda a varias tiendas. |
| Agente literario | literary agent | Persona que representa al autor en la negociación de sus obras. |

## Evidencia y criterio de aceptación

El artefacto es `cadena-del-titulo.md`: un diagrama propio de la cadena de un título con actores, flujo de ejemplares, flujo de dinero y riesgo, acompañado de una tabla breve.

Lista de verificación:

- El diagrama parte de un lector descrito y llega a la producción por al menos dos caminos.
- Cada actor tiene una función escrita.
- Libros y dinero se distinguen visualmente y tienen dirección.
- Los retornos por devolución aparecen donde corresponda.
- Cada cifra está marcada como supuesto o verificada con fuente y fecha.
- Se indica quién pierde si un ejemplar no se vende.
- Hay un cálculo de reparto para al menos un camino.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Actores y funciones | Lista de nombres sin función | Cada actor con su tarea | Muestra qué pasaría al quitar uno |
| Flujos | Una sola línea mezclada | Libros y dinero separados | Incluye plazos, datos y retornos |
| Cifras | Sin origen | Marcadas como supuesto o verificadas | Con escenarios y explicación de sensibilidad |

## Límites

Esta clase ofrece un mapa general. Las cadenas reales difieren por país, género y tamaño de empresa: el libro escolar, el académico, el religioso o el de arte tienen circuitos propios. Los porcentajes, plazos y precios del caso son inventados para practicar y no describen ningún mercado. Cualquier condición comercial debe pedirse por escrito y verificarse vigente.

Sobre lo jurídico, los derechos, la fijación de precios y los impuestos dependen de la ley aplicable y esto no es asesoría legal ni contable. Sobre accesibilidad, piensa desde el diagrama en los lectores que necesitan formatos alternativos y en qué eslabón se producen. Sobre inteligencia artificial: puede ayudarte a ordenar actores o a revisar sumas, pero no debe ser la fuente de ninguna cifra; declara su uso y comprueba cada número.

### ¿Dónde queda el corrector o el diseñador en el diagrama?

Dentro de la función de preparar la obra, que la editorial coordina. Puedes añadirlos como proveedores si quieres controlar plazos y pagos. No aparecen en el reparto por ejemplar cuando cobran un honorario fijo, y ese honorario es parte de la inversión inicial.

### ¿Qué hago si no consigo cifras de un distribuidor?

Trabaja con supuestos declarados y rangos, y apunta a quién preguntarás. Lo inaceptable es presentar una cifra supuesta como si fuera una condición ofrecida.

## Fuentes

- John B. Thompson, *Merchants of Culture: The Publishing Business in the Twenty-First Century*, 2010. Qué respalda: la mirada sobre actores, canales y relaciones de la industria editorial (sugerida, no consultada en esta versión).
- Giles Clark y Angus Phillips, *Inside Book Publishing*, varias ediciones. Qué respalda: las funciones de editorial, ventas y distribución (sugerida, no consultada en esta versión).
- Michael Bhaskar, *The Content Machine*, 2013. Qué respalda: la reflexión sobre la función editorial frente al cambio digital (sugerida, no consultada en esta versión).
- International ISBN Agency, manual de usuarios del ISBN. Qué respalda: la asignación de identificadores distintos a formas distintas de un producto (sugerida, no consultada en esta versión).
- CERLALC, estudios sobre el espacio iberoamericano del libro. Qué respalda: el contexto regional de producción y circulación (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Esta clase es el mapa de todo el bloque. Librerías: independientes, cadenas y online y Consignación, devolución y descuentos abren el tramo de la venta; Logística y almacenaje, el recorrido físico; Ventas directas y suscripciones, el atajo; y Proyecto: plan de distribución de un título reúne las piezas. También conecta hacia atrás con La editorial como empresa, donde el título se veía como inversión.

El siguiente paso es Distribuidores y mayoristas, el eslabón que en tu diagrama probablemente concentre más tareas y más dudas. Lleva contigo `cadena-del-titulo.md` y marca en él, antes de empezar, qué funciones esperas delegar y cuáles piensas hacer tú.

---

<div align="center">

**[← Clase 39.22 (otro bloque)](../../39/22/README.md) · [📘 Bloque 40](../../../partes/40-cadena-de-suministro-distribucion-y-ventas.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 40.02 →](../../40/02/README.md)**

[⏮ Bloque 39](../../../partes/39-direccion-y-gerencia-editorial.md) · [Bloque 41 ⏭](../../../partes/41-marketing-del-libro-y-comunidad.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
