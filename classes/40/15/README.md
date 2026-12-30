<div align="center">

# 📗 Clase 40.15 — Trazabilidad y sostenibilidad logística

**Bloque 40 · Cadena de suministro, distribución y ventas · clase 15 de 16**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 40.14](../../40/14/README.md) · [📘 Bloque 40](../../../partes/40-cadena-de-suministro-distribucion-y-ventas.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 40.16 →](../../40/16/README.md)**

[⏮ Bloque 39](../../../partes/39-direccion-y-gerencia-editorial.md) · [Bloque 41 ⏭](../../../partes/41-marketing-del-libro-y-comunidad.md)

</div>

---

**Roles que más usan esta parte:** [Gerente comercial y de ventas](../../../roles/gerente-comercial-ventas.md) · [Especialista en preprensa y producción gráfica](../../../roles/especialista-preprensa.md) · [Analista de datos editoriales](../../../roles/analista-datos-editoriales.md) · [Librero/a](../../../roles/librero.md) · [Organizador/a de ferias y festivales](../../../roles/organizador-ferias-festivales.md)

## Antes de empezar

En Logística y almacenaje aprendiste lo que cuesta mover libros y en Gestión de stock y reimpresiones a decidir cuándo reponer. En Datos de ventas: fuentes y uso viste que los datos tienen dos fechas y una calidad. Ahora juntas esas tres ideas para dos preguntas relacionadas: ¿se puede saber de dónde vino y por dónde pasó cada lote?, y ¿se puede mover libros con menos daño al ambiente y a las personas?

El caso es ficticio. La editorial Faro Chico recibe una queja: varios ejemplares de *Huertos en poco espacio* tienen páginas mal pegadas. No sabe si es un defecto de toda la tirada o de algunas cajas. Además, en el último trimestre hizo muchos envíos pequeños, algunas devoluciones volvieron a cruzar la ciudad y un lote de ejemplares dañados fue a la basura. Las cifras de la clase son de ejercicio.

Vas a producir `propuesta-logistica.md`: una propuesta de mejoras logísticas con indicadores de impacto y trazabilidad. No necesitas sistemas caros: una hoja y un hábito.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar qué permite la trazabilidad y qué datos mínimos requiere.
2. Diseñar un código de lote y un registro que siga ejemplares desde la tirada hasta su destino.
3. Reconstruir el origen de un problema y acotar los ejemplares afectados.
4. Identificar las fuentes de impacto de la logística del libro y estimarlas con honestidad.
5. Proponer mejoras ordenadas por efecto y esfuerzo, con indicadores.
6. Comunicar los logros sin exagerar ni hacer afirmaciones que no puedas sostener.

## Por qué importa

Sin trazabilidad, un defecto se convierte en una crisis: no sabes qué retirar, así que retiras todo o no retiras nada. Sin datos de impacto, las buenas intenciones terminan en una frase en la contraportada que nadie puede comprobar. Y el libro, aunque pequeño, se mueve mucho: imprenta, bodega, distribuidor, tienda, devolución, otra bodega, a veces destrucción.

Reducir viajes innecesarios suele ahorrar dinero además de impacto. Ese es el punto de partida más honesto: mejoras concretas y medidas, no declaraciones.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Lote | Identifica un conjunto de ejemplares producidos o recibidos juntos | Permite acotar problemas |
| Registro | Enlaza entradas, movimientos y salidas | Base de la trazabilidad |
| Impacto | Transporte, materiales, devoluciones y excedentes | Muestra dónde actuar |
| Indicador | Medida definida y repetible | Permite comparar |
| Comunicación | Afirmaciones con evidencia | Evita el lavado verde |

## La idea, paso a paso

### Qué es la trazabilidad

**Trazabilidad** es la capacidad de reconstruir el recorrido de un producto, o de un grupo de productos, a partir de registros: de dónde vino, qué le pasó y a dónde fue. No requiere seguir cada ejemplar uno por uno. En el libro suele bastar seguir **lotes**: grupos que comparten origen, como una tirada o una entrega.

La trazabilidad tiene dos direcciones. **Hacia atrás**: este ejemplar defectuoso, ¿de qué tirada, imprenta y caja salió? **Hacia delante**: de ese lote, ¿qué ejemplares fueron a qué tiendas y compradores? Con ambas, puedes actuar con precisión.

### Para qué sirve saber por dónde pasó un libro

La trazabilidad parece un lujo hasta que hace falta. Sirve, al menos, para cinco cosas. Para **acotar un defecto** sin retirar todo. Para **reclamar** a la imprenta o al transportista con datos y no con impresiones. Para **explicar diferencias** de existencias, porque sabes qué salió y a dónde. Para **responder** a una institución que pide saber qué se entregó en cada establecimiento. Y para **medir**, porque sin registro de movimientos no hay de dónde calcular el impacto del transporte.

Ninguna requiere saber dónde está cada ejemplar en cada minuto. Requiere que, cuando algo cambia de manos, quede anotado lo suficiente para volver atrás. La pregunta de diseño es cuánto detalle vale su costo: registrar por ejemplar es caro y casi nunca necesario; registrar solo el total del año es inútil. El nivel de caja o de envío suele ser el punto razonable para una editorial pequeña.

### El ISBN no identifica el lote

El ISBN identifica una edición y un formato; todos los ejemplares de la primera y de la segunda tirada de la misma edición comparten el mismo número. Para distinguirlas necesitas otro dato: un **código de lote**, que puede ser simple, como FC-HUE-T1-2026, o la mención de tirada en la página de créditos, o una marca en la caja. Lo esencial es que sea único, que aparezca en el registro y, si es posible, en el objeto o su embalaje.

Los estándares de identificación y códigos de barras de **GS1** permiten, en otros sectores y en cadenas logísticas grandes, identificar bultos y pallets. Una editorial pequeña puede empezar con etiquetas propias y adoptar estándares cuando sus socios lo pidan.

### Cómo se relaciona con el control de stock

La tabla de la clase Gestión de stock y reimpresiones ya registra entradas y salidas. La trazabilidad le añade una pregunta a cada fila: ¿de qué lote? No necesitas un segundo sistema. Basta una columna de lote, otra de caja cuando corresponda y la disciplina de no sumar tiradas distintas en la misma línea.

Esa columna cambia lo que puedes responder. Con el stock sabes que quedan 280 ejemplares; con el lote sabes que 100 son de la primera tirada, con su precio antiguo en la cubierta, y 180 de la segunda. Puedes decidir vender primero los antiguos, separarlos si tienen erratas o saber cuáles reclamar. La regla de despachar primero lo que entró primero, conocida en bodega como FIFO, evita que las cajas más viejas queden al fondo para siempre, salvo que haya una razón para otro orden.

El cruce también descubre errores: si un envío dice llevar ejemplares de un lote que ya figura agotado, algo se anotó mal. Cuanto antes lo veas, más fácil es reconstruir qué salió realmente.

### Qué registrar

El registro mínimo de un lote tiene: código, identificador del título, imprenta, fecha, cantidad, materiales relevantes, documento de entrega; y luego cada movimiento, con fecha, cantidad, origen, destino, motivo y estado. Los estados posibles: en bodega, apartado, enviado, en consignación, devuelto, dañado, donado, reciclado, destruido.

La regla de oro es que las cantidades cierren: lo que entró es igual a lo que está más lo que salió. Si no cierra, hay un hueco, y el hueco se anota.

![Secuencia de seis eslabones que un lote de libros deja registrados desde la imprenta hasta el destino final de los ejemplares](../../../assets/diagramas/clases/40-15-1.svg)

La secuencia muestra los puntos donde el rastro puede cortarse. Sostiene que basta una etapa sin registrar para perder la capacidad de acotar un problema. No dice cuánto detalle hace falta: para una tirada pequeña, registrar por caja es suficiente; para productos con requisitos legales especiales, podría no serlo.

### Diseñar el código y la etiqueta

Un buen código de lote es corto, legible y no ambiguo. Puede combinar las iniciales del sello, el título abreviado, el número de tirada y el año, como FC-HUE-T2-2027. Evita caracteres que se confunden al escribir a mano, como la letra O y el cero juntos, o la I y el uno. Las cajas se numeran dentro del lote: T2, caja 7 de 20.

La **etiqueta de caja** lleva el código, el número de caja, la cantidad y el identificador del título. Si la imprenta puede imprimirla, pídelo en la orden; si no, se pega al recibir. Cuando se abre una caja para sacar ejemplares, anota la cantidad que queda o marca en la propia caja. Los ejemplares sueltos en la oficina pierden su origen con facilidad: conviene guardar juntos los de una misma caja y no mezclar tiradas.

Dentro del libro, la mención de tirada en la página de créditos ayuda cuando el ejemplar ya salió de la caja. Acuerda con quien maqueta cómo se actualizará en cada reimpresión, para que no diga «primera tirada» eternamente.

### Reconstruir un problema

Ante una queja de defecto, se sigue un orden. Confirmar el defecto y fotografiarlo. Identificar el lote del ejemplar. Buscar en el registro las cajas y destinos de ese lote. Revisar una muestra de cajas. Decidir el alcance: algunos ejemplares, una caja, la tirada completa. Avisar a quien corresponda, con hechos: qué se sabe y qué no. Reclamar a la imprenta con evidencia dentro de plazo. Registrar la solución y el costo.

Sin lote, el paso de acotar no existe. Por eso el registro se prepara antes de tener un problema.

### Probar el sistema antes de necesitarlo

Un registro que nunca se ha consultado hacia atrás puede tener huecos que nadie nota. Haz un **simulacro** una o dos veces al año. Elige un ejemplar cualquiera y responde de qué tirada es, cuándo llegó, en qué caja estaba y qué pasó con esa caja. Luego elige un envío y responde qué lotes incluía. Cronometra y anota dónde tuviste que adivinar.

Los huecos típicos son cajas reempacadas sin etiqueta, ejemplares llevados a eventos y devueltos a una caja distinta, y devoluciones que entran sin lote porque la tienda no lo informa. Para el último caso, es honesto registrar «lote desconocido» y tratarlo como sospechoso si hay un defecto en alguna tirada del título. Corrige el procedimiento, no solo la fila, y repite el ejercicio con el cambio hecho.

### Retirar o avisar

Si un defecto afecta a la seguridad, la lectura de instrucciones importantes o a muchos ejemplares, puede ser necesario retirarlos o avisar a quienes los tienen. Las obligaciones legales sobre productos defectuosos dependen del país; en un manual con una instrucción peligrosa mal impresa, la prudencia pide actuar pronto y con asesoría.

Un aviso claro dice qué libro y qué lote, cómo reconocerlo, qué defecto tiene, qué hacer y a quién escribir. No minimiza ni alarma. Para *Huertos*, si el defecto fuera solo un cuadernillo suelto, bastaría ofrecer el cambio; si fuera una dosis de abono mal impresa, habría que comunicarlo a todos los canales. Guarda lo que enviaste y las respuestas, y cierra el episodio con la cuenta: cuántos se identificaron, cuántos volvieron y cuántos quedan sin ubicar.

### Cuando el registro y la realidad se contradicen

Tarde o temprano el registro dirá que una caja está en la oficina y no estará, o aparecerá un ejemplar de un lote que figuraba agotado. No borres la línea para que cuadre. Añade una corrección con fecha, lo observado, lo que crees que pasó y quién lo revisó. Un rastro con correcciones visibles es más creíble que uno impecable, porque permite distinguir lo anotado en el momento de lo reconstruido después. Si las contradicciones se repiten en el mismo punto, por ejemplo al volver de las ferias, cambia ese paso: cuenta antes de salir, cuenta al regresar y anota ambos números en la misma fila.

### Dónde está el impacto

La logística del libro impacta por varias vías. El **transporte**, sobre todo cuando es frecuente, en vehículos pequeños o por aire. El **embalaje**, material y relleno. Las **devoluciones**, que duplican viajes. Los **excedentes**, libros que se imprimen y nunca se leen, con su papel, tinta, energía y transporte. El **almacenaje**, en menor medida, por el espacio y la climatización. Además del ambiente, hay impacto en las **personas** que cargan y embalan.

No todo pesa igual en cada caso, y no conviene afirmar proporciones sin datos propios. Lo que se puede hacer es registrar y estimar, y saber qué se estima.

### Un inventario de impacto en una página

Antes de proponer cambios, dibuja el recorrido de un ejemplar y anota en cada tramo quién lo mueve, cómo, cuántas veces y con qué embalaje. Para *Huertos*: imprenta a oficina en un camión con la tirada completa; oficina a distribuidor en una entrega; distribuidor a librerías en rutas que la editorial no controla; devoluciones de vuelta; oficina a compradores de la web por correo; y viveros en recorridos propios. Junto a cada tramo, escribe si tienes datos, una estimación o nada.

Ese mapa muestra dos cosas. Dónde puedes actuar directamente, como tus propios envíos y tu embalaje, y dónde solo puedes pedir o preguntar, como las rutas del distribuidor. Las metas propias deben limitarse al primer grupo. Para el segundo, puedes preguntar qué miden, si consolidan y qué hacen con lo devuelto, y usar las respuestas al elegir proveedor.

### La jerarquía de la reducción

![Capas anidadas de prioridades de reducción de impacto logístico desde evitar movimientos innecesarios hasta compensar lo que no se puede evitar](../../../assets/diagramas/clases/40-15-2.svg)

Las capas ordenan las opciones: lo primero es no hacer lo innecesario, porque un viaje que no se hace no consume nada. Sostiene que reciclar, aunque útil, está por debajo de evitar. No es una escalera rígida: a veces reutilizar una caja exige un viaje que cuesta más que la caja; hay que pensar el conjunto.

**Evitar**: tiradas ajustadas a la demanda, no reponer en exceso, no enviar muestras que nadie pidió. **Reducir**: consolidar envíos, pedir mínimos razonables, elegir rutas y modos, ajustar cajas al contenido. **Reutilizar**: cajas en buen estado, pallets, ejemplares devueltos vendibles. **Reciclar**: separar cartón, plástico y papel; preguntar a la imprenta por los materiales que complican el reciclaje, como ciertos plastificados. **Informar**: decir qué se midió y qué no.

### El embalaje: medir antes de cambiar

Antes de sustituir materiales, registra qué se usa: tipo, peso y cantidad de cajas, sobres, rellenos y cinta por cada cien ejemplares. Una balanza y una semana de anotación alcanzan. Con eso puedes probar una caja más ajustada, un relleno de papel en lugar de plástico o la reutilización de cajas recibidas, y comparar peso, costo e incidencias por daño. Si el nuevo embalaje ahorra material y aumenta los libros dañados, el resultado puede ser peor, porque un reemplazo implica otro libro, otra caja y otro viaje.

El origen y el final de los materiales también cuentan. Un material «reciclable» solo se recicla si quien lo recibe puede separarlo y hay un sistema que lo recoja. Las mezclas, como papel pegado a plástico, son más difíciles. Pregunta a tu gestor de residuos o a la imprenta qué aceptan en tu zona en lugar de suponerlo.

### Medir con honestidad

Un **indicador** es una medida con definición, unidad, fuente y periodo. Algunos útiles y sencillos: envíos por cada cien ejemplares entregados; ejemplares por envío; kilos de embalaje por cien ejemplares; tasa de devolución; ejemplares destruidos o reciclados por tirada; porcentaje de cajas reutilizadas; incidencias por daño.

Para estimar emisiones del transporte se multiplica, por tramo, el peso por la distancia y por un factor de emisión según el modo: tonelada por kilómetro por factor. Los factores dependen de la fuente, del año y del vehículo, así que cítalos. Existen normas como la ISO 14083 para cuantificar emisiones de cadenas de transporte y marcos como el Protocolo de Gases de Efecto Invernadero para el inventario de una organización. Una editorial pequeña puede empezar con indicadores físicos, como kilos y envíos, que no requieren factores.

**Ejemplo.** Enviar 500 ejemplares de 260 gramos a 200 kilómetros son 130 kilos, o 0,13 toneladas, por 200 kilómetros: 26 toneladas-kilómetro. Para pasar a emisiones hace falta un factor confiable; con un factor supuesto de 100 gramos de CO2 equivalente por tonelada-kilómetro serían 2,6 kilos. La cifra depende por completo del factor, por lo que se declara como estimación.

### Línea base y comparación

Una mejora sin línea base es una historia. Antes de cambiar nada, registra los indicadores durante un periodo, idealmente uno con actividad parecida al que compararás. Después del cambio, mide igual. Anota lo que ocurrió además de tu medida, como una feria que multiplicó envíos, para no atribuir al cambio lo que causó el calendario.

Si el volumen varía mucho, usa indicadores relativos, como kilos de embalaje por cien ejemplares, en lugar de totales. Y revisa que mejorar un número no empeore otro: menos viajes a costa de plazos incumplidos, o menos cajas a costa de más daños. Por eso conviene mirar siempre un par de indicadores de equilibrio junto al ambiental: incidencias y plazo de entrega.

### Consolidar envíos

La consolidación agrupa pedidos en menos viajes. Para una editorial pequeña puede significar fijar dos días de despacho, acordar con viveros una entrega mensual, subir el mínimo de pedido o coordinar con otra editorial una ruta común. El costo es el plazo: el comprador espera más. Ofrece la opción explícita y deja que quien necesita urgencia la pague.

Calcula el efecto. Si en un trimestre hiciste 24 envíos de 5 ejemplares y pasas a 8 de 15, entregas los mismos 120 libros con un tercio de los viajes. El costo por ejemplar baja; el impacto del transporte probablemente también, aunque depende de rutas y vehículos.

### Cuándo no conviene consolidar

Juntar pedidos no es siempre mejor. Si un comprador institucional exige fecha fija, si una feria empieza en tres días o si una librería pide una reposición para un evento, esperar al próximo despacho puede hacer perder la venta y generar después un viaje urgente. La regla útil distingue lo programable de lo urgente: lo programable se agrupa; lo urgente se atiende y se registra como excepción, con su motivo. Si las excepciones se acumulan, el calendario está mal calculado o el stock de la tienda es demasiado pequeño.

Tampoco conviene consolidar usando una caja grande y medio vacía, ni cargando a una sola persona bultos pesados. Veinte libros de 260 gramos son unos cinco kilos; cuarenta, más de diez. Define un peso máximo por bulto según quien lo mueve y la normativa aplicable.

### Devoluciones y excedentes

Las devoluciones duplican el recorrido. Reducirlas exige colocar mejor, seguir las ventas y acordar cantidades, como en Consignación, devolución y descuentos. Cuando lo devuelto no vuelve a la venta, se decide: donar con quien lo quiera, ofrecer a talleres, reciclar. Donar libros que nadie necesita traslada el problema; pregunta antes a la institución qué le sirve.

Sobre los excedentes, ten una política: a partir de cierto tiempo y cantidad se revisan opciones, con los contratos a la vista. Destruir es la última opción y se registra con cantidad y motivo.

### Imprimir cerca y en la cantidad justa

La decisión con más efecto suele tomarse antes de que exista una sola caja: cuántos imprimir y dónde. Una imprenta cercana al punto de distribución reduce kilómetros; un tamaño de tirada acorde a la demanda reduce excedentes. Las dos cosas compiten a veces con el precio unitario, que puede ser menor en una imprenta lejana o en una tirada grande.

La comparación se hace sumando todo: costo de imprimir, transporte, almacenaje, probabilidad de sobrantes y su destino. Con datos propios de ventas, como los de Datos de ventas: fuentes y uso, puedes estimar cuántos libros quedarían sin salida en cada opción. Escribe los supuestos. Un ahorro por unidad que termina en cajas destruidas no ahorró.

### Materiales y normas

El papel con certificaciones como **FSC** o **PEFC** informa sobre el origen de la fibra según los criterios de esos sistemas; no dice nada del transporte ni de las tintas. Si las usas en la cubierta o la página de créditos, cumple sus reglas de uso de marca y pide a la imprenta la documentación.

Las normas ambientales cambian. En la Unión Europea, el Reglamento sobre productos libres de deforestación tenía prevista inicialmente la inclusión de productos impresos; según BookNet Canada, consultado para esta clase, la enmienda de diciembre de 2025 retiró del alcance el capítulo de libros e impresos y aplazó la aplicación a diciembre de 2026, con productos de papelería todavía incluidos. Verifica en la fuente oficial antes de actuar; esto muestra que una exigencia anunciada puede modificarse.

### Las preguntas al proveedor

La mayor parte del impacto puede estar en manos de otros, y la herramienta es preguntar antes de contratar. A la imprenta: ¿qué papel usa y con qué documentación?, ¿qué hace con los recortes?, ¿qué embalaje entrega?, ¿puede etiquetar las cajas con el lote? Al distribuidor: ¿consolida envíos?, ¿qué ocurre con los ejemplares devueltos y dañados?, ¿puede informar destinos por caja? Al transportista: ¿con qué frecuencia pasa?, ¿qué datos de peso y distancia entrega?

Anota las respuestas con fecha y distingue lo documentado de lo declarado. Un proveedor que no sabe responder no es necesariamente peor, pero no puedes afirmar nada sobre ese tramo. Repetir las preguntas al año permite ver cambios y ofrece una razón concreta para preferir a quien mejora.

### El impacto sobre las personas

La sostenibilidad también es social: horarios razonables en temporada, cargas que no lesionen, pagos oportunos a transportistas pequeños, condiciones del taller donde se imprime. Una entrega urgente evitable suele pagarla alguien con horas. La clase Ética, sostenibilidad y responsabilidad editorial, al final del programa, amplía esta mirada.

La responsabilidad también incluye a quien recibe. Una caja demasiado pesada o mal cerrada traslada el problema a la librera que la abre, y un envío sin albarán le obliga a contar y adivinar. Etiquetar con claridad y avisar antes de despachar ahorra su tiempo tanto como el tuyo.

### Comunicar sin lavado verde

Decir que un libro es «sostenible» sin definir en qué sentido y sin evidencia es una afirmación vacía, y en algunos países puede infringir normas de publicidad. Mejor: «En el trimestre redujimos los envíos de 24 a 8 para el mismo volumen y reutilizamos 40 cajas». Es comprobable y no promete más de lo que sabe.

Guarda además la evidencia de cada afirmación en una carpeta: el registro de envíos, las pesadas, la respuesta del proveedor y la fecha. Si alguien pregunta en qué se basa la frase, podrás mostrarlo. Cuando un dato deje de ser cierto, por ejemplo porque volvió a subir el número de envíos, retira o actualiza la comunicación; una mejora publicada no se vuelve permanente por haberse anunciado.

Del mismo modo, separa en el texto lo que ya ocurrió de lo que se propone. Una meta se escribe como meta, con su plazo, y nunca en presente. «Queremos reducir a ocho los envíos trimestrales» informa una intención; presentarla como logro antes de medirla convierte un plan honesto en una afirmación falsa.

### Priorizar mejoras

![Cuatro cuadrantes que cruzan el efecto ambiental esperado de una mejora con el esfuerzo que exige implementarla](../../../assets/diagramas/clases/40-15-3.svg)

El cuadro ayuda a elegir sin querer hacerlo todo. La conclusión es empezar por lo que más pesa y menos cuesta. Los cuadrantes dependen de estimaciones, que conviene revisar con datos tras un periodo de prueba.

### Convertir el diagnóstico en un plan

Un buen diagnóstico puede quedarse en un documento que nadie vuelve a abrir. Para evitarlo, cada mejora se escribe con seis datos: qué problema resuelve, qué cambia en concreto, quién lo hace, cuándo empieza, con qué indicador se medirá y qué señal haría abandonarla. «Reducir envíos» no es una mejora; «a partir del primer lunes del mes, despachar a viveros una vez al mes, medir viajes y roturas de stock, y volver al sistema anterior si un vivero queda sin libros dos veces» sí lo es.

Limita el número de cambios simultáneos. Con tres mejoras a la vez en una editorial de tres personas, ya es difícil saber cuál produjo el efecto. Empieza por la que tenga datos de partida y dependa solo de ti, y añade la siguiente cuando la primera sea rutina. Revisa en la fecha fijada aunque no tengas buenas noticias: registrar que algo no funcionó evita volver a probarlo dentro de un año sin recordar por qué se descartó.

## Ejemplo guiado

### Caso 1: el defecto de encuadernación

Ficticio.

**Paso 1.** La queja llega con foto: cuadernillo suelto. El ejemplar tiene la marca T1.

**Paso 2.** El registro dice que T1 son 1.000 ejemplares en 25 cajas; 15 fueron al distribuidor, 10 a la oficina.

**Paso 3.** Se abren cinco cajas de la oficina y se revisan diez libros de cada una. Las fallas aparecen en dos cajas, números 18 y 19.

**Paso 4.** Las cajas vecinas, 16 a 20, se revisan completas. El defecto está en 17, 18 y 19: 120 ejemplares.

**Paso 5.** Se consulta qué cajas fueron al distribuidor: el registro muestra que fueron las 1 a 15, así que no incluyen las afectadas. Se avisa igual por si hubiera mezcla.

**Paso 6.** Se reclama a la imprenta con fotos y lista de cajas; se aparta el lote afectado; se repone el ejemplar al comprador.

Sin el registro por caja, habría habido que revisar 1.000 libros o ignorar el problema.

### Caso 2: la propuesta de mejoras

Muestra ficticia de tres mejoras: consolidar envíos a viveros en una entrega mensual; dejar de enviar cajas medio vacías; registrar lote y caja de cada salida. Indicadores: envíos por 100 ejemplares, hoy 20, meta 8; incidencias por daño, hoy 4 de cada 100, meta 2; salidas con lote registrado, hoy 0 %, meta 100 %. Revisión a los tres meses.

### Caso 3: un viaje que no se hace

Ficticio. Faro Chico entrega a tres viveros del mismo sector en días distintos porque cada uno pide cuando se queda sin libros. Son seis viajes al mes de unos 30 kilómetros ida y vuelta, 180 kilómetros.

**Paso 1, registrar.** Durante un mes se anota cada entrega: fecha, ejemplares y motivo.

**Paso 2, proponer.** La editorial acuerda una entrega mensual con fecha fija y un mínimo de cinco ejemplares por vivero, con un segundo envío solo si uno se agota.

**Paso 3, medir.** En el mes siguiente hay dos viajes, unos 60 kilómetros, con el mismo número de ejemplares. Uno de los viveros se quedó sin libros tres días.

**Paso 4, ajustar.** Se sube la entrega a ese vivero en dos ejemplares.

**Paso 5, informar.** «En el mes de prueba pasamos de seis a dos recorridos para los tres viveros, con una rotura de stock de tres días en uno». Se informa el problema junto con la mejora. No se calculan emisiones porque no se tiene un factor confiable para el vehículo.

### Caso 4: cerrar un lote

Ficticio. La primera tirada de *Huertos* se da por terminada y se cierra su registro.

**Paso 1, sumar salidas.** Vendidos en todos los canales, 868. Entregados como cortesía y prensa, 50. Donados a una biblioteca que los pidió, 20. Dañados y reciclados, 34. En bodega, 25.

**Paso 2, comprobar.** La suma es 997 sobre 1.000.

**Paso 3, investigar.** En los albaranes aparece una entrega de 2 ejemplares a un taller sin anotar. Se corrige y queda 1 sin explicación.

**Paso 4, documentar.** Se registra la diferencia de 1, se archivan los documentos y se anota el destino de los 25 restantes: venta prioritaria antes de la segunda tirada.

**Paso 5, aprender.** De 1.000 impresos, 34 terminaron dañados, un 3,4 %. Revisando motivos, la mayoría volvió de eventos al aire libre. La mejora propuesta es transportar en cajas rígidas reutilizables para las ferias, medida que se evaluará en el siguiente lote con el mismo indicador.

Con el lote cerrado, la siguiente tirada empieza con su propio código y con una lista de cambios concretos: la forma de transportar, la etiqueta de las cajas y el momento en que se anota cada salida.

## Práctica

### Taller: propuesta logística

**Materiales.** Tus envíos de los últimos meses, reales o los del caso; hoja de cálculo.

**Tiempo.** Unos 110 minutos.

1. **Diagnóstico (25 min).** Lista envíos, devoluciones, embalajes y excedentes.
2. **Lote (15 min).** Diseña el código y las columnas.
3. **Simulacro (20 min).** Imagina un defecto y acota con tu registro.
4. **Indicadores (25 min).** Cuatro, con definición, fuente y línea base.
5. **Mejoras (20 min).** Tres, ordenadas en la matriz.
6. **Plan (5 min).** Responsable, fecha y revisión.

**Entregables.** `propuesta-logistica.md` y `registro-lotes.csv`.

### Simulacro cronometrado

Pide a otra persona que elija un ejemplar al azar y responde con tu registro de qué caja y tirada es. Si tardas más de cinco minutos, simplifica el sistema.

## Ejercicios

### 1. Cierre de lote

Entraron 500; hay 180 en bodega, 250 vendidos, 40 devueltos pendientes de revisar, 20 donados. ¿Cierra?

**Criterio de aceptación:** suma. **Solución:** 490; faltan 10 que hay que explicar.

### 2. Toneladas-kilómetro

300 ejemplares de 300 gramos a 500 kilómetros.

**Criterio:** cálculo. **Solución:** 90 kilos, 0,09 toneladas por 500 km son 45 tkm.

### 3. Indicador

Define «envíos por 100 ejemplares».

**Criterio:** fórmula, fuente y periodo. **Solución:** envíos despachados dividido por ejemplares entregados, por 100, trimestral, desde el registro de despachos.

### 4. Afirmación

Mejora: «Somos una editorial verde».

**Criterio:** verificable y acotada. **Pista:** di una acción y su medida.

### 5. Excedente

Tienes 250 ejemplares sin salida. Propón tres destinos con costo.

**Criterio:** respeta contratos y considera transporte. **Pista:** pregunta al receptor antes de enviar.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| No saber qué ejemplares fallan | Sin lote | Codificar y registrar por caja |
| Registro que no cierra | Movimientos sin anotar | Estados obligatorios |
| Meta ambiental vaga | Sin indicador | Definir medida y línea base |
| Cifra de emisiones sin fuente | Factor no citado | Declarar origen y supuesto |
| Donación que nadie quiere | No se preguntó | Acordar antes |
| Más impacto por «reutilizar» | Viaje extra ignorado | Mirar el conjunto |

El error más grave es anunciar resultados ambientales sin poder demostrarlos: daña la confianza y puede tener consecuencias legales. El más común es empezar por lo vistoso, como una bolsa con logo reciclado, mientras los libros siguen viajando en cajas medio vacías y volviendo sin venderse.

## Autoevaluación

**1. ¿Qué diferencia hay entre trazabilidad hacia atrás y hacia delante?**

<details><summary>Respuesta</summary>

Atrás busca el origen de un ejemplar; delante, a dónde fueron los de un lote.

</details>

**2. ¿Por qué el ISBN no basta?**

<details><summary>Respuesta</summary>

Identifica la edición y formato, no la tirada o la caja.

</details>

**3. ¿Qué es evitar en la jerarquía?**

<details><summary>Respuesta</summary>

No producir ni mover lo innecesario, antes de pensar en reciclar.

</details>

**4. ¿Cómo se calculan las toneladas-kilómetro?**

<details><summary>Respuesta</summary>

Peso en toneladas por distancia en kilómetros, por tramo.

</details>

**5. ¿Qué acompaña una cifra de emisiones?**

<details><summary>Respuesta</summary>

El factor usado, su fuente, año, modo y la condición de estimación.

</details>

**6. ¿Qué dice una certificación de papel?**

<details><summary>Respuesta</summary>

Algo sobre el origen de la fibra según su sistema, no sobre el resto del impacto.

</details>

**7. ¿Cómo evitas el lavado verde?**

<details><summary>Respuesta</summary>

Con afirmaciones concretas, medidas y acotadas, que puedas comprobar.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Trazabilidad | traceability | Capacidad de reconstruir el recorrido mediante registros. |
| Lote | batch | Ejemplares con un origen común. |
| Tonelada-kilómetro | tonne-kilometre | Unidad que combina peso y distancia. |
| Factor de emisión | emission factor | Emisiones por unidad de actividad. |
| Consolidación | consolidation | Agrupar envíos en menos viajes. |
| Excedente | overstock | Ejemplares que no se venden. |
| Lavado verde | greenwashing | Afirmación ambiental engañosa o sin sustento. |

## Evidencia y criterio de aceptación

El artefacto es `propuesta-logistica.md` con `registro-lotes.csv`: propuesta de mejoras logísticas con indicadores de impacto y trazabilidad.

Lista de verificación:

- Diagnóstico con datos y huecos declarados.
- Código de lote y registro de movimientos que cierra.
- Simulacro de defecto resuelto.
- Al menos cuatro indicadores definidos con línea base.
- Tres mejoras priorizadas con responsable y fecha.
- Afirmaciones ambientales acotadas y comprobables.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Trazabilidad | Sin lote | Registro completo | Probado con simulacro |
| Impacto | Declaraciones | Indicadores físicos | Con fuentes, límites y revisión |
| Mejoras | Lista de deseos | Priorizadas | Con costos, efectos y seguimiento |

## Límites

La clase no calcula la huella completa de un libro, que requiere análisis de ciclo de vida con datos de papel, impresión y uso. No cubre requisitos de productos especiales, como libros con juguetes o materiales para niños, que pueden tener normas de seguridad propias.

Las normas ambientales, de seguridad y de publicidad cambian y dependen de la jurisdicción; no es asesoría legal. En ética, no traslades el impacto a otros para mostrar buenos números. Si usas inteligencia artificial para estimar emisiones, no aceptes factores sin fuente verificable y declara su uso.

### ¿Compensar emisiones resuelve el problema?

La compensación financia proyectos externos; su calidad varía y no reduce lo que emites. Si se usa, va después de reducir y se informa con claridad, sin decir que el libro no tiene impacto.

### ¿Quién debe llevar el registro si hay distribuidor?

El distribuidor registra lo que pasa por su bodega y puede no conservar la relación entre lote y tienda. Pregúntale qué puede informar y cómo. El lote y la caja que sale de tu oficina son responsabilidad tuya; si el distribuidor mezcla cajas de distintas tiradas, tu trazabilidad termina en su puerta y conviene saberlo antes de necesitarla.

### ¿Puedo calcular la huella de mi libro?

Puedes estimar partes, como el transporte que controlas y el peso del embalaje. La huella completa incluye la fabricación del papel, la impresión, la energía, la distribución y el final de vida, y exige datos de proveedores y un método definido. Si publicas una cifra, di qué incluye, qué deja fuera, qué factores usaste y quién la calculó. Una estimación parcial presentada como total es peor que no publicar número.

### ¿Vale la pena el registro con pocos libros?

Sí, a escala pequeña: una hoja con caja y destino se llena en minutos y resulta decisiva el día que aparece un defecto.

## Fuentes

- BookNet Canada, artículo del 24 de diciembre de 2025 sobre la enmienda al reglamento europeo de productos libres de deforestación. Qué respalda: la exclusión de libros e impresos y el aplazamiento mencionados (fuente secundaria, no oficial; consultada el 2026-12-26).
- Reglamento (UE) 2023/1115 sobre productos asociados a la deforestación y sus modificaciones. Qué respalda: el marco que se menciona (sugerida, no consultada en esta versión).
- ISO 14083, cuantificación y notificación de emisiones de gases de efecto invernadero de operaciones de cadenas de transporte. Qué respalda: la existencia de un método normalizado (sugerida, no consultada en esta versión).
- GHG Protocol, estándares corporativos y de cadena de valor. Qué respalda: el inventario de emisiones de una organización (sugerida, no consultada en esta versión).
- GS1, estándares de identificación y códigos de barras. Qué respalda: la identificación de productos y bultos (sugerida, no consultada en esta versión).
- Forest Stewardship Council y PEFC, sistemas de certificación forestal. Qué respalda: la certificación del origen de la fibra (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Esta clase retoma Logística y almacenaje, Gestión de stock y reimpresiones y Datos de ventas: fuentes y uso. Continúa en Ética, sostenibilidad y responsabilidad editorial.

El siguiente paso es Proyecto: plan de distribución de un título. Allí reunirás canales, condiciones, precio, simulación, logística, stock, datos y riesgos. Tus indicadores de esta clase serán parte de la sección de medición del plan.

---

<div align="center">

**[← Clase 40.14](../../40/14/README.md) · [📘 Bloque 40](../../../partes/40-cadena-de-suministro-distribucion-y-ventas.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 40.16 →](../../40/16/README.md)**

[⏮ Bloque 39](../../../partes/39-direccion-y-gerencia-editorial.md) · [Bloque 41 ⏭](../../../partes/41-marketing-del-libro-y-comunidad.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
