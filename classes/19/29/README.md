<div align="center">

# 📗 Clase 19.29 — Corrección de ebooks y archivos digitales

**Bloque 19 · Corrección y edición profesional · clase 29 de 36**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 19.28](../../19/28/README.md) · [📘 Bloque 19](../../../partes/19-correccion-y-edicion-profesional.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 19.30 →](../../19/30/README.md)**

[⏮ Bloque 18](../../../partes/18-oratoria-y-entrevista.md) · [Bloque 20 ⏭](../../../partes/20-construccion-integral-de-un-libro.md)

</div>

---

**Roles que más usan esta parte:** [Editor/a de adquisiciones](../../../roles/editor-adquisiciones.md) · [Editor/a de desarrollo](../../../roles/editor-desarrollo.md) · [Editor/a de línea y corrector/a de estilo](../../../roles/editor-linea-correccion-estilo.md) · [Corrector/a ortotipográfico y de pruebas](../../../roles/corrector-ortotipografico.md) · [Lector/a editorial y dictaminador/a](../../../roles/lector-editorial-dictaminador.md) · [Editor/a de revista y publicaciones seriadas](../../../roles/editor-revista.md)

## Antes de empezar

Vienes de revisar la prueba de imprenta, donde el resultado era un objeto con páginas fijas: sabías en qué página estaba cada línea y podías aprobar un diseño concreto. En un libro digital esa certeza desaparece en buena parte. Traes también la corrección de pruebas, el cotejo y la idea de versión identificada. Todo eso sigue valiendo, pero se añaden preguntas nuevas: ¿se puede navegar?, ¿llevan los enlaces a donde dicen?, ¿qué pasa si alguien agranda la letra?, ¿se entiende el libro si no se ven las imágenes?

El caso de la clase es inventado. La misma editorial que preparó *Cuadernos de la ribera* encarga la revisión de su versión digital en formato EPUB. Lucía Ferrer recibe un archivo `ribera.epub` con 34 notas, un índice de doce capítulos, ocho fotografías y una tabla de fechas. El correo dice: «Ya está revisado el texto, solo mirad que el ebook funcione». La palabra «funcione» esconde casi todo el trabajo.

Vas a producir un archivo llamado `informe-epub.md`: un informe de revisión con enlaces, índice y renderizado comprobados, indicando en qué entorno se probó cada cosa.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar qué cambia al corregir un libro digital respecto de uno impreso, y por qué.
2. Revisar la navegación de un EPUB: índice, orden de lectura y jerarquía de títulos.
3. Comprobar enlaces internos y externos, incluidas las notas en sus dos sentidos.
4. Evaluar si las imágenes y las tablas siguen siendo comprensibles con texto alternativo, letra grande o pantalla pequeña.
5. Diseñar una prueba en varios lectores y documentar el entorno de cada observación.
6. Atribuir cada fallo a su origen y redactar un informe que permita reproducirlo y arreglarlo.

## Por qué importa

Un libro digital defectuoso no se nota siempre al abrirlo. La portada aparece, las primeras páginas se leen bien y el fallo está en el capítulo nueve: una nota que lleva a otra, una tabla cortada, una imagen que desaparece en fondo oscuro. Quien lee se detiene, pierde el hilo y a menudo no vuelve. Además, el defecto no se arregla solo en el ejemplar de quien se queja: hay que corregir el archivo y volver a distribuirlo.

Hay personas que dependen especialmente de que la estructura esté bien hecha: quienes usan lector de pantalla o necesitan letra muy grande. Para ellas un título que solo parece título porque está en negrita no sirve para saltar de capítulo. La revisión de un ebook es también revisión de acceso.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Texto fluido | El contenido se reparte según pantalla y ajustes | No existe «la página 57» estable |
| Índice navegable | Una lista de enlaces que el lector usa para saltar | Sin ella, orientarse es muy difícil |
| Enlaces y notas | Cada enlace apunta a un identificador | Un identificador equivocado lleva a otro sitio |
| Texto alternativo | Descripción que sustituye a la imagen | Permite comprender sin ver |
| Estilos | Hojas de estilo que la aplicación interpreta | Lo forzado puede volverse ilegible |
| Entornos | Aplicaciones y aparatos distintos | El mismo archivo se muestra de formas diferentes |

## La idea, paso a paso

### Qué es un EPUB, en lo que te concierne

Un **EPUB** es un formato de libro digital basado en tecnologías de la web. Por dentro es un archivo comprimido que contiene, en esencia, documentos de texto marcados en XHTML, hojas de estilo en CSS, imágenes, un documento de navegación y un archivo de paquete que lista todo y fija el orden de lectura. El estándar lo mantiene el W3C.

No necesitas programar para revisar un EPUB, pero te ayuda saber tres cosas. El texto está dividido en varios documentos, a menudo uno por capítulo. Los enlaces funcionan porque apuntan a un documento y, dentro de él, a un identificador. Y la aplicación que abre el libro decide muchas cosas de presentación, con ajustes que controla quien lee: tamaño, tipo de letra, márgenes, color de fondo.

De ahí la consecuencia principal. En el PDF revisas una composición; en el EPUB revisas una **estructura** que se compone en cada aparato. Una línea «mal cortada» casi nunca es un problema a corregir a mano, porque en otra pantalla el corte será otro. En cambio, un título que no está marcado como título es un problema en todas partes.

### Texto fluido y página fija

El libro digital no es uno solo. El **EPUB de texto fluido**, también llamado reflowable, reorganiza el contenido según la pantalla. El **EPUB de diseño fijo** conserva la posición de los elementos, útil en álbumes ilustrados o libros muy visuales. El **PDF** es de página fija y a veces se vende como libro digital.

![Comparación entre un archivo de página fija y un libro de texto fluido según quién decide la forma y qué se revisa](../../../assets/diagramas/clases/19-29-2.svg)

La comparación muestra quién decide la forma. En página fija decides tú y la revisión se parece a la de la prueba de imprenta, más los enlaces y el etiquetado. En texto fluido decide en buena medida quien lee. La comparación se queda corta con el diseño fijo, que es un caso intermedio: tiene lenguaje de EPUB y comportamiento de página, y conviene probarlo en pantallas pequeñas, donde suele verse diminuto.

**Ejemplo.** Lucía encuentra que en su teléfono el epígrafe de un capítulo queda partido en cuatro líneas irregulares. No lo corrige con saltos de línea forzados, porque en una tableta esos saltos crearían huecos absurdos. Si la forma del verso es significativa, pide que se marque como verso, con su estructura, y que el estilo controle la sangría de continuación.

**Contraejemplo.** Alguien añade espacios en blanco para centrar un título. En la pantalla del maquetador se ve centrado; en otra, los espacios se reparten y el título queda torcido. La presentación se hace con estilos, no con caracteres.

### Validar antes de revisar

Antes de leer conviene pasar el archivo por un **validador**, una herramienta que comprueba que cumple las reglas del formato. La herramienta de referencia para EPUB se llama EPUBCheck y la mantiene el W3C. Un validador detecta cosas como enlaces a identificadores inexistentes, archivos declarados que faltan o marcado mal formado.

Dos advertencias. La primera: un archivo válido puede estar mal. El validador no sabe que la nota 7 apunta al texto de la nota 8, porque ambos destinos existen. La segunda: el validador genera mensajes técnicos que normalmente resuelve quien produce el archivo. Tu parte es pedir el informe, anotar la versión de la herramienta y remitir los errores, no interpretarlos a ciegas.

El orden importa. Si hay errores graves de estructura, los enlaces y el índice que pruebes pueden cambiar al arreglarlos, y habrías revisado en vano. Primero la validación, luego la revisión humana.

### Índice navegable y orden de lectura

El EPUB tiene un **documento de navegación** que la aplicación usa para mostrar el índice. No es lo mismo que la página de índice que puede aparecer dentro del texto; ambas deben existir o coincidir según lo que decida la editorial, y conviene comprobar las dos.

Revisa en este orden. ¿Están todas las secciones que deben estar, incluidas introducción, notas y agradecimientos? ¿Sobran entradas, como una página en blanco o la portadilla repetida? ¿Coincide cada etiqueta con el título real, letra por letra? ¿Cada entrada salta al comienzo correcto y no a media página? ¿La jerarquía refleja la del libro: partes que contienen capítulos, capítulos que contienen apartados?

El **orden de lectura** es la secuencia en que se presentan los documentos al pasar páginas. Recórrelo entero, sin usar el índice, y comprueba que sigue la lógica del libro. Los errores aquí son desconcertantes: un apéndice antes del último capítulo, los créditos en medio, una cubierta que aparece dos veces.

**Jerarquía de títulos.** Pide ver, o mira con la lista de encabezados de un lector accesible, que cada título esté marcado con su nivel. La causa habitual de fallo es que en el documento original alguien puso un título como párrafo en negrita grande en lugar de usar el estilo de título. El programa de conversión no puede adivinarlo. La solución correcta está en el origen: aplicar estilos en el manuscrito y volver a exportar, para que el arreglo no se pierda en la siguiente versión.

### Enlaces internos, notas y externos

Un **enlace** es una instrucción de salto. Los hay internos, a otro punto del libro, y externos, a una dirección web. Se revisan de forma distinta.

Las notas son el caso más delicado. Deben probarse en **dos sentidos**: del número en el texto a la nota, y de la nota de vuelta al mismo punto del texto. Los fallos típicos son el salto a la nota vecina, el regreso al principio del capítulo en lugar de al punto de lectura, o el número que no responde al toque porque es muy pequeño.

No basta con probar la primera y la última. Cuando hay una inserción o una eliminación a mitad del libro, el desfase comienza a partir de ese punto. Si hay 34 notas, se prueban las 34 en ambos sentidos: son unos minutos. Lo que sí puede muestrearse es la comprobación en segundos y terceros lectores: una vez verificado el destino, en los demás buscas sobre todo comportamiento.

**Ejemplo.** En el libro de Lucía, las notas 1 a 19 funcionan. La 20 abre el texto de la 21. Desde ahí, todas van una adelante. No lo anota como catorce errores separados, sino como uno con alcance: «desde la nota 20, el enlace apunta a la siguiente; probable nota eliminada o identificadores renumerados». Así quien arregla busca la causa.

Para los enlaces **externos**, comprueba que la dirección escrita y el destino coinciden, que la página responde y que es la que se quería citar. Una dirección puede cambiar o ser ocupada por otro sitio. Apunta la fecha de comprobación. Si la dirección es larga, el libro suele ganar mostrando un texto descriptivo en lugar de la cadena completa.

**Límite.** Un enlace correcto hoy puede fallar mañana. La revisión certifica un momento, y el informe debe decirlo.

### Imágenes y texto alternativo

El **texto alternativo** es la descripción breve que un lector de pantalla pronuncia, o que aparece si la imagen no carga. Su función es transmitir lo que la imagen aporta en ese lugar, no describirla píxel por píxel.

La regla práctica se pregunta: si la imagen desapareciera, ¿qué tendría que leer la persona para no perder información? Para una fotografía del pliego de *Cuadernos*, «foto» no dice nada; «Mujer remendando una red en la orilla, con el puente al fondo» aporta. Para un mapa, importa lo que muestra en el contexto: los tres pueblos y su posición relativa. Si la imagen es puramente decorativa, se marca para que se omita, en vez de describirla.

El texto alternativo no sustituye al pie de foto. El pie lo leen todos; el alternativo sustituye la imagen. Repetir lo mismo en ambos obliga a escuchar dos veces.

No inventes lo que no sabes. Si no puedes identificar a una persona, describe lo visible y consulta; atribuir un nombre por intuición es un riesgo grave, como verás en la clase sobre errores con consecuencias legales y de integridad.

Revisa además el tamaño y la legibilidad. ¿Se puede ampliar? ¿Hay texto dentro de la imagen que se vuelve ilegible en un teléfono? ¿Un dibujo con trazo negro y fondo transparente desaparece en modo oscuro? Esto último ocurre cuando la imagen no tiene fondo propio y el lector pone fondo negro.

### Tablas, listas y elementos especiales

Las **tablas** sufren en pantallas estrechas. Una tabla de cinco columnas puede cortarse, apretarse hasta lo ilegible o salirse. Comprueba que sigue entendiéndose y que las filas de encabezado están marcadas como tales, para que un lector de pantalla sepa a qué columna pertenece cada dato. A veces la mejor corrección es editorial: partir la tabla, cambiar su orientación o convertir en texto lo que era una tabla de dos columnas. Una captura de la tabla como imagen parece resolver el aspecto y quita el texto a quien lo necesita.

Las **listas** deben ser listas de verdad y no líneas con guiones escritos a mano. Los **versos**, diálogos teatrales y citas largas deben conservar su distinción sin depender de espacios. Las **letras capitulares** y los adornos pueden partir una palabra para el lector de pantalla: compruébalo escuchando el arranque del capítulo.

### Estilos que se rompen

La aplicación y la persona que lee pueden cambiar el tipo, el tamaño y los colores. Los estilos que imponen valores fijos chocan con eso. Las señales son claras: texto que no crece al agrandar la letra, color de texto oscuro que se vuelve invisible en fondo negro, márgenes enormes que dejan una columna mínima en el teléfono, interlineado que se solapa al agrandar.

Prueba tres ajustes en cada lector: letra al máximo, modo oscuro y pantalla en posición horizontal o ventana estrecha. No hace falta probar todas las combinaciones; hacen falta las extremas, porque ahí fallan primero.

### Saltos de página

En papel el salto se ve. En el EPUB hay **saltos deliberados**, como el inicio de un capítulo, y saltos que decide la pantalla. Lo que se revisa es que los deliberados estén y los accidentales no: que cada capítulo arranque en pantalla nueva si así se decidió; que no haya pantallas en blanco por saltos duplicados; que un título no quede solo al final de una pantalla por falta de una regla que lo mantenga con su texto. Este último se mitiga con estilos, pero no todas las aplicaciones los respetan, así que se anota con el entorno en que ocurre.

Si la editorial incluye una lista de páginas de la edición impresa para citar, verifica que los números correspondan. Es un dato útil para estudiantes y para quien necesita citar, y se rompe fácilmente si se generó antes de cambios finales.

### Probar en varios lectores

No existe un lector universal. Las aplicaciones y los aparatos interpretan estilos, notas y modos de forma distinta. Lo sensato es definir una **matriz de prueba** pequeña y realista: una aplicación de escritorio, un teléfono, un lector de tinta electrónica si está disponible, y una prueba con lector de pantalla. La elección depende de dónde se venderá el libro y de lo que puedas conseguir; dilo en el informe.

En cada entorno registra aplicación, versión si es visible, aparato y ajustes. Sin eso, «la tabla se ve mal» no se puede reproducir. Con eso, «en el teléfono, con letra máxima, la tercera columna de la tabla de fechas queda fuera de la pantalla» ya es accionable.

Ten presente que las plataformas de venta pueden convertir el archivo a sus propios formatos. Cuando el libro vaya a una tienda concreta, usa su herramienta de previsualización si la ofrece. Las reglas de cada plataforma cambian: verificar vigencia.

![Secuencia de seis pasos: validar el archivo, revisar la navegación, los enlaces, las imágenes, los lectores y entregar el informe](../../../assets/diagramas/clases/19-29-1.svg)

La figura pone el orden: la validación primero porque puede mover todo lo demás, y el informe al final porque reúne lo observado. No es una ley: si el archivo llega con una nota rota evidente, puedes reportarla antes; pero no des la revisión por terminada hasta completar el recorrido.

### Lo que también se corrige: el texto

El EPUB nace casi siempre de la misma fuente que el papel, pero la conversión introduce fallos propios: palabras que conservan guiones de partición de la maqueta impresa, ligaduras convertidas en signos extraños, comillas cambiadas, números de folio o cabeceras metidos en mitad del texto, cursivas perdidas y mayúsculas versales que aparecen como minúsculas.

Busca el guion de partición: palabras como «escri-bir» en medio de una línea. Busca cadenas del tipo «palabra número palabra», que delatan folios incrustados. Compara las cursivas en unas cuantas páginas contra el original. Una cursiva perdida en el título de una obra cambia su función.

![Cuatro cuadrantes que separan fallos del contenido, de la estructura, de los estilos y del dispositivo o lector](../../../assets/diagramas/clases/19-29-3.svg)

La matriz sirve para decidir a quién va cada fallo. Un problema de contenido vuelve al original; uno de estructura, a los estilos del manuscrito o a la conversión; uno de estilos, a la hoja CSS; uno del lector, a una decisión sobre si adaptarse o aceptar la limitación. No siempre se separan limpiamente: un título perdido en una aplicación puede ser estructura mal marcada que otras toleran. Ante la duda, compara en dos entornos antes de culpar al aparato.

### Cubierta, metadatos internos e idioma

Un EPUB lleva información sobre sí mismo dentro del archivo: título, autor, idioma, identificador y la imagen que actúa como cubierta. Quien lee la ve en su biblioteca antes de abrir el libro, así que un error aquí es muy visible y casi nadie lo busca, porque no forma parte de las páginas.

Añade el libro a una biblioteca de lectura y mira cómo aparece. ¿El título está completo y con sus tildes? ¿El nombre de la autora está escrito igual que en la portada interior? ¿Aparece la cubierta o un rectángulo gris? ¿Hay restos de la plantilla, como «Documento1» o el nombre de quien exportó el archivo? Este último caso expone además un dato de una persona que no pidió figurar.

El **idioma declarado** tiene un efecto que no se ve y sí se oye. La función de lectura en voz elige la pronunciación según ese dato. Si un libro en español está marcado como inglés, sonará casi incomprensible. También influye en la partición automática de palabras y en los diccionarios que ofrece la aplicación. Si el texto incluye pasajes largos en otra lengua, conviene que estén marcados como tales; una palabra suelta extranjera normalmente no lo necesita.

No confundas estos datos con la ficha comercial que se envía a las tiendas, que puede rellenarse aparte. Ambos deben coincidir. Compáralos y señala cualquier diferencia: quien compra no entiende por qué el título de la tienda no es el del libro que descargó.

**Ejemplo.** Lucía importa `ribera.epub` y ve que la autora figura como «admin». No es una errata del texto ni aparece en ninguna página; lo anota como hallazgo importante, porque es lo primero que verá cada lector.

### Comparar dos versiones sin releerlo todo

Cuando llega un archivo corregido, necesitas saber dos cosas: si lo pedido está y si cambió algo que nadie pidió. Como un EPUB es un conjunto de documentos, la segunda pregunta se puede atacar comparando su texto.

La forma sencilla es copiar el contenido de cada capítulo de las dos versiones en un comparador de documentos, o pedir al productor el registro de cambios. La forma más cómoda, si alguien del equipo tiene conocimientos técnicos, es descomprimir ambos archivos y comparar carpeta contra carpeta. No hace falta que lo hagas tú; sí que lo pidas cuando el libro sea largo o los arreglos hayan sido muchos.

El resultado de una comparación hay que leerlo con criterio. Una conversión nueva puede cambiar miles de marcas internas sin que varíe una sola palabra. Lo que te interesa son las diferencias de texto, de enlaces y de estructura. Y una comparación sin diferencias donde esperabas un cambio es una mala noticia: la corrección no se aplicó.

Aun con comparador, repite a mano la prueba de comportamiento en la zona tocada. Que el texto sea el correcto no garantiza que el enlace responda, ni que la tabla rehecha se vea en el teléfono. La comparación mira el archivo; la prueba mira la experiencia.

### El informe: hacer reproducible cada hallazgo

Un hallazgo útil tiene seis campos: número, ubicación, descripción de lo observado, entorno, gravedad y propuesta. La ubicación en un EPUB no es un número de página; es el capítulo, el apartado y las primeras palabras de la frase o el número de nota.

La gravedad puede tener tres niveles. **Bloqueante**: impide leer o navegar, como un capítulo inaccesible. **Importante**: daña la comprensión o el acceso, como notas desplazadas o imágenes sin alternativa. **Menor**: estético y local. No multipliques categorías; la utilidad está en que quien arregla sepa por dónde empezar.

Después de los arreglos, se hace una **segunda pasada** sobre el archivo nuevo: se verifica cada punto, se vuelve a validar y se prueban los enlaces de la zona tocada. Los arreglos en la numeración de notas pueden romper las que funcionaban.

## Ejemplo guiado

El caso es ficticio. Lucía recibe `ribera.epub` y escribe la cabecera del informe: archivo, tamaño, fecha de recepción y tres entornos: una aplicación de escritorio, su teléfono y un lector de tinta electrónica prestado, más la función de lectura en voz del teléfono.

**Paso 1. Validación.** Pide el informe de EPUBCheck; el maquetador envía uno con dos errores: un identificador duplicado en el capítulo 6 y una imagen declarada con un nombre distinto del real. Lucía los anota y pide el archivo corregido antes de seguir. Con `ribera-v2.epub`, sin errores, empieza.

**Paso 2. Navegación.** El índice tiene doce entradas, pero falta «Nota sobre las fotografías». El capítulo 3 aparece como «Capitulo 3», sin tilde. En el recorrido lineal, los créditos aparecen entre los capítulos 11 y 12.

**Paso 3. Notas.** Prueba las 34 en ambos sentidos en la aplicación de escritorio. Desde la 20, cada llamada abre la nota siguiente, y la 34 no tiene destino. En el teléfono comprueba cinco: confirma el comportamiento.

**Paso 4. Imágenes.** Seis de las ocho fotografías no tienen texto alternativo. Una tiene como alternativa el nombre del archivo. El mapa dibujado desaparece en modo oscuro.

**Paso 5. Tabla.** En el teléfono con letra máxima, la tabla de fechas pierde la columna de la derecha.

**Paso 6. Texto.** Encuentra «ribe-ra» dos veces y una cursiva perdida en el título de una revista.

Su informe queda así, resumido.

| N.º | Ubicación | Observado | Entorno | Gravedad |
| --- | --- | --- | --- | --- |
| 1 | Índice | Falta «Nota sobre las fotografías» | Todos | Importante |
| 2 | Orden de lectura | Créditos entre caps. 11 y 12 | Todos | Importante |
| 3 | Notas 20 a 34 | Enlace desplazado una posición | Escritorio y teléfono | Importante |
| 4 | Fotografías | Seis sin alternativa, una con nombre de archivo | Lectura en voz | Importante |
| 5 | Mapa, cap. 4 | Invisible en modo oscuro | Teléfono | Menor a importante |
| 6 | Tabla de fechas | Columna fuera de pantalla | Teléfono, letra máxima | Importante |
| 7 | Cap. 2 y 9 | «ribe-ra» con guion de partición | Todos | Menor |

Para el hallazgo 4, Lucía propone textos, pero deja uno en blanco: en la fotografía de la página donde aparecen dos hombres en una barca no puede saber quiénes son. Escribe «pendiente de confirmar identidad; alternativa provisional: dos hombres en una barca en el río».

Termina con un apartado de lo no probado: no se comprobó la conversión de ninguna tienda, ni un lector de pantalla de escritorio. Esa frase protege al encargo y a ella.

Hay una decisión que Lucía no toma sola. La tabla de fechas puede arreglarse de dos maneras: dejarla en dos columnas, fusionando «lugar» y «hecho», o convertirla en una lista cronológica. La primera conserva el aspecto del impreso; la segunda se lee bien en cualquier pantalla y con lector de pantalla. Las describe, dice qué se gana y qué se pierde con cada una y deja la elección a la editora. Escribe además que, si se cambia la forma, habrá que comprobar que ninguna nota apuntaba a una celda concreta.

**Antes y después.** El correo pedía «mirad que funcione». El informe dice qué significa funcionar, dónde falla, en qué entorno y qué queda sin probar. Cuando llega `v3`, comprueba las siete filas, revalida y vuelve a probar las 34 notas: la numeración es correcta, pero la 12 ahora regresa al inicio del capítulo. Nueva fila, nueva pasada.

## Práctica

**Materiales.** Un documento propio de unas diez páginas con tres apartados, seis notas, dos imágenes, una tabla y un enlace externo. Un programa que exporte a EPUB (varios procesadores de texto y programas gratuitos lo permiten). Al menos dos aplicaciones de lectura o un aparato más. El validador EPUBCheck si puedes instalarlo; si no, deja constancia.

**Tiempo.** Unas dos horas y media.

**Paso 1 (30 minutos).** Prepara el documento con estilos de título reales y exporta a `practica.epub`. Introduce a propósito tres fallos: una nota cambiada, un título hecho con negrita y una imagen sin alternativa.

**Paso 2 (15 minutos).** Valida, o explica por qué no pudiste.

**Paso 3 (30 minutos).** Revisa navegación y orden de lectura; prueba todas las notas en ambos sentidos.

**Paso 4 (30 minutos).** Prueba letra máxima, modo oscuro y pantalla estrecha; revisa imágenes y tabla.

**Paso 5 (20 minutos).** Escucha dos páginas con la función de lectura en voz del sistema, mirando para otro lado. Anota qué no se entiende.

**Paso 6 (25 minutos).** Redacta `informe-epub.md` con los seis campos y el apartado de no probado.

**Cómo saber si lo hiciste bien.** Compara tu informe con los tres fallos que sembraste. Si encontraste los tres, mira cuántos hallazgos añadiste que no habías previsto: la conversión casi siempre introduce alguno. Si no encontraste alguno, no lo corrijas sin más; escribe qué pasada debería haberlo detectado y por qué no lo hizo. Esa nota te sirve más que el acierto, porque convierte un descuido en un paso nuevo de tu lista.

Pide después a otra persona que reproduzca dos hallazgos leyendo solo tu informe. Si tiene que preguntarte en qué pantalla ocurrió o dónde está la nota, completa los campos.

**Entregables.** `practica.epub`, `informe-epub.md` y `entornos.md` con aplicaciones, versiones y ajustes.

## Ejercicios

**1. Dónde nace.** Clasifica cinco fallos según la matriz: errata, título perdido, letra que no crece, nota que salta mal, tabla apretada solo en un aparato.
*Criterio de aceptación:* cada uno tiene origen y destinatario del arreglo.
*Pista:* prueba mentalmente en un segundo lector antes de culpar al aparato.

**2. Texto alternativo.** Escribe la alternativa para una fotografía propia en dos contextos: una crónica y un catálogo de ropa.
*Criterio de aceptación:* las dos versiones destacan cosas distintas y ninguna empieza por «imagen de».
*Solución comentada:* la crónica subraya la acción y el lugar; el catálogo, la prenda y sus rasgos. La función en la página decide.

**3. Ida y vuelta.** Diseña una tabla de prueba para quince notas.
*Criterio de aceptación:* registra llamada, destino, retorno y observaciones.
*Pista:* el retorno es una columna aparte, no la misma que la ida.

**4. Informe reproducible.** Convierte «el índice está raro» en tres hallazgos posibles.
*Criterio de aceptación:* cada uno permite comprobarlo sin preguntar.
*Pista:* añade ubicación, entorno y resultado esperado.

**5. Tabla en pantalla pequeña.** Propón dos soluciones para una tabla de seis columnas y di qué se pierde en cada una.
*Criterio de aceptación:* ninguna solución es «hacer una captura» sin comentar el acceso.
*Pista:* transponer filas y columnas es una opción.

**6. Plan de pruebas.** Elige entornos para un libro que se venderá en una tienda concreta y justifica la selección en cinco líneas.
*Criterio de aceptación:* incluye lo que no probarás y por qué.
*Pista:* verifica los requisitos vigentes de la tienda.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| El índice no salta a capítulos | Títulos sin estilo en el origen | Aplicar estilos de título y volver a exportar |
| Notas desplazadas desde un punto | Eliminación o renumeración de identificadores | Probar todas y revisar la numeración en origen |
| Texto invisible en modo oscuro | Color o fondo forzado en estilos | Quitar valores fijos y probar de nuevo |
| Palabras con guiones sueltos | Partición de la maqueta copiada al digital | Partir de una fuente sin cortes manuales |
| Imágenes sin sentido al oírlas | Alternativas vacías, genéricas o con nombre de archivo | Escribir según la función de la imagen |
| Fallo que no se puede reproducir | No se anotó aplicación ni ajustes | Registrar entorno en cada hallazgo |

El error más grave es dar por bueno un libro porque se abre. Abrirse demuestra muy poco. El segundo es arreglar en el archivo final a mano y olvidar la fuente: en la siguiente exportación el fallo regresa. Cuando se corrija, pregunta dónde se corrigió.

## Autoevaluación

**1.** ¿Por qué no se corrigen a mano los cortes de línea en un EPUB fluido?

<details><summary>Respuesta</summary>

Porque dependen de la pantalla y de los ajustes de quien lee. Un salto forzado que arregla una pantalla estropea otra.

</details>

**2.** ¿Qué no detecta un validador?

<details><summary>Respuesta</summary>

Entre otras cosas, que un enlace lleve a un destino existente pero equivocado, o que un texto alternativo no describa lo que aporta la imagen.

</details>

**3.** ¿Qué significa probar una nota en dos sentidos?

<details><summary>Respuesta</summary>

Ir de la llamada a la nota y volver desde la nota al mismo punto del texto del que se partió.

</details>

**4.** ¿Cuándo se deja vacío el texto alternativo?

<details><summary>Respuesta</summary>

Cuando la imagen es decorativa y no aporta información; se marca para que los lectores de pantalla la omitan.

</details>

**5.** ¿Por qué una tabla convertida en imagen es un problema?

<details><summary>Respuesta</summary>

Porque se pierde el texto: no se puede ampliar con claridad, buscar ni escuchar, y quien usa lector de pantalla se queda sin los datos.

</details>

**6.** ¿Qué campos hacen reproducible un hallazgo?

<details><summary>Respuesta</summary>

Ubicación precisa, lo observado, el entorno de prueba con ajustes, la gravedad y una propuesta.

</details>

**7.** El arreglo de una nota se ha entregado. ¿Qué haces?

<details><summary>Respuesta</summary>

Verificarlo, revalidar el archivo y volver a probar las notas de la zona o todas, porque la renumeración puede afectar a las demás.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| EPUB | EPUB | Formato de libro digital basado en tecnologías web y mantenido por el W3C |
| Texto fluido | reflowable layout | Contenido que se reorganiza según la pantalla y los ajustes |
| Diseño fijo | fixed layout | Presentación que conserva la posición de los elementos en la página |
| Documento de navegación | navigation document | Archivo del EPUB con el índice que usa la aplicación |
| Orden de lectura | reading order | Secuencia en que se presentan los documentos del libro |
| Texto alternativo | alternative text | Descripción que sustituye a una imagen para quien no la ve |
| Validador | validator | Programa que comprueba que un archivo cumple las reglas de un formato |
| Identificador | ID | Nombre único de un punto del documento al que apunta un enlace |
| Lector de pantalla | screen reader | Programa que lee en voz o en braille el contenido de la pantalla |

## Evidencia y criterio de aceptación

Entregas `informe-epub.md` sobre un EPUB propio o facilitado, con enlaces, índice y renderizado comprobados en al menos dos entornos.

Lista de verificación:

- El archivo y la versión quedan identificados.
- Consta la validación o la razón por la que no se hizo.
- Se recorre el índice y el orden de lectura.
- Cada nota se prueba en ambos sentidos.
- Cada imagen informativa tiene alternativa o consulta pendiente.
- Hay pruebas con letra grande y modo oscuro.
- Cada hallazgo tiene entorno, gravedad y propuesta.
- Figura lo que no se probó.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Se abre y se hojea; no hay entornos ni se prueban enlaces |
| Suficiente | Navegación, enlaces e imágenes revisados con entorno anotado |
| Sólido | Atribuye origen, propone soluciones en la fuente y verifica tras arreglos |

## Límites

La clase no enseña a construir EPUB ni a escribir CSS; eso corresponde a las clases sobre archivos digitales y sobre publicación digital y accesibilidad. Tampoco certifica cumplimiento de normas de accesibilidad: una revisión de corrección detecta fallos evidentes, pero una evaluación de conformidad requiere criterios específicos, como los de las pautas WCAG y las normas de accesibilidad de EPUB, y conocimientos especializados. Algunas jurisdicciones imponen obligaciones de accesibilidad a productos digitales: depende de la ley aplicable y no es asesoría legal.

Los comportamientos de aplicaciones y tiendas cambian con las versiones; verifica vigencia. Si usas una herramienta de IA para proponer textos alternativos, revísalos todos contra la imagen, porque puede describir cosas que no están o atribuir identidades, y declara su uso. No subas archivos inéditos a servicios externos sin autorización. Respecto de los derechos, un fallo de crédito en una imagen se consulta, no se completa por suposición.

### Preguntas frecuentes

**¿Basta con probar en el ordenador?** No si el libro se leerá en teléfonos o aparatos de tinta. Prueba lo que puedas y dilo.

**¿Quién arregla los fallos de estructura?** Normalmente quien produce el archivo, idealmente desde el manuscrito con estilos.

**¿Hay que leer entero el ebook?** Depende del encargo. Si el texto ya fue corregido, lo mínimo es la estructura, los enlaces y las zonas vulnerables a la conversión, y decirlo.

## Fuentes

- W3C, especificación EPUB 3. Qué respalda: estructura del formato, documento de navegación y orden de lectura. (oficial; verificada: https://www.w3.org/TR/epub-33/; consultada el 2026-12-25)
- W3C, EPUB Accessibility. Qué respalda: criterios de accesibilidad para publicaciones EPUB. (oficial; verificada: https://www.w3.org/TR/epub-a11y-11/; consultada el 2026-12-25)
- W3C, Web Content Accessibility Guidelines (WCAG). Qué respalda: principios de texto alternativo, contraste y estructura. (oficial; verificada: https://www.w3.org/TR/WCAG22/; consultada el 2026-12-25)
- W3C, EPUBCheck. Qué respalda: validación de conformidad de archivos EPUB. (oficial; verificada: https://www.w3.org/publishing/epubcheck/; consultada el 2026-12-25)
- José Martínez de Sousa, *Manual de edición y autoedición*. Qué respalda: contexto del trabajo de corrección y producción. (ficha confirmada: https://www.goodreads.com/book/show/2998903; consultada el 2026-12-25; contenido no consultado)

## Conexiones y siguiente paso

Esta clase continúa «Corrección de pruebas de imprenta» y usa «Cotejo y lectura de confrontación» y «Corrección de tablas, listas y elementos gráficos». Se amplía en «Archivos digitales: EPUB y PDF» y en las clases sobre publicación digital y accesibilidad.

El siguiente paso es «Corrección asistida por herramientas». Has visto que un validador encuentra ciertos fallos y deja pasar otros. Lo mismo ocurre con los correctores automáticos del texto: conviene saber qué detectan, qué se les escapa y cómo combinar su trabajo con el tuyo sin entregarles el criterio.

---

<div align="center">

**[← Clase 19.28](../../19/28/README.md) · [📘 Bloque 19](../../../partes/19-correccion-y-edicion-profesional.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 19.30 →](../../19/30/README.md)**

[⏮ Bloque 18](../../../partes/18-oratoria-y-entrevista.md) · [Bloque 20 ⏭](../../../partes/20-construccion-integral-de-un-libro.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
