<div align="center">

# 📗 Clase 19.30 — Corrección asistida por herramientas

**Bloque 19 · Corrección y edición profesional · clase 30 de 36**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 19.29](../../19/29/README.md) · [📘 Bloque 19](../../../partes/19-correccion-y-edicion-profesional.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 19.31 →](../../19/31/README.md)**

[⏮ Bloque 18](../../../partes/18-oratoria-y-entrevista.md) · [Bloque 20 ⏭](../../../partes/20-construccion-integral-de-un-libro.md)

</div>

---

**Roles que más usan esta parte:** [Editor/a de adquisiciones](../../../roles/editor-adquisiciones.md) · [Editor/a de desarrollo](../../../roles/editor-desarrollo.md) · [Editor/a de línea y corrector/a de estilo](../../../roles/editor-linea-correccion-estilo.md) · [Corrector/a ortotipográfico y de pruebas](../../../roles/corrector-ortotipografico.md) · [Lector/a editorial y dictaminador/a](../../../roles/lector-editorial-dictaminador.md) · [Editor/a de revista y publicaciones seriadas](../../../roles/editor-revista.md)

## Antes de empezar

Vienes de revisar libros digitales, donde un validador detectaba ciertos fallos de estructura y dejaba pasar otros que solo veía una persona. También conoces el control de cambios, la hoja de estilo y la verificación de datos y citas. Esta clase junta todo eso alrededor de una pregunta práctica: ¿qué parte del trabajo de corrección puede hacer una herramienta, y qué parte no puede o no debe?

El caso es inventado. Rafael Quiroga corrige para una editorial un libro de memorias de un antiguo ferroviario, *Las agujas del sur*, de unas 90.000 palabras. La autora de la edición, Inés Palomo, le pide que aproveche «todas las herramientas posibles» para ir más deprisa. El texto tiene topónimos pequeños, apodos, jerga de oficio, diálogos coloquiales escritos con intención y un narrador que a veces es irónico.

Vas a producir un archivo llamado `comparacion-herramientas.md`: una comparación entre lo que detectan las herramientas y lo que detecta tu revisión sobre un mismo texto, con los aciertos, los avisos falsos, las omisiones y una conclusión sobre cómo usarlas.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Describir cómo funcionan, en términos generales, los revisores ortográficos, los comparadores y los asistentes de inteligencia artificial.
2. Anticipar en qué tipos de texto cada herramienta falla y por qué.
3. Medir sobre una muestra cuántos errores encuentra y cuántos avisos falsos produce una herramienta.
4. Configurar un diccionario personal y búsquedas que reflejen la hoja de estilo del libro.
5. Decidir qué hacer con cada sugerencia y registrar esa decisión.
6. Declarar el uso de herramientas, en especial de IA, y proteger la confidencialidad del original.

## Por qué importa

Una herramienta bien usada quita trabajo mecánico y repetitivo, y deja atención para lo que de verdad exige juicio. Mal usada, introduce errores que antes no estaban: cambia un apellido, «corrige» el habla de un personaje, homogeneiza la voz o inventa una fecha. Lo peligroso es que esos errores tienen un aspecto limpio. Un texto que la máquina ha alisado se lee con confianza.

Además, el texto que corriges casi nunca es tuyo. Pegarlo en un servicio en línea puede significar entregarlo a un tercero. La decisión de qué herramienta usar es también una decisión sobre derechos y confidencialidad.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Diccionario y reglas | Se compara cada palabra y patrón con una lista | Rápido, pero ignora el sentido |
| Comparadores | Se señalan diferencias entre dos versiones | Revelan cambios no pedidos |
| IA generativa | Se produce la continuación o reescritura más probable | Puede sonar bien y ser falsa |
| Falsos positivos | Avisos sobre algo correcto | Cansan y empujan a aceptar sin mirar |
| Omisiones | Errores que no se avisan | Generan falsa seguridad |
| Declaración | Registro de herramientas y decisiones | Sostiene la responsabilidad y la confianza |

## La idea, paso a paso

### Qué hace realmente un revisor ortográfico

Un **revisor ortográfico** compara cada palabra con un diccionario interno y marca las que no encuentra. Es una operación útil y limitada: responde a «¿existe esta forma?», no a «¿es la palabra que querías?». Si escribes «el caso del echo» en lugar de «del hecho», la palabra «echo» existe y puede pasar sin aviso.

A esto suelen sumarse **reglas gramaticales**: concordancia, repetición de palabras, puntuación duplicada, algunos usos de preposiciones. Las reglas miran una ventana de texto y aplican un patrón. Cuando la frase es larga, con incisos, el sujeto y el verbo quedan lejos y la regla se confunde. Por eso verás avisos de concordancia sobre frases correctas y silencio sobre frases con el verbo mal.

La tilde diacrítica y las parejas de palabras que solo se distinguen por ella muestran bien el límite: «publicó», «público» y «publico» existen las tres. La herramienta necesita entender la función de la palabra en la frase, y no siempre lo consigue.

**Ejemplo.** En las memorias, el ferroviario habla de «el Chato», apodo de un guardagujas. El revisor propone «chato» en minúscula, porque conoce el adjetivo. Aceptar la sugerencia borra un nombre propio.

**Contraejemplo.** El mismo revisor no dice nada sobre «el tren salió a las nueve y llegó a las ocho del mismo día». Cada palabra está bien; la incoherencia solo la ve quien lee con la línea de tiempo en la cabeza.

### Comparadores de versiones

Un **comparador** toma dos textos y señala qué se insertó, qué se borró y qué se movió. No sabe qué está bien. Su valor es convertir «creo que no toqué nada más» en una comprobación.

Sirve en tres momentos. Para verificar que las correcciones pedidas se aplicaron. Para descubrir cambios que nadie pidió, por ejemplo un párrafo que desapareció al arrastrar con el ratón. Y para revisar lo que una herramienta automática modificó: comparas el antes y el después y ves la lista completa de sus intervenciones, incluidas las que no anunció.

Sus límites son de formato. Una conversión puede cambiar espacios, comillas o saltos y llenar la pantalla de diferencias irrelevantes. Conviene comparar texto limpio cuando lo que importa es el texto, y comparar formato aparte.

### Asistentes de inteligencia artificial generativa

Los **asistentes generativos** basados en modelos de lenguaje producen texto a partir de patrones aprendidos de grandes cantidades de ejemplos. Para corregir, pueden señalar problemas, proponer reescrituras, resumir, explicar una duda o generar una hoja de estilo preliminar. Son versátiles porque entienden instrucciones en lenguaje corriente.

Esa versatilidad esconde sus riesgos, que conviene nombrar con precisión.

**Producen lo plausible, no necesariamente lo cierto.** Si les preguntas por un dato, una norma o una cita, pueden responder con seguridad algo que no existe. Nada de lo que afirmen sobre hechos se acepta sin contrastarlo en una fuente fiable. Una IA no es fuente primaria.

**Alteran sin avisar.** Si pides «corrige la ortografía», pueden además cambiar un adjetivo, fundir dos frases o quitar una repetición deliberada. La única defensa es comparar la salida contra el original.

**Tienden a lo medio.** Suavizan la voz, eliminan rarezas y llevan el texto hacia lo que es más común. En un testimonio oral, lo raro puede ser lo valioso.

**Pueden omitir.** Con textos largos, es posible que procesen solo una parte, resuman sin decirlo o dejen caer un párrafo. Comprueba la extensión de entrada y salida.

**No son constantes.** Dos ejecuciones de la misma instrucción pueden dar resultados distintos, y una versión nueva del servicio puede comportarse de otra manera. Por eso no basta con probar una vez.

![Comparación entre revisores basados en diccionario y reglas, comparadores de versiones y asistentes de inteligencia artificial generativa](../../../assets/diagramas/clases/19-30-1.svg)

La comparación ordena las tres familias según lo que hacen: avisar, comparar y proponer. La diferencia importa porque pide una actitud distinta. Un aviso se evalúa; una diferencia se confirma; una propuesta se trata como el borrador de un desconocido. La figura no agota la realidad, porque muchos programas combinan las tres funciones en una sola pantalla, y entonces conviene preguntarse, ante cada señal, de cuál de las tres procede.

### Aciertos, falsos positivos y omisiones

Para hablar de una herramienta sin impresiones vagas necesitas cuatro categorías. Un **acierto** es un aviso sobre un error real. Un **falso positivo** es un aviso sobre algo correcto. Una **omisión** es un error real que no señaló. El silencio sobre texto correcto es lo esperado.

![Cuatro cuadrantes que cruzan si la herramienta avisa o calla con si hay un error real en el texto](../../../assets/diagramas/clases/19-30-2.svg)

La matriz enseña que el cuadrante de la omisión es el peligroso, porque no produce ninguna señal. Cuando una herramienta «no marca nada», solo sabes que no marcó nada. El cuadrante de falso positivo tiene otro riesgo, humano: tras treinta avisos inútiles seguidos, el dedo pulsa «aceptar» sin leer. La matriz no dice cuánto pesa cada caso: un solo falso positivo que cambia un nombre en la cubierta pesa más que cien dobles espacios bien cazados.

Para medir una herramienta, toma una muestra, márcala tú primero con calma y sembrando además algunos errores conocidos, y solo después pásala por la herramienta. Si lo haces al revés, tu lectura queda condicionada por sus avisos y creerás que el texto tiene los problemas que ella ve.

**Ejemplo ficticio de medición.** En una muestra de 1.200 palabras de las memorias, Rafael había identificado 14 errores. El revisor avisó 25 veces: 8 aciertos y 17 falsos positivos. Omitió 6 errores. En esa muestra, y solo en ella, el revisor halló 8 de 14 y dos de cada tres avisos eran falsos. No conviertas estos números en una ley sobre la herramienta: son de una muestra pequeña, un texto y una configuración.

**Límite de la medición.** Tu propia lectura tampoco es perfecta. La herramienta puede encontrar algo que tú no viste; súmalo a la lista como error real. La comparación no es entre una máquina y una autoridad infalible, sino entre dos métodos que se complementan.

### Contexto, ironía y términos propios

Las herramientas fallan donde el significado no está en la palabra aislada. Tres zonas merecen atención.

La **ironía** y el doble sentido. Si un narrador escribe «qué puntualidad admirable» sobre un tren que llegó con cuatro horas de retraso, una reescritura que busque coherencia puede querer «arreglar» el contraste. El error sería destruir lo que el autor hizo a propósito.

El **habla marcada** en diálogos. «Pa’ qué», «ná» o una concordancia popular pueden ser decisiones de caracterización. La herramienta las normaliza. La decisión corresponde al autor y a la hoja de estilo, no a un algoritmo.

Los **términos propios**: nombres, lugares pequeños, marcas de época, jerga de oficio. «Aguja», «disco», «muelle» tienen sentidos especializados en un ambiente ferroviario; un asistente puede interpretarlos en su sentido común y proponer cambios absurdos.

La defensa es dar contexto y, sobre todo, no delegar. Puedes indicar en la instrucción que se conserve el habla de los personajes, pero esa indicación reduce el riesgo sin eliminarlo: luego compara.

### Diccionario personal y búsquedas

La forma más fiable de aprovechar una herramienta sencilla es prepararla con la hoja de estilo. El **diccionario personal** o lista de excepciones reúne los nombres y términos que el libro usa de forma correcta, para que dejen de avisarse. Con una advertencia: cualquier palabra que añades deja de vigilarse en todos los documentos que usen ese diccionario. Si añades «Chato» sin más, un adjetivo «chato» mal capitalizado pasará. Usa un diccionario por proyecto y revisa sus entradas al terminar.

Las **búsquedas** son la herramienta más humilde y una de las más potentes. Escribes en la hoja de estilo que el apellido es «Ríos» con tilde: buscas «Rios» sin tilde. Que se escribe «siglo XX» en versalitas o con la forma que decidas: buscas todas las variantes. Buscas dobles espacios, espacio antes de coma, comillas rectas donde quieres latinas, guiones donde van rayas. Cada búsqueda responde a una sola pregunta y se revisa resultado por resultado.

Las **expresiones regulares** y comodines permiten buscar patrones, como un año con dos cifras o una inicial sin punto. No son obligatorias; si las usas, pruébalas primero en una copia. Un reemplazo global mal escrito puede estropear cientos de puntos en un segundo.

**Regla práctica.** Nunca reemplaces todo sin haber visto una muestra de los resultados. «Sin» dentro de «sino» o «sol» dentro de «solo» son coincidencias que un reemplazo ingenuo no distingue.

### Cómo trabajar con sugerencias

Cada sugerencia recibe una de tres respuestas: aceptar, rechazar o consultar. La tercera es la que más se olvida. «Consultar» significa que no sabes si es error o decisión, y la pregunta va al autor o editor, no a la herramienta.

Evita «aceptar todo». Aunque el 90 % de los avisos de un tipo sean buenos, el 10 % puede contener el desastre. Si una clase de cambio es tan segura que quieres aplicarla en bloque, por ejemplo eliminar dobles espacios, aplícala sola, anótala y comprueba después.

Trabaja con **control de cambios** activado, de modo que el autor vea qué se hizo y pueda rechazarlo. Si una herramienta escribe directamente sobre el texto, usa antes una copia y compara al final.

![Secuencia de cinco pasos para combinar herramientas y lectura humana, desde la copia de trabajo hasta el registro y la declaración](../../../assets/diagramas/clases/19-30-3.svg)

La secuencia pone la copia y el permiso antes de la primera pasada y la lectura humana después, no como revisión de los avisos, sino completa. La figura no obliga a un número de pasadas: un folleto breve puede recorrerla en una hora y un libro largo exigirá repetirla por capítulos. Lo que no cambia es que el registro se hace mientras trabajas, porque reconstruirlo de memoria al final produce declaraciones vagas.

### Cómo pedir algo a un asistente

Si decides usar un asistente, la forma de la petición cambia mucho lo que recibes. Una petición vaga, como «mejora este texto», autoriza cualquier cosa. Una petición acotada dice qué buscar, qué no tocar y en qué formato responder.

Una instrucción prudente podría ser esta, inventada para el ejemplo: «Señala posibles errores de ortografía y de concordancia en el fragmento. No reescribas. Conserva tal cual los diálogos coloquiales y los nombres propios. Devuelve una lista con la frase afectada, el posible problema y tu grado de duda. Si no hay problemas, dilo». Cada condición cierra una puerta: la lista permite revisar punto por punto, la prohibición de reescribir protege la voz y pedir la frase afectada facilita localizarla.

Ninguna instrucción garantiza obediencia. El asistente puede reescribir de todos modos, citar una frase con un cambio que no estaba en tu texto o listar problemas inexistentes. Por eso, cuando cite una frase, búscala en el original antes de actuar. Si no aparece tal como la cita, desconfía del aviso completo.

También conviene pedir una cosa por vez. Ortografía en una pasada, repeticiones en otra, posibles incoherencias en una tercera. Cuando se pide todo junto, las respuestas se vuelven genéricas y es difícil saber qué se revisó de verdad.

### Textos largos: trabajar por tandas

Un libro no cabe cómodamente en una sola consulta, y aunque el servicio lo admita, no sabes con qué atención trata cada parte. Divide por capítulos o secciones, numera las tandas y anota cuál ya pasó por qué herramienta. Una tabla de dos entradas, capítulo por pasada, evita que el capítulo 14 quede sin revisar porque todos creyeron que ya estaba.

Dividir tiene un coste: la herramienta pierde la visión de conjunto. Que un personaje se llame Elvira en el capítulo 2 y Elvina en el 11 puede no verse si cada capítulo se consulta por separado. Las incoherencias de largo alcance se persiguen con tu hoja de estilo, un índice de nombres y fechas y búsquedas sobre el archivo completo.

Después de cada tanda, compara el número de palabras y de párrafos antes y después. Es una comprobación de segundos que detecta un párrafo perdido, una sección duplicada o una salida truncada.

### Medidas de legibilidad y de estilo

Algunos programas calculan índices de legibilidad a partir de la longitud de frases y palabras, o marcan «frases largas», «voz pasiva» y «adverbios». Son medidas de superficie. Una frase larga y bien construida puede leerse mejor que tres cortas sin conexión, y un índice no sabe si el lector conoce el tema.

Úsalas como mapa para decidir dónde mirar. Si un capítulo tiene frases mucho más largas que el resto, léelo y pregúntate por qué. Quizá es una descripción deliberadamente envolvente; quizá es el capítulo que el autor escribió con más prisa. No fijes como objetivo una cifra: perseguirla produce prosa cortada y uniforme. Además, comprueba que la fórmula que usa el programa esté pensada para el español, porque muchas medidas se diseñaron para otra lengua.

**Ejemplo.** En las memorias, el programa marca el capítulo de la nevada como «difícil». Rafael lo lee y ve que la dificultad está en tres frases encadenadas con «la cual», no en el vocabulario. El aviso sirvió para localizar; la solución la decidió leyendo.

### Confidencialidad y permisos

Antes de pegar un texto en un servicio en línea, pregunta tres cosas: ¿me permite el acuerdo de trabajo usar este servicio?, ¿qué hace el servicio con lo que recibe, según sus condiciones vigentes?, ¿contiene datos de personas reales que no deban salir de aquí? Las condiciones cambian; verifica vigencia y guarda la fecha de consulta.

En memorias, biografías o entrevistas es habitual que haya datos sensibles de terceros. Incluso un fragmento puede identificar a alguien. Si no hay permiso, usa herramientas que funcionen en tu equipo o no uses esa función. El tratamiento de datos personales depende de la ley aplicable; no es asesoría legal.

Los contratos de edición pueden incluir cláusulas sobre confidencialidad o sobre el uso de IA. Léelas. Si no dicen nada, pregunta; el silencio no es autorización.

### Declarar el uso

Cuando una herramienta intervino de manera relevante, se dice. Una declaración útil es breve y concreta: qué herramienta, para qué tarea, qué parte del texto, y que las decisiones las tomó una persona. En este programa se usa la plantilla de declaración de uso de IA; en otro contexto, sigue las instrucciones de quien encarga.

**Ejemplo ficticio.** «Se usó el revisor ortográfico del procesador de textos, con diccionario del proyecto, sobre el manuscrito completo. Se usó un asistente de IA para señalar posibles repeticiones en los capítulos 3 y 4, tras autorización escrita; no se aceptó ninguna reescritura. Las decisiones finales son del corrector».

Declarar no transfiere la responsabilidad. Si el asistente propuso una fecha falsa y la aceptaste, el error es tuyo.

### Qué dejar a la máquina y qué no

Una manera de repartir el trabajo es preguntar cuánto sentido exige cada tarea. Localizar dobles espacios, comillas inconsistentes, palabras repetidas seguidas o variantes de un nombre son tareas de patrón: la herramienta las hace bien y tú confirmas. Revisar concordancias y puntuación es mixto: la herramienta orienta y tú decides. Coherencia de la trama, tono, verdad de los datos, respeto a la voz y riesgos legales exigen lectura humana con información que la máquina no tiene, o que no puede garantizar.

La consecuencia para los presupuestos es importante. Las herramientas pueden acortar la parte mecánica, pero añaden trabajo de decisión sobre sus avisos y de comparación de sus cambios. No prometas plazos basados en una rapidez que no has medido.

### El cansancio y el orden de las pasadas

Importa también cuándo usas cada herramienta. Si la pones al principio, limpia buena parte del ruido mecánico y te deja leer con menos tropiezos; a cambio, puede sesgar tu atención y hacer que creas revisado lo que solo fue filtrado. Si la pones al final, actúa como red de seguridad sobre lo que ya leíste, pero cualquier cambio tardío queda sin una lectura posterior.

Un reparto razonable es combinar: una pasada mecánica temprana para espacios, signos y variantes de nombres; después tu lectura completa; y al final una pasada de control, sin aceptar nada automáticamente, seguida de la relectura de cada punto tocado. No hay un orden universal. Elige uno, anótalo en tu informe y observa dónde aparecen los errores que se escapan, para ajustarlo en el siguiente encargo.

El cansancio influye en las decisiones sobre avisos. Revisar doscientas señales seguidas degrada el juicio tanto como leer sin pausa. Trabaja en bloques cortos, agrupa los avisos del mismo tipo para aplicar un mismo criterio y vuelve a mirar al día siguiente los que aceptaste al final de la jornada.

### Cuando la herramienta acierta y tú dudas

No siempre la máquina se equivoca. A veces señala una repetición que de verdad no habías visto, o una concordancia rota por un inciso largo. La trampa opuesta a confiar demasiado es despreciar sus avisos porque «tú lees mejor». Trátalos como un lector apresurado que a veces tiene razón: cada aviso merece una mirada, sin prisa por obedecerlo ni por descartarlo.

Si un tipo de aviso acierta a menudo, añádelo a tu propia lista de búsquedas. Así aprendes un patrón de error del autor y lo persigues tú, incluso en los lugares donde la herramienta calló.

## Ejemplo guiado

El material es ficticio. Este es el fragmento que Rafael toma de *Las agujas del sur*:

> El Chato decía que el 7 no esperaba a nadie, pero aquel invierno el 7 esperó tres horas en Valdecorzo.
> &emsp;—Pa’ eso estamos —dijo el Chato, y se echó a reir.
> Era octubre de 1961. Las nieves habian cerrado el paso y los viajeros dormían en la sala de espera, la cual estaba helada, la cual nadie calentaba.

**Paso 1. Lectura propia.** Antes de abrir nada, Rafael marca: «reir» sin tilde; «habian» sin tilde; la doble «la cual», que puede ser descuido o efecto oral; una duda de cronología, porque «aquel invierno» y «octubre» pueden no encajar, dado que el texto sitúa el capítulo en el hemisferio sur, donde octubre es primavera.

**Paso 2. Revisor.** Marca «reir», «habian», «Pa’», «Valdecorzo» y sugiere «Para» y «Chaco» en lugar de «Chato».

**Paso 3. Comparación.** Aciertos: «reir», «habian». Falsos positivos: «Pa’», «Valdecorzo», «Chato». Omisiones: la estación del año y la doble «la cual».

**Paso 4. Asistente.** Con permiso escrito y sin datos de personas reales, Rafael pide que señale problemas sin reescribir. El asistente indica la repetición de «la cual», propone además «se echó a reír» y afirma que «en octubre de 1961 hubo una nevada histórica en la región». Rafael no puede confirmar nada de eso: Valdecorzo es un lugar que solo él conoce por el manuscrito. La afirmación se descarta por no verificable.

**Paso 5. Decisiones.** Corrige las tildes. Consulta a la autora el «Pa’» (se conserva, por hoja de estilo), la repetición (¿es oralidad buscada?) y la estación: «El capítulo habla del invierno y sitúa la escena en octubre; ¿el recuerdo es de junio o julio, o no se trata de un invierno del sur?».

**Antes.** «La cual estaba helada, la cual nadie calentaba».
**Después**, si la autora lo pide: «que estaba helada y que nadie calentaba». Si confirma que quiere el ritmo de quien habla, se queda como está.

Su tabla resumida:

| Detección | Humano | Revisor | Asistente | Decisión |
| --- | --- | --- | --- | --- |
| «reir» | Sí | Sí | Sí | Corregir |
| «habian» | Sí | Sí | No | Corregir |
| «la cual» doble | Sí | No | Sí | Consultar |
| Octubre e invierno | Sí | No | No | Consultar |
| «Chato» por «Chaco» | No aplica | Falso | No | Rechazar |
| Nevada de 1961 | No aplica | No | Afirmada | Descartar |

La conclusión de Rafael es sobria: el revisor ayudó con las tildes, el asistente vio una repetición, y ninguno detectó el problema que más importaba, la estación. En otro texto los resultados podrían cambiar.

### Segunda tanda: lo que ocurre con un reemplazo confiado

En el capítulo siguiente, Rafael detecta que la autora escribe unas veces «Valdecorzo» y otras «Val de Corzo». Tras confirmar con ella que la forma correcta es la primera, piensa en reemplazar todo. Antes busca y revisa los resultados: hay once apariciones de la forma separada. Diez son el pueblo. La undécima está dentro de una carta de 1958 reproducida literalmente, donde quien firma escribió «Val de Corzo».

Un reemplazo global habría alterado un documento citado. Rafael cambia las diez, deja la carta como está y anota en la hoja de estilo: «Valdecorzo en la narración; en documentos reproducidos se respeta la grafía original». Ninguna herramienta podía saber esa diferencia, porque dependía de entender qué es una cita.

Luego compara la versión anterior y la nueva del capítulo y confirma que las únicas diferencias son las diez previstas. Ese paso cuesta un minuto y convierte una suposición en un hecho comprobado.

## Práctica

**Materiales.** Un texto propio o sin restricciones, de 1.000 a 1.500 palabras, con nombres propios y algún diálogo coloquial. Un procesador de textos con revisor y control de cambios. Opcionalmente un asistente de IA, solo con texto que puedas compartir. Una hoja para anotar.

**Tiempo.** Unas dos horas.

**Paso 1 (15 minutos).** Copia el texto a `muestra-original.txt`. Siembra ocho errores de tipos distintos: dos ortográficos, uno de concordancia, una palabra que existe pero es la equivocada, una incoherencia de fechas, una inconsistencia de nombre, una repetición y uno de puntuación. Anota la lista en un archivo aparte.

**Paso 2 (25 minutos).** Haz tu lectura completa antes de usar ninguna herramienta.

**Paso 3 (20 minutos).** Activa el revisor y clasifica cada aviso como acierto o falso positivo; anota las omisiones respecto de tu lista.

**Paso 4 (20 minutos).** Crea un diccionario del proyecto con los nombres correctos y repite la pasada. Compara los avisos falsos antes y después.

**Paso 5 (20 minutos).** Si usas un asistente, pide que señale problemas sin reescribir. Comprueba cada afirmación sobre hechos en una fuente fiable o márcala como no verificada. Si pides reescritura para probar, compárala con el original.

**Paso 6 (20 minutos).** Redacta `comparacion-herramientas.md` con la tabla de detecciones, los números de tu muestra y una recomendación de uso para este tipo de texto, seguida de la declaración de uso.

**Entregables.** `muestra-original.txt`, `muestra-corregida` con cambios visibles, `diccionario-proyecto.txt` y `comparacion-herramientas.md`.

## Ejercicios

**1. ¿Qué vería?** Predice qué marcará un revisor en «Vino a ver si el baso estaba en la baca» y qué no.
*Criterio de aceptación:* distingue palabras inexistentes de palabras existentes pero equivocadas.
*Pista:* comprueba cada palabra por separado y luego el sentido de la frase.

**2. Diccionario con riesgo.** Elige tres palabras que añadirías a un diccionario de proyecto y di qué error podría quedar oculto con cada una.
*Criterio de aceptación:* al menos una tiene un riesgo real explicado.
*Solución comentada:* un apellido que coincide con un nombre común dejaría de avisarse cuando ese nombre común aparezca mal usado. Por eso el diccionario se limita al proyecto.

**3. Búsqueda segura.** Diseña una búsqueda para unificar «1.º» y «primero» sin tocar usos legítimos.
*Criterio de aceptación:* incluye revisar resultado por resultado.
*Pista:* no todos los «primero» son ordinales que deban abreviarse.

**4. Salida comparada.** Da un párrafo a un asistente, pide solo ortografía y compara. Enumera cada cambio.
*Criterio de aceptación:* cada cambio queda clasificado como pedido o no pedido.
*Pista:* usa un comparador; a ojo se pierden las comas.

**5. Declaración.** Redacta la declaración de uso para un encargo ficticio con revisor, comparador y asistente.
*Criterio de aceptación:* dice tarea, alcance, permiso y responsable de las decisiones.
*Pista:* si no puedes escribir qué se aceptó, no lo registraste a tiempo.

**6. No usar.** Describe un caso en que decidirías no usar un servicio en línea y qué harías en su lugar.
*Criterio de aceptación:* menciona confidencialidad o permiso y una alternativa viable.
*Pista:* herramientas locales y búsquedas manuales.

### Repetir la medición con otro tipo de texto

Si te queda tiempo, aplica los mismos pasos a un texto distinto: una receta, una instrucción técnica o un poema tuyo. Mantén la herramienta y la configuración, y cambia solo el texto. Compara las proporciones de avisos falsos y omisiones. Es probable que no coincidan, y esa diferencia es el aprendizaje: la utilidad de una herramienta se decide por tipo de trabajo, no de una vez para siempre. Escribe en tu informe una frase sobre cuándo la usarías y otra sobre cuándo no, cada una ligada a lo que observaste y no a lo que esperabas.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Apellidos «corregidos» a palabras comunes | Se aceptó la sugerencia sin mirar | Decidir una por una y usar diccionario de proyecto |
| Voz plana y uniforme | Reescritura aceptada en bloque | Pedir señalamientos, no reescritura, y comparar |
| Datos inventados en el texto | Se tomó la respuesta de la IA como fuente | Verificar en fuentes fiables antes de usar |
| Errores que sobreviven tras «pasar el corrector» | Se confundió silencio con corrección | Lectura humana completa |
| Cambios masivos imposibles de deshacer | Reemplazo global sin copia | Trabajar sobre copia y revisar resultados |
| Texto inédito en un servicio externo | No se preguntó por permiso | Acordar por escrito y preferir opciones locales |

El más grave es el texto inédito subido sin permiso, porque no se puede deshacer. El segundo es la afirmación fabricada que entra en el libro: parece un dato más y quien lo lea no tiene motivo para dudar. El tercero es el más cotidiano y silencioso: terminar la revisión cuando la herramienta deja de subrayar.

## Autoevaluación

**1.** ¿Por qué un revisor puede no marcar «echo» en lugar de «hecho»?

<details><summary>Respuesta</summary>

Porque «echo» es una forma válida del verbo echar. Comparar contra un diccionario no basta para saber si es la palabra correcta en esa frase.

</details>

**2.** ¿Qué aporta un comparador que no aporta un revisor?

<details><summary>Respuesta</summary>

Muestra todo lo que cambió entre dos versiones, incluidas intervenciones no pedidas o no anunciadas, sin juzgar si son correctas.

</details>

**3.** ¿Qué es un falso positivo y por qué es un problema aunque no dañe el texto?

<details><summary>Respuesta</summary>

Es un aviso sobre algo correcto. Cuando se acumulan, cansan y empujan a aceptar sin leer, lo que sí daña.

</details>

**4.** ¿Cómo se mide una herramienta sin engañarse?

<details><summary>Respuesta</summary>

Con una muestra revisada primero por ti y con errores sembrados conocidos; luego se pasa la herramienta y se cuentan aciertos, falsos positivos y omisiones, sin generalizar a partir de una muestra pequeña.

</details>

**5.** Un asistente afirma un dato histórico. ¿Qué haces?

<details><summary>Respuesta</summary>

No lo usas hasta verificarlo en una fuente fiable. Si no puedes, lo consultas con el autor o lo descartas.

</details>

**6.** ¿Qué riesgo tiene añadir palabras al diccionario personal?

<details><summary>Respuesta</summary>

Dejan de avisarse, de modo que un uso erróneo de la misma forma puede pasar. Conviene un diccionario por proyecto y revisarlo.

</details>

**7.** ¿Qué debe decir una declaración de uso?

<details><summary>Respuesta</summary>

Herramienta, tarea, alcance, permisos relevantes y que las decisiones las tomó una persona responsable.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Revisor ortográfico | spell checker | Programa que marca palabras ausentes de su diccionario y ciertos patrones |
| Comparador | diff tool / document comparison | Herramienta que señala diferencias entre dos versiones |
| Falso positivo | false positive | Aviso sobre algo que es correcto |
| Omisión | false negative | Error real que la herramienta no señala |
| Diccionario personal | custom dictionary | Lista de formas que el revisor debe considerar correctas |
| IA generativa | generative AI | Sistemas que producen texto nuevo a partir de patrones aprendidos |
| Control de cambios | track changes | Función que deja visibles las modificaciones para aceptarlas o rechazarlas |
| Expresión regular | regular expression | Patrón que describe un conjunto de cadenas para buscarlas |
| Declaración de uso | use disclosure | Registro de qué herramientas intervinieron y cómo |

## Evidencia y criterio de aceptación

Entregas `comparacion-herramientas.md`, con la comparación de lo detectado por herramientas y por revisión humana sobre un mismo texto.

Lista de verificación:

- La revisión humana se hizo antes que la automática.
- Cada detección figura con quién la vio y qué se decidió.
- Se cuentan aciertos, falsos positivos y omisiones.
- Hay diccionario de proyecto o razón para no usarlo.
- Ninguna afirmación de hechos de una IA entra sin verificar.
- Consta permiso o la razón para no subir el texto.
- Se incluye la declaración de uso.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Se aceptan sugerencias sin registro o no hay revisión humana |
| Suficiente | Comparación completa con decisiones y declaración |
| Sólido | Explica por qué falló cada herramienta y propone cómo combinarlas en ese tipo de texto |

## Límites

La clase no evalúa productos concretos ni recomienda uno sobre otro: las funciones, los precios y las condiciones cambian, y lo que aquí se dice de una familia de herramientas es una descripción general que debes comprobar en la versión que uses. Una fuente comercial documenta cómo funciona su producto, no prueba que sea mejor.

Los resultados en español pueden variar según variedad, registro y tipo de texto. Una prueba en prosa narrativa no sirve para predecir el comportamiento en un manual técnico. Respecto de los derechos sobre textos procesados y del uso de IA, depende de la ley aplicable y de los acuerdos; no es asesoría legal. En accesibilidad, una herramienta puede señalar problemas evidentes de formato, pero no certifica que un texto sea comprensible.

### Preguntas frecuentes

**¿Debo usar IA para corregir?** No es obligatorio. Decide según el encargo, los permisos y si puedes verificar sus resultados.

**¿Puedo cobrar menos porque uso herramientas?** Es una decisión comercial. Mide antes cuánto tiempo ahorras de verdad.

**¿El revisor sustituye una segunda lectura?** No. La complementa.

## Fuentes

- Real Academia Española y ASALE, *Ortografía de la lengua española*, edición vigente. Qué respalda: la norma con que se decide cada aviso ortográfico. (oficial; ficha confirmada: http://catalogue.bnf.fr/ark:/12148/cb42370616r; consultada el 2026-12-25; contenido no consultado)
- Real Academia Española, *Diccionario panhispánico de dudas*. Qué respalda: resolución de dudas de uso que las herramientas no resuelven. (oficial; verificada: https://www.rae.es/dpd/signos%20ortogr%c3%a1ficos; consultada el 2026-12-25)
- Real Academia Española y ASALE, *Diccionario de la lengua española*, edición vigente en línea. Qué respalda: existencia y significado de las formas. (oficial; ficha confirmada: http://catalogue.bnf.fr/ark:/12148/cb44270516k; consultada el 2026-12-25; contenido no consultado)
- José Martínez de Sousa, *Manual de edición y autoedición*. Qué respalda: el lugar de la corrección en el proceso editorial. (ficha confirmada: https://www.goodreads.com/book/show/2998903; consultada el 2026-12-25; contenido no consultado)
- UNESCO, *Recomendación sobre la ética de la inteligencia artificial*. Qué respalda: principios generales de responsabilidad y transparencia en el uso de IA. (verificada: https://www.unesco.org/es/artificial-intelligence/recommendation-ethics; consultada el 2026-12-25)

## Conexiones y siguiente paso

Esta clase se apoya en «Control de cambios en Word y Google Docs», «Uso de la hoja de estilo editorial», «Verificación de datos y citas» y «Diccionarios y recursos de consulta del corrector». Se amplía en la parte dedicada a la inteligencia artificial aplicada al ecosistema editorial.

El siguiente paso es «Cómo negociar cambios con el autor». Has visto que una sugerencia automática no es una decisión. Las tuyas tampoco se imponen solas: aprenderás a explicar una propuesta, escuchar una negativa, buscar una tercera vía y dejar constancia de lo acordado.

---

<div align="center">

**[← Clase 19.29](../../19/29/README.md) · [📘 Bloque 19](../../../partes/19-correccion-y-edicion-profesional.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 19.31 →](../../19/31/README.md)**

[⏮ Bloque 18](../../../partes/18-oratoria-y-entrevista.md) · [Bloque 20 ⏭](../../../partes/20-construccion-integral-de-un-libro.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
