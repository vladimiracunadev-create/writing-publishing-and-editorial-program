<div align="center">

# 📗 Clase 25.29 — Proyecto EPUB + PDF

**Bloque 25 · Software y producción editorial · clase 29 de 29**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 25.28](../../25/28/README.md) · [📘 Bloque 25](../../../partes/25-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.01 (otro bloque) →](../../26/01/README.md)**

[⏮ Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [Bloque 26 ⏭](../../../partes/26-tipografia-diseno-y-produccion-fisica.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Jefe/a de proyectos editoriales](../../../roles/jefe-proyectos-editoriales.md) · [Diseñador/a editorial y maquetador/a](../../../roles/disenador-editorial-maquetador.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Director/a de audiolibro y productor/a de audio](../../../roles/director-produccion-audio.md)

## Antes de empezar

Esta clase cierra el bloque. No introduce una herramienta nueva: te pide que las combines. Tomarás un mismo contenido de unas diez a quince páginas y producirás un EPUB y un PDF para imprenta, con una cadena documentada que otra persona pueda repetir.

Traes los criterios para elegir herramientas, los estilos, Markdown y Pandoc, el control de versiones, el tratamiento de imágenes y vectores, la maquetación, HTML y CSS para EPUB, la automatización, la organización de activos, la colaboración, el control de calidad y las copias.

El caso conductor es un cuadernillo inventado, «Cuatro huertas de ribera», preparado por Julián Sosa, personaje ficticio, para una asociación de regantes igualmente ficticia: una introducción, cuatro capítulos breves, un epílogo, tres fotografías, un diagrama del sistema de riego, una tabla de calendario de siembra, varias notas y una bibliografía corta. La asociación quiere cincuenta ejemplares impresos y una versión digital para quien vive lejos.

Vas a producir una carpeta llamada `proyecto-epub-pdf` con la fuente, las dos salidas, las instrucciones de producción, el informe de control de calidad y la declaración de uso de IA.

Antes de instalar o contratar nada, verifica licencias, requisitos y precios en las fuentes oficiales: cambian.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Definir las especificaciones de dos productos a partir de un mismo contenido.
2. Organizar una fuente única con texto, imágenes y metadatos.
3. Producir un EPUB con estructura, hoja de estilo, índice y textos alternativos.
4. Producir un PDF que cumpla una especificación elegida y declarada.
5. Validar y probar ambas salidas y corregir en el lugar correcto.
6. Documentar la cadena para que otra persona la repita.
7. Declarar el uso de IA y las limitaciones de la entrega.

## Por qué importa

Saber usar programas por separado no garantiza saber producir un libro. Las dificultades aparecen en las juntas: lo que se pierde al convertir, la corrección que se hizo en una salida y no en la otra, la imagen que sirve para pantalla y no para papel, la instrucción que solo está en tu cabeza.

El proyecto es además una prueba honesta. Un archivo que abre en tu equipo demuestra poco. Dos archivos verificados, regenerables y documentados demuestran que controlas el proceso.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Especificación | Se fija antes qué se entrega | Da criterios para decidir y aceptar |
| Fuente única | Un origen para todas las salidas | Las correcciones no se pierden |
| Dos salidas | Reajustable y página fija | Cada una exige decisiones propias |
| Verificación | Validar, probar y revisar | Sustituye la impresión por evidencia |
| Reproducibilidad | Órdenes, versiones y pasos escritos | Otra persona puede regenerar el libro |
| Declaración | Se informa el uso de IA y los límites | Permite confiar con conocimiento |

## La idea, paso a paso

### Primero la especificación

Antes de abrir ningún programa, escribe qué vas a entregar. Para cada producto: formato, destino, público, rasgos obligatorios y cómo se comprobará.

Para el EPUB: versión del formato, lengua, portada, índice navegable de dos niveles como máximo, notas enlazadas en ambos sentidos, textos alternativos, sin colores de texto forzados y validación sin errores.

Para el PDF: tamaño de página final, márgenes, sangrado si hay elementos que llegan al borde, tipografías incrustadas, resolución mínima de imágenes, espacio de color que pide la imprenta, numeración, número de páginas y norma o perfil, si la imprenta exige uno, como algún PDF/X.

Las especificaciones del PDF no se inventan: se preguntan a quien imprimirá. Si el proyecto es de práctica y no hay imprenta, elige una especificación, declárala como supuesto y comprueba contra ella. Nunca presentes un supuesto como si fuera un requisito confirmado.

Si las salidas van a una plataforma, sus requisitos cambian; no se consultaron para esta versión, así que revísalos y anota la fecha.

### La cadena de un vistazo

![Secuencia de seis etapas desde la fuente única hasta la entrega: preparar, convertir a EPUB, componer el PDF, validar, probar y entregar](../../../assets/diagramas/clases/25-29-1.svg)

El flujo recorre el proyecto desde la fuente hasta la entrega. La conclusión es que la validación y las pruebas están dentro de la producción, y que la entrega incluye documentos además de libros. La figura deja de valer como camino sin retorno: cada hallazgo devuelve el trabajo a un paso anterior, y por eso las etapas deben poder repetirse sin rehacerlo todo a mano.

### Elegir la cadena

Con la especificación delante, elige herramientas con los criterios de la primera clase del bloque. Una cadena posible:

```text
Markdown + imágenes + metadatos
   ├─ Pandoc + hoja CSS ─────────► EPUB
   └─ Pandoc ► LaTeX (u otro) ───► PDF
```

Otra: el texto con estilos en un procesador, maquetado en InDesign, Affinity o Scribus para el PDF, y el EPUB generado desde el mismo documento o desde una exportación limpia a Markdown. O una herramienta guiada que exporte ambos, si sus opciones cumplen tu especificación.

Cada opción tiene un precio. La primera es repetible y pide manejar la línea de comandos. La segunda da control visual y abre el riesgo de dos fuentes. La tercera es rápida y limita. No hay una correcta: hay una que puedes sostener. Escribe por qué la elegiste y qué descartaste.

Haz antes una **prueba de extremo a extremo** con dos páginas que contengan lo más difícil: la tabla, una nota, una imagen y un verso o cita. Si la cadena falla con eso, mejor saberlo el primer día.

### La fuente única

La fuente es el lugar donde una corrección se hace una vez. Organízala así:

```text
proyecto-epub-pdf/
  fuente/
    00-introduccion.md
    01-huerta-del-puente.md
    ...
    metadatos.yaml
    imagenes/
    bibliografia.md
  estilos/
    epub.css
    pdf-plantilla.tex
  salidas/
  informes/
  LEEME.md
```

Los archivos numerados fijan el orden. Las imágenes guardadas en `fuente` son las maestras; las reducidas se generan. La carpeta `salidas` nunca se edita a mano: se puede borrar y volver a crear.

El archivo de metadatos reúne los datos que ambas salidas comparten:

```yaml
---
title: "Cuatro huertas de ribera"
author: "Julián Sosa"
lang: es
rights: "Texto y fotografías: ver créditos"
---
```

El marcado expresa qué es cada cosa. Un título es un encabezado; una advertencia tiene su bloque propio; una nota usa la sintaxis de notas. Si algo se distingue solo por un truco visual, se perderá en una de las salidas.

### Imágenes en dos destinos

De cada imagen maestra salen dos derivados. Para impresión, la resolución se calcula sobre el tamaño al que se imprimirá: una fotografía que ocupará diez centímetros de ancho, a 300 puntos por pulgada, necesita alrededor de 1180 píxeles de ancho. El cálculo es diez centímetros divididos entre 2,54, que da cerca de 3,94 pulgadas, multiplicado por 300. Aumentar píxeles por programa no devuelve detalle que la foto no tiene.

Para el EPUB, una versión más ligera, con dimensiones suficientes para pantallas densas y peso contenido. El espacio de color de la versión impresa depende de lo que pida la imprenta.

El diagrama se dibuja en vectorial, se exporta a PDF para el papel y a SVG, o a una imagen de buena resolución, para el EPUB según lo que soporten tus lectores de prueba. Revisa que las etiquetas del diagrama se lean en un teléfono; si no, simplifícalo o descríbelo en el texto.

Cada imagen lleva su texto alternativo, su pie y su permiso anotado. Sin permiso, no entra.

### La salida EPUB

Con Pandoc, una orden puede producirlo:

```bash
pandoc fuente/metadatos.yaml fuente/0*.md fuente/bibliografia.md \
  --css estilos/epub.css --toc --toc-depth=2 \
  --epub-cover-image=fuente/imagenes/portada.jpg \
  -o salidas/huertas-v01.epub
```

La orden lee metadatos y capítulos en orden, aplica la hoja propia, genera el índice hasta el segundo nivel e incluye la portada. Las opciones dependen de la versión instalada; comprueba la documentación y anota la versión con `pandoc --version`.

Después abre el resultado por dentro, con Sigil o Calibre: comprueba cómo quedaron los encabezados, las notas, los textos alternativos y las clases. La hoja de estilo debe ser corta: sangría, separación de capítulos, tabla, figura, pie y poco más.

### La salida PDF

El PDF exige decisiones que el EPUB delega en quien lee. Tamaño de página, mancha y márgenes, contando que el margen interior pierde espacio en la encuadernación; tipografía con sus caracteres y licencia; interlineado; folios y encabezados; capítulos que empiezan en página nueva o impar; control de líneas viudas y huérfanas; posición de imágenes y tablas.

![Comparación de lo que decide el EPUB reajustable y lo que decide el PDF de página fija a partir de la misma fuente](../../../assets/diagramas/clases/25-29-2.svg)

La comparación muestra el reparto de decisiones. En el EPUB tu responsabilidad principal es la estructura; en el PDF, cada página. La conclusión es que no puedes juzgar una salida por la otra ni copiar sus soluciones. La figura deja de valer en el EPUB de maqueta fija, que no se trata aquí y que comparte mucho con la página fija.

Revisa el PDF página por página, en pares enfrentados, y después imprime algunas en papel a tamaño real. En pantalla no se percibe si la letra es pequeña o el margen interior insuficiente. Si hay sangrado, comprueba que las imágenes que tocan el borde se extienden más allá del corte.

El interior y la cubierta suelen ser archivos separados, y la cubierta depende del grosor del lomo, que la imprenta calcula según papel y páginas. Si tu proyecto incluye cubierta, pide esa medida; si no, declara que queda fuera.

### Metadatos, portada y créditos

Las dos salidas comparten datos y los muestran de forma distinta. En el EPUB, título, autoría y lengua viajan dentro del paquete y aparecen en la biblioteca de quien lee. En el PDF, el título y la autoría se guardan en las propiedades del documento, y conviene revisarlos, porque es habitual que aparezca el nombre del archivo o de la plantilla.

La portada del EPUB es una imagen que se ve también en tamaño muy pequeño. Comprueba que el título se reconoce en una miniatura. Prepárala aparte, con la proporción que pida tu destino si lo tienes; si es un proyecto de práctica, declara la que usaste.

La página de créditos reúne autoría, edición, año, permisos, licencias y, si corresponden, identificadores. No pongas un ISBN inventado ni reutilices el de otra edición. Si el proyecto no lo tiene, no hace falta un marcador que parezca un número real: es mejor omitirlo que arriesgarse a que quede impreso.

El EPUB y el PDF pueden diferir legítimamente en los créditos, por ejemplo en los datos de impresión, que solo tienen sentido en papel. Resuélvelo con un bloque específico por salida, declarado en la fuente, en lugar de editar un archivo generado.

### Tipografía y licencias

Para el PDF necesitas una tipografía con todos los signos de tu texto: tildes, eñes, rayas, comillas angulares, cursiva y negrita verdaderas. Comprueba con un párrafo que los contenga. Cuando falta una cursiva real, algunos programas la simulan inclinando la redonda, y se nota.

Lee la licencia: incrustar en un PDF, incrustar en un EPUB y usar en una web pueden ser permisos distintos. Para el EPUB, la opción más sencilla suele ser no incrustar ninguna y dejar que decida quien lee. Si la incrustas, justifica la razón y prueba que el texto se sostiene cuando el lector la sustituye.

Anota en el archivo de instrucciones qué fuentes se usan, de dónde proceden y bajo qué condiciones, sin copiar al paquete de entrega archivos que no tengas derecho a redistribuir. Quien reproduzca el proyecto deberá obtenerlos por su cuenta.

### Notas, tablas y bibliografía en las dos salidas

Las notas cambian de lugar. En el PDF suelen ir al pie de la página donde está la llamada; en el EPUB, al final del capítulo o del libro, con enlace de ida y vuelta. No es un defecto: es la adaptación correcta. Lo que debe coincidir es su número, su texto y el punto de la llamada.

La tabla necesita revisarse en ambas. En papel, que no se parta dejando el encabezado solo, o que lo repita si continúa. En pantalla, que no obligue a desplazarse de lado. Si una sola estructura no sirve a las dos, puedes generar una variante, pero entonces tienes dos cosas que mantener sincronizadas: anótalo y compáralas en cada corrección.

La bibliografía puede escribirse a mano en un archivo, para un proyecto corto, o generarse desde una base de referencias con un estilo de citación. Pandoc admite lo segundo. Para cinco entradas, a mano y bien revisada es suficiente. Los datos de cada obra se comprueban contra la obra o un catálogo fiable, nunca se completan de memoria ni con lo que sugiera una herramienta sin verificarlo.

### Versiones de la entrega

Cada vez que salga un archivo de tus manos, lleva número. Si el EPUB cambia y el PDF no, decide una regla y escríbela. Lo más sencillo es que la versión sea del proyecto y ambas salidas compartan número, aunque una apenas haya cambiado: así nadie tiene que preguntar qué PDF corresponde a qué EPUB.

Acompaña la versión de una nota de cambios de pocas líneas y, en el repositorio, de una etiqueta que marque el estado exacto de la fuente con el que se generaron.

```bash
git tag -a v01 -m "Entrega a la asociación"
sha256sum salidas/* > informes/huellas-v01.txt
```

La primera orden fija el punto de la historia; la segunda registra la huella de los archivos entregados. Ten en cuenta que dos generaciones desde la misma fuente pueden no ser idénticas byte a byte, porque algunos programas guardan la fecha dentro. La reproducibilidad que pedimos aquí es de resultado equivalente, y la huella sirve para identificar el archivo aprobado, no para exigir que se repita.

### Presupuestar el tiempo

El proyecto se atasca casi siempre en los mismos puntos: conseguir o verificar permisos, preparar imágenes, ajustar el PDF y escribir las instrucciones. La conversión en sí es la parte corta. Reserva tiempo para una ronda completa de correcciones después del primer par de salidas, y para una segunda, más breve.

Cuando algo no quepa, recorta alcance antes que verificación. Es mejor entregar cuatro capítulos comprobados que seis que nadie abrió en un teléfono. Deja escrito lo recortado y por qué.

Si trabajas con otra persona, repartid por salidas solo cuando la fuente esté cerrada. Antes de eso, dos personas ajustando dos formatos acaban corrigiendo el texto en sitios distintos, que es exactamente lo que la fuente única quería evitar.

### Validar y probar

Pasa EPUBCheck al EPUB y una comprobación previa al PDF contra la especificación elegida. Muchos programas de maquetación la incluyen; también puedes revisar fuentes incrustadas y resolución de imágenes con utilidades como estas:

```bash
pdffonts salidas/huertas-interior-v01.pdf
pdfimages -list salidas/huertas-interior-v01.pdf
pdfinfo salidas/huertas-interior-v01.pdf
```

La primera lista las fuentes e indica si están incrustadas; la segunda, las imágenes con su resolución efectiva; la tercera, páginas y tamaño. Informan; no certifican conformidad con una norma.

Después, los casos de prueba del control de calidad: índice, enlaces, notas, imágenes, fondo oscuro y letra grande en dos lectores; y para el papel, paginación, folios, índice que coincide con las páginas, cortes de tabla y calidad de imagen impresa. Compara además las dos salidas entre sí: mismos capítulos, mismas notas, mismas cifras.

### Corregir en el sitio correcto

![Cuatro cuadrantes que cruzan si el defecto es de contenido o de forma con si afecta a una salida o a ambas](../../../assets/diagramas/clases/25-29-3.svg)

La matriz ayuda a diagnosticar. Si un dato está mal en las dos, está mal en la fuente. Si solo falta en una, un paso de su conversión lo perdió. La conclusión es que la ubicación del síntoma orienta la búsqueda antes de tocar nada. La figura deja de valer cuando la cadena no tiene una fuente única; entonces un error en una salida puede deberse a que se editó solo allí.

El ajuste manual en la maqueta, como forzar un salto de línea para evitar una viuda, es legítimo en el PDF si es lo último y queda documentado, porque se perderá al regenerar. Haz esos retoques cuando el texto esté cerrado.

### Reproducibilidad

Un flujo es **reproducible** si otra persona, con tus instrucciones y los mismos materiales, obtiene un resultado equivalente. Escribe en `LEEME.md` qué se necesita instalar y en qué versión, la estructura de carpetas, las órdenes o pasos, los retoques manuales en orden, cómo validar y qué fuentes tipográficas se usan y con qué licencia.

Guarda las órdenes en un archivo ejecutable que se detenga al primer fallo:

```bash
#!/usr/bin/env bash
set -euo pipefail
mkdir -p salidas
pandoc fuente/metadatos.yaml fuente/0*.md --toc \
  --css estilos/epub.css -o salidas/huertas.epub
epubcheck salidas/huertas.epub
```

La prueba de la reproducibilidad es hacerla: borra `salidas`, sigue tus propias instrucciones al pie de la letra o pide a otra persona que lo haga, y anota dónde se atascó.

Usa Git para la fuente y los estilos, con una etiqueta en la versión entregada, y aplica tu plan de copias a la carpeta completa.

### Declaración de IA y derechos

Indica qué hiciste con asistencia de IA: corregir, generar una hoja de estilo, proponer textos alternativos, escribir un script, crear imágenes. Para cada uso, qué herramienta, qué se le entregó, cómo se verificó. Usa la plantilla de declaración del repositorio. Si no usaste IA, decláralo también.

Los textos alternativos propuestos por una máquina requieren revisión con la imagen delante. Una imagen generada puede representar mal una huerta, un sistema de riego o una persona, y en un libro documental eso es información falsa.

En créditos, consigna autoría de textos e imágenes, permisos y licencias de fuentes. Declarar no sustituye tener permiso.

### La entrega

La carpeta final contiene fuente, estilos, salidas con número de versión, informe de control, instrucciones, declaración y una nota de limitaciones. Entrega además una huella de cada salida para que se pueda comprobar que el archivo recibido es el aprobado.

La nota de limitaciones es breve y franca: entornos no probados, supuestos de imprenta no confirmados, retoques manuales y problemas conocidos.

## Ejemplo guiado

El cuadernillo, las personas, las medidas y los resultados de este caso son ficticios.

Julián escribe su especificación. EPUB en español con índice y notas. PDF de interior en formato 148 por 210 milímetros, como supuesto hasta que la imprenta confirme, con imágenes a 300 puntos por pulgada y fuentes incrustadas. Cadena: Markdown y Pandoc para ambas, porque quiere regenerar sin tocar dos documentos, y porque el diseño es sencillo.

Su prueba de dos páginas revela pronto un problema. La tabla del calendario tiene siete columnas. En el PDF cabe apretada; en el teléfono es ilegible. Antes:

| Cultivo | Ene | Feb | Mar | Abr | May | Jun |
| --- | --- | --- | --- | --- | --- | --- |
| Haba | — | — | cosecha | cosecha | — | — |

La reorganiza desde el contenido, con una fila por cultivo y dos columnas de sentido claro. Después:

| Cultivo | Siembra | Cosecha |
| --- | --- | --- |
| Haba | octubre | marzo y abril |

Dice lo mismo en menos anchura y sirve a las dos salidas.

El texto de muestra del capítulo, inventado, queda así en la fuente:

```markdown
## La huerta del puente

Ramona abre la compuerta antes de que caliente.[^turno]

![Compuerta de madera a medio alzar sobre una acequia][compuerta]

[compuerta]: imagenes/compuerta.jpg

[^turno]: El turno de riego de este relato es inventado.
```

Genera el EPUB y pasa el validador. Aparece un error porque el nombre de una imagen en el texto tenía una mayúscula que el archivo no tenía; en su equipo funcionaba y dentro del paquete no. Corrige el nombre y añade a sus convenciones que todo va en minúsculas.

En el lector del teléfono el diagrama se lee mal. Lo divide en dos y describe el recorrido del agua en el párrafo anterior.

En el PDF, el capítulo tercero termina con dos líneas solas en una página. No cambia la fuente para resolverlo con una frase artificial: ajusta el tamaño de una fotografía en la plantilla y lo anota.

Su informe, resumido:

| Caso | EPUB | PDF | Estado |
| --- | --- | --- | --- |
| Capítulos y notas coinciden | sí | sí | verificado |
| Índice navega o coincide con folios | sí | sí | verificado |
| Imágenes | diagrama dividido | 300 puntos por pulgada | corregido |
| Lectura en fondo oscuro | sí | no aplica | verificado |
| Especificación de imprenta | no aplica | supuesta | pendiente de confirmar |

Borra las salidas y pide a una socia que siga el `LEEME.md`. Ella se detiene en el segundo paso: faltaba decir desde qué carpeta se ejecuta la orden. Julián lo añade. La entrega sale con la nota: «Formato de imprenta pendiente de confirmación; no probado en lector de tinta electrónica».

### Segundo caso: la corrección de última hora

Tres días después de la entrega, la asociación, ficticia como todo el ejemplo, avisa de que el calendario atribuye la siembra del haba a octubre cuando en su zona la hacen en noviembre. Los cincuenta ejemplares aún no están impresos.

Julián no abre el PDF para retocar la cifra. Primero pide la confirmación a quien conoce el dato y la anota. Después busca en la fuente todas las menciones, y encuentra dos: la tabla y una frase del epílogo que también decía octubre. Corrige ambas, sube la versión a la segunda y regenera las dos salidas.

Al regenerar el PDF reaparece la página con dos líneas sueltas, porque el ajuste de la fotografía estaba hecho en la plantilla y ahora el texto ha cambiado de longitud. Revisa las páginas a partir del cambio, no solo la de la tabla, y vuelve a ajustar. Repite el validador, el índice, la tabla en los dos lectores y la comprobación de fuentes e imágenes.

La nota de cambios dice:

> Versión 2. Se corrige el mes de siembra del haba en la tabla y en el epílogo, confirmado por la asociación. Regeneradas ambas salidas. Pendiente, como antes, la confirmación del formato por la imprenta.

Todo el recorrido llevó una tarde. Sin fuente única y sin instrucciones habría llevado más, y probablemente el epílogo habría conservado el mes equivocado. Este es el examen real del proyecto: no el primer archivo, sino lo que cuesta producir el segundo.

### Qué aporta que otra persona revise

Pide a tu revisora que haga dos cosas distintas. Con las instrucciones, que regenere las salidas sin ayuda. Con los archivos entregados, que los lea como destinataria. La primera prueba examina tu documentación; la segunda, tu libro.

No la guíes mientras trabaja. Cada vez que tengas la tentación de explicar algo, has encontrado una frase que falta en las instrucciones o una señal que falta en el libro. Anótalo y arréglalo después.

Si no tienes a quién pedirlo, regenera en una carpeta limpia o en otro equipo, siguiendo el texto al pie de la letra. No sustituye a otra persona, pero descubre las dependencias ocultas: un archivo que estaba en tu escritorio, un programa que no mencionaste, una fuente instalada que dabas por hecha.

### Cómo juzgar tu propio resultado

Antes de dar el proyecto por terminado, léelo como si fuera de otra persona. Abre el EPUB en el teléfono y lee un capítulo entero, sin buscar fallos. Hojea la muestra impresa a la distancia normal de lectura. Las preguntas cambian cuando dejas de revisar y empiezas a leer: si la letra cansa, si las fotografías aportan, si las notas interrumpen, si la tabla se entiende sin releerla.

Después responde por escrito tres cuestiones. Qué parte de la cadena fue más frágil. Qué decisión tomarías distinta si empezaras hoy. Qué no podrías repetir sin ayuda. Las respuestas señalan qué clase del bloque conviene repasar y qué herramienta necesita más práctica.

No confundas sencillez con pobreza. Un cuadernillo con una familia tipográfica, una jerarquía clara, imágenes bien preparadas y cero errores es un resultado sólido. Los adornos que no puedes verificar en las dos salidas restan. Y si una función vistosa obliga a editar a mano el archivo generado cada vez, pregúntate si el libro la necesita.

Guarda el proyecto completo como referencia. La próxima publicación no empezará en una carpeta vacía: empezará copiando esta estructura, sus instrucciones corregidas y su lista de casos, y retirando lo que no sirva.

### Una última lectura de la carpeta

Antes de enviar, abre la carpeta de entrega como la recibiría la asociación. Deben encontrar sin explicaciones qué archivo se imprime, cuál se distribuye en digital y qué documento leer primero. Si hay varios PDF de pruebas mezclados con el definitivo, muévelos fuera de la entrega.

Comprueba también lo que no debe viajar: notas internas, comentarios, datos de contacto de colaboradores, originales de imágenes cuyo permiso no cubre su redistribución y archivos de fuentes. La carpeta de trabajo y el paquete de entrega no son lo mismo. La primera conserva todo lo necesario para rehacer el libro; el segundo contiene solo lo que su destinatario necesita y tiene derecho a recibir.

Por último, descomprime el paquete en otro lugar y abre desde allí las dos salidas. Un fallo al comprimir o una ruta olvidada se ven en un minuto, y es el minuto más barato de todo el proyecto. Anota la fecha de envío y la versión, para saber qué tiene cada persona cuando llegue la primera pregunta.

## Práctica

### Materiales

Un texto propio o el de prueba ampliado a diez o quince páginas, dos o más imágenes con derecho de uso, un diagrama, las herramientas elegidas, EPUBCheck y dos lectores.

### Pasos y tiempos

**1. Especificación (30 minutos).** Escribe `especificacion.md` para las dos salidas y marca los supuestos.

**2. Cadena (30 minutos).** Elige herramientas, justifica y haz la prueba de dos páginas.

**3. Fuente (90 minutos).** Prepara texto, metadatos, imágenes y derivados.

**4. EPUB (60 minutos).** Genera, inspecciona y ajusta estilos.

**5. PDF (90 minutos).** Compón, revisa páginas e imprime una muestra.

**6. Control de calidad (60 minutos).** Valida, ejecuta casos, corrige y repite.

**7. Reproducción (30 minutos).** Borra salidas y regenera siguiendo las instrucciones, mejor con otra persona.

**8. Cierre (20 minutos).** Declaración, limitaciones, etiqueta de versión y copia.

### Entregables

`fuente/`, `estilos/`, `salidas/nombre-vNN.epub`, `salidas/nombre-interior-vNN.pdf`, `LEEME.md`, `especificacion.md`, `informe-qa.md` y `declaracion-ia.md`.

## Ejercicios

**Ejercicio 1. Especificar.** Convierte «quiero que quede bonito» en cinco requisitos comprobables. Criterio: cada uno con su forma de verificación.

**Ejercicio 2. Resolución.** Calcula los píxeles necesarios para una imagen de 12 centímetros de ancho a 300 puntos por pulgada. Solución comentada: 12 entre 2,54 da unas 4,72 pulgadas; por 300, alrededor de 1417 píxeles.

**Ejercicio 3. Diagnosticar.** Una nota aparece en el PDF y no en el EPUB. Criterio: dices dónde buscarías primero y cómo lo aislarías. Pista: empieza por la conversión de esa salida con un archivo mínimo.

**Ejercicio 4. Cambio tardío.** Hay que corregir un nombre tras aprobar ambas salidas. Criterio: lista de pasos con regeneración, retoques manuales a rehacer, pruebas a repetir y nueva versión.

**Ejercicio 5. Reproducir.** Intercambia instrucciones con otra persona. Criterio: registra cada duda y corrige el documento.

**Ejercicio 6. Limitaciones.** Redacta la nota de una entrega no probada en tinta electrónica y sin confirmación de imprenta. Criterio: dice qué riesgo hay y qué falta para cerrarlo.

### Si algo del proyecto no sale

Puede ocurrir que una pieza no llegue a funcionar: el validador insiste en un error que no entiendes, la plantilla del PDF se resiste o un permiso no aparece. No lo escondas en la entrega. Aísla el problema con un archivo mínimo, como aprendiste en el control de calidad, y decide entre tres salidas: resolverlo, sustituir esa pieza por otra más simple o entregar declarando la limitación y su efecto.

La segunda suele ser la mejor. Una tabla convertida en lista, una fotografía sin permiso reemplazada por una propia o una plantilla sobria en lugar de una vistosa permiten cumplir la especificación. Lo que no es aceptable es marcar como superado un criterio que no lo está. Si el EPUB no valida, el proyecto no cumple todavía, aunque se abra en tu lector, y el informe debe decirlo con esas palabras.

Guarda el intento fallido y lo que averiguaste. En el siguiente libro te ahorrará recorrer el mismo camino, y si pides ayuda, quien la dé sabrá qué has probado ya.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| EPUB y PDF dicen cosas distintas | Se corrigió una salida | Fuente única y regeneración |
| La cadena falla al final | No se probó lo difícil al principio | Prueba de extremo a extremo temprana |
| Imágenes borrosas en papel | Resolución calculada sin tamaño de impresión | Calcular píxeles para la medida final |
| No se puede regenerar | Pasos manuales sin escribir | Documentar y ejecutar desde cero |
| Imprenta rechaza el PDF | Especificación supuesta como confirmada | Pedirla por escrito y comprobar |
| Imagen o fuente sin permiso | Derechos dejados para el final | Registrar el permiso al ingresar |

El error que más tiempo cuesta es abordar primero el aspecto y después la estructura. El que más daña la confianza es presentar como verificado algo que solo se supuso.

## Autoevaluación

**1. ¿Qué es una fuente única y qué problema evita?**

<details><summary>Respuesta</summary>

El origen del que se generan todas las salidas. Evita que las correcciones existan en un formato y falten en otro.

</details>

**2. ¿Por qué especificar antes de elegir herramientas?**

<details><summary>Respuesta</summary>

Porque la especificación da los criterios para elegir y para aceptar el resultado.

</details>

**3. ¿Qué decides en el PDF que no decides en un EPUB reajustable?**

<details><summary>Respuesta</summary>

Página, márgenes, cortes, posiciones, tamaño de letra y, para imprenta, sangrado, color y fuentes incrustadas.

</details>

**4. ¿Qué demuestra borrar las salidas y regenerarlas?**

<details><summary>Respuesta</summary>

Que el proceso no depende de ediciones ocultas en los archivos finales ni de memoria no escrita.

</details>

**5. Un defecto de forma aparece en ambas salidas. ¿Dónde miras?**

<details><summary>Respuesta</summary>

En el marcado de la fuente: probablemente el elemento no está declarado como lo que es.

</details>

**6. ¿Basta que el EPUB valide?**

<details><summary>Respuesta</summary>

No. Hay que probarlo en lectores, revisar contenido y comprobar accesibilidad básica.

</details>

**7. ¿Qué incluye la declaración de IA?**

<details><summary>Respuesta</summary>

Herramientas, tareas, material entregado y cómo se verificó cada resultado; o la indicación de que no se usó.

</details>

**8. ¿Cuándo hacer retoques manuales en la maqueta?**

<details><summary>Respuesta</summary>

Al final, con el texto cerrado, y anotados, porque se pierden al regenerar.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Especificación | specification | Descripción verificable de lo que debe cumplir un producto |
| Fuente única | single source | Origen del que se generan todas las salidas |
| Salida | output | Archivo generado a partir de la fuente |
| Cadena de producción | toolchain | Herramientas y pasos encadenados |
| Reproducibilidad | reproducibility | Posibilidad de repetir el resultado con las instrucciones |
| Sangrado | bleed | Zona que se imprime más allá del corte |
| Mancha | type area | Zona de la página ocupada por el texto |
| Fuente incrustada | embedded font | Tipografía incluida dentro del archivo |
| Declaración de uso de IA | AI use statement | Registro de qué se hizo con IA y cómo se verificó |

## Evidencia y criterio de aceptación

El artefacto es la carpeta `proyecto-epub-pdf`. Lista de verificación:

- Ambas salidas abren sin errores y tienen el mismo contenido.
- El EPUB pasa la validación.
- El PDF cumple la especificación elegida y declarada.
- Hay textos alternativos, índice y notas funcionales.
- Las salidas se regeneran con las instrucciones.
- El informe registra pruebas, correcciones y lo no probado.
- Constan permisos y declaración de IA.
- La carpeta está versionada y copiada.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Dos archivos sin fuente común, sin validar o sin instrucciones |
| Suficiente | Cumple la lista con una cadena documentada |
| Sólido | Otra persona lo reproduce, los supuestos están señalados y las limitaciones son precisas |

## Límites

No cubre la impresión y sus pruebas de color, la cubierta completa, la distribución, los identificadores ni los requisitos de cada tienda. La tipografía y la producción física se desarrollan en la parte siguiente, y el EPUB accesible, en la de publicación digital.

Las órdenes mostradas son orientativas y dependen de versiones. Los requisitos legales de créditos, depósito e identificadores varían según el país; no es asesoría legal. Cumplir la lista no certifica accesibilidad. No uses programas, fuentes o imágenes sin licencia, y no subas originales ajenos a servicios externos sin autorización.

### Preguntas frecuentes

**¿Puedo entregar sin usar la línea de comandos?** Sí, si tu cadena cumple la especificación y los pasos quedan escritos de modo que se repitan.

**¿Y si no tengo imprenta?** Declara la especificación como supuesta y comprueba contra ella.

## Fuentes

- Documentación oficial de Pandoc: respalda las opciones de conversión y metadatos (oficial; verificada: https://pandoc.org/MANUAL.html; consultada el 2026-12-25).
- W3C, especificación EPUB 3 y EPUBCheck: respaldan la estructura y validación del EPUB (oficial; verificada: https://www.w3.org/TR/epub-33/ , https://www.w3.org/publishing/epubcheck/; consultada el 2026-12-25).
- ISO 15930, familia PDF/X: respalda el intercambio de archivos para impresión (oficial; ficha confirmada: https://committee.iso.org/standard/55843.html , https://committee.iso.org/committee/52214/x/catalogue/p/1/u/0/w/0/d/0; consultada el 2026-12-25; contenido no consultado; las fichas respaldan la atribución general).
- W3C, Web Content Accessibility Guidelines: respaldan alternativas, estructura y contraste (oficial; verificada: https://www.w3.org/TR/WCAG22/; consultada el 2026-12-25).
- Documentación de las utilidades de Poppler: respalda la inspección de fuentes e imágenes de un PDF (oficial; ficha confirmada: https://poppler.freedesktop.org/; consultada el 2026-12-25; contenido no consultado; la página confirma el proyecto; las utilidades concretas no se revisaron).
- Robert Bringhurst, The Elements of Typographic Style: respalda decisiones de página y composición (ficha confirmada: https://lccn.loc.gov/2004053913; consultada el 2026-12-25; contenido no consultado).

## Conexiones y siguiente paso

Reúne Elegir herramientas: criterios y flujo de trabajo, Markdown, Pandoc y conversión de formatos, Adobe InDesign, HTML/CSS para EPUB, QA digital y Copias de seguridad y gestión de archivos, y retoma Archivos digitales: EPUB y PDF.

Al producir tu PDF habrás tomado decisiones de letra, interlínea y márgenes quizá por imitación. El bloque siguiente, sobre tipografía, diseño y producción física, comienza con Anatomía de la letra y familias tipográficas y te da razones para cada una de ellas.

---

<div align="center">

**[← Clase 25.28](../../25/28/README.md) · [📘 Bloque 25](../../../partes/25-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.01 (otro bloque) →](../../26/01/README.md)**

[⏮ Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [Bloque 26 ⏭](../../../partes/26-tipografia-diseno-y-produccion-fisica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
