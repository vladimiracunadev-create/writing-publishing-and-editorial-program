<div align="center">

# 📗 Clase 27.07 — Registros MARC

**Bloque 27 · Metadatos, identificadores y descubribilidad · clase 7 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 27.06](../../27/06/README.md) · [📘 Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 27.08 →](../../27/08/README.md)**

[⏮ Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [Bloque 28 ⏭](../../../partes/28-publicacion-cientifica-y-editorial-academica.md)

</div>

---

**Roles que más usan esta parte:** [Redactor/a y copywriter](../../../roles/redactor-copywriter.md) · [Indexador/a y documentalista](../../../roles/indexador-documentalista.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md) · [Especialista en metadatos e ONIX](../../../roles/especialista-metadatos-onix.md) · [Bibliotecario/a y catalogador/a](../../../roles/bibliotecario-catalogador.md)

## Antes de empezar

Has visto cómo ONIX transporta los datos que el comercio necesita para vender. Las bibliotecas hacen otra cosa: describen recursos para que se puedan encontrar, identificar y conservar durante años, con reglas compartidas. Para eso usan un formato propio. Basta que sepas qué es un registro y que hayas consultado alguna vez un catálogo de biblioteca.

El caso conductor es inventado. Una biblioteca municipal ficticia recibe como donación un ejemplar de *La sal de los tejados*, de Berta Ocaña. Emilia Paredes, la persona que cataloga, abre el catálogo colectivo de la red, encuentra un registro creado por otra biblioteca, lo copia y lo ajusta. En la pantalla hay líneas como «245 13 $a La sal de los tejados». Para quien no lo conoce es un jeroglífico; para Emilia, una frase exacta.

Al terminar habrás producido un registro MARC básico de un libro, con sus campos, indicadores y subcampos explicados uno a uno.

## Resultados de aprendizaje

Al terminar podrás:

1. Explicar qué es MARC 21 y para qué usan los registros las bibliotecas.
2. Distinguir etiqueta, indicador, subcampo y campo de control.
3. Leer los campos más frecuentes de un registro de libro: ISBN, autoría, título, publicación, descripción física y materias.
4. Explicar el papel de las autoridades y de las normas de contenido.
5. Comparar un registro MARC con un registro ONIX del mismo libro y señalar diferencias legítimas.
6. Crear un registro mínimo con las decisiones justificadas.
7. Detectar errores de codificación que afectan la búsqueda.

## Por qué importa

Un registro mal hecho hace que un libro exista en la estantería y no en la búsqueda. Si la autora figura con una forma que no coincide con la de sus otros libros, el catálogo la mostrará como dos personas. Si el título empieza con un artículo mal señalado, se ordenará bajo «La» en lugar de «Sal». Si falta la materia, nadie que busque sobre el tema lo descubrirá.

Para quien publica, entender MARC sirve para prever qué datos necesitará una biblioteca, leer lo que aparece en un catálogo sin indignarse ante diferencias normales y dialogar con precisión cuando hay un error.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Etiquetas | Números que identifican el tipo de dato | Permiten que cualquier sistema sepa qué es cada cosa |
| Indicadores | Posiciones que modifican el significado | Cambian cómo se muestra u ordena |
| Subcampos | Letras que separan partes | Hacen posible buscar por título, lugar o fecha |
| Autoridades | Formas establecidas de nombres y materias | Reúnen obras y evitan duplicados |
| Normas | Reglas sobre qué escribir | Dan coherencia entre bibliotecas |

## La idea, paso a paso

### Qué es MARC

**MARC** viene de *Machine-Readable Cataloging*, catalogación legible por máquina. **MARC 21** es la familia de formatos vigente para registros bibliográficos, de autoridades, fondos y otros, mantenida principalmente por la Biblioteca del Congreso de Estados Unidos con otras instituciones. No dice cómo decidir qué es el título; dice **cómo se codifica** una vez decidido.

Conviene separar tres capas. El **contenedor** es el formato de registro, que puede serializarse en un formato binario de intercambio basado en la norma ISO 2709 o en XML (MARCXML). El **formato MARC 21** define campos, indicadores y subcampos. Las **normas de contenido**, como las Resource Description and Access (RDA), indican qué datos registrar y cómo transcribirlos; muchas bibliotecas combinan además la puntuación de la descripción bibliográfica internacional. Un catalogador competente maneja las tres.

**Límite.** Dos registros en MARC correctos pueden verse distintos porque aplican normas o políticas diferentes. El formato no iguala las decisiones.

### La estructura de un registro

Un registro tiene una **cabecera** (*leader*) de veinticuatro posiciones con información sobre el tipo de registro y su estado; un directorio que indica dónde está cada campo, que las herramientas gestionan solas; **campos de control** (etiquetas 00X), como el número de control (001) o un campo de datos codificados de longitud fija (008); y **campos de datos**, que son los que leerás.

![Capas anidadas de un registro MARC: registro, campo con etiqueta, indicadores y subcampos](../../../assets/diagramas/clases/27-07-1.svg)

Las capas muestran la jerarquía que repetirás en cada línea: etiqueta, dos indicadores y subcampos. Se ve que la etiqueta dice de qué se habla, los indicadores matizan y los subcampos separan las piezas. La conclusión es que para leer MARC se baja siempre en ese orden. Deja de valer para los campos de control 00X, que no tienen indicadores ni subcampos.

La notación que verás varía según el sistema. A menudo se escribe el indicador vacío como `#` o como barra baja, y el subcampo como `$a` o `|a`. No son significados distintos, sino formas de mostrar lo mismo.

### Etiquetas por bloques

Las etiquetas se agrupan por centenas y eso ayuda a orientarse:

- **0XX:** números y códigos, como el ISBN (020), la fuente de catalogación (040), la lengua (041) o clasificaciones (080 para CDU, 082 para Dewey).
- **1XX:** entrada principal, como la persona autora (100) o una entidad (110).
- **2XX:** título y mención de responsabilidad (245), edición (250) y publicación (264).
- **3XX:** descripción física y tipo de contenido y soporte (300, 336, 337, 338).
- **4XX:** series (490).
- **5XX:** notas (500, 504, 520).
- **6XX:** materias (650, 651, 655).
- **7XX:** entradas adicionales, como otras personas (700).
- **8XX:** entradas de serie, localización y enlaces (856).

No necesitas memorizar la lista. Consulta la documentación cuando un número no te diga nada, y aprende primero los diez que aparecen en casi todo libro.

### Los indicadores

Cada campo de datos tiene dos indicadores. Su significado depende del campo, así que no se generalizan. Ejemplos:

En **100** (autoría principal personal), el primer indicador dice cómo está construido el nombre; el valor 1 indica que la entrada empieza por apellido. El segundo suele estar sin definir.

En **245** (título), el primer indicador dice si el título genera una entrada adicional para la búsqueda (1) o no (0). El segundo indica cuántos caracteres iniciales ignorar al ordenar: para «La sal de los tejados», el artículo «La» y el espacio suman 3, así que el segundo indicador es 3. Con 0 el libro se ordenaría bajo la L.

En **264**, el segundo indicador con valor 1 indica publicación, frente a producción, distribución o fabricación.

En **650**, el segundo indicador indica el vocabulario de la materia; por ejemplo, 0 para los encabezamientos de la Biblioteca del Congreso, y 7 cuando la fuente se declara en el subcampo `$2`.

Los indicadores son donde más errores pasan inadvertidos, porque no se ven en la presentación pública y solo se notan en la ordenación o en la agrupación.

### Subcampos

Los subcampos dividen un dato para poder usarlo. En **245**, `$a` es el título propiamente dicho, `$b` la parte restante, como el subtítulo, y `$c` la mención de responsabilidad tal como aparece. En **264**, `$a` es el lugar, `$b` el nombre del editor y `$c` la fecha. En **300**, `$a` es la extensión (páginas), `$b` otros detalles (ilustraciones) y `$c` las dimensiones. En **020**, `$a` es el ISBN y `$q` un calificador como «rústica».

Se puede repetir un campo y, en algunos casos, un subcampo. Un libro con dos ISBN lleva dos campos 020, no dos números en el mismo.

### El registro de la novela

El registro es inventado y simplificado. La biblioteca ficticia lo abre así.

```text
020 ## $a 9788400990015 $q (rústica)
040 ## $a ES-XX $b spa $c ES-XX $e rda
041 0# $a spa
082 04 $a 863 $2 23
100 1# $a Ocaña, Berta, $e autora
245 13 $a La sal de los tejados : $b una novela de puerto / $c Berta Ocaña
264 #1 $a Puerto Real : $b Ediciones Tres Orillas, $c 2026
300 ## $a 224 páginas ; $c 21 cm
336 ## $a texto $b txt $2 rdacontent
337 ## $a sin mediación $b n $2 rdamedia
338 ## $a volumen $b nc $2 rdacarrier
520 ## $a Una familia de un puerto a finales del siglo XIX se enfrenta al contrabando.
650 #4 $a Contrabando $v Novela
651 #4 $a España $x Historia $y Siglo XIX $v Novela
```

El lugar «Puerto Real» y la biblioteca «ES-XX» son inventados en este ejemplo y el número Dewey se incluye como ilustración que un catalogador debe confirmar en las tablas.

Léelo línea por línea. **020** dice el ISBN y el formato. **040** identifica quién catalogó, la lengua de la catalogación y la norma usada. **041** la lengua del texto (este campo se usa sobre todo cuando hay traducción o varias lenguas, porque la lengua principal ya se codifica en el 008; aquí se incluye para mostrarlo). **082** la clasificación Dewey con la edición de las tablas en `$2`. **100** la persona autora, apellido primero, con su función en `$e`. **245** el título, el subtítulo separado y la responsabilidad. El indicador 13 dice que el título genera entrada y que hay que saltar tres caracteres al ordenar. **264** la publicación. **300** la descripción física. **336 a 338** el tipo de contenido (texto), de medio (sin mediación) y de soporte (volumen). **520** un resumen. **650** y **651** las materias: un tema y un lugar, con subdivisiones de forma y época.

Fíjate en la puntuación dentro de los subcampos: los dos puntos antes del subtítulo y la barra antes de la responsabilidad provienen de las convenciones de descripción, y muchos sistemas permiten o exigen aplicarlas de una manera u otra. No las improvises: sigue la política de tu biblioteca.

### Autoridades

El nombre «Ocaña, Berta» debe coincidir con la forma que la biblioteca usa en sus otros registros. Para eso existe un **registro de autoridad**, también en formato MARC, que fija la forma preferida y enlaza variantes. Si la autora firmó otro libro como «B. Ocaña López», el registro de autoridad lo remite a la forma preferida.

El control de autoridades vale también para materias: un vocabulario controlado establece que «Contrabando» es el término preferido y no un sinónimo libre. Sin autoridades, el catálogo se llena de variantes y las búsquedas fallan.

**Límite.** No toda biblioteca pequeña mantiene autoridades propias; muchas usan las de un catálogo colectivo o de la biblioteca nacional. Eso es correcto siempre que se sigan.

### Cómo nace y circula un registro

![Secuencia de cinco pasos desde que una biblioteca recibe el libro hasta que otra copia y adapta su registro](../../../assets/diagramas/clases/27-07-3.svg)

El flujo muestra que catalogar casi siempre empieza por buscar, no por escribir. La conclusión es que un error en el primer registro se copia a muchas bibliotecas y por eso conviene avisar a quien lo creó. Deja de valer para recursos únicos o muy locales, que obligan a crear el registro desde cero.

Copiar no es descargar y olvidar. El catalogador compara el objeto en la mano con el registro: ¿coinciden el ISBN, la edición, las páginas, la fecha? Una segunda impresión con cambios o un formato distinto puede exigir ajustes o un registro aparte.

### MARC y ONIX

![Dos columnas que comparan la finalidad y el tipo de dato de ONIX frente a MARC 21](../../../assets/diagramas/clases/27-07-2.svg)

Las columnas muestran que no compiten: responden a necesidades distintas. La conclusión es que un mapeo entre ambos traslada lo que coincide y debe aceptar pérdidas. Deja de valer si se supone que el registro de biblioteca «corrige» el comercial o al revés: cada uno tiene su autoridad en su ámbito.

Hay correspondencias evidentes: el ISBN, el título, la autoría, la extensión. Otras son aproximadas: las materias comerciales (Thema, BISAC) no son los encabezamientos de materia de la biblioteca. El precio y la disponibilidad no tienen lugar natural en el registro bibliográfico principal; se gestionan en otros datos, como los de fondos o adquisiciones. El texto de ventas puede aparecer como nota de resumen si la biblioteca lo decide, o no aparecer.

Existen herramientas y tablas que convierten de ONIX a MARC, pero el resultado se revisa: convertir no es catalogar.

### Qué puede hacer una editorial

Ofrecer datos claros y coherentes, una página de créditos ordenada, los ISBN correctos y el depósito legal donde proceda. En algunos países existen programas de catalogación en publicación, que incluyen en el propio libro un registro resumido preparado por una biblioteca antes de imprimir; las condiciones varían y hay que consultarlas. No prometas a una autora que la biblioteca usará tu sinopsis o tu materia.

### Límites de MARC

MARC se diseñó en una época de fichas y transmisión en cinta. Es expresivo pero complicado; muchos datos quedan en texto dentro de subcampos que son difíciles de enlazar. Por eso se trabaja en modelos de datos enlazados, como BIBFRAME, sin que MARC haya desaparecido. Muchas bibliotecas usan ambos mundos a la vez durante la transición.

### Errores que no se ven en la pantalla pública

Un indicador equivocado no se ve. Tampoco que la materia se haya escrito en texto libre dentro de un campo de materia, que se ignore la forma preferida de un nombre o que falte el subcampo de fecha. El catálogo los revela en ordenación, facetas y agrupaciones. Conviene revisar de vez en cuando una muestra de registros mirando su vista MARC y no solo la pública.

### Cómo se lee un registro ajeno sin asustarse

Cuando abras la vista MARC en un catálogo, no intentes comprender cada línea. Sigue un orden fijo: busca el 100 para saber quién, el 245 para saber qué, el 264 para saber dónde y cuándo se publicó, el 300 para la forma física y el 020 para el número. Si esos cinco coinciden con el libro que tienes en la mano, ya sabes que el registro habla de tu ejemplar o de uno equivalente. Después lee las materias y las notas, que dicen lo que el catalogador consideró relevante.

Cuando una línea te desconcierte, anota su etiqueta, sus indicadores y sus subcampos, y consulta la documentación. La tentación de interpretar por parecido es la fuente de muchos malentendidos; las etiquetas tienen definiciones precisas y el número 245 no significa nada parecido en otros formatos.

### Qué decidir cuando los datos faltan

No toda la información está disponible. Un libro puede no indicar fecha; una autora puede usar seudónimo sin más datos; las páginas pueden no estar numeradas. Las normas de contenido tienen formas establecidas de registrar incertidumbres, como fechas aproximadas entre corchetes o datos tomados de fuera del recurso, que indican que no se transcriben del objeto. La regla de honestidad es la de siempre: distingue lo que leíste en el libro de lo que dedujiste, y deja constancia.

### Los campos de control: el 001 y el 008

Además de los campos de datos, un registro tiene campos de control que casi nunca se leen en la vista pública, pero que organizan el trabajo. El **001** guarda el número de control que el sistema asigna al registro; no es el ISBN y no sirve fuera de ese catálogo, aunque ayuda a referirse a él en un mensaje: «el registro con número de control tal». El **008** es una cadena de longitud fija con datos codificados: en los registros de libros incluye, por ejemplo, el tipo de fecha, la o las fechas, el país de publicación y la lengua. Cada posición significa algo, y por eso un error de un carácter cambia la interpretación.

No necesitas leer el 008 de memoria. Las herramientas de catalogación suelen ofrecer una pantalla que lo descompone en casillas con nombres. Lo que conviene saber es que de ahí salen muchas de las facetas que ves en un catálogo, como el filtro por lengua o por año. Si un libro no aparece al filtrar por su año, revisa si la fecha del 008 coincide con la del 264. Una discrepancia entre ambos es un error frecuente tras copiar un registro y modificar solo la parte visible.

### Traductores, ilustradores y obras con varias personas

Cuando una obra tiene una autora principal y otras personas colaboran, la primera ocupa el 100 y las demás van en campos 700, con su función en `$e` cuando la norma lo pide. En las obras con responsabilidad compartida o en las que no hay una principal clara, las normas de contenido dicen cómo proceder, y a veces la entrada principal es el título. No decidas por el orden de la cubierta: comprueba la regla.

La mención de responsabilidad del `$c` del 245 transcribe lo que el libro dice, con su orden y sus palabras; las entradas en 100 y 700 usan las formas autorizadas. Por eso puedes ver en el 245 «texto de M. Vilar» y en el 100 «Vilar Soler, Marta». No es una contradicción, sino dos funciones distintas: transcribir y controlar.

### Series, notas y enlaces

Si el libro pertenece a una serie, el 490 transcribe la mención tal como aparece, con su número. Si la biblioteca controla el título de la serie, añade una entrada en los campos 8XX que permite reunir todos los volúmenes. Cuando la serie tiene ISSN, se puede registrar junto a ella, lo que conecta esta clase con lo que viste sobre identificadores.

Las notas 5XX dicen cosas que no caben en otra parte: que el libro incluye índice o bibliografía, que es traducción de una obra, que tiene una particularidad del ejemplar (esto último en datos de fondos, no en el registro compartido). Escribe notas útiles y sin juicios: «Incluye glosario de términos marineros» ayuda; «excelente obra» no.

El campo 856 registra una dirección electrónica relacionada, por ejemplo la del recurso en línea. Como toda dirección, caduca si nadie la mantiene.

### Registros de ediciones distintas

Una regla práctica de las bibliotecas es describir cada manifestación: la primera edición en rústica, la segunda, el EPUB. Los registros se relacionan, pero no se funden. Esto explica que un catálogo muestre tres entradas para «el mismo libro». Algunos sistemas las agrupan en la interfaz como si fueran una; los registros de fondo siguen separados. Al pedir una corrección, identifica exactamente cuál: número de control, ISBN y año.

Un caso delicado es el formato digital. El registro del libro impreso no describe el EPUB: cambian el soporte, el tipo de medio y a veces la extensión. Copiar el registro impreso y cambiar solo el ISBN deja campos como el 300 y 338 describiendo un volumen que no existe en la versión digital.

### Buscar y reutilizar registros con prudencia

Un catálogo colectivo ofrece muchos registros para el mismo ISBN. Elegir bien el que se copia ahorra trabajo. Mira quién lo creó, si tiene materias y autoridades, si está completo y si coincide con tu ejemplar. Un registro breve de adquisición, creado para pedir el libro antes de recibirlo, puede estar incompleto a propósito y no debe tratarse como descripción final.

Si detectas un fallo, avisa a la red según sus normas. Corregir solo tu copia deja el error donde otros lo seguirán copiando.

### Qué espera un usuario del catálogo

Detrás de cada campo hay una pregunta que una persona hace: ¿tienen obras de esta autora?, ¿qué hay sobre este tema?, ¿esta es la edición que me piden en clase?, ¿puedo leerlo en pantalla? Un registro se evalúa bien cuando responde esas preguntas sin ambigüedad. Antes de dar por terminado uno, prueba las búsquedas que una persona haría y mira qué aparece. Si el libro sale bajo la forma de nombre correcta, se ordena por «sal», tiene materia de tema y lugar y distingue la edición, has catalogado para alguien.

### Lo que se pierde y lo que se gana al normalizar

Normalizar tiene un precio. Una biblioteca puede sustituir el nombre artístico por una forma establecida, o usar un término de materia más antiguo o más amplio que el que tú elegirías. A cambio, el libro queda reunido con sus parientes: todas las obras de la autora, todos los libros sobre el mismo asunto. Cuando una forma te parezca incorrecta, argumenta con fuentes: una declaración de la autora sobre cómo firma, un uso establecido en sus obras, un término que la comunidad descrita prefiere. Las bibliotecas tienen procedimientos para revisar formas y vocabularios, lentos pero reales.

También conviene saber qué no está controlado. Las notas y los resúmenes son texto libre; se pueden buscar, pero no agrupan de forma fiable. Si quieres que algo sea recuperable como tema, debe entrar en un campo de materia con un término del vocabulario, no en una frase de resumen.

### Un ejemplo de lectura de líneas sueltas

Supón que ves estas líneas, inventadas, sin más contexto: `020 ## $a 9788400990022 $q (EPUB)`, `250 ## $a Primera edición digital` y `856 40 $u dirección del recurso`. De la primera sabes que se trata del EPUB; de la segunda, que la mención de edición transcribe la que el recurso declara; de la tercera, que hay un acceso en línea. No sabes todavía quién la escribió ni cuándo: para eso debes mirar el 100, el 245 y el 264. El hábito de decir en voz alta qué sabes y qué falta es el mismo que has usado al leer un texto: distinguir lo dicho de lo inferido.

### MARC y las bibliotecas pequeñas

No todas las bibliotecas crean sus registros. Muchas los toman de un catálogo colectivo, de la biblioteca nacional o de un proveedor, y solo añaden sus datos de ejemplar, como la signatura y la ubicación. Eso ahorra trabajo y explica que un error se repita en muchos sitios. Para una editorial pequeña, la consecuencia práctica es que conviene que su primer registro público sea bueno: es probable que otros lo hereden. Si tu país tiene un programa de catalogación previa a la publicación o un depósito legal que genera registros, averigua cómo se alimentan y qué datos aportas tú.

Una biblioteca pequeña puede además usar un programa que oculta MARC bajo un formulario sencillo. El formato sigue ahí, guardado en el fondo, y saber qué campo corresponde a cada casilla ayuda a entender por qué un dato no aparece donde esperabas.

### Cómo preguntar a quien cataloga

Cuando no entiendas una decisión de catalogación, pregunta con datos concretos y sin reproche: número de control, ISBN, el campo y lo que esperabas. Pregunta qué norma o política explica la elección. Muchas veces la respuesta es razonable y aprenderás algo sobre cómo busca el público de esa biblioteca. Si es un error, habrás ahorrado tiempo a la persona que lo corrige. En los dos casos conviene dejar por escrito la consulta y la respuesta junto a la ficha del título, con la fecha, para que quien venga después no tenga que repetir la misma conversación desde cero ni adivinar por qué el catálogo muestra una forma distinta de la tuya. Ese registro de decisiones es, en sí mismo, un metadato útil sobre cómo se cuida tu catálogo y sobre quién tomó cada criterio y en qué momento exacto lo hizo.

## Ejemplo guiado

### Caso 1: Emilia copia y ajusta

El caso es inventado.

**Paso 1: buscar.** Emilia busca el ISBN en el catálogo colectivo y encuentra un registro.

**Paso 2: comparar.** El libro tiene 224 páginas; el registro dice 208. La fecha en el libro es 2026; el registro dice 2025.

**Paso 3: investigar.** Mira la página de créditos: es una segunda impresión revisada. La biblioteca que creó el registro tenía la primera.

**Paso 4: decidir.** Si hay cambios que la norma trata como una edición distinta, crea un registro nuevo y lo relaciona; si es una reimpresión con correcciones menores, usa el existente y añade una nota de fondo en su ejemplar. Consulta la política de la red y la página de créditos: menciona texto revisado y páginas añadidas, así que crea un registro nuevo.

**Antes y después.**

> Antes: copia sin revisar con 208 páginas y 2025.
>
> Después: registro con `300 ## $a 224 páginas ; $c 21 cm`, fecha 2026, nota `500 ## $a Segunda edición revisada` (si la publicación la declara así) y enlace a la anterior.

**Paso 5: avisar.** Envía una nota a la biblioteca que creó el registro por si el dato de páginas está mal también allí.

### Caso 2: el artículo del título

Un registro muestra «La sal de los tejados» ordenado junto a otros títulos que empiezan por «La». El 245 tiene indicadores `10`. Emilia corrige a `13` y la ordenación usa «sal». El título visible no cambia: cambia cómo lo trata el sistema. Sin revisar la vista MARC, este error habría seguido invisible.

### Caso 3: el registro del EPUB

Ficticio. Emilia recibe el enlace a la versión digital y quiere ofrecerla en el catálogo. Parte del registro impreso y revisa campo por campo.

**Qué se mantiene:** 100, 245, 520, materias y las menciones de autoría, porque el contenido es el mismo.

**Qué cambia:** el 020 lleva el ISBN del EPUB con su calificador; el 300 ya no dice páginas y centímetros sino un recurso en línea con su extensión según la norma; los campos 336 a 338 cambian el tipo de medio y soporte; se añade un 856 con la dirección de acceso y una nota si hay restricciones.

**Antes y después.** La copia inicial decía «volumen» en 338 para un archivo, lo que habría mostrado el EPUB como un libro en la estantería. Tras la revisión, el catálogo lo presenta como recurso electrónico y ofrece el enlace.

**Lección.** Copiar un registro es empezar, no terminar. La forma del recurso se describe aparte del contenido.

### Qué comprobar antes de dar por bueno un registro

Antes de cerrar, recorre una lista corta. ¿El número del 020 es el de tu formato y su dígito de control cuadra? ¿El título del 245 coincide con la portada interior, no solo con la cubierta? ¿El segundo indicador salta exactamente los caracteres del artículo? ¿La fecha del 264 coincide con la codificada? ¿El nombre del 100 usa la forma autorizada o, si no existe, una forma consistente con las obras de la misma persona? ¿Las materias salen de un vocabulario declarado? Si una respuesta es «no lo sé», anota la duda en lugar de rellenar con una suposición. Un registro con una duda señalada es más útil que uno seguro y equivocado.

## Práctica

### Taller: un registro mínimo

**Materiales.** Un libro real, acceso a un catálogo que permita ver la vista MARC (por ejemplo el de una biblioteca nacional o universitaria), la documentación de MARC 21 y un editor de texto.

**Tiempo.** Unos 90 minutos.

1. **Observar (15 min).** Busca tu libro y copia su vista MARC. Anota fecha de consulta.
2. **Redactar (30 min).** Escribe tu registro con 020, 041, 100, 245, 264, 300, 520 y al menos un 650.
3. **Explicar (20 min).** Junto a cada campo, di qué significa la etiqueta, los indicadores y cada subcampo.
4. **Comparar (15 min).** Diferencias con el registro consultado y por qué.
5. **Revisar (10 min).** Comprueba indicadores y el título para ordenar.

**Entregables.** `registro-marc.txt` y `explicacion.md`.

## Ejercicios

### 1. Etiqueta

Di en qué etiqueta va: la persona traductora, el ISBN, las páginas, el resumen, una serie.

**Criterio de aceptación:** cinco respuestas correctas. **Solución comentada:** traductora en 700 con su función; ISBN en 020; páginas en 300; resumen en 520; serie en 490 (y su entrada de serie en campos 8XX si la biblioteca la controla).

### 2. Indicador de no alfabetización

Calcula el segundo indicador del 245 para «El faro», «Los días», «Un año en el puerto» y «Cartas».

**Criterio:** cuenta artículo y espacio. **Solución:** 3, 4, 3 y 0. **Pista:** la política puede tratar el artículo indeterminado de forma específica; consúltala.

### 3. Comparar

Toma el ONIX de la clase anterior y señala tres datos que no tienen equivalente directo en MARC bibliográfico.

**Criterio:** explica dónde iría cada uno o por qué no va. **Pista:** precio, disponibilidad y textos comerciales.

### 4. Encuentra el error

Un registro pone dos autoras en un único 100. Corrígelo.

**Criterio:** 100 para la principal y 700 para la otra. **Pista:** la entrada principal es una sola.

### 5. Materias

Propón dos materias para un ensayo sobre puertos y contrabando, indicando de qué vocabulario serían.

**Criterio:** término, subdivisión y fuente. **Pista:** no uses palabras libres sin declarar el vocabulario.

### 6. Autoridad

Diseña un mini registro de autoridad para una autora que firma de dos formas.

**Criterio:** forma preferida, variante y fuente. **Pista:** cita el libro del que tomas cada forma.

### 7. EPUB desde impreso

Di qué cambiarías en un registro impreso para describir su EPUB.

**Criterio de aceptación:** menciona 020, 300, 336 a 338 y 856, con razón. **Pista:** separa lo que describe la obra de lo que describe el soporte.

### 8. Fechas incoherentes

El catálogo no muestra tu libro al filtrar por 2026, pero el 264 dice 2026. ¿Qué revisas?

**Criterio:** revisa las fechas codificadas del 008 y la indexación. **Pista:** los filtros suelen alimentarse del campo codificado.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| El libro se ordena por el artículo | Segundo indicador del 245 en cero | Contar artículo y espacio |
| La autora aparece dividida | Formas distintas sin control | Usar la forma autorizada y remisiones |
| Dos ISBN en un solo subcampo | Se abrevia | Un campo 020 por número |
| Materia en texto libre | No se usa un vocabulario | Elegir término controlado y declarar fuente |
| Registro copiado de otra edición | No se compara con el objeto | Verificar páginas, fecha y edición |
| Indicadores copiados sin entender | Se trabaja por imitación | Consultar la definición del campo |

El error más frecuente es copiar sin comparar. El más difícil de detectar es el indicador equivocado, porque la presentación pública parece perfecta.

## Autoevaluación

**1. ¿Qué diferencia hay entre una etiqueta y un subcampo?**

<details><summary>Respuesta</summary>

La etiqueta identifica el tipo de campo; el subcampo identifica una parte concreta del dato dentro de ese campo.

</details>

**2. ¿Para qué sirve el segundo indicador del 245?**

<details><summary>Respuesta</summary>

Para indicar cuántos caracteres iniciales ignorar al ordenar, como el artículo y el espacio.

</details>

**3. ¿MARC dice qué es el título?**

<details><summary>Respuesta</summary>

No. Lo codifica; las normas de contenido dicen cómo determinarlo y transcribirlo.

</details>

**4. ¿Por qué una biblioteca puede tener otras materias que la tienda?**

<details><summary>Respuesta</summary>

Porque usa sus vocabularios y políticas, con fines de recuperación y no de venta.

</details>

**5. ¿Cuándo crear un registro nuevo?**

<details><summary>Respuesta</summary>

Cuando el recurso es una edición o formato distinto según las normas aplicables; las correcciones menores no suelen justificarlo.

</details>

**6. ¿Qué hace un registro de autoridad?**

<details><summary>Respuesta</summary>

Fija la forma preferida de un nombre o materia y enlaza variantes para reunir registros.

</details>

**7. ¿Qué campo llevaría una ilustradora?**

<details><summary>Respuesta</summary>

Una entrada adicional, 700, con su función en el subcampo correspondiente.

</details>

**8. ¿Por qué el precio no suele estar en el registro bibliográfico?**

<details><summary>Respuesta</summary>

Porque pertenece a la adquisición y los fondos; cambia con el tiempo y no describe la obra.

</details>

**9. ¿Por qué el 245 `$c` puede decir otra cosa que el 100?**

<details><summary>Respuesta</summary>

Porque el primero transcribe lo que figura en el recurso y el segundo registra la forma autorizada del nombre. Cumplen funciones distintas.

</details>

**10. ¿Qué hay que revisar al copiar un registro de una biblioteca?**

<details><summary>Respuesta</summary>

ISBN, edición, fecha, páginas, soporte, fechas codificadas y materias, comparando con el objeto en la mano y la calidad del registro de origen.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| MARC 21 | MARC 21 | Familia de formatos para registros bibliográficos y afines. |
| Etiqueta | tag | Número de tres cifras que identifica un campo. |
| Indicador | indicator | Posición que modifica la interpretación de un campo. |
| Subcampo | subfield | Parte de un campo señalada con un código. |
| Campo de control | control field | Campo 00X sin indicadores ni subcampos. |
| Registro de autoridad | authority record | Registro que fija la forma preferida de un nombre o tema. |
| Catalogación por copia | copy cataloging | Adaptar un registro creado por otra institución. |
| RDA | Resource Description and Access | Norma de contenido para describir recursos. |

## Evidencia y criterio de aceptación

El artefacto es un registro MARC básico con campos, indicadores y subcampos explicados.

Lista de verificación:

- Al menos ocho campos, incluidos 020, 100, 245, 264, 300 y 650.
- Cada indicador y subcampo explicado.
- Comparación con un registro real y fecha de consulta.
- Diferencias justificadas.
- Los datos inventados están marcados.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Codificación | Campos mezclados | Campos e indicadores correctos | Justifica decisiones dudosas |
| Explicación | Solo copia | Explica cada parte | Relaciona con búsqueda y ordenación |
| Comparación | Sin contraste | Diferencias listadas | Distingue política de error |

## Límites

No es un curso de catalogación: las normas de contenido, la puntuación, los vocabularios y las políticas de cada biblioteca son extensos y varían. Los ejemplos están simplificados y no deben cargarse en un sistema real. Las condiciones de depósito legal y catalogación en publicación dependen de la ley y los programas de cada país; no es asesoría legal.

Un asistente de IA puede producir registros que parecen correctos con etiquetas o indicadores equivocados; verifica cada campo en la documentación y declara el uso. No son fuente primaria. Los registros también pueden contener datos personales de autores; publica solo lo pertinente.

### ¿Necesito aprender MARC si publico libros?

No para catalogar, sí para entender qué datos necesita una biblioteca y leer lo que muestra.

### ¿MARCXML es otro formato?

Es la misma estructura de MARC 21 expresada en XML; cambia la sintaxis, no los campos.

### ¿Qué hago si el catálogo muestra mi nombre de forma incorrecta?

Reúne una prueba de cómo firmas: la portada, la página de créditos y, si lo tienes, tu identificador de autora. Escribe a la biblioteca con el número de control del registro y el ISBN, explica la forma que usas y pregunta cómo la registran según sus normas. Evita pedir que borren una forma establecida; pide que valoren la variante o la remisión. Guarda la respuesta. Si la biblioteca mantiene su criterio, tu ficha maestra puede recoger ambas formas para que tus búsquedas y tus comunicaciones las reconozcan.

No publiques en el proceso datos personales que no hagan falta, como tu fecha de nacimiento o documentos, sin saber para qué se usarán y cómo se guardan.

## Fuentes

- Library of Congress, *MARC 21 Format for Bibliographic Data*. Qué respalda: campos, indicadores y subcampos (sugerida, no consultada en esta versión).
- Library of Congress, *MARC 21 Format for Authority Data*. Qué respalda: registros de autoridad (sugerida, no consultada en esta versión).
- RDA Steering Committee, *Resource Description and Access*. Qué respalda: norma de contenido (sugerida, no consultada en esta versión).
- IFLA, *International Standard Bibliographic Description (ISBD)*. Qué respalda: puntuación y áreas de descripción (sugerida, no consultada en esta versión).
- International Organization for Standardization, ISO 2709, formato de intercambio de información. Qué respalda: la estructura de intercambio (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Se compara con ONIX para libros y se prepara con Metadatos para bibliotecas. Registros MARC en la práctica, en el bloque de biblioteconomía, desarrolla la catalogación a fondo, y Datos de autoridad y control de nombres se apoya en lo visto aquí.

El siguiente paso es BIBFRAME y datos enlazados. Verás cómo se intenta pasar de fichas aisladas a descripciones que se conectan entre sí.

---

<div align="center">

**[← Clase 27.06](../../27/06/README.md) · [📘 Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 27.08 →](../../27/08/README.md)**

[⏮ Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [Bloque 28 ⏭](../../../partes/28-publicacion-cientifica-y-editorial-academica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
