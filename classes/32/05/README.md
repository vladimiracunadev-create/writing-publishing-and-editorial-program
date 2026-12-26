<div align="center">

# 📗 Clase 32.05 — Consistencia con IA

**Bloque 32 · IA aplicada al ecosistema editorial · clase 5 de 26**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 32.04](../../32/04/README.md) · [📘 Bloque 32](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 32.06 →](../../32/06/README.md)**

[⏮ Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [Bloque 33 ⏭](../../../partes/33-investigacion-y-documentacion.md)

</div>

---

**Roles que más usan esta parte:** [Especialista en IA editorial](../../../roles/especialista-ia-editorial.md)

## Antes de empezar

Vienes de Investigación con IA, donde comprobabas afirmaciones contra el mundo. Ahora vas a comprobar un texto contra sí mismo. Si cursaste Corrección y edición profesional, conoces la hoja de estilo: el documento donde se decide cómo se escribe cada cosa en un libro. Y de las clases anteriores del bloque traes dos prevenciones: una herramienta puede decir que revisó algo que no tenía delante, y un texto muy largo puede no caber entero en lo que procesa.

El caso es ficticio. Elena Quiroga lleva tres años con una novela familiar de unas noventa mil palabras. Dos lectoras le han dicho lo mismo: «Amalia tenía los ojos verdes y luego eran castaños». Elena ha releído el manuscrito tantas veces que ya no ve nada: su memoria corrige al pasar. Decide probar un asistente para rastrear incoherencias. En la primera respuesta recibe doce hallazgos. Cuatro son ciertos, cinco son falsas alarmas y tres citan frases que no están en la novela. El color de los ojos, que sí cambia en el capítulo doce, no aparece.

El artefacto de la clase es `informe-consistencia.md`: un informe sobre un texto largo con los hallazgos confirmados, los falsos positivos y lo que la herramienta no vio.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Clasificar las incoherencias en grafía, datos, cronología y voz.
2. Construir una hoja de hechos y estilo que sirva de referencia para la comparación.
3. Elegir entre búsqueda de texto, lectura humana y modelo según el tipo de fallo.
4. Pedir hallazgos verificables, con cita literal y ubicación.
5. Distinguir error, variación intencionada y falso positivo.
6. Estimar qué se le escapa a una revisión sembrando errores conocidos.
7. Entregar un informe que otra persona pueda revisar y aplicar.

## Por qué importa

El lector de un libro largo lleva la cuenta aunque no se lo proponga. Cuando un personaje cambia de edad sin que pase el tiempo, o un pueblo está a media hora en un capítulo y a tres en otro, deja de atender a la historia y empieza a vigilar al autor. En un manual, dos nombres para el mismo botón hacen que alguien busque un segundo botón que no existe. En un ensayo, una sigla desarrollada de dos maneras siembra la duda sobre todo lo demás.

Comprobarlo a mano es laborioso porque exige recordar, a la vez, miles de pequeños datos separados por cientos de páginas. Es una tarea en la que las máquinas tienen ventajas reales: no se aburren y pueden recorrer el texto muchas veces. Pero tienen desventajas que no se ven a simple vista: omiten sin avisar, marcan como error lo que es voluntario y pueden citar lo que no está. Si entregas el resultado como si fuera una revisión completa, el autor bajará la guardia justo donde queda trabajo.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Hoja de hechos | Fija la referencia contra la que comparar | Sin ella no se sabe cuál de dos versiones es la buena |
| Búsqueda literal | Encuentra cadenas exactas | Es fiable y barata para grafías |
| Modelo de lenguaje | Relaciona menciones con distintas palabras | Útil para rasgos; no exhaustivo |
| Falso positivo | Marca variación legítima | Aceptarlo a ciegas introduce errores |
| Omisión | No avisa de lo que no vio | El silencio no es un aprobado |
| Siembra | Errores conocidos puestos a propósito | Permite estimar la cobertura |

## La idea, paso a paso

### Qué es la consistencia y cuándo es obligatoria

**Consistencia** es que el texto respete las decisiones que ha tomado: si una calle se llama de una manera, se llama así siempre; si un personaje tiene cuarenta años en marzo, no tiene treinta y cinco en abril. No significa uniformidad. Un narrador puede llamar «mi madre» y «Amalia» a la misma persona según el momento, y eso es un efecto. Un personaje puede mentir sobre su edad. Una variación es un fallo cuando contradice algo que el texto quiere sostener y el lector no tiene modo de explicarla.

Esa definición tiene una consecuencia incómoda para cualquier herramienta: decidir si algo es un fallo exige saber lo que el texto quiere. Una máquina puede señalar que dos frases no encajan. Que sea un error depende de la intención, del género y de lo que viene después.

### Los cuatro niveles

![Capas desde la grafía de una palabra hasta la lógica del mundo narrado, cada una más difícil de comprobar que la anterior](../../../assets/diagramas/clases/32-05-3.svg)

Las capas ordenan los tipos de incoherencia desde el más mecánico hasta el más interpretativo. Sostienen una decisión práctica: usa procedimientos distintos para niveles distintos y confía menos en la automatización cuanto más arriba estés. La figura deja de valer si se entiende como una escala de gravedad: un nombre mal escrito en la cubierta es un fallo de la primera capa y puede ser el más grave del libro.

En la **grafía** entran nombres propios (Quiroga, Quirga), términos (red social, red-social), mayúsculas en cargos, cifras escritas con letras o con números, comillas y cursivas. En los **datos**, edades, fechas, colores de ojos, parentescos, precios, unidades y distancias. En la **cronología y las causas**, el orden de los hechos, la duración de los viajes, las estaciones, los embarazos, quién puede saber qué y cuándo. En **voz y mundo**, el registro de cada personaje, el tiempo verbal del narrador, lo que la magia permite en una fantasía o las reglas de un método en un libro práctico.

### La hoja de hechos y estilo

Antes de buscar errores, necesitas saber qué es correcto. La **hoja de estilo** recoge decisiones de escritura; la **hoja de hechos**, a veces llamada biblia en narrativa, recoge datos del contenido: personajes con su edad y rasgos, lugares, parentescos, fechas clave, objetos que reaparecen.

La hoja la decide la persona autora o editora. Puedes pedir a la herramienta un borrador a partir del texto, y es útil, porque enumerar menciones es laborioso. Pero ese borrador hereda las contradicciones: si el texto dice verdes en el capítulo tres y castaños en el doce, la herramienta puede anotar un solo color sin avisar del otro, o anotar el primero que vio. Pide expresamente «todas las menciones de cada rasgo, con su capítulo y la frase exacta, sin unificar», y decide tú después.

Una entrada útil tiene esta forma: Amalia Ferrán; hermana mayor de Bruno; 1948; ojos verdes (decidido); menciones en capítulos 1, 3, 7 y 12; cojea de la pierna izquierda desde la caída del capítulo 5. El «desde» es importante: muchos datos valen a partir de un momento.

### Qué herramienta para qué fallo

No todo pide inteligencia artificial.

La **búsqueda literal** del procesador de textos es exacta: si buscas «Quirga», aparecen todas. Para grafías conocidas es la mejor opción, y con comodines o expresiones regulares alcanza patrones como cifras seguidas de unidades. No entiende sinónimos ni pronombres.

Los **listados de frecuencia** y las herramientas de concordancia muestran todas las formas de una palabra y ayudan a descubrir variantes que no sospechabas, como un nombre escrito de dos maneras.

El **modelo de lenguaje** puede relacionar menciones que no comparten palabras: «sus ojos», «la mirada verde», «aquellas pupilas pardas». Es donde aporta algo nuevo. A cambio, no garantiza haber recorrido todo ni haber atendido por igual a cada parte.

La **lectura humana** es la única que juzga intención. Una correctora nota que el cambio de tratamiento entre dos hermanos es deliberado porque entiende la escena.

Una revisión sensata combina las cuatro y deja al modelo la tarea de proponer candidatos.

### Textos largos y trozos

Un manuscrito de novela puede exceder lo que un producto procesa de una vez, o caber y recibir una atención desigual. Si lo partes en capítulos y revisas cada uno por separado, ninguna pasada ve a la vez el capítulo tres y el doce, que es justo lo que necesitas comparar.

La solución es cambiar el objeto de la comparación. Primera pasada, capítulo por capítulo: extraer menciones de rasgos, fechas y lugares, con cita literal. Segunda pasada: comparar la tabla reunida, que es pequeña, contra la hoja de hechos. Así la comparación entre capítulos lejanos ocurre sobre datos y no sobre noventa mil palabras. La pasada de extracción puede omitir menciones, por lo que conviene contrastar con búsquedas de las palabras clave («ojos», «años», nombres).

Verifica siempre que el archivo llegó entero. Una prueba barata: pide que copie la primera y la última frase de la parte entregada y cotéjalas.

### Pedir hallazgos que se puedan comprobar

Un hallazgo sin ubicación no sirve. Pide un formato fijo: número, tipo, cita literal de cada pasaje en conflicto, capítulo, explicación en una línea y grado de duda. Pide también que no corrija nada, solo señale. Y que diga qué partes no pudo revisar.

Una instrucción posible:

> Revisa los capítulos adjuntos solo en busca de contradicciones sobre los personajes de esta hoja. Para cada una, copia literalmente las dos frases, di el capítulo y explica el conflicto. No propongas cambios ni reescribas. Si una diferencia puede ser intencionada, dilo.

La cita literal es el control. Buscas cada cita en el archivo; si no aparece tal cual, el hallazgo se descarta y bajas la confianza en el resto de esa tanda. Este paso lleva segundos por hallazgo y caza las frases inventadas que aparecieron en el caso de Elena.

### Cronología: el nivel que más falla

El tiempo narrativo casi nunca está escrito en fechas. «Al domingo siguiente», «cuando ya habían recogido la uva», «tenía la misma edad que su hija ahora». Reconstruirlo exige inferencias encadenadas, y un error en una desplaza las demás.

Construye una **línea de tiempo** propia: una fila por acontecimiento, con la fecha explícita o deducida, la frase que la apoya y si es deducción. La herramienta puede proponer filas; cada deducción se comprueba. Presta atención a las aritméticas: si Bruno nació en 1951 y la escena es del verano de 1968, puede tener dieciséis o diecisiete según su cumpleaños. No pidas al modelo que haga cuentas sin mostrarlas; los cálculos generados pueden fallar, y una hoja de cálculo no se equivoca al restar años si los datos son buenos.

Otra clase de fallo causal es el **conocimiento imposible**: un personaje menciona algo que aún no le han contado. Se detecta anotando, para cada secreto, quién lo sabe desde qué capítulo.

### Voz y registro

Que un personaje que habla con frases cortas de pronto pronuncie un párrafo pulido puede ser un fallo o un momento. La herramienta puede marcar saltos de tono y es frecuente que marque justo lo mejor: la escena en la que el personaje se rompe y habla distinto. Trata esos avisos como preguntas al autor, nunca como correcciones.

Lo mismo con la variedad de la lengua. Un voseo mantenido es consistente; una mezcla de voseo y tuteo en el mismo hablante y situación merece revisión. No dejes que una «unificación» automática borre diferencias sociales o regionales entre personajes.

### Falsos positivos

Un **falso positivo** es un aviso sobre algo que está bien. En consistencia son frecuentes: el apodo y el nombre, la mentira de un personaje, el sueño, el narrador poco fiable, dos personas distintas con el mismo apellido, la edad recordada con error a propósito.

Su coste no es solo el tiempo. Una persona cansada que ha confirmado cinco avisos tiende a aceptar el sexto sin mirar, y entonces «corrige» algo correcto. Por eso cada hallazgo se decide abriendo el pasaje, con su contexto, y la decisión se anota. Conserva los falsos positivos en el informe: enseñan qué confunde a la herramienta en ese libro y evitan que la siguiente persona los vuelva a discutir.

### Omisiones: cómo estimar lo que no viste

![Matriz que cruza si la herramienta marcó un pasaje con si realmente había una incoherencia, para distinguir aciertos, falsas alarmas y omisiones](../../../assets/diagramas/clases/32-05-2.svg)

La matriz separa cuatro situaciones que un listado de hallazgos esconde. Solo dos casillas son visibles en la respuesta, las marcadas. La omisión no deja rastro, y el silencio correcto y la omisión se ven idénticos. La figura no permite calcular proporciones en un texto real, porque nunca sabes cuántos errores hay; permite entender por qué necesitas una prueba con errores conocidos.

Esa prueba se llama **siembra de errores**. En una copia del manuscrito introduces, digamos, diez incoherencias de distintos niveles y distancias: un nombre con una letra cambiada, un color de ojos, una fecha, un personaje que sabe lo que no debía. Anotas dónde están. Ejecutas la revisión sobre la copia y cuentas cuántas aparecen.

El resultado orienta, no certifica. Los errores que tú inventas pueden ser más fáciles o más difíciles que los reales, y diez son pocos. Pero si encuentra los de grafía y ninguno de cronología, sabes dónde no puedes confiar y dónde debe ir la lectura humana. Nunca siembres en el archivo de trabajo, y borra la copia o nómbrala de modo inconfundible: un error sembrado que llega a imprenta es una vergüenza evitable.

![Secuencia de cinco pasos: construir la hoja de estilo, extraer menciones, comparar contra la hoja, decidir cada hallazgo y sembrar pruebas para medir lo que escapa](../../../assets/diagramas/clases/32-05-1.svg)

La secuencia muestra la revisión completa: la referencia se fija antes, las menciones se extraen, se comparan y se deciden, y la siembra mide lo que escapa. Sostiene que la herramienta ocupa dos pasos intermedios y no el primero ni las decisiones. No es un recorrido único: tras corregir, hay que volver a buscar, porque cambiar un nombre o una fecha puede romper otra frase.

### Corregir sin crear errores nuevos

Cada corrección es una intervención que puede propagar problemas. Si cambias los ojos de Amalia a verdes en el capítulo doce, comprueba que ninguna frase posterior dependa del castaño («los dos tenían los ojos pardos de la abuela»). Evita los reemplazos globales sin revisar cada caso: sustituir «Ana» por «Anna» puede alterar «Susana» o «mañana».

Haz los cambios con control de cambios activado y conserva la versión anterior. Después, una búsqueda de los términos afectados.

### Series, sagas y obras de varias manos

En una serie la consistencia atraviesa libros ya publicados, y eso cambia las reglas. Lo impreso no se corrige con facilidad: si en el primer volumen Bruno es zurdo, en el tercero es zurdo, o el texto tiene que explicar por qué no. La hoja de hechos pasa a ser un documento de la serie, con una columna que diga dónde quedó fijado cada dato públicamente. Esa columna distingue lo que todavía se puede decidir de lo que ya solo se puede respetar o justificar.

En obras colectivas, como un manual con cinco autores, el problema no es la memoria sino el desacuerdo. Cada capítulo es coherente por dentro y los términos cambian de uno a otro. Antes de buscar errores hay que acordar un glosario común, y la decisión es editorial: elegir «libro electrónico» o «libro digital» no se resuelve contando cuál aparece más. Una herramienta puede preparar la tabla de variantes por capítulo, que es un trabajo ingrato y útil, y la coordinadora decide.

Las traducciones añaden otra capa. Un nombre de lugar traducido en un capítulo y dejado en original en otro suele indicar que hubo más de una mano o más de una pasada. La hoja de una traducción registra el término original junto a la elección en español, de modo que la comparación pueda hacerse contra el original y no solo dentro del texto traducido.

### Cómo decidir cuál de las dos versiones es la buena

Detectado un conflicto, falta lo principal: elegir. Hay cuatro criterios, en este orden aproximado.

El primero es la **realidad comprobable**, cuando el dato se refiere al mundo: la distancia entre dos ciudades existentes, el día de la semana de una fecha, el nombre de un botón. Aquí manda la comprobación. El segundo es la **necesidad de la trama o del argumento**: si la edad de Bruno tiene que permitir que vaya solo a la estación, ya sabes cuál conviene. El tercero es la **primera fijación visible**, sobre todo si el lector ya se ha formado una imagen apoyada en ella. El cuarto es el **coste de cambiar**: cuántas frases dependen de cada opción.

La mayoría de apariciones no es un criterio por sí mismo. Puede que el valor minoritario sea el que la autora decidió tarde y aún no propagó. Por eso el informe propone y la persona autora resuelve, sobre todo cuando el texto no es tuyo. Una correctora no cambia el color de los ojos de un personaje: consulta, con las dos citas delante.

La consulta bien escrita ahorra idas y venidas: «En el capítulo 3, Amalia tiene ojos verdes; en el 12, castaños. ¿Cuál fijamos? Si es verde, cambio la frase del capítulo 12; la del capítulo 15 sobre los ojos de la abuela habría que revisarla».

### El coste en tiempo y cómo no engañarse con él

La revisión automática parece instantánea porque la respuesta llega en segundos. El tiempo real está en preparar la hoja, comprobar citas, decidir hallazgos y medir lo que falta. En un primer libro puede que no ahorres nada frente a una relectura dirigida con búsquedas. La ganancia aparece cuando reutilizas la hoja, cuando el texto es muy largo o cuando necesitas una segunda mirada sobre una zona concreta.

Mide antes de opinar. Anota cuántos minutos dedicaste a cada paso y cuántos errores confirmados salieron de cada método. En el caso de Elena, la búsqueda de tres palabras resolvió en diez minutos lo que la primera consulta abierta no había encontrado. Eso no desacredita al modelo; dice que cada fallo tiene su instrumento.

### Límites de lo que se puede pedir de una vez

Una petición que lo abarca todo («revisa la coherencia de la novela») invita a una respuesta corta y variada, con un poco de cada cosa y nada completo. Las pasadas con un solo objetivo rinden más: una para nombres y apodos, otra para edades y fechas, otra para lugares y desplazamientos, otra para objetos que cambian de manos. Cada una tiene su lista de referencia y su forma de comprobarse.

Es el mismo principio de la corrección humana por lecturas sucesivas. Quien busca a la vez comas, sentido y continuidad atiende mal a las tres cosas, y conviene no esperar de una sola instrucción lo que no esperarías de una sola lectura. Anota en cada pasada la fecha del archivo revisado: un informe sobre una versión que ya cambió puede mandar a corregir líneas que no existen y dar por vigentes errores ya resueltos.

### Confidencialidad

Una revisión de consistencia entrega el manuscrito completo, que es la forma más expuesta del trabajo. Antes, lee las condiciones de conservación y entrenamiento del servicio, pide permiso si el texto no es tuyo y considera alternativas: la búsqueda literal y tu propia hoja de hechos funcionan sin sacar nada de tu equipo. La clase Seguridad y confidencialidad de manuscritos desarrolla la política.

### Consistencia en no ficción y libros técnicos

Fuera de la narrativa los fallos tienen otra cara. En un manual, el nombre de un menú o de un botón debe coincidir con lo que el lector ve, y los pasos numerados deben referirse a objetos ya presentados. En un ensayo, una sigla se desarrolla una vez y se usa igual; las cifras repetidas en el texto, la tabla y el pie de figura deben coincidir; las remisiones («como vimos en el capítulo dos») deben llevar a algo que está allí. En un recetario, el ingrediente de la lista debe usarse en la preparación y viceversa.

Muchos de estos controles son mecánicos y se resuelven con listas y búsquedas. El modelo ayuda a encontrar la remisión que promete lo que no está, pero cada caso se abre y se mira.

### Qué significa «revisado»

El informe debe decir qué se comprobó y qué no. «Revisada la consistencia de nombres, rasgos de ocho personajes y cronología de la primera parte; no revisados el registro de los diálogos ni los topónimos» permite a la editora decidir qué falta. «Consistencia revisada con IA» promete una exhaustividad que nadie puede garantizar.

## Ejemplo guiado

### Caso 1: los ojos de Amalia

Texto, nombres y resultados son ficticios.

**Situación inicial.** Elena recibió doce hallazgos sin formato y no detectó el color de ojos. Cambia el método.

**Paso 1: hoja de hechos.** Escribe ocho personajes con edad, parentesco y dos rasgos. Para Amalia anota: ojos verdes (decisión de hoy).

**Paso 2: búsqueda literal.** Busca «ojos», «mirada», «pupilas». Treinta y una apariciones. En diez minutos encuentra la del capítulo doce: «Amalia cerró los ojos castaños antes de contestar». La búsqueda, sin ningún modelo, resolvió el fallo que las lectoras señalaron.

**Paso 3: extracción por capítulos.** Pide menciones de edad y de fechas, con cita literal, capítulo por capítulo. Reúne una tabla de cuarenta y dos filas. Coteja cinco filas al azar contra el archivo: las cinco coinciden.

**Paso 4: comparación.** Sobre la tabla pide contradicciones. Salen seis candidatos.

**Paso 5: decisiones.**

| Hallazgo | Veredicto | Acción |
| --- | --- | --- |
| Bruno tiene 17 en verano de 1968 y 15 en la Navidad siguiente | Error | Corregir la Navidad |
| La abuela «nunca salió del pueblo» y visitó la capital | Intencionado: lo dice el hijo, que lo ignora | Ninguna |
| La casa tiene dos pisos y luego tres | Error | Revisar capítulos 2 y 9 |
| «Tía Meche» y «Mercedes» | Falso positivo: apodo | Anotar en la hoja |
| Amalia cojea de la derecha en el capítulo 14 | Error | Corregir |
| Frase citada del capítulo 6 que no existe | Invención | Descartar y revisar la tanda |

**Paso 6: siembra.** En una copia introduce ocho errores. La revisión encuentra los tres de grafía, dos de cuatro de datos y ninguno de conocimiento imposible. Elena decide leer ella los secretos de la trama con una tabla de quién sabe qué.

**Antes:** «He releído diez veces y no veo nada». **Después:** tres errores confirmados además del color, un apodo documentado, una contradicción que es un logro del libro y una zona, la de los secretos, donde sabe que debe leer despacio.

### Caso 2: un nombre de botón

Ficticio. En una guía para usar el catálogo de una biblioteca, el autor escribe «Reservar», «Solicitar» y «Pedir» para el mismo botón. La búsqueda literal no lo revela si no conoces las tres formas. Aquí el modelo ayuda: ante «lista todas las acciones que el lector debe pulsar y cómo se llama cada una en cada aparición», muestra las tres. El autor abre el catálogo real, ve que el botón dice «Reservar» y unifica. La decisión salió de la pantalla, no de la mayoría de apariciones.

### Cómo redactó Elena su informe

El texto es ficticio. El informe empieza así: «Versión revisada: la del 3 de marzo. Alcance: nombres, rasgos de ocho personajes, edades y lugares de la casa. Método: búsqueda literal, extracción de menciones por capítulos con un asistente de texto y comparación; cada cita comprobada en el archivo. Hallazgos confirmados: cuatro. Falsas alarmas: dos, incluida una decisión deliberada sobre lo que el hijo ignora. Cita inexistente: una. Prueba con ocho errores sembrados: aparecieron los de grafía y parte de los de datos; ninguno de los relativos a lo que cada personaje sabe. No revisado: registro de los diálogos y secretos de la trama».

Son pocas líneas y permiten a una editora saber qué puede dar por mirado y qué no.

## Práctica

### Taller: informe de consistencia de un texto largo

**Materiales.** Un texto propio de al menos cinco mil palabras, dividido en partes; un procesador con búsqueda; una hoja de cálculo; opcionalmente, una herramienta generativa cuyas condiciones hayas revisado.

**Tiempo.** Unas tres horas.

1. **Hoja de hechos y estilo (40 min).** Al menos quince entradas entre personas, lugares, términos y fechas.
2. **Búsqueda literal (20 min).** Comprueba las grafías y rasgos principales.
3. **Extracción (40 min).** Pide o haz a mano una tabla de menciones con cita y ubicación. Coteja una muestra.
4. **Comparación (20 min).** Obtén candidatos.
5. **Decisión (30 min).** Abre cada pasaje y clasifica: error, intencionado, falso positivo o cita inexistente.
6. **Siembra (30 min).** En una copia, introduce ocho errores de al menos tres niveles y repite la revisión. Anota cuántos aparecen.
7. **Informe (20 min).** Alcance, método, hallazgos, falsas alarmas, cobertura estimada y zonas sin revisar.

**Entregables.** `informe-consistencia.md`, `hoja-hechos.md` y la tabla de menciones en `menciones.csv`.

### Variante sin herramienta generativa

Si el manuscrito no puede salir de tu equipo, el taller se hace entero con medios propios. Sustituye la extracción automática por una lectura por capítulos con una sola tarea: anotar en la tabla cada mención de edad, rasgo, fecha o lugar, sin juzgarla. Leer para recoger y no para disfrutar cambia lo que ves. Después ordena la tabla por personaje en la hoja de cálculo y las contradicciones quedan una al lado de otra, a la vista, sin necesidad de recordar doscientas páginas. La siembra sirve igual para medirte: pide a alguien que introduzca errores en una copia y comprueba cuántos recoges. El resultado suele enseñar en qué momento del día o a partir de cuántas páginas seguidas empiezas a saltarte cosas, y con eso puedes repartir mejor las sesiones.

### Entregar el informe a quien escribe

El informe también es comunicación. Ordénalo por decisiones que el autor debe tomar, no por el orden en que la herramienta las devolvió. Primero lo que afecta a la trama, después los datos, al final las grafías que la correctora puede resolver sola con la hoja. Redacta cada punto como observación y pregunta, sin culpar: «estas dos frases dan edades distintas» y no «hay un error grave». Indica cuáles detectó una búsqueda, cuáles un modelo y cuáles una persona, porque quien lo reciba tiene derecho a saber con qué mirada se revisó su libro.

## Ejercicios

### 1. Clasifica por nivel

Clasifica: (a) «whisky» y «güisqui»; (b) un niño de seis años que lee contratos; (c) un viaje de dos días que luego dura una hora; (d) una campesina que de pronto habla como un tratado; (e) «capítulo cuarto» cuando era el quinto.

**Criterio de aceptación:** nivel y razón para cada uno, y cuál podría ser intencionado. **Solución comentada:** (b) y (d) pueden ser deliberados; solo el contexto lo dice.

### 2. Escribe una instrucción verificable

Redacta una petición de revisión de cronología para un texto tuyo.

**Criterio:** exige cita literal, ubicación, explicación y que no reescriba. **Pista:** añade qué debe decir cuando no pueda determinar el orden.

### 3. Comprueba las citas

Toma diez hallazgos de cualquier revisión automática y busca cada cita.

**Criterio:** tabla con «encontrada», «alterada» o «inexistente». **Pista:** una comilla tipográfica distinta puede impedir la coincidencia; busca un fragmento corto antes de acusar de invención.

### 4. Línea de tiempo

Construye la cronología de un cuento de al menos diez acontecimientos.

**Criterio:** cada fila dice si la fecha está escrita o deducida y de qué frase. **Solución comentada:** si todas parecen escritas, revisa: casi siempre hay deducciones ocultas como estaciones o edades.

### 5. Siembra y mide

Introduce seis errores en un texto de mil palabras y pide a otra persona que lo revise sin saber cuántos hay.

**Criterio:** informas encontrados, omitidos y falsas alarmas por nivel, sin convertirlo en un porcentaje general de fiabilidad. **Pista:** compara después con la revisión automática.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| «No encontró nada, está limpio» | El silencio se toma como prueba | Sembrar errores y declarar el alcance |
| Aceptar todos los avisos | Confianza y cansancio | Abrir cada pasaje y decidir |
| Perder efectos deliberados | Se confunde variación con fallo | Anotar en la hoja las excepciones intencionadas |
| Hallazgos que no se localizan | No se pidió cita literal | Exigir cita y ubicación y buscarlas |
| Reemplazo global que rompe palabras | Cambiar sin mirar | Revisar caso por caso con control de cambios |
| Revisar capítulos sueltos y creer comparado el libro | No se entiende qué ve cada pasada | Extraer a una tabla y comparar la tabla |

El error más grave es el primero. Una lista vacía o corta produce la sensación de libro revisado, y esa sensación desactiva las lecturas que habrían encontrado el resto. Escribe siempre en el informe qué no se revisó, aunque parezca que resta mérito al trabajo.

El de aceptar avisos en serie es el que más daño activo hace, porque introduce errores nuevos en frases que estaban bien y lo hace con la firma de una revisión.

### Una comprobación final antes de entregar

Antes de enviar el informe, elige tres hallazgos confirmados y tres descartados y vuelve a abrir los pasajes, a ser posible otro día. Si alguno cambia de veredicto, revisa el resto de la tabla con la misma calma. Comprueba además que cada ubicación remite a la versión que la otra persona tiene: un número de página deja de servir si se movió el texto, así que acompaña siempre la referencia con las primeras palabras de la frase, que permiten encontrarla con una búsqueda aunque la paginación haya cambiado.

## Autoevaluación

**1. ¿Por qué una variación no es siempre un error?**

<details><summary>Respuesta</summary>

Porque puede responder a una intención: un apodo, una mentira, un narrador poco fiable. Es fallo cuando contradice lo que el texto quiere sostener y el lector no puede explicarlo.

</details>

**2. ¿Qué fallo resuelve mejor la búsqueda literal que un modelo?**

<details><summary>Respuesta</summary>

Las grafías y términos cuya forma conoces, porque encuentra todas las apariciones exactas sin omitir.

</details>

**3. ¿Por qué no basta revisar capítulo por capítulo?**

<details><summary>Respuesta</summary>

Porque las contradicciones entre capítulos lejanos no se ven en ninguna pasada. Hay que extraer las menciones a una tabla y compararla entera.

</details>

**4. ¿Para qué se pide cita literal?**

<details><summary>Respuesta</summary>

Para localizar el hallazgo y detectar los que citan frases inexistentes o alteradas.

</details>

**5. ¿Qué indica una siembra en la que no aparece ningún error de cronología?**

<details><summary>Respuesta</summary>

Que en esa prueba la revisión no fue fiable para cronología y que ese nivel necesita lectura humana. No permite calcular la fiabilidad general.

</details>

**6. ¿Qué riesgo tiene pedir que cree la hoja de hechos desde el texto?**

<details><summary>Respuesta</summary>

Que unifique contradicciones sin avisar y fije como correcto uno de los valores. Hay que pedir todas las menciones sin unificar y decidir.

</details>

**7. ¿Qué debe decir el informe sobre lo no revisado?**

<details><summary>Respuesta</summary>

Qué niveles, partes o elementos quedaron fuera, para que alguien decida si hace falta otra pasada.

</details>

**8. ¿Por qué volver a buscar después de corregir?**

<details><summary>Respuesta</summary>

Porque una corrección puede romper frases que dependían del valor anterior o alterar palabras que contenían la cadena sustituida.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Consistencia | consistency | Respeto del texto a las decisiones que ha tomado. |
| Continuidad | continuity | Coherencia de hechos, objetos y tiempo en una narración. |
| Hoja de estilo | style sheet | Registro de decisiones de escritura de una obra. |
| Hoja de hechos | series bible | Registro de datos del contenido: personas, lugares, fechas. |
| Falso positivo | false positive | Aviso sobre algo que no es un problema. |
| Omisión | false negative | Problema existente que la revisión no señala. |
| Siembra de errores | error seeding | Introducción de fallos conocidos en una copia para probar una revisión. |
| Línea de tiempo | timeline | Ordenación de los acontecimientos con su apoyo en el texto. |
| Cobertura | recall | Parte de los problemas existentes que una revisión detecta. |

## Evidencia y criterio de aceptación

El artefacto es `informe-consistencia.md`: un informe de consistencia de un texto largo con hallazgos confirmados y falsos positivos.

Lista de verificación:

- Existe una hoja de hechos y estilo decidida por una persona.
- Cada hallazgo tiene cita localizada y veredicto.
- Los falsos positivos y las citas inexistentes se conservan.
- Hay una prueba de siembra hecha sobre una copia.
- El informe dice alcance y zonas no revisadas.
- Las correcciones se hicieron con control de cambios y se buscó después.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Hallazgos | Lista sin ubicación | Citados y decididos | Agrupados por nivel con consecuencias de cada cambio |
| Falsos positivos | No se registran | Registrados | Se explica qué los provoca |
| Cobertura | Se presume completa | Se declara el alcance | Se estima por siembra y se planifica lo que falta |

## Límites

Ningún procedimiento garantiza que un libro no tenga incoherencias. La siembra orienta sobre tipos de fallo, no certifica un porcentaje. Las obras experimentales pueden romper a propósito toda continuidad y requerir criterios propios.

El rendimiento sobre textos largos y en español varía entre productos y versiones; pruébalo con tu material. No todo manuscrito puede salir de tu equipo, por contrato o por prudencia, y el método de hoja, búsqueda y lectura funciona sin ninguna herramienta generativa.

En accesibilidad, escuchar el texto con lectura en voz alta ayuda a muchas personas a notar repeticiones y saltos que la vista pasa por alto; es un complemento legítimo y barato.

### ¿Conviene revisar consistencia antes o después de editar a fondo?

Una pasada ligera antes ayuda a la edición; la definitiva va cuando la estructura ya no cambia, porque mover capítulos altera la cronología y obliga a repetirla.

### ¿Puede la herramienta mantener la hoja al día sola?

Puede proponer cambios, pero la hoja es la referencia: si se actualiza sola, deja de servir para detectar que el texto se ha desviado.

## Fuentes

- Real Academia Española y Asociación de Academias de la Lengua Española, *Ortografía de la lengua española*. Qué respalda: criterios de unificación de mayúsculas, cifras y grafías (sugerida, no consultada en esta versión).
- *The Chicago Manual of Style*. Qué respalda: la práctica de la hoja de estilo en el proceso editorial (sugerida, no consultada en esta versión).
- Amy Einsohn y Marilyn Schwartz, *The Copyeditor's Handbook*. Qué respalda: el control de continuidad y la hoja de estilo como tarea de corrección (sugerida, no consultada en esta versión).
- NIST, página oficial del *AI Risk Management Framework*. Qué respalda: evaluar un sistema en su contexto de uso (oficial, consultada el 2026-12-26).
- OWASP, ficha «LLM01: Prompt Injection». Qué respalda: que el contenido externo entregado a un modelo puede alterar su comportamiento, motivo para revisar salidas sobre documentos (oficial, consultada el 2026-12-26).

## Conexiones y siguiente paso

La hoja de estilo y la continuidad se trabajan en Corrección y edición profesional y en Construcción integral de un libro. La distinción entre aviso y error reaparece en Corrección asistida y en Evaluación y métricas de calidad editorial con IA, y la siembra de errores vuelve en Humano vs IA vs humano+IA.

El siguiente paso es Análisis semántico con IA. Hoy comparaste datos puntuales. Mañana pedirás algo más ambicioso y más resbaladizo: que te diga de qué habla tu texto, qué se repite en él y cómo se agrupan sus ideas, y tendrás que decidir cuánto creerle.

---

<div align="center">

**[← Clase 32.04](../../32/04/README.md) · [📘 Bloque 32](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 32.06 →](../../32/06/README.md)**

[⏮ Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [Bloque 33 ⏭](../../../partes/33-investigacion-y-documentacion.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
