<div align="center">

# 📗 Clase 14.31 — Atlas de tradiciones, textos y movimientos

**Bloque 14 · Literatura mundial y tradiciones · clase 31 de 32**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 14.30](../../14/30/README.md) · [📘 Bloque 14](../../../partes/14-literatura-mundial-y-tradiciones.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 14.32 →](../../14/32/README.md)**

[⏮ Bloque 13](../../../partes/13-autores-obras-y-escuelas.md) · [Bloque 15 ⏭](../../../partes/15-la-biblia-y-los-textos-sagrados-como-objeto-historico-litera.md)

</div>

---

## Antes de empezar

Has recorrido el bloque entero: tradiciones orales y antiguas, literaturas de Asia, África, Europa y América, movimientos y géneros, literatura infantil, especulativa y digital, traducción y premios. Cada clase te dejó una ficha o un análisis. Ahora tienes muchas piezas y ningún lugar donde verlas juntas.

El caso conductor es inventado. Julia Lagos dirige un taller de lectura para adultos y quiere planificar dos años de sesiones. Tiene carpetas con apuntes de todo tipo. Cuando alguien le pregunta qué podrían leer de tradiciones con fuerte componente oral, o qué tienen disponible en español de una región, tarda media hora en encontrarlo. Además, al juntar sus notas descubre que de Europa tiene páginas y de otras regiones una línea.

Vas a producir un atlas propio de al menos diez tradiciones, con campos comunes y fuentes: `atlas-tradiciones.csv`, acompañado de `atlas-guia.md`.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Definir qué cuenta como una fila del atlas y justificar la unidad elegida.
2. Diseñar campos comunes con definiciones y valores que permitan comparar y filtrar.
3. Registrar fuentes, fechas de consulta y grado de certeza de cada dato.
4. Detectar jerarquías implícitas en el orden, el lenguaje y los huecos.
5. Consultar el atlas para responder preguntas concretas sin concluir más de lo que permite.
6. Mantenerlo con un registro de cambios y una revisión planificada.

## Por qué importa

El conocimiento que no puedes recuperar pesa poco al decidir. Cuando programes un curso, propongas una colección, informes sobre una obra o busques antecedentes para tu escritura, necesitarás saber qué hay, dónde y con qué seguridad.

Un atlas también hace visible tu propio sesgo. Las casillas vacías no se pueden disimular como se disimulan en un texto corrido. Esa incomodidad es útil: muestra qué no has leído y dónde tus fuentes miran desde un solo sitio.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Unidad de registro | Define qué es una fila | Evita mezclar países, lenguas y movimientos |
| Campos comunes | Las mismas preguntas para cada fila | Permite comparar |
| Vocabulario controlado | Valores acordados | Hace fiables los filtros |
| Fuentes y fecha | Cada dato es rastreable | Permite corregir |
| Jerarquías implícitas | Orden, etiquetas y extensión desigual | Sesgan sin decirlo |

## La idea, paso a paso

### Qué es un atlas aquí

Un atlas geográfico no es el territorio. Elige una proyección, una escala y unos nombres, y con esas decisiones hace útiles unas cosas y deforma otras. El tuyo hará lo mismo con la literatura. No pretende contenerla: pretende ayudarte a orientarte y a saber por dónde seguir.

Técnicamente será una tabla. Cada fila es una unidad y cada columna responde a la misma pregunta para todas. Puede vivir en una hoja de cálculo, en un archivo de valores separados por comas o en una base de datos sencilla. La herramienta importa menos que las decisiones previas. Una hoja de cálculo permite ordenar y filtrar, se abre en casi cualquier computador y, exportada a un formato de texto, resiste el paso del tiempo mejor que un diseño elaborado en una aplicación particular.

El atlas no sustituye las fichas largas que ya hiciste. Las indexa. Una fila dice en pocas palabras lo esencial y señala dónde está el desarrollo.

### Del montón de apuntes al instrumento

![Secuencia de seis pasos para construir un atlas de tradiciones: preguntas de uso, campos, vocabulario, filas con fuente, revisión y mantenimiento](../../../assets/diagramas/clases/14-31-1.svg)

La secuencia ordena el trabajo de modo que las decisiones caras se tomen antes de tener muchas filas. Primero las preguntas, porque justifican cada columna; después los campos y sus valores; luego las filas, ya con fuente; al final la revisión y el mantenimiento. La conclusión que sostiene es que un atlas se diseña antes de llenarse. Deja de valer como camino de un solo sentido: al probar con tres filas descubrirás que un campo está mal definido y volverás al segundo paso. Ese regreso es parte del método, y sale mucho más barato con tres filas que con treinta.

Fíjate en lo que distingue este instrumento de una carpeta de apuntes. En los apuntes, cada tema tiene la forma que le dio el día en que lo escribiste: de una tradición anotaste fechas, de otra una impresión, de una tercera una lista de autores. Todo eso es valioso y nada se puede poner lado a lado. El atlas te obliga a preguntar lo mismo a todas, y esa obligación produce descubrimientos modestos pero reales: que no sabes en qué lengua circuló cierta obra, que nunca anotaste quién la tradujo, que de dos tradiciones que creías conocer no puedes nombrar una sola obra posterior a cierto siglo.

### La unidad de registro

La primera decisión es la más importante y la que más se salta. ¿Qué es una fila? Si escribes en filas sucesivas «Japón», «poesía árabe clásica», «Romanticismo» y «ciencia ficción», has mezclado un país, una tradición lingüística y genérica, un movimiento y un género. Ya no puedes comparar: la pregunta «¿en qué lengua?» tiene respuestas de naturaleza distinta en cada una.

Una **tradición** es, para este trabajo, un conjunto de obras y prácticas unidas por una transmisión: lenguas, formas, maestros, lectores, instituciones o referencias compartidas a lo largo del tiempo. No es lo mismo que un Estado. Muchas literaturas atraviesan fronteras, como la escrita en español, y muchos países contienen varias tradiciones en distintas lenguas. Un **movimiento** es un conjunto más acotado de autores y propuestas en un periodo. Un **género** es una familia de formas que puede aparecer en muchas tradiciones.

La solución práctica es elegir una unidad para las filas y usar columnas para lo demás. Te propongo que cada fila sea una tradición delimitada por lengua o área y periodo, por ejemplo «poesía clásica en lengua persa» o «narrativa en lengua mapuche y bilingüe contemporánea», y que movimientos y géneros vayan en sus propios campos. Si prefieres filas de movimientos, es legítimo, siempre que todas lo sean. Cuando quieras ambos niveles, haz dos hojas enlazadas por un identificador.

El tamaño de la unidad es otra decisión. «Literatura africana» en una sola fila junta cientos de lenguas y lo que has visto en la clase correspondiente debería impedírtelo. «Literatura asiática» tiene el mismo problema. Un indicio de que la unidad es demasiado grande es que en la casilla de lengua quieras escribir «varias», y en la de soporte, «todos». Divide. El contraejemplo es atomizar: una fila por autor convierte el atlas en catálogo.

### Casos que ponen a prueba la unidad

Ninguna definición resiste sin casos difíciles, así que conviene resolver algunos por adelantado y escribir en la guía qué hiciste.

El primer caso es la **lengua repartida entre muchos países**. La literatura en español, en árabe, en inglés o en portugués cruza fronteras y océanos. Una sola fila para todo lo escrito en español no distingue nada. Puedes dividir por periodo y área, por ejemplo «narrativa en español del Caribe en el siglo veinte», siempre que declares que el área es una orientación y que autores y libros circulan entre filas.

El segundo es el **país con varias lenguas**. India, Suiza, Perú o Sudáfrica contienen literaturas distintas, con públicos y transmisiones propias. Una fila por Estado las funde y suele dejar visible solo la de la lengua con más presencia editorial.

El tercero es la **tradición sin nombre de país**: la de una diáspora, la de una comunidad religiosa o la de un pueblo cuyo territorio cruza fronteras actuales. Si la unidad fuera el país, no habría dónde ponerla. Esta es una razón fuerte para preferir lengua, comunidad de transmisión y periodo.

El cuarto es el **autor que pertenece a varias**. Quien escribe en una segunda lengua, o desde el exilio, puede figurar entre las obras de entrada de dos filas. No es un error. Anota en ambas la relación y evita contar la obra dos veces si algún día haces conteos.

Cuando un caso no encaje, no fuerces la tabla en silencio. Escribe la excepción, la razón y la fecha. Quien consulte el atlas, incluido tú dentro de un año, sabrá que fue una decisión y no un descuido.

### Los campos

Un campo merece existir si responde a una pregunta que vas a hacer. Parte de las preguntas. Julia quiere saber: qué puedo leer en español, qué viene de la oralidad, qué es breve para una sesión, qué obras sirven de entrada, qué épocas estamos descuidando. De ahí salen campos.

Un conjunto razonable para empezar es este: identificador; nombre de la tradición; lengua o lenguas; área, entendida como orientación y no como frontera; periodo; soporte y transmisión, es decir, oral, manuscrito, impreso, digital o combinaciones; géneros principales; obras de entrada; disponibilidad en español; relaciones con otras filas; fuentes; fecha de consulta; certeza; y notas. No todos son obligatorios, y menos es mejor que campos que nadie llenará.

Cada campo necesita una **definición escrita** en `atlas-guia.md`. «Periodo» puede significar el origen, el momento de fijación por escrito o la época de las obras elegidas. Si no lo defines, unas filas dirán una cosa y otras otra, y al ordenar obtendrás tonterías. Para los textos antiguos, registra por separado la composición aproximada y los testimonios conservados cuando lo sepas, y usa «siglo» o rango en vez de un año inventado.

Las **obras de entrada** son dos o tres que recomiendas para empezar, no «las mejores». La distinción importa: se eligen por accesibilidad y representatividad relativa, y la columna de notas dice por qué.

### Vocabulario controlado

Si en una fila escribes «oral», en otra «oralidad», en otra «tradición hablada» y en otra «cantos», filtrar no sirve. Un **vocabulario controlado** es la lista de valores permitidos para un campo, con su definición. Para soporte podría ser: oral, manuscrito, impreso, digital, escénico. Cuando una fila tiene varios, sepáralos siempre con el mismo signo, por ejemplo punto y coma.

No controles lo que debe ser libre. Las notas, las relaciones explicadas y los matices necesitan prosa. La regla: lo que quieras filtrar o contar, controlado; lo que quieras leer, libre.

Los nombres propios también se controlan. Elige una forma para cada autor, obra y lengua, y anota variantes. Las transliteraciones de nombres chinos, árabes, rusos o sánscritos tienen más de un sistema, y buscar solo una grafía hace creer que algo no está. Las lenguas se nombran como las nombran sus hablantes cuando hay una forma asentada en español, y puedes añadir el código de una norma internacional de lenguas, como ISO 639, si el atlas va a cruzarse con otros datos.

Los **identificadores** son nombres cortos y estables, como `T001`. Las relaciones apuntan a ellos y no se rompen si cambias un título.

### Fuentes, fecha y certeza

Cada afirmación que puede ser falsa necesita un camino de vuelta. En un atlas pequeño basta una columna de fuentes con referencias abreviadas y una hoja aparte con la referencia completa. Anota la fecha de consulta: los catálogos cambian, las ediciones se agotan, las páginas desaparecen.

Distingue clases de fuente. Una edición crítica o un estudio especializado respalda datos sobre una tradición. Una enciclopedia seria orienta. La página de una editorial documenta que un libro existe y se vende, no su importancia. Una respuesta de un asistente de IA no es fuente: puede ser una pista para buscar.

![Cuatro cuadrantes que clasifican los datos del atlas según estén verificados o no y según sean estables o discutidos](../../../assets/diagramas/clases/14-31-3.svg)

La matriz cruza verificación y disputa y dice qué hacer con cada combinación. Sostiene que no basta con marcar verdadero o falso: hay datos comprobados que siguen siendo discutidos, como la datación de ciertos textos antiguos o la autoría de obras tradicionales. Deja de valer si se usa como etiqueta permanente. Un dato «pendiente» debe tener quién lo revisará y cuándo, y uno «estable» puede dejar de serlo con nuevas investigaciones.

En tu tabla, el campo de certeza puede tener cuatro valores que correspondan a los cuadrantes: confirmado, discutido, pendiente, retirado. Cuando un solo campo de una fila sea dudoso y el resto no, dilo en la nota con el nombre del campo.

### Disponibilidad en español: un campo que exige cuidado

De todos los campos, este es el que más decisiones prácticas apoya y el que antes caduca. «Disponible» puede significar que alguna vez se tradujo, que hay una edición a la venta, que está en una biblioteca a la que puedes ir o que existe una versión de uso libre en línea. Son cuatro respuestas distintas a cuatro necesidades distintas.

Define cuál registras. Para un taller como el de Julia, lo útil es que las personas puedan conseguir el texto, así que conviene anotar dónde: biblioteca, librería o acceso abierto, con la edición concreta, el nombre de quien tradujo y la fecha de la comprobación. Si la obra se tradujo desde una lengua intermedia y consta, anótalo también.

Recuerda lo que viste al estudiar la circulación: que no localices una traducción puede deberse a tu catálogo, a una grafía distinta del nombre o a un título español muy alejado del original. Antes de escribir `no localizada`, busca por autor con varias grafías y por título original, y apunta dónde buscaste. Esa nota permite a otra persona continuar la búsqueda donde tú la dejaste.

### Jerarquías que se cuelan

![Comparación entre una lista que ordena tradiciones por importancia y un atlas que las describe con campos comunes y declara sus huecos](../../../assets/diagramas/clases/14-31-2.svg)

La comparación muestra dos modos de organizar lo mismo. La lista con rango coloca unas tradiciones como origen y modelo y otras al final. El atlas hace las mismas preguntas a todas y deja que el orden cambie según la consulta. La figura sostiene que la estructura puede tratar con paridad aunque tus conocimientos sean desiguales. Deja de valer si crees que una tabla es neutral por ser tabla: la elección de columnas también privilegia, y una columna como «premio Nobel» favorecería sin remedio a unas lenguas y épocas.

Revisa estas señales. El **orden de las filas**: si siempre empiezas por Grecia y terminas en los pueblos originarios, sugieres una escalera. Ordena por identificador y filtra según la pregunta. El **lenguaje**: «prehistoria literaria», «primitivo», «periférico» o «exótico» juzgan sin argumentar. El **calendario**: periodos como «Edad Media» o «Renacimiento» nacen de la historia europea y aplicados a China o a Mesoamérica confunden; usa fechas o las periodizaciones propias, explicadas. La **extensión**: si unas filas tienen ocho obras y otras una, el lector inferirá riqueza cuando quizá mide tu lectura. La **mirada**: describir una tradición solo por su influencia en otra la convierte en apéndice.

Los **huecos** se declaran. Una casilla vacía puede querer decir que no existe, que no lo sabes, que no se ha traducido o que no aplica. Usa valores distintos: `no consta`, `sin traducción localizada`, `no aplica`. «No encontré traducción al español en los catálogos consultados» es verdadero y útil; «no está traducido» es mucho más fuerte y raramente lo puedes demostrar.

### Relaciones e influencias

La columna de relaciones es la más tentadora y la más arriesgada. Parecido no es influencia. Dos tradiciones pueden tener poesía de amor, relatos de diluvio o formas breves sin haberse conocido. Para registrar influencia necesitas un canal: una traducción fechada, un viaje, una escuela, una cita explícita, un testimonio. Define tipos de relación: influencia documentada, contacto sin influencia demostrada, semejanza observada. Escribe la dirección y recuerda que muchas veces es mutua.

### Consultar y no solo llenar

Un atlas se prueba preguntándole. ¿Qué tradiciones de transmisión oral tienen obras disponibles en español? Filtras por soporte y disponibilidad. ¿Qué periodos están vacíos? Ordenas por fecha de inicio. ¿Qué lenguas aparecen una sola vez? Cuentas.

Cuidado con lo que respondes. Si de doce filas siete son europeas, puedes decir que tu atlas tiene esa distribución. No puedes decir que Europa produjo más literatura. El atlas mide tu registro. Cada conclusión debe empezar, al menos para ti, por «en lo que he registrado».

Si una pregunta importante no se puede responder, falta un campo o un valor. Añádelo y decide si rellenarás las filas antiguas: un campo a medias produce filtros engañosos.

### Que otra persona pueda usarlo

La prueba más exigente de un atlas es que alguien que no lo construyó lo consulte sin ti. Para eso sirve `atlas-guia.md`. Debe decir en la primera pantalla para qué es el atlas, qué es una fila, qué cubre y qué no, cómo se leen las marcas de certeza y los vacíos, y a quién avisar de un error. Después vienen las definiciones de campo y los vocabularios.

Añade dos o tres consultas resueltas como ejemplo. «Para hallar tradiciones de transmisión oral con texto disponible, filtra el campo de soporte por oral y el de disponibilidad por verificada» enseña más que un párrafo sobre la filosofía del proyecto. Incluye también un ejemplo de lo que no se puede preguntar: el atlas no sabe cuál tradición es más rica ni cuál influyó más en general, y conviene que lo diga él mismo.

Presta atención a la lectura en distintos dispositivos. Una tabla de catorce columnas es incómoda en un teléfono. Puedes ofrecer, además de la tabla completa, una vista con identificador, nombre, lengua y disponibilidad, y dejar el resto para quien quiera profundizar. La vista se genera a partir de los mismos datos; si la copias a mano, pronto tendrás dos verdades distintas.

Por último, piensa en quién aparece descrito. Si el atlas incluye tradiciones de comunidades vivas, una persona de esa comunidad podría leer tu fila. Pregúntate si reconocería la descripción, si las obras de entrada son las que ella señalaría y si has presentado como pasado algo que sigue ocurriendo. Cuando puedas recibir su corrección, hazlo, y registra quién la propuso solo si quiere que conste.

### Mantenerlo vivo

Un atlas sin fecha envejece en silencio. Guarda un registro de cambios con fecha, fila, qué cambió y por qué. Programa una revisión, por ejemplo cada seis meses: enlaces, ediciones disponibles, datos pendientes. Conserva una versión en formato de texto, además de la hoja cómoda, y copias en más de un lugar. Si lo compartes, indica licencia, cómo proponer correcciones y que las obras citadas conservan sus propios derechos.

### Géneros y formas sin molde único

La columna de géneros parece inocente y esconde decisiones. Palabras como «novela», «lírica» o «drama» vienen de una tradición crítica concreta. Aplicadas sin cuidado, convierten un relato cantado con danza en «poesía» y descartan lo demás, o llaman «cuento» a una narración que una comunidad considera historia verdadera. La solución no es prohibirte las palabras generales, porque sin ellas no podrías filtrar nada. Consiste en usar dos campos.

En el primero, controlado, pones una familia amplia que sirva para buscar: narrativa, poesía, teatro o representación, prosa de ideas, formas mixtas. En el segundo, libre, escribes el nombre que la forma tiene en su tradición y una explicación de una línea. Así puedes encontrar todas las formas narrativas y, al abrir la fila, saber que cada una tiene reglas, ocasiones y nombres propios. Si una forma no cabe en ninguna familia, usa formas mixtas y explícalo; si eso ocurre con muchas filas, tu lista de familias necesita revisión.

El contraejemplo es un campo con treinta géneros muy finos, cada uno usado una sola vez. Parece preciso y no permite ninguna consulta. La precisión vive en la prosa y la comparación en los valores compartidos, y el atlas necesita ambas cosas.

### Preguntas frecuentes

**¿Diez filas no son muy pocas?** Son suficientes para probar el diseño. Es mejor corregir los campos con diez que con doscientas.

**¿Puedo usar datos de una enciclopedia en línea?** Como orientación y punto de partida, verificando lo importante en otra fuente y anotando la fecha.

**¿Qué hago con tradiciones que no quieren ser catalogadas?** Respeta lo que las comunidades piden sobre relatos restringidos. Puedes registrar que existe una tradición y que ciertos materiales no son públicos, sin reproducirlos.

## Ejemplo guiado

El atlas de Julia y sus decisiones son ficticios. Los datos de tradiciones que aparecen en la muestra son generales y tendrías que verificarlos en tus propias fuentes antes de usarlos.

**Primer intento.** Julia pega sus apuntes en una tabla:

| Nombre | Época | Lo importante |
| --- | --- | --- |
| Grecia | Antigua | Origen de la literatura |
| Japón | Haiku | Poemas cortos |
| África | Siempre | Oralidad |
| Ciencia ficción | Moderna | Liu Cixin, etc. |

Los problemas saltan cuando se mira con las herramientas de la clase. Las filas son un país antiguo, un país, un continente y un género. «Origen de la literatura» es falso como afirmación general: hay escritura literaria anterior en Mesopotamia y Egipto. «Haiku» no es una época. «Siempre» no permite ordenar, y reducir un continente a la oralidad borra sus literaturas escritas. No hay fuentes.

**Preguntas de uso.** Julia escribe tres: qué podemos leer en una sesión de dos horas; qué hay disponible en español; qué formas de transmisión hemos visitado.

**Unidad.** Una fila por tradición delimitada por lengua y periodo.

**Muestra revisada:**

| id | Tradición | Lengua | Periodo | Soporte | Géneros | Entrada | Certeza |
| --- | --- | --- | --- | --- | --- | --- | --- |
| T001 | Poesía griega arcaica | griego antiguo | aprox. siglos VIII a VI a. C. | oral; manuscrito | épica; lírica | Odisea; fragmentos de Safo | discutido (datación) |
| T002 | Haikai y haiku japonés | japonés | desde el siglo XVII | manuscrito; impreso | poesía breve | Bashō, selección | confirmado |
| T003 | Relato oral yoruba y sus reelaboraciones escritas | yoruba; inglés | contemporáneo, con raíces anteriores | oral; impreso | relato; novela | Tutuola, «El bebedor de vino de palma» | pendiente (edición en español) |

Fíjate en las decisiones. La fila T001 no llama a Grecia origen de nada. La T002 usa «desde el siglo XVII» para la etapa que le interesa y anota que el término «haiku» se generalizó más tarde, con Masaoka Shiki a finales del siglo XIX. La T003 sustituye «África» por algo delimitado y marca que aún no ha verificado una edición.

El género «ciencia ficción» sale de las filas y entra en la columna de géneros de las tradiciones donde aparezca.

**Consulta de prueba.** Julia filtra por lírica y poesía breve para una sesión corta y obtiene dos filas. Intenta filtrar por disponibilidad en español y descubre que no creó el campo, aunque era una de sus tres preguntas. Lo añade, con los valores `verificada`, `no localizada` y `sin revisar`, y lo rellena en todas las filas antes de seguir.

**Revisión de huecos.** Con diez filas, ve que ninguna corresponde a tradiciones de Oceanía y que solo una está escrita originalmente por mujeres como foco declarado. No rellena con nombres al azar. Anota el hueco en la guía y planifica dos lecturas de investigación.

Antes, Julia tenía una tabla que confirmaba lo que ya creía. Después tiene un instrumento que le dice qué no sabe.

### Segunda muestra: responder con límites

Julia usa el atlas ya corregido para contestar una petición del grupo: «queremos leer algo que venga de la voz». Filtra por soporte oral y por disponibilidad verificada. Supongamos que aparecen dos filas. Su primera respuesta fue: «Solo hay dos tradiciones orales con textos en español».

La frase afirma algo sobre el mundo a partir de una tabla de diez filas. La versión corregida dice: «En las tradiciones que he registrado, dos tienen transmisión oral y una edición en español que he podido comprobar. Hay otra en la que todavía no he buscado lo suficiente». Después propone las dos obras, indica qué se sabe sobre quién narró y quién transcribió, y apunta como tarea revisar la tercera. El grupo recibe una respuesta útil y sabe qué queda pendiente.

## Práctica

Taller de construcción del atlas. Tiempo aproximado: cuatro horas, que conviene repartir en dos sesiones. Materiales: tus fichas del bloque, una hoja de cálculo, acceso a un catálogo de biblioteca y un editor de texto.

**Paso 1 (20 minutos). Preguntas.** Escribe cinco preguntas que querrás hacer al atlas. Entregable: inicio de `atlas-guia.md`.

**Paso 2 (25 minutos). Unidad y campos.** Define la fila y entre diez y catorce campos, cada uno con definición y ejemplo.

**Paso 3 (20 minutos). Vocabularios.** Fija los valores de soporte, disponibilidad, certeza y tipo de relación, y la regla para valores múltiples.

**Paso 4 (30 minutos). Prueba con tres filas.** Elige tres tradiciones muy distintas. Lo que no encaje te dirá qué corregir.

**Paso 5 (90 minutos). Completar.** Llega al menos a diez tradiciones de no menos de cuatro áreas, con al menos una oral o de fuerte raíz oral, una antigua, una contemporánea y una en lengua originaria. Cada fila con dos fuentes cuando sea posible y fecha de consulta. Entregable: `atlas-tradiciones.csv`.

**Paso 6 (30 minutos). Consultar.** Responde tus cinco preguntas usando filtros y escribe cada respuesta con su límite. Entregable: `consultas.md`.

**Paso 7 (25 minutos). Auditar.** Revisa orden, lenguaje, calendario, extensión y huecos. Comprueba cinco datos al azar en sus fuentes. Inicia el registro de cambios. Añade la declaración de uso de IA.

Si guardas en formato de valores separados por comas, comprueba que los acentos se vean bien al volver a abrir el archivo, usando codificación UTF-8.

## Ejercicios

**Ejercicio 1. Ordenar la mezcla.** Clasifica como tradición, movimiento, género o país: «Modernismo hispanoamericano», «soneto», «Perú», «poesía quechua». Criterio: justificas cada una y propones cómo registrarla. Pista: algunas pueden funcionar de dos maneras según tu definición; dilo.

**Ejercicio 2. Definir un campo.** Redacta la definición de «periodo» de modo que dos personas llenen igual la fila de un texto antiguo de transmisión larga. Criterio: distingue composición, fijación y testimonios. Solución comentada: dos campos, inicio y fin aproximados de composición, y una nota para manuscritos.

**Ejercicio 3. Limpiar valores.** Convierte «oralidad, hablado, cantos, libro, impresos, web» en un vocabulario. Criterio: cada valor antiguo tiene destino y los nuevos están definidos.

**Ejercicio 4. Semejanza o influencia.** Elige dos filas con un tema común y decide el tipo de relación. Criterio: si afirmas influencia, muestras el canal; si no, la llamas semejanza.

**Ejercicio 5. Cazar la jerarquía.** Reescribe: «Antes de la llegada de la escritura europea, estos pueblos no tenían literatura, solo mitos». Criterio: describe formas de transmisión sin negar ni idealizar y evita «solo».

**Ejercicio 6. Prueba con otra persona.** Pide a alguien que responda una de tus preguntas con el atlas y la guía, sin tu ayuda. Criterio: registras dónde dudó y haces al menos una corrección de diseño.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Filas de países, géneros y movimientos mezclados | Unidad sin definir | Elegir una y llevar lo demás a columnas |
| Los filtros omiten filas | Valores escritos de varias formas | Vocabulario controlado |
| No se sabe de dónde salió un dato | Fuente no registrada al escribir | Anotar fuente y fecha en el momento |
| Casillas vacías ambiguas | Un solo vacío para todo | Distinguir no consta, no aplica y no localizado |
| Se concluye sobre la literatura mundial | Se confunde registro con realidad | Empezar por «en lo registrado» |
| El atlas crece y nadie lo corrige | Sin mantenimiento | Registro de cambios y fecha de revisión |

Los más graves son la unidad confusa y la fuente ausente. El primero obliga a rehacer la tabla cuando ya es grande. El segundo es irreparable en la práctica: seis meses después no recuerdas de dónde salió una fecha y tienes que buscarla de nuevo o borrarla.

## Autoevaluación

**1. ¿Por qué definir la unidad antes de llenar?**

<details><summary>Respuesta</summary>

Porque las columnas solo permiten comparar si las filas son del mismo tipo. Mezclar países, géneros y movimientos hace que las respuestas no sean equivalentes.

</details>

**2. ¿Cómo sabes que una fila es demasiado amplia?**

<details><summary>Respuesta</summary>

Cuando varios campos solo admiten «varias» o «todos», y la descripción ya no distingue nada.

</details>

**3. ¿Para qué sirve un identificador estable?**

<details><summary>Respuesta</summary>

Para que las relaciones y referencias sigan funcionando aunque cambie el nombre de una fila.

</details>

**4. ¿Qué diferencia hay entre «no consta» y «no existe»?**

<details><summary>Respuesta</summary>

El primero informa sobre el límite de lo consultado; el segundo afirma algo sobre el mundo y exige mucha más prueba.

</details>

**5. ¿Por qué puede ser problemática una columna de premios?**

<details><summary>Respuesta</summary>

Porque los premios son recientes y con ámbitos limitados; usarlos como criterio común penaliza tradiciones antiguas, orales o de lenguas poco consideradas.

</details>

**6. ¿Cuándo registras una influencia?**

<details><summary>Respuesta</summary>

Cuando hay un canal documentado, como traducciones, viajes, escuelas o citas. Sin él, se registra semejanza o contacto.

</details>

**7. ¿Qué puedes concluir si la mayoría de tus filas son de una región?**

<details><summary>Respuesta</summary>

Que tu registro está concentrado allí, lo que conviene declarar y corregir; nada sobre la cantidad o el valor de las literaturas.

</details>

**8. ¿Por qué conservar una versión en formato de texto?**

<details><summary>Respuesta</summary>

Porque puede abrirse con muchas herramientas y depende menos de una aplicación concreta, lo que facilita conservarla y revisar cambios.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Atlas | Atlas | Aquí, tabla consultable de tradiciones con campos comunes |
| Registro o fila | Record | Cada unidad descrita en la tabla |
| Campo | Field | Columna que responde una misma pregunta para todas las filas |
| Vocabulario controlado | Controlled vocabulary | Lista de valores permitidos y definidos para un campo |
| Identificador | Identifier | Código estable que señala una fila |
| Metadatos | Metadata | Datos que describen otros datos u obras |
| Procedencia | Provenance | Origen y camino de un dato o documento |
| Valores separados por comas | Comma-separated values | Formato de texto sencillo para tablas |
| Registro de cambios | Changelog | Lista fechada de modificaciones y motivos |
| Jerarquía implícita | Implicit hierarchy | Orden de importancia sugerido sin argumentarlo |

## Evidencia y criterio de aceptación

El artefacto es `atlas-tradiciones.csv` con `atlas-guia.md` y `consultas.md`.

Lista de verificación:

- Al menos diez tradiciones con la misma unidad de registro.
- Campos definidos en la guía y vocabularios cerrados.
- Fuentes y fecha de consulta en cada fila.
- Certeza marcada y disputas anotadas.
- Huecos diferenciados y declarados.
- Cinco consultas respondidas con su límite.
- Auditoría de jerarquías y registro de cambios.
- Declaración de uso de IA.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Lista de nombres sin unidad, campos ni fuentes |
| Suficiente | Diez filas comparables, fuentes y consultas que funcionan |
| Sólido | Además, gestiona incertidumbre, justifica relaciones, corrige sesgos detectados y otra persona puede usarlo |

## Límites

Un atlas simplifica. No comunica la experiencia de leer una obra, ni la complejidad de una tradición, que requiere estudio, a menudo de la lengua. Sus divisiones son discutibles y deben poder cambiar.

Las grafías, periodizaciones y nombres de lenguas y pueblos varían; prefiere los usos respetuosos y documenta tus elecciones. Sobre materiales comunitarios, atiende a permisos y restricciones.

La IA puede proponer campos o detectar inconsistencias, pero no debe llenar filas sin verificación: inventa obras, fechas y traducciones con apariencia convincente. Declara qué hizo.

Si compartes el atlas, revisa las licencias de cualquier dato copiado de bases ajenas; no es asesoría legal. En accesibilidad, usa encabezados claros, no codifiques información solo con color, evita celdas combinadas y ofrece la versión en texto.

Tampoco decide por ti qué leer. Ofrece caminos y muestra lo que sabes de cada uno; la elección sigue dependiendo de las personas, del tiempo disponible y de la conversación que quieran tener. Un atlas bien hecho puede incluso sugerir lo contrario de la comodidad: entrar por la fila de la que menos sabes, aceptar que la primera sesión sea de preguntas y volver después a la tabla para corregir lo que la lectura haya desmentido.

## Fuentes

- David Damrosch, «How to Read World Literature». Qué respalda: orientaciones para comparar tradiciones sin reducirlas (ficha confirmada: https://doi.org/10.1002/9781444304596; consultada el 2026-12-27; contenido no consultado).
- The Norton Anthology of World Literature. Qué respalda: un panorama de obras y contextos, con su propia selección, que conviene tratar como tal (ficha confirmada: https://openlibrary.org/works/OL16299410W; consultada el 2026-12-27; contenido no consultado).
- Organización Internacional de Normalización, norma ISO 639 de códigos de lenguas. Qué respalda: la codificación de lenguas (oficial; verificada: https://www.loc.gov/standards/iso639-2/; consultada el 2026-12-27; página de la agencia de la parte 2 de la norma; el texto de ISO no se consultó).
- Consorcio Unicode, documentación sobre la codificación de caracteres. Qué respalda: el uso de UTF-8 para grafías diversas (oficial; verificada: https://www.unicode.org/faq/utf_bom.html; consultada el 2026-12-27).
- UNESCO, información sobre patrimonio cultural inmaterial y tradiciones orales. Qué respalda: el enfoque sobre transmisión y comunidades (verificada: https://ich.unesco.org/en/oral-traditions-and-expressions-00053; consultada el 2026-12-27).
- Catálogos de bibliotecas nacionales. Qué respalda: existencia y datos de ediciones y traducciones concretas (verificada: https://catalogue.bnf.fr/; consultada el 2026-12-27; catálogo de la Biblioteca Nacional de Francia como ejemplo).

## Conexiones y siguiente paso

El atlas indexa las fichas de todo el bloque y se apoya en las de Autores, obras y escuelas. Retoma la traducción para el campo de disponibilidad y los debates sobre canon para la auditoría de jerarquías.

El siguiente paso es «Proyecto: mapa comparado de dos tradiciones». Elegirás dos filas de tu atlas y las desplegarás con profundidad: línea de tiempo, obras, relaciones y hallazgos.

---

<div align="center">

**[← Clase 14.30](../../14/30/README.md) · [📘 Bloque 14](../../../partes/14-literatura-mundial-y-tradiciones.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 14.32 →](../../14/32/README.md)**

[⏮ Bloque 13](../../../partes/13-autores-obras-y-escuelas.md) · [Bloque 15 ⏭](../../../partes/15-la-biblia-y-los-textos-sagrados-como-objeto-historico-litera.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
