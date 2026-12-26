<div align="center">

# 📗 Clase 35.13 — Voces sintéticas: ventajas, riesgos y ética

**Bloque 35 · Audiolibro y oralidad · clase 13 de 18**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 35.12](../../35/12/README.md) · [📘 Bloque 35](../../../partes/35-audiolibro-y-oralidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 35.14 →](../../35/14/README.md)**

[⏮ Bloque 34](../../../partes/34-psicologia-del-lector.md) · [Bloque 36 ⏭](../../../partes/36-propiedad-intelectual-y-derechos.md)

</div>

---

**Roles que más usan esta parte:** [Narrador/a de audiolibros y actor/actriz de voz](../../../roles/narrador-audiolibros.md) · [Director/a de audiolibro y productor/a de audio](../../../roles/director-produccion-audio.md)

## Antes de empezar

De IA aplicada al ecosistema editorial traes la idea de que una herramienta generativa produce resultados plausibles que hay que comprobar, y la costumbre de declarar su uso. De las clases de este bloque traes criterios para juzgar una narración: exactitud, comprensión, coherencia e intención. Aquí los vas a aplicar a una voz que genera un programa.

El caso es inventado. La editorial de Teresa tiene dos títulos para audio: una guía de mantenimiento de embarcaciones pequeñas, de setenta páginas, y una novela corta narrada por una anciana. El presupuesto solo alcanza para narrar uno. Alguien propone usar voz sintética en los dos. Otra persona propone clonar la voz de Nadia «porque ya la tenemos grabada», sin haberle preguntado.

Tu producto es `politica-voz-sintetica.md`: una política escrita con los casos permitidos, el aviso al oyente y el consentimiento requerido. Para prepararla probarás, si puedes, una voz sintética con un fragmento tuyo; cualquier lector de pantalla o función de lectura en voz alta del sistema sirve para observar tipos de error.

Las herramientas, las reglas de las plataformas y las normas sobre este tema cambian deprisa. Todo lo que aquí se cite como política tiene fecha, 26 de diciembre de 2026, y debes comprobarlo de nuevo.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar qué es una voz sintética y en qué se diferencia una genérica de una clonada.
2. Reconocer los tipos de error característicos y diseñar una prueba para encontrarlos.
3. Valorar, obra por obra, si conviene una voz humana o sintética.
4. Describir qué debe contener un consentimiento para clonar una voz.
5. Informar al oyente de forma clara sobre el uso de voz sintética.
6. Comprobar las reglas del canal y las obligaciones que puedan aplicar.
7. Redactar una política interna con casos permitidos, prohibidos y responsables.

## Por qué importa

La voz sintética abarata y acelera. Para una obra que de otro modo nunca tendría audio, puede abrir un acceso real. También puede producir en masa grabaciones sin revisar, que confunden cifras o nombres; desplazar trabajo de personas; imitar a alguien sin permiso; o hacer creer al oyente que escucha a un ser humano.

No es una cuestión que se resuelva con estar a favor o en contra. Las decisiones son concretas: qué obra, qué voz, de quién, con qué permiso, revisada por quién, anunciada cómo y en qué canal. Una política escrita evita decidirlo cada vez con prisa y con el interés de quien tiene el plazo encima.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Síntesis de voz | Un modelo genera audio a partir de texto | No comprende; predice cómo sonar |
| Clonación | Un modelo imita a una persona concreta | Toca su identidad y su oficio |
| Errores | Plausibles y dispersos | Exigen escucha completa |
| Aviso | Información al oyente | Permite elegir y confiar |
| Reglas de canal | Cada uno admite cosas distintas | Puede impedir publicar |
| Política | Decisiones escritas de antemano | Hace responsable a alguien |

## La idea, paso a paso

### Qué es

La **síntesis de voz** convierte texto en habla. Los sistemas antiguos encadenaban fragmentos grabados o generaban el sonido con reglas, y sonaban evidentemente artificiales. Los actuales usan modelos entrenados con muchas grabaciones y pueden producir una entonación convincente durante frases enteras.

Convincente no significa comprendido. El sistema no sabe que el personaje está mintiendo ni que «no» es la palabra que importa. Predice un patrón sonoro probable para una secuencia de texto. Acierta a menudo y falla de maneras que suenan seguras.

Una **voz genérica** es la que ofrece un proveedor, creada a partir de personas que, se supone, autorizaron ese uso; conviene comprobarlo en sus condiciones. Una **voz clonada** imita a una persona identificable a partir de muestras suyas. La diferencia no es técnica solamente: en el segundo caso hay alguien cuyo rasgo personal se reproduce.

### Los errores que hay que buscar

Para revisar una voz sintética conviene una lista de sospechosos. **Pronunciación**: nombres, topónimos, extranjerismos, siglas. **Homógrafos y acentuación**: palabras que se escriben parecido y suenan distinto. **Cifras, fechas y unidades**: «1/2», rangos, decimales, abreviaturas. **Foco y entonación**: el acento en la palabra equivocada cambia lo que se entiende. **Puntuación mal interpretada**: preguntas que no suben, incisos que se funden con la frase. **Diálogo**: no distingue quién habla o lo hace sin coherencia. **Deriva**: el ritmo o el timbre cambian entre fragmentos. **Artefactos**: repeticiones, palabras omitidas, sílabas extrañas, ruidos.

**Ejemplo ficticio.** En la guía de embarcaciones se lee «apriete a 5-7 Nm». La voz dice «cinco menos siete». El archivo suena impecable. Solo alguien que escucha con el texto, y sabe que es un intervalo, lo detecta.

La omisión es especialmente peligrosa: si desaparece un «no» de una instrucción de seguridad, el oyente recibe lo contrario sin ninguna señal de alarma.

### Cómo probarla

No juzgues con la demostración del proveedor, elegida para lucir. Construye tu fragmento de prueba con lo difícil de tu obra: nombres, cifras, un diálogo, una frase larga, una ironía. Genéralo con dos o tres voces. Haz que varias personas lo escuchen sin el texto y pregunta qué entendieron, qué les sonó raro y si seguirían diez minutos. Después, escucha con el texto y cuenta errores por cada mil palabras. Ese recuento tuyo vale más que cualquier promesa.

La prueba larga importa: un tono agradable durante un minuto puede resultar monótono a la media hora.

### Qué gana y qué pierde cada obra

![Cuatro cuadrantes que cruzan la importancia de la interpretación con el riesgo de un error de pronunciación o sentido para elegir el tipo de voz](../../../assets/diagramas/clases/35-13-1.svg)

La matriz cruza dos preguntas: cuánto depende la obra de la interpretación y cuánto daño hace un error. Lo que sostiene es que «es un texto sencillo» no basta: una guía puede ser sencilla y peligrosa. Deja de valer como veredicto. Intervienen además el presupuesto, el público, las condiciones del canal, la voluntad del autor y si existe una alternativa humana asequible.

Hay argumentos serios a favor: catálogos de fondo que no justificarían una producción, actualizaciones frecuentes, acceso para quien necesita audio. Y argumentos serios en contra: calidad desigual, pérdida de ingresos de narradoras y narradores, saturación de catálogos, desconfianza. La decisión honesta los nombra ambos y no presenta un ahorro como si fuera una mejora para el oyente.

La accesibilidad merece precisión. Un lector de pantalla con voz sintética es una herramienta de la persona usuaria, que la controla a su gusto y velocidad. Un audiolibro sintético vendido como producto es otra cosa. Ofrecer un libro electrónico bien estructurado puede dar acceso sin producir audio.

### Consentimiento para clonar

La voz es un rasgo de la persona. Clonarla sin permiso puede lesionar derechos de la personalidad, de imagen, de datos personales o de intérprete, según el país; el tratamiento legal varía y está cambiando, así que hace falta asesoramiento. Con independencia de la ley, el criterio ético es claro: no sin consentimiento informado.

Que existan grabaciones de alguien no autoriza a entrenar con ellas. El contrato por el que Nadia narró un libro autorizó, previsiblemente, esa grabación; no un modelo que diga cualquier cosa en su nombre.

![Cuatro capas anidadas de un consentimiento para clonar una voz: quién y qué, usos permitidos, plazo y pago, control y retirada](../../../assets/diagramas/clases/35-13-3.svg)

Las capas muestran que un «sí» no basta. Sostienen que cada uso futuro debe estar dentro de algo pactado. Deja de valer si el consentimiento se firma bajo presión, como condición para cobrar un trabajo anterior o sin posibilidad real de negarse; entonces las cláusulas existen y la libertad no.

Un consentimiento útil dice: quién consiente, qué muestras, para qué obras e idiomas, en qué canales, durante cuánto tiempo, qué se paga y cómo, si la persona revisa cada resultado, qué contenidos quedan excluidos (política, publicidad, material ofensivo), quién custodia el modelo, si puede cederse a terceros, cómo se revoca y qué pasa con lo ya publicado. La custodia importa: un modelo que se filtra puede hacer decir a alguien cualquier cosa.

### Informar al oyente

El oyente tiene un interés claro en saber si escucha a una persona. El aviso debe ser visible antes de comprar o escuchar, en la ficha, y conviene que también se oiga en la apertura. Debe usar palabras llanas: «Narrado con voz sintética» o «con una voz generada a partir de la de [nombre], con su autorización».

No inventes una persona. Un nombre humano y una biografía para una voz generada engañan. Tampoco escondas el aviso al final de una sinopsis larga.

Algunos canales añaden su propio aviso. A la fecha indicada, la ayuda de Spotify for Authors dice que, al marcar que un audiolibro usa narración con voz digital, se añade a la descripción una frase que lo comunica.

### Las reglas de los canales

No son iguales. A fecha del 26 de diciembre de 2026: Spotify acepta audiolibros con voz digital, con el aviso mencionado. Google Play Books tiene una modalidad beta de audiolibros autonarrados, que exige tener los derechos de audio y fija condiciones de precio y disponibilidad si se distribuyen también fuera. Amazon KDP tiene una modalidad beta de audiolibros con voz virtual por invitación, con su rango de precio y porcentaje, y en sus condiciones se reserva añadir, retirar o cambiar voces. Para ACX, fuentes secundarias describen que exige narración humana salvo autorización; no fue posible leer su página, así que compruébalo.

La consecuencia práctica: un archivo sintético generado en un sitio puede no ser admisible en otro, y una voz de plataforma puede quedar atada a esa plataforma. Lee antes de producir.

### La norma

En la Unión Europea, el Reglamento de Inteligencia Artificial contiene en su artículo 50 obligaciones de transparencia sobre contenidos generados o manipulados, aplicables en términos generales desde el 2 de agosto de 2026, con un calendario específico para algunas obligaciones de marcado de los proveedores que fue modificado posteriormente. Según las publicaciones de despachos consultadas en buscador, sin lectura del texto oficial para esta clase, quién debe hacer qué depende de si se es proveedor del sistema o responsable de su uso y del tipo de contenido. No deduzcas de este párrafo tus obligaciones: consulta el texto vigente y, si operas allí, asesoramiento. Otros países tienen sus propias normas o ninguna específica.

### Revisar antes de publicar

![Seis pasos: comprobar derechos y reglas del canal, elegir voz, preparar el texto, generar, escuchar todo corrigiendo y declarar el uso](../../../assets/diagramas/clases/35-13-2.svg)

El flujo pone los permisos al principio y la declaración al final, pero la declaración se decide desde el inicio. Sostiene que la escucha completa es parte del proceso, no un lujo. Deja de valer si se confía en un muestreo: los errores de síntesis son dispersos.

La revisión tiene coste. Escuchar cinco horas con el texto, corregir pronunciaciones, regenerar, volver a escuchar: súmalo antes de afirmar que la voz sintética es casi gratis. Cada regeneración puede cambiar algo que estaba bien, así que hay que comprobar el fragmento entero.

Las correcciones se hacen escribiendo la palabra de otra forma, con un diccionario de pronunciación o con marcas que algunos sistemas admiten, como el lenguaje SSML del W3C. No alteres el texto publicado para engañar a la voz: conserva una versión para síntesis, separada y registrada.

### Privacidad y confidencialidad

Generar voz en un servicio externo implica enviarle el texto, y clonar implica enviar la voz de una persona. Lee qué hace el proveedor con ambos: si los conserva, si entrena con ellos, dónde y cómo se borran. No subas un manuscrito inédito sin autorización del titular.

### La política

Una política breve y útil responde: qué tipos de obra pueden usar voz sintética y cuáles no; quién autoriza cada caso; qué voces y proveedores se admiten y con qué comprobaciones; cuándo se puede clonar y con qué documento; cómo se revisa; cómo se avisa; qué se registra; cómo se atienden quejas y retiradas; y cuándo se revisa la propia política.

Escribe también las prohibiciones con claridad. Por ejemplo: no imitar a personas sin consentimiento, no usar voz sintética en testimonios como si fuera la del testigo, no publicar sin escucha completa.

### Cómo se preparan los textos para una voz sintética

Preparar un texto para síntesis se parece a escribir un guion de grabación, con una diferencia: nadie va a preguntar. Una persona que duda se detiene; el programa elige y sigue. Por eso hay que anticipar más. Recorre el texto buscando siglas, abreviaturas, cifras, unidades, nombres y símbolos, y decide cómo deben sonar. Muchos sistemas permiten un diccionario propio donde se asocia una grafía a una pronunciación; es preferible a reescribir el texto, porque se aplica de forma constante y queda documentado.

Las pausas se controlan con la puntuación y, cuando el sistema lo admite, con marcas específicas. Divide el material en unidades moderadas, como capítulos o secciones, para poder regenerar solo lo que falla. Anota para cada archivo la voz, la versión del servicio, los ajustes y la fecha. Los proveedores actualizan sus modelos y la misma voz puede sonar distinta meses después, lo que complica corregir un fragmento sin que se note.

**Ejemplo ficticio.** La guía de Teresa usa «br» y «er» para babor y estribor en sus tablas. La voz los deletrea. En el diccionario se asocia cada abreviatura a la palabra completa, y en la versión para audio las tablas se convierten en frases. Dos problemas distintos, dos remedios.

### Voces y personajes

Algunos servicios permiten asignar voces diferentes a distintos pasajes. Para un diálogo parece una solución, y conviene probarla con cuidado: cada voz se genera sin oír a la otra, de modo que no hay reacción entre ellas, los tiempos de respuesta son uniformes y el volumen puede variar. El resultado puede recordar a la lectura por turnos que ya conoces de Radioteatro y dramatización, sin la posibilidad de dirigir.

También hay sistemas que permiten pedir un tono. Trátalo como una sugerencia cuyo resultado hay que escuchar cada vez. No prometas a un autor matices que no puedes garantizar.

### Lo que cambia para el equipo

Usar voz sintética no elimina los papeles, los desplaza. Alguien debe preparar el texto, alguien escuchar, alguien decidir qué se regenera y alguien responder ante el autor y el oyente. Si nadie tiene asignada la escucha, el proyecto la omitirá. Y la persona que escucha necesita conocer la materia: un revisor que no sabe qué significa un intervalo de apriete no detectará que se ha leído como una resta.

Considera además el efecto sobre las personas con quienes trabajas. Si la editorial decide usar voz sintética en una parte del catálogo, decirlo con claridad a sus narradoras, explicar el criterio y revisarlo periódicamente es mejor que dejar que lo descubran en una ficha.

### Sesgos, variedades y lenguas minoritarias

Las voces disponibles reflejan los datos con que se crearon y las decisiones comerciales de quien las ofrece. Puede haber muchas para una variedad del español y ninguna para otra, o ninguna que pronuncie bien una lengua cooficial o indígena citada en la obra. Elegir la voz «disponible» para un libro arraigado en un lugar puede borrar justo su forma de hablar.

Escucha además cómo lee nombres de distintos orígenes. Que un sistema pronuncie con naturalidad unos apellidos y destroce otros no es un detalle menor para las personas que los llevan. Incluye en la prueba nombres representativos de tu obra y decide qué harás si la voz no llega: corregir con el diccionario, cambiar de voz o no usarla.

### Quejas, retiradas y errores publicados

La política debe prever el día en que algo salga mal. Un oyente avisa de una cifra mal leída en una guía; una persona sostiene que una voz imita la suya; un autor retira su conformidad en los términos pactados. Decide quién recibe el aviso, en cuánto tiempo se responde, cuándo se retira el archivo de forma preventiva y cómo se informa. En contenidos donde un error puede causar daño, retirar primero y revisar después es lo prudente.

Conserva el registro de cada versión publicada para saber qué oyó cada quien y desde cuándo. Corregir sin dejar rastro puede ser cómodo, pero impide responder. Si el error afectaba a instrucciones o seguridad, comunica la corrección por los medios que tengas, además de sustituir el archivo.

### Híbridos

Hay proyectos que mezclan: narración humana en el cuerpo y voz sintética en apéndices, tablas o actualizaciones. Si lo haces, dilo con precisión, indicando qué partes son de cada tipo, y comprueba que el canal admite la mezcla. El salto de timbre entre ambas puede molestar; anúncialo. Una variante delicada es usar un clon autorizado de la narradora para corregir palabras sueltas: es cómodo y debe estar pactado expresamente, con su revisión de cada intervención.

### Calidad: qué prometer y qué no

Es tentador describir una voz sintética como «indistinguible» de una humana. No lo escribas. Puede parecerlo en una muestra y no en una hora; puede convencer a un oyente y no a otro; puede funcionar en informativo y fallar en diálogo. Describe lo que comprobaste: qué fragmento, cuántas personas, qué errores, con qué versión. Esa descripción permite a otra persona decidir y a ti revisar la decisión cuando cambie la herramienta.

Define además un umbral de aceptación antes de escuchar, para que no lo mueva el plazo. Por ejemplo, ningún error que cambie el sentido y ningún nombre propio mal pronunciado en la versión final. Los defectos de entonación que solo afean pueden tener un umbral distinto según la obra. Si el umbral no se alcanza tras las correcciones previstas, la salida pactada puede ser otra voz o ninguna grabación por ahora.

### Lo que dice el contrato con el autor

La persona que escribió tiene un interés legítimo en cómo suena su obra. Que el contrato permita producir audio no significa necesariamente que haya aceptado cualquier voz. Conviene que el acuerdo diga si se admite la sintética, en qué obras o partes, con qué revisión y si puede oponerse. Cuando el contrato es anterior y no dice nada, pregunta antes de producir. La respuesta se guarda por escrito.

Del mismo modo, con traducciones hay que mirar a quién corresponden los derechos sobre el texto traducido y sus condiciones. Generar audio de una traducción sin comprobarlo repite, con otra herramienta, el viejo error de publicar sin permiso.

### Revisar la política

Fija una fecha de revisión, por ejemplo cada seis o doce meses, y además revisa cuando cambie una regla de canal, una norma aplicable o una herramienta. Anota qué se aprendió: errores reales, quejas, costos de revisión medidos. Una política que no cambia con la experiencia se vuelve un papel que se firma y no se usa.

### Comparar de verdad las alternativas

Cuando alguien dice «o voz sintética o no hay audiolibro», comprueba la afirmación. Hay caminos intermedios: narración del propio autor con dirección, un intérprete que empieza en el oficio con un acuerdo justo, reparto de ingresos en lugar de tarifa fija, producir primero una parte, buscar apoyo de una institución cultural o publicar un libro electrónico accesible que las personas usuarias puedan escuchar con sus propias herramientas. Ninguno es automáticamente mejor, y varios tienen costos ocultos, pero la comparación cambia si la alternativa deja de ser el vacío.

Haz la tabla con las mismas columnas para todas: dinero, horas, calidad comprobada en una muestra, permisos necesarios, canales que lo admiten y quién asume el riesgo. Incluye en las horas de la opción sintética la preparación y la escucha completa. Comparar un presupuesto entero con la línea de «generar el archivo» es el error que más distorsiona esta decisión.

### Explicarlo a quien escribió el libro

Lleva a la conversación muestras de su propio texto, no de la demostración del proveedor. Explica qué se enviará al servicio, qué se ha comprobado sobre su conservación, dónde podrá publicarse el resultado, cómo se anunciará y qué podrá hacer si no le convence. Deja un plazo para escuchar con calma. Una autorización obtenida con prisas, sobre una muestra de treinta segundos, suele convertirse en un desacuerdo cuando el libro completo ya está publicado.

### El registro de uso

Cada producción con voz sintética debe dejar una ficha que alguien pueda leer dentro de dos años: título, partes generadas, proveedor y servicio, voz elegida, versión o fecha de generación, condiciones consultadas y su fecha, autorizaciones recibidas, quién escuchó, qué errores se corrigieron, texto exacto del aviso y canales donde se publicó. La plantilla de declaración de uso de IA del repositorio es un buen punto de partida; añade los campos propios del audio.

El registro sirve cuando cambia una regla y hay que saber qué títulos afecta, cuando un proveedor modifica sus condiciones, cuando una persona retira un consentimiento o cuando un lector pregunta. Sin él, la respuesta a «¿cuáles de nuestros audiolibros usan esa voz?» exige escucharlos todos.

### Probar la política antes de aprobarla

Toma tres casos pasados o imaginados y aplícales el borrador tal como está escrito, sin interpretar a favor. Si dos personas llegan a decisiones distintas, la redacción es ambigua. Si el documento no dice quién decide un caso intermedio, falta una línea. Corrige y vuelve a probar. Una política corta que resuelve estos tres casos sirve más que varias páginas de principios.

### Escuchar como revisor y como oyente

La escucha de corrección, con el texto delante, detecta palabras y cifras. No detecta del todo el cansancio ni la sensación de que nadie está contando nada. Añade una segunda pasada de algunos tramos largos sin papel, y pide a alguien que haga lo mismo. Pregunta en qué momento dejó de atender y qué entendió de la intención, no solo de los datos. Si la respuesta es que la información llega pero la obra se pierde, ese resultado cuenta aunque el recuento de errores sea cero. Anótalo en la prueba junto a las cifras, para que la decisión no se apoye solo en lo que es fácil de contar, y compáralo con la misma prueba hecha sobre una muestra de voz humana del mismo pasaje, si la tienes.

## Ejemplo guiado

### Caso 1: los dos títulos de Teresa

Todo es ficticio, incluidas las cifras.

**Paso 1, la guía.** Baja interpretación, alto riesgo por valores y advertencias. Prueba con un fragmento de 600 palabras: cuatro errores, dos en medidas.

**Paso 2, la novela.** Alta interpretación. Tres oyentes dicen que «la abuela suena como un aviso de estación».

**Paso 3, decisión.** Novela con narradora humana. Guía con voz genérica, solo si se escucha completa con alguien que conozca embarcaciones, y si el canal elegido lo admite.

**Paso 4, coste real.** La guía dura unas tres horas. Estiman dos escuchas y correcciones, cerca de nueve horas de trabajo. Sigue siendo menos que narrarla, pero no es cero.

**Paso 5, aviso.** En la ficha y en la apertura: «Esta guía está narrada con una voz sintética». Se añade: «Consulte los valores de apriete en el documento adjunto».

**Paso 6, Nadia.** No se clona su voz. Si más adelante interesa, se le propondrá por escrito, con posibilidad real de decir que no.

### Caso 2: una cláusula que no vale

Texto inventado de un contrato: «El narrador cede todos los derechos sobre su voz para cualquier tecnología presente o futura». No dice obras, plazo, pago ni límites. Se sustituye por una prohibición de entrenar o clonar sin un acuerdo separado y específico. La nueva redacción, que un profesional debe revisar, protege a ambas partes de un malentendido.

### Caso 3: el autor pide voz sintética

Caso inventado. Un autor de la casa quiere que su ensayo salga con voz sintética porque necesita que esté disponible para un congreso. La política de Teresa permite probarlo en textos informativos con revisión completa. El ensayo, sin embargo, está lleno de ironía.

Se genera un capítulo. En la frase «un éxito rotundo, como todo lo que organiza el consejo», la voz suena entusiasta. El autor, que la oye con el texto delante, no nota nada: él ya sabe que es sarcasmo. Teresa hace escuchar el fragmento a dos personas sin el texto, y ambas creen que elogia al consejo. Con esa prueba la conversación cambia. El autor decide grabar él mismo dos capítulos breves para el congreso, presentados como adelanto, y dejar el audiolibro completo para después. La política no decidió por él; obligó a probar con oyentes antes de decidir.

### Qué enseñan estos casos

En estos casos la decisión no salió de una opinión general sobre la tecnología, sino de un fragmento concreto, unos oyentes y un acuerdo escrito. Repite ese orden con tu obra. Si cambia la herramienta, el canal o la condición del proveedor, vuelve a probar, porque el resultado anterior describe una versión que quizá ya no existe. Y conserva también las pruebas que llevaron a decir que no: explican la decisión a quien llegue después y evitan discutirla otra vez desde cero cada vez que aprieta un plazo.

## Práctica

### Taller: prueba y política

**Materiales.** Un fragmento propio de unas 600 palabras con dificultades, una función de lectura en voz alta o un servicio cuyas condiciones hayas leído, dos oyentes.

**Tiempo.** Unas dos horas y media.

1. **Condiciones (20 minutos).** Qué hace el servicio con el texto.
2. **Generar (20 minutos).**
3. **Escucha sin texto (20 minutos).** Preguntas a oyentes.
4. **Escucha con texto (30 minutos).** Errores clasificados.
5. **Corregir y regenerar (20 minutos).**
6. **Política (40 minutos).**

**Entregables.** `politica-voz-sintetica.md`, `prueba-de-voz.md` con el recuento y el texto del aviso.

## Ejercicios

### 1. Clasifica errores

Genera un párrafo con cifras, siglas y un diálogo y clasifica los fallos.

**Criterio:** cada fallo con tipo y efecto en el sentido. **Pista:** separa lo que molesta de lo que engaña.

### 2. Tres obras, tres decisiones

Un manual de cocina, un poemario y un informe anual.

**Criterio:** cada decisión usa interpretación, riesgo, público y canal. **Solución comentada:** el manual pide control de cantidades; el poemario depende de la interpretación; el informe puede probarse con voz sintética si las cifras se revisan una a una.

### 3. Consentimiento

Redacta los puntos de un consentimiento para una persona que quiere clonar su propia voz para su libro.

**Criterio:** incluye usos, custodia, retirada y borrado. **Pista:** también ella necesita saber qué hace el proveedor con su voz.

### 4. El aviso

Escribe dos versiones y elige.

**Criterio:** se entiende sin conocer el tema y aparece antes de comprar. **Pista:** evita siglas y eufemismos.

### 5. Abogado del diablo

Escribe el mejor argumento contrario a tu política y responde.

**Criterio:** el argumento es uno que su defensor firmaría. **Pista:** piensa en quien narra y en quien solo así accede a la obra.

### 6. Umbral antes de escuchar

Escribe qué errores harían rechazar una grabación sintética de tu obra y cuáles tolerarías.

**Criterio:** cada umbral se puede comprobar escuchando y tiene una salida prevista si no se cumple. **Pista:** separa los que cambian el sentido, los que afectan a nombres y los que solo afean.

### 7. Tabla de alternativas

Compara al menos tres caminos para producir el audio de un título concreto.

**Criterio:** todas las opciones tienen las mismas columnas, las horas de revisión están contadas y los supuestos se declaran. **Pista:** incluye una que no produzca audio y explica a quién dejaría sin acceso.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Publicar sin escuchar | Se confía en que suena bien | Escucha completa con texto |
| Clonar con grabaciones antiguas | Se cree que el archivo autoriza | Consentimiento específico |
| Aviso escondido | Temor a vender menos | Ficha y apertura |
| Producir y luego ver que no se admite | No se leyeron reglas | Comprobar canal antes |
| Presupuesto de casi cero | No se cuenta la revisión | Sumar escuchas y correcciones |
| Manuscrito en un servicio dudoso | No se leyeron condiciones | Autorización y proveedor revisado |

El más grave es imitar a una persona sin permiso. El más probable, publicar errores que nadie oyó. Ambos se evitan antes de generar el primer archivo.

## Autoevaluación

**1. ¿Qué diferencia una voz genérica de una clonada?**

<details><summary>Respuesta</summary>

La clonada imita a una persona identificable y exige su consentimiento específico; la genérica la ofrece un proveedor bajo sus condiciones.

</details>

**2. ¿Por qué no basta un muestreo para revisar?**

<details><summary>Respuesta</summary>

Porque los errores son dispersos y suenan plausibles; una omisión puede estar en cualquier punto.

</details>

**3. ¿Autoriza un contrato de narración a clonar la voz?**

<details><summary>Respuesta</summary>

No debe presumirse. Es un uso distinto que requiere acuerdo específico; el efecto legal depende del contrato y la ley.

</details>

**4. ¿Dónde se avisa?**

<details><summary>Respuesta</summary>

Antes de escuchar o comprar, en la ficha, y preferiblemente también en el audio, con palabras llanas.

</details>

**5. ¿Un lector de pantalla y un audiolibro sintético son lo mismo?**

<details><summary>Respuesta</summary>

No. El primero lo controla la persona usuaria sobre un texto; el segundo es un producto publicado del que responde quien lo publica.

</details>

**6. ¿Qué haces si un canal no admite voz sintética?**

<details><summary>Respuesta</summary>

No publicarlo allí con ella: usar narración humana u otro canal, sin ocultar el tipo de voz.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Voz sintética | synthetic voice | Habla generada por un programa a partir de texto. |
| Clonación de voz | voice cloning | Imitación artificial de la voz de una persona concreta. |
| Síntesis de voz | text-to-speech | Conversión de texto en habla. |
| SSML | Speech Synthesis Markup Language | Marcas para indicar pausas y pronunciación a un sintetizador. |
| Consentimiento informado | informed consent | Autorización dada conociendo usos, riesgos y alternativas. |
| Aviso de transparencia | disclosure | Información al público sobre el uso de contenido generado. |
| Proveedor | provider | Quien ofrece el sistema que genera la voz. |

## Evidencia y criterio de aceptación

El artefacto es la política escrita con casos permitidos, aviso al oyente y consentimiento requerido.

Lista de verificación:

- Casos permitidos y prohibidos con razones.
- Responsable de autorizar y de revisar.
- Texto del aviso y lugares donde aparece.
- Contenido del consentimiento para clonar.
- Comprobación de reglas de canal con fecha.
- Procedimiento de queja y retirada.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Casos | Todo o nada | Por tipo de obra | Con prueba propia y revisión prevista |
| Consentimiento | Una casilla | Completo | Con custodia, revocación y pago |
| Transparencia | Oculta | Visible | En ficha y audio, verificada en el canal |

## Límites

Esta clase no resuelve el debate de fondo sobre el lugar que deben ocupar las voces generadas en la cultura, ni las consecuencias laborales para quienes narran, que dependen de decisiones de empresas, gobiernos, asociaciones profesionales y públicos. Tampoco ofrece datos sobre calidad comparada o aceptación de oyentes, porque no se han consultado estudios para esta versión y las herramientas cambian más deprisa de lo que se publican. Una política de una editorial pequeña no arregla esas cuestiones; hace que sus propias decisiones sean explícitas, revisables y atribuibles a una persona.

No se enseña a usar ninguna herramienta ni se evalúan proveedores. El panorama técnico, contractual y legal cambia con rapidez; todo dato de política lleva fecha y requiere nueva comprobación. No es asesoría legal.

Sobre ética: el ahorro no justifica suplantar ni ocultar. Sobre el propio uso de IA en esta tarea: si un asistente te ayuda a redactar la política, decláralo y revisa que no invente obligaciones. Sobre accesibilidad: la voz sintética puede ampliar el acceso, y también ofrecer a quien lo necesita una experiencia peor; pregunta a las personas usuarias.

### ¿Es obligatorio avisar si la ley de mi país no lo exige?

La política puede y suele ser más exigente que la ley. El canal quizá lo exija y el oyente lo agradecerá. Ocultarlo compromete la confianza.

### ¿Puedo usar voz sintética para revisar mi propio texto?

Sí, es un uso distinto y útil: escuchar un borrador leído por el sistema ayuda a detectar repeticiones y frases largas. No publicas nada. Aun así, mira qué hace el servicio con el texto antes de pegar un manuscrito ajeno o inédito.

### ¿Qué hago si una voz genérica se parece a alguien conocido?

No la uses hasta aclararlo. Que el proveedor la llame genérica no te protege de que el público la identifique con una persona ni de una reclamación. Elige otra y anota por qué.

### ¿La política sirve también para vídeos o anuncios?

Puede servir de base, pero revisa los usos: la publicidad y las piezas con personas reales tienen riesgos propios y quizá reglas distintas. Di expresamente en el documento qué cubre y qué queda fuera, para que nadie extienda un permiso pensado para una guía a una campaña.

### ¿Quién firma la política?

La persona con responsabilidad editorial, con fecha. Comunícala a quienes producen y a quienes narran, y deja a mano el registro de excepciones con su razón.

### ¿Cuándo conviene simplemente esperar?

Cuando no se ha podido aclarar quién tiene los derechos, cuando no hay nadie que pueda escuchar el resultado completo, cuando las condiciones del servicio no permiten saber qué ocurre con el texto o cuando la persona cuya voz se quiere imitar no ha contestado. En ninguno de esos casos un plazo justifica seguir. Publicar audio un mes más tarde suele costar menos que retirar uno mal hecho, explicar por qué y recuperar la confianza perdida. Anota la razón de la espera y la condición concreta que la levantaría, para que no se convierta en un olvido.

## Fuentes

- Spotify, ayuda de Spotify for Authors sobre narración con voz digital. Qué respalda: admisión y aviso (oficial, consultada el 2026-12-26).
- Google Play Books Partner Center, políticas de audiolibros autonarrados en beta. Qué respalda: requisito de derechos y condiciones de distribución (oficial, consultada el 2026-12-26).
- Amazon KDP, condiciones de audiolibros con voz virtual en beta. Qué respalda: acceso por invitación, precio, porcentaje y gestión de voces (oficial, consultada el 2026-12-26).
- Reglamento (UE) 2024/1689 de Inteligencia Artificial, artículo 50. Qué respalda: obligaciones de transparencia; las fechas citadas proceden de resúmenes vistos en buscador (sugerida, no consultada en esta versión).
- W3C, *Speech Synthesis Markup Language (SSML)*. Qué respalda: la existencia de un lenguaje de marcas para síntesis (sugerida, no consultada en esta versión).
- ACX (Audible), requisitos de narración. Qué respalda: que la admisión de voz no humana está restringida; debe verificarse (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Los criterios de calidad vienen de Dirigir una narración y la verificación de Estándares técnicos de entrega (ACX y otros). La voz como interpretación protegida se trata en Derechos de audio y contratos con narradores. El marco general se desarrolla en IA aplicada al ecosistema editorial.

El siguiente paso es Derechos de audio y contratos con narradores. La pregunta por la voz de Nadia ha dejado claro que detrás de un archivo hay varias personas con derechos distintos. Toca ordenarlos.

---

<div align="center">

**[← Clase 35.12](../../35/12/README.md) · [📘 Bloque 35](../../../partes/35-audiolibro-y-oralidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 35.14 →](../../35/14/README.md)**

[⏮ Bloque 34](../../../partes/34-psicologia-del-lector.md) · [Bloque 36 ⏭](../../../partes/36-propiedad-intelectual-y-derechos.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
