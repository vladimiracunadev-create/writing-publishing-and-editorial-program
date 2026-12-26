<div align="center">

# 📗 Clase 35.10 — Metadatos y archivos de audio

**Bloque 35 · Audiolibro y oralidad · clase 10 de 18**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 35.09](../../35/09/README.md) · [📘 Bloque 35](../../../partes/35-audiolibro-y-oralidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 35.11 →](../../35/11/README.md)**

[⏮ Bloque 34](../../../partes/34-psicologia-del-lector.md) · [Bloque 36 ⏭](../../../partes/36-propiedad-intelectual-y-derechos.md)

</div>

---

**Roles que más usan esta parte:** [Narrador/a de audiolibros y actor/actriz de voz](../../../roles/narrador-audiolibros.md) · [Director/a de audiolibro y productor/a de audio](../../../roles/director-produccion-audio.md)

## Antes de empezar

De Estándares técnicos de entrega (ACX y otros) traes archivos que miden como deben y una tabla del libro con orden y duración. De Metadatos, identificadores y descubribilidad, si ya lo has cursado, traes la idea de que un dato mal puesto vuelve invisible un libro. Si no, no importa: aquí se explica desde el principio lo que necesitas para audio.

El caso es inventado. *Oficios del muelle* ya está en una tienda. Julián Ferreiro busca su libro por su nombre y encuentra la edición impresa, pero no la sonora. La ficha de audio dice «Julian Ferreira». La narradora aparece como «N. Soler» en un sitio y «Nadia Soler Prat» en otro. En el reproductor, los capítulos se ordenan 1, 10, 11, 2, 3. La portada es la del impreso, con los lados rellenados de negro.

Tu producto es `metadatos-audiolibro.md`: la hoja completa de un audiolibro y la estructura de carpetas y nombres de archivo. Úsalo con el capítulo que vienes produciendo o con un libro propio imaginado hasta el detalle.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Distinguir datos descriptivos, técnicos, de derechos y de accesibilidad.
2. Construir una hoja maestra de metadatos con grafías decididas y responsables.
3. Explicar qué son las etiquetas incrustadas y cuáles son sus límites.
4. Nombrar y ordenar archivos de modo que no se desordenen ni se confundan versiones.
5. Preparar la información de narración, duración, idioma, materia y portada.
6. Explicar cómo se identifica un audiolibro frente a otros formatos de la misma obra.
7. Verificar en el canal publicado que el oyente puede encontrar y navegar la obra.

## Por qué importa

El oyente no ve tu carpeta. Ve una portada del tamaño de un sello, un título, un par de nombres, una duración y una lista de capítulos. Con eso decide si es lo que busca. Si un nombre está mal escrito, quien sigue a esa narradora no la encuentra. Si el número de capítulo no lleva cero delante, el reproductor puede desordenarlos. Si la ficha no dice que es una versión abreviada, el comprador se siente engañado.

Los datos también sirven a quienes no escuchan todavía: bibliotecas que catalogan, distribuidores que liquidan, sistemas de recomendación, lectores de pantalla. Un dato equivocado se copia de sistema en sistema, y corregirlo después es lento e incompleto. Vale mucho más decidirlo bien una vez.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Hoja maestra | Una fuente para todos los destinos | Evita contradicciones |
| Etiquetas | Datos dentro del archivo | Acompañan copias fuera de la tienda |
| Nombres de archivo | Orden alfabético y versión | Protegen la secuencia y la trazabilidad |
| Ficha del canal | Formulario o envío de datos | Es lo que el público ve |
| Identificadores | Distinguen formatos y ediciones | Permiten pedir y liquidar el producto correcto |
| Accesibilidad | Información sobre navegación y contenidos | Ayuda a decidir si la obra sirve |

## La idea, paso a paso

### Qué son los metadatos aquí

**Metadatos** son datos sobre la obra y sus archivos. No son el contenido: son lo que permite identificarlo, encontrarlo, ordenarlo y gestionarlo. Para un audiolibro conviene separarlos en cuatro grupos.

Los **descriptivos**: título, subtítulo, autoría, narración, sinopsis, materia, idioma, serie, editorial, fecha. Los **técnicos**: formato, tasa, canales, duración, tamaño, número de archivos. Los de **derechos**: titular del texto y de la grabación, territorios, año de cada uno, licencias de música e imagen. Y los de **accesibilidad**: navegación disponible, existencia de transcripción o complemento, si la voz es sintética, avisos de contenido cuando proceda.

Algunos datos se publican y otros se guardan solo para la gestión. La hoja maestra contiene ambos e indica cuál es cuál. No publiques datos personales de quien participa más allá de su crédito pactado.

### La hoja maestra

El principio es sencillo: **cada dato se decide una vez y se copia**, nunca se vuelve a escribir de memoria. La hoja maestra es una tabla con campo, valor, fuente de la decisión, quién aprobó y dónde se usa.

**Ejemplo ficticio.**

| Campo | Valor | Aprobado por |
| --- | --- | --- |
| Título | Oficios del muelle | autor y editora |
| Subtítulo | Crónicas de Punta Cardeña | autor |
| Autor | Julián Ferreiro | contrato |
| Narradora | Nadia Soler | contrato de narración |
| Idioma | español | editora |
| Versión | íntegra | editora |
| Duración | 5 h 12 min | suma de archivos finales |

La duración no se estima cuando ya existen los archivos: se suma. Y la grafía de los nombres se toma del contrato o se pregunta a la persona, con sus tildes. Los acentos que un formulario no admita deben anotarse como limitación, no desaparecer en silencio de la hoja.

### Título, autoría y narración

El título del audio debe corresponder al de la obra. Evita añadir en el campo de título palabras de promoción, géneros o la frase «audiolibro completo»; muchos canales lo prohíben, y en cualquier caso ensucia la búsqueda. Si hay subtítulo, va en su campo.

La autoría incluye a quien escribió y, si corresponde, a quien tradujo o prologó, en sus funciones respectivas. La **narración** es un crédito propio: indica quién da voz. Con varios narradores, decide el orden según el contrato. Si la voz es sintética, se declara donde el canal lo pida; no se inventa un nombre de persona para ella.

La coherencia entre audio y ficha importa: lo que se dice en los créditos grabados debe coincidir con lo escrito. Si en la apertura se oye un nombre distinto del publicado, habrá que corregir uno de los dos.

### Sinopsis, materia y palabras clave

La **sinopsis** dice de qué trata y para quién, sin prometer lo que no hay. Para audio puede añadir lo que ayude a elegir: que narra una persona de la zona, que las crónicas son independientes, que incluye un complemento descargable. No copies sin más la contraportada si menciona fotografías que no se ven.

La **materia** sitúa la obra en una categoría. Existen esquemas de clasificación del sector, como Thema, internacional, o BISAC, usado sobre todo en Norteamérica. Cada canal acepta los suyos. Elige la categoría que describe el contenido, no la que parece vender más: una clasificación engañosa atrae a lectores equivocados y puede acabar en rechazo.

Las **palabras clave** son términos con que alguien podría buscar. Usa los propios de la obra, como el lugar o los oficios. No incluyas nombres de autores famosos ni marcas ajenas para atraer tráfico.

### Identificadores

El **ISBN** identifica un producto editorial concreto. La práctica general es que cada formato disponible por separado reciba el suyo, de modo que el audiolibro no comparte el del impreso ni el del libro electrónico. Las condiciones, el costo y la obligatoriedad dependen de la agencia ISBN de cada país y de lo que exija cada canal; algunos no lo piden y usan un identificador propio. Consulta a tu agencia.

También hay identificadores para personas, como ISNI u ORCID, que ayudan a no confundir a dos autores con el mismo nombre. Son opcionales en muchos casos. Anota en la hoja todos los identificadores que asignen los canales: servirán para pedir correcciones y para cotejar liquidaciones.

### Etiquetas incrustadas

Muchos formatos permiten guardar datos dentro del archivo. En MP3 se usa habitualmente el sistema de etiquetas **ID3**, con campos como título de pista, artista, álbum, número de pista, año e imagen. Para un audiolibro la correspondencia habitual es: álbum para el título del libro, título de pista para el nombre del capítulo, número de pista para el orden y artista para la voz o la autoría, según el canal. No hay una convención única sobre si «artista» debe ser autor o narrador, así que decide una, anótala y sé coherente.

![Cuatro capas anidadas: etiquetas dentro del archivo, nombre y carpeta, ficha declarada al canal y registro maestro del proyecto](../../../assets/diagramas/clases/35-10-1.svg)

Las capas muestran que la etiqueta es solo una de cuatro copias del dato. Lo que sostiene la figura es que todas deben nacer del registro maestro. Deja de valer si se supone que el canal leerá las etiquetas: muchas tiendas ignoran o reemplazan los datos incrustados y muestran lo que se escribió en su formulario. Las etiquetas sirven sobre todo cuando el archivo circula fuera, como en una venta directa.

**Contraejemplo.** Rellenar con cuidado las etiquetas y dejar el formulario del canal a medias. El oyente ve el formulario.

### Nombres de archivo y carpetas

El orden de una lista suele ser alfabético, y «10» va antes que «2». La solución es rellenar con ceros: `01`, `02`, `10`. Usa dos o tres cifras según el número de partes. Evita espacios, tildes y signos en los nombres de archivo si el destino puede tratarlos mal; los títulos bonitos van en las etiquetas y la ficha.

Un nombre de entrega típico podría ser `05_el-calafate.mp3`, precedido por `00_creditos-apertura.mp3` y seguido al final por `99_creditos-cierre.mp3`, salvo que el canal dicte otra cosa. El nombre de trabajo añade versión y etapa: `muelle_05_calafate_final_v3.mp3`.

![Comparación entre el nombre que exige el canal al entregar y el nombre interno con versión que permite trazar cambios](../../../assets/diagramas/clases/35-10-3.svg)

La comparación separa dos necesidades que suelen mezclarse. Lo que sostiene es que el canal quiere orden y limpieza, y tú necesitas historia. Deja de valer si no existe una tabla que relacione uno con otro; sin ella, dos nombres son dos problemas.

Una estructura de carpetas legible:

- `00_texto_y_guion`
- `01_originales`
- `02_montajes`
- `03_finales_sin_perdida`
- `04_entrega_por_canal`
- `05_portada_y_complementos`
- `06_informes_y_metadatos`
- `07_contratos_y_permisos`, con acceso restringido

No importa que coincida con esta: importa que cada cosa tenga un único lugar.

### Capítulos y navegación

El oyente navega por la lista de capítulos. Nómbralos con el título del libro cuando exista, precedido del número si ayuda. «Capítulo 5» dice poco; «5. El calafate» permite volver a lo que se busca. Divide las partes muy largas en lugares con sentido y nómbralas de forma que se vea que pertenecen juntas.

Hay formatos que contienen todo el libro en un solo archivo con marcas de capítulo, como los archivos M4B usados por algunas aplicaciones. Otros canales piden un archivo por capítulo. La recomendación *Audiobooks* del W3C describe un manifiesto con el orden de lectura, la duración de cada recurso y el total, y un índice; es una referencia útil para pensar la estructura, aunque las tiendas tengan sus propios sistemas.

### La portada de audio

Suele ser cuadrada y con un tamaño mínimo que fija el canal. Debe leerse en miniatura: título grande, contraste, pocos elementos. Tiene que coincidir en título y nombres con la ficha. Si la ilustración o la fotografía se licenciaron para el impreso, comprueba que la licencia cubra el audio; no lo des por hecho.

### Fechas, territorios y derechos

Distingue la fecha de publicación de la obra, la de la grabación y la del lanzamiento del audiolibro. Los avisos de derechos pueden mencionar al titular del texto y al de la grabación por separado; cómo se redactan depende del contrato y de las prácticas del canal. Declara los territorios donde tienes permiso para vender; marcar «mundo» sin tener esos derechos es un problema serio.

### Información de accesibilidad

Indica lo que la obra ofrece de verdad: navegación por capítulos, complemento con tablas y descripciones, transcripción disponible o no, voz humana o sintética. Si el canal tiene campos para ello, úsalos; si no, dilo en la sinopsis o en tu página. No declares una característica que no has probado.

### Comprobar lo publicado

Cuando el título aparezca, búscalo como lo haría un oyente: por título, autor y narradora, con y sin tildes. Abre la muestra, revisa la lista de capítulos, la portada y la duración. Hazlo desde el teléfono. Anota los errores y pide la corrección con el identificador y el dato exacto de la hoja maestra.

![Cinco pasos: decidir el dato una vez, registrarlo, copiarlo a archivos y fichas, comprobar lo publicado y corregir en la fuente](../../../assets/diagramas/clases/35-10-2.svg)

El flujo cierra el ciclo: corregir significa cambiar la hoja y volver a copiar. Sostiene que parchar solo el lugar donde se vio el error deja los demás mal. Deja de valer cuando un canal no permite editar cierto campo sin volver a enviar el título; entonces hay que planificar ese reenvío.

### Entregar datos en bloque

Los distribuidores a veces aceptan los datos en una hoja de cálculo o en un formato de intercambio del sector, como ONIX, mantenido por EDItEUR. No necesitas dominarlo para esta clase. Sí conviene saber que exige valores de listas controladas y que un campo mal codificado se propaga a muchos destinos a la vez. Si lo usas, revisa una muestra de cómo se ve el resultado.

### Grafías, variantes y autoridades

Un mismo nombre puede escribirse de varias formas legítimas: con uno o dos apellidos, con guion, con o sin tilde, con un apodo. La hoja maestra elige la **forma preferida** y anota las variantes que la persona ha usado antes. Si la autora ya publicó con una firma, cambiarla en el audio la separa de su obra anterior en muchos catálogos.

Las bibliotecas mantienen para esto registros de **autoridad**, que reúnen bajo una forma establecida las variantes de un nombre. No necesitas crearlos, pero puedes consultar el catálogo de tu biblioteca nacional para ver cómo figura una persona con obra publicada. Si hay dos autores homónimos, la fecha, el subtítulo o un identificador de persona ayudan a no mezclarlos.

El orden de nombre y apellidos cambia entre culturas y los formularios suelen pensar en una sola. Pregunta a la persona cómo quiere figurar y comprueba cómo lo ordena el sistema. **Ejemplo ficticio.** «Uriarte-Loizaga» aparece en un catálogo bajo la U y en otro bajo la L porque alguien interpretó el guion como dos apellidos. La corrección se pide con la forma exacta.

### Idioma y variedad

El campo de idioma suele admitir códigos normalizados. Indica el idioma de la narración, que puede diferir del idioma original de la obra: un libro traducido se declara en la lengua en que se oye, y el original y el traductor van en sus campos. Si contiene pasajes largos en otra lengua, menciónalo en la sinopsis.

La variedad del español no siempre tiene campo. Cuando importa, como en una obra narrada con acento del lugar que retrata, puede decirse en la descripción sin convertirlo en reclamo ni en juicio sobre otras variedades.

### Versión, edición y relación entre formatos

Declara si es íntegra o abreviada. Si es dramatizada, con reparto y sonidos, dilo, porque es una experiencia distinta. Si la versión de audio incorpora textos que no están en el libro, como una entrevista final, anótalo. Y si hay dos grabaciones de la misma obra, cada una con su narrador, distínguelas claramente.

Los canales suelen relacionar los formatos de un libro en una misma página a partir de datos coincidentes o de identificadores. Cuando el título o la autoría difieren en una letra, la relación puede no producirse. Revisa esa conexión después de publicar y pide el enlace si falta.

### Las series

En una serie, el nombre de la serie y el número de volumen son campos propios. No los metas en el título de forma distinta en cada entrega. Un oyente que termina el segundo libro y busca el tercero depende de que el número esté bien. Si el orden de lectura no coincide con el de publicación, explica cuál recomiendas en la descripción.

La continuidad de voz también es un dato útil: si cambia la narradora entre volúmenes, la ficha lo mostrará y conviene que el público no se sorprenda.

### Versionar los datos

Los metadatos cambian: se corrige una errata, se actualiza una biografía, llega una nueva materia. Lleva un registro de cambios de la hoja maestra con fecha, campo, valor anterior, valor nuevo, motivo y destinos ya actualizados. La última columna es la que evita el problema más común, que es creer que un cambio está hecho en todas partes cuando solo se hizo en una.

Designa una persona responsable de la hoja. Si cualquiera puede editarla sin aviso, volverá a haber tres versiones de un nombre. Puede haber muchas personas que propongan y una que aplique.

### Datos que no se deben publicar

La carpeta del proyecto contiene teléfonos de personas consultadas para pronunciar, importes, contratos, domicilios y audios de pruebas. Nada de eso va en etiquetas ni en nombres de archivo. Revisa las etiquetas antes de entregar: algunos programas escriben solos el nombre del usuario del ordenador, comentarios o rutas. Ábrelas y borra lo que no deba viajar.

La imagen de portada también puede llevar datos incrustados por la cámara o el programa de diseño. Expórtala limpia. Y no subas a un servicio en línea de edición de etiquetas archivos inéditos sin autorización.

### Qué mira quien cataloga

Una bibliotecaria que incorpora el audiolibro necesita identificar sin ambigüedad: título, responsabilidad de cada persona, editor, año, duración, idioma, identificador y soporte o forma de acceso. Pensar en ella es una buena prueba: si tu ficha responde a esas preguntas, también sirve a la mayoría de oyentes. Si obliga a adivinar quién narra o si es abreviada, falla a ambos.

### Créditos hablados: el metadato que se oye

Los créditos de apertura y de cierre son datos dichos en voz alta. Suelen incluir título, subtítulo, autoría y narración al principio, y al final el fin de la obra, los avisos de derechos que correspondan y quién produjo. Qué se exige y en qué orden depende del canal; redáctalos leyendo su requisito y tomando cada nombre de la hoja maestra.

Tienen dos particularidades. Cambiar un dato hablado cuesta una nueva grabación, así que conviene aprobarlos por escrito antes. Y el oyente sin pantalla solo sabe quién narra por lo que oye. Incluye a la narradora, a la traductora si la hay y la indicación de versión íntegra o abreviada cuando proceda. Evita leer direcciones largas o listas de redes sociales: no se retienen y algunos canales no las admiten.

**Ejemplo ficticio.** «Oficios del muelle. Crónicas de Punta Cardeña. De Julián Ferreiro. Narrado por Nadia Soler». Al cierre: «Has escuchado Oficios del muelle, en versión íntegra». El resto de avisos se añade según el contrato.

### La muestra

La muestra es la puerta de entrada y también es un archivo con datos. Elige un fragmento que represente la obra: la voz, el tono y algo de su interés, sin destripar un final. Debe empezar en un lugar comprensible sin contexto y terminar en una frontera natural. Algunos canales la generan solos a partir del comienzo, y entonces el primer capítulo, con sus preliminares, pesa el doble; otros permiten subirla. Infórmate.

Nómbrala claramente para que no se confunda con un capítulo, masterízala con la misma cadena y anota en la hoja de dónde se extrajo, con minuto de inicio y fin.

### Cuando varias ediciones comparten ficha

Puede ocurrir que un canal agrupe por error la grabación de una obra con la de otra que se llama igual, o que junte la versión abreviada con la íntegra. Las pistas son reseñas que hablan de otra cosa, una duración que no corresponde o una portada ajena. Reúne los identificadores de ambas y pide la separación con los datos en la mano. Para prevenirlo, sirven un identificador propio, el subtítulo y el nombre de quien narra.

### Probar en reproductores distintos

Lo que se ve bien en un programa puede verse mal en otro. Unos ordenan por número de pista, otros por nombre de archivo, algunos por fecha de copia. Unos muestran la imagen incrustada y otros buscan un archivo suelto en la carpeta. Algunos tratan cada capítulo como una canción y lo mezclan al azar si el usuario tiene activado el modo aleatorio.

Si vendes archivos directamente, prueba al menos en un teléfono de cada sistema común y en un ordenador, con una copia limpia descargada como lo haría el comprador. Comprueba el orden, los nombres visibles, la portada, que la posición se recuerda y que los caracteres con tilde se ven correctamente. Si los acentos aparecen como símbolos extraños, suele haber un problema con la codificación de texto de las etiquetas, que se corrige eligiendo una codificación compatible al escribirlas y volviendo a probar.

Acompaña la descarga con instrucciones breves sobre cómo escuchar. Evita muchas consultas y reconoce que no todo el mundo sabe mover una carpeta de audio a su teléfono. Si las instrucciones son largas, es señal de que el formato de entrega necesita revisarse.

### El coste de un dato tardío

Corregir antes de publicar es editar una celda. Después puede implicar volver a enviar archivos, esperar revisiones, convivir semanas con dos versiones y explicar el error a quien lo sufre. Por eso la revisión de la hoja maestra merece un momento propio en el calendario, con otra persona leyendo nombres y títulos letra por letra, y no los cinco minutos previos al envío.

### La prueba de la petición en una biblioteca

Antes de dar la hoja por cerrada, imagina que alguien pide tu audiolibro en un mostrador sin tener el enlace. Dirá, quizá, «el de los calafates que narra una mujer del pueblo». ¿Podría encontrarlo quien atiende? Depende de que el subtítulo, la materia, la descripción y el nombre de la narradora contengan lo que una persona recuerda. Escribe tres formas en que alguien podría pedir tu obra y comprueba que cada una tiene un dato que responde. Si ninguna lo hace, la ficha describe el libro como lo ve quien lo produjo y no como lo busca quien lo quiere.

No conviertas esta prueba en una lista de trucos. Se trata de describir con las palabras que la obra justifica. Añadir términos ajenos para aparecer en más búsquedas produce el efecto contrario: la gente llega, no encuentra lo que buscaba y se va con una impresión peor.

### Quién puede cambiar un dato

Una hoja maestra sin dueño se llena de correcciones cruzadas. Asigna a una persona la última palabra y pide que los cambios lleguen con su motivo y su fuente: el contrato para los nombres y derechos, el archivo medido para la duración, la autora o el autor para la sinopsis que lo interpreta. Cuando alguien corrige algo directamente en un canal, la corrección debe volver a la hoja el mismo día, porque de lo contrario el siguiente envío restaurará el error. Revisa también quién tiene acceso a las cuentas de publicación y qué ocurre si esa persona no está. Un dato bien escrito que nadie puede actualizar acaba siendo un dato falso en cuanto cambian el precio, la disponibilidad o un nombre.

## Ejemplo guiado

### Caso 1: arreglar la ficha de Julián

**Paso 1, listar errores.** Apellido del autor mal escrito, narradora con dos nombres, capítulos desordenados, portada estirada, versión audio difícil de encontrar.

**Paso 2, buscar la causa.** Cada persona escribió los datos de memoria en un formulario distinto. Los archivos se llamaban `cap1`, `cap2`, `cap10`. La portada se adaptó con prisas.

**Paso 3, crear la hoja maestra.** Con el contrato delante se fijan las grafías. Se pregunta a Nadia cómo quiere figurar; responde «Nadia Soler».

**Paso 4, renombrar y etiquetar.** Ceros delante, nombres con el título del capítulo, etiquetas coherentes. Se guarda una tabla de correspondencia con los nombres anteriores.

**Paso 5, rehacer la portada.** Cuadrada, recompuesta, con permiso confirmado de la ilustradora.

**Paso 6, pedir la corrección.** Teresa envía al canal el identificador del título y los campos exactos. Anota la fecha y revisa una semana después.

**Paso 7, comprobar.** Busca «Ferreiro» y aparece. El orden de capítulos es correcto. La edición impresa y la sonora quedan relacionadas tras pedirlo.

### Caso 2: una sinopsis que no sirve

Texto inventado: «El audiolibro más esperado. Una obra maestra imprescindible sobre el mar que te cambiará la vida». No dice quién narra, de qué trata, cuánto dura ni para quién. Reescritura: «Doce crónicas independientes sobre los oficios del muelle de Punta Cardeña: redes, calafates, lonja. Narradas por Nadia Soler. Versión íntegra, con complemento descargable de tablas». Es menos grandilocuente y permite decidir.

### Caso 3: el comentario que se escapó

Caso inventado. Antes de la venta directa, Teresa abre las etiquetas de los archivos finales. En el campo de comentarios de tres capítulos aparece una nota interna de Bruno: «ojo, Nadia se equivoca en el apellido, revisar». En otro figura como artista el nombre de usuario del portátil. Nada de eso se veía en la lista de archivos ni en el reproductor de la editora.

Borra los campos, fija en el editor una plantilla de etiquetas con los valores de la hoja maestra y añade a la verificación previa un paso: abrir las etiquetas de todos los archivos con un programa que muestre todos los campos, no solo los principales. Exporta de nuevo, comprueba que los niveles no han cambiado y anota la versión. El error era pequeño y habría viajado a cada comprador.

### Qué enseñan estos casos

En los tres casos la solución no fue escribir más datos, sino decidir de dónde sale cada uno y revisarlo donde otra persona lo va a ver. Una ficha se corrige en la hoja maestra y después en cada destino; una sinopsis se prueba preguntando qué entendió quien la leyó; una etiqueta se comprueba abriendo el archivo exportado. Cuando repitas el ejercicio con tu obra, anota junto a cada corrección cómo la habrías detectado antes de publicar. Esa lista breve es tu control para el siguiente envío.

## Práctica

### Taller: hoja de metadatos y carpetas

**Materiales.** Archivos del capítulo o una lista simulada de un libro completo, editor de etiquetas o el propio editor de audio, hoja de cálculo, portada de prueba.

**Tiempo.** Unas dos horas.

1. **Hoja maestra (40 minutos).** Todos los campos de los cuatro grupos, con aprobación.
2. **Nombres (20 minutos).** Regla escrita y aplicada a doce archivos.
3. **Etiquetas (20 minutos).** Incrustar y comprobar en dos reproductores.
4. **Portada (15 minutos).** Versión cuadrada, vista en miniatura.
5. **Carpetas (10 minutos).** Crear la estructura.
6. **Prueba ciega (15 minutos).** Otra persona busca un capítulo concreto y dice quién narra.

**Entregables.** `metadatos-audiolibro.md`, `estructura-de-archivos.md` y capturas de los reproductores.

## Ejercicios

### 1. Caza de incoherencias

Recibe una ficha, unos créditos grabados y una portada con cinco diferencias sembradas por otra persona.

**Criterio:** encuentras al menos cuatro y dices cuál es la fuente correcta. **Pista:** la fuente es la hoja maestra o el contrato, no la mayoría.

### 2. Orden

Nombra treinta archivos para que se ordenen bien en cualquier reproductor.

**Criterio:** la lista ordenada alfabéticamente coincide con el libro. **Solución comentada:** dos cifras fijas al comienzo, créditos con 00 y el número más alto, sin artículos ni tildes que alteren el orden.

### 3. Sinopsis honesta

Escribe una sinopsis de 80 palabras para audio.

**Criterio:** dice tema, narración, versión y público sin superlativos. **Pista:** responde a lo que preguntaría un bibliotecario.

### 4. Materias y claves

Propón dos categorías y ocho palabras clave.

**Criterio:** todas describen contenido real. **Pista:** descarta las que solo sirven para atraer a quien busca otra cosa.

### 5. Corrección trazable

Redacta la petición de corrección a un canal.

**Criterio:** incluye identificador, campo, valor actual, valor correcto y prueba. **Pista:** una captura fechada ayuda.

### 6. Registro de cambios

Corrige tres datos de tu hoja y documenta cada cambio con sus destinos.

**Criterio:** para cada cambio se ve qué copias están actualizadas y cuáles no. **Pista:** enumera los destinos antes de tocar el primero: etiquetas, formulario de cada canal, página propia, créditos y portada.

### 7. Créditos y muestra

Redacta los créditos de apertura y cierre de tu obra y elige la muestra con su minuto de inicio y fin.

**Criterio:** cada nombre coincide con la hoja maestra, los créditos se entienden sin pantalla y la muestra se comprende sin contexto. **Pista:** dásela a alguien que no conozca el libro y pregunta de qué cree que trata.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Nombres con grafías distintas | Se escriben de memoria | Hoja maestra y copiar |
| Capítulos desordenados | Numeración sin ceros | Dos o tres cifras fijas |
| Datos bien en el archivo y mal en la tienda | Formulario descuidado | Revisar lo publicado |
| Mismo identificador para dos formatos | Se reutiliza el del impreso | Uno por producto, según la agencia y el canal |
| Portada ilegible | Recorte del impreso | Recomponer en cuadrado |
| Promesas en el título | Afán de promoción | Título limpio; lo demás, en su campo |

El error con más consecuencias es declarar derechos o territorios que no se tienen. El más visible, los nombres mal escritos, que además dañan a la persona acreditada. Trata su corrección como urgente.

## Autoevaluación

**1. ¿Por qué una sola hoja maestra?**

<details><summary>Respuesta</summary>

Para que cada dato se decida una vez y todas las copias coincidan; corregir es cambiar la fuente y propagar.

</details>

**2. ¿Qué límite tienen las etiquetas incrustadas?**

<details><summary>Respuesta</summary>

Muchos canales las ignoran y muestran los datos de su formulario. Sirven sobre todo cuando el archivo circula fuera.

</details>

**3. ¿Por qué `2` va después de `10`?**

<details><summary>Respuesta</summary>

Porque el orden alfabético compara carácter a carácter. Con `02` y `10` se ordenan bien.

</details>

**4. ¿Comparten ISBN el impreso y el audio?**

<details><summary>Respuesta</summary>

La práctica general es asignar uno por formato; las condiciones dependen de la agencia del país y del canal.

</details>

**5. ¿Qué declaras sobre accesibilidad?**

<details><summary>Respuesta</summary>

Solo lo comprobado: navegación, complemento, transcripción si existe y tipo de voz.

</details>

**6. ¿Cómo verificas que el título se puede encontrar?**

<details><summary>Respuesta</summary>

Buscándolo como oyente por título, autor y narración, desde un dispositivo corriente y sin sesión de editor.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Metadatos | metadata | Datos que describen una obra o sus archivos. |
| Hoja maestra | master metadata sheet | Registro único del que se copian los datos. |
| Etiqueta incrustada | embedded tag | Dato guardado dentro del archivo de audio. |
| ISBN | ISBN | Número internacional que identifica un producto editorial. |
| Materia | subject category | Categoría temática asignada según un esquema. |
| Manifiesto | manifest | Archivo que declara los recursos y el orden de una publicación. |
| Complemento | supplement | Material que acompaña al audio. |

## Evidencia y criterio de aceptación

El artefacto es la hoja de metadatos completa y la estructura de carpetas y nombres.

Lista de verificación:

- Están los cuatro grupos de datos.
- Los nombres coinciden con los contratos y con los créditos grabados.
- La duración sale de los archivos.
- Los nombres de archivo se ordenan bien.
- Hay tabla de correspondencia entre nombres de trabajo y de entrega.
- La portada se probó en miniatura y su licencia está confirmada o pendiente.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Completitud | Faltan campos | Todos los necesarios | Con fuente y aprobación |
| Orden | Desorden posible | Regla aplicada | Probado en dos reproductores |
| Honestidad | Promesas o categorías engañosas | Descripción fiel | Incluye accesibilidad comprobada |

## Límites

Una ficha completa y correcta facilita que la obra se encuentre, pero no asegura que se encuentre. La visibilidad depende también de la demanda, de la competencia, de cómo cada canal ordene sus resultados y de la promoción. Tampoco controlas todo lo que ocurre con tus datos: distribuidores y tiendas los transforman, recortan campos largos, aplican sus propias categorías o conservan durante un tiempo la versión antigua. Por eso la comprobación de lo publicado no se hace una sola vez. Programa una revisión a las pocas semanas y otra pasado un tiempo, sobre todo después de cambiar de proveedor o de corregir un campo importante, y conserva pruebas fechadas de lo que enviaste.

No se enseña ONIX ni los sistemas internos de cada canal. Las reglas sobre portadas, identificadores y campos cambian y se consultan. Las prácticas de ISBN dependen del país.

Sobre inteligencia artificial: puede proponer sinopsis y palabras clave, pero inventa contenidos, premios o comparaciones; revisa cada frase contra la obra y declara el uso cuando corresponda. Sobre ética: no uses nombres ajenos como reclamo. Sobre privacidad: no publiques datos personales más allá del crédito. Sobre derechos: los créditos y las licencias deben corresponder a los contratos, y esto no es asesoría legal.

### ¿Qué pongo si el narrador usa seudónimo?

El nombre que figure en su contrato como crédito público. Guarda el nombre legal solo donde haga falta para pagos y derechos, con acceso restringido.

### ¿Puedo cambiar la sinopsis después?

Muchos canales lo permiten. Cambia primero la hoja maestra y anota la fecha, para que las demás copias se actualicen y para saber qué versión estaba publicada.

### ¿Hace falta rellenar campos que nadie va a ver?

Rellena los que sirven para la gestión, como territorios, titulares, licencias y fechas, aunque no se publiquen. Son los que alguien buscará cuando haya una reclamación, una renovación o una liquidación que no cuadra. Los campos opcionales que no puedas sostener con un dato cierto es mejor dejarlos vacíos que completarlos por apariencia.

### ¿Quién aprueba la hoja maestra?

Alguien con autoridad editorial, con la conformidad de las personas acreditadas sobre su propio nombre. Deja constancia de la fecha. Sin una aprobación clara, cada discrepancia posterior se vuelve a discutir desde el principio.

### ¿Qué hago si un canal cambia mi título o mi categoría?

Averigua primero por qué: puede haber una regla sobre signos, longitud o palabras promocionales. Si el cambio altera la identificación de la obra o confunde al oyente, pide la corrección por escrito con la fuente, que es la portada y el contrato. Si es una limitación del sistema, anótala en la hoja como excepción de ese destino para que nadie intente arreglarla cada mes.

## Fuentes

- W3C, *Audiobooks*, recomendación de 2020. Qué respalda: manifiesto, orden de lectura, duraciones, narración y portada de una publicación de audio (oficial, consultada el 2026-12-26).
- Agencia Internacional del ISBN, manual del usuario. Qué respalda: asignación de identificadores distintos a formatos distintos (sugerida, no consultada en esta versión).
- EDItEUR, *ONIX for Books*. Qué respalda: existencia de un formato de intercambio de metadatos del sector (sugerida, no consultada en esta versión).
- EDItEUR, *Thema*. Qué respalda: un esquema internacional de materias (sugerida, no consultada en esta versión).
- ID3.org, especificación de etiquetas ID3. Qué respalda: los campos incrustados en MP3 (sugerida, no consultada en esta versión).
- ACX (Audible), requisitos de portada y de entrega. Qué respalda: que la portada de audio tiene condiciones propias (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Esta clase aplica al audio lo que se estudia en Metadatos, identificadores y descubribilidad. Los nombres y medidas se comprueban con Estándares técnicos de entrega (ACX y otros), y la ficha es el punto de partida de Marketing de audiolibros. La información de accesibilidad se amplía en Accesibilidad en audio y los avisos de derechos en Derechos de audio y contratos con narradores.

El siguiente paso es Podcast narrativo y ficción sonora. Hasta aquí has seguido un libro leído por una voz. Ahora verás qué pasa cuando el sonido deja de ser solo el vehículo del texto y pasa a contar.

---

<div align="center">

**[← Clase 35.09](../../35/09/README.md) · [📘 Bloque 35](../../../partes/35-audiolibro-y-oralidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 35.11 →](../../35/11/README.md)**

[⏮ Bloque 34](../../../partes/34-psicologia-del-lector.md) · [Bloque 36 ⏭](../../../partes/36-propiedad-intelectual-y-derechos.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
