<div align="center">

# 📗 Clase 25.07 — Markdown

**Bloque 25 · Software y producción editorial · clase 7 de 29**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 25.06](../../25/06/README.md) · [📘 Bloque 25](../../../partes/25-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 25.08 →](../../25/08/README.md)**

[⏮ Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [Bloque 26 ⏭](../../../partes/26-tipografia-diseno-y-produccion-fisica.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Jefe/a de proyectos editoriales](../../../roles/jefe-proyectos-editoriales.md) · [Diseñador/a editorial y maquetador/a](../../../roles/disenador-editorial-maquetador.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Director/a de audiolibro y productor/a de audio](../../../roles/director-produccion-audio.md)

## Antes de empezar

Traes de las clases anteriores dos ideas: que los estilos declaran la función de cada párrafo, y que un formato abierto y legible protege tu trabajo. En «Obsidian» además escribiste notas en archivos que terminan en .md sin detenerte en sus reglas. Aquí las vas a entender.

Markdown es una notación para escribir texto con estructura usando signos corrientes del teclado. Un signo de almohadilla al comienzo de una línea dice «esto es un título»; un par de asteriscos dice «esto va enfatizado». El archivo sigue siendo texto plano: letras, números y signos, sin información oculta de formato. La creó John Gruber a principios de los años dos mil, pensando en que el texto marcado se pudiera leer cómodamente tal como está y convertirse en HTML.

El caso conductor es ficticio. Baltasar Irigoyen escribe un manual corto sobre cómo cuidar instrumentos de cuerda. Trabaja en un ordenador antiguo, comparte borradores con un luthier que usa el teléfono y quiere publicar el resultado como página web y como PDF. Un procesador le complica las tres cosas. Probará a escribir el capítulo sobre cuerdas en Markdown.

Al terminar tendrás un capítulo breve con encabezados, listas, tabla y nota, convertido a otro formato y revisado.

## Resultados de aprendizaje

Al finalizar podrás:

1. Explicar qué es un lenguaje de marcas ligero y por qué separa el contenido del aspecto.
2. Escribir encabezados, párrafos, énfasis, listas, citas, código, enlaces, imágenes y tablas con sintaxis correcta.
3. Distinguir la sintaxis común de las extensiones propias de ciertas herramientas.
4. Predecir qué hará un procesador con casos ambiguos, como saltos de línea o listas anidadas.
5. Convertir un capítulo a HTML u otro formato y comprobar que la estructura llegó.
6. Fijar un conjunto de convenciones para un proyecto de varios archivos.
7. Decidir cuándo Markdown es adecuado para un libro y cuándo no.

## Por qué importa

El problema auténtico es la fragilidad del texto formateado. Copias un capítulo de un documento a una web y aparecen fuentes extrañas, espacios dobles y títulos que no son títulos. El origen suele estar en que la estructura y el aspecto viajan mezclados y cada programa los entiende a su modo.

Markdown propone otra cosa: escribe solo la estructura, con marcas que tú mismo puedes ver, y deja el aspecto para después. Así nada queda escondido. Si una línea es un título, hay una almohadilla delante que lo demuestra. El precio es que no ves la página final mientras escribes y que algunas necesidades editoriales no caben en la notación básica.

| Tema | Mecanismo | Por qué importa |
|---|---|---|
| Texto plano | Archivo sin formato oculto | Se abre con cualquier editor y dura |
| Marcas | Signos que declaran la función | La estructura es visible y comprobable |
| Procesador | Programa que interpreta las marcas | Dos procesadores pueden discrepar en los bordes |
| Extensiones | Sintaxis añadida por una herramienta | Amplían el alcance y reducen portabilidad |
| Estilo aparte | Plantilla u hoja de estilo | Un mismo texto puede verse de varias maneras |
| Conversión | Traducción a HTML, PDF, EPUB | Permite una fuente y varias salidas |

## La idea, paso a paso

### Qué es un lenguaje de marcas

Marcar un texto es añadirle señales que dicen qué es cada parte. Los correctores lo hacían a mano sobre el papel. Los lenguajes de marcas informáticos hacen lo mismo dentro del archivo. HTML es uno de ellos: rodea el texto con etiquetas entre ángulos. Es muy expresivo y bastante incómodo de escribir a mano.

Markdown es un lenguaje de marcas ligero: usa menos señales y más naturales. Muchas imitan costumbres antiguas del correo electrónico, como poner asteriscos para subrayar una palabra o el signo de mayor que para citar. Por eso un archivo sin convertir ya se lee con comodidad.

Un archivo Markdown no tiene aspecto propio. Cuando lo ves bonito en una aplicación, esa aplicación ha decidido la fuente, los tamaños y los colores. Otra aplicación decidirá otros. Esto desconcierta al principio y es justo la ventaja: el aspecto se puede cambiar sin tocar el texto.

![Cinco pasos que muestran cómo un texto con marcas se guarda como texto plano, se interpreta, se convierte en estructura y recibe un estilo](../../../assets/diagramas/clases/25-07-1.svg)

La secuencia de la figura separa las fases. Tú intervienes en la primera y, si quieres, en la última. El paso de interpretar es donde aparecen casi todas las sorpresas, porque depende de qué reglas siga el procesador. La figura simplifica: algunas herramientas saltan directamente de las marcas a un formato de salida sin que veas la estructura intermedia.

### Archivos, editores y codificación

Un archivo Markdown suele llevar la extensión .md. Puedes escribirlo con cualquier editor de texto plano. Los hay sencillos, incluidos en el sistema, y otros que colorean las marcas, muestran una vista previa al lado o permiten moverse por los encabezados. No necesitas ninguno en particular.

Guarda siempre en la codificación UTF-8, que representa tildes, eñes, signos de apertura de interrogación y rayas. Si al abrir un archivo ves signos extraños donde había una vocal acentuada, casi siempre alguien lo leyó o guardó con otra codificación. No lo corrijas a mano letra por letra: vuelve a abrirlo indicando la codificación correcta.

Evita escribir Markdown en un procesador de texto que sustituye las comillas rectas por tipográficas, convierte guiones en rayas o pone mayúscula al empezar línea. Esas ayudas alteran las marcas, sobre todo dentro del código.

### Párrafos y saltos de línea

Un párrafo es una o varias líneas seguidas. Se separa del siguiente con una línea en blanco. Esta es la regla que más sorprende: si pulsas la tecla de nueva línea una sola vez, al convertir las dos líneas se unen en un mismo párrafo.

```markdown
Las cuerdas envejecen aunque no se toquen.
Conviene revisarlas cada cierto tiempo.

Este es otro párrafo.
```

Las dos primeras líneas forman un párrafo; la tercera frase, tras la línea en blanco, forma otro.

Cuando necesitas un salto sin cambiar de párrafo, como en un poema, la especificación CommonMark admite dos espacios al final de la línea o una barra invertida al final. Los dos espacios son invisibles y algunos editores los eliminan al guardar, así que la barra invertida es más segura donde el procesador la reconoce. Ciertas aplicaciones, además, tratan cualquier salto como salto real. Por eso un poema puede verse bien en tu editor de notas y quedar en una sola línea al publicarlo. Pruébalo en el destino.

### Encabezados

Los encabezados se marcan con almohadillas, de una a seis, seguidas de un espacio. Cuantas más almohadillas, más profundo el nivel. Una almohadilla es el título principal; dos, una sección; tres, un apartado dentro de ella.

```markdown
## Las cuerdas
### Cuándo cambiarlas
### Cómo guardarlas
```

Usa los niveles por su función, no por su tamaño. Si saltas del segundo al cuarto porque te gusta más la letra pequeña, rompes la jerarquía y el índice generado será confuso. Decide qué representa cada nivel en tu libro, por ejemplo el primero para el título del capítulo, y mantenlo en todos los archivos.

Algunos procesadores permiten dar a un encabezado un identificador propio entre llaves para enlazarlo. Es una extensión. Otros generan el identificador automáticamente a partir del texto, con reglas que varían, así que un enlace interno puede funcionar en un sitio y no en otro.

### Énfasis

Un asterisco o un guion bajo a cada lado produce cursiva; dos producen negrita. La recomendación práctica es usar asteriscos, porque los guiones bajos dentro de una palabra se interpretan de manera distinta y suelen aparecer en nombres de archivo y direcciones.

Recuerda que la marca expresa énfasis, y el resultado habitual es la cursiva. Pero en un libro la cursiva cumple otras funciones: títulos de obras, palabras extranjeras. Markdown básico no las distingue. Si necesitas separarlas, tendrás que usar una extensión que permita asignar clases, o aceptar que ambas salgan igual.

Si quieres escribir un asterisco como asterisco, precédelo de una barra invertida. Lo mismo sirve para otras marcas: la almohadilla al principio de línea, el corchete o el guion que no quieres convertir en lista. A esto se le llama escapar un signo.

### Cómo lee un procesador: bloques y elementos en línea

Para predecir el resultado conviene imaginar que el programa lee en dos pasadas. Primero divide el archivo en bloques: este es un encabezado, este un párrafo, este una lista, este un bloque de código. Para decidirlo mira sobre todo cómo empiezan las líneas y dónde hay líneas en blanco. Después, dentro de cada bloque, busca los elementos en línea: énfasis, enlaces, fragmentos de código.

Este orden explica muchos comportamientos. Un asterisco abierto en un párrafo y cerrado en el siguiente no produce cursiva, porque el énfasis no cruza de un bloque a otro. Si quieres enfatizar dos párrafos, marcas cada uno. Un guion al principio de línea puede convertir en lista lo que tú pensabas como inciso, porque la decisión sobre bloques se toma antes de entender la frase. Y dentro de un bloque de código nada se interpreta, porque el bloque ya quedó clasificado.

El diálogo en español merece una advertencia. La raya de diálogo es un carácter distinto del guion del teclado. Si escribes las réplicas con la raya correcta, el procesador no las confunde con una lista. Si usas el guion corto seguido de espacio, obtendrás una lista de viñetas donde querías una conversación. Aprende cómo se escribe la raya en tu sistema, o configura el editor para insertarla, y revisa que no queden guiones sustitutos.

Con los espacios pasa algo parecido. Varios espacios seguidos se reducen a uno al convertir a HTML, y cuatro espacios al comienzo de una línea pueden convertirla en un bloque de código según la sintaxis clásica. Quien sangra un párrafo con espacios, por costumbre de máquina de escribir, se encuentra de pronto con letra de ancho fijo. La sangría es asunto de la hoja de estilo, nunca del archivo.

### Listas

Las listas sin orden empiezan cada elemento con un guion, un asterisco o un signo más, seguido de espacio. Las ordenadas empiezan con un número y un punto. Elige un signo y no lo cambies.

```markdown
1. Afloja la cuerda.
2. Retira la cuerda vieja.
3. Limpia el puente:
   - con un paño seco;
   - sin productos abrasivos.
```

Para anidar, sangra el elemento hijo lo suficiente como para alinearlo con el texto del padre. La cantidad exacta de espacios que se exige cambia según el procesador, y es una fuente frecuente de listas que salen planas. Usa espacios, no tabulaciones, y sangra de forma constante.

Un caso que engaña: una línea que empieza con un año seguido de punto, como «1998. Aquel invierno», puede convertirse en una lista que empieza en ese número. Se evita escapando el punto con una barra invertida.

### Citas y separadores

Una cita en bloque se marca con el signo de mayor que al comienzo de cada línea, seguido de un espacio. Puede contener varios párrafos, poniendo el signo también en las líneas en blanco intermedias.

```markdown
> La madera responde a la humedad antes de que tú la notes.
>
> — nota del luthier (ficticio)
```

Tres o más guiones solos en una línea producen un separador horizontal, que puedes usar entre escenas. Cuidado: tres guiones justo debajo de una línea de texto, sin línea en blanco, convierten esa línea en un encabezado, según una forma antigua de marcar títulos. Deja siempre una línea en blanco antes del separador. Y ten presente que un separador visual no dice nada a quien lee con lector de pantalla si la herramienta de salida lo omite; comprueba cómo se traduce.

### Código

Para mostrar texto tal cual, sin que se interpreten sus marcas, rodéalo con acentos graves. Uno a cada lado si va dentro de la línea; tres en líneas propias, antes y después, si es un bloque. Puedes indicar el lenguaje junto a los tres primeros para que se coloree.

En un libro que no habla de programación lo usarás poco. Aun así es la manera de enseñar la propia sintaxis, y evita que un nombre de archivo con guiones bajos aparezca medio en cursiva.

### Enlaces e imágenes

Un enlace en línea se escribe con el texto visible entre corchetes y la dirección entre paréntesis, pegados. Existe además la forma por referencia, que deja el texto limpio y reúne las direcciones abajo. La imagen se escribe igual que el enlace pero con un signo de admiración delante, y el texto entre corchetes pasa a ser el texto alternativo.

```markdown
Consulta la guía de [CommonMark][spec] antes de dudar.

![Puente de un violín visto de frente, con las cuatro cuerdas][puente]

[spec]: https://commonmark.org
[puente]: imagenes/puente.jpg
```

El texto de un enlace debe decir adónde lleva. «Aquí» no sirve a quien salta de enlace en enlace con un lector de pantalla. El texto alternativo de una imagen describe lo que la imagen aporta, no su nombre de archivo. Si es puramente decorativa, su descripción puede ir vacía.

La imagen no se guarda dentro del archivo: solo se indica su ruta. Si mueves la carpeta de imágenes, se rompe. Usa rutas relativas al archivo, nombres sin espacios ni tildes y mantén texto e imágenes en la misma carpeta del proyecto.

### Tablas

Las tablas no estaban en la sintaxis original. Son una extensión muy difundida: las reconocen muchos procesadores, pero no todos. Se dibujan con barras verticales y una línea de guiones bajo el encabezado. Los dos puntos en esa línea indican la alineación.

```markdown
| Cuerda | Grosor relativo | Revisión |
|:-------|:---------------:|---------:|
| Mi     | fina            | mensual  |
| Sol    | gruesa          | trimestral |
```

No hace falta que las columnas queden perfectamente alineadas en el archivo, aunque ayuda a leerlo. Los límites son claros: en esta forma básica no hay celdas combinadas, ni varios párrafos en una celda. Si tu libro tiene tablas complejas, necesitarás otra sintaxis que ofrezca tu conversor, escribir la tabla en HTML o prepararla aparte.

### Notas al pie y metadatos

Las notas al pie son otra extensión. La forma habitual coloca una llamada entre corchetes con un acento circunflejo y define la nota en cualquier parte del archivo.

```markdown
Las cuerdas de tripa siguen usándose en ciertos repertorios.[^tripa]

[^tripa]: Nota ficticia: el luthier las recomienda solo con control de humedad.
```

El nombre de la nota no es el número que verá el lector; el procesador numera al convertir. Usa nombres descriptivos para no duplicar llamadas al unir capítulos, porque dos archivos con una nota llamada «1» chocan.

Muchos conversores leen además un bloque de metadatos al comienzo del archivo, entre líneas de tres guiones, con datos como título, autor e idioma. No forma parte del núcleo de Markdown. Cuando la herramienta no lo reconoce, puede mostrarlo como texto o como separadores extraños.

### Variantes: qué es común y qué no

La descripción original de Markdown dejaba casos sin definir, y cada programa los resolvió a su manera. Para corregirlo nació CommonMark, una especificación detallada con ejemplos de prueba. Sobre ella, la plataforma GitHub documentó su propia variante, que añade tablas, listas de tareas y tachado. Pandoc, que verás en la clase siguiente, tiene un Markdown muy ampliado.

![Cuatro capas anidadas desde la sintaxis común hasta las invenciones de una sola aplicación, con portabilidad decreciente](../../../assets/diagramas/clases/25-07-2.svg)

La figura sirve para decidir cuánto arriesgar. Cuanto más al centro trabajes, en el núcleo común, más fácil será mover el texto. Cada capa que añades te da posibilidades y te ata un poco. Las capas son orientativas: no hay una frontera oficial entre ellas, y una extensión puede estar tan difundida que en tu flujo no suponga ningún problema.

La consecuencia práctica es declarar qué variante usa tu proyecto y con qué herramienta lo conviertes. Con eso, «funciona» deja de ser una impresión.

### Un libro en varios archivos

Para un libro conviene un archivo por capítulo. Los capítulos se abren rápido, se pueden repartir, el historial de cada uno se entiende y reordenarlos es renombrar o cambiar una lista. A cambio, necesitas una forma de unirlos al final. Unas herramientas aceptan varios archivos de entrada en el orden en que los nombres; otras leen un archivo de índice; en el peor caso los juntas con una instrucción del sistema. En la clase siguiente verás cómo hacerlo con un conversor.

Al unir aparecen problemas que no existían por separado. Dos capítulos con un apartado llamado «Materiales» pueden generar el mismo identificador de ancla, y el enlace lleva siempre al primero. Dos notas con el mismo nombre chocan. Un capítulo que no termina en línea en blanco puede pegarse con el título del siguiente. Los tres fallos se previenen con reglas simples: nombres de nota que incluyan el capítulo, identificadores explícitos cuando haya títulos repetidos y una línea en blanco al final de cada archivo.

Las imágenes exigen decidir una sola carpeta y nombres que no colisionen, por ejemplo con el número de capítulo delante. Y si el libro tiene material preliminar, como portadilla o página de derechos, dale archivos propios. Así el orden del libro queda descrito por una lista que cualquiera puede leer.

### Comentarios y notas de trabajo

La sintaxis común no tiene comentarios propios. Algunas personas usan comentarios de HTML, que no se muestran en la salida web pero siguen dentro del archivo y podrían aparecer al convertir a otros formatos o viajar a quien reciba el original. No escribas allí nada que no quieras que otro lea. Una alternativa más visible es marcar las dudas con una palabra convenida entre corchetes, como PENDIENTE, y buscarla antes de cada entrega. Es tosca y muy eficaz, porque una duda visible molesta hasta que se resuelve.

Lo mismo vale para las versiones tachadas y los párrafos descartados. No los dejes dentro del capítulo «por si acaso»: guárdalos en un archivo aparte o confía en el control de versiones. Un archivo que mezcla libro y sobras acaba publicando sobras.

### El aspecto se define en otro sitio

Si en el archivo no se dice la fuente ni el tamaño, ¿quién lo dice? La salida. Para HTML y EPUB, una hoja de estilo en CSS. Para un documento de procesador, una plantilla con estilos definidos. Para PDF, un sistema de composición o una hoja de estilo, según la herramienta.

Esto invierte la costumbre. No centras un título pulsando un botón: decides que los títulos de capítulo se centran y lo escribes en la hoja de estilo. Si un solo título debe ser distinto, tendrás que darle una clase, y ahí vuelves a las extensiones. Pregúntate antes si de verdad debe ser distinto.

![Dos columnas que comparan escribir viendo las marcas con escribir en un procesador visual, con lo que cada uno hace fácil](../../../assets/diagramas/clases/25-07-3.svg)

La comparación no dice que un método sea mejor. El editor visual también puede usarse con estilos disciplinados, como viste en clases anteriores. La diferencia es cuál de las dos cosas queda a la vista por defecto, y por tanto qué errores cometerás con más facilidad.

### Convenciones para un libro

Un libro es muchos archivos y muchos meses. Sin acuerdos, cada capítulo sale distinto. Escribe una hoja corta con las decisiones: un archivo por capítulo, numerado con dos cifras para que se ordenen; primer nivel para el título del capítulo; asteriscos para énfasis; guion para listas; qué signo separa escenas; dónde van las imágenes; cómo se nombran las notas; qué variante y qué conversor.

Añade las normas tipográficas del español que no dependen de Markdown: comillas angulares o inglesas, raya de diálogo, espacios. La notación no las aplica por ti. Algunos conversores transforman comillas rectas y guiones dobles en signos tipográficos, con criterios pensados a veces para el inglés. Si escribes directamente los caracteres que quieres, no dependes de esa transformación.

Una costumbre útil para textos que vas a revisar con control de versiones es poner cada frase en su propia línea. Como las líneas seguidas se unen al convertir, el resultado no cambia, y las diferencias entre versiones se leen mucho mejor.

### Cuándo conviene y cuándo no

Conviene para textos con estructura clara y diseño moderado: manuales, ensayos, documentación, novelas sin maquetación especial, contenidos que van a la web. Conviene cuando quieres una sola fuente y varias salidas.

No conviene, o no basta, para libros donde el diseño es parte del contenido, como álbumes ilustrados, poesía visual, libros de texto con cajas y márgenes activos o tablas muy complejas. Tampoco si tu corrector trabaja solo en un procesador y no quiere aprender otra cosa: puedes escribir en Markdown y convertir para él, pero la vuelta de sus cambios tendrá un coste.

### Revisar un archivo antes de darlo por bueno

Como las marcas son texto, se pueden revisar de forma sistemática. Antes de entregar o convertir, recorre el archivo con cuatro miradas. La primera sigue solo los encabezados: léelos en orden y comprueba que forman el índice que esperas, sin niveles saltados ni dos títulos idénticos. La segunda busca marcas sin cerrar, como un asterisco suelto o un bloque de código al que le falta el cierre, porque este último se traga todo lo que viene detrás y es el fallo más aparatoso.

La tercera comprueba las referencias: cada nota llamada tiene su definición, cada enlace por referencia tiene su dirección y cada ruta de imagen apunta a un archivo que existe. La cuarta es de lectura, con la vista convertida y no con la fuente, buscando lo que el ojo no ve en las marcas: espacios antes de un signo, comillas que no casan, palabras repetidas.

Hay programas que revisan el estilo de las marcas y avisan de irregularidades, por ejemplo sangrías inconsistentes o líneas en blanco que faltan. Pueden ahorrar tiempo en proyectos largos. Sus reglas son preferencias configurables, no la verdad sobre Markdown, así que desactiva las que contradigan tus convenciones en lugar de cambiar el libro para contentar a la herramienta. Y recuerda que ninguna de ellas lee el sentido: un archivo impecable puede tener un capítulo equivocado.

## Ejemplo guiado

El texto de este apartado es ficticio.

### Del borrador pegado al capítulo limpio

Baltasar tiene este borrador, copiado de un mensaje:

```text
CAMBIAR LAS CUERDAS
Antes de empezar lava tus manos.
Necesitas: un paño, el juego nuevo y un afinador.
1998. Ese año aprendí a no soltar todas a la vez.
*Importante* no uses alicates sobre el puente
```

Tiene cuatro problemas: el título está en mayúsculas sin marca, las líneas se unirán en un párrafo, la enumeración va dentro de una frase y la línea del año se convertiría en lista. Lo reescribe así:

```markdown
## Cambiar las cuerdas

Antes de empezar, lávate las manos.

Necesitas:

- un paño seco;
- el juego de cuerdas nuevo;
- un afinador.

1998\. Ese año aprendí a no soltar todas las cuerdas a la vez.

**Importante:** no uses alicates sobre el puente.

### Orden recomendado

1. Afloja una sola cuerda.
2. Retírala y limpia la zona.
3. Coloca la nueva sin tensarla del todo.
4. Repite con la siguiente.

| Paso | Riesgo si se salta |
|------|--------------------|
| Una cuerda cada vez | El puente puede moverse |
| Tensar poco a poco | La cuerda puede romperse |

La afinación de las primeras horas es inestable.[^estira]

[^estira]: Nota ficticia del autor: las cuerdas nuevas ceden al principio.
```

El contenido sobre instrumentos es parte del ejemplo y no una guía técnica; un libro real debería validarlo con un profesional.

### Convertir y mirar

Baltasar abre el archivo en una vista previa y después lo convierte a HTML con la herramienta que tiene. Revisa una lista de puntos: ¿hay un solo título de cada nivel donde corresponde?, ¿la línea del año es un párrafo?, ¿la tabla se ve como tabla?, ¿la nota aparece al final y enlaza de vuelta? En la primera prueba la tabla sale como texto con barras. La causa es que su conversor no activa esa extensión. Cambia de opción o de herramienta y anota en su hoja de convenciones la variante exacta que usa.

El luthier abre el archivo en el teléfono sin convertir. Lee sin dificultad y responde con una observación sobre el orden. Esa es la otra ventaja: el original se puede leer tal como está.

### Segundo caso: un poema y sus saltos

La amiga de Baltasar, también ficticia, le pide probar la notación con cuatro versos para el epílogo del manual:

```markdown
La cuerda recuerda la mano\
que la tensó una tarde,\
y guarda, mientras calla,\
el calor del aire.
```

La barra al final de cada verso pide un salto sin abrir párrafo. En la vista previa de ella salen cuatro líneas. En la herramienta de Baltasar, también. En un tercer servicio, que ella usa para compartir, las barras aparecen escritas al final de los versos, porque su procesador no sigue esa regla. Prueban entonces los bloques de líneas propios de otro conversor y descubren que tampoco funcionan allí.

La salida razonable no es buscar la marca mágica. Deciden que el epílogo se prepara según el destino: con la barra en la fuente del libro, que se convierte con una herramienta conocida, y como texto pegado y revisado a mano en el servicio para compartir. Anotan la excepción en las convenciones. Una excepción escrita es manejable; una descubierta por un lector, no.

El caso enseña a separar dos preguntas. ¿Qué quiero que sea el texto? Cuatro versos de una estrofa. ¿Qué entiende cada destino? Eso se averigua probando. La primera respuesta no cambia; la segunda depende de la herramienta y de su versión.

## Práctica

**Materiales:** un editor de texto plano, una herramienta que muestre vista previa o convierta a HTML, una imagen propia y una página de texto tuyo.

**Tiempo orientativo:** dos horas.

1. **Carpeta (10 minutos).** Crea «capitulo-md» con «01-capitulo.md», «imagenes» y «convenciones.md».
2. **Estructura (25 minutos).** Escribe el capítulo, de unas quinientas palabras, con un título, dos niveles de subtítulo y varios párrafos.
3. **Elementos (35 minutos).** Añade una lista ordenada, una lista anidada, una cita en bloque, una tabla, una imagen con texto alternativo, un enlace descriptivo y una nota.
4. **Trampas (15 minutos).** Incluye a propósito un año al comienzo de línea, un asterisco literal y un salto de línea dentro de una estrofa. Resuelve cada uno.
5. **Conversión (20 minutos).** Convierte a HTML u otro formato. Abre el resultado.
6. **Comprobación (15 minutos).** Recorre los elementos uno por uno y anota qué llegó bien y qué no.

**Entregables:** «01-capitulo.md», el archivo convertido, «convenciones.md» con la variante y la herramienta con su versión, y «verificacion.md».

Si no puedes instalar nada, muchas aplicaciones de notas muestran vista previa. Anota cuál usaste, porque su variante condiciona el resultado.

## Ejercicios

**1. Marcar.** Toma media página sin formato y márcala. *Criterio de aceptación:* al convertir, los encabezados, párrafos y listas aparecen como tales. *Pista:* empieza por las líneas en blanco.

**2. Reparar.** Este fragmento sale como un solo bloque: tres líneas que empiezan con guion justo después de una frase sin línea en blanco, en un procesador estricto. *Criterio:* propones el cambio mínimo. *Solución:* añadir una línea en blanco antes de la lista; algunos procesadores la exigen y otros no, así que ponerla siempre evita el problema.

**3. Escapar.** Escribe de modo literal una línea que empiece con almohadilla y otra con un número y punto. *Criterio:* ninguna se convierte en título o lista. *Pista:* la barra invertida va delante del signo que activa la marca.

**4. Describir imágenes.** Redacta el texto alternativo de tres imágenes: una decorativa, un diagrama y una foto que muestra un defecto. *Criterio:* cada texto corresponde a la función. *Solución comentada:* la decorativa puede quedar vacía; el diagrama resume la relación que muestra; la foto nombra el defecto visible, no solo el objeto.

**5. Medir portabilidad.** Abre tu archivo en dos herramientas distintas. *Criterio:* listas al menos dos diferencias o confirmas elemento por elemento que no las hay. *Pista:* mira notas, tablas y saltos.

**6. Decidir.** Recomienda o no Markdown para un poemario con versos sangrados a distintas alturas. *Criterio:* explicas qué puede perderse y propones una alternativa o una extensión, con la prueba que harías. *Solución comentada:* la notación básica no controla la posición del verso; habría que usar bloques de líneas de una herramienta concreta o maquetar aparte, y probar en cada destino.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
|---|---|---|
| Líneas que se juntan | Falta línea en blanco o salto explícito | Separar párrafos; usar barra invertida donde proceda |
| Título que sale como texto | Falta el espacio tras la almohadilla | Dejar un espacio |
| Lista anidada plana | Sangría insuficiente o irregular | Alinear con el texto del elemento padre |
| Tabla visible como barras | El procesador no admite la extensión | Activarla o cambiar de herramienta |
| Imagen que no aparece | Ruta equivocada o carpeta movida | Usar rutas relativas y nombres simples |
| Signos raros en vocales | Codificación distinta de UTF-8 | Abrir y guardar en UTF-8 |
| Comillas alteradas en el código | Editor con sustituciones automáticas | Usar un editor de texto plano |

El error de fondo es usar la marca por su aspecto: un título de cuarto nivel para conseguir letra pequeña, una cita en bloque para sangrar un párrafo, una tabla para colocar dos columnas. El texto dice entonces algo falso sobre sí mismo y la conversión lo delata.

El segundo error es descubrir al final que la herramienta de salida no entiende la extensión que usaste en todo el libro. Haz la prueba completa con el primer capítulo.

## Autoevaluación

**1. ¿Qué significa que Markdown separe contenido y aspecto?**

<details><summary>Respuesta</summary>

Que el archivo declara qué es cada parte, como título o lista, y no con qué fuente, tamaño o color se muestra. Eso lo decide la herramienta o la hoja de estilo de salida.

</details>

**2. Dos líneas seguidas sin línea en blanco, ¿cuántos párrafos son?**

<details><summary>Respuesta</summary>

En el comportamiento común, uno. Algunas aplicaciones muestran el salto, por eso hay que probar en el destino.

</details>

**3. ¿Las tablas forman parte de la sintaxis original?**

<details><summary>Respuesta</summary>

No. Son una extensión muy difundida, que cada procesador admite o no.

</details>

**4. ¿Qué es CommonMark?**

<details><summary>Respuesta</summary>

Una especificación detallada de Markdown con ejemplos de prueba, creada para resolver las ambigüedades de la descripción original.

</details>

**5. ¿Cómo evitas que «2001. Volví al taller.» sea una lista?**

<details><summary>Respuesta</summary>

Escapando el punto con una barra invertida delante, o reescribiendo la frase para que no empiece por el número.

</details>

**6. ¿Qué dos cosas hacen accesible una imagen y un enlace?**

<details><summary>Respuesta</summary>

Un texto alternativo que exprese lo que la imagen aporta y un texto de enlace que diga adónde conduce.

</details>

**7. Necesitas que ciertos títulos de obra se distingan del énfasis. ¿Basta la sintaxis común?**

<details><summary>Respuesta</summary>

No. Ambos salen como énfasis. Haría falta una extensión que asigne clases o usar otra notación.

</details>

**8. ¿Por qué poner una frase por línea puede ayudar?**

<details><summary>Respuesta</summary>

Porque las herramientas de comparación trabajan por líneas. Con una frase en cada una se ve qué frase cambió, sin alterar el resultado convertido.

</details>

## Glosario

| Término | Inglés | Definición |
|---|---|---|
| Lenguaje de marcas | markup language | Sistema de señales dentro del texto que describen sus partes |
| Texto plano | plain text | Archivo que solo contiene caracteres, sin formato oculto |
| Procesador de Markdown | Markdown parser | Programa que interpreta las marcas y produce una estructura |
| Extensión | extension | Sintaxis añadida a la base por una herramienta o variante |
| Escapar | escaping | Indicar que un signo debe tomarse literalmente |
| Bloque de código | code block | Fragmento mostrado tal cual, sin interpretar marcas |
| Texto alternativo | alt text | Descripción que sustituye a una imagen cuando no puede verse |
| Hoja de estilo | style sheet | Reglas que definen el aspecto de los elementos |
| Metadatos | metadata | Datos sobre el documento, como título, autor o idioma |
| UTF-8 | UTF-8 | Codificación de caracteres que permite representar los de casi todas las lenguas |

## Evidencia y criterio de aceptación

El artefacto es un capítulo breve en Markdown con encabezados, listas, tabla, nota y verificación de conversión.

**Lista de verificación:**

- Jerarquía de encabezados sin saltos injustificados.
- Una lista ordenada y otra anidada correctas.
- Tabla y nota que llegan a la salida.
- Imagen con texto alternativo y enlace con texto descriptivo.
- Trampas de escape resueltas.
- Variante, herramienta y versión anotadas.
- Informe de qué se comprobó.

| Nivel | Descripción |
|---|---|
| Insuficiente | Marcas incorrectas o ningún resultado convertido |
| Suficiente | Elementos correctos y conversión revisada |
| Sólido | Además, documenta diferencias entre dos herramientas y fija convenciones justificadas |

## Límites

La clase no cubre todas las extensiones ni la escritura de hojas de estilo, que aparece en «HTML/CSS para EPUB», ni la línea de órdenes, que se estudia al hablar de Pandoc. Los comportamientos descritos son los habituales; una herramienta concreta puede apartarse de ellos, y las versiones cambian.

Markdown no corrige, no valida normas editoriales y no garantiza accesibilidad. Te ayuda a que la estructura exista, pero un encabezado puede estar mal elegido y un texto alternativo puede no decir nada.

Sobre derechos, incluir una imagen mediante su dirección no te da permiso para usarla; la reutilización depende de la licencia y de la ley aplicable, y esto no es asesoría legal. Sobre IA, si pides a un asistente que convierta un texto a Markdown, compara el resultado con el original porque puede cambiar palabras además de marcas, no le entregues material ajeno sin permiso y declara el uso.

### Preguntas frecuentes

**¿Puedo mezclar HTML dentro de Markdown?** Muchos procesadores lo permiten para HTML, pero ese fragmento puede perderse al convertir a otros formatos. Úsalo como excepción y pruébalo.

**¿Sirve para enviar un manuscrito a una editorial?** Depende de lo que pida. Lo habitual es convertirlo al formato solicitado y revisarlo antes de enviar.

## Fuentes

- John Gruber, descripción original de la sintaxis de Markdown. Qué respalda: el origen, la intención de legibilidad y las marcas básicas. (verificada: https://daringfireball.net/projects/markdown/; consultada el 2026-12-25).
- CommonMark, especificación. Qué respalda: las reglas de párrafos, saltos, listas, énfasis y enlaces. (oficial; verificada: https://spec.commonmark.org/0.31.2/; consultada el 2026-12-25).
- GitHub, especificación de GitHub Flavored Markdown. Qué respalda: tablas, listas de tareas y tachado como extensiones. (oficial; verificada: https://github.github.com/gfm/; consultada el 2026-12-25).
- Pandoc, manual de usuario. Qué respalda: notas al pie, metadatos y otras extensiones de su variante. (oficial; verificada: https://pandoc.org/MANUAL.html; consultada el 2026-12-25).
- Unicode Consortium, Unicode Standard. Qué respalda: la codificación de caracteres que UTF-8 representa. (oficial; verificada: https://www.unicode.org/standard/standard.html; consultada el 2026-12-25).
- W3C, Web Content Accessibility Guidelines. Qué respalda: texto alternativo y enlaces comprensibles. (oficial; verificada: https://www.w3.org/TR/WCAG22/; consultada el 2026-12-25).

## Conexiones y siguiente paso

Esta clase retoma la idea de estilos de «Word y estilos» y explica los archivos de «Obsidian». Prepara «Control de versiones con Git para textos», que aprovecha que el texto plano se compara línea a línea, y «HTML/CSS para EPUB», donde definirás el aspecto.

La siguiente clase es «Pandoc y conversión de formatos». Ya tienes un capítulo estructurado. Ahora aprenderás a convertirlo en varios formatos con instrucciones que puedes guardar y repetir, y a reconocer qué se pierde en el camino. Lleva contigo tu capítulo y tu hoja de convenciones.

---

<div align="center">

**[← Clase 25.06](../../25/06/README.md) · [📘 Bloque 25](../../../partes/25-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 25.08 →](../../25/08/README.md)**

[⏮ Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [Bloque 26 ⏭](../../../partes/26-tipografia-diseno-y-produccion-fisica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
