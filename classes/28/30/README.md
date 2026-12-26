<div align="center">

# 📗 Clase 28.30 — Proyecto: dossier editorial de un artículo hasta su publicación

**Bloque 28 · Publicación científica y editorial académica · clase 30 de 30**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 28.29](../../28/29/README.md) · [📘 Bloque 28](../../../partes/28-publicacion-cientifica-y-editorial-academica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 29.01 (otro bloque) →](../../29/01/README.md)**

[⏮ Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [Bloque 29 ⏭](../../../partes/29-revistas-y-publicaciones-seriadas.md)

</div>

---

**Roles que más usan esta parte:** [Divulgador/a científico](../../../roles/divulgador-cientifico.md) · [Editor/a académico y científico](../../../roles/editor-academico-cientifico.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md)

## Antes de empezar

Este es el cierre del bloque. Has recorrido el ecosistema de la publicación científica, los tipos de publicación, la revisión por pares, el acceso abierto, la estructura y preparación del manuscrito, las cartas de respuesta y las decisiones, las plataformas, el XML, las citas y estilos, las figuras, los datos, la indexación, los indicadores, la integridad, las retractaciones, los derechos, los repositorios, los preprints, los libros, los volúmenes, la edición crítica, la edición digital, la traducción y la divulgación. No vas a repetirlo todo. Vas a hacer que las piezas funcionen juntas sobre un solo artículo.

El caso que seguirás, ficticio de principio a fin, es este. La revista inventada Cuadernos de Alfabetización recibe un artículo de Ximena Contreras y Sergio Robles, personajes inventados, sobre un programa de lectura en bibliotecas de una comuna también inventada. Trae problemas realistas: una figura tomada de un libro, una tabla que no cuadra, un resumen que promete causalidad, referencias en dos estilos y un formulario de consentimiento que el equipo no adjuntó. Tú eres la coordinación editorial: debes llevarlo desde la recepción hasta la publicación y dejar constancia de cada paso.

Vas a producir un dossier completo: una carpeta `dossier-articulo/` con un índice, un registro de decisiones y los documentos de cada fase. El criterio central es que un tercero que no participó pueda reconstruir la historia editorial del artículo.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Organizar un proyecto editorial completo de un artículo con fases, responsables y plazos.
2. Aplicar listas de verificación de envío y de publicación, y registrar su resultado.
3. Gestionar informes, carta de respuesta y decisión con razones visibles.
4. Preparar el texto final: referencias normalizadas, figuras con permisos, marcado o plantilla y metadatos.
5. Elegir y declarar licencia, identificadores, depósito y declaraciones, incluida la de uso de IA.
6. Detectar un problema de integridad o de derechos y actuar con proporción.
7. Entregar un dossier que otra persona pueda auditar.

## Por qué importa

Un artículo publicado deja ver muy poco de su historia. No se ve que una tabla fue corregida, que una figura se sustituyó porque no había permiso, ni por qué se aceptó pese a un informe crítico. Esa historia importa cuando alguien cuestiona el trabajo, cuando cambia el equipo de la revista o cuando hay que decidir sobre una corrección. Sin documentos, las respuestas dependen de la memoria de quien ya no está.

El dossier es además la forma en que una revista demuestra, con hechos, que hace lo que dice que hace. Y para quien aprende, es la prueba de que sabe integrar todo: no una colección de ejercicios sueltos, sino una cadena de decisiones coherente.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Índice y registro | Narran qué pasó y por qué | Permiten auditar sin preguntar a nadie |
| Listas de verificación | Comprueban requisitos antes de avanzar | Evitan errores que luego cuestan caro |
| Revisión y decisión | Informes, respuesta y resolución motivada | Sostienen la confianza en el proceso |
| Producción | Referencias, figuras, marcado y metadatos | Convierte un manuscrito en un registro |
| Publicación y después | Licencia, identificadores, depósito, correcciones | Hace que dure y se pueda usar |

## La idea, paso a paso

### Qué es un dossier editorial

Un **dossier editorial** es el conjunto ordenado de documentos que permite reconstruir cómo un texto llegó a publicarse. No es un archivo de todo lo que existió: es una selección con índice, en la que cada decisión importante apunta al documento que la justifica. Se distingue de una carpeta de trabajo, donde conviven borradores sin explicación, por tres propiedades: está indexado, está fechado y conecta decisiones con pruebas.

Piensa en el criterio de aceptación de esta clase como una prueba: alguien ajeno abre la carpeta y debe poder contestar, sin escribirte, quién envió qué y cuándo, qué dijeron los revisores, qué cambió y por qué, quién decidió, qué permisos había y bajo qué licencia salió.

### Las capas del dossier

![Cuatro niveles anidados del dossier: índice, decisiones, documentos de trabajo y productos publicados](../../../assets/diagramas/clases/28-30-3.svg)

Las cuatro capas van del índice a los productos publicados. La figura sostiene que un buen dossier se lee de arriba abajo, empezando por una historia breve antes de llegar a los archivos. Deja de valer si se piensa como estructura de carpetas obligatoria: lo importante es la relación entre índice, decisiones y documentos, no los nombres exactos.

### Del alcance al calendario

Un proyecto sin plazos se alarga hasta que alguien se cansa. Antes de empezar, define el alcance: un solo artículo, desde el envío hasta un depósito o una corrección simulada; con qué profundidad de producción, por ejemplo marcado de un fragmento o del texto completo; y qué queda fuera. Después, arma un calendario hacia atrás desde la fecha de entrega, como aprendiste con los volúmenes colectivos, y asigna a cada fase un margen.

Los plazos de una revisión real son de semanas o meses; en tu práctica puedes comprimirlos, pero conserva el orden y marca las fechas ficticias como tales. Lo que no conviene comprimir son los controles: si por falta de tiempo saltas la comprobación de los cambios anunciados, el dossier demuestra algo distinto de lo que dice demostrar.

También conviene definir desde el principio qué significa «terminado». Terminado no es que existan archivos en todas las carpetas, sino que el índice cuenta la historia, que cada decisión apunta a su documento y que una persona ajena supera la prueba de auditoría. Escribir ese criterio al inicio evita discutirlo al final, cuando ya no quedan ganas de rehacer nada.

### Antes de abrir el primer archivo

Decide tres cosas. **Nombres**: cada archivo lleva fecha, fase y versión, como `2027-03-02-informe-R1.md`. **Identificador del caso**: un código interno, por ejemplo `CA-2027-014`, que aparezca en todo. **Confidencialidad**: quién puede ver qué. Los informes de revisión y la identidad de revisores pueden ser confidenciales según el modelo; el dossier interno no se publica, y la copia que compartas como evidencia de aprendizaje debe ser ficticia o anonimizada.

Define también los roles. En un equipo pequeño una persona puede ser asistente editorial, editora y responsable de producción. Aun así anota en qué calidad actúa, porque ayuda a ver conflictos: quien decide sobre un artículo de una colega cercana no debe ser la misma persona.

### Fase 1: recepción y preselección

Al llegar el envío se registra fecha y hora, autoría, versión y materiales. Se aplica la lista de verificación de la revista: ajuste a la temática, extensión, estructura, anonimización si corresponde, declaraciones de conflictos, financiación, ética y uso de IA, permisos de materiales de terceros, disponibilidad de datos. No se corrige el texto todavía; se anota lo que falta.

La **preselección** decide si el trabajo va a revisión. Puede rechazarse sin revisión externa si no encaja o tiene un problema grave evidente, con una comunicación razonada. Si faltan cosas subsanables, se devuelve con una lista concreta y plazo. La diferencia entre «rechazar» y «devolver para completar» se escribe.

Una verificación de coincidencias de texto puede formar parte de la preselección. Su resultado es una pista, no un veredicto: hay que leer qué coincide y por qué, como viste en la clase sobre integridad, y considerar que un preprint propio produce coincidencias legítimas.

### Qué escribir en el índice

El índice es la pieza que más se descuida y la que más se usa. No es una lista de archivos. Empieza con una historia de media página, en lenguaje llano: qué es el artículo, quién lo envió, qué problemas principales aparecieron, cómo se resolvieron y cómo terminó. Después viene una tabla de fases con fecha de inicio y fin, estado y documento principal. Al final, una sección de pendientes y de advertencias: lo que no se pudo verificar, lo que quedó con acceso restringido y lo que habrá que revisar en el futuro.

Un ejemplo de entrada ficticia: «Permisos: la figura 2 original se sustituyó por una figura propia; no se solicitó autorización al manual; ver 02-recepcion». Quien lea sabrá por qué la figura cambió sin abrir diez correos.

Escribe el índice a medida que avanzas, aunque sea en borrador, y reescríbelo al final. Si al reescribirlo descubres que no puedes explicar una decisión, ahí está el hueco del dossier.

### Fase 2: revisión por pares

Se invita a revisores con conocimiento del tema y sin conflictos conocidos. Cada invitación dice plazo, confidencialidad, modelo de revisión y qué se pide. Se registra quién aceptó, quién declinó y quién entregó. Los informes se conservan tal como llegaron, con su declaración de conflictos.

La editora resume los puntos principales, señala acuerdos y contradicciones y decide qué es obligatorio. No basta reenviar informes. Si discrepan, argumenta o pide una tercera opinión. Todo queda en el registro de decisión editorial, el documento que ya preparaste en clases anteriores.

### Fase 3: la respuesta de la autoría

La autoría entrega una carta punto por punto, la versión corregida y, idealmente, una versión con cambios señalados. La coordinación comprueba que cada observación tenga respuesta y que el cambio anunciado exista en la página indicada. Es frecuente que la carta prometa algo que no aparece: ese control, mecánico y poco vistoso, evita decisiones sobre un texto que no es el que se cree.

### Fase 4: la decisión

La decisión puede ser aceptar, pedir cambios menores o mayores, o rechazar. Se comunica con razones, lo pendiente y el plazo. Si se acepta con cambios, se dice qué falta y quién lo comprueba. La aceptación no es el fin del control: es el inicio de la producción.

![Secuencia de siete fases de un artículo, desde el envío hasta el depósito, donde cada una deja un documento en el dossier](../../../assets/diagramas/clases/28-30-1.svg)

El flujo muestra las siete fases y que cada una deja algo en la carpeta. La idea que sostiene es que la documentación se produce durante el proceso, no al final. Deja de valer como secuencia estricta: hay rondas de revisión que vuelven atrás, correcciones tras la publicación y casos urgentes en que las fases se solapan.

### Fase 5: producción

Aquí el texto se vuelve publicable. Las referencias se normalizan en el estilo de la revista con un gestor, comprobando que cada cita tenga entrada y cada entrada su cita. Las figuras y tablas se revisan: legibilidad, unidades, pies autosuficientes, permisos con su texto de crédito y alternativas textuales. El texto se marca en JATS o, si la revista no lo usa, se compone con una plantilla con estilos, y se valida.

Se generan las salidas y se revisan: PDF, HTML, a veces EPUB. Las pruebas van a la autoría con instrucciones claras sobre qué se puede cambiar. Los cambios se registran; un cambio de sentido en pruebas vuelve a la editora, no se acepta sin más.

### Comprobaciones de producción que se olvidan

Algunos controles cuestan poco y evitan errores visibles. Comparar el resumen con las cifras de resultados y métodos, porque es donde más se desajustan. Revisar que las afiliaciones correspondan a la fecha del trabajo. Verificar que cada figura y tabla se cite en el texto y en orden. Buscar referencias a preprints y comprobar si ya tienen versión publicada. Confirmar que ninguna referencia citada haya sido retractada. Abrir los enlaces y los identificadores uno por uno. Leer el PDF final en un teléfono y con un lector de pantalla, aunque sea en una muestra.

En el marcado, valida la estructura y revisa a ojo que las referencias, las autorías y la licencia estén bien. La validación solo dice que el archivo cumple las reglas, no que el apellido esté bien escrito. Y el control más simple: que alguien que no produjo la versión compare la primera página con la ficha web.

### Fase 6: publicación

Antes de publicar se cierra una lista final. Metadatos: título, autores con afiliación y ORCID si existe, resumen, palabras clave, fechas de recepción y aceptación, licencia, financiación. Identificador: DOI asignado y registrado. Aviso de derechos con sus exclusiones. Enlaces a datos, a preprint y a depósito si corresponden. Coherencia entre PDF, HTML, XML y ficha web.

La **declaración de uso de IA** indica herramienta, tarea y verificación, según la política de la revista. Si la autoría la usó para traducir o redactar, se declara; si la revista usó alguna herramienta en su flujo, también conviene que lo diga. No se delega a la herramienta ninguna responsabilidad.

### Fase 7: después

Tras publicar, se deposita donde la política lo permita, se comunica sin exagerar, se comprueba que los enlaces funcionan y que los indexadores reciben los metadatos cuando la revista está incluida en ellos. Y se prevé la corrección: quién recibe un aviso de error, cómo se decide y qué se publica.

### Qué hace que un documento sea evidencia

No todos los archivos prueban lo mismo.

![Cuatro cuadrantes que cruzan si un documento registra una decisión y si está fechado y firmado, para detectar huecos en el dossier](../../../assets/diagramas/clases/28-30-2.svg)

El cuadro cruza dos propiedades: si el documento registra una decisión y si lleva fecha y autoría. Lo que sostiene es que solo el primer cuadrante permite reconstruir la historia sin adivinar; los demás son útiles como material pero no como prueba. Deja de valer como medida de calidad: un archivo suelto puede ser la única copia de una figura original, y conviene conservarlo aunque no explique nada.

### El registro de decisiones

Es el corazón. Una tabla con columnas: fecha, fase, decisión, quién, razones y documento. Ejemplo ficticio: «2027-03-10; preselección; devolver para completar consentimiento; Marina Paz; falta declaración de ética; 2027-03-09-lista-recepcion». Si una decisión cambia, no se borra la anterior: se añade una nueva que la menciona.

El registro evita dos males: las decisiones verbales que nadie recuerda y las que se reescriben para que la historia parezca ordenada. La historia real tiene idas y vueltas, y un dossier honesto las muestra.

### Integrar sin burocratizar

Un dossier no es un trámite para llenar carpetas. La proporción importa: un artículo breve en una revista pequeña no necesita veinte documentos. Necesita los que permiten responder las preguntas de auditoría. Si una plantilla obliga a escribir lo mismo tres veces, cámbiala. La mejor señal es que el equipo consulte el registro para resolver dudas, no que lo complete al final para cumplir.

### Plantillas mínimas para empezar

Para no partir de cero, estas son las columnas que suelen bastar. En la lista de recepción: requisito, cumple, evidencia, pendiente, plazo. En el seguimiento de revisores: código del revisor, fecha de invitación, respuesta, conflicto declarado, fecha de entrega. En la tabla de respuesta: observación, respuesta, cambio hecho, ubicación, verificado por. En la de permisos: material, titular, solicitud, condiciones, texto de crédito, estado. En la final de publicación: campo, valor, fuente, comprobado en PDF, en XML y en la web.

Usa las plantillas del repositorio donde existan y adáptalas a tu caso. Lo que importa es que cada columna responda una pregunta de auditoría. Si nadie consultará una columna, bórrala; si falta una para contestar una pregunta, agrégala. Y que la plantilla no sustituya al juicio: un «sí» marcado en la casilla de consentimiento no vale nada sin que alguien haya leído el documento y sepa qué autoriza.

### Cómo se conectan las piezas del bloque

Conviene ver de dónde sale cada control. La lista de recepción aplica lo aprendido sobre preparación del manuscrito y estructura del artículo. La selección de revisores y la síntesis aplican la revisión por pares y la gestión de decisiones. La carta de respuesta se apoya en la clase dedicada a ella. La producción reúne referencias, estilos, figuras, datos y el marcado en XML. La publicación junta licencias, repositorios, indexación y, si hubo preprint, el enlace de versiones. La fase posterior vuelve sobre integridad, correcciones y divulgación responsable. Si una fase te resulta débil, no la rellenes con generalidades: vuelve a la clase correspondiente, revisa su evidencia y trae lo que hiciste allí, adaptado a este artículo. El proyecto no pide ejercicios nuevos para cada tema, sino que los que ya sabes hacer encajen sin contradecirse.

### Cuando la autoría no coopera

No todos los casos terminan bien. La autoría puede no responder, discutir cada observación o negarse a aportar un permiso. El dossier muestra entonces las solicitudes, los plazos y la consecuencia anunciada. La revista actúa según lo que dijo que haría: cerrar el envío por inactividad, rechazar o, si hay indicios de mala práctica, seguir el procedimiento que tenga previsto. Lo que no debe hacer es publicar con un vacío que sabe importante, por presión de calendario.

La forma de comunicarlo importa. «Cerramos el envío CA-2027-014 porque no recibimos la autorización solicitada tras dos recordatorios. Puede volver a enviarlo cuando disponga de ella» informa sin acusar y deja una puerta. Guarda esa comunicación junto a las anteriores.

### Simular sin engañar

Como vas a inventar informes, cartas y respuestas, deja claro que son simulaciones. Pon al inicio de cada documento una línea que diga que las personas, fechas y cifras son ficticias, y usa un DOI que no pueda confundirse con uno real, indicando que no existe. Si partes de un artículo auténtico, no le atribuyas informes ni errores que no tuvo: describe tu ejercicio como una simulación sobre una estructura, sin nombres. Un dossier de práctica que circula sin esa advertencia podría leerse como la historia de un caso real y perjudicar a alguien.

Si alguna parte se generó con una herramienta de inteligencia artificial, anótalo en la primera línea del documento correspondiente y en la declaración general del dossier, con la tarea concreta y lo que comprobaste después.

La misma regla vale para las capturas y los archivos que compartas como evidencia de aprendizaje. Quita metadatos personales de los documentos, como el nombre de usuario que guarda el programa, y revisa los comentarios ocultos y el historial de cambios antes de enviar la carpeta.

### Problemas de integridad y derechos en el camino

Durante el proceso pueden aparecer señales: cifras que no cuadran, una imagen duplicada, texto muy similar a otra publicación, una autoría discutida, un permiso ausente. La regla es proporcionada y documentada: se anota la señal, se pide explicación a la autoría con las pruebas concretas, se consulta a quien corresponda y, si hace falta, se detiene el proceso. No se acusa sin evidencia ni se ignora por comodidad. Las orientaciones de organismos como COPE ayudan a decidir los pasos.

### Confidencialidad y conservación del dossier

Un dossier reúne información que no debe circular igual: identidades de revisores, formularios de consentimiento, correos con datos de contacto, denuncias. Conviene separar por niveles de acceso: un índice y registro que el equipo consulta; una carpeta restringida con informes y consentimientos; y los productos públicos. Quien pide el dossier para auditar no necesita ver los datos de las personas estudiadas para comprobar que el consentimiento existe; basta con la constancia y quién la vio.

Define además cuánto se conserva cada cosa y cómo se destruye lo que no debe guardarse. Las leyes de protección de datos pueden obligar a plazos o a supresiones, y la política de la revista debe decirlo. Guarda copias en dos lugares y prueba a recuperarlas. Si la revista usa una plataforma, comprueba qué se puede exportar: una historia encerrada en un sistema que se abandona es una historia perdida.

### Preguntar por la proporción

Ante cada documento que se te ocurra añadir, pregunta qué decisión sostiene. Si no sostiene ninguna y no es material único, quizá sobre. Ante cada decisión, pregunta qué documento la prueba. Si no hay, escríbelo ahora, con la fecha real en que lo escribes y la indicación de que es una reconstrucción, sin fingir que se hizo antes. Esa honestidad vale más que un expediente impecable fabricado.

### Preguntas frecuentes

**¿El dossier incluye correos?** Los que sostienen una decisión, con los datos mínimos necesarios. No copies cadenas enteras.

**¿Puedo usar un artículo real?** Sí, pero sin publicar datos confidenciales de revisión; para practicar, los casos ficticios evitan ese problema.

**¿Cuánto debe ocupar el índice?** Lo que permita entender el caso en cinco minutos; si ocupa más de una o dos páginas, probablemente está repitiendo lo que ya dicen los documentos.

**¿Y si descubro un error en mi propio dossier después de entregarlo?** Se trata como cualquier corrección: se añade una entrada fechada que explique qué estaba mal y qué es lo correcto, sin borrar la anterior. Esa entrada es también evidencia de que sabes mantener una historia honesta.

**¿Qué pasa si el artículo se rechaza?** También hay dossier: la historia y las razones se conservan según la política de la revista.

## Ejemplo guiado

### El caso CA-2027-014, de principio a fin

Todo el caso es inventado, incluidas fechas, cifras y personas.

**Recepción, 2027-03-02.** Llega «Lectura y biblioteca: efectos en adultos de la comuna». La lista de verificación marca: falta la declaración de consentimiento; la figura 2 proviene de un manual sin permiso; las referencias mezclan autor-año y numeración; el resumen dice que el programa «mejora» la comprensión.

**Preselección, 2027-03-09.** Marina Paz, editora, decide devolver para completar. No rechaza: los problemas son subsanables. Comunicación:

> «Antes de enviar su trabajo a revisión necesitamos: la constancia del consentimiento o la explicación de por qué no correspondía, la autorización para la figura 2 o su sustitución y un estilo de citas único. Plazo: tres semanas. El código de su envío es CA-2027-014».

**Envío corregido, 2027-03-28.** Adjuntan formulario de consentimiento (se guarda con acceso restringido), sustituyen la figura 2 por una propia y unifican las citas. El resumen sigue igual; se deja para la revisión.

**Revisión, 2027-04 a 2027-06.** Se invita a tres; acepta una revisora y un revisor. Ambos declaran no tener conflictos. Informe R1: el diseño no tiene grupo de comparación, el resumen y la discusión deben evitar la causalidad. Informe R2: la tabla 3 suma 104 y hay que explicar la muestra.

**Síntesis editorial.** Obligatorio: quitar afirmaciones causales y corregir o explicar la tabla. Sugerido: ampliar antecedentes. Decisión: cambios mayores.

**Respuesta, 2027-07-05.** La autoría contesta punto por punto. Sobre la tabla: «Algunas personas marcaron más de una opción; no lo indicamos. Añadimos nota». Sobre causalidad: «Reemplazamos “mejora” por “se observaron puntajes mayores después del programa”». La coordinación busca cada cambio: la nota existe; en el resumen queda un «mejora» sin cambiar. Lo devuelve con la frase exacta.

**Decisión, 2027-07-20.** Aceptación con un cambio verificado. Razón: el diseño tiene límites, ahora declarados, y la descripción del programa es útil para quienes trabajan en bibliotecas.

**Producción, 2027-08.** Referencias normalizadas, veintidós entradas comprobadas contra sus citas; una cita sin entrada se resuelve con la autoría. Marcado XML validado; texto alternativo para las dos figuras. Pruebas: la autora quiere cambiar «puntajes mayores» por «mejores resultados»; la coordinación lo devuelve a Marina, que lo rechaza porque vuelve a sugerir efecto.

**Publicación, 2027-09-01.** Licencia CC BY 4.0, figura 1 propia incluida; DOI asignado; metadatos revisados; declaración: «La autoría usó una herramienta de IA para revisar la redacción en inglés del resumen y verificó cada frase contra la versión en español».

**Después.** Se deposita la versión publicada en el repositorio institucional, permitido por la licencia. El 2027-10-14 un lector señala que el número de participantes del resumen no coincide con el de métodos. Se verifica: era 46 y 64, un error de transcripción. Se publica una corrección visible, se actualizan los metadatos y el depósito, y se registra.

La última línea del registro: «2027-10-20; corrección publicada; Marina Paz; error de transcripción en el resumen; no altera resultados; 2027-10-19-comprobacion-datos».

Fíjate en que el artículo final no muestra nada de esto salvo la nota de corrección. El dossier sí.

### La prueba de auditoría sobre el caso

Antes de dar por cerrado CA-2027-014, Marina pide a Camila Ortiz, colega inventada de otra área, que conteste cinco preguntas usando solo la carpeta. ¿Por qué no hubo revisión en la primera semana? ¿Qué pasó con la figura 2? ¿Qué observación impuso cambios al resumen? ¿Quién aprobó la versión final y con qué condiciones? ¿Qué se corrigió después de publicar y dónde se reflejó?

Camila responde las tres primeras sin dificultad. En la cuarta se traba: el registro dice «aceptado con un cambio verificado», pero no nombra quién verificó el cambio. En la quinta encuentra la corrección y los metadatos actualizados, pero nada dice del depósito. Las dos fallas son pequeñas y reales.

Marina no las esconde. Añade al registro: «2027-10-25; aclaración; la verificación del cambio de resumen la hizo la asistente editorial el 2027-07-19». Y comprueba el repositorio: el archivo depositado aún tenía la cifra antigua. Lo reemplaza, anota la fecha y añade una línea al índice sobre qué canales se actualizan tras una corrección. A partir de ese día, la lista de cierre incluye el depósito.

Ese es el valor de la prueba: no demuestra que el dossier era perfecto, sino que encuentra el hueco antes de que importe. Si la hubieran hecho dos años después, sin memoria de quién verificó, la respuesta habría sido «no lo sabemos».

## Práctica

### Taller: tu dossier

**Materiales.** Un artículo real propio, un borrador simulado o el caso de la clase; las plantillas del repositorio para carta de respuesta, ficha de integridad y declaración de uso de IA; una carpeta. No uses material confidencial de terceros.

**Tiempo.** Tres sesiones de dos horas.

**Sesión 1: entrada y revisión.**
1. Crea `dossier-articulo/` con `00-indice.md` y `01-registro-decisiones.md`.
2. Redacta el envío y la lista de verificación (`02-recepcion.md`), con al menos tres hallazgos.
3. Simula dos informes con conflicto declarado (`03-informes.md`) y escribe la síntesis editorial.

**Sesión 2: respuesta y producción.**
4. Escribe la carta de respuesta punto por punto (`04-respuesta.md`) y comprueba cada cambio.
5. Redacta la decisión (`05-decision.md`).
6. Normaliza diez referencias y revisa figuras y permisos (`06-referencias-figuras.md`).
7. Marca el texto breve en JATS o usa una plantilla con estilos, y valida lo que puedas (`07-marcado`).

**Sesión 3: publicación y auditoría.**
8. Completa metadatos, licencia, DOI simulado marcado como ficticio, declaración de IA y plan de depósito (`08-publicacion.md`).
9. Entrega el índice a una persona ajena y pídele responder las cinco preguntas de auditoría.
10. Corrige lo que no pudo contestar y registra el cambio.

**Entregables:** la carpeta completa con índice, registro y los documentos numerados.

### Qué revisar antes de entregar

Antes de dar la carpeta por terminada, recorre una última pasada en este orden. Lee el índice solo, sin abrir nada más, y comprueba que la historia tiene principio y final. Sigue después cada fila del registro hasta su documento y marca las que no llegan. Busca fechas imposibles, como una decisión anterior a los informes que la motivan, y nombres de archivo que no coincidan con su contenido. Comprueba que ningún dato real de personas quedó en el dossier de práctica. Por último, anota en el índice lo que aprendiste que harías distinto en un segundo caso: esa nota no forma parte de la historia del artículo, pero es lo que convierte el proyecto en aprendizaje.

## Ejercicios

### 1. Preguntas de auditoría

Escribe cinco preguntas que un tercero debe poder responder y localiza el documento de cada una.

**Criterio:** ninguna depende de tu memoria. **Pista:** incluye una sobre permisos y otra sobre una decisión negativa.

### 2. El cambio que no está

La carta dice que se añadió una limitación en la discusión, pero no aparece. ¿Qué haces?

**Criterio:** devuelves con la ubicación exacta y no decides sobre un texto distinto del que recibiste.

### 3. Señal de integridad

Dos imágenes parecen la misma con distinto rótulo. Describe el procedimiento.

**Criterio:** registras la señal, pides explicación con las imágenes, consultas y no acusas. **Solución comentada:** puede haber un error de montaje; la respuesta determina el paso siguiente.

### 4. Licencia y figura

El artículo sale con CC BY y una figura con permiso limitado. Redacta el aviso.

**Criterio:** excluye claramente la figura y no promete derechos.

### 5. Informe de cierre

Resume el caso en una página para el comité editorial.

**Criterio:** fechas, decisiones, razones y pendientes, sin identificar revisores si el modelo lo prohíbe.

### 6. Simplificar

Tu dossier tiene treinta archivos. Reduce a diez sin perder evidencia.

**Criterio:** cada decisión sigue apuntando a un documento.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Carpeta llena sin índice | Se guardó todo sin narrarlo | Índice con historia de una página |
| Decisiones sin razones | Se anotó solo el resultado | Columna de razones obligatoria |
| Versiones confundidas | Nombres como «final2» | Fecha, fase y versión en cada archivo |
| La carta promete cambios ausentes | No se cotejó | Verificar cada cambio en el texto |
| Permisos descubiertos al publicar | Se dejaron para el final | Revisarlos en la recepción |
| Historia retocada para parecer limpia | Vergüenza de las vueltas | Conservar entradas y añadir correcciones |
| Declaración de IA ausente o genérica | Se trata como formalidad | Herramienta, tarea y verificación |

El error más grave es reconstruir el dossier al final de memoria: queda ordenado, pero no es evidencia. El segundo es no cerrar el ciclo posterior: una corrección que no actualiza metadatos ni depósitos deja circulando el error.

## Autoevaluación

**1. ¿Qué distingue un dossier de una carpeta de trabajo?**

<details><summary>Respuesta</summary>

El dossier está indexado y fechado y conecta cada decisión con su prueba, de modo que un tercero puede reconstruir la historia.

</details>

**2. ¿Cuándo se devuelve un envío en lugar de rechazarlo?**

<details><summary>Respuesta</summary>

Cuando los problemas son subsanables y el trabajo encaja; se envía una lista concreta y un plazo. Se rechaza si no encaja o hay un problema grave que no puede corregirse.

</details>

**3. ¿Qué hace la editora con informes contradictorios?**

<details><summary>Respuesta</summary>

Analiza las razones, distingue lo obligatorio de lo sugerido, argumenta o pide otra opinión y deja la decisión registrada.

</details>

**4. ¿Por qué verificar la carta de respuesta contra el texto?**

<details><summary>Respuesta</summary>

Porque la carta puede anunciar cambios que no se hicieron o se hicieron a medias, y la decisión debe referirse al texto real.

</details>

**5. ¿Qué debe coincidir antes de publicar?**

<details><summary>Respuesta</summary>

PDF, HTML, XML, metadatos y ficha web en título, autores, resumen, licencia, fechas y cifras clave.

</details>

**6. ¿Cómo se corrige un error detectado tras publicar?**

<details><summary>Respuesta</summary>

Se verifica, se publica un aviso visible con la explicación, se actualizan metadatos, registros y depósitos, y se anota en el dossier.

</details>

**7. ¿Qué información no debería viajar en un dossier compartido?**

<details><summary>Respuesta</summary>

Datos personales innecesarios, identidades de revisores cuando el modelo lo prohíbe, consentimientos y material confidencial de terceros.

</details>

**8. ¿Qué hace que una declaración de uso de IA sea útil?**

<details><summary>Respuesta</summary>

Que diga la herramienta, para qué tarea se usó y qué se comprobó, de forma proporcionada a la política de la revista.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Dossier editorial | editorial file | Conjunto ordenado de documentos que reconstruye la historia de una publicación. |
| Registro de decisiones | decision log | Lista fechada de decisiones con responsables y razones. |
| Preselección | desk screening | Evaluación inicial antes de la revisión externa. |
| Rastro de auditoría | audit trail | Conjunto de huellas que permiten verificar un proceso. |
| Lista de verificación | checklist | Comprobaciones previas a avanzar de fase. |
| Versión de registro | version of record | Versión publicada considerada oficial. |
| Corrección | correction | Aviso público que enmienda un error sin retirar el artículo. |
| Identificador de caso | case identifier | Código interno que une todos los documentos de un envío. |

## Evidencia y criterio de aceptación

**Artefacto:** dossier completo del recorrido de un artículo con documentos, decisiones y metadatos (`dossier-articulo/`).

**Lista de verificación**

- Índice con historia de una página.
- Registro de decisiones con fecha, responsable, razón y documento.
- Lista de verificación de recepción, informes, carta de respuesta y decisión.
- Referencias normalizadas, figuras con permisos y marcado o plantilla.
- Licencia, identificadores, metadatos, declaración de IA y depósito.
- Prueba de auditoría superada por una persona ajena.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Faltan fases o las decisiones no tienen razones ni documento. |
| Suficiente | Recorrido completo y comprensible con metadatos y licencia. |
| Sólido | Un tercero reconstruye todo sin preguntar; hay proporción, gestión de problemas y cierre posterior. |

## Límites

El dossier es un modelo de estudio. Las revistas reales tienen plataformas, políticas de confidencialidad, plazos de conservación y requisitos legales propios que varían; verifícalos. Los permisos, los datos personales, los consentimientos y las licencias dependen de la ley aplicable y no constituyen asesoría legal. No se cubren en detalle la financiación ni la gestión económica de la revista.

En ética, protege la confidencialidad de la revisión, a las personas estudiadas y a quienes denuncian problemas. En accesibilidad, el dossier y los productos finales deben tener texto real, estructura y alternativas para imágenes. Si usas inteligencia artificial para simular informes o resumir, decláralo, no presentes texto generado como opinión de una persona real y verifica cada dato. No ingreses manuscritos confidenciales en servicios externos sin autorización.

## Fuentes

- Committee on Publication Ethics (COPE), Core Practices. Respalda la documentación, los conflictos de interés y las correcciones. (sugerida, no consultada en esta versión)
- International Committee of Medical Journal Editors (ICMJE), Recommendations. Respalda declaraciones, autoría y correcciones en revistas médicas. (sugerida, no consultada en esta versión)
- National Information Standards Organization, ANSI/NISO Z39.96, JATS. Respalda el marcado del artículo. (sugerida, no consultada en esta versión)
- Public Knowledge Project, documentación de Open Journal Systems. Respalda el registro de fases en una plataforma editorial. (sugerida, no consultada en esta versión)
- Creative Commons, descripción de las licencias CC. Respalda la licencia CC BY 4.0 del caso. (oficial, consultada el 2026-12-26)

## Conexiones y siguiente paso

Este proyecto reúne Preparar un manuscrito para revisión, Cartas de respuesta a revisores, Gestión de revisiones y decisiones editoriales, JATS XML: fundamentos, Estilos de referencia y normalización, Derechos de autor y licencias Creative Commons en ciencia, Repositorios institucionales y Retractaciones y correcciones.

Con él cierras el bloque de publicación científica y académica. El siguiente paso es Revistas y publicaciones seriadas, donde el objeto deja de ser un artículo y pasa a ser la revista entera: su periodicidad, su equipo y su continuidad.

---

<div align="center">

**[← Clase 28.29](../../28/29/README.md) · [📘 Bloque 28](../../../partes/28-publicacion-cientifica-y-editorial-academica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 29.01 (otro bloque) →](../../29/01/README.md)**

[⏮ Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [Bloque 29 ⏭](../../../partes/29-revistas-y-publicaciones-seriadas.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
