<div align="center">

# 📗 Clase 32.21 — Datos de entrenamiento y licencias

**Bloque 32 · IA aplicada al ecosistema editorial · clase 21 de 26**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 32.20](../../32/20/README.md) · [📘 Bloque 32](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 32.22 →](../../32/22/README.md)**

[⏮ Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [Bloque 33 ⏭](../../../partes/33-investigacion-y-documentacion.md)

</div>

---

**Roles que más usan esta parte:** [Especialista en IA editorial](../../../roles/especialista-ia-editorial.md)

## Antes de empezar

En Sesgos y representación en modelos viste que lo que un modelo repite tiene relación con los textos de los que aprendió. En Copyright, procedencia y privacidad aprendiste a separar derecho de autor, datos personales y confidencialidad. Ahora juntas las dos cosas y miras el otro lado del mostrador: no qué haces tú con la herramienta, sino qué se hace con las obras para construirla, incluidas quizá las tuyas.

Antes de empezar, dos advertencias. Esta materia está en disputa en tribunales y parlamentos de varios países, y cambia mientras la estudias. Y nada de lo que sigue es asesoría legal: lo que puedas hacer depende de la ley aplicable, de tus contratos y del caso.

El caso conductor es inventado. La editorial de Lucía Ferrer recibe un correo de una empresa que quiere licenciar su fondo de guías prácticas «para mejorar sistemas de inteligencia artificial», a cambio de un pago único. Inés Campos, autora de dos de esas guías, se entera y escribe: «¿Van a entrenar una máquina con mis libros?». Lucía no sabe contestar a ninguno de los dos, porque el contrato con Inés, firmado hace años, no dice nada de esto.

Vas a producir un archivo llamado `clausula-ia.md`: una cláusula modelo sobre inteligencia artificial para contratos de autoría, con notas que expliquen cada decisión y señalen lo que debe revisar un profesional. La cláusula no es para copiar y firmar. Es para pensar con precisión y llegar a la asesoría con las preguntas hechas.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Describir el camino por el que una obra puede llegar a un modelo y distinguir entrenar, ajustar y consultar.
2. Reconocer las preguntas jurídicas abiertas sin presentarlas como resueltas.
3. Explicar qué es una reserva de derechos para minería de textos y datos en la Unión Europea y qué no garantiza.
4. Leer una propuesta de licencia identificando obra, uso, duración, exclusividad, pago y control.
5. Redactar una cláusula que separe permisos distintos y prevea la consulta a las personas autoras.
6. Aplicar medidas técnicas y contractuales sobre tu catálogo conociendo sus límites.

## Por qué importa

Un catálogo es texto revisado, estructurado y fiable: justo lo que quien construye modelos puede querer. Eso lo convierte a la vez en un posible ingreso y en un posible perjuicio. Una guía que un sistema resume a quien la iba a comprar puede perder lectores; una autora cuya manera de explicar se imita puede sentir que le han quitado algo que ningún contrato nombraba.

También está el silencio. Si no decides nada, otros deciden por ti: tus muestras están en la web, tus libros circulan en copias, tus contratos callan. No actuar es una posición, y normalmente no la mejor informada.

Y está la confianza. Una editorial que licencia obras sin decírselo a quienes las escribieron puede tener, según su contrato, razón jurídica o no; en ambos casos habrá dañado una relación de la que vive.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Entrenamiento | El modelo ajusta parámetros con ejemplos | Difícil de revertir una vez hecho |
| Ajuste | Entrenamiento adicional con un conjunto concreto | Cada obra pesa más |
| Consulta de documentos | El sistema busca en una colección al responder | Permite citar, medir y retirar |
| Excepciones legales | Algunas leyes permiten ciertos usos sin permiso | Su alcance varía y se discute |
| Reserva de derechos | Declaración de que no se autoriza un uso | Debe expresarse de forma adecuada |
| Licencia | Contrato que autoriza un uso concreto | Lo no escrito genera conflicto |

## La idea, paso a paso

### Qué significa «entrenar»

Un modelo es, simplificando, una función con una cantidad enorme de números ajustables, llamados parámetros. **Entrenar** consiste en mostrarle ejemplos y ajustar esos números para que prediga mejor. En un modelo de lenguaje, predecir qué viene después en millones de textos.

El modelo resultante no es una biblioteca con los libros en estantes. No suele poder devolver cualquier obra que vio. Pero tampoco es cierto que no guarde nada: los modelos pueden reproducir fragmentos de sus datos, sobre todo los muy repetidos. Las dos simplificaciones, «copia todo» y «no copia nada», sirven para discutir y no para decidir.

![Secuencia de seis pasos por los que un texto puede llegar a influir en un modelo: acceso, copia, preparación, entrenamiento o ajuste, consulta posterior y salida](../../../assets/diagramas/clases/32-21-1.svg)

La figura recorre el camino de una obra. Sostiene que antes de cualquier aprendizaje hay actos de acceso y de copia, y que cada paso plantea preguntas propias: cómo se obtuvo el texto, qué se copió, cuánto se conserva, qué sale al final. Un permiso o una infracción pueden estar en un paso y no en otro. El esquema no vale para todos los sistemas: algunos no entrenan con la obra y solo la consultan, y otros combinan ambas cosas.

### Entrenar, ajustar y consultar

Se usan las tres palabras como sinónimos y no lo son.

El **entrenamiento** de un modelo general usa colecciones muy grandes. Cada obra aporta una parte minúscula, y quitarla después, una vez entrenado el modelo, no es como borrar un archivo: hacerlo de forma comprobable es técnicamente difícil.

El **ajuste** (en inglés, fine-tuning) continúa el entrenamiento con un conjunto específico. Si el conjunto son las guías de una colección, el resultado puede imitar su estructura y su voz. Cada obra pesa mucho más.

La **consulta al responder**, a menudo llamada recuperación aumentada, no modifica el modelo: el sistema busca pasajes en una colección, los entrega al modelo junto con la pregunta y este redacta. La obra está en un almacén separado, se puede saber qué pasaje se usó y se puede retirar. Parece más inocuo, y a la vez puede ser lo que más directamente sustituya la compra del libro, porque responde con su contenido.

![Comparación entre entrenar un modelo general, ajustar uno propio o de un tercero y consultar la obra para responder preguntas](../../../assets/diagramas/clases/32-21-2.svg)

La comparación muestra que cada uso tiene distinto riesgo, distinta posibilidad de control y distinta manera de medir. Sostiene que un permiso redactado como «usar la obra en inteligencia artificial» mete en una bolsa cosas que una autora podría querer separar. No vale como ranking de gravedad: depende de la obra y del servicio.

### De dónde salen los datos

Las colecciones pueden formarse con páginas públicas de la web, obras en dominio público, contenido con licencia abierta, material comprado o licenciado, datos que aportan los usuarios de un servicio y, en algunos casos denunciados ante tribunales, copias no autorizadas.

Dos confusiones conviene evitar. **Público no es libre**: que una página se pueda leer no significa que se pueda hacer cualquier cosa con ella. Y **licencia abierta no es ausencia de condiciones**: las licencias Creative Commons, por ejemplo, pueden exigir atribución o compartir igual, y cómo se aplican esas condiciones al entrenamiento es una de las cuestiones discutidas.

Quien usa un modelo rara vez sabe con detalle con qué se entrenó. Puedes preguntar al proveedor, leer su documentación y anotar lo que no contesta.

### Qué preguntar sobre los datos de una herramienta que usas

No podrás auditar un entrenamiento desde fuera. Sí puedes hacer preguntas y anotar las respuestas, también las que no llegan. ¿Qué tipos de fuentes se usaron? ¿Hay un resumen público del contenido de entrenamiento? ¿Cómo se respetan las reservas de derechos? ¿Ofrece el proveedor alguna garantía o defensa ante reclamaciones por las salidas, y con qué condiciones? ¿Permite excluir tus contenidos, y desde cuándo surte efecto?

Las respuestas sirven para decidir. Un proveedor que documenta sus fuentes y sus compromisos te da algo que poner en un expediente; uno que responde con frases generales te obliga a asumir más incertidumbre. Ninguno de los dos te libra de revisar lo que publicas. Y desconfía de las etiquetas comerciales como «entrenado de forma ética» o «libre de derechos»: pide qué significan exactamente y dónde está escrito el compromiso que las respalda.

Si la editorial tiene una postura sobre qué herramientas acepta según sus datos, escríbela junto a la política de uso y revísala. Será más útil que discutirlo de nuevo en cada proyecto, y permitirá explicar a una autora por qué se usa una y no otra.

### La pregunta jurídica sigue abierta

¿Se puede entrenar con obras protegidas sin permiso? No hay una respuesta única.

En **Estados Unidos**, el debate gira en torno al uso legítimo (fair use), una doctrina que se decide caso por caso ponderando varios factores, entre ellos el propósito del uso y su efecto en el mercado de la obra. La Oficina de Derechos de Autor publicó en mayo de 2025 una versión previa a la publicación de la tercera parte de su informe, dedicada al entrenamiento; anunció que habría una versión definitiva sin cambios de fondo previstos. Es un análisis de una oficina, no una sentencia. Hay litigios en curso y resoluciones de tribunales que no conviene resumir de memoria: si tu decisión depende de ellas, pide el estado actual a quien te asesore.

En la **Unión Europea**, la Directiva (UE) 2019/790 introdujo excepciones para la **minería de textos y datos**, es decir, el análisis automático de textos para obtener información. Una beneficia a organismos de investigación y del patrimonio cultural. Otra, más general, permite la minería sobre obras a las que se accede legítimamente, salvo que los titulares se hayan **reservado** ese uso de forma adecuada; para contenidos en línea, la directiva menciona medios de lectura mecánica. El Reglamento de Inteligencia Artificial pide además a quienes proveen modelos de propósito general una política para cumplir el derecho de autor europeo, que incluya identificar y respetar esas reservas, y un resumen público suficientemente detallado del contenido usado para entrenar.

En **otros países** las reglas son distintas: algunos tienen excepciones amplias para análisis informático, otros ninguna específica. No extrapoles.

### La reserva de derechos

Reservar es declarar que no autorizas un uso que la ley permitiría si callas. Tiene sentido donde la ley da efecto a esa declaración, como en la excepción general europea de minería de datos.

En la práctica se usan varios medios: indicaciones en el sitio web para rastreadores automáticos, metadatos, avisos en las condiciones de uso y menciones en la página de créditos. No todos tienen la misma fuerza ni los reconoce todo el mundo, y los estándares técnicos están en evolución. El archivo `robots.txt`, por ejemplo, indica a los programas que recorren un sitio qué no deben visitar; es una petición que los rastreadores respetuosos siguen, no una barrera. Tampoco distingue siempre entre indexar para buscadores y recoger para entrenar, salvo que el rastreador se identifique de forma separada.

Una reserva mira hacia delante. No retira lo ya recogido ni impide las copias que circulan por otros sitios. Y puede tener costes: bloquear rastreadores puede afectar a la visibilidad. Decide con esa información y revisa cada cierto tiempo.

### Qué tiene que decir una licencia

Cuando alguien ofrece pagar, la propuesta se lee buscando respuestas concretas.

**Qué obras** y en qué versión, incluyendo si entran imágenes, traducciones o textos de terceros. **Qué usos**: entrenar un modelo general, ajustar uno concreto, consultar al responder, evaluar, crear datos derivados. **Quién** puede usarlo: la empresa, sus filiales, sus clientes. **Cuánto tiempo** y qué pasa al terminar, sabiendo que un modelo entrenado puede seguir existiendo. **Exclusividad.** **Pago**: único, periódico, por uso, y cómo se comprueba. **Salidas**: si se permite reproducir fragmentos, cuánto, con atribución y enlace. **Imitación**: si se prohíbe generar obras en la voz de la autora o con sus personajes. **Información y auditoría**: qué te dirán y cómo puedes verificarlo. **Seguridad**: cómo se guardan los archivos. **Responsabilidad**: quién responde de reclamaciones y qué garantías te piden.

La frase «para mejorar sistemas de inteligencia artificial» no contesta casi ninguna. Antes de hablar de dinero, pide que las conteste.

Cuidado con las garantías. Si firmas que tienes todos los derechos sobre cada obra y cada imagen, respondes si no es así.

### Fragmentos, imitación y atribución

Tres cláusulas merecen un momento aparte porque se redactan a menudo en una línea y deciden mucho. La de **fragmentos** dice cuánto de la obra puede aparecer literalmente en una salida; para ser útil fija una extensión, si se cuenta por respuesta o por usuario y cómo se comprueba. La de **imitación** prohíbe o permite pedir textos en la manera de la autora, con sus personajes o su universo; conviene nombrar esas cosas, porque «estilo» a secas es difícil de proteger y de definir. La de **atribución** dice si se menciona la obra cuando se usa y con qué enlace, y también que no se atribuirá a la autora lo que ella no escribió.

Pide que cada una se pueda verificar: un informe periódico, la posibilidad de hacer consultas de prueba y un canal para denunciar incumplimientos con plazo de respuesta. Una condición que nadie puede comprobar es una declaración de buenas intenciones.

### Cuánto vale y cómo se cobra

No hay una tarifa que puedas dar por buena. Lo que sí puedes hacer es entender qué está en juego en cada forma de pago. Un **pago único** es sencillo y cierra la cuestión: si el uso resulta mucho mayor de lo previsto, no verás más. Un **pago periódico** mientras dure la licencia permite renegociar. Un **pago por uso**, por ejemplo por cada consulta que emplee la obra, puede ser más justo y exige que alguien lo mida y que puedas comprobarlo. Un **reparto de ingresos** depende de cómo se definan esos ingresos, y una definición estrecha lo vacía.

Para juzgar una cifra, compárala con lo que la obra genera y puede dejar de generar. Si una guía sigue vendiéndose y el uso propuesto responde por ella, el coste posible no es cero. Calcula además el trabajo que la licencia te cuesta: preparar archivos, verificar titulares, informar y liquidar a las autoras. Una oferta que no cubre eso es una pérdida aunque parezca dinero encontrado.

En algunos países, entidades de gestión colectiva u organizaciones profesionales estudian o ofrecen licencias conjuntas. Pueden reducir el coste de negociar y dar más fuerza a quien tiene poco catálogo, a cambio de aceptar condiciones comunes. Averigua qué existe donde estás y en qué términos, sin suponer que una entidad que te representa para un uso lo hace para este.

### Cuando la herramienta es tuya

Una editorial puede querer crear su propio asistente: que sus lectores pregunten a la colección de guías. Entonces es ella quien copia, almacena y genera, y las mismas preguntas se vuelven contra sí misma.

¿Lo permite cada contrato? Vender un libro y ofrecer un servicio que responde con su contenido son explotaciones distintas. ¿Qué proveedor procesa las obras y qué hace con ellas? ¿Cuánto de cada libro puede salir en una respuesta? ¿Qué pasa si el asistente atribuye a la autora algo que no escribió, o mezcla el consejo de dos guías y produce uno peligroso? ¿Cómo se retira un título cuando vence su contrato?

La recuperación de documentos permite enseñar de qué pasaje salió cada respuesta, y eso debería ser un requisito. Aun así, el texto que rodea la cita lo redacta un modelo y puede tergiversarlo. Un proyecto así es un producto nuevo, con su mantenimiento, sus reclamaciones y su política de datos sobre lo que preguntan los lectores. Merece una decisión editorial, no una demostración que se queda encendida.

### ¿Tienes derecho a licenciar?

Una editorial solo puede autorizar lo que le han cedido. Los contratos antiguos no mencionan estos usos, y que un derecho no se nombre no significa que la editorial lo tenga; en muchos ordenamientos la cesión se interpreta de forma restrictiva. Las imágenes, traducciones y colaboraciones pueden tener titulares distintos con contratos distintos.

![Cuatro cuadrantes que cruzan si la editorial tiene los derechos para licenciar y si las personas autoras están de acuerdo](../../../assets/diagramas/clases/32-21-3.svg)

La matriz cruza el poder jurídico con el acuerdo de las personas. Sostiene que tener los derechos no obliga a usarlos y que el acuerdo de palabra no sustituye a la cesión escrita. Deja de ser suficiente en catálogos con muchos titulares por obra: cada cuadrante se aplica a cada titular, y basta uno sin derechos para que esa parte quede fuera.

### Redactar la cláusula

Una cláusula útil separa permisos y empieza por las definiciones: qué entiende por sistema de inteligencia artificial, entrenamiento, ajuste, consulta, contenido generado. Sigue por lo que **no** está autorizado salvo acuerdo expreso. Luego lo que sí se permite para trabajar, como correctores y comprobaciones internas en herramientas que no conserven ni entrenen. Después el procedimiento para proponer una licencia: información a la autora, plazo para responder y qué pasa si no responde, con preferencia por que el silencio no sea un sí. Reparto de ingresos. Obligaciones de la propia autora al entregar: qué declara sobre herramientas usadas. Y revisión periódica, porque lo que hoy se nombra mañana puede llamarse de otra forma.

Redacta en lenguaje claro. Una cláusula que la autora no entiende producirá el mismo correo de Inés, años después.

### La posición de quien escribe

Para una autora, las preguntas son parecidas vistas desde el otro lado. ¿Qué dice mi contrato? ¿Puedo negarme? ¿Me pagan y cómo sé cuánto? ¿Podrán generar textos que parezcan míos? ¿Qué pasa si cambian de dueño? Las organizaciones de autores y traductores de varios países publican posiciones y modelos de cláusulas; consultarlas ayuda, teniendo presente que defienden intereses, como también hacen las empresas.

Hay desacuerdo legítimo. Unas personas ven en las licencias una forma de cobrar por un uso que de otro modo ocurriría sin pagar. Otras, que aceptar financia sistemas que competirán con su trabajo. No es una duda que se resuelva con un dato.

### Lo que la autora declara al entregar

La cláusula mira también en la otra dirección. Los datos de entrenamiento importan a quien escribe cuando usa herramientas para producir lo que luego cede: si un fragmento generado reproduce algo ajeno, el problema llega a la editorial dentro del original.

Pide una declaración concreta y proporcionada. Qué herramientas generativas se usaron, en qué partes y para qué; qué se hizo después; y qué material de terceros se introdujo en ellas. No pidas una garantía de que ningún modelo se entrenó con obras sin permiso: nadie que use un servicio puede saberlo, y una garantía imposible solo traslada el riesgo a la parte más débil. Sí es razonable pedir que la autora no haya solicitado imitaciones de obras o personas concretas y que avise si detecta un parecido.

Deja claro qué usos de asistencia no hace falta comunicar, como el corrector del procesador de textos, para que la declaración no se vuelva una lista interminable que nadie lee. Y acuerda qué pasa si se descubre después algo no declarado: corrección, retirada del fragmento, revisión conjunta. Una consecuencia desproporcionada empuja a callar.

### Cómo mantener la información al día

Esta es la materia del bloque que envejece más deprisa. Crea una nota de seguimiento con tres columnas: asunto, estado en una fecha y fuente. Incluye las normas que te afectan, los informes oficiales que citas y las condiciones de los proveedores que usas. Cuando leas una noticia, localiza el documento original antes de cambiar nada, y distingue una propuesta de una norma aprobada, una demanda presentada de una sentencia y una sentencia recurrible de una firme. Esas cuatro confusiones explican buena parte de los «ya se decidió» que circulan en las conversaciones del sector.

Incluye en esa nota quién la revisa y con qué frecuencia, y qué hará si algo cambia. Una norma nueva o una sentencia pueden afectar a la cláusula, a la postura sobre reservas, a lo que se dijo a las autoras o a las herramientas aprobadas. Anotar de antemano qué documentos dependen de cada asunto evita actualizar uno y olvidar los otros. Y cuando no sepas interpretar una novedad, no la resumas al equipo como si la entendieras: di que está pendiente de consulta y quién la hará.

Comparte esa nota con quien trata con las autoras, para que no prometa de viva voz algo que la editorial no ha decidido. Una respuesta breve y exacta, como «todavía no hemos licenciado ninguna obra y te preguntaremos antes», vale más que una tranquilidad general.

### Lo que sí puedes hacer hoy

Inventaría tu catálogo con titulares y contratos. Revisa qué textos tienes expuestos en tu web y cómo. Decide una postura provisional sobre reservas y escríbela. Añade la cláusula a los contratos nuevos, tras revisión legal, y ofrece anexos para los antiguos sin presionar. No entregues archivos a nadie antes de firmar. Fecha todo y vuelve a mirarlo.

## Ejemplo guiado

Todo es ficticio, incluida la cláusula, que no ha sido revisada por ningún profesional.

**Antes.** La respuesta que Lucía iba a enviar a la empresa: «Nos interesa. ¿Cuál es la oferta?». Y a Inés: «No te preocupes, es algo técnico».

La primera abre una negociación sin saber qué se vende. La segunda no es cierta: Lucía no sabe todavía qué es.

**Después.** A la empresa: una lista de preguntas sobre obras, usos, duración, salidas, imitación, pago y verificación, y una frase: no se entregarán archivos sin contrato firmado. A Inés: «Hemos recibido una propuesta. No hemos aceptado ni entregado nada. Tu contrato no contempla este uso y no haremos nada con tus libros sin tu acuerdo por escrito. Te contaremos lo que respondan».

Lucía comprueba los contratos: de doce guías, en tres hay cesiones amplias que la empresa podría pretender que bastan y que una asesora debe interpretar; en siete no hay base; dos tienen fotografías de terceros.

Borrador de cláusula en `clausula-ia.md`:

> **Definiciones.** «Uso de entrenamiento»: toda utilización de la obra para entrenar o ajustar un modelo. «Uso de consulta»: su incorporación a un sistema que la recupera para generar respuestas.
>
> **Reserva.** La cesión de este contrato no incluye usos de entrenamiento ni de consulta por terceros. La editorial podrá expresar la reserva de derechos por los medios que la ley reconozca.
>
> **Herramientas de trabajo.** La editorial podrá usar herramientas automáticas para revisar la obra solo si no conservan el texto más allá de lo necesario ni lo usan para entrenar.
>
> **Licencias futuras.** Requerirán acuerdo escrito y específico, que indique uso, licenciataria, duración, condiciones sobre fragmentos e imitación, y reparto de ingresos. La falta de respuesta no se entenderá como consentimiento.

Nota junto a la segunda: confirmar con asesoría qué medios de reserva tienen efecto aquí. Junto a la tercera: verificar que las condiciones de la herramienta lo permiten; si no se puede comprobar, no usarla.

Lucía observa que la cláusula de herramientas prohíbe el servicio gratuito que Valeria usaba. Es una consecuencia real, y prefiere verla ahora.

### Segundo caso: la traducción y la web abierta

Ana Muñoz tradujo para la editorial, en este caso inventado, una guía sobre conservación de alimentos. Su contrato cede la traducción para su publicación en libro. La empresa del correo pide también «las traducciones disponibles».

Lucía no puede incluirla: el contrato de la obra original con su titular extranjero limita los usos, y el de Ana tampoco los contempla. Hacen falta dos acuerdos, y basta que falte uno. Le escribe a Ana lo mismo que a Inés, con la misma promesa de no hacer nada sin su respuesta.

Al revisar la web descubren otra cosa. Para promocionar la guía publicaron hace tiempo tres capítulos completos. Están abiertos a cualquiera y a cualquier rastreador. No pueden saber si alguien los recogió. Deciden sustituirlos por extractos breves, añadir en las condiciones del sitio su postura sobre minería de datos y configurar las indicaciones para los rastreadores que declaran recoger contenido para entrenamiento, sabiendo que la lista cambia y que no todos la respetan. Anotan que la medida protege, como mucho, desde hoy.

El caso deja una lección de orden: antes de discutir licencias futuras, mira qué has puesto ya a disposición de todos.

## Práctica

**Materiales.** Un contrato de edición propio o un modelo publicado por una organización profesional, una propuesta real o la del caso, y acceso a un sitio web que administres, si lo tienes.

**Paso 1 (20 minutos).** En `inventario-derechos.md`, anota para una obra quién es titular de texto, imágenes y traducción y qué dice cada contrato.

**Paso 2 (20 minutos).** Marca en el contrato qué cesiones podrían alcanzar usos de IA y qué no se menciona.

**Paso 3 (20 minutos).** Convierte la propuesta en una tabla con las preguntas de la sección sobre licencias: respondida, no respondida.

**Paso 4 (40 minutos).** Redacta `clausula-ia.md` con definiciones, reserva, herramientas, licencias futuras, ingresos, declaración de la autora y revisión. Una nota por apartado.

**Paso 5 (15 minutos).** Si tienes sitio, revisa su archivo `robots.txt` y sus condiciones; anota qué expresan y qué no. No cambies nada sin decidirlo.

**Paso 6 (15 minutos).** Escribe el mensaje a la autora en menos de doscientas palabras.

**Entregables:** `inventario-derechos.md`, `clausula-ia.md` y el mensaje.

## Ejercicios

**1. Distingue usos.** Clasifica: un asistente que responde citando tu manual; un modelo afinado con tus novelas para escribir «como ellas»; una colección enorme que incluye tu blog.
*Criterio de aceptación:* nombra consulta, ajuste y entrenamiento y dice cuál permite retirar con más facilidad.

**2. Lee la frase.** «Licencia mundial, perpetua e irrevocable para usar los contenidos con fines tecnológicos.»
*Criterio de aceptación:* señala al menos cuatro problemas y propone redacción acotada. *Solución comentada:* no define usos, no termina, no puede revocarse, «fines tecnológicos» incluye casi todo y no habla de pago ni de salidas.

**3. Reserva.** Explica a un colega qué consigue y qué no una indicación para rastreadores.
*Criterio de aceptación:* petición hacia delante, sin efecto sobre copias previas, con dependencia del rastreador y de la ley.

**4. Titulares.** Una guía tiene texto de una autora, fotos de dos personas y mapas de una institución. ¿Qué puedes licenciar?
*Criterio de aceptación:* separa por titular y no presume.

**5. La negativa.** Redacta la respuesta de una autora que no quiere autorizar ajuste y sí consulta con límite de fragmentos.
*Criterio de aceptación:* condiciones verificables. *Pista:* extensión máxima, atribución, enlace, informe y retirada.

**6. Estado de la cuestión.** Escribe un párrafo sobre la legalidad del entrenamiento para tu equipo.
*Criterio de aceptación:* nombra jurisdicciones distintas, dice que está abierto y fecha la información.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| «Es público, se puede usar» | Se confunde acceso con permiso | Revisar licencia y ley |
| «Ya es legal» o «ya es ilegal» | Se generaliza un caso o un país | Decir dónde, cuándo y sobre qué |
| Cláusula que dice solo «IA» | Se mezclan usos distintos | Definir y separar permisos |
| Licenciar sin cesión | Contrato antiguo que calla | Pedir acuerdo específico |
| Se cree que bloquear rastreadores basta | Se toma una petición por una barrera | Combinar medidas y conocer límites |
| La autora se entera por fuera | No hay procedimiento de información | Avisar antes de negociar |

El más costoso es firmar primero y preguntar después: un modelo entrenado no se deshace con una disculpa. El más común es el segundo, porque las noticias llegan como titulares y cada titular suena universal.

## Autoevaluación

**1. ¿En qué se diferencian entrenar y consultar?**

<details><summary>Respuesta</summary>

Entrenar modifica los parámetros del modelo. Consultar busca pasajes en una colección separada al responder, sin modificarlo.

</details>

**2. ¿Los modelos guardan los libros enteros?**

<details><summary>Respuesta</summary>

No funcionan como una biblioteca, pero pueden reproducir fragmentos, sobre todo repetidos. Ninguna de las dos simplificaciones es segura.

</details>

**3. ¿Qué es la reserva de derechos en la Directiva 2019/790?**

<details><summary>Respuesta</summary>

La declaración adecuada del titular que excluye sus obras de la excepción general de minería de textos y datos; en línea, por medios de lectura mecánica.

</details>

**4. ¿Qué pide el Reglamento de IA a proveedores de modelos de propósito general sobre esto?**

<details><summary>Respuesta</summary>

Una política de cumplimiento del derecho de autor europeo que respete las reservas y un resumen público del contenido de entrenamiento.

</details>

**5. ¿Puede una editorial licenciar todo su catálogo?**

<details><summary>Respuesta</summary>

Solo lo que le hayan cedido. Hay que revisar contrato por contrato y titular por titular.

</details>

**6. ¿Qué no resuelve `robots.txt`?**

<details><summary>Respuesta</summary>

No impide el acceso, no retira lo ya recogido y no afecta a copias en otros sitios.

</details>

**7. ¿Por qué el silencio no debería ser consentimiento?**

<details><summary>Respuesta</summary>

Porque la autora puede no haber recibido o entendido la propuesta y el uso es difícil de revertir.

</details>

**8. ¿Qué garantía conviene mirar con cuidado?**

<details><summary>Respuesta</summary>

La de que posees todos los derechos: si no es exacta, respondes tú.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Datos de entrenamiento | training data | Ejemplos con los que se ajusta un modelo |
| Parámetros | parameters | Números que el entrenamiento ajusta |
| Ajuste | fine-tuning | Entrenamiento adicional con un conjunto concreto |
| Recuperación aumentada | retrieval-augmented generation | Buscar documentos y usarlos al generar |
| Minería de textos y datos | text and data mining | Análisis automático para obtener información |
| Reserva de derechos | opt-out | Declaración que excluye un uso |
| Uso legítimo | fair use | Doctrina de Estados Unidos que permite ciertos usos sin licencia |
| Rastreador | crawler | Programa que recorre y recoge páginas |
| Licencia | licence | Autorización de uso con condiciones |
| Cesión | assignment or grant | Transmisión de derechos de explotación |

## Evidencia y criterio de aceptación

El artefacto es `clausula-ia.md` con sus notas. Verifica que:

- define los usos y los separa;
- dice qué está excluido sin acuerdo expreso;
- distingue herramientas de trabajo de licencias a terceros;
- prevé información, plazo y que el silencio no autorice;
- trata fragmentos, imitación, duración e ingresos;
- cada apartado dudoso remite a asesoría;
- declara que no está revisada legalmente si no lo está.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Una frase genérica sobre IA |
| Suficiente | Permisos separados, información a la autora y notas |
| Sólido | Además inventario de titulares, preguntas a la licenciataria, límites de las medidas y fecha de revisión |

## Límites

Una cláusula no vigila sola. Puede prohibir un uso que nadie podrá detectar, y eso no la hace inútil: fija qué se acordó, da base para reclamar si aparece una prueba y obliga a tu propia organización. Pero no la presentes a las autoras como una protección que impide nada en la práctica. Diles qué controlas, como tus archivos, tu web y tus contratos, y qué no, como las copias que circulan o lo que hizo un tercero con ellas.

Tampoco resuelve la desigualdad de fuerzas. Una editorial pequeña ante una empresa grande, o una autora novel ante su editorial, pueden aceptar condiciones que no desean porque necesitan el ingreso o temen perder el contrato. Escribe las opciones de modo que decir que no sea posible sin castigo, y revisa esa promesa cuando llegue el primer caso real.

La clase no dice si un entrenamiento concreto fue lícito ni resume jurisprudencia. Las fechas de aplicación de las obligaciones europeas y el contenido final de informes y sentencias deben comprobarse en el momento de decidir.

La explicación técnica está simplificada: los sistemas reales mezclan técnicas y las empresas no siempre describen lo que hacen.

La dimensión ética no se agota en la licencia. Hay obras de personas fallecidas, de comunidades con saberes compartidos o de quienes no tienen a nadie que negocie por ellas.

Por accesibilidad, redacta la cláusula con frases cortas y apartados numerados, y ofrece explicarla de palabra.

### Preguntas frecuentes

**¿Puedo saber si mi libro se usó?** A veces hay indicios, como listados publicados o fragmentos reproducidos, y pocas veces certeza. No tomes la respuesta de un asistente sobre si «conoce» tu libro como prueba.

**¿Un aviso en los créditos basta como reserva?** Puede ayudar. Si basta o no depende de la ley y del medio; consúltalo.

**¿Qué hago con las obras huérfanas o con titulares que no localizo?** No las incluyas en ninguna licencia. No poder encontrar a alguien no equivale a tener su permiso. Deja constancia de la búsqueda y consulta si la ley de tu país prevé algún régimen específico.

**¿Conviene esperar a que se aclare la ley?** Puedes esperar para licenciar; no conviene esperar para ordenar contratos, inventariar titulares e informar a las autoras. Ese trabajo será necesario con cualquier resultado y lleva más tiempo del que parece.

**¿Las traducciones cuentan aparte?** La traducción suele tener derechos propios. Revisa su contrato.

## Fuentes

- Oficina de Derechos de Autor de Estados Unidos, *Copyright and Artificial Intelligence*, página del estudio y *Part 3: Generative AI Training* (versión previa a la publicación, mayo de 2025). Qué respalda: la existencia y el estado del informe sobre entrenamiento; se consultó la página de la serie, no el texto de la tercera parte (oficial, consultada el 2026-12-26).
- Reglamento (UE) 2024/1689, artículo 53. Qué respalda: la política de derecho de autor y el resumen del contenido de entrenamiento; se consultó una reproducción no oficial del artículo (sugerida, no consultada en su fuente oficial en esta versión).
- Directiva (UE) 2019/790, artículos 3 y 4. Qué respalda: las excepciones de minería de textos y datos y la reserva de derechos (sugerida, no consultada en esta versión).
- Convenio de Berna para la Protección de las Obras Literarias y Artísticas. Qué respalda: el marco internacional del derecho de reproducción y sus limitaciones (sugerida, no consultada en esta versión).
- Creative Commons, textos de sus licencias. Qué respalda: que las licencias abiertas tienen condiciones (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Esta clase continúa Copyright, procedencia y privacidad y se apoya en Sesgos y representación en modelos. Prepara la profundización en propiedad intelectual y derechos, y enlaza con Seguridad y confidencialidad de manuscritos, que trata cómo evitar que un original llegue donde no debe.

Cuando no sabes qué se usó para entrenar ni quién escribió qué, aparece la tentación de buscar un aparato que lo diga. La clase siguiente, Detección de texto generado: límites, examina qué pueden y qué no pueden decir los detectores, y por qué un registro de proceso vale más que una puntuación.

---

<div align="center">

**[← Clase 32.20](../../32/20/README.md) · [📘 Bloque 32](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 32.22 →](../../32/22/README.md)**

[⏮ Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [Bloque 33 ⏭](../../../partes/33-investigacion-y-documentacion.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
