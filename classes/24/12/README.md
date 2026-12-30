<div align="center">

# 📗 Clase 24.12 — Draft2Digital

**Bloque 24 · Autopublicación y plataformas online · clase 12 de 25**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 24.11](../../24/11/README.md) · [📘 Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.13 →](../../24/13/README.md)**

[⏮ Bloque 23](../../../partes/23-premios-literarios-certamenes-internacionales-y-oportunidade.md) · [Bloque 25 ⏭](../../../partes/25-software-y-produccion-editorial.md)

</div>

---

**Roles que más usan esta parte:** [Autor/a independiente (autopublicado)](../../../roles/autor-independiente.md) · [Publisher y fundador/a de microeditorial](../../../roles/publisher-microeditor.md)

## Antes de empezar

Ya preparaste archivos, metadatos y precio, y has visto que un libro impreso puede entrar en una red mayorista. Ahora miramos la otra cara: el ebook en muchas tiendas. Publicar directamente en cada una significa varias cuentas, formularios, pagos e informes. Un **agregador** o distribuidor digital hace ese trabajo por ti a cambio de una parte de cada venta. Uno de los más usados por autores independientes es **Draft2Digital**, que además ofrece conversión de documentos a EPUB y, con sus condiciones, impresión bajo demanda.

El caso es ficticio. Daniel Torres escribió una colección de cuentos cortos en un procesador de texto. Cada cuento empieza con un título escrito en letra grande, hecho a mano, y los separa con tres asteriscos centrados con la barra espaciadora. Sube el documento, obtiene un EPUB en minutos y lo aprueba sin abrirlo. Una semana después, un lector le escribe: el índice muestra un solo capítulo y los separadores aparecen como letras sueltas en el margen. La conversión hizo lo que pudo con lo que recibió.

Vas a producir un **informe de prueba de conversión con revisión del EPUB generado**: `conversion-d2d.md`.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar qué hace un agregador, qué cobra y qué no controla.
2. Preparar un documento para que una conversión automática produzca un EPUB correcto.
3. Revisar de forma sistemática el EPUB generado y clasificar sus defectos.
4. Decidir entre publicar directo o por agregador con criterios de control, trabajo y coste.
5. Gestionar tiendas activadas, precios, exclusividades e identificadores sin duplicados.
6. Planificar la salida y la portabilidad de tus archivos y datos.

## Por qué importa

El agregador ofrece comodidad real: una sola carga para muchas tiendas y bibliotecas, un informe y un pago. Esa comodidad tiene precio y límites. Pagas una comisión, algunas funciones de cada tienda pueden no estar disponibles, y si la conversión automática falla, el error llega a todas las tiendas a la vez.

Saber usarlo bien es saber qué pedirle: distribución, no control de calidad. Ese sigue siendo tuyo.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Conversión | El documento se transforma en EPUB según su estructura | La estructura de partida decide el resultado |
| Distribución | Un envío llega a varias tiendas y bibliotecas | Ahorra trabajo y amplía alcance |
| Comisión | Parte del precio por cada venta | Se resta a tu regalía |
| Control | Opciones limitadas por el intermediario | Puede faltar una función concreta |
| Exclusividades | Activar tiendas puede chocar con acuerdos previos | Evita incumplimientos y duplicados |

## La idea, paso a paso

### Qué es un agregador

Un **agregador** es un intermediario que recibe tu libro una vez y lo entrega a varias tiendas y servicios. Suele ofrecer: una interfaz única de metadatos y precios, la selección de canales, conversión o validación de archivos, informes consolidados y pago de tus ingresos. A cambio retiene una parte de cada venta. Draft2Digital es un ejemplo; también compró Smashwords, otro agregador histórico, hecho que puedes confirmar en la documentación de la empresa. No todo el coste es comisión: según sus términos, consultados el 2026-12-25, Draft2Digital cobra además una cuota de activación y una cuota anual de mantenimiento de 12 USD, que no se aplica si la cuenta generó al menos 100 USD en regalías en los doce meses anteriores; comprueba la vigencia antes de darte de alta.

No es una editorial. No elige tu libro por calidad, no lo corrige ni promete difundirlo, salvo las herramientas que ofrezca, y tus derechos de autor no se ceden por el hecho de usarlo, aunque los términos conceden licencias para distribuir. Lee esas cláusulas: qué autorizas, por cuánto tiempo y cómo se termina. Su efecto depende de la ley aplicable; no es asesoría legal.

La lista de tiendas y bibliotecas a las que llega cambia con acuerdos y cierres. No la memorices; consulta la vigente y anota la fecha.

### La comisión, con números

La comisión de un agregador se calcula sobre la venta. Lo que tú recibes resulta, en esquema, de lo que la tienda paga menos la parte del agregador. Las reglas exactas, la base de cálculo y los porcentajes dependen del servicio y del canal y cambian; verifica vigencia.

Ejemplo **inventado**. Precio 6,00. La tienda se queda 30 % (1,80) y paga 4,20 al agregador. El agregador retiene una parte equivalente al 10 % del precio de venta (0,60). Recibes 3,60. Publicando directo en la misma tienda con el mismo 30 %, recibirías 4,20. La diferencia, 0,60 por ejemplar, es lo que pagas por la comodidad y el alcance en esa tienda.

Para saber si compensa, estima cuánto tiempo te ahorra y cuántas ventas en otras tiendas no tendrías de otro modo. Si vendes 100 ejemplares al año en una tienda donde podrías publicar directo, pagas 60,00 por la comodidad; si con el agregador vendes 40 en tiendas a las que no llegarías solo, esos 40 × 3,60 son 144,00 que antes no existían. La cuenta es tuya y de tus datos.

### Directo o por agregador

![Comparación entre publicar en cada tienda por separado y usar un agregador en cuanto a control, trabajo y coste](../../../assets/diagramas/clases/24-12-2.svg)

La comparación muestra el intercambio: control y margen frente a sencillez y alcance. No es una elección total. Muchos autores combinan: directo en la tienda donde venden más, para aprovechar sus herramientas, y agregador para el resto. Funciona si el agregador permite excluir esa tienda y tú la excluyes. La figura deja de valer si una tienda no ofrece publicación directa en tu país o si exige condiciones que no puedes cumplir; entonces el agregador quizá sea la única vía.

Criterios útiles: cuánto vendes en cada tienda, cuánto control necesitas sobre precio, promociones y categorías, cuántas horas tienes para gestionar, en qué países puedes cobrar y qué identificadores usarás.

### Preparar el documento: la conversión lee estructura

El punto crítico es que una conversión automática no adivina tu intención. Lee estilos y marcas. Si un título es solo un párrafo con letra grande, el programa no sabe que es un título, y no habrá entrada en el índice.

Prepara así el documento, sin importar el programa:

Los **títulos de capítulo** usan el estilo de encabezado. El índice se construye con ellos. Los **saltos de capítulo** se hacen con salto de página, no con muchas líneas vacías. Las **separaciones de escena** usan una marca que el servicio reconozca o un párrafo centrado con estilo propio, no espacios. Las **sangrías** vienen del estilo de párrafo y no de tabuladores. Las **cursivas** y negritas se aplican a las palabras, sin cambiar la fuente del texto entero. Las **notas** se insertan con la función de notas del programa. Las **imágenes** van en línea con el texto, en formato y tamaño adecuados, con texto alternativo. Las **tablas** complejas deben simplificarse.

Limpia además lo que sobra: cabeceras, pies y números de página no sirven en un ebook y pueden aparecer como texto; los dobles espacios y saltos manuales producen huecos; los cambios aceptados y comentarios de revisión deben resolverse antes de subir, porque una nota interna publicada es un error muy visible.

![Secuencia de cinco pasos desde el documento del autor, la conversión automática, la revisión, la elección de tiendas y el envío con reportes](../../../assets/diagramas/clases/24-12-1.svg)

La figura separa la conversión de la revisión y muestra que la segunda no se puede saltar. El servicio puede generar un EPUB correcto o uno deforme; solo abrirlo lo dice. La secuencia deja de ser lineal cuando la revisión encuentra defectos: se vuelve al documento, se corrige y se convierte de nuevo, no se parchea el EPUB si la fuente es otra.

### Revisar el EPUB generado

No apruebes lo que no has abierto. Descarga el archivo que el servicio genera y revísalo en varios entornos. Sigue un orden.

![Capas de revisión de un archivo convertido desde la estructura hasta la lectura en aparatos, cada una necesaria para la siguiente](../../../assets/diagramas/clases/24-12-3.svg)

Las capas van de lo estructural a lo sensible. Si el índice está mal, corregir sangrías es prematuro. La figura sostiene que el control de calidad tiene jerarquía. Deja de valer para libros muy gráficos, donde la disposición es parte del contenido y habría que revisarla desde el principio.

**Estructura:** el número de entradas del índice coincide con los capítulos; el orden es correcto; las portadillas y los apartados finales están donde deben. **Contenido:** no falta ni se duplica texto; compara los comienzos y finales de cada capítulo con el original; busca tildes, signos de apertura de interrogación y comillas. **Formato:** cursivas presentes, sangrías coherentes, separadores legibles, imágenes en su sitio. **Lectura:** prueba con letra grande, modo oscuro y distintos aparatos.

Además, valida con una herramienta de EPUB si puedes. La validación de estructura no sustituye la lectura.

Registra los defectos con ubicación, descripción, causa probable y gravedad. Clasifica la causa: origen en el documento, conversión, o límite del formato. La primera se arregla en el documento; la segunda, probando otra estructura o subiendo tu propio EPUB preparado; la tercera, rediseñando la pieza.

### Subir tu propio EPUB

Si tienes un EPUB preparado y validado, el servicio suele permitir subirlo. Ganas control y coherencia con otras versiones. Pierdes la comodidad de la conversión y asumes los errores de tu archivo. Comprueba las exigencias vigentes, como portada separada, tamaño y ausencia de enlaces a tiendas competidoras; algunas tiendas rechazan un EPUB con enlaces a otras tiendas.

Ese último detalle tiene consecuencias: el «enlace a mi libro en otra tienda» que pusiste al final puede motivar un rechazo en algunas. Prepara versiones de la última página sin enlaces de tiendas, o con un enlace a tu propio sitio si las reglas lo permiten.

### Metadatos, precio e identificadores

El agregador pide título, descripción, categorías, palabras clave, precio y territorios. Cópialos de tu ficha maestra, no los reinventes. Revisa cómo adapta las categorías a cada tienda: pueden traducirse mal de un sistema a otro, y una vez publicado conviene mirar la ficha en la tienda.

Para el identificador, puede ofrecerse un ISBN gratuito. Aplica lo aprendido: decide qué sello figurará y si quieres llevar ese número a otros canales. Con un ISBN propio mantienes la coherencia entre directo y agregador.

El precio debe ser coherente con el que pones donde publicas directo, porque algunas tiendas ajustan sus precios si detectan que en otra parte es menor y porque los lectores comparan. Las conversiones a otras monedas merecen revisión en los mercados importantes.

### Exclusividades y duplicados

Antes de activar canales, revisa tus acuerdos. Si tu ebook está inscrito en un programa de exclusividad, no puedes distribuirlo por ningún agregador durante ese periodo. Si publicas directo en una tienda, excluye esa tienda en el agregador para no crear una segunda ficha del mismo libro. Si antes usaste otro agregador, retira primero y confirma la retirada; dos envíos simultáneos a la misma tienda producen fichas duplicadas, precios distintos y confusión, y algunas tiendas los eliminan.

Mantén una tabla: libro, tienda, vía (directa o agregador), ISBN, precio, fecha de activación.

### Bibliotecas

Algunos agregadores llevan ebooks a servicios de préstamo de bibliotecas. Estas pueden pagar un precio distinto al de venta, por licencia o por préstamo, según el acuerdo. Ese precio se fija aparte si el servicio lo permite. No supongas que aparecer en el catálogo de un servicio de bibliotecas implica que alguna lo compre; también aquí hace falta demanda.

### Impresos desde el mismo sitio

Draft2Digital ofrece además impresión bajo demanda para algunos libros, con sus propios requisitos. Puede ahorrar trabajo, pero el interior impreso tiene otras exigencias y la conversión automática puede no servir para libros complejos. Evalúalo con la misma disciplina de prueba física que usarías en cualquier otro proveedor y compara con las vías que ya conoces.

### Pagos, informes e impuestos

El agregador recibe de las tiendas y te paga con un desfase, en la moneda y con los métodos que ofrezca para tu país. Los informes pueden llegar antes como estimaciones que luego se ajustan. Revisa si piden un formulario fiscal y si aplican retenciones; consulta a un contador. Los efectos dependen de la ley aplicable.

### La salida y la portabilidad

Antes de depender de un intermediario, asegúrate de poder irte. ¿Puedes descargar el EPUB generado? ¿Tienes el documento original y la portada en alta calidad? ¿Qué ocurre con las reseñas y con las fichas al retirar el libro? ¿Cuánto tarda en desaparecer de cada tienda? Guarda respuestas y archivos. El agregador puede cambiar de condiciones, de dueño o de lista de tiendas.

### Antes de convertir: inventario de piezas

Muchos problemas de conversión se evitan si haces un inventario de lo que tu libro contiene antes de subirlo. Recorre el documento y anota cada tipo de elemento especial: portadilla, dedicatoria, epígrafes, títulos de parte, capítulos, subtítulos, separadores de escena, cartas o mensajes dentro de la narración, poemas, listas, notas, imágenes, tablas, enlaces y apartados finales. Cada tipo necesita una decisión: qué estilo tendrá y cómo quieres que se vea.

El inventario sirve además para elegir la muestra de revisión. Si hay tres cartas intercaladas, las tres van a la muestra. Si hay un solo poema, va entero. No revises al azar: revisa donde el libro es distinto, porque ahí es donde la máquina se equivoca.

En la colección de Daniel, el inventario muestra doce cuentos, cuatro separadores de escena, una estrofa, dos mensajes de teléfono transcritos y una imagen decorativa. Los mensajes de teléfono son un buen ejemplo de pieza delicada: se habían sangrado con espacios para parecer una pantalla. En un EPUB esa apariencia se pierde; conviene un estilo de párrafo con margen propio y, si quieres distinguir quién escribe, hacerlo con palabras o con cursiva, no con posición.

### Qué no puede arreglar la conversión

Hay problemas que ninguna herramienta resolverá porque no son de formato. Un texto con erratas seguirá con erratas. Una imagen de baja resolución no ganará detalle. Una tabla de ocho columnas no cabrá en un teléfono por muy bien convertida que esté. Un libro de actividades con espacios para escribir no tiene sentido en un formato que fluye. En esos casos la solución es editorial: corregir, rediseñar la pieza o elegir otro formato.

Reconocerlo a tiempo evita horas probando ajustes. Cuando dos conversiones seguidas fallen en lo mismo, pregúntate si estás pidiendo algo que el formato no ofrece. Ejemplo: un autor inventado quiere que cada poema ocupe exactamente una pantalla. No es posible garantizarlo en un EPUB de texto fluido, porque cada aparato decide cuántas líneas caben. Puede aspirar a que cada poema empiece en una página nueva y a que las estrofas no se confundan; eso sí puede prepararse.

### Versiones: qué subiste y cuándo

Cada vez que conviertas, guarda el documento de partida, el EPUB resultante y la fecha. Si publicas y después corriges una errata, necesitarás saber cuál fue el archivo que está en las tiendas. Un nombre como `cuentos_v02_publicado.epub` dice más que `cuentos_nuevo.epub`.

Al actualizar un libro ya publicado, corrige en el documento de origen, vuelve a convertir, revisa otra vez las partes difíciles y solo entonces reemplaza el archivo. Las tiendas tardan distinto en mostrar la versión nueva, y quienes ya compraron pueden o no recibirla automáticamente, según la tienda. No prometas a lectores una actualización que no controlas.

### Lectura de la ficha en cada tienda

Publicar a través de un intermediario no termina cuando el panel dice «enviado». Cada tienda recibe tus datos y los muestra a su manera. Pasado un tiempo prudente, visita una muestra de fichas. Compara título, autoría, serie, categoría, precio en la moneda local, portada y descripción. Busca especialmente saltos de párrafo perdidos, caracteres raros, categorías mal traducidas y precios redondeados de forma extraña.

Si algo está mal, corrige en el panel del agregador y no solo en la tienda, para que el próximo envío no lo deshaga. Si la tienda no actualiza, escribe al soporte del agregador con el enlace, lo que ves y lo que esperas. Guarda la conversación. A veces el problema está en la tienda y el intermediario solo puede transmitirlo.

### Promociones y herramientas por tienda

Al publicar directo, cada tienda puede ofrecerte promociones, precios temporales o espacios destacados con sus propios requisitos. Por agregador, algunas de esas opciones están y otras no. Antes de decidir la vía, averigua qué pierdes en la tienda que más te importa. Si tu plan de lanzamiento depende de una herramienta concreta, comprueba que exista por la vía que usarás.

También mira cómo se programa la fecha de salida. Una preventa en varias tiendas exige que el archivo esté listo antes, y los plazos de cada una difieren. Verifica vigencia y deja margen. Si no puedes cumplir un plazo, es mejor no abrir preventa.

### El costo de la comodidad, a lo largo del tiempo

La comisión se paga en cada venta, también dentro de cinco años. Si un libro se vende poco, la suma es pequeña y la comodidad es un buen trato. Si se vende mucho en una tienda donde podrías publicar directo, la suma crece. Revisa una vez al año: cuántas ventas tuviste por tienda, cuánto pagaste en comisión y qué horas te habría llevado gestionar las principales por tu cuenta.

Ejemplo inventado: con una comisión de 0,60 por ejemplar, 40 ventas al año en una tienda suman 24,00; con 600 ventas suman 360,00. Con 24,00 no vale la pena abrir otra cuenta, informes e impuestos por separado. Con 360,00 puede valer, si la tienda lo permite en tu país y las horas necesarias cuestan menos. La respuesta cambia con tus datos y conviene revisarla, no fijarla para siempre.

### Las bibliotecas y las librerías digitales, con honestidad

Cuando un panel muestra una casilla para enviar tu libro a servicios de préstamo, es tentador marcarla y contar con ello. Antes, responde tres preguntas. Primera: ¿qué precio fijas para una biblioteca y en qué se diferencia del precio al público? Segunda: ¿cómo se paga, por compra de una licencia o por cada préstamo, según lo que ofrezca el servicio? Tercera: ¿qué relación tienes con las bibliotecas que podrían pedirlo? Un catálogo con miles de títulos no se recorre entero; un bibliotecario que conoce tu libro puede buscarlo.

Si quieres que ocurra, prepara una nota breve para la biblioteca local con título, autoría, identificador, público y por qué encaja con sus lectores. No prometas disponibilidad antes de confirmar que el servicio que ellos usan recibe tu libro. Cuando lo confirmes, avisa a tus lectores de que pueden pedirlo, porque las solicitudes de usuarios pesan en las decisiones de compra de muchas bibliotecas, aunque cada una tiene sus propias reglas.

### Qué pasa con la muestra y los finales

La muestra gratuita que las tiendas generan suele tomar el comienzo del archivo. Si las primeras páginas convertidas son portadilla, créditos extensos, dedicatoria y prólogo, el lector apenas verá el primer cuento. Revisa la muestra en una tienda una vez publicado y, si hace falta, reordena: los créditos largos pueden ir al final en muchos casos, siempre que las reglas y la tradición de tu género lo permitan.

El final también cuenta. Quien llega a la última página está dispuesto a seguir: una nota breve sobre tu siguiente libro, una invitación honesta a dejar una opinión y la forma de encontrarte. Ninguna debe ofrecer premios a cambio de reseñas favorables, y las llamadas a otras tiendas pueden no ser admitidas por algunas.

### Cuentas, datos y seguridad

Un agregador concentra datos fiscales y de cobro, además de todos tus títulos. Usa una contraseña única y verificación en dos pasos si la ofrece. No compartas el acceso con quien te ayude; pide que te envíe los archivos o usa los permisos que el servicio ofrezca. Desconfía de correos que te pidan entrar desde un enlace; escribe la dirección tú mismo. Si alguien ofrece «gestionar tu cuenta» y quiere tus claves, no lo hagas sin un acuerdo escrito y, aun así, piénsalo dos veces.

## Ejemplo guiado

### Caso 1: el informe de Daniel

Datos ficticios.

**Paso 1, estado inicial.** El documento tiene títulos sueltos en letra grande, separadores hechos con espacios, tabuladores como sangría y un encabezado con el título del libro en cada página.

**Paso 2, primera conversión.** Daniel descarga el EPUB. Revisa en el teléfono y en el computador.

| Defecto | Ubicación | Causa probable | Gravedad |
| --- | --- | --- | --- |
| Índice con una sola entrada | Inicio | Títulos sin estilo | Alta |
| Asteriscos en el margen | Cuento 3 | Separador hecho con espacios | Media |
| Texto del encabezado en medio de párrafos | Varios | Cabecera no eliminada | Alta |
| Sangrías dobles | Varios | Tabulador más estilo | Media |

**Paso 3, correcciones en la fuente.** Antes:

> Un título escrito a mano, en letra de 18 puntos; debajo, el texto sangrado con tabulador.

Después:

> El título usa el estilo de encabezado; el párrafo usa un estilo con sangría; el separador tiene su propio estilo centrado.

Elimina cabecera y pie, resuelve comentarios pendientes y añade saltos de página entre cuentos.

**Paso 4, segunda conversión.** Ahora el índice muestra doce cuentos. Queda un problema: una estrofa que un personaje recita pierde los saltos de línea. Daniel crea un estilo de verso y vuelve a convertir.

**Paso 5, lectura.** Con letra grande y modo oscuro, todo se sostiene. Una imagen decorativa con fondo blanco brilla; la cambia por una con transparencia.

**Paso 6, decisión de canales.** Publica directo en una tienda donde vende casi todo y usa el agregador para las demás, excluyendo esa. Anota la tabla y la fecha.

**Paso 7, verificación posterior.** Una semana después mira las fichas publicadas. En una tienda, la categoría quedó mal traducida; la corrige en el panel y anota el cambio.

El informe conserva el antes, el después, las causas y lo que se comprobó. Un tercero podría repetir la prueba.

### Caso 2: cuándo no convertir automáticamente

Valeria Ortiz, personaje inventado, prepara un manual de tejido con esquemas, tablas y muchas imágenes. La conversión automática desordena las tablas y separa esquemas de sus instrucciones. Valeria prueba con un capítulo, documenta el fallo y decide preparar su propio EPUB, validarlo y subirlo, o quizá ofrecer un PDF de página fija. La prueba con un capítulo le ahorró convertir doscientas páginas para descubrirlo.

### Caso 3: dos vías, un mismo libro

Caso inventado. Sofía Contreras publicó su novela directo en una tienda y, meses después, la envió con un agregador sin excluir esa tienda. Pasadas unas semanas, encontró dos fichas: una con su ISBN propio y sus reseñas, otra con el identificador gratuito del agregador, sin reseñas y con un precio distinto. Una lectora compró la segunda y escribió que no encontraba las opiniones que le habían recomendado.

La reparación siguió un orden. Primero excluyó la tienda en el panel del agregador para detener nuevos envíos. Segundo, pidió la retirada de la ficha duplicada y anotó la fecha. Tercero, verificó unos días después que solo quedaba una. Cuarto, revisó el precio en las demás tiendas. Quinto, actualizó su tabla de canales con una columna de exclusiones. No podía saber cuánto tardaría cada paso ni si la tienda fusionaría algo; lo que sí podía era dejar de crear el problema.

El caso enseña que la conveniencia de un solo panel no elimina la necesidad de saber dónde está cada copia. El panel solo conoce lo que tú le dices; no sabe qué publicaste por fuera.

### Cómo comparar agregadores sin dejarte llevar por la lista

Cuando leas comparaciones entre servicios, mira la fecha y quién las escribió. Muchas contienen enlaces de afiliación, que pueden sesgar la recomendación sin que sea falsa. Haz tu propia tabla con los criterios que te importan: tiendas y bibliotecas a las que llegan en tus países, formatos que aceptan, comisión y base de cálculo, frecuencia y métodos de pago, controles por tienda, facilidad de retirada y calidad de la conversión con tu muestra. Prueba el último criterio con un capítulo y no con promesas.

Una matriz de este tipo se profundiza en la clase sobre comparativa de plataformas. Aquí basta con que tu decisión sobre Draft2Digital no dependa de un solo dato, como la comisión, y con que sepas qué harías si mañana la lista de tiendas cambiara o el servicio dejara de ofrecer algo que usas.

## Práctica

### Taller: prueba de conversión

**Materiales.** Un documento de entre 3.000 y 6.000 palabras con varios capítulos, un separador de escena, cursivas, una nota, una imagen y una lista; acceso a la conversión del servicio o, si no quieres abrir una cuenta, a cualquier herramienta de conversión a EPUB; un teléfono y un computador.

**Tiempo.** Unos 90 minutos. No publiques nada: esta práctica solo convierte y revisa. Antes de abrir una cuenta, lee los términos y no introduzcas datos fiscales ni de cobro si no vas a publicar.

1. **Versión descuidada (10 min).** Crea una copia con títulos sin estilo, separadores con espacios y tabuladores.
2. **Conversión A (10 min).** Convierte y revisa con las cuatro capas.
3. **Limpieza (25 min).** Corrige con estilos.
4. **Conversión B (10 min).** Convierte y revisa de nuevo.
5. **Comparación (20 min).** Tabula defectos y causas.
6. **Decisión (15 min).** Escribe si la conversión basta, si subirías tu EPUB y qué tiendas usarías por cada vía.

**Entregables.** `conversion-d2d.md` con las dos tablas de defectos y la decisión, más los EPUB de prueba.

## Ejercicios

### 1. Encuentra la causa

Para cada síntoma, indica la causa probable: índice vacío; páginas en blanco intermedias; cursivas desaparecidas; comentarios visibles en el texto.

**Criterio de aceptación:** cada causa está en el documento o en la conversión, con razón. **Solución comentada:** títulos sin estilo; saltos manuales o salto de página duplicado; cursiva aplicada con una fuente distinta en lugar de la función de cursiva; revisiones no resueltas.

### 2. Calcula la diferencia

Precio 8,00, tienda 30 %, agregador 10 % del precio. ¿Cuánto recibes por cada vía y cuánto ahorras publicando directo en 50 ventas?

**Criterio:** muestra cada paso. **Solución:** tienda 2,40, quedan 5,60; agregador 0,80; recibes 4,80 por agregador y 5,60 directo; la diferencia es 0,80 por venta, 40,00 en 50 ventas.

### 3. Tabla de vías

Diseña la tabla de canales de un libro que usa directo en una tienda y agregador en el resto.

**Criterio:** ninguna tienda aparece dos veces. **Pista:** incluye columna de exclusiones.

### 4. Enlaces finales

Reescribe la última página de un ebook para que no contenga enlaces a tiendas concretas.

**Criterio:** conserva una llamada útil al lector. **Pista:** tu sitio propio, si las reglas lo permiten.

### 5. Elige la vía

Para un poemario de un autor sin lectores previos, decide entre directo, agregador o ambos y justifica.

**Criterio:** menciona tiempo, comisión y alcance. **Pista:** con pocas ventas, las horas pesan más que la comisión.

### 6. Plan de salida

Escribe los pasos para retirar un libro del agregador y publicarlo directo.

**Criterio:** incluye confirmar la retirada antes de subir. **Pista:** reseñas, fichas y enlaces.

Antes de entregar, haz que otra persona abra tu EPUB sin explicaciones, vaya al tercer capítulo desde el índice, aumente la letra y te diga qué le molesta. Si encuentra algo que tus herramientas no vieron, anótalo en el informe con la misma disciplina que los demás defectos. Esa prueba cuesta diez minutos y suele revelar lo que el autor, de tanto mirar, ya no percibe.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Índice roto | Títulos sin estilo | Usar encabezados |
| Huecos y sangrías raras | Espacios y tabuladores | Estilos de párrafo |
| Comentarios publicados | No resolver revisiones | Limpiar el documento |
| Fichas duplicadas | Dos vías a la misma tienda | Excluir y tabla de canales |
| Aprobar sin abrir | Confiar en la conversión | Revisar siempre |
| Rechazo por enlaces | Enlaces a otras tiendas | Preparar versión sin ellos |
| Incumplir exclusividad | No revisar acuerdos | Inventario antes de activar |

El más grave es aprobar sin abrir: replica el defecto en todas las tiendas a la vez. El más fácil de prevenir es la publicación de comentarios internos, que suele costar muy caro en reputación.

## Autoevaluación

**1. ¿Qué es lo que un agregador no hace por ti?**

<details><summary>Respuesta</summary>

No asegura la calidad del libro ni su difusión, no corrige el texto y no revisa que la conversión sea legible para tus lectores.

</details>

**2. ¿Por qué la conversión depende de los estilos?**

<details><summary>Respuesta</summary>

Porque el programa identifica títulos, párrafos y separadores por sus marcas. Si todo es formato manual, no puede reconstruir la estructura.

</details>

**3. ¿Cuándo conviene subir un EPUB propio?**

<details><summary>Respuesta</summary>

Cuando la conversión automática no respeta piezas complejas o quieres coherencia con versiones que ya validaste.

</details>

**4. ¿Qué riesgo tiene activar en el agregador una tienda donde publicas directo?**

<details><summary>Respuesta</summary>

Crear dos fichas o envíos del mismo libro, con precios y datos distintos, que la tienda puede rechazar o eliminar.

</details>

**5. ¿Por qué 10 % de comisión no basta para decidir?**

<details><summary>Respuesta</summary>

Porque importan las ventas adicionales en tiendas a las que no llegarías, las horas que ahorras y las funciones que pierdes.

</details>

**6. ¿Qué comprobarías antes de retirar un libro del agregador?**

<details><summary>Respuesta</summary>

Que tienes los archivos, cómo afectará a fichas y reseñas, cuánto tarda la retirada y cómo cobrar lo pendiente.

</details>

**7. ¿Qué revisarías en la última página de un ebook?**

<details><summary>Respuesta</summary>

Que no tenga enlaces prohibidos por alguna tienda, que los datos sean correctos y que la llamada al lector funcione en todas las vías.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Agregador | aggregator | Intermediario que distribuye un libro a varias tiendas. |
| Conversión | conversion | Transformación de un documento a otro formato. |
| Estilo | style | Conjunto de formato con nombre que marca la función de un texto. |
| Comisión | commission | Parte de la venta que retiene un intermediario. |
| Canal | channel | Tienda, servicio o vía por donde se vende o presta el libro. |
| Portabilidad | portability | Posibilidad de llevar archivos y datos a otro proveedor. |
| Préstamo digital | library lending | Acceso a un ebook a través de una biblioteca. |
| Ficha duplicada | duplicate listing | Dos registros del mismo producto en una tienda. |

## Evidencia y criterio de aceptación

El artefacto es el informe de prueba de conversión con revisión del EPUB generado.

Lista de verificación:

- Documento de partida y versión corregida conservados.
- EPUB de ambas conversiones abierto en al menos dos entornos.
- Defectos con ubicación, causa y gravedad.
- Decisión sobre conversión o EPUB propio.
- Tabla de canales sin duplicados y con exclusiones.
- Condiciones del servicio anotadas con fecha.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Revisión | Sin abrir | Cuatro capas | Incluye aparatos y ayudas |
| Causas | Solo síntomas | Causa por defecto | Corrige en la fuente y repite |
| Decisión | «Usaré el servicio» | Con criterios | Con cuentas y plan de salida |

## Límites

Esta clase no reproduce la interfaz, las tiendas, las comisiones ni las condiciones de ningún agregador, que cambian. Tampoco enseña a construir un EPUB a mano; para eso está Digital publishing, EPUB y accesibilidad. No es asesoría legal ni fiscal.

Las convenciones varían: en algunos mercados la venta de ebooks se concentra en pocas tiendas y en otros hay librerías digitales locales a las que un agregador puede no llegar. Sobre ética: no uses un agregador para publicar el mismo texto varias veces con títulos distintos. Sobre derechos: comprueba que puedes distribuir cada imagen y texto en los territorios que marques. Sobre accesibilidad: revisa la estructura y los textos alternativos; la conversión automática no los inventa bien. Sobre inteligencia artificial: algunos servicios ofrecen ayudas automáticas; revisa lo que produzcan y declara su uso según las reglas vigentes.

### ¿Puedo usar Draft2Digital para convertir y publicar en otro sitio?

Depende de los términos del servicio sobre el archivo generado. Léelos antes; no des por hecho que puedes usarlo libremente.

### ¿Qué pasa si cambio la portada?

Súbela en el panel, revisa que el archivo interior no tenga la antigua incrustada y comprueba después cada tienda, porque la actualización no llega a todas a la vez. Guarda ambas versiones y anota la fecha del cambio.

### ¿Conviene un solo ISBN para directo y agregador?

Si es el mismo producto, usar tu ISBN propio en ambas vías mantiene la coherencia, siempre que las condiciones lo permitan y no envíes dos veces a la misma tienda. Si usas el gratuito de un servicio, limítalo a ese servicio.

### ¿Un agregador reemplaza mi sitio de autor?

No. Puede ofrecer enlaces que agrupen tiendas, pero tu sitio y tu relación con los lectores siguen siendo tuyos.

## Fuentes

- Draft2Digital, centro de ayuda y términos oficiales. Qué respalda: conversión, distribución, comisiones y condiciones del servicio (oficial; verificada: https://draft2digital.com/faq/ , https://draft2digital.com/terms-of-service/; consultada el 2026-12-25; términos vigentes desde el 14 de abril de 2026).
- Smashwords, información oficial sobre su integración con Draft2Digital. Qué respalda: la relación entre ambos servicios (verificada: https://www.smashwords.com/about; consultada el 2026-12-25).
- W3C, especificación EPUB 3. Qué respalda: la estructura que debe tener el archivo generado (oficial; verificada: https://www.w3.org/TR/epub-33/; consultada el 2026-12-25).
- EPUBCheck, proyecto del W3C. Qué respalda: la validación técnica del EPUB (oficial; verificada: https://www.w3.org/publishing/epubcheck/; consultada el 2026-12-25).
- Alliance of Independent Authors, guías sobre agregadores. Qué respalda: criterios que usan autores independientes (ficha confirmada: https://www.allianceindependentauthors.org/; consultada el 2026-12-25; contenido no consultado).

## Conexiones y siguiente paso

Esta clase se apoya en EPUB, PDF y archivos y en Metadatos y descubribilidad, se contrasta con KDP Select y exclusividad y se amplía en Smashwords, Streetlib y otros agregadores y en Distribución multicanal.

El siguiente paso es Apple Books, Kobo y Google Play Books: las tiendas donde también puedes publicar directo, y los criterios para decidir cuándo vale la pena.

---

<div align="center">

**[← Clase 24.11](../../24/11/README.md) · [📘 Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.13 →](../../24/13/README.md)**

[⏮ Bloque 23](../../../partes/23-premios-literarios-certamenes-internacionales-y-oportunidade.md) · [Bloque 25 ⏭](../../../partes/25-software-y-produccion-editorial.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
