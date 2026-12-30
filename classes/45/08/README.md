<div align="center">

# 📗 Clase 45.08 — Libro a videojuego: narrativa interactiva y agencia

**Bloque 45 · Adaptación, transmedia y narrativa multiformato · clase 8 de 20**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 45.07](../../45/07/README.md) · [📘 Bloque 45](../../../partes/45-adaptacion-transmedia-y-narrativa-multiformato.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 45.09 →](../../45/09/README.md)**

[⏮ Bloque 44](../../../partes/44-critica-y-teoria-literaria.md) · [Bloque 46 ⏭](../../../partes/46-guion-dramaturgia-y-escritura-audiovisual.md)

</div>

---

**Roles que más usan esta parte:** [Guionista de cine y televisión](../../../roles/guionista-cine-tv.md) · [Diseñador/a narrativo de videojuegos](../../../roles/disenador-narrativo-videojuegos.md) · [Gerente de derechos y licencias](../../../roles/gerente-derechos-licencias.md) · [Director/a de teatro y cine](../../../roles/director-teatro-cine.md) · [Productor/a transmedia](../../../roles/productor-transmedia.md)

## Antes de empezar

Has visto formas en las que el público recibe la historia: se lee, se mira, se escucha. En el videojuego, además, actúa. Traes de clases anteriores el concepto de narrativa interactiva y ramificada, la idea de conflicto con precio y los criterios de fidelidad. No necesitas saber programar. Sí haber jugado algo, aunque sea un juego de mesa o una aventura de texto, y recordar un momento en que sentiste que tu decisión importaba o, al contrario, que no importaba en absoluto.

El caso conductor es *El cuaderno de las mareas*, la novela inventada en la que Nora vuelve a Puerto Cal para vender la casa de su madre y halla en un cuaderno de mareas indicios de que su tío Teo ocultó la verdad del naufragio donde murió Dani, hermano de Bruno. La novela tiene un dilema central, hablar o callar, que parece hecho para el jugador y que, por lo mismo, es peligroso: si se presenta como un botón, el dilema se vuelve trivial.

Vas a producir `mapa-decisiones.md`: el mapa de decisiones de una escena con sus ramas, consecuencias y objetivo, acompañado de una explicación de cómo las reglas cuentan la historia.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar qué es la agencia y por qué cambia la forma de contar.
2. Distinguir historia contada, historia vivida mediante reglas y lo que el jugador construye por su cuenta.
3. Convertir un conflicto de una novela en una decisión con consecuencias.
4. Elegir una estructura de ramificación y prever su coste.
5. Diseñar la respuesta del mundo cuando el jugador hace lo inesperado.
6. Documentar variables, estados y condiciones de forma legible para un equipo.

## Por qué importa

Muchas adaptaciones a videojuego ponen la historia de la novela en escenas que el jugador mira y, entre medias, le piden que camine o recoja objetos. El juego resultante no usa lo que lo hace distinto: que las decisiones del jugador puedan significar algo. Otras prometen libertad y ofrecen elecciones que no cambian nada, y el público lo descubre pronto. En ambos casos el problema es de diseño, no de tecnología.

Adaptar a juego obliga a preguntarse qué del libro puede convertirse en acción. Un libro sobre el peso de callar puede hacer que el jugador calle muchas veces en cosas pequeñas hasta que callar en lo grande le cueste.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Agencia | El jugador percibe que sus acciones producen efectos | Sin ella, es una película lenta |
| Reglas | Lo que se puede hacer y lo que cuesta | Cuentan sin palabras |
| Ramificación | Estructura de opciones y consecuencias | Determina coste y sentido |
| Estado | Variables que recuerdan lo hecho | Hace que las consecuencias perduren |
| Exploración | El jugador descubre a su ritmo | Permite contar a través del espacio |

## La idea, paso a paso

### Qué cambia cuando el público actúa

En una novela, la secuencia está fijada: se puede leer más rápido o volver atrás, pero no cambiar lo que ocurre. En un juego el jugador produce parte de la secuencia. La autora ya no escribe solo qué pasa, sino qué puede pasar, bajo qué condiciones y cómo responde el mundo. La narración pasa de una línea a un sistema.

Eso tiene una consecuencia directa: parte del sentido está en las reglas. Si el juego permite a Nora esconder cosas con un botón, pero decirlas exige un proceso largo de varias pantallas, ha dicho algo sobre callar y hablar antes de que aparezca ningún texto.

### La agencia

Llamamos **agencia** a la sensación, fundada en el funcionamiento del juego, de que las propias acciones tienen efectos que se pueden percibir. No es lo mismo que el número de opciones. Elegir entre veinte saludos que llevan al mismo sitio da poca agencia; elegir entre dos cosas que cambian una relación durante horas da mucha.

La agencia requiere tres cosas: que el jugador entienda lo bastante la situación para decidir con intención, que las opciones sean distintas en algo importante y que el juego muestre, antes o después, que se registró la elección.

![Ciclo en que el jugador percibe la situación, decide, actúa, recibe consecuencias y ajusta su comprensión](../../../assets/diagramas/clases/45-08-1.svg)

El bucle muestra cómo se acumula la comprensión. Lo que se ve es que la consecuencia no cierra el ciclo sino que cambia la interpretación siguiente. La conclusión es que un diseño pobre rompe el ciclo en la consecuencia o en la percepción. Deja de valer en juegos sin elección narrativa, donde la agencia está en la habilidad y el relato es otra capa.

### Tres tipos de historia en un juego

En un videojuego conviven al menos tres historias. La **contada**: diálogos, escenas, textos que el diseñador escribió. La **vivida en las reglas**: lo que el jugador experimenta al hacer y fracasar, como la presión de un reloj o el peso de un inventario limitado. Y la **emergente**: la que el jugador construye combinando sucesos que nadie escribió juntos. Una buena adaptación decide cuál debe llevar el sentido. Para la novela del caso, probablemente la segunda.

### El núcleo convertido en mecánica

Una **mecánica** es una regla de acción con sus efectos. Para hallar la mecánica de una historia, pregunta qué hace el protagonista repetidamente. Nora empaqueta, decide qué guarda y qué tira, responde llamadas, esquiva preguntas, lee el cuaderno.

Propuesta: el jugador tiene que empaquetar la casa antes del viernes. Cada objeto puede guardarse, tirarse o dejarse. Algunos objetos abren recuerdos; guardarlos lleva tiempo y espacio. El cuaderno es un objeto más, y leerlo cuesta horas. El jugador que solo quiere vender puede acabar a tiempo sin leer nada: esa es una ruta legítima y triste. El que lee se retrasa y sabe. La mecánica convierte el conflicto de la novela en una economía: tiempo para saber, contra tiempo para terminar.

Fíjate en que no se ha puesto un botón «decir la verdad». La verdad se construye con decisiones que cuestan.

### Las decisiones y sus consecuencias

Una decisión interesante tiene opciones comprensibles, costos distintos y resultados que no son obviamente buenos o malos. Si una opción es claramente la correcta, no hay decisión. Si las consecuencias son aleatorias, el jugador no puede aprender.

Las consecuencias pueden ser inmediatas (Teo cambia de tema) o diferidas (tres días después, Bruno no viene). Las diferidas son potentes porque el jugador las relaciona con lo que hizo y siente responsabilidad. Para que las relacione, el juego debe dar alguna señal: un comentario, un objeto que falta, un gesto. Una consecuencia que el jugador no puede conectar con su acto es ruido.

### Ramificación: estructuras y coste

Si cada decisión crea dos caminos completamente distintos, tras cinco decisiones hay treinta y dos caminos. Escribir, probar y traducir eso es inviable para la mayoría de equipos. Por eso se usan estructuras que contienen el crecimiento.

**Cuello de botella**: las ramas se reúnen en escenas comunes, con variaciones según lo que ocurrió. **Estado acumulado**: el juego guarda valores (confianza de Bruno, horas restantes, páginas leídas) y las escenas futuras consultan esos valores para cambiar frases o desenlaces. **Ramas tempranas, cierre común**: se abre una decisión grande pronto y se vive en dos versiones durante un tramo. **Finales múltiples** desde un mismo camino, según el estado final.

![Comparación entre una estructura de árbol sin reunión y una estructura con ramas que vuelven a puntos comunes](../../../assets/diagramas/clases/45-08-2.svg)

La comparación muestra el coste de cada forma. La conclusión es que casi siempre conviene combinar cuellos de botella y estado, para dar memoria sin multiplicar contenido. Deja de valer en proyectos muy pequeños donde un árbol corto es perfectamente manejable y más honesto.

### Lo que el jugador hace y tú no esperabas

El jugador tratará de abandonar la casa, de no hablar con nadie, de tirar el cuaderno por la ventana. Un buen diseño no intenta prohibirlo todo ni se rompe. Hay tres respuestas. Permitir con coste: si tira el cuaderno, la investigación se apoya en Amparo y la verdad resulta menos segura. Redirigir con el mundo: la marea devuelve el cuaderno hinchado, lo que da tiempo y señala que no desaparece. O declarar el límite: hay cosas que Nora no haría, y el juego lo dice en su voz («No podía tirarlo. Todavía no»). Esta última conserva al personaje pero quita agencia; úsala poco y cuenta a qué precio.

El problema de fondo es la tensión entre la historia que quieres contar y la libertad que das. No se resuelve del todo: se administra. Decide qué rasgos de Nora son suyos y no del jugador, porque esa decisión define la fidelidad a la novela.

### Personaje del jugador y personaje de la novela

En la novela, Nora tiene una interioridad definida. En el juego, el jugador pone la suya. Hay un espectro entre el avatar vacío, que el jugador rellena, y el personaje definido, cuya conducta limita las opciones. Para adaptar a Nora, conviene definido: las opciones que se ofrecen son las que Nora contemplaría. Las otras no aparecen. Eso es una decisión de diseño que conserva el tono.

### El espacio como narrador

Explorar permite contar sin interrumpir. La casa puede tener capas: las marcas en el marco de la puerta, los frascos con etiquetas de la madre, la radio antigua. El jugador encuentra los fragmentos en el orden que quiera, así que cada uno debe entenderse solo y sumar al conjunto. Haz una lista de cada pieza, qué dice y qué pasa si nadie la encuentra. La información imprescindible no puede depender de una pieza opcional.

![Cuatro cuadrantes que cruzan libertad de elección alta o baja con consecuencias visibles o invisibles](../../../assets/diagramas/clases/45-08-3.svg)

La matriz ayuda a auditar las elecciones. Lo que se ve es que el peor cuadrante es la libertad aparente. La conclusión es que pocas elecciones con consecuencia superan a muchas sin ella. No vale para todos los géneros: hay juegos donde el placer es la libertad de expresarse sin que el mundo cambie.

### Documentar estados y condiciones

Para que un equipo trabaje, las decisiones se escriben con claridad. Ejemplo de registro:

| Decisión | Opciones | Cambia estado | Condición posterior |
| --- | --- | --- | --- |
| Leer margen | Sí / No | horas -2; sabe_fecha | Con sabe_fecha, puede preguntar a Teo |
| Preguntar a Teo | Directo / Rodeo | confianza_teo -1 o 0 | Con confianza baja, Teo no invita a comer |
| Ayudar a Bruno | Sí / No | confianza_bruno +1 o -1 | Sin ayuda, Bruno va solo al archivo |

Se ve qué cambia, cuándo se consulta y qué efecto tiene. Las herramientas de narrativa interactiva permiten escribir esto como texto con condiciones; la sintaxis concreta depende de cada herramienta y conviene consultar su documentación vigente.

### Pruebas con jugadores

Ningún mapa es correcto hasta que alguien lo juega. Observa sin explicar: dónde se detiene, qué creyó que iba a pasar, qué le sorprendió, qué opción quiso y no estaba. Con un prototipo de papel, fichas y una persona que hace de máquina, se descubren los problemas de sentido antes de programar nada.

### El ritmo en un juego no lo controlas del todo

En una película el director decide cuánto dura una pausa. En un juego, el jugador decide cuánto tarda en abrir una caja. Puedes influir en el ritmo de varias maneras: poniendo un límite de tiempo, haciendo que ciertas acciones ocupen un rato, alternando zonas densas con zonas quietas o usando el sonido para acercar o alejar la tensión. El límite de tiempo es poderoso y peligroso, porque convierte la lectura del cuaderno en una carrera y excluye a quien lee despacio. Si el tiempo es el tema, ofrece un modo sin reloj que conserve el coste de otra forma, por ejemplo en número de acciones.

El ritmo también depende de la repetición. Empaquetar puede ser monótono, y esa monotonía puede ser parte del sentido durante un tramo breve. Si se prolonga, el jugador se aburre antes de que la historia gane peso. Introduce una variación cada pocas acciones: una llamada, un objeto con recuerdo, una visita.

### Fracaso y repetición

En una novela, el fracaso ocurre una vez. En muchos juegos se puede repetir. Eso cambia el peso de las decisiones: si el jugador puede cargar una partida anterior y probar la opción que salió mal, la decisión pierde parte de su gravedad. Algunas adaptaciones guardan automáticamente para que no haya vuelta, otras la permiten y lo aprovechan, haciendo que el juego recuerde lo ensayado. Decide qué quieres. Para una historia sobre lo irreparable, una sola oportunidad en los momentos centrales refuerza el sentido, pero debe estar clara al jugador para que no se sienta engañado.

### Exploración y memoria del entorno

Los objetos pueden contar un pasado sin diálogo. Haz que cada habitación responda a una pregunta: el trastero, qué guardó la madre; la cocina, cómo era con Teo; el cuarto de Nora, quién era antes de irse. Coloca en cada una un objeto que reaparezca cambiado según las decisiones. La hoja de la nevera, que desaparece si Teo ve el gesto, es un ejemplo de memoria del entorno: el jugador comprueba por sí mismo que alguien actuó.

Ten cuidado con el exceso de textos para leer. Cuando cada objeto trae una nota larga, el jugador deja de leerlas. Prefiere una frase, una fecha o un garabato, y reserva el texto largo para lo que el jugador pida ver.

### Diálogo con opciones

Cuando las opciones son frases, el jugador debe poder prever qué hará Nora. Si la opción dice «Sí» y el personaje responde con un discurso hiriente, se siente traicionado. Una solución es escribir la intención entre corchetes, como [preguntar con cuidado]; otra, mostrar las primeras palabras. Escribe cada opción de modo que la conducta siguiente no sorprenda al jugador en la intención, aunque sí en la consecuencia.

Las opciones también definen quién es el personaje. Si siempre se puede mentir, decir la verdad o insultar, Nora puede ser cualquiera, y la fidelidad a la novela se diluye. Tres opciones coherentes con una persona contenida, una seca, una evasiva y una directa, dibujan un carácter sin imponerlo.

### Accesibilidad como diseño de decisiones

Decidir es más difícil para quien no oye un aviso, no distingue colores o no puede pulsar rápido. Repasa cada decisión: ¿la señal de que algo cambió llega por más de un canal?, ¿se puede elegir sin reflejos?, ¿se puede releer lo dicho? Un registro de conversaciones ayuda a todos y es especialmente útil en una historia donde las frases importan.

### Alcance y producción

Un equipo pequeño puede hacer un juego de texto con tres horas de duración; un proyecto grande exige arte, animación y voces. Cuanto más contenido ramificado y más voces grabadas, más cuesta cambiar una línea. Por eso se prueba con texto antes de grabar. Define el alcance con honestidad: cuántas escenas, cuántas decisiones con consecuencia, cuántos finales. Si la propuesta no puede completarse, reduce finales antes que coherencia.

### Narrativa sin botones: la contemplación como juego

No todos los juegos narrativos piden decisiones. Algunos proponen caminar, mirar y entender. En ellos la agencia está en el orden y la atención: el jugador decide qué mirar y cuánto. Para una novela de interior, esta opción puede ser muy fiel: Nora recorre la casa y el pueblo, y las piezas se ordenan según lo que el jugador busca. No hay finales alternativos, pero sí recorridos distintos. Declara esta forma con honestidad para que nadie espere decisiones de consecuencias que no existen.

### Cuánto explicar antes de decidir

El jugador decide bien cuando entiende lo que arriesga. Si la primera vez que se le pide elegir no sabe quién es Teo, la elección es azar. Las primeras decisiones pueden ser de poco peso y sirven para enseñar las reglas: elegir qué guardar, a quién llamar. Las grandes deben venir cuando las relaciones están establecidas. Esta curva es parecida a la de plantar y cosechar de la clase sobre el guion, con la diferencia de que aquí lo que se planta es la comprensión de una regla.

Conviene además avisar, con honestidad, de qué tipo de juego es. Si la historia tiene contenidos duros, como una muerte en el mar o una mentira familiar, indícalo al principio y permite saltar o atenuar una escena cuando sea posible.

### Comparar el juego con la novela ante la autora

La autora querrá saber si Nora sigue siendo Nora. Muestra tres caminos: el que sigue la novela, el de quien calla y el de quien arrasa con todo sin contemplaciones. Pregunta cuáles le parecen coherentes y cuáles no. No todas las salidas tienen que gustarle, pero las que contradigan al personaje deben discutirse. Si el contrato le da aprobación, recoge sus respuestas por escrito; si no, su opinión sigue siendo una buena lectura de prueba.

### De la mecánica al tema

Una mecánica bien elegida hace que el jugador sienta el tema sin que nadie lo enuncie. Si cada objeto guardado ocupa espacio en el maletero y el maletero se llena antes que las cajas de la casa, el jugador experimenta que no puede llevarse todo. Si el cuaderno ocupa el sitio de tres cosas útiles, comprende que la verdad desplaza lo cómodo. Haz la prueba de explicar a alguien la mecánica sin mencionar la historia y pregunta qué sensación le produce: si coincide con la que quieres, la mecánica está trabajando. Si contesta «es un juego de ordenar», todavía falta conectar la regla con el conflicto, por ejemplo haciendo que los objetos descartados puedan reaparecer en la casa de Teo.

### Los finales como argumento

Si el juego tiene varios finales, cada uno dice algo sobre la pregunta de la obra. Un final en que Nora habla y pierde la casa y otro en que calla y la conserva no deben presentarse como premio y castigo, porque entonces el juego ha resuelto el dilema y lo ha trivializado. Escribe para cada uno una escena de consecuencias que muestre lo ganado y lo perdido. El final de quien calló puede ser cálido en la mesa familiar y terminar con una foto de Dani en la lonja que Nora evita mirar. El final de quien habló puede ser frío y abierto, con Bruno sin contestar. Que ambos tengan dignidad mantiene la pregunta viva.

Evita también el final secreto que solo se consigue con una combinación arbitraria: premia la obsesión y no la comprensión. Si existe un final especial, que se deduzca de haber entendido algo, por ejemplo haber leído la hoja y haber escuchado a Amparo, y no de haber tocado todos los objetos.

### Qué hace el juego con el texto de la novela

La prosa puede entrar como fragmentos del cuaderno, como pensamientos que aparecen al mirar objetos o como narración al final de cada día. Usa poca y úsala cuando el jugador la haya provocado. Un párrafo que aparece sin que lo pida interrumpe; el mismo párrafo, mostrado al abrir la caja que no se quería abrir, se siente propio. Si copias frases de la novela, asegúrate de tener derecho a hacerlo y de citar a la autora en los créditos, según lo que fije el contrato.

### Una secuencia completa en un párrafo

Para ver cómo encaja todo, sigue un día del juego. Por la mañana, el jugador dispone de diez acciones. Gasta tres en empaquetar la cocina, una en atender la llamada de la compradora y dos en abrir la taza azul, que dispara un recuerdo y una frase. Al mediodía Teo llega con pan; la conversación depende de lo que el jugador haya leído. Por la tarde quedan cuatro acciones: visitar a Amparo consume tres, y leer el margen una. Al acabar el día, la hoja de la nevera sigue o no, según lo que Teo haya visto. La jornada entera se ha contado con decisiones, sin una sola escena obligada, y el jugador tiene motivos para pensar en lo que dejó sin hacer. Esa sensación de resto es, en este caso, el tema.

### Lo que no se debe convertir en juego

Hay materiales que no admiten ser premio ni puntuación. La muerte de Dani no puede tratarse como un desbloqueo, ni el duelo de Bruno como una barra que se llena. Si el juego otorga puntos por sacar una confesión a Amparo, transforma a una anciana que sufre en un objeto. Las reglas transmiten valores aunque no lo pretendan, de modo que conviene preguntarse qué enseña cada recompensa. Una buena regla en una historia de este tipo es que las acciones de cuidado cuesten y rindan menos que las de presión en el corto plazo, y se noten después.

## Ejemplo guiado

Vamos a diseñar la escena de la comida con Teo, partiendo del capítulo inventado en que él dice que la madre habría querido que Nora vendiera deprisa.

**Objetivo del jugador.** Averiguar si Teo sabe lo del aviso, sin perder su apoyo para la venta.

**Información disponible.** Depende de si leyó el margen. Si no lo leyó, la escena es solo sobre la venta.

**Opciones.** A) Preguntar directamente por el doce de octubre. B) Hablar de la madre y observar su reacción. C) Aceptar la comida y callar. D) Abrir la nevera para mirar la hoja de horas, visible para Teo.

**Consecuencias.** A: Teo se cierra, se va antes, confianza -2, y revela un detalle defensivo que solo quien leyó entenderá. B: Teo cuenta una versión donde nadie avisó; confianza 0; el jugador puede contrastarla luego. C: confianza +1; Teo ofrece gestionar la venta; en la fiesta, su apoyo pesa. D: Teo ve el gesto, nota que sospecha; a la noche siguiente, la hoja ya no está.

**Cuello.** Todas terminan con Teo recogiendo el plato; lo que cambia es el estado y un objeto del entorno.

**Fragmento de diálogo, ficticio.**

> TEO: Tu madre habría querido que no le dieras más vueltas.
>
> [1] «¿Más vueltas a qué?»
>
> [2] (Coger la taza azul y no decir nada.)
>
> [3] «Seguro. Ella siempre decidía deprisa.»

Si el jugador elige 2, la escena continúa en silencio: Teo mira la taza y dice «ya veremos». Ese gesto no es una opción neutra: es la forma del juego de permitir el silencio como acto.

**Qué se pierde.** La frase interior de Nora. Se recupera en una nota que se abre al inspeccionar la taza, solo si el jugador la coge. Quien no la coge no la lee; se acepta porque el dato esencial está en el diálogo.

**Qué podría fallar.** Que el jugador elija siempre C, por comodidad. Ese camino debe tener final digno y amargo, no un aviso de error. La historia de quien calla es también parte de la novela.

### Un segundo caso: la escena del archivo con Bruno

Bruno pide ayuda para buscar el parte del temporal. El objetivo del jugador es decidir si acompañarlo. Opciones: acompañar y señalar la página que lo delata; acompañar y esconder la página; no ir y enviar un mensaje; ir más tarde sola. Cada una cambia la relación. Si Nora esconde la página, el juego no lo comenta, pero una escena tres días después muestra a Bruno llevando una copia que consiguió por su cuenta y preguntando, sin enfado, si vio algo. La mentira no se castiga de inmediato; se hace pesar cuando el jugador debe contestar de nuevo, con el recuerdo de lo que hizo.

Fíjate en el diseño: la consecuencia es diferida, visible y conectada. Compara con una versión que dijera en pantalla «Bruno se ha enfadado»: daría la información y quitaría el peso, porque el jugador no lo descubre por sí mismo. La pérdida respecto de la novela es que Bruno gana iniciativa; el beneficio es que el jugador comprende que su silencio no detiene la búsqueda.

## Práctica

**Materiales.** Una escena con conflicto de una obra propia o de dominio público, fichas o una hoja, `mapa-decisiones.md`; opcionalmente una herramienta de texto interactivo.

**Tiempo.** Tres horas.

1. (20 min) Define el objetivo del jugador y el conflicto.
2. (30 min) Encuentra la mecánica: qué hace el personaje repetidamente.
3. (30 min) Escribe tres o cuatro opciones con costes distintos.
4. (40 min) Define estados y condiciones, y dibuja el mapa con ramas y cuellos.
5. (30 min) Prototipo de papel con una persona jugando.
6. (30 min) Corrige y anota qué se conserva y qué se transforma respecto de la fuente.

**Entregable.** `mapa-decisiones.md`: mapa, objetivo, consecuencias, tabla de estados y nota de la prueba.

### Guion del observador de la prueba

Para la prueba en papel, prepara una hoja con tres columnas: lo que el jugador dice en voz alta, lo que hace y lo que creías que haría. No ayudes ni corrijas. Al terminar, pregúntale qué cree que habría pasado si hubiera elegido otra cosa. Si no puede imaginarlo, las opciones no se percibían como distintas. Si contesta con una consecuencia que no habías diseñado y que te parece mejor, anótala: es una propuesta de diseño gratuita. Haz dos pruebas con personas distintas antes de decidir cambios estructurales, porque una sola reacción puede ser idiosincrasia.

### Cinco preguntas antes de prototipar

Antes de poner nada en fichas, contesta por escrito. ¿Qué acción repite el jugador y qué dice esa acción sobre la historia? ¿Cuál es la primera decisión con peso y qué tiene que saber para tomarla? ¿Qué consecuencia verá más tarde y cómo la reconocerá como suya? ¿Qué hará si no quiere hacer lo que la historia espera? ¿Qué parte de la novela nunca se convertirá en recompensa? Las respuestas caben en media página y evitan diseñar ramas antes de saber para qué sirven. Si alguna queda en blanco, vuelve al conflicto de la fuente y encuentra la relación que la conteste.

### Comparar con un juego que ya existe

Elige un juego narrativo que conozcas y aplica la tabla de estados a una de sus escenas: qué pudiste hacer, qué se registró y cuándo lo viste. No importa si no conoces su código; observa lo que el juego muestra. El ejercicio entrena el ojo para reconocer elecciones vacías y consecuencias diferidas, y te dará un vocabulario común con quien vaya a programar.

## Ejercicios

**1. Sin falsas opciones.** Audita tres decisiones de un juego que conozcas o inventes. *Criterio:* clasificas cada una en la matriz con razón. *Pista:* pregunta qué cambia una hora después.

**2. Mecánica de un libro.** Elige una novela y propón una mecánica que exprese su tema. *Criterio:* el jugador hace algo, no lee sobre ello. *Solución comentada:* un libro sobre la espera puede usar tiempo real y limitar acciones.

**3. Lo inesperado.** Escribe tres cosas que un jugador querrá hacer y tu respuesta. *Criterio:* cada una permite, redirige o declara con coste.

**4. Estado.** Crea una tabla de tres variables con condiciones. *Criterio:* cada variable se consulta al menos una vez.

**5. Cuello.** Une dos ramas en una escena que recuerde lo elegido. *Criterio:* la escena cambia al menos en una frase y un objeto.

### Auditoría de coherencia del estado

Antes de dar el mapa por bueno, recorre cada camino importante con la tabla de estados delante y busca tres cosas. Primero, frases que dan por sabido algo que ese jugador no vio. Segundo, personajes que actúan como si no hubiera pasado nada después de un hecho grave. Tercero, caminos sin salida donde el jugador no puede continuar. Las herramientas permiten comprobar condiciones, pero la coherencia de sentido solo la detecta una persona que sepa qué debería sentir cada personaje. Apunta los fallos con el camino exacto para poder reproducirlos.

### Cómo se entrega el trabajo a un equipo

El mapa de decisiones que entregues debe poder usarse sin ti. Incluye una leyenda con los nombres de las variables, un diagrama legible y, para cada escena, qué debe haber ocurrido antes para que aparezca. Indica qué partes son seguras y cuáles son hipótesis por probar. Si usas una herramienta con sintaxis propia, deja también una versión en texto corriente: las herramientas cambian, y quien herede el proyecto agradecerá poder leer la lógica sin instalar nada. Fecha cada versión del mapa y no sobrescribas la anterior sin guardarla.

### El texto de interfaz también cuenta

En un juego, las palabras de los menús, los botones y los avisos forman parte de la voz de la obra. Un botón que dice «Tirar» suena distinto de «Dejar en el contenedor», y la segunda opción puede ser más fiel a una protagonista que nunca llama a las cosas por su nombre. Un mensaje de sistema demasiado alegre tras una decisión grave rompe el tono que todo lo demás construyó. Haz una lista de las frases de interfaz y revísalas con el mismo criterio que los diálogos: ¿quién habla aquí, el juego o Nora?, ¿qué actitud tiene?, ¿se entiende sin contexto? Si la obra se traducirá, recuerda que los textos de botones tienen poco espacio y que en otro idioma pueden ser más largos; deja margen en el diseño y da a quien traduzca el contexto de cada uno. Este cuidado parece menor, pero es donde muchos jugadores notan que la historia y el sistema fueron escritos por personas que no hablaron entre sí.

Una última comprobación útil es leer en voz alta, seguidas, las frases que aparecen en una partida completa. Si la voz cambia sin motivo entre un botón, un diálogo y un aviso, el jugador lo percibirá como descuido, aunque no pueda decir dónde está el fallo ni quién escribió cada línea.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Película con caminar | Historia sin mecánica | Convierte conflicto en acción |
| Elecciones sin efecto | Ilusión de agencia | Reduce opciones y da consecuencia |
| Explosión de ramas | Sin estructura | Usa cuellos y estado |
| El jugador rompe la historia | No se previó la desobediencia | Permitir, redirigir o declarar |
| Dato clave en pieza opcional | Diseño de exploración incompleto | Duplica o hazlo obligatorio |
| Variables que nadie consulta | Exceso de registro | Borra o usa cada una |

El error más dañino es la elección vacía, porque enseña al jugador a no tomarse en serio ninguna. El segundo, el árbol inmanejable que se abandona a mitad de desarrollo.

## Autoevaluación

**1. ¿En qué se diferencia agencia de cantidad de opciones?**

<details><summary>Respuesta</summary>

La agencia es la percepción fundada de que las acciones tienen efectos; muchas opciones sin efecto no la producen.

</details>

**2. Menciona las tres historias de un juego.**

<details><summary>Respuesta</summary>

La contada, la vivida en las reglas y la emergente.

</details>

**3. ¿Cómo convertir el silencio en decisión?**

<details><summary>Respuesta</summary>

Ofreciendo callar o un gesto como opción con consecuencias, o como resultado de gastar tiempo en otra cosa.

</details>

**4. ¿Qué es un cuello de botella?**

<details><summary>Respuesta</summary>

Un punto donde las ramas se reúnen conservando memoria de lo elegido.

</details>

**5. ¿Qué respuestas hay ante lo inesperado?**

<details><summary>Respuesta</summary>

Permitir con coste, redirigir mediante el mundo o declarar el límite del personaje.

</details>

**6. ¿Por qué no poner un dato imprescindible en una pieza opcional?**

<details><summary>Respuesta</summary>

Porque algunos jugadores no lo verán y no entenderán la historia.

</details>

**7. ¿Qué descubre un prototipo de papel?**

<details><summary>Respuesta</summary>

Problemas de comprensión, opciones que faltan y consecuencias que no se perciben, antes de programar.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Agencia | agency | Percepción fundada de que las acciones propias tienen efecto |
| Mecánica | mechanic | Regla de acción y sus efectos |
| Ramificación | branching | Estructura de caminos según decisiones |
| Cuello de botella | bottleneck | Punto de reunión de ramas |
| Estado | state | Conjunto de valores que recuerdan lo ocurrido |
| Narrativa emergente | emergent narrative | Historia que surge de sucesos combinados por el jugador |
| Prototipo | prototype | Versión provisional para probar |
| Avatar | avatar | Personaje que el jugador controla |

## Evidencia y criterio de aceptación

El artefacto es `mapa-decisiones.md`: mapa de decisiones de una escena con ramas, consecuencias y objetivo.

Lista de verificación:

- El objetivo del jugador está escrito.
- Cada opción tiene un coste distinto.
- Hay consecuencias inmediatas y al menos una diferida.
- La estructura usa cuello o estado para contener el crecimiento.
- Se prevé una conducta inesperada.
- Se probó con una persona y se anota lo observado.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Agencia | Falsas opciones | Consecuencias visibles | Consecuencias coherentes y diferidas |
| Estructura | Árbol descontrolado | Ramas contenidas | Memoria de estado usada |
| Adaptación | Solo diálogos | Acciones del personaje | Mecánica que expresa el núcleo |

## Límites

La clase no enseña programación ni producción de videojuegos, cuyos procesos varían mucho por equipo y escala. No hay una única teoría de la narrativa en juegos; el debate sobre la relación entre reglas y relato es amplio.

Adaptar una obra protegida a un juego requiere derechos específicos, incluidos a veces merchandising y secuelas; depende de contrato y ley aplicable y no es asesoría legal. Si el juego recoge datos de jugadores, hay obligaciones de privacidad que dependen de la ley.

Si usas inteligencia artificial para generar diálogos o ramas, revisa coherencia de estados, evita texto que contradiga al personaje y declara el uso. Cuida accesibilidad: subtítulos, tamaño de texto, opciones de tiempo y color no como única señal.

### ¿Puede haber un final canónico?

Sí. Se puede declarar cuál corresponde a la novela y tratar los demás como variaciones legítimas del juego.

## Fuentes

- Janet Murray, *Hamlet on the Holodeck*. Respalda: la agencia como placer propio de la narrativa interactiva. (sugerida, no consultada en esta versión)
- Espen Aarseth, *Cybertext: Perspectives on Ergodic Literature*. Respalda: textos que exigen trabajo no trivial del lector. (sugerida, no consultada en esta versión)
- Jesper Juul, *Half-Real*. Respalda: la relación entre reglas y ficción en los videojuegos. (sugerida, no consultada en esta versión)
- Henry Jenkins, *Transmedia Storytelling 101* (https://henryjenkins.org/blog/2007/03/transmedia_storytelling_101.html). Respalda: los juegos como uno de los medios por los que puede extenderse un universo. (oficial, consultada el 2026-12-26)
- W3C, *Web Content Accessibility Guidelines 2.2* (https://www.w3.org/TR/WCAG22/). Respalda: criterios de accesibilidad aplicables a contenido digital. (oficial, consultada el 2026-12-26)

## Conexiones y siguiente paso

Te apoyas en «Narrativa interactiva y ramificada» y en «Adaptar no es copiar: fidelidad, transformación y medio». El bloque de guion desarrolla «Diseño narrativo de videojuegos» y «Narrativa interactiva: ramificación, estados y agencia».

El siguiente paso es «Libro a podcast y ficción sonora», donde desaparece la imagen y todo debe llegar por el oído.

---

<div align="center">

**[← Clase 45.07](../../45/07/README.md) · [📘 Bloque 45](../../../partes/45-adaptacion-transmedia-y-narrativa-multiformato.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 45.09 →](../../45/09/README.md)**

[⏮ Bloque 44](../../../partes/44-critica-y-teoria-literaria.md) · [Bloque 46 ⏭](../../../partes/46-guion-dramaturgia-y-escritura-audiovisual.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
