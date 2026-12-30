<div align="center">

# 📗 Clase 43.18 — Proyecto: informe de analítica de un catálogo

**Bloque 43 · Datos, analítica y economía editorial · clase 18 de 18**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 43.17](../../43/17/README.md) · [📘 Bloque 43](../../../partes/43-datos-analitica-y-economia-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 44.01 (otro bloque) →](../../44/01/README.md)**

[⏮ Bloque 42](../../../partes/42-historia-del-libro-y-de-la-edicion.md) · [Bloque 44 ⏭](../../../partes/44-critica-y-teoria-literaria.md)

</div>

---

**Roles que más usan esta parte:** [Gerente comercial y de ventas](../../../roles/gerente-comercial-ventas.md) · [Gerente de marketing editorial](../../../roles/gerente-marketing-editorial.md) · [Analista de datos editoriales](../../../roles/analista-datos-editoriales.md)

## Antes de empezar

Este es el proyecto final del bloque. Has visto fuentes, indicadores, mercado, lectura, paneles, plataformas, analítica web, hojas de cálculo, visualización, estadística, pronóstico, elasticidad, catálogo, economía de la industria y del autor, algoritmos y privacidad. Ahora las juntas en un informe que alguien pueda usar para decidir.

El caso conductor es la editorial inventada **Ediciones Faro de Tinta**. Lucía Paredes quiere llevar a la gerencia una respuesta a una pregunta concreta: «¿Qué hacemos el próximo semestre con nuestro catálogo de veinte títulos, con 100.000 unidades monetarias de ingreso neto del último año y una bodega que se llena?».

Vas a producir un **informe de ocho a diez páginas con libro de cálculo, gráficos, recomendaciones y declaración de IA**. Puedes usar datos reales que tengas derecho a usar, o datos simulados marcados como tales. El catálogo de ejemplo es ficticio.

## Resultados de aprendizaje

Al terminar la clase podrás:

1. Formular una pregunta de decisión acotada y saber qué datos la responden.
2. Documentar fuentes, fechas y limpieza de modo que otra persona repita el trabajo.
3. Calcular indicadores para al menos veinte títulos y declarar lo que falta.
4. Construir dos gráficos legibles y un pronóstico o un análisis de precio.
5. Redactar recomendaciones trazables y sin afirmaciones causales sin respaldo.
6. Declarar límites y el uso de inteligencia artificial.

## Por qué importa

Un análisis que nadie puede seguir no sirve para decidir, y uno que presenta suposiciones como hechos puede llevar a decidir mal. Las habilidades sueltas del bloque se vuelven útiles cuando se encadenan: la pregunta elige los datos, los datos sostienen las cifras, las cifras, las conclusiones, y las conclusiones, las acciones. Cada eslabón debe poder revisarse.

El informe también es un ejercicio de honradez profesional. Decir «no lo sé» con precisión vale más que una gráfica bonita construida sobre datos incompletos.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Pregunta | Delimita qué decidir | Evita un informe sin destino |
| Trazabilidad | Cada cifra tiene origen | Permite comprobar |
| Limpieza | Registra correcciones | Evita errores ocultos |
| Indicadores | Resumen comparable | Guían la acción |
| Gráficos | Muestran patrones | Deben entenderse solos |
| Límites | Lo que no se sabe | Protegen la decisión |

## La idea, paso a paso

### La pregunta de decisión

Un buen informe empieza con una pregunta que termine en una acción. «¿Cómo va el catálogo?» no basta. «¿Qué títulos reimprimimos, impulsamos o revisamos en el próximo semestre?» sí. Añade quién decide, en qué fecha y con qué restricciones, como presupuesto o espacio. Si la pregunta cambia a mitad del trabajo, anótalo y explica por qué.

### El alcance y lo que queda fuera

Junto a la pregunta escribe qué incluye el informe y qué no. Puede cubrir el catálogo impreso de doce meses y dejar fuera el audio, las ventas de derechos o las actividades. Puede centrarse en el mercado nacional. Decirlo evita que alguien lea la conclusión como si hablara de todo. También conviene fijar el periodo de corte: hasta qué fecha llegan los datos. Lo que ocurra después se menciona como novedad, no se mezcla con las cifras.

Si la gerencia pide ampliar el alcance a última hora, evalúa qué datos faltan y cuánto tiempo cuesta. Es preferible entregar una respuesta acotada y sólida que una amplia y frágil.

### El plan de datos

Antes de recoger, escribe qué necesitas: para cada título, fecha de publicación, formato, unidades netas por mes, ingreso neto, costos directos, stock, devoluciones y precio. Para cada dato, de dónde saldrá: liquidaciones de distribuidora, informes de plataforma, contabilidad, inventario contado. Si es simulado, indica cómo se generó.

![Secuencia del proyecto: formular la pregunta, reunir fuentes fechadas, limpiar datos, calcular y graficar, concluir y recomendar con límites](../../../assets/diagramas/clases/43-18-1.svg)

El flujo muestra el orden. La conclusión que sostiene es que ningún paso se salta: un gráfico sobre datos sin limpiar parece terminado y no lo está. Deja de valer como secuencia rígida: a menudo vuelves atrás cuando un cálculo revela un error de origen, y eso es normal y deseable.

### Fuentes con fecha

Cada fuente lleva nombre, periodo que cubre, fecha de descarga o consulta y alcance. «Informe de ventas de la tienda A, enero a diciembre, descargado el 3 de enero» es útil; «datos de ventas» no. Si una plataforma indica que sus gráficas son estimaciones y sus informes de pago son los definitivos, usa los definitivos y declara la diferencia.

### La calidad de cada fuente

No todas las fuentes merecen la misma confianza. Una liquidación firmada con detalle de ventas y devoluciones es más fiable que una gráfica que la propia plataforma llama estimación. Un inventario contado esta semana vale más que el stock que dice el sistema desde hace un año. Puntúa cada fuente con palabras, alta, media o baja, y explica el motivo. Cuando dos fuentes no coincidan, no promedies sin más: averigua si miden periodos, monedas o devoluciones distintas. Si no lo logras, muestra ambas cifras y di cuál usas y por qué.

La fecha importa también dentro de la fuente. Un informe descargado hoy puede cambiar mañana si la plataforma ajusta devoluciones. Guarda el archivo tal como lo descargaste.

### La limpieza documentada

Conserva una copia intacta de cada archivo original. Trabaja sobre una copia y anota cada cambio en una bitácora: qué filas quitaste, por qué, qué unificaste, qué quedó sin resolver. En el ejemplo de Lucía, la exportación tenía 214 filas: 6 eran duplicados exactos, 4 eran devoluciones con signo negativo que se conservan como tales y 3 no tenían identificador y se unieron por título y formato tras comprobarlo. Quedan 208 filas de ventas y devoluciones.

Las reglas importan tanto como el resultado. Si otra persona repite la limpieza y obtiene otra cifra, la regla no estaba clara.

### Los datos faltantes

No inventes un valor para llenar una celda. Marca «sin dato» y decide: excluir el título de un cálculo, calcular en dos versiones o pedir la información. Declara cuántos faltan y cómo afectan. En el ejemplo, dos títulos no tienen costos, así que el análisis de margen cubre dieciocho.

### Unificar identificadores y periodos

El problema más frecuente al unir datos es que el mismo libro aparece con tres nombres. Usa como clave el identificador de cada formato, como el ISBN cuando existe, y una tabla de correspondencias para lo demás. Decide si el papel y el digital se suman para el título o se miran por separado, y mantén la regla. Alinea los periodos: un canal que informa por mes de venta y otro por mes de pago producen desajustes que parecen caídas. Convierte las monedas con una fecha de cambio declarada.

Verifica al final que la suma por título coincida con la suma por canal. Si no coincide, hay filas duplicadas, perdidas o mal asignadas.

### Comprobaciones antes de calcular

Haz una lista corta: no hay unidades negativas sin explicación, no hay fechas fuera del periodo, no hay precios cero salvo regalos identificados, todos los títulos tienen fecha de publicación y la suma de devoluciones no supera las ventas acumuladas. Una comprobación que falla no se ignora. Abre las filas, decide y anota.

### Los indicadores

Elige pocos y defínelos: ingreso neto, unidades netas, tasa de devolución, margen directo, meses de stock y participación en el ingreso. Para cada uno, fórmula, periodo y tratamiento de faltantes. En el ejemplo, los cuatro títulos principales suman 59.000 de 100.000, es decir 59 %, y los ocho primeros, 81,5 %. Ese dato plantea una dependencia que el informe debe tratar.

### Calcular con un ejemplo a la vista

Para el título 3, con 252 ventas netas en seis meses y 90 ejemplares en stock, los meses de stock son 90 entre 42, unos 2,1. Para un título hipotético con 12 devoluciones sobre 80 entregas, la tasa de devolución es 15 %. Coloca en el informe un ejemplo resuelto de cada indicador, para que quien lee vea la fórmula sobre una fila real y no solo su nombre. Redondea de forma coherente y no muestres más decimales de los que los datos permiten.

Declara el tratamiento de las novedades: un libro con cuatro meses de vida no puede compararse por ingreso anual con uno de diez años. Muéstralo aparte o compáralo en sus primeros cuatro meses.

### El primer gráfico: comparar

Para comparar ingresos entre títulos, usa barras ordenadas de mayor a menor, con eje que empiece en cero, unidades en el eje y etiquetas legibles. Con veinte títulos, quizá convenga mostrar los diez primeros y agrupar el resto como «otros», diciéndolo. El título del gráfico debe expresar el hallazgo: «Ocho títulos aportan más de cuatro quintos del ingreso».

Incluye un texto alternativo que describa lo que se ve y la tabla de datos en un anexo. No confíes en el color para distinguir grupos.

### El segundo gráfico: ver el tiempo

Para la evolución de un título o del total, una línea mensual con el periodo completo es más útil que dos cifras sueltas. Marca los eventos que conoces, como una promoción o una mención, con una nota. No dibujes una línea de tendencia sin decir cómo la calculaste ni la prolongues como si fuera certeza.

### Elegir entre pronóstico y precio

Elige según la pregunta. Si la decisión es cuánto imprimir o cuándo reponer, pronostica. Si es si conviene una rebaja o una subida, analiza precio. No hagas ambos a medias para llenar páginas. En cualquiera, explica por qué elegiste ese análisis, qué historia de datos usas, qué supuestos pones y qué resultado te haría cambiar de opinión. Con pocas observaciones, la forma honesta es presentar un rango y una condición de revisión, no una cifra única.

Si tus datos tienen menos de doce meses, dilo: no puedes separar la estacionalidad de la tendencia. Propón qué medirías durante el año siguiente para resolverlo y quién se encargaría de registrarlo.

### El pronóstico o el precio

El proyecto pide uno de los dos. Para pronosticar el título 3, sus ventas netas mensuales del último semestre fueron 40, 44, 38, 42, 46 y 42: suman 252, un promedio de 42. Con 90 ejemplares en stock, quedan unos 2,1 meses. Para seis meses, tres escenarios con razones: bajo, 33 al mes, 198; central, 42, 252; alto, 50, 300. Si el plazo de reimpresión es de un mes y medio, se venderán unos 63 ejemplares mientras llega, así que el pedido no puede esperar mucho.

Si eliges analizar un precio, usa la comparación de unidades e ingresos antes y después, el umbral y los otros factores, como en la clase de elasticidad.

### Lo que un gráfico no debe hacer

Evita los ejes dobles que sugieren relaciones que no probaste, las áreas o volúmenes que exageran diferencias, las tortas con muchas porciones y los colores como única pista. No recortes el periodo para que una tendencia parezca más fuerte. Si usas una escala distinta de la habitual, anúnciala en el propio gráfico. Antes de incluirlo, pregúntate si alguien que solo vea la imagen y su título entendería lo mismo que tú. Si no, rehazlo o sustitúyelo por una tabla corta, que a veces comunica mejor con pocos números.

### La sensibilidad de la recomendación

Antes de recomendar, mueve los supuestos y mira si la decisión cambia. Para el título 3, con demanda de 33 al mes, el stock dura 2,7 meses y la reimpresión de 300 dejaría 192 ejemplares al final de seis meses; con 50 al mes, dura 1,8 y quedarían 90. En los tres escenarios conviene reimprimir, así que la recomendación es robusta frente a ese supuesto. Si en algún caso la respuesta fuera distinta, dilo y propón qué dato la resolvería.

La sensibilidad vale también para el costo: si la imprenta subiera el precio, ¿seguiría teniendo margen? Con una pregunta así evitas que una decisión dependa de una cifra que nadie ha confirmado.

### Conclusiones trazables

![Capas que conectan cada recomendación con la conclusión, la tabla de cálculo y la fuente fechada que la sostienen](../../../assets/diagramas/clases/43-18-2.svg)

Las capas conectan la acción con su origen. La conclusión que sostiene es que cada recomendación debe poder bajarse hasta una fuente. Deja de valer si la cadena se rompe: una recomendación que descansa en una impresión se presenta como juicio y no como hallazgo.

Una tabla de trazabilidad ayuda: conclusión, tabla o gráfico, fuente y fuerza. Ejemplo: «El título 3 se agotará en unos dos meses», tabla de stock y ventas, inventario del 2 de enero y liquidaciones, alta.

### Correlación, causa y lenguaje

![Cuatro cuadrantes que cruzan datos suficientes o escasos con control de otros factores alto o bajo para decidir cómo redactar una afirmación](../../../assets/diagramas/clases/43-18-3.svg)

El cuadro cruza cantidad de datos con control de otros factores. Sostiene que la redacción debe corresponder a la evidencia. Deja de valer como regla mecánica, porque «datos buenos» también depende de su calidad y no solo de su número.

Escribe «coincide con», «aumentó después de» o «se asocia con» cuando no hayas controlado nada; reserva «causó» o «gracias a» para pruebas que lo permitan. Revisa el informe buscando esos verbos.

### Las recomendaciones

Cada recomendación dice qué, por qué, quién, cuándo, cuánto cuesta aproximadamente y cómo se sabrá si funcionó. Limítalas: tres a cinco son manejables. Ordénalas por urgencia e impacto y escribe también lo que no se hará. Si una recomendación depende de un supuesto, nómbralo al lado.

### Cómo ordenar recomendaciones

Ordena por lo que se pierde si no se actúa. La reimpresión del título que se agota va primero porque el retraso cuesta ventas; la revisión de contratos puede esperar un mes. Para cada una indica esfuerzo, gasto aproximado, responsable y el criterio de éxito. Un criterio bien escrito dice qué número, en qué plazo y qué harás si no se cumple: «si en tres meses las ventas netas no alcanzan 100, no se reimprime de nuevo».

Incluye lo que no recomiendas. Explicar que no propones publicidad general porque no sabes cómo medir su efecto es tan informativo como las acciones.

### Los límites

Declara qué datos faltaron, qué periodos no se cubren, qué no se puede comparar, qué supuestos pesan y qué cambiaría la recomendación. Los límites van junto a las conclusiones y no escondidos al final. Una frase como «los datos de librerías llegan con dos meses de atraso y no incluyen noviembre ni diciembre» cambia cómo se lee una caída.

### El seguimiento después de entregar

El informe termina con una fecha para mirar de nuevo. Define qué cifras se revisarán, quién las reunirá y qué comparación se hará con lo previsto. En esa revisión, cada recomendación se marca como cumplida, en curso o descartada, con su razón. Así el informe deja de ser un documento aislado y se convierte en el primer punto de una serie, que permite aprender cuánto se equivocan tus escenarios y corregirlos. Guarda la versión entregada sin modificar.

Si la gerencia toma una decisión distinta de la recomendada, anótalo sin reproche, junto con la razón. También es información para la siguiente vuelta.

### Si algo se descubre tarde

A veces, al final, aparece un error que cambia una cifra importante. No lo escondas ni lo arregles a mano solo en el texto. Corrige la fuente o la regla de limpieza, deja que el libro recalcule y revisa todas las conclusiones que dependían de ese número. Anota en la bitácora qué pasó. Si el informe ya se entregó, envía una versión nueva con un aviso corto que diga qué cambió y qué no. La confianza en un análisis depende también de cómo corrige sus errores.

### El libro de cálculo

Ordena el libro por pestañas: léeme con propósito y fecha, fuentes, datos originales, datos limpios, bitácora, indicadores, gráficos y supuestos. No escribas cifras a mano dentro de las fórmulas sin una celda de supuesto. Comprueba totales contra las fuentes y prueba cambiar un dato para ver que las fórmulas respondan.

### Los datos de personas en el proyecto

El informe usa ventas y catálogo, que rara vez requieren identificar a nadie. Antes de trabajar, elimina de tus copias nombres, correos y direcciones de compradores, y conserva solo totales. Si una fuente los trae, la limpieza documenta que se quitaron. Las regalías de autores son información delicada: comparte cada liquidación solo con quien corresponde y, en el informe, agrega o anonimiza cuando no sea necesario individualizar. Aplica lo que viste en la clase de privacidad: finalidad, mínimo necesario, acceso limitado y plazo para borrar las copias de trabajo.

### El análisis de catálogo dentro del informe

Clasifica los veinte títulos con reglas escritas antes de ordenarlos, combinando aporte al ingreso, margen, antigüedad y meses de stock. Con las cifras del ejemplo, los primeros ocho forman el grupo principal. La tabla dice para cada título su grupo, su acción y si faltan datos. No repitas aquí todo el desarrollo del método; basta con la regla, la tabla y las excepciones explicadas, como un libro que se mantiene por su función cultural pese a su bajo aporte.

### El mercado y los lectores como contexto

El informe puede incluir un párrafo sobre el entorno: cómo se mueve el segmento, qué dicen los estudios de lectura y qué hacen libros comparables. Úsalo como contexto y no como prueba de lo que pasará con tus títulos. Un estudio nacional sobre hábitos no predice las ventas de una colección concreta, y un comparable exitoso no garantiza el tuyo. Cita cada dato externo con su fuente, fecha y población estudiada. Si no tienes ninguno fiable, omite la sección antes que rellenarla con impresiones.

### Los canales y la dependencia

Añade una tabla con la parte de ingreso de cada canal y el principal riesgo de depender de él. Si un solo canal concentra la mayor parte, dilo en el resumen, porque puede cambiar la prioridad de las acciones. No hace falta un análisis completo de plataformas; basta la cifra, la fecha de consulta de las reglas que cites y una alternativa concreta. Así la gerencia ve el catálogo y la puerta por la que llega el dinero.

### El tono ante resultados desfavorables

Puede que el análisis muestre que la mayoría de los libros vende poco o que una apuesta no funcionó. Escríbelo con precisión y sin culpar a personas. «Cuatro títulos tienen más de dos años de stock» es un hecho; «se imprimió mal» es un juicio que necesita explicar qué se sabía cuando se decidió. Una decisión pudo ser razonable con la información disponible y resultar mal. El informe mira hacia la siguiente decisión y deja que la anterior enseñe sin convertirla en acusación.

### La economía detrás de cada recomendación

Una recomendación con costo debe mostrar la cuenta. Para reimprimir 300 ejemplares, supuesto de 3 por unidad, el desembolso es 900. Si cada venta deja 7 después de la regalía, como en el ejemplo de la clase de economía de la industria, bastan 129 ventas para recuperarlo, y el escenario bajo de 198 lo cubre. Declara que ese margen es un supuesto ilustrativo y usa el real de tu contrato. Sin la cuenta, la gerencia no puede comparar la reimpresión con otras formas de gastar el presupuesto.

### La estructura del informe

De ocho a diez páginas, por ejemplo: portada y resumen de decisión; pregunta y alcance; datos y limpieza; indicadores de catálogo; gráficos y lectura; pronóstico o precio; recomendaciones; límites; declaración de uso de inteligencia artificial y anexos. El resumen de la primera página debe entenderse solo: la pregunta, la respuesta, las tres acciones y la principal duda.

### Escribir para quien decide

El lector principal quizá tenga diez minutos. Empieza cada sección con su conclusión y luego el detalle. Usa frases cortas, evita siglas sin definir y pon las tablas largas en anexos. No llenes páginas para llegar a ocho: si sobra espacio, profundiza en los límites o en la sensibilidad. Cada gráfico aparece cerca del texto que lo interpreta y con una frase que diga qué se ve, qué permite concluir y qué no.

Revisa la coherencia de cifras entre resumen, tablas y texto. Un número distinto en dos lugares destruye la confianza en todo lo demás.

### La revisión por otra persona

Pide a alguien que elija tres cifras del resumen y las siga hasta la fuente sin tu ayuda. Luego, que lea las recomendaciones y diga qué afirmación le parece menos respaldada. Anota el resultado y corrige. La revisión no es un trámite: es la prueba de que el informe funciona sin que estés delante. Registra quién revisó y en qué fecha.

### Las páginas, repartidas con intención

Un reparto orientativo para nueve páginas: una de resumen, una de pregunta y datos, una y media de indicadores y catálogo, una y media de gráficos, una de pronóstico o precio, una y media de recomendaciones, media de límites y una de declaración y anexos breves. Ajústalo a tu caso. Las tablas completas de veinte títulos y la bitácora detallada van en el libro de cálculo, con una referencia en el texto. Lo que el lector necesita para decidir no puede estar escondido en un anexo.

### Contar la historia sin forzarla

Un informe tiene un hilo: qué se quería decidir, qué se encontró, qué se hará. Ese hilo no autoriza a elegir solo los datos que lo favorecen. Si algo contradice tu recomendación, muéstralo y explica por qué no la cambia, o cámbiala. Los hallazgos inesperados que no afectan la decisión pueden ir en una nota para el futuro. Resiste la tentación de convertir cada número interesante en una sección: sobrecargar al lector oculta lo importante.

### Trabajar en equipo

Si varias personas preparan el informe, reparte por tareas con un responsable de la bitácora y otro de la revisión, y usa una sola copia de los datos limpios. Dos versiones paralelas producen cifras distintas y horas perdidas en conciliarlas. Acuerda nombres de archivos con fecha, definiciones de los indicadores antes de calcular y un momento en que los datos se congelan. Después de ese punto, cualquier cambio se anota y se comunica. Quien redacta no debe ser la única persona que entiende cómo se obtuvo cada número.

### El uso honrado de los comparables

Comparar con otros libros o editoriales ayuda a dar escala, pero solo si la comparación es justa: mismo formato, precio parecido, periodo equivalente y público cercano. Explica por qué elegiste cada comparable y qué no comparte. No publiques cifras de otra empresa que hayas recibido en confianza. Si el comparable es una suposición tuya sobre ventas ajenas, llámala suposición y no la conviertas en una columna de datos junto a las propias.

### Antes de entregar

Haz una última pasada con una lista: la pregunta aparece en la primera página; cada cifra del texto coincide con el libro; los gráficos tienen título, unidades, fuente y descripción; los faltantes están declarados; los verbos causales tienen respaldo; las recomendaciones tienen responsable y plazo; los límites son visibles; la declaración de IA está completa y no hay datos personales en ningún anexo. Marca cada punto solo cuando lo hayas comprobado abriendo el archivo, no de memoria.

### Cerrar con una pregunta abierta

Termina el cuerpo del informe diciendo qué querrías saber y todavía no sabes, y qué costaría averiguarlo. Puede ser el efecto real de una promoción, el margen de los dos títulos sin costos o quién compra la colección de relatos. Ordena esas preguntas por cuánto cambiarían una decisión. Una o dos bien elegidas orientan el trabajo del semestre siguiente mejor que una lista larga de deseos.

### Guardar el proyecto completo

Entrega el informe, el libro, la bitácora, los gráficos y la declaración juntos, con una nota que explique en qué orden abrirlos. Archiva una copia fechada con los datos originales, borrando lo personal que no deba conservarse. Dentro de un año, tú u otra persona podrá repetir el análisis con las mismas reglas y comparar. Esa continuidad es lo que convierte un ejercicio en una práctica profesional.

### La declaración de uso de IA

Usa la plantilla del programa. Indica qué herramienta, para qué tareas, qué datos se le entregaron, qué verificaste y qué no. Si no usaste ninguna, decláralo. No le entregues datos personales ni contratos sin permiso y base legal. Una cifra que una herramienta generó sin fuente no entra en el informe.

## Ejemplo guiado

### Caso: el informe de Faro de Tinta

Ficticio.

**Antes.** «El catálogo va mal; hay que vender más. Recomendamos publicidad porque la gente no conoce los libros».

**Paso 1: pregunta.** Qué hacer el próximo semestre con veinte títulos, con 5.000 de presupuesto y bodega limitada.

**Paso 2: datos.** 208 filas limpias, inventario contado, costos de dieciocho títulos.

**Paso 3: indicadores.** 59 % del ingreso en cuatro títulos; dos títulos con menos de tres meses de stock; cuatro con más de dos años de stock.

**Paso 4: gráficos.** Barras de ingreso por título y línea mensual total con dos promociones marcadas.

**Paso 5: pronóstico.** Título 3, 198 a 300 ejemplares en seis meses.

**Paso 6: recomendaciones.**

> 1. Reimprimir 300 ejemplares del título 3 este mes; cubre el escenario alto con el stock actual. Se revisa en tres meses.
> 2. Probar un impulso de dos títulos de la franja intermedia, con un criterio de éxito escrito.
> 3. Revisar contratos y formato bajo demanda de los cuatro con más stock.

**Paso 7: límites.** Faltan costos de dos títulos; los datos de librerías no cubren el último mes; no se puede atribuir ventas a campañas.

**Después.** La gerencia puede preguntar por cualquier cifra y Lucía abre la tabla y la fuente.

### Lo que Lucía descubre al revisar

Un colega sigue la cifra de meses de stock y encuentra que el inventario contado y el sistema difieren en 40 ejemplares del título 9. No coinciden porque una devolución se registró dos veces en el sistema. Lucía corrige la bitácora, usa el conteo físico y recalcula. La acción sobre ese título no cambia, pero el informe ahora dice que el sistema no es fiable para el stock y añade una recomendación pequeña: contar cada trimestre. La revisión no solo corrigió un número; mostró un problema de origen que, sin trazabilidad, habría pasado sin que nadie lo notara.

### La tabla de trazabilidad de Lucía

La incluye en la segunda página del anexo, con datos inventados. Primera fila: «cuatro títulos aportan 59 % del ingreso», tabla de participación, liquidaciones de doce meses, fuerza alta. Segunda: «el título 3 se agotará en unos dos meses», tabla de stock y ventas, inventario contado y liquidaciones, alta. Tercera: «una de las promociones coincidió con más ventas», línea mensual, mismos informes y calendario de acciones, baja para hablar de causa. La cuarta fila queda como juicio declarado: mantener el título de poesía por compromiso con la autora, sin dato que lo mida.

Cuando la gerencia pregunta si la promoción «funcionó», Lucía muestra la fuerza baja y explica qué prueba haría falta. La conversación cambia de defender una opinión a decidir si vale la pena hacer esa prueba. Ese es el tipo de resultado que el proyecto busca.

### El resumen de la primera página

Muestra inventada: «Decisión: qué hacer el próximo semestre con veinte títulos y un presupuesto de 5.000. Respuesta: reponer el título que se agota, probar el impulso de dos títulos intermedios y revisar contratos y formato de los cuatro con más stock. Principal riesgo: cuatro títulos aportan 59 % del ingreso. Principal duda: faltan costos de dos títulos y los datos de librerías no cubren el último mes. Próxima revisión: en tres meses». Con esas cinco frases, la gerencia puede decidir qué más necesita leer.

### Caso breve: la versión de un autor

Tomás Vidal, ficticio, no tiene veinte títulos propios. Trabaja con un catálogo simulado de veinte, lo declara en la portada y describe cómo generó las cifras. Sus conclusiones hablan del método y no del mercado real.

## Práctica

### Taller: el proyecto completo

**Materiales.** Datos de al menos veinte títulos, hoja de cálculo, plantilla de declaración de uso de IA.

**Tiempo.** Entre ocho y doce horas, en varias sesiones.

1. **Pregunta (45 min).** Decisión, responsable y restricciones.
2. **Fuentes (1 h).** Lista fechada.
3. **Limpieza (2 h).** Bitácora y copia original.
4. **Indicadores (2 h).** Definiciones y cálculos.
5. **Gráficos (1 h).** Dos, con texto alternativo.
6. **Pronóstico o precio (1 h).** Con escenarios.
7. **Redacción (3 h).** Informe, trazabilidad y límites.
8. **Revisión (45 min).** Otra persona sigue tres cifras hasta la fuente.

**Orden recomendado.** No escribas el informe antes de tener la bitácora y los indicadores. Redactar primero empuja a buscar datos que confirmen el texto, en lugar de dejar que el texto responda a los datos.

**Entregables.** `informe.pdf`, el libro de cálculo, los gráficos y `declaracion-ia.md`.

## Ejercicios

### 1. Pregunta

Convierte «queremos entender las ventas» en una pregunta de decisión.

**Criterio de aceptación:** acción, quién y plazo. **Pista:** qué harías distinto según la respuesta.

### 2. Bitácora

Escribe tres reglas de limpieza y aplícalas a diez filas.

**Criterio:** otra persona obtiene lo mismo. **Pista:** define duplicado.

### 3. Lenguaje causal

Reescribe «la campaña subió las ventas 20 %» sin prueba controlada.

**Criterio:** describe asociación y periodo. **Solución comentada:** «Las ventas fueron 20 % mayores durante la campaña; no se descartan otros factores».

### 4. Trazabilidad

Elige una recomendación y baja por la cadena hasta la fuente.

**Criterio:** cuatro niveles. **Pista:** si falta uno, es juicio.

### 5. Gráfico

Corrige un gráfico de barras que empieza en 8.000.

**Criterio:** eje en cero o cambio de tipo justificado. **Solución comentada:** las barras comparan longitudes.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Informe sin decisión | Pregunta vaga | Formular acción y responsable |
| Cifras sin origen | No se registran fuentes | Tabla de trazabilidad |
| Datos editados sobre el original | Prisa | Copia intacta y bitácora |
| Verbos causales sin prueba | Deseo de explicar | Revisar redacción |
| Gráficos ilegibles | Demasiada información | Simplificar y describir |
| Faltantes ocultos | Celdas rellenadas | Marcar y declarar |

El error más grave es una recomendación costosa sostenida por una impresión disfrazada de dato. El más común, dedicar todo el tiempo a calcular y nada a explicar.

## Autoevaluación

**1. ¿Qué hace buena a una pregunta de decisión?**

<details><summary>Respuesta</summary>

Termina en una acción, con responsable, plazo y restricciones.

</details>

**2. ¿Por qué conservar el archivo original?**

<details><summary>Respuesta</summary>

Para poder repetir la limpieza y detectar errores introducidos.

</details>

**3. ¿Qué haces con un título sin costos?**

<details><summary>Respuesta</summary>

Lo marco, lo excluyo o calculo en dos versiones y declaro el efecto.

</details>

**4. ¿Qué es la trazabilidad?**

<details><summary>Respuesta</summary>

Poder ir de cada recomendación a la conclusión, la tabla y la fuente.

</details>

**5. ¿Cuándo puedes decir que algo causó otra cosa?**

<details><summary>Respuesta</summary>

Cuando una prueba controlada o un diseño adecuado lo respalde.

</details>

**6. ¿Qué debe contener la primera página?**

<details><summary>Respuesta</summary>

Pregunta, respuesta, acciones y la principal incertidumbre.

</details>

**7. ¿Qué declaras sobre la inteligencia artificial?**

<details><summary>Respuesta</summary>

Herramienta, tareas, datos entregados y verificaciones hechas, o que no se usó.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Pregunta de decisión | decision question | Pregunta que orienta una acción. |
| Trazabilidad | traceability | Seguir cada cifra hasta su origen. |
| Bitácora de limpieza | cleaning log | Registro de cambios a los datos. |
| Indicador | indicator | Medida definida para seguir algo. |
| Escenario | scenario | Supuesto coherente de futuro posible. |
| Texto alternativo | alt text | Descripción de una imagen. |
| Declaración de uso de IA | AI use statement | Cómo se usó y verificó una herramienta. |

## Evidencia y criterio de aceptación

**Artefacto:** informe de ocho a diez páginas con libro de cálculo, gráficos, recomendaciones y declaración de IA.

Lista de verificación:

- Pregunta de decisión explícita.
- Datos de al menos veinte títulos, reales con derecho de uso o simulados declarados.
- Fuentes fechadas y bitácora de limpieza.
- Indicadores definidos y faltantes declarados.
- Dos gráficos legibles con descripción.
- Pronóstico o análisis de precio.
- Recomendaciones trazables y sin causalidad no sustentada.
- Límites y declaración de IA.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Cifras sin origen o conclusiones sin datos |
| Suficiente | Todos los elementos y trazabilidad básica |
| Sólido | Además, sensibilidad, revisión por otra persona y una decisión con criterio de seguimiento |

## Límites

El informe describe los datos que tienes y no todo el mercado. Las reglas de plataformas, los contratos y la ley cambian; verifica su vigencia. No es asesoría legal, contable ni financiera. No publiques datos de autores o lectores sin permiso y base legal, y anonimiza o agrega cuando compartas. Cuida los derechos sobre cualquier material ajeno.

Haz el informe accesible: estructura con títulos, tablas con encabezados, gráficos con descripción y contraste suficiente. La inteligencia artificial puede ayudar a redactar o revisar, pero tú respondes por cada cifra.

### ¿Puedo usar datos simulados?

Sí, si lo declaras de forma visible y describes cómo se generaron. No saques conclusiones sobre el mercado real a partir de ellos.

### ¿Puedo superar las diez páginas?

El encargo pide de ocho a diez. Si necesitas más, mueve detalle a anexos o al libro de cálculo y deja en el cuerpo lo que sirve para decidir.

### ¿Cuántos gráficos debo incluir?

Al menos dos legibles. Añadir más solo si cada uno responde una pregunta distinta.

### ¿Debo incluir el código o las fórmulas?

Las fórmulas van en el libro de cálculo y se explican en la bitácora o en una pestaña de definiciones. En el informe basta con la fórmula en palabras y un ejemplo resuelto. Si usaste un programa o un guion, guárdalo con los datos para que otra persona pueda ejecutarlo.

### ¿Puede otra persona revisar mi informe si usa datos confidenciales?

Solo con permiso. Puedes preparar una versión con cifras agregadas o alteradas y declararlo, para que revise el método sin ver lo reservado.

### ¿Qué pasa si mis datos no permiten concluir?

Ese es un resultado válido. Di qué faltó y qué medirías para decidir.

## Fuentes

- Edward R. Tufte, The Visual Display of Quantitative Information: principios para gráficos honestos (sugerida, no consultada en esta versión).
- W3C, Pautas de Accesibilidad para el Contenido Web (WCAG) 2.2: uso del color, contraste y alternativas de texto (oficial, consultada el 2026-12-26). https://www.w3.org/TR/WCAG22/
- Amazon KDP, ayuda sobre KDP Reports: diferencias entre estimaciones e informes de pago (oficial, consultada el 2026-12-26).
- Darrell Huff, How to Lie with Statistics: errores de presentación y de interpretación (sugerida, no consultada en esta versión).
- Informes, liquidaciones e inventarios propios, con fecha (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Reúne las clases de este bloque, desde Fuentes de datos editoriales hasta Ética y privacidad de datos.

Con este informe cierras el bloque de analítica. El siguiente paso es usarlo: ejecutar las acciones, volver en tres o seis meses, comparar lo que ocurrió con lo previsto y corregir tu manera de medir.

---

<div align="center">

**[← Clase 43.17](../../43/17/README.md) · [📘 Bloque 43](../../../partes/43-datos-analitica-y-economia-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 44.01 (otro bloque) →](../../44/01/README.md)**

[⏮ Bloque 42](../../../partes/42-historia-del-libro-y-de-la-edicion.md) · [Bloque 44 ⏭](../../../partes/44-critica-y-teoria-literaria.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
