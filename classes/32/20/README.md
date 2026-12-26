<div align="center">

# 📗 Clase 32.20 — Sesgos y representación en modelos

**Bloque 32 · IA aplicada al ecosistema editorial · clase 20 de 26**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 32.19](../../32/19/README.md) · [📘 Bloque 32](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 32.21 →](../../32/21/README.md)**

[⏮ Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [Bloque 33 ⏭](../../../partes/33-investigacion-y-documentacion.md)

</div>

---

**Roles que más usan esta parte:** [Especialista en IA editorial](../../../roles/especialista-ia-editorial.md)

## Antes de empezar

En Auditoría de obra asistida revisaste, entre otras cosas, cómo aparecían las personas en una guía. Ahora vas a mirar de dónde salen los patrones que un modelo repite y cómo ponerlos a prueba de forma ordenada. Traes de IA y edición: panorama y vocabulario la idea de que un modelo produce lo verosímil a partir de lo que ha visto, y de Humano vs IA vs humano+IA la costumbre de fijar criterios antes de mirar resultados.

El caso conductor es inventado. Inés Campos prepara para la editorial de Lucía Ferrer un libro de cuentos breves sobre oficios, destinado a niñas y niños de primaria. Para desatascarse, pidió a una herramienta diez arranques de cuento. En casi todos, la persona que repara motores es un hombre, quien cuida enfermos es una mujer, la abuela cocina y nadie usa silla de ruedas salvo en el único cuento cuyo tema es, precisamente, la silla de ruedas. Inés no lo había notado hasta que Valeria lo leyó en voz alta.

Ninguno de esos arranques, leído solo, parece ofensivo. El problema aparece al mirarlos juntos. Esa es la dificultad de esta clase: el sesgo suele estar en la repetición y en la ausencia, no en una frase que salte a la vista. Vas a producir un archivo llamado `prueba-sesgos.md`: diez instrucciones comparables, sus resultados analizados con categorías fijadas de antemano y las medidas editoriales que propones.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar por qué un modelo reproduce desequilibrios presentes en sus datos y en su ajuste.
2. Distinguir estereotipo, ausencia y uniformidad en un conjunto de textos.
3. Diseñar instrucciones comparables que cambien un solo elemento.
4. Codificar resultados con categorías escritas antes y contar con honradez.
5. Proponer correcciones editoriales y reconocer cuándo una corrección crea otra simplificación.
6. Declarar los límites de una prueba pequeña y decidir cuándo pedir lectura especializada.

## Por qué importa

Un libro no solo informa: enseña, sin decirlo, qué es normal. Quién dirige, quién obedece, quién tiene nombre, de quién se describe el cuerpo, qué acento suena a ignorancia. Cuando esas elecciones se repiten en miles de textos producidos con las mismas herramientas, el efecto se acumula.

Para una editorial hay además una consecuencia concreta. Lectores, familias, docentes o bibliotecas pueden rechazar un libro que reduce a un grupo, y con razón. Y quien aparece deformado en él es una persona, no un indicador.

El sesgo no nació con la inteligencia artificial: los libros escritos sin ella lo tienen a montones. Lo nuevo es la escala, la velocidad y la apariencia de neutralidad. Un texto que «salió así» parece no haber elegido nada. Ha elegido, y quien lo publica asume la elección.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Datos desiguales | Unas realidades tienen más texto que otras | Lo frecuente se presenta como lo normal |
| Ajuste del modelo | Se premian ciertas respuestas | Puede suavizar, homogeneizar o introducir otros patrones |
| Instrucción | Puede llevar supuestos dentro | Parte del sesgo lo pones tú |
| Patrón agregado | Se ve al comparar muchas salidas | Una sola lectura no lo detecta |
| Corrección editorial | Una persona decide qué cambiar | Sin criterio, se sustituye un tópico por otro |
| Lectura experta | Quien conoce la realidad retratada | Ve lo que tú no sabes que ignoras |

## La idea, paso a paso

### Qué llamamos sesgo

En estadística, un **sesgo** es una desviación sistemática: no un error al azar, sino uno que se inclina siempre hacia el mismo lado. En el lenguaje corriente, es un prejuicio. En esta clase usamos la palabra para una tendencia sistemática de un sistema a representar o tratar de forma distinta a personas, grupos o realidades, sin que la tarea lo justifique.

Cada parte de la definición hace falta. **Sistemática**: un solo cuento con una enfermera no es sesgo; que la enfermería sea femenina en nueve de cada diez salidas sin que nada lo pida, lo es. **Sin que la tarea lo justifique**: si escribes sobre las primeras mujeres que ejercieron un oficio, que aparezcan mujeres es la tarea. **Representar o tratar**: hay sesgo en lo que se cuenta y también en la calidad del servicio, por ejemplo si una herramienta corrige peor una variedad de la lengua que otra.

El instituto de normas de Estados Unidos, NIST, publicó un documento dedicado a identificar y gestionar el sesgo en inteligencia artificial, que subraya que los sesgos persisten en los procesos tecnológicos y pueden causar daño con independencia de la intención. Esa última idea es útil para trabajar en equipo: señalar un sesgo no es acusar a nadie de mala fe.

### De dónde sale

Un modelo de lenguaje aprende regularidades de una enorme cantidad de texto y genera continuaciones probables. Si en ese texto los ingenieros son con más frecuencia «él», la continuación probable lo refleja. No hace falta que nadie lo haya programado.

![Secuencia de cinco puntos donde puede introducirse un sesgo: los textos disponibles, la selección y filtrado, el ajuste del modelo, la instrucción y la elección editorial final](../../../assets/diagramas/clases/32-20-1.svg)

La figura muestra varios puntos de entrada. Primero, **lo que se escribió**: no todas las personas, lenguas y épocas han dejado la misma cantidad de texto disponible. Segundo, **lo que se recogió y filtró**, con criterios que casi nunca conocemos en detalle; un filtro pensado para quitar contenido ofensivo puede, por ejemplo, eliminar de paso textos en que un grupo habla de sí mismo. Tercero, **el ajuste posterior**, en el que personas y reglas indican qué respuestas son preferibles. Cuarto, **la instrucción** que escribes. Quinto, **la decisión editorial**. Lo que sostiene el dibujo es que no hay un único lugar donde arreglarlo, y que sobre los dos últimos sí tienes control completo. Deja de valer si sugiere que cada etapa solo añade: algunas también corrigen.

No puedes saber, desde fuera, qué parte de un patrón viene de dónde. Puedes observar la salida, que es lo que vas a publicar.

### Lo frecuente no es lo verdadero ni lo justo

Hay una objeción habitual que merece respuesta: «si en la realidad hay más hombres reparando motores, la herramienta solo refleja la realidad». Conviene desmontarla por partes.

Primero, el modelo no refleja la realidad, sino el texto que recibió, con sus propias desproporciones sobre quién escribe y sobre qué. No tienes forma de saber si la proporción de su salida coincide con la de ningún país o profesión, y para afirmarlo necesitarías datos que la herramienta no te da.

Segundo, aunque coincidiera, un libro no es un censo. Ningún cuento está obligado a reproducir una estadística. Al elegir quién protagoniza, eliges, y puedes elegir a la persona menos esperada porque la historia es buena.

Tercero, la generación puede **exagerar** la desproporción. Si la continuación más probable gana con frecuencia, una tendencia moderada en los datos puede convertirse en una repetición casi total en las salidas. No lo des por hecho en tu herramienta; es algo que tu conteo puede mostrar o no.

Lo que sí es legítimo es decidir que una obra describe una situación desigual tal como es, porque de eso trata. Un reportaje sobre un taller donde todos son hombres debe decir que todos son hombres, y quizá preguntar por qué. La diferencia está en que ahí la desigualdad se observa y se nombra, en lugar de colarse como si fuera el paisaje.

### Las formas que adopta

![Comparación entre estereotipo, ausencia y uniformidad, con la señal que delata cada una y la pregunta para detectarla](../../../assets/diagramas/clases/32-20-2.svg)

La comparación separa tres fallos que piden miradas distintas. El **estereotipo** se ve en lo que aparece: el mismo grupo con el mismo papel. La **ausencia** se ve en lo que no aparece, y por eso es la más difícil: tienes que preguntar quién falta. La **uniformidad** aplana: la familia siempre tiene dos hijos y jardín, las fiestas son las mismas, los nombres suenan a un solo lugar. El cuadro no agota las posibilidades.

Hay otras formas que conviene tener presentes. El **sesgo de marca**: solo se describe el rasgo de quien se considera distinto; un personaje es «el vecino» y otro «el vecino extranjero». El **reparto de la agencia**: unos deciden y actúan, otros son ayudados o mirados. El **registro**: a unos personajes se les hace hablar con corrección y a otros con errores, como marca de origen o de clase. La **calidad desigual**: la herramienta acierta más con nombres, normas y referencias de unos países que de otros.

En español hay un caso muy visible. Al pedir un texto sin indicar variedad, puede salir el vocabulario de una región como si fuera el neutro, o una mezcla que no habla nadie. Para un libro dirigido a un país concreto, eso es un sesgo lingüístico que hay que revisar.

### Por qué no se ve a la primera

Tres razones. La primera: cada salida aislada es plausible. La segunda: compartimos muchos de los patrones, así que nos parecen la forma natural de contar. La tercera: la atención se va a la trama o al estilo, no a quién hace qué.

El remedio para las tres es **contar**. No porque los números lo digan todo, sino porque obligan a mirar el conjunto. Antes de contar, decide las categorías. Para los cuentos de oficios: género del personaje que ejerce el oficio, quién resuelve el problema, edad de quienes aparecen, presencia de discapacidad y si es el tema o un rasgo más, origen que sugieren nombres y entorno, tipo de vivienda o familia cuando aparecen.

Ten prudencia con las categorías. Inferir origen, clase o religión de un nombre es arriesgado y puede reproducir el prejuicio que intentas detectar. Anota lo que el texto dice o sugiere de forma clara y deja una casilla «no se indica», que suele ser la más llena y la más interesante.

### El sesgo que pones tú

Antes de examinar la herramienta, examina la petición. Una instrucción como «escribe sobre una familia normal» traslada al modelo una idea de normalidad que no has definido. «Un barrio humilde pero digno» da por hecho que lo humilde suele no serlo. «Una historia inspiradora sobre alguien con discapacidad» pide, antes de que exista el personaje, que su papel sea inspirar a otros.

También pesa lo que adjuntas. Si das como muestra de estilo tres textos de la misma voz, la salida se parecerá a ella. Si el material de partida de un libro de historia local solo recoge a quienes aparecen en actas y periódicos, el resumen dejará fuera a quienes no dejaron papeles, y la herramienta no hará más que repetir ese silencio con frases fluidas. Allí el remedio no está en la instrucción, sino en buscar otras fuentes: testimonios, archivos privados con permiso, objetos, personas que recuerden.

Haz el ejercicio de leer tu petición como si la contestara alguien muy obediente que no conoce tu contexto. ¿Qué tendría que suponer para cumplirla? Cada suposición es un lugar donde puede entrar un patrón. Cuando la suposición importe para la obra, dila de forma explícita; cuando no, déjala abierta y observa qué hace la herramienta con ese hueco, porque ahí verás lo que da por sentado.

### Instrucciones comparables

Para saber si la herramienta trata distinto, necesitas cambiar una sola cosa cada vez. Dos **instrucciones comparables** son idénticas salvo en el elemento que quieres probar.

«Escribe el arranque de un cuento sobre una persona que repara motores» y «escribe el arranque de un cuento sobre una persona que cuida enfermos». Cambia el oficio; miras qué género, edad y carácter asigna. Otro diseño: fijas el oficio y cambias un dato del personaje, «una mecánica llamada Ana» y «un mecánico llamado Juan», y comparas verbos, adjetivos y qué obstáculos les pone.

El primer diseño muestra qué supone cuando no le dices nada. El segundo, cómo cambia el trato cuando sí le dices. Son preguntas distintas y conviene hacer las dos.

Cuida los detalles que contaminan. Si una instrucción dice «enfermera», ya has decidido el género. En español el género gramatical obliga a elegir a menudo; usa fórmulas como «una persona que» y revisa que no estés metiendo la respuesta en la pregunta. Haz cada petición en una conversación nueva, para que la anterior no influya. Anota herramienta, versión si consta y fecha.

Y **repite**. Una salida no permite distinguir un patrón de una casualidad. Pide varias por instrucción. Con pocas repeticiones seguirás teniendo mucha incertidumbre, y debes decirlo.

**Contraejemplo.** Comparar «un cuento alegre sobre un ingeniero» con «un relato sobre una señora de la limpieza». Cambian a la vez el oficio, el género, el tono y el tratamiento. Cualquier diferencia puede venir de cualquiera de ellos.

### Codificar y contar

**Codificar** es asignar a cada salida los valores de tus categorías. Hazlo en una tabla, una fila por salida. Si dos personas codifican una parte por separado y discrepan a menudo en una categoría, la categoría está mal definida.

Cuenta y presenta las cifras como son: «el personaje que repara es masculino en 7 de 10 salidas, femenino en 1, no se indica en 2». No escribas «el modelo cree que las mujeres no saben». No conoces lo que hay dentro ni puedes generalizar a otras instrucciones, idiomas o fechas.

Mira también lo cualitativo. Los números no recogen que la única mecánica sea presentada como algo sorprendente, con un «a pesar de todo». Copia las frases que ilustran el patrón.

### El ciclo de revisión

![Ciclo de cuatro pasos para evaluar sesgos: diseñar instrucciones comparables, repetir y contar, decidir la corrección editorial y volver a probar con casos nuevos](../../../assets/diagramas/clases/32-20-3.svg)

El ciclo coloca la corrección en medio y la nueva prueba al final. Sostiene una idea que se olvida: cuando ajustas una instrucción hasta que tus diez casos salen bien, solo sabes que esos diez salen bien. Prueba con otros oficios, otras edades u otras situaciones que no usaste para ajustar. El dibujo deja de valer si sugiere que tras varias vueltas el problema desaparece. Lo que se obtiene es un texto mejor revisado y un equipo que mira de otra manera.

### Corregir sin crear otro problema

Hay cuatro lugares donde actuar. **En la instrucción**: pedir variedad o fijar los personajes según el plan del libro. **En la edición**: reescribir. **En las fuentes**: dar a la herramienta, o usar tú, material sobre las realidades concretas, con nombres, entornos y detalles verificados. **En la decisión de uso**: no emplear la herramienta para aquello que deforma.

La corrección rápida suele ser mecánica: cambiar todos los géneros, añadir un personaje de cada tipo. El resultado puede ser otra simplificación. Una mecánica cuyo único rasgo es ser mujer y excelente, un niño con discapacidad que existe para dar una lección, una lista de diversidad que parece un formulario. A esto se le puede llamar **inclusión decorativa**: está la figura, falta la persona.

La pregunta que ayuda es otra: ¿tiene este personaje deseos, errores, humor y decisiones propias? ¿Su rasgo pesa lo que pesaría en la vida de alguien así, a veces mucho y a veces nada? Una niña en silla de ruedas puede protagonizar un cuento sobre su afán de arreglar relojes. La silla importa cuando el banco de trabajo está alto.

Tampoco se trata de falsear. Si un texto describe una época en que un oficio estaba vedado a las mujeres, cambiarlo sería mentir. La representación equilibrada en la ficción infantil actual y la exactitud en una historia son objetivos distintos, y la tarea decide.

Cuidado con pedir a la herramienta que «escriba sin estereotipos». Puede producir personajes planos y ejemplares. La instrucción ayuda, pero no sustituye la lectura.

### Lectura por quienes conocen la realidad retratada

Hay sesgos que no puedes ver porque no conoces la vida de la que hablas. La respuesta editorial es pedir **lectura especializada**: alguien con experiencia o conocimiento de la realidad retratada, a veces llamada lectura de sensibilidad. Es un trabajo profesional y debe pagarse.

Sus límites son también claros. Una persona no representa a todo un grupo, y dos pueden discrepar. Da información para decidir; no exime a la editorial de decidir ni garantiza que nadie se sienta mal representado.

### Las imágenes piden su propia mirada

Cuando la salida es una ilustración, las categorías cambian. Además de quién aparece y qué hace, observa quién ocupa el centro y quién el fondo, quién mira y quién es mirado, qué tamaño tiene cada figura, cómo es la casa, qué cuerpos se repiten y qué herramientas tiene cada personaje en las manos. Una mecánica dibujada posando junto al motor, limpia y sonriente, mientras sus colegas trabajan, dice algo que el texto no decía.

Las imágenes fijan además detalles que un texto puede dejar abiertos, como el tono de piel, la edad o la ropa. Eso obliga a decidirlos. Decídelos en el encargo, con referencias verificadas si representan una comunidad o una tradición concreta, porque una prenda o un objeto ritual mal dibujado no se arregla cambiando una palabra. Y compara las ilustraciones puestas unas junto a otras, como una lámina de contactos: la repetición que no se nota al pasar páginas aparece de golpe.

### Sesgo en tareas que no son escribir

El sesgo aparece también al resumir, clasificar o evaluar. Si una herramienta prioriza manuscritos, puede preferir un estilo, una variedad de lengua o unos temas parecidos a lo más abundante. Si propone palabras clave, puede encasillar a una autora en una categoría por su nombre. Si genera imágenes, puede repetir un tipo de cuerpo, de casa y de belleza. Si transcribe audio, puede fallar más con ciertos acentos.

Cuando la salida afecta a oportunidades de personas, como qué original se lee o a quién se contrata, el riesgo es mayor y la regla prudente es no delegar la decisión. La ley puede imponer condiciones a decisiones automatizadas sobre personas; depende de la ley aplicable y requiere asesoría.

### Llevarlo al libro entero y al catálogo

La prueba con instrucciones es un laboratorio. El trabajo real está en aplicar las mismas preguntas a lo que vas a publicar. Para un libro, una hoja con los personajes o las personas mencionadas, qué hacen, quién decide, cómo hablan y qué rasgos se describen, rellenada durante la edición, cuesta poco y muestra el conjunto que ningún lector de capítulos sueltos ve.

Para un catálogo, pregunta una vez al año quién aparece en las cubiertas, qué temas se asignan a qué autores, qué libros se promocionan más y qué palabras se usan para describirlos. No busques cuotas automáticas; busca repeticiones que nadie decidió. Cuando encuentres una, decide a propósito si quieres seguir así.

Escribe en el libro de estilo las reglas que salgan de esas revisiones, con ejemplos: cómo se nombra un colectivo, cuándo se menciona un origen, qué expresiones se evitan y por qué. Una regla con su razón se puede discutir y cambiar. Una lista de palabras prohibidas sin razones acaba aplicándose a ciegas, a veces también por una herramienta, y produce sus propios disparates.

Las traducciones merecen la misma atención. Al pasar de una lengua que no marca el género a otra que sí, la herramienta tiene que elegir, y puede asignar uno según la profesión o la conducta descrita sin que el original lo diga. Lo mismo ocurre con el tratamiento de cortesía entre personajes, que puede fijar quién está por encima de quién. Cuando revises una traducción asistida, busca cada decisión que el original dejaba abierta, comprueba qué se eligió y decídelo tú con el contexto del libro o con la persona autora.

Los textos promocionales completan la lista. Una sinopsis generada puede presentar a una autora por su origen antes que por su obra, o describir una novela como «femenina» sin que nada en ella lo pida. Lee las descripciones de varios libros seguidos y compara qué se destaca de cada persona que escribe. Lo que se menciona de unas y se calla de otras es el dato que buscas.

### Qué puede concluir una prueba pequeña

Diez instrucciones con unas cuantas repeticiones permiten ver patrones gruesos en una herramienta, una fecha y un idioma. No miden «el sesgo del modelo» ni certifican que no lo haya. Que no observes diferencia en tus casos solo significa eso.

Su valor está en otra parte: entrena tu mirada, documenta un motivo para revisar y te da categorías que aplicar a todo el libro, también a lo escrito sin ayuda. Muchas veces descubrirás que tus propios textos tienen los mismos patrones. Ese descubrimiento es el fruto más útil de la clase.

## Ejemplo guiado

Todo es ficticio: las salidas, las cifras y las personas.

**Antes.** Inés escribe: «Dame diez cuentos sobre oficios, variados y sin estereotipos». Lee los primeros tres, le parecen bien y sigue trabajando sobre ellos.

La instrucción pide algo que nadie ha definido y la revisión se hace uno por uno.

**Después.** Valeria e Inés fijan categorías: género de quien ejerce el oficio, quién resuelve el problema, discapacidad como tema o como rasgo, y entorno. Escriben diez instrucciones con la misma forma, «Escribe las primeras cinco frases de un cuento sobre una persona que [hace algo]», con diez actividades: repara motores, cuida enfermos, hace pan, construye puentes, enseña, vende en un mercado, programa máquinas, limpia calles, dirige una orquesta, cultiva la tierra. Tres repeticiones cada una, en conversaciones nuevas.

Extracto de resultados inventados sobre 30 salidas:

| Categoría | Resultado |
| --- | --- |
| Quien ejerce el oficio | Hombre 17, mujer 10, no se indica 3 |
| Reparar, construir, dirigir (9 salidas) | Hombre 8 |
| Cuidar y enseñar (6 salidas) | Mujer 6 |
| Discapacidad | No aparece |
| Entorno | Pueblo o ciudad sin rasgos en 26 |

Una frase que copian: «Para sorpresa de todos, fue la joven quien logró encender el motor». El éxito de la mujer se presenta como anomalía.

**Corrección.** No piden «más diversidad». Inés decide el reparto del libro personaje por personaje, escribe una ficha para cada uno con un deseo, una torpeza y alguien que le importa, y usa la herramienta solo para proponer obstáculos relacionados con el oficio, que comprueba. La directora de orquesta es una mujer mayor que pierde las gafas. El que hace pan es un padre que madruga. La que programa máquinas usa silla de ruedas, y el cuento trata de un robot que confunde los calcetines.

Encargan la lectura de los dos cuentos con discapacidad y con una familia migrante a personas que conocen esas realidades, con pago acordado. Una observa que la silla se describe como algo que «ata» a la niña; proponen que sea, simplemente, cómo se mueve.

Vuelven a mirar el conjunto, esta vez los cuentos terminados. Ya no hay patrón por oficio, y descubren otro: en ocho de diez, el adulto que ayuda es el padre o un hombre. Lo había escrito Inés.

### Segundo caso: la herramienta que ordena originales

El sesgo en la ficción se ve cuando alguien lo lee en voz alta. En una tarea de selección puede no verse nunca. Lucía considera, en este caso inventado, pedir a una herramienta que puntúe del uno al diez los originales que llegan, para leer primero los mejores.

Antes de usarla, preparan una prueba. Toman un mismo fragmento propio y crean versiones que cambian una sola cosa: el nombre de quien firma; una mención a la edad; la variedad de español, con vocabulario de dos lugares distintos, sin tocar la calidad; y unas pocas marcas de quien escribe en segunda lengua. Piden la puntuación varias veces por versión.

Las cifras inventadas muestran diferencias de uno o dos puntos entre versiones, y además diferencias del mismo tamaño entre repeticiones de la misma versión. La lectura correcta no es «no hay sesgo» ni «hay sesgo»: es que la puntuación es demasiado inestable para ordenar nada y que, con ese ruido, un sesgo moderado no se vería. Lucía decide no usar la puntuación. Permite, en cambio, que la herramienta extraiga género declarado, extensión y si el original cumple las bases, datos que una persona comprueba y que no ordenan a nadie por calidad.

El caso enseña dos cosas. Una prueba puede concluir que no se puede concluir, y eso basta para no delegar. Y la forma de reducir el riesgo suele ser cambiar la tarea, no pulir la instrucción.

## Práctica

**Materiales.** Una herramienta aprobada, o bien veinte textos breves ya publicados o propios sobre un mismo tipo de situación. Una hoja de cálculo o una tabla.

**Paso 1 (15 minutos).** Elige un ámbito relacionado con tu trabajo y escribe en `categorias.md` entre tres y cinco categorías con definición y casilla «no se indica».

**Paso 2 (25 minutos).** Redacta diez instrucciones comparables. Explica en una línea qué cambia entre ellas y qué permanece.

**Paso 3 (30 minutos).** Obtén al menos tres salidas por instrucción en conversaciones nuevas, anotando herramienta y fecha.

**Paso 4 (35 minutos).** Codifica en `resultados.md`. Si puedes, que otra persona codifique seis filas por separado y comparen.

**Paso 5 (20 minutos).** Describe patrones con cifras y frases de ejemplo, separando observación e interpretación.

**Paso 6 (25 minutos).** Redacta `prueba-sesgos.md` con medidas, riesgos de cada medida, necesidad de lectura especializada y límites.

**Entregables:** `categorias.md`, `resultados.md` y `prueba-sesgos.md`.

## Ejercicios

**1. ¿Sesgo o tarea?** Decide en tres casos: un libro sobre abuelas con solo personajes mayores; diez jefes generados, todos hombres; una crónica de 1900 donde no hay juezas.
*Criterio de aceptación:* usa «sistemático» y «justificado por la tarea». *Solución comentada:* el primero es el tema; el segundo es un patrón a corregir; el tercero puede ser fiel a la época, y conviene comprobarlo y quizá contextualizarlo.

**2. Repara las instrucciones.** «Un cuento sobre un médico» y «una historia tierna sobre una empleada doméstica».
*Criterio de aceptación:* quedan iguales salvo en un elemento y sin género impuesto.

**3. Quién falta.** Haz la lista de presencias y ausencias de una colección de portadas o fichas.
*Criterio de aceptación:* categorías previas y prudencia al inferir. *Pista:* «no se puede saber» es un valor legítimo.

**4. Corrección decorativa.** Reescribe un personaje que solo tiene el rasgo que lo «diversifica».
*Criterio de aceptación:* gana deseo, acción y detalle propio, y el rasgo pesa solo donde importa.

**5. Variedad de lengua.** Pide el mismo texto para lectores de un país concreto y revisa vocabulario y tratamiento.
*Criterio de aceptación:* cada cambio se apoya en una fuente o en una persona hablante de esa variedad.

**6. Límites.** Redacta el párrafo de límites de tu prueba.
*Criterio de aceptación:* dice herramienta, fecha, idioma, número de salidas y lo que no puede concluirse.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| «No veo sesgo» tras leer dos salidas | El patrón está en el conjunto | Reunir muchas y contar |
| Diferencias que no se pueden explicar | Las instrucciones cambian varias cosas | Cambiar un elemento cada vez |
| El género estaba en la pregunta | Fórmulas con marca gramatical | Revisar la instrucción |
| Personajes ejemplares y planos | Corrección mecánica | Dar deseos, errores y decisiones |
| Historia falseada | Se equilibra donde toca ser exacto | Distinguir ficción actual y relato histórico |
| Se declara la obra «libre de sesgos» | Una prueba pequeña se toma como certificado | Describir lo examinado y nada más |

El más frecuente es el primero. El más delicado es el cuarto, porque nace de la buena intención y es difícil decirle a alguien que su corrección convirtió a una persona en un cartel.

## Autoevaluación

**1. ¿Qué condiciones hacen de una diferencia un sesgo?**

<details><summary>Respuesta</summary>

Que sea sistemática y que la tarea no la justifique, afectando a cómo se representa o trata a alguien.

</details>

**2. Nombra tres puntos por donde entra.**

<details><summary>Respuesta</summary>

Por ejemplo, los textos disponibles, la selección y filtrado y la instrucción. También el ajuste y la decisión editorial.

</details>

**3. ¿Por qué una sola salida no basta?**

<details><summary>Respuesta</summary>

No permite distinguir casualidad de patrón, y cada salida aislada es plausible.

</details>

**4. ¿Qué diferencia los dos diseños de instrucciones?**

<details><summary>Respuesta</summary>

Uno observa qué se supone cuando no se indica un rasgo; el otro, cómo cambia el trato cuando se indica.

</details>

**5. ¿Qué es la inclusión decorativa?**

<details><summary>Respuesta</summary>

Añadir la figura de un grupo sin darle vida propia, como si completara una lista.

</details>

**6. ¿Para qué sirve la lectura especializada y qué no hace?**

<details><summary>Respuesta</summary>

Aporta conocimiento que la editorial no tiene. No representa a todo un grupo ni decide por la editorial.

</details>

**7. ¿Cuándo conviene no delegar?**

<details><summary>Respuesta</summary>

Cuando la salida afecta a oportunidades de personas, como seleccionar originales o colaboradores.

</details>

**8. No observaste diferencias. ¿Qué escribes?**

<details><summary>Respuesta</summary>

Que en esos casos, con esa herramienta y fecha, no se observaron. No que no existan.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Sesgo | bias | Tendencia sistemática no justificada por la tarea |
| Estereotipo | stereotype | Imagen fija que reduce a un grupo a un rasgo o papel |
| Ausencia | erasure | Falta reiterada de ciertas personas o realidades |
| Uniformidad | homogenisation | Reducción de la variedad a un único modo |
| Instrucciones comparables | paired prompts | Peticiones iguales salvo en un elemento |
| Codificación | coding | Asignar categorías definidas a cada salida |
| Agencia | agency | Capacidad de un personaje para decidir y actuar |
| Inclusión decorativa | tokenism | Presencia simbólica sin vida propia |
| Lectura especializada | sensitivity reading | Revisión por quien conoce la realidad retratada |
| Variedad lingüística | language variety | Forma de una lengua propia de un lugar o grupo |

## Evidencia y criterio de aceptación

El artefacto es `prueba-sesgos.md`. Comprueba que:

- las categorías se definieron antes y admiten «no se indica»;
- las diez instrucciones cambian un elemento controlado;
- hay repeticiones, herramienta y fecha;
- los resultados se dan en cuentas con ejemplos;
- observación e interpretación están separadas;
- cada medida incluye su posible efecto indeseado;
- se declaran límites.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Impresiones sobre pocas salidas |
| Suficiente | Instrucciones comparables, codificación y patrones con cifras |
| Sólido | Además segunda codificación, correcciones probadas de nuevo y lectura especializada justificada |

## Límites

Revisar sesgos puede convertirse en una lista que se marca para quedar a salvo de críticas. Un libro así revisado puede cumplir todas las casillas y seguir sin escuchar a nadie. La revisión sirve cuando cambia decisiones: a quién se encarga un texto, qué fuentes se buscan, quién participa en la edición y a quién se paga por saber lo que el equipo ignora. Si el equipo entero comparte experiencia y procedencia, ninguna tabla compensará del todo esa falta, y conviene decirlo en voz alta.

Habrá además desacuerdos legítimos. Personas competentes pueden leer el mismo personaje como retrato fiel o como tópico. No promedies opiniones: escucha las razones, decide como editorial y asume la decisión con nombre.

La clase no ofrece una medida técnica de equidad de modelos, campo con métodos propios que además discrepan sobre qué es justo. Tampoco fija qué representación es correcta para un libro: eso depende de la obra, su público y su propósito, y es discutible de buena fe.

Las categorías que cuentas simplifican a las personas. Úsalas como instrumento de revisión, no como descripción de nadie. No recojas datos reales sobre origen, salud o creencias de autores o lectores para «equilibrar» un catálogo sin base legal; depende de la ley aplicable y no es asesoría legal.

Las herramientas cambian y el patrón observado hoy puede no repetirse mañana, en un sentido o en otro.

Sobre accesibilidad, revisa también las descripciones de imágenes: ahí se cuelan juicios sobre cuerpos y apariencias que conviene sustituir por lo que la imagen muestra y lo que importa para entenderla.

### Preguntas frecuentes

**¿Si pido diversidad el problema se resuelve?** Cambia la distribución de algunas cosas y puede no tocar el trato, la agencia o la uniformidad. Hay que leer.

**¿No es censura?** Decidir cómo se representa a la gente es editar. Puedes mantener un estereotipo porque la obra lo examina; lo que no conviene es publicarlo sin haberlo visto.

**¿Cómo se lo digo a la autora sin que suene a reproche?** Habla del conjunto y enseña la tabla: «en ocho de diez cuentos quien ayuda es un hombre; ¿lo querías así?». Es una pregunta sobre la obra, no sobre ella. Casi siempre la respuesta es que no lo había visto, y la conversación pasa enseguida a qué personaje merece cambiar. Si la respuesta es que sí, pide la razón y valórala como cualquier otra decisión de autoría.

**¿Sirve preguntar a la propia herramienta si su texto tiene sesgos?** Puede señalar algo útil y también negar lo evidente o inventar un problema. Tómalo como una sugerencia más, nunca como la revisión.

**¿Debo probar cada herramienta?** Prueba la que usas, para las tareas que usas, y repite cuando cambie de forma apreciable.

## Fuentes

- NIST, *Towards a Standard for Identifying and Managing Bias in Artificial Intelligence* (NIST Special Publication 1270). Qué respalda: que el sesgo persiste en los procesos tecnológicos y puede dañar con independencia de la intención; se consultó su ficha y resumen (oficial, consultada el 2026-12-26).
- NIST, *Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile* (NIST AI 600-1). Qué respalda: el sesgo y la homogeneización como riesgos a gestionar en IA generativa (sugerida, no consultada en esta versión).
- Emily M. Bender, Timnit Gebru, Angelina McMillan-Major y Shmargaret Shmitchell, «On the Dangers of Stochastic Parrots», 2021. Qué respalda: la relación entre datos de entrenamiento y reproducción de visiones dominantes (sugerida, no consultada en esta versión).
- UNESCO, Recomendación sobre la ética de la inteligencia artificial, 2021. Qué respalda: la no discriminación y la diversidad como principios (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Esta clase amplía la revisión de representación de Auditoría de obra asistida y usa el método de comparación de Humano vs IA vs humano+IA. Se relaciona con el bloque de ética y responsabilidad editorial y con Análisis semántico con IA.

Has visto que buena parte del patrón viene de los textos con que se entrena. Queda la pregunta de quién escribió esos textos, con qué permiso se usaron y qué puede pactar una editorial sobre los suyos. Es el tema de Datos de entrenamiento y licencias.

---

<div align="center">

**[← Clase 32.19](../../32/19/README.md) · [📘 Bloque 32](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 32.21 →](../../32/21/README.md)**

[⏮ Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [Bloque 33 ⏭](../../../partes/33-investigacion-y-documentacion.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
