<div align="center">

# 📗 Clase 05.11 — Lectura de datos, tablas y gráficos

**Bloque 05 · Lectura crítica y comprensión · clase 11 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 05.10](../../05/10/README.md) · [📘 Bloque 05](../../../partes/05-lectura-critica-y-comprension.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 05.12 →](../../05/12/README.md)**

[⏮ Bloque 04](../../../partes/04-semantica-pragmatica-y-registro.md) · [Bloque 06 ⏭](../../../partes/06-oficio-de-escribir.md)

</div>

---

**Roles que más usan esta parte:** [Lector/a editorial y dictaminador/a](../../../roles/lector-editorial-dictaminador.md) · [Crítico/a literario](../../../roles/critico-literario.md)

## Antes de empezar

En las últimas clases aprendiste a preguntar desde dónde habla un texto, si sus razonamientos aguantan, cuánto confiar en sus fuentes y cómo verificar lo que circula. Los números merecen una clase propia porque producen un efecto particular: parecen haber salido de la realidad sin que nadie los tocara. Y no es así. Alguien decidió qué contar, cómo, en qué periodo y con qué dibujo enseñarlo.

No necesitas matemáticas avanzadas. Con sumas, restas, divisiones y una regla de porcentajes podrás detectar la mayoría de los problemas de lectura que aparecen en el trabajo editorial.

El caso conductor es Lucía, la asistente editorial ficticia del sello Orilla. En la reunión de cierre de año, alguien proyecta una diapositiva titulada «Desplome de ventas». Muestra dos barras, la segunda mucho más baja que la primera. Otra persona replica que la facturación subió. Las dos tienen un número delante y parecen contradecirse. La directora pide a Lucía que aclare qué pasó. Todas las cifras de esta clase son **ficticias** y se han elegido para que puedas rehacer las cuentas.

Producirás `lectura_datos.md`: la lectura anotada de una tabla y de un gráfico, con lo que permiten afirmar y sus límites señalados.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Leer una tabla identificando filas, columnas, unidades, totales, notas y periodo.
2. Calcular e interpretar diferencias absolutas, variaciones relativas y puntos porcentuales.
3. Elegir entre media y mediana y explicar qué oculta cada una.
4. Reconocer cuándo un eje, una escala o un intervalo exagera o disimula un cambio.
5. Preguntar por la base, la definición y el origen de una cifra.
6. Separar descripción, comparación, explicación y predicción.
7. Redactar una lectura de datos que declare lo que no se puede saber.

## Por qué importa

Las decisiones sobre tiradas, reimpresiones, precios, colecciones y campañas se toman mirando cifras. Un gráfico mal leído puede cerrar una colección sana o mantener una que pierde dinero. Los autores reciben liquidaciones; quien edita presenta informes; quien vende compara periodos; quien lee un reportaje sobre hábitos de lectura decide si creerlo.

El riesgo tiene dos caras. Una es creer el dibujo sin mirar los ejes. La otra es desconfiar de toda cifra («con los números se puede decir cualquier cosa») y quedarse sin la mejor información disponible. La competencia que buscas está en medio: leer despacio y saber qué pregunta contesta cada número.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Unidades y definiciones | fijar qué se contó | dos cifras con igual nombre pueden medir cosas distintas |
| Cambio absoluto y relativo | restar o dividir por la base | el mismo cambio suena enorme o mínimo |
| Centro y reparto | media, mediana y extremos | un solo valor puede esconder casi todo |
| Ejes y escalas | traducir números a longitudes | el dibujo puede exagerar sin falsear |
| Lo ausente | periodo, grupos y comparaciones omitidas | cambia la conclusión |
| Fuerza de la afirmación | describir no es explicar | evita inventar causas |

## La idea, paso a paso

### Un dato es una respuesta a una pregunta

**Definición en contexto.** Un dato es el registro de algo observado o contado según una regla. «7.200» no dice nada. «7.200 ejemplares vendidos a lectores, netos de devoluciones, de todo el catálogo, entre enero y diciembre» sí.

Cada parte de esa frase es una decisión. **Qué** se cuenta: ejemplares, títulos, pedidos o dinero. **En qué punto**: enviados a librerías, vendidos al público o cobrados. **Con qué descuentos**: brutos o netos de devoluciones. **De qué conjunto**: novedades, fondo o todo. **Cuándo**: año natural, campaña o doce meses móviles.

**Ejemplo.** Un sello envía 1.000 ejemplares a librerías y 400 vuelven. «Colocamos mil» y «vendimos, como mucho, seiscientos» son ambas ciertas. «Vendimos mil» es falso, aunque salga de una columna real de la hoja.

**Consecuencia.** La primera pregunta ante cualquier cifra es «¿de qué?». Si no puedes responderla, todavía no puedes compararla con nada.

### Leer una tabla

Una tabla cruza categorías. Antes de mirar valores, recorre su armazón: el **título** dice qué contiene; los **encabezados** dicen qué es cada columna y cada fila; las **unidades** dicen en qué se mide; las **notas al pie** avisan de excepciones; la **fuente** dice quién responde.

Después lee en dos direcciones. Por filas sigues un caso; por columnas comparas casos en una medida. Busca los **totales** y comprueba alguno sumando: un total que no cuadra puede indicar redondeo, una categoría omitida o un error.

| Año | Títulos publicados | Ejemplares vendidos | Facturación |
| --- | --- | --- | --- |
| Anterior | 10 | 8.000 | 112.000 |
| Actual | 8 | 7.200 | 115.200 |

*Cifras ficticias del sello Orilla; ejemplares netos de todo el catálogo; facturación en unidades monetarias corrientes.*

A primera vista: menos títulos, menos ejemplares, más dinero. Las dos personas de la reunión tenían un número verdadero. Hablaban de columnas distintas.

**Datos derivados.** Dividiendo obtienes medidas nuevas. El ingreso medio por ejemplar fue 14 el año anterior (112.000 entre 8.000) y 16 el actual (115.200 entre 7.200). Los ejemplares por título publicado fueron 800 y 900. Cuidado con esta última: como los ejemplares incluyen libros de años previos, «ejemplares por título publicado» **no** es la venta media de las novedades. Es una división posible que no mide lo que su nombre sugiere.

### Cambio absoluto, cambio relativo y puntos

**Cambio absoluto:** valor nuevo menos valor anterior. Los ejemplares bajaron 800. **Cambio relativo:** ese cambio dividido por el valor anterior. 800 entre 8.000 es un 10 %. La facturación subió 3.200, que sobre 112.000 es cerca de un 2,9 %.

Cada forma cuenta algo distinto y conviene dar ambas. Un «100 % más» puede ser pasar de dos presentaciones a cuatro. Un «1 % menos» puede ser mucho dinero en un catálogo grande.

**Puntos porcentuales.** Cuando lo que cambia ya es un porcentaje, hay dos maneras de medirlo. Si el peso del libro electrónico en las ventas de un sello pasa del 4 % al 6 %, subió **2 puntos porcentuales** y creció un **50 % en términos relativos**. Las dos son correctas. Decir «subió un 2 %» es ambiguo y muchas veces erróneo.

**Las subidas y bajadas no se compensan.** Si una venta de 1.000 sube un 50 % llega a 1.500; si luego baja un 50 %, queda en 750. La segunda variación se calcula sobre una base mayor.

**Contraejemplo de la base pequeña.** «Las ventas en la feria crecieron un 200 %». De 3 a 9 ejemplares. Es cierto y casi no informa: unas pocas compras de una misma familia explican el salto. Pide siempre los valores absolutos.

**El denominador.** «Tenemos más quejas que la otra librería». Quizá atiende diez veces más clientes. Para comparar grupos de tamaño distinto se usan tasas: quejas por cada mil compras. Elegir el denominador es elegir la pregunta.

**Números índice.** A veces verás una serie que empieza en 100. No son ejemplares ni dinero: cada valor se expresa respecto de un periodo de referencia. Si los 8.000 ejemplares del año anterior son 100, los 7.200 actuales son 90. El índice permite comparar evoluciones de magnitudes distintas, por ejemplo ejemplares y facturación, en una misma escala. A cambio oculta los tamaños. Dos colecciones con índice 90 pueden haber perdido una mil ejemplares y la otra diez. Comprueba siempre cuál es el periodo base, porque cambiarlo cambia todos los valores y la impresión que producen.

**Ausencias dentro de la tabla.** Una celda vacía, un guion y un cero no significan lo mismo. El cero dice que se contó y no hubo nada. El guion o el vacío pueden indicar que no se contó, que no aplica o que se perdió el dato. Si sumas una columna tratando los vacíos como ceros, rebajas el total sin advertirlo, y si calculas una media puedes dividir entre casos que no aportaron nada. Busca la leyenda y, si no la hay, pregunta.

**Ordenaciones y listas.** Una lista de «los diez más vendidos» ordena, pero no dice cuánto separa al primero del segundo ni cuántos ejemplares hay detrás. Puede medir una semana en un grupo de tiendas, o un año en otro. Antes de citar un puesto, averigua quién la elabora, con qué datos, en qué periodo y en qué categoría. Las categorías muy estrechas producen números uno con facilidad.

### El centro y el reparto: media y mediana

Cinco novedades venden 120, 150, 180, 200 y 2.350 ejemplares. La **media** es la suma dividida entre cinco: 3.000 entre 5, 600. La **mediana** es el valor central al ordenar: 180.

«Nuestras novedades venden de media 600 ejemplares» es aritméticamente cierto y describe mal a cuatro de los cinco libros, que no llegan a la tercera parte. Si alguien usa esa media para fijar la tirada del próximo título, probablemente imprimirá demasiado.

**Mecanismo.** La media reparte el total entre todos y por eso se mueve mucho con los valores extremos. La mediana solo mira la posición central y apenas se altera. La media sirve para estimar totales; la mediana, para describir lo típico.

**Pide el reparto.** Mínimo, máximo y cuántos casos hay. Un promedio sin número de casos es una señal de alerta: «valoración media de cinco estrellas» puede ser de dos opiniones.

**Límite.** Ni media ni mediana dicen por qué un libro vendió tanto. Y quitar el valor extremo «porque distorsiona» solo es legítimo si se declara y se justifica: a veces el libro que se dispara es el que sostiene el año.

**La mezcla puede invertir la impresión.** Supón que un sello tiene dos colecciones. El año anterior vendió 60 ejemplares de la primera, a 20, y 40 de la segunda, a 10: recaudó 1.600 por 100 ejemplares, una media de 16. El año actual subió los dos precios, a 21 y a 11, pero vendió 30 de la primera y 70 de la segunda: recaudó 1.400 por 100 ejemplares, una media de 14. Ambos precios subieron y el ingreso medio bajó. Quien leyera solo la media diría que el sello abarató sus libros, y sería falso. Cuando un promedio reúne cosas distintas, pide el detalle por grupos y el peso de cada uno.

Esto se aplica a la tabla de Orilla: que el ingreso medio por ejemplar subiera de 14 a 16 es compatible con una subida de precios, con haber vendido más libros caros, o incluso con precios rebajados y un desplazamiento fuerte hacia los títulos más caros.

### Muestras y encuestas

Cuando no se puede preguntar a todos, se pregunta a una parte. Lo que se concluya depende de **quiénes** contestaron y **cómo** llegaron a contestar. Una encuesta en las redes de una librería recoge a quienes siguen esa librería y quisieron responder. Sirve para saber algo sobre ellos, no sobre «los lectores del país».

Mira la redacción de la pregunta. «¿Verdad que te gustaría que las librerías abrieran más?» invita al sí. Mira las opciones: si no existe «no lo sé», se fuerza una postura. Mira cuántos respondieron de cuántos invitados.

Las encuestas con muestreo probabilístico suelen declarar un margen de error, que expresa la incertidumbre por haber preguntado a una parte. No cubre los demás problemas, como una pregunta sesgada o que quienes no contestan sean distintos. Si dos porcentajes están muy juntos respecto de ese margen, no hagas de la diferencia una noticia.

### Cómo dibuja un gráfico

Un gráfico convierte números en posiciones, longitudes, áreas, ángulos o colores. Comparamos bien posiciones y longitudes sobre una escala común; comparamos peor áreas y ángulos.

De ahí salen elecciones habituales. Las **barras** comparan cantidades entre categorías. Las **líneas** muestran evolución en un orden, casi siempre temporal. Los **sectores** enseñan partes de un todo y se vuelven ilegibles con muchas porciones parecidas. Un **diagrama de dispersión** muestra la relación entre dos medidas, punto por punto.

Sigue un orden fijo para que el dibujo no te gane.

![Seis pasos de lectura de un gráfico o tabla, desde el título y la fuente hasta la conclusión permitida, dejando el dibujo para después de las unidades.](../../../assets/diagramas/clases/05-11-1.svg)

El patrón aparece en quinto lugar a propósito: cuando lo miras ya sabes qué se mide y con qué escala, y es más difícil que la forma decida por ti. Termina en el límite porque un gráfico leído sin decir qué no muestra se convierte en argumento para cualquier cosa. El recorrido no detecta datos inventados; para eso necesitas ir a la fuente.

### Elegir el gráfico según la pregunta

Antes de juzgar un dibujo, pregunta qué comparación querías hacer. Si la pregunta es qué colección vendió más, unas barras ordenadas de mayor a menor la contestan de un vistazo. Si es cómo ha cambiado cada colección, varias líneas sobre los mismos ejes, o pequeños gráficos repetidos con idéntica escala, funcionan mejor que un grupo apretado de barras. Si es qué parte del total representa cada canal, un gráfico de sectores con dos o tres porciones puede servir; con ocho porciones parecidas, una tabla o unas barras se leen mucho mejor.

Un gráfico mal elegido no miente, pero obliga a un esfuerzo que muchos lectores no harán, y acaban quedándose con el título. Cuando revises uno ajeno, escribe en una línea la pregunta que responde. Si no consigues formularla, o si la pregunta que responde no es la que plantea el texto que lo rodea, has encontrado algo que señalar. Y si el gráfico lo vas a hacer tú, decide primero la frase que el lector debería poder decir después de mirarlo, y comprueba con otra persona que dice esa y no otra.

### El eje recortado

En un gráfico de barras, la longitud representa la cantidad. Si el eje no empieza en cero, las longitudes dejan de ser proporcionales a los valores.

![Comparación de una venta que baja de mil a novecientas cuarenta unidades dibujada con el eje desde cero y con el eje recortado en novecientas.](../../../assets/diagramas/clases/05-11-2.svg)

Las dos versiones usan los mismos números y ninguna escribe uno falso. La de eje recortado hace que una bajada del 6 % se perciba como una pérdida de más de la mitad, porque el ojo compara longitudes y no etiquetas. La conclusión: en barras, exige el cero. La regla no se traslada sin más a las líneas, donde se lee la posición y la pendiente; una serie de temperaturas o de un índice puede usar un eje que no parta de cero si se ve con claridad, y obligar al cero podría aplanar un cambio que importa.

### Otras formas de deformar

**Intervalos desiguales.** Si el eje de tiempo salta de un año a cinco años ocupando el mismo espacio, las pendientes engañan.

**Ventana elegida.** Empezar la serie justo en un año excepcionalmente alto convierte lo normal en caída. Pide más periodos: con tres o cuatro años antes, sabes si el primero era la regla o la excepción.

**Escala logarítmica.** Cada paso del eje multiplica en lugar de sumar: 10, 100, 1.000. Es útil cuando conviven magnitudes muy distintas, y confunde a quien no la advierte. Debe estar declarada.

**Dos ejes verticales.** Permiten hacer coincidir dos líneas a voluntad cambiando las escalas. El parecido visual no muestra relación alguna.

**Áreas e iconos.** Si para mostrar el doble se dibuja un libro el doble de alto y el doble de ancho, el área se multiplica por cuatro.

**Perspectiva.** Los sectores en tres dimensiones agrandan las porciones delanteras.

**Acumulados.** Una curva de ventas acumuladas nunca baja, aunque cada mes se venda menos. Fíjate en si la pendiente se aplana.

### Lo que el gráfico no muestra

Toda imagen de datos deja cosas fuera. Pregunta por el **contexto temporal** (¿qué pasaba antes?), la **comparación** (¿cómo fue el conjunto del sector o el resto del catálogo?), los **grupos** (¿todas las colecciones se movieron igual?) y la **incertidumbre** (¿son cifras definitivas, provisionales o estimadas?).

Los agregados pueden invertir la impresión. Imagina que dos colecciones suben cada una su precio medio por ejemplar, pero el año actual se vende mucho más de la colección barata: el precio medio del conjunto puede bajar. Nada está mal calculado; cambió la mezcla. Cuando un total se mueva de forma rara, mira dentro.

**Dinero de distintos años.** Con inflación, una cifra mayor puede comprar menos. «La facturación subió un 2,9 %» describe dinero corriente. Para hablar de crecimiento real hay que descontar la variación de precios del periodo con un índice oficial. Si no lo haces, dilo.

### Precisión aparente y redondeo

Un informe que dice «el 66,67 % de los encuestados prefiere papel» cuando contestaron tres personas está presentando dos de tres con la solemnidad de un censo. Los decimales no añaden conocimiento. La precisión razonable depende de cómo se obtuvo el número: un recuento de caja puede ser exacto; una estimación del mercado merece un «alrededor de».

El redondeo también puede producir pequeñas rarezas. Tres partes iguales, redondeadas a 33 %, suman 99 %. No es un error si la nota lo advierte. En cambio, un total que se aleja mucho de 100 en una pregunta de respuesta única pide explicación; puede que se admitieran varias respuestas, y entonces los porcentajes no son partes de un todo y no deben dibujarse como sectores.

**Cifras que no se suman.** Los visitantes diarios de una feria no se pueden sumar para saber cuántas personas distintas fueron, porque quien volvió tres días cuenta tres veces. Lo mismo ocurre con las visitas a una página, los préstamos de una biblioteca o las reproducciones de un audiolibro. Visitas, préstamos y reproducciones miden actos. Personas, visitantes únicos y socios miden sujetos. Confundir unos con otros infla el alcance de una campaña sin que ninguna cifra sea inventada.

**Objetivos y medidas.** Antes de celebrar un número, pregunta qué se quería lograr. Si la campaña buscaba que las librerías pidieran el libro, las visualizaciones de un vídeo informan poco. Una medida fácil de obtener tiende a ocupar el lugar de la que importa. Escribe en tu lectura qué medida respondería a la pregunta real, aunque hoy no la tengas.

### De describir a explicar

![Cuatro niveles de afirmación sobre unos datos, cada uno más exigente que el anterior, desde describir una cifra hasta predecir lo que ocurrirá.](../../../assets/diagramas/clases/05-11-3.svg)

Cada capa exige más que la que contiene. Con la tabla de Orilla puedes describir y comparar con seguridad. Para explicar necesitas descartar otras causas, y para predecir, además, confiar en que las condiciones sigan. La figura sirve para revisar verbos: si tu informe dice «porque» o «seguirá», comprueba que tienes con qué. No significa que nunca se pueda explicar; significa que la explicación se construye con más información que dos filas.

**Correlación y causa.** Dos medidas que se mueven juntas pueden tener una relación causal, compartir una causa o coincidir. Los libros con mayor tirada pueden recibir más reseñas; eso no dice si las reseñas vienen de la tirada, la tirada de las expectativas o ambas del renombre del autor.

### Cómo escribir una lectura de datos

Una buena lectura tiene cuatro partes breves. **Qué muestra**, con unidades y periodo. **Qué se puede afirmar**, con la cifra absoluta y la relativa. **Qué no se puede afirmar**, nombrando la tentación. **Qué dato falta** para avanzar. Redondea con criterio: si las cifras son estimadas, dar decimales aparenta una precisión que no existe.

### Accesibilidad de los datos

Un gráfico que solo distingue series por color deja fuera a parte de los lectores. Añade etiquetas directas, tramas o formas. Acompaña la imagen con un texto alternativo que diga el tipo de gráfico y la conclusión, y ofrece la tabla con los valores. Ese texto es, además, una buena prueba: si no sabes escribir qué muestra, quizá no muestra nada claro.

**Un modelo para copiar.** «La tabla muestra ejemplares netos de dos años, con el último provisional. Permite afirmar que bajaron 800, un 10 %. No permite saber por qué ni si continuará. Para avanzar hacen falta las ventas por título y al menos tres años anteriores». Son cuatro frases, una por cada parte, y ninguna contiene una palabra que valore el resultado.

## Ejemplo guiado

**La diapositiva.** Título: «Desplome de ventas». Dos barras de ejemplares, 8.000 y 7.200, con el eje vertical empezando en 7.000.

**Paso 1: título.** «Desplome» es una valoración. El título neutro sería «Ejemplares vendidos, año anterior y actual».

**Paso 2: fuente y definiciones.** Lucía pregunta a quien preparó la diapositiva. Son ejemplares netos de todo el catálogo. El año actual cierra en unos días, así que las devoluciones de la campaña navideña aún no han llegado. Lo anota: la cifra actual es provisional y probablemente bajará algo.

**Paso 3: eje.** Sobre la base de 7.000, las barras miden 1.000 y 200. La segunda es la quinta parte de la primera: visualmente, una caída del 80 %. La caída real es del 10 %.

**Paso 4: la tabla completa.** Ejemplares −10 %; facturación cerca de +2,9 %; títulos de 10 a 8; ingreso medio por ejemplar de 14 a 16.

**Paso 5: comprobación cruzada.** 7.200 por 16 da 115.200. Cuadra.

**Paso 6: lo que falta.** Ventas por título y separadas entre novedades y fondo; más años; índice de precios; qué títulos explican el cambio de ingreso medio.

**Lectura final.**

> «Vendimos 800 ejemplares menos, un 10 % menos, y facturamos algo más, cerca de un 2,9 % en dinero corriente, porque el ingreso medio por ejemplar pasó de 14 a 16. No sabemos si ese cambio viene de precios, de la mezcla de libros vendidos o de ambas cosas. Publicamos dos títulos menos. La cifra de este año es provisional. Con dos años no puedo decir que haya una tendencia.»

**Antes y después.** El primer intento de Lucía decía: «No hay desplome: facturamos más porque subimos precios». Corregía el dramatismo y caía en otro salto, pues no había comprobado que los precios hubieran subido. La versión final separa la aritmética de la explicación. Observa además que «facturamos más porque el ingreso medio subió» es una descomposición: el ingreso total es ejemplares por ingreso medio. No explica *por qué* subió ese medio.

**Tercer caso: una liquidación.** Un autor ficticio recibe este resumen de su libro: tirada, 2.000; enviados a librerías, 1.500; devueltos, 450. Escribe a Lucía: «Se vendieron 1.500». Ella ordena las cifras. Las ventas netas a librerías son 1.500 menos 450, es decir, 1.050. En almacén quedan los 500 que nunca salieron más los 450 que volvieron, 950, suponiendo que todos los devueltos estén en condiciones de volver a existencias. La comprobación cuadra: 1.050 más 950 son 2.000. La tasa de devolución es de 450 sobre 1.500, un 30 % de lo enviado, no de la tirada.

Falta todavía algo: que una librería no haya devuelto un ejemplar no significa que lo haya vendido a un lector. Puede seguir en su estantería y volver más tarde. Y lo que corresponde pagar al autor depende de la base, el porcentaje y las reservas que fije su contrato; la tabla sola no lo dice. Lucía responde con las cuatro cifras, explica cuál es cuál y señala que la cifra de ventas puede cambiar en la próxima liquidación.

**Segundo caso, breve.** Un reportaje ficticio titula «La lectura digital se duplica» y el texto aclara que pasó del 3 % al 6 % de quienes respondieron a una encuesta en la web de una plataforma de libros electrónicos. Lectura: se duplicó en términos relativos, subió 3 puntos, en una muestra de usuarios de una plataforma digital. No permite hablar de la población.

## Práctica

**Taller: anotar una tabla y un gráfico.** Duración aproximada: dos horas.

**Materiales.** Una tabla y un gráfico publicados sobre libros, lectura o cultura, preferiblemente de un organismo que explique su método; calculadora u hoja de cálculo.

**Paso 1 (10 min).** Antes de mirar los valores del gráfico, escribe qué crees que mostrará.

**Paso 2 (25 min).** En la tabla, anota título, fuente, periodo, unidades, definiciones y notas. Comprueba un total.

**Paso 3 (25 min).** Calcula dos cambios absolutos, dos relativos y, si hay porcentajes, los puntos.

**Paso 4 (25 min).** Recorre el gráfico con los seis pasos. Redibújalo a mano con el eje desde cero o con más periodos, si tienes los datos.

**Paso 5 (20 min).** Escribe tres afirmaciones que los datos permiten y tres que tientan y no permiten.

**Paso 6 (15 min).** Redacta la lectura final de un párrafo y el texto alternativo del gráfico.

**Entregable.** `lectura_datos.md`, con la referencia de ambos materiales, las anotaciones, los cálculos a la vista, las afirmaciones permitidas y no permitidas, los datos que faltan y el texto alternativo.

**Si no encuentras materiales.** Usa la tabla de Orilla. Añade un año inventado y señalado como tal que convierta la bajada actual en una excepción, y otro que la convierta en tendencia. Dibuja ambas series y redacta la lectura de cada una. Verás que la frase sobre los dos años originales no cambia, y que la interpretación del conjunto sí.

## Ejercicios

**1. Dos caras.** Un catálogo pasa de 40 a 50 títulos. Expresa el cambio de dos formas.

*Criterio de aceptación:* absoluto y relativo correctos.

*Solución comentada:* 10 títulos más; un 25 % más.

**2. Puntos.** Las devoluciones pasan del 30 % al 24 % de lo enviado. ¿Cuánto bajaron?

*Criterio:* das puntos y variación relativa sin confundirlos.

*Solución:* 6 puntos porcentuales; un 20 % relativo. Para saber cuántos ejemplares son necesitas lo enviado cada año.

**3. Lo típico.** Con ventas de 90, 100, 110, 120 y 1.080, calcula media y mediana y decide cuál usarías para hablar de un libro habitual.

*Criterio:* cálculo y justificación.

*Solución:* media 300, mediana 110; la mediana describe mejor lo habitual.

**4. Ida y vuelta.** Un precio sube un 20 % y luego baja un 20 %. Parte de 100.

*Criterio:* explicas por qué no vuelve a 100.

*Solución:* queda en 96, porque el segundo porcentaje se aplica sobre 120.

**5. Cambiar la escala.** Dibuja la serie 50, 52, 51, 53 con dos ejes y escribe qué impresión da cada uno.

*Criterio:* indicas cuál usarías en barras y en líneas y por qué.

**6. Reto.** Busca un titular con un porcentaje y enumera todo lo que necesitarías para interpretarlo.

*Criterio:* incluye base, definición, periodo, población, método y fuente.

*Pista:* empieza por «¿porcentaje de qué?».

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Reaccionas a la forma antes de leer el eje | la imagen se procesa de golpe | sigue siempre el mismo orden |
| Confundes puntos con porcentaje | la base ya era un porcentaje | escribe ambos |
| Tomas enviado por vendido | no preguntar la definición | pide neto, punto de venta y fecha de corte |
| Usas la media como lo típico | ignorar valores extremos | da mediana, rango y número de casos |
| Explicas con dos datos | querer una historia | describe y lista causas posibles |
| Descartas la cifra por tener un defecto | desconfianza total | di qué sigue siendo válido |
| Comparas dinero de años distintos sin avisar | olvidar la inflación | ajusta o declara que son valores corrientes |

El más costoso en una editorial suele ser confundir lo enviado con lo vendido, porque lleva a reimprimir libros que van a volver. El más extendido es explicar de más: ante cualquier subida o bajada aparece una causa en segundos. Trátala como hipótesis y escribe qué dato la distinguiría de las demás.

Hay un error que no aparece en ninguna celda: elegir la cifra después de decidir la conclusión. Con la tabla de Orilla, quien quiera alarmar citará ejemplares y quien quiera tranquilizar citará facturación. El remedio es declarar la pregunta antes de mirar. Si la pregunta es cuántos libros llegaron a manos de alguien, importan los ejemplares; si es cuánto ingresó el sello, la facturación; si es si el año fue rentable, ninguna de las dos basta, porque faltan los costes.

## Autoevaluación

**1. ¿Qué necesitas saber antes de comparar dos cifras de ventas?**

<details><summary>Respuesta</summary>

Que miden lo mismo: unidad, punto de la cadena, netos o brutos, conjunto de libros, periodo y si son definitivas.

</details>

**2. Algo pasa del 10 % al 15 %. ¿Cómo lo expresas?**

<details><summary>Respuesta</summary>

Sube 5 puntos porcentuales, que es un 50 % en términos relativos.

</details>

**3. ¿Por qué las barras deben partir de cero?**

<details><summary>Respuesta</summary>

Porque la longitud representa la cantidad. Si se corta la base, la razón entre longitudes deja de ser la razón entre valores.

</details>

**4. ¿Debe partir de cero toda línea?**

<details><summary>Respuesta</summary>

No necesariamente. En líneas se lee posición y pendiente; un eje recortado puede ser legítimo si está bien rotulado y no dramatiza cambios irrelevantes.

</details>

**5. ¿Cuándo prefieres la mediana?**

<details><summary>Respuesta</summary>

Cuando unos pocos valores muy altos o bajos arrastran la media y quieres describir el caso típico.

</details>

**6. Dos curvas con ejes distintos se parecen. ¿Qué prueba eso?**

<details><summary>Respuesta</summary>

Por sí solo, nada. El parecido se puede fabricar ajustando escalas; y aunque las series se muevan juntas, eso no demuestra causa.

</details>

**7. ¿Por qué un 200 % de crecimiento puede no decir nada?**

<details><summary>Respuesta</summary>

Porque la base puede ser mínima y unos pocos casos explicarlo todo.

</details>

**8. ¿Qué escribes si no puedes ajustar por inflación?**

<details><summary>Respuesta</summary>

Que las cifras son en dinero corriente y que no puedes afirmar crecimiento real.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| cambio absoluto | absolute change | Diferencia entre el valor nuevo y el anterior. |
| cambio relativo | relative change | Diferencia expresada como proporción del valor anterior. |
| punto porcentual | percentage point | Unidad de la diferencia entre dos porcentajes. |
| media | mean | Suma de los valores dividida por su número. |
| mediana | median | Valor central de los datos ordenados. |
| base | base, denominator | Cantidad respecto de la cual se calcula una proporción. |
| eje truncado | truncated axis | Eje que no comienza en cero. |
| escala logarítmica | logarithmic scale | Escala en que distancias iguales representan multiplicaciones iguales. |
| muestra | sample | Parte de una población que se observa para saber algo del conjunto. |
| dato provisional | preliminary figure | Cifra sujeta a revisión posterior. |

## Evidencia y criterio de aceptación

**Artefacto:** `lectura_datos.md`, lectura anotada de una tabla y un gráfico con sus límites señalados.

Lista de verificación:

- Fuente, periodo, unidades y definiciones anotados, o «no consta».
- Cálculos visibles y correctos.
- Revisión de ejes, escala y ventana temporal.
- Afirmaciones permitidas separadas de las no permitidas.
- Datos que faltan para explicar o predecir.
- Texto alternativo que comunica la conclusión.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Describe la forma del gráfico y repite su título. |
| Suficiente | Verifica unidades y ejes, calcula bien y señala límites. |
| Sólido | Además propone otra representación, separa mezcla y causa y pide los datos decisivos. |

## Límites

Esta clase no enseña inferencia estadística, modelos ni diseño de encuestas. La economía editorial, con costes, márgenes y liquidaciones, se trata en la parte de datos y analítica. Las definiciones de «venta», «neto» o «devolución» varían entre empresas, contratos y países: verifica la que se aplica.

Los ejemplos usan separador de miles con punto y decimales con coma; otras convenciones invierten ambos, y leer una cifra con la convención equivocada cambia su valor.

Las hojas de ventas pueden contener datos comerciales reservados y datos personales de autores: compártelas solo con quien corresponda. Si pides a una herramienta de inteligencia artificial que interprete una tabla, rehaz las cuentas; pueden fallar en operaciones simples y en la lectura de columnas. No le entregues información confidencial sin autorización.

### Preguntas frecuentes

**¿Puedo redondear?** Sí, si no cambia la conclusión y lo dices con «cerca de». No redondees antes de terminar las cuentas.

**¿Y si el gráfico no da los números?** Lee lo que permita, declara que los valores son aproximados y pide la tabla.

## Fuentes

- Cairo, A., *The Functional Art*, New Riders. Qué respalda: la relación entre forma gráfica y tarea de lectura (ficha confirmada: https://openlibrary.org/works/OL17504089W; consultada el 2026-12-27; contenido no consultado).
- Cairo, A., *How Charts Lie*, W. W. Norton, 2019. Qué respalda: ejes, ventanas y conclusiones que un gráfico no autoriza (ficha confirmada: https://wwnorton.com/books/9781324001560; consultada el 2026-12-27; contenido no consultado).
- Huff, D., *How to Lie with Statistics*, 1954. Qué respalda: la tradición de análisis de promedios y gráficos engañosos (ficha confirmada: https://openlibrary.org/works/OL2975846W; consultada el 2026-12-27; contenido no consultado).
- Tufte, E. R., *The Visual Display of Quantitative Information*, Graphics Press. Qué respalda: proporción entre representación y cantidad (verificada: https://www.edwardtufte.com/book/the-visual-display-of-quantitative-information/; consultada el 2026-12-27; presentación del autor, que incluye la detección del engaño gráfico).
- Spiegelhalter, D., *The Art of Statistics*, Pelican. Qué respalda: incertidumbre, muestras y causalidad (ficha confirmada: https://openlibrary.org/works/OL20659633W; consultada el 2026-12-27; contenido no consultado).
- W3C Web Accessibility Initiative, tutorial sobre imágenes (https://www.w3.org/WAI/tutorials/images/). Qué respalda: texto alternativo para imágenes complejas como gráficos (verificada: https://www.w3.org/WAI/tutorials/images/; consultada el 2026-12-27).

## Conexiones y siguiente paso

Esta clase prolonga Evaluar fuentes y su fiabilidad y Falacias y razonamiento defectuoso: un gráfico también argumenta. Prepara el trabajo posterior sobre datos, analítica y economía editorial.

Un gráfico es una imagen con reglas explícitas. Una portada o una ilustración también comunican antes de que leas, con reglas menos declaradas. La siguiente clase, Lectura de imágenes, portadas e ilustraciones, aplica la misma disciplina, describir antes de concluir, a ese terreno.

---

<div align="center">

**[← Clase 05.10](../../05/10/README.md) · [📘 Bloque 05](../../../partes/05-lectura-critica-y-comprension.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 05.12 →](../../05/12/README.md)**

[⏮ Bloque 04](../../../partes/04-semantica-pragmatica-y-registro.md) · [Bloque 06 ⏭](../../../partes/06-oficio-de-escribir.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
