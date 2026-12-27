<div align="center">

# 📗 Clase 24.04 — LibreOffice

**Bloque 24 · Software y producción editorial · clase 4 de 29**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 24.03](../../24/03/README.md) · [📘 Bloque 24](../../../partes/24-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.05 →](../../24/05/README.md)**

[⏮ Bloque 23](../../../partes/23-autopublicacion-y-plataformas-online.md) · [Bloque 25 ⏭](../../../partes/25-tipografia-diseno-y-produccion-fisica.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Jefe/a de proyectos editoriales](../../../roles/jefe-proyectos-editoriales.md) · [Diseñador/a editorial y maquetador/a](../../../roles/disenador-editorial-maquetador.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Director/a de audiolibro y productor/a de audio](../../../roles/director-produccion-audio.md)

## Antes de empezar

Llegas a esta clase después de estudiar cómo elegir herramientas, cómo usar estilos en Word y cuándo conviene un documento compartido en línea. De ahí traes tres ideas que aquí se ponen a prueba. La primera es que una herramienta se elige por el producto y por el equipo, no por costumbre. La segunda es que un estilo declara qué es un párrafo y deja que una regla decida cómo se ve. La tercera es que abrir un archivo en otro programa nunca garantiza que todo llegue igual.

LibreOffice es una suite ofimática libre y gratuita mantenida por una comunidad y coordinada por una organización llamada The Document Foundation. Su procesador de texto se llama Writer, y es el que nos interesa para escribir y preparar libros. La suite incluye además hoja de cálculo, presentaciones y dibujo, que solo aparecerán de paso.

El caso conductor de la clase es ficticio. Amalia Ferreyra escribe un libro práctico sobre huertos en balcones. No tiene licencia de Word en su ordenador, que es modesto, y quiere trabajar con Writer. Su correctora, Irene, usa Word. Amalia recibe de ella un capítulo en formato DOCX con comentarios y cambios marcados, y tiene que devolverlo sin estropear nada. Además quiere un PDF para que dos lectores de prueba lean el capítulo.

Al terminar habrás producido un documento en formato abierto, su PDF exportado y un registro de diferencias respecto del mismo documento visto en Word, o, si no tienes Word, respecto de la versión que recibiste y de lo que otra persona ve en su equipo. Ese registro es la evidencia de la clase y es más valioso que el documento mismo, porque demuestra que miraste en lugar de suponer.

## Resultados de aprendizaje

Al finalizar podrás:

1. Explicar qué es un formato abierto y en qué se distinguen ODT, DOCX y PDF por lo que permiten hacer con el texto.
2. Construir en Writer un capítulo con estilos de párrafo, de carácter y de página, sin formato manual superpuesto.
3. Usar el Navegador para comprobar la jerarquía de encabezados y reorganizar secciones.
4. Abrir un documento de Word, identificar qué se conserva y qué cambia, y decidir qué diferencias importan.
5. Exportar un PDF, y si el caso lo pide un EPUB, con opciones elegidas a propósito y revisar el resultado.
6. Redactar un registro de diferencias que otra persona pueda usar para reproducir y resolver cada problema.
7. Decidir, con razones, cuándo Writer es suficiente para un proyecto y cuándo conviene otra herramienta.

## Por qué importa

El problema auténtico es este: muchos libros pasan por varias manos y varios programas. La autora escribe en uno, la correctora revisa en otro, el maquetador importa en un tercero. Cada salto puede mover una nota, cambiar una fuente o perder un comentario. Quien no sabe qué mirar descubre el daño tarde, cuando el archivo ya está en manos del lector.

Writer es un buen lugar para aprender a mirar, porque obliga a preguntarse qué parte del documento es contenido, qué parte es estructura y qué parte es apariencia. Además, al ser libre y gratuito, reduce una barrera de entrada: puedes preparar un manuscrito serio sin pagar una licencia. Eso no lo convierte automáticamente en la mejor opción. Lo que decide es si tu flujo completo, con las personas que participan, funciona.

| Tema | Mecanismo | Por qué importa |
|---|---|---|
| Software libre | La licencia permite usar, estudiar, modificar y redistribuir | Puedes instalarlo sin pagar y no dependes de una sola empresa |
| Formato abierto | Especificación pública que cualquiera puede implementar | Tu texto sigue siendo legible aunque cambies de programa |
| Estilos | Cada párrafo declara su función | Un cambio se propaga y la estructura sobrevive a la exportación |
| Compatibilidad con Word | Traducción entre dos modelos de documento | Lo que no tiene equivalente exacto cambia o se pierde |
| Fuentes | El programa usa las instaladas o un sustituto | Un reemplazo mueve líneas y páginas |
| Exportación | Writer genera PDF o EPUB desde el documento | El resultado hay que abrirlo y revisarlo, no darlo por bueno |

## La idea, paso a paso

### Libre, gratuito y abierto: tres cosas distintas

Conviene separar tres palabras que suelen mezclarse. Gratuito significa que no pagas por usarlo. Libre significa que la licencia te concede derechos sobre el programa mismo: usarlo para cualquier fin, ver su código, modificarlo y compartirlo. Abierto, aplicado a un formato, significa que la descripción de cómo se guarda la información es pública y cualquiera puede escribir un programa que la lea.

LibreOffice reúne las tres: se descarga sin pago, se distribuye bajo una licencia libre y guarda por defecto en un formato abierto. Pero no van siempre juntas. Hay programas gratuitos que no son libres, y programas de pago que exportan a formatos abiertos. Cuando evalúes una herramienta, pregunta por cada una por separado.

¿Por qué le importa esto a quien escribe un libro? Porque un manuscrito suele vivir años. En ese tiempo cambian los ordenadores, los sistemas y las condiciones comerciales. Si tu texto está en un formato que solo un programa sabe leer, el futuro de tu obra depende de que ese programa siga existiendo y siga estando a tu alcance. Con un formato abierto reduces ese riesgo. No lo eliminas: un archivo puede corromperse, y por eso necesitarás copias de seguridad, que se estudian en otra clase del bloque.

Hay también un límite honesto. Que el programa sea libre no significa que alguien esté obligado a atenderte si algo falla. La ayuda viene de la documentación, los foros de la comunidad y, en entornos profesionales, de empresas que ofrecen soporte. Si tu proyecto no tolera un fallo a última hora, piensa de antemano a quién recurrirás.

### Los formatos: ODT, DOCX y PDF

ODT es el formato de texto de la familia OpenDocument, una norma publicada por el consorcio OASIS y adoptada como norma internacional ISO/IEC 26300. Por dentro es un paquete comprimido que contiene varios archivos de texto estructurado: uno con el contenido, otro con los estilos, otro con los metadatos, y las imágenes aparte. No necesitas abrirlo, pero saberlo explica por qué un documento puede conservar la estructura con tanto detalle.

DOCX es el formato habitual de Word. También es un paquete comprimido y también tiene una especificación pública, conocida como Office Open XML. La diferencia práctica no es que uno sea legible y el otro secreto. Es que cada programa piensa el documento a su manera. Writer y Word tienen ideas parecidas sobre párrafos, estilos y notas, pero no idénticas sobre listas, marcos, secciones o la posición de las imágenes. Traducir de un modelo a otro es como traducir entre dos lenguas cercanas: casi todo pasa, y algunas expresiones no tienen equivalente exacto.

PDF es otra cosa. Está pensado para que una página se vea igual en distintos equipos, y por eso fija posiciones, líneas y páginas. Es excelente para revisar el aspecto y enviar a imprimir cuando cumple los requisitos de quien imprime. Es malo como original de trabajo: recuperar desde un PDF un texto editable y bien estructurado cuesta mucho y suele dejar errores.

![Tres columnas que comparan entregar en ODT, en DOCX o en PDF según lo que la otra persona necesita hacer con el texto](../../../assets/diagramas/clases/24-04-2.svg)

La figura ordena la decisión según lo que la otra persona va a hacer con el archivo. Si va a seguir escribiendo en Writer, envía ODT. Si edita en Word, envía DOCX y revisa el resultado antes de mandarlo. Si solo va a leer y comentar, envía PDF. La comparación deja de valer cuando quien recibe tiene exigencias propias: una editorial puede pedir un formato concreto en sus normas de entrega, y esas normas mandan sobre esta regla general.

Una consecuencia práctica: decide desde el principio cuál es tu archivo maestro. En el caso de Amalia, el maestro es un ODT. El DOCX que envía a Irene es una copia de viaje y el PDF de los lectores es una foto. Si mezclas los papeles, acabarás corrigiendo en tres sitios.

### Estilos de párrafo: declarar qué es cada cosa

En Writer los estilos se ven y se aplican desde la barra lateral o el panel de estilos, que se abre con la tecla F11 en muchas instalaciones. Los atajos pueden variar según el sistema, así que si no responde, búscalo en el menú de estilos.

Un estilo de párrafo reúne un conjunto de decisiones bajo un nombre: fuente, tamaño, sangría, espacio antes y después, alineación, qué estilo sigue al pulsar la tecla de párrafo nuevo y en qué nivel de la jerarquía está. Cuando aplicas «Título 2» a una línea, no estás diciendo «hazla grande»; estás diciendo «esto es un subtítulo de segundo nivel». La apariencia es una consecuencia.

Amalia empieza mal, como casi todo el mundo. Selecciona cada subtítulo, lo pone en negrita y le sube el tamaño. A la vista funciona. El día que decide que los subtítulos irán en otra fuente, tiene que buscarlos uno por uno, y se le escapan dos. Además, el Navegador aparece vacío y el índice automático no puede generarse, porque para el programa esas líneas son texto corriente que casualmente se ve gordo.

Con estilos, el cambio se hace en un solo sitio. La secuencia razonable es esta: escribe el texto, aplica a cada párrafo el estilo que describe su función y solo después ajusta la apariencia modificando el estilo, no el párrafo. Para un capítulo de libro práctico bastan pocos: un título de capítulo, uno o dos niveles de subtítulo, el cuerpo de texto, un primer párrafo sin sangría, una cita destacada, una lista y un pie de imagen.

Fíjate en la herencia. En Writer un estilo puede basarse en otro y recibe sus propiedades salvo las que cambie. Si «Primer párrafo» hereda de «Cuerpo de texto» y solo anula la sangría, al cambiar la fuente del cuerpo cambian los dos. Es potente y también es una fuente de sorpresas: a veces cambias un estilo base y se mueve algo que no esperabas. Cuando ocurra, mira en las propiedades del estilo de cuál hereda.

El contraejemplo típico es el documento con veinte estilos casi iguales, creados sin querer al pegar texto de una web o de otro archivo. El remedio es pegar sin formato, con la opción de pegado especial, y aplicar después tus propios estilos.

### Estilos de carácter: cuando la función es una palabra

El estilo de párrafo se aplica al párrafo entero. El estilo de carácter se aplica a un fragmento dentro de él: el título de una obra citada, un término que se define, una palabra en otro idioma. La diferencia parece pedante hasta que la necesitas.

Imagina que Amalia marca en cursiva, a mano, los nombres científicos de las plantas y también las palabras que quiere enfatizar. Más tarde la editora pide que los nombres científicos vayan además en un color distinto en la versión digital. Como ambas cosas son «cursiva», no hay manera de separarlas salvo leyendo el texto entero. Si hubiera usado un estilo de carácter llamado, por ejemplo, «Nombre científico», el cambio tardaría segundos.

No exageres. Un libro no necesita un estilo de carácter para cada matiz. La regla útil es: crea uno cuando esperes tratar ese elemento de forma distinta, buscarlo o revisarlo como grupo. Para un énfasis ocasional, el estilo de énfasis que ya trae el programa basta.

### Estilos de página y saltos

Aquí Writer se aparta bastante de Word, y es una de las razones por las que las conversiones dan sorpresas. Writer tiene estilos de página: la portadilla, las páginas normales, la primera página de un capítulo o una página en horizontal pueden tener cada una su estilo, con sus márgenes, encabezados y numeración. Word organiza esas diferencias mediante secciones.

Para que un capítulo empiece en página nueva, no pulses la tecla de párrafo muchas veces. Configura el estilo de título de capítulo para que introduzca un salto de página antes, o inserta un salto manual cuando sea un caso único. Las líneas vacías parecen funcionar hasta que cambias una fuente o añades un párrafo arriba; entonces el capítulo arranca a mitad de página.

Lo mismo vale para las sangrías. No uses tabulaciones ni espacios repetidos al comienzo del párrafo: define la sangría de primera línea en el estilo. Puedes revelar lo que hay oculto activando la visualización de caracteres no imprimibles, que muestra espacios, tabulaciones y saltos como marcas. Es el equivalente a encender la luz en un cuarto desordenado.

### El Navegador y la jerarquía

El Navegador, que suele abrirse con F5, muestra los encabezados, tablas, imágenes, marcadores y otros objetos del documento. Sus encabezados salen de los estilos de título. Por eso funciona como una radiografía: si la lista no refleja la estructura real de tu capítulo, hay un problema de estilos.

Desde el Navegador puedes además subir, bajar, ascender o degradar un encabezado junto con todo su contenido. Reordenar un capítulo se vuelve una operación sobre la estructura, sin cortar y pegar fragmentos a mano. Es una ventaja real para libros de no ficción, donde el orden de las secciones se decide tarde.

Revisa la jerarquía con dos preguntas. ¿Hay saltos de nivel, por ejemplo un título de nivel tres que cuelga directamente de un capítulo sin nivel dos? ¿Algún encabezado aparece allí cuando en realidad era solo una frase que querías destacar? Ambos errores se trasladan al índice, a los marcadores del PDF y a la navegación del EPUB, y afectan especialmente a quienes leen con lector de pantalla.

### Notas, tablas, imágenes e índices

Las notas al pie se insertan con la función de notas, nunca escribiendo un número en superíndice y el texto al final de la página. La nota automática se renumera sola, viaja con su llamada y se reconoce como nota al exportar.

Las tablas conviene usarlas para datos que de verdad tienen filas y columnas. Marca la primera fila como encabezado repetido si la tabla puede partirse entre páginas. No uses tablas para colocar cosas en la página: se convierten mal y confunden a los lectores de pantalla.

Las imágenes tienen dos decisiones: cómo se anclan y cómo fluye el texto alrededor. El anclaje indica a qué está unida la imagen: a un párrafo, a un carácter, a una página, o insertada como si fuera un carácter más. Para libros que irán a formatos reajustables, la opción más estable suele ser «como carácter», en su propio párrafo. Una imagen anclada a la página queda donde la pusiste en papel, pero en un EPUB no existe tal lugar. Añade además texto alternativo en las propiedades de la imagen.

El índice de contenido se genera desde los encabezados. No lo escribas a mano. Actualízalo antes de exportar, porque no siempre se actualiza solo, y comprueba que las páginas coincidan.

### Abrir un documento de Word

Cuando Irene envía su DOCX, lo primero que Amalia hace es guardar una copia intacta en una carpeta aparte. Después abre otra copia. No mira todo a la vez: recorre una lista fija.

Primero, las fuentes. Si el documento usa una tipografía que no está instalada, Writer elige un sustituto y el texto puede ocupar más o menos líneas. Algunas fuentes libres fueron diseñadas para tener las mismas medidas que otras muy usadas: la familia Liberation respecto de Arial, Times New Roman y Courier New; Carlito respecto de Calibri; Caladea respecto de Cambria. Con un sustituto de iguales medidas las líneas tienden a cortar en el mismo sitio, aunque el dibujo de las letras cambie.

Segundo, los estilos: ¿llegaron con sus nombres?, ¿los títulos siguen apareciendo en el Navegador? Tercero, notas, listas y numeraciones: las listas de varios niveles son de lo que más se altera. Cuarto, comentarios y cambios registrados: que estén todos, con su autor, y que puedas aceptarlos y rechazarlos. Quinto, objetos especiales: cuadros de texto, formas, diagramas, ecuaciones y campos. Son los candidatos más probables a cambiar.

![Cuatro capas anidadas que explican una diferencia de apariencia: fuentes instaladas, ajustes de página, estilos y características propias de cada programa](../../../assets/diagramas/clases/24-04-3.svg)

La figura sirve como orden de diagnóstico. Ante una diferencia, empieza por la capa exterior, las fuentes, porque es frecuente y barata de comprobar. Si las fuentes coinciden, mira la página; luego los estilos; y solo al final sospecha de una función que el otro programa no reproduce. El esquema no cubre todos los fallos: un archivo dañado o una versión muy antigua pueden producir problemas que no encajan en ninguna capa.

No todas las diferencias importan igual. Que una línea corte una palabra antes es irrelevante en un manuscrito que se va a maquetar después. Que desaparezca un comentario de la correctora es grave. Que una tabla pierda una columna es crítico. Clasificar así evita perder una tarde persiguiendo diferencias sin consecuencias.

![Secuencia de seis pasos para recibir un documento de Word, trabajarlo en Writer, exportarlo y registrar las diferencias encontradas](../../../assets/diagramas/clases/24-04-1.svg)

La secuencia resume el trabajo que acabas de ver. El orden importa: se guarda antes de abrir, se observa antes de arreglar y se anota al final lo que cambió. Sostiene una idea sencilla, que la compatibilidad se comprueba y no se presupone. Deja de ser suficiente cuando hay varias rondas de corrección, porque entonces necesitas además nombres de versión y acordar quién tiene el archivo en cada momento.

### Cambios registrados y comentarios

Writer registra cambios desde el menú de edición, en el apartado de control de cambios. Con el registro activo, lo añadido y lo borrado quedan marcados y firmados. Los comentarios van aparte y no alteran el texto.

Irene envió su corrección con cambios registrados. Amalia no debe aceptarlos todos de golpe. Los revisa uno por uno, porque una corrección es una propuesta: puede haber un malentendido sobre un término de jardinería que la autora conoce mejor. Cuando rechaza algo, deja un comentario que explica por qué, para que Irene no lo vuelva a corregir en la siguiente vuelta.

Antes de devolver el archivo, Amalia comprueba que sus propios cambios también quedaron registrados. Si olvidó activar el registro, Irene no verá qué tocó. Para esos casos existe la comparación de documentos, que enfrenta dos versiones y marca las diferencias. Sirve como red de seguridad, no como método.

Una advertencia de privacidad: los archivos conservan cosas que no se ven. Metadatos con tu nombre, comentarios resueltos, texto borrado que sigue registrado como cambio. Antes de enviar un documento fuera del equipo de trabajo, revisa las propiedades del archivo y decide qué se queda.

### Exportar a PDF

La exportación a PDF ofrece un cuadro de opciones que conviene leer en lugar de aceptar a ciegas. Puedes elegir qué páginas exportar, cuánto comprimir las imágenes, si incluir marcadores a partir de los encabezados, si crear un PDF etiquetado, que describe la estructura para tecnologías de apoyo, y si ajustarte a perfiles como PDF/A, pensado para conservación, o PDF/UA, orientado a la accesibilidad. La disponibilidad exacta de cada opción depende de la versión instalada.

Marcar una casilla de accesibilidad no convierte el documento en accesible. Si las imágenes no tienen texto alternativo, los encabezados son falsos o las tablas sirven de andamio, el archivo seguirá siendo difícil de usar. La casilla traduce la estructura que existe; no inventa la que falta.

Para los lectores de prueba de Amalia basta un PDF con marcadores y etiquetas, imágenes con calidad de pantalla y sin comentarios visibles. Para una imprenta las exigencias son otras, que incluyen tamaño de página final, fuentes incrustadas, resolución y a veces perfiles de color concretos. Cada imprenta y cada plataforma fija las suyas y las cambia. No se consultaron para esta versión: revísalas en la fuente oficial antes de preparar el archivo y anota la fecha en que las consultaste.

Después de exportar, abre el PDF en un visor distinto de Writer. Pasa todas las páginas, comprueba el primer y el último párrafo de cada una, los marcadores, las imágenes y las notas. Exportar sin abrir es como enviar una carta sin releer la dirección.

### Exportar a EPUB

Writer incluye una función para exportar a EPUB. Es útil para un borrador de lectura en un lector electrónico y para textos sencillos. Antes de usarla como producto final, ten claro qué es un EPUB reajustable: un conjunto de documentos parecidos a páginas web cuyo texto se adapta a la pantalla y a las preferencias del lector. No hay páginas fijas. Los encabezados y pies del documento, las posiciones exactas y los cuadros de texto no tienen un sitio natural ahí.

El criterio es simple. Si el capítulo tiene párrafos, encabezados, listas, notas e imágenes en línea, la exportación puede dar un resultado aceptable para leer y revisar. Si tiene maquetación compleja, columnas o imágenes superpuestas, necesitarás otra cadena, con herramientas que verás en las clases sobre Pandoc, Sigil y HTML y CSS. En cualquier caso, pasa el archivo por un validador de EPUB, como EPUBCheck, y ábrelo en al menos dos aplicaciones de lectura. Validar y ver son pruebas distintas y ninguna sustituye a la otra.

### Automatizar sin complicarse

Writer permite buscar y reemplazar con expresiones regulares, una notación para describir patrones de texto. Con ella puedes localizar espacios dobles, espacios antes de un signo de puntuación o párrafos vacíos. Úsala con prudencia: busca primero, revisa los resultados y reemplaza después. Un patrón mal escrito puede alterar cientos de lugares de una vez, y deshacer no siempre lo arregla si ya guardaste y cerraste.

También se puede convertir archivos desde la línea de órdenes sin abrir la ventana del programa, lo que sirve para procesar muchos documentos iguales. Es un recurso para más adelante; el bloque dedica una clase a macros, scripts y plantillas.

La herramienta de automatización más rentable para una autora es más humilde: la plantilla. Guarda un documento con tus estilos, sin texto, como plantilla. Cada capítulo nuevo nace ordenado y todos los capítulos se comportan igual.

### Cuándo Writer basta y cuándo no

Writer basta para escribir y corregir libros de texto corrido, preparar manuscritos de entrega, producir interiores sencillos y generar PDF de revisión. Con paciencia permite interiores de libros bastante cuidados, gracias a los estilos de página.

Empieza a quedarse corto cuando el diseño manda sobre el texto: libros muy ilustrados, maquetas con rejillas complejas, control tipográfico fino o producción de color exigente. Ahí entran herramientas de maquetación como Scribus, InDesign o Affinity Publisher. También puede no convenir cuando todo el equipo trabaja en Word y el proyecto está lleno de funciones propias de ese programa: el ahorro de la licencia se paga en horas de arreglos.

La decisión honrada se toma con una prueba. Coge un capítulo representativo, hazlo ida y vuelta con las personas reales del proyecto y mira cuánto tiempo cuesta corregir las diferencias. Ese número, medido por ti, vale más que cualquier opinión leída.

## Ejemplo guiado

El siguiente material es ficticio y fue escrito para esta clase.

### El capítulo que llega de Irene

Amalia recibe «cap03_riego_IR.docx». Lo copia a una carpeta llamada «recibidos», que no tocará. Abre una segunda copia en Writer y la guarda como «cap03_riego_trabajo.odt».

El texto empieza así, antes de cualquier limpieza:

> **Regar sin ahogar** (línea en negrita, tamaño mayor, sin estilo de título)
>
> &emsp;El error más común en un balcón no es olvidar el agua, sino darla a todas horas. La tierra de una maceta pequeña se empapa pronto.
>
> Como reconocer una raíz sin aire (línea en negrita)

Primer hallazgo: ninguna de las dos líneas destacadas figura en el Navegador. Segundo: la sangría del párrafo está hecha con tabulación, como revela la vista de caracteres no imprimibles. Tercero: Irene corrigió «Como» por «Cómo» en el subtítulo, con el cambio registrado y un comentario: «Es interrogativo indirecto».

Amalia trabaja en orden. Activa el registro de cambios. Acepta la tilde. Aplica «Título 1» a la primera línea y «Título 2» a la segunda. Elimina las tabulaciones con una búsqueda, revisando cada caso, y define la sangría de primera línea en el estilo de cuerpo. Crea «Primer párrafo», que hereda del cuerpo y no tiene sangría, y lo aplica al párrafo que sigue a cada título.

Después:

> Regar sin ahogar (Título 1)
>
> El error más común en un balcón no es olvidar el agua, sino darla a todas horas. La tierra de una maceta pequeña se empapa pronto. (Primer párrafo)
>
> Cómo reconocer una raíz sin aire (Título 2)

A la vista el cambio es mínimo. La diferencia está en lo que el archivo sabe de sí mismo: ahora hay una jerarquía, un índice posible y marcadores para el PDF.

### El registro de diferencias

Amalia abre el mismo DOCX en el ordenador de una vecina que tiene Word y toma nota. Luego escribe «cap03_diferencias.md» con una entrada por hallazgo.

| Nº | Qué se observa | Dónde | Gravedad | Causa probable | Acción |
|---|---|---|---|---|---|
| 1 | El capítulo ocupa una página más en Writer | Todo el texto | Baja | Fuente del original no instalada | Instalar o sustituir por una de iguales medidas y volver a mirar |
| 2 | La lista de materiales pierde la sangría del segundo nivel | Sección de materiales | Media | Definición de lista distinta | Rehacerla con un estilo de lista propio |
| 3 | Un cuadro de consejo aparece desplazado | Junto al segundo subtítulo | Media | Cuadro de texto anclado a la página | Convertirlo en párrafo con estilo de cuadro |
| 4 | Todos los comentarios presentes | Capítulo entero | Ninguna | No aplica | Anotar como comprobado |

La cuarta fila importa. Registrar lo que sí funcionó evita que alguien lo vuelva a revisar y demuestra que se miró.

Antes de devolver el archivo, guarda una copia en DOCX con el nombre «cap03_riego_AF.docx», la cierra, la vuelve a abrir y comprueba que comentarios y cambios siguen allí. Por último exporta desde el ODT el PDF para los lectores, con marcadores y etiquetas, y lo revisa en un visor.

## Práctica

**Materiales:** LibreOffice descargado desde su sitio oficial (anota versión y fecha), un texto de prueba de unas dos mil palabras con dos niveles de encabezado, una cita, una lista de dos niveles, una tabla, dos notas al pie y una imagen propia o de uso permitido, y, si es posible, una persona con Word.

**Tiempo orientativo:** entre dos y tres horas.

1. **Preparación (15 minutos).** Crea una carpeta con subcarpetas «original», «trabajo» y «salida». Coloca el texto de prueba en «original» y no lo modifiques.
2. **Estilos (40 minutos).** En Writer aplica estilos a todo. Crea un estilo de primer párrafo y un estilo de carácter. Revisa el Navegador. Guarda como «prueba_maestro.odt».
3. **Objetos (20 minutos).** Inserta las notas con la función de notas, marca la fila de encabezado de la tabla y ancla la imagen como carácter con texto alternativo.
4. **Viaje a DOCX (30 minutos).** Guarda una copia como «prueba_viaje.docx». Ábrela en Word o, si no tienes, vuelve a abrirla en Writer y pide a alguien que la vea en otro equipo. Anota diferencias.
5. **Exportación (20 minutos).** Exporta «prueba_revision.pdf» con marcadores y etiquetas. Ábrelo en un visor externo.
6. **EPUB opcional (20 minutos).** Exporta «prueba_lectura.epub», valídalo si dispones de validador y ábrelo en una aplicación de lectura.
7. **Registro (30 minutos).** Escribe «diferencias.md» con la tabla del ejemplo guiado y un párrafo final: qué flujo recomendarías para este texto y por qué.

**Entregables:** «prueba_maestro.odt», «prueba_revision.pdf», «diferencias.md» y, si lo hiciste, «prueba_lectura.epub».

Si te bloqueas en el paso 2, activa los caracteres no imprimibles y elimina todo formato directo de una selección con la orden de borrar formato del menú. Después aplica el estilo. Comprueba que no perdiste las cursivas que sí tenían sentido.

## Ejercicios

**1. Reconocer.** Toma tres líneas de tu texto que parezcan títulos y averigua si lo son. *Criterio de aceptación:* para cada una indicas el estilo aplicado y si aparece en el Navegador. *Pista:* el nombre del estilo se ve en la barra o en el panel de estilos al poner el cursor en la línea.

**2. Propagar.** Cambia la fuente de todos los subtítulos con una sola operación. *Criterio:* ningún subtítulo queda con la fuente anterior. *Solución comentada:* modifica el estilo de título correspondiente. Si alguno no cambia, tenía formato directo encima o no tenía el estilo; bórralo y vuelve a aplicar.

**3. Separar funciones.** Tu texto tiene cursivas de énfasis y cursivas de títulos de libros. Distínguelas con estilos de carácter. *Criterio:* puedes cambiar el color de unas sin tocar las otras. *Pista:* crea dos estilos con nombres que describan la función, no la apariencia.

**4. Diagnosticar.** Un documento muestra cada capítulo empezando a mitad de página al abrirlo en otro equipo. Propón causa y arreglo. *Criterio:* la solución no depende del número de líneas de cada página. *Solución:* probablemente se usaron párrafos vacíos para empujar el título. Elimínalos y define el salto de página en el estilo de título de capítulo.

**5. Clasificar.** Con cinco diferencias reales o supuestas, asigna gravedad y justifica. *Criterio:* al menos una es baja, una media y una alta, y la justificación menciona el efecto sobre el lector o sobre el trabajo de otra persona. *Pista:* pregunta qué pasaría si nadie la corrigiera.

**6. Decidir.** Recomienda o descarta Writer para un libro de cocina muy fotografiado, maquetado con fotos a sangre. *Criterio:* la respuesta distingue escritura de maquetación y propone una cadena completa. *Solución comentada:* Writer puede servir para redactar y corregir el texto; para la maqueta conviene una herramienta de autoedición. El maestro del texto debe conservar estilos con nombres estables para importarlo limpio.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
|---|---|---|
| El índice sale vacío o incompleto | Títulos formateados a mano | Aplicar estilos de título y actualizar el índice |
| El texto cambia de páginas en otro equipo | Fuente ausente y sustituida | Usar fuentes disponibles para todos o de iguales medidas |
| Un cambio de estilo no afecta a algunos párrafos | Formato directo encima del estilo | Borrar formato directo y reaplicar el estilo |
| Los capítulos empiezan donde no deben | Párrafos vacíos usados como salto | Definir el salto de página en el estilo de título |
| La correctora no ve tus cambios | Registro de cambios desactivado | Activarlo al abrir; comparar documentos si ya pasó |
| La imagen salta de sitio | Anclaje a la página o a un párrafo lejano | Anclar como carácter en su propio párrafo |
| El PDF no tiene marcadores | No se marcó la opción o no hay encabezados reales | Revisar estilos y volver a exportar |

El error más caro es trabajar sobre el único archivo recibido. Si algo se altera al abrir o guardar, no queda con qué comparar. Guardar una copia intacta cuesta diez segundos.

El segundo error grave es guardar en DOCX una y otra vez como maestro cuando se trabaja en Writer. Cada ida y vuelta es una traducción, y las pequeñas pérdidas se acumulan. Mantén el maestro en ODT y genera copias de viaje, salvo que el acuerdo del equipo sea trabajar en Word, en cuyo caso quizá el maestro deba vivir en Word.

El tercero es creer que «se ve bien en mi pantalla» equivale a «está bien». Tu pantalla tiene tus fuentes, tu versión y tus ajustes.

## Autoevaluación

**1. ¿En qué se diferencia «libre» de «gratuito»?**

<details><summary>Respuesta</summary>

Gratuito se refiere al precio. Libre se refiere a los derechos que concede la licencia sobre el programa: usarlo, estudiarlo, modificarlo y redistribuirlo. Un programa puede ser gratuito sin ser libre.

</details>

**2. ¿Por qué un PDF es mal archivo maestro?**

<details><summary>Respuesta</summary>

Porque está pensado para fijar la apariencia de la página, no para editar la estructura. Recuperar desde él un texto limpio con encabezados, notas y listas suele ser laborioso y propenso a errores.

</details>

**3. ¿Qué indica que un título no está marcado como título?**

<details><summary>Respuesta</summary>

No aparece en el Navegador ni en el índice automático, y el panel de estilos muestra que tiene un estilo de cuerpo aunque se vea grande o en negrita.

</details>

**4. El documento de Word ocupa más páginas en Writer. ¿Qué miras primero?**

<details><summary>Respuesta</summary>

Las fuentes. Si falta la del original, el sustituto puede tener otras medidas y alargar el texto. Después, tamaño de página y márgenes, y luego los estilos.

</details>

**5. ¿Marcar la opción de PDF accesible garantiza la accesibilidad?**

<details><summary>Respuesta</summary>

No. La opción traslada al PDF la estructura que el documento ya tiene. Sin encabezados reales, texto alternativo y tablas bien construidas, el resultado seguirá siendo difícil de usar. Además hay que comprobarlo.

</details>

**6. ¿Cuándo usarías un estilo de carácter?**

<details><summary>Respuesta</summary>

Cuando un fragmento dentro de un párrafo cumple una función que quizá debas buscar, revisar o cambiar como grupo, por ejemplo los nombres científicos o los términos definidos.

</details>

**7. ¿Qué anotarías en el registro si algo funciona igual en ambos programas?**

<details><summary>Respuesta</summary>

Que se comprobó y que no hubo diferencia. Así otra persona sabe que no quedó sin revisar.

</details>

**8. Un equipo entero trabaja en Word con funciones propias. ¿Recomendarías cambiar a Writer para ahorrar una licencia?**

<details><summary>Respuesta</summary>

No sin una prueba. El coste de arreglar conversiones puede superar el ahorro. Habría que hacer un viaje completo con un capítulo representativo, medir el tiempo de arreglo y decidir con ese dato.

</details>

## Glosario

| Término | Inglés | Definición |
|---|---|---|
| Suite ofimática | office suite | Conjunto de programas para texto, cálculo, presentaciones y otras tareas de oficina |
| Software libre | free software | Programa cuya licencia permite usarlo, estudiarlo, modificarlo y redistribuirlo |
| Formato abierto | open format | Formato cuya especificación es pública y puede implementarse por distintos programas |
| Estilo de párrafo | paragraph style | Reglas con nombre que se aplican a párrafos completos según su función |
| Estilo de carácter | character style | Reglas con nombre que se aplican a un fragmento dentro de un párrafo |
| Estilo de página | page style | En Writer, definición de márgenes, encabezados y orientación de un tipo de página |
| Sustitución de fuentes | font substitution | Uso de otra tipografía cuando la pedida no está instalada |
| Control de cambios | track changes | Registro visible de lo añadido y borrado, que puede aceptarse o rechazarse |
| Anclaje | anchoring | Punto del documento al que se une una imagen u objeto |
| PDF etiquetado | tagged PDF | PDF que incluye información de estructura para lectura y tecnologías de apoyo |

## Evidencia y criterio de aceptación

El artefacto de la clase es un documento en formato abierto, su exportación a PDF y un registro de diferencias respecto de Word o de otro entorno.

**Lista de verificación:**

- El ODT usa estilos y el Navegador refleja la jerarquía.
- No hay sangrías hechas con tabulaciones ni páginas empujadas con líneas vacías.
- Las notas son automáticas y la imagen tiene texto alternativo.
- El PDF se abrió en un visor externo y tiene marcadores.
- El registro indica observación, lugar, gravedad, causa probable y acción.
- Constan la versión del programa y la fecha de la prueba.

| Nivel | Descripción |
|---|---|
| Insuficiente | Hay documento pero con formato manual, o el registro afirma que todo está bien sin decir qué se miró |
| Suficiente | Estilos aplicados, PDF revisado y diferencias anotadas con lugar y acción |
| Sólido | Además, clasifica por gravedad, separa causas comprobadas de supuestas y justifica el flujo elegido |

## Límites

Esta clase no enseña toda la suite ni cada función de Writer. Tampoco cubre la maquetación avanzada, la preparación de color para imprenta ni la producción profesional de EPUB, que tienen sus propias clases.

Los menús, atajos y opciones cambian entre versiones y sistemas. Donde esta clase nombra una tecla o una casilla, tómalo como orientación y compruébalo en la ayuda de tu versión. La compatibilidad con Word mejora y cambia con el tiempo, así que un problema que observes hoy puede no reproducirse mañana, y al revés. Por eso el registro lleva versión y fecha.

Las condiciones de entrega de editoriales, imprentas y plataformas de autopublicación varían y se actualizan. No se consultaron para esta versión: revísalas antes de preparar un archivo final y anota la fecha de consulta.

Si usas un asistente de IA para redactar una expresión regular o una macro, pruébala en una copia, entiende qué hace antes de ejecutarla y declara su uso. No pegues en un servicio externo un manuscrito ajeno sin permiso: la corrección que hace Irene sobre un texto de Amalia no autoriza a ninguna de las dos a entregar el trabajo de la otra a terceros.

En accesibilidad, los estilos, el texto alternativo y las tablas correctas son el comienzo, no el final. En derechos, instalar una fuente o insertar una imagen no te da permiso para distribuirlas; revisa sus licencias. Las cuestiones legales dependen de la ley aplicable y esto no es asesoría legal.

### Preguntas frecuentes

**¿Puedo enviar un ODT a una editorial?** Depende de lo que pida. Si no lo dice, pregunta antes.

**¿Se pierden los estilos al guardar en DOCX?** Muchos se conservan, sobre todo los de título y cuerpo. Las diferencias aparecen con más frecuencia en listas, marcos y diseño de página. Compruébalo en tu documento.

**¿Conviene incrustar las fuentes en el archivo?** Puede ayudar a que se vea igual, pero aumenta el tamaño y depende de que la licencia de la fuente lo permita.

## Fuentes

- Documentación oficial de LibreOffice, guía de Writer publicada por el equipo de documentación de The Document Foundation. Qué respalda: estilos, Navegador, control de cambios y exportación. (oficial; ficha confirmada: https://books.libreoffice.org/en/; consultada el 2026-12-25; contenido no consultado; el listado confirma que existe la documentación).
- OASIS, especificación Open Document Format for Office Applications (OpenDocument). Qué respalda: la estructura y el carácter público del formato ODT. (oficial; verificada: https://docs.oasis-open.org/office/OpenDocument/v1.3/os/part1-introduction/OpenDocument-v1.3-os-part1-introduction.html; consultada el 2026-12-25).
- ISO/IEC 26300, Open Document Format for Office Applications. Qué respalda: la adopción del formato como norma internacional. (oficial; ficha confirmada: https://committee.iso.org/standard/66363.html; consultada el 2026-12-25; contenido no consultado; el título de la ficha respalda la atribución general).
- Ecma International, ECMA-376, Office Open XML File Formats. Qué respalda: la existencia de una especificación pública de DOCX. (verificada: https://ecma-international.org/publications-and-standards/standards/ecma-376/; consultada el 2026-12-25).
- W3C, Web Content Accessibility Guidelines. Qué respalda: los principios de texto alternativo y estructura que orientan la accesibilidad. (oficial; verificada: https://www.w3.org/TR/WCAG22/; consultada el 2026-12-25).
- W3C, EPUB 3. Qué respalda: la naturaleza reajustable y la estructura del formato EPUB. (oficial; verificada: https://www.w3.org/TR/epub-33/; consultada el 2026-12-25).

## Conexiones y siguiente paso

Esta clase continúa «Word y estilos»: la idea de declarar la función de cada párrafo es la misma, con diferencias en el modelo de página. Se apoya en «Elegir herramientas: criterios y flujo de trabajo» para decidir cuál es el archivo maestro, y prepara «Pandoc y conversión de formatos», donde la traducción entre formatos deja de ser algo que ocurre al abrir un archivo y pasa a ser un paso que tú controlas. También reaparecerá en «Colaboración y control de cambios» y en «QA digital».

La siguiente clase es «Scrivener». Writer trata tu libro como un documento largo. Scrivener lo trata como un proyecto hecho de muchas piezas que puedes mover, describir y reunir al final. Antes de pasar, piensa en tu propio libro y anota cuántas veces quisiste cambiar el orden de dos secciones: esa respuesta te dirá cuánto puede servirte.

---

<div align="center">

**[← Clase 24.03](../../24/03/README.md) · [📘 Bloque 24](../../../partes/24-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.05 →](../../24/05/README.md)**

[⏮ Bloque 23](../../../partes/23-autopublicacion-y-plataformas-online.md) · [Bloque 25 ⏭](../../../partes/25-tipografia-diseno-y-produccion-fisica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
