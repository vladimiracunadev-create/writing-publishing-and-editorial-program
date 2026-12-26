<div align="center">

# 📗 Clase 32.08 — Edición asistida

**Bloque 32 · IA aplicada al ecosistema editorial · clase 8 de 26**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 32.07](../../32/07/README.md) · [📘 Bloque 32](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 32.09 →](../../32/09/README.md)**

[⏮ Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [Bloque 33 ⏭](../../../partes/33-investigacion-y-documentacion.md)

</div>

---

**Roles que más usan esta parte:** [Especialista en IA editorial](../../../roles/especialista-ia-editorial.md)

## Antes de empezar

Vienes de Corrección asistida, donde cada propuesta era pequeña y muchas veces había una norma a la que acudir. Hoy las propuestas son grandes: mover un capítulo, recortar una escena, adelantar una tesis, eliminar una voz secundaria. Ninguna norma dice quién tiene razón. De Corrección y edición profesional traes la idea de que la edición empieza por entender qué intenta el texto, y de Análisis semántico con IA, que un mapa generado es una hipótesis que se contrasta abriendo los pasajes.

El caso es inventado. Gonzalo Peña edita un libro de una autora que narra su primer año como maestra rural. El capítulo cinco avanza despacio: la maestra describe durante varias páginas el camino a la escuela antes de que ocurra algo. Gonzalo pide a un asistente una opinión. La respuesta es segura y ordenada: empezar por el conflicto con el padre de un alumno, resumir el camino en un párrafo, mover la carta del final al principio y unificar el tono. Suena a consejo de editor. Gonzalo está cansado y tiene la fecha encima. La tentación de enviarlo tal cual a la autora es grande.

El artefacto de la clase es `informe-edicion.md`: el informe de edición de un capítulo, con las sugerencias de la herramienta evaluadas y la decisión final justificada.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Separar el diagnóstico de un problema de la solución que se propone.
2. Formular el propósito de un capítulo antes de pedir opiniones.
3. Pedir a la herramienta descripciones, preguntas y alternativas, no veredictos.
4. Evaluar una propuesta por sus efectos en ritmo, voz, dependencias y promesas.
5. Reconocer los consejos genéricos y la tendencia a homogeneizar.
6. Redactar un informe de edición propio, respetuoso y accionable.
7. Decidir y explicar cuándo no conviene usar la herramienta.

## Por qué importa

La edición de fondo es donde más se juega la identidad de un libro. Un consejo sobre comas cambia una línea; uno sobre estructura puede cambiar qué libro es. Y es el terreno donde una respuesta fluida impresiona más, porque usa el vocabulario del oficio: tensión, arco, ritmo, gancho.

Hay además una relación en juego. La autora confía en que quien le escribe leyó su libro y pensó en él. Si recibe un informe compuesto por una máquina y firmado por su editor, la confianza queda comprometida aunque nadie lo descubra, y si lo descubre, más. La herramienta puede ayudar a mirar; no puede haber leído por ti.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Diagnóstico frente a arreglo | Un aviso puede ser útil y su solución mala | Evita aceptar o rechazar en bloque |
| Consejo genérico | Aplica convenciones frecuentes | Puede borrar lo singular |
| Resumen | Reduce el capítulo a hechos | Pierde lo que ocurre sin ser hecho |
| Dependencias | Un cambio arrastra otros | Mover sin comprobar rompe el libro |
| Voz | Reescrituras la acercan a una media | Es el valor más difícil de recuperar |
| Decisión | Persona identificable con la autora | La responsabilidad no se delega |

## La idea, paso a paso

### Qué hace la edición de fondo

La **edición de fondo**, o de desarrollo, examina si el libro logra lo que se propone: estructura, proporciones, punto de vista, argumento, personajes, información que falta o sobra. Trabaja sobre el efecto en un lector concreto. Su producto no es un texto corregido, sino un juicio razonado que permite a quien escribe tomar decisiones.

Por eso una intervención de la herramienta en esta capa es distinta de la corrección. No arregla; opina. Y una opinión vale por sus razones y por quien las sostiene. Cuando el texto generado dice «el ritmo decae», no ha experimentado ningún decaimiento. Ha producido la frase que suele acompañar a descripciones largas. Puede acertar, y entonces el acierto se comprueba leyendo.

![Capas desde la propuesta del libro hasta la frase, que muestran por qué conviene resolver primero las decisiones más amplias](../../../assets/diagramas/clases/32-08-3.svg)

Las capas ordenan las decisiones de la más amplia a la más fina. Sostienen un orden de trabajo: pulir las frases de un capítulo que va a cortarse es trabajo perdido. No es un orden rígido, porque a veces reescribir un párrafo revela que la estructura falla, y entonces se vuelve arriba.

### Primero el propósito

Antes de pedir nada, escribe dos o tres frases: qué hace este capítulo en el libro, qué debe saber o sentir el lector al terminarlo y quién es ese lector. Para el capítulo de la maestra: «muestra la distancia física y social entre ella y el pueblo; al final el lector debe entender por qué la carta del padre la hiere tanto».

Con ese propósito, las páginas del camino ya no son evidentemente sobrantes: construyen la distancia. Quizá sean demasiadas, pero la pregunta cambia de «¿cómo acelero?» a «¿cuánta distancia necesita sentir el lector y con qué escenas?».

Si no logras escribir el propósito, ahí está el primer problema de edición, y conviene hablar con la autora antes de tocar nada.

Si entregas el propósito a la herramienta, sus sugerencias se ajustarán mejor, y también tenderán a confirmarlo. Para una primera mirada puede convenir lo contrario: pedirle que diga, sin información previa, qué cree que intenta el capítulo. Si no coincide con tu frase, tienes un indicio de que el texto no lo comunica, o de que la lectura fue superficial. Se decide releyendo.

### Pedir descripciones antes que consejos

La salida más útil suele ser la más modesta. Pide que describa: «para cada página o bloque numerado, qué ocurre, qué información nueva aparece y qué pregunta queda abierta». El resultado es una tabla de movimientos que se puede comprobar línea a línea y que muestra, sin opinar, que durante cuatro bloques no se abre ninguna pregunta.

Después pide preguntas: «¿qué preguntaría un lector al terminar este bloque?». Luego, si quieres propuestas, pide varias y contrapuestas: «da tres maneras de atender la lentitud, una que no corte nada». Obligar a la alternativa sin recorte suele ser revelador, porque la primera propuesta de estas herramientas tiende a ser resumir.

Evita «mejora este capítulo». Devuelve un capítulo nuevo, y con él una decisión que nadie tomó.

### Diagnóstico y solución

Un buen lector señala síntomas con precisión y suele equivocarse más en el remedio, porque el remedio depende de intenciones que solo conoce quien escribe. Con las herramientas pasa algo parecido y conviene separar siempre las dos cosas.

![Matriz que cruza si el problema señalado es real con si el arreglo propuesto es bueno, para no rechazar un buen aviso por una mala solución](../../../assets/diagramas/clases/32-08-2.svg)

El cuadro muestra cuatro situaciones. La más valiosa de reconocer es la del problema real con arreglo malo: se conserva el aviso y se descarta la solución. La más peligrosa es la del falso problema con arreglo limpio, porque la versión nueva se lee bien y nadie pregunta por qué se cambió. La matriz no dice cómo saber si el problema es real; eso exige leer y, a menudo, otro lector.

Para nombrar el problema usa el texto: «entre la primera y la cuarta página la narradora no quiere nada concreto» es un diagnóstico que se puede discutir. «Falta tensión» no lo es.

### La tendencia a lo parecido

El consejo generado se apoya en lo que más se ha escrito sobre escritura: empezar en la acción, mostrar en vez de contar, eliminar adverbios, cerrar cada capítulo con intriga, dar a cada personaje un deseo claro. Son convenciones que sirven en muchos libros. Aplicadas a todos, producen libros que se parecen.

Una memoria lenta puede vivir de su lentitud. Un ensayo puede necesitar dar rodeos. Una novela puede negarse a resolver. La pregunta no es si el texto cumple la convención, sino si lo que hace sirve a su propósito. Cuando una sugerencia pudiera darse igual para cualquier libro, desconfía y exige que se apoye en frases concretas de este.

El mismo sesgo actúa sobre las tradiciones narrativas. Formas que no siguen el esquema de conflicto y resolución más difundido pueden aparecer señaladas como defectos. No son defectos por eso.

### La voz

Cuando la propuesta incluye reescribir, aunque sea «para mostrar», la redacción de la herramienta se cuela. Una autora que escribe con frases que se enredan y vuelven puede recibir un párrafo limpio y preferirlo un instante. Ese instante es el riesgo.

Regla de trabajo: en el informe no van párrafos generados como modelo de cómo debería escribir. Se describe el efecto buscado y se deja que ella encuentre la frase. Si hace falta ejemplificar un procedimiento, escríbelo tú sobre un material distinto, señalado como ejemplo.

### Lo que un cambio arrastra

Mover la carta del padre al principio parece una operación limpia. Pero el capítulo tiene dependencias: en la página dos la maestra todavía no conoce al padre; en la página seis explica por qué el recreo es el peor momento, y esa explicación prepara la carta. Si la carta abre, la maestra reacciona ante alguien que el lector no ha visto, y el recreo llega como justificación tardía.

Antes de aceptar un movimiento, haz una lista: qué información usa el pasaje movido que se daba antes, qué pasajes posteriores daban por hecho el orden anterior, qué referencias temporales cambian, qué capítulos vecinos quedan afectados. La herramienta puede ayudar a preparar la lista, comprobada después.

Prueba el cambio en una copia y lee de corrido. El efecto de una estructura no se evalúa en un esquema.

### El resumen como instrumento engañoso

Muchas opiniones generadas se apoyan implícitamente en un resumen: lo que ocurre. En un resumen, cuatro páginas de camino son una línea. De ahí que parezcan sobrantes. Pero en ellas puede estar la voz, el paisaje que explica la pobreza o la espera que hace pesar lo que sigue. Lo que no es acontecimiento desaparece del resumen y no por ello carece de función.

Cuando la sugerencia sea cortar, lee lo que se cortaría y anota todo lo que hace. Después decide.

### La decisión editorial es de personas

La herramienta propone, quien edita evalúa, quien escribe decide sobre su obra dentro de lo pactado, y la editorial responde por lo que publica. Cada uno puede decir que no.

![Secuencia de cinco pasos para evaluar una propuesta de edición: reconstruir el propósito, nombrar el problema, probar el cambio en una copia, leer el efecto y decidir con la autora](../../../assets/diagramas/clases/32-08-1.svg)

La secuencia obliga a fijar el propósito y a nombrar el problema antes de probar la solución. Sostiene que una sugerencia no se acepta por sonar bien, sino por el efecto observado en una copia. No sirve para cambios mínimos, donde sería desproporcionada, ni sustituye el tiempo de reposo que una decisión grande agradece.

### El informe que recibe la autora

Un informe de edición empieza por lo que funciona, con citas, porque eso es lo que no debe romperse. Después, pocos problemas ordenados por importancia: síntoma localizado, efecto en el lector, posibles caminos sin imponer uno. Termina con preguntas. Está escrito en tus palabras y puedes defender cada línea en una conversación.

Sobre el uso de la herramienta, sé claro según lo acordado. Si usaste un asistente para preparar una tabla de movimientos o para contrastar, dilo en una línea. Si la autora o el contrato no permiten entregar el texto a un servicio externo, no lo entregues.

### Material ajeno e inédito

Un capítulo de memorias menciona personas reales: alumnos, padres, vecinos. Antes de enviarlo a cualquier servicio hay dos permisos distintos, el de la autora sobre su obra y la cautela sobre los datos de terceros, que puede estar regulada. A veces la respuesta correcta es trabajar sin herramienta, o con un extracto anonimizado que no permita reconocer a nadie.

### Editar personajes y puntos de vista

En narrativa, muchas propuestas generadas atañen a los personajes: que tengan una meta más clara, que cambien más, que sean más simpáticos. Cada una merece la misma separación entre aviso y receta. Un personaje sin meta visible puede ser un fallo o puede ser el retrato de alguien paralizado. La pregunta es si el lector tiene algo a lo que atender mientras tanto.

La petición de «más simpatía» es especialmente delicada. Los asistentes tienden a suavizar rasgos ásperos y a resolver las ambigüedades morales en favor de la amabilidad. Una madre dura puede ser el centro del libro. Si aceptas que explique sus razones en la segunda página, quizá ganes comprensión y pierdas la tensión que sostenía doscientas.

Con el punto de vista conviene una comprobación concreta, que sí puede hacerse con ayuda: marcar las frases en que la narradora en primera persona cuenta lo que no pudo saber. La herramienta propone candidatas; tú las lees, porque algunas serán conjeturas legítimas de quien recuerda años después («mi madre debió de pensar») y otras, descuidos.

### Editar argumentos

En un ensayo la edición pregunta si la conclusión se sigue de lo que se ha mostrado. Una forma provechosa de usar el asistente es pedirle que extraiga, capítulo por capítulo, la afirmación principal, las razones y los supuestos no dichos, con la frase que apoya cada uno. Los supuestos son lo que más cuesta ver a quien escribe, porque para esa persona no son supuestos.

Comprueba cada atribución. Es fácil que la herramienta convierta una sugerencia tímida en una tesis, o que complete un razonamiento con un paso que tú no diste y que ella considera natural. Si la reconstrucción te parece mejor que tu texto, cuidado: quizá has leído en tu capítulo el argumento que acaban de escribir para ti. Vuelve a las frases y pregunta si el paso está allí.

Pide también la objeción más fuerte y quién la sostendría. No inventes después que esa persona existe o que dijo algo: si la objeción tiene autores, se buscan y se citan; si no, se presenta como objeción posible.

### La proporción y las cuentas

Parte del diagnóstico estructural se puede medir sin interpretar. Cuenta las palabras por capítulo y por escena, anota en qué página aparece por primera vez cada línea principal, cuánto ocupa la preparación antes del primer cambio, cuántos capítulos seguidos pasan sin un personaje. Una hoja de cálculo basta. Las cifras no dicen que algo esté mal; dicen dónde mirar y permiten que autora y editor hablen de lo mismo. «El camino ocupa la tercera parte del capítulo» es un hecho que se puede discutir con calma.

### Ritmo de una conversación editorial

Un informe no es el final. La autora responde, explica intenciones que no estaban en el texto, rechaza unas cosas y propone otras. Esa conversación es donde se hace la edición, y es precisamente lo que una respuesta generada no puede sostener en tu nombre. Si usas la herramienta para preparar la reunión, por ejemplo para anticipar preguntas, está bien; si lees en la reunión sus contestaciones, has dejado de editar.

Anota lo acordado con fecha: qué cambia, qué se mantiene y por qué, qué se revisará tras la nueva versión. Cuando llegue, compara con las decisiones y no con la lista de sugerencias original, que ya no es la referencia de nadie.

### El volumen de sugerencias

Una petición abierta puede devolver veinte propuestas. Ninguna autora puede atender veinte frentes a la vez, y la abundancia oculta cuál importa. Parte de la edición es decidir qué no decir todavía. Limita el informe a los dos o tres problemas que, resueltos, cambiarían el capítulo; guarda el resto para una segunda vuelta o déjalo caer. Muchos detalles desaparecen solos cuando se arregla lo principal.

La herramienta no tiene ese criterio de oportunidad. No sabe que la autora acaba de reescribir por cuarta vez, ni que el plazo permite un solo cambio grande, ni que cierta observación la paralizará. Tú sí, o puedes preguntarlo.

### Repetir la consulta con otra premisa

Para comprobar cuánto depende una opinión de cómo se pidió, invierte la premisa en una conversación nueva: «este capítulo se valora por su lentitud; ¿qué la sostiene y dónde se pierde?». Si ahora elogia las mismas páginas que antes mandaba cortar, no tienes dos lectores en desacuerdo: tienes una respuesta que sigue a la pregunta. Eso no anula las observaciones concretas que aparezcan en ambas, pero rebaja el valor de los juicios generales a lo que son, frases disponibles para cualquier postura.

### Cuándo no usarla

No conviene cuando el contrato lo impide, cuando el texto contiene datos sensibles, cuando todavía no has leído el capítulo con atención, cuando la autora está en un momento frágil y necesita saber que habla con una persona, o cuando lo que buscas es que alguien te quite la responsabilidad de una decisión difícil. En todos esos casos la herramienta no resuelve el problema que tienes.

### El encargo de edición y lo que autoriza

Antes de abrir el manuscrito conviene saber qué se encargó. Una edición de desarrollo, una lectura con informe y una preparación para producción autorizan cosas distintas. Si el encargo es un informe, no se reordena el archivo. Si hay un contrato que reserva a la autora la aprobación de cambios sustanciales, una propuesta se presenta como propuesta. Deja por escrito si usarás herramientas externas, con qué partes del texto y qué pasa con las salidas. Preguntarlo después, cuando el capítulo ya está en un servicio, no tiene arreglo.

El encargo también fija el plazo, y el plazo decide cuánta estructura se puede tocar. Con dos semanas para ir a imprenta, proponer que se invierta el orden de la segunda parte no es ayudar. Un buen informe distingue lo que conviene hacer ahora de lo que quedaría para una edición futura, y dice por qué. Las sugerencias generadas no hacen esa distinción por sí solas: presentan con igual urgencia un cambio de una hora y uno de tres meses.

### Lectores de prueba y herramienta: no son lo mismo

A veces se propone usar el asistente como lector beta: «reacciona como una lectora de treinta años que no conoce el campo». Puede servir para generar preguntas que no se te habían ocurrido, pero conviene no llamarlo lectura. No hay nadie que se haya aburrido, que haya dejado el libro en la página cuarenta ni que recuerde una escena al día siguiente. La respuesta describe cómo suele reaccionar un personaje así en los textos.

Un lector real hace cosas que la simulación no hace: abandona, se salta páginas sin decirlo, confunde a dos personajes, cuenta el libro a otra persona y lo cuenta mal. Ese relato equivocado es un dato precioso sobre lo que el texto transmite. Si tienes una sola hora de una persona, pídele que te cuente el capítulo de memoria antes de opinar. Anota lo que omite y lo que añade, y compáralo con tu propósito. La herramienta puede ayudarte después a ordenar las notas de varias lectoras, con su permiso y sin nombres, comprobando que no invente un consenso donde había opiniones opuestas.

### Qué guardar de una ronda de edición

Guarda la versión de partida, las sugerencias tal como llegaron, tu evaluación, la copia de prueba y el informe enviado. Con eso puedes reconstruir por qué el capítulo cambió. Si dentro de un año la autora pregunta de quién fue la idea de fundir dos bloques, podrás contestar con documentos. Y si la idea partió de una propuesta generada que tú transformaste, también constará, con la parte que fue tuya y la que fue de ella, sin atribuir a la herramienta una decisión que tomaron dos personas.

### Editar tu propio libro

Si eres tu propio editor, el riesgo cambia: no tienes a otra persona que frene. Deja reposar el capítulo, escribe el propósito, pide solo descripciones y preguntas, y busca al menos un lector humano para las decisiones grandes. La coincidencia entre tu duda y la sugerencia no es una confirmación independiente si fuiste tú quien la puso en la instrucción.

## Ejemplo guiado

### Caso 1: el capítulo de la maestra

El texto y las respuestas son ficticios. El comienzo del capítulo dice:

> «El camino tiene tres partes. La primera todavía es asfalto y en ella una sigue siendo de la ciudad. En la segunda, los perros. La tercera no la cuento: se camina».

**Paso 1: propósito.** Gonzalo escribe: hacer sentir la distancia, para que la carta del padre se entienda como rechazo del pueblo.

**Paso 2: descripción.** Numera doce bloques y pide qué ocurre y qué pregunta abre cada uno. La tabla muestra que los bloques dos a cinco describen el camino sin abrir preguntas nuevas. La coteja: en el bloque cuatro hay una mención al padre que la tabla omitió, un hombre que no saluda.

**Paso 3: evaluar las cuatro propuestas.**

| Propuesta | ¿Problema real? | ¿Arreglo bueno? | Decisión |
| --- | --- | --- | --- |
| Empezar por el conflicto | Sí, tarda en aparecer | No: el conflicto sin distancia pierde sentido | Rechazar arreglo |
| Resumir el camino | En parte: el bloque 3 repite al 2 | No entero | Fundir 2 y 3 |
| Carta al principio | Falso | Arreglo limpio | Rechazar |
| Unificar el tono | Falso: el humor del inicio es voz | No | Rechazar |

**Paso 4: probar en copia.** Funde dos bloques y adelanta la mención del hombre que no saluda al final del bloque dos. Lee de corrido: ahora hay una pregunta abierta desde la primera página, sin mover la carta.

Esa solución no estaba entre las propuestas. Salió de la omisión en la tabla: al cotejar, Gonzalo vio la mención que la descripción había saltado.

**Paso 5: informe.** Antes, el borrador que Gonzalo tenía era la lista de cuatro órdenes. Después:

> «La forma de presentar el camino en tres partes es de lo mejor del libro. Entre la segunda y la tercera página sentí que la distancia ya estaba dicha y esperaba a alguien. El hombre que no saluda aparece en la cuarta: ¿y si lo vemos antes? Los bloques dos y tres cuentan cosas cercanas; mira si quieres conservar ambos. No movería la carta: llega con todo su peso donde está».

**Paso 6: registro.** Gonzalo anota que usó un asistente para la tabla de movimientos, que la coteja omitía una mención y que las decisiones son suyas y de la autora.

### Caso 2: una objeción útil

Ficticio. En un ensayo sobre transporte, la editora pide «la objeción más fuerte al argumento de este capítulo». La respuesta señala que quien no puede pedalear queda fuera del modelo propuesto. La editora relee: es cierto que el capítulo no lo menciona. El aviso se adopta; la redacción de la respuesta a la objeción la escribe el autor, con sus fuentes.

### Caso 3: la reunión con la autora

Ficticio. La autora lee el informe y contesta que las tres partes del camino corresponden a tres años de su vida y que por eso no quiere fundir los bloques dos y tres. Gonzalo no sabía eso, y el texto tampoco lo decía. La decisión cambia: se conservan los dos bloques y se busca que la diferencia entre ellos se note, porque ahora ambos cuentan «un tramo con perros» desde ángulos parecidos.

La autora reescribe el tercero con el recuerdo del primer día de lluvia. El hombre que no saluda sube al final del segundo, como habían hablado. Gonzalo anota en el registro la razón de cada cosa y que la propuesta generada de resumir el camino quedó descartada por una información que solo ella tenía.

El desenlace ilustra el límite de cualquier sugerencia externa, humana o automática: se formula sobre lo que está en la página. A veces lo que falta por saber es justamente lo que decide, y solo aparece si se pregunta.

### Lo que Gonzalo se lleva del capítulo

Al cerrar el encargo, Gonzalo escribe para sí una nota breve. Pidió consejo antes de haber formulado el propósito, y por eso la primera respuesta le pareció razonable: no tenía con qué medirla. La tabla de movimientos le sirvió más que las recomendaciones, sobre todo al descubrir lo que había omitido. La mejor solución no venía en ninguna lista y la peor tentación fue reenviar la primera respuesta tal cual porque el plazo apretaba. Para el próximo capítulo decide leer primero, escribir las tres frases de propósito y pedir solo descripciones. Las propuestas, si las pide, las pedirá después de tener las suyas. Y preguntará a la autora por qué está ahí lo que parece sobrar antes de recomendar que desaparezca.

La nota no dice que la herramienta sea buena o mala para editar. Dice en qué orden le ayudó y en cuál le estorbó con este libro, que es una conclusión más modesta y más útil para la siguiente reunión. Guardada junto al registro, le permitirá comprobar si el siguiente capítulo confirma o desmiente lo aprendido.

## Práctica

### Taller: informe de edición de un capítulo

**Materiales.** Un capítulo propio o con permiso expreso, sin datos sensibles; copia de trabajo; herramienta generativa opcional; una persona lectora si es posible.

**Tiempo.** Unas tres horas, en dos sesiones.

1. **Lectura completa (30 min).** Sin herramienta. Anota dónde te perdiste o te aburriste.
2. **Propósito (10 min).** Tres frases.
3. **Descripción (30 min).** Tabla de movimientos, propia o generada y cotejada.
4. **Propuestas (20 min).** Pide tres caminos, uno sin recortes.
5. **Evaluación (40 min).** Para cada sugerencia: problema, arreglo, arrastre y decisión.
6. **Prueba en copia (30 min).** Aplica el cambio principal y lee de corrido.
7. **Informe (30 min).** Una o dos páginas en tus palabras.

**Entregables.** `informe-edicion.md`, la tabla `movimientos.csv` y la copia con el cambio de prueba.

### Variante en pareja

Si trabajas con otra persona, repartid los papeles. Una evalúa las sugerencias con el método del taller; la otra escribe su informe sin verlas. Luego poned ambos documentos uno al lado del otro y marcad tres cosas: los problemas que aparecen en los dos, los que solo vio la persona y los que solo señaló la herramienta. Para estos últimos, abrid las páginas juntas y decidid si son hallazgos. Anotad también el tiempo que tardó cada recorrido. Con un solo capítulo no se demuestra nada sobre herramientas ni sobre editores, pero suele verse con claridad qué clase de observación cuesta más encontrar en cada caso y cuál de los dos informes preferiría recibir la autora. Pregúntenselo, si es posible, sin decirle cuál es cuál hasta que haya respondido, y anoten sus razones tal como las diga.

## Ejercicios

### 1. Síntoma o receta

Reescribe como síntomas localizados: «falta gancho», «sobra descripción», «el personaje no convence», «el final es flojo».

**Criterio de aceptación:** cada reescritura nombra un lugar y un efecto en el lector. **Pista:** si no puedes señalar el lugar, todavía es una impresión.

### 2. Tres caminos

Para un problema real de un texto tuyo, escribe tres soluciones, una sin cortar.

**Criterio:** difieren en lo que conservan y cada una dice su coste. **Solución comentada:** si las tres cortan, pregúntate qué añadiría información o expectativa en lugar de quitar.

### 3. Inventario de arrastre

Elige un párrafo y muévelo en una copia. Enumera todo lo que se rompe.

**Criterio:** al menos tres dependencias o la explicación de por qué es independiente. **Pista:** pronombres, «ya», «todavía», «como dije» y saber quién conoce qué.

### 4. Consejo de talla única

Reúne cinco consejos generados sobre dos textos muy distintos y marca los intercambiables.

**Criterio:** explicas qué habría que añadir para que cada consejo fuera específico. **Pista:** una cita del texto es el mínimo.

### 5. El informe sin máquina

Escribe el informe de una página sin ninguna herramienta y compáralo con el anterior.

**Criterio:** dices qué viste solo en cada caso. **Solución comentada:** no hay resultado esperado; la comparación honrada puede favorecer a cualquiera de los dos.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Reenviar la respuesta como informe | Prisa y buen aspecto | Escribir el informe con propias palabras y citas |
| Cortar lo que no es acontecimiento | Pensar en resumen | Anotar qué hace cada pasaje antes de cortar |
| Aceptar el orden propuesto sin leerlo | El esquema parece lógico | Probar en copia y leer de corrido |
| Rechazar todo por una mala solución | Se mezcla aviso y arreglo | Evaluar por separado |
| Ofrecer párrafos generados como modelo | Querer ayudar | Describir el efecto y dejar la frase a la autora |
| Instrucción que dicta la respuesta | Buscar confirmación | Pedir primero sin premisas |
| Enviar texto con terceros identificables | No pensar en ellos | Pedir permiso, anonimizar o no usar |

El error más grave es el primero. No es solo un fallo de calidad: es presentar como juicio propio algo que no se juzgó. La autora reorganiza su libro confiando en una lectura que no ocurrió.

El segundo en daño es el recorte por resumen, porque lo perdido no deja hueco visible. El capítulo queda más ágil y más pobre, y la diferencia se nota cuando ya no está la versión anterior.

### Comprobar la decisión con distancia

Antes de enviar el informe, espera al menos un día y vuelve al capítulo sin mirar ni el informe ni las sugerencias. Lee como si lo vieras por primera vez y anota dónde te detienes. Luego compara esas notas con lo que ibas a proponer. Los problemas que reaparecen solos merecen estar arriba. Los que ya no encuentras probablemente dependían de haber leído la sugerencia, y conviene formularlos como duda o retirarlos. Es una comprobación barata contra el anclaje, y suele acortar el informe.

## Autoevaluación

**1. ¿Por qué separar problema y solución?**

<details><summary>Respuesta</summary>

Porque un aviso puede ser certero y su remedio dañino. Evaluarlos juntos lleva a aceptar malos cambios o a perder buenas observaciones.

</details>

**2. ¿Qué escribir antes de pedir opinión sobre un capítulo?**

<details><summary>Respuesta</summary>

Su función en el libro, el efecto buscado y el lector.

</details>

**3. ¿Por qué una descripción puede ser más útil que un consejo?**

<details><summary>Respuesta</summary>

Porque es comprobable línea a línea y deja el juicio a quien edita.

</details>

**4. ¿Qué pierde un resumen al juzgar si algo sobra?**

<details><summary>Respuesta</summary>

Lo que no es acontecimiento: voz, ambiente, espera, preparación de un efecto posterior.

</details>

**5. ¿Cómo reconocer un consejo genérico?**

<details><summary>Respuesta</summary>

Podría darse a cualquier libro y no se apoya en frases de este.

</details>

**6. ¿Qué comprobar antes de mover un pasaje?**

<details><summary>Respuesta</summary>

Sus dependencias: información previa que usa, pasajes posteriores que presuponen el orden, referencias temporales y quién sabe qué.

</details>

**7. ¿Coinciden tu duda y la sugerencia: es confirmación?**

<details><summary>Respuesta</summary>

No si la duda iba en la instrucción. Hace falta una mirada independiente.

</details>

**8. Nombra dos situaciones en que no usar la herramienta.**

<details><summary>Respuesta</summary>

Contrato que lo impide, datos sensibles, falta de lectura propia o una autora que necesita diálogo personal.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Edición de desarrollo | developmental editing | Intervención sobre propósito, estructura y contenido de una obra. |
| Informe de edición | editorial letter | Documento que expone fortalezas, problemas y caminos posibles. |
| Diagnóstico | diagnosis | Descripción localizada de un problema y su efecto. |
| Ritmo | pacing | Relación entre extensión del texto y avance de acontecimientos o ideas. |
| Voz | voice | Rasgos que hacen reconocible quién habla o escribe. |
| Dependencia | dependency | Información que un pasaje necesita de otro. |
| Homogeneización | homogenization | Acercamiento de textos distintos a unas mismas soluciones. |
| Tabla de movimientos | beat sheet | Lista de lo que ocurre y cambia en cada bloque. |

## Evidencia y criterio de aceptación

El artefacto es `informe-edicion.md`: el informe de edición de un capítulo, con sugerencias de IA evaluadas y decisión final justificada.

Lista de verificación:

- El propósito del capítulo está escrito.
- Las sugerencias se copian y se separa problema de arreglo.
- Cada decisión se apoya en frases del texto.
- El cambio principal se probó en una copia.
- El informe está en palabras de quien edita.
- Consta qué herramienta se usó, para qué y con qué permiso.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Evaluación | Se acepta o rechaza en bloque | Cada sugerencia con razón | Analiza arrastre y alternativas propias |
| Informe | Lista de órdenes | Problemas localizados | Protege fortalezas y abre preguntas |
| Responsabilidad | No se sabe quién decidió | Consta | Incluye lo que decidió la autora y por qué |

## Límites

No hay norma que certifique una buena decisión de estructura. Este método ordena el juicio y no lo produce: quien no ha leído mucho en un género tendrá dificultades para saber si una convención pesa.

Las herramientas varían en la cantidad de texto que manejan y en cuánto complacen; lo observado hoy puede cambiar. Las tradiciones narrativas y ensayísticas son diversas, y un criterio aprendido en una no se traslada sin más a otra.

En accesibilidad, para una persona editora con dificultades de lectura prolongada, una tabla de movimientos o una lectura en voz alta pueden ser apoyos valiosos; el juicio sigue siendo suyo. En derechos y privacidad, rigen el contrato y la ley aplicable, y esto no es asesoría legal.

### ¿Puedo pedir que imite a un editor famoso?

No conviene. No sabes qué diría esa persona y atribuirle opiniones engaña. Describe los criterios que quieres aplicar.

### ¿Y si la autora pide la opinión de la máquina?

Puede tenerla, con sus permisos. Ayúdala a leerla con este método, separando avisos de recetas.

## Fuentes

- Scott Norton, *Developmental Editing: A Handbook for Freelancers, Authors, and Publishers*. Qué respalda: la edición de desarrollo como trabajo sobre propósito y estructura (sugerida, no consultada en esta versión).
- Peter Ginna (ed.), *What Editors Do*. Qué respalda: la función y la relación del editor con el autor (sugerida, no consultada en esta versión).
- Susan Bell, *The Artful Edit*. Qué respalda: la lectura atenta y la distancia como método de edición (sugerida, no consultada en esta versión).
- UNESCO, Recomendación sobre la ética de la inteligencia artificial, 2021. Qué respalda: la supervisión y la responsabilidad humanas (oficial, consultada el 2026-12-26).
- NIST, página oficial del *AI Risk Management Framework*. Qué respalda: valorar riesgos en el contexto de uso (oficial, consultada el 2026-12-26).

## Conexiones y siguiente paso

El oficio de base está en Corrección y edición profesional y en Construcción integral de un libro. El mapa de Análisis semántico con IA alimenta el diagnóstico, y Humano vs IA vs humano+IA enseña a comparar resultados con criterios previos.

El siguiente paso es Alucinaciones y fact-checking. Si en esta clase el riesgo era aceptar un juicio sin razones, en la siguiente es aceptar un dato sin origen, y verás un procedimiento para cazarlos antes de que lleguen a la imprenta.

---

<div align="center">

**[← Clase 32.07](../../32/07/README.md) · [📘 Bloque 32](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 32.09 →](../../32/09/README.md)**

[⏮ Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [Bloque 33 ⏭](../../../partes/33-investigacion-y-documentacion.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
