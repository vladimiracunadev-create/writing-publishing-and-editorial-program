<div align="center">

# 📗 Clase 32.19 — Auditoría de obra asistida

**Bloque 32 · IA aplicada al ecosistema editorial · clase 19 de 26**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 32.18](../../32/18/README.md) · [📘 Bloque 32](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 32.20 →](../../32/20/README.md)**

[⏮ Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [Bloque 33 ⏭](../../../partes/33-investigacion-y-documentacion.md)

</div>

---

**Roles que más usan esta parte:** [Especialista en IA editorial](../../../roles/especialista-ia-editorial.md)

## Antes de empezar

En Humano vs IA vs humano+IA medías formas de trabajo antes de adoptarlas. Ahora el libro ya está hecho, o casi, y la pregunta es otra: ¿qué pasó realmente y en qué estado está lo que vamos a entregar? Traes de Alucinaciones y fact-checking el método para contrastar afirmaciones, de Copyright, procedencia y privacidad las preguntas sobre derechos y datos, y de Políticas de plataformas sobre IA la clasificación por elementos.

El caso conductor es inventado. La editorial de Lucía Ferrer está a punto de enviar a imprenta una guía de senderos accesibles escrita por un colaborador, Daniel Ruiz. Daniel comenta, de pasada, que «se apoyó bastante en la IA para los capítulos del final». No hay un registro completo. Hay un historial de conversaciones que exportó a medias, varias versiones del documento y una declaración de dos líneas. Lucía pide a Mateo que revise la obra antes de firmar. No le pide que adivine qué frases escribió una máquina, cosa que nadie puede hacer con seguridad, sino que establezca qué se puede saber, qué está comprobado y qué riesgos quedan.

Eso es una auditoría. Vas a producir un archivo llamado `auditoria.md`: un informe de una obra o de un capítulo asistido, con su alcance, la evidencia examinada, los hallazgos, los riesgos y las acciones correctivas con responsable. Puedes usar un texto tuyo en el que hayas usado alguna herramienta, o uno preparado para la práctica.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Definir el alcance y los criterios de una auditoría antes de mirar la obra.
2. Reconstruir el proceso a partir de evidencia de distinta fuerza y declarar los vacíos.
3. Comprobar afirmaciones, citas, datos personales, derechos y sesgos con un muestreo justificado.
4. Verificar que la declaración de uso coincide con lo que muestra la evidencia.
5. Redactar hallazgos separando hecho, criterio incumplido, consecuencia y acción.
6. Priorizar por gravedad y extensión y comprobar que las correcciones se hicieron.

## Por qué importa

Una obra puede tener buen aspecto y arrastrar una referencia que no existe, un párrafo que nadie leyó, una descripción que atribuye una capacidad falsa a un lugar o una declaración que dice menos de lo que se hizo. En una guía de senderos accesibles, afirmar que un camino admite silla de ruedas cuando tiene un tramo de escalones no es una errata: alguien puede organizar una salida confiando en ello.

Auditar sirve para detectar a tiempo y también para aprender. Cada hallazgo apunta a un punto del proceso donde faltó algo. Si solo se corrige la frase, el siguiente libro repetirá la historia.

Sirve además para responder. Ante una plataforma, una lectora, un autor o un juez, «creemos que estaba bien» vale poco. «Comprobamos esto, de esta manera, en esta fecha, y esto no pudimos comprobarlo» es una posición honrada, aunque no sea perfecta.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Alcance | Qué se examina y qué no | Evita que el informe parezca garantizar todo |
| Evidencia | Versiones, registros, fuentes y permisos | Separa lo comprobado de lo supuesto |
| Reconstrucción | Historia de cada elemento | Indica dónde concentrar la revisión |
| Muestreo | Revisión de una parte escogida con criterio | Permite auditar obras largas sin engañarse |
| Hallazgo | Hecho contrastado con un criterio | Convierte una impresión en algo accionable |
| Seguimiento | Comprobar la corrección | Sin él el informe es solo un archivo |

## La idea, paso a paso

### Qué es auditar y qué no es

**Auditar** es examinar de forma ordenada una obra y su proceso contra criterios fijados, con evidencia, para informar a quien debe decidir. Tres palabras de esa definición importan. Ordenada: sigue un plan y otra persona podría repetirlo. Contra criterios: se compara con algo, como la política de la editorial, un contrato, una norma de estilo, una fuente. Informar: el auditor señala y recomienda; decide quien tiene la responsabilidad.

No es corregir. La correctora arregla; quien audita registra lo que encuentra, aunque después se arregle. No es una segunda edición. No es una investigación para castigar a alguien. Y no es un detector: no pretende determinar por el estilo si una frase salió de un modelo. Como verás en Detección de texto generado: límites, esa determinación no es fiable, y una auditoría que se apoye en ella se derrumba.

Conviene que quien audita no sea quien produjo lo auditado. En equipos pequeños no siempre es posible; entonces se separa en el tiempo, se usa una lista fija y se declara en el informe que no hubo independencia.

### El recorrido completo

![Secuencia de seis fases de una auditoría de obra asistida: acordar alcance, reunir evidencia, reconstruir, comprobar, valorar riesgos e informar con seguimiento](../../../assets/diagramas/clases/32-19-1.svg)

La figura muestra las seis fases en orden. Lo que sostiene es que la comprobación viene después de acordar el alcance y reconstruir la historia: empezar leyendo en busca de fallos hace que se revise con detalle lo que aparece primero y deprisa lo que queda para el final, que a menudo es lo más frágil. El dibujo no debe leerse como una línea sin retorno. Un hallazgo puede obligar a pedir evidencia nueva o a ampliar el alcance, y entonces se vuelve atrás, dejando escrito el cambio.

Antes de empezar, reparte el tiempo disponible. Como orientación de trabajo, no como norma, reserva la mayor parte para comprobar y una porción fija, que no se toca, para redactar y para verificar correcciones. Las auditorías que se quedan sin informe o sin seguimiento suelen haber gastado todo en la búsqueda.

También conviene distinguir su profundidad. Una **revisión de control** recorre una lista breve sobre lo de mayor riesgo y cabe en horas. Una **auditoría completa** reconstruye y comprueba con muestreo. Una **auditoría por incidente** parte de una queja concreta y sigue ese hilo hasta su origen y sus casos hermanos. Nombra cuál haces, porque cada una permite concluir cosas distintas.

### Alcance y criterios

El **alcance** dice qué entra: toda la obra o unos capítulos, el texto o también imágenes, índice y descripción comercial. Dice qué comprobaciones se harán y cuáles no. Y dice cuándo termina.

Los **criterios** son aquello contra lo que se compara. Para la guía de senderos: cada dato de recorrido coincide con una fuente identificada o con una visita documentada; ninguna afirmación de accesibilidad sin respaldo; las citas existen y dicen lo que se les atribuye; no hay datos personales sin base; las imágenes tienen derechos anotados; la declaración describe lo que se hizo.

Fijarlos antes protege en dos sentidos. Impide relajar la exigencia cuando aparece un problema incómodo, e impide inventar exigencias después para justificar un rechazo. Si un criterio nuevo se vuelve evidente durante el trabajo, se añade, pero se dice que se añadió.

**Contraejemplo.** «Revisar que todo esté bien.» No se puede terminar ni demostrar, y quien lea el informe creerá que se miró lo que no se miró.

### Reunir la evidencia

La **evidencia** es lo que permite a otra persona comprobar una afirmación sobre el proceso o la obra. Pide, por orden: la versión que se va a publicar; las versiones anteriores; el registro de uso de herramientas, si existe; las fuentes del autor, notas y fotografías; contratos, permisos y licencias; la declaración de uso; y las condiciones de la herramienta en la fecha de uso, si hay datos sensibles en juego.

No toda evidencia pesa igual.

![Cuatro niveles de evidencia, desde el recuerdo de quien participó hasta el archivo versionado y la fuente original que cualquiera puede volver a comprobar](../../../assets/diagramas/clases/32-19-2.svg)

La figura ordena la fuerza. El recuerdo orienta pero se reescribe solo; la anotación hecha después se redacta sabiendo ya qué se busca; el registro del momento es mucho mejor; y las versiones y fuentes originales permiten comprobar de nuevo. Lo que sostiene es que en el informe cada conclusión debe decir en qué se apoya. No vale como jerarquía absoluta: un registro puede estar incompleto o editado, y un recuerdo detallado puede llevarte a la prueba decisiva.

Al recibir material, haz una copia y trabaja sobre ella. Anota qué recibiste, de quién y cuándo. Si el historial de conversaciones contiene datos personales o cosas ajenas al libro, pide solo lo pertinente y protege lo que recibas.

### Reconstruir qué se hizo

Con la evidencia, arma una tabla por elementos o por apartados: quién lo creó, qué intervención automática hubo, qué revisión humana consta y con qué respaldo. Admite un cuarto estado que mucha gente evita: **no determinable**.

Comparar versiones es la técnica más útil. Una herramienta de control de cambios muestra qué apareció entre una fecha y otra. Un apartado que surge entero, sin borradores ni notas, y que coincide con una salida del historial exportado, tiene una historia clara. Uno que surge entero sin historial es una señal para revisar, no una prueba de origen: pudo escribirse en otro programa o pegarse desde las notas.

No confundas reconstrucción con sospecha. El objetivo es dirigir la comprobación. Lo que tiene poca historia y alto riesgo se revisa a fondo, venga de donde venga.

### Preguntar a quienes participaron

Las personas saben cosas que ningún archivo registra: que un capítulo se escribió en un tren, que las distancias salieron de una aplicación del teléfono, que la herramienta se usó para «completar» un apartado cuando faltaban notas. Una conversación bien llevada ahorra horas.

Llévala sin tono de interrogatorio. Explica para qué es la auditoría y qué pasará con lo que se cuente. Pregunta por hechos y por secuencias, no por etiquetas. «¿Cómo escribiste el capítulo 9? ¿Qué tenías delante? ¿Qué pasó con lo que te devolvió?» rinde más que «¿usaste IA?». Deja espacio para decir «no me acuerdo», que es una respuesta valiosa. Anota las respuestas como declaraciones y busca después la evidencia que las apoye o las contradiga.

Si alguien cambia su versión al ver un documento, no lo presentes como mentira. La memoria de un proceso de meses es poco fiable para todos, y precisamente por eso se quiere registro.

### Imágenes, mapas, índice y textos de venta

La auditoría suele quedarse en el cuerpo del libro y olvida lo que más se ve. En las **imágenes**, comprueba que representen lo que dice el pie, que no tengan elementos imposibles, que estén identificadas como generadas o retocadas cuando corresponda y que cada una tenga su permiso. Una fotografía «mejorada» que borra una barandilla o un escalón cambia la información, no solo la estética.

En **mapas y esquemas**, contrasta nombres, escalas, sentidos y leyendas con una fuente. Un dibujo generado puede parecer un mapa sin serlo. En el **índice**, verifica una muestra de entradas contra las páginas finales. En **sinopsis, contracubierta, palabras clave y anuncios**, busca promesas que el libro no cumple y datos que ya se corrigieron dentro.

Y la **accesibilidad** del propio producto: si las descripciones de imágenes se generaron, lee cada una con la imagen delante. Una descripción fluida puede describir otra cosa, y quien depende de ella no tiene forma de saberlo.

### Comprobar datos y citas

Extrae las afirmaciones comprobables: cifras, fechas, nombres, lugares, distancias, horarios, citas, referencias y afirmaciones de hecho de las que alguien podría depender. Numéralas. Para cada una busca la fuente y da un veredicto: confirmada, incorrecta, no verificable o desactualizada.

En referencias y citas la comprobación tiene dos niveles. Primero, que la obra exista, con ese autor, título y año. Segundo, que diga lo que se le atribuye. El segundo nivel se salta a menudo y es donde se esconden los errores más finos: una referencia real que no sostiene la frase a la que acompaña.

Los datos que cambian, como horarios, tarifas o estado de un camino, necesitan además fecha. Un dato correcto el año pasado puede ser falso hoy, con o sin IA.

### Qué fuente vale para cada afirmación

No toda comprobación vale lo mismo, y conviene decidirlo por tipo de dato. Para una fecha histórica o un cargo, busca el documento de la institución o una obra de referencia reconocible. Para el texto de una norma, la publicación oficial. Para el horario o el estado de un lugar, quien lo gestiona, con fecha. Para lo físico, como un desnivel o la anchura de un paso, a veces la única prueba es medirlo o una visita documentada con fotografías.

Desconfía de la confirmación circular. Si la herramienta dio un dato y al buscarlo encuentras cinco páginas que lo repiten con las mismas palabras, quizá las cinco beben del mismo origen, o fueron generadas. Sigue la cadena hasta alguien que pueda saberlo de primera mano. Y no pidas a la misma herramienta que confirme lo que dijo: no es una fuente, y su respuesta afirmativa no añade nada.

En `comprobaciones.md`, cada fila lleva la afirmación literal, su ubicación, la fuente consultada, la fecha, el veredicto y quién comprobó. Si el veredicto es «confirmada», otra persona debe poder llegar a la misma fuente con esos datos. Cuando dos fuentes serias se contradicen, el veredicto no es elegir la que conviene: es anotar la discrepancia y decidir cómo se redacta en el libro, quizá diciendo que las fuentes difieren.

### Muestrear sin engañarse

En una obra larga quizá no puedas comprobar todo. El **muestreo** es legítimo si se declara y se diseña. Combina tres partes: todo lo de riesgo alto, sin excepción; una muestra al azar del resto, escogida por un procedimiento que no sea «lo que me llamó la atención», como numerar las afirmaciones y sortear; y una muestra dirigida a los apartados con peor historia documental.

Fija una regla de ampliación: si en la muestra aleatoria aparece un error grave, se revisa todo el bloque del que procede. Y escribe la consecuencia honrada: lo no revisado queda sin opinión. «No se hallaron errores en las 40 afirmaciones comprobadas de 310» es una frase correcta. «La obra no contiene errores» no lo es.

### Las afirmaciones que no parecen datos

Al extraer lo comprobable, es fácil recoger solo números y nombres propios. Se escapan frases que afirman algo sin una sola cifra: «el camino está bien señalizado», «los expertos recomiendan», «es seguro para niños», «la mayoría de los visitantes». Cada una promete algo que alguien debió saber.

Para cazarlas, lee preguntando quién lo sabe y cómo. Las atribuciones sin sujeto, como «se dice» o «diversos estudios muestran», piden un estudio concreto o la retirada de la frase. Las generalizaciones piden un alcance. Las garantías de seguridad casi siempre piden ser sustituidas por una descripción de lo observado: en lugar de «es seguro», «en la visita de tal mes no había desniveles junto al río; las condiciones cambian con las lluvias». Es un texto más modesto y mucho más útil para quien decide.

### Sesgos, derechos y datos personales

Más allá de los datos, revisa tres cosas.

**Representación.** Busca quién aparece haciendo qué, quién queda fuera y qué se da por normal. En una guía de accesibilidad, mira si las personas con discapacidad figuran como quienes deciden y disfrutan o solo como receptoras de ayuda, y si «accesible» se reduce a la silla de ruedas, olvidando vista, oído o comprensión. La clase Sesgos y representación en modelos amplía el método.

**Derechos.** Para cada imagen, mapa, fragmento citado o texto ajeno: autor, permiso, alcance. Para lo generado: qué herramienta, qué condiciones y si la editorial necesita exclusividad que no puede asegurar. Busca las frases muy distintivas para detectar copias evidentes, sabiendo que una búsqueda negativa no prueba originalidad.

**Datos personales.** Nombres, fotografías, testimonios, ubicaciones. Comprueba que haya base para publicarlos y averigua si se enviaron a servicios externos durante el proceso. Esto último no se arregla corrigiendo el libro y puede requerir asesoría; depende de la ley aplicable.

### Párrafos sin revisar

Hay señales de material que entró sin lectura: restos de la conversación, como «claro, aquí tienes el texto»; marcadores sin rellenar; cambios bruscos de tratamiento o de unidades; repeticiones casi literales entre apartados; descripciones que valdrían para cualquier lugar.

Trátalas como indicios de falta de revisión, que es lo que puedes demostrar o descartar, y no como prueba de autoría automática. Un párrafo genérico escrito por una persona cansada es el mismo problema editorial.

### La declaración frente a los hechos

Compara la declaración de uso con la tabla reconstruida. Tres resultados son posibles: coincide; dice menos de lo que consta; o dice cosas que la evidencia no permite confirmar. La segunda obliga a corregirla y a revisar lo ya declarado a plataformas. La tercera se anota como no confirmado.

Redacta la versión corregida con hechos concretos: qué herramienta, en qué elementos, para qué, con qué revisión. La plantilla de declaración de uso de IA del repositorio ofrece la estructura.

### Escribir un hallazgo

Un **hallazgo** bien escrito tiene cinco partes. El **hecho** observado, con su ubicación. El **criterio** que no cumple. La **evidencia**. La **consecuencia** posible. La **acción** recomendada, con responsable y plazo.

Compara. «El capítulo 9 está raro y parece de IA.» Frente a: «Cap. 9, apartado 2: se afirma que el sendero es apto para silla de ruedas en todo su recorrido. Criterio: toda afirmación de accesibilidad con respaldo. Evidencia: las fotografías del autor muestran tres escalones; no consta visita posterior. Consecuencia: riesgo para quien planifique la salida. Acción: retirar la afirmación hasta comprobarlo en el lugar; responsable, el autor con la editora».

La segunda versión no menciona la IA porque no hace falta. El problema es el mismo sea cual sea el origen. El origen importa en la recomendación de proceso.

La misma disciplina vale para lo que encuentras fuera del alcance. Mientras revisas los capítulos finales puede aparecer un error en el segundo, que no entraba. No lo ignores ni amplíes la auditoría sin decirlo: anótalo en un apartado aparte, comunícalo a quien decide y deja que resuelva si se revisa también. Así el informe sigue diciendo con exactitud qué se examinó y nada útil se pierde por no encajar en el plan.

### Priorizar

![Matriz de cuatro cuadrantes que cruza la gravedad de un hallazgo con su extensión en la obra para ordenar las acciones correctivas](../../../assets/diagramas/clases/32-19-3.svg)

La matriz ordena por gravedad y extensión. Sostiene que un fallo grave y aislado obliga a buscar otros iguales, porque rara vez está solo, y que muchos fallos leves apuntan al procedimiento. Deja de valer si la gravedad se decide por lo vistoso: una frase torpe llama más la atención que una distancia equivocada, y la segunda es peor.

Acompaña la prioridad con una recomendación clara sobre la publicación: puede publicarse, puede publicarse tras corregir lo señalado, o no debe publicarse todavía. La decisión es de la dirección; si decide publicar contra la recomendación, queda anotado quién y por qué.

### Contar lo encontrado

El informe lo leerá alguien con poco tiempo que debe decidir. Empieza por un resumen de pocas líneas: recomendación, hallazgos graves, lo que no se pudo comprobar y lo que hace falta decidir. Después el detalle.

Usa un lenguaje que describa sin calificar a personas. «La referencia 14 no se localizó» y no «el autor inventó una referencia». Distingue en cada frase lo observado de lo que infieres. Y antes de cerrar, deja que quien escribió la obra vea los hallazgos y aporte lo que tenga: puede mostrar la fuente que no encontrabas. Sus observaciones se incorporan, también cuando no cambian la conclusión.

### Cerrar: seguimiento y causas

La auditoría no termina al entregar. Comprueba cada corrección en el archivo final, no en la promesa. Busca si la misma afirmación aparece en sinopsis, índice o materiales de promoción. Revisa que arreglar una cosa no rompiera otra.

Pregunta después por la causa. ¿No había registro? ¿Nadie verificó los datos de los últimos capítulos porque se acababa el plazo? ¿El contrato no decía nada? Cada causa lleva una medida para el siguiente libro. Esa es la parte que convierte un susto en una mejora.

## Ejemplo guiado

Todo es ficticio: la obra, las personas, los senderos y las cifras.

**Antes.** La nota de Daniel: «Usé IA para redacción y algunas ideas. Revisado». La primera reacción de Mateo es leer el final buscando frases «de máquina».

A la media hora tiene subrayadas quince frases que le suenan artificiales y ninguna comprobada. Varias son de capítulos que, según las versiones, Daniel escribió antes de usar la herramienta. Cambia de método.

**Después.** Alcance acordado con Lucía: capítulos 8 a 12, texto, mapas, descripciones de accesibilidad y declaración. Fuera: estilo general y los capítulos 1 a 7, salvo una muestra. Criterios, los de arriba.

Evidencia: cinco versiones fechadas; historial de conversaciones exportado que cubre los capítulos 10 y 11, no el 8, 9 ni 12; carpeta de fotografías; notas de visitas de seis de los ocho senderos.

Reconstrucción, extracto:

| Apartado | Historia documentada | Intervención | Respaldo de campo |
| --- | --- | --- | --- |
| Cap. 9 | Aparece completo entre dos versiones | No determinable | Fotos, sin notas |
| Cap. 10 | Coincide en gran parte con salidas del historial | Generado y editado poco | Notas de visita |
| Cap. 12 | Borradores sucesivos | No determinable | Sin fotos ni notas |

Comprobación: todas las afirmaciones de accesibilidad y distancias de los cinco capítulos, 64 en total; del resto, una muestra sorteada de 30.

Tres hallazgos. Primero, el de los escalones, grave. Segundo, en el capítulo 10, una fuente citada con título y año que Mateo no encuentra en catálogos ni en la web del organismo que se le atribuye; se marca como no verificable y se pide al autor el original. Daniel no lo tiene: venía de una respuesta de la herramienta. Se elimina y, por la regla de ampliación, se revisan todas las referencias del libro, donde aparece otra igual. Tercero, el capítulo 12 describe dos recorridos para los que no hay visita ni fuente. No se puede afirmar que sean falsos. No se puede publicar como comprobado.

Recomendación: no enviar a imprenta. Acciones: visita o fuente oficial para el capítulo 12, o suprimirlo; corrección del 9; eliminación de las referencias; declaración reescrita. Causas: no hubo registro desde el principio, los capítulos finales se escribieron contra el plazo y nadie pidió fuentes de campo.

Lucía retrasa la imprenta. Dos semanas después Mateo comprueba cada corrección en el archivo final y descubre que la contracubierta aún promete «ocho rutas totalmente accesibles». Es la frase que más gente iba a leer.

### Segundo caso: auditoría por incidente

Meses después de otro libro, también inventado, una lectora escribe: en la biografía breve de una botánica local se dice que dirigió un jardín que, según el archivo municipal que ella consultó, nunca dirigió.

El alcance es estrecho al principio. Mateo localiza la frase, busca su historia y encuentra en el registro que el párrafo salió de una petición de resumen sobre notas de la autora. En las notas pone «colaboró en el jardín». La herramienta escribió «dirigió» y la revisión, centrada en estilo, no lo cotejó.

Ya tiene el hecho, el criterio y la causa probable. Entonces amplía: busca en el mismo registro todos los párrafos obtenidos a partir de notas y compara cada verbo que atribuye un cargo, un logro o una fecha con la nota de origen. Encuentra dos casos más, menores: «fundó» donde decía «participó en la creación», y un año redondeado.

Las acciones son tres: corregir los archivos disponibles y anotar la fe de erratas para lo impreso; contestar a la lectora agradeciendo y explicando qué se corrigió, sin culpar a nadie ni a ninguna máquina; y añadir al procedimiento que todo resumen de notas sobre personas se coteje frase por frase. El caso muestra que una auditoría puede empezar pequeña y crecer siguiendo una causa, sin revisar el libro entero.

## Práctica

**Materiales.** Una obra o capítulo de entre dos y cinco mil palabras con algún uso de herramientas, propio o preparado con datos inventados y errores conocidos; sus versiones y notas; la plantilla de declaración.

**Paso 1 (15 minutos).** Escribe `alcance.md`: qué entra, qué no, criterios, quién recibe el informe y si hay independencia.

**Paso 2 (20 minutos).** Inventaría la evidencia y clasifica su fuerza.

**Paso 3 (20 minutos).** Reconstruye la historia por apartados, incluyendo lo no determinable.

**Paso 4 (45 minutos).** Extrae y numera las afirmaciones. Comprueba las de riesgo y una muestra sorteada. Anota fuente y veredicto en `comprobaciones.md`.

**Paso 5 (20 minutos).** Revisa representación, derechos, datos personales y declaración.

**Paso 6 (30 minutos).** Redacta `auditoria.md` con hallazgos de cinco partes, prioridad, recomendación, límites y causas.

**Entregables:** `alcance.md`, `comprobaciones.md` y `auditoria.md`.

## Ejercicios

**1. Alcance.** Acota «audita mi libro» para un recetario de 200 páginas con dos días disponibles.
*Criterio de aceptación:* prioriza por riesgo, dice qué queda fuera y fija criterios. *Pista:* alérgenos, cantidades y tiempos de cocción antes que estilo.

**2. Reescribe el hallazgo.** «Las referencias dan mala espina.»
*Criterio de aceptación:* cinco partes, con ubicación y evidencia comprobable.

**3. Fuerza de evidencia.** El autor afirma que verificó todas las fechas; no hay anotaciones. ¿Qué escribes?
*Criterio de aceptación:* distingue lo declarado de lo comprobado sin acusar. *Solución comentada:* «El autor declara haberlas verificado; no consta registro. Se comprobó una muestra de tantas, con tal resultado».

**4. Muestreo.** Diseña la muestra para 310 afirmaciones con 40 de riesgo alto.
*Criterio de aceptación:* todas las de riesgo, muestra sorteada con procedimiento descrito y regla de ampliación.

**5. Sin registro.** Explica cómo auditarías una obra sin ningún historial.
*Criterio de aceptación:* se centra en la calidad comprobable, declara el origen como no determinable y no recurre a detectores como prueba.

**6. Causa.** Para el hallazgo de la contracubierta, propone la medida de proceso.
*Criterio de aceptación:* actúa sobre el procedimiento, con responsable y forma de comprobarla.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Se subraya lo que «suena a máquina» | Se audita el origen por el estilo | Auditar datos, derechos y revisión comprobables |
| El informe parece garantizar todo | Alcance no declarado | Decir qué no se miró |
| Referencias «verificadas» que no sostienen la frase | Solo se comprobó que existen | Leer el pasaje pertinente |
| Hallazgos que nadie puede actuar | Sin ubicación ni criterio | Usar las cinco partes |
| Se corrige el libro y no la sinopsis | No se siguieron las repeticiones | Buscar la afirmación en todos los materiales |
| El siguiente libro repite el fallo | No se analizaron causas | Medida de proceso con responsable |

El más dañino es el primero. Consume el tiempo que haría falta para comprobar y además puede acabar en una acusación sin fundamento contra un colaborador. La pregunta útil no es quién escribió esta frase, sino si es cierta, si la podemos publicar y si alguien respondió por ella.

## Autoevaluación

**1. ¿En qué se diferencia auditar de corregir?**

<details><summary>Respuesta</summary>

La auditoría examina contra criterios, registra con evidencia e informa a quien decide. La corrección modifica el texto.

</details>

**2. ¿Por qué fijar criterios antes?**

<details><summary>Respuesta</summary>

Para no rebajarlos ante un problema incómodo ni inventarlos para justificar un juicio previo.

</details>

**3. ¿Qué significa «no determinable»?**

<details><summary>Respuesta</summary>

Que la evidencia no permite saber cómo se produjo un elemento. Se declara así y se decide la revisión según el riesgo.

</details>

**4. ¿Cuáles son los dos niveles al comprobar una referencia?**

<details><summary>Respuesta</summary>

Que exista con esos datos y que diga lo que se le atribuye.

</details>

**5. ¿Cómo se informa de una muestra sin errores?**

<details><summary>Respuesta</summary>

«No se hallaron errores en tantas de tantas afirmaciones», nunca «la obra no tiene errores».

</details>

**6. ¿Qué partes tiene un hallazgo?**

<details><summary>Respuesta</summary>

Hecho y ubicación, criterio, evidencia, consecuencia y acción con responsable.

</details>

**7. ¿Qué haces si aparece una referencia inexistente?**

<details><summary>Respuesta</summary>

Retirarla y revisar todas las referencias, porque rara vez es un caso aislado.

</details>

**8. ¿Cuándo se cierra una auditoría?**

<details><summary>Respuesta</summary>

Cuando las correcciones se comprueban en la versión final y las causas tienen una medida asignada.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Auditoría | audit | Examen ordenado contra criterios, con evidencia e informe |
| Alcance | scope | Lo que se examina y lo que queda fuera |
| Criterio de auditoría | audit criterion | Referencia contra la que se compara |
| Evidencia | evidence | Material que permite comprobar una afirmación |
| Hallazgo | finding | Hecho contrastado con un criterio, con consecuencia |
| Muestreo | sampling | Revisión de una parte escogida con un procedimiento |
| Acción correctiva | corrective action | Medida para arreglar el fallo y su causa |
| Trazabilidad | traceability | Posibilidad de seguir un elemento hasta su origen |
| Independencia | independence | Que audite quien no produjo lo auditado |
| Seguimiento | follow-up | Comprobación de que las acciones se cumplieron |

## Evidencia y criterio de aceptación

El artefacto es `auditoria.md`, con sus comprobaciones. Verifica que:

- tiene alcance y criterios declarados;
- clasifica la evidencia y señala lo no determinable;
- comprueba lo de riesgo alto completo y describe la muestra del resto;
- cada hallazgo tiene cinco partes;
- compara la declaración con los hechos;
- recomienda publicar, corregir o detener;
- enumera límites, causas y seguimiento.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Opiniones sobre el estilo sin comprobaciones |
| Suficiente | Criterios, comprobaciones documentadas y hallazgos accionables |
| Sólido | Además muestreo declarado, seguimiento en la versión final y medidas sobre las causas |

## Límites

Auditar al final es caro y llega tarde. Si cada libro necesita una reconstrucción como la del ejemplo, el problema no está en la auditoría sino en que no se anotó nada ni se verificó por el camino. Usa sus resultados para mover las comprobaciones hacia delante: un registro desde el primer día, fuentes pedidas en el encargo y un cotejo al cerrar cada capítulo convierten la auditoría en una confirmación breve.

Hay además un sesgo de quien audita. Cuando sabes que un capítulo se hizo con herramientas, tiendes a mirarlo con más severidad y a pasar por alto errores parecidos en el resto. La muestra sorteada de capítulos sin intervención conocida sirve de contraste: si allí aparecen fallos con la misma frecuencia, la causa que buscabas quizá sea otra, como el plazo o la falta de fuentes.

Una auditoría no certifica que una obra esté libre de errores, de infracciones o de sesgos. Informa sobre lo examinado, con la evidencia disponible, en una fecha. Tampoco es un dictamen legal: las cuestiones de derechos, datos o responsabilidad dependen de la ley aplicable y deben ir a asesoría.

No conviertas la auditoría en vigilancia de las personas. Acuerda de antemano qué historiales se piden, quién los ve y cuánto se conservan. Un colaborador que teme que se lea cada conversación dejará de guardar registros, y la siguiente auditoría será peor.

En materias especializadas, como salud, seguridad o accesibilidad física, comprobar contra una fuente general no basta: hace falta una persona competente en la materia y, a veces, verificar en el lugar.

El informe también debe ser accesible: encabezados, tablas con cabecera y severidad escrita con palabras.

### Preguntas frecuentes

**¿Se puede auditar después de publicar?** Sí, ante una queja o como control periódico. Las acciones cambian: corregir, avisar, actualizar archivos o retirar.

**¿Puede una IA ayudar a auditar?** Puede extraer listas de cifras y nombres o señalar incoherencias. Sus salidas se comprueban igual y no sustituyen la consulta de la fuente. No envíes material que no deba salir.

**¿La auditoría sirve si la dirección ya decidió publicar?** Sirve menos, pero sirve. Documenta el estado en que salió la obra, identifica lo que habrá que corregir en la siguiente versión y prepara respuestas fundadas si llega una queja. Lo que no debe hacerse es redactar el informe para que respalde la decisión tomada. Si la recomendación era detener y se publicó, el informe lo dice, con el nombre de quien decidió y sus razones. Un documento ajustado a posteriori no protege a nadie y enseña al equipo que auditar es un adorno.

**¿Quién paga o dedica el tiempo?** Conviene preverlo en el calendario y, si el contrato con colaboradores incluye obligaciones de registro y entrega de fuentes, recordarlo al encargar. Una auditoría improvisada la víspera de la imprenta suele reducirse a una lectura rápida que luego se presenta como revisión.

**¿Cuánto tiempo guardo el informe y la evidencia?** Lo que exijan tus contratos y la ley aplicable, sin conservar datos personales más de lo necesario. Decide la conservación al definir el alcance, no cuando el disco se llene.

**¿Qué hago si el autor se niega a entregar el historial?** Audita lo comprobable, declara la limitación y aplica lo que diga el contrato.

## Fuentes

- NIST, *Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile* (NIST AI 600-1), 2024. Qué respalda: los riesgos propios de contenido falso e inventado que justifican comprobar; se consultó su ficha (oficial, consultada el 2026-12-26).
- C2PA, *Content Credentials Explainer*, versión 2.2. Qué respalda: que un registro de procedencia muestra historia y manipulaciones, no la veracidad del contenido (oficial, consultada el 2026-12-26).
- OpenAI, anuncio del clasificador de texto escrito por IA y su retirada en 2023 por baja precisión. Qué respalda: no usar un detector como prueba en una auditoría (oficial, consultada el 2026-12-26).
- ISO 19011, *Directrices para la auditoría de los sistemas de gestión*. Qué respalda: los conceptos generales de alcance, criterios, evidencia, hallazgo e independencia; se trata de auditoría de sistemas, no de obras (sugerida, no consultada en esta versión).
- W3C, *Web Content Accessibility Guidelines (WCAG)*. Qué respalda: que la accesibilidad abarca distintas necesidades; no certifica recorridos físicos (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Esta clase recorre hacia atrás lo diseñado en Pipeline multiagente + humano y usa Alucinaciones y fact-checking, Copyright, procedencia y privacidad y Políticas de plataformas sobre IA. Muestra por qué hace falta Registro de procedencia de intervenciones: sin él, la mitad de la auditoría es «no determinable».

Uno de los puntos que has revisado es la representación. Para hacerlo con método necesitas entender de dónde salen los patrones que un modelo repite y cómo ponerlos a prueba. Ese es el tema de Sesgos y representación en modelos.

---

<div align="center">

**[← Clase 32.18](../../32/18/README.md) · [📘 Bloque 32](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 32.20 →](../../32/20/README.md)**

[⏮ Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [Bloque 33 ⏭](../../../partes/33-investigacion-y-documentacion.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
