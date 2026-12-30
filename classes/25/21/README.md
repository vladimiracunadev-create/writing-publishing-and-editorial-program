<div align="center">

# 📗 Clase 25.21 — Calibre

**Bloque 25 · Software y producción editorial · clase 21 de 29**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 25.20](../../25/20/README.md) · [📘 Bloque 25](../../../partes/25-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 25.22 →](../../25/22/README.md)**

[⏮ Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [Bloque 26 ⏭](../../../partes/26-tipografia-diseno-y-produccion-fisica.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Jefe/a de proyectos editoriales](../../../roles/jefe-proyectos-editoriales.md) · [Diseñador/a editorial y maquetador/a](../../../roles/disenador-editorial-maquetador.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Director/a de audiolibro y productor/a de audio](../../../roles/director-produccion-audio.md)

## Antes de empezar

Ya sabes qué hay dentro de un EPUB: en la clase sobre Sigil abriste el paquete, viste el manifiesto, el orden de lectura, las hojas de estilo y la tabla de contenido. En la clase sobre Pandoc y conversión de formatos comprobaste que transformar un documento no es copiarlo, porque cada formato guarda las cosas a su manera. Y en la clase sobre Kindle Create viste una herramienta pensada para un solo ecosistema. Calibre reúne varias de esas capacidades en un programa libre y gratuito que sirve para muchos formatos y para organizar colecciones enteras.

El caso conductor es el de Ramiro Quiroga, personaje inventado, que coordina las publicaciones de un taller de escritura de barrio. En cinco años han producido catorce antologías. De algunas conserva el EPUB; de otras, solo un documento de texto; de dos, solo un PDF. Los archivos tienen nombres como «antologia final.epub» y «antologia final2 ahora si.epub». Una socia le ha pedido la antología del segundo año para leerla en su lector de tinta electrónica, que no abre bien el archivo que él tiene. Ramiro quiere resolver dos cosas: saber qué tiene y entregar a la socia una versión legible sin estropear los originales.

Vas a producir un archivo llamado `registro-conversion.md` en el que anotarás los metadatos que editaste, los ajustes de una conversión, la comparación entre el antes y el después y los problemas encontrados. Acompáñalo con los dos archivos, el de origen y el convertido.

Las funciones, los nombres de los menús y las opciones de Calibre cambian entre versiones. Aquí aprendes la lógica; los detalles se comprueban en la documentación oficial de la versión que instales, y conviene anotar cuál es.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar la diferencia entre administrar, convertir y editar un libro, y prever qué operación altera el contenido.
2. Organizar una pequeña colección con metadatos coherentes y buscables.
3. Describir las etapas de una conversión y localizar en cuál se originó un defecto.
4. Convertir un EPUB a otro formato con ajustes justificados y registrados.
5. Comparar origen y destino con una lista de comprobación y clasificar las diferencias.
6. Decidir cuándo una conversión automática basta y cuándo hay que volver a la fuente.
7. Reconocer los límites legales y técnicos: protección anticopia, derechos y fidelidad.

## Por qué importa

Un libro digital vive más tiempo que la herramienta que lo creó. Dentro de cuatro años alguien pedirá una copia, un aparato nuevo exigirá otro formato o habrá que demostrar cuál fue la versión publicada. Si no sabes qué tienes ni puedes convertirlo con criterio, acabas rehaciendo el trabajo o entregando archivos rotos.

Además, la conversión automática tiene una cualidad peligrosa: casi siempre produce algo. No se detiene para avisarte de que una tabla se deshizo, de que las notas ya no vuelven al texto o de que el poema perdió sus sangrías. El archivo abre, la portada aparece y parece que todo salió bien.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Biblioteca | Una base de datos registra cada libro y sus formatos | Encuentras la versión correcta sin abrir diez archivos |
| Metadatos | Campos descriptivos dentro y fuera del archivo | Lectores y catálogos muestran título, autoría y orden |
| Conversión | El libro se descompone y se reconstruye | Puede perder estructura sin dar ningún error |
| Vista previa | Un visor interpreta el resultado | Detecta defectos, pero no sustituye al aparato real |
| Protección anticopia | Cifrado que restringe el uso | Marca un límite que no debes saltarte |

## La idea, paso a paso

### Qué es Calibre y qué no es

Calibre es un programa de código abierto para escritorio, creado y mantenido por Kovid Goyal con colaboraciones de una comunidad. Se le describe como un gestor de libros electrónicos porque su centro es una biblioteca: añades archivos, los describes, los buscas, los envías a un aparato. Alrededor de ese centro lleva un conversor de formatos, un visor, un editor para el interior de libros y varias utilidades de línea de comandos.

Lo que no es: una herramienta de maquetación de imprenta, un procesador de textos ni un sistema de gestión editorial para un equipo. Puede producir un PDF, pero no te da el control de página que exige un interior impreso. Puede guardar muchos libros, pero no está pensado para que seis personas los modifiquen a la vez con permisos distintos.

Entender esto evita dos decepciones. Quien lo usa como maquetador obtiene páginas pobres. Quien lo usa como fuente única de una editorial descubre que varias personas escribiendo sobre la misma biblioteca pueden dañarla. Úsalo para lo que hace bien: catalogar, convertir para lectura, inspeccionar y reparar.

![Comparación entre administrar una biblioteca, convertir formatos y editar el interior de un libro, con lo que cambia cada operación](../../../assets/diagramas/clases/25-21-2.svg)

La figura separa tres operaciones que se confunden porque ocurren en la misma ventana. Administrar no toca el texto del libro, aunque sí puede cambiar datos que lo describen. Convertir genera un libro nuevo a partir del anterior. Editar modifica exactamente los archivos que tú abras. La conclusión práctica es que, antes de pulsar un botón, debes saber en cuál de las tres columnas estás. La figura deja de valer en los bordes: actualizar metadatos puede reescribir parte del archivo, y una conversión de un formato a ese mismo formato es, en realidad, una reconstrucción completa.

### La biblioteca: dónde viven tus archivos

Cuando añades un libro, Calibre no se limita a recordar dónde estaba. Copia el archivo a una carpeta propia, la biblioteca, ordenada por autor y por título, y apunta sus datos en una base de datos. Junto a cada libro guarda además un pequeño archivo con los metadatos y, si la hay, la portada.

De ese mecanismo salen varias consecuencias. La primera es que tu original sigue donde estaba: lo que Calibre maneja es una copia. La segunda es que, si borras o renombras cosas dentro de la carpeta de la biblioteca con el explorador de archivos, la base de datos deja de coincidir con el disco. Se modifica desde el programa. La tercera es que la biblioteca entera es una carpeta que puedes copiar, y por eso debe entrar en tus copias de seguridad. La cuarta es que no conviene dejarla en una unidad de red o en una carpeta sincronizada mientras el programa está abierto, porque la sincronización puede copiar la base de datos a medio escribir.

Un libro de la biblioteca puede tener varios formatos a la vez. La antología del segundo año puede figurar una sola vez y contener el documento de texto, el EPUB y una versión para lector. Esto es útil y engañoso. Útil, porque agrupa lo que es una misma obra. Engañoso, porque nada garantiza que esos tres archivos tengan el mismo texto. Si corregiste una errata solo en el EPUB, el registro los presenta como hermanos cuando ya no lo son.

La decisión sensata es declarar cuál es la versión de referencia. Ramiro puede añadir un campo propio, que el programa permite crear, con valores como «fuente», «publicado» o «borrador». También puede usar etiquetas. Lo importante es que la respuesta a «¿cuál es el bueno?» esté escrita y no dependa de su memoria.

### Metadatos: describir para encontrar

Los **metadatos** son los datos que describen el libro: título, autoría, lengua, editorial, fecha, identificadores, serie, número dentro de la serie, etiquetas, descripción y portada. Calibre los maneja en dos lugares: en su base de datos y, para ciertos formatos, dentro del propio archivo.

Esta distinción es la causa de la mitad de las sorpresas. Corriges el apellido de una autora en la biblioteca, envías el EPUB por correo y el nombre sigue mal, porque enviaste el archivo tal como estaba, sin escribirle los datos nuevos. Para que viajen, hay que guardarlos en el archivo, ya sea exportando desde el programa, convirtiendo o usando la función que incrusta metadatos. Después, abre el archivo fuera de Calibre y comprueba.

Hay convenciones que merecen decisión previa. El nombre para mostrar y el nombre para ordenar son campos distintos: «Ana María de la Fuente» se muestra así y puede ordenarse por «Fuente» o por «De la Fuente», según la norma que adoptes. En una colección de taller, además, muchas obras tienen varios autores: decide si figuran todos, si figura quien coordina o si usas «Varios autores» y detallas en la descripción. Cualquiera puede ser correcto; mezclar criterios, no.

El identificador merece cuidado. Un ISBN identifica una edición en un formato concreto. No copies el ISBN del libro impreso en el EPUB, ni inventes uno para que el campo no quede vacío. Si la antología no tiene ISBN, el campo queda vacío y no pasa nada.

Calibre puede buscar metadatos en fuentes de internet. Es cómodo para una biblioteca de lectura y arriesgado para tus propias publicaciones: puede traer la portada de otra obra con título parecido o una descripción ajena. En libros tuyos, la fuente de verdad eres tú.

### Los formatos y lo que cada uno promete

Antes de convertir, conviene saber qué estás pidiendo. Un **formato reajustable** permite que el texto se acomode a la pantalla y al tamaño de letra elegido por quien lee; EPUB es el ejemplo más extendido, y los formatos propios de Kindle siguen la misma idea. Un **formato de página fija** conserva la posición de cada elemento; el PDF es el caso habitual.

Convertir entre reajustables suele dar resultados aceptables, porque ambos describen estructura y estilo. Convertir de reajustable a página fija obliga al programa a decidir dónde cortar páginas, y lo decide de manera mecánica. Convertir de página fija a reajustable es lo más difícil de todo: el PDF no sabe qué es un párrafo, solo sabe dónde está cada trazo de texto. El programa tiene que adivinar qué líneas forman una frase, si un número al pie es un folio o una nota y si un guion al final de línea parte una palabra o pertenece a ella.

Por eso las dos antologías que Ramiro solo conserva en PDF son un problema de otra categoría. Puede intentar la conversión para ver qué sale, pero lo razonable es tratar el resultado como materia prima que habrá que corregir línea por línea, no como un libro terminado. Antes de eso, merece la pena preguntar a los autores si alguien guarda el documento original.

### Cómo funciona una conversión

![Secuencia de cinco etapas de una conversión: lectura del archivo de entrada, representación intermedia, transformaciones, escritura del formato de salida y revisión](../../../assets/diagramas/clases/25-21-1.svg)

La figura muestra que no hay un traductor directo de cada formato a cada formato. El programa lee la entrada y la lleva a una representación intermedia basada en HTML, hojas de estilo, imágenes y metadatos; sobre ella aplica cambios; y por último escribe el formato pedido. La conclusión es que un defecto puede nacer en la lectura, en las transformaciones o en la escritura, y cada origen se corrige de manera distinta. La figura deja de valer como descripción exacta de todos los casos: algunos formatos de entrada o salida tienen tratamientos particulares, y la documentación oficial los detalla.

Las transformaciones son la parte menos visible. El programa puede recalcular los tamaños de letra para adaptarlos a un perfil de aparato, reescribir los nombres de las clases de estilo, eliminar márgenes, detectar comienzos de capítulo a partir del código y construir una tabla de contenido nueva si no encuentra una o si se lo pides. Por eso, al abrir un EPUB convertido, verás a veces clases con nombres genéricos numerados donde antes había nombres como «epígrafe» o «dedicatoria». El aspecto puede ser el mismo, pero el archivo ya es más difícil de mantener.

Existe una opción de depuración que guarda en una carpeta el estado del libro tras cada etapa. Cuando un defecto es inexplicable, comparar esas carpetas te dice dónde apareció: si ya estaba tras la lectura, el problema es el archivo de origen; si aparece tras la transformación, es un ajuste; si solo está en la salida, es el formato de destino.

### Los ajustes que de verdad cambian el resultado

La ventana de conversión tiene muchas pestañas. No hace falta tocarlas todas; hace falta saber qué pregunta responde cada grupo.

El **perfil de salida** indica para qué tipo de pantalla preparas el archivo. Afecta sobre todo al tamaño de las imágenes y a ciertos cálculos de letra. Elegir un perfil de un aparato pequeño puede reducir la resolución de ilustraciones que luego se verán borrosas en una tableta.

Los ajustes de **apariencia** tratan fuentes, tamaños, interlineado, justificación y espacio entre párrafos. Aquí está la tentación de «mejorar» el libro a golpe de opciones. Cada vez que fuerzas un valor, le quitas a la persona que lee una decisión que su aparato le permite tomar. La regla prudente es no forzar nada que no haya resuelto un problema que hayas visto.

La **detección de estructura** y la **tabla de contenido** usan expresiones que señalan qué elementos del código marcan capítulos. Si tus capítulos son encabezados de verdad, la detección funciona casi sin ayuda. Si son párrafos con letra grande, el programa no tiene de dónde agarrarse, y eso revela un defecto de origen: faltan estilos, como viste en la clase sobre Word y estilos.

El **CSS adicional** permite añadir reglas propias sin editar el archivo de origen. Es el ajuste más limpio cuando quieres corregir algo concreto, porque queda escrito y puedes repetirlo.

La **búsqueda y sustitución** permite cambiar texto durante la conversión con expresiones regulares. Sirve para quitar encabezados de página repetidos al convertir un PDF, pero una expresión demasiado amplia borra frases legítimas sin avisar. Úsala solo después de comprobar en una vista previa qué coincide.

### Convertir desde la línea de comandos

Todo lo que hace la ventana puede pedirse con la utilidad `ebook-convert`, que recibe un archivo de entrada, uno de salida y opciones. La ventaja no es la velocidad, sino que la orden queda escrita y se puede repetir.

```bash
ebook-convert antologia-02.epub antologia-02-lector.azw3 --extra-css ajustes.css
ebook-convert antologia-02.epub revision.epub --debug-pipeline depuracion
ebook-meta antologia-02.epub
```

La primera orden convierte aplicando una hoja adicional. La segunda guarda las etapas intermedias en una carpeta llamada `depuracion`. La tercera muestra los metadatos que lleva el archivo, y es una forma rápida de comprobar qué viajará de verdad. Las opciones disponibles dependen de la versión; consulta la ayuda del propio programa antes de copiar órdenes de cualquier sitio.

### Editar por dentro y pulir

Calibre incluye un editor de libros que abre EPUB y AZW3 y muestra sus archivos internos, parecido en intención a Sigil. Permite corregir una errata, arreglar un estilo o rehacer la tabla de contenido sin reconvertir todo. Tiene además una comprobación de errores propia, útil para detectar enlaces rotos o archivos sin usar.

La diferencia con convertir es decisiva. Si solo quieres corregir un apellido en la página de créditos, convertir es matar moscas a cañonazos: reconstruyes el libro entero para cambiar una palabra. Editas el archivo interno y todo lo demás queda igual.

Hay también una función para «pulir» libros que aplica cambios acotados, como actualizar la portada o los metadatos o reducir las fuentes incrustadas a los caracteres usados, sin una conversión completa. Conviene conocerla, y conviene recordar que reducir una fuente implica modificarla: comprueba que su licencia lo permita.

La comprobación interna del editor no equivale a una validación formal del formato. Para saber si un EPUB cumple la especificación se usa EPUBCheck, que verás en la parte dedicada a la publicación digital. Un archivo puede pasar una revisión y fallar la otra.

### Revisar la salida: comparar, no contemplar

Abrir el resultado y decir «se ve bien» no es revisar. Revisar es comparar contra algo. Pon a un lado el origen y al otro el destino y recorre las mismas paradas en ambos:

Primero, la portada y los metadatos tal como los muestra el visor. Después, la tabla de contenido: pulsa cada entrada y comprueba que llega al comienzo correcto, y que no faltan niveles ni sobran entradas como líneas sueltas convertidas en capítulos. Luego, el primer y el último párrafo de cada capítulo, porque los cortes mal hechos se notan en los extremos. A continuación, los elementos frágiles: tablas, listas anidadas, notas de ida y vuelta, poemas, citas sangradas, versalitas, caracteres de otras lenguas, imágenes y sus textos alternativos. Por último, cambia el tamaño de letra y el fondo a oscuro, para ver si hay colores o medidas forzadas que hagan el texto ilegible.

Clasifica cada diferencia. Es **pérdida** si desaparece información, como una nota o una cursiva con significado. Es **deformación** si la información sigue pero se entiende peor, como un poema sin sus sangrías. Es **variación** si solo cambia el aspecto sin afectar a la lectura, como otra fuente. Las pérdidas bloquean la entrega; las deformaciones se valoran; las variaciones se anotan.

Calibre tiene visor propio. Sirve para una primera pasada, pero es un intérprete entre muchos. El archivo debe probarse donde se va a leer. Si la socia usa un lector concreto, la prueba que cuenta es la de ese aparato.

### Cuánto revisar según lo que está en juego

![Cuatro cuadrantes que cruzan complejidad del libro con destino del archivo para decidir la intensidad de la revisión](../../../assets/diagramas/clases/25-21-3.svg)

La matriz ajusta el esfuerzo a dos variables: lo complicado que es el libro y a quién se lo vas a dar. Una novela convertida para tu propio viaje no necesita el mismo examen que un manual con tablas que venderás. La conclusión que sostiene es que, para publicar un libro complejo, la conversión automática no es el camino: se corrige la fuente y se genera la salida con un flujo controlado. La figura deja de valer en libros sencillos con un riesgo alto en un solo punto, como un recetario donde una cantidad mal convertida tiene consecuencias: ahí ese punto se revisa siempre.

### Protección anticopia y derechos

Muchos libros comprados llevan una **gestión de derechos digitales**, conocida por sus siglas en inglés DRM: un cifrado que limita en qué aparatos o programas se abren. Calibre, tal como se distribuye, no convierte libros protegidos y muestra un aviso. No debes buscar la manera de saltarlo. En muchos países eludir una protección técnica es ilícito aunque hayas comprado el libro; las excepciones y sus condiciones dependen de la ley aplicable, y esto no es asesoría legal.

El mismo criterio vale para lo que no está cifrado. Que un archivo pueda convertirse no te autoriza a redistribuirlo. Ramiro puede convertir la antología de su taller para una socia si el taller tiene derechos para entregarla. Si los autores cedieron sus textos solo para una edición impresa, la versión digital requiere preguntarles. La conversión es una operación técnica; el permiso es otra cosa y se comprueba en el acuerdo.

### Causas frecuentes de una mala conversión

Cuando el resultado sale mal, la causa casi siempre está en una de estas cuatro. La primera es un origen sin estructura: capítulos que no son encabezados, sangrías hechas con espacios, saltos de página hechos con líneas vacías. La segunda es un origen de página fija. La tercera es un ajuste forzado que aplasta estilos intencionados. La cuarta es una limitación del destino o del aparato, que no admite cierta propiedad.

El orden de diagnóstico va de lo barato a lo caro. Convierte sin ningún ajuste y mira si el defecto persiste. Si desaparece, fue una opción tuya. Si persiste, abre el origen y busca el elemento en el código. Si el origen está bien, prueba otro visor. Si solo falla en un aparato, la solución puede ser simplificar el estilo o aceptar la diferencia y documentarla.

### Preservar no es lo mismo que acumular

Una biblioteca llena no es un archivo preservado. Preservar implica saber qué versión es la definitiva, conservarla en un formato que se pueda abrir en el futuro, mantener copias en más de un lugar y guardar la fuente, no solo los derivados. Para un taller, eso significa conservar el documento con estilos o el texto en Markdown, el EPUB publicado y el PDF de imprenta, cada uno con su fecha.

No conviertas en masa toda la colección «por si acaso». Multiplicas archivos sin revisar y, dentro de un año, no sabrás cuáles miraste. Convierte cuando haya una necesidad concreta y registra qué hiciste.

## Ejemplo guiado

Los textos, nombres y archivos de este caso son ficticios.

Ramiro empieza por inventariar. Crea una biblioteca nueva y vacía llamada `taller-antologias` para no mezclar estas obras con sus lecturas personales. Añade los archivos de la segunda antología, titulada «Lo que dejamos en el andén»: un documento de texto y un EPUB con el nombre «antologia final2 ahora si.epub».

El programa crea un registro con datos deducidos del archivo. El título aparece como «antologia final2», la autoría como el nombre de usuario de un ordenador y la lengua vacía. Este es el antes:

> Título: antologia final2 &emsp; Autoría: PC-SALON &emsp; Lengua: sin indicar &emsp; Serie: ninguna

Ramiro corrige los campos con la información de la página de créditos, no con su recuerdo:

> Título: Lo que dejamos en el andén &emsp; Autoría: Taller La Estación (coord.) &emsp; Lengua: español &emsp; Serie: Antologías del taller, número 2

En la descripción anota los ocho autores. Crea un campo propio llamado «estado» y marca el EPUB como «publicado». Antes de seguir, compara el documento con el EPUB en tres puntos al azar y descubre que el documento contiene un cuento que termina con un párrafo que el EPUB no tiene. Pregunta a la autora: fue un añadido posterior a la publicación. Lo anota. Esa comprobación de dos minutos evita que dentro de un año alguien regenere el libro desde un texto que no es el publicado.

Ahora abre el EPUB en el visor y entiende el problema de la socia. El texto aparece en un tamaño diminuto y no responde bien al cambio de letra. Abre el archivo en el editor y encuentra en la hoja de estilo una regla heredada de la exportación:

```css
p { font-size: 9px; line-height: 11px; color: #222; }
```

Las medidas fijas en píxeles impiden que el aparato escale con comodidad y el color oscuro forzado puede volverse invisible sobre fondo negro. Hay dos caminos. Uno es convertir y confiar en que el programa recalcule. Otro es corregir la regla. Ramiro elige corregir en una copia, porque sabe exactamente qué está mal:

```css
p { margin: 0; text-indent: 1.3em; }
```

Quita tamaño, interlínea y color, y deja que el lector decida. Guarda como `antologia-02-v2.epub`, sin tocar el original.

Después convierte esa copia al formato que el aparato de la socia admite, sin ajustes adicionales, y compara. La tabla de contenido tiene nueve entradas, igual que el origen. Las dos notas van y vuelven. Un poema breve del quinto texto ha perdido la sangría alterna de los versos pares. El poema original, inventado para este ejemplo, decía:

> El tren no sabe quién lo espera.
>
> &emsp;Frena igual, con la misma queja.

En la salida ambos versos arrancan en el margen. Es una deformación: se lee, pero el autor quiso el desplazamiento. Ramiro abre el código y ve que la sangría estaba hecha con espacios seguidos, que el programa redujo a uno. La causa está en el origen. Los sustituye por una clase:

```css
.verso-sangrado { margin-left: 2em; text-indent: 0; }
```

Vuelve a convertir, y el poema conserva su forma. En su registro escribe el defecto, la causa, la corrección y la versión del programa. Entrega el archivo a la socia y le pide una sola cosa: que abra el poema de la página señalada y le diga si ve el segundo verso desplazado. Ella confirma que sí.

Fíjate en lo que Ramiro no hizo. No convirtió el original, no usó ajustes que no entendía y no dio por bueno el visor del programa como prueba final.

## Práctica

### Materiales

Un ordenador con Calibre instalado desde su sitio oficial, el texto de prueba del bloque exportado a EPUB, un segundo lector o aplicación de lectura distinta del visor de Calibre y la plantilla de registro que crearás.

### Pasos y tiempos

**1. Preparación (10 minutos).** Anota la versión del programa. Crea una biblioteca nueva solo para la práctica. Copia tu EPUB de prueba a una carpeta `origen` que no modificarás.

**2. Catalogación (15 minutos).** Añade el EPUB. Completa título, autoría, lengua, descripción y etiquetas. Crea un campo propio para el estado de la versión. Anota los valores anteriores y posteriores.

**3. Comprobación de viaje de metadatos (10 minutos).** Exporta el libro a una carpeta y examina el archivo fuera de la biblioteca, con otro lector o con `ebook-meta`. Registra qué campos viajaron.

**4. Conversión base (15 minutos).** Convierte a otro formato reajustable sin cambiar ningún ajuste. Guarda la orden o una captura de las opciones.

**5. Comparación (25 minutos).** Recorre la lista: portada, metadatos, tabla de contenido, extremos de capítulos, tabla, notas, imagen, lista, cita, tamaño de letra y modo oscuro. Clasifica cada diferencia como pérdida, deformación o variación.

**6. Corrección dirigida (20 minutos).** Elige el defecto más grave. Escribe tu hipótesis sobre su causa, corrígelo en una copia o con CSS adicional y vuelve a convertir. Comprueba que no apareció otro.

**7. Cierre (10 minutos).** Completa el registro y decide, con una frase, si ese archivo podría entregarse.

### Entregables

`registro-conversion.md`, `origen.epub`, el archivo convertido y, si la usaste, la hoja `ajustes.css`.

## Ejercicios

**Ejercicio 1. Tres operaciones.** Clasifica como administrar, convertir o editar: añadir una etiqueta, pasar de EPUB a AZW3, corregir una errata en el editor, cambiar el orden de la lista por autor, pasar de EPUB a EPUB. Criterio de aceptación: cada una con su efecto sobre el contenido. Pista: la última no es inocua, porque reconstruye el libro.

**Ejercicio 2. Metadatos que viajan.** Cambia el nombre de autoría de un libro en la biblioteca y averigua si el archivo que enviarías lo lleva. Criterio: describes el paso que lo incorpora y lo verificas fuera de la biblioteca. Pista: mira el archivo, no el catálogo.

**Ejercicio 3. Forzar y observar.** Convierte dos veces el mismo libro, la segunda forzando un tamaño de letra y la justificación. Criterio: describes qué pierde quien lee en la segunda. Solución comentada: se suele ver que las preferencias del aparato dejan de tener efecto o lo tienen a medias; el ajuste que parecía una mejora es una restricción.

**Ejercicio 4. Desde página fija.** Convierte un PDF de dos o tres páginas escrito por ti, con encabezado repetido y folio. Criterio: listas al menos tres defectos y explicas por qué el origen no permite evitarlos. Pista: busca palabras partidas, folios incrustados en el texto y párrafos cortados.

**Ejercicio 5. Localizar la etapa.** Provoca un defecto con un ajuste de estructura y usa la opción de depuración para señalar en qué carpeta aparece por primera vez. Criterio: indicas la etapa y la opción responsable.

**Ejercicio 6. Política de biblioteca.** Redacta en una página las reglas de catalogación para un taller: nombres, series, estado de versión, quién puede modificar y dónde se copia. Criterio: otra persona podría añadir un libro sin preguntarte. Pista: incluye un ejemplo completo.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| El nombre corregido no aparece en el archivo enviado | Los datos se cambiaron solo en la base | Incrustar metadatos o exportar y verificar fuera |
| Libros duplicados o perdidos tras ordenar carpetas | Se movieron archivos dentro de la biblioteca a mano | Modificar desde el programa y restaurar copia si hace falta |
| Texto diminuto o ilegible en modo oscuro | Medidas y colores fijos en la hoja de estilo | Quitar lo forzado y usar unidades relativas |
| Capítulos sin entrada en el índice | El origen no usa encabezados reales | Corregir estilos en la fuente y reconvertir |
| Líneas cortadas tras convertir un PDF | El origen no describe párrafos | Buscar el documento original o corregir a mano |
| El libro se ve bien en el visor y mal en el aparato | Cada intérprete aplica los estilos a su modo | Probar en el destino y simplificar reglas |

El error más caro es perder la cuenta de la versión de referencia. No produce ningún mensaje, se descubre meses después y puede llevar a publicar de nuevo un texto sin las correcciones. El segundo es convertir sobre el único ejemplar: trabaja siempre en copia y conserva el origen intacto.

## Autoevaluación

**1. ¿Qué diferencia hay entre añadir un libro a la biblioteca y abrirlo en el visor?**

<details><summary>Respuesta</summary>

Añadirlo crea una copia dentro de la carpeta de la biblioteca y un registro en la base de datos. Abrirlo en el visor solo lo muestra. La consecuencia es que el original permanece donde estaba y que la copia gestionada puede diferir de él.

</details>

**2. ¿Por qué convertir desde PDF es especialmente problemático?**

<details><summary>Respuesta</summary>

Porque el PDF describe posiciones en una página, no la estructura del texto. El programa debe adivinar párrafos, notas, encabezados y palabras partidas, y cualquier suposición puede fallar.

</details>

**3. Tienes una errata en la página de créditos de un EPUB publicado. ¿Conviertes o editas?**

<details><summary>Respuesta</summary>

Editas el archivo interno correspondiente en una copia. Convertir reconstruiría el libro completo y podría alterar estilos y estructura para resolver un cambio de una palabra.

</details>

**4. Un archivo convertido abre sin errores. ¿Qué queda por demostrar?**

<details><summary>Respuesta</summary>

Que conserva la información y la estructura del origen y que se lee bien en el destino. Hay que comparar índice, notas, tablas, imágenes, estilos con significado y comportamiento al cambiar la letra.

</details>

**5. ¿Para qué sirve guardar las etapas intermedias de una conversión?**

<details><summary>Respuesta</summary>

Para saber en qué etapa aparece un defecto y así decidir si hay que corregir el origen, cambiar un ajuste o adaptarse al formato de salida.

</details>

**6. ¿Qué haces con un libro protegido que quieres convertir?**

<details><summary>Respuesta</summary>

No eludes la protección. Buscas una edición que el proveedor permita usar en tu aparato o solicitas permiso o una copia sin protección a quien tenga los derechos. La legalidad de cada excepción depende de la ley aplicable.

</details>

**7. ¿Por qué no conviene que varias personas usen a la vez la misma biblioteca en una carpeta sincronizada?**

<details><summary>Respuesta</summary>

Porque la base de datos no está pensada para escrituras simultáneas desde varios equipos y la sincronización puede copiarla a medias o crear versiones en conflicto. El resultado puede ser una biblioteca dañada.

</details>

**8. ¿Cuándo una diferencia visual es aceptable?**

<details><summary>Respuesta</summary>

Cuando no quita información ni dificulta entenderla, como un cambio de fuente sin valor significativo. Si la forma comunica algo, como en un poema o una tabla, deja de ser una simple variación.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Biblioteca | library | Carpeta gestionada con los libros, sus datos y una base de datos que los registra |
| Metadatos | metadata | Datos que describen una obra: título, autoría, lengua, identificadores y otros |
| Conversión | conversion | Reconstrucción de un documento en otro formato, con posibles pérdidas |
| Formato reajustable | reflowable format | Formato cuyo texto se acomoda a la pantalla y a las preferencias de lectura |
| Página fija | fixed layout | Formato que conserva la posición de cada elemento en la página |
| Perfil de salida | output profile | Conjunto de supuestos sobre la pantalla de destino |
| Protección anticopia | digital rights management | Medida técnica que restringe dónde y cómo se abre un archivo |
| Incrustar metadatos | embed metadata | Escribir los datos descriptivos dentro del propio archivo |
| Depuración de conversión | debug pipeline | Guardado de las etapas intermedias para localizar un defecto |

## Evidencia y criterio de aceptación

El artefacto es `registro-conversion.md` acompañado del origen y del archivo convertido. Lista de verificación:

- Consta la versión del programa y la fecha.
- Se muestran los metadatos antes y después y se indica cuáles viajan dentro del archivo.
- Los ajustes usados están escritos de forma repetible.
- La comparación cubre índice, notas, tabla, imagen y cambio de tamaño y fondo.
- Cada diferencia está clasificada y al menos una tiene causa explicada.
- El origen quedó sin modificar.
- Hay una decisión de entrega razonada.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Solo dice que convirtió y que se ve bien; no compara ni registra ajustes |
| Suficiente | Registra ajustes, compara los puntos principales y clasifica diferencias |
| Sólido | Localiza la causa de un defecto, lo corrige sin crear otros y verifica en el destino |

## Límites

Esta clase no cubre la validación formal del EPUB, el diseño de CSS para muchos lectores, la conversión profesional para tiendas concretas ni la catalogación bibliotecaria con normas. Cada uno tiene su lugar en otras clases.

Las opciones, los formatos admitidos y el comportamiento de Calibre cambian con las versiones. Los formatos que aceptan las tiendas y los aparatos también cambian; las condiciones de cualquier plataforma no se consultaron para esta versión, así que revisa su documentación y anota la fecha de consulta.

Sobre accesibilidad, una conversión puede perder textos alternativos, niveles de encabezado o el orden de lectura. Comprueba que se conservan y no des por accesible un archivo solo porque lo leíste tú sin dificultad. Sobre derechos, convertir no concede permiso para distribuir. Sobre IA, si la usas para escribir expresiones de búsqueda o reglas de estilo, revisa el efecto en una copia y declara el uso.

### Preguntas frecuentes

**¿Puedo usar Calibre para producir el EPUB que voy a vender?** Puede servir, pero tendrás más control si generas el EPUB desde tu fuente con una herramienta de edición o conversión y usas Calibre para inspeccionar y para versiones de lectura.

**¿La biblioteca es una copia de seguridad?** No. Es una copia de trabajo en el mismo equipo. Si el disco falla, se pierde con todo lo demás.

## Fuentes

- Documentación oficial de Calibre, manual de usuario: respalda el funcionamiento de la biblioteca, la conversión y el editor (oficial; verificada: https://manual.calibre-ebook.com/conversion.html , https://manual.calibre-ebook.com/gui.html; consultada el 2026-12-25).
- Documentación oficial de las utilidades de línea de comandos de Calibre: respalda las órdenes de conversión y metadatos (oficial; verificada: https://manual.calibre-ebook.com/generated/en/ebook-convert.html; consultada el 2026-12-25).
- W3C, especificación EPUB 3: respalda la estructura del paquete y de los metadatos de un EPUB (oficial; verificada: https://www.w3.org/TR/epub-33/; consultada el 2026-12-25).
- W3C, especificaciones de CSS: respaldan el sentido de las propiedades y unidades citadas (oficial; verificada: https://www.w3.org/Style/CSS/; consultada el 2026-12-25).
- Dublin Core Metadata Initiative, términos de metadatos: respalda el vocabulario descriptivo usado en EPUB (oficial; verificada: https://www.dublincore.org/specifications/dublin-core/dcmi-terms/; consultada el 2026-12-25).

## Conexiones y siguiente paso

Se apoya en Sigil, donde editaste un EPUB por dentro, y en Pandoc y conversión de formatos, que plantea la misma cautela ante cualquier transformación. Conversa con Kindle Create y con la parte dedicada a bibliotecología, catalogación y preservación. La siguiente clase, HTML/CSS para EPUB, te da lo que aquí usaste de pasada: el lenguaje con el que se describe la estructura y el aspecto de un libro reajustable, para que dejes de corregir a ciegas y sepas qué regla produce cada efecto.

---

<div align="center">

**[← Clase 25.20](../../25/20/README.md) · [📘 Bloque 25](../../../partes/25-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 25.22 →](../../25/22/README.md)**

[⏮ Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [Bloque 26 ⏭](../../../partes/26-tipografia-diseno-y-produccion-fisica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
