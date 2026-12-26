<div align="center">

# 📗 Clase 27.15 — Calidad de metadatos y auditoría

**Bloque 27 · Metadatos, identificadores y descubribilidad · clase 15 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 27.14](../../27/14/README.md) · [📘 Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 27.16 →](../../27/16/README.md)**

[⏮ Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [Bloque 28 ⏭](../../../partes/28-publicacion-cientifica-y-editorial-academica.md)

</div>

---

**Roles que más usan esta parte:** [Redactor/a y copywriter](../../../roles/redactor-copywriter.md) · [Indexador/a y documentalista](../../../roles/indexador-documentalista.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md) · [Especialista en metadatos e ONIX](../../../roles/especialista-metadatos-onix.md) · [Bibliotecario/a y catalogador/a](../../../roles/bibliotecario-catalogador.md)

## Antes de empezar

Has construido fichas para tiendas, para distribución y para bibliotecas. Sabes qué es un identificador, cómo se valida un dígito de control y cómo se describe un producto en ONIX. Todo eso respondía a la pregunta «¿cómo se hace un dato?». Ahora la pregunta es otra: «¿cómo sé que los datos que ya existen están bien?».

El caso es inventado. La distribuidora Norte Libros ha recibido tres reclamaciones en un mes: un libro que llegó con otro contenido del que decía la ficha, una preventa anunciada para una fecha que ya había pasado y una biblioteca que no encontró un título por el nombre de su autora. Inés Robledo, responsable de catálogo, administra algo más de dos mil fichas. No puede revisarlas todas esta semana. Tampoco puede contestar «creo que están bien».

Vas a producir `informe-auditoria.md`, un informe con la muestra revisada, los criterios, los errores hallados, sus causas probables y las acciones correctivas, con la hoja de revisión que lo respalda.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Definir criterios de calidad operativos para campos concretos, con ejemplos de cumplimiento y fallo.
2. Distinguir completitud, validez, exactitud, coherencia y actualidad, y saber cómo se comprueba cada una.
3. Elegir una muestra adecuada a la pregunta y explicar qué no permite concluir.
4. Registrar hallazgos de modo que otra persona pueda reproducirlos.
5. Calcular indicadores sencillos sin atribuirles más precisión de la que tienen.
6. Priorizar correcciones por gravedad y frecuencia y proponer una causa raíz.

La auditoría que aprenderás es modesta a propósito: se puede hacer con una hoja de cálculo y paciencia. Lo que la hace seria no es el instrumento, sino que cada afirmación se pueda comprobar.

## Por qué importa

Los errores de metadatos tienen una propiedad incómoda: casi nunca se ven desde dentro. Quien cargó la ficha la mira y reconoce lo que quiso escribir. El sistema la acepta porque el formato es correcto. El fallo aparece fuera, en la pantalla de un librero o en la búsqueda de un lector, y muchas veces nadie lo reporta: simplemente no compran o no encuentran.

Auditar es ir a buscar esos fallos antes de que los encuentre otro, y hacerlo de manera que la conclusión no dependa de la impresión de quien revisa. Además, una auditoría bien hecha cambia la conversación. «Las fichas están fatal» no permite decidir nada. «De cien fichas revisadas, dieciocho tenían la fecha contradictoria entre dos sistemas, y catorce de ellas provenían de la misma importación» permite actuar.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Criterios | Convierten la opinión en comprobación | Dos revisores llegan al mismo resultado |
| Muestra | Permite estimar sin mirar todo | Ahorra tiempo y limita conclusiones |
| Evidencia | Cada hallazgo apunta a una fuente | Hace corregible el error |
| Causa raíz | Sitúa el origen en un proceso | Evita que el fallo vuelva |
| Seguimiento | Se mide de nuevo | Comprueba que la corrección sirvió |

## La idea, paso a paso

### Calidad significa adecuada para un uso

Un dato no es bueno en abstracto. Es bueno para algo. El grosor del lomo es irrelevante para quien busca en un catálogo y decisivo para quien embala. La descripción de dos mil caracteres es útil en una tienda y sobra en un registro de almacén. Por eso la primera tarea de una auditoría es preguntar: ¿para qué se usan estos datos y quién sufre si fallan?

Con esa respuesta eliges los campos que revisarás y el nivel de exigencia. Inés responde que las reclamaciones vienen de tres usos: pedir el producto correcto, saber cuándo está disponible y encontrar el libro por su autoría. Su auditoría empezará por identificador, título, formato, fecha, disponibilidad y nombres. La materia y la descripción quedan para una segunda ronda, y lo dirá en el informe.

**Contraejemplo.** Auditar «todos los campos de todas las fichas» suena riguroso y suele terminar en una hoja inmensa que nadie lee. Lo importante queda enterrado entre comas sobrantes.

### Las dimensiones de la calidad

Conviene separar propiedades que se comprueban de modos distintos.

La **validez** pregunta si el valor tiene la forma permitida: un ISBN de trece dígitos con dígito de control correcto, una fecha que existe, un código que está en la lista. Se puede automatizar casi por completo.

La **completitud** pregunta si están los campos que el uso exige. Un campo vacío es visible; uno relleno con «sin datos», «ver web» o un punto es un vacío disfrazado, y hay que contarlo como tal.

La **coherencia** pregunta si los valores no se contradicen, dentro de una ficha y entre sistemas: dos fechas distintas, un formato electrónico con peso, una edición segunda sin fecha posterior a la primera.

La **exactitud** pregunta si el dato corresponde a la realidad. Exige mirar el libro, el archivo o el contrato. Una fecha puede ser válida, completa y coherente en todos los sistemas, y falsa, porque todos la copiaron del mismo error.

La **actualidad** pregunta si el dato sigue siendo cierto. La disponibilidad de ayer no es la de hoy.

![Cuatro niveles de comprobación desde la forma del dato hasta su correspondencia con el libro real](../../../assets/diagramas/clases/27-15-3.svg)

La figura apila cuatro de esas propiedades desde la que se comprueba con una regla hasta la que exige contrastar con el objeto. Sostiene que cada nivel superior cuesta más y aporta algo que los inferiores no pueden dar: una ficha puede superar los tres primeros y seguir siendo falsa. No vale como orden rígido de trabajo, porque a veces un fallo de exactitud se descubre antes por una reclamación que por una regla, y la actualidad atraviesa todas las capas.

### De la propiedad al criterio

Un **criterio** es una regla concreta que permite decir «cumple» o «no cumple». «Fecha correcta» no es un criterio. «La fecha de publicación tiene formato año, mes y día, existe en el calendario y coincide con la de la ficha maestra» sí lo es.

Cada criterio útil declara cinco cosas: el campo, la regla, la fuente contra la que se compara, la gravedad y qué hacer cuando no se puede comprobar. Esta última evita un error habitual: marcar como correcto lo que no se ha podido verificar. Si no tienes el ejemplar para comprobar el número de páginas, el resultado es «no comprobable», no «cumple».

Ejemplos de la hoja de Inés:

- ISBN: trece dígitos, dígito de control correcto y asociado al mismo título en la ficha maestra. Gravedad alta.
- Autoría: la forma coincide con la preferida registrada; las variantes se anotan aparte. Gravedad media.
- Disponibilidad: coincide con la existencia real del almacén en la fecha de revisión. Gravedad alta.
- Descripción: no está vacía, no contiene precios ni fechas caducas y habla de este libro. Gravedad baja en esta ronda.

### Error o decisión

No todo lo que sorprende es un error. Una descripción distinta en dos canales puede ser una adaptación deliberada. Un subtítulo ausente en un sistema que no tiene ese campo es una pérdida conocida. Un precio diferente en otro país es una política.

Para separarlos necesitas un sitio donde las decisiones estén escritas: la tabla de equivalencias y el registro de cambios que aprendiste a mantener. Si la diferencia está explicada allí, es una decisión. Si no está, es un hallazgo, y la respuesta puede ser corregir el dato o documentar la decisión. Ambas cierran el hallazgo; callar no.

**Ejemplo.** Inés ve que un libro aparece como de 208 páginas en la distribuidora y 224 en la editorial. Antes de marcar error pregunta el criterio: una cuenta páginas numeradas y la otra todas las del interior. No hay dato falso, hay un criterio no compartido. El hallazgo es real, pero es de proceso: hay que acordar qué se cuenta.

### La muestra

Revisar dos mil fichas a mano llevaría semanas. Una **muestra** es un subconjunto que se revisa para aprender algo del conjunto. Cómo la elijas decide qué puedes afirmar.

Una **muestra aleatoria** da a cada ficha la misma posibilidad de salir; con una hoja de cálculo basta asignar un número al azar y ordenar. Sirve para estimar la proporción general de fallos. Una **muestra dirigida** elige las fichas donde sospechas problemas: las importadas en cierta fecha, las reclamadas, las de un sello. Sirve para encontrar errores y entender sus causas, pero no para decir qué porcentaje del catálogo falla.

Las dos son legítimas si no se confunden. Inés toma cien fichas al azar para medir y, aparte, las veinte relacionadas con las reclamaciones para diagnosticar. No las suma.

**Cuánto es suficiente.** Depende de la precisión que necesites y de lo raro que sea el fallo. Una muestra pequeña detecta bien lo frecuente y puede no ver un error grave que ocurre en una de cada quinientas fichas. Si algo así sería intolerable, por ejemplo un ISBN equivocado, no confíes en la muestra: revisa todo el catálogo con una regla automática.

### Registrar los hallazgos

Cada hallazgo es una fila con: identificador de la ficha, campo, criterio incumplido, valor encontrado, valor esperado, fuente con la que se comprobó, gravedad, quién revisó y cuándo. Con eso otra persona puede verificarlo sin preguntarte.

Evita dos costumbres. La primera, corregir mientras revisas: destruyes la evidencia y ya no puedes contar ni buscar la causa. Primero se registra, después se corrige. La segunda, escribir juicios en lugar de hechos: «ficha descuidada» no se puede arreglar; «el campo autor contiene el nombre de la traductora» sí.

Guarda además una copia de los datos tal como estaban al empezar, con su fecha. Si el catálogo cambia durante la auditoría, sabrás de qué versión hablas.

### Indicadores sencillos

Con las filas puedes calcular proporciones. La **proporción de fichas con al menos un fallo** indica cuántos libros están afectados. La **proporción de cumplimiento por criterio** indica qué regla falla más. La **tasa de no comprobables** indica lo que no sabes.

**Ejemplo ficticio.** De cien fichas al azar, 23 tienen al menos un fallo. Por criterio: fecha, 14; autoría, 9; disponibilidad, 6; ISBN, 1. La suma supera 23 porque varias fichas fallan en más de un campo. Siete disponibilidades no se pudieron comprobar. Inés escribe: «23 de 100 fichas revisadas presentan algún fallo en los campos auditados». No escribe «el 23 por ciento del catálogo está mal»: la muestra estima, con un margen que no conviene ocultar, y solo sobre los campos revisados.

Un indicador único de calidad, del tipo «puntuación 87», resume y esconde. Si lo usas, acompáñalo siempre del desglose, porque diez descripciones cortas y un ISBN erróneo no son equivalentes.

### Priorizar

![Cuatro cuadrantes que cruzan gravedad del error con su frecuencia para ordenar las correcciones](../../../assets/diagramas/clases/27-15-2.svg)

El cuadro ordena las correcciones cruzando cuánto daña un error y cuántas veces aparece. Sostiene que lo grave va primero aunque sea raro, y que lo frecuente pide actuar sobre el proceso aunque sea leve. Deja de valer cuando hay dependencias: a veces un error leve, como un formato de fecha mal interpretado, es la causa de uno grave, y hay que arreglarlo antes. También cambia con el momento: antes de un lanzamiento, los campos de ese libro suben de prioridad.

Gravedad se define por el efecto: impide vender o entrega otra cosa; cobra mal; promete una fecha falsa; reduce la visibilidad; afea. Escribe la escala antes de revisar para que no se decida según el humor.

### La causa raíz

Si catorce fechas fallan del mismo modo, hay un proceso produciéndolas. Para encontrarlo, pregunta por qué varias veces y comprueba cada respuesta. ¿Por qué la fecha difiere? Porque el sistema de la distribuidora muestra día y mes cambiados. ¿Por qué? Porque una importación leyó las fechas en otro orden. ¿Por qué? Porque la hoja de origen no fijaba el formato. La acción correctiva no es arreglar catorce fichas: es exigir un formato inequívoco en la importación y añadir una comprobación que rechace lo dudoso.

No te quedes con «error humano». Las personas se equivocan siempre; la pregunta es qué permitió que la equivocación llegara al catálogo sin que nada la detuviera.

### Corregir y comprobar

La corrección sigue el orden que ya conoces: se arregla la fuente maestra y desde ella se propagan los canales. Después se mira el destino. Una corrección enviada no es una corrección aplicada. Algunos sistemas conservan el dato antiguo, o una fuente de terceros lo vuelve a imponer.

Cierra el ciclo midiendo de nuevo: una muestra nueva, con los mismos criterios, pasado un tiempo razonable. Si la proporción no baja, la causa no era la que creías.

![Ciclo de cinco pasos: definir criterios, tomar muestra, revisar, analizar causas y corregir, para volver a definir](../../../assets/diagramas/clases/27-15-1.svg)

El ciclo muestra la auditoría como algo que vuelve a empezar, con criterios que se afinan tras cada vuelta. Sostiene que el producto de una auditoría no es solo una lista de errores, sino una mejora del proceso. No implica revisar sin parar: la frecuencia se decide según el volumen de cambios y el riesgo, y un catálogo pequeño y estable puede necesitar una revisión anual y controles automáticos entre medias.

### Comprobaciones que puede hacer una máquina

Muchas reglas de validez y coherencia se automatizan con fórmulas: longitud y dígito de control del ISBN, fechas posibles, precio con moneda, presencia de campos obligatorios, ISBN repetidos entre fichas distintas, títulos idénticos con identificadores diferentes. En un feed ONIX, además, existe la validación contra el esquema, que comprueba la estructura.

Recuerda el límite: la validación aprueba un archivo perfectamente formado con un precio equivocado. Las máquinas descartan lo imposible; las personas comprueban lo falso. Y una regla automática mal escrita produce falsas alarmas que enseñan a ignorar las alarmas, así que pruébala primero con casos que sabes correctos e incorrectos.

### Dos revisores

Si dos personas revisan la misma ficha y no coinciden, el problema suele estar en el criterio. Antes de repartir el trabajo, haz que ambas revisen las mismas diez fichas y comparen. Cada desacuerdo se resuelve reescribiendo la regla, no votando. Es la forma más barata de mejorar una auditoría.

### Comparar canales: emparejar antes de juzgar

Muchas auditorías consisten en contrastar dos listas, por ejemplo la ficha maestra y la exportación de un distribuidor. Antes de decir que algo difiere, hay que **emparejar**: saber qué fila de una corresponde a qué fila de la otra. La llave natural es el ISBN. Si un lado no lo tiene o lo tiene mal, el emparejamiento falla y el libro parece faltar en una lista y sobrar en la otra.

Por eso el primer resultado de la comparación son tres grupos: fichas presentes en ambas, solo en la maestra y solo en el destino. Cada grupo cuenta una historia distinta. Las que solo están en la maestra quizá nunca se enviaron o se rechazaron. Las que solo están en el destino pueden ser libros descatalogados que nadie dio de baja, o fichas creadas a mano por un tercero, o un ISBN mal escrito. Revisa esos dos grupos antes de comparar campo a campo, porque un ISBN equivocado explica de golpe dos anomalías.

No emparejes por título si puedes evitarlo. Dos ediciones de la misma obra comparten título y son productos distintos; una diferencia de tildes o de subtítulo separa lo que es igual. Cuando no haya más remedio, usa el título junto con autoría y formato, marca el emparejamiento como dudoso y confírmalo a mano.

Después de emparejar, compara valores normalizados: mismos espacios, mismo formato de fecha, misma unidad. Si no, la lista de diferencias se llena de ruido, como «24 cm» frente a «240 mm», y las verdaderas se pierden. Guarda el valor original junto al normalizado, porque el original es la evidencia.

### Estratos: asegurar que ningún grupo quede fuera

Un catálogo no es homogéneo. Los libros electrónicos tienen campos que los impresos no, las novedades cambian más que el fondo antiguo y un sello puede usar una plantilla distinta. Si tomas cien fichas al azar y el catálogo tiene solo un tres por ciento de audiolibros, quizá salgan dos o ninguno.

El **muestreo estratificado** divide el catálogo en grupos, llamados estratos, y toma fichas al azar dentro de cada uno. Así sabes algo de todos. A cambio, ya no puedes promediar sin más: si elegiste a propósito muchas fichas de un grupo pequeño, el total debe ponderar cada estrato según su peso real. Para una auditoría sencilla basta presentar los resultados por estrato, sin sumar.

### Auditar campos de texto

Los códigos y las fechas se comprueban con reglas; los textos exigen juicio, y el juicio necesita preguntas fijas. Para una descripción: ¿habla de este libro y no de otro?, ¿menciona algo que ya no es cierto, como un precio o una fecha?, ¿promete un contenido que el índice no tiene?, ¿conserva restos de formato o caracteres mal convertidos?, ¿está en el idioma que declara la ficha?

Las palabras clave se revisan contra las reglas del canal que anotaste con su fecha y contra el libro. La materia se revisa preguntando si alguien que busca ese tema quedaría satisfecho al abrir el libro. Ninguna de estas preguntas produce un sí o no perfecto. Puedes mejorar la consistencia con una escala de tres valores, cumple, dudoso, no cumple, y con un ejemplo escrito de cada uno. El valor «dudoso» se discute y alimenta los ejemplos.

### El coste de no encontrar y el de revisar

Toda auditoría tiene un presupuesto, aunque no se escriba. Antes de empezar, estima cuántos minutos cuesta revisar una ficha con sus fuentes, probando con cinco. Si son seis minutos, cien fichas son diez horas. Esa cuenta te obliga a elegir: menos campos, muestra menor o más revisores.

El otro lado es el daño. Un error que obliga a retirar ejemplares o a devolver dinero justifica revisar el cien por cien de ese campo. Un error estético no justifica diez horas. Decir explícitamente por qué se revisa lo que se revisa protege a quien audita cuando más tarde aparezca un fallo en un campo que quedó fuera.

### Contar al equipo lo encontrado

Un informe de auditoría se lee mal cuando parece una acusación. Separa hechos, causas y propuestas. No nombres a personas como origen de los errores: nombra pasos del proceso. Empieza por lo que hay que hacer esta semana, indica quién y cuándo, y deja el detalle en un anexo. Si algo no se pudo comprobar, dilo al principio, no en una nota final.

### La línea base y la tendencia

La primera auditoría no dice si estás mejor o peor: dice cómo estás. Ese primer resultado es tu **línea base**, y solo tiene valor futuro si guardas con él los criterios exactos, la forma de elegir la muestra y la fecha. Si en la segunda ronda cambias una regla, por ejemplo aceptas iniciales en los nombres cuando antes las rechazabas, la mejora aparente puede ser solo un cambio de vara.

Cuando tengas que modificar un criterio, hazlo y dilo. Una opción es calcular la segunda ronda de las dos maneras, con la regla antigua y con la nueva, para separar lo que mejoró el proceso de lo que cambió la definición. Con muestras pequeñas, además, las proporciones suben y bajan por azar. Pasar de 23 fichas con fallos a 19 sobre cien no demuestra por sí solo una mejora. Mira primero si el fallo concreto que atacaste ha desaparecido, que es una señal mucho más clara que el total.

Anota también lo que pasó entre medias: una migración de sistema, una campaña con muchas altas, una persona nueva en el equipo. Sin ese contexto, dentro de un año nadie sabrá por qué la cifra de marzo fue tan distinta de la de febrero.

### Cuándo auditar

Hay momentos en que revisar rinde más que en otros. Antes de un lanzamiento, los campos de esos títulos. Antes y después de cambiar de sistema o de distribuidor, porque las importaciones son donde nacen muchos errores masivos. Cuando cambia un estándar o una lista de códigos que usas. Cuando se acumulan reclamaciones sobre un mismo campo. Y, al margen de todo, con una periodicidad fijada de antemano, para que la calidad no dependa de que alguien se queje.

Una auditoría previa a una migración merece una mención. Si trasladas datos sucios a un sistema nuevo, el sistema nuevo los heredará con apariencia de recién estrenados, y ya no podrás distinguir qué error venía de antes y cuál introdujo el traslado. Mide antes, traslada, mide después con los mismos criterios.

## Ejemplo guiado

### Caso: la auditoría de Norte Libros

Todos los datos son ficticios.

**Paso 1, pregunta.** ¿Qué fallos explican las tres reclamaciones y con qué frecuencia aparecen en el catálogo activo?

**Paso 2, criterios.** Inés escribe seis reglas con gravedad y fuente: ficha maestra de la editorial para título, autoría y fecha; existencias del almacén para disponibilidad; dígito de control para el ISBN.

**Paso 3, muestra.** Cien fichas al azar de las activas, y veinte dirigidas alrededor de las reclamaciones. Guarda la exportación con fecha.

**Paso 4, prueba entre revisoras.** Con su compañera Luz revisa diez fichas. Discrepan en dos autorías: una admitía «J. L. Vidal» y la otra exigía el nombre completo. Reescriben la regla: coincide con la forma preferida; si no hay forma preferida registrada, el resultado es «no comprobable».

**Paso 5, revisión.** Extracto de la hoja:

| Ficha | Campo | Encontrado | Esperado | Gravedad |
| --- | --- | --- | --- | --- |
| A-014 | Fecha | 2027-04-03 | 2027-03-04 | Alta |
| A-031 | Autoría | Nombre de la traductora | Nombre de la autora | Media |
| A-077 | Disponibilidad | En existencias | Sin existencias | Alta |

**Paso 6, análisis.** Catorce fechas erróneas tienen día y mes intercambiados y proceden de una misma importación; el patrón solo es visible porque el día es menor que trece, así que Inés revisa además, con una regla, todas las fichas de esa importación, no solo las de la muestra. Las autorías mal puestas vienen de una plantilla donde la columna de traducción quedaba antes que la de autoría.

**Paso 7, informe.** Antes:

> «Hay muchos errores de fechas y algunos nombres mal. Habría que revisar todo».

Después:

> «En 100 fichas activas elegidas al azar, 23 presentan algún fallo en los seis campos revisados; 7 disponibilidades no pudieron comprobarse. El fallo más frecuente es la fecha (14), concentrado en una importación que leyó mal el orden de día y mes. Acciones: corregir esa importación completa en la fuente antes del viernes, exigir fechas con año, mes y día, rechazar las ambiguas y medir de nuevo en un mes».

El segundo texto permite decidir, asignar y verificar.

**Paso 8, seguimiento.** Un mes después, otra muestra al azar. Si los fallos de fecha casi desaparecen pero la autoría se mantiene, la plantilla no se cambió o hay otra causa, y el ciclo vuelve a empezar.

### Caso: auditar las descripciones antes de un lanzamiento

Segundo caso, también inventado. La editorial Tres Puertas lanza en quince días una colección de ocho libros. Aquí no hace falta muestra: se revisan los ocho, en todos los canales, en los campos que verá el público.

La responsable, Marcos Díaz, define cuatro preguntas para la descripción, además de las reglas de ISBN y fecha. En el quinto libro encuentra una frase que habla de «recetas de invierno» en un volumen dedicado a verano; la causa es que se partió de la ficha del cuarto como plantilla. Busca entonces en los otros siete restos de la misma plantilla y halla uno más, en las palabras clave.

El hallazgo no es «dos errores», sino «copiar una ficha para crear la siguiente arrastra contenido». La acción correctiva es una plantilla en blanco con campos obligatorios y una regla que avise cuando dos descripciones compartan frases largas. Marcos registra además que la corrección se envió a los dos canales y que la comprueba cinco días después: en uno ya aparece; en el otro no, y abre una consulta con la referencia del envío. La auditoría no termina al corregir, termina al ver.

El contraste con el caso de Norte Libros es útil. Allí la pregunta era cuánto falla un catálogo grande y por qué; aquí, si estos ocho libros están listos. Cambian la muestra, la prisa y el umbral: antes de un lanzamiento, una descripción equivocada en un solo libro impide darlo por cerrado.

## Práctica

### Taller: auditar treinta fichas

**Materiales.** Una hoja con al menos treinta fichas de libros. Puedes crearla copiando a mano datos de libros de tu estantería e introduciendo a propósito algunos errores que otra persona ignore, o exportar tu propio catálogo sin datos personales. Una calculadora y los libros para contrastar.

**Tiempo.** Unos 100 minutos.

1. **Uso y campos (10 min).** Escribe quién usa los datos y elige cinco campos.
2. **Criterios (20 min).** Redacta cada regla con fuente, gravedad y qué hacer si no se puede comprobar.
3. **Muestra (10 min).** Elige quince fichas al azar y explica cómo lo hiciste.
4. **Revisión (30 min).** Registra cada hallazgo sin corregir nada.
5. **Análisis (15 min).** Calcula fichas afectadas y fallos por criterio; agrupa por posible causa.
6. **Informe (15 min).** Escribe `informe-auditoria.md` con alcance, resultados, límites y acciones.

**Entregables.** `informe-auditoria.md` y `hoja-revision.csv`.

## Ejercicios

### 1. Convierte opiniones en criterios

Reescribe «la descripción es mala» y «los autores están desordenados».

**Criterio:** dos reglas que permitan decir cumple o no cumple. **Pista:** define longitud mínima y contenido prohibido para la primera; para la segunda, orden acordado y fuente.

### 2. Qué propiedad falla

Clasifica: fecha 2027-13-01; campo de peso con «-»; libro electrónico con grosor; precio antiguo igual en todos los canales.

**Criterio:** validez, completitud, coherencia y actualidad o exactitud, con razón. **Solución comentada:** el último puede superar cualquier regla interna; solo se detecta comparando con la decisión de precio vigente.

### 3. Lo que la muestra no dice

Revisas las cincuenta fichas reclamadas y el 60 por ciento tiene errores. Redacta una conclusión correcta.

**Criterio:** no extrapola al catálogo. **Pista:** las reclamadas no se eligieron al azar.

### 4. Encuentra la causa

Diez fichas de un mismo sello tienen el mismo peso, 300 gramos, con páginas muy distintas. Propón causas y cómo comprobarlas.

**Criterio:** al menos dos hipótesis verificables. **Pista:** un valor por defecto en una plantilla y una copia de ficha como punto de partida.

### 5. Prioriza

Ordena: un ISBN erróneo en una ficha, cuarenta descripciones con doble espacio, ocho fechas pasadas en libros anunciados.

**Criterio:** orden justificado por gravedad y frecuencia. **Solución comentada:** ISBN y fechas van antes que los espacios; entre los dos primeros depende de si el ISBN afecta a un título en venta activa.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Cada revisor marca cosas distintas | Criterios vagos | Probar con diez fichas y reescribir las reglas |
| No se puede contar nada | Se corrigió mientras se revisaba | Registrar primero y conservar la copia inicial |
| Se anuncia un porcentaje del catálogo | La muestra era dirigida | Declarar cómo se eligió y limitar la conclusión |
| Los mismos errores vuelven | Se arregló la ficha, no el proceso | Buscar la causa y añadir un control |
| Todo aparece como correcto | Lo no comprobado se marcó como cumplido | Crear el resultado «no comprobable» |
| Informe que nadie aplica | No dice quién ni cuándo | Asignar responsable y fecha a cada acción |

El más engañoso es el falso cumplimiento. Una hoja llena de «sí» transmite tranquilidad y puede significar solo que el revisor miró que el campo no estaba vacío. Pide, para una pequeña parte de los cumplimientos, la evidencia con la que se comprobó.

El segundo es corregir solo en el canal donde apareció la queja. La reclamación se cierra y el dato erróneo sigue en la fuente, listo para reaparecer en la siguiente exportación.

## Autoevaluación

**1. ¿Puede un dato ser válido y coherente y, aun así, falso?**

<details><summary>Respuesta</summary>

Sí. Un precio bien formado, idéntico en todos los canales, puede no ser el decidido. La exactitud exige contrastar con la fuente real.

</details>

**2. ¿Para qué sirve una muestra aleatoria y para qué una dirigida?**

<details><summary>Respuesta</summary>

La aleatoria permite estimar la proporción de fallos del conjunto; la dirigida ayuda a encontrar y diagnosticar errores, pero no a estimar.

</details>

**3. ¿Qué se anota cuando no puedes verificar un campo?**

<details><summary>Respuesta</summary>

«No comprobable», con el motivo. Contarlo como cumplido ocultaría una parte de lo que no se sabe.

</details>

**4. ¿Por qué no corregir mientras se revisa?**

<details><summary>Respuesta</summary>

Porque se pierde la evidencia, se falsean los recuentos y se dificulta encontrar el patrón que señala la causa.

</details>

**5. Una diferencia entre dos canales, ¿siempre es un error?**

<details><summary>Respuesta</summary>

No. Puede ser una adaptación documentada. Si no está documentada, es un hallazgo que se cierra corrigiendo o explicando.

</details>

**6. ¿Qué acompaña a un indicador global de calidad?**

<details><summary>Respuesta</summary>

El desglose por criterio y gravedad, el tamaño y la forma de la muestra y los campos no revisados.

</details>

**7. ¿Cómo sabes que la acción correctiva sirvió?**

<details><summary>Respuesta</summary>

Midiendo de nuevo, con los mismos criterios y una muestra nueva, y comprobando el dato en el destino.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Auditoría de metadatos | metadata audit | Revisión sistemática de datos contra criterios declarados. |
| Criterio | criterion | Regla que permite decidir si un valor cumple. |
| Validez | validity | Conformidad del valor con la forma permitida. |
| Exactitud | accuracy | Correspondencia del dato con la realidad. |
| Coherencia | consistency | Ausencia de contradicciones entre datos o sistemas. |
| Muestra aleatoria | random sample | Subconjunto elegido de modo que cada elemento tenga la misma posibilidad. |
| Causa raíz | root cause | Condición del proceso que produce un fallo repetido. |
| Hallazgo | finding | Incumplimiento registrado con su evidencia. |

## Evidencia y criterio de aceptación

El artefacto es `informe-auditoria.md`: un informe de auditoría con muestra, criterios, errores hallados y acciones correctivas.

Lista de verificación:

- Declara el uso de los datos, los campos revisados y los que no.
- Cada criterio tiene regla, fuente, gravedad y salida para lo no comprobable.
- La forma de elegir la muestra está descrita.
- Cada hallazgo puede reproducirse.
- Las cifras no se extrapolan más allá de la muestra.
- Las acciones tienen responsable, fecha y comprobación posterior.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Criterios | Vagos | Aplicables por otra persona | Probados entre dos revisores |
| Resultados | Impresiones | Recuentos con evidencia | Desglose, no comprobables y límites |
| Acciones | Arreglar fichas sueltas | Corregir en la fuente | Atacan la causa y prevén una nueva medición |

## Límites

Esta clase no enseña estadística de muestreo ni permite calcular márgenes de error; si vas a tomar decisiones costosas con una estimación, pide ayuda a quien sepa de estadística. Tampoco describe normas formales de calidad de datos ni certificaciones.

Los criterios, los campos obligatorios y las reglas de cada canal varían y cambian. Una auditoría vale para la fecha y los datos revisados.

La inteligencia artificial puede ayudar a detectar incoherencias o redactar fórmulas, pero puede inventar valores «correctos»: nunca aceptes como esperado un dato que no provenga de una fuente tuya. Declara su uso y no subas catálogos con datos personales o condiciones comerciales confidenciales a servicios sin permiso. En accesibilidad, entrega el informe con encabezados y tablas sencillas, sin depender del color para marcar la gravedad. En ética, la auditoría evalúa procesos y datos, no la valía de las personas.

### ¿Vale la pena auditar un catálogo de diez libros?

Sí, y es más fácil: puedes revisar todos, sin muestra. El ejercicio de escribir los criterios te servirá cuando sean cien.

### ¿Quién debería auditar: quien carga los datos u otra persona?

Las dos cosas aportan. Quien carga conoce el origen y las excepciones, pero tiende a leer lo que quiso escribir. Otra persona lee lo que hay. Si sois dos, que revise quien no cargó la ficha; si trabajas solo, deja pasar un tiempo entre cargar y revisar, contrasta contra el libro y no contra tu memoria, y apóyate más en reglas automáticas para lo que se deje comprobar así.

### ¿Qué hago si la auditoría descubre un error que ya ha causado daño?

Primero detén el efecto: corrige la fuente y los destinos, y avisa a quien haya recibido el dato con el valor correcto y la fecha. Después registra lo ocurrido sin adornos. Las consecuencias comerciales o legales dependen de los acuerdos y de la ley aplicable; si las hay, consulta a quien corresponda antes de prometer compensaciones.

### ¿Cuánto tiempo se guarda la evidencia?

Lo suficiente para poder responder una reclamación y comparar la siguiente ronda. Conserva la exportación inicial, la hoja de hallazgos y el informe, con fecha en el nombre del archivo. Si contienen condiciones comerciales o datos de personas, limita quién puede abrirlos y bórralos cuando dejen de ser necesarios, según las obligaciones que te apliquen.

## Fuentes

- Thomas R. Bruce y Diane I. Hillmann, «The Continuum of Metadata Quality: Defining, Expressing, Exploiting», 2004. Qué respalda: las dimensiones de calidad como completitud, exactitud, coherencia y actualidad (sugerida, no consultada en esta versión).
- ISO/IEC 25012, modelo de calidad de datos. Qué respalda: la idea de que la calidad se descompone en características evaluables (sugerida, no consultada en esta versión).
- EDItEUR, especificación ONIX para libros y sus esquemas de validación. Qué respalda: la comprobación estructural de un feed (sugerida, no consultada en esta versión).
- Agencia Internacional del ISBN, manual del usuario del ISBN. Qué respalda: la comprobación del identificador y su asignación (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Esta clase vuelve sobre Qué son los metadatos y por qué importan con un instrumento para medir. Usa ISBN: estructura, asignación y errores y Metadatos para librerías y distribuidores como fuente de criterios. Lo que aquí haces a mano se convierte en controles automáticos en Gestión de metadatos a escala, y el Simulador: corregir un feed ONIX defectuoso te pondrá a auditar un archivo con errores sembrados.

El siguiente paso es Metadatos de accesibilidad y de derechos, dos familias de datos en las que la exactitud tiene un peso especial: declarar lo que un archivo no cumple o lo que no puedes autorizar no es un descuido menor.

---

<div align="center">

**[← Clase 27.14](../../27/14/README.md) · [📘 Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 27.16 →](../../27/16/README.md)**

[⏮ Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [Bloque 28 ⏭](../../../partes/28-publicacion-cientifica-y-editorial-academica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
