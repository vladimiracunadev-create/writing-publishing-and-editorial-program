<div align="center">

# 📗 Clase 26.15 — Metadatos de accesibilidad

**Bloque 26 · Digital publishing, EPUB y accesibilidad · clase 15 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 26.14](../../26/14/README.md) · [📘 Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.16 →](../../26/16/README.md)**

[⏮ Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [Bloque 27 ⏭](../../../partes/27-metadatos-identificadores-y-descubribilidad.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md) · [Especialista en accesibilidad editorial](../../../roles/especialista-accesibilidad.md) · [Especialista en metadatos e ONIX](../../../roles/especialista-metadatos-onix.md) · [Archivista y especialista en preservación digital](../../../roles/archivista-preservacion-digital.md)

## Antes de empezar

En las clases anteriores hiciste un libro más accesible: estructura, navegación, descripciones, contraste, ajustes. Ahora falta contarlo. Quien busca un libro no puede abrir cien archivos para saber si las imágenes tienen descripción o si hay una lista de páginas. Necesita que el libro lo diga, con un lenguaje que las tiendas, las bibliotecas y las aplicaciones puedan procesar y que una persona pueda leer. Eso son los metadatos de accesibilidad.

El caso es inventado. Gabriel Ortiz publica un manual de cocina casera en EPUB. Encargó a un colaborador que «le pusiera los metadatos accesibles». El resultado declara que tiene texto alternativo, navegación estructurada, descripciones largas, audio sincronizado y conformidad con el nivel más alto. Teresa, una lectora ciega, lo compra confiando en eso. Las fotografías de los platos se anuncian como «imagen», no hay audio y los pasos de las recetas están en una sola columna de texto sin lista. Teresa pide su dinero de vuelta. Gabriel aprende que una etiqueta de accesibilidad es una promesa, y que se cumple o se rompe.

Vas a producir `metadatos-accesibilidad.xml`, un bloque completo para tu EPUB, y `respaldo-metadatos.md`, donde cada valor declarado remite a una comprobación. Necesitas el libro y los registros de las clases anteriores.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar para qué sirven los metadatos de accesibilidad y quién los lee.
2. Distinguir modos de acceso, modos suficientes, características, peligros, resumen y conformidad.
3. Elegir valores del vocabulario a partir del contenido real y de pruebas.
4. Escribir un resumen claro que incluya lo que falta.
5. Evitar la sobredeclaración y la omisión.
6. Incorporar el bloque al paquete, validarlo y mantenerlo al día.

## Por qué importa

Los metadatos permiten que una persona decida antes de comprar o pedir en préstamo, que un servicio bibliotecario filtre y que una tienda muestre información comparable. Sin ellos, la accesibilidad que tu libro tenga se vuelve invisible. Con metadatos falsos, se vuelve dañina: quien confió pierde tiempo y dinero, y aprende a desconfiar de todas las etiquetas.

La especificación de accesibilidad de EPUB exige, además, ciertos metadatos para que una publicación cumpla. Y el contexto normativo en varios países atiende a la información sobre accesibilidad de productos y servicios; el alcance depende de la ley aplicable y de la clase sobre normativa.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Modo de acceso | Qué sentidos pide el contenido | Anticipa si es legible para alguien |
| Modo suficiente | Con qué combinación basta | Es la pregunta práctica del lector |
| Características | Rasgos presentes: alternativas, navegación | Permiten filtrar |
| Peligros | Destellos, movimiento, sonido | Protegen salud y comodidad |
| Resumen | Explicación en lenguaje claro | Dice matices que las etiquetas no |
| Conformidad | Estándar y evaluador | Solo vale con evaluación |

## La idea, paso a paso

### Qué es un metadato de accesibilidad y dónde vive

Ya conoces los metadatos generales del libro: título, autoría, identificador, idioma. Los de **accesibilidad** informan de cómo se puede acceder al contenido. En un EPUB van en el documento del paquete, como propiedades dentro de la sección de metadatos, usando un vocabulario compartido que proviene en buena parte de un conjunto de términos ampliamente utilizado en la web, con prefijos reconocidos en la especificación.

No bastan en una ficha externa. La especificación indica que un registro vinculado, fuera del archivo, no cumple por sí solo el requisito de que la publicación sea localizable. Van dentro, y además puedes trasladarlos a los sistemas de distribución con los códigos que estos usen; el intercambio comercial de datos tiene sus propios formatos y listas, que debes verificar.

### Quién los lee

Cuatro tipos de lectores de metadatos conviene tener en la cabeza. La **persona** que busca un libro y lee un resumen o una ficha. La **tienda o biblioteca** que procesa los valores para filtrar. La **aplicación de lectura** que puede mostrar un aviso. Y tu **propio equipo**, que los usa para saber qué se hizo y qué falta. Cada uno necesita una cosa distinta: la máquina, valores exactos; la persona, frases claras.

### Modos de acceso

El **modo de acceso** describe por qué sentidos o sistemas se percibe el contenido original. Los valores más usados son textual, visual, auditivo y táctil. El vocabulario incluye además indicaciones para información que solo aparece en imágenes: texto en lo visual, gráficos, diagramas, fórmulas, notación musical, dependencia del color.

Se declaran los modos que el contenido exige tal como está. Una novela sin imágenes informativas es textual. Un manual con fotografías que muestran pasos tiene modo textual y visual. Un álbum ilustrado depende mucho de lo visual. Que exista una descripción no borra que el original sea visual: el modo de acceso describe el material, no tu intención.

### Modos suficientes

El **modo de acceso suficiente** responde a la pregunta que más interesa: ¿con qué basta para leer todo lo esencial? Se expresa como un conjunto de modos, y puede haber varios conjuntos. Si las imágenes tienen descripciones completas, entonces «textual» basta, además de «textual y visual». Si no las tienen, solo la combinación con lo visual es suficiente.

Fíjate en el detalle: declarar que lo textual basta es una afirmación muy fuerte. Significa que una persona que no ve ni oye nada salvo el texto, por ejemplo con línea braille, puede obtener todo lo esencial. Si falta una sola descripción de un diagrama esencial, no es verdad.

![Comparación entre modo de acceso, que dice qué sentidos pide el contenido original, y modo suficiente, que dice con cuáles basta para leerlo](../../../assets/diagramas/clases/26-15-1.svg)

La comparación separa dos preguntas que se confunden. Sostiene que el modo de acceso describe el objeto y el modo suficiente describe las rutas posibles. No vale para juzgar la calidad de las rutas: declarar suficiente lo textual no garantiza que las descripciones sean buenas, y eso se comprueba con la clase sobre texto alternativo y con personas.

### Características

Las **características de accesibilidad** son los rasgos que ayudan. El vocabulario es amplio y conviene agruparlo por función. De estructura y navegación: tabla de contenido, lista de páginas, marcas de salto de página, navegación estructurada, orden de lectura, índice, anotaciones, PDF etiquetado cuando aplica. De adaptación: texto alternativo, descripción larga, transcripción, audiodescripción, subtítulos, lengua de señas, descripción de fórmulas. De control de la presentación: transformabilidad de la presentación, que indica que el lector puede cambiar el aspecto del texto; texto sincronizado con audio; control de tiempos. De marcado especializado: MathML y otros. De claridad: alto contraste, letra grande. También existen valores especiales como «ninguno» y «desconocido».

Dos términos confunden. La **lista de páginas** permite navegar a una página impresa y tiene su valor de navegación por página. Las **marcas de salto de página** son los puntos del texto; antes se usaba un nombre relacionado con números de página impresos, que hoy es sinónimo y no el preferido. No los intercambies: tener marcas no es lo mismo que ofrecer la lista.

Cada característica que declaras es una afirmación verificable. «Texto alternativo» significa que las imágenes informativas lo tienen, no que alguna lo tiene. «Navegación estructurada» significa encabezados y estructuras usables, no una tabla de contenido sola. «Transformabilidad» significa que la persona puede cambiar tipografía, colores y espaciado, y eso lo prueba la clase sobre dislexia y baja visión.

### Peligros

La propiedad de **peligros** informa de contenido que puede causar problemas: destellos, simulación de movimiento, sonido. Puedes declarar que hay un peligro, que no lo hay, o que no lo sabes, para cada tipo, o usar «ninguno» o «desconocido» como valor global, que no se combina con otros. Que un libro sea de texto no te autoriza a escribir «ninguno» sin mirar: si tiene un GIF que parpadea o un vídeo incrustado, hay que evaluarlo. Si de verdad no has podido comprobarlo, «desconocido» es la respuesta honesta.

### El resumen de accesibilidad

El **resumen** es un texto para personas. Explica lo que los valores no dicen: qué tipo de descripciones hay, qué falta, qué se probó y cómo informar de problemas. Un buen resumen es breve, concreto, en lenguaje claro y en el idioma del libro. Evita siglas y elogios.

Malo: «Este libro cumple los más altos estándares de accesibilidad». Mejor: «Las recetas tienen encabezados y listas navegables. Las fotografías de los pasos tienen descripción; las tres láminas decorativas están marcadas como tales. No hay audio. Pendiente: la tabla de equivalencias no se ha probado con línea braille. Escribe a la editorial si encuentras una barrera».

No repitas en el resumen la cadena de valores: aprovecha para aportar matiz. Y actualízalo cuando cambie el libro.

### Conformidad y evaluación

Si la publicación cumple un estándar y alguien la evaluó, se declara con un metadato de conformidad, que tiene una forma fija, del tipo «EPUB Accessibility 1.1 - WCAG 2.2 Level AA», y se indica quién la evaluó. Se pueden añadir credenciales, fecha y enlace al informe. Si no la evaluaste o no cumple, no declares conformidad; los demás metadatos siguen siendo útiles y obligatorios para quien quiera cumplir los requisitos de descubrimiento.

Atención a la evolución: la versión 1.1 de la especificación es la recomendación consultada, y hay un borrador posterior que cambia, entre otras cosas, qué metadatos de modo son obligatorios o recomendados. Antes de fijar la plantilla de tu editorial, comprueba cuál versión está vigente.

### Qué exige la versión consultada

En la versión 1.1, los metadatos obligatorios para todas las publicaciones son el modo de acceso, las características y los peligros. Se recomiendan el resumen y los modos suficientes. Recomendado no significa opcional en tu casa: si puedes declararlos con respaldo, hazlo, porque son los que más ayudan a decidir.

### Cómo se escribe en el paquete

Un ejemplo ficticio para un manual con fotografías descritas:

```xml
<meta property="schema:accessMode">textual</meta>
<meta property="schema:accessMode">visual</meta>
<meta property="schema:accessModeSufficient">textual,visual</meta>
<meta property="schema:accessModeSufficient">textual</meta>
<meta property="schema:accessibilityFeature">alternativeText</meta>
<meta property="schema:accessibilityFeature">structuralNavigation</meta>
<meta property="schema:accessibilityFeature">tableOfContents</meta>
<meta property="schema:accessibilityFeature">displayTransformability</meta>
<meta property="schema:accessibilityHazard">none</meta>
<meta property="schema:accessibilitySummary">Recetas con
encabezados y listas; fotografías de pasos descritas.</meta>
```

Cada línea tiene respaldo: hay modo visual porque las fotos existen; basta lo textual porque todas las informativas están descritas y se comprobó; el peligro es ninguno porque se revisó que no hay movimiento ni sonido; la transformabilidad porque se probó en dos aplicaciones. Si alguna de esas comprobaciones falla, se quita la línea correspondiente.

### De la prueba al metadato

El orden correcto es inventariar, comprobar, declarar. Nunca al revés. Si escribes los valores antes, tu cabeza buscará confirmarlos. Haz el inventario del contenido; para cada rasgo, apunta la prueba: «imágenes informativas, 14, con alternativa revisada, sesión del 3 de marzo»; elige valores; redacta el resumen; insértalo; valida.

![Secuencia de seis pasos: inventariar el contenido, comprobar cada rasgo, escoger valores, redactar el resumen, escribir en el paquete y validar](../../../assets/diagramas/clases/26-15-2.svg)

El flujo pone la comprobación antes de la elección de valores. La conclusión es que un metadato sin prueba es una suposición, y el proceso deja registro de dónde vino cada afirmación. No vale como trámite único: cada nueva versión del libro pide repetir los pasos afectados.

### Sobredeclarar, omitir y decir lo que falta

![Cuatro cuadrantes que cruzan lo que se declara con lo que el libro tiene, mostrando cuándo se informa bien, se omite o se miente](../../../assets/diagramas/clases/26-15-3.svg)

La matriz muestra cuatro situaciones. La peor, con diferencia, es declarar lo que no está: la persona confía y es engañada. La segunda mala es tener algo y no decirlo: se pierde visibilidad y quien lo necesitaba no lo encuentra. La que muchas editoriales olvidan es la cuarta: decir con claridad que algo falta. Sostiene que la honestidad incluye las carencias. No vale como excusa para publicar con barreras: informar de una falta no la arregla.

Errores de sobredeclaración típicos: declarar descripciones largas porque hay pies de figura; declarar texto alternativo cuando hay una alternativa en cada imagen pero vacía de contenido; declarar navegación estructurada cuando los títulos son párrafos agrandados; declarar contraste alto porque el diseño se ve bien; declarar conformidad porque el validador no dio errores.

### Metadatos para otros formatos y canales

Los PDF tienen sus propios campos y propiedades, como el etiquetado y el idioma, y algunos sistemas comerciales usan formatos de intercambio con listas de códigos para describir la accesibilidad. Los audiolibros tienen metadatos propios. La regla común es la misma: declarar solo lo que se probó en el formato que se entrega. No copies los metadatos del EPUB al audiolibro, porque no describen el mismo objeto. Cuando tu distribuidor pida una ficha, mira cómo traduce cada valor, porque algunos campos se muestran a la persona lectora y otros se pierden.

### Mantener los metadatos vivos

Un libro cambia: se corrigen erratas, se añaden láminas, se sustituye una fuente. Cualquier cambio puede invalidar una afirmación. Incluye en tu flujo una comprobación por versión y conserva el informe asociado. Guarda la fecha de evaluación. Si recibes un aviso de una persona lectora, investiga, corrige o actualiza el resumen, y responde.

### Elegir valores según el tipo de libro

Para una novela de texto sin imágenes informativas, el perfil habitual es modo textual, suficiente textual, características de navegación y transformabilidad, y peligros revisados. No declares texto alternativo «porque sí» si no hay imágenes que lo necesiten; la ausencia de imágenes no es una característica.

Para un manual con fotografías descritas, textual y visual como modos; suficiente textual solo si las descripciones cubren lo esencial; alternativa textual, y descripción larga si la hay.

Para un libro de diseño fijo con ilustraciones, modos textual y visual; suficiente probablemente solo la combinación, salvo que las descripciones y el orden lo permitan de verdad; transformabilidad casi nunca.

Para un libro con fórmulas, modos textual y quizá «fórmula en lo visual» si son imágenes; si usas marcado matemático y lo probaste, la característica correspondiente.

Para un libro con vídeo, modos textual, visual y auditivo; transcripción y subtítulos si existen; y una revisión de peligros más cuidadosa.

### Cómo leer un metadato ajeno con sentido crítico

Como editor o bibliotecario vas a encontrar declaraciones de otros. Lee con preguntas: ¿hay evaluador y fecha?, ¿el resumen dice algo concreto?, ¿declara muchas características y ningún pendiente?, ¿coincide con lo que ves al abrir el libro? Una lista larga de rasgos sin resumen ni evaluador no es prueba. Comprueba una muestra: tres imágenes, una tabla, los encabezados. Si la muestra contradice la etiqueta, desconfía del resto e infórmalo al proveedor con ejemplos.

### El caso de las características que dependen del lector

Algunas declaraciones dependen de cómo se comporte la aplicación. La transformabilidad es la más clara: tú puedes dejar el estilo libre, pero una aplicación puede no ofrecer ajuste alguno. Lo honesto es declarar lo que tu archivo permite y explicar en el resumen en qué aplicaciones lo comprobaste, sin prometer que todas se comporten igual. Algo parecido sucede con el marcado matemático o la narración sincronizada, cuyo soporte es desigual.

### Traducir el vocabulario a lenguaje de persona

Un valor como «displayTransformability» no significa nada para la mayoría de la gente. Si tienes una ficha web o una página del libro, traduce cada valor a una frase: «puedes cambiar el tamaño, la fuente y los colores», «tiene un índice navegable», «las imágenes tienen descripción», «no contiene sonidos ni destellos». Hay guías de la comunidad sobre cómo presentar estos metadatos a los lectores; consulta la vigente si tu tienda te deja mostrar información propia. La traducción debe conservar la precisión: no conviertas «algunas imágenes descritas» en «imágenes descritas».

### Conformidad autodeclarada y evaluación externa

Puedes evaluar tú y decirlo. Lo que no debes hacer es presentar esa evaluación como si la hubiera hecho un organismo independiente. El metadato de evaluador sirve precisamente para que quien lee sepa de quién proviene la afirmación y decida cuánto confiar. Si contratas una revisión externa, anota su nombre, fecha e informe, y conserva la versión del libro que evaluaron: un informe sobre la primera edición no certifica la tercera.

Además, evaluar no es aprobar en bloque. El informe puede concluir que se cumple en todo salvo en un punto. En ese caso no declares conformidad hasta resolverlo, y di en el resumen cuál es. Es tentador redondear; quien encuentra el fallo dejará de creer en el resto.

### Cuando hay varias ediciones del mismo título

Una editorial puede vender el mismo libro como EPUB fluido, PDF y edición de diseño fijo. Cada archivo necesita su propia descripción, porque lo que se puede hacer con uno no se puede hacer con otro. El fluido quizá permite cambiar la letra; el PDF la mantiene y puede estar etiquetado; el de diseño fijo conserva la maqueta y tal vez no deje ajustar nada. Si la ficha del catálogo mezcla los rasgos de los tres, una persona puede comprar la edición que no le sirve creyendo que tiene lo de la otra. Separa los perfiles, y si la tienda solo permite uno, describe el archivo que realmente se entrega.

Lo mismo con las traducciones y reediciones: las descripciones de imágenes se traducen y se revisan, no se presumen. Una alternativa que quedó en el idioma original convierte una característica declarada en una promesa incumplida para el lector de la traducción.

### Errores de sintaxis que invalidan la buena intención

Los valores se escriben exactamente como están en el vocabulario, con sus mayúsculas internas. Una palabra traducida al español, un espacio de más o un prefijo mal puesto hacen que la máquina no lo reconozca aunque una persona lo entienda. El resumen, en cambio, va en tu lengua. Comprueba también que no haya dos propiedades que se contradigan, como «ninguno» junto a un peligro concreto en la misma lista. El validador detecta errores de estructura y la herramienta de accesibilidad señala metadatos ausentes, pero ninguna sabe si el valor es verdad.

### Quién firma y quién responde

En una editorial pequeña, alguien tiene que ser responsable de lo declarado. No el colaborador que copia una plantilla, sino quien conoce las pruebas. Conviene un proceso simple: producción propone, quien evalúa confirma y la edición aprueba, con una línea en el registro de versiones. Cuando un aviso de un lector llegue, esa cadena permite responder con rapidez y saber qué revisar. También ayuda a no heredar metadatos de un libro anterior, que es una fuente frecuente de falsedades involuntarias cuando se usa un archivo como plantilla.

### Tres perfiles de libro, de principio a fin

Para ver cómo cambian las decisiones, sigue tres casos ficticios. El primero es una **novela** sin imágenes, con capítulos y una tabla de contenido. Se revisa que los títulos sean encabezados y que los ajustes de fuente funcionen. El bloque declara modo textual, suficiente textual, navegación estructurada, tabla de contenido y transformabilidad, sin peligros. El resumen puede ser muy breve: capítulos navegables, sin imágenes que describir, ajustes probados en dos aplicaciones.

El segundo es un **recetario** con fotografías. La pregunta decisiva es si las fotos aportan algo que el texto no diga. Si en una receta la única pista del punto de cocción es la foto, la descripción tiene que entregarla; si no, lo textual no basta y el suficiente textual no puede declararse. Aquí el inventario vale más que cualquier plantilla: una sola foto esencial sin describir cambia la respuesta.

El tercero es un **libro de texto** con diagramas, una fórmula en imagen y un vídeo corto. Los modos de acceso son textual, visual y auditivo, y puede declararse además que hay fórmulas y diagramas presentes en forma visual. El suficiente textual solo se sostiene si cada diagrama tiene una descripción completa, la fórmula está verbalizada o marcada como matemática probada y el vídeo tiene transcripción que incluya lo que se ve. Basta una pieza sin equivalente para retirar esa afirmación y explicarlo en el resumen.

### Escribir el resumen con un método

Si el resumen te cuesta, sigue cuatro frases en este orden. Primera, qué se puede hacer: navegar por capítulos, consultar notas, ajustar el texto. Segunda, qué tiene de no textual y cómo se ofrece: descripciones, transcripciones, fórmulas. Tercera, qué falta o no se ha comprobado. Cuarta, cómo avisar de un problema y, si existe, dónde está el informe.

Después haz la prueba de la persona: pídele a alguien que lea el resumen y diga si compraría o pediría prestado el libro y qué dudas le quedan. Si la duda es «¿puedo consultar las tablas?», y el resumen no lo dice, falta una frase. Si no entiende una palabra, sustitúyela. Un resumen de ochenta palabras concreto vale más que uno de trescientas lleno de adjetivos.

### El inventario como base de la declaración

El inventario es la parte que más se salta y la que más errores evita. Hazlo como una tabla con una fila por tipo de contenido y cuatro columnas: cuántos hay, qué alternativa o rasgo tienen, cómo se comprobó y qué queda pendiente. En el caso del manual de cocina ficticio: fotografías informativas, veinticuatro, todas descritas, revisadas una por una escuchándolas, ninguna pendiente; fotografías de ambiente, seis, marcadas como decorativas, comprobadas en el marcado; tablas, una, con cabeceras, recorrida con lector de pantalla, pendiente la prueba en braille; audio y vídeo, ninguno, comprobado en el manifiesto del paquete.

El manifiesto es una buena fuente para no olvidar nada: lista todos los recursos del libro, incluidas las imágenes, las fuentes y los archivos de sonido. Comparar esa lista con tu inventario descubre el vídeo que alguien añadió en una revisión o la imagen huérfana que nadie describió. También conviene abrir las hojas de estilo y mirar si hay animaciones declaradas, porque no aparecen como archivo aparte.

Cuando el inventario esté completo, cada valor del bloque se deduce casi solo, y la discusión sobre qué declarar se vuelve breve: o hay evidencia en una fila o no la hay.

### Qué hacer cuando el plazo no permite comprobar

A veces el libro sale antes de que puedas revisar todo. No rellenes para cumplir. Declara lo que sí se comprobó, usa el valor de desconocido donde el vocabulario lo admite, escribe en el resumen qué está sin revisar y fija una fecha para completarlo. Si la publicación necesita cumplir un requisito legal o contractual, lleva ese hecho a quien decide antes de publicar, con la lista de pendientes en la mano, en lugar de ocultarlo dentro de una etiqueta. La decisión de publicar con carencias es editorial y debe quedar registrada; la de mentir en los metadatos no es una opción.

### Versiones de la ficha y coherencia entre canales

El mismo libro suele describirse en varios sitios: el archivo, el catálogo de la editorial, la tienda, el catálogo de la biblioteca y a veces un formulario del distribuidor. Si cada uno dice una cosa distinta, ninguno merece confianza. Mantén una sola fuente, tu `respaldo-metadatos.md`, y genera desde ahí el resto. Cuando cambie el libro, actualiza primero la fuente y después las copias, y apunta la fecha de cada actualización.

Ten en cuenta que algunos canales reescriben o recortan la información que envías. Revisa cómo aparece finalmente en la ficha visible, porque una propiedad que se perdió por el camino no informa a nadie. Si ves una diferencia, escríbelo al canal con el valor exacto y un ejemplo del libro, que es más útil que una queja general sobre la accesibilidad.

## Ejemplo guiado

### Caso 1: rehacer los metadatos de Gabriel

Ficticio.

**Paso 1, retirar.** Gabriel borra los valores heredados. Parte de cero.

**Paso 2, inventariar.** Veinte recetas, treinta fotografías, una tabla de equivalencias, sin audio, sin vídeo, una animación de vapor en la portadilla.

**Paso 3, comprobar.** Abre las treinta fotografías. Veinticuatro muestran pasos o resultados; seis ambientan. Solo diez tienen alternativa útil. La animación de vapor es un bucle: la evalúa; no parpadea de forma frecuente, pero no se puede detener. Los pasos están como párrafos.

**Paso 4, corregir antes de declarar.** Describe las fotos informativas, marca las decorativas, convierte los pasos en listas y quita la animación. Prueba los ajustes de fuente y tema.

**Paso 5, declarar.** Escoge: modos textual y visual; suficientes textual y visual, y textual; características de texto alternativo, navegación estructurada, tabla de contenido, orden de lectura y transformabilidad; peligros ninguno. No declara descripción larga, audio sincronizado ni conformidad, porque no ha evaluado todos los criterios.

**Paso 6, resumen.** «Veinte recetas con encabezados y listas de ingredientes y pasos. Las fotografías informativas tienen descripción; las de ambiente están marcadas como decorativas. No hay audio ni vídeo. La tabla de equivalencias no se ha probado con línea braille. No se ha declarado conformidad con un estándar. Si encuentras una barrera, escríbenos».

**Paso 7, respaldo.** Para cada valor anota la prueba y la fecha en `respaldo-metadatos.md`.

**Antes y después.** Antes: cinco afirmaciones falsas. Después: menos etiquetas y todas comprobables. Teresa puede decidir sabiendo qué encontrará.

### Caso 2: una discrepancia de versión

Ficticio. Un colega copia de una plantilla la frase de conformidad con una versión antigua de las pautas y añade características que el libro no tiene. Al validar, la herramienta señala que falta la propiedad de peligros. Gabriel añade «desconocido» porque aún no revisó el único vídeo, y lo revisa después: no tiene destellos ni movimiento intenso, pero sí sonido que se reproduce solo. Corrige el vídeo para que no arranque solo y cambia a los valores que describen la ausencia de cada peligro, comprobada uno a uno. La lección: «desconocido» es un estado temporal honesto, no un destino.

### Caso 3: responder a una queja

Ficticio. Teresa escribe otra vez: en la nueva edición el recetario anuncia descripciones, pero la receta del pan tiene una foto de la miga que el texto no describe. Gabriel no discute. Abre el archivo y confirma que la imagen quedó marcada como decorativa por un error al reemplazar la foto. Corrige la descripción, revisa las otras treinta imágenes para buscar el mismo patrón, vuelve a validar y actualiza la fecha del respaldo. Responde a Teresa con lo que cambió, cuándo estará disponible la nueva versión y cómo descargarla si la tienda lo permite. Añade un paso al flujo: cada vez que se sustituya una imagen, se revisa su alternativa antes de publicar.

El metadato anterior no era falso cuando se escribió; dejó de serlo al cambiar el libro. Por eso la fecha y la versión son parte de la información.

## Práctica

### Taller: bloque completo con respaldo

**Materiales.** Tu EPUB, el inventario de la clase sobre pautas, los resultados de tus pruebas, un editor EPUB, el validador y, si puedes, una herramienta de comprobación de accesibilidad.

**Tiempo.** Unas dos horas.

1. **Inventario (20 min).** Lista el contenido no textual y lo que se mueve o suena.
2. **Comprobación (30 min).** Verifica cada rasgo que piensas declarar.
3. **Selección de valores (20 min).** Con el vocabulario vigente.
4. **Resumen (20 min).** En lenguaje claro, con pendientes.
5. **Escritura (15 min).** Inserta en el paquete.
6. **Validación y cotejo (15 min).** Valida y compara con el libro abierto.
7. **Respaldo (15 min).** Completa la tabla valor-prueba.

**Entregables.** `metadatos-accesibilidad.xml`, `respaldo-metadatos.md` y el EPUB actualizado.

## Ejercicios

### 1. ¿Modo de acceso o suficiente?

Para cinco libros imaginarios, escribe los modos.

**Criterio:** los suficientes justificados por la presencia o ausencia de alternativas. **Pista:** si falta una descripción esencial, lo textual no basta.

### 2. Detectar falsedades

Se te da un bloque que declara audio sincronizado y descripción larga en una novela sin imágenes ni audio.

**Criterio:** señalas cada error y propones corrección. **Solución:** elimina ambos; en su lugar, navegación y transformabilidad si se probaron.

### 3. Resumen claro

Reescribe: «Accesibilidad WCAG AA total».

**Criterio:** dice qué hay, qué falta, qué se probó y cómo avisar, sin siglas sin explicar. **Pista:** máximo cien palabras.

### 4. Peligros

Decide qué declarar para un libro con un GIF y un audio de ambiente.

**Criterio:** cada peligro evaluado y la razón. **Pista:** no uses «ninguno» sin mirar.

### 5. Ficha para una biblioteca

Traduce tus valores a cuatro frases para un catálogo.

**Criterio:** coinciden exactamente con el bloque. **Solución:** una frase por dimensión: modos, navegación, imágenes, peligros.

### 6. Cambio de versión

Añades un mapa sin descripción. ¿Qué metadatos cambian?

**Criterio:** identificas modo suficiente, resumen y, si aplica, conformidad. **Pista:** revisa también la característica de texto alternativo.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Valores copiados de una plantilla | Se confunde la forma con la evidencia | Partir del inventario |
| Se declara texto suficiente con fotos sin describir | No se cotejó | Revisar cada imagen |
| Peligros en «ninguno» sin mirar | Se completa por cumplir | Evaluar o usar desconocido temporalmente |
| Resumen publicitario | Presión comercial | Decir hechos y pendientes |
| Conformidad declarada tras validar | Validez no es accesibilidad | Evaluar criterios e indicar evaluador |
| Metadatos desactualizados | No hay revisión por versión | Añadir paso al flujo |
| Solo en la ficha de la tienda | Falta en el archivo | Incluir en el paquete |

El más grave es el primero combinado con el segundo: una plantilla que promete lo que nadie comprobó. Además de daño a la persona lectora, puede tener consecuencias según la ley y los contratos aplicables. El segundo problema serio es la omisión: trabajo bien hecho que nadie puede encontrar.

## Autoevaluación

**1. ¿Qué diferencia hay entre modo de acceso y modo suficiente?**

<details><summary>Respuesta</summary>

El primero describe los sentidos que el contenido exige tal como está; el segundo, las combinaciones con las que se puede acceder a todo lo esencial.

</details>

**2. ¿Cuáles son los metadatos obligatorios en la versión 1.1 consultada?**

<details><summary>Respuesta</summary>

Modo de acceso, características de accesibilidad y peligros; resumen y modos suficientes son recomendados. Conviene comprobar la versión vigente.

</details>

**3. ¿Qué significa declarar texto alternativo como característica?**

<details><summary>Respuesta</summary>

Que las imágenes informativas tienen alternativas útiles, no que alguna la tenga ni que existan atributos vacíos.

</details>

**4. ¿Cuándo usar «desconocido» en peligros?**

<details><summary>Respuesta</summary>

Cuando no se ha podido comprobar; no se combina con otros valores y conviene resolverlo pronto.

</details>

**5. Un validador no da errores. ¿Puedes declarar conformidad?**

<details><summary>Respuesta</summary>

No. Hay que evaluar los criterios de accesibilidad e indicar quién evaluó.

</details>

**6. ¿Por qué un buen resumen menciona lo que falta?**

<details><summary>Respuesta</summary>

Porque permite decidir: la persona sabe qué barreras puede encontrar y busca otra vía si lo necesita.

</details>

**7. ¿Sirven los metadatos de un EPUB para su audiolibro?**

<details><summary>Respuesta</summary>

No sin revisar: son objetos distintos con modos y características distintas.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Modo de acceso | access mode | Sentido o sistema por el que se percibe el contenido. |
| Modo suficiente | sufficient access mode | Combinación de modos que basta para acceder a lo esencial. |
| Característica de accesibilidad | accessibility feature | Rasgo presente que facilita el acceso. |
| Peligro | accessibility hazard | Contenido que puede causar daño o malestar: destellos, movimiento o sonido. |
| Resumen de accesibilidad | accessibility summary | Explicación en lenguaje claro para personas. |
| Conformidad | conformance | Cumplimiento declarado de un estándar. |
| Evaluador | certifier | Persona o entidad que comprobó la conformidad. |
| Descubribilidad | discoverability | Capacidad de que un libro pueda encontrarse por sus rasgos. |
| Transformabilidad | display transformability | Posibilidad de cambiar el aspecto del texto. |

## Evidencia y criterio de aceptación

El artefacto son `metadatos-accesibilidad.xml` y `respaldo-metadatos.md`.

Lista de verificación:

- Están modo de acceso, características y peligros.
- El resumen es claro e incluye pendientes.
- Los modos suficientes se justifican.
- Cada valor tiene una prueba anotada.
- No se declara conformidad sin evaluación e identificación del evaluador.
- El EPUB valida con el bloque insertado.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Veracidad | Hay afirmaciones sin prueba | Todas probadas | Con fecha, método y versión |
| Resumen | Vago o publicitario | Claro y concreto | Útil para decidir y con vía de contacto |
| Mantenimiento | Sin plan | Revisión por versión | Integrada en el flujo y en los canales |

## Límites

No cubre en detalle los formatos de intercambio comercial ni los sistemas de cada tienda o biblioteca, que cambian; verificar vigencia. El vocabulario y la especificación evolucionan, así que consulta la versión vigente antes de cada proyecto. Las obligaciones legales dependen de la ley aplicable y esto no es asesoría legal.

La inteligencia artificial puede rellenar metadatos con aplomo y sin haber comprobado nada; si la usas para redactar el resumen, verifica cada frase y declara el uso. Sobre ética: no uses los metadatos como publicidad. Sobre privacidad: el registro de pruebas con personas no debe exponer sus datos.

### ¿Puedo declarar características parciales?

El vocabulario describe lo presente; una característica que solo cubre parte del material conviene explicarla en el resumen o, si es engañosa, no declararla.

### ¿Los metadatos hacen accesible el libro?

No. Solo lo describen. Primero el libro, después la descripción.

## Fuentes

- W3C, *EPUB Accessibility 1.1*, https://www.w3.org/TR/epub-a11y-11/ . Qué respalda: metadatos obligatorios y recomendados, declaración de conformidad y evaluador (oficial, consultada el 2026-12-26).
- W3C, *EPUB Accessibility 1.2*, historial de publicación, https://www.w3.org/standards/history/epub-a11y-12/ . Qué respalda: que existe una versión posterior en fase de recomendación candidata; comprueba cuál está vigente antes de declarar conformidad (oficial, consultada el 2026-12-26 mediante búsqueda web).
- W3C, Accessibility Discoverability Vocabulary Community Group, *Accessibility Discoverability Vocabulary for Schema.org*, informe de julio de 2023, https://www.w3.org/community/reports/a11y-discov-vocab/CG-FINAL-vocabulary-20230718/ . Qué respalda: los valores de modos, características y peligros (oficial, consultada el 2026-12-26).
- W3C, *EPUB 3.3*, https://www.w3.org/TR/epub-33/ . Qué respalda: la ubicación de los metadatos en el documento del paquete (oficial, consultada el 2026-12-26).
- EDItEUR, *ONIX for Books*, listas de códigos sobre accesibilidad. Qué respalda: que el intercambio comercial tiene códigos propios (sugerida, no consultada en esta versión).
- DAISY Consortium, *Accessible Publishing Knowledge Base*. Qué respalda: prácticas para escribir metadatos y resúmenes (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Se apoya en Accesibilidad: principios WCAG y EPUB Accessibility, Texto alternativo y descripciones de imágenes y Lectores de pantalla y pruebas con usuarios, y se conecta con Ficha del libro y metadatos, del bloque de producción, y con el bloque de metadatos, identificadores y descubribilidad.

La siguiente es Normativa de accesibilidad: European Accessibility Act y otras. Verás qué obligaciones pueden afectar a tus libros y por qué la información veraz sobre su accesibilidad también es parte de ese cumplimiento, siempre según la ley aplicable.

---

<div align="center">

**[← Clase 26.14](../../26/14/README.md) · [📘 Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.16 →](../../26/16/README.md)**

[⏮ Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [Bloque 27 ⏭](../../../partes/27-metadatos-identificadores-y-descubribilidad.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
