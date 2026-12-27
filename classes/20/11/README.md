<div align="center">

# 📗 Clase 20.11 — Maquetación: mancha, márgenes y retícula

**Bloque 20 · Construcción integral de un libro · clase 11 de 23**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 20.10](../../20/10/README.md) · [📘 Bloque 20](../../../partes/20-construccion-integral-de-un-libro.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 20.12 →](../../20/12/README.md)**

[⏮ Bloque 19](../../../partes/19-correccion-y-edicion-profesional.md) · [Bloque 21 ⏭](../../../partes/21-editorial-tradicional-y-cargos.md)

</div>

---

**Roles que más usan esta parte:** [Autor/a independiente (autopublicado)](../../../roles/autor-independiente.md) · [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Jefe/a de proyectos editoriales](../../../roles/jefe-proyectos-editoriales.md) · [Diseñador/a editorial y maquetador/a](../../../roles/disenador-editorial-maquetador.md) · [Ilustrador/a](../../../roles/ilustrador.md) · [Diseñador/a de cubiertas](../../../roles/disenador-cubiertas.md)

## Antes de empezar

Llegas a esta clase con un manuscrito congelado y con un formato y un papel ya elegidos, o al menos propuestos, como viste en Tamaño, formato y papel. Ahora toca decidir qué pasa dentro de cada página: dónde va el texto, cuánto blanco lo rodea, qué líneas invisibles ordenan los elementos y qué se repite de una página a otra.

El caso que nos acompañará es inventado. Rosa Quintero prepara un libro de crónicas de barrio de unas 45.000 palabras. Lo ha escrito en un procesador de textos con la página que venía por defecto: tamaño carta, márgenes iguales, líneas larguísimas. Quiere convertirlo en un libro de 14 por 21 centímetros. Su primera idea es cambiar el tamaño de página, dejar márgenes mínimos «para que quepa más» y mandar a imprimir. Cuando imprime diez páginas en casa y las dobla por el medio, descubre que las palabras cercanas al lomo se pierden en la curva y que sus pulgares tapan el texto.

Vas a producir un archivo llamado `maqueta-doble-pagina.pdf` con dos páginas enfrentadas compuestas con texto real, acompañado de `medidas-maqueta.md`, donde anotarás formato, márgenes, mancha, cuerpo, interlineado, líneas por página y las razones de cada cifra.

Necesitas un programa que permita definir páginas enfrentadas y márgenes distintos para el lado interior y el exterior. Puede ser un programa de maquetación o un procesador de textos con la opción de márgenes simétricos. Lo que aprendas vale para ambos, porque son decisiones antes que botones.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Definir con tus palabras mancha, márgenes, medianil, retícula y página maestra, y señalarlos en un libro real.
2. Calcular el ancho y el alto de la mancha a partir del formato y de los márgenes.
3. Estimar los caracteres por línea de una composición y ajustar mancha o cuerpo para que la lectura sea cómoda.
4. Asignar a cada margen una función y justificar por qué no son iguales.
5. Fijar un interlineado y un número entero de líneas por página que hagan coincidir las páginas enfrentadas.
6. Elegir una retícula según el tipo de contenido y explicar qué permite y qué impide.
7. Estimar cómo cambia la extensión del libro cuando mueves márgenes, cuerpo o interlineado, sin sacrificar legibilidad a ciegas.

## Por qué importa

Una página mal compuesta rara vez se denuncia como tal. La persona que lee no dice «el margen interior es insuficiente»; dice que el libro cansa, que se abre mal o que no avanza. Deja de leer sin saber por qué. Tu trabajo es anticipar esas molestias con medidas.

Hay además una tensión económica real. Cada página cuesta papel, impresión y peso en el envío. La forma más rápida de ahorrar páginas es apretar: menos margen, menos cuerpo, menos interlineado. Ese ahorro se ve en el presupuesto y el daño no, porque lo sufre alguien que aún no tiene el libro en la mano. Si sabes medir lo que ganas y lo que pierdes, puedes negociar con cifras en lugar de impresiones.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Mancha | Rectángulo donde se compone el texto | Determina cuánto cabe y cuánto aire queda |
| Márgenes | Blanco con una función en cada lado | Permiten sujetar, cortar y encuadernar sin perder texto |
| Longitud de línea | Caracteres que el ojo recorre antes de volver | Afecta a la fatiga y a los saltos de renglón |
| Interlineado | Distancia entre líneas de base | Guía el retorno del ojo y fija las líneas por página |
| Retícula | Red de guías para colocar elementos | Da coherencia cuando hay algo más que párrafos |
| Página maestra | Plantilla con lo que se repite | Evita colocar a mano folios y titulillos, y sus errores |

## La idea, paso a paso

### La unidad de diseño es la doble página

Cuando escribes en una pantalla ves una página sola, centrada, que se desplaza hacia abajo. Un libro impreso no se comporta así. Lo abres y ves dos páginas a la vez: la izquierda, llamada par o verso, y la derecha, llamada impar o recto. Entre ambas está el lomo, donde los pliegos se cosen o se pegan.

Esto tiene dos consecuencias. La primera es que los márgenes izquierdo y derecho dejan de ser la referencia útil. Lo que importa es si un margen es **interior**, pegado al lomo, o **exterior**, junto al borde por donde pasas la página. En la página izquierda el interior está a la derecha; en la derecha, a la izquierda. Los programas suelen llamar a esto márgenes simétricos o páginas enfrentadas.

La segunda consecuencia es que el ojo juzga el conjunto. Dos manchas que no están a la misma altura, o que terminan en líneas distintas, se notan aunque cada página por separado parezca correcta. Por eso vas a diseñar y revisar siempre en parejas.

**Contraejemplo.** Una autora centra el texto en cada página, con dos centímetros a cada lado. En pantalla queda equilibrado. Encuadernado, cada bloque pierde varios milímetros visibles hacia el lomo y el conjunto parece empujado hacia dentro: el blanco central, que debería verse generoso al juntar dos márgenes, se lo traga la curva del papel.

### La mancha

La **mancha**, también llamada caja de texto o caja tipográfica, es el rectángulo donde se coloca el texto principal. No incluye, por lo general, el folio (el número de página) ni el titulillo (el texto repetido en la cabecera, como el título del capítulo), que viven en los márgenes.

Su cálculo es una resta. El ancho de la mancha es el ancho de la página menos el margen interior y menos el exterior. El alto es el alto de la página menos el margen superior y menos el inferior. En una página de 140 por 210 milímetros, con 20 de interior, 16 de exterior, 17 de cabeza y 23 de pie, la mancha mide 104 milímetros de ancho y 170 de alto.

La cifra importa porque de ella depende todo lo demás. El ancho decide cuántas letras caben en una línea. El alto, dividido por el interlineado, decide cuántas líneas caben en una página. Multiplicando ambas cosas obtienes una capacidad aproximada de la página, y dividiendo la extensión del manuscrito entre esa capacidad obtienes una estimación del número de páginas.

Hay una idea que conviene desterrar pronto: la mancha no es «lo que sobra después de los márgenes» ni los márgenes son «lo que sobra alrededor de la mancha». Se ajustan a la vez. Propones un ancho de línea, miras qué márgenes deja, corriges uno y revisas el otro.

### Unidades: milímetros, puntos y picas

En maquetación conviven dos sistemas. El formato y los márgenes suelen expresarse en milímetros o en pulgadas. El cuerpo de la letra y el interlineado se expresan en **puntos**. En la mayoría de los programas actuales, un punto equivale a la setentaidosava parte de una pulgada, es decir, algo más de 0,35 milímetros. Doce puntos forman una **pica**, algo más de 4,2 milímetros.

No necesitas memorizar conversiones, pero sí saber traducir cuando haga falta. Un interlineado de 14 puntos mide unos 4,94 milímetros. En una mancha de 170 milímetros caben entonces 34 líneas y sobra una fracción, porque 170 dividido por 4,94 da algo más de 34. Ese sobrante es la señal para ajustar el margen inferior o superior hasta que la mancha mida un número exacto de líneas.

Ten presente que el cuerpo en puntos no describe el tamaño visible de la letra. Dos fuentes compuestas a 11 puntos pueden verse muy distintas, porque una tiene las minúsculas más altas o las letras más anchas que otra. Por eso las decisiones de cuerpo se toman mirando una prueba impresa de la fuente concreta.

### Longitud de línea

El ojo no se desliza de forma continua por el renglón: avanza a saltos, se detiene y, al llegar al final, vuelve al comienzo de la línea siguiente. Si la línea es muy larga, ese regreso es difícil y puedes caer en el renglón equivocado, releyendo o saltando uno. Si es muy corta, los regresos se multiplican, las palabras se cortan a cada paso y, con texto justificado, aparecen huecos grandes entre palabras.

La tradición tipográfica recomienda, para texto continuo a una columna, un intervalo aproximado de 45 a 75 caracteres por línea contando espacios, con valores en torno a 60 o 70 muy habituales en libros. Es una orientación de oficio, no una ley: cambia con la fuente, la lengua, el interlineado, la edad y la práctica de quien lee y el tipo de texto. Un libro infantil o de letra grande usará líneas más cortas; una obra de consulta a dos columnas también.

Para medirlo no necesitas fórmulas. Compón un párrafo real con la fuente y el cuerpo que pruebas, cuenta los caracteres de cinco líneas completas, incluidos espacios y signos, y divide entre cinco. Evita la última línea del párrafo, que queda incompleta.

Si obtienes 82 caracteres, tienes tres palancas. Puedes estrechar la mancha, con lo que ganas margen; puedes subir el cuerpo, con lo que caben menos letras en el mismo ancho; o puedes elegir una fuente algo más ancha. Las tres afectan al número de páginas de forma distinta, y conviene probarlas en lugar de decidir de memoria.

**Ejemplo.** Rosa compone a 11 puntos en una mancha de 104 milímetros y cuenta una media de 66 caracteres. Está dentro del intervalo y no toca nada. **Contraejemplo:** otra persona, con la misma mancha, baja a 9 puntos para ahorrar páginas y obtiene unos 80 caracteres de letra pequeña. El ahorro se paga dos veces: la letra cuesta más y la línea se alarga.

![Secuencia de seis decisiones de maquetación: formato, cuerpo de prueba, ancho de línea, márgenes, interlineado y páginas maestras, con prueba impresa al final](../../../assets/diagramas/clases/20-11-1.svg)

La figura ordena las decisiones de fuera hacia dentro y termina en una prueba. Fíjate en que el cuerpo de prueba aparece antes de los márgenes: no puedes saber si una mancha es ancha o estrecha sin saber qué letra la va a llenar. La secuencia no es rígida; en la práctica volverás atrás varias veces. Deja de valer cuando el libro no es de lectura continua, por ejemplo un álbum ilustrado, donde la imagen manda y el texto se acomoda.

### Los márgenes y su trabajo

El blanco no es espacio desperdiciado. Cada margen resuelve un problema físico o de lectura, y entenderlo te permite decidir cuánto puedes reducirlo.

El **margen interior**, de lomo o de encuadernación, compensa lo que la curva del libro esconde. En un libro pegado en rústica, que no se abre plano, la pérdida visible es mayor que en uno cosido. Además, cuantas más páginas tiene el libro, más grueso es y más pronunciada la curva. Un folleto grapado de 32 páginas admite un interior moderado; una novela de 600 necesita bastante más. Algunos servicios de impresión fijan un mínimo según el número de páginas; conviene verificarlo y recordar que un mínimo técnico no es una recomendación de comodidad.

El **margen exterior** o de corte recibe los pulgares. También absorbe las pequeñas variaciones de la guillotina: el papel se corta en bloque y la posición real del corte puede desviarse algo de la teórica. Con márgenes muy estrechos, una desviación de un par de milímetros se vuelve evidente.

El **margen superior** o de cabeza separa el texto del borde y suele alojar el titulillo o el folio. El **margen inferior** o de pie acostumbra ser el mayor. Hay una razón óptica: un bloque colocado exactamente en el centro geométrico de la página parece caído. Subirlo un poco lo hace ver asentado.

Los tratados de tipografía recogen proporciones clásicas, deducidas de libros manuscritos e impresos antiguos, en las que los márgenes crecen en este orden: interior, superior, exterior e inferior. Una progresión muy citada es 2, 3, 4 y 6 unidades. Sirve como punto de partida y como explicación del orden, pero produce márgenes muy amplios para un libro económico actual, y en rústica el interior suele necesitar más de lo que esa progresión le da.

![Cuatro cuadrantes, uno por margen: interior, de cabeza, exterior y de pie, con la función que cumple cada uno en el libro encuadernado](../../../assets/diagramas/clases/20-11-2.svg)

La matriz resume la función de cada lado. Úsala como prueba cuando alguien proponga recortar: pregunta qué función se pierde y si hay otra manera de cumplirla. El esquema deja de valer en libros que se abren completamente planos, como los de espiral, donde el lomo ya no esconde nada pero la perforación sí ocupa una franja que hay que respetar.

### El medianil y las columnas

La palabra **medianil** se usa en dos sentidos y conviene preguntar cuál se quiere decir. En el ámbito del diseño de páginas suele nombrar el espacio entre columnas de una retícula, llamado también corondel o calle. En el ámbito de la imposición y la encuadernación puede referirse a la zona central entre dos páginas, la del lomo. En esta clase llamaremos margen interior a lo segundo y medianil al espacio entre columnas.

El medianil entre columnas tiene que ser lo bastante amplio para que el ojo no salte de una columna a otra al leer. Un criterio práctico es que no sea menor que el espacio que separa dos líneas, y en general algo mayor. Si las columnas van justificadas, necesitan más separación visual que si van alineadas a la izquierda con el borde derecho irregular.

### El interlineado y la rejilla de línea base

El **interlineado** es la distancia entre la línea de base de un renglón y la del siguiente. La línea de base es la línea imaginaria sobre la que se apoyan las letras. Un cuerpo de 11 puntos con interlineado de 14 se suele escribir 11/14.

Para texto corrido, un interlineado de alrededor de un 120 a un 140 por ciento del cuerpo es un punto de partida habitual. Las líneas largas y las fuentes de minúsculas altas suelen agradecer más; las líneas cortas admiten menos. Demasiado poco y los renglones se apelmazan; demasiado y el párrafo se deshace en rayas sueltas.

El interlineado tiene otra función: establece una **rejilla de línea base**. Si todas las líneas del libro caen en las mismas posiciones verticales, las páginas enfrentadas terminan a la misma altura y el texto de una cara no se transparenta entre los renglones de la otra con tanta evidencia, porque coincide con ellos. Esa coincidencia entre anverso y reverso se llama **registro**, y se nota especialmente con papel fino.

La rejilla exige disciplina con lo que no es texto corrido. Un título, una cita o una nota con otro interlineado deben ocupar, sumando sus espacios, un múltiplo del interlineado base, para que el párrafo siguiente vuelva a caer en la rejilla. Si un título ocupa 25 puntos en una rejilla de 14, faltan 3 para completar dos líneas; se añaden como espacio.

### Líneas por página, viudas y huérfanas

Con la mancha y el interlineado obtienes las líneas por página. En el caso de Rosa, 170 milímetros y 14 puntos dan 34 líneas completas. Ajusta la mancha a ese número exacto: 34 líneas de 4,94 milímetros son unos 168, y los 2 milímetros restantes pasan al margen inferior.

Al repartir párrafos entre páginas aparecen dos accidentes. Una **línea viuda** y una **línea huérfana** son renglones de un párrafo separados de sus compañeros al principio o al final de una columna o página. La terminología no es uniforme entre manuales y programas, que a veces intercambian los nombres, así que describe lo que ves: «última línea del párrafo sola arriba» o «primera línea sola abajo». Lo primero suele considerarse más molesto, sobre todo si la línea es corta.

Se corrige ajustando el texto, con autorización de quien lo escribió, abriendo o cerrando muy ligeramente el espaciado de un párrafo cercano, o aceptando que ambas páginas de una doble terminen con una línea de más o de menos. Lo que no conviene es cambiar el interlineado de una sola página.

### La retícula

La **retícula** es una red de líneas guía, invisibles en el resultado, que determina dónde pueden empezar y terminar los elementos. En su forma más sencilla, la de una novela, es la propia mancha más la rejilla de línea base. No hay que complicarla.

Cuando el libro mezcla texto, imágenes, pies, recuadros y notas, una retícula con más divisiones evita que cada página se improvise. Una solución frecuente es dividir el ancho en una columna principal para el texto y una columna lateral estrecha para pies de figura, notas breves o avisos. Otra es la retícula modular, que divide la página en celdas de columnas y filas, de modo que una imagen puede ocupar una, dos o cuatro celdas sin inventar medidas nuevas.

![Comparación entre retícula de una columna, retícula de columna principal con columna lateral y retícula modular, con el tipo de libro que sirve cada una](../../../assets/diagramas/clases/20-11-3.svg)

La comparación muestra que la retícula se elige por el contenido. Más divisiones dan más posibilidades y también más maneras de desordenar. Para un libro de crónicas como el de Rosa, una columna es suficiente. Si decidiera incluir un mapa por capítulo, bastaría con fijar que el mapa ocupa el ancho de la mancha y un alto de un número entero de líneas. La comparación deja de valer cuando la página se diseña como composición única, como en muchos libros de arte, donde la retícula puede existir pero se rompe a propósito.

### Páginas maestras

Una **página maestra** es una plantilla que se aplica a las páginas del documento. Contiene lo que se repite: la posición de la mancha, el folio, el titulillo, alguna línea o elemento fijo. Cuando cambias la maestra, cambian todas las páginas que la usan.

Un libro sencillo suele necesitar al menos tres. La de texto corrido, con folio y titulillo en las dos caras. La de apertura de capítulo, normalmente sin titulillo, con el texto empezando más abajo y a veces con el folio al pie. Y una en blanco, sin nada, para las páginas que quedan vacías cuando un capítulo debe empezar en impar. Una página en blanco con titulillo y número parece un error de impresión.

En un procesador de textos, la misma idea se implementa con secciones, encabezados distintos para páginas pares e impares y primera página diferente. Funciona, pero es más frágil: revisa cada apertura de capítulo al final.

### Justificado o alineado a un lado

El texto **justificado** alinea ambos bordes; para conseguirlo, el programa varía el espacio entre palabras y divide palabras con guion. El texto **alineado a la izquierda** o en bandera mantiene el espacio uniforme y deja el borde derecho irregular.

El justificado es la convención dominante en libros de texto continuo en español y funciona bien con líneas de longitud suficiente, división silábica activada en el idioma correcto y revisión de los resultados. Sus fallos son los ríos, huecos que se encadenan verticalmente, las líneas muy abiertas y los guiones en muchas líneas seguidas. La bandera evita esos huecos, se adapta mejor a columnas estrechas y puede facilitar la lectura a algunas personas, pero exige vigilar que el borde derecho no forme figuras llamativas.

### Cuántas páginas saldrá

Antes de cerrar la maqueta, estima la extensión. Compón diez páginas de texto real y corrido, cuenta las palabras que contienen y calcula la media por página. Divide las palabras del manuscrito entre esa media. Añade las páginas preliminares, las aperturas de capítulo, que pierden parte de su capacidad, las blancas y los finales.

Si Rosa obtiene 310 palabras por página, sus 45.000 palabras ocupan unas 145 páginas de texto. Con preliminares, doce aperturas y algunas blancas, el libro puede rondar las 165. Como los libros se imprimen en pliegos, el total final suele ajustarse a un múltiplo que depende del sistema de impresión; pregunta a la imprenta cuál aplica.

Esta estimación permite comparar alternativas con números. Ensanchar la mancha cuatro milímetros quizá ahorre seis páginas; bajar medio punto, otras ocho. Solo entonces puedes decidir si ese ahorro compensa lo que se pierde.

### Quién decide y qué se entrega

En una editorial, la maqueta suele responder a un diseño de colección ya definido: formato, fuente y márgenes vienen dados para que los libros formen familia. Quien escribe opina sobre casos concretos, como la colocación de un poema o de una tabla, no sobre la mancha. En autopublicación, decides tú o contratas a alguien. En los dos casos, la forma de comunicar una objeción es la misma: señalar la página, describir el problema y decir qué consecuencia tiene para quien lee. «En las páginas 30 y 31 el final de línea se mete en el lomo» se puede resolver; «se ve raro» obliga a adivinar.

## Ejemplo guiado

Acompañemos a Rosa, personaje ficticio, desde su archivo en tamaño carta hasta una doble página defendible.

### Paso 1: el punto de partida

Su documento usa márgenes de 25 milímetros iguales, fuente a 12 puntos e interlineado de 1,5 del programa. Al cambiar solo el tamaño de página a 140 por 210 quedan una mancha de 90 por 160 milímetros, unos 27 renglones y líneas de unos 50 caracteres. El libro se dispara en páginas y el aspecto es el de un trabajo escolar. No hay equilibrio entre lados porque ningún lado tiene función.

### Paso 2: fuente y cuerpo

Elige una fuente de texto con cursiva verdadera y buena cobertura de acentos, comillas angulares y raya. Compone el primer párrafo de su crónica, escrito así en el borrador:

> La panadería de la esquina abre antes que el sol. Don Efraín, que no existe fuera de estas páginas, saca las bandejas sin mirar, porque sus manos saben dónde quema el hierro y dónde no.

Imprime el párrafo a 10, 10,5 y 11 puntos, recorta las tiras y las lee a la distancia en que leería un libro, con luz de tarde. El 10 le exige esfuerzo; el 11 le resulta cómodo. Apunta la decisión y la razón.

### Paso 3: márgenes provisionales

Prueba interior 18, exterior 16, cabeza 16 y pie 22. La mancha mide 106 por 172. Cuenta caracteres en cinco líneas y obtiene una media de 68. Está dentro de lo que buscaba.

### Paso 4: prueba física

Imprime ocho páginas a doble cara, al cien por cien, sin ajustar a la hoja, las recorta a 140 por 210 y las sujeta con dos pinzas en el lomo para simular la encuadernación. Observa que el final de las líneas izquierdas se acerca demasiado a la curva. Sube el interior a 20 y deja el exterior en 16. La mancha baja a 104 milímetros y la media a 66 caracteres.

### Paso 5: rejilla y líneas

Fija 11/14. Ajusta la cabeza a 17 y el pie a 25, de modo que la mancha mide 168 milímetros, 34 líneas exactas. Activa en el programa la rejilla de línea base con ese valor.

### Paso 6: páginas maestras

Crea la maestra de texto, con el título del libro en el titulillo izquierdo, el de la crónica en el derecho y el folio en el margen exterior. Crea la de apertura, sin titulillo, con el texto a partir de la línea diez y el folio al pie. Crea la blanca.

### Antes y después

Antes: una página que parecía un informe, con líneas cortas, mucho aire entre renglones y márgenes idénticos. Después: una doble página donde las dos manchas empiezan y terminan a la misma altura, el texto no se hunde en el lomo y los pulgares tienen sitio. La estimación pasa de unas 230 páginas a unas 165. El ahorro no vino de apretar sino de abandonar un interlineado y un cuerpo pensados para otra cosa.

En `medidas-maqueta.md`, Rosa escribe también lo que no sabe: el mínimo de margen interior que exige su imprenta y el múltiplo de páginas. Los marca como pendientes, con responsable y fecha.

## Práctica

**Materiales:** tres capítulos o fragmentos de tu texto, un programa que admita páginas enfrentadas, impresora, regla, tijeras, dos pinzas y tres libros impresos de formato parecido al tuyo. **Tiempo estimado:** dos horas y media.

1. **Medir libros (30 minutos).** En cada libro, mide con la regla los cuatro márgenes, el ancho y alto de la mancha y cuenta líneas por página y caracteres por línea. Anótalo en una tabla en `medidas-maqueta.md`.
2. **Probar cuerpos (20 minutos).** Compón un mismo párrafo real en tres cuerpos, imprímelo y elige uno por escrito.
3. **Definir la página (30 minutos).** Crea el documento con tu formato, páginas enfrentadas, márgenes provisionales, interlineado y rejilla.
4. **Contar y corregir (20 minutos).** Calcula caracteres por línea. Ajusta si sale fuera de lo que buscas y registra el antes y el después.
5. **Prueba física (30 minutos).** Imprime al cien por cien ocho páginas a doble cara, recorta, sujeta el lomo y lee dos de ellas completas. Anota qué molesta.
6. **Maestras y entrega (20 minutos).** Crea las tres páginas maestras y exporta una doble página como `maqueta-doble-pagina.pdf`.

Si no puedes imprimir a doble cara, imprime por separado y pega las hojas espalda con espalda. Lo importante es juzgar a tamaño real: la pantalla, con su ampliación variable, engaña sobre el tamaño de la letra y del blanco.

## Ejercicios

### Ejercicio 1: la resta

Una página mide 150 por 230 milímetros, con interior 22, exterior 18, cabeza 18 y pie 26. Calcula la mancha.

**Criterio de aceptación:** ancho y alto correctos, con la operación escrita.

**Solución comentada:** el ancho es 150 menos 40, 110 milímetros; el alto, 230 menos 44, 186 milímetros.

### Ejercicio 2: líneas exactas

Con esa mancha y un interlineado de 14 puntos (unos 4,94 milímetros), indica cuántas líneas completas caben y qué harías con el sobrante.

**Criterio de aceptación:** número entero de líneas y una decisión sobre los márgenes.

**Pista:** divide 186 entre 4,94 y descarta la fracción. Obtienes 37 líneas, que ocupan cerca de 183 milímetros; los 3 sobrantes pueden pasar al pie.

### Ejercicio 3: diagnóstico de una línea larga

Una composición da 85 caracteres por línea. Propón tres cambios distintos y di qué efecto tiene cada uno sobre el número de páginas.

**Criterio de aceptación:** tres palancas diferentes, cada una con su consecuencia.

**Solución comentada:** estrechar la mancha alarga el libro; subir el cuerpo también, y obliga a revisar el interlineado; pasar a dos columnas puede mantener la extensión, pero cambia el carácter del libro y solo conviene si el contenido lo pide.

### Ejercicio 4: márgenes para dos libros

Propón márgenes relativos para un cuaderno grapado de 24 páginas y para una novela en rústica de 500. Justifica las diferencias.

**Criterio de aceptación:** el margen interior de la novela es mayor y la explicación menciona el grosor o la apertura.

**Pista:** piensa en cuánto se curva cada uno al abrirlo.

### Ejercicio 5: el recorte

Te piden reducir el libro de 208 a 192 páginas. Escribe una respuesta con dos alternativas, sus efectos sobre la lectura y lo que necesitas probar antes de aceptar.

**Criterio de aceptación:** las alternativas tienen cifras o una forma de obtenerlas, y ninguna promete que el cambio no se notará sin haberlo probado.

**Solución comentada:** una alternativa puede ensanchar la mancha reduciendo cabeza y pie, sin tocar el interior; otra, cambiar a una fuente más estrecha al mismo cuerpo aparente. Ambas requieren componer un capítulo, contar palabras por página y leer la prueba. También cabe revisar blancas y aperturas, que a veces dan las páginas sin afectar a la línea.

### Ejercicio 6: retícula para un recetario

Dibuja la retícula de un recetario con foto, lista de ingredientes y pasos, y explica dónde va cada pieza.

**Criterio de aceptación:** las tres piezas tienen posiciones repetibles y la retícula resuelve una receta larga y una corta.

**Pista:** una columna estrecha para ingredientes y una ancha para pasos; decide qué ocurre si los pasos no caben en una página.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| El texto se hunde en el lomo | Márgenes iguales o interior mínimo | Márgenes distintos en páginas enfrentadas y prueba plegada |
| Las páginas enfrentadas no terminan a la par | Interlineados mezclados sin rejilla | Fijar rejilla y sumar espacios en múltiplos |
| Líneas de 90 caracteres | Mancha heredada de un formato grande | Recalcular ancho y cuerpo para el formato final |
| Huecos grandes entre palabras | Justificado en columna estrecha o sin división | Activar división en español, ensanchar o usar bandera |
| Número y titulillo en una página vacía | Una sola página maestra | Crear maestra en blanco y aplicarla |
| Impresión con márgenes distintos a los diseñados | Se imprimió «ajustando a la página» | Imprimir al cien por cien y medir con regla |
| Folios colocados a mano que se descuadran | No se usó numeración automática | Folio en la maestra con campo automático |

El error más costoso es diseñar sin imprimir. La pantalla permite ampliar hasta que cualquier letra parezca grande y no muestra la curva del lomo. Diez páginas impresas y recortadas cuestan muy poco comparadas con una tirada.

El segundo es empezar a ajustar saltos de página antes de fijar la mancha. Si después cambias un margen, todo ese trabajo se pierde. Primero el esquema, después el texto completo y al final los retoques línea a línea.

## Autoevaluación

1. ¿Qué diferencia hay entre margen izquierdo y margen interior?

<details><summary>Respuesta</summary>

El izquierdo es una posición en la hoja; el interior es el lado pegado al lomo, que está a la derecha en las páginas pares y a la izquierda en las impares. En un libro encuadernado importa el segundo.

</details>

2. ¿Qué elementos quedan normalmente fuera de la mancha?

<details><summary>Respuesta</summary>

El folio y el titulillo, que se sitúan en los márgenes. Las notas al pie, en cambio, suelen ocupar la parte inferior de la mancha.

</details>

3. ¿Por qué una línea demasiado larga cansa?

<details><summary>Respuesta</summary>

Porque el regreso del ojo al comienzo del renglón siguiente es largo y es fácil saltar o repetir una línea. Más interlineado lo alivia, pero no lo resuelve del todo.

</details>

4. ¿Por qué el pie suele ser mayor que la cabeza?

<details><summary>Respuesta</summary>

Porque un bloque centrado de forma geométrica parece caído, y porque los pulgares a menudo sujetan por abajo. Es una convención con motivo óptico y práctico, no una obligación.

</details>

5. ¿Qué es el registro y qué lo favorece?

<details><summary>Respuesta</summary>

La coincidencia de las líneas de una cara con las del reverso. La favorece una rejilla de línea base común a todo el libro.

</details>

6. ¿Cuándo tiene sentido una retícula modular?

<details><summary>Respuesta</summary>

Cuando hay muchas piezas de tamaños distintos que deben combinarse de forma repetible, como en manuales ilustrados o recetarios. En texto continuo suele sobrar.

</details>

7. ¿Cómo estimas las páginas de un libro antes de maquetarlo entero?

<details><summary>Respuesta</summary>

Compones una muestra de texto real con el esquema elegido, calculas palabras por página, divides el total y añades preliminares, aperturas, blancas y finales.

</details>

8. ¿Por qué no sirve el cuerpo en puntos para comparar dos fuentes?

<details><summary>Respuesta</summary>

Porque el punto mide una caja de referencia, no la altura visible de las minúsculas ni el ancho de las letras, que varían de una fuente a otra.

</details>

9. ¿Qué harías antes de aceptar un mínimo de margen que indica una plataforma como tu margen definitivo?

<details><summary>Respuesta</summary>

Probarlo impreso y plegado. Un mínimo dice lo que la producción tolera, no lo que resulta cómodo. Además conviene verificar que la cifra esté vigente.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Mancha | type area | Rectángulo de la página donde se compone el texto principal |
| Margen interior | inside margin | Blanco entre la mancha y el lomo |
| Medianil | gutter | Espacio entre columnas; en otros contextos, zona central junto al lomo |
| Retícula | grid | Red de guías que ordena la posición de los elementos |
| Rejilla de línea base | baseline grid | Posiciones verticales comunes para todos los renglones |
| Interlineado | leading | Distancia entre líneas de base consecutivas |
| Página maestra | master page | Plantilla con los elementos que se repiten |
| Folio | folio | Número de página |
| Titulillo | running head | Texto repetido en la cabecera de las páginas |
| Páginas enfrentadas | spread | Par de páginas visibles con el libro abierto |
| Caracteres por línea | measure | Longitud del renglón contada en signos y espacios |

## Evidencia y criterio de aceptación

**Artefacto:** `maqueta-doble-pagina.pdf`, con dos páginas enfrentadas de texto real a tamaño final, y `medidas-maqueta.md`.

Lista de verificación:

- El formato coincide con la ficha técnica elegida.
- Los cuatro márgenes están anotados y el interior difiere del exterior.
- Constan ancho y alto de la mancha, con la resta visible.
- Hay cuerpo, interlineado, líneas por página y media de caracteres por línea.
- Las dos manchas empiezan y terminan a la misma altura.
- Se hizo una prueba impresa al cien por cien y se registró lo observado.
- Los datos pendientes de imprenta están marcados como tales.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Márgenes sin medir o iguales por inercia, texto de relleno y sin prueba impresa |
| Suficiente | Medidas completas y coherentes, con una razón para cada margen |
| Sólido | Además compara al menos dos alternativas con cifras, documenta correcciones tras la prueba y estima la extensión |

## Límites

Esta clase cubre la composición de libros de texto continuo y da una primera idea para libros con imágenes. No enseña el manejo de un programa concreto, ni la composición de libros infantiles ilustrados, partituras, libros de texto escolar o escrituras de derecha a izquierda o verticales, que tienen reglas propias.

Las cifras de longitud de línea, interlineado y proporciones de márgenes son orientaciones de oficio. Varían según la tradición editorial, la fuente, el público y el presupuesto. Los requisitos de margen, sangrado y múltiplo de páginas de imprentas y plataformas cambian; consulta la especificación vigente de quien vaya a producir.

### Accesibilidad

Una maqueta cómoda para muchas personas puede no serlo para quien tiene baja visión o dificultades de lectura. La edición en letra grande, la versión digital con texto adaptable y el audio son complementos, no sustitutos de una página cuidada. No existe una fuente única que resuelva todas las dificultades.

### Uso de IA

Un asistente puede ayudarte a calcular manchas, convertir unidades o redactar la justificación. No puede ver tu prueba impresa ni conocer los requisitos actuales de tu imprenta. Verifica las cuentas y registra el uso en tu declaración de uso de IA.

### Derechos y ética

Puedes medir libros publicados y aprender de sus proporciones. No copies su diseño de colección como si fuera tuyo ni reproduzcas sus páginas. Las fuentes tipográficas tienen licencia: comprueba que la tuya permite el uso que harás.

## Fuentes

- Robert Bringhurst, *The Elements of Typographic Style*. Qué respalda: longitud de línea, proporciones de página y márgenes, interlineado. (ficha confirmada: http://catalogue.bnf.fr/ark:/12148/cb42459814j; consultada el 2026-12-25; contenido no consultado)
- Jan Tschichold, *The Form of the Book*. Qué respalda: proporciones clásicas de página y mancha. (ficha confirmada: https://d-nb.info/943938848; consultada el 2026-12-25; contenido no consultado)
- Josef Müller-Brockmann, *Grid Systems in Graphic Design*. Qué respalda: construcción y uso de retículas. (ficha confirmada: https://d-nb.info/957897014; consultada el 2026-12-25; contenido no consultado)
- Jorge de Buen Unna, *Manual de diseño editorial*. Qué respalda: caja tipográfica, márgenes y composición en español. (ficha confirmada: http://catalogue.bnf.fr/ark:/12148/cb48618821x; consultada el 2026-12-25; contenido no consultado)
- José Martínez de Sousa, *Manual de edición y autoedición*. Qué respalda: terminología de la página y de la compaginación. (ficha confirmada: https://www.goodreads.com/book/show/2998903; consultada el 2026-12-25; contenido no consultado)
- Ellen Lupton, *Thinking with Type*. Qué respalda: introducción a retícula, alineación y espaciado. (ficha confirmada: https://d-nb.info/984867341; consultada el 2026-12-25; contenido no consultado)

## Conexiones y siguiente paso

Esta clase continúa Tamaño, formato y papel: el formato allí elegido es el marco de todo lo que has calculado. Influye en Índice, tabla de contenido y paginación, porque los números de página solo son estables cuando la mancha lo es, y en Bibliografía, glosario y apéndices, que a menudo usan otra composición dentro del mismo esquema. Las páginas maestras reaparecerán en Originales para imprenta: PDF/X y en el Proyecto: maqueta completa de un libro.

Ya sabes dónde va el texto. Falta decidir cómo se distingue un título de un párrafo, una cita de una nota y un apartado de otro. Eso es Jerarquía tipográfica interior, donde convertirás tu doble página en un sistema de estilos.

---

<div align="center">

**[← Clase 20.10](../../20/10/README.md) · [📘 Bloque 20](../../../partes/20-construccion-integral-de-un-libro.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 20.12 →](../../20/12/README.md)**

[⏮ Bloque 19](../../../partes/19-correccion-y-edicion-profesional.md) · [Bloque 21 ⏭](../../../partes/21-editorial-tradicional-y-cargos.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
