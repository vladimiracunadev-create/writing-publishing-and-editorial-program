<div align="center">

# 📗 Clase 26.07 — Validación con EPUBCheck

**Bloque 26 · Digital publishing, EPUB y accesibilidad · clase 7 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 26.06](../../26/06/README.md) · [📘 Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.08 →](../../26/08/README.md)**

[⏮ Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [Bloque 27 ⏭](../../../partes/27-metadatos-identificadores-y-descubribilidad.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md) · [Especialista en accesibilidad editorial](../../../roles/especialista-accesibilidad.md) · [Especialista en metadatos e ONIX](../../../roles/especialista-metadatos-onix.md) · [Archivista y especialista en preservación digital](../../../roles/archivista-preservacion-digital.md)

## Antes de empezar

Has abierto un EPUB en EPUB: estructura y paquete, has declarado recursos en Imágenes, fuentes y multimedia en EPUB y has construido la navegación en Navegación, tabla de contenido y landmarks. Ahora vas a comprobar si todo eso cumple la especificación. La herramienta de referencia es **EPUBCheck**, que mantiene la comunidad del W3C. A la fecha de esta clase, la versión más reciente publicada es la 5.4.0; comprueba siempre cuál es la actual.

El caso es inventado. Javier Torres entrega a la editorial el EPUB del ensayo *La memoria del barrio*, de Andrés Ortega, autor ficticio. «Se abre sin problema en mi aplicación», dice. La tienda lo rechaza con un mensaje poco útil: «el archivo no supera la validación». Lucía Ferrer, editora, tiene que averiguar qué pasa sin perder una semana.

Vas a producir `informe-epubcheck.md`, con los errores clasificados, las correcciones aplicadas y una segunda validación, junto con los dos informes originales. Usa un libro propio o de libre uso y trabaja sobre copias.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Ejecutar EPUBCheck sobre un archivo y guardar el informe.
2. Leer un mensaje identificando gravedad, código, archivo y ubicación.
3. Distinguir problemas que impiden publicar de avisos que conviene valorar.
4. Encontrar la causa común de muchos mensajes repetidos y corregirla en el origen.
5. Explicar qué no comprueba la validación y complementarla con lectura en aparatos.
6. Registrar el proceso de forma que otra persona pueda repetirlo.

## Por qué importa

Un programa de lectura puede perdonar muchas cosas; una tienda, una biblioteca o un distribuidor pueden no hacerlo. La validación es el control que separa «en mi computadora funciona» de «cumple el formato acordado». Sin ella, los errores aparecen cuando ya hay un plazo encima y quien tiene que resolverlos no sabe por dónde empezar.

Además ahorra tiempo. Un mensaje señala un archivo y una línea, que es mucho más que «no se ve bien». Quien sabe leer el informe corrige la causa; quien no, cambia cosas al azar y a veces añade problemas nuevos.

Hay un límite que conviene tener presente desde el principio, para no prometer de más: un libro puede pasar la validación y ser ilegible, incómodo o inaccesible. La herramienta comprueba reglas, no experiencia.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Validación | Comparar el archivo con las reglas del formato | Detecta fallos antes de publicar |
| Gravedad | Cada mensaje tiene un nivel | Decide qué se arregla primero |
| Código de mensaje | Identificador estable del tipo de problema | Permite buscar y documentar |
| Ubicación | Archivo, línea y columna | Acota la búsqueda |
| Segunda validación | Repetir tras cada cambio | Confirma la corrección y detecta regresiones |

## La idea, paso a paso

### Qué hace un validador

Un **validador** compara un archivo con un conjunto de reglas y reporta cada incumplimiento que sabe detectar. En el caso del EPUB comprueba el contenedor, el documento del paquete, el manifiesto y el spine, la sintaxis de los documentos de contenido y de la navegación, las referencias entre archivos, los tipos declarados y muchas otras cosas.

Lo que no hace es leer el libro. No sabe si una frase está mal, si un capítulo está en el orden equivocado, si un texto alternativo describe otra imagen o si el estilo deja la letra invisible sobre fondo negro. Un validador que no reporta errores dice una cosa precisa: no encontró incumplimientos de las reglas que comprueba. Nada más.

Este matiz es útil para escribir informes. «El archivo pasó EPUBCheck 5.4.0 sin errores ni avisos» es una afirmación verificable. «El archivo está perfecto» no lo es.

### Cómo se ejecuta

EPUBCheck es un programa que se ejecuta desde la línea de órdenes y necesita un entorno de Java. Se descarga del sitio oficial del proyecto. Con la versión en archivo comprimido, la orden básica es:

```bash
java -jar epubcheck.jar memoria-barrio.epub
```

Si tu distribución instala una orden propia, basta `epubcheck memoria-barrio.epub`. Para guardar un informe en un formato que puedas archivar, puedes pedir salida en JSON o en XML:

```bash
java -jar epubcheck.jar memoria-barrio.epub --json informe.json
java -jar epubcheck.jar memoria-barrio.epub --out informe.xml
```

Puedes también validar una carpeta descomprimida, lo que ahorra pasos mientras corriges:

```bash
java -jar epubcheck.jar carpeta-del-libro -mode exp
```

Varias aplicaciones de edición incorporan EPUBCheck o un comprobador propio, y existen servicios en línea. Las aplicaciones son cómodas, pero mira qué versión usan, porque puede estar atrasada. Con los servicios en línea, piensa antes de subir un libro inédito a un sitio de terceros: estás enviando la obra completa fuera de tu control.

La herramienta devuelve un código de salida que un programa puede leer: distingue si hubo errores. Con la opción de fallar ante avisos, también los avisos cuentan. Esto permite automatizar la comprobación en una cadena de producción, aunque no sustituye la lectura humana.

### Leer un mensaje

Un mensaje típico, con datos ficticios, se parece a esto:

```text
ERROR(RSC-005): memoria.epub/OEBPS/cap02.xhtml(14,22): Error while
parsing file: Duplicate ID "nota1"
```

Se lee por partes. `ERROR` es la **gravedad**. `RSC-005` es el **código**, que identifica el tipo de problema y sirve para buscarlo. A continuación viene el **archivo** dentro del paquete y, entre paréntesis, **línea y columna**. Al final, la **descripción**. En este ejemplo, hay dos elementos con el identificador `nota1` en el capítulo dos.

La línea y la columna señalan dónde la herramienta notó el problema, que no siempre es donde está la causa. Un elemento sin cerrar puede detectarse muchas líneas después, cuando la estructura ya no cuadra. Si en la línea indicada no ves nada raro, mira hacia arriba.

Los códigos se agrupan por familias según la zona del libro: algunos refieren al paquete, otros a los recursos, a los documentos de contenido o al estilo. No necesitas memorizarlos. Necesitas copiarlos en tu registro y buscarlos cuando el texto no sea claro.

### Los niveles de gravedad

La herramienta distingue varios niveles. Un **fatal** impide analizar parte o todo el archivo: por ejemplo, un XML tan mal formado que no se puede leer. Un **error** incumple una regla obligatoria. Un **aviso** señala algo que puede causar problemas o que la especificación desaconseja. Los niveles informativos y de uso aportan datos sin indicar necesariamente un fallo.

La distinción práctica es esta: los fatales y errores se corrigen antes de publicar. Los avisos se valoran uno por uno. Algunos anuncian un fallo real en ciertos aparatos; otros son tolerables. Lo que no se hace es ignorarlos sin leerlos ni declarar el libro «sin problemas» cuando los hay.

Ten presente que la herramienta evoluciona. Una versión nueva puede convertir un aviso antiguo en error o añadir comprobaciones. Por eso un libro que pasaba hace un año puede no pasar hoy, sin que nadie lo haya tocado. Anota la versión en tu informe.

![Ciclo de cinco pasos para validar un EPUB, leer el informe, clasificar, corregir la causa y volver a validar](../../../assets/diagramas/clases/26-07-1.svg)

El ciclo describe el trabajo como repetición, no como un examen único. La conclusión es que cada corrección termina en una nueva validación, porque un arreglo puede descubrir fallos que estaban ocultos o crear otros. Deja de valer si se entiende como que basta llegar a cero errores: después del cero quedan las pruebas en aparatos.

### Errores frecuentes y su causa

Algunas familias de mensajes aparecen una y otra vez. Conocer su origen acorta el diagnóstico.

**Identificadores duplicados.** Dos elementos del mismo documento con el mismo `id`. Suele venir de copiar y pegar un bloque, por ejemplo una nota o un encabezado.

**Referencias a recursos inexistentes.** Un enlace o una imagen apunta a un archivo que no está, o la ruta difiere en mayúsculas. Ocurre tras renombrar o mover.

**Archivo presente y no declarado, o declarado y ausente.** El manifiesto y la carpeta no coinciden. Sobran restos o faltan líneas.

**XML mal formado.** Etiquetas sin cerrar, atributos sin comillas, un signo «&» sin codificar, o entidades propias de HTML que en XML no existen, como `&nbsp;`. Para un espacio de no separación se usa su referencia numérica.

**Metadatos ausentes o mal escritos.** Falta el idioma, la fecha de modificación o el identificador, o el formato de la fecha no es el pedido.

**Problemas de paquete ZIP.** El archivo `mimetype` no va primero, está comprimido o tiene contenido distinto.

**Navegación inválida.** Falta la tabla de contenido, o la lista no respeta la forma esperada.

**Contenido obsoleto o no permitido.** Etiquetas o atributos de versiones antiguas de HTML que la especificación no admite.

Ante un mensaje que no entiendes, haz tres cosas en orden: localiza la línea, busca el código en la documentación del proyecto y, si todavía no está claro, reduce el problema: copia el libro, borra la mitad de los capítulos y vuelve a validar. Si el error desaparece, está en la mitad eliminada. Es el método más simple y eficaz.

### Cuatro errores de sintaxis, de cerca

Como los documentos de contenido son XML, la sintaxis estricta es la primera fuente de fatales. Verla con ejemplos evita muchos sustos.

El primero es el **elemento sin cerrar**. En HTML de la web, un navegador perdona un párrafo sin cierre; en XHTML no:

```xml
<p>Aquí empieza la cita
<blockquote><p>texto citado</p></blockquote>
```

El primer párrafo nunca se cierra y la estructura queda torcida. El mensaje suele apuntar más abajo, cuando aparece un cierre que no corresponde.

El segundo es el **anidamiento cruzado**, como `<em><strong>texto</em></strong>`. Cada elemento debe cerrarse en orden inverso al que se abrió.

El tercero es el **atributo sin comillas**, como `class=nota`, que en XML no vale.

El cuarto es la **entidad desconocida**. XML solo trae de fábrica unas pocas, para el signo «&», los signos de menor y mayor y las comillas. Las entidades con nombre que se usan en la web, como la del espacio de no separación, fallan si no se declaran. Usa el carácter directamente en un archivo UTF-8 o su referencia numérica, `&#160;`.

Estos fallos suelen venir de pegar texto desde un procesador o desde una página web. El remedio de fondo es que la herramienta de origen produzca XHTML correcto y que las retoques a mano se hagan en un editor que avise de la mala formación mientras escribes.

### Errores de estilo y de recursos

La herramienta también revisa hojas de estilo y recursos. Un archivo CSS con una llave sin cerrar puede provocar un mensaje, y una imagen declarada con un tipo de medio que no coincide con su contenido también. Las fuentes mal declaradas o los recursos remotos sin marcar aparecen aquí.

Cuando una propiedad de estilo no está permitida o genera un aviso, pregúntate antes si la necesitas. Muchas veces la solución más limpia es quitarla, porque no se aplicaba de todos modos.

Los mensajes sobre enlaces rotos son especialmente útiles porque se corresponden con algo que la persona habría notado. Revisa cada uno con el destino a la vista: a veces el archivo existe, pero el identificador al final de la dirección cambió.

### Cuando hay cientos de mensajes

Un informe largo asusta y con razón. Pero a menudo diez causas explican quinientas líneas. Una plantilla con un identificador repetido genera un mensaje en cada capítulo. Una hoja de estilo con una propiedad no admitida aparece una vez por cada documento que la usa.

![Secuencia de cuatro pasos para ordenar muchos mensajes: fatales primero, luego causas repetidas, después errores aislados y al final avisos](../../../assets/diagramas/clases/26-07-3.svg)

El flujo da un orden para no perderse. La conclusión es que se empieza por lo que oculta lo demás y por lo que se repite, no por la primera línea. Deja de valer cuando hay pocos mensajes, donde se corrigen todos sin más.

Ordena el informe por código y cuenta. Corrige la causa en el origen: en la plantilla, en el conversor, en el documento de trabajo. Si la corriges a mano en cada capítulo del EPUB, volverá con la próxima exportación.

El origen es la palabra clave. La cadena de producción tiene un principio, el documento, y un final, el EPUB. Arreglar en el final es parchear; arreglar en el principio es curar. A veces no se puede, porque la herramienta que exporta tiene un defecto. En ese caso se documenta el parche y se repite de forma controlada, idealmente con un guion que lo aplique igual cada vez.

### El método de dividir para encontrar

Cuando un fallo no se deja ver, el método de dividir es infalible en la práctica para muchos casos. Parte de una copia que falla. Retira la mitad de los capítulos, incluidos sus elementos del manifiesto, del spine y del índice, y valida. Si el error persiste, está en la mitad que quedó; si desaparece, en la que retiraste. Vuelve a partir la mitad sospechosa. En pocas vueltas habrás pasado de treinta documentos a uno, y de ahí a un párrafo.

Dos precauciones. Primera: al quitar capítulos aparecerán errores nuevos, porque habrá enlaces que apuntan a lo que quitaste. Ignóralos mientras buscas el que te interesa. Segunda: trabaja sobre copia y no olvides que estás en una sala de pruebas; la corrección se hace después en la fuente.

El mismo método sirve con el estilo: comenta la mitad de las reglas y observa. Es lento comparado con entender la causa, y muy rápido comparado con leer el archivo entero sin saber qué buscas.

### Un registro que sirva a otra persona

El informe de la herramienta no es todavía un registro. Para que lo sea, añade tu trabajo. Una tabla con estas columnas suele bastar: número, código, gravedad, archivo y línea, causa, corrección, dónde se aplicó y resultado de la segunda validación.

La columna «dónde se aplicó» es la más útil a largo plazo. Si dice «plantilla de notas», la próxima edición no repetirá el problema. Si dice «a mano en el EPUB», alguien sabrá que hay que repetirlo y que existe una deuda.

Anota también lo que decidiste no corregir y por qué. Un aviso que aceptas hoy con una razón escrita es una decisión; uno que ignoras es un olvido, y ambos se ven igual un año después.

### Qué no detecta

Vale la pena enumerar lo que queda fuera, para planear las otras pruebas.

No detecta que un capítulo esté en el orden equivocado. No detecta texto alternativo inútil, del tipo «imagen». No detecta una tabla sin cabeceras con significado, ni un título hecho con negrita, ni el contraste insuficiente. No sabe si el libro cumple las pautas de accesibilidad: para eso existen herramientas específicas, como Ace de DAISY, y la revisión humana. Tampoco sabe si el estilo se ve bien ni si una tienda aplicará condiciones propias.

![Cuatro cuadrantes que cruzan la comprobación automática o humana con las reglas del formato o la experiencia de lectura](../../../assets/diagramas/clases/26-07-2.svg)

La matriz sitúa la validación en una esquina de un conjunto de comprobaciones. La conclusión es que ningún control aislado basta. Deja de valer si se interpreta como que los cuadrantes humanos son opcionales cuando no hay errores automáticos: son precisamente lo que el automático no puede cubrir.

### Versiones de la especificación y del validador

EPUBCheck se actualiza junto con la especificación. La versión 5.4.0 declara que comprueba las publicaciones EPUB 3 contra EPUB 3.4, que a la fecha de esta clase es un borrador de Recomendación Candidata, y valida también EPUB 2. La Recomendación vigente sigue siendo EPUB 3.3. Si tu contrato o tu distribuidor exige una versión concreta, anótalo y usa la herramienta adecuada. Las herramientas antiguas pueden aceptar cosas que las nuevas rechazan, y al revés.

No actualices la herramienta a mitad de una entrega sin avisar. Congela la versión para el libro en curso, y actualiza entre proyectos, revalidando el catálogo si tu política lo exige.

### Comprobar el paquete a mano

Hay un fallo que conviene entender porque lo causan las propias correcciones. Cuando editas los archivos descomprimidos y vuelves a comprimirlos con el menú del sistema, el archivo `mimetype` puede quedar en mitad del paquete o comprimido. La herramienta lo señala como un problema de empaquetado. El remedio es reconstruir el ZIP en dos pasos, como viste en EPUB: estructura y paquete, o usar un editor que lo haga solo.

Fíjate en que este error no tiene que ver con el texto ni con el estilo, y por eso despista. Si lo primero que aparece tras una edición manual es un mensaje sobre el contenedor, mira cómo empaquetaste antes de buscar en los capítulos.

Otra comprobación manual barata es mirar el listado del comprimido. Si ves archivos como copias de seguridad, carpetas ocultas del sistema o borradores, se colaron al comprimir. Pueden no causar error y no deberían viajar. Límpialos.

### Qué exigen los canales además

La validación del formato es solo una puerta. Una tienda puede exigir medidas de portada, un peso máximo, metadatos propios o la ausencia de ciertos enlaces. Una biblioteca puede pedir declaraciones de accesibilidad. Un distribuidor puede tener su propio comprobador que rechaza por motivos distintos.

Antes de dar por terminado un libro, apunta qué exige cada destino y cuándo lo consultaste. No asumas que un requisito recordado de un proyecto anterior sigue igual. Y si un canal rechaza un archivo que EPUBCheck aprueba, pide el mensaje exacto. Sin él solo puedes adivinar.

### Automatizar sin perder el juicio

Cuando un equipo publica con regularidad, conviene que la validación ocurra sola: al exportar o al guardar la versión final, se ejecuta la herramienta y el informe queda junto al archivo. La opción que hace que los avisos cuenten como fallo puede servir como umbral estricto para libros nuevos, siempre que antes se hayan resuelto los avisos previstos.

La automatización tiene un riesgo: que la gente deje de mirar. Un tablero en verde da una confianza que puede no merecer. Por eso el guion comprueba lo mecánico y la revisión humana conserva un lugar en la lista de entrega, con nombre de quien la hace.

Empieza pequeño. Un guion que valide todos los EPUB de una carpeta y produzca un resumen con errores por archivo ya ahorra horas. No necesitas una infraestructura para eso.

### Errores que no son tuyos

A veces la herramienta que exporta produce código que no pasa. Si no puedes cambiarlo en el origen, documenta el defecto, la versión de la herramienta y el parche aplicado. Comunícalo a quien mantiene la herramienta, si es posible, con un ejemplo pequeño que lo reproduzca: un archivo de pocas líneas es mucho más útil que un libro entero. Revisa en cada actualización si ya se corrigió, para retirar el parche cuando sobre.

### Validar no es abrir

Después de la validación, abre el archivo en al menos dos programas. Comprueba que la portada aparece, que el índice lleva a su sitio, que los capítulos están en orden, que las imágenes se ven y que la letra grande no rompe nada. Activa la voz un momento en un capítulo. Este paso tarda poco comparado con el coste de publicar un libro que valida y no se puede leer.

Un buen ejemplo de esta diferencia es un capítulo vacío. Si un documento de contenido tiene la estructura correcta pero el texto se perdió en una exportación, la validación puede no decir nada. Solo lo ve quien abre el libro.

### La validación en la cadena de producción

El mejor momento para validar es antes de que importe. Si validas al terminar cada capítulo o tras cada exportación, los errores aparecen de uno en uno, cuando aún sabes qué cambiaste. Si validas el último día, llegan todos juntos.

En un equipo conviene acordar tres cosas: quién valida, cuándo y qué se hace con los avisos. Un archivo no se entrega sin informe, y el informe viaja con el archivo. Quien recibe puede repetir la validación y obtener lo mismo. Si no coincide, o las herramientas difieren o el archivo cambió, y las dos cosas merecen saberse.

Un guion que valide toda una carpeta de libros y guarde los informes es una tarea pequeña y muy rentable para quien tiene catálogo. Automatizar no quita la obligación de leer los resultados.

### Cómo decidir sobre un aviso

Ante un aviso, hazte cuatro preguntas en orden. ¿Qué dice exactamente y qué parte del libro toca? ¿Puede romper algo en algún aparato o dejar fuera a alguien? ¿Cuánto cuesta corregirlo y qué riesgo tiene la corrección? ¿Lo exige algún canal de destino? Si la respuesta a la segunda es sí, o la cuarta es sí, se corrige. Si el coste es mínimo, también, porque un informe limpio facilita detectar lo nuevo la próxima vez. Si decides dejarlo, escribe la razón con nombre y fecha.

El peligro de los informes con muchos avisos tolerados es que el aviso importante se pierde entre ellos. Cuanto más silencioso es el informe habitual, más destaca lo que cambia. Por eso muchos equipos aspiran a cero avisos aunque la norma no lo obligue: no por purismo, sino porque simplifica la revisión.

Revisa esas decisiones cuando cambies de versión de la herramienta o añadas un destino nuevo. Una razón que era buena el año pasado puede haber dejado de serlo, y un aviso aceptado entonces puede haberse convertido en error.

### Hablar de errores con quien produce

Cuando el fallo está en el trabajo de otra persona, el informe ayuda a la conversación. Manda el mensaje exacto, el archivo, la línea, la versión de la herramienta y lo que esperas. Evita «está mal hecho». Distingue lo obligatorio de lo deseable. Pide que corrijan el origen para que la próxima entrega no repita el problema, y fija cómo se comprobará.

## Ejemplo guiado

Lucía diagnostica *La memoria del barrio*. Todo el informe es ficticio.

**Paso 1: reproducir.** Copia el archivo, ejecuta EPUBCheck y guarda `informe-1.json`. Obtiene, resumido:

```text
FATAL(RSC-016): cap03.xhtml(88,5): Fatal Error while parsing file
ERROR(RSC-005): cap01.xhtml(20,31): Duplicate ID "nota1"
ERROR(RSC-005): cap02.xhtml(17,28): Duplicate ID "nota1"
ERROR(RSC-007): cap04.xhtml(9,40): Referenced resource not found
WARNING(OPF-014): content.opf(12,3): Property should be declared
```

Los códigos y textos son ilustrativos: el informe real dirá lo suyo.

**Paso 2: empezar por lo fatal.** Abre el capítulo tres, línea ochenta y ocho, y no ve nada. Sube: en la línea sesenta hay un párrafo que se abrió con `p` y nunca se cerró, tras pegar una cita. Cierra el párrafo.

**Paso 3: revalidar.** El fatal desaparece y aparecen dos errores nuevos en el capítulo tres, que antes estaban ocultos. Esto es normal y no significa que la corrección haya fallado.

**Paso 4: causas repetidas.** Los identificadores duplicados salen de una plantilla de notas. Javier las numeraba desde uno en cada capítulo, pero el exportador las juntaba en un mismo documento de notas. Lucía pide corregir la plantilla para que los identificadores lleven el número de capítulo, por ejemplo `c01-n1`.

**Paso 5: recurso ausente.** La imagen se llama `Plaza.jpg` en la carpeta y `plaza.jpg` en el enlace. Unifican en minúsculas.

**Paso 6: el aviso.** Lee la documentación del código, entiende que se refiere a una propiedad del manifiesto y la declara. Si hubiera sido tolerable, habría escrito por qué lo dejaba.

**Paso 7: segunda validación y lectura.** Sin errores ni avisos, abre el libro en dos lectores. Descubre que la nota tres salta a un lugar equivocado: el arreglo de identificadores no actualizó esa llamada. La validación no lo vio porque el destino existe. Lo corrige y repite.

**Registro antes y después.** Antes: cinco mensajes iniciales, con un fatal que ocultaba más. Después: cero errores y cero avisos en la versión 5.4.0, y prueba de lectura satisfactoria en los lectores anotados.

### Segundo caso: la entrega que pasa y aun así falla

Un mes después, Javier entrega otro libro con informe limpio. La tienda lo acepta, pero una lectora escribe: el capítulo seis aparece en blanco. Lucía valida de nuevo y no hay errores. Abre el archivo y ve que el documento del capítulo seis contiene la estructura completa, con su encabezado, y ningún párrafo. La exportación había perdido el texto.

La validación no miente: un documento con encabezado y sin párrafos puede ser válido. El fallo es de contenido. Antes: la única comprobación era la herramienta. Después: el equipo añade dos controles rápidos a la entrega, comparar el número de palabras de cada capítulo del EPUB con el del manuscrito aprobado y hojear cada capítulo en un lector. El primero detecta pérdidas enteras; el segundo, lo que un recuento no ve.

El caso muestra una regla general de control de calidad: cada herramienta cubre un tipo de fallo, y la lista de comprobaciones se diseña a partir de los fallos que importan, no de las herramientas que ya tienes.

## Práctica

**Materiales.** Un EPUB de trabajo propio, EPUBCheck instalado con Java, un editor de código, dos lectores. Tiempo estimado: dos horas y media.

1. (15 minutos) Instala la herramienta desde su sitio oficial y ejecuta `--version`; anota el resultado.
2. (15 minutos) Valida el libro sin cambios y guarda `informe-original.json`.
3. (30 minutos) Introduce a propósito cuatro fallos: un identificador duplicado, una etiqueta sin cerrar, un archivo renombrado y el idioma ausente. Valida tras cada uno.
4. (30 minutos) Para cada mensaje escribe causa, ubicación y corrección.
5. (20 minutos) Corrige y obtén `informe-final.json`.
6. (20 minutos) Abre el libro en dos lectores y busca un fallo que la validación no haya señalado.
7. (10 minutos) Redacta el resumen para otra persona.

**Entregables.** `informe-epubcheck.md` con la tabla de errores clasificados, `informe-original.json` e `informe-final.json`. Anota versión de la herramienta, de Java y fecha.

## Ejercicios

**1. Desmontar un mensaje.** Con `ERROR(RSC-005): libro.epub/OEBPS/nav.xhtml(5,12)` identifica gravedad, código, archivo y ubicación. *Criterio de aceptación:* las cuatro partes correctas. *Pista:* la ubicación son dos números.

**2. Priorizar.** Tienes un fatal, cuarenta errores iguales y tres avisos distintos. Di el orden. *Criterio de aceptación:* explicas por qué. *Solución comentada:* primero el fatal, luego la causa de los cuarenta, después los avisos uno a uno.

**3. Causa aguas arriba.** Un mensaje indica la línea 200 y allí todo parece bien. Propón un método. *Criterio de aceptación:* incluyes revisar hacia atrás o dividir el problema. *Pista:* un elemento sin cerrar se nota tarde.

**4. Qué no verá.** Lista cinco fallos que la validación no detecta y cómo los comprobarías. *Criterio de aceptación:* cada uno tiene una prueba concreta. *Solución comentada:* orden de capítulos por lectura, texto alternativo con revisión humana, contraste con medición, navegación con recorrido, estilo en lectores.

**5. Informe para un proveedor.** Redacta un mensaje que pida una corrección. *Criterio de aceptación:* contiene versión, mensaje, ubicación, expectativa y cómo se comprobará. *Pista:* evita juicios sobre la persona.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Se corrige y aparecen nuevos errores | Un fatal los ocultaba | Seguir validando hasta estabilizar |
| El error vuelve en la siguiente exportación | Se parcheó el EPUB y no la fuente | Corregir plantilla o documento de origen |
| «Valida» pero la tienda rechaza | Condiciones propias de la tienda o versión distinta | Consultar sus requisitos vigentes y su informe |
| Libro sin errores pero ilegible | La validación no mira la experiencia | Probar en lectores y con voz |
| No se sabe qué versión se usó | Informe sin registro | Anotar versión, orden y fecha |
| Avisos ignorados | Se asume que no importan | Leer cada uno y justificar la decisión |

El más caro es el parche en el EPUB, porque obliga a repetirlo para siempre. El más engañoso es confundir ausencia de errores con calidad.

## Autoevaluación

**1. ¿Qué afirma una validación sin errores?**

<details><summary>Respuesta</summary>

Que la herramienta, en esa versión, no encontró incumplimientos de las reglas que comprueba. No afirma que el libro sea correcto, legible o accesible.

</details>

**2. ¿Qué diferencia un fatal de un error?**

<details><summary>Respuesta</summary>

El fatal impide analizar parte o todo el archivo y puede ocultar otros problemas. El error incumple una regla pero permite seguir analizando.

</details>

**3. ¿Qué indican los números entre paréntesis?**

<details><summary>Respuesta</summary>

La línea y la columna donde la herramienta detectó el problema, que no siempre es donde está la causa.

</details>

**4. Un identificador duplicado aparece en veinte capítulos. ¿Qué haces?**

<details><summary>Respuesta</summary>

Buscar la causa común, normalmente una plantilla o el conversor, y corregirla en el origen. Luego volver a generar y validar.

</details>

**5. ¿Se puede publicar con avisos?**

<details><summary>Respuesta</summary>

Depende del aviso y de las exigencias del canal. Hay que leerlos, decidir uno por uno y dejar constancia de la razón.

</details>

**6. ¿Por qué anotar la versión de la herramienta?**

<details><summary>Respuesta</summary>

Porque las comprobaciones cambian entre versiones y un resultado solo se puede reproducir sabiendo cuál se usó.

</details>

**7. ¿Qué riesgo tiene un validador en línea?**

<details><summary>Respuesta</summary>

Envías la obra completa a un servicio ajeno. Con libros inéditos conviene ejecutarlo en tu equipo o revisar las condiciones del servicio.

</details>

**8. ¿Qué pruebas añades tras validar?**

<details><summary>Respuesta</summary>

Abrir en al menos dos lectores, recorrer navegación y notas, probar letra grande y voz, y revisar descripciones e imágenes.

</details>

**9. ¿Por qué un libro puede validar y mostrar un capítulo en blanco?**

<details><summary>Respuesta</summary>

Porque el documento puede estar bien formado y contener solo el encabezado. La herramienta no compara el contenido con el manuscrito. Se detecta contando palabras y leyendo.

</details>

**10. Editaste a mano y ahora la herramienta señala el contenedor. ¿Qué revisas?**

<details><summary>Respuesta</summary>

La forma de empaquetar: que `mimetype` vaya primero y sin compresión, y que no se hayan colado archivos ajenos.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Validador | validator | Programa que comprueba un archivo contra un conjunto de reglas. |
| Error fatal | fatal error | Problema que impide analizar correctamente el archivo. |
| Aviso | warning | Indicación de un posible problema o práctica desaconsejada. |
| Código de mensaje | message ID | Identificador del tipo de problema reportado. |
| Archivo expandido | expanded EPUB | Carpeta con el contenido descomprimido de la publicación. |
| Regresión | regression | Fallo que aparece o reaparece tras un cambio. |
| Informe | report | Registro de resultados de una validación. |

## Evidencia y criterio de aceptación

El artefacto es el informe de EPUBCheck con errores clasificados, correcciones aplicadas y segunda validación.

Lista de verificación:

- Consta la versión de la herramienta y la fecha.
- Hay informe original e informe final.
- Cada mensaje tiene gravedad, ubicación, causa y corrección.
- Los avisos pendientes tienen justificación.
- Se registró una prueba de lectura posterior.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Captura de pantalla sin explicación ni segunda validación. |
| Suficiente | Errores clasificados y corregidos, con informe final. |
| Sólido | Además corrige en origen, reduce causas repetidas y detecta un fallo que la validación no ve. |

## Límites

La clase no recorre todos los códigos ni las opciones de la herramienta, que están en la documentación del proyecto. No cubre la conversión a otros formatos ni las comprobaciones de cada tienda. La validación no sustituye las pruebas de accesibilidad ni las de usuarios.

Los nombres de las opciones y los mensajes pueden cambiar con las versiones; comprueba la ayuda de la que tengas instalada. No envíes obras inéditas a servicios en línea sin permiso. Sobre inteligencia artificial: un asistente puede explicar un mensaje, pero a veces inventa códigos o causas; contrasta con la documentación y con una nueva validación, y declara el uso. Sobre ética: no declares un libro validado si no lo está ni ocultes avisos a quien lo recibe.

### ¿Puedo corregir solo lo que la tienda pide?

Puedes priorizarlo, pero un archivo con errores restantes puede fallar en otro canal o en un aparato. Anota lo pendiente y por qué.

### ¿Qué guardo de cada entrega?

El archivo entregado tal cual, el informe que lo acompañó, la versión de la herramienta y la lista de decisiones sobre avisos. Con eso puedes explicar meses después por qué se publicó así y comparar con la siguiente versión sin reconstruir nada de memoria.

### ¿Sirve EPUBCheck para PDF?

No. El PDF tiene sus propias reglas y herramientas, que verás en PDF accesible.

## Fuentes

- W3C, repositorio y documentación del proyecto EPUBCheck: notas de la versión 5.4.0 y uso desde la línea de órdenes. Qué respalda: órdenes básicas, modo expandido, salidas JSON y XML y niveles de gravedad (oficial, consultada el 2026-12-26).
- W3C, EPUB 3.3, Recomendación. Qué respalda: las reglas sobre identificadores, manifiesto, navegación y contenedor que la herramienta comprueba (oficial, consultada el 2026-12-26).
- W3C, EPUB 3.4, borrador de Recomendación Candidata. Qué respalda: la versión posterior contra la que declara comprobar la herramienta (oficial, consultada el 2026-12-26).
- W3C, Extensible Markup Language (XML) 1.0. Qué respalda: la sintaxis que hace que un documento esté bien formado (sugerida, no consultada en esta versión).
- DAISY Consortium, Ace by DAISY. Qué respalda: la existencia de herramientas de apoyo a la revisión de accesibilidad de EPUB (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

La validación continúa la estructura de EPUB: estructura y paquete y la mentalidad de control de QA digital. Los dos proyectos del bloque, empezando por Proyecto: EPUB3 accesible validado, exigirán el informe que hoy aprendiste a producir. En la siguiente clase, Ebooks en Kindle y conversión, verás cómo un archivo que valida pasa por una plataforma que lo transforma.

---

<div align="center">

**[← Clase 26.06](../../26/06/README.md) · [📘 Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.08 →](../../26/08/README.md)**

[⏮ Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [Bloque 27 ⏭](../../../partes/27-metadatos-identificadores-y-descubribilidad.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
