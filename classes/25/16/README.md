<div align="center">

# 📗 Clase 25.16 — Scribus y alternativas libres

**Bloque 25 · Software y producción editorial · clase 16 de 29**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 25.15](../../25/15/README.md) · [📘 Bloque 25](../../../partes/25-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 25.17 →](../../25/17/README.md)**

[⏮ Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [Bloque 26 ⏭](../../../partes/26-tipografia-diseno-y-produccion-fisica.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Jefe/a de proyectos editoriales](../../../roles/jefe-proyectos-editoriales.md) · [Diseñador/a editorial y maquetador/a](../../../roles/disenador-editorial-maquetador.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Director/a de audiolibro y productor/a de audio](../../../roles/director-produccion-audio.md)

## Antes de empezar

En las dos clases anteriores maquetaste con programas comerciales o con sus alternativas y aprendiste a trabajar con páginas maestras, estilos, marcos enlazados y comprobación previa. Ahora preguntas si se puede hacer ese trabajo con **software libre**, y qué se gana y se pierde al intentarlo. No necesitas haber usado Linux ni saber programar.

El caso conductor es ficticio. Ismael Cruz reúne treinta y dos poemas en un libro titulado «Orillas de un cuaderno». Quiere imprimir una tirada corta en una imprenta local, sin suscripciones y con la posibilidad de abrir sus archivos dentro de muchos años. Algunos poemas tienen versos largos, otros sangrados que forman escaleras, uno está en prosa y otro ocupa dos páginas. Su prioridad declarada es que **cada verso quede como lo escribió**.

Vas a producir un libro breve maquetado con una herramienta libre y un PDF verificado contra las especificaciones de imprenta, con un registro de la verificación. La herramienta principal de la clase es Scribus, un maquetador de código abierto; se mencionan otras vías libres para que elijas con criterio.

Las versiones de estos programas evolucionan, y la disponibilidad de funciones depende de la que instales. Antes de decidir, descarga solo desde el sitio oficial del proyecto, lee la documentación de tu versión y anota cuál es.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar qué garantiza una licencia de código abierto y qué no garantiza.
2. Crear en un maquetador libre un documento con páginas maestras, estilos y marcos enlazados.
3. Componer poesía respetando saltos de verso, estrofas y sangrados.
4. Configurar la gestión de color en términos comprensibles y preguntar lo necesario a la imprenta.
5. Usar el verificador y exportar un PDF conforme a lo exigido.
6. Comprobar el resultado fuera del programa y contra una lista.
7. Elegir entre varias vías libres según el tipo de libro.

## Por qué importa

El software libre importa en edición por razones prácticas antes que ideológicas. No cobra una cuota por abrir tu propio trabajo, funciona en varios sistemas, sus formatos suelen estar documentados y puedes instalar la misma versión en otro equipo. Para una editorial pequeña, una escuela, un colectivo o un poeta con tirada de cien ejemplares, eso cambia lo que es viable.

También tiene costes que conviene nombrar. La interfaz puede no parecerse a la que conoces. La documentación puede ser desigual. El soporte depende de una comunidad y no de un servicio contratado. Algunas funciones que das por hechas en programas comerciales pueden faltar o comportarse de otra forma. La única manera honesta de saber si te sirve es probar con tu libro.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Licencia libre | Permite usar, estudiar, compartir y modificar | Reduce la dependencia de un proveedor |
| Marcos y maestras | Contenedores y plantillas de página | Control de la disposición de cada poema |
| Estilos | Aspecto definido por función | El verso se trata igual en todo el libro |
| Gestión de color | Perfiles que describen cómo se ve cada color | Evita sorpresas entre pantalla y papel |
| Verificador y PDF | Reglas antes de exportar | El archivo se ajusta a lo pedido |

## La idea, paso a paso

### Qué significa que un programa sea libre

Un programa de **código abierto** publica su código fuente bajo una licencia que concede permisos: usarlo, estudiarlo, modificarlo y redistribuirlo. Algunas licencias, como la GPL, exigen además que quien redistribuya una versión modificada lo haga bajo las mismas condiciones. Scribus, LibreOffice, GIMP, Inkscape y Calibre se distribuyen bajo licencias libres.

![Capas anidadas de libertad en un programa de código abierto: usar, estudiar, compartir y modificar, con la comunidad alrededor](../../../assets/diagramas/clases/25-16-3.svg)

Las capas muestran que la libertad no es solo precio. Puedes obtener el programa sin pagar, pero la garantía más importante para un proyecto editorial es que nadie puede retirarte el permiso de usar la copia que ya tienes. La figura omite que la libertad del programa no se extiende a tus materiales: las fuentes, las imágenes y las plantillas tienen sus propias licencias.

Lo que la licencia **no** garantiza: que el programa no tenga errores, que alguien los corrija cuando los necesitas, que abra archivos de otros programas ni que el proyecto siga activo para siempre. Que el código exista permite, en principio, que otros lo mantengan; no promete que lo hagan.

Que sea libre tampoco significa que tus archivos sean portables. Depende del formato. Scribus guarda en un formato propio basado en XML, documentado y legible como texto, lo que ayuda a recuperar contenido. Pero otro maquetador no lo abrirá con sus maestras y estilos. La portabilidad real sigue estando en el texto conservado aparte y en los PDF archivados.

### Scribus en pocas piezas

Scribus trabaja con la lógica de maquetación que ya conoces: un documento con páginas, **marcos** de texto e imagen, **páginas maestras** y **estilos** de párrafo y carácter. Tiene además un editor de texto propio, pensado para escribir y corregir el contenido de un marco sin mirar la página, y herramientas para líneas, formas y capas.

Dos particularidades sorprenden al principio. La primera: el texto se escribe o se importa **dentro** de un marco; no puedes empezar a teclear sobre la página en blanco. La segunda: la interacción entre aplicar formato directo y usar estilos requiere disciplina, porque el formato local permanece aunque cambies el estilo. Aplica estilos siempre y, si algo no responde, revisa el formato local.

El enlazado de marcos se hace con una herramienta específica que une un marco con el siguiente. Cuando el texto no cabe, el programa lo indica en el marco. Aprende a reconocer esa señal el primer día.

### Las especificaciones antes de la primera página

Ismael pregunta a su imprenta y anota: tamaño de 130 por 200 milímetros, interior a una tinta, sangre de tres milímetros aunque no haya elementos hasta el borde, PDF con fuentes incrustadas y preferencia por una variante de PDF/X. Todo esto es ficticio y sirve como ejemplo; tus valores salen de tu imprenta.

Con esos datos se crea el documento: página de 130 por 200, páginas enfrentadas, márgenes con el interior mayor y sangre de tres milímetros. Las unidades importan; verifica que el programa está en milímetros.

El margen interior de un libro de poemas merece atención especial, porque los versos largos se acercan al lomo en las páginas pares. Fija el margen pensando en el grosor y en la encuadernación, y comprueba con una maqueta plegada a mano que no se pierda texto.

### Componer poesía

La poesía es un buen examen para un maquetador porque la forma es significado. Un verso que se parte porque no cabe deja de ser el verso que el autor escribió; un sangrado que se mueve altera el ritmo.

Distingue tres clases de salto. El **salto de línea** dentro de una estrofa es un verso nuevo. El **salto de párrafo** puede representar la separación entre estrofas. Y el **salto automático** es el que hace el programa cuando una línea no cabe: ese no existe en el original y no debe confundirse con un verso.

Una estrategia frecuente es definir cada estrofa como un párrafo y cada verso como una línea dentro de él, con salto de línea, para que la estrofa se mantenga unida al pasar de página. Otra es un párrafo por verso con espacio especial antes del primero de cada estrofa. Elige una, úsala en todo el libro y documenta la decisión.

Para los versos demasiado largos hay salidas, en orden de preferencia. Primero, revisar el tamaño de página, margen o cuerpo si el caso es común en el libro. Segundo, **partir el verso con sangría colgante**, es decir, continuar en la línea siguiente con un sangrado claramente mayor que el de los versos normales, para que se vea que es continuación. Tercero, reducir el cuerpo de un poema concreto, lo que se nota y conviene evitar. Lo que no se hace es comprimir la letra horizontalmente.

Fragmento de muestra escrito para este ejemplo, tal como llegó:

> la tarde no termina de irse
> se queda en el borde de la mesa como quien espera que alguien le pida quedarse y nadie se lo pide
> yo recojo los vasos

El segundo verso no cabe en el ancho de la caja. Compuesto con continuación sangrada:

> &emsp;la tarde no termina de irse
>
> &emsp;se queda en el borde de la mesa como quien espera
>
> &emsp;&emsp;&emsp;&emsp;que alguien le pida quedarse y nadie se lo pide
>
> &emsp;yo recojo los vasos

El sangrado grande dice al lector «esto sigue». El punto de corte se elige donde la frase respira y se consulta con el autor, porque también es una decisión de sentido.

Para las escaleras de sangrados usa **estilos** con distintos sangrados (verso, verso con primer escalón, segundo escalón) o tabuladores definidos en el estilo. Nunca espacios repetidos: su anchura cambia con la letra y con la justificación. Y los poemas se alinean a la izquierda, no justificados.

Decide también si cada poema empieza en página nueva y en qué lado. Empezar siempre en la derecha crea muchas páginas en blanco. Permitir que un poema largo ocupe páginas enfrentadas es mejor para la lectura que partirlo con el paso de la hoja.

### La página del poema

Componer un poema no es solo colocar versos. Importa dónde queda el conjunto en la página y cuánto aire lo rodea. Un poema de cuatro líneas y otro de cuarenta no pueden tratarse igual sin pensar.

La primera decisión es la **altura de arranque**. Si todos los poemas empiezan a la misma altura, con el título en el mismo lugar, el libro tiene un orden visible y el ojo sabe dónde mirar. Si cada poema se centra verticalmente según su longitud, los comienzos saltan de una página a otra. Ambas soluciones existen; la primera es más fácil de mantener y de revisar.

La segunda es la **posición horizontal**. Un poema de versos cortos pegado al margen izquierdo de una página ancha puede parecer desplazado. Algunos diseñadores centran el bloque entero según el verso más largo, manteniendo la alineación a la izquierda de todos los versos. Centrar **cada verso** por separado es otra cosa: cambia la forma del poema y solo se hace si el autor lo escribió así.

La tercera es la **interlínea**. La poesía admite, y a menudo agradece, una interlínea algo más abierta que la prosa. El espacio entre estrofas debe distinguirse claramente del que hay entre versos; si la diferencia es mínima, el lector no sabe si hubo estrofa. Un caso delicado es la estrofa que termina justo al pie de la página: en la siguiente no se ve ningún blanco y el lector cree que continúa. Vigílalo y, si ocurre, ajusta qué versos pasan de página con las opciones de separación, sin añadir texto ni quitarlo.

### Preliminares, índice y colofón

Un poemario suele llevar portadilla, portada, página de derechos, quizá una dedicatoria o un epígrafe, un índice y, al final, a veces un colofón que cuenta cuándo y dónde se imprimió. El índice puede listar títulos; si hay poemas sin título, se acostumbra usar el primer verso, y conviene distinguirlo tipográficamente para que no parezca un título.

El índice se genera a partir de los estilos de título si la herramienta lo permite en tu versión; si lo haces a mano, escríbelo al final, cuando las páginas ya no se muevan, y compruébalo entrada por entrada. Un índice que apunta a páginas equivocadas es de los errores que más se notan.

La página de derechos debe decir solo cosas ciertas. No inventes un identificador ni un depósito que no existe. Qué datos son obligatorios depende de la ley aplicable y del canal de distribución, y esto no es asesoría legal.

### La cubierta y el lomo

La cubierta suele ser un documento aparte, porque es una sola superficie que incluye contracubierta, lomo y portada, con sangre alrededor. El **ancho del lomo** depende del número de páginas y del grosor del papel, y lo calcula o lo indica la imprenta. No lo estimes a ojo: un error de dos milímetros hace que el título del lomo aparezca torcido sobre la portada.

Con pocas páginas el lomo puede ser demasiado estrecho para llevar texto. Pregúntalo. Y no cierres la cubierta antes de cerrar el interior, porque cada página añadida cambia la medida.

### La letra

Elige una fuente con **licencia** que permita incrustarla en el PDF e imprimir. Las fuentes libres con licencia abierta facilitan las cosas, pero lee la licencia igualmente. Comprueba que la letra tenga cursiva verdadera, los signos del español, las comillas angulares y la raya.

No confundas cursiva verdadera con inclinación simulada. Algunos programas inclinan las letras cuando no existe la variante; en un maquetador normalmente tienes que elegir la variante de la familia. Si tu libro necesita cursiva y la fuente no la trae, elige otra fuente.

### Gestión de color sin misterio

Un color no se ve igual en todas partes. Tu pantalla produce luz; el papel la refleja. La **gestión de color** usa **perfiles**, que describen cómo cada dispositivo reproduce los colores, para que las conversiones sean previsibles.

Para un interior en una sola tinta, la preocupación principal es simple: que todo lo que deba ser negro salga en la tinta negra y que las imágenes en grises no contengan color oculto. Para la cubierta a color, pregunta a la imprenta qué perfil usar y si convierte ella. Configura el programa con ese perfil antes de elegir colores y no al final. Los colores de un proyecto se definen en una lista, con nombre, y se aplican desde ella, lo que permite corregirlos en un solo lugar.

La pantalla de tu portátil sin calibrar no es una referencia fiable para juzgar color. Si el color importa, pide una prueba.

### El verificador y la exportación

Scribus incluye un verificador que revisa el documento antes de exportar y avisa de problemas como texto que no cabe, imágenes de baja resolución, objetos fuera de página o características incompatibles con el perfil de salida elegido. Lee cada aviso, resuelve y vuelve a ejecutar.

Al exportar a PDF, elige la variante que te piden, activa la sangre, configura la incrustación de fuentes y revisa la compresión de imágenes. Las variantes disponibles dependen de la versión; si la imprenta exige una que la tuya no genera, pregunta si aceptan otra o busca otro camino, sin declarar conformidad que no puedas demostrar.

![Secuencia de seis pasos para producir un libro de poemas en software libre y comprobar el PDF contra las especificaciones de imprenta](../../../assets/diagramas/clases/25-16-2.svg)

El recorrido sitúa la revisión de versos antes del verificador, porque ningún verificador sabe cómo escribió el poeta. El último paso es la prueba fuera del programa. La figura no muestra el retorno: cada hallazgo en el cotejo obliga a volver a un paso anterior y exportar otra vez.

### Si el libro tiene imágenes

Muchos poemarios incluyen dibujos o fotografías. En Scribus las imágenes van en marcos de imagen que apuntan a un archivo externo. Trata esos archivos como parte del proyecto: una carpeta propia, nombres que no cambien y una copia intacta de cada original. Si mueves la carpeta, el documento puede abrirse con huecos donde había dibujos.

Dentro del marco puedes escalar y desplazar la imagen. Escalar no crea detalle: al ampliar, los mismos píxeles cubren más papel. Revisa la resolución que resulta al tamaño colocado, que el verificador suele señalar cuando queda por debajo del umbral configurado. Ajusta ese umbral a lo que pida tu imprenta.

Para un interior en una tinta, convierte las imágenes a grises en un programa de imagen antes de colocarlas y decide tú el contraste. Si dejas que la conversión ocurra en la imprenta, un dibujo a lápiz de trazo suave puede salir casi invisible o con el fondo gris. La prueba impresa es la única forma de saber cómo quedará el blanco del papel alrededor del trazo.

Cuida también la relación con el texto. Un dibujo que acompaña a un poema no debe competir con él ni obligar a partirlo. Si el autor lo pensó como pareja de páginas enfrentadas, anota esa condición en la lista de cotejo, porque cualquier página insertada antes la deshará.

### Comprobar fuera del programa

Abre el PDF en otro visor y recorre la lista de especificaciones: tamaño de la página incluida la sangre, número de páginas, fuentes incrustadas, color, resolución de las imágenes. Luego coteja **verso a verso** contra el original. La forma más segura es que otra persona lea en voz alta el original mientras tú sigues el PDF, marcando saltos y sangrados.

Si tienes un validador de PDF/X, úsalo, sabiendo que comprueba la norma y no tu contenido. Imprime una prueba a tamaño real y ábrela como un libro.

### Las pruebas con el autor

En poesía el autor tiene la última palabra sobre la forma, así que las pruebas deben diseñarse para que pueda ejercerla. Envíale un PDF con las páginas enfrentadas, porque así verá el libro como lo verá un lector. Pídele que marque sobre el PDF y no que reescriba en su documento antiguo, que ya no es la fuente del libro.

Explícale dos cosas antes de que mire. La primera: dónde partiste versos y por qué, señalando cada caso en una lista. Puede preferir otro punto de corte, acortar el verso o pedir un formato de página distinto. La segunda: qué no puede cambiar sin coste, como el tamaño del libro una vez encargada la cubierta.

Fija una fecha y un número de rondas. Los poemas invitan a seguir corrigiendo, y cada cambio obliga a cotejar de nuevo. Cuando el autor apruebe, pide una aprobación escrita que mencione el nombre del archivo exacto, con su fecha. Si después aparece otra corrección, se abre una versión nueva; nunca se sobrescribe el archivo aprobado.

Al final, archiva junto al proyecto el original recibido, el PDF aprobado, el enviado a imprenta y el registro de verificación. Si dentro de cinco años se quiere reimprimir, el PDF permitirá hacerlo aunque el programa haya cambiado, y el texto conservado aparte permitirá recomponerlo si hace falta.

### Otras vías libres

No todo libro pide un maquetador. **LibreOffice Writer** produce buenos PDF de texto corrido con estilos, y puede bastar para una novela o un informe. Es más cómodo para escribir y revisar, con control de cambios. Para poesía con estilos cuidados también es posible, sobre todo si no hay sangre ni maquetas complejas.

**LaTeX** y sus derivados componen a partir de texto marcado. Tienen paquetes para poesía, excelente control tipográfico y son muy reproducibles, a cambio de una sintaxis que aprender y mensajes de error poco amables. Existen además sistemas más recientes de composición por marcas, como Typst, cuyas capacidades conviene verificar para tu caso.

![Comparación de tres rutas de código abierto para producir un libro: maquetador de páginas, procesador de textos y composición por marcas](../../../assets/diagramas/clases/25-16-1.svg)

La comparación ordena las vías por la forma de trabajar y no por calidad. La pregunta útil es cuál de las tres maneras de pensar encaja con tu libro y con quien lo va a mantener. Un poemario con disposiciones visuales pide ver la página; un tratado con cientos de referencias pide marcas. El esquema deja fuera combinaciones, como escribir en un procesador y maquetar después.

### El ecosistema libre y sus piezas

Un libro rara vez se hace con un solo programa. La cadena libre típica es escribir en un procesador o en texto plano, preparar imágenes en GIMP, dibujar en Inkscape, maquetar en Scribus o LaTeX, y preparar el libro digital con Sigil o Pandoc. Los formatos abiertos ayudan a pasar entre ellos, pero cada traspaso es un lugar donde se pierde información. Anota los traspasos de tu cadena y comprueba cada uno una vez.

Instala versiones desde el sitio oficial o desde el repositorio de tu sistema, y anota la versión. Si el proyecto actualiza y cambia el formato de archivo, una versión antigua puede no abrir documentos nuevos. No actualices en mitad de un libro sin guardar una copia y probar.

### Qué hacer cuando algo no sale

El método de diagnóstico es el mismo que en cualquier programa: reduce el problema. Crea un documento de una página con el caso que falla. Comprueba si es el estilo, el formato local, la fuente o la exportación, cambiando una cosa cada vez. Busca en la documentación y en los foros oficiales con la versión y el síntoma exacto. Si hallas un fallo del programa, el proyecto tiene un sistema de reporte; un caso pequeño y reproducible es la forma de ayudar.

## Ejemplo guiado

El caso es inventado.

**Paso 1. Especificaciones.** Ismael anota en `especificaciones.md` las respuestas de su imprenta ficticia y la fecha.

**Paso 2. Documento y maestra.** Crea 130 por 200 con páginas enfrentadas. La maestra lleva el folio al pie, centrado hacia el exterior, y ninguna cabecera.

**Paso 3. Estilos.** Título de poema, verso, verso continuado, escalón uno, escalón dos, prosa poética, dedicatoria.

**Paso 4. Antes y después de la prosa.** El poema en prosa llegó así, con saltos de línea forzados a mitad de frase porque se copió desde un correo:

> La casa tenía un reloj que no
> marcaba las horas sino los nombres de quienes
> salían por la puerta.

El programa habría respetado esos saltos. Ismael los elimina, deja un párrafo continuo y le asigna el estilo de prosa:

> La casa tenía un reloj que no marcaba las horas sino los nombres de quienes salían por la puerta.

**Paso 5. Verso largo.** Aplica continuación sangrada y confirma el punto de corte.

**Paso 6. Poema doble.** El poema de dos páginas empezaba en página impar y obligaba a pasar la hoja. Lo mueve para que ocupe páginas enfrentadas y coloca antes un poema corto.

**Paso 7. Verificador.** Avisa de un marco con texto que no cabe: el último verso de un poema había quedado oculto. Lo resuelve ampliando el marco y añade a su lista de cotejo «último verso de cada poema».

**Paso 8. Exportación y cotejo.** Exporta, abre el PDF, lee con una amiga en voz alta. Encuentran que un escalón se perdió porque tenía formato local. Corrige, reexporta y registra.

**Resultado.** El registro dice: variante exportada, versión del programa, tres avisos resueltos, un error hallado en cotejo y una duda pendiente para la imprenta sobre el perfil de la cubierta.

## Práctica

**Materiales.** Ocho a doce poemas propios o de dominio público cuyo texto conozcas, Scribus instalado desde su sitio oficial (u otra herramienta libre), una fuente con licencia que permita incrustar, un visor de PDF e impresora si la tienes.

**Tiempo estimado.** Unas cuatro horas.

1. **Instalación y condiciones (30 minutos).** Anota versión, origen de la descarga y licencia en `herramienta.md`.
2. **Especificaciones (20 minutos).** Escribe `especificaciones.md`.
3. **Documento y maestra (30 minutos).**
4. **Estilos (30 minutos).** Al menos cinco.
5. **Composición (60 minutos).** Coloca los poemas, incluidos un verso que no quepa y una escalera.
6. **Verificador y exportación (30 minutos).** Genera `orillas-prueba.pdf`.
7. **Cotejo y prueba impresa (30 minutos).** Registra en `verificacion.md` cada punto de la lista con «cumple», «no cumple» o «no verificado».

**Entregables.** `herramienta.md`, `especificaciones.md`, el archivo de maqueta, el PDF y `verificacion.md`.

## Ejercicios

**1. Tres saltos.** En un poema con estrofas y un verso largo, marca cuáles saltos son de verso, de estrofa y automáticos.

*Criterio de aceptación:* ningún salto automático queda sin señal de continuación.

*Pista:* cambia el ancho del marco y observa qué líneas se mueven.

**2. Escalera sin espacios.** Reproduce tres niveles de sangrado con estilos.

*Criterio de aceptación:* al cambiar la fuente, la escalera conserva su proporción.

*Solución comentada:* un estilo por nivel con sangría izquierda creciente; si usas espacios, la distancia cambia con cada letra.

**3. Formato local.** Aplica a mano una cursiva y un tamaño distinto a un verso, y luego modifica el estilo.

*Criterio de aceptación:* explicas qué cambió y qué no.

**4. Especificaciones ausentes.** Redacta las preguntas que harías a una imprenta que solo te dijo «manda un PDF».

*Criterio de aceptación:* cubren tamaño, sangre, color, fuentes, variante de PDF y encuadernación.

*Pista:* incluye qué ocurre si la imprenta convierte colores por su cuenta.

**5. Elegir vía.** Para un recetario con fotos, una tesis con fórmulas y un poemario visual, elige herramienta libre y justifica.

*Criterio de aceptación:* cada elección menciona un riesgo.

*Solución comentada:* el recetario puede ir a un maquetador; la tesis, a marcas; el poemario visual, a un maquetador. La justificación importa más que la coincidencia.

**6. Recuperación.** Abre el archivo de Scribus con un editor de texto y localiza el contenido de un poema.

*Criterio de aceptación:* explicas qué recuperarías y qué se perdería, sin modificar el archivo original.

**7. Página enfrentada.** Toma tres poemas de distinta longitud y ordénalos para que ninguno largo obligue a pasar la hoja sin necesidad.

*Criterio de aceptación:* presentas el orden anterior y el nuevo, confirmas que el autor podría aceptarlo sin romper una secuencia de sentido y explicas qué páginas en blanco aparecen.

*Pista:* dibuja las dobles páginas como casillas numeradas; las pares quedan a la izquierda.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Verso partido sin señal | Caja estrecha o cuerpo grande | Sangría de continuación o revisar formato |
| Estrofa separada entre páginas | Cada verso es un párrafo sin regla de unión | Agrupar la estrofa o usar opciones de separación |
| Sangrados que bailan | Espacios repetidos | Estilos o tabuladores |
| Cambios de estilo sin efecto | Formato local | Quitar formato directo y reaplicar |
| Falta un verso en el PDF | Texto que no cabe | Verificador y cotejo del final de cada poema |
| Color distinto del esperado | Sin perfil o conversión no acordada | Preguntar a la imprenta y pedir prueba |
| No abre un archivo nuevo | Versión antigua del programa | Anotar versiones y probar antes de actualizar |

El peor es el verso desaparecido: el PDF se ve ordenado y le falta una línea. El verificador suele avisar, pero solo si lo ejecutas y lees el aviso. El cotejo del primer y último verso de cada poema es un control mínimo que no cuesta casi nada.

El segundo es afirmar que un archivo cumple una norma porque se eligió su nombre en un menú. La elección es una intención; la conformidad se comprueba.

## Autoevaluación

**1. ¿Qué garantiza una licencia libre y qué no?**

<details><summary>Respuesta</summary>

Garantiza permisos de uso, estudio, modificación y redistribución según sus términos. No garantiza ausencia de errores, soporte, compatibilidad ni continuidad del proyecto.

</details>

**2. ¿Por qué un salto automático no es un verso?**

<details><summary>Respuesta</summary>

Porque lo produce la falta de espacio y no el autor. Si no se señala, el lector cree que hay dos versos.

</details>

**3. ¿Por qué no usar espacios para sangrar?**

<details><summary>Respuesta</summary>

Su anchura depende de la fuente y de la justificación; cambia al modificar el diseño y no queda declarada como intención.

</details>

**4. ¿Qué comprueba el verificador y qué no?**

<details><summary>Respuesta</summary>

Reglas técnicas como texto que no cabe o resolución. No comprueba que el texto sea el correcto ni que la disposición respete la intención del autor.

</details>

**5. ¿Cuándo elegirías un procesador libre en vez de un maquetador?**

<details><summary>Respuesta</summary>

Con texto corrido, pocas necesidades de disposición especial y revisión con control de cambios.

</details>

**6. ¿Qué hace que un PDF sea «verificado»?**

<details><summary>Respuesta</summary>

Haberse contrastado fuera del programa con las especificaciones y el original, con registro de lo cumplido y lo no verificado.

</details>

**7. ¿Qué portabilidad tiene un documento de Scribus?**

<details><summary>Respuesta</summary>

Su formato es legible como XML, lo que ayuda a recuperar texto, pero no garantiza que otro programa conserve el diseño.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| código abierto | open source | Software cuyo código se publica con licencia que permite usarlo y modificarlo |
| GPL | GNU General Public License | Licencia libre que exige mantener las libertades al redistribuir |
| sangría colgante | hanging indent | La primera línea empieza antes que las siguientes |
| verso | line of verse | Unidad de línea de un poema |
| estrofa | stanza | Grupo de versos separado de otros |
| perfil de color | color profile | Descripción de cómo un dispositivo reproduce color |
| verificador | preflight verifier | Herramienta que revisa el documento antes de exportar |
| incrustación de fuentes | font embedding | Inclusión de la fuente dentro del PDF |

## Evidencia y criterio de aceptación

El artefacto es un libro breve maquetado con herramienta libre y su PDF verificado contra especificaciones.

Lista de verificación:

- Versión, origen y licencia de la herramienta anotados.
- Especificaciones con fuente y fecha.
- Estilos para cada clase de verso, sin espacios para sangrar.
- Ningún salto automático sin señal.
- Verificador ejecutado y avisos resueltos o justificados.
- PDF abierto fuera, con tamaño y fuentes comprobados.
- Cotejo verso a verso registrado.

Rúbrica:

- **Insuficiente:** PDF sin cotejo o sin especificaciones.
- **Suficiente:** composición fiel, verificación registrada y sin errores de contenido.
- **Sólido:** además, decisiones de disposición justificadas, prueba impresa y plan para reabrir el proyecto en el futuro.

## Límites

No se enseñan menús concretos ni las funciones de una versión determinada. La disponibilidad de variantes de PDF, el manejo de notas al pie o la importación de formatos cambian según la versión, y debes comprobarlos. No se cubre encuadernación ni preparación profesional de color.

Las convenciones para versos partidos, inicio de poemas y posición del folio varían entre editoriales y tradiciones; decide con el autor y sé coherente.

Si usas IA para detectar saltos erróneos o diagnosticar un aviso, verifica contra el original y nunca permitas que «corrija» un poema. Declara el uso. No subas poemas inéditos sin consentimiento.

En accesibilidad, un poema impreso no ofrece texto adaptable: si publicas también en digital, revisa cómo se conservan los sangrados con letra grande. En derechos, los poemas de otros necesitan permiso salvo que estén en dominio público según la ley aplicable, y las fuentes tienen su licencia.

### Preguntas frecuentes

**¿Una imprenta acepta PDF hechos con software libre?** Muchas aceptan cualquier archivo que cumpla sus especificaciones. Pregunta antes y pide una prueba si tienes dudas.

**¿Puedo pedir ayuda a la comunidad enviando mi libro?** Envía solo un ejemplo reducido que reproduzca el problema, con texto inventado. No compartas poemas inéditos ni datos personales en un foro público, y menciona siempre la versión que usas para que las respuestas sirvan.

**¿Debo aprender LaTeX para un poemario?** Solo si ya te interesa o si necesitas reproducibilidad total. Con un maquetador o un procesador puedes hacerlo bien.

**¿Qué hago si el programa se cierra de forma inesperada?** Guarda a menudo con nombres por etapa, comprueba dónde deja sus copias de recuperación y reproduce el fallo en un documento pequeño antes de informar. Un proyecto con varias versiones fechadas convierte un cierre en una molestia de minutos.

**¿Puedo maquetar la cubierta en el mismo programa?** Sí, como documento aparte, con lomo calculado según las indicaciones de la imprenta.

## Fuentes

- Documentación oficial de Scribus y su wiki. Respalda funciones, verificador y exportación a PDF. (ficha confirmada: https://sourceforge.net/projects/scribus/; consultada el 2026-12-25; contenido no consultado; página oficial de descargas del proyecto; la web y la wiki de Scribus no permitieron la consulta automatizada).
- Free Software Foundation, GNU General Public License. Respalda los permisos y obligaciones de la licencia. (oficial; verificada: https://www.gnu.org/licenses/gpl-3.0.html; consultada el 2026-12-25).
- Open Source Initiative, The Open Source Definition. Respalda qué se entiende por código abierto. (oficial; verificada: https://opensource.org/osd; consultada el 2026-12-25).
- ISO 15930, PDF/X. Respalda los requisitos de PDF para intercambio gráfico. (oficial; ficha confirmada: https://committee.iso.org/standard/55843.html , https://committee.iso.org/committee/52214/x/catalogue/p/1/u/0/w/0/d/0; consultada el 2026-12-25; contenido no consultado; las fichas respaldan la atribución general).
- Documentación oficial de LibreOffice. Respalda las funciones de estilos y exportación de Writer. (ficha confirmada: https://books.libreoffice.org/en/; consultada el 2026-12-25; contenido no consultado; el listado confirma que existe la documentación).
- Robert Bringhurst, The Elements of Typographic Style. Respalda criterios de composición, también de verso. (ficha confirmada: https://lccn.loc.gov/2004053913; consultada el 2026-12-25; contenido no consultado).

## Conexiones y siguiente paso

Se apoya en Affinity Publisher y Adobe InDesign, de donde salen maestras, estilos y comprobación previa, y en LibreOffice y LaTeX como vías libres ya vistas. Se relaciona con Originales para imprenta: PDF/X y con Jerarquía tipográfica interior.

La siguiente, Photoshop, GIMP y tratamiento de imagen, entra en el material que tantas veces traba una verificación: las imágenes. Aprenderás por qué una foto que se ve bien en pantalla puede no servir para imprimir y cómo prepararla sin destruir el original.

---

<div align="center">

**[← Clase 25.15](../../25/15/README.md) · [📘 Bloque 25](../../../partes/25-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 25.17 →](../../25/17/README.md)**

[⏮ Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [Bloque 26 ⏭](../../../partes/26-tipografia-diseno-y-produccion-fisica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
