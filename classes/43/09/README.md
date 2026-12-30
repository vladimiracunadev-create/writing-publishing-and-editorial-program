<div align="center">

# 📗 Clase 43.09 — Visualización de datos editoriales

**Bloque 43 · Datos, analítica y economía editorial · clase 9 de 18**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 43.08](../../43/08/README.md) · [📘 Bloque 43](../../../partes/43-datos-analitica-y-economia-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 43.10 →](../../43/10/README.md)**

[⏮ Bloque 42](../../../partes/42-historia-del-libro-y-de-la-edicion.md) · [Bloque 44 ⏭](../../../partes/44-critica-y-teoria-literaria.md)

</div>

---

**Roles que más usan esta parte:** [Gerente comercial y de ventas](../../../roles/gerente-comercial-ventas.md) · [Gerente de marketing editorial](../../../roles/gerente-marketing-editorial.md) · [Analista de datos editoriales](../../../roles/analista-datos-editoriales.md)

## Antes de empezar

En la clase anterior limpiaste un archivo de ventas y lo dejaste en una tabla ordenada. Ahora vas a convertir números en imágenes. De las clases de diseño editorial traes la idea de jerarquía y legibilidad; de la clase de digital publishing y accesibilidad, que no todas las personas ven ni leen igual.

El caso conductor es la editorial inventada **Ediciones Faro de Tinta**. Su editora ficticia, Lucía Paredes, va a presentar el desempeño de cuatro títulos. Una primera versión, hecha por un colaborador entusiasta, muestra barras que comienzan en 98, colores parecidos y el título «Ventas». Una persona de la gerencia concluye que un libro vende más del triple que otro. La diferencia real es de un cinco por ciento.

Vas a producir `graficos.md` con **tres gráficos de un mismo conjunto de datos**, cada uno con título, escala y lectura, más **una versión corregida de un gráfico engañoso**. Los datos de ejemplo son inventados.

## Resultados de aprendizaje

Al terminar la clase podrás:

1. Elegir el tipo de gráfico a partir de la pregunta y no del gusto o la plantilla.
2. Aplicar escalas honestas y saber cuándo el eje puede no empezar en cero.
3. Escribir títulos, etiquetas y notas que permitan leer el gráfico sin explicación oral.
4. Cuidar color, contraste y texto alternativo para que el gráfico sea accesible.
5. Reconocer y corregir recursos que distorsionan: ejes cortados, áreas engañosas, tres dimensiones.
6. Decidir cuándo una tabla o una frase comunican mejor que un gráfico.

## Por qué importa

Un gráfico se cree con más facilidad que un número. Se mira unos segundos y deja una impresión que sobrevive a las explicaciones. Si la impresión es correcta, ahorra una conversación; si es falsa, la decisión se toma sobre una ilusión, y es difícil desmontarla después.

La visualización además reparte atención. Lo que se pinta fuerte se discute; lo que se deja gris se olvida. Elegir qué destacar es una decisión editorial, igual que elegir qué va en la portada.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Pregunta | Define la comparación que hay que ver | Evita gráficos decorativos |
| Forma | La posición y la longitud se leen mejor que el área | La percepción tiene límites |
| Escala | El eje transforma diferencias en distancias | Cortarlo exagera o esconde |
| Texto | Título, unidades y fuente orientan | Sin ellos cada quien inventa la lectura |
| Accesibilidad | Contraste, etiquetas, descripción | Llega a más personas y evita ambigüedad |
| Honestidad | Mostrar también lo incómodo | Sostiene la confianza |

## La idea, paso a paso

### Qué hace un gráfico

Un gráfico traduce cantidades en propiedades visuales: posición, longitud, ángulo, área, color. El ojo compara esas propiedades y deduce las cantidades. Algunas traducciones se leen con precisión y otras no. En general, las posiciones sobre una escala común y las longitudes se comparan bien; los ángulos y las áreas se comparan peor; los tonos de color son aún menos precisos para cantidades.

De ahí una regla práctica: para comparar magnitudes, usa barras o puntos sobre un eje común antes que círculos, burbujas o gráficos de torta con muchas porciones.

### Empieza por la pregunta

«Haz un gráfico de las ventas» no es una petición clara. La pregunta podría ser: ¿qué título vendió más?, ¿cómo cambió un título en el año?, ¿qué parte del total aporta cada género?, ¿hay relación entre precio y unidades? Cada una pide una forma distinta. Escríbela como pregunta y ponla sobre el gráfico mientras lo construyes; bórrala si el título final la responde.

![Cuatro cuadrantes que asignan un tipo de gráfico a comparar categorías, ver evolución, mostrar partes o estudiar relaciones](../../../assets/diagramas/clases/43-09-3.svg)

El cuadro asocia preguntas y formas. La conclusión que sostiene es que la elección depende de lo que se compara. Deja de valer como receta: hay casos mixtos, como la evolución de varias categorías, donde conviene dividir en varios gráficos pequeños con el mismo eje en lugar de amontonar líneas.

### Barras para comparar

Las **barras** comparan categorías. Ordénalas por valor, salvo que la categoría tenga un orden propio, como los meses o los niveles de edad. Con nombres largos, como títulos de libros, usa barras horizontales para que se lean sin girar la cabeza. Deja espacio entre barras y evita más de diez o doce categorías; si hay más, agrupa las pequeñas en «otras» y di cuántas son.

En las barras, **la longitud representa la cantidad**, así que el eje debe empezar en cero. Si lo cortas, la proporción entre las longitudes deja de corresponder a la proporción entre los valores.

### El eje cortado: el ejemplo de Faro de Tinta

Supón, con datos inventados, que *Faros del sur* vendió 105 ejemplares en el mes y *Mareas lentas* 100. La diferencia es 5, un 5 %. En un gráfico cuyo eje empieza en 98, las barras miden 7 y 2 unidades: la primera parece tres veces y media la segunda. Quien mire deprisa creerá que un libro triplica al otro. Con el eje desde cero, las dos barras se ven casi iguales, como corresponde.

![Comparación de un gráfico de barras con eje cortado, que exagera la diferencia, con uno que empieza en cero y la muestra en proporción](../../../assets/diagramas/clases/43-09-2.svg)

La comparación muestra que el dato no cambió y la impresión sí. Sostiene la regla de empezar en cero en barras. Deja de valer en los gráficos de líneas o de puntos, donde lo que se lee es la posición y un eje que no parte de cero puede ser legítimo si se señala y si la variación es relevante.

### Líneas para el tiempo

Las **líneas** muestran cambio a lo largo del tiempo. El eje horizontal debe ser proporcional al tiempo: si faltan meses, deja el hueco o indícalo; no juntes los datos como si fueran consecutivos. Limita las líneas a unas cuatro o cinco; con más, usa gráficos pequeños repetidos.

La escala vertical de una línea puede no empezar en cero cuando lo que interesa es la variación, como una temperatura o un índice. En ventas, partir de cero suele ser más prudente, porque una pequeña oscilación ampliada parece un derrumbe. Sea cual sea tu elección, muestra el eje y no lo escondas.

### Partes de un todo

Para ver qué parte del total aporta cada género, un gráfico de **barras apiladas** o una **tabla** suelen funcionar mejor que la torta. La torta permite ver si algo es cerca de la mitad, pero comparar dos porciones parecidas es difícil, sobre todo con muchas. Si la usas, con tres o cuatro partes como máximo, ordenadas y con los porcentajes escritos.

Cuidado con las barras apiladas: solo la primera categoría tiene una base común; las demás se comparan peor. Si el foco es una categoría concreta, ponla en la base o muéstrala aparte.

### Relaciones con puntos

Una **nube de puntos** muestra pares de valores, por ejemplo precio y unidades de varios títulos. Sirve para ver si tienden a moverse juntos y detectar casos raros. No demuestra que uno cause el otro, y con pocos puntos casi cualquier línea se puede trazar. Si dibujas una línea de tendencia, di cómo la calculaste y no la prolongues más allá de los datos.

### Títulos que dicen qué se ve

Un título como «Ventas» no informa. «Ejemplares netos por título, marzo» dice qué se mide y cuándo. Aún mejor, cuando la conclusión es clara y honesta: «Los dos primeros títulos están casi empatados en marzo». Ese título guía la lectura, así que debe ser verificable a simple vista. Evita títulos que afirman causas que el gráfico no muestra, como «La feria disparó las ventas».

### Unidades, periodos, fuente y notas

Cada gráfico necesita: unidad en el eje o en el título, periodo, fuente con fecha de consulta y una nota si hay exclusiones o datos estimados. Las etiquetas directas sobre las barras o líneas evitan leyendas que obligan a ir y volver. Si escribes los valores, puedes quitar líneas de cuadrícula que ya no hacen falta.

### Quitar lo que no informa

Fondos de color, sombras, degradados, marcos gruesos y efectos tridimensionales no añaden datos y a veces los distorsionan. Un gráfico en tres dimensiones puede hacer que una barra del fondo parezca menor de lo que es. Cada elemento debe justificar su presencia: si puedes borrarlo y no se pierde nada, bórralo.

### Color

El color sirve para **agrupar** y **destacar**, no para decorar. Usa un tono intenso para lo que quieres señalar y grises para el resto. Si asignas colores a categorías, mantenlos iguales en todos los gráficos del informe.

No confíes solo en el color. Muchas personas distinguen con dificultad ciertos pares, como rojo y verde. Las pautas de accesibilidad web piden que el color no sea el único medio de transmitir información y establecen un contraste mínimo de 3 a 1 para las partes de un gráfico necesarias para entenderlo, además de un 4,5 a 1 para el texto normal. Añade etiquetas, patrones o formas distintas, y comprueba imprimiendo en blanco y negro.

### Texto alternativo y datos a la mano

Quien usa un lector de pantalla no ve el gráfico. Escribe un **texto alternativo** que diga qué tipo de gráfico es, qué compara y cuál es la conclusión: «Gráfico de barras de ejemplares netos en marzo: Faros del sur, 105; Mareas lentas, 100; los otros dos, 60 y 42». Para gráficos complejos, acompaña una tabla con los datos. En un EPUB o una página web, la descripción va en el lugar que la herramienta prevé para ella; revisa la clase de accesibilidad.

### Gráficos pequeños repetidos

Cuando hay varias categorías en el tiempo, una serie de **pequeños múltiplos**, el mismo gráfico repetido para cada título con los mismos ejes, permite comparar formas sin maraña de líneas. La condición es que las escalas coincidan. Si cada uno tiene su propia escala, la comparación visual es falsa; si el desequilibrio obliga a escalas distintas, dilo en letras grandes.

### Cuándo una tabla es mejor

Si la audiencia necesita los valores exactos, si son pocos datos o si hay varias unidades mezcladas, una tabla es más clara. Si la conclusión cabe en una frase, escribe la frase. Un gráfico con dos barras y cinco adornos suele ser peor que «este mes, *Faros del sur* vendió 5 ejemplares más que *Mareas lentas*, de un total cercano a 100».

### Recursos que engañan

Además del eje cortado, vigila: el **periodo elegido** para que un ascenso parezca tendencia; el **doble eje** que hace parecer que dos series se mueven juntas porque las escalas se ajustaron; los **pictogramas** o burbujas cuyo área crece con el cuadrado de la medida; el **total acumulado** que solo puede subir; la **omisión** de categorías incómodas; y los **porcentajes** sin base. Ninguno exige mala intención: muchas plantillas los producen por defecto.

![Secuencia que parte de la pregunta, identifica el tipo de comparación, elige la forma, cuida la escala y comprueba la lectura con otra persona](../../../assets/diagramas/clases/43-09-1.svg)

La secuencia termina en una prueba con otra persona. La conclusión que sostiene es que el gráfico se evalúa por lo que el lector entiende, no por lo que el autor quiso mostrar. Deja de valer si quien prueba conoce de antemano los datos: entonces no prueba la lectura sino su memoria.

### Ordenar es una forma de decir algo

El orden de las categorías dirige la lectura. Ordenar de mayor a menor permite ver quién encabeza y quién queda al final sin hacer cuentas. El orden alfabético sirve para buscar un nombre, pero no para comparar. Un orden con lógica propia, como edad del público o fecha de lanzamiento, permite ver patrones que el orden por valor escondería. Decide según la pregunta y sé consistente entre gráficos: si en el primero los títulos van en cierto orden y en el segundo en otro, el lector tiene que reaprender el mapa.

En una tabla ocurre igual. Ordenada por la columna que importa, se lee; desordenada, obliga a saltar. Alinea los números a la derecha y usa la misma cantidad de decimales en toda la columna.

### Densidad: cuántos datos caben

Un gráfico puede mostrar muchos datos sin ser confuso si la estructura es clara: veinte barras ordenadas se leen; veinte líneas de colores, no. El límite no es la cantidad de números sino la cantidad de cosas que el lector debe identificar y relacionar a la vez. Si el gráfico exige ir y volver entre la leyenda y las líneas, supera ese límite.

Cuando haya muchos elementos, resume. Muestra los diez principales y una barra para el resto, con su número. O agrupa por género. Pero no escondas en «otros» justo aquello que motiva la decisión: si la pregunta es por un título pequeño, no lo sumes a los demás.

### Anotaciones en el lugar correcto

Una anotación breve sobre el punto relevante ayuda más que un párrafo aparte: «promoción de la feria», «cambio de precio», «sin liquidación de la librería». Debe decir un hecho, no una explicación que el gráfico no muestra. «Promoción» situada sobre la semana en que ocurrió es un hecho; «efecto de la promoción» ya es una interpretación.

Las zonas sombreadas pueden marcar periodos, pero con un tono suave que no compita con los datos. Y si usas una línea de referencia, como el plan o el umbral del panel, etiquétala con nombre y valor.

### Datos que faltan

Un hueco es información. Si no hay liquidación de una librería en marzo, no dibujes cero ni unas la línea por encima del hueco como si el dato existiera. Interrumpe la línea o marca el punto como «sin dato» y explica en la nota. Lo mismo para las barras: una categoría sin información se muestra como tal, no como una barra de altura cero, que significa «se midió y fue nada».

Los datos provisionales merecen un estilo propio, por ejemplo trazo discontinuo o la etiqueta «provisional», para que nadie los lea como cerrados.

### Comparar periodos con honestidad

Comparar «este mes» con «el mes pasado» puede engañar si uno tiene más fines de semana, feriados o una feria. Comparar con el mismo periodo del año anterior suele ser más justo para productos estacionales, siempre que las definiciones no hayan cambiado. Muestra la comparación que elegiste en el título y, si el otro cálculo da una lectura distinta, menciónalo.

El periodo que se muestra también define la historia. Un gráfico que empieza justo en el mínimo hace parecer que todo sube. Elige un periodo por una razón, como un año completo o desde el lanzamiento, y dilo.

### Porcentajes: base visible

Todo porcentaje tiene un denominador. «Sube un 200 %» puede ser pasar de uno a tres ejemplares. En el gráfico, acompaña el porcentaje con el valor absoluto o usa barras de valores y deja el porcentaje para el texto. En comparaciones de partes, asegúrate de que todas se refieren al mismo total y que este aparezca escrito.

### Mapas, iconos y otros recursos vistosos

Los mapas se usan cuando la geografía es parte de la pregunta; no para mostrar cuatro cifras que no dependen del territorio. Los mapas coloreados además dan gran peso visual a regiones extensas con pocos habitantes. Los iconos repetidos pueden ser claros si cada uno representa una cantidad fija y son comparables, pero un icono que crece en tamaño multiplica su área y exagera. Ante la duda, una barra.

### Plantillas y decisiones por defecto

Las hojas de cálculo proponen un gráfico con ajustes por defecto: colores, cuadrícula, leyenda, a veces un eje que no empieza en cero en ciertos tipos. No los aceptes sin mirar. Crea tu propia plantilla, con fondo blanco, colores con contraste suficiente, eje visible y títulos que describen. Cuando otro miembro del equipo haga un gráfico, el resultado será coherente.

Revisa también qué rango usa: si añades filas, el gráfico puede no incluirlas. Un control sencillo es comparar la suma que muestra con la suma de la tabla de origen.

### El gráfico como evidencia en una discusión

Un gráfico bien hecho permite discutir lo que hay detrás. Si alguien no está de acuerdo, debe poder preguntar de dónde salen los datos, qué excluyen y cómo se calculó, y obtener respuesta. Conserva la tabla que lo alimenta junto al gráfico y su versión con fecha. Si más tarde los datos se corrigen, actualiza y anota el cambio. No reemplaces en silencio una imagen que ya circuló: avisa a quienes la recibieron.

### Cuatro preguntas antes de publicar

Antes de enviar un gráfico, contéstalas en voz alta. ¿Qué pregunta responde? ¿Qué conclusión sacará una persona que lo mira diez segundos? ¿Es esa la conclusión correcta? ¿Qué detalle, si lo conociera, la cambiaría? La última pregunta señala qué falta en la nota. Un gráfico que sobrevive a las cuatro tiene buenas probabilidades de ser honesto.

### Jerarquía visual y atención

El ojo va primero a lo más grande, oscuro y contrastado. Úsalo a tu favor: el dato que importa en tono intenso, el resto en gris; el título más grande que los ejes; la fuente pequeña pero legible. Si todo destaca, nada destaca. Si la cuadrícula es tan oscura como las barras, compite con ellas.

La jerarquía también ordena un conjunto de gráficos. En una página, el que responde la pregunta principal va arriba y ocupa más espacio; los de contexto, abajo. No coloques cuatro gráficos del mismo tamaño si no tienen la misma importancia.

### Gráficos para lectores y gráficos para ti

Los gráficos de exploración, que haces para entender, pueden ser feos, densos y numerosos. Los de comunicación, que van a otra persona, se depuran: uno por idea, título claro, lo irrelevante fuera. Mezclar ambos lleva a enviar borradores llenos de líneas a quien necesita una conclusión. Separa las dos fases y guarda los de exploración aparte, con notas sobre lo que descubriste.

### Indicadores con escalas distintas

A veces quieres mostrar juntos ejemplares, dinero y devolución. Sus unidades no se parecen y ponerlos en un mismo eje no tiene sentido. La salida honrada es separar en paneles pequeños, cada uno con su eje y su unidad, alineados por el mismo conjunto de títulos. Si todos los paneles usan el mismo orden de categorías, el lector compara filas sin perderse. Así evitas el doble eje y sus ilusiones.

Cuando necesites resumir varias medidas en una sola imagen, considera si de verdad hace falta un gráfico. Una tabla con los indicadores lado a lado, ordenada por el que manda la decisión y con las cifras fuera de rango marcadas con texto, puede ser más útil que cualquier composición.

### Decidir qué destacar sin torcer

Destacar es legítimo: un editor quiere que se vea la devolución que crece. Torcer es otra cosa: elegir periodo, escala o filtro para que la conclusión parezca más fuerte de lo que los datos permiten. La diferencia se comprueba preguntando si alguien con acceso a todos los datos consideraría justa la imagen. Si tendrías que ocultar algo para que el gráfico funcione, has cruzado la línea.

Una buena práctica es escribir en la nota lo que no favorece tu argumento: «los datos de abril, no incluidos aquí, muestran una recuperación». Quien decide agradece saberlo antes de que otra persona lo señale.

### Reutilizar y versionar gráficos

Los gráficos se copian y pegan en presentaciones, correos y propuestas, donde pierden contexto. Incluye dentro de la imagen el periodo, la fuente y la fecha, no solo en el texto que la acompaña. Guarda el archivo de datos con el mismo nombre que la imagen y una fecha. Cuando alguien te pida «ese gráfico de ventas», podrás entregar la versión correcta y saber si quedó superada.

Si un gráfico va a una propuesta comercial para un tercero, revisa que no revele datos internos o de autores que no deban salir, y que los términos de los datos de terceros permitan reproducirlo.

### Cuando el lector tiene poco tiempo

Una persona que decide revisará tu informe en minutos. Coloca la conclusión en el título del gráfico, el dato clave escrito junto a la barra y el detalle en una tabla al final. No obligues a calcular restas: si la diferencia es lo importante, escríbela. Y no acumules gráficos: tres bien elegidos informan más que doce.

### La escala logarítmica: cuándo y con cuidado

A veces los valores difieren tanto que las pequeñas categorías desaparecen: un título vende miles y otros, decenas. Una **escala logarítmica** separa las magnitudes porque cada paso multiplica en lugar de sumar. Puede ser útil para lectores habituados a ella, pero es fácil de malinterpretar, y en barras engaña porque la longitud deja de representar la cantidad. Si tu audiencia no la conoce, es preferible separar en dos gráficos o mostrar una tabla. Si la usas, rotúlala claramente como logarítmica y explica qué significa una distancia igual.

### Redondear para comunicar

En un gráfico no hace falta escribir 1.247,38 ejemplares. Redondea con un criterio constante y di que están redondeadas, pero calcula con las cifras completas. El redondeo puede hacer que las partes sumen 99 o 101 en lugar de 100: anótalo en la nota para que nadie crea que hay un error, y no «corrijas» un porcentaje para que cuadre. La coherencia entre el gráfico y la tabla que lo respalda importa más que una suma perfecta.

Sé coherente también en unidades: miles en una figura y unidades en la siguiente, sin aviso, llevan a comparaciones erróneas. Si usas «miles», escríbelo en el eje.

### Trabajar con otra persona en el diseño

Un colaborador con oficio gráfico puede mejorar mucho la claridad, siempre que comparta la pregunta y los límites. Entrégale los datos limpios, la pregunta escrita, la conclusión prudente y las restricciones: eje desde cero en barras, contraste, texto alternativo y fuente visible. Pide que no suavice una línea ni reordene categorías sin avisar. Revisa el resultado contra la tabla de origen antes de publicarlo: los errores de transcripción al rediseñar son frecuentes y pasan inadvertidos porque la imagen queda bonita.

### Memoria de decisiones de diseño

Anota en la hoja de documentación por qué elegiste cada forma, escala y color. Puede parecer excesivo, pero evita que dentro de tres meses alguien cambie el eje «para que se vea más» sin saber que existía una razón. Una línea por gráfico basta: «barras desde cero porque se comparan cantidades; gris para todo salvo el título en revisión; sin torta por haber cuatro categorías parecidas». Si el criterio cambia, escribe el cambio y su motivo.

Con el tiempo, ese registro se convierte en la guía de estilo de tu editorial: colores permitidos, forma preferida para cada pregunta, fuente y tamaño mínimo, y la manera de escribir periodos y unidades. Quien llegue después no tendrá que reinventarla, y los informes de distintos meses se podrán comparar de un vistazo.

### Errores de transcripción y cómo detectarlos

Antes de publicar, verifica que los valores del gráfico coinciden con la tabla de origen: suma las barras, revisa el primer y el último valor, confirma que ningún título quedó fuera. Si el gráfico se rehizo en otro programa, contrasta una por una las cifras principales. Es una revisión de dos minutos que evita la corrección pública más incómoda, la de una cifra mal copiada en un documento que ya circuló entre quienes decidieron con ella.

### Gráficos en informes, pantallas e impresos

Un gráfico que se lee en pantalla puede ser ilegible impreso en una columna estrecha. Comprueba el tamaño final: texto legible, líneas visibles, leyendas sin cortar. En una presentación proyectada, aumenta tamaños y reduce elementos. Si el informe va a un editor que lo leerá en el teléfono, barras horizontales y pocos datos funcionan mejor.

## Ejemplo guiado

### Caso: tres gráficos de un mismo conjunto

Conjunto inventado: entregas netas de cuatro títulos en tres meses.

| Título | Enero | Febrero | Marzo | Total |
| --- | --- | --- | --- | --- |
| Faros del sur | 120 | 110 | 105 | 335 |
| Mareas lentas | 90 | 95 | 100 | 285 |
| Cuaderno de boyas | 40 | 55 | 60 | 155 |
| Orillas | 70 | 50 | 42 | 162 |

**Gráfico 1: ¿qué título entregó más en el trimestre?** Barras horizontales ordenadas de mayor a menor: 335, 285, 162, 155. Eje desde cero, valores escritos. Título: «Entregas netas del trimestre por título (ejemplares)». Lectura: *Faros del sur* encabeza; los dos últimos están casi empatados.

**Gráfico 2: ¿cómo evolucionó cada uno?** Cuatro líneas en un eje común o cuatro gráficos pequeños con la misma escala. Lectura: *Faros del sur* y *Orillas* bajan; *Cuaderno de boyas* sube. Precaución: tres meses no hacen una tendencia.

**Gráfico 3: ¿qué parte del total aporta cada título en marzo?** Barra apilada única o tabla: 105, 100, 60, 42, total 307. Participaciones aproximadas 34 %, 33 %, 20 % y 14 %, que suman 101 % por redondeo; anótalo.

**Versión engañosa y corregida.** Antes: barras de marzo para *Faros del sur* y *Mareas lentas* con eje desde 98, título «Faros del sur arrasa». Después: eje desde cero, los dos valores escritos, título «Los dos primeros títulos están casi empatados en marzo», nota con la fuente y el periodo.

**Texto alternativo del gráfico 1.** «Barras horizontales de entregas netas entre enero y marzo: Faros del sur 335, Mareas lentas 285, Orillas 162, Cuaderno de boyas 155».

### Cómo se redacta la lectura

Cada gráfico lleva debajo dos o tres frases con tres partes: qué se ve, qué se puede concluir y qué no. Muestra inventada para el gráfico 2: «Faros del sur entrega algo menos cada mes y Cuaderno de boyas algo más. Con tres meses no se puede afirmar una tendencia; conviene seguir dos o tres meses antes de cambiar la tirada. Las cifras son entregas al canal y no ventas a lector». La lectura no repite los números del gráfico: añade el juicio y el límite.

Si la lectura requiere explicar muchas cosas, el gráfico no está haciendo su trabajo. Vuelve a la pregunta y quizá lo parta en dos.

### Comparar la primera versión y la corregida

Lucía prepara una tabla de cambios entre las dos versiones: el eje ahora parte en cero; se escriben los valores; el título pasa de un juicio («arrasa») a una descripción comparativa; se añaden fuente y periodo; los colores ya no dependen del rojo y el verde y las etiquetas van junto a las barras. Explicar la corrección, y no solo mostrarla, ayuda a que el colaborador entienda por qué el primer gráfico inducía a error, sin que nadie deba sentirse juzgado por haberlo hecho.

### La prueba de lectura, registrada

Lucía muestra el gráfico corregido a una persona que no conoce los datos y le pide: «dime qué ves». La persona responde que los dos primeros títulos están casi iguales y que los otros dos venden bastante menos. Lucía anota la respuesta textual. Si la persona hubiera dicho que un libro «ganó por mucho», habría revisado el título y la escala. La prueba es breve, pero es la única evidencia de que el gráfico comunica lo que quieres y no lo que tú crees que comunica.

### Caso breve: un autor y su gráfico de seguidores

Tomás Vidal, ficticio, quiere mostrar en una propuesta que su audiencia «explota». Su gráfico acumulado sube sin parar. Al cambiar a seguidores nuevos por mes ve que hace seis meses entraban 80 y ahora 30. El acumulado no mentía, pero escondía la desaceleración. Para la propuesta, muestra ambos y explica la diferencia.

## Práctica

### Taller: tres gráficos y una corrección

**Materiales.** Datos limpios de la clase anterior o la tabla del ejemplo; una hoja de cálculo.

**Tiempo.** 100 minutos.

1. **Preguntas (10 min).** Escribe tres preguntas distintas.
2. **Bocetos (10 min).** Dibuja a mano la forma que responde cada una.
3. **Construcción (30 min).** Crea los tres gráficos.
4. **Texto (15 min).** Título, unidades, periodo, fuente, nota.
5. **Accesibilidad (15 min).** Contraste, etiquetas directas, prueba en blanco y negro, texto alternativo.
6. **Corrección (10 min).** Toma o fabrica un gráfico engañoso y corrígelo.
7. **Prueba (10 min).** Pide a otra persona que diga qué ve en cinco segundos.

**Lista de control por gráfico.** Antes de darlo por terminado, marca: pregunta escrita, forma justificada, eje visible, unidad, periodo, fuente, contraste, etiquetas sin depender del color, texto alternativo y lectura con límite. Si falta una, el gráfico aún no está listo.

**Entregables.** `graficos.md` con las imágenes, sus lecturas, textos alternativos y la versión corregida; el archivo de la hoja.

## Ejercicios

### 1. Elige la forma

Para cuatro preguntas, como «¿qué género aporta más?» o «¿cómo cambió el precio medio?», elige el gráfico y justifica.

**Criterio de aceptación:** la justificación nombra la comparación. **Pista:** evolución, categorías, partes o relación.

### 2. Calcula la distorsión

Dos valores, 200 y 210, con eje desde 190. ¿Cuántas veces parece la segunda barra la primera?

**Criterio:** cálculo correcto. **Solución comentada:** las alturas visibles son 10 y 20: parece el doble, cuando la diferencia real es 5 %.

### 3. Título honesto

Reescribe «La campaña disparó las ventas» para un gráfico que solo muestra unidades por semana.

**Criterio:** describe sin causa. **Pista:** «las ventas semanales subieron en las semanas de la campaña».

### 4. Sin color

Convierte un gráfico de cuatro líneas de colores en una versión legible en gris.

**Criterio:** cada serie se identifica sin color. **Pista:** etiquetas al final de cada línea y trazos distintos.

### 5. Doble eje

Construye un ejemplo donde dos series parecen ir juntas solo por los ejes y muéstralas separadas.

**Criterio:** la versión separada cambia la impresión. **Pista:** ajusta los rangos para que coincidan los picos.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Diferencias enormes que no existen | Eje de barras cortado | Empieza en cero |
| Nadie sabe qué se mide | Faltan unidad y periodo | Título y ejes completos |
| Líneas enredadas | Demasiadas series | Pequeños múltiplos |
| Porciones imposibles de comparar | Torta con muchas partes | Barras o tabla |
| Información solo en el color | Sin etiquetas ni patrones | Añade texto y formas |
| El acumulado oculta la caída | Solo se muestra el total | Muestra el periodo |

El error más grave es el que induce una decisión equivocada sin parecer un error, como el eje cortado en una barra. El segundo, más silencioso, es el gráfico que solo se entiende con la explicación de quien lo hizo: cuando circula sin él, cada quien lee lo que quiere.

## Autoevaluación

**1. ¿Por qué las barras deben empezar en cero?**

<details><summary>Respuesta</summary>

Porque la longitud representa la cantidad; si se corta, las proporciones visuales dejan de corresponder a las reales.

</details>

**2. ¿Puede una línea no empezar en cero?**

<details><summary>Respuesta</summary>

Sí, cuando lo relevante es la variación y el eje se muestra claramente; en ventas conviene cautela para no exagerar oscilaciones.

</details>

**3. ¿Qué gráfico usarías para evolución de cuatro títulos?**

<details><summary>Respuesta</summary>

Líneas con un eje común, o cuatro gráficos pequeños con la misma escala si se enredan.

</details>

**4. ¿Qué debe decir un texto alternativo?**

<details><summary>Respuesta</summary>

Tipo de gráfico, qué compara, valores o tendencia principal y conclusión; con tabla si es complejo.

</details>

**5. ¿Cuándo una tabla es preferible?**

<details><summary>Respuesta</summary>

Cuando hacen falta valores exactos, hay pocos datos o unidades distintas.

</details>

**6. ¿Qué es un doble eje y por qué puede engañar?**

<details><summary>Respuesta</summary>

Dos escalas en un mismo gráfico; al ajustarlas se puede hacer que series sin relación parezcan moverse juntas.

</details>

**7. ¿Cómo compruebas que se entiende?**

<details><summary>Respuesta</summary>

Con alguien que no conozca los datos, pidiéndole que diga qué ve en pocos segundos.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Gráfico de barras | bar chart | Compara categorías por longitud. |
| Gráfico de líneas | line chart | Muestra cambio en el tiempo. |
| Nube de puntos | scatter plot | Muestra pares de valores. |
| Pequeños múltiplos | small multiples | Gráficos repetidos con la misma escala. |
| Eje truncado | truncated axis | Escala que no empieza en cero. |
| Texto alternativo | alt text | Descripción de una imagen para quien no la ve. |
| Contraste | contrast | Diferencia de luminosidad entre elementos. |
| Etiqueta directa | direct label | Nombre o valor junto al elemento. |

## Evidencia y criterio de aceptación

**Artefacto:** tres gráficos de un mismo conjunto con título, escala, lectura y una versión corregida de un gráfico engañoso.

Lista de verificación:

- Tres preguntas distintas con su gráfico.
- Unidad, periodo y fuente en cada uno.
- Barras desde cero.
- Legibles sin color y con texto alternativo.
- Versión engañosa y corregida explicadas.
- Prueba con otra persona registrada.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Gráficos de plantilla sin unidades ni lectura |
| Suficiente | Tres gráficos correctos y corregido el engañoso |
| Sólido | Además, accesibilidad completa, prueba de lectura y justificación de formas |

## Límites

La clase no cubre diseño de gráficos interactivos, mapas ni visualización de grandes volúmenes. Las recomendaciones son guías, no leyes: hay convenciones distintas según el campo y el público. Los criterios de accesibilidad mencionados provienen de pautas pensadas para contenido web; verifica la versión vigente y las obligaciones que apliquen en tu país.

Ser honesto con un gráfico es también una cuestión de ética: no elegir el periodo que favorece sin decirlo. Si usas inteligencia artificial para generar un gráfico, comprueba los valores contra la fuente, porque puede inventar o redondear. Respeta las licencias de datos ajenos y cita la fuente en la imagen.

### ¿Qué herramienta debo usar?

La hoja de cálculo basta para aprender. Lo importante son las decisiones: forma, escala, texto y accesibilidad.

### ¿Puedo usar un gráfico ajeno en mi informe?

Solo si la licencia lo permite, citando la fuente y sin alterarlo de forma que cambie su sentido. A menudo es mejor rehacerlo con datos cuya reutilización esté permitida, anotando el origen y lo que modificaste.

### ¿Es trampa elegir colores de la marca?

No, si mantienen contraste suficiente y las series se distinguen sin color. Si la paleta de la marca tiene tonos muy claros, úsalos como fondo de una nota, no como datos.

### ¿Debo poner siempre los valores sobre las barras?

Con pocas barras ayuda. Con muchas, ensucian; muestra el eje y ofrece la tabla.

## Fuentes

- W3C, Pautas de Accesibilidad para el Contenido Web (WCAG) 2.2: uso del color y contraste de texto y gráficos (oficial, consultada el 2026-12-26).
- Edward Tufte, The Visual Display of Quantitative Information: principios clásicos de claridad y honestidad gráfica (sugerida, no consultada en esta versión).
- Darrell Huff, Cómo mentir con estadísticas: ejemplos clásicos de ejes y pictogramas engañosos (sugerida, no consultada en esta versión).
- William Cleveland y Robert McGill, estudios sobre percepción gráfica: base de la preferencia por posiciones y longitudes (sugerida, no consultada en esta versión).
- Alberto Cairo, obras sobre cómo los gráficos informan y engañan (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Se relaciona con Panel de control editorial, con Hojas de cálculo para editores y con Digital publishing, EPUB y accesibilidad.

La siguiente clase, Estadística básica para decisiones editoriales, te ayuda a saber cuándo una diferencia que ves en un gráfico merece confianza y cuándo es solo la variación normal de un título.

---

<div align="center">

**[← Clase 43.08](../../43/08/README.md) · [📘 Bloque 43](../../../partes/43-datos-analitica-y-economia-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 43.10 →](../../43/10/README.md)**

[⏮ Bloque 42](../../../partes/42-historia-del-libro-y-de-la-edicion.md) · [Bloque 44 ⏭](../../../partes/44-critica-y-teoria-literaria.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
