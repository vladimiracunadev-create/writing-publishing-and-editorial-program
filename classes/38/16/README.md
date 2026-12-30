<div align="center">

# 📗 Clase 38.16 — Indicadores clave de una editorial (KPI)

**Bloque 38 · La editorial como empresa · clase 16 de 24**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 38.15](../../38/15/README.md) · [📘 Bloque 38](../../../partes/38-la-editorial-como-empresa.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 38.17 →](../../38/17/README.md)**

[⏮ Bloque 37](../../../partes/37-propiedad-intelectual-y-derechos.md) · [Bloque 39 ⏭](../../../partes/39-direccion-y-gerencia-editorial.md)

</div>

---

**Roles que más usan esta parte:** [Editor/a de adquisiciones](../../../roles/editor-adquisiciones.md) · [Editor/a de colección o serie](../../../roles/editor-coleccion.md) · [Gerente / director/a editorial](../../../roles/gerente-editorial.md) · [Gerente comercial y de ventas](../../../roles/gerente-comercial-ventas.md) · [Publisher y fundador/a de microeditorial](../../../roles/publisher-microeditor.md) · [Productor/a audiovisual y escénico](../../../roles/productor-audiovisual-escenico.md)

## Antes de empezar

A esta altura del bloque has producido muchos números: costos, márgenes, punto de equilibrio, flujo de caja, presupuesto, existencias y un cronograma. Cada uno responde a una pregunta. El problema de una editorial pequeña no suele ser la falta de datos sino el exceso de datos sueltos que nadie mira, o la obsesión por uno solo que engaña.

Traes de clases anteriores la diferencia entre resultado y caja, la idea de costo fijo y variable, el concepto de precio neto, las liquidaciones de distribución y las devoluciones, y el control de fechas. Aquí elegirás unos pocos indicadores, los definirás por escrito y acordarás qué hacer cuando cambien.

El caso es el mismo y es ficticio: Editorial Arrayán, con diez títulos, dirigida por Inés Valdés con apoyo de Tomás Rey. Las cifras están inventadas en unidades monetarias (um). Ninguna sirve como referencia de mercado.

Al terminar producirás un archivo llamado `tablero.csv`, acompañado de `definiciones.md`: cinco indicadores, cada uno con definición, fórmula, fuente del dato, frecuencia, umbral de alerta y acción prevista.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar qué es un indicador clave y distinguirlo de un dato cualquiera o de una meta.
2. Definir un indicador con fórmula, unidad, periodo, fuente y responsable de forma que dos personas obtengan el mismo número.
3. Calcular ventas netas, tasa de devolución, rotación de inventario, margen, cumplimiento de fechas y costo real frente a presupuesto.
4. Detectar cuándo un indicador engaña por el denominador, el periodo, la mezcla de productos o el incentivo que genera.
5. Fijar umbrales de alerta con una acción asociada y una persona responsable.
6. Armar un tablero de cinco indicadores que quepa en una pantalla y se revise con regularidad.

## Por qué importa

Inés está contenta: el libro de narrativa *La orilla* salió en abril y en mayo la distribuidora facturó 900 ejemplares. Decide reimprimir 800 más. En septiembre llega la liquidación: las librerías devolvieron 380. La reimpresión está casi intacta en el almacén, ocupa espacio y el dinero de imprimirla no volverá pronto. Nadie mintió: Inés miró el número equivocado.

Un indicador bien definido habría mostrado las ventas netas y una tasa de devolución que aún no se podía conocer, así que habría mostrado, al menos, que la facturación inicial no es venta final. Medir no quita la incertidumbre, pero impide que la ignores.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Definición | Fórmula, fuente y periodo escritos | Dos personas obtienen el mismo número |
| Ventas netas | Vendido menos devuelto | Evita celebrar lo que volverá |
| Rotación | Relación entre venta y existencias | Muestra dinero inmovilizado |
| Margen | Lo que queda tras costos directos | Distingue vender mucho de ganar |
| Cumplimiento | Fechas logradas frente a comprometidas | Revela problemas de proceso |
| Umbrales | Valor que dispara una acción | Convierte el dato en decisión |

## La idea, paso a paso

### Dato, indicador, meta

Un **dato** es un registro: se facturaron 900 ejemplares. Un **indicador** es una medida definida que se sigue en el tiempo para informar una decisión: tasa de devolución del título a los seis meses. Una **meta** es el valor que deseas alcanzar: que no pase del 20 %. Un **umbral** es el valor que obliga a mirar: si supera el 30 %, se revisa la tirada de las próximas reimpresiones.

La sigla KPI, del inglés para indicador clave de desempeño, insiste en la palabra «clave»: son pocos, los ligados a lo que decides. No es clave aquello que puedes mirar y nada más.

**Ejemplo.** Seguir el número de correos recibidos es un dato sin decisión asociada. Seguir los días entre la entrega del manuscrito y la publicación es un indicador, porque permite decidir cuántos libros caben en un año.

**Contraejemplo.** «Nuestro KPI es la calidad» no es un indicador mientras no se diga cómo se observa: por ejemplo, erratas detectadas después de publicar por cada cien páginas, con la advertencia de que solo ve lo que alguien reportó.

### Empieza por la decisión

El orden natural de quien tiene datos es mirarlos todos y ver qué sale. Es un error. Empieza por las decisiones que tomas una y otra vez: ¿reimprimo? ¿Acepto otro título en la línea? ¿Bajo el precio en ferias? ¿Contrato más apoyo de corrección? ¿Tengo caja para la temporada?

![Secuencia de cinco pasos para construir un indicador: decisión, pregunta, fórmula y fuente, umbral y acción acordada](../../../assets/diagramas/clases/38-16-1.svg)

La secuencia muestra que el indicador nace de una decisión y termina en una acción. Se ve que si no puedes completar el último paso, probablemente no necesitas el indicador. Deja de valer en el periodo inicial de una línea nueva, cuando todavía no sabes qué decidirás: ahí es legítimo observar un tiempo sin umbral, con fecha para decidir qué se hará con lo aprendido.

### Definir por escrito

Un indicador sin definición produce discusiones en vez de decisiones. La ficha de definición tiene: nombre, pregunta que responde, fórmula, unidad, periodo, fuente del dato, fecha de corte, quién lo calcula, quién lo usa, umbral, acción y limitaciones conocidas.

La **fuente** es el documento o sistema del que sale cada número: informe de la distribuidora, registro de ventas directas, contabilidad, hoja de producción. La **fecha de corte** dice hasta cuándo llegan los datos. Un informe de distribuidora de septiembre puede referirse a ventas de agosto; si lo mezclas con ventas directas de septiembre, el total no significa nada.

**Ejemplo de ficha.** *Tasa de devolución.* Pregunta: ¿cuánto de lo entregado vuelve? Fórmula: ejemplares devueltos divididos entre ejemplares entregados a librerías del mismo lote. Unidad: porcentaje. Periodo: acumulado desde la salida, leído a los 3, 6 y 12 meses. Fuente: liquidaciones de la distribuidora. Responsable: Tomás. Umbral: más de 30 % a los seis meses. Acción: no reimprimir sin revisar puntos de venta y conversar con la distribuidora. Limitación: las devoluciones llegan con retraso; a los tres meses subestima.

### Cuatro familias de preguntas

Para no dejar puntos ciegos, ayuda agrupar las preguntas en cuatro familias. Las de **dinero** miran si la casa puede pagar y si gana: caja, margen, concentración. Las de **mercado** miran si los libros encuentran lectores: ventas netas, devoluciones, reimpresiones, venta directa. Las de **proceso** miran si la casa trabaja bien: tiempos, fechas, costo frente a presupuesto, errores detectados tarde. Las de **capacidad** miran si el equipo aguanta: horas comprometidas, proyectos simultáneos, dependencia de una sola persona.

Un tablero con cinco indicadores de dinero avisará de un problema de caja y no verá que la producción se atrasa por sobrecarga. Uno solo de proceso puede mostrar fechas cumplidas en una empresa que pierde dinero. Procura que tus cinco cubran al menos tres familias, y anota qué dejas sin mirar. Decidirlo de forma consciente es distinto de no haberlo pensado.

**Ejemplo.** La primera lista de Inés tiene ventas totales, ingresos, margen, seguidores en redes y novedades publicadas. Cuatro son de mercado o de dinero sin caja y una no está ligada a ninguna decisión. La segunda cambia seguidores por caja mínima y novedades por cumplimiento de fechas.

### Ventas netas

Las **ventas netas** son los ejemplares vendidos menos los devueltos, y en dinero, los ingresos después de descuentos y devoluciones. Es la base de casi todo lo demás. Distingue tres momentos: **entregado** (salió del almacén), **vendido por el punto de venta** (alguien lo compró, si la distribuidora informa ese dato) y **cobrado** (llegó el dinero).

![Comparación entre mirar solo ejemplares facturados y mirar ventas netas de devoluciones para un mismo título](../../../assets/diagramas/clases/38-16-2.svg)

La comparación muestra el mismo título visto de dos maneras. Se ve que la lectura de facturado habría llevado a reimprimir, mientras la neta habría pedido esperar. La conclusión es que el número de salida es un anticipo provisional de una venta posible. Deja de valer en venta en firme, donde no hay devolución: ahí entregado y vendido por la editorial coinciden, aunque siga sin saberse si el lector compró el libro.

**Cálculo.** Se entregaron 900, volvieron 380: ventas netas 520. Con un neto de 6 um por ejemplar, el ingreso es 3.120 um y no 5.400 um. La diferencia, 2.280 um, es la cantidad que la caja no verá, además del costo de almacenar y eventualmente destruir o liquidar lo devuelto.

### Tasa de devolución

La tasa es devueltos entre entregados. Su lectura depende del tiempo: a los dos meses puede ser cero y a los diez, altísima. Compara títulos a la misma edad. Y compara por canal: una feria no devuelve; una cadena de librerías puede devolver bastante.

No existe un valor universalmente correcto. Depende del género, del canal, del país y del tipo de acuerdo. Lo útil es tu propia historia: qué devolvían tus libros de narrativa antes y qué devuelve este.

**Límite.** Una tasa baja puede deberse a que pediste pocas entregas y la distribuidora no llegó a puntos donde habría vendido. Menos devoluciones no es siempre mejor si reduce las ventas netas.

### Rotación de inventario y meses de existencias

La **rotación** mide cuántas veces vendes el equivalente de tu inventario en un periodo. Una forma sencilla: ejemplares netos vendidos en el año dividido entre existencias promedio. Los **meses de existencias** son la otra cara: existencias actuales divididas entre la venta neta media mensual reciente.

**Ejemplo.** *La orilla* tiene 1.000 ejemplares en almacén después de la reimpresión y vende, netos, 40 al mes. Los meses de existencias son 25. Es decir, a ese ritmo tardará más de dos años en agotarse. Eso es dinero inmovilizado y costo de almacenamiento. La acción posible: suspender reimpresiones, preparar venta en ferias, proponer lotes a escuelas, revisar el precio de saldo con cuidado porque puede afectar la relación con librerías y, según el país, las normas de precio del libro.

Cuidado con la media. Si el libro se vende de golpe en la feria de octubre y casi nada en enero, el promedio de tres meses engaña. Elige el periodo de acuerdo con la estacionalidad.

### Reimpresiones y ventas directas

Dos indicadores pequeños ayudan mucho a una casa como Arrayán. La **proporción de venta directa** es la parte del ingreso que llega sin intermediarios, en ferias y en la web. Suele tener mayor margen por ejemplar y cobro inmediato, así que su caída puede tensar la caja aunque las unidades totales se mantengan. Se calcula como ingreso directo dividido entre ingreso total del periodo.

La **tasa de reimpresión** indica qué parte de los títulos del año se reimprimieron y con qué resultado. Reimprimir es una señal de éxito solo si la segunda tirada también se vende. Anota para cada reimpresión cuántos ejemplares quedan un año después. Si a menudo queda la mitad, tu regla para reimprimir está mal, no tus libros.

**Contraejemplo.** Una casa presume de reimprimir cuatro títulos en un año. Tres de esas reimpresiones siguen en cajas dieciocho meses después. El indicador de «reimpresiones realizadas» sonaba a éxito y medía, en realidad, decisiones apresuradas.

### Margen y contribución

El **margen de contribución** por título es el ingreso neto menos los costos que dependen de él: impresión, regalías, comisiones y, según el caso, envío. Lo que queda ayuda a pagar los costos fijos de la casa. Dos libros con las mismas ventas pueden dejar contribuciones muy distintas.

| Título | Ventas netas | Neto/ej. (um) | Variable/ej. (um) | Contribución (um) | Preparación (um) |
| --- | --- | --- | --- | --- | --- |
| La orilla | 520 | 6,0 | 3,0 | 1.560 | 2.800 |
| Humedales | 480 | 9,0 | 3,5 | 2.640 | 3.200 |

Leído con cuidado: ninguno ha recuperado aún la preparación; *Humedales* está mucho más cerca y *La orilla* además arrastra una reimpresión en el almacén. El margen total sin descontar la preparación haría creer que ambos ganan.

El margen porcentual, contribución sobre ingreso neto, sirve para comparar títulos de distinto tamaño, pero no lo confundas con dinero: un porcentaje alto sobre ventas pequeñas paga poco.

### Costo real frente a presupuesto

Este indicador compara lo gastado con lo previsto por título o por partida: real dividido entre presupuestado, menos uno. Un +12 % en corrección repetido en varios libros dice que se presupuesta mal o que los manuscritos llegan peor de lo previsto, no que la correctora sea cara. Antes de actuar, pregunta por la causa.

### Tiempo de producción y cumplimiento de fechas

El **tiempo de producción** son los días entre la entrega del texto final y los libros disponibles. El **cumplimiento** es el porcentaje de hitos o de títulos entregados en la fecha comprometida originalmente. Define «fecha comprometida»: la primera, no la última reprogramada; si no, siempre cumples.

**Ejemplo.** De ocho títulos del año, cinco salieron en la fecha original: 62,5 %. Los tres atrasados comparten causa: el texto llegó tarde. La acción no es exigir más a producción sino ajustar contratos y plazos de entrega.

El promedio de atraso oculta casos extremos. Anota también la mediana y el peor, o simplemente la lista cuando son pocos títulos.

### Cómo calcular la caja mínima proyectada

Toma la proyección mensual de los próximos seis meses, con los cobros en el mes en que llegarán y los pagos en el mes en que saldrán. Calcula el saldo al final de cada mes: saldo anterior más cobros menos pagos. El indicador es el menor de esos seis saldos, junto con el mes en que ocurre.

**Ejemplo hipotético.** Saldo inicial 9.000 um. Junio: entran 4.000 y salen 5.500, queda 7.500. Julio: entran 2.000 y salen 5.000, queda 4.500. Agosto: entran 1.800 y salen 4.200, queda 2.100. Septiembre: entran 3.000 y salen 4.000, queda 1.100. Octubre: entran 7.000 y salen 4.500, queda 3.600. Noviembre: entran 6.000 y salen 3.500, queda 6.100. El mínimo es 1.100 um en septiembre. Con un umbral de 3.000 um, la alerta se enciende meses antes de que falte dinero, que es exactamente para lo que sirve.

Ese número mejora o empeora al mover un solo pago. Prueba qué pasa si la imprenta se divide en dos cuotas o si un cobro se atrasa un mes. Esa sensibilidad muestra de qué depende realmente tu tranquilidad.

### Indicadores de caja y concentración

El saldo de caja proyectado mínimo de los próximos seis meses es quizá el indicador más urgente de una casa pequeña: dice si podrás pagar. Los **meses de cobertura** dividen la caja disponible entre los gastos fijos mensuales. La **concentración** es el porcentaje de ingresos que viene de tu mayor cliente o fuente; si pasa de cierta proporción que tú fijas, hay riesgo.

**Ejemplo.** Arrayán tiene 9.000 um en caja y gastos fijos de 3.000 um al mes: tres meses de cobertura, antes de cobrar nada. Su mayor cliente, una institución, aporta el 35 % del ingreso previsto. Ambos datos juntos piden buscar una segunda institución y aplazar una compra no urgente.

### Cuándo engaña un indicador

Todo indicador puede engañar de cuatro maneras habituales.

Por el **denominador**: una tasa de devolución sobre lo entregado en el mes mezcla entregas nuevas con devoluciones de entregas antiguas y puede dar más de cien por ciento. Usa lotes o acumulados.

Por el **periodo**: comparar un diciembre con un febrero en un mercado estacional no dice nada. Compara con el mismo periodo del año anterior cuando puedas.

Por la **mezcla**: si vendes más libros baratos, el ingreso promedio por ejemplar baja aunque cada libro se venda igual. Separa por línea.

Por el **incentivo**: si premias las novedades publicadas, aparecerán novedades apresuradas; si premias las ventas facturadas, se entregará de más. Esto se conoce de forma general como el hecho de que una medida usada como objetivo deja de ser buena medida: la gente se adapta a ella.

**Contraejemplo.** Arrayán fija como meta «reducir devoluciones» y la distribuidora entrega menos ejemplares a las librerías. La tasa baja, las ventas netas también. El objetivo era ventas netas con una tasa tolerable, no una tasa baja a cualquier costo. Por eso los indicadores se leen en pares que se vigilan entre sí.

### Alertas en pares

Un indicador vigila a otro cuando cualquier forma fácil de mejorar el primero empeora el segundo. Ejemplos de pares útiles: devoluciones y ventas netas; velocidad de producción y errores detectados tras publicar; novedades por año y contribución promedio por título; margen porcentual y ventas en unidades; cumplimiento de fechas y horas extra del equipo.

Al revisar, mira el par completo. Si los tiempos de producción bajan y las erratas suben, no hubo mejora, hubo traslado del problema al lector. Si las ventas netas suben y el margen baja, quizá se vendió con grandes descuentos; si las dos suben, tienes una señal más confiable.

### Las erratas como indicador

El número de erratas detectadas después de publicar tiene una trampa que conviene entender: depende de cuánta gente lee el libro y de quién reporta. Un título muy leído acumula más avisos. Puedes normalizar por cada cien páginas y por nivel de gravedad, y anotar el canal por el que llegó. Aun así, trátalo como una señal que invita a revisar el proceso, no como medida de la calidad de una persona.

### Elegir cinco

Para una casa pequeña, cinco suele bastar: caja mínima proyectada o meses de cobertura; ventas netas por título; meses de existencias o rotación; contribución frente a preparación; cumplimiento de fechas. Si eres más de traducción, quizá añadas anticipos no recuperados; si vendes por suscripción, retención de suscriptores.

![Tres niveles anidados de indicadores: del negocio completo, de cada línea o colección y de cada título o proyecto](../../../assets/diagramas/clases/38-16-3.svg)

Las capas muestran que algunas medidas pertenecen a la casa entera, otras a una línea y otras a un título. La conclusión es que un indicador debe leerse en el nivel donde se decide. Deja de valer en editoriales con un solo título activo, donde los tres niveles casi se confunden.

### Un título visto de punta a punta

Para ver los indicadores juntos, sigue un solo libro a lo largo de un año. Al salir, lo único que tienes son datos de entrega y las reservas previas; la contribución es negativa porque la preparación ya se pagó. A los tres meses conoces las primeras ventas directas y una devolución parcial, que todavía no dice mucho. A los seis meses la tasa de devolución empieza a ser legible y las existencias muestran cuánto dinero está quieto. A los doce meses puedes saber si el título recuperó la preparación, cuántos meses de existencias quedan y si conviene reimprimir.

Cada corte pide una decisión distinta. A los tres meses, quizá reforzar la promoción o hablar con las librerías. A los seis, decidir si se reimprime y en qué cantidad. A los doce, decidir si el título pasa al fondo, si se hace una edición de bajo costo, si se ofrece el derecho a otra casa o si se liquida. Anotar en la ficha del título qué se decidió en cada corte y qué indicador lo motivó crea una memoria que hará mejor la siguiente decisión.

**Límite.** Con pocos títulos, lo que aprendas de uno no se generaliza. Un ensayo de temporada y una novela de autor desconocido tienen ciclos distintos, y aplicar a uno la regla aprendida con el otro puede llevar a una mala reimpresión o a retirar demasiado pronto un libro que vende lento pero constante.

### La revisión

Revisa el tablero con una frecuencia que permita actuar: la caja, semanal o quincenal en meses tensos; las ventas y devoluciones, mensual o con cada liquidación; el cumplimiento, al cierre de cada proyecto. En la revisión, para cada alerta, anota la causa probable, la acción y la fecha. Si ninguna alerta produce nunca una acción, cambia el umbral o elimina el indicador.

### Datos de calidad antes que gráficos

Antes de calcular, revisa que los datos estén completos y sin duplicados. Un título con dos nombres en dos hojas producirá dos títulos. Usa un identificador único por edición. Guarda la versión de cada informe. No rellenes huecos con estimaciones sin marcarlas. Un tablero bonito sobre datos malos da seguridad falsa, que es peor que no tener tablero.

Si manejas datos de lectores, recoge y guarda solo lo necesario y respeta el consentimiento; las reglas dependen de la ley aplicable.

### Quién mira qué

El mismo tablero no sirve igual a todos. La dirección necesita caja, contribución y concentración; producción, fechas y costo frente a presupuesto; quien vende, ventas netas, existencias y devoluciones por canal. Si entregas a cada persona cinco cifras que no puede cambiar, dejará de mirarlas. Muestra a cada quien lo que puede mover y lo que necesita saber, y conserva una sola definición para cada indicador, de modo que la cifra de una reunión coincida con la de otra.

### Lo que no se mide

No todo lo valioso cabe en un tablero: la confianza de un autor, la reputación de una colección, el aporte cultural de un libro que vende poco. No inventes una cifra para ellos. Puedes registrar señales cualitativas, como reseñas, invitaciones o pedidos de escuelas, sin convertirlas en un número falso. El tablero informa una parte de la decisión; el criterio editorial sigue siendo necesario.

### Cuando el dato llega tarde

En el libro, casi todos los números llegan con retraso. Las ventas en librería se conocen semanas después, las devoluciones meses más tarde y la recuperación de un título, a veces, al año siguiente. Si esperas al dato definitivo para actuar, actuarás tarde. La solución no es adivinar, sino combinar **indicadores anticipados**, que se mueven antes, con **indicadores de resultado**, que confirman después.

Un indicador anticipado puede ser el número de ejemplares pedidos antes de la salida, las reservas en la web, las invitaciones a presentar el libro o el número de librerías que aceptaron recibirlo. Ninguno garantiza nada, pero permite ajustar la tirada antes de imprimir. El indicador de resultado, las ventas netas a doce meses, te dirá si el anticipado merecía tu confianza. Anota ambos en la misma ficha del título y, pasado un año, compara: descubrirás qué señales en tu casa anticipan de verdad.

**Ejemplo.** Arrayán observa que en sus tres ensayos anteriores las ventas netas del primer año fueron cerca de cuatro veces las reservas previas. Con tres casos no es una regla, solo una pista; la anota como supuesto y la revisará con cada título nuevo.

### Comparar con quién

Un valor aislado no dice si es bueno. Puedes compararlo con tu propio pasado, con tu plan, con títulos parecidos de tu catálogo o con referencias externas. Las dos primeras son las más fiables porque se miden igual. Las referencias externas del sector, cuando existen, suelen usar definiciones y mercados distintos; úsalas como contexto y nunca como verdad sobre tu casa, y anota de dónde salen y de qué año son.

Cuando tengas muy pocos títulos, evita promediar: un promedio de dos libros muy distintos no describe a ninguno. Muestra los dos valores y la razón por la que difieren.

## Ejemplo guiado

Caso ficticio con cifras hipotéticas.

### Paso 1: las decisiones

Inés anota sus decisiones recurrentes: reimprimir, aceptar un título nuevo, programar la caja, pedir apoyo de corrección y revisar la distribuidora.

### Paso 2: cinco indicadores

Elige: caja mínima proyectada a seis meses; ventas netas por título a los seis meses; meses de existencias; contribución acumulada sobre preparación; cumplimiento de fecha comprometida.

### Paso 3: la ficha de uno

*Meses de existencias*: existencias en unidades divididas entre la venta neta media de los últimos seis meses; fuente, inventario y liquidaciones; frecuencia mensual; umbral, más de 18; acción, no reimprimir y preparar plan de salida del stock en 30 días; limitación, distorsiona en títulos estacionales.

### Paso 4: el tablero

| Indicador | Valor actual | Umbral | Estado | Acción |
| --- | --- | --- | --- | --- |
| Caja mínima 6 meses (um) | 2.100 en agosto | menor que 3.000 | Alerta | Pedir pago en cuotas a imprenta |
| Ventas netas *La orilla* 6 m | 520 | menor que 700 | Alerta | Revisar puntos de venta |
| Meses de existencias | 25 | mayor que 18 | Alerta | No reimprimir |
| Contribución/preparación | 56 % | menor que 70 % a 12 m | En observación | Ninguna hasta 12 m |
| Cumplimiento de fechas | 62,5 % | menor que 80 % | Alerta | Ajustar contratos de entrega |

### Paso 5: antes y después

**Antes** (correo de Inés): «Las ventas van bien, 900 salieron en mayo, hay que reimprimir».

**Después** (nota de revisión): «Ventas netas a seis meses, 520; existencias para 25 meses; no se reimprime. Caja mínima de 2.100 um en agosto: se pide a la imprenta pagar la mitad a la entrega y la otra a 60 días. Se conversará con la distribuidora sobre los puntos donde hubo más devoluciones antes de la próxima novedad».

### Paso 6: la segunda mirada

Tomás advierte que 380 devoluciones incluyen un envío duplicado a una cadena, con 120 ejemplares. La tasa real, descontado el error logístico, es menor. Se corrige el dato, se registra la causa y se mantiene la decisión de no reimprimir porque las existencias siguen siendo altas. El indicador no sustituye la investigación: la inicia.

### Paso 7: la revisión de octubre

Un mes después vuelven a mirar. La caja mínima subió a 3.400 um porque la imprenta aceptó dos cuotas; la alerta se apaga, pero se anota que el dinero sigue comprometido en noviembre. Los meses de existencias de *La orilla* bajaron a 19 tras la venta en la feria, todavía sobre el umbral. El cumplimiento de fechas sigue en 62,5 % porque no terminó ningún proyecto nuevo: un indicador que solo cambia al cerrar proyectos no puede moverse cada mes, y así lo aclaran en la ficha.

Inés decide reducir la frecuencia de revisión de dos indicadores a trimestral y mantener la caja semanal hasta diciembre. Tomás propone añadir las reservas previas como señal anticipada para la novedad de primavera, sin reemplazar ninguna de las cinco: la registran durante dos títulos en observación antes de decidir si merece un lugar. El tablero no es un documento terminado; se poda y se ajusta con la experiencia.

## Práctica

### Taller: tablero de cinco indicadores

**Materiales.** Hoja de cálculo, tu presupuesto anual, tu flujo de caja, el cronograma y datos de ventas reales o inventados de al menos tres títulos.

**Tiempo.** Unos 100 minutos.

1. **Lista decisiones (10 min).** Las cinco que más se repiten.
2. **Propón indicadores (15 min).** Dos por decisión, después reduce a cinco en total.
3. **Fichas (30 min).** Definición, fórmula, unidad, periodo, fuente, umbral, acción, responsable y limitación.
4. **Calcula (20 min).** Con los datos, marcando supuestos.
5. **Prueba de engaño (15 min).** Para cada indicador, inventa un caso en que suba o baje sin mejorar nada.
6. **Revisión (10 min).** Escribe tres acciones con fecha.

**Entregables.** `tablero.csv` y `definiciones.md`.

## Ejercicios

### 1. Define sin ambigüedad

Convierte «ventas del mes» en una definición que dos personas apliquen igual.

*Criterio:* canal, unidades o dinero, neto o bruto, fecha de corte y fuente. *Pista:* decide qué pasa con devoluciones de meses anteriores.

### 2. Meses de existencias

Existencias 1.200; ventas netas de los últimos seis meses: 30, 45, 40, 35, 200, 50 (mayo fue la feria). Calcula con media simple y discute.

*Solución comentada:* media 66,7; unos 18 meses. Sin la feria, media 40 y 30 meses. La cifra depende de si la feria se repite cada año.

### 3. Tasa mal hecha

En un mes se entregan 100 y se devuelven 150 de entregas anteriores. ¿Qué dice la tasa mensual y cómo la arreglas?

*Criterio:* señalar el 150 % sin sentido y usar lotes o acumulados.

### 4. Incentivo perverso

Elige un indicador y describe cómo alguien podría «cumplirlo» sin beneficiar a la casa. Propón el indicador que lo vigile.

*Criterio:* mecanismo concreto y contraindicador. *Pista:* novedades publicadas frente a contribución por título.

### 5. Umbral con acción

Para la concentración de clientes, define umbral, acción y responsable.

*Criterio:* número propio justificado, no universal. *Solución orientativa:* si un cliente supera el 30 % del ingreso previsto, la directora abre dos conversaciones nuevas en 60 días.

### 6. Cumplimiento

De diez hitos, siete en fecha original y tres reprogramados antes del plazo. ¿Cuánto es el cumplimiento? Discute las dos lecturas.

*Solución:* 70 % contra la original; 100 % contra la reprogramada, que no informa. Se reporta el original y se anota la causa.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Celebrar entregas como ventas | Se ignoran devoluciones | Ventas netas y lectura por antigüedad |
| Cifras distintas según quién calcula | No hay definición escrita | Ficha con fórmula, fuente y corte |
| Tablero enorme que nadie mira | Se incluye todo lo medible | Cinco indicadores ligados a decisiones |
| Alerta sin consecuencia | No hay acción ni responsable | Umbral con acción y fecha |
| Meta que distorsiona el comportamiento | Indicador único como premio | Pares que se vigilan |
| Comparaciones injustas | Periodos o edades distintas | Comparar a la misma antigüedad |

El error más frecuente es confundir salida del almacén con venta. El más serio es gobernar la casa con una sola cifra: toda cifra aislada se deja manipular, incluso sin mala intención.

## Autoevaluación

1. ¿En qué se diferencian un indicador y una meta?

<details><summary>Respuesta</summary>

El indicador mide algo en el tiempo; la meta es el valor que quieres alcanzar. Puedes medir sin meta, pero no definir una meta útil sin indicador.

</details>

2. ¿Por qué las devoluciones dificultan leer un libro recién publicado?

<details><summary>Respuesta</summary>

Porque llegan con retraso: a los pocos meses la tasa está subestimada y las ventas netas pueden bajar mucho después.

</details>

3. ¿Qué elementos mínimos debe tener una definición?

<details><summary>Respuesta</summary>

Fórmula, unidad, periodo, fuente, fecha de corte, responsable y, para actuar, umbral y acción.

</details>

4. ¿Qué dice una rotación baja?

<details><summary>Respuesta</summary>

Que las existencias tardan mucho en venderse: hay dinero inmovilizado y costo de almacenaje, salvo que la venta sea estacional y esté prevista.

</details>

5. ¿Por qué un margen porcentual alto puede no bastar?

<details><summary>Respuesta</summary>

Porque se aplica sobre pocas ventas; lo que paga los gastos fijos es la contribución en dinero.

</details>

6. ¿Cómo se evita que se manipule el cumplimiento de fechas?

<details><summary>Respuesta</summary>

Midiendo contra la fecha comprometida originalmente y registrando las reprogramaciones con su causa.

</details>

7. ¿Qué hacer con un indicador que nunca produce acciones?

<details><summary>Respuesta</summary>

Revisar su umbral o eliminarlo: si no cambia ninguna decisión, ocupa atención sin aportar.

</details>

8. ¿Se debe poner un número a la reputación?

<details><summary>Respuesta</summary>

No a la fuerza. Se pueden registrar señales cualitativas sin convertirlas en una cifra inventada.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Indicador clave | Key performance indicator | Medida definida y seguida para decidir |
| Meta | Target | Valor deseado de un indicador |
| Umbral | Threshold | Valor que dispara revisión o acción |
| Ventas netas | Net sales | Ventas menos devoluciones |
| Tasa de devolución | Return rate | Devueltos sobre entregados de un lote o acumulado |
| Rotación de inventario | Inventory turnover | Veces que se vende el equivalente de las existencias |
| Meses de existencias | Months of stock | Existencias sobre venta media mensual |
| Margen de contribución | Contribution margin | Ingreso neto menos costos variables |
| Cumplimiento | On-time delivery | Parte de compromisos logrados en fecha original |
| Fecha de corte | Cut-off date | Momento hasta el que llegan los datos |

## Evidencia y criterio de aceptación

**Artefacto:** tablero de cinco indicadores con definición, fórmula, fuente del dato y umbral de alerta.

Lista de verificación:

- Cinco indicadores, cada uno ligado a una decisión.
- Fichas completas con fórmula, fuente y corte.
- Cada umbral tiene acción y responsable.
- Al menos un par de indicadores que se vigilan.
- Limitaciones declaradas y datos inventados marcados.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Definiciones | Nombres sin fórmula | Fórmulas y fuentes | Reproducibles por otra persona |
| Utilidad | Lista de datos | Umbrales | Acciones y revisión acordadas |
| Crítica | Sin límites | Limitaciones | Prueba de engaño aplicada |

## Límites

Los indicadores de esta clase son un punto de partida. Los valores aceptables dependen del género, el canal, el país y el modelo de la casa; no hay cifras universales y no debes usar las del ejemplo como referencia. La contabilidad formal define resultados y existencias con reglas que dependen de la ley aplicable; consulta a un contador.

Las condiciones de las liquidaciones de distribuidores y plataformas cambian: verificar vigencia. Si usas IA para calcular o resumir datos, comprueba las cuentas y no entregues datos personales de lectores o contratos sin autorización; declara su uso.

En lo ético, no uses los indicadores para presionar personas por resultados que no controlan, y no escondas datos desfavorables a quienes tienen derecho a ellos, como autores con regalías. En accesibilidad, si presentas un tablero a color, acompáñalo con texto o símbolos.

### ¿Necesito un programa de análisis?

No. Una hoja de cálculo bien ordenada basta para una casa pequeña. El problema casi nunca es la herramienta sino la definición.

### ¿Y si no tengo datos de ventas al lector?

Mide lo que tienes, di que son entregas y no ventas, y pide a tus canales la información que puedan dar.

## Fuentes

- Robert S. Kaplan y David P. Norton, *The Balanced Scorecard*, Harvard Business School Press. Qué respalda: la idea de combinar medidas financieras y de proceso en un tablero (sugerida, no consultada en esta versión).
- Albert N. Greco, Clara E. Rodríguez y Robert M. Wharton, *The Culture and Commerce of Publishing in the 21st Century*, Stanford University Press. Qué respalda: el análisis económico de la edición (sugerida, no consultada en esta versión).
- John B. Thompson, *Merchants of Culture*, Polity Press. Qué respalda: el papel de las devoluciones y la economía de los catálogos (sugerida, no consultada en esta versión).
- Centro Regional para el Fomento del Libro en América Latina y el Caribe (CERLALC), estudios del sector. Qué respalda: contexto y definiciones del sector del libro en la región (sugerida, no consultada en esta versión).
- Marilyn Strathern, «"Improving ratings": audit in the British University system», *European Review*. Qué respalda: la observación de que una medida convertida en objetivo pierde valor como medida (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Esta clase reúne Precio de venta y márgenes, Flujo de caja editorial, Presupuesto anual, Gestión de inventario y devoluciones y Gestión de proyectos y equipos. Se continúa en las clases sobre datos, analítica y economía editorial, que profundizan en el panel de control y la estadística.

El siguiente paso es Gobernanza y toma de decisiones. Un umbral que dispara una alerta no vale nada si no está claro quién decide qué hacer. Lleva tu tablero: cada acción que escribiste necesitará un decisor y una regla.

---

<div align="center">

**[← Clase 38.15](../../38/15/README.md) · [📘 Bloque 38](../../../partes/38-la-editorial-como-empresa.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 38.17 →](../../38/17/README.md)**

[⏮ Bloque 37](../../../partes/37-propiedad-intelectual-y-derechos.md) · [Bloque 39 ⏭](../../../partes/39-direccion-y-gerencia-editorial.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
