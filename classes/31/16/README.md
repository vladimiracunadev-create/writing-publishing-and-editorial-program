<div align="center">

# 📗 Clase 31.16 — Traducción con IA: límites y revisión humana

**Bloque 31 · Localización, traducción e internacionalización · clase 16 de 20**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 31.15](../../31/15/README.md) · [📘 Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 31.17 →](../../31/17/README.md)**

[⏮ Bloque 30](../../../partes/30-bibliotecologia-catalogacion-y-preservacion.md) · [Bloque 32 ⏭](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md)

</div>

---

**Roles que más usan esta parte:** [Traductor/a literario](../../../roles/traductor-literario.md) · [Gerente de derechos y licencias](../../../roles/gerente-derechos-licencias.md) · [Asesor/a de propiedad intelectual](../../../roles/asesor-propiedad-intelectual.md)

## Antes de empezar

Traes de Traducción asistida (TAO) y memorias de traducción la distinción entre lo que alguien ya tradujo y lo que una máquina propone sin que nadie lo haya revisado. De Revisión de traducción y cotejo traes el método de comparar el original y la traducción en pasadas separadas y de clasificar errores por tipo y gravedad. De Traducir ficción, la idea de que la voz es un sistema. Esta clase junta esas tres cosas para una situación cada vez más habitual: recibes un borrador que suena bien y tienes que decidir si es verdad.

El caso conductor es el de Sergio Olmos, personaje inventado. Sergio coordina una colección de divulgación. Un capítulo sobre abejas urbanas llega tarde y alguien propone pasarlo por un sistema de traducción automática y «repasarlo». Sergio lee el borrador en español: fluye, no tiene faltas y los términos parecen correctos. Lo aprueba. Una semana después, una apicultora escribe: el texto recomienda usar un insecticida justo cuando el original decía que jamás se usara. La negación se había perdido. Nada en el español lo delataba.

Vas a producir dos archivos: `informe-posedicion.md`, con la revisión de un borrador automático y sus errores clasificados, y `declaracion-uso-ia.md`, con el registro de lo que hizo la herramienta y lo que hiciste tú.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar, sin tecnicismos, por qué un sistema automático puede producir texto fluido y equivocado.
2. Reconocer y clasificar los errores típicos: omisión, adición, inversión de sentido, terminología, registro y sesgo.
3. Revisar un borrador con un método que no se deje guiar por la fluidez.
4. Decidir cuándo no usar traducción automática, por el tipo de texto, el riesgo o la confidencialidad.
5. Distinguir posedición ligera de completa y acordar cuál se pide.
6. Declarar el uso de la IA de forma precisa y asumir la responsabilidad del resultado.

## Por qué importa

La traducción automática ofrece algo real: borradores rápidos, útiles para entender un texto y, en algunos casos, un punto de partida razonable. También introduce un riesgo nuevo: los errores dejaron de parecer errores. Las traducciones antiguas hechas por máquina se delataban por su torpeza; las actuales pueden ser elegantes y falsas. La atención que antes dedicabas a lo que suena mal hay que dedicarla ahora a lo que suena bien.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Fluidez | El sistema produce texto probable | Puede no corresponder al original |
| Omisión y adición | Desaparece o aparece contenido | Cambia lo que dice el libro |
| Posedición | Revisión humana de la salida | Define la calidad que se entrega |
| Confidencialidad | El texto viaja a un servicio | Contratos e inéditos en riesgo |
| Declaración | Registro de qué hizo cada quien | Honestidad y responsabilidad |

## La idea, paso a paso

### Qué hace, en pocas palabras

Los sistemas actuales de traducción automática se basan en modelos entrenados con grandes cantidades de texto. Simplificando mucho, aprenden patrones: dada una secuencia en una lengua, producen la secuencia más probable en otra. Los modelos de lenguaje de propósito general también traducen y además siguen instrucciones sobre tono o glosario.

La consecuencia importante es que el objetivo del sistema no es «ser fiel» en el sentido en que tú lo entiendes. Produce un texto que encaje con lo que ha visto. A menudo eso coincide con una buena traducción. Cuando el original es ambiguo, raro, irónico o contradice lo esperable, el sistema puede inclinarse hacia lo esperable. Así se explica que una frase sorprendente en el original se convierta en una frase normal en la traducción.

No hace falta saber más de su funcionamiento para revisar bien. Hace falta recordar que no comprende tu libro como una lectora y que su seguridad aparente no es una señal de acierto.

### Por qué los errores se agrupan donde no miras

Conviene anticipar en qué lugares el sistema tiene más probabilidades de fallar, porque eso dirige la atención. El primero son las frases que niegan, exceptúan o condicionan: «salvo», «a menos que», «ni siquiera», «solo si». El segundo, las que dependen de algo dicho antes, como un pronombre cuyo referente está tres párrafos atrás. El tercero, las ironías, donde lo que se dice es lo contrario de lo que se quiere decir y el sistema tiende a tomarlo al pie de la letra. El cuarto, los nombres propios que parecen palabras comunes y las palabras comunes que parecen nombres. El quinto, los formatos: listas, tablas, notas y leyendas, donde el texto llega en trozos sin contexto.

También fallan los lugares donde el original está mal escrito o es ambiguo. Una persona que traduce pregunta; un sistema elige una lectura y la presenta sin avisar. Por eso una traducción automática puede esconder un defecto del original que habría valido la pena resolver antes de publicar en cualquier idioma. Cuando encuentres una frase que no sabes interpretar, no confíes en que la máquina la entendió: pregunta a la autora.

Otra zona delicada son las variedades. El sistema puede mezclar formas de distintos países dentro del mismo párrafo, sobre todo en textos largos. Un lector de México encontrará «coger» o «zumo» y sabrá que algo no encaja. Fija la variedad al principio y búscala al final con una lista de palabras que delatan la mezcla.

### Las familias de error

**Omisión.** Desaparece una frase, una cláusula o una palabra. Las negaciones y las excepciones son víctimas especialmente dañinas, porque al quitarlas la frase sigue siendo gramatical.

**Adición.** Aparece contenido que no está en el original: una explicación, un adjetivo, una cifra. En los modelos generativos, lo inventado puede sonar muy plausible.

**Inversión o cambio de sentido.** «No deje de regar» se vuelve «no riegue»; «salvo» se vuelve «incluido»; «aumentó en un tercio» se vuelve «aumentó hasta un tercio».

**Terminología.** El mismo término se traduce de tres maneras o se elige la acepción de otro dominio.

**Referencia y concordancia.** Un pronombre se asigna a la persona equivocada; el género de un personaje cambia de un párrafo a otro.

**Registro y voz.** Una narradora coloquial suena a informe; un personaje habla como otro.

**Sesgo.** El sistema resuelve ambigüedades con estereotipos: atribuye género a profesiones o adjetivos sin base en el original.

**Cifras, nombres y formato.** Cambian separadores, unidades, fechas o nombres propios, o se rompen etiquetas.

### Listas, tablas y notas: el terreno más frágil

Las listas y las tablas merecen una revisión propia. Llegan al sistema como fragmentos sin verbo ni contexto, y una palabra aislada puede traducirse con cualquiera de sus sentidos. En una tabla de tareas del huerto, «seed» puede ser semilla o sembrar; en una columna de materiales, «can» puede ser lata, regadera o el verbo poder. Además, una fila puede perderse al exportar o desplazarse respecto a su encabezado. Revisa las tablas comparando celda por celda contra el original, con la tabla completa a la vista, y comprueba que el número de filas coincida. En las notas al pie, verifica que cada llamada siga unida a su nota y que las referencias bibliográficas no hayan sido «traducidas»: los títulos de las obras citadas se conservan o se sustituyen por su edición publicada, nunca por una versión inventada.

### La fluidez engaña

El lector juzga la calidad de una traducción por cómo se lee. Con la salida automática, ese juicio falla. Puedes tener un texto impecable que dice lo contrario. Por eso el método de revisión debe comparar contenido antes de juzgar estilo.

![Cuatro cuadrantes que cruzan si el error se nota o no con si su consecuencia es leve o grave, para priorizar la revisión](../../../assets/diagramas/clases/31-16-2.svg)

La matriz ordena el esfuerzo. Lo visible se corrige casi solo. Lo invisible y grave exige cotejo sistemático, porque no hay señal en el texto de llegada. La categoría invisible y leve es traicionera a largo plazo: matices aplanados en doscientas páginas producen un libro sin voz. La matriz no sustituye el juicio sobre qué es grave: en una receta o un manual, una cifra lo es; en una novela, puede serlo una ironía.

Un ejercicio mental útil: lee el borrador sin el original y apunta lo que te genera confianza. Luego coteja. Verás que la confianza no predecía los errores.

### El anclaje: lo que te hace la primera versión

Hay un efecto psicológico que todo quien revisa conoce aunque no lo nombre. La primera formulación que lees tiende a quedarse. Si el borrador dice «el jardinero revisó los cuadros», cuesta imaginar «al revisar los cuadros, anotó todo» porque la estructura del borrador ya ocupa el espacio. A esto se le puede llamar anclaje. Lo que produce son traducciones correctas y monótonas, con la sintaxis de la primera propuesta, aunque cada palabra esté bien cambiada.

Hay formas de contrarrestarlo. Lee el original antes que el borrador en los pasajes importantes. En las frases clave, tapa la propuesta, escribe tu versión y compara. Reescribe párrafos completos cuando la estructura te moleste, en lugar de parchear palabra a palabra. Y en literatura, plantéate seriamente traducir sin borrador: para muchas personas, partir de cero es más rápido que despegarse de una versión plana.

### El método de revisión

Revisar un borrador no es leerlo y arreglar lo que molesta. Es un procedimiento con pasadas.

![Secuencia de seis pasos para revisar un borrador de traducción automática, desde leer el original hasta declarar el uso](../../../assets/diagramas/clases/31-16-1.svg)

El flujo pone la decisión de usar la herramienta al principio, porque una revisión impecable no arregla una violación de confidencialidad. Luego separa el cotejo de la lectura en la lengua de llegada: cada pasada busca cosas distintas. Termina en la declaración, que solo puede ser verdadera si has registrado el proceso mientras lo hacías. La figura es lineal y simplifica: un hallazgo en la verificación de datos puede obligarte a volver al original.

En el **cotejo**, compara segmento por segmento y marca cada diferencia con su tipo. Cuenta las frases y los párrafos: la omisión de una frase entera es más común de lo que parece. Revisa cada negación, excepción, cantidad, nombre y verbo modal. En la **lectura de llegada**, sin mirar el original, atiende a la cohesión, los referentes y la voz. En la **verificación externa**, comprueba en fuentes los nombres, las citas y los datos: si el borrador «tradujo» una cita que tiene traducción publicada, usa la publicada con su referencia.

### Posedición ligera y completa

La revisión de la salida automática se llama **posedición**. Conviene distinguir niveles. Una posedición ligera corrige lo que impide entender y los errores de sentido más evidentes; puede servir para uso interno o informativo. Una completa busca que el resultado sea comparable al de una traducción humana revisada: sentido, terminología, gramática, estilo y adecuación al público.

![Comparación en tres columnas entre uso informativo sin revisar, posedición ligera y posedición completa, con el destino adecuado de cada una](../../../assets/diagramas/clases/31-16-3.svg)

Las columnas muestran que el destino decide el nivel. La primera no es admisible para publicar. La segunda no debe presentarse como traducción publicable. La tercera cuesta tiempo, a veces comparable al de traducir, sobre todo si el borrador es malo o el texto es literario. Existe una norma internacional sobre posedición, la ISO 18587, referida a la posedición completa de salidas automáticas y a las competencias de quien la hace; si un encargo la menciona, consulta el texto vigente.

Antes de empezar, pregunta: ¿qué nivel se me pide, quién lo leerá y qué pasa si algo falla? Acordarlo evita que el cliente pague una ligera y espere una completa.

### Un protocolo de buscadores

Además de la lectura, puedes usar búsquedas dirigidas sobre el original y sobre la traducción. Busca en el original todas las negaciones y comprueba una por una que la traducción las conserve. Busca las cifras y compara cada una, incluidas las escritas con palabras. Busca los nombres propios y confirma grafía y coherencia. Busca los términos del glosario y sus variantes prohibidas. Busca en la traducción las palabras que delatan la variedad equivocada. Y busca repeticiones exactas, porque algunos sistemas repiten una frase u omiten la siguiente cuando el texto de entrada es monótono.

Estas búsquedas son rápidas y atrapan una parte de los errores, no todos. No te den la sensación de haber revisado: solo comprueban lo que sabías buscar. Lo inesperado, como un adjetivo añadido o un sentido cambiado sin negación de por medio, sigue requiriendo leer las dos versiones.

### Cuándo no usarla

Hay situaciones en que no conviene o no se puede. Textos confidenciales o inéditos sin permiso. Contratos que lo prohíben. Literatura donde la voz es el valor principal y el borrador ancla decisiones: leer antes una versión plana puede contaminar la tuya, un efecto que conviene tener presente. Textos con consecuencias para la salud o la seguridad sin una revisión experta. Lenguas o variedades con las que el sistema rinde mal y que nadie del equipo puede evaluar.

Un criterio claro: si no hay nadie capaz de cotejar el borrador con el original, no puedes publicarlo. La revisión por una persona competente no es un adorno.

### Voz y literatura

En un texto literario el problema no es solo que haya errores: es que el borrador puede ser correcto y sin vida. Toma una narradora inventada que dice, en la lengua de partida, algo como «Mi tía no hablaba: dictaba sentencias desde la cocina». Un borrador puede producir «Mi tía no hablaba: dictaba frases desde la cocina», perfectamente comprensible y sin la exageración que daba el humor. Nadie marcaría un error, y sin embargo la voz se apagó.

Este tipo de pérdida no aparece en una lista de fallos. Se detecta leyendo como lector, preguntando qué efecto produce cada párrafo y comparándolo con el del original. Para eso sirve la jerarquía que aprendiste al traducir ficción: hechos, voz, sonido, efecto. Antes de revisar un capítulo literario, anota en tres líneas cómo suena quien narra, y úsalas como criterio. Si el borrador sustituye sistemáticamente lo singular por lo corriente, conviene traducir sin él.

También hay que mirar los patrones repetidos. Los sistemas tienden a preferir construcciones frecuentes; en un libro entero, eso se nota en que todos los personajes usan las mismas fórmulas, los mismos conectores y las mismas maneras de disculparse. Una pasada final que busque esas repeticiones puede recuperar parte de la diferencia entre voces.

### Instrucciones y contexto

Los sistemas que aceptan instrucciones permiten dar glosario, tono, público y variedad del español. Ayuda, pero no garantiza cumplimiento. El término aprobado puede desaparecer en el capítulo cuatro. Trata las instrucciones como preferencias que debes verificar. Divide el texto en partes con contexto suficiente; fragmentos aislados producen incoherencias y bloques enormes pueden perder contenido. Compara siempre la cantidad de párrafos de entrada y salida.

### Confidencialidad y derechos

Antes de pegar un texto en un servicio, lee sus condiciones: qué conserva, para qué lo usa, quién accede y en qué país se procesa. Las condiciones cambian y dependen del plan contratado; verifica vigencia. El manuscrito inédito pertenece a alguien que quizá no autorizó ese uso, y puede haber datos personales. Los contratos pueden prohibirlo. Cuando haya duda, no lo subas y pregunta. El régimen de derechos sobre salidas automáticas y sobre textos usados para entrenar depende de la ley aplicable y está en discusión; no es asesoría legal.

### Lo que puedes decir al autor y al lector

La transparencia no se agota en el archivo interno. Quien escribió el libro puede querer saber si su traducción empezó en una máquina, y el contrato puede obligarte a informarle. Habla antes, explica qué herramienta, qué parte del proceso, quién revisará y qué se hará con el texto. Deja que pregunte y respeta una negativa: su obra y su nombre están en juego.

Con el lector, la práctica varía. Algunas editoriales incluyen una nota en los créditos; otras no. Si decides informar, evita fórmulas vagas. «Traducción revisada por Ana Rojas a partir de un borrador automático» es más útil que «con ayuda de tecnología». Si la traducción es enteramente humana y se usó la herramienta solo para buscar un término, decirlo en la carátula exageraría. La pregunta que ordena el caso es: ¿lo que se declara ayudaría a quien lee a entender quién responde de este texto y cómo se produjo? Si la respuesta es sí, dilo con precisión.

### La declaración de uso de IA

El programa propone una plantilla con obra, responsable, fecha, y un registro por intervención: herramienta y versión, propósito, entrada sin datos sensibles, salida, qué verificaste, qué descartaste y la decisión final. Incluye además datos y confidencialidad y la verificación factual, con la declaración de quién responde. Rellénala durante el trabajo, no de memoria al final.

Una buena declaración es concreta: «Borrador del capítulo 3 generado con la herramienta X, versión consultada en tal fecha; cotejado por completo por la persona Y; sustituidas tales categorías; las citas verificadas contra sus ediciones; decisión final de Y». Una mala dice «Se usó IA como apoyo». La primera permite evaluar el riesgo; la segunda no dice nada.

La declaración no transfiere responsabilidad. Si el libro dice algo falso, responde quien lo publica y quien aceptó revisarlo. Atribuir la traducción a una persona cuando en realidad la mayor parte la produjo una máquina y ella la revisó requiere acordar el crédito con honestidad.

### Las personas que traducen

La llegada de estas herramientas ha cambiado condiciones de trabajo: a veces se ofrece posedición a tarifas menores con la promesa de que es más rápida. No siempre lo es. Si coordinas, mide el tiempo real, acuerda el nivel y paga el trabajo que pides. Si traduces, puedes negarte o condicionar el encargo. Esta es una discusión con posiciones distintas y no tiene una respuesta única.

### Tiempo, precio y expectativas

Quien encarga suele imaginar que la máquina reduce el coste en proporción a lo que acelera el primer borrador. El borrador es una parte del proceso. Quedan el cotejo completo, la verificación de datos, la lectura de llegada, las consultas y la corrección. Si el borrador es flojo, reescribir puede costar más que traducir. Si es bueno en un manual repetitivo, puede ayudar.

La forma justa de acordarlo es medir en una muestra representativa antes de fijar precio y plazo: traduce o revisa trescientas palabras de cada tipo de texto, anota el tiempo, el número de correcciones y su gravedad, y usa ese dato. Quien acepta un encargo de posedición debe saber qué nivel se pide, si hay material de referencia, si el borrador lo generó el cliente y con qué herramienta, y cuál es el criterio de entrega. Escríbelo. La tarifa y el tiempo por sí solos no dicen nada sin el nivel.

### Derechos sobre lo que sale

La pregunta de quién es autora de un texto producido en parte por una máquina no tiene la misma respuesta en todos los países. En general, el régimen de derechos de autor protege la creación humana, y cuánta intervención hace falta para que una traducción asistida o posedida sea protegible depende de la ley aplicable y de los hechos; las reglas están en evolución. Si tu licencia exige que la traducción sea original y que quien traduce garantice su autoría, el uso de un borrador automático puede tener consecuencias contractuales. Antes de usarlo, lee las garantías del contrato y consulta.

Algunas editoriales añaden a sus contratos cláusulas sobre uso de IA, y algunas convocatorias o plataformas piden declarar si un texto se generó o tradujo así. Sus condiciones cambian; verifica vigencia antes de publicar. No ocultes un uso que un contrato o una política exige declarar.

### Seguimiento de la calidad

Si el proceso se repite, mide lo que encuentras: cuántos errores graves por capítulo, de qué tipo, dónde se concentran. No inventes umbrales universales; define los tuyos según el riesgo del texto. Si las omisiones se repiten en listas, revisa las listas con especial cuidado. Si el sistema falla con el humor, no lo uses en esas partes.

### Registrar mientras trabajas

La declaración de uso es más fácil de escribir si cada paso deja un rastro. Abre una tabla antes de empezar con estas columnas: segmento o sección, qué hizo la herramienta, qué hiciste tú, qué verificaste y con qué fuente, y qué queda dudoso. Cuando generes un borrador, anota la fecha, la herramienta y su versión si la muestra, el glosario e instrucciones que diste y el fragmento enviado. Cuando descartes algo, escribe por qué. Al final, la declaración se arma copiando la tabla y resumiéndola.

Este hábito protege también a la persona que revisa. Si más adelante aparece un error, podrás saber si venía del borrador, de una corrección tuya o de la maquetación, y arreglar el proceso en lugar de culpar a alguien. Un registro honesto convierte cada error en información.

## Ejemplo guiado

### Caso 1: el párrafo de las abejas

Texto original, ficticio: «Do not use insecticides near the hives, not even the ones sold as natural. If an infestation appears, contact a local beekeeper before acting.» Borrador automático ficticio: «Utilice insecticidas cerca de las colmenas, incluso los que se venden como naturales. Si aparece una infestación, contacte a un apicultor local antes de actuar.»

Errores. Primero, omisión de la negación: invierte la recomendación. Tipo: inversión de sentido; gravedad: crítica. Segundo, «not even» se convirtió en «incluso», que acompañó la inversión. Tercero, «contacte a» es válido en algunas variedades; según el público, puede preferirse «consulte a». Tipo: preferencia de variedad.

Corrección: «No use insecticidas cerca de las colmenas, ni siquiera los que se venden como naturales. Si aparece una infestación, consulte a un apicultor local antes de actuar.» Antes: fluido y peligroso. Después: fiel. Sergio añade en su informe que el resto del capítulo se cotejará buscando negaciones en el original una por una.

### Caso 2: el género inventado

Original ficticio: «The gardener checked the frames. They wrote everything down.» El borrador dice: «El jardinero revisó los cuadros. Él anotó todo.» El original usa una forma que no especifica género. Sergio busca más contexto: el capítulo anterior nombra a una jardinera, Marta. Corrige: «La jardinera revisó los cuadros y lo anotó todo.» Si no hubiera contexto, habría consultado a la autora. No habría adivinado.

### Caso 3: la declaración

Sergio completa la plantilla: herramienta genérica y versión; propósito, borrador del capítulo; entrada, texto de 3.000 palabras sin datos personales, con permiso de la autora por escrito; salida, borrador completo; verificación, cotejo frase a frase y comprobación de términos; descartado, dos párrafos retraducidos; decisión final, publicado tras revisión de una apicultora en los pasajes de manejo. Todo es ficticio, pero el nivel de detalle es el que se busca.

### Caso 4: una cita que ya tenía traducción

En el capítulo de abejas, el original cita una frase de una obra publicada en inglés hace años. El borrador ofrece su propia versión en español, elegante. Sergio se detiene: esa obra tiene edición en español. Procedimiento: localizar la edición publicada en un catálogo de biblioteca; verificar el pasaje en el ejemplar; usar la traducción publicada con su referencia y el nombre de quien la tradujo, respetando las condiciones de cita; si no puede conseguir el ejemplar, parafrasear sin comillas y decir que es paráfrasis. Antes: una cita inventada como si fuera textual. Después: una cita verificable o una paráfrasis honesta.

### Caso 5: cuándo parar

A mitad del cotejo, Sergio lleva siete errores graves en seis páginas. Decide no seguir corrigiendo. Escribe a la persona que coordina el calendario: el borrador no es un punto de partida viable para este capítulo, y propone traducirlo sin borrador en los pasajes técnicos, con el glosario de la colección. Explica con la tabla de errores, no con impresiones. La decisión cambia el plazo, y decirlo pronto permite ajustar la publicación. Saber cuándo abandonar un borrador es parte de la revisión.

### Lo que aprende Sergio para la colección

Con el capítulo de las abejas resuelto, Sergio no archiva el asunto. Escribe una página de reglas para los siguientes: qué textos de la colección pueden partir de un borrador automático y cuáles no; quién da el permiso de usar el manuscrito en un servicio; qué nivel de revisión se pide a cada tipo de texto; que todo pasaje sobre salud, seguridad o dosis lo revisa además alguien que conozca la materia; que ninguna cita se traduce si existe edición publicada sin verificarla; y que la declaración se completa antes de enviar a maqueta. También fija que nadie aprobará un capítulo habiendo leído solo el español, que es precisamente lo que él hizo. La regla más útil de la página es la última, y la escribe en primera persona, porque el error fue suyo y decirlo así ayuda a que los demás pregunten sin miedo cuando algo suene demasiado bien.

## Práctica

**Taller: posedición con registro.** Materiales: un texto propio o con licencia de unas 800 palabras en otra lengua que puedas leer, un sistema de traducción automática cuyas condiciones hayas leído y aceptado para ese texto, y la plantilla de declaración. Si no puedes usar ningún servicio, pide a otra persona un borrador o usa uno escrito por ti con errores introducidos a propósito. Tiempo estimado: tres horas.

1. (15 min) Escribe destino, público, riesgo y nivel de posedición.
2. (10 min) Anota condiciones del servicio y decide si puedes usarlo.
3. (30 min) Lee el original y subraya negaciones, cifras, nombres y modales.
4. (60 min) Coteja frase a frase y clasifica cada error.
5. (20 min) Lee solo la traducción.
6. (20 min) Verifica datos y citas externamente.
7. (25 min) Redacta el informe y la declaración.

Entregables: `informe-posedicion.md` con tabla de errores (segmento, tipo, gravedad, corrección) y `declaracion-uso-ia.md`.

### Antes de dar por terminada la revisión

Haz una comprobación final distinta de las anteriores: toma al azar diez segmentos que ya diste por buenos y vuelve a cotejarlos como si fueran nuevos. Si encuentras un error grave en alguno, la revisión no está terminada, porque un fallo en una muestra al azar indica que hay más en el resto. No es una garantía estadística ni un umbral, solo una señal para decidir si haces otra pasada. Cuando todo salga limpio, comprueba que la declaración corresponde a lo que hiciste, que los archivos tienen nombre y fecha, que no queda una copia del borrador sin marcar en la carpeta de entrega y que alguien distinto de ti sabrá cuál es la versión definitiva.

## Ejercicios

### 1. Caza omisiones

Te dan un párrafo de seis frases y un borrador de cinco. **Criterio:** identificas la frase faltante y su efecto. *Pista:* cuenta frases antes de leer.

### 2. Clasifica

Asigna tipo y gravedad a cinco errores. **Criterio:** justificas la gravedad por la consecuencia para el lector.

### 3. Sesgo

Escribe tres frases originales con género sin especificar y describe cómo las resolverías. **Criterio:** no inventas información; consultas cuando falta.

### 4. Elige nivel

Para un boletín interno, una receta publicada y una novela, di si usarías traducción automática y con qué nivel. **Criterio:** cada decisión nombra riesgo, confidencialidad y revisión disponible. *Solución posible:* informativa o ligera en el boletín; completa y con cocinado de prueba en la receta; en la novela, normalmente no como punto de partida.

### 5. Declara

Escribe una declaración mala y su versión corregida. **Criterio:** la corregida permite saber qué se hizo y quién responde.

### 6. Condiciones

Lee las condiciones de un servicio y anota tres puntos sobre conservación y uso de textos. **Criterio:** citas la fecha de consulta y no afirmas lo que no aparece.

### 7. Anclaje

Traduce un párrafo sin ver el borrador y luego compáralo con la versión posedida de otra persona. **Criterio:** describes tres diferencias de estructura, no solo de palabras, y dices cuál conservarías y por qué.

### 8. Buscadores

Diseña una lista de cinco búsquedas para revisar un capítulo de cocina traducido automáticamente. **Criterio:** cada búsqueda apunta a un riesgo concreto del género, como cantidades, tiempos, temperaturas, negaciones y alérgenos.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Texto fluido con sentido invertido | Revisar solo la lengua de llegada | Cotejar primero, siempre con el original |
| Párrafos desaparecidos | No se comparó la estructura | Contar párrafos y frases |
| Términos que cambian | Sin glosario ni verificación | Aprobar términos y buscarlos todos |
| Manuscrito subido sin permiso | No se leyeron condiciones ni contrato | Pedir autorización y usar entorno permitido |
| Declaración vaga | Se rellenó al final | Registrar mientras se trabaja |
| Posedición ligera publicada | No se acordó el nivel | Fijar destino y nivel por escrito |

El peor es el primero, porque es el que no se nota. El más extendido es la declaración vaga, que parece transparencia y no informa de nada.

## Autoevaluación

1. ¿Por qué un borrador puede sonar bien y estar mal?

<details><summary>Respuesta</summary>

Porque el sistema produce texto probable y fluido, no una comprensión verificada del original; la fluidez no garantiza fidelidad.

</details>

2. ¿Qué error es especialmente peligroso por invisible?

<details><summary>Respuesta</summary>

La pérdida de una negación o excepción y la adición de datos plausibles: el texto queda gramatical.

</details>

3. ¿Por qué cotejar antes de juzgar el estilo?

<details><summary>Respuesta</summary>

Para que la buena lectura no oculte errores de contenido.

</details>

4. ¿Qué distingue una posedición ligera de una completa?

<details><summary>Respuesta</summary>

La ligera asegura comprensión básica para usos acotados; la completa aspira a calidad comparable a una traducción humana revisada.

</details>

5. Nombra dos situaciones en que no usarías el sistema.

<details><summary>Respuesta</summary>

Texto confidencial sin permiso, contrato que lo prohíbe, ausencia de alguien capaz de cotejar o riesgo alto sin revisión experta.

</details>

6. ¿Qué debe contener una declaración útil?

<details><summary>Respuesta</summary>

Herramienta y versión, propósito, qué se introdujo sin datos sensibles, qué se verificó, qué se descartó y quién decidió y responde.

</details>

7. ¿La declaración libera de responsabilidad?

<details><summary>Respuesta</summary>

No. Quien publica y quien revisó siguen respondiendo del contenido.

</details>

8. ¿Cómo manejarías una ambigüedad de género?

<details><summary>Respuesta</summary>

Buscar contexto, consultar a la autora si persiste y no resolver con estereotipos.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Traducción automática | Machine translation | Traducción producida por un sistema sin intervención en cada frase |
| Modelo de lenguaje | Language model | Sistema que genera texto a partir de patrones aprendidos |
| Posedición | Post-editing | Revisión humana de una salida automática |
| Omisión | Omission | Contenido que falta respecto al original |
| Adición | Addition | Contenido que no está en el original |
| Alucinación | Hallucination | Información inventada con apariencia verosímil |
| Cotejo | Comparison check | Comparación de original y traducción |
| Sesgo | Bias | Inclinación sistemática no justificada por el texto |
| Declaración de uso | AI use statement | Registro de intervenciones de IA y responsabilidad |
| Confidencialidad | Confidentiality | Obligación de proteger material no público |

## Evidencia y criterio de aceptación

**Artefacto:** informe de posedición y declaración de uso de IA.

Lista de verificación:

- Declara destino, nivel y justificación de usar la herramienta.
- Registra permiso y condiciones del servicio.
- La tabla de errores incluye tipo, gravedad y corrección.
- Muestra cotejo y lectura de llegada como pasos separados.
- Verifica datos, nombres y citas.
- La declaración es concreta y nombra a quien responde.

Rúbrica breve:

- **Insuficiente:** revisión solo estilística, sin cotejo ni declaración útil.
- **Suficiente:** errores detectados y corregidos con clasificación básica y declaración completa.
- **Sólido:** además, justifica cuándo no usar, analiza patrones de error y separa lo verificado de lo pendiente.

## Límites

Las capacidades de los sistemas cambian deprisa y los ejemplos aquí son ilustrativos, inventados. No afirmamos que un sistema falle en un porcentaje determinado ni que sea mejor que otro. Los términos de servicio y la legislación sobre derechos y datos varían y deben verificarse; no es asesoría legal.

El uso de IA tiene implicaciones laborales y éticas sobre las que hay desacuerdo legítimo; este programa propone declararlo, limitarlo y revisarlo. En accesibilidad, una traducción automática de texto alternativo o de subtítulos también necesita revisión, porque de ella depende el acceso de algunas personas.

### ¿Cómo sé si el borrador está bien sin saber el idioma original?

No puedes saberlo. Puedes juzgar la fluidez y la coherencia interna, pero no la fidelidad. Para eso necesitas a alguien competente en ambas lenguas, o no publicar.

### ¿Tengo que declararlo si cambié casi todo?

Sí, si usaste la herramienta en el proceso y el proyecto o el contrato lo piden. Describe lo que de verdad pasó, incluido que se reescribió la mayor parte; la declaración no penaliza la honestidad.

### ¿Puedo usarla para entender un texto que no voy a publicar?

Sí, si las condiciones lo permiten y el texto no es sensible, recordando que puede estar equivocada.

### ¿Una revisión por otra máquina sirve?

Puede señalar cosas, pero no sustituye a una persona competente ni asume responsabilidad.

### ¿La máquina reemplaza a quien traduce?

Depende de qué se entienda por traducir. Puede producir borradores; no puede asumir responsabilidad, preguntar a la autora con criterio, decidir qué efecto debe sobrevivir ni firmar. Las consecuencias para el empleo son un debate abierto, y esta clase no lo cierra.

### ¿Puedo pedirle al sistema que revise su propio borrador?

Puedes, y a veces señala algo útil, pero también puede confirmar su error o proponer cambios innecesarios con la misma seguridad. Trata sus observaciones como preguntas que debes verificar contra el original, nunca como un segundo par de ojos independiente.

## Fuentes

- ISO 18587:2017, *Translation services — Post-editing of machine translation output — Requirements*. Qué respalda: posedición completa y competencias; hay una revisión en preparación, comprobar el estado. (sugerida, no consultada en esta versión)
- ISO 17100, *Translation services — Requirements for translation services*. Qué respalda: proceso y revisión de servicios de traducción. (sugerida, no consultada en esta versión)
- Federación Internacional de Traductores (FIT), Carta del Traductor. Qué respalda: deberes de fidelidad y responsabilidad profesional. (sugerida, no consultada en esta versión)
- W3C, *Understanding Success Criterion 1.2.2: Captions (Prerecorded)*. https://www.w3.org/WAI/WCAG22/Understanding/captions-prerecorded.html Qué respalda: exigencia de contenido sincronizado completo en subtítulos accesibles. (oficial, consultada el 2026-12-26)
- Koehn, Philipp. *Neural Machine Translation*, Cambridge University Press. Qué respalda: principios de los sistemas neuronales. (sugerida, no consultada en esta versión)

## Conexiones y siguiente paso

Esta clase se apoya en Revisión de traducción y cotejo y en Traducción asistida (TAO) y memorias de traducción, y se relaciona con el bloque de IA aplicada al ecosistema editorial. Sus preguntas de responsabilidad conducen a la clase siguiente, Ética de la traducción: fidelidad y visibilidad del traductor, donde discutirás qué se le debe al original, al público y a quien traduce cuando ninguna elección es neutral.

---

<div align="center">

**[← Clase 31.15](../../31/15/README.md) · [📘 Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 31.17 →](../../31/17/README.md)**

[⏮ Bloque 30](../../../partes/30-bibliotecologia-catalogacion-y-preservacion.md) · [Bloque 32 ⏭](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
