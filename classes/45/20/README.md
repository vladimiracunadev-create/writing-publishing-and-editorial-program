<div align="center">

# 📗 Clase 45.20 — Narrativa interactiva: ramificación, estados y agencia

**Bloque 45 · Guion, dramaturgia y escritura audiovisual · clase 20 de 24**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 45.19](../../45/19/README.md) · [📘 Bloque 45](../../../partes/45-guion-dramaturgia-y-escritura-audiovisual.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 45.21 →](../../45/21/README.md)**

[⏮ Bloque 44](../../../partes/44-adaptacion-transmedia-y-narrativa-multiformato.md) · [Bloque 46 ⏭](../../../partes/46-escena-pantalla-y-produccion-de-obras.md)

</div>

---

**Roles que más usan esta parte:** [Guionista de cine y televisión](../../../roles/guionista-cine-tv.md) · [Dramaturgo/a](../../../roles/dramaturgo.md) · [Guionista de cómic y novela gráfica](../../../roles/guionista-comic-novela-grafica.md) · [Diseñador/a narrativo de videojuegos](../../../roles/disenador-narrativo-videojuegos.md) · [Actor/actriz (teatro, cámara y adaptaciones)](../../../roles/actor-actriz.md) · [Director/a de teatro y cine](../../../roles/director-teatro-cine.md)

## Antes de empezar

En la clase anterior diseñaste una misión con estados y líneas condicionadas. Viste que el juego puede recordar y responder. Ahora te concentras en el corazón de la historia interactiva: las elecciones. Cuáles ofrecer, cómo recordarlas, qué devolver y cuánto cuesta cada camino. No necesitas saber programar. Necesitas orden y algo de aritmética.

El caso conductor es una aventura breve inventada, *El guía del paso*. La persona cruza un paso de montaña antes de la nevada acompañada por Nico, un guía que conoce el camino y que arrastra una deuda con un pueblo del otro lado. A lo largo del viaje decidirás si confías en él. Al final, la confianza cambia lo que él hace cuando el puente está roto.

Vas a producir un archivo llamado `ramificacion.md` con un diagrama de tres decisiones, los estados que usan, las escenas que cambian, los finales posibles y un recorrido de prueba de cada camino. Puedes escribir a mano, con tarjetas, o usar una herramienta de ficción interactiva de texto si ya conoces alguna.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Distinguir estructuras lineal, de botella, ramificada y modular, y elegir según la historia y los recursos.
2. Definir estados con nombres y valores claros y saber dónde se leen.
3. Escribir opciones distintas en intención y comprensibles antes de elegir.
4. Dar respuesta inmediata y consecuencia diferida a una decisión.
5. Calcular cuántas escenas únicas exige un diagrama.
6. Detectar falsas elecciones, callejones sin salida y estados imposibles.
7. Probar todos los caminos y registrar los fallos.

## Por qué importa

Las historias interactivas aparecen en videojuegos, libros en que se salta de página, ficción de texto, material educativo, simulaciones de formación y recorridos de museo. En todas, la promesa es la misma: lo que haces importa. Cumplirla cuesta trabajo, y romperla se nota. Quien descubre que dos opciones opuestas llevan a la misma frase deja de tomarse en serio las siguientes.

El oficio consiste en crear consecuencia percibida con un volumen de texto que alguien pueda escribir, probar y mantener. Eso es diseño, y también escritura.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Estructura | Forma en que se abren y cierran caminos | Decide el coste |
| Estado | Dato que recuerda lo elegido | Permite consecuencias lejanas |
| Opción | Texto de lo que se puede hacer | Debe anunciar una intención |
| Reacción | Respuesta inmediata | Confirma que se registró |
| Consecuencia diferida | Cambio posterior | Produce sensación de peso |
| Prueba de caminos | Recorrido exhaustivo | Evita contradicciones |

## La idea, paso a paso

### Qué hace interactiva a una historia

**Definición en contexto.** Una **historia interactiva** es aquella cuyo recorrido o significado depende en parte de acciones de quien la experimenta. La **ramificación** es la división del relato en caminos. La **agencia** es la capacidad percibida de actuar con sentido y ver el resultado de esa actuación. Janet Murray describió la agencia en los medios digitales como el placer de realizar acciones significativas y ver sus consecuencias.

Observa que la agencia es percibida. Puede haber muchas ramas y poca agencia, si la persona elige a ciegas y no entiende por qué pasó lo que pasó. Y puede haber un solo final y mucha agencia, si el modo de llegar es distinto y el final significa otra cosa.

**Ejemplo.** En el paso, puedes compartir tu comida con Nico o guardarla. Ambos caminos cruzan el mismo desfiladero, pero en uno él te cuenta por qué debe dinero y en el otro no. Cuando el puente está roto, tú sabes o no sabes a qué le tiene miedo. **Contraejemplo.** Eliges «ir por la izquierda» o «ir por la derecha» sin ninguna pista, y uno te mata. Elegiste, pero no decidiste nada.

### Qué es una buena elección

Una elección funciona cuando la persona puede anticipar algo, aunque no todo, y le cuesta. Tres condiciones ayudan. Las opciones se distinguen por **intención**: ayudar, desconfiar, callar. Hay **información** suficiente para preferir. Y hay **precio** en cada lado: elegir una cosa implica renunciar a algo.

Compara. «Sí / Claro / Por supuesto» son la misma opción. «Le das la mitad de tu pan / Lo guardas para el paso alto / Le preguntas cuándo comió» son tres maneras de ser. La tercera además no resuelve el dilema: lo aplaza, y eso también se puede registrar.

El texto de la opción es una promesa. Si dice «Bromeas sobre la deuda» y al elegirlo tu personaje insulta a Nico, la persona sentirá que la engañaste. Escribe la opción de modo que anuncie el tono de lo que vendrá.

Cuidado con la trampa de la opción obviamente correcta. Si una es bondadosa y gratis y la otra cruel y sin beneficio, casi nadie dudará. Haz que la desconfianza tenga razones: Nico miente en una cosa pequeña al comienzo.

### Antes de ramificar: qué pregunta sostiene la historia

Una historia interactiva necesita una pregunta central igual que una lineal. Si no la tienes, las ramas se convierten en anécdotas paralelas: una con lobos, otra con un puente, otra con un mercader, y ninguna habla con las demás. En el paso, la pregunta es si se puede caminar con alguien sin saber qué debe. Cada elección, por distinta que parezca, trata de eso.

La pregunta sirve de filtro. Cuando se te ocurra una rama atractiva, comprueba si responde o complica esa pregunta. Si no, guárdala para otra obra. Ahorra mucho trabajo y hace que los finales se entiendan como respuestas distintas a lo mismo, y no como lotería.

Decide también qué no cambiará nunca. Que llegará la nevada, que el puente está roto, que Nico conoce el camino. Esos hechos fijos son las columnas sobre las que puedes variar todo lo demás sin reconstruir el mundo en cada rama. Dan además a la persona una experiencia compartida: dos personas que jugaron distinto pueden hablar del mismo puente.

### Estructuras

La estructura **lineal** tiene un solo camino. No es interactiva en su recorrido, pero puede serlo en ritmo o en exploración. Es el punto de partida legítimo.

La estructura **ramificada**, o en árbol, abre un camino por cada opción. Es la más intuitiva y la más cara. Con dos opciones en cada decisión y sin volver a juntar, tres decisiones sucesivas producen ocho finales y catorce escenas después de la primera: dos tras la primera decisión, cuatro tras la segunda, ocho tras la tercera. Con cinco decisiones son treinta y dos finales. La persona que juega una vez ve una sola línea y no sabe cuánto escribiste.

La estructura de **botella**, a veces descrita como ramas que confluyen, abre caminos que vuelven a reunirse en escenas obligatorias. Se recuerda lo elegido mediante estados. El coste crece sumando y no multiplicando.

La estructura **modular** compone la historia con piezas independientes que se activan según condiciones: encuentros que pueden ocurrir en varios órdenes, conversaciones que aparecen si se cumple algo. Da mucha flexibilidad y exige cuidar que ninguna pieza suponga otra que quizá no ocurrió.

![Comparación entre la estructura de botella, la ramificada y la modular según el contenido que exigen y lo que ofrecen](../../../assets/diagramas/clases/45-20-1.svg)

La figura compara las tres estructuras con elecciones por coste y ofrecimiento. La conclusión que sostiene es que la botella suele ser el primer diseño sensato para un proyecto pequeño. Deja de valer cuando el tema es precisamente la divergencia radical, o cuando las piezas son tan cortas que el árbol se puede escribir entero.

Sam Kabo Ashwell y otras personas del mundo de la ficción interactiva han descrito varios patrones con nombres propios. No necesitas memorizarlos; observa que todos son modos de controlar cuánto se abre y cuándo se vuelve a cerrar.

### Estados y variables

Un **estado** es un dato que la historia guarda. Puede ser una bandera de sí o no (`compartio_pan`), un número (`confianza` de 0 a 3) o un valor entre varios (`rumor: no / oido / confirmado`).

Elige pocos y con nombres que describan lo que pasó o lo que alguien siente. Para cada estado escribe en una ficha: nombre, valores, dónde cambia, dónde se lee y qué se percibe. Si un estado nunca se lee, bórralo. Si se lee antes de poder cambiar, tienes un error.

Los números invitan a la precisión falsa. Una confianza de 0 a 100 no te dará más matices si solo escribes dos versiones. Usa tantos valores como respuestas distintas vayas a escribir. Decide también si la persona ve el número: mostrarlo convierte la relación en un marcador y cambia la experiencia.

### Cómo y cuándo preguntar

El momento de la elección importa tanto como las opciones. Si llega antes de que la persona conozca a Nico, decidirá por reflejo. Si llega después de una escena larga sin intervenir, se sentirá como un formulario. Una buena pauta es ofrecer una decisión cuando algo acaba de cambiar y hay dos cosas que la persona podría querer.

La frecuencia también cuenta. Opciones cada dos frases cansan y devalúan cada una. Largos tramos sin ninguna hacen olvidar que se puede actuar. Alterna decisiones pequeñas, que colorean el trato, con pocas decisiones mayores, y haz que las mayores se reconozcan: un silencio, una descripción más lenta, el guía que espera.

El límite de tiempo para elegir es un recurso fuerte, que crea urgencia y excluye a quien lee despacio o usa ayudas técnicas. Si lo usas, ofrece desactivarlo y haz que no elegir sea también un camino escrito, no un error.

### Registrar lo que no se elige

Callar, esperar y no volver son actos. En el paso, no preguntar por la deuda es distinto de haber dicho que no te importa, y conviene guardarlo de manera distinta si vas a escribir respuestas distintas. Cuando las juntes, asegúrate de que la frase posterior sirva a los dos: «nunca hablaron de ello» vale para ambos; «le dijiste que no te importaba» solo para uno.

Guarda hechos antes que juicios. `compartio_pan` es un hecho que puede leerse de varios modos más adelante. `es_generoso` es un juicio que te ata. Con hechos, la misma memoria permite que un personaje agradezca y otro desconfíe.

### Reacción y consecuencia

![Cinco momentos de una elección con consecuencia: preparar, ofrecer, registrar, mostrar de inmediato y cobrar más tarde](../../../assets/diagramas/clases/45-20-2.svg)

La figura muestra una elección en cinco momentos. Se ve que hay dos devoluciones, una inmediata y otra diferida. La conclusión es que sin la primera la persona duda de que se haya registrado, y sin la segunda la decisión parece cosmética. Deja de valer cuando la incertidumbre es el efecto buscado, como en decisiones cuyas consecuencias solo se entienden al final, aunque aun entonces conviene una señal mínima.

La reacción inmediata puede ser pequeña: Nico parte el pan en dos y guarda su mitad. La consecuencia diferida usa el estado: dos horas después, cuando tú tienes hambre, él saca esa mitad. Esa reaparición es la que hace memorable la elección, y es exactamente la siembra y el pago que aprendiste.

Haz que la persona pueda atribuir la consecuencia a su elección. Una frase como «Me acordé del pan» basta. No hace falta anunciar «tu decisión tuvo consecuencias».

### Falsas elecciones

Una **falsa elección** parece cambiar algo y no lo hace. Es un recurso legítimo cuando lo que varía es cómo te expresas y eso tiene valor, o cuando la historia trata de que no hay salida. Es un problema cuando la persona creyó estar decidiendo y lo descubre.

![Matriz de cuatro casos según si la elección cambia lo que ocurre y si cambia lo que significa](../../../assets/diagramas/clases/45-20-3.svg)

La figura cruza si cambian los hechos y si cambia el sentido. La conclusión es que las elecciones que cambian solo el sentido son las más rentables: mismo puente, misma caída de nieve, otra relación. Deja de valer si la persona espera explícitamente rutas distintas, como en una aventura de exploración.

### Sembrar para que la elección se entienda

La persona no puede elegir bien sobre lo que no sabe. Antes de la decisión del refugio, el camino ya debió mostrar tres indicios: Nico rehúsa pasar por la aldea de abajo, mira dos veces una carta y cambia de tema cuando nombras el dinero. Ninguno explica nada. Juntos hacen que preguntarle sea una opción con sentido y que callar también lo sea.

Los indicios deben aparecer en caminos obligados. Si uno vive en una rama opcional, hay personas que llegarán a la decisión sin él. En la botella esto es sencillo: se ponen en las escenas comunes, y las ramas solo añaden matices.

Después de la decisión, evita que el mundo dé una lección inmediata. Si al desconfiar Nico resulta ser un estafador, la desconfianza fue la respuesta correcta y el juego premió una adivinanza. Es más rico que ambas posturas tengan algo de razón y que los finales digan qué cuesta cada una.

### El coste

Antes de escribir, cuenta. Lista cada escena y cuántas versiones tiene. Una botella con tres decisiones, cada una con reacción de dos versiones y un final de dos versiones, puede exigir entre diez y quince piezas cortas. El árbol completo de tres decisiones pide catorce escenas después de la inicial, cada una escrita de principio a fin, y cuatro decisiones piden treinta.

Ese número tiene además un multiplicador: pruebas. Los caminos a recorrer son las combinaciones de estados, no las escenas. Tres estados de dos valores dan ocho combinaciones; con un cuarto, dieciséis. Cada estado que añades duplica lo que hay que verificar aunque casi no escribas texto nuevo.

Para reducirlo, haz que las escenas finales se compongan por piezas: un párrafo sobre el puente según la confianza, otro sobre el pueblo según la deuda. Cuida las costuras, porque dos párrafos correctos por separado pueden contradecirse juntos.

### Puntos sin retorno y errores de lógica

Hay fallos propios de este trabajo. Un **callejón sin salida** involuntario: la persona no puede avanzar porque le falta algo que ya no puede obtener. Un **estado imposible**: una línea exige que se haya hablado y no hablado. Un **bucle** sin salida: se vuelve a una escena que no ha cambiado. Una **referencia prematura**: se menciona lo que todavía no ocurrió en ese camino.

Se encuentran recorriendo. Haz una tabla con todas las combinaciones y sigue cada una leyendo en voz alta. Anota dónde algo suena raro. Si usas una herramienta, sus comprobaciones ayudan, pero no juzgan si una frase tiene sentido.

### Voz y memoria de la persona

Quien lee olvida. Si la consecuencia llega una hora después, recuerda el hecho en una línea. Si el diseño permite guardar y volver días más tarde, un resumen breve al regresar evita que las elecciones se vuelvan opacas.

Permite también no saber. Que Nico reaccione de un modo que no se entiende hasta después está bien si la explicación llega. La curiosidad es distinta de la arbitrariedad.

### Rehacer, guardar y volver atrás

En muchos medios la persona puede deshacer. En un libro basta con poner el dedo en la página anterior; en un juego, cargar una partida. Eso cambia la experiencia: si se puede probar todo, el precio de elegir se diluye. No es un defecto, pero conviene diseñar sabiendo que ocurrirá.

Tienes tres posturas. Permitir volver libremente y hacer que la segunda lectura descubra cosas nuevas, como un indicio que solo se entiende conociendo el final. Limitar el retorno a puntos concretos, que se anuncian. O hacer irreversible una sola decisión central y decirlo antes. La irreversibilidad sin aviso suele sentirse como trampa.

La segunda lectura es una oportunidad de escritura. Una frase de Nico en el desfiladero, «los puentes aguantan menos de lo que parece», es un comentario cualquiera la primera vez y una confesión la segunda. Ese tipo de doble sentido premia al que vuelve sin exigir ramas nuevas.

### Cuánto saber del sistema

Decide qué se muestra de la maquinaria. Puedes mostrar un medidor de confianza, con lo que la relación se vuelve algo que optimizar. Puedes mostrar avisos como «Nico recordará esto», que confirman el registro y también anuncian cuáles decisiones importan, de modo que las otras pierden peso. O puedes no mostrar nada y confiar en que las reacciones hablen.

No hay una respuesta correcta. Pregunta qué quieres que la persona haga: calcular o convivir. En una simulación de entrenamiento, donde se busca que alguien aprenda de sus decisiones, mostrar el efecto y explicarlo al final puede ser lo honrado. En una historia sobre la confianza, verla como número la destruye.

### Lo modular en la práctica

Si eliges una estructura modular, cada pieza necesita una ficha propia con la condición para aparecer, los estados que lee, los que modifica y si puede repetirse. Escribe una pieza de respaldo para cuando ninguna cumpla sus condiciones, o la persona verá un vacío. Ordena las piezas por prioridad: si varias pueden activarse, cuál gana.

La ventaja es que puedes añadir una escena sin tocar las demás. El riesgo es que nadie ha leído nunca todas las secuencias posibles. Revisa que cada pieza se sostenga sola, que no dé por hecho un encuentro que no está en su condición y que la suma conserve una curva, es decir, que las piezas tardías solo aparezcan tarde. Un contador de etapa sencillo suele bastar.

### Cuando las elecciones tratan de temas delicados

Ofrecer a alguien la opción de hacer daño, denunciar, mentir o abandonar es pedirle que actúe, no solo que mire. Eso intensifica. Decide qué quieres que se entienda y evita premiar la crueldad por descuido. Si la historia trata violencia, autolesión u otros temas que pueden afectar, avisa antes y ofrece salida.

### Coherencia de los personajes a través de las ramas

Un riesgo frecuente es que un personaje sea una persona distinta en cada camino: generoso cuando confías, mezquino cuando no. Eso convierte tus elecciones en interruptores de carácter. Es más creíble que Nico siga siendo el mismo y que cambie lo que se atreve a mostrar. En el camino de desconfianza sigue preocupado por la mujer a quien debe; simplemente no la nombra.

Escribe una hoja con lo que es verdad de él en todos los caminos: su deuda, su miedo al hielo, su costumbre de contar los pasos en voz baja. Las ramas revelan u ocultan esas verdades, pero no las inventan. Al revisar, lee solo sus líneas en cada combinación y pregunta si suenan a la misma persona.

Lo mismo vale para el mundo. Si en una rama el pueblo está habitado y en otra abandonado, más vale que haya una causa que la persona haya podido provocar. De lo contrario parecerá que hay dos mundos y la elección no cambió la historia, sino el escenario.

### Escribir las escenas

Cada pieza debe leerse bien viniendo de cualquiera de sus entradas. Empieza por lo que es común y añade lo que varía en párrafos separados. No abuses de frases que se arman con variables dentro («Nico está `[animo]`»), que producen errores de concordancia y suenan a formulario.

Escribe las opciones en la misma persona y tiempo verbal. Mantén su longitud pareja para que ninguna destaque por forma. Y conserva la intención de los personajes: que Nico confíe no lo convierte en otra persona.

### De la prosa al diagrama y de vuelta

Trabaja en dos direcciones. Primero escribe de corrido una versión lineal de la historia, la que te parece mejor; después marca en ella los tres momentos en que la persona podría querer otra cosa y abre allí las ramas. Este orden asegura que exista un relato sólido antes de dividirlo. Luego, con el diagrama hecho, vuelve a la prosa y lee cada camino completo: el diagrama muestra la lógica, pero solo la lectura muestra si la voz se sostiene.

## Ejemplo guiado

Todo lo que sigue es ficticio.

### Primer diagrama

Tres decisiones: compartir pan o no; preguntar por la deuda o no; seguir o descansar. Cada una abre dos caminos separados. Total: ocho finales, con su propio puente, clima y diálogo. Al calcular se ve que la persona verá una octava parte y que hay que escribir catorce escenas completas.

### Segundo diagrama

Se convierte en botella con tres estados:

- `pan: compartido / guardado`
- `deuda: ignorada / preguntada`
- `ritmo: rapido / con_pausa`

Escenas obligatorias: salida, desfiladero, refugio, puente. Cada decisión está antes de una de ellas y la reacción ocurre en la misma escena.

| Escena | Cambia según | Qué se percibe |
| --- | --- | --- |
| Desfiladero | pan | Nico camina delante o a tu lado |
| Refugio | pan, deuda | Cuenta o no lo que debe; ofrece su mitad |
| Puente | deuda, ritmo | Hay luz o no; conoces o no el nombre de quien espera |
| Final | confianza calculada | Nico cruza primero con la cuerda o se vuelve |

La confianza no se guarda como cuarto dato: se calcula. Es alta si compartiste el pan y preguntaste por la deuda, o si preguntaste y descansaron juntos.

### Las opciones del refugio

> Le preguntas a quién le debe.
> Le dices que las deudas ajenas no son asunto tuyo.
> Avivas el fuego y esperas.

La tercera no es evasiva: si antes compartiste el pan, él habla solo. Si lo guardaste, calla, y esa diferencia se nota.

### Dos finales

*Confianza alta.* Nico ata la cuerda a su cintura y cruza el tablón primero. Desde el otro lado dice el nombre de la mujer a quien debe, y te pide que, si algo pasa, se lo digas tú.

*Confianza baja.* Nico señala un sendero largo por el fondo de la quebrada. Dice que es seguro y se despide. No sabes si es cierto. La nieve empieza.

El segundo final no castiga con muerte ni explica la culpa. Deja la duda, que es consecuencia de no haber querido saber.

### El recorrido de prueba

Ocho combinaciones. En la combinación `guardado, preguntada, rapido`, la escena del puente hace decir a Nico «como te conté en el refugio», pero en ese camino no contó nada: se cortó antes. Se sustituye la frase por una versión que depende de si habló. Ese fallo era invisible leyendo solo el camino que el autor imagina primero.

### Caso 2: una rama que se come el proyecto

Supón que a mitad de la escritura aparece una idea: si desconfías, puedes volver al pueblo de partida y vivir allí otra historia con la hermana de Nico. Es atractiva y ya llevas cuatro escenas.

Haz las cuentas. La rama necesita sus propios estados, al menos un final y todas las comprobaciones cruzadas con los tres datos que ya existen. No comparte ninguna escena con el resto, así que no hay piezas reutilizables. Además responde a otra pregunta, la de si se puede abandonar un viaje, y no a la de caminar con alguien sin saber qué debe.

La solución es convertirla en un final breve: si en el desfiladero decides volver, una escena corta muestra a la hermana preguntando si él cruzó. No contestas. Se termina allí. Conserva la posibilidad y le da peso, con una fracción del trabajo. La historia de la hermana se anota para otra obra.

Esta clase de recorte es la más frecuente en proyectos interactivos y la más difícil, porque la rama que sobra suele ser la recién escrita. Decide el alcance antes, ponlo en el documento y revísalo cada vez que quieras añadir una decisión.

### Una tabla de recorridos que se lee

Para cada combinación escribe una línea con los valores de los estados, las variantes que se activan, el final y una columna de observaciones. Numera las combinaciones. Cuando cambies un texto, sabrás cuáles volver a recorrer. Si hay demasiadas para hacerlo a mano, es una señal de que el diseño excede tus recursos, o de que varios estados no se leen juntos y puedes separar sus pruebas.

Añade una columna con lo que la persona probablemente cree que habría pasado al elegir otra cosa. Si en varias líneas la respuesta es «nada», hay elecciones que no se perciben.

## Práctica

Reserva unas cinco horas.

**Paso 1, núcleo (30 minutos).** Define la relación o el dilema central y el final que cambia según él.

**Paso 2, decisiones (40 minutos).** Tres decisiones con opciones de intenciones distintas y precio en cada una.

**Paso 3, estados (30 minutos).** Ficha de cada estado: valores, dónde cambia, dónde se lee, qué se percibe.

**Paso 4, diagrama (30 minutos).** Dibuja escenas como cajas y decisiones como flechas. Elige botella salvo que tengas una razón.

**Paso 5, escritura (90 minutos).** Escribe las escenas con sus variantes, breves.

**Paso 6, conteo y combinaciones (30 minutos).** Cuenta piezas y combinaciones y decide si el alcance es razonable.

**Paso 7, prueba (50 minutos).** Recorre todas las combinaciones y pide a una persona que juegue una sin ayuda. Pregúntale qué cree que habría cambiado de haber elegido otra cosa.

Entrega `ramificacion.md` con diagrama, estados, textos, tabla de recorridos y fallos corregidos.

### Lectura del recorrido como lector

Lee de corrido el camino que menos te gusta, sin saltar, como alguien que solo verá ese. Pregúntate si es una historia completa, con inicio, cambio y cierre. Un camino secundario que parece el resto de otro, con frases sueltas y un final apurado, revela que se escribió por obligación. Dale lo que le falta o quítalo: la persona no sabrá que era el secundario, solo que su historia fue pobre.

### Ensayo en voz alta

Juega una partida con alguien leyendo en voz alta las escenas y diciendo las opciones como si hablara el guía. Donde la persona tarde en contestar, mira si duda porque le importa o porque no entiende. Donde conteste antes de que termines, la elección era demasiado fácil. Anota ambas cosas junto al número de la combinación y úsalas para reescribir las opciones antes de tocar el diagrama. Esta lectura descubre además frases que se leen bien y suenan artificiales dichas.

## Ejercicios

### 1. Opciones con intención

Reescribe «aceptar / aceptar con dudas / decir que sí» como tres opciones distintas.

**Criterio de aceptación:** cada una tiene un precio. **Pista:** piensa en qué se compromete con cada una.

### 2. Contar el árbol

Calcula escenas y finales para cuatro decisiones binarias sin confluencia y propón una botella equivalente.

**Criterio de aceptación:** el cálculo es correcto y la botella conserva lo importante. **Solución comentada:** hay dieciséis finales y treinta escenas después de la inicial.

### 3. Pago diferido

Diseña una elección de la primera escena que reaparezca en la última con un objeto.

**Criterio de aceptación:** la persona puede atribuir el efecto a su elección.

### 4. Estado sin uso

Revisa tus fichas y elimina o da función a cada estado que no se lea.

**Criterio de aceptación:** ningún dato sin lectura ni lectura sin dato.

### 5. Falsa elección honrada

Escribe una escena donde las opciones no cambien los hechos y aun así valga la pena elegir.

**Criterio de aceptación:** cada opción revela algo distinto de quien elige.

### 6. Cazar fallos

Intercambia tu diagrama con otra persona, o revisa uno tuyo una semana después, buscando callejones y referencias prematuras.

**Criterio de aceptación:** se recorre cada combinación y se registra el resultado.

Deja registrado al final de tu archivo lo que no probaste. Si una combinación quedó sin recorrer, escríbelo con su número. Quien continúe el trabajo, o tú dentro de un mes, sabrá dónde buscar el primer fallo sin suponer que todo está verificado.

Cuando corrijas un fallo, vuelve a recorrer las combinaciones que comparten ese texto, no solo la que lo mostró. Una frase ajustada para un camino puede quedar rara en otro que también la usa.

Anota junto a cada corrección la fecha y el número de combinación que la reveló, para saber qué volver a probar.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Las opciones dan igual | No hay efecto percibido | Añade reacción inmediata y un pago |
| Nadie duda al elegir | Una opción es gratis y buena | Pon precio y razones en ambos lados |
| El proyecto no se termina | Árbol sin confluencia | Pasa a botella y calcula antes |
| Personajes que recuerdan lo no ocurrido | Referencias sin condición | Recorre cada combinación |
| La persona se queda sin avanzar | Requisito que ya no puede cumplirse | Ofrece otro camino o impide perderlo |
| La consecuencia parece castigo arbitrario | No había información para anticipar | Siembra indicios antes de la decisión |

Los más graves son los dos últimos: atrapan y frustran. El más común es el primero, y suele venir de haber escrito las opciones antes de saber qué cambiarían.

## Autoevaluación

**1. ¿Más ramas significa más agencia?**

<details><summary>Respuesta</summary>

No. La agencia depende de que se entienda la elección y se perciba su efecto.

</details>

**2. ¿Qué ventaja tiene la botella?**

<details><summary>Respuesta</summary>

Las ramas confluyen y el coste crece sumando, mientras los estados conservan la memoria de lo elegido.

</details>

**3. ¿Qué datos anotas de un estado?**

<details><summary>Respuesta</summary>

Nombre, valores, dónde cambia, dónde se lee y qué se percibe.

</details>

**4. ¿Cuántos finales dan tres decisiones binarias sin confluencia?**

<details><summary>Respuesta</summary>

Ocho, con catorce escenas posteriores a la inicial.

</details>

**5. ¿Cuándo es aceptable una falsa elección?**

<details><summary>Respuesta</summary>

Cuando permite expresarse de modo significativo o cuando la ausencia de salida es el tema, sin engañar sobre sus efectos.

</details>

**6. ¿Para qué la reacción inmediata?**

<details><summary>Respuesta</summary>

Para que se sepa que la elección se registró, antes de la consecuencia mayor.

</details>

**7. ¿Qué es una referencia prematura?**

<details><summary>Respuesta</summary>

Un texto que da por ocurrido algo que no pasó en ese camino. Se detecta recorriendo combinaciones.

</details>

**8. ¿Por qué calcular una variable en vez de guardarla?**

<details><summary>Respuesta</summary>

Porque evita incoherencias entre el dato derivado y los que lo originan y reduce lo que hay que verificar.

</details>

**9. ¿Qué pasa al añadir un estado binario más?**

<details><summary>Respuesta</summary>

Se duplican las combinaciones posibles que conviene probar, aunque se escriba poco texto nuevo.

</details>

**10. ¿Qué diferencia hay entre guardar hechos y guardar juicios?**

<details><summary>Respuesta</summary>

Un hecho, como haber compartido el pan, puede leerse de varias maneras más adelante y permite que distintos personajes reaccionen distinto. Un juicio, como ser generoso, fija una sola interpretación y limita lo que puedes escribir después. Cuando necesites un juicio, puedes calcularlo a partir de los hechos en el momento de usarlo, y así evitas que ambos se contradigan.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Ramificación | Branching | División del relato en caminos según elecciones |
| Agencia | Agency | Capacidad percibida de actuar con sentido y ver resultados |
| Estado | State | Dato guardado que condiciona lo que sigue |
| Bandera | Flag | Estado de dos valores |
| Botella | Branch and bottleneck | Estructura con ramas que confluyen en puntos obligatorios |
| Modular | Storylet or modular | Piezas que se activan según condiciones |
| Falsa elección | False choice | Opciones sin efecto real presentadas como distintas |
| Callejón sin salida | Soft lock | Situación que impide avanzar sin que se quisiera |
| Consecuencia diferida | Delayed consequence | Efecto que aparece mucho después de la elección |
| Recorrido de prueba | Playthrough | Ejecución de un camino completo para verificarlo |

Un último error es probar solo tú. Conoces la intención de cada opción y eliges como autor. Una persona ajena entiende las opciones de otra manera, y en esa diferencia están los fallos de redacción que ninguna tabla detecta: opciones que parecen iguales, indicios que nadie vio o finales que se leen como premio y castigo cuando querías otra cosa.

## Evidencia y criterio de aceptación

La evidencia es `ramificacion.md`: diagrama con tres decisiones, estados, textos, finales y tabla de recorridos.

- Las opciones se distinguen por intención y precio.
- Cada estado cambia y se lee.
- Hay reacción inmediata y al menos un pago diferido.
- Ninguna combinación contiene referencias imposibles.
- El conteo de piezas está anotado.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Ramas sin efecto, estados sin usar o caminos sin probar |
| Suficiente | Diagrama coherente, tres decisiones con consecuencia y finales probados |
| Sólido | Además, estructura acotada, pagos memorables y prueba externa que confirma la agencia percibida |

## Límites

No enseña a programar ni a usar una herramienta concreta, y no cubre sistemas generativos, simulaciones complejas ni diseño de juegos con economías. Las herramientas de ficción interactiva y sus funciones cambian; verifica su documentación vigente.

Los derechos sobre obras interactivas, y sobre adaptaciones de libros o juegos, dependen de la ley aplicable y de los contratos; no es asesoría legal. En accesibilidad, las opciones deben poder elegirse con teclado y lector de pantalla, sin depender de rapidez, color o sonido, y con la posibilidad de revisar lo leído. Si usas inteligencia artificial para proponer variantes, revisa cada una contra los estados, porque tiende a inventar hechos no ocurridos, y declara su uso.

### ¿Cuántos finales debería tener?

Los que puedas escribir bien y que digan cosas distintas. Dos finales cuidados valen más que ocho que se parecen.

### ¿Sirve esto para un libro impreso?

Sí. Las páginas reemplazan a los saltos y los estados son más difíciles de recordar, así que suelen resolverse con objetos anotados por el lector o con menos memoria.

## Fuentes

- Janet H. Murray, *Hamlet en la holocubierta*. Qué respalda: la noción de agencia en narrativa digital (sugerida, no consultada en esta versión).
- Sam Kabo Ashwell, «Standard Patterns in Choice-Based Games». Qué respalda: la descripción de patrones de ramificación (sugerida, no consultada en esta versión).
- Emily Short, escritos sobre ficción interactiva y narrativa basada en fragmentos. Qué respalda: las estructuras modulares y el diseño de elecciones (sugerida, no consultada en esta versión).
- Marie-Laure Ryan, *Narrative as Virtual Reality*. Qué respalda: la reflexión sobre interactividad e inmersión (sugerida, no consultada en esta versión).
- Espen Aarseth, *Cybertext*. Qué respalda: el estudio de textos cuyo recorrido exige trabajo del lector (sugerida, no consultada en esta versión).
- Carolyn Handler Miller, *Digital Storytelling*. Qué respalda: la práctica de historias interactivas en distintos medios (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Continúa Diseño narrativo de videojuegos, del que toma los estados, y retoma la siembra y el pago vistos en el guion de cine. Se vincula con Producción transmedia: coordinación de medios, donde distintas piezas deben mantener coherencia.

El siguiente paso es Reescrituras, notas de producción y desarrollo. Con textos para varios medios en la mano, aprenderás a recibir comentarios, separar problema y solución y ordenar versiones. La tabla de recorridos de `ramificacion.md` es ya un modo de revisar con método.

---

<div align="center">

**[← Clase 45.19](../../45/19/README.md) · [📘 Bloque 45](../../../partes/45-guion-dramaturgia-y-escritura-audiovisual.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 45.21 →](../../45/21/README.md)**

[⏮ Bloque 44](../../../partes/44-adaptacion-transmedia-y-narrativa-multiformato.md) · [Bloque 46 ⏭](../../../partes/46-escena-pantalla-y-produccion-de-obras.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
