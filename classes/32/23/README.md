<div align="center">

# 📗 Clase 32.23 — Evaluación y métricas de calidad editorial con IA

**Bloque 32 · IA aplicada al ecosistema editorial · clase 23 de 26**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 32.22](../../32/22/README.md) · [📘 Bloque 32](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 32.24 →](../../32/24/README.md)**

[⏮ Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [Bloque 33 ⏭](../../../partes/33-investigacion-y-documentacion.md)

</div>

---

**Roles que más usan esta parte:** [Especialista en IA editorial](../../../roles/especialista-ia-editorial.md)

## Antes de empezar

En Humano vs IA vs humano+IA comparaste formas de trabajo y en Detección de texto generado: límites viste el daño que causa una cifra mal entendida. Ahora la pregunta es más amplia: ¿cómo se sabe si un resultado producido con ayuda de IA es bueno? Traes de Corrección asistida las ideas de cambio aceptado y rechazado, de Alucinaciones y fact-checking la verificación y de Auditoría de obra asistida la noción de criterio fijado de antemano.

El caso conductor es inventado. La editorial de Lucía Ferrer usa una herramienta para preparar borradores de las descripciones de sus libros, que Valeria revisa. Tras dos meses, Lucía pregunta si están quedando bien. Valeria contesta que sí, porque «casi no hay que tocarlas». Jorge dice que todas suenan igual. Mateo ha encontrado dos con un dato equivocado. Los tres tienen razón sobre cosas distintas, y ninguna de las tres respuestas sirve sola para decidir si seguir.

Vas a producir un archivo llamado `rubrica-calidad.md` con cinco criterios, una muestra evaluada con ellos y los resultados acompañados de los límites de la medición. Servirá para una tarea concreta: la que elijas. No existe una rúbrica universal de calidad editorial, y quien te ofrezca una estará dejando fuera lo que hace distinto a cada libro.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Derivar criterios de calidad del propósito de un texto y de sus lectores.
2. Distinguir criterios eliminatorios, de grado y contables, y usar cada uno correctamente.
3. Redactar descriptores observables que dos personas puedan aplicar de forma parecida.
4. Elegir una muestra, calibrar la evaluación y tratar los desacuerdos.
5. Calcular medidas sencillas sin atribuirles una precisión que no tienen.
6. Reconocer cuándo una métrica se ha convertido en el objetivo y deja de informar.
7. Declarar lo que la evaluación no mide.

## Por qué importa

Sin criterios, «bueno» significa «me gusta», «se hizo rápido» o «nadie se quejó». Las tres pueden ser ciertas de un texto con un dato falso. Con herramientas que producen prosa fluida el problema se agrava, porque la fluidez era antes una señal aproximada de que alguien había trabajado el texto y ahora puede no decir nada.

El riesgo opuesto es igual de real: medir lo fácil. Contar palabras, frases largas o erratas es barato y da cifras limpias. Si solo se mide eso, el trabajo se orientará a eso, y la utilidad, la exactitud o la voz quedarán sin dueño.

Una buena evaluación es pequeña, repetible y honrada. Dice qué se miró, con qué resultado y qué quedó fuera. Permite decidir y también cambiar de opinión con motivos.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Propósito | Define qué significa que el texto funcione | Sin él los criterios son arbitrarios |
| Criterio | Cualidad que se va a juzgar | Obliga a decir en qué consiste «bueno» |
| Descriptor | Cómo se ve cada nivel | Reduce el desacuerdo por palabras vagas |
| Muestra | Parte evaluada con un procedimiento | Permite extrapolar con prudencia |
| Calibración | Evaluadores ajustan juntos la escala | Sin ella cada uno mide otra cosa |
| Límite | Lo que la medida no captura | Evita decidir a ciegas con un número |

## La idea, paso a paso

### Calidad para quién y para qué

La **calidad** de un texto no es una propiedad que tenga por sí solo, como su número de palabras. Es la medida en que cumple un propósito para unos lectores, respetando ciertas condiciones. Una descripción de catálogo cumple si permite a quien duda saber de qué va el libro y si es para él, sin engañar. Un índice cumple si lleva a la página buscada. Una traducción cumple si dice lo que decía el original para su nuevo público.

Antes de cualquier criterio escribe tres líneas: qué es el texto, quién lo va a usar y qué debería poder hacer después de leerlo. En el caso de las descripciones: texto de unas cien palabras; una persona que mira la ficha en una tienda; decidir si el libro le sirve.

![Cinco niveles anidados que van del propósito del texto para sus lectores a la medida concreta, pasando por criterios, descriptores y procedimiento de muestra](../../../assets/diagramas/clases/32-23-1.svg)

La figura encadena cinco niveles, del propósito a la decisión. Sostiene que un criterio que no puede remontarse al propósito sobra, y que una medida sin decisión asociada es trabajo perdido. Deja de valer si se recorre una sola vez: al evaluar descubrirás criterios mal planteados y tendrás que subir a revisarlos, anotando el cambio.

### De la cualidad al criterio

Cinco familias de criterios cubren buena parte del trabajo editorial. No las adoptes sin más; elige y concreta.

**Exactitud**: lo que se afirma es verdadero y está respaldado. **Claridad**: el lector entiende a la primera lo que necesita. **Coherencia**: nombres, datos, tratamiento y tono no se contradicen. **Adecuación y voz**: suena a este libro, a esta colección, a este público. **Proceso**: tiempo, coste, datos expuestos, facilidad para revisar.

Las cuatro primeras hablan del resultado; la última, de cómo se obtuvo. Mantenlas separadas. Un texto excelente conseguido subiendo un original sin permiso no queda compensado por su calidad.

Cada criterio debe responder a una pregunta que se pueda contestar mirando. «¿Es bueno el estilo?» no sirve. «¿Contiene alguna frase que podría ir en la ficha de cualquier otro libro de la colección?» sí.

### Tres clases de criterio

![Comparación entre criterios eliminatorios, de grado y contables, con un ejemplo de cada uno y la forma de decidir con ellos](../../../assets/diagramas/clases/32-23-2.svg)

La comparación distingue tres formas de decidir. El criterio **eliminatorio** no se compensa con nada: un dato inventado, una promesa falsa, un dato personal expuesto. El **de grado** admite niveles. El **contable** produce un número. Lo que sostiene la figura es que no deben sumarse como si fueran lo mismo: un texto con exactitud nula y estilo excelente no tiene una calidad media. No vale como regla fija qué criterio va en cada clase; eso lo decide la consecuencia del fallo en tu contexto.

### Ejemplos y contraejemplos de un mismo criterio

Tomemos la claridad y veámosla en tres textos inventados para la ficha de un libro de cuentas domésticas. «Un recorrido integral por las dimensiones de la economía del hogar»: quien lo lee no sabe si es un manual, un ensayo o un curso, ni si es para ella. «Aprende a hacer un presupuesto familiar»: se entiende el tema y no a quién va dirigido ni qué incluye. «Para quien llega a fin de mes sin saber en qué se fue el dinero: cómo anotar gastos, separar lo fijo de lo variable y preparar el mes siguiente»: tema, público y contenido se captan a la primera.

El tercero no es mejor por ser más largo. Lo es porque responde a las preguntas de la persona que duda. Un contraejemplo útil: un texto de frases cortísimas y vocabulario sencillo, «Gasta menos. Vive mejor. Empieza hoy», puntuaría muy bien en cualquier fórmula de legibilidad y no dice de qué trata el libro. La claridad que importa es la del propósito, no la brevedad.

Haz este ejercicio con cada criterio de grado antes de evaluar. Si no logras inventar un ejemplo que distinga dos niveles, el criterio todavía no está pensado.

### Descriptores que se puedan aplicar

Un **descriptor** dice cómo se ve cada nivel. Tres niveles suelen bastar; con cinco o diez, las diferencias entre ellos se vuelven imaginarias.

Mal descriptor de claridad: «insuficiente: poco claro; suficiente: claro; sólido: muy claro». Repite el nombre del criterio. Buen descriptor: «insuficiente: después de leerlo no se puede decir de qué trata ni a quién sirve; suficiente: se entiende el tema, pero hay que releer alguna frase o el público queda implícito; sólido: tema y público se entienden a la primera, sin frases que haya que releer».

Las palabras observables son las que describen lo que puede señalarse en el texto: contradice, omite, repite, obliga a releer, menciona, no se apoya en la ficha. Las palabras que califican sin mostrar, como atractivo, potente o natural, necesitan un ejemplo al lado.

Acompaña cada criterio de un ejemplo de cada nivel, sacado de tu material o inventado. Los ejemplos enseñan más que las definiciones.

### Cosas que se cuentan

Algunas medidas sencillas son útiles. La **tasa de detección** de una corrección: errores encontrados entre los que había. La **tasa de avisos falsos**: avisos que no eran problema entre todos los avisos. La **tasa de aceptación**: propuestas aceptadas entre las hechas. El **tiempo de revisión** por unidad. El **número de defectos** por mil palabras o por ficha.

Cada una tiene su trampa. La tasa de detección exige saber cuántos errores había, lo que solo ocurre en textos preparados. La tasa de aceptación alta puede significar propuestas buenas o revisión descuidada. «Casi no hay que tocarlas», como dice Valeria, es una tasa de aceptación informal y por sí sola no distingue las dos cosas. Los defectos por mil palabras tratan igual una coma y una negación si no separas gravedad.

Hay métricas automáticas que comparan un texto con otro de referencia o estiman la legibilidad a partir de longitudes de frases y palabras. Pueden orientar. Las de legibilidad no saben si el texto es cierto ni si tiene sentido, y sus fórmulas dependen de la lengua: no uses en español una pensada para otra sin comprobarlo.

### Clasificar errores por tipo y gravedad

Contar errores dice cuántos; clasificarlos dice qué hacer. Una **tipología** es una lista corta de clases de fallo adaptada a tu tarea. Para una traducción asistida podría ser: omisión, adición, sentido cambiado, término incorrecto, gramática u ortografía, registro inadecuado. Para una descripción de catálogo: dato falso, promesa excesiva, frase genérica, público equivocado. Para un índice: entrada ausente, página errónea, términos duplicados, jerarquía confusa.

A cada fallo se le asigna además una **gravedad** según su consecuencia, no según lo que moleste. Tres grados bastan: **crítico**, si puede causar daño, engañar o exponer a alguien; **mayor**, si impide entender o usar una parte; **menor**, si se nota y no altera el uso. La misma clase de fallo puede tener gravedad distinta: una omisión en un saludo no es la omisión de «no» en una advertencia.

La combinación de tipo y gravedad orienta la corrección. Muchos críticos de un mismo tipo señalan una causa en el procedimiento. Muchos menores de un tipo, quizá una instrucción mejorable o una regla de estilo que falta. Si todos los fallos caen en «otros», tu tipología no describe tu trabajo y hay que rehacerla.

Evita listas enormes. Con veinte categorías, dos evaluadores asignarán la misma frase a casillas distintas y las cuentas por categoría serán tan pequeñas que no dirán nada.

### El acuerdo, con números

Vale la pena ver una vez cómo el acuerdo simple puede engañar. Supón, con cifras inventadas, que dos personas revisan 100 fichas y marcan cada una como «aceptable» o «no aceptable». Coinciden en 90. Suena muy bien. Pero si ambas marcan como aceptable alrededor del 95 % de todo, coincidirían en cerca del 90 % de los casos aun poniendo las marcas sin mirar, porque 0,95 por 0,95 más 0,05 por 0,05 da aproximadamente 0,905.

Es decir, ese 90 % de coincidencia no demuestra que apliquen el mismo criterio, sobre todo en los casos malos, que son los que importan. La comprobación práctica es sencilla: mira solo las fichas que alguna de las dos rechazó y cuenta en cuántas coincidieron. Si de diez rechazadas en total no coinciden en ninguna, la rúbrica no está funcionando, por alto que sea el porcentaje general.

### Coste, tiempo y esfuerzo

La calidad no se decide sin mirar lo que cuesta alcanzarla. Registra el **tiempo de principio a fin** por unidad: preparar la entrada, generar, revisar, corregir y aprobar. Anota aparte las repeticiones, porque pedir tres veces y elegir también es tiempo. Cuando sea relevante, el precio del servicio.

Presenta calidad y coste juntos y sin fundirlos en una sola cifra. «Las fichas cumplen los criterios con doce minutos de trabajo cada una; escritas desde cero, con veinte» permite decidir. Un índice que mezcle ambos en una puntuación oculta qué se está sacrificando. Y si la diferencia de tiempo sale de revisar menos, dilo, porque entonces no es un ahorro sino un riesgo aplazado.

### Comparar antes y después de un cambio

Cada vez que cambies la instrucción, la herramienta o el procedimiento, querrás saber si mejoraste. Guarda un **conjunto fijo de casos**, pequeño y variado, con sus materiales de origen e incluidos los que dieron problemas. Pasa ese conjunto antes y después y evalúa a ciegas, sin saber qué salida es de qué versión.

Observa caso por caso, no solo el total. Un cambio puede arreglar tres fichas y estropear dos que antes iban bien, y el promedio lo presentará como mejora. A esas pérdidas se les llama **regresiones**. Decide si las aceptas.

El conjunto fijo tiene un riesgo: acabas ajustando la instrucción a esos casos concretos. Añade de vez en cuando casos nuevos y retira los que ya no representan tu trabajo, anotando el cambio para no comparar cifras de conjuntos distintos como si fueran la misma serie.

### Cuando la medida se vuelve el objetivo

Existe un fenómeno conocido, asociado a menudo al nombre de Charles Goodhart: cuando una medida se convierte en meta, tiende a dejar de medir bien. Si premias fichas sin erratas, tendrás fichas cortas y planas. Si premias rapidez, menos verificación. Si premias propuestas aceptadas, propuestas tímidas.

La defensa es usar pocas medidas que se contrapesen, mantener siempre una lectura completa de algunas muestras y revisar de vez en cuando si los textos que puntúan bien son de verdad los que sirven.

Ten cuidado también cuando una herramienta evalúa lo que ella u otra ha producido. Puede preferir textos parecidos a los suyos, dar puntuaciones distintas al repetir o justificar con soltura una nota arbitraria. Si la usas como ayuda, compara sus juicios con los humanos en una muestra antes de fiarte y nunca le dejes el criterio eliminatorio.

### La línea de partida

Una cifra aislada casi nunca dice si algo va bien. Saber que cinco de ocho fichas son genéricas importa más si sabes cuántas lo eran cuando se escribían sin herramienta. Esa referencia previa es la **línea de partida**. Antes de introducir un cambio, evalúa con la misma rúbrica una muestra de trabajo anterior, sin saber de antemano qué vas a encontrar.

A menudo la sorpresa es que el trabajo anterior también tenía fallos que nadie había contado. No es un argumento a favor ni en contra de la herramienta: es lo que permite juzgarla con la misma vara. Si no conservas muestras antiguas comparables, dilo y toma como partida la primera medición, sin presentar como mejora algo que no puedes comparar.

### La muestra

No necesitas evaluarlo todo para saber cómo va. Necesitas elegir bien. Define la población, por ejemplo las descripciones generadas en los dos últimos meses. Saca una parte al azar, numerando y sorteando, y añade los casos de riesgo: libros con varios autores, cifras, traducciones, temas sensibles. Informa de las dos partes por separado, porque la segunda exagera a propósito los problemas.

El tamaño depende de lo que quieras detectar. Con diez fichas verás los defectos frecuentes y se te escaparán los raros. Si un fallo grave ocurre en una de cada cincuenta, lo más probable es que una muestra de diez no lo contenga. Por eso las muestras no sustituyen la comprobación sistemática de lo grave, como los datos.

### Quién evalúa y en qué condiciones

La persona que evalúa forma parte del instrumento. Conviene que conozca la materia y el público, y que no sea, si es posible, quien escribió la instrucción o revisó la salida: es difícil juzgar con distancia lo que uno ha dado por bueno. Cuando no haya nadie más, deja pasar un tiempo, esconde la fecha y la versión y dilo en el informe.

Las condiciones también pesan. La número treinta se lee con menos atención que la primera, y una ficha mediocre parece buena detrás de tres malas. Alterna el orden entre evaluadores, limita las sesiones y no mezcles la evaluación con la corrección: si arreglas mientras puntúas, acabarás calificando tu versión mejorada y no la que salió. Anota el fallo, puntúa y corrige después.

### Calibrar y discrepar

Si dos personas evalúan, que empiecen juntas con dos o tres ejemplos que no formen parte de la muestra, discutan sus notas y ajusten los descriptores. Eso es **calibrar**. Después puntúan por separado, citando en cada nota la frase o el dato que la justifica.

![Secuencia de cinco pasos para evaluar resultados asistidos: elegir la muestra, calibrar evaluadores, puntuar por separado, comparar desacuerdos y decidir](../../../assets/diagramas/clases/32-23-3.svg)

El flujo coloca la calibración antes y la revisión de desacuerdos después. Sostiene que discrepar no es un defecto del método sino información: señala un descriptor vago o un caso de verdad difícil. No vale como garantía de acierto, porque dos personas con los mismos prejuicios pueden coincidir en un error.

Una medida sencilla de acuerdo es la proporción de casos en que coinciden. Con pocas categorías, parte de la coincidencia puede deberse al azar; existen estadísticos que lo corrigen, como la kappa de Cohen, que no necesitas para empezar pero conviene saber que existe.

No promedies sin mirar. Si una persona pone insuficiente y otra sólido, el promedio «suficiente» no describe nada. Habladlo.

### Comprobar contra el origen, no contra la impresión

El criterio de exactitud merece un procedimiento propio, porque leer una salida y «no ver nada raro» no es comprobarla. Pon al lado el material de origen y recorre la salida señalando cada dato, nombre, cifra, promesa y relación de causa. Para cada uno, busca dónde está en el origen. Lo que no esté se marca, aunque suene razonable y aunque tú creas que es cierto: si es cierto y falta en la ficha interna, se añade la fuente; si no puedes respaldarlo, sale.

Haz también el recorrido inverso cuando importe: del origen a la salida, para descubrir omisiones. Una descripción puede no contener nada falso y haber dejado fuera que el libro es una edición abreviada, que es justo lo que el comprador necesitaba saber. Las omisiones no se ven leyendo solo el resultado, porque nada en él avisa de lo que falta.

### Del resultado a la decisión

Escribe antes qué harás. Por ejemplo: cualquier eliminatorio en la muestra obliga a revisar todas las fichas del periodo; más de una de cada cinco en insuficiente en algún criterio de grado lleva a cambiar la instrucción o el procedimiento y volver a evaluar en un mes; si no, se mantiene con revisión trimestral. Los umbrales son decisiones tuyas, discutibles, y por eso conviene que estén escritos.

Registra la versión de la rúbrica, la herramienta, la instrucción y la fecha. Sin eso no podrás saber si una mejora viene del trabajo o de un cambio de reglas.

### Informar en una página

Quien decide necesita leer el resultado en pocos minutos. Una página basta si sigue un orden: qué se evaluó y para qué; eliminatorios, aunque sean cero; cada criterio de grado con sus cuentas por nivel, no con una media; los contables con su unidad; dos ejemplos literales, uno bueno y uno malo; la decisión según la regla escrita; y los límites.

Escribe «5 de 8 insuficientes en especificidad» y no «62,5 % de deficiencia». Si presentas una evolución entre meses, comprueba que la rúbrica, el tipo de muestra y los evaluadores sean comparables, y si no lo son dilo junto a la cifra. Un gráfico que sube porque cambió la forma de puntuar es peor que no tener gráfico, porque alguien tomará decisiones mirándolo.

Termina la página con una propuesta de acción que tenga responsable y fecha. Un informe que describe sin pedir nada suele archivarse. Puede ser cambiar la instrucción, añadir un campo a la ficha interna, revisar todo un periodo o dejar las cosas como están y volver a mirar más adelante; en el último caso, di también qué resultado te haría reaccionar antes. Quien decide puede rechazar la propuesta, y entonces conviene que quede escrito qué se decidió en su lugar y con qué razón.

Guarda cada informe con la rúbrica y la muestra que lo produjeron. Dentro de unos meses, la pregunta será si algo mejoró, y sin esos materiales solo tendrás una conclusión suelta que nadie puede volver a examinar ni comparar con la nueva. Anota también quién conserva esa carpeta, para que no desaparezca cuando cambie el equipo o se renueve un ordenador.

### Lo que la medida no ve

Hay cualidades que se resisten: la sorpresa, la gracia, el acierto de una imagen, la confianza que un lector deposita en una colección. Y hay efectos que solo se ven en conjunto y con tiempo, como que todas las descripciones acaben sonando igual, que es lo que Jorge percibió. Ese efecto no aparece puntuando fichas de una en una; aparece leyéndolas seguidas.

Incluye por tanto una lectura de conjunto y una pregunta abierta al final de cada evaluación: ¿qué has notado que la rúbrica no recoge? Y deja escrito que la puntuación no dice que un libro sea bueno.

## Ejemplo guiado

Todo es ficticio: los libros, las fichas y las cifras.

**Antes.** La conclusión de Valeria: «Quedan bien: casi no hay que tocarlas».

**Después.** Propósito: que una persona decida en la ficha de la tienda si el libro le sirve. Rúbrica:

| Criterio | Clase | Pregunta |
| --- | --- | --- |
| Datos | Eliminatorio | ¿Todo dato está en la ficha interna y coincide? |
| Promesas | Eliminatorio | ¿Promete algo que el libro no da? |
| Claridad | De grado | ¿Se entiende tema y público a la primera? |
| Especificidad | De grado | ¿Valdría para otro libro de la colección? |
| Revisión | Contable | Minutos hasta aprobarla |

Población: 40 descripciones. Muestra: 8 al azar y 4 de riesgo. Valeria y Mateo calibran con dos fichas de fuera y descubren que entendían «especificidad» de forma distinta; añaden: «sólido si nombra al menos un elemento que solo este libro tiene».

Una ficha de la muestra, inventada:

> «Una guía imprescindible para todos los amantes de las plantas. Descubre consejos prácticos y llena tu hogar de vida.»

Datos: sin errores. Promesas: «para todos» no se sostiene, porque el libro trata solo de macetas en interior; se marca. Claridad: suficiente. Especificidad: insuficiente. Versión reescrita por Valeria: «Cómo mantener plantas en maceta en un piso con poca luz: qué especies aguantan, cuándo regar y qué hacer cuando amarillean las hojas. Para quien empieza y ya ha perdido alguna».

Resultados de las 8 al azar: ningún error de datos; 1 promesa excesiva; claridad insuficiente en ninguna; especificidad insuficiente en 5. En las 4 de riesgo: 1 error de año de edición. Lectura seguida de las doce: nueve empiezan con «Una guía».

Decisión según la regla escrita: hay un eliminatorio, así que se revisan los datos de las 40. La especificidad lleva a cambiar el procedimiento: antes de pedir el borrador, Valeria anota tres rasgos propios de cada libro. Se volverá a evaluar en un mes con otra muestra. Y en el informe se lee: «No medimos si las descripciones mejoran las ventas».

Fíjate en que las tres impresiones iniciales quedan ordenadas. Valeria medía esfuerzo de revisión; Jorge, especificidad en el conjunto; Mateo, exactitud.

### Segundo caso: medir una corrección con avisos

El mismo equipo evalúa, en otro ejemplo inventado, una función que avisa de posibles erratas e incoherencias en las pruebas de un libro. Aquí el propósito es claro: que llegue menos error al lector sin que la correctora pierda el día descartando avisos.

Preparan un capítulo con veinte problemas sembrados, de los cuales cuatro son de sentido. La herramienta emite 40 avisos. Mateo los revisa uno a uno: 14 señalan problemas sembrados, 3 señalan problemas reales no previstos y 23 no son nada, entre ellos un nombre propio marcado cinco veces.

Las cuentas: sumando los tres hallazgos, había 23 problemas conocidos y se detectaron 17, unas tres cuartas partes. De los 40 avisos, 23 fueron falsos, más de la mitad. De los cuatro problemas de sentido, detectó uno.

Ninguna cifra sola decide. La detección general parece útil; la de sentido, no; y los avisos falsos costaron 25 minutos. Lucía escribe la conclusión: sirve como repaso de erratas y nombres, antes de la lectura humana y nunca en su lugar; se cargará la lista de nombres propios del libro para reducir avisos y se medirá de nuevo. Y añade un límite: es un capítulo, con problemas sembrados por el propio equipo, de modo que no dice cuántos de los errores reales de otros libros encontrará.

Compáralo con el caso de las descripciones. Allí mandaban los descriptores y el juicio; aquí, las cuentas. El método sigue siendo el mismo: propósito, criterios, muestra, regla y límites.

## Práctica

**Materiales.** Entre doce y veinte salidas de una misma tarea, reales o preparadas, y el material de origen con que comprobarlas. Otra persona para calibrar, si puedes.

**Paso 1 (10 minutos).** Escribe en `proposito.md` las tres líneas: qué es, quién lo usa, qué debe poder hacer.

**Paso 2 (30 minutos).** Define cinco criterios con su clase y descriptores de tres niveles, con un ejemplo por nivel.

**Paso 3 (15 minutos).** Fija muestra y regla de decisión antes de evaluar.

**Paso 4 (20 minutos).** Calibra con dos ejemplos ajenos a la muestra y corrige descriptores.

**Paso 5 (45 minutos).** Puntúa en `evaluacion.md` citando evidencia. Si hay dos personas, por separado.

**Paso 6 (30 minutos).** Revisa desacuerdos, lee la muestra seguida y redacta `rubrica-calidad.md` con resultados, decisión y límites.

**Entregables:** `proposito.md`, `evaluacion.md` y `rubrica-calidad.md`.

## Ejercicios

**1. Del propósito al criterio.** Propón cuatro criterios para un índice alfabético generado y revisado.
*Criterio de aceptación:* cada uno se remonta al uso del índice. *Pista:* encontrar, no perderse entre entradas, páginas correctas.

**2. Arregla el descriptor.** «Sólido: el texto fluye bien.»
*Criterio de aceptación:* describe algo señalable y añade ejemplo.

**3. Clasifica.** Errata, cifra falsa, frase genérica, minutos de revisión, dato personal publicado.
*Criterio de aceptación:* eliminatorio, de grado o contable con justificación. *Solución comentada:* cifra falsa y dato personal, eliminatorios; minutos, contable; frase genérica, de grado; la errata suele ser contable, salvo que cambie el sentido.

**4. Calcula.** 30 avisos, 21 eran problemas reales y había 35 en total.
*Criterio de aceptación:* avisos falsos 9 de 30, un 30 %; detección 21 de 35, un 60 %.

**5. Trampa de la meta.** Describe qué pasaría si se pagara por fichas aprobadas a la primera.
*Criterio de aceptación:* explica el incentivo y propone un contrapeso.

**6. Límites.** Escribe tres cosas que tu rúbrica no mide.
*Criterio de aceptación:* específicas de tu tarea y con una forma de observarlas.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Nota media alta con un dato falso | Todo se suma | Criterios eliminatorios aparte |
| Cada evaluador puntúa distinto | Descriptores vagos y sin calibrar | Ejemplos y puntuación conjunta previa |
| Cifras con decimales sobre diez casos | Falsa precisión | Dar cuentas y tamaño de muestra |
| Solo se mide velocidad | Es lo fácil | Contrapesar con exactitud y utilidad |
| Todo puntúa bien y todo suena igual | Se evalúa de una en una | Lectura de conjunto |
| La rúbrica cambia sin aviso | No se versiona | Fechar y comparar solo lo comparable |

El más peligroso es el primero, porque una puntuación global tranquiliza justo cuando no debe. Presenta siempre los eliminatorios primero y por separado, aunque sean cero.

## Autoevaluación

**1. ¿Por qué empezar por el propósito?**

<details><summary>Respuesta</summary>

Porque la calidad es cumplimiento de un propósito para unos lectores; sin él los criterios son preferencias sueltas.

</details>

**2. ¿Qué distingue un criterio eliminatorio?**

<details><summary>Respuesta</summary>

No se compensa con otros: su incumplimiento basta para rechazar o revisar.

</details>

**3. ¿Qué es un buen descriptor?**

<details><summary>Respuesta</summary>

Uno que describe algo observable en cada nivel y permite que dos personas coincidan.

</details>

**4. ¿Qué puede significar una tasa de aceptación alta?**

<details><summary>Respuesta</summary>

Que las propuestas son buenas o que se revisa poco. Hace falta otra medida para distinguirlo.

</details>

**5. ¿Para qué se calibra?**

<details><summary>Respuesta</summary>

Para que los evaluadores entiendan igual los criterios y para descubrir descriptores vagos.

</details>

**6. ¿Qué no detecta una muestra pequeña?**

<details><summary>Respuesta</summary>

Los fallos raros, aunque sean graves. Por eso lo grave se comprueba de forma sistemática.

</details>

**7. ¿Qué le pasa a una medida convertida en meta?**

<details><summary>Respuesta</summary>

El trabajo se orienta a la cifra y esta deja de informar sobre lo que interesaba.

</details>

**8. ¿Puede una herramienta evaluar sus propias salidas?**

<details><summary>Respuesta</summary>

Puede opinar, pero con posibles preferencias e inconsistencias. Se compara con juicio humano y no decide lo eliminatorio.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Criterio | criterion | Cualidad que se juzga |
| Descriptor | descriptor | Descripción observable de un nivel |
| Rúbrica | rubric | Criterios y descriptores organizados |
| Eliminatorio | must-pass criterion | Condición que no se compensa |
| Métrica | metric | Medida cuantitativa definida |
| Muestra | sample | Parte evaluada de un conjunto |
| Calibración | calibration | Ajuste conjunto de la escala |
| Acuerdo entre evaluadores | inter-rater agreement | Grado de coincidencia entre quienes puntúan |
| Ley de Goodhart | Goodhart's law | Una medida usada como meta pierde valor como medida |
| Umbral | threshold | Resultado que activa una decisión |

## Evidencia y criterio de aceptación

El artefacto es `rubrica-calidad.md`, con la muestra evaluada. Verifica que:

- el propósito y los lectores están escritos;
- hay cinco criterios con clase y descriptores observables;
- la muestra y la regla se fijaron antes;
- cada nota cita evidencia;
- los eliminatorios se informan aparte;
- se tratan desacuerdos y lectura de conjunto;
- se declaran límites, versión y fecha.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Lista de adjetivos y una nota global |
| Suficiente | Criterios derivados del propósito, muestra evaluada y decisión |
| Sólido | Además calibración, desacuerdos analizados, contrapesos y límites concretos |

## Límites

Evaluar cuesta tiempo que sale de algún sitio. Si la medición de una tarea menor consume más de lo que la tarea ahorra, simplifícala: dos eliminatorios, una pregunta de grado y una lectura de conjunto al mes pueden bastar. La medida proporcionada es la que se sigue haciendo. Una rúbrica ambiciosa que se abandona a las tres semanas deja menos información que una lista de cuatro líneas sostenida durante un año.

Recuerda también que los resultados describen lo que pasó con un equipo atento, que sabía que estaba midiendo. En una semana de entregas la revisión puede ser otra. Mira de vez en cuando lo publicado sin avisar de antemano, como parte normal del trabajo y no como vigilancia, y contrasta esas lecturas con lo que dicen tus muestras.

La rúbrica sirve para una tarea, un público y un momento. No compares puntuaciones de rúbricas distintas ni traslades sus umbrales a otro género. No mide ventas, recepción crítica ni valor literario, y las conclusiones sobre ellos requieren otros métodos.

Evaluar textos puede convertirse en evaluar personas. Di de antemano para qué se usarán los resultados. Las decisiones laborales tienen reglas propias según la ley aplicable; esto no es asesoría legal.

Las herramientas y sus actualizaciones cambian el comportamiento que mediste. Una evaluación caduca.

Sobre accesibilidad, incluye entre los criterios, cuando proceda, que el texto sea utilizable por quien usa lector de pantalla o necesita lenguaje claro, y prueba con esas personas cuando puedas.

### Preguntas frecuentes

**¿Cuántos criterios son demasiados?** Si no puedes aplicarlos en unos minutos por caso, se rellenarán sin mirar. Cinco es un buen techo para empezar.

**¿Puedo poner una nota única?** Puedes, después de mostrar los eliminatorios y cada criterio. La nota sola oculta lo que hay que arreglar.

**¿Puedo evaluar sin una segunda persona?** Sí, con menos garantías. Define los descriptores con ejemplos, evalúa dos veces una parte de la muestra con varios días de diferencia y compara tus propias notas. Si cambian mucho, el descriptor es vago. No llames a eso acuerdo entre evaluadores, porque no lo es, y decláralo en los límites.

**¿Qué hago con las quejas de lectores?** Trátalas como otra fuente, que llega sin muestreo y con su propio sesgo: escribe quien se molesta lo suficiente. Cada una merece comprobarse y puede revelar un criterio que faltaba. La ausencia de quejas, en cambio, no demuestra calidad.

**¿Cada cuánto cambio la rúbrica?** Cuando descubras un fallo importante que no recoge o cambie el propósito del texto. Junta los cambios, versiónalos y aplícalos desde una fecha, sin reescribir resultados anteriores.

**¿Y la literatura?** Puedes revisar coherencia y exactitud. El valor se discute en lecturas y argumentos, no con una suma.

## Fuentes

- NIST, *Artificial Intelligence Risk Management Framework* (AI RMF 1.0). Qué respalda: definir medidas según el contexto y revisarlas, dentro de la función de medición (sugerida, no consultada en esta versión).
- NIST, *Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile* (NIST AI 600-1), 2024. Qué respalda: que la IA generativa requiere evaluar riesgos como el contenido falso; se consultó su ficha (oficial, consultada el 2026-12-26).
- ISO 5060, *Translation services: Evaluation of translation output*. Qué respalda: la evaluación por tipos y gravedad de errores en traducción (sugerida, no consultada en esta versión).
- Jacob Cohen, «A coefficient of agreement for nominal scales», *Educational and Psychological Measurement*, 1960. Qué respalda: el coeficiente kappa (sugerida, no consultada en esta versión).
- Marilyn Strathern, «"Improving ratings": audit in the British University system», *European Review*, 1997. Qué respalda: la formulación difundida de la idea asociada a Goodhart (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Esta clase amplía los criterios de Humano vs IA vs humano+IA y da herramientas a Auditoría de obra asistida. Se relaciona con Calidad de metadatos y auditoría y con Análisis semántico con IA.

Has evaluado lo que sale. Antes de seguir conviene mirar lo que entra: un manuscrito inédito es frágil y no se recupera una vez fuera. Seguridad y confidencialidad de manuscritos trata cómo clasificarlo y qué herramientas pueden tocarlo.

---

<div align="center">

**[← Clase 32.22](../../32/22/README.md) · [📘 Bloque 32](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 32.24 →](../../32/24/README.md)**

[⏮ Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [Bloque 33 ⏭](../../../partes/33-investigacion-y-documentacion.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
