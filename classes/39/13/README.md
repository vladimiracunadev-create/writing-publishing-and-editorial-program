<div align="center">

# 📗 Clase 39.13 — Gestión de stock y reimpresiones

**Bloque 39 · Cadena de suministro, distribución y ventas · clase 13 de 16**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 39.12](../../39/12/README.md) · [📘 Bloque 39](../../../partes/39-cadena-de-suministro-distribucion-y-ventas.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 39.14 →](../../39/14/README.md)**

[⏮ Bloque 38](../../../partes/38-direccion-y-gerencia-editorial.md) · [Bloque 40 ⏭](../../../partes/40-marketing-del-libro-y-comunidad.md)

</div>

---

**Roles que más usan esta parte:** [Gerente comercial y de ventas](../../../roles/gerente-comercial-ventas.md) · [Especialista en preprensa y producción gráfica](../../../roles/especialista-preprensa.md) · [Analista de datos editoriales](../../../roles/analista-datos-editoriales.md) · [Librero/a](../../../roles/librero.md) · [Organizador/a de ferias y festivales](../../../roles/organizador-ferias-festivales.md)

## Antes de empezar

En Precios fijos y políticas de descuento calculaste el piso de cada venta. En Consignación, devolución y descuentos viste que lo enviado no es lo vendido y en Logística y almacenaje que guardar cuesta. Ahora juntas las tres cosas para una pregunta que parece sencilla y es de las que más dinero mueve: ¿cuántos ejemplares tengo, cuántos necesito y cuándo debo pedir más?

El caso sigue siendo *Huertos en poco espacio*, de la editorial ficticia Faro Chico. Tiene 1.000 ejemplares de primera tirada, y después de ocho meses quedan menos de los que parece. La imprenta tarda varias semanas y la primavera se acerca. Los números de la clase son de ejercicio.

Vas a producir `control-stock.csv` y su explicación: una tabla de control de stock de un título con punto de reimpresión y justificación. Necesitas una hoja de cálculo y, si es posible, ventas mensuales reales de algún título o las simuladas aquí.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Distinguir existencias físicas, disponibles, comprometidas y en tránsito.
2. Calcular rotación y cobertura con ventas netas.
3. Determinar un punto de reimpresión a partir de demanda, plazo y colchón.
4. Comparar tirada grande, tiradas cortas e impresión bajo demanda con sus costos.
5. Registrar conteos y diferencias y conciliar con los reportes.
6. Decidir qué hacer con un título que no rota, incluido no reimprimirlo.

## Por qué importa

Quedarse sin libros justo cuando la demanda sube es perder ventas que quizá no vuelvan: la librería pide, no llega y ofrece otro título. Sobrar es lo contrario: dinero encerrado en cajas que se dañan y terminan saldadas o destruidas. Entre los dos errores hay una zona razonable que no se encuentra por intuición, sino con un registro simple y una regla.

Además, la impresión tiene un plazo. Cuando te das cuenta de que se acaban, ya es tarde si la imprenta tarda cinco semanas. El punto de reimpresión existe para avisarte antes.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Existencias | Lo que hay, dónde y en qué estado | Base de toda decisión |
| Cobertura | Meses que dura el stock al ritmo actual | Indica urgencia |
| Punto de pedido | Umbral que dispara la decisión | Evita quedarse corto |
| Tirada | Cantidad y costo por unidad | Equilibra costo y riesgo |
| Conciliación | Comparar registro con conteo | Evita decidir con datos falsos |

## La idea, paso a paso

### El dinero que está en las cajas

Antes de las definiciones, conviene entender qué representa una caja en la bodega. Cada ejemplar impreso es dinero que salió de la cuenta y todavía no volvió. Mil ejemplares a 3.000 u.m. son 3.000.000 que no se pueden usar para pagar al corrector del próximo libro. Además, esas cajas ocupan espacio, se pueden dañar y envejecen: un libro con datos o precios antiguos pierde valor aunque el papel esté intacto.

Por eso gestionar stock no es una tarea de bodega, sino de finanzas y de oferta a la vez. Preguntar cuántos quedan es preguntar cuánto dinero está dormido, cuánto tiempo falta para quedarse sin producto y si conviene gastar más. La respuesta afecta al catálogo entero, porque lo que se imprime de un título no se puede imprimir de otro.

También afecta a quienes venden. Una librería que no encuentra el libro cuando lo necesita pierde una venta y quizá deja de pedirlo; un distribuidor con demasiadas cajas cobrará almacenaje o las devolverá. El control de existencias es, en el fondo, una forma de cumplir promesas a toda la cadena.

### Qué se llama stock

El **stock** o existencias son los ejemplares que una editorial tiene para vender, con su ubicación y estado. Parece evidente y esconde distinciones importantes. Las **existencias físicas** son lo que se puede contar en una bodega. Las **disponibles** son las que se pueden vender ya: físicas menos las apartadas para pedidos, preventas, ferias o compras comprometidas, y menos las dañadas. Las **en consignación** están en tiendas, propias en términos del acuerdo pero fuera de tu alcance inmediato. Las **en tránsito** viajan entre puntos.

Para *Huertos*, supón que el registro dice 340 en la oficina, 80 en el distribuidor y 120 en consignación en viveros y librerías. No tienes 540 para vender mañana. Si 50 están reservados para una compra institucional y 10 están rayados, lo disponible en la oficina es 280.

### Por qué un mismo libro está en muchos sitios

El recorrido que dibujaste en Cadena del libro: autor a lector reparte los ejemplares. Cada ubicación tiene su propio dueño del dato: tú sabes lo que hay en tu oficina; el distribuidor, lo de su bodega; la tienda, lo de sus estantes. Cuando alguien pregunta cuántos libros quedan, la respuesta correcta casi siempre es una suma con fechas: «en oficina, 280 al día de hoy; en el distribuidor, 80 según su informe del mes pasado; en tiendas, unas 120 según nuestro último contacto».

Esa mezcla de fechas es inevitable. Lo importante es anotarlas, porque un dato de hace dos meses sobre una tienda con buena venta puede ya no ser cierto. Una hoja con una columna «actualizado el» evita creer que se sabe más de lo que se sabe.

También hay ejemplares que no están para vender aunque existan: el que se guarda como muestra, el depósito legal donde la ley lo exija, los de prensa entregados y no devueltos, los que se reservan para premios o la autora según contrato. Decídelos al recibir la tirada y regístralos como salidas con su razón.

### La ecuación de existencias

Cada periodo cumple una igualdad: stock final igual a stock inicial, más entradas, menos salidas. Las entradas son reimpresiones y devoluciones reingresadas; las salidas son ventas, envíos a canales, regalos, muestras y bajas por daño. Si el conteo físico no coincide con la ecuación, hay una diferencia que explicar. Llevar esta cuenta por título y periodo es la base de todo lo demás.

Cuidado con las devoluciones. Entran de nuevo solo si se revisan y están vendibles. Contarlas automáticamente como stock bueno infla las existencias.

### Cómo reingresar una devolución

Cuando vuelve una caja, no pases su contenido al stock sin mirar. Cuenta, compara con el aviso de devolución, revisa cubierta, esquinas, lomo, páginas y marcas de precio o etiquetas. Clasifica en tres grupos: **vendible**, que vuelve al disponible; **reacondicionable**, que necesita limpiar o quitar una etiqueta; y **no vendible**, que se separa. Anota cantidades y causa.

Con ese registro aprendes dos cosas. Una, cuánto del retorno se pierde de verdad. Otra, si hay un problema repetido, como cajas mal cerradas o una tienda que devuelve ejemplares muy manipulados. El primero cambia tu cálculo de margen; el segundo, tu conversación con el proveedor.

Los no vendibles necesitan destino: reclamo si hay responsable, venta como defectuoso si la ley lo permite, donación o reciclaje. Dejarlos en una esquina ocupa espacio, se mezclan con los buenos y falsean el conteo.

### Ventas netas y promedio

La demanda se estima con **ventas netas**, ventas menos devoluciones, por periodo. Un promedio de los últimos seis meses es un punto de partida, pero esconde dos cosas: la **estacionalidad**, meses que venden más, y los **eventos**, una campaña o una compra institucional que no se repetirá. Marca esos meses y calcula el promedio con y sin ellos.

Para *Huertos* supongamos ventas netas mensuales de 40, 45, 70, 90, 60 y 55 en los últimos seis meses, con la primavera en el centro. El promedio es 60. Con solo seis datos, la cifra es frágil: dilo.

### Demanda que no se ve

Las ventas registran lo que se vendió, no lo que se quiso comprar. Si el libro estuvo agotado tres semanas, ese mes mostrará menos ventas de las que habría habido. Usar ese número para decidir la tirada lleva a repetir el agotamiento. Anota los periodos sin stock y trátalos como datos incompletos. Las consultas de librerías, pedidos pendientes y mensajes de lectores son señales de demanda no atendida, imperfectas pero útiles.

Ocurre lo contrario con una compra grande de una sola vez, como la institucional de la clase Ventas institucionales y compras públicas: infla el promedio y no se repetirá el mes que viene. Sácala del promedio habitual y anótala aparte. Si hay indicios de que habrá otra, trátala como un escenario y no como base.

Cuando tengas un título parecido con más historial, puedes mirar su forma: cuánto cayó tras el lanzamiento y cómo se comporta por temporada. No copies las cifras; usa la forma como hipótesis y corrígela con tus ventas.

### Cobertura y rotación

La **cobertura** es cuánto dura lo disponible al ritmo actual: disponible dividido por venta media. Con 360 ejemplares disponibles, entre oficina y distribuidor, y 60 al mes, hay seis meses. La **rotación** mide cuántas veces se renueva el stock en un periodo: ventas anuales divididas por stock medio. Si vende 720 al año con un stock medio de 450, rota 1,6 veces.

Ninguna cifra es buena por sí sola. Seis meses de cobertura puede ser mucho para un título estacional que se agota en primavera y poco para un fondo de venta lenta con reimpresión difícil.

### El plazo de reposición

El **plazo de reposición** es el tiempo entre decidir y tener el libro disponible donde se vende. Suma actualizar archivos y corregir erratas, cotizar, aprobar, imprimir, transportar, recibir y que el distribuidor registre. La promesa de la imprenta es solo una parte. Mide lo real: la última vez, ¿cuánto tardó de principio a fin?

Si el papel escasea o la imprenta tiene carga de temporada, el plazo crece. Prevé una banda, por ejemplo entre cinco y siete semanas, y usa la más larga para decidir en épocas de riesgo.

### El punto de reimpresión

El **punto de reimpresión** o de pedido es el nivel de disponibilidad en el que hay que decidir, porque si esperas más el libro se agotará antes de que llegue la nueva tirada. Se calcula como demanda durante el plazo más un **colchón** o stock de seguridad.

Con 60 ejemplares al mes y un plazo de 1,5 meses, la demanda durante el plazo es 90. Si el colchón es de 40, el punto es 130. Cuando lo disponible baje de 130, se activa la decisión. El colchón cubre variaciones de demanda y atrasos: ¿cuánto más venderías en un mes fuerte, o cuánto si la imprenta tarda dos meses? Con 90 en el mes fuerte, el plazo de 1,5 meses exige 135, y el punto sube a unos 175 si mantienes los 40.

![Secuencia de cinco pasos para decidir una reimpresión: contar existencias, medir ventas, estimar plazo, comparar con el punto de pedido y decidir cantidad](../../../assets/diagramas/clases/39-13-1.svg)

La secuencia muestra que el umbral se compara con lo disponible y no con lo que figura en la bodega. Sostiene que la decisión se toma antes de agotar. No sirve sola para estrenos sin historia de ventas, donde el plan se apoya en hipótesis y seguimiento semanal.

### Cuando el plazo también varía

El colchón protege contra dos incertidumbres a la vez: que se venda más y que la reposición tarde más. Conviene separarlas para saber cuál pesa. Si la demanda es estable pero la imprenta se retrasa a veces, el colchón debe cubrir semanas extra de venta normal. Si la imprenta es puntual pero las ventas saltan, debe cubrir el salto.

Una tabla de dos entradas lo hace visible: demanda normal o alta en las columnas, plazo normal o largo en las filas. Con 60 o 90 ejemplares al mes y 1,5 o 2,25 meses, los cuatro resultados son 90, 135, 135 y 203, redondeando. El punto de reimpresión de 147 cubre los tres primeros y no el peor. Si ese peor caso es plausible en tu temporada, sube el umbral o acuerda con la imprenta un plazo prioritario.

La tabla también ayuda a conversar con quien imprime. Preguntar cuánto tardaría una entrega parcial urgente, o si puede reservar papel, puede reducir el peor escenario sin aumentar el inventario. Toda respuesta se anota con su fecha, porque las capacidades de un proveedor cambian.

### La estacionalidad cambia el umbral

El punto de reimpresión no es fijo. Antes de la primavera la demanda sube, así que conviene calcularlo con la venta esperada de la temporada. Después baja. Un calendario anual con el umbral de cada mes es más útil que un número único. Sin historial, pregunta a tus librerías y usa las fechas conocidas del tema, marcando que son supuestos.

### Cómo elegir el colchón

El colchón no tiene una fórmula única para una editorial pequeña. Se decide preguntando qué pasa si fallan los supuestos. ¿Cuánto más venderías en un buen mes? ¿Cuánto se atrasa la imprenta en sus peores entregas? ¿Cuánto cuesta quedarse sin libro, en ventas y en relación con las librerías? ¿Cuánto cuesta guardar ese excedente?

Un método práctico: toma la venta del mes más fuerte que hayas visto, multiplícala por el plazo más largo que hayas sufrido y resta la demanda promedio en el plazo habitual. Con 90 de venta fuerte y un plazo largo de 1,75 meses, son 157; menos 90 del caso normal, el colchón sería 67. Comparado con el de 40, protege más y obliga a tener más dinero en papel. Es una decisión, no una verdad, y conviene revisarla tras cada temporada.

### Cuánto reimprimir

Decidido que hay que actuar, la pregunta es la cantidad. La imprenta cobra **costos fijos** de preparación y costos por unidad. Con más ejemplares, el fijo se reparte y el unitario baja; a cambio, aumentan el dinero inmovilizado, el almacenaje y el riesgo de que no se vendan.

Ejemplo de ejercicio: preparar la máquina cuesta 250.000 y cada ejemplar, 2.500. Imprimir 200 cuesta 750.000, 3.750 por unidad; 500, 1.500.000, 3.000 por unidad; 1.000, 2.750.000, 2.750 por unidad. Pasar de 500 a 1.000 ahorra 250 por ejemplar, 125.000 en los primeros 500, pero exige 1.250.000 más y meses de almacenaje.

Existe una fórmula clásica de **lote económico** que busca el equilibrio entre el costo fijo de pedir y el de guardar. La cantidad es la raíz de dos por la demanda anual por el costo de pedido, dividida por el costo de guardar un ejemplar un año. Con 720 de demanda, 250.000 de costo fijo y 720 de almacenaje anual por ejemplar, da unos 707. Es una guía que supone demanda constante y costos estables, cosa que un libro rara vez cumple. Úsala para saber el orden de magnitud y ajusta.

### Tiradas cortas, bajo demanda o nada

![Comparación entre tirada grande, tirada corta repetida e impresión bajo demanda según costo unitario, inventario y riesgo](../../../assets/diagramas/clases/39-13-2.svg)

La comparación recuerda que hay tres caminos además de elegir un número. La conclusión es que el costo unitario más bajo no es el costo total más bajo cuando los ejemplares no se venden. No todos los libros admiten impresión bajo demanda: el color, el formato o la calidad pueden impedirlo. La clase POD versus tirada, de Autopublicación y plataformas online, desarrolla la comparación.

No reimprimir es también una decisión legítima: si la demanda bajó, si hay una edición nueva en preparación o si los derechos se acaban. Comunícalo a canales y lectores para que no lo sigan pidiendo.

### Calcular con varias cantidades

Antes de decidir, arma una tabla con dos o tres cantidades y compara lo que de verdad cambia. Supón las del ejercicio: 300, 500 y 1.000. Con costo fijo de 250.000 y 2.500 por ejemplar, cuestan 1.000.000, 1.500.000 y 2.750.000, o 3.333, 3.000 y 2.750 por unidad. Con 60 ventas al mes, duran cinco, algo más de ocho y casi diecisiete meses, sin contar lo que ya queda.

Ahora suma el almacenaje, por ejemplo 720 al año por ejemplar en promedio. El stock medio de una tirada es, aproximadamente, la mitad: 150, 250 y 500. El costo anual de guardar sería 108.000, 180.000 y 360.000. La tirada de 1.000 ahorra en el unitario y paga más en espacio y en dinero quieto. Y si la demanda cae a 30 al mes, tardará casi tres años en venderse.

Una regla prudente para un título incierto es preferir la cantidad que cubra hasta la próxima decisión con holgura, no la que cubra todo lo que sueñas vender.

### Antes de reimprimir: qué revisar

Revisa los **derechos**: que sigan vigentes y que la autora no tenga condiciones sobre reimpresiones. Reúne las **erratas** y actualiza la página de créditos, el precio y los datos. Decide si es la misma edición o una nueva; una nueva con cambios sustantivos necesita otro identificador. Confirma papel y acabado, pide prueba si cambió la imprenta y anota la nueva tirada en el registro.

![Cuatro cuadrantes que cruzan demanda estable o incierta con plazo de reposición corto o largo](../../../assets/diagramas/clases/39-13-3.svg)

El cuadro ordena cuánto cuidado exige un título según dos fuentes de riesgo. Sostiene que la regla de reposición debe adaptarse al título y no ser única para el catálogo. No asigna cantidades: esas se calculan con los datos.

### El calendario de la reimpresión

Escribe las fechas de una reimpresión como se escribe las de un lanzamiento. Semana uno: confirmar el disponible con un conteo, reunir erratas y revisar derechos. Semana dos: actualizar archivos, página de créditos y precio; pedir cotización. Semana tres: aprobar presupuesto y prueba si corresponde; pagar el anticipo. Semanas cuatro a seis: fabricación. Semana siete: transporte, recepción, conteo y alta en el distribuidor. Cada línea lleva un responsable.

El calendario revela dependencias que la promesa de la imprenta oculta. Si la autora debe aprobar correcciones y está de viaje, el plazo empieza cuando responde. Si el distribuidor tarda en registrar ingresos, hay una semana más antes de que las librerías puedan pedir. Compara al final las fechas reales con las previstas y usa las reales la próxima vez.

Comunica durante el proceso. Si habrá un periodo sin libro, avisa a las librerías con la fecha estimada, ofrece reservar pedidos y no prometas lo que dependa de un tercero. Un librero que sabe que en tres semanas habrá ejemplares puede esperar; uno que descubre el vacío al pedir, no.

### Conteo y conciliación

El registro se desvía de la realidad: un ejemplar regalado sin anotar, una devolución sin revisar, un envío duplicado. Haz un **inventario físico** periódico, al menos una o dos veces al año, y conteos parciales de los títulos que más se mueven. Ante una diferencia, anota cantidad, causa probable y acción. No la borres ajustando el número sin explicación.

Compara también con el reporte del distribuidor. Si ellos dicen 80 y tú 100, averigua antes de pedir más.

### Cómo justificar la decisión ante otra persona

La tabla termina en una decisión que alguien debe aprobar: la socia, quien administra el dinero o tú mismo dentro de unos meses. Una buena justificación cabe en pocas líneas y contiene cinco datos. Cuánto hay disponible y a qué fecha. Cuánto se vende y con qué periodo se calculó. Cuánto tarda reponer y de dónde sale ese plazo. Qué cantidad se propone, cuánto cuesta y en cuánto tiempo se espera vender. Y qué pasaría si la venta fuera la mitad o el doble.

Para *Huertos*, la nota podría decir: «Disponibles 280 al cierre de mayo; venta media de 68 en tres meses; plazo de seis a siete semanas según la última tirada. No se pide hoy. Se pedirá cotización de 500 si a fines de julio quedan menos de 200. Con venta a la mitad, lo actual alcanza hasta después de la primavera; con el doble, no llega a la temporada y habría que adelantar la decisión a junio». Esa última frase obliga a mirar los escenarios antes de que ocurran y da una señal clara para actuar.

### Más de un título

Con un catálogo, la atención no alcanza para todos por igual. Una clasificación simple ayuda: los pocos títulos que concentran la mayor parte de las ventas se revisan cada semana o quincena; los intermedios, cada mes; y los de venta lenta, cada trimestre. La idea, conocida como análisis ABC, reparte la vigilancia según importancia, sin descuidar títulos que, aunque vendan poco, son clave por razones de catálogo o de compromiso.

La clasificación se hace con un criterio claro, por ejemplo ventas netas o margen de los últimos doce meses, y se revisa porque los libros cambian de grupo. Un título que sube por una mención pública puede pasar en una semana de la revisión trimestral a la semanal. Define quién mira y qué señal obliga a actuar, para que no dependa de que alguien se acuerde.

### Errores de registro que se repiten

Algunos fallos aparecen en casi cualquier editorial pequeña y conviene prevenirlos con reglas concretas. El ejemplar que sale «un momento» para mostrar y no vuelve: regla, toda salida se anota, aunque sea temporal, con nombre y fecha de retorno. La venta en efectivo en un evento que se anota en un papel suelto: regla, se traspasa a la tabla el mismo día. La caja abierta de la que todos sacan: regla, una sola caja abierta por título y se cuenta al cerrarla. El envío que se prepara y se cancela: regla, el estado del pedido se actualiza antes de guardar el libro.

Ninguna de estas reglas exige programas especiales. Exige que quien mueve un libro lo diga, y que haya un lugar único donde decirlo. Si varias personas usan la misma hoja, acuerden quién la modifica o usen un formulario que añada filas sin borrar las anteriores, porque una celda sobrescrita no deja rastro. Guarda una copia mensual: cuando algo no cuadre, poder comparar con el mes anterior ahorra horas de memoria y discusiones.

### Cuando sobra

Las señales de sobrante son cobertura de más de un año, ventas en caída y espacio lleno. Las opciones son promocionar, mover ejemplares a canales donde rotan, ofrecer paquetes, vender con descuento si la ley lo permite, donar, saldar o reciclar. Antes de destruir, revisa contratos y considera el impacto. La decisión se anota para que la siguiente tirada sea más prudente.

### Cuando los números contradicen la intuición

A veces quien conoce el libro cree que se venderá mucho y la tabla dice que no. Ninguna de las dos cosas es infalible. La intuición puede saber de una aparición en un medio que todavía no aparece en las ventas; la tabla puede recordar tres meses flojos que la intuición ya olvidó. La salida no es elegir una, sino escribir la razón de cada una y decidir un tamaño de apuesta acorde.

Si la apuesta optimista se basa en una campaña concreta, pide una tirada que la cubra y prevé qué harás si no llega. Si se basa en una sensación, imprime lo que sostienen los datos y revisa pronto. Después compara lo que ocurrió con lo que cada uno dijo, sin reproches, para ajustar la próxima vez. Ese registro es la mejor manera de que el juicio de la editorial mejore con los años.

## Ejemplo guiado

### Caso 1: la tabla de control de Huertos

Ficticio.

| Mes | Stock inicial | Entradas | Salidas netas | Stock final |
| --- | --- | --- | --- | --- |
| Marzo | 660 | 0 | 90 | 570 |
| Abril | 570 | 0 | 60 | 510 |
| Mayo | 510 | 10 | 55 | 465 |

Las 10 entradas de mayo son devoluciones revisadas y vendibles.

**Lectura.** De los 465, hay 50 reservados para una compra, 120 en consignación y 15 dañados: disponibles, 280.

**Cálculo.** Venta media de los últimos tres meses: 68. Plazo, 1,5 meses; demanda en plazo, 102. Colchón, 45. Punto de reimpresión, 147. Cobertura, 280 entre 68, unos 4,1 meses.

**Decisión.** No hay que pedir hoy. Se programa revisión en un mes, con una alerta: en septiembre empieza la temporada y se espera mayor venta. Si a fines de julio lo disponible baja de 200, se pide cotización de 500.

### Caso 2: la cotización

Muestra ficticia del mensaje a la imprenta:

> «Necesitamos cotizar una reimpresión de *Huertos en poco espacio*, mismas especificaciones que la primera tirada, en 300 y en 500 ejemplares, con plazo de entrega en nuestra oficina y en la bodega del distribuidor. Enviaremos archivos corregidos antes del viernes. Indiquen vigencia del precio».

La solicitud pide dos cantidades para comparar y fija plazo y vigencia, que son los datos que la decisión necesita.

### Caso 3: la diferencia de 23 ejemplares

Ficticio. El conteo de junio encuentra 257 disponibles cuando el registro dice 280.

**Paso 1, no ajustar todavía.** Se vuelve a contar, incluidas cajas abiertas y muestras.

**Paso 2, buscar salidas sin registrar.** Se revisan pedidos, el cuaderno de la feria y los mensajes. Aparecen 12 ejemplares llevados a un taller y vendidos sin anotar en la tabla, con su dinero recibido.

**Paso 3, buscar devoluciones y daños.** Tres ejemplares rayados estaban en la caja de no vendibles sin baja. Cinco se entregaron a prensa y a la autora sin registrar.

**Paso 4, cierre.** Quedan tres sin explicación. Se registran como diferencia, con fecha, y se cambia la práctica: toda salida se anota en el momento, con una casilla de motivo.

El ajuste es: menos 12 de venta, menos 3 de baja, menos 5 de cortesía y menos 3 de diferencia, 23 en total. El saldo correcto es 257, y el punto de reimpresión se recalcula con él. La diferencia sin explicar es pequeña, pero muestra dónde se pierde el control.

La lectura del conteo también debe compartirse con quien mueve los libros, no solo con quien lleva la contabilidad. Explicar qué se encontró y qué cambia en la rutina evita que la corrección quede como reproche y que el mismo descuido vuelva en el siguiente evento.

## Práctica

### Taller: tabla de control con punto de reimpresión

**Materiales.** Ventas mensuales de un título, reales o las de la clase; hoja de cálculo; cotización de imprenta o supuestos.

**Tiempo.** Unos 100 minutos.

1. **Columnas (15 min).** Mes, stock inicial, entradas, salidas, stock final, reservas, consignación, dañados, disponible.
2. **Fórmulas (20 min).** Que el stock final se calcule solo.
3. **Demanda (15 min).** Promedio con y sin eventos.
4. **Umbral (20 min).** Plazo, colchón y punto, justificados.
5. **Cantidad (20 min).** Dos o tres opciones con costo total y unitario.
6. **Calendario (10 min).** Revisiones y alertas de temporada.

**Entregables.** `control-stock.csv` y `justificacion-stock.md`.

### Comprobación

Cambia las ventas de un mes y verifica que el punto, la cobertura y la alerta se actualizan.

## Ejercicios

### 1. Disponible

Físicos 420, reservados 60, consignación 90 incluidos en los físicos, dañados 8.

**Criterio de aceptación:** cálculo. **Solución:** 262 si la consignación está dentro de los 420.

### 2. Punto de pedido

Ventas 45 al mes, plazo 2 meses, colchón 30.

**Criterio:** fórmula. **Solución:** 120.

### 3. Costo unitario

Fijo 200.000, variable 2.800, tiradas de 250 y 1.000.

**Criterio:** dos cifras. **Solución:** 3.600 y 3.000.

### 4. Cobertura estacional

Con 300 disponibles y un invierno de 20 al mes frente a una primavera de 100, ¿qué dirías?

**Criterio:** no promediar sin más. **Solución comentada:** en invierno son 15 meses y en primavera 3; hay que usar la venta del periodo que viene.

### 5. No reimprimir

Redacta el aviso a librerías de que no habrá reimpresión hasta la nueva edición.

**Criterio:** fecha y alternativa. **Pista:** no prometas fecha que no tienes.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| «Teníamos» libros que no están | Stock físico y disponible mezclados | Registrar reservas y consignación |
| Agotado en temporada | Sin punto de pedido | Calcular con plazo real y colchón |
| Cajas sin salida | Tirada guiada por el precio unitario | Comparar costo total y riesgo |
| Registro que no cuadra | Sin conteos | Inventario periódico |
| Devoluciones infladas | No se revisó el estado | Clasificar al reingresar |
| Reimpresión con erratas | No se consolidaron correcciones | Lista antes de aprobar |

El error más grave es decidir sobre un número falso: una diferencia no explicada entre registro y bodega convierte cualquier fórmula en adorno. El más costoso en dinero suele ser imprimir de más porque el unitario bajaba, sin preguntar en cuánto tiempo se venderían.

## Autoevaluación

**1. ¿Qué diferencia hay entre físico y disponible?**

<details><summary>Respuesta</summary>

El disponible resta lo reservado, comprometido, dañado y lo que no está al alcance para vender.

</details>

**2. ¿Cómo se calcula la cobertura?**

<details><summary>Respuesta</summary>

Disponible dividido por la venta media del periodo relevante.

</details>

**3. ¿Qué dispara el punto de pedido?**

<details><summary>Respuesta</summary>

Que la disponibilidad llegue al nivel que cubre la demanda durante el plazo más un colchón.

</details>

**4. ¿Por qué el costo unitario no basta?**

<details><summary>Respuesta</summary>

Porque una tirada grande inmoviliza dinero, cuesta guardar y puede no venderse.

</details>

**5. ¿Qué supone el lote económico?**

<details><summary>Respuesta</summary>

Demanda constante y costos estables; sirve como orientación y no como orden.

</details>

**6. ¿Qué revisas antes de reimprimir?**

<details><summary>Respuesta</summary>

Derechos, erratas, datos y precio, si es la misma edición, y especificaciones.

</details>

**7. ¿Cuándo es razonable no reimprimir?**

<details><summary>Respuesta</summary>

Si la demanda cayó, viene una edición nueva o terminan los derechos.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Existencias | stock | Ejemplares que se tienen para vender. |
| Disponible | available to sell | Lo que puede venderse de inmediato. |
| Cobertura | weeks or months of cover | Tiempo que dura el stock al ritmo de venta. |
| Rotación | stock turnover | Veces que se renueva el stock en un periodo. |
| Punto de pedido | reorder point | Nivel que activa la decisión de reponer. |
| Stock de seguridad | safety stock | Colchón ante variaciones y atrasos. |
| Lote económico | economic order quantity | Cantidad que equilibra costo de pedir y de guardar bajo supuestos. |
| Inventario físico | physical count | Conteo real de los ejemplares. |

## Evidencia y criterio de aceptación

El artefacto es `control-stock.csv` con `justificacion-stock.md`: tabla de control de stock de un título con punto de reimpresión y justificación.

Lista de verificación:

- La tabla cuadra por periodo con la ecuación de existencias.
- Se distingue físico, reservado, consignación, dañado y disponible.
- La demanda usa ventas netas y señala eventos y temporada.
- El punto de pedido declara plazo y colchón.
- Se comparan al menos dos cantidades de reimpresión.
- Hay fechas de revisión y conteo.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Registro | Solo stock final | Movimientos completos | Conciliado con conteo |
| Umbral | Sin razón | Calculado | Estacional y con escenarios |
| Decisión | Intuitiva | Justificada | Con alternativas y revisión |

## Límites

La clase usa métodos sencillos de inventario. No cubre modelos estadísticos de pronóstico ni gestión de grandes catálogos. Los costos, plazos y ventas son inventados. La valoración contable del inventario y su tratamiento tributario tienen reglas propias; consulta a un profesional.

En contratos, las reimpresiones y saldos pueden tener cláusulas; no es asesoría legal. En sostenibilidad, imprimir de menos y reponer puede reducir desperdicio, aunque aumente transportes; hay que mirar ambos. Si usas inteligencia artificial para pronosticar, trata el resultado como hipótesis, revisa los datos de entrada y declara su uso.

### ¿Cada cuánto actualizo la tabla?

Las salidas, el mismo día; las ventas de canales, cuando llegue cada reporte; el cálculo de cobertura y punto de pedido, al menos una vez al mes y antes de cada temporada o campaña.

### ¿Con cuánta historia puedo confiar en el promedio?

Depende del título y de la estacionalidad. Pocos meses dan una señal débil; un año permite ver temporadas. Con menos, usa rangos.

### ¿Qué hago con los ejemplares de varias ediciones?

Sepáralos por identificador y marca las cajas con edición y tirada. Mezclar ediciones produce envíos equivocados y reportes que no se pueden conciliar. Decide qué se hace con la anterior antes de que llegue la nueva: venderla primero, saldarla o retirarla, respetando contratos y normas.

### ¿Qué hago si me agoto antes de lo previsto?

Primero, informa: a librerías, distribuidor y lectores, con una fecha estimada solo si la tienes confirmada. Segundo, reúne pedidos pendientes para dimensionar la demanda real, que hasta entonces no podías ver. Tercero, pide a la imprenta una entrega parcial o rápida y compara su costo con las ventas que perderías. Cuarto, mira si hay ejemplares en canales que no rotan y se pueden mover de forma acordada. Al cerrar el episodio, anota qué supuesto falló, el de demanda o el de plazo, y cambia el punto de reimpresión con esa información. Un agotamiento es caro, pero el dato que deja vale si se escribe.

### ¿Puedo dejar la decisión al distribuidor?

Puede aportar datos y alertas, y algunos ofrecen sugerencias de reposición. La decisión y el dinero siguen siendo de la editorial, que además conoce cosas que el distribuidor no ve, como la venta directa, los eventos, los derechos o una edición nueva en camino. Usa su información como una entrada más de tu tabla.

### ¿Debo reimprimir porque una librería pide?

No por un pedido aislado. Mira la demanda total, el disponible y si ese pedido se repetirá. Puede bastar mover ejemplares de otro canal.

## Fuentes

- Giles Clark y Angus Phillips, *Inside Book Publishing*, varias ediciones. Qué respalda: la gestión de tiradas y reimpresiones como decisión editorial (sugerida, no consultada en esta versión).
- John B. Thompson, *Merchants of Culture*, 2010. Qué respalda: el papel de las reimpresiones y del inventario en la economía de las editoriales (sugerida, no consultada en esta versión).
- Ford W. Harris, artículo clásico de 1913 sobre la cantidad económica de fabricación. Qué respalda: el origen de la fórmula de lote económico (sugerida, no consultada en esta versión).
- CERLALC, estudios sobre producción editorial en Iberoamérica. Qué respalda: contexto regional de tiradas (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Esta clase usa lo visto en Consignación, devolución y descuentos y en Logística y almacenaje, y se relaciona con POD versus tirada. El análisis de demanda se profundiza en el bloque Datos, analítica y economía editorial.

El siguiente paso es Datos de ventas: fuentes y uso. Tu tabla de stock depende de ventas netas que alguien informa tarde y en formatos distintos; allí aprenderás a reunirlas y a saber cuánto confiar en ellas.

---

<div align="center">

**[← Clase 39.12](../../39/12/README.md) · [📘 Bloque 39](../../../partes/39-cadena-de-suministro-distribucion-y-ventas.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 39.14 →](../../39/14/README.md)**

[⏮ Bloque 38](../../../partes/38-direccion-y-gerencia-editorial.md) · [Bloque 40 ⏭](../../../partes/40-marketing-del-libro-y-comunidad.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
