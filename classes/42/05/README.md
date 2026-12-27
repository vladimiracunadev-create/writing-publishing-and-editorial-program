<div align="center">

# 📗 Clase 42.05 — Panel de control editorial

**Bloque 42 · Datos, analítica y economía editorial · clase 5 de 18**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 42.04](../../42/04/README.md) · [📘 Bloque 42](../../../partes/42-datos-analitica-y-economia-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 42.06 →](../../42/06/README.md)**

[⏮ Bloque 41](../../../partes/41-historia-del-libro-y-de-la-edicion.md) · [Bloque 43 ⏭](../../../partes/43-critica-y-teoria-literaria.md)

</div>

---

**Roles que más usan esta parte:** [Gerente comercial y de ventas](../../../roles/gerente-comercial-ventas.md) · [Gerente de marketing editorial](../../../roles/gerente-marketing-editorial.md) · [Analista de datos editoriales](../../../roles/analista-datos-editoriales.md)

## Antes de empezar

Vienes de cuatro clases que te dejaron materia prima: un inventario de fuentes, una tabla de indicadores, un informe de segmento y una ficha crítica. Ahora juntas lo que sirve para el día a día en una sola vista. De las clases de dirección y gerencia editorial traes la idea de que alguien debe responder por cada decisión.

El caso conductor es la editorial inventada **Ediciones Faro de Tinta**. Lucía Paredes, su editora ficticia, abre cada lunes un archivo lleno de pestañas. Tiene treinta y dos columnas, colores sin leyenda y tres totales que no coinciden. La semana pasada se dio cuenta de que un título acumulaba devoluciones desde hacía tres meses y nadie lo había visto, porque la columna estaba a la derecha de todo, sin señal alguna.

Vas a producir `panel.md` y una hoja con un **panel de una hoja con ocho indicadores**, sus definiciones, fuente, frecuencia y la decisión que cada uno apoya. Los datos de los ejemplos son ficticios.

## Resultados de aprendizaje

Al terminar la clase podrás:

1. Elegir indicadores a partir de decisiones, no de la disponibilidad de datos.
2. Escribir para cada indicador su definición, fórmula, fuente, frecuencia, responsable y umbral.
3. Separar indicadores que anticipan de los que describen lo ya ocurrido.
4. Diseñar una vista legible y accesible que muestre alertas sin depender solo del color.
5. Mantener la trazabilidad entre cada cifra del panel y su archivo de origen.
6. Reconocer cuándo un panel induce a actuar sobre ruido o a perseguir el indicador en lugar del objetivo.

## Por qué importa

Un panel es la forma en que una organización pequeña presta atención. Si muestra lo que importa en el momento en que se puede actuar, una devolución que crece se corrige, una rotura de stock se anticipa y una novedad que no arranca recibe apoyo a tiempo. Si muestra todo, nadie mira nada. Si muestra cifras sin definición, se discute el número en vez de decidir.

El costo de un mal panel no es solo estético. Cada casilla que se actualiza a mano consume tiempo de alguien; cada alerta falsa gasta credibilidad; cada indicador que premia la conducta equivocada la produce. Si al equipo se le mide por unidades entregadas, entregará unidades.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Selección | Parte de la decisión y busca el número | Evita medir por medir |
| Definición | Fórmula, fuente y periodo escritos | Hace comparables las semanas |
| Umbral | Valor que activa una revisión | Convierte la mirada en acción |
| Alerta | Señal visible y con texto | Dirige la atención |
| Frecuencia | Ritmo acorde al cambio del dato | Evita ruido y trabajo inútil |
| Trazabilidad | Cada cifra se abre hasta su origen | Permite confiar y corregir |

## La idea, paso a paso

### Qué es un panel de control

Un **panel de control editorial** es una vista que reúne pocos indicadores clave para seguir un negocio y disparar decisiones. No es un informe, que explica y concluye sobre un asunto. No es una base de datos, que guarda todo. Es un tablero de instrumentos: responde de un vistazo «¿hay algo que requiera mi atención ahora?».

De esa definición salen tres exigencias. Debe ser **pequeño**, porque la atención es limitada. Debe ser **estable**, porque comparar semanas exige que las reglas no cambien a cada rato. Y debe ser **accionable**: cada elemento debería conectar con algo que alguien puede hacer.

Cuando un número no conecta con ninguna acción posible, no pertenece a la vista principal. Puede vivir en un informe de contexto. Las estadísticas de un sector que se publican una vez al año, por ejemplo, no tienen lugar en una pantalla que se mira cada lunes.

### Empieza por las decisiones

El error de origen de casi todos los paneles es empezar por los datos disponibles: «tengo unidades, visitas, seguidores, así que los pongo». El orden correcto es al revés. Escribe primero las decisiones que se toman con regularidad y luego pregunta qué número las apoyaría.

En Faro de Tinta son cinco: reimprimir o no, dónde hacer promoción, cuánto entregar a cada canal, qué título revisar por devoluciones y si la caja aguanta el calendario de novedades. De estas salen los indicadores: ventas netas recientes, devolución, días de stock, plazo de reposición, novedades en sus primeros noventa días, ingreso cobrado y pendiente, y cobertura de gastos comprometidos.

Para cada indicador completa una frase: «Si este número supera tal valor, haré tal cosa». Si no puedes completarla, quítalo. La frase obliga a pensar en el umbral y en la acción antes de dibujar un gráfico.

### Cuántos indicadores

No hay un número mágico. El temario pide ocho como ejercicio, y es una cifra razonable para una editorial pequeña porque cabe en una hoja y obliga a elegir. Si alguien propone añadir el noveno, pregunta cuál de los ocho se quita. Esta regla de canje es la defensa más sencilla contra la acumulación.

Un conjunto equilibrado combina ámbitos: venta, inventario, devolución, dinero y novedades. Un panel con seis indicadores de ventas y ninguno de dinero cobrado puede mostrar un negocio boyante que no puede pagar la imprenta.

### Los ocho candidatos de Faro de Tinta

Una primera propuesta, inventada, con su razón:

1. **Ventas netas de las últimas cuatro semanas** por título: para ver el ritmo actual.
2. **Variación frente a las cuatro semanas anteriores**, mostrada con los valores absolutos: para detectar cambios.
3. **Tasa de devolución acumulada** por lanzamiento: para revisar entregas.
4. **Días de stock** con la referencia de cálculo: para prever roturas.
5. **Títulos con stock bajo el punto de pedido**: para actuar en reimpresión.
6. **Venta directa** (web y ferias): la que se conoce con seguridad a lector.
7. **Dinero cobrado y por cobrar** con fechas: para la caja.
8. **Avance de novedades en sus primeros 90 días** frente a su plan: para apoyar lanzamientos.

No son los únicos posibles. Otra editorial, por ejemplo una de libros de texto, pondría en primer lugar los pedidos de establecimientos y el calendario escolar. El panel depende del modelo de negocio.

### Ficha de cada indicador

Cada casilla necesita una ficha que viva junto al panel. Contiene: nombre, pregunta que responde, fórmula, fuente y archivo, periodo, frecuencia de actualización, responsable de cargar, responsable de actuar, umbral, acción prevista y limitaciones.

Ejemplo de ficha: «Días de stock. ¿Cuánto dura lo que queda? Stock disponible / (ventas netas de las últimas 8 semanas / 56). Fuente: inventario de bodega y planilla de movimientos. Actualización semanal. Umbral: menor que el plazo de reposición más el colchón. Acción: preparar presupuesto de reimpresión. Límite: no sirve en lanzamientos ni en libros estacionales».

Con la ficha, dos personas obtendrán el mismo número. Sin ella, cada una calculará el suyo y discutirán cuál está mal.

### Indicadores que anticipan y que describen

Un indicador **rezagado** describe lo que ya pasó: ingresos del mes, resultado del título. Un indicador **adelantado** da una señal antes de que el resultado se consolide: pedidos anticipados, reservas, consultas de librerías, inscripciones a avisos, ritmo de la primera semana. Los adelantados son más inciertos, pero permiten actuar.

Un panel con solo rezagados es un espejo retrovisor. Uno con solo adelantados puede perseguir humo. Combínalos y etiqueta cada uno. Un caso: los pedidos anticipados de una novedad pueden sugerir que la tirada es corta, pero un librero entusiasta que pide cincuenta ejemplares también puede devolver cuarenta.

### Umbrales y alertas

Un **umbral** es el valor acordado que activa una revisión. No es un juicio de calidad: es una invitación a mirar. Fijarlo requiere conocer la variación normal del indicador. Si las ventas semanales de un título suelen oscilar entre 20 y 35, alertar cuando bajen de 25 producirá alarmas constantes. Lo verás con más precisión en la clase de estadística.

Los umbrales pueden ser de tres tipos. **Fijos**, como una tasa de devolución por encima del 30 %. **Relativos al plan**, como ventas inferiores al 70 % de lo previsto. **Relativos a la propia historia**, como una caída mayor que la variación habitual. El último evita comparar títulos muy distintos, pero exige una serie suficiente.

La alerta debe decir qué pasa y qué hacer. En lugar de una celda roja, escribe «Devolución alta: revisar entregas con la distribuidora antes del viernes». Si usas color, acompáñalo de texto o símbolo: quien no distingue ciertos colores debe entender la alerta. Las pautas de accesibilidad web piden, para contenidos en pantalla, que el color no sea el único medio de transmitir información y fijan mínimos de contraste; aplicar el mismo criterio a una hoja interna es una buena práctica.

### La frecuencia correcta

No todo se actualiza cada día. El ritmo depende de cuánto cambia el dato y de cuánto tarda en llegar. Las ventas directas pueden actualizarse a diario; las liquidaciones de consignación, cada mes o trimestre; los informes de plataformas, según sus propios plazos, que conviene verificar. Algunas ayudas oficiales advierten que sus cifras estimadas pueden diferir de las finales y que ciertas métricas se cierran semanas después del mes.

Anota en el panel la **fecha de corte** de cada dato. Una vista con números de distintas fechas mezcladas parece coherente y no lo es. Si los datos de una librería tienen tres meses, pon «corte: marzo» junto a la cifra.

### Diseñar la vista

La jerarquía visual sigue a la urgencia. Arriba y a la izquierda, lo que exige acción: alertas. Luego, los indicadores de seguimiento. Abajo, el contexto. Usa títulos descriptivos («Días de stock por título») en lugar de abreviaturas internas. Muestra unidades y periodo en el encabezado.

Evita decoraciones que no informan: medidores circulares, fondos degradados, gráficos tridimensionales. Para una tendencia, una línea pequeña y sin ejes adornados puede bastar. Para comparar títulos, barras ordenadas. La clase de visualización ampliará estas decisiones.

Prueba la vista con alguien que no la haya hecho. Dale un minuto y pregúntale qué haría. Si no sabe, el panel falló aunque los datos estén bien.

![Secuencia que une cada indicador del panel con una pregunta, un umbral, una señal, una acción y una fecha de revisión](../../../assets/diagramas/clases/42-05-1.svg)

La secuencia muestra el camino completo que debería tener cada casilla: comienza en la decisión y termina en una fecha. Sostiene la conclusión de que un indicador sin umbral ni acción es decoración. Deja de valer para los indicadores de contexto, que no disparan acciones pero ayudan a interpretar; conviene ponerlos aparte y declararlos como tales.

### Trazabilidad: del número al origen

Cada cifra del panel debe poder abrirse. Cuando alguien pregunte «¿de dónde salen los 91 días?», la respuesta es una ruta: vista, cálculo, hoja de datos, archivo original. Una estructura de tres capas lo facilita.

![Tres capas: la vista resumen con pocos indicadores, el detalle por título y los datos de origen con sus definiciones](../../../assets/diagramas/clases/42-05-2.svg)

La figura muestra que la vista resumen se apoya en el detalle y este en los datos con sus definiciones. La conclusión que sostiene es que se puede ser breve arriba sin perder rigor abajo. Deja de valer si los niveles se copian a mano: cuando el detalle y el resumen se actualizan por separado, divergen. Las fórmulas deben calcular el resumen desde el detalle.

Para construirlo en una hoja de cálculo: una pestaña para datos sin fórmulas, otra para cálculos, otra para el panel y una de documentación. El panel solo lee. Nadie escribe números a mano en él. La clase de hojas de cálculo te dará las herramientas.

### La rutina semanal

Un panel sin reunión o momento de revisión es un archivo más. Define cuándo se mira, quién asiste y qué se hace con las alertas. Una rutina corta y constante vale más que una reunión larga y ocasional.

![Ciclo de cuatro pasos semanales: actualizar los datos, revisar alertas, decidir acciones y comprobar lo decidido la semana anterior](../../../assets/diagramas/clases/42-05-3.svg)

El ciclo recuerda que la última etapa, comprobar, es la que convierte el panel en aprendizaje: sin ella, las acciones se olvidan y las alertas vuelven. Sostiene la idea de que cada decisión queda registrada. Deja de valer si el dato se actualiza más lento que la reunión; en ese caso, revisar semanalmente no aporta y se pasa a un ritmo mensual.

En Faro de Tinta, la reunión de los lunes dura veinte minutos: cinco para actualizar la fecha de corte y ver cambios, diez para las alertas, cinco para comprobar lo acordado. Las decisiones se anotan en una columna «acción», con nombre y fecha.

### Cuando el indicador se vuelve objetivo

Si se premia o castiga a alguien por un número, la conducta se orienta hacia él. Si la meta es el número de entregas, las entregas crecen y las devoluciones también. Si la meta es «novedades publicadas», aparecen libros apresurados. Este efecto, conocido en ciencias sociales, significa que cada indicador de desempeño debe ir acompañado de otro que vigile el daño posible: entregas junto con devoluciones, novedades junto con ventas netas a seis meses y errores detectados.

El panel es un medio, no el fin. Las decisiones editoriales incluyen criterios que no se miden bien: valor cultural, compromiso con una autora, construcción de un catálogo. Deja un espacio para anotarlos junto a la cifra, para que la casilla no decida sola.

### Actuar sobre ruido

Una semana mala puede ser azar. Si cambias el precio, la promoción y la entrega cada vez que un número baja, nunca sabrás qué funcionó. Antes de reaccionar, pregunta: ¿está fuera de la variación habitual?, ¿se repite?, ¿hay una causa conocida, como un feriado? Una regla útil es actuar de forma reversible ante la primera señal y de forma más firme si persiste.

### Comparar contra el plan, no solo contra ayer

Un número sin referencia no se puede juzgar. Las referencias habituales son tres: el **periodo anterior**, el **mismo periodo del año anterior** y el **plan**. Cada una responde a una pregunta distinta. La primera dice si algo cambió hace poco; la segunda ayuda a separar la estacionalidad; la tercera dice si el título va como se esperaba cuando se decidió la tirada.

Para que la referencia del plan exista, alguien tuvo que escribirlo. En Faro de Tinta, cada lanzamiento lleva una línea: «esperamos vender tantos ejemplares netos en los primeros noventa días y tantos en el primer año, con tales supuestos». No es una promesa, es una hipótesis que permite aprender. Si el panel solo compara con la semana anterior, un libro que desde el principio va a la mitad de lo previsto puede pasar como estable.

Cuando el plan resulta muy equivocado, no lo borres ni lo reescribas. Guarda la versión original y añade la revisión con su fecha y motivo. Así el panel muestra tanto el desempeño del libro como la calidad de tus previsiones.

### Agregar y desagregar sin perder información

La vista resumen suma. Sumar esconde. Un total de ventas estable puede ocultar que un título sube y otro cae en la misma cantidad. Por eso, junto a cada total, permite ver su composición: los títulos que más suben, los que más bajan y los que no tienen dato. Las filas «sin dato» merecen estar a la vista. Un título que desaparece de la tabla porque la librería no liquidó parece vender cero y no lo es.

Define también la unidad de agregación. ¿Se agrupa por obra, por formato, por ISBN? En una alerta de stock importa el formato físico concreto. En un resumen de ingresos por obra, quizá la agrupación de formatos. Dilo en el encabezado y mantenlo.

### Los plazos de cada fuente en la práctica

Imagina que el lunes reúnes ventas de cuatro vías. La web propia llega hasta el domingo. Las ferias, hasta la última realizada. La distribuidora, hasta el cierre del mes anterior. Una plataforma de autopublicación o de libros digitales entrega cifras con su propio calendario: algunas ventas aparecen en uno o dos días, mientras los ingresos definitivos se conocen al cierre del mes y los pagos aún después. Si sumas todo sin distinguir, el total es una mezcla de fechas.

Dos soluciones son razonables. La primera es presentar cada canal por separado con su corte y no sumar. La segunda, sumar solo hasta la fecha que todas las fuentes cubren, aunque sea más antigua, y mostrar aparte lo reciente como señal provisional. La peor es sumar y callar, porque el panel dará por caída una venta que simplemente no ha llegado.

### Probar el panel con datos imposibles

Antes de usarlo, somételo a pruebas. Pon un stock de cero, una devolución mayor que la entrega, una semana sin ventas y un título nuevo sin historia. Observa qué muestra. Las divisiones por cero deben presentarse como «sin venta registrada», no como error ni como un número enorme. Un título sin historia no debe disparar la alerta de caída. Una devolución mayor que la entrega del periodo debe marcarse como desfase, no como éxito negativo.

Estas pruebas tardan poco y evitan que la primera falla del panel aparezca en la reunión, delante de quienes decidirán si confían en él. Anota cada prueba y su resultado en la pestaña de documentación.

### Cuando el panel contradice lo que se sabe

A veces el número dice una cosa y la librera otra. No resuelvas el conflicto automáticamente en favor del panel. Revisa primero la carga: ¿se importó el archivo correcto?, ¿hubo una fila duplicada?, ¿cambió el nombre del título en la fuente? Si la carga está bien, considera que la persona puede saber algo que el dato no ve, como una entrega que aún no se registra o un pedido anticipado. La respuesta correcta es comprobar, no elegir el que suena más firme.

### Quién es dueño de cada número

Para cada indicador nombra a dos personas, aunque sea la misma en una editorial diminuta: quien lo **carga** y quien **actúa** ante su alerta. Si nadie actúa, la alerta es ruido; si nadie carga, el dato envejece. Cuando la persona que carga está ausente, debe existir una instrucción escrita para que otra lo haga. Un panel que solo entiende quien lo construyó deja de funcionar el día que se va.

Un buen ejercicio de relevo: entrega el panel y las fichas a alguien que no participó y pídele que actualice una semana. Cada duda que aparezca es una línea que falta en la documentación.

### Qué no debería estar en el panel

No toda curiosidad merece una casilla. Seguidores en redes, reseñas sueltas, comentarios o premios pueden ser relevantes para otras conversaciones, pero raramente disparan una decisión semanal. Si se incluyen, deben estar en una zona de contexto claramente separada, sin alerta. Tampoco deben estar cifras que no puedas sostener, como una participación de mercado calculada con supuestos frágiles: en un panel, el número pierde sus advertencias y parece un hecho.

### Riesgos de privacidad y de acceso

Un panel puede contener nombres de clientes, correos o ventas por autor, datos que no todos deben ver. Define quién puede abrirlo y muestra datos agregados cuando no haga falta el detalle. Las cifras de regalías de un autor no deben quedar a la vista de quien no las necesita. El tratamiento de datos personales depende de la ley aplicable y la clase de ética lo trata.

### Versiones del panel y memoria

Guarda una copia del panel en cada revisión, con la fecha en el nombre. No para llenar carpetas, sino para responder preguntas que aparecerán: ¿qué sabíamos cuando decidimos reimprimir?, ¿el dato estaba mal o la decisión fue precipitada? Sin copias, los datos corregidos reescriben el pasado y parece que siempre se supo lo que hoy se sabe.

Una hoja de cambios acompaña esas copias: «se cambió la fórmula de días de stock de doce semanas a ocho», «se agregó el canal de ferias», «la distribuidora cambió el formato del archivo». Quien lea la serie dentro de un año agradecerá saber dónde hay un salto artificial.

### Un panel para una sola persona

Un autor o una microeditorial no necesitan reunión ni jerarquías, pero sí la disciplina de fondo. Basta una hoja con cuatro o cinco casillas, una nota de decisiones al pie y un día fijo del mes. La ventaja de trabajar solo es la rapidez; el riesgo es que nadie cuestione una lectura optimista. Una forma de compensarlo es escribir antes de abrir el panel qué esperas ver, y comparar luego. La diferencia entre lo esperado y lo observado enseña más que el número mismo.

### La caja: el indicador que más se olvida

Una editorial puede vender bien y quedarse sin dinero para la siguiente imprenta, porque cobra tarde y paga antes. Por eso el panel de Faro de Tinta incluye dinero **cobrado** y **por cobrar** con sus fechas previstas, junto a los pagos comprometidos: imprenta, anticipos, regalías y servicios. La pregunta no es cuánto se vendió, sino si lo que entrará en las próximas semanas cubre lo que hay que pagar.

No hace falta una contabilidad completa para ver una tensión. Una tabla con tres columnas, semana, entradas esperadas y salidas comprometidas, y un saldo proyectado, avisa de los meses difíciles. Las entradas esperadas son estimaciones: una liquidación puede retrasarse. Márcalas como tales y no las sumes a lo ya cobrado. Si el saldo proyectado baja de un mínimo acordado, la alerta pide una acción concreta, como mover la fecha de una reimpresión, negociar un plazo o aplazar un gasto. La clase de economía de la industria profundiza en los tiempos del dinero.

### Tres formas de mostrar una tendencia

Para un indicador que importa por su evolución, como las ventas de un título, puedes usar una **mini gráfica** de las últimas doce semanas al lado de la cifra, una **flecha** con el valor anterior escrito o una **tabla** de cuatro periodos. La mini gráfica muestra la forma; la flecha es compacta pero invita a exagerar cambios pequeños; la tabla es la más exacta y la que más ocupa. Elige según la decisión: si lo que importa es si hay caída sostenida, la forma es esencial. Nunca uses una flecha sin decir respecto de qué.

### Mantener y retirar indicadores

Cada cierto tiempo, por ejemplo cada seis meses, revisa el panel: ¿qué alertas nunca se activan?, ¿cuáles se activan siempre?, ¿qué indicador no ha producido ninguna decisión? Retira lo que no sirve. Cambiar un indicador es legítimo, pero registra la fecha del cambio para no comparar series distintas.

## Ejemplo guiado

### Caso: el panel de Faro de Tinta

Datos inventados.

**Antes.** Treinta y dos columnas, sin fichas, colores sin leyenda.

**Paso 1: decisiones.** Lucía escribe las cinco decisiones y descarta veintidós columnas que no conectan con ninguna.

**Paso 2: ocho indicadores.** Redacta las fichas.

**Paso 3: umbrales.** Para devolución, revisión si supera el 25 % en los seis primeros meses. Para días de stock, alerta si es menor que 60, porque el plazo de reposición es de 42 días más un colchón.

**Paso 4: vista.** Una tabla por título, con alertas en texto.

| Título (ficticio) | Netas 4 sem. | Días de stock | Devolución | Alerta |
| --- | --- | --- | --- | --- |
| Faros del sur | 60 | 180 | 10 % | Sin alerta |
| Mareas lentas | 30 | 300 | 40 % | Devolución alta: revisar entregas |
| Cuaderno de boyas | 36 | 54 | 5 % | Stock corto: preparar presupuesto |

**Paso 5: lectura.** Para *Cuaderno de boyas*, 54 días son menos que el umbral de 60. Los 54 salen de 70 ejemplares en stock a 36 ventas en 28 días, es decir 1,29 al día. Con un plazo de reposición de 42 días, queda un margen de unos 12 días para decidir.

**Después.** El lunes, la reunión dura veinte minutos y quedan dos acciones con nombre: pedir presupuesto antes del miércoles y llamar a la distribuidora sobre las devoluciones antes del viernes.

**Paso 6: comprobar.** El lunes siguiente se anota que el presupuesto llegó y que la distribuidora atribuye la devolución a una entrega inicial grande. La segunda afirmación queda como «declarada por la distribuidora», sin verificar.

### Una ficha completa, como muestra

Texto ficticio del panel de Lucía:

> **Indicador:** Devolución acumulada del lanzamiento.
> **Pregunta:** ¿entregamos más de lo que el canal puede vender?
> **Fórmula:** ejemplares devueltos desde el lanzamiento dividido por entregados desde el lanzamiento.
> **Fuente:** planilla de movimientos, hoja «devoluciones». **Periodo:** desde el lanzamiento.
> **Frecuencia:** mensual. **Carga:** Lucía. **Actúa:** quien lleve ventas.
> **Umbral:** revisar si supera el 25 % dentro de los seis primeros meses.
> **Acción:** pedir detalle por cliente; ajustar la próxima entrega.
> **Límite:** provisional los primeros tres meses; no muestra la causa.

Fíjate en que el límite forma parte de la ficha. Cuando alguien vea un 10 % a las cinco semanas, sabrá que no es una buena noticia consolidada.

### Caso breve: un autor autopublicado

Tomás Vidal, ficticio, construye un panel de cuatro casillas: unidades por formato, ingreso estimado, ingreso confirmado y gasto en promoción. Separa estimado de confirmado porque sus plataformas advierten que las cifras pueden cambiar antes del cierre. Cuatro es suficiente: cuando alguien le sugiere añadir seguidores, pregunta qué decisión cambiaría y no encuentra ninguna.

## Práctica

### Taller: panel de una hoja

**Materiales.** Hoja de cálculo y los datos de la clase de indicadores.

**Tiempo.** 110 minutos.

1. **Decisiones (15 min).** Lista las decisiones recurrentes y su frecuencia.
2. **Indicadores (20 min).** Elige ocho y redacta sus fichas.
3. **Datos (15 min).** Crea la pestaña de datos con fecha de corte.
4. **Cálculos (20 min).** Construye las fórmulas sin números escritos a mano.
5. **Vista (20 min).** Diseña la hoja con alertas en texto.
6. **Prueba de minuto (10 min).** Pide a otra persona que diga qué haría.
7. **Rutina (10 min).** Define día, asistentes, duración y registro de acciones.

**Entregables.** Archivo de hoja de cálculo con cuatro pestañas y `panel.md` con las ocho fichas.

**Criterio para revisarte.** Antes de cerrar, responde por escrito: ¿qué haría distinto si cada alerta saltara mañana?, ¿qué dato está más atrasado y lo sé mostrar?, ¿podría otra persona actualizar la hoja sin llamarme? Si alguna respuesta es «no sé», vuelve a la ficha correspondiente. El taller no termina cuando la hoja se ve ordenada, sino cuando alguien más puede usarla para decidir.

**Si trabajas en equipo.** Repartan los papeles: una persona carga los datos, otra los revisa contra el origen y una tercera actúa como quien decide. Cambien de papel a la semana siguiente. Así cada quien descubre qué información le falta desde su lugar, y las fichas mejoran con preguntas reales en vez de con suposiciones sobre lo que otros necesitan.

## Ejercicios

### 1. Quitar lo que sobra

Toma una lista de quince métricas inventadas, como visitas, seguidores, unidades, devolución, correos enviados. Reduce a ocho con justificación.

**Criterio de aceptación:** cada eliminada tiene motivo y cada conservada una decisión. **Pista:** pregunta qué harías si bajara a cero.

### 2. Ficha completa

Escribe la ficha de «ventas directas» con los once campos.

**Criterio:** otra persona calcula el mismo número. **Solución comentada:** la fórmula debe decir qué canales incluye, si resta reembolsos y con qué fecha, de compra o de cobro.

### 3. Umbral con variación

Las ventas semanales de un título fueron 22, 31, 27, 35, 24, 29. ¿Pondrías alerta bajo 28?

**Criterio:** razonas con la variación. **Solución comentada:** no; los valores oscilan entre 22 y 35 y tres de seis quedan por debajo de 28, así que la alerta saltaría por azar. Un umbral inferior a 20 o una media móvil serían más sensatos.

### 4. Indicador perverso

Describe un indicador de desempeño que empuje a una conducta dañina y su contrapeso.

**Criterio:** el contrapeso mide el daño concreto. **Pista:** piensa en entregas, novedades o seguidores.

### 5. Accesibilidad

Convierte una tabla que solo usa rojo y verde en una que se entienda en blanco y negro.

**Criterio:** todas las alertas se leen sin color. **Pista:** añade texto o símbolo y una leyenda.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Decenas de casillas que nadie mira | Se partió de los datos disponibles | Empieza por decisiones y aplica la regla de canje |
| Dos personas obtienen números distintos | Faltan fichas de definición | Escribe fórmula, fuente y periodo |
| Alarmas constantes que se ignoran | Umbral dentro de la variación normal | Ajusta con la historia del indicador |
| Cifras de fechas distintas mezcladas | No hay fecha de corte | Muestra el corte de cada dato |
| Solo color para las alertas | Diseño sin accesibilidad | Añade texto y símbolo |
| Se actúa y nunca se revisa | No hay registro de acciones | Columna de acción, responsable y fecha |

El error más grave es el panel que se actualiza con esfuerzo y no cambia ninguna decisión: consume horas y da sensación de control. El segundo es premiar un solo número sin contrapeso, que produce la conducta que no querías. Ambos se revisan preguntando cada trimestre qué decisión cambió gracias al panel.

## Autoevaluación

**1. ¿Por dónde empieza el diseño de un panel?**

<details><summary>Respuesta</summary>

Por las decisiones que se toman con regularidad. Luego se busca el indicador que las apoye; no al revés.

</details>

**2. ¿Qué es un indicador adelantado? Da un ejemplo y su riesgo.**

<details><summary>Respuesta</summary>

Una señal que anticipa un resultado, como los pedidos anticipados. Su riesgo es que sea optimista o ruidosa, por ejemplo un pedido grande que luego se devuelve.

</details>

**3. ¿Por qué un panel necesita fecha de corte?**

<details><summary>Respuesta</summary>

Porque sus datos llegan con ritmos distintos y mezclarlos sin fecha crea una imagen falsa de simultaneidad.

</details>

**4. ¿Qué debe decir una alerta?**

<details><summary>Respuesta</summary>

Qué pasa y qué hacer, con texto además de color, y quién y cuándo revisa.

</details>

**5. ¿Qué es la trazabilidad en un panel?**

<details><summary>Respuesta</summary>

Poder abrir cada cifra hasta el cálculo, los datos y el archivo original, con sus definiciones.

</details>

**6. ¿Cómo evitas actuar sobre ruido?**

<details><summary>Respuesta</summary>

Comparando con la variación habitual, comprobando persistencia y causas conocidas, y actuando primero de forma reversible.

</details>

**7. ¿Cuándo debe retirarse un indicador?**

<details><summary>Respuesta</summary>

Cuando no ha apoyado decisiones, cuando su alerta nunca o siempre salta, o cuando ya no corresponde al modelo de negocio. Se anota la fecha del cambio.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Panel de control | dashboard | Vista con pocos indicadores para seguir un negocio. |
| Umbral | threshold | Valor que activa una revisión. |
| Indicador adelantado | leading indicator | Señal previa a un resultado. |
| Indicador rezagado | lagging indicator | Medida de lo ya ocurrido. |
| Fecha de corte | cut-off date | Momento hasta el que llegan los datos. |
| Alerta | alert | Señal de que algo requiere atención. |
| Ficha de indicador | metric definition | Documento con fórmula, fuente y responsables. |
| Contrapeso | counter-metric | Indicador que vigila el daño de otro. |
| Trazabilidad | traceability | Camino de cada cifra hasta su origen. |

## Evidencia y criterio de aceptación

**Artefacto:** panel de una hoja con ocho indicadores, definiciones, fuente, frecuencia y una decisión que cada uno apoya.

Lista de verificación:

- Ocho indicadores, cada uno con ficha completa.
- Cada indicador apoya una decisión escrita.
- Fecha de corte visible.
- Alertas comprensibles sin color.
- Ningún número del panel está escrito a mano.
- Rutina de revisión con registro de acciones.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Tabla de datos sin decisiones ni definiciones |
| Suficiente | Ocho indicadores con ficha, decisión y alertas |
| Sólido | Además, trazabilidad, umbrales razonados, contrapesos y prueba con otra persona |

## Límites

Un panel no reemplaza la conversación ni el criterio. Muestra lo medible y deja fuera buena parte de lo que justifica un libro. No existe un conjunto de indicadores válido para todas las editoriales. Las condiciones de las plataformas y la forma en que calculan sus informes cambian; verifica la vigencia.

Los paneles con datos de clientes o autores requieren control de acceso y respeto de la ley aplicable; nada de esto es asesoría legal. Si usas inteligencia artificial para generar fórmulas o resumir alertas, declara su uso y comprueba cada resultado, porque puede inventar causas. En accesibilidad, cuida contraste, encabezados de tabla y texto en las alertas. Las capturas del panel no deben circular con datos personales.

### ¿Hace falta un programa especial?

No. Una hoja de cálculo bien ordenada basta para este volumen. Las herramientas especializadas ayudan con automatización y permisos, pero no eligen indicadores por ti.

### ¿Cada cuánto debe revisarse el diseño?

Cuando cambie el negocio, por ejemplo al abrir un canal o al cambiar de distribuidora, y como mínimo una o dos veces al año. Cambiar el diseño cada semana impide aprender de la serie; no cambiarlo nunca lo deja midiendo un negocio que ya no existe.

### ¿Y si nadie quiere abrirlo?

Suele ser señal de que no responde una pregunta que alguien tenga. Pregunta a quien debería usarlo qué decidió la semana pasada y qué dato le faltó. Empieza por ahí, con dos o tres casillas, y crece solo cuando aparezca una necesidad real. Un panel pequeño que se usa vale más que uno completo que se admira.

### ¿Un panel puede reemplazar el informe anual?

No. El panel mira lo que exige atención ahora; el informe explica un periodo, discute causas y propone. Comparten datos y definiciones, pero responden preguntas distintas.

### ¿Qué hago si los datos llegan tarde?

Muestra la fecha, usa indicadores propios más recientes como complemento y decide con la prudencia que ese retraso exige.

## Fuentes

- W3C, Pautas de Accesibilidad para el Contenido Web (WCAG) 2.2, criterios sobre uso del color y contraste (oficial, consultada el 2026-12-26).
- Amazon KDP, ayuda sobre KDP Reports: plazos de actualización distintos por informe y cifras estimadas que pueden cambiar; verificar vigencia (oficial, consultada el 2026-12-26).
- Google Play Books Partner Center, ayuda sobre informes: plazos y definiciones de informes de ventas e ingresos (oficial, consultada el 2026-12-26).
- Edward Tufte, The Visual Display of Quantitative Information: principios de presentación clara de datos (sugerida, no consultada en esta versión).
- Literatura de gestión sobre indicadores de desempeño y sus efectos no deseados: antecedente del problema de convertir un indicador en objetivo (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Se apoya en Indicadores de ventas y rotación y en Fuentes de datos editoriales, y sirve a Dirección y gerencia editorial. La mejora de su lectura continúa en Visualización de datos editoriales y sus fórmulas en Hojas de cálculo para editores.

La siguiente clase, Analítica de plataformas de autopublicación, examina los informes que entregan esas plataformas: qué definen, qué demoran y qué no muestran. Muchos de esos datos alimentan un panel, así que conviene entenderlos antes de confiar en ellos.

---

<div align="center">

**[← Clase 42.04](../../42/04/README.md) · [📘 Bloque 42](../../../partes/42-datos-analitica-y-economia-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 42.06 →](../../42/06/README.md)**

[⏮ Bloque 41](../../../partes/41-historia-del-libro-y-de-la-edicion.md) · [Bloque 43 ⏭](../../../partes/43-critica-y-teoria-literaria.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
