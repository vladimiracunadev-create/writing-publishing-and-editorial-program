<div align="center">

# 📗 Clase 30.05 — Catalogación descriptiva: RDA e ISBD

**Bloque 30 · Bibliotecología, catalogación y preservación · clase 5 de 24**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 30.04](../../30/04/README.md) · [📘 Bloque 30](../../../partes/30-bibliotecologia-catalogacion-y-preservacion.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 30.06 →](../../30/06/README.md)**

[⏮ Bloque 29](../../../partes/29-revistas-y-publicaciones-seriadas.md) · [Bloque 31 ⏭](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md)

</div>

---

**Roles que más usan esta parte:** [Indexador/a y documentalista](../../../roles/indexador-documentalista.md) · [Bibliotecario/a y catalogador/a](../../../roles/bibliotecario-catalogador.md) · [Archivista y especialista en preservación digital](../../../roles/archivista-preservacion-digital.md) · [Mediador/a lector y bibliotecario/a escolar](../../../roles/mediador-lector-bibliotecario-escolar.md)

## Antes de empezar

Hasta aquí has ubicado libros por tema (con clasificaciones) y nombrado sus materias (con vocabularios controlados). Falta lo más elemental y lo más delicado: decir qué es este libro, con su título, sus responsables, su edición y sus datos físicos, de forma que alguien que no lo tiene delante pueda identificarlo sin confundirlo con otro.

Recuerda de la clase BIBFRAME y datos enlazados, del bloque de metadatos, que los modelos actuales distinguen entre la obra y sus publicaciones, y que las bibliotecas intentan expresar esas relaciones. Aquí partirás del ejemplar y subirás hacia esas relaciones. Del bloque de producción editorial ya conoces la página de créditos; ahora la leerás como catalogador.

Necesitas dos o tres libros físicos, si es posible uno traducido y otro con varias ediciones, una regla a mano y un archivo de texto.

El caso conductor es ficticio. La biblioteca de un instituto recibe una novela, *La casa de las mareas*, de la autora inventada Irene Vidal, traducida del portugués por un traductor también inventado, Nuno Ferreira. La portada dice una cosa sobre el título, la cubierta otra y la página de créditos añade una fecha que no coincide con la de la portada. Bibiana Arce, bibliotecaria del centro, debe describirla. Tú producirás `descripcion.md`: la descripción completa de un libro con la fuente de cada dato y las decisiones anotadas.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Distinguir obra, expresión, manifestación e ítem y usar la distinción para decidir qué datos se comparten.
2. Identificar las fuentes de información de un libro y establecer cuál prevalece cuando difieren.
3. Describir un libro siguiendo las áreas de ISBD y su puntuación básica.
4. Explicar qué aporta RDA y en qué se diferencia de ISBD y de MARC.
5. Transcribir sin corregir en silencio, marcar lo suplido y anotar discrepancias.
6. Detectar cuándo dos descripciones se refieren a ediciones distintas.

## Por qué importa

La descripción es la promesa de que un registro corresponde a un objeto. Si falla, ocurren cosas concretas: se compran duplicados creyendo que son distintos, se presta una edición abreviada a quien necesitaba la completa, una cita remite a una página que no está en el ejemplar o una traducción queda atribuida al autor como si hubiera escrito en esa lengua.

Para una editora, una descripción deficiente suele empezar en su propio libro: una portada con un título, una cubierta con otro, una página de créditos sin edición ni año claros. Cada ambigüedad que publiques se convertirá en una decisión, y a veces en un error, en cientos de catálogos.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Fuente de información | Jerarquía de lugares del libro | Dos personas llegan a datos comparables |
| Transcripción | Se copia lo que el libro dice | Permite identificar el ejemplar |
| Datos suplidos | Se marcan como añadidos | Distingue el libro de la opinión del catalogador |
| Áreas ISBD | Orden y puntuación fijos | Se lee y se intercambia sin ambigüedad |
| Entidades | Obra, expresión, manifestación, ítem | Agrupa versiones sin confundirlas |
| Notas | Explican discrepancias | Evitan errores futuros |

## La idea, paso a paso

### Describir no es resumir

**Catalogación descriptiva** es el registro de los rasgos que identifican un recurso: cómo se titula, quién es responsable de su contenido, qué edición es, dónde y cuándo se publicó, cómo es físicamente, a qué serie pertenece y qué identificadores tiene. No incluye juicio sobre el valor del libro ni, en sentido estricto, su tema, que ya se trató por otra vía.

La pregunta guía es: con estos datos, ¿alguien que no tiene el libro podría distinguirlo de todos los demás parecidos? Un recetario de 2015 y su segunda edición de 2021 pueden tener título y autora idénticos. Solo la mención de edición, la fecha, la extensión y el identificador los separan.

**Contraejemplo.** Una ficha que dice «Novela muy recomendable sobre una familia junto al mar, de autora portuguesa» no describe: comenta. Podría corresponder a veinte libros.

### Cuatro niveles: obra, expresión, manifestación, ítem

El modelo conceptual de referencia de la IFLA, conocido como **IFLA Library Reference Model** o LRM, distingue entre entidades que en la conversación mezclamos cuando decimos «el libro».

- La **obra** es la creación intelectual o artística en abstracto. *La casa de las mareas* como historia que imaginó su autora.
- La **expresión** es una realización de la obra en una forma concreta: el texto en portugués es una; su traducción al español es otra; una lectura grabada es una tercera.
- La **manifestación** es la materialización publicada: la edición en rústica de una editorial en un año, el libro electrónico en EPUB, la edición en tapa dura.
- El **ítem** es el ejemplar concreto: el de la biblioteca, con su sello, sus subrayados o su dedicatoria.

![Cuatro capas anidadas que van de la creación abstracta a una versión, a una edición publicada y al ejemplar concreto](../../../assets/diagramas/clases/30-05-1.svg)

Las capas muestran que cada nivel hereda del superior y añade datos propios. Sostienen una conclusión práctica: la autoría pertenece a la obra, la traducción a la expresión, el ISBN a la manifestación y la signatura al ítem. Si pones el dato en el nivel equivocado, se pierde o se duplica. Deja de valer como descripción de lo que existe físicamente, porque obra y expresión son abstracciones útiles y no objetos que puedas tocar. Además, los límites entre ellas a veces se discuten: ¿una adaptación radical es la misma obra o una nueva?

Para Bibiana, la consecuencia es inmediata. Si la biblioteca tiene el original portugués y la traducción, son dos expresiones de una obra: conviene que el catálogo las relacione sin fundirlas en un único registro.

### Las fuentes de información

Un libro habla por varios sitios. La **portada** suele ser la página interior con título, autoría y editorial. La **página de créditos** está normalmente detrás de la portada y recoge derechos, edición, año, ISBN y a veces el depósito legal. La **cubierta** y el **lomo** son exteriores y a menudo más publicitarios. El **colofón**, al final, puede indicar dónde y cuándo se imprimió.

Cuando difieren, no se elige al gusto. Las reglas establecen un orden de preferencia: para los libros, la portada suele ser la fuente principal. La regla que use la biblioteca lo define. Lo tomado de fuera del libro se declara.

**Ejemplo.** La portada de la novela dice «La casa de las mareas», la cubierta «Las mareas» en letras grandes. Bibiana toma el título de la portada y registra la variante de la cubierta como título alternativo de acceso, de modo que quien recuerde la cubierta lo encuentre.

**Contraejemplo.** Copiar el título y la sinopsis de una tienda en línea. Las tiendas resumen, añaden subtítulos de venta y a veces confunden ediciones. La fuente es el ejemplar.

### Transcribir, suplir y anotar

Hay tres operaciones que deben distinguirse visualmente en la descripción.

**Transcribir** es copiar lo que el libro dice, respetando la forma de las palabras. Puedes normalizar mayúsculas según la regla de la lengua, pero no corregir el contenido. Si la portada tiene una errata, se transcribe y se señala según la práctica que uses, por ejemplo con una nota.

**Suplir** es añadir un dato que el libro no dice pero que has establecido. Se marca, en la tradición ISBD, con corchetes. Si no hay año en el libro y lo deduces del depósito legal o de un catálogo, escribes el año entre corchetes, y si es dudoso, lo indicas.

**Anotar** es explicar. Las notas recogen discrepancias, la fuente de un dato, peculiaridades del ejemplar o aclaraciones de edición.

Esta disciplina protege contra el peor error del oficio: la corrección silenciosa. Quien lee un registro debe saber qué está en el libro y qué has puesto tú.

### ISBD: las áreas y su puntuación

La **International Standard Bibliographic Description (ISBD)** es un estándar de la IFLA que fija qué elementos se describen, en qué orden y con qué puntuación. Su edición consolidada de 2011 tuvo una actualización en 2021. Su idea es que una descripción se pueda entender aunque no se conozca el idioma, porque la puntuación indica qué es cada parte.

Las áreas, en términos generales, son estas:

- Área 0: forma de contenido y tipo de medio.
- Área 1: título y mención de responsabilidad.
- Área 2: edición.
- Área 3: datos específicos del material, cuando aplica.
- Área 4: publicación, producción y distribución.
- Área 5: descripción material.
- Área 6: serie y recursos monográficos en partes.
- Área 7: notas.
- Área 8: identificador del recurso y condiciones de disponibilidad.

La puntuación prescrita separa los elementos. Las señales que más verás son: « : » para la información complementaria del título, « / » para la mención de responsabilidad, « ; » para responsabilidades sucesivas de distinta función y «. — » entre áreas. Los detalles exactos y sus excepciones están en el estándar.

**Ejemplo de práctica**, con datos inventados:

La casa de las mareas : novela / Irene Vidal ; traducción del portugués de Nuno Ferreira. — Primera edición en español. — Valparaíso : Ediciones Faro, 2023. — 287 páginas ; 21 cm. — (Narrativa del sur ; 12). — ISBN no asignado en este ejemplo.

Observa cómo cada signo te dice qué viene: después de « / » hay una responsabilidad; después de « ; » otra, con distinta función. La descripción no afirma que la editorial o el número existan: es un ejercicio.

### Cómo se lee la mención de responsabilidad

La mención de responsabilidad registra quién hizo qué, tal como aparece en el libro. Traductor, ilustrador, prologuista y compilador tienen funciones distintas, y conviene indicarlas. «Con la colaboración de» puede significar muchas cosas; se transcribe y, si hay duda, se anota.

El nombre transcrito en la descripción y la forma autorizada del nombre en el catálogo pueden diferir: la portada dice «I. Vidal» y el punto de acceso normalizado puede ser el nombre completo. Las dos cosas coexisten, y la clase Control de autoridades explica cómo.

### RDA: elementos y relaciones

**Resource Description and Access (RDA)** es un conjunto de instrucciones de catalogación que mantiene el RDA Steering Committee y se publica a través de una plataforma en línea, el RDA Toolkit. Sustituyó en muchas instituciones a las reglas anglo-americanas anteriores. Su versión actual se alinea con el modelo LRM y se organiza alrededor de entidades y de los elementos que las describen.

Lo característico de RDA es que piensa en datos y relaciones, no en la disposición visual de una ficha. Registra el nombre de una persona, su relación con una obra, la relación entre una obra y sus traducciones, el tipo de contenido y el soporte, de modo que un sistema pueda usarlos. Además, deja opciones: cada institución decide políticas de aplicación, por lo que dos registros conformes pueden diferir en detalle.

![Comparación entre ISBD, centrada en el orden y la puntuación de la descripción, y RDA, centrada en elementos y relaciones](../../../assets/diagramas/clases/30-05-3.svg)

La comparación ayuda a no confundirlas. ISBD responde a cómo presentar la descripción de un modo normalizado; RDA, a qué elementos registrar y cómo decidirlos. Sostiene que no son rivales: muchos catálogos usan RDA para decidir y la puntuación de ISBD para mostrar, o la codifican en MARC. No vale como descripción de cada institución: unas aplican reglas anteriores, otras combinan, y la adopción avanza a ritmos distintos. Averigua qué usa la biblioteca con la que trabajes.

Además, no confundas ninguna de las dos con **MARC**: MARC es un formato para codificar e intercambiar el registro, no las reglas que dicen qué poner. Lo verás en la clase siguiente.

### Los principios detrás de las reglas

La declaración de principios internacionales de catalogación de la IFLA, con versión de 2016, afirma entre otras cosas que la comodidad de la persona usuaria es un principio central. A esto se suman la representación fiel de cómo se presenta el recurso, la exactitud, la suficiencia y necesidad de los datos, la economía y la coherencia. Estos principios sirven cuando las reglas no resuelven un caso: pregúntate qué opción ayuda más a quien busca, sin mentir sobre el libro.

El nivel de detalle también es una decisión. Una biblioteca pequeña puede registrar menos elementos que una nacional. Lo que no puede es omitir los que distinguen una edición de otra.

### El procedimiento completo

![Secuencia de seis pasos para describir un libro: examinar el ejemplar, elegir fuente, transcribir, completar, anotar discrepancias y revisar](../../../assets/diagramas/clases/30-05-2.svg)

El recorrido va del objeto al registro y termina en una revisión por otra persona. Sostiene que las discrepancias se resuelven antes de publicar el registro y que cada dato tiene un origen. Deja de valer para recursos que no son libros, como sitios web o grabaciones, donde las fuentes prescritas son otras y habrá que consultar las reglas correspondientes.

### Fechas, ediciones y reimpresiones

Las fechas son una fuente constante de errores. Conviene distinguir al menos la fecha de publicación de esta manifestación, la fecha de copyright, la de impresión y la del depósito legal. No son intercambiables. La portada puede decir 2022, la página de créditos «© 2021» y el colofón «impreso en 2023».

Una **edición** implica cambios en el contenido o en la presentación que la distinguen; una **reimpresión** suele repetir la misma composición, sin cambios sustanciales. Las editoriales no usan siempre los términos con el mismo rigor: «segunda edición» puede ser una reimpresión, y una revisión puede no anunciarse. Cuando dos ejemplares dicen lo mismo y son distintos, anota las diferencias visibles, como paginación o ISBN.

Los libros electrónicos añaden complicaciones: un EPUB puede no tener páginas fijas y sí actualizaciones silenciosas. La descripción indica el formato y, si es posible, la versión o la fecha de la copia consultada.

### Qué no es responsabilidad de la descripción

La descripción no decide si el libro es bueno, ni resume el argumento en lugar de las materias, ni corrige la biografía del autor que apareció en la solapa. Si detectas un dato falso en el propio libro, como una fecha imposible, lo transcribes y lo señalas en una nota con la fuente que te permite cuestionarlo.

### Libros que complican la descripción

Los libros sencillos enseñan el método; los complicados enseñan el criterio. Conviene conocer algunos casos frecuentes.

Los **libros sin portada** completa, como folletos o publicaciones artesanales, obligan a elegir otra fuente: la cubierta, el encabezamiento de la primera página o el colofón. La descripción dice de dónde se tomó el título.

Las **obras con varios autores** o editores deben registrar las funciones tal como aparecen. «Editado por» puede significar en un libro la persona que coordinó los textos y en otro la casa que publica: se interpreta por el contexto y se anota si hay duda.

Las **antologías y obras colectivas** tienen un título común y contenidos distintos. Una nota de contenido que liste las piezas permite que alguien que busca un cuento concreto encuentre el volumen.

Las **obras en varios tomos** plantean si se describen como conjunto o cada tomo por separado. Depende de la regla local y de cómo se prestan: si cada tomo se presta solo, necesita su propio ejemplar y su numeración.

Los **facsímiles** reproducen una edición antigua. La descripción describe el facsímil que tienes, con su año, y anota que reproduce el original, sin atribuirse la fecha antigua.

Los **libros bilingües** tienen dos títulos posibles: se toma uno como principal según la regla y se registran los demás como paralelos, con acceso por ambos.

### La relación con los metadatos de la editorial

El mismo dato recorre varios caminos. La editorial envía metadatos a distribuidoras y tiendas; la biblioteca los recibe directa o indirectamente y los convierte en un punto de partida. En ese viaje pueden perderse matices: un subtítulo que la editorial usó como reclamo, una fecha de disponibilidad que no es la de publicación, un formato que se describe de tres maneras.

Por eso el registro que llega de fuera nunca es definitivo. La biblioteca lo compara con el ejemplar y conserva lo que coincide. Para quien publica, la lección es la coherencia: si la portada, la página de créditos y los metadatos dicen lo mismo, todos los eslabones de la cadena tienen menos que decidir y menos ocasiones de equivocarse.

### Cómo leer una página de créditos como catalogador

La página de créditos parece una lista de datos legales, pero cada línea responde a una pregunta distinta y conviene leerlas por separado. Practica con un ejemplo inventado:

«© del texto: Irene Vidal, 2021. © de la traducción: Nuno Ferreira, 2022. © de esta edición: Ediciones Faro, 2023. Primera edición: marzo de 2023. Primera reimpresión: septiembre de 2023. Diseño de cubierta: Ana Ruiz».

Las tres primeras fechas son de derechos: indican cuándo se atribuye la titularidad de cada contribución, no cuándo se publicó este ejemplar. «Primera edición» es la fecha de la manifestación que describes. «Primera reimpresión» te dice que el ejemplar que tienes puede haberse impreso después, sin que eso lo convierta en otra edición. El diseñador de cubierta es un responsable, pero su función no altera la identidad del texto; según la política, se registra en una nota o no se registra.

Aplica una pregunta a cada línea: ¿identifica esta manifestación, explica un derecho, acredita una contribución o informa de la producción material? La respuesta decide dónde va, si va. Y si una línea contradice a otra, por ejemplo dos fechas de primera edición, se anota la contradicción y se busca una fuente externa, como el registro de la editorial o de la biblioteca nacional.

### La extensión y las dimensiones

La descripción material registra cuántas unidades tiene el recurso y cómo es. Para un libro se consigna el número de páginas o de hojas, las ilustraciones cuando las haya, y la altura, habitualmente en centímetros redondeados según la regla.

Contar páginas parece trivial y no lo es. Hay páginas sin numerar al principio, secuencias en números romanos para el prólogo, láminas fuera de paginación y páginas en blanco al final. Las reglas establecen cómo expresarlas. Lo importante es que dos personas que sigan la misma regla escriban lo mismo, y que la cifra sirva para distinguir ediciones. Si una nueva tirada gana dieciséis páginas, esa diferencia es una pista de cambios.

Cuando el libro está incompleto, el ejemplar tiene una particularidad que no pertenece a la manifestación. Si tu ejemplar perdió las dos últimas páginas, no describas la edición como de 285: describe la edición como de 287 y anota en el ejemplar la falta.

### Qué hacer con datos que no puedes establecer

Habrá libros sin lugar, sin editorial o sin año. Las reglas permiten indicar que un dato no se ha identificado, con fórmulas establecidas que dependen del sistema que uses. Antes de recurrir a ellas, busca pistas en el objeto: un sello de imprenta, una dirección, una referencia a un acontecimiento, un número de depósito.

Deducir tiene grados. Una fecha que aparece en un colofón es casi una prueba. Una referencia a un hecho solo dice que el libro es posterior a él. Un parecido de diseño con otra colección no dice nada firme. Indica tu nivel de certeza y la base, y no inventes una fecha redonda para que el campo quede lleno. Un dato desconocido y declarado es honesto; un dato plausible e inventado envenena las búsquedas y las citas.

### Publicaciones de autoedición y de pequeñas tiradas

Muchas descripciones que un catalogador local hará hoy corresponden a obras autoeditadas, fanzines y libros de entidades locales. Suelen carecer de ISBN, tener datos incompletos o mencionar como editor al propio autor. No son obras menores para el catálogo de una biblioteca de barrio: a veces son el único testimonio de algo.

Describe lo que hay, con las mismas reglas, y sin suplir un ISBN ni un editor que no existan. Una nota que explique el contexto, por ejemplo que se reparte en un taller o que la portada es una fotocopia, ayuda a quien investigue.

### Cuándo dos registros deben unirse o separarse

Una pregunta práctica que se repite es si dos descripciones son duplicadas. Un criterio razonable: si coinciden título, responsabilidad, edición, editorial, año, extensión e identificador, probablemente sean la misma manifestación y el segundo ejemplar se añade al registro existente. Si difieren en extensión, formato o mención de edición, merecen registros separados. Cuando solo difiere el identificador, hay que mirar el formato: un mismo texto en tapa dura y rústica suele tener dos identificadores y dos registros, o un registro con dos identificadores según la política local.

Ese último punto muestra que las reglas admiten opciones. Lo que no puede variar es que la biblioteca aplique la misma a todos sus libros y la tenga escrita.

## Ejemplo guiado

### Caso 1: *La casa de las mareas*

Todos los datos son ficticios.

**Lo que hay en el ejemplar.** Portada: «La casa de las mareas. Novela. Irene Vidal. Traducción de Nuno Ferreira. Ediciones Faro». Cubierta: «Las mareas» en grande y, debajo, «una novela de Irene Vidal». Página de créditos: «Título original: A casa das marés. © de la traducción, 2022. Primera edición en español, marzo de 2023». Colofón: «Se terminó de imprimir en febrero de 2023». Extensión: 287 páginas, 21 cm de alto. Lleva un número de serie: 12, colección Narrativa del sur.

**Paso 1, fuente principal.** La portada manda para título y responsabilidad.

**Paso 2, transcripción.** «La casa de las mareas : novela / Irene Vidal ; traducción de Nuno Ferreira».

**Paso 3, publicación.** La mención de edición viene de la página de créditos. La fecha de publicación es marzo de 2023; la de copyright de la traducción, 2022, se anota porque puede confundir. El colofón indica impresión en febrero.

**Paso 4, título variante.** «Las mareas», de la cubierta, se registra como variante para la búsqueda, con nota de origen.

**Paso 5, título original.** «A casa das marés» se registra como relación con la obra, con nota de que se tomó de los créditos.

**Paso 6, descripción material y serie.** «287 páginas ; 21 cm. — (Narrativa del sur ; 12)».

**Paso 7, revisión.** Una compañera pregunta por qué no se usó el año de copyright. Bibiana señala la nota: la primera edición en español es de 2023.

**Antes:** «Las mareas. Irene Vidal. 2022». **Después:** una descripción completa con título de portada, traductor, edición, fechas diferenciadas, serie, variante y notas. Con la primera, alguien buscando la traducción podría no hallarla o citar un año erróneo.

### Caso 2: dos ejemplares que parecen iguales

Llega un segundo ejemplar con la misma portada y una cubierta nueva. En los créditos dice «Segunda edición, 2024», tiene 302 páginas y un prólogo nuevo. Bibiana no lo añade como otro ejemplar del primero: es una manifestación distinta, con extensión diferente y contenido añadido. Crea un nuevo registro y relaciona ambos con la misma obra y la misma expresión traducida, salvo que el texto de la novela haya cambiado, en cuyo caso habría una expresión revisada.

Si el segundo dijera solo «segunda impresión» y tuviera la misma paginación y sin cambios visibles, sería razonable tratarlo como otro ejemplar y anotar la impresión. La decisión depende de lo que se ve, no de la etiqueta que use la editorial.

## Práctica

### Taller: describir dos libros y compararte con un catálogo

**Materiales.** Dos libros físicos, uno de ellos traducido si es posible; regla; acceso a un catálogo nacional; archivo de texto. Tiempo: unos 100 minutos.

1. **Inventario de fuentes (15 min).** Para cada libro, anota qué dice la portada, la cubierta, el lomo, los créditos y el colofón, en columnas separadas.
2. **Discrepancias (10 min).** Marca cada diferencia.
3. **Descripción ISBD (30 min).** Redacta las áreas en orden. Usa corchetes para lo suplido.
4. **Entidades (15 min).** Escribe, para el traducido, qué pertenece a la obra, a la expresión, a la manifestación y al ítem.
5. **Comparación (20 min).** Busca el mismo libro en un catálogo nacional. Anota qué coincide, qué difiere y la causa probable.
6. **Revisión por pares (10 min).** Que otra persona explique tus notas. Corrige las que no se entiendan.

**Entregables.** `descripcion.md` con la descripción y sus fuentes, y `decisiones.md` con las dudas y su resolución.

**Honestidad.** Si un dato no está en el libro y no lo pudiste comprobar, márcalo como no establecido. No completes por deducción sin avisar.

## Ejercicios

### 1. ¿Qué nivel?

Asigna a obra, expresión, manifestación o ítem: el nombre de la autora, el nombre del traductor, el número de páginas, la dedicatoria manuscrita, el ISBN, la lengua del texto.

**Criterio:** justificar cada uno. **Solución comentada:** autora en obra; traductor y lengua en expresión; páginas e ISBN en manifestación; dedicatoria en ítem.

### 2. Fuente preferida

Un libro muestra tres variantes del título. Decide cuál es el principal y qué haces con las otras.

**Criterio:** aplica una regla escrita y conserva las variantes como puntos de acceso. **Pista:** la portada suele ser la fuente principal.

### 3. Suplir sin inventar

Un folleto no tiene año. Encuentra dos pistas en el objeto y describe cómo escribirías el dato.

**Criterio:** la fecha va marcada como suplida, con nivel de certeza y fuente de la deducción. **Pista:** un colofón o una referencia interna pueden ayudar, pero una referencia solo da un límite inferior.

### 4. ISBD a la vista

Puntúa correctamente una descripción dada con los elementos desordenados.

**Criterio:** áreas en orden, signos prescritos y separación clara entre responsabilidades. **Solución comentada:** primero título y responsabilidad, después edición, publicación, descripción material, serie, notas e identificador.

### 5. ¿Edición o impresión?

Encuentra dos ejemplares de una misma obra y decide si son la misma manifestación.

**Criterio:** enumera evidencia visible y no se fía de la etiqueta. **Pista:** compara paginación, prólogos, formato e identificadores.

### 6. Descripción de un libro electrónico

Describe un EPUB señalando lo que cambia frente al papel.

**Criterio:** menciona formato, ausencia o no de paginación fija, fecha de la copia e identificador propio del formato si existe.

### Caso 3: el libro de la asociación de vecinos

Bibiana recibe un librito inventado, *Historias del muelle*, sin ISBN, con la mención «Edita la Asociación Puerto Viejo» y una fotografía en la cubierta. No tiene año en ningún sitio. En la última página hay un agradecimiento «a quienes participaron en las jornadas del centenario del faro».

Paso a paso: toma el título de la portada; registra como editor a la asociación, porque el libro lo dice; no asigna ISBN. Para el año, busca pistas. El centenario del faro da un límite inferior si se conoce su fecha por una fuente fiable; la asociación puede confirmar el año de la tirada. Mientras espera la respuesta, escribe la fecha suplida con la marca de incertidumbre que su regla prevea y una nota que explique de dónde la dedujo. Cuando la asociación contesta, corrige el dato, deja la fuente y borra la incertidumbre.

El caso enseña que la descripción puede mejorarse. Un registro no es una sentencia definitiva: es la mejor afirmación que se puede sostener con las pruebas disponibles, fechada y revisable.

### Qué revisar antes de dar por terminado un registro

Antes de guardar, lee el registro como si no conocieras el libro. Conviene además dejar pasar un rato entre la redacción y la lectura, porque el ojo recién salido del trabajo completa lo que falta y no ve los huecos. Comprueba que cada dato tenga origen, que no haya juicios escondidos, que las fechas estén separadas por lo que significan y que las notas expliquen lo raro. Después mira la estantería: si tienes dos libros parecidos, verifica que los registros los distinguen. Si no, algo falta. Por último, busca el libro por las palabras que usaría una persona que solo recuerda la cubierta, el nombre del traductor o la colección: si no aparece por ninguna de ellas, quizá necesites añadir un punto de acceso.

### Cuando dos catalogadores no coinciden

Si otra persona describe el mismo libro y obtiene algo distinto, no decidas por antigüedad ni por quién insiste más. Compara campo por campo y busca la causa: ¿leyeron fuentes diferentes, aplicaron reglas diferentes, uno suplió un dato que el otro dejó en blanco, o hay ejemplares distintos? Cada causa tiene un remedio: fijar la jerarquía de fuentes, escribir la regla, pedir prueba del dato o separar los registros. La discrepancia resuelta y anotada es una de las mejores formas de construir las políticas de una biblioteca, porque nace de un caso real y no de una previsión abstracta.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Usar datos de una tienda | Parecen completos | Tomar la fuente principal del ejemplar |
| Confundir copyright con publicación | Ambos son fechas | Separar y anotar cada una |
| Corregir erratas en silencio | Deseo de dejar todo pulcro | Transcribir y anotar |
| Fundir traducción y original | Se piensa en «el libro» | Separar expresiones y relacionarlas |
| Tomar la cubierta como portada | Es lo más visible | Aplicar la jerarquía de fuentes |
| No marcar lo suplido | Se olvida que se dedujo | Usar corchetes y nota |
| Llamar segunda edición a una reimpresión | Se copia la etiqueta | Verificar cambios reales |

El más grave es la corrección silenciosa, porque no deja rastro y se propaga a quien confíe en tu registro. El segundo es fundir traducción y original: confunde a quien busca en una lengua concreta y atribuye decisiones de estilo al autor que son del traductor.

## Autoevaluación

**1. ¿A qué nivel pertenece el ISBN y por qué?**

<details><summary>Respuesta</summary>

A la manifestación: identifica una publicación concreta en un formato, no la obra en abstracto ni un ejemplar.

</details>

**2. ¿Qué haces si la portada y la cubierta dan títulos distintos?**

<details><summary>Respuesta</summary>

Tomas como principal el de la fuente que la regla prefiera, normalmente la portada, y registras la otra como variante de acceso con su origen.

</details>

**3. ¿Para qué sirven los corchetes en una descripción?**

<details><summary>Respuesta</summary>

Para marcar datos que no están en la fuente prescrita y que ha aportado quien cataloga, distinguiéndolos de lo transcrito.

</details>

**4. Diferencia entre RDA y MARC.**

<details><summary>Respuesta</summary>

RDA dice qué datos registrar y cómo decidirlos; MARC es el formato con el que se codifican e intercambian en sistemas.

</details>

**5. ¿Puede una traducción ser otra obra?**

<details><summary>Respuesta</summary>

Normalmente es otra expresión de la misma obra. Las adaptaciones profundas pueden considerarse una obra nueva, según los criterios aplicados; es un punto que puede discutirse.

</details>

**6. ¿Qué indica una nota sobre la fuente de un dato?**

<details><summary>Respuesta</summary>

De dónde salió, para que otra persona pueda comprobarlo y saber cuánta confianza merece.

</details>

**7. ¿Por qué el año de impresión no basta como año de publicación?**

<details><summary>Respuesta</summary>

Porque una reimpresión posterior puede llevar otra fecha de impresión y ser la misma publicación; y la primera impresión puede ser anterior a la fecha de publicación anunciada.

</details>

**8. ¿Qué dato permite distinguir dos ediciones con igual título y autor?**

<details><summary>Respuesta</summary>

La mención de edición, la fecha, la extensión, el formato o el identificador, según lo que el ejemplar muestre.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Catalogación descriptiva | descriptive cataloguing | Registro de los rasgos que identifican un recurso. |
| Fuente principal | chief source of information | Parte del recurso que se prefiere para tomar datos. |
| Obra | work | Creación intelectual o artística en abstracto. |
| Expresión | expression | Realización de una obra, como una traducción. |
| Manifestación | manifestation | Publicación concreta de una expresión. |
| Ítem | item | Ejemplar individual de una manifestación. |
| ISBD | ISBD | Norma que fija orden y puntuación de la descripción. |
| RDA | RDA | Instrucciones de catalogación basadas en entidades y relaciones. |
| Mención de responsabilidad | statement of responsibility | Indicación de quién hizo qué en el recurso. |
| Dato suplido | supplied information | Información aportada por quien cataloga, marcada. |

## Evidencia y criterio de aceptación

El artefacto es `descripcion.md`: la descripción completa de un libro con la fuente de cada dato y las decisiones anotadas.

Lista de verificación:

- Cada elemento indica su fuente dentro del libro o fuera.
- Lo suplido está marcado y justificado.
- Las discrepancias aparecen en notas.
- El orden y la puntuación siguen las áreas.
- Se identifican obra, expresión, manifestación e ítem cuando hay traducción o varias ediciones.
- Otra persona pudo entender cada decisión.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Datos sin fuente o copiados de una tienda. |
| Suficiente | Descripción ordenada, con fuentes y notas básicas. |
| Sólido | Además compara con un catálogo y explica diferencias por reglas o ejemplares distintos. |

## Límites

La norma ISBD y las instrucciones RDA tienen detalles y excepciones que no se reproducen aquí; la versión y las políticas aplicables dependen de la institución. RDA se consulta por suscripción. No cubrimos en detalle materiales especiales como mapas, música o manuscritos, que tienen reglas propias.

### ¿Debo usar RDA o ISBD en una biblioteca pequeña?

Normalmente la que exija la red a la que pertenezcas. Si catalogas aislado, adoptar la puntuación ISBD y un conjunto corto de elementos con reglas escritas es un comienzo razonable que facilita migrar después.

### Uso de IA, derechos y accesibilidad

La IA puede ayudar a proponer una transcripción a partir de una foto, pero confunde letras, inventa subtítulos y completa años. Declara su uso y compara carácter por carácter con el ejemplar. No subas fotografías de páginas ajenas a servicios sin revisar sus condiciones. En cuanto a accesibilidad, incluye en las notas los rasgos que importan a la lectura, como letra grande, audio o braille.

## Fuentes

- IFLA, *International Standard Bibliographic Description (ISBD)*, edición consolidada de 2011 y actualización de 2021. Qué respalda: áreas, orden y puntuación. (oficial; existencia de la actualización verificada en el repositorio de la IFLA el 2026-12-26)
- IFLA, *Library Reference Model* (2017, con edición revisada de 2024). Qué respalda: obra, expresión, manifestación e ítem. (sugerida, no consultada en esta versión; existencia vista solo en resultados de búsqueda)
- IFLA, *Statement of International Cataloguing Principles* (2016). Qué respalda: principios de catalogación; existe un borrador de revisión de 2025. (oficial; verificada su existencia el 2026-12-26)
- RDA Steering Committee, *RDA Toolkit*. Qué respalda: instrucciones de descripción basadas en entidades. (sugerida, no consultada en esta versión)
- Robert L. Maxwell, *Maxwell's Handbook for RDA*. Qué respalda: aplicación práctica de las instrucciones. (sugerida, no consultada en esta versión)

## Conexiones y siguiente paso

La descripción se relaciona con los modelos de datos vistos en BIBFRAME y datos enlazados y prepara Registros MARC en la práctica, donde codificarás lo que hoy redactaste en palabras y signos. Los nombres y sus variantes tienen su propia clase, Control de autoridades, y todo se integra en Proyecto: catalogar una colección pequeña.

La siguiente clase toma tu descripción y la coloca en campos, indicadores y subcampos para que otros sistemas la entiendan sin que nadie tenga que volver a escribirla.

---

<div align="center">

**[← Clase 30.04](../../30/04/README.md) · [📘 Bloque 30](../../../partes/30-bibliotecologia-catalogacion-y-preservacion.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 30.06 →](../../30/06/README.md)**

[⏮ Bloque 29](../../../partes/29-revistas-y-publicaciones-seriadas.md) · [Bloque 31 ⏭](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
