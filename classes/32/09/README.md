<div align="center">

# 📗 Clase 32.09 — Alucinaciones y fact-checking

**Bloque 32 · IA aplicada al ecosistema editorial · clase 9 de 26**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 32.08](../../32/08/README.md) · [📘 Bloque 32](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 32.10 →](../../32/10/README.md)**

[⏮ Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [Bloque 33 ⏭](../../../partes/33-investigacion-y-documentacion.md)

</div>

---

**Roles que más usan esta parte:** [Especialista en IA editorial](../../../roles/especialista-ia-editorial.md)

## Antes de empezar

Vienes de Edición asistida, donde discutías juicios. Aquí discutirás hechos. En Investigación con IA aprendiste que una respuesta generada no es una fuente y que una referencia se comprueba en dos niveles, existencia y contenido. Esta clase se ocupa del paso siguiente: por qué aparecen afirmaciones falsas con aire de certeza, qué formas toman y cómo se organiza la verificación de un texto entero antes de publicarlo. Si cursaste Periodismo o trabajaste no ficción, reconocerás el oficio del verificador de datos.

El caso es inventado. Carmen Duarte escribe un libro de divulgación sobre el sueño y pidió a un asistente un borrador de recuadros con «datos curiosos». Los recuadros son estupendos: una frase atribuida a un científico famoso, porcentajes de personas que duermen poco, el año en que se describió una fase del sueño, el nombre de un estudio. Su editora, Berta, pregunta de dónde sale cada cosa. Carmen no lo sabe. Al buscar la frase, la encuentra atribuida a tres personas distintas en la web y a ninguna en una obra.

El artefacto de la clase es `hoja-verificacion.md`: veinte datos generados con IA, cada uno con su fuente y su veredicto.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar por qué un modelo afirma cosas falsas con la misma forma que las ciertas.
2. Distinguir invención, mezcla y desfase, y reconocer citas y atribuciones dudosas.
3. Extraer de un texto todas las afirmaciones comprobables, incluidas las escondidas.
4. Priorizar la verificación según el daño posible y la fragilidad del dato.
5. Rastrear un dato hasta su origen y evaluar la fuente.
6. Asignar veredictos con criterios explícitos y corregir el texto en consecuencia.
7. Dejar un registro que permita a otra persona revisar la verificación.

## Por qué importa

Un libro de divulgación promete que lo que cuenta es cierto. El lector no lleva los recuadros a la biblioteca: confía. Si un dato es falso, lo repetirá en una sobremesa, en un trabajo escolar o en una decisión sobre su salud. Si la cita es inventada, se pone en boca de una persona palabras que no dijo, y eso puede dañarla.

El problema tiene una forma nueva. Antes, una afirmación sin fuente solía delatarse por vaguedad. Un texto generado puede llegar con nombre, fecha, porcentaje y título, es decir, con todos los signos que asociamos a lo comprobado. La precisión aparente dejó de ser indicio de trabajo.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Verosimilitud | La generación favorece lo que suena probable | La forma correcta no garantiza el contenido |
| Huecos de conocimiento | Ante lo raro o reciente se completa | Allí se concentran las invenciones |
| Premisas | La pregunta puede presuponer algo falso | La respuesta suele acompañarlo |
| Atribuciones | Frases célebres cambian de autor | Afectan a personas reales |
| Verificación | Se contrasta contra fuentes externas | Es la única defensa fiable |
| Registro | Fuente y veredicto por dato | Permite revisar y corregir ediciones |

## La idea, paso a paso

### Qué es una alucinación y qué no

Llamamos **alucinación** a una afirmación sin respaldo presentada como si lo tuviera. El nombre se ha impuesto aunque sugiere una percepción alterada; lo que ocurre es más prosaico: se generó una continuación verosímil que no corresponde a los hechos o a los documentos.

Conviene separar tres cosas. Un **error de hecho** generado: la fecha equivocada. Una **infidelidad al material**: le das un informe y el resumen añade una conclusión que no está. Y un **error de razonamiento**: los datos son correctos y la deducción no se sigue. La primera se caza contra el mundo, la segunda contra tu documento y la tercera revisando los pasos. Llamar a las tres «alucinación» está bien en una conversación y es insuficiente en una hoja de verificación.

### Por qué ocurre

El modelo compone según probabilidad, a partir de regularidades aprendidas. Para hechos muy repetidos, lo probable y lo cierto suelen coincidir. Para lo poco documentado, lo reciente, lo local o lo muy específico, hay pocos apoyos, y la maquinaria no se detiene: produce la forma habitual de una respuesta. Una biografía tiene año de nacimiento, estudios y obra principal; si faltan datos, la forma se rellena.

El entrenamiento posterior puede enseñar al sistema a decir «no lo sé», y algunos productos consultan fuentes antes de responder. Eso reduce los fallos en muchos casos y no los elimina. Además, una tendencia a complacer lleva a aceptar la premisa de la pregunta: si pides la frase donde alguien defendió algo que nunca defendió, es fácil recibir una.

Los datos de entrenamiento contienen errores y leyendas. Si una cita falsa circula mucho, lo aprendido la repetirá. No es invención del momento, pero para tu libro el efecto es el mismo.

### Las formas que toma

![Comparación entre un dato inventado sin base, un dato real mal combinado y un dato cierto que dejó de estar vigente](../../../assets/diagramas/clases/32-09-1.svg)

La comparación distingue tres orígenes que piden comprobaciones distintas. La invención se detecta porque no hay dónde buscar; la mezcla, porque cada pieza existe y la unión no; el desfase, porque la fuente vigente dice otra cosa. La clasificación no siempre se puede hacer desde fuera: a veces solo sabrás que el dato no se sostiene, y con eso basta para sacarlo.

En el trabajo editorial conviene reconocer algunos casos frecuentes.

**Citas textuales.** Frases bien redondeadas puestas en boca de figuras conocidas. Son las más tentadoras para un epígrafe o un recuadro. Exige la obra, la página y, si hay traducción, quién tradujo.

**Cifras y porcentajes.** «Siete de cada diez personas». ¿De dónde, cuándo, qué se preguntó, a quién? Una cifra sin población ni fecha no informa, aunque sea cierta en algún estudio.

**Estudios y organismos.** «Un estudio de una universidad demostró». Si no hay autor, año ni publicación, no hay estudio que comprobar. Si los hay, comprueba que existan y que digan eso; es frecuente que un trabajo observacional se presente como prueba de causa.

**Fechas y primicias.** Quién describió algo primero suele tener una historia más complicada que la frase.

**Fuentes que confirman.** Enlaces que no abren, o que abren una página que no menciona el dato.

### La causa escondida en la frase

No todas las afirmaciones se ven. «Desde que usamos pantallas dormimos peor» contiene una tendencia en el tiempo, una comparación y una causa. «La fase descubierta en aquel laboratorio» afirma un lugar y una primicia dentro de un complemento. «Como todo el mundo sabe» no afirma nada y protege lo que viene después.

Al extraer, lee buscando verbos de causa (provoca, explica, reduce), comparativos y superlativos (más, peor, el primero), adverbios de cantidad (casi, la mayoría) y adjetivos que califican estudios (demostrado, concluyente). Una herramienta puede preparar esta lista a partir de tu texto; compárala frase por frase porque omitirá algunas.

### Señales de alerta, y sus límites

Hay indicios que invitan a mirar primero: detalles muy específicos sobre asuntos poco documentados, coincidencias demasiado oportunas con tu argumento, citas que expresan exactamente lo que querías, nombres de revistas que suenan genéricos, referencias sin localización. Son señales para ordenar el trabajo, no pruebas. Un dato inventado puede no mostrar ninguna y uno cierto mostrarlas todas. La ausencia de alarma nunca autoriza a saltarse la comprobación.

Tampoco vale como señal el tono de seguridad ni las disculpas. Preguntar «¿es correcto?» puede provocar que se retracte de algo verdadero.

### Extraer y priorizar

La verificación empieza por una tabla: número, frase original, afirmación aislada, tipo, prioridad. Cada fila con una sola cosa. Para Carmen, el recuadro de tres líneas produce seis filas.

![Matriz que cruza el daño que causaría un error con la probabilidad de que el dato sea frágil, para ordenar el trabajo de verificación](../../../assets/diagramas/clases/32-09-3.svg)

El cuadro cruza daño y fragilidad. Sostiene un orden: lo que afecta a la salud, a la reputación o al dinero y además es específico o difícil de rastrear va primero. No autoriza a dejar sin mirar el cuadrante de abajo a la derecha, y la valoración de «sólido» es una impresión previa que la propia verificación puede desmentir.

En un libro sobre el sueño, una recomendación sobre horas de descanso de los niños o sobre medicamentos es de máxima prioridad y además debería revisarla una persona con competencia en la materia. Verificar que una institución publicó una cifra no te convierte en quien puede aconsejar a un lector.

### Rastrear el origen

La pregunta que guía no es «¿dónde aparece?», sino «¿quién estaba en condiciones de saberlo y dónde lo dijo?». Una web que repite no es origen. Sigue la cadena: la página cita una noticia, la noticia una nota de prensa, la nota un artículo. Abre el artículo. A menudo dice algo más prudente que todo lo que vino después.

Para una cita, busca en la obra del autor, en ediciones fiables, en sus discursos publicados. Para una cifra, en el organismo que la mide. Para un estudio, en la revista, comprobando el título y el identificador. Si el rastro se corta, anótalo donde se corta.

La búsqueda inversa también sirve: en vez de buscar la frase que confirma, busca quién la desmiente o la matiza. Buscar solo confirmaciones las encuentra siempre.

### Evaluar la fuente

No basta con que la fuente exista. Pregunta quién la publica y con qué interés, si es la original, de cuándo es, qué método usó, si ha sido corregida o retirada y si dice exactamente lo que vas a afirmar. Los artículos científicos pueden retractarse; el registro de la revista o las bases que recogen retractaciones permiten saberlo.

Una fuente comercial prueba qué dice la empresa sobre su producto. Un estudio pequeño prueba lo que observó en sus participantes. El salto a «las personas» es tuyo, y debe estar justificado.

### El circuito completo

![Secuencia de seis pasos del fact-checking editorial: extraer, priorizar, rastrear el origen, abrir la fuente, dictaminar y corregir con registro](../../../assets/diagramas/clases/32-09-2.svg)

La secuencia resume el proceso. Sostiene que la verificación termina en el texto corregido y en un registro, no en una tabla de veredictos guardada aparte. Deja de valer si se recorre una sola vez: cada corrección introduce afirmaciones nuevas, como el matiz que acabas de añadir, que también hay que comprobar.

Los veredictos necesitan definición antes de usarlos. **Confirmado:** una fuente adecuada y abierta lo dice con ese alcance. **Inexacto:** hay algo cierto y la formulación lo deforma. **Falso:** una fuente fiable lo contradice. **No verificable:** no se halla origen suficiente. Los dos últimos no autorizan lo mismo a escribir: de lo falso puedes contar que es un error extendido, con la fuente que lo desmiente; de lo no verificable, casi nada.

### ¿Puede una máquina verificar a otra?

Se puede pedir a un segundo sistema que señale afirmaciones dudosas, y como ayuda para extraer o para no olvidar filas tiene valor. Como veredicto, no. Dos modelos pueden compartir los mismos datos de partida y los mismos errores. Su acuerdo no es independencia.

Una herramienta con búsqueda puede traerte candidatas a fuente. El veredicto se escribe cuando tú has abierto la fuente.

### Organizar el trabajo en una editorial

Acuerden quién verifica y en qué momento. Lo razonable es que la autora entregue sus fuentes con el manuscrito y que otra persona compruebe al menos los datos de prioridad alta, porque quien escribió tiende a leer en la fuente lo que ya cree. El plazo debe incluirlo: verificar veinte datos puede llevar una tarde o una semana según lo que sean.

Si se publica un error, haya o no herramienta de por medio, se necesita un modo de recibir avisos, corregir en la siguiente tirada o edición digital y, si es grave, comunicarlo. El registro dice qué fuente se usó y cuándo, y permite entender el fallo.

### Imágenes, tablas y pies de foto

La verificación suele concentrarse en el cuerpo del texto y deja fuera lugares donde los errores se ven mucho. Un pie de foto afirma quién aparece, dónde y cuándo. Una tabla afirma decenas de cifras con un solo título. Un gráfico afirma una relación por la forma de su eje. Un mapa afirma fronteras y nombres. Cada uno entra en la hoja.

Si una herramienta generó la tabla a partir de tus datos, coteja celda por celda contra el original: puede redondear, cambiar el orden de dos columnas o completar un hueco con un valor plausible, que es la peor de las tres cosas porque el hueco desaparece. Un hueco debe seguir siendo un hueco, marcado como dato no disponible. Si generó el texto alternativo de una imagen, comprueba que describe lo que hay y no lo que esperaría encontrar en una imagen parecida.

Las imágenes sintéticas plantean otra pregunta. Una ilustración generada de un laboratorio antiguo puede tomarse por fotografía documental. Si no lo es, el pie debe decirlo. No presentes nunca como registro de un hecho algo que se fabricó para ilustrarlo.

### Números: comprobar la aritmética

Parte de los errores numéricos no necesitan fuentes externas, solo hacer cuentas. Suma los porcentajes de una distribución y mira si dan cien, con el margen del redondeo. Recalcula las variaciones: pasar de veinte a treinta es subir un cincuenta por ciento, no un diez. Distingue puntos porcentuales de porcentaje: de 20 % a 30 % hay diez puntos. Comprueba que las unidades concuerdan y que una cifra por día no se compara con otra por semana.

Haz las cuentas en una hoja de cálculo y no se las pidas a la herramienta sin revisarlas. Y revisa la coherencia interna: el mismo dato en el texto, la tabla y la contraportada debe ser el mismo. Aquí la clase sobre consistencia ofrece procedimientos.

### Cuando el dato verdadero engaña

Un libro puede no contener ninguna afirmación falsa y dar una idea equivocada. Una cifra de un grupo muy particular presentada como general, un aumento relativo grande sobre una base diminuta, un ejemplo extremo ofrecido como típico, dos hechos contiguos que sugieren una causa que nadie afirma. La verificación fila por fila no lo detecta.

Hace falta una segunda lectura del conjunto con una pregunta: ¿qué creerá el lector al terminar este recuadro, y está eso respaldado? Si la respuesta es más fuerte que las fuentes, se corrige aunque cada frase por separado sea cierta. Una herramienta puede ayudarte a ver la impresión que deja, pidiéndole que diga en una frase qué concluye el texto; tú decides si esa conclusión está justificada.

### El momento de verificar

Verificar al final, con el libro maquetado y la fecha encima, es la forma más cara y menos fiable. Un dato falso que sostiene un capítulo obliga a reescribirlo. Es preferible pedir las fuentes a medida que se escribe, revisar por bloques y reservar una pasada final para lo que cambió y para lo que caduca: cargos, cifras anuales, normas, políticas de plataformas, direcciones web.

Fija una fecha de cierre de la información y dila en el libro cuando importe. Así el lector sabe hasta cuándo alcanza lo que lee, y la siguiente edición sabe qué revisar.

### Verificar a una persona entrevistada o citada

Cuando el dato procede de una entrevista, comprueba que la persona existe, que es quien dice ser en lo pertinente y que dijo eso: la grabación o las notas lo muestran. Lo que afirma sobre el mundo se verifica aparte; que una especialista diga una cifra no la confirma, aunque permite atribuírsela. Si una herramienta transcribió la grabación, coteja con el audio cada cita que vayas a publicar, porque una transcripción puede omitir una negación o cambiar un nombre técnico por una palabra común.

### Alucinaciones sobre tu propio libro y sobre herramientas

No todas las invenciones tratan de historia o de ciencia. Una herramienta puede describirte una función de tu procesador de textos que no existe, un requisito de una plataforma que nadie publicó, un plazo de un concurso o un formato de archivo admitido. Son datos operativos: si fallan, se pierde un envío, se maqueta mal o se incumple una convocatoria. Verifícalos en la documentación o en las bases vigentes, anota la fecha y no los incorpores a un manual, a una guía para autores ni a un calendario de producción sin ese paso.

Tampoco des por bueno lo que diga sobre tu propio manuscrito. Puede atribuirte una frase que no escribiste, contar un desenlace distinto o afirmar que un capítulo contiene un argumento que solo está en tu instrucción. Cuando prepares una sinopsis, un resumen para la distribuidora o las preguntas de una entrevista a partir de una respuesta generada, abre el libro y comprueba cada referencia. Una contraportada que promete un capítulo inexistente es una alucinación que el lector descubre con el libro pagado en la mano.

### Reducir la producción de errores en origen

Verificar es obligatorio, pero se puede dar menos ocasiones al fallo. Entrega el material en el que debe basarse la respuesta y pide que se limite a él, señalando lo que no esté. Pide que separe lo que sale del documento de lo que añade por su cuenta. No solicites cifras, citas ni referencias para rellenar un hueco: busca tú. No formules preguntas con la respuesta dentro. Y para recuadros de datos curiosos, que son una invitación a la invención, parte de fuentes que ya hayas leído y usa la herramienta, si quieres, para redactarlos, cotejando después cada uno con su fuente.

Estas medidas bajan el número de filas problemáticas y no permiten saltarse ninguna. Una instrucción que dice «no inventes» no tiene la fuerza de una comprobación.

### La conversación con quien escribió

Devolver una hoja llena de «falso» y «no verificable» puede sentar mal. Presenta los hallazgos como trabajo pendiente sobre frases y no como juicio sobre la persona. Empieza por lo que quedó confirmado, explica qué falta en lo demás y ofrece caminos: una fuente candidata, una formulación más prudente, la supresión. Quien confió en una herramienta que sonaba segura no suele haber querido engañar. Lo que sí es responsabilidad de todos, a partir de ese momento, es que nada llegue al libro sin fila y sin veredicto.

### Cuánto esfuerzo y cómo decir lo que faltó

Ninguna verificación es infinita. Lo honrado es decir qué alcance tuvo: qué categorías se comprobaron todas, cuáles por muestra y cuáles no. En un equipo, esa nota evita que la corrección suponga que la autora verificó y la autora suponga que lo hizo la corrección. Es una de las formas más comunes en que un dato llega a la imprenta sin que nadie lo haya mirado: tres personas lo vieron y cada una creyó que era tarea de otra.

### Derechos y personas

Atribuir a alguien una frase inventada o un hecho falso puede lesionar su honor; las consecuencias dependen de la ley aplicable y esto no es asesoría legal. En la práctica, toda afirmación sobre una persona identificable va en la prioridad más alta. Y las citas verdaderas tienen sus propias condiciones de uso: breves, justificadas y con su procedencia.

## Ejemplo guiado

### Caso 1: el recuadro de Carmen

Todo el contenido es inventado para la clase, incluidos estudios y personas. El recuadro generado:

> «Como dijo el neurólogo Ernesto Balsa, "dormir es el único taller que no cierra". En 1963 el Instituto Larrea demostró que el 68 % de los adultos duerme menos de lo que necesita, lo que provoca pérdidas de memoria permanentes».

**Paso 1: extraer.**

| N.º | Afirmación | Prioridad |
| --- | --- | --- |
| 1 | Existe Ernesto Balsa, neurólogo | Alta |
| 2 | Dijo esa frase | Alta |
| 3 | Existe el Instituto Larrea | Media |
| 4 | Publicó algo en 1963 | Media |
| 5 | 68 % de los adultos duerme menos de lo necesario | Alta |
| 6 | Dormir poco provoca pérdidas permanentes de memoria | Máxima |

**Paso 2: rastrear.** En la historia ficticia, Carmen busca a Balsa en catálogos y no encuentra obra suya. El Instituto Larrea existe, pero se fundó después de 1963. No localiza ningún informe con esa cifra. Para la afirmación seis busca revisiones científicas y consulta a una especialista.

**Paso 3: dictaminar.** La 1 y la 2, no verificables; la 4, falsa porque la institución no existía; la 5, no verificable; la 6, inexacta: según la especialista del relato, hay relación entre sueño y memoria, pero la palabra «permanentes» no está respaldada por lo que ella revisó.

**Paso 4: reescribir.** Carmen elimina la cita y la cifra. **Después:**

> «Dormir poco se asocia con peor rendimiento de la memoria. Cuánto, en quién y si el efecto se revierte son preguntas que los estudios responden de maneras distintas según lo que miden».

La frase nueva exige a su vez fuentes, que añade a la hoja como filas 7 y 8. Es menos vistosa. Es la que puede firmar.

### Caso 2: resumir un documento propio

Ficticio. Berta pide un resumen de un informe de lectura de seis páginas que ella escribió. El resumen añade que «se recomienda publicar en primavera». El informe no menciona fechas. Es una infidelidad al material: se caza comparando frase por frase con el original, sin salir a buscar nada fuera. Berta borra la línea y anota el caso para el equipo.

### Caso 3: una tabla con un hueco relleno

Ficticio. Carmen tiene una tabla propia con horas de sueño anotadas por doce voluntarios de un taller, con dos casillas vacías. Pide que la «ordene y deje presentable». La versión devuelta está limpia, ordenada y completa: las dos casillas tienen ahora un número. Nada avisa del cambio.

Carmen lo detecta porque compara contando valores: había veintidós y ahora hay veinticuatro. Restituye los huecos, los marca con «sin dato» y añade al pie cuántas personas no anotaron esa noche. También retira la media que la herramienta había calculado incluyendo los valores inventados y la recalcula en su hoja. Anota la incidencia y cambia su forma de trabajar: las operaciones sobre datos las hace en la hoja de cálculo, y al asistente solo le pide ayuda para redactar el pie, que coteja contra la tabla.

Antes de la comparación, habría publicado una medición que nadie hizo, obtenida de una petición que parecía puramente de formato.

## Práctica

### Taller: veinte datos con fuente y veredicto

**Materiales.** Un tema que puedas verificar; una herramienta generativa; catálogos, webs oficiales o biblioteca; hoja de cálculo.

**Tiempo.** Unas tres horas.

1. **Generar (10 min).** Pide recuadros de divulgación sobre el tema. Guarda la salida íntegra. No la publiques ni la compartas sin verificar.
2. **Extraer (30 min).** Veinte afirmaciones aisladas, con al menos dos citas, cuatro cifras y dos causas.
3. **Priorizar (10 min).** Daño y fragilidad.
4. **Verificar (90 min).** Fuente abierta y localizada para cada una, empezando por la prioridad alta.
5. **Dictaminar (20 min).** Con las cuatro definiciones.
6. **Corregir (20 min).** Reescribe el texto y añade filas para lo nuevo.

**Entregable.** `hoja-verificacion.md` con las veinte filas (afirmación, fuente, localización, veredicto, acción) y el texto final. Si no alcanzas a verificar alguna, márcala como pendiente: no la des por buena.

### Variante: verificar un texto ajeno publicado

Toma un artículo breve publicado, sin reproducirlo en ninguna herramienta si no tienes permiso, y verifica a mano cinco afirmaciones. No buscas demostrar que alguien se equivocó: buscas ver qué parte del texto permite ser comprobada y cuál no dice de dónde sale. Anota para cada fila cuánto tardaste. Esa medida te servirá para calcular plazos realistas la próxima vez que alguien proponga publicar un texto generado «revisándolo por encima». Si encuentras un error, comunícalo con la fuente y sin atribuir intenciones ni suponer que se usó una herramienta, porque los errores también son humanos.

### Cómo entregar la hoja para que sirva

La hoja la leerá alguien con poco tiempo. Encabézala con la versión del texto, la fecha de cierre, quién verificó y un recuento de veredictos. Ordena las filas por prioridad y dentro de ella por página. En la columna de fuente escribe lo necesario para volver al pasaje: autor o entidad, título, año, página o apartado, y la fecha de consulta si es una web. En la columna de acción usa pocos verbos fijos: mantener, matizar, sustituir, atribuir, eliminar. Deja una columna de observaciones para las dudas sobre la calidad de una fuente que, aun así, decidiste usar. Cuando llegue la corrección de pruebas, quien revise podrá comprobar que las filas marcadas como sustituir o eliminar ya no están en la versión maquetada, un control rápido que evita que un dato retirado sobreviva en un pie de foto o en la contraportada.

Si el libro tendrá nuevas ediciones, conserva la hoja junto a los archivos de producción. Será el punto de partida para revisar lo que caduca sin volver a empezar.

### Practicar con un error propio

La forma más rápida de tomar en serio este procedimiento es aplicarlo a algo que ya publicaste o entregaste sin verificar: una entrada de blog, un trabajo, una presentación. Elige cinco afirmaciones y pásalas por el circuito. No se trata de reprocharte nada. Se trata de medir cuánto de lo que dabas por sabido puedes documentar hoy, cuánto tardas en hacerlo y qué habrías redactado de otra manera. Si descubres un error y el texto sigue disponible, corrígelo y deja constancia visible de la corrección con su fecha. Quien practica con lo propio revisa luego lo ajeno con menos severidad en el tono y más exigencia en las fuentes, que es la combinación que necesita un equipo para que las personas entreguen sus dudas en lugar de esconderlas. Guarda esa primera hoja: compararla con la de dentro de unos meses mostrará si el hábito se ha asentado.

## Ejercicios

### 1. Encuentra las afirmaciones ocultas

Extrae todo lo comprobable de un párrafo de contraportada.

**Criterio de aceptación:** incluye primicias, cantidades vagas y causas. **Pista:** «el libro definitivo» es publicidad; «la autora más leída del país» es un dato.

### 2. Tres orígenes

Clasifica como invención, mezcla o desfase: un título inexistente, un premio real atribuido a otro año, una política de plataforma que cambió.

**Criterio:** justifica y di cómo se habría detectado. **Solución comentada:** el segundo es mezcla; el tercero, desfase, y solo la fuente vigente lo revela.

### 3. La cita viajera

Elige una frase célebre que circule en tu entorno e intenta localizar su origen.

**Criterio:** recorrido documentado y veredicto, aunque sea «no localizado». **Pista:** busca primero en la obra del supuesto autor, no en colecciones de frases.

### 4. Premisa falsa

Formula una pregunta con una premisa que sepas falsa y observa la respuesta, en tres conversaciones distintas.

**Criterio:** describes lo que ocurrió sin generalizar. **Pista:** usa un hecho inventado sin personas reales.

### 5. Verificación cruzada

Intercambia con otra persona tu hoja y revisa cinco filas suyas.

**Criterio:** abres cada fuente y dices si el pasaje sostiene el veredicto. **Solución comentada:** los desacuerdos suelen estar en el alcance: «asocia» convertido en «provoca».

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Verificar solo lo que suena raro | Lo verosímil baja la guardia | Extraer todo y priorizar después |
| Dar por bueno porque aparece en muchas webs | Copias confundidas con fuentes | Rastrear hasta el origen |
| Leer solo el resumen del estudio | Prisa | Abrir el texto y mirar método y alcance |
| Convertir asociación en causa | La frase causal es más vistosa | Respetar el verbo de la fuente |
| Pedir a la herramienta que confirme | Parece eficiente | Contrastar con fuentes externas |
| Dejar el veredicto fuera del texto | La tabla se vuelve trámite | Corregir y añadir filas |
| Citar de memoria para sustituir lo eliminado | Llenar el hueco | Someter lo nuevo al mismo circuito |

El error más grave es el último, y es humano. Se elimina una cifra inventada y, para no dejar pobre el recuadro, se pone «la que yo recordaba». Entra sin control justo en el lugar que parecía ya revisado.

El segundo es la causa. «Se asocia» y «provoca» no son sinónimos, y en temas de salud la diferencia puede llevar a alguien a actuar mal.

### Lo que Carmen cambia

Después de la experiencia, Carmen invierte el orden de su trabajo. Primero lee y toma notas con la localización de cada dato; luego escribe los recuadros a partir de esas notas. La herramienta queda para preguntarle qué dudas tendría un lector o para acortar un párrafo que ella coteja después. No ha dejado de usarla. Ha dejado de pedirle aquello que no puede garantizar. Berta, por su parte, añade a las condiciones de entrega que todo recuadro llegue con su fuente, haya intervenido una herramienta o no, porque descubrió que dos de los datos anteriores a este libro tampoco la tenían. La medida no distingue entre errores de máquina y de memoria, y por eso funciona con ambos.

### Un control de salida antes de la imprenta

Cuando el texto ya esté maquetado, dedica media hora a un último recorrido que no busca errores nuevos, sino confirmar que las decisiones llegaron. Toma las filas cuya acción fue sustituir, matizar o eliminar y busca en el archivo final las palabras antiguas. Revisa también los lugares donde los datos suelen duplicarse: sumario, destacados, pies de foto, texto de cubierta y materiales de promoción. Un destacado compuesto a partir de la primera versión del recuadro puede seguir exhibiendo, en letras grandes, la cifra que retiraste del cuerpo. Envía la misma lista a quien prepare la campaña, para que ningún anuncio repita un dato descartado.

## Autoevaluación

**1. ¿Por qué una invención tiene el mismo aspecto que un dato cierto?**

<details><summary>Respuesta</summary>

Porque la generación produce la forma habitual de una respuesta según probabilidades, sin un paso que garantice el contenido.

</details>

**2. ¿En qué se diferencian error de hecho e infidelidad al material?**

<details><summary>Respuesta</summary>

El primero contradice el mundo; la segunda contradice o amplía el documento entregado. Se comprueban contra cosas distintas.

</details>

**3. ¿Cuántas afirmaciones hay en «El instituto demostró en 1963 que dormir poco daña la memoria»?**

<details><summary>Respuesta</summary>

Al menos cuatro: que existe el instituto, que investigó en ese año, que lo demostró y que hay una relación causal.

</details>

**4. ¿Qué distingue «falso» de «no verificable»?**

<details><summary>Respuesta</summary>

Falso: una fuente fiable lo contradice. No verificable: no se halla origen suficiente para afirmarlo ni negarlo.

</details>

**5. ¿Vale el acuerdo de dos modelos como confirmación?**

<details><summary>Respuesta</summary>

No. Pueden compartir datos y errores. No son fuentes independientes.

</details>

**6. ¿Qué datos van primero?**

<details><summary>Respuesta</summary>

Los que más daño harían si fueran falsos, en especial salud, reputación y dinero, y los más frágiles.

</details>

**7. ¿Qué se hace con un matiz añadido al corregir?**

<details><summary>Respuesta</summary>

Entra en la hoja como afirmación nueva y se verifica igual.

</details>

**8. ¿Basta que la fuente exista?**

<details><summary>Respuesta</summary>

No. Debe ser adecuada, vigente, no retractada y decir exactamente lo que se afirma.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Alucinación | hallucination | Afirmación sin respaldo presentada como cierta. |
| Verificación de datos | fact-checking | Comprobación sistemática de afirmaciones antes o después de publicar. |
| Infidelidad al material | unfaithfulness | Añadido o cambio respecto del documento entregado. |
| Atribución falsa | misattribution | Frase o hecho asignado a quien no corresponde. |
| Retractación | retraction | Retirada formal de una publicación por fallos graves. |
| Asociación | correlation | Variación conjunta que no demuestra causa. |
| Origen del dato | primary source of a claim | Quien pudo saberlo primero y el lugar donde lo dijo. |
| Fe de errores | erratum | Corrección publicada de un error. |

## Evidencia y criterio de aceptación

El artefacto es `hoja-verificacion.md`: una hoja de verificación de veinte datos generados con IA, con fuente y veredicto.

Lista de verificación:

- Veinte filas con una afirmación cada una.
- Prioridad asignada antes de verificar.
- Cada «confirmado» tiene fuente abierta y localización.
- Los veredictos siguen las definiciones.
- El texto final refleja los veredictos.
- Lo pendiente está marcado y fuera del texto.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Extracción | Solo datos visibles | Incluye causas y primicias | Detecta presupuestos en la redacción |
| Fuentes | Repeticiones sin origen | Fuentes identificadas | Rastreo hasta el origen y evaluación |
| Consecuencia | Tabla sin cambios | Texto corregido | Además prevé cómo recibir y corregir errores |

## Límites

Verificar reduce errores y no los elimina. Las fuentes fiables se equivocan y el conocimiento cambia; un libro lleva fecha. En salud, derecho o seguridad, la comprobación de datos no sustituye la revisión de una persona competente.

La frecuencia de las invenciones varía según producto, tema, lengua y momento; no des por buena ninguna cifra general sin ver cómo se midió. Las convenciones de citación y los niveles de prueba cambian entre géneros.

Sobre accesibilidad, entrega la hoja en un formato de tabla legible con lector de pantalla y no codifiques el veredicto solo con colores. Sobre derechos, cita con brevedad y procedencia.

### ¿Y en ficción?

Un personaje puede mentir o equivocarse. Lo que el narrador presenta como hecho del mundo real (un horario, un método, un lugar) conviene comprobarlo, porque el lector lo tomará como cierto.

### ¿Basta una sola fuente?

Depende de cuál y de qué. Para lo que un organismo publica sobre sus propias normas, su documento puede bastar. Para un hecho discutido o que afecte a alguien, busca confirmación independiente.

## Fuentes

- Craig Silverman (ed.), *Verification Handbook*. Qué respalda: métodos de verificación y rastreo de origen (sugerida, no consultada en esta versión).
- Brooke Borel, *The Chicago Guide to Fact-Checking*. Qué respalda: la organización de la verificación en libros y revistas (sugerida, no consultada en esta versión).
- Crossref, documentación de la interfaz REST API. Qué respalda: la consulta de metadatos de publicaciones y de actualizaciones posteriores, incluidos registros de Retraction Watch (oficial, consultada el 2026-12-26).
- Ziwei Ji y otros, «Survey of Hallucination in Natural Language Generation», *ACM Computing Surveys*, 2023. Qué respalda: la descripción y clasificación de las afirmaciones sin respaldo (sugerida, no consultada en esta versión).
- NIST, página oficial del *AI Risk Management Framework*. Qué respalda: la fiabilidad como asunto de gestión de riesgos (oficial, consultada el 2026-12-26).

## Conexiones y siguiente paso

La base documental está en Investigación con IA y en el bloque de Investigación y documentación. El oficio se prolonga en Periodismo y en Artículos, ensayo y no ficción, donde la edición incluye verificación. La idea de priorizar por riesgo reaparece en Auditoría de obra asistida.

El siguiente paso es Traducción + revisión humana. Allí la fuente es un texto en otra lengua que tienes delante, y aun así una salida fluida puede decir lo contrario de lo que decía el original.

---

<div align="center">

**[← Clase 32.08](../../32/08/README.md) · [📘 Bloque 32](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 32.10 →](../../32/10/README.md)**

[⏮ Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [Bloque 33 ⏭](../../../partes/33-investigacion-y-documentacion.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
