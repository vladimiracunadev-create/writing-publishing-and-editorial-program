<div align="center">

# 📗 Clase 26.21 — Proyecto: EPUB3 accesible validado

**Bloque 26 · Digital publishing, EPUB y accesibilidad · clase 21 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 26.20](../../26/20/README.md) · [📘 Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.22 →](../../26/22/README.md)**

[⏮ Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [Bloque 27 ⏭](../../../partes/27-metadatos-identificadores-y-descubribilidad.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md) · [Especialista en accesibilidad editorial](../../../roles/especialista-accesibilidad.md) · [Especialista en metadatos e ONIX](../../../roles/especialista-metadatos-onix.md) · [Archivista y especialista en preservación digital](../../../roles/archivista-preservacion-digital.md)

## Antes de empezar

Este es el primer proyecto de integración del bloque. Traes todo lo necesario: cómo es el paquete de un EPUB, cuándo conviene texto que fluye, cómo escribir un CSS que no rompa los ajustes del lector, cómo construir la navegación, cómo incluir imágenes y fuentes con licencia, cómo validar con EPUBCheck, cómo redactar texto alternativo, marcar la semántica, probar con un lector de pantalla y declarar metadatos de accesibilidad. La novedad es hacer que todo encaje en un solo objeto, con pruebas que otro pueda repetir.

El caso conductor es inventado. Valentina Ríos, personaje ficticio, coordina un proyecto de un libro breve titulado «Pequeño manual de huertos urbanos»: cinco capítulos, ocho imágenes, una tabla de cultivos, algunas notas y un glosario. Lo escribió un grupo de vecinos y lo van a compartir con licencia abierta. Quieren que lo pueda leer cualquiera, incluida una de las autoras, que usa lector de pantalla.

Vas a producir un EPUB 3 validado, con un informe de pruebas, metadatos de accesibilidad y una declaración de uso de IA.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Planificar un proyecto de EPUB accesible con alcance, fases, responsables y condiciones de paso.
2. Construir un EPUB 3 con estructura semántica, navegación, hoja de estilo, imágenes con texto alternativo y metadatos.
3. Validar, corregir los errores en el origen y repetir la validación hasta no tener errores.
4. Probar el libro con lector de pantalla, con teclado y en tres lectores, con tareas definidas.
5. Redactar metadatos de accesibilidad y una declaración de conformidad que se correspondan con lo probado.
6. Documentar el proceso, el estado de cada prueba y el uso de IA para que otra persona pueda auditarlo.

## Por qué importa

Cada parte que aprendiste se puede hacer bien por separado y fallar al juntarse. Una descripción de imagen excelente no sirve si la imagen quedó fuera del orden de lectura; una navegación perfecta se rompe si cambias un nombre de archivo; los metadatos que escribiste al principio dejan de ser ciertos si el último cambio quitó descripciones. El proyecto te obliga a mirar las dependencias.

También te enseña a terminar. «Casi listo» es el estado en que viven muchos libros durante meses. Un criterio de aceptación escrito antes de empezar define cuándo está terminado y qué queda declarado como pendiente.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Alcance | Se fija qué incluye el libro | Evita añadir sin fin |
| Puertas | Cada fase tiene condición de salida | Los errores no se arrastran |
| Fuente única | Se corrige en origen y se regenera | No se pierden arreglos |
| Tres tipos de prueba | Formato, automática y de uso | Ninguna sustituye a las otras |
| Trazabilidad | Versiones, fechas y decisiones | Permite auditar y mantener |
| Veracidad | Declarar solo lo comprobado | Protege al lector y al equipo |

## La idea, paso a paso

### Fijar el alcance y el criterio de aceptación antes de empezar

Escribe, antes de abrir un editor, qué entra: número de capítulos, imágenes, tablas, notas, idioma, formatos de entrega y lectores objetivo. Escribe también qué no entra: audio, vídeo, interacción, diseño fijo. Si aparece una idea nueva, se anota para una segunda edición.

El criterio de aceptación del proyecto es concreto: el archivo pasa EPUBCheck sin errores; se lee con un lector de pantalla en un recorrido de tareas; funciona en al menos tres lectores; los metadatos son veraces; y se adjunta un informe y la declaración de IA. Fíjate en que «funciona» se define con tareas y no con impresiones. Si no puedes decir cómo comprobar un punto, el punto está mal escrito.

### Planificar las fases

![Secuencia de seis fases del proyecto desde la preparación del texto hasta la entrega, con una condición de paso en cada una](../../../assets/diagramas/clases/26-21-1.svg)

Las fases de la figura son secuenciales en lo principal, y cada una termina con una puerta: una condición que debe cumplirse para seguir. No empezar a maquetar con el texto abierto es la puerta más valiosa, porque los cambios tardíos de texto obligan a revisar descripciones, enlaces y pruebas. La figura deja de valer si trabajas en iteraciones cortas, un capítulo entero hasta el final y luego el resto: también es válido, y es un buen modo de descubrir problemas pronto. Lo importante es que cada capítulo pase las mismas puertas.

Pon un responsable a cada fase aunque sea una sola persona. Anota quién revisa lo que otro escribió: quien redacta las descripciones de imágenes no debería ser el único que las apruebe.

### El contenido y los derechos

Antes de marcar, reúne el texto final y los permisos. Para cada imagen necesitas saber quién la hizo, con qué licencia se puede usar y si requiere atribución. Lo mismo para las fuentes: no toda fuente que puedes usar en tu ordenador puede incrustarse en un libro. Guarda las pruebas. Si el libro tendrá licencia abierta, confirma que todos sus componentes lo permiten.

En el ejemplo, una de las fotos la tomó una vecina y otra procede de una web sin licencia clara. La segunda sale del libro: es preferible una imagen menos a un problema de derechos. Depende de la ley aplicable; no es asesoría legal.

Organiza los archivos con nombres estables: `cap01.xhtml`, `cap02.xhtml`, `img/tomate-semillero.jpg`. Un nombre que no cambia evita enlaces rotos.

### Partir de un procesador de texto sin heredar el desorden

La mayoría de textos llegan en un procesador de texto. El camino más corto al EPUB es limpiar el origen antes de convertir, porque todo lo que arregles allí no tendrás que repetirlo.

Aplica estilos de encabezado a todos los títulos y no simules títulos con negrita. Usa listas automáticas en lugar de números escritos a mano. Haz las tablas como tablas con una fila de cabecera marcada como tal. Inserta las notas con la función de notas y no con superíndices manuales. Quita los saltos de línea múltiples que se usan para separar: el espacio lo dará el estilo. Declara el idioma del documento y marca los fragmentos en otra lengua. Revisa que las imágenes estén en línea con el texto, porque las flotantes suelen acabar en lugares inesperados.

Después de convertir, no confíes en que el resultado conserve todo. Abre el EPUB, recorre los documentos y busca lo que la conversión pierde a menudo: clases con nombres raros, párrafos vacíos, estilos repetidos que fijan tamaños o colores, imágenes renombradas y notas sin enlace de regreso. Corrige en el origen cuando sea posible y anota qué se corrige siempre en el archivo convertido, para no olvidarlo en la siguiente versión. Si hay muchos retoques manuales, es señal de que conviene cambiar de herramienta o de plantilla.

### Un calendario realista para un equipo pequeño

No hace falta un gran plan, pero sí uno honesto. Reparte las fases en sesiones con un resultado concreto cada una y deja margen para la segunda vuelta de validación y pruebas, que casi siempre es más larga de lo previsto. Si hay dos personas, una puede preparar contenido y descripciones mientras la otra construye la plantilla y el estilo con un capítulo de prueba. Ese capítulo de prueba, completo de principio a fin, es la mejor inversión inicial: descubre pronto si la conversión rompe tablas, si el lector de pantalla entiende las notas y cuánto tarda cada paso.

Escribe también qué ocurre si te retrasas. Es preferible reducir alcance, por ejemplo dejar fuera un capítulo, que recortar las pruebas. Las pruebas son lo único que permite afirmar algo sobre el libro, y sin ellas el resto es esperanza.

### Construir el paquete

El contenido va en documentos XHTML; el documento del paquete lista todos los archivos en el manifiesto y fija el orden de lectura en el spine; el documento de navegación contiene la tabla de contenido y los landmarks; una hoja CSS da el aspecto; y el contenedor señala dónde está el paquete. Puedes generarlo con un editor como Sigil, desde un procesador de texto con estilos y un conversor, o desde texto marcado con una herramienta de conversión. Sea cual sea la vía, abre el resultado y revísalo: ninguna herramienta adivina qué querías decir.

Los metadatos generales mínimos incluyen identificador único, título, idioma y la fecha de modificación que exige EPUB 3. Añade autoría, descripción y licencia. El identificador no debe cambiar entre correcciones de la misma obra si quieres que los lectores la reconozcan.

### Marcar la estructura

Cada capítulo empieza con un encabezado de primer nivel y sus apartados descienden sin saltos. Las listas son listas, las tablas tienen cabeceras marcadas, las notas tienen su semántica y sus enlaces de ida y vuelta, los términos del glosario están enlazados cuando ayuda, y cada documento declara su idioma. Una palabra en latín lleva marcado su idioma.

El orden de lectura se comprueba leyendo el código en secuencia o con el lector de pantalla: los recuadros laterales deben ir donde tienen sentido, no donde el diseño los dibuja. No uses tablas para maquetar.

La semántica de división de los landmarks permite decir dónde empieza la lectura, dónde está el índice y dónde el glosario. Añádela en el documento de navegación y prueba que cada enlace lleve al sitio correcto.

### Tablas, notas y glosario: los tres puntos de fricción

La tabla de cultivos del ejemplo tiene una fila de cabeceras con cultivo, mes de siembra y mes de cosecha, y una fila por planta. Márcala con celdas de cabecera y un título visible que diga qué contiene. Cuando una tabla necesita cabeceras en filas y columnas, márcalas ambas. Evita celdas combinadas si puedes: el lector de pantalla puede anunciarlas de forma confusa, y la combinación suele indicar que conviene dividir la tabla. Acompaña la tabla con una frase que adelante lo principal: «casi todo se siembra entre marzo y mayo, salvo la acelga, que admite otoño». Esa frase ayuda a todos y es una alternativa de orientación.

Las notas tienen dos sentidos. El lector salta a la nota y debe poder volver exactamente donde estaba. Cada llamada tiene un identificador, y el enlace de regreso apunta a ese identificador y no al inicio del capítulo. Las notas breves pueden ir al final del capítulo; si usas la semántica adecuada, algunos lectores las muestran en ventana emergente. Comprueba ambas cosas: que la ventana funciona donde existe y que, donde no, el salto y el regreso son correctos.

El glosario gana valor si los términos enlazan a su definición la primera vez que aparecen en cada capítulo, no siempre: demasiados enlaces cansan y hacen que un lector de pantalla anuncie «enlace» en cada frase. Márcalo como glosario en la navegación y ofrece un enlace de regreso cuando sea práctico.

### Dar estilo sin estorbar

Usa unidades relativas, márgenes modestos, interlineado cómodo y ningún color de texto fijo que desaparezca en tema oscuro. Evita forzar tamaños y tipografías que anulen la preferencia del lector. Las imágenes tienen un ancho máximo del cien por cien. La tabla de cultivos, si es ancha, se divide o se reorganiza. Los saltos de página se sugieren antes de cada capítulo, sabiendo que no todos los lectores los respetan.

### Describir las imágenes

Para cada imagen decide su función. Las decorativas se marcan como tales y se anuncian como nada. Las informativas llevan una descripción breve que diga lo que aporta en ese lugar. La tabla de cultivos no es una imagen: es una tabla real. Un esquema de riego complejo lleva texto breve y una explicación larga en el cuerpo, disponible para todos.

Registra las descripciones en un documento con la imagen, la función, el texto y quién lo revisó. Ese registro permite revisarlas en bloque y detectar repeticiones, como «foto de planta» en tres sitios.

### La navegación como primer documento de prueba

Antes de escribir metadatos, revisa la navegación a fondo, porque es lo primero que un lector usa y lo primero que falla tras cambiar nombres de archivos. La tabla de contenido debe reflejar la jerarquía real de encabezados, con un nivel suficiente para consultar: en un manual, los apartados importan tanto como los capítulos. Si el libro tiene versión impresa o referencias por página, añade una lista de páginas y declara de dónde salen los números; si no la tiene, no inventes páginas.

Los landmarks señalan la portada, la tabla de contenido y el comienzo del cuerpo. Pruébalos en un lector que los muestre. Luego recorre cada entrada de la tabla de contenido con el teclado, una por una, y anota las que no lleven al título correcto. Es una tarea aburrida y muy rentable: en un libro de cinco capítulos son pocos minutos, y evita la queja más común. Repite la comprobación después de cualquier cambio de nombre de archivo o de identificador.

### Declarar metadatos de accesibilidad

El bloque de metadatos se escribe al final, cuando sabes lo que es cierto. Según la especificación EPUB Accessibility, se requieren modos de acceso, características y peligros, y se recomiendan un resumen y los modos suficientes. Para nuestro libro sería, de forma ilustrativa:

```xml
<meta property="schema:accessMode">textual</meta>
<meta property="schema:accessMode">visual</meta>
<meta property="schema:accessModeSufficient">textual</meta>
<meta property="schema:accessibilityFeature">alternativeText</meta>
<meta property="schema:accessibilityFeature">structuralNavigation</meta>
<meta property="schema:accessibilityFeature">tableOfContents</meta>
<meta property="schema:accessibilityHazard">none</meta>
<meta property="schema:accessibilitySummary">Texto que fluye, con encabezados, tabla de contenido y descripciones de las imágenes informativas. Sin audio ni video.</meta>
```

Cada línea es una afirmación que debes poder defender. «Textual» como modo suficiente significa que se puede comprender el libro solo leyendo texto, incluidas las alternativas de imágenes. Si una figura solo se entiende viéndola, no es cierto. Los valores de los vocabularios se consultan en su documentación vigente.

Si vas a declarar conformidad, la especificación define un patrón para el valor de conformidad que indica la versión de EPUB Accessibility y el nivel de WCAG, y exige indicar quién evaluó. No declares conformidad si no evaluaste todos los criterios que implica: es preferible describir lo que comprobaste.

### Validar

Ejecuta EPUBCheck con su versión anotada. Lee cada mensaje, distingue errores de advertencias y corrige en el origen. Vuelve a validar. No cierres la fase con errores, y decide qué haces con cada advertencia: corregir o justificar.

Después, un comprobador automático de accesibilidad para EPUB, como Ace by DAISY, ayuda a detectar imágenes sin alternativa, problemas de navegación o metadatos ausentes. Lee sus informes como indicios, no como veredicto. Una herramienta automática no sabe si una descripción es correcta, si el orden tiene sentido o si el libro es cómodo.

![Tres niveles de evidencia anidados: validación del formato, comprobación automática de accesibilidad y prueba con personas y lector de pantalla](../../../assets/diagramas/clases/26-21-3.svg)

La figura ordena las tres comprobaciones. La validación responde «¿está bien formado?»; la automática, «¿hay fallos evidentes?»; la prueba de uso, «¿se puede leer?». Cada nivel puede pasar mientras el superior falla. Deja de valer si piensas que la prueba de uso reemplaza a las de abajo: un libro que alguien logra leer puede seguir teniendo errores de formato que lo rechacen en una tienda.

### Leer el informe de EPUBCheck sin perderse

Cuando EPUBCheck devuelve veinte mensajes, el orden importa. Muchos errores son consecuencia de uno solo: un archivo ausente en el manifiesto genera además quejas de enlaces que apuntan a él. Empieza por los errores de estructura del paquete y del contenedor, sigue con los de los documentos de contenido y deja las advertencias para el final. Tras cada tanda de correcciones, vuelve a validar, porque pueden aparecer errores nuevos que antes quedaban ocultos.

Anota cada mensaje con su código, el archivo, la causa y la corrección. Ese registro, además de ser evidencia, te enseña qué errores produce tu herramienta de conversión y permite prevenirlos en la siguiente edición. Para las advertencias, escribe la decisión: «se corrige» o «se acepta porque...», con una razón que no sea «no molesta». Si no entiendes un mensaje, busca su código en la documentación del proyecto antes de ignorarlo.

### Probar con tareas

Define un recorrido de tareas que cubra lo difícil: ir al capítulo tres desde el índice; encontrar el apartado sobre riego; escuchar la descripción de la imagen del semillero; leer la tabla y decir qué se siembra en primavera; abrir una nota y volver; buscar un término en el glosario. Ejecútalo con lector de pantalla, con teclado y con letra grande, en tres lectores distintos. Anota resultado, versión, aparato y fecha.

Si puedes, invita a una persona usuaria de tecnología de apoyo, con consentimiento, tareas claras y compensación justa. Observa sin explicar. La primera vez que alguien se pierde en tu libro aprendes más que con cualquier herramienta.

### Elegir los tres lectores

Tres lectores iguales no prueban tres cosas. Elige al menos uno de escritorio y uno móvil, y si es posible motores o sistemas distintos, porque las diferencias aparecen ahí. Incluye el que probablemente use tu público y uno que permita probar a fondo la accesibilidad. Anota la versión de cada uno y del sistema, porque una actualización puede cambiar el resultado entre la primera y la última prueba.

Con el lector de pantalla, aprende antes los gestos o atajos básicos: leer siguiente, saltar por encabezados, listar enlaces y leer una tabla. Sin ellos, atribuirás al libro problemas que son de manejo. Dedica media hora a un libro que sepas bien construido antes de probar el tuyo; así tendrás una referencia de cómo debe sonar.

Cuando un problema aparece en un solo lector, repite la prueba con un archivo mínimo que contenga solo ese elemento. Si persiste, está en el programa; si desaparece, está en algo de tu libro que interactúa con él.

### Corregir sin romper

![Ciclo de cinco pasos para corregir un fallo: reproducir, localizar la causa, arreglar en el origen, validar y volver a probar las tareas afectadas](../../../assets/diagramas/clases/26-21-2.svg)

El ciclo de la figura evita el hábito de parchear el archivo de salida, que se pierde en la siguiente regeneración. La causa se arregla donde nació: en el texto, en el estilo, en la plantilla o en el dato. Después se valida y se repiten las tareas afectadas y sus vecinas. Deja de valer cuando el origen es del programa de lectura: entonces se documenta y se busca un diseño que no dependa de esa función.

### Priorizar lo que queda

Rara vez se arregla todo a la vez. Ordena los hallazgos según dos preguntas: ¿impide acceder al contenido? y ¿a cuántas personas afecta? Primero, lo que bloquea, como un capítulo que no se abre o una imagen informativa sin descripción. Después, lo que dificulta mucho, como una tabla que se anuncia sin cabeceras. Por último, lo que molesta, como un margen poco cómodo. Un fallo que afecta a pocos pero les impide leer va por delante de una molestia general.

Cada pendiente lleva responsable, fecha prevista y la alternativa mientras tanto. Publicar con pendientes es aceptable si están declarados y si ninguno impide usar el libro; publicar con un bloqueo no lo es, y en ese caso se retrasa la entrega.

### El informe y la trazabilidad

El informe no es un adorno. Contiene: título y versión; alcance; herramientas y versiones; lectores y aparatos; tareas; resultados por tarea; errores y advertencias de la validación y su tratamiento; lo no probado; metadatos declarados; y responsable y fecha. Incluye una tabla de cambios entre versiones.

Guarda el archivo final, las fuentes, los permisos, el registro de descripciones y el informe juntos, con copia de seguridad. Si publicas una corrección, sube una versión con fecha y repite las pruebas que correspondan.

### Declaración de uso de IA

Si usaste IA para sugerir descripciones, corregir texto, generar código o imágenes, decláralo con la plantilla del repositorio: qué herramienta, para qué tarea, qué revisó una persona y qué no. La IA puede inventar detalles de una foto o describir lo que no está. La revisión humana es obligatoria, y en el proyecto es parte del criterio de aceptación. No subas a servicios externos material inédito o datos personales sin autorización.

### Entregar pensando en quien recibe

La carpeta de entrega debe poder abrirla alguien que no estuvo en el proyecto. Incluye un archivo breve de lectura inicial que diga qué es cada cosa: el EPUB final y su versión, el informe de pruebas, el registro de descripciones, los permisos y la declaración de IA. Usa nombres claros y sin fechas ambiguas, por ejemplo `huertos-v1.0.epub`. Añade cómo reportar un problema, con un canal accesible.

Comprueba la carpeta copiándola a otro equipo y abriendo el EPUB desde allí. Parece una precaución excesiva hasta que descubres que un archivo quedó enlazado a una carpeta de tu ordenador o que la versión entregada no era la última validada. Una comprobación de cinco minutos protege todo el trabajo anterior y permite que otra persona continúe el libro sin adivinar.

### Cuando algo no cumple

No todo proyecto llega a cumplirlo todo. Si un punto no se puede resolver, se declara: qué falta, por qué, a quién afecta, qué alternativa existe y cuándo se revisará. Un proyecto con un punto pendiente y bien declarado vale más que uno que lo oculta. Lo que no puedes hacer es marcarlo como aprobado.

## Ejemplo guiado

### Caso: el manual de huertos

Todo es ficticio. Valentina escribe la hoja de alcance: cinco capítulos, ocho imágenes, una tabla, seis notas, un glosario, licencia abierta, sin audio. Criterio de aceptación copiado del proyecto.

**Fase de contenido.** El grupo cierra el texto un lunes. Una foto sin licencia se reemplaza por un dibujo de Claudio Gil, un vecino inventado, con permiso escrito.

**Fase de estructura.** En el origen, los títulos estaban hechos con negrita y tamaño mayor. Se cambian a estilos de encabezado. Antes y después en el código:

> Antes: `<p class="titulo">Riego</p>`
>
> Después: `<h2>Riego</h2>`

**Fase de estilo.** La tabla de seis columnas se corta en el teléfono. Se divide en dos tablas por temporada.

**Fase de descripciones.** Primera versión de la imagen del semillero: «Foto de un semillero». Revisada: «Semillero de tomate con dos hojas verdaderas en cada maceta: momento de trasplantar». La segunda dice por qué está ahí la foto.

**Fase de validación.** El primer informe de EPUBCheck, ficticio, muestra dos errores: un identificador duplicado en dos capítulos y un archivo referenciado que no figura en el manifiesto. Se corrigen en el origen y la segunda validación no muestra errores, con una advertencia que se justifica por escrito.

**Fase de pruebas.** El lector de pantalla de la autora anuncia la nota pero, al volver, salta al principio del capítulo. Se revisan los enlaces: el enlace de regreso apuntaba al encabezado. Se corrige. En el tercer lector, el glosario funciona pero las notas no se abren en ventana; se documenta como comportamiento del programa.

El informe de resultados, inventado, resume:

| Tarea | Lector A | Lector B | Lector C |
| --- | --- | --- | --- |
| Ir al capítulo 3 | Correcto | Correcto | Correcto |
| Leer la tabla | Correcto | Correcto | Cabeceras no anunciadas |
| Nota y regreso | Correcto tras cambio | Correcto | Sin ventana emergente |
| Descripción de imagen | Correcta | Correcta | Correcta |

El problema de las cabeceras en el lector C queda como pendiente: se documenta, se prueba un marcado alternativo y, si no mejora, se avisa en la ficha.

**Fase de entrega.** La nota final del informe: «Validado sin errores con la versión de EPUBCheck indicada. Probado en tres lectores; una limitación documentada en uno. No se declara conformidad formal porque no se evaluaron todos los criterios; sí se describen las características comprobadas».

### Segundo caso: cuando la persona usuaria encuentra algo nuevo

Carolina Ibáñez, voluntaria inventada que usa lector de pantalla a diario, prueba el manual con la tarea «di qué se siembra en primavera». La tabla pasa la validación, el comprobador automático no la señala y en la prueba de Valentina funcionó. Carolina tarda cinco minutos porque la tabla, dividida en dos, se llama «Tabla» las dos veces y no sabe cuál es cuál. La corrección es un título distinto para cada una, «Siembra de primavera y verano» y «Siembra de otoño e invierno». Tres líneas de cambio y un problema que ninguna herramienta habría detectado.

Valentina agradece, registra el hallazgo, corrige en el origen, valida y repite la tarea. En el informe aparece con la forma: hallazgo, evidencia (lo que se oyó), causa, cambio y resultado de la repetición.

### Segunda revisión: los metadatos

Una integrante propone añadir «MathML» y «ttsMarkup» porque «suena completo». Valentina pregunta qué fórmulas hay. Ninguna. Se eliminan ambos. La regla: cada valor apunta a algo comprobable en el libro.

### Tercer momento: el cambio de última hora

La víspera de la entrega, un vecino pide añadir un párrafo sobre plagas con una foto. Valentina acepta solo con la condición de repetir las comprobaciones que toca. Añade el texto en el origen, incorpora la imagen con su licencia, redacta su descripción, regenera, valida y abre el capítulo en los tres lectores. Descubre que la conversión ha perdido el idioma marcado en un nombre científico de otro capítulo, porque al regenerar se aplicó una plantilla antigua. Lo corrige y revisa de nuevo los metadatos. El episodio deja una regla en su informe: «ningún cambio se entrega sin validar y sin repetir las tareas vecinas». La regresión apareció lejos de lo que se había tocado, que es exactamente por lo que se vuelve a probar.

## Práctica

Duración: entre ocho y doce horas repartidas. Materiales: un texto breve propio o de licencia abierta (cuatro a seis capítulos, imágenes, una tabla, notas), un editor de EPUB o un conversor, EPUBCheck, un comprobador automático, un lector de pantalla y tres aplicaciones de lectura.

1. **Alcance (45 minutos).** `alcance.md` con contenido, exclusiones, criterio de aceptación, responsables y fechas.
2. **Contenido y derechos (60 minutos).** Texto cerrado y `permisos.md`.
3. **Estructura y estilo (3 horas).** Capítulos, navegación, glosario, CSS. Primera validación.
4. **Imágenes y metadatos (90 minutos).** `descripciones.md` y bloque de metadatos.
5. **Validación y corrección (90 minutos).** Guarda el primer y el último informe de EPUBCheck.
6. **Pruebas (2 horas).** Tareas en tres lectores y con lector de pantalla. Entrega `informe-pruebas.md`.
7. **Cierre (45 minutos).** `declaracion-ia.md`, carpeta `entrega/` con el EPUB final y la lista de verificación firmada.

## Ejercicios

**1. Criterios verificables.** Reescribe tres criterios vagos («se ve bien», «es accesible», «está correcto») como tareas con resultado. *Criterio:* cada uno se puede ejecutar por otra persona. *Pista:* añade qué, dónde, con qué y qué esperas.

**2. Puertas.** Define la condición de salida de cada fase. *Criterio:* ninguna es subjetiva. *Solución orientativa:* «texto cerrado: nadie cambia sin registrar».

**3. Error en el origen.** Un enlace de nota falla tras regenerar. Describe cómo corregirlo sin perderlo. *Criterio:* el arreglo queda en la fuente. *Pista:* parchear la salida no sirve.

**4. Metadatos.** Para un libro con imágenes sin descripción en dos capítulos, redacta el bloque honesto. *Criterio:* no declara lo que falta y el resumen lo dice.

**5. Informe mínimo.** Con cinco hallazgos inventados, redacta la sección de resultados. *Criterio:* cada hallazgo con evidencia y acción.

**6. Revisión cruzada.** Intercambia tu EPUB con otra persona o revísalo tras una pausa de un día con la lista. *Criterio:* al menos tres observaciones nuevas, o la razón por la que no las hubo.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Los arreglos desaparecen | Se editó la salida y se regeneró | Corregir en la fuente |
| Metadatos que no coinciden | Se escribieron al principio y no se actualizaron | Escribirlos al final y revisarlos tras cambios |
| Cero errores y libro incómodo | Se probó solo el formato | Añadir pruebas de uso |
| Texto alternativo genérico | Se completó por cumplir | Describir la función y revisar en bloque |
| Alcance que crece | No se fijó antes | Anotar ideas para otra edición |
| Fuente incrustada sin licencia | Se supuso permiso | Verificar la licencia y guardar prueba |
| Informe sin versiones | Prisa | Registrar herramientas y fechas |

El error más grave es declarar un resultado que no se obtuvo, sea «validado» o «accesible». El segundo, no poder repetir las pruebas: sin versiones y tareas, el informe es una opinión.

## Autoevaluación

**1. ¿Qué incluye el criterio de aceptación del proyecto?**

<details><summary>Respuesta</summary>

EPUBCheck sin errores, recorrido de tareas con lector de pantalla, funcionamiento en tres lectores, metadatos veraces, informe y declaración de IA.

</details>

**2. ¿Por qué corregir en el origen?**

<details><summary>Respuesta</summary>

Porque la salida se regenera y un parche se perdería, y porque así la causa queda resuelta.

</details>

**3. ¿Qué no detecta un comprobador automático?**

<details><summary>Respuesta</summary>

Si las descripciones son correctas, si el orden tiene sentido y si el libro es usable.

</details>

**4. ¿Cuándo es cierto el modo suficiente textual?**

<details><summary>Respuesta</summary>

Cuando el contenido se comprende solo con texto, incluidas las alternativas de las imágenes.

</details>

**5. ¿Por qué no declarar conformidad formal en el ejemplo?**

<details><summary>Respuesta</summary>

Porque no se evaluaron todos los criterios que implica; se describieron las características comprobadas.

</details>

**6. ¿Qué es una puerta de fase?**

<details><summary>Respuesta</summary>

Una condición verificable que debe cumplirse antes de pasar a la siguiente fase.

</details>

**7. ¿Qué debe decir la declaración de IA?**

<details><summary>Respuesta</summary>

Herramienta, tarea, qué revisó una persona y qué no, sin atribuir a la IA el papel de fuente.

</details>

**8. ¿Qué haces con un fallo que es del lector y no de tu archivo?**

<details><summary>Respuesta</summary>

Documentarlo, intentar un diseño que no dependa de la función, avisar al lector y, si procede, informar al proveedor.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Alcance | scope | Lo que el proyecto incluye y excluye |
| Criterio de aceptación | acceptance criterion | Condición comprobable para dar por terminado |
| Puerta de fase | phase gate | Condición para pasar a la siguiente fase |
| Fuente única | single source | Origen desde el que se genera el libro |
| Trazabilidad | traceability | Posibilidad de saber qué cambió, cuándo y por qué |
| Manifiesto | manifest | Lista de los archivos de la publicación |
| Spine | spine | Orden de lectura de los documentos |
| Modo de acceso suficiente | access mode sufficient | Combinación de modos con la que se comprende todo |
| Regresión | regression | Fallo nuevo en algo que antes funcionaba |

## Evidencia y criterio de aceptación

El artefacto es el EPUB 3 validado con informe de pruebas, metadatos de accesibilidad y declaración de IA.

Lista de verificación:

- `alcance.md` y `permisos.md` completos.
- EPUB con navegación, landmarks, CSS, imágenes descritas y metadatos generales y de accesibilidad.
- EPUBCheck sin errores, con versión y advertencias justificadas.
- Informe automático revisado.
- Recorrido de tareas con lector de pantalla y en tres lectores, con versiones y fechas.
- Metadatos coherentes con lo probado.
- Pendientes declarados con plan.
- Declaración de uso de IA.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Errores de validación, sin pruebas o metadatos inventados |
| Suficiente | Cumple el criterio de aceptación con informe completo |
| Sólido | Además, prueba con persona usuaria, pendientes priorizados y proceso repetible |

## Límites

El proyecto es un libro breve: un catálogo entero requiere plantillas, automatización y control de calidad a otra escala. No cubrimos diseño fijo, audio ni interacción, que tienen sus propias exigencias. Las versiones de EPUB, EPUB Accessibility, WCAG y las herramientas cambian; verifica las vigentes.

Superar las pruebas no certifica cumplimiento legal: eso depende de la ley aplicable y no es asesoría legal. Ética: compensa a quienes prueban, pide consentimiento y protege sus datos. Derechos: respeta las licencias de cada componente y conserva la prueba. Uso de IA: declarar y revisar. Accesibilidad: tu informe también debe ser accesible.

### ¿Puedo usar un solo lector de pantalla?

Para aprender, sí, y declarándolo. Para afirmar más, amplía a otros sistemas y personas.

### ¿Qué hago si no tengo acceso a una persona usuaria?

Haz la prueba tú con método, declara esa limitación y planifica buscarla. No escribas que se probó con usuarios si no ocurrió.

### ¿Cuántas versiones debo guardar?

Al menos la primera entregada, cada versión publicada y la que está en trabajo, con una nota de cambios. Sin ellas no podrás saber si un fallo lo introdujo tu último cambio.

### ¿Se puede añadir una imagen después de la entrega?

Sí, pero vuelve a hacer el recorrido afectado: descripción, manifiesto, orden de lectura, validación y metadatos. Un cambio pequeño puede invalidar una afirmación de los metadatos.

## Fuentes

- W3C, EPUB 3.3. Qué respalda: paquete, manifiesto, spine, navegación y metadatos. (oficial, consultada el 2026-12-26)
- W3C, EPUB Accessibility 1.1. Qué respalda: metadatos requeridos y recomendados y declaración de conformidad. (oficial, consultada el 2026-12-26)
- W3C, EPUBCheck, documentación del proyecto. Qué respalda: validación de formato. (sugerida, no consultada en esta versión)
- DAISY Consortium, Ace by DAISY. Qué respalda: comprobación automática de accesibilidad de EPUB. (sugerida, no consultada en esta versión)
- W3C, Web Content Accessibility Guidelines. Qué respalda: criterios de accesibilidad de referencia. (sugerida, no consultada en esta versión)
- Sigil, documentación del editor. Qué respalda: edición directa de EPUB. (sugerida, no consultada en esta versión)

## Conexiones y siguiente paso

Reúne «EPUB: estructura y paquete», «Validación con EPUBCheck», «Texto alternativo y descripciones de imágenes» y «Metadatos de accesibilidad», y se apoya en «Navegación, tabla de contenido y landmarks» y «Lectores de pantalla y pruebas con usuarios».

La última clase del bloque, «Auditoría de accesibilidad de un libro existente», invierte la posición: en lugar de construir, examinarás un libro ajeno y dirás con rigor qué está comprobado y qué no.

---

<div align="center">

**[← Clase 26.20](../../26/20/README.md) · [📘 Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.22 →](../../26/22/README.md)**

[⏮ Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [Bloque 27 ⏭](../../../partes/27-metadatos-identificadores-y-descubribilidad.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
