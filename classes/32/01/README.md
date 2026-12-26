<div align="center">

# 📗 Clase 32.01 — IA y edición: panorama y vocabulario

**Bloque 32 · IA aplicada al ecosistema editorial · clase 1 de 26**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 31.20 (otro bloque)](../../31/20/README.md) · [📘 Bloque 32](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 32.02 →](../../32/02/README.md)**

[⏮ Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [Bloque 33 ⏭](../../../partes/33-investigacion-y-documentacion.md)

</div>

---

**Roles que más usan esta parte:** [Especialista en IA editorial](../../../roles/especialista-ia-editorial.md)

## Antes de empezar

Esta clase abre el bloque sobre inteligencia artificial en el trabajo editorial. Traes de bloques anteriores la idea de cómo recorre un libro el camino desde el original hasta el lector: alguien escribe, alguien edita, alguien corrige, alguien diseña y alguien publica y promociona. Si ya cursaste Corrección y edición profesional, sabes además que cada intervención sobre un texto tiene un responsable. No necesitas saber programar ni haber usado antes una herramienta de inteligencia artificial.

El caso que nos acompañará es inventado. Lucía Ferrer coordina una editorial de cuatro personas que publica guías prácticas y algo de narrativa. Un lunes, en la reunión de equipo, propone «usar IA para ir más rápido». Mateo, que corrige, contesta que ni hablar de que una máquina reescriba los manuscritos. Valeria, que lleva la promoción, dice que ella ya la usa todos los días. Jorge, el diseñador, pregunta si hablan de las imágenes. Al cabo de media hora han discutido mucho y no han decidido nada, porque cada persona llamaba «IA» a una cosa distinta.

Ese es el problema que vas a resolver: tener palabras precisas. Con ellas podrás decir qué herramienta se usa, qué entra en ella, qué sale, quién lo revisa y qué se guarda. Vas a producir un archivo llamado `glosario-ia-editorial.md` con quince términos, cada uno con una definición sencilla y un ejemplo editorial propio. Ese glosario te servirá en todas las clases del bloque, y en las reuniones de tu equipo si lo tienes.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Distinguir un modelo, un producto que lo usa y un flujo de trabajo que incluye personas.
2. Explicar con palabras propias por qué un modelo de lenguaje produce texto verosímil sin consultar una verdad.
3. Diferenciar modelos de lenguaje, modelos de imagen, voz sintética y sistemas que combinan herramientas.
4. Usar con precisión los términos instrucción, contexto, salida, entrenamiento, alucinación, agente y procedencia.
5. Separar lo que una herramienta hace de lo que aparenta hacer, mediante una prueba concreta.
6. Describir un uso de IA en una sola frase que diga tarea, material, resultado y responsable.
7. Redactar un glosario de quince términos con un ejemplo editorial de cada uno.

Fíjate en que ninguno pide saber construir un modelo. Piden hablar de él sin magia y sin miedo, que es lo que hace falta para decidir.

## Por qué importa

Una palabra demasiado amplia produce decisiones malas. Si la política de una editorial dice «no se permite usar IA», quedan prohibidos, leído al pie de la letra, el corrector ortográfico del procesador de textos, el dictado del teléfono y el filtro de correo no deseado. Nadie quiso decir eso. Si dice «se permite usar IA», cabe desde pedir un sinónimo hasta subir un manuscrito inédito a un servicio gratuito cuyas condiciones nadie ha leído. Tampoco quiso decir eso nadie.

El vocabulario tiene además consecuencias fuera de la editorial. Las plataformas de venta, algunos contratos y algunas normas distinguen entre contenido generado y contenido asistido, o exigen informar de ciertas salidas sintéticas. Para cumplir cualquiera de esas reglas primero tienes que poder describir lo que hiciste. Quien no tiene palabras para su proceso declara de más, de menos o al azar.

Hay, por último, una razón de oficio. Buena parte del entusiasmo y del rechazo descansa en imaginar que la máquina «sabe», «entiende», «busca» o «decide» como una persona. A veces hace algo que se parece mucho al resultado de saber. Parecerse no es lo mismo, y la diferencia se paga en erratas, en citas inexistentes y en promesas que el libro no cumple.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Modelo y producto | El producto añade instrucciones, filtros y memoria al modelo | La misma pregunta puede dar resultados distintos en dos servicios |
| Entrenamiento | Los parámetros se ajustan con ejemplos previos | Explica lo que el modelo conoce y lo que no |
| Generación | La salida se compone por probabilidad | Lo verosímil puede ser falso |
| Contexto | Lo que entra en la conversación condiciona la salida | Sin tu material, la herramienta rellena |
| Alucinación | Afirmación inventada con forma correcta | Obliga a verificar datos, citas y nombres |
| Agente | Encadena pasos y usa herramientas | Un error se propaga y puede ejecutar acciones |

## La idea, paso a paso

### Antes del nombre: tres preguntas sobre cualquier herramienta

Deja por un momento la sigla. Ante cualquier programa que te ofrezca «inteligencia», hazte tres preguntas: ¿qué le doy?, ¿qué me devuelve? y ¿cómo se fabricó la regla que convierte lo primero en lo segundo?

En un programa clásico, alguien escribió la regla. Si el corrector marca dos espacios seguidos, es porque una persona le dijo: cuando veas dos espacios, avisa. Puedes leer la regla, discutirla y predecir qué hará siempre.

En los sistemas de aprendizaje automático, nadie escribe la regla completa. Se le muestran muchos ejemplos y un procedimiento matemático ajusta millones de números internos, llamados parámetros, hasta que las salidas se parecen a lo esperado. El resultado es una regla que funciona y que nadie puede leer como se lee una norma ortográfica. Puedes observar qué hace, probarlo, medirlo; no puedes abrirlo y encontrar la línea que dice por qué escogió esa palabra.

De ahí salen dos consecuencias prácticas. La primera: la confianza en una herramienta de este tipo se gana probándola en tu tarea y con tu material, no leyendo su publicidad. La segunda: puede acertar noventa veces y fallar la siguiente de un modo raro, que un programa de reglas jamás produciría.

### Inteligencia artificial: un nombre paraguas

**Inteligencia artificial** es un nombre amplio para sistemas que realizan tareas que asociamos con capacidades humanas: reconocer, clasificar, predecir, generar, planificar. No designa una tecnología única ni un producto. El filtro de correo no deseado, el reconocimiento de caracteres que convierte una página escaneada en texto y la herramienta que redacta una contraportada caben todos bajo el paraguas, y no plantean los mismos riesgos.

Por eso conviene no usarlo solo. En una frase útil, el paraguas se cambia por la función: «un modelo que transcribe audio», «un clasificador que ordena manuscritos por género», «un asistente que propone títulos». La decisión editorial cambia con la función. Transcribir una entrevista grabada para luego cotejarla no se parece a puntuar automáticamente qué originales merecen lectura, porque lo segundo afecta a personas y puede dejar fuera a quien escribe de forma menos habitual.

**Inteligencia artificial generativa** es la parte del paraguas que produce contenido nuevo: texto, imagen, audio, video o código. Nuevo quiere decir que la salida no estaba almacenada tal cual esperando tu pregunta. No quiere decir original en sentido literario ni jurídico, ni garantiza que no se parezca mucho a algo existente.

### El modelo de lenguaje

Un **modelo de lenguaje** es un sistema entrenado para producir texto a partir de texto. Su operación básica se puede describir sin fórmulas: dado lo que hay hasta ahora, calcula qué fragmentos podrían venir después y con qué probabilidad, escoge uno, lo añade y repite. Esos fragmentos se llaman **unidades** o, en inglés, *tokens*: pueden ser una palabra corta, un trozo de palabra o un signo.

Piensa en la frase «La editora revisó el manuscrito y devolvió sus». Lo probable es «notas», «comentarios», «correcciones»; lo improbable, «zanahorias». El modelo no ha visto a esa editora ni ese manuscrito. Sabe, en el sentido estadístico, qué continuaciones encajan con esa forma de decir las cosas.

Que la operación sea simple de describir no significa que el resultado lo sea. Para continuar bien un argumento jurídico o un diálogo irónico, los parámetros tienen que recoger regularidades muy complejas de la lengua y del mundo descrito en los textos. Por eso estos sistemas resumen, traducen, cambian de registro y razonan sobre problemas con una soltura que habría parecido imposible hace pocos años. Sería un error decir que «solo adivinan la siguiente palabra» como si eso los volviera inútiles.

El error contrario es concluir que consultan la verdad. La generación, por sí sola, no incluye un paso de comprobación contra los hechos. Si la continuación más verosímil coincide con lo cierto, acierta. Si lo cierto es raro, reciente o está mal representado en lo que aprendió, puede producir con el mismo aplomo algo falso. La fluidez de la frase no informa sobre su verdad.

**Ejemplo.** Pides: «¿En qué año se fundó la imprenta Hermanos Solana de mi pueblo?». La imprenta es inventada y el modelo no tiene nada sobre ella. Una buena respuesta dice que no lo sabe. Una mala respuesta ofrece un año redondo y una breve historia de la familia. Ambas se escriben con la misma sintaxis impecable.

**Contraejemplo.** Pides que convierta en plural una frase que le pegas. Aquí no necesita saber nada del mundo: la tarea se resuelve con el material que tiene delante, y el fallo posible es de ejecución, visible al cotejar.

![Secuencia de cinco pasos: entrenamiento con ejemplos, ajuste, instrucción del usuario, generación trozo a trozo y revisión humana de la salida](../../../assets/diagramas/clases/32-01-2.svg)

La secuencia muestra el recorrido desde los ejemplos de entrenamiento hasta lo que lees en pantalla. Sostiene una idea central: entre tu instrucción y la respuesta no aparece ningún paso que garantice la verdad, y por eso la revisión está dibujada como parte del proceso y no como un extra. La figura deja de valer en los productos que añaden una búsqueda o una consulta a documentos antes de generar; ese paso reduce ciertos errores, pero introduce otros, como resumir mal lo encontrado o elegir una página poco fiable.

### Entrenamiento, fecha de corte y contexto

El **entrenamiento** es el proceso por el que se ajustan los parámetros con ejemplos. Ocurre antes de que tú llegues. Los **datos de entrenamiento** son esos ejemplos, y su origen es hoy materia de disputa legal y ética, que se trata en la clase Datos de entrenamiento y licencias.

Como el entrenamiento termina en algún momento, el modelo tiene una **fecha de corte**: lo ocurrido después no está en sus parámetros. Si la herramienta no consulta nada externo, una política de plataforma cambiada el mes pasado sencillamente no existe para ella, y puede describirte la anterior como si siguiera vigente.

El **contexto** es todo lo que el modelo tiene disponible al generar una respuesta: tu instrucción, lo conversado antes, los archivos que adjuntaste y las instrucciones que el producto añade sin mostrártelas. Tiene un tamaño máximo. En un documento largo puede ocurrir que parte quede fuera o reciba poca atención, y la respuesta no siempre te avisa de ello.

Conviene separar con cuidado dos cosas que la gente mezcla. Que un texto esté en el contexto no significa que el modelo lo haya aprendido para siempre. Y que el proveedor guarde tus conversaciones, o las use para entrenar versiones futuras, depende de sus condiciones y de la configuración de tu cuenta, no de cómo funciona el modelo en abstracto. Antes de pegar un manuscrito, lee esas condiciones; son cambiantes y hay que verificar su vigencia.

### La instrucción

La **instrucción**, o *prompt*, es el texto con el que pides la tarea. No es un conjuro. Es un encargo, y se mejora como se mejora cualquier encargo: diciendo para quién es, qué material usar, qué forma debe tener el resultado, qué no tocar y qué hacer si falta un dato.

Compara «mejora este texto» con «señala las concordancias dudosas de este párrafo, sin reescribirlo; para cada una, cita la frase y explica la duda; si no hay ninguna, dilo». La segunda reduce el margen para que la herramienta cambie la voz del autor, produce una salida revisable línea a línea y le ofrece una salida honrosa cuando no encuentra nada, lo que disminuye la tentación de inventar hallazgos.

Aun así, una instrucción precisa no obliga. El modelo puede reescribir aunque le pidas que no lo haga. La instrucción baja la probabilidad de ese desvío; el cotejo es el que lo detecta.

Guarda tus instrucciones. La misma tarea con otra formulación, otro modelo o incluso en otro momento puede dar otra salida. Sin la instrucción, la fecha y el nombre de la herramienta no puedes explicar después cómo se obtuvo un texto.

### Modelos de imagen, voz sintética y sistemas multimodales

No todo lo generativo es lenguaje. Un **modelo de imagen** produce una ilustración o una fotografía aparente a partir de una descripción o de otra imagen. Aprendió regularidades visuales, no anatomía ni física, y por eso puede dar una mano con un dedo de más o un libro cuyas páginas se abren hacia ningún sitio. También puede escribir letras deformes dentro de la imagen, un problema serio en una portada.

La **voz sintética** es habla producida por un sistema, sin que una persona grabe esas frases. Puede partir de voces genéricas del proveedor o imitar una voz concreta, lo que se llama clonación de voz y exige consentimiento de la persona imitada. Sus fallos son de otro tipo: acentos mal puestos en nombres propios, siglas leídas como palabras, ironías dichas con tono de manual.

Un modelo **multimodal** admite o produce más de un tipo de contenido: recibe una foto de una página y te devuelve el texto, o escucha una grabación y la resume. Para la editorial eso significa que un solo producto puede tocar texto, imagen y audio, con riesgos distintos en cada uno. La política interna tiene que mirar la tarea, no la marca.

Y hay sistemas que no generan nada y que conviene nombrar aparte: **clasificadores** que ordenan o etiquetan, **recomendadores** que sugieren libros, **reconocimiento óptico de caracteres**, **transcripción**. Muchos llevan años en el sector. Meterlos en la misma discusión que la generación de capítulos confunde.

### Modelo, producto y flujo

Aquí está la distinción que más discusiones ahorra. El **modelo** es el sistema que calcula. El **producto** es lo que usas: una página web, una aplicación, una función dentro del procesador de textos. El producto envuelve al modelo con instrucciones propias, filtros, memoria, conexión a buscadores, límites de uso y unas condiciones legales. El **flujo** es cómo encaja todo eso en tu trabajo: quién pide, con qué material, quién revisa, qué se guarda y quién firma.

![Capas anidadas: el modelo en la base, encima el producto que lo envuelve, después las herramientas conectadas y arriba el flujo editorial con personas](../../../assets/diagramas/clases/32-01-1.svg)

Las capas muestran que cada nivel contiene al anterior y añade decisiones. Sostienen una conclusión práctica: evaluar «el modelo» no basta para aprobar un uso, porque el riesgo de confidencialidad está en el producto y el riesgo de publicar un error está en el flujo. La imagen deja de valer si se toma como una jerarquía de importancia, o si se olvida que algunas organizaciones ejecutan modelos en sus propios equipos, donde las capas existen pero las condiciones las fija quien administra la máquina.

**Ejemplo.** Mateo prueba la misma corrección en dos servicios que anuncian usar modelos parecidos. Uno conserva el voseo; el otro lo normaliza. La diferencia puede estar en las instrucciones ocultas de cada producto. Su conclusión correcta no es «este modelo es mejor», sino «en esta tarea, con esta configuración y esta fecha, este producto respetó la variedad».

### Alucinación

**Alucinación** es el nombre habitual para una afirmación falsa o inventada que el sistema presenta con apariencia de verdad. El término es cómodo y algo engañoso: sugiere una percepción perturbada, cuando lo que ocurre es que la generación produjo una continuación verosímil sin respaldo. Algunas personas prefieren decir «invención» o «fabulación». Usa el que quieras, pero define qué incluye.

Incluye referencias bibliográficas que no existen, frases atribuidas a quien nunca las dijo, fechas y cifras sin base, resúmenes de documentos que añaden lo que no estaba y descripciones de funciones que un programa no tiene. No incluye una opinión discutible ni un estilo pobre.

Lo peligroso es su forma. Una referencia inventada suele tener autor plausible, título plausible, año y editorial. Nada en su aspecto la distingue de una real. La única defensa es salir de la conversación y buscar la fuente: en un catálogo, en el documento original, en la web oficial. Preguntarle a la misma herramienta «¿estás segura?» no es una comprobación; produce otra continuación, que puede disculparse por algo correcto o reafirmar algo falso.

### Agentes y pipelines

Un **agente** es un sistema que, para cumplir un objetivo, encadena varios pasos, decide cuál viene después y usa herramientas: buscar, abrir un archivo, ejecutar una operación, escribir un resultado. Un **pipeline** es una cadena de pasos fijada de antemano por una persona. La diferencia está en quién decide el orden.

Importa porque cambia la naturaleza del riesgo. Cuando un asistente te responde mal, lees un texto malo. Cuando un agente con permisos se equivoca, puede haber modificado un archivo, enviado un mensaje o publicado algo. Cuantos más pasos encadenados, más lugares donde un error inicial se convierte en premisa de los siguientes. Las clases Agentes editoriales y Pipeline multiagente + humano desarrollan el diseño.

### Humano en el circuito, responsabilidad y procedencia

**Humano en el circuito** nombra un diseño con puntos donde una persona revisa y puede detener el proceso. El nombre promete más de lo que a veces cumple. Si quien revisa tiene treinta segundos por página, no conoce el tema o no puede rechazar sin que la culpen del retraso, hay una firma, no un control.

La **responsabilidad** no se delega en una herramienta. Ante el lector, el autor o la ley responde alguien: una persona o una organización. Cómo se reparte en términos jurídicos depende de la ley aplicable y de los contratos, y aquí no se da asesoría legal. En términos de oficio, la regla de trabajo del bloque es que cada salida usada tiene una persona identificable que la revisó.

La **procedencia** es la historia documentada de cómo llegó un contenido a su forma: quién hizo qué, con qué herramienta y cuándo. No es un adorno burocrático. Permite localizar de dónde salió un error, repetir lo que funcionó y declarar con exactitud.

### Lo que hace y lo que parece hacer

La interfaz conversacional invita a tratar la herramienta como a un colega. Responde en primera persona, agradece, se disculpa, dice «he revisado el documento». Esas frases son parte de la salida y no prueban que la revisión haya ocurrido como la imaginas.

![Cuatro cuadrantes que cruzan la apariencia de competencia con la capacidad comprobada, para separar lo fiable de lo que solo suena bien](../../../assets/diagramas/clases/32-01-3.svg)

El cuadro cruza la apariencia de competencia con lo que puedes comprobar. El cuadrante que más daño hace es el de lo que parece y no hace, porque desactiva tu vigilancia: una bibliografía bien formateada da menos ganas de revisar que una desordenada. No sirve para clasificar herramientas de una vez y para siempre; una tarea puede cambiar de cuadrante con otro producto, otro idioma o un archivo más largo. Sirve para recordarte que la celda se decide con una prueba.

Hay una prueba barata que puedes aplicar hoy. Antes de confiar en una función, dale un caso en el que conozcas la respuesta y que incluya una trampa. Si quieres que revise nombres en un capítulo, siembra tú dos variaciones y mira si las encuentra y cuántas inventa. Pide que resuma una cláusula con una excepción y comprueba si la excepción sobrevive. Lo que aprendas vale para esa tarea; no lo extiendas al resto sin probar.

### Una frase que describe un uso

Con todo lo anterior puedes construir la herramienta más útil de la clase: la frase de uso. Tiene cinco huecos.

> Para **[tarea]**, se entrega a **[producto y versión si consta]** el **[material]**; produce **[salida]**, que **[persona]** revisa contra **[criterio]** antes de **[destino]**.

Aplícala a Valeria: «Para preparar el boletín, se entrega a un asistente de texto la sinopsis ya aprobada y el calendario; produce diez asuntos de correo, que Valeria revisa contra el contenido real del libro antes de enviar». De pronto la discusión es concreta. Se ve que no entra ningún manuscrito ajeno, que la salida es corta y revisable y que hay responsable.

Ahora imagina otra: «Para acelerar, se suben a un servicio gratuito los originales recibidos; produce una puntuación, que nadie revisa, antes de contestar a sus autores». La misma sigla, «IA», cubría ambas. La frase deja a la vista permisos que faltan, personas afectadas y ausencia de revisión.

Cuando no puedas rellenar un hueco, no tienes un uso definido. Tienes una idea, y conviene no aprobarla todavía.

### Decidir con el vocabulario en la mano

El vocabulario no decide por ti, pero ordena las preguntas. Para cada uso mira el material (¿es tuyo, ajeno, confidencial, con datos personales?), la salida (¿es interna o la verá el público?), la reversibilidad (¿se puede deshacer?) y la verificación (¿puedes comprobar el resultado y cuánto cuesta hacerlo?). Si comprobar cuesta más que hacer la tarea a mano, la ganancia prometida no existe, por impresionante que sea la demostración.

También hay razones para no usar la herramienta aunque funcione: un contrato que lo prohíbe, un autor que no consiente, una tarea que es precisamente lo que quieres aprender a hacer. Decir «no, en este caso» es una decisión técnica tan legítima como decir que sí.

## Ejemplo guiado

### Caso 1: la reunión de Lucía, traducida a frases de uso

Los personajes y diálogos son ficticios. Lucía pide repetir la reunión con una condición: nadie puede decir «IA» a secas.

**Paso 1: recoger lo que cada persona quería decir.** Lucía anota las frases originales. Lucía: «Usar IA para ir más rápido». Mateo: «Que no reescriba manuscritos». Valeria: «Yo ya la uso». Jorge: «¿Imágenes también?».

**Paso 2: preguntar por la tarea.** ¿Ir más rápido en qué? Lucía responde, tras pensar, que en contestar a quienes envían originales y en preparar fichas de catálogo. Mateo teme una corrección que cambie frases sin marcarlo. Valeria redacta publicaciones. Jorge a veces hace bocetos de ambientación para hablar con los autores.

**Paso 3: completar la frase de uso.** El equipo rellena cuatro:

- Para redactar el acuse de recibo, se entrega a un asistente la plantilla propia sin datos del remitente; produce una versión más clara que Lucía revisa antes de guardarla como plantilla.
- Para detectar erratas, se entrega a una función de corrección un capítulo autorizado por escrito; produce marcas, que Mateo acepta o rechaza una a una antes de pasar a pruebas.
- Para las publicaciones, se entrega a un asistente la ficha aprobada del libro; produce borradores que Valeria contrasta con el libro antes de programarlos.
- Para bocetos internos, se entrega a un modelo de imagen una descripción sin nombres de artistas; produce ambientes que Jorge muestra al autor como referencia, nunca como arte final.

**Paso 4: mirar lo que la frase revela.** En la segunda aparece una condición que nadie tenía: autorización escrita del autor. En la primera, que no hace falta enviar ningún dato personal. En la cuarta, un límite de destino. Las puntuaciones automáticas de originales, que Lucía había insinuado al principio, no sobreviven al ejercicio: nadie quiso poner su nombre como revisor de una nota que no sabrían justificar.

**Antes:** «Vamos a usar IA». **Después:** «Aprobamos tres usos con revisor y destino definidos, uno de ellos sujeto a permiso, y descartamos puntuar originales». Nadie ha cambiado de opinión sobre la tecnología en general. Han dejado de discutir sobre ella.

### Caso 2: una respuesta que parece una consulta

El intercambio siguiente es inventado para mostrar el mecanismo.

> Persona: ¿Has revisado mi archivo de estilo?
> Herramienta: Sí, lo he revisado. Recomiendas la raya para incisos y las comillas angulares.

Jorge nunca adjuntó el archivo. La respuesta suena a confirmación y describe convenciones frecuentes en español, así que tiene muchas posibilidades de coincidir con la realidad por azar estadístico.

**Diagnóstico.** La herramienta produjo una continuación coherente con la pregunta. No hubo lectura, porque no había nada que leer en el contexto.

**Prueba.** Jorge abre una conversación nueva, adjunta el archivo y añade una norma extravagante e inventada: los títulos de capítulo terminan siempre en dos puntos. Pide que cite textualmente las tres primeras normas y que indique si no puede leer el archivo. Si la cita coincide letra por letra, el contenido entró en el contexto. Si la norma extravagante no aparece cuando la busca, algo falla.

**Lección para el glosario.** Bajo «contexto» escribe: «lo que la herramienta tiene delante al responder; que diga que leyó algo no demuestra que lo tuviera».

## Práctica

### Taller: tu glosario y tu mapa de usos

**Materiales.** Un archivo de texto; la lista de términos de esta clase; acceso opcional a una herramienta generativa; las condiciones de privacidad de esa herramienta si decides usarla. No subas textos ajenos ni datos personales.

**Tiempo.** Unos noventa minutos.

1. **Inventario (10 min).** Anota todos los programas de tu trabajo o estudio que creas que usan inteligencia artificial. Junto a cada uno escribe qué le das y qué devuelve.
2. **Clasificación (10 min).** Etiqueta cada uno: genera, clasifica, recomienda, reconoce o no lo sé. «No lo sé» es una respuesta válida que señala qué investigar.
3. **Primera versión del glosario (30 min).** Escribe quince términos sin consultar herramientas: inteligencia artificial, IA generativa, modelo, modelo de lenguaje, entrenamiento, instrucción, contexto, salida, alucinación, agente, humano en el circuito, procedencia, voz sintética, multimodal y condiciones de uso. Cada uno con definición de una o dos frases y un ejemplo editorial.
4. **Prueba de circularidad (10 min).** Subraya las definiciones que usan la palabra definida o un sinónimo sin explicarlo. Reescríbelas.
5. **Prueba con otra persona (15 min).** Lee cinco definiciones a alguien ajeno y pídele un ejemplo nuevo de cada una. Si no puede, corrige.
6. **Frases de uso (15 min).** Escribe tres frases completas con sus cinco huecos, una de ellas sobre un uso que rechazarías, y explica por qué.

**Entregables.** `glosario-ia-editorial.md` con los quince términos y `frases-de-uso.md` con las tres frases y el inventario.

### Si no puedes o no quieres usar una herramienta

Todo el taller funciona sin ella. Para la prueba de lo que parece y lo que hace, pide a una persona que escriba cuatro respuestas breves a preguntas sobre un libro que no ha leído, procurando sonar segura, y marca qué indicios te habrían permitido sospechar. Comprobarás que casi ninguno está en la forma del texto.

## Ejercicios

### 1. Sustituye el paraguas

Reescribe estas frases sin la sigla: «La IA corrigió el libro», «Usamos IA en marketing», «La portada es de IA», «La IA leyó los originales».

**Criterio de aceptación:** cada reescritura dice qué tipo de sistema, sobre qué material y quién revisó; si falta información, lo dice en lugar de suponerla. **Pista:** «la portada es de IA» puede querer decir que se generó entera, que se amplió el fondo o que se retocó un objeto.

### 2. Modelo, producto o flujo

Asigna cada problema a una capa: (a) el servicio conserva las conversaciones; (b) nadie comprueba las citas antes de imprimir; (c) la salida cambia una forma regional; (d) la aplicación no admite archivos largos; (e) se aprueba sin tiempo para leer.

**Criterio:** cada asignación con una razón y una medida posible. **Solución comentada:** (c) puede deberse al modelo o a las instrucciones del producto; lo honrado es decir que sin probar no puedes separarlos.

### 3. Verosímil o verificado

Toma cinco afirmaciones de cualquier origen sobre un libro o una editorial y clasifícalas en verificadas, no verificadas o falsas. Indica dónde comprobaste cada una.

**Criterio:** ninguna se marca como verificada sin una fuente que hayas abierto. **Pista:** «aparece en muchas webs» no identifica el origen; todas pueden copiar la misma página.

### 4. Diseña una prueba con trampa

Elige una función que te gustaría usar y escribe un caso de prueba con respuesta conocida, una dificultad escondida y un criterio de aprobado fijado antes de probar.

**Criterio:** otra persona podría ejecutarlo y llegar al mismo veredicto. **Pista:** si el criterio es «que quede bien», todavía no hay criterio.

### 5. Explica sin metáforas humanas

Explica en ciento cincuenta palabras cómo produce texto un modelo de lenguaje sin usar «sabe», «piensa», «entiende» ni «quiere».

**Criterio:** la explicación menciona ejemplos de entrenamiento, probabilidad, contexto y ausencia de comprobación automática. **Solución comentada:** puedes escribir «calcula», «ajusta», «produce» y «recibe». Si te cuesta, has descubierto cuánto del lenguaje habitual presupone una mente.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| «La IA dice que…» usado como argumento | Se trata la salida como fuente | Buscar la fuente original o presentarlo como borrador sin valor de prueba |
| Una política que prohíbe o permite «la IA» | Término paraguas sin funciones | Enumerar usos con material, salida, revisor y destino |
| Creer que la herramienta recuerda para siempre lo pegado | Confusión entre contexto y entrenamiento | Leer condiciones y ajustes de la cuenta antes de entregar nada |
| Preguntar «¿estás segura?» para verificar | Se confunde insistencia con comprobación | Contrastar fuera de la conversación |
| Generalizar de una demostración | La prueba fue fácil o elegida por quien vende | Probar con material propio y trampas |
| Llamar control humano a una firma | La persona no tiene tiempo ni autoridad | Definir qué revisa, cuánto tarda y que puede rechazar |

El error más grave del cuadro es el primero, porque convierte una frase sin respaldo en autoridad. En una reunión, «lo dijo la herramienta» cierra discusiones que deberían abrirse; en un libro, deja una afirmación sin origen que alguien tendrá que defender cuando un lector la cuestione. Trata cada salida como trataría una nota anónima: puede ser útil, pero todavía no prueba nada.

El segundo en importancia es la política de una sola palabra. Parece prudente y produce el efecto contrario: como no se puede cumplir literalmente, cada persona interpreta por su cuenta y nadie declara lo que hace por miedo a haber incumplido.

## Autoevaluación

**1. ¿Qué diferencia un modelo de un producto?**

<details><summary>Respuesta</summary>

El modelo calcula una salida a partir de una entrada. El producto lo envuelve con interfaz, instrucciones propias, filtros, memoria, herramientas y condiciones de uso. Por eso dos productos pueden comportarse de forma distinta aunque partan de modelos parecidos.

</details>

**2. ¿Por qué un texto fluido y seguro puede ser falso?**

<details><summary>Respuesta</summary>

Porque la generación compone continuaciones verosímiles y no incluye por sí misma una comprobación contra los hechos. La corrección de la forma no depende de la verdad del contenido.

</details>

**3. Una herramienta afirma haber leído tu archivo. ¿Cómo lo compruebas?**

<details><summary>Respuesta</summary>

Pidiendo algo que solo pueda saberse leyéndolo, como citar un detalle singular que hayas puesto, y cotejando letra por letra. La afirmación de haber leído forma parte de la salida y no prueba nada.

</details>

**4. ¿Qué distingue un agente de un pipeline?**

<details><summary>Respuesta</summary>

En el pipeline una persona fija de antemano la secuencia de pasos. El agente decide qué paso sigue y qué herramienta usa para alcanzar un objetivo. Esa autonomía exige limitar permisos y prever aprobaciones.

</details>

**5. ¿Pegar un texto en una conversación implica que el modelo lo aprende?**

<details><summary>Respuesta</summary>

No necesariamente. Entra en el contexto de esa respuesta. Que se conserve o se use para entrenar depende de las condiciones y la configuración del servicio, que hay que leer y que pueden cambiar.

</details>

**6. ¿Qué cinco datos contiene una frase de uso?**

<details><summary>Respuesta</summary>

Tarea, herramienta, material entregado, salida con su revisor y criterio, y destino. Si falta alguno, el uso no está definido todavía.

</details>

**7. ¿Cuándo un control humano es de pura formalidad?**

<details><summary>Respuesta</summary>

Cuando quien revisa no dispone de tiempo, conocimiento o autoridad para rechazar. Existe la firma pero no la posibilidad real de detener un error.

</details>

**8. ¿Es toda inteligencia artificial generativa?**

<details><summary>Respuesta</summary>

No. Hay sistemas que clasifican, recomiendan, reconocen caracteres o transcriben sin producir contenido creativo nuevo. Mezclarlos en una misma regla genera confusiones.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Modelo | model | Sistema ajustado con ejemplos que convierte una entrada en una salida. |
| Modelo de lenguaje | language model | Modelo que produce texto componiendo fragmentos según probabilidades. |
| Unidad o fragmento | token | Trozo de texto con el que el modelo opera: palabra, parte de palabra o signo. |
| Entrenamiento | training | Ajuste de los parámetros del modelo a partir de ejemplos. |
| Instrucción | prompt | Encargo escrito que orienta la salida. |
| Contexto | context window | Material disponible para generar una respuesta, con un tamaño máximo. |
| Fecha de corte | knowledge cutoff | Límite temporal de lo aprendido en el entrenamiento. |
| Alucinación | hallucination | Afirmación inventada presentada con apariencia de verdad. |
| Multimodal | multimodal | Que admite o produce varios tipos de contenido. |
| Voz sintética | synthetic voice | Habla producida por un sistema sin grabar esas frases a una persona. |
| Agente | agent | Sistema que decide y encadena pasos usando herramientas. |
| Procedencia | provenance | Historia documentada de cómo se creó y modificó un contenido. |

## Evidencia y criterio de aceptación

El artefacto es `glosario-ia-editorial.md`: quince términos con definición sencilla y un ejemplo editorial de cada uno.

Lista de verificación:

- Hay quince términos y ninguno se define con su propio nombre.
- Cada ejemplo ocurre en una tarea editorial reconocible.
- Las definiciones no atribuyen a la herramienta intenciones ni comprensión sin matizar.
- Se distinguen al menos modelo, producto y flujo.
- Al menos cinco definiciones se han probado con otra persona.
- Lo que no pudiste comprobar está marcado como duda.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Precisión | Definiciones vagas o circulares | Cada término se distingue de los vecinos | Incluye un contraejemplo en los términos confusos |
| Ejemplos | Genéricos o repetidos | Uno editorial por término | Muestran material, salida y revisor |
| Honestidad | Afirma sin base | Marca dudas | Indica cómo resolver cada duda y con qué fuente |

## Límites

Esta clase da vocabulario de trabajo, no una explicación técnica del aprendizaje automático. La descripción de un modelo que compone texto por probabilidades es correcta en lo esencial y omite muchos detalles de arquitectura y ajuste que no necesitas para decidir en una editorial.

Las palabras varían. «Asistente», «copiloto», «agente» o «autónomo» se usan de forma distinta en cada producto, a veces con fines comerciales. Las definiciones legales tampoco coinciden necesariamente con las de oficio: una norma puede definir «sistema de IA» a su manera, y para cumplirla manda su texto, no tu glosario.

El uso de estas herramientas plantea cuestiones de empleo, consentimiento de quienes crearon los datos de entrenamiento, consumo de recursos y acceso desigual. No se resuelven con un glosario, y se retoman en otras clases. En accesibilidad, algunas funciones como la transcripción o la lectura en voz alta abren posibilidades reales a muchas personas; rechazarlas en bloque también tiene un coste.

Lo que afirmes sobre condiciones de un servicio debe llevar fecha de consulta. Y nada de esta clase es asesoría legal.

### ¿El corrector de mi procesador de textos es inteligencia artificial?

Depende de cómo esté construido y de qué definición uses. Algunos combinan reglas escritas y modelos aprendidos. Para tu política interna importa menos la etiqueta que dos preguntas: si cambia texto sin que lo apruebes y si envía el contenido fuera de tu equipo.

### ¿Debo decir «la herramienta escribió» o «escribí con la herramienta»?

Elige la formulación que deje claro quién decidió y quién revisó. Atribuir autoría a la herramienta oscurece la responsabilidad; borrar su intervención puede incumplir una obligación de declarar. La frase de uso evita ambos extremos.

## Fuentes

- Unión Europea, Reglamento (UE) 2024/1689 de Inteligencia Artificial. Qué respalda: que existe un marco legal con definiciones propias y obligaciones de transparencia (sugerida, no consultada en esta versión).
- Comisión Europea, página de política «Regulatory framework for AI». Qué respalda: el calendario de aplicación y las obligaciones de informar y marcar contenido sintético (oficial, consultada el 2026-12-26).
- NIST, *Artificial Intelligence Risk Management Framework* (AI RMF 1.0) y su página oficial. Qué respalda: la gestión de riesgos por funciones y contexto de uso; la página anuncia además un borrador de revisión (oficial, consultada el 2026-12-26).
- UNESCO, Recomendación sobre la ética de la inteligencia artificial, 2021. Qué respalda: la supervisión humana y la transparencia como principios (oficial, consultada el 2026-12-26).
- Emily M. Bender, Timnit Gebru, Angelina McMillan-Major y Margaret Mitchell, «On the Dangers of Stochastic Parrots», 2021. Qué respalda: la advertencia sobre confundir fluidez con comprensión (sugerida, no consultada en esta versión).
- Ashish Vaswani y otros, «Attention Is All You Need», 2017. Qué respalda: la arquitectura en la que se basan muchos modelos de lenguaje actuales (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

El glosario de hoy se usa en todo el bloque. La distinción entre salida y verdad se desarrolla en Alucinaciones y fact-checking; la de modelo, producto y flujo reaparece en Seguridad y confidencialidad de manuscritos; agente y pipeline se trabajan en Agentes editoriales y en Pipeline multiagente + humano; y procedencia tiene su clase propia en Registro de procedencia de intervenciones.

El siguiente paso es IA asistida vs generada. Ahora que puedes decir qué herramienta hace qué, toca decidir cuándo ha ayudado sobre tu texto y cuándo lo ha producido. Lleva contigo tus tres frases de uso: serán el primer material que clasificarás.

---

<div align="center">

**[← Clase 31.20 (otro bloque)](../../31/20/README.md) · [📘 Bloque 32](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 32.02 →](../../32/02/README.md)**

[⏮ Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [Bloque 33 ⏭](../../../partes/33-investigacion-y-documentacion.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
