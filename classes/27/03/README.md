<div align="center">

# 📗 Clase 27.03 — ISSN, DOI, ORCID y otros identificadores

**Bloque 27 · Metadatos, identificadores y descubribilidad · clase 3 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 27.02](../../27/02/README.md) · [📘 Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 27.04 →](../../27/04/README.md)**

[⏮ Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [Bloque 28 ⏭](../../../partes/28-publicacion-cientifica-y-editorial-academica.md)

</div>

---

**Roles que más usan esta parte:** [Redactor/a y copywriter](../../../roles/redactor-copywriter.md) · [Indexador/a y documentalista](../../../roles/indexador-documentalista.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md) · [Especialista en metadatos e ONIX](../../../roles/especialista-metadatos-onix.md) · [Bibliotecario/a y catalogador/a](../../../roles/bibliotecario-catalogador.md)

## Antes de empezar

Ya sabes que un ISBN identifica un producto concreto del comercio del libro y que casi ningún otro dato sirve para nombrar un objeto con tanta precisión. Pero el mundo editorial publica cosas que no son libros: revistas que salen por números, artículos sueltos, capítulos que alguien quiere citar, conjuntos de datos, y además trabaja con personas que comparten nombre y apellidos. Para cada una existe otra llave.

El caso que seguiremos es inventado. La asociación cultural Cuadernos del Litoral edita desde hace poco una revista semestral, *Marea Baja*, y publica en ella un artículo de una investigadora ficticia, Camila Ferreyra Soto, sobre archivos portuarios. La revista tiene versión impresa y en línea; el artículo se citará; Camila ha publicado antes como «C. Ferreyra» y como «Camila Soto»; y el volumen anual se quiere vender como libro compilatorio. La junta pregunta: ¿qué número le ponemos a cada cosa?

Al terminar tendrás una tabla `identificadores.md` que asigna el identificador adecuado a cinco objetos editoriales, con la razón, el estado (asignado, solicitado, no aplica) y la forma de comprobarlo.

## Resultados de aprendizaje

Al terminar podrás:

1. Distinguir identificar, localizar y describir con un ejemplo de cada uno.
2. Explicar qué identifica el ISSN y por qué una revista puede tener más de uno.
3. Explicar qué es un DOI, cómo se resuelve y qué condiciones necesita para seguir funcionando.
4. Explicar para qué sirve ORCID y en qué se diferencia de un nombre.
5. Elegir, entre varios identificadores, el que corresponde a un objeto concreto y justificarlo.
6. Verificar el dígito de control de un ISSN.
7. Reconocer cuándo un identificador no aplica y qué hacer en su lugar.

## Por qué importa

La asociación podría escribir «número 3, artículo de Camila Ferreyra» y confiar en que todos entiendan. Dentro de cinco años, nadie sabrá si «C. Ferreyra» y «Camila Soto» son la misma persona, si el artículo citado está en el número 3 o en el anual, o a qué dirección web fue a parar la revista cuando cambiaron de proveedor. Los identificadores convierten esas preguntas en consultas.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| ISSN | Número para una publicación que continúa | Agrupa todos los números de una revista |
| DOI | Nombre persistente que se resuelve a una dirección | La cita sobrevive a cambios de web |
| ORCID | Identidad registrada de quien investiga | Une obras firmadas con nombres distintos |
| Elegir bien | Preguntar qué tipo de cosa se identifica | Evita forzar un ISBN donde no va |
| Mantenimiento | Actualizar datos registrados | Un identificador sin cuidado deja de servir |

## La idea, paso a paso

### Identificar no es localizar ni describir

Tres operaciones que se confunden constantemente. **Identificar** es dar a una cosa una etiqueta que la distinga de todas las demás. **Localizar** es decir dónde está o cómo obtenerla. **Describir** es contar cómo es. Tu número de documento te identifica; tu dirección te localiza; tu biografía te describe. Si te mudas, cambia la localización, no la identidad.

![Tres columnas que distinguen la función de identificar un objeto, de encontrar dónde está y de decir cómo es](../../../assets/diagramas/clases/27-03-2.svg)

Las columnas muestran la separación que hace útiles a los identificadores persistentes: si el nombre del objeto no depende de dónde esté guardado, puede trasladarse sin romper las referencias. La conclusión es que una dirección web, aunque sirve para llegar, es una mala etiqueta permanente. Deja de valer si se toma como separación perfecta: un DOI identifica y, a la vez, está pensado para resolverse, es decir, para llevar a una dirección, y esa parte depende de que alguien mantenga el dato al día.

**Ejemplo.** «https://ejemplo.org/revista/2026/articulo-7» localiza. Si la revista cambia de servidor, la dirección puede morir. El identificador persistente del artículo sigue siendo el mismo, y lo que se actualiza es la dirección asociada a él.

**Contraejemplo.** Poner «n.º 7, p. 34» no identifica: hay miles de revistas con un artículo en la página 34 de su número 7. Necesitas un contexto que lo acote, y el identificador evita tener que explicarlo cada vez.

### El ISSN: la revista como continuidad

El **ISSN** (International Standard Serial Number) identifica publicaciones **seriadas**: aquellas que se publican en entregas sucesivas, numeradas o fechadas, y sin un final previsto, como revistas, periódicos, anuarios, boletines o series de informes. La norma internacional es la ISO 3297 y la coordinación corresponde a la red ISSN, con centros nacionales que asignan los números.

Tiene ocho dígitos, escritos en dos grupos de cuatro separados por un guion, y el último es un dígito de control que puede ser una X, con valor diez. El ISSN no lleva información sobre país ni editor que puedas deducir a simple vista; es un número de la publicación.

Lo que identifica es la **publicación como continuidad**, no un número concreto ni un artículo. Todos los fascículos de *Marea Baja* comparten el ISSN de su soporte; el número 3 se distingue por su numeración y fecha, no por un ISSN nuevo.

Un punto que confunde: la versión impresa y la versión en línea son soportes distintos y pueden tener **ISSN distintos**. Para vincularlos existe el **ISSN-L** (de *linking*), que agrupa las versiones de un mismo título. Si la asociación publica en papel y en línea, puede solicitar ambos y declarar cuál es el de enlace. Confundirlos produce registros duplicados o una ficha impresa que muestra el número de la versión web.

El ISSN suele cambiar cuando cambia el título de manera significativa, porque la norma considera que comienza otra publicación. No cambia por cambiar de editor o de imprenta, ni por sumar un número. Comprueba los criterios vigentes con el centro nacional antes de renombrar una revista con trayectoria.

**Límite.** Un ISSN no certifica calidad, revisión por pares ni indexación. Que una revista lo tenga significa que está registrada como seriada, nada más. La visibilidad en índices y bases de datos es otro proceso, con criterios propios, que tratarás en el bloque de publicación académica.

### Verificar un ISSN

El cálculo es sencillo y conviene hacerlo una vez. Toma los siete primeros dígitos y multiplícalos por los pesos 8, 7, 6, 5, 4, 3 y 2, en ese orden. Suma los productos y divide por 11. Si el resto es 0, el control es 0. Si no, es 11 menos el resto; y si ese resultado es 10, se escribe X.

Probemos con el ISSN ficticio 2999-123?. Los productos son 16, 63, 54, 45, 4, 6 y 6, que suman 194. El resto de 194 entre 11 es 7, y 11 menos 7 es 4. El número queda 2999-1234. No lo uses: es un ejemplo de cálculo, y podría coincidir con un número real.

Como en el ISBN, un número que cuadra no está por ello asignado ni es el de tu revista. La comprobación con el registro oficial de la red ISSN es la que confirma a qué publicación corresponde.

### El DOI: un nombre que se resuelve

El **DOI** (Digital Object Identifier) es un identificador persistente para objetos, sobre todo digitales: artículos, capítulos, libros, conjuntos de datos, informes. La norma internacional es la ISO 26324 y la gestión la coordina la Fundación DOI, que delega en agencias de registro; entre las conocidas en el ámbito académico están Crossref y DataCite.

Su forma es un **prefijo** que empieza por 10 y un punto, asignado a quien registra, seguido de una barra y un **sufijo** elegido por esa organización. Por ejemplo, el ficticio 10.0000/marea.2026.003.007 tendría prefijo 10.0000 y sufijo marea.2026.003.007. El prefijo del ejemplo no es real y no debe usarse.

La diferencia clave respecto a una etiqueta sin más es la **resolución**. Cuando alguien escribe el DOI tras la dirección del servicio de resolución, el sistema consulta a qué dirección está asociado y lleva allí. Si la revista cambia de sitio, se actualiza el registro y el mismo DOI sigue funcionando. El identificador es persistente; lo que se mueve es el destino.

Persistente no significa mágico. Si nadie actualiza la dirección, el DOI lleva a una página muerta. Si el contenido desaparece, quizá queda una página que explica que fue retirado, pero el material ya no está. La persistencia es un **compromiso de mantenimiento**, no una propiedad del número.

![Ciclo de cuatro tareas que mantiene vivo un identificador persistente: registrar, resolver, revisar y actualizar](../../../assets/diagramas/clases/27-03-3.svg)

El ciclo muestra que el trabajo empieza al registrar y no termina. La conclusión es que la asociación debe prever quién comprobará los enlaces y con qué frecuencia, también cuando cambie la junta. Deja de valer si se piensa que la agencia de registro lo hace sola: ofrece la infraestructura, pero los datos y las direcciones los mantiene quien registra.

Con el DOI se registran además metadatos: título, autoría, publicación, fecha, idealmente las referencias. Esos metadatos alimentan la citación y el enlace entre trabajos. Si son pobres o erróneos, se propagan con la misma eficacia que los correctos.

**Qué no hace.** Un DOI no acredita revisión por pares, no concede derechos, no garantiza acceso gratuito y no sustituye al ISBN de un libro. Un libro puede tener ambos: el ISBN para el producto que se vende y el DOI para la obra o sus capítulos como objetos citables.

### El ORCID: una persona, no un nombre

El **ORCID** (Open Researcher and Contributor ID) es un identificador para personas que investigan y contribuyen a trabajos académicos y afines. Tiene dieciséis caracteres agrupados de cuatro en cuatro, y el último puede ser una X como dígito de control. Lo gestiona una organización sin ánimo de lucro y, a diferencia de un ISBN, **lo crea la propia persona** en la plataforma de ORCID y lo mantiene ella.

Resuelve tres problemas. Primero, la **homonimia**: hay muchas personas con el mismo nombre. Segundo, la **variación**: la misma persona firma como «C. Ferreyra», «Camila Soto» o «Camila Ferreyra Soto». Tercero, el **cambio**: los nombres se modifican con el matrimonio, la identidad o la transliteración. El identificador permanece mientras las formas cambian.

La documentación de ORCID utiliza como ejemplo un número de una persona investigadora ficticia, 0000-0002-1825-0097, que aquí sirve para ver el formato. No lo atribuyas a Camila ni a nadie real.

Hay condiciones y límites. ORCID no comprueba que quien registra sea quien dice; la fiabilidad de un perfil depende de la información que se añade y de qué organizaciones la confirman. La persona decide qué hace visible. Y pedirlo a una autora no es inocuo: es un dato personal, y lo que se publica y con qué base depende de la ley aplicable de protección de datos.

El ORCID no sustituye al nombre en la portada ni al control de autoridad bibliotecario. Existe además el **ISNI**, orientado a identidades públicas del mundo creativo en sentido más amplio, que verás en la clase siguiente. Ambos se relacionan y no son lo mismo.

### Otros identificadores que conviene reconocer

No necesitas dominarlos, sí saber que existen para no forzar un número donde va otro:

- El **ISMN** identifica publicaciones de música notada.
- El **ISRC** identifica grabaciones sonoras y videos musicales.
- El **ISAN** identifica obras audiovisuales.
- El sistema **Handle** y los **URN** son mecanismos generales para nombrar recursos de forma persistente; el DOI se apoya en la tecnología Handle.
- Una **URI** es un nombre o dirección en la web; en datos enlazados, se usan para nombrar entidades, como verás en BIBFRAME y datos enlazados.

Si tu material no encaja en ninguno, lo correcto es usar un identificador interno claro, documentado y estable, sin presentarlo como si fuera uno oficial.

### Cómo se decide qué va a cada cosa

La pregunta «¿qué identificador le pongo?» se contesta mejor preguntando «¿qué es exactamente esto?».

![Secuencia de cinco preguntas que llevan desde el tipo de cosa que se quiere identificar hasta el identificador adecuado](../../../assets/diagramas/clases/27-03-1.svg)

El flujo ordena las preguntas de la más habitual a la más específica. La conclusión es que el tipo de cosa manda sobre la preferencia: no se elige un identificador por prestigio. Deja de valer cuando un mismo material juega dos papeles, porque entonces conviven dos identificadores: el volumen anual de *Marea Baja* puede llevar ISBN como producto que se vende y seguir relacionado con el ISSN de la revista; un capítulo puede tener DOI y estar dentro de un libro con ISBN.

Apliquemos las preguntas al caso de la asociación:

- La revista impresa y la revista en línea: dos ISSN y un ISSN-L.
- El artículo de Camila: un DOI, si la asociación está en condiciones de registrarlo y mantenerlo.
- Camila: su ORCID, si ella lo tiene y quiere que figure.
- El volumen compilatorio anual: un ISBN como producto, con relación declarada con la revista.
- El cartel de la presentación: ninguno; no es un objeto que se vaya a citar ni a vender como tal.

El último caso es útil: no identificar también es una decisión correcta.

### Lo que necesitas para mantenerlos

Un identificador sin proceso se deteriora. Conviene una hoja con: tipo de identificador, valor, objeto, quién lo solicitó, fecha, dirección de destino (si aplica), responsable de mantenimiento, próxima revisión y estado. La columna de responsable es la que más se descuida y la que más importa cuando las personas rotan.

Para los ISSN, revisar que la publicación sigue con el título registrado. Para DOI, probar el enlace periódicamente y actualizar al migrar. Para ORCID, pedir que la autora confirme el suyo y no copiarlo de una web cualquiera, porque un homónimo puede tener perfil.

**Error de transcripción clásico.** Copiar un ORCID o un DOI desde un documento maquetado puede introducir guiones blandos, puntos finales de oración o confundir letras y cifras. Copia desde la fuente y prueba el enlace.

### Costes, obligaciones y expectativas

Las condiciones de registro cambian según el país y la agencia: el ISSN se solicita al centro nacional o internacional; el DOI requiere relación con una agencia de registro, con cuotas y compromisos; ORCID para personas es gratuito de crear. No prometas a la junta ni a una autora lo que no has verificado en la fuente vigente.

Una expectativa frecuente y equivocada: «si tenemos DOI, nos indexarán». El identificador facilita la localización y la citación; la indexación depende de criterios editoriales, de calidad y de cada base de datos.

### Qué hace cada rol

La **autora** mantiene su ORCID y avisa de sus formas de nombre. La **editora de revista** solicita ISSN, decide la política de DOI y vigila que los metadatos sean correctos. La **responsable web** mantiene las direcciones de destino y las redirecciones. La **bibliotecaria** usa estos números para reunir materiales y detectar duplicados. La **administración** guarda las credenciales y contratos con las agencias, que no deben depender de una sola persona.

### Cuando los identificadores se relacionan

Un identificador aislado dice «esto es tal cosa». Su utilidad crece cuando declaras cómo se relaciona con otros. El artículo de Camila pertenece a un número de *Marea Baja*, que pertenece a una revista con ISSN; la autora tiene un ORCID; y el volumen anual que compila los artículos es un producto con ISBN. Si cada registro menciona las relaciones, un catálogo o un índice puede reconstruir el conjunto sin adivinar.

Las relaciones habituales son pocas: «parte de», «versión de», «traducción de», «sustituye a», «reseña de» y «creado por». Conviene usar las que el esquema de destino prevea y no inventar etiquetas propias que nadie más interpretará. ONIX, los registros de DOI y los catálogos bibliotecarios tienen sus formas de expresarlas, con nombres distintos.

El mismo principio evita un error frecuente: registrar como nuevo lo que ya existía. Antes de solicitar un identificador, busca si el objeto ya lo tiene. Un artículo publicado antes en un repositorio puede tener ya un DOI; crear un segundo para la misma versión divide las citas. Si la versión es distinta (un borrador frente a la versión publicada), puede tener sentido un identificador separado y declarar la relación; si es la misma, no. Los criterios dependen de cada agencia y conviene consultarlos antes de registrar.

### El mismo artículo, varias versiones

Un artículo puede existir como borrador que la autora cuelga en un repositorio, como versión aceptada tras la revisión y como versión publicada con la maquetación de la revista. Son textos parecidos, pero no siempre el mismo: la versión publicada puede incluir correcciones, figuras rehechas o una bibliografía ampliada. Si cada versión recibe su propio identificador, quien cita puede señalar exactamente lo que leyó, y la relación «versión de» permite reunirlas. Si todas comparten uno, la cita es ambigua sobre el contenido.

La decisión depende de la política de la revista y de las reglas de la agencia de registro. Camila, en nuestro caso inventado, había dejado un borrador en un repositorio de su universidad, que ya le asignó un identificador. La asociación no debe suplantarlo ni ignorarlo: debe registrar su versión publicada y declarar que existe una previa. De ese modo, un lector que llegue por el borrador puede descubrir la versión corregida.

Hay un límite: declarar la relación no corrige el borrador. Si la primera versión contenía un error que la publicada arregla, conviene que el repositorio lo indique, porque los identificadores conectan los objetos, pero no advierten por sí solos de diferencias de contenido.

### Identificadores dentro de un libro o una revista

A veces la tentación es numerar todo: cada figura, cada tabla, cada apéndice. Es posible registrar DOI para partes de una obra cuando tiene sentido citarlas por separado, como un conjunto de datos o un capítulo de autoría distinta en una obra colectiva. El criterio razonable es preguntarse quién necesitará citar esa parte sola y si podrás mantenerla. Una figura decorativa no lo necesita; una tabla de datos reutilizable quizá sí.

Para un libro colectivo, un DOI por capítulo ayuda a que cada autor reciba citas y a que un lector encuentre el capítulo sin atravesar el índice. Pero multiplica el trabajo: cada registro requiere metadatos correctos y una página de destino. Una editorial con pocos recursos puede elegir registrar solo la obra completa y dejarlo por escrito. No es una renuncia vergonzosa; es adaptar la ambición a la capacidad de mantenimiento.

### Qué pasa cuando cambia quien publica

Los identificadores sobreviven a las personas y a veces a las organizaciones. Si la asociación deja de editar la revista y la asume una universidad, el título puede mantener su ISSN si la publicación continúa como tal, pero los prefijos y registros de DOI suelen tener titularidad y pueden requerir un traspaso formal entre registrantes. La hoja de mantenimiento debe contemplarlo, porque de lo contrario los enlaces quedan bajo una cuenta a la que nadie accede.

La lección general es que un identificador es también una responsabilidad heredable. Antes de firmar acuerdos con un distribuidor, una plataforma o una agencia, pregunta qué ocurre con tus identificadores si cambias de proveedor y quién figura como titular del registro. La respuesta puede no estar en la página de precios, sino en las condiciones, que conviene leer y verificar vigentes.

### Lo que un número oficial no promete

Hay una tentación de tratar los identificadores como sellos de garantía. No lo son. Un ISSN no avala que la revista revise los artículos; un DOI no certifica que el contenido sea fiable; un ORCID no confirma cargos ni titulaciones. Cuando necesites acreditar calidad o autoría, busca la evidencia en otra parte: la política editorial publicada, el comité, las declaraciones de cada artículo y las confirmaciones que instituciones hagan en los perfiles. El identificador solo te permite hablar de la cosa correcta. Cuando lo presentes a la junta o a una autora, dilo así: es una llave para encontrar y distinguir, y la calidad se demuestra con otras pruebas que también conviene guardar.

### Cómo leer una cita que usa identificadores

Cuando recibas una referencia bibliográfica, los identificadores te permiten comprobarla en pocos pasos. Si trae DOI, ábrelo y mira que título, autoría y año coincidan con lo que se cita; si no coinciden, la referencia puede estar mal copiada o apuntar a otra versión. Si trae ISSN, confirma que corresponde al nombre de la revista mencionada y no a otra de título parecido. Si trae ISBN, comprueba el formato, porque una cita a la edición impresa puede no coincidir en paginación con la digital. Este hábito de dos minutos evita que un error de una fuente pase a tu propio texto.

La verificación tiene un límite: confirma que el identificador apunta a lo que dice la cita, no que la afirmación citada esté en el texto. Para eso hay que leer la fuente.

## Ejemplo guiado

### Caso 1: la tabla de *Marea Baja*

Todos los valores son inventados.

**Paso 1: enumerar objetos.** Revista impresa, revista en línea, artículo de Camila, la persona autora, volumen anual.

**Paso 2: preguntar qué es cada uno.** Los dos primeros son soportes de una seriada; el tercero es un objeto citable; el cuarto, una persona; el quinto, un producto de librería.

**Paso 3: asignar y justificar.** La tabla resultante:

| Objeto | Identificador | Valor ficticio | Razón | Estado |
| --- | --- | --- | --- | --- |
| Revista impresa | ISSN | 2999-1234 | Seriada en papel | A solicitar |
| Revista en línea | ISSN y ISSN-L | pendiente | Otro soporte, mismo título | A solicitar |
| Artículo | DOI | 10.0000/marea.2026.003.007 | Objeto citable | Sin registrar |
| Autora | ORCID | a confirmar con ella | Distinguir formas de firma | Pendiente |
| Volumen anual | ISBN | a tomar del bloque propio | Producto que se vende | Pendiente |

**Paso 4: detectar riesgos.** Sin agencia de registro, no se puede prometer DOI. Sin confirmación de Camila, no se publica su ORCID. El ISBN no sustituye al ISSN.

**Paso 5: definir comprobaciones.** ISSN con el centro nacional y dígito de control; DOI con una prueba de resolución; ORCID abriendo el perfil que indique la propia autora; ISBN con la hoja de la clase anterior.

### Caso 2: la mudanza de la web

Ficticio. La asociación cambia de proveedor. La dirección del artículo pasa de «/2026/3/ferreyra» a «/articulos/archivos-portuarios». Antes del cambio, el responsable descarga la lista de identificadores registrados y sus destinos. Después, actualiza los destinos en la agencia de registro y configura redirecciones desde las direcciones antiguas. Luego prueba cada DOI con un navegador sin sesión iniciada.

Antes: el DOI lleva a una página con error. Después: lleva al artículo en su nueva dirección, sin que nadie que lo haya citado deba cambiar nada.

Lo que aprende la junta: la migración de la web tiene una tarea de metadatos, con fecha y responsable, que debe estar en el plan antes de apagar el servidor viejo.

### Caso 3: un artículo que ya tenía identificador

Ficticio. Camila envía su artículo y menciona de pasada que «ya tiene un número» en el repositorio de su universidad. La editora de la revista, Norma Salas, no lo registra de inmediato.

**Paso 1: confirmar.** Abre el enlace que Camila le envía, comprueba título, autoría y fecha, y lee la nota de versión: «borrador anterior a la revisión».

**Paso 2: comparar contenidos.** La versión publicada reorganiza la introducción, corrige dos fechas y añade tres referencias. No es el mismo texto.

**Paso 3: decidir.** Norma registra un DOI nuevo para la versión publicada y declara en sus metadatos que existe una versión previa. Pide a la universidad que añada en su ficha la referencia a la publicada.

**Paso 4: escribir la nota.** En la hoja: «Versión publicada: DOI ficticio 10.0000/marea.2026.003.007. Versión previa en repositorio: identificador confirmado por la autora. Relación: la publicada corrige dos fechas».

**Paso 5: comprobar.** Ambos enlaces resuelven y cada página deja claro qué versión es. Antes de este procedimiento, habría existido la posibilidad de registrar un segundo identificador sin contar la historia, y las citas del borrador habrían quedado aisladas sin advertencia.

## Práctica

### Taller: asignar cinco identificadores

**Materiales.** Cinco objetos editoriales propios o inventados (por ejemplo, una revista, un artículo, un libro, una autora y un audiolibro), una hoja de cálculo, navegador para consultar fuentes oficiales.

**Tiempo.** Unos 75 minutos.

1. **Enumerar (10 min).** Describe cada objeto en una línea, sin mencionar números.
2. **Clasificar (10 min).** Responde qué tipo de cosa es cada uno.
3. **Investigar (25 min).** Consulta la página oficial de cada identificador candidato y anota quién lo asigna y si tiene coste, con la fecha de consulta.
4. **Tabla (20 min).** Completa identificador, razón, estado y forma de comprobarlo.
5. **Mantenimiento (10 min).** Añade responsable y fecha de revisión.

**Entregables.** `identificadores.md` con la tabla y `consultas.md` con las fuentes y fechas.

## Ejercicios

### 1. ¿Cuál va?

Asigna identificador a: un podcast grabado; una partitura impresa; un informe anual de una fundación que se publica cada año; una base de datos de fechas; una persona traductora que no investiga.

**Criterio de aceptación:** cada respuesta con razón y, si hay duda, qué preguntarías. **Solución comentada:** la partitura usa ISMN; el informe anual, si continúa, ISSN (y además ISBN si cada entrega se vende como libro); la base de datos, DOI si se publica como objeto citable; la traductora puede usar ORCID si lo desea o ISNI; el podcast no tiene identificador obligatorio y conviene verificar qué exige la plataforma.

### 2. Calcula un ISSN

Calcula el control de 2999-124? (ficticio).

**Criterio:** muestra los productos. **Solución:** 16, 63, 54, 45, 4, 6 y 8 suman 196; resto 9; 11 menos 9 es 2. El número es 2999-1242.

### 3. Dos soportes

Una revista tiene impresa y digital, y la ficha de la digital muestra el ISSN de la impresa. Explica el fallo y la corrección.

**Criterio:** distingue ISSN por soporte y ISSN-L. **Pista:** revisa cómo se declaran los dos en la ficha.

### 4. Enlace roto

Un DOI lleva a un error. Enumera tres causas posibles y cómo comprobar cada una.

**Criterio:** separa error de copia, dirección desactualizada y servidor caído. **Pista:** prueba la resolución en otro dispositivo antes de concluir.

### 5. Tres formas de firma

Escribe las tres formas de firma de una autora ficticia y cómo registrarías la relación sin imponer una en su portada.

**Criterio:** distingue forma de publicación, forma preferida e identificador. **Pista:** el identificador no cambia el nombre que aparece en la cubierta.

### 6. Traspaso de revista

La asociación traspasa *Marea Baja* a otra entidad. Redacta la lista de cinco cosas sobre identificadores que deben constar en el acuerdo.

**Criterio de aceptación:** incluye titularidad de los registros de DOI, ISSN, destinos web, acceso a cuentas y responsable de mantenimiento. **Pista:** piensa qué se perdería si la persona que tiene las contraseñas dejara la asociación mañana.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Un ISSN nuevo en cada número | Se confunde con el ISBN | El ISSN es del título; numerar los fascículos aparte |
| ISSN impreso en la ficha digital | No se sabe que hay dos soportes | Declarar ambos y el ISSN-L |
| DOI que lleva a página muerta | Nadie mantiene el destino | Responsable y revisión periódica; actualizar al migrar |
| Se presenta el DOI como aval de calidad | Se confunde identificar con evaluar | Explicar qué hace y no atribuirle méritos |
| ORCID copiado de un homónimo | Se busca por nombre | Pedir el número a la propia persona |
| Se inventa un número para que «quede completo» | Presión por llenar campos | Marcar pendiente o no aplica |

El más serio es el último, porque un número inventado puede corresponder a otra cosa y contaminar catálogos ajenos. Los demás se arreglan con información; este obliga a rastrear dónde se copió y avisar a cada receptor. Segundo en gravedad está el DOI sin mantenimiento, que rompe citas que ya no puedes corregir en los textos ajenos.

## Autoevaluación

**1. ¿En qué se diferencian identificar y localizar?**

<details><summary>Respuesta</summary>

Identificar es distinguir un objeto de otros; localizar es decir dónde obtenerlo. La localización puede cambiar sin que cambie la identidad.

</details>

**2. ¿Qué identifica el ISSN?**

<details><summary>Respuesta</summary>

Una publicación seriada como continuidad, en un soporte concreto; no un fascículo ni un artículo.

</details>

**3. ¿Para qué existe el ISSN-L?**

<details><summary>Respuesta</summary>

Para vincular las versiones en distintos soportes de un mismo título, que pueden tener ISSN propios.

</details>

**4. ¿Qué mantiene persistente a un DOI?**

<details><summary>Respuesta</summary>

Que quien lo registró actualice los datos y la dirección de destino y que la infraestructura de resolución siga disponible. El número por sí solo no basta.

</details>

**5. ¿Quién crea un ORCID y qué no garantiza?**

<details><summary>Respuesta</summary>

Lo crea la propia persona. No garantiza por sí mismo que los datos sean ciertos ni acredita calidad; la fiabilidad depende de lo que se confirme.

</details>

**6. ¿Qué identificador le pones a un volumen anual que se vende en librerías?**

<details><summary>Respuesta</summary>

Un ISBN como producto, sin perder la relación con el ISSN de la revista de la que recopila.

</details>

**7. ¿Cuándo es correcto no asignar ningún identificador?**

<details><summary>Respuesta</summary>

Cuando el objeto no se cita, vende ni conserva como entidad propia, o no encaja en un esquema oficial; en ese caso un identificador interno documentado puede bastar.

</details>

**8. ¿Qué pasa con un DOI si el contenido se retira?**

<details><summary>Respuesta</summary>

El nombre puede seguir existiendo y conviene que resuelva a una nota que explique la retirada, pero el contenido deja de estar disponible. La persistencia no asegura el acceso.

</details>

**9. ¿Qué haces si una versión previa de un artículo ya tiene identificador?**

<details><summary>Respuesta</summary>

Comparar contenidos. Si difieren, registrar la versión publicada como objeto distinto y declarar la relación; si son el mismo, no duplicar. En ambos casos, confirmar con quien tiene el registro previo.

</details>

**10. ¿Por qué un identificador es una responsabilidad heredable?**

<details><summary>Respuesta</summary>

Porque sobrevive a cargos y proveedores: alguien debe seguir manteniendo destinos y registros, y el acuerdo debe decir quién y con qué acceso.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| ISSN | International Standard Serial Number | Identificador de ocho caracteres para publicaciones seriadas. |
| ISSN-L | linking ISSN | ISSN que vincula las versiones de un título en distintos soportes. |
| DOI | Digital Object Identifier | Identificador persistente que se resuelve a una ubicación. |
| ORCID | Open Researcher and Contributor ID | Identificador de personas que investigan y contribuyen. |
| Resolución | resolution | Proceso que lleva de un identificador a su destino actual. |
| Persistencia | persistence | Continuidad de la referencia gracias a un mantenimiento sostenido. |
| Publicación seriada | serial publication | Publicación en entregas sucesivas sin final previsto. |
| Homonimia | name ambiguity | Coincidencia de nombres entre personas distintas. |

## Evidencia y criterio de aceptación

El artefacto es `identificadores.md`, una tabla que asigna identificador a cinco objetos editoriales con justificación.

Lista de verificación:

- Cinco objetos de naturaleza distinta.
- Cada fila con razón, estado y forma de comprobarlo.
- Al menos un caso de «no aplica» o pendiente, explicado.
- Los números ficticios están marcados.
- Las consultas a fuentes oficiales tienen fecha.
- Hay responsable de mantenimiento donde corresponde.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Elección | Se fuerza el ISBN en todo | Cada objeto con su identificador | Explica relaciones entre varios identificadores |
| Justificación | Sin razones | Razón por fila | Anota límites y casos grises |
| Mantenimiento | No se prevé | Responsable asignado | Plan ante migraciones y cambios de título |

## Límites

No cubre los procedimientos de registro ni las tarifas de cada agencia, que varían y conviene verificar. No explica cómo se obtiene indexación de una revista ni cómo funciona la citación en profundidad. El tratamiento de datos personales asociados a identificadores depende de la ley aplicable y esto no es asesoría legal.

Las convenciones de nombres cambian entre culturas y alfabetos; el control de autoridad se trata en otra clase. Si usas un asistente de IA, no aceptes un DOI, ISSN u ORCID que proponga sin abrirlo en la fuente: es un tipo de dato que los modelos inventan con facilidad. Declara el uso y no envíes datos personales a servicios externos sin autorización.

Sobre accesibilidad: una página de destino de un DOI debería ser legible con lectores de pantalla y sin depender de imágenes para los datos esenciales.

### ¿Puede un mismo trabajo tener ISBN y DOI?

Sí. Responden a preguntas distintas: el ISBN identifica el producto que se vende; el DOI, el objeto que se cita y se resuelve.

### ¿ORCID sustituye al nombre?

No. Acompaña al nombre y ayuda a reconocer a la misma persona entre formas distintas.

### ¿Qué hago si dos registros asignan identificadores distintos a la misma versión?

Primero confirma que de verdad es la misma versión comparando título, fecha y contenido. Si lo es, pide a quienes registraron que acuerden cuál se mantiene y que el otro remita al primero, según permitan las reglas de la agencia. No borres por tu cuenta nada que no sea tuyo, y deja anotada la decisión en la hoja para que nadie la repita más tarde. Mientras se resuelve, cita el que corresponda a la versión que realmente leíste y, si es relevante, menciona el otro.

## Fuentes

- International Organization for Standardization, ISO 3297, International Standard Serial Number (ISSN). Qué respalda: función y estructura del ISSN (sugerida, no consultada en esta versión).
- ISSN International Centre, manuales y documentación de la red ISSN. Qué respalda: asignación, ISSN-L y criterios sobre cambios de título (sugerida, no consultada en esta versión).
- DOI Foundation, *DOI Handbook*. Qué respalda: sintaxis, resolución y persistencia del DOI (sugerida, no consultada en esta versión).
- ORCID, documentación sobre la estructura del identificador ORCID. Qué respalda: formato de dieciséis caracteres y registro por la propia persona (sugerida, no consultada en esta versión).
- Crossref y DataCite, documentación de registro de DOI. Qué respalda: metadatos asociados y mantenimiento de destinos (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Esta clase se contrasta con ISBN: estructura, asignación y errores y prepara Datos de autoridad y control de nombres. La persistencia de enlaces reaparece en Persistencia de enlaces y URN, y la visibilidad de revistas, en Indexación y visibilidad de revistas, en bloques posteriores.

El siguiente paso es ISNI, GTIN y códigos de barras. Pasarás de identificar publicaciones y personas investigadoras a identidades públicas creativas y al número comercial que la caja registradora lee. Guarda tu tabla y añade los dos identificadores nuevos cuando los veas.

---

<div align="center">

**[← Clase 27.02](../../27/02/README.md) · [📘 Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 27.04 →](../../27/04/README.md)**

[⏮ Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [Bloque 28 ⏭](../../../partes/28-publicacion-cientifica-y-editorial-academica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
