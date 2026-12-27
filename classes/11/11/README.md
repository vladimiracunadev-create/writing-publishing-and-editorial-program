<div align="center">

# 📗 Clase 11.11 — Periodismo de datos

**Bloque 11 · Periodismo · clase 11 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 11.10](../../11/10/README.md) · [📘 Bloque 11](../../../partes/11-periodismo.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 11.12 →](../../11/12/README.md)**

[⏮ Bloque 10](../../../partes/10-humor-y-comedia.md) · [Bloque 12 ⏭](../../../partes/12-articulos-ensayo-y-no-ficcion.md)

</div>

---

**Roles que más usan esta parte:** [Periodista y cronista](../../../roles/periodista-cronista.md) · [Jefe/a de prensa y relaciones públicas](../../../roles/jefe-prensa-relaciones-publicas.md)

## Antes de empezar

De Fuentes: tipos, verificación y protección traes el hábito de preguntar quién produjo una información y con qué interés. De Periodismo de investigación, la hipótesis que puede caer y el registro de lo que haces. En esta clase la fuente es una tabla. No habla, no se contradice y no se pone nerviosa, lo que la vuelve engañosamente fiable. Una base de datos es el resultado de decisiones humanas sobre qué contar, cómo nombrarlo y cuándo actualizarlo.

El caso conductor es ficticio. La Cámara del Libro del país inventado de Valdoria publica cada año una hoja con los títulos registrados. Una periodista, Nadia Solís, ha oído decir en una feria que «en Valdoria se publica el doble que hace cinco años». La frase suena bien, se repite en discursos y nadie ha explicado de dónde sale. Vas a acompañarla desde la frase hasta una afirmación que se pueda defender.

No necesitas saber programar. Basta una hoja de cálculo. Vas a producir cuatro cosas en una carpeta `datos-titulos`: la hoja limpia, la pregunta escrita, un gráfico y una nota de método y límites.

## Resultados de aprendizaje

Al terminar podrás:

1. Convertir una curiosidad o una afirmación ajena en una pregunta que una tabla pueda responder.
2. Identificar quién produce un conjunto de datos, qué mide cada columna y qué deja fuera.
3. Limpiar una hoja sin destruir el original y dejando registro de cada cambio.
4. Elegir entre totales, proporciones, tasas, media y mediana según la pregunta.
5. Distinguir correlación de causa y enumerar explicaciones alternativas.
6. Construir un gráfico honesto y describirlo para quien no puede verlo.
7. Redactar una nota de método que permita a otra persona repetir el trabajo.

## Por qué importa

Las cifras cierran discusiones. «El sector creció», «se lee menos», «se publica demasiado»: cada frase invita a decisiones sobre subvenciones, catálogos y tiradas. Si la cifra mide otra cosa de lo que parece, la decisión hereda el error con un aire de objetividad que un adjetivo nunca tendría.

El periodismo de datos permite además ver lo que ningún testimonio muestra: un patrón a lo largo de años, una diferencia entre zonas, una partida que desaparece poco a poco. Para un editor o una autora, leer bien una tabla sirve para no asustarse con un porcentaje sin base ni entusiasmarse con un récord que solo refleja un cambio en la forma de contar.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Pregunta | Delimita qué contar y qué ignorar | Sin ella cualquier patrón parece hallazgo |
| Definiciones | Fijan qué entra en cada categoría | Un cambio de criterio imita un cambio real |
| Limpieza | Corrige errores y homogeneiza | Una mala limpieza fabrica resultados |
| Comparación | Pone la cifra frente a una base | Sin base no hay «mucho» ni «poco» |
| Visualización | Traduce magnitudes a formas | Puede exagerar sin mentir en los números |

## La idea, paso a paso

### Qué es un dato

Un **dato** es el registro de una observación según una regla. «Un título registrado en marzo» supone que alguien decidió qué es un título, qué es registrar y en qué fecha se anota. Cambia la regla y cambia el número sin que cambie el mundo.

Los datos se organizan habitualmente en tablas. Cada **fila** representa una unidad: un libro, un contrato, una biblioteca. Cada **columna**, una característica: año, editorial, formato. La primera pregunta ante cualquier hoja es: ¿qué es exactamente una fila? Si en Valdoria cada fila es un registro de identificador y no una obra, una novela publicada en tapa blanda y en libro electrónico puede aparecer dos veces.

**Contraejemplo.** Un cuadro de una presentación con tres porcentajes y sin decir sobre qué total ni de qué fecha es una ilustración de una opinión, no un conjunto de datos: no puedes comprobarlo ni hacerle otra pregunta.

### El proceso completo

![Secuencia de seis pasos: pregunta, obtención, lectura del diccionario de datos, limpieza documentada, análisis y redacción con límites](../../../assets/diagramas/clases/11-11-1.svg)

La secuencia de la figura va de la pregunta a la frase publicable. Lo que se ve es que el análisis, lo que la gente suele llamar «trabajar con datos», es el quinto de seis pasos. Sostiene que la mayoría de los errores graves ocurre antes, al obtener, entender y limpiar. Deja de valer como línea recta: al limpiar descubres que la pregunta no se puede responder y vuelves al principio, o al analizar aparece un valor imposible y hay que revisar la obtención.

### Formular la pregunta

Una pregunta útil nombra qué se cuenta, sobre qué población, en qué periodo y con qué comparación. «¿Cómo está el libro en Valdoria?» no se puede responder. «¿Cuántos identificadores de libros en papel registraron las editoriales de Valdoria en cada uno de los últimos seis años?» sí. Observa cuánto se ha precisado: identificadores y no obras, papel y no todos los formatos, registro y no venta.

La precisión tiene un coste: la respuesta es más estrecha que la curiosidad inicial. Conviene escribir ambas, la que querías saber y la que puedes responder, y mantener visible la distancia entre ellas. Nadia quería saber si se publica el doble. Lo que puede medir es si se registran el doble de identificadores. No es lo mismo, y su texto tendrá que decirlo.

Si partes de una afirmación ajena, desármala igual. «Se publica el doble que hace cinco años» contiene qué significa publicar, el doble respecto de qué año concreto y en qué territorio. Pide a quien lo dijo su fuente. A veces no la tiene, y eso ya es información.

### Obtener los datos

Busca primero a quien produce el registro: una agencia del identificador, un instituto de estadística, una biblioteca nacional con depósito legal, una cámara o asociación, un portal de datos abiertos, el propio organismo público. Cada uno mide cosas distintas. El depósito legal registra lo que se entrega a una biblioteca según la norma; el identificador comercial registra ediciones que alguien solicitó numerar; una encuesta a editoriales recoge lo que declaran quienes contestan.

Anota la dirección o la referencia, la fecha de descarga, el nombre del archivo y la licencia de uso. Guarda una copia intacta que no abrirás para editar. Los organismos revisan sus cifras, y dentro de un mes la tabla pública puede no coincidir con la tuya; con la copia sabrás por qué.

Si los datos solo existen en documentos escaneados, habrá que transcribirlos o reconocerlos con un programa, y entonces comprobar cifra a cifra una muestra amplia y los totales. Si no existen, puedes construir una base a partir de documentos, con reglas escritas desde antes de empezar a contar. Y puedes solicitarlos por las vías de acceso a la información que prevea la ley aplicable.

### Leer el diccionario de datos

El **diccionario de datos** es la descripción de cada columna: nombre, significado, unidad, valores posibles y reglas. A veces está en otra pestaña, a veces en una nota al pie y a veces no existe, y hay que preguntar.

Busca especialmente cinco cosas. La **cobertura**: ¿incluye todas las editoriales o solo las afiliadas? ¿Incluye autoedición? La **unidad**: ¿ejemplares, títulos, identificadores, miles de unidades monetarias? El **momento**: ¿la fecha es de registro, de publicación prevista o de venta? Los **cambios de criterio**: ¿desde algún año se empezó a contar el audiolibro o se hizo obligatorio el registro? Y los **vacíos**: ¿una celda en blanco significa cero, desconocido o no aplica? Tratar un desconocido como cero es uno de los errores más comunes y más silenciosos.

En Valdoria, una nota dice que desde hace tres años las plataformas de autoedición registran automáticamente un identificador por cada formato. Ese renglón, que casi nadie lee, explica buena parte del «doble».

Llama a quien mantiene la base. Es una entrevista periodística como otra: qué miden, qué no, qué errores conocen, qué comparación desaconsejan. Lleva preguntas concretas sobre filas concretas.

### Limpiar sin destruir

Limpiar es preparar los datos para que puedan contarse sin errores mecánicos. Los problemas típicos son previsibles: la misma editorial escrita de tres maneras; fechas como texto; cifras con separadores distintos; filas duplicadas; totales parciales mezclados con los registros, que al sumar se cuentan dos veces; y valores imposibles, como un libro de un año futuro.

Trabaja siempre sobre una copia. Crea columnas nuevas en lugar de sobrescribir: `editorial_original` y `editorial_normalizada`. Y lleva un registro de cambios con una línea por decisión: qué hiciste, a cuántas filas afectó y por qué.

Las decisiones de limpieza no son neutras. ¿Dos filas con el mismo título y autor son un duplicado o dos ediciones? ¿Un sello que pertenece a un grupo se cuenta como el sello o como el grupo? Decide según la pregunta, escríbelo y, si la decisión cambia el resultado, muestra las dos versiones.

Antes de analizar, comprueba: ¿el número de filas coincide con el esperado?, ¿los totales por año cuadran con los publicados por la fuente?, ¿los valores mínimos y máximos de cada columna son posibles? Revisa a mano veinte filas al azar contra el origen.

### Preguntar a la tabla

La mayor parte del periodismo de datos se hace con cuatro operaciones sencillas: **contar**, **ordenar**, **filtrar** y **agrupar**. Contar por año, filtrar solo papel, agrupar por editorial, ordenar de mayor a menor. Una tabla dinámica de cualquier hoja de cálculo hace todo esto. No necesitas modelos complejos para descubrir que tres plataformas concentran el crecimiento.

Después vienen las comparaciones. El **cambio absoluto** es la resta: de mil a mil doscientos son doscientos más. El **cambio relativo** es la proporción del cambio sobre el punto de partida: veinte por ciento. Publica los dos cuando puedas, porque un cien por ciento de dos casos son dos casos.

Un detalle que confunde: si la proporción de libros electrónicos pasa de diez a quince por ciento, sube cinco **puntos porcentuales**, que equivalen a un cincuenta por ciento más de proporción. Decir «subió un cinco por ciento» es incorrecto.

El año de partida decide muchas historias. Comparar con un año excepcionalmente bajo fabrica récords. Mira la serie completa antes de elegir y explica por qué elegiste.

### Total, proporción y tasa

![Comparación de tres medidas, total absoluto, proporción del conjunto y tasa por población, y la pregunta que responde cada una](../../../assets/diagramas/clases/11-11-3.svg)

La comparación pone tres medidas en paralelo. Lo que se ve es que cada una responde una pregunta distinta. La conclusión es que no hay una correcta en abstracto: para saber dónde hay más bibliotecas, el total; para saber qué parte del catálogo es traducción, la proporción; para saber qué comarca está mejor dotada, la tasa por habitantes. Deja de valer cuando la base es muy pequeña, porque una tasa calculada sobre pocos casos salta con cada unidad y aparenta grandes diferencias.

### Media, mediana y lo que esconden

La **media** es la suma dividida por el número de casos. La **mediana** es el valor que queda en el centro al ordenarlos. Si cinco títulos inventados venden 100, 120, 130, 150 y 9.500 ejemplares, la media es 2.000 y la mediana 130. Decir que «un libro vende de media dos mil ejemplares» es aritméticamente cierto y describe a ninguno de los cinco.

Cuando hay valores extremos, como en ventas, adelantos o ingresos de autores, la mediana y la distribución informan mejor. Cuenta también cuántos casos caen en cada tramo. Y nunca borres un valor extremo solo porque estorba: comprueba si es un error; si es real, es parte de la historia.

Desconfía además de los promedios de promedios y de las encuestas sin ficha. Si solo respondieron quienes quisieron, el resultado describe a quienes respondieron. Pide tamaño de la muestra, forma de selección, fechas y preguntas exactas.

### El dinero cambia de valor

Las cifras económicas añaden una trampa. Supón que el gasto en libros para bibliotecas de una provincia pasa de 100.000 a 110.000 unidades monetarias en cinco años. En términos **nominales**, es decir, en moneda de cada momento, subió diez por ciento. Si en esos cinco años los precios en general subieron más de diez por ciento, con esa cantidad mayor se compra menos que antes. En términos **reales**, descontando la inflación, el gasto bajó.

Para ajustar se usa un índice de precios publicado por el organismo estadístico correspondiente. Se divide cada cifra por el índice de su año y se multiplica por el del año que tomas como referencia. Anota qué índice usaste, porque el de precios generales y el de los libros pueden moverse de forma distinta, y elige el que responde a tu pregunta. Lo mismo vale para comparar adelantos, precios de venta o subvenciones separados por años.

Entre países la dificultad es mayor: cambiar a una sola moneda con el tipo de cambio de un día puede producir diferencias que dependen de ese día. Di cómo convertiste y evita clasificaciones que se invierten según el método.

### Lo que la tabla no contiene

Toda base tiene una frontera. Las ventas medidas por un panel de librerías no recogen las ventas en ferias, en la web de la editorial o a instituciones, salvo que la metodología diga lo contrario. Los préstamos de bibliotecas no miden la lectura en sala. Una lista de premios no incluye a quienes no se presentaron.

Antes de concluir, dibuja el conjunto completo que te interesa y marca qué parte está en tu hoja. Si lo que falta se parece a lo que está, la conclusión puede resistir. Si falta precisamente un tipo de caso, como las editoriales más pequeñas o las zonas sin biblioteca, el resultado está inclinado y hay que decirlo. Una comarca sin ningún dato no es una comarca sin lectores, y en un mapa debe verse distinta de una comarca con cifra cero.

También puede ocurrir que la única huella de un fenómeno sea la que genera quien lo denuncia o lo registra. Si aumentan las quejas sobre liquidaciones de autores después de que una asociación abre un formulario, puede que haya más problemas o que ahora se cuenten. Las dos cosas son posibles y la tabla sola no las separa.

### Cuando los datos son una encuesta

Una encuesta pregunta a una **muestra** para decir algo de una **población** más grande. Lo que la hace útil es la forma de elegir la muestra, no su tamaño por sí solo. Diez mil respuestas recogidas con un enlace en redes describen a quienes vieron el enlace y quisieron contestar.

Cuando la muestra se elige al azar, existe un **margen de error** que indica cuánto puede separarse el resultado de la muestra del valor de la población. Dos cifras cuya diferencia cabe dentro del margen no permiten titular que una supera a la otra. El margen es mayor en los subgrupos pequeños, justo los que suelen dar titulares. Pide además las preguntas exactas: «¿Ha leído un libro en el último año?» y «¿Lee habitualmente?» no miden lo mismo, y la gente tiende a declarar conductas que considera valiosas.

### Correlación y causa

Hay **correlación** cuando dos variables tienden a moverse juntas. Hay **causa** cuando un cambio en una produce el cambio en la otra. La primera se observa en una tabla; la segunda casi nunca se demuestra con ella sola.

![Cuatro explicaciones posibles de una correlación: causa directa, causa inversa, un tercer factor y simple coincidencia](../../../assets/diagramas/clases/11-11-2.svg)

El cuadro reúne cuatro explicaciones de una coincidencia. Lo que se ve es que «A causa B» ocupa solo una de las cuatro casillas. Sostiene que antes de escribir «por» o «gracias a» hay que haber considerado las otras tres. No vale como lista completa: las causas pueden ser varias a la vez, con distinto peso, y la selección de los casos observados puede crear una relación que no existe en el conjunto.

Ejemplo inventado: las comarcas de Valdoria con más librerías tienen mejores resultados de lectura escolar. ¿Las librerías mejoran la lectura? Quizá las librerías se instalan donde hay más lectores. Quizá la renta familiar influye en ambas cosas. Lo que puede publicarse es que coinciden, qué especialistas proponen como explicación y qué estudio haría falta para saberlo.

Cuidado también con el salto de grupo a individuo. Que las comarcas con más renta compren más libros no significa que cada persona rica lea más.

### El gráfico honesto

Un gráfico es una afirmación visual. Elige la forma según la relación que muestras: **barras** para comparar categorías, **líneas** para evolución en el tiempo, **puntos** para relacionar dos variables. Los gráficos circulares solo se leen bien con muy pocas partes de un todo.

Reglas prácticas. En barras, el eje empieza en cero, porque la longitud representa la cantidad; en líneas puede no hacerlo, pero conviene que se vea. Los intervalos de tiempo deben estar a escala: un salto de tres años no puede ocupar lo mismo que uno. No uses dos ejes verticales distintos sin una razón muy clara, porque permiten hacer coincidir casi cualquier cosa. Titula con lo que el gráfico muestra, no con lo que sospechas. Escribe unidad, fuente y fecha.

Marca en el propio gráfico los cambios de criterio: una línea vertical con «desde aquí se cuentan registros automáticos». Y piensa en accesibilidad: no dependas solo del color, usa contraste suficiente y escribe una descripción que diga el dato principal, además de ofrecer la tabla.

### Contar la historia

Un texto de datos no es la tabla leída en voz alta. Empieza por el hallazgo en lenguaje llano, pon las cifras imprescindibles con su comparación, explica por qué puede estar pasando distinguiendo lo demostrado de lo propuesto y busca personas que vivan lo que la tabla resume. Redondea en la prosa lo que la precisión no necesita y deja el detalle en la tabla. Demasiadas cifras en un párrafo no informan más.

La **nota de método** cierra el trabajo: fuente y fecha de descarga, qué es una fila, filtros aplicados, decisiones de limpieza, cálculos, límites y dónde consultar la hoja. Es la forma que tiene el periodismo de datos de citar sus fuentes.

### Privacidad y responsabilidad

Que un dato sea accesible no significa que publicarlo sea inocuo ni legal. Las bases con nombres, direcciones o situaciones personales están sujetas a normas de protección de datos que dependen de la ley aplicable. Publica agregados cuando el individuo no sea la noticia, y vigila los grupos tan pequeños que permitan identificar a alguien.

### Revisar antes de publicar

El último control consiste en intentar romper tu propio hallazgo. Recalcula las cifras principales por un camino distinto: si las obtuviste con una tabla dinámica, repítelas filtrando y contando. Comprueba que cada número de la prosa coincide con el de la tabla y con el del gráfico, porque las correcciones de última hora suelen tocar solo uno de los tres.

Haz después la prueba de la sensibilidad: cambia una decisión discutible, como el año de partida, la forma de agrupar los sellos o el tratamiento de los vacíos, y mira si la conclusión sigue en pie. Si resiste, dilo en la nota de método. Si se da la vuelta, tu hallazgo depende de una elección y el lector tiene que saberlo.

Por último, muestra el resultado a alguien que conozca el terreno, como quien mantiene el registro o un librero, y pregúntale qué le parece imposible. Una cifra que sorprende a quien trabaja con ella cada día puede ser una noticia o puede ser un error tuyo. Antes de celebrarla, averigua cuál de las dos.

### Preguntas frecuentes

¿Puedo publicar un análisis si la base tiene errores? Sí, si conoces su tamaño, no alteran la conclusión y los declaras. Si no puedes estimarlos, limita la afirmación o no publiques.

¿Qué hago si la fuente corrige sus cifras después de publicar? Compara con tu copia guardada, averigua qué cambió y por qué, y si la conclusión se ve afectada publica una corrección visible con las dos cifras y la fecha de la revisión.

¿Sirve un modelo de lenguaje para analizar? Puede proponer fórmulas o explicar una función. No confíes en cifras que te devuelva sin reproducirlas en tu hoja, y no subas datos personales a servicios externos.

## Ejemplo guiado

### Caso 1: «se publica el doble»

Todas las cifras son inventadas. La hoja de la Cámara de Valdoria, tal como Nadia la resume:

| Año | Identificadores totales | Autoedición automática | Resto |
| --- | --- | --- | --- |
| Año 1 | 5.000 | 0 | 5.000 |
| Año 3 | 6.200 | 900 | 5.300 |
| Año 6 | 10.100 | 4.600 | 5.500 |

**Paso 1, comprobar la frase literal.** De 5.000 a 10.100 es algo más del doble. La cifra del discurso existe.

**Paso 2, mirar la definición.** La columna cuenta identificadores, no obras. La nota dice que las plataformas registran uno por formato desde el año 3.

**Paso 3, separar.** Sin el registro automático, el paso es de 5.000 a 5.500: diez por ciento más en cinco años.

**Paso 4, no pasarse al otro extremo.** Quitar la autoedición no es «la verdad» y contarla no es «mentira». Son libros o ediciones que existen. Lo que no se puede saber es cuántos habrían existido antes sin ser registrados.

**Paso 5, redactar.**

> Antes: «En Valdoria se publica el doble que hace cinco años».
>
> Después: «Los identificadores de libros registrados en Valdoria pasaron de unos 5.000 a unos 10.100 en cinco años. La mayor parte del aumento corresponde a registros automáticos de plataformas de autoedición, que antes no figuraban y que cuentan cada formato por separado. Sin ellos, el crecimiento fue de alrededor del diez por ciento».

**Paso 6, preguntar a una persona.** Nadia llama a la responsable del registro, que confirma el cambio y añade que algunos registros corresponden a ediciones que nunca llegaron a venderse. Es un límite nuevo para la nota de método, atribuido a ella.

### Caso 2: la nota de método

> Fuente: hoja anual de la Cámara del Libro de Valdoria (ficticia), descargada el día tal. Cada fila es un identificador. Se excluyeron las filas de subtotales. Se unificaron variantes de nombres de editorial; la lista de cambios está en el archivo adjunto. Límites: no mide obras, ejemplares ni ventas; el registro automático desde el año 3 impide comparar el total con los años anteriores sin separarlo.

El gráfico correspondiente es de barras apiladas, con el eje desde cero, los dos componentes distinguidos por color y por trama y una marca en el año 3.

### Caso 3: de la tabla a la persona

Con la hoja limpia, Nadia observa otra cosa: el número de editoriales que registran al menos un libro al año ha bajado, mientras el total de identificadores crecía. Antes de escribir «cierran las editoriales de Valdoria», hace tres comprobaciones.

Primero, la definición. Una editorial que no registró ningún libro un año no ha cerrado necesariamente; pudo no publicar ese año o publicar bajo el sello de otra. Cambia la frase: «registraron algún título menos editoriales».

Segundo, la composición. Filtra por tamaño y ve que la bajada se concentra en sellos que registraban uno o dos libros. Los que registraban más de veinte son casi los mismos. «Menos editoriales» describe sobre todo la desaparición, o el silencio, de iniciativas muy pequeñas.

Tercero, las personas. Llama a cinco de las que dejaron de aparecer. Supón que, en este ejemplo inventado, dos cerraron, una se integró en otra, una publica solo en digital sin registrar y la quinta no responde. La tabla señaló dónde preguntar; las llamadas mostraron que detrás de una misma ausencia había cosas distintas. El texto publicará la bajada en el registro, dirá que no equivale a cierres y contará los casos como ejemplos, sin convertirlos en porcentaje.

Observa la división del trabajo. Los datos dicen cuántos y cuándo. Las personas ayudan a entender cómo y por qué. Ninguna de las dos fuentes basta, y cada una corrige las exageraciones de la otra.

## Práctica

### Taller: una pregunta a una tabla

**Materiales.** Un conjunto de datos público sobre libros, bibliotecas o cultura de un organismo identificable; una hoja de cálculo. Si no encuentras uno, inventa sesenta filas y declara que son ficticias. **Tiempo:** dos a tres horas.

1. **Pregunta (15 min).** Escribe la que quieres saber y la que puedes responder.
2. **Procedencia (20 min).** Organismo, fecha de descarga, licencia, qué es una fila y diccionario de columnas.
3. **Copia y limpieza (45 min).** Conserva el original. Anota cada cambio con el número de filas afectadas.
4. **Comprobación (15 min).** Totales contra la fuente y veinte filas al azar.
5. **Análisis (30 min).** Al menos un total, una proporción y un cambio relativo.
6. **Gráfico (20 min).** Con título descriptivo, unidad, fuente y descripción textual.
7. **Nota (20 min).** Método, límites y tres cosas que los datos no permiten afirmar.

**Entregables:** `datos-titulos/limpia.csv`, `datos-titulos/pregunta.md`, `datos-titulos/grafico.png` y `datos-titulos/metodo.md`.

**Prueba de repetición.** Entrega la carpeta a otra persona. Si obtiene tus cifras siguiendo la nota, está completa. Si no, la diferencia te dirá qué paso no escribiste.

## Ejercicios

### 1. Precisa la pregunta

Convierte «los jóvenes ya no leen» en una pregunta respondible.

**Criterio de aceptación:** nombra edad, actividad medible, territorio, periodo y comparación. **Pista:** decide si la lectura en pantalla cuenta.

### 2. Media o mediana

Inventa siete adelantos con uno muy alto, calcula ambas y redacta una frase honesta.

**Criterio:** la frase no sugiere que la media sea lo habitual. **Solución:** da la mediana y menciona el rango.

### 3. Puntos y porcentajes

La traducción pasa de 8 a 12 por ciento del catálogo. Exprésalo de dos formas correctas y una incorrecta.

**Criterio:** cuatro puntos; cincuenta por ciento más de proporción; «subió un cuatro por ciento» es la incorrecta.

### 4. Causas rivales

Los premiados venden más. Escribe tres explicaciones que no sean «el premio hace vender».

**Criterio:** cada una señala qué dato la probaría. **Pista:** quién se presenta, qué editoriales, cómo vendía antes.

### 5. Arregla un gráfico

Un gráfico de barras empieza en 900 y muestra 950 y 1.000. Explica el efecto y corrígelo.

**Criterio:** la segunda barra parece el doble de la primera cuando la diferencia es pequeña; la versión corregida parte de cero o cambia a otra forma explicada.

### 6. Celdas vacías

En una tabla de bibliotecas, algunas no informan préstamos. Calcula el promedio tratando el vacío como cero y excluyéndolo, y decide.

**Criterio:** declaras cuántas faltan y por qué la elección es razonable. **Pista:** pregunta si faltan al azar o siempre las pequeñas.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Récord que se deshace al día siguiente | Cambio de criterio no leído | Revisar notas y preguntar a quien mantiene la base |
| Totales inflados | Subtotales sumados como filas | Filtrar y cuadrar con el total oficial |
| Porcentaje sin base | Se copia solo la cifra llamativa | Dar siempre el total y el punto de partida |
| Promedio que no describe a nadie | Valores extremos | Usar mediana y tramos |
| «Debido a» sin prueba | Correlación leída como causa | Enumerar rivales y atribuir hipótesis |
| Gráfico exagerado | Eje recortado o escala irregular | Partir de cero en barras y respetar el tiempo |
| Nadie puede repetir el cálculo | No se registró la limpieza | Columnas nuevas y bitácora de cambios |

El más grave es no saber qué es una fila, porque todo lo posterior puede ser impecable y contar otra cosa. El segundo es el vacío convertido en cero: no deja rastro, baja los promedios de quienes informan peor y suele perjudicar precisamente a los más pequeños.

## Autoevaluación

**1. ¿Qué es lo primero que preguntas ante una hoja nueva?**

<details><summary>Respuesta</summary>

Qué representa cada fila, y quién y con qué regla la anota. De eso depende qué significa cualquier recuento.

</details>

**2. ¿Por qué se conserva el archivo original?**

<details><summary>Respuesta</summary>

Permite rehacer la limpieza, demostrar qué cambiaste y explicar diferencias si la fuente revisa sus cifras.

</details>

**3. Una comarca tiene 3 librerías y 2.000 habitantes; otra, 30 y 100.000. ¿Cuál tiene más?**

<details><summary>Respuesta</summary>

En total, la segunda. Por habitante, la primera tiene 15 por cada 10.000 y la segunda 3. La respuesta depende de la pregunta, y con tres casos la tasa es muy sensible a una apertura o un cierre.

</details>

**4. ¿Qué hace engañosa una media correcta?**

<details><summary>Respuesta</summary>

Que la distribución sea muy desigual: pocos valores enormes la elevan y deja de representar el caso habitual.

</details>

**5. Dos series suben juntas diez años. ¿Qué puedes escribir?**

<details><summary>Respuesta</summary>

Que ambas subieron en ese periodo. Muchas cosas crecen con la población o el tiempo; para hablar de causa se necesitan mecanismo y diseño que descarten alternativas.

</details>

**6. ¿Cuándo puede un eje no empezar en cero?**

<details><summary>Respuesta</summary>

En gráficos de líneas o puntos, donde se lee la posición y la variación, siempre que la escala sea visible. En barras la longitud representa la magnitud y debe partir de cero.

</details>

**7. ¿Qué debe permitir una nota de método?**

<details><summary>Respuesta</summary>

Que otra persona llegue a las mismas cifras y entienda qué no miden: fuente, fecha, unidad, filtros, limpieza, cálculos y límites.

</details>

**8. Una tabla pública contiene nombres. ¿Puedes publicarla entera?**

<details><summary>Respuesta</summary>

No necesariamente. La accesibilidad no resuelve la protección de datos ni el daño posible. Se evalúa el interés público, la ley aplicable y si bastan los agregados.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Diccionario de datos | data dictionary | Descripción de las columnas, unidades y reglas de una base. |
| Limpieza de datos | data cleaning | Corrección y homogeneización documentada antes de analizar. |
| Tasa | rate | Cantidad referida a una base común, como habitantes. |
| Mediana | median | Valor central de una serie ordenada. |
| Punto porcentual | percentage point | Diferencia aritmética entre dos porcentajes. |
| Correlación | correlation | Tendencia de dos variables a variar juntas. |
| Variable de confusión | confounder | Factor que influye en las dos variables observadas. |
| Nota de método | methodology note | Explicación de origen, tratamiento y límites de los datos. |

## Evidencia y criterio de aceptación

El artefacto es la carpeta `datos-titulos`: hoja de datos limpia, una pregunta, un gráfico y una nota de método y límites.

Lista de verificación:

- El original se conserva sin cambios.
- Está escrito qué es una fila y quién la produce.
- Cada cambio de limpieza queda registrado.
- Los totales se cotejaron con la fuente.
- El gráfico tiene título, unidad, fuente y descripción textual.
- La nota dice al menos tres cosas que no se pueden afirmar.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Pregunta | Vaga | Respondible | Declara la distancia con la curiosidad inicial |
| Tratamiento | Sin rastro | Documentado | Repetido por otra persona |
| Interpretación | Causa sin prueba | Describe con base | Examina rivales y cambios de criterio |
| Gráfico | Distorsiona | Fiel y legible | Accesible y con límites marcados |

## Límites

La clase no enseña estadística inferencial, muestreo en profundidad, programación ni diseño avanzado de visualizaciones. Ante márgenes de error, modelos o predicciones, consulta a especialistas. Las estadísticas del libro no son comparables automáticamente entre países porque cambian definiciones, coberturas y obligaciones de registro. El bloque de datos, analítica y economía editorial retoma estas herramientas para decidir en una editorial.

Sobre derechos, revisa la licencia de cada base antes de redistribuirla. Sobre inteligencia artificial, declara su uso y reproduce cada cálculo. Las normas de datos personales dependen de la ley aplicable; esto no es asesoría legal.

## Fuentes

- *The Data Journalism Handbook*, coordinado en sus ediciones por colectivos de periodismo y academia. Qué respalda: manual en línea organizado en torno a obtener, comprender y comunicar datos (índice consultado) (verificada: https://datajournalism.com/read/handbook/one/; consultada el 2026-12-25).
- Darrell Huff, *How to Lie with Statistics*, 1954. Qué respalda: se remite a ella para los engaños habituales con promedios, bases y gráficos; no comprobado en la obra (ficha confirmada: https://en.wikipedia.org/wiki/How_to_Lie_with_Statistics; consultada el 2026-12-25; contenido no consultado).
- Alberto Cairo, *How Charts Lie*, 2019. Qué respalda: se remite a ella para la lectura crítica de visualizaciones; no comprobado en la obra (ficha confirmada: https://wwnorton.com/books/9781324001560; consultada el 2026-12-25; contenido no consultado).
- Philip Meyer, *Precision Journalism*. Qué respalda: se remite a ella para la aplicación de métodos de las ciencias sociales al periodismo; no comprobado en la obra (ficha confirmada: http://catalogue.bnf.fr/ark:/12148/cb351956855; consultada el 2026-12-25; contenido no consultado).
- Agencia Internacional del ISBN, manual de usuarios del sistema. Qué respalda: el ISBN distingue ediciones y formatos de un producto (7.ª edición del manual) (verificada: https://www.nb.no/content/uploads/2018/04/ISBN-International-Users-Manual-7th-edition_absolutely_final.pdf; consultada el 2026-12-25).

## Conexiones y siguiente paso

Los datos continúan el trabajo de Periodismo de investigación y alimentan el Reportaje. El bloque de datos, analítica y economía editorial aplica las mismas cautelas a ventas y costes.

Antes de pasar, relee tu nota de método como si la hubiera escrito otra persona y marca la frase que menos creerías sin ver la hoja. Esa frase es la primera candidata a una comprobación más.

La siguiente clase es Verificación de hechos (fact-checking). La frase sobre el doble de publicaciones ya fue, sin decirlo, una verificación: identificaste la afirmación, buscaste la fuente y la calificaste. Ahora harás de ese recorrido un método para cualquier afirmación, también las que no vienen en números.

---

<div align="center">

**[← Clase 11.10](../../11/10/README.md) · [📘 Bloque 11](../../../partes/11-periodismo.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 11.12 →](../../11/12/README.md)**

[⏮ Bloque 10](../../../partes/10-humor-y-comedia.md) · [Bloque 12 ⏭](../../../partes/12-articulos-ensayo-y-no-ficcion.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
