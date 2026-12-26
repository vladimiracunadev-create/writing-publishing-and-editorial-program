<div align="center">

# 📗 Clase 30.14 — Indexación automática y asistida

**Bloque 30 · Bibliotecología, catalogación y preservación · clase 14 de 24**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 30.13](../../30/13/README.md) · [📘 Bloque 30](../../../partes/30-bibliotecologia-catalogacion-y-preservacion.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 30.15 →](../../30/15/README.md)**

[⏮ Bloque 29](../../../partes/29-revistas-y-publicaciones-seriadas.md) · [Bloque 31 ⏭](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md)

</div>

---

**Roles que más usan esta parte:** [Indexador/a y documentalista](../../../roles/indexador-documentalista.md) · [Bibliotecario/a y catalogador/a](../../../roles/bibliotecario-catalogador.md) · [Archivista y especialista en preservación digital](../../../roles/archivista-preservacion-digital.md) · [Mediador/a lector y bibliotecario/a escolar](../../../roles/mediador-lector-bibliotecario-escolar.md)

## Antes de empezar

En la clase Indexación de libros: índices analíticos construiste a mano el índice de un capítulo: leíste, marcaste pasajes, nombraste conceptos, agrupaste variantes y verificaste páginas. Guarda ese archivo y tu hoja de marcas, porque hoy van a ser la vara de medir.

No necesitas saber programar. Basta con que puedas abrir un archivo de texto, usar una hoja de cálculo y, si quieres ir más allá, pedir a un programa de tu elección que te proponga una lista de términos. Si no puedes o no quieres usar ningún programa de pago, la práctica incluye un camino sin ellos.

El caso conductor es ficticio y continúa el anterior. Nieves, la editora de Ediciones Marjal, recibe de un proveedor la oferta de un índice «generado en minutos» para «La imprenta en los pueblos de la sierra». La autora, Pilar Ocampo, está encantada porque la lista trae doscientas entradas. Nieves quiere saber cuánto sirve antes de aceptarla y cuánto trabajo quedará después.

Vas a producir `comparacion-indices.md`: la comparación entre un índice automático y uno manual del mismo texto, con las diferencias contadas, clasificadas y explicadas, y una decisión sobre cómo usar la herramienta.

## Resultados de aprendizaje

Al terminar podrás:

1. Describir qué hace un sistema de extracción de términos y de reconocimiento de nombres, sin atribuirle comprensión que no tiene.
2. Distinguir ruido, silencio, variantes sin unir y errores de localizador en una propuesta automática.
3. Calcular precisión y exhaustividad frente a una referencia humana y explicar qué no miden.
4. Diseñar un flujo de trabajo asistido con puntos de control y responsables.
5. Redactar la declaración de uso de la herramienta y decidir qué textos pueden enviarse a un servicio externo.
6. Comprobar localizadores y referencias de un índice mediante reglas simples.

## Por qué importa

Indizar consume horas y las editoriales buscan ahorrarlas. La promesa de hacerlo en minutos es atractiva y en parte cierta: un programa recorre cientos de páginas sin cansarse, no olvida una palabra y ordena en segundos. El problema es que aquello que parece un índice puede no serlo, y el fallo no salta a la vista. Una lista larga, alfabetizada y con números tiene aspecto de trabajo terminado.

Quien publica responde por lo que imprime. Si una persona usa el índice de un libro de historia local y llega a páginas que solo nombran de paso lo que buscaba, o si no llega a lo que sí se trataba, no culpa al programa: culpa al libro. Saber evaluar estas propuestas es la diferencia entre ahorrar trabajo y trasladar el coste al lector.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Extracción | Se cuentan y puntúan cadenas y frases | No equivale a entender de qué trata un pasaje |
| Nombres | El sistema detecta posibles personas y lugares | Confunde homónimos y categorías |
| Métricas | Precisión y exhaustividad frente a una referencia | Permiten discutir con cifras y no con impresiones |
| Revisión | Una persona decide con el texto delante | Es donde se crea la calidad |
| Privacidad | El texto puede salir de tu control | Un original inédito es sensible |
| Declaración | Se registra qué se usó y cómo | Permite responder por el resultado |

## La idea, paso a paso

### Qué hace la máquina y qué no

Cuando un programa «hace un índice», suele combinar varias operaciones. Primero extrae el texto del archivo y lo parte en unidades: páginas, frases, palabras. Después busca **candidatos**: palabras o frases que podrían merecer una entrada. Más tarde los puntúa y los filtra, a veces agrupa formas parecidas y, por último, anota en qué páginas aparece cada uno.

Ninguno de esos pasos equivale a la pregunta de la clase anterior: ¿encontraría algo útil quien llegue aquí? El programa sabe que una cadena aparece en la página 57; no sabe si allí se explica, se menciona, se niega o se usa como metáfora.

![Secuencia de cinco pasos de un sistema automático: preparar el texto, extraer candidatos, puntuarlos, agrupar variantes y revisar por una persona](../../../assets/diagramas/clases/30-14-1.svg)

La secuencia de la figura muestra que la revisión humana no es un añadido final optativo, sino el paso donde aparece el criterio. La conclusión que sostiene es que el valor de una propuesta se mide por el trabajo que ahorra después de revisarla, no por su tamaño. Deja de valer como descripción de cualquier producto concreto: hay sistemas que usan modelos de lenguaje y no separan claramente las etapas. En ellos conviene ser todavía más exigente, porque no se ve cómo decidieron.

### Extracción por frecuencia y sus límites

El método más sencillo cuenta cuántas veces aparece cada palabra o frase y se queda con las más frecuentes, después de quitar palabras funcionales como artículos y preposiciones. Es transparente y barato, y falla de forma previsible.

En un libro sobre imprentas, «imprenta» aparecerá centenares de veces y encabezará la lista, pero es el tema del libro y no orienta. «Imprimir», «impreso» e «impresores» se contarán por separado si el programa no reduce las palabras a una forma base. Un concepto tratado en un solo pasaje decisivo, como la primera multa impuesta a un taller, puede no aparecer jamás en el umbral.

Una mejora habitual pondera las palabras que son frecuentes en un capítulo y raras en los demás: así destaca lo característico de cada parte. Ayuda, y sigue siendo una medida de distribución de palabras, no de sentido. Un capítulo que cuenta una anécdota sobre un carro y una mula puede puntuar altísimo esas palabras sin que nadie vaya a buscarlas.

### Detección de nombres

El **reconocimiento de entidades nombradas** intenta localizar y clasificar nombres de personas, lugares y organizaciones. Es útil porque en un libro de historia los nombres propios son muchos y es fácil olvidar alguno. Los errores son de varios tipos.

Un apellido que coincide con un nombre común, como «Peña» o «Prado», puede clasificarse mal. Un nombre de imprenta puede tomarse por persona. «Madrid» puede referirse al lugar, a una institución que actúa desde allí o a un apellido. Y dos personas distintas con el mismo nombre quedarán fundidas en una sola entrada.

El ejemplo de la descripción del bloque es un buen recordatorio: un programa propone «Madrid» veinte veces cuando solo en tres pasajes el lugar es relevante. El dato importante no es que veinte sea muchas, sino que el programa no puede separar las tres de las diecisiete sin que alguien lea.

### Variantes y agrupación

Agrupar es decidir que «la viuda Ferrán», «doña Remedios Ferrán» y «Ferrán» son la misma persona. Las reglas automáticas unen formas que se parecen por escrito, con dos riesgos opuestos. Pueden unir lo que es distinto, como padre e hijo con el mismo nombre, y pueden separar lo que es lo mismo, como un apodo y un nombre civil que no se parecen.

El control de autoridades que estudiaste tiene aquí un papel inesperado: un pequeño archivo de **formas preferidas y variantes** preparado antes de pasar el texto por el programa reduce mucho el trabajo posterior. Es barato de hacer y se reutiliza en la segunda edición.

### Modelos de lenguaje: fluidez que no es verificación

Algunos servicios generan el índice completo pidiendo a un modelo de lenguaje que lo redacte. El resultado puede parecer muy natural, con subencabezamientos bien escritos. Esa naturalidad es el riesgo. Un modelo puede proponer un subencabezamiento que suena lógico y no corresponde a nada del texto, o asignar una página que no contiene lo descrito, o mezclar conocimiento general con lo que dice el libro.

Por eso no basta con leer la lista y asentir. Cada entrada de un índice generado así necesita comprobarse contra la página, igual que una cita. Si el texto es largo y el sistema no conserva de dónde salió cada dato, la auditoría puede costar más que indizar.

Recuerda además que la inteligencia artificial no es una fuente primaria. Puede sugerir; no puede certificar.

### Tres modos de usar la herramienta

![Comparación de tres modos: generar el índice completo, proponer candidatos para una persona y verificar un índice ya hecho](../../../assets/diagramas/clases/30-14-3.svg)

La comparación de la figura distingue tres usos con distinto reparto de la responsabilidad. La conclusión es que el segundo y el tercero suelen dar mejor relación entre ahorro y control, porque la persona conserva la decisión y el programa hace lo que hace bien: recorrer sin cansarse. Deja de valer como regla universal. En un catálogo de piezas o en un manual muy regular, con términos definidos y repetitivos, una generación automática revisada por muestreo puede ser razonable. Lo que no cambia es que alguien define la regla y comprueba que se cumple.

### Medir: precisión y exhaustividad

Para comparar una propuesta con un índice de referencia se usan dos medidas. La **precisión** responde a la pregunta: de lo que propuso el programa, ¿qué proporción es pertinente? La **exhaustividad** responde a: de lo pertinente que hay en la referencia, ¿qué proporción encontró?

Ejemplo ficticio con números pequeños. Tu índice manual tiene 40 entradas. El programa propone 100. De esas 100, 24 coinciden con entradas pertinentes tuyas, aunque a veces con otro nombre. La precisión es 24 sobre 100, es decir, 0,24. La exhaustividad es 24 sobre 40, es decir, 0,60.

La lectura es: tres de cada cuatro propuestas son ruido y faltan dos de cada cinco cosas que consideraste importantes. No es un juicio moral sobre el programa; es un dato que sirve para estimar trabajo.

![Matriz de cuatro casillas: propuesto y pertinente, propuesto e irrelevante, omitido y pertinente, omitido e irrelevante](../../../assets/diagramas/clases/30-14-2.svg)

La matriz de la figura muestra las cuatro posibilidades. La conclusión que sostiene es que el silencio, lo omitido y pertinente, es el fallo más peligroso porque no deja rastro en la propuesta: para verlo necesitas la referencia. El ruido molesta, pero se ve. La figura deja de valer si la referencia misma está equivocada: tu índice manual también es un juicio. Por eso conviene que otra persona revise una muestra de los desacuerdos, porque a veces el programa acierta donde tú no miraste.

### Lo que las métricas no miden

Precisión y exhaustividad cuentan entradas. No miden si el encabezamiento está bien elegido, si las subentradas orientan, si las remisiones funcionan ni si las páginas son correctas. Una propuesta puede tener una coincidencia alta de nombres y localizadores mal puestos. Mide por separado al menos: entradas pertinentes, localizadores correctos en una muestra, variantes sin unir y remisiones rotas.

Tampoco miden el coste. Anota cuántos minutos tardas en revisar la propuesta y compáralos con los que tardaste en hacer el índice. Si revisar 100 entradas te lleva casi lo mismo que indizar, el ahorro es ilusorio, aunque quizá la propuesta te haya servido para encontrar dos conceptos olvidados.

### Preparar el texto

Buena parte de los errores nacen antes de la extracción. Si el archivo es un PDF con dos columnas, cabeceras repetidas, guiones de partición y notas intercaladas, el texto extraído puede salir desordenado. La cabecera «La imprenta en los pueblos de la sierra» repetida en cada página inflará la frecuencia de sus palabras. Un «impren-» al final de línea puede contarse como una palabra distinta.

Antes de medir nada, revisa una muestra del texto extraído: que las páginas tengan su número correcto, que las notas no corten frases, que las tildes y la «ñ» sobrevivan. Un resultado malo por una extracción mala no dice nada sobre el método.

### Privacidad y derechos

Un original inédito es un bien sensible. Antes de subirlo a un servicio externo pregunta: ¿qué hace el proveedor con el texto?, ¿lo conserva?, ¿lo usa para entrenar modelos?, ¿lo permite el contrato con la autora?, ¿hay datos personales de terceros? Las condiciones cambian con el tiempo y entre proveedores, así que verifica la vigencia y deja constancia de la fecha en que las leíste.

Si no tienes permiso para sacar el texto, hay alternativas: programas que funcionan en tu propio equipo, extracción de términos sobre un solo capítulo autorizado o, sencillamente, indizar a mano. No es un retroceso: es respetar un límite.

### Declarar el uso

Usa la declaración de uso de IA del programa para registrar qué herramienta empleaste, en qué versión o fecha, para qué tarea, qué texto le diste, qué revisaste y quién respondió. En el libro puede bastar una línea en la nota del índice si la editorial lo decide. El propósito de registrar no es pedir perdón por usar una herramienta, sino permitir que alguien reconstruya lo que pasó cuando aparezca un error.

### Reglas simples que sí conviene automatizar

No todo lo automático es incierto. Comprobar que cada remisión «véase» apunta a una entrada existente, que ningún localizador supera el número total de páginas, que no hay dos entradas idénticas salvo mayúsculas, que los rangos van de menor a mayor o que no hay paréntesis sin cerrar son reglas claras. Un programa o una hoja de cálculo las verifican en segundos y sin interpretar. Si vas a automatizar algo primero, empieza por ahí: es barato, fiable y ahorra un tipo de error vergonzoso.

Puedes hacerlo sin programar. Pon en una columna las entradas y en otra los localizadores separados. Usa una función de búsqueda para confirmar que los destinos de cada remisión existen en la columna de entradas. Ordena los localizadores y mira los extremos.

### El umbral y el efecto de la agrupación

Casi todas las herramientas permiten fijar un **umbral**: cuántas veces debe aparecer un término o qué puntuación mínima necesita para entrar en la lista. Subir el umbral reduce el ruido y aumenta el silencio; bajarlo hace lo contrario. No existe un valor correcto en abstracto, y conviene probar dos o tres para ver el intercambio con tus propios datos.

Ejemplo ficticio. Con un umbral bajo el programa propone 180 candidatos, entre los que están 30 de tus 40 entradas. Con un umbral alto propone 45, con 18 de las tuyas. En el primer caso revisas mucho y pierdes poco; en el segundo revisas poco y pierdes bastante. Si la revisión manual de cada candidato cuesta un minuto, el umbral bajo son tres horas de repasar para rescatar doce entradas más. Quizá las doce merezcan la pena, o quizá haya un camino mejor: añadir a mano la lista de conceptos que tú ya sabes que importan.

La agrupación tiene un efecto parecido. Una regla agresiva junta más variantes y confunde más homónimos; una prudente deja más duplicados que fusionarás después. Es preferible ver duplicados, que son evidentes al ordenar, que no ver una fusión de dos personas, que queda escondida detrás de una sola entrada ordenada y limpia.

### Cuando el texto no está en tu lengua dominante

Las herramientas suelen funcionar mejor en unas lenguas que en otras, y también varían entre registros. Un libro con nombres en una lengua indígena, citas en latín o grafías antiguas puede producir candidatos mal cortados, nombres sin reconocer o palabras separadas donde no deben. No supongas que el rendimiento que viste en una prueba con texto periodístico se mantendrá en un ensayo histórico.

Si tu libro cita documentos con ortografía antigua, decide una forma de entrada actual y prepara las variantes como lista de entrada. «Ympresor» e «impresor» deben ir juntos, y esa unión la decides tú.

### La persona en el circuito

Un flujo asistido razonable asigna responsabilidades. Alguien prepara el texto y las listas de variantes. Alguien ejecuta la herramienta y guarda la salida original sin modificar. Alguien revisa entrada por entrada con la página delante y añade lo que falta. Alguien distinto verifica una muestra de localizadores y remisiones. Se anotan tiempos y decisiones.

La persona revisora necesita permiso para rechazar. Si la plantilla de trabajo asume que la propuesta es casi correcta, la revisión tenderá a confirmar. Este sesgo de aceptación es real en cualquier trabajo asistido: cuando algo llega escrito y ordenado, cuesta más borrarlo que haberlo evitado.

Una técnica que ayuda es revisar en dos pasadas. En la primera decides solo «entra» o «sale», sin corregir redacción. En la segunda, con la lista reducida, redactas nombres y subencabezamientos. Separar las decisiones evita que una entrada defectuosa se salve porque ya te esforzaste en arreglarla.

### Cómo elegir la muestra para revisar

Rara vez podrás comprobar todos los localizadores de un libro largo antes de decidir si una herramienta merece la pena. Entonces revisas una **muestra**, y la forma de elegirla cambia lo que puedes concluir. Si escoges las entradas que te llaman la atención, encontrarás muchos errores o muy pocos según tu humor. Si tomas los primeros treinta localizadores alfabéticos, medirás lo que ocurre con las letras A y B, que quizá sean sobre todo nombres.

Una forma sencilla y honesta es numerar todos los localizadores y elegir uno de cada tantos, empezando en un punto al azar. Otra es estratificar: unos cuantos de nombres, otros de conceptos, otros de lugares, porque cada categoría falla de manera distinta. Anota cómo elegiste. Si después alguien repite el ejercicio, debe poder obtener una muestra comparable.

Sé prudente al extrapolar. Seis errores en treinta comprobaciones indican que hay un problema que no puedes ignorar; no indican que el índice completo tenga exactamente un 20 % de fallos. La muestra sirve para decidir si hay que revisar todo, y en un índice casi siempre la respuesta es sí, porque un solo localizador falso es un error visible para quien lo sufre. Sirve también para estimar cuánto tiempo costará esa revisión, que es la cifra que la editora necesita para planificar.

### Una hoja de revisión que ayuda a pensar

La hoja donde anotas la revisión no es un trámite: es la herramienta que te obliga a distinguir tipos de fallo. Con una columna de «motivo» escrita con un vocabulario cerrado puedes contar después. Un conjunto útil es: acierto; variante de una entrada propia; duplicado; mención de paso; tema general del libro; fragmento o palabra mal cortada; homónimo mezclado; categoría errónea; localizador falso.

Con esas etiquetas, al terminar verás un patrón. Si dominan los fragmentos, el problema está en la preparación del texto y conviene rehacer la extracción antes de juzgar el método. Si dominan las menciones de paso, el método está contando apariciones y puedes anticipar que seguirá haciéndolo. Si dominan los homónimos, una lista previa de personas te ahorrará la mayor parte del trabajo. Las etiquetas transforman «la herramienta es mala» en una decisión concreta sobre qué cambiar.

Añade además una columna para el tiempo, aunque sea aproximado por bloques de veinte entradas. Te dirá si la revisión se acelera cuando aprendes a reconocer los fallos repetidos o si cada entrada cuesta lo mismo, algo que no se intuye bien sin anotarlo.

### Qué cambia en una segunda edición

El ahorro más claro de un flujo asistido suele aparecer en la revisión de ediciones posteriores. Si el autor añade un capítulo y corrige pasajes, hay que saber qué entradas quedan afectadas. Una herramienta puede listar en qué páginas nuevas aparecen los nombres y términos que ya estaban en el índice, y señalar formas nuevas que no existían. No decide si merecen entrada, pero reduce el trabajo de buscar.

Para que esto funcione, el índice anterior debe estar guardado en un formato que se pueda procesar, con las decisiones anotadas y la lista de variantes. Si solo existe como páginas compuestas en un PDF, habrá que rehacer parte del trabajo. Conviene pedir al maquetador o a quien indiza la versión editable y conservarla junto al archivo del libro. Es una decisión pequeña que se toma el día de publicar y que se agradece tres años después.

## Ejemplo guiado

### Caso: la oferta del índice en minutos

El caso y todas las cifras son ficticios.

**Paso 1. Definir la prueba.** Nieves no acepta la oferta sobre el libro entero. Elige el capítulo que ya tiene índice manual, el mismo de la clase anterior, con 38 entradas. Pide al proveedor el resultado para ese capítulo y las condiciones sobre conservación del texto. La autora autoriza por escrito el envío de un capítulo.

**Paso 2. Guardar la salida.** La propuesta trae 96 entradas. Nieves guarda el archivo tal como llegó, con nombre y fecha.

**Paso 3. Clasificar.** Recorre las 96 con la página delante. Encuentra:

- 22 coincidencias exactas o casi exactas con entradas propias.
- 7 que corresponden a entradas propias con otro nombre, como «permiso» frente a «impresión, licencias de».
- 3 nuevas y válidas, que ella había pasado por alto: un impuesto sobre el papel, un taller vecino y un periódico.
- 64 rechazadas: menciones de paso, palabras del tema general, fragmentos de frase y duplicados por mayúsculas.

**Paso 4. Calcular.** Las pertinentes propuestas son 22 más 7 más 3, es decir, 32. La precisión, 32 sobre 96, es aproximadamente 0,33. Para la exhaustividad usa como referencia sus 38 entradas más las 3 nuevas, 41 en total: 32 sobre 41, aproximadamente 0,78. Faltan 9 entradas, casi todas conceptos sin palabra fija, como «aprendizaje del oficio».

**Paso 5. Comprobar localizadores.** En una muestra de 30 localizadores, 6 apuntan a una página sin tratamiento y 2 a una página equivocada por un guion de partición. La muestra es pequeña; no extrapola con certeza, pero justifica revisar todos.

**Paso 6. Medir el tiempo.** Revisar le llevó dos horas; hacer el índice manual del capítulo, dos y media. El ahorro es modesto y vino con un beneficio real: tres entradas nuevas.

**Paso 7. Decidir.** Nieves resuelve usar la herramienta en modo de candidatos para el libro entero, preparar antes la lista de variantes de personas y lugares, revisar entrada por entrada y declarar el uso. No acepta el índice tal cual.

### Antes y después de una entrada

Propuesta automática: «Imprenta, 5, 7, 8, 9, 12, 14, 15, 16, 19, 22, 23, 27, 30, 33».

Después de la revisión, la entrada desaparece porque es el tema del libro, y sus pasajes se reparten en «talleres, apertura de», «prensas, compra y reparación de» y «oficiales y aprendices». La persona que busca ya no recibe catorce números sin pista, sino tres puertas.

### Caso 2: un nombre que son dos personas

El siguiente caso es igualmente ficticio. En el capítulo aparecen «Tomás Ríos, impresor de Robledal» y, treinta años después, «Tomás Ríos», que abre una papelería. El programa los funde en una entrada con doce localizadores. Nieves lee las páginas y ve que son abuelo y nieto, algo que el texto dice en una sola frase.

La corrección tiene tres partes. Primero, separa las dos personas con aclaraciones breves y estables: «Ríos, Tomás (impresor)» y «Ríos, Tomás (papelero)». Segundo, reparte los localizadores leyendo cada uno, sin asumir que todos los anteriores a cierta página son del abuelo, porque el texto vuelve al pasado en algún momento. Tercero, añade el caso a la lista de variantes como «no unir», para que no vuelva a ocurrir en otra ejecución.

La enseñanza es que la información que separa a las dos personas estaba en el libro, en una frase que ninguna medida de frecuencia habría destacado. La lectura la encontró porque buscaba sentido.

## Práctica

**Materiales.** El capítulo y el índice manual de la clase anterior, con texto en un formato que puedas copiar y del que tengas derecho a hacer uso para estudio; una hoja de cálculo; y, opcionalmente, una herramienta de extracción de términos o un asistente de texto.

**Tiempo.** Dos a tres horas.

**Camino sin programa.** Toma el texto, cuenta manualmente o con la búsqueda del procesador las veinte palabras de contenido más repetidas, quita artículos y preposiciones y trata esa lista como la propuesta «automática». Es un sustituto pobre a propósito: te permite ver ruido y silencio con un método transparente.

**Pasos.**

1. Comprueba que puedes enviar el texto si usas un servicio externo; si no, usa el camino sin programa (10 minutos).
2. Genera la propuesta y guarda el archivo original (20 minutos).
3. Crea una hoja con columnas: entrada propuesta, pertinente (sí o no), motivo, equivalente en tu índice, localizador correcto (sí o no) (60 minutos).
4. Lista las entradas de tu índice que no aparecen (20 minutos).
5. Calcula precisión y exhaustividad y escribe qué no miden (15 minutos).
6. Redacta la decisión: cómo usarías la herramienta y con qué controles (25 minutos).

**Entregables.** `comparacion-indices.md`, `propuesta-original.txt`, `hoja-revision.csv` y la declaración de uso si empleaste un sistema de IA.

## Ejercicios

**1. Calcular.** Referencia de 50 entradas, propuesta de 80, de las cuales 30 coinciden. *Criterio:* precisión y exhaustividad correctas y una frase que las interprete. *Solución comentada:* 30/80 = 0,375; 30/50 = 0,60. Más de la mitad de la propuesta es ruido y falta el 40 % de lo pertinente.

**2. Clasificar fallos.** Inventa diez propuestas para un texto de dos páginas tuyo y etiqueta cada una: ruido, variante, silencio, página errónea o acierto. *Criterio:* cada etiqueta lleva la frase del texto que la justifica. *Pista:* para el silencio tienes que añadir lo que falta.

**3. Lista de variantes.** Prepara una tabla de formas preferidas y variantes para cinco nombres de un texto. *Criterio:* cada variante lleva una prueba de que es la misma entidad. *Pista:* un apellido compartido no prueba identidad.

**4. Regla automatizable.** Escribe en lenguaje llano tres reglas que un programa pueda verificar en un índice. *Criterio:* cada una se puede comprobar sin interpretar el texto. *Solución comentada:* remisión con destino existente; localizador no mayor que la última página; rango con inicio menor que el final.

**5. Decisión defendible.** Tienes permiso solo para un capítulo y un plazo de una semana. Decide qué modo usar y por qué. *Criterio:* explicas riesgos, controles y qué harías si la herramienta falla.

**6. Muestrear con honradez.** De 240 localizadores, describe cómo elegirías 30 y qué podrías afirmar si hallas 5 errores. *Criterio:* el método de selección es reproducible y la conclusión no se presenta como porcentaje exacto del total. *Pista:* piensa en qué categorías de entrada podrían fallar de forma distinta.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| El índice tiene entradas gigantes del tema del libro | Se aceptó la frecuencia como criterio | Descomponer en aspectos y excluir el tema general |
| Dos personas distintas en una sola entrada | Agrupación por parecido | Revisar en contexto y separar con aclaraciones |
| Páginas sin nada sobre la entrada | Se copió el listado de apariciones | Comprobar cada localizador |
| Falta un concepto sin palabra fija | El método solo ve cadenas | Releer y añadir a mano |
| No se puede reconstruir qué hizo la herramienta | No se guardó la salida | Conservar original, fecha y parámetros |
| El original circuló sin permiso | No se leyeron las condiciones | Pedir autorización o trabajar en local |

El más grave es aceptar sin revisar porque la lista parece completa. El segundo, subir un texto inédito sin permiso: un índice se rehace, pero la confianza de la autora y los compromisos contractuales no siempre.

## Autoevaluación

**1. ¿Qué es un candidato en un sistema de extracción?**

<details><summary>Respuesta</summary>

Una palabra, frase o nombre que el método considera posible entrada. No es una entrada hasta que alguien comprueba que hay un tratamiento útil.

</details>

**2. ¿Por qué una lista por frecuencia deja fuera asuntos importantes?**

<details><summary>Respuesta</summary>

Porque algunos conceptos se tratan con palabras variadas o en un solo pasaje. La frecuencia mide repetición, no relevancia.

</details>

**3. ¿Qué es el silencio y por qué es difícil de detectar?**

<details><summary>Respuesta</summary>

Son las entradas pertinentes que la propuesta omite. No dejan rastro en ella, así que solo se ven comparando con una referencia o leyendo de nuevo.

</details>

**4. ¿Qué distingue precisión de exhaustividad?**

<details><summary>Respuesta</summary>

La precisión mide cuánto de lo propuesto es pertinente; la exhaustividad, cuánto de lo pertinente fue propuesto. Una herramienta puede ser alta en una y baja en otra.

</details>

**5. ¿Qué riesgo tiene un índice redactado por un modelo de lenguaje?**

<details><summary>Respuesta</summary>

Que suene correcto y contenga subentradas o páginas que no corresponden al texto. Cada entrada se verifica contra la página.

</details>

**6. ¿Qué preguntarías antes de subir un original a un servicio?**

<details><summary>Respuesta</summary>

Si lo conserva, si lo usa para otros fines, si el contrato lo permite y si hay datos personales. Se registran las condiciones y su fecha.

</details>

**7. ¿Cuál es el beneficio de guardar la salida original?**

<details><summary>Respuesta</summary>

Permite auditar qué aportó la herramienta, qué cambió la persona y qué errores venían de origen.

</details>

**8. ¿Cuándo el ahorro es ilusorio?**

<details><summary>Respuesta</summary>

Cuando revisar y corregir cuesta casi tanto como hacerlo a mano. Puede quedar el beneficio de haber descubierto algo, que conviene contar aparte.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| extracción de términos | term extraction | Obtención automática de palabras y frases candidatas |
| reconocimiento de entidades | named entity recognition | Detección y clasificación de nombres propios |
| precisión | precision | Proporción de lo propuesto que es pertinente |
| exhaustividad | recall | Proporción de lo pertinente que fue propuesto |
| ruido | noise | Propuestas que no deberían estar |
| silencio | silence | Entradas pertinentes que faltan |
| referencia de evaluación | gold standard | Índice humano contra el que se compara |
| modelo de lenguaje | language model | Sistema que genera texto a partir de patrones aprendidos |

## Evidencia y criterio de aceptación

El artefacto es `comparacion-indices.md` con la hoja de revisión.

- [ ] Se compara una propuesta automática con un índice manual del mismo texto.
- [ ] Cada entrada propuesta está clasificada con motivo.
- [ ] Están listadas las entradas omitidas.
- [ ] Hay precisión y exhaustividad con sus límites explicados.
- [ ] Se comprobó una muestra de localizadores.
- [ ] La decisión de uso incluye controles, responsables y permiso sobre el texto.
- [ ] La declaración de uso está completa si hubo un sistema de IA.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Comparación | Impresiones generales | Conteo con categorías | Conteo, ejemplos y causas |
| Verificación | Sin mirar páginas | Muestra comprobada | Muestra justificada y límites de extrapolación |
| Decisión | «Sirve» o «no sirve» | Modo de uso definido | Modo, controles, coste y responsabilidades |

## Límites

No evaluamos aquí productos concretos ni recomendamos proveedores: sus funciones y condiciones cambian, así que verifica la vigencia antes de contratar. Las cifras de los ejemplos son inventadas y no describen el rendimiento de ningún sistema. La comparación contra un único índice humano tiene límites, porque dos personas competentes no indizan igual.

Ética y derechos: usa solo textos sobre los que tengas permiso y evita enviar datos personales. Accesibilidad: un índice generado puede carecer de estructura navegable, y esto se revisa como cualquier otro contenido. Uso de IA: declara y verifica; la responsabilidad del resultado sigue siendo humana.

### ¿Sirve más en libros técnicos que en literarios?

Suele funcionar mejor donde los términos son estables y repetidos. En ensayo narrativo, donde un asunto se trata con imágenes y relatos, la lectura humana pesa mucho más. Pruébalo en tu material antes de suponerlo.

### ¿Puede la herramienta aprender de mis correcciones?

Depende del producto y de su configuración. No lo des por hecho; comprueba qué conserva y con qué permiso.

### ¿Qué le digo a una autora entusiasmada por la lista larga?

Que la longitud no es una medida de calidad y que la mejor manera de saberlo es probar juntas. Elijan tres asuntos que ella considere centrales y búsquenlos en la propuesta, página por página. Si llegan a menciones de paso o no llegan, la conversación deja de ser una opinión tuya contra su ilusión y pasa a ser algo que ambas vieron. Ofrécele además un papel concreto: aportar la lista de conceptos que no puede faltar, que es justo lo que la máquina no sabe.

### ¿Debo rechazar toda propuesta automática?

No. Rechazar por principio desperdicia lo que sí hace bien: recorrer el texto sin cansarse y recordar apariciones que tú pasaste por alto. Lo que conviene rechazar es la idea de que el resultado no necesita lectura.

### ¿Cómo explico el resultado a quien paga?

Con tres cifras y un ejemplo. Cuántas propuestas eran útiles, cuántas entradas faltaban y cuánto tiempo costó revisar, seguidas de un caso concreto en el que la máquina falló y otro en el que ayudó. El ejemplo hace comprensible la cifra: una página citada veinte veces cuyo contenido era irrelevante dice más que un porcentaje. Termina con la decisión propuesta y con lo que se necesitaría para cambiarla, por ejemplo una lista de variantes preparada o permiso para procesar el libro completo. Así la conversación trata del trabajo y no de si la tecnología es buena o mala en general, una discusión que no ayuda a nadie a publicar un índice fiable.

### ¿Sirve repetir la prueba con otro texto?

Sí, y conviene que sea de otra clase. Un capítulo lleno de nombres y otro argumentativo ponen a prueba cosas distintas. Si la herramienta rinde bien en el primero y mal en el segundo, ya sabes dónde usarla con más control y dónde no merece la pena. Guarda ambas comparaciones con el mismo formato de hoja para poder contrastarlas sin depender de la memoria.

## Fuentes

- ISO 999, *Information and documentation — Guidelines for the content, organization and presentation of indexes*. Qué respalda: criterios de un índice bien construido, contra los que se revisa cualquier propuesta (sugerida, no consultada en esta versión).
- Nancy C. Mulvany, *Indexing Books*, University of Chicago Press. Qué respalda: la diferencia entre indizar ideas y listar apariciones (sugerida, no consultada en esta versión).
- Christopher D. Manning, Prabhakar Raghavan y Hinrich Schütze, *Introduction to Information Retrieval*, Cambridge University Press. Qué respalda: definiciones de precisión y exhaustividad y ponderación de términos (sugerida, no consultada en esta versión).
- Dan Jurafsky y James H. Martin, *Speech and Language Processing*. Qué respalda: reconocimiento de entidades y modelos de lenguaje (sugerida, no consultada en esta versión).
- American Society for Indexing. Qué respalda: recursos profesionales sobre indización asistida (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Esta clase se apoya en Indexación de libros: índices analíticos y prepara IA aplicada al ecosistema editorial, donde se estudian el uso, la declaración y la verificación de estos sistemas con más amplitud. La lista de variantes que preparaste es una pequeña extensión de Control de autoridades.

La siguiente clase, Archivística básica para editoriales, cambia de escala: en lugar de ordenar el contenido de un libro, ordenarás los documentos que la editorial produce al hacerlo, incluidas las salidas de herramientas y las decisiones que hoy anotaste.

---

<div align="center">

**[← Clase 30.13](../../30/13/README.md) · [📘 Bloque 30](../../../partes/30-bibliotecologia-catalogacion-y-preservacion.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 30.15 →](../../30/15/README.md)**

[⏮ Bloque 29](../../../partes/29-revistas-y-publicaciones-seriadas.md) · [Bloque 31 ⏭](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
