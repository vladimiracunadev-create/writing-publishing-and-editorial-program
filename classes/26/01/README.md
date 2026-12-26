<div align="center">

# 📗 Clase 26.01 — Del libro físico al libro digital

**Bloque 26 · Digital publishing, EPUB y accesibilidad · clase 1 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 25.24 (otro bloque)](../../25/24/README.md) · [📘 Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.02 →](../../26/02/README.md)**

[⏮ Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [Bloque 27 ⏭](../../../partes/27-metadatos-identificadores-y-descubribilidad.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md) · [Especialista en accesibilidad editorial](../../../roles/especialista-accesibilidad.md) · [Especialista en metadatos e ONIX](../../../roles/especialista-metadatos-onix.md) · [Archivista y especialista en preservación digital](../../../roles/archivista-preservacion-digital.md)

## Antes de empezar

Ya sabes manejar un texto con encabezados, listas, imágenes y notas, y has visto cómo se genera un EPUB básico en la clase Archivos digitales: EPUB y PDF. Aquí no vamos a producir todavía un archivo perfecto. Vamos a hacer algo previo y más útil: entender qué cambia cuando un libro deja de ser una pila de páginas y pasa a ser un archivo que un programa interpreta.

El caso que te acompañará es inventado. Tomás Ibarra escribió una novela breve titulada *El relojero de la calle Baja*. En ella hay una carta que el protagonista lee y que el autor quiso colocar sola, en la página derecha, frente a una página en blanco. Más adelante un personaje dice «lo que leíste en la página 37». Y al final, un capítulo entero está compuesto como un reloj: el texto se curva alrededor de una esfera dibujada. Tomás quiere «pasarlo a libro electrónico tal cual». La editora, Lucía Ferrer, también personaje ficticio, tiene que explicarle por qué ese «tal cual» encierra varias decisiones distintas.

Vas a producir un archivo llamado `comparativa-capitulo.md`: un cuadro comparativo de un mismo capítulo en papel, en PDF y en EPUB, con las ventajas y los límites de cada versión, y una lista de las dependencias de página que encontraste y cómo las resolverías. Guárdalo, porque lo vas a reutilizar al estudiar la estructura del paquete, la elección entre texto que fluye y página fija, y el estilo.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar la diferencia entre una página fija y un texto que fluye, con un ejemplo de cada una.
2. Decir qué controla la editorial, qué controla el lector y qué decide el programa de lectura en papel, PDF y EPUB.
3. Detectar en un manuscrito las partes que dependen de la posición en la página.
4. Proponer para cada dependencia una solución que conserve su función en digital.
5. Comparar la búsqueda, los enlaces, las notas y las referencias en los tres soportes.
6. Argumentar ante una autora o un autor por qué no conviene prometer el aspecto exacto en un EPUB.

## Por qué importa

Muchos libros electrónicos decepcionan por una razón sencilla: se hicieron pensando en la página impresa y se entregaron a un aparato que no tiene páginas fijas. El resultado son líneas cortadas a la mitad, notas que quedan lejos de su llamada, poemas cuyos versos se parten sin aviso o una referencia a la «página 37» que no lleva a ninguna parte.

El problema no es que el libro digital sea peor. Es que ofrece otras cosas: el lector puede agrandar la letra, cambiar el fondo, buscar una palabra, saltar a una nota y volver, escuchar el texto en voz alta. Para ofrecerlas, el archivo necesita ceder parte del control de la apariencia. Quien no entiende ese intercambio pelea contra el soporte y pierde tiempo ajustando cosas que el siguiente lector va a deshacer.

Además, la decisión sobre el formato tiene consecuencias que van más allá de la estética: afecta a quién puede leer el libro. Una persona con baja visión que necesita letra grande puede quedar fuera de un PDF pensado para una hoja ancha, porque tendrá que desplazarse de lado a lado en cada línea.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Página fija | Cada elemento tiene una posición decidida de antemano | Conserva la composición, pero no se adapta |
| Texto que fluye | El programa reparte el texto según pantalla y ajustes | Se adapta al lector, pero cambia la apariencia |
| Paginación | Los cortes de página dependen del soporte | Las referencias por número pueden dejar de servir |
| Control del lector | Tamaño, tipo, fondo y lectura en voz alta | Decide quién puede leer el libro con comodidad |
| Enlaces y búsqueda | El texto es localizable por dirección y por palabra | Ofrecen formas de consulta que el papel no tiene |

## La idea, paso a paso

### Un libro impreso es una decisión ya tomada

Cuando un libro sale de la imprenta, todas las decisiones visuales quedaron cerradas: el tamaño del papel, el cuerpo de letra, el ancho de la columna, dónde empieza cada capítulo, qué queda al pie y qué se ve al abrir dos páginas enfrentadas. A ese par de páginas visibles a la vez se le llama **doble página**, y es una unidad de composición: un diseñador puede poner una ilustración a la izquierda y el texto a la derecha sabiendo que se verán juntos.

Eso permite efectos muy finos. Se puede retener una sorpresa hasta que el lector pase la hoja. Se puede dejar una página en blanco para marcar un silencio. Se puede alinear un verso con otro de la página de enfrente. En el papel, la posición puede ser parte del significado.

A cambio, el lector no puede cambiar nada. Si la letra es pequeña para sus ojos, solo le queda usar una lupa, acercar el libro o buscar otra edición. Si quiere encontrar dónde apareció un nombre, depende de su memoria, de sus marcas o de un índice que alguien haya preparado.

**Límite.** Decir que el papel es fijo no significa que todos los ejemplares de una obra sean iguales. Otra edición puede cambiar el formato y, con él, la paginación. Por eso las referencias académicas indican la edición consultada.

### Un PDF conserva la página, incluso en la pantalla

El **PDF** (formato de documento portátil) describe páginas: en qué coordenadas va cada letra, cada línea y cada imagen. Su gran virtud es la fidelidad. El archivo que se ve en tu computadora tiene la misma composición en la de otra persona, y por eso se usa para enviar originales a imprenta, como viste en la clase Originales para imprenta: PDF/X.

Esa virtud tiene un coste en pantallas pequeñas. Imagina una página de tamaño de libro grande mostrada en un teléfono. Si la ves entera, la letra es diminuta. Si la amplías, la línea se sale de la pantalla y tienes que arrastrar el dedo de izquierda a derecha y de vuelta en cada renglón. El programa amplía una imagen de la página; por lo general no vuelve a repartir las líneas.

Hay matices. Algunos lectores de PDF ofrecen una vista reorganizada que intenta recomponer el texto. Funciona mejor si el PDF está **etiquetado**, es decir, si contiene información sobre qué es cada cosa, y puede fallar con columnas, tablas o notas. No conviene contar con ella como si fuera una garantía. Lo verás con detalle en la clase PDF accesible.

El PDF no es «malo para leer». En una tableta grande, un manual con esquemas y texto entrelazados puede leerse muy bien. La pregunta correcta no es qué formato es superior, sino para qué pantalla, qué contenido y qué lector.

### Un EPUB describe qué es cada cosa

El **EPUB** es un formato de libro digital formado por archivos parecidos a los de una página web, reunidos en un paquete. En la clase siguiente lo abrirás por dentro. Por ahora basta con una idea: en lugar de decir «esta línea va a tantos milímetros del borde», el EPUB dice «esto es un título de capítulo», «esto es un párrafo», «esto es una nota», y añade una propuesta de estilo.

El programa de lectura toma esa descripción y compone la página en ese momento. Calcula cuántas palabras caben en cada renglón según el ancho de la pantalla, el cuerpo de letra elegido y los márgenes. Si el lector agranda la letra, vuelve a calcular. A esto se le llama **texto que fluye** o *reflowable*, y es la forma habitual del EPUB, aunque existe también una variante de página fija que estudiarás en su momento.

Mira la diferencia con un ejemplo mínimo. En un original de imprenta, un epígrafe quizá está colocado a ojo, moviendo el cuadro de texto hasta que queda bien. En un EPUB, ese mismo epígrafe debería estar marcado como una cita y tener una regla de estilo que lo alinee a la derecha y lo separe del cuerpo. La primera solución describe un lugar; la segunda describe un papel en el libro. Solo la segunda sobrevive a un cambio de pantalla.

### Paginación frente a flujo

En un texto que fluye no hay un número de páginas estable. La misma novela puede tener doscientas pantallas en un teléfono y ochenta en una tableta, y la cifra cambia si el lector sube la letra. Por eso muchos programas muestran porcentaje de avance, tiempo estimado o «ubicaciones» propias en lugar de páginas.

Algunos libros electrónicos incluyen una **lista de páginas** que señala dónde caía cada página de la edición impresa. Sirve en un aula, donde unas personas tienen el libro en papel y otras el archivo, y se dice «abran en la 54». Esa lista no devuelve las páginas físicas: solo marca puntos dentro del texto que fluye. Para que exista, alguien tiene que haberla construido y declarado de qué edición impresa procede.

Aquí aparece la primera consecuencia para Tomás. La frase «lo que leíste en la página 37» es una referencia interna apoyada en la paginación. En papel funciona; en el EPUB, el lector no tiene página 37. Hay varias salidas: reescribir la frase («lo que leíste en la carta»), convertirla en un enlace al pasaje, o ambas. Reescribir es cambiar el texto de una obra, así que la decisión le corresponde al autor, no a quien convierte el archivo.

**Contraejemplo.** Una novela que dice «abrió el diccionario por la página 112» no tiene ningún problema: la página pertenece al diccionario de la historia, no al libro que sostienes. Antes de «corregir» una referencia, mira a qué libro apunta.

### Control del autor frente a control del lector

En papel, la editorial decide y el lector acepta. En EPUB, la editorial **propone** y el lector **dispone**, dentro de lo que su aparato permita. El lector puede cambiar el tamaño de letra, a menudo la tipografía, el interlineado, los márgenes, el color del fondo y la alineación. Además, el programa puede imponer sus propias reglas y pasar por alto parte de las tuyas.

Esto cuesta, sobre todo a quien cuidó el diseño del libro impreso. Es razonable sentir que se pierde algo: se pierde. Lo que se gana es que el libro sea legible para quien necesita otra letra, otro contraste o la voz sintética. La idea que ayuda a aceptarlo es separar **intención** de **apariencia**. Tu intención de que un fragmento se distinga como carta puede conservarse de muchas maneras: con una sangría mayor, con una línea antes y después, con una cursiva y con una etiqueta que la anuncie como cita. La apariencia exacta no se puede asegurar; la distinción sí se puede sostener.

Fíjate en que la distinción debe apoyarse en más de una señal. Si la carta solo se diferencia por una tipografía manuscrita y el lector activa su propia letra, la carta se confunde con la narración. Si además empieza con «Querido Andrés» y está separada por espacio, sigue siendo reconocible.

![Tres columnas que comparan papel, PDF y EPUB según quién controla la página, la letra y la distribución del texto](../../../assets/diagramas/clases/26-01-1.svg)

La figura resume el reparto. De izquierda a derecha disminuye el control de la editorial sobre la apariencia y aumenta la capacidad del lector para adaptarla. La conclusión es que no se puede pedir a un mismo archivo máxima fidelidad y máxima adaptación a la vez. La figura deja de valer en los extremos: hay PDF etiquetados que permiten cierta recomposición y EPUB de diseño fijo que casi no se adaptan, de modo que las columnas describen el comportamiento habitual y no una ley.

### Tipografía ajustable

En papel, la elección de letra es del diseñador. En un EPUB que fluye, la tipografía que incrustes puede quedar sustituida por la preferida del lector. Esto tiene efectos prácticos que conviene prever.

Si usas un carácter especial que solo existe en tu fuente, por ejemplo un símbolo inventado para una sociedad secreta, al cambiar la tipografía puede aparecer un cuadro vacío. La solución es usar caracteres estándar, o una imagen con su texto alternativo, o ambas cosas. Si el significado dependía de dos tipos distintos para dos narradores, añade otra señal: el nombre del narrador al comienzo de cada tramo.

También cambia la relación entre letra e interlineado. Un cuerpo grande necesita más aire entre líneas. Si fijaste el interlineado en una medida absoluta, al agrandar la letra las líneas pueden encimarse. Lo resolverás con unidades relativas en la clase CSS para ebooks y compatibilidad en lectores.

### Búsqueda, enlaces y notas

Aquí el libro digital supera al papel. **Buscar** una palabra recorre todo el texto en un instante. Para que funcione, el texto tiene que ser texto y no una fotografía de texto. Un libro escaneado como imágenes no se puede buscar ni leer en voz alta mientras no se reconozcan sus caracteres y se revise el resultado.

Los **enlaces** permiten que una llamada de nota lleve a la nota y que la nota devuelva al punto de partida. En papel, las notas al final obligan a marcar con un dedo dos lugares; en digital, un toque basta si el enlace de ida y vuelta está bien hecho. Algunos lectores muestran la nota en una ventana emergente cuando está marcada como nota.

El **índice analítico** cambia de naturaleza. Un índice que dice «memoria, 12, 45, 90» no sirve sin páginas. Se puede convertir en un índice de enlaces que lleve a cada pasaje. No basta con la búsqueda: un buen índice reúne pasajes que hablan de la memoria sin usar esa palabra, y separa usos distintos. La búsqueda encuentra letras; el índice organiza ideas.

El **mapa del libro** también cambia. En papel, el grosor que queda a la derecha te dice cuánto falta. En digital hay que darlo de otra manera: una tabla de contenido clara y bien enlazada, que verás en Navegación, tabla de contenido y landmarks.

### Leer con el oído

Hay una cuarta experiencia que el papel no ofrece por sí mismo: escuchar el libro. Muchos aparatos pueden leer en voz alta el texto de un archivo, y quienes usan un lector de pantalla recorren además los títulos, las listas y los enlaces. Aquí la apariencia desaparece por completo. Una palabra en mayúsculas grandes, un recuadro gris o un espacio amplio no se oyen.

Para Tomás esto cambia la pregunta sobre la carta. No basta con que se vea distinta: debe oírse distinta. Si empieza con una fórmula de saludo y termina con una firma, quien escucha la reconoce. Si además el archivo la marca como cita, algunas herramientas pueden anunciarlo, aunque no todas lo hacen ni del mismo modo. La fórmula dentro del texto es la señal más resistente, porque no depende del aparato.

Haz la prueba con cualquier capítulo: cierra los ojos mientras alguien, o la voz del sistema, lo lee sin entonar nada especial. Cada vez que no sepas quién habla, dónde empieza un documento citado o a qué se refiere «esto de aquí», has encontrado una información que vivía solo en la vista.

### Lo que no se traduce solo

Algunas cosas requieren una decisión, porque ningún conversor puede saber qué función tenían.

La **doble página ilustrada** se parte en dos pantallas. Puede unirse en una sola imagen, aceptando que en un teléfono se verá pequeña, o recomponerse, o pasar a página fija.

El **verso** necesita que una línea larga, al partirse, se distinga de un verso nuevo. Se suele sangrar la continuación mediante estilo. Un poema que forma una figura con las palabras quizá deba ir como imagen con el texto transcrito disponible.

La **tabla ancha** puede salirse de la pantalla. Se puede dividir, reorganizar en varias tablas pequeñas o presentar como lista, sin perder la relación entre cada dato y su encabezado.

La **posición sorpresa**, como un giro que espera al otro lado de la hoja, no está garantizada. Un salto de sección suele empezar en pantalla nueva, pero la sorpresa de la última línea de una página impar no se puede reproducir con seguridad.

El **texto en los márgenes**, como los ladillos de un manual, no tiene margen donde vivir en una pantalla estrecha. Lo habitual es convertirlo en un recuadro que aparece junto al párrafo correspondiente, antes o después, y marcarlo como contenido complementario.

En todos estos casos la pregunta es la misma: ¿qué hacía esa disposición por el lector? Si orientaba, ofrece otra orientación. Si creaba una pausa, ofrece otra pausa. Si era pura decoración, puedes prescindir de ella sin remordimiento.

![Secuencia de cinco pasos para encontrar y sustituir las partes de un libro que solo funcionan con páginas fijas](../../../assets/diagramas/clases/26-01-2.svg)

El flujo muestra el orden en que conviene revisar: primero localizar la dependencia, después nombrar su función y solo al final elegir formato. La conclusión es que el formato se decide a partir de las funciones del libro y no al revés. Deja de valer cuando el proyecto ya tiene el formato impuesto por una plataforma o un contrato; en ese caso el recorrido sirve para saber qué se va a perder y comunicarlo.

### Un mismo capítulo, tres experiencias

Compara el capítulo de la carta. En **papel**, el lector ve la página en blanco, gira la vista a la derecha y encuentra la carta sola. El silencio es visible. No puede agrandar la letra ni buscar el nombre del destinatario, pero sabe dónde está en el libro por el grosor.

En **PDF**, la composición se conserva. En una pantalla grande con vista de dos páginas, la carta puede seguir sola a la derecha; en vista de una página, la hoja en blanco parece un error o se salta sin efecto. En un teléfono hay que ampliar y desplazarse.

En **EPUB que fluye**, la página en blanco no tiene sentido: una «página» vacía puede no existir o aparecer en mitad del recorrido. La carta empieza tras un salto, con espacio y sangría. Se puede agrandar, buscar y escuchar. El silencio se consigue con el salto de sección, no con la hoja en blanco.

Ninguna de las tres es la versión «verdadera» y las demás copias defectuosas. Son tres maneras de ofrecer la misma obra, y la editorial responde de que cada una funcione en lo suyo.

### Cómo se reparte el trabajo entre editorial, archivo y aparato

Conviene separar tres responsables, porque cuando algo falla ayuda saber a quién preguntar. La **editorial** decide el texto, la estructura y la propuesta de estilo. El **archivo** transporta esas decisiones: si un título está marcado como párrafo en negrita, el archivo transporta un párrafo en negrita y nada más. El **programa de lectura**, junto con el aparato, decide cómo mostrarlo.

Con ese reparto se diagnostica mejor. Si el título no aparece en la tabla de contenido, probablemente el problema está en la marca. Si la sangría se ve en una aplicación y no en otra, con el mismo archivo, la diferencia la pone el programa. Si el texto tiene una errata, viene del original. Un mismo síntoma, por ejemplo «se ve raro», puede tener cualquiera de los tres orígenes, y probar en dos lectores distintos es la manera más rápida de separar el segundo del tercero.

La consecuencia práctica es que conviene mantener una sola fuente limpia del texto, bien estructurada, de la que salgan las distintas versiones. Si corriges una errata solo en el PDF, la siguiente edición electrónica la recuperará. Lo aprendiste como principio al preparar originales; aquí se vuelve urgente, porque las versiones se multiplican.

## Ejemplo guiado

Lucía prepara la conversación con Tomás sobre tres puntos de *El relojero de la calle Baja*. Todo el texto citado es inventado.

**Punto 1: la carta.** En el original impreso, la carta ocupa la página derecha y la izquierda está en blanco. Lucía nombra la función: detener al lector y aislar una voz. Propone para el EPUB un salto de sección antes y después, la carta marcada como cita y un estilo con margen lateral. La prueba consistirá en ver la carta con la letra al máximo y comprobar que se sigue distinguiendo de la narración.

**Punto 2: la referencia.** El original dice:

> —¿Recuerdas lo que leíste en la página 37? —preguntó Inés—. Ahí estaba la hora.

Lucía no lo cambia por su cuenta. Escribe al autor dos alternativas. La primera: «¿Recuerdas lo que leíste en la carta?». La segunda conserva la frase y añade un enlace sobre «lo que leíste» que lleva al pasaje, con una lista de páginas tomada de la edición impresa. Tomás descubre que la mención de la página era un juego: su narrador sabe que está dentro de un libro. Entonces la segunda opción es la que respeta la obra, a condición de que la lista de páginas exista.

**Punto 3: el capítulo en forma de reloj.** La versión inicial de Tomás pide «el texto en círculo». Lucía prueba a explicarle el dilema. En un EPUB que fluye no hay forma fiable de curvar párrafos alrededor de una esfera en todos los lectores. Una imagen de la página conserva el dibujo, pero la letra no se amplía como texto y la voz sintética no la lee. La solución acordada, antes y después, es esta:

- Antes: una página compuesta con texto curvado, sin otra versión.
- Después: una imagen de la composición, con una descripción que explica que el texto forma la esfera de un reloj, seguida del mismo texto en párrafos normales, en el orden en que se leen las horas.

Con esto, quien ve la imagen percibe el juego, y quien no puede verla o necesita letra grande lee el contenido completo y sabe que había un juego. El precio es la repetición del texto, que Tomás acepta a cambio de una nota breve que la justifica.

## Práctica

**Materiales.** Un capítulo de entre tres y diez páginas con al menos una nota, una imagen y una referencia interna (puede ser tuyo o de una obra de dominio público o con licencia que lo permita), un procesador de texto, un lector de PDF y una aplicación de lectura de EPUB. Si no tienes un EPUB del capítulo, genéralo desde el procesador o desde la herramienta que usaste en la parte de software. Tiempo estimado: dos horas y media.

1. (20 minutos) Imprime el capítulo o míralo en vista de doble página. Anota todo lo que dependa de la posición: cortes, sangrías, imágenes enfrentadas, referencias por número.
2. (20 minutos) Exporta a PDF. Ábrelo en una pantalla grande y en un teléfono. Anota cuánto hay que desplazarse y si la búsqueda encuentra palabras con tilde y palabras partidas al final de línea.
3. (30 minutos) Abre el EPUB. Cambia tamaño de letra, tipografía, fondo y orientación. Haz una captura de cada estado y anota qué se rompe.
4. (20 minutos) Prueba la nota y la referencia en los tres soportes: cuántas acciones hacen falta para llegar y para volver.
5. (40 minutos) Redacta el cuadro comparativo con filas para letra, paginación, búsqueda, enlaces, notas, imágenes y lectura en voz alta, y columnas para papel, PDF y EPUB.
6. (20 minutos) Para cada dependencia de página, escribe su función y la solución que propones.

**Entregables.** `comparativa-capitulo.md` con el cuadro y la lista de dependencias, y una carpeta `capturas/` con al menos seis imágenes nombradas por soporte y ajuste, por ejemplo `epub-letra-maxima.png`. Anota al principio del documento qué aplicaciones y versiones usaste y en qué fecha, porque el comportamiento puede cambiar con una actualización.

## Ejercicios

**1. Clasificar el control.** Toma estas diez propiedades: cuerpo de letra, orden de los capítulos, color de fondo, texto de los títulos, márgenes, dónde se corta cada página, jerarquía de apartados, tipografía, interlineado y contenido de las notas. Di para un EPUB que fluye cuáles fija la editorial y cuáles puede cambiar el lector. *Criterio de aceptación:* separas las que son contenido o estructura de las que son apariencia. *Pista:* pregúntate si cambiarla alteraría lo que el libro dice.

**2. Encontrar dependencias.** Escribe media página con tres frases que dependan de la posición («el gráfico de arriba», «en la columna de la derecha», «en la página siguiente») y reescríbelas. *Criterio de aceptación:* las nuevas versiones siguen siendo exactas sin ver la maqueta. *Pista:* nombra las cosas por su título o su función.

**3. Defender una decisión.** Una autora de poesía exige que «los versos no se partan nunca». Escribe la respuesta, en no más de doscientas palabras. *Criterio de aceptación:* explica por qué no se puede garantizar, propone una sangría de continuación y ofrece una prueba en pantalla pequeña. *Solución comentada:* promete aquello que controlas (que la continuación se reconozca) y muestra una captura; no prometas lo que decide el aparato.

**4. Elegir soporte.** Para una novela, un recetario con fotos y tablas y un catálogo de exposición, di qué soportes ofrecerías. *Criterio de aceptación:* cada elección menciona pantalla probable, contenido y un coste. *Pista:* ninguna respuesta es obligatoria; lo que se evalúa es la justificación.

**5. Índice sin páginas.** Convierte cinco entradas de un índice analítico impreso en entradas para digital. *Criterio de aceptación:* cada localizador es un texto de enlace comprensible y no un número sin contexto. *Solución comentada:* puedes usar el título del apartado como localizador; si un apartado contiene dos apariciones relevantes, enlaza cada párrafo y distingue los textos de los enlaces.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Líneas encimadas al agrandar la letra | Interlineado fijado en medida absoluta | Usar valores relativos y volver a probar |
| «Ver página 37» que no lleva a nada | Se copió la referencia impresa | Enlazar el pasaje o citar su título, con acuerdo del autor |
| Páginas casi vacías en mitad del texto | Saltos de página y líneas en blanco heredados | Sustituirlos por estilos con salto solo donde hace falta |
| La búsqueda no encuentra nada | El libro son imágenes de páginas | Partir de texto real o reconocerlo y revisarlo |
| Dos voces narrativas indistinguibles | La diferencia dependía solo de la tipografía | Añadir nombre, separador u otra señal |
| Autor decepcionado con la versión final | Se prometió que se vería «igual» | Explicar el reparto de control y mostrar pruebas antes |

El error más costoso es el último, porque no se arregla con una hoja de estilo. Si el acuerdo se basa en una promesa imposible, cada lector con un ajuste distinto parecerá un fallo de producción. Mostrar al principio tres capturas del mismo capítulo, en tres pantallas, ahorra muchas rondas de correcciones.

El segundo en gravedad es confiar en la conversión automática para traducir funciones. Un conversor traslada marcas; no sabe que aquella página en blanco era un silencio.

## Autoevaluación

**1. ¿Qué significa que un texto fluya?**

<details><summary>Respuesta</summary>

Que el programa de lectura reparte el texto en líneas y pantallas en el momento de leer, según el tamaño de la pantalla y los ajustes elegidos. No hay una paginación fija decidida de antemano.

</details>

**2. ¿Por qué un PDF resulta incómodo en un teléfono?**

<details><summary>Respuesta</summary>

Porque conserva la composición de una página pensada para otro tamaño. Para leer la letra hay que ampliar, y entonces la línea no cabe y obliga a desplazarse. Algunos lectores intentan recomponer el texto, pero no siempre lo logran.

</details>

**3. ¿Una lista de páginas devuelve las páginas impresas al EPUB?**

<details><summary>Respuesta</summary>

No. Marca puntos del texto que corresponden al comienzo de cada página de una edición impresa concreta. La pantalla sigue cambiando según los ajustes, pero se puede saltar a esos puntos.

</details>

**4. ¿Qué diferencia hay entre intención y apariencia?**

<details><summary>Respuesta</summary>

La intención es lo que una decisión de diseño hace por el lector, como distinguir una carta de la narración. La apariencia es la forma concreta con que se logró. La intención suele poder conservarse aunque la apariencia cambie.

</details>

**5. ¿La búsqueda hace innecesario el índice analítico?**

<details><summary>Respuesta</summary>

No. La búsqueda encuentra cadenas de letras. El índice reúne pasajes sobre un mismo asunto aunque usen otras palabras, distingue sentidos y omite menciones irrelevantes.

</details>

**6. Un libro dice «mira la tabla de la derecha». ¿Qué haces?**

<details><summary>Respuesta</summary>

Sustituir la referencia espacial por el nombre o número de la tabla y, si es posible, enlazarla. En una pantalla estrecha la tabla no estará a la derecha, y quien escucha el libro no tiene «derecha».

</details>

**7. ¿Cuándo una referencia a una página no debe tocarse?**

<details><summary>Respuesta</summary>

Cuando apunta a otra obra, o a un libro dentro de la historia, o a una edición impresa citada como fuente. En esos casos el número es un dato del texto y no una instrucción para navegar por tu archivo.

</details>

**8. ¿Qué puedes prometer con honestidad a un autor sobre su EPUB?**

<details><summary>Respuesta</summary>

Que la estructura y el orden del contenido se conservan, que las distinciones importantes tendrán más de una señal y que se probará en varios lectores concretos, cuyos resultados se le mostrarán. No que se verá idéntico en todos.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Página fija | fixed page | Composición en la que cada elemento ocupa un lugar decidido antes de la lectura. |
| Texto que fluye | reflowable text | Texto que el programa redistribuye según pantalla y ajustes. |
| PDF | Portable Document Format | Formato que describe páginas y conserva su composición en distintos equipos. |
| EPUB | EPUB | Formato de libro digital formado por archivos web reunidos en un paquete. |
| Programa de lectura | reading system | Aplicación o aparato que interpreta el archivo y lo muestra o lo lee. |
| Lista de páginas | page list | Conjunto de enlaces a los puntos donde empezaba cada página de una edición impresa. |
| Doble página | spread | Par de páginas enfrentadas que se ven a la vez. |
| Fuente única | single source | Archivo maestro estructurado del que derivan las distintas versiones. |

## Evidencia y criterio de aceptación

El artefacto es `comparativa-capitulo.md` con el cuadro, la lista de dependencias y la carpeta de capturas.

Lista de verificación:

- El cuadro compara el mismo capítulo en los tres soportes.
- Cada soporte tiene al menos dos ventajas y dos límites observados, no supuestos.
- Cada dependencia de página tiene función y solución.
- Constan aplicaciones, versiones, pantallas y fecha.
- Las soluciones que cambian el texto aparecen como propuesta para quien escribe.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Repite ideas generales sobre los formatos sin haber probado el capítulo. |
| Suficiente | Compara los tres soportes con observaciones propias y resuelve las dependencias principales. |
| Sólido | Además relaciona cada límite con un tipo de lector, distingue lo que decide la editorial de lo que decide el aparato y señala qué habría que volver a probar. |

## Límites

Esta clase compara tres soportes de forma general. No cubre los formatos propios de cada tienda, que verás en Ebooks en Kindle y conversión, ni las obras pensadas desde el origen como experiencias interactivas. Tampoco trata el HTML publicado directamente en la web como libro, una opción legítima para obras de consulta.

El comportamiento de los programas de lectura varía y cambia con las actualizaciones. Lo que observes en tu práctica describe esas versiones, en esa fecha. No lo generalices a todos los lectores.

Sobre accesibilidad: que un formato permita ajustes no significa que un archivo concreto sea accesible. Un EPUB mal estructurado puede ser inservible con un lector de pantalla. Las clases sobre accesibilidad de este bloque lo desarrollan.

Sobre derechos: para practicar usa obra propia, de dominio público o con licencia que permita la transformación; el dominio público depende de la ley aplicable en cada país, y esto no es asesoría legal. No conviertas ni distribuyas libros ajenos que no tengas derecho a reproducir. Si usas inteligencia artificial para resumir diferencias o proponer reescrituras, comprueba cada afirmación en el archivo y declara el uso; no reescribas la obra de otra persona sin su acuerdo.

### ¿Si el libro es solo texto, hay algo que pensar?

Menos, pero algo. Las notas, los títulos, los saltos de escena y los epígrafes siguen necesitando marcas. Una novela «sencilla» suele fallar en los separadores de escena: tres líneas en blanco que en pantalla desaparecen o quedan al final de una vista sin que nadie note el cambio.

### ¿Conviene publicar siempre PDF y EPUB?

Depende del público, del contenido y de la capacidad de mantener dos versiones al día. Dos formatos mal revisados sirven peor que uno bien hecho.

## Fuentes

- W3C, EPUB 3.3, Recomendación. Qué respalda: que EPUB se compone de recursos web empaquetados y que admite disposición que fluye y disposición fija (oficial, consultada el 2026-12-26).
- W3C, EPUB Accessibility 1.1. Qué respalda: la relación entre paginación impresa, lista de páginas y navegación en la edición digital (oficial, consultada el 2026-12-26).
- W3C, Web Content Accessibility Guidelines (WCAG) 2.2. Qué respalda: la importancia de que el texto se pueda ampliar y redistribuir sin pérdida (oficial, consultada el 2026-12-26).
- ISO 32000-2, especificación del formato PDF. Qué respalda: que PDF describe documentos organizados en páginas (sugerida, no consultada en esta versión).
- Amazon KDP, ayuda sobre las vías para preparar contenido para Kindle; política comercial, verificar vigencia. Qué respalda: que una réplica de página impresa no permite redimensionar la letra como un libro que fluye (oficial, consultada el 2026-12-26).

## Conexiones y siguiente paso

Esta clase continúa Archivos digitales: EPUB y PDF, donde generaste los primeros archivos. La distinción entre proponer y disponer volverá en CSS para ebooks y compatibilidad en lectores; la elección entre flujo y página fija se desarrolla en EPUB reflowable y fixed layout; y lo que aquí llamamos capacidad de adaptación se precisa en Accesibilidad: principios WCAG y EPUB Accessibility. En la siguiente clase, EPUB: estructura y paquete, abrirás el archivo y verás dónde vive cada una de las cosas que hoy describiste desde fuera.

---

<div align="center">

**[← Clase 25.24 (otro bloque)](../../25/24/README.md) · [📘 Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.02 →](../../26/02/README.md)**

[⏮ Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [Bloque 27 ⏭](../../../partes/27-metadatos-identificadores-y-descubribilidad.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
