<div align="center">

# 📗 Clase 24.05 — Hardcover y POD

**Bloque 24 · Autopublicación y plataformas online · clase 5 de 25**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 24.04](../../24/04/README.md) · [📘 Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.06 →](../../24/06/README.md)**

[⏮ Bloque 23](../../../partes/23-premios-literarios-certamenes-internacionales-y-oportunidade.md) · [Bloque 25 ⏭](../../../partes/25-software-y-produccion-editorial.md)

</div>

---

**Roles que más usan esta parte:** [Autor/a independiente (autopublicado)](../../../roles/autor-independiente.md) · [Publisher y fundador/a de microeditorial](../../../roles/publisher-microeditor.md)

## Antes de empezar

Vienes de estudiar la tapa blanda impresa bajo demanda: ya sabes que cada ejemplar se fabrica cuando alguien lo compra, que el archivo interior y la cubierta se preparan con medidas exactas y que el lomo depende del número de páginas y del papel. La tapa dura usa la misma lógica de fabricación por pedido, pero cambia el objeto. Cambian las piezas, las medidas, los márgenes de seguridad, el costo y, sobre todo, las razones por las que alguien la compra.

El caso que nos acompañará es inventado. Tomás Reyes, personaje ficticio, escribió un libro llamado *El huerto de mi abuela*: relatos breves, recetas y fotografías familiares, de unas 200 páginas. Ya tiene lista la edición en tapa blanda. Dos primas le han dicho que querrían regalarlo en Navidad «en una versión bonita», y Tomás está a punto de pedir la tapa dura sin haber hecho ninguna cuenta. Tu trabajo será ayudarlo a decidir con datos, no con entusiasmo.

Vas a producir una comparativa llamada `tapa-blanda-vs-tapa-dura.md` con los costos, el precio mínimo de cada formato del mismo título, las diferencias de archivo y una decisión escrita. Las cifras de los ejemplos son inventadas para que practiques el cálculo; las reales debes consultarlas en la fuente oficial de cada plataforma y anotar la fecha.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Describir las piezas de un libro en tapa dura y explicar qué función cumple cada una.
2. Comparar los tipos de cubierta que ofrece la impresión bajo demanda y sus consecuencias de diseño.
3. Adaptar un archivo interior y una cubierta de tapa blanda a los requisitos de una tapa dura sin asumir que sirven las mismas medidas.
4. Calcular el precio mínimo de dos formatos del mismo título a partir de supuestos explícitos.
5. Decidir si una edición en tapa dura se justifica para un público concreto y argumentarlo.
6. Planificar la prueba física de una tapa dura con los puntos de revisión que la diferencian de una rústica.

## Por qué importa

La tapa dura tiene un prestigio que confunde. Parece que un libro «de verdad» debería tenerla, y por eso muchos autores la añaden sin preguntarse si alguien la comprará. El resultado típico es un precio alto, un archivo de cubierta mal calculado, una prueba que no se pidió y una ficha con dos formatos que se contradicen. También ocurre lo contrario: un libro pensado para regalar, para consultar mucho o para durar pierde una oportunidad clara porque su autor ni siquiera estudió la opción.

Decidir bien aquí exige unir tres cosas que suelen ir separadas: conocer el objeto, conocer los límites técnicos del servicio y hacer la cuenta económica. Ninguna por sí sola basta.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Anatomía de la tapa dura | Cartones, forro, guardas y bloque interior | Cada pieza tiene medidas y fallos propios |
| Tipos de cubierta | Laminada, tela, sobrecubierta | Cambian diseño, costo, riesgo y lectura del objeto |
| Restricciones del servicio | Tamaños, páginas, tintas y países admitidos | Pueden obligar a rediseñar o descartar el formato |
| Costo y precio | Impresión más comisión determinan el piso | Un precio bajo el piso pierde dinero o no se puede publicar |
| Público y ocasión | Regalo, consulta, colección, biblioteca | Sin demanda concreta, el formato es un gasto de trabajo |

## La idea, paso a paso

### Qué es, físicamente, una tapa dura

Un libro en **tapa dura** (en inglés, *hardcover* o *case bound*) es un bloque de páginas unido a una estructura rígida llamada tapa o cartoné. La diferencia con la rústica no es solo que la cubierta esté más gruesa: es una construcción distinta. En una tapa blanda, las páginas se encolan directamente por el lomo a una cartulina que las abraza. En una tapa dura, el bloque se fabrica aparte y después se une a las tapas mediante las **guardas**, las hojas dobladas que van pegadas por un lado al cartón y por el otro a la primera o la última página.

Esta construcción produce varias consecuencias que conviene entender antes de diseñar. La primera es que las tapas sobresalen un poco respecto del bloque de páginas. Ese borde que ves alrededor se llama ceja, y protege el papel de los golpes. La segunda es que hay una zona de bisagra, una pequeña hendidura junto al lomo por donde la tapa se abre. Todo lo que pongas cerca de la bisagra se puede doblar, arrugar o quedar visualmente comido. La tercera es que el lomo puede ser más ancho que en rústica para el mismo número de páginas, porque se suman el grosor de los cartones y del forro.

![Capas anidadas de un libro en tapa dura: sobrecubierta opcional, cartones forrados, guardas y bloque de páginas en el centro](../../../assets/diagramas/clases/24-05-1.svg)

La figura muestra las piezas como capas que se envuelven unas a otras. La conclusión que sostiene es que una tapa dura es un sistema: un problema en la capa exterior (la sobrecubierta mal medida) no se arregla en la interior, y viceversa. Deja de valer como descripción exacta de cualquier libro concreto: muchos no llevan sobrecubierta, algunos no tienen costura sino encolado, y las guardas pueden ser blancas o impresas según lo que el servicio permita.

Fíjate también en una diferencia entre lo que un impresor tradicional puede hacer y lo que ofrece la impresión bajo demanda. En una tirada offset se puede elegir cartón, tela, cabezada, cinta de señalar, estampado metálico y muchas otras cosas. En impresión bajo demanda el catálogo es mucho más corto, porque cada ejemplar debe salir de una línea automatizada que fabrica un libro distinto tras otro. Si en tu imaginación el libro tiene cinta de tela y lomo redondeado, comprueba primero que el servicio lo ofrezca; muchas veces no.

### La encuadernación por dentro: cosido o encolado

Cuando alguien imagina una tapa dura suele imaginar páginas cosidas. No siempre es así. El bloque puede estar **cosido** (los pliegos se unen con hilo antes de fijarse a las tapas) o **encolado** (las hojas se unen por el canto con adhesivo, igual que en una rústica, y luego se les añade la tapa). El cosido permite que el libro se abra mejor y resista más el uso repetido. El encolado es más barato y frecuente en la producción por pedido.

Esto importa para la promesa que haces al lector. Si escribes en la descripción que el libro es «una edición cosida para toda la vida» sin saber cómo se fabrica, puedes estar afirmando algo falso. La regla es simple: describe solo lo que has verificado en la documentación del servicio o en el ejemplar de prueba que tienes en la mano. Puedes abrir la prueba por el centro y mirar si se ve hilo entre los cuadernillos; si no estás seguro, no lo anuncies.

También importa para el diseño interior. Un bloque encolado y grueso se abre con resistencia, y el texto cercano al lomo se curva y se lee peor. El margen interior (llamado margen de encuadernación o medianil) debe compensarlo.

### Tipos de cubierta: la decisión más visible

En impresión bajo demanda aparecen, según la plataforma, tres grandes familias.

La primera es la **tapa laminada impresa** (*case laminate* o *printed case*). La ilustración y el texto se imprimen en un papel que se lamina y se pega sobre el cartón. No hay piezas sueltas. Es la opción más habitual en libros de texto, libros infantiles, recetarios y muchos libros de no ficción. Su ventaja es la sencillez: un solo arte final, resistencia razonable y nada que se pierda. Su límite es que la laminación (brillante o mate) define buena parte de la sensación al tacto, y que las esquinas y los bordes se desgastan con los golpes.

La segunda es la **tela o similar tela con sobrecubierta** (*cloth with dust jacket*). El cartón va forrado con un material de aspecto textil y, encima, se coloca un papel suelto con solapas: la sobrecubierta. Exige dos decisiones de diseño (qué se ve en la tela y qué en la sobrecubierta) y dos ocasiones de equivocarse. A cambio, ofrece el objeto más reconocible como libro de librería. La sobrecubierta sufre: se rompe en los bordes, se desplaza y puede llegar arrugada.

La tercera es la **tela sin sobrecubierta**, a veces con texto estampado en el lomo. Es sobria y elegante, pero la portada queda casi sin imagen, lo que en una tienda en línea obliga a pensar qué se mostrará en la miniatura.

![Comparación de tapa laminada impresa, tela con sobrecubierta y tela estampada según imagen, protección y complejidad](../../../assets/diagramas/clases/24-05-3.svg)

La comparación permite ver que cada acabado reparte de forma distinta el trabajo y el riesgo. No dice cuál es mejor: la respuesta depende del libro, del público y de lo que el servicio permita en tu país y en tu tamaño de página. Deja de valer si la tomas como lista cerrada, porque las opciones disponibles cambian y algunos servicios ofrecen solo una.

A fecha de redacción, el servicio de autopublicación de Amazon ofrece tapa dura laminada y no sobrecubierta, mientras que otros proveedores, como IngramSpark, ofrecen también tela y sobrecubierta. Verifica vigencia: es exactamente el tipo de dato que cambia.

### Las restricciones técnicas mandan antes que el gusto

Antes de diseñar, responde cuatro preguntas en la documentación oficial.

¿Qué **tamaños de corte** se admiten? La tapa dura suele tener menos tamaños que la rústica. Si tu tapa blanda usa un formato que no existe en tapa dura, tendrás que maquetar de nuevo el interior. Cambiar el tamaño cambia la paginación; cambiar la paginación cambia el índice, las referencias internas y el ancho del lomo.

¿Cuál es el **rango de páginas**? Hay un mínimo, porque un bloque demasiado delgado no se puede encuadernar en tapa dura, y un máximo. Un cuaderno de 40 páginas puede existir en rústica y no en cartoné.

¿Qué **tintas y papeles** se permiten? El color en tapa dura puede encarecer mucho el ejemplar, y a veces un tipo de papel disponible en rústica no lo está aquí.

¿En qué **países y tiendas** se distribuye este formato? Puede que la tapa blanda se venda en más mercados que la dura. Si tus lectores están en un país sin fabricación o sin distribución de tapa dura, el formato no les llega, o llega con envíos caros.

Si cualquiera de estas cuatro respuestas es negativa, no discutas todavía el color del lomo. Decide primero si cambias el libro para que quepa en el formato o si descartas el formato.

### Márgenes, bisagra y lomo: por qué no sirve la cubierta de la rústica

El error más común es tomar la cubierta de la tapa blanda y «estirarla». No funciona por razones geométricas. La cubierta de tapa dura laminada tiene que envolver los cartones y volver hacia dentro; ese borde que se pliega se conoce como solape o envoltura (*wrap*). Es una banda ancha, mucho más que el sangrado de una rústica, que quedará escondida bajo las guardas. Además, junto al lomo hay una zona de bisagra donde no debe ir texto ni nada importante.

Por eso la regla es: genera una **plantilla nueva** con los datos exactos (tamaño de corte, número de páginas, papel) usando la herramienta que ofrezca el servicio, y coloca el diseño sobre ella. En la plantilla verás zonas señaladas: lo que se pliega, lo que es visible, la zona de seguridad y la posición del código de barras. Respeta esas zonas, aunque en tu pantalla parezca que sobra mucho espacio.

Un ejemplo. Tomás diseñó la portada de la rústica con el título a una distancia pequeña del borde superior, con una fotografía que llegaba hasta el corte. Al trasladarla a tapa dura sin plantilla, la fotografía queda bien en pantalla, pero en el objeto real el borde de la imagen se pliega hacia dentro y la cabeza de la abuela, que estaba cerca del borde, desaparece tras el cartón. No es un fallo del impresor: el archivo pedía exactamente eso.

El **lomo** merece atención aparte. Su ancho en tapa dura no es el de la rústica. Depende de las páginas, del papel y de la estructura de la tapa. Un título que en rústica cabía con holgura puede necesitar otra composición. Y si el lomo es muy estrecho, puede que ningún texto se lea o que el servicio no permita ponerlo.

El **interior** tampoco es idéntico. Comprueba el margen interior que exige el servicio para tu número de páginas en tapa dura, y añade comodidad si el bloque abre con dificultad. Revisa también si las guardas ocupan la primera y última hoja visibles; en algunos servicios son hojas adicionales y en otros afectan a lo que el lector ve primero.

### Sobrecubierta: un segundo diseño, no un adorno

Si el servicio ofrece sobrecubierta, trátala como un producto aparte. Tiene portada, lomo, contracubierta y dos solapas. Las solapas suelen llevar la sinopsis en la delantera y la biografía en la trasera, aunque no es obligatorio. Debe coincidir con las dimensiones del cartón, con un poco de holgura, y el texto del lomo debe alinearse con el lomo real.

El problema de la sobrecubierta es que multiplica los puntos de desajuste: si la mide mal el archivo, se desliza; si el texto del lomo está descentrado, se nota de inmediato en una estantería. También hay que decidir qué ocurre cuando se quita: ¿la tela lleva algo?, ¿la tapa impresa repite la imagen? Muchos lectores retiran la sobrecubierta para leer, y lo que queda debe seguir identificando el libro.

### El costo: por qué la tapa dura sale más cara

El costo de un ejemplar por pedido combina, de forma simplificada, una parte fija por libro y una parte que crece con las páginas, más lo que añada el acabado. La tapa dura sube la parte fija (cartones, forro, guardas, una operación más de encuadernación) y a veces también la parte por página. Si además es color, la diferencia se amplía.

Con la regalía calculada como porcentaje del precio de venta menos el costo de impresión, el precio mínimo para no perder es el que hace que la regalía sea cero:

> precio mínimo = costo de impresión / porcentaje de regalía

Veamos con cifras **inventadas**, solo para aprender el mecanismo. Supón un porcentaje de regalía del 60 %.

| Formato | Costo de impresión (ficticio) | Precio mínimo | Precio probado | Regalía por ejemplar |
| --- | --- | --- | --- | --- |
| Tapa blanda | 4,20 | 4,20 / 0,60 = 7,00 | 14,00 | 14,00 × 0,60 − 4,20 = 4,20 |
| Tapa dura | 9,60 | 9,60 / 0,60 = 16,00 | 24,00 | 24,00 × 0,60 − 9,60 = 4,80 |

Observa dos cosas. La primera: el precio mínimo de la tapa dura es más del doble del de la rústica. La segunda: para ganar casi lo mismo por ejemplar, Tomás debe pedir 24 en lugar de 14. La pregunta ya no es si la tapa dura es bonita, sino si sus lectores pagarán diez unidades más por ella.

La fórmula real puede incluir impuestos al consumo descontados antes de aplicar el porcentaje, tasas distintas según la tienda o el canal, descuentos al mayorista y conversiones de moneda. Úsala como punto de partida y ajústala con las condiciones vigentes del canal que uses.

### Quién compra una tapa dura

La demanda de tapa dura no es universal. Suele aparecer en ocasiones y usos concretos.

El **regalo** es el más claro: quien compra quiere un objeto que se vea cuidado. El **uso intensivo** es otro: recetarios, manuales de consulta o libros que se abren en la cocina, en el taller o en el aula necesitan resistir. La **colección** también: lectores de una serie que ya poseen los volúmenes anteriores en cartoné. Y las **bibliotecas** pueden preferirla por durabilidad, aunque sus compras siguen reglas propias y conviene preguntar antes de suponer.

En cambio, para una novela corta de un autor sin público previo, dirigida a lectura en transporte, la tapa dura suele tener poco sentido: es más cara, pesa más y nadie la pidió.

La forma de averiguar la demanda no es preguntar «¿te gustaría una tapa dura?», porque casi todos responden que sí cuando no hay precio. Pregunta mejor: «La versión en tapa blanda costará tanto y la tapa dura tanto. ¿Cuál comprarías y para qué?». Si haces preventa o lista de espera, pide una señal más fuerte que un comentario amable.

![Secuencia de cinco preguntas para decidir si conviene una edición en tapa dura: público, uso, disponibilidad técnica, precio y sostenimiento](../../../assets/diagramas/clases/24-05-2.svg)

El flujo ordena las preguntas de la más barata de responder a la más costosa. Si la primera respuesta es vaga, puedes detenerte sin haber diseñado nada. La conclusión que sostiene es que la tapa dura se gana con razones, no se añade por costumbre. No vale como regla matemática: hay proyectos, como una edición limitada para una celebración familiar, donde el objetivo no es la rentabilidad y la decisión razonable es hacerla igual, sabiendo lo que cuesta.

### Cómo convive con las demás ediciones

Cuando añades tapa dura, el libro pasa a tener al menos dos ediciones impresas. Cada una necesita su propio identificador si se vende como producto distinto. El contenido debe ser coherente: si corriges una errata en la rústica y no en la dura, habrá dos versiones que difieren sin que nadie lo sepa. Lleva un registro de versiones de archivo con fecha.

También hay que cuidar las fechas y el orden de salida. Algunas editoriales lanzan primero la tapa dura y después la rústica para aprovechar a quienes pagan más por tenerlo pronto. En autopublicación esa estrategia rara vez compensa si no hay un público que espere el libro, y puede frustrar a quien solo quiere leerlo. Lanzar ambas a la vez es una opción más simple.

La ficha de cada tienda debe decir con claridad cuál es cuál. Una tienda puede agrupar formatos bajo un mismo título; revisa que la descripción, el autor, el subtítulo y el número de páginas no se contradigan.

### Preparar el archivo de cubierta paso a paso

Un procedimiento ordenado evita la mayoría de los desastres. Primero, cierra el interior: número definitivo de páginas, papel y tinta elegidos. Si todavía estás corrigiendo texto, no calcules el lomo. Segundo, genera la plantilla del servicio para esos datos y guárdala con un nombre que incluya la fecha. Tercero, coloca la plantilla en una capa bloqueada de tu programa de diseño y arma el arte encima. Cuarto, revisa la resolución de las imágenes al tamaño real al que se imprimirán: una fotografía que se veía nítida en la rústica puede quedar ampliada en una tapa más grande y perder detalle. Quinto, sitúa textos y elementos importantes dentro de la zona segura y lejos de la bisagra. Sexto, apaga la capa de la plantilla antes de exportar, para que no se imprima. Séptimo, exporta en el formato y con las características que pida el servicio, con las fuentes incrustadas. Octavo, abre el archivo exportado y míralo completo, ampliado, antes de subirlo.

El sexto paso parece obvio y falla a menudo: aparecen cubiertas impresas con líneas guía de colores porque la plantilla quedó visible. El octavo también se omite por cansancio, y es el único momento en que ves lo que realmente vas a enviar.

### Comunicar el formato sin prometer de más

La ficha de la tapa dura debe decir qué recibe la persona. «Tapa dura laminada mate, interior en blanco y negro, fotografías impresas en grises» es informativo. «Edición de lujo para coleccionistas» no dice nada comprobable y crea expectativas que un ejemplar fabricado por pedido puede no cumplir. Cuando las fotografías se imprimen en blanco y negro sobre papel de texto, conviene advertirlo, porque quien compra un libro de recuerdos puede esperar color y papel brillante.

Piensa también en la imagen de la ficha. Las tiendas suelen generar la miniatura a partir del archivo de cubierta, y en tamaño pequeño el lector no distingue una tapa dura de una blanda. La etiqueta del formato y la descripción tienen que hacer ese trabajo. Si usas una fotografía del objeto físico en tu sitio o en redes, que sea de tu ejemplar real y no de un montaje que muestre acabados que no existen.

### La prueba física es distinta

Una tapa dura necesita su propia prueba. No basta con haber aprobado la rústica. Al recibirla, revisa: que las tapas no estén torcidas ni combadas; que el texto del lomo esté centrado; que la imagen de portada no quede cortada en el pliegue; que la bisagra abra sin romper el forro; que las guardas estén bien pegadas sin burbujas; que el bloque esté alineado; que el texto interior cercano al lomo se lea sin forzar el libro; que la laminación no tenga rayas ni se levante en las esquinas.

Haz además una prueba de uso: ábrelo sobre una mesa, déjalo abierto, llévalo en una mochila unos días. Si es un recetario, comprueba si se mantiene abierto mientras cocinas. Esa información no sale de ningún archivo.

Fotografía los defectos con luz natural y una regla al lado. Separa los que provienen de tu archivo (imagen mal situada) de los que provienen de la fabricación (tapa combada). Los primeros se corrigen en el archivo; los segundos se reclaman al servicio según su procedimiento.

### Cuando el libro está ilustrado

Los libros con muchas imágenes merecen una advertencia propia. La tapa dura invita a pensar en un libro de arte, pero la impresión bajo demanda tiene límites de color, de papel y de tamaño que pueden hacer que las fotografías se vean planas o con dominantes. Antes de prometer una edición ilustrada, pide una prueba de color con las imágenes más difíciles: piel, sombras profundas, fondos uniformes. Si el resultado no alcanza, considera imprimir una tirada en un impresor tradicional con papel elegido, aceptando sus costos e inventario, algo que estudiarás al comparar impresión bajo demanda con tirada.

## Ejemplo guiado

### Caso 1: la decisión de Tomás

El siguiente desarrollo usa personajes y cifras ficticias.

**Paso 1, demanda.** Tomás pregunta a doce personas de su entorno y a una pequeña lista de lectores. Les muestra la portada y dos precios. Cinco dicen que comprarían la tapa dura como regalo; cuatro, la blanda; tres no comprarían ninguna. Tomás anota que su círculo no representa al público general y que las intenciones declaradas no son ventas.

**Paso 2, viabilidad técnica.** Consulta la documentación del servicio y anota, con fecha, que su tamaño de corte no está disponible en tapa dura. Tiene dos opciones: cambiar el tamaño de ambas ediciones o maquetar solo la dura en un tamaño cercano. Elige maquetar la dura aparte y deja la rústica como está. Anota que ahora debe mantener dos interiores.

**Paso 3, cubierta.** El servicio ofrece solo tapa laminada. Descarta la idea de la sobrecubierta, que había dibujado en una libreta. Genera la plantilla nueva para sus 208 páginas y el papel elegido.

**Paso 4, diseño.** En la primera versión, el título «El huerto de mi abuela» quedaba cerca de la bisagra. Lo desplaza hacia la derecha, dentro de la zona segura. La fotografía que sangraba hasta el borde se amplía para que lo que se pliegue sea fondo de tierra y no rostros.

> Antes: título pegado al borde izquierdo de la portada; cara de la abuela a poca distancia del corte superior.
> Después: título con aire a ambos lados; fotografía con margen generoso arriba y abajo, donde solo queda cielo y suelo.

**Paso 5, precio.** Con sus cifras de práctica, el precio mínimo de la dura es 16,00 y decide probar 22,00, que deja una regalía de 3,60 frente a 4,20 de la rústica a 14,00. Acepta ganar menos por ejemplar en la dura porque cree que se venderá como regalo y quiere que sea accesible a su familia.

**Paso 6, criterio de salida.** Escribe: «Si tras la primera Navidad la tapa dura no ha vendido, mantengo el archivo pero dejo de promocionarla». Fija una fecha de revisión.

**Paso 7, prueba.** Recibe el ejemplar y descubre que las fotografías en blanco y negro se ven más oscuras que en pantalla. Ajusta las imágenes, pide otra prueba y solo entonces publica.

La decisión final de Tomás no es «la tapa dura es mejor», sino «la tapa dura se justifica para el regalo, con un margen menor y una revisión fechada».

### Caso 2: un manual que no debe hacerse en tapa dura

Inés Salas, personaje inventado, escribió una guía breve de 90 páginas sobre cómo organizar un club de lectura. Quiere tapa dura «porque se ve profesional». Haces las preguntas del flujo.

¿Quién la pediría? Coordinadores de clubes, que la consultan, la marcan y la fotocopian en la medida que la ley lo permita. Prefieren algo ligero que se pueda llevar a la reunión. ¿Se puede fabricar? Sí, si cumple el mínimo de páginas del servicio. ¿Cubre su costo? Con las mismas cifras de práctica, el piso se sitúa en un nivel que hace que la guía cueste casi como un libro extenso. ¿Puede mantenerla? Tendría dos archivos de una obra que planea actualizar cada año.

La conclusión es no hacerla. Inés invierte ese tiempo en una rústica bien maquetada con márgenes amplios para anotar y un archivo digital con plantillas. Lo importante es que la negativa queda justificada con las mismas preguntas que habrían justificado un sí.

## Práctica

### Taller: comparativa de dos formatos del mismo título

**Materiales.** El interior y la cubierta de tu tapa blanda (o los datos de un libro ficticio: tamaño, páginas, papel y tinta), una hoja de cálculo, la documentación oficial de un servicio de impresión bajo demanda que ofrezca tapa dura, y un libro en tapa dura de tu casa o de una biblioteca para observar.

**Tiempo.** Unos 90 minutos.

1. **Observa un objeto (10 min).** Toma una tapa dura real. Mide cuánto sobresalen las tapas, localiza la bisagra, mira si el bloque está cosido y anota dos defectos o aciertos.
2. **Consulta restricciones (20 min).** Anota tamaños admitidos, rango de páginas, papeles, tintas, tipos de cubierta y países. Junto a cada dato, la fecha de consulta.
3. **Compatibilidad (10 min).** Marca si tu rústica cumple cada requisito o qué habría que cambiar.
4. **Plantilla (15 min).** Genera la plantilla de cubierta para tu número de páginas y superpón un boceto de tu portada. Señala qué elementos caen en zonas de riesgo.
5. **Cálculo (20 min).** En la hoja, calcula para ambos formatos costo de impresión, precio mínimo y regalía en tres precios. Escribe la fórmula que usaste.
6. **Demanda y decisión (15 min).** Redacta una pregunta de validación con precios, di a quién la harías y escribe la decisión provisional con su criterio de revisión.

**Entregables.** `tapa-blanda-vs-tapa-dura.md` con la tabla de restricciones, los cálculos y la decisión; `costos.csv` o la hoja equivalente; `plantilla-anotada.png` o un boceto con las zonas marcadas.

Si no tienes un libro propio, usa este supuesto ficticio: cuentos ilustrados en blanco y negro, 160 páginas, tamaño que encuentres admitido en ambos formatos, con un público de docentes de primaria.

## Ejercicios

### 1. Nombra las piezas

Dibuja una tapa dura abierta y rotula tapa, lomo, bisagra, ceja, guardas y bloque. Escribe junto a cada pieza un fallo posible.

**Criterio de aceptación:** seis rótulos correctos y seis fallos distintos y verosímiles. **Pista:** piensa en qué parte se rompe primero en los libros de biblioteca.

### 2. Precio mínimo

Con un costo de impresión inventado de 11,40 y una regalía del 60 %, calcula el precio mínimo y la regalía a 27,00.

**Criterio:** muestra la operación. **Solución comentada:** el mínimo es 11,40 / 0,60 = 19,00. A 27,00, la regalía es 27,00 × 0,60 − 11,40 = 16,20 − 11,40 = 4,80. Si hubiera impuestos incluidos en el precio, habría que descontarlos antes, y el resultado sería menor.

### 3. Detecta el riesgo de diseño

Describe una portada de rústica con tres elementos que fallarían al convertirse en tapa dura y cómo los moverías.

**Criterio:** cada riesgo se relaciona con el pliegue, la bisagra o el lomo. **Pista:** texto cerca del borde, imagen que termina justo en el corte, título de lomo demasiado largo.

### 4. Demanda con precio

Redacta una encuesta de cuatro preguntas para saber si conviene la tapa dura de un título concreto.

**Criterio:** al menos una pregunta incluye los dos precios y ninguna induce la respuesta. **Pista:** evita «¿no te encantaría?»; pide que elijan y expliquen para qué.

### 5. Argumenta el no

Elige un libro tuyo o inventado donde la tapa dura no convenga y escribe cinco frases que lo demuestren.

**Criterio:** incluye una razón de público, una técnica o económica y una de mantenimiento. **Pista:** un libro que se actualiza a menudo tiene un costo oculto al multiplicar formatos.

### 6. Protocolo de prueba

Escribe una lista de diez comprobaciones para el ejemplar de prueba de una tapa dura laminada.

**Criterio:** cada punto se puede responder sí o no mirando o manipulando el objeto. **Pista:** separa archivo de fabricación para saber a quién reclamar.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Portada cortada o texto en el pliegue | Se reutilizó la cubierta de la rústica | Generar plantilla específica y rediseñar sobre ella |
| Tamaño no disponible al subir | No se consultaron las restricciones antes de maquetar | Verificar tamaños y páginas antes de decidir el formato |
| Precio que no cubre la impresión | Se copió el precio de la rústica más un poco | Calcular el precio mínimo con la fórmula del canal |
| Dos ediciones con textos distintos | Correcciones aplicadas solo a una | Registro de versiones y corrección en ambas |
| Descripción que promete cosido o tela | Se supuso el acabado | Describir solo lo verificado en la prueba |
| Fotografías oscuras o planas | Se confió en la pantalla | Pedir prueba de color y ajustar imágenes |
| Formato que nadie compra | Se añadió por prestigio | Validar demanda con precios antes de producirlo |

El más grave es el primero, porque produce ejemplares defectuosos que llegan a lectores. Además suele descubrirse tarde, cuando ya hay reseñas que mencionan el problema. La plantilla y la prueba física son baratas comparadas con esa consecuencia.

El de la descripción merece comentario aparte: no es solo un descuido estético. Prometer un acabado que el objeto no tiene puede motivar devoluciones y reclamos, y según la ley aplicable puede considerarse información engañosa al consumidor. No es asesoría legal, pero sí una razón para describir con sobriedad.

## Autoevaluación

**1. ¿Por qué no sirve la cubierta de una rústica para una tapa dura?**

<details><summary>Respuesta</summary>

Porque la tapa dura envuelve cartones rígidos, tiene un borde que se pliega hacia dentro, una bisagra junto al lomo y un ancho de lomo distinto. Las zonas visibles y de seguridad cambian, así que hace falta una plantilla propia.

</details>

**2. ¿Qué cuatro restricciones consultarías antes de diseñar?**

<details><summary>Respuesta</summary>

Tamaños de corte admitidos, rango de páginas, tintas y papeles disponibles, y países o tiendas donde se fabrica y distribuye el formato. Cualquiera puede obligar a cambiar el libro o descartar la opción.

</details>

**3. Con costo 8,00 y regalía del 60 %, ¿cuál es el precio mínimo y qué significa?**

<details><summary>Respuesta</summary>

8,00 / 0,60 ≈ 13,34 (redondeando hacia arriba). Es el precio en el que la regalía es cero; por debajo se perdería dinero o la plataforma no permitiría publicar. No es el precio recomendado.

</details>

**4. ¿Qué diferencia hay entre preguntar si gusta la tapa dura y preguntar cuál compraría con precios?**

<details><summary>Respuesta</summary>

La primera no tiene costo para quien responde y casi siempre obtiene un sí. La segunda obliga a comparar un sacrificio real y da una señal más útil, aunque sigue siendo una intención y no una venta.

</details>

**5. ¿Cuándo puede ser razonable hacer una tapa dura que no sea rentable?**

<details><summary>Respuesta</summary>

Cuando el objetivo no es el ingreso: una edición de recuerdo familiar, un regalo institucional o un proyecto de colección. Debe decirse explícitamente y conocerse el costo asumido.

</details>

**6. ¿Qué revisarías primero en el ejemplar de prueba?**

<details><summary>Respuesta</summary>

Que la portada no quede cortada en el pliegue, que el texto del lomo esté centrado, que la bisagra abra sin dañar el forro, que las guardas estén bien pegadas y que el texto junto al lomo se lea sin forzar.

</details>

**7. ¿Por qué añadir un formato tiene un costo aunque no pagues inventario?**

<details><summary>Respuesta</summary>

Porque hay que mantener archivos, identificador, ficha, pruebas y correcciones coherentes. El trabajo y el riesgo de inconsistencia existen aunque no se imprima ningún ejemplar por adelantado.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Tapa dura | hardcover, case bound | Encuadernación con tapas rígidas unidas al bloque de páginas. |
| Guardas | endpapers | Hojas que unen el bloque interior con las tapas. |
| Ceja | square | Parte de la tapa que sobresale respecto del bloque de páginas. |
| Bisagra | hinge, joint | Hendidura junto al lomo por donde se abre la tapa. |
| Tapa laminada | case laminate | Cubierta impresa, laminada y pegada sobre el cartón. |
| Sobrecubierta | dust jacket | Papel suelto con solapas que envuelve una tapa dura. |
| Envoltura | wrap | Borde del forro que se pliega hacia el interior de la tapa. |
| Precio mínimo | minimum list price | Precio en el que la regalía calculada resulta cero. |

## Evidencia y criterio de aceptación

El artefacto es una comparativa de costos y precio mínimo para tapa blanda y tapa dura del mismo título, en `tapa-blanda-vs-tapa-dura.md`, con su hoja de cálculo.

Lista de verificación:

- Las restricciones del servicio están anotadas con fecha de consulta.
- Se indica si el interior y la cubierta de la rústica sirven o qué cambia.
- El precio mínimo de ambos formatos muestra la fórmula y los supuestos.
- Hay al menos tres precios probados por formato.
- La decisión nombra un público y una ocasión de compra.
- Existe un criterio de revisión con fecha.
- Las cifras ficticias o estimadas están señaladas como tales.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Datos | Cifras sin origen ni fecha | Cifras con fuente y fecha | Además distingue canales y países |
| Cálculo | Solo un precio | Precio mínimo y tres escenarios | Incluye sensibilidad ante cambios de costo |
| Decisión | «Se ve mejor» | Justificada por público y costo | Con criterio de salida y plan de prueba |

## Límites

Esta clase no enseña a preparar cada archivo en un programa concreto ni reproduce plantillas, medidas o tarifas de un proveedor: esos datos cambian y deben verificarse en su documentación oficial. Tampoco cubre la encuadernación artesanal ni los acabados especiales de imprenta offset, que tienen posibilidades mucho más amplias y otras exigencias.

Las convenciones varían entre mercados. En algunos, la tapa dura es el formato de lanzamiento habitual; en otros, es rara y se asocia a regalos o a clásicos. No traslades sin más la costumbre de un país a otro.

Sobre derechos: las fotografías familiares, ilustraciones y tipografías usadas en la cubierta necesitan autorización o licencia adecuada, incluidas las de personas reconocibles según la ley aplicable. Esto no es asesoría legal. Sobre accesibilidad: un libro pesado y que no se mantiene abierto puede ser difícil para lectores con poca fuerza o movilidad en las manos; ofrecer también un formato ligero o digital ayuda. Sobre inteligencia artificial: si generas la imagen de portada con una herramienta, revisa las condiciones de la herramienta y las políticas de la plataforma, declara su uso y comprueba la imagen a tamaño real.

### ¿Puedo publicar la tapa dura más tarde?

En general sí, porque son productos distintos. Conviene que el texto sea el mismo y que las fichas queden enlazadas si la tienda lo permite. Verifica las condiciones del canal.

### ¿La tapa dura mejora las ventas de la rústica?

No hay base para afirmarlo como regla. Puede que ofrezca una referencia de precio que haga parecer más asequible la blanda, pero eso es una hipótesis que habría que observar con tus propios datos.

## Fuentes

- Amazon Kindle Direct Publishing, ayuda oficial sobre libros de tapa dura. Qué respalda: tamaños, páginas, tipo de cubierta, plantillas y costos del servicio (oficial; verificada: https://kdp.amazon.com/en_US/help/topic/GHT976ZKSKUXBB6H , https://kdp.amazon.com/en_US/help/topic/G201834180; consultada el 2026-12-25; verificados costo y fórmula, no todas las plantillas).
- IngramSpark, guías oficiales de creación de archivos y opciones de encuadernación. Qué respalda: tapa laminada, tela y sobrecubierta y sus requisitos (oficial; verificada: https://www.ingramspark.com/hubfs/downloads/file-creation-guide.pdf , https://www.ingramspark.com/blog/new-products-jacketed-case-groundwood-digital-cloth; consultada el 2026-12-25).
- Marshall Lee, *Bookmaking: Editing, Design, Production*. Qué respalda: la anatomía del libro y la encuadernación como sistema (ficha confirmada: https://lccn.loc.gov/2003059672; consultada el 2026-12-25; contenido no consultado).
- The University of Chicago Press, *The Chicago Manual of Style*. Qué respalda: partes del libro impreso y su terminología (ficha confirmada: https://www.chicagomanualofstyle.org/home.html; consultada el 2026-12-25; contenido no consultado).
- Andrew Haslam, *Book Design*. Qué respalda: relación entre formato, materiales y diseño de cubierta (ficha confirmada: https://lccn.loc.gov/2005035900; consultada el 2026-12-25; contenido no consultado).
- International ISBN Agency, manual del usuario del ISBN. Qué respalda: identificadores distintos para cada formato (oficial; verificada: https://www.isbn-international.org/sites/default/files/ISBN%20International%20Users%20Manual%20-%207th%20edition_absolutely_final.docx; consultada el 2026-12-25).

## Conexiones y siguiente paso

Esta clase se compara directamente con Paperback y POD, de donde proviene la lógica de fabricación por pedido, y alimenta Precio, impresión y regalías y Comparativa de plataformas, donde el costo de cada formato se pondera con el canal. La revisión física se retoma en Pruebas físicas y QA y en POD versus tirada.

El siguiente paso es ISBN, ASIN, sello y ediciones: ahora que tienes al menos dos formatos impresos y uno digital, necesitas saber qué identificador corresponde a cada uno y quién figura como editor.

---

<div align="center">

**[← Clase 24.04](../../24/04/README.md) · [📘 Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.06 →](../../24/06/README.md)**

[⏮ Bloque 23](../../../partes/23-premios-literarios-certamenes-internacionales-y-oportunidade.md) · [Bloque 25 ⏭](../../../partes/25-software-y-produccion-editorial.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
