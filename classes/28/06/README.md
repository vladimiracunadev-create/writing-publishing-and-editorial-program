<div align="center">

# 📗 Clase 28.06 — Estructura de un artículo científico

**Bloque 28 · Publicación científica y editorial académica · clase 6 de 30**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 28.05](../../28/05/README.md) · [📘 Bloque 28](../../../partes/28-publicacion-cientifica-y-editorial-academica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 28.07 →](../../28/07/README.md)**

[⏮ Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [Bloque 29 ⏭](../../../partes/29-revistas-y-publicaciones-seriadas.md)

</div>

---

**Roles que más usan esta parte:** [Divulgador/a científico](../../../roles/divulgador-cientifico.md) · [Editor/a académico y científico](../../../roles/editor-academico-cientifico.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md)

## Antes de empezar

Vienes de recorrer el ecosistema, los tipos de publicación, la revisión por pares, el acceso abierto y la editorial universitaria. En todo ese recorrido el artículo apareció como un paquete que se envía, evalúa y publica. Hoy lo abrirás por dentro para ver cómo se organiza y por qué.

El caso conductor es ficticio. Belisario Antileo, inventado, es técnico agrícola y trabajó con un grupo de productores en parcelas de ladera. Probaron dejar una cubierta de restos vegetales entre hileras y midieron cuánta tierra bajaba con las lluvias. Tiene un borrador de doce páginas donde todo está mezclado: cuenta cómo empezó la idea, describe las mediciones, da opiniones sobre lo que debería hacer el gobierno, pone resultados entre dos párrafos de historia y termina pidiendo apoyo. La pregunta es cómo ordenarlo para que un lector pueda entender, juzgar y usar lo que hay.

Vas a producir `esquema-imryd.md`: un esquema de un artículo real con la función de cada sección y su resumen reescrito. Lo usarás al preparar un manuscrito y en el proyecto final.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar la función de introducción, métodos, resultados y discusión y el hilo que las une.
2. Redactar un título informativo y elegir palabras clave que ayuden a encontrar el trabajo.
3. Escribir un resumen que permita entender el trabajo sin leer el cuerpo.
4. Detectar material que está en la sección equivocada y reubicarlo.
5. Reconocer las variantes de la estructura según la disciplina y el tipo de contribución.
6. Separar resultado, interpretación y recomendación.
7. Desmontar un artículo publicado e identificar su función sección por sección.

## Por qué importa

Un artículo se lee de formas muy distintas. Alguien busca si le sirve y mira título y resumen. Otro quiere el dato y va a una tabla. Otro evalúa el método antes de creer nada. Una estructura reconocible permite a cada lector llegar adonde necesita sin leerlo todo, y permite al autor comprobar que no falta ninguna pieza del razonamiento.

Cuando las funciones se mezclan, pasan cosas concretas. Un revisor no encuentra cuántas parcelas se midieron porque el número está escondido en la introducción. Un lector toma una opinión por resultado porque aparece junto a las cifras. Una conclusión afirma más de lo que los datos muestran porque nada obligó a separarlas. Ordenar no es un adorno: es parte del razonamiento.

Para quien edita, la estructura es la herramienta de diagnóstico más rápida. Antes de tocar una coma, puedes preguntar a cada párrafo qué función cumple y si está donde debe.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Introducción | Lleva de lo conocido a la pregunta | Justifica por qué leer |
| Métodos | Describe qué se hizo | Permite juzgar y repetir |
| Resultados | Presenta lo obtenido | Separa datos de opiniones |
| Discusión | Interpreta, compara y limita | Da sentido sin exagerar |
| Título y resumen | Anuncian el contenido | Deciden si se encuentra y se lee |
| Variantes | Cada área ajusta la forma | Evita imponer un molde |

## La idea, paso a paso

### Por qué existe una estructura

Imagina que cada artículo se organizara a gusto de su autor. Cada lector tendría que aprender un mapa nuevo y adivinar dónde están las respuestas. Las comunidades científicas fueron acordando formas estables que facilitan leer, evaluar y comparar. La más conocida en muchas áreas experimentales y de salud se abrevia **IMRyD** en español, por introducción, métodos, resultados y discusión, o IMRaD en inglés.

La estructura refleja el orden del razonamiento, no necesariamente el orden en que se hizo la investigación ni en que se escribe. Puedes empezar por los métodos, que ya conoces, luego los resultados, después la discusión y dejar para el final la introducción y el resumen. El lector recibe un recorrido lógico aunque tú lo hayas construido desordenado.

**Límite.** La estructura no convierte un mal estudio en uno bueno. Un artículo perfectamente ordenado puede tener una pregunta trivial o un método que no la responde. El orden hace visible el fallo, que es útil, pero no lo arregla.

![Cinco pasos que muestran cómo la pregunta de la introducción se conecta con métodos, resultados, discusión y conclusión](../../../assets/diagramas/clases/28-06-1.svg)

La figura muestra el hilo que debe recorrer el texto. Cada eslabón responde al anterior: si la pregunta habla de erosión y los métodos miden rendimiento del cultivo, el hilo está roto. Si la conclusión recomienda una ley y los datos tratan de doce parcelas, el último eslabón se estiró demasiado. El esquema deja de ajustarse en trabajos donde no hay una pregunta única, como ensayos o revisiones, pero la idea de coherencia entre inicio y final sigue valiendo.

### La introducción: de lo conocido a la pregunta

La **introducción** contesta por qué este trabajo merece existir. Suele avanzar de lo general a lo particular: el problema, lo que ya se sabe, lo que falta o está en disputa y, al final, qué pregunta se aborda y cómo. No es una historia completa del tema ni un catálogo de lecturas.

El mecanismo que sostiene una buena introducción es el **hueco**: algo que se ignora, que se contradice o que no se ha probado en cierto contexto. Si no hay hueco, el lector no sabe para qué seguir. Si el hueco es «nadie lo ha estudiado en mi pueblo», hay que explicar por qué importa que sea en tu pueblo: suelo, clima, cultivo o condiciones que cambian la respuesta.

**Ejemplo.** «Las pérdidas de suelo por lluvia en laderas cultivadas preocupan a los productores de la zona. Las cubiertas vegetales se han recomendado para reducirlas, pero los estudios disponibles se han hecho sobre todo en pendientes suaves y con cultivos distintos. No se sabe cuánto reducen la pérdida en las laderas pronunciadas de esta comarca. En este trabajo comparamos parcelas con y sin cubierta durante dos temporadas». En cuatro frases hay problema, conocimiento, hueco y objetivo.

**Contraejemplo.** Una introducción que empieza por la historia de la agricultura, recorre tres siglos y llega a la pregunta en la página tres pierde al lector antes de ofrecerle una razón para quedarse.

Conviene que las afirmaciones sobre lo conocido vayan citadas y que las citas digan de verdad lo que el texto les atribuye. Verificar eso es una tarea de edición que se trata en las clases de citas y estilos.

### Los métodos: lo que permite juzgar

Los **métodos** describen qué se hizo con el detalle suficiente para que otra persona competente pueda evaluarlo y, en lo posible, repetirlo. Incluyen el diseño, los participantes o muestras, cómo se eligieron, qué se midió y cómo, qué se comparó, cómo se analizaron los datos y qué aprobaciones o permisos hubo cuando correspondían.

La prueba de suficiencia es concreta: ¿podría un colega saber cuántas parcelas, de qué tamaño, con qué pendiente, en qué fechas, con qué instrumento y cómo se asignó la cubierta? Si Belisario escribe «medimos el suelo perdido», no se puede juzgar. Si escribe cómo colocó recipientes al pie de cada parcela, cuándo los vació y cómo secó y pesó el material, sí.

Los métodos no son el lugar para resultados ni para defensas. «Se usaron seis parcelas, que mostraron gran diferencia» mezcla. Tampoco se ocultan las desviaciones: si en una fecha un recipiente se desbordó y el dato se descartó, se dice.

En muchos campos existen **guías de reporte**, listas acordadas de lo que un tipo de estudio debería informar. La red EQUATOR reúne guías para investigación en salud. Úsalas como lista de comprobación si tu área las tiene, sin convertir su cumplimiento en prueba de calidad.

### Los resultados: lo que se obtuvo

Los **resultados** presentan los hallazgos en el orden que responde a la pregunta, no necesariamente en el orden en que se obtuvieron. Texto, tablas y figuras se reparten el trabajo: las tablas guardan cifras exactas, las figuras muestran patrones, y el texto dice qué mirar sin repetir cada número.

La tentación es interpretar mientras se muestra. Una frase como «la cubierta protegió el suelo gracias a que frenó el agua» combina un resultado con una explicación que quizá no se midió. En resultados: «la pérdida fue menor en las parcelas con cubierta». En discusión: «la cubierta podría frenar el agua y retener partículas».

![Dos columnas que comparan una frase propia de resultados con una frase propia de la discusión](../../../assets/diagramas/clases/28-06-3.svg)

La comparación muestra el cambio de voz. La primera frase se sostiene con las mediciones; la segunda propone un mecanismo y usa «podría». Deja de funcionar si el estudio sí midió la velocidad del agua: entonces parte de la explicación pasa a ser resultado. La regla no es qué palabras están permitidas en cada sección sino qué se midió.

Informa también lo que no salió como esperabas. Un resultado sin diferencia, o con diferencia contraria, es información. Omitirlo da una imagen falsa del estudio. Y acompaña las cifras con lo necesario para entenderlas: unidades, número de observaciones y medida de variación cuando corresponda.

### La discusión: sentido y límites

La **discusión** responde qué significan los resultados. Suele empezar resumiendo la respuesta a la pregunta en dos o tres frases, compara con trabajos anteriores, propone explicaciones, reconoce límites y sugiere qué investigar después. Algunas revistas separan una sección de conclusiones.

Los **límites** no son una fórmula de cortesía. Deben decir cómo cada uno podría afectar la conclusión: «medimos dos temporadas, ambas con lluvias por debajo de lo habitual según los registros locales; el efecto en años de lluvias intensas puede ser distinto». Un límite genérico, como «el estudio es pequeño», no orienta al lector.

Cuidado con los saltos. De «en estas seis parcelas se perdió menos suelo» no se sigue «las cubiertas vegetales resuelven la erosión en la región» ni «el gobierno debe obligar a usarlas». La recomendación puede aparecer como propuesta, rotulada como tal, con sus condiciones.

### El título

El título es lo más leído. Debe decir de qué trata el trabajo con la precisión necesaria para encontrarlo y sin prometer más de lo que hay. Los títulos informativos suelen nombrar el fenómeno, el contexto y a veces el diseño: «Cubierta de restos vegetales y pérdida de suelo en laderas cultivadas: una comparación de dos temporadas».

Un título que anuncia una conclusión, como «Las cubiertas detienen la erosión», afirma más de lo que dos temporadas permiten. Un título ingenioso sin palabras del tema, como «Cuando la tierra se queda», puede no aparecer en ninguna búsqueda. Algunas áreas aceptan subtítulos o juegos; las normas de la revista mandan.

### El resumen

El **resumen** es un artículo en miniatura. Quien lo lea debe saber qué se preguntó, cómo se estudió, qué se encontró y qué significa. Muchos lectores no irán más lejos y muchas bases de datos solo muestran el resumen. Algunas revistas piden un resumen **estructurado**, con apartados rotulados; otras, un párrafo corrido.

Reglas útiles: incluir los datos principales, no solo «se discuten los resultados»; no introducir nada que no esté en el cuerpo; no usar siglas sin explicar; evitar citas salvo que la revista lo permita; respetar la extensión pedida.

**Contraejemplo.** «Se presenta un estudio sobre las cubiertas vegetales. Se analizan sus efectos y se ofrecen conclusiones de interés para la región». Tres frases que no informan nada.

### Palabras clave

Las **palabras clave** ayudan a que el trabajo se encuentre. Conviene que añadan términos que no están en el título, que usen vocabulario de la comunidad y, si existe un vocabulario controlado en tu área, que lo tengan en cuenta. Ya viste en el bloque de metadatos que describir bien es parte de publicar.

### Lectura por capas

![Cuatro capas de lectura de un artículo desde el título hasta el texto completo, cada una con más detalle que la anterior](../../../assets/diagramas/clases/28-06-2.svg)

La figura muestra que un artículo se lee por niveles. Cada capa debe ser coherente con las demás: un resumen que anuncia una reducción importante y una tabla que muestra poca diferencia destruyen la confianza. La figura no dice que todos lean en ese orden; algunas personas empiezan por las figuras y otras por los métodos. Lo que sostiene es que cada parte debe entenderse por sí misma y no contradecir a las otras.

### Figuras y tablas dentro de la estructura

Cada figura o tabla cumple una función dentro de resultados, a veces de métodos. Debe citarse en el texto, numerarse en orden y poder entenderse con su título y notas. Su diseño ocupa una clase propia; ahora fíjate en que la estructura determina dónde van y qué preguntan.

### Variantes según el área

No todas las disciplinas usan IMRyD. En **humanidades**, el artículo suele organizarse como argumento: introducción con la tesis, apartados temáticos o cronológicos, y conclusión. En **matemáticas**, definiciones, teoremas y demostraciones. En estudios **cualitativos**, resultados y discusión a menudo se entrelazan porque la interpretación es parte del análisis; es legítimo si se declara y si queda claro qué es testimonio y qué es lectura. En **informes de caso**, presentación, intervención, evolución y discusión. En **revisiones**, pregunta, método de búsqueda, síntesis y límites. Algunas revistas colocan los métodos al final. La guía de autores decide.

**Decisión práctica.** Si no sabes qué estructura usar, abre cinco artículos recientes de la revista destino, anota sus encabezados y busca el patrón. Después lee la guía de autores; si difieren, manda la guía.

### Secciones que rodean el cuerpo

Además del cuerpo hay declaraciones que muchas revistas piden: autoría y contribuciones, financiación, conflictos de intereses, aprobaciones éticas y consentimientos, disponibilidad de datos, agradecimientos y referencias. No son relleno: permiten al lector juzgar quién hizo qué, quién pagó y dónde comprobar.

### Ordenar un borrador desordenado

Hay un método rápido. Imprime o copia el borrador y marca cada párrafo con una letra: P para problema y antecedentes, M para lo que se hizo, R para lo que se obtuvo, D para interpretación, X para lo que no pertenece, como opiniones políticas o anécdotas. Los párrafos con dos letras se parten. Luego agrupa y ordena. Lo que queda en X se guarda por si sirve para una carta, un informe o una nota de divulgación, pero no se fuerza dentro del artículo.

Este método también revela ausencias: si no hay ningún párrafo M que explique cómo se eligieron las parcelas, falta una pieza que ningún reordenamiento creará.

### La extensión y el reparto

Las revistas suelen fijar límites de extensión, de número de tablas y figuras y de referencias. No son caprichos: el espacio de evaluación y de producción es limitado. Un reparto equilibrado suele dar a métodos y resultados lo que necesiten para ser juzgables y mantiene breve la introducción. Cuando sobra texto, lo primero que suele poder reducirse es la historia del tema y las repeticiones entre resultados y discusión; lo último, la información sin la cual no se puede evaluar el estudio.

Si la revista permite material suplementario, úsalo para lo que un lector especialista querrá consultar, como protocolos detallados o tablas extensas, sin esconder allí nada que cambie la conclusión. Un dato adverso desplazado al suplemento es una forma de ocultarlo, aunque técnicamente esté publicado.

**Ejemplo.** Belisario tiene las mediciones de cada lluvia. En el cuerpo deja el total por parcela y temporada; en el suplemento, cada episodio, con las fechas en que un recipiente se desbordó.

### Coherencia entre las partes

La mayoría de los errores estructurales no están dentro de una sección sino entre dos. Conviene revisar parejas. La pregunta del final de la introducción debe ser la misma que responde el primer párrafo de la discusión. Cada procedimiento descrito en métodos debe tener un resultado, y cada resultado, un procedimiento. Las cifras del resumen deben coincidir con las de las tablas. La conclusión debe usar el mismo grado de certeza que los resultados.

Una forma rápida de comprobarlo es hacer cuatro columnas: objetivo, método, resultado y conclusión. Se escribe cada objetivo en una fila y se completa la fila. Una celda vacía señala un hueco; una fila que no encaja señala un objetivo que cambió por el camino.

### Lo que ve quien corrige y compone

La estructura también organiza el trabajo de producción. Los niveles de encabezado deben ser consistentes, porque de ellos salen la navegación y el marcado que estudiarás en las clases sobre XML. Una sección que se convierte en subsección por un descuido de formato puede quedar mal descrita en los metadatos. Los rótulos de las declaraciones, como financiación o disponibilidad de datos, deben aparecer donde la revista los espera, porque algunas herramientas los extraen automáticamente.

La corrección de estilo en un artículo respeta la función de cada sección. No unifica los tiempos verbales por comodidad: el pasado de los métodos, el presente con que se suele citar el conocimiento aceptado y la prudencia de la discusión comunican cosas distintas. Si cambias «sugieren» por «demuestran» para que la frase suene más firme, has modificado la conclusión, no el estilo.

### El párrafo como unidad

Dentro de cada sección, el párrafo es la pieza que hace avanzar el razonamiento. Un buen párrafo de un artículo dice una cosa: la anuncia en la primera o segunda frase y la sostiene con las siguientes. Si un párrafo empieza hablando de las parcelas y termina hablando del gobierno, son dos.

Hay una prueba sencilla llamada a veces lectura de las primeras frases: lee solo la primera frase de cada párrafo, en orden, y comprueba si se entiende el argumento. Si el recorrido es incoherente, el problema está en la organización, no en las palabras. Si dos primeras frases dicen lo mismo, hay repetición. Si falta un paso, lo verás como un salto.

**Ejemplo.** En la discusión de Belisario las primeras frases quedan así: «La pérdida fue menor en las parcelas con cubierta. Esta diferencia coincide con lo descrito en pendientes más suaves. Un mecanismo posible es la reducción de la velocidad del agua. Dos temporadas secas limitan el alcance. Se propone repetir la comparación en años lluviosos». Leídas seguidas, cuentan la discusión entera.

### Cifras, unidades y redondeo

Una parte de la estructura es cómo se muestran los números, porque el lector compara entre secciones. Usa siempre las mismas unidades, acompáñalas de su nombre o símbolo correcto y no cambies de unidad entre el resumen, el texto y las tablas. Redondea con un criterio constante: no escribas 4,0832 si tu instrumento mide con mucha menos precisión, porque esa apariencia de exactitud engaña. Indica cuántas observaciones hay detrás de cada cifra y, si excluiste algunas, por qué.

Al informar una diferencia, da las dos cifras y no solo el porcentaje. «Se redujo un 37 por ciento» sin saber de qué cantidad a qué cantidad oculta si el cambio tiene alguna importancia práctica. Con las cifras ficticias del caso, de 4,1 a 2,6 unidades es una diferencia de 1,5, que el lector puede juzgar.

**Límite.** Las comparaciones estadísticas exigen métodos apropiados que no se enseñan aquí. Si no hiciste un análisis, no escribas «significativo»; di lo que observaste y con cuántos casos.

### Cómo cambia la estructura según quien lea

Una revista especializada puede dar por conocidos procedimientos habituales y citarlos sin describirlos. Una revista para profesionales puede pedir un apartado de implicaciones prácticas. Una revista interdisciplinar suele exigir que se explique más el contexto y los términos. La función de cada sección es la misma; cambia cuánto debe incluir para que su lector la entienda. Antes de recortar o ampliar, pregunta quién leerá y qué puede saber ya.

## Ejemplo guiado

Borrador, datos y personas son ficticios.

### Paso 1: el resumen original

Belisario escribió: «La erosión es un grave problema que afecta a nuestros campesinos. En este trabajo, fruto del esfuerzo de muchas personas, se estudian las cubiertas vegetales, que han demostrado ser una solución. Los resultados son muy positivos y se recomienda su uso».

El diagnóstico: no hay pregunta, no hay método, no hay cifras, afirma como demostrado lo que aún se investiga, recomienda sin límites y mezcla agradecimiento con contenido.

### Paso 2: reunir los datos ficticios

Seis parcelas en una misma ladera, tres con cubierta y tres sin ella, asignadas al azar; dos temporadas; recipientes al pie de cada parcela; pérdida media acumulada por temporada de 4,1 unidades en las parcelas sin cubierta y 2,6 en las que la tenían, según las cifras inventadas del caso; una temporada con un recipiente desbordado cuyo dato se excluyó.

### Paso 3: reescribir

«En las laderas cultivadas de la comarca no se conoce cuánto reducen las cubiertas de restos vegetales la pérdida de suelo por lluvia. Comparamos tres parcelas con cubierta y tres sin ella, asignadas al azar en una misma ladera, durante dos temporadas, recogiendo el material arrastrado al pie de cada parcela. La pérdida media acumulada fue de 2,6 unidades con cubierta y 4,1 sin ella. Un recipiente desbordado obligó a excluir un dato. La cubierta se asoció con menos pérdida en las condiciones observadas; la escasa lluvia de ambas temporadas y el pequeño número de parcelas impiden generalizar el efecto a años lluviosos o a otras pendientes».

### Paso 4: comprobar coherencia

El título se ajusta: «Cubierta vegetal y pérdida de suelo en una ladera cultivada: comparación de seis parcelas en dos temporadas». Las palabras clave añaden «erosión hídrica», «conservación de suelos» y el nombre del cultivo, que no estaban en el título.

### Paso 5: reubicar

Los párrafos sobre la política agrícola salen del artículo. La historia de cómo nació la idea se reduce a una frase en la introducción. La recomendación pasa al final de la discusión como sugerencia condicional: ensayar la cubierta en más pendientes y en años lluviosos antes de recomendarla de forma general.

### Antes y después, en una línea

Antes: «los resultados son muy positivos». Después: «la pérdida fue menor con cubierta, en estas condiciones». La segunda es menos entusiasta y mucho más útil, porque permite a otro productor saber si su situación se parece.

### Segundo caso: un artículo que no tiene métodos en el sentido experimental

Fresia Huenchumán, personaje inventado, escribe sobre cómo dos periódicos locales de principios del siglo pasado contaron una huelga portuaria. Su borrador abre con la historia del puerto, sigue con fragmentos de ambos diarios en orden de fecha y termina con una frase: «queda claro que la prensa fue parcial».

El diagnóstico usa la misma lógica, con otros nombres. Falta la pregunta: ¿qué quiere averiguar, además de que hubo parcialidad? La reformula así: «¿qué actores aparecen como responsables del conflicto en cada periódico y cómo cambia esa atribución a lo largo de la huelga?». Falta decir qué fuentes se usaron y cómo se seleccionaron: los dos periódicos, los números consultados, el criterio para elegir fragmentos y qué ejemplares no se conservan. No es una sección de métodos como la de Belisario, pero cumple la misma función y puede ir en la introducción o en una nota.

El cuerpo se reorganiza por las etapas del argumento y no solo por fechas: quién es el responsable en los primeros días, cómo cambia cuando interviene la autoridad y qué silencia cada periódico al final. La conclusión ya no dice que la prensa fue parcial, sino que un diario atribuyó el conflicto a agitadores externos y el otro a las condiciones de trabajo, y que ambos dejaron fuera la voz de las familias. Cada frase puede buscarse en las fuentes.

**Antes:** fragmentos en fila y una sentencia. **Después:** pregunta, fuentes y criterios, argumento en tres pasos, respuesta con sus límites, entre ellos los ejemplares perdidos.

## Práctica

### Taller: desmontar un artículo

**Materiales.** Un artículo de acceso libre con estructura reconocible, colores o marcas, un documento de texto y unos cien minutos.

1. **Identificar (10 min).** Referencia completa y tipo de contribución.
2. **Mapa de secciones (20 min).** Para cada sección y subsección, escribe en una línea su función. Si un párrafo cumple otra, anótalo.
3. **Hilo (15 min).** Copia la pregunta, el método central, el resultado principal y la conclusión. ¿Responden entre sí?
4. **Capas (15 min).** Lee solo el título y escribe qué esperas; luego el resumen; luego las figuras. Anota las contradicciones.
5. **Resumen reescrito (25 min).** Sin copiar frases, con pregunta, método, resultado con cifra si la hay y significado con límite.
6. **Palabras clave (5 min).** Cuatro, justificando cada una.
7. **Revisión (10 min).** Compara con el original y explica tres decisiones tuyas.

**Entregables.** `esquema-imryd.md` con el mapa, el hilo, el resumen original citado brevemente en tus palabras y el reescrito.

## Ejercicios

### 1. ¿En qué sección va?

Ubica: (a) «las parcelas medían diez metros»; (b) «la pérdida fue mayor sin cubierta»; (c) «este efecto coincide con lo descrito en pendientes suaves»; (d) «no se sabe si funciona en pendientes fuertes».

**Criterio de aceptación:** cada ubicación con su razón. **Solución comentada:** métodos, resultados, discusión e introducción; la (d) podría reaparecer en la discusión como límite, con otra redacción.

### 2. Título

Escribe tres títulos para un mismo estudio inventado y di cuál elegirías.

**Criterio:** ninguno promete más que los datos y el elegido nombra fenómeno y contexto. **Pista:** prueba a buscar las palabras de tu título y mira qué aparece.

### 3. Resumen sin cifras

Reescribe «los resultados fueron significativos y prometedores» para que informe.

**Criterio:** incluye qué cambió, en qué dirección y bajo qué condiciones; declara si los datos son ficticios. **Pista:** «significativo» tiene un sentido estadístico que no debes usar sin análisis.

### 4. Estructura no IMRyD

Propón los apartados de un artículo de historia sobre una polémica periodística.

**Criterio:** la tesis está al inicio, los apartados avanzan el argumento y la conclusión responde. **Pista:** no fuerces una sección de métodos; explica fuentes y criterios donde convenga.

### 5. Cazar el salto

Encuentra en un texto propio o inventado una conclusión que excede los resultados y ajústala.

**Criterio:** muestras el salto y la versión corregida. **Solución comentada:** revisa cambios de «asociado con» a «causa», de una muestra a «todos» y de «podría» a «debe».

### 6. Columnas de coherencia

Toma un artículo y completa la tabla de objetivo, método, resultado y conclusión para cada pregunta que declare.

**Criterio:** cada fila está completa o el hueco queda señalado con una frase. **Pista:** los objetivos suelen estar al final de la introducción; si la discusión responde algo que allí no aparece, anótalo como objetivo añadido por el camino.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Resultados en la introducción | Se quiere entusiasmar pronto | Anunciar el objetivo y dejar los datos para su sección |
| Métodos sin números ni criterios | Se dan por sabidos | Preguntar si un colega podría repetirlo |
| Interpretaciones mezcladas con datos | Se escribe como se piensa | Separar lo medido de lo propuesto |
| Resumen que solo anuncia temas | Miedo a revelar el final | Incluir hallazgos y límite |
| Conclusión mayor que el estudio | Deseo de impacto | Ajustar alcance a la muestra |
| Título ingenioso sin términos del tema | Gusto literario | Nombrar fenómeno y contexto |

El más dañino es la conclusión desmedida, porque es lo que más se repite fuera del artículo. Un titular periodístico toma la frase final, no la tabla. El remedio es comparar cada verbo de la conclusión con lo que el diseño permite.

El segundo es el método incompleto. Sin él, el resultado no se puede evaluar ni reutilizar en una síntesis, y el artículo se pierde como evidencia aunque esté publicado.

Un tercero merece atención porque es fácil de cometer sin mala intención: cambiar la pregunta después de ver los resultados y presentarla como si hubiera sido la de partida. Si un análisis surgió al mirar los datos, dilo. Puede ser una pista valiosa para un estudio nuevo, pero no tiene el mismo peso que una hipótesis que se planteó antes.

## Autoevaluación

**1. ¿Qué función cumple la introducción?**

<details><summary>Respuesta</summary>

Presentar el problema, lo sabido, el hueco y la pregunta que se aborda. Justifica por qué leer el trabajo.

</details>

**2. ¿Cuál es la prueba de unos métodos suficientes?**

<details><summary>Respuesta</summary>

Que una persona competente pueda evaluar y, en lo posible, repetir el procedimiento: muestra, selección, mediciones, comparación y análisis.

</details>

**3. Distingue resultado de interpretación con un ejemplo propio.**

<details><summary>Respuesta</summary>

Resultado: «hubo menos tierra recogida con cubierta». Interpretación: «la cubierta pudo frenar el agua». La primera se midió; la segunda propone un mecanismo.

</details>

**4. ¿Qué debe poder saber quien solo lee el resumen?**

<details><summary>Respuesta</summary>

Qué se preguntó, cómo se estudió, qué se encontró y qué significa, incluido el límite principal.

</details>

**5. ¿Por qué no siempre se usa IMRyD?**

<details><summary>Respuesta</summary>

Porque cada tipo de conocimiento argumenta de forma distinta; humanidades, matemáticas o estudios cualitativos tienen otras formas. Manda la guía de la revista y la costumbre del área.

</details>

**6. ¿Qué hay de malo en «las cubiertas detienen la erosión» como título para el caso?**

<details><summary>Respuesta</summary>

Afirma un efecto total y general que seis parcelas en dos temporadas poco lluviosas no permiten sostener.

</details>

**7. ¿Qué hace con un dato excluido?**

<details><summary>Respuesta</summary>

Se declara en métodos o resultados con su motivo; ocultarlo daría una imagen falsa de la integridad de los datos.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| IMRyD | IMRaD | Introducción, métodos, resultados y discusión. |
| Resumen estructurado | structured abstract | Resumen con apartados rotulados. |
| Hueco de conocimiento | knowledge gap | Lo que no se sabe y justifica la investigación. |
| Guía de reporte | reporting guideline | Lista de lo que un tipo de estudio debe informar. |
| Palabra clave | keyword | Término que ayuda a encontrar el trabajo. |
| Límite del estudio | limitation | Condición que restringe lo que puede concluirse. |
| Sección | section | Parte del artículo con una función definida. |
| Material suplementario | supplementary material | Contenido adicional que acompaña al artículo. |

## Evidencia y criterio de aceptación

El artefacto es `esquema-imryd.md`: el esquema de un artículo real con la función de cada sección y su resumen reescrito.

Lista de verificación:

- La referencia del artículo está completa.
- Cada sección tiene su función en una línea.
- Se señalan los párrafos que cumplen otra función, si los hay.
- El hilo pregunta, método, resultado y conclusión está expuesto.
- El resumen reescrito es propio y contiene límite.
- No agrega datos ausentes en el artículo.
- Se explican al menos tres decisiones.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Funciones | Solo encabezados copiados | Función por sección | Detecta mezclas y ausencias |
| Resumen | Anuncia temas | Cuatro elementos | Claro para un no especialista |
| Rigor | Añade afirmaciones | Fiel | Ajusta alcance y lo justifica |

## Límites

La estructura descrita es habitual en muchas áreas, pero no universal. Las revistas fijan extensión, apartados y formato del resumen; las guías de reporte se actualizan: verifica la vigente. No enseña estadística ni diseño de estudios, que requieren formación específica.

Las cifras del ejemplo son inventadas y no describen ningún suelo real. Sobre accesibilidad, usa encabezados bien jerarquizados, porque los lectores de pantalla navegan por ellos, y describe figuras. Sobre inteligencia artificial: puede sugerir estructuras, pero suele suavizar límites y añadir generalizaciones; compara con tus datos y declara su uso según la revista. Sobre ética: no omitas resultados desfavorables ni presentes como planificado un análisis que se decidió después.

### ¿Puedo citar mi propio trabajo anterior en la introducción?

Sí, cuando es parte de lo que ya se sabe o explica por qué haces esta pregunta. Cítalo como el trabajo de cualquiera, con la misma exactitud, sin usarlo para inflar el número de citas. Si parte de los datos o del texto ya se publicó, dilo con claridad: el lector debe saber qué es nuevo. En revisión anónima, la autorreferencia puede necesitar una redacción en tercera persona según las instrucciones de la revista.

### ¿Cuánto detalle pongo de un método conocido?

Lo suficiente para saber cuál usaste y en qué te apartaste de él. Si es un procedimiento bien establecido, puedes nombrarlo, citar la descripción original que hayas leído y contar tus cambios: otro instrumento, otra duración, otro criterio de exclusión. Los cambios son precisamente lo que un lector no puede adivinar. Si nadie fuera de tu grupo conoce la técnica, descríbela entera o ofrécela como material suplementario con una versión estable.

### ¿Qué hago si el artículo tiene dos preguntas?

Pregunta primero si son realmente dos artículos. Si comparten datos y método y una ayuda a entender la otra, pueden convivir, pero entonces enúncialas en el mismo orden en la introducción, respóndelas en ese orden en resultados y vuelve a ellas en la discusión. Si cada una necesita su propia muestra y su propia historia, separarlas con honestidad, declarando la relación, es mejor que un texto que no logra defender ninguna. Lo que no vale es partir un mismo hallazgo en dos para sumar publicaciones.

### ¿Se puede escribir el resumen al principio?

Puedes escribir un borrador para orientarte, pero reescríbelo al final. Las cifras y la fuerza de la conclusión suelen cambiar durante la redacción.

### ¿Qué hago si no hay diferencias?

Publicarlo si el estudio era capaz de detectarlas y explicar por qué es informativo. Di qué tamaño de efecto podías haber detectado si lo sabes; si no, decláralo como límite.

## Fuentes

- International Committee of Medical Journal Editors, *Recommendations for the Conduct, Reporting, Editing, and Publication of Scholarly Work in Medical Journals*. Qué respalda: la organización habitual del manuscrito biomédico (sugerida, no consultada en este apartado en esta versión).
- EQUATOR Network, biblioteca de guías de reporte. Qué respalda: la existencia de listas de información mínima por tipo de estudio (sugerida, no consultada en esta versión).
- Luciana B. Sollaci y Mauricio G. Pereira, «The introduction, methods, results, and discussion (IMRAD) structure: a fifty-year survey», *Journal of the Medical Library Association*, 2004. Qué respalda: la difusión histórica de la estructura en revistas de medicina (sugerida, no consultada en esta versión).
- Robert A. Day y Barbara Gastel, *How to Write and Publish a Scientific Paper*. Qué respalda: la función de cada sección y el resumen (sugerida, no consultada en esta versión).
- John M. Swales, *Genre Analysis*, 1990. Qué respalda: el análisis de los movimientos de la introducción (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Este esquema prepara Preparar un manuscrito para revisión, donde el texto se ajusta a una revista concreta, y Figuras, tablas y datos suplementarios. El bloque de artículos, ensayo y no ficción ofrece otras formas de argumentar que te ayudarán a comparar. Gestión de revisiones y decisiones editoriales mostrará cómo un editor usa esta estructura en la preselección.

El siguiente paso es Preparar un manuscrito para revisión. Ya sabes cómo se organiza el texto; ahora verás lo que la revista exige además del texto, desde el anonimato hasta las declaraciones. Guarda `esquema-imryd.md`: usarás el mismo método de desmontaje con tu propio borrador.

---

<div align="center">

**[← Clase 28.05](../../28/05/README.md) · [📘 Bloque 28](../../../partes/28-publicacion-cientifica-y-editorial-academica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 28.07 →](../../28/07/README.md)**

[⏮ Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [Bloque 29 ⏭](../../../partes/29-revistas-y-publicaciones-seriadas.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
