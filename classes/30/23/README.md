<div align="center">

# 📗 Clase 30.23 — Proyecto: catalogar una colección pequeña

**Bloque 30 · Bibliotecología, catalogación y preservación · clase 23 de 24**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 30.22](../../30/22/README.md) · [📘 Bloque 30](../../../partes/30-bibliotecologia-catalogacion-y-preservacion.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 30.24 →](../../30/24/README.md)**

[⏮ Bloque 29](../../../partes/29-revistas-y-publicaciones-seriadas.md) · [Bloque 31 ⏭](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md)

</div>

---

**Roles que más usan esta parte:** [Indexador/a y documentalista](../../../roles/indexador-documentalista.md) · [Bibliotecario/a y catalogador/a](../../../roles/bibliotecario-catalogador.md) · [Archivista y especialista en preservación digital](../../../roles/archivista-preservacion-digital.md) · [Mediador/a lector y bibliotecario/a escolar](../../../roles/mediador-lector-bibliotecario-escolar.md)

## Antes de empezar

Has aprendido a clasificar, a asignar encabezamientos, a describir con criterios de RDA e ISBD, a codificar en MARC, a controlar autoridades y a probar un catálogo. Ahora todo ocurre a la vez y sobre una colección real. La dificultad principal no es ningún paso aislado, sino mantener las decisiones iguales del primer registro al último.

Conviene tener a mano tus apuntes de Sistemas de clasificación: Dewey y CDU, Encabezamientos de materia y tesauros, Catalogación descriptiva: RDA e ISBD, Registros MARC en la práctica y Control de autoridades. También la colección que has ido usando, de entre quince y treinta libros. Si no tienes tantos, combina los tuyos con préstamos de una biblioteca, sin marcarlos.

El caso guía es ficticio. La Asociación de Vecinos de Cerro Alto tiene una estantería con veintidós libros donados: novelas, un manual de huerta, un libro infantil, una historia local, un diccionario y dos ediciones de la misma obra. Quiere que cualquiera pueda saber qué hay. Tú entregas el catálogo.

Tu producto es un **catálogo en MARC** de una colección pequeña, con sus **registros de autoridad** para los nombres repetidos y un **manual de decisiones**.

## Resultados de aprendizaje

Al terminar podrás:

1. Planificar un proyecto de catalogación con un manual de decisiones previo.
2. Describir cada libro desde su ejemplar y anotar la fuente de cada dato dudoso.
3. Asignar clasificación y materias de forma coherente en toda la colección.
4. Codificar registros MARC completos con indicadores y subcampos correctos.
5. Crear registros de autoridad y usarlos desde los registros bibliográficos.
6. Verificar con pruebas de estructura, cotejo y búsqueda, y documentar las correcciones.

## Por qué importa

Catalogar un libro suelto es un ejercicio. Catalogar veinte pone a prueba tus criterios: ¿el segundo manual de cocina va en el mismo número que el primero?, ¿cómo escribes el nombre de una autora que aparece con dos formas?, ¿la traducción es la misma obra que el original? Un catálogo sin consistencia obliga a quien busca a adivinar cómo pensó quien lo hizo.

Para una editorial o una persona que publica, el proyecto muestra con claridad qué datos faltan en los libros y cuánto cuesta reconstruirlos. Mejorar tu página de créditos es más fácil cuando has tenido que catalogar desde ella.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Manual | Fija reglas antes | Evita decisiones distintas |
| Fuente | Cada dato tiene origen | Permite comprobar |
| Autoridad | Forma única de nombres | Une las obras de una persona |
| Materias | Vocabulario controlado | Hace posible buscar por tema |
| MARC | Estructura común | Permite intercambiar |
| Pruebas | Búsquedas reales | Revelan fallos ocultos |

## La idea, paso a paso

### Delimitar el encargo

Antes de catalogar, escribe qué se entrega, para quién y con qué profundidad. Una biblioteca de barrio no necesita los detalles bibliológicos de un fondo antiguo. Define: número de libros, campos obligatorios y opcionales, vocabulario de materias, sistema de clasificación, idioma de catalogación, formato de entrega y criterios de aceptación.

Un proyecto pequeño se alarga por las preguntas que no se previeron. Haz una prueba con tres libros distintos, el más fácil, uno traducido y uno con datos contradictorios, y corrige el manual antes de seguir.

![Secuencia de seis fases: decidir el manual, inventariar, describir, asignar materias y clase, codificar en MARC con autoridades y verificar](../../../assets/diagramas/clases/30-23-1.svg)

La secuencia muestra que el manual va antes del primer registro y la verificación después del último. La conclusión que sostiene es que los errores de regla son más baratos cuando se descubren en la prueba de tres libros. Deja de valer como orden rígido: el manual se actualiza y los registros anteriores se revisan cuando cambia una regla.

### Estimar el esfuerzo sin fantasías

Catalogar un libro puede llevar unos minutos o una tarde, según su complejidad y tu experiencia. No uses una cifra ajena para prometer plazos. Mide tus tres libros de prueba, separa el tiempo de describir, de clasificar, de crear autoridades y de revisar, y proyecta a partir de ahí, con margen para los casos raros. Una antología con veinte autores puede costar más que diez novelas corrientes.

Anota el tiempo por tipo de libro. Al final sabrás que las traducciones tardan más por la identificación de la obra original, o que los libros sin fecha cuestan por la investigación. Esa información sirve para el siguiente encargo y para explicar a quien paga por qué «son solo veintidós libros» no es tan poco.

Define también cuándo parar. Si un dato no se encuentra tras buscar en el ejemplar y en una fuente fiable, se declara desconocido y se sigue. Perseguir un año de edición durante dos horas puede ser un gasto injustificado en una biblioteca de barrio y necesario en un fondo histórico: depende del encargo.

### El manual de decisiones

El manual es el corazón del proyecto. Cada regla se escribe en una línea con un ejemplo. Algunas que no pueden faltar:

- **Fuente principal:** la portada; lo que no esté allí se toma de la página de créditos o se pone entre corchetes con nota.
- **Mayúsculas:** criterio de la lengua del título.
- **Nombres:** forma autorizada; si no existe, fuente y decisión.
- **Fechas:** año de la publicación de esa edición; si no hay, una fecha aproximada marcada.
- **Clasificación:** sistema elegido, número de cifras máximo y regla para obras de ficción.
- **Materias:** lista de términos propios o vocabulario de referencia, y cuántos por libro.
- **Series y ediciones:** cuándo se anota la mención de serie y cómo se distinguen ediciones.
- **Ejemplares:** código único y estado.

Cuando aparezca un caso no previsto, decide, escribe la regla y revisa los anteriores si les afecta. Anota la fecha del cambio.

### El formulario de captura

Para no olvidar campos, prepara una hoja con una columna por dato y una fila por libro: código, título, subtítulo, responsabilidad, edición, lugar, editorial, año, páginas, altura, serie, ISBN, idioma, traducción, notas, clasificación, materias y observaciones. Añade una columna de «fuente o duda». La hoja es el borrador; el registro MARC sale después.

Esa separación ayuda por dos razones. Primero, permite revisar consistencia en columnas: al ordenar por editorial aparecen dos formas del mismo nombre, y al ordenar por materia aparecen sinónimos. Segundo, permite generar los campos con reglas y no a mano, lo que reduce errores de puntuación. Sea como sea, el registro final se comprueba contra el ejemplar, porque una hoja con errores produce registros perfectamente formados y equivocados.

Cuidado con los programas de hojas de cálculo: algunos convierten un ISBN largo en notación científica o quitan ceros iniciales. Configura la columna como texto antes de escribir.

### Obra, expresión, manifestación y ejemplar

La colección tiene dos ediciones de la misma obra. Recuerda los niveles: la **obra** es la creación abstracta, la **expresión** una versión, como una traducción, la **manifestación** una edición concreta y el **ejemplar** la copia que tienes. Dos ediciones distintas son dos manifestaciones, cada una con su registro bibliográfico; dos copias idénticas son un registro y dos ejemplares. Confundirlos infla el catálogo o esconde una edición.

**Ejemplo.** Dos copias de la misma novela, mismo ISBN y misma cubierta: un registro, dos códigos de ejemplar. La misma novela traducida por otra persona: otro registro, enlazado por título uniforme y por autoría.

### Inventariar

Asigna a cada ejemplar un código antes de catalogar, con una etiqueta que no dañe el libro. Registra en una tabla: código, título provisional, estado, ubicación. El inventario es tu control de que nada se pierde ni se cataloga dos veces.

### Describir

Toma cada libro y transcribe lo que dice. Título y subtítulo como aparecen en la portada, mención de responsabilidad, edición, lugar, editorial, año, extensión, dimensiones, serie, ISBN. Lo que deduces va entre corchetes. No copies datos de una tienda: con frecuencia difieren del ejemplar.

Datos contradictorios: si la portada da un año y la página de créditos otro, sigue tu regla y añade una nota. Si falta lugar, usa la forma que tu manual indique para «lugar desconocido» y anota qué buscaste.

### Puntuación y orden de la descripción

La descripción tiene una puntuación convencional que separa las áreas: los dos puntos antes del subtítulo, la barra antes de la mención de responsabilidad, el punto y coma entre elementos de la mención de publicación. En MARC, esa puntuación suele ir dentro de los subcampos según las convenciones de tu institución. Lo importante para el proyecto es elegir si la incluyes y aplicarlo a todos los registros.

No pongas punto final a unos títulos sí y a otros no sin criterio. Un catálogo con puntuación irregular se lee mal y puede afectar la ordenación. Si tu herramienta añade puntuación al mostrar, no la escribas además en el campo o verás dobles signos.

Para las mayúsculas, sigue la ortografía de la lengua del título. En español no se escriben con mayúscula inicial todas las palabras; copiar la tipografía de la portada, toda en capitales, sería transcribir el diseño y no el título.

### Clasificar con coherencia

Elige un solo sistema. Para veintidós libros, Dewey o CDU con pocas cifras basta. Ubica por el tema principal, no por el detalle curioso. Haz una tabla propia con los números usados y su significado en tu colección: así el segundo libro de un tema va donde el primero.

Para la ficción, muchas bibliotecas pequeñas usan un código propio de sección en lugar de un número decimal completo; si lo haces, decláralo. Los números de Dewey y CDU de los ejemplos de esta clase son orientativos y deben comprobarse con la edición que uses, porque las tablas cambian entre ediciones y una parte de ellas está sujeta a licencia.

### Materias

Elige entre dos y cuatro términos por libro, de una lista controlada. No mezcles sinónimos: «Huertos» o «Horticultura», no ambos. Distingue el tema de la forma: «Novela» describe un género, «Migración» describe un asunto. Si el vocabulario tiene relaciones, anótalas en tu lista.

### Casos difíciles que merecen regla propia

Las colecciones pequeñas tienen sorpresas. Una antología sin autor principal se registra por el título y sus compiladores como entradas secundarias. Un libro con dos autores lleva uno como principal y el otro en una entrada secundaria, según la regla que adoptes para el orden. Una obra en varios volúmenes puede llevar un registro para el conjunto con las partes anotadas, o un registro por volumen: elige según cómo se prestan.

Un libro sin fecha explícita exige buscar indicios, como el depósito legal o la impresión, y anotar la fecha aproximada entre corchetes. Una edición facsímil reproduce una antigua: el registro describe el facsímil que tienes y menciona el original en nota. Un folleto de pocas páginas puede catalogarse de forma sencilla o agruparse; que quede escrito.

No intentes resolverlos todos al principio. Cuando aparezca un caso, decide, escribe la regla y revisa si hay otros parecidos. Así el manual crece con la colección y refleja problemas reales, no imaginados.

### MARC: campos mínimos

![Cuatro capas de un registro catalográfico: identificación, descripción, acceso por nombres y materias y datos locales del ejemplar](../../../assets/diagramas/clases/30-23-2.svg)

Las capas muestran cómo se compone un registro. La conclusión es que un registro sin acceso por nombres y materias describe pero no permite encontrar. Deja de valer como estructura de archivo: en MARC los campos no se ordenan en bloques cerrados así.

Los campos que usarás con más frecuencia en el formato MARC 21 bibliográfico: **020** para el ISBN; **040** para la fuente de catalogación; **041** para lenguas cuando hay traducción; **080** para CDU y **082** para Dewey; **100** para el autor personal principal; **245** para el título; **250** para la edición; **264** para producción y publicación; **300** para la descripción física; **490** para la serie; **500** y **504** para notas; **650** para materia temática; **700** para otras personas. Cada campo tiene dos indicadores y subcampos identificados con un código.

Los indicadores no son adorno. En el 245, el primero señala si hay que generar un punto de acceso por título y el segundo cuántos caracteres se omiten al ordenar, por ejemplo un artículo inicial. En el 650, el segundo indicador identifica el vocabulario; si es una lista propia, se puede declarar con el indicador que señala fuente especificada y anotar la lista. Consulta siempre la documentación oficial, porque el detalle de cada campo está allí.

Un ejemplo ficticio y simplificado, para una historia local inventada. Contiene un error colocado a propósito en el título: intenta encontrarlo antes de seguir leyendo.

```text
020 ## $a 9789999900003
041 0# $a spa
082 04 $a 686.209
100 1# $a Ocampo, Pilar
245 14 $a La imprenta en los pueblos de la sierra / $c Pilar Ocampo
250 ## $a 1a ed.
264 #1 $a Robledal : $b Ediciones Marjal, $c 2024
300 ## $a 212 p. ; $c 22 cm
504 ## $a Incluye bibliografía e índice
650 #7 $a Imprenta $x Historia $2 lista-cerro-alto
```

El signo # representa un indicador en blanco. El ISBN es inventado y solo sirve de ejemplo. El error está en el segundo indicador del 245: el 4 haría omitir cuatro caracteres, pero «La » son tres contando el espacio, así que el catálogo ordenaría por «a imprenta». El valor correcto es 3.

El registro corregido lleva `245 13`. En la práctica real, muchos registros tienen este fallo, y detectarlo forma parte de la verificación.

### Autoridades

Para cada nombre que aparezca en dos o más registros, y para cualquiera con variantes, crea una autoridad: forma preferida, variantes, fuentes consultadas y notas. En formato MARC de autoridades, la forma preferida de persona va en el campo 100 y las variantes en 400. Un ejemplo ficticio:

```text
100 1# $a Ferrán, Remedios
400 1# $a Ferrán, viuda de
670 ## $a La imprenta en los pueblos de la sierra, 2024: p. 57
```

El campo 670 documenta la fuente. No juntes a dos personas por compartir apellido y no inventes fechas de nacimiento.

### Control de autoridades en la práctica del proyecto

No crees autoridades para todo desde el principio. Haz una lista de nombres que aparecen en la colección, incluidos traductores, ilustradores y editoriales que te interesen como punto de acceso. Ordénala y busca parecidos: «J. Varela» y «Julia Varela», «Ed. del Olmo» y «Ediciones del Olmo». Para cada par, pregunta qué prueba tienes de que son la misma entidad.

Si no la tienes, mantenlos separados y anota la duda. Unir dos personas por error es peor que dejar dos entradas, porque mezcla obras y es difícil de deshacer. Las editoriales, además, cambian de nombre y se fusionan; registra la forma que corresponde a la fecha de cada libro y, si lo sabes con fuente, relaciona las formas.

Cuando tengas la autoridad, copia la forma preferida desde ella y no la vuelvas a teclear. La mayoría de las divergencias nacen de escribir el mismo nombre dos veces.

### Validar

Validar significa comprobar que la estructura está bien: campos obligatorios presentes, indicadores con valores permitidos, subcampos con código, ISBN con dígito de control correcto. Muchas herramientas de edición de MARC ayudan, y una hoja propia también. El dígito de control del ISBN de trece cifras se comprueba multiplicando las cifras alternativamente por 1 y por 3 y verificando que la suma sea múltiplo de diez.

Validar no prueba que los datos sean verdaderos. Un registro perfectamente formado puede tener el título de otro libro.

### Probar las búsquedas

![Ciclo de cuatro pasos de revisión: validar estructura, comprobar con el ejemplar, probar búsquedas y corregir la regla](../../../assets/diagramas/clases/30-23-3.svg)

El ciclo muestra que la corrección de un error repetido cambia la regla y no solo el registro. Sostiene que las pruebas de búsqueda revelan lo que la validación no ve. Deja de valer si solo pruebas búsquedas que ya sabes que funcionan.

Haz tres tipos de prueba: por autor, incluyendo variantes; por título, incluido el artículo inicial; por materia, incluido un sinónimo que una persona podría usar. Anota lo esperado, lo obtenido y el fallo.

### Entrega y mantenimiento

Entrega los registros, las autoridades, el manual, la tabla de clasificación y materias usadas y un informe de decisiones abiertas. Explica cómo añadir un libro nuevo. El catálogo que no puede mantener otra persona muere cuando tú te vas.

### Publicar el catálogo de modo que se pueda usar

Un archivo MARC no lo abre cualquiera. Para la asociación, entrega además una lista legible ordenada por autor y otra por materia, generadas a partir de los mismos datos, y explica cómo pedir un libro. Si se sube a una herramienta en línea, comprueba quién la mantiene, qué datos personales aparecen y cómo se exporta si se abandona.

No publiques nombres de quienes donaron ni de quienes pidieron préstamos sin permiso. La ubicación se indica con el código de estante, no con la dirección de una casa particular. El catálogo debe servir para encontrar libros, no para exponer a personas.

Deja un mecanismo de correcciones: un correo o un cuaderno donde cualquiera anote que un libro no está o que un nombre está mal. Los usuarios encuentran errores que ninguna validación detecta.

### Revisión por pares y muestreo

Quien cataloga se vuelve ciego a sus propios errores. Pide a otra persona que revise una muestra sin explicarle qué buscar. Elige los registros con un método: uno de cada cuatro, más todos los que tengan una duda anotada. Entrégale el manual y los libros, no tus explicaciones, para comprobar si las reglas se entienden solas.

Con las diferencias que encuentre, clasifica: error de transcripción, regla ambigua, decisión discutible o error de la persona revisora. Cada categoría pide una acción distinta. Los errores de transcripción se corrigen; las reglas ambiguas se reescriben y se aplican a toda la colección; las decisiones discutibles se anotan y se dejan así con su motivo. No conviertas la revisión en un examen de quién tiene razón.

Si no tienes a nadie, deja pasar unos días y revisa en orden inverso, comparando contra el ejemplar. No sustituye una segunda mirada, pero descubre más que repasar inmediatamente lo que acabas de escribir.

### Del catálogo a los datos para otros

Un catálogo bien hecho puede exportarse. Los registros MARC pueden convertirse a otros formatos, como un archivo tabular o un esquema simple del tipo Dublin Core, que ya conoces de la parte de metadatos. En cada conversión se pierde detalle: un formato simple no distingue indicadores ni subcampos. Antes de convertir, decide qué campos importan y comprueba una muestra.

Guarda el original en MARC como versión maestra y genera las otras a partir de él. Si corriges un dato en la exportación y no en la fuente, la corrección desaparecerá la próxima vez. Esta regla, sencilla y poco respetada, evita catálogos que se contradicen entre sí.

Conserva también el manual junto a los datos. Quien herede el catálogo dentro de cinco años necesitará saber por qué hay códigos de sección propios o por qué la ficción no lleva número.

### Cómo redactar la nota de una decisión

Las notas del registro son para quien consulta; las decisiones del proyecto, para quien mantiene. No las mezcles. Una nota pública puede decir «Con prólogo nuevo» o «Título tomado de la cubierta». Una nota interna explica que la fecha se infirió del depósito legal o que dos formas de un nombre se unificaron con tal fuente.

Escribe las notas internas breves, fechadas y firmadas con iniciales. Si usas el formato MARC, hay campos previstos para notas locales y para notas de fuente; consulta la documentación antes de elegir y no inventes campos.

### Probar como lo haría una persona real

Las pruebas de búsqueda son más valiosas si imitan preguntas reales. Pide a tres personas que busquen algo sin indicarles cómo: un libro sobre plantar tomates, algo de una autora que recuerdan solo por el apellido, un cuento para un niño. Observa qué teclean, qué esperan y dónde se atascan. No las corrijas mientras buscan.

Las palabras que usen te dirán si tus materias coinciden con su lenguaje. Si alguien busca «tomates» y tu término es «Horticultura», quizá convenga una remisión o una nota. Si buscan por el apellido sin tilde y el sistema no lo encuentra, anota el problema: a veces es de la herramienta y no del catálogo, y conviene distinguirlo.

Registra cada prueba con lo que pidió la persona, lo que encontró y lo que cambiaste. Con diez pruebas sencillas suele aparecer más de lo que descubriste revisando campo por campo.

### Cuando el proyecto lo hacen varias personas

Si dos o tres personas catalogan a la vez, la consistencia deja de ser automática. Acuerden quién mantiene el manual, cómo se proponen cambios y cómo se revisan los registros ya hechos. Una hoja compartida con las dudas y su resolución evita que cada quien decida por su cuenta.

Repartan por tipo de tarea y no solo por libros: una persona puede encargarse de las autoridades para que los nombres sean uniformes, y otra de la clasificación. Hagan una sesión de calibración al comienzo, en la que todos cataloguen los mismos tres libros y comparen. Las diferencias de esa sesión son las reglas que faltaban.

### Dar el proyecto por terminado

Un catálogo no está nunca cerrado, pero un encargo sí debe estarlo. Define de antemano qué significa terminado: todos los ejemplares registrados, sin errores de estructura, autoridades creadas para los nombres compartidos, pruebas superadas o sus fallos anotados y el manual al día. Lo que quede fuera se escribe como pendiente con su razón, sin ocultarlo entre los registros.

Cerrar con honradez también incluye decir cuánto confías en cada parte. Los datos transcritos desde el ejemplar son fiables; las fechas inferidas, menos; los números de clasificación dependen de la edición de las tablas que pudiste consultar. Quien herede el trabajo sabrá dónde mirar primero.

## Ejemplo guiado

### Caso: las dos ediciones

Todo lo siguiente es ficticio. En Cerro Alto hay dos libros titulados «Los caminos del agua», de Elena Vidal.

**Paso 1.** Compara portada y créditos. Uno es de 1998, 180 páginas; el otro, de 2010, 224 páginas, con prólogo nuevo y «segunda edición corregida».

**Paso 2.** Son dos manifestaciones. Crea dos registros.

**Paso 3.** Autoridad de la autora: «Vidal, Elena», con variante «Vidal Ruiz, Elena» que aparece en el prólogo, y fuente.

**Paso 4.** Mismos número y materias para ambos, porque el tema es el mismo.

**Paso 5.** En 250 del segundo, la mención tal como figura. Nota: «Con prólogo nuevo».

**Antes y después.** Antes: dos filas idénticas en una hoja y la duda de si sobraba una. Después: dos registros que se distinguen y que quien busque encontrará juntos.

### Caso 2: la autora con dos nombres

El manual de huerta firma «P. Salas» en la portada y «Pedro Salas Ríos» en los créditos. Tu regla dice forma más completa documentada en la propia publicación. Decides «Salas Ríos, Pedro», con variante «Salas, P.», y anotas la fuente. No buscas datos personales en internet que no necesitas para identificar.

### Caso 3: la traducción sin nombre de traductor

En Cerro Alto hay una novela traducida que no indica quién la tradujo en la portada. La página de créditos tampoco. El dato existe en una solapa: «versión de R. M.». Aplicas la regla: se transcribe lo que consta, se señala la fuente y no se completa el nombre con suposiciones. Si tu manual pide punto de acceso por traductor solo cuando el nombre es identificable, «R. M.» no genera una autoridad; queda como nota.

El caso muestra que la disciplina consiste también en no hacer: un nombre inventado o completado con algo encontrado sin prueba contamina el catálogo y puede atribuir una obra a quien no la hizo.

### Caso 4: el informe final

Al cerrar, entregas dos páginas: veintidós ejemplares, veintiún registros bibliográficos, ocho autoridades; tres datos declarados desconocidos; dos reglas cambiadas y sus registros revisados; búsquedas probadas y una que falló, un tema que se nombraba de dos formas y que se unificó. La asociación recibe además una hoja con los pasos para añadir un libro y el nombre de la persona que responde dudas.

### Caso 5: el número que no cabe

El diccionario de Cerro Alto trata de una lengua y su uso; el manual de huerta mezcla cultivo y cocina; la historia local habla de imprenta y de pueblo. Cada uno podría ir en dos lugares. La asociación no necesita cuatro números por libro, sino encontrarlos. Aplicas la regla del tema principal: ¿qué buscaría quien lo abre? El manual de huerta va con la agricultura, porque las recetas ocupan pocas páginas, y añades una materia de cocina para que quien busque por ese camino también lo halle. La clasificación ubica; las materias dan varias puertas.

Anota en la tabla de usos por qué elegiste ese número, para que la próxima obra mixta se trate igual. Si la proporción de recetas fuera mayoritaria en otro libro, la regla cambia de lado y sigue siendo coherente.

Antes de cerrar el ejemplo conviene mirar el conjunto. Los dos casos muestran que la decisión no está en el dato más llamativo, sino en la regla que se puede volver a aplicar. Si mañana entran otras dos ediciones de un mismo libro u otra persona firma de dos maneras, el proyecto no necesita una reunión: tiene el precedente escrito.

## Práctica

**Materiales.** Entre quince y treinta libros, una hoja de cálculo o un editor de MARC, las tablas de clasificación a las que tengas acceso y una lista de materias.

**Tiempo.** Entre ocho y doce horas en varias sesiones.

**Pasos.**

1. Redacta el encargo y el manual provisional (1 hora).
2. Cataloga tres libros de prueba y ajusta el manual (1 hora).
3. Inventaría y codifica ejemplares (30 minutos).
4. Describe todos los libros desde el ejemplar (3 horas).
5. Asigna clasificación y materias de una sola tanda, por temas (1,5 horas).
6. Codifica MARC y crea autoridades (2 horas).
7. Valida, coteja una muestra y haz pruebas de búsqueda (1,5 horas).
8. Corrige, actualiza el manual y redacta el informe (1 hora).

**Entregables.** `catalogo.mrc` o `catalogo.txt` con los registros, `autoridades.txt`, `manual-decisiones.md`, `tabla-clasificacion-materias.csv`, `pruebas-busqueda.md`.

## Ejercicios

**1. Manual.** Redacta seis reglas con ejemplo. *Criterio:* dos personas darían el mismo resultado.

**2. Indicadores.** Indica el segundo indicador del 245 para «Los caminos del agua». *Solución comentada:* «Los » son cuatro caracteres, así que 4.

**3. ISBN.** Comprueba si 9789999900003 es válido. *Solución comentada:* las cifras 978999990000 con pesos 1 y 3 alternados suman 137; el dígito que falta para el siguiente múltiplo de diez es 3, y coincide, así que la estructura es correcta. Eso no prueba que el ISBN exista.

**4. Autoridad.** Crea una para una persona con dos formas. *Criterio:* fuente para cada variante.

**5. Consistencia.** Toma cinco registros y busca diferencias de formato. *Criterio:* tabla con regla afectada.

**6. Prueba negativa.** Diseña una búsqueda que deba fallar, como un tema ausente, y explica qué respondería el catálogo. *Criterio:* cero resultados no se confunde con error.

**7. Entrega.** Redacta las instrucciones para que otra persona añada un libro nuevo. *Criterio:* seis pasos o menos, con referencia a la regla de autoridades y a la tabla de materias. *Pista:* pruébalas con alguien que no conozca el proyecto.

**8. Exportación.** Convierte cinco registros a una tabla sencilla y anota qué se perdió. *Criterio:* identificas al menos dos elementos que el formato simple no conserva.

**9. Calibración.** Pide a otra persona que catalogue un libro con tu manual. *Criterio:* comparan campo por campo y convierten cada diferencia en una regla más precisa o en una explicación.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Mismo tema en números distintos | Clasificación libro a libro | Tabla de usos y revisión por tema |
| Dos formas de un nombre | Sin autoridad | Crear y enlazar |
| Indicador de orden mal | Contar sin el espacio | Contar artículo y espacio |
| Datos de tienda | Se quiso ir rápido | Cotejar con el ejemplar |
| Dos copias como dos obras | Confundir niveles | Un registro, varios ejemplares |
| Regla cambiada sin revisar | Se olvida lo anterior | Buscar y corregir los afectados |

El más grave es cambiar de criterio a mitad del proyecto sin volver atrás: el catálogo queda partido en dos. El segundo, inventar datos para llenar campos.

## Autoevaluación

**1. ¿Qué va antes del primer registro?**

<details><summary>Respuesta</summary>

El encargo y un manual de decisiones probado con casos difíciles.

</details>

**2. ¿Dos copias idénticas cuántos registros dan?**

<details><summary>Respuesta</summary>

Un registro bibliográfico y dos ejemplares.

</details>

**3. ¿Para qué sirve el 670 de autoridad?**

<details><summary>Respuesta</summary>

Para documentar la fuente de la forma o la variante.

</details>

**4. ¿Qué prueba la validación?**

<details><summary>Respuesta</summary>

La estructura, no la veracidad.

</details>

**5. ¿Qué indica el segundo indicador del 245?**

<details><summary>Respuesta</summary>

El número de caracteres que no se consideran al ordenar.

</details>

**6. ¿Qué haces ante datos contradictorios?**

<details><summary>Respuesta</summary>

Aplicar la regla de fuentes, añadir nota y registrar lo consultado.

</details>

**7. ¿Cuántas materias conviene?**

<details><summary>Respuesta</summary>

Las que describan el contenido principal, con un límite fijado en el manual.

</details>

**8. ¿Qué entregas además de los registros?**

<details><summary>Respuesta</summary>

Autoridades, manual, tabla de usos, pruebas y decisiones abiertas.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| manual de decisiones | cataloguing policy | Reglas propias del proyecto |
| manifestación | manifestation | Edición concreta |
| ejemplar | item | Copia física o digital concreta |
| indicador | indicator | Valor que modifica un campo MARC |
| subcampo | subfield | Parte identificada de un campo |
| autoridad | authority record | Forma preferida y variantes |
| validación | validation | Comprobación de estructura |

## Evidencia y criterio de aceptación

El artefacto es el catálogo en MARC con autoridades y manual.

- [ ] Entre quince y treinta registros que validan.
- [ ] Cada dato proviene de una fuente indicada.
- [ ] Clasificación y materias coherentes.
- [ ] Autoridades para nombres repetidos o con variantes.
- [ ] Pruebas por autor, título y materia con resultados coherentes.
- [ ] Manual actualizado y decisiones abiertas declaradas.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Estructura | Errores de campo | Valida | Validada y revisada por otra persona |
| Consistencia | Criterios mezclados | Regla aplicada | Regla, excepciones y cambios documentados |
| Recuperación | No se encuentra | Búsquedas básicas | Variantes y sinónimos probados |

## Límites

No sustituye la formación profesional ni el uso completo de RDA, MARC o las tablas de clasificación, algunas de acceso restringido. Los ejemplos son simplificados; consulta la documentación oficial y verifica la versión vigente. Uso de IA: puede proponer materias o errores, pero cada dato se comprueba con el ejemplar y no se inventan ISBN ni nombres. Ética: no registres datos de quienes donaron sin consentimiento. Accesibilidad: entrega también una versión legible, no solo el archivo MARC.

### ¿Puedo copiar registros de otra biblioteca?

La catalogación compartida es habitual, cuando las condiciones lo permiten. Cotéjalos con tu ejemplar y ajusta los datos locales.

### ¿Y si no tengo un editor de MARC?

Escribe los campos en texto con un formato constante y comprueba a mano. Lo que importa es que la estructura sea explícita.

### ¿Debo usar RDA completa?

No para este encargo. Usa sus principios, como describir desde el ejemplar y distinguir niveles, y declara el nivel de detalle que aplicas. Una institución con requisitos propios pedirá más.

### ¿Cómo sé si mi registro es «bueno»?

Compáralo con un registro de una biblioteca fiable para el mismo libro, analiza cada diferencia y decide si es error, dato local o criterio distinto.

### ¿Qué hago si cambia la edición de las tablas de clasificación?

No renumeres todo de inmediato. Anota qué edición usaste, clasifica lo nuevo con la que adoptes y planifica la revisión de los números afectados cuando tenga sentido.

### ¿Sirve este proyecto para una colección digital?

Los principios se mantienen. Cambian la descripción física, el acceso y las condiciones de uso, y conviene revisar los campos específicos de recursos en línea en la documentación oficial antes de adaptar el manual.

### ¿Puedo cambiar el manual después de entregar?

Sí, con una fecha y una nota de lo que cambió. Si la modificación afecta registros ya entregados, indícalo y planifica su revisión para que el catálogo no quede con dos criterios.

### ¿Qué hago si la asociación quiere borrar registros de libros perdidos?

No los borres sin más. Marca el ejemplar como perdido o dado de baja, con la fecha y el motivo, y revisa si queda otro ejemplar. El registro bibliográfico puede conservarse mientras haya una copia o si interesa saber que la obra estuvo en la colección, según la política del proyecto. Deja escrito quién puede autorizar una baja y cada cuánto se revisa el estante, para que el catálogo refleje lo que de verdad está disponible y no lo que hubo una vez.

### ¿Cómo sé que el catálogo sirve a la asociación?

Vuelve un mes después y pregunta qué buscaron y si lo encontraron. Revisa cuántos libros se movieron, qué dudas se repitieron y si alguien añadió un libro usando tus instrucciones. Si nadie lo hizo, quizá los pasos eran demasiado largos o la herramienta no está a mano. Ajusta lo necesario, sin volver a catalogar desde cero. El mejor indicador de un proyecto pequeño es que otra persona pueda seguirlo cuando tú ya no estás y que los vecinos confíen en que lo que aparece en la lista está realmente en el estante.

### ¿Qué aprendo para mis propios libros?

Revisa la página de créditos de un libro que hayas publicado o quieras publicar con la mirada de quien cataloga. Comprueba que estén el título exacto, la mención de edición, el año, la editorial, el lugar, el ISBN de ese formato y los nombres de quienes tradujeron o ilustraron. Cada dato que falte es un minuto de búsqueda para alguien y una posibilidad de error en un catálogo. Si eres autora o autor y todavía no tienes el libro impreso, este es el mejor momento para corregirlo: cambiar una línea en la maqueta cuesta mucho menos que explicar durante años por qué el catálogo y el ejemplar no dicen lo mismo.

## Fuentes

- Biblioteca del Congreso de Estados Unidos, *MARC 21 Format for Bibliographic Data*. Qué respalda: campos, indicadores y subcampos (sugerida, no consultada en esta versión).
- Biblioteca del Congreso de Estados Unidos, *MARC 21 Format for Authority Data*. Qué respalda: registros de autoridad (sugerida, no consultada en esta versión).
- IFLA, *International Standard Bibliographic Description (ISBD)*, edición consolidada. Qué respalda: orden y puntuación de la descripción (sugerida, no consultada en esta versión).
- RDA Steering Committee, *RDA Toolkit*. Qué respalda: instrucciones de catalogación (sugerida, no consultada en esta versión).
- OCLC, *Dewey Decimal Classification* y Consorcio CDU, tablas vigentes. Qué respalda: los números de clasificación (sugerida, no consultada en esta versión).
- ISO 2108, *Information and documentation — International Standard Book Number (ISBN)*. Qué respalda: la estructura del ISBN y su dígito de control (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

El proyecto integra Sistemas de clasificación: Dewey y CDU, Encabezamientos de materia y tesauros, Catalogación descriptiva: RDA e ISBD, Registros MARC en la práctica, Control de autoridades y Catálogos en línea (OPAC) y descubrimiento. Guarda tu catálogo y tu manual.

La última clase, Simulador: auditoría de un catálogo, cambia tu papel: ya no creas registros, sino que evalúas uno ajeno con errores sembrados y propones correcciones con prioridades.

---

<div align="center">

**[← Clase 30.22](../../30/22/README.md) · [📘 Bloque 30](../../../partes/30-bibliotecologia-catalogacion-y-preservacion.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 30.24 →](../../30/24/README.md)**

[⏮ Bloque 29](../../../partes/29-revistas-y-publicaciones-seriadas.md) · [Bloque 31 ⏭](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
