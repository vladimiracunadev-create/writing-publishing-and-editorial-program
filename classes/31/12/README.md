<div align="center">

# 📗 Clase 31.12 — Idiomas con alfabetos no latinos

**Bloque 31 · Localización, traducción e internacionalización · clase 12 de 20**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 31.11](../../31/11/README.md) · [📘 Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 31.13 →](../../31/13/README.md)**

[⏮ Bloque 30](../../../partes/30-bibliotecologia-catalogacion-y-preservacion.md) · [Bloque 32 ⏭](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md)

</div>

---

**Roles que más usan esta parte:** [Traductor/a literario](../../../roles/traductor-literario.md) · [Gerente de derechos y licencias](../../../roles/gerente-derechos-licencias.md) · [Asesor/a de propiedad intelectual](../../../roles/asesor-propiedad-intelectual.md)

## Antes de empezar

Vienes de Tipografía multilingüe y codificación Unicode, donde separaste carácter, glifo y fuente; de Escrituras de derecha a izquierda (RTL), donde la dirección cambiaba el libro; y de Escrituras CJK, donde miles de signos y reglas de corte propias pedían una ficha técnica. Ahora te ocupas de un grupo que a primera vista parece más fácil, porque son alfabetos o sistemas emparentados con ellos: cirílico, griego, devanagari y otros. Que parezcan familiares es justo lo que los hace engañosos.

El caso conductor es el de Andrés Mena, personaje inventado. Andrés edita una antología de cuentos traducidos del ruso al español. El libro se compone sin problemas visuales: casi todo está en alfabeto latino. Semanas antes de imprimir, una lectora de la prueba le señala que el mismo autor aparece como «Chéjov» en la cubierta, «Chekhov» en una nota y «Čechov» en la bibliografía. Además, un personaje se llama «Sasha» en un cuento y «Alexandr» en otro, y el traductor no explicó que es la misma persona. Nadie quiso confundir a nadie. Simplemente, cada colaborador copió de una fuente distinta.

Vas a producir un archivo `guia-transliteracion.md`: una guía para un idioma, con una tabla de equivalencias, ejemplos de nombres, excepciones razonadas y el procedimiento para revisar el libro. No necesitas dominar la escritura de origen. Necesitas saber qué decidir, con quién confirmarlo y cómo comprobar que se cumplió.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Distinguir transliteración, transcripción y forma consagrada, y elegir entre ellas según la función del libro.
2. Reconocer rasgos de cirílico, griego y devanagari que afectan la composición y la revisión.
3. Fijar una norma de nombres, registrar sus excepciones y aplicarla de forma coherente.
4. Detectar letras de otro alfabeto infiltradas en una palabra.
5. Prever los efectos de la ordenación alfabética en índices y catálogos.
6. Redactar instrucciones verificables para que colaboradores que no leen la escritura trabajen sin errores.

## Por qué importa

Un nombre escrito de tres maneras parece tres personas. El lector duda, el buscador del catálogo no los reúne y el índice del libro pierde páginas. La incoherencia no se nota en la lectura de una página aislada; aparece cuando alguien recorre todo el volumen, que es lo que hace un lector atento o un bibliotecario.

Hay además un problema de respeto. La forma de un nombre propio puede ser importante para quien lo lleva. Muchas personas publican en otro alfabeto y han elegido su romanización; ignorarla porque «la norma dice otra cosa» es un error editorial y, a veces, una falta de consideración.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Transliteración | Correspondencia letra a letra | Permite reconstruir el original y buscar |
| Transcripción | Representa el sonido para un público | El lector pronuncia con naturalidad |
| Forma consagrada | Uso extendido, a veces irregular | Reconocimiento inmediato |
| Ordenación | Cada escritura tiene su orden | Índices y catálogos |
| Letras parecidas | Signos casi idénticos, códigos distintos | Búsquedas que fallan |

## La idea, paso a paso

### Alfabetos, abyads y abugidas

Antes de hablar de normas conviene nombrar tres tipos de sistema, porque la forma de pasar un nombre depende de ellos. Un **alfabeto** tiene letras para consonantes y vocales: el latino, el cirílico y el griego. Un **abyad** representa sobre todo consonantes y deja las vocales cortas, por lo general, sin escribir: el árabe y el hebreo, que viste en la clase de derecha a izquierda. Una **abugida** representa consonantes con una vocal implícita que se cambia o se anula mediante signos: el devanagari, usado para el hindi, el sánscrito y el marathi, entre otras lenguas.

La clasificación tiene una consecuencia directa. En un abyad, un mismo nombre escrito puede leerse de varias formas si no se conoce la palabra, así que para romanizarlo hay que saber cómo se pronuncia. En una abugida la vocal implícita puede pronunciarse o callarse según la lengua, de modo que una correspondencia puramente mecánica puede no coincidir con lo que se oye. En un alfabeto como el cirílico, la correspondencia letra a letra es más directa, pero la pronunciación no lo es tanto.

### Tres maneras de pasar un nombre

La **transliteración** asigna a cada letra del alfabeto de origen una letra o combinación del latino, de manera regular. Su virtud es la reversibilidad: con una buena tabla puedes reconstruir el original. Su costo es que a veces necesita diacríticos o combinaciones que el lector corriente no sabe pronunciar.

La **transcripción** representa el sonido según las reglas del idioma de quien lee. Su virtud es la naturalidad; su costo, que cambia de una lengua a otra y que puede perderse información.

La **forma consagrada** es la que el público ya conoce. Puede no seguir ninguna regla actual, pero insistir en otra la volvería irreconocible.

Mira un mismo nombre ruso, Чайковский. Una transcripción al uso español suele dar «Chaikovski». Una transliteración con diacríticos, del tipo que usan los estudios eslavos, puede dar «Čajkovskij». La romanización de las tablas ALA-LC, empleada en catalogación en inglés, usa combinaciones como «Chaĭkovskiĭ». La grafía inglesa extendida es «Tchaikovsky». Todas apuntan a la misma persona, y ninguna es correcta en abstracto: cada una sirve a un contexto.

![Comparación en tres columnas entre transliteración estricta, transcripción por sonido y forma consagrada por el uso, con lo que conserva cada una](../../../assets/diagramas/clases/31-12-1.svg)

La figura te obliga a preguntarte para qué sirve el nombre en tu libro. En una novela traducida, lo normal es la transcripción al español, con las formas consagradas donde existan. En una monografía académica puede exigirse transliteración. En los metadatos quizá necesites registrar ambas, para que quien busque encuentre la obra. Las tres columnas no son excluyentes; lo que no puedes es mezclarlas sin darte cuenta.

### El cirílico

El cirílico se usa para varias lenguas, entre ellas el ruso, el ucraniano, el búlgaro, el serbio y el macedonio, y cada una tiene letras propias y correspondencias distintas. Es un error tratar «el cirílico» como un solo idioma: la letra «г» no suena igual en ruso que en ucraniano, y algunas letras solo existen en algunas lenguas. Antes de fijar una tabla, confirma de qué lengua viene el nombre y en qué lengua lo escribía su portador.

Hay un detalle tipográfico que sorprende. En cursiva, algunas letras cirílicas cambian mucho de forma, y las formas preferidas en serbio difieren de las rusas para ciertas letras. Una fuente puede ofrecer unas u otras según el idioma declarado. Si tu libro incluye una cita en cirílico en cursiva, declara el idioma correcto y pide a alguien que lea que la revise.

También está la cuestión de las capas históricas. Un nombre puede tener una grafía anterior a una reforma ortográfica, una forma en otra lengua del mismo país y una adoptada en el exilio. La decisión sobre cuál usar es editorial y puede ser sensible políticamente. Explícala en una nota si hace falta.

### El griego

El griego tiene dos situaciones que conviene separar: el griego moderno y el clásico. La pronunciación de varias letras cambió con los siglos, así que las convenciones de romanización difieren. La letra β, por ejemplo, suele transliterarse como «b» en textos clásicos y como «v» en los modernos, y la η puede aparecer como «e», como «ē» o como «i» según la norma y la época. Un libro de historia antigua y una guía de viaje pueden escribir de manera distinta una palabra con la misma grafía original, y ambas tener razón.

Además, existen en español formas consagradas para nombres clásicos que se adaptaron a la fonética latina, como Sócrates o Platón. No las «corrijas» hacia una transliteración del griego: el lector las reconoce así.

El griego antiguo se escribe con acentos y espíritus, lo que se llama **griego politónico**. Muchas fuentes solo cubren el griego moderno, con un sistema de acentos más simple. Si tu libro cita en politónico, comprueba la cobertura con el texto real. Un signo de puntuación engaña especialmente: en griego, el signo que parece un punto y coma funciona como interrogación.

### El devanagari

El devanagari se lee de izquierda a derecha y se reconoce por la línea horizontal que une por arriba las letras de una palabra. Cada consonante lleva una vocal inherente, habitualmente transcrita como «a», y los signos dependientes la cambian. Algunos de esos signos se dibujan a la izquierda de la consonante aunque se pronuncien después, como ocurre con la vocal corta «i». Además, dos o más consonantes sin vocal intermedia pueden fundirse en un **conjunto** o ligadura.

Esto pide mucho del programa de composición: debe colocar los signos, reordenar lo que se ve y formar las ligaduras. Una fuente con las letras sueltas pero sin las reglas de forma mostrará signos separados o conjuntos deshechos, y el resultado será ilegible o extraño aunque ningún carácter falte. La prueba de que hay glifos no basta: hay que ver el texto formado.

Para la romanización del sánscrito se usa con frecuencia el sistema conocido como IAST, con diacríticos que distinguen sonidos como las consonantes retroflejas. En hindi moderno las transcripciones populares suelen omitir diacríticos y la vocal final muda. De nuevo, la función decide: un texto de filología y una novela familiar no necesitan lo mismo.

### Otros sistemas y el principio común

Armenio, georgiano, etíope, tailandés y muchos otros tienen sus propias lógicas. No tienes que memorizarlas. El principio común es este: antes de empezar, averigua qué clase de sistema es, qué rasgos de composición pide, qué norma de romanización usa la comunidad relevante y quién puede revisarlo.

Las tablas ALA-LC de la Biblioteca del Congreso cubren muchas de estas escrituras y se publican con fecha de aprobación; las versiones anteriores se conservan solo como referencia. Existen también normas internacionales ISO, como la ISO 9 para la transliteración de caracteres cirílicos a latinos. Que exista una norma no te obliga a usarla: te ofrece una tabla estable a la que acudir.

### Elegir la norma: preguntas y decisiones

Hazte cuatro preguntas. ¿Quién leerá? ¿Necesita reconstruir el original? ¿Hay formas consagradas que reconocerá? ¿Qué pide la editorial, la colección o la institución? Las respuestas producen una norma base y una lista de excepciones.

Documenta la norma con nombre y fuente, por ejemplo «transcripción al español según el criterio de la colección, con excepciones listadas». Si combinas varios sistemas, dilo y explica por qué: cuerpo del texto en transcripción, bibliografía en transliteración, índice con remisiones. La coherencia no significa usar una sola forma en todas partes, sino que cada lugar tenga una regla declarada.

Las excepciones deben tener razón escrita: «Dostoyevski» porque es la forma consagrada; «el nombre de la investigadora como ella firma en sus publicaciones en inglés» porque es su preferencia. Las excepciones sin motivo se olvidan y se convierten en errores.

### Nombres de personas que viven

Si el libro menciona a una persona viva, busca cómo escribe su nombre en sus propias publicaciones y, si es posible, pregunta. Las autoridades de nombres, que viste al hablar de datos de autoridad y control de nombres, permiten vincular formas variantes a una sola identidad. Consulta los registros de autoridad antes de inventar una forma nueva, y conserva la variante original en los metadatos cuando el formato lo permita.

### Diminutivos, patronímicos y apellidos

La coherencia no es solo de letras. En ruso, una persona puede aparecer con nombre y patronímico en un diálogo formal, con un diminutivo entre amigos y con el apellido en la narración. El lector de la traducción no conoce el sistema y puede creer que son tres personajes. No se trata de sustituir todos los nombres por uno, porque el cambio de forma comunica cercanía o distancia; se trata de ayudar al lector: una lista de personajes, una primera aparición que las presente juntas o una nota.

En otras culturas el orden de nombre y apellido se invierte respecto al español. En un índice, esto decide dónde va cada entrada. Registra el orden original y el que usarás.

### Letras que parecen iguales y no lo son

Varias letras latinas, cirílicas y griegas se ven idénticas o casi. La «а» cirílica, la «α» griega a veces, la «о» y la «ο», la «р» cirílica y la «p» latina. En pantalla pueden ser indistinguibles, pero tienen códigos distintos. Cuando un programa o una persona teclea una palabra mezclando alfabetos, la búsqueda deja de encontrarla, la ordenación la coloca en otro sitio y un lector de pantalla la pronuncia mal.

El diagnóstico es sencillo. Copia la palabra en una herramienta que muestre el código de cada carácter, o busca en el manuscrito las letras cirílicas y griegas fuera de los pasajes donde se esperan. Muchos procesadores de texto permiten buscar rangos de caracteres. En metadatos y direcciones, donde una letra infiltrada tiene consecuencias de seguridad y de descubrimiento, revisa con especial cuidado.

### La ordenación

Cada escritura tiene su orden alfabético y cada lengua, sus preferencias. La ñ va después de la n en español; en otras lenguas, letras con diacríticos se ordenan como variantes o como letras independientes. El devanagari ordena primero vocales y luego consonantes por lugar de articulación, un orden muy distinto del latino.

En una edición en español con nombres transcritos, el índice se ordena según la forma latina usada. Si el libro incluye un índice en la escritura de origen, hay que generarlo con las reglas de esa lengua. Los programas aplican reglas de cotejo según el idioma que declares; si declaras mal, ordenan mal. Añade remisiones («Chekhov, véase Chéjov») cuando el lector pueda buscar otra forma.

![Secuencia de cinco pasos para un libro con nombres en otro alfabeto: inventariar, elegir norma, fijar excepciones, aplicar y verificar con un barrido final](../../../assets/diagramas/clases/31-12-2.svg)

El flujo de la figura pone el inventario al principio porque es lo que evita el problema de Andrés: si reúnes los nombres antes de decidir, ves las variantes, las excepciones y los casos dudosos de una sola vez. El barrido final no es redundante; detecta las formas que entraron después, en notas, solapas o metadatos.

### Topónimos y exónimos

Los lugares plantean un problema propio. Muchas ciudades y regiones tienen un **exónimo** en español, es decir, un nombre distinto del que usan sus habitantes: se escribe «Moscú» y no una romanización de «Москва», «Atenas» y no una de «Αθήνα». El exónimo consolidado suele preferirse en narrativa y divulgación porque el lector lo reconoce de inmediato.

La dificultad aparece con los lugares pequeños, que no tienen forma española, y con los que han cambiado de nombre. Una ciudad puede haberse llamado de tres maneras en un siglo, y un personaje de una novela ambientada en una época usará el nombre de entonces. Sustituirlo por el actual introduce un anacronismo; conservarlo sin ayuda puede desorientar. La solución habitual es respetar el nombre que corresponde a la época y añadir la equivalencia en una nota, un mapa o la lista de lugares.

Cuando el nombre tiene disputa política, el criterio debe ser explícito. Dos comunidades pueden usar formas distintas para el mismo sitio, y elegir una sin decirlo se lee como una toma de posición. Puedes declarar la regla, por ejemplo «se usa la forma que emplea el narrador en el original», y anotar en la guía las variantes conocidas.

### Títulos de obras y nombres de instituciones

Los títulos añaden una capa. Un título citado puede aparecer en tres formas: romanizado desde el original, traducido al español y, si existe edición publicada en español, el título de esa edición. No son intercambiables. Si el libro menciona una novela que ya se publicó en español, usa el título con que se publicó, comprobado en un catálogo. Si no se publicó, ofrece la romanización y una traducción entre corchetes la primera vez, y repite siempre la misma.

Con las instituciones conviene distinguir el nombre propio de la descripción. «Instituto de Lingüística» puede ser una traducción descriptiva; el organismo tal vez usa en sus publicaciones un nombre oficial en otra lengua. Verifica en su propia página o en un registro de autoridad antes de traducirlo por tu cuenta, porque un nombre inventado impide al lector localizarlo.

### Cifras, fechas y signos en otras escrituras

No todo lo que rodea a los nombres se escribe como en español. Algunos sistemas tienen cifras propias, que conviven o no con las arábigas según el país y el contexto; el devanagari tiene las suyas, por ejemplo. Los calendarios también pueden diferir: una fecha en un documento ruso anterior a la reforma del calendario puede estar en el estilo antiguo. Si tu libro fecha un acontecimiento, confirma qué calendario usó la fuente y decide si conviertes, anotas ambas o conservas.

La puntuación cambia igualmente. Ya viste que en griego el signo que parece punto y coma hace de interrogación. Otros sistemas usan signos de final de frase propios; en devanagari es frecuente una barra vertical. Cuando cites un texto en su escritura, no lo «arregles» con puntuación latina: la cita es del original.

### Las lenguas de la lectora y del equipo

Hay una cuestión práctica que se suele olvidar. La persona que revisa debe conocer la lengua y la variante concreta del nombre, no solo la escritura. Quien lee ruso puede no dominar las convenciones del ucraniano; quien lee hindi no necesariamente conoce la romanización filológica del sánscrito. Cuando pidas revisión, describe exactamente qué quieres comprobar, qué tabla usaste y qué no sabes. Una revisión de diez minutos sobre una lista bien preparada rinde más que una hora sobre el libro completo sin indicaciones.

### Control de cambios en la tabla

La tabla de nombres no es un documento de una sola vez. Llegarán nombres nuevos en una nota, en la solapa o en el texto de prensa. Pon una persona responsable, añade una columna con la fecha de alta y establece que ningún nombre nuevo entra en el libro sin entrar antes en la tabla. Cuando cambies una decisión, por ejemplo tras hablar con un autor vivo, anota el cambio y vuelve a barrer todos los archivos, incluidos los ya cerrados de cubierta y de metadatos. Muchas incoherencias nacen de una corrección aplicada en un sitio y olvidada en otro.

### Cómo instruir a quien no lee la escritura

Buena parte del equipo no lee la escritura de origen: la maquetadora, la diseñadora, quien prepara los metadatos. Tu guía debe permitirles no equivocarse. Entrega las formas en un archivo que se copie, nunca para teclear de memoria; indica qué fuente usar y que no debe sustituirse; prohíbe la cursiva artificial o la conversión a mayúsculas automática sobre texto de otra escritura sin revisión; y señala quién aprueba las pruebas.

Las mayúsculas merecen una advertencia. El devanagari no tiene mayúsculas, así que un estilo que ponga en mayúsculas los títulos no hará nada o hará algo raro. En griego, las convenciones de acentos en texto en mayúsculas difieren de las del español. Comprueba los títulos compuestos con estilos automáticos.

![Tres niveles anidados: la codificación correcta en la base, el dibujo adecuado de la fuente encima y la coherencia de la forma en el libro arriba](../../../assets/diagramas/clases/31-12-3.svg)

Las tres capas explican por qué un nombre puede fallar aunque parezca bien. La base es la codificación: si la letra es de otro alfabeto, nada de lo que está encima es fiable. La composición depende de la fuente y del programa. La coherencia editorial es la capa superior y la que el lector percibe. La figura no muestra que las tres se revisan con métodos distintos: la primera con herramientas, la segunda a la vista y con lectores, la tercera con la tabla.

### Qué se guarda para la próxima edición

Cuando el libro sale, la tabla no se archiva como un resto de obra. Sirve para la reimpresión corregida, para el audiolibro, donde alguien tendrá que pronunciar cada nombre, y para el siguiente título de la misma autora. Añade a cada entrada una indicación de pronunciación cuando la persona competente la haya dado, y guarda el archivo junto a los finales de producción. Un narrador que recibe la lista antes de grabar evita repetir capítulos enteros; un equipo que empieza otro libro de la colección parte de decisiones ya discutidas. La condición es que la tabla diga qué está confirmado y qué no, para que nadie herede como cierto lo que era una suposición.

## Ejemplo guiado

### Caso 1: la antología de Andrés

Andrés reúne los nombres con su forma original, todos tomados de una fuente citada por el traductor. La tabla ficticia queda así: autor de cubierta, personajes principales, ciudades y títulos de relatos. Luego elige norma base: transcripción al español, salvo que exista una forma consagrada.

Decisiones: «Chéjov» en cubierta, texto y metadatos, con la forma original en el campo de autoridad; en la bibliografía, las obras citadas en inglés conservan la grafía de su portada, porque ahí el objetivo es localizar el libro, y se añade una nota: «Las referencias en otras lenguas conservan la grafía de la publicación citada». Para el personaje, «Sasha» y «Alexandr» se mantienen porque el cambio expresa confianza, pero se añade una lista de personajes al comienzo.

Antes: tres grafías sin regla. Después: una regla para el texto, otra declarada para la bibliografía y una ayuda al lector. Fíjate en que no se impuso una sola forma en todas partes: se impuso una regla en cada sitio.

### Caso 2: el nombre que alguien tecleó

En los metadatos aparece un apellido que no se puede buscar. La editora lo revisa y descubre que, al copiarlo desde una captura, se escribieron dos letras cirílicas dentro de un nombre latino. Procedimiento: localizar la palabra, ver los códigos, reemplazar por las letras latinas, volver a generar el archivo de metadatos y comprobar que la búsqueda la encuentra. Después, añade a la guía una línea: los nombres se copian de la tabla, no de capturas.

### Caso 3: una tabla de equivalencias mínima

Supón una colección de cuentos en ruso dirigida a lectores generales. La guía ficticia podría empezar con: ж como «zh», х como «j», ц como «ts», ш como «sh», щ como «sch», ю como «yu», я como «ya». Cada fila lleva un ejemplo con nombre y una nota de excepciones. Antes de publicar, una persona que conozca ambas lenguas revisa la tabla, porque las combinaciones dependen de la posición en la palabra y de las convenciones de la editorial. La tabla no es universal: es la de esta colección, y lo dice.

### Caso 4: una solapa que llega tarde

Cuando el libro ya está cerrado, el departamento de prensa redacta la solapa y escribe el nombre del autor como lo vio en un periódico. La editora no vuelve a discutir la norma: abre la tabla, copia la forma aprobada, sustituye y anota en la columna de observaciones de dónde vino el error. Luego revisa los otros textos externos que comparten ese origen: la ficha comercial, la nota de prensa y la descripción de la tienda. Antes: cada texto externo se redactaba de memoria. Después: la tabla se envía junto al encargo de cualquier texto que mencione nombres. El arreglo cuesta poco cuando se detecta aquí y bastante más cuando ya está en los catálogos de terceros, donde las correcciones tardan en propagarse.

### Caso 5: decidir sin certeza

Un nombre de un personaje secundario aparece en el original con una grafía que el traductor no sabe pronunciar. La editora no inventa. Marca la entrada como pendiente, envía a la lectora competente la palabra en su escritura con la frase donde aparece y pregunta por la pronunciación y por una posible forma usual. La respuesta ficticia indica dos pronunciaciones según la región del personaje, que el relato sitúa en el sur. Se elige la del sur y se registra la razón. La lección es que «no lo sé» es un estado válido de una fila, siempre que tenga responsable y fecha límite, y que nunca debe salir a la imprenta sin resolver.

## Práctica

**Taller: guía de transliteración.** Materiales: diez a quince nombres de un idioma con alfabeto no latino, tomados de fuentes que puedas citar; las tablas ALA-LC u otra norma; una hoja de cálculo. Tiempo estimado: dos horas.

1. (10 min) Elige el idioma y describe público y función del texto.
2. (20 min) Consulta una tabla reconocida y anota cuál es, su fecha y dónde la encontraste.
3. (30 min) Construye tu tabla de equivalencias para las letras presentes en tus nombres.
4. (20 min) Romaniza cada nombre con la norma y marca las formas consagradas.
5. (15 min) Registra las excepciones con su motivo.
6. (15 min) Escribe una letra infiltrada a propósito en un documento de prueba y detéctala; describe el método.
7. (10 min) Redacta las instrucciones para maquetación y metadatos.

Entregables: `guia-transliteracion.md`, `tabla-nombres.csv` con columnas original, norma, forma usada, excepción y fuente, y una nota de tres líneas sobre quién revisaría.

## Ejercicios

### 1. Tres formas

Toma un nombre extranjero conocido y escribe su transliteración, su transcripción y su forma consagrada, si existe. **Criterio:** explicas a quién sirve cada una. *Pista:* consulta la forma que usan las bibliotecas y la que usa la prensa.

### 2. Elige la norma

Para una novela juvenil, una monografía histórica y una ficha de catálogo, indica qué norma base usarías. **Criterio:** cada elección nombra público y función. *Solución posible:* transcripción en la novela, transliteración declarada en la monografía y, en la ficha, forma de uso con variantes en los campos de autoridad.

### 3. Caza el intruso

Te dan una palabra que no aparece en las búsquedas. Describe cómo la examinarías. **Criterio:** compruebas los códigos, no solo la vista. *Pista:* una herramienta que muestre el valor de cada carácter lo revela.

### 4. Lista de personajes

Un cuento usa «Katia», «Yekaterina Pavlovna» y «Katerina» para la misma mujer. Escribe la ayuda al lector. **Criterio:** se conserva la función del cambio de forma. *Solución:* una presentación que las reúna sin unificarlas.

### 5. Índice

Ordena cinco nombres transcritos y explica qué harías con una remisión. **Criterio:** el orden sigue el idioma declarado y hay al menos una remisión útil.

### 6. Instrucciones para maquetación

Redacta cinco instrucciones para incluir una cita en devanagari. **Criterio:** contienen fuente, idioma, prohibición de retecleo, revisión y prueba impresa.

### 7. Barrido final

Describe cómo revisarías un manuscrito de doscientas páginas para encontrar variantes de tres nombres. **Criterio:** tu método busca raíces y no solo formas exactas, incluye notas, índice, pies, solapa y metadatos, y deja registro. *Pista:* buscar las primeras letras comunes de las variantes encuentra más que buscar cada forma entera; después, clasifica los hallazgos en la tabla.

### 8. Exónimo o romanización

Tienes una capital con forma española y un pueblo sin ella en el mismo relato. Explica el criterio para cada uno y cómo lo anotarías en la guía. **Criterio:** usas la forma consolidada en el primero, una romanización declarada en el segundo y registras la fuente de ambas. *Solución:* la guía puede formular la regla una sola vez, «exónimo si está consolidado; si no, norma base», y listar las excepciones.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Un autor con varias grafías | No se fijó norma ni tabla única | Elegir norma, centralizar la tabla y barrer el libro |
| Nombre que no se encuentra al buscar | Letra de otro alfabeto infiltrada | Revisar códigos y reemplazar |
| Ligaduras deshechas en devanagari | Fuente o programa sin reglas de forma | Cambiar fuente o motor y revisar con un lector |
| Acentos perdidos en griego antiguo | Fuente sin politónico | Probar con texto real y sustituir la fuente |
| Personajes que parecen distintos | Diminutivos sin ayuda al lector | Lista de personajes o presentación conjunta |
| Índice desordenado | Idioma mal declarado al ordenar | Declarar el idioma correcto y regenerar |

El error más frecuente es el primero, porque cada colaborador hace algo razonable por separado. La solución no es pedir más atención: es una tabla única que todos usen. El más dañino para el descubrimiento es la letra infiltrada, porque es invisible y persiste en catálogos aunque el libro impreso se vea bien.

## Autoevaluación

1. ¿Qué diferencia hay entre transliterar y transcribir?

<details><summary>Respuesta</summary>

Transliterar asigna letras de forma regular y permite reconstruir el original; transcribir representa el sonido según el idioma del lector y suele leerse con más naturalidad, aunque pierde información.

</details>

2. ¿Por qué no puedes tratar el cirílico como un solo idioma?

<details><summary>Respuesta</summary>

Porque se usa para varias lenguas con letras y pronunciaciones distintas; la tabla correcta depende de la lengua concreta del nombre.

</details>

3. ¿Qué hace complejo al devanagari para la composición?

<details><summary>Respuesta</summary>

La vocal inherente, los signos dependientes que pueden colocarse antes de la consonante y las ligaduras de consonantes. El programa y la fuente deben formar el texto, no solo dibujar letras.

</details>

4. ¿Cuándo es legítimo usar más de una forma del mismo nombre?

<details><summary>Respuesta</summary>

Cuando cada lugar tiene una regla declarada, por ejemplo la forma de uso en el texto y la grafía de portada en la bibliografía, o cuando el cambio de forma expresa algo en la narración y se ayuda al lector.

</details>

5. ¿Cómo detectas una letra de otro alfabeto?

<details><summary>Respuesta</summary>

Examinando los códigos de los caracteres o buscando rangos de otra escritura donde no se esperan. La vista sola no basta porque las formas pueden ser idénticas.

</details>

6. ¿Qué norma usarías en una guía de viaje y en un manual de filología?

<details><summary>Respuesta</summary>

En la guía, una transcripción cómoda para pronunciar, con las formas consagradas. En filología, una transliteración declarada y reversible, con diacríticos.

</details>

7. ¿Por qué una mayúscula automática puede fallar?

<details><summary>Respuesta</summary>

Porque no todas las escrituras tienen mayúsculas y las que las tienen siguen convenciones distintas sobre acentos. El estilo automático puede no hacer nada o alterar el texto.

</details>

8. ¿Qué harías ante la preferencia de una autora viva?

<details><summary>Respuesta</summary>

Respetar su grafía, registrarla como excepción con su motivo y vincular las variantes en los datos de autoridad.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Transliteración | Transliteration | Representación regular de letras de un sistema con las de otro |
| Transcripción | Transcription | Representación del sonido según un idioma receptor |
| Forma consagrada | Established form | Grafía que el público ya reconoce |
| Abugida | Abugida | Sistema de consonantes con vocal inherente modificable |
| Abyad | Abjad | Sistema que escribe sobre todo consonantes |
| Ligadura o conjunto | Ligature, conjunct | Forma que une dos o más signos |
| Griego politónico | Polytonic Greek | Griego con varios acentos y espíritus |
| Romanización | Romanization | Paso de otra escritura al alfabeto latino |
| Homógrafo de códigos | Homoglyph | Carácter que se ve como otro pero tiene código distinto |
| Cotejo u ordenación | Collation | Reglas para ordenar texto según el idioma |
| Autoridad de nombres | Name authority | Registro que vincula formas de un mismo nombre |

## Evidencia y criterio de aceptación

**Artefacto:** `guia-transliteracion.md` y `tabla-nombres.csv`.

Lista de verificación:

- Identifica idioma, público y función.
- Nombra la norma base con fuente y fecha.
- Presenta la tabla de equivalencias y diez nombres o más.
- Cada excepción tiene motivo.
- Describe cómo detectar letras infiltradas.
- Da instrucciones ejecutables a quien no lee la escritura y nombra a quien revisa.

Rúbrica breve:

- **Insuficiente:** tabla sin fuente, nombres mezclados o sin excepciones razonadas.
- **Suficiente:** norma clara, aplicada sin contradicciones y con instrucciones básicas.
- **Sólido:** además, resuelve índice y metadatos, anticipa problemas de composición y declara qué requiere confirmación competente.

## Límites

Esta clase no enseña a leer ninguna escritura ni reemplaza a una persona competente. Las tablas de romanización difieren entre instituciones, países y disciplinas, y cambian; verifica la versión que cites. Los ejemplos de equivalencias de los casos son ilustrativos y no constituyen una norma.

Las decisiones sobre nombres de lugares y personas pueden tener carga política o identitaria. No hay una regla neutral; lo honesto es explicar el criterio. Los nombres de personas son datos personales: respeta la privacidad y las preferencias.

La IA puede proponer romanizaciones plausibles y equivocadas. No la uses como fuente; contrasta con tablas y con lectores, y declara su uso. En accesibilidad, los lectores de pantalla pronuncian según el idioma declarado, así que etiqueta las citas en otras lenguas y evita presentarlas como imágenes.

### ¿Puedo copiar un nombre de una enciclopedia?

Puedes usarla como pista, no como autoridad única. Contrasta con un catálogo de biblioteca, con las publicaciones de la persona o con la editorial que ya publicó su obra, y registra de dónde salió la forma.

### ¿La romanización debe ser la misma en todas las ediciones?

No necesariamente. Cada idioma de llegada tiene sus convenciones, y un nombre puede escribirse de un modo en la edición española y de otro en la francesa. Lo que debe ser estable es la identidad en los registros de autoridad y en los metadatos, donde conviene guardar la forma original para relacionarlas.

### ¿Tengo que escribir también el original?

Depende del libro. En académicos suele ser útil la primera vez; en narrativa suele estorbar. Decide y aplica.

### ¿Qué hago si dos normas reconocidas discrepan?

Elige la que mejor sirve a tu público y declárala. La coherencia interna importa más que la elección concreta.

## Fuentes

- Library of Congress y American Library Association, *ALA-LC Romanization Tables*. https://www.loc.gov/catdir/cpso/roman.html Qué respalda: tablas de romanización para numerosas escrituras. (oficial, consultada el 2026-12-26)
- ISO 9, *Information and documentation — Transliteration of Cyrillic characters into Latin characters*. Qué respalda: transliteración regular del cirílico. (sugerida, no consultada en esta versión)
- Consorcio Unicode, *The Unicode Standard*, versión vigente. Qué respalda: codificación y propiedades de las escrituras. (sugerida, no consultada en esta versión)
- Real Academia Española y Asociación de Academias de la Lengua Española, *Ortografía de la lengua española*. Qué respalda: criterios sobre transcripción de nombres en español. (sugerida, no consultada en esta versión)
- Daniels, Peter T. y Bright, William (eds.). *The World's Writing Systems*, Oxford University Press. Qué respalda: tipología y rasgos de los sistemas de escritura. (sugerida, no consultada en esta versión)

## Conexiones y siguiente paso

Esta clase se apoya en Escrituras de derecha a izquierda (RTL), de la que toma la idea de que cada sistema exige su revisión, y en Tipografía multilingüe y codificación Unicode para las nociones de código y glifo. Dialoga con los datos de autoridad y control de nombres vistos en el bloque de metadatos. La siguiente clase, Metadatos y precios internacionales, toma estos nombres ya fijados y los lleva a las fichas de cada edición, con su idioma, su ISBN, su moneda y sus territorios, que deben ser tan coherentes como los nombres que acabas de ordenar.

---

<div align="center">

**[← Clase 31.11](../../31/11/README.md) · [📘 Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 31.13 →](../../31/13/README.md)**

[⏮ Bloque 30](../../../partes/30-bibliotecologia-catalogacion-y-preservacion.md) · [Bloque 32 ⏭](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
