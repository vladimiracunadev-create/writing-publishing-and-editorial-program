<div align="center">

# 📗 Clase 20.12 — Jerarquía tipográfica interior

**Bloque 20 · Construcción integral de un libro · clase 12 de 23**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 20.11](../../20/11/README.md) · [📘 Bloque 20](../../../partes/20-construccion-integral-de-un-libro.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 20.13 →](../../20/13/README.md)**

[⏮ Bloque 19](../../../partes/19-correccion-y-edicion-profesional.md) · [Bloque 21 ⏭](../../../partes/21-editorial-tradicional-y-cargos.md)

</div>

---

**Roles que más usan esta parte:** [Autor/a independiente (autopublicado)](../../../roles/autor-independiente.md) · [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Jefe/a de proyectos editoriales](../../../roles/jefe-proyectos-editoriales.md) · [Diseñador/a editorial y maquetador/a](../../../roles/disenador-editorial-maquetador.md) · [Ilustrador/a](../../../roles/ilustrador.md) · [Diseñador/a de cubiertas](../../../roles/disenador-cubiertas.md)

## Antes de empezar

Tienes ya una doble página con su mancha, sus márgenes, su cuerpo de texto y su interlineado, como hiciste en Maquetación: mancha, márgenes y retícula. Ese esquema resuelve el texto corrido. Pero un libro no es solo párrafos iguales: hay títulos, apartados, citas, notas, pies de figura, listas, folios y titulillos. Ahora vas a decidir cómo se ve cada uno y, sobre todo, por qué se ve así.

El caso de esta clase es inventado. Tomás Ferrer ha escrito una guía sobre huertos en balcones. Su manuscrito tiene capítulos, apartados, subapartados, recuadros de aviso, listas de materiales, citas de un cuaderno de campo y pies de foto. En su archivo, cada título está formateado a mano: unos en negrita de 16, otros en negrita de 14 subrayada, algunos en mayúsculas. Cuando su amiga Lucía lo hojea, le pregunta si «Riego en verano» es un capítulo o una parte de «Plantas de sombra». Tomás tarda en contestar porque él tampoco lo ve claro.

Vas a producir `estilos.md`, una hoja de estilos tipográficos con los parámetros de cada nivel, y `capitulo-muestra.pdf`, un capítulo compuesto aplicando exclusivamente esos estilos.

Necesitas un programa que permita crear estilos de párrafo y de carácter. Lo tienen los programas de maquetación y los procesadores de texto habituales.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Inventariar los elementos de un libro y clasificarlos por su función lógica.
2. Distinguir jerarquía lógica de apariencia visual y hacer que la segunda refleje la primera.
3. Elegir qué recurso usar para diferenciar un nivel: espacio, posición, cuerpo, peso, cursiva, versalitas o sangría.
4. Definir el estilo del texto base y derivar de él los demás con diferencias mínimas y suficientes.
5. Crear y aplicar estilos de párrafo y de carácter, y heredar unos de otros.
6. Detectar incoherencias de jerarquía en un capítulo maquetado y corregirlas en el estilo, no en el párrafo.

## Por qué importa

La jerarquía tipográfica es un mapa. Antes de leer una sola frase, quien abre el libro percibe dónde empieza algo, qué depende de qué y qué puede saltarse. Si el mapa es confuso, la persona se desorienta aunque el texto sea excelente. Y quien consulta un manual para resolver un problema concreto depende casi por completo de ese mapa.

Además, los estilos no son solo apariencia. Cuando marcas un párrafo como «Título 2», el archivo registra que es un título de segundo nivel. Con esa información el programa genera la tabla de contenido, los titulillos automáticos, los marcadores del PDF y la navegación de la versión digital. Un título que solo parece título porque está en negrita grande no existe para ninguna de esas funciones.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Jerarquía lógica | Relaciones de inclusión entre partes del texto | Es lo que la tipografía tiene que mostrar |
| Recursos de contraste | Espacio, posición, tamaño, forma y peso | Permiten distinguir sin adornos |
| Texto base | Referencia desde la que se miden las diferencias | Si falla, fallan todos los demás |
| Estilos de párrafo y carácter | Conjuntos de atributos con nombre | Dan coherencia y permiten cambiar todo a la vez |
| Sangría y blanco | Señales de inicio de unidad | Separan sin gastar tinta |
| Prueba de capítulo | Aplicación a casos reales y difíciles | Descubre choques que no se ven en abstracto |

## La idea, paso a paso

### Primero la lógica, después la forma

Antes de elegir una fuente, pregunta qué es cada cosa. Un libro tiene una estructura de inclusión: partes que contienen capítulos, capítulos que contienen apartados, apartados que contienen párrafos. A un lado de esa escalera hay elementos que no contienen ni están contenidos del mismo modo: una nota comenta una frase, un recuadro interrumpe, un pie de figura acompaña una imagen.

La **jerarquía tipográfica** es la traducción visual de esas relaciones. Su criterio es sencillo de enunciar: lo que tiene la misma función debe verse igual, lo que tiene distinta función debe verse distinto y lo que manda sobre otra cosa debe notarse más que ella.

Cada una de esas tres reglas puede romperse de una forma reconocible. Si dos apartados del mismo nivel se ven distintos, el lector supone que hay una diferencia que no existe. Si un apartado y una cita se ven igual, los confunde. Si un subapartado pesa más que su apartado, lee el orden al revés.

**Contraejemplo.** En el archivo de Tomás, el apartado «Sustratos» va en negrita de 14 y el subapartado «Mezcla para macetas pequeñas» va en mayúsculas de 14. Las mayúsculas llaman más la atención que la negrita, así que el subapartado parece encabezar al apartado. Tomás no quiso decir eso; lo dijo la forma.

![Capas anidadas que muestran la dependencia entre título de capítulo, apartado, subapartado y texto corrido dentro de un libro](../../../assets/diagramas/clases/20-12-1.svg)

La figura representa la inclusión: cada nivel vive dentro del anterior y todos se apoyan en el texto corrido. Lo que sostiene es que las diferencias visuales deben decrecer a medida que bajas. No sirve para los elementos laterales, como notas o recuadros, que se diseñan por su relación con el texto y no por un grado de importancia.

### Cuántos niveles necesitas

Más niveles no significan más orden. Cada nivel obliga al lector a recordar una apariencia y a situarse respecto de las otras. En narrativa suele bastar con el título de capítulo y el texto, quizá con un separador de escenas. En ensayo, capítulo y uno o dos niveles de apartado. En un manual técnico pueden hacer falta tres o cuatro.

Si sientes que necesitas un quinto o sexto nivel, revisa la estructura antes que la tipografía. A menudo hay un capítulo que debería dividirse, o apartados de una sola línea que podrían ser párrafos con una primera frase clara. La tipografía no arregla una estructura confusa: la delata.

### Los recursos para diferenciar

Tienes a tu disposición un conjunto reducido de variables, y conviene conocer qué hace cada una.

El **espacio** es el recurso más potente y menos usado. Un título con dos líneas de blanco encima y media debajo se reconoce aunque use la misma letra que el texto. El blanco asimétrico, mayor arriba que abajo, pega el título a lo que encabeza. Si es igual por ambos lados, el título parece flotar entre dos secciones sin pertenecer a ninguna.

La **posición** distingue por alineación: centrado, al margen, sangrado, en la columna lateral. Un capítulo puede empezar a un tercio de la altura de la página; ese hundimiento ya dice «aquí comienza algo grande».

El **cuerpo** es el tamaño. Para que dos niveles se distingan por tamaño la diferencia debe ser perceptible; 11 frente a 11,5 parece un error. Muchas hojas de estilo usan una escala con saltos proporcionales, por ejemplo 11, 13, 16 y 22.

El **peso** es el grosor: redonda, seminegrita, negrita. Funciona bien en manuales y páginas de consulta. En narrativa y ensayo literario la negrita en mitad de la página suele resultar brusca.

La **cursiva** cambia la forma sin cambiar mucho el color de la mancha. Es útil para un nivel menor y tiene además usos ortográficos propios, como los títulos de obras y las voces extranjeras. Si la cursiva marca un nivel y también extranjerismos, comprueba que no se confundan.

Las **versalitas** son letras con forma de mayúscula y altura cercana a la de las minúsculas. Dan relevancia discreta a titulillos o inicios de capítulo. Conviene usar las versalitas verdaderas que trae la fuente; las simuladas reduciendo mayúsculas se ven delgadas frente al resto.

El **color** solo está disponible si el interior se imprime a color, lo que encarece mucho la producción. Y no debe ser la única señal, porque no todas las personas distinguen los mismos tonos y porque una lectura en pantalla monocroma lo pierde.

### La regla de la economía

Para cada par de niveles, cambia las variables justas: una o dos. Si el apartado se distingue del texto por cuerpo, negrita, color, mayúsculas, subrayado y una línea decorativa, has gastado todos tus recursos y ya no queda con qué diferenciar el capítulo. Además, la página se llena de ruido.

El subrayado merece una nota aparte: es herencia de la máquina de escribir, donde sustituía a la cursiva. En un libro compuesto casi nunca hace falta, corta los descendentes de las letras y se confunde con un enlace en pantalla.

### El texto base

Todo se mide contra él. Su estilo define la fuente, el cuerpo, el interlineado, la alineación, la sangría y la división de palabras. Debe ser el más discreto y el mejor cuidado, porque ocupa casi todo el libro.

Elige una fuente pensada para texto continuo. Comprueba que tenga cursiva diseñada, no una redonda inclinada por el programa; que incluya todos los caracteres que necesitas, como tildes en mayúsculas, eñe, comillas angulares, raya y signos de apertura; y que su licencia cubra impresión, PDF e inclusión en libro digital si la vas a incrustar. Una segunda fuente para títulos es legítima, pero no obligatoria. Con una sola familia bien surtida se resuelven la mayoría de los libros.

### La sangría y la separación entre párrafos

El lector necesita saber dónde empieza un párrafo. Hay dos señales habituales: la **sangría de primera línea** y el blanco entre párrafos. En libros de texto continuo en español se usa sobre todo la sangría, sin blanco añadido. Usar las dos a la vez es redundante y rompe la rejilla.

La sangría se suele fijar en una medida relacionada con el cuerpo, con frecuencia de una a una vez y media su valor. El primer párrafo tras un título no la necesita, porque el título ya señala el comienzo; muchas casas lo componen sin sangría. Es una convención, no una norma universal: hay tradiciones y colecciones que sangran todos. Elige y aplica igual en todo el libro.

En listas, recetas y manuales, el blanco entre párrafos puede funcionar mejor que la sangría, porque las unidades son cortas y se consultan sueltas. La decisión depende del tipo de lectura.

### Los elementos que no son niveles

**Cita larga.** La cita que se separa en un bloque suele llevar sangría por la izquierda, a veces por ambos lados, un cuerpo un punto menor y blanco antes y después. Como ya está separada, no lleva comillas envolventes. Recuerda que sumado su interlineado y sus blancos debería devolver el texto a la rejilla.

**Notas.** Se componen en un cuerpo menor, con interlineado proporcionado, y se separan del texto con blanco o con un filete corto. La llamada es una cifra volada. Deben ser legibles: una nota a 7 puntos en una edición para público amplio expulsa a una parte de él.

**Pie de figura.** Más pequeño que el texto, con frecuencia en redonda o cursiva, cerca de su imagen y lejos del párrafo siguiente para que no se confundan.

**Listas.** Con sangría coherente y el signo o número fuera del bloque de texto, para que las líneas segundas se alineen con la primera.

**Recuadros de aviso.** Un fondo suave o un filete lateral. Si el interior va en blanco y negro, comprueba que el gris no reduzca el contraste del texto ni se empaste al imprimir.

**Folio y titulillo.** Deben encontrarse sin estorbar. Versalitas, cursiva o cuerpo menor son soluciones usuales.

**Separador de escenas.** En narrativa, una línea en blanco puede perderse si cae al final de una página. Un signo centrado, como tres asteriscos, resuelve el problema.

### Estilos de párrafo y de carácter

Un **estilo** es un conjunto de atributos guardado con un nombre. El **estilo de párrafo** afecta al párrafo completo: alineación, sangría, espacios, interlineado, además de fuente y cuerpo. El **estilo de carácter** afecta a una porción dentro de él: una palabra en cursiva, un término en negrita, una llamada de nota.

Pon nombres por función, no por apariencia. «Apartado» o «Título 2» sigue siendo válido cuando decidas quitar la negrita; «Negrita 14» te mentirá ese día. Lo mismo vale para los de carácter: «Término nuevo» y «Título de obra» son mejores que dos estilos llamados «cursiva», porque te permiten tratar cada uso por separado.

Muchos programas permiten que un estilo **se base** en otro. Si «Primer párrafo» se basa en «Texto» y solo quita la sangría, cuando cambies la fuente del texto cambiarán ambos. La herencia ahorra trabajo, aunque conviene mantenerla poco profunda para saber de dónde viene cada atributo. Otra opción útil es definir el **estilo siguiente**: después de un apartado, el programa pasa solo a «Primer párrafo».

![Secuencia de cinco pasos para construir una hoja de estilos: inventariar, agrupar por función, definir el texto base, derivar niveles y aplicar y probar](../../../assets/diagramas/clases/20-12-2.svg)

El flujo muestra por qué el inventario va primero: no puedes dar estilo a lo que no has visto. Un recuadro que aparece solo en el capítulo nueve y no figura en la lista acabará formateado a mano. El esquema deja de valer si trabajas con una plantilla de colección cerrada; entonces el paso es encajar tus elementos en los estilos existentes y señalar los que no encajan.

### Formato directo y estilos

Aplicar **formato directo** es seleccionar un párrafo y cambiarle el tamaño a mano. Funciona en una carta. En un libro de 200 páginas genera dos problemas: para cambiar una decisión hay que localizar cada caso, y el archivo ignora qué es cada cosa.

![Comparación entre aplicar formato a mano en cada párrafo y aplicar estilos con nombre, mostrando qué ocurre al cambiar y al exportar](../../../assets/diagramas/clases/20-12-3.svg)

La comparación resume la diferencia en el momento de cambiar y de exportar. El formato directo no desaparece del todo; habrá un ajuste puntual de espaciado para resolver una línea suelta. La regla es que ese ajuste sea la excepción, esté al final del proceso y no defina nunca la identidad de un elemento. Si aplicas el mismo ajuste tres veces, es un estilo que te falta.

Para limpiar un manuscrito que llega formateado a mano, procede en este orden: guarda una copia, identifica las cursivas y negritas que tienen sentido y conviértelas en estilos de carácter, borra el formato directo restante y aplica estilos de párrafo. Si borras todo antes de rescatar las cursivas, perderás títulos de obras y voces extranjeras, y recuperarlos exigirá releer el libro entero.

### Coherencia entre papel y pantalla

En un libro digital adaptable, la persona puede cambiar el tamaño y a veces la fuente. Lo que se conserva con fiabilidad es la estructura: qué es título de qué nivel, qué es cita, qué es lista. Si tu jerarquía descansa en posiciones exactas o en blancos hechos con líneas vacías, se romperá. Construir con estilos es el primer paso para que el mismo original sirva a dos destinos, asunto que se verá en Archivos digitales: EPUB y PDF.

### La apertura de capítulo

La apertura es el lugar donde la jerarquía se ve con más claridad y donde más tentaciones hay. Suele combinar número, título, a veces epígrafe y el primer párrafo. Cada pieza necesita su estilo y el conjunto, un ritmo de blancos fijo, para que todas las aperturas empiecen a la misma altura. Prueba con el título más largo del libro y con el más corto: si el largo parte en tres líneas y empuja el texto media página abajo, ajusta la solución o habla del título con quien lo escribió.

Recursos como la letra capitular o las primeras palabras en versalitas son opcionales. Si los usas, comprueba los casos raros: un capítulo que empieza con raya de diálogo, con signo de apertura o con una cifra.

### Numerar o no los apartados

Los números de apartado, del tipo 3.2.1, son un recurso de jerarquía que no depende de la letra. Indican inclusión y orden a la vez, y permiten remitir con precisión: «véase 3.2». Son útiles en manuales, textos técnicos y obras de consulta donde el lector salta de un punto a otro.

Tienen costes. Añaden ruido en una página de ensayo, dan al texto un aire de reglamento y obligan a mantener las remisiones: si insertas un apartado, todos los siguientes cambian. Si decides numerar, usa la numeración automática vinculada a los estilos de título y las referencias cruzadas del programa, nunca cifras escritas a mano. Y no numeres más de tres niveles: una cifra como 4.3.2.1.5 no orienta a nadie.

**Ejemplo.** Una guía de mantenimiento de bicicletas, inventada, numera capítulos y apartados porque sus fichas remiten unas a otras. **Contraejemplo:** un libro de memorias con apartados numerados obliga al lector a preguntarse qué significa ese orden, y no significa nada.

### Titulillos que orientan

El titulillo es parte de la jerarquía aunque viva en el margen. Responde a la pregunta «¿dónde estoy?» cuando se abre el libro al azar. La solución más frecuente es poner en la página izquierda una unidad mayor, como el título del libro o de la parte, y en la derecha una menor, como el capítulo o el apartado.

Elige según la consulta. En una novela, repetir autor y título es convencional y aporta poco, de modo que algunas ediciones prescinden del titulillo y dejan solo el folio. En un libro de relatos, el título del relato en cada página derecha ahorra muchas vueltas. En un manual, el titulillo derecho puede tomar automáticamente el último apartado de la página.

Un título largo no cabe en una línea de titulillo. La solución es definir una versión corta, pensada y aprobada, en lugar de dejar que el programa la corte. Las páginas de apertura, las blancas y las que ocupa por entero una imagen suelen ir sin titulillo.

### Diálogo, verso y otros textos con forma propia

Hay textos cuya forma es parte del contenido y que piden estilos específicos.

El **diálogo** en español se compone habitualmente con raya al comienzo de cada intervención, con la misma sangría que cualquier párrafo. No conviene convertirlo en lista automática: el programa añadiría sangrías y espacios que no corresponden. Cuida que el espacio tras la raya de apertura sea coherente, que en la práctica significa que no lo haya.

El **verso** necesita que cada línea se conserve como tal. Si un verso no cabe en el ancho, la continuación se sangra más que el comienzo para que no parezca un verso nuevo. Las estrofas se separan con blanco, y ese blanco debe seguir siendo reconocible si cae en un cambio de página; a veces hay que indicar en la nota de producción dónde continúa la estrofa. Componer poemas con espacios repetidos a mano es la forma más segura de que se deshagan al cambiar de formato.

Las **tablas** tienen jerarquía interna: encabezados de columna, filas, totales y notas. Distingue los encabezados con peso o con un filete, y evita encerrar cada celda en una caja. El blanco y la alineación ordenan mejor que una reja. Las cifras se alinean por la derecha o por el separador decimal para que puedan compararse.

Cada uno de estos casos entra en el inventario desde el principio. Un estilo de «Verso», otro de «Verso continuado» y otro de «Encabezado de tabla» cuestan minutos al crearlos y horas si faltan.

### El documento que explica tus estilos

La hoja de estilos vive en el archivo, pero conviene que exista también por escrito, para que otra persona entienda cuándo usar cada uno. No basta con la lista de parámetros: el programa ya los guarda. Lo que se pierde es el criterio.

Una ficha útil tiene cinco campos por estilo: nombre, para qué se usa, para qué no se usa, parámetros y un caso de ejemplo. El campo de lo que no se usa evita los errores más frecuentes: «Aviso: riesgos para la planta o la persona; no para consejos opcionales». Con esa frase, quien continúe tu trabajo no llenará el libro de recuadros.

Guarda también las decisiones descartadas y su motivo. Si probaste mayúsculas para el subapartado y competían con el apartado, anótalo. Ahorrarás a alguien repetir la prueba. Este documento pasará al dossier de producción y permitirá que una segunda edición, o un segundo libro de la misma serie, salga con la misma cara.

### Los límites de la jerarquía

La tipografía ordena, pero no explica. Un título vago seguirá siendo vago en cualquier cuerpo. «Consideraciones generales» no orienta a nadie; «Cuánto regar en verano» sí. Revisa los textos de los títulos al mismo tiempo que su apariencia: la tabla de contenido generada es una buena prueba, porque si leída sola no se entiende el libro, el problema está en las palabras o en la estructura.

## Ejemplo guiado

Vamos a construir la hoja de estilos de la guía ficticia de Tomás.

### Paso 1: inventario

Recorre el manuscrito y anota: título de capítulo, apartado, subapartado, texto, lista de materiales, pasos numerados, aviso, cita del cuaderno de campo, pie de foto, folio y titulillo. Son once elementos. Descubre además tres casos de un «sub-subapartado» de dos líneas cada uno.

### Paso 2: decisión sobre la estructura

Lucía le propone convertir esos tres en párrafos que empiecen con una frase destacada. Tomás acepta: quedan tres niveles de título.

### Paso 3: texto base

Fuente con serifas, 10,5 puntos con interlineado 14, justificado con división en español, sangría de 4 milímetros, sin blanco entre párrafos.

### Paso 4: niveles

| Estilo | Cuerpo e interlineado | Recursos | Blanco |
| --- | --- | --- | --- |
| Capítulo | 20/28 | Redonda, al margen izquierdo | Empieza en la línea 8; dos líneas después |
| Apartado | 13/14 | Negrita | Una línea antes |
| Subapartado | 10,5/14 | Negrita cursiva | Una línea antes |
| Texto | 10,5/14 | Redonda | Ninguno |
| Cita de campo | 9,5/14 | Sangrada a ambos lados | Media línea antes y media después |
| Aviso | 9,5/14 | Filete lateral | Media línea antes y media después |
| Pie de foto | 8,5/11 | Cursiva | Pegado a la imagen |

El interlineado de 14 se conserva en casi todo, y los blancos de los bloques suman una línea, para no salir de la rejilla. El pie de foto usa otro porque acompaña a una imagen cuya altura se ajusta a líneas enteras.

### Paso 5: texto de muestra

Este fragmento ficticio se usa para probar:

> **Riego en verano**
>
> Las macetas pequeñas se secan antes que las grandes. No es un defecto tuyo ni de la planta: tienen menos sustrato donde guardar agua.
>
> ***Señales de sed***
>
> Antes de regar, mete un dedo en la tierra hasta el segundo nudillo.

### Antes y después

Antes, «Riego en verano» iba en negrita de 14 subrayada y «Señales de sed» en mayúsculas de 14; parecían hermanos o incluso invertidos. Después, el apartado gana por cuerpo y el subapartado queda claramente dentro. Lucía puede decir qué depende de qué sin leer los párrafos.

### Paso 6: casos difíciles

Tomás aplica los estilos al capítulo completo e imprime. Aparecen tres problemas. Un subapartado queda como última línea de una página: activa en el estilo la opción de conservar con el párrafo siguiente. Dos avisos seguidos parecen uno: añade un espacio entre ambos en el estilo. Y la negrita cursiva del subapartado se confunde con un término destacado dentro del texto: decide que los términos vayan solo en cursiva. Corrige los tres en el estilo, ninguno a mano, y anota cada cambio en `estilos.md`.

### Segundo caso: un libro de cuentos

Marta Solís, también inventada, maqueta nueve relatos. Su primera hoja de estilos imita la de un manual: título de relato en negrita grande, epígrafes en negrita, saltos de escena con un filete grueso. El resultado interrumpe la lectura en cada página donde ocurre algo.

Revisa el inventario: título de relato, epígrafe, primer párrafo, texto, separador de escena, una carta inserta en el cuarto relato, folio y titulillo. No hay apartados. Decide que el título vaya en redonda, centrado y hundido, sin negrita; el epígrafe, en cursiva y cuerpo menor, alineado a la derecha; el separador, un asterisco triple en el cuerpo del texto; y la carta, sangrada por ambos lados, en la misma fuente.

En la prueba, el epígrafe del segundo relato, que cita en su interior el título de una obra, plantea una duda: dentro de un texto en cursiva, el título se compone en redonda para que siga distinguiéndose. Marta crea para ello un estilo de carácter. Con ocho estilos de párrafo y tres de carácter queda resuelto el libro. La comparación con el caso de Tomás enseña que la cantidad de recursos depende del modo de lectura: quien consulta necesita señales fuertes; quien lee de seguido agradece señales suaves.

## Práctica

**Materiales:** un capítulo real de al menos diez páginas, el esquema de página de la clase anterior, un programa con estilos, impresora. **Tiempo estimado:** dos horas y media.

1. **Inventario (25 minutos).** Lista todos los elementos del libro, también los que no están en el capítulo de prueba.
2. **Árbol lógico (15 minutos).** Dibuja qué contiene a qué. Marca los elementos laterales.
3. **Texto base (20 minutos).** Define y aplica el estilo. Imprime una página y corrige antes de seguir.
4. **Niveles y elementos (40 minutos).** Crea los estilos, basados unos en otros cuando tenga sentido, con nombres por función.
5. **Aplicación (25 minutos).** Limpia el formato directo y aplica solo estilos. Rescata primero las cursivas.
6. **Prueba (25 minutos).** Imprime, pide a otra persona que señale qué depende de qué sin leer, y anota sus errores.

Entrega `estilos.md`, con una tabla de parámetros y una línea de justificación por estilo, y `capitulo-muestra.pdf`.

## Ejercicios

### Ejercicio 1: clasificar

Clasifica como nivel o elemento lateral: epígrafe, apartado, nota al pie, capítulo, recuadro, pie de figura.

**Criterio de aceptación:** clasificación correcta con una frase de explicación en los casos dudosos.

**Solución comentada:** capítulo y apartado son niveles; nota, recuadro y pie son laterales; el epígrafe acompaña una apertura, no contiene nada, así que se trata como elemento de apertura.

### Ejercicio 2: una sola variable

Distingue un apartado del texto cambiando una sola variable, de tres maneras distintas, e imprime las tres.

**Criterio de aceptación:** tres muestras donde solo cambia una variable y una elección razonada.

**Pista:** prueba solo espacio, solo peso y solo posición.

### Ejercicio 3: corregir una escala

Una hoja define capítulo 14, apartado 13,5, subapartado 13 y texto 11. Explica el problema y propón otra.

**Criterio de aceptación:** la propuesta hace perceptible cada salto o usa otro recurso además del tamaño.

**Solución comentada:** los tres títulos son casi indistinguibles. Se puede usar 20, 13 y 11 con negrita cursiva para el subapartado, de modo que el último se distinga por forma y no por tamaño.

### Ejercicio 4: nombres

Renombra por función estos estilos: «Cursiva», «Rojo 12», «Centrado grande», «Sin sangría».

**Criterio de aceptación:** ningún nombre describe la apariencia.

**Pista:** pregunta para qué se usa cada uno. «Sin sangría» podría ser «Primer párrafo».

### Ejercicio 5: narrativa

Diseña la jerarquía de una novela con partes, capítulos numerados sin título y saltos de escena.

**Criterio de aceptación:** como máximo cuatro estilos de párrafo para esa estructura y una solución visible para el salto al final de página.

**Solución comentada:** parte en página propia, número de capítulo centrado y hundido, texto y primer párrafo; el salto, con un signo centrado que se conserva con el párrafo siguiente.

### Ejercicio 6: auditoría ajena

Abre un libro de no ficción y reconstruye su hoja de estilos a partir de la observación.

**Criterio de aceptación:** todos los niveles identificados, el recurso que distingue cada uno y una incoherencia o una virtud señalada con número de página.

**Pista:** busca primero el texto base y describe los demás como diferencias respecto de él.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| No se sabe qué título manda | Niveles demasiado parecidos | Ampliar la diferencia o reducir niveles |
| Página recargada | Muchas variables a la vez | Dejar una o dos por nivel |
| Títulos flotando entre secciones | Blanco igual arriba y abajo | Más espacio arriba que abajo |
| La tabla de contenido sale vacía o incompleta | Títulos formateados a mano | Aplicar estilos de título |
| Se pierden cursivas al limpiar | Se borró el formato sin rescatarlas | Convertirlas primero en estilo de carácter |
| Título solo al final de página | Falta conservar con el siguiente | Activarlo en el estilo |
| Cambios que no afectan a todo | Formato directo superpuesto | Borrar ajustes locales y modificar el estilo |

El error más grave es el formato a mano, porque se paga varias veces: al corregir, al generar la tabla de contenido y al convertir a digital. El segundo es diseñar los estilos sobre una frase bonita de muestra y no sobre el capítulo más complicado del libro.

## Autoevaluación

1. ¿Qué es la jerarquía tipográfica?

<details><summary>Respuesta</summary>

La forma visual de mostrar las relaciones lógicas entre elementos: qué hace lo mismo, qué es distinto y qué depende de qué.

</details>

2. ¿Por qué el blanco asimétrico ayuda?

<details><summary>Respuesta</summary>

Porque con más espacio arriba que abajo el título se agrupa visualmente con el texto que encabeza y se separa del anterior.

</details>

3. ¿Qué diferencia hay entre estilo de párrafo y de carácter?

<details><summary>Respuesta</summary>

El primero rige el párrafo entero, incluidos sangría y espacios; el segundo, una porción de texto dentro de él.

</details>

4. ¿Por qué nombrar por función?

<details><summary>Respuesta</summary>

Porque la apariencia puede cambiar y la función se mantiene. El nombre sigue siendo cierto y distingue usos que hoy se ven igual.

</details>

5. ¿Cuándo sobra la sangría de primera línea?

<details><summary>Respuesta</summary>

Con frecuencia en el primer párrafo tras un título o un salto, y cuando el libro separa párrafos con blanco. Es una convención que debe aplicarse de forma constante.

</details>

6. ¿Qué pierdes si un título es solo texto en negrita grande?

<details><summary>Respuesta</summary>

La tabla de contenido automática, los titulillos variables, los marcadores del PDF y la navegación en el libro digital.

</details>

7. ¿Qué haces si necesitas seis niveles?

<details><summary>Respuesta</summary>

Revisar la estructura: quizá haya capítulos que dividir o apartados mínimos que pueden ser párrafos.

</details>

8. ¿Por qué no confiar solo en el color?

<details><summary>Respuesta</summary>

Porque no todas las personas perciben los colores igual, porque algunos dispositivos son monocromos y porque imprimir a color encarece.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Jerarquía tipográfica | typographic hierarchy | Orden visual que refleja la estructura lógica |
| Estilo de párrafo | paragraph style | Atributos con nombre aplicados a un párrafo |
| Estilo de carácter | character style | Atributos con nombre aplicados a una porción de texto |
| Familia tipográfica | type family | Conjunto de variantes de un mismo diseño |
| Cuerpo | type size | Tamaño de la letra expresado en puntos |
| Versalitas | small caps | Letras de forma mayúscula y altura reducida |
| Sangría | indent | Desplazamiento del inicio de una línea o bloque |
| Formato directo | local formatting | Cambio aplicado a mano, fuera de los estilos |
| Capitular | drop cap | Letra inicial de gran tamaño que abarca varias líneas |
| Filete | rule | Línea impresa usada como separador o marca |

## Evidencia y criterio de aceptación

**Artefacto:** hoja de estilos `estilos.md` aplicada en `capitulo-muestra.pdf`.

Lista de verificación:

- Hay un inventario de elementos del libro completo.
- Cada estilo tiene nombre por función, parámetros y una razón.
- El capítulo no contiene formato directo que defina elementos.
- Los niveles se distinguen impresos y sin leer el contenido.
- No hay títulos sueltos al final de página.
- Otra persona probó la jerarquía y su respuesta está anotada.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Formato a mano, niveles confundibles o sin justificación |
| Suficiente | Estilos aplicados de forma coherente y niveles claros |
| Sólido | Además resuelve casos difíciles, usa herencia con sentido y documenta correcciones tras la prueba |

## Límites

No se enseña aquí el dibujo de letras, el espaciado fino entre pares ni la composición matemática, que tienen oficio propio. Las escalas y medidas son ejemplos de partida, no estándares. Las convenciones sobre sangría tras título, comillas en citas o disposición de notas varían entre editoriales y tradiciones; si trabajas para un sello, su manual manda.

### Accesibilidad

Una jerarquía clara ayuda a todas las personas y en particular a quienes navegan con lector de pantalla, que dependen de los niveles marcados en el archivo, no de su apariencia. Evita que la información dependa solo del color o de la posición. Para texto pequeño, cuida el contraste.

### Uso de IA

Puedes pedir a un asistente que revise tu inventario o que proponga una escala. Comprueba la propuesta impresa: no ha visto tu fuente en papel. Registra el uso.

### Derechos y ética

Las fuentes son obras con licencia. Que una fuente esté instalada en tu equipo no prueba que puedas incrustarla o distribuirla. Lee las condiciones; depende de la licencia y de la ley aplicable, y esto no es asesoría legal.

## Fuentes

- Robert Bringhurst, *The Elements of Typographic Style*. Qué respalda: escalas, contraste, versalitas y sangría. (ficha confirmada: http://catalogue.bnf.fr/ark:/12148/cb42459814j; consultada el 2026-12-25; contenido no consultado)
- Ellen Lupton, *Thinking with Type*. Qué respalda: recursos de jerarquía y alineación. (ficha confirmada: https://d-nb.info/984867341; consultada el 2026-12-25; contenido no consultado)
- José Martínez de Sousa, *Manual de estilo de la lengua española*. Qué respalda: usos de cursiva, versalitas y composición en español. (ficha confirmada: http://catalogue.bnf.fr/ark:/12148/cb456316790; consultada el 2026-12-25; contenido no consultado)
- Real Academia Española y Asociación de Academias de la Lengua Española, *Ortografía de la lengua española*. Qué respalda: usos ortográficos de cursiva, comillas y mayúsculas. (ficha confirmada: http://catalogue.bnf.fr/ark:/12148/cb42370616r; consultada el 2026-12-25; contenido no consultado)
- Jorge de Buen Unna, *Manual de diseño editorial*. Qué respalda: estilos, sangrías y blancos en el libro. (ficha confirmada: http://catalogue.bnf.fr/ark:/12148/cb48618821x; consultada el 2026-12-25; contenido no consultado)
- W3C, *Web Content Accessibility Guidelines (WCAG)*. Qué respalda: estructura marcada, contraste y no depender solo del color. (oficial; verificada: https://www.w3.org/TR/WCAG22/; consultada el 2026-12-25)

## Conexiones y siguiente paso

Los estilos que has creado alimentan Índice, tabla de contenido y paginación y son la condición para Archivos digitales: EPUB y PDF. Se apoyan en Maquetación: mancha, márgenes y retícula, cuya rejilla has respetado, y se relacionan con Prólogo, introducción, epílogo y notas en lo que toca a la composición de las notas. El manejo del programa se profundiza en Word y estilos, dentro de Software y producción editorial.

Tu capítulo ya distingue cada elemento, salvo uno que has dejado casi en blanco: las imágenes. En Ilustraciones, figuras y permisos verás cómo incorporarlas con la calidad necesaria y con derecho a hacerlo.

---

<div align="center">

**[← Clase 20.11](../../20/11/README.md) · [📘 Bloque 20](../../../partes/20-construccion-integral-de-un-libro.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 20.13 →](../../20/13/README.md)**

[⏮ Bloque 19](../../../partes/19-correccion-y-edicion-profesional.md) · [Bloque 21 ⏭](../../../partes/21-editorial-tradicional-y-cargos.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
