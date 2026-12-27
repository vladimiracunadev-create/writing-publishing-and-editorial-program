<div align="center">

# 📗 Clase 42.03 — Análisis de mercado del libro

**Bloque 42 · Datos, analítica y economía editorial · clase 3 de 18**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 42.02](../../42/02/README.md) · [📘 Bloque 42](../../../partes/42-datos-analitica-y-economia-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 42.04 →](../../42/04/README.md)**

[⏮ Bloque 41](../../../partes/41-historia-del-libro-y-de-la-edicion.md) · [Bloque 43 ⏭](../../../partes/43-critica-y-teoria-literaria.md)

</div>

---

**Roles que más usan esta parte:** [Gerente comercial y de ventas](../../../roles/gerente-comercial-ventas.md) · [Gerente de marketing editorial](../../../roles/gerente-marketing-editorial.md) · [Analista de datos editoriales](../../../roles/analista-datos-editoriales.md)

## Antes de empezar

Traes dos piezas de las clases anteriores: un inventario de fuentes con sus límites y una tabla de indicadores de tus títulos. Ambas miran hacia dentro. Ahora necesitas mirar el espacio donde esos libros compiten: cuánto se compra, por qué vías, quién más está ahí y qué está cambiando. De las clases sobre géneros y tipos de libros traes la idea de categoría, y de las clases de marketing, la de público y posicionamiento.

El caso conductor es **Ediciones Faro de Tinta**, editorial inventada de divulgación y narrativa breve. Su editora ficticia, Lucía Paredes, quiere proponer un libro sobre fauna marina del litoral para adultos curiosos. La gerencia pregunta: «¿Qué tan grande es el mercado?». Alguien responde «enorme, todos aman el mar»; otra persona dice «diminuto, la divulgación no vende». Ambas frases son opiniones sin medida. El trabajo de esta clase es reemplazarlas por una estimación con supuestos a la vista.

Vas a producir `informe-segmento.md`: un informe de una página sobre un segmento con tamaño estimado, competidores, canales y fuentes citadas. Todas las cifras del ejemplo son inventadas para practicar el método y no describen ningún país real.

## Resultados de aprendizaje

Al terminar la clase podrás:

1. Delimitar un mercado con género, público, idioma, formato, canal y territorio.
2. Distinguir mercado total, mercado atendible y porción que razonablemente puedes obtener.
3. Estimar el tamaño por dos caminos y explicar por qué discrepan.
4. Construir un cuadro de competidores con criterios comparables.
5. Describir los canales por los que se compra y cómo condicionan precio y visibilidad.
6. Separar una tendencia sostenida de un pico o una moda, y declarar el grado de confianza.

## Por qué importa

Toda decisión de publicar es, lo digas o no, una apuesta sobre un mercado. Si no lo delimitas, la apuesta se hace sobre una imagen borrosa: «a la gente le gusta», «no hay nada parecido», «hay demasiada oferta». Esas frases no permiten calcular una tirada ni fijar un precio.

La delimitación también protege de dos errores opuestos. El primero es creer que un mercado grande garantiza ventas; una categoría enorme puede estar dominada por pocos títulos y canales a los que no llegas. El segundo es descartar un nicho porque es pequeño, cuando un nicho bien atendido puede sostener un libro con tirada corta y buen margen.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Delimitación | Se fijan fronteras explícitas | Sin ellas el tamaño no se puede estimar |
| Tamaño | Cifra con supuestos y rango | Orienta tirada y presupuesto |
| Atendible | Se recorta por canal y formato | Evita contar lectores inalcanzables |
| Competidores | Se comparan rasgos concretos | Muestra huecos y saturación |
| Canales | Cada vía tiene reglas y márgenes | El canal decide visibilidad y precio |
| Tendencias | Se observan series, no anécdotas | Evita perseguir modas ya vencidas |

## La idea, paso a paso

### Qué es un mercado para un libro

Un **mercado** es el conjunto de personas u organizaciones que podrían comprar algo, junto con las vías por las que lo hacen y la oferta entre la que eligen. No es un número guardado en alguna parte: es una construcción que tú defines para responder una pregunta. Si cambias la frontera, cambia el tamaño.

Por eso el primer paso no es buscar datos sino **delimitar**. Cuatro fronteras mínimas. El **género o categoría**: divulgación científica, poesía, novela juvenil. El **público**: adultos curiosos, estudiantes de enseñanza media, especialistas. El **formato**: papel, EPUB, audio. El **territorio e idioma**: en español, en un país determinado o en varios. A estas suele sumarse el **canal**, que examinarás aparte.

Mira la diferencia. «El mercado de divulgación» es una frontera tan ancha que incluye astronomía, cocina científica, autoayuda con lenguaje de neurociencia y manuales escolares. «Divulgación de ciencias naturales para adultos, en español, en papel, vendida en librerías y ferias de tal territorio» es un mercado que puedes empezar a medir y a comparar.

La frontera no se elige para que salga grande. Se elige para que describa a quienes realmente podrían considerar tu libro como alternativa. Una pregunta útil: si tu libro no existiera, ¿qué compraría esta persona en su lugar? Lo que responda marca el borde.

### Categorías comerciales y categorías de lectura

Las categorías que usan tiendas y catálogos son convenciones para ordenar. Los lectores no siempre las respetan: alguien compra un libro sobre fauna marina como regalo, como apoyo para clase o como lectura de viaje. Cuando delimites, combina la categoría comercial, que te permite buscar datos, con el uso que le dará el comprador, que te permite entender la decisión.

Las clasificaciones temáticas normalizadas, como las que se emplean en los metadatos del libro, ayudan a buscar títulos comparables con criterio. Tienen versiones que se actualizan, de modo que conviene anotar cuál usaste. Una ficha sin versión no se puede repetir al año siguiente.

### Mercado total, atendible y obtenible

Es útil distinguir tres tamaños, de mayor a menor. El **mercado total** es toda la demanda de la categoría delimitada. El **mercado atendible** es la parte que tu oferta puede alcanzar con sus formatos, canales, idioma y condiciones. La **porción obtenible** es lo que puedes ganar en un plazo, con tus recursos y frente a la competencia. Los nombres en inglés que circulan son TAM, SAM y SOM.

La confusión habitual es presentar el total como si fuera tu objetivo. «El mercado es de cientos de miles de ejemplares; con que consigamos un 1 %...» es un razonamiento que suena modesto y no lo es: nada te dice que puedas acceder a ese 1 %. El camino para estimar tu porción empieza en lo que puedes tocar: librerías donde llegas, ferias donde estás, lectores que tienes en el boletín.

![Tres capas anidadas: mercado total de la categoría, mercado que puedes atender y porción que razonablemente puedes obtener](../../../assets/diagramas/clases/42-03-1.svg)

La figura muestra tres capas anidadas; lo que importa es que cada una está contenida en la anterior y se justifica por un recorte explícito. Sostiene la conclusión de que la cifra para decidir la tirada es la interior, no la exterior. Deja de valer si el recorte se hace con porcentajes elegidos al gusto: cada paso de una capa a otra necesita un supuesto escrito y discutible.

### Estimar desde arriba

El método **desde arriba** parte de una cifra global de una fuente y la recorta con porcentajes. Supón, con datos inventados, que un informe sectorial estima en 40.000 los ejemplares vendidos en un año en la categoría «divulgación de ciencias naturales» del territorio. Luego estimas que los temas marinos son el 5 %, es decir 2.000 ejemplares. Si tus canales cubren el 60 % de las ventas de la categoría, el atendible sería 1.200. Si, por recursos y competencia, apuntas a una porción del 15 %, el resultado es 180 ejemplares en un año.

Escrito así, cada número se puede discutir. ¿De dónde sale el 5 %? Si la respuesta es «de la nada», entonces 180 también sale de la nada, por muy exacto que parezca. El método desde arriba es útil para situar el orden de magnitud y es frágil cuando los porcentajes son inventados. Márcalos como supuestos y, cuando puedas, reemplázalos por datos.

Atención a la cifra inicial. Un informe puede hablar de facturación y no de ejemplares, de ventas en un panel y no en el total, o de un año distinto. Antes de recortar, confirma qué mide, como viste en la clase sobre fuentes.

### Estimar desde abajo

El método **desde abajo** suma unidades concretas. Enumera los puntos de venta y ocasiones donde podrías vender y, para cada uno, una cantidad razonable basada en experiencia propia o en comparables.

Para el libro marino de Faro de Tinta, con supuestos inventados: 40 librerías atendidas, a razón de 4 ejemplares al año cada una, 160; 6 ferias con 15 ejemplares cada una, 90; ventas por la web y el boletín, 50. Total: 300 ejemplares.

La fuerza del método está en que cada sumando se puede revisar con datos propios: ¿cuántos ejemplares de un título parecido vendió una librería media el año pasado? Su debilidad es que suele sumar optimismos: se supone que todas las librerías aceptarán el libro, que ninguna devolverá y que las ferias serán buenas. Aplica un descuento explícito por rechazo y devolución, y muéstralo.

![Dos métodos de estimación del tamaño: partir de una cifra global y recortar, o sumar puntos de venta y compras esperadas](../../../assets/diagramas/clases/42-03-2.svg)

La comparación contrapone dos caminos que responden a la misma pregunta con insumos distintos. La conclusión que sostiene es que conviene hacer ambos, porque cuando coinciden en orden de magnitud la estimación gana apoyo y cuando discrepan te indican qué supuesto revisar. Deja de valer si ambos usan el mismo dato de origen: entonces coinciden por construcción y no se validan.

### Qué hacer con la discrepancia

En el ejemplo, desde arriba salen 180 y desde abajo 300. No las promedies. Busca la causa. Puede ser que el 15 % de porción sea demasiado prudente, que las 40 librerías sean demasiadas, que las ferias vendan libros que el informe sectorial no cuenta o que el 5 % de temas marinos esté subestimado. Cada hipótesis se puede comprobar: pidiendo a cinco librerías cuánto venden de libros marinos, revisando el detalle de tus ferias o preguntando qué cubre el informe.

La salida más honesta es un **rango** con escenarios: bajo 180, medio 240, alto 300, y la condición que distingue cada uno. Un rango no es indecisión: es la forma de decir cuánto sabes. En el caso del libro marino, el rango justifica una tirada corta con reposición antes que una grande.

### Mapa de competidores

Un **competidor** es cualquier oferta que el comprador podría elegir en lugar de la tuya. Para analizarlos, construye una tabla con criterios comparables: título, editorial, año, público, extensión, formato, precio, rasgo diferencial, canales donde se ve. Selecciona entre cinco y diez comparables; más no aportan si no los analizas.

Observa lo que sí puedes observar: qué está disponible hoy, a qué precio se ofrece, cómo se describe, qué dicen las reseñas sobre carencias. No puedes observar, salvo que tengas la fuente, cuánto venden. Un puesto en un ranking de tienda depende de la categoría, del momento y de reglas no publicadas, así que no lo conviertas en unidades vendidas.

Una decisión importante es separar **comparables** de **referentes aspiracionales**. El libro más famoso de la categoría puede servirte para aprender, pero no para estimar tus ventas si detrás tiene un autor mediático o una campaña fuera de tu alcance.

![Cuatro cuadrantes que cruzan cercanía temática alta o baja con canal compartido o distinto para clasificar competidores](../../../assets/diagramas/clases/42-03-3.svg)

El cuadro cruza cercanía temática y canal. Lo que se ve es que dos libros sobre el mismo tema pueden no competir si no llegan a las mismas mesas, y que un libro de otro tema sí te disputa espacio si ocupa la misma. Sostiene la idea de que competir es competir por atención, espacio y dinero. Deja de valer si las categorías se vuelven rígidas: en una tienda en línea el «canal» es un algoritmo que mezcla temas, y la frontera es más porosa.

### Canales: por dónde llega el comprador

Cada canal tiene sus propias reglas. La **librería** recomienda, expone en mesa y devuelve. La **distribuidora** concentra la logística a cambio de un descuento. La **feria** permite hablar con el lector y vender a precio pleno, con costos de puesto y tiempo. La **venta directa** por la web deja mayor margen y exige generar el tráfico. Las **tiendas en línea** y las plataformas tienen comisiones y algoritmos que condicionan la visibilidad. Las **compras institucionales**, de bibliotecas o programas de lectura, tienen plazos y requisitos propios.

Al analizar un mercado, pregunta por canal: ¿cuánto pesa en la categoría?, ¿qué descuento o comisión exige?, ¿qué condiciones de devolución tiene?, ¿qué necesitas para entrar? Un mercado atendible depende más de la respuesta a la última pregunta que del tamaño total.

### Tendencias, modas y estacionalidad

Una **tendencia** es un cambio sostenido en una dirección durante varios periodos. Una **moda** sube deprisa y baja también. La **estacionalidad** es un patrón que se repite cada año. Confundirlas cuesta dinero: quien publica para una moda suele llegar cuando la curva ya cae, porque un libro tarda meses en producirse.

Para sospechar de una tendencia, mira al menos tres o cuatro periodos comparables y pregúntate si el cambio aparece en más de una fuente. Para identificar estacionalidad, compara el mismo mes entre años. Un anuncio, una serie de televisión o una efeméride pueden explicar un salto sin que haya interés duradero.

No necesitas pronosticar el futuro para tomar una decisión sensata. Basta con preguntar: si la moda termina en seis meses, ¿el libro sigue teniendo lectores? Un libro sobre fauna de un litoral puede ser de fondo; uno sobre una noticia reciente probablemente no.

### Huecos y saturación

Un **hueco** es una necesidad de un público que la oferta actual no atiende bien. Una **saturación** es una oferta abundante y parecida que compite por los mismos compradores. Ni el hueco garantiza demanda ni la saturación la niega: una categoría llena puede tener compradores fieles, y un hueco puede existir porque a nadie le interesa.

Para distinguir un hueco real, busca evidencias de demanda, no solo de ausencia: preguntas repetidas de lectores, libreros que piden el tema, búsquedas en tu propia web, asistencia a charlas. Si la única prueba es «no encontré nada parecido», considéralo una hipótesis.

### Compradores, usuarios y quienes deciden

En muchos libros quien paga no es quien lee. Un libro infantil lo compra un adulto y lo usa una niña; un manual escolar lo elige un docente y lo paga una familia; una guía para un parque puede comprarla una municipalidad que la regala. Cuando delimites un mercado, pregunta por separado quién **decide**, quién **paga** y quién **usa**.

Esta distinción cambia canales y argumentos. Si la compra la decide un docente, la librería de barrio puede pesar poco y el contacto con establecimientos mucho. Si la decide una institución, hay plazos de presupuesto y requisitos administrativos que definen cuándo puede ocurrir la venta. Un análisis que solo describe al lector ideal deja fuera a quien firma la orden.

En el libro marino de Faro de Tinta conviven al menos tres compradores: el adulto que lo quiere para sí, la persona que busca un regalo de viaje y la escuela o biblioteca que lo adquiere para su colección. Cada uno responde a señales distintas. El regalo depende del momento del año y de la presentación física; la biblioteca, del catálogo, de la descripción y del precio por unidad en compras múltiples. No sumes a los tres como si fueran uno.

### Entrevistas breves como evidencia de demanda

Cuando los datos públicos no existen, una pequeña investigación propia aporta mucho si se hace con cuidado. Conversa con cinco libreros y diez lectores potenciales. No preguntes «¿te gustaría un libro sobre el mar?», porque casi todos dirán que sí por cortesía. Pregunta por conductas pasadas: «¿Cuál fue el último libro de naturaleza que compraste o vendiste?», «¿Alguien te ha pedido algo de este tema?», «¿Qué hiciste cuando no lo tenías?».

Las conductas declaradas sobre el pasado son mejores que las intenciones sobre el futuro, aunque ninguna es perfecta. Anota lo que te dicen con sus palabras y guarda la diferencia entre lo que ocurrió y lo que la persona opina que pasaría. Cinco conversaciones no miden porcentajes: sirven para descubrir motivos, obstáculos y palabras que la gente usa, algo que luego puedes convertir en una pregunta medible.

### Señales indirectas y sus trampas

Hay señales que no miden ventas y, aun así, orientan. El número de actividades sobre un tema en bibliotecas y centros culturales, la frecuencia con que aparece en programas escolares, las búsquedas en tu propia web, las consultas en ferias y las listas de espera. Cada una tiene un sesgo: las búsquedas en tu web provienen de quienes ya te conocen; la asistencia a una charla gratuita no implica disposición a pagar; un tema presente en un programa escolar puede resolverse con material que ya existe.

Úsalas como un conjunto. Si tres señales independientes suben a la vez, hay más motivo para creer en una demanda que si solo una lo hace. Y escribe para cada una qué la haría engañosa. Ese ejercicio, breve, evita que la suma de señales débiles se convierta en una certeza que nadie comprobó.

### Actualizar el análisis

Un análisis de mercado caduca. Cambian los precios, entran y salen competidores, se abre o cierra un canal. Guarda la fecha de cada dato y define cuándo vas a revisar el informe: antes de decidir la tirada, al recibir las devoluciones del primer semestre o al cumplir un año. Si vuelves a él sin fechas, no sabrás qué sigue siendo cierto.

Actualizar no es rehacer todo. Basta con revisar las fronteras, comprobar los comparables y confrontar la estimación previa con lo que ocurrió. Comparar lo estimado con lo real es la mejor escuela de estimación que existe, y casi nadie la hace. Anota la diferencia y la causa probable, sin ocultar los errores.

### Territorio, idioma y circulación

«En español» no define un mercado único. Los países hispanohablantes difieren en poder adquisitivo, impuestos, hábitos de compra, redes de librerías y costos de envío. Un libro impreso en un país puede resultar muy caro en otro al sumar transporte y aduana, mientras un archivo digital cruza fronteras con menos fricción, aunque sujeto a las condiciones de cada tienda y a los derechos territoriales del contrato.

Por eso, si tu análisis habla de «el mercado en español», descompónlo. Pregunta en qué países podrás vender físicamente, en cuáles solo digitalmente y en cuáles ni eso. Revisa también qué derechos tienes: publicar en un territorio para el que no tienes licencia no es una oportunidad de mercado, es un problema legal que depende de la ley aplicable y del contrato. Y ajusta los comparables: un título exitoso en otro país puede no haber circulado en el tuyo, o haberlo hecho con otro precio y otra edición.

El vocabulario también importa. La fauna de un litoral tiene nombres locales distintos según la región, y un libro que usa solo los de un país puede resultar ajeno en otro. No es una cuestión estadística, pero condiciona a quién llega.

### Límites de cualquier estimación

El mercado del libro es pequeño en muchas categorías y los datos públicos son escasos. Las cifras cambian de definición y no siempre distinguen canales. Una estimación honesta declara supuestos, rango, fecha y grado de confianza: **alto** cuando hay datos propios y externos que coinciden, **medio** con una fuente sólida y supuestos razonables, **bajo** cuando casi todo es supuesto. Poner «confianza baja» no desacredita el informe; lo hace útil.

### El precio y la franja de la oferta

Delimitar un mercado incluye saber a qué precios se mueve la oferta. Recoge los precios de tus comparables con la fecha de consulta y ordénalos. No te quedes con el promedio: mira la **franja**, el rango donde se concentra la mayoría, y los extremos que la distorsionan. Un atlas de gran formato con precio muy alto no debe mover tu referencia si compite en otra mesa. Anota también si el precio incluye impuestos y si es de tapa o de tienda con rebaja, porque mezclar precios de lista con ofertas temporales crea una franja falsa. Más adelante, la clase de elasticidad volverá sobre lo que ocurre cuando mueves el tuyo.

## Ejemplo guiado

### Caso: el segmento de fauna marina

Ficticio de principio a fin.

**Paso 1: delimitar.** Lucía escribe: «Divulgación de fauna y ecosistemas marinos del litoral, para adultos curiosos y familias, en español, en papel, vendida en librerías, ferias y web propia del territorio, en el periodo de un año».

**Paso 2: buscar datos.** Anota el registro de ISBN como contexto de oferta, no de ventas, y sus propios indicadores de dos libros marinos anteriores. No encuentra una cifra de unidades vendidas para el subtema y lo declara.

**Paso 3: estimar.** Desde arriba, con el informe inventado, 180 ejemplares. Desde abajo, 300. Escribe los supuestos de ambos.

**Paso 4: competidores.** Arma una tabla con seis títulos comparables:

| Comparable (inventado) | Público | Precio | Rasgo | Canal visible |
| --- | --- | --- | --- | --- |
| Guía de la orilla | Familias | 16 | Láminas | Librerías y ferias |
| Bajo la marea | Adultos | 22 | Ensayo narrativo | Librerías |
| Aves del roquerío | Aficionados | 18 | Fichas | Web de la editorial |
| Atlas de algas | Especialistas | 35 | Técnico | Universidades |
| El mar para niños curiosos | Niños | 14 | Ilustrado | Tiendas en línea |
| Faros y ballenas | Adultos | 20 | Crónica | Librerías y ferias |

**Paso 5: conclusiones.** El antes: «No hay nada así; el mercado es enorme». El después:

> «Segmento atendible estimado entre 180 y 300 ejemplares al año (confianza baja). Hay seis comparables, ninguno combina ensayo narrativo y láminas para adultos. El hueco es una hipótesis: falta evidencia de demanda. Propuesta: consultar a cinco librerías y medir interés en dos ferias antes de decidir la tirada».

**Paso 6: qué refutaría la conclusión.** Si las librerías consultadas dicen que libros similares no se mueven, o si en las ferias casi nadie pregunta, el escenario bajo pasa a ser el alto.

### Cómo leer la tabla de comparables

La tabla de seis títulos no es un adorno. De ella salen tres observaciones que se pueden discutir. Los precios visibles van de 14 a 35, con la mayoría entre 16 y 22; el atlas técnico queda fuera de esa franja y del mismo público. Hay libros para familias y para aficionados, y el ensayo narrativo para adultos aparece en un solo título. Y la web de la propia editorial es el canal de uno de ellos, lo que sugiere que la venta directa es posible cuando hay una comunidad.

Ninguna de las tres observaciones habla de ventas. Si Lucía escribiera «los libros narrativos venden poco porque solo hay uno», habría confundido oferta con demanda. La formulación correcta es: «la oferta de ensayo narrativo es escasa; no sabemos si por falta de demanda o por falta de intentos».

### Caso breve: poesía local

Camila Rojas, poeta inventada, quiere saber si su libro tiene mercado. Delimita: poesía contemporánea en español, en papel, de autores vivos del territorio, vendida en presentaciones y librerías. No hallará cifras públicas útiles. Su estimación legítima es desde abajo: cuántas presentaciones puede hacer, cuántas personas asisten a las suyas y a otras comparables, cuántos ejemplares venden en mano autores que conoce. El resultado puede ser de cien o doscientos ejemplares, y para ese tamaño la impresión bajo demanda o una tirada muy corta son opciones razonables. El análisis de mercado aquí no sirve para soñar grande sino para elegir bien el formato de producción.

### Cómo se redacta una página que se pueda discutir

Caso ficticio: la primera versión del informe de Lucía tenía una página de prosa entusiasta y un solo número. La versión revisada usa cuatro bloques cortos.

**Segmento.** La frontera completa en dos frases, con territorio y periodo.

**Tamaño.** «Atendible estimado: 180 a 300 ejemplares en un año. Confianza baja. Supuestos principales: peso del subtema en la categoría, 40 librerías receptivas, ferias como canal relevante».

**Oferta.** La tabla de comparables reducida a las columnas que sustentan una decisión: público, precio y canal.

**Siguiente comprobación.** «Antes del día 30: llamar a cinco librerías por el desempeño de libros de naturaleza; medir interés en dos ferias con una hoja de pedidos anticipados, sin comprometer precio».

Nota que el informe no oculta lo que no sabe y propone una forma de saberlo. La gerencia puede entonces decidir con conciencia: autorizar la comprobación, avanzar con una tirada corta o esperar. Cualquiera de las tres es legítima; lo que no lo es, es decidir creyendo que la estimación es más firme de lo que es.

### Antes y después de un supuesto

Toma el porcentaje del subtema. La primera versión decía «el 5 % de la divulgación es marina», como si fuera un hecho. La versión corregida dice: «Supuesto: 5 % de la categoría. Origen: conteo manual de temas en el catálogo de tres librerías; no mide ventas. Rango plausible: 3 % a 8 %». Con ese rango, la estimación desde arriba se mueve: 40.000 por 3 % por 60 % por 15 % da 108 ejemplares; con 8 %, 288. El resultado cambia casi tres veces solo por un porcentaje. Ahora se entiende por qué conviene saber qué supuesto pesa más y gastar en él el esfuerzo de comprobación.

### Lo que no te dice un comparable

Los comparables muestran qué existe, no qué funciona. Un libro visible puede venderse poco, y uno casi invisible puede sostenerse con compras institucionales. Si un comparable te importa, pregunta a quien lo venda o usa datos propios. Si no los tienes, di «disponible y visible» en lugar de «exitoso».

## Práctica

### Taller: informe de un segmento

**Materiales.** Acceso a catálogos y tiendas, tus indicadores de la clase anterior si los tienes, hoja de cálculo.

**Tiempo.** 100 minutos.

1. **Frontera (10 min).** Escribe el segmento con género, público, formato, idioma, territorio y canales.
2. **Fuentes (15 min).** Lista las que usarás y anota qué cuenta cada una.
3. **Desde arriba (15 min).** Calcula con supuestos explícitos.
4. **Desde abajo (15 min).** Suma puntos de venta y ocasiones, con descuento por rechazo y devolución.
5. **Comparables (20 min).** Tabla de seis a diez títulos.
6. **Canales y tendencias (10 min).** Una línea por canal y, si hay serie, una frase sobre tendencia o estacionalidad.
7. **Redacción (15 min).** Una página con tamaño en rango, grado de confianza, huecos y próxima comprobación.

**Entregables.** `informe-segmento.md`, `supuestos.md` con cada porcentaje y su origen, y la tabla de comparables.

## Ejercicios

### 1. Delimita tres mercados

Convierte «libros de historia», «literatura infantil» y «cocina» en tres mercados delimitados.

**Criterio de aceptación:** cada uno tiene público, formato, territorio y canal. **Pista:** pregunta qué compraría la persona en lugar de tu libro.

### 2. El 1 % engañoso

Un colega dice: «El mercado es de 500.000 ejemplares; con 1 % vendemos 5.000». Escribe tres preguntas que desmontan o confirman la frase.

**Criterio:** preguntan por atendible, canal y fuente. **Pista:** ¿a cuántos de esos 500.000 compradores puedes llegar de verdad?

### 3. Estimación doble

Con datos inventados, calcula desde arriba: 12.000 ejemplares de la categoría, 8 % del subtema, 50 % atendible y 20 % de porción. Calcula desde abajo: 25 librerías a 3 ejemplares, 4 ferias a 20, web 30.

**Criterio:** dos resultados y una explicación de la diferencia. **Solución comentada:** desde arriba 12.000 × 0,08 × 0,5 × 0,2 = 96; desde abajo 75 + 80 + 30 = 185. La discrepancia puede deberse a una porción conservadora o a ferias que la cifra sectorial no recoge; hay que comprobarlo, no promediar.

### 4. Tendencia o pico

Te dan ventas anuales de un tema: 100, 105, 108, 240, 112. ¿Qué concluyes?

**Criterio:** identificas el cuarto año como posible pico y propones investigar su causa. **Pista:** compara los años anteriores y posterior; una sola observación alta no hace tendencia.

### 5. Cuadrantes

Coloca seis comparables inventados en el cuadro de cercanía y canal y justifica cada ubicación.

**Criterio:** cada uno con una razón observable. **Pista:** no uses «me parece parecido»; nombra el rasgo.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Un número enorme sin contexto | Se presenta el total como objetivo | Recorta por atendible y obtenible |
| Cifras sin fuente | Se copió de memoria o de un artículo | Anota fuente y fecha, o márcalo como supuesto |
| Promediar dos estimaciones distintas | Se evita investigar la causa | Revisa los supuestos y presenta un rango |
| El ranking se toma como ventas | Se confunde visibilidad con volumen | Trátalo como señal, no como unidades |
| Perseguir una moda ya en descenso | Se olvida el plazo de producción | Pregunta si el libro aguanta sin la moda |
| «No hay nada parecido» como prueba | Se confunde hueco con demanda | Busca evidencia de que alguien lo quiere |

El error más serio es presentar un número preciso como si fuera un hecho. «180 ejemplares» sin supuestos se discute menos que «entre 180 y 300, con confianza baja», y por eso es más peligroso. El segundo es el comparable aspiracional: sirve para soñar y distorsiona la tirada.

## Autoevaluación

**1. ¿Qué diferencia hay entre mercado total y atendible?**

<details><summary>Respuesta</summary>

El total es toda la demanda de la categoría delimitada; el atendible es la parte que tu formato, canal, idioma y territorio pueden alcanzar. El atendible nunca es mayor que el total.

</details>

**2. ¿Por qué no conviene promediar las estimaciones desde arriba y desde abajo?**

<details><summary>Respuesta</summary>

Porque la discrepancia señala un supuesto dudoso. Promediar la oculta. Conviene encontrar la causa y presentar un rango con las condiciones de cada extremo.

</details>

**3. ¿Puedes deducir ventas de un ranking de tienda?**

<details><summary>Respuesta</summary>

No sin una fuente que lo permita. El ranking depende de la categoría, el momento y reglas no publicadas. Indica visibilidad relativa, no unidades.

</details>

**4. ¿Qué comprobarías antes de hablar de tendencia?**

<details><summary>Respuesta</summary>

Varios periodos comparables, más de una fuente y si el cambio persiste tras descartar estacionalidad y sucesos puntuales.

</details>

**5. ¿Cómo sabes si un hueco tiene demanda?**

<details><summary>Respuesta</summary>

Con señales positivas: preguntas de lectores, pedidos de libreros, búsquedas propias, asistencia a actividades. La mera ausencia de oferta no prueba demanda.

</details>

**6. ¿Qué significa confianza baja en una estimación?**

<details><summary>Respuesta</summary>

Que la mayor parte descansa en supuestos no comprobados. Aconseja decisiones reversibles, como tirada corta, y un plan para mejorar los datos.

</details>

**7. ¿Por qué el canal cambia el tamaño atendible?**

<details><summary>Respuesta</summary>

Porque los compradores de un canal al que no accedes no están a tu alcance, por muchos que sean, y cada canal tiene requisitos de entrada propios.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Mercado | market | Compradores potenciales, sus vías de compra y la oferta entre la que eligen. |
| Segmento | segment | Parte del mercado delimitada por rasgos comunes. |
| Mercado total | total addressable market | Toda la demanda de la categoría definida. |
| Mercado atendible | serviceable available market | Parte del total que tu oferta puede alcanzar. |
| Porción obtenible | serviceable obtainable market | Lo que puedes ganar con tus recursos y plazo. |
| Comparable | comparable title | Libro semejante usado como referencia de oferta. |
| Canal | sales channel | Vía por la que un comprador accede al libro. |
| Tendencia | trend | Cambio sostenido en varios periodos. |
| Estacionalidad | seasonality | Patrón que se repite en el calendario. |
| Saturación | market saturation | Mucha oferta similar para los mismos compradores. |

## Evidencia y criterio de aceptación

**Artefacto:** informe de una página sobre un segmento con tamaño estimado, competidores, canales y fuentes citadas.

Lista de verificación:

- La frontera del mercado está escrita con todos sus elementos.
- Hay dos estimaciones y un rango con supuestos.
- Los comparables tienen rasgos observables y fecha de consulta.
- Se distingue dato, supuesto e hipótesis.
- Las fuentes aparecen con lo que miden.
- Se declara el grado de confianza y la próxima comprobación.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Cifra sin fuente ni frontera, opinión como conclusión |
| Suficiente | Frontera clara, una estimación con supuestos y comparables |
| Sólido | Dos métodos, discrepancia explicada, rango, confianza y plan de comprobación |

## Límites

Este análisis es una aproximación para decidir con prudencia, no un estudio de mercado profesional. No sustituye la investigación con lectores ni la asesoría de quienes conozcan un territorio. Las estadísticas disponibles, su cobertura y su precio dependen de cada país y cambian; verifica la vigencia de cualquier fuente.

Las fronteras pueden discutirse, y distintas editoriales delimitan la misma categoría de formas legítimas. Si usas inteligencia artificial para buscar comparables, comprueba que cada libro exista y que los datos coincidan con el catálogo, porque los asistentes pueden inventar títulos y precios. Cuando describas públicos, evita estereotipos: el público de divulgación marina no es un tipo de persona. Y no copies reseñas ajenas en tu informe: parafrasea y cita.

### ¿Cuántos comparables son suficientes?

Entre cinco y diez bien analizados. Importa más que sean representativos que numerosos.

### ¿Cada cuánto debo rehacerlo?

Cuando cambie la decisión que apoya o algún supuesto importante. Un informe de hace dos años sobre un canal que desapareció ya no orienta, aunque su método siga sirviendo. Conserva la versión anterior para comparar.

### ¿El análisis de mercado me dice si el libro es bueno?

No. Dice si hay personas que podrían buscarlo y por qué vías. La calidad, el valor cultural y la razón de publicar son decisiones editoriales que el mercado informa, pero no resuelve. Un libro de poca demanda puede merecer publicarse si la casa asume el costo con los ojos abiertos; en ese caso el análisis sirve para dimensionar el riesgo y elegir la tirada.

### ¿Y si no encuentro ninguna cifra?

Trabaja desde abajo con datos propios y de personas que venden. Declara que no existe cifra externa y baja la confianza.

## Fuentes

- CERLALC, Metodología común para explorar y medir el comportamiento lector, 2011: marco para hacer comparables los datos de lectura entre países (oficial, consultada el 2026-12-26 en la ficha de la publicación).
- Cámara Chilena del Libro y organismos equivalentes de cada país, estadísticas del libro y registros de ISBN: contexto de oferta y producción (sugerida, no consultada en esta versión).
- Agencia Internacional del ISBN, Manual del usuario del ISBN: aclara que el ISBN identifica publicaciones por formato, no ventas (sugerida, no consultada en esta versión).
- EDItEUR, clasificación temática Thema: esquema internacional para categorizar libros en metadatos; verificar versión vigente (sugerida, no consultada en esta versión).
- John B. Thompson, Merchants of Culture: análisis de los canales y la competencia en la edición comercial angloamericana (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Se apoya en Fuentes de datos editoriales y en Indicadores de ventas y rotación, y dialoga con las clases de géneros y con Marketing del libro y comunidad. Alimentará Pronóstico de ventas y de tirada.

La siguiente clase, Estudios de lectura y hábitos, pregunta quién lee, cuánto, en qué formato y por qué, y cómo leer una encuesta sin convertirla en una verdad general. Es el complemento de este análisis: el mercado habla de compradores, los estudios hablan de lectores, y no siempre son las mismas personas.

---

<div align="center">

**[← Clase 42.02](../../42/02/README.md) · [📘 Bloque 42](../../../partes/42-datos-analitica-y-economia-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 42.04 →](../../42/04/README.md)**

[⏮ Bloque 41](../../../partes/41-historia-del-libro-y-de-la-edicion.md) · [Bloque 43 ⏭](../../../partes/43-critica-y-teoria-literaria.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
