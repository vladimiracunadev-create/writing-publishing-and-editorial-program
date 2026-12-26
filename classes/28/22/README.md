<div align="center">

# 📗 Clase 28.22 — Repositorios institucionales

**Bloque 28 · Publicación científica y editorial académica · clase 22 de 30**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 28.21](../../28/21/README.md) · [📘 Bloque 28](../../../partes/28-publicacion-cientifica-y-editorial-academica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 28.23 →](../../28/23/README.md)**

[⏮ Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [Bloque 29 ⏭](../../../partes/29-revistas-y-publicaciones-seriadas.md)

</div>

---

**Roles que más usan esta parte:** [Divulgador/a científico](../../../roles/divulgador-cientifico.md) · [Editor/a académico y científico](../../../roles/editor-academico-cientifico.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md)

## Antes de empezar

En la clase anterior leíste acuerdos de publicación y aprendiste que el permiso de depositar una versión suele tener condiciones propias. En Acceso abierto: vías, licencias y políticas viste la vía verde, que consiste justamente en depositar. Y en la parte sobre metadatos e identificadores conociste los identificadores persistentes y por qué una descripción cuidada hace que un documento se encuentre. Ahora todo eso se concreta en un lugar: el repositorio institucional.

El caso conductor es el siguiente. Antonia Contreras, personaje inventado, coordina la biblioteca de una universidad regional ficticia, la Universidad de Río Claro. Su repositorio tiene pocos trabajos depositados, muchos con descripciones incompletas y algunos con archivos que nadie puede abrir. El rectorado quiere saber qué investiga la universidad y los profesores dicen que depositar es «un trámite más». Un investigador, Sergio Pérez, también inventado, le escribe porque su artículo se acaba de publicar y quiere que «esté en algún sitio que no desaparezca».

Vas a producir un depósito simulado con metadatos completos y una política de acceso: `deposito.md`, `politica-acceso.md` y una pequeña lista de verificación `control-deposito.md`.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar qué es un repositorio institucional, qué no es y en qué se diferencia de una página personal, una red académica comercial y un repositorio temático.
2. Decidir qué versión de un trabajo puede depositarse a partir de un acuerdo y una política descritos.
3. Describir un documento con metadatos completos, coherentes y reutilizables.
4. Distinguir identificadores persistentes de direcciones ordinarias y explicar qué garantizan y qué no.
5. Redactar una política de acceso con embargos, restricciones, retirada y conservación.
6. Revisar un depósito y detectar los errores que lo harían invisible o inutilizable.
7. Proponer incentivos realistas para que el personal de una institución deposite.

## Por qué importa

Sergio publicó su artículo en una revista. Si la revista cambia de dueño, desaparece o pone un muro de pago sobre su archivo, ¿quién asegura que el trabajo siga disponible? Si dentro de diez años alguien busca qué estudió la universidad sobre el agua del valle, ¿dónde mirará? Una institución que no conserva lo que produce depende de decisiones ajenas para saber lo que ella misma ha hecho.

El repositorio responde a eso, pero solo si funciona. Un depósito mal descrito es casi como no depositado: existe, pero nadie lo encuentra ni sabe qué es. Un archivo sin licencia visible obliga a quien lo descubre a adivinar. Y un sistema al que nadie deposita acaba siendo un escaparate vacío.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Función del repositorio | Reúne, describe y conserva la producción | Evita depender solo de editoriales y páginas personales |
| Depósito | Trámite que entrega archivo y datos | Es donde se ganan o pierden los permisos |
| Metadatos | Descripción estructurada | Permiten buscar, citar y agregar |
| Embargo y acceso | Reglas sobre quién ve qué y cuándo | Cumplen acuerdos sin ocultar la existencia del trabajo |
| Identificadores | Enlaces que sobreviven a cambios | Sostienen las citas en el tiempo |
| Conservación | Copias y verificación continuadas | Publicar no garantiza durar |

## La idea, paso a paso

### Qué es un repositorio institucional y qué no es

Un **repositorio institucional** es un archivo digital que una institución mantiene para reunir, describir, conservar y difundir lo que produce su comunidad: artículos, libros y capítulos, tesis, informes, ponencias, datos, materiales docentes, a veces objetos de patrimonio. La institución asume un compromiso: que ese contenido siga identificable y disponible según reglas públicas.

No es una carpeta compartida. En una carpeta no hay descripción normalizada, ni política, ni identificadores, ni conservación verificada. No es la página web de un profesor, que desaparece cuando cambia de empleo o se rediseña el sitio. No es una red académica comercial, que puede tener sus propias condiciones, cambiarlas y no comprometerse a conservar ni a permitir que otros sistemas recojan las fichas. Y no es lo mismo que un **repositorio temático**, que reúne trabajos de una disciplina sin importar la institución, como ocurre con los servidores de preprints.

La diferencia importa porque cada lugar responde a una pregunta distinta. El temático responde a «¿qué hay sobre este campo?». El institucional responde a «¿qué produjo esta casa y quién responde de ello?». Un autor puede usar ambos, respetando lo que permita cada acuerdo.

**Ejemplo.** La universidad de Antonia conserva las tesis de su escuela de educación, muchas sobre lectura infantil en escuelas rurales. Ninguna base internacional las indexará. El repositorio es probablemente la única puerta estable a ese conocimiento. **Contraejemplo.** Un profesor sube sus artículos a su blog y dice que ya cumple. El blog puede desaparecer mañana y no ofrece metadatos que otros sistemas puedan recoger.

### Qué se deposita y por qué

La primera decisión de una política es el alcance. Cada tipo de material trae sus propias condiciones. Un artículo depende del acuerdo con la revista. Una tesis depende de la normativa de grado, de posibles datos personales y, a veces, de patentes o de acuerdos con empresas. Un informe encargado puede tener propietario externo. Los datos pueden estar sujetos a consentimiento, como viste en Datos abiertos y reproducibilidad.

Una política que admite todo sin criterios crea problemas; una que solo admite artículos publicados en grandes revistas deja fuera buena parte de lo que la institución hace. El punto razonable suele definirse por tipo, por autoría vinculada a la institución y por un mínimo de condiciones: permiso para difundir, descripción completa y un responsable de contacto.

### Las versiones: la primera decisión del depositante

Antes de subir nada hay que saber qué archivo se tiene. La versión enviada no ha pasado revisión. La versión aceptada tiene los cambios de la revisión, pero no la maquetación de la editorial. La versión publicada es la de registro. Muchas revistas permiten depositar la aceptada, algunas tras un embargo, y muchas menos la publicada salvo que el artículo sea de acceso abierto con licencia.

El error típico es mezclar: el autor sube el PDF de la editorial porque es el más bonito, sin comprobar el permiso. O sube un borrador antiguo sin saber que la revisión cambió un resultado. La solución es etiquetar cada archivo con su versión y explicarlo en la ficha: «Versión aceptada tras revisión por pares. La versión publicada está disponible en el enlace del registro editorial».

![Secuencia de seis pasos: elegir versión, comprobar permisos, describir, adjuntar, revisar por la biblioteca y publicar con identificador](../../../assets/diagramas/clases/28-22-1.svg)

La figura ordena los pasos de un depósito desde la elección del archivo hasta que aparece con un enlace estable. La conclusión que sostiene es que la publicación visible es el final de una cadena y que los permisos se comprueban antes de describir o subir. Deja de valer en contextos donde el depósito se hace de forma automática desde otro sistema, como una plataforma de revistas de la propia universidad; allí los pasos existen, pero los ejecutan máquinas y la revisión se hace por muestreo o por excepciones.

### Quién deposita: autodepósito, mediado o automático

Hay tres modelos. En el **autodepósito**, el autor llena el formulario y sube los archivos; la biblioteca revisa. En el **depósito mediado**, el autor envía los datos y la biblioteca hace el trabajo. En el **depósito automático**, un sistema transfiere registros desde otra fuente, como el gestor de investigación o una plataforma de revistas.

Cada uno tiene coste y riesgo. El autodepósito distribuye el trabajo pero produce errores y fricción. El mediado mejora la calidad y exige personal que las bibliotecas pequeñas no siempre tienen. El automático llena rápido, pero a menudo trae registros sin archivo o con datos duplicados. Antonia, con dos personas, podría combinar: depósito mediado para quienes piden ayuda, autodepósito con un formulario corto y revisión selectiva.

### Metadatos: la ficha que hace existir el documento

Los **metadatos** son datos sobre el documento. Sin ellos, un PDF es un objeto mudo. Con ellos, un buscador sabe quién es el autor, de qué trata, cuándo se publicó y cómo puede usarse.

Muchos repositorios usan esquemas basados en Dublin Core, un conjunto de elementos sencillos como título, creador, materia, descripción, fecha, tipo, formato, identificador, idioma y derechos. Otros añaden esquemas más ricos para expresar afiliaciones, financiación o versiones. Lo importante no es el nombre del esquema, sino aplicarlo con consistencia.

Una ficha mínima útil contiene:

1. Título exacto, y si hay traducción, marcada como tal.
2. Autores con su orden, afiliación y, cuando exista, identificador ORCID.
3. Fecha de publicación y, por separado, fecha de depósito.
4. Tipo de documento y versión.
5. Publicación de origen: revista o libro, volumen, páginas, identificador de la publicación.
6. Resumen y palabras clave.
7. Idioma.
8. Licencia y derechos, incluidas exclusiones.
9. Financiación y número de proyecto, cuando proceda.
10. Condición de acceso y fecha de fin de embargo.
11. Identificador persistente del propio registro y relación con la versión publicada.

Las decisiones importantes se esconden en los detalles. El mismo autor escrito como «A. Contreras», «Antonia Contreras» y «Contreras, A.» genera tres personas distintas para una máquina; el identificador ORCID y una forma normalizada del nombre lo resuelven. Las palabras clave libres producen variantes; un vocabulario controlado las reduce, a cambio de exigir más trabajo. Una fecha escrita como «mayo» no sirve para ordenar; una fecha en formato año-mes-día sí.

**Contraejemplo.** Una ficha con título «Informe final», autor «Departamento», sin fecha, sin resumen y con el archivo llamado `final2bis.pdf`. Nadie podrá encontrarla ni citarla, y tampoco la biblioteca sabrá a qué proyecto corresponde pasado un año.

### Identificadores persistentes

Una dirección web ordinaria apunta a un lugar. Si cambia el servidor o la estructura del sitio, el enlace se rompe. Un **identificador persistente** apunta a un objeto: un servicio de resolución sabe dónde está ahora y redirige. Entre los más usados están el DOI, el sistema Handle, que usan muchos repositorios, y el ARK. Para personas, ORCID; para organizaciones existen registros como ROR.

El identificador no es magia. La persistencia la sostiene una organización que se compromete a actualizar la dirección cuando el objeto se mueve. Si nadie actualiza, el identificador resuelve a una página que ya no existe. Por eso la política del repositorio debe decir quién mantiene esos registros.

No crees un DOI nuevo para algo que ya tiene uno en la revista, salvo que las normas del servicio lo permitan y la versión lo justifique. Lo correcto suele ser dar al registro del repositorio su propio identificador y enlazarlo con el DOI de la versión publicada como una relación: «es una versión de». Así no se fragmentan las citas.

### Las capas del sistema

Un repositorio se entiende mejor si se mira como capas que se apoyan unas en otras.

![Cinco capas anidadas desde los archivos conservados hasta el descubrimiento externo, pasando por metadatos, identificadores y políticas](../../../assets/diagramas/clases/28-22-2.svg)

De dentro hacia fuera están los archivos, la descripción, los identificadores, las políticas y el descubrimiento. La figura sostiene que la capa externa, la visibilidad, depende de todas las anteriores: un protocolo de recolección no puede mejorar una ficha vacía ni conservar un archivo corrupto. Deja de valer como descripción técnica estricta; en los programas reales esas capas se mezclan y las políticas, por ejemplo, afectan a la vez a archivos y a accesos.

### Acceso, embargo y restricción

El acceso no es un interruptor único. Puedes tener la ficha visible y el archivo cerrado.

El **acceso abierto** muestra ficha y archivo. El **embargo** muestra la ficha y abre el archivo en una fecha fijada, que suele corresponder a la condición de la revista. El **acceso restringido** muestra la ficha y entrega el archivo solo a quienes cumplen condiciones: comunidad de la institución, solicitud aprobada, un acuerdo de datos firmado.

![Tres columnas que comparan acceso abierto inmediato, acceso con embargo y acceso restringido con ficha pública](../../../assets/diagramas/clases/28-22-3.svg)

Las tres columnas muestran que en los tres casos la existencia del trabajo es pública. La conclusión útil es que un embargo no obliga a esconder que el trabajo existe: registrar la ficha cuanto antes permite citarlo y pedir una copia. Deja de valer cuando la propia ficha revela algo sensible, como una investigación sobre personas identificables o una solicitud de patente en trámite; entonces incluso los metadatos requieren cautela.

Los embargos tienen una fecha concreta, no «dentro de un año». El sistema debe abrir el archivo solo cuando llegue y alguien debe verificar que ocurre. Un embargo que nadie levanta es un cierre permanente por descuido.

Muchos repositorios ofrecen un botón para pedir copia: el lector escribe su motivo y el autor decide. Puede ser útil durante un embargo, siempre que el envío respete lo que la ley y el acuerdo permitan, cosa que depende del caso.

### Licencias y aviso en la ficha

La ficha debe decir con claridad qué puede hacer quien la encuentra. Si el autor es titular y puede conceder permisos, la licencia elegida se declara. Si solo puede autorizar el depósito, la ficha dice «todos los derechos reservados» y remite a la editorial. Nunca pongas CC BY a un PDF por costumbre. Lo aprendido en la clase anterior se aplica aquí: el permiso de depositar no equivale a permiso de relicenciar.

### Descubrimiento y recolección

Un repositorio aislado se ve poco. Para que otros sistemas recojan sus fichas, muchos ofrecen un protocolo de recolección, **OAI-PMH**, que según la iniciativa que lo mantiene es un mecanismo de interoperabilidad de baja barrera: los repositorios exponen sus metadatos y los servicios que agregan los solicitan. Agregadores y buscadores académicos pueden así incorporar registros de muchas instituciones.

Para que sirva, los metadatos deben ser limpios y coherentes. Un registro con tipo «otro» y sin fecha será ignorado o clasificado mal. También ayudan páginas bien estructuradas, direcciones estables y archivos con texto real y no solo imagen escaneada, que además es un requisito de accesibilidad.

### Conservación: publicar no es durar

Conservar es asegurar que dentro de muchos años el archivo exista, sea íntegro y pueda abrirse. Exige copias en lugares distintos, verificación periódica de integridad mediante sumas de comprobación, formatos con documentación abierta y planes de migración cuando un formato envejece. Un PDF pensado para archivo, como los de la familia PDF/A, ayuda, pero no resuelve por sí solo nada si no hay copias ni responsables.

La política debe decir además qué pasa si la institución deja de mantener el sistema: adónde irán los archivos y los identificadores. Es una pregunta incómoda y conviene hacerla antes.

### Retirar, corregir y sustituir

A veces hay que modificar un depósito: un error, una reclamación de derechos, datos personales publicados sin consentimiento, una retractación del artículo. La regla de buena práctica es no borrar en silencio. Se mantiene la ficha con una nota que explique qué se retiró y por qué, en la medida en que sea posible sin dañar a terceros, y se retira el archivo cuando corresponda. Si el artículo original se retracta, la ficha debe señalarlo y enlazar el aviso, como estudiaste en Retractaciones y correcciones.

### El problema humano: que la gente deposite

La mayor dificultad de un repositorio no suele ser técnica. Los investigadores están ocupados, temen infringir un acuerdo y no ven qué ganan. Las medidas que funcionan de forma plausible reducen esfuerzo y añaden beneficio: un formulario breve que importa los datos con un DOI, asistencia de la biblioteca para comprobar permisos, estadísticas visibles de consultas, listados que alimentan el currículo institucional, y políticas claras que hagan del depósito un paso normal tras la aceptación.

Las obligaciones solas, sin ayuda, generan depósitos apresurados y malos. Los incentivos solos, sin norma, dejan lagunas. No existe una receta que valga para todos los contextos; lo sensato es medir qué se deposita, preguntar por qué no se deposita lo demás y ajustar.

### Qué formato conviene pedir

El formato del archivo decide cuánto podrá hacerse con él dentro de veinte años. Un documento de texto en un formato con especificación pública, o un PDF preparado para archivo, con fuentes incrustadas, se comporta mejor que un formato propietario poco común. Las imágenes conviene guardarlas sin compresiones agresivas si el original las permite, y las tablas de datos en formatos abiertos y simples, además de la versión de hoja de cálculo que use el autor.

No basta con el formato de partida. Un PDF puede parecer correcto y contener solo fotografías de páginas, con lo que no se puede buscar ni leer con un lector de pantalla. Puede tener las fuentes sin incrustar y cambiar de aspecto en otro equipo. Puede estar protegido con contraseña, lo que impide copiar texto para citar o incluso conservarlo. La revisión de entrada de Antonia debería incluir tres gestos de un minuto: abrir el archivo en otro programa, seleccionar un párrafo y buscar una palabra del resumen. Si los tres funcionan, se evitan muchos problemas. Si uno falla, se pide al autor una versión mejor en ese momento, cuando todavía recuerda dónde está el original, y no cinco años después.

Los nombres de archivo también cuentan. Un nombre con apellido, año, palabra clave y versión permite saber qué es sin abrirlo y evita que dos ficheros se sobrescriban. Evita espacios, tildes y signos raros en el nombre, aunque los uses sin problema en el título, porque algunos sistemas los transforman y rompen enlaces.

### Duplicados y familias de versiones

El mismo trabajo puede llegar dos veces: el autor lo deposita y después una carga automática lo vuelve a traer desde el gestor de investigación. O existe como preprint, como versión aceptada y como artículo publicado. Si el repositorio no lo trata con cuidado, aparecen fichas repetidas con datos ligeramente distintos, y quien consulta no sabe cuál usar.

La regla práctica es tratar las versiones como una familia y los duplicados como un error. En una familia, cada miembro tiene su etiqueta, su fecha y una relación explícita con los demás: «es versión de», «es continuación de», «corrige a». Un duplicado, en cambio, se fusiona, conservando la ficha más completa y redirigiendo el identificador de la otra, para que ninguna cita quede apuntando al vacío. Antes de fusionar, compara título, autores, fecha y publicación de origen; dos trabajos con el mismo título pueden ser cosas distintas, como una ponencia y el artículo que creció de ella, y unirlos borraría una historia real.

### Medir sin engañarse

Un repositorio se suele evaluar por cuántos registros tiene, y ese número es el más fácil de inflar. Cinco mil fichas sin archivo cuentan igual que cinco mil documentos completos si no se distinguen. Unas pocas medidas dan una imagen más honesta: qué proporción de la producción reciente está registrada, cuántos registros tienen archivo accesible, cuántos tienen los campos obligatorios llenos, cuántos embargos vencidos siguen cerrados y cuántas peticiones de ayuda quedaron sin respuesta.

Cada medida sugiere una acción distinta. Muchas fichas sin archivo indican que la gente registra pero no sabe o no puede subir. Muchos embargos vencidos sin abrir indican que falta un calendario o una tarea asignada. Campos vacíos repetidos indican que el formulario pregunta mal. Las cifras de descargas, en cambio, hay que leerlas con cautela, porque las producen personas y también programas automáticos, y no dicen nada sobre la calidad de un trabajo, como verás al hablar de indicadores. Para informar al rectorado conviene presentar pocas cifras, explicar qué miden y decir qué no miden.

### Una tesis no es un artículo

Las tesis y los trabajos de grado suelen ser el grueso de lo que un repositorio universitario conserva, y tienen problemas propios. La autoría es del estudiante, pero intervienen un director, a veces una empresa o una institución externa, y siempre personas estudiadas que no firman nada en la portada. La normativa de grado puede obligar a depositar antes de defender o después, y puede permitir embargo si hay una publicación en preparación.

Tres riesgos merecen una comprobación antes de abrir el archivo. El primero son los anexos: transcripciones con nombres, formularios firmados, fotografías de participantes, cuadernos de campo. El segundo son las figuras y los instrumentos tomados de otras publicaciones, que se usaron en un trabajo académico y quizá no puedan difundirse públicamente sin permiso. El tercero es la información de terceros sujeta a confidencialidad, como datos de una empresa. La solución no es cerrar toda la tesis: a menudo basta con una versión pública que sustituya o retire los anexos sensibles, dejando una nota que explique qué falta y dónde está la versión íntegra y quién puede verla.

### Preguntas frecuentes

**¿Depositar cuenta como publicar?** No en el sentido de revisión y edición; es difusión y conservación. La condición de revisado depende de la versión y de su historia.

**¿El repositorio debe aceptar cualquier PDF que envíe un profesor?** No. Debe verificar permisos y coherencia mínima; puede pedir cambios o rechazar.

**¿Sirve un enlace al artículo en la revista en lugar del archivo?** Sirve para la ficha, pero no conserva nada. Si el permiso existe, deposita también el archivo.

## Ejemplo guiado

### El artículo de Sergio

Todo lo siguiente es ficticio. Sergio envía a Antonia: un PDF llamado `articulo-final.pdf`, el título «La escuela que lee junto al río», su nombre y la frase «ya se publicó, súbelo». Su revista, inventada también, se llama Revista del Valle Educativo, y su política dice: «La versión aceptada puede depositarse en repositorios institucionales seis meses después de la publicación; la versión publicada, no».

**Paso 1: identificar la versión.** Antonia abre el archivo y ve la maquetación de la revista y números de página. Es la versión publicada. Según la política, no puede depositarse. Responde: «Gracias, Sergio. El archivo que enviaste es el PDF de la revista, que la política no permite depositar. ¿Tienes el documento que enviaste tras incorporar las observaciones de los revisores?».

**Paso 2: conseguir la versión aceptada.** Sergio envía un archivo de texto. Antonia lo compara por encima con el publicado para asegurarse de que es el mismo contenido: coinciden título, secciones y resultados. Añade una portada que dice: «Versión aceptada. La versión de registro está disponible en la revista».

**Paso 3: fechas y embargo.** La publicación se hizo el 2026-10-14. Seis meses después es el 2027-04-14. El archivo quedará embargado hasta ese día; la ficha será visible desde hoy.

**Paso 4: metadatos.** Antes, la ficha que Sergio habría llenado era esta:

> Título: articulo final. Autor: S. Pérez. Fecha: octubre. Tipo: documento. Palabras clave: escuela.

Después del trabajo de Antonia:

> Título: La escuela que lee junto al río. Autor: Sergio Pérez (ORCID pendiente de confirmar). Afiliación: Universidad de Río Claro. Fecha de publicación: 2026-10-14. Fecha de depósito: 2026-12-26. Tipo: artículo de revista. Versión: aceptada. Publicado en: Revista del Valle Educativo, volumen 4, número 2, páginas 33-51. Idioma: español. Palabras clave: lectura infantil; escuela rural; biblioteca escolar. Derechos: todos los derechos reservados sobre la versión publicada; versión aceptada disponible desde 2027-04-14 según la política de la revista. Acceso: embargado hasta 2027-04-14. Relación: es versión de la publicación de la revista.

**Paso 5: revisión final.** Antonia comprueba que el PDF tiene texto seleccionable, que el título del documento coincide con el de la ficha, que no hay datos personales de niños visibles y que el nombre del archivo es `perez-2026-escuela-rio-aceptada.pdf`.

**Paso 6: mensaje de cierre.** «Sergio, la ficha ya es visible y tiene un enlace estable. El archivo se abrirá el 2027-04-14. Si recibes una petición antes, escríbeme y vemos qué permite el acuerdo. Cuando tengas tu ORCID, envíamelo para añadirlo».

Fíjate en lo que cambia: de un envío que habría incumplido un acuerdo a un registro citable desde el primer día.

### Segundo caso: la tesis de Camila

También ficticio. Camila Ortiz, egresada inventada, envía su tesis de magíster sobre prácticas de lectura en tres escuelas, con un anexo de cuarenta páginas de entrevistas. El formulario que firmaron las familias decía que las respuestas se usarían «con fines académicos y sin identificar a las personas». El archivo, sin embargo, menciona el nombre de una escuela pequeña, la edad y el apodo de varios niños.

**Lo que habría pasado sin revisión.** El archivo se publica completo con acceso abierto, porque la normativa de grado exige depositar y el formulario dice «fines académicos».

**Paso 1: separar las dos obligaciones.** La universidad exige depositar; no exige publicar lo que identifica a participantes. Antonia distingue depósito de apertura.

**Paso 2: localizar el riesgo.** Lee el anexo y marca combinaciones que permiten reconocer a alguien: escuela pequeña, edad, apodo y una anécdota familiar. Ninguna sola basta; juntas sí.

**Paso 3: proponer a la autora.** «Camila, el texto principal puede abrirse. El anexo, tal como está, permite reconocer a algunos niños. Propongo una versión pública sin anexo y con los nombres de las escuelas cambiados, y la versión íntegra con acceso restringido. ¿Puedes prepararla y confirmar con tu director y con el comité que aprobó el estudio?».

**Paso 4: la ficha.** El registro dice: «Acceso abierto al texto principal. Anexos de entrevistas retirados de la versión pública para proteger a las personas participantes; la versión íntegra se conserva con acceso restringido». No explica qué datos concretos eran identificables.

**Paso 5: lo que Antonia no decide.** Si el formulario autoriza o no la difusión es una cuestión ética y legal que corresponde al comité de la universidad y a la asesoría. La bibliotecaria detecta, retiene la publicación y pregunta. Esa prudencia es parte de su trabajo.

## Práctica

### Taller: un depósito simulado completo

**Materiales.** Un artículo, informe o trabajo propio (o ajeno solo para describir, sin publicar nada), una política de revista leída o inventada y un archivo de texto. No subas nada a un sistema real salvo que tengas permiso.

**Tiempo.** 90 minutos.

1. **Elegir el objeto (10 min).** Anota título, autoría, fecha, tipo y versión que tienes.
2. **Permisos (20 min).** Escribe en tres líneas qué permite la política, qué dice el acuerdo y qué obligaciones tiene la financiación. Si no sabes, escribe la pregunta y a quién la harías.
3. **Ficha (25 min).** En `deposito.md` rellena los once campos. Marca con «pendiente» lo que no puedas verificar; no inventes identificadores.
4. **Política (20 min).** En `politica-acceso.md` redacta en una página: alcance, quién deposita, tipos de acceso, embargos, retirada y corrección, conservación y contacto.
5. **Control (15 min).** En `control-deposito.md` crea una lista de diez comprobaciones y aplícala a tu propia ficha. Corrige lo que falle y anota qué cambiaste.

**Entregables:** `deposito.md`, `politica-acceso.md`, `control-deposito.md`.

## Ejercicios

### 1. Qué versión

Se te dan tres archivos: uno con marcas de cambios, uno limpio con la nota «aceptado» y uno maquetado con logotipo de editorial. La política permite la versión aceptada tras un año.

**Criterio:** eliges el archivo correcto y explicas cómo sabrías si es el mismo contenido publicado. **Pista:** el logotipo y la paginación indican versión publicada.

### 2. Corregir una ficha

Ficha: «Autor: Dra. Robles y colaboradores. Fecha: reciente. Título: Proyecto lectura. Licencia: libre».

**Criterio:** reescribes cuatro campos con datos verificables y marcas lo que falta. **Solución comentada:** «libre» no es una licencia; la fecha debe ser concreta y la autoría debe listarse completa en su orden.

### 3. Embargo

Una publicación salió el 2026-08-30 y el embargo es de doce meses. ¿Cuándo se abre el archivo y qué comprueba la biblioteca ese día?

**Criterio:** la fecha es 2027-08-30 y propones una verificación de que el archivo quedó accesible. **Pista:** revisa además que la licencia declarada corresponda a esa versión.

### 4. Retirada

Un estudiante pide borrar su tesis porque contiene nombres de entrevistados. ¿Qué haces?

**Criterio:** actúas rápido sobre el archivo, conservas una ficha con nota prudente, documentas la decisión y consultas la normativa de protección de datos aplicable. **Pista:** la nota no debe repetir los nombres.

### 5. Política para una institución pequeña

Escribe cinco reglas de una biblioteca con una sola persona.

**Criterio:** cada regla reduce trabajo o riesgo y ninguna promete lo que no podría cumplirse. **Pista:** piensa en alcance, formatos, revisión por muestreo y contacto.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Depósito del PDF editorial sin permiso | Se escoge el archivo más presentable | Comprobar versión y política antes de subir |
| Fichas sin resumen ni fecha exacta | Formulario relleno con prisa | Campos obligatorios y revisión |
| Misma persona con tres grafías | Sin forma normalizada ni ORCID | Autoridad de nombres e identificador |
| Embargo que nunca termina | Nadie vigila la fecha | Fecha concreta y aviso automático o calendario |
| Enlaces rotos tras cambiar de plataforma | Se citó la dirección y no el identificador | Usar identificadores y mantener la redirección |
| Licencia abierta puesta por defecto | Se confunde permiso de depósito con licencia | Declarar solo lo que la autoría puede conceder |
| Borrado silencioso | Miedo a una reclamación | Nota visible de retirada y registro interno |

El error más grave es depositar sin permisos: expone a la institución y deteriora la confianza de autores y editoriales. El segundo es el que no se nota durante años: fichas pobres que dejan el trabajo invisible, aunque conste en el sistema.

## Autoevaluación

**1. ¿En qué se diferencia un repositorio institucional de un repositorio temático?**

<details><summary>Respuesta</summary>

El institucional reúne la producción de una institución, que responde de su conservación; el temático reúne trabajos de una disciplina sin importar la afiliación. Pueden coexistir y un autor puede usar ambos si sus acuerdos lo permiten.

</details>

**2. ¿Por qué una ficha puede ser visible si el archivo está embargado?**

<details><summary>Respuesta</summary>

Porque la existencia del trabajo y su descripción suelen poder publicarse aunque el archivo no. Eso permite citarlo y pedir una copia. Cambia si los metadatos revelan algo sensible.

</details>

**3. ¿Qué garantiza un identificador persistente?**

<details><summary>Respuesta</summary>

Una referencia estable que puede redirigirse cuando cambia la ubicación, siempre que alguien mantenga el registro. No garantiza por sí solo que el objeto se conserve ni que sea de acceso abierto.

</details>

**4. Si tu acuerdo permite depositar pero no conceder licencia abierta, ¿qué escribes en derechos?**

<details><summary>Respuesta</summary>

Que los derechos están reservados según el acuerdo, sin declarar una licencia que no puedes conceder, y con enlace o referencia a la versión publicada.

</details>

**5. ¿Qué problema resuelve ORCID?**

<details><summary>Respuesta</summary>

Distinguir personas con nombres iguales o escritos de varias formas y vincular sus trabajos. Requiere que el autor lo registre y que se escriba correctamente.

</details>

**6. ¿Por qué conservar no es lo mismo que publicar en línea?**

<details><summary>Respuesta</summary>

Porque conservar exige copias, verificación de integridad, formatos documentados y planes ante cambios. Un archivo en línea sin eso puede perderse o corromperse sin que nadie lo note.

</details>

**7. ¿Cómo mejorarías la tasa de depósito sin obligar solo con sanciones?**

<details><summary>Respuesta</summary>

Reduciendo el esfuerzo (importar datos con un DOI, ayuda de biblioteca), mostrando beneficios (visibilidad, listados útiles) y haciendo del depósito un paso normal tras la aceptación, además de medir qué falla.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Repositorio institucional | institutional repository | Archivo digital de una institución para reunir, difundir y conservar su producción. |
| Depósito | deposit | Entrega de un trabajo y sus metadatos al repositorio. |
| Autodepósito | self-archiving | Depósito realizado por el propio autor. |
| Metadato | metadata | Dato estructurado que describe un documento. |
| Identificador persistente | persistent identifier | Referencia estable que puede redirigirse a la ubicación vigente. |
| Embargo | embargo | Plazo en que el archivo permanece cerrado. |
| Recolección | harvesting | Obtención automática de metadatos por otro sistema. |
| Conservación digital | digital preservation | Acciones para que los objetos sigan íntegros y utilizables. |
| Suma de comprobación | checksum | Cadena que permite detectar cambios en un archivo. |

## Evidencia y criterio de aceptación

**Artefacto:** un depósito simulado con metadatos completos y política de acceso (`deposito.md`, `politica-acceso.md`, `control-deposito.md`).

**Lista de verificación**

- La ficha indica versión, fecha de publicación, fecha de depósito y condición de acceso.
- Los campos sin datos verificados dicen «pendiente».
- La licencia coincide con lo que se puede conceder.
- El embargo tiene fecha concreta.
- La política cubre alcance, acceso, retirada, corrección, conservación y contacto.
- La lista de control se aplicó y se registraron cambios.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Ficha incompleta, licencia inventada o versión sin identificar. |
| Suficiente | Ficha completa y política con las reglas básicas. |
| Sólido | Además relaciona versiones con identificadores, prevé conservación y retirada y ajusta el proceso a recursos reales. |

## Límites

No se enseña a instalar un programa concreto de repositorio ni sus detalles de configuración, que cambian con cada versión. Tampoco es asesoría legal: la posibilidad de depositar, licenciar o retirar depende de acuerdos y de la ley aplicable. La conservación digital profesional es una disciplina amplia que se trata en el bloque de bibliotecología.

En ética, abrir puede exponer a personas o comunidades; los datos de entrevistas, imágenes de menores o conocimiento tradicional requieren consentimiento y cuidado que la técnica no sustituye. En accesibilidad, un archivo escaneado sin texto excluye a quien usa lector de pantalla: conviene pedir documentos con texto, estructura y descripciones de imágenes. Si usas inteligencia artificial para generar resúmenes o palabras clave de las fichas, revísalos uno a uno y declara su uso; una ficha con un resumen inventado es peor que una sin resumen.

## Fuentes

- Open Archives Initiative, Protocol for Metadata Harvesting (OAI-PMH). Respalda el mecanismo de recolección de metadatos. (oficial, consultada el 2026-12-26)
- Dublin Core Metadata Initiative, DCMI Metadata Terms. Respalda los elementos básicos de descripción. (sugerida, no consultada en esta versión)
- International DOI Foundation, DOI Handbook. Respalda la resolución de identificadores. (sugerida, no consultada en esta versión)
- ORCID, documentación oficial. Respalda el identificador de personas investigadoras. (sugerida, no consultada en esta versión)
- COAR, Confederation of Open Access Repositories, orientaciones para repositorios. Respalda buenas prácticas de repositorios. (sugerida, no consultada en esta versión)
- ISO 19005, PDF/A para archivo a largo plazo. Respalda el formato de conservación mencionado. (sugerida, no consultada en esta versión)

## Conexiones y siguiente paso

Retoma la vía verde de Acceso abierto: vías, licencias y políticas, las licencias de Derechos de autor y licencias Creative Commons en ciencia y los principios de Datos abiertos y reproducibilidad. La conservación se amplía en Bibliotecología, catalogación y preservación.

La siguiente clase es Preprints y ciencia abierta. Allí verás los trabajos que se difunden antes de la revisión, por qué se hace, cómo se citan y cómo cambian la relación entre repositorios, servidores temáticos y revistas.

---

<div align="center">

**[← Clase 28.21](../../28/21/README.md) · [📘 Bloque 28](../../../partes/28-publicacion-cientifica-y-editorial-academica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 28.23 →](../../28/23/README.md)**

[⏮ Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [Bloque 29 ⏭](../../../partes/29-revistas-y-publicaciones-seriadas.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
