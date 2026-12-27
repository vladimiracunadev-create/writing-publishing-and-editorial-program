<div align="center">

# 📗 Clase 37.04 — Costos de producción de un libro

**Bloque 37 · La editorial como empresa · clase 4 de 24**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 37.03](../../37/03/README.md) · [📘 Bloque 37](../../../partes/37-la-editorial-como-empresa.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 37.05 →](../../37/05/README.md)**

[⏮ Bloque 36](../../../partes/36-propiedad-intelectual-y-derechos.md) · [Bloque 38 ⏭](../../../partes/38-direccion-y-gerencia-editorial.md)

</div>

---

**Roles que más usan esta parte:** [Editor/a de adquisiciones](../../../roles/editor-adquisiciones.md) · [Editor/a de colección o serie](../../../roles/editor-coleccion.md) · [Gerente / director/a editorial](../../../roles/gerente-editorial.md) · [Gerente comercial y de ventas](../../../roles/gerente-comercial-ventas.md) · [Publisher y fundador/a de microeditorial](../../../roles/publisher-microeditor.md) · [Productor/a audiovisual y escénico](../../../roles/productor-audiovisual-escenico.md)

## Antes de empezar

En Selección de títulos y análisis de viabilidad armaste fichas con cuentas rápidas: un costo fijo redondo, un precio de imprenta por ejemplar y una contribución. Ahora vas a abrir esas cifras para ver de qué están hechas. Traes de clases anteriores la distinción entre valor editorial y viabilidad, y sabes que un libro vendido por completo puede no recuperar su costo.

El caso sigue siendo Editorial Arrayán, ficticia, y su ensayo «Cuadernos del estero», de 192 páginas. Inés Valdés quiere saber qué cuesta publicarlo con 500, 1.000 y 2.000 ejemplares. Tomás Rey, a cargo de producción, pedirá cotizaciones. Todas las cifras son inventadas y en unidades monetarias (um); no sirven como referencia de ningún mercado.

Vas a producir `costos.csv` con una tabla de costos fijos, variables y costo por ejemplar en tres tiradas, y una nota breve sobre lo que cambiaría la comparación. Esa tabla alimentará las clases Precio de venta y márgenes y Punto de equilibrio y tirada.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Clasificar un gasto como fijo del título, variable por ejemplar o estructural de la empresa.
2. Construir la lista completa de costos de un libro, desde el original aprobado hasta la entrega.
3. Calcular el costo total y el costo por ejemplar para varias tiradas.
4. Explicar por qué el costo unitario baja con la tirada sin que eso haga conveniente imprimir más.
5. Pedir y comparar cotizaciones de imprenta con especificaciones equivalentes.
6. Detectar costos olvidados y añadir una reserva justificada.

## Por qué importa

Casi todas las decisiones siguientes dependen de esta tabla: el precio, la tirada, el apoyo que necesitas, el anticipo que puedes ofrecer. Si falta un costo, el error se propaga. Una editorial que no cuenta el almacenaje cree que sus libros de fondo dan más margen del real. Una que no cuenta las horas internas cree que un proyecto muy trabajoso es rentable porque «lo hicimos nosotras».

Separar costos también permite decidir. Si sabes qué parte no cambia con la tirada y qué parte sí, puedes preguntar cuánto cuesta un ejemplar más, cuánto cuesta una imagen más y qué se gana recortando el formato.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Costo fijo | No cambia con los ejemplares | Hay que recuperarlo aunque imprimas pocos |
| Costo variable | Crece con cada ejemplar | Determina cuánto cuesta crecer |
| Costo estructural | Sostiene la empresa entera | No pertenece a un título, pero alguien lo paga |
| Costo unitario | Total dividido entre ejemplares | Orienta el precio, pero engaña si se mira solo |
| Cotización | Precio para una especificación exacta | Sin especificación igual no hay comparación |

## La idea, paso a paso

### Qué es un costo y para qué se cuenta

Un **costo** es el valor de los recursos que se consumen para obtener algo. No todo lo que se gasta en la editorial es costo de un libro, y no todo costo de un libro aparece como factura. Contar costos sirve para tres cosas: decidir si publicar, fijar un precio y aprender qué parte del trabajo es cara.

Conviene separar costo de **pago**. El costo dice cuánto consume el libro; el pago dice cuándo sale el dinero. La imprenta puede costar 2.000 um y pagarse en dos cuotas, o a sesenta días. La clase Flujo de caja editorial se ocupa del cuándo. Aquí trabajamos con el cuánto.

### Costos fijos del título

Un **costo fijo del título** es el que se paga una vez para que el libro exista y que no cambia si imprimes cien ejemplares o diez mil. Los principales son la edición de contenido, la corrección de estilo y de pruebas, el diseño de interior y de cubierta, la maquetación, las ilustraciones y fotografías, los permisos, la traducción, la elaboración de índices y la preparación de archivos digitales.

Algunos son obvios porque llegan con factura: el corrector externo, la diseñadora. Otros se esconden porque los hace alguien de la casa. Si Inés dedica sesenta horas a editar el ensayo, esas horas cuestan, aunque no salga una factura. Para verlas, asígnales un valor por hora, como supuesto, calculado a partir de su remuneración total y las horas disponibles. Si prefieres no sumarlas al título y tratarlas como parte de la estructura, dilo, pero no las olvides.

Ten en cuenta que fijo no significa igual entre libros. La corrección de 400 páginas cuesta más que la de 120; la traducción depende de la extensión y la lengua. Es fijo **respecto de la tirada**, no respecto del libro.

**Ejemplo.** Para el ensayo, Tomás anota: edición 900 um, corrección de estilo y pruebas 600, diseño de cubierta e interior 500, maquetación 700, mapa y permisos 300. Total fijo del título: 3.000 um.

**Contraejemplo.** Alguien pone la corrección como costo por ejemplar dividiendo 600 entre 1.000. Después imprime 2.000 y «supone» que corregir cuesta 1.200. El error viene de repartir un fijo y olvidar que era fijo.

### Costos variables por ejemplar

Un **costo variable** crece con cada ejemplar producido o vendido. Incluye el papel, la impresión, la encuadernación, los acabados como laminado, el embalaje y el transporte desde la imprenta, y a veces el costo de enviar y guardar cada libro.

No todo lo variable depende de lo que imprimes. Algunos costos dependen de lo que **vendes**: el envío al comprador, la comisión del medio de pago, la regalía. Conviene marcarlos, porque en los cálculos del punto de equilibrio se comportan distinto. El papel de un ejemplar impreso ya se gastó aunque no lo vendas; el envío solo se paga si hay pedido.

![Comparación entre costos fijos del título, que no cambian con la tirada, y costos variables, que crecen con cada ejemplar](../../../assets/diagramas/clases/37-04-1.svg)

La comparación muestra qué partidas caen en cada lado. La prueba práctica es preguntar: ¿este gasto cambiaría si imprimo un ejemplar más? Si no, es fijo; si sí, variable. La figura deja de valer en los costos **escalonados**, que se mantienen iguales dentro de un rango y saltan al pasarlo, como una caja adicional de transporte o un espacio de almacén que se alquila por módulos.

### La imprenta tiene un componente fijo

Una cotización de imprenta suele incluir una preparación de máquinas, planchas o configuración que se paga una vez por tirada, más un precio por cada ejemplar. Ese costo de arranque es fijo dentro de la tirada y vuelve a pagarse en cada reimpresión. Por eso el precio unitario baja al imprimir más, y baja mucho al pasar de muy pocos ejemplares a unos cientos.

En este ejemplo simplificamos: Tomás recibe un precio por ejemplar para cada cantidad, que ya incluye el arranque. Para 500 ejemplares, 2,60 um; para 1.000, 2,00; para 2.000, 1,70. La impresión bajo demanda funciona distinto, con un precio unitario más alto y casi sin costo de arranque, lo que la hace útil para tiradas muy pequeñas o reposiciones. Las condiciones varían entre proveedores y deben verificarse.

### Cómo pedir una cotización comparable

Dos precios solo se comparan si describen el mismo libro. Una **especificación de imprenta** debe indicar formato cerrado, número de páginas, papel de interior y de cubierta con su gramaje, número de tintas, tipo de encuadernación, acabados, tirada, plazo, lugar de entrega, forma de pago y si incluye pruebas. También conviene pedir el precio de una reimpresión y qué pasa si las cantidades difieren un poco de lo pedido, que en imprenta es habitual y suele estar previsto en las condiciones.

**Ejemplo.** Una imprenta ofrece 1,90 um sin entrega y otra 2,05 con entrega en la bodega. Si el transporte de 1.000 ejemplares cuesta 200 um, la primera sale a 2,10. La que parecía barata no lo es.

Registra la fecha de cada cotización y su vigencia. El papel y la energía cambian, y un presupuesto viejo puede estar muy lejos del actual.

### La tabla de tres tiradas

Con los datos anteriores y un costo logístico estimado de 0,40 um por ejemplar (embalaje, envío a la distribuidora y almacenaje del periodo), Tomás calcula:

| Tirada | Fijos | Impresión | Logística | Total | Por ejemplar |
| --- | --- | --- | --- | --- | --- |
| 500 | 3.000 | 1.300 | 200 | 4.500 | 9,00 |
| 1.000 | 3.000 | 2.000 | 400 | 5.400 | 5,40 |
| 2.000 | 3.000 | 3.400 | 800 | 7.200 | 3,60 |

Lee la tabla de izquierda a derecha y de arriba abajo. El fijo es el mismo en las tres filas. La impresión y la logística crecen con la cantidad. El total crece, pero el costo por ejemplar cae de 9,00 a 3,60, porque los 3.000 fijos se reparten entre más libros: 6 um por ejemplar con 500, 3 con 1.000 y 1,50 con 2.000.

### Por qué el costo unitario engaña

La última columna es la que más tienta. Parece decir «imprime 2.000, sale más barato». Pero el costo por ejemplar solo es barato **si los ejemplares se venden**. La tirada de 2.000 obliga a gastar 2.700 um más que la de 500, dinero que queda inmovilizado en libros, ocupa espacio y puede acabar saldado.

Si Arrayán vende 600 ejemplares, con 500 se habrían agotado y faltarían 100; con 1.000 sobrarían 400; con 2.000, 1.400. El costo por ejemplar de la tabla no cuenta lo que sobra. Una forma honesta es calcular el **costo por ejemplar vendido**: con 2.000 impresos y 600 vendidos, 7.200 entre 600 son 12 um, más del triple de lo que sugería la tabla. La cifra cambia un poco porque la logística de los no vendidos puede ser menor o mayor, pero el sentido es claro.

### El costo marginal

El **costo marginal** es lo que cuesta producir un ejemplar más, dada una decisión ya tomada. Si ya imprimes 1.000, pasar a 1.100 cuesta menos que el promedio, porque no repites los fijos. Este dato importa al negociar una compra grande de una institución: si piden 200 ejemplares extra, el precio puede cubrir el marginal y dejar contribución, aunque sea menor que el precio de librería.

Cuidado: el marginal no sirve para fijar el precio de todo el libro. Si vendes todos al costo marginal, nunca recuperas los fijos.

### Costos estructurales

Los **costos estructurales** o indirectos sostienen toda la editorial: sueldos no asignados, arriendo, servicios, contabilidad, sitio web, herramientas, ferias de presencia general. No pertenecen a un libro, pero los libros deben pagarlos en conjunto.

Hay dos modos habituales de tratarlos. Uno es no asignarlos a títulos y comprobar que la suma de las contribuciones los cubre. Otro es **prorratearlos**, es decir, repartirlos con un criterio, por ejemplo por horas de trabajo. El prorrateo ayuda a comparar, pero su criterio es convencional: cambiarlo cambia la rentabilidad aparente de cada libro. Si prorrateas, escribe la regla y no la cambies para que un título se vea mejor.

### Costos que se olvidan

Las omisiones más comunes son previsibles. Los **ejemplares de cortesía** para prensa, autores, bibliotecas y depósito legal se imprimen y no se venden. Las **muestras y pruebas** impresas. El **almacenaje**, que crece con el tiempo. Las **devoluciones**, con su transporte y su posible deterioro. Los **libros dañados**. Las **comisiones de cobro** en venta directa. Las **correcciones de último momento**, que pueden cambiar la maqueta o repetir planchas. La **conversión** a formatos digitales. Y la **promoción** del título: presentaciones, materiales, envíos.

Algunas partidas no tienen cifra conocida. Para ellas se usa una **reserva de imprevistos**, un porcentaje o una cantidad que se justifica por experiencia. No es un colchón para ocultar errores: si se usa, se anota en qué.

![Secuencia para construir la tabla: inventariar tareas, pedir cotizaciones, clasificar en fijo o variable, calcular por tirada y revisar omisiones](../../../assets/diagramas/clases/37-04-2.svg)

La secuencia muestra cómo se arma la tabla sin saltarse la clasificación ni la búsqueda de omisiones. Lo que se ve es que el cálculo llega cuarto, después de tener precios con origen. Deja de valer si se toma como algo que se hace una sola vez: cada cambio de especificación obliga a volver al primer paso o al segundo.

### Dónde se puede ahorrar y dónde no

Recortar costos es legítimo cuando no daña el libro. Se puede ajustar formato para aprovechar el papel, reducir páginas con una maqueta que siga siendo legible, limitar imágenes a las necesarias, elegir un acabado más sencillo o juntar reimpresiones.

![Cuadrantes que cruzan si un costo es fijo o variable con si es fácil o difícil de modificar, para decidir dónde negociar y dónde no recortar](../../../assets/diagramas/clases/37-04-3.svg)

La matriz cruza si el costo es fijo o variable con la facilidad de cambiarlo. Muestra que la corrección es un fijo que conviene no recortar, y que el papel y el formato son la primera parada para negociar. No vale como regla universal: en un libro ilustrado, las imágenes pueden ser intocables y la encuadernación ajustable.

**Contraejemplo.** Eliminar la corrección de pruebas ahorra 200 um y deja erratas que después obligan a una fe de erratas o a reimprimir. El costo se trasladó y creció, además del daño de reputación.

### Ediciones digitales y audio

Un libro electrónico comparte los fijos de edición y añade los de conversión y comprobación; no tiene papel ni almacén, pero sí comisiones de plataforma. El audiolibro tiene fijos propios altos, como narración y montaje. Si vas a publicar varios formatos, reparte los fijos compartidos con una regla escrita y suma los propios de cada uno. Las comisiones de tiendas y distribuidores digitales cambian; verifica su vigencia antes de usarlas.

### Comprobar la tabla contra la realidad

Una tabla de costos es una predicción. Cuando el libro está impreso y entregado, conviene ponerla al lado de las facturas. Anota para cada partida el monto previsto, el real y la razón de la diferencia. Es frecuente descubrir que la maqueta costó más porque hubo una ronda adicional de cambios del autor, que el transporte se cobró aparte o que las muestras fueron más de las previstas.

Esa comparación no sirve para reclamar, sino para afinar. Si en tres libros seguidos las correcciones de última hora cuestan 150 um, deja de tratarlas como imprevistos y ponlas como partida normal. Si la imprenta entrega siempre un 3 % más de ejemplares y los factura, tu tirada real no es la que escribiste. Al cabo de un tiempo, tus propios datos serán mejores que cualquier cifra oída en una conversación.

Haz la comparación también con las horas internas. Si estimaste cuarenta horas de coordinación y fueron noventa, la ficha del siguiente libro debe partir de esa realidad, aunque resulte incómoda. Las editoriales pequeñas suelen perder dinero precisamente en el trabajo que nadie anotó.

### Costos y contratos

Algunas partidas dependen de lo que pactes. Una diseñadora puede cobrar un monto cerrado con dos rondas de cambios y facturar aparte la tercera. Una traductora puede cobrar por palabra del original, con un anticipo y el resto a la entrega. Un ilustrador puede ceder sus imágenes para la primera edición y exigir un pago adicional para la reimpresión o para el libro electrónico. Lee cada acuerdo pensando en qué gasto aparece más adelante; la cesión de derechos y sus límites dependen de la ley aplicable y del contrato, y no es asesoría legal lo que aquí se dice.

**Ejemplo.** El mapa del ensayo se cotizó en 300 um para la edición impresa. Si la casa quiere usarlo en la edición digital, debe confirmar si la licencia lo cubre. De lo contrario, la versión electrónica tendrá un costo fijo que no estaba en la tabla.

### Cómo cambia el costo con la extensión

La tirada no es la única variable que mueve las cuentas. La extensión del texto afecta a ambos lados a la vez. Un manuscrito más largo necesita más horas de edición y de corrección, que son fijos, y más papel por ejemplar, que es variable. Por eso una decisión editorial como recortar cuarenta páginas tiene dos efectos económicos, además del literario.

La impresión trabaja por **pliegos**, hojas grandes que se doblan y cortan para formar varias páginas. El número de páginas que caben en un pliego depende del formato y de la máquina. Si un libro termina con pocas páginas en un pliego nuevo, se paga o se deja en blanco una parte, y el precio puede no subir de forma proporcional. Antes de fijar la maqueta, pregunta a la imprenta qué múltiplos de páginas le convienen. Ajustar un interlineado para pasar de 196 a 192 páginas puede ahorrar más de lo que parece, siempre que la página siga siendo legible.

Ten cuidado con el atajo contrario: comprimir el texto para ahorrar papel. Un cuerpo pequeño, márgenes estrechos y poco interlineado perjudican la lectura y la reputación de la casa. El ahorro por ejemplar es real; el costo en lectores también, aunque no aparezca en la tabla.

### El libro ilustrado como caso aparte

Las imágenes cambian la estructura de costos. Suben los fijos, porque hay permisos, retoque, pruebas de color y una maquetación más lenta. Suben los variables, porque el color usa más tintas, a veces un papel distinto y una encuadernación que soporte el formato. Un libro de fotografías puede costar varias veces más por ejemplar que uno de texto, y su tirada óptima es difícil de acertar.

Por eso conviene calcular la versión con imágenes y una sin ellas antes de decidir. No se trata de eliminarlas siempre, sino de ver cuánto cuestan y si el público las paga. Si las imágenes son el centro de la obra, quizá la respuesta sea buscar apoyo, coeditar o vender con preventa. Si son un adorno, puede bastar con menos o con un formato más simple.

### Formas de cobrar de los proveedores

Cada proveedor tiene una unidad de cobro y la tabla debe respetarla. La corrección puede cotizarse por página, por cada mil palabras o por hora. La traducción, muchas veces por palabra del original. El diseño, por proyecto cerrado o por hora. La maqueta, por página. La impresión, por ejemplar según tirada. Mezclar unidades produce errores: una tarifa por página de original no es la misma que por página maquetada.

Anota la unidad junto a cada monto, así puedes recalcular cuando cambie la extensión. Para estimar la corrección de un ensayo de 60.000 palabras con una tarifa por cada mil palabras, multiplica 60 por esa tarifa; si el manuscrito crece a 75.000, el costo crece en la misma proporción. Y revisa qué incluye la tarifa: ¿una o dos rondas de corrección?, ¿verificación de referencias?, ¿revisión de pruebas después de maquetar? Cada respuesta cambia el total.

Las tarifas varían por país, lengua, especialidad y urgencia. No uses una cifra oída como si fuera general: pide precio a quien vaya a hacer el trabajo y anota la fecha.

### Lo que la tabla no puede decidir sola

La tabla de costos responde cuánto cuesta un libro en ciertas condiciones. No dice si conviene publicarlo, ni a qué precio se venderá, ni cuántos ejemplares se venderán. Tampoco captura el valor de la obra para el proyecto de la casa, como un título que abre una relación con una institución o que sostiene la identidad de una colección.

Úsala como punto de partida de la conversación, y vuelve a ella cuando la conversación cambie algo. Si el equipo decide añadir un prólogo de una figura conocida, la tabla necesita su honorario, el permiso, las páginas extra y tal vez una nueva ronda de maqueta. Si no actualizas, la decisión se toma sobre un libro que ya no existe.

Antes de cerrar la tabla, pide a otra persona que la lea con el libro imaginado delante. Quien no la armó suele ver la partida que falta: el envío de las pruebas al autor, la segunda ronda de la cubierta, la caja de ejemplares que se queda en la imprenta o el archivo adicional para la tienda digital. Esa revisión cuesta media hora y puede evitar una sorpresa de varios cientos de unidades monetarias cuando ya no queda margen para corregirla.

## Ejemplo guiado

### Caso 1: el ensayo en tres tiradas

El caso es ficticio. Tomás parte de la lista de tareas y pide tres cotizaciones de imprenta con la misma especificación: 192 páginas, formato 14 por 21 centímetros, interior a una tinta, cubierta a color con laminado, encuadernación rústica pegada y entrega en bodega.

**Paso 1, fijos.** Suma 3.000 um entre edición, corrección, diseño, maquetación y mapa con permisos.

**Paso 2, variables.** Recibe 2,60, 2,00 y 1,70 um por ejemplar para 500, 1.000 y 2.000. Añade 0,40 de logística como estimación, con la nota de que el almacenaje largo podría subirla.

**Paso 3, tabla.** Obtiene 9,00, 5,40 y 3,60 um por ejemplar.

**Paso 4, omisiones.** Recuerda que regalará cuarenta ejemplares de cortesía y prensa. Esos cuarenta no generan ingreso: en la tirada de 500, quedan 460 vendibles. También decide una reserva de 200 um para correcciones de último momento.

**Paso 5, tabla corregida.** Con la reserva, los fijos pasan a 3.200. La tirada de 1.000 queda en 3.200 + 2.000 + 400 = 5.600, es decir, 5,60 por ejemplar impreso, o 5.600 entre 960 vendibles, unas 5,83 um por ejemplar que se puede vender.

**Antes y después.** Antes: «el libro cuesta 2 um, que es lo que cobra la imprenta». Después: «el libro cuesta 5,83 um por ejemplar vendible si se venden todos, con 3.200 um que no dependen de la tirada».

### Caso 2: la compra institucional

Una biblioteca regional quiere 300 ejemplares adicionales de la tirada de 1.000. Tomás consulta a la imprenta: subir a 1.300 cuesta 480 um más. Añadiendo logística, el costo marginal de los 300 es 480 + 120 = 600 um, unas 2 um por ejemplar. Si la biblioteca paga 6 um por ejemplar y la regalía acordada es de 1 um en esa venta, cada ejemplar deja 3 um de contribución. Aunque el precio está muy por debajo del de librería, la operación mejora el resultado porque no repite los fijos. Tomás anota la condición: solo vale si el pedido llega antes de imprimir; después, sería una reimpresión con su propio arranque.

### Caso 3: un cambio de especificación a mitad de camino

Durante la maqueta, el autor pide sumar doce fotografías en blanco y negro y una introducción de ocho páginas. Inés pregunta a Tomás cuánto cambia la tabla antes de responder.

Tomás añade a los fijos 180 um de permisos y retoque, 120 de maquetación y 80 de corrección de las páginas nuevas, es decir, 380 um. La imprenta cotiza el libro de 208 páginas a 2,12 um en la tirada de 1.000, frente a los 2,00 anteriores, y el envío sube 0,02. El total pasa de 5.400 a 3.380 + 2.120 + 420 = 5.920 um, 520 más que antes, sin contar la reserva. Por ejemplar impreso, 5,92.

Inés no responde sí o no de inmediato. Explica al autor la cifra y le ofrece tres opciones: incorporar todo y subir el precio si el mercado lo admite; incluir seis fotografías, las que aportan información, con un incremento menor; o dejar las imágenes en la web de la editorial, con su costo de tratamiento. El autor elige la segunda. La tabla se actualiza con la fecha y la razón, y el calendario suma una semana para permisos, porque dos fotografías son de un archivo que responde despacio.

## Práctica

### Taller: la tabla de tres tiradas

**Materiales.** Una hoja de cálculo, una especificación de libro (real como referencia o imaginada) y, si puedes, cotizaciones o precios orientativos de una o dos imprentas, con fecha.

**Tiempo.** Unos 90 minutos.

1. **Especificación (10 min).** Formato, páginas, papel, tintas, encuadernación, acabados y entrega.
2. **Lista de tareas (15 min).** Desde el original aprobado hasta la entrega, sin omitir nada.
3. **Precios (20 min).** Para cada partida, monto, origen (cotización, tarifa, estimación) y fecha.
4. **Clasificación (10 min).** Fijo, variable por impresión, variable por venta o estructural.
5. **Cálculo (20 min).** Tabla para tres tiradas, con fórmulas que lean las celdas de supuestos.
6. **Omisiones (15 min).** Añade cortesías, devoluciones, almacenaje, reserva y muestras.

**Entregables.** `costos.csv` con columnas partida, tipo, monto, unidad, origen y fecha, y `costos-resumen.md` con la tabla de tres tiradas y cinco líneas de lectura.

### Comprobación de fórmulas

Cambia la tirada en una sola celda y verifica que todo se recalcula. Cambia después un fijo y observa que el costo unitario se mueve más en las tiradas pequeñas. Si algo no se mueve, hay un número escrito a mano dentro de una fórmula.

Guarda con la tabla la cotización original de cada partida, no solo la cifra copiada. Cuando alguien pregunte por qué un monto es ese, podrás mostrar el documento, su fecha y lo que incluía, sin reconstruirlo de memoria.

## Ejercicios

### 1. Fijo, variable o estructural

Clasifica: (a) la traducción; (b) el laminado; (c) el arriendo de la oficina; (d) la comisión de cobro de cada venta web; (e) el índice onomástico.

**Criterio:** cada respuesta explica qué pasaría con un ejemplar más. **Pista:** (d) es variable por venta, no por impresión.

### 2. Calcula el unitario

Fijos 2.400 um, impresión 3 um por ejemplar, logística 0,50. Calcula el costo por ejemplar para 400 y 800.

**Criterio:** muestra el total antes de dividir. **Solución comentada:** para 400, 2.400 + 1.200 + 200 = 3.800, 9,50 por ejemplar. Para 800, 2.400 + 2.400 + 400 = 5.200, 6,50.

### 3. El costo por vendido

Imprimes 800 con los datos anteriores y vendes 500. ¿Cuánto cuesta cada ejemplar vendido?

**Criterio:** explica por qué difiere de 6,50. **Solución comentada:** 5.200 entre 500 son 10,40 um si la logística ya se gastó en todos; si la logística fuera solo por venta, serían menos. Debes decir qué supuesto usas.

### 4. Cotizaciones desiguales

Imprenta A: 2,20 um sin transporte. Imprenta B: 2,45 um puesto en bodega. El transporte de 600 ejemplares cuesta 180 um. ¿Cuál es más barata?

**Criterio:** compara con las mismas condiciones. **Solución comentada:** A queda en 2,20 + 0,30 = 2,50; B es más barata por 0,05.

### 5. Caza de omisiones

Toma una tabla que solo tiene edición, diseño e imprenta. Añade cinco partidas probables y justifica cada una.

**Criterio:** cada partida tiene origen o se marca como estimación. **Pista:** recorre el camino del libro hasta que alguien lo lee y lo que pasa si vuelve.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| El costo se calcula solo con la imprenta | Se ven las facturas más visibles | Listar todas las tareas del original a la entrega |
| Los fijos se tratan como unitarios | Se reparte y se olvida | Mantener fijos aparte en la hoja |
| Se imprime más «porque sale barato» | Se mira el unitario impreso | Calcular por ejemplar vendido y por escenario |
| Las horas internas no existen | No generan factura | Asignarles valor o incluirlas en estructura, dicho |
| Cotizaciones que no se comparan | Especificaciones distintas | Usar la misma ficha técnica para todas |
| La reserva cubre cualquier descuido | Sin registro de su uso | Anotar en qué se gasta y revisar la estimación |

El error más extendido es el tercero, porque tiene apariencia de buena gestión. El costo por ejemplar más bajo se alcanza con la tirada más grande, y la pérdida, también. La comparación correcta incluye siempre cuántos ejemplares se espera vender.

## Autoevaluación

**1. ¿Qué pregunta permite distinguir un costo fijo de uno variable?**

<details><summary>Respuesta</summary>

Si cambia al imprimir o vender un ejemplar más. Si no cambia, es fijo respecto de la tirada; si cambia, es variable.

</details>

**2. ¿Por qué un fijo puede ser distinto entre libros y seguir siendo fijo?**

<details><summary>Respuesta</summary>

Porque depende de las características del libro, como extensión o ilustraciones, pero no de cuántos ejemplares se impriman.

</details>

**3. ¿Qué dice y qué no dice el costo por ejemplar de la tabla?**

<details><summary>Respuesta</summary>

Dice cuánto cuesta cada ejemplar impreso si se reparte el total. No dice cuánto cuesta cada ejemplar vendido ni si la tirada se venderá.

</details>

**4. ¿Cuándo tiene sentido vender por debajo del precio de librería?**

<details><summary>Respuesta</summary>

Cuando el precio cubre el costo marginal y la regalía y deja contribución, y la venta no sustituye ventas de mayor precio ni perjudica acuerdos existentes.

</details>

**5. ¿Qué es el prorrateo y qué riesgo tiene?**

<details><summary>Respuesta</summary>

Es repartir costos estructurales entre títulos con un criterio. El riesgo es que la rentabilidad aparente dependa de ese criterio y se manipule.

</details>

**6. ¿Qué debe incluir una especificación de imprenta?**

<details><summary>Respuesta</summary>

Formato, páginas, papeles, tintas, encuadernación, acabados, tirada, plazo, entrega, pago y pruebas, con la fecha y vigencia de la oferta.

</details>

**7. ¿Qué costos suelen aparecer después de publicar?**

<details><summary>Respuesta</summary>

Almacenaje, devoluciones, deterioro, comisiones de cobro, envíos y correcciones para reimpresiones.

</details>

**8. ¿Qué hace distinto a un costo escalonado?**

<details><summary>Respuesta</summary>

Se mantiene igual dentro de un rango de cantidad y salta al superarlo, como el espacio de almacén que se alquila por módulos.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Costo fijo del título | fixed title cost | Gasto de un libro que no cambia con la tirada. |
| Costo variable | variable cost | Gasto que crece con cada ejemplar impreso o vendido. |
| Costo marginal | marginal cost | Costo adicional de producir un ejemplar más. |
| Costo estructural | overhead | Gasto que sostiene la empresa y no pertenece a un título. |
| Prorrateo | allocation | Reparto de un costo común con un criterio convencional. |
| Cotización | quote | Oferta de precio para una especificación, con vigencia. |
| Reserva de imprevistos | contingency | Cantidad prevista para gastos no identificados. |
| Impresión bajo demanda | print on demand | Producción de ejemplares cuando se piden, sin gran tirada. |

## Evidencia y criterio de aceptación

El artefacto es `costos.csv` con su resumen: tabla de costos de un título con fijos, variables y costo por ejemplar en tres tiradas.

Lista de verificación:

- Cada partida tiene tipo, monto, origen y fecha.
- Hay costos fijos, variables y, al menos, una nota sobre estructura.
- Tres tiradas calculadas con fórmulas.
- Se incluyen cortesías, logística y una reserva justificada.
- La lectura distingue costo por ejemplar impreso y por vendido.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Completitud | Solo edición e imprenta | Todas las etapas | Además, cortesías y devoluciones |
| Trazabilidad | Cifras sin origen | Origen y fecha | Cotizaciones con la misma especificación |
| Lectura | «Más tirada es mejor» | Compara unitarios | Analiza cuánto se vendería en cada caso |

## Límites

La clase trata costos de producción y su logística básica. No explica cómo registrar contablemente el inventario; existe una norma internacional de contabilidad, la NIC 2, que regula la medición de inventarios para quienes aplican esas normas, y la contabilidad concreta depende de la jurisdicción y del profesional que la lleve. Tampoco cubre impuestos, aranceles de importación ni conversión de monedas.

Las cifras de imprenta, honorarios y logística del ejemplo son inventadas. Los precios reales cambian con el mercado del papel, la energía, la moneda y el proveedor, por lo que cada cotización debe fecharse. No uses cifras de una inteligencia artificial como si fueran cotizaciones; si la usas para ordenar la tabla, verifica cada fórmula.

Sobre ética y trabajo: reducir costos pagando por debajo de lo acordado o pidiendo trabajo no remunerado no es eficiencia. Sobre sostenibilidad: el papel certificado y la tirada ajustada pueden cambiar costos; si es un criterio de la casa, inclúyelo en la especificación. Sobre accesibilidad: un libro electrónico estructurado y texto alternativo tienen un costo que conviene prever desde el inicio.

### ¿Cuento mis propias horas si soy autora y editora?

Para decidir, sí: tu tiempo tiene un valor alternativo. Puedes mostrar dos cifras, con y sin horas, y decir cuál usas para la decisión.

### ¿Cuándo tiene sentido reimprimir poco y a menudo?

Cuando las ventas son lentas pero constantes y el almacenaje o el dinero inmovilizado pesan más que el ahorro por tirada grande. El costo por ejemplar de una tirada de 200 será mayor, pero se gasta menos cada vez y se corre menos riesgo de que sobren libros. Hay que comparar el costo total de varias tiradas pequeñas, incluidos sus arranques y envíos, con el de una sola grande y su almacén. La impresión bajo demanda lleva esa idea al extremo, con calidad y acabados que conviene revisar en una muestra física antes de decidir.

### ¿Y si la cotización llega en otra moneda?

Conviértela con un tipo de cambio anotado y fechado, y prueba qué pasa si varía un 10 %. Suma además transporte, seguro y los derechos de importación que correspondan, que dependen de la ley aplicable. Una oferta barata en origen puede dejar de serlo cuando llega a tu bodega, y un retraso en la frontera puede costar más que el ahorro si el libro tenía una fecha de venta que no se podía mover.

## Fuentes

- IFRS Foundation, NIC 2 Inventarios, https://www.ifrs.org/issued-standards/list-of-standards/ias-2-inventories/. Qué respalda: que el costo del inventario incluye compra, transformación y otros costos para ponerlo en condición y ubicación actuales, y que se mide al menor entre costo y valor neto realizable (oficial, consultada el 2026-12-26).
- Charles T. Horngren, Srikant M. Datar y Madhav V. Rajan, *Contabilidad de costos*, Pearson. Qué respalda: la distinción entre costos fijos, variables, marginales e indirectos (sugerida, no consultada en esta versión).
- Albert N. Greco, Clara E. Rodríguez y Robert M. Wharton, *The Culture and Commerce of Publishing in the 21st Century*, Stanford University Press. Qué respalda: la estructura de costos en la edición (sugerida, no consultada en esta versión).
- *Pocket Pal*, guía de producción gráfica publicada por International Paper. Qué respalda: términos de impresión, papel y encuadernación usados en una especificación (sugerida, no consultada en esta versión).
- John B. Thompson, *Merchants of Culture*, Polity Press. Qué respalda: el peso de la producción y los descuentos en la economía del libro (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Esta clase detalla las cuentas rápidas de Selección de títulos y análisis de viabilidad. Las especificaciones se relacionan con lo visto en producción editorial, y los encargos a proveedores, con Contratación de freelancers y proveedores. El cuándo de cada pago vuelve en Flujo de caja editorial y el almacenaje, en Gestión de inventario y devoluciones.

El siguiente paso es Precio de venta y márgenes. Ya sabes cuánto cuesta el libro; ahora verás qué parte del precio llega a la editorial, cuánto puede aceptar el mercado y qué margen queda de verdad. Lleva tu tabla de tres tiradas.

---

<div align="center">

**[← Clase 37.03](../../37/03/README.md) · [📘 Bloque 37](../../../partes/37-la-editorial-como-empresa.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 37.05 →](../../37/05/README.md)**

[⏮ Bloque 36](../../../partes/36-propiedad-intelectual-y-derechos.md) · [Bloque 38 ⏭](../../../partes/38-direccion-y-gerencia-editorial.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
