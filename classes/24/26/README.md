<div align="center">

# 📗 Clase 24.26 — Colaboración y control de cambios

**Bloque 24 · Software y producción editorial · clase 26 de 29**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 24.25](../../24/25/README.md) · [📘 Bloque 24](../../../partes/24-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.27 →](../../24/27/README.md)**

[⏮ Bloque 23](../../../partes/23-autopublicacion-y-plataformas-online.md) · [Bloque 25 ⏭](../../../partes/25-tipografia-diseno-y-produccion-fisica.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Jefe/a de proyectos editoriales](../../../roles/jefe-proyectos-editoriales.md) · [Diseñador/a editorial y maquetador/a](../../../roles/disenador-editorial-maquetador.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Director/a de audiolibro y productor/a de audio](../../../roles/director-produccion-audio.md)

## Antes de empezar

Has trabajado con Google Docs y sus sugerencias, con Word y sus estilos, con Git y sus ramas, y con un tablero que dice quién hace qué. Esta clase reúne esas piezas alrededor de un problema: varias personas modifican un mismo texto y al final debe existir una sola versión que todos reconozcan.

El caso conductor es el de Abril Montenegro, autora inventada de un libro de entrevistas, y Teo Ibarra, corrector también inventado. Teo le envía el manuscrito corregido. Abril, mientras tanto, había seguido retocando su propia copia. Cuando ella devuelve su archivo, hay dos textos distintos, cada uno con mejoras que el otro no tiene. Recomponerlos lleva un fin de semana y aun así una respuesta corregida vuelve a su forma antigua en el libro impreso.

Vas a producir un archivo llamado `protocolo-colaboracion.md`, con reglas de versión, revisión y cierre aplicadas a un texto de prueba, junto con la versión marcada, la versión limpia y el registro de decisiones.

Necesitas un procesador con control de cambios o un documento en línea con modo de sugerencias. La parte sobre Git es opcional para quien no lo haya instalado.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar por qué dos copias editables del mismo texto producen pérdidas.
2. Definir quién tiene el texto en cada momento y quién integra.
3. Usar cambios rastreados, sugerencias y comentarios distinguiendo su función.
4. Nombrar versiones de modo que se sepa cuál es la vigente.
5. Comparar dos versiones y resolver divergencias sin perder trabajo.
6. Formular consultas que se puedan responder y registrar las decisiones.
7. Cerrar una ronda dejando una versión limpia verificada.

## Por qué importa

Cada cambio de un texto es una decisión de alguien. Cuando las versiones se multiplican, las decisiones se pierden sin que nadie las haya rechazado. Lo más dañino no es el trabajo repetido, sino el error que vuelve: una cifra corregida que reaparece, un nombre que se había cambiado a petición de una persona entrevistada y sale impreso como estaba.

Además, la colaboración toca la autoría. Quien corrige propone; quien firma decide sobre su texto, dentro de lo que se haya acordado con la editorial. Las herramientas de control de cambios sirven para que esa relación sea visible.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Fuente única | Existe un solo archivo vigente | Evita divergencias |
| Turno e integración | Se sabe quién puede cambiar y quién decide | Evita ediciones que se pisan |
| Cambios visibles | El programa marca inserciones y supresiones | Permite aceptar o rechazar con criterio |
| Comentarios | Conversación ligada a un fragmento | Las dudas no se pierden en el correo |
| Versiones | Nombres y puntos guardados | Permite volver y demostrar |
| Cierre | Se resuelve todo y se congela | Entrega un texto sin marcas ocultas |

## La idea, paso a paso

### El problema de las dos copias

Cuando envías un archivo adjunto, no compartes un texto: creas otro. A partir de ese momento hay dos, y cada edición los separa. Si solo uno se modifica y vuelve, no pasa nada. Si ambos cambian, alguien tendrá que **fusionarlos**, es decir, decidir diferencia por diferencia cuál queda.

La herramienta puede ayudar a encontrar diferencias, pero no sabe cuál es la buena. Si Teo cambió «había» por «hubo» y Abril reescribió la frase entera, no hay regla mecánica que lo resuelva.

De ahí salen dos estrategias. La primera es impedir la divergencia: en cada momento, una sola copia se puede editar. La segunda es permitir trabajo paralelo con una herramienta capaz de registrar y combinar, y aceptar que habrá conflictos que resolver. Ambas son válidas. Lo que no funciona es el paralelo sin acuerdo ni herramienta.

![Comparación entre turnos sobre un archivo, edición simultánea en línea y ramas en un repositorio de texto](../../../assets/diagramas/clases/24-26-2.svg)

La comparación muestra el intercambio entre orden y velocidad. Los turnos son lentos y casi no generan conflictos. La edición simultánea evita copias, pero exige acordar quién puede escribir directamente. Las ramas permiten trabajar en paralelo sobre texto plano y obligan a resolver choques al unir. La conclusión es que el método depende de las personas y del formato, no de cuál sea más moderno. La figura deja de valer cuando se mezclan, por ejemplo al descargar un documento en línea para editarlo fuera: en ese instante vuelves a tener dos copias.

### Acordar antes de tocar

Un **protocolo de colaboración** es un acuerdo breve sobre cómo se trabaja. Responde a pocas preguntas: dónde está el archivo vigente, quién puede editar en cada etapa, cómo se marcan los cambios, quién resuelve, qué plazo tiene cada ronda, cómo se avisa de que se terminó y qué no se toca.

Parece formalismo para un equipo de dos. Toma un cuarto de hora y evita el fin de semana de Abril. Escríbelo con frases concretas: «mientras Teo corrige, Abril no edita el manuscrito; si se le ocurre un cambio, lo anota en la lista de pendientes».

Esa lista de pendientes es un mecanismo sencillo y potente. Permite que la autora no pierda una idea sin abrir una segunda copia. Se integra al final del turno.

### Cambios rastreados y sugerencias

El **control de cambios** de un procesador registra inserciones, supresiones y, según la configuración, cambios de formato, con autoría y momento. El modo de sugerencias de un editor en línea hace algo parecido: la propuesta se ve y alguien la acepta o la rechaza.

Actívalo antes de empezar, no cuando te acuerdes. Comprueba que tu nombre figura correctamente, porque una revisión atribuida a «Usuario» no sirve para saber de quién fue la decisión. Y recuerda que la marca es una ayuda, no un candado: quien tiene permiso de edición puede desactivarla. Si no llegó marcado, compara las versiones.

No todos los cambios merecen la misma marca visible. Cambiar mil comillas rectas por angulares llena el documento de señales que ocultan las correcciones importantes. Haz las normalizaciones mecánicas antes, como paso separado, anunciado y documentado; luego activa el control de cambios para la corrección.

Cuidado con las marcas de formato. Aplicar un estilo a todo el documento puede generar cientos de avisos. Conviene ocultarlos en la vista mientras se revisa el texto, y recordar que ocultar no es aceptar.

### Comentarios: la otra mitad

Un **comentario** está ligado a un fragmento y sirve para preguntar, explicar o avisar. La regla práctica: si el cambio es evidente, se hace marcado; si requiere una razón, se añade comentario; si no sabes cuál es la solución, se pregunta sin cambiar.

Una buena consulta se puede responder. «Revisar» no lo es. «En la página anterior la entrevistada dice que llegó en 1978 y aquí que en 1981; ¿cuál es correcto?» sí lo es: señala el problema, da la evidencia y pide una decisión.

Ofrece opciones cuando puedas: «¿"los vecinos", en general, o "sus vecinos", los de ella?». Y cuida el tono. Un comentario se lee sin voz ni gesto. «Esto no se entiende» suena a reproche; «me pierdo entre quién habla y quién es citado» describe tu experiencia como lector y ayuda a arreglarlo.

No borres los comentarios resueltos si la herramienta permite marcarlos como tales. Son la memoria de por qué el texto quedó así.

### Qué se cambia y qué se pregunta

![Cuatro cuadrantes que cruzan si el cambio altera el sentido con si hay norma acordada, para decidir cómo proponerlo](../../../assets/diagramas/clases/24-26-3.svg)

La matriz cruza dos cosas: si hay una norma acordada y si el cambio puede alterar el sentido. Su conclusión es que solo en un cuadrante se actúa sin conversación, y en el opuesto no se actúa sin ella. La figura deja de valer cuando no está claro si algo afecta al sentido: ante la duda, trátalo como si lo hiciera.

Ejemplos. Unificar la escritura de los años según el libro de estilo no altera el sentido y puede aceptarse en bloque. Decidir si los nombres de oficios van con mayúscula sin norma previa se propone una vez y se anota. Aplicar una norma de puntuación que cambia a quién se refiere una aclaración se marca y se explica. Sustituir una expresión regional de una persona entrevistada por otra «más correcta» no se hace: se pregunta, y probablemente se respete.

### Quién integra

**Integrar** es convertir las propuestas en texto. La hace una persona por ronda. Si dos aceptan y rechazan a la vez, el resultado depende de quién llegó antes.

Lo habitual es que la autora revise las propuestas y que quien edita o corrige verifique después que la integración no introdujo problemas: espacios dobles al aceptar supresiones, concordancias rotas porque se aceptó media corrección, puntuación duplicada. Las correcciones enlazadas, que afectan a varias palabras, se aceptan o rechazan juntas.

Cuando hay varios revisores, por ejemplo una especialista y el corrector, evita que trabajen sobre copias separadas sin necesidad. Si es inevitable, asígnales partes distintas o una secuencia, y compara sus devoluciones contra el mismo original.

El desacuerdo se resuelve según lo pactado: quién tiene la última palabra sobre contenido, ortotipografía, título o cubierta. Eso suele figurar, o conviene que figure, en el acuerdo de publicación. Su alcance depende del contrato y de la ley aplicable; no es asesoría legal.

### Nombres de versión

El nombre debe decir qué texto es, de qué momento y en qué situación:

```text
entrevistas_v03_2026-03-12_para-correccion.docx
entrevistas_v03_2026-03-19_corregido-TI.docx
entrevistas_v04_2026-03-23_integrado.docx
```

El número de versión sube cuando se integra. Las iniciales indican quién devolvió. Los archivos anteriores se mueven a una carpeta de historial y en la carpeta de trabajo queda uno. Esta última regla evita más accidentes que cualquier convención de nombres: si solo hay un archivo a la vista, no se abre el equivocado.

En un editor en línea, el historial guarda estados automáticamente y permite nombrar algunos. Nombra los hitos, como «entregado a corrección», para encontrarlos. No confíes en el historial como única copia: descarga en los hitos.

### Comparar versiones

Cuando la divergencia ya ocurrió, no reconstruyas de memoria. Los procesadores ofrecen comparar dos documentos y generar uno con las diferencias marcadas; en texto plano lo hace una herramienta de diferencias. La clave es el **ancestro común**: la última versión que ambas partes tenían igual. Comparar cada copia contra él muestra qué cambió cada persona. Comparar solo las dos copias muestra diferencias, pero no quién introdujo cuál.

El procedimiento es: localiza el ancestro, compara con la copia A, compara con la copia B, aplica lo que solo cambió una, y decide con las dos personas lo que cambiaron ambas. Al final, busca en el texto resultante una muestra de cambios de cada lado para confirmar que sobrevivieron.

### Con repositorios

Si el libro está en Markdown y bajo Git, cada persona puede trabajar en una **rama** y unirla después. Git combina solo los cambios que no se solapan. Cuando dos tocan las mismas líneas, marca un **conflicto** y espera a que alguien decida:

```text
<<<<<<< HEAD
Llegó al puerto en 1978, sin papeles.
=======
Llegó al puerto en 1981 con su hermana.
>>>>>>> correccion-teo
```

Las marcas delimitan las dos propuestas. Se resuelve escribiendo la frase correcta, borrando las marcas y registrando el cambio. No elijas un lado sin leer: a veces la solución toma algo de ambos.

Un detalle cambia mucho la experiencia: si cada párrafo es una sola línea larga, cualquier retoque marca el párrafo entero. Escribir una frase por línea en el archivo fuente hace las diferencias mucho más legibles, y Markdown las une al convertir. Es una convención que se acuerda al principio.

Git no combina bien documentos binarios como los de un procesador. Puede guardar sus versiones, pero no unirlas línea por línea.

### Pruebas en PDF

Una vez maquetado, el texto se revisa sobre pruebas. Ya no se edita el manuscrito: se anota sobre el PDF, y una persona traslada las correcciones a la maqueta. Aquí vale la misma disciplina: una sola lista consolidada, marcas claras, página y línea, y verificación de cada punto en la prueba siguiente.

Si alguien corrige «solo una cosita» en la maqueta sin reflejarla en la fuente, la próxima edición recuperará el error. Decide cuál es la fuente después de maquetar, y escríbelo. En muchos flujos la maqueta pasa a ser la referencia, y conviene exportar o sincronizar el texto al cerrar.

### Cerrar la ronda

Cerrar no es dejar de recibir mensajes. Es comprobar que no quedan cambios sin resolver ni comentarios abiertos, guardar la versión marcada como testimonio y la versión limpia como nueva referencia, y avisar.

Antes de enviar un archivo fuera del equipo, asegúrate de que no lleva revisiones ni comentarios ocultos. Ocultar las marcas en pantalla no las elimina: quien reciba el documento puede mostrarlas y leer conversaciones internas o frases descartadas. Los procesadores tienen funciones para inspeccionar el documento; úsalas sobre una copia y comprueba el resultado.

### Confidencialidad

Un manuscrito inédito y unas entrevistas son material sensible. Comparte con permisos por persona, no con enlaces abiertos. Retira el acceso al terminar. Si una persona entrevistada pidió que un dato no se publicara, ese dato no debe seguir en el historial de un documento que verán otros: la versión que se entrega se genera limpia.

### Una ronda completa, de principio a fin

![Secuencia de cinco pasos de una ronda: congelar la versión, revisar con cambios visibles, devolver, integrar en una sola pasada y cerrar](../../../assets/diagramas/clases/24-26-1.svg)

El flujo ordena los cinco momentos de una ronda: se congela la versión, se revisa con marcas, se devuelve una vez, se integra y se cierra. La conclusión es que cada paso tiene una persona y un aviso, y que la ronda no está terminada hasta que existen la versión limpia y la marcada. La figura deja de valer en la edición simultánea en tiempo real, donde revisión e integración se entremezclan; aun así, conviene marcar un momento de cierre.

Congelar no requiere nada técnico: es anunciar. «Te envío la versión 3; hasta que me la devuelvas no la toco». Devolver una sola vez evita la sucesión de archivos con «una cosita más», cada uno de los cuales obliga a quien integra a preguntarse cuál vale. Si tras devolver aparece algo importante, se comunica como una lista aparte, con su ubicación, para añadirla en la integración.

### Qué marcas conviene mirar de cerca

Las herramientas muestran muchos tipos de cambio y algunos se escapan a la vista. Una supresión de un punto y aparte une dos párrafos y apenas deja una señal mínima. Un cambio en una nota al pie, un encabezado de página o un pie de foto puede no aparecer en la zona que estás mirando. Las tablas registran peor algunas modificaciones de estructura.

Recorre el panel de revisiones de principio a fin, no solo las páginas. Después, lee el texto en su vista final, sin marcas, como lo leerá el público. La primera lectura verifica decisiones; la segunda descubre que la decisión aceptada dejó una frase sin verbo.

En cifras, nombres propios y negaciones, mira dos veces. Un «no» suprimido invierte una afirmación y ocupa tres caracteres. Una consulta de datos resuelta de memoria es otra fuente de errores: pide la fuente, sea una grabación, un documento o la propia persona.

### Edición simultánea con reglas

Cuando dos o tres personas trabajan a la vez en un documento en línea, la divergencia desaparece y surgen otros choques. Alguien reescribe el párrafo que otra persona está comentando. Alguien acepta una sugerencia que no le correspondía decidir.

Tres acuerdos lo resuelven en buena parte. Cada quien trabaja en una sección asignada. Todos, salvo quien integra, permanecen en modo de sugerencias. Nadie acepta ni rechaza propuestas ajenas fuera de la fase de integración. Los permisos de la herramienta pueden reforzarlo: dar a un revisor permiso solo para comentar o sugerir impide la edición directa por descuido.

Antes de la integración, pide que todos salgan del documento o dejen de editar, y nombra la versión en el historial. Así existe un punto al que volver que incluye las propuestas tal como estaban.

### Consultas consolidadas

Cuando las dudas pasan de una docena, los globos dispersos se vuelven difíciles de gestionar. Una **hoja de consultas** las reúne en una tabla: número, ubicación, fragmento, pregunta, respuesta y estado. En el texto queda solo el número.

La ventaja es que quien responde ve todo junto, puede contestar en una sentada y detecta que tres preguntas distintas tienen la misma causa. Para la corrección de un libro largo, se añade además la **hoja de estilo** de la obra: las decisiones tomadas sobre grafías, nombres, cifras y abreviaturas. Cada nueva decisión se apunta en el momento. Quien llegue después, corrector de pruebas incluido, no tendrá que deducirlas ni las revertirá por parecerle errores.

### Cuando el desacuerdo es de fondo

A veces el problema no es técnico. La autora rechaza una y otra vez un tipo de corrección, o quien corrige siente que sus propuestas se descartan sin leer. Las marcas no resuelven eso y los comentarios encadenados suelen empeorarlo.

Para la ronda, habla. Con dos ejemplos concretos delante, se discute el criterio y no cada caso: qué rasgos de la voz son deliberados, qué normas va a seguir el libro y quién decide lo que quede abierto. El resultado se escribe en la hoja de estilo. La herramienta registra decisiones; no sustituye la conversación que las hace posibles.

Recuerda también el límite de la corrección. Si el texto necesita reescribirse, eso es otro encargo, con otro plazo y otro acuerdo, y conviene decirlo antes de llenar el documento de cambios que nadie había pedido.

## Ejemplo guiado

Las personas, las entrevistas y las frases son ficticias.

Abril y Teo, tras el fin de semana perdido, reconstruyen y escriben su protocolo para la siguiente ronda:

> El archivo vigente está en la carpeta compartida, subcarpeta «trabajo», y es el único que hay allí. Del lunes al viernes lo tiene Teo. Abril anota ideas en la lista de pendientes. Teo marca todo cambio y pregunta cuando dude. Abril integra del sábado al martes. Ningún archivo viaja adjunto.

Teo recibe este pasaje:

> Mi padre tenía el taller ahí, en la esquina, y los sábados venían los vecino a que les arreglara las radios. Él no cobraba, bueno, cobraba en huevos. Eso fue hasta el 81.

Su devolución marca tres intervenciones. Corrige «los vecino» por «los vecinos», un error evidente. Deja intacta la frase «bueno, cobraba en huevos», que es habla de la entrevistada y da voz al texto. Y añade un comentario:

> Aquí dice que el taller siguió hasta el 81. En la entrevista anterior, ella cuenta que se fueron del barrio en 1978. ¿El taller continuó sin la familia, o una de las dos fechas está mal? No cambio nada.

Abril consulta su grabación: la entrevistada dijo 1981 aquí y 1978 allá. La llama. La familia se mudó en 1978 y el padre siguió yendo al taller tres años. Abril resuelve el comentario con esa explicación y añade, con el permiso de la entrevistada, una frase:

> Aunque ya nos habíamos mudado, él siguió yendo hasta el 81.

Esa frase es nueva y no pasó por Teo. El protocolo lo prevé: lo añadido en la integración se marca para una revisión breve. Teo la ve, confirma que está bien y la ronda se cierra con dos archivos: `entrevistas_v04_integrado-con-marcas.docx` y `entrevistas_v04_limpio.docx`.

El registro de decisiones dice:

> Fechas del taller: confirmadas con la entrevistada. Habla oral: se conserva; solo se corrigen errores de transcripción. Frase añadida en integración: revisada.

Compara con la ronda anterior. No hubo menos cambios. Hubo un solo texto, una duda que llegó a quien podía resolverla y un criterio escrito que servirá para las demás entrevistas.

### Segundo caso: las pruebas maquetadas

El mismo libro llega, semanas después, a pruebas en PDF. Abril, Teo y la diseñadora, todos ficticios, repiten el acuerdo con otra forma. Abril y Teo anotan cada uno sobre su copia, porque leer en paralelo ahorra tiempo, y Teo consolida: una sola lista, sin duplicados, con las contradicciones resueltas antes de que la diseñadora la vea.

Un fragmento de la lista:

| Número | Página y línea | Dice | Debe decir | Origen |
| --- | --- | --- | --- | --- |
| 1 | p. 14, l. 3 | los sábado | los sábados | Teo |
| 2 | p. 22, l. 18 | en 1978 | en 1981 | Abril, verificado en grabación |
| 3 | p. 31, título | partido en dos líneas tras «de» | partir antes de «de» | Teo |

Cada fila se puede ejecutar sin preguntar. Indica dónde, qué hay, qué debe haber y de dónde viene la petición. La diseñadora aplica los cambios, envía una segunda prueba y Teo no relee el libro entero: comprueba fila por fila y revisa además las páginas donde el texto se ha movido, porque una palabra añadida puede empujar líneas, dejar una viuda o alterar un salto de página.

Aparece en la segunda prueba un cambio que no estaba en la lista: un párrafo perdió la cursiva de un título. Lo anotan como hallazgo nuevo, con su número, y preguntan cómo ocurrió. La causa fue que se reimportó un párrafo desde el texto. Deciden que, a partir de ese momento, las correcciones se hacen solo en la maqueta y que al cerrar se exportará el texto para actualizar la fuente del EPUB. La decisión queda escrita con su fecha.

### Medir si el protocolo funcionó

Al terminar, tres preguntas bastan. Cuántas veces hubo dos copias editables. Cuántas consultas quedaron sin respuesta al cerrar. Cuántos errores ya corregidos reaparecieron. No necesitas una estadística: necesitas saber qué regla no se cumplió y por qué.

A menudo la causa es que la regla era incómoda. Si Abril abrió una segunda copia porque la carpeta compartida no le funcionaba en el tren, el remedio no es regañarla sino acordar cómo anotar ideas sin conexión. Un protocolo que solo se cumple en condiciones ideales no protege el texto cuando más falta hace.

### Plazos dentro de la colaboración

Una ronda sin fecha se alarga hasta que algo externo la corta, y entonces se integra con prisa. Cada paso del protocolo lleva su plazo: cuántos días para revisar, cuántos para responder consultas, cuándo se integra. Los plazos se acuerdan según la extensión y la dificultad del texto, y según las horas que cada persona tiene de verdad.

Conviene acordar también las entregas parciales. En un libro largo, devolver por capítulos permite que la autora empiece a contestar mientras continúa la corrección, y que un criterio equivocado se detecte en el capítulo dos y no en el doce. A cambio, exige más orden: cada capítulo tiene su archivo, su versión y su estado, y las decisiones tomadas en uno se aplican a los siguientes a través de la hoja de estilo.

Cuando alguien no puede cumplir, se avisa antes del vencimiento con una fecha nueva. Devolver a tiempo una revisión incompleta y decir qué falta suele ser mejor que callar, siempre que se indique con claridad hasta dónde se llegó. Un archivo revisado a medias sin esa señal se toma por terminado.

### Lo que queda para la siguiente vez

Cada libro deja conocimiento sobre las personas y sobre el texto. Guarda el protocolo con las enmiendas que surgieron, la hoja de estilo y la lista de problemas que costó resolver. Para el siguiente proyecto partirás de ahí, y la conversación inicial durará la mitad.

Revisa sin embargo que las reglas heredadas sigan teniendo sentido. Un acuerdo pensado para una autora y un corrector no sirve igual para una obra colectiva con ocho firmas, donde hay que decidir quién reúne las respuestas, qué ve cada autor de los textos ajenos y cómo se resuelve un criterio en el que dos no coinciden.

Antes de dar por terminado tu protocolo, léelo imaginando el peor día: alguien enferma a mitad de ronda y otra persona debe continuar. Comprueba que puede averiguar cuál es el archivo vigente, qué cambios están pendientes de decidir y a quién preguntar. Si la respuesta exige abrir el correo de la persona ausente, añade la regla que falta. Suele bastar una línea: dónde se deja escrito el estado de la ronda cada vez que alguien interrumpe su trabajo.

## Práctica

### Materiales

El texto de prueba del bloque, un procesador o editor en línea, una persona colaboradora o una segunda cuenta de prueba tuya, y opcionalmente Git.

### Pasos y tiempos

**1. Protocolo (20 minutos).** Redacta en una página archivo vigente, turnos, marcas, integración, plazo y cierre.

**2. Preparación (10 minutos).** Normaliza espacios y comillas antes, guarda la versión inicial y activa el control de cambios.

**3. Revisión (30 minutos).** La persona colaboradora corrige con marcas y deja al menos cuatro comentarios: una duda de datos, una de sentido, una de estilo y una explicación.

**4. Integración (25 minutos).** Acepta o rechaza cada cambio y responde cada consulta. Anota los criterios.

**5. Divergencia simulada (25 minutos).** Crea a propósito dos copias editadas de una versión común y fusiónalas usando la comparación. Registra los choques.

**6. Cierre (15 minutos).** Genera la versión limpia, inspecciona que no tenga marcas ni comentarios y archiva la marcada.

### Entregables

`protocolo-colaboracion.md`, `texto_v01.docx` o su equivalente, la versión marcada, la limpia y `decisiones.md`.

## Ejercicios

**Ejercicio 1. Consultas.** Reescribe «ojo aquí», «no me gusta» y «¿seguro?» como consultas respondibles. Criterio: problema, evidencia y decisión pedida. Pista: imagina quién la leerá en un mes.

**Ejercicio 2. Clasificar cambios.** Ubica en la matriz: corregir una tilde, cambiar un regionalismo, unificar cifras según norma, partir una oración larga. Criterio: razón de cada ubicación. Solución comentada: partir una oración puede cambiar énfasis y relaciones, así que no se trata como mecánico.

**Ejercicio 3. Ancestro común.** Explica con un ejemplo de tres frases por qué comparar solo dos copias no basta. Criterio: muestras un caso en que no se sabe si algo se añadió en una o se borró en la otra.

**Ejercicio 4. Conflicto.** Resuelve el bloque de conflicto de la clase suponiendo que la entrevistada llegó en 1978 con su hermana y sin papeles. Criterio: texto final sin marcas y mensaje de registro. 

**Ejercicio 5. Limpieza.** Entrega un documento que tuvo comentarios y demuestra que no quedan. Criterio: describes cómo lo comprobaste además de mirarlo.

**Ejercicio 6. Tres revisores.** Diseña la secuencia para autora, especialista y corrector. Criterio: se ve quién tiene el texto en cada momento y quién decide en caso de desacuerdo.

### Qué enseña el contraste

Las dos rondas de Abril y Teo usaron herramientas distintas y la misma lógica: un responsable del texto, cambios identificables, una sola lista que se integra y una comprobación posterior. Si mañana cambian de programa, el protocolo sobrevive con pequeños ajustes. Esa es la prueba de que acordaron una forma de trabajar y no una sucesión de botones.

Observa también lo que ninguna herramienta hizo por ellos: decidir que el habla de la entrevistada se respetaba, llamar para confirmar una fecha y avisar de una cursiva perdida. Esas tres acciones dependieron de leer con atención y de tener dónde dejar constancia.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Reaparecen errores ya corregidos | Se integró sobre una copia antigua | Un solo archivo de trabajo y ancestro identificado |
| No se sabe quién cambió qué | Control de cambios desactivado o sin nombre | Activarlo antes y configurar la autoría |
| Cambios importantes pasan inadvertidos | Miles de marcas mecánicas | Normalizar antes en un paso separado |
| Consultas sin respuesta | Preguntas vagas o fuera del documento | Comentarios respondibles ligados al fragmento |
| Comentarios internos llegan a terceros | Solo se ocultaron las marcas | Resolver, inspeccionar y verificar la copia |
| Frases a medias tras aceptar | Se aceptó parte de una corrección enlazada | Revisar el párrafo limpio después de integrar |

El error de origen es casi siempre social: nadie dijo quién tenía el texto. El más delicado es cambiar el sentido sin avisar, que daña la confianza aunque el cambio fuera una mejora.

## Autoevaluación

**1. ¿Por qué un adjunto crea un problema que un archivo compartido no tiene?**

<details><summary>Respuesta</summary>

Porque genera una copia independiente. Si ambas se editan, habrá que fusionarlas con decisiones manuales.

</details>

**2. ¿Cuándo comentas en lugar de cambiar?**

<details><summary>Respuesta</summary>

Cuando no sabes la solución, cuando el cambio puede alterar el sentido o cuando requiere una decisión de quien firma.

</details>

**3. ¿Qué es el ancestro común y para qué sirve?**

<details><summary>Respuesta</summary>

La última versión idéntica que tenían las partes. Permite saber qué cambió cada una y distinguir cambios compatibles de choques.

</details>

**4. ¿Por qué normalizar antes de activar el control de cambios?**

<details><summary>Respuesta</summary>

Para que las marcas muestren decisiones relevantes y no queden sepultadas por ajustes mecánicos, que se documentan aparte.

</details>

**5. ¿Git puede fusionar dos documentos de un procesador línea por línea?**

<details><summary>Respuesta</summary>

No de forma útil: son binarios o paquetes comprimidos. Puede guardar versiones, pero la comparación se hace con las funciones del procesador o convirtiendo a texto.

</details>

**6. ¿Qué haces si se te ocurre un cambio mientras otra persona tiene el texto?**

<details><summary>Respuesta</summary>

Lo anotas en la lista de pendientes y lo aplicas en tu turno. No abres una segunda copia.

</details>

**7. ¿Ocultar las marcas elimina las revisiones?**

<details><summary>Respuesta</summary>

No. Siguen en el archivo. Hay que aceptarlas o rechazarlas, eliminar comentarios en la copia de entrega y verificar.

</details>

**8. ¿Quién debe integrar y por qué uno solo?**

<details><summary>Respuesta</summary>

La persona acordada para esa ronda. Una sola evita decisiones simultáneas contradictorias y deja clara la responsabilidad.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Control de cambios | track changes | Registro visible de modificaciones atribuidas |
| Sugerencia | suggestion | Propuesta de cambio pendiente de aceptar o rechazar |
| Comentario | comment | Nota ligada a un fragmento, fuera del texto |
| Integración | integration | Conversión de propuestas aceptadas en texto |
| Fusión | merge | Combinación de dos líneas de cambios |
| Conflicto | conflict | Cambios incompatibles sobre el mismo lugar |
| Rama | branch | Línea de trabajo paralela en un repositorio |
| Ancestro común | common ancestor | Última versión compartida antes de divergir |
| Versión limpia | clean copy | Texto sin marcas ni comentarios |

## Evidencia y criterio de aceptación

El artefacto es `protocolo-colaboracion.md` aplicado a un texto. Lista de verificación:

- Define archivo vigente, turnos, integrador, plazo y cierre.
- Hay una versión marcada con autoría visible.
- Las consultas son respondibles y están resueltas.
- Las decisiones de criterio están registradas.
- La divergencia simulada se resolvió con un ancestro común.
- La versión limpia se inspeccionó.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Varias copias sin regla o marcas sin resolver |
| Suficiente | Una ronda completa según el protocolo |
| Sólido | Resuelve una divergencia sin pérdidas y mejora el protocolo con lo aprendido |

## Límites

No se abordan flujos de grandes redacciones, sistemas de publicación con bloqueo de secciones, contratos de edición ni la corrección profesional en sí, que tiene su propia parte. Las funciones de cada programa cambian y sus nombres también; compruébalos en la documentación vigente.

Los derechos sobre el texto y sobre las aportaciones dependen de acuerdos y leyes. Las personas entrevistadas pueden tener derechos y expectativas sobre lo que dijeron: respeta lo pactado. En accesibilidad, no dependas solo del color para distinguir revisores y ofrece las consultas también en una lista si alguien no puede usar los globos de comentario. Si una IA propone cambios, pásalos por el mismo control que los de una persona, atribúyelos como tales, declara el uso y no subas entrevistas confidenciales a servicios externos.

### Preguntas frecuentes

**¿Y si el colaborador no usa mi programa?** Acuerda un formato de intercambio y prueba antes con una página que las marcas sobreviven.

**¿Cuántas rondas?** Las que se hayan previsto. Escribirlo evita revisiones sin fin.

## Fuentes

- Documentación oficial de Microsoft Word sobre control de cambios, comparación de documentos e inspección: respalda las funciones descritas (oficial; verificada: https://support.microsoft.com/en-us/word/training/track-changes-in-word; consultada el 2026-12-25; verificado el control de cambios; comparación e inspección sin consultar).
- Documentación oficial de Google Docs sobre sugerencias, comentarios e historial de versiones: respalda el trabajo en línea (oficial; verificada: https://support.google.com/docs/answer/6033474?hl=en , https://support.google.com/docs/answer/190843?hl=en; consultada el 2026-12-25).
- Scott Chacon y Ben Straub, Pro Git: respalda ramas, fusiones y conflictos (ficha confirmada: https://git-scm.com/book/en/v2; consultada el 2026-12-25; contenido no consultado; se comprobó su índice).
- The Chicago Manual of Style: respalda la práctica de consultas al autor en la corrección (ficha confirmada: https://www.chicagomanualofstyle.org/home.html; consultada el 2026-12-25; contenido no consultado).
- ISO 5776, símbolos para la corrección de pruebas de texto: respalda la anotación normalizada de pruebas (ficha confirmada: https://committee.iso.org/standard/11913.html , https://committee.iso.org/committee/52214/x/catalogue/p/1/u/0/w/0/d/0; consultada el 2026-12-25; contenido no consultado; la edición de 1983 está retirada; la vigente en la ficha es ISO 5776:2022).

## Conexiones y siguiente paso

Se apoya en Google Docs, en Control de versiones con Git para textos y en Gestión de proyectos editoriales: Notion, Trello, Airtable, que fija quién y cuándo. Se completa con la parte de corrección y edición profesional.

Cuando el texto está acordado y convertido, falta saber si el archivo resultante funciona. La siguiente clase, QA digital, enseña a probarlo con método.

---

<div align="center">

**[← Clase 24.25](../../24/25/README.md) · [📘 Bloque 24](../../../partes/24-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.27 →](../../24/27/README.md)**

[⏮ Bloque 23](../../../partes/23-autopublicacion-y-plataformas-online.md) · [Bloque 25 ⏭](../../../partes/25-tipografia-diseno-y-produccion-fisica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
