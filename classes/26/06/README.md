<div align="center">

# 📗 Clase 26.06 — Retícula, mancha y márgenes

**Bloque 26 · Tipografía, diseño y producción física · clase 6 de 24**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 26.05](../../26/05/README.md) · [📘 Bloque 26](../../../partes/26-tipografia-diseno-y-produccion-fisica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.07 →](../../26/07/README.md)**

[⏮ Bloque 25](../../../partes/25-software-y-produccion-editorial.md) · [Bloque 27 ⏭](../../../partes/27-digital-publishing-epub-y-accesibilidad.md)

</div>

---

**Roles que más usan esta parte:** [Corrector/a ortotipográfico y de pruebas](../../../roles/corrector-ortotipografico.md) · [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Diseñador/a editorial y maquetador/a](../../../roles/disenador-editorial-maquetador.md) · [Ilustrador/a](../../../roles/ilustrador.md) · [Diseñador/a de cubiertas](../../../roles/disenador-cubiertas.md) · [Especialista en preprensa y producción gráfica](../../../roles/especialista-preprensa.md)

## Antes de empezar

Vienes de afinar la letra y el blanco que hay dentro del texto. En Legibilidad y lectura continua aprendiste a contar caracteres por línea; en Espaciado: interletra, interlínea, justificación, a fijar un interlineado y a reconocer una columna demasiado estrecha. Ahora decides dónde se coloca ese bloque de texto sobre el papel y cuánto aire lo rodea.

Solo necesitas saber sumar, restar y medir con una regla. Los cálculos de esta clase son sencillos; lo delicado es recordar que una página de libro no es una hoja suelta. Vive frente a otra, se dobla en un lomo, la sujetan unas manos y la corta una guillotina que no es exacta al décimo de milímetro.

El caso conductor es el de Fermín Llanquileo, personaje inventado, que edita un libro de relatos de 200 páginas. Su primera maqueta tiene márgenes iguales en los cuatro lados, copiados del procesador de texto. Cuando recibe una prueba encuadernada, descubre que para leer el final de cada línea de las páginas pares y el comienzo de las impares hay que forzar el libro hasta que cruje.

La evidencia de la clase es una **plantilla de página con medidas de márgenes, mancha y columnas para un formato concreto**.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Nombrar las partes de la página doble: formato, mancha, márgenes, lomo, corte, cabeza y pie.
2. Calcular el ancho y el alto de la mancha a partir del formato y los márgenes.
3. Ajustar la altura de la mancha a un número entero de líneas.
4. Decidir el margen interior teniendo en cuenta el número de páginas y la encuadernación.
5. Construir una retícula de una o varias columnas y explicar para qué sirve.
6. Comparar esquemas de márgenes por su efecto en lectura, apariencia y extensión.
7. Comprobar una plantilla con una maqueta física antes de entregarla.

## Por qué importa

Los márgenes parecen espacio desperdiciado y son, a la vista del presupuesto, lo primero que se quiere recortar. Sin embargo cumplen trabajos concretos. Dejan sitio para los pulgares, para que el texto no se hunda en el lomo, para que un corte algo desviado no se coma una letra y para que el ojo encuentre dónde empieza y dónde acaba cada línea.

La retícula, por su parte, ahorra miles de decisiones pequeñas. Si las imágenes, los títulos y las notas se colocan sobre las mismas líneas, el libro se ve ordenado y quien maqueta no tiene que inventar cada página.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Mancha | Resulta del formato menos los márgenes | Define medida, líneas y número de páginas |
| Margen de lomo | Parte queda curvada y oculta | Sin reserva, el texto se esconde |
| Márgenes exteriores | Dan agarre y tolerancia de corte | Protegen lectura y acabado |
| Retícula | Líneas invisibles que repiten posiciones | Da coherencia y rapidez |
| Ritmo vertical | Altura en múltiplos del interlineado | Alinea páginas enfrentadas |

## La idea, paso a paso

### La unidad es la doble página

Cuando abres un libro ves dos páginas a la vez. La izquierda lleva número par y la derecha impar, en los libros que se leen de izquierda a derecha. Se llaman a menudo **verso** y **recto**. Diseñar una página aislada es un error, porque en el libro abierto los dos márgenes interiores se suman en el centro.

Cada página tiene cuatro márgenes. El de **cabeza** es el superior; el de **pie**, el inferior; el de **lomo** o interior es el que da al doblez, y el de **corte** o exterior, el que da al borde por donde se pasa la hoja. En las páginas enfrentadas, interior y exterior se reflejan como en un espejo. Por eso los programas permiten definir «páginas enfrentadas» y hablar de margen interior y exterior en lugar de izquierdo y derecho.

La **mancha**, también llamada caja, es el rectángulo que ocupa el texto. Folios y cornisas suelen quedar fuera de ella, en los márgenes. Esta convención varía: algunas editoriales los incluyen al hablar de caja. Cuando des una medida, di qué incluye.

![Niveles anidados de una página desde el sangrado exterior hasta las líneas de texto, pasando por el formato, los márgenes, la mancha y las columnas](../../../assets/diagramas/clases/26-06-1.svg)

La primera figura muestra la página como niveles, desde lo que se cortará hasta la línea de texto. La conclusión es que cada medida se define dentro de la anterior, de modo que un cambio de formato se propaga hacia dentro. La figura deja de valer para diseños en los que imágenes o fondos rompen la mancha a propósito y llegan al borde: allí el nivel exterior pasa a ser protagonista.

### Formato final y sangrado

El **formato final** o refilado es el tamaño de la página terminada, expresado como ancho por alto: 140 por 210 milímetros, por ejemplo. Los formatos habituales se estudian en la clase sobre formatos y tamaños de libro.

La imprenta imprime en pliegos grandes, los pliega y los corta. Ese corte tiene una pequeña variación. Si un fondo de color debe llegar justo al borde, hay que prolongarlo más allá: es el **sangrado**, que con mucha frecuencia se pide de unos 3 milímetros, aunque cada proveedor fija el suyo. Por la misma razón, el texto y los elementos importantes deben quedar separados del borde por un margen de seguridad. Si un folio está a 3 milímetros del corte, una desviación pequeña lo dejará pegado o mutilado, y además se verá que salta de una página a otra.

### Calcular la mancha

La cuenta básica es una resta. El ancho de la mancha es el ancho de la página menos el margen interior y el exterior. El alto es el alto de la página menos la cabeza y el pie.

Ejemplo, con cifras inventadas para el libro de Fermín: formato de 140 por 210; interior 20, exterior 16, cabeza 16, pie 22. Ancho: 140 menos 36, es decir, 104 milímetros. Alto: 210 menos 38, es decir, 172 milímetros.

Luego ajustas el alto a líneas. Con un interlineado de 13 puntos, y sabiendo que un punto de autoedición mide unos 0,353 milímetros, cada línea ocupa alrededor de 4,59 milímetros. En 172 milímetros caben 37 líneas completas y sobra algo: 37 por 4,59 son unos 169,7. Puedes dejar la mancha en esa altura y pasar el resto al pie, que queda en unos 24,3. Los programas calculan la posición exacta de la primera línea de base, así que comprueba en el tuyo que caben las líneas previstas.

Esta operación evita que una página tenga 37 líneas y la de enfrente 36 con un hueco, y permite que los renglones coincidan a ambos lados del lomo, lo que además disimula la transparencia del papel.

### Del texto a la página, y no al revés

Puedes empezar por los márgenes o por la medida. En un libro de lectura continua es más seguro empezar por la medida. Elige la letra y el cuerpo, decide cuántos caracteres quieres por línea, mide el ancho que eso supone y luego reparte lo que queda del formato. Así los márgenes no dictan una línea demasiado larga.

Si el ancho ideal no cabe, tienes tres salidas: cambiar de formato, ajustar cuerpo o letra, o aceptar menos caracteres. Cada una tiene consecuencias en la extensión. Un ejemplo: estrechar la mancha de 104 a 98 milímetros mantiene la misma letra, baja los caracteres por línea y suma páginas, en una proporción cercana a la reducción de ancho, alrededor de un seis por ciento, antes de contar comienzos de capítulo y finales de párrafo.

### El margen de lomo

Es el más traicionero. En una maqueta plana todo el margen interior se ve. En el libro encuadernado, parte de la hoja se curva hacia el lomo y otra puede quedar pegada o cosida. Lo que la persona percibe como margen es menor que el que dibujaste.

¿Cuánto se pierde? Depende de varias cosas: el número de páginas, porque un libro grueso curva más; el tipo de encuadernación; la rigidez del papel y la dirección de su fibra, es decir, la orientación predominante de las fibras, que afecta a cómo se deja doblar, y el formato, porque un libro pequeño y grueso cuesta más de abrir.

![Comparación entre un libro cosido que abre bastante y un libro encolado que abre menos y necesita más margen de lomo](../../../assets/diagramas/clases/26-06-2.svg)

La comparación recoge una tendencia: los libros cosidos suelen abrir mejor que los simplemente encolados. La conclusión práctica es reservar más margen interior cuando el libro es grueso o encolado. No vale como ley, porque el tipo de adhesivo, el papel y la calidad de la fabricación cambian el comportamiento. La forma de saberlo es pedir una muestra en blanco, llamada a menudo **maqueta** o monstruo, con el mismo papel, páginas y encuadernación.

Las plataformas de impresión bajo demanda publican márgenes mínimos que suelen depender del número de páginas. Esas condiciones cambian y no se consultaron para esta versión: revisa la documentación vigente de la que vayas a usar, anota la fecha de consulta y no confundas un mínimo de aceptación técnica con un margen cómodo.

### Los márgenes exteriores, de cabeza y de pie

El margen de corte es donde descansan los pulgares. Si es muy estrecho, los dedos tapan texto. El de pie suele ser mayor que el de cabeza. Hay una razón óptica, porque un bloque centrado con exactitud geométrica tiende a verse caído, y otra práctica, porque muchas personas sujetan el libro por abajo.

En el margen de cabeza o en el de pie viven la cornisa y el folio. Reserva su sitio desde el principio y fija la distancia al texto, en general de al menos una línea, para que no parezcan parte del párrafo. El folio en el pie exterior se encuentra con facilidad al hojear; centrado, es discreto. Ambas soluciones son válidas.

### Proporciones clásicas

Existe una tradición de construcciones geométricas para situar la mancha. Una de las más citadas, asociada a los estudios de J. A. van de Graaf y difundida por Jan Tschichold, produce en una página de proporción 2 a 3 márgenes en relación 2, 3, 4 y 6 para interior, cabeza, exterior y pie, con una mancha cuya altura iguala el ancho de la página.

Aplicada a 140 por 210, da aproximadamente: interior 15,6; cabeza 23,3; exterior 31,1; pie 46,7; mancha de 93 por 140. Es una página muy generosa y armoniosa. Para el libro de Fermín supondría bastantes más páginas y, además, el interior de 15,6 podría quedar corto en un volumen encolado.

La conclusión es que estas proporciones son un punto de partida para mirar, no una obligación. Nacieron para libros concretos, con sus papeles y encuadernaciones. Úsalas para entender cómo se relacionan los cuatro márgenes y ajusta según uso y costo.

### Folios, cornisas y arranques

Los elementos repetidos son los que más delatan una plantilla mal pensada, porque el lector los ve en cada vuelta de hoja. Decide para cada uno tres cosas: dónde va en la página par, dónde en la impar y en qué páginas desaparece.

Lo habitual es que el folio no se imprima en las páginas en blanco, en la portada ni en otras preliminares, y que la cornisa se omita en la página donde arranca un capítulo, porque el título ya orienta. Las preliminares pueden numerarse aparte o simplemente contarse sin mostrar el número, según la norma de la editorial. Lo que no puede ocurrir es que una página aparezca vacía salvo por una cornisa y un número, como si faltara el texto.

El **arranque de capítulo** es otra posición fija. Muchos libros bajan el comienzo varias líneas para que se perciba una pausa. Esa bajada se mide en líneas enteras y se mantiene en todos los capítulos. Si además cada capítulo empieza en página impar, aparecerán páginas pares en blanco que cuentan para el total: en un libro de 24 relatos cortos, por ejemplo, podrían ser una docena. Permitir que empiecen en cualquier página ahorra papel; empezar en impar da más solemnidad. Es una decisión con costo, y conviene tomarla antes de estimar la extensión.

Los finales de capítulo merecen una mirada. Una última página con dos líneas se ve como un descuido. Se resuelve con los ajustes de párrafo que viste en la clase sobre espaciado, con una línea más o menos en la doble página o con un cambio acordado en el texto, nunca encogiendo la plantilla de ese capítulo.

### Imágenes dentro de la retícula

Cuando hay ilustraciones, decide los tamaños permitidos antes de maquetar. En una página de una sola columna pueden bastar dos: el ancho de la mancha, o la página completa a sangre. En una retícula con columnas y filas habrá más combinaciones, pero siempre definidas. Una imagen de un ancho arbitrario, centrada a ojo, rompe el orden aunque sea de pocos milímetros.

El pie necesita sitio propio. Si la imagen ocupa toda la mancha en alto, el pie caerá en el margen o no cabrá. Reserva las líneas del pie dentro del módulo. Y no coloques rostros ni detalles esenciales en el centro de una doble página: el lomo los parte. Las imágenes que cruzan de una página a la otra necesitan conocer la encuadernación y, en muchos casos, una compensación que te indicará la imprenta.

### Márgenes y número de páginas

El total de páginas suele tener que ajustarse a múltiplos, porque los pliegos se doblan en grupos, con frecuencia de 8, 16 o 32 según el método y la máquina. Pregunta cuál usa tu proveedor. Esto convierte la plantilla en una herramienta de presupuesto: si el libro sale de 210 páginas y el múltiplo es 16, tendrás que elegir entre llegar a 224, con páginas sobrantes, o bajar a 208.

Bajar dos páginas puede lograrse recortando texto o uniendo preliminares. Bajar treinta exige tocar la plantilla: medida, líneas por página o cuerpo. Cada cambio afecta a la lectura, así que compara las opciones con una prueba impresa y no solo con la calculadora. Un ejemplo ilustrativo: si cada página tiene 35 líneas y el libro 6.300 líneas de texto, salen 180 páginas de texto corrido; con 37 líneas, unas 170. A eso hay que sumar preliminares, aperturas y finales. Las cifras son inventadas; el razonamiento sirve para cualquier proyecto.

### Qué es una retícula

Una **retícula** es una estructura de líneas invisibles que divide la página en zonas y dice dónde pueden empezar y terminar las cosas. En una novela puede ser muy simple: una mancha, una posición para el folio, otra para la cornisa y un arranque de capítulo siempre a la misma altura. En un manual con fotografías puede tener varias columnas y filas.

Las **columnas** son divisiones verticales. El espacio entre ellas se llama **corondel** o calle; en algunos contextos también «medianil», palabra que otros reservan para el margen interior, así que aclara. Una regla útil es que el corondel sea claramente mayor que el espacio entre palabras, para que nadie lea de una columna a otra; con frecuencia se usa alrededor de una línea de interlineado.

Los **módulos** son las celdas que resultan de cruzar columnas y filas. Permiten que una imagen ocupe uno, dos o cuatro y que siempre quede alineada con el texto. Las filas deben calcularse en múltiplos de la línea de texto, o las imágenes quedarán a medio renglón.

### Cuántas columnas

Una columna conviene a la prosa continua. Dos pueden servir en formatos grandes, donde una sola daría una medida excesiva, y en índices o glosarios. Tres o más, en revistas, catálogos y obras de consulta, con letra pequeña y en bandera. También existe la solución de una columna principal y una estrecha al costado para notas, pies o definiciones, útil en manuales y ensayos ilustrados, a costa de papel.

La medida manda. En 104 milímetros, dos columnas con 4 de corondel dan 50 milímetros cada una: con letra de texto, poco más de treinta caracteres, demasiado estrecho para justificar. El contraejemplo típico es dividir en dos columnas un libro pequeño «para que parezca serio».

### El ritmo vertical

Todo lo que ocupa altura debería sumar líneas enteras del texto. Si un subtítulo usa su propio interlineado y un espacio arbitrario, las líneas que siguen quedan desplazadas respecto a las de la página de enfrente. La solución es que la suma de espacio anterior, altura del título y espacio posterior sea un múltiplo del interlineado base.

No todo debe alinearse a rajatabla. Las notas y las citas en cuerpo menor pueden seguir su propio ritmo y recuperar el registro al volver al texto.

### Comprobar antes de entregar

![Secuencia de seis pasos para definir formato, medida, márgenes, número de líneas y comprobación física de la plantilla](../../../assets/diagramas/clases/26-06-3.svg)

El orden va de las decisiones que condicionan a las que se ajustan. La conclusión es que la maqueta física es el juez: detecta lo que ninguna cifra anticipa. La secuencia no es de un solo sentido; lo habitual es volver a la medida cuando las cuentas de extensión no cuadran con el presupuesto.

Para la maqueta casera, imprime varias dobles páginas a tamaño real, recorta al formato, apílalas con hojas en blanco hasta el grosor aproximado y sujétalas por el lomo con una pinza o pégalas. No reproduce la encuadernación, pero revela márgenes mezquinos, folios pegados al borde y una mancha que parece caerse.

### Cuando la retícula estorba

La retícula ayuda a decidir, no decide. En un libro álbum, en poesía visual o en un catálogo de arte, habrá páginas que la rompan con intención. Y en la publicación digital reflujable no existe una página fija: márgenes y columnas dependen del aparato y de la persona. La plantilla de esta clase es para impreso o página fija.

## Ejemplo guiado

El caso es ficticio. Fermín prepara «Relatos del canal», 200 páginas estimadas, 140 por 210, encuadernación rústica encolada.

**Antes.** Márgenes de 18 milímetros en los cuatro lados, iguales en todas las páginas. Mancha de 104 por 174. Folio a 5 milímetros del borde inferior. En la prueba encuadernada, parte del margen interior desaparece y el final de los renglones de la izquierda se curva.

**Paso 1: la medida.** Con su letra a 10,5 puntos, quiere alrededor de 65 caracteres. Compone diez líneas de un párrafo propio y comprueba que eso ocurre con unos 102 milímetros. El texto de prueba dice:

> La compuerta chirriaba antes de abrirse, y ese chirrido era la señal para que los niños corrieran a la orilla. Nadie sabía quién la accionaba a esas horas. Mi madre decía que el canal tenía su propio turno de noche.

**Paso 2: reservar el lomo.** Decide 21 milímetros interiores, a la espera de la maqueta en blanco de la imprenta.

**Paso 3: repartir.** Exterior: 140 menos 102 menos 21 da 17. Cabeza: 16. Deja el pie para el final.

**Paso 4: líneas.** Con 10,5 sobre 13,5, cada línea mide unos 4,76 milímetros. Quiere 35 líneas: 166,7 milímetros. Pie: 210 menos 16 menos 166,7, unos 27,3.

**Paso 5: servicio.** Cornisa en el margen de cabeza, a una línea del texto. Folio al pie exterior, a una distancia cómoda del borde, no menor de la que la imprenta indique como segura.

**Paso 6: retícula.** Una columna. Arranque de cada relato en la línea octava, con el título en las líneas anteriores sumando un número entero de renglones.

**La plantilla:**

| Elemento | Medida |
| --- | --- |
| Formato final | 140 × 210 mm |
| Margen de lomo | 21 mm |
| Margen de corte | 17 mm |
| Margen de cabeza | 16 mm |
| Margen de pie | 27,3 mm |
| Mancha | 102 × 166,7 mm |
| Columnas | 1 |
| Texto base | 10,5 / 13,5 puntos, 35 líneas |
| Sangrado | El que pida la imprenta, por confirmar |

**Comprobación de sumas.** Horizontal: 21 más 102 más 17 son 140. Vertical: 16 más 166,7 más 27,3 son 210. Hazla siempre; un error de un dígito pasa inadvertido en pantalla.

**Paso 7: maqueta y después.** Recorta seis dobles páginas y las sujeta con 100 hojas de grosor. Con 21 el texto se lee sin forzar en su simulación; la encuadernación real puede comportarse de otra forma, así que escribe a la imprenta: «Solicito maqueta en blanco de 200 páginas en el papel y encuadernación cotizados para verificar apertura y lomo».

**Segundo formato: la versión con notas.** La editorial estudia una edición escolar en 170 por 240 con columna lateral para vocabulario. Fermín no estira la plantilla anterior. Calcula otra: interior 20, exterior 14, columna principal de 95, corondel de 6 y columna lateral de 35; la suma da 170. Las definiciones van en la lateral, a la altura de la línea donde aparece la palabra. En la prueba descubre que en las páginas con muchas voces difíciles las definiciones no caben y se desplazan, así que fija un máximo por página y lo acuerda con el editor.

### Segundo caso: recortar papel sin ahogar la página

Este caso también es inventado. La editorial pide a Fermín reducir el libro de relatos de 200 a 184 páginas para bajar el costo. La primera propuesta que recibe es quitar 5 milímetros a cada margen. Sobre el papel parece inocua: la mancha crece, caben más caracteres y más líneas.

Fermín revisa los efectos uno por uno. El margen de lomo bajaría de 21 a 16 y el libro, encolado, volvería a esconder texto. El ancho de la mancha pasaría de 102 a 112 milímetros, y la media de caracteres subiría de unos 65 a algo más de 70, todavía aceptable. Decide entonces no tocar el lomo, restar solo 2 al corte, sumar dos líneas por página rebajando el pie y revisar los arranques de relato, que en la plantilla anterior bajaban siete líneas.

La mancha queda en 104 milímetros de ancho y 37 líneas. Con el ancho ganado y las dos líneas, cada página admite alrededor de un 8 por ciento más de texto, porque 104 entre 102 por 37 entre 35 da cerca de 1,08. Eso llevaría las 200 páginas a unas 186; acortar los arranques aporta el resto. Son estimaciones: solo la maqueta completa dirá el número final.

Su respuesta a la editorial presenta las dos alternativas, con lo que cada una sacrifica, y una pregunta: cuánto se ahorra de verdad al pasar de 200 a 184 con esa imprenta y esa tirada. Si el ahorro resulta pequeño, quizá no compense apretar. La plantilla se decide con la cifra en la mano y no con la sensación de que menos páginas siempre es mucho más barato.

## Práctica

**Materiales.** Regla, calculadora, programa de maquetación o papel milimetrado, impresora, tijeras o cúter con cuidado, pinza, tres libros de formatos distintos.

**Tiempo estimado.** Unas dos horas y media.

**Paso 1 (30 minutos).** Mide en tus tres libros formato, cuatro márgenes, mancha, líneas por página y cómo abren. Anota la encuadernación si la reconoces.

**Paso 2 (20 minutos).** Elige un proyecto y un formato. Escribe quién lo lee, cómo lo sujeta y cuántas páginas tendrá.

**Paso 3 (30 minutos).** Fija letra e interlineado, mide el ancho para los caracteres deseados y calcula márgenes, mancha y líneas. Comprueba las sumas.

**Paso 4 (20 minutos).** Dibuja la doble página con columnas, folio, cornisa y arranque de capítulo.

**Paso 5 (30 minutos).** Imprime, recorta, simula el lomo y lee. Ajusta y anota qué cambiaste y por qué.

**Paso 6 (20 minutos).** Estima la extensión del libro completo con un capítulo de prueba y compara con la plantilla alternativa que descartaste.

**Entregable.** `plantilla-de-pagina`: archivo o dibujo acotado, tabla de medidas y nota de comprobación.

## Ejercicios

**Ejercicio 1. Restar.** Página de 150 por 230 con interior 22, exterior 18, cabeza 18 y pie 26. Calcula la mancha. *Criterio de aceptación:* operaciones visibles. *Solución:* ancho 150 menos 40, 110; alto 230 menos 44, 186 milímetros.

**Ejercicio 2. Líneas enteras.** En esa mancha, con interlineado de 14 puntos, calcula cuántas líneas caben. *Criterio:* conviertes a milímetros y redondeas hacia abajo. *Solución comentada:* unos 4,94 milímetros por línea; 186 entre 4,94 da algo más de 37; son 37 líneas, cerca de 182,7, y el sobrante va al pie.

**Ejercicio 3. Canon.** Calcula los márgenes 2, 3, 4, 6 para una página de 160 por 240 usando novenos. *Criterio:* cuatro medidas y mancha. *Solución:* interior 17,8; cabeza 26,7; exterior 35,6; pie 53,3; mancha cercana a 106,7 por 160.

**Ejercicio 4. Lomo.** Explica qué cambiarías si el libro pasa de 120 a 480 páginas. *Criterio:* consideras margen interior, encuadernación y maqueta. *Pista:* piensa también en el peso y el formato.

**Ejercicio 5. Columnas.** Para una mancha de 130 milímetros y corondel de 5, calcula dos y tres columnas y decide para un glosario. *Criterio:* medidas y caracteres aproximados con tu letra. *Solución comentada:* 62,5 y 40 milímetros; la elección depende de la longitud de las definiciones.

**Ejercicio 6. Auditar.** Recibe una plantilla inventada: página de 140 de ancho, interior 14, exterior 14, mancha de 116. Señala el error aritmético y el de diseño. *Criterio:* ambos. *Solución:* 14 más 116 más 14 son 144, no 140; además el interior es estrecho para un libro encolado.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Texto que se hunde en el centro | Margen de lomo calculado en plano | Ampliarlo y pedir maqueta en blanco |
| Folios cortados o desiguales | Demasiado cerca del borde | Respetar la zona segura de la imprenta |
| Filo blanco en imágenes a borde | Falta de sangrado | Prolongar el fondo según las indicaciones |
| Líneas que no coinciden entre páginas | Espacios fuera del ritmo | Ajustar a múltiplos del interlineado |
| Márgenes iguales y aspecto caído | Copia de valores de oficina | Diseñar la doble página |
| Columnas ilegibles | Demasiadas para la medida | Reducir columnas o cambiar formato |
| Presupuesto desbordado | Márgenes generosos sin estimar páginas | Componer un capítulo y extrapolar antes |

El más grave es cambiar el formato o los márgenes cuando el libro ya está maquetado. Todo se recompone: líneas, páginas, índice, referencias, lomo y cubierta. Decide la plantilla con un capítulo representativo, apruébala y solo entonces maqueta el resto.

El segundo es entregar a la imprenta un archivo en tamaño de hoja de oficina con el libro «en medio». El tamaño de página del archivo debe ser el formato final, con el sangrado y las marcas que el proveedor pida.

## Autoevaluación

**1. ¿Qué es la mancha?**

<details><summary>Respuesta</summary>

El rectángulo de la página ocupado por el texto. Se obtiene restando los márgenes al formato. Conviene aclarar si incluye folio y cornisa.

</details>

**2. ¿Por qué el margen interior dibujado no es el que se ve?**

<details><summary>Respuesta</summary>

Porque la hoja se curva hacia el lomo y parte queda cosida o encolada. Cuánto, depende de encuadernación, grosor, papel y formato.

</details>

**3. ¿Para qué ajustar el alto a líneas enteras?**

<details><summary>Respuesta</summary>

Para que todas las páginas tengan el mismo número de renglones y coincidan entre enfrentadas y a ambos lados de la hoja.

</details>

**4. ¿Qué es el sangrado?**

<details><summary>Respuesta</summary>

La prolongación de fondos o imágenes más allá del corte para que no queden filos blancos. Su medida la indica el proveedor.

</details>

**5. ¿Las proporciones clásicas son obligatorias?**

<details><summary>Respuesta</summary>

No. Son un punto de partida; hay que ajustarlas al uso, la encuadernación y el costo.

</details>

**6. ¿Cuándo usarías dos columnas?**

<details><summary>Respuesta</summary>

Cuando el formato daría una línea demasiado larga o en material de consulta, siempre que cada columna conserve una medida legible.

</details>

**7. ¿Qué comprueba una maqueta en blanco?**

<details><summary>Respuesta</summary>

Grosor, peso, apertura y sensación del libro con el papel y la encuadernación previstos.

</details>

**8. ¿Un margen aceptado por una plataforma es un buen margen?**

<details><summary>Respuesta</summary>

No necesariamente; es un requisito técnico. La comodidad se prueba, y las condiciones vigentes se consultan en cada caso.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Formato final | Trim size | Tamaño de la página ya cortada |
| Mancha o caja | Type area | Zona ocupada por el texto |
| Lomo (margen de) | Inside or gutter margin | Margen junto al doblez |
| Corte (margen de) | Outside margin | Margen junto al borde exterior |
| Cabeza y pie | Head and foot | Márgenes superior e inferior |
| Retícula | Grid | Estructura que ordena las posiciones |
| Corondel | Column gutter | Espacio entre columnas |
| Módulo | Module | Celda formada por columnas y filas |
| Sangrado | Bleed | Excedente que se corta |
| Zona segura | Safe area | Área alejada del corte |
| Maqueta en blanco | Blank dummy | Libro de muestra sin imprimir |
| Recto y verso | Recto and verso | Página derecha e izquierda |

## Evidencia y criterio de aceptación

El artefacto es una **plantilla de página con medidas de márgenes, mancha y columnas para un formato concreto**.

Lista de verificación:

- Formato y uso declarados.
- Cuatro márgenes, mancha y columnas acotados en milímetros.
- Sumas horizontal y vertical correctas.
- Número entero de líneas con cuerpo e interlineado indicados.
- Posición de folio y cornisa.
- Supuesto de encuadernación y lo pendiente de confirmar.
- Maqueta impresa y ajuste anotado.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Medidas que no suman o sin doble página |
| Suficiente | Plantilla coherente y justificada |
| Sólido | Además, maqueta física, estimación de extensión y alternativa comparada |

## Límites

No se cubre la imposición de pliegos ni la compensación del desplazamiento que sufren las páginas interiores en cuadernillos gruesos o grapados; eso se habla con la imprenta. Las cifras de los ejemplos son inventadas y no son recomendaciones universales.

Los márgenes mínimos, sangrados y tolerancias son condiciones de cada proveedor y cambian. No se consultaron para esta versión: revísalos en la fuente vigente y anota la fecha. Si una herramienta de inteligencia artificial te calcula una plantilla, rehaz las sumas y verifica los requisitos en el proveedor; declara su uso.

En accesibilidad, márgenes amplios y un libro que abre bien ayudan a quien usa atril, lupa o tiene poca fuerza en las manos. Las construcciones geométricas clásicas son de uso libre como método, pero un diseño concreto ajeno puede estar protegido según la ley aplicable; no es asesoría legal.

### Preguntas frecuentes

**¿Puedo tener márgenes distintos en algunos capítulos?** Es posible y rara vez conviene en prosa. Se justifica en anexos o secciones de consulta, con una plantilla propia y prevista.

**¿Qué unidad uso?** Milímetros para formato y márgenes y puntos para letra e interlineado es una combinación habitual. Indica siempre la unidad.

**¿La cubierta usa la misma plantilla?** No. Tiene lomo, sangrado y zonas propias que dependen del grosor final.

**¿Cómo entrego la plantilla a quien maqueta?** Como archivo con páginas enfrentadas configuradas y, además, como una tabla de medidas en texto. El archivo evita transcripciones y la tabla permite comprobarlo, reconstruirlo en otro programa y entenderlo años después. Añade la fecha, la versión y las preguntas que aún esperan respuesta de la imprenta.

**¿Debo medir el libro impreso cuando llegue?** Sí. Toma varios ejemplares, mide márgenes en páginas del comienzo, del centro y del final, y compara con la plantilla. Las diferencias pequeñas son normales; si son grandes o desiguales, fotografíalas con la regla visible y habla con la imprenta. Lo que aprendas servirá para fijar márgenes en el siguiente proyecto.

## Fuentes

- Jan Tschichold, *The Form of the Book*, Hartley & Marks. Qué respalda: proporciones de página y construcción de la mancha en la tradición del libro (ficha confirmada: https://lccn.loc.gov/91033828; consultada el 2026-12-25; contenido no consultado).
- Josef Müller-Brockmann, *Sistemas de retículas*, Gustavo Gili. Qué respalda: principios de la retícula por columnas y módulos (ficha confirmada: https://services.dnb.de/sru/dnb?version=1.1&operation=searchRetrieve&query=tit%3D%22Sistemas+de+ret%C3%ADculas%22&recordSchema=oai_dc; consultada el 2026-12-25; contenido no consultado).
- Andrew Haslam, *Book Design*, Laurence King. Qué respalda: formatos, márgenes, retículas y su relación con la producción (ficha confirmada: https://lccn.loc.gov/2005035900; consultada el 2026-12-25; contenido no consultado).
- Robert Bringhurst, *The Elements of Typographic Style*, Hartley & Marks. Qué respalda: relación entre proporciones, mancha y ritmo vertical (ficha confirmada: https://lccn.loc.gov/2004053913; consultada el 2026-12-25; contenido no consultado).
- ISO 216, formatos de papel de las series A y B. Qué respalda: la existencia de tamaños normalizados de referencia, que no obligan a los formatos de libro (oficial; ficha confirmada: https://committee.iso.org/standard/36631.html; consultada el 2026-12-25; contenido no consultado; las fichas respaldan la atribución general).

## Conexiones y siguiente paso

Esta clase usa la medida estudiada en Legibilidad y lectura continua y el interlineado de Espaciado: interletra, interlínea, justificación. Se completará con las clases sobre formatos y tamaños de libro y sobre encuadernación rústica, tapa dura, cosido y hot-melt, donde verás por qué un libro abre como abre. También enlaza con las herramientas de maquetación de la parte sobre software.

Ya tienes la página: su letra, su blanco y su lugar. En Jerarquías y estilos de párrafo convertirás esas decisiones en un sistema de estilos que se pueda aplicar a cientos de páginas y modificar sin rehacerlas a mano.

---

<div align="center">

**[← Clase 26.05](../../26/05/README.md) · [📘 Bloque 26](../../../partes/26-tipografia-diseno-y-produccion-fisica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.07 →](../../26/07/README.md)**

[⏮ Bloque 25](../../../partes/25-software-y-produccion-editorial.md) · [Bloque 27 ⏭](../../../partes/27-digital-publishing-epub-y-accesibilidad.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
