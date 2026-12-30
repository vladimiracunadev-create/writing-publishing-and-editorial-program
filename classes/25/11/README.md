<div align="center">

# 📗 Clase 25.11 — Reedsy Studio

**Bloque 25 · Software y producción editorial · clase 11 de 29**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 25.10](../../25/10/README.md) · [📘 Bloque 25](../../../partes/25-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 25.12 →](../../25/12/README.md)**

[⏮ Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [Bloque 26 ⏭](../../../partes/26-tipografia-diseno-y-produccion-fisica.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Jefe/a de proyectos editoriales](../../../roles/jefe-proyectos-editoriales.md) · [Diseñador/a editorial y maquetador/a](../../../roles/disenador-editorial-maquetador.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Director/a de audiolibro y productor/a de audio](../../../roles/director-produccion-audio.md)

## Antes de empezar

En las clases anteriores pasaste de procesadores a herramientas de texto plano: Markdown, Pandoc, LaTeX y Git. Ganaste control y pagaste con aprendizaje. Esta clase mira hacia el otro extremo: un entorno en línea, pensado para producir libros, donde escribes en el navegador, ordenas las partes, eliges un estilo y descargas los archivos. Traes de «Elegir herramientas: criterios y flujo de trabajo» el método para juzgarlo, y de «Pandoc y conversión de formatos» la costumbre de no creer en ninguna salida sin abrirla.

Reedsy Studio es el editor en línea de Reedsy, una empresa que además mantiene un mercado de profesionales editoriales, como correctores y diseñadores. El editor se conoció antes con otro nombre, como editor de libros de Reedsy. Combina escritura, organización por capítulos, un formato guiado y exportación a formatos de libro.

Una advertencia que gobierna toda la clase: las funciones, las plantillas, los límites y las condiciones de un servicio comercial cambian, y no se consultaron para esta versión. Lo que se describe aquí es el tipo de herramienta y la manera de evaluarla. Cada afirmación concreta sobre lo que hoy permite debes comprobarla en su sitio oficial y dentro de la propia aplicación, anotando la fecha.

El caso conductor es ficticio. Nicanora Valdivia terminó una colección de cuentos breves y quiere un EPUB para enviarlo a lectores y un PDF para imprimir unos ejemplares. No quiere aprender órdenes ni pagar un programa antes de saber si le sirve. Vas a producir un libro de prueba exportado a EPUB y PDF, con una nota de los límites que detectaste.

## Resultados de aprendizaje

Al finalizar podrás:

1. Describir qué resuelve un editor de libros en línea y qué deja fuera.
2. Preparar un manuscrito para importarlo con estructura limpia.
3. Organizar preliminares, cuerpo y finales y explicar la función de cada parte.
4. Exportar a EPUB y PDF y revisar cada archivo según su destino.
5. Detectar y documentar límites de personalización mediante pruebas con casos difíciles.
6. Evaluar riesgos de dependencia: cuenta, conexión, condiciones, datos y salida.
7. Recomendar o descartar la herramienta para un proyecto concreto, con fecha y evidencia.

## Por qué importa

El problema auténtico es la distancia entre tener un manuscrito y tener un libro. Muchas personas escriben bien y se atascan en la página de derechos, los márgenes, la tabla de contenido o el archivo digital. Un editor guiado promete acortar esa distancia. Puede cumplirlo para muchos libros y fallar justo en el tuyo.

La pregunta útil no es si la herramienta es buena, sino si el resultado que produce es aceptable para tu libro, tu lector y tu canal de publicación. Eso solo se sabe probando con tu material, incluidas sus partes más incómodas.

| Tema | Mecanismo | Por qué importa |
|---|---|---|
| Editor en el navegador | El trabajo se guarda en servidores del proveedor | Comodidad y dependencia van juntas |
| Importación | Traduce tu archivo a la estructura interna | Lo que no entienda se altera |
| Partes del libro | Preliminares, capítulos, finales | Ordenan la lectura y la navegación |
| Plantillas de estilo | Decisiones de diseño ya tomadas | Rapidez a cambio de libertad |
| Exportación | Genera EPUB y PDF | Son productos distintos que se revisan distinto |
| Salida del servicio | Lo que puedes descargar | Define cuánto te costará cambiar |

## La idea, paso a paso

### Qué es un editor de libros en línea

Un editor de libros en línea es una aplicación que funciona en el navegador y que entiende la forma de un libro. A diferencia de un procesador de uso general, que te ofrece una página en blanco y cientos de funciones, te propone una estructura: capítulos en una lista, lugares para la portadilla o los agradecimientos, un conjunto reducido de elementos de texto y unos estilos entre los que elegir.

Esa reducción es su virtud y su límite. Hay menos maneras de estropear el formato porque hay menos maneras de dar formato. No puedes llenar el manuscrito de veinte fuentes. Tampoco puedes, si la aplicación no lo previó, colocar una ilustración que envuelva el texto de una forma particular o diseñar una apertura de capítulo que no esté entre las ofrecidas.

Entiéndelo como un taller con pocas herramientas bien elegidas. Para hacer una estantería sencilla es ideal. Para tallar un mueble a medida, no.

### Qué no es

Conviene separar el editor de tres cosas con las que se confunde. No es una editorial: que el archivo salga de una plataforma no significa que alguien haya aceptado, corregido o distribuido tu libro. No es una tienda: producir un EPUB no lo pone a la venta en ningún sitio; para eso hay que darlo de alta en un canal, con sus propias condiciones. Y no es un servicio de corrección: el texto sale tan bien escrito como entró.

Tampoco conviene confundir el editor con el mercado de profesionales de la misma empresa. Puedes usar uno sin el otro. Si contratas a alguien, el acuerdo, el alcance y los plazos se discuten como en cualquier encargo, y lo que ofrezca la plataforma como intermediaria, incluidas sus comisiones o garantías, hay que leerlo en sus condiciones vigentes.

Esta distinción importa porque la comodidad de un entorno integrado puede dar la sensación de que todo el proceso está cubierto. Un autor que exporta sus archivos todavía tiene pendiente la corrección, la cubierta, los identificadores cuando correspondan, los metadatos comerciales, el precio y la difusión.

### La cuenta y lo que implica

Para usar un servicio así creas una cuenta. Antes de hacerlo lee las condiciones de uso y la política de privacidad. Busca respuestas a preguntas concretas: ¿quién conserva los derechos sobre lo que subes?, ¿pueden usar tu texto para algún fin además de prestarte el servicio?, ¿qué pasa con tus libros si cierras la cuenta o si el servicio deja de ofrecerse?, ¿dónde se guardan los datos? Las respuestas cambian, y no se consultaron para esta versión. Guarda la fecha y, si puedes, una copia de lo que leíste.

Usa una contraseña única y, si se ofrece, un segundo factor de verificación. Tu manuscrito inédito vive detrás de ese acceso. Quien pierde el correo asociado puede perder también la puerta de entrada.

![Cuatro capas anidadas de dependencia al usar un servicio web: conexión, cuenta, condiciones del proveedor y formatos de salida](../../../assets/diagramas/clases/25-11-3.svg)

La figura ordena las dependencias desde la más inmediata a la que más pesa a largo plazo. La conexión puede fallar un rato; las condiciones pueden cambiar para siempre; y los formatos de salida deciden cuánto te costaría marcharte. El esquema no mide la probabilidad de cada fallo: te sirve para preguntar, capa por capa, qué harías.

### Preparar el manuscrito antes de importar

La importación traduce tu archivo a la estructura de la aplicación. Como toda traducción, funciona mejor cuanto más claro es el original. Antes de subir nada:

Usa estilos de título reales para cada capítulo, y ningún título hecho a base de negrita grande. Quita las líneas vacías usadas para empujar texto, las tabulaciones de sangría y los espacios dobles. Acepta o rechaza los cambios registrados y resuelve los comentarios, porque no sabes cómo los tratará. Convierte en notas reales las que escribiste a mano. Marca las separaciones de escena de una sola manera. Y guarda una copia intacta.

Después de importar, no des nada por hecho. Cuenta los capítulos, mira el primero y el último párrafo de cada uno, busca una cursiva que sabes que existe, una nota, una raya de diálogo, unas comillas angulares. Los fallos de importación son silenciosos: nadie te avisa de que un párrafo se unió a otro.

### Los elementos del texto corriente

Dentro de un capítulo, un editor de este tipo trabaja con un repertorio cerrado: párrafos, subtítulos de algunos niveles, citas, listas, notas, imágenes, separadores de escena, cursivas y negritas. Antes de escribir mucho, averigua cuál es el repertorio en la versión que tienes, porque determina cómo debes resolver cada necesidad de tu texto.

Para cada función de tu libro pregunta qué elemento la representa. Una carta dentro de un cuento puede ser una cita en bloque. Un mensaje de teléfono quizá también, y entonces cartas y mensajes se verán iguales. Si la diferencia importa para entender la historia, resuélvela en el texto, con una línea que presente cada una, en lugar de confiar en un matiz visual que no puedes crear.

Las notas tienen su propia complicación. En papel pueden ir al pie o al final del capítulo; en digital suelen convertirse en enlaces. Comprueba dónde las coloca la herramienta en cada salida y si puedes elegir. En un libro con muchas notas largas, esa decisión cambia la experiencia de lectura.

Las imágenes piden tres comprobaciones: que la resolución baste para imprimir al tamaño elegido, que puedas escribir texto alternativo y que su posición sea razonable en ambos formatos. Si la aplicación no deja describirlas, anótalo como límite de accesibilidad, no como detalle.

### La anatomía del libro dentro del editor

Un libro tiene tres zonas. Los preliminares van antes del texto: portadilla, página de derechos, dedicatoria, epígrafe, prólogo. El cuerpo son los capítulos o relatos. Los finales van después: agradecimientos, nota sobre el autor, otras obras.

La herramienta suele ofrecer plantillas para varias de esas piezas. No incluyas una porque existe. Cada página antes del primer cuento es una página que el lector debe pasar, y en la versión digital las muestras de lectura que ofrecen algunas tiendas pueden gastarse en preliminares. Coloca delante lo necesario y lleva al final lo que puede esperar.

La página de derechos merece atención. Una plantilla puede sugerir fórmulas genéricas. Lo que debe decir tu página, y qué identificadores o menciones se exigen, depende del país, del canal y de tu situación; no es asesoría legal y conviene verificarlo. Nunca inventes un número de identificación ni copies el de otro libro.

### Escribir dentro o pegar al final

Puedes usar el editor como lugar de escritura desde el primer borrador o solo como paso final para dar forma. Escribir dentro te ahorra una conversión y hace visible la estructura desde el principio. Pasar el texto al final te deja escribir con la herramienta que prefieras, a costa de una importación y de dos lugares donde el texto existe.

Lo importante es que en cada momento haya un solo maestro. Si tras importar corriges una errata en el editor, ese es ahora el original; si la corriges en el documento del que partiste, tendrás que volver a importar y repetir ajustes. Decide cuándo cambia el mando y anótalo.

Algunos editores en línea ofrecen invitar a colaboradores y registrar cambios. Comprueba qué permisos puedes dar, qué ve la persona invitada y si conserva acceso después. Pregunta también a tu correctora si quiere trabajar allí; obligar a alguien a aprender una herramienta para una sola revisión suele salir caro.

### Estilos y plantillas

En lugar de definir cada estilo, eliges un conjunto que determina tipografía, apertura de capítulo, separadores y otros detalles, con algunas variantes. El trabajo de diseño ya está hecho, y eso evita los desastres habituales del principiante.

Juzga una plantilla leyendo, no mirando la miniatura. Exporta y lee tres páginas seguidas. ¿Se cansan los ojos? ¿Las rayas de diálogo quedan bien? ¿Los títulos largos de tus cuentos se parten en un sitio feo? ¿Los versos del cuarto relato conservan sus cortes? Una plantilla elegante con un título corto puede fallar con uno de doce palabras.

Recuerda además que el aspecto elegido no se comporta igual en los dos formatos. En PDF es fijo. En EPUB la aplicación de lectura puede cambiar la fuente, el tamaño y los márgenes según las preferencias del lector. No prometas a nadie que su pantalla se verá como tu vista previa.

### Metadatos

Los metadatos son los datos que identifican el libro: título, subtítulo, autoría, idioma, editorial o sello si lo hay, identificador cuando corresponda, descripción. En el archivo digital sirven para que la aplicación de lectura lo muestre correctamente en la biblioteca y para que las tecnologías de apoyo pronuncien bien. Comprueba qué campos te deja rellenar el editor y ábrelo después en un lector para ver qué aparece.

Los metadatos del archivo no son los de la ficha de la tienda, aunque deban coincidir. Si el título del EPUB dice una cosa y el catálogo otra, el lector lo nota y algunos canales pueden reclamarlo. Mantén una ficha única fuera de la herramienta con los datos oficiales del libro y cópialos desde allí a todos los sitios. Cuando cambie el subtítulo, sabrás qué actualizar.

### Exportar: dos productos distintos

El EPUB es reajustable. El texto fluye y no hay páginas fijas. Lo que importa es la estructura: capítulos separados, índice que funcione, idioma declarado, metadatos, imágenes con descripción, notas que enlacen. El PDF para imprimir es un conjunto de páginas fijas. Importan el tamaño final, los márgenes, incluido el interior que se traga la encuadernación, los encabezados, la numeración, las líneas sueltas al principio o al final de página y las fuentes incrustadas.

Antes de exportar el PDF hay que elegir el tamaño del libro, y esa elección depende de quién lo vaya a imprimir. Las imprentas y los servicios de impresión bajo demanda publican medidas, márgenes mínimos según el número de páginas y requisitos de archivo. Esas especificaciones cambian, no se consultaron para esta versión y debes revisarlas en la fuente oficial, anotando la fecha, antes de generar el archivo definitivo. Si la aplicación no ofrece el tamaño que necesitas, has encontrado un límite decisivo.

La portada suele ser un archivo aparte, sobre todo en impresión, donde cubierta, lomo y contracubierta forman una pieza cuyo ancho de lomo depende de las páginas y del papel. No des por hecho que el editor de interiores la resuelve.

### Revisar la salida

Para el EPUB, ábrelo en al menos dos aplicaciones distintas y, si puedes, en un dispositivo físico. Usa el índice, sigue las notas y vuelve, aumenta mucho la letra, activa el modo oscuro. Pásalo por EPUBCheck o por el validador que tengas. Una revisión de accesibilidad básica incluye escuchar una parte con un lector de pantalla y comprobar que los títulos se anuncian como títulos.

Para el PDF, pasa todas las páginas a doble página, que es como se verá el libro abierto. Busca capítulos que empiezan donde no esperas, páginas casi vacías, una línea aislada al final de un cuento, guiones repetidos en líneas seguidas, ríos de espacio en texto justificado. Imprime una decena de páginas a tamaño real y, antes de una tirada, pide una prueba física. La pantalla engaña sobre el tamaño de la letra y los márgenes.

### Probar los límites a propósito

![Secuencia de seis pasos para evaluar un editor en línea con un libro de prueba, desde los requisitos hasta la decisión documentada](../../../assets/diagramas/clases/25-11-1.svg)

La secuencia convierte una impresión vaga en una evaluación. Su corazón es el material de prueba: incluye lo que más probablemente falle. El último paso exige una vía de salida, porque adoptar sin saber cómo marcharse es aceptar un riesgo a ciegas. El diagrama no dice cuánto probar; un libro sencillo pide menos que uno con tablas y fórmulas.

Construye un texto de tortura: un título muy largo, un poema con sangrías escalonadas, una tabla, una imagen apaisada, una nota muy extensa, una cita dentro de otra, palabras en otra escritura, una escena separada por un signo propio. Anota para cada elemento si se puede crear, cómo se ve en EPUB y cómo en PDF. Un «no se puede» es un resultado tan valioso como un «funciona».

Distingue tres tipos de límite. El que puedes aceptar, como no elegir el adorno del separador. El que puedes rodear sin engañar al formato, como convertir una tabla en una lista clara. Y el que rompe el proyecto, como un poema cuya disposición es parte de su sentido y que se deshace. Ante el último, no fuerces con espacios repetidos: cambia de herramienta.

### Trabajar en línea sin sustos

Que la aplicación guarde sola no significa que no puedas perder trabajo. Antes de cerrar, confirma que el indicador de guardado, si lo hay, terminó. No edites el mismo libro en dos pestañas o en dos equipos a la vez sin saber cómo lo resuelve el servicio. Con conexión inestable, evita reescrituras largas directamente en el navegador.

Ten un punto de retorno antes de cada cambio grande. Si la herramienta ofrece historial o versiones, pruébalo con un cambio sin importancia para entender qué recupera; si no lo ofrece o no lo entiendes, descarga una copia antes de reorganizar. La pregunta que trajiste de la clase de Git sigue siendo la buena: si algo sale mal, ¿cómo vuelvo atrás? Respóndela con una prueba y no con una suposición.

Cuida también el equipo que usas. En un ordenador compartido, cierra la sesión y no dejes guardada la contraseña. Un manuscrito inédito abierto en un navegador ajeno queda a disposición de quien venga después.

### La salida: llevarte tu libro

Antes de depender de un servicio, comprueba qué puedes descargar. El EPUB y el PDF son productos terminados. Lo que necesitas para seguir trabajando en otra parte es un formato editable. Verifica si la aplicación permite exportar a un documento de procesador u otro formato editable, y prueba esa exportación ahora, no el día que la necesites.

Si no hubiera una vía cómoda, un EPUB puede convertirse con herramientas como Pandoc a texto estructurado, con pérdidas que habrá que limpiar. Es una salida de emergencia, no un plan. El plan es conservar tus propias copias: el manuscrito que importaste, las correcciones posteriores exportadas en formato editable y cada archivo que publicaste, con nombre y fecha.

### Precio y modelo de negocio

Pregunta siempre de dónde sale el dinero. Un servicio puede ser gratuito en lo básico y cobrar por funciones adicionales, puede ofrecer servicios de terceros desde la propia plataforma, o cambiar de modelo. Nada de eso es bueno o malo en sí. Influye en lo que verás recomendado y en lo que puede cambiar mañana. No se consultaron precios ni planes para esta versión: revísalos y anota la fecha.

Si el proveedor conecta con profesionales, evalúalos como evaluarías a cualquier otro: experiencia verificable, muestra de trabajo, alcance, plazos y condiciones por escrito. Que aparezcan en un catálogo no sustituye tu criterio.

### Cuándo conviene y cuándo no

![Cuatro cuadrantes que cruzan libro de estructura sencilla o compleja con necesidad baja o alta de personalizar el diseño](../../../assets/diagramas/clases/25-11-2.svg)

La matriz sirve para situar tu libro antes de invertir horas. La mayoría de las novelas y colecciones de cuentos sin ilustraciones caen en el primer cuadrante. Los manuales con figuras y tablas, los libros ilustrados y la poesía visual tiran hacia los otros. Los cuadrantes son una orientación: la única confirmación es la prueba, porque una aplicación puede haber añadido o retirado funciones desde que alguien la describió.

Conviene, además, cuando trabajas solo o con pocas personas, quieres un resultado digno sin aprender maquetación y aceptas alojar tu texto en un servicio. No conviene si necesitas trabajar sin conexión, si tu contrato o tu material impiden subirlo a terceros, si el diseño es parte del libro o si tu editorial ya tiene un flujo establecido.

### Comparar con justicia

Una evaluación solo dice algo si tiene con qué compararse. Si tienes dudas, haz la misma prueba con otra vía que ya conozcas, por ejemplo tu procesador de texto o una conversión con Pandoc, usando el mismo material y la misma lista de requisitos. Mide tres cosas: cuánto tardaste hasta obtener un archivo aceptable, cuántos requisitos quedaron sin cumplir y cuánto te costaría aplicar una corrección de última hora. La tercera suele decidir más que la primera, porque las correcciones siempre llegan.

Escribe el resultado aunque confirme lo que ya pensabas, e incluye lo que no probaste. Una recomendación honrada dice hasta dónde llega: «sirve para esta colección, en la versión probada en tal fecha; no la he probado con tablas».

## Ejemplo guiado

El material es ficticio. Las observaciones sobre la aplicación son hipotéticas y sirven para mostrar el método; no describen el comportamiento actual de Reedsy Studio.

### La colección de Nicanora

Nicanora tiene nueve cuentos en un documento. Antes de importar escribe sus requisitos: índice de cuentos, rayas de diálogo, un cuento con forma de cartas, un poema breve con versos sangrados, EPUB para quince lectores y PDF para una tirada corta.

Limpia el original. Encuentra títulos en negrita, tres líneas vacías antes de cada cuento y diálogos con guion corto. Antes:

```text
EL RELOJ DE MI PADRE (negrita, centrado a mano)


- No lo toques -dijo ella.
```

Después, con estilo de título y raya:

```text
El reloj de mi padre (estilo de título)

—No lo toques —dijo ella.
```

Importa una copia. Cuenta los cuentos: hay ocho. El quinto se unió al cuarto porque su título no llevaba estilo. Lo corrige en el original, vuelve a importar y ahora son nueve. Anota que la corrección se hizo antes de cambiar el maestro.

Reordena dos cuentos, pone delante solo la portadilla y la página de derechos, y lleva los agradecimientos al final. Elige un estilo y exporta.

### La nota de límites

En su prueba hipotética, el poema pierde las sangrías escalonadas en el EPUB; uno de los títulos largos se parte dejando una sola palabra en la segunda línea; el tamaño de impresión que le pidió su imprenta está disponible o no según lo que muestre la aplicación ese día, y ella lo registra como dato a confirmar. Redacta así:

| Elemento | Resultado observado | Tipo de límite | Decisión |
|---|---|---|---|
| Poema con sangrías | Versos alineados a la izquierda en EPUB | Rompe el sentido | Probar imagen con texto alternativo o cambiar de herramienta |
| Título largo | Palabra suelta en la segunda línea | Aceptable o rodeable | Acortar el título solo si el autor quiere |
| Cartas | Se distinguen con cita en bloque | Rodeable | Aceptar |
| Tamaño de impresión | Por confirmar con la imprenta | Potencialmente decisivo | No exportar la versión final hasta saberlo |

Sobre el poema no decide a la ligera. Una imagen conservaría la forma, pero el texto no se podría ampliar ni leer bien con un lector de pantalla si la descripción es pobre. Escribe las dos consecuencias y lo consulta con dos de sus lectores. Termina la nota con la fecha de la prueba, el navegador usado y un párrafo de decisión: usará el editor para el borrador de lectores y decidirá el interior impreso cuando conozca las medidas.

### Segundo caso: la revisión del PDF en papel

Nicanora imprime diez páginas a tamaño real en su impresora de casa y las recorta. En pantalla la letra le parecía amplia; en la mano le parece apretada hacia el lomo cuando dobla dos hojas enfrentadas. No sabe aún cuál es el margen mínimo de su imprenta para ese número de páginas, así que no concluye que esté mal: anota la impresión, pide el requisito y pregunta si la aplicación permite ajustar el margen interior.

También descubre que un cuento termina con una sola línea en la última página. Busca si existe una opción para controlar las líneas sueltas. Si no la encuentra, tiene dos caminos honestos: ajustar mínimamente el texto, con permiso del autor, que en este caso es ella, o aceptar la línea. No mete párrafos vacíos ni cambia espacios para empujarla, porque el mismo texto alimenta el EPUB y el apaño aparecería allí.

Por último compara el índice impreso con las páginas reales. Parece obvio y es una de las comprobaciones que más se omiten. Cualquier cambio posterior, incluso de una línea, obliga a exportar de nuevo y a repetir la revisión de cortes, números e índice. Por eso la prueba definitiva se hace con el texto ya cerrado, y las anteriores sirven para descubrir límites cuando todavía es barato cambiar de herramienta.

## Práctica

**Materiales:** un navegador actualizado, una cuenta creada tras leer las condiciones (o, si no quieres crearla, la misma prueba en un equivalente sin cuenta, declarándolo), un manuscrito de prueba propio de unas dos mil palabras con el texto de tortura, una imagen propia, dos aplicaciones lectoras y un visor de PDF.

**Tiempo orientativo:** dos a tres horas.

1. **Requisitos (15 minutos).** Escribe cinco cosas que tu libro debe cumplir.
2. **Condiciones (20 minutos).** Lee términos y privacidad. Anota respuestas y fecha.
3. **Limpieza e importación (35 minutos).** Prepara el original, impórtalo y comprueba la estructura contra una lista.
4. **Estructura y estilo (25 minutos).** Ordena las partes y elige un estilo.
5. **Exportación (15 minutos).** Genera EPUB y PDF, si las opciones disponibles lo permiten.
6. **Revisión (40 minutos).** Aplica las comprobaciones de cada formato.
7. **Salida (15 minutos).** Intenta obtener un archivo editable y ábrelo.
8. **Informe (15 minutos).** Redacta la nota de límites y tu recomendación.

No subas material de terceros ni inédito sujeto a compromisos de confidencialidad. Usa texto escrito para la prueba.

**Entregables:** «prueba.epub», «prueba.pdf», «limites.md» con tabla, fecha y entorno, y «condiciones.md» con lo que leíste.

## Ejercicios

**1. Requisitos verificables.** Convierte «que quede bonito» en tres requisitos comprobables. *Criterio de aceptación:* cada uno puede contestarse con sí o no mirando el archivo. *Pista:* habla de elementos concretos, como la apertura de capítulo o el índice.

**2. Preparar.** Limpia una página con títulos falsos, tabulaciones y guiones de diálogo. *Criterio:* no queda ninguno de los tres. *Solución comentada:* usa la vista de caracteres ocultos de tu procesador y la búsqueda para localizar guiones al inicio de párrafo; revisa uno a uno.

**3. Control de importación.** Diseña una lista de seis comprobaciones tras importar. *Criterio:* al menos una detecta capítulos unidos y otra pérdida de cursivas. *Pista:* cuenta y muestrea.

**4. Clasificar límites.** Clasifica cuatro límites que encuentres como aceptable, rodeable o decisivo. *Criterio:* cada clasificación cita el efecto sobre el lector. *Solución comentada:* un mismo límite puede ser aceptable en una novela y decisivo en un poemario.

**5. Plan de salida.** Describe qué harías si el servicio cerrara con un mes de aviso. *Criterio:* nombras archivos que descargarías, formato, orden y comprobación. *Pista:* prueba uno de los pasos hoy.

**6. Recomendación.** Asesora a alguien con un recetario fotografiado. *Criterio:* formulas preguntas antes de responder y propones una prueba concreta. *Solución comentada:* preguntaría tamaño, color, disposición de fotos y canal de impresión; probaría dos recetas completas antes de decidir, con la expectativa de que un maquetador resulte más apropiado.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
|---|---|---|
| Capítulos unidos tras importar | Títulos sin estilo en el original | Corregir el original y reimportar antes de ajustar |
| Correcciones que se pierden | Dos maestros a la vez | Declarar dónde se corrige |
| PDF rechazado por la imprenta | Tamaño o márgenes sin comprobar | Consultar especificaciones vigentes antes de exportar |
| Versos o sangrías deshechos | La plantilla no prevé esa disposición | Probar pronto; cambiar de vía |
| Espacios repetidos para colocar texto | Se fuerza el aspecto | Usar el elemento previsto o renunciar |
| No puedes recuperar tu texto editable | No se probó la salida | Exportar y guardar copias desde el inicio |
| Preliminares interminables | Se rellenaron todas las plantillas | Conservar solo lo que sirve al lector |

El error más grave es confundir un archivo que se descarga sin mensajes de error con un libro revisado. La aplicación genera lo que le diste. El segundo es creer una reseña antigua sobre funciones o precio. El tercero es subir sin pensar lo que no es tuyo.

## Autoevaluación

**1. ¿Qué gana y qué pierde un editor guiado?**

<details><summary>Respuesta</summary>

Gana rapidez, consistencia y menos ocasiones de estropear el formato. Pierde libertad para diseños no previstos y añade dependencia del proveedor.

</details>

**2. ¿Por qué limpiar el original antes de importar?**

<details><summary>Respuesta</summary>

Porque la importación traduce la estructura que existe. Títulos falsos, tabulaciones y líneas vacías producen capítulos unidos o formatos erróneos, a menudo sin aviso.

</details>

**3. ¿En qué se diferencia la revisión de un EPUB de la de un PDF de impresión?**

<details><summary>Respuesta</summary>

En el EPUB se revisan estructura, navegación, metadatos y comportamiento al cambiar preferencias; en el PDF, páginas fijas, márgenes, cortes, encabezados y fuentes.

</details>

**4. ¿Qué límite es decisivo?**

<details><summary>Respuesta</summary>

El que destruye algo que forma parte del sentido del libro o impide cumplir un requisito del canal, y no puede resolverse sin falsear la estructura.

</details>

**5. ¿Qué preguntas harías a las condiciones de uso?**

<details><summary>Respuesta</summary>

Derechos sobre lo subido, usos permitidos del texto, conservación y borrado, qué ocurre al cerrar la cuenta o el servicio, y privacidad.

</details>

**6. ¿Por qué anotar la fecha de la prueba?**

<details><summary>Respuesta</summary>

Porque funciones, precios y condiciones cambian. El resultado vale para lo que había ese día.

</details>

**7. ¿El EPUB se verá igual que la vista previa?**

<details><summary>Respuesta</summary>

No necesariamente. La aplicación de lectura y las preferencias del lector pueden cambiar fuente, tamaño y márgenes.

</details>

**8. ¿Qué archivos conservarías fuera del servicio?**

<details><summary>Respuesta</summary>

El original importado, las exportaciones editables tras las correcciones y cada EPUB y PDF publicado, con nombre y fecha.

</details>

## Glosario

| Término | Inglés | Definición |
|---|---|---|
| Editor en línea | web-based editor | Aplicación de escritura que funciona en el navegador |
| Preliminares | front matter | Páginas anteriores al cuerpo del libro |
| Finales | back matter | Páginas posteriores al cuerpo del libro |
| Plantilla de estilo | theme | Conjunto predefinido de decisiones de diseño |
| EPUB reajustable | reflowable EPUB | Libro digital cuyo texto se adapta a la pantalla y preferencias |
| PDF de impresión | print-ready PDF | Archivo de páginas fijas preparado según requisitos de imprenta |
| Margen interior | gutter | Margen del lado de la encuadernación |
| Importación | import | Traducción de un archivo externo a la estructura de la aplicación |
| Dependencia del proveedor | vendor lock-in | Dificultad de cambiar de servicio sin perder trabajo o funciones |
| Prueba física | print proof | Ejemplar impreso de revisión antes de una tirada |

## Evidencia y criterio de aceptación

El artefacto es un libro de prueba exportado a EPUB y PDF con una nota de los límites detectados.

**Lista de verificación:**

- Requisitos escritos antes de probar.
- Estructura comprobada después de importar.
- EPUB abierto en dos aplicaciones y PDF revisado página a página.
- Tabla de límites con tipo y decisión.
- Fecha, navegador y condiciones consultadas.
- Prueba de salida editable, o constancia de que no fue posible.
- Recomendación justificada.

| Nivel | Descripción |
|---|---|
| Insuficiente | Archivos exportados sin revisión ni límites |
| Suficiente | Revisión de ambos formatos y nota con límites concretos |
| Sólido | Además, pruebas difíciles, plan de salida y recomendación ligada a los requisitos |

## Límites

La clase no es un manual de la interfaz ni certifica qué funciones ofrece hoy Reedsy Studio. No compara precios. Las medidas y requisitos de imprentas y tiendas cambian y no se consultaron para esta versión: revísalos en la fuente oficial y anota la fecha antes de producir un archivo final.

Una plantilla no sustituye a un diseñador cuando el libro lo necesita ni a un corrector en ningún caso. Sobre derechos, ten presente las licencias de imágenes y tipografías y la autorización de cualquier texto ajeno; depende de la ley aplicable y esto no es asesoría legal. Si la aplicación ofrece funciones de IA, léelas con cuidado, decide si tu texto puede procesarse así y declara el uso que hagas. Sobre accesibilidad, un archivo generado automáticamente necesita comprobación, en especial los textos alternativos, que solo tú puedes escribir con sentido.

### Preguntas frecuentes

**¿Puedo publicar directamente el archivo exportado?** Depende de la plataforma de destino y de lo que exija en ese momento. Revisa sus requisitos y prueba la carga antes de anunciar fechas.

**¿Necesito el mercado de profesionales para usar el editor?** Son cosas distintas. Puedes evaluar el editor por sí mismo y contratar a quien quieras.

## Fuentes

- Reedsy, sitio oficial y centro de ayuda de Reedsy Studio. Qué respalda: la existencia del editor y sus funciones, que deben comprobarse en el momento. (oficial; verificada: https://reedsy.com/studio/; consultada el 2026-12-25; el centro de ayuda no se consultó).
- Reedsy, condiciones de uso y política de privacidad. Qué respalda: los derechos, el tratamiento de datos y las condiciones del servicio. (sin confirmar: no se pudo abrir la página de condiciones ni la de privacidad).
- W3C, EPUB 3. Qué respalda: la naturaleza y estructura del formato digital. (oficial; verificada: https://www.w3.org/TR/epub-33/; consultada el 2026-12-25).
- W3C, EPUBCheck. Qué respalda: la validación técnica del archivo. (oficial; verificada: https://www.w3.org/publishing/epubcheck/; consultada el 2026-12-25).
- W3C, Web Content Accessibility Guidelines. Qué respalda: estructura, alternativas textuales y comprobación de accesibilidad. (oficial; verificada: https://www.w3.org/TR/WCAG22/; consultada el 2026-12-25).
- The Chicago Manual of Style. Qué respalda: el orden habitual de las partes de un libro, con variaciones según la tradición editorial. (ficha confirmada: https://www.chicagomanualofstyle.org/home.html; consultada el 2026-12-25; contenido no consultado).

## Conexiones y siguiente paso

Esta clase se relaciona con «Elegir herramientas: criterios y flujo de trabajo», de donde viene el método, con «Pandoc y conversión de formatos» como vía de conversión y salida, y con la parte sobre autopublicación y plataformas en línea, donde se ven los requisitos de cada canal.

La siguiente clase es «Atticus», otra aplicación orientada a autores independientes, con un modelo y un flujo propios. Conserva tu texto de prueba y tu tabla de límites: usarlos sin cambiarlos es la única forma de comparar las dos herramientas con justicia.

---

<div align="center">

**[← Clase 25.10](../../25/10/README.md) · [📘 Bloque 25](../../../partes/25-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 25.12 →](../../25/12/README.md)**

[⏮ Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [Bloque 26 ⏭](../../../partes/26-tipografia-diseno-y-produccion-fisica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
