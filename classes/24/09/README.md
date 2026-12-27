<div align="center">

# 📗 Clase 24.09 — LaTeX

**Bloque 24 · Software y producción editorial · clase 9 de 29**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 24.08](../../24/08/README.md) · [📘 Bloque 24](../../../partes/24-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.10 →](../../24/10/README.md)**

[⏮ Bloque 23](../../../partes/23-autopublicacion-y-plataformas-online.md) · [Bloque 25 ⏭](../../../partes/25-tipografia-diseno-y-produccion-fisica.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Jefe/a de proyectos editoriales](../../../roles/jefe-proyectos-editoriales.md) · [Diseñador/a editorial y maquetador/a](../../../roles/disenador-editorial-maquetador.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Director/a de audiolibro y productor/a de audio](../../../roles/director-produccion-audio.md)

## Antes de empezar

En «Markdown» y en «Pandoc y conversión de formatos» escribiste con marcas y convertiste un texto a varios formatos. Viste que el PDF necesita un motor de composición externo, y que a menudo ese motor pertenece a la familia de LaTeX. De «Word y estilos» traes la idea central: declarar la función de cada parte y dejar que una regla decida el aspecto. LaTeX la lleva más lejos que ningún programa que hayas visto en el bloque.

TeX es un sistema de composición tipográfica creado por Donald Knuth, informático que quería que sus libros de matemáticas se compusieran bien. LaTeX es un conjunto de órdenes construido sobre TeX, iniciado por Leslie Lamport, que permite trabajar con ideas como capítulo, sección, teorema o bibliografía en lugar de decidir cada espacio. Se distribuye libremente y sigue mantenido por un proyecto colectivo.

El caso conductor es ficticio. Hermelinda Castaño, profesora de secundaria, escribe un cuaderno de física para sus alumnos: ecuaciones numeradas, referencias como «véase la ecuación 2.3», figuras, una pequeña bibliografía. En el procesador, cada vez que inserta un ejercicio los números se descuadran. Quiere saber si LaTeX le conviene.

Vas a producir un documento breve con referencias cruzadas, bibliografía y PDF generado.

## Resultados de aprendizaje

Al finalizar podrás:

1. Explicar qué hacen el motor, el formato, la clase y los paquetes en un documento LaTeX.
2. Escribir un documento con preámbulo, estructura de secciones, listas, figuras y tablas.
3. Numerar ecuaciones y usar etiquetas y referencias que se actualizan solas.
4. Preparar una base bibliográfica, citar y generar la lista de obras.
5. Leer el registro de compilación y resolver los errores y avisos más frecuentes.
6. Valorar con criterios si LaTeX conviene para un proyecto, incluidos accesibilidad y entrega a terceros.

## Por qué importa

El problema auténtico de los textos técnicos es la coherencia bajo cambios. Un libro con decenas de ecuaciones, figuras y remisiones es una red: mover una pieza cambia números en muchos sitios. Mantenerla a mano es lento y deja errores que el lector descubre cuando «la figura 4» no es la figura 4.

LaTeX resuelve esa red con nombres en lugar de números. Tú escribes «la ecuación cuyo nombre es caída libre» y el sistema calcula qué número le toca. Además compone párrafos y fórmulas con una calidad que explica su presencia en la publicación académica. A cambio, escribes órdenes, lees mensajes a veces oscuros y aceptas que cambiar el diseño puede ser laborioso.

| Tema | Mecanismo | Por qué importa |
|---|---|---|
| Fuente de texto | Órdenes y contenido en un archivo plano | Se versiona y se revisa |
| Clases | Definen el diseño de un tipo de documento | Un libro y un artículo se comportan distinto |
| Paquetes | Añaden funciones | Fórmulas, imágenes, idioma, bibliografía |
| Etiquetas y referencias | El número se calcula | Los cambios no rompen remisiones |
| Bibliografía | Datos separados del texto | Una sola fuente de datos, varios estilos |
| Registro | Informa errores y avisos | Sin leerlo no sabes si salió bien |

## La idea, paso a paso

### Componer no es escribir en pantalla

En un procesador ves la página mientras escribes. En LaTeX escribes una fuente y la compilas: el programa lee todo, calcula dónde va cada cosa y produce un PDF. Compilar significa traducir la fuente a la salida.

Esta separación permite que el sistema tome decisiones mirando el conjunto. Por ejemplo, al partir un párrafo en líneas no decide línea por línea, sino buscando un buen reparto para el párrafo entero. También implica que no puedes arrastrar una figura con el ratón: describes lo que quieres y el sistema la coloca según sus reglas.

![Cuatro capas anidadas: el motor que compone, el formato LaTeX, la clase y paquetes elegidos y el contenido del autor](../../../assets/diagramas/clases/24-09-2.svg)

La figura ordena las piezas. El motor es quien compone; LaTeX le añade órdenes comprensibles; la clase y los paquetes definen diseño y funciones; tú aportas el contenido. Cuando algo falla, saber en qué capa ocurre orienta la búsqueda. En la práctica las capas se entremezclan y un paquete puede modificar mucho el comportamiento de una clase.

### Instalar o usar en línea

Puedes instalar una distribución, que es un conjunto de motores, paquetes y herramientas, o usar un editor en línea que compila en sus servidores. La instalación funciona sin conexión y te da control de versiones; ocupa bastante espacio. El servicio en línea evita instalar y facilita colaborar, pero tus textos se alojan en un tercero y sus límites y condiciones cambian. Si tu material es inédito o contiene datos de alumnos, piensa dónde lo subes. Las condiciones de esos servicios no se consultaron para esta versión: léelas y anota la fecha.

Hay varios motores. El más antiguo de uso común es pdfLaTeX. LuaLaTeX y XeLaTeX manejan con comodidad caracteres de muchas escrituras y permiten usar las fuentes instaladas en el sistema. Para un texto en español con fuentes estándar cualquiera sirve; si necesitas una fuente concreta del sistema, usa uno de los dos últimos.

### El documento mínimo

Un documento tiene dos partes: el preámbulo, donde se configura, y el cuerpo, donde está el contenido.

```latex
\documentclass[11pt]{book}
\usepackage[spanish]{babel}
\usepackage{amsmath}
\usepackage{graphicx}
\usepackage[hidelinks]{hyperref}

\title{Cuaderno de movimiento}
\author{Hermelinda Castaño (ficticia)}

\begin{document}
\maketitle
\tableofcontents

\chapter{Caída}
Un cuerpo que cae desde el reposo aumenta su rapidez.

\end{document}
```

Las órdenes empiezan con una barra invertida. Los argumentos obligatorios van entre llaves y las opciones entre corchetes. Un entorno empieza con una orden de inicio y termina con la de fin del mismo nombre; si falta el cierre, habrá error.

Algunos signos tienen un significado especial: el porcentaje comienza un comentario, el signo de dólar abre fórmulas, el ampersand separa columnas, la almohadilla y el guion bajo tienen usos propios. Para escribirlos literalmente hay que precederlos de una barra invertida. El olvido más clásico: escribir «50% de descuento» y ver desaparecer el resto de la línea, porque quedó comentado.

El porcentaje, por otra parte, es útil: permite dejar notas en la fuente que no saldrán en el PDF. Saldrán, eso sí, si compartes la fuente.

### Clase y diseño

La primera línea elige la clase. Entre las estándar están `article`, `report` y `book`. Las colecciones `KOMA-Script` y `memoir` ofrecen clases más configurables para libros. La clase decide márgenes, encabezados, cómo se ve un capítulo y si hay páginas pares e impares distintas.

El tamaño de página y los márgenes se ajustan con el paquete `geometry`. Para un cuaderno impreso, decide primero el formato físico, porque afecta a todo lo demás. Las imprentas fijan medidas, márgenes interiores y sangrado que dependen del servicio y cambian; no se consultaron para esta versión. Revísalos antes de componer el interior definitivo.

Un consejo que ahorra disgustos: elige una clase adecuada y modifícala poco. La tentación de rehacer el diseño a base de órdenes sueltas produce preámbulos enormes que nadie entiende.

### Idioma

El paquete `babel` con la opción del español cambia los nombres automáticos, como «Capítulo», «Índice» o «Figura», y aplica la partición de palabras correcta. También introduce convenciones que pueden sorprender, como ciertas abreviaturas con signos o la forma de nombrar las tablas. La documentación del módulo para español explica cómo activar o desactivar cada una. Si un signo se comporta de forma extraña, mira allí antes de culpar a tu código.

Declarar el idioma afecta a la composición: con las reglas de otro idioma, las palabras se cortan mal al final de línea.

### Estructura y listas

Las órdenes de sección forman la jerarquía: `\chapter`, `\section`, `\subsection`. La numeración y el índice salen solos. No numeres a mano ni escribas «2.1» delante del título.

```latex
\section{Antes de medir}
Necesitarás:
\begin{itemize}
  \item una regla;
  \item un cronómetro;
  \item paciencia.
\end{itemize}

\begin{enumerate}
  \item Marca la altura.
  \item Suelta sin empujar.
\end{enumerate}
```

Los párrafos se separan con una línea en blanco, como en Markdown. No uses la orden de salto de línea para separar párrafos: produce espacios raros y confunde la composición.

### Comillas, rayas y otros detalles del texto

El texto corriente también tiene sus reglas. Las comillas del teclado no se convierten solas en comillas de apertura y cierre en todos los motores; conviene escribir los caracteres que quieres o usar un paquete que las gestione, como `csquotes`, que además permite cambiar de estilo en todo el documento. En español son habituales las comillas angulares en libros, con las inglesas para las citas dentro de citas, aunque las normas de cada editorial pueden pedir otra cosa.

Los guiones son tres signos distintos. El corto une palabras; el mediano suele marcar intervalos de números; la raya abre diálogos e incisos. En la fuente puedes escribir uno, dos o tres guiones seguidos, o directamente el carácter. Escribir el carácter deja la fuente más clara para quien la revise.

El espacio duro, que se escribe con la tilde, merece un hábito: úsalo entre un número y su unidad cuando no lo resuelva un paquete, entre la abreviatura y lo abreviado, y antes de una referencia. Evita que un «2» quede al final de línea y los «metros» al principio de la siguiente.

Para resaltar, la orden de énfasis alterna la cursiva según el contexto: dentro de un párrafo ya en cursiva, el énfasis vuelve a redonda. Es un buen ejemplo de marca que declara función y no forma. Reserva la negrita para lo que de verdad funciona como señal de búsqueda, como un término definido.

### Matemáticas

Las fórmulas dentro del texto van entre signos de dólar; las destacadas y numeradas, en entornos. El paquete `amsmath` amplía las posibilidades.

```latex
La velocidad crece de forma proporcional al tiempo, $v = g t$.

\begin{equation}
  h = \frac{1}{2} g t^{2}
  \label{eq:caida}
\end{equation}
```

Para varias ecuaciones alineadas se usa el entorno `align`, marcando con un ampersand el punto de alineación. Las letras en modo matemático salen en cursiva porque representan variables. Las unidades y los nombres de funciones no son variables y deben ir en redonda; hay órdenes y paquetes dedicados a escribir magnitudes con unidades de forma coherente.

Un detalle del español: con la configuración de idioma, el separador decimal en las fórmulas puede convertirse de punto a coma. Decide qué convención sigue tu libro, mira cómo la controla el paquete de idioma y revísalo en el PDF.

El contenido físico de este ejemplo es simplificado: la relación supone que no hay resistencia del aire. Un libro para alumnos debe decir sus supuestos.

### Teoremas, ejercicios y cajas propias

Un libro didáctico repite estructuras: definiciones, ejemplos, ejercicios, soluciones. LaTeX permite declarar entornos numerados para cada una. Con el paquete `amsthm`, una línea en el preámbulo crea un entorno «ejercicio» que numera solo y se puede etiquetar y citar.

```latex
\theoremstyle{definition}
\newtheorem{ejercicio}{Ejercicio}[chapter]

\begin{ejercicio}
  \label{ej:balcon}
  Estima la altura de un balcón a partir del tiempo de caída.
\end{ejercicio}
```

El argumento entre corchetes final hace que la numeración reinicie en cada capítulo. La ganancia es la misma que con las ecuaciones: insertas un ejercicio nuevo y todos se renumeran, con sus remisiones.

Las soluciones plantean una decisión editorial antes que técnica. Pueden ir tras cada ejercicio, al final del libro o en un solucionario aparte para el profesorado. Existen paquetes que recogen las soluciones escritas junto a cada enunciado y las imprimen donde les digas, o no las imprimen. Si el libro del alumno y el del docente salen de la misma fuente, asegúrate de revisar el PDF del alumno buscando soluciones filtradas. Es el tipo de fallo que no perdona.

No conviertas todo en caja. Marcos de colores, fondos y filetes pueden ayudar a encontrar un ejemplo, y en exceso compiten entre sí. Además, si la distinción depende solo del color, se pierde en una impresión en blanco y negro y para quien no percibe ese color. Acompáñala siempre de un rótulo en palabras.

### Etiquetas y referencias cruzadas

Aquí está la razón de peso. Pones una etiqueta con un nombre en lo que quieras citar y la llamas después.

```latex
Como muestra la ecuación~\eqref{eq:caida}, la altura crece
con el cuadrado del tiempo. Véase la figura~\ref{fig:montaje}
en la página~\pageref{fig:montaje}.
```

La tilde produce un espacio que no permite separar la palabra del número al final de línea. Nombra las etiquetas con un prefijo que indique el tipo, como `eq:`, `fig:` o `sec:`; tus referencias serán legibles.

La etiqueta de una figura o tabla debe ir después de su pie, porque el número se asigna al crear el pie. Si la pones antes, la referencia mostrará otro número, a menudo el de la sección, y nadie te avisará.

### Figuras y tablas flotantes

Una figura en LaTeX suele ser un flotante: un elemento que el sistema puede mover para no dejar huecos.

```latex
\begin{figure}[tbp]
  \centering
  \includegraphics[width=0.7\linewidth]{imagenes/montaje}
  \caption{Montaje para medir tiempos de caída.}
  \label{fig:montaje}
\end{figure}
```

Las letras entre corchetes indican preferencias: arriba, abajo, página de flotantes. Al principio desespera que la figura no quede «aquí». La solución sensata es no escribir «la figura de abajo», sino referirse a ella por número, y dejar los ajustes finos para el final, cuando el texto ya no cambie.

Las tablas usan el entorno `tabular`, donde una letra por columna indica la alineación, el ampersand separa celdas y la doble barra invertida termina la fila. El paquete `booktabs` ofrece filetes horizontales limpios. Las tablas complejas son de lo más trabajoso del sistema.

### Bibliografía

Los datos de las obras se guardan en un archivo aparte, con una entrada por obra y una clave.

```bibtex
@book{iturbe2011,
  author    = {Iturbe, Ramona},
  title     = {Medir en el aula},
  publisher = {Ediciones del Patio},
  year      = {2011}
}
```

La obra es inventada. En el texto se cita por su clave con `\cite` o con las variantes que ofrezca tu paquete. Hoy un camino habitual es el paquete `biblatex` con el programa `biber`; otro, más antiguo y aún exigido por muchas revistas y editoriales, es `BibTeX` con estilos propios. Usa el que te pidan.

El estilo de citas se elige en el preámbulo y se aplica a todas. Los datos, en cambio, los pones tú y el sistema no comprueba que sean ciertos. Verifica cada entrada contra la obra, especialmente las copiadas de catálogos automáticos o generadas por asistentes, que pueden inventar referencias verosímiles.

### Índice analítico

El índice de materias es distinto del índice de contenido. No sale de los encabezados: lo decides tú marcando en el texto los lugares que trata cada concepto. En LaTeX se usa la orden de índice junto a la palabra, y un paquete como `imakeidx` genera la lista con sus páginas.

La parte difícil no es la orden, sino el criterio. Un índice que recoge cada aparición de «velocidad» no sirve; el lector quiere las páginas donde se explica. Decide la forma de las entradas (singular o plural, sustantivo antes que verbo), agrupa las subentradas y revisa los sinónimos para que quien busque «rapidez» llegue al mismo sitio. Marcar al escribir ayuda, pero la revisión final se hace con el texto cerrado y leyendo el índice como lo leería un alumno perdido. Las páginas se actualizan solas; las decisiones, no.

### Varias compilaciones y el registro

![Secuencia de cinco pasos: escribir la fuente, compilar, generar bibliografía, volver a compilar para fijar referencias y revisar el PDF y el registro](../../../assets/diagramas/clases/24-09-1.svg)

El diagrama explica un comportamiento que desconcierta: la primera vez, las referencias aparecen como signos de interrogación. En la primera pasada el sistema anota dónde quedó cada etiqueta; en la siguiente usa esas notas. La bibliografía requiere además ejecutar su programa entre medias. Herramientas como `latexmk` repiten las pasadas necesarias automáticamente. La figura no incluye índices analíticos ni glosarios, que añaden sus propios pasos.

Cada compilación genera un registro, un archivo con todo lo que pasó. Distingue dos niveles. Los errores detienen o dañan la salida: una orden desconocida, una llave sin cerrar, un entorno mal terminado. Los avisos permiten terminar: referencias sin definir, etiquetas duplicadas, cajas que sobresalen.

Ante un error, lee el primero, no el último, porque los siguientes suelen ser consecuencia. El mensaje da un número de línea; el fallo puede estar un poco antes. Si no lo encuentras, comenta la mitad del documento y compila: así acotas dónde está. Es una búsqueda por mitades y funciona siempre que el error sea local.

El aviso de caja demasiado llena significa que una línea se sale del margen porque no hubo forma aceptable de partirla. En pantalla apenas se nota; en papel se ve. Se arregla reescribiendo la frase, indicando dónde puede partirse una palabra o permitiendo más flexibilidad. Hazlo al final, cuando el texto esté cerrado.

### Proyectos grandes

Un libro se divide en archivos: uno principal con el preámbulo y uno por capítulo, incluidos con `\include` o `\input`. Reúne tus órdenes propias en el preámbulo o en un archivo de estilo.

Las órdenes propias son el equivalente de los estilos de carácter. Si defines una orden para los términos nuevos, puedes cambiar su aspecto en un solo lugar y usarla después para alimentar el índice.

```latex
\newcommand{\termino}[1]{\textbf{#1}\index{#1}}
```

Nombra por función, no por apariencia. Una orden llamada «azulgrande» dejará de tener sentido el día que sea roja.

Guarda la fuente, las imágenes y la bibliografía juntas. Los archivos auxiliares que genera la compilación pueden borrarse y recrearse; no los trates como parte del original. Esto hace que un proyecto LaTeX se lleve muy bien con el control de versiones, que verás en la clase siguiente.

### Seguridad y accesibilidad

Un documento LaTeX es en cierta medida un programa. Algunas configuraciones permiten que durante la compilación se ejecuten órdenes del sistema. No actives esa posibilidad para archivos que no entiendes y ten cuidado con proyectos descargados.

La accesibilidad es un punto débil histórico: un PDF de LaTeX puede verse impecable y carecer de la estructura que necesita un lector de pantalla, y las fórmulas son especialmente difíciles. El proyecto LaTeX trabaja en la producción de PDF etiquetado y la situación cambia. Si tu material debe ser accesible, comprueba qué admite la versión que usas, prueba con las herramientas reales y considera ofrecer además una versión HTML. Que compile no dice nada sobre si se puede leer con apoyo técnico.

### Entregar a otros

Antes de enviar tu trabajo, pregunta qué espera recibir la otra parte. Puede ser solo el PDF, la fuente completa o un formato de procesador. Si es la fuente, envía una carpeta que compile desde cero en otro equipo: archivo principal, capítulos, imágenes, bibliografía, tus archivos de estilo y una nota con el motor y la orden. Pruébalo tú mismo copiando la carpeta a un lugar nuevo, porque es frecuente que dependa de un archivo que solo está en tu ordenador.

Si usaste una fuente tipográfica del sistema, el destinatario quizá no la tenga y su copia saldrá distinta o no compilará. Indica cuál es y comprueba su licencia antes de enviarla. Si la otra parte solo lee PDF y anota sobre él, acuerda que las correcciones se hacen en tu fuente y que cada ronda lleva fecha.

Revisa además lo que viaja sin querer. Los comentarios con porcentaje pueden contener notas sobre personas, versiones descartadas o soluciones. Limpiarlos antes de entregar es parte del trabajo.

### Cuándo conviene y cuándo no

![Cuatro cuadrantes que cruzan mucha o poca complejidad estructural con equipo que domina o no domina LaTeX](../../../assets/diagramas/clases/24-09-3.svg)

La matriz resume la decisión. La estructura incluye fórmulas, referencias, índices y bibliografía. El dominio incluye a todos los que deban tocar la fuente. Los cuadrantes son tendencias, no reglas: una editorial puede exigir su propia plantilla y eso decide por ti, o prohibirla porque maqueta en otra herramienta.

LaTeX es excesivo para una novela sencilla si nadie lo conoce. También complica la corrección con personas que solo usan procesador: la conversión de ida y vuelta es imperfecta. Para libros muy visuales, con composición página a página, una herramienta de autoedición resulta más natural.

### Cómo aprender sin ahogarse

La curva de aprendizaje se suaviza si no intentas aprenderlo todo antes de escribir. Empieza por un documento que compile y añade una cosa cada vez, compilando después de cada una. Cuando algo falle, sabrás que la causa está en lo último que tocaste. Guarda una copia del último estado que funcionaba antes de probar un paquete nuevo.

Lleva un cuaderno propio con los fragmentos que ya entiendes: cómo insertar una figura, cómo citar, cómo escribir una magnitud. Será tu referencia más útil, porque está adaptado a tu libro. Cuando busques ayuda, prefiere la documentación del paquete a un fragmento sin fecha: se abre desde la distribución o desde el archivo oficial de paquetes y explica las opciones de la versión que tienes.

Si el proyecto tiene plazo, reserva el aprendizaje antes y no durante. Componer un capítulo de prueba con todos los elementos difíciles, como una tabla ancha, una ecuación larga y una figura grande, muestra en una semana los problemas que de otro modo aparecerían en el último mes.

Ese capítulo de prueba sirve además para hablar con quien vaya a imprimir o a publicar. Con páginas reales delante es más fácil preguntar por márgenes, tamaños y fuentes, y corregir el rumbo cuando todavía cuesta poco. Apunta las respuestas y su fecha en la bitácora, junto con lo que quede pendiente de confirmar.

## Ejemplo guiado

El material es ficticio y simplificado.

### El cuaderno que se descuadraba

Hermelinda tiene en su procesador este fragmento:

```text
Ecuación 1: h = 1/2 g t2
Como vimos en la ecuación 1 (pág. 3), ...
Figura 1. Montaje
```

Al insertar una ecuación anterior, el texto sigue diciendo «ecuación 1» y el exponente está escrito como un dos normal. Lo pasa a LaTeX:

```latex
\chapter{Caída}
\label{sec:caida}

Si despreciamos la resistencia del aire, la altura recorrida
desde el reposo es
\begin{equation}
  h = \frac{1}{2} g t^{2}
  \label{eq:caida}
\end{equation}

Con la ecuación~\eqref{eq:caida} (página~\pageref{eq:caida})
puedes estimar la altura de un balcón, como propone
\cite{iturbe2011}.
```

Compila una vez y ve interrogaciones donde esperaba números. No se alarma: compila de nuevo, ejecuta el programa de bibliografía y vuelve a compilar. Aparecen «1.1», la página y la cita.

Luego inserta antes una ecuación de velocidad media. Compila. La antigua pasa a ser «1.2» y la frase se actualiza sola.

### Un error y su diagnóstico

Al añadir un ejercicio, el registro muestra un error que menciona un signo de dólar ausente, en la línea de esta frase: «usa la variable t_caida». El guion bajo solo tiene sentido en modo matemático. Puede escribirlo literalmente con la barra invertida delante, o escribir la variable como fórmula con un subíndice. Elige la fórmula, porque es una variable. Anota en su lista personal: «guion bajo en texto: escapar o entrar en modo matemático».

Antes de repartir el PDF, abre las páginas, sigue dos enlaces del índice, busca signos de interrogación y revisa el registro en busca de cajas llenas. Encuentra una fórmula larga que sobresale y la parte en dos líneas alineadas. Prueba también a copiar una frase del PDF y pegarla en un editor, para ver si las tildes y las ligaduras se recuperan bien.

### Antes y después de la red de referencias

Haz la cuenta del cambio. Antes, Hermelinda debía releer el cuaderno entero cada vez que insertaba un elemento, buscando números que ya no correspondían; y como la revisión era aburrida, a veces la saltaba. Después, la numeración es una consecuencia de la estructura y la revisión se concentra en lo que el sistema no puede saber: si la frase remite a la ecuación correcta. Una etiqueta equivocada compila sin queja y manda al alumno a otro sitio. La automatización quita los errores de conteo, no los de intención.

También cambió el reparto de dificultades. Lo que antes era sencillo, como mover un dibujo un poco a la izquierda, ahora exige aprender algo. Hermelinda decide no pelear con la posición de las figuras hasta la última semana y anotar en la bitácora cualquier ajuste manual, para poder deshacerlo si el texto vuelve a cambiar.

Su colega de departamento, también ficticia, no conoce el sistema y debe corregir los ejercicios. Acuerdan que ella anote sobre el PDF y que Hermelinda integre. Es más lento para una y posible para las dos, y queda escrito en la primera página de la bitácora.

## Práctica

**Materiales:** una distribución LaTeX instalada desde su fuente oficial o un editor en línea (anota cuál y la fecha), un editor de texto, una imagen propia y dos obras reales que puedas tener delante para sus datos bibliográficos.

**Tiempo orientativo:** tres a cuatro horas la primera vez.

1. **Documento mínimo (30 minutos).** Compila el ejemplo de este apartado sin cambios. Si no compila, resuelve eso antes de seguir.
2. **Estructura (30 minutos).** Añade dos capítulos o secciones, una lista y un índice.
3. **Fórmulas (30 minutos).** Dos ecuaciones numeradas y una en línea.
4. **Referencias (30 minutos).** Una figura con pie y etiqueta; tres referencias cruzadas, una con página.
5. **Bibliografía (45 minutos).** Base con dos obras reales verificadas y dos citas.
6. **Romper a propósito (20 minutos).** Quita una llave y un cierre de entorno; lee los mensajes y anota qué decían.
7. **Revisión (20 minutos).** Busca avisos en el registro y prueba el PDF.

**Entregables:** «cuaderno.tex», «obras.bib», carpeta «imagenes», «cuaderno.pdf» y «bitacora.md» con motor, versión, orden de compilación y errores provocados con su solución.

## Ejercicios

**1. Identificar capas.** En tu preámbulo, di de cada línea si elige clase, añade un paquete o define algo tuyo. *Criterio de aceptación:* todas clasificadas y con su efecto en una frase. *Pista:* comenta una línea y mira qué cambia o qué falla.

**2. Mover sin romper.** Cambia el orden de dos secciones que se referencian. *Criterio:* tras compilar, todas las remisiones son correctas sin editar números. *Solución comentada:* si alguna no cambia, estaba escrita a mano.

**3. Etiqueta mal colocada.** Pon la etiqueta antes del pie y observa. *Criterio:* explicas qué número salió y por qué. *Pista:* el número de figura se genera con el pie.

**4. Signos especiales.** Escribe una frase con porcentaje, ampersand, almohadilla y guion bajo literales. *Criterio:* el PDF los muestra todos. *Solución:* precédelos de barra invertida.

**5. Orden propia.** Define una orden para términos nuevos y úsala tres veces; cambia su aspecto. *Criterio:* un solo cambio modifica los tres. *Pista:* nómbrala por lo que significa.

**6. Informe de decisión.** Recomienda o descarta LaTeX para un poemario y para un manual de estadística, considerando quién corregirá. *Criterio:* cada recomendación cita estructura, personas y formato de entrega. *Solución comentada:* el manual es buen candidato si el equipo lo maneja; el poemario rara vez lo necesita, salvo que el autor ya lo domine.

### Segundo caso: el solucionario filtrado

Antes de imprimir, Hermelinda hace una prueba que le sugiere su colega. Genera el cuaderno del alumnado y busca en el PDF tres respuestas que conoce de memoria. Encuentra una. La había escrito dentro del enunciado, entre paréntesis, «para acordarse», y no en el entorno de soluciones que se oculta.

El arreglo tiene dos partes. La primera es inmediata: sacar la respuesta del enunciado. La segunda evita la repetición: acuerda consigo misma que toda nota privada va como comentario o dentro del entorno previsto, nunca mezclada con el texto, y añade a su lista de revisión la búsqueda de respuestas en el PDF del alumno. También comprueba el índice, porque un título de ejercicio demasiado explícito puede delatar la solución.

El sistema hizo exactamente lo que le pidió. Ningún aviso del registro podía señalar el problema, porque no había nada mal formado. Las pruebas que importan a un lector las tienes que diseñar tú.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
|---|---|---|
| Referencias con interrogaciones | Falta recompilar o la etiqueta no existe | Compilar de nuevo y revisar el nombre |
| Texto que desaparece en una línea | Porcentaje sin escapar | Poner barra invertida delante |
| Error sobre signo matemático | Guion bajo o acento circunflejo en texto | Escapar o usar modo matemático |
| Número de figura equivocado | Etiqueta antes del pie | Colocarla después |
| Línea fuera del margen | No se encontró partición válida | Reescribir o indicar puntos de corte al final |
| Palabras mal partidas | Idioma no declarado | Configurar el español |
| Preámbulo inmanejable | Parches copiados sin entender | Volver a una plantilla sencilla y añadir de a uno |

El error más costoso es adoptar LaTeX con el plazo encima. La curva de aprendizaje es real y la primera semana es la peor. El segundo es copiar fragmentos de foros sin saber qué hacen: funcionan hasta que chocan entre sí. El tercero es confiar en una bibliografía no verificada porque «ha salido bien formateada».

## Autoevaluación

**1. ¿Qué diferencia hay entre TeX y LaTeX?**

<details><summary>Respuesta</summary>

TeX es el sistema de composición de base. LaTeX es un conjunto de órdenes de nivel más alto construido sobre él, orientado a la estructura del documento.

</details>

**2. ¿Por qué a veces hay que compilar varias veces?**

<details><summary>Respuesta</summary>

Porque los números de página y de elementos se registran en una pasada y se usan en la siguiente. La bibliografía añade un programa intermedio.

</details>

**3. ¿Qué error miras primero en el registro?**

<details><summary>Respuesta</summary>

El primero, porque los posteriores pueden ser consecuencia suya.

</details>

**4. ¿Qué ocurre con «100%» sin escapar?**

<details><summary>Respuesta</summary>

El signo inicia un comentario y se pierde desde ahí hasta el final de la línea, a veces sin ningún aviso.

</details>

**5. ¿Puede una figura aparecer lejos de donde la escribiste?**

<details><summary>Respuesta</summary>

Sí, si es flotante. El sistema la coloca según sus reglas; por eso se referencia por número.

</details>

**6. ¿El sistema verifica los datos bibliográficos?**

<details><summary>Respuesta</summary>

No. Formatea lo que le das. La verificación es del autor.

</details>

**7. ¿Que el PDF se vea bien garantiza que sea accesible?**

<details><summary>Respuesta</summary>

No. La estructura que necesitan las tecnologías de apoyo puede faltar. Hay que comprobarlo y, si hace falta, ofrecer otra versión.

</details>

**8. Una editorial maqueta en otra herramienta y tú escribes en LaTeX. ¿Qué haces?**

<details><summary>Respuesta</summary>

Preguntar qué formato aceptan antes de avanzar mucho, probar la conversión de un capítulo y acordar quién reconstruye fórmulas y referencias.

</details>

## Glosario

| Término | Inglés | Definición |
|---|---|---|
| Compilar | to compile | Convertir la fuente en el documento de salida |
| Motor | engine | Programa que compone las páginas |
| Preámbulo | preamble | Parte inicial donde se configura el documento |
| Clase | document class | Definición del diseño de un tipo de documento |
| Paquete | package | Módulo que añade o modifica funciones |
| Entorno | environment | Bloque delimitado por una orden de inicio y otra de fin |
| Referencia cruzada | cross-reference | Remisión a un elemento cuyo número se calcula |
| Flotante | float | Figura o tabla que el sistema puede desplazar |
| Base bibliográfica | bibliography database | Archivo con los datos de las obras citables |
| Registro | log file | Archivo que informa de lo ocurrido al compilar |

## Evidencia y criterio de aceptación

El artefacto es un documento breve compuesto en LaTeX con referencias cruzadas, bibliografía y PDF generado.

**Lista de verificación:**

- La fuente compila desde una carpeta limpia.
- Hay dos ecuaciones numeradas y referencias que se actualizan.
- Figura con pie y etiqueta.
- Dos obras verificadas y citadas.
- Sin referencias sin definir ni errores en el registro.
- Bitácora con motor, versión y orden de compilación.
- Nota sobre accesibilidad y sus comprobaciones.

| Nivel | Descripción |
|---|---|
| Insuficiente | No compila o los números están escritos a mano |
| Suficiente | PDF con referencias y bibliografía correctas |
| Sólido | Además, resuelve avisos, explica errores provocados y justifica la conveniencia del sistema |

## Límites

Esta clase es una introducción. No cubre el diseño de clases propias, los gráficos programados, los índices analíticos complejos ni las plantillas de revistas concretas. Los paquetes evolucionan y algunas opciones cambian entre versiones: consulta la documentación de la que tengas instalada.

Las editoriales y revistas fijan sus propias plantillas y requisitos, que cambian y no se consultaron para esta versión. Verifícalos y anota la fecha.

La calidad tipográfica no corrige un error de contenido. Una fórmula bellamente compuesta puede estar mal. Las figuras ajenas necesitan permiso según su licencia y la ley aplicable; esto no es asesoría legal. Si un asistente de IA escribe órdenes o entradas bibliográficas, compílalas en una copia, verifica cada referencia contra la obra y declara el uso. No subas a servicios en línea material de terceros o datos de alumnos sin autorización.

### Preguntas frecuentes

**¿Puedo escribir en Markdown y obtener la calidad de LaTeX?** En parte, convirtiendo con Pandoc. Las necesidades finas acaban exigiendo órdenes de LaTeX.

**¿Se puede convertir a EPUB?** Existen herramientas, con resultados variables según los paquetes usados. Prueba pronto si lo necesitas.

## Fuentes

- Donald E. Knuth, The TeXbook. Qué respalda: el origen y los principios de composición de TeX. (ficha confirmada: https://lccn.loc.gov/83000830; consultada el 2026-12-25; contenido no consultado).
- Leslie Lamport, LaTeX: A Document Preparation System. Qué respalda: la concepción de LaTeX como marcado por estructura. (ficha confirmada: https://lccn.loc.gov/93039691; consultada el 2026-12-25; contenido no consultado).
- LaTeX Project, documentación oficial y guías de usuario. Qué respalda: órdenes, clases estándar y trabajo sobre PDF etiquetado. (oficial; verificada: https://www.latex-project.org/help/documentation/; consultada el 2026-12-25).
- CTAN, documentación de los paquetes babel, amsmath, graphicx, hyperref y biblatex. Qué respalda: las funciones y opciones citadas. (oficial; verificada: https://ctan.org/pkg/babel , https://ctan.org/pkg/amsmath , https://ctan.org/pkg/graphicx , https://ctan.org/pkg/hyperref , https://ctan.org/pkg/biblatex; consultada el 2026-12-25).
- Frank Mittelbach y coautores, The LaTeX Companion. Qué respalda: el uso de paquetes y la resolución de problemas. (ficha confirmada: https://lccn.loc.gov/2022947208; consultada el 2026-12-25; contenido no consultado).
- W3C, Web Content Accessibility Guidelines. Qué respalda: los criterios de estructura y alternativas textuales. (oficial; verificada: https://www.w3.org/TR/WCAG22/; consultada el 2026-12-25).

## Conexiones y siguiente paso

Esta clase se conecta con la parte dedicada a publicación científica y editorial académica, donde las plantillas y la bibliografía son habituales, con la parte sobre edición educativa, técnica y especializada, y con «Markdown» y «Pandoc y conversión de formatos».

La siguiente clase es «Control de versiones con Git para textos». Tu proyecto LaTeX es un conjunto de archivos de texto que cambian muchas veces. Aprenderás a guardar cada estado con una explicación, a probar una reescritura sin miedo y a volver atrás. Lleva la carpeta de tu cuaderno.

---

<div align="center">

**[← Clase 24.08](../../24/08/README.md) · [📘 Bloque 24](../../../partes/24-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.10 →](../../24/10/README.md)**

[⏮ Bloque 23](../../../partes/23-autopublicacion-y-plataformas-online.md) · [Bloque 25 ⏭](../../../partes/25-tipografia-diseno-y-produccion-fisica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
