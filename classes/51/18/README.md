<div align="center">

# 📗 Clase 51.18 — Capstone: accesibilidad, declaración de IA y derechos

**Bloque 51 · Carrera, innovación y proyecto final · clase 18 de 19**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 51.17](../../51/17/README.md) · [📘 Bloque 51](../../../partes/51-carrera-innovacion-y-proyecto-final.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 51.19 →](../../51/19/README.md)**

[⏮ Bloque 50](../../../partes/50-evaluacion-portafolio-y-simuladores.md) · ⛔ último bloque

</div>

---

**Roles que más usan esta parte:** [Publisher y fundador/a de microeditorial](../../../roles/publisher-microeditor.md)

## Antes de empezar

El libro está casi listo. Faltan tres preguntas que un lector, una persona retratada o un distribuidor pueden hacer en cualquier momento: ¿puede usarlo alguien que no ve la pantalla?, ¿se hizo algo con inteligencia artificial?, ¿tienes permiso para todo lo que no es tuyo?

Traes del bloque de publicación digital, EPUB y accesibilidad las pautas y la práctica de alternativas y estructura. Traes del bloque de inteligencia artificial en la creación y edición los usos, sus riesgos y la obligación de verificar. Traes del bloque de derecho de autor, contratos y propiedad intelectual las licencias y los permisos.

El caso es *Manos del Molino*, ficticio: diez crónicas, diez fotografías, una tipografía de texto, otra de títulos, un epígrafe que la autora tomó de un poema, un plano del barrio dibujado a partir de un mapa en línea y varios usos de una herramienta de inteligencia artificial que Nadia anotó a medias.

Vas a producir tres documentos: el informe de accesibilidad, la declaración de uso de IA y el inventario de derechos y permisos.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Auditar estructura, texto alternativo, contraste y navegación de un libro digital.
2. Registrar hallazgos con severidad, corrección y nueva comprobación.
3. Declarar con honestidad qué cumple y qué no, sin reclamar conformidades no verificadas.
4. Redactar una declaración de uso de IA con herramienta, tarea, datos y verificación.
5. Inventariar cada elemento de terceros y su base de uso.
6. Distinguir licencia, permiso, encargo, dominio público y excepción.
7. Decidir qué se retira cuando no hay base.

## Por qué importa

Estas tres revisiones tienen en común que hacen visible algo que el libro, mirado por fuera, no muestra. Una imagen sin alternativa no se nota si ves. Un párrafo generado y no verificado parece tan firme como los demás. Un poema sin permiso se lee igual que uno con él.

El criterio de aceptación son tres documentos: informe de accesibilidad, declaración de uso de IA e inventario de derechos. Cada uno debe permitir que otra persona compruebe lo que afirmas.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Accesibilidad | Revisión con criterios y pruebas | Permite leer de distintas formas |
| Declaración de IA | Registro de usos y controles | Sostiene la confianza |
| Inventario | Un elemento, un titular, una base | Evita usos no autorizados |
| Hallazgo abierto | Límite declarado con plan | No engaña a quien lee |

## La idea, paso a paso

### Qué es auditar

**Auditar** es comparar un producto con criterios escritos, con método y evidencia, y contar lo que se encuentra. No es repasar por encima ni pasar una herramienta. La auditoría tiene alcance (qué archivo y versión), criterios, pruebas, resultados y quién la hizo.

Para el libro digital, los criterios de referencia son las pautas **WCAG** del W3C y la especificación **EPUB Accessibility**, que se apoya en ellas. La versión 1.1 de esta última exige al menos el nivel A de las WCAG, recomienda encarecidamente el AA y pide metadatos de descubrimiento y, si se declara conformidad, identificar quién certifica. Las WCAG 2.2 son recomendación desde 2024 en su redacción vigente consultada.

![Cuatro capas que se revisan en una auditoría de accesibilidad de un libro digital: estructura, alternativas a las imágenes, percepción visual y navegación](../../../assets/diagramas/clases/51-18-1.svg)

Las capas organizan el recorrido: primero lo que sostiene la lectura, después alternativas, percepción y movimiento. No son niveles de importancia: un libro con buena estructura y sin alternativas sigue dejando fuera a alguien. Y no cubren todos los criterios de las pautas, así que no equivalen a una conformidad.

### Estructura y orden de lectura

Comprueba que los títulos son encabezados en jerarquía sin saltos injustificados; que las listas y citas se marcan como tales; que el idioma está declarado y los fragmentos en otra lengua también; y que el orden en que el archivo entrega el contenido es el orden lógico.

Prueba: recorre el libro solo con la navegación por encabezados de un lector de pantalla o de un programa de lectura. Deberías poder llegar a cualquier crónica y saber dónde estás.

### Texto alternativo

La alternativa responde qué aporta la imagen en este lugar. Depende del contexto: la misma foto pide textos distintos en un manual y en una crónica. Sé concreto, breve y no empieces por «imagen de». Si el pie ya dice algo, no lo repitas; complétalo. Lo puramente ornamental se marca para que se omita. Un plano necesita además una descripción de lo que muestra: calles y puntos en un orden útil.

No describas rasgos que no puedes saber ni atribuyas emociones. Pregúntate si la persona retratada aceptaría la descripción.

### Contraste, color y ampliación

Las WCAG 2.2 piden en nivel AA un contraste mínimo de 4,5:1 para texto normal y de 3:1 para texto grande, definido como de al menos 18 puntos o 14 en negrita; los componentes y gráficos necesarios, 3:1. Mide con una herramienta los colores reales, no de memoria.

Ninguna información debe transmitirse solo por color. El texto debe poder ampliarse y reajustarse sin cortarse, y los estilos no deben impedir que el lector cambie fuente, fondo o espaciado.

### Navegación y enlaces

Índice que lleve a cada parte; notas con retorno; enlaces cuyo texto diga adónde van («la autorización de ejemplo», no «aquí»); marcas de páginas si el EPUB pretende corresponder con el impreso, declarando la fuente de la paginación.

### Cómo registrar hallazgos

| N.º | Lugar | Hallazgo | Severidad | Corrección | Recomprobado |
| --- | --- | --- | --- | --- | --- |
| 1 | Foto 3 | Sin alternativa | Alta | Redactada | Sí |
| 2 | Plano | Calles distinguidas solo por color | Alta | Rótulos y trazos | Sí |
| 3 | Cubierta | Subtítulo con poco contraste | Media | Color nuevo | Sí |
| 4 | Audio | No existe versión sonora | Informativa | Declarar | No aplica |

La severidad se define antes: **alta**, impide acceder a contenido; **media**, lo dificulta; **baja**, molesta. El informe termina diciendo qué se probó, con qué programas y versiones, qué no se probó y quién lo hizo.

### Escribir alternativas para las diez fotografías

Haz el trabajo en una tabla con cuatro columnas: imagen, qué aporta en la crónica, pie y alternativa. La segunda columna es la que ordena todo. Si la foto muestra un gesto que el texto no explica, la alternativa debe describirlo. Si solo confirma lo que el párrafo acaba de contar, puede ser breve.

Mantén un patrón flexible: quién o qué, haciendo qué, con qué elemento significativo. Evita enumerar todo lo que se ve. Léelas seguidas para detectar fórmulas repetidas y después una a una mirando la imagen. Los nombres van como la persona autorizó, igual que en el pie.

Cuando dentro de la imagen hay texto que importa, como un cartel del taller o una etiqueta escrita a mano, inclúyelo. Y si la imagen es la cubierta, su alternativa dice título, autoría y lo esencial de lo que muestra.

### Herramientas automáticas de revisión

Además de EPUBCheck existen comprobadores de accesibilidad que recorren el archivo y señalan posibles fallos. Úsalos como primera pasada: encuentran rápido imágenes sin atributo, encabezados saltados o metadatos ausentes. No saben si la alternativa es cierta, si el orden tiene sentido o si un título describe su contenido. Anota la herramienta, su versión y la fecha, y revisa cada aviso, porque habrá falsas alarmas y también silencios.

Un resultado sin avisos no se traduce en «accesible». Se traduce en «la herramienta no detectó problemas de los que sabe detectar», y esa frase, aunque menos vistosa, es la que puedes sostener.

### Qué declarar

Declara características comprobadas y límites. No escribas «cumple WCAG AA» si no revisaste todos los criterios aplicables. Una frase honesta: «Revisión básica de estructura, alternativas, contraste y navegación; sin prueba con personas usuarias de lector de pantalla; no se reclama conformidad».

Las obligaciones legales existen en algunos territorios. En la Unión Europea, la directiva sobre requisitos de accesibilidad de productos y servicios incluye los libros electrónicos; su aplicación y excepciones dependen de la trasposición nacional, así que compruébalo para tu caso.

### Probar con tecnologías de apoyo

Una prueba con lector de pantalla es distinta de mirar el código. Elige tareas concretas y anota lo que ocurre: abrir el libro y saber su título; ir a la sexta crónica; leer un pie y distinguirlo del texto; volver al índice desde una nota; entender una foto. Si usas un programa que no dominas, aprende primero sus órdenes básicas, o la prueba medirá tu torpeza y no el libro.

Repite en dos combinaciones de programa y dispositivo si puedes, porque se comportan de forma distinta. Y distingue un fallo del archivo de una limitación del lector: cambia de programa antes de concluir. Cuando participen personas con discapacidad, acuerda pago, tiempo y tareas, y no les pidas que sean auditoras gratuitas de tu libro.

### Lenguaje comprensible y avisos

La accesibilidad incluye poder entender. En un libro literario no vas a simplificar la voz de la autora, pero sí puedes cuidar lo que rodea al texto: índice claro, títulos que distinguen las piezas, una nota sobre cómo está organizado, explicación de los términos de oficio la primera vez y formato coherente. La página que informa de las características de accesibilidad debe estar escrita sin jerga, porque la leerá quien decide si puede usar el libro.

### El PDF de lectura

Si distribuyes un PDF para leer, audítalo aparte: etiquetas de estructura, orden, alternativas, idioma, título del documento, marcadores y texto real, no imagen de texto. Si no lo vas a preparar así, no lo ofrezcas como alternativa accesible y dirige al EPUB.

### Mantener la declaración al día

Un informe de accesibilidad y una declaración de IA describen una versión. Si cambias fotos, cubierta o texto, revisa lo afectado y actualiza fecha y versión. Si alguien reporta una barrera después de publicar, anótala, responde con un plazo, corrige y registra el cambio. Publica una vía de contacto para ello, y atiéndela.

### Ordenar la corrección por efecto

Con la lista de hallazgos delante, corrige primero lo que impide leer: contenido que no se alcanza, imágenes informativas sin alternativa, orden roto. Después lo que dificulta, como contrastes o enlaces confusos. Lo menor se agrupa. Cuando un fallo se repite, arréglalo en el estilo o en la plantilla y no pieza por pieza, y vuelve a recorrer el libro entero, porque un cambio de estilos puede alterar otras cosas.

Cada corrección lleva recomprobación por el mismo método que la detectó. Marcar «resuelto» porque se cambió el archivo no basta. Si algo no puedes corregir con tus medios, dilo en el informe, explica a quién afecta, ofrece una alternativa real y pon fecha para revisarlo.

### Libros con otras formas

El recorrido anterior vale para un libro de texto corrido con fotos. Si tu proyecto tiene tablas, fórmulas, cómic, mucha maquetación fija, audio o vídeo, aparecen exigencias propias: encabezados de tabla asociados, descripciones de viñetas en orden, subtítulos y transcripciones, control de reproducción. Identifica tu caso al definir el alcance y consulta los criterios correspondientes en lugar de aplicar una lista genérica que no los contempla.

### La declaración de uso de IA

Una **declaración de uso de IA** dice qué sistemas intervinieron, para qué, con qué datos y cómo se verificó. Sirve a la editora, a quien lee y a quien tenga que responder de un error.

![Cuatro cuadrantes con los datos que registra la declaración de uso de inteligencia artificial: herramienta, tarea, datos entregados y verificación humana](../../../assets/diagramas/clases/51-18-2.svg)

La figura reúne los cuatro datos mínimos. La conclusión es que «usé IA» o «no hay nada generado» son frases insuficientes. No resuelve cuánto detalle pide cada editorial, premio o plataforma: comprueba sus condiciones vigentes.

Reconstruye desde el registro de trabajo, no desde la memoria. Incluye usos pequeños: transcripción de entrevistas, sugerencias de título, descripciones de imagen, traducciones de prueba, revisión de erratas. Distingue lo que la herramienta propuso de lo que entró en el libro.

| Herramienta | Tarea | Datos entregados | Verificación | Resultado |
| --- | --- | --- | --- | --- |
| Asistente A (ficticio) | Transcribir dos entrevistas | Audio con consentimiento expreso | Nadia escuchó completo | 14 errores corregidos |
| Asistente A | Proponer títulos | Resumen sin nombres | Elección propia | Ninguno usado literal |
| Asistente A | Borrador de alternativas | Fotografías autorizadas | Cotejo con cada foto | 4 rehechas |

Si entregaste datos sin autorización, no lo ocultes: anótalo, comprueba qué hace el proveedor con ellos, pide borrado si es posible, informa a la persona afectada cuando corresponda y cambia el procedimiento.

La IA no es fuente. Cada hecho que sugirió se verifica en otra parte.

### Dos versiones de la declaración

Conviene tener una **completa** para el expediente y una **breve** para quien lee. La completa lleva la tabla, fechas, datos entregados y verificación. La breve cabe en la página de créditos y dice lo esencial sin adornos, por ejemplo en ficción: «Se usó un asistente de inteligencia artificial para transcribir dos entrevistas, con consentimiento, y para proponer borradores de texto alternativo. Todo fue revisado por la autora contra las grabaciones y las fotografías. El texto de las crónicas fue escrito por la autora».

Cada frase de la breve debe poder sostenerse con la completa. Si la última frase no es exacta porque algún párrafo nació de una sugerencia, dilo.

### Lo que no conviene entregar a una herramienta

Antes de usar un sistema, revisa sus condiciones: si conserva lo que envías, si lo usa para entrenar, dónde lo procesa y quién puede verlo. En un proyecto con personas reales, no subas grabaciones, nombres, datos de salud o conflictos, ni manuscritos de terceros, sin autorización informada y una razón. Muchas tareas se pueden hacer con fragmentos anonimizados, y algunas es mejor hacerlas a mano.

Para verificar, elige una prueba proporcionada al riesgo: escuchar el audio completo en una transcripción, mirar cada foto en las alternativas, comprobar en fuente primaria cada dato que la herramienta afirme. Anota los errores encontrados; son la mejor información para decidir si la usarás otra vez.

### Cuando no hubo registro

Es frecuente descubrir al final que no se anotaron los usos. Reconstruye con lo que haya: historiales de conversación, fechas de archivos, correos, preguntas a cada colaboradora. Marca en la declaración qué está documentado y qué es recuerdo. No rellenes los huecos con lo que habrías preferido hacer. Para el texto afectado por un uso dudoso, vuelve a verificar los hechos como si fueran nuevos.

Desde ese momento, abre un registro con una línea por uso, en el instante en que ocurre. Cuesta un minuto y evita una tarde de reconstrucción. Acuerda con quienes colaboran que harán lo mismo, y que avisarán antes de introducir material tuyo en un sistema.

La ausencia de registro no es en sí una falta grave en un ejercicio; presentarlo como completo sí lo sería.

### Responsabilidad que no se delega

Declarar un uso no traslada la responsabilidad a la herramienta. Quien firma el libro responde de que los hechos sean ciertos, de que las palabras atribuidas se hayan dicho y de que nada ajeno se haya colado. Un sistema puede devolver frases parecidas a textos existentes sin avisar, o completar un hueco de una entrevista con algo plausible que nadie dijo. En una crónica, eso es el peor error posible.

Por eso conviene una regla interna clara: ninguna cita, nombre, fecha ni cifra entra al libro desde una herramienta sin haberse comprobado en la fuente original. Las propuestas de estilo se aceptan una a una, como las de cualquier corrector. Escribe la regla al comienzo del registro y revisa al final si se cumplió.

Comprueba además lo que piden quienes recibirán el libro. Algunas editoriales, concursos, revistas y plataformas tienen requisitos de declaración o limitaciones sobre contenido generado. Léelos en su versión vigente y guarda la fecha.

### El inventario de derechos

Un **inventario** enumera cada elemento que no creaste tú o que toca a otras personas: fotografías, epígrafes, citas, mapas, iconos, tipografías, música de un tráiler, plantillas, imágenes generadas, fragmentos de entrevistas y la imagen de quienes aparecen.

![Secuencia que inventaria cada elemento de terceros, identifica a su titular, define el uso necesario, obtiene licencia o permiso y lo registra o retira el elemento](../../../assets/diagramas/clases/51-18-3.svg)

La secuencia termina en una bifurcación escrita como una sola caja: registrar o retirar. Sostiene que no hay elemento «pendiente» en un libro publicado. No dice cuál es la base válida en tu país, sobre todo si invocas una excepción.

Las bases posibles son distintas:

- **Obra propia**: tú la creaste y no la cediste.
- **Permiso**: el titular autoriza por escrito un uso definido.
- **Licencia**: condiciones generales, como las de una fuente o una **Creative Commons**. Las seis licencias CC exigen reconocer la autoría; según la variante, prohíben usos comerciales, obras derivadas o exigen compartir igual.
- **Encargo**: un acuerdo que dice qué usos se autorizan.
- **Dominio público**: el plazo terminó según la ley aplicable; ojo con traducciones, ediciones y fotografías de la obra.
- **Excepción o límite**, como la cita: depende de la ley y de sus condiciones; consúltalo y anota el razonamiento. No hay un número universal de palabras permitidas.

Además de los derechos de autor, la **imagen y los datos de las personas** tienen sus propias reglas: el permiso del fotógrafo no sustituye el de la retratada.

### Columnas del inventario

Identificador, elemento, ubicación en el libro, autoría y titular, base, alcance (formas, territorio, tiempo, promoción), documento que lo prueba, crédito exigido, vencimiento y estado. El crédito en el libro se genera desde aquí.

### Cómo se redacta un permiso útil

Un permiso que sirve dice quién autoriza y en qué calidad, qué elemento, para qué obra, en qué formas y lenguas, territorio y plazo, si incluye promoción y adaptaciones de formato, si permite recortar o editar, qué crédito se pide, si hay pago y cómo se retira o qué pasa con ejemplares ya impresos. Debe ser comprensible para quien lo firma.

Para una persona retratada, explica con palabras sencillas dónde se verá, que un libro impreso no se puede recoger y que un archivo digital circula. Dale copia. Si quien aparece es menor o no puede decidir por sí, las reglas son más estrictas: consulta antes de incluirlo.

Cuando haya duda sobre quién es titular, como una foto de un álbum familiar, anota lo que sabes y lo que no. Quien guarda una fotografía no es necesariamente quien tiene sus derechos, y la familia retratada puede tener además algo que decir.

### Lo que el inventario no cubre solo

Las marcas, los nombres de comercios, las obras visibles en el fondo de una foto y los documentos privados pueden plantear cuestiones distintas. Anótalos como observación y decide con consejo si hace falta. Añade también tus propios elementos con su fecha de creación: demostrar que una foto es tuya es más fácil si conservas el original.

### Licencias que no conviene leer deprisa

Una licencia es un texto con condiciones, no una etiqueta de «gratis». En una tipografía mira si permite impresión comercial, incrustación en PDF y en EPUB, modificación y cuántos usuarios o equipos cubre. En un banco de imágenes, mira límites de tirada, usos en cubierta, uso con personas en contextos sensibles y si el crédito es obligatorio. En datos de mapas, qué atribución piden y si obligan a compartir derivados.

En las Creative Commons, comprueba la variante y la versión exactas. Una con cláusula no comercial no sirve para un libro que se vende, salvo permiso adicional; una sin obras derivadas no admite que recortes o alteres la imagen más allá de lo que la licencia permita. Guarda la dirección, la fecha y, si es posible, una copia de la página donde constaba, porque las páginas cambian.

### Material generado y material propio

Si el libro incluye imágenes o texto generados, anótalos en los dos documentos: en la declaración, cómo se hicieron; en el inventario, qué condiciones pone la herramienta y qué riesgo de parecido con obras ajenas has revisado. La protección de estos resultados por el derecho de autor es un asunto en discusión y distinto según el país, así que no des por hecho que son tuyos en el mismo sentido que tu texto.

### Una fila de ejemplo

Así se ve una entrada completa, con datos inventados:

> Identificador P02. Elemento: fotografía de las manos de la encuadernadora. Ubicación: crónica 1 y muestra de difusión. Autoría: Nadia Solano. Persona representada: Rosa Benítez. Base: fotografía propia y autorización escrita de la retratada. Alcance: rústica, EPUB, promoción del libro; sin cesión a terceros. Prueba: documento firmado, carpeta de permisos. Crédito: «Fotografía: Nadia Solano». Vigencia: mientras se distribuya esta edición. Estado: cerrado.

La fila permite responder sin buscar: si mañana alguien pide la foto para una exposición, la respuesta es que ese uso no está cubierto y hay que preguntar. Para quien revisa, basta abrir el documento citado y comparar el alcance.

### Créditos generados desde el inventario

La página de créditos y los pies se escriben a partir de la columna de crédito, no de memoria. Algunas licencias piden indicar además la licencia, enlazarla y decir si hubo cambios. Ordena los créditos por ubicación para que se puedan cotejar, y en el EPUB comprueba que sean texto legible y no una imagen. Si alguien pide figurar de otro modo o no figurar, anótalo y respétalo cuando la licencia lo permita.

Guarda las pruebas fuera del archivo que distribuyes: las autorizaciones firmadas contienen datos personales y no deben viajar dentro del paquete ni compartirse por comodidad. En el expediente, restringe quién las ve y anota cuánto tiempo se conservarán.

### El calendario de permisos

Los permisos tardan más que la maqueta. Pide desde el comienzo, registra la fecha de cada petición y fija cuándo insistes y cuándo decides sustituir. Prepara el sustituto mientras esperas, para que la decisión no detenga el cierre. Si un permiso llega con condiciones distintas de las pedidas, como solo para el impreso, actualiza el inventario y actúa en consecuencia: retira el elemento del EPUB o negocia de nuevo.

Cuando un permiso vence, alguien tiene que saberlo antes de reimprimir. Pon la fecha en el mismo calendario donde revisarás los datos del libro, con un responsable con nombre.

### Fotografías de lugares y de objetos

No solo las personas requieren atención. Un local privado puede tener condiciones para fotografiar en su interior, y un cuadro, un mural o un cartel que aparece de fondo puede ser una obra ajena. Antes de publicar, recorre cada imagen ampliada buscando rostros secundarios, matrículas, documentos sobre la mesa, números de teléfono en un cartel y pantallas encendidas. Recortar o desenfocar resuelve muchos casos, siempre que la autorización y el sentido de la foto lo permitan.

Anota la revisión en el inventario, imagen por imagen. Si decides conservar un elemento visible porque es accesorio, escribe la razón y marca la duda para consulta, sin presentar tu criterio como si fuera una regla legal.

### Cuando la revisión llega tarde

Dejar accesibilidad, IA y derechos para el final es cómodo hasta que aparece algo que obliga a rehacer la maqueta. Este entregable se presenta aquí porque revisa el conjunto, pero sus registros deberían haber empezado el primer día.

Si llegas tarde, ordena por riesgo. Primero lo que puede dañar a una persona o usar obra ajena sin base, después lo que impide leer, después lo documental. Lo que no puedas resolver antes de la fecha obliga a elegir entre mover la fecha, retirar el elemento o declarar un límite, y esta última salida no vale para un permiso que falta.

Para el siguiente proyecto, cambia tres hábitos. Pide la autorización en la misma visita en que haces la foto. Escribe la alternativa cuando eliges la imagen, porque en ese momento sabes por qué la pusiste. Anota cada uso de una herramienta al terminarlo.

Haz además una revisión intermedia a mitad del calendario, breve, con las tres tablas aunque estén casi vacías. Verás huecos cuando todavía son baratos: una tipografía sin licencia se cambia en un minuto antes de maquetar y en un día entero después, con índice, lomo y pruebas incluidos.

### Cuando falta la base

Tres salidas: conseguir el permiso, sustituir el elemento o retirarlo. Pedir y no recibir respuesta no es permiso. Atribuir la autoría tampoco. Fija una fecha límite en el calendario, anterior al cierre de archivos.

## Ejemplo guiado

### Caso: tres hallazgos a una semana del cierre

Todo es ficticio.

**El epígrafe.** Cuatro versos de una poeta viva. Base: ninguna. Se escribe a su editorial; no contesta en el plazo. Se retira y se sustituye por una frase de la encuadernadora, con su autorización expresa para ese uso.

**El plano.** Calcado de un servicio de mapas sin revisar sus condiciones. Irene dibuja uno nuevo a partir de datos cuya licencia permite el uso con atribución; anota licencia, fecha y texto de crédito. Las calles, antes distinguidas por color, llevan ahora nombre y trazo.

**Las alternativas.** El borrador automático de la foto 2 decía: «una mujer triste corta cuero». La zapatera no está triste, y la frase inventa un estado. Antes y después:

> Antes: «Una mujer triste corta cuero».
>
> Después: «La zapatera, con delantal, corta una suela de cuero sobre una mesa de madera llena de hormas».

**Anotación en la declaración:** «Cuatro alternativas rehechas; una atribuía una emoción no observable».

**Tipografías.** La de títulos, descargada años atrás, no conserva licencia. Se sustituye por una cuya licencia permite impresión e incrustación en EPUB, con copia del texto de la licencia en el expediente. La paginación se revisa porque cambiaron los anchos, y con ella el índice.

### Caso 2: una persona retira su foto

Ficción. Con los archivos casi cerrados, el afilador dice que prefiere no aparecer en la fotografía, aunque mantiene la crónica.

Se consulta su autorización: preveía retirada antes del cierre de archivos, y se está a tiempo. Se sustituye la foto por una de la rueda de afilar, sin persona. Cambian el pie, el texto alternativo, la nota de créditos y el inventario; se revisa que la imagen retirada no siga en la muestra de difusión ni en el plan de marketing.

> «P07 (ficticio): retirada comunicada por la persona retratada. Sustituida por imagen de la herramienta, autoría propia. Original conservado fuera del paquete de distribución, con acceso restringido, según lo acordado».

Si la petición hubiera llegado con el libro impreso, la respuesta habría sido otra: informar de lo que ya no se puede recoger, retirar los usos futuros, decidir sobre las existencias y consultar qué obliga la norma aplicable. Por eso la fecha límite de retirada se explica al firmar y no después.

### Caso 3: el cruce entre los tres documentos

Ficción. Antes de firmar, Nadia pone los tres documentos lado a lado y hace tres preguntas.

¿Toda imagen que aparece en el informe de accesibilidad figura en el inventario? Falta una: un pequeño dibujo de una llave que separa apartados. Era de un paquete de iconos sin licencia guardada. Se sustituye por un trazo propio y se marca como decorativo.

¿Todo uso de IA de la declaración deja rastro coherente en los otros? La declaración menciona borradores de alternativas; el informe dice que las alternativas las escribió la autora. Se corrige el informe: «borrador asistido, revisado y reescrito por la autora».

¿Los créditos del libro coinciden con el inventario? El crédito del plano no aparecía en el EPUB, solo en el PDF. Se añade, se exporta, se valida otra vez y se recorren las páginas afectadas.

Ninguno de los tres fallos se veía leyendo un documento por separado. El cruce tarda menos de una hora y merece una fila propia en la lista de cierre.

### Cómo se lee el informe resultante

El informe de accesibilidad de la ficción termina así: «Se revisó el EPUB versión 5 con dos programas de lectura y lectura en voz alta; diez alternativas cotejadas; contraste medido en cubierta, texto y plano. Corregidos tres hallazgos altos y dos medios. Queda abierto: no se probó en lectores de tinta electrónica ni con personas usuarias habituales de lector de pantalla. No se reclama conformidad. Responsable y fecha anotados».

Fíjate en la forma: versión, métodos, cifras de lo hecho, lo abierto y lo que no se afirma. Quien lo lea sabe qué puede confiar y qué debería comprobar. No hace falta adornarlo.

## Práctica

### Taller: tres documentos con evidencia

**Materiales.** EPUB y PDF finales, un lector de pantalla o lectura en voz alta, un medidor de contraste, el informe de EPUBCheck, el registro de IA y los permisos.

**Tiempo.** Entre seis y ocho horas.

1. **Alcance y criterios (20 min).**
2. **Recorrido de estructura y navegación (60 min).**
3. **Alternativas una a una (45 min).**
4. **Contraste, color y ampliación (30 min).**
5. **Correcciones y nueva prueba (90 min).**
6. **Declaración de IA (45 min).**
7. **Inventario (90 min).**
8. **Metadatos y créditos actualizados (30 min).**

**Entregables.** `06-acceso-ia-derechos/informe-accesibilidad.md`, `declaracion-ia.md` e `inventario-derechos.csv`.

## Ejercicios

### 1. Alternativa

Describe una foto de tu proyecto en dos contextos.

**Criterio de aceptación:** los textos difieren según la función. **Pista:** qué pregunta el texto que la rodea.

### 2. Contraste

Mide tres combinaciones de tu cubierta.

**Criterio:** anotas razón y umbral aplicable. **Solución comentada:** gris claro sobre blanco suele fallar aunque se vea elegante.

### 3. Declaración

Redacta la de un proyecto en el que se usó IA para corregir erratas.

**Criterio:** cuatro datos y resultado. **Pista:** cuántas propuestas rechazaste.

### 4. Licencia

Elige una imagen con licencia CC y escribe su crédito.

**Criterio:** autoría, fuente, licencia y cambios. **Pista:** mira si permite uso comercial.

### 5. Sin base

Inventa un elemento sin permiso y decide.

**Criterio:** conseguir, sustituir o retirar, con fecha. **Pista:** el silencio no autoriza.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| «Accesible» sin informe | Se confunde con validado | Audita y declara límites |
| Alternativas iguales al pie | Relleno | Di lo que aporta la imagen |
| Declaración reconstruida de memoria | No hubo registro | Anota cada uso al hacerlo |
| «Está en internet» como base | Acceso tomado por permiso | Busca titular y licencia |
| Permiso solo verbal | Confianza | Déjalo por escrito con alcance |
| Créditos incompletos | Se escriben aparte | Genéralos del inventario |

El más serio es declarar lo que no se comprobó, porque desplaza el riesgo a quien confía.

## Autoevaluación

**1. ¿Qué nivel mínimo de WCAG exige EPUB Accessibility 1.1?**

<details><summary>Respuesta</summary>

Nivel A, con recomendación fuerte del AA.

</details>

**2. ¿Basta EPUBCheck para declarar accesibilidad?**

<details><summary>Respuesta</summary>

No; comprueba conformidad formal, no la calidad de alternativas ni la experiencia.

</details>

**3. ¿Qué cuatro datos mínimos lleva la declaración de IA?**

<details><summary>Respuesta</summary>

Herramienta, tarea, datos entregados y verificación humana.

</details>

**4. ¿Atribuir una obra autoriza su uso?**

<details><summary>Respuesta</summary>

No; hace falta permiso, licencia u otra base.

</details>

**5. ¿El permiso de quien fotografía cubre a la persona retratada?**

<details><summary>Respuesta</summary>

No; la imagen y los datos de la persona se rigen por sus propias reglas.

</details>

**6. ¿Qué haces si no llega el permiso antes del cierre?**

<details><summary>Respuesta</summary>

Sustituir o retirar el elemento.

</details>

**7. ¿Qué debe incluir el final del informe de accesibilidad?**

<details><summary>Respuesta</summary>

Qué se probó, con qué, qué no, quién y los límites abiertos.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Auditoría | audit | Comparación documentada con criterios. |
| Texto alternativo | alt text | Equivalente textual de una imagen. |
| Razón de contraste | contrast ratio | Relación de luminosidad entre texto y fondo. |
| Conformidad | conformance | Cumplimiento declarado de una especificación. |
| Declaración de uso de IA | AI use statement | Registro de intervención de sistemas automáticos. |
| Licencia | license | Condiciones que autorizan usos. |
| Permiso | permission | Autorización específica del titular. |
| Dominio público | public domain | Obras cuyo plazo de protección terminó o no tienen protección. |

## Evidencia y criterio de aceptación

El artefacto son el informe de accesibilidad, la declaración de uso de IA y el inventario de derechos y permisos.

**Lista de verificación**

- Alcance, programas y versiones anotados.
- Hallazgos con severidad y recomprobación.
- Límites declarados sin conformidad no probada.
- Cada uso de IA con sus cuatro datos.
- Cada elemento de terceros con base, alcance y documento.
- Nada pendiente dentro del libro; créditos y metadatos coherentes.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Afirmaciones generales sin pruebas |
| Suficiente | Tres documentos completos y coherentes |
| Sólido | Además, prueba con otra persona, hallazgos recomprobados y sustituciones documentadas |

## Límites

No es una certificación de accesibilidad ni asesoría legal. Las reglas sobre derecho de autor, excepciones, imagen, datos personales, accesibilidad y transparencia en IA cambian entre países y en el tiempo. Las condiciones de herramientas y licencias deben consultarse en su versión vigente.

### Preguntas frecuentes

**¿Debo declarar el corrector ortográfico?** Sigue la política de quien publica. Si no hay, declara los sistemas que generan o transforman contenido y di que usaste corrección ortográfica convencional.

**¿Tengo que auditar otra vez tras una corrección pequeña?** Revisa lo afectado y vuelve a validar el archivo. Si cambiaste estilos, plantilla o estructura, recorre todo. Anota en el informe qué alcance tuvo la nueva comprobación y con qué versión.

**¿Qué hago con una cita muy breve de una canción?** No supongas que la brevedad autoriza. Las letras suelen tener titulares activos y las excepciones dependen de la ley aplicable y del propósito. Pide permiso, consulta o sustituye.

**¿Quién debe revisar estos documentos?** Idealmente alguien que no los haya escrito. Puede tomar tres filas del inventario, tres usos de IA y tres hallazgos, e ir a la prueba de cada uno. Lo que no pueda comprobar vuelve a estar abierto.

**¿Puedo decir que no usé IA?** Solo si lo sabes de todo el proceso, incluidas las herramientas de tus colaboradores; pregúntales.

## Fuentes

- World Wide Web Consortium, EPUB Accessibility 1.1. Qué respalda: requisitos de conformidad, nivel mínimo de WCAG y metadatos. (oficial, consultada el 2026-12-27)
- World Wide Web Consortium, Web Content Accessibility Guidelines (WCAG) 2.2. Qué respalda: contrastes mínimos y alternativas textuales. (oficial, consultada el 2026-12-27)
- Creative Commons, sobre las licencias. Qué respalda: las seis licencias y sus condiciones. (oficial, consultada el 2026-12-27)
- Unión Europea, Directiva (UE) 2019/882 sobre requisitos de accesibilidad de productos y servicios. Qué respalda: la existencia de obligaciones para libros electrónicos. (sugerida, no consultada en esta versión)
- Organización Mundial de la Propiedad Intelectual, información sobre derecho de autor. Qué respalda: derechos patrimoniales y morales. (oficial, consultada el 2026-12-27)

## Conexiones y siguiente paso

Esta clase se apoya en los bloques de accesibilidad, de inteligencia artificial y de derechos, y revisa lo producido en Capstone: cubierta, interior, EPUB y PDF de impresión, y en Capstone: contrato modelo, plan multicanal y marketing.

La siguiente y última, Capstone: analítica, preservación y presentación final, decide qué se va a medir, cómo se conservará el libro y cómo se defiende el proyecto entero.

---

<div align="center">

**[← Clase 51.17](../../51/17/README.md) · [📘 Bloque 51](../../../partes/51-carrera-innovacion-y-proyecto-final.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 51.19 →](../../51/19/README.md)**

[⏮ Bloque 50](../../../partes/50-evaluacion-portafolio-y-simuladores.md) · ⛔ último bloque

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
