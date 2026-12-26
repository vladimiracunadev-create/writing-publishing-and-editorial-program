<div align="center">

# 📗 Clase 30.07 — Control de autoridades

**Bloque 30 · Bibliotecología, catalogación y preservación · clase 7 de 24**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 30.06](../../30/06/README.md) · [📘 Bloque 30](../../../partes/30-bibliotecologia-catalogacion-y-preservacion.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 30.08 →](../../30/08/README.md)**

[⏮ Bloque 29](../../../partes/29-revistas-y-publicaciones-seriadas.md) · [Bloque 31 ⏭](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md)

</div>

---

**Roles que más usan esta parte:** [Indexador/a y documentalista](../../../roles/indexador-documentalista.md) · [Bibliotecario/a y catalogador/a](../../../roles/bibliotecario-catalogador.md) · [Archivista y especialista en preservación digital](../../../roles/archivista-preservacion-digital.md) · [Mediador/a lector y bibliotecario/a escolar](../../../roles/mediador-lector-bibliotecario-escolar.md)

## Antes de empezar

En Registros MARC en la práctica escribiste nombres en los campos 100 y 700 casi sin detenerte. En Encabezamientos de materia y tesauros aplicaste la lógica de forma preferida y remisiones a los temas. Ahora la aplicarás a los nombres de personas, entidades y obras, donde el problema es más delicado porque detrás de cada nombre hay alguien, y porque un error puede atribuir a una persona las obras de otra.

Recuerda la clase Datos de autoridad y control de nombres, del bloque de metadatos, y la clase ISNI, GTIN y códigos de barras, donde viste identificadores que ayudan a distinguir nombres. Aquí trabajarás el registro completo, con sus fuentes.

Necesitas los tres registros de la clase anterior, acceso a un fichero de autoridades en línea, como el de una biblioteca nacional, y una hoja de cálculo.

El caso es ficticio. La biblioteca de una universidad tiene en su catálogo libros firmados «M. J. Ríos», «María José Ríos», «Ríos Cárcamo, María José», «Pepa Ríos» y una novela publicada bajo el seudónimo «Lucía Ventura». Gonzalo Muñoz, catalogador, sospecha que varias de estas formas son de la misma investigadora, pero también ha hallado a otra «María José Ríos», nacida décadas antes y autora de cuentos. Tu producto será `autoridades.md`: tres registros de autoridad con forma preferida, variantes y fuentes consultadas.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar qué es el control de autoridades y qué errores previene en la recuperación y la atribución.
2. Construir un registro de autoridad con forma autorizada, variantes, relaciones y fuentes.
3. Decidir una forma preferida aplicando una regla y justificando casos contradictorios.
4. Distinguir homónimos y vincular seudónimos, cambios de nombre e identidades múltiples.
5. Usar identificadores y ficheros externos como apoyo sin tomarlos como prueba automática.
6. Proteger la privacidad y la dignidad al registrar datos personales.

## Por qué importa

Si buscas a una autora y aparecen tres obras cuando en la biblioteca hay ocho, no lo sabrás. Si buscas a un autor y entre sus resultados hay un libro de un homónimo, quizá lo cites como suyo. Ambos errores ocurren sin ruido: la pantalla muestra una lista limpia y equivocada.

Las consecuencias van más allá de la búsqueda. Las estadísticas de producción de una universidad dependen de reunir bien las obras de cada investigador. Los derechos y los pagos pueden depender de identificar quién es quién. Y para una persona autora, que su obra aparezca atribuida a otra o partida en dos es una injusticia concreta.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Forma autorizada | Una forma única en los registros | Reúne las obras de la misma persona |
| Variantes | Remisiones desde otras formas | Quien busca con cualquier forma llega |
| Desambiguación | Fechas, calificadores, identificadores | Separa a quienes comparten nombre |
| Relaciones | Vínculos entre identidades y entidades | Explica seudónimos y cambios |
| Fuentes | Prueba de cada dato | Permite revisar y corregir |
| Privacidad | Solo los datos necesarios | Evita exponer a la persona |

## La idea, paso a paso

### Qué es un registro de autoridad

Un **registro de autoridad** es la ficha que establece cómo se nombrará en el catálogo una persona, una familia, una entidad, un lugar, una obra o un tema, y que reúne sus otras formas y relaciones. No describe un libro: describe a quién o qué se refiere el nombre.

El **punto de acceso autorizado** es la forma elegida que se copia en los registros bibliográficos. Los **puntos de acceso variantes** son las demás formas, que remiten a la autorizada. El registro reúne además las **fuentes** que justifican las decisiones y, a veces, identificadores externos.

El mecanismo es sencillo y poderoso: en lugar de que el nombre viva suelto en cientos de registros, cada registro apunta a una identidad controlada. Cambiar la forma autorizada una vez puede actualizar las demás en sistemas que enlazan bien.

![Cuatro capas anidadas: identidad, forma autorizada, variantes y relaciones, y fuentes que justifican todo lo anterior](../../../assets/diagramas/clases/30-07-1.svg)

Las capas muestran que la forma que ves en el catálogo es solo la superficie. Debajo hay una decisión de identidad y debajo de todo, pruebas. Sostiene la regla de que no hay forma autorizada legítima sin fuente. Deja de valer en sistemas que solo guardan cadenas de texto sin enlace entre registros: allí la coherencia depende de la disciplina de quien escribe, y los cambios deben hacerse uno a uno.

### Los dos errores opuestos

El control de autoridades se entiende bien por los dos fallos que evita, que son de signo contrario.

La **dispersión** ocurre cuando una misma persona figura con varias formas sin enlace: sus obras quedan repartidas. La **fusión** ocurre cuando dos personas distintas comparten un registro: sus obras se mezclan. La dispersión se descubre al buscar y echar algo en falta, si se sabe que existe. La fusión es peor de detectar y más dañina, porque atribuye.

![Cuatro cuadrantes que cruzan nombre igual o diferente con persona igual o distinta para mostrar los errores posibles](../../../assets/diagramas/clases/30-07-3.svg)

La matriz cruza las dos cosas que se confunden: el nombre y la persona. Sostiene que el nombre no basta para decidir identidad, ni cuando coincide ni cuando difiere. Deja de valer si se cree que siempre podremos saber en qué cuadrante estamos: a veces las pruebas no alcanzan, y la respuesta correcta es dejar registros separados y anotar la duda.

### Cómo se elige la forma autorizada

La forma no se elige porque suene bien. Se aplica la regla adoptada por la biblioteca, que normalmente atiende a factores como estos: la forma con la que la persona es más conocida en sus publicaciones; la lengua y las convenciones de la comunidad; el orden de apellidos según la tradición; y la forma que usa el fichero de referencia al que la biblioteca se adhiere.

El orden de los apellidos merece atención en el ámbito hispano. Muchas personas usan dos apellidos y en la tradición de varios países se ordena por el primero, con el segundo a continuación: «Ríos Cárcamo, María José». Otras publican solo con uno, o con los dos unidos por guion para que no se separen en sistemas extranjeros. Y hay tradiciones donde el orden es distinto. Por eso no hay que dar por supuesta la regla de una cultura sobre otra.

**Ejemplo.** Gonzalo comprueba cómo firma Ríos en sus obras recientes y cómo la registra la biblioteca nacional. Si la nacional usa «Ríos Cárcamo, María José», adoptará esa forma y remitirá desde las demás.

**Contraejemplo.** Alguien decide que la forma más corta queda mejor y elige «Ríos, M. J.». Rompe la coherencia con fichero externos y aumenta las colisiones con otras personas.

### Variantes y remisiones

Las variantes incluyen iniciales, formas completas, grafías en otras lenguas, transliteraciones, sobrenombres y formas anteriores a un cambio. Una remisión dice: quien busque por esta forma, lo encontrará bajo la autorizada. No crea un registro bibliográfico nuevo; dirige.

Las variantes no se inventan. Se registran las que aparecen en obras, fuentes o consultas reales. Añadir todas las permutaciones posibles llena el fichero de ruido.

### Homónimos y desambiguación

Cuando dos personas comparten nombre, se necesita algo que las distinga. Las reglas permiten añadir fechas de nacimiento y muerte, una forma más completa del nombre, una ocupación o un identificador. La elección depende de la regla y de los datos disponibles.

Atención a la privacidad: la fecha de nacimiento de una persona viva puede ser un dato sensible. Si otro elemento distingue bien, como un título profesional o un identificador, es preferible. La necesidad de desambiguar no autoriza a recopilar cuanto se encuentre.

### Seudónimos, identidades múltiples y cambios de nombre

Un **seudónimo** puede usarse como identidad separada: la persona publica ensayos con su nombre y novelas con otro, y a veces quiere que sean dos identidades. Las reglas actuales permiten tratarlas como identidades distintas y relacionarlas, o unirlas en un registro, según el caso y la política. La relación entre ambas solo se registra si es pública: revelar un seudónimo que la persona mantiene reservado puede causarle daño.

Un **cambio de nombre** por matrimonio, decisión personal o transición de género obliga a actualizar la forma autorizada. Las variantes antiguas pueden conservarse para recuperación, pero en el caso de personas trans un nombre anterior es especialmente delicado: conviene respetar la voluntad de la persona, seguir las políticas vigentes de la institución y no mostrarlo sin necesidad.

Las **entidades** cambian de nombre, se fusionan y se dividen. Aquí se relacionan los nombres sucesivos, «antes se llamaba» y «pasó a llamarse», y cada publicación se vincula con el nombre vigente en su momento.

### Obras y títulos

El control de autoridades no se limita a personas. Una obra con muchas ediciones y títulos, como una clásica traducida, puede tener un registro que fije el título preferido y relacione sus variantes. Así todas las traducciones se agrupan aunque cada portada diga algo distinto.

### Ficheros externos e identificadores

Ninguna biblioteca trabaja sola. Las bibliotecas nacionales mantienen ficheros de autoridad, y existen proyectos que los relacionan, como **VIAF**, el fichero virtual internacional de autoridades. Los identificadores como **ISNI**, para identidades públicas de personas y organizaciones, u **ORCID**, para investigadores que se registran voluntariamente, ayudan a distinguir.

Usarlos es útil y requiere criterio. Un enlace automático puede haber unido a dos homónimos en el fichero externo. Un perfil ORCID lo mantiene la propia persona: es buena fuente de su producción y no necesariamente completa. Ningún identificador sustituye la comprobación de que la obra es de quien dice ser.

![Secuencia de cinco pasos: buscar en el fichero propio, buscar en ficheros externos, comparar identidades, decidir la forma y documentar](../../../assets/diagramas/clases/30-07-2.svg)

El flujo muestra que se busca antes de crear. Sostiene que la mayoría de duplicados nace de saltarse el primer paso, buscar con una sola forma. Deja de valer en cargas masivas, donde las búsquedas se hacen con reglas automáticas y la revisión se concentra en los casos ambiguos.

### El registro en MARC

El formato MARC 21 de autoridades usa una estructura parecida a la bibliográfica. El punto de acceso autorizado de una persona va en el 100, las variantes de «véase» en el 400, las relaciones de «véase además» en el 500, y las fuentes consultadas en el 670. Otros campos registran fechas, lugares u ocupaciones, y el 024 puede guardar identificadores.

Un registro inventado y abreviado:

- 100 1# $a Ríos Cárcamo, María José
- 400 1# $a Ríos, M. J.
- 400 0# $a Pepa Ríos
- 670 ## $a Portada de su tesis, consultada en la biblioteca.
- 670 ## $a Fichero de la biblioteca nacional, consultado (fecha).

No es un registro real; muestra cómo la fuente acompaña la decisión.

### Fuentes y certeza

Para cada dato anota de dónde viene. Las mejores pruebas son las que la propia persona da en sus obras, sus comunicaciones oficiales o sus perfiles públicos gestionados por ella, y los ficheros de instituciones con criterios. Las peores son las páginas sin autoría y las inferencias por coincidencia de tema.

El grado de certeza se declara. Si crees que «M. J. Ríos» de un artículo es la investigadora porque trabajan el mismo tema, eso es indicio, no prueba. Busca una coautoría confirmada, una filiación, un listado propio. Si no aparece, no unas.

### Mantener la autoridad

Las autoridades envejecen: las personas publican nuevas obras, cambian de nombre, fallecen. Una política señala cuándo revisarlas, quién puede cambiarlas y cómo se registra el cambio. Un cambio de forma autorizada exige actualizar los registros vinculados o confiar en que el sistema lo haga, y comprobarlo.

### Cómo se reparte el trabajo en una red

Cuando varias bibliotecas comparten catálogo, el control de autoridades es también una cuestión de coordinación. Lo habitual es que una unidad central mantenga el fichero y que las demás propongan altas y cambios con sus pruebas. Así se evita que cada sede fije una forma distinta para la misma persona y que un cambio se haga en un sitio y no en los demás.

El sistema necesita normas claras sobre quién puede crear, quién modifica y quién fusiona. La fusión es la operación más arriesgada porque es difícil de deshacer: conviene que requiera dos personas, una que la proponga con pruebas y otra que la revise. Y todo cambio debe dejar rastro, con la fecha y el motivo, para poder volver atrás.

### Qué hacer con nombres que no son de persona

Las entidades plantean problemas parecidos con rasgos propios. Una asociación puede tener nombre legal, nombre popular y siglas. Un ministerio cambia de denominación con cada reforma. Un congreso tiene año, sede y número de edición. La forma autorizada debe permitir distinguir reuniones sucesivas y organismos que se parecen.

Las siglas son una trampa frecuente. «APV» puede ser tres organizaciones distintas. La biblioteca registra la sigla como variante y usa la forma desarrollada como punto de acceso, salvo que la entidad sea conocida precisamente por la sigla y la regla lo admita.

### La diferencia entre controlar y conocer

Un registro de autoridad puede parecer una pequeña biografía, y conviene resistir esa tentación. Su función es identificar para buscar y atribuir, no contar la vida de nadie. Las notas biográficas, cuando las hay, se limitan a lo que ayuda a distinguir: un campo de actividad, una afiliación pública, un periodo de producción.

Si encuentras información delicada, como datos de salud o de origen, o una historia familiar, no la añadas porque esté disponible. Pregúntate para qué la necesita quien busca un libro. Si la respuesta es «para nada», no pertenece al registro.

### Cómo se prueba una identidad: la escala de las pruebas

Al unir dos formas de nombre estás haciendo una afirmación sobre el mundo: «estas publicaciones son de la misma persona». Conviene tener una escala para saber cuánto puedes sostenerla. No es una escala oficial; es una herramienta de trabajo que puedes adaptar.

En el escalón más alto están las **declaraciones de la propia identidad**: la persona, o la entidad, dice en una publicación o en un medio que controla que usa ambos nombres. En el siguiente, las **confirmaciones institucionales** fundadas, como el listado de publicaciones que mantiene una universidad o el fichero de una biblioteca nacional que indica su fuente. Más abajo, las **coincidencias múltiples e independientes**: misma filiación, misma coautoría, mismas referencias cruzadas entre obras, sin contradicciones. Y al final, las **coincidencias aisladas**: el mismo tema, la misma ciudad, el mismo apellido poco común.

La regla práctica es unir solo con pruebas de los dos primeros escalones o con varias del tercero, y dejar las del último como pistas que no autorizan la unión. Cuando dudes, escribe el nivel en la nota: quien revise sabrá por qué hiciste lo que hiciste y dónde volver a mirar.

**Ejemplo.** Gonzalo ve que «M. J. Ríos» firma un artículo sobre humedales. La investigadora también trabaja humedales: coincidencia aislada. Encuentra luego que el artículo tiene como coautor a alguien que figura con ella en dos obras previas y que la filiación declarada es la misma: dos coincidencias independientes. Lo une y anota las tres pruebas.

**Contraejemplo.** Alguien une dos autoras porque ambas son de la misma ciudad y el apellido es poco frecuente. Nada prueba que sea la misma; pueden ser parientes o no tener relación.

### Autoridad y lenguaje de la persona usuaria

Las variantes no solo sirven a la exactitud; sirven a quien no sabe cómo catalogaste. Una persona puede recordar el nombre de una autora tal como lo oyó en la radio, sin tildes, con un solo apellido o con la grafía de su lengua. Si la biblioteca mantiene esas remisiones, la persona llega. Si no, concluye que no hay libros.

Para saber qué remisiones faltan, mira las búsquedas sin resultados de tu catálogo, si el sistema las registra sin identificar a nadie, y las preguntas del mostrador. Cada una es una pista. No añadas remisiones por precaución ante cualquier posibilidad imaginable; añade las que la experiencia o las fuentes justifiquen.

Las transliteraciones son un caso particular. Un nombre escrito originalmente en otro alfabeto puede aparecer en el catálogo con varias grafías latinas según la norma usada. Se fija una, según la regla, y las demás se registran como variantes. Conviene no improvisar la transliteración: hay tablas y usos establecidos.

### Cuando el sistema no enlaza

No todos los programas pequeños mantienen registros de autoridad separados y enlazados. A veces solo hay un campo de autor con texto libre y una función de autocompletar. No es lo mismo, pero puede controlarse con disciplina: una hoja compartida con la forma preferida y las variantes, la costumbre de copiarla exactamente y una revisión periódica que ordene alfabéticamente los nombres y busque casi duplicados.

Ordenar alfabéticamente es una técnica sorprendentemente eficaz. Las formas que se parecen quedan juntas y saltan a la vista los errores de tecleo, los espacios sobrantes y las tildes olvidadas. Haz el ejercicio con una exportación del catálogo y verás en minutos más fallos de los que encontrarías buscando uno a uno.

Si algún día migras a un sistema con autoridades, esa hoja será la base de la carga y te ahorrará meses.

### Autoridades de obras y series

Vale la pena detenerse en las obras, porque se olvidan. Un clásico puede publicarse con su título original, con un título traducido distinto en cada país y con títulos comerciales de colecciones. Sin un punto de acceso común, quien busque «todas las ediciones de esta obra» solo hallará las que comparten palabras.

El registro de obra fija un título preferido, anota los variantes y relaciona las expresiones. Para una biblioteca pequeña no hace falta hacerlo con todo; basta con las obras que tienen varias ediciones en la colección y que la gente pide. La misma lógica vale para las series: una serie con dos grafías de su nombre se parte en dos, y la autoridad de serie la reúne.

### Coste y prioridad

El control de autoridades cuesta tiempo, y conviene decirlo abiertamente al planificar, porque lo que no se presupuesta se hace a ratos y acaba sin terminar. No todo merece el mismo esfuerzo. Una prioridad razonable empieza por los nombres más frecuentes de la colección, los que dan lugar a homónimos, los autores locales que solo tu biblioteca va a controlar bien y los nombres que aparecen en las búsquedas fallidas. Los demás se pueden resolver copiando de un fichero de referencia, con revisión.

Lo local es la aportación más valiosa que puede hacer una biblioteca pequeña. Las autoridades de la cuentista del barrio, de la asociación de vecinos y de la imprenta que cerró no las va a crear nadie más. Si las haces bien, con fuentes, sirven a otras bibliotecas y a quien investigue dentro de treinta años.

## Ejemplo guiado

### Caso 1: las cinco formas de Gonzalo

Todo es ficticio.

**Paso 1, inventario.** Gonzalo reúne las formas: «M. J. Ríos», «María José Ríos», «Ríos Cárcamo, María José», «Pepa Ríos» y «Lucía Ventura», con los libros en que aparecen.

**Paso 2, pruebas.** En dos obras la solapa indica nacimiento, universidad y líneas de investigación. «M. J. Ríos» coincide en filiación y tema en un artículo cuyo índice de la revista lista la misma institución. «Pepa Ríos» firma un libro de divulgación cuya solapa menciona a la misma investigadora. «Lucía Ventura» no tiene solapa; la editorial informa en su web de que es un seudónimo, sin revelar el nombre.

**Paso 3, la otra María José.** Los cuentos de la mujer nacida décadas antes aparecen con editoriales distintas y ningún vínculo. No se unen. Para distinguirlas se usa la regla: calificador o fecha cuando sea necesario y esté fundado.

**Paso 4, decidir.** Forma autorizada de la investigadora: «Ríos Cárcamo, María José», que es la de la biblioteca nacional. Variantes: «Ríos, M. J.», «Ríos, María José» y «Pepa Ríos». El seudónimo se registra como identidad separada, sin relación visible con la investigadora, porque no hay declaración pública de que sean la misma persona.

**Paso 5, documentar.** Cada variante lleva su fuente. La relación que no se hace también se anota en las notas internas, no en las públicas.

**Antes:** cinco entradas sueltas y, peor, una posible mezcla con la cuentista. **Después:** dos personas distinguidas, una con su forma y sus variantes, y un seudónimo respetado.

### Caso 2: tres registros

Registro A, la investigadora (arriba). Registro B, la cuentista: «Ríos, María José, (cuentista)» con la forma que la regla prevea, variantes mínimas y fuentes en sus libros. Registro C, una entidad: una asociación que cambió de «Amigos del Puerto» a «Asociación Puerto Vivo». Forma autorizada vigente, relación «antes» con la anterior y fuentes en sus boletines.

La comprobación consiste en buscar por cada variante: ¿llega a la persona correcta?, ¿ninguna mezcla a la investigadora con la cuentista?

### Caso 3: una petición de cambio

Una autora ficticia pide que su nombre anterior deje de aparecer. La biblioteca responde con su política: actualiza la forma autorizada, traslada el anterior a una variante no visible al público si el sistema lo permite, registra la petición de forma reservada y avisa de lo que no puede cambiar, como los datos impresos en los ejemplares. La descripción transcribe lo que dice la portada; el acceso muestra el nombre que la persona usa.

### Caso 4: auditar un fichero pequeño

Gonzalo exporta los nombres de quinientos registros, inventados para el ejercicio, y los ordena alfabéticamente. Encuentra tres grupos: «Fuentes, Carla» y «Fuentes, Carla Andrea», «Soto, Luis» y «Soto, L.», y «Asoc. Puerto Vivo» junto a «Asociación Puerto Vivo».

No los une de golpe. Para el primero, compara obras: el mismo libro aparece en ambas formas, así que son la misma autora y queda la forma completa, según su regla. Para el segundo, los libros de «Soto, L.» son de cocina y los de «Soto, Luis», de derecho; sin más pruebas los deja separados y marca la duda. Para el tercero, se trata de una abreviatura de la misma entidad: unifica y deja la abreviatura como variante.

El informe de una página dice cuántos grupos revisó, cuántos unió, cuántos dejó separados y qué regla falta: prohibir las abreviaturas al teclear. La revisión deja un efecto inmediato en la búsqueda y una norma que evitará la mayoría de los futuros duplicados.

## Práctica

### Taller: tres autoridades con prueba

**Materiales.** Nombres reales de autores públicos con obras publicadas, o ficticios señalados; un fichero de autoridades en línea; hoja de cálculo. Tiempo: 90 minutos.

1. **Elige tres casos (10 min).** Uno sencillo, uno con variantes y uno con un homónimo o una entidad que cambió de nombre.
2. **Busca (25 min).** Todas las formas en tu catálogo y en un fichero externo. Anota cada resultado.
3. **Pruebas (20 min).** Para cada vínculo, la prueba y su calidad: propia, institucional, indiciaria.
4. **Registros (25 min).** Redacta forma autorizada, variantes, relaciones, fuentes con fecha y notas.
5. **Prueba de búsqueda (10 min).** Simula búsquedas por cada variante.

**Entregables.** `autoridades.md` con los tres registros y `dudas.md` con los vínculos que no hiciste y por qué.

**Privacidad.** No registres direcciones, teléfonos, datos familiares ni información que no sirva para identificar en el catálogo. No publiques lo que hallaste sobre personas privadas.

## Ejercicios

### 1. ¿Dispersión o fusión?

Clasifica: dos registros para una misma poeta; un registro que mezcla a padre e hijo del mismo nombre; una entidad con sus dos nombres sin relación.

**Criterio:** nombra el efecto en la búsqueda. **Pista:** la segunda es fusión y afecta a la atribución.

### 2. Elige la forma

Con tres formas en fuentes distintas y una regla dada, decide la autorizada y justifica.

**Criterio:** aplica la regla y cita las fuentes. **Solución comentada:** si la regla prioriza el fichero de referencia, se usa esa forma aunque la portada reciente muestre iniciales.

### 3. Homónimos

Dos autores con igual nombre publicaron en los mismos años. Diseña la forma de distinguirlos sin usar datos sensibles innecesarios.

**Criterio:** la distinción es comprobable. **Pista:** ocupación, área o identificador antes que fecha de nacimiento.

### 4. Seudónimo

Un escritor publica bajo seudónimo no declarado y tú descubres el nombre real por casualidad. Di qué harías.

**Criterio:** no vincular públicamente ni divulgar; respetar la política y la voluntad conocida.

### 5. Buscar antes de crear

Describe las búsquedas que harías antes de crear un registro para «J. de la Fuente».

**Criterio:** incluye variantes de orden, con y sin partícula, iniciales y nombre completo. **Pista:** las partículas se ordenan de forma distinta según reglas.

### 6. Revisar un identificador

Un fichero externo une a dos personas. Explica cómo lo detectarías y qué harías.

**Criterio:** contrasta obras y fechas y no hereda la fusión; anota y, si procede, informa al fichero.

### La relación con la editorial y con quien escribe

El control de autoridades empieza antes de que el libro llegue a la biblioteca. Cuando una editorial escribe el nombre de un autor de tres maneras distintas en la cubierta, en los créditos y en los metadatos, está sembrando la dispersión. Cuando mantiene una forma estable en todos sus libros y acompaña, si la persona quiere, un identificador público, ahorra trabajo a todos los eslabones siguientes.

Quien escribe puede ayudar con decisiones pequeñas: firmar siempre igual o declarar la relación entre sus formas, registrar un identificador si le resulta útil, revisar cómo aparece en los catálogos de la biblioteca nacional y pedir una corrección fundamentada cuando algo esté mal. No tiene que controlar el catálogo, pero sí puede aportar la mejor prueba disponible sobre su propia identidad.

La petición de corrección funciona mejor cuando es concreta: qué registro, qué dice, qué debería decir y qué fuente lo demuestra. «Aparezco mal» no permite actuar; «el registro de este libro atribuye la obra a otra persona con mi mismo nombre, nacida en otra fecha, y adjunto la solapa que lo confirma» sí.

### Preguntas frecuentes del mostrador de catalogación

Hay dudas que aparecen una y otra vez, y merece la pena tenerlas pensadas antes de que lleguen.

¿Qué hago si la persona firma de forma distinta en cada libro? Elige la forma según la regla, que suele atender a la más frecuente o reciente, y registra todas las demás como variantes halladas. No intentes corregir las portadas: la descripción las transcribe tal como son.

¿Y si dos fuentes fiables se contradicen? Anota ambas, indica cuál seguiste y por qué. Si la contradicción afecta a la identidad, no unas; si solo afecta a un dato accesorio, como una fecha, no la incluyas en la forma autorizada.

¿Y si la persona usa un nombre artístico que no es un seudónimo reservado? Si es público y es como se la conoce, puede ser la forma autorizada, con el nombre civil como variante solo si ella lo ha hecho público y ayuda a buscarla. Un nombre civil que nadie usa no mejora la búsqueda y sí puede exponer a la persona.

¿Y si el nombre tiene partículas, como «de», «del» o «la»? La posición de la partícula en el orden alfabético depende de la lengua y de la regla. Elige una, aplícala a todos y registra la otra posibilidad como variante, porque quien busca no sabe cuál usaste.

¿Y si no encuentro nada sobre alguien? Registra la forma tal como aparece en la publicación, sin añadir datos, y anota que no se halló más información. Es un registro pobre y honesto, que podrá completarse.

### Qué se gana, visto desde una búsqueda

Imagina la misma consulta antes y después. Antes, escribir «Pepa Ríos» mostraba un solo libro y la persona concluía que la autora había escrito poco. Después, la remisión la lleva a la forma autorizada y ve las obras reunidas, con la divulgación junto a los estudios. No cambió ningún libro ni se compró nada: cambió la conexión entre datos que ya existían. Esa es la razón por la que este trabajo invisible merece presupuesto, y también por la que conviene mostrar ejemplos así cuando haya que defenderlo ante quien no cataloga. Guarda dos o tres capturas inventadas o anonimizadas de ese antes y después, porque explican el trabajo mejor que cualquier definición y ayudan a quien se incorpora a entender para qué sirven las reglas que va a aplicar.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Varias formas para una persona | No se busca antes de crear | Buscar todas las formas y remitir |
| Obras de dos personas mezcladas | Se une por coincidencia de nombre | Exigir pruebas y calificar |
| Forma elegida por comodidad | Falta regla | Aplicar la regla y documentar |
| Variantes inventadas | Se busca cubrir todo | Registrar solo las halladas |
| Sin fuentes | Se confía en la memoria | Anotar fuente y fecha |
| Datos personales excesivos | Se acumula lo que se encuentra | Solo lo necesario para identificar |
| Revelar un seudónimo | Se cree que es información útil | Respetar reserva y política |
| Copiar un enlace externo sin revisar | Se confía en el identificador | Contrastar obras |

El error más grave es la fusión, porque atribuye y su corrección exige revisar cada obra. El más común es la dispersión, que se corrige con paciencia y con la costumbre de buscar antes de crear. Entre ambos riesgos, ante la duda, separa y anota: unir más tarde es más fácil que desmezclar.

## Autoevaluación

**1. ¿Qué diferencia hay entre una forma autorizada y una variante?**

<details><summary>Respuesta</summary>

La autorizada es la que se usa en los registros; la variante es otra forma que remite a ella para que quien la use pueda llegar.

</details>

**2. ¿Por qué la fusión es peor de detectar que la dispersión?**

<details><summary>Respuesta</summary>

Porque los resultados parecen completos y coherentes, y solo un análisis de las obras revela que son de personas distintas.

</details>

**3. ¿Qué prueba aceptarías para unir «M. J. Ríos» con una investigadora?**

<details><summary>Respuesta</summary>

Una declaración propia, un listado institucional de su producción o una coincidencia confirmada de filiación y coautoría; el tema por sí solo no basta.

</details>

**4. ¿Cómo se trata un seudónimo no declarado?**

<details><summary>Respuesta</summary>

Como una identidad que no se vincula públicamente con el nombre civil; se respeta la reserva.

</details>

**5. ¿Para qué sirve el campo de fuentes?**

<details><summary>Respuesta</summary>

Para justificar las decisiones y permitir que otra persona las compruebe o corrija.

</details>

**6. ¿Qué aporta un identificador como ISNI u ORCID y qué no?**

<details><summary>Respuesta</summary>

Ayuda a distinguir y enlazar identidades; no garantiza por sí solo que cada obra atribuida sea correcta.

</details>

**7. ¿Qué haces ante un cambio de nombre?**

<details><summary>Respuesta</summary>

Actualizar la forma autorizada según la política, mantener las variantes necesarias con respeto, especialmente en casos sensibles, y comprobar los registros vinculados.

</details>

**8. ¿Por qué no usar la fecha de nacimiento siempre?**

<details><summary>Respuesta</summary>

Porque puede ser un dato personal innecesario de una persona viva; se usa solo si distingue y la regla lo permite.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Control de autoridades | authority control | Mantenimiento de formas únicas y relacionadas de nombres y temas. |
| Registro de autoridad | authority record | Ficha que fija una forma, sus variantes y fuentes. |
| Punto de acceso autorizado | authorized access point | Forma que se usa en los registros. |
| Variante | variant access point | Otra forma que remite a la autorizada. |
| Homónimo | namesake | Persona distinta con el mismo nombre. |
| Desambiguación | disambiguation | Distinción entre identidades que comparten forma. |
| Seudónimo | pseudonym | Nombre adoptado para publicar distinto del civil. |
| VIAF | VIAF | Fichero virtual internacional que relaciona autoridades. |
| ISNI | ISNI | Identificador internacional de nombres de identidades públicas. |
| ORCID | ORCID | Identificador voluntario de investigadores. |

## Evidencia y criterio de aceptación

El artefacto es `autoridades.md`: tres registros de autoridad con forma preferida, variantes y fuentes consultadas.

Lista de verificación:

- Cada registro indica a quién o qué se refiere.
- Forma autorizada y regla usada.
- Variantes halladas en fuentes.
- Fuentes con fecha y calidad de la prueba.
- Al menos un caso de desambiguación o de cambio de nombre.
- Dudas y vínculos no realizados, anotados.
- Sin datos personales innecesarios.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Formas sin fuente o identidades unidas por parecido. |
| Suficiente | Tres registros fundados y coherentes. |
| Sólido | Además prueba búsquedas, gestiona un caso sensible con respeto y explica límites de la evidencia. |

## Límites

Las reglas sobre formas de nombre y sobre identidades múltiples varían entre instituciones y lenguas. El tratamiento de datos personales depende de la ley de protección de datos aplicable; no es asesoría legal. No se explica aquí el formato completo de autoridades.

### ¿Puede la IA resolver quién es quién?

Puede proponer coincidencias, pero confunde homónimos y a veces inventa biografías. Toda propuesta se verifica en fuentes. Declara el uso, no cargues datos personales sensibles en servicios externos y no publiques vínculos no comprobados.

Sobre accesibilidad e inclusión: remite desde las grafías y los órdenes de apellidos que la gente usa, incluidas lenguas y alfabetos de la comunidad. Sobre derechos, los ficheros externos pueden tener condiciones de uso.

## Fuentes

- IFLA, *Library Reference Model* (2017, edición revisada de 2024). Qué respalda: la consideración de personas, entidades colectivas, nombres y sus relaciones. (sugerida, no consultada en esta versión; existencia vista solo en resultados de búsqueda)
- Library of Congress, *MARC 21 Format for Authority Data*. Qué respalda: campos 100, 400, 500 y 670. (sugerida, no consultada en esta versión)
- OCLC, *Virtual International Authority File (VIAF)*. Qué respalda: la relación entre ficheros de autoridad. (sugerida, no consultada en esta versión)
- ISO 27729, *International Standard Name Identifier (ISNI)*. Qué respalda: la existencia del identificador de nombres. (sugerida, no consultada en esta versión)
- ORCID, documentación oficial. Qué respalda: el registro voluntario de investigadores. (sugerida, no consultada en esta versión)

## Conexiones y siguiente paso

El control de nombres se conecta con Datos de autoridad y control de nombres y con ISSN, DOI, ORCID y otros identificadores, del bloque de metadatos, y con Encabezamientos de materia y tesauros, que comparte la lógica. Proyecto: catalogar una colección pequeña exigirá autoridades para los nombres repetidos, y Simulador: auditoría de un catálogo te pedirá encontrar nombres sin control.

La siguiente clase, Catálogos en línea (OPAC) y descubrimiento, muestra qué ocurre cuando todos estos datos llegan a la pantalla de una persona que solo recuerda un título a medias.

---

<div align="center">

**[← Clase 30.06](../../30/06/README.md) · [📘 Bloque 30](../../../partes/30-bibliotecologia-catalogacion-y-preservacion.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 30.08 →](../../30/08/README.md)**

[⏮ Bloque 29](../../../partes/29-revistas-y-publicaciones-seriadas.md) · [Bloque 31 ⏭](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
