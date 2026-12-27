<div align="center">

# 📗 Clase 19.20 — Tipografía para correctores: comillas, rayas, espacios

**Bloque 19 · Corrección y edición profesional · clase 20 de 36**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 19.19](../../19/19/README.md) · [📘 Bloque 19](../../../partes/19-correccion-y-edicion-profesional.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 19.21 →](../../19/21/README.md)**

[⏮ Bloque 18](../../../partes/18-oratoria-y-entrevista.md) · [Bloque 20 ⏭](../../../partes/20-construccion-integral-de-un-libro.md)

</div>

---

**Roles que más usan esta parte:** [Editor/a de adquisiciones](../../../roles/editor-adquisiciones.md) · [Editor/a de desarrollo](../../../roles/editor-desarrollo.md) · [Editor/a de línea y corrector/a de estilo](../../../roles/editor-linea-correccion-estilo.md) · [Corrector/a ortotipográfico y de pruebas](../../../roles/corrector-ortotipografico.md) · [Lector/a editorial y dictaminador/a](../../../roles/lector-editorial-dictaminador.md) · [Editor/a de revista y publicaciones seriadas](../../../roles/editor-revista.md)

## Antes de empezar

En la corrección ortotipográfica viste que hay convenciones sobre cómo se presentan los signos, y en la clase sobre normas académicas aprendiste a distinguir regla, recomendación y descripción. Ahora bajamos al nivel más menudo del oficio: el carácter. Un guion donde iba una raya o un espacio que se corta mal parecen detalles, pero se repiten cientos de veces y el lector los percibe como ruido.

El caso conductor es ficticio. Mirta Santana corrige una novela corta de un autor novel, *La noche del pozo*, con muchos diálogos. El archivo llega con comillas rectas, guiones que hacen de raya, dobles espacios, puntos suspensivos escritos como cuatro puntos y porcentajes pegados a la cifra. El autor dice que «se ve bien en mi pantalla».

Vas a producir `guia-de-signos.md`, una guía personal con ejemplos, y `pagina-corregida.md`, una página corregida con ella.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Distinguir guion, raya y signo menos por su forma y función.
2. Puntuar diálogos e incisos en español con rayas.
3. Usar y anidar comillas, y colocar la puntuación respecto de ellas.
4. Controlar espacios: ausentes, obligatorios, finos y de no separación.
5. Aplicar cursiva y versalitas con criterio y no como adorno.
6. Neutralizar los automatismos del procesador y comprobar el resultado en la salida final.

## Por qué importa

La tipografía que corrige un corrector es parte de la lengua escrita: indica quién habla, dónde termina una cita, qué es una palabra extranjera, qué número va con qué unidad. Cuando falla, el lector tiene que reconstruir lo que el signo debía decirle. En un diálogo mal puntuado puede llegar a atribuir una frase a la persona equivocada.

Además, es el terreno donde las máquinas se entrometen más. El procesador cambia signos mientras escribes, el formato se pierde al copiar entre programas y una fuente puede no contener un carácter. Saber mirar bajo la superficie evita llegar a la imprenta con sorpresas.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Comillas | Encierran citas y se anidan en orden | Muestran dónde empieza y acaba lo ajeno |
| Raya | Marca intervenciones e incisos | Ordena quién dice qué |
| Guion | Une o divide | No debe sustituir a la raya |
| Espacios | Separan o mantienen unido | Evitan cortes y ríos |
| Cursiva y versalitas | Destacan con función | Señalan títulos, voces ajenas y jerarquías |
| Automatismos | Reemplazan caracteres | Introducen errores invisibles |

## La idea, paso a paso

### El carácter es un código, no un dibujo

Cada signo de un archivo es un carácter con un código propio en el estándar Unicode, y lo que ves es el dibujo que la fuente tipográfica le asigna. Dos signos casi iguales en pantalla pueden ser códigos distintos, y un programa los trata distinto: al buscar, al cortar la línea o al leer en voz alta.

Para quien corrige, esto tiene una consecuencia práctica: no te fíes solo del ojo. Activa la vista de caracteres ocultos del procesador, usa la búsqueda y, ante la duda, consulta el código. La raya es U+2014; la semirraya, U+2013; el guion común, U+002D; el signo menos, U+2212; el espacio de no separación, U+00A0; el fino de no separación, U+202F; los puntos suspensivos como un solo carácter, U+2026.

### Guion, raya y menos

![Comparación entre guion, raya y signo menos por su longitud, su función y su comportamiento al final de línea](../../../assets/diagramas/clases/19-20-1.svg)

La figura separa tres trazos que el teclado y el ojo confunden. El guion es corto y trabaja dentro de palabras o entre cifras: «teórico-práctico», «1914-1918», «el eje Madrid-Lima» y la división a final de línea. La raya es larga y trabaja entre frases o palabras: diálogos e incisos. El signo menos pertenece a la matemática y a las temperaturas: «−5 °C». La comparación deja de bastar con la semirraya, de longitud intermedia: en la tradición tipográfica inglesa tiene usos propios, y en español su empleo es limitado; si una casa la usa, la hoja de estilo debe decirlo.

El error de partida de *La noche del pozo* es el más común: el autor escribe «- No bajes - dijo ella». Los guiones hacen de raya, hay espacios donde no van y, al final de línea, el guion puede quedar separado de su palabra. Se sustituye por rayas, con sus reglas de espacio.

### La raya en el diálogo

En español, cada intervención de un personaje se abre con raya, pegada a la primera palabra. Los comentarios del narrador se intercalan entre rayas, con la de apertura pegada al inciso y separada de lo anterior por un espacio; la de cierre, pegada al final del inciso.

Hay dos casos que conviene distinguir porque cambian mayúsculas y puntos.

*Caso A: el inciso empieza con un verbo de habla* (decir, preguntar, responder, susurrar). El narrador continúa la oración del personaje. El verbo va en minúscula aunque lo anterior termine en signo de interrogación, y el punto que corresponde a la frase del personaje se coloca después de la raya de cierre: «—No bajes al pozo —dijo ella—. Está oscuro». Sin continuación: «—No bajes —dijo ella». Con pregunta: «—¿Vas a bajar? —preguntó él».

*Caso B: el inciso no es un verbo de habla.* Describe una acción. Lo que dice el personaje se cierra con su punto antes de la raya, y el inciso empieza con mayúscula: «—No bajes. —Le sujetó el brazo—. Está oscuro». Si no hay continuación: «—No bajes. —Le sujetó el brazo».

El mecanismo para decidir es preguntar si el texto del narrador podría completar la frase como «…dijo». Si sí, es verbo de habla. Verbos como «sonrió» o «suspiró» son discutidos: muchos manuales los tratan como acción, porque no se «sonríe» una frase; otros admiten algunos como verbos de habla cuando describen la manera de decir. Decide, anótalo en la hoja y sé constante.

Cuando el inciso debe ir seguido de dos puntos o coma, el signo va después de la raya de cierre: «—Solo te pido una cosa —dijo él—: no me esperes».

Cuando una intervención larga ocupa varios párrafos, los párrafos siguientes al primero no abren con raya sino con comillas de cierre, según la convención ortográfica, para indicar que sigue hablando la misma persona. Es un caso poco frecuente y conviene comprobarlo en la obra académica.

### La raya en incisos fuera del diálogo

En la prosa, las rayas encierran aclaraciones: «El pozo —que nadie usaba desde hacía años— seguía allí». Aquí ambas rayas aparecen siempre, aunque el inciso termine la oración: «Volvió al pozo —el de siempre—». Es un contraste con el diálogo, donde la de cierre se omite si el inciso acaba el párrafo. Las comas y los paréntesis son las otras dos formas de incisar; la raya marca una separación intermedia. Si hay tres incisos con raya en una misma oración, el problema es de estilo, no de tipografía.

### Comillas y su anidamiento

La ortografía académica recomienda usar en primer lugar las comillas angulares o latinas « », después las inglesas “ ” dentro de ellas, y las simples ‘ ’ en un tercer nivel: «Me dijo: “El letrero ponía ‘agua’, pero no había”». En muchos países americanos las comillas inglesas como primer nivel son de uso habitual. Lo importante es que la hoja declare el orden y que no se mezclen.

Las comillas rectas (") son un residuo del teclado. Se sustituyen por las tipográficas, cuidando la dirección. El apóstrofo es otro carácter que suele salir mal: en una abreviación de año o en una voz coloquial, el autocorrector puede poner una comilla de apertura donde debe ir la forma de cierre, que es la del apóstrofo.

La puntuación de la oración principal va fuera de las comillas: «La llamaban “la pozera”». Así también el punto final: «Respondió: “No”.». Y aunque dentro haya un signo de interrogación, se cierra con punto fuera: «Preguntó: “¿Vienes?”.». En inglés la costumbre es distinta, y por eso los textos traducidos arrastran puntos dentro de las comillas.

Las comillas y la cursiva no se suman por defecto para la misma función. Los títulos de libros van en cursiva; los de capítulos o artículos, entre comillas. Un título de libro en cursiva y entre comillas es redundante.

### Signos de apertura, puntos suspensivos y otros

En español son obligatorios los signos de apertura ¿ ¡, colocados donde empieza la interrogación o exclamación, que puede no ser el inicio de la oración: «Y si baja, ¿quién lo saca?».

Los puntos suspensivos son tres. Ni dos ni cuatro. Van pegados a lo anterior y, si cierran la oración, no se añade punto; sí puede seguirlos una coma: «Pensó en la cuerda..., en la lámpara». Para una omisión dentro de una cita, se escriben entre corchetes o paréntesis, según la convención adoptada: «[...]».

Los signos de puntuación no llevan espacio delante y sí después, salvo cierres. Si el autor vive en un país donde en otra lengua se escribe con espacio antes de dos puntos, como el francés, puede arrastrar el hábito.

### Espacios que se ven y que no

Muchos problemas de espacios son invisibles. El doble espacio entre palabras o tras el punto viene de la máquina de escribir. Se elimina con una búsqueda repetida hasta que no queden. Los tabuladores y varios espacios usados para sangrar o centrar se sustituyen por estilos de párrafo; si no, la maqueta se deshace.

El *espacio de no separación* impide que la línea se rompa entre dos elementos que deben ir juntos: entre cifra y unidad («250 g»), en «10 %», entre la inicial y el apellido, entre «siglo» y su número. El *espacio fino* es más estrecho y se usa, según la casa, en grupos de cifras o antes del símbolo de porcentaje. La ortografía académica indica separar la cifra del símbolo de porcentaje y de las unidades; las excepciones, como los grados de ángulo («90°»), se consultan. La temperatura se escribe «20 °C».

Para millares, la ortografía desaconseja el punto y prefiere un espacio en números de cinco o más cifras («25 000»), y ninguno en los de cuatro («2500»). Los años no se separan. Las casas de ciertos países mantienen otras costumbres; declara la tuya.

Las abreviaturas llevan punto y, con ordinales, el punto va antes de la letra volada: «1.º», «2.ª», «n.º». Las siglas y los símbolos no llevan punto.

### Cursivas y versalitas

La cursiva señala lo que tiene un estatus distinto: títulos de obras, voces extranjeras sin adaptar, nombres de embarcaciones, el uso metalingüístico de una palabra («la palabra *pozo*»). También el énfasis, con medida: tres palabras en cursiva por párrafo ya no destacan nada.

Tres criterios de ejecución: la puntuación que no pertenece al fragmento destacado queda en redonda; dentro de un texto ya en cursiva, lo que debería ir en cursiva pasa a redonda; y la cursiva se aplica con un estilo de carácter, no con formato manual, para que sobreviva a la maquetación.

Las versalitas son mayúsculas del tamaño aproximado de las minúsculas. La tradición tipográfica las usa para siglos en números romanos, para algunas siglas largas y para jerarquías en bibliografías o teatro. Las versalitas simuladas por el programa, que solo reducen mayúsculas, se ven más débiles que las diseñadas por la fuente. Si la fuente no las tiene, mejor no forzarlas.

La negrita y el subrayado son extraños en una novela; las mayúsculas sostenidas para gritar, también. Si el autor las usa, se propone una alternativa y se consulta.

### Los automatismos del procesador

Un procesador con autocorrección reemplaza mientras escribes: comillas rectas por inglesas, dos guiones por una raya o semirraya, tres puntos por el carácter único, minúscula por mayúscula tras un punto de abreviatura, fracciones y ordinales en formato volado. Algunos aciertos se vuelven errores: la mayúscula automática después de «etc.» o «p. ej.»; la conversión en inglesas cuando quieres angulares; un apóstrofo con dirección invertida.

La decisión sensata es revisar la configuración de autocorrección antes de empezar y desactivar lo que choca con la hoja. No corrige lo ya escrito: para eso hacen falta búsquedas. Al pegar texto de otro programa, de un correo o de una web, pueden entrar espacios de no separación donde no convenía o comillas de otro idioma.

El idioma del texto también importa: si el párrafo está marcado como otra lengua, las comillas automáticas y el corrector ortográfico seguirán esas reglas.

### Pensamientos, voces recordadas y citas dentro del diálogo

Los manuscritos de ficción mezclan capas de voz, y cada una pide una decisión. El pensamiento de un personaje suele marcarse con comillas o con cursiva, o dejarse integrado en la narración sin marca: «No bajaría, pensó». Las tres soluciones funcionan. Lo que confunde es alternarlas sin motivo. Pregunta al autor qué efecto busca y anota la respuesta.

La voz recordada dentro de una intervención va entre comillas: «—Mi madre decía: “El pozo no perdona” —recordó él—». Observa que las comillas cierran antes del inciso y que no se duplican rayas. Si la cita recordada es larga, hasta el punto de convertirse en un relato dentro del relato, puede merecer párrafos propios; entonces la decisión es de estructura y se consulta.

Los mensajes escritos que aparecen en la historia, como una nota en la puerta o un texto en un teléfono, admiten comillas, cursiva o un bloque sangrado. La elección es de diseño y de continuidad: la misma clase de mensaje debe verse igual cada vez. Un sangrado hecho con espacios o tabuladores se deshará en la maqueta; usa un estilo de párrafo.

### Cifras, ordinales, abreviaturas y símbolos

Los signos que rodean los números forman una familia con reglas propias. Los números romanos de siglos, tomos y reyes no llevan punto y se prefieren en mayúsculas o versalitas según la casa: «siglo XIX», «Alfonso X». Los ordinales con cifra llevan el punto antes de la letra volada: «3.er piso», «5.ª edición». El punto no se suprime por estética; sin él, el signo puede confundirse con el de grado.

Las abreviaturas acortan palabras y terminan en punto: «pág.», «núm.», «Sra.». El punto de abreviatura que coincide con el final de oración no se duplica. Los símbolos, en cambio, no llevan punto ni plural: «kg», «h», «km». Las siglas se escriben sin puntos en el uso actual: «ONU». Una siglación con plural se expresa en el artículo («las ONG»).

En ficción, las cantidades suelen escribirse con palabras, sobre todo en los diálogos, donde una cifra suena a informe. Las excepciones habituales son años, direcciones, matrículas y medidas técnicas. Esta es una preferencia editorial, no una regla ortográfica: pertenece a la hoja.

### Títulos, rótulos y puntuación que sobra

Los títulos y encabezados no llevan punto final, aunque el automatismo o el autor lo pongan. Tampoco los pies breves que funcionan como rótulos, según la casa; decide y aplica. Si un título incluye interrogación, lleva sus dos signos y nada detrás. Si contiene comillas o cursiva, revisa que el índice del libro reproduzca el mismo tratamiento: un sumario generado automáticamente puede perder las cursivas o conservar un punto que ya borraste en el texto.

Los guiones bajos o asteriscos que algunos autores usan para marcar cursiva o separar escenas deben convertirse en lo que representan: un estilo de carácter o un separador de escena definido. Un separador es un elemento de diseño; si se escribe con tres asteriscos y saltos de línea vacíos, la maqueta puede dejarlo al pie de página o perderlo.

### Buscar con patrones

La búsqueda simple encuentra cadenas exactas. Muchos procesadores permiten además comodines o expresiones regulares, con las que se pueden buscar patrones: una cifra pegada a una letra, un guion al comienzo de párrafo, una comilla recta. La sintaxis cambia entre programas, así que consulta la ayuda del tuyo y prueba sobre una copia.

El método seguro tiene tres pasos: buscar sin reemplazar y contar las coincidencias; revisar una muestra para ver qué más encaja en el patrón; reemplazar de una en una o, si la muestra es limpia, en bloque, y releer después. Guarda una copia anterior con otro nombre. Un reemplazo mal definido que dura semanas en el archivo se vuelve muy difícil de deshacer, porque otras correcciones se han montado encima.

Anota los patrones que te funcionan. Se vuelven una pequeña caja de herramientas que acorta la pasada mecánica en cada encargo, siempre que la revises antes de aplicarla a un texto distinto.

### Poner la guía a prueba

Una guía de signos sirve cuando responde antes de que dudes. Organízala por situación y no solo por signo: «quiero intercalar lo que hace el personaje», «quiero escribir un porcentaje», «quiero citar dentro de una cita». Así encuentra la solución quien no conoce el nombre del carácter. Incluye el ejemplo incorrecto, porque reconocer el error visualmente es lo que más se necesita al corregir.

Revísala cuando recibas un tipo de texto nuevo. Un manual técnico, una obra de teatro o un recetario traerán casos que una novela no tiene. La guía personal crece con los encargos; la hoja de estilo de cada libro toma de ella lo que corresponde y fija las elecciones.

### Cómo escribir los signos sin interrumpir la lectura

Saber qué signo va no sirve si escribirlo cuesta tanto que acabas usando el más parecido. Cada sistema operativo y cada programa ofrecen vías distintas: combinaciones de teclas, la ventana de insertar símbolo, atajos propios o sustituciones automáticas configuradas por ti. Dedica unos minutos a fijar las que usarás a diario: raya, comillas angulares de apertura y cierre, espacio de no separación y puntos suspensivos.

Una sustitución propia, como convertir una secuencia poco probable en una raya, es cómoda y segura mientras la secuencia no aparezca en el texto por otra razón. Antes de adoptarla, búscala en el manuscrito. Comprueba también que funciona igual en los comentarios y en el control de cambios, porque algunos programas aplican la autocorrección de manera distinta allí.

### Signos y control de cambios

Las correcciones tipográficas son las que peor se ven en el control de cambios. Un guion sustituido por una raya puede parecer, en pantalla, una marca sin diferencia; un espacio de no separación que reemplaza a uno común es casi invisible. El autor que recibe cientos de marcas así puede aceptarlas sin leer o rechazarlas todas, y ninguna de las dos cosas ayuda.

Una solución habitual es separar: hacer las sustituciones mecánicas en una ronda previa, describirlas en la nota de envío con ejemplos y cantidades verificadas, y reservar el control visible para lo que requiere decisión. Esto solo es legítimo si el autor y la casa lo han acordado. Conserva siempre el original sin tocar para poder comparar y mostrar qué cambió.

### Cuándo dos normas conviven en un libro

Un libro puede contener partes que siguen convenciones distintas: un epígrafe en inglés con sus comillas y su puntuación, una carta escaneada, un fragmento de código o una dirección electrónica. En el epígrafe en otra lengua, la puntuación interna sigue las reglas de esa lengua; la que lo rodea, las del español. En las direcciones y en el código no se toca nada: ni se sustituyen comillas ni se insertan espacios, porque dejarían de funcionar. Protege esas zonas antes de lanzar cualquier reemplazo y decláralas en la hoja como excluidas.

El mismo criterio vale para nombres comerciales que usan mayúsculas o signos poco habituales. Se respeta la grafía de la marca cuando es la forma con la que el lector la reconocerá, sin dejar que rompa la puntuación de la oración. Si una oración empieza con un nombre así y queda extraña, suele ser preferible reordenarla y proponer el cambio al autor.

### Qué hacer con lo que no dominas

Encontrarás signos fuera de tu repertorio: caracteres de otra lengua en un nombre, diacríticos poco comunes, símbolos de una disciplina. No los sustituyas por el parecido que tengas a mano. Cópialos de una fuente fiable, confirma la grafía con el autor y comprueba que la tipografía del libro los contiene. Si la fuente no los tiene, aparecerá un recuadro vacío o una letra de otra familia; es un problema que hay que avisar a maquetación antes de las pruebas, no después.

### Ordenar la pasada

![Secuencia de cinco pasos para corregir signos: mostrar caracteres ocultos, buscar mecánicos, revisar diálogos, leer en contexto y comprobar la salida](../../../assets/diagramas/clases/19-20-2.svg)

El flujo sitúa lo mecánico antes que la lectura y la salida al final. Primero se ven los ocultos, para saber qué hay; luego las búsquedas quitan lo repetitivo; los diálogos se revisan aparte porque requieren juicio; después se lee; y por último se mira el PDF o el ebook, donde aparecen cortes que no existían en el archivo de trabajo. La figura no sustituye a la segunda lectura: un reemplazo mal hecho en el paso dos puede crear errores que solo se ven en el cuatro.

### La salida final

En pantalla de trabajo, la línea se reorganiza al cambiar el tamaño; en la maqueta, queda fija. Allí se revisan las rayas que quedan al final de línea separadas de su palabra, las cifras separadas de su unidad, los guiones de división consecutivos y las líneas con huecos excesivos. En un ebook el texto fluye y el lector cambia la fuente: los espacios de no separación y los caracteres que la fuente no tiene deben probarse en más de un dispositivo o programa. La corrección de ebooks tiene su propia clase.

Los lectores de pantalla interpretan los signos de manera variable: algunos pronuncian la raya, otros la omiten. No uses un carácter por su aspecto para una función que no es la suya, como el signo de multiplicación por una x.

## Ejemplo guiado

El texto es ficticio.

> - No bajes al pozo- dijo ella-. Hace 2 años que nadie baja....\
> -Y tú que sabes? - preguntó el - .\
> "Sé lo que me contaron", respondió, "que había 100% de humedad y 10km de galerías."

**Paso 1: ocultos.** Aparecen dobles espacios, guiones como raya y comillas rectas.

**Paso 2: mecánicos.** Cuatro puntos pasan a tres; guiones de diálogo a rayas; comillas rectas a la forma elegida, aquí angulares.

**Paso 3: diálogo.** La primera intervención tiene verbo de habla: punto tras la raya de cierre. La segunda es pregunta con verbo de habla: el verbo en minúscula, sin raya de cierre porque acaba el párrafo. La tercera, en el original, usa comillas como si fuera cita; como es el habla de la protagonista, se convierte en diálogo con raya.

**Paso 4: contenido.** Falta el signo de apertura en la pregunta, «que» interrogativo lleva tilde y «el» es pronombre: «él». «100%» y «10km» requieren espacio.

**Después.**

> —No bajes al pozo —dijo ella—. Hace dos años que nadie baja...\
> —¿Y tú qué sabes? —preguntó él.\
> —Sé lo que me contaron —respondió—: que había un 100 % de humedad y 10 km de galerías.

Varias decisiones merecen explicación al autor. «2 años» pasó a «dos años» por la regla de números en narración y diálogo de la hoja. «Hace dos años que nadie baja» termina con puntos suspensivos porque la intención es dejar la frase abierta; si no lo fuera, bastaría un punto, y eso se pregunta. El dato «100 % de humedad» es extraño en una conversación: no es un problema tipográfico, sino una consulta de contenido, y se anota aparte.

Un segundo detalle: el «que» tras los dos puntos queda en minúscula, porque los dos puntos tras «respondió» introducen aquí la continuación de la misma intervención.

### Un caso de inciso de acción

> —Dame la lámpara. —Extendió la mano sin mirarlo—. Y la cuerda.

«Extendió» no es verbo de habla, de modo que hay punto antes de la raya, mayúscula al inicio del inciso y punto tras la raya de cierre. Si Mirta lo cambiara por «—Dame la lámpara —dijo, extendiendo la mano—. Y la cuerda», sería una reescritura del autor, no una corrección.

### Un tercer fragmento: cuando no hay que tocar

> —Dice el abuelo que el agua «sabe a hierro» —comentó Nico—. Yo creo que sabe a moneda.

Aquí no hay nada que corregir, y conviene saber explicarlo. Las rayas están bien situadas, las comillas angulares marcan las palabras textuales del abuelo, el punto va tras la raya de cierre y «comentó» funciona como verbo de habla. Un corrector con prisa podría quitar las comillas por creerlas un énfasis. Antes de eliminar un signo, pregunta qué hace: en este caso, separa lo que dice el niño de lo que dijo otro.

La misma prudencia vale para los rótulos que reproducen la grafía de un cartel con faltas. Si el cartel del pozo dice «PROHIBIDO VAJAR», la falta es parte de la historia. Se deja, se anota en la hoja como deliberada y, si el diseño lo permite, se distingue visualmente del texto del narrador.

## Práctica

### Taller: guía y página

**Materiales:** una página con diálogos, cifras, títulos y comillas (propia, o la que escribas con errores sembrados); un procesador de texto; acceso a la ortografía o a una obra de dudas.

**Tiempo:** dos horas y cuarto.

1. **Exploración (20 minutos).** Activa los caracteres ocultos. Comprueba con búsquedas cuántos dobles espacios y comillas rectas hay.
2. **Guía (45 minutos).** En `guia-de-signos.md`, para cada signo: nombre, carácter, código si lo conoces, cuándo se usa, ejemplo bueno, ejemplo malo y cómo se escribe en tu teclado.
3. **Configuración (10 minutos).** Revisa la autocorrección y anota qué desactivas y por qué.
4. **Corrección (40 minutos).** Corrige una copia y guárdala como `pagina-corregida.md`. Registra cada cambio que no sea mecánico.
5. **Prueba de salida (20 minutos).** Exporta a PDF. Estrecha los márgenes y observa qué se rompe. Añade espacios de no separación donde haga falta.

Entrega la guía, la página original, la corregida y una lista de dudas.

## Ejercicios

### 1. Identifica el trazo

Para cada caso di qué signo va: intervalo de años; número negativo; inciso en una oración; división de palabra.

**Criterio de aceptación:** cuatro respuestas con razón. **Solución:** guion; signo menos; raya (o coma); guion.

### 2. Puntúa el diálogo

Puntúa: «no sé dijo tal vez mañana cerró la ventana y no respondas». Asigna intervenciones y narración como quieras.

**Criterio:** al menos un inciso de habla y uno de acción, puntuados correctamente. **Pista:** decide primero qué es voz y qué es narrador.

### 3. Comillas anidadas

Escribe una oración con tres niveles.

**Criterio:** orden declarado, puntuación fuera y sin comillas rectas. **Solución comentada:** «Dijo: “El cartel decía ‘peligro’ y nada más”».

### 4. Espacios que no se ven

Toma una página con cifras y unidades y localiza dónde necesitan espacio de no separación.

**Criterio:** justificas cada uno por el riesgo de corte. **Pista:** reduce el ancho de la página para ver qué se separa.

### 5. Caza del autocorrector

Escribe en tu procesador una frase con «etc. y», una abreviatura y un apóstrofo, y anota qué cambia solo.

**Criterio:** identificas al menos un cambio automático y cómo evitarlo.

### 6. Cursiva con criterio

Recibes un párrafo con siete palabras en cursiva. Decide cuáles conservar.

**Criterio:** cada cursiva conservada tiene una función de las descritas; el resto se quita o se consulta.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Guiones en lugar de rayas | Teclado sin raya | Atajo o autocorrección configurada y búsqueda |
| Raya de cierre separada | Espacio antes del cierre | Pegar al inciso |
| Mayúscula en «Dijo» | Automatismo tras signo de interrogación | Minúscula con verbo de habla |
| Punto dentro de comillas | Hábito del inglés | Punto fuera en español |
| «10km» o «100%» | Escritura rápida | Espacio de no separación |
| Comillas mezcladas | Varias fuentes pegadas | Fijar en hoja y buscar |
| Dobles espacios | Hábito de máquina | Buscar hasta cero |

El error que más se escapa es el del reemplazo global: cambiar todos los guiones por rayas convierte «teórico-práctico» en una raya y rompe los intervalos. Reemplaza solo con un patrón acotado, por ejemplo el guion al comienzo de párrafo seguido de espacio, y revisa cada resultado. El segundo es corregir la tipografía de una cita documental que debía mantenerse.

## Autoevaluación

**1. ¿Qué diferencia de función hay entre guion y raya?**

<details><summary>Respuesta</summary>

El guion une o divide dentro de palabras y cifras; la raya abre intervenciones y encierra incisos en la oración.

</details>

**2. ¿Cómo se escribe un inciso de habla tras una pregunta?**

<details><summary>Respuesta</summary>

Con el verbo en minúscula: «—¿Vienes? —preguntó».

</details>

**3. ¿Y uno que describe una acción?**

<details><summary>Respuesta</summary>

La intervención se cierra con su punto antes de la raya y el inciso empieza con mayúscula: «—Ven. —Abrió la puerta—».

</details>

**4. ¿Dónde va el punto de «Preguntó: “¿Vienes?”»?**

<details><summary>Respuesta</summary>

Fuera de las comillas de cierre, además del signo de interrogación interior.

</details>

**5. ¿Para qué sirve el espacio de no separación?**

<details><summary>Respuesta</summary>

Para que dos elementos que forman una unidad no queden en líneas distintas, como cifra y unidad.

</details>

**6. ¿Por qué no basta mirar la pantalla?**

<details><summary>Respuesta</summary>

Porque caracteres parecidos tienen códigos distintos y la maqueta final puede cortar o sustituir lo que en el procesador se veía bien.

</details>

**7. ¿Puede la cursiva ir en una coma que sigue a un título?**

<details><summary>Respuesta</summary>

La puntuación que no pertenece al elemento destacado queda en redonda.

</details>

**8. ¿Qué pasa con la raya de cierre si el inciso termina el párrafo?**

<details><summary>Respuesta</summary>

En diálogo se omite; en un inciso de prosa fuera del diálogo se mantiene.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Raya | em dash | Trazo largo para diálogos e incisos |
| Guion | hyphen | Trazo corto que une o divide |
| Comillas angulares | angle quotation marks | Comillas « », recomendadas como primer nivel |
| Espacio de no separación | non-breaking space | Espacio que impide el corte de línea |
| Versalitas | small capitals | Mayúsculas de altura cercana a la minúscula |
| Inciso | parenthetical | Segmento intercalado en la oración |
| Autocorrección | autocorrect | Reemplazo automático mientras se escribe |

## Evidencia y criterio de aceptación

El artefacto es `guia-de-signos.md` con ejemplos y `pagina-corregida.md`.

Lista de verificación:

- La guía cubre comillas, raya, guion, espacios, cursiva y versalitas.
- Cada entrada tiene ejemplo correcto e incorrecto.
- La página no contiene comillas rectas, guiones como raya ni dobles espacios.
- Los diálogos respetan las dos modalidades de inciso.
- Se anota qué se desactivó en la autocorrección.
- Se comprobó la salida en PDF u otro formato final.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Lista de signos sin ejemplos; errores persistentes en la página |
| Suficiente | Guía aplicable y página limpia |
| Sólido | Excepciones declaradas, salida comprobada y criterios trasladables a la hoja |

## Límites

La clase no trata el diseño de la página ni la elección de fuentes, que se profundizan en el bloque de tipografía, diseño y producción física. Las convenciones de comillas, millares, porcentajes y verbos de habla varían entre países y casas; las reglas académicas pueden actualizarse, así que verifícalas. Los atajos de teclado y menús dependen del programa y del sistema: consulta su ayuda.

Si usas herramientas automáticas o de inteligencia artificial para normalizar signos, compara siempre el resultado con el original: pueden reescribir palabras sin avisar. Registra su uso. No subas manuscritos inéditos sin permiso.

### ¿Vale la pena el espacio fino si nadie lo ve?

Se ve en la composición profesional, donde un espacio completo entre cifra y signo puede parecer excesivo. Si tu flujo no lo conserva, usa el de no separación y no introduzcas caracteres que luego se pierdan.

### El autor dice que en su pantalla se ve bien, ¿qué le respondes?

Que la pantalla de trabajo no es la salida. Muéstrale un ejemplo concreto: la misma página con el margen estrechado o exportada, con la cifra separada de su unidad. Explica que no cambias el contenido, sino los caracteres que permiten que se vea igual en cualquier sitio, y envíale la lista de cambios.

## Fuentes

- Real Academia Española y ASALE, *Ortografía de la lengua española*, Espasa, 2010: respalda el uso de comillas, raya, puntos suspensivos, símbolos y números. (ficha confirmada: http://catalogue.bnf.fr/ark:/12148/cb42370616r; consultada el 2026-12-25; contenido no consultado)
- José Martínez de Sousa, *Ortografía y ortotipografía del español actual*, Trea: respalda criterios editoriales de cursiva, versalitas y espacios. (ficha confirmada: http://catalogue.bnf.fr/ark:/12148/cb45631720m; consultada el 2026-12-25; contenido no consultado)
- Real Academia Española y ASALE, *Diccionario panhispánico de dudas*: respalda dudas concretas sobre signos. (verificada: https://www.rae.es/dpd/signos%20ortogr%c3%a1ficos; consultada el 2026-12-25)
- Unicode Consortium, *The Unicode Standard*: respalda la identificación de caracteres por código. (verificada: https://unicode.org/standard/principles.html; consultada el 2026-12-25)
- Robert Bringhurst, *The Elements of Typographic Style*, Hartley and Marks: respalda el sentido tipográfico de espacios y versalitas. (ficha confirmada: http://catalogue.bnf.fr/ark:/12148/cb42459814j; consultada el 2026-12-25; contenido no consultado)

## Conexiones y siguiente paso

Se apoya en la corrección ortotipográfica y en la hoja de estilo, donde registras tus decisiones sobre signos. Más adelante, la corrección de pruebas de imprenta y la de ebooks comprobarán que sobreviven a la salida, y la corrección de traducciones revisará las huellas de otras tipografías.

La clase siguiente lleva esta atención a los elementos que rodean el texto: las notas, la bibliografía y los índices, donde un signo o un número equivocado hace que el lector no pueda encontrar lo que buscaba.

---

<div align="center">

**[← Clase 19.19](../../19/19/README.md) · [📘 Bloque 19](../../../partes/19-correccion-y-edicion-profesional.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 19.21 →](../../19/21/README.md)**

[⏮ Bloque 18](../../../partes/18-oratoria-y-entrevista.md) · [Bloque 20 ⏭](../../../partes/20-construccion-integral-de-un-libro.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
