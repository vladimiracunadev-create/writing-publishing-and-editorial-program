<div align="center">

# 📗 Clase 24.07 — EPUB, PDF y archivos

**Bloque 24 · Autopublicación y plataformas online · clase 7 de 25**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 24.06](../../24/06/README.md) · [📘 Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.08 →](../../24/08/README.md)**

[⏮ Bloque 23](../../../partes/23-premios-literarios-certamenes-internacionales-y-oportunidade.md) · [Bloque 25 ⏭](../../../partes/25-software-y-produccion-editorial.md)

</div>

---

**Roles que más usan esta parte:** [Autor/a independiente (autopublicado)](../../../roles/autor-independiente.md) · [Publisher y fundador/a de microeditorial](../../../roles/publisher-microeditor.md)

## Antes de empezar

Ya sabes preparar un libro en rústica, en tapa dura y en ebook, y tienes una tabla de identificadores que dice cuántos productos ofreces. Cada uno de esos productos necesita uno o más archivos. Aquí aprenderás qué archivo se entrega para qué, qué requisitos tiene, cómo comprobar que está bien y por qué una plataforma que acepta tu archivo no garantiza que el lector lo vea bien.

El caso de esta clase es ficticio. Camila Ortiz terminó una guía de 140 páginas sobre cómo hacer encuadernación casera, con 30 fotografías y varias tablas de medidas. Exportó desde su procesador de texto un único PDF y lo subió tanto como interior de la rústica como «ebook». La plataforma no lo rechazó. Tres semanas después, un lector escribió que en su teléfono las tablas eran ilegibles y que los márgenes de la versión impresa salían desplazados. Camila creía que «el archivo estaba bien porque lo aceptaron».

Vas a producir un **paquete de archivos finales validados** con su informe de verificación: `informe-archivos.md`, junto a las exportaciones de prueba. Puedes trabajar con un texto corto inventado; lo que importa es el método.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Elegir entre EPUB, PDF y otros formatos según el producto y el canal.
2. Explicar qué contiene un EPUB y por qué su estructura importa para la lectura y la accesibilidad.
3. Preparar un PDF de interior con fuentes incrustadas, márgenes, sangrado y resolución de imágenes adecuados.
4. Validar archivos con herramientas y distinguir lo que detectan de lo que no detectan.
5. Revisar en vista previa y en aparatos, registrando defectos con método.
6. Mantener un sistema de versiones y archivos maestros que permita corregir sin improvisar.

## Por qué importa

El archivo es el producto en digital y la receta de fabricación en papel. Un error en él se repite en cada ejemplar vendido. A diferencia de una errata en la conversación, no se corrige con una disculpa: hay que corregir, volver a validar, volver a subir y esperar. En el intermedio, lectores reciben el defecto.

Además, la aceptación automática es engañosa. Una plataforma comprueba que el archivo cumpla algunas condiciones mínimas. No comprueba que una tabla se entienda, que un pie de foto siga a su imagen o que un lector con lector de pantalla pueda navegar. Esa comprobación es tuya.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Formato por producto | EPUB fluye; PDF fija la página | Un formato equivocado arruina la lectura |
| Estructura interna | Capítulos, encabezados, enlaces y metadatos | Permite navegar y leer con ayudas |
| Fuentes e imágenes | Incrustación y resolución | Evita sustituciones y pérdida de calidad |
| Validación | Comprobación automática contra reglas | Atrapa errores que no se ven |
| Versiones | Un maestro y registro de cambios | Permite corregir sin crear copias contradictorias |

## La idea, paso a paso

### Primero, el archivo maestro

Antes de hablar de formatos, hay que decidir cuál es la **fuente única de verdad** de tu libro: el archivo donde se hacen las correcciones. Puede ser un documento de texto estructurado con estilos, un archivo de un programa de maquetación o un sistema de marcado como Markdown. Lo esencial no es cuál, sino que sea uno.

Si corriges en el PDF una palabra y no en el manuscrito, al exportar de nuevo la palabra vuelve mal. Si corriges en el EPUB a mano y olvidas el interior impreso, tendrás dos versiones distintas del mismo libro. La disciplina es: corregir en el maestro y volver a exportar. Cuando el formato de salida exija ajustes propios que no caben en el maestro, anótalos en una lista para repetirlos en cada exportación.

Usa **estilos**, no formato manual. Un título de capítulo marcado como «Título 1» se puede convertir en un elemento de navegación; uno que solo está en negrita y en letra grande es para el programa un párrafo cualquiera. La misma regla vale para listas, citas, pies de foto y tablas. Esta decisión, tomada al escribir, ahorra la mitad de los problemas de conversión.

![Secuencia de seis pasos: manuscrito maestro, exportación por formato, validación técnica, revisión visual, registro de versión y carga en la plataforma](../../../assets/diagramas/clases/24-07-1.svg)

La figura muestra una cadena con un solo origen y varias salidas. La conclusión que sostiene es que la corrección se hace arriba y la verificación abajo, en cada salida por separado. Deja de valer como secuencia estricta cuando una prueba física revela un problema de maquetación: entonces vuelves atrás, a veces hasta el maestro, a veces solo hasta la plantilla de diseño.

### Dos lógicas distintas: fluir y fijar

![Comparación entre un archivo reflowable que se adapta a la pantalla y un archivo de página fija que conserva la disposición exacta](../../../assets/diagramas/clases/24-07-2.svg)

Un archivo **reflowable** reorganiza el texto según el tamaño de pantalla y las preferencias de quien lee: cambia letra, tamaño, márgenes, color de fondo. No existe «la página 37» estable. Un archivo de **página fija** conserva cada línea donde la pusiste. La figura resume una elección que no es cuestión de gusto: el primero sirve para leer en pantallas variadas; el segundo para imprimir o para libros cuya composición es el contenido mismo. Deja de valer en libros muy ilustrados digitales, donde existe el EPUB de diseño fijo, con sus propias limitaciones.

De ahí sale la regla principal: un PDF pensado para papel no suele ser un buen ebook. En un teléfono obliga a ampliar y desplazarse, no respeta preferencias de tamaño de letra y suele ser hostil para lectores de pantalla si no está etiquetado. Vender un PDF puede ser legítimo cuando el comprador quiere exactamente la página, por ejemplo para imprimir fichas en casa; hay que decirlo en la ficha.

### EPUB por dentro

El **EPUB** es un formato abierto mantenido por el W3C. En términos prácticos, es un paquete comprimido que contiene páginas en XHTML, hojas de estilo, imágenes, un archivo de paquete con los metadatos y el orden de lectura, y un documento de navegación con el índice. No necesitas escribirlo a mano, pero entenderlo ayuda a diagnosticar.

El **orden de lectura** (llamado *spine*) define la secuencia en que se muestran los documentos. El **documento de navegación** es el índice que usan los aparatos para saltar entre capítulos. El **archivo de paquete** declara título, autor, idioma, identificador y lista de recursos. Si una fuente, una imagen o una hoja de estilo falta en la lista, el archivo está mal formado.

De aquí salen consecuencias concretas. Declarar el **idioma** correcto permite que los lectores de pantalla pronuncien bien y que el aparato haga la división silábica adecuada. Incluir **texto alternativo** en las imágenes hace que alguien que no las ve reciba la información. Usar encabezados jerarquizados permite saltar. Cada uno de estos puntos es invisible en una mirada rápida y decisivo para parte de tus lectores.

Ejemplo. En la guía de Camila, las tablas de medidas estaban como imágenes capturadas de una hoja de cálculo. En un teléfono quedaban diminutas y el lector de pantalla no las leía. La solución fue reconstruirlas como tablas reales con encabezados de columna, y para las que no cabían, dividirlas en tablas más pequeñas o convertirlas en listas descriptivas.

El contraejemplo también es útil: una imagen decorativa, como un separador de capítulo, no necesita texto alternativo descriptivo; se marca como decorativa para que la ayuda de lectura la salte en lugar de anunciar «imagen» cada vez.

### PDF de interior: una página exacta

Para la impresión, el **PDF** de interior lleva la maquetación definitiva. Los requisitos concretos dependen del servicio, pero el razonamiento es común.

El **tamaño de página** del PDF debe coincidir con el tamaño de corte elegido, o con ese tamaño más el sangrado si alguna imagen llega al borde. El **sangrado** es la franja adicional que se imprimirá y se cortará para que no queden filetes blancos. Los **márgenes** dejan aire entre el texto y el corte; el interior, junto al lomo, necesita más porque las páginas se curvan. Las **páginas** van en orden, con las blancas que correspondan: en libros impresos el primer capítulo suele empezar en página impar.

Las **fuentes** deben ir **incrustadas**, es decir, incluidas dentro del archivo, porque el equipo de la imprenta puede no tenerlas. Sin incrustación, el texto puede sustituirse por otra letra y mover todas las líneas. Comprueba además que la licencia de la tipografía permita incrustarla y usarla en un producto vendido; algunas no lo permiten.

Las **imágenes** necesitan resolución suficiente al tamaño final. Una fotografía que se ve bien en la pantalla a escala pequeña puede quedar pixelada al imprimirla más grande. La recomendación habitual en la industria es del orden de 300 puntos por pulgada para fotografías, pero confirma lo que pida tu servicio. Ampliar artificialmente una imagen pequeña no añade detalle.

El **color** también se decide: un interior en blanco y negro debe convertirse intencionadamente a escala de grises y revisarse, porque colores distintos pueden volverse el mismo gris. Una tabla que distinguía categorías por color deja de distinguirlas en papel; usa además rótulos o tramas.

Algunas imprentas piden variantes normalizadas del PDF para impresión, conocidas como **PDF/X**, definidas en la norma ISO 15930. Si el servicio pide una, expórtala desde una herramienta que la genere correctamente; no basta con renombrar el archivo.

### El PDF de cubierta es un archivo aparte

La cubierta no forma parte del interior. Se entrega como una sola hoja que abarca contracubierta, lomo y portada, con sangrado y según una plantilla calculada con el número de páginas y el papel. Para tapa dura tiene además la envoltura. Guarda el archivo de cubierta junto a la plantilla y con la misma fecha, para saber con qué datos se calculó.

Si el número de páginas cambia al corregir el interior, el lomo cambia: **la cubierta se revisa de nuevo**. Es uno de los errores más fáciles de cometer porque las dos tareas se sienten independientes.

### Otros formatos de entrada

Las plataformas suelen aceptar también documentos de procesador de texto o formatos propios, y los convierten. Es cómodo, pero deja la conversión en manos de la máquina. Si subes un documento con estilos limpios, el resultado puede ser aceptable; si está lleno de tabulaciones, saltos de línea manuales y espacios repetidos para alinear, saldrá deforme. Un EPUB preparado y validado por ti da más control. La lista de formatos aceptados cambia, así que verifica vigencia en la documentación oficial antes de elegir.

### Validar: qué hace la máquina y qué no

Validar es comprobar automáticamente que un archivo cumple reglas. Para EPUB, la herramienta de referencia es **EPUBCheck**, que detecta errores de estructura, recursos ausentes y código mal formado. Para accesibilidad de EPUB existe **Ace by DAISY**, que señala problemas como imágenes sin texto alternativo o navegación deficiente. Las plataformas ofrecen además sus propios previsualizadores, que muestran cómo se verá el libro en su entorno.

Para PDF, puedes inspeccionar en un lector de PDF la pestaña de propiedades para ver si las fuentes están incrustadas, y usar las funciones de verificación previa de un programa profesional si lo tienes.

Lo que la máquina **no** detecta: una frase cortada, un pie de foto separado de su imagen, una tabla ilegible, un índice que apunta al capítulo equivocado, una imagen girada, un texto alternativo que dice «foto». Un informe de validación limpio significa que el archivo cumple unas reglas, no que sea un buen libro.

![Capas de control de un archivo: cumple el formato, cumple los requisitos del canal y funciona bien para quien lee](../../../assets/diagramas/clases/24-07-3.svg)

Los tres niveles de control se apoyan unos en otros. Sin formato válido, lo demás es frágil; sin cumplir los requisitos del canal, el archivo no se publica o se publica mal; sin mirar como lector, puedes aprobar un libro ilegible. La figura sostiene que una sola comprobación no basta. No vale como orden rígido: a veces la lectura real revela que la estructura misma estaba mal.

### Revisar como lee la gente

La revisión visual tiene método. No hojees. Define una muestra que incluya las partes difíciles: la portada, el índice, el comienzo de cada capítulo, cada tabla, cada imagen, cada nota y el final. En el EPUB, prueba al menos en tres entornos distintos: la vista previa de la plataforma, una aplicación de lectura en el teléfono y otra en un aparato o programa diferente. En cada uno cambia el tamaño de letra al máximo y al mínimo, activa el modo oscuro y prueba a saltar desde el índice.

En el modo oscuro aparecen defectos típicos: imágenes con fondo blanco que brillan como carteles, texto con color fijo que desaparece sobre fondo negro. La solución es no fijar colores innecesarios y revisar las imágenes.

En el PDF de impresión, revisa a tamaño real en pantalla y, mejor, imprime en casa algunas páginas al 100 % para juzgar el cuerpo de letra y los márgenes. No sustituye a la prueba física del servicio, que verás más adelante.

Registra cada defecto con cuatro datos: dónde está, qué se ve, gravedad y causa probable. Sin registro, el mismo error se corrige dos veces o ninguna.

### Versiones, nombres y copias

Nombra los archivos de forma que cuenten qué son: `guia-encuadernacion_rustica_interior_v03_2026-02-10.pdf`, no `final-final.pdf`. Guarda las versiones publicadas sin modificarlas. Si quieres comprobar que un archivo es exactamente el mismo que subiste, puedes calcular una **suma de control** (un número derivado del contenido, como SHA-256): si cambia un solo carácter, cambia la suma. No es imprescindible, pero es una forma barata de no confundir copias.

Mantén copias fuera de la plataforma: maestro, exportaciones, cubierta, plantillas, imágenes originales en máxima calidad, tipografías con sus licencias. La plataforma no es tu archivo. Si cierran tu cuenta o cambian sus formatos, debes poder reconstruir el libro.

### Tablas, notas, índices y otras piezas difíciles

Las piezas que más se rompen merecen diseño específico. Las **tablas** anchas no caben en un teléfono: reduce columnas, parte la tabla o transforma cada fila en un pequeño bloque de datos. Las **notas al pie** no existen como tales en una pantalla que fluye; se convierten en enlaces que abren la nota y vuelven al texto, y hay que probar ambos sentidos. El **índice analítico** por número de página no sirve en un EPUB sin páginas fijas: puede convertirse en enlaces o suprimirse, avisando. Las **referencias internas** del tipo «véase la página 32» deben reescribirse como «véase el apartado sobre lomos», con enlace.

Los **poemas** y el código necesitan especial cuidado con saltos de línea, porque el reflujo los parte. Marca cada verso como elemento propio y usa sangrías de continuación.

Este es un buen momento para probar tu libro con un caso real: busca la peor pieza, conviértela primero y ajústala antes de convertir el libro entero. Te ahorrará rehacer todo por una decisión de estilo equivocada.

### Peso, portada y metadatos incrustados

Un ebook con fotografías enormes pesa mucho, tarda en descargarse y algunas plataformas descuentan costos de entrega según el tamaño o imponen un límite. Redimensiona las imágenes al tamaño que realmente se mostrará, comprímelas y compara la calidad a simple vista. No reduzcas tanto que el detalle que el libro enseña se pierda.

La imagen de portada suele entregarse aparte, además de la que va dentro del archivo, y debe leerse en miniatura. Los metadatos incrustados (título, autor, idioma, identificador) deben coincidir con los de la ficha de la tienda. Un título incrustado como «Documento1» aparece a veces en el aparato del lector, y delata un archivo que nadie revisó.

### Cuando la conversión sale mal: leer el síntoma

Conviene aprender a razonar desde el defecto hacia la causa, porque las herramientas de conversión rara vez explican qué hicieron. Estos son los síntomas más habituales y lo que suelen indicar.

Si aparecen **líneas en blanco enormes** entre párrafos, es probable que el maestro use saltos repetidos para separar. La separación debe venir del estilo del párrafo, no de pulsar la tecla varias veces. Si un **capítulo empieza a mitad de pantalla**, falta un salto de sección real; quizá se usaron muchos saltos de línea hasta «empujar» el título a la página siguiente, truco que en un archivo reflowable no significa nada.

Si el texto muestra **palabras cortadas con guion en mitad de la línea**, el maestro contiene guiones escritos a mano para dividir palabras al final de una línea de la versión anterior. Al cambiar el ancho, el guion queda donde no toca. La solución es quitarlos y dejar la división a la herramienta. Si aparecen **signos extraños** en lugar de tildes o comillas, revisa la codificación del archivo de origen; lo normal es trabajar en UTF-8.

Si las **sangrías** se ven distintas en cada párrafo, algunos se sangraron con espacios o tabulaciones y otros con el estilo. Y si los **números de nota** llevan a otra nota, la numeración se hizo a mano. En todos los casos, la respuesta es la misma: corregir la estructura en el origen, no maquillar la salida.

Un método útil para localizar el origen es reducir el problema. Copia el capítulo afectado en un archivo nuevo, conviértelo solo y mira si el defecto persiste. Si desaparece, la causa está en algo que arrastra el documento completo, como un estilo heredado. Si persiste, divide el capítulo por la mitad y repite. En pocos pasos encontrarás el párrafo culpable.

### Accesibilidad del archivo, sin tratarla como extra

La accesibilidad no es una capa que se añade al final. Se decide en cómo se escribe y marca el texto. Piensa en cuatro lectores distintos: alguien que no ve y usa un lector de pantalla, alguien con baja visión que amplía mucho la letra, alguien que confunde ciertos colores y alguien con dificultades motoras que navega con pocas pulsaciones.

Para la primera persona importan el orden de lectura, los encabezados, el texto alternativo y las tablas con celdas de encabezado. Para la segunda, que el texto fluya y que no existan imágenes que contengan párrafos enteros. Para la tercera, que ninguna información dependa solo del color. Para la cuarta, un índice que funcione y enlaces que no sean diminutos.

Declara además en la ficha, cuando el canal lo permita, qué características de accesibilidad tiene el ebook. Solo afirma lo que hayas comprobado. En algunos mercados existe normativa que exige requisitos de accesibilidad a productos digitales vendidos a consumidores; su alcance, sus excepciones y sus fechas dependen de la ley aplicable y esto no es asesoría legal. Aun sin obligación, el criterio práctico es el mismo: un archivo bien estructurado sirve a más personas y suele convertirse mejor.

### El PDF que vendes para imprimir en casa

Hay un caso en que el PDF es el producto digital correcto: fichas, cuadernos de actividades, partituras, patrones o plantillas que el comprador imprimirá. Allí importan otras cosas. El tamaño de página debe ser el del papel habitual del público, que no es el mismo en todos los países. No uses sangrado, porque las impresoras domésticas no imprimen hasta el borde. Evita fondos que gasten tinta y ofrece, si es posible, una versión con poca cobertura.

Comprueba el archivo imprimiéndolo en una impresora corriente, no solo en pantalla. Y describe en la ficha que es un PDF de página fija, para que nadie lo compre esperando un ebook que se adapte a su teléfono.

### Cómo registrar una verificación que sirva después

Un informe de verificación no es un trámite. Sirve para responder, meses más tarde, preguntas como «¿qué versión subimos?», «¿este error ya lo vimos?» o «¿comprobamos el modo oscuro?». Para que funcione, escríbelo mientras trabajas y no de memoria al final.

Una entrada útil incluye el archivo y su versión, la fecha, la herramienta usada con su número de versión, el resultado, quién revisó y en qué entorno. Para cada defecto añade ubicación precisa (capítulo y primeras palabras del párrafo, porque en digital no hay página estable), descripción, gravedad y estado. Clasifica la gravedad con pocas categorías: impide leer, confunde o es estético. Con tres niveles ya puedes decidir qué bloquea la publicación: lo que impide leer, siempre; lo que confunde, casi siempre; lo estético, según tiempo y costo, pero anotado.

## Ejemplo guiado

### Caso: el paquete de Camila

Los personajes y los archivos son ficticios.

**Antes.** Camila tenía un solo archivo, `libro.pdf`, exportado sin sangrado, con las tablas como capturas y sin texto alternativo. Lo usó como interior y como ebook.

**Paso 1, separar productos.** Según su tabla de identificadores tiene rústica y ebook. Define tres archivos: interior PDF, cubierta PDF y EPUB.

**Paso 2, limpiar el maestro.** Sustituye negritas sueltas por estilos de título, elimina tabulaciones usadas para alinear y reconstruye las tablas. Anota las imágenes sin explicación.

**Paso 3, exportar el interior.** Ajusta el tamaño de página al corte elegido, amplía el margen interior, incrusta fuentes y convierte las fotografías a grises revisando contraste.

**Paso 4, exportar el EPUB.** Genera el EPUB, declara el idioma, completa título y autor, y escribe textos alternativos. Antes y después:

> Antes: texto alternativo «IMG_2231».
> Después: «Manos sujetando un cuadernillo plegado mientras una aguja pasa por el pliegue central».

**Paso 5, validar.** EPUBCheck informa de un enlace roto en el índice. Ace señala dos imágenes sin alternativa. Corrige y repite hasta no tener errores. Anota las advertencias que decide aceptar y por qué.

**Paso 6, mirar.** En el teléfono, una tabla de medidas sigue siendo demasiado ancha. La divide en dos: medidas del cuadernillo y medidas de la tapa. En modo oscuro, un diagrama con fondo blanco deslumbra; le añade un marco suave y lo deja.

**Paso 7, registrar.** El informe queda así:

| Archivo | Versión | Validación | Revisión visual | Pendiente |
| --- | --- | --- | --- | --- |
| interior.pdf | v03 | Fuentes incrustadas | Márgenes correctos en pantalla | Prueba física |
| cubierta.pdf | v02 | Plantilla de 140 páginas | Lomo centrado en plantilla | Prueba física |
| libro.epub | v04 | Sin errores | Tres entornos | Ninguno |

**Paso 8, subir y confirmar.** Tras cargar, abre la vista previa del servicio y comprueba que lo mostrado coincide con lo que ella aprobó. Encuentra que la plataforma reemplazó la portada interior por una generada: corrige el ajuste y vuelve a subir.

Lo que cambió no fue solo el formato. Cambió la actitud: el archivo aceptado dejó de ser sinónimo de archivo bueno.

### Caso breve: un archivo aceptado y devuelto por lectores

Este caso también es inventado. Inés Torres publicó un recetario breve. El interior de la rústica fue aceptado sin avisos, y la primera tanda de ejemplares llegó a sus lectores con un problema: en cada página par, los tiempos de cocción quedaban casi dentro del pliegue. Había usado márgenes simétricos en el programa, porque en la pantalla las páginas se veían una a una y todas parecían iguales.

La causa no estaba en el PDF como formato, sino en una decisión de maquetación: no distinguir margen interior de exterior. La corrección fue definir márgenes reflejados, ampliar el interior según la indicación del servicio para su número de páginas y revisar el documento en vista de doble página, que es como lo verá quien lo abra. Aprendió además una regla de revisión: cada vista debe imitar el uso. Para papel, pliegos enfrentados; para pantalla, tamaños de letra cambiantes.

Este caso ilustra los tres niveles de control de la figura anterior. El formato era válido y los requisitos del canal se cumplían. Falló la lectura real, y esa solo la comprueba una persona.

## Práctica

### Taller: un paquete validado

**Materiales.** Un texto de 1.500 a 3.000 palabras con al menos dos capítulos, una tabla, dos imágenes propias o con licencia y una nota; un programa que exporte a EPUB y PDF; EPUBCheck y, si puedes, Ace by DAISY; un teléfono y un computador.

**Tiempo.** Unas dos horas.

1. **Prepara el maestro (20 min).** Aplica estilos a títulos, listas, tablas y pies. Elimina alineaciones manuales.
2. **Exporta EPUB (15 min).** Declara idioma, título, autor y portada. Escribe textos alternativos.
3. **Valida (20 min).** Ejecuta las herramientas. Copia los mensajes en tu informe y clasifícalos en error o advertencia.
4. **Corrige (15 min).** Vuelve al maestro, no al archivo exportado, y exporta de nuevo.
5. **Exporta PDF interior (20 min).** Define tamaño, márgenes y sangrado según un servicio que consultes. Verifica fuentes incrustadas.
6. **Revisa (20 min).** Recorre tu muestra en tres entornos, con letra grande y modo oscuro. Imprime tres páginas al tamaño real.
7. **Empaqueta (10 min).** Ordena carpetas `maestro/`, `salida/`, `pruebas/`, `licencias/` y redacta el informe.

**Entregables.** El paquete con `informe-archivos.md`, que incluya versiones, resultados de validación, defectos encontrados y corregidos, y decisiones pendientes.

Si no puedes ejecutar las herramientas, usa los previsualizadores que tengas y anota qué no pudiste verificar. Un «no comprobado» honesto es mejor que una casilla marcada sin base.

## Ejercicios

### 1. Elegir formato

Indica qué archivo entregarías para: (a) una novela en tienda digital, (b) un interior de rústica, (c) unas fichas para imprimir en casa, (d) una cubierta de tapa dura.

**Criterio de aceptación:** cada elección incluye una razón ligada al uso. **Pista:** pregunta si la disposición exacta es parte del contenido.

### 2. Diagnostica tres síntomas

Explica la causa probable de: letra distinta en el impreso; imagen borrosa; índice que no salta.

**Criterio:** una causa y una comprobación por síntoma. **Solución comentada:** fuente no incrustada o sustituida; resolución insuficiente al tamaño final; enlaces o documento de navegación mal generados por falta de estilos.

### 3. Textos alternativos

Escribe textos alternativos para una fotografía, un gráfico de barras inventado y un separador ornamental.

**Criterio:** el primero describe lo que importa en el contexto; el segundo dice la conclusión y los valores relevantes; el tercero queda marcado como decorativo. **Pista:** imagina leer el libro en voz alta a alguien.

### 4. Rediseña una tabla

Toma una tabla de seis columnas y conviértela para una pantalla pequeña.

**Criterio:** no pierde ningún dato y se lee sin desplazarse en horizontal. **Pista:** agrupa columnas relacionadas o convierte filas en fichas.

### 5. Protocolo de versiones

Define nombres para cinco archivos sucesivos y una regla para decidir cuándo cambia el número.

**Criterio:** otra persona identifica sin preguntar cuál es el archivo publicado. **Pista:** separa versión de trabajo y versión publicada.

### 6. Informe honesto

Redacta un informe de verificación con un defecto corregido, uno aceptado y una comprobación no realizada.

**Criterio:** cada uno con justificación. **Pista:** el defecto aceptado debe tener consecuencia descrita para el lector.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Un PDF vendido como ebook se lee mal en el móvil | Confundir página fija con reflujo | Producir EPUB y explicar si hay PDF |
| Texto desplazado o letra cambiada en impreso | Fuentes no incrustadas | Incrustar y verificar propiedades |
| Lomo mal centrado tras corregir | No se recalculó la cubierta | Revisar cubierta cuando cambien las páginas |
| Tablas ilegibles | Se insertaron como imágenes | Reconstruirlas o dividirlas |
| Errores que reaparecen | Se corrigió la salida y no el maestro | Corregir en la fuente y exportar |
| «Validado» pero con defectos visibles | Confiar solo en la herramienta | Revisar como lector en varios entornos |
| Imagen que desaparece en modo oscuro | Fondo o color fijo | Probar el modo oscuro y ajustar |
| No se puede rehacer el libro | Sin copias maestras | Guardar maestro, imágenes y licencias fuera |

El más grave es corregir la salida en lugar del maestro, porque sus efectos se acumulan en silencio: a la tercera exportación nadie sabe qué versión es la correcta. El segundo, por frecuencia, es creer que la aceptación de la plataforma equivale a calidad. Son dos preguntas distintas.

## Autoevaluación

**1. ¿Por qué un PDF de imprenta no suele servir como ebook?**

<details><summary>Respuesta</summary>

Porque fija el tamaño de cada página y no se adapta a pantalla ni preferencias de lectura, obliga a ampliar y suele ser hostil para ayudas si no está etiquetado.

</details>

**2. ¿Qué es la incrustación de fuentes y qué riesgo evita?**

<details><summary>Respuesta</summary>

Incluir la tipografía dentro del archivo. Evita que otro equipo la sustituya y altere líneas y páginas. Requiere además que la licencia lo permita.

</details>

**3. ¿Qué detecta EPUBCheck y qué no?**

<details><summary>Respuesta</summary>

Detecta errores de estructura, recursos ausentes y código mal formado. No juzga si las tablas se entienden, si los textos alternativos son útiles o si los enlaces apuntan al capítulo correcto en sentido editorial.

</details>

**4. ¿Qué ocurre con la cubierta si el interior pasa de 140 a 156 páginas?**

<details><summary>Respuesta</summary>

Cambia el ancho del lomo y posiblemente la plantilla. Hay que recalcular, revisar el diseño y pedir nueva prueba.

</details>

**5. ¿Por qué corregir en el maestro?**

<details><summary>Respuesta</summary>

Para que todas las salidas reciban la corrección y no reaparezca en la siguiente exportación. Los ajustes que no caben en el maestro se registran para repetirse.

</details>

**6. ¿Qué probarías en modo oscuro?**

<details><summary>Respuesta</summary>

Que no haya textos con color fijo que desaparezcan y que las imágenes con fondo blanco no deslumbren o queden sin borde.

</details>

**7. ¿Para qué sirve una suma de control?**

<details><summary>Respuesta</summary>

Para verificar que dos copias de un archivo son idénticas. Cualquier cambio, aunque mínimo, produce otra suma.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Archivo maestro | source file | Fuente única donde se hacen las correcciones. |
| Reflowable | reflowable | Contenido que se reorganiza según pantalla y preferencias. |
| EPUB | EPUB | Formato abierto de publicación digital mantenido por el W3C. |
| Incrustación | font embedding | Inclusión de la tipografía dentro del archivo. |
| Sangrado | bleed | Franja impresa más allá del corte. |
| Validación | validation | Comprobación automática contra reglas de un formato. |
| Texto alternativo | alt text | Descripción textual de una imagen para quien no la ve. |
| Suma de control | checksum | Valor derivado del contenido que permite comparar copias. |

## Evidencia y criterio de aceptación

El artefacto es el paquete de archivos finales validados con su informe de verificación.

Lista de verificación:

- Hay un maestro identificado y salidas separadas por producto.
- El EPUB se validó con una herramienta y se anotaron los resultados.
- El PDF de interior tiene tamaño correcto y fuentes incrustadas.
- La cubierta corresponde al número de páginas actual.
- Se revisó en al menos tres entornos, con letra grande y modo oscuro.
- Los defectos están registrados con ubicación y estado.
- Se declara lo que no se pudo comprobar.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Separación de productos | Un archivo para todo | Archivo por producto | Además versiones y sumas de control |
| Validación | No hay | Herramienta y resultados | Revisión humana en varios entornos |
| Informe | «Está bien» | Defectos registrados | Incluye decisiones y pendientes con consecuencias |

## Límites

Esta clase no enseña a escribir código EPUB ni a dominar un programa de maquetación; para eso están Software y producción editorial y Digital publishing, EPUB y accesibilidad. No reproduce requisitos numéricos de cada plataforma, que cambian y deben consultarse en la fuente oficial.

Las convenciones de composición varían según idioma y tradición: comillas, guiones de diálogo, sangrías y orden de páginas preliminares no son universales. Sobre derechos: las imágenes, tipografías y fuentes de iconos necesitan licencia compatible con la venta. Esto no es asesoría legal. Sobre accesibilidad: cumplir una herramienta no prueba que el libro sea accesible para todas las personas; idealmente alguien que usa ayudas lo prueba. Sobre inteligencia artificial: si generas textos alternativos o conversiones con una herramienta, revísalos uno a uno y declara el uso, porque pueden inventar detalles.

### ¿Puedo vender el PDF además del EPUB?

Puedes, si el canal lo admite, y conviene explicar qué obtiene el comprador. Recuerda la tabla de identificadores: es un producto distinto.

### ¿Basta con la vista previa de la plataforma?

Es útil para ver su entorno, pero no muestra todos los aparatos. Complétala con otras pruebas.

## Fuentes

- W3C, especificación EPUB 3. Qué respalda: la estructura del paquete, el orden de lectura y la navegación (oficial; verificada: https://www.w3.org/TR/epub-33/; consultada el 2026-12-25).
- EPUBCheck, proyecto oficial del W3C para validar EPUB. Qué respalda: qué se comprueba automáticamente (oficial; verificada: https://www.w3.org/publishing/epubcheck/; consultada el 2026-12-25).
- DAISY Consortium, documentación de Ace. Qué respalda: la verificación de accesibilidad de EPUB (oficial; verificada: https://daisy.github.io/ace/; consultada el 2026-12-25).
- ISO 15930, normas PDF/X para intercambio de datos de impresión. Qué respalda: las variantes de PDF para imprenta (oficial; ficha confirmada: https://committee.iso.org/standard/55843.html , https://committee.iso.org/committee/52214/x/catalogue/p/1/u/0/w/0/d/0; consultada el 2026-12-25; contenido no consultado; las fichas respaldan la atribución general).
- W3C, Web Content Accessibility Guidelines (WCAG). Qué respalda: criterios de texto alternativo, contraste y estructura (oficial; verificada: https://www.w3.org/TR/WCAG22/; consultada el 2026-12-25).
- Amazon Kindle Direct Publishing, guías oficiales de formatos y vista previa. Qué respalda: requisitos de un canal concreto (oficial; verificada: https://kdp.amazon.com/en_US/help/topic/G200634390 , https://kdp.amazon.com/en_US/help/topic/G200641240; consultada el 2026-12-25).

## Conexiones y siguiente paso

Esta clase se apoya en Kindle y ebook, Paperback y POD y Hardcover y POD, y prepara Pruebas físicas y QA, donde el PDF se vuelve un objeto que puedes tocar. La estructura interna del EPUB se profundiza en Digital publishing, EPUB y accesibilidad.

El siguiente paso es Metadatos y descubribilidad: tus archivos ya están listos, pero un libro que nadie encuentra no se lee.

---

<div align="center">

**[← Clase 24.06](../../24/06/README.md) · [📘 Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.08 →](../../24/08/README.md)**

[⏮ Bloque 23](../../../partes/23-premios-literarios-certamenes-internacionales-y-oportunidade.md) · [Bloque 25 ⏭](../../../partes/25-software-y-produccion-editorial.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
