<div align="center">

# 📗 Clase 24.13 — Apple Books, Kobo y Google Play Books

**Bloque 24 · Autopublicación y plataformas online · clase 13 de 25**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 24.12](../../24/12/README.md) · [📘 Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.14 →](../../24/14/README.md)**

[⏮ Bloque 23](../../../partes/23-premios-literarios-certamenes-internacionales-y-oportunidade.md) · [Bloque 25 ⏭](../../../partes/25-software-y-produccion-editorial.md)

</div>

---

**Roles que más usan esta parte:** [Autor/a independiente (autopublicado)](../../../roles/autor-independiente.md) · [Publisher y fundador/a de microeditorial](../../../roles/publisher-microeditor.md)

## Antes de empezar

Vienes de estudiar Draft2Digital, donde viste qué hace un distribuidor que recibe un archivo y lo reparte entre varias tiendas. También traes de clases previas la diferencia entre EPUB y PDF, la función del ISBN, la ficha de metadatos y el cálculo de la regalía por ejemplar. Esta clase mira el otro lado de la decisión: qué pasa cuando tú mismo abres la puerta de cada tienda.

Las tres tiendas que estudiaremos son Apple Books, Kobo y Google Play Books. Cada una ofrece una vía para que autores y editores publiquen: Apple a través de su programa para autores y editores (con un portal de publicación y un sistema de gestión de contenidos), Kobo mediante Kobo Writing Life y Google mediante el Centro de partners de Google Play Libros. Los nombres de estos servicios, sus requisitos y sus condiciones pueden cambiar: verifica su vigencia en la fuente oficial antes de actuar.

El caso que nos acompañará es inventado. Tomás Reyes ha publicado por su cuenta una guía práctica de huertos en balcón, en español, con fotografías y varias tablas de calendario de siembra. Ya vende la versión digital en una sola tienda. Una lectora de Canadá le pregunta si está en Kobo, un colega le dice que su público «usa iPhone» y él mismo sospecha que las búsquedas en Google podrían llevar gente a su libro. Tiene, además, un trabajo de jornada completa.

Vas a producir un archivo llamado `tres-tiendas.md` con una tabla de requisitos y cobertura de las tres tiendas, una decisión por tienda (directo, agregador o no vender por ahora) y la fecha en que consultaste cada dato. No necesitas abrir ninguna cuenta para completarlo.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Describir qué es cada una de las tres tiendas, dónde lee su público y qué formato admite, citando la fuente oficial consultada.
2. Distinguir los requisitos de cuenta, de archivo, de metadatos y de cobro, y detectar cuál de ellos puede impedirte publicar.
3. Comparar publicación directa y agregador en términos de margen, control, tiempo y riesgo.
4. Calcular con supuestos explícitos cuántas ventas hacen que la publicación directa compense el trabajo que cuesta.
5. Preparar un archivo EPUB y una ficha que funcionen en las tres tiendas sin crear versiones incoherentes.
6. Planificar la migración de una tienda desde un agregador a una cuenta propia, o al revés, sin duplicar fichas.
7. Registrar cada condición comercial con fecha de consulta y programar su revisión.

## Por qué importa

Publicar en una tienda más parece gratis: subes el mismo archivo, rellenas los mismos campos y esperas. El coste aparece después. Cada cuenta tiene su propio panel, su calendario de pagos, su formato de informes y sus avisos. Cuando cambias el precio o corriges una errata, lo haces tantas veces como cuentas tengas. Y si el mismo libro llega a una tienda por dos caminos, puedes acabar con dos fichas, dos precios y reseñas repartidas.

El error contrario también cuesta. Quien publica solo en una tienda porque «es la grande» deja fuera a lectores que compran en otra por costumbre, por el aparato que tienen o por el país en que viven. La respuesta útil no es «todas» ni «una», sino una decisión por tienda, con razones que puedas revisar.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Programa de cada tienda | Cuenta propia, contrato aceptado y datos fiscales | Sin ello no hay venta ni cobro |
| Requisitos de archivo | La tienda valida estructura, portada y contenido | Un rechazo retrasa el lanzamiento |
| Metadatos | La ficha alimenta búsqueda y categorías | Decide quién encuentra el libro |
| Precio por moneda | Cada tienda convierte o permite fijar precios | Afecta margen y coherencia entre canales |
| Informes y pagos | Cada panel liquida con su calendario | Determina el trabajo administrativo real |
| Directo o agregador | Se cambia margen por tiempo y simplicidad | Es la decisión central de la clase |

## La idea, paso a paso

### Una tienda es más que un escaparate

Antes de comparar, conviene saber qué se compara. Una **tienda de libros digitales** es un servicio que muestra fichas, cobra al lector, entrega el archivo en una aplicación o aparato y liquida después una parte del dinero a quien publicó. Son cuatro trabajos distintos y cada tienda los resuelve a su manera.

El primero es la **visibilidad**: cómo ordena resultados, qué categorías ofrece, si permite participar en promociones. El segundo es la **venta**: monedas, impuestos que se aplican al comprador, devoluciones. El tercero es la **lectura**: en qué aplicación se abre el libro y qué hace esa aplicación con tu diseño. El cuarto es la **liquidación**: cuándo se paga, con qué mínimo, por qué medio y con qué retenciones.

De aquí se sigue algo importante para Tomás. La pregunta «¿conviene publicar en Kobo?» no tiene respuesta única. Puede convenir por lectura (sus lectores canadienses usan aparatos Kobo) y no convenir por liquidación (si el medio de pago disponible en su país le resulta caro). Hay que mirar los cuatro trabajos.

### Apple Books

Apple Books es la tienda y aplicación de lectura integrada en los aparatos de Apple. Su atractivo para quien publica es que la aplicación viene instalada en teléfonos, tabletas y ordenadores de la marca, de modo que el lector compra sin crear una cuenta nueva ni instalar nada.

Para publicar directamente se usa el programa de Apple para autores y editores. Necesitas una cuenta de Apple, aceptar el contrato correspondiente, entregar datos bancarios y fiscales y subir el libro con su ficha. El formato de trabajo habitual es **EPUB**. Apple ofrece además Pages, su procesador de textos, que puede exportar a EPUB; esa exportación ahorra trabajo en libros sencillos, pero conviene validarla y revisarla como cualquier otra conversión.

Sobre el equipo necesario: durante años, algunas funciones de publicación exigieron un ordenador Mac, y después aparecieron vías desde el navegador. No des nada por hecho. Antes de planificar, comprueba en la documentación vigente desde qué sistemas puedes crear la cuenta, subir el archivo y gestionar la ficha. Si la respuesta fuera «solo desde un equipo que no tienes», ese solo dato podría inclinar la decisión hacia un agregador.

**Consecuencia práctica.** La revisión de la tienda puede rechazar contenido que mencione a competidores, que incluya enlaces de compra a otras tiendas o que tenga defectos de formato. Si tu libro termina con «cómpralo también en tal sitio», prepara una versión del final sin ese enlace. No es una manía: cada tienda quiere que el lector se quede en la suya, y las directrices de publicación suelen decirlo.

**Límite.** La presencia de la aplicación en muchos aparatos no significa que sus usuarios compren libros en ella. Tener el canal disponible y tener demanda son cosas distintas.

### Kobo

Kobo es una tienda de libros digitales y audiolibros con sus propios lectores de tinta electrónica y aplicaciones móviles. Pertenece al grupo japonés Rakuten. Tiene presencia destacada en algunos mercados, entre ellos Canadá, y acuerdos con librerías y minoristas de varios países; la lista concreta de socios cambia, así que no la memorices: consúltala.

La vía directa es **Kobo Writing Life**. Admite que subas un EPUB ya preparado y también convierte algunos formatos de documento a EPUB. Como en cualquier conversión automática, el resultado se revisa capítulo por capítulo antes de publicar. El panel permite fijar precios por moneda, elegir territorios, ver ventas y, según la disponibilidad del momento, solicitar participación en promociones de la tienda.

Kobo ofrece además **Kobo Plus**, un servicio de lectura por suscripción en determinados países. La inscripción de un libro en él es opcional. A diferencia del programa de suscripción de otra gran tienda que exige exclusividad del libro digital, la participación en Kobo Plus se describe habitualmente como no exclusiva; las condiciones de Kobo no pudieron abrirse para esta versión, así que confirma ese punto en ellas antes de contar con ello, porque es justo el tipo de cláusula que puede cambiar. La clase Plataformas de lectura por suscripción analiza cómo se paga ese modelo.

**Ejemplo.** Tomás descubre que de sus mensajes de lectores fuera de su país, varios vienen de Canadá y mencionan aparatos Kobo. Es un indicio débil (pocas personas, que además son las que escriben), pero suficiente para que Kobo sea la primera candidata a cuenta directa, con una revisión de ventas a los seis meses.

**Contraejemplo.** Abrir una cuenta directa en Kobo porque «allí hay menos competencia», sin ningún indicio de que sus lectores usen la tienda. Menos competencia en una tienda sin público para tu tema no produce ventas.

### Google Play Books

Google Play Libros es la tienda de libros de Google, accesible desde aplicaciones en Android y en otros sistemas y desde el navegador. La vía para publicar es el **Centro de partners**. Acepta EPUB y también PDF, lo que puede servir para obras muy maquetadas, con la advertencia de que un PDF no se adapta a la pantalla y en un teléfono obliga a ampliar y desplazar.

Hay tres particularidades que conviene entender.

La primera es la **relación con la búsqueda**. Los libros incluidos en el programa de Google pueden mostrar una vista previa y aparecer en Google Libros. Tú configuras qué porcentaje se puede ver. Una vista previa amplia ayuda a quien duda; en una guía de consulta, donde una sola tabla puede ser lo que el lector buscaba, una vista demasiado amplia entrega gratis justo lo valioso. Ajusta el porcentaje según el tipo de obra.

La segunda es el **precio**. La tienda permite indicar precios por país o moneda y, según la configuración, puede aplicar conversiones o ajustes. Además, ha habido periodos en que Google aplicaba descuentos sobre el precio indicado. Si otra tienda exige que no vendas más barato en otros sitios, un descuento que tú no decidiste puede ponerte en conflicto. Lee cómo se calcula el precio mostrado y revisa la ficha pública después de publicar.

La tercera es la **apertura de cuentas**. En algunos momentos el programa ha restringido o ralentizado las altas de nuevos socios. Comprueba si admite tu solicitud antes de construir el calendario alrededor de esa tienda.

### Requisitos de cuenta: lo que puede detenerte antes de subir nada

Muchas guías empiezan por el archivo. Conviene empezar por la cuenta, porque es donde aparecen los bloqueos que no se arreglan en una tarde.

Revisa cinco cosas en cada tienda. **Residencia**: si admite editores de tu país. **Identidad fiscal**: qué número o documento pide y qué formulario tributario debes completar. **Cobro**: a qué países y en qué monedas transfiere, si exige una cuenta bancaria en un lugar concreto, si hay mínimo de pago. **Edad y condición legal**: si publicas como persona o como empresa. **Equipo**: desde qué sistema se puede operar.

Un ejemplo ficticio de ficha parcial para Tomás muestra la forma, sin afirmar condiciones reales: «Cobro en mi país: por confirmar en la página de pagos del programa. Mínimo de pago: por confirmar. Formulario fiscal: la plataforma lo pide durante el alta; consultar con contador». Escribir «por confirmar» es correcto. Rellenar con lo que se recuerda de un video de hace dos años no lo es.

Sobre los impuestos, la clase Impuestos y retenciones en plataformas desarrolla el tema. Aquí basta con saber que el formulario y la retención dependen de la ley aplicable y de tu situación; no es asesoría legal ni tributaria.

### Requisitos de archivo: un EPUB que sirva para las tres

La tentación es preparar un archivo distinto para cada tienda. Evítalo mientras puedas: tres archivos significan tres correcciones por cada errata y tres oportunidades de que queden desiguales. El objetivo es **un EPUB maestro** que pase la validación y del que solo derives variantes cuando una regla lo obligue.

Un EPUB es, por dentro, un paquete de documentos web, imágenes, hojas de estilo y un archivo que describe el conjunto y su orden de lectura. La especificación la mantiene el W3C, y existe una herramienta de validación, EPUBCheck, que comprueba si el paquete cumple las reglas. Validar no garantiza que se vea bien: garantiza que no está roto. Hacen falta las dos comprobaciones.

Para el libro de Tomás los puntos delicados son las tablas y las fotografías. Una tabla de calendario con doce columnas de meses es ilegible en un teléfono, en cualquier tienda. La solución es editorial antes que técnica: reorganizar la información como una lista por mes, o partir la tabla por estaciones. Las fotografías necesitan texto alternativo que describa lo que el lector debe ver, por ejemplo «Maceta con tres plantas de lechuga separadas un palmo», y un peso razonable, porque cada tienda pone límites de tamaño de archivo que conviene consultar.

La portada se entrega normalmente como imagen aparte además de ir dentro del EPUB. Cada tienda publica sus medidas mínimas y proporciones recomendadas. Prepara la imagen en la resolución más alta que pida cualquiera de ellas y reduce desde ahí; ampliar una imagen pequeña no recupera detalle.

### Metadatos: la misma identidad en tres sitios

Los metadatos son la ficha: título, subtítulo, autor, sello, idioma, descripción, categorías, palabras clave, fecha de publicación, ISBN, serie. La clase Metadatos y descubribilidad los trabajó. Aquí importa la **coherencia**: el nombre del autor escrito igual, el mismo subtítulo, el mismo número de serie, el mismo año.

El ISBN merece atención. El ISBN identifica una publicación en un formato; para el EPUB que vendes en varias tiendas puedes usar el mismo identificador para ese mismo producto, siempre que sea el mismo archivo en lo sustancial y según las reglas de tu agencia ISBN. Consulta esas reglas, porque hay criterios específicos para versiones con distinta protección o formato. Lo que no debes hacer es asignar al EPUB el ISBN del libro impreso.

Las categorías no se traducen automáticamente. Cada tienda tiene su menú. Muchas usan o se inspiran en esquemas normalizados (BISAC en el mercado estadounidense; Thema como clasificación internacional), pero el selector concreto varía. Elige en cada una la categoría más precisa que describa honestamente el contenido y anótala en tu ficha maestra junto a la tienda.

La descripción puede ser la misma. Ten presente que los formatos admitidos (negritas, listas, saltos) difieren, así que escríbela de modo que funcione también como texto plano.

### Protección, territorios y precio

Las tiendas permiten decidir sobre la **gestión de derechos digitales** (DRM), un mecanismo técnico que limita la copia y los aparatos en que se abre el archivo. Activarlo dificulta la copia casual y también complica la vida de lectores legítimos que quieren usar otra aplicación. Ninguna opción es correcta para todos. Decide una política y aplícala de forma coherente, y averigua si en esa tienda la elección se puede cambiar después de publicar, porque no siempre es así.

Los **territorios** son los países donde autorizas la venta. Si tienes derechos mundiales en español porque eres autor y editor, puedes marcarlos todos; si cediste derechos para algún país, debes excluirlo. El **precio** se fija por moneda. Evita que la conversión automática produzca cifras extrañas y recuerda que en varios países existen normas de precio fijo del libro que pueden alcanzar al libro digital: depende de la ley aplicable y hay que comprobarlo.

![Cuatro capas anidadas de una publicación digital: archivo válido, metadatos coherentes, condiciones comerciales y mantenimiento](../../../assets/diagramas/clases/24-13-3.svg)

La figura ordena una publicación en capas. Lo que se ve es una dependencia: sin archivo válido no hay ficha que sirva, sin ficha coherente las condiciones comerciales venden un producto confuso, y sin mantenimiento todo lo anterior envejece. La conclusión es que el coste de una tienda no se acaba el día del lanzamiento. La figura deja de valer si se toma como orden temporal estricto: en la práctica revisas precio y territorios antes de cerrar el archivo, por ejemplo cuando el precio obliga a reducir el peso de las imágenes.

### Directo o agregador

Ahora la decisión central. En la **publicación directa** tienes una cuenta en la tienda, subes tú el libro y cobras de ella. Con un **agregador** (un intermediario que distribuye a varias tiendas) subes una vez, él envía el libro y te paga descontando una parte o una cuota.

Ir directo suele dar más margen por ejemplar, control inmediato de la ficha, acceso a herramientas propias de la tienda (algunas promociones solo se ofrecen a cuentas directas) e informes más detallados. A cambio pides tiempo: alta, formularios, cargas, correcciones, conciliación de pagos.

El agregador reduce el trabajo a un panel y un pago, y a veces llega a canales a los que no podrías acceder solo, como ciertos proveedores de bibliotecas. A cambio cedes parte del ingreso, los cambios tardan más en propagarse, los informes pueden llegar resumidos y dependes de que el intermediario siga operando con las mismas condiciones.

![Comparación de tres vías para llegar a una tienda digital: cuenta directa, agregador y combinación de ambas, con su coste y control](../../../assets/diagramas/clases/24-13-1.svg)

La comparación muestra que las tres vías llegan al mismo lector por recorridos distintos. Sostiene que la vía mixta suele ser razonable: directo en la tienda donde hay demanda suficiente y agregador para las demás. La condición es no duplicar: al configurar el agregador hay que desmarcar las tiendas que llevas directamente. Deja de valer si el agregador elegido no permite excluir tiendas, o si tus ventas son tan pequeñas que administrar incluso una cuenta extra no tiene sentido.

### Cuánto hay que vender para que compense

Puedes convertir la elección en una cuenta. Todos los números siguientes son ficticios y sirven solo para mostrar el método.

Supón que por cada ejemplar vendido directamente en una tienda Tomás recibe 7,00 unidades de moneda, y por la misma venta a través de un agregador recibe 6,00. La diferencia es 1,00 por ejemplar. Supón también que llevar esa cuenta directa le exige 1,5 horas al mes entre revisar avisos, conciliar pagos y actualizar, y que valora su hora en 12,00. El coste mensual es 18,00. Necesita vender más de 18 ejemplares al mes en esa tienda para que ir directo compense por dinero.

Añade el coste inicial. Si el alta, la carga y las pruebas le toman 4 horas (48,00) y quiere recuperarlas en un año, son 4,00 más al mes: el umbral sube a 22 ejemplares. Con 3 ventas mensuales, ir directo le cuesta más de lo que le aporta. Con 60, la decisión es clara en sentido contrario.

La cuenta tiene límites. No incluye el valor de las promociones exclusivas ni el riesgo de depender de un intermediario. Tampoco supone que las ventas se mantengan. Úsala como primer filtro y vuelve a calcular con tus informes reales.

![Secuencia de cinco preguntas para decidir en cada tienda si conviene publicar de forma directa o mediante un agregador](../../../assets/diagramas/clases/24-13-2.svg)

La secuencia recorre las preguntas en orden de eliminación: primero si puedes abrir la cuenta, luego si hay lectores, después si ganas algo y si puedes sostenerlo. Lo útil es que una respuesta negativa temprana ahorra las siguientes. No vale como regla absoluta para un editor con equipo, que puede aceptar un canal deficitario por razones estratégicas; en ese caso la razón debe quedar escrita.

### Cambiar de vía sin crear duplicados

Las decisiones se revisan. Si Tomás empieza con un agregador y después abre cuenta directa en Kobo, el orden importa. Lo habitual es pedir al agregador que retire el libro de esa tienda, esperar a que la ficha desaparezca y entonces publicar desde la cuenta propia. Algunas tiendas o agregadores ofrecen procedimientos para vincular la nueva publicación con el historial anterior, de modo que se conserven reseñas; el uso del mismo ISBN y de metadatos idénticos suele ser parte de ese proceso, pero no es automático ni está garantizado. Pregunta al soporte antes de retirar nada.

Planifica la migración fuera de un lanzamiento o una campaña, porque puede haber días sin ficha disponible. Antes, guarda copia de reseñas visibles y de informes de ventas: el acceso a datos antiguos puede complicarse al cerrar una relación.

### Informes, pagos y mantenimiento

Cada panel usa sus propios nombres: unidades, devoluciones, regalía estimada, pago liberado. Crea una hoja única con las columnas mes, tienda, unidades, ingreso en moneda original, ingreso convertido, fecha de pago y diferencia sin explicar. Conciliar significa comprobar que lo que llegó al banco corresponde a lo que el informe decía, teniendo en cuenta plazos, conversiones y retenciones.

El mantenimiento incluye leer los correos de cambios de contrato, repetir la vista previa tras cada actualización de archivo y comprobar de vez en cuando la ficha pública desde la mirada de un comprador. Una nota en el calendario cada seis meses, con la lista de condiciones que consultaste y sus fechas, evita descubrir tarde que una condición cambió.

## Ejemplo guiado

Veamos cómo Tomás convierte sus dudas en una decisión. Todo lo que sigue es ficticio.

**Antes.** Su nota inicial dice: «Poner el libro en Apple, Kobo y Google porque así se vende más. Subir el mismo Word. Precio igual que ahora».

La nota tiene tres problemas. Da por cierto que más canales producen más ventas. Supone que un documento de texto sirve igual en las tres. Y trata el precio como un número único.

**Paso 1: inventario de indicios.** Reúne lo que sabe. Tiene mensajes de lectores; en algunos se menciona Kobo. No tiene ningún dato sobre usuarios de Apple que compren libros de jardinería; la frase de su colega sobre los teléfonos no es un dato de compra. Sobre Google, observa que varios visitantes llegan a su blog buscando «cuándo sembrar rúcula en maceta».

**Paso 2: requisitos de cuenta.** Abre las páginas oficiales de los tres programas y anota para cada uno país admitido, medio de cobro, mínimo, formulario fiscal y sistema necesario. Lo que no encuentra queda como «por confirmar» y escribe al soporte.

**Paso 3: archivo.** Exporta su manuscrito a EPUB, lo valida y lo abre en tres aplicaciones. La tabla de siembra se corta. La convierte en doce bloques breves, uno por mes: «Marzo. En interior: tomate y pimiento en semillero. En balcón: rúcula, rabanito». Revisa de nuevo.

**Paso 4: ficha maestra.** Fija título, subtítulo, nombre de autor, sello, ISBN del EPUB, idioma, descripción en texto plano y una categoría por tienda.

**Paso 5: cuentas.** Con un umbral ficticio de 22 ejemplares mensuales, estima a partir de sus ventas actuales que en una tienda nueva vendería bastante menos. Ir directo no se paga solo con dinero.

**Después.** Su decisión queda así:

> Kobo: directo. Razón: indicios de lectores y acceso a herramientas propias; acepto que al principio no cubra mi tiempo. Revisión a los seis meses.
>
> Apple Books: agregador. Razón: sin indicios de demanda; evito otra cuenta. Revisión a los seis meses.
>
> Google Play Libros: pendiente. Razón: quiero vista previa acotada y primero debo confirmar que admiten mi alta y cómo calculan el precio mostrado.
>
> En el agregador, desmarcar Kobo.

Fíjate en que la decisión final no es más ambiciosa que la nota inicial, pero cada línea se puede discutir y revisar. Si a los seis meses Kobo no muestra ventas, Tomás puede volver al agregador sin sentir que fracasó: había escrito la condición.

### Segundo caso: una editora con catálogo

Una microeditorial ficticia tiene doce novelas en dos series y una persona dedicada a ventas. Aquí el umbral se calcula sobre el catálogo entero: el tiempo de gestionar una cuenta no se multiplica por doce, porque alta y conciliación son casi fijas. La misma tienda que no compensa para Tomás puede compensar para ella. La decisión resultante es directo en las tres, con un agregador solo para canales de bibliotecas, y una regla interna: ningún precio se cambia sin actualizar la hoja maestra.

La enseñanza es que no existe una respuesta correcta por tienda, sino por combinación de tienda, catálogo, público y capacidad de trabajo.

## Práctica

**Materiales:** acceso a internet, una hoja de cálculo, un EPUB de prueba (puede ser tuyo o uno construido con texto propio), la ficha de metadatos de la clase correspondiente y las páginas oficiales de los tres programas.

**Tiempo estimado:** unas dos horas y media.

1. **Requisitos (45 minutos).** Para cada tienda, completa en `requisitos.md`: nombre del programa, formatos admitidos, datos de cuenta, medio de cobro, sistema necesario, promociones disponibles y programa de suscripción si existe. Anota la URL oficial y la fecha de consulta. Lo desconocido se marca «por confirmar».
2. **Cobertura (20 minutos).** Anota qué países te interesan y comprueba si la tienda vende allí. No copies listas de terceros.
3. **Archivo (30 minutos).** Valida tu EPUB con EPUBCheck o una herramienta que lo integre, y ábrelo en al menos tres aplicaciones o aparatos. Registra defectos en `revision-epub.md`.
4. **Ficha maestra (20 minutos).** Escribe `ficha-maestra.md` con los campos comunes y una sección de diferencias por tienda.
5. **Cuenta de umbral (20 minutos).** En la hoja, calcula para cada tienda la diferencia por ejemplar entre directo y agregador, el tiempo mensual, el coste inicial y el umbral de ventas. Escribe tus supuestos en celdas visibles.
6. **Decisión (15 minutos).** Redacta `tres-tiendas.md` con la tabla resumen, la decisión por tienda, la razón, la fecha de revisión y la condición que te haría cambiar.

**Entregables:** `requisitos.md`, `revision-epub.md`, `ficha-maestra.md`, la hoja de cálculo y `tres-tiendas.md`.

No abras cuentas ni aceptes contratos como parte del ejercicio. Leer las condiciones es suficiente para decidir si lo harás después.

## Ejercicios

### 1. Los cuatro trabajos

Para una tienda, describe en una frase cada uno de sus cuatro trabajos (visibilidad, venta, lectura, liquidación) y señala cuál conoces peor.

**Criterio de aceptación:** las cuatro frases son distintas entre sí y al menos una termina en «por confirmar» con la fuente donde lo comprobarás.

**Pista:** si escribes lo mismo para visibilidad y venta, pregunta qué ocurre antes y después de que el lector pulse el botón de compra.

### 2. Dato o suposición

Clasifica estas frases: «Mi público usa iPhone, así que comprará en Apple». «Tres lectores me han pedido el libro en Kobo». «Google trae tráfico, luego Google vende». «El año pasado vendí en esta tienda dos ejemplares».

**Criterio de aceptación:** cada frase queda marcada como dato, indicio o inferencia sin apoyo, con una razón.

**Solución comentada:** la primera une un dato dudoso con una conclusión que no se sigue. La segunda es un indicio pequeño y sesgado, pero real. La tercera confunde visitas con compras. La cuarta es un dato, útil solo si recuerdas en qué condiciones se produjo.

### 3. Recalcula el umbral

Con diferencia por ejemplar de 0,80, dos horas mensuales a 10,00 y un alta de cinco horas que quieres recuperar en diez meses (valores ficticios), calcula el umbral.

**Criterio de aceptación:** muestras el coste mensual, el coste inicial repartido y el umbral.

**Solución:** mensual 20,00; alta 50,00 repartidos en diez meses, 5,00; total 25,00. Dividido por 0,80 son 31,25: a partir de 32 ejemplares.

### 4. La tabla que no cabe

Toma una tabla de al menos seis columnas y reescríbela para una pantalla estrecha sin perder información.

**Criterio de aceptación:** otra persona responde tres preguntas sobre los datos usando solo tu versión.

**Pista:** pregúntate qué columna usa el lector para buscar; conviértela en encabezado de cada bloque.

### 5. Plan de migración

Redacta los pasos para pasar una novela desde un agregador a una cuenta directa en una tienda.

**Criterio de aceptación:** incluye consulta previa al soporte, copia de informes y reseñas, orden de retirada y publicación, verificación de duplicados y una ventana sin campaña.

**Pista:** piensa qué no podrías recuperar si algo sale mal y protégelo antes del primer clic.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Dos fichas del mismo libro en una tienda | Se publicó directo sin desmarcar la tienda en el agregador | Retirar una vía y pedir al soporte que unifique |
| Precio distinto del que fijaste | Conversión de moneda o descuento de la tienda | Fijar precio por moneda y revisar la ficha pública |
| Rechazo en revisión | Enlaces a otras tiendas, portada o formato fuera de norma | Leer el motivo, preparar variante y documentarla |
| Tablas ilegibles en el teléfono | Diseño pensado para papel | Reorganizar el contenido antes de maquetar |
| Pago que no cuadra | Plazos, conversión, mínimo o retención no considerados | Conciliar con informe y revisar condiciones de pago |
| Calendario roto a última hora | No se comprobó el alta antes de planificar | Verificar requisitos de cuenta al principio |

Los dos más graves son los primeros y el último. La duplicación confunde al lector y puede dividir reseñas durante meses. Un alta imposible o lenta descubierta la semana del lanzamiento no tiene arreglo rápido.

Hay un error menos visible: decidir una vez y no volver. Las tiendas cambian contratos, programas y medios de pago. Una decisión sin fecha de revisión se convierte en costumbre.

## Autoevaluación

**1. ¿Por qué conviene revisar los requisitos de cuenta antes que los de archivo?**

<details><summary>Respuesta</summary>

Porque los bloqueos de cuenta (país no admitido, cobro imposible, equipo que no tienes, altas pausadas) no se resuelven ajustando el archivo y pueden invalidar el plan completo. Un defecto de archivo suele poder corregirse en horas o días.

</details>

**2. ¿Qué demuestra que un EPUB pase la validación?**

<details><summary>Respuesta</summary>

Que el paquete cumple las reglas estructurales de la especificación. No demuestra que sea legible, que las tablas quepan en una pantalla, que el índice sea útil ni que las imágenes tengan descripciones adecuadas. Eso exige revisión visual y de accesibilidad.

</details>

**3. ¿Cuándo puede compensar ir directo aunque las ventas no cubran el umbral?**

<details><summary>Respuesta</summary>

Cuando hay un beneficio que la cuenta no recoge: acceso a promociones solo disponibles para cuentas directas, aprendizaje sobre un mercado, control de la ficha durante una campaña o reducción de la dependencia de un intermediario. La razón debe quedar escrita con fecha de revisión.

</details>

**4. ¿Qué riesgo tiene una vista previa amplia en una guía de consulta?**

<details><summary>Respuesta</summary>

Que el lector obtenga en la vista previa la tabla o el dato que buscaba y no necesite comprar. En una novela, en cambio, mostrar el comienzo suele ayudar a decidir sin entregar el valor principal.

</details>

**5. ¿Se puede usar el ISBN del libro impreso para el EPUB?**

<details><summary>Respuesta</summary>

No. Son productos distintos y cada formato necesita su identificador. Sobre el uso del mismo ISBN de un EPUB en varias tiendas, sigue las reglas de tu agencia ISBN, especialmente si cambian el formato o la protección.

</details>

**6. ¿Qué debes hacer en el agregador si llevas una tienda por tu cuenta?**

<details><summary>Respuesta</summary>

Excluir esa tienda de la distribución antes de publicar en ella directamente, y si el libro ya estaba allí, retirarlo y confirmar que la ficha anterior desapareció o quedó unificada.

</details>

**7. ¿Por qué la frase «mis lectores usan tal teléfono» no basta?**

<details><summary>Respuesta</summary>

Porque el aparato no determina dónde compran. Pueden usar una aplicación de otra tienda en ese mismo teléfono. Hace falta un indicio de compra o lectura en esa tienda.

</details>

**8. ¿Qué significa conciliar los pagos?**

<details><summary>Respuesta</summary>

Comprobar que el dinero recibido corresponde a lo informado, explicando diferencias por plazos, conversión de moneda, mínimos, devoluciones y retenciones. Lo que no se explica se consulta al soporte.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Publicación directa | Direct publishing | Publicar en una tienda con cuenta propia, sin intermediario de distribución |
| Agregador | Aggregator | Servicio que envía un libro a varias tiendas y liquida las ventas |
| EPUB | EPUB | Formato de libro digital basado en tecnologías web, adaptable a la pantalla |
| Validación | Validation | Comprobación automática de que un archivo cumple una especificación |
| Gestión de derechos digitales | Digital rights management (DRM) | Mecanismo técnico que restringe copia y uso de un archivo |
| Vista previa | Preview | Parte del libro que la tienda deja leer antes de comprar |
| Metadatos | Metadata | Datos que describen e identifican una publicación |
| Territorio | Territory | País o zona donde está autorizada la venta |
| Conciliación | Reconciliation | Comprobación de que informes y pagos coinciden |
| Liquidación | Payout | Pago periódico de lo que corresponde a quien publica |

## Evidencia y criterio de aceptación

**Artefacto:** `tres-tiendas.md`, acompañado de la hoja de umbrales y la ficha maestra.

Lista de verificación:

- [ ] Las tres tiendas tienen requisitos de cuenta, archivo, cobro y cobertura.
- [ ] Cada condición comercial lleva fuente oficial y fecha de consulta.
- [ ] Los datos no confirmados están marcados como tales.
- [ ] El EPUB fue validado y revisado visualmente en tres entornos.
- [ ] Cada tienda tiene una decisión, una razón y una fecha de revisión.
- [ ] La distribución prevista no duplica ninguna tienda.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Decisiones sin razones, datos sin fecha o copiados de terceros |
| Suficiente | Tabla completa, decisiones justificadas y archivo revisado |
| Sólido | Además, supuestos explícitos en el umbral, condición de cambio por tienda y plan de migración |

## Límites

Esta clase no es un tutorial de pantallas: los paneles cambian y una guía de clics envejece en pocos meses. Tampoco cubre audiolibros ni la venta directa desde tu propio sitio, que tienen sus propias reglas. Las comisiones y porcentajes no aparecen aquí a propósito: verificar vigencia en cada programa.

Las cuestiones de impuestos, precio fijo, protección de datos y derechos territoriales dependen de la ley aplicable; no es asesoría legal ni tributaria.

Si usas inteligencia artificial para resumir condiciones, trata el resumen como un índice de dónde mirar, no como la condición misma, y regístralo en la declaración de uso de IA. Las tiendas pueden pedir que declares contenido generado con estas herramientas; lee la regla vigente.

Sobre accesibilidad, que un libro se venda en varias tiendas no lo hace accesible. Encabezados reales, orden de lectura, texto alternativo y contraste se construyen en el archivo, y en algunos mercados hay obligaciones legales al respecto.

Sobre derechos, publica solo texto e imágenes para los que tengas permiso en los territorios que marques.

### Preguntas frecuentes

**¿Puedo publicar en las tres y además en otra tienda con exclusividad?** No, si el programa exige exclusividad del libro digital: mientras estés inscrito no puedes ofrecerlo en otros sitios. La clase KDP Select y exclusividad lo explica.

**¿Tengo que poner el mismo precio en todas?** No siempre es obligatorio, pero algunas condiciones exigen que no ofrezcas el libro más barato en otra parte, y los lectores notan las diferencias. Lee los contratos.

**¿Publicar directo mejora mi posición en los resultados?** No hay base para afirmarlo como regla general. Lo que sí puede ofrecer es acceso a herramientas y promociones.

## Fuentes

- Apple, documentación para autores y editores de Apple Books. Qué respalda: programa de publicación directa, formatos y directrices de contenido. (verificada: https://authors.apple.com/ , https://authors.apple.com/support/; consultada el 2026-12-25).
- Rakuten Kobo, ayuda y condiciones de Kobo Writing Life. Qué respalda: carga de archivos, precios, territorios y Kobo Plus. (sin confirmar: el sitio oficial de Kobo bloqueó la consulta; comprueba el dato allí antes de decidir).
- Google, Centro de ayuda del Centro de partners de Google Play Libros. Qué respalda: formatos admitidos, vista previa y precios. (verificada: https://support.google.com/books/partner/answer/3316879 , https://support.google.com/books/partner/answer/3424254 , https://support.google.com/books/partner/answer/3238849; consultada el 2026-12-25).
- W3C, especificación EPUB 3. Qué respalda: estructura del formato EPUB. (oficial; verificada: https://www.w3.org/TR/epub-33/; consultada el 2026-12-25).
- W3C, herramienta EPUBCheck. Qué respalda: validación de archivos EPUB. (oficial; verificada: https://www.w3.org/publishing/epubcheck/; consultada el 2026-12-25).
- Agencia Internacional del ISBN, manual de usuarios del ISBN. Qué respalda: asignación de identificadores por producto y formato. (oficial; verificada: https://www.isbn-international.org/sites/default/files/ISBN%20International%20Users%20Manual%20-%207th%20edition_absolutely_final.docx; consultada el 2026-12-25).

## Conexiones y siguiente paso

Esta clase se apoya en Draft2Digital, donde viste el intermediario desde dentro, y en EPUB, PDF y archivos, que explica cómo validar. La coherencia de la ficha retoma Metadatos y descubribilidad y el precio retoma Precio, impresión y regalías. La decisión por países se amplía en Territorios e idiomas y la visión de conjunto en Comparativa de plataformas y Distribución multicanal.

El siguiente paso es Smashwords, Streetlib y otros agregadores. Ya sabes cuándo quieres un intermediario; ahora aprenderás a elegir cuál y a protegerte de que cambie, se fusione o cierre.

---

<div align="center">

**[← Clase 24.12](../../24/12/README.md) · [📘 Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.14 →](../../24/14/README.md)**

[⏮ Bloque 23](../../../partes/23-premios-literarios-certamenes-internacionales-y-oportunidade.md) · [Bloque 25 ⏭](../../../partes/25-software-y-produccion-editorial.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
