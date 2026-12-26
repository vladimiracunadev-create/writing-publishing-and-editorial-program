<div align="center">

# 📗 Clase 31.13 — Metadatos y precios internacionales

**Bloque 31 · Localización, traducción e internacionalización · clase 13 de 20**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 31.12](../../31/12/README.md) · [📘 Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 31.14 →](../../31/14/README.md)**

[⏮ Bloque 30](../../../partes/30-bibliotecologia-catalogacion-y-preservacion.md) · [Bloque 32 ⏭](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md)

</div>

---

**Roles que más usan esta parte:** [Traductor/a literario](../../../roles/traductor-literario.md) · [Gerente de derechos y licencias](../../../roles/gerente-derechos-licencias.md) · [Asesor/a de propiedad intelectual](../../../roles/asesor-propiedad-intelectual.md)

## Antes de empezar

Traes de las clases anteriores del bloque de metadatos la idea de que un libro se encuentra y se vende por su ficha, y que un identificador mal asignado provoca problemas que duran años. Traes de Traducción y derechos: licencias y contratos que un derecho se concede para un idioma, un territorio, un plazo y unos formatos concretos. Y de Idiomas con alfabetos no latinos, que los nombres deben escribirse de forma coherente antes de llegar a cualquier catálogo. En esta clase unes todo: cada edición en otro idioma o país necesita su identificador, su ficha, su precio y sus límites de venta.

El caso conductor es el de Paula Rivas, personaje inventado. Paula dirige una editorial pequeña y ha publicado un libro de recetas en español para España. Vende los derechos de la edición en portugués para Brasil y decide vender ella misma la edición en español en México. Copia la ficha española, cambia la moneda a pesos con el tipo de cambio del día y sube los archivos. Tres problemas aparecen: la tienda muestra dos libros con el mismo identificador, el precio en México queda absurdo y la edición en portugués, que ella ya no puede vender, sigue apareciendo en su catálogo como propia.

Vas a producir un archivo `ediciones-por-territorio.csv` acompañado de `notas-precios.md`: una tabla de edición por territorio con ISBN (o un marcador ficticio), idioma, moneda, precio, derechos y fecha de salida, con la razón de cada decisión.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Distinguir obra, producto y oferta comercial, y asignar identificadores al nivel correcto.
2. Decidir cuándo una nueva edición necesita un ISBN propio y cuándo no.
3. Describir en metadatos el idioma, la relación con el original y las restricciones territoriales.
4. Razonar un precio por territorio sin reducirlo a una conversión de moneda.
5. Detectar conflictos entre derechos, fechas, precios y lo que muestran las tiendas.
6. Entregar una tabla de control que otra persona pueda auditar.

## Por qué importa

Una ficha incoherente no es solo una molestia. Si el identificador se repite, los sistemas de librerías y distribuidores pueden mezclar ventas, existencias y reseñas de productos distintos. Si no se declaran las restricciones territoriales, puedes ofrecer un libro donde otra editorial tiene la exclusiva y exponerte a un reclamo. Si el precio se fija sin mirar el mercado, el libro queda fuera de alcance o por debajo de lo que cubre sus costos.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| ISBN | Identifica un producto concreto | Ventas y catálogos separados |
| Metadatos de idioma | Declaran lengua y lengua de origen | Descubrimiento y honestidad |
| Derechos de venta | Delimitan países permitidos | Evitan vender donde no se puede |
| Precio por territorio | Moneda, impuesto y mercado | Viabilidad y cumplimiento |
| Fecha de salida | Coordina distribución | Evita que una edición canibalice otra |

## La idea, paso a paso

### Obra, producto y oferta

El primer paso es separar tres cosas que en el habla diaria llamamos «el libro». La **obra** es la creación intelectual: el recetario, con sus textos, sus fotografías y su estructura. La **edición o producto** es una manifestación concreta: el recetario en portugués, en tapa blanda, publicado por determinada editorial. La **oferta** es la puesta en venta de ese producto en un lugar, a un precio, en una moneda y a partir de una fecha.

![Tres niveles anidados: la obra como creación, la edición en un idioma y formato, y la oferta comercial con precio y territorio](../../../assets/diagramas/clases/31-13-1.svg)

La figura te sirve de diagnóstico. Cuando algo falla, pregunta en qué nivel está el problema. Si hay dos productos bajo un mismo identificador, el fallo está en el segundo nivel. Si el precio es incorrecto pero el libro está bien descrito, está en el tercero. Si una traducción no menciona el original, el problema está en la relación entre el primero y el segundo. El esquema simplifica: en algunos sistemas existen identificadores específicos para la obra, pero el que usa el comercio del libro a diario es el que identifica el producto.

### El ISBN no es un número del libro

La agencia internacional del ISBN es clara en su orientación: cada versión en un idioma distinto necesita su propio ISBN, y también cada formato; tapa dura, tapa blanda, PDF y HTML son productos diferentes. En cambio, una reimpresión sin cambios de texto ni de encuadernación, del mismo editor, conserva el número, y un cambio de precio no obliga a asignar otro.

De ahí salen reglas prácticas. La edición portuguesa del recetario, publicada por la editorial brasileña, lleva un ISBN que ella solicita ante la agencia del país donde tiene su sede, no ante la del idioma del libro. La edición en español que tú vendes en México puede ser el mismo producto que la de España, si es el mismo formato, texto y editor, y entonces conserva el ISBN aunque el precio cambie; o puede ser un producto distinto, por ejemplo una tirada local con cubierta y contenido adaptados, y entonces no. La pregunta correcta no es «¿es el mismo libro?» sino «¿es el mismo producto para quien lo pide, lo almacena y lo factura?».

Un contraejemplo frecuente: reutilizar el ISBN de la edición española en la traducción porque «es la misma obra». Es un error: cambia el idioma, cambia el producto. Otro: asignar un ISBN nuevo en cada reimpresión por costumbre, lo que fragmenta ventas y reseñas del mismo libro. Las condiciones de coste y gestión del ISBN varían por país; verifica vigencia con tu agencia.

### Relacionar las ediciones

Un catálogo útil no solo tiene fichas sueltas: declara que están relacionadas. La edición portuguesa debe indicar que es traducción de una obra publicada en español, con el nombre del traductor, el título original y la relación con los demás formatos. Esa información ayuda a la librera a ofrecer la edición correcta, a las bibliotecas a reunir versiones y a ti a auditar qué licenciaste.

El estándar ONIX para libros, de EDItEUR, es el formato con que muchas empresas intercambian estas fichas. La versión vigente en el momento de esta consulta es la 3.1.3, con listas de códigos en su edición 75, y se siguen distribuyendo versiones anteriores como la 3.0. ONIX tiene campos para la lengua del texto y la lengua desde la que se tradujo, para colaboradores con su función, para los derechos de venta y para la oferta con sus precios. No necesitas escribir ONIX a mano; necesitas saber qué información pedirá el sistema y entregarla sin ambigüedad.

La regla de oro es una **fuente única**: una tabla o base de datos de la que salen todas las fichas. Si cada tienda se alimenta a mano, las diferencias aparecerán, y corregirlas obligará a perseguir cada copia.

### Qué datos mínimos lleva cada ficha

Antes de enviar nada conviene tener, para cada producto, un conjunto de datos que no se improvisa en el último momento. El identificador; el título y subtítulo en el idioma de esa edición; el título original cuando es una traducción; las personas que colaboran con su función exacta, es decir, autoría, traducción, ilustración, prólogo o adaptación; la editorial y el sello; el formato y sus medidas o su tipo de archivo; el número de páginas o la duración; el idioma y la lengua de origen; la descripción corta y la larga; las categorías temáticas y las palabras clave; el público al que se dirige; la cubierta; la fecha de publicación; los derechos de venta y, para cada mercado, el precio y la disponibilidad.

Cada campo tiene una fuente y una persona que responde por él. El título sale de la cubierta aprobada, no del correo en que se discutió. El nombre de quien traduce sale de su contrato, porque de ahí depende el crédito. La descripción en el idioma de llegada la redacta o revisa alguien que la lea con naturalidad. Cuando un dato no está, se marca como pendiente, no se rellena con una aproximación: un número de páginas inventado o una fecha provisional olvidada acaban publicados en catálogos que no controlas.

Piensa en el orden en que las fichas circulan. Se anuncian antes de que el libro exista, se corrigen al recibir las pruebas finales y se completan cuando salen las primeras reseñas. Si no registras qué versión enviaste a quién y cuándo, no podrás saber por qué una librería muestra un título provisional. Una columna de versión y fecha de envío en tu tabla basta.

### El audio, el libro digital y la impresión bajo demanda

Los formatos no físicos añaden preguntas propias. Un audiolibro traducido es un producto distinto, con su propio identificador si se vende por los canales que lo exigen, con un narrador que también es colaborador y con derechos de audio que el contrato debe mencionar expresamente. Que hayas licenciado la traducción impresa no significa que hayas licenciado su grabación.

Con la **impresión bajo demanda**, los ejemplares se fabrican en el país donde se piden o cerca de él. Cambia el costo unitario, cambian los tiempos de entrega y puede cambiar el precio viable, pero no cambia la necesidad de derechos en ese territorio. Comprueba además qué encuadernación y qué papel ofrece cada servicio: si el producto resultante difiere de tu edición en formato o contenido, evalúa si es un producto distinto a efectos de identificación. Las condiciones de estos servicios cambian; verifica vigencia antes de comprometer precios.

En el libro digital, los sistemas de protección y los formatos admitidos pueden variar entre tiendas. No prometas en la ficha características que un canal no conserve, como ciertas fuentes incrustadas o una disposición fija.

### Precios redondos y costumbres de cada lugar

El número final también se lee como un mensaje. En algunos mercados los precios suelen terminar en cifras concretas, en otros se redondean a enteros, y en monedas con valores unitarios pequeños las cifras tienen muchos ceros. Un precio de 347,82 en una moneda donde los libros se anuncian redondeados sugiere que alguien convirtió sin mirar.

No hace falta adivinar la costumbre: observa la estantería. Toma veinte precios de libros similares en una tienda local, anota cómo terminan y ajusta tu cifra a ese patrón sin perder de vista el neto. Haz el ajuste después del cálculo, no antes, porque redondear hacia abajo puede comerse el margen que habías reservado.

Cuando la moneda es inestable, decide de antemano una regla de revisión: por ejemplo, revisar precios cada cierto periodo o cuando el cambio se mueva más de un porcentaje que tú fijes. Sin regla, se reacciona tarde o a cada sobresalto. El porcentaje y el periodo son decisiones tuyas, no datos del mercado; documéntalos.

### Idioma, lengua de partida y variantes

Declara el idioma con precisión. «Portugués» no dice si es de Brasil o de Portugal, y en el lector eso importa. Las etiquetas de idioma de la serie BCP 47 permiten expresar región; los sistemas de catalogación usan además códigos propios. Lo esencial es que quien busque una edición brasileña no reciba por error la europea.

La descripción de la ficha y las palabras clave también deben localizarse. No traduzcas la sinopsis de forma literal: las personas buscan de maneras distintas según el país, y un término corriente en México puede ser raro en España. Pide a la editorial local, o a una persona del mercado, que la revise. La clasificación temática, por ejemplo con el esquema Thema de EDItEUR, da un lenguaje común entre países, pero se aplica con criterio y no sustituye las palabras con que la gente busca.

### Derechos territoriales en los metadatos

Los metadatos declaran dónde puede venderse un producto. Hay varias formas: ventas exclusivas en una lista de países, ventas no exclusivas en otros, y prohibición en los demás. La clave es que la declaración coincida con el contrato. Si licenciaste la edición en portugués a una editorial brasileña con exclusiva en Brasil, tu catálogo no debe ofrecerla, y si conservas derechos para la edición española en Brasil, debes saber si puedes venderla allí.

Ojo con los mercados abiertos: en algunos acuerdos, ciertos países quedan disponibles sin exclusividad para varias ediciones. No presumas esa situación: lo dice el contrato. Esto depende del acuerdo y de la ley aplicable; no es asesoría legal. Cuando haya duda, no se vende hasta aclararla.

### El precio no es una conversión

Convertir el precio de tu país a otra moneda es el atajo más tentador y el que más falla. El **tipo de cambio** dice cuánto vale una moneda en otra, no cuánto puede pagar un lector ni cuánto cuesta un libro comparable en esa ciudad. Tampoco contempla el impuesto, el transporte, el descuento que pide la librería ni la forma en que el público redondea cifras.

![Comparación en tres columnas entre precio derivado por conversión, precio fijado por mercado y precio fijado por ley o contrato](../../../assets/diagramas/clases/31-13-3.svg)

Las tres columnas describen caminos distintos y a menudo combinados. La conversión puede servir como primera referencia; nunca como decisión final. El precio por mercado exige observar libros comparables en la tienda local, con su formato, páginas y público, y calcular si cubre tus costos. El precio regulado o pactado exige comprobar normas y contrato: en algunos países existe legislación de precio fijo que impone que el editor fije un precio de venta y limita los descuentos, con reglas propias para importaciones; comprueba la norma vigente en cada caso antes de publicar.

### Impuestos y precio que ve el lector

En unos mercados el precio anunciado incluye impuestos, en otros se añaden al pagar. El tipo aplicable a libros impresos y digitales puede diferir, y el régimen de venta a distancia o por plataforma cambia quién recauda. No necesitas convertirte en fiscalista, pero tu tabla debe decir, para cada fila, si el precio incluye impuesto, cuál es y quién lo confirmó. Para lo demás, asesoría fiscal.

### Un cálculo ficticio

Veamos la lógica con números inventados, que solo ilustran el método. Supón que una edición impresa en un país X tiene costo unitario de producción y logística de 4 unidades monetarias, y que quieres cubrir además parte de la traducción. La librería pide un descuento del 45 %, el precio incluye un impuesto del 10 % y la distribuidora retiene un 8 % del precio neto de impuesto.

Si anuncias 22 unidades con impuesto, el precio sin impuesto es 20. La librería retiene 9, quedando 11. La distribuidora retiene 1,60 (el 8 % de 20), y quedan 9,40. Restas el costo de 4 y tienes 5,40 por ejemplar para regalías, traducción, gastos generales y beneficio. Si la traducción y la adaptación costaron 2.700, necesitas 500 ejemplares solo para recuperarlas, y aún no pagaste las regalías. El cálculo muestra algo que la conversión oculta: el número que parece alto puede no sostener la edición.

Cambia una variable y observa. Con precio 17 con impuesto, el neto es 15,45; la librería retiene 6,95, la distribuidora 1,24 y quedan 7,26; menos 4, quedan 3,26. Ahora se necesitan unas 829 unidades para recuperar la traducción. No concluyas que 22 es mejor: quizá a 22 no se vendan 500. El cálculo delimita; el mercado decide.

### Cuando las ediciones se cruzan

Un mismo territorio puede recibir dos ediciones que compiten: tu edición original importada y la traducción local, o dos ediciones en el mismo idioma de distintos editores. Antes de ofrecer, averigua qué dice cada contrato sobre importaciones y sobre ventas en línea, que cruzan fronteras con facilidad. Una tienda que envía a todo el mundo desde un país puede poner tu edición al alcance de un territorio donde otra editorial tiene exclusiva.

No resuelvas ese conflicto por intuición. Reúne las cláusulas, anota las tiendas implicadas, escribe a la otra parte y acuerda. Mientras tanto, restringe la disponibilidad donde puedas. La decisión de qué hacer con un canal que no permite restringir es comercial y jurídica: puede implicar dejar de usarlo para ese título.

### Fechas y coordinación

Las fechas de salida importan cuando las ediciones compiten entre sí. Una edición importada más barata que llega antes puede vaciar la demanda de la local; una publicación simultánea exige que la traducción, la producción y los metadatos estén listos en todos los sitios. Fija en la tabla la fecha de disponibilidad, la fecha de anuncio de los metadatos y, si hay embargo, quién lo controla.

Las tiendas y distribuidoras suelen requerir los datos con antelación. No asumas plazos: pregunta a cada canal y anótalos; verifica vigencia.

### Disponibilidad digital

En libro digital el territorio se gestiona con ajustes de la plataforma. Las plataformas pueden pedir que declares los países donde posees derechos; marcar «todo el mundo» por comodidad, teniendo una licencia limitada, es un incumplimiento. Las políticas comerciales de cada plataforma cambian y deben consultarse en la fecha de publicación.

![Secuencia de cinco pasos: comprobar derechos, asignar identificadores, fijar precio por territorio, generar metadatos y verificar en las tiendas](../../../assets/diagramas/clases/31-13-2.svg)

El flujo enseña un orden: los derechos van antes que el precio, y la verificación en las tiendas va al final. Invertirlo lleva a fijar precios para países donde no puedes vender. La verificación publicada no es un lujo: lo que envías y lo que muestran pueden diferir por cargas parciales, cachés o conversiones automáticas de la tienda.

### Regalías, moneda de pago y quién asume el cambio

El precio que fijas tiene una sombra: la forma en que se calculan los pagos derivados de cada venta. Una regalía puede calcularse sobre el precio de venta al público o sobre el ingreso neto que recibe el editor, y la diferencia entre ambas bases es grande. Con los números del ejemplo anterior, un porcentaje sobre 20 unidades de precio sin impuesto no equivale al mismo porcentaje sobre las 9,40 que efectivamente entran. Antes de cerrar el precio, lee en el contrato cuál es la base.

Cuando las ventas se cobran en una moneda y las regalías se pagan en otra, alguien asume la variación del cambio. El contrato suele indicar qué fecha y qué fuente se usan para convertir, o dejarlo sin resolver. Si no lo dice, escríbelo como duda para asesoría. Y no confundas las dos cosas: el tipo de cambio que sirve para liquidar un pago no es el método para fijar el precio al lector.

En una licencia de traducción, la editorial extranjera fija su precio y liquida según las condiciones pactadas. Lo que te toca es pedir informes de ventas con la periodicidad acordada, comprobar que las unidades y los precios declarados son coherentes y archivarlos junto a la fila de la licencia. Si el informe muestra un precio distinto del que conocías, pregunta antes de suponer un error: puede haber descuentos, saldos o ediciones especiales previstos en el contrato.

### Saldos, devoluciones y fin de vida

Las ediciones terminan. En el libro impreso, las devoluciones de las librerías pueden reducir el ingreso meses después de la venta registrada, y conviene dejar una reserva en los cálculos cuando el canal las admite. Cuando quedan existencias, el contrato y la ley aplicable determinan si pueden saldarse, a qué precio y en qué países. Un saldo que cruza una frontera puede competir con una edición licenciada, así que la restricción territorial sigue valiendo para los restos.

Al retirar un producto, no borres su ficha como si nunca hubiera existido. Actualiza la disponibilidad para indicar que ya no se vende, conserva el identificador sin reutilizarlo y anota la fecha y el motivo. Bibliotecas, lectores y revendedores seguirán buscando ese número, y debe seguir apuntando al producto que identificó.

### Qué revisar en una ficha publicada

Abre la página de cada producto como si fueras un lector del país. Comprueba título y subtítulo, nombres de autoría y traducción, idioma, formato, número de páginas, fecha, precio con moneda, descripción, cubierta y disponibilidad. Busca también por el título original: a menudo aparecen mezcladas versiones de otros editores. Registra la fecha de la comprobación.

### Cambios después de publicar

Un precio cambia, un derecho vence, una portada se sustituye. Cada cambio necesita propagarse desde la fuente única y verificarse. Cuando una licencia termina, decide qué ocurre con las existencias, según el contrato, y actualiza la disponibilidad para no ofrecer un producto que ya no puedes vender.

## Ejemplo guiado

### Caso 1: la tabla de Paula

Paula reconstruye su catálogo ficticio. Primera fila: edición española en tapa blanda, idioma español, mercado España, ISBN propio (ficticio «978-X-ES»), precio con impuesto incluido, derechos propios. Segunda fila: la misma edición distribuida en México, con el mismo ISBN porque es el mismo producto, precio en pesos decidido tras mirar tres comparables y calculado sobre costo de importación. Tercera fila: edición en portugués, publicada por la editorial brasileña, con su ISBN propio, que Paula no vende; su tabla la registra como licencia, con plazo y territorio, no como producto propio.

Antes: tres fichas copiadas, una duplicación y una oferta sin derecho. Después: dos productos propios con sus ofertas, una licencia registrada y la edición portuguesa fuera de su catálogo de ventas.

### Caso 2: el precio de México

Paula había convertido el precio español con el tipo de cambio. El resultado superaba a libros comparables en México. Procedimiento: reúne tres recetarios de formato y público parecidos, anota precio y fecha de consulta; calcula costo de importación; prueba dos precios con el método anterior; decide el que cubre costos con una venta que la distribuidora considera posible. Escribe en `notas-precios.md` que la venta estimada es una suposición y la revisará a los seis meses. No inventa una cifra de mercado.

### Caso 3: la restricción que faltaba

La plataforma digital tenía marcada la disponibilidad mundial. La licencia de fotografías incluidas en el recetario, sin embargo, solo cubría España y México. Paula restringe los países en la plataforma, anota la razón y pregunta por una ampliación. Los derechos de imágenes y textos ajenos también limitan el territorio, no solo los de la traducción.

### Caso 4: la ficha que no estaba localizada

Paula revisa la ficha mexicana de su recetario y descubre que la sinopsis habla de «patatas» y «zumo», y que las palabras clave son las de España. Procedimiento: pide a una lectora mexicana ficticia que marque los términos que no usaría; sustituye en la ficha, no en el libro, porque el texto de la edición es el mismo producto; anota en la tabla que la descripción y las palabras clave tienen variante por mercado. Antes: un solo texto comercial para todos. Después: un campo de descripción por mercado y el mismo identificador. El caso enseña que la ficha y el interior pueden localizarse por separado, y que hacerlo en la ficha no resuelve lo que dentro del libro siga sin adaptarse, algo que conviene advertir al lector si afecta el uso de las recetas.

### Caso 5: un precio que cambia a mitad de camino

El costo del papel sube y Paula decide pasar de 24 a 26 unidades en un mercado. Orden de trabajo: comprueba si el mercado o el contrato limitan el cambio; actualiza la fuente única con la fecha desde la que rige; envía el cambio a cada canal; verifica una semana después en cada tienda y registra lo visto. No solicita un ISBN nuevo, porque el producto no ha cambiado. Si alguna tienda sigue mostrando el precio antiguo, abre una incidencia con captura y fecha.

### Cómo saber que tu tabla funciona

Haz una prueba sencilla antes de darla por terminada. Entrégasela a alguien que no haya participado y pídele tres cosas: que diga si el libro puede venderse en un país que tú elijas, que indique el precio y la fecha de la edición en ese país y que señale qué datos siguen sin confirmar. Si responde sin preguntarte nada, la tabla sostiene decisiones. Si necesita que le expliques una columna, cámbiale el nombre o añade una nota. Si encuentra dos respuestas posibles para la primera pregunta, has descubierto un conflicto de derechos o de datos que conviene resolver hoy, cuando todavía no hay ejemplares ni fichas publicadas que corregir. Repite la prueba después de cada licencia nueva, porque es entonces cuando las filas antiguas suelen quedar desfasadas sin que nadie lo note.

### Caso 6: la base de la regalía

En un contrato ficticio, la regalía es del 8 % «sobre las ventas». Paula no sabe si es sobre el precio al público o sobre el ingreso neto. Calcula ambas con sus cifras: 8 % de 20 es 1,60 por ejemplar; 8 % de 9,40 es 0,75. La diferencia cambia el punto de equilibrio. No elige la interpretación que le conviene: escribe la duda, pide que se precise en una adenda y, hasta entonces, presupuesta con la cifra más alta para no quedarse corta. La nota en `notas-precios.md` indica que se trata de una cláusula ambigua pendiente de asesoría.

## Práctica

**Taller: tabla de ediciones por territorio.** Materiales: una hoja de cálculo, un título real o ficticio con tres ediciones (al menos una en otro idioma y una digital), un contrato ficticio de derechos y tres comparables de precio por mercado. Tiempo estimado: dos horas y media.

1. (15 min) Define la obra y lista sus productos previstos.
2. (20 min) Para cada producto decide si necesita ISBN propio y por qué. Usa marcadores ficticios si no vas a solicitar ninguno.
3. (30 min) Escribe las restricciones territoriales según el contrato ficticio.
4. (30 min) Reúne comparables con precio, moneda, formato, fecha de consulta y fuente.
5. (30 min) Calcula el neto por ejemplar de dos precios posibles con los descuentos e impuestos que declares como supuestos.
6. (15 min) Añade fechas y una columna de comprobación publicada.
7. (10 min) Haz que otra persona, o tú en otro día, audite: ¿hay algún país ofrecido sin derecho?

Entregables: `ediciones-por-territorio.csv` con columnas producto, idioma, formato, ISBN, territorio, moneda, precio, impuesto incluido, derechos, fecha y verificado; y `notas-precios.md` con supuestos.

## Ejercicios

### 1. ¿ISBN nuevo?

Clasifica: reimpresión sin cambios; misma obra en PDF; cambio de precio; traducción al francés; tapa dura añadida. **Criterio:** respuesta con razón. *Solución:* conserva; nuevo; conserva; nuevo; nuevo.

### 2. Ficha de traducción

Escribe los campos que debe declarar la ficha de una edición traducida. **Criterio:** incluyes idioma, lengua de origen, título original, persona que traduce y relación con el producto. *Pista:* revisa qué necesita una bibliotecaria para reunir versiones.

### 3. Conflicto territorial

Tienes derecho exclusivo para España y Argentina, y la plataforma marca «mundial». Explica el riesgo y la corrección. **Criterio:** mencionas contrato, ajuste de países y verificación posterior.

### 4. El atajo de la conversión

Explica por qué un precio convertido puede fallar aun cuando el tipo de cambio sea correcto. **Criterio:** mencionas al menos tres factores distintos. *Solución posible:* poder de compra y comparables, impuesto, descuentos, costos de importación y redondeos.

### 5. Punto de equilibrio ficticio

Con costo de traducción de 1.800 y un neto por ejemplar de 4,50 después de todos los descuentos y el costo unitario, ¿cuántos ejemplares hacen falta para recuperarlo? **Criterio:** operación y lectura correctas. *Solución:* 400 ejemplares; no incluye regalías si no estaban descontadas, y esa limitación debe decirse.

### 6. Auditoría

Revisa una tabla en la que dos filas comparten ISBN con idiomas distintos. **Criterio:** describes el daño posible y la corrección en la fuente única y en las tiendas.

### 7. Sinopsis por mercado

Redacta una descripción corta del mismo libro para dos países con el mismo idioma. **Criterio:** cambian los términos que el público usaría y no cambia la promesa del libro ni se inventan méritos. *Pista:* consulta cómo describen libros parecidos las tiendas de cada país y anota la fecha.

### 8. Audio y territorio

Tu contrato de traducción cubre libro impreso y digital. Una plataforma te propone el audiolibro. **Criterio:** explicas qué revisarías antes de aceptar. *Solución:* alcance de los formatos licenciados, territorios, derechos del narrador, permisos sobre materiales citados y, si faltan, una ampliación escrita; hasta entonces no se graba para vender.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Mismo ISBN en dos idiomas | Confundir obra con producto | Asignar uno por edición e idioma |
| Precio absurdo en otro país | Conversión automática | Mirar comparables y calcular neto |
| Libro ofrecido sin derecho | Disponibilidad mundial por defecto | Declarar países según contrato y verificar |
| Fichas que no coinciden | Varias fuentes editadas a mano | Una fuente única y propagación |
| Traducción sin original declarado | Metadatos incompletos | Completar lengua de origen, título y colaboradores |
| Fecha que canibaliza ventas | Sin calendario conjunto | Coordinar disponibilidades |

El error más costoso suele ser el de derechos, porque puede activar reclamaciones y obliga a retirar productos. El más persistente es el de identificadores, porque los catálogos de terceros replican el dato y corregirlo lleva tiempo.

## Autoevaluación

1. ¿Qué identifica un ISBN?

<details><summary>Respuesta</summary>

Un producto concreto: una edición en un idioma, formato y editor, no la obra en abstracto.

</details>

2. ¿Un cambio de precio obliga a un nuevo ISBN?

<details><summary>Respuesta</summary>

No. Según la orientación de la agencia internacional, el precio no altera el identificador.

</details>

3. ¿Quién solicita el ISBN de una edición brasileña publicada por una editorial brasileña?

<details><summary>Respuesta</summary>

La editorial, ante la agencia del país donde tiene sede, con independencia del idioma del libro.

</details>

4. ¿Qué hace que una declaración territorial sea correcta?

<details><summary>Respuesta</summary>

Que coincida con el contrato de derechos de todo el contenido, incluidos los materiales de terceros, y que se refleje en cada canal.

</details>

5. ¿Por qué no basta con la conversión de moneda?

<details><summary>Respuesta</summary>

Ignora impuestos, comparables, poder de compra, descuentos, costos locales y posibles normas de precio.

</details>

6. ¿Qué es la fuente única y para qué sirve?

<details><summary>Respuesta</summary>

El registro maestro del que salen todas las fichas; evita divergencias y facilita corregir en un solo lugar.

</details>

7. ¿Por qué verificar lo publicado?

<details><summary>Respuesta</summary>

Porque las tiendas pueden transformar o conservar datos antiguos; lo enviado no garantiza lo mostrado.

</details>

8. ¿Qué harías si no estás segura de si puedes vender en un país?

<details><summary>Respuesta</summary>

No ofrecerlo hasta aclararlo con el contrato o con asesoría, y dejarlo anotado.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Obra | Work | La creación intelectual, independiente de su forma |
| Producto o edición | Product, edition | Manifestación concreta que se vende |
| Oferta | Offer | Producto en venta con precio, territorio y fecha |
| ISBN | ISBN | Identificador de un producto editorial |
| ONIX | ONIX | Estándar de EDItEUR para intercambiar metadatos |
| Derechos de venta | Sales rights | Países donde se puede vender un producto |
| Mercado abierto | Open market | Territorio sin exclusividad, según contrato |
| Precio fijo | Fixed book price | Régimen legal que regula el precio de venta |
| Tipo de cambio | Exchange rate | Equivalencia entre monedas |
| Fuente única | Single source | Registro maestro de metadatos |
| Comparables | Comparable titles | Libros semejantes usados como referencia |

## Evidencia y criterio de aceptación

**Artefacto:** `ediciones-por-territorio.csv` y `notas-precios.md`.

Lista de verificación:

- Cada producto tiene identificador y justificación.
- Cada fila declara idioma, territorio, moneda, precio, impuesto y derechos.
- Los supuestos de precio y los comparables tienen fecha y fuente.
- Ninguna oferta excede los derechos declarados.
- Las fechas son coherentes entre ediciones.
- Hay una columna de verificación publicada.

Rúbrica breve:

- **Insuficiente:** conversión automática, identificadores repetidos o derechos ignorados.
- **Suficiente:** tabla completa y coherente, con razones básicas.
- **Sólido:** además, muestra el cálculo por ejemplar, separa supuestos de hechos y deja un procedimiento de actualización.

## Límites

No es asesoría legal ni fiscal. El régimen de precio, impuestos y derechos varía por país y por contrato. Las reglas de ISBN y los estándares de metadatos tienen versiones; las condiciones de plataformas y tiendas cambian y deben verificarse en la fecha de uso. Los números de los cálculos son inventados y no representan ningún mercado.

La IA puede redactar descripciones localizadas, pero no conoce tu contrato ni el mercado con fiabilidad; revisa cada dato y declara su uso. En accesibilidad, incluye en los metadatos la información sobre características accesibles de tus productos digitales cuando exista, sin afirmar las que no hayas comprobado.

### ¿Qué hago con las fichas que alimentan otros sin mi control?

Corrige en tu fuente y en los canales que sí controlas, envía la corrección a distribuidoras y agregadores, y revisa pasado un tiempo. No esperes que se propague sola ni des por hecha una fecha: pregunta a cada uno.

### ¿El nombre de quien traduce debe estar en la ficha?

Sí, como colaborador con su función. Además de ser una práctica de reconocimiento, ayuda a las bibliotecas y lectores a distinguir traducciones. El crédito en cubierta depende del contrato y de la ley aplicable.

### ¿Quién debe mantener la tabla?

Una sola persona responsable, aunque muchas la consulten. Si varias editan sin regla, aparecen versiones paralelas y nadie sabe cuál es la buena. La persona responsable recibe los cambios, los aplica, anota fecha y motivo y avisa a quienes publican las fichas. En una editorial diminuta esa persona puede ser la editora; lo importante es que el papel tenga nombre y suplente.

### ¿Puedo vender en otro país el mismo producto?

Sí, si tienes derechos allí y es el mismo producto; el precio puede variar sin cambiar el identificador.

### ¿Qué pasa si la editorial extranjera cambia la portada?

Es su producto y su decisión dentro del contrato. Tu registro debe seguir la relación, no las fichas.

## Fuentes

- Agencia Internacional del ISBN, orientación sobre asignación de ISBN. https://www.isbn-international.org/node/88 Qué respalda: ISBN por idioma y formato, reimpresiones y cambios de precio. (oficial, consultada el 2026-12-26)
- EDItEUR, descargas de ONIX para libros 3.0 y 3.1. https://www.editeur.org/93/Release-3.0-and-3.1-Downloads/ Qué respalda: versión vigente y listas de códigos. (oficial, consultada el 2026-12-26)
- RFC Editor, BCP 47. https://www.rfc-editor.org/info/bcp47 Qué respalda: etiquetas de idioma. (oficial, consultada el 2026-12-26)
- EDItEUR, esquema de clasificación temática Thema. Qué respalda: categorías temáticas internacionales. (sugerida, no consultada en esta versión)
- Legislación de precio del libro y de impuestos del país correspondiente. Qué respalda: condiciones locales de precio. (sugerida, no consultada en esta versión)

## Conexiones y siguiente paso

Esta clase conecta ISBN: estructura, asignación y errores con ONIX para libros, y prolonga Traducción y derechos: licencias y contratos, porque el contrato determina los territorios de la tabla. La Cadena de suministro, distribución y ventas desarrollará cómo llegan esas ofertas a las librerías. La siguiente clase, Subtitulado y adaptación cultural, vuelve al contenido: qué se comprime, qué se cambia y qué se conserva cuando un texto debe caber en segundos de pantalla y ser entendido por otro público.

---

<div align="center">

**[← Clase 31.12](../../31/12/README.md) · [📘 Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 31.14 →](../../31/14/README.md)**

[⏮ Bloque 30](../../../partes/30-bibliotecologia-catalogacion-y-preservacion.md) · [Bloque 32 ⏭](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
