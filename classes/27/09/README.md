<div align="center">

# 📗 Clase 27.09 — Dublin Core y esquemas simples

**Bloque 27 · Metadatos, identificadores y descubribilidad · clase 9 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 27.08](../../27/08/README.md) · [📘 Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 27.10 →](../../27/10/README.md)**

[⏮ Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [Bloque 28 ⏭](../../../partes/28-publicacion-cientifica-y-editorial-academica.md)

</div>

---

**Roles que más usan esta parte:** [Redactor/a y copywriter](../../../roles/redactor-copywriter.md) · [Indexador/a y documentalista](../../../roles/indexador-documentalista.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md) · [Especialista en metadatos e ONIX](../../../roles/especialista-metadatos-onix.md) · [Bibliotecario/a y catalogador/a](../../../roles/bibliotecario-catalogador.md)

## Antes de empezar

Has visto formatos ricos: ONIX con sus bloques y códigos, MARC con sus campos e indicadores y BIBFRAME con sus entidades enlazadas. Ahora cambias de escala. A veces no necesitas tanto: un archivo de folletos históricos, un repositorio de una universidad o la carpeta de imágenes de una editorial pueden describirse bien con un conjunto corto de campos. Esta clase enseña cuándo basta, y cuándo simplificar cuesta caro.

El caso conductor es inventado. Una asociación de vecinos conserva cuatrocientos folletos, carteles y boletines de un barrio portuario, escaneados sin orden. Norma Salas, voluntaria, quiere que cualquiera pueda encontrar «carteles de fiestas de los años setenta». No hay presupuesto para catalogación bibliotecaria completa. Además, Julia Sandoval quiere que los datos de *La sal de los tejados* puedan pasar de su ficha comercial a un repositorio sencillo.

Al terminar habrás construido una tabla de correspondencia entre campos Dublin Core y campos de una ficha ONIX, con las pérdidas anotadas, y descrito tres piezas de un archivo.

## Resultados de aprendizaje

Al terminar podrás:

1. Nombrar y explicar los quince elementos básicos de Dublin Core.
2. Distinguir un elemento básico de un término refinado.
3. Describir un documento sencillo con un esquema simple y coherente.
4. Construir un mapeo entre dos esquemas, clasificando cada correspondencia.
5. Identificar qué información se pierde o se deforma al simplificar.
6. Decidir cuándo un esquema simple es suficiente y cuándo no.
7. Mantener reglas de escritura de valores para que las descripciones sean comparables.

## Por qué importa

Un esquema demasiado rico que nadie puede rellenar acaba vacío. Uno demasiado pobre borra distinciones que alguien necesitará. Los elementos simples permiten que colecciones muy distintas intercambien descripciones: un archivo local y una biblioteca universitaria pueden compartir un mínimo común. Además, muchos archivos digitales y los paquetes de publicación usan este vocabulario, así que sus nombres aparecen en lugares inesperados.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Quince elementos | Campos generales, todos opcionales y repetibles | Permiten describir casi cualquier recurso |
| Refinamientos | Términos más precisos | Recuperan matices sin salir del vocabulario |
| Mapeo | Correspondencia entre esquemas | Permite convertir sabiendo qué se pierde |
| Reglas de valores | Formatos y vocabularios acordados | Hacen comparables las descripciones |
| Elección | Ajustar el esquema al uso | Evita complejidad inútil |

## La idea, paso a paso

### Qué es Dublin Core

El **Dublin Core** es un conjunto de elementos para describir recursos, promovido por la Dublin Core Metadata Initiative. Su núcleo, el *Dublin Core Metadata Element Set*, tiene quince elementos y está recogido también como norma internacional (ISO 15836-1). La idea de origen fue ofrecer un mínimo común, comprensible sin formación especializada, para que recursos muy diferentes se pudieran buscar juntos.

Tiene tres rasgos que explican su utilidad y sus límites: todos los elementos son **opcionales**, todos son **repetibles** y sus definiciones son **amplias**. Puedes poner dos autores repitiendo el campo; puedes no poner fecha si no la sabes; y «descripción» admite desde una frase hasta un resumen.

### Los quince elementos

- **Title** (título): el nombre del recurso.
- **Creator** (creador): quien tiene la responsabilidad principal de crearlo.
- **Subject** (tema): el asunto, preferiblemente con un vocabulario controlado.
- **Description** (descripción): un relato del contenido.
- **Publisher** (editor): quien lo pone a disposición.
- **Contributor** (colaborador): quien aporta algo sin ser el creador principal.
- **Date** (fecha): un momento o periodo relacionado con el recurso.
- **Type** (tipo): la naturaleza o género del contenido.
- **Format** (formato): el soporte, el tipo de archivo o las dimensiones.
- **Identifier** (identificador): una referencia inequívoca.
- **Source** (fuente): un recurso del que deriva el descrito.
- **Language** (lengua).
- **Relation** (relación): un recurso relacionado.
- **Coverage** (cobertura): ámbito espacial o temporal del contenido.
- **Rights** (derechos): información sobre derechos sobre el recurso.

No memorices las quince de golpe: agrúpalos por la pregunta que responden. **Quién** (creator, contributor, publisher), **qué** (title, subject, description, type), **cuándo y dónde** (date, coverage), **cómo es** (format, identifier, language) y **de dónde viene y qué puedo hacer** (source, relation, rights).

### Definiciones que se confunden

**Creator o contributor.** La primera es la responsabilidad principal; la segunda, aportaciones. Una autora es creadora; el ilustrador de un libro de texto puede ser colaborador; en un cómic, quizá ambos sean creadores. Decide con tu colección y escríbelo en una regla.

**Publisher o creator.** Quien publica un cartel de fiestas puede ser el ayuntamiento, mientras que la persona que lo diseñó es creadora. Si solo sabes quién lo publicó, no inventes un creador.

**Date.** La definición es amplia: puede ser creación, publicación o modificación. Si en tu archivo convive una fecha de un cartel con la fecha del escaneo, decide cuál va y dónde va la otra. Aquí los refinamientos ayudan.

**Source o relation.** La fuente es aquello de donde deriva el recurso: un escaneo tiene como fuente el original en papel. La relación es más general: un cartel relacionado con un programa de fiestas.

**Coverage o date.** La cobertura describe de qué lugar o época trata el contenido; la fecha, un momento del recurso mismo. Una novela escrita en 2026 ambientada en 1890 tiene fecha 2026 y cobertura temporal de finales del XIX.

**Type o format.** El tipo es la naturaleza (texto, imagen, sonido); el formato, el soporte o tipo de archivo (papel de cartel, imagen en un formato digital). Confundirlos hace inútiles los filtros.

### Refinar sin perder la sencillez

La iniciativa mantiene además los **DCMI Metadata Terms**, que incluyen los quince elementos y términos más precisos. Por ejemplo, para fecha hay términos que distinguen la creación y la emisión o publicación; para la cobertura, lugar y época; para la relación, «es parte de», «es versión de» o «sustituye a». El principio es que un término preciso puede entenderse como el general por quien no lo conozca: si algo dice «fecha de creación», otro sistema puede tratarlo como «fecha».

![Tres columnas que comparan Dublin Core simple, los términos calificados de DCMI y un esquema rico como ONIX o MARC](../../../assets/diagramas/clases/27-09-1.svg)

Las columnas muestran una escala de precisión y coste. La conclusión es que elegir es una decisión sobre qué errores quieres evitar y cuánto puedes mantener. Deja de valer si se piensa que solo hay tres puntos: muchos proyectos definen un **perfil de aplicación**, un conjunto propio de elementos con reglas, que toma del vocabulario lo que necesita.

### Cómo se escriben los valores

Un esquema simple no evita el desorden si cada persona escribe como quiere. Define reglas de casa:

- **Fechas** en formato año-mes-día cuando se conoce; si solo se conoce el año, solo el año; si es aproximada, una convención escrita.
- **Nombres** en una forma preferida, apellidos primero o como decidas, siempre igual.
- **Lenguas** con un código de lengua estándar.
- **Temas** tomados de una lista propia corta y documentada, o de un vocabulario externo.
- **Derechos** con una frase o enlace que diga qué se permite, y «no determinados» cuando no se sepan.

Sin estas reglas, «1975», «años 70» y «70s» no se agrupan.

### Un archivo de folletos

Norma describe un cartel así, con datos inventados:

```text
title: Fiestas del Muelle
creator: no identificado
publisher: Asociación de Vecinos del Muelle (ficticia)
date: 1976
type: imagen
format: cartel en papel; escaneo en imagen digital
subject: fiestas populares; barrio portuario
coverage: barrio del Muelle
language: spa
identifier: AVM-C-0142
source: original en papel, caja 3
rights: derechos no determinados
```

Cada línea responde una pregunta. Observa dos decisiones: «no identificado» no es un autor, sino una declaración de que no se sabe; y la identificación usa un código propio, que no se presenta como oficial. El campo de derechos, «no determinados», es honesto: no autoriza nada.

### El mapeo

Un **mapeo** (en inglés *crosswalk*) dice qué elemento de un esquema corresponde a cada campo de otro. No basta con emparejar nombres: hay que comparar definiciones.

![Secuencia de cinco pasos para construir una tabla de correspondencia entre campos Dublin Core y una ficha ONIX](../../../assets/diagramas/clases/27-09-2.svg)

El flujo termina en una prueba y en una lista de pérdidas. La conclusión es que un mapeo sin pruebas es una hipótesis. Deja de valer si se trata como permanente: cuando cambie el esquema o la práctica de captura, habrá que revisarlo.

Una tabla de correspondencia entre campos de Dublin Core y una ficha de tipo ONIX podría empezar así:

| Dublin Core | Campo de la ficha (ONIX) | Relación | Observación |
| --- | --- | --- | --- |
| title | Título y subtítulo | Más amplia | Se unen o se repite el campo |
| creator | Colaborador con función de autoría | Más amplia | Se pierde el código de función |
| contributor | Colaboradores con otras funciones | Más amplia | Se pierden funciones precisas |
| publisher | Editorial | Exacta en la práctica | Comprobar sello o entidad |
| date | Fecha de publicación | Más amplia | Indicar que es publicación |
| identifier | Identificador con su tipo | Más amplia | Conviene conservar el tipo |
| subject | Materias codificadas | Más amplia | Conservar esquema y código |
| description | Texto descriptivo | Más amplia | Se pierde tipo y audiencia |
| format | Forma del producto y detalle | Más amplia | No expresa medidas con unidad |
| language | Lengua del texto | Exacta | Usar código |
| rights | Derechos y restricciones | Más amplia | No expresa territorios con precisión |
| sin destino | Precio y disponibilidad | Sin equivalente | Quedan fuera del conjunto |

La columna de relación es la parte valiosa: avisa de que la mayoría de equivalencias son más amplias, es decir, que al pasar a Dublin Core se pierde detalle.

### Qué se pierde

![Cuatro cuadrantes que cruzan el valor de un dato con la facilidad de expresarlo en un esquema simple](../../../assets/diagramas/clases/27-09-3.svg)

El cuadro cruza dos preguntas: si el dato importa y si el esquema simple puede expresarlo. La conclusión es que la decisión difícil está en lo importante que no se puede expresar; ahí hay que guardar el dato en otra parte o usar otro esquema. No vale para asignar valores objetivos: qué es importante depende del uso.

El precio y la disponibilidad son el ejemplo claro: un repositorio de archivo no los necesita; una tienda, sí. La función exacta de cada colaborador, el tipo de un identificador o el código de una materia se diluyen. Cuando conviertas a Dublin Core, **no uses esa copia como fuente para volver a la riqueza original**. La conversión es de una sola dirección en términos de información: lo perdido no se recupera.

### Dónde aparece

Encontrarás elementos de Dublin Core en muchos repositorios; los protocolos de intercambio de repositorios, como OAI-PMH, piden como mínimo común una versión simple. Y los paquetes EPUB usan los elementos de este vocabulario, como el título, el identificador y la lengua, para describir el propio archivo, que verás en Metadatos en EPUB y PDF.

### Cuándo basta y cuándo no

Basta si: el objetivo es descubrir y entender un recurso; los usuarios son diversos; no hay transacciones ni ejemplares con condiciones; y el equipo tiene poco tiempo. No basta si: hay que vender, facturar o repartir derechos con precisión; hay que controlar autoridades a escala; o hay que describir muchas relaciones entre obras y ejemplares. En el primer caso, Norma acierta; para la venta de un libro, Julia necesita ONIX y solo puede usar Dublin Core como exportación secundaria.

### Perfiles de aplicación

Un **perfil de aplicación** escribe qué elementos usas, cuáles son obligatorios, qué formatos tienen los valores y qué significan en tu contexto. Para el archivo de folletos, Norma puede decidir que título, tipo, identificador y derechos sean obligatorios, que la fecha sea de creación del original y que temas vengan de una lista de veinte términos. Un perfil corto y escrito vale más que cien buenas intenciones.

### Repetir campos o juntar valores

Cuando un recurso tiene dos autoras, la forma correcta es repetir el elemento de creador, una vez por persona. Juntarlas en una sola línea, separadas por comas, parece más corto y destruye la información: un sistema no sabe si la coma separa dos personas o apellido y nombre. El mismo criterio vale para temas y lenguas. La repetición es una característica del conjunto, no una anomalía.

Hay un caso en que sí conviene juntar: cuando dos valores forman uno solo en tu práctica, como el título y el subtítulo que se presentan juntos. Incluso entonces, anota la regla en el perfil, porque otra persona puede preferir repetir el campo. Lo importante es que la decisión sea la misma en toda la colección.

### Identificadores dentro de un esquema simple

El elemento de identificador admite cualquier referencia, lo que obliga a decir de qué tipo es. Una convención habitual es anteponer un indicador al número, como la forma de URN para un ISBN que viste en el ejemplo, o usar la dirección completa de un DOI. Un número suelto es ambiguo: puede ser un ISBN, un número de inventario o un código interno. Si tu sistema permite añadir un atributo de tipo, úsalo; si no, codifica el tipo en el propio valor, con una regla escrita.

No confundas el identificador del recurso con el de su fuente. El escaneo de un cartel puede tener un identificador de archivo digital, mientras la fuente tiene el número de caja. Si se mezclan, nadie sabe cuál citar.

### Derechos: el campo más delicado

El elemento de derechos es pequeño y de consecuencias grandes. Lo que escribes ahí lo leerá alguien que quiere reproducir el material. Tres reglas prudentes. Primera, no afirmes que algo es de dominio público si no lo has comprobado; las reglas sobre plazos dependen de la ley aplicable y de datos de la autoría que quizá no tengas. Segunda, distingue quién tiene el objeto de quién tiene los derechos: una asociación puede conservar un cartel sin poder autorizar su reproducción. Tercera, di cómo pedir permiso si no se conceden usos de antemano. «Derechos no determinados; consultar a la asociación» es más útil que un silencio.

Cuando el derecho está definido por una licencia, declara cuál es y, si tiene una dirección oficial, inclúyela. Las licencias cambian de versión y la frase «licencia libre» no dice nada comprobable.

### Cobertura y materia: dos maneras de decir «de qué»

La materia dice el asunto; la cobertura acota el lugar o el tiempo. Un folleto sobre huelgas del puerto puede tener como materia «movimientos laborales» y como cobertura el barrio y la década. Separarlas permite buscar «todo lo del barrio en los ochenta», sin depender de que alguien haya escrito esa frase en la materia. Si mezclas ambas en un solo campo de texto libre, pierdes esa posibilidad.

La cobertura geográfica conviene escribirla con una forma constante: el nombre del barrio, no siete maneras de referirse a él. Si usas topónimos antiguos, anota la forma actual también cuando ayude a encontrar.

### Intercambiar registros con otros

Cuando otro archivo recibe tus descripciones, no conoce tus convenciones. Acompaña el envío con una nota que diga qué elementos usas, qué formato tienen las fechas, de qué lista salen los temas y qué significa «no determinado». Sin esa nota, el receptor puede mezclar tus fechas de creación con las de publicación de otro, o tratar tus códigos propios como si fueran oficiales.

Algunas plataformas de recolección piden la versión simple y luego muestran solo parte de los campos. Comprueba cómo se ve un registro tuyo al llegar, porque la interfaz receptora puede fundir elementos o cortar descripciones largas. El principio de comprobar lo publicado, que viste con ONIX, vale igual aquí.

### Errores que nacen al exportar

Una exportación automática suele arrastrar valores de la herramienta que escaneó o maquetó: el nombre de la usuaria del equipo como creadora, el título «documento sin nombre», la fecha del archivo como fecha de la obra. Revisa una muestra después de cada exportación y antes de publicar. Si el programa rellena algo por defecto, anula ese relleno o sustitúyelo con un proceso de limpieza. Una sola regla de revisión de diez registros al azar detecta casi siempre este tipo de arrastre.

### Elegir sin dogmas

La elección de esquema depende de tres preguntas: quién va a buscar, qué va a hacer con lo que encuentre y quién va a mantener las descripciones. Si la respuesta a la primera es «vecinos que recuerdan fiestas», y a la tercera «una voluntaria los sábados», el conjunto simple con un perfil corto es adecuado. Si el archivo crece y entra en un catálogo académico, habrá que migrar a un esquema más rico, y esa migración será fácil si desde el principio anotaste identificadores, separaste creación de digitalización y distinguiste lo sabido de lo deducido. La sencillez bien hecha no cierra puertas.

### Una revisión de calidad para un archivo pequeño

Cada cierto número de registros, por ejemplo cada cincuenta, revisa diez al azar con una lista corta: ¿tiene título informativo o solo el nombre del archivo?, ¿está declarado lo desconocido como desconocido?, ¿la fecha sigue la regla?, ¿los temas salen de la lista?, ¿los derechos dicen algo comprobable?, ¿hay un identificador único? Anota los fallos por tipo y ajusta la regla que los provoca. Este hábito de muestrear se desarrolla con más método en Calidad de metadatos y auditoría.

### Cómo decidir qué va en título cuando no hay título

Muchos objetos de un archivo no tienen un título propio: una fotografía, una circular, una etiqueta. No dejes el campo vacío ni lo rellenes con el nombre del archivo. Escribe un título descriptivo que diga qué se ve, y marca que lo pusiste tú, con una convención acordada, como encerrarlo entre corchetes. Así, quien lo lea sabe que no es una transcripción. Un título descriptivo útil nombra el objeto, el asunto y, si lo sabes, el lugar o la época: «[Cartel de fiestas del barrio del Muelle]» dice mucho más que «imagen 37».

Evita adjetivos de juicio y suposiciones. «Hermosa foto de los pescadores» añade una opinión y, quizá, una identificación que no has comprobado. Si no sabes si son pescadores, describe lo que se ve: personas junto a barcas en un muelle. Este cuidado es especialmente importante cuando hay personas reconocibles.

### Lo que los quince elementos no pueden contar

Un registro simple no dice en qué estado está el objeto, quién lo donó, por qué se conservó ni si hay restricciones de consulta más allá de los derechos. Un archivo puede necesitar esos datos para su gestión y guardarlos aparte, en una hoja interna. No los fuerces en la descripción con frases largas que nadie podrá filtrar. Define qué datos son públicos y cuáles de uso interno antes de empezar, porque mezclarlos puede exponer el nombre de quien donó algo sin que lo quisiera.

### De la descripción a la búsqueda

Una descripción sirve si permite contestar búsquedas reales. Escribe cinco preguntas que harían las personas usuarias, como «carteles de fiestas de los setenta» o «boletines donde se mencione el puerto», y comprueba qué campos las responden. Si la primera pregunta depende de fecha y tema, ambos deben estar y seguir reglas. Si la segunda depende del contenido de la descripción, decide qué nombres y lugares conviene mencionar en ella. Diseñar los campos desde las preguntas es más eficaz que rellenar todos los disponibles.

### El mapeo como documento que se comparte

Guarda la tabla de correspondencia junto con la versión de los esquemas, la fecha y quién la hizo. Cuando alguien la reutilice, sabrá qué decisiones tomaste y por qué. Si aparece un caso nuevo que no encaja, no improvises en el archivo exportado: añade una fila a la tabla y explica la regla. Así el mapeo mejora con el uso en lugar de fragmentarse en soluciones locales que nadie puede reconstruir.

Un mapeo bien documentado también sirve para medir pérdidas. Si de doce campos de la ficha comercial, cuatro quedan sin destino y tres se vuelven más amplios, quien pide la exportación sabe qué esperar y puede decidir si necesita otro formato.

### Una historia corta de por qué existe un conjunto mínimo

Antes de que existiera un vocabulario común, cada archivo describía sus piezas con sus propios campos. Para buscar en varios a la vez había que aprender las costumbres de cada uno. El conjunto de quince elementos propone un punto de encuentro: no pide que todos describan con la misma riqueza, solo que, cuando se intercambie, haya al menos estas preguntas comunes. Por eso las definiciones son anchas. La anchura es un precio deliberado para que un museo, una biblioteca y una asociación puedan entenderse sin un tratado de correspondencia para cada par.

Entender esta intención ayuda a no pedirle lo que no ofrece. Nadie prometió que dos archivos que usan Dublin Core tengan descripciones comparables: la comparabilidad depende de que acuerden reglas de valores, vocabularios de temas y el significado local de cada elemento. El nombre del campo coincide; el contenido puede no hacerlo.

### Cuando varios archivos quieren compartir

Si la asociación de vecinos y otra entidad quieren una búsqueda conjunta, lo primero es comparar sus perfiles. ¿La fecha es de creación en ambos? ¿Los temas salen de listas distintas que se pueden relacionar? ¿Los derechos se escriben de forma que otro entienda? Después se acuerda un perfil común mínimo y se conservan los campos locales aparte. Probar con veinte registros de cada lado revela casi todos los desacuerdos antes de integrar miles.

El resultado suele ser que la mayor parte del trabajo no está en el vocabulario, sino en limpiar valores y en decidir qué significa cada campo. Planifícalo así desde el principio y no prometas plazos basados solo en convertir archivos.

### Cómo presentar el resultado a quien no sabe de metadatos

Cuando enseñes el archivo descrito, no empieces por la tabla de campos. Muestra una búsqueda que antes no se podía hacer y que ahora funciona, como los carteles de fiestas de una década. Después enseña la ficha de un recurso y explica en dos frases por qué se distingue lo que se sabe de lo que se dedujo. Esa claridad facilita que vecinos que reconocen personas o lugares aporten correcciones, y ofrece una vía ordenada para recibirlas sin reescribir nada a ciegas. Anota quién aporta cada corrección y con qué base, del mismo modo que anotas la procedencia del resto.

### Aportaciones de la comunidad

En archivos como el de Norma, una vecina puede reconocer en una foto a alguien, o decir que un cartel es de otro año. Esas aportaciones valen mucho, pero entran como afirmaciones de una fuente, no como hechos comprobados. Regístralas con quién las aporta, cuándo y con qué base, y decide si pasan a la descripción pública o quedan en una nota de trabajo hasta contrastarlas. Cuando se trate de identificar personas reconocibles, sé especialmente prudente: publicar un nombre junto a una imagen puede afectar a alguien que no ha dado su consentimiento, y las reglas dependen de la ley aplicable.

Un formulario sencillo con tres campos, qué corregirías, por qué lo sabes y cómo podemos contactarte si hace falta, ordena las aportaciones y evita que se pierdan en una conversación. Revisa la cola con un ritmo fijo, por ejemplo una vez al mes, y responde a quien aportó, aunque sea para decir que aún no se ha podido contrastar. Esa respuesta mantiene la confianza y anima a otras personas a sumar datos. Con el tiempo, el archivo crece en detalle sin perder la distinción entre lo comprobado y lo recordado, y cualquiera puede ver de dónde salió cada afirmación. Ese es, al fin, el propósito de describir bien: que otros puedan confiar, comprobar y continuar el trabajo cuando tú ya no estés para explicarlo. Una descripción corta y honesta, hecha hoy con reglas claras, vale más que una ficha extensa que nadie sabe interpretar. Si algo no lo sabes, dilo así y deja la puerta abierta para que otra persona lo complete.

## Ejemplo guiado

### Caso 1: de la ficha comercial al repositorio

Los datos son ficticios.

**Paso 1: origen.** Julia tiene la ficha ONIX de la novela: título, subtítulo, autora con función, traductora ausente, editorial, fecha de publicación, ISBN con tipo, materia Thema FV, descripción, forma BC, precio 18 euros.

**Paso 2: destino.** El repositorio admite los quince elementos.

**Paso 3: mapeo y transformación.** El título y subtítulo se unen con dos puntos. La autora va a creator. La fecha pasa al formato año-mes-día. El ISBN va a identifier con el prefijo «urn:isbn:» para que no se confunda con otro número. La materia va a subject como texto «ficción histórica» y el código se conserva entre paréntesis. El precio no se traslada.

**Antes y después.**

```text
Antes (ficha):   ProductIDType 15 / 9788400990015
Después (DC):    identifier: urn:isbn:9788400990015
```

**Paso 4: probar.** Julia intenta reconstruir la ficha desde el registro simple: faltan precio, función de la autora, código de materia separado y territorio. Lo anota.

**Paso 5: documentar la pérdida** en una nota de dos líneas que acompañe la exportación.

### Caso 2: un folleto sin fecha

Un folleto no tiene fecha impresa. Norma sabe, por una foto de la caja, que es posterior a 1980. Escribe «date: 1980 o posterior (deducido del archivo)» según la regla que acordó. No escribe «1980» a secas, porque sería presentar una deducción como dato.

### Caso 3: una exportación contaminada

Ficticio. Norma exporta cien descripciones y ve que treinta tienen como creador «equipo-escaner». El programa de captura escribía el nombre de la sesión en ese campo.

**Análisis.** No es un error de criterio de la voluntaria, sino un valor por defecto. Si se publica, los buscadores del archivo mostrarán una «autora» inexistente.

**Corrección.** Borra el valor en los registros afectados, ajusta el programa para dejar vacío el campo y añade a su lista de revisión una comprobación de creadores repetidos en masa.

**Antes y después.** Antes: treinta carteles atribuidos a un equipo. Después: creador «no identificado» donde no se sabe y la herramienta corregida.

## Práctica

### Taller: mapeo y tres piezas

**Materiales.** Tres documentos o imágenes propios, una ficha de libro (puede ser ficticia), una hoja de cálculo.

**Tiempo.** Unos 90 minutos.

1. **Perfil (15 min).** Decide elementos obligatorios y reglas de valores.
2. **Describir (30 min).** Rellena los tres recursos.
3. **Mapeo (30 min).** Tabla de correspondencia entre Dublin Core y ONIX con relación y transformación.
4. **Prueba (10 min).** Intenta reconstruir la ficha original desde la versión simple.
5. **Pérdidas (5 min).** Escríbelas.

**Entregables.** `tabla-mapeo.md`, `tres-recursos.md` y `perfil.md`.

## Ejercicios

### 1. Elemento correcto

Di el elemento: un sello que publica un boletín; un fotógrafo de las imágenes del boletín; la época que trata; el archivo del que viene un escaneo.

**Criterio de aceptación:** publisher, contributor o creator con razón, coverage y source. **Pista:** separa quién publica de quién crea.

### 2. Reglas de fecha

Escribe reglas para fecha exacta, solo año, aproximada y desconocida.

**Criterio:** otra persona las aplica sin preguntar. **Pista:** evita «aproximadamente» sin formato.

### 3. Relación del mapeo

Clasifica la relación entre `creator` y un colaborador ONIX con función de traducción.

**Criterio:** justifica. **Solución comentada:** la traducción no es responsabilidad principal; va a contributor y el mapeo desde ONIX al conjunto pierde la función.

### 4. Ida y vuelta

Convierte un registro a Dublin Core y vuelve. Cuenta lo que falta.

**Criterio:** lista de al menos cuatro datos perdidos con razón.

### 5. Perfil

Diseña un perfil de cinco elementos obligatorios para fotografías de un archivo familiar.

**Criterio:** incluye derechos y una regla sobre personas vivas. **Pista:** los nombres de personas en fotos pueden requerir consentimiento según la ley aplicable.

### 6. ¿Basta?

Decide para: catálogo de una librería, archivo de una asociación, repositorio de tesis.

**Criterio:** razona con usos y riesgos.

### 7. Revisión de una muestra

Se te dan cinco registros con un título que es un nombre de archivo, una fecha en tres formatos, dos derechos contradictorios. Propón correcciones.

**Criterio de aceptación:** cada fallo con su regla. **Pista:** corrige la regla además del registro.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Creador inventado para no dejar vacío | Presión por completar | Declarar no identificado |
| Fecha del escaneo como fecha de la obra | Se toma el dato del archivo | Separar creación y digitalización |
| Tema escrito de cinco formas | No hay lista | Vocabulario corto documentado |
| Creer que la conversión es reversible | No se anotan pérdidas | Conservar la ficha rica como origen |
| «Derechos libres» sin saberlo | Se quiere facilitar el uso | Declarar no determinados y averiguar |
| Type y format intercambiados | Definiciones confusas | Naturaleza frente a soporte |

El error más peligroso es declarar derechos que no se conocen, porque invita a reutilizar. El más común es la falta de reglas de valores, que deja un archivo lleno de datos que no se pueden agrupar.

## Autoevaluación

**1. ¿Cuántos elementos básicos tiene Dublin Core y son obligatorios?**

<details><summary>Respuesta</summary>

Quince. Todos son opcionales y repetibles en el conjunto básico, aunque un perfil propio puede exigir algunos.

</details>

**2. ¿Qué diferencia cobertura y fecha?**

<details><summary>Respuesta</summary>

La cobertura es el lugar o época de que trata el contenido; la fecha, un momento del recurso mismo.

</details>

**3. ¿Por qué un mapeo clasifica la relación?**

<details><summary>Respuesta</summary>

Para avisar cuándo se pierde precisión o no hay destino.

</details>

**4. ¿Se recupera lo perdido al volver a convertir?**

<details><summary>Respuesta</summary>

No, por eso se conserva la versión rica como origen.

</details>

**5. ¿Cómo indicar un dato deducido?**

<details><summary>Respuesta</summary>

Con una convención que diga que es deducido o aproximado, sin presentarlo como leído.

</details>

**6. ¿Para qué un perfil de aplicación?**

<details><summary>Respuesta</summary>

Para fijar elementos, obligatoriedad y reglas de valores y que distintas personas describan igual.

</details>

**7. ¿Cuándo no basta el conjunto simple?**

<details><summary>Respuesta</summary>

Cuando hay transacciones, derechos precisos, control de autoridades a escala o relaciones complejas.

</details>

**8. ¿Qué va en `source` de un escaneo?**

<details><summary>Respuesta</summary>

El original del que procede, para no confundirlo con la copia digital.

</details>

**9. ¿Por qué repetir el elemento de creador en lugar de juntar nombres?**

<details><summary>Respuesta</summary>

Porque una coma en una sola línea es ambigua y los sistemas tratan la cadena como una persona. La repetición conserva cada responsable.

</details>

**10. ¿Qué escribir en derechos cuando no se sabe?**

<details><summary>Respuesta</summary>

Que no están determinados y cómo consultar; nunca una libertad no comprobada.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Dublin Core | Dublin Core | Conjunto de elementos de descripción de recursos. |
| Elemento | element | Campo definido del esquema. |
| Término refinado | refined term | Término más preciso que amplía el conjunto básico. |
| Perfil de aplicación | application profile | Selección de elementos con reglas propias. |
| Mapeo | crosswalk | Correspondencia entre campos de dos esquemas. |
| Vocabulario controlado | controlled vocabulary | Lista cerrada de valores permitidos. |
| Recurso | resource | Cosa descrita: documento, imagen, obra. |
| Interoperabilidad | interoperability | Capacidad de intercambiar y entender datos entre sistemas. |

## Evidencia y criterio de aceptación

El artefacto es una tabla de correspondencia entre campos Dublin Core y campos de una ficha ONIX, con tres recursos descritos.

Lista de verificación:

- Los quince elementos considerados (usados o descartados con razón).
- Cada correspondencia con tipo de relación.
- Pérdidas anotadas.
- Reglas de valores escritas.
- Sin creadores o derechos inventados.
- Datos ficticios marcados.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Mapeo | Solo nombres | Definiciones y relación | Transformación y prueba de ida y vuelta |
| Reglas | Ninguna | Fechas y nombres | Perfil completo y repetible |
| Honestidad | Rellena sin saber | Marca desconocidos | Distingue deducido de observado |

## Límites

No cubre la totalidad de los términos DCMI ni los protocolos de intercambio; consulta la documentación vigente. Los ejemplos están simplificados. Los derechos y la publicación de datos personales dependen de la ley aplicable; no es asesoría legal. Un archivo local puede requerir normas de archivística además de este vocabulario.

Si usas IA para describir imágenes o folletos, revisa cada valor: puede inventar fechas, lugares y nombres con aspecto verosímil. Declara su uso. Al publicar imágenes, añade textos alternativos cuando puedas, porque el campo de descripción del registro no sustituye al texto alternativo de la imagen.

### ¿Puedo añadir campos propios?

Sí, en un perfil o en un esquema local, siempre que los definas y no los presentes como parte del conjunto oficial.

### ¿Dublin Core sirve para vender un libro?

No por sí solo: le faltan precio, disponibilidad y condiciones. Sirve como descripción de apoyo.

### ¿Cómo describo un recurso con varias partes, como una carpeta de carteles?

Decide primero la unidad de descripción: la carpeta entera o cada cartel. Si las personas buscarán piezas sueltas, describe cada una y relaciónala con la carpeta mediante un elemento de relación o su versión refinada de «es parte de». Si solo se consulta el conjunto, describe la carpeta con su alcance temporal y una descripción que mencione los asuntos principales. Puedes empezar por el conjunto y bajar a las piezas cuando haya recursos, y dejar escrito qué nivel está descrito para que nadie crea que la falta de registros individuales significa que no existen las piezas.

Si eliges describir ambos niveles, usa identificadores que permitan reconocer la relación a simple vista, como una misma raíz para la carpeta y sus piezas, y no dupliques en cada pieza lo que ya dice el conjunto, salvo lo necesario para que un resultado aislado se entienda.

### ¿Qué hago si dos personas describen la misma pieza de forma distinta?

Compara las dos descripciones campo por campo y busca de dónde vienen las diferencias. Si una usa la fecha del escaneo y otra la del original, falta una regla; escríbela. Si discrepan en el tema, mirad la lista de temas y quizá añadid una definición a los términos que se confunden. Si discrepan en el título descriptivo, acordad una forma de construirlo. Registrad la decisión en el perfil para que la tercera persona no vuelva a empezar la discusión. No elijáis por jerarquía ni por quien llegó antes: elegid por la regla que mejor responde a las búsquedas previstas y dejad por escrito el motivo, con la fecha y el nombre de quien lo decidió, para revisarlo si cambia el uso.

## Fuentes

- Dublin Core Metadata Initiative, *Dublin Core Metadata Element Set*, versión 1.1. Qué respalda: los quince elementos y sus definiciones (sugerida, no consultada en esta versión).
- Dublin Core Metadata Initiative, *DCMI Metadata Terms*. Qué respalda: términos refinados (sugerida, no consultada en esta versión).
- International Organization for Standardization, ISO 15836-1, elementos básicos del conjunto Dublin Core. Qué respalda: su reconocimiento como norma (sugerida, no consultada en esta versión).
- Open Archives Initiative, *Protocol for Metadata Harvesting*. Qué respalda: el uso de una versión simple como mínimo común (sugerida, no consultada en esta versión).
- W3C, EPUB 3, especificación del documento de paquete. Qué respalda: el uso de elementos de este vocabulario en el paquete (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Se une con BIBFRAME y datos enlazados y con Metadatos en EPUB y PDF. Aplica el mismo criterio de mapeo que verás en Metadatos para plataformas de autopublicación.

El siguiente paso es Palabras clave y categorías en tiendas. Dejas los esquemas formales y pasas a las palabras que la gente usa para buscar, con las reglas que cada tienda impone.

---

<div align="center">

**[← Clase 27.08](../../27/08/README.md) · [📘 Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 27.10 →](../../27/10/README.md)**

[⏮ Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [Bloque 28 ⏭](../../../partes/28-publicacion-cientifica-y-editorial-academica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
