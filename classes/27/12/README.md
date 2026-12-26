<div align="center">

# 📗 Clase 27.12 — Metadatos para plataformas de autopublicación

**Bloque 27 · Metadatos, identificadores y descubribilidad · clase 12 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 27.11](../../27/11/README.md) · [📘 Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 27.13 →](../../27/13/README.md)**

[⏮ Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [Bloque 28 ⏭](../../../partes/28-publicacion-cientifica-y-editorial-academica.md)

</div>

---

**Roles que más usan esta parte:** [Redactor/a y copywriter](../../../roles/redactor-copywriter.md) · [Indexador/a y documentalista](../../../roles/indexador-documentalista.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md) · [Especialista en metadatos e ONIX](../../../roles/especialista-metadatos-onix.md) · [Bibliotecario/a y catalogador/a](../../../roles/bibliotecario-catalogador.md)

## Antes de empezar

En la clase sobre sinopsis, texto de ventas y SEO redactaste los textos que presentan un libro. Antes habías aprendido qué es un identificador, cómo se clasifica por materia y cómo se eligen palabras clave y categorías. También viste, en el bloque de autopublicación y plataformas online, cómo funciona el proceso de publicar por tu cuenta. Aquí juntas todo eso en el momento concreto en que un formulario te pide datos y no admite divagaciones.

El caso que nos acompañará es ficticio. Ignacio Paredes ha escrito una guía práctica titulada *Huerto en balcón*, con un subtítulo que aún no ha decidido. Quiere venderla en formato electrónico y en tapa blanda a través de dos plataformas de autopublicación, a las que llamaremos la primera y la segunda para no suponer condiciones que no hayamos comprobado. Cuando abre los formularios descubre que no preguntan lo mismo, que uno permite varios colaboradores y el otro pide separar nombre y apellidos, y que la descripción que había escrito contiene una frase que probablemente no debería estar ahí.

Vas a producir dos archivos: `ficha-maestra.md`, con un valor aprobado para cada dato del libro, y `equivalencias.md`, una tabla que indica campo por campo qué se envía a cada plataforma, qué se adapta y qué se queda fuera. No necesitas cuentas en ninguna plataforma para hacer el trabajo; si las tienes, no publiques nada como parte del ejercicio.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Enumerar los grupos de datos que una plataforma de autopublicación suele pedir y explicar qué función cumple cada uno en la venta.
2. Construir una ficha maestra con un valor, un origen y una fecha por campo, separada de los límites de cualquier formulario.
3. Elaborar una tabla de equivalencias entre dos plataformas que declare las pérdidas y las adaptaciones.
4. Distinguir los campos difíciles de cambiar de los fáciles y decidir en qué orden aprobarlos.
5. Revisar un título, un subtítulo, una descripción y una lista de palabras clave contra reglas consultadas y fechadas.
6. Verificar la página publicada contra la ficha maestra y registrar las discrepancias.

El resultado central no es saber rellenar un formulario concreto, porque los formularios cambian. Es saber preparar los datos de modo que cualquier formulario se rellene sin improvisar y se pueda auditar después.

## Por qué importa

Una plataforma de autopublicación convierte lo que escribes en sus casillas en la página que verá quien compra. No hay, por lo general, una persona editora que revise tu subtítulo antes de que salga al mundo. Eso es una libertad y también una responsabilidad: los errores que en una editorial habría detenido alguien llegan directos a la tienda.

Además, los datos que cargas no solo se muestran. Sirven para clasificar el libro, para relacionarlo con búsquedas, para calcular el precio en distintos países, para decidir si el archivo se acepta y, en la edición impresa, para fabricar el objeto correcto. Un dato mal cargado puede producir un rechazo, una página confusa, una categoría absurda o un ejemplar con el lomo mal calculado.

Ignacio, por ejemplo, podría escribir como subtítulo una ristra de términos para aparecer en más búsquedas. Si la plataforma lo rechaza, pierde días. Si lo acepta y después descubre que no puede cambiarlo sin crear una edición nueva, el problema dura mucho más. El momento de pensar es antes de pulsar el botón.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Ficha maestra | Un valor aprobado por dato, con origen | Evita que cada canal invente su versión |
| Equivalencias | Cada casilla recibe un dato o queda vacía a sabiendas | Hace visibles las pérdidas |
| Reglas de plataforma | La casilla tiene condiciones propias | Un incumplimiento puede frenar la publicación |
| Campos fijos | Algunos datos no se editan después | El coste del error sube mucho |
| Verificación pública | Se mira la página como comprador | Lo escrito no siempre es lo mostrado |

## La idea, paso a paso

### Qué es un formulario de publicación

Un formulario de publicación es una interfaz que traduce tus respuestas a la base de datos de una plataforma. Cada casilla corresponde a un campo, y cada campo tiene un tipo (texto, lista cerrada, número, fecha), unas condiciones y un uso. Tú ves casillas; la plataforma ve registros que después alimentan la tienda, el buscador interno, los informes y la fabricación.

Pensarlo así cambia la manera de rellenarlo. La pregunta deja de ser «¿qué pongo aquí?» y pasa a ser «¿qué hará el sistema con esto?». Si la respuesta es mostrarlo en la cabecera de la página, conviene que sea exacto y legible. Si es usarlo para relacionar el libro con búsquedas y no mostrarlo, conviene que describa lo que el lector podría buscar. Si es calcular un precio, conviene que sea un número sin adornos y en la moneda correcta.

**Ejemplo.** En el formulario de *Huerto en balcón*, el campo «título» alimenta la cabecera, la miniatura y el nombre del archivo que ve el comprador en su biblioteca digital. Un título como «HUERTO EN BALCÓN - GUÍA DEFINITIVA 2027 PARA PRINCIPIANTES» mezcla título, promesa y fecha en un solo lugar, y los tres se estorban.

**Límite.** Desde fuera no siempre sabes qué hace la plataforma con un campo. La ayuda oficial explica algunas cosas y calla otras. Cuando no lo sepas, trata el campo como si pudiera mostrarse al público: es la suposición que menos daño causa.

### Los grupos de datos que casi siempre te piden

Los nombres cambian de una plataforma a otra, pero los datos suelen organizarse en unos pocos grupos. Conviene conocerlos porque la ficha maestra se organiza igual.

El primero es la **identificación de la obra**: título, subtítulo, nombre de la serie y número dentro de ella, número de edición e idioma. El idioma merece atención: decide en qué catálogo y para qué lectores aparece el libro, y una guía en español marcada como inglés quedará donde nadie la busca.

El segundo es la **responsabilidad**: autoría principal y otros colaboradores, como quien traduce, ilustra, prologa o edita. Cada persona lleva un papel. Poner al ilustrador como coautor puede parecer un gesto generoso, pero declara algo que no es cierto y puede contradecir el contrato que firmaste con él.

El tercero es el **contenido**: descripción, categorías, palabras clave, público al que se dirige y, cuando corresponde, avisos sobre contenido para adultos.

El cuarto son los **derechos**: si eres titular, si la obra está en dominio público y en qué territorios puedes venderla. La plataforma no verifica por ti que tengas derecho a lo que declaras. Qué puedes declarar depende de la ley aplicable y de tus contratos; esto no es asesoría legal.

El quinto es la **oferta comercial**: precio por territorio o moneda, fecha de publicación, posibilidad de preventa y programas opcionales.

El sexto es el **objeto**: archivo del interior, archivo de cubierta, tamaño de página, tipo de papel, acabado, identificador de la edición y, en formato electrónico, las propiedades del propio archivo.

Cuando ordenas los datos por grupos ves enseguida cuáles dependen de otros. El precio depende del formato; el lomo depende del número de páginas y del papel; las categorías dependen de lo que el libro es. Rellenar en orden de dependencia evita volver atrás.

### La ficha maestra

La **ficha maestra** es el documento propio donde decides el valor correcto de cada dato, antes y con independencia de cualquier formulario. No es una copia de lo que hay en una tienda: es la fuente de la que salen las copias.

Una ficha útil tiene, para cada campo, al menos cuatro cosas: el valor, el origen (de dónde sale ese valor: portada definitiva, contrato, cálculo, decisión tuya), la fecha en que se aprobó y quién lo aprobó. Si trabajas solo, ese último dato parece trivial, pero te obliga a distinguir lo decidido de lo provisional.

Mira dos entradas de la ficha de Ignacio. «Título: Huerto en balcón. Origen: portada final, versión 3. Aprobado». «Subtítulo: pendiente; opciones A y B. No cargar». La segunda entrada es tan útil como la primera, porque impide que una mañana de prisa convierta una opción descartada en el subtítulo oficial.

¿Por qué no usar el formulario como ficha? Porque el formulario impone sus límites a los datos. Si una casilla admite pocos caracteres y tú solo conservas la versión recortada, la versión completa se pierde. La ficha guarda la versión completa y, aparte, las versiones adaptadas, cada una vinculada a su destino.

**Contraejemplo.** Un archivo llamado `datos-finales-bueno-v2.docx` con la descripción pegada desde la tienda, sin fecha ni origen, no es una ficha maestra. No permite saber si esa descripción es la aprobada o la que alguien modificó en la web.

**Consecuencia.** Con ficha maestra, añadir una tercera plataforma cuesta una columna más en la tabla de equivalencias. Sin ella, cuesta reconstruir los datos a partir de páginas publicadas, con todos sus errores incluidos.

![Secuencia de cinco pasos: reunir datos, fijar la ficha maestra, mapear a cada plataforma, cargar y verificar la página publicada](../../../assets/diagramas/clases/27-12-1.svg)

La figura recorre el camino desde los datos sueltos hasta la página publicada. Sostiene que la decisión sobre cada valor ocurre en el segundo paso y que los tres siguientes son traducción, carga y comprobación. Deja de valer cuando la carga revela algo que no sabías, por ejemplo que un campo no admite cierto signo: entonces vuelves a la ficha, decides allí la versión adaptada y sigues. Lo que no conviene es decidir dentro del formulario y dejar la ficha atrás.

### La tabla de equivalencias

Una **tabla de equivalencias**, o mapeo, dice para cada dato de tu ficha en qué casilla de cada plataforma va, con qué forma y con qué pérdida. Ya conoces la idea por las clases de formatos de intercambio: casi nunca hay correspondencia perfecta.

Las diferencias suelen ser de cuatro tipos. **De forma**: una plataforma pide «nombre» y «apellidos» por separado y otra un solo campo. **De capacidad**: una admite más categorías o una descripción más larga. **De vocabulario**: cada una tiene su propia lista de categorías, que puede derivar de un esquema temático conocido o ser propia. **De existencia**: una tiene un campo para la serie y otra no, de modo que el dato se pierde o se refugia en otro lugar.

Ese último caso tienta a hacer trampas. Si la segunda plataforma no tiene campo de serie, ¿metes el nombre de la serie en el título? Puede ser legítimo si la portada lo muestra como parte del título y las reglas lo admiten; no lo es si inventas un título distinto del que figura en el libro. La tabla debe decir qué hiciste y por qué.

Un formato práctico tiene seis columnas: campo de la ficha, valor maestro, casilla en la primera, casilla en la segunda, adaptación aplicada y pérdida. La columna de pérdida es la que distingue un mapeo honesto de una copia. Escribir «la segunda no muestra el número de serie; el lector no sabrá que es el volumen dos salvo por la portada» te permite decidir si compensa mencionarlo en la descripción.

### Reglas de plataforma: leerlas con fecha

Cada plataforma publica condiciones sobre lo que admite en sus campos. Esas condiciones cambian, así que cada regla que anotes necesita la fuente y la fecha en que la leíste.

Como ejemplo documentado, la ayuda de Kindle Direct Publishing (KDP), consultada el 2026-12-26, indica que título y subtítulo juntos deben tener menos de 200 caracteres; que el título debe recoger el título real tal como aparece en la cubierta, sin términos genéricos añadidos, referencias a otros autores o promociones; que se pueden elegir hasta tres categorías; y que se admiten hasta siete palabras o frases clave. Para la descripción, la misma ayuda pide no incluir datos de contacto, direcciones web, reseñas, peticiones de reseña, publicidad, información de precio o disponibilidad ni datos sujetos al momento. Verifica la vigencia antes de aplicar cualquiera de estas reglas, y no supongas que otra plataforma tiene las mismas.

Fíjate en cómo se anota: la regla, a quién pertenece, dónde se leyó y cuándo. «Las tiendas no admiten reseñas en la descripción» es una generalización que nadie puede comprobar. «La ayuda de KDP, consultada tal día, pide no incluirlas» es una afirmación que otra persona puede verificar.

Las reglas también expresan una intención que conviene entender. Prohibir en el título nombres de otros autores evita que un libro se cuele en sus búsquedas. Prohibir precios en la descripción evita que un texto fijo contradiga un precio variable. Si entiendes el porqué, anticipas casos que la lista no menciona.

### Título y subtítulo

El **título** es el dato más visible y el más difícil de deshacer. Según la ayuda de KDP consultada, algunos campos, entre ellos título y subtítulo, no se editan libremente después de publicar, lo que obliga a tratarlos como parte de la edición. Aunque otra plataforma permita cambiarlos, las copias ya vendidas, las reseñas y los enlaces seguirán asociados al anterior.

La regla práctica es la coincidencia: el título del formulario debe ser el de la cubierta y el de la portada interior. La ortografía, las mayúsculas y la puntuación siguen las normas de la lengua, no el grito publicitario.

El **subtítulo** aclara de qué trata el libro cuando el título no basta. «Huerto en balcón» sugiere el tema; «Cultivar hortalizas en macetas con poca luz» añade el alcance y la condición. Compáralo con «Huerto en balcón: plantas, macetas, jardinería, fácil, principiantes, regalo». Lo segundo no es un subtítulo, es una lista de búsquedas disfrazada. Se lee mal, puede incumplir las reglas y no promete nada concreto.

**Decisión.** Si dudas entre dos subtítulos, pregunta cuál seguirá siendo verdad dentro de tres años. «Guía 2027» envejece; «con poca luz» no.

### Autoría, colaboradores y nombres

Los nombres se cargan una vez y aparecen en muchos sitios. Antes de escribirlos, decide la **forma preferida**: cómo se firma exactamente, con o sin segundo apellido, con o sin inicial. Una autora que aparece como «M. Soto» en un libro y «Marta Soto Vera» en otro puede quedar dividida en dos identidades dentro de la tienda. La clase Datos de autoridad y control de nombres desarrolla esto.

Cuando un formulario separa nombre y apellidos, los apellidos compuestos sufren. «Ana Pérez de la Fuente» debe conservar «Pérez de la Fuente» como apellido; si el sistema toma «Fuente», ordenará mal y confundirá al lector. Anota en la ficha la partición correcta y cópiala igual en todos los canales.

Cada colaborador debe figurar con su función real y con su consentimiento sobre la forma del nombre. Un seudónimo es legítimo y frecuente; usarlo de modo coherente es parte del trabajo. Los datos personales que entregas a la plataforma para cobrar (identidad, datos fiscales y bancarios) son otra cosa: no pertenecen a la ficha del libro y no deben guardarse en ella.

### Descripción, categorías y palabras clave en el formulario

Estos tres campos ya los trabajaste en clases anteriores. Aquí interesa cómo se comportan dentro de una plataforma.

La **descripción** admite a veces un formato limitado, como negritas o párrafos. No des por hecho que lo que ves en el editor se verá igual en la tienda, en el teléfono o en el lector electrónico. Escribe de modo que, si el formato desaparece, el texto siga teniendo sentido. Pon lo importante al principio, porque muchas páginas muestran solo las primeras líneas y ocultan el resto tras un botón.

Las **categorías** se eligen de la lista de cada plataforma. Parte de tu clasificación temática de la ficha maestra y busca la categoría más específica que describa el libro completo. Una guía de huerto en balcón puede encajar en jardinería urbana o en cultivo de hortalizas; no encaja en «bienestar» solo porque cultivar relaje, si el libro no trata de eso.

Las **palabras clave** completan lo que título y categorías no dicen: situación («piso sin terraza»), público («primera vez que cultivas»), condición («orientación norte»). Repetir el título gasta casillas. Usar el nombre de un divulgador famoso es engañar, y las reglas consultadas lo excluyen expresamente.

### Precios, territorios, fechas e identificadores

El **precio** se declara por formato y, según la plataforma, por mercado. Anota en la ficha el precio de referencia en tu moneda y cómo decidiste los demás: conversión automática de la plataforma o precio fijado a mano. Algunos países regulan el precio de los libros; si vendes allí, infórmate sobre la ley aplicable antes de fijarlo.

Los **territorios** repiten tus derechos. Declarar «todo el mundo» porque es la opción por defecto puede contradecir un contrato que cedió a alguien la venta en un país. Revisa los contratos antes de aceptar el valor preseleccionado.

La **fecha de publicación** y la fecha en que subes el archivo no son lo mismo. Si reeditas en una plataforma un libro que ya existía, algunas piden la fecha original. Guarda ambas en la ficha y no inventes una para que el libro parezca reciente.

El **identificador** depende del formato y del canal. Algunas plataformas asignan un código propio y ofrecen un ISBN gratuito que sirve dentro de sus condiciones; otras aceptan el tuyo. Un ISBN ofrecido por una plataforma suele figurar con ella como sello o estar limitado a su uso; lee las condiciones antes de elegirlo. Recuerda que cada formato necesita el suyo y que la asignación depende de la agencia de tu país.

### Qué se puede cambiar y qué no

No todos los errores cuestan igual. Antes de cargar, clasifica los campos por dos criterios: cuán difícil es cambiarlos y cuánto afectan a la venta.

![Cuatro cuadrantes que cruzan campos fáciles o difíciles de cambiar con alto o bajo efecto en la venta](../../../assets/diagramas/clases/27-12-2.svg)

El cuadro cruza esos dos criterios. Muestra que la revisión más severa va al primer cuadrante, donde un error es a la vez visible y costoso, mientras que en el cuarto puedes permitirte probar. Sostiene una forma de repartir el tiempo: no releer diez veces las palabras clave si nadie ha comprobado el ISBN. No vale como lista universal de qué campo es editable en qué plataforma; eso hay que leerlo en la ayuda vigente de cada una, y un campo que hoy se cambia mañana puede requerir intervención del soporte.

Para los campos fáciles de cambiar rige otra disciplina: registro. Cada cambio se anota con fecha, valor anterior y motivo. Si dentro de dos meses las ventas se mueven, sabrás qué tocaste. Sin registro solo tendrás recuerdos.

### Coherencia entre plataformas

El mismo libro en dos tiendas debería contar la misma historia. Coherencia no significa que los textos sean idénticos: una descripción puede ser más corta en un sitio y las categorías tener nombres distintos. Significa que ningún dato contradiga a otro: mismo título, misma autoría, misma edición, mismo número aproximado de páginas para el mismo objeto, precios que respondan a una política explicable.

Las contradicciones aparecen sobre todo después del lanzamiento. Corriges una errata en la descripción de la primera plataforma y olvidas la segunda. El remedio es la secuencia fija: se cambia la ficha maestra, se revisa la tabla y se actualizan todos los destinos, marcando cada uno como hecho.

![Comparación entre rellenar cada formulario de memoria y cargarlo desde una ficha maestra con tabla de equivalencias](../../../assets/diagramas/clases/27-12-3.svg)

La comparación opone las dos maneras de trabajar que has visto a lo largo de la clase. En la primera, cada formulario se rellena con lo que se recuerda en ese momento y las diferencias aparecen solas. En la segunda, las diferencias existen igualmente, pero cada una tiene una razón escrita que otra persona puede leer. La conclusión es que la ficha no elimina las versiones distintas: las vuelve deliberadas. Deja de valer si la ficha se abandona tras la primera carga, porque entonces la segunda columna se convierte poco a poco en la primera.

Ten en cuenta además que algunos programas opcionales de las plataformas exigen exclusividad. Si marcas uno sin leer, puedes comprometerte a no ofrecer el libro electrónico en otro sitio durante un periodo. Ese no es un dato de la ficha: es una decisión contractual que conviene tomar aparte y con las condiciones delante.

## Ejemplo guiado

### Caso: cargar Huerto en balcón en dos plataformas

Todo lo que sigue es ficticio. Las plataformas primera y segunda son inventadas y sus límites sirven solo para practicar.

**Paso 1, reunir.** Ignacio pone juntos la portada final, la página de créditos, el contrato con la ilustradora, el recuento de páginas y sus dos archivos.

**Paso 2, ficha maestra.** Este es un extracto:

> Título: Huerto en balcón. Subtítulo: Cultivar hortalizas en macetas con poca luz. Autor: Paredes, Ignacio. Ilustradora: Salas, Jimena (ilustraciones interiores, no cubierta). Idioma: español. Edición: primera. Serie: ninguna. Formatos: electrónico reajustable y tapa blanda, 148 páginas. Materia: jardinería en espacios pequeños. Territorios: los que autorizan sus contratos, sin exclusiones.

**Paso 3, descripción antes y después.** Su primer borrador decía:

> «¡El mejor libro de huerto que leerás! Miles de lectores ya cosechan tomates. Solo esta semana a precio especial. Escríbeme a mi correo para recibir regalos».

Cada frase tiene un problema: una valoración que el libro no puede probar, una cifra inventada, un precio y un plazo que caducan y un dato de contacto. La versión corregida dice:

> «¿Tienes un balcón con pocas horas de sol y quieres cosechar algo? Esta guía explica qué hortalizas toleran la sombra parcial, cómo elegir macetas y sustrato, y cómo regar sin encharcar. Incluye un calendario de siembra para adaptar a tu clima y dibujos de cada montaje».

La segunda describe contenido comprobable. Ignacio revisa que el calendario y los dibujos existan de verdad en el libro.

**Paso 4, equivalencias.** Anota, entre otras, estas filas: autor va en un único campo en la primera y en dos en la segunda (Paredes como apellido); ilustradora tiene función propia en la primera, y en la segunda no existe el papel, de modo que Ignacio la menciona en la descripción y en los créditos interiores; la primera admite tres categorías y la segunda dos, así que descarta la menos específica; la segunda recorta la descripción, por lo que prepara una versión corta que conserva la pregunta inicial y la promesa principal.

**Paso 5, verificar.** Tras la publicación simulada, abre la página como comprador, en el teléfono. La primera línea de la descripción se corta antes de decir de qué trata en la segunda plataforma. Reordena la versión corta en la ficha, la vuelve a cargar y anota la fecha.

El caso enseña que la pérdida de la ilustradora en el segundo canal no se resolvió falseando su papel, sino declarando dónde quedaría reconocida.

## Práctica

### Taller: una ficha, dos destinos

**Materiales.** Un libro propio en preparación o uno ficticio con datos completos; la ayuda pública de dos plataformas, abierta en su versión vigente; una hoja de cálculo. No hace falta crear cuentas: basta con la documentación.

**Tiempo.** Unos 90 minutos.

1. **Inventario (15 min).** Lista todos los datos que ya tienes del libro y marca los que faltan.
2. **Ficha maestra (20 min).** Crea `ficha-maestra.md` con valor, origen, fecha y estado (aprobado o pendiente) para cada campo de los seis grupos.
3. **Lectura de reglas (20 min).** En cada plataforma, anota las condiciones de título, descripción, categorías, palabras clave y nombres, con la dirección de la página y la fecha de consulta. Si no encuentras un límite, escribe «no localizado»; no lo supongas.
4. **Equivalencias (20 min).** Construye `equivalencias.md` con las seis columnas descritas.
5. **Versiones adaptadas (10 min).** Redacta la descripción corta y las listas de categorías de cada destino.
6. **Prueba de coherencia (5 min).** Pide a otra persona que compare las dos columnas y busque contradicciones.

**Entregables.** `ficha-maestra.md`, `equivalencias.md` y una nota de cinco líneas con los tres datos que más te costó fijar.

## Ejercicios

### 1. Clasifica por coste de error

Ordena en la matriz de la segunda figura estos campos: ISBN, palabras clave, precio, título, número de serie, descripción.

**Criterio de aceptación:** cada colocación tiene una razón basada en tu plataforma elegida o declarada como supuesto. **Pista:** si no sabes si un campo se puede editar, búscalo en la ayuda antes de colocarlo.

### 2. Repara un subtítulo

Reescribe «Cocina fácil: recetas, ahorro, saludable, rápido, para estudiantes, regalo ideal».

**Criterio:** una sola idea de alcance y público, sin lista de términos y sin juicios de calidad. **Solución comentada:** algo como «Recetas económicas con una sola sartén para quien cocina por primera vez» funciona si el libro cumple cada parte; «saludable» solo entra si puedes explicar en qué sentido.

### 3. El apellido partido

Indica cómo cargarías «María José de la Torre Ibáñez» en un formulario con dos casillas.

**Criterio:** la partición respeta la forma que ella usa y queda escrita en la ficha. **Pista:** no la decidas tú; es un dato que se pregunta a la persona.

### 4. Campo inexistente

La plataforma no tiene casilla de traductor. Propón qué hacer.

**Criterio:** la solución no atribuye una función falsa, indica dónde queda reconocida la persona y lo anota como pérdida. **Pista:** revisa también lo que dice el contrato de traducción sobre el crédito.

### 5. Audita una página ajena

Elige la página de un libro en una tienda y localiza tres datos que parezcan contradictorios o impropios de su campo.

**Criterio:** cada hallazgo cita el campo, explica el efecto en quien compra y no atribuye mala intención. **Pista:** compara subtítulo, descripción y categorías entre sí.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Subtítulo convertido en lista de búsquedas | Se confunde visibilidad con acumulación | Una sola idea en el subtítulo; los términos van a palabras clave |
| Cada tienda muestra una autoría distinta | Se escribió de memoria en cada formulario | Fijar la forma preferida en la ficha maestra |
| Territorios marcados sin revisar | Se acepta el valor por defecto | Contrastar con los contratos antes de cargar |
| Regla aplicada que ya no existe | Se copió de un artículo antiguo | Leer la ayuda oficial y anotar la fecha |
| Precio o fecha dentro de la descripción | Se escribe como anuncio | Dejar esos datos en sus campos |
| Corrección en una sola plataforma | No hay secuencia de cambio | Modificar la ficha y propagar a todos los destinos |

El error más caro suele ser cargar un valor provisional en un campo que luego no se puede cambiar. Ocurre por prisa: el formulario no deja avanzar sin subtítulo y se escribe cualquiera «para completar». La defensa es sencilla: ningún formulario se abre para publicar hasta que la ficha no tenga todos los campos fijos en estado aprobado.

El segundo es el silencio sobre las pérdidas. Si un dato no cabe en un destino y nadie lo anota, meses después alguien «arreglará» la supuesta omisión escribiendo el dato donde no corresponde. Una línea en la tabla de equivalencias lo evita.

## Autoevaluación

**1. ¿Por qué la ficha maestra no debe ser una copia del formulario de una plataforma?**

<details><summary>Respuesta</summary>

Porque el formulario impone límites propios. Si solo guardas la versión adaptada, pierdes la completa y heredas esos límites en los demás canales.

</details>

**2. ¿Qué cuatro datos acompañan cada campo de la ficha?**

<details><summary>Respuesta</summary>

Valor, origen, fecha de aprobación y persona que aprobó. Conviene añadir el estado cuando algo está pendiente.

</details>

**3. ¿Qué debe recoger la columna de pérdida?**

<details><summary>Respuesta</summary>

Qué dato o matiz no llega a ese destino, o llega deformado, y qué efecto puede tener. Permite decidir si compensarlo en otro campo legítimo.

</details>

**4. Una plataforma admite tres categorías. ¿Deben usarse siempre las tres?**

<details><summary>Respuesta</summary>

No. Son un máximo, no una obligación. Una categoría que no describe el libro atrae a quien busca otra cosa y puede incumplir las condiciones.

</details>

**5. ¿Por qué conviene revisar los territorios marcados por defecto?**

<details><summary>Respuesta</summary>

Porque declaran dónde tienes derecho a vender. Si un contrato cedió un territorio, aceptar el valor por defecto lo contradice. El alcance depende del contrato y de la ley aplicable.

</details>

**6. ¿Qué diferencia una regla anotada de un rumor?**

<details><summary>Respuesta</summary>

La regla anotada indica plataforma, fuente oficial y fecha de consulta, y otra persona puede comprobarla. El rumor es una generalización sin origen.

</details>

**7. ¿Qué haces si descubres tras publicar que la primera línea de la descripción se corta mal en el teléfono?**

<details><summary>Respuesta</summary>

Corriges la versión adaptada en la ficha maestra, vuelves a cargarla, compruebas la página y registras fecha y motivo del cambio.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Plataforma de autopublicación | self-publishing platform | Servicio que permite publicar y distribuir un libro cargando directamente sus archivos y datos. |
| Ficha maestra | master record | Documento propio con el valor aprobado de cada dato del libro. |
| Mapeo | mapping | Correspondencia entre los campos de una fuente y los de un destino. |
| Subtítulo | subtitle | Título secundario que precisa el contenido o el alcance. |
| Palabra clave | keyword | Término que ayuda a relacionar el libro con una búsqueda. |
| Territorio de venta | sales territory | País o región donde se declara que el libro puede venderse. |
| Campo fijo | locked field | Dato que no se edita libremente después de publicar. |

## Evidencia y criterio de aceptación

El artefacto está formado por `ficha-maestra.md` y `equivalencias.md`: una ficha maestra y una tabla de equivalencias campo a campo para dos plataformas.

Lista de verificación:

- Cada campo tiene valor, origen, fecha y estado.
- La tabla cubre los seis grupos de datos y declara las pérdidas.
- Cada regla de plataforma lleva fuente y fecha de consulta, o dice «no localizado».
- No hay contradicciones entre los dos destinos.
- La descripción no contiene precios, contactos, reseñas ni afirmaciones sin respaldo.
- Los nombres conservan la forma preferida en ambos destinos.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Ficha maestra | Copia de un formulario | Valores con origen y fecha | Además distingue lo pendiente y su responsable |
| Equivalencias | Solo coincidencias obvias | Todos los campos y sus adaptaciones | Pérdidas explicadas y decisión sobre cada una |
| Verificación | No se comprueban reglas | Reglas fechadas | Prueba de la página como comprador y registro de cambios |

## Límites

Esta clase no enseña a manejar el panel de ninguna plataforma concreta, ni compara regalías, condiciones de pago o programas de promoción. No cubre impuestos ni la relación contractual con la plataforma, que dependen de la ley aplicable y de los términos que aceptes; nada de lo dicho es asesoría legal o fiscal.

Las reglas citadas de KDP son un ejemplo fechado. Pueden haber cambiado cuando leas esto, y otras plataformas tienen las suyas. Las listas de categorías y la forma de mostrar descripciones varían por mercado y dispositivo.

Si usas una herramienta de inteligencia artificial para generar descripciones o palabras clave, comprueba cada afirmación contra el libro y declara el uso. Algunas plataformas piden además declarar el contenido generado con IA; lee las condiciones vigentes y responde con verdad.

En accesibilidad, procura que la descripción se entienda sin formato ni imágenes y evita los símbolos decorativos, que un lector de pantalla pronuncia uno a uno. En derechos, no incluyas textos de reseñas ajenas sin permiso ni nombres de otros autores para atraer búsquedas. En privacidad, mantén fuera de la ficha los datos fiscales, bancarios y de contacto personal.

### ¿Puedo cambiar de plataforma más adelante?

Depende de las condiciones que hayas aceptado, por ejemplo una exclusividad temporal o el uso de un identificador entregado por la plataforma. Con ficha maestra, volver a cargar los datos es rápido; lo que no se traslada solo son las reseñas y los enlaces.

### ¿Qué hago si una plataforma rechaza un dato que es correcto?

Ocurre, por ejemplo, con un título que de verdad contiene una palabra que la revisión automática considera promocional. No lo disfraces con signos ni lo cambies solo en ese canal. Reúne la prueba (cubierta y portada interior), consulta la regla vigente y escribe al soporte explicando que el término forma parte del título real. Guarda la respuesta con su fecha junto a la ficha. Si la plataforma mantiene el rechazo, tendrás que decidir entre modificar el título de toda la edición o renunciar a ese destino, y esa es una decisión editorial, no un arreglo de formulario.

### ¿Cuándo debo revisar de nuevo la ficha?

Cuando cambie algo del libro (una edición, un formato, un precio), cuando cambien los derechos y cuando la plataforma anuncie nuevas condiciones. Fuera de eso, una revisión periódica que tú fijes, comparando las páginas publicadas con la ficha, detecta alteraciones que no habías pedido, como una categoría reasignada por la tienda. Si ocurre, anótala y decide si reclamar.

## Fuentes

- Kindle Direct Publishing, ayuda «Metadata Guidelines for Books» (https://kdp.amazon.com/en_US/help/topic/G201097560). Qué respalda: reglas de título, subtítulo, descripción, categorías y colaboradores en ese servicio (oficial, consultada el 2026-12-26).
- Kindle Direct Publishing, ayuda sobre palabras clave (https://kdp.amazon.com/en_US/help/topic/G201298500). Qué respalda: el máximo de siete entradas y los usos que se excluyen en ese servicio (oficial, consultada el 2026-12-26).
- Agencia Internacional del ISBN, manual del usuario del ISBN. Qué respalda: que cada edición y formato lleva su propio identificador (sugerida, no consultada en esta versión).
- EDItEUR, especificación ONIX para libros. Qué respalda: el modelo de datos de producto que sirve para ordenar la ficha maestra (sugerida, no consultada en esta versión).
- Ayuda oficial de la segunda plataforma que elijas para el taller. Qué respalda: sus propios límites de campo, que debes anotar con fecha (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Esta clase recoge Palabras clave y categorías en tiendas y Sinopsis, texto de ventas y SEO y los somete a las casillas de un formulario real. Se apoya también en ISBN: estructura, asignación y errores para decidir qué identificador va en cada formato, y adelanta Datos de autoridad y control de nombres, donde la forma preferida de un nombre se trata a fondo.

El siguiente paso es Metadatos para librerías y distribuidores. Allí el destinatario ya no es un formulario que tú rellenas, sino una empresa que recibe tus datos para comprar, almacenar y enviar ejemplares físicos: aparecen las medidas, el peso, el descuento y la disponibilidad. Conserva tu ficha maestra, porque la ampliarás.

---

<div align="center">

**[← Clase 27.11](../../27/11/README.md) · [📘 Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 27.13 →](../../27/13/README.md)**

[⏮ Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [Bloque 28 ⏭](../../../partes/28-publicacion-cientifica-y-editorial-academica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
