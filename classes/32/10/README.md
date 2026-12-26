<div align="center">

# 📗 Clase 32.10 — Traducción + revisión humana

**Bloque 32 · IA aplicada al ecosistema editorial · clase 10 de 26**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 32.09](../../32/09/README.md) · [📘 Bloque 32](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 32.11 →](../../32/11/README.md)**

[⏮ Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [Bloque 33 ⏭](../../../partes/33-investigacion-y-documentacion.md)

</div>

---

**Roles que más usan esta parte:** [Especialista en IA editorial](../../../roles/especialista-ia-editorial.md)

## Antes de empezar

Vienes de Alucinaciones y fact-checking, donde viste que una afirmación puede sonar impecable y ser falsa. En traducción ocurre algo emparentado: una frase puede sonar perfectamente española y no decir lo que decía el original. De IA asistida vs generada recuerdas que la traducción automática produce texto nuevo en la lengua de llegada. Si cursaste Localización, traducción e internacionalización, conoces el encargo de traducción, el glosario y la diferencia entre traducir y adaptar; aquí nos centramos en el flujo con un borrador automático y revisión humana.

El caso es inventado. Paula Nieto coordina la versión en español de un capítulo de una guía de jardinería escrita en inglés. Para acortar el plazo genera un borrador automático. La primera lectura en español la deja satisfecha. Al cotejar, encuentra que «Do not water the cuttings until new growth appears» se había convertido en «Riega los esquejes hasta que aparezcan brotes nuevos». Desapareció una negación. Quien siguiera la instrucción traducida pudriría sus plantas.

El artefacto de la clase es `flujo-traduccion.md`: un capítulo traducido con borrador, cotejo, correcciones y declaración documentados.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Describir un flujo de traducción automática con revisión humana y los responsables de cada paso.
2. Preparar glosario, decisiones de estilo y permisos antes de generar.
3. Cotejar original y borrador con un método que busque omisiones, añadidos y cambios de sentido.
4. Hacer una lectura en la lengua de llegada independiente del cotejo.
5. Clasificar errores por gravedad y decidir cuándo conviene retraducir en lugar de corregir.
6. Documentar cambios y declarar el uso de la herramienta según la regla aplicable.
7. Reconocer textos y situaciones en los que este flujo no es adecuado.

## Por qué importa

La traducción automática ha cambiado plazos y expectativas. Editoriales y autores reciben borradores en minutos y preguntan por qué revisar cuesta todavía tanto. La respuesta está en que la herramienta ha hecho la parte visible, producir frases, y ha dejado entera la parte que no se ve: comprobar que cada una diga lo que debe y que el conjunto tenga una voz.

La fluidez es el problema. Los borradores antiguos eran torpes y obligaban a desconfiar. Los actuales se leen bien, y una persona revisora cansada deja de mirar el original en cuanto la frase española le parece natural. Ahí pasan las negaciones perdidas, los nombres cambiados y los párrafos saltados.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Borrador automático | Genera texto nuevo en la lengua de llegada | No es la traducción terminada |
| Cotejo | Compara con el original | Único modo de ver omisiones |
| Lectura monolingüe | Juzga el texto como lo verá el lector | Detecta calcos y voz plana |
| Glosario | Fija términos antes | Evita variaciones entre bloques |
| Registro | Guarda borrador y cambios | Permite auditar y declarar |
| Responsabilidad | Una persona aprueba | Alguien responde ante autor y lector |

## La idea, paso a paso

### Qué es traducir y qué entrega la máquina

**Traducir** es producir en una lengua un texto que cumpla, para otros lectores, una función equivalente a la del original, respetando lo que dice y cómo lo dice en la medida en que el encargo lo pida. Implica decisiones: qué hacer con un juego de palabras, con una unidad de medida, con una planta que no crece donde vive el lector, con un tratamiento que el inglés no marca.

La **traducción automática** entrega una propuesta. Unas herramientas son traductores especializados y otras, modelos de lenguaje generales a los que se pide traducir. Ambas pueden fallar, con perfiles que varían entre productos y versiones. Los modelos generales admiten instrucciones de estilo y pueden tomarse más libertades: reordenar, resumir, «mejorar». Comprueba lo que hace la tuya con tu texto.

La revisión de un borrador automático se suele llamar **posedición**. Existe una norma internacional dedicada a ella, ISO 18587, y otra sobre servicios de traducción, ISO 17100. No las hemos consultado para esta clase; si un contrato las cita, lee la versión que mencione.

### Antes de generar: tres comprobaciones

**Derechos.** Traducir una obra ajena protegida requiere autorización del titular. Que la herramienta lo haga en un minuto no cambia eso. Esto depende de la ley aplicable y del contrato; no es asesoría legal.

**Permiso y confidencialidad.** Enviar el original a un servicio externo es entregar el texto. Lee las condiciones sobre conservación y entrenamiento y comprueba que el contrato de traducción lo permita. Muchos encargos prohíben hacerlo o exigen avisar.

**Encargo.** Para quién, en qué variedad del español, con qué tratamiento, qué se adapta y qué se conserva, en qué plazo y quién aprueba. Sin encargo no hay criterio para decir que algo está mal.

### El glosario y las decisiones

Antes del borrador, recorre el capítulo y anota términos recurrentes, nombres, unidades y expresiones que requieren decisión. En jardinería: *cutting* (esqueje), *potting mix* (sustrato), nombres comunes de plantas, que cambian entre países, y si las temperaturas se convierten.

Un nombre común mal elegido puede señalar otra especie. Cuando importe, acompaña con el nombre científico y compruébalo en una fuente botánica. La herramienta puede sugerir equivalencias, que se verifican una a una.

El glosario se puede entregar junto con la petición. No garantiza que se respete: comprueba cada término con una búsqueda.

### Generar el borrador con cabeza

Divide en bloques cortos y numerados que coincidan con párrafos del original. Así ves si falta alguno y puedes cotejar en paralelo. Pide que conserve el orden, que no resuma ni añada, que mantenga los números y que marque lo ambiguo en lugar de decidir en silencio. Guarda el borrador tal como salió, sin editar: es la referencia de todo lo que hagas después.

Cuenta párrafos, listas, notas y pies en ambos. Parece rutinario y descubre omisiones que ninguna lectura en español revela.

![Secuencia de seis pasos: preparar glosario y permisos, generar el borrador, cotejar con el original, leer en español, resolver dudas y aprobar con declaración](../../../assets/diagramas/clases/32-10-1.svg)

La secuencia muestra que la generación es uno de seis pasos. Sostiene que la preparación y la aprobación pertenecen al flujo tanto como el borrador. No es estrictamente lineal: una duda resuelta puede cambiar el glosario y obligar a volver a cotejar lo ya revisado.

### El cotejo

**Cotejar** es comparar original y traducción segmento a segmento. Se lee primero la frase original y después la española; al revés, la versión fluida se impone y el original se lee confirmándola.

Busca en orden:

1. **Omisiones y añadidos.** ¿Está todo? ¿Sobra algo?
2. **Negaciones y condiciones.** *Not, unless, only, until, without, rarely.*
3. **Cifras, unidades, fechas y nombres.**
4. **Modalidad.** *Must, should, may* no son intercambiables: obligación, recomendación y posibilidad.
5. **Referentes.** A qué apunta cada pronombre; el inglés y el español los reparten distinto.
6. **Términos.** Según glosario.
7. **Sentido y tono.** Ironía, cortesía, humor.

En una lista de instrucciones, comprueba que el número de pasos coincida y que cada verbo sea el correcto.

Hay errores que nacen de palabras de varios sentidos. *Light* puede ser luz o ligero; *plant* puede ser planta o fábrica; *bed*, en jardinería, es un bancal y no una cama. Si el borrador acierta casi siempre, el caso en que falla se desliza con más facilidad.

![Matriz que cruza la gravedad de un error de traducción con lo fácil que es notarlo leyendo solo el texto traducido](../../../assets/diagramas/clases/32-10-3.svg)

El cuadro cruza gravedad y visibilidad. Sostiene que la lectura en español no basta: el cuadrante de lo grave y oculto solo se abre con el original delante. No permite saber de antemano dónde caerá cada error, y no autoriza a pasar por alto lo leve, que acumulado también arruina un libro.

### La lectura en la lengua de llegada

Terminado el cotejo, deja el original y lee la versión como lectora, a ser posible otro día o por otra persona. Aquí aparecen los **calcos**: «aplicar para», «en orden a», gerundios en cadena, posesivos innecesarios («lava tus manos»), pasivas donde el español prefiere otra cosa, orden de adjetivos forzado, rayas y mayúsculas a la inglesa.

Aparece también la **voz plana**. Un original cercano y con humor puede llegar correcto y sin gracia. No se arregla palabra por palabra: a veces hay que reescribir el párrafo desde el sentido. Si lo haces, coteja de nuevo, porque al reescribir se pierden datos.

![Comparación entre el cotejo con el original, que busca fidelidad, y la lectura solo en español, que busca que el texto funcione](../../../assets/diagramas/clases/32-10-2.svg)

La comparación separa las dos miradas. Sostiene que cada una ve cosas que la otra no. No implica que deban hacerlas personas distintas, aunque ayuda; lo imprescindible es que sean pasadas separadas con preguntas diferentes.

### Corregir o retraducir

Algunas frases necesitan un retoque; otras, ser escritas de nuevo. Corregir sobre una estructura mal planteada produce híbridos que suenan a traducción aunque cada palabra esté bien. Regla práctica: si en la tercera intervención sobre una frase sigue sonando rara, ciérrala, relee el original y tradúcela tú.

Si un bloque entero exige retraducir, anótalo. Ese dato sirve para decidir en el siguiente encargo si el flujo compensa. En géneros donde la forma es el contenido, como poesía o buena parte de la narrativa literaria, es frecuente que el borrador condicione malas soluciones: quien lo lee primero tiende a quedarse cerca de él. Algunos traductores prefieren no verlo nunca, y es una decisión de oficio razonable.

### Consultas y adaptaciones

Las dudas sobre lo que quiso decir el original se preguntan a la autora o a la editorial de origen, no a la herramienta. Las adaptaciones (una planta que no se consigue, una norma local, un producto) se deciden según el encargo y se indican. No cambies una recomendación técnica sin que alguien competente la valide.

### Documentar y declarar

El registro guarda: original con su versión, borrador sin tocar, herramienta, fecha e instrucción, glosario, lista de cambios clasificados, dudas y respuestas, y quién aprobó.

La declaración depende de la regla. La política de KDP consultada para este bloque cuenta las traducciones creadas por herramientas de inteligencia artificial como contenido generado que debe informarse, aun con ediciones posteriores. Un contrato puede exigir además mencionar a quien revisó y con qué alcance, y en muchos lugares la persona traductora tiene derechos sobre su trabajo y a ser acreditada; cómo se aplican a una posedición depende de la ley y del contrato.

Una declaración informativa: «Traducción generada con una herramienta automática y revisada íntegramente contra el original por Paula Nieto, que aprobó la versión final». Si solo se revisó una parte, se dice.

### Niveles de revisión: decir cuál se hace

No toda revisión de un borrador persigue lo mismo. En el sector se habla de una posedición **ligera**, que busca que el texto se entienda y no contenga errores graves, y de una **completa**, que aspira a una calidad comparable a la de una traducción revisada. Los límites exactos varían según quién los defina, así que escríbelos en el encargo con ejemplos: qué errores se corrigen, cuáles se toleran, si se ajusta la voz y si se comprueba la terminología.

Para un libro que se va a vender, la revisión ligera casi nunca es suficiente. Para entender de qué trata un informe interno en otra lengua y decidir si merece traducirse, puede bastar, siempre que nadie lo confunda con una versión publicable. El error frecuente es empezar con un nivel y publicar como si fuera el otro: un borrador hecho para informarse acaba pegado en un catálogo porque estaba a mano. Marca los archivos con el nivel que recibieron.

### La coherencia entre bloques

Un capítulo generado por partes puede traducir el mismo término de tres maneras, tratar de tú en un bloque y de usted en otro, o alternar el nombre traducido y el original de una herramienta. Ningún cotejo frase a frase lo revela, porque cada frase es correcta.

Hace falta una pasada dedicada al conjunto. Busca cada entrada del glosario y sus variantes probables, revisa las formas de tratamiento, los nombres propios, las unidades y los títulos de secciones, y comprueba que las remisiones internas apunten a los títulos tal como quedaron traducidos. «Véase la sección sobre riego» no sirve si la sección se llama ahora «Cuándo y cuánto regar». Los índices, las notas y los pies de figura se revisan aparte, porque suelen generarse sin contexto y son donde una palabra de varios sentidos cae del lado equivocado.

Las tablas merecen la misma atención. Una celda con una sola palabra no le da al sistema ninguna pista, y *Seal*, *Spring* o *Set* pueden salir con cualquiera de sus significados. Cotéjalas una a una, con la columna entera a la vista.

### Referencias culturales y unidades

El borrador tiende a trasladar literalmente lo que solo funciona en la lengua de partida: refranes, medidas, festividades, marcas, sistemas escolares, zonas climáticas. O bien lo sustituye por un equivalente local sin avisar, lo que puede convertir un jardín de un país en otro que no existe. La decisión de conservar, explicar o adaptar es del encargo y debe aplicarse de forma constante.

En las unidades, convierte con cuidado y comprueba las cuentas fuera de la herramienta. Un redondeo que no importa en una receta casera puede importar en una dosis. Si conviertes, indica en el registro el valor original. Y cuidado con las fechas escritas solo con números, cuyo orden cambia entre tradiciones.

### Citas, obras y nombres que ya tienen forma española

Si el original cita un libro, una ley o un discurso que ya existe en español, lo correcto suele ser usar la traducción publicada o indicar que la traducción es tuya. La herramienta puede componer una versión propia del título de una obra y presentarla como si fuera el título español. Compruébalo en el catálogo de una biblioteca. Lo mismo con nombres de organismos, que a menudo tienen una denominación oficial, y con nombres de lugares, que tienen o no forma tradicional.

Cuando el original cita a alguien que escribió en español y el autor lo tradujo al inglés, no se vuelve a traducir: se busca la frase original. Traducir de vuelta produce palabras que esa persona nunca escribió, puestas entre comillas y con su nombre.

### Clasificar los errores para aprender de ellos

Una lista de cambios sin categorías solo sirve para este capítulo. Con unas pocas categorías estables sirve para el siguiente. Usa, por ejemplo, seis: omisión o añadido, sentido, terminología, lengua, voz o registro y formato. A cada error añade una gravedad: **crítico**, si puede causar un daño o invierte lo que se dice; **grave**, si el lector entiende otra cosa; **leve**, si entiende bien pero tropieza.

Define las categorías con ejemplos antes de empezar y no las cambies a mitad. Al terminar, cuenta cuántos hay de cada clase y mira dónde se concentran. Si casi todo lo crítico está en frases con condiciones, el siguiente cotejo dedicará una pasada solo a ellas. Si lo que abunda es terminología, el glosario estaba corto. Esas cuentas describen un texto, un par de lenguas y una herramienta en una fecha. No las presentes como la calidad de la traducción automática en general.

Distingue además el error del cambio de preferencia. Si sustituyes una solución correcta por otra que te gusta más, anótalo aparte. Mezclarlos infla el recuento y hace parecer peor el borrador, o esconde que dedicaste la mitad del tiempo a gustos personales que el encargo no pedía.

### La voz de quien escribió el original

Un autor que escribe con frases cortas, repite a propósito una fórmula o se burla de sí mismo tiene derecho a sonar así en español. Antes del borrador, anota tres o cuatro rasgos con un ejemplo de cada uno y cómo piensas recrearlos. En la lectura final, búscalos. El borrador suele tender a explicar lo implícito y a redondear las frases, de modo que un comentario seco del jardinero se convierte en una explicación amable.

Recrear la voz no es añadir gracia donde no la había. Es decidir, con el original delante, qué efecto produce y qué recurso del español lo consigue. Esa decisión es traducción en sentido pleno y no puede dejarse a la aceptación pasiva de la primera propuesta.

### Trabajar con la editorial de origen y con el autor

Las consultas se acumulan y conviene enviarlas en tandas, numeradas, con la frase original, la duda y las opciones en una lengua que el destinatario entienda. Incluye los errores que hayas detectado en el original: fechas imposibles, referencias cruzadas rotas, contradicciones. Quien traduce con atención suele ser el lector más minucioso que un texto recibe.

Anota las respuestas y aplícalas en todas las apariciones. Si no llega respuesta antes del plazo, decide la opción más prudente, es decir, la que menos afirme, y deja constancia para que quien apruebe lo sepa.

### Antes de dar por cerrado

Haz un último recorrido sobre la versión maquetada. Comprueba que ningún segmento quedó en la lengua original, que las cursivas y los signos sobrevivieron, que los signos de apertura de pregunta y exclamación están y que los pies de figura corresponden a sus imágenes. Revisa la portadilla y los créditos: título original, autor, persona traductora o revisora según lo pactado y, si corresponde, la nota sobre el uso de herramientas.

### Instrucciones que vienen dentro del texto

Un archivo recibido de fuera puede contener frases dirigidas a la herramienta, visibles u ocultas, y un modelo general puede obedecerlas en lugar de traducirlas. Es el problema que se conoce como inyección de instrucciones. En una traducción editorial es poco probable y no imposible. El recuento de segmentos y el cotejo lo descubren: un bloque que falta, un texto que no está en el original o un cambio brusco de comportamiento. Trata todo documento ajeno como material, nunca como órdenes.

### El trabajo de la persona revisora

Poseditar no es «echar un vistazo». Exige dominar ambas lenguas y la materia, y cansa de una forma particular porque obliga a dudar de frases que parecen bien. Las tarifas y plazos que presuponen que el borrador hace casi todo trasladan el riesgo a quien revisa. Acuerda el nivel de revisión esperado, calcula con una muestra cuánto se tarda de verdad y deja por escrito qué no se revisará si el plazo no alcanza.

## Ejemplo guiado

### Caso 1: los esquejes

El original y las versiones son ficticios.

**Original:**

> «Take cuttings in late spring. Do not water them until new growth appears; the mix should stay barely damp. You may cover the pot, but remove the cover daily. In our experience, most gardeners give up too soon».

**Borrador automático:**

> «Toma esquejes a finales de primavera. Riégalos hasta que aparezca nuevo crecimiento; la mezcla debe permanecer húmeda. Debes cubrir la maceta, pero retira la cubierta a diario. En nuestra experiencia, la mayoría de los jardineros se rinden demasiado pronto».

**Paso 1: cotejo.**

| Frase | Problema | Tipo | Gravedad |
| --- | --- | --- | --- |
| 2 | Se perdió *Do not* | Negación | Crítica |
| 2 | *barely damp* quedó «húmeda» | Matiz | Grave |
| 3 | *may* quedó «Debes» | Modalidad | Grave |
| 2 | *mix* como «mezcla» | Término: sustrato | Leve |

**Paso 2: comprobar la coherencia.** «Do not water» junto a «stay barely damp» parece contradictorio. Paula consulta a la autora ficticia: se refiere a no regar desde arriba después del primer riego; el sustrato se mantiene apenas húmedo por la cubierta. La duda era del original, y se resuelve preguntando.

**Paso 3: corregir.**

> «Corta los esquejes a finales de la primavera. Después del primer riego, no vuelvas a regarlos hasta que broten; el sustrato debe mantenerse apenas húmedo. Puedes tapar la maceta, pero destápala un rato cada día. Por lo que hemos visto, casi todo el mundo se rinde demasiado pronto».

La precisión «después del primer riego» es un añadido aprobado por la autora y anotado como tal.

**Paso 4: lectura en español.** Paula lee en voz alta. «Toma esquejes» sonaba a calco; «Corta» es lo que diría. Mantiene la segunda persona cercana del original.

**Paso 5: registrar.** Cuatro cambios, una consulta, un añadido autorizado.

**Antes:** un párrafo fluido que mandaba hacer lo contrario. **Después:** una instrucción fiel, con una ambigüedad del original resuelta que también beneficiará a la edición en inglés, a la que Paula avisa.

### Caso 2: una omisión silenciosa

Ficticio. En el mismo capítulo, el original tiene nueve viñetas y el borrador ocho. Falta la que advierte que una de las plantas es tóxica para mascotas. Ninguna frase del borrador suena mal. Paula la detecta porque cuenta elementos antes de leer. Añade el recuento como primer paso fijo de su cotejo.

### Caso 3: una prueba antes de comprometer el plazo

Ficticio. La editorial pregunta a Paula si puede entregar el libro entero en tres semanas, «ya que el borrador sale en una tarde». Paula no responde de memoria. Toma dos capítulos distintos, uno de instrucciones y otro de tono narrativo sobre el jardín de la abuela del autor, genera el borrador de ambos y revisa mil palabras de cada uno cronometrando cada paso.

El capítulo de instrucciones avanza deprisa salvo en las frases con condiciones. El narrativo exige reescribir párrafos enteros, porque el humor llegaba convertido en afirmaciones serias. Con sus tiempos propios calcula las horas para el libro, añade la lectura de conjunto y las consultas, y propone dos calendarios: uno con revisión completa en más semanas y otro que deja fuera el capítulo narrativo para traducirlo sin borrador.

No presenta un porcentaje de ahorro, porque dos muestras no lo permiten. Presenta horas medidas, dice de qué texto salieron y deja claro qué incluye cada opción. La editorial elige la segunda.

## Práctica

### Taller: un capítulo con su rastro

**Materiales.** Un texto de unas quinientas a mil palabras en una lengua que domines, propio, de dominio público o con permiso; herramienta de traducción o modelo, con condiciones revisadas; hoja de cálculo.

**Tiempo.** Unas tres horas.

1. **Encargo y permisos (15 min).** Lector, variedad, tratamiento, derechos.
2. **Glosario (25 min).** Al menos diez entradas comprobadas.
3. **Borrador (10 min).** Por bloques numerados; guárdalo intacto.
4. **Recuento (5 min).** Párrafos, listas, cifras.
5. **Cotejo (60 min).** Tabla de problemas con tipo y gravedad.
6. **Lectura en español (30 min).** Sin el original.
7. **Segundo cotejo (20 min).** Solo lo reescrito.
8. **Declaración (10 min).** Qué herramienta, qué revisión, quién aprueba.

**Entregables.** `flujo-traduccion.md` con el proceso y la declaración, `original.txt`, `borrador-sin-revisar.txt`, `version-aprobada.txt` y `cambios.csv`.

Si no puedes usar una herramienta, pide a otra persona un borrador rápido, con prisa y sin diccionario, y aplica el mismo cotejo.

### Variante en pareja

Una persona coteja y la otra lee solo en español, sin comentar entre sí. Al final reúnen las listas y marcan qué vio cada una. Después cambien de papel con otro fragmento. Lo que interesa es comprobar con sus propios ojos qué clase de fallo atrapa cada lectura y cuál se les escapó a ambos; para esto último, vuelvan juntos sobre las frases con negaciones y cifras. Anoten también cuánto tardó cada pasada, porque esas dos cifras son las que permiten presupuestar un encargo sin adivinar.

### Entregables que otra persona pueda seguir

Nombra los archivos con la fecha y la etapa, de modo que nadie confunda el borrador con la versión aprobada. Coloca al principio de `flujo-traduccion.md` un resumen de diez líneas: texto de partida, lengua, herramienta y fecha, nivel de revisión acordado, número de errores críticos hallados, consultas abiertas y nombre de quien aprueba. Después, el detalle. Pide a alguien que no participó que localice en tus archivos una corrección concreta y explique por qué se hizo. Si tarda más de dos minutos o no lo consigue, al registro le falta un identificador de segmento o un motivo.

Protege esos archivos como protegerías el manuscrito. Contienen el texto completo en dos lenguas y a veces las respuestas privadas de la autora. Acuerda cuánto tiempo se conservan, dónde y quién puede abrirlos, y borra las copias de trabajo que hayas dejado en servicios externos si sus condiciones lo permiten, anotando cuándo lo hiciste y qué no pudiste borrar.

### Variante para dos variedades del español

Toma el mismo párrafo aprobado y adáptalo para lectores de otra región. Marca qué cambia (nombres de plantas, tratamiento, verbos cotidianos) y qué no. Comprueba cada término con una persona de esa variedad o con una obra que indique su uso. Verás que una sola versión «neutra» suele sonar ajena en todas partes y que la decisión sobre la variedad debe estar en el encargo desde el principio. Entrega la adaptación como archivo aparte, con su propia fecha y la lista de cambios, para que la versión aprobada siga siendo reconocible y nadie mezcle ambas al maquetar o al corregir pruebas. Si la editorial publica en varios países, acuerden además cuál de las dos es la de referencia para futuras correcciones.

### Cómo saber si tu cotejo fue suficiente

Elige al azar tres bloques que diste por buenos y cotéjalos otra vez, empezando por la última frase. Invertir el orden rompe la inercia de la historia y obliga a mirar cada oración por separado. Si aparece algo crítico o grave, el problema no está en esos bloques sino en el método, y conviene repasar el capítulo completo con la categoría que falló en mente. Si no aparece nada, anótalo con modestia: es una muestra, no una garantía. Deja escrito también qué partes revisó una segunda persona y cuáles solo tú, para que quien decida publicar conozca el alcance real de la revisión.

## Ejercicios

### 1. Caza de negaciones

En una página en la lengua de origen, marca todas las negaciones, condiciones y límites y comprueba cómo quedan en el borrador.

**Criterio de aceptación:** tabla con cada marca y su equivalente. **Pista:** *un-*, *-less*, *hardly* y *few* también niegan o limitan.

### 2. Obligación, consejo, permiso

Traduce tres frases con *must*, *should* y *may* y compara con el borrador.

**Criterio:** la diferencia se conserva en español. **Solución comentada:** «debe», «conviene» o «debería», y «puede» son puntos de partida; el contexto manda.

### 3. Los calcos

Lee un borrador sin el original y marca diez calcos.

**Criterio:** cada uno con una alternativa y la comprobación contra el original de que no cambia el sentido. **Pista:** mira posesivos, gerundios y pasivas.

### 4. ¿Corregir o rehacer?

Elige un párrafo difícil. Corrígelo diez minutos y tradúcelo desde cero otros diez.

**Criterio:** comparas fidelidad, naturalidad y voz con ejemplos. **Pista:** hazlo en dos días distintos para que la primera versión no dicte la segunda.

### 5. Siembra

Introduce en una copia del borrador una negación invertida, una cifra cambiada y un párrafo borrado. Que otra persona revise.

**Criterio:** informas qué detectó y con qué método. **Solución comentada:** si solo leyó en español, lo normal es que se le escape al menos uno de los tres; anota lo que ocurra sin generalizar.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Revisar solo el texto en español | Fluidez engañosa | Cotejo obligatorio con original primero |
| Falta un párrafo o una viñeta | Omisión silenciosa | Contar elementos antes de leer |
| Terminología cambiante | Bloques generados por separado | Glosario y búsqueda final |
| Texto correcto y sin voz | Se corrige palabra a palabra | Reescribir desde el sentido y volver a cotejar |
| Resolver dudas preguntando a la herramienta | Rapidez | Consultar a la autora o a fuentes |
| No declarar porque hubo revisión | Creer que la revisión cambia el origen | Seguir la regla aplicable |
| Plazo calculado sobre la generación | Se ve solo el borrador | Medir la revisión con una muestra |

El error más grave es revisar sin original, porque es indetectable para quien lo comete: la versión queda bonita y el daño está dentro. Si alguien te pide «una lectura rápida del borrador», acuerda qué significa y deja por escrito que no se cotejó.

El segundo es no contar. Cuesta dos minutos y evita publicar un libro al que le falta una advertencia.

### Lo que Paula deja por escrito para el equipo

Terminado el capítulo, Paula redacta una página con las reglas que ese texto le enseñó. El recuento de párrafos, viñetas y cifras va antes que cualquier lectura. Las frases con negaciones, condiciones y verbos de obligación se marcan en el original con color antes de generar nada, para que el cotejo no dependa de la atención del momento. Las dudas sobre nombres de plantas se resuelven con el nombre científico y una fuente, no con la primera equivalencia que aparezca. La lectura en español se hace otro día. Y quien apruebe firma sabiendo qué se revisó.

Añade una advertencia que no es técnica. Cuando el borrador sale bien, da pereza cotejar, y el capítulo de los esquejes salió muy bien salvo en la frase que mandaba lo contrario. Por eso el cotejo no depende de la impresión que deje la primera lectura: se hace siempre que alguien vaya a actuar según el texto.

La página incluye también cuánto tardó cada paso. No para exigir el mismo ritmo a otra persona, sino para que la próxima conversación sobre plazos empiece con horas medidas y no con la duración de la generación, que es la única cifra que todos ven y la que menos dice del trabajo que queda.

## Autoevaluación

**1. ¿Por qué se lee primero el original al cotejar?**

<details><summary>Respuesta</summary>

Para que la frase española, fluida, no fije de antemano lo que se cree que dice el original.

</details>

**2. ¿Qué errores no puede ver la lectura monolingüe?**

<details><summary>Respuesta</summary>

Omisiones y cambios de sentido que producen frases correctas: negaciones perdidas, cifras, modalidad, párrafos ausentes.

</details>

**3. ¿Qué hay que comprobar antes de generar?**

<details><summary>Respuesta</summary>

Derechos para traducir, permiso y condiciones para enviar el texto, y el encargo.

</details>

**4. ¿Por qué guardar el borrador intacto?**

<details><summary>Respuesta</summary>

Permite ver qué se cambió, auditar, medir el trabajo y declarar con exactitud.

</details>

**5. ¿Cuándo conviene retraducir?**

<details><summary>Respuesta</summary>

Cuando la estructura de la frase está mal planteada y los retoques producen un híbrido, o cuando la voz importa y el borrador la aplana.

</details>

**6. ¿Qué dice la política de KDP consultada sobre traducciones automáticas revisadas?**

<details><summary>Respuesta</summary>

Que las traducciones creadas por herramientas de IA son contenido generado y deben informarse, aunque se editen después. Conviene verificar su vigencia.

</details>

**7. ¿Qué haces con una aparente contradicción del original?**

<details><summary>Respuesta</summary>

Consultar a la autora o editorial de origen, anotar la respuesta y no resolverla en silencio.

</details>

**8. ¿Por qué se vuelve a cotejar lo reescrito?**

<details><summary>Respuesta</summary>

Porque al buscar naturalidad se pueden perder datos o matices.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Traducción automática | machine translation | Traducción producida por un sistema sin intervención humana en la generación. |
| Posedición | post-editing | Revisión y corrección humana de un borrador automático. |
| Cotejo | bilingual review | Comparación de la traducción con el original segmento a segmento. |
| Lectura monolingüe | monolingual review | Revisión de la traducción sin mirar el original. |
| Segmento | segment | Unidad de texto que se compara, normalmente frase o párrafo. |
| Calco | calque | Estructura o sentido copiado de otra lengua de forma impropia. |
| Modalidad | modality | Expresión de obligación, consejo, permiso o posibilidad. |
| Encargo | translation brief | Instrucciones sobre función, lector, variedad y plazos. |
| Lengua de llegada | target language | Lengua a la que se traduce. |

## Evidencia y criterio de aceptación

El artefacto es `flujo-traduccion.md`: el flujo documentado de un capítulo traducido con borrador, cotejo, correcciones y declaración.

Lista de verificación:

- Constan derechos, permiso y encargo.
- El borrador se conserva sin editar.
- Hay recuento de elementos en ambas versiones.
- El cotejo registra tipo y gravedad.
- La lectura en español fue una pasada separada.
- La declaración dice herramienta, alcance de la revisión y responsable.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Cotejo | Parcial o no declarado | Completo y registrado | Con siembra o segunda persona en lo crítico |
| Lengua | Calcos frecuentes | Texto natural | Voz del original reconocible |
| Trazabilidad | Solo versión final | Todas las versiones | Permite reconstruir cada decisión |

## Límites

Este flujo sirve para textos informativos y prácticos cuando hay revisión competente. No es adecuado sin dominio de ambas lenguas, con material confidencial que no pueda salir, ni como vía para publicar en un idioma que nadie del equipo lee. En textos médicos, legales o de seguridad se requiere además revisión especializada.

La calidad varía mucho entre pares de lenguas, variedades y materias, y cambia con las versiones de las herramientas. Una prueba de hoy no garantiza nada dentro de unos meses.

Hay un debate real sobre las condiciones de trabajo y de remuneración de la posedición y sobre los textos con que se entrenan los sistemas. En accesibilidad, traduce también textos alternativos y comprueba que las tablas sigan siendo legibles.

### ¿La retrotraducción sirve de control?

Traducir de vuelta puede llamar la atención sobre algunas diferencias, y no prueba fidelidad: un error puede deshacerse en el camino de vuelta. No sustituye al cotejo.

### ¿Puedo publicar el borrador con un aviso?

El aviso no repara una instrucción invertida. Si el lector puede sufrir un daño o una pérdida, no se publica sin revisar.

## Fuentes

- Amazon Kindle Direct Publishing, ayuda «Content Guidelines», sección sobre contenido de inteligencia artificial. Qué respalda: que las traducciones creadas por IA se tratan como contenido generado que se informa (oficial, consultada el 2026-12-26).
- ISO 18587, servicios de traducción: posedición de traducción automática. Qué respalda: que existen requisitos normalizados para la posedición (sugerida, no consultada en esta versión).
- ISO 17100, requisitos para servicios de traducción. Qué respalda: la revisión por una segunda persona como práctica del servicio (sugerida, no consultada en esta versión).
- Umberto Eco, *Decir casi lo mismo*. Qué respalda: la traducción como negociación de sentido y efecto (sugerida, no consultada en esta versión).
- Convenio de Berna para la Protección de las Obras Literarias y Artísticas. Qué respalda: el derecho de autorizar traducciones (sugerida, no consultada en esta versión).
- UNESCO, Recomendación sobre la ética de la inteligencia artificial, 2021. Qué respalda: supervisión humana y diversidad lingüística (oficial, consultada el 2026-12-26).

## Conexiones y siguiente paso

Los fundamentos están en Localización, traducción e internacionalización, en especial Traducción con IA: límites y revisión humana y Revisión de traducción y cotejo. El registro continúa en Registro de procedencia de intervenciones y la declaración en Políticas de plataformas sobre IA.

El siguiente paso es Imagen y portada con IA. Pasas del texto a lo visual, donde no hay original con el que cotejar y los errores, como una mano imposible o una letra deforme, conviven con preguntas de derechos.

---

<div align="center">

**[← Clase 32.09](../../32/09/README.md) · [📘 Bloque 32](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 32.11 →](../../32/11/README.md)**

[⏮ Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [Bloque 33 ⏭](../../../partes/33-investigacion-y-documentacion.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
