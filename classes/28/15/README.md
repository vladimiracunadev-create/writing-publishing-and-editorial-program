<div align="center">

# 📗 Clase 28.15 — Figuras, tablas y datos suplementarios

**Bloque 28 · Publicación científica y editorial académica · clase 15 de 30**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 28.14](../../28/14/README.md) · [📘 Bloque 28](../../../partes/28-publicacion-cientifica-y-editorial-academica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 28.16 →](../../28/16/README.md)**

[⏮ Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [Bloque 29 ⏭](../../../partes/29-revistas-y-publicaciones-seriadas.md)

</div>

---

**Roles que más usan esta parte:** [Divulgador/a científico](../../../roles/divulgador-cientifico.md) · [Editor/a académico y científico](../../../roles/editor-academico-cientifico.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md)

## Antes de empezar

En Estilos de referencia y normalización aprendiste a presentar de forma coherente las fuentes ajenas. Ahora toca la presentación de tus propios resultados: las figuras, las tablas y el material que no cabe en el artículo. Ya viste en JATS XML: fundamentos cómo se marcan, con etiqueta, pie, texto alternativo y archivo. Aquí preguntamos qué debe contener cada pieza para que comunique.

El caso conductor es ficticio. Tomasa Quilodrán ha preparado su artículo sobre vegetación de orilla con tres figuras y dos tablas. Ximena Antilef, la editora, las mira durante un minuto y le hace una pregunta: «Si alguien ve solo esta figura, ¿qué entiende?». La primera es un gráfico de barras con los ejes sin unidades. La tercera es un mapa que Tomasa copió de un informe de otra institución «porque estaba en internet».

Aprenderás a decidir qué contar con texto, tabla o figura, a construir cada una para que se entienda por sí sola, a cuidar su calidad técnica, a gestionar derechos y a organizar los datos suplementarios. Producirás tres figuras y dos tablas con títulos y notas autosuficientes y un permiso de uso.

Necesitas una hoja de cálculo, algún programa que dibuje gráficos, unos datos propios o inventados y claramente señalados como tales, y la guía de una revista para consultar sus requisitos.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Elegir entre texto, tabla y figura según lo que quien lee necesita hacer con los datos.
2. Construir títulos, leyendas y notas que permitan entender cada elemento sin el cuerpo del artículo.
3. Detectar representaciones que engañan, aun sin mala intención.
4. Preparar tablas estructuradas y accesibles.
5. Aplicar requisitos técnicos de imagen y color verificando los de la revista.
6. Gestionar la procedencia y los permisos de material ajeno.
7. Organizar el material suplementario con nombres, descripciones y versiones claras.

## Por qué importa

Muchos lectores miran las figuras antes de leer el texto. Si la figura confunde, algunos no leerán más; si engaña, se llevarán una conclusión falsa con la impresión de haberla visto con sus propios ojos. Una figura tiene una fuerza persuasiva que una frase no tiene.

Las figuras además viajan solas. Alguien las copia en una presentación, un periodista las reproduce, un buscador las muestra separadas. Lo que no está en la imagen y su pie desaparece en ese viaje. De ahí la exigencia de autonomía: no porque el artículo no importe, sino porque la figura llega donde el artículo no.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Elegir formato | Según se busque valor exacto o patrón | Evita obligar a descifrar |
| Autonomía | Título, ejes, leyenda y nota completos | La figura circula sola |
| Honestidad visual | Escalas y recortes declarados | Previene conclusiones falsas |
| Accesibilidad | Alternativas textuales y contraste | Muchas personas no perciben igual |
| Derechos | Permiso o licencia verificada | Publicar lo ajeno sin derecho tiene consecuencias |

## La idea, paso a paso

### Para qué sirve cada forma

El texto, la tabla y la figura no son intercambiables. El **texto** explica, relaciona y argumenta. La **tabla** ordena valores para que se puedan consultar y comparar con precisión. La **figura** hace visible una forma: una tendencia, una distribución, una relación, una disposición en el espacio o un proceso.

La pregunta guía es qué tiene que hacer el lector. Si debe saber el número exacto, necesita una tabla o una frase. Si debe percibir que algo sube, baja o se agrupa, una figura. Si debe entender por qué, el texto.

![Cuatro cuadrantes que cruzan cantidad de datos con si importa el valor exacto o el patrón, para elegir entre frase, tabla, figura o combinación](../../../assets/diagramas/clases/28-15-1.svg)

La matriz cruza la cantidad de datos con el tipo de interés. Sostiene que la figura no es automáticamente mejor: dos cifras en un gráfico ocupan espacio y no aportan. Deja de valer cuando hay más de una necesidad; a veces un artículo muestra el patrón en una figura y ofrece los valores exactos en una tabla suplementaria, sin repetir lo mismo en el cuerpo.

Un principio de economía: no digas lo mismo tres veces. Si la tabla está, el texto no debe recitarla celda por celda; debe señalar lo que importa de ella.

**Contraejemplo.** Un gráfico circular con once porciones de tamaños parecidos. El ojo compara mal los ángulos, los colores se repiten y la leyenda obliga a ir y volver. Una tabla ordenada de mayor a menor haría el trabajo mejor.

### Elegir el tipo de gráfico

Una vez decidido que habrá figura, queda escoger cuál. Cada tipo contesta una pregunta. Las **barras** comparan cantidades entre categorías. Las **líneas** muestran cómo cambia algo a lo largo de una variable ordenada, como el tiempo; unir con líneas categorías sin orden sugiere una continuidad que no existe. Los **puntos de dispersión** muestran la relación entre dos medidas y dejan ver cada caso. Los **histogramas** y los diagramas de caja describen cómo se reparten los valores. Un **mapa** muestra dónde, y un **diagrama** muestra cómo se relacionan partes o en qué orden ocurren.

Para Tomasa, la pregunta «¿retienen más los tramos con vegetación?» compara dos grupos y admite puntos por tramo. La pregunta «¿cambia el efecto con la intensidad de la lluvia?» pide dispersión, con la intensidad en el eje horizontal. La pregunta «¿dónde están los tramos?» pide un mapa o un esquema del río. Son tres figuras porque son tres preguntas, no porque se quiera llenar espacio.

Desconfía de los efectos decorativos. Las barras en tres dimensiones deforman la lectura de las alturas; los fondos con textura compiten con los datos; las sombras no informan. Todo trazo que no ayuda a comprender ocupa atención que debería ir a los datos.

### La autonomía

Una figura o tabla es **autónoma** cuando alguien puede entender qué muestra sin buscar en el cuerpo del texto. No significa que reemplace al artículo, sino que no depende de él para ser legible.

![Cinco capas anidadas que van del dato dibujado hasta el texto alternativo, mostrando lo que se necesita para entender una figura sin leer el artículo](../../../assets/diagramas/clases/28-15-2.svg)

Las capas van desde lo que se dibuja hasta lo que se ofrece a quien no ve. Sostienen que cada capa necesita de la anterior: una leyenda impecable no sirve sobre ejes sin unidades. La figura de capas no muestra el orden en que se diseña, solo lo que debe estar al final.

El **título** dice qué se muestra, en qué población o lugar y en qué periodo: «Sedimento recogido por tramo tras tres lluvias, río del ejemplo, invierno». Evita «Resultados» y evita también el título que afirma la conclusión sin que los datos la sostengan.

Los **ejes** llevan nombre y unidad: «Sedimento (kg por metro de orilla)». Un número sin unidad no significa nada. La escala debe leerse; si es logarítmica, debe decirlo.

La **leyenda** explica símbolos, colores y líneas, preferiblemente junto a ellos. Rotular directamente las líneas suele ser mejor que obligar a consultar una caja aparte.

La **nota** completa lo que no cabe en el título: cuántas observaciones hay, qué representan las barras de error (desviación estándar, error estándar, intervalo de confianza o rango son cosas distintas), qué significan las abreviaturas, de dónde salen los datos y quién autoriza la reproducción.

### Representar sin engañar

Una figura puede ser exacta en cada número y falsa en la impresión. Estas son las trampas más comunes.

El **eje truncado**. En un gráfico de barras, la longitud de la barra representa la cantidad; si el eje empieza en un valor alto, una diferencia pequeña parece enorme. En barras, empieza en cero. En gráficos de líneas o puntos puede ser legítimo usar otro rango para ver variaciones, si se indica claramente.

La **escala desigual** entre paneles que se comparan. Si cada uno tiene su propio eje sin avisar, el lector creerá que los valores son parecidos o distintos según convenga al dibujo.

El **promedio que esconde**. Una barra con la media de un grupo puede ocultar que los datos forman dos grupos separados. Mostrar los puntos individuales, cuando son pocos, es una defensa sencilla.

El **doble eje** con dos escalas puede sugerir una relación que se fabrica ajustando los rangos. Úsalo con extrema prudencia.

El **recorte** y el **realce** de imágenes. Ajustar brillo o contraste de manera uniforme puede ser aceptable si se declara; borrar, clonar, unir partes de fotos distintas sin señalarlo, o realzar solo una zona, altera la evidencia. En Integridad verás por qué esto se considera falsificación.

El **orden y el color con carga**. Poner en rojo lo que se quiere que parezca peligroso orienta el juicio antes de que el lector piense.

Ante cada figura, hazte una pregunta: ¿qué concluiría alguien que la mira diez segundos? Si esa conclusión no es la que los datos sostienen, cámbiala.

### Fotografías, mapas y diagramas

Las imágenes que no nacen de una hoja de cálculo tienen exigencias propias. Una **fotografía** científica necesita decir qué se ve, cuándo y dónde se tomó, y con qué referencia de tamaño: una barra de escala o un objeto de dimensiones conocidas. Sin escala, una piedra y un peñasco se parecen. Si la foto es parte de la evidencia, se conserva el archivo original sin procesar y se anota cada ajuste.

Un **mapa** necesita orientación, escala, leyenda y la fuente de sus datos geográficos, que suelen tener licencia propia. Debe mostrar lo que el argumento necesita: un mapa del río con todos los caminos de la región distrae de los ocho tramos. Cuida además que no revele ubicaciones que deban protegerse, como sitios arqueológicos o poblaciones de especies amenazadas, ni la vivienda de alguien que participó en el estudio.

Un **diagrama** de proceso o de diseño experimental explica mejor que tres párrafos cómo se organizó un estudio. Sus flechas deben significar siempre lo mismo dentro de la figura: si una flecha indica «luego» y otra «causa», el lector lo confundirá. Cuando el diagrama representa una hipótesis, dilo, para que no se lea como un resultado comprobado.

### Las tablas

Una tabla útil tiene un título que la sitúa, encabezados claros con unidades, una disposición que facilite la comparación prevista y pocas líneas decorativas. Los valores que se comparan suelen ir en columnas, con la misma cantidad de decimales y alineados por la coma o el punto decimal. No presentes más precisión de la que tiene tu medición: tres decimales en una estimación gruesa engañan.

Las celdas vacías necesitan significado. ¿No se midió, no hubo, el valor es cero? Son cosas distintas. Usa marcas definidas en la nota y explícalas.

Para que sea accesible, la tabla debe ser texto con estructura, con celdas de encabezado identificadas. Evita las celdas combinadas en exceso y las tablas anidadas, que un lector de pantalla recorre mal. Nunca la entregues como imagen. Si es tan grande que no se entiende, quizá sean dos tablas, o su sitio es el suplemento.

### Precisión, redondeo y totales

En las tablas y los gráficos aparecen problemas de aritmética que el lector nota enseguida. Si cada porcentaje está redondeado, la suma puede dar 99 o 101; una nota lo explica y evita que parezca un error. Si hay totales, compruébalos con los datos originales y no con las cifras ya redondeadas. Si un porcentaje se calcula sobre una base pequeña, muestra también el número de casos: «50 %» puede significar uno de dos.

La coherencia entre piezas es otra revisión necesaria. El número de tramos en la figura, en la tabla y en los métodos debe coincidir; si en una pieza se excluyó un caso, se dice en cuál y por qué. El editor que cruza esas cifras encuentra a menudo más problemas que el que revisa la ortografía, y los encuentra antes de que los encuentre un lector.

Las unidades deben ser las mismas en todo el artículo, escritas según el sistema que use la revista. Mezclar kilogramos en una tabla con gramos en una figura obliga a convertir y facilita equivocarse.

### Calidad técnica de las imágenes

Hay dos grandes familias. Las imágenes **vectoriales** describen formas con instrucciones y se amplían sin perder nitidez; convienen a gráficos, diagramas y mapas dibujados. Las imágenes de **mapa de bits** están hechas de píxeles y, al ampliarlas, se ven los cuadrados; son las fotografías y capturas.

Para las de mapa de bits, importa el número de píxeles en relación con el tamaño al que se imprimirán. Las revistas fijan resoluciones mínimas y formatos, que varían y conviene verificar en su guía. No sirve aumentar la resolución en un programa: eso añade píxeles inventados sin añadir detalle. Guarda siempre el original.

Lo que se lee en la figura debe leerse al tamaño final. Un rótulo cómodo en tu pantalla puede ser ilegible cuando la figura ocupe media columna. Haz la prueba: reduce al ancho previsto e imprime.

Sobre el **color**: parte de los lectores no distingue ciertas combinaciones, como algunos tonos de rojo y verde, y muchas impresiones son en escala de grises. No confíes solo en el color: añade formas, patrones de línea o rótulos directos.

### Texto alternativo

El **texto alternativo** transmite a quien no ve la figura lo que la figura comunica. No es el título repetido. Para un gráfico, di el tipo, qué se compara y el patrón principal: «Barras por tramo del río. Los cuatro tramos con vegetación acumulan claramente menos sedimento que los cuatro sin ella; el tramo ocho es el más alto». Si los valores importan, ofrece también la tabla de datos. Para un mapa, describe las ubicaciones relevantes para el argumento, no cada detalle.

### Numeración, llamadas y ubicación

Las figuras y las tablas se numeran por separado, en orden de primera mención. Cada una debe mencionarse en el texto, y la mención debe decir por qué mirarla: «los tramos con vegetación acumulan menos sedimento (figura 2)» informa más que «ver figura 2». Comprueba tras cada cambio que los números y las llamadas coinciden.

### Derechos y procedencia

Que algo esté en internet no lo hace de libre uso. Una figura, un mapa o una fotografía suelen estar protegidos; reutilizarlos requiere una licencia que lo permita, una excepción prevista por la ley aplicable o el permiso del titular. Lo que la ley permite sin permiso varía entre países; esto no es asesoría legal.

![Cinco pasos para usar una figura ajena: identificar al titular, revisar la licencia, pedir permiso, registrar la respuesta y acreditar en el pie](../../../assets/diagramas/clases/28-15-3.svg)

El flujo muestra el camino desde identificar al titular hasta el crédito. Sostiene que el permiso es un documento con condiciones, no una impresión. Deja de ser necesario pedirlo cuando la licencia ya autoriza el uso previsto; aun así, debes cumplir sus condiciones, como la atribución.

Atención a tres casos. Si el artículo se publicó con una licencia abierta, puede haber elementos dentro con derechos de terceros que la licencia no cubre: lee el pie de la figura. Si la figura es tuya pero cediste derechos a otra revista, puede que necesites permiso de esa revista. Si redibujas la figura de otro, tu dibujo no borra la deuda: cita la fuente, y según cuánto se parezca y la ley aplicable, puede requerir permiso.

Las fotografías de personas añaden consentimiento y privacidad, con independencia de quién hizo la foto.

### Lo que se revisa al recibir las figuras

Quien edita puede establecer un control de entrada que ahorra semanas. Para cada figura: que el archivo abra, que tenga el formato y la resolución pedidos, que el texto interno se lea al ancho final, que la nota explique los símbolos, que las cifras coincidan con las del texto y que la procedencia esté anotada. Para cada tabla: que sea texto y no imagen, que los encabezados tengan unidad y que las notas no queden sin llamada.

Conviene pedir los archivos originales y no capturas insertadas en el documento, por lo que se vio en el flujo de producción. Y conviene devolver las observaciones de una vez, agrupadas por figura y con la razón de cada una. Una lista de cambios sin motivo invita a discutir gustos; una con motivo, a mejorar la comunicación.

Si al revisar surge una duda sobre la integridad de una imagen, como zonas repetidas o bordes extraños, no se acusa: se pide el original y una explicación, y se actúa según el procedimiento de la revista, que verás en la clase sobre integridad.

### Datos suplementarios

El **material suplementario** acompaña al artículo sin caber en él: tablas extensas, imágenes adicionales, protocolos, archivos de datos, código. Su función es apoyar, no esconder. Lo necesario para entender y juzgar el argumento principal debe estar en el artículo.

Trátalo con el mismo cuidado que el cuerpo. Cada archivo necesita nombre descriptivo, una breve explicación, formato preferentemente abierto y, si son datos, un diccionario de variables. «Datos_final_v3_bueno.xlsx» no es un nombre. Averigua si la revista conserva esos archivos o si conviene depositarlos en un repositorio, que es el tema de la clase siguiente.

### Versionar las figuras

Una figura se rehace muchas veces: tras la revisión por pares, por una observación del editor, porque apareció un dato nuevo. Sin orden, acaba publicada una versión antigua. La regla práctica es que cada figura tenga un origen que permita reconstruirla, sea el archivo de la hoja de cálculo o el guion que la dibuja, y que el nombre del archivo exportado identifique la figura y no su historia sentimental. La historia va en el registro.

Cuando la revisión pide un cambio, se modifica el origen, se exporta de nuevo y se anota qué cambió y por qué. Si la figura se retocó a mano en un programa de dibujo después de exportarla, ese retoque se pierde al regenerar; anótalo o, mejor, incorpóralo al origen. Y antes del envío final, compara la figura incluida con la que corresponde al texto: un número de figura correcto sobre una imagen vieja es un error que ningún validador detecta.

Guardar el origen tiene además un valor ético. Si alguien pregunta cómo se obtuvo una figura, puedes mostrar el camino desde los datos hasta la imagen, sin depender de la memoria.

### Incertidumbre a la vista

Mostrar un promedio sin su variación invita a creer que todos los casos se parecen a él. Cuando los datos varían mucho, la figura debe dejarlo ver: con los puntos individuales, con un rango o con un intervalo, según lo que corresponda al análisis. Dos barras de alturas distintas pueden ocultar rangos que se solapan casi por completo, y entonces la diferencia es mucho menos clara de lo que el dibujo sugiere. No conviene deducir de si dos intervalos se tocan o no un resultado estadístico: esa regla visual es engañosa y la interpretación depende de qué representa cada barra y de la prueba aplicada. Si no sabes qué contestar, pregunta a quien hizo el análisis y escribe la respuesta en la nota.

Lo mismo vale para las tablas: un promedio acompañado del número de casos y de una medida de dispersión dice mucho más que el promedio solo, y permite a quien lee juzgar cuánto puede confiar en él.

## Ejemplo guiado

El caso es ficticio, con datos inventados. Tomasa muestra su primera figura: barras de ocho tramos, el eje vertical empieza en 40, sin unidad, los tramos ordenados por número, colores verde y rojo para con y sin vegetación, título «Figura 1. Efecto de la vegetación».

**Paso 1: la pregunta.** Ximena pregunta qué debe ver el lector. Tomasa contesta: que los tramos con vegetación retienen más, es decir, que llega menos sedimento. Entonces los tramos deben agruparse por condición.

**Paso 2: el eje.** Empezar en 40 exagera la diferencia. Se pone en cero. La diferencia sigue visible, algo menos dramática, y es la real.

**Paso 3: la unidad.** El eje pasa a decir «Sedimento recogido (kg por metro de orilla)».

**Paso 4: los puntos.** Hay tres lluvias por tramo. En lugar de una barra con la media, se muestran los tres puntos de cada tramo con una raya en el promedio. Aparece algo que la barra escondía: en el tramo tres, una lluvia dio un valor muy distinto.

**Paso 5: el color.** Se añaden formas distintas: círculos para tramos con vegetación y triángulos para tramos sin ella, además del color.

**Paso 6: título y nota.** Queda así:

> Figura 1. Sedimento recogido por tramo en tres lluvias, río del ejemplo, invierno. Círculos: tramos con franja vegetada; triángulos: sin franja. Cada punto es una lluvia; la raya indica el promedio del tramo. El valor alto del tramo 3 corresponde a la segunda lluvia, durante la cual se registró un derrumbe aguas arriba. Datos ficticios.

**Paso 7: el texto alternativo.** «Gráfico de puntos por tramo. Los cuatro tramos vegetados muestran valores claramente más bajos que los cuatro sin vegetación, salvo una medición alta del tramo 3».

**Antes y después.** La primera versión convencía con un efecto visual. La segunda convence con los datos, incluida la anomalía, que ahora obliga a explicarla en el texto. Eso es mejor ciencia y también mejor edición.

**El mapa.** El mapa copiado de un informe institucional no lleva licencia visible. Tomasa escribe a la institución pidiendo permiso para reproducirlo en la revista, en sus formatos impreso y digital. Mientras no haya respuesta, Ximena no lo publica. Como alternativa, Tomasa dibuja un esquema propio a partir de datos geográficos cuya licencia sí permite ese uso, y anota la fuente y las condiciones. La respuesta que llegue se archiva con fecha.

### Segundo caso: una tabla que no se deja leer

La segunda tabla de Tomasa, ficticia como todo aquí, resume condiciones de cada tramo. Tiene catorce columnas: pendiente, ancho de franja, tipo de vegetación, tres lluvias con su intensidad, su caudal y su sedimento, y observaciones. Los encabezados están abreviados y dos filas ocupan celdas combinadas.

Ximena pregunta qué comparará el lector. La respuesta es: en qué difieren los tramos que afectan el sedimento. Entonces la tabla se divide. La primera, en el artículo, muestra una fila por tramo con pendiente, ancho, presencia de vegetación y sedimento promedio. La segunda, en el suplemento, contiene las mediciones por lluvia, una fila por combinación de tramo y lluvia, sin celdas combinadas, en un formato abierto que se puede abrir y analizar.

Las abreviaturas se escriben completas en la nota; las celdas donde no hubo medición llevan «sin dato» y la nota explica la razón: el instrumento falló en la tercera lluvia en el tramo cinco. Antes, quien leía veía una cuadrícula densa. Después, ve el contraste que importa y sabe dónde está el detalle. La decisión cuesta a Tomasa mover información fuera del artículo, pero nada se esconde: la tabla suplementaria se cita y se deposita.

## Práctica

**Taller: tres figuras, dos tablas y un permiso.** Duración orientativa: tres a cuatro horas.

**Materiales.** Datos propios o ficticios en una hoja de cálculo, un programa de gráficos, la guía de figuras de una revista (anota la fecha en que la consultaste) y un elemento ajeno cuya licencia puedas leer.

**Pasos.**

1. (30 minutos) Haz una lista de los mensajes que quieres transmitir y decide, con la matriz, texto, tabla o figura para cada uno. Guarda `decisiones-visuales.md`.
2. (60 minutos) Construye tres figuras: `figura1`, `figura2`, `figura3`, en formato vectorial cuando sea posible.
3. (40 minutos) Construye `tabla1` y `tabla2` como tablas reales, no imágenes.
4. (30 minutos) Escribe título, nota y texto alternativo para cada una en `pies.md`.
5. (20 minutos) Reduce las figuras al ancho final y míralas en escala de grises. Corrige lo que falle.
6. (30 minutos) Para un elemento ajeno, redacta la solicitud de permiso o documenta la licencia que lo autoriza, en `permiso.md`. No envíes el correo a una persona real sin decidirlo antes y sin que el uso sea real.
7. (15 minutos) Prueba de autonomía: muestra cada elemento sin el artículo a otra persona y anota lo que entiende.

**Entregables.** Las cinco piezas, `decisiones-visuales.md`, `pies.md` y `permiso.md`.

**Cierra el taller con una revisión cruzada.** Intercambia tus cinco piezas con otra persona, o déjalas reposar un día. Recorre cada una con tres preguntas: ¿qué creo que muestra?, ¿qué me falta para estar seguro?, ¿hay algo que sugiera más de lo que los datos permiten? Anota las respuestas en `revision-cruzada.md`, corrige lo que proceda y deja escrito lo que decidiste no cambiar, con su motivo. La nota de desacuerdo es tan útil como la corrección, porque muestra que la decisión fue pensada.

### Preguntas para la conversación con la autora

Cuando la observación sea sobre una figura, formula la pregunta desde el lector: «¿qué quiere que se vea aquí?», «¿cuántos casos hay detrás de cada barra?», «¿de dónde salió este mapa y bajo qué condiciones podemos publicarlo?». Son preguntas que la autora puede contestar y que casi siempre conducen a la mejora sin que nadie se sienta corregido. Si la respuesta es «no lo sé», ese es el hallazgo más valioso de la conversación, porque señala algo que había que averiguar antes de publicar.

## Ejercicios

**1. Elegir forma (básico).** Para cinco conjuntos de datos inventados, decide texto, tabla o figura. *Criterio:* cada elección remite a lo que el lector debe hacer. *Pista:* pregunta si se busca un número o una forma.

**2. Pie autónomo (básico).** Reescribe tres pies pobres. *Criterio:* otra persona responde qué, dónde, cuándo y en qué unidad sin preguntar. *Solución comentada:* lo que más suele faltar son unidades y el significado de las barras de error.

**3. Desmontar un engaño (intermedio).** Dibuja el mismo dato dos veces, una honrada y otra engañosa. *Criterio:* explicas el mecanismo exacto del engaño. *Pista:* prueba con el eje y con el rango.

**4. Tabla accesible (intermedio).** Convierte una tabla con celdas combinadas en una o dos tablas simples. *Criterio:* cada celda se interpreta con su encabezado de fila y columna. *Solución comentada:* a veces conviene repetir una categoría en cada fila.

**5. Cadena de derechos (avanzado).** Describe el caso de una figura tuya publicada antes en otra revista y qué verificarías. *Criterio:* identificas titular actual, licencia o cesión y forma de crédito. *Pista:* el acuerdo que firmaste es el primer documento.

**6. Suplemento ordenado (avanzado).** Diseña la estructura de carpetas y el índice del suplemento del artículo de Tomasa. *Criterio:* un tercero sabe qué contiene cada archivo sin abrirlo. *Solución comentada:* un archivo de lectura inicial con descripciones y diccionario de variables resuelve casi todo.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Nadie entiende la figura sin el texto | Faltan unidades, leyenda o nota | Aplica la prueba de autonomía |
| Diferencias que parecen enormes | Eje de barras truncado | Empieza en cero o cambia de tipo de gráfico |
| Barras de error sin explicar | Se dio por sabido | Di qué medida de dispersión es y cuántos casos hay |
| Figura ilegible al publicar | Se diseñó a tamaño de pantalla | Prueba al ancho final |
| Información solo por color | No se pensó en otras formas de ver | Añade forma, patrón o rótulo |
| Imagen pixelada | Se amplió un archivo pequeño | Vuelve al original o redibuja en vectorial |
| Mapa o foto sin permiso | Se confundió disponible con libre | Verifica licencia o pide autorización |
| Suplemento incomprensible | Archivos sin descripción | Nombra, describe y documenta variables |

El error más grave es ajustar la imagen para que diga lo que se quiere. Puede empezar como un retoque de claridad y terminar en alteración de la evidencia; la frontera se protege con el original guardado y el registro de cada cambio. El segundo es publicar material ajeno sin derecho: además del conflicto legal posible, puede obligar a retirar la figura o a corregir el artículo cuando ya circula.

Hay un error de proceso que no aparece en la tabla porque no se ve en la pieza terminada: hacer las figuras al final. Cuando se dibujan con prisa, se descubre tarde que faltan datos, que una unidad no estaba clara o que el permiso tarda semanas. Haz un borrador de las figuras principales antes de escribir los resultados. Suele ordenar el argumento, porque obliga a decidir qué es lo que se quiere mostrar.

## Autoevaluación

**1. ¿Cuándo es preferible una tabla a una figura?**

<details><summary>Respuesta</summary>

Cuando el lector necesita valores exactos o comparar muchas cifras, y el patrón visual no es lo principal.

</details>

**2. ¿Qué significa que una figura sea autónoma?**

<details><summary>Respuesta</summary>

Que se entiende qué muestra, en qué unidades, con qué símbolos y sobre qué casos sin leer el artículo.

</details>

**3. ¿Por qué un eje truncado engaña en barras?**

<details><summary>Respuesta</summary>

Porque el lector compara longitudes como si representaran cantidades completas; al cortar la base, las proporciones se distorsionan.

</details>

**4. ¿Qué diferencia hay entre pie y texto alternativo?**

<details><summary>Respuesta</summary>

El pie acompaña a quien ve la figura y la sitúa; el texto alternativo transmite lo que la imagen comunica a quien no puede verla.

</details>

**5. Una figura está en un artículo con licencia abierta. ¿Puedes reutilizarla?**

<details><summary>Respuesta</summary>

Solo si la licencia cubre esa figura y cumples sus condiciones; puede tener derechos de terceros indicados en su pie.

</details>

**6. ¿Qué no debe ir solo en el suplemento?**

<details><summary>Respuesta</summary>

La información necesaria para entender y juzgar el argumento principal.

</details>

**7. ¿Sirve subir la resolución de una imagen pequeña con un programa?**

<details><summary>Respuesta</summary>

No añade detalle real; conviene recuperar el original o volver a generar la imagen.

</details>

**8. ¿Qué escribes sobre las barras de error?**

<details><summary>Respuesta</summary>

Qué medida representan y cuántas observaciones hay detrás, porque desviación, error estándar e intervalo significan cosas distintas.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Figura autónoma | self-contained figure | Que se entiende sin el cuerpo del artículo |
| Leyenda | legend | Explicación de símbolos y colores |
| Barra de error | error bar | Marca de dispersión o incertidumbre |
| Vectorial | vector graphic | Imagen descrita por formas, ampliable sin pérdida |
| Mapa de bits | raster image | Imagen formada por píxeles |
| Resolución | resolution | Cantidad de píxeles por unidad de tamaño impreso |
| Texto alternativo | alt text | Descripción textual equivalente de una imagen |
| Material suplementario | supplementary material | Archivos que apoyan el artículo sin estar en él |
| Permiso de reproducción | permission to reproduce | Autorización del titular con sus condiciones |
| Eje truncado | truncated axis | Eje que no empieza en la base natural |

## Evidencia y criterio de aceptación

La evidencia son **tres figuras y dos tablas con títulos y notas autosuficientes y un permiso de uso**.

Lista de verificación:

- Cada elemento tiene título, unidades y nota que explica símbolos y casos.
- Las figuras no dependen solo del color y se leen al tamaño final.
- Las tablas son texto estructurado con encabezados.
- Cada figura tiene texto alternativo.
- La procedencia de cada dato o elemento ajeno está anotada, con licencia o solicitud.
- La prueba de autonomía está documentada.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Piezas que no se entienden solas, datos sin origen o material ajeno sin verificar |
| Suficiente | Piezas claras y licencias anotadas, con detalles por pulir |
| Sólido | Autónomas, accesibles, probadas con lectores y con registro de procedencia completo |

## Límites

La clase no enseña estadística: elegir la medida de dispersión correcta o el análisis adecuado exige otra formación o un especialista. Tampoco enseña diseño gráfico avanzado. Los requisitos de formato, resolución, color y número de elementos dependen de cada revista y cambian: verifica su vigencia.

Las disciplinas tienen convenciones propias. Los mapas, las imágenes de microscopía, las radiografías o los geles tienen normas específicas de integridad y de escala. En humanidades, una figura puede ser un facsímil cuyo permiso depende del archivo que lo custodia.

Los generadores de imágenes con inteligencia artificial y las herramientas que «mejoran» fotografías pueden introducir detalles inexistentes. Muchas revistas restringen su uso en figuras de datos; verifica su política y declara cualquier uso. Nunca alteres una imagen de evidencia con herramientas que inventan píxeles. La accesibilidad y los derechos se revisan antes de publicar, no después de la queja, y lo jurídico depende de la ley aplicable; no es asesoría legal.

### ¿Cuántas figuras debe tener un artículo?

Las que el argumento necesita y la revista permite. Si dos figuras dicen lo mismo, sobra una. Si el lector debe imaginar algo que podría ver, falta una.

## Fuentes

- Committee on Publication Ethics (COPE), materiales sobre manipulación de imágenes. Respalda que alterar imágenes puede constituir falta. (sugerida, no consultada en esta versión)
- ICMJE, *Recommendations*, apartados sobre preparación de figuras y tablas. Respalda la exigencia de títulos y notas explicativas. (sugerida, no consultada en esta versión)
- W3C, *Web Content Accessibility Guidelines*. Respalda el texto alternativo, el contraste y no depender solo del color. (sugerida, no consultada en esta versión)
- Edward R. Tufte, *The Visual Display of Quantitative Information*. Respalda principios de honestidad gráfica. (sugerida, no consultada en esta versión)
- Creative Commons, guías de las licencias. Respalda las condiciones de reutilización y el alcance sobre material de terceros. (sugerida, no consultada en esta versión)

## Conexiones y siguiente paso

Se apoya en Estructura de un artículo científico, que sitúa los resultados, y en Resolución, formatos de imagen y PDF/X, que desarrolla la parte técnica de imprenta. Se conecta con Flujo de producción con XML, donde cada figura viaja con su texto alternativo, y con Integridad: plagio, fabricación y revistas depredadoras, donde la manipulación de imágenes aparece como falta. Los permisos continúan en Derechos de autor y licencias Creative Commons en ciencia.

La siguiente clase, Datos abiertos y reproducibilidad, se pregunta qué hay detrás de tus figuras: si otra persona podría rehacerlas con tus datos, qué se puede compartir y qué debe protegerse.

---

<div align="center">

**[← Clase 28.14](../../28/14/README.md) · [📘 Bloque 28](../../../partes/28-publicacion-cientifica-y-editorial-academica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 28.16 →](../../28/16/README.md)**

[⏮ Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [Bloque 29 ⏭](../../../partes/29-revistas-y-publicaciones-seriadas.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
