<div align="center">

# 📗 Clase 24.08 — Pandoc y conversión de formatos

**Bloque 24 · Software y producción editorial · clase 8 de 29**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 24.07](../../24/07/README.md) · [📘 Bloque 24](../../../partes/24-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.09 →](../../24/09/README.md)**

[⏮ Bloque 23](../../../partes/23-autopublicacion-y-plataformas-online.md) · [Bloque 25 ⏭](../../../partes/25-tipografia-diseno-y-produccion-fisica.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Jefe/a de proyectos editoriales](../../../roles/jefe-proyectos-editoriales.md) · [Diseñador/a editorial y maquetador/a](../../../roles/disenador-editorial-maquetador.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Director/a de audiolibro y productor/a de audio](../../../roles/director-produccion-audio.md)

## Antes de empezar

En la clase de Markdown marcaste un capítulo y viste que el aspecto se decide en otro sitio. En «LibreOffice» y «Word y estilos» comprobaste que abrir un documento en otro programa es traducirlo, y que las traducciones pierden cosas. Pandoc reúne las dos lecciones: es un traductor de documentos que manejas con instrucciones escritas, de modo que puedes repetir la misma conversión mil veces y saber exactamente qué hiciste.

Pandoc es un programa libre creado por John MacFarlane, filósofo y también autor de buena parte de la especificación CommonMark. Funciona desde la línea de órdenes, es decir, escribiendo comandos en una ventana de texto en lugar de pulsar botones. Lee muchos formatos y escribe muchos más. No es un editor ni un maquetador.

El caso conductor es ficticio. Eulalia Sandoval compila una antología de relatos de su taller. Recibe los textos en documentos de procesador, cada autor con su manera de dar formato, y quiere producir un EPUB para los participantes y un documento en formato de procesador para la correctora. Cada vez que alguien cambia una coma, no quiere rehacer todo a mano.

Vas a producir un guion de conversión documentado que transforma un texto en EPUB y en DOCX. Si nunca usaste una línea de órdenes, esta clase empieza desde ahí.

## Resultados de aprendizaje

Al finalizar podrás:

1. Explicar cómo Pandoc convierte mediante un lector, una representación interna y un escritor.
2. Ejecutar conversiones básicas desde la línea de órdenes, indicando entrada, salida y formatos.
3. Convertir un documento de procesador a Markdown conservando imágenes y notas, y limpiar el resultado.
4. Generar un EPUB con metadatos, portada, tabla de contenido y hoja de estilo propia.
5. Generar un DOCX usando un documento de referencia que define sus estilos.
6. Guardar la conversión en un guion o archivo de ajustes que otra persona pueda ejecutar.
7. Comparar salida y original, clasificar las pérdidas y decidir qué arreglar en la fuente.

## Por qué importa

El problema auténtico es la repetición frágil. La primera vez conviertes a mano: copias, pegas, ajustas los títulos, insertas la portada, exportas. La segunda vez olvidas un paso. A la quinta corrección, el EPUB tiene un título con fuente distinta, el documento para la correctora ya no coincide con él y nadie sabe cuál es el bueno.

Una conversión escrita elimina la memoria del proceso. La fuente cambia, se ejecuta la instrucción y salen los dos archivos. Eso no garantiza que salgan bien, pero sí que salgan igual, y un error que se repite igual se puede encontrar y corregir de una vez.

| Tema | Mecanismo | Por qué importa |
|---|---|---|
| Línea de órdenes | Se escribe qué hacer, con qué y dónde | La instrucción se puede guardar y repetir |
| Lector y escritor | Traducen a una estructura común y desde ella | Explica qué se conserva y qué no |
| Plantillas y referencias | Definen la forma de la salida | El aspecto no depende de la fuente |
| Metadatos | Título, autor, idioma | El libro digital se identifica correctamente |
| Hoja de estilo | CSS aplicado al EPUB o HTML | Controlas la presentación |
| Comprobación | Abrir y validar | Ninguna conversión se da por buena sin mirar |

## La idea, paso a paso

### La línea de órdenes en diez minutos

Una línea de órdenes es un lugar donde escribes una instrucción y el sistema la ejecuta. En Windows se llama PowerShell o símbolo del sistema; en macOS y Linux, terminal. No es magia ni requiere programar. Requiere precisión: un nombre mal escrito produce un error, no una suposición.

La idea clave es la carpeta actual. La terminal siempre está «dentro» de alguna carpeta, y los nombres de archivo que escribes se buscan allí. La orden para cambiar de carpeta es `cd` seguida del nombre. Para ver qué hay, `ls` en muchos sistemas, o `dir` en Windows. Si una orden dice que un archivo no existe, lo primero es comprobar dónde estás.

Los nombres con espacios se escriben entre comillas. Para evitarte líos, nombra los archivos del proyecto sin espacios ni tildes: «relato-01.md» en lugar de «Relato número uno.md».

Antes de usar Pandoc, instálalo desde su sitio oficial y comprueba que responde:

```text
pandoc --version
```

La respuesta muestra la versión. Anótala. El comportamiento y los nombres de algunas opciones cambian entre versiones, así que una instrucción que funciona en una puede quejarse en otra. La referencia autorizada para tu instalación es el manual de esa versión y la ayuda que ofrece la orden `pandoc --help`.

### La forma de una conversión

Una conversión necesita decir tres cosas: qué entra, qué sale y con qué opciones.

```text
pandoc capitulo.md -o capitulo.html
```

Esto lee «capitulo.md» y escribe «capitulo.html». Pandoc deduce los formatos de las extensiones. Si quieres indicarlos, usas `-f` para el de origen y `-t` para el de destino.

```text
pandoc -f markdown -t docx capitulo.md -o capitulo.docx
```

Para HTML hay una diferencia que sorprende: por defecto produce un fragmento, sin la cabecera de una página completa. La opción `-s`, de documento autónomo, añade lo que falta. Si tu navegador muestra tildes rotas, probablemente olvidaste esa opción y falta la declaración de codificación.

Una precaución fundamental: la opción `-o` sobrescribe el archivo de salida sin preguntar. Si escribes como salida el nombre de tu original, lo perderás. Por eso conviene que las salidas vayan a una carpeta propia, «salida», y que los originales nunca estén en ella.

### Lector, representación y escritor

Pandoc no convierte directamente de un formato a otro. Lee la entrada y construye una representación interna: un árbol que dice «aquí hay un encabezado de nivel dos, con este texto; aquí un párrafo, que contiene una palabra enfatizada y una nota». Después, un escritor toma ese árbol y lo expresa en el formato de destino.

![Cinco pasos: leer el formato de entrada, construir una representación intermedia, aplicar filtros opcionales, escribir la salida y revisar](../../../assets/diagramas/clases/24-08-1.svg)

Esta forma de trabajar explica casi todo su comportamiento. Lo que la representación puede expresar, viaja. Lo que no puede expresar se pierde en la lectura, por muy bien que se viera en el original: un color puesto a mano, un cuadro de texto flotante, un espaciado particular. La figura simplifica los filtros, que pueden ser varios y aplicarse en orden.

Puedes ver ese árbol pidiendo como salida el formato `native`. Es una herramienta de diagnóstico excelente: si tu título aparece como párrafo en el árbol, el problema está en la lectura o en la fuente, no en el escritor.

```text
pandoc capitulo.md -t native
```

Sin `-o`, el resultado se muestra en la propia ventana.

### De procesador a Markdown

Los autores de Eulalia envían documentos de procesador. Convertirlos a Markdown le permite ver la estructura real de cada uno.

```text
pandoc relato.docx -t markdown --extract-media=medios -o relato.md
```

La opción `--extract-media` guarda las imágenes incrustadas en una carpeta y ajusta las referencias. Sin ella, las rutas apuntan a algo que no existe fuera del documento original.

El resultado revela los hábitos de cada autor. Quien usó estilos de título verá almohadillas. Quien puso negrita y tamaño grande verá un párrafo en negrita, porque para el documento eso nunca fue un título. Las comillas rectas, los espacios dobles y las sangrías con tabulador aparecen tal cual o de forma rara. La conversión no arregla el original; lo desnuda.

Si el documento trae cambios registrados, decide qué hacer con ellos. Pandoc ofrece la opción `--track-changes`, con los valores para aceptarlos, rechazarlos o mostrarlos todos. Si no dices nada, se comporta como aceptándolos. Para una antología con correcciones pendientes, eso podría ser exactamente lo que no quieres. Revisa antes el documento y decide con el autor.

### Varios archivos y su orden

Cuando das varios archivos de entrada, Pandoc los une antes de interpretarlos, en el orden en que los escribes.

```text
pandoc 00-portadilla.md 01-faro.md 02-noria.md -o salida/antologia.epub
```

El orden de la instrucción es el orden del libro. Esto es cómodo y peligroso: si un archivo no termina con una línea en blanco, su último párrafo puede pegarse al título del siguiente, y dos notas con el mismo nombre en archivos distintos pueden confundirse. Existe una opción que procesa cada archivo por separado; consulta el manual, porque cambia cómo se resuelven las referencias entre archivos.

### Metadatos

Un libro digital necesita saber cómo se llama, quién lo hizo y en qué idioma está. Los puedes escribir en un bloque al principio del primer archivo o en un archivo aparte.

```yaml
---
title: "Cosas que se quedan"
author: "Taller de la calle Sur (ficticio)"
lang: es
---
```

El idioma no es un adorno. Los lectores de pantalla y los sistemas de partición de palabras lo usan para pronunciar y cortar. Un libro en español declarado como inglés suena mal y se parte mal. Para un archivo de metadatos separado existe la opción `--metadata-file`, y cada dato suelto puede pasarse con `-M`.

### Generar un EPUB

Con los metadatos en su sitio, la orden básica es corta. Se le pueden añadir portada, índice y estilo.

```text
pandoc meta.yaml 01-faro.md 02-noria.md \
  --epub-cover-image=portada.jpg \
  --toc --toc-depth=2 \
  --css=estilo.css \
  -o salida/antologia.epub
```

La barra invertida al final de línea continúa la instrucción en la siguiente en terminales de Linux y macOS; en PowerShell el carácter de continuación es el acento grave. Si prefieres, escribe todo en una sola línea.

`--toc` genera una tabla de contenido visible a partir de los encabezados, y `--toc-depth` limita hasta qué nivel. El EPUB incluye además su propia navegación, que el lector usa desde el menú. Pandoc divide el libro en varios documentos internos según el nivel de encabezado; el nombre de la opción que controla ese nivel ha cambiado entre versiones, así que búscala en el manual de la tuya.

La hoja de estilo se escribe en CSS. No hace falta saber mucho para empezar:

```css
body { line-height: 1.4; }
h1 { text-align: center; margin-top: 3em; }
p { text-indent: 1.2em; margin: 0; }
h1 + p { text-indent: 0; }
```

La última regla quita la sangría al párrafo que sigue a un título. Recuerda que el lector de cada persona puede imponer su fuente, tamaño y márgenes. Tu hoja propone; la aplicación dispone. Evita fijar tamaños en unidades absolutas o colores de texto que dejen de verse en modo oscuro.

### Portada, índice y orden de las partes

Tres decisiones del EPUB merecen pensarse antes de escribir la orden. La primera es la portada. La opción de portada incorpora una imagen que la aplicación de lectura mostrará en la biblioteca y al abrir. Usa una imagen que tengas derecho a usar y comprueba su proporción y su peso; las tiendas fijan medidas propias que cambian y que hay que consultar en el momento.

La segunda es el índice. El EPUB tiene una navegación que la aplicación usa en su menú, y además puedes incluir una tabla visible dentro del libro. No son lo mismo. En un libro de relatos la tabla visible ayuda a elegir; en una novela con capítulos numerados quizá estorbe al comienzo de la lectura. Decídelo como lector, no porque la opción existe.

La tercera es el orden de las piezas preliminares y finales: portadilla, derechos, dedicatoria, relatos, notas sobre los autores. Cada una puede ser un archivo y la orden de conversión las pone en fila. Revisa dónde coloca el programa la tabla de contenido respecto de tus preliminares. Si no queda donde quieres, no la muevas a mano en la salida: busca la opción correspondiente en el manual o replantea qué necesitas.

### Generar un DOCX con estilos propios

Para el DOCX, el aspecto se controla con un documento de referencia: un archivo cuyos estilos Pandoc copia. Puedes obtener el que usa por defecto, modificar sus estilos en tu procesador y usarlo.

```text
pandoc -o referencia.docx --print-default-data-file reference.docx
pandoc antologia.md --reference-doc=referencia.docx -o salida/antologia.docx
```

Modifica los estilos, no el texto de muestra del documento de referencia: lo que cuenta es la definición de «Título 1», «Cuerpo de texto» y compañía. Si la correctora quiere interlineado doble y letra grande, se cambia una vez en la referencia y vale para todas las conversiones futuras.

No esperes reproducir un diseño complejo. El documento de referencia aporta estilos y configuración de página; no convierte una maqueta.

### Bloques y clases propias

Pandoc admite marcas para dar nombre a un trozo del texto, rodeándolo con líneas de dos puntos y una clase.

```markdown
::: carta
Querida Nieves: el faro sigue apagado.
:::
```

En EPUB o HTML ese bloque sale con la clase indicada, y tu hoja de estilo puede sangrarlo o ponerlo en otra letra. En DOCX se puede asociar a un estilo con nombre mediante un atributo específico que describe el manual. Es una extensión propia: otras herramientas no la entenderán. Úsala para funciones que se repiten, como cartas, mensajes o citas largas, y no para cada capricho visual.

### Plantillas y filtros

Para HTML y otros formatos, Pandoc usa plantillas que deciden qué rodea al contenido. Puedes ver la predeterminada con `pandoc -D html`, copiarla y modificarla. Los filtros son programas que recorren el árbol y cambian elementos, por ejemplo convertir cierta clase en otra cosa. Se pueden escribir en el lenguaje Lua, que el programa trae integrado.

Aquí conviene una advertencia de seguridad. Un filtro es código que se ejecuta en tu equipo. No uses uno que hayas descargado o que te haya generado un asistente sin leerlo y entender qué hace. Lo mismo vale para las instrucciones que te pasen como «solo copia y pega».

### PDF: otra pieza

Pandoc no compone PDF por sí mismo. Delega en un programa externo, a menudo un sistema LaTeX, y también puede usar motores basados en HTML. Si pides un PDF y no hay ninguno instalado, dará un error. La opción `--pdf-engine` elige cuál. La clase siguiente explica LaTeX, y con él entenderás por qué una conversión a PDF puede fallar con un mensaje largo y poco claro.

### La ida y la vuelta con la correctora

La antología de Eulalia tiene un punto delicado. Ella genera un DOCX para que la correctora trabaje con cambios registrados. El documento vuelve corregido. ¿Qué pasa con la fuente en Markdown?

Hay dos estrategias. En la primera, la fuente sigue mandando: Eulalia revisa los cambios en el procesador, decide cuáles acepta y los escribe en los archivos de texto. Es lento, pero cada corrección pasa por sus ojos y la cadena queda intacta. En la segunda, convierte el documento corregido de nuevo a Markdown y compara con la fuente anterior. Es rápido y ruidoso: la ida y vuelta cambia saltos de línea, comillas o la forma de escribir ciertas marcas, y esas diferencias sin importancia tapan las que sí importan.

Para reducir el ruido, algunas personas pasan la fuente una primera vez por la misma conversión de ida y vuelta, de modo que ambas versiones queden escritas con las mismas costumbres antes de compararlas. También ayuda la opción que controla el ajuste de líneas, para que el programa conserve tus saltos en lugar de repartir el texto a su manera. Consulta en el manual cómo se llama en tu versión.

Elijas la que elijas, dilo antes de enviar. La correctora necesita saber que no conviene rehacer el diseño del documento, porque se perderá, y que las observaciones sobre aspecto irán en una nota aparte. Y tú necesitas un nombre de archivo que identifique la ronda, para no comparar contra la versión equivocada.

### Fijar versiones y conservar la receta

Un guion que funciona hoy puede fallar tras una actualización. Anota junto al proyecto la versión de Pandoc, la del motor de PDF si usas uno y la de cualquier filtro. Cuando actualices, hazlo entre entregas y no la víspera, ejecuta la conversión y compara las salidas con las anteriores antes de dar la novedad por buena. Guarda además una copia de cada entrega publicada: la receta permite regenerar, pero solo la copia demuestra qué se envió exactamente.

### Guardar la conversión

![Tres columnas que comparan escribir la orden a mano, guardarla en un guion y describirla en un archivo de ajustes](../../../assets/diagramas/clases/24-08-3.svg)

La comparación ayuda a elegir. Empieza con órdenes sueltas mientras experimentas. En cuanto algo funciona, guárdalo. Un guion es un archivo de texto con las órdenes en secuencia; puede crear la carpeta de salida, convertir a los dos formatos y avisar si algo falla. Un archivo de ajustes, que Pandoc lee con la opción `-d`, describe la conversión en forma ordenada. La figura no resuelve cuál es mejor para ti: depende de quién tenga que ejecutarlo y en qué sistema.

Un archivo de ajustes para el EPUB podría ser:

```yaml
input-files:
  - meta.yaml
  - 01-faro.md
  - 02-noria.md
output-file: salida/antologia.epub
css:
  - estilo.css
toc: true
toc-depth: 2
```

Y se ejecuta con `pandoc -d epub.yaml`. Los nombres de las claves deben coincidir con los que espera tu versión.

Escribe junto al guion un archivo de instrucciones: qué necesita instalado, con qué versiones probaste, desde qué carpeta se ejecuta, qué produce y cómo saber si salió bien. Sin eso, dentro de un año el guion será un misterio incluso para ti.

### Comprobar y clasificar pérdidas

![Cuatro cuadrantes que cruzan si algo es estructura o aspecto con si el formato de destino puede expresarlo o no](../../../assets/diagramas/clases/24-08-2.svg)

La matriz sirve para decidir qué hacer ante cada diferencia. Si la estructura cabe en el destino y no llegó, hay un error en la fuente o en las opciones, y se arregla. Si no cabe, como una tabla muy compleja en ciertos formatos, hay que rediseñar el contenido. El aspecto casi nunca se hereda: se define en la plantilla, la referencia o la hoja de estilo. Los límites entre cuadrantes no siempre son nítidos, y un mismo elemento puede comportarse distinto según la versión.

Comprueba en orden: número de capítulos, índice, primer y último párrafo de cada uno, notas, imágenes, cursivas, caracteres especiales. Valida el EPUB con EPUBCheck y ábrelo en dos aplicaciones de lectura. Para el DOCX, ábrelo en el programa que usará la correctora y revisa que los estilos tengan los nombres esperados.

Cuando encuentres un fallo, arréglalo en la fuente o en la configuración, nunca en la salida. Si retocas el EPUB a mano y luego vuelves a convertir, el retoque desaparece.

### Leer los mensajes de error

El primer día, casi todos los problemas son de tres tipos. El sistema responde que no conoce la orden: el programa no está instalado o la ventana se abrió antes de instalarlo; ciérrala, ábrela y prueba otra vez. Pandoc responde que no encuentra un archivo: estás en otra carpeta o el nombre no coincide, con mayúsculas incluidas en muchos sistemas. O avisa de que una opción no existe: tu versión es distinta de la que usaba el ejemplo que copiaste.

Lee el mensaje entero antes de buscar ayuda. Suele nombrar el archivo o la opción culpable. Si hay muchas líneas, empieza por la primera que hable de error. Cuando pidas ayuda, incluye la orden exacta, el mensaje, la versión y un ejemplo mínimo que reproduzca el fallo, sin material privado. A veces, mientras preparas ese ejemplo, encuentras la causa.

Los avisos no son errores, pero tampoco son ruido. Un aviso de que falta el título o de que no se encontró un recurso, como una imagen, significa que el archivo se generó incompleto. Trátalos como fallos hasta demostrar lo contrario.

### Cuándo conviene y cuándo no

Conviene cuando hay una fuente y varias salidas, cuando la conversión se repetirá, cuando quieres saber qué se hizo y cuando el diseño es moderado. No conviene para maquetas complejas, para un documento que se convertirá una sola vez y ya se ve bien con la exportación del procesador, o cuando nadie en el equipo puede mantener el guion. Un proceso que solo entiende una persona es un riesgo, aunque sea brillante.

### Recursos, rutas y tamaños

Las imágenes y hojas de estilo son recursos que la conversión necesita encontrar. Las rutas que escribes en la fuente se interpretan normalmente desde la carpeta donde ejecutas la orden, no desde donde está cada archivo. Por eso el mismo guion funciona en una carpeta y falla en otra. Existe una opción para indicar en qué carpetas buscar recursos, que en el manual figura como ruta de recursos. La alternativa sencilla es acordar que todo se ejecuta desde la raíz del proyecto y escribirlo en las instrucciones.

El peso de las imágenes se hereda. Si incrustas fotografías directamente de una cámara, el EPUB pesará mucho, tardará en abrirse y algunas plataformas podrían rechazarlo o cobrarlo de otra manera según condiciones que debes revisar en el momento. Prepara copias reducidas en una carpeta de imágenes para publicación y conserva los originales aparte. La clase sobre tratamiento de imagen explica cómo hacerlo sin estropearlas.

Incrustar una fuente tipográfica en el EPUB es posible mediante una opción, pero solo si su licencia lo permite, y la aplicación lectora puede no usarla. Antes de hacerlo pregúntate qué aporta al lector.

## Ejemplo guiado

Los relatos, autores y textos de este apartado son ficticios.

### Dos relatos y dos salidas

Eulalia tiene «faro.docx» y «noria.docx». Crea la carpeta «antologia» con «originales», «fuente», «salida» y «estilos». Copia allí los documentos sin tocarlos.

Convierte el primero:

```text
pandoc originales/faro.docx -t markdown --extract-media=medios -o fuente/01-faro.md
```

Al abrirlo encuentra esto:

```markdown
**El farero que no dormía**

Nicasio contaba las olas. Decía que la séptima siempre era más larga\
y que las demás lo sabían.
```

Hay dos problemas. El título es un párrafo en negrita, porque el autor no usó estilos. Y hay una barra al final de la primera línea, porque insertó un salto manual dentro del párrafo para «que quedara bonito». Lo corrige así:

```markdown
# El farero que no dormía

Nicasio contaba las olas. Decía que la séptima siempre era más larga
y que las demás lo sabían.
```

Consulta al autor antes de quitar el salto, porque en un relato podría ser intencionado. No lo era.

El segundo relato trae dos notas con el número uno cada una, porque venía de unir dos archivos. Las renombra con el nombre del relato. Después crea «meta.yaml» y «estilo.css», y escribe un guion «construir.sh»:

```bash
set -e
mkdir -p salida
pandoc meta.yaml fuente/01-faro.md fuente/02-noria.md \
  --toc --css=estilos/estilo.css -o salida/antologia.epub
pandoc meta.yaml fuente/01-faro.md fuente/02-noria.md \
  --reference-doc=estilos/referencia.docx -o salida/antologia.docx
echo "Listo: revisa los dos archivos en la carpeta salida"
```

La primera línea detiene el guion si una orden falla, para que no siga como si nada. En Windows, con PowerShell, la sintaxis del guion es distinta, aunque las órdenes de Pandoc son las mismas.

### La revisión que cambió el guion

En el EPUB, el título del libro aparece, los dos relatos están en el índice y las notas enlazan. La imagen de la noria no se ve: la referencia apunta a «medios» y Eulalia ejecutó el guion desde la carpeta superior. Aclara en las instrucciones que se ejecuta desde «antologia». En el DOCX, los títulos salen con el azul del estilo por defecto; los cambia en el documento de referencia, no en la salida. Vuelve a ejecutar y ambos archivos se generan igual que antes, con los cambios pedidos y nada más.

Cuando el autor del farero envía una corrección de una línea, Eulalia la aplica en la fuente Markdown, ejecuta el guion y manda los dos archivos en menos de lo que tardaba antes en abrir el primero. Y avisa al autor de que la fuente del libro es ahora ese archivo: si él sigue corrigiendo su documento de procesador, sus cambios no llegarán solos.

### Antes y después del proceso

Conviene mirar el caso de Eulalia como proceso y no como archivos. Antes, cada ronda implicaba abrir los documentos de los autores, copiar en uno maestro, rehacer el índice, exportar y revisar entero porque no sabía qué se había movido. Los errores eran distintos cada vez y por eso difíciles de encontrar.

Después, la ronda consiste en editar la fuente, ejecutar y revisar lo que cambió más una lista fija de puntos. Los errores que quedan son estables: si una clase de bloque se ve mal, se ve mal en todos, y un solo arreglo los corrige. El coste se ha trasladado al principio, a limpiar los originales y escribir la receta. Para dos relatos y una sola entrega ese coste quizá no se recupere; para doce autores y cuatro rondas, probablemente sí. Haz la cuenta con tus números antes de decidir.

## Práctica

**Materiales:** Pandoc instalado desde su sitio oficial (anota la versión), un editor de texto, dos textos propios de al menos quinientas palabras cada uno, uno en formato de procesador, una imagen y una aplicación lectora de EPUB.

**Tiempo orientativo:** tres horas.

1. **Primera orden (20 minutos).** Abre la terminal, entra en la carpeta del proyecto y ejecuta la orden de versión y una conversión a HTML autónomo.
2. **Importar (30 minutos).** Convierte el documento de procesador a Markdown extrayendo medios. Anota en una lista lo que hubo que limpiar.
3. **Fuente (30 minutos).** Ordena los dos textos con encabezados coherentes, metadatos e idioma.
4. **EPUB (40 minutos).** Genera el EPUB con portada, índice y hoja de estilo de al menos tres reglas.
5. **DOCX (30 minutos).** Crea el documento de referencia, cambia dos estilos y genera el DOCX.
6. **Guion (20 minutos).** Reúne las órdenes en un guion o archivos de ajustes y escribe las instrucciones.
7. **Comprobación (10 minutos).** Borra la carpeta «salida», ejecuta de nuevo y confirma que todo se regenera.

**Entregables:** carpeta «fuente», «estilo.css», «referencia.docx», guion, «LEEME.md», EPUB, DOCX y «comprobacion.md» con pérdidas clasificadas.

Si no puedes instalar programas, existe una página de prueba en línea ofrecida por el proyecto; no subas textos ajenos ni privados. Declara en tus notas que la práctica quedó incompleta en la parte del guion.

## Ejercicios

**1. Leer la orden.** Explica en una frase cada parte de la orden que convierte «a.md» en «b.html» con documento autónomo e índice. *Criterio de aceptación:* nombras entrada, salida y efecto de cada opción. *Pista:* consulta la ayuda de tu versión.

**2. Ver el árbol.** Convierte un párrafo con un enlace y una nota a `native`. *Criterio:* señalas qué elementos aparecen. *Solución comentada:* verás el párrafo como lista de fragmentos, con el enlace como elemento propio y la nota como otro dentro del texto.

**3. Diagnosticar un título perdido.** El índice del EPUB omite un relato. *Criterio:* das el paso que distingue fuente de escritor. *Solución:* mirar el árbol; si el título figura como párrafo, corregir la fuente.

**4. Cambiar el aspecto sin tocar la fuente.** Centra los títulos y quita la sangría del primer párrafo en el EPUB, y aumenta el interlineado en el DOCX. *Criterio:* no modificas ningún archivo de texto. *Pista:* uno se resuelve en la hoja de estilo y el otro en la referencia.

**5. Hacerlo repetible.** Entrega tu guion a otra persona con las instrucciones. *Criterio:* genera los mismos archivos sin preguntarte. Si pregunta, anota qué faltaba y añádelo.

**6. Decidir.** Un libro de cocina con fotos a media página y columnas: ¿lo producirías con Pandoc? *Criterio:* distingues la versión digital reajustable de la impresa. *Solución comentada:* puede servir para el borrador de texto y quizá un EPUB sencillo; la maqueta impresa requiere otra herramienta, y conviene que el texto tenga una sola fuente.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
|---|---|---|
| El archivo no se encuentra | La terminal está en otra carpeta | Cambiar de carpeta o usar la ruta completa |
| El original desapareció | Se usó su nombre como salida | Salidas en carpeta aparte y copia previa |
| Tildes rotas en HTML | Fragmento sin declaración de codificación | Usar documento autónomo y UTF-8 |
| Imágenes ausentes | Rutas relativas a otra carpeta | Ejecutar desde la carpeta del proyecto o indicar rutas de recursos |
| Los títulos no forman índice | Títulos falsos en el original | Corregir la fuente con encabezados |
| Opción no reconocida | Versión distinta | Consultar el manual de la versión instalada |
| Arreglos que se pierden | Se editó la salida | Corregir en la fuente o en la configuración |

El error más caro es sobrescribir un original. Antes de automatizar, comprueba tres veces los nombres de salida. El segundo es convertir documentos con cambios pendientes sin decidir qué se hace con ellos: puedes publicar correcciones que el autor no había aceptado. El tercero es copiar un guion de internet y ejecutarlo sin leerlo, en una carpeta con material valioso.

## Autoevaluación

**1. ¿Por qué una conversión puede perder un color aplicado a mano?**

<details><summary>Respuesta</summary>

Porque la representación interna describe sobre todo estructura y no conserva cada decisión de formato directo. Lo que no se representa no puede escribirse en la salida.

</details>

**2. ¿Qué hace `-o` y qué riesgo tiene?**

<details><summary>Respuesta</summary>

Indica el archivo de salida. Sobrescribe sin preguntar, así que un nombre equivocado puede destruir un archivo existente.

</details>

**3. ¿Para qué sirve el documento de referencia?**

<details><summary>Respuesta</summary>

Para definir los estilos que tendrá el DOCX generado. Se cambian allí una vez y valen para todas las conversiones.

</details>

**4. ¿Por qué declarar el idioma?**

<details><summary>Respuesta</summary>

Porque lectores de pantalla, partición de palabras y correctores lo usan. Un idioma mal declarado afecta a la accesibilidad y a la presentación.

</details>

**5. El título aparece como párrafo en el árbol interno. ¿Dónde está el problema?**

<details><summary>Respuesta</summary>

En la fuente o en su lectura, no en el escritor. Hay que marcarlo como encabezado.

</details>

**6. ¿Qué pasa al pedir un PDF sin motor instalado?**

<details><summary>Respuesta</summary>

Falla, porque Pandoc delega la composición en un programa externo.

</details>

**7. ¿Qué debe contener el archivo de instrucciones de un guion?**

<details><summary>Respuesta</summary>

Requisitos y versiones, carpeta desde la que se ejecuta, archivos que produce y forma de comprobar el resultado.

</details>

**8. ¿Por qué no retocar a mano el EPUB generado?**

<details><summary>Respuesta</summary>

Porque la siguiente conversión borra el retoque y deja de haber una fuente única. El arreglo va en la fuente, la hoja de estilo o las opciones.

</details>

## Glosario

| Término | Inglés | Definición |
|---|---|---|
| Línea de órdenes | command line | Interfaz en la que se escriben instrucciones para el sistema |
| Lector | reader | Parte de Pandoc que interpreta el formato de entrada |
| Escritor | writer | Parte que produce el formato de salida |
| Representación interna | abstract syntax tree | Árbol de elementos del documento usado entre lectura y escritura |
| Documento autónomo | standalone document | Salida con todo lo necesario para abrirse por sí sola |
| Documento de referencia | reference doc | Archivo cuyos estilos se copian a un DOCX generado |
| Plantilla | template | Estructura que rodea el contenido en ciertos formatos |
| Filtro | filter | Programa que modifica el árbol antes de escribir la salida |
| Guion | script | Archivo con órdenes que se ejecutan en secuencia |
| Archivo de ajustes | defaults file | Descripción en un archivo de las opciones de una conversión |

## Evidencia y criterio de aceptación

El artefacto es un guion de conversión documentado que transforma un texto en EPUB y en DOCX.

**Lista de verificación:**

- Las salidas se regeneran desde cero con una sola acción.
- Los originales quedan intactos.
- El EPUB tiene metadatos, idioma, índice y estilo propio.
- El DOCX usa estilos definidos en la referencia.
- Las instrucciones indican versiones y carpeta de ejecución.
- Hay un informe de comprobación con pérdidas clasificadas.
- Se validó el EPUB o se declaró que no fue posible.

| Nivel | Descripción |
|---|---|
| Insuficiente | Órdenes sueltas sin revisar el resultado |
| Suficiente | Guion que genera ambos formatos y revisión básica |
| Sólido | Además, otra persona lo ejecuta sin ayuda y las pérdidas están justificadas y resueltas en la fuente |

## Límites

La clase no cubre filtros avanzados, bibliografías con citas automáticas ni plantillas complejas. Las opciones citadas corresponden al uso habitual y algunas cambian de nombre o de efecto entre versiones: el manual de la tuya manda.

Ninguna conversión es perfecta. Pandoc declara que la traducción desde formatos más expresivos puede perder información. La responsabilidad de revisar sigue siendo tuya.

Las tiendas y distribuidores imponen requisitos propios a los archivos que aceptan. Cambian, no se consultaron para esta versión y debes revisarlos en su fuente oficial antes de subir nada, anotando la fecha.

Sobre derechos, unir relatos de varias personas exige su autorización para publicarlos; convertir un archivo no otorga derechos. Depende de la ley aplicable y no es asesoría legal. Sobre IA, si un asistente te redacta órdenes o filtros, léelos, pruébalos en una copia y declara su uso. Sobre accesibilidad, encabezados reales, idioma declarado, texto alternativo y orden de lectura son responsabilidad de la fuente.

### Preguntas frecuentes

**¿Necesito saber programar?** No para las conversiones básicas. Necesitas cuidado al escribir y disposición a leer mensajes de error.

**¿Puede Pandoc convertir un PDF a Markdown?** El PDF no está entre sus formatos de entrada. Busca el original.

## Fuentes

- John MacFarlane, Pandoc User's Guide. Qué respalda: opciones de conversión, metadatos, EPUB, documento de referencia, archivos de ajustes y filtros. (oficial; verificada: https://pandoc.org/MANUAL.html; consultada el 2026-12-25).
- Documentación oficial de Pandoc sobre filtros Lua. Qué respalda: el funcionamiento de las transformaciones sobre el árbol. (oficial; verificada: https://pandoc.org/lua-filters.html; consultada el 2026-12-25).
- W3C, EPUB 3. Qué respalda: la estructura, los metadatos y la navegación del formato. (oficial; verificada: https://www.w3.org/TR/epub-33/; consultada el 2026-12-25).
- W3C, EPUBCheck, herramienta de validación de publicaciones EPUB. Qué respalda: la comprobación técnica del archivo. (oficial; verificada: https://www.w3.org/publishing/epubcheck/; consultada el 2026-12-25).
- W3C, especificaciones de CSS. Qué respalda: las reglas de la hoja de estilo. (oficial; verificada: https://www.w3.org/Style/CSS/; consultada el 2026-12-25).
- CommonMark, especificación. Qué respalda: la base de la sintaxis de entrada. (oficial; verificada: https://spec.commonmark.org/0.31.2/; consultada el 2026-12-25).

## Conexiones y siguiente paso

Esta clase continúa «Markdown» y se relaciona con «Archivos digitales: EPUB y PDF», que describe los formatos de salida, y con «HTML/CSS para EPUB», donde profundizarás en la presentación. Enlaza además con «Automatización editorial: macros, scripts y plantillas», porque tu guion es una primera automatización, y con «QA digital».

La siguiente clase es «LaTeX». Allí el texto marcado se convierte en páginas compuestas con gran precisión. Vas a ver qué gana un libro con ecuaciones, referencias y bibliografía, y qué cuesta aprenderlo. Guarda tu guion: si más adelante instalas un motor de composición, podrás añadir un PDF a la misma cadena.

---

<div align="center">

**[← Clase 24.07](../../24/07/README.md) · [📘 Bloque 24](../../../partes/24-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.09 →](../../24/09/README.md)**

[⏮ Bloque 23](../../../partes/23-autopublicacion-y-plataformas-online.md) · [Bloque 25 ⏭](../../../partes/25-tipografia-diseno-y-produccion-fisica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
