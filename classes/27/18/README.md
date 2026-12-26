<div align="center">

# 📗 Clase 27.18 — Datos de autoridad y control de nombres

**Bloque 27 · Metadatos, identificadores y descubribilidad · clase 18 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 27.17](../../27/17/README.md) · [📘 Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 27.19 →](../../27/19/README.md)**

[⏮ Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [Bloque 28 ⏭](../../../partes/28-publicacion-cientifica-y-editorial-academica.md)

</div>

---

**Roles que más usan esta parte:** [Redactor/a y copywriter](../../../roles/redactor-copywriter.md) · [Indexador/a y documentalista](../../../roles/indexador-documentalista.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md) · [Especialista en metadatos e ONIX](../../../roles/especialista-metadatos-onix.md) · [Bibliotecario/a y catalogador/a](../../../roles/bibliotecario-catalogador.md)

## Antes de empezar

Ya conoces los identificadores de personas, como ORCID e ISNI, y has visto que un catálogo puede escribir un nombre de forma distinta a la portada. También has visto qué pasa cuando tres exportaciones usan tres formas y una biblioteca cree que son tres autoras. Ahora aprenderás a evitarlo con un método.

El caso es inventado. La editorial Ríos del Sur ha publicado durante doce años libros de tres autorías que le dan problemas. La primera es una poeta que firma como Ana M. de la Vega, a veces como Ana María Vega y en una antología antigua como A. M. Vega. La segunda es un escritor de novela negra que usa el seudónimo «Mateo Sombra» y, con su nombre civil, publicó un ensayo. La tercera es una asociación que cambió de nombre hace cuatro años. La responsable de catálogo, Julia Peña, quiere que quien busque una de estas autorías encuentre todo lo suyo sin mezclarlo con lo de otros.

Vas a producir `tabla-autoridad.md`, con la forma preferida, las variantes, los identificadores y la fuente de cada dato para tres autorías.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar qué problema resuelve el control de autoridad y por qué no basta con escribir bien los nombres.
2. Elegir una forma preferida con una regla explícita y justificar las excepciones.
3. Registrar variantes, relaciones entre nombres y fuentes de cada dato.
4. Decidir cómo tratar seudónimos, cambios de nombre, nombres compuestos, entidades y transliteraciones.
5. Distinguir personas homónimas y reunir formas de la misma persona sin inventar identidades.
6. Aplicar la autoridad a fichas comerciales y archivos respetando la voluntad y la privacidad de las personas.

## Por qué importa

Un nombre parece un dato obvio. Es, en realidad, uno de los más variables: se abrevia, se invierte, pierde tildes, cambia con un matrimonio o una transición, se transcribe de otra escritura y se comparte entre miles de personas. Los sistemas comparan cadenas de caracteres. Para una máquina, «Ana Vega» y «Ana M. Vega» son distintas, y dos «Juan García» son el mismo si nadie le dice lo contrario.

El resultado es doble. Por un lado, la obra de una persona se dispersa: el lector que busca encuentra tres libros y no ve los otros dos. Por otro, se mezclan obras ajenas: un libro de cocina aparece en la página de un poeta porque se llaman igual. Ambos daños afectan a ventas, a bibliotecas y, sobre todo, a personas que tienen derecho a que su trabajo se les reconozca.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Forma preferida | Un nombre elegido para reunir | Ordena y agrupa obras |
| Variantes | Otras formas que remiten a la preferida | La búsqueda las encuentra |
| Identificadores | Claves que no dependen de la grafía | Distinguen homónimos |
| Fuentes | De dónde sale cada afirmación | Permite revisar y corregir |
| Voluntad y privacidad | Qué quiere mostrarse | Protege a las personas |

## La idea, paso a paso

### Autoridad no significa mando

En catalogación, un **registro de autoridad** es la ficha de un nombre, un título o una materia que establece qué forma se usará, qué otras formas existen y cómo se relaciona con otros registros. «Autoridad» quiere decir que es la referencia acordada, no que alguien tenga poder sobre la persona.

El **control de autoridad** es la práctica de crear y aplicar esas referencias. Los registros bibliográficos, los de cada libro, apuntan a ellas en lugar de escribir cada uno el nombre como le parece. Cuando la forma cambia, se cambia en un lugar.

**Consecuencia.** La editorial pequeña no necesita un fichero de miles de registros. Necesita, para cada persona o entidad con la que trabaja, una fila con las decisiones tomadas. Una tabla de veinte filas bien mantenida evita la mayoría de los problemas.

### Forma preferida y forma de portada

![Comparación entre la forma normalizada que usan los sistemas para reunir y la forma que aparece impresa en el libro](../../../assets/diagramas/clases/27-18-3.svg)

La comparación distingue dos cosas que se confunden con facilidad. Sostiene que puedes unificar la forma con la que se reúnen las obras sin reescribir lo que se imprimió. Deja de valer cuando la persona pide que se deje de usar una forma anterior, como en algunos cambios de nombre: entonces conservar y mostrar la forma antigua puede hacer daño, y hay que decidir qué se muestra, a quién y con qué respeto, aunque el libro impreso diga otra cosa.

La forma de portada es un hecho sobre un objeto. La forma preferida es una decisión sobre cómo agruparlo. En un registro bibliográfico pueden convivir: la mención de responsabilidad transcribe la portada y el punto de acceso usa la forma preferida.

### Cómo elegir la forma preferida

No existe una elección universal, pero sí criterios que conviene ordenar y escribir. El primero es **lo que la persona usa hoy** para sí en su obra, y lo que pide. El segundo, la forma más frecuente en sus publicaciones. El tercero, la forma ya establecida en un catálogo de referencia del país o del ámbito, si trabajas con bibliotecas. El cuarto, la completitud suficiente para no confundirse.

Cuando dos criterios chocan, decide y anota por qué. Ana publica desde hace años como «Ana M. de la Vega» y así quiere seguir. Aunque en el contrato figure su nombre completo, la forma preferida de la editorial es la que ella usa. El nombre del contrato es un dato administrativo, no una forma pública.

**Contraejemplo.** Julia podría elegir la forma más larga «porque distingue mejor». Si la autora nunca la usa en público, el catálogo mostraría un nombre que sus lectores no reconocen y que quizá ella no quiere ver impreso.

### Orden de los elementos

Para ordenar y agrupar se suele usar la forma invertida: apellidos, nombre. Las reglas sobre qué parte es el apellido varían por lengua y tradición. Los apellidos compuestos con partículas, como «de la Vega», se tratan de modo distinto según la costumbre nacional y la norma que siga el catálogo: unos ordenan por «Vega», otros por «De la Vega». Los nombres en los que el apellido va primero, o en los que hay un solo nombre, no deben forzarse al modelo «nombre y apellido».

La regla práctica: pregunta a la persona cómo quiere que se ordene, consulta la forma establecida en el catálogo de la biblioteca nacional correspondiente si existe, y anota la decisión. No partas un nombre por el último espacio.

### Variantes y referencias cruzadas

Una **variante** es cualquier otra forma que alguien podría buscar o que aparece en alguna fuente: iniciales, sin tildes, forma completa, nombre anterior, transliteraciones. Se registra con una indicación de «véase» que apunta a la forma preferida.

Las variantes no son basura que haya que borrar. Son el camino por el que la búsqueda llega. Si la antología antigua dice «A. M. Vega», quien tiene ese libro buscará así. Una buena ficha le lleva a la autora.

Conviene anotar, para cada variante, dónde se vio. Eso permite decidir después si era una errata, que puede conservarse como variante de búsqueda pero no usarse nunca más.

### Homónimos: el mismo nombre, otra persona

![Cuatro cuadrantes que cruzan nombres iguales o distintos con personas iguales o distintas y la acción que corresponde](../../../assets/diagramas/clases/27-18-2.svg)

El cuadro cruza coincidencia de nombres y de personas para mostrar qué acción toca en cada caso. Sostiene que la cadena de texto no decide la identidad. Deja de valer en la zona gris donde no sabes si es la misma persona: entonces no hay cuadrante, hay una tarea de comprobación, y mientras tanto se mantienen separados.

Para distinguir homónimos se añaden datos a la forma preferida o a la nota: año de nacimiento si es público y la persona está conforme, profesión, especialidad, lugar. Y, sobre todo, identificadores. No unifiques porque «seguro que es el mismo»: separar dos cosas unidas por error es mucho más trabajo que unir dos separadas.

**Ejemplo.** Aparece otro «Mateo Sombra» que escribe guías de senderismo. Julia comprueba con su contrato y con el interesado que no es el autor de la editorial, crea un registro aparte y añade a ambos la especialidad.

### Seudónimos

Un **seudónimo** es un nombre distinto del civil con el que alguien publica. A veces es un secreto a voces y a veces una protección necesaria. La regla de oro es no revelar lo que la persona no ha revelado.

Si el vínculo entre seudónimo y nombre civil es público y la persona lo acepta, los dos registros pueden relacionarse con una referencia de «véase también», y cada uno reúne las obras firmadas con él. Si el vínculo no es público, la editorial lo conoce por su contrato, pero la tabla de autoridad que se comparte o publica no lo recoge. El dato está en un documento restringido y no viaja a ningún catálogo.

En nuestro caso, el autor permite que se sepa que el ensayo y las novelas son suyos en la solapa, pero pide que las novelas sigan agrupadas bajo «Mateo Sombra». Julia crea dos puntos de acceso relacionados, no uno fusionado. Si más adelante pide ocultar el vínculo, habrá que retirar la relación de lo que la editorial controla y reconocer que las copias ya difundidas pueden seguir mostrándola.

### Cambios de nombre

Las personas cambian de nombre por muchas razones: matrimonio o divorcio, adopción, transición de género, decisión artística o seguridad. La forma preferida pasa a ser la nueva desde que la persona lo pide. Qué hacer con la anterior depende de ella. En algunos casos conviene conservarla como variante de búsqueda, sin mostrarla; en otros, la persona pide que no aparezca en ningún sitio visible y que las nuevas tiradas salgan con el nombre actual.

Trátalo con discreción y pregunta lo mínimo: no hace falta saber el motivo para cambiar un dato. La ley aplicable puede dar derechos sobre la rectificación de datos personales; consulta si corresponde. Esto no es asesoría legal.

### Entidades colectivas

Las organizaciones también son autoras y editoras, y también cambian: de nombre, por fusión, por división. Aquí suele convenir registrar **cada etapa** como un registro, relacionado con el anterior y el posterior, en lugar de reescribir todo con el nombre nuevo. Un informe publicado por la asociación con su nombre antiguo fue publicado por ella con ese nombre; quien lo cita lo cita así.

Distingue la entidad de sus marcas o sellos, y de las personas que la integran. «Asociación de Huerteras del Valle» no es lo mismo que su presidenta, aunque esta firme el prólogo.

### Otras escrituras y transliteraciones

Un nombre en griego, ruso, árabe, chino o japonés se escribe en el alfabeto latino según un sistema de **transliteración** o transcripción, y hay varios. El mismo nombre puede aparecer con grafías muy distintas. Guarda la forma en la escritura original, la forma transliterada que elijas y el sistema usado, y como variantes las otras grafías conocidas. No traduzcas nombres propios salvo que exista una forma tradicional establecida.

Las tildes y la eñe merecen un cuidado parecido. La forma preferida las conserva. Las variantes sin ellas ayudan a la búsqueda en teclados o sistemas limitados, pero no deben usarse para mostrar.

### Identificadores y archivos de autoridad

Un **identificador** como ISNI u ORCID no depende de la grafía, así que une variantes y separa homónimos. ORCID lo gestiona cada persona y es habitual en la investigación; ISNI se asigna a identidades públicas de personas y organizaciones que intervienen en obras creativas. Además, las bibliotecas nacionales mantienen archivos de autoridad, y el fichero internacional virtual de autoridades, VIAF, reúne registros de muchas de ellas.

Antes de copiar un identificador, verifica que corresponde. Los archivos colaborativos contienen errores, incluidas fusiones de dos personas. Comprueba que las obras que el registro atribuye son las de tu autora. No inventes un identificador ni des por bueno uno que has deducido de un nombre parecido.

Cuando trabajas con un seudónimo, puede existir un identificador para la identidad pública; pregunta antes de relacionarlo con nada.

### El registro de autoridad en formato de biblioteca

En el formato MARC 21 de autoridades, la forma establecida de un nombre personal va en el campo 100, las formas remitidas en campos 400, las relacionadas en 500, los otros identificadores en 024 y la fuente consultada en 670. No necesitas escribir MARC, pero la estructura es un buen modelo para tu tabla: forma preferida, variantes, relaciones, identificadores y fuentes.

### La hoja de autoridad de una editorial

Una tabla útil tiene estas columnas: clave interna, forma preferida, forma invertida para ordenar, variantes con origen, relaciones, identificadores verificados, notas de distinción, fuente, fecha de revisión y nivel de difusión, es decir, qué puede publicarse y qué es interno.

La **clave interna** es un código tuyo que no cambia aunque cambie el nombre. Las fichas de cada libro guardan la clave, y de ella sacan la forma que corresponde. Así, al cambiar la preferida, las fichas se actualizan sin tocarlas una a una.

### Qué preguntar a la persona

La forma más segura de acertar es preguntar, y preguntar una vez y bien. Un formulario breve, enviado con el contrato, ahorra años de dudas. Pregunta cómo quiere que se escriba su nombre en la portada y en la ficha, cómo quiere que se ordene, con qué otras formas ha publicado, si tiene identificadores públicos, qué datos pueden mostrarse y cuáles no, y a quién avisar si algo cambia.

Explica para qué se usará cada respuesta y no pidas más de lo necesario. No hace falta la fecha de nacimiento completa si basta con la especialidad para distinguir, ni el documento de identidad para una ficha de catálogo. Deja espacio para «prefiero no decirlo», y trátalo como una respuesta válida.

Guarda las respuestas con su fecha. Cuando más tarde una persona pida un cambio, podrás mostrarle lo que se registró y actualizarlo sin reconstruir la historia. Si trabajas con obras de personas fallecidas o ilocalizables, anota que la forma se decidió con fuentes publicadas y cuáles, para que otra persona pueda revisar la decisión si aparece algo nuevo.

Las editoriales que publican obras colectivas tienen un reto añadido: muchas personas, cada una con una sola aportación. Incluye las preguntas en la carta de autorización, de modo que el nombre que aparece en el índice, el de la nota biográfica y el de la ficha salgan de la misma respuesta.

### Aplicar la autoridad

Decidir no basta. Hay que propagar: fichas comerciales, plataformas, metadatos internos de archivos, página de la editorial. Los canales que tienen su propio perfil de autor, como algunas tiendas, pueden requerir un trámite para fusionar o separar perfiles; las condiciones son de cada uno y conviene verificarlas.

Después, comprueba como lectora: busca la forma preferida y dos variantes en una tienda y en un catálogo, y anota qué aparece. Lo que no aparece es una tarea pendiente, con su responsable.

### Cuando los datos vienen de fuera

Muchas veces no creas el registro desde cero: heredas nombres de un distribuidor, de una importación o de un catálogo anterior. Antes de fundirlos con los tuyos, revísalos como candidatos, no como hechos. Ordena la lista por apellido y mira las filas vecinas: las diferencias de tildes, los espacios dobles y las iniciales saltan a la vista.

Una herramienta puede agrupar formas parecidas y proponer uniones. Úsala para encontrar candidatos, nunca para fusionar sin que alguien confirme. Una regla que une «Luis Mora» y «Luisa Mora» porque difieren en una letra produce un daño difícil de deshacer. Guarda siempre el valor recibido y la clave que le asignaste, para poder separar si te equivocaste.

### El método en una mirada

![Secuencia de cinco pasos: reunir formas de un nombre, comprobar que son la misma persona, elegir la preferida, registrar variantes y aplicar](../../../assets/diagramas/clases/27-18-1.svg)

La secuencia ordena las cinco tareas que has visto por separado. Se ve que elegir la forma preferida llega después de comprobar la identidad, nunca antes, y que el proceso no termina al aplicar: un registro se mantiene. Sostiene que las prisas suelen atacar el segundo paso, porque comprobar cuesta y elegir parece resolver. No representa los casos en que la persona cambia de nombre o retira un permiso, que reabren la secuencia en cualquier punto y a veces obligan a actuar en horas.

Puedes usar la figura como lista de control de cada alta. Antes de dar por cerrado un registro, señala en qué paso está y qué falta. Un registro a medias, marcado como tal, es útil; uno a medias que parece completo es una trampa para quien venga después.

### Fuentes y el peso de cada una

No todas las pruebas valen lo mismo. La propia persona, por escrito, es la mejor fuente sobre cómo quiere firmar y ordenarse. La portada de sus libros es un hecho sobre lo publicado. Un contrato prueba la relación, no la forma pública. Un catálogo de biblioteca refleja una decisión de catalogadores, a veces antigua. Una tienda, una red social o una página de aficionados pueden orientar, pero mezclan datos sin control.

Anota la fuente de cada dato y la fecha en que la viste. Cuando dos fuentes se contradicen, no escojas la que coincide con lo que ya tenías: pregunta cuál está más cerca del hecho. Y si sobre alguien que ya no vive hay discrepancias, apóyate en obras de referencia y en catálogos de bibliotecas nacionales, y deja constancia de la duda en lugar de resolverla en silencio.

### Autores que publicaron en varias editoriales

Una persona puede haber publicado contigo y con otros, con grafías distintas impuestas por cada casa. Tu autoridad no puede cambiar los libros ajenos, pero sí reconocerlos como variantes. Si en tu web o en la biografía que envías a las tiendas reúnes su obra completa, distingue lo que publicas tú de lo que no, para no parecer que ofreces lo que no vendes.

Cuando dos editoriales usan formas distintas para una misma persona, las plataformas pueden tratarlas como dos. La coordinación más eficaz suele pasar por la propia autora, que puede pedir a cada una que adopte la forma que prefiere y reclamar en las tiendas su perfil. No presupongas que te corresponde hacerlo en su nombre sin su permiso.

### Títulos y materias también tienen autoridad

El control de autoridad no se limita a personas. Las obras con muchas ediciones y traducciones se reúnen con un **título preferido**: el libro que en una edición se llama de una forma y en otra de otra queda conectado. Las materias usan vocabularios controlados con sus variantes, como «automóviles» con remisión desde «coches».

En una editorial pequeña, basta con aplicar la misma lógica a las series y a las colecciones: un nombre elegido, una grafía fija, la numeración coherente y una nota con las variantes que hayan aparecido. «Cuadernos del Sur», «Los cuadernos del sur» y «CdS» son tres series para una máquina.

### Lo que la tienda hace por su cuenta

Algunas tiendas crean perfiles de autor automáticamente a partir del texto de cada ficha. Allí tu registro de autoridad no entra: entra lo que escribas en cada campo. Por eso la disciplina práctica es doble: escribir la forma preferida exactamente igual en todas las fichas y, cuando el sistema lo permita, reclamar o administrar el perfil con las condiciones que fije la plataforma, que pueden cambiar.

Si un perfil mezcla dos personas, reúne pruebas, como títulos, identificadores y capturas, y pide la separación por el cauce de soporte. Explica qué obra pertenece a quién, con el ISBN de cada una. Guarda la respuesta. No intentes arreglarlo cambiando la grafía de tu autora para «diferenciarla», porque la separarás de sus propios libros anteriores.

### Mantener el registro vivo

Un registro de autoridad no se cierra nunca. Cambia cuando la persona publica con una forma nueva, pide un cambio, recibe un identificador, fallece, o cuando descubres que dos registros eran uno o que uno eran dos. Revisa la tabla en cada contrato nuevo y, además, de forma periódica.

Guarda un historial: qué cambió, cuándo, por qué y quién lo pidió. Permite deshacer un error y explicar a un distribuidor por qué la forma de sus datos no coincide con la tuya. Cuando retires datos por petición de la persona, el historial no debe conservar más de lo que la ley y el acuerdo permitan; decide con cuidado qué queda.

### Cuánto esfuerzo merece cada nombre

No todos los nombres piden el mismo trabajo. Una autora con varios libros, una forma variable y un nombre común merece un registro completo, con identificadores verificados y revisión periódica. Una persona que aporta un epílogo una sola vez puede bastar con la forma que pidió y la fuente. Un nombre corporativo que aparece en la cubierta y en el sello conviene fijarlo desde el principio, porque se repetirá en todo el catálogo.

Decide con tres preguntas: ¿cuántas fichas usan este nombre?, ¿qué probabilidad hay de confundirlo con otro?, ¿qué daño causaría el error a la persona? Si alguna respuesta es alta, haz el registro completo. Así el control de autoridad crece con tu catálogo sin convertirse en una tarea que nadie termina.

## Ejemplo guiado

### Caso: las tres autorías de Ríos del Sur

Todo es ficticio, incluidos nombres e identificadores, que aquí se representan sin números para no atribuir a nadie uno real.

**Paso 1, reunir.** Julia busca en contratos, portadas, fichas y en dos catálogos. Encuentra para la poeta cinco formas; para el novelista, dos nombres; para la asociación, dos denominaciones y unas siglas.

**Paso 2, comprobar identidad.** Confirma con cada persona que las obras son suyas. En los catálogos aparece otra «Ana Vega», autora de manuales de contabilidad; no es la misma.

**Paso 3, decidir.** Antes, cada ficha decía lo que había escrito quien la cargó. Después:

| Clave | Forma preferida (ordenada) | Variantes | Relaciones | Difusión |
| --- | --- | --- | --- | --- |
| P-01 | Vega, Ana M. de la | Vega, Ana María; Vega, A. M.; De la Vega, Ana | Ninguna | Pública |
| P-02 | Sombra, Mateo | Grafía sin tilde no aplica | Véase también el nombre civil, con su permiso | Pública |
| E-03 | Nombre actual de la asociación | Siglas | Anterior: nombre antiguo, como registro propio | Pública |

En la nota de P-01 escribe: orden por «Vega» según su preferencia; fuente, correo de la autora y portadas. En la de P-02: el vínculo se muestra porque lo autoriza, con fecha del acuerdo. En E-03: el cambio de nombre se documenta con el acta o comunicación de la propia entidad.

**Paso 4, aplicar.** Actualiza las fichas maestras mediante la clave, regenera los archivos electrónicos con la forma nueva y la de ordenación, y pide a dos plataformas la unificación de perfiles.

**Paso 5, comprobar.** Un mes después busca las variantes. En una tienda, la forma «A. M. Vega» sigue en un perfil aparte; anota la reclamación con la fecha. En el catálogo de la biblioteca, la autora figura con la forma «Vega, Ana María de la», establecida antes. Julia no lo llama error: registra esa forma como variante y, si la autora lo desea, envía a la biblioteca la preferencia con su fuente, sabiendo que la decisión es de la institución.

**Contraste antes y después.** Antes: tres libros en la búsqueda de la forma más usada. Después: cinco en la tienda que unificó y la promesa abierta en la otra, con su seguimiento.

### Caso: dos perfiles mezclados

Segundo caso, también ficticio. Un lector escribe a Julia: en la tienda, la página de «Mateo Sombra» muestra, junto a las novelas, una guía de senderismo. Julia sabe que la guía es del otro Mateo Sombra.

No toca su ficha. Reúne los ISBN de las novelas propias, la comprobación de identidad que hizo y el dato distintivo de cada autor, y abre una consulta con la tienda pidiendo separar los perfiles. Mientras, revisa si algo en sus datos favoreció la mezcla: descubre que sus fichas no incluían identificador de la persona y que la biografía de las novelas estaba vacía. Añade una biografía que menciona la especialidad, con el permiso del autor, y el identificador público que él tenía, después de verificar que las obras atribuidas son suyas.

El perfil tarda en corregirse, porque depende de la tienda. Julia anota la fecha, vuelve a mirar y responde al lector con lo que hizo, sin prometer plazos. El caso enseña que separar cuesta más que no mezclar, y que los datos propios pueden prevenir parte del problema aunque no lo resuelvan.

## Práctica

### Taller: tu tabla de autoridad

**Materiales.** Tres autorías reales de tu estantería con variantes, o inventadas con fuentes simuladas; acceso a un catálogo de biblioteca y a VIAF o al catálogo de tu biblioteca nacional; una hoja de cálculo.

**Tiempo.** Unos 90 minutos.

1. **Elegir (10 min).** Una persona con nombre compuesto o iniciales, una con seudónimo o cambio de nombre público y una entidad.
2. **Recoger (20 min).** Todas las formas, con dónde las viste.
3. **Comprobar (20 min).** Contrasta identidad; descarta homónimos y explica cómo.
4. **Decidir (20 min).** Forma preferida, orden, variantes y relaciones, con la regla aplicada.
5. **Identificadores (10 min).** Anota solo los que hayas verificado; si no hay, escríbelo.
6. **Probar (10 min).** Busca dos variantes y registra resultados.

**Entregables.** `tabla-autoridad.md` y `regla-de-nombres.md`, de media página, con los criterios y sus excepciones. No incluyas datos privados de personas reales.

## Ejercicios

### 1. Ordena con cuidado

¿Cómo ordenarías «Juan de la Cruz», «Ana del Río» y un autor con un solo nombre artístico?

**Criterio:** cada decisión cita una regla o una preferencia y reconoce que puede variar por país. **Pista:** no apliques un corte automático en el último espacio.

### 2. ¿Uno o dos?

Dos «Laura Gómez», una con un libro de jardinería y otra con poesía. Di qué comprobarías antes de unirlas.

**Criterio:** al menos tres fuentes o contrastes, y mantenerlas separadas mientras tanto. **Solución comentada:** contratos, contacto con las autoras, identificadores; la coincidencia de tema no prueba identidad ni la diferencia de tema la descarta.

### 3. Seudónimo

Un autor pide que no se relacione su seudónimo con su nombre civil. Indica qué guardas y dónde.

**Criterio:** el vínculo queda solo en un documento restringido y no viaja a catálogos ni archivos. **Pista:** revisa también los metadatos internos de los archivos.

### 4. Entidad que se fusiona

Dos asociaciones se unen con un nombre nuevo. Diseña los registros.

**Criterio:** tres registros relacionados, obras antiguas bajo el nombre con que se publicaron. **Pista:** no reescribas la historia.

### 5. Regla y excepción

Escribe una regla de forma preferida y un caso que la rompa justificadamente.

**Criterio:** la regla es aplicable por otra persona y la excepción dice quién la decide. **Solución comentada:** por ejemplo, «se usa la forma de la última portada», salvo petición expresa de la persona.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Obras de una persona dispersas | No hay forma preferida ni clave | Crear el registro y enlazar fichas |
| Libros ajenos en la página de un autor | Unión por nombre igual | Separar y comprobar identidad |
| Seudónimo revelado | Tabla interna compartida sin filtrar | Marcar nivel de difusión |
| Nombre antiguo visible tras pedir lo contrario | Variante mostrada como forma pública | Separar búsqueda de presentación |
| Apellido mal ordenado | Corte automático | Preguntar y anotar la forma invertida |
| Identificador de otra persona | Copiado sin verificar | Contrastar obras atribuidas |

El más grave es revelar un vínculo que la persona protege, porque no se puede deshacer una vez difundido. Antes de exportar cualquier tabla, filtra por nivel de difusión y revisa el archivo resultante.

El segundo es fusionar homónimos. Ocurre por comodidad, sobre todo en importaciones automáticas. Exige que toda unión automática se proponga y una persona la confirme.

## Autoevaluación

**1. ¿Qué diferencia hay entre forma preferida y forma de portada?**

<details><summary>Respuesta</summary>

La preferida es la elegida para reunir y ordenar; la de portada es la que se imprimió y se transcribe como hecho del objeto.

</details>

**2. ¿Para qué se conservan las variantes?**

<details><summary>Respuesta</summary>

Para que quien busque con otra forma llegue a la persona, y como registro de lo que aparece en las fuentes.

</details>

**3. ¿Cuándo unirías dos registros con el mismo nombre?**

<details><summary>Respuesta</summary>

Solo tras comprobar la identidad con fuentes fiables o con la propia persona. En la duda, separados.

</details>

**4. ¿Qué hace una clave interna?**

<details><summary>Respuesta</summary>

Identifica el registro aunque cambie el nombre, de modo que las fichas se actualizan desde un solo lugar.

</details>

**5. ¿Puedes relacionar un seudónimo con el nombre civil si lo sabes?**

<details><summary>Respuesta</summary>

Solo si es público y la persona lo acepta. De lo contrario, el dato queda restringido y no se difunde.

</details>

**6. ¿Cómo tratas una entidad que cambió de nombre?**

<details><summary>Respuesta</summary>

Con un registro por etapa, relacionados entre sí, conservando las obras bajo el nombre con que salieron.

</details>

**7. ¿Por qué verificar un identificador antes de usarlo?**

<details><summary>Respuesta</summary>

Porque los registros pueden contener errores o fusiones, y un identificador equivocado propaga el error a todos los sistemas.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Registro de autoridad | authority record | Ficha que fija la forma de un nombre y sus relaciones. |
| Forma preferida | preferred name | Forma elegida para reunir y ordenar. |
| Variante | variant name | Otra forma que remite a la preferida. |
| Homónimo | namesake | Persona distinta con el mismo nombre. |
| Seudónimo | pseudonym | Nombre distinto del civil con el que se publica. |
| Transliteración | transliteration | Representación de una escritura con los signos de otra. |
| Clave interna | local identifier | Código propio y estable de un registro. |
| VIAF | Virtual International Authority File | Fichero que agrupa registros de autoridad de varias instituciones. |

## Evidencia y criterio de aceptación

El artefacto es `tabla-autoridad.md`: una tabla de autoridad con forma preferida, variantes e identificadores de tres autorías.

Lista de verificación:

- Cada autoría tiene forma preferida, forma ordenada y clave interna.
- Las variantes indican dónde se vieron.
- Homónimos descartados con su comprobación.
- Identificadores verificados o ausencia declarada.
- Nivel de difusión en cada dato sensible.
- Regla escrita y excepciones justificadas.
- Prueba de búsqueda con variantes.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Formas | Solo un nombre | Preferida y variantes con fuente | Además relaciones y orden justificado |
| Identidad | Se asume | Comprobada | Homónimos tratados y documentados |
| Cuidado | Sin reparar en privacidad | Difusión marcada | Voluntad de la persona consultada y registrada |

## Límites

No enseña las reglas de catalogación de ninguna institución ni el formato MARC de autoridades en profundidad. Las convenciones de nombres varían por lengua, país y época, y los sistemas comerciales tienen sus propios mecanismos de perfiles de autor.

El tratamiento de datos personales, incluidos nombres anteriores y seudónimos, depende de la ley aplicable; no es asesoría legal. No compiles sobre una persona más datos de los que necesitas para distinguirla.

Si usas inteligencia artificial para proponer coincidencias o variantes, verifica cada una con fuentes y no le entregues datos sensibles; puede inventar biografías e identificadores verosímiles. Declara su uso. En accesibilidad, ofrece la tabla en formato legible y no uses solo colores para marcar lo restringido.

### ¿Necesito esto si solo publico mis propios libros?

Sí, en versión mínima: una línea con cómo firmas, cómo se ordena y qué variantes circulan. Te servirá en cada formulario.

### ¿Qué hago si la persona quiere que la forma cambie en libros ya impresos?

Los ejemplares vendidos no cambian. Puedes cambiar los archivos que sigues distribuyendo, las fichas, las páginas que controlas y las reimpresiones. Pide a distribuidores y bibliotecas la actualización de sus datos, sabiendo que cada uno decide y tarda lo que tarda. Explica con franqueza a la persona qué está en tu mano y qué no, y no prometas que la forma anterior desaparecerá de todas partes.

### ¿La biblioteca usa una forma distinta a la mía: tengo que copiarla?

No. Anótala como variante y, si trabajas con catalogadores, comunica tu fuente y la preferencia de la persona. Cada institución sigue sus reglas y puede tener razones que no ves.

### ¿Cómo sé que mi control de autoridad está funcionando?

Mira síntomas concretos y mídelos de vez en cuando. Cuenta cuántas formas distintas de cada autoría aparecen en tus fichas: debería ser una, salvo las que hayas decidido y anotado. Busca en una tienda y en un catálogo tres variantes y comprueba a dónde llevan. Revisa si han llegado quejas de libros ajenos en perfiles propios o de obras que faltan. Si el recuento de formas vuelve a crecer tras una importación, el problema está en la entrada de datos y no en la tabla: añade una comprobación que señale cualquier nombre que no coincida con un registro existente y obligue a decidir si es variante, persona nueva o errata. Así el registro trabaja antes de que el nombre llegue a la calle.

### ¿Quién puede cambiar una forma preferida?

Define un responsable. Si cualquiera puede editar la tabla, pronto habrá dos formas preferidas. Las propuestas pueden venir de todo el equipo, pero la decisión la toma una persona, que anota el motivo y la fecha y avisa a quien genera las fichas.

## Fuentes

- Biblioteca del Congreso de Estados Unidos, MARC 21 Format for Authority Data. Qué respalda: la estructura de encabezamiento, remisiones, relaciones, identificadores y fuentes (sugerida, no consultada en esta versión).
- OCLC, VIAF, Virtual International Authority File. Qué respalda: la agrupación de registros de autoridad de varias instituciones (sugerida, no consultada en esta versión).
- ISO 27729, International Standard Name Identifier. Qué respalda: la identificación de identidades públicas (sugerida, no consultada en esta versión).
- ORCID, documentación oficial. Qué respalda: que cada persona gestiona su identificador (sugerida, no consultada en esta versión).
- IFLA, Declaración de principios internacionales de catalogación. Qué respalda: el criterio de atender a la forma que mejor sirva al usuario (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Esta clase usa ISNI, GTIN y códigos de barras y ISSN, DOI, ORCID y otros identificadores como anclas de identidad, y resuelve el problema que asomó en Metadatos en EPUB y PDF. Se amplía en Control de autoridades, dentro del bloque de bibliotecología, y reaparece en Gestión de metadatos a escala.

El siguiente paso es Descubribilidad en buscadores y catálogos. Con nombres reunidos y datos coherentes, toca comprobar si de verdad se encuentra el libro cuando alguien lo busca.

---

<div align="center">

**[← Clase 27.17](../../27/17/README.md) · [📘 Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 27.19 →](../../27/19/README.md)**

[⏮ Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [Bloque 28 ⏭](../../../partes/28-publicacion-cientifica-y-editorial-academica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
