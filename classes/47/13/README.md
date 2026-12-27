<div align="center">

# 📗 Clase 47.13 — Edición de diccionarios y obras de referencia

**Bloque 47 · Edición educativa, técnica y especializada · clase 13 de 17**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 47.12](../../47/12/README.md) · [📘 Bloque 47](../../../partes/47-edicion-educativa-tecnica-y-especializada.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 47.14 →](../../47/14/README.md)**

[⏮ Bloque 46](../../../partes/46-escena-pantalla-y-produccion-de-obras.md) · [Bloque 48 ⏭](../../../partes/48-etica-sostenibilidad-y-responsabilidad-editorial.md)

</div>

---

**Roles que más usan esta parte:** [Mediador/a lector y bibliotecario/a escolar](../../../roles/mediador-lector-bibliotecario-escolar.md) · [Docente y tallerista de escritura](../../../roles/docente-tallerista-escritura.md)

## Antes de empezar

En Edición de mapas, atlas y cartografía decidiste qué entra en una página, con qué nombre y bajo qué regla. Un diccionario, una enciclopedia o un repertorio plantean lo mismo a otra escala: miles de entradas que deben parecer escritas por una sola mano. De la parte de lenguaje traes Semántica, pragmática y registro; de Glosario y apéndices, la idea de definir sin circularidad; de Metadatos, identificadores y descubribilidad, la conciencia de que encontrar es parte de la obra.

El caso conductor es inventado. Un grupo de artesanos encuadernadores quiere publicar un pequeño diccionario del oficio. Han reunido trescientas fichas escritas por seis personas. Una dice «Cabezada: la cabezada es una cabezada que se pone en la cabeza del libro». Otra define «guarda» con tres párrafos de historia y no menciona qué es. «Lomo» aparece dos veces con contenidos distintos. La editora Estela Benítez tiene que convertir ese montón en una obra de consulta.

Vas a producir un archivo llamado `entradas-modelo.md`: cinco entradas con un esquema uniforme y la guía de estilo que las gobierna.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Distinguir macroestructura y microestructura y diseñar ambas para un público.
2. Definir un criterio de inclusión y aplicarlo con coherencia.
3. Redactar definiciones claras, sin circularidad y con género próximo y rasgos distintivos.
4. Organizar sentidos, etiquetas de uso, ejemplos y remisiones.
5. Elaborar la guía de estilo de una obra de consulta y comprobar su cumplimiento.
6. Planificar la revisión, la actualización y el registro de cambios.
7. Probar la obra con tareas de consulta reales.

## Por qué importa

Nadie lee un diccionario como una novela: se entra con una duda y se espera salir con una respuesta. Una entrada inconsistente obliga a adivinar; una definición circular no informa; una remisión rota deja en el vacío. Además, las obras de consulta adquieren autoridad: lo que incluyen parece legítimo, lo que excluyen parece no existir. El criterio con que se decide tiene consecuencias sobre cómo una comunidad ve sus propias palabras.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Lemario | Selecciona las cabeceras | Define el alcance de la obra |
| Microestructura | Ordena cada entrada | Permite encontrar datos sin releer |
| Definición | Delimita un sentido | Es el núcleo de la utilidad |
| Remisión | Conecta entradas | Evita repeticiones y contradicciones |
| Guía de estilo | Fija decisiones | Permite que muchas manos escriban igual |

## La idea, paso a paso

### Obras de consulta: un género de uso

Una **obra de consulta** está hecha para buscar: diccionarios, glosarios, enciclopedias, repertorios, índices de autores, guías de campo. No se recorre en orden. Por eso su calidad depende de la predictibilidad: el lector aprende el esquema en la primera entrada y lo espera en la milésima.

Los tipos se distinguen por lo que responden. El **diccionario** de lengua dice qué significa y cómo se usa una palabra. El **glosario** define términos de un campo para quien lo necesita. La **enciclopedia** explica cosas, personas y hechos. El **repertorio** reúne datos de un conjunto, como obras de un autor. La obra de los encuadernadores es un glosario especializado, con algo de enciclopedia cuando explica técnicas.

### Macroestructura y microestructura

![Cuatro capas de un diccionario: macroestructura, lemas y su orden, microestructura de cada entrada y red de remisiones](../../../assets/diagramas/clases/47-13-1.svg)

La figura separa lo que organiza el conjunto de lo que organiza cada entrada. La **macroestructura** es la arquitectura: preliminares, guía de uso, entradas, apéndices, índices, y el orden de las entradas. La **microestructura** es la forma interna de cada una. Lo que sostiene es que las decisiones de arriba condicionan las de abajo: si se ordena alfabéticamente, las relaciones temáticas tendrán que expresarse con remisiones o índices. La figura no representa orden de lectura; el lector entra por el lemario.

### Orden alfabético o temático

El orden alfabético permite encontrar por el nombre, pero separa lo relacionado. El temático agrupa (materiales, herramientas, partes del libro) y ayuda a aprender, pero exige saber dónde buscar. Muchas obras usan un orden principal y un índice para el otro. Para el diccionario del oficio, orden alfabético con un índice temático permite ambas entradas.

El alfabetizado tiene decisiones propias: cómo se ordenan las expresiones de varias palabras, si las tildes afectan, dónde va la «ñ», qué pasa con artículos y números. Fija la regla y aplícala automáticamente si es posible.

### El lemario: qué entra

El **lema** es la forma que encabeza la entrada; el **lemario**, el conjunto de lemas. Decidir qué entra requiere un criterio: por ejemplo, términos propios del oficio de encuadernación usados en los talleres participantes, excluyendo palabras generales salvo que tengan un sentido especial. Un término puede entrar aunque sea raro si se necesita para entender otro.

Registra los términos que se rechazan y por qué. Ahorra discusiones repetidas. Y revisa la distribución: si hay cien herramientas y tres materiales, quizá el criterio reflejó quién escribió más.

### La forma del lema

Fija cómo se escribe cada cabecera: singular o plural, masculino y femenino, infinitivo para acciones, variantes regionales. Una variante puede tener su propia entrada corta que remita a la principal: «capitel, véase cabezada», si así lo confirman quienes usan los términos. No inventes equivalencias: cada variante se comprueba.

### El esquema de la entrada

Un esquema posible para este glosario: lema en negrita, categoría gramatical, área o etiqueta, definición, ejemplo de uso, nota técnica breve cuando haga falta, variantes, remisiones y fuente o informante. No todo es obligatorio, pero el orden sí es fijo. El ejemplo se escribe en cursiva o entre comillas según la guía, y se distingue de la definición.

### Definir sin circularidad

Una definición **circular** usa la palabra definida, o dos entradas se definen una por otra. «La cabezada es una cabezada» no informa. Un esquema clásico y útil es el **género próximo y diferencia específica**: se nombra la clase inmediata a la que pertenece la cosa y lo que la distingue. «Cabezada: cinta o cordón bordado que se coloca en los extremos del lomo, por dentro, para reforzarlo y rematarlo».

Usa palabras más conocidas que la definida, o definidas en la propia obra. Si un término de la definición es del oficio, asegúrate de que tenga entrada y remisión. Verifica con un ejemplo: ¿la definición incluye todos los casos que debe y excluye los que no? «Lomo: parte del libro» incluye también la cubierta, así que es demasiado amplia.

### Definiciones y explicaciones

Una definición responde qué es. La explicación técnica, cómo se hace o por qué. Mezclarlas alarga y confunde. La definición va primero y breve; la explicación, si aporta, en una nota separada. La historia va al final o en apéndice. El lector que consulta deprisa debe tener la respuesta en la primera línea.

### Sentidos múltiples

Una palabra puede tener varios sentidos. Se numeran, con un criterio de orden declarado: del más usado en el oficio al menos, del general al específico o por origen. No crees un sentido por cada contexto: agrupa usos que significan lo mismo. La prueba es sustituir la definición en los ejemplos.

### Etiquetas de uso

Las etiquetas informan restricciones: región, registro, técnica, época. «Arcaico», «rioplatense», «en talleres tradicionales». Deben estar definidas en las preliminares y aplicarse con evidencia. Una etiqueta puesta por impresión de una sola persona puede marcar como incorrecto lo que es común en otro lugar. Las etiquetas valorativas merecen especial cuidado: cuando una palabra es ofensiva, decirlo informa y protege.

### Descriptivo y prescriptivo

![Comparación entre una entrada descriptiva, que registra el uso, y una prescriptiva, que recomienda una forma](../../../assets/diagramas/clases/47-13-3.svg)

La figura distingue registrar de recomendar. Lo que se ve es que una obra puede hacer ambas cosas y debe decirlo. La conclusión es que el lector necesita saber si «se usa» o «se recomienda». La comparación deja de ser tajante en obras de referencia normativas, que describen usos para luego recomendar; entonces las dos voces se distinguen con fórmulas estables como «también se dice» y «se prefiere».

### Los ejemplos

Un ejemplo muestra el término en contexto y confirma el sentido. Puede venir de un texto real, con fuente y respeto de los derechos, o ser construido y señalado. «La *cabezada* asoma apenas por el lomo de los tomos encuadernados en piel». Un ejemplo que repite la definición no añade nada. Evita ejemplos con estereotipos.

### Remisiones

Una remisión conecta: «véase», «compárese», «sinónimo», «parte de». Cada una significa algo distinto y se define. Dos reglas: toda remisión apunta a una entrada que existe, y si A dice que B es lo contrario, B no contradice a A. Gestiona las remisiones como datos, como las concordancias jurídicas, y compruébalas automáticamente.

### Guía de estilo de la obra

Es el documento que hace posible que seis personas escriban como una: criterio de inclusión, forma de lema, orden de campos, puntuación, abreviaturas, etiquetas, tipos de remisión, cómo citar fuentes y cómo tratar nombres propios. Incluye ejemplos correctos e incorrectos. Se actualiza cuando aparece un caso nuevo y se registra el cambio. La de tu obra se relaciona con lo aprendido en Uso de la hoja de estilo editorial.

### Fuentes y autoridad

Cada definición debería poder justificarse: diccionarios generales, obras técnicas, textos del oficio, testimonios de practicantes. Cita con respeto a derechos: no copies definiciones ajenas; redacta las propias y menciona las fuentes consultadas. El Diccionario de la lengua española de la Real Academia y sus Academias es una referencia para la lengua general, no necesariamente para los sentidos del taller.

### El recorrido de una entrada

![Secuencia de seis pasos para redactar una entrada: decidir inclusión, reunir ejemplos, delimitar sentidos, definir, revisar coherencia y remitir](../../../assets/diagramas/clases/47-13-2.svg)

La secuencia muestra que la redacción llega después de decidir y de reunir evidencia. Lo que se ve es que la definición se apoya en usos observados y que la revisión de coherencia es un paso propio, no una lectura de paso. La conclusión es que repartir el trabajo por entradas exige que cada persona siga las mismas etapas, o las diferencias aparecerán al juntar. La figura deja de valer en obras de datos, como un repertorio de fechas, donde el núcleo es la verificación de cada dato más que la definición de sentidos.

Conviene que quien redacta no sea quien revisa la coherencia global. La segunda persona lee muchas entradas seguidas y ve lo que ninguna autora aislada ve: que «herramienta» y «instrumento» se usan como clases distintas sin motivo, que un sentido falta, que dos definiciones se copian.

### Redactar para una pregunta rápida

La primera línea de cada entrada carga el peso. Empieza por el núcleo: la clase de cosa y lo que la distingue. No comiences con «se trata de», «es aquello que» ni con una historia. Evita los paréntesis encadenados y las frases de cinco líneas. Si la explicación técnica exige varios párrafos, crea un apartado claramente separado o una nota, para que la persona que tiene prisa no lo tenga que atravesar.

La extensión de las entradas debe tener un criterio. Si los términos principales tienen entradas largas y los accesorios una línea, está bien; si las longitudes reflejan quién escribió más, está mal. Fija rangos orientativos en la guía y revisa las excepciones.

### Coherencia terminológica dentro de la obra

Los términos que aparecen dentro de las definiciones deben ser los mismos que se usan como lemas. Si la entrada de «guarda» dice «cubierta» y el lemario solo tiene «tapa», el lector no sabrá si son la misma cosa. Construye la lista de términos usados en las definiciones y compárala con el lemario: cada uno es general, y se puede dar por sabido, o especializado, y entonces necesita entrada o una variante que remita.

Las clases de cosas, los «géneros próximos», forman un sistema. Si unas herramientas se definen como «utensilio», otras como «instrumento» y otras como «aparato» sin diferencia real, el lector creerá que hay distinciones. Elige un término por clase y justifica las excepciones.

### Las preliminares: cómo usar la obra

Una página que explique el esquema de una entrada, con una entrada de ejemplo señalada parte por parte, evita que el lector adivine abreviaturas. Lista de abreviaturas y etiquetas, criterio de inclusión, orden alfabético, significado de las marcas de remisión, fecha de cierre y forma de avisar errores. Es la parte que menos se lee y la que más ayuda cuando algo desconcierta; escríbela breve.

### El índice temático

En un glosario de oficio, el índice por temas permite descubrir lo que no se sabe nombrar. Quien quiere saber qué herramientas hay para coser no conoce los nombres. Agrupa por partes del libro, materiales, herramientas, operaciones. Cada término puede figurar en más de un grupo. El índice se genera de las etiquetas de cada entrada, así que las etiquetas deben ponerse con cuidado desde el principio y no al final.

### Imágenes en obras de consulta

Una figura de las partes del libro explica en un instante lo que veinte entradas explican a medias. Numera las partes y remite cada número al lema. La imagen necesita la misma verificación que el texto: un rótulo mal colocado enseña un nombre equivocado. Ofrece descripción textual, porque las partes del libro deben poder comprenderse sin ver el dibujo, y asegúrate de que las líneas guía no se crucen.

### Gestionar la obra como una base de datos

A partir de unas decenas de entradas, un documento corrido se vuelve difícil de mantener. Una hoja de cálculo o una base de datos con campos separados permite filtrar, revisar abreviaturas, detectar entradas sin ejemplo y generar índices. Cada campo tiene reglas de formato. La maqueta se produce desde los datos, y las correcciones se hacen en los datos, nunca solo en la página, porque se perderían en la siguiente generación.

Guarda el historial de cambios: quién, qué y por qué. En una obra que se actualiza, saber que una definición cambió y desde cuándo permite responder a quienes la citan.

### Actualizar sin romper

El vocabulario cambia y aparecen términos nuevos. Define disparadores de revisión, como avisos de usuarios, nuevas técnicas o una fecha anual, y el procedimiento para añadir una entrada: verificar el criterio, redactar, revisar coherencia, ajustar remisiones y anotar. Al borrar o fusionar una entrada, deja una remisión desde el lema antiguo, para que quien lo buscaba encuentre el nuevo. La fecha de cierre visible indica hasta cuándo se revisó.

### Probar una definición

Antes de darla por buena, somete cada definición importante a tres pruebas. La de **sustitución**: pon la definición en lugar del término dentro de un ejemplo y comprueba que la frase sigue teniendo sentido, aunque quede larga. La de **inclusión y exclusión**: busca un caso que deba entrar y otro parecido que deba quedar fuera. La de **desconocido**: pide a alguien ajeno al campo que diga con sus palabras qué entendió, o que señale la cosa en una figura. Cada prueba encuentra un tipo de fallo distinto: la primera, errores de categoría gramatical; la segunda, amplitud; la tercera, palabras que solo el especialista entiende.

No todas las definiciones merecen las tres. Aplica el esfuerzo a las que sostienen otras, porque si el término «cuadernillo» está mal definido, arrastran el error «costura», «pliego» y todo lo que se define a partir de él.

### Puntuación y tipografía de la entrada

La tipografía hace el trabajo de guía que el texto no puede hacer. Lema en negrita, categoría en cursiva, ejemplos distinguidos, remisiones con el destino en negrita. Cada recurso tiene una sola función y se usa siempre igual. Si la cursiva marca ejemplos, no la uses también para términos extranjeros sin otra señal. Define además la puntuación: punto tras cada bloque, coma entre variantes, punto y coma entre sentidos. Estas decisiones parecen menores y son las que hacen que la obra se lea de un vistazo.

En la versión digital las marcas tipográficas deben conservarse como estructura y no solo como aspecto, para que un lector de pantalla distinga lema, definición y ejemplo.

### Lengua, género y respeto

La forma de las cabeceras y de los ejemplos refleja quién hace las cosas. Un diccionario de oficio donde todos los ejemplos presentan a un «maestro» y a una «ayudante» dice algo que nadie decidió decir. Revisa los ejemplos con esa mirada. Para los nombres de oficios, decide cómo se registran las formas masculina y femenina y aplícalo con regularidad. Cuando un término es despectivo o ha cambiado de sentido, la etiqueta lo informa; eliminarlo puede ocultar la historia, y dejarlo sin aviso puede hacerlo pasar por neutro.

### Fuentes de uso y memoria de los talleres

En un oficio, buena parte del vocabulario no está escrita. La recogida requiere entrevistas: pregunta cómo se llama cada cosa, en qué situación se dice, con qué otras palabras, y pide que señalen. Registra quién informa, su taller, la fecha y el permiso para citar. Cuando dos informantes difieren, no es un problema a resolver sino un dato a registrar. Las grabaciones de voces son datos personales: pide consentimiento, explica el uso y ofrece anonimato.

Atribuye a quienes aportan el vocabulario. Un glosario de artesanos hecho sin su participación y sin reconocimiento toma lo que no le pertenece, aunque las palabras sean de todos.

### Extensión del proyecto y ritmo de trabajo

Antes de escribir, calcula. Trescientas entradas a unos minutos de redacción, más revisión, comprobación de remisiones e imágenes, son muchas semanas de varias personas. Haz un lote piloto de veinte, mide cuánto tarda cada etapa y ajusta el alcance. Es preferible una obra de doscientas entradas revisadas a una de quinientas sin coherencia. Acuerda quién decide cuando el equipo no se pone de acuerdo, o las discusiones se repetirán cada semana.

### Contraejemplo de glosario que parece completo

Un glosario ficticio ofrece quinientas entradas en letra apretada. Impresiona por volumen. Pero muchas definiciones son sinónimos en cadena, algunas remiten a términos ausentes, los ejemplos repiten la definición y la mitad de las entradas describen herramientas que nadie usa ya, sin decirlo. El lector que busca una operación concreta no la encuentra porque está nombrada de una forma que solo el autor emplea. La cantidad no compensa la falta de criterio. Una obra pequeña, coherente y probada resuelve más dudas que una enorme que obliga a desconfiar.

### Siglas, plurales y expresiones

Decide cómo se ordenan las siglas, si la entrada principal es la sigla o la expresión completa, y crea la remisión desde la otra. Las expresiones de varias palabras, como «costura a la greca», plantean dónde se ponen: bajo «costura» o bajo su primera palabra significativa. No hay respuesta única; sí una regla declarada. Los plurales con sentido propio, como ciertos nombres de materiales, pueden requerir entrada aparte. Anota cada decisión en la guía con un ejemplo, y revisa que no se cree una tercera forma al año siguiente.

### Derechos de las definiciones

Redactar definiciones a partir de otras obras exige cuidado. Los hechos no son propiedad de nadie, pero la forma concreta de una definición puede estar protegida, y copiar un lemario completo con su selección puede vulnerar derechos sobre la compilación según la ley aplicable. Lee varias fuentes, comprende la cosa, cierra las fuentes y redacta. Después compara para detectar coincidencias involuntarias. Guarda la lista de obras consultadas y menciona las que sirvieron de base. Esto no es asesoría legal.

### Revisar el conjunto, no solo las entradas

Cuando todas las entradas existen, hace falta una lectura transversal. Ordena por campos y mira columnas: todas las categorías gramaticales juntas, todos los ejemplos, todas las etiquetas. Las irregularidades saltan a la vista, como una categoría escrita de dos formas o un grupo entero sin ejemplos. Busca además las definiciones que empiezan igual, porque pueden esconder un copiar y pegar, y las entradas cuyo lema aparece dentro de su propia definición. Son controles sencillos que una máquina puede hacer y que conviene ejecutar antes de cada entrega.

Otra pasada útil es la de los pares: sinónimos, antónimos y partes de un todo. Si A es parte de B, B debe mencionarlo o al menos no negarlo. Si dos términos se presentan como sinónimos, sus definiciones no pueden decir cosas distintas; si difieren en algo, no son sinónimos plenos y conviene explicarlo.

### El formato de la obra

El tamaño del libro, el número de columnas, el cuerpo de letra y las cabeceras de página con el primer y último lema de cada página afectan la consulta. Las cornisas son imprescindibles: permiten encontrar una palabra hojeando. Dos columnas estrechas suelen leerse mejor que una línea larga, pero no si el cuerpo es diminuto. Prueba una página compuesta con entradas reales, largas y cortas mezcladas, antes de fijar el diseño, y comprueba que una entrada no quede partida de modo que la definición empiece en una página y siga en la otra sin señal.

### Versiones y ediciones

Cada edición declara lo que cambió respecto de la anterior: entradas nuevas, modificadas y retiradas. Quien cita una definición necesita saber cuál. En digital, un identificador estable por entrada permite enlazarla aunque cambie de orden, y la fecha de la versión se muestra con la entrada.

### Atender a quien consulta desde otra lengua o nivel

No todas las personas que consultan dominan el español de la obra o el vocabulario del oficio. Un aprendiz extranjero puede necesitar la forma en su lengua como remisión o una figura que sustituya la palabra que falta. Un lector curioso puede querer una explicación más sencilla. Decide a quién sirve la obra antes de añadir traducciones, porque cada lengua multiplica el trabajo de verificación. Si ofreces equivalencias, haz que las confirme un practicante que hable esa lengua, ya que las traducciones literales de términos técnicos suelen ser falsas: dos palabras que se parecen pueden nombrar cosas distintas.

### Cómo saber si la obra ya está lista

Define criterios de cierre comprobables: todas las entradas con los campos obligatorios, cero remisiones rotas, cero lemas sin definición, etiquetas definidas, muestra de definiciones probadas y al menos una tanda de tareas de consulta superada. Sin criterios, un diccionario nunca termina, porque siempre hay un término más. La fecha de cierre pone límite, y las palabras que lleguen después quedan anotadas para la siguiente edición.

### Enciclopedias y repertorios: cuando el dato es el centro

En una enciclopedia la entrada explica y en un repertorio enumera datos, como las ediciones de una obra o las fechas de una trayectoria. Cambia el riesgo: un año equivocado se copia como hecho. Cada dato necesita fuente, y las discrepancias se anotan en lugar de resolverse por intuición. Las biografías de personas vivas requieren cuidado adicional con la intimidad y con lo que no esté contrastado. Un esquema fijo, como nombre, fechas, lugar, aportación y obras, permite comparar y también delata las entradas en las que falta algo. Cuando un campo se desconoce, se escribe que se desconoce; dejarlo en blanco parece un olvido y lleva a que alguien lo rellene de memoria.

### Las entradas de nombres propios

Los nombres de personas y lugares plantean reglas propias: se ordenan por apellido o por nombre según el uso de cada tradición, y los apellidos compuestos o con partículas no se ordenan igual en todas las lenguas. Decide la regla, ponla en las preliminares y crea remisiones desde las formas alternativas.

### Avisar errores y responder

Ninguna obra de consulta queda libre de fallos. Una obra de consulta invita a que la corrijan. Ofrece un canal visible, pide que el aviso indique la entrada y la fuente en que se apoya, y responde aunque sea para decir que se revisará. Registra los avisos recibidos, la decisión y la fecha. Quien descubre que su corrección se atendió vuelve a ayudar, y la obra mejora con ojos que el equipo no tiene.

### Cuando la obra es de muchas manos

Con varios autores, establece un periodo de prueba: cada persona redacta tres entradas, se comparan y se ajusta la guía antes de escribir las demás. Es mucho más barato descubrir en tres entradas que alguien pone la historia primero que hacerlo en sesenta. Celebra reuniones breves para resolver casos dudosos y registra las decisiones con ejemplos en la guía. Atribuye las contribuciones según lo acordado.

## Ejemplo guiado

### Caso 1: cinco entradas del oficio

Las definiciones son ilustrativas y deberían ser confirmadas por practicantes.

**Antes:** «Cabezada: la cabezada es una cabezada que se pone en la cabeza del libro».

**Después:**

> **cabezada** *f.* (Encuadernación) Cordón o cinta, a menudo bordado, que se fija en los extremos del lomo de un libro cosido para reforzarlo y rematarlo. *La cabezada roja asoma sobre los cuadernillos.* Véase **lomo**.
>
> **cuadernillo** *m.* (Encuadernación) Conjunto de hojas dobladas y encajadas que se cosen juntas. Compárese **pliego**.
>
> **guarda** *f.* (Encuadernación) Hoja que une el interior del libro con la tapa; una mitad se pega a la tapa y la otra queda libre. Véase **tapa**.
>
> **lomo** *m.* (Encuadernación) Parte del libro opuesta al corte delantero, donde se unen los cuadernillos o las hojas. Véase **cabezada**.
>
> **plegadera** *f.* (Encuadernación) Instrumento plano y liso, de hueso u otro material, usado para marcar y asentar dobleces. Véase **pliego**.

Estela ha reducido la historia de la guarda a una nota aparte y ha fundido las dos entradas de «lomo», conservando la información que se apoyaba en el uso confirmado por dos artesanas. Las entradas de «pliego» y «tapa», remitidas, se añaden al lemario para que no queden rotas.

### Caso 2: un desacuerdo entre talleres

Dos talleres llaman de forma distinta a la misma herramienta. Estela no elige en privado. Registra ambos nombres con su región y el número de informantes, escoge como lema el más extendido según el criterio declarado y crea una remisión desde el otro, con etiqueta. Los talleres aceptan la solución porque ninguno desaparece y la regla queda escrita.

### Caso 3: la prueba de consulta

Estela pide a una aprendiz que encuentre qué es la cinta que se ve arriba del lomo. La aprendiz no conoce «cabezada» y busca «cinta» y «adorno» sin éxito. El índice temático, que agrupaba las partes del libro, la lleva por fin al término. El hallazgo mueve dos decisiones: una entrada «cinta del lomo, véase cabezada» en el lemario, porque así lo llaman quienes empiezan, y una figura con las partes numeradas al principio. Una segunda prueba, con otra persona, resuelve la misma tarea en el primer intento. Con dos personas no se demuestra nada general, pero el cambio responde a un problema observado y queda anotado con su fecha.

## Práctica

### Taller: cinco entradas y su guía

**Materiales.** Un campo que conozcas (cocina, jardín, un deporte), papel o editor de texto, al menos una persona practicante a quien preguntar o una fuente documentada.

**Tiempo.** Unas tres horas.

1. **Público y tarea (15 min).**
2. **Criterio de inclusión (20 min).** Escribe lo que entra y lo que no.
3. **Esquema (25 min).** Campos y orden.
4. **Recoger usos (30 min).** Ejemplos y fuentes.
5. **Cinco entradas (45 min).** Con remisiones cruzadas.
6. **Guía de estilo (30 min).** Reglas y contraejemplos.
7. **Prueba (25 min).** Alguien busca tres respuestas y anota dudas.

**Entregables.** `entradas-modelo.md`, `guia-estilo-obra.md` y `prueba-consulta.md`.

## Ejercicios

### 1. Rompe círculos

Reescribe cinco definiciones circulares o vacías.

**Criterio de aceptación:** ninguna usa el lema ni se cierra en bucle. **Pista:** sigue el género próximo.

### 2. Demasiado ancha, demasiado estrecha

Pon a prueba una definición con casos y no casos.

**Criterio:** se muestra un caso que excluye mal o incluye mal y la corrección. **Solución comentada:** «silla: mueble para sentarse» incluye también bancos y sofás.

### 3. Orden de sentidos

Ordena los sentidos de una palabra polisémica con un criterio declarado.

**Criterio:** otra persona puede aplicar la regla y obtener el mismo orden. **Pista:** define «más usado» con fuente.

### 4. Remisiones rotas

Revisa veinte entradas de una obra y comprueba sus remisiones.

**Criterio:** lista de destinos inexistentes o contradictorios. **Pista:** haz una tabla de origen y destino.

### 5. Añade a la guía

Encuentra un caso que tu guía no resuelve y redacta la regla.

**Criterio:** la regla se aplica a otros dos casos parecidos sin excepciones. **Pista:** las expresiones de varias palabras suelen producirlos.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Definición circular | Se define con la propia palabra | Género próximo y diferencia |
| Entradas desiguales | Sin esquema ni guía | Plantilla obligatoria |
| Historia antes que significado | Autor entusiasta | Definición primero, nota aparte |
| Remisiones a la nada | Cambios sin comprobar | Verificación automática |
| Sesgo de selección | Quién escribió más | Revisar distribución y criterio |
| Etiquetas arbitrarias | Opinión sin evidencia | Definirlas y documentarlas |

El error más dañino es la falta de criterio de inclusión, porque produce una obra que no se puede explicar ni corregir. El más visible, la inconsistencia, que hace dudar de todas las entradas.

## Autoevaluación

**1. ¿Qué diferencia macroestructura y microestructura?**

<details><summary>Respuesta</summary>

La primera organiza la obra y el orden de entradas; la segunda, la información dentro de cada una.

</details>

**2. ¿Por qué una definición circular no sirve?**

<details><summary>Respuesta</summary>

Porque quien no sabe la palabra no aprende nada: la explicación remite a lo mismo que se pregunta.

</details>

**3. ¿Para qué sirve declarar el criterio de inclusión?**

<details><summary>Respuesta</summary>

Para decidir con coherencia, explicar ausencias y permitir que se discuta y revise.

</details>

**4. ¿Qué dos comprobaciones debe superar una remisión?**

<details><summary>Respuesta</summary>

Que el destino exista y que la relación anunciada sea coherente con lo que dice esa entrada.

</details>

**5. ¿Puede una obra describir y prescribir?**

<details><summary>Respuesta</summary>

Sí, si distingue con fórmulas estables lo que registra de lo que recomienda.

</details>

**6. ¿Cómo tratas un término con nombres distintos en dos regiones?**

<details><summary>Respuesta</summary>

Con lema según criterio declarado, variante etiquetada y remisión, sin borrar la otra forma.

</details>

**7. ¿Cómo sabes si la obra se puede consultar bien?**

<details><summary>Respuesta</summary>

Dando tareas de búsqueda a personas del público y observando cuánto tardan y dónde dudan.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Lema | headword | Forma que encabeza una entrada. |
| Lemario | headword list | Conjunto de lemas de la obra. |
| Macroestructura | macrostructure | Organización general de una obra de consulta. |
| Microestructura | microstructure | Orden interno de cada entrada. |
| Remisión | cross-reference | Envío de una entrada a otra. |
| Etiqueta de uso | usage label | Marca que indica restricción de uso. |
| Circularidad | circularity | Definición que se explica con lo que define. |
| Glosario | glossary | Lista de términos de un campo con sus definiciones. |

## Evidencia y criterio de aceptación

El artefacto es `entradas-modelo.md`: cinco entradas con esquema uniforme y guía de estilo.

Lista de verificación:

- El criterio de inclusión está escrito.
- Las cinco entradas siguen el mismo orden de campos.
- Ninguna definición es circular.
- Las remisiones apuntan a entradas que existen o se crean.
- Las etiquetas están definidas.
- Las fuentes o informantes constan.
- Hay una prueba de consulta con resultados.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Definiciones | Vagas o circulares | Claras | Probadas con casos y no casos |
| Coherencia | Entradas desiguales | Esquema uniforme | Guía que cubre casos difíciles |
| Consulta | Sin prueba | Se encuentra | Se mide con tareas y se corrige |

## Límites

No aprendes lexicografía académica ni gestión de corpus, que tienen métodos propios. Las obras especializadas necesitan expertos del campo. Las definiciones que tocan personas, identidades o grupos exigen sensibilidad y consulta. No copies definiciones protegidas; redacta las tuyas.

La inteligencia artificial puede producir definiciones fluidas con errores, sentidos inexistentes o ejemplos inventados presentados como citas. No la uses como fuente de uso; verifica cada dato y declara su empleo. En digital, ofrece búsqueda tolerante a tildes y variantes, texto seleccionable y estructura navegable.

### ¿Cuántos ejemplos necesita una entrada?

Los que ayuden a distinguir el sentido. Uno basta en términos claros; dos pueden ser útiles cuando hay una construcción habitual o un matiz. Ejemplos repetidos solo ocupan sitio.

### ¿Qué hago con términos que solo una persona usa?

Regístralos aparte y decide según el criterio. Si la obra describe el vocabulario compartido del oficio, pueden quedar fuera o entrar con una etiqueta que lo diga. No los presentes como de uso general.

### ¿Puedo publicar solo en digital y olvidar el orden alfabético?

La búsqueda reemplaza en parte al orden, pero no la navegación ni las remisiones. Hace falta decidir cómo se descubren términos que la persona no conoce: índices temáticos, entradas relacionadas y categorías.

## Fuentes

- Sidney I. Landau, *Dictionaries: The Art and Craft of Lexicography*, Cambridge University Press. Qué respalda: la estructura y la redacción de diccionarios (sugerida, no consultada en esta versión).
- B. T. Sue Atkins y Michael Rundell, *The Oxford Guide to Practical Lexicography*, Oxford University Press. Qué respalda: planificación, lemario y entrada (sugerida, no consultada en esta versión).
- Manuel Seco, *Estudios de lexicografía española*. Qué respalda: la definición en lexicografía del español (sugerida, no consultada en esta versión).
- Real Academia Española y Asociación de Academias de la Lengua Española, *Diccionario de la lengua española*. Qué respalda: ejemplo de obra con macro y microestructura (sugerida, no consultada en esta versión).
- ISO 704, *Terminology work. Principles and methods*. Qué respalda: principios de definición terminológica (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Se apoya en Semántica, pragmática y registro, en Historia del lenguaje y de la escritura, en Bibliografía, glosario y apéndices y en Metadatos, identificadores y descubribilidad.

El siguiente paso es Edición de libros ilustrados y álbumes. De las entradas uniformes pasas a una obra donde cada doble página es distinta y aun así todo debe conversar.

---

<div align="center">

**[← Clase 47.12](../../47/12/README.md) · [📘 Bloque 47](../../../partes/47-edicion-educativa-tecnica-y-especializada.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 47.14 →](../../47/14/README.md)**

[⏮ Bloque 46](../../../partes/46-escena-pantalla-y-produccion-de-obras.md) · [Bloque 48 ⏭](../../../partes/48-etica-sostenibilidad-y-responsabilidad-editorial.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
