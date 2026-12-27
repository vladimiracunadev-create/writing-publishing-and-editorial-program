<div align="center">

# 📗 Clase 19.28 — Corrección de pruebas de imprenta

**Bloque 19 · Corrección y edición profesional · clase 28 de 36**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 19.27](../../19/27/README.md) · [📘 Bloque 19](../../../partes/19-correccion-y-edicion-profesional.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 19.29 →](../../19/29/README.md)**

[⏮ Bloque 18](../../../partes/18-oratoria-y-entrevista.md) · [Bloque 20 ⏭](../../../partes/20-construccion-integral-de-un-libro.md)

</div>

---

**Roles que más usan esta parte:** [Editor/a de adquisiciones](../../../roles/editor-adquisiciones.md) · [Editor/a de desarrollo](../../../roles/editor-desarrollo.md) · [Editor/a de línea y corrector/a de estilo](../../../roles/editor-linea-correccion-estilo.md) · [Corrector/a ortotipográfico y de pruebas](../../../roles/corrector-ortotipografico.md) · [Lector/a editorial y dictaminador/a](../../../roles/lector-editorial-dictaminador.md) · [Editor/a de revista y publicaciones seriadas](../../../roles/editor-revista.md)

## Antes de empezar

De clases anteriores traes tres cosas. La primera es la corrección de pruebas: ya sabes leer un texto maquetado buscando erratas, líneas viudas o huérfanas, cortes de palabra desafortunados y errores que entran al componer. La segunda es el cotejo: sabes comparar dos versiones y señalar las diferencias. La tercera es el vocabulario de las marcas de corrección y el control de versiones de un archivo. Aquí esas habilidades se aplican a un momento concreto y delicado: el último antes de que el libro se imprima.

El caso que nos acompañará es inventado. Una pequeña editorial prepara *Cuadernos de la ribera*, un libro de crónicas de 160 páginas con un pliego central de fotografías a color. Lucía Ferrer, correctora freelance, recibe de la coordinadora un PDF con el asunto «prueba final». Le piden que lo revise en dos días y diga si puede ir a imprenta. La maqueta ya pasó una ronda de correcciones con veintitrés cambios anotados.

Lo que Lucía tiene que responder no es «¿quedan erratas?», sino algo más amplio: «¿autorizo que esto se reproduzca cientos de veces tal como está?». Esa pregunta ordena toda la clase.

Vas a producir un archivo llamado `lista-prueba-imprenta.md`: una lista de comprobación aplicada a un pliego de ejemplo, con cada control, su resultado y la decisión tomada.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar qué es una prueba de imprenta, qué tipos hay y qué puede y no puede demostrar cada uno.
2. Verificar folios, cabeceras, orden de páginas e imposición de un pliego.
3. Comprobar, una por una, que las correcciones de la ronda anterior se aplicaron y que no introdujeron cambios no deseados.
4. Reconocer problemas de cortes, sangrado, márgenes, imágenes y color que conviene resolver antes de imprimir.
5. Clasificar cada hallazgo según su gravedad y su coste, y justificar si se corrige o se acepta.
6. Redactar un visto bueno o un rechazo que identifique sin ambigüedad el archivo y las condiciones.

## Por qué importa

Un error detectado en el documento de texto cuesta segundos. El mismo error detectado en la maqueta cuesta un ajuste y una comprobación. Detectado después de imprimir, cuesta una tirada con defecto, una fe de erratas, una reimpresión o la relación con el autor y los lectores. El dinero no es el único coste: un nombre mal escrito en la cubierta o una fotografía con el pie cambiado puede dañar a una persona concreta.

El visto bueno, además, reparte responsabilidades. Quien aprueba una prueba suele estar diciendo que lo que ve es lo que quiere. Las consecuencias exactas dependen del acuerdo con la imprenta y de la ley aplicable; esta clase no es asesoría legal. Pero la regla práctica es sencilla: no apruebes lo que no has mirado, y deja escrito qué miraste.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Versión de la prueba | Se identifica qué archivo se está revisando | Aprobar otra versión anula todo el trabajo |
| Folios y cabeceras | Se generan de forma automática en la maqueta | Un cambio de capítulo puede dejarlos desfasados |
| Imposición | Las páginas se colocan en pliegos que se doblan | Un orden erróneo estropea cuadernillos enteros |
| Color y cortes | La pantalla no reproduce el papel ni la guillotina | Aparecen bordes blancos, textos cortados o tonos apagados |
| Ronda anterior | Cada cambio pedido se comprueba | Los cambios no aplicados son frecuentes y evitables |
| Visto bueno | Autorización escrita y ligada a un archivo | Tiene consecuencias económicas |

## La idea, paso a paso

### Qué es una prueba de imprenta

Una **prueba** es una muestra de cómo quedará algo antes de producirlo en serie. En la producción de un libro hay varias, y el nombre que les da cada taller o editorial no siempre coincide. Por eso conviene preguntar qué se te está entregando y no fiarte de la etiqueta del correo.

Las más comunes son estas. Las **pruebas de maqueta**, en papel de oficina o en PDF, muestran composición y texto; sirven para corregir, pero no para juzgar color ni acabado. La **prueba final en PDF** es el archivo preparado para imprenta, a menudo ya con marcas de corte; muestra lo que se enviará. La **prueba de imposición**, que en muchos talleres llaman ferro, ozalid o ploter, muestra las páginas colocadas como irán en el pliego, para que se puedan doblar y comprobar el orden. La **prueba de color** es una salida calibrada que intenta anticipar el color sobre el papel elegido; de ella se ocupa con detalle la clase de pruebas de color y ploteado.

Cada una responde a preguntas distintas. Una prueba en pantalla no demuestra que el papel absorberá la tinta como esperas. Una prueba de color no demuestra que el texto esté bien. Un ferro no suele demostrar el color. El error más caro de quien empieza es creer que una sola prueba lo valida todo.

**Ejemplo.** Lucía recibe un PDF. Antes de abrirlo pregunta: «¿Es el archivo que se enviará a la imprenta o una exportación para leer? ¿Habrá ferro después? ¿El pliego de fotos tiene prueba de color aparte?». Le responden que es el archivo final exportado, que la imprenta mandará un ferro y que no hay prueba de color contratada. Con eso ya sabe qué puede aprobar hoy y qué no.

**Límite.** En tiradas digitales pequeñas, a veces la única prueba física es un ejemplar impreso de muestra. Es muy informativo, porque enseña papel, encuadernación y corte, pero llega más tarde y conviene haber revisado antes el PDF.

### Identificar la versión antes de mirar

Antes de leer una sola línea, anota qué estás revisando: nombre exacto del archivo, fecha, número de páginas, quién lo envió y sobre qué versión anterior se hizo. Parece burocracia hasta el día en que hay tres archivos llamados «final», «final2» y «final bueno».

La causa del problema es estructural. La maqueta vive en un programa, las correcciones llegan por correo y cada exportación produce un PDF nuevo. Si alguien corrige en una copia vieja, los cambios de la ronda anterior desaparecen sin que nadie los borre a propósito. No hay aviso. Solo la comparación lo revela.

Una práctica útil es apuntar el número de páginas y comparar tres puntos fijos: el arranque de cada capítulo, la última línea de algunas páginas y el índice. Si la versión anterior tenía 158 páginas y esta tiene 160, algo se movió. Quizá es correcto, por una portada de capítulo añadida; quizá no. Lo sabrás si preguntas.

**Decisión.** Si no puedes establecer qué versión es, no la revises todavía. Pide aclaración. Revisar el archivo equivocado es peor que no revisar, porque genera confianza falsa.

### Comprobar la ronda anterior

Este es el control que más rinde. Se toma la lista de correcciones pedidas y se comprueba cada una en la prueba, con un resultado anotado: aplicada, no aplicada, aplicada de forma distinta o aplicada con efectos secundarios.

El cuarto resultado merece atención. Añadir tres palabras a un párrafo puede alargarlo una línea; esa línea empuja la siguiente, y al final de la sección aparece una viuda o un título queda solo al pie de página. La corrección pedida está bien hecha y, sin embargo, ha creado un defecto nuevo. Por eso, además de verificar el punto exacto, mira el final de la página, la página siguiente y el final del capítulo.

**Ejemplo.** La corrección número 7 pedía cambiar «1956» por «1965» en la página 41. Lucía busca «1956» en todo el PDF, no solo en esa página: aparece también en un pie de foto. Anota la corrección como aplicada en la página 41 y abre una consulta sobre el pie. No lo cambia por su cuenta, porque el pie podría referirse a otro hecho.

**Contraejemplo.** Alguien revisa las veintitrés correcciones leyendo solo la frase afectada, marca todas como hechas y firma. La número 12 había eliminado una frase repetida; el maquetador eliminó las dos. La frase vecina estaba bien, así que nadie lo vio. Leer el párrafo completo, y no solo el punto de cambio, lo habría mostrado.

Si tienes los dos PDF, un comparador automático de documentos ayuda a localizar diferencias, incluidas las que nadie pidió. No sustituye la lectura: señala que algo cambió, no si el cambio es bueno. Lo verás con más detalle en la clase sobre corrección asistida por herramientas.

### Folios

El **folio** es el número de página impreso. En la tradición del libro en español y en otras lenguas de lectura de izquierda a derecha, las páginas impares quedan a la derecha y las pares a la izquierda. Comprueba que se cumple.

Controla cuatro cosas. La continuidad: no faltan ni se repiten números. La paridad: un capítulo que debía empezar en impar lo hace. Los folios ocultos: en portadillas, páginas de inicio de parte y páginas en blanco normalmente no se imprime número, aunque la página cuente. Y la coincidencia con el índice: cada entrada del índice debe llevar a la página donde de verdad empieza esa sección.

La causa habitual de los desajustes es que el índice se generó antes de la última modificación. Los programas de maquetación pueden actualizarlo, pero no lo hacen solos si alguien lo escribió a mano o no volvió a generarlo.

**Límite.** Las convenciones sobre dónde va el folio, si las preliminares usan números romanos o si se numeran desde la primera página, varían entre editoriales. Sigue el criterio de la colección y anótalo en la hoja de estilo.

### Cabeceras y pies

La **cabecera** o folio explicativo es el texto que se repite en la parte alta de las páginas: título del libro, del capítulo, nombre del autor. Como se genera de forma automática, tendemos a no mirarlo. Ese es precisamente el riesgo.

Revisa que la cabecera de cada capítulo corresponde a ese capítulo, que no hay cabecera en las páginas que arrancan capítulo, si ese es el criterio, y que los títulos largos no se han recortado de forma que cambien de sentido. Un título como «Lo que no se dijo en la ribera» abreviado mal a «Lo que no se dijo» puede ser aceptable; abreviado a «Lo que se dijo» es un desastre.

El método eficaz es una pasada dedicada, sin leer el cuerpo: recorres solo la parte superior de todas las páginas. Tu cerebro deja de seguir el relato y detecta las diferencias. Lo mismo vale para los folios.

### Imposición y orden del pliego

La **imposición** es la colocación de las páginas en la plancha o en la hoja de impresión de modo que, después de doblar, coser o pegar y cortar, queden en el orden correcto y con la orientación correcta. Un **pliego** es la hoja que, doblada, da varias páginas; en libros son comunes los de 16, aunque hay otros tamaños según la máquina y el formato.

En un cuadernillo de 16 páginas doblado sobre sí mismo, las páginas que quedan contiguas a través del pliegue del lomo suman 17: la 1 con la 16, la 2 con la 15, y así sucesivamente. No necesitas calcular la imposición: la hace la imprenta. Sí necesitas saber comprobarla en el ferro, doblando y pasando las páginas como un lector.

Comprueba el orden, que ninguna página esté boca abajo, que los pliegos se sucedan bien y que las páginas en blanco estén donde deben. Si la imprenta marca los pliegos con señales en el lomo para verificar el alzado, no las confundas con manchas.

La imposición tiene una consecuencia editorial directa: la extensión total suele ajustarse a múltiplos del pliego. Un libro de 155 páginas en pliegos de 16 acaba ocupando 160, con cinco páginas sobrantes que alguien debe decidir: blancas, publicidad de la colección, colofón. Si las blancas aparecen en mitad del libro o el colofón cae en un sitio extraño, es en la prueba donde se ve.

![Secuencia de cinco pasos desde la recepción de la prueba de imprenta hasta el visto bueno escrito y archivado](../../../assets/diagramas/clases/19-28-1.svg)

La figura ordena el trabajo en cinco pasos y deja claro que el visto bueno es el último, no el primero. La secuencia sirve porque cada paso depende del anterior: no tiene sentido comprobar folios en una versión equivocada. Deja de valer como guion rígido cuando la imprenta entrega varias pruebas sucesivas; entonces repites los pasos en cada una, pero limitando la revisión a lo que esa prueba puede demostrar.

### Márgenes, cortes y sangrado

El **corte** es el borde donde la guillotina recorta el papel. El **sangrado** es la porción de imagen o color que se extiende más allá de ese borde, para que una pequeña desviación de la cuchilla no deje una línea blanca. La medida que se pide la fija cada imprenta; un valor de unos 3 mm es frecuente, pero hay que verificar las especificaciones del taller.

Hay dos defectos opuestos. El primero: una fotografía que debe llegar al borde termina justo en el corte, sin sangrado; al cortar aparecen filos blancos. El segundo: un elemento importante, como un folio o el final de un pie de foto, queda demasiado cerca del borde o del lomo y se pierde. A la zona interior donde conviene mantener lo importante se le suele llamar margen de seguridad.

En el lomo hay un problema particular. Una imagen a doble página pierde parte de su centro en el pliegue, más cuanto más gruesa es la encuadernación y menos se abre el libro. Si en la mitad de una fotografía del pliego central hay un rostro, avisa: no es una errata, es una decisión de diseño que conviene revisar antes de imprimir.

**Ejemplo.** En la prueba de *Cuadernos de la ribera*, Lucía ve que la fotografía de la página 82 termina exactamente en la marca de corte por la derecha. No puede medirlo a ojo con seguridad, así que abre el PDF con las cajas de página visibles, o pide al maquetador que lo confirme. La respuesta correcta no es «seguro que no pasa nada», sino «confirmadme que hay sangrado».

### Color

El color es la parte donde más engaña la pantalla. Un monitor emite luz; el papel la refleja. Los colores de pantalla se describen en RGB y la impresión en cuatricromía los reproduce con cian, magenta, amarillo y negro, abreviado CMYK. No todos los colores de una gama caben en la otra, y el papel no estucado suele dar tonos más apagados.

Para quien corrige, el objetivo no es calibrar el color, sino detectar señales de problema. ¿Hay imágenes en RGB cuando las especificaciones piden CMYK? ¿El texto negro del cuerpo está compuesto solo con tinta negra, o con las cuatro tintas? Un texto pequeño hecho con las cuatro tintas puede verse borroso si hay un leve desajuste de registro. ¿Una imagen que debía ser en blanco y negro salió en color? ¿Algún fondo de color se ve distinto entre dos páginas enfrentadas?

Estas comprobaciones técnicas requieren herramientas de verificación de PDF, lo que se llama **preflight**, y normalmente corresponden al maquetador o a la imprenta. Tú puedes pedir el informe y comprobar que existe. No apruebes color desde una pantalla sin calibrar; si el color importa, debe haber prueba de color, y si no se ha presupuestado, dilo por escrito para que quien decide asuma el riesgo conscientemente.

### Texto: qué releer en la última ronda

No relees el libro entero en la prueba de imprenta salvo que se te haya pedido y pagado. Releerlo todo sin criterio agota y, paradójicamente, lleva a tocar cosas que ya estaban decididas. Cada cambio en este punto tiene riesgo de mover la maqueta.

Concentra el texto en las zonas vulnerables: lo que cambió desde la ronda anterior, las líneas y páginas que se desplazaron por esos cambios, la cubierta, la portada, la página de créditos, los títulos, el índice, los pies de foto y los nombres propios que aparecen en posiciones destacadas. Son los lugares donde un error se ve más y donde menos se suele mirar. Un título grande se lee como imagen, no como palabra, y por eso las erratas en títulos sobreviven a muchas rondas.

![Cuatro niveles de revisión anidados: archivo y versión, pliego e imposición, página y sus elementos, y detalle del texto](../../../assets/diagramas/clases/19-28-2.svg)

La figura muestra cuatro niveles, del más amplio al más fino. La idea es revisar de fuera hacia dentro: si el nivel exterior falla, porque el archivo es otro, lo interior no sirve. No significa que el texto importe menos; significa que en esta fase ya debería haber sido corregido, y lo que queda es vigilar lo que se movió.

### Decidir qué se corrige y qué se deja

Cada hallazgo pide una decisión con dos variables: cuánto daña y cuánto cuesta arreglarlo. Un apellido mal escrito en la portada daña mucho y cuesta poco. Una línea un poco abierta en la página 97 daña poco y puede costar recomponer un capítulo.

![Cuatro cuadrantes que cruzan gravedad del error y coste de corregirlo para decidir si se corrige, se consulta o se acepta](../../../assets/diagramas/clases/19-28-3.svg)

La matriz convierte una discusión de gustos en una conversación sobre consecuencias. En el cuadrante grave y caro no decides tú: informas a quien asume el coste, con el problema y las opciones. En el leve y caro, dejarlo es una decisión legítima si queda anotada para una reimpresión. La matriz pierde validez cuando el daño recae sobre una persona: una difamación, un dato personal expuesto o una atribución falsa se tratan como graves aunque parezcan un detalle, y se consultan siempre.

### El visto bueno

El **visto bueno** es la autorización para producir. Se llama también «dar el imprímase» o aprobación de prueba. Para que sirva debe ser inequívoco: quién aprueba, qué archivo, en qué fecha y con qué condiciones.

Evita las fórmulas «todo bien», «perfecto, adelante» o «creo que sí». No identifican nada. Una fórmula útil es: «Apruebo para impresión el archivo `ribera-interior-v5.pdf`, de 160 páginas, recibido el día indicado. Quedan fuera de esta aprobación el color del pliego de fotografías, sin prueba de color, y la cubierta, que se revisa aparte».

Si no puedes aprobar, el rechazo también se escribe con precisión: qué falla, en qué página y qué prueba nueva necesitas. Y si apruebas con cambios, cuidado: «apruebo una vez corregido» deja un archivo que nadie ha visto. Para cambios que no sean triviales, pide la nueva prueba.

No confundas tu informe con la aprobación. Muchas veces la persona que corrige recomienda y otra, la editora o quien encarga, firma. Aclara tu papel desde el principio y que el acuerdo de trabajo lo refleje, como viste al estudiar contratos y condiciones de trabajo freelance.

### Cómo se trabaja la pasada

La eficacia en esta fase viene de separar las pasadas. Una por versión y número de páginas. Una solo de correcciones anteriores. Una solo de folios y cabeceras. Una de páginas enfrentadas, con el PDF en vista de doble página, para ver equilibrio, huecos, viudas y color entre pares. Una de imágenes y pies. Una de preliminares, índice y finales.

Mezclar pasadas parece ahorrar tiempo y produce omisiones, porque la atención sigue al relato. Separarlas convierte cada una en una tarea corta, con un objeto claro, que puedes repetir y comprobar.

Cuando puedas, imprime las páginas críticas a tamaño real. En pantalla todo se amplía y se corrige la sensación de proporción: un folio demasiado cerca del corte o un pie de foto ilegible se notan en papel.

## Ejemplo guiado

El texto que sigue es ficticio, inventado para el ejercicio.

Lucía abre `ribera-interior-v5.pdf`. Lo primero que hace es escribir el encabezado de su informe: archivo, 160 páginas, recibido por la coordinadora, basado en `v4` más veintitrés correcciones.

**Paso 1. Ronda anterior.** Recorre la lista. Diecinueve aplicadas. Dos no aplicadas: la 9 («la río» por «el río») y la 18 (añadir la tilde en «Ríos» en un pie). Una aplicada de forma distinta: la 12, donde se eliminaron dos frases en lugar de una. Una con efecto secundario: la 4 alargó un párrafo y dejó una línea sola al inicio de la página 37.

**Paso 2. Folios y cabeceras.** Pasada por la parte alta. La cabecera del capítulo 5 aparece en las dos primeras páginas del capítulo 6. El índice sitúa el capítulo 7 en la página 112, pero empieza en la 114.

**Paso 3. Páginas enfrentadas.** En el pliego de fotografías, la imagen de las páginas 82 y 83 es a doble página; el rostro de una persona queda en el pliegue. Lo marca como consulta de diseño.

**Paso 4. Cortes y color.** La foto de la 82 parece terminar en el corte. El texto del cuerpo se ve correcto en pantalla, pero no tiene informe de preflight; lo pide.

**Paso 5. Preliminares y finales.** En la página de créditos, el año del copyright es el anterior. El colofón menciona una tipografía que se cambió entre `v3` y `v4`.

Su tabla de hallazgos, resumida, queda así.

| Página | Hallazgo | Gravedad | Coste | Decisión |
| --- | --- | --- | --- | --- |
| 14 | Corrección 9 no aplicada | Alta | Bajo | Corregir |
| 63 | Corrección 12 borró una frase de más | Alta | Bajo | Restituir y revisar |
| 37 | Línea sola tras corrección 4 | Baja | Medio | Ajustar si no arrastra |
| 90-92 | Cabecera equivocada | Alta | Bajo | Corregir |
| 5 | Índice desfasado | Alta | Bajo | Regenerar índice |
| 82-83 | Rostro en el pliegue | Media | Medio | Consultar |
| 4 | Año en créditos | Alta | Bajo | Confirmar y corregir |
| 160 | Colofón con tipografía antigua | Media | Bajo | Corregir |

Antes de enviarlo, Lucía revisa el tono. No escribe «el maquetador se equivocó», sino «la corrección 12 eliminó también la frase que comienza por “Los vecinos”». Describe lo observable y propone el paso siguiente.

Su respuesta final es: «No apruebo todavía `v5`. Necesito una `v6` con los cambios marcados en la tabla. Reviso solo las páginas tocadas y las siguientes. El color del pliego queda sin aprobar porque no hay prueba de color; si se decide imprimir sin ella, conviene que conste».

**Antes y después.** Antes, el correo era «prueba final, revisar erratas». Después, es un informe con identificación, hallazgos, decisiones pendientes, un rechazo acotado y la próxima prueba definida. La diferencia no está en encontrar más cosas, sino en que cualquiera puede continuar.

Cuando llega `v6`, Lucía no vuelve a empezar. Compara los dos PDF, comprueba las ocho filas y revisa las páginas que se desplazaron. Encuentra que la restitución de la frase en la 63 movió la última línea a la 64, sin daño. Aprueba con la fórmula completa y deja constancia del color.

## Práctica

**Materiales.** Un PDF de al menos 16 páginas que hayas maquetado tú o un documento propio exportado, con al menos una imagen y un índice; si no tienes, crea uno en tu procesador de textos con título, tres apartados, cabeceras y folios. Una impresora es útil pero no imprescindible. Un archivo de texto para el informe.

**Tiempo.** Unas dos horas.

**Paso 1 (15 minutos).** Prepara la «ronda anterior»: escribe en `ronda-anterior.md` diez correcciones sobre tu documento. Pide a otra persona que las aplique y que, sin decirte cuáles, introduzca dos fallos: una corrección omitida y un efecto secundario. Si trabajas solo, hazlo tú y deja pasar un día.

**Paso 2 (10 minutos).** Identifica la versión: nombre, fecha, páginas y diferencias esperadas. Escríbelo como encabezado.

**Paso 3 (30 minutos).** Verifica las diez correcciones una a una y anota el resultado con las cuatro categorías.

**Paso 4 (30 minutos).** Haz pasadas separadas de folios, cabeceras e índice; de páginas enfrentadas; de imágenes y márgenes.

**Paso 5 (20 minutos).** Simula la imposición. Toma una hoja grande o cuatro hojas pequeñas, dóblalas para formar un cuadernillo de 16 páginas, numera cada cara y comprueba que las parejas sobre el lomo suman 17. Despliega la hoja y mira dónde quedó cada número.

**Paso 6 (15 minutos).** Clasifica los hallazgos con la matriz y redacta tu aprobación o tu rechazo.

**Entregables.** `ronda-anterior.md`, `lista-prueba-imprenta.md` con todos los controles y resultados, y `vistobueno.txt` con la fórmula final.

Tu lista debería contener, como mínimo, estos controles en forma de pregunta: ¿es el archivo final?, ¿coinciden las páginas?, ¿están todas las correcciones?, ¿hay efectos secundarios?, ¿folios continuos y con paridad correcta?, ¿cabeceras correctas?, ¿índice actualizado?, ¿sangrado y margen de seguridad?, ¿imágenes y pies?, ¿créditos y colofón?, ¿qué queda sin aprobar? Cada pregunta lleva respuesta «sí», «no» o «no comprobable con esta prueba».

Esa tercera respuesta es importante. Una lista que solo admite sí o no obliga a mentir cuando no puedes saberlo.

## Ejercicios

**1. ¿Qué demuestra?** Para cada muestra (PDF en pantalla, ferro, prueba de color, ejemplar impreso de muestra) escribe dos cosas que demuestra y una que no.
*Criterio de aceptación:* las cuatro muestras tienen respuestas distintas y al menos una limitación es sobre color o sobre papel.
*Pista:* pregúntate qué se conserva del libro real en cada muestra: texto, orden, color, materia.

**2. Cuatro resultados.** Inventa un párrafo, una corrección pedida y cuatro versiones de salida: aplicada, no aplicada, aplicada de otra forma y aplicada con efecto secundario.
*Criterio de aceptación:* el efecto secundario es visible en la composición, no en el texto.
*Pista:* acorta o alarga una línea y mira qué pasa al final de la página.

**3. Pliego doblado.** Con un cuadernillo de 8 páginas, numera las caras y escribe qué parejas quedan a cada lado del pliegue.
*Criterio de aceptación:* las parejas suman 9 y explicas qué pasaría si una hoja se intercala al revés.
*Solución comentada:* 1 con 8, 2 con 7, 3 con 6, 4 con 5. Una hoja invertida altera el orden de varias páginas a la vez, por eso se ve pronto si hojeas como lector.

**4. Gravedad y coste.** Clasifica: errata en una cita de autor, línea huérfana, nombre de la autora mal escrito en la cubierta, doble espacio en la página 120, teléfono personal de un entrevistado en una nota.
*Criterio de aceptación:* el teléfono y el nombre quedan como graves, y justificas la consulta.
*Pista:* mira quién sufre el daño y no solo cuántas letras cambian.

**5. Redacta el visto bueno.** Escribe una aprobación y un rechazo para el mismo libro, cada uno en menos de ochenta palabras.
*Criterio de aceptación:* ambos identifican archivo y fecha, y declaran lo que queda fuera.
*Pista:* otra persona debe poder actuar sin llamarte.

**6. Lista para otra persona.** Entrega tu lista a alguien que no haya hecho la clase y pide que la aplique a diez páginas.
*Criterio de aceptación:* no necesita preguntarte qué significa ningún control; si lo pregunta, reescríbelo.
*Pista:* cambia sustantivos abstractos por acciones comprobables.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Se imprime una versión con errores ya corregidos | Se corrigió sobre un archivo antiguo | Identificar versión y comparar antes de revisar |
| Correcciones «hechas» que no están | Se confió en la respuesta, no en la prueba | Verificar cada punto en el PDF recibido |
| Índice que manda a otra página | No se regeneró tras mover texto | Comprobar cada entrada contra el inicio real |
| Filos blancos en fotografías | Falta de sangrado | Pedir sangrado según especificación de la imprenta |
| Tonos distintos a lo esperado | Se aprobó color en pantalla | Prueba de color o constancia escrita del riesgo |
| Disputa sobre quién aprobó | Visto bueno vago y sin archivo | Fórmula escrita con nombre, fecha y alcance |

El más grave es el segundo, porque es silencioso: la lista de correcciones enviada se convierte, en la cabeza de todos, en lista de correcciones hechas. La única defensa es mirar la prueba. El segundo en gravedad es el visto bueno vago, que no causa el error, pero impide saber qué se autorizó cuando aparece.

Hay un tercero menos evidente: seguir puliendo en la prueba final. Cambiar una frase porque ahora te suena mejor introduce riesgo sin beneficio proporcional. La prueba de imprenta no es el lugar para la edición de línea; si de verdad hay un problema de sentido, se consulta.

## Autoevaluación

**1.** ¿Por qué conviene identificar la versión antes de leer?

<details><summary>Respuesta</summary>

Porque cualquier control posterior depende de que el archivo sea el que se va a imprimir. Si revisas otro, tus aprobaciones no se aplican al producto real y además generan confianza.

</details>

**2.** ¿Qué puede demostrar un ferro que un PDF en pantalla no?

<details><summary>Respuesta</summary>

Muestra la imposición: el orden y la orientación de las páginas tal como quedarán al doblar el pliego. Normalmente no sirve para juzgar el color.

</details>

**3.** Una corrección se aplicó bien. ¿Queda terminado el control?

<details><summary>Respuesta</summary>

No. Hay que mirar si alargó o acortó líneas y provocó efectos en la página, la siguiente o el final del capítulo.

</details>

**4.** ¿Qué es el sangrado y qué defecto previene?

<details><summary>Respuesta</summary>

Es la extensión de imagen o color más allá del corte. Previene filos blancos cuando la guillotina se desvía ligeramente. La medida exacta la indica la imprenta.

</details>

**5.** ¿Por qué no basta una pantalla para aprobar color?

<details><summary>Respuesta</summary>

Porque la pantalla emite luz y trabaja con RGB, mientras la impresión reproduce con tintas sobre un papel que cambia el resultado. Sin calibración y sin prueba de color no sabes cómo quedará.

</details>

**6.** Encuentras una línea un poco abierta que obligaría a recomponer treinta páginas. ¿Qué haces?

<details><summary>Respuesta</summary>

Es un hallazgo leve y caro: se puede dejar y anotar para una reimpresión, informando a quien decide. No se recompone por iniciativa propia en esta fase.

</details>

**7.** ¿Qué debe contener un visto bueno útil?

<details><summary>Respuesta</summary>

Quién aprueba, nombre del archivo, fecha o versión, número de páginas y alcance, incluido lo que queda sin aprobar.

</details>

**8.** ¿Por qué se admite «no comprobable» en la lista?

<details><summary>Respuesta</summary>

Porque hay cosas que una prueba concreta no puede demostrar. Marcarlas como «sí» sería una aprobación falsa.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Prueba de imprenta | printer's proof | Muestra previa a la producción que permite comprobar y aprobar el trabajo |
| Ferro u ozalid | imposition proof | Prueba que muestra las páginas colocadas como irán en el pliego |
| Imposición | imposition | Colocación de páginas en la hoja de impresión para que queden en orden al plegar y cortar |
| Pliego | signature | Hoja que, doblada, forma un conjunto de páginas del libro |
| Folio | folio / page number | Número de página impreso |
| Cabecera | running head | Texto repetido en la parte superior de las páginas |
| Sangrado | bleed | Extensión de imagen o fondo más allá de la línea de corte |
| Visto bueno | sign-off | Autorización escrita para producir a partir de un archivo concreto |
| Preflight | preflight | Verificación técnica de un archivo antes de enviarlo a producción |
| Fe de erratas | errata slip | Nota que señala errores de una edición ya impresa y su corrección |

## Evidencia y criterio de aceptación

Entregas `lista-prueba-imprenta.md`, aplicada a un pliego o a un documento de al menos 16 páginas, junto con la lista de correcciones y la fórmula de visto bueno o rechazo.

Lista de verificación:

- La versión revisada queda identificada sin ambigüedad.
- Cada corrección anterior tiene un resultado.
- Hay controles separados para folios, cabeceras, índice, imposición, cortes, color y preliminares.
- Cada hallazgo tiene gravedad, coste y decisión.
- Se declara lo que la prueba no permite comprobar.
- La aprobación o el rechazo nombra el archivo.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Solo se buscan erratas; no se verifica la ronda anterior o el visto bueno es vago |
| Suficiente | Controles completos y decisiones anotadas; el visto bueno identifica el archivo |
| Sólido | Además detecta efectos secundarios, distingue lo no comprobable y otra persona puede continuar sin preguntar |

## Límites

Esta clase no enseña a calibrar color, preparar archivos PDF/X ni calcular imposiciones; eso corresponde a otras clases sobre pruebas de color, originales para imprenta y producción física, y a los profesionales del taller.

Las convenciones varían: el nombre de cada prueba, la medida de sangrado, el criterio sobre folios o el reparto de responsabilidades dependen de la imprenta, la editorial y el país. Pide las especificaciones por escrito. Cualquier cuestión sobre responsabilidad económica depende del acuerdo y de la ley aplicable; no es asesoría legal.

Sobre herramientas e inteligencia artificial: un comparador o un revisor automático puede señalar diferencias y algunos errores, pero no decide si algo se puede imprimir. Si usas una herramienta de IA para revisar, decláralo y no subas el archivo de un tercero a un servicio sin permiso, porque el texto inédito es confidencial.

Sobre accesibilidad: en la prueba puedes detectar texto demasiado pequeño, poco contraste o pies ilegibles. Señalarlos es parte del cuidado por quien leerá. Sobre derechos: si ves una imagen sin crédito o con un crédito dudoso, consúltalo antes de aprobar; el problema es más difícil de reparar con la tirada hecha.

### Preguntas frecuentes

**¿Puedo aprobar solo el interior?** Sí, si lo dices. La cubierta y el interior suelen ir en archivos separados y conviene aprobarlos por separado.

**¿Y si no hay tiempo para una nueva prueba?** Explica el riesgo por escrito y que decida quien asume el coste. No conviertas la urgencia en una aprobación silenciosa.

**¿Sirve la clase para impresión bajo demanda?** En buena parte sí. Pide un ejemplar de muestra cuando sea posible y verifica las especificaciones vigentes del servicio.

## Fuentes

- José Martínez de Sousa, *Manual de edición y autoedición*. Qué respalda: descripción general de pruebas, imposición y producción. (ficha confirmada: https://www.goodreads.com/book/show/2998903; consultada el 2026-12-25; contenido no consultado)
- José Martínez de Sousa, *Ortografía y ortotipografía del español actual*. Qué respalda: criterios ortotipográficos aplicables a cabeceras, folios y preliminares. (ficha confirmada: http://catalogue.bnf.fr/ark:/12148/cb45631720m; consultada el 2026-12-25; contenido no consultado)
- ISO 15930, tecnología gráfica, PDF/X. Qué respalda: existencia de una familia de normas de PDF para intercambio hacia imprenta. (oficial; ficha confirmada: https://doi.org/10.3403/bsiso15930; consultada el 2026-12-25; contenido no consultado)
- ISO 12647, control del proceso de impresión. Qué respalda: que la reproducción del color en impresión se controla con normas específicas. (ficha confirmada: https://d-nb.info/1164533800; consultada el 2026-12-25; contenido no consultado)
- ISO 5776, símbolos para la corrección de pruebas. Qué respalda: la normalización de marcas de corrección. (sin confirmar)

## Conexiones y siguiente paso

Esta clase se apoya en «Corrección de pruebas», «Cotejo y lectura de confrontación», «Marcas de corrección y símbolos» y «Uso de la hoja de estilo editorial». Más adelante, «Pruebas de color y ploteado», «Originales para imprenta: PDF/X» y «Lista de verificación final antes de publicar» amplían la parte física.

El siguiente paso es «Corrección de ebooks y archivos digitales». Allí el objeto ya no tiene pliegos ni guillotina: el texto se reordena según la pantalla, y hay que comprobar enlaces, navegación y cómo se ve en distintos lectores. La disciplina es la misma: identificar la versión, verificar lo pedido y declarar lo que no pudiste comprobar.

---

<div align="center">

**[← Clase 19.27](../../19/27/README.md) · [📘 Bloque 19](../../../partes/19-correccion-y-edicion-profesional.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 19.29 →](../../19/29/README.md)**

[⏮ Bloque 18](../../../partes/18-oratoria-y-entrevista.md) · [Bloque 20 ⏭](../../../partes/20-construccion-integral-de-un-libro.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
