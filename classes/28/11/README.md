<div align="center">

# 📗 Clase 28.11 — JATS XML: fundamentos

**Bloque 28 · Publicación científica y editorial académica · clase 11 de 30**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 28.10](../../28/10/README.md) · [📘 Bloque 28](../../../partes/28-publicacion-cientifica-y-editorial-academica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 28.12 →](../../28/12/README.md)**

[⏮ Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [Bloque 29 ⏭](../../../partes/29-revistas-y-publicaciones-seriadas.md)

</div>

---

**Roles que más usan esta parte:** [Divulgador/a científico](../../../roles/divulgador-cientifico.md) · [Editor/a académico y científico](../../../roles/editor-academico-cientifico.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md)

## Antes de empezar

En las clases anteriores seguiste un manuscrito por la evaluación y la gestión editorial, y viste cómo una plataforma como Open Journal Systems organiza envíos, revisores y decisiones. Ahora el texto ya está aceptado. Llega la pregunta que abre la producción: ¿en qué forma debe guardarse para que de él salgan un PDF, una página web y los datos que necesitan las bases bibliográficas, sin volver a escribirlo tres veces?

El caso conductor es ficticio. Tomasa Quilodrán, investigadora inventada de una universidad regional, ha conseguido que su artículo sobre la vegetación de orilla y el arrastre de sedimento sea aceptado en una revista también inventada, *Cuadernos de Cuencas*. La editora técnica, Ximena Antilef, le explica que la revista quiere publicar el texto en HTML y PDF y depositar los datos en un directorio de revistas. Para eso necesita el artículo marcado en JATS XML. Tomasa nunca ha visto un archivo XML; cree que es «código de programadores».

Vas a ver que no lo es. Vas a aprender a leer y escribir un artículo breve en JATS, a validarlo y a distinguir lo que la validación comprueba de lo que no. Al terminar tendrás un archivo llamado `articulo-breve.xml` y una nota con las decisiones que tomaste al marcarlo.

No necesitas saber programar. Necesitas un editor de texto plano, paciencia con los símbolos de abrir y cerrar y la disposición a pensar en qué es cada cosa en lugar de cómo se ve.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar qué es XML, qué es JATS y qué relación hay entre ambos, sin confundirlos con HTML ni con un programa.
2. Identificar en un artículo las tres zonas principales (cabecera, cuerpo y parte final) y los elementos que van en cada una.
3. Marcar título, autores, afiliaciones, resumen, palabras clave, secciones, una figura, una tabla y varias referencias.
4. Enlazar una llamada de cita con su referencia y una afiliación con su autor mediante identificadores.
5. Distinguir un documento bien formado de un documento válido y explicar qué errores escapan a ambas comprobaciones.
6. Leer un mensaje de error de validación y corregir la causa, no solo el síntoma.
7. Decidir cuándo conviene marcar a mano, con una herramienta o encargarlo, y con qué controles.

## Por qué importa

Una revista no publica solo para que alguien lea en pantalla. Publica para que el artículo pueda encontrarse, citarse, enlazarse, contarse y conservarse. Cada una de esas acciones la realiza, en parte, una máquina. Y una máquina no entiende que la línea grande de arriba es el título ni que las palabras en cursiva de abajo son el nombre de una revista citada. Hay que decírselo.

JATS es la forma acordada de decírselo en el mundo de las revistas. Muchas plataformas, repositorios y servicios de indexación lo aceptan o lo piden, aunque las exigencias de cada uno son distintas y cambian: conviene verificar en la documentación del destino concreto qué versión y qué reglas pide. Quien trabaja en edición académica no necesita convertirse en especialista en XML, pero sí saber leerlo, pedirlo bien y revisar lo que recibe. Si la editorial encarga el marcado a un proveedor y nadie sabe abrir el archivo, los errores llegarán al público y a las bases de datos.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| XML | Etiquetas que nombran cada parte y se anidan sin cruzarse | Permite que un programa recorra el texto sin adivinar |
| JATS | Un vocabulario de etiquetas y reglas para artículos | Permite que editoriales y servicios se entiendan |
| Cabecera | Metadatos de revista y artículo | Es lo que viaja a índices y buscadores |
| Identificadores | Atributos que enlazan una cosa con otra | Permiten saltar de una cita a su referencia |
| Validación | Comparación automática con las reglas | Detecta errores de estructura antes de publicar |

## La idea, paso a paso

### El problema que resuelve el marcado

Imagina que Ximena recibe el artículo de Tomasa en un procesador de texto. El título está en negrita y centrado. Los nombres de las autoras están debajo, separados por comas. Las afiliaciones aparecen con números pequeños. Los subtítulos están en mayúsculas. Todo se entiende mirándolo.

Ahora piensa en lo que necesita un programa que debe enviar ese artículo a un directorio. Necesita saber cuál es el título, sin confundirlo con el nombre de la revista, que también puede estar en negrita. Necesita saber dónde termina el nombre de una persona y empieza el de otra, qué parte es apellido y qué parte nombre de pila, a qué institución pertenece cada quien. La apariencia no le sirve: la negrita no significa «título», solo significa «negrita».

**Marcar** un texto es rodear cada parte con una etiqueta que dice qué es. En lugar de «escribe esto grande», se escribe «esto es el título del artículo». La apariencia se decide después, y puede decidirse de maneras distintas para el PDF, la web o la pantalla de un teléfono.

![Comparación entre describir un título por cómo se ve y describirlo por lo que es, con las consecuencias de cada manera para las máquinas y los formatos](../../../assets/diagramas/clases/28-11-2.svg)

La comparación muestra la diferencia central. A la izquierda, la información sobre qué es cada cosa vive en la cabeza de quien mira. A la derecha, vive en el archivo. La conclusión que sostiene la figura es práctica: cuando la función está escrita, cambiar la apariencia no obliga a tocar el contenido. Deja de valer si alguien marca mal, por ejemplo si pone una frase destacada dentro de la etiqueta de título porque «así sale grande»: el archivo seguirá viéndose bien en una salida y mentirá en todas las demás.

**Contraejemplo.** Alguien guarda el artículo como página web usando las etiquetas de encabezado según el tamaño que quiere ver: el nombre de la sección en nivel tres porque el nivel dos le parecía demasiado grande. La página se ve ordenada. Un lector de pantalla, que anuncia la jerarquía, transmitirá una estructura falsa. El error no se ve, y por eso es peligroso.

### Qué es XML

**XML** (Extensible Markup Language, lenguaje de marcado extensible) es una manera de escribir documentos con etiquetas. No es un programa ni hace nada por sí solo. Es texto plano que sigue unas reglas de forma, definidas por el consorcio de la Web (W3C).

Las reglas básicas son pocas. Un **elemento** tiene una etiqueta de apertura, un contenido y una etiqueta de cierre. Así se ve un apellido:

```xml
<surname>Quilodrán</surname>
```

La apertura es el nombre entre signos de menor y mayor; el cierre lleva además una barra. Entre ambos va el contenido. Un elemento puede no tener contenido; entonces se escribe con la barra al final, como en `<graphic xlink:href="figura1.tif"/>`.

Un elemento puede llevar **atributos**: datos que lo describen, escritos en la etiqueta de apertura como pares de nombre y valor entre comillas.

```xml
<contrib contrib-type="author" corresp="yes">
```

Aquí el elemento dice que se trata de una persona que contribuye; los atributos aclaran que es autora y que es la persona de contacto.

La tercera regla es la más importante: los elementos se **anidan** sin cruzarse. Si abres una sección y dentro abres un párrafo, debes cerrar el párrafo antes de cerrar la sección. Esto es correcto:

```xml
<sec><p>Texto.</p></sec>
```

Y esto no lo es:

```xml
<sec><p>Texto.</sec></p>
```

Cuando un documento respeta estas reglas, se dice que está **bien formado**. Además, debe tener un único elemento raíz que contenga todo lo demás, las mayúsculas y minúsculas importan (`<Title>` y `<title>` son nombres distintos) y algunos caracteres tienen un significado especial. El signo de menor y el ampersand no pueden escribirse tal cual dentro del texto: se escriben como `&lt;` y `&amp;`. Es uno de los tropiezos más frecuentes: un nombre de editorial con «y comercial» rompe el archivo entero.

Un documento mal formado no se puede leer. El programa se detiene en el primer error y no intenta adivinar lo que quisiste decir. Esa severidad, que al principio molesta, es lo que hace fiable el formato: ningún sistema interpretará tu archivo «a su manera».

### Qué añade JATS

XML dice cómo escribir etiquetas, pero no cuáles usar. Tú podrías inventar `<titulo>`, `<Titulo>` o `<nombre-del-texto>`. Cada editorial haría lo suyo y nadie podría intercambiar nada.

**JATS** (Journal Article Tag Suite) es un vocabulario acordado: una lista de elementos y atributos para artículos de revista, con reglas sobre cuál puede ir dentro de cuál. Es una norma de la National Information Standards Organization (NISO), identificada como ANSI/NISO Z39.96. La versión 1.4 fue aprobada en 2024; la documentación técnica de cada elemento la publica la Biblioteca Nacional de Medicina de Estados Unidos. Muchos archivos en uso declaran versiones anteriores, y eso no los vuelve incorrectos: cada archivo debe ser coherente con la versión que declara.

JATS ofrece además varios **juegos de etiquetas** según el propósito. El de archivo e intercambio es el más permisivo, pensado para recibir artículos de muchas fuentes. El de publicación es más estricto y es el habitual para producir artículos nuevos. El de autoría está pensado para escribir desde el origen. La elección tiene consecuencias: un archivo que pasa las reglas del juego permisivo puede no pasar las del juego de publicación. Cuando pidas XML a un proveedor, especifica el juego y la versión.

### Las tres zonas de un artículo

La raíz de un documento JATS es el elemento `article`. Dentro tiene, como piezas principales, `front` (la parte delantera), `body` (el cuerpo) y `back` (la parte final).

![Cinco capas anidadas: el artículo completo contiene la cabecera, el cuerpo y la parte final, y dentro de cada una viven elementos cada vez más pequeños](../../../assets/diagramas/clases/28-11-1.svg)

Las capas muestran el anidamiento desde lo más grande hasta el dato más fino. Lo que sostiene la figura es que cada etiqueta tiene un sitio: un apellido no flota en el archivo, vive dentro de un nombre, que vive dentro de una persona, que vive dentro de un grupo de personas en la cabecera. La figura simplifica: hay otros componentes, como las respuestas o subartículos, y no todos los artículos tienen parte final.

La razón de separar tres zonas es que se usan de manera distinta. La cabecera se extrae para índices y catálogos, a menudo sin el resto. El cuerpo se lee. La parte final alimenta los enlaces entre trabajos. Un sistema puede tomar solo lo que necesita.

### La cabecera: revista y artículo

Dentro de `front` hay dos bloques. `journal-meta` describe la revista: su título, sus ISSN y quién la publica. `article-meta` describe este artículo: identificadores, título, personas, fechas, número, páginas, licencia, resumen y palabras clave.

Este es un fragmento ficticio de la cabecera del artículo de Tomasa, recortado para que se lea:

```xml
<front>
  <journal-meta>
    <journal-title-group>
      <journal-title>Cuadernos de Cuencas</journal-title>
    </journal-title-group>
    <issn publication-format="electronic">0000-0000</issn>
    <publisher><publisher-name>Universidad del ejemplo</publisher-name></publisher>
  </journal-meta>
  <article-meta>
    <article-id pub-id-type="doi">10.0000/ejemplo.001</article-id>
    <title-group>
      <article-title>Vegetación de orilla y arrastre de sedimento
      en un río pequeño</article-title>
    </title-group>
  </article-meta>
</front>
```

El ISSN y el DOI son de relleno: no corresponden a ninguna revista ni artículo reales. En tu trabajo nunca escribas un identificador que parezca verdadero sin serlo; un sistema podría enlazarlo a otra cosa.

Observa que el título de la revista y el del artículo tienen elementos distintos. Esa es la ventaja del marcado: aunque ambos sean cadenas de palabras, nadie puede confundirlos.

### Personas y afiliaciones

Las autoras se marcan en un `contrib-group`, con un `contrib` por persona. Dentro, `name` separa `surname` (apellidos) y `given-names` (nombres). La afiliación se describe en un elemento `aff` con un identificador, y cada persona apunta a él con `xref`.

```xml
<contrib-group>
  <contrib contrib-type="author" corresp="yes">
    <contrib-id contrib-id-type="orcid">https://orcid.org/0000-0000-0000-0000</contrib-id>
    <name>
      <surname>Quilodrán</surname>
      <given-names>Tomasa</given-names>
    </name>
    <xref ref-type="aff" rid="aff1"/>
  </contrib>
</contrib-group>
<aff id="aff1">
  <institution>Universidad del ejemplo</institution>,
  <country country="CL">Chile</country>
</aff>
```

El atributo `id` pone nombre a un elemento; el atributo `rid` de `xref` apunta a ese nombre. Es el mismo mecanismo que usarás para citas, figuras y tablas. El ORCID identifica a la persona de forma persistente; el que aparece arriba es ficticio.

Aquí aparece una decisión con consecuencias humanas. Muchas personas de habla hispana usan dos apellidos. Si quien marca separa mal, «Antilef Huenchumán» puede quedar como nombre de pila «Ximena Antilef» y apellido «Huenchumán», y las citas futuras la nombrarán mal. La máquina no lo sabrá. La regla es preguntar a la persona cómo quiere que se indexe su nombre y marcarlo entero dentro de `surname` cuando corresponda.

**Contraejemplo.** Alguien escribe todo el nombre dentro de un solo elemento de texto libre porque es más rápido. El archivo puede seguir siendo legible para una persona, pero ningún índice podrá ordenar por apellido.

### Resumen, palabras clave, fechas y permisos

El resumen va en `abstract`; si el original tiene apartados (objetivo, método, resultados), cada uno puede ser una `sec` con su `title`. Las palabras clave van en `kwd-group`, una por `kwd`. Si la revista publica resumen en dos lenguas, el segundo suele marcarse como `trans-abstract` con el atributo de idioma correspondiente.

Las fechas de recepción y aceptación van en `history`, y la de publicación en `pub-date`. Se descomponen en día, mes y año, no en una frase. Así ningún sistema confunde el orden de día y mes, que cambia de un país a otro.

La licencia va en `permissions`, con el texto de derechos y un elemento `license` que enlaza la licencia elegida. Sin esa información marcada, un repositorio no sabrá si puede reutilizar el artículo aunque el PDF lo diga en letra pequeña.

### El cuerpo: secciones, párrafos y énfasis

`body` contiene secciones (`sec`), cada una con un `title` y párrafos (`p`). Las subsecciones son `sec` dentro de `sec`. La jerarquía nace del anidamiento, no de un número de nivel.

```xml
<body>
  <sec sec-type="intro" id="s1">
    <title>Introducción</title>
    <p>Las lluvias intensas arrastran suelo hacia el cauce
    <xref ref-type="bibr" rid="r1">[1]</xref>.</p>
  </sec>
  <sec sec-type="methods" id="s2">
    <title>Métodos</title>
    <p>Se midieron <italic>in situ</italic> ocho tramos.</p>
  </sec>
</body>
```

El atributo `sec-type` es opcional y ayuda a reconocer la función de la sección. El elemento `italic` es una concesión a la forma: hay casos, como una expresión en latín o el nombre de una especie, en que la cursiva forma parte del sentido. Úsalo para eso, no para decorar. Si lo que quieres marcar es el nombre científico, JATS ofrece formas más específicas de señalarlo, que conviene consultar en la documentación.

Las listas se marcan con `list` y `list-item`; las notas al pie con `fn`; las fórmulas pueden incluirse en MathML, que describe la estructura matemática, o como imagen con texto alternativo. La primera opción es mejor para accesibilidad y búsqueda, porque la segunda deja la fórmula opaca.

### Figuras y tablas

Una figura se marca con `fig`, que reúne etiqueta, pie, texto alternativo y archivo gráfico.

```xml
<fig id="f1">
  <label>Figura 1</label>
  <caption><p>Sedimento recogido por tramo tras tres lluvias.</p></caption>
  <alt-text>Barras que comparan ocho tramos; los que tienen
  vegetación acumulan menos sedimento.</alt-text>
  <graphic xlink:href="figura1.tif"/>
</fig>
```

El prefijo `xlink:` indica que el atributo pertenece a otro vocabulario, el de los enlaces; debe declararse en la raíz. El texto alternativo describe lo que la figura muestra, para quien no puede verla. No repite el pie: el pie nombra el contenido, el texto alternativo transmite lo que se ve.

Las tablas van en `table-wrap`, con `label`, `caption` y la tabla misma, escrita con filas y celdas y con las celdas de encabezado marcadas como tales. Pegar una tabla como imagen parece ahorrar trabajo y destruye casi todo: no se puede buscar, copiar, ampliar sin perder nitidez ni recorrer con un lector de pantalla.

### La parte final y las referencias

En `back` van agradecimientos (`ack`), declaraciones, apéndices y la lista de referencias (`ref-list`). Cada referencia es un `ref` con un `id`, y dentro se describe de una de dos formas.

`element-citation` contiene solo elementos etiquetados, sin puntuación: el programa que genere la salida pondrá comas y puntos según el estilo. `mixed-citation` conserva el texto de la referencia tal como se verá, con etiquetas alrededor de las partes reconocibles.

```xml
<ref id="r1">
  <element-citation publication-type="journal">
    <person-group person-group-type="author">
      <name><surname>Paredes</surname><given-names>L.</given-names></name>
    </person-group>
    <article-title>Suelo y escorrentía en laderas</article-title>
    <source>Revista Ficticia de Suelos</source>
    <year>2019</year>
    <volume>12</volume>
    <fpage>33</fpage>
    <lpage>41</lpage>
  </element-citation>
</ref>
```

La referencia es inventada. Observa que `source` es el nombre de la revista o del libro y que las páginas inicial y final van separadas. La llamada en el texto, `xref ref-type="bibr" rid="r1"`, se conecta con este `id`. Cuando ambos coinciden, la versión web puede mostrar la referencia al pulsar la cita, y los sistemas pueden vincular el artículo con los trabajos que usa.

La elección entre las dos formas es editorial. La primera deja que el estilo se aplique automáticamente, pero exige que cada dato esté bien identificado. La segunda protege el texto exacto, útil con documentos raros, como un expediente o un informe sin autor claro, que no caben bien en las casillas.

### Lengua y codificación

Dos detalles pequeños causan problemas grandes. El primero es la lengua. El atributo `xml:lang` indica en qué idioma está un elemento y todo lo que contiene, salvo que algo dentro declare otro. Si el artículo de Tomasa está en español, la raíz lo dice; si tiene un resumen en inglés, ese elemento declara inglés. De esa marca dependen la separación silábica de las salidas, la pronunciación de un lector de pantalla y la clasificación en buscadores. Un resumen en inglés marcado como español se leerá en voz alta con fonética española, y nadie que solo mire la pantalla lo advertirá.

El segundo es la codificación: la manera en que cada letra se guarda como números. Guarda el archivo en UTF-8 y decláralo en la primera línea. Si el programa guarda en otra codificación, las tildes y las eñes llegan convertidas en símbolos extraños, y el daño se propaga a todas las salidas y a las bases que copien tus metadatos. Haz una prueba temprana con un nombre que tenga tilde y eñe, y míralo en cada destino antes de marcar el resto del número.

### Bien formado, válido y correcto

Hay tres niveles de calidad que se confunden a menudo.

Un archivo **bien formado** respeta las reglas de XML: etiquetas cerradas, bien anidadas, caracteres especiales escapados.

Un archivo **válido** además respeta las reglas de JATS: usa elementos que existen, en lugares permitidos, con los atributos admitidos. Esas reglas se expresan en un archivo llamado **esquema** o **DTD** (definición de tipo de documento). Un programa validador compara tu artículo con él y enumera las diferencias.

Un archivo **correcto** dice la verdad sobre el artículo. Ningún validador puede comprobarlo. Si marcas el volumen como año, el apellido como nombre o el resumen en inglés como español, el archivo puede ser perfectamente válido.

Además, muchos destinos piden reglas propias sobre el uso de JATS, más estrictas que la norma. Existen recomendaciones de la iniciativa JATS4R para usar ciertos elementos de forma homogénea, y directorios o archivos que aceptan solo ciertas combinaciones. Verifica la guía vigente del destino antes de entregar.

### De un manuscrito a un archivo

![Seis pasos para marcar un artículo breve: inventariar, elegir etiquetas, escribir la cabecera, el cuerpo, las referencias y validar](../../../assets/diagramas/clases/28-11-3.svg)

El flujo propone un orden que evita rehacer trabajo. Primero se inventaría: saber cuántas figuras, tablas, notas y referencias hay permite comprobar al final que no se perdió nada. La cabecera va antes que el cuerpo porque es la que más se reutiliza. La validación precede a la revisión visual porque no tiene sentido leer con cuidado un archivo que no abre. La secuencia deja de valer en revistas que producen XML automáticamente desde una plantilla: allí el inventario y la revisión con ojos siguen siendo necesarios, pero el marcado lo hace la herramienta.

Quien marca puede hacerlo a mano, con un editor XML que sugiere elementos, con un convertidor desde el procesador de texto o mediante un proveedor. A mano se aprende y es viable en un artículo breve. Los convertidores ahorran tiempo si el original usa estilos de forma disciplinada; si los subtítulos son negrita manual, el convertidor no sabrá que son subtítulos. Un proveedor resuelve el volumen, pero no libera a la revista de revisar.

### Límites del marcado

Marcar no mejora un artículo. No corrige un razonamiento débil ni una tabla mal construida. Tampoco garantiza que un índice incluya la revista: eso depende de criterios editoriales que estudiarás más adelante. Y exige mantenimiento: si se corrige una errata en el PDF y no en el XML, habrá dos versiones que dicen cosas distintas.

## Ejemplo guiado

Todo lo que sigue es ficticio. Ximena pide a Tomasa que revise el primer intento de marcado, hecho con prisa por un estudiante. El fragmento es este:

```xml
<sec>
  <title>RESULTADOS</title>
  <p><bold>Figura 1.</bold> Sedimento por tramo</p>
  <p>Los tramos con vegetación retuvieron más suelo (Paredes, 2019) &
  los demás menos.</p>
</section>
```

Hay cuatro problemas distintos. Conviene resolverlos en orden de gravedad.

**Paso 1: que abra.** La sección se abre con `sec` y se cierra con `section`. El documento no está bien formado. Además, el signo `&` suelto también rompe la forma. Se cierra con `sec` y el ampersand se sustituye por la palabra «y», que es además mejor redacción; si hubiera sido parte de un nombre, se escribiría `&amp;`.

**Paso 2: que diga qué es cada cosa.** El pie de la figura está disfrazado de párrafo en negrita. Se convierte en un elemento `fig` con `label`, `caption`, texto alternativo y gráfico. El número deja de ser parte de una frase y pasa a ser la etiqueta de la figura.

**Paso 3: que conecte.** La cita está escrita como texto. Se envuelve en `xref ref-type="bibr" rid="r1"` para que apunte a la referencia correspondiente. Se comprueba que exista un `ref` con `id="r1"` y que sea realmente el trabajo de Paredes de 2019.

**Paso 4: que la forma no viva en el contenido.** El título en mayúsculas se escribe como «Resultados». Si la revista quiere mayúsculas, las aplicará el estilo. Si quedan escritas así, algunos lectores de pantalla pueden deletrearlas y los índices las copiarán tal cual.

El resultado:

```xml
<sec sec-type="results" id="s3">
  <title>Resultados</title>
  <p>Los tramos con vegetación retuvieron más suelo
  <xref ref-type="bibr" rid="r1">(Paredes, 2019)</xref> y los demás,
  menos, como muestra la <xref ref-type="fig" rid="f1">figura 1</xref>.</p>
  <fig id="f1">
    <label>Figura 1</label>
    <caption><p>Sedimento recogido por tramo.</p></caption>
    <alt-text>Barras por tramo; los tramos con vegetación muestran
    valores más bajos.</alt-text>
    <graphic xlink:href="figura1.tif"/>
  </fig>
</sec>
```

Fíjate en una cosa que el validador nunca habría señalado. La frase original decía que los tramos con vegetación «retuvieron más suelo», mientras el diseño de Tomasa mide cuánto sedimento llega al cauce. Puede ser una manera legítima de decirlo o una inferencia que sus datos no miden. Ximena no la cambia: le pregunta. Marcar con atención obliga a leer despacio, y a veces aparecen dudas de contenido que corresponden a la autora.

**El error de validación.** Al validar, el programa responde algo como: «el elemento `fig` no está permitido aquí» en otra parte del archivo, donde el estudiante puso una figura dentro del título de una sección. La tentación es borrar la figura hasta que el mensaje desaparezca. La solución es entender qué se quiso hacer: la figura debe ir después del título, como hermana de los párrafos. Lee el mensaje, ubica la línea, pregunta qué pieza está fuera de sitio y por qué.

## Práctica

**Taller: tu primer artículo en JATS.** Duración orientativa: dos sesiones de noventa minutos.

**Materiales.** Un editor de texto plano (no un procesador de texto) o un editor XML; un artículo breve de tu autoría o inventado, con título, dos autores ficticios, resumen, tres secciones, una figura, una tabla pequeña y tres referencias; la documentación del juego de publicación de JATS; un validador de XML con el esquema correspondiente, instalado o en línea. Si usas un validador en línea, no subas un manuscrito ajeno ni inédito sin permiso: es un envío de datos a un tercero.

**Pasos.**

1. (15 minutos) Haz el inventario en `inventario.md`: cuenta secciones, párrafos, figuras, tablas, notas, citas y referencias.
2. (10 minutos) Crea `articulo-breve.xml` con la declaración XML, la raíz `article` con su versión y las tres zonas vacías. Comprueba que está bien formado antes de seguir.
3. (30 minutos) Completa la cabecera con datos ficticios claramente reconocibles.
4. (40 minutos) Marca el cuerpo, con identificadores para secciones, figura y tabla.
5. (30 minutos) Marca las tres referencias, dos con `element-citation` y una con `mixed-citation`, y enlaza las llamadas.
6. (20 minutos) Valida. Anota cada mensaje de error, su causa y la corrección en `registro-validacion.md`.
7. (25 minutos) Revisa con ojos contra el inventario. Si puedes, abre el archivo con una hoja de estilo o conversor y mira el resultado.
8. (15 minutos) Pide a otra persona que localice, solo mirando el XML, el título, el apellido de la primera autora y la referencia citada en la introducción. Si le cuesta, revisa sangrías y orden.

**Entregables.** `inventario.md`, `articulo-breve.xml`, `registro-validacion.md`.

Cuando algo falle, resiste la tentación de copiar fragmentos hasta que «pase». Cada error que entiendes es uno que no repetirás.

## Ejercicios

**1. Bien formado o no (básico).** Escribe cinco fragmentos: dos correctos y tres con errores distintos (cruce de etiquetas, ampersand suelto, mayúscula inconsistente). Intercámbialos o revísalos al día siguiente. *Criterio de aceptación:* identificas los tres errores y explicas la regla que rompe cada uno. *Pista:* lee cada etiqueta de cierre y busca su pareja hacia arriba.

**2. Función frente a apariencia (básico).** Toma una página de un artículo real y anota diez elementos que distingues por su forma. Para cada uno, escribe qué es y qué elemento JATS podría marcarlo. *Criterio:* ninguna respuesta describe la forma en lugar de la función. *Pista:* pregúntate qué seguiría siendo verdad si todo se imprimiera en la misma letra.

**3. Nombres (intermedio).** Marca cinco nombres inventados de distintas tradiciones, incluidos uno con dos apellidos, uno con partícula y uno con una sola palabra. *Criterio:* cada decisión tiene una justificación y la indicación de qué preguntarías a la persona. *Solución comentada:* no hay una regla universal; los nombres de una sola palabra pueden marcarse con un elemento de nombre de cadena según permita el esquema, y lo decisivo es confirmar con la persona.

**4. Dos referencias difíciles (intermedio).** Marca un capítulo en un libro colectivo y un documento sin autor personal. *Criterio:* el archivo valida y la salida permitiría reconstruir la referencia sin adivinar. *Pista:* en el capítulo, el título del capítulo y el del libro van en elementos distintos, y los compiladores forman otro grupo de personas.

**5. Caza de errores invisibles (avanzado).** Introduce en tu archivo cuatro errores que no rompan la validación (por ejemplo, intercambiar año y volumen). Dáselo a otra persona. *Criterio:* documentas cómo se detectó cada uno o por qué escapó. *Solución comentada:* se detectan comparando con la fuente campo por campo; una salida visual ayuda, pero no muestra los metadatos que no se imprimen.

**6. Encargo a un proveedor (avanzado).** Redacta en media página las especificaciones para encargar el marcado de un número de la revista. *Criterio:* incluye juego de etiquetas, versión, destino, control de calidad, formato de entrega de figuras y quién corrige errores posteriores. *Pista:* escribe lo que te permitiría rechazar una entrega con motivo.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| El archivo no abre | Etiquetas cruzadas o sin cerrar, o un ampersand suelto | Valida con frecuencia mientras escribes, no solo al final |
| El título aparece mal en un índice | Se marcó por apariencia o se duplicó | Marca por función y revisa la cabecera aparte |
| Las citas no enlazan | `rid` e `id` no coinciden | Usa un patrón de identificadores y comprueba cada par |
| Apellidos mal ordenados | Separación automática de nombres | Confirma con cada persona y corrige a mano |
| Tabla ilegible para lectores de pantalla | Insertada como imagen | Marca filas, celdas y encabezados |
| PDF y web dicen cosas distintas | Correcciones hechas en una sola salida | Corrige en el XML y regenera todo |
| Válido pero rechazado por el destino | Se ignoraron sus reglas propias | Lee la guía vigente del destino antes de marcar |

El error más grave es creer que «válido» significa «listo». Un archivo que valida ha demostrado que su forma es admisible, nada más. El segundo en gravedad es corregir solo en la salida: en el apuro de una errata detectada en el PDF, alguien la arregla en la maqueta y el XML queda viejo. Meses después, al regenerar, la errata resucita. La disciplina es simple y cuesta: se corrige en la fuente.

## Autoevaluación

**1. ¿Qué diferencia hay entre XML y JATS?**

<details><summary>Respuesta</summary>

XML define cómo se escriben documentos con etiquetas. JATS es un vocabulario concreto, escrito en XML, que dice qué etiquetas usar para artículos de revista y cómo se pueden combinar.

</details>

**2. ¿Puede un archivo ser válido y estar equivocado?**

<details><summary>Respuesta</summary>

Sí. La validación compara la estructura con las reglas. No sabe si el año es el correcto, si el apellido está bien separado o si el resumen corresponde al artículo.

</details>

**3. ¿Por qué se separan `front`, `body` y `back`?**

<details><summary>Respuesta</summary>

Porque se usan de manera distinta: la cabecera alimenta índices y catálogos, el cuerpo se lee y la parte final permite enlazar el artículo con otros trabajos.

</details>

**4. ¿Cómo se conecta una cita con su referencia?**

<details><summary>Respuesta</summary>

La referencia tiene un atributo `id` y la llamada en el texto es un `xref` cuyo atributo `rid` contiene ese mismo valor, con `ref-type` de tipo bibliográfico.

</details>

**5. ¿Cuándo usarías `mixed-citation` en lugar de `element-citation`?**

<details><summary>Respuesta</summary>

Cuando conviene conservar el texto exacto de la referencia, por ejemplo en documentos atípicos que no encajan bien en campos separados. La contrapartida es que el estilo no se reaplica automáticamente.

</details>

**6. Tu validador dice que un elemento no está permitido. ¿Qué haces?**

<details><summary>Respuesta</summary>

Ubicar la línea, identificar qué función quería cumplir ese elemento y buscar en la documentación dónde puede ir o qué otro elemento corresponde. Borrarlo para que el mensaje desaparezca pierde información.

</details>

**7. ¿Por qué no basta con entregar la tabla como imagen de alta resolución?**

<details><summary>Respuesta</summary>

Porque los datos dejan de ser texto: no se buscan, no se copian, no se recorren con un lector de pantalla y no se adaptan a pantallas pequeñas.

</details>

**8. ¿Qué deberías especificar al encargar el marcado?**

<details><summary>Respuesta</summary>

Juego de etiquetas, versión de la norma, destinos y sus reglas, formato de figuras, criterios de aceptación y responsabilidad sobre correcciones posteriores.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Marcado | markup | Etiquetas que señalan qué es cada parte de un texto |
| XML | Extensible Markup Language | Reglas para escribir documentos con etiquetas anidadas |
| JATS | Journal Article Tag Suite | Vocabulario XML normalizado para artículos de revista |
| Elemento | element | Unidad formada por apertura, contenido y cierre |
| Atributo | attribute | Dato que describe un elemento, escrito en su apertura |
| Bien formado | well-formed | Que respeta las reglas de forma de XML |
| Válido | valid | Que además respeta un esquema o DTD concreto |
| DTD | document type definition | Archivo con las reglas de qué puede ir dónde |
| Metadatos | metadata | Datos que describen la obra: título, personas, fechas, licencia |
| Texto alternativo | alt text | Descripción de una imagen para quien no la ve |

## Evidencia y criterio de aceptación

La evidencia es un **artículo breve marcado en JATS XML y validado con una herramienta**, acompañado del inventario y del registro de validación.

Lista de verificación:

- El archivo está bien formado y valida contra el juego y la versión que declara.
- La cabecera distingue revista y artículo, y los nombres están separados de forma revisada.
- Cada llamada de cita, figura y tabla apunta a un identificador existente.
- La figura tiene etiqueta, pie y texto alternativo; la tabla es texto, no imagen.
- El registro recoge al menos tres errores encontrados, con causa y corrección.
- Los identificadores y nombres ficticios se reconocen como tales.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | No valida, o las partes se marcaron por su apariencia |
| Suficiente | Valida y contiene todas las piezas, con algún dato sin verificar |
| Sólido | Valida, los enlaces funcionan, se revisó contra la fuente y las decisiones están justificadas |

Guarda el archivo: en la clase siguiente lo usarás como origen de un flujo con varias salidas.

## Límites

Esta clase enseña los fundamentos, no el vocabulario completo. JATS tiene muchos más elementos, para subartículos, materiales suplementarios, financiación detallada, roles de contribución y varias lenguas. Ante una duda, la documentación oficial de la versión que uses manda sobre cualquier ejemplo de este texto, incluidos los de arriba, que están recortados y no forman un archivo completo.

Las prácticas varían. Cada destino puede exigir atributos que la norma deja opcionales, y algunas revistas producen XML mediante plantillas o plataformas que ocultan las etiquetas. Los libros usan un vocabulario hermano, BITS, y las ediciones de humanidades suelen preferir TEI.

Si usas un asistente de inteligencia artificial para proponer marcado, trátalo como un borrador: puede inventar elementos que suenan plausibles, omitir datos o completar identificadores que no existen. Valida, compara con la fuente y declara el uso según la política de la revista. No entregues manuscritos inéditos a un servicio sin permiso de quienes los firman.

La accesibilidad no llega sola con el XML. Depende de que el texto alternativo sea útil, las tablas tengan encabezados y las salidas respeten la estructura. Los derechos tampoco se resuelven marcando: declarar una licencia sobre una figura ajena no te da permiso para publicarla. Lo jurídico depende de la ley aplicable y esto no es asesoría legal.

### ¿Tengo que aprender todas las etiquetas?

No. Aprende la estructura, unas pocas decenas de elementos frecuentes y, sobre todo, a buscar el resto en la documentación. Lo que distingue a quien sabe no es la memoria, sino la pregunta correcta: ¿qué es esto?

## Fuentes

- NISO, ANSI/NISO Z39.96-2024, *JATS: Journal Article Tag Suite*, versión 1.4. Respalda la existencia de la norma, su versión y su objeto. (sugerida, no consultada en esta versión)
- National Library of Medicine, *Journal Publishing Tag Library* (documentación de JATS). Respalda los nombres de elementos y atributos; compruébalos en la versión que declares. (sugerida, no consultada en esta versión)
- World Wide Web Consortium, *Extensible Markup Language (XML) 1.0*, recomendación. Respalda las reglas de documento bien formado y de validez. (sugerida, no consultada en esta versión)
- JATS4R (JATS for Reuse), recomendaciones de uso. Respalda la existencia de guías para marcar de forma homogénea. (sugerida, no consultada en esta versión)
- W3C, *Web Content Accessibility Guidelines*. Respalda la necesidad de alternativas textuales y estructura en tablas. (sugerida, no consultada en esta versión)
- ORCID, documentación sobre identificadores de investigadores. Respalda el uso de identificadores persistentes de personas. (sugerida, no consultada en esta versión)

## Conexiones y siguiente paso

Esta clase continúa Plataformas editoriales: OJS y otras, donde viste el recorrido de un envío hasta la publicación. Se conecta con Metadatos, identificadores y descubribilidad, porque la cabecera JATS es un conjunto de metadatos, y con Digital publishing, EPUB y accesibilidad, porque la separación entre estructura y presentación es la misma idea en otro formato. Reaparecerá en Citas, referencias y gestores bibliográficos, cuando organices las fuentes, y en Retractaciones y correcciones, cuando haya que modificar un artículo publicado y marcar su relación con un aviso.

La siguiente clase, Flujo de producción con XML, toma tu archivo y pregunta qué ocurre alrededor de él: de dónde llega, quién lo valida, qué salidas genera y qué se hace cuando aparece un error después de publicar.

---

<div align="center">

**[← Clase 28.10](../../28/10/README.md) · [📘 Bloque 28](../../../partes/28-publicacion-cientifica-y-editorial-academica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 28.12 →](../../28/12/README.md)**

[⏮ Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [Bloque 29 ⏭](../../../partes/29-revistas-y-publicaciones-seriadas.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
