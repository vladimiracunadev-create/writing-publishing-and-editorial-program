<div align="center">

# 📗 Clase 28.14 — Estilos de referencia y normalización

**Bloque 28 · Publicación científica y editorial académica · clase 14 de 30**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 28.13](../../28/13/README.md) · [📘 Bloque 28](../../../partes/28-publicacion-cientifica-y-editorial-academica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 28.15 →](../../28/15/README.md)**

[⏮ Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [Bloque 29 ⏭](../../../partes/29-revistas-y-publicaciones-seriadas.md)

</div>

---

**Roles que más usan esta parte:** [Divulgador/a científico](../../../roles/divulgador-cientifico.md) · [Editor/a académico y científico](../../../roles/editor-academico-cientifico.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md)

## Antes de empezar

En Citas, referencias y gestores bibliográficos construiste una biblioteca de fuentes revisadas y viste que el programa puede escribir la lista en el estilo que le pidas. Esa frase esconde una pregunta: ¿qué es un estilo, por qué hay tantos y quién decide cuál se usa?

El caso conductor es ficticio. Tomasa Quilodrán escribió su artículo con un estilo de autor y año, el que usó en su tesis. La revista *Cuadernos de Cuencas*, también inventada, ha cambiado su guía y ahora pide un sistema numérico. Tomasa responde que la suya «ya está en un formato académico correcto» y que cambiarlo es un capricho. Ximena Antilef, la editora, tiene que explicarle por qué no lo es, normalizar la lista y, de paso, resolver las inconsistencias que arrastra desde hace meses.

Aprenderás las lógicas de los principales sistemas, a transformar una lista de un estilo a otro, a detectar las inconsistencias que un programa no corrige y a documentar las decisiones que la guía deja abiertas. Producirás la misma lista de diez referencias normalizada en dos estilos, con una tabla de diferencias.

No vas a memorizar manuales. Vas a aprender a leerlos y a consultarlos.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar para qué sirve un estilo de referencia y qué problemas no resuelve.
2. Distinguir los sistemas de autor-fecha, numérico y de notas, y sus consecuencias para quien lee y quien edita.
3. Situar APA, Chicago, MLA, Vancouver e ISO 690 sin atribuirles reglas que no conoces.
4. Normalizar una lista heterogénea siguiendo una guía y verificando los datos.
5. Detectar inconsistencias de nombres, fechas, títulos, abreviaturas e identificadores.
6. Resolver y documentar los casos no previstos por el manual.
7. Comprobar la correspondencia entre citas y lista después de un cambio de estilo.

## Por qué importa

Una revista con referencias de cinco formas distintas obliga a quien lee a descifrar cada una. ¿El número que sigue al título es el año, el volumen o la página? Cuando todas las entradas siguen un mismo orden, el ojo aprende dónde mirar. La coherencia no es vanidad tipográfica: es lo que permite encontrar y comparar.

Además, la lista alimenta máquinas. Los sistemas que enlazan citas intentan reconocer los datos; una referencia incompleta o mal ordenada se enlaza peor. Y en la producción, una lista incoherente consume tiempo de corrección que podría dedicarse al contenido.

Para Tomasa hay una razón más: la revista decide cómo se presenta lo que publica. Puede discutirse si la decisión es buena, y conviene hacerlo por las vías de la revista, pero quien envía acepta las reglas de la casa. Saber transformarlas sin perder información es una destreza, no una sumisión.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Sistema de citación | Forma de señalar la fuente en el texto | Condiciona la lectura y el orden de la lista |
| Orden de datos | Secuencia fija por tipo de documento | Permite localizar y comparar |
| Guía de la revista | Versión concreta del estilo, con excepciones | Manda sobre el manual general |
| Normalización | Aplicar la misma regla a casos iguales | Elimina ambigüedad y retrabajo |
| Registro de decisiones | Anotar cómo se resolvió lo no previsto | Mantiene coherencia entre números |

## La idea, paso a paso

### Qué es un estilo

Un **estilo de referencia** es un acuerdo detallado sobre cómo señalar las fuentes en el texto y cómo describirlas en la lista: qué datos, en qué orden, con qué puntuación, qué va en cursiva o entre comillas, cómo se escriben los nombres y qué se hace cuando falta algo.

El acuerdo responde a necesidades de comunidades distintas. Una disciplina en la que importa la actualidad puede querer el año visible junto a cada cita. Otra con decenas de fuentes por página puede preferir un número que ocupe poco. Una que discute textos puede necesitar la página exacta y notas con comentarios. Ningún estilo es correcto en abstracto; cada uno optimiza cosas distintas.

El estilo no garantiza nada sobre la calidad. Una referencia puede cumplir cada coma y señalar una fuente que no dice lo que se afirma. Recuerda el orden de prioridades.

![Cuatro capas anidadas que muestran que la verdad de los datos está en la base, sobre ella la completitud, luego la coherencia y por fuera la forma del estilo](../../../assets/diagramas/clases/28-14-3.svg)

Las capas ordenan lo que debe cuidarse de dentro hacia fuera. Sostienen que la forma es lo último y lo menos grave: corregir la puntuación de una entrada con el año equivocado es pulir un error. La figura deja de valer como orden de trabajo en un punto: las reglas de forma ayudan a veces a descubrir huecos, porque al buscar dónde va el número de volumen notas que falta.

### Las tres lógicas

![Comparación entre el sistema de autor y año, el sistema numérico y el de notas, con lo que cada uno muestra en el texto y cómo ordena la lista](../../../assets/diagramas/clases/28-14-1.svg)

La comparación muestra lo que cambia para quien lee. En **autor-fecha**, la cita trae apellido y año, por ejemplo «(Paredes, 2019)», y la lista se ordena alfabéticamente. Quien conoce el campo reconoce nombres y ve la antigüedad sin ir al final. A cambio, varias citas seguidas cortan la frase.

En el sistema **numérico**, la cita es un número y la lista suele numerarse por orden de primera aparición. El texto queda limpio y compacto. A cambio, para saber quién es la referencia 14 hay que ir a la lista, y en un manuscrito sin automatización mover un párrafo obliga a renumerar todo.

En el sistema de **notas**, una llamada remite a una nota al pie o al final que contiene los datos, a veces con comentarios. Se usa mucho en historia y otras humanidades. Permite explicar la fuente, con el riesgo de que las notas se vuelvan un segundo libro.

La conclusión que sostiene la figura es que convertir de un sistema a otro cambia más que la puntuación: cambia el orden de la lista y la forma de las frases. Su límite: hay variantes híbridas, como notas con bibliografía alfabética.

**Contraejemplo.** Alguien pasa de autor-fecha a numérico reemplazando cada paréntesis por un número según el orden de la lista alfabética. El resultado son números que aparecen en el texto como 7, 2, 15, 1. En la mayoría de los sistemas numéricos por orden de aparición, eso es un error. Antes de convertir, pregunta cómo numera esa revista, porque algunas sí ordenan la lista alfabéticamente y luego numeran.

### Qué cambia para cada persona

La elección de un sistema reparte comodidades de forma distinta. Conviene mirarlo desde cada silla antes de defender una preferencia.

Quien **lee** en pantalla con enlaces apenas nota la distancia entre cita y lista: pulsa y vuelve. Quien lee impreso agradece ver nombre y año sin pasar páginas, o agradece que las cifras no interrumpan, según lo que busque. Quien usa un lector de pantalla puede oír una larga hilera de números o de apellidos; las citas agrupadas en rangos, como «3 a 7», se entienden peor si el formato no las anuncia bien, así que la estructura de enlaces importa.

Quien **escribe** sufre con el sistema numérico si numera a mano y con el de autor-fecha si cita muchas obras del mismo grupo. Quien **corrige** revisa en el primero el orden de aparición y en el segundo la correspondencia de apellidos y años, además de las letras que distinguen obras del mismo año. Quien **produce** necesita que las citas estén enlazadas desde el origen, porque reconstruir enlaces en la maqueta es lento y falible.

Por eso, cuando una revista decide cambiar de sistema, la decisión no es cosmética: implica actualizar la guía, los ejemplos, las plantillas, el estilo del gestor que se recomienda y la forma de revisar. Si anuncia el cambio sin esas piezas, las autoras harán cada una su versión.

### Los estilos con nombre

Conocer los nombres principales ayuda a saber qué buscar. Comprueba siempre la edición vigente, porque cambian.

**APA** es el estilo de la Asociación Estadounidense de Psicología, recogido en su manual de publicación. Es de autor-fecha y se usa mucho en psicología, educación y ciencias sociales.

**Chicago**, del *Chicago Manual of Style* de la University of Chicago Press, ofrece dos sistemas: notas con bibliografía y autor-fecha. Su edición 18 se publicó en 2024. Entre sus cambios está que ya no se pide el lugar de publicación de los libros. Si una guía tuya sigue pidiéndolo, puede estar basada en una edición anterior: pregunta cuál.

**MLA**, de la Modern Language Association, se usa mucho en lengua y literatura y remite en el texto al autor y la página.

**Vancouver** no es un solo libro sino el nombre habitual de un sistema numérico de las ciencias de la salud, ligado a las recomendaciones del Comité Internacional de Editores de Revistas Médicas (ICMJE). Esas recomendaciones remiten para los formatos a los ejemplos de la Biblioteca Nacional de Medicina de Estados Unidos y a su guía *Citing Medicine*. Muchas revistas dicen «Vancouver» y aplican variantes propias.

**ISO 690** es una norma internacional sobre referencias y citas. La edición de 2021 trata el contenido y el orden de los datos para recursos de muchos tipos y admite distintos sistemas de cita; no fija del mismo modo la puntuación ni la tipografía, y no se ocupa de las citas jurídicas. Por eso dos listas «según ISO 690» pueden verse diferentes.

Hay muchos más estilos propios de sociedades, editoriales y campos jurídicos. No necesitas conocerlos; necesitas saber que existen y leer la guía que te toque.

### La guía de la casa manda

Las revistas suelen decir «usamos tal estilo» y añadir excepciones: cómo citar más de cierto número de autores, si se incluye el DOI, si los títulos de revista se abrevian, cómo tratar obras en otras lenguas. La **guía para autores** prevalece sobre el manual general. Si la guía y los ejemplos que ofrece se contradicen, no adivines: pregunta a la redacción y anota la respuesta.

Esto tiene una consecuencia para los gestores. Un estilo de la biblioteca de estilos que se llama como la revista puede estar desactualizado o aproximado. Genera unas pocas entradas de tipos distintos y compáralas con la guía antes de confiar.

### La cita en el texto también se normaliza

La atención suele concentrarse en la lista, pero la señal dentro del texto tiene sus propias reglas y sus propios errores. En autor-fecha hay que decidir cuándo se abrevia un grupo de autores, cómo se separan varias obras dentro de un paréntesis y en qué orden, cómo se indica la página de una cita textual y qué se hace cuando el nombre ya está en la oración. En numérico hay que decidir si el número va antes o después del signo de puntuación, cómo se escriben los rangos y si se admite repetir un número para la misma obra (lo habitual es que sí: cada obra conserva el suyo).

Las reglas concretas dependen del estilo y de la guía, así que aquí no se fija ninguna. Lo que sí es general es la coherencia: si una cita textual lleva página en un párrafo y no en otro, alguien olvidó una de las dos. Y la ubicación de la página o el lugar exacto es un servicio al lector, aun cuando el estilo solo la exija en citas textuales: una paráfrasis de un libro de cuatrocientas páginas sin ubicación es muy difícil de comprobar.

Revisa además las citas dentro de tablas, pies de figura y notas. Suelen escaparse de la renumeración y del cruce entre texto y lista, porque el complemento del procesador no siempre las trata igual. Si la revista numera por orden de aparición, pregunta cómo cuenta las que están en tablas.

### Nombres

Los nombres son la fuente más frecuente de incoherencia. Una misma persona puede aparecer como «Quilodrán, T.», «T. Quilodrán» y «Quilodrán Paillán, Tomasa». Cada estilo dice cómo escribir apellidos e iniciales, cuántos autores se listan antes de abreviar y cómo se separan.

Lo que no resuelve el estilo es saber cuál es el apellido. Los apellidos compuestos, los dobles apellidos, las partículas y las tradiciones en que el nombre de familia va primero requieren comprobar cómo figura la persona en su propia obra y en registros de autoridad. Las **instituciones** como autoras se escriben completas; si la guía permite una sigla, se define la primera vez.

### Fechas, títulos y abreviaturas

**Fechas.** Un año basta en muchos casos; otros tipos piden día y mes. Cuando una obra tiene varias ediciones, decide cuál consultaste. Dos obras del mismo autor y año se distinguen con letras, como 2019a y 2019b, y las letras deben coincidir en texto y lista.

**Títulos.** Los estilos difieren en la capitalización: algunos usan mayúscula solo al inicio y en nombres propios, otros mayúsculas en las palabras principales en inglés. En español la norma habitual es la primera opción. No impongas a un título en otra lengua las reglas de la tuya sin revisar lo que pide la guía.

**Abreviaturas de revistas.** Algunos estilos las exigen según listas establecidas. No las inventes: una abreviatura improvisada puede confundirse con otra revista. Si la guía pide la forma completa, úsala.

**Identificadores.** Decide si el DOI se escribe como dirección completa, con qué prefijo y sin punto final que rompa el enlace.

### Normalizar paso a paso

**Normalizar** es hacer que casos iguales reciban el mismo trato según una regla explícita.

![Seis pasos para normalizar una lista de referencias: elegir el estilo, inventariar, verificar datos, aplicar reglas, buscar inconsistencias y registrar](../../../assets/diagramas/clases/28-14-2.svg)

El flujo pone la verificación de datos antes de la puntuación. Sostiene que el orden ahorra trabajo, porque las reglas se aplican una sola vez sobre datos correctos. Deja de valer si el plazo obliga a hacer una pasada de forma primero; en ese caso, anota que los datos quedan sin verificar y no los des por buenos.

El **inventario** clasifica cada entrada: artículo, libro, capítulo, informe, ponencia, tesis, página, conjunto de datos, norma. La mitad de los errores de formato nacen de tratar un tipo como otro, por ejemplo un capítulo como si fuera un libro, lo que borra el título del conjunto y los editores.

La **verificación** compara con la fuente o con un registro fiable. La **aplicación** conviene hacerla en el gestor, corrigiendo campos en lugar de retocar el texto. El **cruce** entre citas y lista encuentra huérfanas y ausentes. El **registro** guarda decisiones como «los informes regionales llevan la institución como autora y el número de informe entre paréntesis».

### Obras en otras lenguas y en otros alfabetos

Una lista académica rara vez es de una sola lengua. Cada obra conserva su título original, que es lo que permitirá buscarla. Algunas guías piden añadir una traducción del título entre corchetes para quien no lee la lengua; otras no. Lo que no conviene es sustituir el título original por tu traducción sin avisar: el lector buscará algo que no existe.

Los alfabetos distintos exigen decidir entre escribir en el original, transliterar o ambas cosas. La **transliteración** convierte signos de un alfabeto en otro según un sistema establecido, y hay más de uno para muchas lenguas. Elige el que indique la guía y aplícalo a toda la lista, incluido el nombre del autor; mezclar sistemas puede hacer que la misma persona parezca dos.

Las obras traducidas plantean otra decisión: se cita la edición que leíste, con su traductor, y si importa la fecha del original se añade según permita el estilo. Citar el título original y las páginas de la traducción es un cruce frecuente y engañoso.

### Inconsistencias que ningún programa ve

El programa aplica reglas a lo que hay. No sabe que «Rev. de Suelos» y «Revista de Suelos» son la misma, que dos registros describen la misma obra con grafías distintas, que un año del texto contradice el de la lista si escribiste la cita a mano, ni que un título tiene una errata.

Para encontrarlas, **ordena por cada dato**. Ordenada por autor, saltan las variantes de un nombre. Ordenada por revista, las abreviaturas mezcladas. Ordenada por año, los números imposibles. Leer en voz alta las entradas, despacio, descubre palabras que sobran o faltan. Y revisar cinco entradas contra la fuente dice algo sobre las demás.

### Cuando el manual no lo dice

Ningún manual cubre todo: un acta municipal, una grabación familiar, un mapa antiguo. La salida no es inventar en silencio, sino razonar: busca el caso más parecido en la guía, conserva los datos que permitan localizar la fuente, ordénalos de forma coherente con las demás entradas y anota la decisión. Si el caso se repite, proponlo como añadido a la guía de la revista.

### Normalizar en equipo

Cuando varias personas preparan o corrigen referencias, la coherencia deja de depender de una memoria individual y pasa a depender de un documento compartido. Una **hoja de estilo** de una o dos páginas recoge las decisiones de la casa: el estilo base y su edición, las excepciones, un ejemplo por cada tipo de documento frecuente y la lista de casos ya resueltos. Cada vez que aparece un caso nuevo, se añade con su ejemplo y la fecha.

Esa hoja debe ser corta y consultable. Si se convierte en una copia del manual, nadie la leerá. Su valor está en lo que el manual no dice o en lo que la casa hace distinto. También conviene revisarla cuando cambia la edición del estilo base: una excepción que tenía sentido puede haberse vuelto la regla general, o una regla copiada puede haber dejado de existir.

En el momento de repartir el trabajo, asigna por criterio y no por trozos de lista. Quien revisa nombres en toda la lista detecta variantes que no vería quien recibe solo un tercio. Y antes de dar por cerrado el conjunto, una sola persona hace la pasada final, para que las decisiones tomadas por separado no convivan en dos versiones.

Un detalle que ahorra discusiones es registrar de dónde sale cada excepción: una petición de la redacción, una limitación de la plataforma o una costumbre heredada. Las dos primeras se sostienen solas; la tercera merece preguntarse cada cierto tiempo si aún sirve a quien lee. Las guías que solo crecen terminan llenas de reglas que nadie puede justificar.

### Lo que el estilo no decide

Hay preguntas que ningún manual de formato responde y que a veces se confunden con él. Cuántas referencias debe tener un artículo lo decide la necesidad del argumento, y en ocasiones un límite fijado por la revista. Si una fuente es suficientemente buena lo decide el juicio de quien investiga y de quien revisa. Si conviene citar un preprint, un blog o una tesis depende de la disciplina, de la política editorial y de lo que la fuente sostiene. Si una obra puede reproducirse lo decide su licencia.

Separar estas preguntas evita discusiones estériles. Cuando Tomasa protesta porque «la revista no la deja citar su informe», conviene averiguar si el problema es de formato, de calidad de la fuente o de política, porque cada uno se resuelve de manera distinta: ajustando una entrada, buscando un respaldo mejor o explicando a la redacción por qué ese informe es la única fuente disponible.

## Ejemplo guiado

Todo es ficticio. Tomasa entrega esta lista, que mezcla hábitos:

> Huenchumán, R. (2016). La franja ribereña. Revista Ficticia de Suelos, 9(2), 14-22.
> L. Paredes. Suelo y escorrentía en laderas. Rev. Fict. Suelos 2019;12:33-41.
> Soto A, Vial M. "Vegetación y sedimento: una revisión". En: Riquelme P, editor. Cuencas pequeñas. Editorial Inventada; 2021.

**Paso 1: la guía.** La revista pide numérico por orden de aparición, con apellido e iniciales sin puntos, nombre de revista completo, año, volumen, número y páginas, y DOI si existe. Las reglas de este ejemplo son las de la revista inventada, no las de un manual concreto.

**Paso 2: inventario.** La primera es un artículo, la segunda también, la tercera un capítulo de libro.

**Paso 3: datos.** Ximena abre las fuentes. La segunda no tiene número en la lista; el volumen 12 sí tiene, el 3. A la tercera le faltan las páginas del capítulo.

**Paso 4: orden de aparición.** En el texto se cita primero la revisión, luego Paredes, luego Huenchumán. La numeración sigue ese orden, no el alfabeto.

**Paso 5: resultado.**

> 1. Soto A, Vial M. Vegetación y sedimento: una revisión. En: Riquelme P, editor. Cuencas pequeñas. Editorial Inventada; 2021. p. 45-68.
> 2. Paredes L. Suelo y escorrentía en laderas. Revista Ficticia de Suelos. 2019;12(3):33-41.
> 3. Huenchumán R. La franja ribereña. Revista Ficticia de Suelos. 2016;9(2):14-22.

**Paso 6: el texto.** «Soto y Vial (2021) señalan que...» se convierte en «Una revisión señala que la reducción depende del ancho de la franja (1)». Ximena cuida que la frase siga diciendo quién y qué cuando importa: el sistema numérico no obliga a esconder a las autoras; se puede escribir «Soto y Vial señalan (1)».

**La tabla de diferencias.** Para mostrarle a Tomasa que no es capricho ni pérdida:

| Elemento | Antes (autor-fecha) | Después (numérico) |
| --- | --- | --- |
| Señal en el texto | (Soto y Vial, 2021) | (1) |
| Orden de la lista | Alfabético | Por primera aparición |
| Posición del año | Tras los autores | Cerca del volumen |
| Nombres | Apellido, inicial con punto | Apellido inicial sin punto |
| Revista | Mezcla de formas | Siempre completa |

Tomasa nota algo: al verificar aparecieron un número faltante y unas páginas ausentes que ninguno de los dos estilos habría puesto solo.

### Segundo caso: tres fuentes que no encajan

La lista de Tomasa trae además tres entradas que ninguna de las dos listas resolvió a la primera. Son inventadas.

La primera es un **conjunto de datos** de mediciones de caudal de una institución regional. Ella lo había escrito como «Datos de caudal, página web del servicio». Ximena pide cuatro cosas: responsable, título del conjunto, versión o fecha de actualización e identificador o dirección estable. La institución tiene un repositorio donde el conjunto aparece con versión 2. La entrada se construye como datos, no como página, y el texto del artículo dice qué versión se usó en el análisis.

La segunda es una **tesis** sin publicar. La guía pide grado e institución. El gestor la había capturado como libro y generaba una editorial vacía. Cambiado el tipo, aparecen los campos correctos.

La tercera es una **entrevista** con un agricultor de la zona sobre crecidas antiguas. La guía no la prevé. Ximena pregunta primero algo anterior a cualquier formato: ¿consintió en que se le nombre? Tomasa tiene un consentimiento para usar la información sin identificarlo. Entonces no puede aparecer en la lista con su nombre; se describe en el texto como comunicación de un habitante de la zona, con la fecha, y se archiva el consentimiento. Anota la decisión para el próximo caso.

El ejemplo muestra que normalizar no es solo dar forma. A veces la pregunta de formato destapa una pregunta de datos, y a veces una pregunta ética.

## Práctica

**Taller: una lista, dos estilos.** Duración orientativa: dos horas y media.

**Materiales.** Diez referencias de tu biblioteca, de al menos cuatro tipos, incluida una sin autor personal y una con más de tres autores; las guías oficiales de dos estilos, o los resúmenes de ejemplos de sus responsables; tu gestor; una hoja de cálculo.

**Pasos.**

1. (15 minutos) Elige un estilo de autor-fecha o notas y uno numérico. Anota la edición y la fecha en que consultaste la guía.
2. (20 minutos) Inventaria el tipo de cada referencia en `inventario-referencias.csv`.
3. (30 minutos) Verifica los datos de cada una.
4. (20 minutos) Genera las dos listas con el gestor como `lista-estilo-a.md` y `lista-estilo-b.md`.
5. (35 minutos) Revisa cada entrada contra la guía. Corrige en el registro, no en el texto, y anota lo que el programa hizo mal.
6. (20 minutos) Completa `tabla-diferencias.md` con al menos seis elementos.
7. (10 minutos) Escribe en `decisiones.md` cómo resolviste lo no previsto.

**Entregables.** El inventario, las dos listas, la tabla y las decisiones.

Si no tienes acceso al manual completo de un estilo, usa los ejemplos oficiales disponibles y declara esa limitación. No presentes como regla algo que dedujiste de un solo ejemplo ajeno.

### Cómo saber si terminaste

Antes de entregar, haz tres pasadas cortas, cada una con un solo objetivo, porque mirar todo a la vez hace que no se vea nada. En la primera revisa solo nombres y años en texto y lista. En la segunda, solo tipos de documento: que cada entrada tenga los datos propios de su clase. En la tercera, solo puntuación y tipografía contra los ejemplos de la guía. Si encuentras un error repetido, no lo corrijas entrada por entrada: busca su causa en el estilo o en los registros.

Por último, pide a alguien que elija dos entradas al azar e intente encontrar las obras solo con lo escrito. Si las encuentra, la lista cumple su función principal. Si no, algo falta aunque cada coma esté en su sitio.

## Ejercicios

**1. Reconocer el sistema (básico).** Toma tres artículos de áreas distintas e identifica qué sistema usan y dónde está el año. *Criterio:* justificas con fragmentos de cada uno. *Pista:* mira cómo se ordena la lista.

**2. Cazar el tipo equivocado (básico).** Escribe tres entradas en que un capítulo, una tesis y un informe estén tratados como libros. Corrígelas. *Criterio:* cada corrección recupera un dato perdido. *Solución comentada:* capítulo, libro y editores; tesis, grado e institución; informe, número e institución.

**3. Conversión con renumeración (intermedio).** Escribe un párrafo con cinco citas de autor-fecha, pásalo a numérico y después mueve la última frase al principio. *Criterio:* los números quedan en orden de aparición. *Pista:* deja que el gestor lo haga y comprueba.

**4. Auditoría de nombres (intermedio).** Prepara una lista con variantes de una misma persona e instituciones abreviadas. Unifica. *Criterio:* explicas cómo confirmaste la forma correcta. *Solución comentada:* la publicación propia o el perfil verificable de la persona pesan más que la costumbre.

**5. El caso sin regla (avanzado).** Referencia un cartel, un correo de un archivo y un mapa sin fecha. *Criterio:* cada entrada permite localizar o declara que no es recuperable, y la decisión está escrita. *Pista:* pregunta qué necesitaría alguien para pedir ese documento.

**6. Guía de una página (avanzado).** Redacta la sección de referencias de la guía de una revista inventada, con seis ejemplos y tres casos dudosos. *Criterio:* otra persona aplica la guía a tres fuentes nuevas sin preguntarte. *Solución comentada:* los ejemplos resuelven más que las descripciones; incluye uno por tipo frecuente.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Estilos mezclados en una lista | Referencias copiadas de sitios distintos | Genera la lista desde un solo gestor y estilo |
| Números desordenados en el texto | Numeración manual | Usa campos automáticos y comprueba al final |
| Año en texto distinto del de la lista | Cita escrita a mano | Inserta siempre desde el registro |
| Abreviaturas inventadas | Ahorro de espacio sin fuente | Usa la lista que indique la guía o el nombre completo |
| Capítulo sin libro ni editores | Tipo de documento erróneo | Cambia el tipo y completa los campos |
| Enlace DOI que no abre | Punto final o carácter de más | Comprueba cada enlace al terminar |
| Guía desactualizada aplicada | Se reutilizó el modelo de otro año | Confirma la versión vigente y anótala |

El error más grave es corregir la forma sin verificar el fondo. La lista queda uniforme y transmite seguridad que no tiene. El segundo es discutir con la revista como si el estilo propio fuera la norma universal: se pierde tiempo y confianza. Si una regla de la guía produce ambigüedad real, documenta el caso y propónlo a la redacción con un ejemplo.

Hay además un error de relación que merece cuidado: devolver a una autora su lista llena de marcas sin explicar la regla. Si entiende la lógica, corregirá sola la próxima vez; si solo ve correcciones, sentirá arbitrariedad. Acompaña la devolución con dos o tres ejemplos y la página de la guía donde se explican.

## Autoevaluación

**1. ¿Qué cambia al pasar de autor-fecha a numérico?**

<details><summary>Respuesta</summary>

La señal en el texto, el orden de la lista, a veces la posición de los datos y la redacción de frases que nombraban a los autores.

</details>

**2. ¿ISO 690 fija cada punto y cada cursiva?**

<details><summary>Respuesta</summary>

La edición de 2021 se ocupa del contenido y orden de los datos; no fija igual la puntuación y la tipografía, así que aplicaciones distintas pueden verse diferentes.

</details>

**3. La guía de la revista contradice el manual general. ¿Qué sigues?**

<details><summary>Respuesta</summary>

La guía de la revista, y si ella misma se contradice, preguntas a la redacción y registras la respuesta.

</details>

**4. ¿Por qué no basta cambiar el estilo en el gestor?**

<details><summary>Respuesta</summary>

Porque el programa no corrige datos, tipos equivocados, nombres mal separados ni estilos descargados imprecisos.

</details>

**5. ¿Cómo encuentras variantes de un mismo nombre?**

<details><summary>Respuesta</summary>

Ordenando la lista o la biblioteca por autor y revisando las entradas vecinas, y confirmando la forma correcta en la publicación de la persona.

</details>

**6. ¿Qué haces con una fuente que la guía no prevé?**

<details><summary>Respuesta</summary>

Usar el caso más parecido, conservar los datos que permiten localizarla, mantener coherencia y documentar la decisión.

</details>

**7. Dos obras de la misma autora en el mismo año, ¿cómo se distinguen en autor-fecha?**

<details><summary>Respuesta</summary>

Con una letra añadida al año, coincidente entre texto y lista, según las reglas del estilo aplicado.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Estilo de referencia | citation style | Reglas para citar y describir fuentes |
| Autor-fecha | author-date | Sistema que señala con apellido y año |
| Numérico | numeric | Sistema que señala con un número |
| Notas y bibliografía | notes and bibliography | Sistema de llamadas a notas con datos |
| Guía para autores | author guidelines | Instrucciones de una publicación concreta |
| Normalización | standardization | Aplicar la misma regla a casos iguales |
| Vancouver | Vancouver system | Sistema numérico habitual en ciencias de la salud |
| Abreviatura de revista | journal abbreviation | Forma corta establecida de un título |
| Autor corporativo | corporate author | Institución que firma como autora |
| Referencia huérfana | orphan reference | Entrada de la lista que no se cita |

## Evidencia y criterio de aceptación

La evidencia es **la misma lista de diez referencias normalizada en dos estilos con una tabla de diferencias**.

Lista de verificación:

- Ambas listas contienen las mismas diez obras.
- Se declara la edición de cada estilo y la fecha de consulta.
- Los datos están verificados o señalados como pendientes.
- Los casos iguales reciben el mismo tratamiento dentro de cada lista.
- La tabla compara al menos seis elementos.
- Los casos no previstos están documentados.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Listas incoherentes, con datos sin revisar o sin declarar el estilo |
| Suficiente | Dos listas coherentes y tabla correcta, con alguna excepción sin documentar |
| Sólido | Datos verificados, tabla razonada, decisiones registradas y lista de errores del gestor |

## Límites

La clase no reproduce ningún manual ni sustituye su consulta. Las reglas que se ilustran con la revista inventada son de ese ejemplo y no de un estilo oficial. Las ediciones cambian; comprueba la vigente antes de aplicar cualquier detalle.

Las citas jurídicas siguen convenciones propias de cada país. Las obras clásicas, las escrituras religiosas y los documentos de archivo tienen sistemas de localización particulares, por libro, verso o signatura, que un estilo general apenas cubre. Las obras en alfabetos distintos pueden exigir transliteración según un sistema que la guía debe indicar.

Si usas inteligencia artificial para reformatear listas, compara cada entrada con la original: es frecuente que altere o complete datos sin avisar. Declara el uso según la política de la revista. La accesibilidad se beneficia de listas marcadas como listas y de enlaces que se entiendan al leerlos. Y recuerda que dar formato correcto a una fuente no concede permiso para reproducir su contenido; eso depende de la licencia y de la ley aplicable, y esto no es asesoría legal.

### ¿Cuál estilo debo aprender primero?

El que pide el lugar donde publicas o estudias. Aprende bien uno y entenderás los demás, porque las preguntas son las mismas: quién, cuándo, qué y dónde. Lo que cambia es el orden y el traje.

## Fuentes

- American Psychological Association, *Publication Manual of the American Psychological Association*, edición vigente. Respalda el sistema autor-fecha de APA. (sugerida, no consultada en esta versión)
- University of Chicago Press, *The Chicago Manual of Style*, 18.ª edición, 2024. Respalda los dos sistemas de Chicago y el cambio sobre el lugar de publicación. (sugerida, no consultada en esta versión)
- Modern Language Association, *MLA Handbook*, edición vigente. Respalda el estilo de lengua y literatura. (sugerida, no consultada en esta versión)
- ICMJE, *Recommendations*, y National Library of Medicine, *Citing Medicine*. Respaldan la práctica de referencias en ciencias de la salud. (sugerida, no consultada en esta versión)
- International Organization for Standardization, ISO 690:2021, *Information and documentation, Guidelines for bibliographic references and citations to information resources*. Respalda el alcance de la norma. (sugerida, no consultada en esta versión)
- Citation Style Language, repositorio de estilos. Respalda el mecanismo de los gestores para aplicar estilos. (sugerida, no consultada en esta versión)

## Conexiones y siguiente paso

Continúa Citas, referencias y gestores bibliográficos, que te dio registros limpios, y se apoya en Corrección y edición profesional, donde aprendiste a aplicar una guía de estilo con criterio. Se conecta con JATS XML: fundamentos, porque las etiquetas de cada referencia permiten que la forma se genere después, y con Edición de actas y volúmenes colectivos, donde unificar estilos de muchas manos es el trabajo central.

La siguiente clase, Figuras, tablas y datos suplementarios, pasa de las palabras sobre otras obras a la forma de mostrar tus propios resultados: qué hace que una figura se entienda sola y qué permisos necesita lo que no dibujaste tú.

---

<div align="center">

**[← Clase 28.13](../../28/13/README.md) · [📘 Bloque 28](../../../partes/28-publicacion-cientifica-y-editorial-academica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 28.15 →](../../28/15/README.md)**

[⏮ Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [Bloque 29 ⏭](../../../partes/29-revistas-y-publicaciones-seriadas.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
