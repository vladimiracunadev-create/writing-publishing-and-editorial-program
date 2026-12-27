<div align="center">

# 📗 Clase 21.17 — Responsable de metadatos

**Bloque 21 · Editorial tradicional y cargos · clase 17 de 28**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 21.16](../../21/16/README.md) · [📘 Bloque 21](../../../partes/21-editorial-tradicional-y-cargos.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 21.18 →](../../21/18/README.md)**

[⏮ Bloque 20](../../../partes/20-construccion-integral-de-un-libro.md) · [Bloque 22 ⏭](../../../partes/22-autor-profesional-y-negocio.md)

</div>

---

**Roles que más usan esta parte:** [Editor/a de adquisiciones](../../../roles/editor-adquisiciones.md) · [Lector/a editorial y dictaminador/a](../../../roles/lector-editorial-dictaminador.md) · [Editor/a de colección o serie](../../../roles/editor-coleccion.md) · [Editor/a de revista y publicaciones seriadas](../../../roles/editor-revista.md) · [Gerente / director/a editorial](../../../roles/gerente-editorial.md) · [Publisher y fundador/a de microeditorial](../../../roles/publisher-microeditor.md)

## Antes de empezar

En las últimas clases has visto que ventas, prensa y comunidad dependen de que la información sobre un libro sea correcta. La librería pide lo que encuentra bien descrito, el periodista copia la fecha de la ficha y el lector pregunta lo que no aparece. La persona responsable de metadatos se ocupa de que esa información exista, sea coherente y llegue a donde tiene que llegar.

El caso conductor es ficticio. Ana Lucía Roldán acaba de asumir los metadatos de Ediciones Brújula, inventada, con un catálogo de ciento ochenta títulos. Su primer encargo es averiguar por qué *El huerto en el balcón* aparece en una tienda como dos libros distintos, en otra con la cubierta de una edición anterior y en una tercera clasificado como novela. El libro es un manual de cultivo en espacios pequeños, con edición en rústica, edición digital y una segunda edición revisada.

Vas a producir un archivo llamado `hoja-metadatos.md` con los metadatos de un título, validados contra la fuente oficial del libro: su cubierta, portada, página de créditos y contenido. Usa un libro real que tengas delante o uno inventado con esas páginas redactadas por ti.

Los sistemas, las listas de materias y los requisitos de cada canal se actualizan. Verifica la versión vigente antes de aplicarlos.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar qué son los metadatos, para qué sirven y quién decide cada dato.
2. Distinguir obra, edición, formato y ejemplar, y asignar identificadores con criterio.
3. Completar una ficha con datos descriptivos, comerciales y técnicos coherentes.
4. Elegir materias y palabras clave que describan el libro sin engañar.
5. Validar una ficha contra el libro y detectar discrepancias entre canales.
6. Organizar la actualización, el envío y el registro de cambios.

## Por qué importa

Quien busca un libro casi nunca puede abrir todos los libros. Busca en catálogos, tiendas y bibliotecas, y esas búsquedas se resuelven con datos sobre los libros. Un título mal descrito existe, pero no aparece, o aparece ante la persona equivocada.

Los errores además se propagan. Un dato cargado una vez se copia a distribuidoras, tiendas, agregadores y bases de datos ajenas, a veces con reglas propias sobre cuál fuente prevalece. Corregirlo en un sitio no garantiza que se corrija en los demás. Por eso cuesta mucho menos hacerlo bien al principio que perseguirlo después.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Fuente maestra | Un solo registro del que salen todos los envíos | Evita versiones que compiten |
| Identificadores | Códigos únicos para productos, obras y personas | Permiten no confundir lo parecido |
| Materias | Clasificación con un vocabulario común | Sitúan el libro junto a sus semejantes |
| Validación | Reglas de formato y cotejo con el libro | Detecta errores antes de difundirlos |
| Actualización | Cambios con fecha, motivo y reenvío | Mantiene la ficha fiel en el tiempo |

## La idea, paso a paso

### Qué son los metadatos

**Metadatos** son datos que describen otra cosa. En un libro, incluyen el título, la autoría, el identificador, el formato, el precio, la fecha, la descripción, las materias, la cubierta y muchos más. No son el contenido, pero deciden cómo se encuentra, se compra, se cataloga y se cita.

Conviene distinguir para qué sirve cada grupo. Los **descriptivos** permiten saber qué es el libro: título, subtítulo, contribuciones, resumen, materias, idioma. Los **comerciales** permiten venderlo: precio, disponibilidad, territorio, fecha de publicación, condiciones. Los **técnicos** describen el objeto o archivo: medidas, páginas, peso, formato, características de accesibilidad. Los **administrativos** ayudan a gestionarlo: derechos, versiones, quién cambió qué.

### Qué hace la persona responsable

No inventa los datos. Los recoge de quien decide cada uno, los ordena, los comprueba, los envía y los mantiene. El título lo deciden edición y autor; el precio, dirección y ventas; la fecha, producción; los territorios, derechos; la descripción suele redactarse entre edición y marketing.

Su responsabilidad es la coherencia. Cuando dos departamentos entregan datos distintos, no elige en silencio: pregunta a quien decide, anota la respuesta y actualiza la fuente. En casas pequeñas esta función la cumple alguien de producción, ventas o edición durante unas horas; aun así necesita reglas escritas.

### La fuente maestra

La **fuente maestra** es el registro que la casa considera correcto y del que salen todos los envíos. Puede ser un programa de gestión editorial o una hoja bien diseñada. Lo importante es que sea una, que cada campo tenga un responsable y que nadie corrija en un destino sin corregir en el origen.

El síntoma de que no existe es la frase «el dato bueno es el del último correo». Cuando cada persona guarda su versión, cada envío puede deshacer una corrección anterior.

### Obra, edición, formato y ejemplar

Gran parte de los errores nace de confundir estos niveles.

![Capas anidadas que distinguen la obra intelectual, sus ediciones en formatos concretos y cada ejemplar físico o archivo](../../../assets/diagramas/clases/21-17-2.svg)

La figura muestra que una obra puede tener varias manifestaciones y cada una, muchos ejemplares. La conclusión es que la ficha comercial se hace para un producto concreto, mientras que las relaciones entre productos se declaran aparte. Los límites entre nueva edición y reimpresión no son siempre obvios: un cambio de contenido sustancial o de formato suele pedir identificador nuevo, y una corrección de erratas en una reimpresión no, pero conviene seguir las indicaciones de la agencia que asigna los códigos.

En el caso de *El huerto en el balcón*, la rústica de la primera edición, la versión digital y la segunda edición revisada son tres productos. La obra es la misma. Si los tres comparten identificador, las tiendas los mezclan; si no se declara que están relacionados, parecen libros sin parentesco.

### Identificadores

Un **identificador** es un código que distingue algo sin ambigüedad. El **ISBN** identifica un producto editorial concreto: una edición en un formato determinado de un título. Lo asigna la agencia correspondiente a cada país o región, con sus condiciones y tarifas, que hay que consultar. El ISBN no protege la obra ni acredita la autoría.

El **código de barras** es la representación gráfica que permite leer un número en la caja; en los libros suele codificar el ISBN. Las publicaciones seriadas, como revistas, usan el **ISSN**. Los artículos, capítulos y otros objetos digitales pueden tener un **DOI**. Para distinguir a personas u organizaciones con nombres parecidos existen identificadores como el **ISNI** y, en el ámbito académico, **ORCID**.

Ninguno sustituye a los demás porque identifican cosas distintas. Antes de asignar uno, pregunta qué exactamente quieres distinguir. Un error típico es reutilizar el ISBN de un título agotado para otro libro: el número queda asociado para siempre a la ficha antigua en muchas bases de datos.

### Título, contribuciones y descripción

El **título** y el **subtítulo** se escriben como aparecen en la portada del libro, en sus campos respectivos. Meter el subtítulo, la serie o frases promocionales dentro del título rompe las búsquedas y, en muchos canales, incumple sus normas. La **colección** y el número van en sus propios campos.

Las **contribuciones** se declaran con nombre y función: autor, traductor, ilustrador, editor literario, prologuista. El orden importa y suele reflejar lo pactado. El nombre se escribe siempre igual; «A. L. Vega» y «Ana Lucía Vega» pueden terminar como dos personas. La traductora que no figura en la ficha desaparece del catálogo, con perjuicio para su trabajo y para quien la busca.

La **descripción** es la prosa con la que alguien decide. Dice qué es el libro, para quién y qué ofrece, sin suponer que el lector ya lo conoce. No debe prometer lo que no está ni acumular términos para engañar a un buscador. Las primeras frases importan porque muchas pantallas recortan el resto. Las opiniones citadas requieren fuente y permiso según el caso.

### Materias y palabras clave

Las **materias** son categorías de un esquema compartido. Entre los usados en el mercado del libro están **Thema**, un esquema internacional mantenido por EDItEUR, y **BISAC**, de la organización estadounidense BISG. Las bibliotecas usan sus propios sistemas de clasificación y de encabezamientos. Cada canal puede pedir uno u otro.

Elegir bien consiste en ser específico sin salirse de la verdad. Se asigna primero la categoría que mejor describe el núcleo y después las complementarias. Una categoría demasiado general pierde el libro entre miles; una elegida por tener menos competencia, aunque no corresponda, decepciona a quien llega y puede incumplir las reglas de la tienda.

Las **palabras clave** recogen cómo buscaría una persona: sinónimos, problemas, lugares, públicos. Para el manual del huerto: cultivo en macetas, huerto urbano, hortalizas en terraza. No se incluyen nombres de otros autores ni títulos ajenos para aprovechar su fama, ni adjetivos como «mejor».

![Comparación entre materias de una clasificación normalizada, palabras clave libres y descripción en prosa según su uso](../../../assets/diagramas/clases/21-17-3.svg)

La comparación indica que los tres elementos se complementan: la materia ordena, la palabra clave encuentra y la descripción convence o descarta. No son intercambiables. Repetir las materias como palabras clave desaprovecha el espacio, y una lista de términos dentro de la descripción la vuelve ilegible.

### Datos comerciales

El **precio** se declara con su moneda y con la indicación de si incluye impuestos, por territorio cuando corresponda. La **fecha de publicación** es la fecha a partir de la cual se puede vender, distinta de la de impresión o de la de llegada al almacén. La **disponibilidad** dice si se puede pedir, si está agotado temporalmente, si se ha descatalogado. Los **territorios** indican dónde puede venderse, según los derechos que la casa tenga.

Son los datos que más cambian y los que más daño hacen cuando se quedan viejos. Un libro agotado que figura como disponible genera pedidos que no se sirven; un retraso no comunicado hace que la librería prometa a un cliente una fecha falsa.

### Características físicas, digitales y de accesibilidad

Para impresos: formato de encuadernación, medidas, número de páginas y peso, que afectan el almacén y el envío. Para digitales: tipo de archivo, tamaño, protecciones y, cada vez más, las características de accesibilidad, como navegación por estructura, texto alternativo en imágenes o posibilidad de ajustar la letra. Se declara solo lo comprobado. Anunciar un libro como accesible sin haberlo verificado perjudica precisamente a quien confía en ese dato. Algunas jurisdicciones exigen requisitos e información concretos; hay que consultarlos.

### La cubierta como dato

La imagen de cubierta acompaña la ficha y debe corresponder a la edición exacta que se vende. Se envía en las medidas y formato que pida cada destino, sin bordes ni etiquetas promocionales salvo que se permitan. Cuando la cubierta cambia antes de publicar, hay que reemplazarla en todos los sitios, y conviene que el nombre del archivo incluya el identificador para no confundir versiones.

### Intercambiar datos: ONIX

Para enviar metadatos entre empresas existe **ONIX for Books**, un estándar en formato XML mantenido por EDItEUR, que define campos y listas de códigos. Permite que el mismo mensaje se entienda en sistemas distintos. No obliga a escribirlo a mano: los programas de gestión lo generan. Una casa pequeña puede usar la hoja de cálculo que acepte su distribuidora, pero la lógica es la misma: campos definidos y valores controlados.

El estándar garantiza la forma, no la verdad. Un mensaje puede ser válido y decir que un manual de cultivo es una novela.

### Validar

Validar tiene dos niveles. El primero es **formal**: campos obligatorios completos, identificador bien construido, fecha en el formato pedido, precio numérico, códigos que existen en la lista vigente. Muchas herramientas lo hacen solas. El segundo es de **verdad**: cotejar con el libro y con los documentos internos. ¿El título coincide con la portada? ¿Los nombres están como en créditos? ¿El número de páginas es el definitivo o una estimación hecha meses antes?

El ISBN de trece cifras tiene un dígito de control calculable: se suman las doce primeras multiplicando de forma alterna por uno y por tres, se toma el resto de dividir entre diez, se resta de diez y, si da diez, el dígito es cero. Comprobarlo detecta muchos errores de tecleo, no que el número sea el que corresponde a ese libro.

### Valores controlados y texto libre

Algunos campos admiten cualquier texto y otros solo valores de una lista. La diferencia importa mucho más de lo que parece. Si el formato se escribe libremente, el mismo libro acabará como «rústica», «tapa blanda», «paperback» y «rúst.», y ningún filtro podrá reunir esas cuatro grafías. Si se elige de una lista, cada valor significa siempre lo mismo y se puede traducir a los códigos de cada canal.

La casa define sus listas para formato, función de cada contribución, estado de disponibilidad, idioma, moneda y estado de la ficha, y las hace corresponder con las que piden sus destinos. Esa correspondencia se documenta: qué valor interno equivale a qué código externo. Cuando un canal no tiene un equivalente exacto, se elige el más cercano y se anota lo que se pierde.

Conviene también escribir las convenciones del texto libre. Cómo se ponen las mayúsculas en los títulos en el idioma de la obra, cómo se escriben los nombres con partículas, qué se hace con los seudónimos, cómo se indica una edición revisada. Sin esas reglas, cada persona decide de nuevo cada vez y la incoherencia crece con el catálogo.

El vacío es un caso particular. No es lo mismo «no tiene» que «no se sabe» ni que «no se ha rellenado». Un libro sin ilustraciones y un libro cuyo número de ilustraciones nadie contó no deben verse iguales. Y ningún sistema debería sustituir un vacío por un valor por defecto sin avisar, que es exactamente lo que convirtió el manual del huerto en una novela.

### Autoridad de nombres

Las bibliotecas resuelven desde hace mucho un problema que las editoriales también tienen: la misma persona aparece escrita de varias maneras y dos personas distintas comparten nombre. La solución se llama **control de autoridades**. Se elige una forma preferida para cada nombre, se registran las variantes que remiten a ella y se guarda lo que permite distinguirla, como un identificador, el año de nacimiento cuando sea pertinente y lícito, o las obras conocidas.

Una editorial pequeña puede hacerlo con una hoja de personas vinculada a la de productos. Cada contribución apunta a una fila de esa hoja en lugar de reescribir el nombre. Así, corregir una tilde o cambiar un nombre artístico se hace una vez. Los cambios de nombre por identidad personal requieren especial cuidado: se habla con la persona, se hace lo que pide dentro de lo posible, se actualizan los destinos y no se expone el nombre anterior sin necesidad.

### Los destinos no son iguales

Una misma ficha viaja a lugares con intereses distintos. La distribuidora necesita datos para servir y facturar. La tienda en línea quiere una descripción y una cubierta que ayuden a decidir. La biblioteca se fija en la descripción bibliográfica y en la autoridad de los nombres, y suele crear sus propios registros en formatos como **MARC**. Los depósitos y catálogos nacionales tienen sus requisitos. Un repositorio académico puede usar esquemas como **Dublin Core**.

No hay que enviar todo a todos ni suponer que el destino mostrará lo que recibe. Algunos recortan la descripción, otros combinan datos de varias fuentes o conservan el primero que llegó. Saberlo permite decidir dónde insistir. Cuando una tienda ignora las actualizaciones, la solución no es cambiar la fuente maestra para complacerla, sino averiguar su procedimiento de corrección y usarlo.

Para cada destino conviene una ficha de una página: qué se envía, por qué vía, cada cuánto, cuánto tarda en aplicarse según la experiencia, qué campos ignora y a quién se escribe cuando falla. Es el documento que más agradece quien llega al puesto.

### Priorizar la limpieza de un catálogo heredado

Ciento ochenta títulos no se revisan en una tarde. Ana Lucía exporta la hoja y cuenta vacíos por campo: cuántas fichas sin descripción, sin materia, con la materia genérica, sin contribuciones completas. Después cruza ese resultado con dos datos de ventas y almacén: qué títulos tienen existencias y cuáles se han pedido en el último año.

El orden que propone es este: primero, errores que impiden comprar, como precio o disponibilidad equivocados; segundo, errores que confunden productos, como identificadores compartidos; tercero, errores que ocultan o falsean, como materias incorrectas y créditos ausentes; al final, mejoras, como descripciones más claras. Arreglar veinte fichas bien cada semana, con comprobación, termina el trabajo en nueve semanas. Retocar las ciento ochenta a la vez y sin comprobar puede introducir errores nuevos en todas.

Antes de cualquier carga masiva se guarda una copia de la versión anterior y se prueba con cinco registros. Una carga sin copia es la forma más rápida de convertir un problema pequeño en uno de catálogo entero.

### Cuándo y cómo actualizar

La ficha empieza antes de que el libro exista, porque librerías y tiendas necesitan anunciarlo. Esa primera versión contiene estimaciones. Se revisa en momentos fijos: al anunciar, al cerrar la cubierta, al cerrar la maqueta, al recibir los primeros ejemplares y después cuando cambie algo, como un premio comprobado, una reimpresión, un precio o el descatalogado.

![Recorrido de los metadatos en seis pasos desde la fuente interna, pasando por la validación y el envío, hasta la comprobación en el destino](../../../assets/diagramas/clases/21-17-1.svg)

El flujo termina en el destino, no en el envío. Es la parte que más se omite: que un archivo haya salido no significa que la tienda lo haya aplicado. El ciclo tiene un límite práctico, porque no se pueden revisar ciento ochenta títulos en todos los canales cada semana. Se priorizan novedades, superventas, cambios recientes y una muestra rotatoria del fondo.

Cada cambio se registra con fecha, campo, valor anterior, valor nuevo, motivo y quién lo pidió. Sin ese registro, una discrepancia se convierte en una discusión de memorias.

### Quién puede cambiar qué

Una fuente maestra abierta a todos sin reglas deja de ser maestra en pocas semanas. Conviene decidir, campo por campo, quién propone, quién aprueba y quién escribe. Marketing puede proponer una descripción nueva, edición comprueba que no prometa lo que el libro no tiene y metadatos la incorpora. El precio solo cambia con la decisión de quien responde de él, aunque un comercial pida otra cosa por teléfono.

No se trata de burocracia. Son dos minutos que evitan que un dato se modifique por una impresión y se propague a todos los canales. Para las urgencias, como un libro que figura a un precio equivocado, se prevé una vía rápida: corrige quien esté de turno, avisa a la persona responsable y lo registra ese mismo día.

### Enriquecer el fondo

Los libros antiguos suelen tener fichas pobres: sin descripción, con una sola categoría o con la cubierta en baja calidad. Mejorarlas cuesta poco comparado con lanzar un libro nuevo y puede devolverles visibilidad, sin que se pueda prometer un efecto en ventas. Se hace por tandas, empezando por los títulos con existencias y con un tema que se busque.

## Ejemplo guiado

Ana Lucía investiga *El huerto en el balcón*. Todos los datos son ficticios; los ISBN se sustituyen por letras para no usar números que puedan pertenecer a libros reales.

**Paso 1: reunir los objetos.** Consigue un ejemplar de cada edición y abre el archivo digital. Lee portada y créditos.

**Paso 2: hacer inventario de productos.**

| Producto | Identificador | Estado real |
| --- | --- | --- |
| Primera edición, rústica | ISBN A | Agotada |
| Edición digital de la primera | ISBN A | En venta |
| Segunda edición revisada, rústica | ISBN B | En venta |

Encuentra el primer fallo: el archivo digital usa el mismo identificador que la rústica.

**Paso 3: mirar los destinos.** Anota en una tabla qué ve en cada uno. En la tienda primera, la digital y la rústica aparecen mezcladas y la reseña sobre el archivo se muestra en el impreso. En la segunda, la ficha del ISBN B conserva la cubierta antigua. En la tercera, la categoría principal es ficción.

**Paso 4: buscar el origen.** Revisa los envíos. La categoría de ficción venía de una carga masiva antigua en la que un campo vacío tomó un valor por defecto. La cubierta antigua se envió porque el archivo se llamaba `huerto_cubierta.jpg` y había dos.

**Paso 5: corregir la fuente.** Pide un identificador propio para la edición digital. Cambia la materia principal a jardinería y horticultura, con el código que corresponda en la versión vigente del esquema, y lo comprueba en la lista oficial en lugar de copiarlo de memoria. Renombra las cubiertas con el identificador. Declara la relación entre los tres productos y marca la primera edición como sustituida.

La descripción también cambia. Antes:

> Un libro maravilloso sobre plantas que no te puedes perder. Huerto, balcón, jardín, verduras, ecología, recetas.

Después:

> Manual para cultivar hortalizas en balcones y terrazas pequeñas: cómo elegir recipientes, preparar el sustrato, decidir qué sembrar según la luz y resolver los problemas más comunes. Segunda edición revisada, con un capítulo nuevo sobre riego.

La versión nueva quita «recetas», porque el libro no tiene ninguna.

**Paso 6: enviar y comprobar.** Envía las tres fichas, anota la fecha y agenda revisión a la semana. En una de las tiendas la fusión de ediciones no se deshace sola: abre una solicitud con las pruebas, que son las páginas de créditos y la tabla de productos. Registra el número de la solicitud y la fecha en que volverá a mirar.

**Paso 7: prevenir.** Añade tres reglas: ningún formato se publica sin identificador propio; las cubiertas llevan identificador en el nombre; ningún campo de materia se envía vacío.

### Segundo caso: una antología con muchas manos

Brújula prepara una antología de doce relatos de varios autores, con una compiladora y dos traductoras. La primera ficha dice «Varios autores». Es cómodo y deja sin rastro a quienes escribieron y tradujeron.

Ana Lucía pregunta a derechos cómo deben figurar y qué permiten los contratos. Declara a la compiladora como responsable de la selección, a las traductoras con su función y a los autores en el orden del índice, hasta donde los sistemas lo admitan. Incluye los nombres en la descripción para que sean buscables. Comprueba la grafía de cada uno, con sus tildes, contra los contratos y la maqueta. Un apellido pierde la tilde en el sistema de un canal que no admite ciertos caracteres: lo anota como limitación del destino, no lo «corrige» en la fuente maestra.

### Tercer caso: un anuncio antes de que el libro exista

Brújula quiere abrir la reserva de *Compostar en casa* cinco meses antes de publicarlo. La maqueta no existe y la cubierta es provisional. Ventas pide la ficha esta semana.

Ana Lucía no espera a tenerlo todo, porque sin ficha no hay reserva, ni rellena lo que ignora como si lo supiera. Separa tres grupos. Lo decidido: título, autora, formato, identificador, precio y fecha prevista. Lo estimado: número de páginas y peso, que marca como tales en la fuente y revisará al cerrar la maqueta. Lo que falta: índice definitivo e interior de muestra, que deja sin enviar.

La cubierta provisional plantea una duda. Si se envía, algunos canales la conservarán aunque luego se sustituya. Decide con ventas y diseño enviarla solo cuando el título y el diseño principal estén aprobados, y programa tres controles de reemplazo: al entrar la definitiva, a las dos semanas y al recibir ejemplares.

Cuando en marzo la autora propone cambiar el subtítulo, Ana Lucía muestra qué implica: la ficha ya circula, hay reservas asociadas y el texto está en el archivo de la cubierta. El cambio es posible antes de imprimir, pero exige actualizar y comprobar cada destino. Con esa información, dirección decide. La función de metadatos no prohíbe: hace visible el coste.

## Práctica

**Materiales:** un libro impreso o digital, acceso a la búsqueda de una tienda y de un catálogo de biblioteca, y una hoja de cálculo.

**Tiempo orientativo:** dos horas y media.

1. **Leer la fuente** (20 minutos): copia de portada y créditos título, subtítulo, contribuciones, sello, colección, edición, identificador y año.
2. **Completar la ficha** (35 minutos): añade descriptivos, comerciales y técnicos. Marca cada campo como comprobado, estimado o desconocido.
3. **Materias y palabras** (30 minutos): consulta la versión vigente de un esquema, elige una principal y dos complementarias y justifica. Añade diez palabras o expresiones de búsqueda.
4. **Contraste** (30 minutos): compara tu ficha con lo que muestran dos destinos y anota las diferencias, sin suponer quién tiene razón.
5. **Plan de corrección** (20 minutos): origen probable de cada diferencia, acción y fecha de comprobación.
6. **Prueba** (15 minutos): pide a alguien que, leyendo solo la descripción, diga para quién es el libro.

Entregables: `hoja-metadatos.md` y `discrepancias.csv`.

## Ejercicios

**1. ¿Cuántos identificadores?** Una novela sale en tapa dura, rústica, libro electrónico en un tipo de archivo y audiolibro descargable, y se reimprime la rústica corrigiendo dos erratas.
*Criterio de aceptación:* dices cuántos productos hay y por qué la reimpresión no añade uno.
*Solución comentada:* cuatro productos; distintos archivos o distribuciones separadas pueden pedir más, según las indicaciones de la agencia.

**2. Título limpio.** Corrige el campo «LA SAL DEL TIEMPO (Colección Orilla 3) ¡La novela del año! Edición especial».
*Criterio de aceptación:* cada elemento va en su campo y desaparece lo promocional.

**3. Materias.** Para un libro inventado de memorias de una cocinera, argumenta la categoría principal.
*Criterio de aceptación:* distingue memorias de recetario según lo que el libro contiene.
*Pista:* mira qué proporción de páginas ocupa cada cosa.

**4. Dígito de control.** Calcula el último dígito para las doce cifras 978123456789.
*Criterio de aceptación:* muestras la suma.
*Solución comentada:* posiciones impares: 9+8+2+4+6+8 = 37; pares multiplicadas por tres: (7+1+3+5+7+9)×3 = 96; total 133; resto 3; dígito 7. El número resultante es solo un ejercicio aritmético.

**5. Retraso.** La imprenta mueve la publicación tres semanas. Lista qué campos y destinos actualizas y a quién avisas.
*Criterio de aceptación:* incluye ventas, prensa y comunidad además de la ficha.

**6. Regla preventiva.** Escribe tres reglas de validación que habrían evitado un error que hayas visto.
*Criterio de aceptación:* cada regla se puede comprobar con un sí o un no.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Dos fichas del mismo producto | Alta duplicada o grafías distintas | Una fuente y nombres normalizados |
| Ediciones mezcladas | Identificador compartido | Uno por producto y relaciones declaradas |
| Corrección que se deshace | Se arregló en el destino y no en el origen | Cambiar la fuente y reenviar |
| Libro en la estantería equivocada | Materia genérica o por defecto | Elegir con el libro delante |
| Traductora invisible | Campo de contribuciones incompleto | Exigir todas las funciones antes de publicar |
| Precio o fecha viejos | Sin revisión programada | Puntos de control y registro de cambios |

El error más caro es asignar mal el identificador, porque se incrusta en el código de barras, en los sistemas ajenos y en los pedidos. El más frecuente es dar por bueno lo enviado sin mirar lo publicado.

## Autoevaluación

1. ¿Qué identifica un ISBN?

<details><summary>Respuesta</summary>

Un producto concreto: una edición en un formato determinado. No la obra en abstracto ni un ejemplar, y no otorga derechos.

</details>

2. ¿Quién decide el precio que figura en la ficha?

<details><summary>Respuesta</summary>

Quien tenga esa responsabilidad en la casa, normalmente dirección y ventas. Metadatos lo registra, comprueba y difunde.

</details>

3. ¿Por qué no basta que un mensaje ONIX sea válido?

<details><summary>Respuesta</summary>

Porque la validez se refiere a la estructura y a los códigos admitidos, no a que los datos describan de verdad el libro.

</details>

4. ¿Qué diferencia hay entre materia y palabra clave?

<details><summary>Respuesta</summary>

La materia pertenece a un esquema controlado y sirve para clasificar; la palabra clave es libre y recoge formas de buscar.

</details>

5. Un canal muestra un dato erróneo que ya corregiste en la fuente. ¿Qué haces?

<details><summary>Respuesta</summary>

Comprobar que el envío salió y se aceptó, reenviar o abrir solicitud con pruebas, anotar la fecha y volver a mirar.

</details>

6. ¿Se puede poner en las palabras clave el nombre de un autor famoso parecido?

<details><summary>Respuesta</summary>

No conviene: induce a error y muchas plataformas lo prohíben. Verifica sus normas vigentes.

</details>

7. ¿Por qué marcar un campo como estimado?

<details><summary>Respuesta</summary>

Para revisarlo cuando haya dato definitivo, por ejemplo el número de páginas tras cerrar la maqueta.

</details>

8. ¿Qué información de accesibilidad se declara?

<details><summary>Respuesta</summary>

Solo la comprobada en el producto concreto, con el vocabulario que use el canal o el estándar.

</details>

9. ¿Qué diferencia hay entre un campo vacío, uno desconocido y uno que no aplica?

<details><summary>Respuesta</summary>

Vacío es que nadie lo ha rellenado; desconocido, que se ha buscado y no se sabe aún; no aplica, que el libro carece de eso. Si se confunden, los sistemas pueden inventar un valor por defecto o alguien puede dar por comprobado lo que no lo está.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Metadatos | metadata | Datos que describen un recurso |
| Fuente maestra | master record | Registro interno del que salen los envíos |
| ISBN | International Standard Book Number | Identificador de un producto editorial |
| ISSN | International Standard Serial Number | Identificador de publicaciones seriadas |
| DOI | Digital Object Identifier | Identificador persistente de objetos |
| Materia | subject category | Categoría de un esquema de clasificación |
| Palabra clave | keyword | Término libre de búsqueda |
| ONIX | ONIX for Books | Estándar para intercambiar información de producto |
| Contribución | contributor role | Persona y función en una obra |
| Disponibilidad | availability status | Situación de un producto para ser pedido |

## Evidencia y criterio de aceptación

El artefacto es `hoja-metadatos.md`, acompañado de `discrepancias.csv`. Verifica:

- [ ] Título, subtítulo y contribuciones coinciden con portada y créditos.
- [ ] Hay un identificador por producto y las relaciones están declaradas.
- [ ] La descripción dice qué es, para quién y qué ofrece.
- [ ] Las materias están comprobadas en la versión vigente del esquema.
- [ ] Cada campo indica si está comprobado, estimado o desconocido.
- [ ] Las diferencias entre destinos tienen acción y fecha.
- [ ] No hay características de accesibilidad sin verificar.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Lista de datos copiados de una tienda sin cotejo |
| Suficiente | Ficha completa y coherente con el libro |
| Sólido | Además distingue productos, justifica materias y rastrea el origen de los errores |

## Límites

Esta clase presenta la función. El bloque de metadatos, identificadores y descubribilidad trata con detalle los esquemas, los estándares y la visibilidad. Los requisitos legales de identificación, depósito, precio y accesibilidad dependen del país; no es asesoría legal. Las reglas de cada tienda cambian: verifica su vigencia.

### Preguntas frecuentes

**¿Sirve la inteligencia artificial para generar descripciones y palabras clave?** Para proponer. Puede atribuir al libro contenidos que no tiene o sugerir categorías inexistentes. Cada dato se coteja con el libro y con la lista oficial, sin subir originales inéditos a servicios no autorizados.

**¿Buenos metadatos garantizan ventas?** No. Ayudan a que quien busca algo así pueda encontrarlo; la decisión depende de muchas otras cosas.

**¿Puedo cambiar el título después de publicar?** Cambiar el título de un producto publicado suele generar confusión y puede requerir una nueva edición con identificador propio. Consulta antes a la agencia y a los canales.

En lo ético, los metadatos también representan personas y temas. Revisa que las categorías y los términos no reproduzcan etiquetas ofensivas y que nadie figure con un nombre que ya no usa sin haberlo tratado con la persona afectada.

## Fuentes

- EDItEUR, ONIX for Books, especificación y listas de códigos. Qué respalda: la estructura del intercambio de información de producto. (oficial; verificada: https://www.editeur.org/83/Overview/; consultada el 2026-12-25)
- EDItEUR, Thema: el esquema de categorías temáticas para el libro, con su documentación. Qué respalda: la clasificación por materias. (oficial; verificada: https://www.editeur.org/151/Thema/; consultada el 2026-12-25)
- Agencia Internacional del ISBN, Manual de usuarios del ISBN. Qué respalda: qué se identifica con un ISBN y cuándo asignar uno nuevo. (oficial; verificada: https://www.isbn-international.org/content/isbn-assignment; consultada el 2026-12-25)
- Book Industry Study Group, BISAC Subject Headings. Qué respalda: las materias usadas en el mercado estadounidense y otros. (sin confirmar)
- W3C, EPUB Accessibility. Qué respalda: la declaración de características accesibles en publicaciones digitales. (oficial; verificada: https://www.w3.org/TR/epub-a11y-11/; consultada el 2026-12-25)

## Conexiones y siguiente paso

Esta clase se apoya en «Responsable de ventas y distribución» y en «Community manager editorial». Continúa lo aprendido en la ficha del libro y metadatos y se profundiza en el bloque de metadatos, identificadores y descubribilidad.

Conserva además la hoja que has construido junto a las páginas del libro con las que la validaste. Si más adelante alguien pregunta por qué figura un nombre de cierta forma o por qué se eligió una categoría, podrás mostrar la prueba y la decisión sin reconstruirlas de memoria. Ese hábito de dejar rastro es el puente natural con el oficio que viene a continuación.

En la siguiente, «Bibliotecario/a editorial y documentalista», pasamos de describir para vender y encontrar a conservar para recordar: cómo una editorial archiva lo que produce.

---

<div align="center">

**[← Clase 21.16](../../21/16/README.md) · [📘 Bloque 21](../../../partes/21-editorial-tradicional-y-cargos.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 21.18 →](../../21/18/README.md)**

[⏮ Bloque 20](../../../partes/20-construccion-integral-de-un-libro.md) · [Bloque 22 ⏭](../../../partes/22-autor-profesional-y-negocio.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
