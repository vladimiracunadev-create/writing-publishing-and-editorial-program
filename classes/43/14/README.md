<div align="center">

# 📗 Clase 43.14 — Lingüística de corpus

**Bloque 43 · Crítica y teoría literaria · clase 14 de 18**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 43.13](../../43/13/README.md) · [📘 Bloque 43](../../../partes/43-critica-y-teoria-literaria.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 43.15 →](../../43/15/README.md)**

[⏮ Bloque 42](../../../partes/42-datos-analitica-y-economia-editorial.md) · [Bloque 44 ⏭](../../../partes/44-adaptacion-transmedia-y-narrativa-multiformato.md)

</div>

---

**Roles que más usan esta parte:** [Crítico/a literario](../../../roles/critico-literario.md)

## Antes de empezar

En Intertextualidad y teoría del canon contaste a mano la presencia de una obra en unas pocas fuentes y aprendiste que ante cualquier cifra hay que preguntar qué se incluyó, qué se dejó fuera y quién lo decidió. De Estilística y estilometría traes la definición de un rasgo antes de contarlo, la normalización de frecuencias y la prudencia con la atribución. Ahora trabajarás con colecciones de textos y con programas que encuentran palabras en ellas.

El caso conductor es este. Sandra Riquelme, personaje inventado, traduce narrativa y discute con su editor si la palabra «oscuro» aplicada a personas suena hoy de otra manera que en las novelas de hace un siglo. Ella dice que antes se usaba sobre todo para el origen humilde; él, que siempre ha significado lo mismo. Ninguno tiene un dato. Vas a ayudar a Sandra a construir una pregunta que un corpus pueda responder, y a reconocer lo que no podrá.

Para aprender la mecánica usaremos un corpus diminuto escrito para la clase, con cuatro líneas de dos épocas simuladas:

> (A1) Era hombre de oscuro linaje y nadie lo recibía.
> (A2) Nació de padres oscuros en una aldea sin nombre.
> (B1) Tenía la mirada oscura y contestaba con monosílabos.
> (B2) Guardaba un pasado oscuro del que nadie quería hablar.

Vas a producir `mini-corpus.md`: un estudio con un corpus pequeño, preguntas, método y hallazgos con sus límites.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar qué es un corpus y en qué se distingue de un montón de textos.
2. Evaluar la representatividad, el equilibrio, la procedencia y las condiciones de uso de un corpus.
3. Distinguir forma, lema, ocurrencia y tipo, y leer una línea de concordancia.
4. Calcular frecuencias normalizadas y considerar la dispersión.
5. Examinar colocaciones sin confundir coincidencia con significado.
6. Redactar hallazgos proporcionados a un corpus pequeño, sin tomar la frecuencia por importancia.

## Por qué importa

«Eso no se dice», «cada vez se usa más», «este autor repite mucho esa palabra»: quien trabaja con textos hace afirmaciones sobre la lengua a diario, casi siempre de oído. El oído es valioso y está sesgado por lo último que se ha leído y por lo que llama la atención. Un corpus permite contrastar.

Traductores, correctores y lexicógrafos consultan corpus para decidir si una expresión es habitual, en qué registro y en qué países. Los estudiosos de la literatura los usan para observar recurrencias que la lectura no retiene. Y los mismos principios sirven para evaluar cualquier afirmación apoyada en grandes colecciones de texto, incluidas las que rodean a los modelos de lenguaje.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Corpus | Textos reunidos con criterios explícitos | Sin criterios no se sabe qué representa |
| Representatividad | Relación entre la muestra y lo que se quiere describir | Limita a qué se puede extender un hallazgo |
| Concordancia | Cada aparición con su contexto | Permite leer antes de contar |
| Frecuencia normalizada | Apariciones sobre una base común | Hace comparables corpus desiguales |
| Dispersión | Reparto entre textos | Evita que un solo libro parezca tendencia |
| Licencia | Condiciones de acceso y reutilización | Determina qué puedes copiar y publicar |

## La idea, paso a paso

### Qué es un corpus

Un **corpus** es una colección de textos, o de transcripciones de habla, reunida con criterios explícitos para estudiar la lengua o un conjunto de obras, y normalmente preparada para consultarla con ordenador. La clave está en los criterios. Una carpeta con todo lo que has descargado es un archivo de textos; se convierte en corpus cuando puedes decir qué entra, qué no, de cuándo, de dónde y por qué.

La **lingüística de corpus** es el conjunto de métodos que estudian la lengua a partir de esos datos de uso. Uno de sus impulsores, John Sinclair, insistió en que mirar muchas apariciones reales revela patrones que la intuición no percibe, en especial qué palabras tienden a acompañarse. No sustituye al análisis: entrega material ordenado.

Los corpus pueden ser **generales** o de referencia, que aspiran a cubrir una lengua en variedad de géneros; **especializados**, de un ámbito; **diacrónicos**, ordenados en el tiempo; **paralelos**, con originales y traducciones alineados; u **orales**. La Real Academia Española ofrece en línea corpus de referencia del español, entre ellos el CORDE, orientado a textos históricos, el CREA y el CORPES XXI, para el español de este siglo. Antes de usar cualquiera, lee su documentación: composición, periodo, versión y condiciones.

### Para qué preguntas sirve y para cuáles no

Antes de diseñar nada, comprueba que tu duda es de las que un corpus puede tratar. Responde bien a preguntas sobre uso observable: con qué frecuencia aparece una expresión en ciertos textos, con qué palabras se junta, en qué géneros o periodos se concentra, cómo se distribuyen sus sentidos en una muestra, qué recurre en la obra de alguien.

Responde mal, o no responde, a preguntas sobre lo que debería decirse, sobre lo que alguien quiso, sobre el valor de una obra o sobre lo que sintieron los lectores. Puede aportar un indicio a algunas de ellas, pero siempre a través de un argumento que hay que escribir aparte.

Un buen ejercicio es redactar de antemano dos resultados posibles y lo que concluirías de cada uno. «Si el sentido de origen aparece mucho más en el grupo antiguo, diré que en estos libros fue más habitual; si aparece igual, diré que no observo diferencia en esta muestra». Si no consigues imaginar un resultado que te haga cambiar de opinión, no tienes una pregunta: tienes una tesis buscando adornos.

Fíjate además en la segunda frase: «no observo diferencia en esta muestra» no equivale a «no hay diferencia». Con pocos casos, la falta de un contraste visible puede deberse sencillamente a que la muestra es pequeña.

### Representatividad

Ningún corpus contiene la lengua. Contiene una muestra. La **representatividad** es la medida en que esa muestra permite decir algo sobre aquello de lo que se extrajo. El lingüista Douglas Biber subrayó que para diseñarla hay que definir primero la población que se quiere describir y la variedad de textos que la forman.

Si reúnes veinte novelas premiadas, puedes hablar de esas veinte novelas y, con argumentos, de cierto tipo de novela premiada. No de «la narrativa actual». Si todas están escritas en una ciudad, no hablan por el español. Si la mitad de las palabras vienen de una sola obra extensa, esa obra pesa como diez.

El **equilibrio** se refiere a la proporción entre las partes: géneros, épocas, países, autores. No hay un equilibrio natural; se decide según la pregunta. Para Sandra, comparar las dos épocas exige que ambas mitades se parezcan en género y extensión. Si la antigua son folletines y la moderna son novelas policiales, una diferencia puede deberse al género. Es el mismo problema de confusión que viste al atribuir autoría.

### Lo que la historia hace con un corpus antiguo

Los textos antiguos que se conservan y digitalizan no son una muestra al azar de lo que se escribió. Sobreviven más los impresos en tiradas amplias, los de autores reconocidos, los que alguien decidió reeditar o escanear. Es el canon actuando sobre los datos. Además, la digitalización por reconocimiento óptico de caracteres introduce errores, mayores en tipografías antiguas, y la ortografía cambia: buscando solo la grafía actual puedes perder apariciones.

Y una edición moderna puede haber actualizado ortografía y puntuación. Anota siempre qué edición entró en el corpus.

### Preparar el texto

Entre el libro y la búsqueda hay un trabajo poco lucido del que depende todo. Guarda cada obra en un archivo de texto sin formato, con una codificación que respete tildes y eñes; si al abrirlo ves signos extraños en lugar de letras acentuadas, la codificación está mal y las búsquedas fallarán. Comprueba que las comillas, los guiones de diálogo y los espacios no se hayan alterado.

Elimina lo que no es la obra: portada, índice, prólogo ajeno, notas del editor, números de página, encabezados repetidos y avisos legales del sitio de donde procede. Si un título se repite en cada página y contiene tu palabra, tus cifras estarán infladas. Une las palabras cortadas a final de línea.

Da a cada archivo un nombre que diga algo y lleva una tabla con autor, título, año de primera publicación, edición usada, fuente, fecha de obtención, licencia y número de palabras. A esos datos sobre los textos se les llama **metadatos**, y son lo que permite después separar por época o autor.

Conserva una copia sin tocar de cada archivo original. Cuando limpies, hazlo sobre otra copia y anota las operaciones. Si más tarde descubres que borraste de más, podrás volver.

### Palabras, formas y lemas

Antes de contar, define la unidad. Una **ocurrencia** es cada aparición; un **tipo**, cada forma distinta. En «oscuro linaje, oscuro origen» hay cuatro ocurrencias y tres tipos. Una **forma** es la palabra tal como aparece: «oscuro», «oscura», «oscuros». El **lema** es la entrada que las agrupa: «oscuro».

Si buscas la forma «oscuro» en el corpus diminuto, hallas dos apariciones, en A1 y B2. Si buscas el lema, hallas cuatro. La diferencia no es un detalle técnico: es la mitad de los datos.

Los programas pueden **lematizar** automáticamente y **etiquetar** la categoría gramatical de cada palabra. Se equivocan, sobre todo con formas ambiguas, nombres propios, lengua antigua y variación regional. Revisa una muestra.

### Buscar con patrones

La mayoría de los programas y muchos editores permiten **expresiones regulares**, una notación para describir patrones de texto. Sirven para pedir de una vez las variantes de una palabra: el comienzo común seguido de varias terminaciones posibles, limitado por fronteras de palabra para que no aparezca dentro de otra más larga. La sintaxis concreta cambia entre programas, así que consulta la ayuda del tuyo.

Prueba siempre la búsqueda sobre un párrafo donde sepas cuántas apariciones hay. Los fallos habituales son dos: que encuentre de más, como «oscurecer» cuando solo querías el adjetivo, y que encuentre de menos, por una tilde, una mayúscula inicial o una grafía antigua. El primero se detecta leyendo; el segundo no se ve nunca si no lo buscas, y por eso es más peligroso.

Ordenar las líneas de concordancia por la palabra de la derecha o de la izquierda agrupa las que comparten compañía y acelera mucho la clasificación. No cambia los datos; cambia lo que el ojo puede ver.

### La concordancia

Una **concordancia** presenta cada aparición de la palabra buscada en el centro, con un tramo de contexto a cada lado. El formato más usado se conoce por las siglas inglesas KWIC, palabra clave en contexto. Para nuestro lema:

| Contexto izquierdo | Clave | Contexto derecho | Línea |
| --- | --- | --- | --- |
| Era hombre de | oscuro | linaje y nadie lo | A1 |
| Nació de padres | oscuros | en una aldea sin | A2 |
| Tenía la mirada | oscura | y contestaba con monosílabos | B1 |
| Guardaba un pasado | oscuro | del que nadie quería | B2 |

Leer en columna hace saltar patrones. En A, «oscuro» acompaña a linaje y padres: la procedencia. En B, a mirada y pasado: el carácter impenetrable o algo que se oculta. Con cuatro líneas inventadas para que sea así, no hemos descubierto nada sobre el español. Hemos visto cómo se ve un hallazgo.

La regla de oro: **lee las líneas antes de fiarte del número**. En una búsqueda real aparecerán cabellos oscuros, cuartos oscuros y el Oscuro como apodo, que no tienen que ver con la pregunta. Hay que clasificar a mano y decir con qué categorías, incluidos los casos dudosos.

![Comparación entre un corpus de referencia amplio, que describe la lengua general, y un corpus propio pequeño, construido para una pregunta concreta](../../../assets/diagramas/clases/43-14-2.svg)

La comparación distingue los dos instrumentos. Sostiene que un corpus de referencia te dice si algo es habitual en general y un corpus propio, qué ocurre en tus textos. La figura deja de valer si se piensa que el grande es siempre mejor: para preguntar por una autora concreta, miles de millones de palabras ajenas no ayudan más que sus propias páginas, aunque sirven de contraste.

### Frecuencia normalizada

Si en una mitad del corpus, de cincuenta mil palabras, hay veinte casos, y en otra, de doscientas mil, hay cuarenta, la segunda tiene el doble de casos y la mitad de frecuencia. La **frecuencia normalizada** divide las apariciones entre el total de palabras y multiplica por una base: veinte entre cincuenta mil por cien mil son 40 por cada cien mil; cuarenta entre doscientas mil son 20 por cada cien mil.

Elige una base cercana al tamaño de tu corpus. Expresar por millón lo que ocurre en un corpus de diez mil palabras da cifras grandes que sugieren un volumen inexistente. Y acompaña siempre la cifra normalizada de la cifra bruta: «40 por cien mil (20 casos)».

### La dispersión

Treinta apariciones repartidas en treinta libros no significan lo mismo que treinta en uno. La **dispersión** mide ese reparto. Para un estudio pequeño basta con indicar en cuántos documentos aparece y cuántos casos aporta cada uno.

![Cuatro cuadrantes que cruzan la frecuencia alta o baja de una palabra con su presencia en muchos o pocos textos del corpus](../../../assets/diagramas/clases/43-14-3.svg)

La matriz cruza cuánto y en cuántos. Sostiene que solo lo extendido permite hablar de un rasgo del conjunto. Deja de valer con corpus de dos o tres textos, donde «extendido» apenas significa nada, y para preguntas sobre un autor concreto, donde la concentración en una obra puede ser exactamente lo que interesa.

### Colocaciones

Una **colocación** es la tendencia de ciertas palabras a aparecer cerca unas de otras con más frecuencia de la esperable. «Error garrafal», «lluvia torrencial». Los programas calculan medidas de asociación entre la palabra buscada y las que la rodean, dentro de una ventana de, por ejemplo, unas pocas palabras a cada lado. J. R. Firth resumió la intuición en una frase muy repetida sobre conocer una palabra por sus compañías.

Las distintas medidas destacan cosas distintas: algunas favorecen combinaciones muy exclusivas aunque raras; otras, las muy frecuentes aunque poco exclusivas. No tomes la primera lista que entregue un programa como «las palabras importantes». Mira cuántas veces ocurre cada par, en cuántos textos, y lee los ejemplos.

Con «oscuro», sus acompañantes en cada época indicarían sentidos preferentes. No indicarían por sí solos valoraciones sociales, que hay que argumentar leyendo.

### Palabras clave

Otra operación habitual compara las frecuencias de un corpus con las de otro de referencia para hallar las **palabras clave**: las que son inusualmente frecuentes en el primero. En una novela de marineros saldrán barcos y cuerdas, lo cual no sorprende. A veces salen palabras menudas inesperadas, como un exceso de «quizá» o de «nosotros», que abren una pregunta interesante.

«Clave» es un nombre técnico y engañoso. Significa que destaca estadísticamente frente a esa referencia. Cambia la referencia y cambia la lista.

### Del corpus a la crítica literaria

Aplicados a obras, estos métodos ayudan a tres cosas. A comprobar impresiones, como que en una novela casi nadie «dice» y todos «murmuran». A descubrir recurrencias dispersas que la memoria no suma: un color que aparece junto a un personaje a lo largo de cientos de páginas. Y a comparar partes de un mismo libro, por ejemplo los capítulos narrados por cada hermano.

El recorrido productivo es de ida y vuelta. Una lectura sugiere una sospecha, la búsqueda la pone a prueba, las concordancias señalan pasajes olvidados y la relectura de esos pasajes reformula la sospecha. El número nunca es la última estación. Es el mismo círculo que viste en Hermenéutica y recepción, con un instrumento que devuelve a tu vista lo que tu atención había saltado.

También aquí hay un riesgo de elegir lo fácil: estudiar colores y verbos de habla porque se cuentan bien y olvidar rasgos decisivos que no dejan huella léxica, como quién tiene la última palabra en cada escena.

### Frecuencia no es importancia

Una palabra que aparece una sola vez puede ser el centro de una obra. Una ausencia puede serlo todo: un relato sobre la muerte que nunca usa «muerte». El recuento no ve lo que no está, salvo que tú sepas qué buscar. Tampoco ve la ironía, la negación ni quién habla: «no es un hombre oscuro» y «hombre oscuro» cuentan igual si no lees.

Los números de un corpus describen usos. No dicen qué es correcto, ni qué debe escribir nadie, ni qué pensaba una sociedad. Entre «la palabra se usaba así en estos textos» y «la gente creía esto» hay una distancia que requiere otros argumentos.

### Muestrear cuando hay demasiado

Una búsqueda puede devolver miles de líneas. No hace falta leerlas todas, pero sí elegir cuáles sin trampa. Tomar las primeras cien es mala idea, porque suelen proceder de los mismos textos según el orden de los archivos. Mejor una **muestra aleatoria**: numera las líneas, genera un orden al azar con la hoja de cálculo y lee las primeras cien de ese orden. Guarda la numeración para poder rehacerlo.

Si te interesa comparar épocas o géneros, extrae una muestra de cada grupo por separado, de modo que el grupo pequeño no quede representado por tres líneas. Y cuando des el resultado, escribe que las proporciones proceden de una muestra y de qué tamaño. Una proporción obtenida de cien líneas no tiene la firmeza que sugiere un porcentaje con decimales: di «cerca de la mitad» y da las cifras, 48 de 100.

La clasificación también tiene error humano. Si puedes, pide a otra persona que clasifique un subconjunto con tus definiciones sin ver tus respuestas. Las discrepancias muestran qué categoría está mal descrita. Si no tienes a nadie, vuelve a clasificar veinte líneas una semana después y compárate.

### Composición, licencia y ética

Verifica siempre de qué está hecho un corpus y qué permite su licencia. Que puedas consultarlo en una web no significa que puedas descargarlo, copiar fragmentos extensos o redistribuirlo. Las condiciones las fija cada proveedor y se leen en el momento; la legalidad de reunir textos para análisis depende además de la ley aplicable y de excepciones que varían entre países. Esto no es asesoría legal.

Para tu corpus propio, los textos en dominio público o con licencia que lo permita evitan problemas. Si incluyes mensajes, entrevistas o publicaciones de personas, hay datos personales y expectativas de privacidad: se necesita base para usarlos, anonimizar y no publicar ejemplos que permitan identificar a nadie.

### Documentar para que otro pueda repetir

Un estudio de corpus debe permitir que alguien lo rehaga. Anota lista de textos con edición y procedencia, criterios de inclusión, total de palabras por parte, programa y versión, expresión de búsqueda exacta, fecha, categorías de clasificación y casos descartados. Guarda la hoja con las líneas clasificadas. Si alguien discute tu resultado, podrá señalar una línea concreta y no solo tu conclusión.

## Ejemplo guiado

### Caso 1: la pregunta de Sandra

Pregunta inicial, ficticia: «¿Ha cambiado el significado de "oscuro"?». Demasiado amplia: el adjetivo tiene muchos sentidos y muchos ámbitos.

Pregunta reformulada: «En novelas escritas en España y publicadas en dos décadas separadas por un siglo, cuando "oscuro" califica a una persona o a su vida, ¿con qué frecuencia se refiere al origen humilde?».

Diseño: cinco novelas por periodo, de extensión parecida, en ediciones identificadas. Categorías antes de buscar: origen o condición social; apariencia física; carácter o intenciones; hechos ocultos; dudoso. Se buscan las cuatro formas. Se descartan, contando cuántos, los usos sobre cosas y lugares.

Los números que siguen son inventados para mostrar la redacción:

| Periodo | Palabras | Usos sobre personas | De origen social | Novelas con ese uso |
| --- | --- | --- | --- | --- |
| Antiguo | 420.000 | 38 | 19 | 4 de 5 |
| Reciente | 400.000 | 31 | 2 | 1 de 5 |

Primer borrador: «Queda demostrado que "oscuro" ya no significa humilde en español».

Segundo:

> «En estas diez novelas, el sentido de origen humilde representa la mitad de los usos sobre personas en el grupo antiguo (19 de 38, en cuatro obras) y es marginal en el reciente (2 de 31, en una). El resultado es compatible con un desplazamiento del sentido preferente. No permite hablar de todo el español, ni de la lengua oral, ni de otros países. La diferencia podría deberse en parte a los temas: si las novelas antiguas tratan más el ascenso social, habrá más ocasiones de hablar de linajes. Conviene contrastarlo con un corpus de referencia.»

La última posibilidad es importante: menos apariciones de un sentido pueden indicar que se habla menos del asunto, no que la palabra haya cambiado. Para separarlo habría que mirar con qué palabras se expresa hoy el origen humilde.

### Caso 2: lo que el editor tenía de razón

El editor señala que en el grupo reciente hay dos casos de origen. Ninguno de los dos ha desaparecido. Sandra lo admite y revisa su frase para la traducción: el sentido se entiende todavía, sobre todo con «origen» al lado, pero puede leerse como «turbio». En el pasaje que traduce, decide escribir «de origen oscuro» si el contexto ya habla de familia, y «de familia humilde» si no. La decisión es suya y de estilo; el corpus informó el riesgo de malentendido.

### Caso 3: una sola novela

Héctor quiere afirmar que una autora «está obsesionada con la sal» porque la palabra aparece sesenta veces en un libro. La concordancia muestra que cuarenta son del nombre de una salina donde transcurre la acción. Quedan veinte usos del sustantivo común, en una sola obra. Puede decirse que la sal recorre esa novela y analizar cómo. No que sea una obsesión de la autora, ni siquiera un rasgo de su escritura, sin mirar otros libros suyos.

### Caso 4: un corpus para revisar un manuscrito

Natalia Silva, correctora ficticia, sospecha que en una novela de 90.000 palabras abunda «de repente». La búsqueda da 74 casos, algo más de 8 por cada diez mil palabras. Antes de escribir al autor, mira la dispersión: 51 están en los ocho capítulos narrados por el personaje adolescente, que suman un tercio del libro.

El dato cambia la nota. No se trata de un tic general, sino quizá de un rasgo de esa voz, deliberado o no. Natalia lee veinte líneas: en unas, la expresión marca el modo atropellado en que el chico cuenta; en otras, anuncia sorpresas que no lo son. Escribe: «En los capítulos de Lautaro "de repente" aparece unas tres veces más que en el resto. Si es parte de su voz, funciona en las escenas de acción; en las diez señaladas adelanta una sorpresa que la frase siguiente ya produce sola. ¿Las revisamos?».

No ha consultado cuánto se usa la expresión en el español general, porque su pregunta era interna. Tampoco ha impuesto una cifra deseable. El recuento ha localizado, la lectura ha juzgado y el autor decide. Y el manuscrito no ha salido de su ordenador, cosa que en un original inédito es parte del encargo.

## Práctica

### Taller: un corpus de dos partes

**Materiales.** Entre cuatro y diez textos en dominio público o con licencia que permita analizarlos, divididos en dos grupos comparables; un programa de concordancias o un editor con búsqueda; una hoja de cálculo.

**Tiempo.** Unas tres horas.

![Secuencia de seis pasos: pregunta, diseño del corpus, preparación de los textos, búsqueda y concordancias, recuento normalizado y lectura con límites](../../../assets/diagramas/clases/43-14-1.svg)

El recorrido es el guion del taller. Sostiene que el diseño precede a la búsqueda. No vale como línea recta: es normal que la primera concordancia obligue a redefinir categorías. Si ocurre, reclasifica todo.

1. **Pregunta (20 min).** Sobre una palabra o expresión, con ámbito delimitado.
2. **Selección (30 min).** Criterios escritos antes de abrir los textos.
3. **Preparación (30 min).** Texto plano, sin paratextos; cuenta palabras por parte.
4. **Búsqueda (20 min).** Todas las formas; guarda la expresión.
5. **Clasificación (50 min).** Lee cada línea; si hay más de cien, toma una muestra aleatoria y declara cómo.
6. **Tabla (20 min).** Brutas, normalizadas y número de textos.
7. **Redacción (30 min).** Entre 400 y 600 palabras con un apartado de límites.

**Entregables.** `mini-corpus.md`, `textos-incluidos.md` y `concordancias.csv`.

### Si no puedes usar un programa

La búsqueda de un editor de texto y una tabla manual bastan para un corpus pequeño. El aprendizaje está en los criterios y en la clasificación.

## Ejercicios

### 1. Formas y lemas

Enumera las formas que buscarías para el verbo «decir» y señala dos problemas.

**Criterio de aceptación:** incluyes formas irregulares y una ambigüedad. **Pista:** «di» pertenece también a «dar».

### 2. Normalizar

Un grupo de 80.000 palabras tiene 24 casos y otro de 200.000 tiene 45. Calcula por cien mil e interpreta.

**Criterio:** cifras correctas y frase prudente. **Solución comentada:** 30 y 22,5 por cien mil; el primero tiene mayor frecuencia aunque menos casos.

### 3. Lee la concordancia

Inventa seis líneas de «fuego» con al menos tres sentidos y clasifícalas.

**Criterio:** categorías definidas y un caso dudoso. **Pista:** «abrir fuego», «fuego lento», sentido figurado.

### 4. Critica un diseño

«Comparé mis tres novelas favoritas antiguas con cien mil comentarios de internet.» Enumera los problemas.

**Criterio:** al menos tres, con su consecuencia. **Pista:** género, registro, tamaño, selección, privacidad.

### 5. La ausencia

Propón una pregunta sobre algo que un texto no nombra y explica cómo la estudiarías.

**Criterio:** combinas lectura y búsqueda. **Solución comentada:** busca el campo de palabras relacionadas y lee los lugares donde se esperaría la palabra.

### 6. Ficha de un corpus de referencia

Elige uno en línea y anota composición, periodo, versión, condiciones de uso y cómo citarlo.

**Criterio:** cada dato tomado de su propia documentación, con fecha. **Pista:** no copies cifras de páginas de terceros.

### 7. Dos resultados posibles

Para la pregunta de tu taller, escribe antes de buscar qué concluirías si la frecuencia sale mayor, menor o parecida.

**Criterio de aceptación:** las tres conclusiones son distintas y ninguna va más allá del corpus. **Pista:** si dos de ellas dicen que tenías razón, reformula. **Solución comentada:** el resultado «parecido» es el que más cuesta escribir con honestidad, porque obliga a distinguir ausencia de diferencia de falta de datos.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| «En español se usa...» desde unos pocos libros | Representatividad ignorada | Limita la frase al corpus |
| Totales comparados entre partes desiguales | Sin normalizar | Da frecuencia y cifra bruta |
| Una obra explica todo el hallazgo | No se miró la dispersión | Indica casos por texto |
| Número sin haber leído las líneas | Confianza en la búsqueda | Clasifica a mano |
| Se busca una sola forma | Lema olvidado | Enumera formas y grafías |
| Lista de colocaciones tomada como significado | Medida no comprendida | Revisa frecuencias y ejemplos |
| «Es la palabra más importante porque es la más frecuente» | Frecuencia confundida con relevancia | Argumenta la relevancia leyendo |
| No se puede repetir el estudio | Sin registro | Guarda textos, búsquedas y criterios |

El error más habitual es el primero, porque la cifra da una seguridad que la muestra no respalda. El más fácil de evitar es el cuarto: diez minutos leyendo concordancias descubren homónimos, nombres propios y errores de digitalización que cambian el resultado.

## Autoevaluación

**1. ¿Qué convierte una colección de textos en corpus?**

<details><summary>Respuesta</summary>

Que se ha reunido con criterios explícitos sobre qué entra y por qué, con procedencia conocida, para estudiarlo.

</details>

**2. ¿Qué es la representatividad?**

<details><summary>Respuesta</summary>

La medida en que la muestra permite afirmar algo sobre la población de textos que se quiere describir.

</details>

**3. ¿Qué diferencia hay entre forma y lema?**

<details><summary>Respuesta</summary>

La forma es la palabra tal como aparece; el lema agrupa sus variantes, como «oscuro» para «oscura» y «oscuros».

</details>

**4. ¿Para qué sirve una concordancia?**

<details><summary>Respuesta</summary>

Para leer cada aparición con su contexto, clasificar sentidos, descartar casos y percibir patrones.

</details>

**5. Treinta casos en un solo libro de un corpus de veinte, ¿qué permiten decir?**

<details><summary>Respuesta</summary>

Que es un rasgo de ese libro. No del corpus en conjunto.

</details>

**6. ¿Qué significa que una palabra sea clave?**

<details><summary>Respuesta</summary>

Que su frecuencia en un corpus es inusual respecto de otro de referencia. Depende de la referencia elegida.

</details>

**7. ¿Puede un corpus mostrar qué pensaba una sociedad?**

<details><summary>Respuesta</summary>

No directamente. Muestra usos en ciertos textos. Pasar a las creencias requiere argumentos y fuentes adicionales.

</details>

**8. ¿Qué debes comprobar antes de reutilizar un corpus?**

<details><summary>Respuesta</summary>

Su composición, versión y condiciones de acceso y licencia, además de la ley aplicable y la privacidad si hay datos personales.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Corpus | corpus | Colección de textos reunida con criterios para su estudio. |
| Corpus de referencia | reference corpus | Corpus amplio usado como contraste general. |
| Representatividad | representativeness | Capacidad de una muestra para describir su población. |
| Ocurrencia y tipo | token, type | Cada aparición y cada forma distinta. |
| Lema | lemma | Forma que agrupa las variantes de una palabra. |
| Concordancia | concordance | Apariciones de una palabra con su contexto. |
| Colocación | collocation | Tendencia de palabras a coaparecer. |
| Palabra clave | keyword | Palabra inusualmente frecuente frente a una referencia. |
| Dispersión | dispersion | Reparto de las apariciones entre los textos. |
| Etiquetado | tagging | Asignación de categorías, como la gramatical, a las palabras. |

## Evidencia y criterio de aceptación

El artefacto es `mini-corpus.md`: un estudio con un corpus pequeño, preguntas, método y hallazgos con sus límites.

Lista de verificación:

- Pregunta delimitada en época, lugar o género.
- Criterios de inclusión escritos y lista de textos.
- Condiciones de uso comprobadas.
- Expresión de búsqueda y formas registradas.
- Líneas clasificadas con categorías previas.
- Frecuencias brutas, normalizadas y dispersión.
- Límites y una explicación alternativa.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Diseño | Textos a mano | Criterios y partes comparables | Justifica exclusiones y sesgos |
| Análisis | Solo cifras | Concordancias clasificadas | Casos dudosos y dispersión discutidos |
| Conclusión | Sobre toda la lengua | Limitada al corpus | Propone cómo contrastarla |

## Límites

La clase no enseña estadística de significación ni modelado, ni programación. Con corpus pequeños, muchas pruebas estadísticas no son apropiadas; pide ayuda antes de usarlas. Los corpus de habla tienen problemas propios de transcripción que no se tratan.

Las herramientas y los corpus en línea cambian de versión, interfaz y condiciones: verifica su documentación vigente y anota la fecha.

Un modelo de lenguaje no es un corpus consultable: no puede decirte de dónde sale un ejemplo ni cuántas veces ocurre algo, y puede inventar citas y cifras. No presentes sus respuestas como datos de uso, y declara cualquier asistencia. Para accesibilidad, ofrece las tablas en texto además de gráficos.

### ¿Cuántas palabras necesito?

Depende de la frecuencia de lo que buscas. Para una palabra gramatical bastan textos breves; para una expresión rara, millones pueden no ser suficientes. Si tras la búsqueda tienes un puñado de casos, descríbelos uno a uno y no calcules tendencias.

### ¿Puedo usar un buscador de internet como corpus?

Sus cifras de resultados son estimaciones opacas, cambian y mezclan repeticiones. Sirve para hallar un ejemplo, no para medir un uso.

### ¿Qué hago con las citas dentro de las obras?

Decídelo antes y aplícalo igual. Una novela puede reproducir cartas, refranes o versos ajenos que no representan el uso de quien escribe. Si preguntas por el estilo de la autora, conviene separarlos; si preguntas por lo que el lector encuentra en el libro, forman parte de él. Anota la decisión y cuántos casos afecta.

### ¿Puedo compartir mi corpus para que otros comprueben el estudio?

Solo si las licencias de todos los textos lo permiten. Cuando no, comparte la lista exacta de ediciones, los criterios, las expresiones de búsqueda y la clasificación con fragmentos mínimos. Otra persona podrá reconstruirlo sin que hayas redistribuido lo que no te pertenece.

### ¿Qué hago si el resultado no muestra nada?

Publícalo para ti con la misma ficha que un resultado llamativo. Saber que en tu muestra no se observa la diferencia que esperabas evita que repitas una impresión como si fuera un hecho. Revisa antes dos cosas: si la búsqueda encontraba lo que debía y si había casos suficientes para que una diferencia pudiera verse. Un resultado sin diferencia y con ocho ejemplos no es una respuesta, es el aviso de que necesitas más texto o una pregunta sobre algo menos raro.

### ¿Hace falta ser informático?

No para empezar. Un programa de concordancias y una hoja de cálculo permiten hacer el taller. Programar ayuda cuando los textos son muchos y cuando quieres repetir el mismo proceso sin errores manuales. En cualquier caso, lo que decide la calidad del estudio son la pregunta, los criterios y la lectura de los ejemplos.

### ¿Qué anoto para poder volver dentro de un año?

La fecha, los textos incluidos y excluidos, las búsquedas tal como las escribiste, el programa usado y las decisiones de clasificación con un ejemplo de cada una. Si al releer la ficha no puedes rehacer el recuento, falta algo. Complétala entonces, cuando todavía lo recuerdas, y no cuando alguien te pregunte.

Anota también lo que probaste y descartaste. Una búsqueda que devolvía demasiado ruido o un criterio que cambiaste a mitad del recuento explican tus cifras y ahorran el mismo tropiezo a la siguiente persona.

## Fuentes

- John Sinclair, *Corpus, Concordance, Collocation*, 1991. Qué respalda: la lectura de concordancias y colocaciones (sugerida, no consultada en esta versión).
- Douglas Biber, «Representativeness in Corpus Design», *Literary and Linguistic Computing*, 1993. Qué respalda: la definición de población y representatividad (sugerida, no consultada en esta versión).
- Tony McEnery y Andrew Hardie, *Corpus Linguistics: Method, Theory and Practice*. Qué respalda: métodos, ética y diseño de corpus (sugerida, no consultada en esta versión).
- Giovanni Parodi, *Lingüística de corpus: de la teoría a la empiria*. Qué respalda: una introducción en español (sugerida, no consultada en esta versión).
- Real Academia Española, Corpus del Español del Siglo XXI (CORPES XXI). Qué respalda: la existencia de un corpus de referencia del español actual (sugerida, no consultada en esta versión).
- Real Academia Española, Corpus Diacrónico del Español (CORDE). Qué respalda: la existencia de un corpus histórico consultable (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Esta clase amplía Estilística y estilometría y conversa con Semántica, pragmática y registro y con Fuentes de datos editoriales, donde la composición y la licencia de los datos vuelven a ser lo primero. La pregunta por lo que un corpus deja fuera enlaza con Intertextualidad y teoría del canon.

El siguiente paso es Retórica, argumentación y falacias. Hoy has visto una frase tentadora, «queda demostrado», convertirse en otra que dice cuánto, dónde y con qué reserva. Ese movimiento, de la conclusión a sus premisas, es el objeto de la próxima clase.

---

<div align="center">

**[← Clase 43.13](../../43/13/README.md) · [📘 Bloque 43](../../../partes/43-critica-y-teoria-literaria.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 43.15 →](../../43/15/README.md)**

[⏮ Bloque 42](../../../partes/42-datos-analitica-y-economia-editorial.md) · [Bloque 44 ⏭](../../../partes/44-adaptacion-transmedia-y-narrativa-multiformato.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
