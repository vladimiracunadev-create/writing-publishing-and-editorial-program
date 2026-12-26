<div align="center">

# 📗 Clase 32.22 — Detección de texto generado: límites

**Bloque 32 · IA aplicada al ecosistema editorial · clase 22 de 26**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 32.21](../../32/21/README.md) · [📘 Bloque 32](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 32.23 →](../../32/23/README.md)**

[⏮ Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [Bloque 33 ⏭](../../../partes/33-investigacion-y-documentacion.md)

</div>

---

**Roles que más usan esta parte:** [Especialista en IA editorial](../../../roles/especialista-ia-editorial.md)

## Antes de empezar

En Auditoría de obra asistida descartaste adivinar por el estilo quién escribió cada frase. Aquí verás por qué. Traes de Humano vs IA vs humano+IA dos medidas, cobertura y precisión, que ahora se llaman de otra manera y deciden sobre personas. Y de Datos de entrenamiento y licencias traes una incertidumbre conocida: casi nunca sabes con certeza qué hay detrás de un texto.

El caso conductor es inventado. La editorial de Lucía Ferrer convoca un premio de relato. Las bases piden obra propia y prohíben presentar textos generados por inteligencia artificial. Llega un relato de Ana Muñoz, que escribe en español aunque no es su primera lengua. Alguien del jurado lo pega en un detector en línea, que responde con una cifra muy alta y la etiqueta «probablemente generado». Se propone descalificarla sin más.

La clase va a detener esa decisión el tiempo suficiente para mirarla. Vas a producir un archivo llamado `prueba-detector.md`: una prueba de un detector con textos humanos, generados y mixtos, con sus tasas de error calculadas y una conclusión sobre qué uso, si alguno, permite. Si no puedes o no quieres usar un detector, harás el ejercicio con los resultados de ejemplo que se ofrecen.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar en qué señales se basa un detector y por qué no identifican la autoría.
2. Distinguir falsos positivos y falsos negativos y calcular sus tasas.
3. Razonar cómo la proporción real de textos generados cambia el significado de una alarma.
4. Reconocer a qué personas puede perjudicar más un detector.
5. Diferenciar detección por estilo, marcas de agua, credenciales de procedencia y registro de proceso.
6. Diseñar un procedimiento justo ante una sospecha, con derecho de réplica.

## Por qué importa

Una puntuación con dos decimales parece una medición, como un termómetro. No lo es. Es la estimación de un sistema que no vio cómo se escribió el texto. Cuando esa estimación se usa para rechazar un original, suspender a un estudiante, no pagar a una colaboradora o descalificar a una concursante, el error recae entero sobre una persona que tiene muy difícil demostrar lo contrario.

El daño no es solo individual. Quien sabe que puede ser acusado por escribir de forma sencilla empieza a escribir para el detector. Y quien quiere engañarlo puede lograrlo con cambios relativamente simples. Se castiga a los descuidados y a los inocentes, y pasan los que se lo proponen.

La editorial sigue teniendo problemas reales: originales escritos sin trabajo, datos inventados, reglas de un premio. Hay maneras mejores de ocuparse de ellos.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Señales estadísticas | Se estima lo previsible que es el texto | No dicen quién lo escribió |
| Falso positivo | Texto humano marcado como generado | Acusa a quien no hizo nada |
| Falso negativo | Texto generado que pasa | Da falsa tranquilidad |
| Proporción de partida | Cuántos textos generados hay de verdad | Cambia cuánto vale una alarma |
| Marcas y credenciales | Señales puestas al crear | Solo informan cuando existen |
| Registro de proceso | Historia documentada | Es la mejor evidencia disponible |

## La idea, paso a paso

### Qué intenta hacer un detector

Un **detector de texto generado** recibe un texto y devuelve una puntuación o una etiqueta sobre la probabilidad de que lo haya producido un modelo. No compara con un registro de lo que las herramientas han escrito, ni ve tu pantalla. Solo tiene las palabras.

Los métodos varían y los productos no siempre explican el suyo. Algunos miden lo **previsible** que resulta cada palabra para un modelo de lenguaje: los textos generados tienden a elegir continuaciones probables. Otros miden la **variación** entre frases, en longitud y complejidad. Otros son clasificadores entrenados con ejemplos humanos y generados, que aprenden diferencias sin formularlas.

En todos los casos hay un supuesto: que lo humano y lo generado se distinguen por rasgos estables del texto. Ese supuesto es débil. Una persona puede escribir de forma muy previsible: un informe, una receta, una solicitud formal, un texto en una lengua que domina a medias. Un modelo puede ser llevado a escribir de forma irregular. Y entre ambos hay un continuo: textos humanos corregidos por una herramienta, generados y reescritos, traducidos.

Además, los modelos cambian. Un detector entrenado con la salida de unos puede rendir peor con la de otros posteriores.

### Lo que dijo quien fabricó uno

Un ejemplo documentado ayuda a calibrar. En 2023, OpenAI publicó un clasificador para señalar texto escrito por IA y dio sus cifras sobre una evaluación en inglés: identificaba como probablemente generado solo el 26 % de los textos generados y marcaba erróneamente el 9 % de los escritos por personas. La empresa lo retiró el 20 de julio de ese año por su baja precisión.

No deduzcas de ahí las cifras de otro producto ni de hoy. Deduce dos cosas: que la tarea es difícil incluso para quien fabrica modelos, y que cualquier detector debe presentar sus tasas de error, con qué textos se midieron y en qué lengua. Si no las da, no sabes qué estás usando. Si las da solo sobre inglés, no sabes qué hace con tu relato en español.

### Puntuación, umbral y etiqueta

Lo que ves en pantalla suele ser el resultado de dos pasos. Primero el sistema calcula una **puntuación** continua. Después aplica un **umbral**, un punto de corte que alguien eligió, para convertirla en una etiqueta como «probablemente generado». Mover ese corte cambia cuántas personas quedan marcadas sin que el modelo haya cambiado en nada.

Un umbral bajo atrapa más textos generados y señala a más personas inocentes. Uno alto hace lo contrario. No hay un valor «correcto» que salga de la técnica: elegirlo es decidir cuánto de cada error se está dispuesto a aceptar, y quién carga con él. Si usas un producto, probablemente esa decisión la tomó otro, con otros textos y otras prioridades.

Fíjate también en las etiquetas intermedias. «Mixto», «posiblemente», «incierto» o colores que van del verde al rojo invitan a interpretar grados que quizá no estén calibrados. Que un texto reciba 70 y otro 40 no garantiza que el primero tenga más intervención automática que el segundo. Antes de leer los números como una escala, pregunta qué demostró el proveedor sobre ellos.

Los textos muy cortos son un caso aparte. Con pocas frases hay poca señal, y una puntuación sobre un párrafo, un poema breve o un correo dice todavía menos que sobre un capítulo. Tampoco sirve trocear un libro y contar fragmentos marcados: cada fragmento arrastra su propio riesgo de error, y al examinar muchos es casi seguro que alguno saltará aunque todo sea de una persona. Con una tasa de falsos positivos del 5 % y errores que fueran independientes entre sí, al revisar veinte fragmentos humanos esperarías en promedio uno marcado.

### Las cuatro respuestas posibles

![Matriz de cuatro cuadrantes que cruza el origen real de un texto, humano o generado, con lo que dice el detector, para nombrar aciertos, falsos positivos y falsos negativos](../../../assets/diagramas/clases/32-22-1.svg)

La matriz nombra los cuatro resultados. Sostiene que hay dos aciertos y dos errores distintos, y que bajar uno de los errores suele subir el otro: un detector muy estricto marca más textos generados y también más humanos. El cuadro deja de servir con los textos mixtos, que no tienen un único origen real y por eso no caben en ninguna casilla.

La **tasa de falsos positivos** es la proporción de textos humanos que el detector marca: humanos marcados divididos entre humanos examinados. La **tasa de falsos negativos** es la proporción de textos generados que deja pasar. Una sola cifra de «precisión del 98 %» mezcla ambas y puede esconder justo la que te importa.

### El problema de la proporción de partida

Aquí está la idea menos intuitiva y más importante de la clase. Cuánto significa una alarma depende de cuántos textos generados hay realmente entre los que examinas.

Supón, con cifras inventadas y generosas, un detector que marca el 90 % de los generados y se equivoca con el 5 % de los humanos. Llegan 200 relatos a un premio y 10 son generados. El detector marcará 9 de esos 10. De los 190 humanos, marcará el 5 %, es decir, unos 9 o 10. Tendrás unas 19 alarmas, y aproximadamente la mitad señalarán a personas que escribieron su relato.

Con un detector que en la publicidad suena excelente, ante una alarma concreta la probabilidad de que sea correcta ronda la de una moneda. Y no sabes cuál es cuál. Si los generados fueran solo 2 de 200, la mayoría de las alarmas serían falsas. Como nunca conoces la proporción verdadera, no puedes traducir la cifra del detector a una probabilidad sobre esa persona.

Cuando el aparato dice «92 % generado», tampoco significa que haya un 92 % de probabilidad de que lo sea, ni que el 92 % del texto lo sea, salvo que el proveedor defina y demuestre qué significa su número.

### A quién perjudica más

Un estudio de Weixin Liang y otras personas, difundido en 2023 con el título *GPT detectors are biased against non-native English writers*, encontró que detectores muy usados entonces marcaban con frecuencia como generados textos escritos por personas para quienes el inglés no era la primera lengua, mientras identificaban bien los de hablantes nativos. Observó además que instrucciones sencillas permitían reducir ese sesgo y también eludir la detección.

El estudio es sobre inglés, sobre ciertos detectores y en una fecha. No prueba que ocurra igual en español ni hoy. Sí muestra un mecanismo plausible: si el detector penaliza el vocabulario limitado y las estructuras regulares, penalizará a quien escribe así por razones muy humanas. Eso puede incluir a quien aprende una lengua, a quien sigue plantillas, a quien tiene una forma de escribir muy ordenada o usa apoyos de accesibilidad.

Ese es el riesgo en el caso de Ana: su relato, de frases cortas y claras, puede parecerse a lo previsible precisamente por el cuidado con que escribe en su segunda lengua.

### Falsos negativos y la tentación de eludir

Un texto generado puede pasar si se reescribe en parte, se traduce, se pide en otro registro o se mezcla con texto propio. No hace falta un conocimiento especial. Por eso un resultado negativo no certifica nada: «el detector no marcó el original» no autoriza a escribir en un contrato que es obra humana.

La combinación es perversa para una política editorial basada en detectores: sanciona sin seguridad y absuelve sin seguridad.

### Marcas de agua y credenciales de procedencia

Hay otras técnicas que no adivinan por el estilo.

Una **marca de agua** es una señal introducida al generar, por ejemplo un patrón en la elección de palabras o en los píxeles, que puede buscarse después. Solo funciona si la herramienta la puso y si quien busca puede leerla. No dice nada sobre textos de otras herramientas, y las transformaciones pueden debilitarla.

Una **credencial de procedencia** es información firmada sobre la historia de un archivo. La especificación C2PA define una forma de registrar cuándo y cómo se creó o editó un contenido digital, con qué herramientas, incluida la IA, de modo que las alteraciones se detecten. Su propia documentación advierte que la procedencia no puede decir por sí sola si el contenido es verdadero o exacto, que la confianza depende de quién firma y que el registro puede faltar o perderse. Se usa sobre todo en imagen, audio y vídeo; en un texto pegado en un correo no suele quedar nada.

![Comparación entre detectores estadísticos, marcas o credenciales de procedencia y registro del proceso, con lo que demuestra cada uno](../../../assets/diagramas/clases/32-22-3.svg)

La comparación pone juntas las tres vías. Sostiene que solo el detector intenta inferir a partir del texto desnudo y que las otras dos dependen de algo hecho en el momento de crear. No vale concluir que la ausencia de marca o de credencial indique origen humano, ni tampoco artificial: indica que no hay señal.

Las obligaciones legales de marcado y transparencia existen o se preparan en algunos lugares, como la Unión Europea, con calendarios que conviene verificar. No las confundas con la capacidad de detectar cualquier texto.

### Los textos mezclados, que son la mayoría

La pregunta «¿humano o generado?» supone dos cajas. El trabajo real produce gradaciones. Alguien escribe un párrafo y pide que le corrijan la puntuación. Otra persona dicta sus ideas y pide que las ordenen. Una tercera genera un borrador y lo reescribe frase por frase hasta que apenas queda nada. Una cuarta escribe todo y sustituye dos párrafos flojos por texto generado.

Para un detector, estos casos se confunden: el primero puede salir marcado porque la corrección regularizó el estilo y el cuarto puede pasar porque lo mayoritario pesa más. Para una persona que aplica unas reglas, en cambio, son muy distintos, y lo que los distingue es qué se hizo, no cómo suena el resultado. El primero es asistencia sobre un texto propio; el cuarto introduce contenido generado, aunque sea poco.

De aquí sale un consejo para redactar reglas. Define lo prohibido por acciones: «no se admiten pasajes redactados por una herramienta generativa», «sí se admite la corrección ortográfica y gramatical». Una regla basada en acciones se puede explicar, se puede declarar y se puede discutir. Una regla basada en porcentajes de detector no se puede cumplir a sabiendas, porque nadie que escribe puede prever qué número le asignarán.

### La intuición humana también falla

Antes de culpar solo a las máquinas, recuerda que las personas tampoco reconocen con fiabilidad el origen por el estilo, aunque se sientan seguras. «Demasiado correcto», «usa muchos guiones», «ordena en tríos», «no tiene alma»: son rasgos que también tienen muchísimos textos humanos, sobre todo los de oficio. Una lista de supuestas señales que circula por las redes es un detector sin tasas de error.

El riesgo mayor es el **sesgo de confirmación**: una vez que alguien sospecha, cada rasgo se lee como prueba. Por eso el procedimiento importa más que el olfato.

### Qué hacer ante una sospecha

![Secuencia de cinco pasos para actuar ante la sospecha de texto generado sin usar un detector como prueba: separar el problema, hablar, pedir proceso, comprobar el texto y decidir](../../../assets/diagramas/clases/32-22-2.svg)

El recorrido empieza por nombrar el problema que de verdad te preocupa. Sostiene que muchos de ellos se resuelven sin saber el origen: una cita inexistente es inaceptable la escriba quien la escriba. No sirve cuando las bases prohíben el uso mismo y no hay ningún defecto visible; entonces solo quedan la conversación y la evidencia de proceso, y puede que no se llegue a saber.

Comprueba el texto: referencias, hechos, coherencia con lo que la persona dice haber vivido o investigado. Conversa sin acusar: cómo surgió, qué cambió entre versiones, por qué ese final. Pide evidencia: borradores, notas, historial del documento, fechas. Entiende que la falta de borradores no demuestra nada; hay quien escribe de una vez o no guarda.

Si tras todo ello no puedes establecer un incumplimiento, no lo hay a efectos de sancionar. Aceptar que a veces quedará una duda es parte de un procedimiento justo.

### Reglas publicadas antes

El momento de decidir cómo se tratan las sospechas es antes de la primera. Las bases de un premio o las condiciones de envío pueden decir: qué usos se prohíben, con ejemplos, y cuáles se permiten, como corregir ortografía; que se pedirá una declaración; que la editorial podrá solicitar evidencia de proceso, y conviene guardarla; que ninguna decisión se basará únicamente en un detector; quién decide, cómo se responde y cómo se protege la información.

Una regla como «prohibido usar IA» sin más no dice si un corrector cuenta. Quien la lea honradamente no sabrá si cumple.

### Lo que dice un anuncio y lo que necesitas saber

La publicidad de estos productos suele ofrecer una cifra de acierto muy alta. Ante ella, haz las mismas preguntas que harías a cualquier afirmación. ¿Acierto de qué: en detectar lo generado, en no acusar a lo humano o el promedio de ambos? ¿Medido sobre qué textos, en qué lengua, de qué extensión y de qué género? ¿Con textos generados por qué modelos y de qué fecha? ¿Incluye textos editados o mezclados? ¿Quién hizo la evaluación y puede alguien ajeno repetirla?

Una cifra sin esas respuestas no permite saber qué pasará con tus originales. Una evaluación seria las ofrece y además admite dónde falla. Anota las respuestas, con fecha, junto a la decisión de usar o no el producto, para que quien venga después sepa en qué se basó.

Desconfía también de la concordancia entre varios detectores. Que tres coincidan parece una confirmación, pero si se apoyan en señales parecidas pueden equivocarse juntos en el mismo texto, sobre todo si ese texto tiene el rasgo que los tres penalizan.

Piensa también en lo que ocurre dentro de la organización cuando existe una puntuación. Una vez vista, cuesta olvidarla: el jurado leerá el relato buscando rasgos que la confirmen y un buen final le parecerá demasiado redondo. Si alguien ya la consultó, procura que quienes valoran la obra no la conozcan, separa la valoración literaria de la comprobación de las bases y hazlas con personas distintas cuando sea posible. Deja constancia de que la señal existió y de por qué no se tomó como prueba.

Anota por último quién puede ver esa señal y cuánto tiempo se conserva. Una puntuación guardada junto al nombre de alguien puede reaparecer años después, sin su contexto, cuando esa persona vuelva a enviar un trabajo. Si no sirvió como prueba, no hay razón para que acompañe su ficha.

### Privacidad y derechos al usar un detector

Pegar un relato en un servicio en línea es entregarlo a un tercero. Se aplica todo lo visto: permiso, condiciones, conservación, datos personales. Un original presentado a un premio es inédito y suele llevar datos. Si las bases no avisaron de que se enviaría a un servicio externo, probablemente no debió enviarse. Revisa esto antes de preguntarte siquiera qué dijo el aparato.

### Cuando quien está acusado eres tú

Puede pasarte al otro lado: entregas un manuscrito y te dicen que un detector lo marcó. Mantén la calma y pide por escrito qué se afirma, qué herramienta se usó, sobre qué texto, con qué resultado y qué regla se considera incumplida. Pregunta quién decide y cómo se responde.

Reúne tu historia: versiones con fecha, notas, esquemas, correos en que comentaste el texto, fotografías de cuadernos, referencias consultadas. Muchos editores de texto guardan historial de cambios. No fabriques borradores después; si no los tienes, dilo, y ofrece explicar el proceso o conversar sobre las decisiones del texto. Señala, con cortesía, que una puntuación no es una prueba y aporta las cifras publicadas sobre errores, sin exagerarlas.

Si usaste alguna herramienta, cuenta exactamente cuál y para qué. Ocultar un uso menor y que se descubra después daña más tu posición que haberlo dicho. Y para la próxima vez, conserva por costumbre tus versiones: no porque debas demostrar inocencia, sino porque es barato y te protege.

### Qué hace una editorial en lugar de detectar

Sustituir el detector no es renunciar a todo control. Combina medidas que actúan antes: bases o condiciones claras, una declaración de uso al enviar, comprobación de referencias y hechos en los originales que se van a publicar, una conversación sobre el libro durante la edición y contratos que repartan responsabilidades. Ninguna detecta todo. Juntas reducen los problemas que de verdad llegan al lector y no dependen de acertar el origen de cada frase.

La declaración honrada funciona mejor si decir la verdad no tiene un castigo desproporcionado. Si admitir que se pidió ayuda para ordenar un índice implica el rechazo automático, la mayoría callará, y habrás creado justo el problema que querías evitar.

### Probar un detector

Si aun así quieres saber qué hace uno, pruébalo como cualquier instrumento. Reúne textos de origen conocido con certeza: humanos anteriores a la disponibilidad de estas herramientas o escritos con historial completo; generados por ti; y mixtos. Incluye tus géneros, tu lengua y personas que escriben en segunda lengua, con permiso. Calcula las dos tasas por grupo y repite algunos textos para ver si la puntuación cambia.

El resultado vale para esa versión y esa fecha. Aunque salga bien en veinte textos, no habrás demostrado que no falle en el siguiente: con veinte muestras sin error, la tasa real podría seguir siendo apreciable.

## Ejemplo guiado

Caso ficticio; las puntuaciones son inventadas.

**Antes.** Mensaje preparado para Ana: «Su relato ha sido descalificado al haberse detectado que fue generado por inteligencia artificial».

Afirma como hecho algo que nadie sabe, se apoya en un único número y no permite responder.

**Después.** Lucía detiene el envío. Primero revisa las bases: prohíben «textos generados», no hablan de correctores ni de detectores. Luego descubre que el relato se pegó en un servicio gratuito sin aviso a la autora; lo anota como fallo propio.

Para calibrar, con textos que tienen permiso de usar, prueban el mismo detector:

| Grupo (ficticio) | Textos | Marcados | Tasa de error |
| --- | --- | --- | --- |
| Humanos, lengua materna | 10 | 1 | 10 % de falsos positivos |
| Humanos, segunda lengua | 10 | 4 | 40 % de falsos positivos |
| Generados sin editar | 10 | 8 | 20 % de falsos negativos |
| Generados y reescritos | 10 | 3 | 70 % sin marcar |

Con diez textos por grupo las cifras son muy inseguras, y aun así muestran que no puede usarse para decidir.

El jurado lee el relato. No tiene referencias inventadas ni incoherencias. Lucía escribe a Ana: «Queremos preguntarle por el proceso de su relato, como podríamos hacer con cualquiera. ¿Cómo surgió? Si conserva borradores o notas y quiere compartirlos, nos ayudaría; no es obligatorio tenerlos». Le explica que una herramienta automática dio una señal que no consideran prueba, y le pide disculpas por haber enviado el texto sin avisar.

Ana comparte fotografías de páginas de cuaderno con tachaduras, tres versiones fechadas en su documento y cuenta que consultó el diccionario para casi cada verbo. El jurado mantiene el relato en concurso. Cambian las bases para la siguiente edición.

Fíjate en que el desenlace no «demuestra» con certeza absoluta que Ana no usó nada. Demuestra que no hay base para afirmar que incumplió, que es lo que se necesitaba decidir. Y si no hubiera tenido cuadernos, la conclusión debería haber sido la misma.

### Segundo caso: la colaboradora y la factura

Daniel Ruiz coordina, en este ejemplo inventado, una web de reseñas de la editorial. Una colaboradora entrega cuatro textos. Un compañero pasa uno por un detector, obtiene una cifra alta y propone no pagar.

Daniel separa los problemas. El encargo pedía reseñas basadas en la lectura del libro. Eso se puede comprobar sin detector: ¿lo que dice corresponde al libro?, ¿cita escenas que existen?, ¿atribuye al autor algo que no escribió? En tres reseñas no encuentra nada. En la cuarta, la reseña describe un capítulo final que el libro no tiene.

Ese es un incumplimiento demostrable, venga de donde venga. Daniel escribe a la colaboradora señalando el párrafo y preguntando cómo se hizo. Ella reconoce que no terminó el libro y completó con una herramienta. Se rehace o no se publica, y se aplica lo que el encargo decía sobre pago. Las otras tres se pagan.

Si la cuarta reseña hubiera sido exacta, la puntuación por sí sola no habría justificado retener nada. Daniel añade al encargo dos frases: la reseña presupone la lectura completa y cualquier uso de herramientas generativas debe indicarse al entregar.

## Práctica

**Materiales.** Al menos doce textos breves de origen seguro, propios o cedidos con permiso: cuatro humanos, cuatro generados, cuatro mixtos. Un detector cuyas condiciones hayas leído. Sin detector, usa la tabla del ejemplo y amplíala con supuestos declarados.

**Paso 1 (15 minutos).** En `plan.md`, escribe qué quieres saber, qué decisión podría depender y qué textos usarás. Anota permisos.

**Paso 2 (25 minutos).** Lee la documentación del detector: qué dice medir, en qué lenguas, con qué tasas, qué hace con el texto.

**Paso 3 (30 minutos).** Prepara los textos y guarda la clave de origen.

**Paso 4 (30 minutos).** Pásalos, anota puntuación y etiqueta, repite tres textos otro día.

**Paso 5 (20 minutos).** Calcula las dos tasas por grupo y rehaz el ejemplo de la proporción de partida con tus cifras para dos escenarios.

**Paso 6 (30 minutos).** Redacta `prueba-detector.md` con resultados, límites y conclusión, y un borrador de cláusula para bases o condiciones de envío.

**Entregables:** `plan.md` y `prueba-detector.md`.

## Ejercicios

**1. Nombra el error.** Un artículo escrito a mano sale «generado»; un texto de máquina retocado sale «humano».
*Criterio de aceptación:* falso positivo y falso negativo, con la consecuencia de cada uno.

**2. Calcula.** De 100 textos, 20 son generados. El detector marca 16 de ellos y 8 de los humanos. ¿Qué proporción de alarmas es correcta?
*Criterio de aceptación:* muestra la operación. *Solución comentada:* 16 de 24 alarmas, dos de cada tres; la tasa de falsos positivos es 8/80, un 10 %, y la de falsos negativos 4/20, un 20 %.

**3. Cambia la proporción.** Con las mismas tasas, solo 5 de 100 son generados.
*Criterio de aceptación:* 4 aciertos frente a unas 9 o 10 falsas alarmas. *Pista:* 80 % de 5 y 10 % de 95.

**4. Reescribe la regla.** «Se prohíbe la IA. Usaremos detectores.»
*Criterio de aceptación:* define usos, informa de la evidencia que puede pedirse, excluye la decisión automática y prevé réplica.

**5. La conversación.** Escribe tres preguntas a un autor que no presupongan culpa.
*Criterio de aceptación:* abiertas, sobre el proceso, respondibles también por quien no guardó borradores.

**6. Problema real.** En un original sospechoso hay dos estudios que no existen. ¿Qué haces?
*Criterio de aceptación:* actúa sobre las referencias con independencia del origen.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Se cita la puntuación como prueba | Se toma una estimación por medición | Tratarla, como mucho, como motivo para mirar |
| «No lo marcó, es humano» | Se olvidan los falsos negativos | No certificar origen por un detector |
| Se publica una sola tasa de acierto | Mezcla dos errores | Pedir falsos positivos y negativos por separado |
| Se castiga la escritura sencilla | El estilo previsible se lee como artificial | No decidir por estilo |
| Original enviado sin aviso | No se pensó como entrega a terceros | Aplicar privacidad y permisos |
| Exigir borradores como prueba de inocencia | Se invierte la carga | Ofrecer aportarlos, sin penalizar su falta |

El más grave es el primero, sobre todo cuando quien recibe la acusación tiene poco poder para discutirla. Si tu organización ya usa detectores, el cambio mínimo y urgente es que ninguna decisión pueda tomarse solo con ellos.

## Autoevaluación

**1. ¿Qué tiene un detector delante cuando evalúa?**

<details><summary>Respuesta</summary>

Solo el texto. No ve el proceso ni compara con un registro de lo generado.

</details>

**2. ¿Qué cifras publicó OpenAI de su clasificador y qué pasó con él?**

<details><summary>Respuesta</summary>

Detectaba el 26 % del texto generado y marcaba el 9 % del humano, en su evaluación en inglés; lo retiró en julio de 2023 por baja precisión.

</details>

**3. ¿Por qué importa la proporción de partida?**

<details><summary>Respuesta</summary>

Porque cuando hay pocos textos generados, las falsas alarmas pueden igualar o superar a los aciertos aunque el detector parezca bueno.

</details>

**4. ¿Quién puede salir más perjudicado?**

<details><summary>Respuesta</summary>

Quienes escriben de forma previsible, por ejemplo en una segunda lengua, según observó un estudio sobre detectores en inglés.

</details>

**5. ¿Qué no demuestra una credencial de procedencia?**

<details><summary>Respuesta</summary>

Que el contenido sea verdadero. Y su ausencia no indica ningún origen.

</details>

**6. ¿Qué evidencia es mejor que una puntuación?**

<details><summary>Respuesta</summary>

El registro del proceso: borradores, notas, historial, fuentes y decisiones con fecha.

</details>

**7. ¿Qué debe decir una regla justa sobre detectores?**

<details><summary>Respuesta</summary>

Que ninguna decisión se basará solo en ellos, qué usos se prohíben, qué se puede pedir y cómo responder.

</details>

**8. Una alarma y ningún defecto ni evidencia. ¿Conclusión?**

<details><summary>Respuesta</summary>

No hay base para afirmar un incumplimiento. Puede quedar duda, y no se sanciona por ella.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Detector | AI text detector | Sistema que estima si un texto fue generado |
| Falso positivo | false positive | Texto humano marcado como generado |
| Falso negativo | false negative | Texto generado no marcado |
| Proporción de partida | base rate | Frecuencia real de lo que se busca |
| Previsibilidad | predictability | Lo esperable de cada palabra según un modelo |
| Marca de agua | watermark | Señal introducida al generar |
| Credencial de procedencia | content credential | Historia firmada de un archivo |
| Sesgo de confirmación | confirmation bias | Leer todo como apoyo de lo que ya se cree |
| Evidencia de proceso | process evidence | Rastros de cómo se hizo una obra |
| Réplica | right of reply | Posibilidad de responder antes de decidir |

## Evidencia y criterio de aceptación

El artefacto es `prueba-detector.md`. Comprueba que:

- el origen de cada texto es seguro y hay permiso;
- se anotan producto, fecha y lo que declara su proveedor;
- las tasas se calculan por grupo y por separado;
- se muestra el efecto de la proporción de partida;
- la conclusión no certifica orígenes;
- propone un procedimiento con réplica y sin decisión automática.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | «Funciona» o «no funciona» tras unas pocas pruebas |
| Suficiente | Dos tasas calculadas, límites y uso delimitado |
| Sólido | Además grupos diversos, proporción de partida, privacidad revisada y regla redactada |

## Límites

Aceptar que no siempre se puede saber el origen incomoda, sobre todo a quien organiza un premio o firma un catálogo. La incomodidad no se resuelve comprando certeza donde no la hay. Se gestiona decidiendo qué riesgo se asume: algún texto generado puede colarse sin que nadie lo note, y eso es preferible, en la mayoría de los casos editoriales, a descalificar a alguien por una puntuación. Cada organización puede ponderarlo de otro modo, pero debe hacerlo de forma explícita, sabiendo a quién perjudica cada error y diciéndolo en sus reglas.

Tampoco supongas que la comprobación de hechos o la conversación son infalibles. Una persona puede explicar con soltura un texto que no escribió y otra bloquearse ante preguntas sobre uno propio. Son evidencias que se suman y se contradicen, no un segundo detector con rostro humano.

Las cifras citadas son de un producto retirado y de un estudio de 2023 sobre inglés. No describen el rendimiento de los detectores actuales, que debe consultarse y probarse. Puede haber métodos mejores; la exigencia de tasas de error y de no decidir solo con ellos sigue siendo razonable mientras el error caiga sobre personas.

No es un análisis jurídico. Descalificar, rescindir o sancionar tiene consecuencias legales que dependen de las bases, del contrato y de la ley aplicable, y algunas leyes limitan decisiones automatizadas sobre personas. Pide asesoría.

Éticamente, considera qué relación quieres con quienes te envían su trabajo. La sospecha sistemática tiene un coste aunque nunca acuse a nadie.

Por accesibilidad, permite que la conversación sobre el proceso sea por escrito o hablada, según lo que la persona necesite.

### Preguntas frecuentes

**¿Puedo usar un detector para priorizar qué revisar?** Es un uso menos dañino y aun así dirige la sospecha hacia ciertos estilos. Si lo haces, que nadie vea la puntuación al juzgar.

**¿Y si el autor admite que usó una herramienta?** Entonces aplica las reglas publicadas según el uso concreto; admitir un corrector no es admitir que generó la obra.

**¿Debo informar a las personas de que uso un detector?** Si vas a enviar su texto a un servicio, sí, y antes. Explica para qué, qué pasa con el archivo y qué peso tendrá el resultado. Si te cuesta escribir esa explicación sin que suene injusta, probablemente el uso previsto lo sea.

**¿Cada cuánto reviso la prueba de un detector?** Cuando cambie el producto, cuando cambien las herramientas que usan quienes te envían textos o cuando aparezca un tipo de original que no habías incluido. Una prueba antigua describe un aparato y unos hábitos de escritura que quizá ya no existen; si sigues apoyando decisiones en ella, estás usando cifras sin vigencia. Anota junto a los resultados la fecha a partir de la cual dejarás de considerarlos válidos.

**¿Las revistas o plataformas que usan detectores están equivocadas?** Depende de qué hagan con la señal. No conoces sus procedimientos hasta que los publican o preguntas. Antes de enviar un trabajo, lee sus condiciones y guarda tus versiones.

**¿Sirve preguntar a un asistente si él escribió el texto?** No. No tiene un registro fiable de lo que ha producido y puede contestar cualquier cosa.

## Fuentes

- OpenAI, «New AI classifier for indicating AI-written text», 2023. Qué respalda: las tasas publicadas y la retirada del clasificador por baja precisión (oficial, consultada el 2026-12-26).
- Weixin Liang, Mert Yuksekgonul, Yining Mao, Eric Wu y James Zou, «GPT detectors are biased against non-native English writers», 2023. Qué respalda: los falsos positivos en escritura no nativa en inglés y la facilidad de elusión; se consultó el resumen en arXiv (oficial, consultada el 2026-12-26). https://arxiv.org/abs/2304.02819
- C2PA, *Content Credentials Explainer*, versión 2.2. Qué respalda: qué registra una credencial de procedencia y sus límites (oficial, consultada el 2026-12-26).
- Reglamento (UE) 2024/1689, artículo sobre obligaciones de transparencia. Qué respalda: la existencia de deberes de marcado e información, con calendario a verificar (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Esta clase explica el criterio que aplicaste en Auditoría de obra asistida y prepara Registro de procedencia de intervenciones, que ofrece la alternativa constructiva. Se relaciona con Sesgos y representación en modelos, porque aquí el sesgo recae sobre quién es acusado, y con el bloque de ética y responsabilidad editorial.

Has visto que medir mal hace daño. La clase siguiente, Evaluación y métricas de calidad editorial con IA, trata de medir bien: qué criterios definen la calidad de un resultado, cómo aplicarlos con una muestra y qué no captura ningún número.

---

<div align="center">

**[← Clase 32.21](../../32/21/README.md) · [📘 Bloque 32](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 32.23 →](../../32/23/README.md)**

[⏮ Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [Bloque 33 ⏭](../../../partes/33-investigacion-y-documentacion.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
