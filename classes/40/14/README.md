<div align="center">

# 📗 Clase 40.14 — Datos de ventas: fuentes y uso

**Bloque 40 · Cadena de suministro, distribución y ventas · clase 14 de 16**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 40.13](../../40/13/README.md) · [📘 Bloque 40](../../../partes/40-cadena-de-suministro-distribucion-y-ventas.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 40.15 →](../../40/15/README.md)**

[⏮ Bloque 39](../../../partes/39-direccion-y-gerencia-editorial.md) · [Bloque 41 ⏭](../../../partes/41-marketing-del-libro-y-comunidad.md)

</div>

---

**Roles que más usan esta parte:** [Gerente comercial y de ventas](../../../roles/gerente-comercial-ventas.md) · [Especialista en preprensa y producción gráfica](../../../roles/especialista-preprensa.md) · [Analista de datos editoriales](../../../roles/analista-datos-editoriales.md) · [Librero/a](../../../roles/librero.md) · [Organizador/a de ferias y festivales](../../../roles/organizador-ferias-festivales.md)

## Antes de empezar

En Gestión de stock y reimpresiones usaste ventas netas mensuales para decidir cuándo imprimir. Aquellas cifras estaban ya ordenadas. En la vida real llegan de lugares distintos, en formatos distintos, con semanas o meses de retraso y con definiciones que no coinciden. Antes de sacar conclusiones hay que reunirlas y saber cuánto merecen confianza.

El caso es ficticio: la editorial Faro Chico recibe en el mismo mes un reporte trimestral del distribuidor, una exportación de su tienda web, una planilla de un marketplace, una nota escrita a mano de la feria y un correo de un vivero. Quiere saber cuántos ejemplares de *Huertos en poco espacio* se vendieron y por dónde. Las cifras son inventadas.

Vas a producir `ventas-unificadas.csv` y `notas-calidad.md`: un reporte unificado de ventas por canal para un título con notas sobre la calidad de los datos.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Identificar las fuentes de datos de ventas y qué mide cada una.
2. Distinguir ventas al canal, ventas al lector, ingresos cobrados y devoluciones.
3. Unificar reportes distintos en una tabla con un esquema común.
4. Detectar errores de calidad: duplicados, desfases, identificadores mezclados y huecos.
5. Conciliar datos de ventas con pagos y existencias.
6. Presentar resultados con sus límites y evitar conclusiones que los datos no sostienen.

## Por qué importa

Una editorial decide reimprimir, promocionar, mantener un canal o pagar regalías a partir de cifras. Si la cifra mezcla envíos a tiendas con compras de lectores, la decisión puede ser errónea en ambas direcciones. Si un reporte se cargó dos veces, el canal parece un éxito. Si falta el último trimestre de una tienda, parece un fracaso.

Los datos de ventas tienen una propiedad incómoda: parecen exactos porque son números. Un número de dos decimales con una definición confusa engaña más que una estimación declarada. El trabajo de esta clase es más de disciplina que de fórmulas.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Fuente | Quién registra y con qué método | Define qué puede y no puede decir |
| Definición | Qué se cuenta como venta | Evita sumar cosas distintas |
| Periodo | Fechas cubiertas y de llegada | Explica desfases |
| Unificación | Esquema común e identificadores | Permite comparar canales |
| Calidad | Huecos, errores y estimaciones | Determina cuánto confiar |

## La idea, paso a paso

### De dónde salen los números

Las fuentes habituales son cinco. El **distribuidor**, con envíos, devoluciones y liquidaciones. Las **librerías** que venden en consignación, que informan lo vendido. Las **plataformas** y marketplaces, con reportes propios, incluidas las digitales. La **venta directa**, de la tienda web y de eventos. Y **servicios de seguimiento de mercado**, que en algunos países recogen ventas de puntos de venta adheridos y venden informes; BookScan es un nombre conocido en algunos mercados. Su cobertura es parcial, depende de qué tiendas participan y de cuánto cuesta acceder, y no todos los países tienen un servicio así.

Ninguna fuente es la verdad completa. El distribuidor sabe lo que salió hacia tiendas, no siempre lo que compraron los lectores. La tienda web sabe quién compró, pero solo por su canal. El servicio de mercado ve ventas al público en sus puntos, pero no la venta en una feria o en un taller.

### La pregunta antes que el dato

Reunir todo lo disponible es tentador y poco útil. Empieza por escribir qué decisión quieres tomar y qué pregunta la desbloquea. «¿Reimprimo antes de la primavera?» necesita ventas netas recientes y disponibilidad. «¿Sigo en el marketplace?» necesita ingreso neto y horas por venta. «¿Qué le pago a la autora?» necesita las ventas en la base que dice el contrato. Cada pregunta pide columnas distintas y un grado de exactitud distinto.

Con la pregunta escrita, sabes qué fuente falta y cuánto vale conseguirla. Quizá la respuesta cambie poco con el dato que no tienes, y entonces puedes decidir sin él, declarándolo. O quizá toda la decisión dependa de saber cuántos ejemplares hay en librerías, y entonces vale la pena llamar a tres tiendas. La disciplina de preguntar antes evita tablas enormes que nadie mira.

Anota también qué resultado te haría cambiar de idea. Si ningún número posible cambiaría tu decisión, estás buscando confirmación y no información.

### Fuente por fuente: qué preguntar

Cuando recibas por primera vez un reporte, pregunta lo que evita malentendidos. ¿Qué eventos registra: pedidos, envíos, facturas o entregas? ¿Incluye cancelaciones y reembolsos? ¿Las devoluciones aparecen en negativo en el mismo periodo o en otro? ¿Los importes son con o sin impuestos, antes o después de comisiones? ¿En qué moneda y con qué tasa? ¿Qué periodo cubre y cuándo se emite? ¿Pueden corregirse periodos ya informados, y cómo lo sabré?

Guarda las respuestas en el diccionario de datos, con la fecha y el nombre de quien contestó. Cuando cambie el formato, sabrás qué preguntar de nuevo. Los cambios silenciosos de formato son una fuente clásica de errores: una columna que se mueve, un importe que pasa a incluir impuestos o una fecha que cambia de orden entre día y mes.

### Tres cosas que no son lo mismo

![Comparación entre ventas al canal, ventas al lector e ingresos cobrados, tres mediciones que no coinciden](../../../assets/diagramas/clases/40-14-3.svg)

La comparación separa tres medidas. La **venta al canal**, en inglés *sell-in*, es lo que la editorial o distribuidor envía y factura a quien revende. La **venta al lector**, *sell-out*, es lo que el comprador final se lleva. El **ingreso cobrado** es el dinero que entró, con descuentos, comisiones y plazos. Sostiene que sumar o comparar las tres sin decirlo conduce a errores. No implica que siempre se puedan medir: muchas editoriales no tienen ventas al lector en librerías.

**Ejemplo.** En marzo, el distribuidor envía 200 ejemplares a tiendas. Los lectores compran 60. El dinero del distribuidor llega en junio por los 200 facturados, menos retornos posteriores. Quien escriba «vendimos 200 en marzo» ha dicho algo falso sobre los lectores.

### Quién registra y para qué

Cada fuente fue creada para resolver un problema distinto del tuyo, y eso explica sus rarezas. El sistema del distribuidor existe para facturar y despachar: por eso habla de pedidos, facturas y abonos. La caja de una librería existe para cobrar y reponer: registra una venta en el momento, quizá sin guardar el formato exacto si nadie lo escanea bien. La plataforma digital existe para liquidar a muchos proveedores: resume por periodos y aplica sus propias definiciones de devolución. La hoja de la feria existe para no perder la caja del día.

Comprender el propósito de cada registro te ayuda a anticipar lo que le falta. Si un sistema no fue pensado para saber quién compró, no le pidas ese dato. Si un registro se llena a mano en un momento de mucho público, espera errores en los minutos de más movimiento y compáralo con el efectivo y con las existencias. Ningún canal miente por informar menos de lo que quisieras; informa lo que su tarea exige.

Cuando diseñes tu propio registro, por ejemplo el de ferias, piensa al revés: qué preguntarás en tres meses. Fecha, título, formato, precio cobrado y medio de pago suelen bastar. Añadir diez columnas que nadie llenará bajo presión produce datos peores que pedir cinco bien.

### Las devoluciones en el dato

Las devoluciones restan, pero pueden aparecer en un periodo distinto al del envío. Si en mayo llegan 40 devoluciones de envíos de febrero, las ventas netas de mayo pueden ser negativas. No es un error: es el efecto de registrar el retorno cuando ocurre. Para analizar el comportamiento del título conviene, cuando los datos lo permiten, asociar el retorno al envío original.

### Los regalos, las muestras y lo que no es venta

No todo ejemplar que sale es una venta. Los de prensa, los de cortesía a la autora, las muestras a librerías, los que van a concursos y los dañados salen del stock sin ingreso. Si se registran como ventas, inflan la demanda y quizá las regalías; si no se registran, el inventario no cuadra. Dales un motivo propio en la tabla y súmalos aparte.

Lo mismo vale para los paquetes. Si vendes tres libros juntos con un precio único, ¿cómo reparte el ingreso el reporte? Define una regla, por ejemplo proporcional a los precios de cada título, y aplícala siempre. Anota que es una convención y no un hecho. Cambiar la regla a mitad de año hace que un título parezca subir o bajar sin que nada haya ocurrido.

### El esquema común

Para unir fuentes necesitas un **esquema**, una lista de columnas iguales para todas. Uno mínimo: canal, subcanal o punto de venta, identificador, título, formato, periodo de la venta, fecha de recepción del reporte, unidades enviadas, unidades vendidas al lector, unidades devueltas, importe bruto, descuento o comisión, importe neto, moneda, fuente y nota de calidad. No todas las fuentes llenan todas las columnas. Un espacio vacío significa «no lo informa», no «cero»; esa diferencia debe respetarse.

Define cada columna en un **diccionario de datos**: qué es, en qué unidad, cómo se calcula. Si «fecha» a veces es la del pedido y a veces la del pago, la tabla miente.

### El identificador

El **identificador** permite unir. Para libros impresos y digitales, el ISBN por formato es la clave natural. Las plataformas pueden usar códigos propios, así que necesitas una tabla de equivalencias. Unir por título es frágil: una tilde, un subtítulo o una edición nueva bastan para duplicar o confundir. La clase Metadatos, identificadores y descubribilidad explica cómo mantener estos datos.

### Nombres que cambian

Los canales escriben títulos, autores y tiendas de muchas maneras. «Mardones, E.», «Elisa Mardones» y «ELISA MARDONES» son la misma persona; «La Ventana Verde» y «Ventana Verde Libros», quizá la misma tienda. Crea tablas de equivalencias: una para productos, una para puntos de venta, una para canales. Cada vez que aparezca una variante nueva, decide, anótala y no la corrijas solo en la celda.

Ese trabajo parece menor y es el que hace que los totales sean estables. Sin él, una tienda aparece partida en dos, con la mitad de las ventas cada una, y el canal parece más pequeño o más disperso de lo que es. Al revisar, desconfía de cualquier nombre que aparezca solo una vez.

### Unificar, paso a paso

![Secuencia de cinco pasos para unificar reportes de ventas: guardar el original, mapear columnas, limpiar, conciliar con el dinero y documentar la calidad](../../../assets/diagramas/clases/40-14-2.svg)

La secuencia insiste en guardar el original antes de tocar nada. Sostiene que toda corrección debe poder rastrearse. No elimina la necesidad de preguntar al canal cuando un dato no se entiende.

**Guardar el original** con un nombre como `distribuidor_2026-T2.xlsx` en una carpeta que no se edita. **Mapear** cada columna del original a la del esquema, con una nota de las que no tienen equivalente. **Limpiar**: convertir fechas a un formato único, quitar filas de totales que se sumarían dos veces, unificar identificadores, revisar signos de las devoluciones y monedas. **Conciliar** con pagos y stock. **Anotar** la calidad.

### Monedas e impuestos

Las ventas en otra moneda necesitan una **tasa de cambio**. Puedes usar la del día de la venta, la promedio del periodo o la efectiva del pago, que es la única que coincide con el banco. Elige según la pregunta y escribe cuál. Si conviertes con la tasa del día y concilias contra lo que llegó al banco, las diferencias serán parcialmente cambiarias y conviene no perseguirlas como si fueran errores.

Con los impuestos sucede algo parecido. Un canal puede informar el precio con impuesto incluido y otro sin él. Para comparar, lleva todo a importe sin impuestos, y guarda también el dato original. Las retenciones en origen que aplican algunas plataformas extranjeras reducen lo que recibes sin reducir la venta: regístralas en una columna propia, porque su tratamiento contable puede ser distinto. Pregunta a un contador cómo deben registrarse en tu país.

### El punto de partida sin historia

El primer trimestre de un título es el más difícil de leer. No hay con qué comparar, parte de las unidades está en camino a las tiendas y las devoluciones todavía no empiezan. En ese momento conviene mirar señales que no son ventas cerradas: reposiciones pedidas, preguntas de librerías, ejemplares que salieron en actividades y visitas a la ficha, si tu tienda las muestra. Ninguna equivale a una venta, así que van en una sección aparte del reporte, con su nombre propio. Marca además que todo el periodo es provisional y fija la fecha en que volverás a leerlo con las primeras devoluciones ya registradas. Quien reciba ese informe temprano sabrá que describe un comienzo y no un resultado.

### Desfases

Un dato tiene dos fechas: cuándo ocurrió la venta y cuándo lo supiste. Los reportes llegan con retraso, y algunos se corrigen después. Si comparas canales hoy, uno puede tener datos hasta el mes pasado y otro hasta hace cuatro. Muestra en la tabla hasta qué fecha llega cada canal. No compares periodos incompletos como si fueran iguales.

### Reproducir la tabla desde cero

Una buena prueba de que tu trabajo es confiable es poder rehacerlo. Si mañana borraras la tabla unificada, ¿podrías reconstruirla igual desde los originales? Para lograrlo, escribe los pasos en orden: qué archivo se importa, qué filas se quitan, qué equivalencias se aplican, qué fórmulas calculan los netos. No hace falta programar; una lista numerada y las tablas de equivalencias alcanzan.

Cuando corrijas algo a mano, anota la celda, el valor anterior, el nuevo, la fuente de la corrección y la fecha. Una hoja de «cambios» evita que dentro de un año alguien, tú incluido, se pregunte por qué la feria tiene 60 si la nota decía 62. Además permite deshacer una corrección que resultó equivocada.

### Controles que avisan antes

No hace falta revisar fila por fila cada vez. Unos pocos controles automáticos en la hoja detectan la mayoría de los tropiezos: el total de cada reporte importado debe coincidir con el total que trae el original; no puede haber dos filas con el mismo canal, identificador, periodo y fuente; ningún identificador debe quedar sin equivalencia; las unidades vendidas no pueden ser negativas salvo en filas marcadas como devolución; y la fecha de la venta no puede ser posterior a la de recepción del reporte. Cuando un control falla, la fila se marca y se revisa antes de sumar. Con estas cinco reglas, un error de carga aparece el mismo día y no en la reunión en la que alguien pregunta por qué las cifras no cuadran.

### Calidad de los datos

Revisa cinco cosas. **Completitud**: ¿faltan periodos o tiendas? **Unicidad**: ¿hay filas duplicadas? **Consistencia**: ¿las unidades coinciden con las existencias? **Exactitud**: ¿los importes cuadran con el precio y el descuento? **Actualidad**: ¿de cuándo es el dato? Asigna a cada canal una nota simple, como alta, media o baja, con la razón.

![Capas anidadas que muestran cómo un hecho de venta pasa por registro, reporte del canal, unificación e interpretación antes de ser una conclusión](../../../assets/diagramas/clases/40-14-1.svg)

Las capas recuerdan que cada paso puede distorsionar lo que ocurrió. La consecuencia es que la interpretación, la capa más interior, hereda todos los errores anteriores. No mide cuánto se pierde en cada paso: eso solo lo muestra la conciliación.

### Calidad con ejemplos

La completitud falla cuando falta un mes: por ejemplo, el marketplace informa abril y junio, no mayo. La unicidad falla cuando se carga dos veces el mismo archivo. La consistencia falla cuando el canal informa 60 ventas y del stock salieron 45. La exactitud falla cuando 18 ejemplares a un neto de 6.000 aparecen con un importe de 81.000. La actualidad falla cuando el último dato de un vivero es de hace cinco meses y se usa como si fuera de hoy.

Para cada canal, escribe una frase: «Calidad media: llega trimestral, sin ventas al lector, con un periodo corregido en mayo». Una etiqueta sola, sin razón, no sirve. Con la razón, quien lee sabe si el defecto afecta a su pregunta. Para decidir una reimpresión, que un canal no informe ventas al lector pesa mucho; para saber cuánto dinero entró, menos.

### Conciliar

**Conciliar** es comprobar que dos registros del mismo hecho coinciden. Tres conciliaciones básicas: unidades informadas contra movimientos de stock; importes informados contra pagos recibidos, teniendo en cuenta plazos y comisiones; y reporte del canal contra tus propios envíos. Cada diferencia se anota con importe, causa probable, acción y estado.

### Un caso de conciliación paso a paso

El marketplace informa 18 unidades vendidas y 2 devueltas, con 16 netas a un precio de 18 u.m. de ejercicio y comisión del 15 %. El cálculo esperado es 16 por 15,3, es decir, 244,80. La transferencia fue de 226,11.

La diferencia, 18,69, puede tener varias causas. Se revisa el detalle: una tarifa mensual, cargos de reembolso por las dos devoluciones, un impuesto retenido o un pedido del periodo anterior. Supongamos que aparecen 9,90 de tarifas por artículo, 4,79 por gestión de reembolsos y 4,00 de retención. Suman 18,69: la conciliación cierra. Cada concepto se registra en su columna, y la hoja de margen de la clase Comercio electrónico y marketplace se actualiza con la retención que no habías previsto. Si no cierra, se anota la diferencia pendiente y se escribe al soporte con los tres primeros pedidos afectados.

### Indicadores simples

Con la tabla unificada puedes calcular: ventas netas por canal y por mes; participación de cada canal; tasa de devolución por canal, con la salvedad de los desfases; ingreso neto por ejemplar por canal; y cobertura, como en la clase anterior. Los porcentajes sobre muestras pequeñas cambian mucho con pocas unidades: con 12 ventas, un ejemplar son ocho puntos.

### Ventas por periodo y ventas acumuladas

Las dos vistas son útiles y confunden si se mezclan. La vista **por periodo** muestra lo que ocurrió cada mes o trimestre y deja ver estacionalidad y picos. La **acumulada** suma desde el lanzamiento y sirve para saber cuánto de la tirada ha salido o si se alcanzó un umbral de regalías. Una curva acumulada siempre sube o, con devoluciones grandes, baja ligeramente; no sirve para ver si el último mes fue bueno o malo.

Comparar títulos requiere igualar el punto de partida. Un libro publicado hace dos años y otro hace dos meses no se comparan por ventas totales sino por ventas en sus primeras ocho semanas, por ejemplo. Aun así, temporada, precio y canales difieren, de modo que la comparación orienta y no demuestra.

### Lo que los datos no dicen

Que las ventas subieran en abril no dice por qué. Puede haber sido la temporada, una nota en un medio, una promoción o el atraso de un reporte de marzo. Para atribuir una causa hacen falta comparaciones y, a menudo, no alcanzan. Di «coincidió con» cuando no puedas decir «se debió a». El bloque Datos, analítica y economía editorial profundiza en estos límites.

### Presentar sin engañar con la forma

Una tabla o un gráfico pueden ser correctos y engañar. Un eje que no empieza en cero exagera una subida pequeña; comparar meses de distinta duración o con canales que aún no informaron inventa caídas; poner porcentajes sin el número de unidades hace que 2 de 4 parezca «la mitad de los lectores». Muestra siempre la base, las unidades y la fecha de corte.

Redacta una lectura en tres partes: lo que se observa, lo que podría explicarlo y lo que falta saber. Por ejemplo: «La venta directa registrada subió de 30 a 45 entre trimestres. Puede deberse a la preventa o a la mención en una radio local; no tenemos forma de separar ambas. Falta el reporte de dos viveros». Esa estructura permite decidir sin fingir certeza y deja a otros corregirte.

### De la tabla a la decisión

El último paso es convertir el reporte en una acción, o en la decisión explícita de no actuar. Supón que el resumen muestra que la feria y la web concentran la mayor parte de las ventas conocidas y que de las librerías no sabes casi nada. Hay varias lecturas posibles y no todas piden lo mismo. Podrías concentrar esfuerzo en los canales que informan, pero eso premiaría al canal que se mide y no necesariamente al que más vende. Podrías pedir a cinco librerías sus ventas al lector, lo que cuesta unas llamadas y llena el hueco más importante. O podrías esperar al siguiente reporte del distribuidor.

Elige la acción que más reduzca la incertidumbre con menos costo. Escríbela con responsable y fecha: «llamar a cinco librerías antes del día quince para saber cuántos ejemplares quedan». Así el reporte no termina en un archivo sino en una pregunta que alguien responderá. En la revisión siguiente, comienza por esa respuesta antes de mirar cifras nuevas.

Cuidado también con decidir sobre una sola cifra llamativa. Un canal que dobló sus ventas de 3 a 6 ejemplares no ha cambiado el negocio. Mira el valor absoluto, el margen que deja y las horas que pide, los tres juntos, antes de mover recursos de un lado a otro.

### Contar lo que se decidió

Guarda, junto a cada reporte, la decisión que se tomó con él y lo que se esperaba que pasara. En la revisión siguiente compara. Si se decidió reimprimir porque las ventas subían y se detuvieron, no hace falta buscar culpables: basta preguntar qué dato se interpretó de más. Con dos o tres ciclos, la editorial aprende cuáles de sus señales anticipan algo y cuáles solo hacen ruido. Ese aprendizaje no sale de ninguna fuente externa; solo aparece si las decisiones quedan escritas al lado de los números que las motivaron.

### Privacidad y confidencialidad

Los reportes de venta directa traen datos de personas. Para analizar, agrega y elimina nombres y direcciones. Los datos de librerías pueden ser confidenciales por contrato. Comparte solo lo necesario y sabe quién puede abrir cada archivo.

### Con qué frecuencia y quién

Un sistema de datos que depende de la buena voluntad se abandona en la segunda semana difícil. Fija un ritmo realista: por ejemplo, anotar ventas directas al momento, cargar reportes el día que llegan y revisar el conjunto el primer lunes de cada mes. Nombra a una persona responsable de cada paso y a una suplente. Si la revisión mensual no puede hacerse, mejor declarar el último corte que mostrar cifras mezcladas de fechas distintas.

El tiempo dedicado también es un costo. Si reunir los datos de un canal consume una hora al mes y ese canal vende tres libros, quizá convenga revisarlo por trimestre o dejar de atenderlo. La calidad que necesitas depende del valor de la decisión que alimenta.

### Nombrar y guardar los archivos

Un sistema de carpetas modesto evita pérdidas. Una carpeta de originales, con nombres que empiecen por el periodo y el canal; una de tablas de equivalencias; una de resultados con la fecha de corte en el nombre. No sobrescribas un resultado anterior: guarda la versión nueva al lado, para poder explicar por qué una cifra cambió entre dos informes. Haz una copia de seguridad en otro lugar, porque un disco dañado puede llevarse años de ventas. Define quién puede leer cada carpeta, especialmente la que contiene datos de compradores, y cuánto tiempo se conservan según la norma que te corresponda.

La misma regla vale para lo que compartes fuera de la editorial: un resumen sin fecha de corte ni fuentes circula durante meses y termina citado como si fuera actual. Ponle siempre ambas cosas, además de una línea sobre lo que no incluye.

## Ejemplo guiado

### Caso 1: cinco fuentes en una tabla

Todo ficticio.

**Fuentes del segundo trimestre.** Distribuidor: 150 enviados, 20 devueltos, sin ventas al lector. Web: 45 vendidos. Marketplace: 18 vendidos, 2 devueltos. Feria: nota manual, 62 vendidos. Vivero: correo, «se vendieron unos diez».

**Paso 1, mapear.** Cada fuente al esquema. La columna «vendidas al lector» queda vacía en el distribuidor.

**Paso 2, limpiar.** La planilla del marketplace trae una fila «TOTAL» que se quita; si se sumara, aparecerían 36.

**Paso 3, preguntar.** El «unos diez» del vivero se reemplaza tras un mensaje por 11, con su fecha. La nota de la feria se revisa con la hoja de ventas: 60, no 62.

**Paso 4, tabla resumen.**

| Canal | Al lector | Enviado neto | Calidad |
| --- | --- | --- | --- |
| Distribuidor | sin dato | 130 | Media |
| Web | 45 | no aplica | Alta |
| Marketplace | 16 | no aplica | Alta |
| Feria | 60 | no aplica | Media |
| Vivero | 11 | no aplica | Media |

**Paso 5, lectura.** Ventas conocidas al lector: 132. No se suma al distribuidor porque mide otra cosa. La editorial puede decir: «al menos 132 lectores compraron por canales que informan; las librerías recibieron 130 netos, sin saber cuántos vendieron».

### Caso 2: la nota de calidad

Muestra ficticia:

> «Distribuidor: trimestral, llega 45 días después del cierre; informa envíos y retornos, no ventas al lector. Feria: registro manual; una diferencia de 2 unidades corregida con la hoja de cobros. Vivero: cifra confirmada por correo. No comparar el trimestre con el anterior sin recordar que la feria no existió entonces».

### Caso 3: dos fuentes que se contradicen

Caso inventado. El distribuidor informa que una librería devolvió 12 ejemplares. La librera dice que devolvió 8.

**Paso 1, no elegir todavía.** Ambos datos pueden ser ciertos si se refieren a cosas distintas.

**Paso 2, buscar el documento.** La librería tiene una guía de envío por 8 ejemplares de junio. El distribuidor tiene una nota por 12.

**Paso 3, explicar.** La nota del distribuidor incluye 4 ejemplares de otra librería cargados por error, que figuran con su nombre.

**Paso 4, corregir.** Se pide al distribuidor una rectificación por escrito. Mientras llega, la tabla registra 12 informados y una nota: «en disputa, 4 probablemente mal asignados». No se cambia el dato original en la carpeta de originales ni se sobrescribe sin rastro.

**Paso 5, verificar después.** La liquidación siguiente muestra el ajuste. Se cierra la incidencia y se actualiza el stock. La lección: cada corrección lleva fecha, fuente y motivo.

## Práctica

### Taller: reporte unificado

**Materiales.** Al menos tres fuentes de datos, reales y anonimizadas o las del caso; una hoja de cálculo.

**Tiempo.** Unos 120 minutos.

1. **Inventario de fuentes (15 min).** Qué mide, cada cuánto llega, qué periodo cubre y con qué retraso.
2. **Diccionario (20 min).** Columnas y definiciones.
3. **Originales (10 min).** Guarda copias sin tocar.
4. **Mapeo y limpieza (35 min).** Registra cada corrección.
5. **Conciliación (20 min).** Al menos una con pagos o stock.
6. **Reporte (20 min).** Resumen por canal y notas de calidad.

**Entregables.** `ventas-unificadas.csv`, `diccionario-datos.md` y `notas-calidad.md`.

### Prueba de lectura

Entrega el resumen a alguien y pregúntale cuántos lectores compraron. Si da una cifra con más certeza de la que tienes, reescribe.

## Ejercicios

### 1. Qué mide

Para «envíos a librerías», «descargas pagadas» y «depósito del distribuidor», di qué mide cada uno.

**Criterio de aceptación:** tres respuestas distintas. **Solución:** venta al canal, venta al lector digital e ingreso cobrado.

### 2. Total con duplicado

Un reporte tiene 12, 8, 5 y una fila «total 25». ¿Qué da la suma ingenua y la correcta?

**Criterio:** dos cifras. **Solución:** 50 y 25.

### 3. Tasa

Enviados 200, devueltos 30 hasta hoy. ¿Qué tasa informas?

**Criterio:** cifra con salvedad. **Solución:** 15 % provisional; puede subir.

### 4. Mapear

Mapea tres columnas de un reporte con nombres extraños.

**Criterio:** equivalencia y duda declarada. **Pista:** pregunta antes de inventar.

### 5. Frase honesta

Reescribe: «La feria triplicó las ventas del libro».

**Criterio:** sin causalidad no probada. **Solución comentada:** «en el trimestre con feria se registraron 60 ventas directas en ella; no tenemos datos para saber cuántas habrían ocurrido sin ella».

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Total inflado | Filas de totales o duplicados | Filtrar y revisar unicidad |
| Canal «sin ventas» | Reporte no recibido | Marcar falta, no cero |
| Comparación injusta | Periodos distintos | Mostrar fecha de corte |
| Envíos llamados ventas | Definiciones mezcladas | Separar columnas |
| Cifras que no cuadran con pagos | Comisiones o plazos | Conciliar y anotar |
| Causa atribuida sin prueba | Coincidencia temporal | Escribir «coincidió con» |

El error más grave es sustituir un hueco por un cero: convierte la ignorancia en una mala noticia. El segundo es sumar ventas al canal y al lector, porque el total parece mayor y esconde que parte de los ejemplares aún está en las estanterías.

## Autoevaluación

**1. ¿Qué diferencia hay entre venta al canal y al lector?**

<details><summary>Respuesta</summary>

La primera es lo que se factura a quien revende; la segunda, lo que compra el usuario final. Pueden diferir mucho por el stock en tiendas y las devoluciones.

</details>

**2. ¿Por qué un espacio vacío no es un cero?**

<details><summary>Respuesta</summary>

Porque significa que la fuente no informa ese dato; sustituirlo por cero altera totales y conclusiones.

</details>

**3. ¿Para qué guardar el original?**

<details><summary>Respuesta</summary>

Para rastrear correcciones, rehacer la tabla y responder reclamos.

</details>

**4. ¿Qué identificador usar para unir?**

<details><summary>Respuesta</summary>

El ISBN por formato, con tabla de equivalencias para códigos de plataforma.

</details>

**5. ¿Qué es conciliar?**

<details><summary>Respuesta</summary>

Comparar registros del mismo hecho, como reportes y pagos, y explicar diferencias.

</details>

**6. ¿Por qué un servicio de mercado no basta?**

<details><summary>Respuesta</summary>

Cubre solo puntos adheridos y algunos mercados; no ve ferias ni talleres.

</details>

**7. ¿Puedes decir que una promoción causó un alza?**

<details><summary>Respuesta</summary>

Solo con una comparación que lo sustente; en general, se dice que coincidieron.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Venta al canal | sell-in | Unidades facturadas a quien revende. |
| Venta al lector | sell-out | Unidades compradas por el usuario final. |
| Esquema de datos | data schema | Estructura de columnas común. |
| Diccionario de datos | data dictionary | Definición de cada campo. |
| Conciliación | reconciliation | Comparación y explicación de diferencias entre registros. |
| Desfase | reporting lag | Tiempo entre el hecho y el dato. |
| Calidad del dato | data quality | Grado en que sirve para decidir. |

## Evidencia y criterio de aceptación

El artefacto es `ventas-unificadas.csv` con `notas-calidad.md`: reporte unificado de ventas por canal para un título con notas de calidad de datos.

Lista de verificación:

- Cada fuente está descrita: qué mide, periodo, retraso.
- Hay esquema y diccionario.
- Los originales se conservan sin cambios.
- Ventas al canal y al lector están separadas.
- Los huecos se marcan como huecos.
- Hay al menos una conciliación y notas de calidad.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Definiciones | Mezcladas | Claras | Con diccionario y ejemplos |
| Limpieza | Sin registro | Correcciones anotadas | Reproducible desde originales |
| Interpretación | Sin límites | Con salvedades | Separa hecho, hipótesis y pendiente |

## Límites

La clase no enseña estadística avanzada ni herramientas de visualización. Tampoco cubre la integración automática entre sistemas, que tiene sentido cuando el volumen crece, ni la medición de audiencias en redes o sitios web, cuyos números responden a otras definiciones y no deben sumarse a las ventas. Si los usas como contexto, ponlos en una sección separada y di de qué herramienta salen. Las fuentes, los formatos y la disponibilidad de servicios de mercado varían por país y cambian. Las cifras son inventadas.

El uso de datos personales y los acuerdos de confidencialidad se rigen por la ley y los contratos aplicables; no es asesoría legal. En ética, no publiques cifras de otros sin permiso ni infles las tuyas para parecer más grande. Si usas inteligencia artificial para limpiar o resumir, no subas datos personales ni confidenciales sin revisar condiciones, verifica los totales contra el original y declara el uso.

### ¿Qué hago si un canal no entrega detalle?

Pide lo mínimo que necesitas por escrito: unidades, periodo y identificador. Si no es posible, registra el total que entregue, con nota de calidad baja, y no lo repartas inventando títulos o meses. Considera si ese canal merece seguir cuando no puedes saber qué se vende en él.

### ¿Cuánto historial debo guardar?

El que necesiten tus contratos, la ley y tus decisiones. Las regalías y las obligaciones tributarias suelen exigir conservar respaldos durante años, con plazos que varían según el país, así que pregunta a un contador. Para analizar estacionalidad conviene tener al menos varios ciclos completos del mismo título o de títulos parecidos. Lo que ya no tenga utilidad ni obligación, sobre todo si incluye datos personales, debe eliminarse de forma segura en lugar de acumularse indefinidamente. Anota la regla que decidas para que no dependa de quién esté.

### ¿Qué hago cuando dos personas cuentan distinto?

Pide que cada una muestre qué filas sumó y con qué definición. Casi siempre una incluyó envíos y otra ventas al lector, o usaron fechas de corte diferentes. Resuelvan la definición primero, escríbanla en el diccionario y solo entonces comparen los totales. Si aun así difieren, vuelvan a los archivos originales y recorran juntas las filas del periodo en disputa.

### ¿Cómo informo a la autora?

Explica qué mide cada cifra y hasta cuándo llega, y distingue lo que se envió a tiendas de lo que se vendió. La liquidación de regalías sigue el contrato y puede usar otra base.

### ¿Vale la pena pagar un servicio de mercado?

Depende de tu tamaño, tu mercado y lo que decidirás con ese dato. Pregunta por cobertura, periodicidad y precio antes, y compara con lo que ya puedes reunir.

## Fuentes

- Giles Clark y Angus Phillips, *Inside Book Publishing*, varias ediciones. Qué respalda: el uso de la información de ventas en las decisiones editoriales (sugerida, no consultada en esta versión).
- John B. Thompson, *Merchants of Culture*, 2010. Qué respalda: la relevancia de los datos de punto de venta en la industria (sugerida, no consultada en esta versión).
- EDItEUR, ONIX for Books, versión 3.1, revisión 3.1.3. Qué respalda: el estándar de intercambio de información de producto que ayuda a identificar ediciones (oficial, consultada el 2026-12-26).
- International ISBN Agency, manual de usuarios del ISBN. Qué respalda: la asignación de identificadores por forma de producto (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Esta clase alimenta Gestión de stock y reimpresiones y se apoya en Consignación, devolución y descuentos. Continúa en Datos, analítica y economía editorial y en Liquidaciones y auditoría de regalías.

El siguiente paso es Trazabilidad y sostenibilidad logística. Allí los datos sirven para otra cosa: saber de qué tirada es cada ejemplar, por dónde pasó y qué impacto tuvo moverlo. Tu esquema unificado puede sumar una columna de lote.

---

<div align="center">

**[← Clase 40.13](../../40/13/README.md) · [📘 Bloque 40](../../../partes/40-cadena-de-suministro-distribucion-y-ventas.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 40.15 →](../../40/15/README.md)**

[⏮ Bloque 39](../../../partes/39-direccion-y-gerencia-editorial.md) · [Bloque 41 ⏭](../../../partes/41-marketing-del-libro-y-comunidad.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
