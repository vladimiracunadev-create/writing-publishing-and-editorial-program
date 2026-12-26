<div align="center">

# 📗 Clase 27.21 — Proyecto: ficha de metadatos completa multicanal

**Bloque 27 · Metadatos, identificadores y descubribilidad · clase 21 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 27.20](../../27/20/README.md) · [📘 Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 27.22 →](../../27/22/README.md)**

[⏮ Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [Bloque 28 ⏭](../../../partes/28-publicacion-cientifica-y-editorial-academica.md)

</div>

---

**Roles que más usan esta parte:** [Redactor/a y copywriter](../../../roles/redactor-copywriter.md) · [Indexador/a y documentalista](../../../roles/indexador-documentalista.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md) · [Especialista en metadatos e ONIX](../../../roles/especialista-metadatos-onix.md) · [Bibliotecario/a y catalogador/a](../../../roles/bibliotecario-catalogador.md)

## Antes de empezar

Este es el proyecto que integra el bloque. Ya sabes qué es un metadato, cómo se identifica un libro, cómo se clasifica, cómo viaja la información en ONIX, MARC y Dublin Core, cómo se escriben descripciones, qué pide cada tipo de canal, cómo se audita, cómo se declaran accesibilidad y derechos y cómo se mantiene todo a escala. Aquí no hay conceptos nuevos importantes: hay que hacerlos funcionar juntos sin que se contradigan.

El caso es inventado y lo desarrollaremos entero. La editorial Ventana Norte publicará *Cartas desde el faro*, una novela juvenil de una autora ficticia, Lucía Arbó, en tapa blanda y en EPUB. Hay que entregar a la tienda, a la distribuidora, a la biblioteca y al archivo digital propio. Lo que falta no es voluntad, es orden: el título figura de dos maneras, nadie ha medido el ejemplar y el permiso de la ilustración de cubierta está en un correo.

Vas a producir `ficha-maestra.md`, cuatro versiones por canal, un documento de mapeo y una lista de verificación firmada.

## Resultados de aprendizaje

Al terminar el proyecto podrás:

1. Construir una ficha maestra completa a partir de fuentes dispersas y distinguir lo verificado de lo pendiente.
2. Verificar identificadores y código de barras y asignar el que corresponde a cada formato.
3. Adaptar la ficha a cuatro destinos sin introducir contradicciones.
4. Documentar el mapeo y las pérdidas de cada destino.
5. Respaldar cada afirmación con una fuente localizable.
6. Revisar el conjunto con una lista de verificación y firmarlo con fecha.

El proyecto se evalúa por coherencia y respaldo, no por cantidad de campos ni por la elegancia de los textos.

## Por qué importa

En un trabajo real nadie entrega un metadato suelto. Entrega un paquete que otras personas usarán sin preguntarte, y cualquier contradicción se paga con consultas, rechazos o errores en el mercado. Integrar es la habilidad que distingue a quien conoce las piezas de quien sabe publicar.

Además, el proyecto produce algo que puedes reutilizar: una plantilla de ficha, un mapeo y una lista de comprobación que sirven para tu siguiente libro. Y deja a la vista los puntos donde tu cadena es frágil.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Ficha maestra | Un valor vigente por dato, con origen | Todo lo demás sale de ella |
| Verificación | Cálculos, mediciones y documentos | Separa hechos de suposiciones |
| Mapeo | Qué dato va a qué destino | Hace visibles las pérdidas |
| Coherencia | Los canales no se contradicen | Es el criterio de aceptación |
| Firma | Alguien responde con fecha | Cierra la versión y permite revisarla |

## La idea, paso a paso

### El encargo, leído con cuidado

El criterio de aceptación tiene tres exigencias. Ningún campo contradice a otro. El ISBN y su código de barras son válidos. Cada afirmación tiene respaldo. Léelas como preguntas que te harás al final: ¿hay dos sitios que digan cosas incompatibles?, ¿el número y las barras coinciden y el dígito es correcto?, ¿puedo señalar de dónde sale cada frase?

El encargo pide cuatro destinos: tienda, distribuidor, biblioteca y archivo digital. Cada uno tiene un propósito: vender, mover, encontrar y conservar. No necesitas acertar con los formatos de una empresa concreta; necesitas que cada versión tenga lo que su propósito exige y que esté marcado qué es supuesto.

![Secuencia de seis etapas del proyecto: reunir fuentes, fijar la ficha maestra, verificar, adaptar a cuatro canales, comparar y firmar](../../../assets/diagramas/clases/27-21-1.svg)

La secuencia ordena el trabajo en seis etapas. Sostiene que la verificación ocurre antes de adaptar, porque un error que pasa a las cuatro versiones se corrige cuatro veces. Deja de valer si se interpreta como un recorrido sin retorno: la adaptación suele revelar datos que faltan, y entonces se vuelve a la ficha maestra, se completa y se continúa.

### Reunir las fuentes

Antes de escribir un valor, haz un inventario de las fuentes: archivo final de portada e interior, maqueta física o ejemplar, contratos, permisos, presupuesto de imprenta, asignación del ISBN, decisión de precio, calendario y notas de la autora. Cada dato de la ficha apuntará a una de ellas.

Cuando dos fuentes dicen cosas distintas, no elijas en silencio. Anota el conflicto, pregunta a quien decide y registra la resolución. En el caso, la portada dice «Cartas desde el faro» y el contrato «Cartas del faro». La portada final manda sobre el título público, pero el contrato puede necesitar una adenda; eso lo decide quien firma, no quien carga fichas.

### La estructura de la ficha maestra

Organízala en bloques que ya conoces: identificación, personas, contenido, objeto, comercial, derechos, accesibilidad y gestión. El bloque de **gestión** es el que suele faltar: para cada campo, origen, estado, fecha de verificación y responsable.

**Identificación**: título, subtítulo, serie, edición, idioma, identificadores por formato. **Personas**: autoría, ilustración y otras funciones, con la forma preferida y la de ordenación. **Contenido**: descripción larga y corta, palabras clave, materias, público y edad. **Objeto**: formato, dimensiones, peso, páginas, archivo. **Comercial**: precio por territorio, moneda, fechas, estado y disponibilidad. **Derechos**: titulares, territorios, permisos y vencimientos. **Accesibilidad**: modos, funciones, riesgos y resumen.

### Cómo se escribe una entrada de la ficha

Una entrada bien escrita permite que otra persona la use sin preguntarte. Compara «peso: 310» con «peso del ejemplar: 310 g; método: maqueta en blanco pesada con balanza de cocina; estado: provisional; fecha: día de la medición; responsable: producción; revisión prevista: a la llegada de la primera tirada». La segunda es más larga y ahorra tres correos.

No todos los campos necesitan tanto detalle. Para los estables y evidentes, como el idioma, basta con el valor y la fuente. Para los cambiantes y los que se derivan de cálculo o medición, anota el método. Para los que dependen de una decisión, anota quién decidió. La regla es sencilla: cuanto más caro sea equivocarse, más contexto acompaña al dato.

Usa valores normalizados dentro de la ficha y deja la presentación para cada canal. La fecha como año, mes y día; las medidas en una sola unidad; los nombres con la forma preferida y la ordenada en campos distintos; el precio como número, con moneda e impuestos aparte. Así cada salida puede transformar el dato sin interpretar texto libre.

### Metadatos dentro de los archivos

El proyecto incluye el EPUB, y por tanto también sus metadatos internos. Comprueba que el paquete declare el identificador del EPUB, no el de la tapa, el título y la autoría iguales a la ficha, el idioma y la fecha de modificación. Incorpora las propiedades de accesibilidad que hayas inspeccionado y un aviso de derechos que coincida con los créditos. Pasa el comprobador y abre el archivo en un lector limpio.

Esta revisión se añade a la tabla de filas: una columna más, «archivo», junto a las cuatro de canales. Muchas contradicciones aparecen ahí, porque el archivo se generó antes de que la ficha maestra fijara el título definitivo. Si lo regeneras, anota la nueva versión y repite la comprobación.

La página de créditos es otra fuente y otro destino a la vez. Debe coincidir con la maestra en título, autoría, edición, año, editor e ISBN de cada formato. Si ya está impresa y contiene un error, la decisión de reimprimir o corregir en la siguiente tirada se toma aparte, y la ficha debe reflejar lo que el libro dice y señalar lo correcto.

### Los supuestos declarados

Un proyecto sobre un libro ficticio o sin canales reales está lleno de supuestos: qué pide la tienda, cómo pide las medidas la distribuidora, qué códigos usa la biblioteca. Declararlos es parte del trabajo. Haz una lista numerada en el documento de mapeo, por ejemplo: «se supone que la tienda admite una descripción corta», «se supone que la distribuidora pide precio con impuestos». Cada uno se comprueba cuando haya un destinatario real.

La diferencia entre un supuesto y un dato inventado es la etiqueta. «Peso supuesto para el ejercicio» es legítimo; «peso: 310 g» sin más, cuando nadie lo midió, no lo es. En los códigos de clasificación y de formato, si no has abierto la lista vigente, escribe el concepto en palabras y deja el código pendiente.

### Identificadores y código de barras

Asigna un ISBN distinto a cada formato. En el caso, la tapa blanda lleva 9789569990045 y el EPUB 9789569990052, ambos **ficticios**, usados solo para practicar. Comprueba el dígito de control con la regla de pesos alternos 1 y 3 sobre los doce primeros dígitos: se multiplica cada dígito por su peso, se suma, se calcula el resto de dividir entre 10 y el dígito de control es 10 menos ese resto, o 0 si el resto es 0.

Veamos el cálculo completo para la tapa blanda. Los doce primeros dígitos, en orden, son 9, 7, 8, 9, 5, 6, 9, 9, 9, 0, 0 y 4. Las posiciones impares (primera, tercera, quinta, séptima, novena y undécima) son 9, 8, 5, 9, 9 y 0, que suman 40. Las pares son 7, 9, 6, 9, 0 y 4, que suman 35 y, multiplicadas por 3, dan 105. El total es 145, el resto al dividir entre 10 es 5 y el dígito de control es 10 menos 5, es decir, 5. El número completo, 9789569990045, es coherente.

Un error muy corriente al hacerlo a mano es copiar mal la lista de posiciones pares. Si alguien suma ahí un 9 donde había un 0, obtiene un dígito de control distinto y concluye que el ISBN está mal cuando no lo está. Por eso conviene que la comprobación la haga una fórmula en la hoja, y que, si la haces a mano, repitas el cálculo antes de acusar al número. Un dígito de control correcto, además, solo dice que el número está bien formado: no dice que sea el asignado a este libro. Esa segunda comprobación se hace contra el registro de asignación.

El **código de barras** de la tapa blanda codifica el mismo número como EAN-13. Genera la imagen con una herramienta fiable, sin deformarla al colocarla, respeta la zona en blanco a los lados que la especificación exige y comprueba con un lector que lo que devuelve es el número de la ficha. Una prueba en pantalla no sustituye a la prueba impresa. El EPUB no necesita código de barras, porque no pasa por una caja.

### Descripción, materias y público

Escribe una descripción larga y una corta a partir del libro, no de otras tiendas. Cada afirmación debe poder señalarse en el texto: si dice que hay un mapa, el libro tiene un mapa. Para la materia, elige un código de cada esquema que necesites y comprueba en la lista vigente que existe. El público y el rango de edad se deciden con la autora y la editora y se declaran como lo que son, una orientación.

**Contraejemplo.** «Ideal de 8 a 14 años, ganadora de varios premios». Sin premios que la respalden, la segunda frase no puede estar; la primera debe ser una decisión editorial y no un intento de abarcar más mercado.

### Derechos y accesibilidad

Haz el inventario de componentes y permisos. La ilustración de cubierta: autorizada por correo para libro impreso y electrónico. Un correo puede ser prueba, pero conviene un documento claro con alcance, territorio y duración; si tu asesoría lo recomienda, firmadlo. Declara los territorios que permiten todos los contratos.

La accesibilidad del EPUB se inspecciona como aprendiste: índice, encabezados, texto alternativo del mapa, orden de lectura, idioma, riesgos. No declares conformidad sin evaluación completa.

### Los cuatro canales y sus necesidades

La **tienda** necesita título, autoría, descripción, categorías, palabras clave, precio, formatos, fecha e imagen. La **distribuidora** necesita identificador, medidas, peso, páginas, precio con moneda e impuestos, estado, disponibilidad, fechas y condiciones aparte. La **biblioteca** necesita título y responsabilidad tal como aparecen, edición, año, editor, lugar, extensión, ISBN, materias y resumen descriptivo, sin texto de venta. El **archivo digital** necesita un conjunto de elementos tipo Dublin Core: título, creador, fecha, tema, formato, idioma, identificador, derechos y descripción, con un enlace a la versión conservada.

![Comparación entre adaptar un texto a un canal sin cambiar los hechos y reescribir cambiando lo que el texto afirma](../../../assets/diagramas/clases/27-21-2.svg)

La comparación fija la frontera que evalúa el proyecto. Sostiene que acortar, reordenar o cambiar el tono está permitido mientras los hechos sigan igual. Deja de valer en la zona de las pérdidas: si un canal no admite un dato, omitirlo no es contradicción, pero conviene anotarlo, porque su ausencia puede inducir a una suposición falsa, como que un libro sin declaración de accesibilidad no tiene barreras.

### El mapeo

Para cada campo de la ficha, indica en qué campo de cada destino va y qué pasa: se copia, se transforma, se omite o no existe. Las transformaciones se escriben como reglas: «forma ordenada del nombre para el distribuidor», «primeros 300 caracteres de la descripción corta para la tienda», «medidas en centímetros, redondeadas, para la biblioteca». Cuando un formato es un estándar, como ONIX o MARC, anota el código o campo previsto y marca que se validará con quien lo reciba.

**Ejemplo.** La autoría va a la tienda como «Lucía Arbó», a la distribuidora y al archivo como «Arbó, Lucía», y a la biblioteca tal como aparece en la portada, con la forma ordenada como punto de acceso. Cuatro presentaciones de un mismo hecho.

### Verificar y clasificar

![Cuatro cuadrantes para clasificar los datos de la ficha según estén verificados y según puedan cambiar pronto](../../../assets/diagramas/clases/27-21-3.svg)

El cuadro cruza si un dato está comprobado y si va a cambiar pronto. Sostiene que los pendientes no se publican y que los cambiantes necesitan fecha y dueño. Deja de valer si se usa para justificar publicar algo pendiente porque es cambiante; lo provisional solo se envía donde el destino admita esa marca.

### La revisión cruzada

Antes de firmar, haz tres lecturas distintas. Una **por columnas**: cada canal entero, como lo leería su destinatario, preguntando si entendería lo que necesita. Otra **por filas**: cada dato a lo largo de los cuatro canales, buscando diferencias. Y una **contra el libro**: cada afirmación descriptiva con el texto abierto. Encuentran fallos diferentes.

Pide a otra persona que intente romper el proyecto: que busque contradicciones, que verifique el ISBN por su cuenta y que pregunte «¿de dónde sale esto?» ante cinco afirmaciones al azar. Sus hallazgos se anotan, se corrigen en la maestra y se vuelve a generar.

### La firma

La lista de verificación se firma con nombre y fecha e indica la versión de la ficha revisada. Firmar no significa que todo sea perfecto: significa que alguien se hace responsable de lo comprobado y de lo declarado como pendiente. Cuando cambie algo, habrá una versión nueva con una firma nueva.

### Planificar el tiempo y repartir el trabajo

Aunque lo hagas tú solo, asigna el orden y el tiempo. Las fuentes y la ficha maestra consumen la mayor parte; si reservas una hora para adaptar y cinco minutos para verificar, el proyecto saldrá torcido. Una distribución razonable es un tercio para reunir y decidir, un tercio para verificar y adaptar y un tercio para revisar.

Si sois varios, una persona es dueña de la ficha maestra y solo ella escribe en ella. Las demás proponen cambios. Así evitas que dos versiones de la maestra se conviertan en la primera contradicción del proyecto.

### Qué datos se quedan fuera

No todo lo que sabes pertenece a la ficha. Los datos fiscales y bancarios, los correos personales, las direcciones particulares y las notas internas sobre personas no se copian a ningún canal. Los permisos se referencian con un identificador o nombre de archivo, no se pegan. Las opiniones sobre el libro no son metadatos.

### Gestionar los conflictos entre fuentes

Los conflictos no son accidentes del proyecto: son su materia principal. Cada uno sigue el mismo tratamiento. Primero se describe sin juzgar: qué dice cada fuente, en qué documento y con qué fecha. Después se identifica quién tiene autoridad para decidir, que casi nunca es quien está cargando la ficha. Luego se resuelve y se anota la resolución junto al valor. Por último, se comprueba si el conflicto revela un problema en otro documento, como el contrato con el título antiguo.

Un registro de conflictos puede ser una pestaña de la hoja con cinco columnas: dato, fuente A, fuente B, decisión y responsable. Si el proyecto termina con esa pestaña vacía, desconfía: o las fuentes eran excepcionalmente limpias o no se compararon.

Hay conflictos que no se pueden resolver antes del envío. En ese caso decide qué canales dependen del dato. Si el dato afecta a la venta, como el precio o el territorio, no se envía ese canal. Si no lo afecta, como un nombre secundario de una función, puede enviarse con el campo omitido y la omisión anotada. Nunca se envía el valor «que parece más probable».

### Las cuatro versiones como plantillas

Cada versión es un archivo que se genera a partir de la ficha maestra. Para que puedas regenerarlas sin improvisar, escribe en su cabecera la versión de la maestra de la que salen y la fecha. Si corriges la maestra, cambia el número de versión, regenera las cuatro y deja constancia. Una versión por canal con la versión antigua en la cabecera se detecta de un vistazo.

La versión de **tienda** es la que verá quien compra: léela en voz alta y pregunta si alguien que no conoce el libro sabría qué es. La de **distribuidora** se lee como una tabla: cada casilla llena o justificada. La de **biblioteca** no lleva adjetivos. La de **archivo digital** está pensada para alguien que la consulte dentro de muchos años: incluye de qué edición es, qué formato se conserva, dónde está y con qué derechos, sin depender de que alguien recuerde el contexto.

En las cuatro, marca lo que sea supuesto sobre el destino. Si no conoces los límites de la tienda, escribe «límite no consultado» en lugar de inventar un número de caracteres.

### El archivo digital y la conservación

El archivo digital es el canal que se olvida porque no vende nada. Sin embargo, es el que permite reconstruir el proyecto. Guarda el archivo final de interior y portada, la versión del EPUB que se distribuyó, los permisos, la ficha maestra y la lista firmada. Para cada archivo anota qué es, a qué versión corresponde y su fecha.

Elige formatos que probablemente se puedan abrir en el futuro, conserva al menos dos copias en lugares distintos y comprueba de vez en cuando que abren. Un nombre de archivo como «final2_bueno» no informa; «cartas_desde_el_faro_epub_v1_2027-05» sí. La biblioteca nacional o el depósito legal de tu país pueden pedir ejemplares; no confundas tu archivo con esa obligación.

### Cómo saber que el proyecto está terminado

Fija antes de empezar las condiciones de cierre y no las ajustes al final. Son estas: la maestra no tiene campos sin estado; los cuatro canales se generaron desde la misma versión; la revisión por filas no muestra diferencias sin explicación; el cálculo de cada ISBN está documentado; la prueba del código de barras devuelve el número correcto; los pendientes tienen dueño y fecha; y la lista está firmada.

Si una condición no se cumple, el proyecto no está incompleto por poco: está incompleto en algo concreto, y eso es lo que debes decir a quien lo recibe. Una entrega con la frase «faltan el peso definitivo y el documento de permiso; no publicar en la tienda hasta tener el segundo» es útil y honesta. Una entrega que calla y promete terminar mañana traslada el riesgo a quien no puede verlo.

## Ejemplo guiado

### Cartas desde el faro, de principio a fin

Todo lo que sigue es ficticio.

**Paso 1, fuentes.** Portada v4, interior final, maqueta física, correo de permiso de la ilustradora, contrato de la autora, presupuesto de imprenta.

**Paso 2, ficha maestra (extracto).**

| Campo | Valor | Origen | Estado |
| --- | --- | --- | --- |
| Título | Cartas desde el faro | Portada v4 | Verificado |
| Autoría | Lucía Arbó; ordenada: Arbó, Lucía | Autora | Verificado |
| Ilustración de cubierta | Noa Serrat | Correo de permiso | Pendiente de documento |
| Edición | Primera, 2027 | Editorial | Verificado |
| ISBN tapa | 9789569990045 | Asignación ficticia | Verificado |
| ISBN EPUB | 9789569990052 | Asignación ficticia | Verificado |
| Dimensiones | 210, 140, 18 mm | Maqueta | Verificado |
| Peso | 310 g | Maqueta | Provisional |
| Páginas | 256, todas las del interior | Archivo | Verificado |
| Precio | 16, impuestos incluidos, moneda local | Editorial | Verificado y cambiante |
| Publicación | 2027-05-10 | Calendario | Verificado y cambiante |
| Territorio | País propio | Contratos | Verificado |

**Paso 3, descripción.** Antes, el borrador de la editorial:

> «Una historia maravillosa que ningún joven puede perderse, llena de aventura y misterio».

Después:

> «Cuando Bruno encuentra en el desván las cartas que su abuela envió desde un faro, decide averiguar por qué dejó de escribir. Una novela juvenil sobre la memoria familiar, narrada en alternancia entre las cartas y el presente. Incluye un mapa de la costa».

Cada hecho está en el libro: el desván, las cartas, el faro, la alternancia, el mapa.

**Paso 4, los cuatro canales.** Tienda: título, «Lucía Arbó», descripción completa, categoría de novela juvenil, siete palabras o frases de situación y tema, precio y fecha. Distribuidora: ISBN, tapa blanda, 210 por 140 por 18 mm, 310 g marcados como provisionales, 256 páginas, 16 con impuestos, publicación el 10 de mayo, estado próximo, disponibilidad aún no disponible. Biblioteca: título, «Lucía Arbó» con punto de acceso «Arbó, Lucía», primera edición, 2027, editorial Ventana Norte, 256 páginas, 21 cm, ISBN, materias «cartas», «familias», «faros», «novela juvenil», resumen sin elogios. Archivo digital: elementos Dublin Core con el ISBN del EPUB, idioma español, derechos y enlace interno al archivo conservado.

**Paso 5, comparación por filas.** La tienda dice «2027» y la biblioteca «2027»; la tienda dice 256 páginas para la tapa y ninguna para el EPUB, que no tiene páginas fijas: se declara así. La fila de ilustración muestra un problema: la tienda no la menciona, la biblioteca sí. No es contradicción, pero la ficha maestra tiene el permiso pendiente. Decisión: se envía el documento a la ilustradora y no se publica ningún canal hasta recibirlo.

**Paso 6, accesibilidad del EPUB.** Índice correcto; mapa con descripción que nombra el faro, el puerto y su relación; las cartas marcadas como secciones; idioma declarado. No se hace evaluación de conformidad y el resumen lo dice.

**Paso 7, revisión ajena.** Una compañera verifica ambos ISBN con fórmula, escanea la prueba del código de barras y pregunta de dónde sale «alternancia». Se le muestra la estructura de capítulos. Encuentra que la descripción corta dice «un verano» y el libro transcurre en otoño. Se corrige en la maestra y se regeneran los cuatro.

**Paso 8, firma.** Lista con nombre, fecha y versión 1.0, con dos pendientes declarados: peso real tras la impresión y documento de permiso.

El antes y el después del paquete es claro: de dos títulos, sin medidas y un permiso en un correo, a una fuente única, cuatro salidas y dos pendientes con dueño.

### Qué pasa después de entregar

La entrega no cierra el trabajo. Comprueba, unos días o semanas después, cómo muestra cada canal lo que enviaste, porque algunos modifican categorías, recortan descripciones o combinan tus datos con otros. En el caso, la tienda muestra una categoría más amplia que la solicitada y la distribuidora redondea las medidas. La primera merece una reclamación; la segunda, solo una nota en el mapeo.

Cuando llegue el ejemplar impreso, pésalo y mídelo: si el peso real es 318 g y declaraste 310 g provisionales, actualiza la ficha, cambia el estado a verificado, sube la versión y regenera lo afectado. Cuando llegue el documento de permiso, archívalo y marca el pendiente como cerrado con su fecha. Un proyecto con pendientes es aceptable; un pendiente que nadie vuelve a mirar, no.

### Caso corto: la firma que no se debía dar

Un compañero quiere firmar la lista porque «solo faltan dos detalles». Uno es el peso provisional, declarado; el otro, que la descripción menciona un faro «restaurado» que el libro no describe como restaurado. El primero puede firmarse con su pendiente; el segundo no, porque es una afirmación sin respaldo en lo que se entrega. Se corrige la palabra, se regeneran las versiones y entonces se firma. La diferencia entre un pendiente y un error es que el pendiente está a la vista y no afirma nada falso.

## Práctica

### Proyecto: tu ficha multicanal

**Materiales.** Un libro real propio o ficticio completo, con texto suficiente para describirlo; las plantillas de las clases anteriores; una hoja de cálculo; un generador de código de barras; una persona que revise.

**Tiempo.** Entre 5 y 7 horas, repartidas en varias sesiones.

1. **Fuentes (45 min).** Inventario y conflictos.
2. **Ficha maestra (90 min).** Con origen, estado, fecha y responsable por campo. `ficha-maestra.md`.
3. **Identificadores (30 min).** Verificación del ISBN de cada formato, a mano y con fórmula; código de barras y prueba de lectura.
4. **Cuatro versiones (90 min).** `canal-tienda.md`, `canal-distribuidor.md`, `canal-biblioteca.md`, `canal-archivo.md`.
5. **Mapeo (45 min).** `mapeo.md` con transformaciones y pérdidas.
6. **Revisión cruzada (45 min).** Por columnas, por filas, contra el libro y por otra persona.
7. **Cierre (15 min).** `lista-verificacion.md` firmada y fechada.

**Entregables.** Los siete archivos citados y una nota de media página con lo que quedó pendiente y por qué.

## Ejercicios

### 1. Caza la contradicción

Tienda: «256 páginas, 2.ª edición». Biblioteca: «primera edición, 2027». Maestra: primera edición.

**Criterio:** identificas el canal erróneo, la causa probable y el orden de corrección. **Pista:** primero la fuente, luego las salidas.

### 2. Verifica

Comprueba el dígito de control de 978956999005 y di cuál es.

**Criterio:** muestras las sumas de posiciones impares y pares. **Solución comentada:** impares 9, 8, 5, 9, 9, 0 suman 40; pares 7, 9, 6, 9, 0, 5 suman 36, por tres 108; total 148, resto 8, dígito 2. El número completo es 9789569990052.

### 3. Recorta sin falsear

Reduce la descripción a 200 caracteres para un canal.

**Criterio:** conserva el conflicto y el público y no añade hechos. **Pista:** quita adjetivos antes que datos.

### 4. Pérdida o contradicción

La biblioteca no recibe el precio. Clasifica y justifica.

**Criterio:** es una pérdida esperada, anotada en el mapeo. **Pista:** pregunta si algún dato de la biblioteca afirma algo incompatible con el precio.

### 5. Cambio tardío

La fecha se retrasa una semana. Describe los pasos y los archivos que cambian.

**Criterio:** maestra, regeneración, avisos, verificación y nueva firma. **Solución comentada:** el archivo digital quizá no cambie si no usa la fecha de publicación prevista; compruébalo en el mapeo.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Cuatro versiones distintas del título | Se escribió cada canal por separado | Generar desde la maestra |
| ISBN de un formato en otro | Copia de ficha | Revisar por filas y por formato |
| Afirmaciones sin respaldo en la descripción | Texto escrito de memoria | Marcar cada hecho en el libro |
| Peso estimado presentado como medido | No se registró el estado | Columna de estado en la maestra |
| Accesibilidad declarada sin inspección | Se rellenó para completar | Declarar solo lo comprobado |
| Firma sin versión | Cierre informal | Indicar versión y fecha revisadas |

El más frecuente en proyectos integradores es la prisa por adaptar. Las cuatro versiones se escriben mientras la ficha maestra sigue incompleta, y cada una rellena los huecos a su manera. La cura es estricta: ningún canal se redacta hasta que la maestra tenga todos sus campos con estado.

El más difícil de detectar es la contradicción implícita, por ejemplo una descripción que sugiere una edad y una categoría que sugiere otra. No lo encuentra ninguna fórmula; lo encuentra quien lee cada versión como destinatario.

## Autoevaluación

**1. ¿Cuáles son las tres condiciones del criterio de aceptación?**

<details><summary>Respuesta</summary>

Ningún campo contradice a otro, el ISBN y su código de barras son válidos y cada afirmación tiene respaldo.

</details>

**2. ¿Por qué verificar antes de adaptar?**

<details><summary>Respuesta</summary>

Porque un error copiado a cuatro destinos se corrige cuatro veces y puede quedar sin corregir en alguno.

</details>

**3. ¿Qué diferencia hay entre una pérdida y una contradicción?**

<details><summary>Respuesta</summary>

La pérdida omite un dato que el destino no admite; la contradicción afirma algo incompatible con la maestra.

</details>

**4. ¿Necesita código de barras el EPUB?**

<details><summary>Respuesta</summary>

No para venderlo en una caja. Sí necesita su propio identificador cuando se distribuye como producto.

</details>

**5. ¿Qué haces con un permiso que solo consta en un correo?**

<details><summary>Respuesta</summary>

Anotarlo como pendiente de formalizar, comprobar su alcance y, si es necesario, pedir un documento antes de publicar, según lo aconseje quien conozca la ley aplicable.

</details>

**6. ¿Para qué sirven las tres lecturas de revisión?**

<details><summary>Respuesta</summary>

Por columnas comprueba la utilidad de cada canal, por filas la coherencia y contra el libro la verdad de las afirmaciones.

</details>

**7. ¿Qué significa firmar la lista?**

<details><summary>Respuesta</summary>

Que alguien responde, en una fecha y para una versión, de lo comprobado y de lo declarado pendiente.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Ficha maestra | master record | Fuente única con el valor vigente de cada dato. |
| Canal | channel | Destino que recibe y usa los metadatos para un fin. |
| Mapeo | mapping | Correspondencia entre campos de la ficha y de cada destino. |
| Pérdida de mapeo | mapping loss | Dato que un destino no puede recibir. |
| EAN-13 | EAN-13 | Símbolo de barras de trece dígitos con el que se codifica el ISBN. |
| Zona de silencio | quiet zone | Margen en blanco que rodea el código de barras. |
| Trazabilidad | traceability | Posibilidad de saber de dónde sale cada dato. |

## Evidencia y criterio de aceptación

El artefacto es la ficha maestra más cuatro versiones por canal, con lista de verificación firmada.

Lista de verificación:

- La ficha maestra tiene origen y estado en cada campo.
- El ISBN de cada formato está verificado y el código de barras se lee y coincide.
- Las cuatro versiones no contradicen la maestra ni entre sí.
- El mapeo declara transformaciones y pérdidas.
- Cada afirmación descriptiva tiene respaldo en el libro o en un documento.
- Los pendientes tienen responsable y fecha.
- La lista está firmada, con fecha y versión.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Coherencia | Hay contradicciones | Ninguna entre canales | Además revisada por otra persona |
| Identificadores | Sin verificar | ISBN y barras válidos | Cálculo documentado y prueba impresa |
| Respaldo | Afirmaciones sueltas | Cada una con fuente | Trazabilidad completa y pendientes gestionados |

## Límites

El proyecto no reproduce los formatos exactos de ninguna empresa ni garantiza que un canal acepte las fichas sin cambios; cada uno tiene requisitos propios que conviene consultar, con su fecha. Los ISBN del ejemplo son ficticios y no deben usarse.

Los contratos, los permisos, la regulación de precios y la accesibilidad dependen de la ley aplicable; no es asesoría legal. Las especificaciones y listas de códigos cambian.

Si usas inteligencia artificial para redactar descripciones o proponer materias, revisa cada dato contra el libro, no le pidas identificadores, precios ni fechas y declara su uso con la plantilla del repositorio. En accesibilidad, entrega tus archivos con encabezados y tablas simples. En derechos y privacidad, no incluyas en las versiones por canal documentos ni datos personales.

### ¿Puedo usar un libro que no es mío?

Para practicar, sí, si no publicas nada y citas la fuente, sin copiar su texto de contraportada. Para entregar a canales reales, solo libros sobre los que tengas derecho a decidir.

### ¿Qué hago si el criterio no se cumple a tiempo?

Declara qué falta y no envíes lo afectado. Un proyecto honesto con un pendiente claro es mejor que uno completo con un dato inventado.

### ¿Cuánto detalle tiene que tener el mapeo?

El suficiente para que otra persona regenere una versión sin preguntarte. Una tabla con campo de origen, campo de destino, regla y pérdida cubre casi todo. Añade un ejemplo de valor transformado cuando la regla no sea evidente, como el orden de un nombre o el redondeo de una medida, y la fecha en que consultaste las exigencias del destino cuando las conozcas.

### ¿Y si el destinatario pide algo que la ficha no tiene?

Es una señal para mejorar la ficha, no para inventar el valor en el canal. Añade el campo a la maestra, decide quién lo aporta, verifícalo y regenera. Si el dato no puede conseguirse a tiempo, contesta que falta y cuándo estará. Anota en el mapeo la exigencia nueva para que el siguiente libro la prevea desde el principio. Con dos o tres proyectos, la ficha habrá crecido con las preguntas reales de tus destinos y las sorpresas serán cada vez menos, que es la mejor medida de que la plantilla funciona.

### ¿Puedo dar el proyecto por bueno si nadie más lo revisa?

Puedes entregarlo declarando que no hubo revisión ajena. Deja pasar un día, revisa por filas contra el libro y apóyate en fórmulas para lo que puedan comprobar. La revisión propia encuentra menos, y decirlo ayuda a quien recibe a decidir cuánto mirar.

## Fuentes

- Agencia Internacional del ISBN, manual del usuario del ISBN. Qué respalda: un identificador por formato y la comprobación del dígito de control (sugerida, no consultada en esta versión).
- GS1, especificaciones generales de GS1. Qué respalda: el símbolo EAN-13 y sus zonas de silencio (sugerida, no consultada en esta versión).
- EDItEUR, especificación ONIX para libros y listas de códigos (https://ns.editeur.org/onix/en/65). Qué respalda: la disponibilidad y los datos de producto (oficial, consultada el 2026-12-26 la lista de disponibilidad).
- Biblioteca del Congreso de Estados Unidos, MARC 21 Format for Bibliographic Data. Qué respalda: la versión para biblioteca (sugerida, no consultada en esta versión).
- Dublin Core Metadata Initiative, conjunto de elementos Dublin Core. Qué respalda: la versión de archivo digital (sugerida, no consultada en esta versión).
- W3C, EPUB Accessibility 1.1 (https://www.w3.org/TR/epub-a11y-11/). Qué respalda: la declaración de accesibilidad (oficial, consultada el 2026-12-26).

## Conexiones y siguiente paso

El proyecto integra ISBN: estructura, asignación y errores, ISNI, GTIN y códigos de barras, Metadatos para librerías y distribuidores, Metadatos para bibliotecas, Dublin Core y esquemas simples, Metadatos de accesibilidad y de derechos y Gestión de metadatos a escala.

El siguiente paso es Simulador: corregir un feed ONIX defectuoso. Has construido una ficha correcta; ahora recibirás un archivo con errores que otra persona cometió y tendrás que encontrarlos, explicar su efecto y corregirlos.

---

<div align="center">

**[← Clase 27.20](../../27/20/README.md) · [📘 Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 27.22 →](../../27/22/README.md)**

[⏮ Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [Bloque 28 ⏭](../../../partes/28-publicacion-cientifica-y-editorial-academica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
