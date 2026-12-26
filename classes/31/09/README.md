<div align="center">

# 📗 Clase 31.09 — Tipografía multilingüe y codificación Unicode

**Bloque 31 · Localización, traducción e internacionalización · clase 9 de 20**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 31.08](../../31/08/README.md) · [📘 Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 31.10 →](../../31/10/README.md)**

[⏮ Bloque 30](../../../partes/30-bibliotecologia-catalogacion-y-preservacion.md) · [Bloque 32 ⏭](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md)

</div>

---

**Roles que más usan esta parte:** [Traductor/a literario](../../../roles/traductor-literario.md) · [Gerente de derechos y licencias](../../../roles/gerente-derechos-licencias.md) · [Asesor/a de propiedad intelectual](../../../roles/asesor-propiedad-intelectual.md)

## Antes de empezar

La clase Localización de libros: más allá de traducir preguntaba qué cambia cuando el libro viaja. Ahora miramos algo que se ve enseguida cuando falla: las letras. Traes de los bloques de tipografía las nociones de fuente y composición y de Digital publishing, EPUB y accesibilidad la idea de que un libro digital es un conjunto de archivos con estructura. Aquí unimos ambas con la codificación de caracteres. No necesitas programar; verás, como ayuda opcional, unas pocas líneas para inspeccionar texto.

El caso conductor es el de Ana Fuentes, personaje inventado, que maqueta una antología con poemas en español, polaco, turco, vietnamita, griego y ruso. En su ordenador todo se ve bien. En la prueba impresa, los nombres polacos tienen letras cambiadas, el vietnamita muestra cuadros vacíos y en el título turco la «i» mayúscula ha perdido el punto. Cada fallo tiene una causa distinta y una solución distinta. Aprenderás a separarlas.

Vas a producir `prueba-multilingue.md` y un archivo de texto de prueba: caracteres de seis idiomas, con las fuentes verificadas y los fallos corregidos, documentados.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar la diferencia entre carácter, punto de código, codificación, glifo y fuente.
2. Diagnosticar cuadros vacíos, caracteres corruptos, marcas mal colocadas y formas equivocadas.
3. Guardar y transportar texto multilingüe en UTF-8 sin pérdidas.
4. Reconocer la normalización Unicode y sus efectos en búsquedas y comparaciones.
5. Comprobar la cobertura de una fuente, sus licencias y su incrustación.
6. Indicar el idioma de cada fragmento en el documento.
7. Construir y registrar una prueba multilingüe antes de producir.

## Por qué importa

Un nombre mal escrito es una falta de respeto y, a veces, un error de identidad. Un libro que muestra cuadros en el título se percibe como descuidado aunque el contenido sea excelente. Y los fallos de codificación pueden quedar escondidos en los metadatos, donde nadie los ve hasta que un catálogo los muestra mal.

La causa del problema casi nunca es «la fuente» sin más. Puede estar en cómo se guardó el archivo, en cómo se importó, en el programa de maquetación o en el dispositivo del lector. Saber dónde mirar ahorra horas.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Unicode | Un número por carácter, igual en todas partes | Permite intercambiar texto sin adivinar |
| Codificación | Cómo se escriben los números en bytes | Si se lee mal, aparecen letras raras |
| Fuente | Conjunto de dibujos disponibles | Sin glifo, cuadros vacíos |
| Idioma marcado | Ayuda a elegir formas y reglas | Evita formas de otra lengua y errores de mayúsculas |
| Normalización | Unifica formas equivalentes | Evita búsquedas y coincidencias fallidas |

## La idea, paso a paso

### Carácter, punto de código, glifo y fuente

Un **carácter** es una unidad abstracta de texto: la letra «a», un signo de interrogación, un ideograma. No tiene forma fija. La «a» de una fuente con remates y la de una sin ellos son el mismo carácter.

**Unicode** es un estándar que asigna a cada carácter un número, llamado **punto de código**, que se escribe con la forma U+ seguido de dígitos hexadecimales. La «a» latina minúscula es U+0061; la «é», U+00E9; el signo de apertura de interrogación español, U+00BF; la raya, U+2014. La versión 18.0 del estándar, publicada en septiembre de 2026 según la página oficial consultada, es la más reciente; las versiones nuevas añaden caracteres, de modo que los dispositivos pueden tardar en mostrarlos.

Un **glifo** es el dibujo concreto con que se muestra un carácter. Una **fuente** es un conjunto de glifos más las reglas para colocarlos. Cuando una fuente no tiene el glifo de un carácter, el programa busca otra o muestra un cuadro vacío, a veces llamado «tofu» por su forma.

Un carácter puede mostrarse con varios glifos: en árabe, las letras cambian de forma según su posición en la palabra; en tipografía latina, dos letras pueden unirse en una **ligadura**, un solo glifo para «fi». El texto guardado sigue siendo dos caracteres. Por eso buscar funciona aunque el ojo vea una sola forma.

![Secuencia de cinco etapas desde el código de un carácter guardado en bytes hasta el dibujo que aparece en pantalla o papel](../../../assets/diagramas/clases/31-09-1.svg)

La cadena muestra que entre el número guardado y lo que lees hay cuatro pasos. La conclusión es que un fallo visible puede nacer en cualquiera de ellos. Deja de valer como secuencia simple en escrituras complejas, donde el motor de texto reordena y combina de formas que no corresponden uno a uno con los caracteres.

### Codificación: cómo se guardan los números

Un archivo no guarda «letras», guarda bytes. La **codificación de caracteres** es la regla que dice qué bytes representan qué puntos de código. **UTF-8** es la más usada hoy para texto en la red y en muchos formatos de publicación: representa los caracteres del inglés básico con un byte y los demás con dos, tres o cuatro.

El problema aparece cuando un programa escribe con una codificación y otro lee con otra. El resultado son secuencias de letras absurdas en lugar de acentos: una palabra con tilde se convierte en dos caracteres extraños. No es un problema de la fuente; cambiar de tipografía no arregla nada. Y si guardas el archivo ya corrupto, la corrupción queda escrita.

Cómo evitarlo: acuerda UTF-8 como formato de intercambio; al importar un archivo de texto, elige expresamente la codificación; revisa de inmediato los primeros nombres con diacríticos; y no edites copias dudosas. Si aparece texto corrupto, vuelve a la fuente original en lugar de corregir a mano letra por letra, porque se escaparán casos.

**Contraejemplo.** Alguien cambia la fuente de un párrafo para «arreglar» los acentos raros. La fuente no interpreta bytes; los caracteres erróneos ya están en el texto y se dibujan con cualquier tipografía.

### Caracteres parecidos que no son el mismo

Unicode contiene letras de distintas escrituras que se ven casi iguales. La «a» latina y la «а» cirílica son caracteres distintos, igual que la «o» y la «о». El signo de interrogación griego tiene la forma de un punto y coma latino. Un texto copiado de una fuente mezclada puede contener letras cirílicas en medio de una palabra española: se ve bien, pero la búsqueda falla, el corrector se confunde y un lector de pantalla puede leer mal.

También hay **caracteres invisibles** que afectan al texto: el espacio de no separación, que impide cortar entre una cifra y su unidad; el espacio de ancho cero; los unidores y no unidores, necesarios en algunas escrituras; y las marcas de dirección que verás en la siguiente clase. Un invisible mal puesto produce saltos de línea raros o palabras que no se encuentran. Activa la vista de caracteres ocultos en tu programa al revisar.

### Marcas combinantes y normalización

Muchas letras con diacríticos pueden guardarse de dos maneras. Como un solo carácter **precompuesto** o como una letra base seguida de una **marca combinante**. La «é» puede ser U+00E9 o la secuencia U+0065 más U+0301.

![Comparación entre una letra acentuada precompuesta como un solo punto de código y la misma letra formada por base y marca combinante](../../../assets/diagramas/clases/31-09-2.svg)

La comparación muestra dos secuencias que se ven idénticas y se guardan distinto. Sostiene que comparar texto byte a byte puede fallar aunque dos personas «vean» lo mismo. Deja de valer en escrituras que no tienen forma precompuesta para una combinación: entonces solo existe la versión con marcas.

La **normalización** convierte el texto a una forma coherente. Las más citadas son **NFC**, que compone lo que puede, y **NFD**, que descompone. Para publicación e intercambio se suele recomendar NFC, pero lo esencial es que todo el proyecto use la misma y que las herramientas de búsqueda y de comparación trabajen sobre texto normalizado. Nombres de autores en catálogos o índices con formas distintas generan entradas duplicadas.

Las escrituras que combinan varias marcas, como el vietnamita, la devanagari o el árabe, dependen además de que la fuente sepa **posicionarlas**. Si la fuente no tiene las reglas necesarias, las marcas se amontonan o se desplazan, aunque los caracteres estén bien.

### Mayúsculas y reglas según idioma

Las mayúsculas no son universales. En turco y azerí existen dos «i»: una con punto y otra sin punto, cada una con su mayúscula. La «i» con punto tiene como mayúscula «İ»; la «ı» sin punto, «I». Un programa que ignora el idioma convierte «i» en «I» y cambia la palabra. Ese es el fallo del título turco de Ana.

Otras reglas que dependen del idioma: la partición de palabras, el orden alfabético, los espacios antes de ciertos signos en francés, las formas de las comillas. Todo ello se gobierna, en buena parte, indicando el **idioma** del texto. En HTML y en EPUB se usa el atributo de idioma con etiquetas como «es», «tr», «pl», «vi», «el» o «ru», según el estándar de etiquetas de idioma conocido como BCP 47. Puedes marcar el documento entero y los fragmentos en otra lengua. También ayuda a los lectores de pantalla a pronunciar.

En las escrituras que comparten puntos de código, como los ideogramas usados en chino, japonés y coreano, el idioma marcado ayuda a elegir la forma regional correcta del carácter. Lo verás en la clase sobre escrituras CJK.

### Fuentes: cobertura, reglas y licencias

Antes de elegir una fuente comprueba tres cosas.

La **cobertura**: si incluye los caracteres que necesitas. No basta con «admite griego»: comprueba las letras concretas, incluidas las mayúsculas con diacríticos, los signos de puntuación propios, las cifras y los símbolos. El vietnamita exige muchas combinaciones que una fuente «latina» puede no tener.

Las **reglas**: si posiciona marcas y forma ligaduras. Muchas fuentes modernas usan funciones OpenType, pero el programa de maquetación también tiene que aplicarlas; algunos necesitan un motor de composición específico para ciertas escrituras.

La **licencia**: si permite usarla en impreso, incrustarla en un PDF o en un EPUB y distribuirla. Hay familias libres, como las Noto, impulsadas por Google para cubrir muchas escrituras, y fuentes comerciales con condiciones distintas. Lee la licencia vigente; no la supongas. Un EPUB con fuente incrustada la distribuye junto al libro.

Una sola familia para todo es cómoda, pero no siempre posible ni bonita. Combinar fuentes exige cuidar la altura de las minúsculas, el peso y el color de la página para que un fragmento no salte.

### Qué pasa en EPUB y en otros dispositivos

En un libro digital no controlas la pantalla del lector. El dispositivo puede sustituir la fuente, ignorar la incrustada o dejar que el usuario elija otra. Prueba en varios dispositivos y aplicaciones. Incluye fuentes cuando los caracteres lo exijan y la licencia lo permita, declara el idioma y no uses imágenes en lugar de texto para «asegurar» el aspecto: se pierde la búsqueda, la ampliación y la accesibilidad.

En PDF, comprueba que las fuentes estén **incrustadas**. Puedes verlo en las propiedades del documento del lector de PDF o con herramientas como pdffonts, de las utilidades Poppler. Un PDF sin fuentes incrustadas puede verse distinto en otra máquina o en la imprenta.

### Importar, copiar y pegar

Muchos errores entran en el traslado. Al copiar desde un PDF se pueden perder marcas o cambiar el orden. Al pegar desde una página web pueden entrar caracteres invisibles o letras de otra escritura. La regla: usa el archivo de origen, no el PDF, y revisa una muestra de los casos delicados tras cada importación. Haz la revisión en el archivo maquetado, no en el de partida.

### Un registro de caracteres del proyecto

Conviene llevar una lista, breve pero viva, de los caracteres poco habituales que aparecen en el libro: cada uno con su punto de código, la lengua o el nombre en que se usa y el lugar donde aparece. No hace falta incluir las letras corrientes. Con esa lista la diseñadora puede comprobar la fuente antes de maquetar, la correctora sabe qué mirar y una reedición no vuelve a empezar desde cero. Si más tarde se cambia de tipografía, basta repasar la lista contra la nueva fuente para ver qué se perdería, en lugar de releer el libro entero buscando cuadros vacíos.

### El teclado y la entrada de datos

Si el equipo debe escribir en otra lengua, instala la distribución de teclado correcta en lugar de fabricar letras con trucos. Escribir un apóstrofo recto donde va uno tipográfico, o una letra de otra escritura porque se parece, deja fallos ocultos. Documenta qué distribución se usó y quién revisa.

### Ordenar y buscar en varias lenguas

El orden alfabético no es el mismo en todas partes. Algunas lenguas colocan letras con diacríticos como letras independientes al final del alfabeto; otras las ordenan junto a la letra base. Si un índice o un catálogo ordena por número de punto de código, las mayúsculas, las acentuadas y las de otras escrituras aparecen en lugares inesperados. Las herramientas serias ofrecen un orden según el idioma, basado en reglas de intercalación; elige la lengua del índice, que normalmente es la del libro, y revisa a mano las entradas dudosas.

Buscar plantea la cuestión inversa. Un lector que escribe «Lodz» sin marcas puede esperar encontrar «Łódź». Algunos buscadores ignoran diacríticos y otros no. Si el índice digital o el catálogo dependen de la búsqueda, comprueba qué hace el sistema antes de decidir si incluir formas alternativas. Las formas alternativas ayudan a encontrar, pero no sustituyen a la forma correcta del nombre.

### Metadatos y catálogos

Los títulos y nombres en los metadatos también necesitan los caracteres correctos. Un sistema antiguo puede rechazar o transformar ciertos caracteres. Comprueba lo que muestra la tienda o el catálogo después de enviar los datos y guarda una forma transliterada solo cuando el sistema lo exija, sin sustituir la forma original.

### El español también puede fallar

Es fácil pensar que estos problemas solo afectan a otras lenguas. El español usa letras y signos que se pierden con la misma facilidad: la «ñ», las vocales con tilde, la diéresis de «pingüino», los signos de apertura de interrogación y exclamación, la raya de diálogo y las comillas angulares. Un sistema antiguo puede convertir «año» en otra cosa, y en un título la pérdida de la virgulilla cambia la palabra por completo. Un texto de diálogo con guion corto en lugar de raya se ve mal y además se comporta de otra manera al partir líneas.

También se confunden signos parecidos: el guion, la semirraya, la raya y el signo menos son caracteres distintos, con usos distintos; la comilla recta y la tipográfica; el apóstrofo y la comilla simple; el signo de grado y la «o» volada o el ordinal. Elegir el carácter correcto es parte de la ortotipografía que viste en los bloques de corrección, y la búsqueda por punto de código permite encontrar los intrusos que el ojo perdona.

Incluye siempre el español en tu prueba multilingüe, con mayúsculas acentuadas. Muchas fuentes decorativas cubren mal las mayúsculas con tilde, y un título en mayúsculas es justo donde la falta se ve más. Si la cubierta usa una fuente distinta del interior, pruébala aparte con el título y el nombre de la autora.

### Elegir fuentes pensando en el conjunto

Cuando un libro reúne varias escrituras, la elección de fuentes es una decisión de diseño y no solo de cobertura. Una familia que incluya varias escrituras con criterio común suele producir páginas más armónicas que la suma de fuentes elegidas por separado. Aun así, comprueba cada una con texto real y en cuerpo de lectura, no en una línea grande de muestra.

Mira tres cosas. El tamaño aparente, porque dos fuentes del mismo cuerpo pueden verse de distinto tamaño. El peso, porque un fragmento más oscuro atrae la mirada como si fuera un énfasis. Y la altura de línea, porque las escrituras con marcas arriba y abajo necesitan más aire. Ajustar uno de esos tres valores por escritura es normal y debe quedar escrito en las especificaciones, para que no se pierda en la siguiente reimpresión.

No olvides el costo: una familia amplia puede requerir una licencia distinta para impreso, web o libro electrónico. Anota en el registro el nombre de la familia, la versión, la licencia y la fecha de consulta.

### Cuando varias personas escriben el mismo libro

En una antología, un diccionario o una obra colectiva, cada colaborador puede usar un teclado, un sistema y unas costumbres distintas. Antes de recibir textos conviene enviar instrucciones cortas: formato de archivo, codificación, fuentes permitidas si las hay, cómo escribir los caracteres especiales y a quién avisar si falta alguno. Pide también que no se inserten símbolos como imágenes ni se improvisen con tipografías decorativas, que muchas veces solo cambian el aspecto de una letra normal y se rompen al cambiar la fuente.

Al recibirlos, comprueba cada archivo con la misma lista de casos difíciles y unifica la normalización antes de unirlos. Es mucho más barato corregir un archivo al entrar que buscar un problema repartido por un libro ya maquetado. Guarda los originales sin tocar y trabaja sobre copias, para poder volver atrás si una conversión daña algo.

### Ligaduras, búsqueda y texto extraíble

Las ligaduras son útiles para la estética, pero producen sorpresas cuando el texto sale de la página. En un PDF bien construido, la búsqueda de una palabra con «fi» encuentra las dos letras aunque se hayan dibujado como un glifo, porque el archivo conserva la correspondencia entre glifos y caracteres. Cuando esa correspondencia falta o está mal, al copiar del PDF salen huecos o símbolos, y el lector de pantalla puede leer mal. La comprobación es sencilla: copia un párrafo del PDF final y pégalo en un editor de texto. Si el resultado no coincide con el original, hay que revisar la fuente o los ajustes de exportación.

Las ligaduras también dependen del idioma. Lo que en un texto en inglés es una unión elegante puede alterar una distinción en otra lengua. Por eso, el idioma marcado importa también para las funciones de la fuente, y conviene mirar las ligaduras automáticas en fragmentos en otras lenguas antes de dejarlas activadas.

### Partición de palabras y saltos de línea

Cada idioma divide las palabras de una manera. En español las reglas de la separación silábica no coinciden con las del inglés ni con las del alemán. Si un programa aplica el diccionario de partición equivocado, corta mal las palabras extranjeras o, peor, las españolas en un libro configurado en otra lengua. Declara el idioma para que se use el diccionario correcto y revisa los finales de línea, sobre todo en columnas estrechas.

Los nombres propios extranjeros no suelen dividirse bien con reglas ajenas. Márcalos para que no se partan, o revisa a mano. Lo mismo ocurre con cifras acompañadas de unidades y con iniciales: un espacio de no separación evita que «10» quede en una línea y «km» en la siguiente. Recuerda que en un libro digital la línea se rompe donde decida el dispositivo, así que lo que importa es indicar qué debe permanecer junto y no forzar saltos manuales.

### El texto entre formatos

Un libro suele pasar por varios programas: el autor escribe en un procesador, la editorial corrige, alguien convierte a XML o HTML, el maquetador importa y luego se exporta a PDF y EPUB. Cada paso es una oportunidad de perder marcas. Cuando se convierte de un formato a otro, comprueba no solo que el texto «se ve bien», sino que conserva el idioma de los fragmentos, las marcas combinantes, los espacios especiales y los signos. Algunas conversiones sustituyen comillas tipográficas por rectas o eliminan caracteres invisibles necesarios.

La forma de controlar esto es elegir un punto de referencia, por ejemplo el archivo maestro, y comparar tras cada conversión una muestra con los casos difíciles de la prueba. Guarda una lista de esos casos y repítela siempre. Así la verificación no depende de que alguien recuerde qué mirar.

### Caracteres nuevos y dispositivos antiguos

Unicode incorpora caracteres con cada versión. Un carácter muy reciente puede no existir todavía en la fuente del lector ni en su sistema, aunque sea válido en el estándar. Antes de usar símbolos nuevos en un libro que circulará en muchos dispositivos, considera incrustar una fuente que los incluya o describirlos de otra manera. Lo mismo vale para emojis: su aspecto cambia entre plataformas, y su significado puede leerse distinto según el diseño de cada una.

Para escrituras poco representadas, la cobertura de las fuentes puede ser limitada o de calidad desigual. Si tu libro las usa, busca a una persona que las lea para valorar el diseño, no solo la presencia de los glifos. Que un signo exista no garantiza que sea legible o que respete las convenciones de su comunidad.

### El proceso de revisión con hablantes

La prueba técnica detecta cuadros y letras raras. No detecta que un nombre esté escrito con el diacrítico equivocado, que sea una palabra distinta y válida. Para eso hace falta alguien que conozca la lengua o la persona nombrada. Pide revisiones concretas: «¿Son correctos estos seis nombres y estos dos títulos?». Entrega el texto maquetado, porque los errores de colocación solo se ven así.

Cuando no haya quien revise, contrasta con fuentes de autoridad: la página oficial de la institución, el catálogo de una biblioteca nacional, la obra original. Anota la fuente. No «corrijas» un nombre por tu intuición: en muchas lenguas una tilde o un punto cambia el nombre de otra persona.

### La prueba multilingüe

Una **prueba** es un texto corto que reúne lo difícil de cada idioma. Debe incluir pares mínimos que distingan caracteres, mayúsculas y minúsculas, cifras, signos y palabras con varias marcas. Se compone con la fuente y el programa definitivos, se exporta a los formatos finales y se revisa en destino. Cada fallo se anota: síntoma, causa, corrección.

![Cuatro cuadrantes que relacionan cuadros vacíos, letras raras, acentos desplazados y formas equivocadas con la capa que falla](../../../assets/diagramas/clases/31-09-3.svg)

El cuadro cruza cuatro síntomas con la capa que suele fallar. La conclusión es que el síntoma orienta la búsqueda: cuadros vacíos apuntan a cobertura, letras absurdas a codificación. Deja de valer cuando hay más de un fallo a la vez, algo común, y entonces conviene aislar un carácter y probarlo en un documento vacío.

### Método de aislamiento

Ante un fallo, reduce. Copia solo la palabra afectada a un documento nuevo. Comprueba sus puntos de código. Prueba otra fuente que sepas que cubre el carácter. Si con ella aparece bien, el fallo era de cobertura o de reglas. Si sigue mal, mira la codificación y el motor. Así cambias una sola cosa cada vez y sabes cuál fue la causa.

## Ejemplo guiado

### Caso 1: los tres fallos de Ana

**Fallo 1, polaco.** Un nombre como «Łucja» aparece con otras letras. Ana mira los puntos de código: en el archivo hay una «&#195;» seguida de símbolos. Diagnóstico: el texto se importó como si fuera otra codificación. Solución: volver al archivo original, importarlo como UTF-8 y comprobar varios nombres.

**Fallo 2, vietnamita.** Cuadros vacíos. Ana copia la palabra «Việt» a un documento nuevo con una fuente amplia: se ve bien. La fuente del libro no tiene la letra con dos marcas. Solución: elegir una familia con cobertura completa del vietnamita, comprobar las licencias y el aspecto junto al resto del texto.

**Fallo 3, turco.** «İstanbul» en el título se convirtió en «Istanbul» al aplicar mayúsculas automáticas sin idioma. Solución: marcar el idioma como turco en ese fragmento y revisar; donde el programa no aplique la regla, escribir la mayúscula correcta en el texto y no forzar la transformación.

**Antes y después.** Antes, tres errores distintos que parecían «la fuente está mal». Después, una tabla de tres causas y tres correcciones, con una prueba repetida.

### Caso 2: inspeccionar un texto

Con unas líneas de Python se pueden listar los puntos de código de una palabra, útil cuando dos textos que se ven iguales no coinciden.

```python
import unicodedata

for c in "Zoe\u0308":
    print(f"U+{ord(c):04X}", unicodedata.name(c, "?"))

print(unicodedata.normalize("NFC", "Zoe\u0308") == "Zo\u00eb")
```

El primer bucle muestra que la última letra son dos puntos de código: la «e» y la diéresis combinante. La comparación final, tras normalizar a NFC, devuelve verdadero. No necesitas este código para publicar, pero ver la secuencia resuelve discusiones que a simple vista no tienen respuesta.

### Caso 3: el índice de autores

En el índice de la antología ficticia, un nombre aparece dos veces, una como «Zoë» y otra con la misma apariencia pero en entradas separadas. Ana comprueba los puntos de código: una entrada usa la «ë» precompuesta y la otra «e» seguida de diéresis combinante, porque los textos venían de dos archivos distintos. El orden alfabético y la agrupación automática las trataron como diferentes.

La solución tiene tres pasos: normalizar el proyecto completo a NFC, regenerar el índice y añadir a la prueba la comprobación de entradas duplicadas. Además, revisa los metadatos, porque el mismo desajuste habría creado dos registros de la misma autora en un catálogo. Un fallo que parecía estético era, en realidad, un problema de datos. Observa que la causa solo se ve al mirar la secuencia y no la pantalla.

## Práctica

### Taller: prueba de seis idiomas

**Materiales.** Un procesador o programa de maquetación, dos o tres fuentes con licencia conocida, un visor de PDF y, si quieres, Python.

**Tiempo.** Unas tres horas.

1. **Texto de prueba (30 min).** Para seis idiomas, por ejemplo español, polaco, turco, vietnamita, griego y ruso, escribe líneas con letras difíciles, mayúsculas, signos y cifras. Copia de fuentes fiables y anota de dónde.
2. **Codificación (15 min).** Guarda en UTF-8 y ábrelo en otro programa para comprobar.
3. **Cobertura (40 min).** Compón con la fuente candidata y marca cada carácter que falle.
4. **Idioma (20 min).** Marca cada línea con su idioma y prueba mayúsculas automáticas y partición.
5. **Exportación (30 min).** Exporta a PDF y, si puedes, a EPUB; comprueba fuentes incrustadas.
6. **Dispositivos (20 min).** Ábrelo en dos lectores distintos.
7. **Registro (25 min).** Tabla de fallos, causa, corrección y verificación.

**Entregables.** `prueba-multilingue.md` con el registro y las licencias, y el texto de prueba. No distribuyas fuentes comerciales sin permiso.

## Ejercicios

### 1. Nombra la capa

Ante cuatro síntomas inventados (cuadros, letras absurdas, acentos flotantes, mayúscula equivocada), di qué capa falla.

**Criterio de aceptación:** una causa probable y una comprobación por síntoma. **Pista:** recorre la figura de la matriz.

### 2. Dos formas de una palabra

Crea con una marca combinante una palabra igual a otra precompuesta y busca una en la otra.

**Criterio:** explicas por qué la búsqueda falla o no. **Solución comentada:** depende de que el buscador normalice.

### 3. Licencia

Lee la licencia de una fuente y responde si puedes incrustarla en un EPUB.

**Criterio:** citas la condición y su fecha de consulta. **Pista:** distingue uso, incrustación y redistribución.

### 4. Letras intrusas

Introduce una «о» cirílica en una palabra española y descubre cómo detectarla.

**Criterio:** describes un método de detección. **Solución:** listar puntos de código o usar búsqueda por rango de escritura.

### 5. Cobertura mínima

Para un libro de recetas con nombres en polaco y turco, escribe la lista de caracteres que tu fuente debe tener.

**Criterio:** incluye mayúsculas y signos. **Pista:** no olvides las comillas y las cifras.

### 6. Marcas de idioma

Escribe en HTML un párrafo en español con una cita en griego y marca los idiomas.

**Criterio:** el atributo de idioma está en el documento y en el fragmento. **Pista:** los códigos son «es» y «el».

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Letras absurdas en lugar de acentos | Codificación leída mal | Volver al original e importar como UTF-8 |
| Cuadros vacíos | Fuente sin glifo | Cambiar o añadir fuente con cobertura |
| Palabra que no se encuentra | Formas de normalización distintas | Normalizar el proyecto |
| «İ» convertida en «I» | Mayúsculas sin idioma | Marcar turco y revisar |
| PDF distinto en otro equipo | Fuentes sin incrustar | Incrustar y comprobar |
| Letras de otra escritura | Copia de fuentes mezcladas | Revisar puntos de código |

El sexto es engañoso porque nada se ve mal. Aparece cuando alguien busca una palabra y no la encuentra, o cuando un lector de pantalla la pronuncia de forma extraña. La revisión por puntos de código es la única forma segura de detectarlo.

El primero es el más destructivo cuando se guarda el archivo corrupto y se descarta el original. Conserva siempre las versiones de partida.

El quinto suele descubrirse en la imprenta, cuando cambiar cuesta caro. Incluir la comprobación de incrustación en la lista de entrega lo evita.

## Autoevaluación

Antes de abrir cada respuesta, piensa en qué comprobarías en tu propio archivo y con qué herramienta. Si no sabrías ver los puntos de código, la incrustación de fuentes o el idioma marcado, vuelve al método de aislamiento y practícalo con una sola palabra: es la habilidad que más se repite en el resto del bloque.

**1. ¿Qué diferencia hay entre carácter y glifo?**

<details><summary>Respuesta</summary>

El carácter es la unidad abstracta de texto; el glifo, el dibujo que lo muestra. Un carácter puede tener varios glifos.

</details>

**2. ¿Por qué cambiar de fuente no arregla una codificación errónea?**

<details><summary>Respuesta</summary>

Porque los caracteres equivocados ya están en el texto; la fuente solo dibuja lo que le dan.

</details>

**3. ¿Qué es la normalización y por qué importa?**

<details><summary>Respuesta</summary>

La conversión a una forma coherente de secuencias equivalentes; sin ella, búsquedas y comparaciones pueden fallar.

</details>

**4. ¿Qué ocurre con la «i» en turco?**

<details><summary>Respuesta</summary>

Hay dos letras, con y sin punto, con mayúsculas propias; un programa sin idioma puede cambiarlas.

</details>

**5. ¿Qué compruebas de una fuente antes de usarla?**

<details><summary>Respuesta</summary>

Cobertura de caracteres, reglas de colocación y licencia para el uso y la distribución previstos.

</details>

**6. ¿Cómo aíslas un fallo?**

<details><summary>Respuesta</summary>

Copias la palabra a un documento vacío, miras los puntos de código y cambias una sola cosa cada vez.

</details>

**7. ¿Por qué no usar imágenes para texto multilingüe en un EPUB?**

<details><summary>Respuesta</summary>

Se pierden búsqueda, ampliación, reflujo y accesibilidad.

</details>

**8. ¿Qué indica el idioma marcado?**

<details><summary>Respuesta</summary>

Reglas de mayúsculas, partición, pronunciación y, a veces, forma de los glifos.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Carácter | character | Unidad abstracta de texto. |
| Punto de código | code point | Número asignado por Unicode a un carácter. |
| Codificación | character encoding | Regla para representar caracteres en bytes. |
| Glifo | glyph | Dibujo concreto de un carácter. |
| Fuente | font | Conjunto de glifos y reglas. |
| Marca combinante | combining mark | Carácter que se superpone a otro. |
| Normalización | normalization | Unificación de secuencias equivalentes. |
| Incrustación | embedding | Inclusión de la fuente en el archivo. |
| Etiqueta de idioma | language tag | Código que declara la lengua de un texto. |

## Evidencia y criterio de aceptación

La evidencia es una prueba de un archivo con caracteres de seis idiomas, fuentes verificadas y fallos corregidos.

Lista de verificación:

- Seis idiomas con casos difíciles, incluidas mayúsculas y signos.
- Archivo en UTF-8 comprobado en dos programas.
- Fuentes con cobertura y licencia anotadas.
- Idiomas marcados.
- Exportaciones revisadas en destino.
- Registro de cada fallo con causa y corrección.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Cobertura | No se prueban casos difíciles | Seis idiomas revisados | Incluye normalización e invisibles |
| Diagnóstico | Ensayo y error | Causa por capa | Método de aislamiento documentado |
| Entrega | Sin licencias | Fuentes y exportación verificadas | Probado en dispositivos y catálogo |

## Límites

La clase no enseña diseño de fuentes ni las reglas completas de cada escritura; las de derecha a izquierda y CJK tienen clases propias. No sustituye la revisión de una persona nativa: una fuente puede mostrar todos los glifos y el texto seguir mal escrito. Los nombres de funciones y menús cambian entre programas y versiones.

Sobre inteligencia artificial: puede generar texto de prueba con errores o caracteres mezclados; verifica y no la uses como fuente de cómo se escribe. Sobre derechos: las fuentes tienen licencias; respétalas. Sobre accesibilidad: declara idiomas y usa texto real para que lectores de pantalla funcionen. Sobre ética: escribir bien los nombres es parte del respeto a las personas.

### ¿Basta con una fuente que «tenga todo»?

No existe una que cubra con igual calidad cada escritura. Comprueba siempre los casos concretos.

### ¿Puedo convertir el texto a curvas para que nunca falle?

En una cubierta puede ser una solución puntual, con la fuente licenciada para ello, porque el texto queda como dibujo. En el interior no: se pierden la búsqueda, la corrección y la accesibilidad, y el archivo se vuelve pesado. Además, convertir no corrige un carácter equivocado; solo lo fija.

### ¿Debo declarar el idioma también en el impreso?

Sí. Aunque el lector no vea el atributo, el programa de maquetación lo usa para partir palabras, aplicar mayúsculas y elegir formas; además suele pasar al PDF y ayuda a los lectores de pantalla.

### ¿Qué hago si el autor entrega un archivo con caracteres raros?

Pide el original más temprano posible y, si es posible, que te lo exporte en UTF-8. No adivines qué quería escribir: compara con su versión y confirma los nombres uno por uno.

### ¿Por qué el mismo archivo se ve distinto en el móvil?

El dispositivo puede usar otra fuente o motor de texto. Prueba en destino.

## Fuentes

- Consorcio Unicode, *The Unicode Standard*, versión 18.0. Qué respalda: la asignación de puntos de código y la versión más reciente. https://www.unicode.org/versions/Unicode18.0.0/ (oficial, consultada el 2026-12-26).
- Consorcio Unicode, *Unicode Standard Annex #15, Unicode Normalization Forms*. Qué respalda: las formas NFC y NFD (sugerida, no consultada en esta versión).
- IETF, BCP 47, *Tags for Identifying Languages*. Qué respalda: las etiquetas de idioma (sugerida, no consultada en esta versión).
- W3C, materiales de internacionalización sobre declaración de idioma y codificación. Qué respalda: el uso de UTF-8 y del atributo de idioma en documentos web (sugerida, no consultada en esta versión).
- Robert Bringhurst, *The Elements of Typographic Style*. Qué respalda: criterios de combinación y composición tipográfica (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Esta clase se apoya en el bloque de Tipografía, diseño y producción física y en Digital publishing, EPUB y accesibilidad. Los idiomas marcados reaparecen en Escrituras de derecha a izquierda (RTL), en Escrituras CJK y en Idiomas con alfabetos no latinos.

El siguiente paso es Escrituras de derecha a izquierda (RTL). Allí los caracteres correctos no bastan: también importa el orden en que se muestran y de qué lado se abre el libro.

---

<div align="center">

**[← Clase 31.08](../../31/08/README.md) · [📘 Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 31.10 →](../../31/10/README.md)**

[⏮ Bloque 30](../../../partes/30-bibliotecologia-catalogacion-y-preservacion.md) · [Bloque 32 ⏭](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
