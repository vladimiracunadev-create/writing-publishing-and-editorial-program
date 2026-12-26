<div align="center">

# 📗 Clase 28.13 — Citas, referencias y gestores bibliográficos

**Bloque 28 · Publicación científica y editorial académica · clase 13 de 30**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 28.12](../../28/12/README.md) · [📘 Bloque 28](../../../partes/28-publicacion-cientifica-y-editorial-academica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 28.14 →](../../28/14/README.md)**

[⏮ Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [Bloque 29 ⏭](../../../partes/29-revistas-y-publicaciones-seriadas.md)

</div>

---

**Roles que más usan esta parte:** [Divulgador/a científico](../../../roles/divulgador-cientifico.md) · [Editor/a académico y científico](../../../roles/editor-academico-cientifico.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md)

## Antes de empezar

En las dos clases anteriores viste que la lista de referencias de un artículo, marcada en JATS, permite enlazar cada cita con su fuente y alimentar bases de datos. Allí las referencias ya existían. Ahora retrocedemos al momento en que nacen: cuando alguien lee algo, decide apoyarse en ello y necesita poder decir dónde está.

El caso conductor es ficticio. Tomasa Quilodrán está revisando su artículo sobre vegetación de orilla antes de que entre a producción. Tiene una carpeta con PDF de nombres como «descarga (3).pdf», un documento con referencias pegadas de distintos sitios y una frase en la introducción, «se sabe que las franjas ribereñas reducen el sedimento en la mitad», que no recuerda dónde leyó. Ximena Antilef, la editora, le pide la fuente. Tomasa busca dos tardes.

Aprenderás a distinguir cita de referencia, a decidir cuándo citar, a detectar las citas descuidadas y a construir con un gestor bibliográfico una biblioteca de fuentes limpia. Producirás una biblioteca de veinte referencias y un documento con citas generadas desde ella.

Necesitas un gestor bibliográfico gratuito instalado; en los ejemplos se usa Zotero, pero los principios valen para otros. Necesitas también un procesador de texto compatible y acceso a algunas fuentes reales de un tema que te interese.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Distinguir cita y referencia y explicar la función de cada una.
2. Decidir con razones cuándo una afirmación necesita fuente.
3. Diferenciar citar textualmente, parafrasear y resumir, sin caer en apropiación.
4. Reconocer cinco formas de cita descuidada y corregirlas.
5. Construir una biblioteca en un gestor bibliográfico, con registros revisados y organizados.
6. Insertar citas en un documento y generar la lista de referencias desde la biblioteca.
7. Verificar que lo que atribuyes a una fuente está de verdad en ella.

## Por qué importa

Una referencia es una promesa: «si vas aquí, encontrarás lo que digo que encontrarás». El lector, el revisor y el editor no pueden repetir tus lecturas, pero pueden comprobar algunas. Cuando una promesa se rompe, se debilitan también las que no comprobaron.

El daño es además acumulativo. Una cifra mal atribuida puede copiarse de artículo en artículo, cada autor confiando en el anterior, hasta parecer un hecho establecido sin que nadie haya ido al origen. Quien edita puede cortar esa cadena preguntando lo que Ximena preguntó: ¿dónde está?

Hay además un costo práctico. Una bibliografía armada a mano la última noche suele contener errores de autor, año o páginas que obligan a devolver el manuscrito. Organizar las fuentes desde el primer día ahorra justamente las horas que más escasean.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Cita | Marca en el texto que remite a una fuente | Ubica exactamente qué se toma de dónde |
| Referencia | Descripción completa en la lista | Permite localizar la fuente |
| Paráfrasis | Reexpresar con tu construcción | Sigue requiriendo cita |
| Gestor | Base de datos personal de fuentes | Evita reescribir y permite cambiar de estilo |
| Verificación | Volver al original | Impide atribuir lo que no se dijo |

## La idea, paso a paso

### Cita y referencia: dos cosas que se necesitan

Una **cita** es la señal que pones en el texto, en el punto donde usas algo de otra fuente. Puede ser un número, un par formado por apellido y año o una nota al pie, según el estilo. Una **referencia** es la descripción completa de esa fuente en la lista final: quién, qué, dónde y cuándo.

![Dos columnas que comparan la cita dentro del texto con la referencia en la lista final: dónde van, qué contienen y para qué sirven](../../../assets/diagramas/clases/28-13-1.svg)

La comparación muestra que cada una resuelve un problema distinto. La cita contesta «¿esto de dónde viene?»; la referencia contesta «¿y cómo lo encuentro?». Lo que sostiene es que una sin la otra no sirve: una cita que no aparece en la lista no lleva a ninguna parte, y una referencia que no se cita no se sabe qué respalda. Deja de valer para las bibliografías de lecturas recomendadas, que listan obras sin citarlas; en ese caso deben presentarse como lo que son.

**Ejemplo.** «La cobertura vegetal reduce la velocidad del agua en superficie (Paredes, 2019).» Lo que va entre paréntesis es la cita. En la lista aparecerá la referencia de la obra de Paredes de 2019, inventada para esta clase.

**Contraejemplo.** «Varios estudios lo confirman.» No hay cita ni referencia. Quien lee no sabe cuáles estudios, cuántos, ni si confirman exactamente eso.

### Cuándo citar

La regla de fondo es que citas cuando algo no nació en ti y quien lee podría querer saber de dónde salió. Incluye frases textuales, ideas, datos, métodos, figuras, clasificaciones y también argumentos que reformulaste.

![Cuatro cuadrantes que cruzan si la idea es propia o ajena con si es conocimiento común o específico, para decidir cuándo citar](../../../assets/diagramas/clases/28-13-3.svg)

La matriz ayuda a decidir cruzando dos preguntas: ¿la idea es ajena?, ¿es específica? Sostiene que la mayor parte de lo que se toma de otros debe citarse. Su límite es que «conocimiento común» depende de la comunidad: lo que un hidrólogo da por sabido puede no serlo para un lector de otra área. Ante la duda, citar una obra general cuesta poco.

El cuadrante del trabajo propio ya publicado sorprende a muchos. Si reutilizas un párrafo, una figura o datos de un artículo tuyo anterior sin decirlo, presentas como nuevo algo que no lo es. A eso se le llama a menudo autoplagio, y además puede entrar en conflicto con los derechos que cediste. Lo estudiarás en Integridad.

Citar no es adornar. Cada cita debe cumplir una función: sostener una afirmación, reconocer una idea, permitir que se compruebe un método o situar una discusión. Si no puedes decir para qué está, probablemente sobra. Y una lista larga no demuestra rigor; demuestra que alguien escribió muchas líneas.

### Dónde poner la cita

Decidir que algo se cita es la mitad del trabajo; la otra mitad es colocar la señal de modo que se sepa qué cubre. Una cita al final de un párrafo largo deja una duda: ¿respalda la última frase, las tres últimas o el párrafo entero? El lector no puede saberlo, y el revisor tampoco.

La práctica segura es situar la cita junto a la afirmación que sostiene. Si una frase reúne dos ideas de fuentes distintas, cada cita va después de su idea. Si un párrafo entero resume una sola obra, anúncialo al principio («Paredes describe...») y deja claro dónde terminas de resumir y empiezas a opinar. Esa frontera es muy frágil: basta un «por lo tanto» tuyo para que parezca que la conclusión es de la otra persona.

La manera de nombrar la fuente también comunica. Una cita narrativa pone al autor en la oración: «Riquelme sostiene que...». Una cita entre paréntesis o con número lo deja al margen. La primera conviene cuando importa quién lo dice, porque hay un desacuerdo o una postura particular; la segunda, cuando importa lo dicho. Y los verbos no son intercambiables: «demuestra», «sugiere», «propone», «observa» y «supone» atribuyen grados distintos de certeza. Elegir «demuestra» para un estudio que solo sugiere es una forma discreta de cita descuidada.

### Citar, parafrasear, resumir

Hay tres formas principales de traer algo ajeno. **Citar textualmente** es reproducir las palabras exactas, entre comillas o en bloque aparte, con la página o el lugar. Conviene cuando la formulación importa, como una definición discutida. Debe ser breve y fiel: no cambies palabras sin indicarlo.

**Parafrasear** es decir una idea concreta con tu propia construcción. Requiere cita. No basta cambiar tres palabras por sinónimos dejando el mismo orden: eso es copia disfrazada. La prueba es escribir sin mirar el original, desde lo que comprendiste, y después compararlo.

**Resumir** es condensar una parte amplia o una obra entera. Requiere cita y requiere honestidad sobre el alcance: resumir un estudio de un solo río como si hablara de todos los ríos falsea aunque la cita sea correcta.

### Fuentes primarias, secundarias y de consulta

No todas las fuentes sirven para lo mismo. Una **fuente primaria** presenta de primera mano el dato, el texto o el hallazgo: el artículo que informa un estudio, la norma publicada, el manuscrito, el registro de mediciones. Una **fuente secundaria** analiza o sintetiza las primarias: una revisión, un manual especializado, una reseña. Las **obras de consulta**, como diccionarios y enciclopedias, orientan y definen.

La distinción depende de la pregunta. Una reseña de un libro es secundaria si quieres saber qué dice el libro, y primaria si estudias cómo se recibió. Para una cifra o una afirmación precisa, busca la primaria. Para una visión de conjunto, una revisión reciente puede ser la mejor fuente, y conviene decir que es una revisión, porque su autoridad descansa en cómo reunió los estudios.

Un error común es citar la introducción de un artículo para respaldar un hecho que ese artículo no investigó. La introducción resume lo que otros hicieron; si usas esa frase como prueba, citas un eco. Sigue el hilo hasta quien midió.

También la calidad de la fuente importa. Que algo esté publicado no lo hace fiable. Antes de apoyarte en una fuente pregunta quién la respalda, si pasó por alguna evaluación, cuándo se hizo y si ha sido discutida o corregida después. Una fuente débil puede citarse como objeto de análisis, pero no como sostén de una afirmación importante.

### Citar lo que no es un artículo

Cada vez se citan más cosas que no son libros ni artículos: conjuntos de datos, programas de computador, entrevistas, archivos audiovisuales, normas, documentos de archivo, publicaciones en redes. El principio no cambia: quien lee debe saber qué usaste y cómo encontrarlo.

Para un **conjunto de datos** hacen falta los responsables, el título, el repositorio, la versión y el identificador. La versión es decisiva porque los datos se actualizan. Para un **programa**, el nombre, la versión y quién lo desarrolla, de modo que alguien pueda repetir el análisis. Para una **comunicación personal**, como un correo o una conversación, muchos estilos la citan solo en el texto, porque el lector no puede recuperarla, y en cualquier caso hace falta el permiso de la persona. Para una **página web**, la fecha de consulta protege cuando el contenido cambia, y conviene guardar una copia propia o usar un servicio de archivo si las condiciones lo permiten.

Las entrevistas y los testimonios añaden una obligación ética: lo que alguien te contó no queda libre de usarse porque sepas citarlo. Importan el consentimiento, el anonimato pactado y las reglas de tu institución sobre investigación con personas.

### La cita descuidada

La mayoría de los problemas de citación no son fraudes, son descuidos. Aun así, sus efectos son reales.

La **cita que no dice lo que se le atribuye**. La fuente habla de laderas y el texto la usa para ríos. Ocurre al citar de memoria o a partir del título.

La **cita de segunda mano sin decirlo**. Alguien lee en un artículo B lo que dijo A y cita A sin haberlo leído. Si B entendió mal, el error se hereda. Lo correcto es ir a A; si no se puede, decir «A, citado en B».

La **cita de adorno**. Se pone una fuente prestigiosa junto a una afirmación que no respalda, para que parezca sólida.

La **cita acumulada**. Cinco referencias tras una frase, sin indicar qué aporta cada una.

La **cita a un documento retirado o sustituido**. Un artículo retractado, una versión preliminar que luego cambió, una norma reemplazada. Antes de enviar, comprueba que las fuentes clave no hayan sido corregidas o retractadas.

Hay además una práctica deliberada que conviene conocer para rechazarla: la **manipulación de citas**, pedir o insertar referencias para inflar los números de una persona o una revista. Un revisor que exige citar sus propios trabajos sin justificación científica debe ser señalado al editor.

### Qué datos necesita una referencia

Sea cual sea el estilo, casi siempre hay cuatro preguntas. ¿Quién la hizo?: autores, editores, institución. ¿Cuándo?: año, y a veces fecha completa. ¿Qué es?: título de la parte y del conjunto, como artículo y revista, o capítulo y libro. ¿Dónde se encuentra?: editorial, volumen, número, páginas, identificador o dirección.

El **tipo de documento** importa porque decide qué datos hacen falta. Un artículo necesita revista, volumen y páginas o número de artículo; un capítulo necesita el libro y sus responsables; un informe, la institución; un conjunto de datos, el repositorio y la versión; una página web, la fecha de consulta si el contenido cambia.

Los **identificadores persistentes** ayudan mucho. El DOI identifica un documento de forma estable aunque cambie su dirección; el ISBN identifica una edición de un libro. Si existe DOI, guárdalo. Pero un DOI correcto no garantiza que los demás campos lo sean.

### El gestor bibliográfico

Un **gestor bibliográfico** es un programa que guarda los datos de tus fuentes como registros, permite adjuntar archivos y notas y genera citas y listas en el estilo que elijas. Zotero es gratuito y de código abierto; existen otros, gratuitos y de pago, y muchas instituciones recomiendan alguno.

![Seis pasos para incorporar una fuente a un gestor bibliográfico y usarla después en un documento sin perder datos](../../../assets/diagramas/clases/28-13-2.svg)

El flujo muestra el camino de una fuente desde que la encuentras hasta que la citas. Sostiene que la revisión ocurre al entrar, no al salir: un registro corregido una vez sirve para siempre. Deja de valer si alguien escribe las citas a mano en el documento, porque entonces el gestor y el texto se separan.

**Capturar.** Puedes añadir una fuente con una extensión del navegador desde la página de la revista o del catálogo, introducir un identificador para que el programa busque los datos, importar un archivo de registros o escribirlos a mano. La captura automática es cómoda y falible: según la calidad de la página, puede traer el título en mayúsculas, el nombre de la revista abreviado de otra forma, autores mezclados o el tipo equivocado.

**Revisar.** Tras capturar, abre el registro y compáralo con la primera página del documento. Autores completos y en orden, título con la capitalización que corresponda, año, volumen, número, páginas, DOI. Para instituciones como autoras, indica que se trata de un nombre único, o el programa lo partirá en nombre y apellido.

**Organizar.** Usa colecciones por proyecto y etiquetas por tema o estado, como «leído», «por verificar», «citado». Elimina duplicados fusionándolos, no borrando a ciegas, porque uno puede tener las notas y el otro el archivo.

**Anotar.** Escribe junto a cada registro qué afirma la fuente que te interesa y en qué página. Copia las frases textuales entre comillas, siempre, para que dentro de seis meses no confundas su prosa con la tuya. Esa confusión es una de las vías por las que personas honradas terminan plagiando.

**Citar.** Con el complemento para el procesador de texto, insertas la cita eligiendo el registro. El programa mantiene la lista al final y la actualiza cuando añades o quitas citas. Si cambias de estilo, reescribe todo. Los estilos de muchos gestores se describen en un formato abierto llamado CSL, del que hay un repositorio amplio.

Dos precauciones. La primera: no edites a mano las citas generadas, porque se perderán al actualizar; corrige el registro. La segunda: antes de entregar, guarda una copia sin los campos activos si la revista la pide, y conserva siempre la versión con campos.

### Cuidar la biblioteca a lo largo del tiempo

Una biblioteca no se limpia una vez. Se degrada con el uso: entran duplicados, registros capturados a medias, etiquetas que significan lo mismo escritas de dos formas. Si la biblioteca sirve para más de un proyecto, ese desorden se hereda.

Fija una rutina breve. Cada vez que agregues fuentes, revísalas antes de cerrar la sesión. Una vez por semana, mira los registros marcados como «por verificar» y resuélvelos o descártalos. Antes de cada entrega, ordena la colección del proyecto por autor y por año: los duplicados y las rarezas saltan a la vista en una lista ordenada. Respalda la biblioteca en un lugar distinto de tu computadora y comprueba alguna vez que el respaldo se puede abrir, porque un respaldo que nunca se probó es una esperanza.

Conviene además saber salir. Los formatos de intercambio como RIS o BibTeX permiten llevar los registros a otro programa, aunque parte de las notas, colecciones o archivos adjuntos puede no viajar. Exporta de vez en cuando y mira qué se conserva. Depender de un solo programa sin copia portable es un riesgo innecesario para un trabajo de años.

### Citas en el flujo editorial

Para quien edita, las referencias son también un punto de control. No hace falta verificar cientos de fuentes para detectar problemas. Se puede comprobar que toda cita tenga referencia y viceversa, muestrear algunas al azar más las que sostienen las afirmaciones centrales, abrir los identificadores para ver que conducen al documento descrito y preguntar por las cifras sin origen claro.

El muestreo tiene una virtud: si en diez referencias aparecen tres errores, hay razones para pedir una revisión completa antes de seguir. Si no aparece ninguno, no queda probado que la lista sea perfecta, solo que no hay un descuido generalizado visible. Dilo así en tu informe.

La conversación con la autora importa tanto como la detección. Una nota que dice «la referencia 12 está mal» genera defensas. Una que dice «en la página citada no encuentro la cifra del 50 %; ¿puede indicarnos dónde aparece?» abre la comprobación sin acusar.

### Los límites del gestor

El programa da formato a lo que le das. No sabe si leíste la fuente, si dice lo que afirmas o si el año es el correcto. Un gestor lleno de registros sin revisar produce una bibliografía impecablemente formateada y equivocada. También depende de una biblioteca que hay que respaldar: si se pierde, se pierden las notas.

### Referencias inventadas

Los sistemas de inteligencia artificial generativa pueden producir referencias que parecen verdaderas y no existen: autores plausibles, revista conocida, páginas creíbles, y nada detrás. También pueden atribuir a un trabajo real algo que no dice. La única defensa es la de siempre, aplicada sin excepción: localiza cada fuente en un catálogo o en la página de la revista, ábrela y comprueba la afirmación. Ninguna referencia entra a la biblioteca solo porque un programa la propuso.

### Preguntas sobre casos límite

¿Se cita un diccionario? Sí, cuando la definición concreta sostiene un argumento; no hace falta para el significado corriente de una palabra. ¿Y una clase o una charla? Puede citarse como comunicación, con permiso de quien habló y sabiendo que el lector no podrá recuperarla; si existe una versión publicada, usa esa. ¿Qué pasa con una obra que circula en varias ediciones? Cita la que consultaste, porque las páginas y a veces el texto cambian; si importa la fecha original, indícala también según permita el estilo. ¿Y una traducción? Nombra a quien tradujo y aclara si la cita textual es de la versión publicada o tuya. Cada una de estas respuestas sale de la misma pregunta: qué necesita saber una persona para llegar exactamente a lo que tú viste.

## Ejemplo guiado

El caso es ficticio, incluidas todas las obras mencionadas. Tomasa trabaja sobre este párrafo de su introducción:

> Se sabe que las franjas ribereñas reducen el sedimento en la mitad. Muchos autores lo han demostrado (Paredes, 2019; Huenchumán, 2016; Soto y Vial, 2021; Riquelme, 2012). Como dice Paredes, la vegetación es la mejor solución.

**Paso 1: separar afirmaciones.** Hay tres: una cifra («la mitad»), un consenso («muchos autores») y una atribución («Paredes dice que es la mejor solución»).

**Paso 2: buscar la cifra.** En su carpeta encuentra un informe de una institución regional que menciona reducciones «de hasta la mitad» en parcelas experimentales. «Hasta la mitad» es un máximo observado, no una regla. Y el informe cita a su vez un estudio anterior, que ella localiza: eran parcelas en ladera, no orillas de río.

**Paso 3: revisar la acumulación.** Abre las cuatro fuentes. Dos tratan de orillas, una de laderas y la cuarta es una revisión que encuentra resultados muy variables según el ancho de la franja y la pendiente. La frase «muchos autores lo han demostrado» esconde esa variabilidad.

**Paso 4: comprobar la atribución.** Paredes no dice que la vegetación sea la mejor solución. Dice que fue la más eficaz de las tres medidas que comparó en su sitio.

**Paso 5: reescribir.**

> Las franjas de vegetación en las orillas pueden reducir el sedimento que llega al cauce, aunque la magnitud varía con su ancho y con la pendiente del terreno (Soto y Vial, 2021). En sitios comparables se han descrito reducciones apreciables (Huenchumán, 2016; Riquelme, 2012). En un estudio en laderas, la cubierta vegetal fue la más eficaz de las tres medidas comparadas (Paredes, 2019), resultado que no puede trasladarse sin más a un cauce.

**Paso 6: un caso de segunda mano.** En su discusión, Tomasa cita a un autor de 1974 a quien nunca leyó; lo tomó de la revisión de Soto y Vial. Pide el original a la biblioteca de su universidad. Mientras no llega, escribe la cita como secundaria. Cuando llega, descubre que el texto de 1974 hablaba de arrastre en caminos de tierra, no en orillas. La revisión lo había mencionado como antecedente general y Tomasa lo había convertido en prueba. Lo retira de la discusión y conserva el registro en su biblioteca con una nota que explica por qué, para no volver a usarlo por error dentro de un año.

**Antes y después.** El texto nuevo es menos rotundo y mucho más defendible. Cada cita tiene un papel visible. La cifra desapareció porque su fuente no la sostenía para este caso. Además, la prudencia mejora el artículo: ahora el estudio de Tomasa responde a una pregunta abierta en lugar de confirmar algo supuestamente sabido.

**Paso 7: la biblioteca.** Corrige en el registro del informe el autor institucional, que el programa había partido como si fuera una persona, y añade a cada registro una nota con la página y la frase que respalda el uso.

## Práctica

**Taller: veinte referencias que resisten una comprobación.** Duración orientativa: dos sesiones de dos horas.

**Materiales.** Un gestor bibliográfico gratuito con su complemento para el procesador; un tema propio; acceso a un catálogo de biblioteca y a fuentes en línea; un documento nuevo.

**Pasos.**

1. (20 minutos) Escribe en una frase la pregunta que guía tu búsqueda.
2. (60 minutos) Reúne veinte fuentes reales de al menos cuatro tipos: artículo, libro o capítulo, informe institucional, página o conjunto de datos.
3. (50 minutos) Revisa cada registro contra el documento. Anota en `registro-correcciones.md` qué campos estaban mal al capturar.
4. (30 minutos) Organiza colecciones y etiquetas; resuelve duplicados; agrega una nota con página a diez registros.
5. (45 minutos) Escribe `documento-citas.docx` u `.odt` de unas quinientas palabras con una cita textual, tres paráfrasis y dos resúmenes, insertados desde el gestor.
6. (15 minutos) Cambia el estilo de todo el documento y observa qué se modifica.
7. (20 minutos) Elige cinco citas y pide a otra persona que verifique en la fuente lo que afirmas. Anota el resultado en `verificacion.md`.

**Entregables.** La biblioteca exportada como `biblioteca.ris` o `biblioteca.bib`, el documento, `registro-correcciones.md` y `verificacion.md`.

Si una fuente no la puedes abrir, no la cites como leída. Márcala «por verificar».

**Variante para quienes editan.** Si tu trabajo es editar más que escribir, haz el taller con un manuscrito ajeno publicado en abierto, cuya licencia permita trabajar con él, o con uno escrito por un compañero con su permiso. Carga sus referencias en el gestor, toma una muestra de ocho, verifícalas y redacta la nota que enviarías a la autora. Fíjate en el tono: cada observación debe decir qué encontraste, dónde lo buscaste y qué le pides, sin suponer mala fe. Guarda la nota como `nota-a-la-autora.md`. La comparación entre tu primera redacción y una segunda, escrita al día siguiente, suele enseñar tanto como la verificación.

## Ejercicios

**1. ¿Cita o no? (básico).** Escribe ocho afirmaciones de tu área y decide cuáles necesitan fuente. *Criterio:* cada decisión tiene una razón ligada al lector previsto. *Pista:* piensa quién podría preguntar «¿según quién?».

**2. Paráfrasis honrada (básico).** Toma un párrafo tuyo, dáselo a otra persona para que lo parafrasee mirando y luego sin mirar. Comparen. *Criterio:* la segunda versión no conserva la construcción original y mantiene el sentido y el alcance. *Solución comentada:* quien mira tiende a sustituir palabras; quien no mira reorganiza.

**3. Diagnóstico (intermedio).** Escribe cinco frases con cinco descuidos distintos de cita y sus correcciones. *Criterio:* otra persona identifica al menos cuatro. *Pista:* usa la lista de la sección sobre cita descuidada.

**4. Registro roto (intermedio).** Captura tres fuentes difíciles (un informe institucional, un capítulo, una página sin autor) y documenta qué hizo mal la captura. *Criterio:* los tres registros generan referencias completas. *Solución comentada:* las instituciones requieren el modo de nombre único; el capítulo, el tipo correcto y los editores del libro.

**5. Perseguir una cifra (avanzado).** Busca una cifra que circule en textos de tu área y sigue la cadena de citas hasta el origen, si existe. *Criterio:* presentas la cadena con cada eslabón verificado y dices dónde se pierde o cambia. *Pista:* anota las palabras exactas de cada versión.

**6. Protocolo de equipo (avanzado).** Tres coautores comparten biblioteca. Redacta las reglas: quién añade, cómo se revisa, cómo se etiqueta, cómo se resuelven duplicados y qué se hace antes de enviar. *Criterio:* una página, aplicable sin reunión. *Solución comentada:* lo decisivo es definir quién verifica y cómo queda señalado.

### Preguntas que conviene hacerse antes de enviar

Antes de dar por cerrada la lista, recorre el texto una vez mirando solo las afirmaciones, no la redacción. En cada una pregúntate: ¿esto lo sé porque lo medí, porque lo leí o porque me suena? Lo medido se muestra con datos; lo leído lleva cita y ubicación; lo que solo suena se investiga o se retira. Esta pasada suele encontrar frases como la de Tomasa, instaladas en el borrador desde la primera versión y nunca examinadas.

Después haz la pasada inversa, desde la lista hacia el texto. Cada referencia debe justificar su lugar. Si una fuente quedó de una versión anterior y ya no sostiene nada, sácala. Si una aparece citada muchas veces, pregúntate si el artículo depende demasiado de ella y si conviene contrastarla con otra. Por último, mira quién está y quién falta: una bibliografía formada solo por trabajos de un grupo, un país o una lengua puede dejar fuera investigaciones pertinentes, y vale la pena buscarlas en lugar de suponer que no existen.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Citas sin referencia o referencias huérfanas | Lista armada a mano | Genera la lista desde las citas |
| Nombres de instituciones partidos | Captura automática tratada como persona | Marca el nombre como institucional |
| Título en mayúsculas en la lista | Se copió tal cual de la web | Corrige la capitalización en el registro |
| Frase ajena presentada como propia | Notas sin comillas | Copia siempre entrecomillado y con página |
| Cifra sin origen localizable | Cita de memoria o de segunda mano | Ve al original o retira la cifra |
| Cambios manuales que se pierden | Se editó el texto de la cita generada | Corrige el registro y actualiza |
| Fuente retractada en la lista | No se comprobó antes de enviar | Revisa las fuentes clave y señala su estado |

El error más grave es citar lo que no se ha leído. No es solo un riesgo de equivocarse: afirma implícitamente una comprobación que no ocurrió. El segundo es atribuir a una fuente más de lo que dice. Es el más difícil de detectar, porque la referencia existe, está bien formateada y el revisor rara vez abrirá el original. Depende casi por completo de la honradez y el cuidado de quien escribe.

Lee los errores de la tabla como señales y no como faltas personales. Casi todos nacen de la prisa y de un hábito evitable: dejar la documentación para el final. Quien captura, revisa y anota en el momento de leer rara vez necesita pasar dos tardes buscando una cifra. Ese cambio de momento vale más que cualquier función del programa.

## Autoevaluación

**1. ¿En qué se diferencian cita y referencia?**

<details><summary>Respuesta</summary>

La cita es la marca en el punto del texto donde se usa la fuente; la referencia es su descripción completa en la lista.

</details>

**2. Reformulaste por completo una idea ajena. ¿Debes citarla?**

<details><summary>Respuesta</summary>

Sí. La cita reconoce la idea, no solo las palabras.

</details>

**3. ¿Qué harías si no consigues el trabajo original que otro autor menciona?**

<details><summary>Respuesta</summary>

Indicar que lo citas a través de la fuente leída, o prescindir de él si la afirmación depende de su contenido exacto.

</details>

**4. ¿Qué no puede hacer un gestor bibliográfico?**

<details><summary>Respuesta</summary>

No comprueba que la fuente diga lo que afirmas, que hayas leído el documento ni que los campos capturados sean correctos.

</details>

**5. Una herramienta de IA te propone una referencia convincente. ¿Cuál es el paso siguiente?**

<details><summary>Respuesta</summary>

Localizarla en un catálogo o en la revista, abrirla y comprobar la afirmación; si no aparece, descartarla.

</details>

**6. ¿Por qué es problemático reutilizar texto propio sin citarlo?**

<details><summary>Respuesta</summary>

Porque presenta como nuevo un material publicado y puede chocar con los derechos cedidos a quien lo publicó.

</details>

**7. ¿Cuándo conviene una cita textual?**

<details><summary>Respuesta</summary>

Cuando la formulación exacta importa para el análisis, por ejemplo una definición en disputa, y siempre breve y con su ubicación.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Cita | citation | Marca en el texto que remite a una fuente |
| Referencia | reference | Descripción completa de una fuente en la lista |
| Cita textual | direct quotation | Reproducción exacta de palabras ajenas, señalada |
| Paráfrasis | paraphrase | Reexpresión propia de una idea ajena, con cita |
| Gestor bibliográfico | reference manager | Programa que organiza fuentes y genera citas |
| Registro | record | Conjunto de datos de una fuente en el gestor |
| DOI | digital object identifier | Identificador persistente de un documento |
| CSL | Citation Style Language | Formato abierto para describir estilos de cita |
| Cita secundaria | secondary citation | Mención de una fuente conocida a través de otra |
| Manipulación de citas | citation manipulation | Inserción de citas para inflar cifras |

## Evidencia y criterio de aceptación

La evidencia es una **biblioteca de veinte referencias en un gestor y un documento con citas generadas**.

Lista de verificación:

- Veinte registros de al menos cuatro tipos, con los campos revisados.
- Sin duplicados; organizados por colección o etiqueta.
- El documento tiene citas insertadas desde el gestor y lista generada.
- Cada cita tiene su referencia y viceversa.
- Al menos cinco afirmaciones verificadas por otra persona en la fuente.
- Las fuentes no abiertas están señaladas como tales.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Registros sin revisar, citas escritas a mano o fuentes no localizables |
| Suficiente | Biblioteca completa y documento generado, con algún campo por corregir |
| Sólido | Registros exactos, notas con página, verificación documentada y protocolo de mantenimiento |

## Límites

Esta clase no enseña las reglas de ningún estilo en particular; eso es materia de la siguiente. Tampoco enseña a buscar bibliografía de forma sistemática, que tiene sus propios métodos y protocolos según la disciplina.

Las convenciones varían. En algunas áreas la cita textual es frecuente; en otras casi no existe. El derecho penaliza o permite la reproducción de fragmentos según la ley aplicable: citar correctamente no resuelve por sí solo los permisos para reproducir figuras, poemas o fragmentos extensos. Esto no es asesoría legal.

Las funciones y condiciones de los programas cambian; verifica la documentación vigente. Si usas servicios que sincronizan tu biblioteca en la nube, no subas documentos con datos personales o material confidencial sin autorización, y respeta las licencias de los archivos que adjuntas, sobre todo al compartir una colección con otras personas.

El uso de IA para resumir fuentes puede orientar una lectura, no sustituirla. Decláralo según la política de la revista. La accesibilidad también alcanza a las referencias: enlaces con identificadores claros y listas estructuradas, no líneas sueltas, ayudan a quien usa un lector de pantalla.

## Fuentes

- Zotero, documentación oficial. Respalda el uso del gestor, sus formas de captura y su complemento para procesadores de texto. (sugerida, no consultada en esta versión)
- Citation Style Language, documentación del proyecto. Respalda la existencia de un formato abierto para estilos. (sugerida, no consultada en esta versión)
- ICMJE, *Recommendations for the Conduct, Reporting, Editing, and Publication of Scholarly Work*. Respalda la recomendación de no citar a herramientas de IA como autoras y el cuidado de las referencias. (sugerida, no consultada en esta versión)
- Committee on Publication Ethics (COPE), directrices sobre manipulación de citas y ética editorial. Respalda que forzar citas es una mala práctica. (sugerida, no consultada en esta versión)
- International DOI Foundation, documentación sobre el sistema DOI. Respalda la función de los identificadores persistentes. (sugerida, no consultada en esta versión)

## Conexiones y siguiente paso

Se apoya en JATS XML: fundamentos, donde viste la referencia marcada, y en Flujo de producción con XML. Se conecta con Integridad: plagio, fabricación y revistas depredadoras, porque la frontera entre descuido y apropiación depende de estos hábitos, y con Investigación y documentación, donde las fuentes se buscan y evalúan. Reaparece en el proyecto final, donde entregarás referencias normalizadas como parte del dossier.

La siguiente clase, Estilos de referencia y normalización, toma tu biblioteca y la viste de distintas maneras. Verás por qué hay tantos estilos, qué lógica tienen y cómo detectar las inconsistencias que ningún programa corrige solo.

---

<div align="center">

**[← Clase 28.12](../../28/12/README.md) · [📘 Bloque 28](../../../partes/28-publicacion-cientifica-y-editorial-academica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 28.14 →](../../28/14/README.md)**

[⏮ Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [Bloque 29 ⏭](../../../partes/29-revistas-y-publicaciones-seriadas.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
