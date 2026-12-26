<div align="center">

# 📗 Clase 27.14 — Metadatos para bibliotecas

**Bloque 27 · Metadatos, identificadores y descubribilidad · clase 14 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 27.13](../../27/13/README.md) · [📘 Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 27.15 →](../../27/15/README.md)**

[⏮ Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [Bloque 28 ⏭](../../../partes/28-publicacion-cientifica-y-editorial-academica.md)

</div>

---

**Roles que más usan esta parte:** [Redactor/a y copywriter](../../../roles/redactor-copywriter.md) · [Indexador/a y documentalista](../../../roles/indexador-documentalista.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md) · [Especialista en metadatos e ONIX](../../../roles/especialista-metadatos-onix.md) · [Bibliotecario/a y catalogador/a](../../../roles/bibliotecario-catalogador.md)

## Antes de empezar

Conoces ya el formato MARC, las clasificaciones temáticas y la ficha de producto que se envía a la distribución. En esta clase cambia el punto de vista: ya no se trata de vender el libro sino de que una institución lo adquiera, lo describa y lo conserve para que alguien pueda encontrarlo dentro de diez o cincuenta años.

El caso es inventado. La Asociación Vecinal del Barrio Alto ha publicado *Memorias de la calle Larga*, un volumen de testimonios y fotografías. La tesorera, Amalia Fuentes, lleva un ejemplar a la biblioteca municipal. La bibliotecaria lo hojea y pregunta: «¿Quién es el responsable? ¿Es la primera edición? ¿En qué año se publicó? ¿Tiene depósito legal?». En la página de créditos hay un logotipo, el nombre de una imprenta y una frase de agradecimiento. No hay año, ni edición, ni identificador.

Vas a producir `creditos-revisados.md`, una página de créditos reescrita con los datos que una biblioteca necesita para catalogar, acompañada de una nota que explique de dónde sale cada dato y qué falta por confirmar.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar qué pregunta una biblioteca sobre un libro y por qué difiere de lo que pregunta una tienda.
2. Localizar en un ejemplar las fuentes de cada dato descriptivo y distinguirlas de la información externa.
3. Diseñar una página de créditos que permita catalogar sin suposiciones.
4. Relacionar los datos de la página de créditos con los campos principales de un registro MARC.
5. Distinguir catalogación en la fuente, depósito legal y adquisición, y saber dónde informarte sobre cada uno.
6. Preparar una ficha para bibliotecas sin texto promocional y con materias propuestas.

No vas a convertirte en catalogador en una clase. Vas a aprender a entregar un libro que facilite el trabajo de quien sí lo es, y a entender por qué su registro puede no parecerse a tu ficha.

## Por qué importa

Una biblioteca es, para muchos libros, la forma de seguir existiendo cuando ya no se venden. Lo que no está descrito es casi invisible: puede estar en una estantería y que nadie lo encuentre porque no figura con el título correcto, o figura con un autor equivocado, o no tiene ninguna materia que lo relacione con la pregunta de quien busca.

Además, las bibliotecas compran con criterios propios y a menudo por medio de proveedores que necesitan datos limpios. Una página de créditos ordenada no garantiza la adquisición, que depende de la política de cada institución, del presupuesto y del interés de su comunidad. Sí evita que el libro se quede en la pila de «pendiente de averiguar».

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Fuentes del dato | Se transcribe lo que el ejemplar dice | El registro se apoya en algo comprobable |
| Responsabilidad | Quién hizo qué, con su función | Permite buscar por persona o entidad |
| Edición y fecha | Sitúan el objeto en el tiempo | Distinguen versiones de la misma obra |
| Materia y clasificación | Lugar y temas normalizados | Lo hacen encontrable sin saber el título |
| Depósito y catalogación previa | Trámites según el país | Conservación y registro nacional |

## La idea, paso a paso

### Qué quiere una biblioteca de tu libro

Un registro bibliográfico debe permitir a quien busca cuatro cosas: **encontrar** algo que corresponda a su búsqueda, **identificar** que es lo que quería y no otra cosa, **seleccionar** entre varias opciones y **obtenerlo**. Estas tareas del usuario aparecen en los modelos conceptuales que orientan la catalogación contemporánea, y son una buena guía para quien publica, porque cada dato que entregas sirve a una o varias de ellas.

Encontrar pide título, personas y materias. Identificar pide edición, editor, año, número de páginas e identificador. Seleccionar pide formato, idioma, ilustraciones, público. Obtener depende ya de la biblioteca: dónde está el ejemplar y si se presta.

**Consecuencia.** El texto de ventas casi no ayuda a ninguna de las cuatro tareas. «Un relato que te atrapará» no permite encontrar, identificar ni elegir. «Testimonios de vecinos de la calle Larga sobre los años de la fábrica textil, con fotografías de archivos familiares» sí.

### La tienda y la biblioteca describen de forma distinta

![Comparación entre la descripción que hace una tienda para vender y la que hace una biblioteca para encontrar y conservar](../../../assets/diagramas/clases/27-14-2.svg)

La comparación muestra dos descripciones del mismo objeto con propósitos diferentes. Sostiene que no hay que esperar que coincidan campo por campo: la tienda puede mostrar un título comercial, con palabras añadidas en su campo de subtítulo, y la biblioteca transcribirá lo que ve en la portada. Deja de valer si se entiende como que una es buena y la otra mala. Ambas deben coincidir en los hechos: autoría, edición, año, identificador.

La biblioteca, además, normaliza. La persona que firma como «Toño Ruiz» en la portada puede aparecer en el catálogo con la forma que la institución tiene establecida para él, con remisión desde la otra. El tema que tú llamas «el barrio» puede convertirse en un encabezamiento de materia con un nombre geográfico y un asunto. No es un error ni una falta de respeto a tu texto: es lo que permite que todos los libros sobre lo mismo se reúnan.

### Las fuentes del dato

La catalogación parte del objeto. Cada dato tiene una **fuente preferida** dentro del libro, y las reglas de cada biblioteca establecen el orden. Como orientación general, la portada manda sobre la cubierta para título y responsabilidad, porque la cubierta suele abreviar y adornar; los créditos aportan editor, fecha, edición y derechos; el objeto entero aporta páginas, ilustraciones y medidas.

![Cuatro capas de fuentes para describir un libro, desde la portada en el exterior hasta las fuentes externas al ejemplar](../../../assets/diagramas/clases/27-14-3.svg)

Las capas ordenan las fuentes desde la más directa hasta la más alejada. Sostienen una regla práctica: cuando dos datos chocan, el que está en una fuente más directa suele pesar más, y lo que viene de fuera se señala como tal. No son un reglamento: las normas de catalogación que use la institución precisan qué fuente manda en cada caso y cómo se registra la contradicción.

**Ejemplo.** La cubierta de *Memorias de la calle Larga* dice «Memorias de la calle Larga» y la portada añade «Testimonios, 1950-1990». El subtítulo vale y debe estar en tu ficha. Si la cubierta dijera «La calle Larga» y la portada «Memorias de la calle Larga», tendrías dos títulos que alguien buscará; conviene que no ocurra.

**Contraejemplo.** El título que figura en el archivo que enviaste a imprenta, «memorias_v7_DEF», no es fuente de nada. Ni lo es el texto de un cartel de presentación.

### La página de créditos

La **página de créditos**, a menudo al dorso de la portada o al final del libro, es donde una biblioteca espera encontrar los datos de edición. No hay un diseño obligatorio universal, aunque las leyes de algunos países exigen ciertos elementos. Un conjunto útil es este:

- Título y subtítulo, si la página no sigue inmediatamente a la portada.
- Responsables y sus funciones: autoría, edición literaria, coordinación, fotografías, traducción, ilustración.
- Número de edición y, aparte, número de reimpresión.
- Lugar de publicación, nombre del editor y año.
- Identificador de cada formato, indicando a cuál corresponde.
- Depósito legal, si el país lo exige, con su número.
- Aviso de titularidad de derechos y, si la hay, la licencia.
- Datos de impresión: imprenta y lugar, diferenciados del editor.

Cada línea responde a una pregunta. El año responde a «cuándo», el lugar y el editor a «quién lo puso en circulación», la imprenta a «quién lo fabricó». Confundir imprenta con editorial es muy frecuente en libros de asociaciones y autopublicados: si solo aparece la imprenta, quien cataloga puede atribuirle la publicación.

Sobre la **edición**: una segunda edición implica cambios en el contenido o en la presentación que la hacen distinta; una reimpresión repite la anterior. Escribir «segunda edición» para una reimpresión sin cambios crea un producto que parece nuevo y no lo es. Si hay cambios, descríbelos: «segunda edición, con doce testimonios añadidos».

Sobre el **año**: es el de publicación de esta edición. Una fecha de derechos anterior no lo sustituye. Cuando falta, quien cataloga tiene que deducirlo y suele marcarlo como fecha supuesta, con signos que indican la duda. Es un trabajo que podías haber evitado con cuatro cifras.

### Responsabilidad: quién hizo qué

En los libros colectivos, decidir la responsabilidad es la parte difícil. ¿El autor es quien entrevistó, quienes contaron, la asociación que publica? La respuesta depende de quién creó el contenido y en qué función.

En nuestro caso, Amalia propone: la asociación como entidad editora y responsable del proyecto; Pedro Olmedo como autor de las entrevistas y de la redacción; los testimonios como parte del contenido, con los nombres de quienes autorizaron figurar; y las fotografías acreditadas a sus familias. La biblioteca decidirá cuál es el punto de acceso principal según sus reglas. Tu trabajo es declarar las funciones con verdad, sin convertir a todos en «autores».

Respeta la voluntad de las personas. Quien dio un testimonio puede no querer su nombre en un catálogo público. El consentimiento para aparecer en un libro y en sus descripciones se pide antes, y lo que la ley permita depende de cada lugar; esto no es asesoría legal.

### Edición, extensión y soporte

El número de páginas sirve para reconocer el ejemplar. Las bibliotecas suelen registrar la numeración tal como aparece, por ejemplo páginas preliminares en romanos seguidas de las arábigas, no el total que cuenta la imprenta. Tú puedes entregar el total, pero conviene que sepas que el registro dirá otra cosa sin que haya error.

Las medidas se registran habitualmente como la altura del volumen en centímetros, a veces con el ancho si la proporción es inusual. Compara con la ficha de distribución, que pedía tres medidas en milímetros: el mismo objeto descrito con distinta precisión porque el uso es distinto.

Si existe versión electrónica, es otro objeto con otro registro o con su propia descripción, según la práctica. Decláralo en los créditos con su identificador y su formato, sin repetir el número del libro impreso.

### Materia y clasificación

Las bibliotecas asignan **materias**, expresadas con un vocabulario controlado, y una **clasificación** que ubica el volumen, como la Clasificación Decimal Universal o la de Dewey. No coinciden necesariamente con los códigos comerciales que viste, BISAC o Thema, pensados para el comercio.

Puedes ayudar proponiendo materias en lenguaje claro y siendo específico: lugar, periodo, grupo de personas, actividad. «Historia oral», «industria textil», «calle Larga», «siglo XX». No inventes números de clasificación a ojo; si los sugieres, di que son una propuesta. La biblioteca asignará los suyos con las tablas que usa.

El índice, las notas, la bibliografía y los índices de nombres son datos que facilitan la catalogación y la consulta. Un libro de testimonios con índice de personas y lugares es mucho más útil para una investigación futura que uno sin él.

### Catalogación en la fuente

En algunos países o agencias existe la **catalogación en la publicación** (conocida como CIP, por sus siglas en inglés): antes de que el libro salga, una institución prepara un registro a partir de datos que envía la editorial, y ese registro se imprime en la página de créditos. Ayuda a las bibliotecas a incorporar el libro con menos trabajo.

No existe en todas partes ni está disponible para todo tipo de publicaciones o editores. Infórmate en la biblioteca nacional o en la agencia de tu país sobre si se ofrece, a quién, con qué plazo y con qué datos. No redactes tú un bloque que imite un registro oficial: declararías una catalogación que nadie ha hecho.

### Depósito legal

El **depósito legal** es la obligación, establecida por la ley en muchos países, de entregar uno o varios ejemplares de lo publicado a una institución designada, con fines de conservación del patrimonio bibliográfico. Quién debe entregar, cuántos ejemplares, en qué plazo, para qué formatos y cómo se obtiene el número varían por jurisdicción. Algunos sistemas exigen el número antes de imprimir, para que figure en el libro.

Por eso esta clase no te da reglas concretas: busca la norma vigente de tu país y la institución responsable antes de mandar a imprimir. Depositar no equivale a registrar derechos de autor ni a que la biblioteca de tu barrio adquiera el libro. Son tres cosas distintas. Lo dicho aquí no es asesoría legal.

### Del ejemplar al registro MARC

Aunque no catalogues, ayuda ver a dónde va cada dato. En MARC 21, como viste, el identificador ISBN va en el campo 020; el nombre de la persona principal, en el 100; el título y la mención de responsabilidad, en el 245; la edición, en el 250; los datos de publicación, en el 264; la extensión y las medidas, en el 300; las materias de tema, en el 650; y otras personas o entidades, en campos 700 y 710.

Cuando lees tu propia página de créditos pensando en esos campos, los huecos aparecen solos. ¿Qué pondría en el 250? Nada: falta la edición. ¿Y en el 264? Falta el año. ¿Y en el 100? Depende de cómo declares la responsabilidad.

**Límite.** Los ejemplos de campos orientan; las reglas de catalogación de cada institución deciden indicadores, subcampos y puntuación. No prometas que tu libro quedará descrito de una forma concreta.

### Catalogación por copia y por qué importa tu precisión

Muchas bibliotecas no crean cada registro desde cero: buscan uno ya hecho por otra institución o proveedor, lo comparan con el ejemplar en la mano y lo adaptan. A eso se llama **catalogación por copia**. Es eficiente, y tiene una consecuencia para ti: un error temprano viaja. Si la primera institución registró mal el apellido del autor, otras pueden copiarlo.

Por eso merece la pena mirar el primer registro que aparezca de tu libro, por ejemplo el de la biblioteca nacional o el de la que recibió el depósito. Si hay un error de hecho, escribe con la prueba, normalmente una foto de la portada y los créditos, y pide la corrección. Si la diferencia es de criterio, como la forma de la materia, pregunta antes de discutir: quizá responde a una norma que no conoces.

### Qué hace que una biblioteca quiera adquirirlo

La adquisición es otra decisión. Cada biblioteca tiene una política de colección: a quién sirve, qué temas prioriza, qué idiomas, qué estado físico exige. Una historia del barrio interesa a la biblioteca municipal y al archivo local; quizá no a una biblioteca especializada en ingeniería.

Lo que puedes aportar es una ficha breve y honesta: datos de identificación, resumen descriptivo sin elogios, razón de interés para esa comunidad, formato y encuadernación, precio y modo de compra. Si ofreces un ejemplar en donación, pregunta antes: no todas las donaciones se aceptan, y aceptarlas tiene un coste de procesado y espacio.

La encuadernación importa más de lo que parece. Un libro que se prestará muchas veces sufre; una encuadernación frágil o con piezas sueltas puede desaconsejar la compra para préstamo.

### Versiones electrónicas y préstamo digital

Una biblioteca que quiera prestar la versión electrónica de tu libro no compra un objeto como el impreso: adquiere una licencia en unas condiciones, a menudo a través de una plataforma de préstamo. Esas condiciones pueden limitar el número de préstamos simultáneos, la duración o el periodo de acceso, y cambian entre proveedores y países. No son metadatos descriptivos, pero la biblioteca las necesita para decidir, así que conviene tenerlas pensadas antes de que te pregunten.

Los metadatos de accesibilidad pesan aquí de forma especial. Una institución que atiende a todo el público quiere saber si el archivo admite lectores de pantalla, si las imágenes tienen descripción y si el texto puede agrandarse. En nuestro caso, un libro con cuarenta fotografías sin descripción sería en buena parte opaco para una persona ciega. La clase Metadatos de accesibilidad y de derechos explica cómo declararlo solo con lo comprobado.

### El recorrido hasta la estantería

![Secuencia de cinco etapas desde la selección del libro por la biblioteca hasta que aparece localizable en su catálogo](../../../assets/diagramas/clases/27-14-1.svg)

La secuencia muestra las etapas por las que pasa un libro desde que alguien decide incorporarlo hasta que un lector puede pedirlo. Se ve que tu página de créditos interviene sobre todo en la tercera, pero sus efectos llegan a la última: si el dato falta en la catalogación, falta también en la búsqueda. Sostiene que entregar datos limpios ahorra trabajo donde más se nota el coste. Deja de valer como calendario: cada biblioteca tiene sus plazos, algunas etapas se delegan en proveedores y un libro puede quedarse esperando entre dos de ellas sin que eso tenga que ver con la calidad de tus datos.

Entre una etapa y otra hay decisiones que no controlas. La selección puede rechazar el libro por razones ajenas a él, como que la colección ya cubre ese tema o que no queda presupuesto. Por eso conviene no prometer a las personas que participaron en el libro que «estará en la biblioteca» hasta que lo esté. Sí puedes prometer que entregarás datos completos y que preguntarás por la respuesta.

### Series, volúmenes y obras con varias partes

Muchos libros forman parte de algo mayor. Una **serie** reúne títulos independientes bajo un nombre común, a menudo con numeración. Una **obra en varios volúmenes** es una sola obra repartida en tomos que se completan entre sí. La diferencia afecta a cómo se describe y a cómo se busca.

Si *Memorias de la calle Larga* fuera el primer libro de una colección «Voces del Barrio Alto», la serie y el número deberían figurar de forma estable en la portada o los créditos, escritos siempre igual. «Voces del Barrio, n.º 1», «Colección voces 1» y «Vol. I de Voces» obligan a quien cataloga a decidir si hablan de lo mismo, y quien busca la colección completa puede no encontrar el primero.

No anuncies una serie que no vas a continuar solo porque suena a proyecto. Un número 1 sin número 2 no es un fraude, pero genera preguntas en los catálogos y en las librerías, y alguien acabará pidiendo un volumen que no existe. Si la continuidad es incierta, puedes publicar sin serie y añadirla a partir de la siguiente entrega, sabiendo que el primer volumen quedará descrito sin ella.

### Libros traducidos, adaptados y reeditados

Cuando el libro procede de otro, la biblioteca quiere saberlo. En una traducción, además del traductor con su función, ayuda declarar el título original, el idioma original y la edición de la que se tradujo. En una adaptación, quién adaptó y a partir de qué. En una recuperación de un texto antiguo, qué edición se reproduce y qué se ha modificado, como la ortografía o las ilustraciones.

Esos datos permiten que el catálogo reúna las versiones de una misma obra, de modo que quien busca una encuentre las demás. Omitirlos no solo oculta trabajo ajeno: hace que dos libros relacionados parezcan no tener nada que ver. Declarar el original no sustituye a tener los derechos para publicarlo, que se resuelven antes y con arreglo a la ley aplicable y a los contratos.

### Archivos locales y bibliotecas especializadas

No todas las instituciones funcionan igual. Un **archivo** municipal o comunitario describe conjuntos de documentos según su origen, no libros sueltos según su tema, y puede interesarse por las fotografías originales y las grabaciones de las entrevistas más que por el volumen impreso. Una biblioteca especializada puede pedir datos que una pública no necesita, como el método con el que se recogieron los testimonios.

Para un libro de historia oral, esto importa. Quien investigue dentro de veinte años querrá saber cuándo se grabaron las entrevistas, quién preguntó, cómo se editaron las respuestas y dónde están los originales. Una nota de una página al principio o al final, con esa información, vale más que muchos adjetivos. Si las grabaciones se depositan en algún archivo, dilo solo cuando el depósito esté hecho y las personas lo hayan autorizado.

### Caso aparte: el libro ya impreso con errores

No siempre llegas a tiempo. Si los créditos ya están impresos y falta el año o sobra una mención, no pegues una etiqueta sin explicar qué hace. Comunica a las bibliotecas que tienen el ejemplar el dato correcto y su fundamento, por escrito. Corrige la ficha maestra y la página en el archivo, para que la reimpresión salga bien, y anota en los créditos de la nueva tirada que es reimpresión corregida si eso ayuda a distinguirla.

Un registro puede recoger el dato aportado desde fuera señalándolo como tal. El ejemplar impreso seguirá diciendo lo que dice, y quien lo cite lo citará así. Es el motivo por el que conviene leer los créditos en voz alta antes de enviarlos a imprenta, con otra persona delante, preguntando línea por línea de dónde sale.

## Ejemplo guiado

### Caso: reescribir los créditos de Memorias de la calle Larga

Todo es ficticio, incluidos los nombres, números y lugares.

**Antes.** La página decía:

> «Imprenta Gráfica Sol. Gracias a todos los que hicieron posible este sueño. Todos los derechos reservados».

**Paso 1, preguntar.** Amalia usa la lista de datos y anota lo que no sabe: año, edición, lugar, responsable editorial, funciones, identificador, depósito.

**Paso 2, averiguar.** La asamblea confirma que se publicó en 2026, es la primera edición y la asociación es la editora. Pedro escribió los textos; las fotografías proceden de ocho familias que autorizaron su uso. No se pidió ISBN.

**Paso 3, decidir sobre lo que falta.** Amalia consulta la agencia del ISBN de su país para saber si conviene asignarlo antes de una reimpresión. Sobre el depósito legal, consulta a la institución correspondiente antes de afirmar nada. No inventa números.

**Paso 4, redactar.**

> Memorias de la calle Larga. Testimonios, 1950-1990
> Entrevistas y textos: Pedro Olmedo
> Fotografías: archivos de ocho familias del Barrio Alto, acreditadas junto a cada imagen
> Coordinación: Amalia Fuentes
> Primera edición, 2026
> Editado por la Asociación Vecinal del Barrio Alto, Barrio Alto
> Impreso por Gráfica Sol
> © de los textos: Pedro Olmedo. © de las fotografías: sus titulares
> ISBN: pendiente de decisión
> Depósito legal: en consulta

Los dos últimos renglones se sustituyen por los datos definitivos, o se suprimen si no corresponde, antes de imprimir. Nunca se imprimen con la palabra «pendiente».

**Paso 5, ficha para la biblioteca.** Resumen: «Recoge testimonios de habitantes de la calle Larga sobre el trabajo textil, la vivienda y las fiestas entre 1950 y 1990, con fotografías familiares e índice de personas». Materias propuestas: historia oral, industria textil, vida cotidiana, calle Larga. Sin adjetivos.

**Paso 6, contraste.** La bibliotecaria devuelve dos observaciones ficticias: en su catálogo la materia geográfica empieza por el municipio y no por la calle, y la autoría principal la asignará a Pedro. Amalia no cambia su libro; anota que el registro diferirá en la forma y por qué.

El antes y el después muestran que no se añadió literatura: se añadieron respuestas.

### Caso: la antología sin nombres claros

Segundo caso, también inventado. Un taller de escritura publica una antología con nueve cuentos. La portada dice «Cuentos del taller» y no menciona a nadie. En el interior cada cuento lleva la firma de su autora, y al final se agradece a «Nuria, que ordenó todo».

La biblioteca no puede saber si Nuria es compiladora, editora o correctora. El título, además, es tan genérico que coincidirá con otros. La revisión añade un subtítulo que identifica al grupo y el año, un índice con título y autora de cada cuento, y una línea: «Edición y selección: Nuria Paz». Las autoras figuran en el índice y en el interior, y su aparición en la ficha del catálogo dependerá de las reglas de la biblioteca, que puede o no registrar cada cuento.

La lección es que en una obra colectiva la estructura interna es un dato. Un índice bien hecho permite que quien busca a una de las nueve autoras llegue al libro, aunque su nombre no esté en la portada. Para que eso funcione, cada nombre tiene que escribirse igual en el índice, en la cabecera de su cuento y en la nota biográfica.

## Práctica

### Taller: tu página de créditos puesta a prueba

**Materiales.** Cinco libros de tu estantería de tipos distintos; acceso al catálogo en línea de una biblioteca; un libro propio o ficticio; un archivo de texto.

**Tiempo.** Unos 80 minutos.

1. **Cazar datos (20 min).** En cada libro anota dónde encuentras título, responsabilidad, edición, año, editor e identificador. Marca los que faltan.
2. **Comparar con el catálogo (20 min).** Busca dos de esos libros en el catálogo y anota tres diferencias entre el ejemplar y el registro. Propón una explicación para cada una.
3. **Redactar (20 min).** Escribe `creditos-revisados.md` para tu libro, con una columna de origen para cada dato.
4. **Simular el registro (10 min).** Junto a cada dato, anota el campo MARC donde iría.
5. **Consultar trámites (10 min).** Localiza la página de la institución de depósito legal de tu país y anota qué pide, con la fecha de consulta. Si no la encuentras, escríbelo.

**Entregables.** `creditos-revisados.md` y `diferencias-catalogo.md`.

## Ejercicios

### 1. Edición o reimpresión

Clasifica: (a) se corrigen tres erratas; (b) se añaden dos capítulos; (c) se imprime otra vez sin tocar nada.

**Criterio:** (b) es claramente nueva edición, (c) reimpresión y (a) se justifica según la práctica de tu país y editorial. **Pista:** pregúntate si quien cita una página encontraría lo mismo.

### 2. El editor desaparecido

Un libro solo menciona la imprenta. Redacta la línea o líneas que faltan.

**Criterio:** distingue quién publica de quién imprime y no inventa una editorial. **Pista:** si publica la propia autora, puede figurar como editora con su nombre.

### 3. Materias sin adjetivos

Propón cuatro materias para un libro sobre la pesca artesanal de una ría en el siglo XX.

**Criterio:** combinan actividad, lugar y periodo, sin juicios. **Solución comentada:** «pesca artesanal», el nombre de la ría, «siglo XX», «oficios»; «precioso» o «imprescindible» no son materias.

### 4. Campo por campo

Toma tu página de créditos y asigna cada dato a un campo MARC de los citados.

**Criterio:** al menos seis asignaciones correctas y una nota sobre un dato sin campo evidente. **Pista:** los agradecimientos no necesitan campo propio en un registro básico.

### 5. Contradicción

La cubierta dice «2.ª edición» y los créditos «primera edición, 2026». Di qué harías antes de imprimir y qué puede pasar si ya está impreso.

**Criterio:** se corrige en origen y, si ya circula, se comunica a la biblioteca qué dato es el correcto y por qué. **Pista:** la contradicción no se resuelve eligiendo el dato más favorable.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Catálogo atribuye el libro a la imprenta | No hay editor declarado | Nombrar al editor y separar la impresión |
| Fecha marcada como supuesta | Falta el año en el ejemplar | Incluir el año de la edición |
| Dos registros del mismo libro | Títulos distintos en cubierta y portada | Unificar antes de imprimir |
| Reimpresión descrita como edición nueva | Se usa la edición como reclamo | Declarar la reimpresión aparte |
| Bloque que parece catalogación oficial sin serlo | Se imita un registro | Imprimirlo solo si lo facilitó la agencia |
| Nombres de testimonios sin permiso | Se asumió el consentimiento | Pedirlo y registrar la decisión |

El más frecuente es el año ausente, y sorprende porque es el más fácil de evitar. Suele ocurrir por el deseo de que el libro no «envejezca» en la venta. El coste lo pagan el catalogador, que debe deducirlo, y quien investiga, que no sabe cuándo se escribió lo que lee.

El más delicado es la responsabilidad mal declarada. Poner como autor a quien coordinó, o suprimir a quien tradujo, no es un detalle de diseño: afecta al reconocimiento de personas y puede contradecir acuerdos firmados.

## Autoevaluación

**1. ¿Qué cuatro tareas del usuario ayuda a cumplir un registro?**

<details><summary>Respuesta</summary>

Encontrar, identificar, seleccionar y obtener un recurso. Cada dato del libro sirve a alguna de ellas.

</details>

**2. ¿Por qué manda la portada sobre la cubierta para el título?**

<details><summary>Respuesta</summary>

Porque la cubierta tiene función gráfica y comercial y puede abreviar o añadir; la portada suele presentar el título completo y la responsabilidad.

</details>

**3. ¿En qué se diferencian depósito legal y adquisición?**

<details><summary>Respuesta</summary>

El depósito es una obligación legal de entrega a una institución designada, según el país. La adquisición es la decisión de una biblioteca concreta según su política de colección.

</details>

**4. ¿Puedes redactar tú el bloque de catalogación en la publicación?**

<details><summary>Respuesta</summary>

No debes imitarlo. Ese bloque representa un registro preparado por una institución o agencia; si no existe o no lo has solicitado, se omite.

</details>

**5. El registro de la biblioteca cuenta menos páginas que tu ficha. ¿Hay error?**

<details><summary>Respuesta</summary>

No necesariamente. La biblioteca puede registrar la numeración impresa, mientras tu ficha cuenta todas las páginas del interior. Se comprueba comparando con el ejemplar.

</details>

**6. ¿Por qué un error en el primer registro puede repetirse en otros?**

<details><summary>Respuesta</summary>

Por la catalogación por copia: otras instituciones reutilizan el registro existente. Conviene detectar y pedir la corrección pronto.

</details>

**7. ¿Qué incluirías y qué no en la ficha de propuesta a una biblioteca?**

<details><summary>Respuesta</summary>

Datos de identificación, resumen descriptivo, razón de interés local, formato, precio y modo de compra. Fuera quedan los elogios, las cifras sin respaldo y los datos personales innecesarios.

</details>

**8. ¿Qué campo MARC recogería la mención de edición?**

<details><summary>Respuesta</summary>

El 250. Si el ejemplar no declara la edición, ese campo quedará vacío o requerirá una deducción.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Página de créditos | copyright page | Página con los datos de edición, responsabilidad y derechos. |
| Mención de responsabilidad | statement of responsibility | Indicación de quién creó el contenido y en qué función. |
| Catalogación en la publicación | cataloguing in publication | Registro preparado antes de publicar e impreso en el libro, donde existe el servicio. |
| Depósito legal | legal deposit | Obligación legal de entregar ejemplares a una institución para su conservación. |
| Materia | subject heading | Término controlado que expresa el tema de un recurso. |
| Catalogación por copia | copy cataloguing | Reutilización y adaptación de un registro creado por otra institución. |
| Punto de acceso | access point | Nombre, título o término por el que se puede buscar un registro. |
| Política de colección | collection development policy | Criterios con los que una biblioteca decide qué incorporar. |

## Evidencia y criterio de aceptación

El artefacto es `creditos-revisados.md`: una página de créditos revisada con los datos que una biblioteca necesita para catalogar, con su nota de origen.

Lista de verificación:

- Figuran título completo, responsables con su función, edición, año, lugar y editor.
- La imprenta está separada del editor.
- Cada identificador dice a qué formato corresponde.
- Los trámites que dependen del país están consultados o marcados como pendientes fuera de la página final.
- No hay bloques que imiten registros oficiales.
- La ficha para bibliotecas es descriptiva y sin promoción.
- Se respetan las decisiones sobre nombres de personas.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Datos de créditos | Faltan año, edición o editor | Completos y coherentes | Además con origen de cada uno |
| Responsabilidad | Todos como autores | Funciones diferenciadas | Decisiones justificadas y consentimientos anotados |
| Visión de catálogo | Sin relación con registros | Campos principales identificados | Explica diferencias esperables con el registro |

## Límites

La clase no enseña catalogación profesional ni las reglas detalladas de ninguna norma. Tampoco trata los libros antiguos, las publicaciones seriadas ni los materiales especiales, que se describen de otro modo.

El depósito legal, la catalogación previa, los elementos obligatorios de los créditos y las políticas de compra varían por país e institución. Nada de lo dicho es asesoría legal. Las notas sobre campos MARC son orientativas.

Si usas inteligencia artificial para resumir o proponer materias, revisa que no añada hechos que el libro no contiene y declara el uso; no le pidas números de clasificación como si fueran definitivos. En accesibilidad, una página de créditos con tipografía diminuta y bajo contraste es un obstáculo real para quien cataloga y para quien lee. En derechos, el aviso de titularidad no crea derechos que no tengas sobre fotos o textos ajenos. En datos personales, no imprimas direcciones particulares ni documentos de identidad.

### ¿Si la biblioteca cataloga distinto, debo cambiar mi ficha?

Solo si el registro revela un error tuyo. Las formas normalizadas de nombres y materias son decisiones de la institución. Tu ficha comercial puede seguir usando la forma de portada.

### ¿Un libro autopublicado puede entrar en una biblioteca?

Puede, si encaja en su política y cumple sus condiciones. No hay garantía en ningún sentido: pregunta a la biblioteca concreta cómo recibe propuestas.

## Fuentes

- Biblioteca del Congreso de Estados Unidos, MARC 21 Format for Bibliographic Data. Qué respalda: los campos 020, 100, 245, 250, 264, 300, 650 y 700 citados (sugerida, no consultada en esta versión).
- IFLA, modelo de referencia bibliotecaria IFLA LRM. Qué respalda: las tareas de usuario como encontrar, identificar, seleccionar y obtener (sugerida, no consultada en esta versión).
- IFLA, International Standard Bibliographic Description (ISBD). Qué respalda: las áreas de descripción y las fuentes de información del recurso (sugerida, no consultada en esta versión).
- Agencia Internacional del ISBN, manual del usuario del ISBN. Qué respalda: la asignación de identificadores por formato y edición (sugerida, no consultada en esta versión).
- Biblioteca nacional o agencia de depósito legal de tu país. Qué respalda: obligaciones de entrega y servicios de catalogación previa (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Esta clase aplica Registros MARC y Clasificaciones temáticas: BISAC, Thema, CDU, Dewey al punto de partida de todo registro: el ejemplar. Contrasta con Metadatos para librerías y distribuidores, donde el objeto se describía para moverlo y venderlo. Prepara Datos de autoridad y control de nombres y, en el bloque de bibliotecología, las clases sobre catalogación y depósito legal.

El siguiente paso es Calidad de metadatos y auditoría. Ya has producido fichas para plataformas, para distribución y para bibliotecas; ahora toca comprobar, con criterios y muestras, si lo que dicen es cierto, completo y coherente entre sí.

---

<div align="center">

**[← Clase 27.13](../../27/13/README.md) · [📘 Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 27.15 →](../../27/15/README.md)**

[⏮ Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [Bloque 28 ⏭](../../../partes/28-publicacion-cientifica-y-editorial-academica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
