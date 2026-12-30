<div align="center">

# 📗 Clase 25.27 — QA digital

**Bloque 25 · Software y producción editorial · clase 27 de 29**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 25.26](../../25/26/README.md) · [📘 Bloque 25](../../../partes/25-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 25.28 →](../../25/28/README.md)**

[⏮ Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [Bloque 26 ⏭](../../../partes/26-tipografia-diseno-y-produccion-fisica.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Jefe/a de proyectos editoriales](../../../roles/jefe-proyectos-editoriales.md) · [Diseñador/a editorial y maquetador/a](../../../roles/disenador-editorial-maquetador.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Director/a de audiolibro y productor/a de audio](../../../roles/director-produccion-audio.md)

## Antes de empezar

A lo largo del bloque produjiste EPUB, PDF, imágenes y hojas de estilo, y aprendiste a convertir, editar y organizar. En cada clase hubo una pequeña revisión. Esta clase la convierte en un método. **QA** viene de la expresión inglesa que se traduce como aseguramiento de la calidad; aquí lo usamos en sentido práctico: comprobar, con casos definidos y registro, que un archivo digital funciona antes de que lo reciba alguien.

El caso conductor es el de Nicanor Ruiz, personaje inventado, que publica una guía breve de senderos de su comarca en EPUB. La abrió en su ordenador, pasó las páginas y la envió a sesenta suscriptores. En dos días le escriben tres: en un teléfono los mapas salen diminutos, el enlace a la lista de refugios no hace nada y, con fondo oscuro, los recuadros de advertencia no se leen. Las tres cosas estaban en el archivo cuando él lo «revisó».

Vas a producir un archivo llamado `informe-qa.md`, con casos de prueba, entornos, hallazgos, correcciones y una decisión de salida.

Necesitas un EPUB de prueba, al menos dos lectores en dos tipos de pantalla y, si puedes, el validador EPUBCheck. Si no puedes instalarlo, anota esa comprobación como pendiente; no la des por hecha.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Distinguir validar, probar y revisar, y decir qué demuestra cada cosa.
2. Escribir casos de prueba con pasos, entorno y resultado esperado.
3. Elegir una matriz de entornos razonable según tu público.
4. Comprobar enlaces, navegación, imágenes, metadatos y accesibilidad básica.
5. Registrar hallazgos que otra persona pueda reproducir.
6. Priorizar por severidad y alcance, corregir en la fuente y volver a probar.
7. Decidir si un archivo sale, declarando lo que no se probó.

## Por qué importa

Un libro impreso defectuoso se ve. Uno digital puede ser perfecto en tu pantalla y fallar en otra, porque cada aplicación interpreta a su manera. Quien lo recibe no sabe si el problema es su aparato: supone que el libro está mal hecho.

Para las personas que leen con lector de pantalla o con letra muy grande, un defecto puede no ser una molestia sino una barrera completa. Un índice que no navega o una imagen sin descripción las deja fuera.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Validación | Un programa verifica reglas del formato | Detecta errores invisibles a simple vista |
| Casos de prueba | Pasos y resultado esperado escritos | Hacen repetible la revisión |
| Matriz de entornos | Combina aparatos, aplicaciones y ajustes | Descubre fallos que un solo equipo no muestra |
| Enlaces y navegación | Se recorre cada destino | Son lo primero que se rompe |
| Accesibilidad | Estructura, alternativas y contraste | Determina quién puede leer |
| Registro | Hallazgo, causa, corrección y nueva prueba | Demuestra lo hecho y evita recaídas |

## La idea, paso a paso

### Tres verbos distintos

**Validar** es pasar una herramienta que compara el archivo con las reglas de su formato. **Probar** es usarlo en un entorno real y observar si se comporta como esperas. **Revisar** es leer con criterio para detectar errores de contenido.

Ninguno sustituye a otro. Un EPUB puede validar y tener el capítulo tres duplicado. Puede probarse bien en una aplicación permisiva y contener un error que otra rechaza. Puede estar impecablemente escrito y no abrir.

Cuando alguien diga «ya está revisado», pregunta cuál de las tres cosas hizo, sobre qué versión y dónde. La respuesta suele ser más estrecha que la afirmación.

![Cuatro niveles de control de calidad de un archivo digital: validez técnica, funcionamiento, contenido y experiencia de uso](../../../assets/diagramas/clases/25-27-1.svg)

Las capas ordenan las comprobaciones desde la más mecánica hasta la más humana. La conclusión es que conviene empezar por abajo: no tiene sentido juzgar la comodidad de lectura de un archivo que no cumple el formato, porque su corrección puede cambiarlo todo. La figura deja de valer como orden rígido, ya que un problema de contenido grave puede descubrirse primero y obligar a regenerar.

### Qué significa que funcione

Antes de probar, define qué prometes. «Que se vea bien» no se puede comprobar. «En los lectores elegidos abre sin aviso de error, el índice lleva a cada capítulo, los enlaces internos van y vuelven, las imágenes caben en pantalla y el texto se lee con fondo claro y oscuro» sí.

Esas promesas son los **criterios de aceptación**. Se escriben antes, para no ajustarlos después a lo que salió. Nicanor no tenía ninguno: su criterio implícito era «lo abro y pasa las páginas».

### Casos de prueba

Un **caso de prueba** describe una comprobación concreta: identificador, qué se verifica, condiciones de partida, pasos, resultado esperado y resultado obtenido.

> Caso 07. Enlace a refugios. Partida: libro abierto en el capítulo 2. Pasos: pulsar «lista de refugios»; pulsar el enlace de regreso. Esperado: se muestra el comienzo de la lista y el regreso vuelve al párrafo de origen.

Parece mucho para un enlace. Su valor aparece la segunda vez: tras corregir, cualquiera repite exactamente lo mismo. También permite repartir el trabajo y saber qué quedó sin hacer.

No escribas cientos. Cubre cada tipo de elemento de tu libro al menos una vez y todos los casos donde un fallo sería grave. En una guía de senderos, los teléfonos de emergencia y las advertencias se comprueban uno por uno, no por muestra.

Añade casos de borde, los que están en el límite: el primer y último capítulo, la nota más larga, la tabla más ancha, la imagen más grande, el título con caracteres especiales.

### La matriz de entornos

Un **entorno** es la combinación de aparato, sistema, aplicación, versión y ajustes. No puedes probarlos todos. Elige por dos criterios: lo que usa tu público y lo que más difiere entre sí.

Para la guía de Nicanor, una matriz razonable tiene un teléfono pequeño, un lector de tinta electrónica si sus suscriptores lo usan y un ordenador; al menos dos aplicaciones con motores distintos; y los ajustes extremos de letra y fondo. Puede preguntar a algunos suscriptores con qué leen: es más fiable que suponer.

| Entorno | Pantalla | Qué revela |
| --- | --- | --- |
| Teléfono | Estrecha | Tablas, imágenes, palabras largas |
| Tinta electrónica | Sin color | Información transmitida solo por color, contraste |
| Ordenador | Ancha | Imágenes pixeladas, líneas muy largas |
| Fondo oscuro | Cualquiera | Colores forzados, imágenes con fondo |
| Letra máxima | Cualquiera | Cortes, superposiciones, sangrías fijas |

Los emuladores y vistas previas ayudan y no equivalen al aparato. Anota siempre cuál usaste. Las versiones de las aplicaciones cambian; un resultado vale para la que probaste, en esa fecha.

### Validación técnica

Para EPUB, la herramienta de referencia es **EPUBCheck**, mantenida para el consorcio W3C. Lee el paquete y señala errores y advertencias: archivos declarados que faltan, identificadores repetidos, marcado mal formado, enlaces internos a destinos inexistentes.

```bash
epubcheck guia-senderos.epub
```

Lee los mensajes desde el primero, porque un solo fallo puede producir muchos. Cada mensaje indica archivo y, a menudo, línea. Corrige, regenera y vuelve a pasar. Un error se corrige; una advertencia se entiende y se decide, por escrito.

No confundas «sin errores» con «bueno». El validador no sabe si el mapa es el correcto ni si el texto alternativo dice algo útil.

Para PDF, el equivalente es la comprobación previa o *preflight* contra un perfil, como viste con InDesign y con los originales para imprenta: fuentes incrustadas, resolución, espacio de color, sangrado. Para un PDF de lectura en pantalla interesan además las etiquetas de estructura y los marcadores.

### Enlaces y navegación

Prueba dos tablas de contenido, porque un EPUB puede tener una para el menú de la aplicación y otra visible en el texto. Pulsa cada entrada y comprueba que llega al comienzo, no a mitad de la página anterior.

Recorre los enlaces internos en ambos sentidos. En notas, la llamada lleva a la nota correcta, con el mismo número, y el regreso vuelve a su sitio.

Los enlaces externos se pulsan uno por uno con conexión. Una dirección puede haber cambiado desde que se escribió. Comprueba además que el texto del enlace dice adónde va: «lista de refugios de la zona norte» informa; «aquí» no. Para libros que vivirán años, pregúntate si el enlace es imprescindible y ofrece la información esencial en el propio texto.

### Imágenes y tablas

De cada imagen comprueba cinco cosas: que aparece, que es la correcta, que cabe sin salirse, que se lee lo que debe leerse y que tiene texto alternativo adecuado. Un mapa con nombres minúsculos es ilegible en un teléfono aunque la imagen esté «bien»: quizá necesite recortes por zonas o una descripción del recorrido en texto.

En las tablas, mira si las columnas se comprimen hasta partir palabras, si los encabezados siguen identificables y si alguna celda se pierde fuera de la pantalla.

### Metadatos

Abre los datos del libro en al menos una aplicación: título, autoría, lengua, portada, descripción, identificador, fecha. Comprueba que no quedaron los de una plantilla. Una lengua mal declarada hace que el lector de voz pronuncie el español con las reglas de otro idioma.

Coteja con la ficha oficial de la publicación: el archivo, la tienda o la web no deben decir cosas distintas. Las exigencias de cada plataforma sobre metadatos cambian; revisa las vigentes y anota la fecha de consulta.

### Accesibilidad básica

No hace falta ser especialista para detectar las barreras más frecuentes:

Primero, la estructura: encabezados reales y en orden. Segundo, las imágenes: alternativa en las informativas y vacía en las decorativas. Tercero, el color: ninguna información depende solo de él, y el texto contrasta con el fondo. Cuarto, la escala: con letra grande no se corta ni se superpone nada. Quinto, la lengua declarada, también en los fragmentos en otra lengua. Sexto, el orden de lectura coincide con el orden lógico. Séptimo, los enlaces se entienden fuera de contexto.

La prueba más reveladora es escuchar un capítulo con la función de lectura en voz alta o un lector de pantalla. Notarás listas que no se anuncian como listas, imágenes leídas como nombres de archivo y abreviaturas incomprensibles.

Las referencias formales son las pautas WCAG y la especificación de accesibilidad de EPUB. Herramientas como Ace, de DAISY, automatizan parte de la comprobación. Ninguna herramienta certifica sola que un libro sea accesible, y las obligaciones legales dependen del país y del tipo de publicación; no es asesoría legal.

### Contenido: comparar contra la fuente

Comprueba que está todo y en orden: número de capítulos, primer y último párrafo de cada uno, número de notas, figuras y tablas. Un archivo puede perder una sección entera en una conversión sin que nada lo indique.

Una forma rápida es comparar recuentos y, si puedes extraer el texto, compararlo con la fuente aprobada. Busca además restos de trabajo: marcas como «pendiente», comentarios visibles, nombres de archivo en el cuerpo, caracteres extraños que delatan un problema de codificación.

### Probar el PDF

El PDF conserva la página, así que sus defectos son de otra clase. No hay reajuste que rompa una tabla, pero sí pueden faltar caracteres, salir borrosa una imagen o quedar un folio que no coincide con el índice. Y según su destino se prueban cosas distintas: un PDF para imprenta y uno para leer en pantalla no tienen los mismos criterios.

Para imprenta, comprueba el tamaño de página, que todas las fuentes estén incrustadas, la resolución efectiva de las imágenes, el espacio de color pedido, el sangrado y el número de páginas. Después recorre el documento en vista de dos páginas: folios que alternan bien, encabezados que corresponden al capítulo, páginas en blanco donde deben estar y ninguna donde no.

Para pantalla importan además los marcadores que permiten saltar entre capítulos, los enlaces activos, el título que muestra la ventana y la posibilidad de seleccionar y buscar texto. Prueba a copiar un párrafo y pegarlo en un editor. Si salen letras cambiadas, palabras pegadas o líneas en desorden, la extracción está dañada, y eso afecta a quien busca y a quien usa un lector de pantalla.

Las etiquetas de estructura de un PDF son las que indican qué es un encabezado, una lista o una figura y en qué orden se leen. Que el documento esté etiquetado no asegura que esté bien etiquetado. Se comprueba con las herramientas de accesibilidad del programa que tengas y, sobre todo, escuchándolo.

Imprime una muestra cuando el destino sea el papel. La pantalla engaña en tamaño de letra, grosor de líneas finas y grises muy claros.

### Quién prueba y cuándo

Quien produjo un archivo es un mal probador de ese archivo. No por descuido: conoce la ruta que funciona, sabe qué esperar y completa con la memoria lo que falta. Una persona ajena pulsa donde no estaba previsto, cambia un ajuste que tú nunca tocas y lee la frase que tú ya no lees.

Si trabajas solo, separa en el tiempo. Deja pasar al menos una noche, cambia de aparato y sigue los casos escritos sin saltarte ninguno. No es lo mismo que otra mirada, pero es mejor que probar al terminar de exportar.

El momento también cuenta. Si todas las pruebas se hacen el último día, cada hallazgo es una crisis. Prueba pronto con una muestra que contenga los elementos difíciles, repite al tener el primer archivo completo y reserva la ronda final para confirmar. Los defectos de estructura o de hoja de estilo que aparecen temprano cuestan minutos; los mismos, después de ajustar cuarenta capítulos, cuestan días.

Deja tiempo para una ronda más de la prevista. Si el calendario solo admite probar una vez, admite en realidad publicar con lo que salga.

### Reproducir y aislar

Ante un fallo raro, la tentación es cambiar cosas hasta que desaparezca. Así puedes esconderlo sin entenderlo. El camino más corto es aislar. Repite el fallo anotando los pasos exactos. Cambia una sola variable: otro aparato, otra aplicación, otro tamaño de letra. Después reduce el archivo: deja solo el capítulo afectado, luego solo el bloque afectado. Cuando tienes un archivo de diez líneas que falla, la causa suele estar a la vista.

Guarda ese archivo mínimo. Sirve para preguntar a otra persona sin enviar el libro entero, para informar a quien mantiene la aplicación y para volver a probar en el futuro. Si contiene texto ajeno, sustitúyelo por texto inventado que conserve la estructura.

A veces descubrirás que el fallo no está en tu archivo sino en la aplicación. Entonces las opciones son simplificar, documentar la diferencia o recomendar otra forma de lectura. Lo que no conviene es retorcer el libro para una sola aplicación hasta romperlo en las demás.

### Listas de verificación que no se vuelven rutina

Una lista evita olvidos y, repetida, se rellena sin mirar. Para que siga viva, formula cada punto como una acción con resultado observable: en lugar de «imágenes: correctas», «abrí cada imagen en el teléfono y leí sus etiquetas». Anota el número de elementos comprobados cuando sea posible: «23 de 23 notas» dice más que una marca.

Revisa la lista al cerrar cada proyecto. Lo que se escapó entra; lo que nunca ha encontrado nada y no protege de un daño serio puede salir o pasar a muestreo. Una lista de ochenta puntos que se marca de memoria es peor que una de veinte que se ejecuta.

Conserva también las listas completadas. Cuando aparezca un problema meses después, sabrás si se comprobó, con qué versión y quién lo hizo, sin necesidad de reconstruirlo.

### Muestreo: cuando no se puede mirar todo

En un libro largo no siempre es posible leer cada página en cada entorno. Se muestrea, y conviene hacerlo con criterio. Combina tres tipos de muestra: los elementos especiales, todos; los bordes, como comienzos y finales de capítulo; y algunas zonas elegidas al azar, que detectan lo que no se te ocurrió buscar.

Lo que es crítico no se muestrea. Cifras de seguridad, datos de contacto, créditos, permisos y enlaces de descarga se verifican uno a uno. Si la muestra encuentra un fallo, pregúntate si es aislado o de una familia: una nota rota por un patrón mal aplicado anuncia otras. Entonces busca todas las de su clase, preferiblemente con una comprobación automática como las que viste en la clase de automatización.

Declara el muestreo en el informe. «Se revisaron los capítulos 1, 4 y 9 completos y todas las tablas» permite entender qué garantiza la revisión y qué no.

### Después de publicar

El control de calidad no termina con la entrega. Quien lee encontrará cosas. Facilita que las comunique, con una dirección y tres preguntas: en qué aparato lee, dónde está el problema y qué esperaba. Responde aunque sea para confirmar la recepción.

Cada aviso se registra, se reproduce y se clasifica con las mismas reglas que los tuyos. No publiques una versión nueva por cada errata leve: reúne correcciones y publica con un número de versión y una nota de cambios. Lo bloqueante, en cambio, no espera. Cómo se actualiza un libro ya distribuido depende de cada canal, y las condiciones de las plataformas cambian; consulta las vigentes.

Por último, convierte cada fallo escapado en una mejora del método. Pregunta qué caso lo habría detectado y por qué no existía o no se ejecutó. La respuesta suele ser una línea nueva en la lista o un entorno que faltaba.

### Registrar hallazgos

Un hallazgo útil responde: qué se observó, dónde, en qué entorno, cómo reproducirlo, qué se esperaba y qué gravedad tiene. «Los mapas se ven mal» obliga a preguntar todo. «Capítulo 3, figura 2: en el teléfono, con letra media, los topónimos del mapa no se distinguen; se esperaba poder leerlos al ampliar y la aplicación no permite ampliar» se puede trabajar.

Adjunta una captura cuando ayude, sin datos personales en pantalla.

![Cuatro cuadrantes que cruzan la gravedad de un fallo con la cantidad de entornos afectados para decidir qué corregir primero](../../../assets/diagramas/clases/25-27-3.svg)

La matriz ayuda a ordenar el trabajo cuando hay más hallazgos que tiempo. La conclusión es que la gravedad manda sobre la frecuencia en los extremos: un teléfono de emergencia erróneo se corrige aunque solo falle en un sitio. La figura deja de valer si ese único entorno es el que usa casi todo tu público; entonces cuenta como «muchos».

Define la gravedad antes. **Bloqueante**: impide leer o entrega información falsa o peligrosa. **Grave**: dificulta una función importante. **Leve**: afecta al aspecto sin comprometer la comprensión.

### Corregir y volver a probar

![Ciclo de cinco pasos: detectar, reproducir, corregir en la fuente, regenerar y volver a probar, con regreso al inicio](../../../assets/diagramas/clases/25-27-2.svg)

El ciclo muestra que corregir no cierra un hallazgo: hay que regenerar y comprobar. La conclusión es que el arreglo se hace en la fuente; si parcheas el archivo generado, la próxima exportación lo deshace. La figura deja de valer en el caso de un archivo sin fuente disponible, donde solo cabe editar el resultado y dejarlo documentado.

Tras un cambio, repite el caso que falló y un conjunto corto de casos básicos: abre, valida, índice, un enlace, una imagen. Es la **prueba de regresión**: busca daños colaterales. Un ajuste en la hoja de estilo para los recuadros puede alterar las citas.

Cambia el número de versión en cada regeneración que salga de tus manos. Así, cuando un lector escriba, sabrás qué archivo tiene.

### La decisión de salida

Al final alguien decide. El informe resume cuántos casos se ejecutaron, cuántos pasaron, qué hallazgos quedan abiertos, qué no se probó y la decisión: sale, sale con limitaciones declaradas o no sale.

Declarar lo no probado es honradez técnica. «No se probó en lectores de tinta electrónica» permite a otra persona completar la prueba o asumir el riesgo sabiendo que existe.

Después de publicar, ofrece un canal para informar de errores, registra cada aviso como un hallazgo más y añade el caso correspondiente a tu lista, para que no vuelva a escaparse.

### Automatizar parte de la revisión

Algunas comprobaciones son mecánicas y conviene delegarlas: que cada imagen tenga atributo de texto alternativo, que no queden marcas de trabajo en el texto, que los archivos no superen un peso acordado, que la numeración de figuras sea correlativa. Un guion que solo lee y lista problemas puede ejecutarse en cada regeneración sin riesgo.

Ten presente qué no ve. Puede contar que existe un texto alternativo y no saber si dice algo útil. Puede comprobar que un enlace responde y no si la página a la que llega sigue siendo la que querías citar. Por eso los resultados automáticos entran en el informe con su alcance escrito, y la lista manual conserva los casos que piden juicio.

También la herramienta se prueba. Introduce a propósito un fallo en una copia, como una imagen sin alternativa, y confirma que lo señala. Una comprobación que nunca ha fallado puede estar mirando en el sitio equivocado.

### El límite de lo razonable

Siempre queda algo por probar. Saber parar también es parte del método. Se para cuando los criterios escritos se cumplen, los hallazgos bloqueantes y graves están resueltos o declarados, y la última ronda no ha descubierto nada de una familia nueva. No se para porque sea tarde y nadie quiera mirar más, o, si ocurre así, el informe lo dice.

Si cada ronda sigue sacando fallos graves, el problema no está en la cantidad de pruebas sino antes: una fuente desordenada, una hoja de estilo frágil o una cadena con pasos manuales. Probar más no arregla el origen. Vuelve a él, corrige el método y empieza una ronda limpia. El informe de calidad sirve así para algo más que para este libro: muestra qué parte de tu forma de producir conviene cambiar.

## Ejemplo guiado

La guía, los senderos, los teléfonos y los lectores de este caso son ficticios.

Nicanor escribe primero sus criterios. Después valida y obtiene un error: un enlace apunta a un identificador que no existe. Es el de los refugios. El encabezado de destino se llamaba `refugios` y, al renombrar el capítulo, la herramienta generó otro identificador. Antes:

```html
<a href="cap05.xhtml#refugios">aquí</a>
```

Después:

```html
<a href="cap05.xhtml#lista-refugios">lista de refugios</a>
```

Fija el identificador a mano en la fuente para que no dependa del título, y aprovecha para que el texto del enlace diga adónde lleva.

Luego ejecuta los casos en el teléfono. Los mapas miden lo que la pantalla y los nombres no se leen. La causa no está en la hoja de estilo: el mapa fue pensado para una hoja apaisada. Decide dividirlo en tres tramos y añadir bajo cada uno una descripción del recorrido, que además sirve a quien no ve la imagen.

Con fondo oscuro, los recuadros tienen fondo amarillo claro declarado y el texto hereda el color claro de la aplicación. Antes y después:

```css
.aviso { background-color: #fff3c4; }
.aviso { border: 0.15em solid; padding: 0.6em; margin: 1em 0; }
.aviso::before { content: "Atención: "; font-weight: bold; }
```

La primera regla es la antigua. Las otras dos la sustituyen: un borde que toma el color del texto funciona en ambos fondos. La palabra «Atención» generada por estilo no será leída en todas las aplicaciones, así que en la segunda ronda Nicanor la escribe en el propio texto y elimina la tercera regla. Lo descubrió al escuchar el capítulo.

Su registro:

| Hallazgo | Gravedad | Causa | Estado tras nueva prueba |
| --- | --- | --- | --- |
| Enlace a refugios sin destino | Grave | Identificador regenerado | Corregido y verificado |
| Topónimos ilegibles en teléfono | Grave | Imagen pensada para hoja ancha | Corregido en tres tramos |
| Avisos ilegibles en fondo oscuro | Bloqueante | Fondo fijo sin color de texto | Corregido y verificado |
| Un número de emergencia incompleto | Bloqueante | Error en la fuente | Corregido; verificados todos |

El cuarto no lo reportó nadie. Apareció porque el caso «comprobar cada teléfono contra la fuente oficial» obligaba a mirarlos uno a uno. Nicanor envía la versión 2 con una nota que dice qué se corrigió.

### Segundo caso: la comprobación que faltó en la versión 2

Dos semanas después de la versión 2, una suscriptora, también ficticia, escribe: el índice de su lector muestra un capítulo llamado «Sin título» antes del primero. Nicanor revisa sus casos. Había comprobado que cada entrada del índice llevaba a su capítulo, pero no que no sobraran entradas. La formulación miraba en una sola dirección.

Reproduce el fallo y lo aísla: en la fuente quedó un encabezado vacío, resto de dividir los mapas. En su aplicación habitual no se mostraba; en la de ella, sí. Borra el encabezado, regenera y reescribe el caso:

> Caso 03, índice. Esperado: el número de entradas es igual al de capítulos y apartados previstos, ninguna vacía ni repetida, y cada una lleva a su comienzo.

Cuenta las entradas en dos aplicaciones, ejecuta el conjunto de regresión y publica la versión 3 con una nota de una línea. Lo importante no es el encabezado borrado, sino que el caso mejorado detectará la próxima vez lo que antes pasaba inadvertido.

Guarda la costumbre de leer cada caso preguntando qué fallo se le podría escapar. Comprobar que algo está no comprueba que no sobre, y comprobar que abre no comprueba que esté entero.

### Cómo presentar el informe

Quien decide no siempre leerá veinte casos. Pon arriba la versión, la fecha, la recomendación y los problemas abiertos en lenguaje llano; debajo, el detalle. Distingue los hechos, lo que viste, de las hipótesis sobre la causa. Un informe que dice «la imagen no se amplía en esta aplicación; sospecho que es limitación suya y no la he confirmado» permite decidir sin engaños.

## Práctica

### Materiales

El EPUB de prueba del bloque, dos aplicaciones de lectura en dos pantallas, EPUBCheck si está disponible y una plantilla de informe.

### Pasos y tiempos

**1. Criterios (15 minutos).** Escribe entre cinco y ocho condiciones de aceptación.

**2. Matriz (10 minutos).** Define entornos con nombre y versión.

**3. Casos (30 minutos).** Redacta al menos doce, cubriendo cada tipo de elemento y tres casos de borde.

**4. Validación (10 minutos).** Pasa el validador o anota que queda pendiente y por qué.

**5. Ejecución (40 minutos).** Ejecuta los casos y anota resultado y hallazgos. Escucha un capítulo en voz alta.

**6. Corrección (30 minutos).** Prioriza, corrige en la fuente, regenera y repite casos y regresión.

**7. Decisión (10 minutos).** Redacta el resumen y la lista de lo no probado.

### Entregables

`informe-qa.md`, el archivo antes y después, la salida del validador si la hay y las capturas.

## Ejercicios

**Ejercicio 1. Clasificar.** Di si es validar, probar o revisar: detectar una etiqueta sin cerrar, ver que una tabla se sale en el teléfono, notar que un nombre está mal escrito. Criterio: explicas qué método no lo habría visto.

**Ejercicio 2. Escribir casos.** Redacta tres casos para notas, imágenes y cambio de fondo. Criterio: otra persona los ejecuta sin preguntarte.

**Ejercicio 3. Reproducible.** Mejora el hallazgo «a veces se corta». Criterio: incluye entorno, pasos, esperado y observado. Pista: «a veces» suele esconder un ajuste.

**Ejercicio 4. Priorizar.** Ordena: portada antigua en la ficha, cursiva perdida en un título, dosis errónea en una tabla visible solo en una aplicación, margen ancho en tinta electrónica. Solución comentada: la dosis va primero por el daño posible; la portada afecta a todos; los otros dos se deciden según coste.

**Ejercicio 5. Regresión.** Tras cambiar una regla de párrafo, elige cinco casos a repetir y justifícalos.

**Ejercicio 6. Lo no probado.** Escribe la sección de limitaciones de un informe con dos entornos sin probar. Criterio: dice el riesgo y quién puede cubrirlo.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Lectores encuentran fallos obvios | Se probó en un solo entorno | Matriz según público y diferencias |
| El error reaparece en la versión siguiente | Se parcheó el archivo generado | Corregir en la fuente y regenerar |
| Nadie puede repetir el fallo | Registro sin entorno ni pasos | Plantilla de hallazgo completa |
| Un arreglo rompe otra cosa | No hubo regresión | Repetir un conjunto básico tras cada cambio |
| «Valida» pero falta contenido | Se confundió validar con revisar | Comparar contra la fuente |
| Se publica con fallos conocidos sin saberlo | No hay decisión escrita | Informe con abiertos, no probados y responsable |

El más serio es dar por probado lo que no se probó. El segundo, hacer la revisión quien produjo el archivo y nadie más: conoce el recorrido y evita sin darse cuenta lo que falla.

## Autoevaluación

**1. ¿Qué demuestra una validación sin errores?**

<details><summary>Respuesta</summary>

Que el archivo cumple las reglas que la herramienta comprueba. No demuestra que el contenido esté completo ni que se lea bien.

</details>

**2. ¿Por qué escribir el resultado esperado antes de probar?**

<details><summary>Respuesta</summary>

Para juzgar contra un criterio y no acomodarlo a lo observado.

</details>

**3. ¿Cómo eliges entornos?**

<details><summary>Respuesta</summary>

Según lo que usa tu público y buscando diferencias de pantalla, motor y ajustes que revelen fallos distintos.

</details>

**4. ¿Qué es una prueba de regresión?**

<details><summary>Respuesta</summary>

La repetición de casos básicos tras un cambio para detectar daños en lo que antes funcionaba.

</details>

**5. ¿Qué se pierde si se parchea el EPUB y no la fuente?**

<details><summary>Respuesta</summary>

La corrección desaparece al regenerar y las otras salidas siguen con el error.

</details>

**6. ¿Qué descubres al escuchar un capítulo?**

<details><summary>Respuesta</summary>

Problemas de estructura, alternativas de imagen, lengua y orden de lectura que la vista pasa por alto.

</details>

**7. ¿Cuándo un fallo de un solo entorno es prioritario?**

<details><summary>Respuesta</summary>

Cuando es grave, sobre todo si da información falsa o impide leer, o cuando ese entorno es el principal de tu público.

</details>

**8. ¿Qué debe contener la decisión de salida?**

<details><summary>Respuesta</summary>

Casos ejecutados, hallazgos abiertos, lo no probado, quién decide, la versión y la conclusión.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Aseguramiento de la calidad | quality assurance | Actividades para comprobar que un producto cumple lo acordado |
| Criterio de aceptación | acceptance criterion | Condición verificable para dar algo por bueno |
| Caso de prueba | test case | Comprobación descrita con pasos y resultado esperado |
| Entorno de prueba | test environment | Combinación de aparato, aplicación, versión y ajustes |
| Validación | validation | Comprobación automática contra las reglas de un formato |
| Hallazgo | finding | Diferencia registrada entre lo esperado y lo observado |
| Severidad | severity | Gravedad de las consecuencias de un fallo |
| Prueba de regresión | regression test | Repetición de pruebas tras un cambio |
| Texto alternativo | alt text | Descripción que sustituye a una imagen |

## Evidencia y criterio de aceptación

El artefacto es `informe-qa.md`. Lista de verificación:

- Criterios escritos antes de probar.
- Entornos con nombre y versión.
- Casos con pasos y esperado.
- Validación ejecutada o declarada pendiente.
- Hallazgos reproducibles con gravedad.
- Correcciones en la fuente y nueva prueba.
- Decisión y lista de lo no probado.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Solo «se ve bien», sin entornos ni registro |
| Suficiente | Casos ejecutados en dos entornos y hallazgos corregidos |
| Sólido | Incluye accesibilidad, regresión y limitaciones declaradas |

## Límites

No cubre auditorías formales de accesibilidad, pruebas automatizadas a gran escala, productos interactivos ni el control de calidad de la impresión física. La parte sobre publicación digital profundiza en validación y accesibilidad.

Las herramientas, sus versiones y las exigencias de cada tienda cambian; no se consultaron para esta versión y deben revisarse en su fuente con fecha. Una prueba no demuestra que no haya errores, solo que los casos ejecutados pasaron. Si usas IA para generar casos o resumir hallazgos, revisa que correspondan a tu libro, no subas el manuscrito a servicios sin autorización y declara el uso.

### Preguntas frecuentes

**¿Cuánto QA necesita un libro pequeño?** El proporcional al daño posible. Para una guía con datos de seguridad, más que para un poemario breve.

**¿Puede probar quien no sabe de formatos?** Sí, y conviene: con casos claros, una persona ajena descubre lo que tú ya no ves.

## Fuentes

- W3C, EPUBCheck: respalda la validación del formato EPUB (oficial; verificada: https://www.w3.org/publishing/epubcheck/; consultada el 2026-12-25).
- W3C, especificación EPUB 3 y EPUB Accessibility: respaldan la estructura y los requisitos de accesibilidad (oficial; verificada: https://www.w3.org/TR/epub-33/ , https://www.w3.org/TR/epub-a11y-11/; consultada el 2026-12-25).
- W3C, Web Content Accessibility Guidelines: respaldan los criterios de contraste, alternativas y navegación (oficial; verificada: https://www.w3.org/TR/WCAG22/; consultada el 2026-12-25).
- DAISY Consortium, documentación de Ace: respalda la comprobación automatizada de accesibilidad (oficial; verificada: https://daisy.github.io/ace/; consultada el 2026-12-25).
- ISO 14289, PDF/UA: respalda los requisitos de accesibilidad en PDF (ficha confirmada: https://committee.iso.org/standard/64599.html; consultada el 2026-12-25; contenido no consultado; el título de la ficha respalda la atribución general).
- Glenford J. Myers, The Art of Software Testing: respalda las nociones de caso de prueba y regresión (ficha confirmada: https://lccn.loc.gov/2011017548; consultada el 2026-12-25; contenido no consultado).

## Conexiones y siguiente paso

Se apoya en Sigil, Calibre y HTML/CSS para EPUB, donde corriges; en Colaboración y control de cambios, para registrar decisiones; y conecta con Validación con EPUBCheck y con Lista de verificación final antes de publicar.

Puedes tener un archivo probado y perderlo mañana. La siguiente clase, Copias de seguridad y gestión de archivos, protege el trabajo y enseña a comprobar que se puede recuperar.

---

<div align="center">

**[← Clase 25.26](../../25/26/README.md) · [📘 Bloque 25](../../../partes/25-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 25.28 →](../../25/28/README.md)**

[⏮ Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [Bloque 26 ⏭](../../../partes/26-tipografia-diseno-y-produccion-fisica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
