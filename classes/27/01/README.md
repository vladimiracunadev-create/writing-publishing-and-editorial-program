<div align="center">

# 📗 Clase 27.01 — Qué son los metadatos y por qué importan

**Bloque 27 · Metadatos, identificadores y descubribilidad · clase 1 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 26.22 (otro bloque)](../../26/22/README.md) · [📘 Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 27.02 →](../../27/02/README.md)**

[⏮ Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [Bloque 28 ⏭](../../../partes/28-publicacion-cientifica-y-editorial-academica.md)

</div>

---

**Roles que más usan esta parte:** [Redactor/a y copywriter](../../../roles/redactor-copywriter.md) · [Indexador/a y documentalista](../../../roles/indexador-documentalista.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md) · [Especialista en metadatos e ONIX](../../../roles/especialista-metadatos-onix.md) · [Bibliotecario/a y catalogador/a](../../../roles/bibliotecario-catalogador.md)

## Antes de empezar

Llegas a este bloque sabiendo qué es un libro como producto, con sus formatos, ediciones y tiradas, y habiendo visto en el bloque de publicación digital que un archivo EPUB guarda información sobre sí mismo. También traes una experiencia cotidiana que ahora vas a mirar con lupa: has buscado un libro en una tienda, en una biblioteca o en un buscador, y has confiado en lo que viste para decidir si era el que querías.

El caso que seguiremos es inventado. Julia Sandoval dirige una editorial de tres personas, Ediciones Tres Orillas, y acaba de publicar la novela *La sal de los tejados*, de una autora ficticia llamada Berta Ocaña. Salió en tapa blanda y en EPUB. Dos semanas después, una librera le escribe: en la web de su distribuidor la novela aparece con el título cortado, sin subtítulo y con otra fecha; en el catálogo de una biblioteca figura con un apellido distinto; en una tienda digital, el EPUB muestra como descripción la de un libro de cocina. El libro está bien escrito, bien corregido y bien impreso. Lo que falla es la información que viaja con él.

Al terminar la clase habrás producido un archivo `inventario-metadatos.md` con los metadatos de un libro real que tengas a mano, clasificados en descriptivos, administrativos y técnicos, con la procedencia de cada dato y una nota sobre quién lo usa. Es el primer ladrillo de la ficha maestra que irás completando en todo el bloque.

## Resultados de aprendizaje

Al terminar podrás:

1. Explicar qué es un metadato con un ejemplo de libro y distinguirlo del contenido que describe.
2. Clasificar un conjunto de datos en descriptivos, administrativos y técnicos, y justificar los casos dudosos.
3. Identificar quién usa cada dato (lectora, librería, biblioteca, buscador, distribuidora, sistema) y para qué.
4. Diferenciar un campo ausente, uno incorrecto y uno que no corresponde.
5. Explicar por qué una ficha maestra reduce contradicciones entre canales.
6. Redactar un inventario con procedencia, de modo que otra persona pueda comprobar cada dato.
7. Reconocer cuándo un problema que parece de ventas o de diseño es en realidad un problema de datos.

## Por qué importa

El problema de Julia no es raro. Un libro puede estar perfecto y aun así ser invisible o mostrarse mal, porque casi ninguna persona lo encontrará hojeándolo en el depósito. La mayoría llegará a él a través de una ficha: una línea en un catálogo, un resultado de búsqueda, un registro que una librería descarga para pedir ejemplares. Si la ficha miente, se contradice o está vacía, el libro real queda detrás de una puerta cerrada.

Los costes son concretos y de naturaleza distinta. Un precio equivocado obliga a devoluciones y discusiones. Un formato mal indicado hace que alguien compre una edición que no puede leer. Una materia errónea coloca la novela junto a manuales técnicos. Una fecha de publicación contradictoria rompe la confianza de la librería que iba a preparar una presentación. Ninguno de estos fallos aparece al corregir pruebas, porque las pruebas revisan el libro y no el registro.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Qué es un metadato | Describe o gobierna un objeto que no es él mismo | Obliga a tratar la ficha como un producto de trabajo propio |
| Tres familias | Cada dato responde una pregunta distinta | Permite repartir responsables y saber qué verificar |
| Quién lo usa | Cada sistema filtra, ordena y muestra a su modo | Un dato correcto puede no verse donde esperabas |
| Fuente de verdad | Un único origen del que salen las copias | Evita que cada canal cuente una historia distinta |
| Calidad | Completitud, exactitud, coherencia y actualidad | Convierte «se ve raro» en un error localizable |

## La idea, paso a paso

### Un metadato no es el libro

Un **dato** es un hecho suelto expresado con signos: «2026», «148 mm», «Berta Ocaña». Un **metadato** es un dato que se usa para describir, localizar, gestionar o interpretar otra cosa. «Berta Ocaña» es un nombre; cuando lo escribes en la casilla «autora» de la ficha de *La sal de los tejados*, pasa a ser un metadato sobre esa novela. La diferencia está en la función y en la relación que declaras.

Conviene separar el objeto de su descripción. El objeto es la novela, o mejor dicho, una manifestación concreta de ella: el ejemplar en tapa blanda de 224 páginas, o el archivo EPUB. La descripción es un conjunto de afirmaciones sobre ese objeto. Puedes cambiar la descripción sin tocar el libro y el libro sin actualizar la descripción. De ese desfase nacen muchos problemas: se hizo una segunda impresión con una dedicatoria nueva y 8 páginas más, y la ficha siguió diciendo 224.

Un **registro** es el conjunto ordenado de metadatos de un objeto. Una ficha de tienda es un registro; una entrada de catálogo de biblioteca es otro; una fila de tu hoja de cálculo, un tercero. Los tres pueden hablar del mismo libro y no decir lo mismo, no solo por errores, sino porque cada uno contesta preguntas diferentes.

**Contraejemplo.** El texto del capítulo primero no es un metadato del libro: es parte de la obra. Un fragmento de muestra que la tienda ofrece es contenido reproducido, no descripción. En cambio, la frase «incluye un glosario de términos marineros» sí es un metadato, porque afirma algo sobre el contenido. La frontera se vuelve borrosa en casos como el índice: es parte del libro y a la vez se copia en la ficha para describirlo. No hace falta resolver una discusión de filósofos; basta preguntar qué función cumple ese texto en el lugar donde lo pones.

### Tres familias de preguntas

Para ordenar los datos de un libro ayuda agruparlos en tres familias según la pregunta que responden. No es la única clasificación posible; algunas tradiciones bibliotecarias distinguen además metadatos estructurales, que describen cómo se relacionan las partes de un objeto, como el orden de los capítulos, y metadatos de preservación. Para empezar, tres grupos son manejables.

Los **metadatos descriptivos** contestan qué es esto y de qué trata. Título, subtítulo, nombre de la serie y número dentro de ella, personas que contribuyen y su función (autoría, traducción, ilustración, prólogo), lengua, materia, palabras clave, público al que se dirige, sinopsis, reseñas autorizadas. Sirven para encontrar y para elegir.

Los **metadatos administrativos** contestan cómo se gestiona: editorial y sello, fecha de publicación, precio y moneda, territorios donde se puede vender, disponibilidad (en catálogo, agotado, próximo a salir), condiciones de devolución, titularidad y licencias. Sirven para vender, distribuir, reponer y respetar derechos.

Los **metadatos técnicos** contestan cómo es el objeto físico o digital: formato de producto (tapa blanda, tapa dura, EPUB, audiolibro), medidas, peso, número de páginas o duración, tipo de archivo y tamaño, rasgos de accesibilidad presentes en un archivo. Sirven para fabricar, enviar, almacenar y usar.

![Tres columnas que comparan metadatos descriptivos, administrativos y técnicos según la pregunta que responden y quién los usa](../../../assets/diagramas/clases/27-01-1.svg)

La figura coloca las tres familias lado a lado y muestra que cada una responde a una pregunta diferente. La conclusión útil es práctica: si sabes qué pregunta responde un campo, sabes a quién consultar para verificarlo. La descripción se comprueba contra el texto y con quien escribe; lo administrativo, contra contratos y decisiones comerciales; lo técnico, midiendo el objeto o inspeccionando el archivo. Deja de valer si imaginas tres cajones cerrados: hay datos que caben en dos. El ISBN identifica, y eso sirve a la vez para describir, gestionar y distinguir el formato; la accesibilidad de un EPUB es técnica en su evidencia y descriptiva en el modo en que se le muestra a una lectora.

### Los casos que hacen dudar

La dificultad habitual está en esos cruces. Tomemos cuatro.

El **formato** «EPUB» describe lo que se vende, condiciona con qué aparato se lee (técnico) y puede fijar un precio distinto (administrativo). Clasifícalo según el uso que le estés dando, y si en tu inventario solo admites una casilla, escribe la principal y una nota.

La **lengua** parece puramente descriptiva. En un libro bilingüe, además, decide en qué mercados tiene sentido ofrecerlo y qué fuente tipográfica necesita. La principal sigue siendo descriptiva.

El **número de páginas** describe el volumen y a la vez es técnico porque determina el grosor del lomo y el peso. Una diferencia de pocas páginas puede no importar a quien lee y sí al cálculo de envío.

La **licencia** de un libro de acceso abierto es administrativa, pero una lectora la necesita para saber si puede copiar un capítulo en una clase. El dato administrativo se vuelve descriptivo al llegar al público.

La regla de trabajo no consiste en acertar una etiqueta sagrada, sino en dejar escrito por qué la pusiste. Un inventario sin justificaciones se discute eternamente; con ellas, el desacuerdo se resuelve mirando el uso.

### Quién lee tus metadatos

Aquí está la segunda idea importante: casi nunca lee tu ficha solo una persona. Primero la lee un sistema, y ese sistema decide qué parte muestra y a quién.

Una **tienda en línea** usa el título y las palabras clave para responder búsquedas, las categorías para colocar el libro en estantes virtuales, el precio para ordenar resultados y filtrar, y la descripción para que alguien decida comprar. Puede truncar campos largos, ignorar un campo que no usa o rellenar lo que falta con información de otra fuente.

Una **librería física** y su sistema de gestión usan el identificador para pedir el libro, el precio y el descuento para calcular su margen, la disponibilidad para no prometer lo que no llega, y las medidas para ubicarlo. A menudo no verán tu sinopsis completa.

Una **biblioteca** construye su propio registro siguiendo normas de catalogación. Puede tomar tus datos como punto de partida y corregirlos, añadir materias de su vocabulario y unificar tu nombre de autora con una forma ya establecida. No verá el texto comercial como lo ves tú, y es normal.

Un **buscador general** lee las páginas web donde aparece el libro. Si la página declara los datos de forma estructurada, puede entender que un número es un precio y que un nombre es una autoría. Aun así decide por su cuenta qué muestra.

Una **distribuidora o mayorista** usa los datos para almacenar, facturar y reponer. Un peso mal indicado altera el coste de envío y, por tanto, su relación comercial contigo.

El punto que conviene retener: **el emisor no controla la presentación**. Tú controlas lo que afirmas y la forma en que lo estructuras. Cómo se ve depende de las reglas de cada receptor, que además cambian. Por eso, después de enviar datos, hay que mirar el resultado publicado y no suponerlo.

### El viaje de un dato

Sigamos la fecha de publicación de la novela de Berta. Julia decide que sale el 14 de marzo. La anota en un correo a la imprenta, después en la hoja de la editorial, después en la plataforma de la tienda digital y en el formulario de la distribuidora. Cuando la imprenta retrasa la entrega, Julia cambia la hoja y la tienda, pero olvida el formulario. La distribuidora mantiene marzo; la tienda dice abril. La librera planifica una presentación para una fecha en la que no habrá ejemplares.

![Secuencia de cinco pasos por la que un dato del libro pasa de la ficha maestra a la persona que busca](../../../assets/diagramas/clases/27-01-2.svg)

El flujo muestra que el dato no viaja solo: en cada paso alguien lo copia, lo traduce o lo interpreta. Cada copia es una ocasión de divergencia. La conclusión que sostiene es que el control debe ponerse al principio, donde el dato se decide, y al final, donde se comprueba cómo quedó publicado. Deja de valer como descripción exacta cuando varios receptores se alimentan unos de otros: una tienda puede tomar datos de una base intermedia que a su vez recibió los de la distribuidora, y entonces el camino se vuelve una red. En ese caso, un error corregido en el origen puede tardar en desaparecer o no desaparecer nunca de una copia vieja.

### La fuente de verdad

Una **ficha maestra** es el registro donde se decide cada dato y desde el que se generan las demás versiones. No es necesariamente un programa sofisticado: puede ser una hoja de cálculo con una fila por formato y una columna por campo, con la fecha de última revisión y el nombre de quien responde.

Funciona porque cambia la dirección del flujo. Sin ficha maestra, las correcciones se hacen donde alguien vio el error y se quedan allí. Con ella, se corrige en el origen y se vuelve a enviar. El coste es disciplina: hay que resistir la tentación de arreglar a mano la web de la tienda porque «es más rápido». Si lo haces, la próxima actualización automática pisará tu arreglo o, peor, tu arreglo convivirá con datos distintos en otros sitios.

Julia, por ejemplo, define estas columnas: identificador, formato, título, subtítulo, autoría con función, lengua, fecha de publicación, precio con moneda, materia, descripción corta, descripción larga, medidas, peso, páginas, derechos, estado, responsable y fecha de revisión. Todavía no necesita todas; sí necesita saber cuál es obligatoria para cada canal.

**Límite.** Una sola fuente de verdad no significa una sola forma de cada dato. La descripción larga para la tienda y la breve para el catálogo pueden coexistir en la misma ficha como variantes intencionales, con nombres distintos. Lo que no debe coexistir sin explicación son dos valores para la misma pregunta.

### Presente no es correcto

Muchos equipos miden la calidad contando casillas llenas. Es un error tentador. Una casilla llena con un valor falso es peor que una vacía, porque el receptor confía y propaga.

![Cuatro cuadrantes que cruzan si un campo está relleno con si es correcto, para mostrar que la presencia no garantiza calidad](../../../assets/diagramas/clases/27-01-3.svg)

El cuadro separa dos ejes que se suelen mezclar: si el campo tiene valor y si ese valor es adecuado. El cuadrante que más cuidado pide es el de lo relleno e incorrecto, precisamente porque pasa los controles de completitud. También señala que hay vacíos legítimos: un libro que no pertenece a una serie no necesita número de serie, y rellenar «no aplica» con un cero puede provocar que un sistema lo trate como primer tomo. La matriz no sirve para ponderar riesgos: no dice que un precio erróneo y una coma sobrante en la sinopsis pesen igual. Para priorizar hace falta además saber qué rompe la venta o la búsqueda, algo que desarrollarás en Calidad de metadatos y auditoría.

Cuatro preguntas resumen la calidad en esta primera aproximación. ¿Está lo que hace falta (completitud)? ¿Coincide con el objeto y con la realidad (exactitud)? ¿Dice lo mismo en todos los sitios donde debe decirlo (coherencia)? ¿Sigue vigente (actualidad)? La respuesta a la tercera exige comparar; la cuarta, mirar la fecha de revisión.

### De dónde viene cada dato

La procedencia es el metadato del metadato: quién lo afirmó, cuándo y a partir de qué. Parece burocracia hasta que dos fuentes se contradicen. Si la ficha dice 224 páginas y la portadilla de la segunda impresión sugiere 232, necesitas saber si el 224 salió del archivo de composición, de un correo antiguo o de una estimación de la imprenta.

Las fuentes habituales para un libro son: la cubierta y la contracubierta, la portada interior, la página de créditos (también llamada página legal), el archivo final enviado a imprenta, el contrato, la factura de imprenta, la agencia del ISBN y las propias decisiones de la editorial. Ninguna es infalible. La cubierta puede usar un nombre artístico distinto del que figura en el contrato; la página de créditos puede tener una errata. La regla de prudencia es comparar al menos dos fuentes para los datos críticos (identificador, formato, precio, fecha) y anotar cuál manda si difieren.

### Lo que no se puede saber con los datos

Un metadato no garantiza nada sobre el valor de la obra. «Ficción histórica» no dice si la novela es buena. «Accesible» no dice para quién ni con qué pruebas, a menos que se declaren rasgos concretos. «Más vendido» no es un dato descriptivo, sino una afirmación comercial que necesitaría fuente, periodo y lista. Mezclar promoción y descripción es una forma frecuente de dañar un registro: el receptor no puede filtrar con ella y la lectora aprende a desconfiar.

Tampoco los metadatos resuelven problemas de contenido. Si el texto de la solapa promete una intriga que el libro no tiene, corregir la ficha no basta: hay que decidir qué es cierto del libro.

Y hay un límite ético: los datos sobre personas requieren prudencia. Publicar el año de nacimiento de una autora, su lugar de residencia o el nombre civil detrás de un seudónimo no es un campo más. Lo que se puede recoger y publicar depende de la ley aplicable de protección de datos; consulta a quien corresponda antes de añadirlo.

### Cómo se rompe una ficha: cinco averías

Volvamos al correo de la librera y diagnostiquemos. El **título cortado** puede deberse a que el receptor limita caracteres o a que se cargó título y subtítulo en un solo campo y el sistema cortó donde cabía. La causa se distingue mirando lo que se envió: si el título llega entero en tu envío, el problema es del receptor y la solución es repartir título y subtítulo en sus campos.

La **fecha distinta** es un fallo de coherencia: dos copias, dos momentos. La solución es localizar qué copia no recibió la actualización.

El **apellido distinto** en la biblioteca puede no ser un error: la catalogadora puede haber usado una forma autorizada del nombre. Habrá que comparar antes de protestar. Esta idea vuelve en Datos de autoridad y control de nombres.

La **descripción de otro libro** es un fallo grave de exactitud. Probablemente se copió una fila de la hoja y no se sustituyó el campo, o se cargó con un identificador equivocado. El segundo caso es peor porque el fallo podría afectar a otro título.

El **subtítulo ausente** puede deberse a que el canal no lo admite en un campo aparte y lo descarta sin avisar. Aquí la corrección es documentar la regla del canal.

Observa el patrón: cada avería se diagnostica comparando lo que dice el origen, lo que se envió y lo que se publicó. Con dos de esos tres puntos no se sabe dónde nació el error.

### Qué hace cada rol con los metadatos

Como **autora**, te conviene saber que el nombre que firmas, la biografía y la sinopsis que entregas acaban en sistemas que no controlas; acuerda con la editorial cuáles son tus formas preferidas. Como **editora**, decides materia, público y descripción, que requieren haber leído el libro y conocer a quién sirve. Como **responsable de producción**, aportas medidas, páginas y formato reales, no los previstos. Como **comercial**, fijas precio, fecha y disponibilidad y eres quien más rápido detecta que algo quedó desfasado. Como **librera o bibliotecaria**, eres la receptora que encuentra el fallo; una nota precisa («el EPUB del identificador tal muestra la descripción de otro título desde la semana pasada») ayuda mucho más que «está mal la web».

En una editorial de tres personas, una sola hace varios de esos papeles. Precisamente por eso conviene separarlos en la cabeza: quien actúa como comercial al cambiar el precio debe recordar actuar como guardiana de la ficha al registrarlo.

## Ejemplo guiado

### Caso 1: el inventario de la novela

Los datos siguientes son ficticios, igual que los identificadores que se citan, construidos solo para practicar.

Julia abre el libro impreso, la página de créditos, el archivo final y el contrato. Comienza con una lista sin ordenar: *La sal de los tejados*; subtítulo «Una novela de puerto»; Berta Ocaña; Ediciones Tres Orillas; tapa blanda; 978-84-009900-1-5 (inventado); 148 × 210 mm; 224 páginas; 18 euros; 14 de marzo; castellano; novela; una fotografía de cubierta de Tadeo Ferrer; «puerto, familia, contrabando»; derechos de venta en todo el mundo.

**Paso 1: clasificar.** Descriptivos: título, subtítulo, autora, función de la fotografía, lengua, género, palabras clave. Administrativos: editorial, precio, fecha, derechos de venta. Técnicos: formato, medidas, páginas. El identificador lo anota aparte como «identificador (sirve a las tres)».

**Paso 2: añadir procedencia.** Título y subtítulo: portada interior y cubierta, coinciden. Autora: contrato y cubierta; el contrato añade un segundo apellido que la cubierta no usa. Precio: decisión comercial anotada en un correo. Fecha: correo anterior al retraso de imprenta. Páginas: archivo final.

**Paso 3: detectar problemas.** La fecha quedó obsoleta; el dato vigente es el 4 de abril según el nuevo aviso de la imprenta, pero Julia no lo tenía en la hoja. El segundo apellido del contrato no debe publicarse sin acuerdo: la autora firma con uno solo. Falta el peso, que la distribuidora exige.

**Paso 4: antes y después.** Antes, la fila de la hoja decía «Sal de los tejados (novela), B. Ocaña López, 14/3, 18». Después dice:

> Título: La sal de los tejados. Subtítulo: Una novela de puerto. Autora: Berta Ocaña (forma de portada). Formato: tapa blanda, 148 × 210 mm, 224 páginas, peso: pendiente de pesar tres ejemplares. Precio: 18,00 EUR. Publicación: 4 de abril de 2026 (aviso de imprenta del 20 de marzo). Lengua: castellano. Materia: novela; puerto, familia, contrabando. Responsable: J. Sandoval. Revisado: 22 de marzo.

El cambio no es cosmético. La nueva versión permite a otra persona verificar cada afirmación y saber qué falta.

### Caso 2: el mensaje a la distribuidora

Julia compara su ficha con la web de la distribuidora y encuentra tres diferencias. Redacta un mensaje, que también es ficticio:

> «Para el identificador 978-84-009900-1-5 (tapa blanda), su ficha muestra publicación el 14 de marzo y el subtítulo no aparece. El dato vigente es 4 de abril y el subtítulo es "Una novela de puerto". Adjunto la ficha actualizada en su plantilla. ¿Pueden confirmar en qué fecha se actualizará y si el subtítulo tiene un campo propio en su sistema?».

El mensaje identifica el objeto sin ambigüedad, dice qué está mal, qué es correcto, adjunta la evidencia y pregunta por la causa. No acusa a nadie, porque todavía no sabe si el error nació en su envío o en el sistema receptor.

## Práctica

### Taller: inventario de un libro real

**Materiales.** Un libro impreso que tengas a mano, su página de créditos, una búsqueda de ese título en al menos una tienda y un catálogo de biblioteca (nacional, pública o universitaria), y una hoja de cálculo.

**Tiempo.** Unos 75 minutos.

1. **Recolección (20 min).** Copia del objeto todos los datos que encuentres, sin ordenar. Anota de dónde sale cada uno: cubierta, portadilla, créditos, contracubierta.
2. **Clasificación (15 min).** Crea las columnas «campo», «valor», «familia», «fuente», «quién lo usa», «nota». Asigna una familia a cada fila y justifica al menos tres casos dudosos.
3. **Comparación (20 min).** Busca el mismo ISBN en una tienda y en un catálogo. Añade columnas con los valores que muestran. Marca cada diferencia como error probable, variante legítima o dato ausente.
4. **Huecos (10 min).** Anota qué datos faltan que un comprador o una bibliotecaria podrían necesitar.
5. **Síntesis (10 min).** Escribe cinco líneas: el fallo más grave, la causa probable y a quién informarías.

**Entregables.** `inventario-metadatos.md` (o la hoja exportada) y `diferencias.md` con la comparación. No copies descripciones completas de terceros: anota solo las primeras palabras para identificarlas y la fecha en que las consultaste.

## Ejercicios

### 1. Dato o metadato

Para cada elemento, di si es parte del contenido o un metadato y por qué: (a) la dedicatoria impresa; (b) «con 40 ilustraciones a color» en la contracubierta; (c) el texto del prólogo; (d) el número de edición en los créditos.

**Criterio de aceptación:** cuatro respuestas con razón sobre la función. **Pista:** (b) y (d) afirman algo sobre el objeto; (a) y (c) son texto de la obra, aunque alguien pueda copiarlos en una ficha.

### 2. Las tres familias

Clasifica: idioma, depósito legal, peso, sinopsis, territorio de venta, duración de un audiolibro, seudónimo, tamaño del archivo.

**Criterio:** cada uno con una familia y al menos dos casos marcados como compartidos. **Solución comentada:** peso, duración y tamaño son técnicos; sinopsis, idioma y seudónimo, descriptivos; territorio y depósito legal se gestionan y por eso son administrativos, aunque el depósito legal además identifica un trámite que depende de la ley aplicable.

### 3. El diagnóstico de tres puntos

Una tienda muestra «3.ª edición» y tu ficha maestra dice «2.ª edición». Escribe qué comprobarías y en qué orden.

**Criterio:** compara origen, envío y publicación, y no afirma la causa antes de verlos. **Pista:** el primer dato que necesitas es la página de créditos del ejemplar en venta.

### 4. Campo ausente o no aplicable

Para un libro de poesía sin serie, sin traducción y sin ilustraciones, decide qué hacer con los campos «número de serie», «traductor» e «ilustrador».

**Criterio:** explicas por qué no rellenar con ceros ni guiones y cómo dejarlo constar. **Pista:** si tu hoja exige valor, usa una columna de estado «no aplica» y nunca un número.

### 5. Ficha contradictoria

Recibes dos versiones de un registro: una dice 15,50 euros y tapa dura; la otra, 15,50 euros y tapa blanda, con el mismo identificador. Explica qué es imposible y qué haces.

**Criterio:** reconoces que un identificador debe referir un solo formato y que el formato se comprueba en el objeto. **Pista:** si el identificador se usó para los dos, hay un problema de asignación que verás en ISBN: estructura, asignación y errores.

### 6. Mensaje de corrección

Redacta un aviso de no más de 120 palabras a una biblioteca donde el nombre de la autora aparece con un apellido adicional.

**Criterio:** identifica el ejemplar, expone las dos formas, pide criterio en lugar de exigir el cambio. **Pista:** la biblioteca puede tener razones normativas que desconoces.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| La ficha dice cosas distintas en cada sitio | Se corrige donde se vio el fallo | Corregir en la ficha maestra y volver a enviar |
| Casillas llenas y libro que no aparece | Se midió completitud, no exactitud | Contrastar valores con el objeto y revisar materia y términos |
| Sinopsis llena de elogios | Se confunde promoción con descripción | Describir el contenido y dejar juicios atribuidos y con fuente |
| Cero o guion en campos que no aplican | Se quiere que no quede ningún hueco | Marcar «no aplica» sin inventar valores |
| Nadie sabe de dónde salió un dato | Se copió sin anotar la procedencia | Registrar fuente y fecha de revisión en la propia ficha |
| Se publican datos personales innecesarios | Se vuelca el contrato en la ficha | Publicar solo lo acordado y pertinente |

El error más caro suele ser el segundo, porque un equipo se siente tranquilo al ver la hoja completa. La sensación de orden no sustituye la comprobación contra el objeto. El más difícil de erradicar es el primero: corregir en el canal es cómodo, da resultado inmediato y deja sembrado el siguiente desajuste. Una norma sencilla ayuda: nadie cierra una corrección hasta que el cambio está en la ficha maestra.

## Autoevaluación

**1. ¿Qué convierte un dato en metadato?**

<details><summary>Respuesta</summary>

Que se use para describir, localizar o gestionar otro objeto y se declare esa relación. El nombre «Berta Ocaña» es un dato; en la casilla de autoría de una novela es metadato sobre ella.

</details>

**2. ¿Por qué el formato es un caso mixto?**

<details><summary>Respuesta</summary>

Porque describe el producto, es técnico por cómo está fabricado o codificado y puede tener consecuencias administrativas como el precio. Se clasifica por el uso principal y se anota lo demás.

</details>

**3. ¿Qué es peor, un campo vacío o uno erróneo?**

<details><summary>Respuesta</summary>

En general el erróneo, porque el receptor lo trata como verdad y lo copia. El vacío se ve. Ambos se corrigen, pero el primero además puede haber propagado el fallo a otros sistemas.

</details>

**4. ¿Por qué no basta mirar tu hoja para saber si la ficha está bien?**

<details><summary>Respuesta</summary>

Porque cada receptor interpreta y presenta los datos a su manera, puede truncar, ignorar o completar campos. Hay que comparar el origen, lo enviado y lo publicado.

</details>

**5. ¿Qué ventaja da anotar la procedencia?**

<details><summary>Respuesta</summary>

Permite decidir cuál de dos valores contradictorios es más fiable y saber a quién preguntar. Sin ella, la discusión se apoya en la memoria.

</details>

**6. Una biblioteca describe el libro con otra materia que la tienda. ¿Es un error?**

<details><summary>Respuesta</summary>

No necesariamente. Usan vocabularios y criterios distintos. Solo es error si contradice el contenido o las reglas que la propia institución declara seguir.

</details>

**7. ¿Cuándo una sola fuente de verdad admite dos valores?**

<details><summary>Respuesta</summary>

Cuando son variantes intencionales con propósito distinto, como descripción corta y larga, guardadas con nombres diferentes. No cuando responden a la misma pregunta.

</details>

**8. ¿Qué dato pedirías primero ante un libro que no aparece en una tienda?**

<details><summary>Respuesta</summary>

El identificador y el estado de disponibilidad, para saber si el producto existe en su sistema y en qué situación está; después, materia, título y palabras clave.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Metadato | metadata | Dato que describe, localiza o gestiona un objeto distinto de él. |
| Registro | record | Conjunto ordenado de metadatos sobre un objeto. |
| Metadato descriptivo | descriptive metadata | Dato que dice qué es y de qué trata algo. |
| Metadato administrativo | administrative metadata | Dato necesario para gestionar, vender o licenciar. |
| Metadato técnico | technical metadata | Dato sobre la forma física o digital del objeto. |
| Ficha maestra | master record | Registro de referencia del que se derivan las demás versiones. |
| Procedencia | provenance | Origen y fecha de un dato y base de su afirmación. |
| Completitud | completeness | Grado en que están los campos necesarios. |
| Coherencia | consistency | Acuerdo entre valores que deben decir lo mismo. |

## Evidencia y criterio de aceptación

El artefacto es `inventario-metadatos.md`: el inventario de un libro real, clasificado en descriptivos, administrativos y técnicos, con fuente, usuario y notas.

Lista de verificación:

- Incluye al menos quince campos y las tres familias.
- Cada fila tiene fuente identificable.
- Hay al menos tres casos dudosos justificados.
- Se comparó con al menos un registro externo y se anotó la fecha de consulta.
- Los campos que no aplican están marcados sin valores inventados.
- No publica datos personales que no estén ya en el libro o acordados.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Clasificación | Mezclada o sin razones | Correcta con casos dudosos justificados | Añade quién verifica cada campo |
| Procedencia | Sin fuentes | Fuente en cada fila | Contrasta dos fuentes en datos críticos |
| Diagnóstico | Lista diferencias sin juicio | Clasifica error, variante o ausencia | Propone la causa probable y la comprobación que la confirma |

## Límites

Esta clase presenta el mapa, no los esquemas. No explica todavía cómo se estructura un identificador, cómo se escribe un registro ONIX o MARC ni cómo se eligen materias. La división en tres familias es una herramienta de trabajo; la literatura profesional usa otras, con más categorías o con otros nombres. Las convenciones varían entre países, lenguas y sectores: la forma de ordenar apellidos, el tratamiento de la serie o el significado de «edición» no son universales.

Sobre datos personales y derechos: las obligaciones concretas dependen de la ley aplicable, y esto no es asesoría legal. Sobre accesibilidad: un buen registro ayuda a que las personas sepan si un formato les sirve, pero no sustituye que el archivo lo cumpla.

Sobre inteligencia artificial: un asistente puede extraer datos de una portada o redactar descripciones, y puede también inventar números, fechas o materias verosímiles. Ningún identificador, precio o fecha debe darse por bueno sin verificación en la fuente, y el uso se declara con la plantilla del repositorio. No pegues en un servicio externo contratos ni datos privados sin autorización.

### ¿Si solo publico un libro, necesito una ficha maestra?

Sí, aunque sea pequeña. Con dos formatos y tres canales ya hay seis copias posibles de cada dato. Una hoja de una pestaña basta.

### ¿Los metadatos de un libro cambian?

Sí: precio, disponibilidad, descripción, materias y hasta el nombre de la editorial pueden cambiar. Lo importante es registrar cuándo y por qué, y propagar el cambio. Algunas modificaciones del contenido o del formato exigen un identificador nuevo, asunto de la clase siguiente.

## Fuentes

- EDItEUR, especificación ONIX para libros y sus listas de códigos. Qué respalda: que la descripción comercial de un producto se organiza en campos normalizados de distinta naturaleza (oficial, consultada el 2026-12-26 para la versión vigente).
- Dublin Core Metadata Initiative, Dublin Core Metadata Element Set. Qué respalda: la idea de un conjunto básico de elementos descriptivos (sugerida, no consultada en esta versión).
- National Information Standards Organization (NISO), Jenn Riley, *Understanding Metadata*, 2017. Qué respalda: la distinción entre tipos de metadatos y sus usos (sugerida, no consultada en esta versión).
- Jeffrey Pomerantz, *Metadata*, MIT Press, 2015. Qué respalda: la noción de metadato como afirmación sobre un objeto (sugerida, no consultada en esta versión).
- International Federation of Library Associations and Institutions, IFLA Library Reference Model. Qué respalda: la separación entre obra y sus manifestaciones (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Esta clase abre el bloque. La noción de calidad reaparece en Calidad de metadatos y auditoría, donde se mide y se prioriza; la de ficha maestra culmina en Gestión de metadatos a escala y en el Proyecto: ficha de metadatos completa multicanal. El formato interno de un archivo se retoma en Metadatos en EPUB y PDF, que se apoya en lo que viste sobre publicación digital.

El siguiente paso es ISBN: estructura, asignación y errores. Hoy has visto que casi todo se cuelga de un identificador y que un mismo identificador no puede servir para dos formatos. Guarda tu inventario: en la próxima clase comprobarás el número que anotaste y decidirás cuántos necesita cada libro.

---

<div align="center">

**[← Clase 26.22 (otro bloque)](../../26/22/README.md) · [📘 Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 27.02 →](../../27/02/README.md)**

[⏮ Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [Bloque 28 ⏭](../../../partes/28-publicacion-cientifica-y-editorial-academica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
