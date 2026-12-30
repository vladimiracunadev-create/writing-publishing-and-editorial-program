<div align="center">

# 📗 Clase 25.24 — Sistemas de gestión editorial y DAM

**Bloque 25 · Software y producción editorial · clase 24 de 29**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 25.23](../../25/23/README.md) · [📘 Bloque 25](../../../partes/25-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 25.25 →](../../25/25/README.md)**

[⏮ Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [Bloque 26 ⏭](../../../partes/26-tipografia-diseno-y-produccion-fisica.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Jefe/a de proyectos editoriales](../../../roles/jefe-proyectos-editoriales.md) · [Diseñador/a editorial y maquetador/a](../../../roles/disenador-editorial-maquetador.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Director/a de audiolibro y productor/a de audio](../../../roles/director-produccion-audio.md)

## Antes de empezar

En las clases anteriores produjiste archivos: documentos con estilos, textos en Markdown, maquetas, imágenes en dos versiones, hojas de estilo, scripts. Para un solo libro puedes recordar dónde está cada cosa. Para diez, con tres formatos cada uno y colaboradores que entran y salen, la memoria deja de ser un sistema. Esta clase trata de cómo se guardan, describen y encuentran los materiales de una editorial.

El caso conductor es el de Editorial Las Acequias, una pequeña editorial inventada con tres personas y veintidós títulos. Un viernes, una librería pide la portada de un libro de hace tres años en alta resolución para un cartel. Aparecen cuatro archivos llamados de forma parecida en tres lugares. Nadie sabe cuál se imprimió ni si la fotografía de la portada puede usarse en publicidad. El cartel se necesita el lunes.

Vas a producir un archivo llamado `esquema-activos.md` con la organización de los archivos de un catálogo pequeño: convenciones de nombre, campos de metadatos, permisos, estados y una prueba de búsqueda. No necesitas instalar un sistema especializado. La lógica se practica con carpetas y una hoja de cálculo, y te servirá para evaluar cualquier producto.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Distinguir una carpeta compartida, un sistema de gestión de activos digitales y un sistema de gestión editorial.
2. Diseñar una convención de nombres legible, estable y ordenable.
3. Definir un conjunto mínimo de metadatos, incluidos los de derechos.
4. Representar versiones, estados y derivaciones de un archivo sin duplicar la fuente de verdad.
5. Asignar permisos según funciones.
6. Evaluar si un catálogo necesita un sistema especializado y qué preguntar antes de adoptarlo.
7. Probar el esquema con búsquedas reales y corregirlo.

## Por qué importa

El tiempo perdido buscando archivos es la parte visible. La parte grave es usar el archivo equivocado: reimprimir con la portada anterior a una corrección, publicar un EPUB sin la última revisión, emplear en una campaña una fotografía cuya licencia solo cubría el interior del libro. Cada uno de esos errores tiene coste económico, legal o de confianza.

Hay además continuidad. Si la única persona que sabe dónde está todo se va de vacaciones, la editorial se detiene. Un esquema escrito convierte un saber personal en un saber de la organización.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Nombres | Una fórmula fija produce nombres únicos | Permite ordenar y reconocer sin abrir |
| Metadatos | Campos que describen cada archivo | Permiten buscar por lo que es, no por dónde está |
| Versiones y estados | Se marca cuál está vigente | Evita usar material superado |
| Derechos | Licencia y alcance ligados al archivo | Evita usos no autorizados |
| Permisos | Quién ve, cambia o aprueba | Protege originales y datos sensibles |
| Búsqueda | Consultas sobre campos consistentes | Demuestra que el sistema funciona |

## La idea, paso a paso

### Qué es un activo digital

Un **activo digital** es un archivo que tiene valor para el trabajo y que se querrá volver a usar: un manuscrito aprobado, una portada, una ilustración, un interior de imprenta, un audio, una plantilla. Lo que lo distingue de un archivo cualquiera es que va acompañado de información y de derechos.

La definición tiene un filo práctico. Una fotografía sin saber quién la hizo ni con qué permiso se puede usar no es un activo: es un riesgo guardado. Y un borrador intermedio que nadie volverá a abrir no necesita el mismo cuidado que el interior que se envió a imprenta. Decidir qué merece gestión es el primer trabajo.

### Tres clases de sistema

![Comparación entre carpetas compartidas, gestión de activos digitales y sistema de gestión editorial, según lo que organiza cada una](../../../assets/diagramas/clases/25-24-1.svg)

La figura separa tres cosas que a menudo se llaman igual. Las carpetas compartidas organizan por ubicación: un archivo está en un sitio y lo encuentras si sabes la ruta. Un sistema de **gestión de activos digitales**, conocido como DAM por sus siglas en inglés, organiza por descripción: puedes pedir todas las portadas con licencia para publicidad, estén donde estén. Un sistema de gestión editorial organiza información sobre los títulos como productos: datos bibliográficos, contratos, precios, calendarios, liquidaciones. La conclusión es que resuelven preguntas distintas y pueden convivir. La figura deja de valer en los límites comerciales: hay productos que mezclan funciones y el nombre del folleto no dice qué hacen de verdad.

Para Las Acequias, la pregunta del viernes es de activos: qué archivo de portada es el vigente y qué permite su licencia. La pregunta «¿cuántos ejemplares quedan y qué regalía corresponde a la autora?» es de gestión editorial. No las resuelvas con la misma herramienta solo porque ambas tienen que ver con libros.

### La estructura de carpetas

Antes de hablar de programas, hay que ordenar el suelo. Una estructura por título, con las mismas subcarpetas en todos, es fácil de entender:

```text
catalogo/
  2023-004-huertas-del-rio/
    01-originales/
    02-texto-editado/
    03-diseno/
    04-imagenes/
    05-salidas-aprobadas/
    06-derechos/
    notas.md
```

Los números fuerzan el orden en que aparecen las carpetas, que coincide con el del trabajo. El identificador del principio, un año y un correlativo internos, no cambia aunque cambie el título. Esto importa: los títulos provisionales se sustituyen, y una carpeta renombrada rompe enlaces y referencias.

La regla de oro es que la estructura sea la misma siempre, aun con subcarpetas vacías. Quien busca no tiene que adivinar cómo pensó la persona que creó cada carpeta. El contraejemplo son las carpetas llamadas «varios», «nuevo» o «para revisar»: se llenan, nadie las vacía y terminan albergando la única copia de algo importante.

Un límite honesto: las carpetas solo permiten una clasificación a la vez. La fotografía que aparece en dos libros tiene que vivir en uno o duplicarse. Cuando ese caso se repite, es la señal de que necesitas describir con metadatos.

### Nombres de archivo

Un buen nombre permite saber qué es sin abrirlo y no cambia de significado con el tiempo. Una fórmula posible:

```text
identificador_tipo_variante_vNN.extensión
2023-004_portada_imprenta_v03.pdf
2023-004_portada_web_v03.jpg
2023-004_interior_epub_v02.epub
```

Cada parte responde a una pregunta: de qué título, qué es, para qué destino y qué versión. Usa minúsculas, guiones dentro de una parte y guion bajo entre partes, sin espacios ni acentos, porque algunos sistemas y servicios los tratan mal. Las fechas, si las incluyes, van en orden año, mes y día, que es el que ordena bien.

Prohíbe las palabras «final», «definitivo», «ahora sí» y «nuevo». No porque sean feas, sino porque describen un momento del ánimo de quien guardó, no una propiedad del archivo. Siempre aparece un final posterior.

La versión con dos cifras ordena correctamente hasta noventa y nueve. ¿Cuándo cambia el número? Define una regla: sube cada vez que el archivo sale de tus manos o se aprueba, no con cada guardado. Los cambios intermedios de texto los lleva mejor el control de versiones, como viste con Git.

### Metadatos: el corazón del sistema

Los **metadatos** son campos sobre el archivo. Conviene distinguir cuatro grupos.

![Cuatro capas anidadas de información sobre un archivo: identificación, descripción, derechos y relaciones con otros materiales](../../../assets/diagramas/clases/25-24-3.svg)

Las capas muestran que la información crece desde lo mínimo para no confundir un archivo hasta lo necesario para saber si puede usarse y de dónde viene. La conclusión es que un sistema que solo identifica y describe no responde la pregunta legal ni la de origen. La figura deja de valer como orden de importancia: en una campaña, los derechos pesan más que la descripción, y deben consultarse primero.

Un conjunto mínimo para Las Acequias podría ser:

| Campo | Ejemplo ficticio | Para qué sirve |
| --- | --- | --- |
| identificador de título | 2023-004 | Agrupar todo lo de un libro |
| tipo | portada | Filtrar por clase de material |
| destino | imprenta | Saber para qué está preparado |
| versión | 03 | Ordenar la historia |
| estado | vigente | Impedir el uso de lo superado |
| autoría del activo | fotógrafa L. Sosa | Reconocer y localizar |
| licencia y alcance | cubierta e interior, sin publicidad | Decidir usos |
| vigencia | hasta una fecha o sin límite | Evitar usos caducados |
| deriva de | archivo maestro | Volver al original |

Los valores de ciertos campos deben salir de una lista cerrada, llamada **vocabulario controlado**. Si una persona escribe «portada», otra «cubierta» y otra «tapa», la búsqueda falla. Elige un término, anótalo y úsalo. Las listas cortas se cumplen; las de cuarenta opciones, no.

Algunos metadatos pueden vivir dentro del propio archivo. Las imágenes admiten campos incrustados según estándares como IPTC y XMP, donde caben autoría, descripción y aviso de derechos. Son útiles porque viajan con el archivo, pero algunos programas y servicios los eliminan al exportar o subir. Por eso el registro central no puede depender solo de ellos.

Cuántos campos pedir es una decisión de equilibrio. Cada campo obligatorio es un trabajo que alguien hará mal cuando tenga prisa. Pide lo que responde preguntas reales y revisa a los tres meses cuáles se rellenan.

### Versiones, derivados y fuente única

No todos los archivos de un libro son hermanos. Hay un **archivo maestro**, el de mayor calidad y del que salen los demás, y hay **derivados**: la portada reducida para la web, el recorte para una red social, el PDF con marcas para imprenta. La regla es corregir en el maestro y regenerar los derivados.

Cuando alguien corrige solo un derivado porque es más rápido, nace una divergencia. La próxima regeneración borrará el arreglo. Registrar en cada derivado de qué maestro y versión salió permite detectar que quedó atrás: si el maestro va por la versión 4 y el derivado dice que salió de la 3, hay que rehacerlo.

Distingue versión de variante. La versión es un momento de la historia: la 4 sustituye a la 3. La variante es un destino paralelo: imprenta y web coexisten. Mezclarlas produce nombres como «v4web» que nadie interpreta igual.

### Estados y aprobación

![Ciclo de cinco fases de un archivo: ingreso, descripción, aprobación, uso y archivo o retiro, que vuelve a empezar con nuevas versiones](../../../assets/diagramas/clases/25-24-2.svg)

El ciclo muestra que un archivo no está bueno por existir: ingresa, se describe, alguien lo aprueba, se usa y finalmente se archiva o se retira, y una nueva versión recorre otra vez el camino. La conclusión es que «vigente» es un acto de una persona, con fecha, no una consecuencia de ser el último guardado. La figura deja de valer en urgencias, donde alguien se salta la aprobación; si ocurre, debe quedar anotado para revisarlo después.

Cuatro estados suelen bastar: en trabajo, en revisión, vigente y retirado. Solo puede haber una versión vigente de cada variante. Al aprobar una nueva, la anterior pasa a retirada, pero no se borra: puede ser necesaria para saber qué se imprimió en una tirada concreta o para responder una reclamación.

El historial de uso completa la imagen. Anotar que la versión 3 de la portada se envió a imprenta en una fecha responde, años después, a la pregunta de qué circula en las librerías.

### Derechos: la columna que más se olvida

Una editorial maneja materiales de muchas personas: autoras, ilustradores, fotógrafas, traductoras, diseñadores, bancos de imágenes, fuentes tipográficas. Cada uno llega con un permiso que tiene alcance: en qué soportes, en qué territorios, por cuánto tiempo, para qué usos, con qué crédito. Qué significa exactamente una cesión o una licencia depende del contrato y de la ley aplicable; esto no es asesoría legal.

El sistema no interpreta contratos, pero puede impedir que se olviden. Cada activo debe apuntar al documento que autoriza su uso y resumir en palabras llanas lo que permite y lo que no. Si no se sabe, el campo dice «sin verificar», y ese valor bloquea usos nuevos. Es mejor un hueco visible que una suposición cómoda.

Las fechas de vencimiento necesitan un aviso. Basta una consulta mensual que liste lo que vence en los próximos meses. Sin ese hábito, el campo es decorativo.

### Permisos según funciones

No todo el mundo debe poder todo. Un **permiso** define quién ve, quién añade, quién modifica, quién aprueba y quién borra. Se asigna a funciones y no a nombres, para que al cambiar de persona baste con reasignar la función.

En un equipo de tres personas puede parecer excesivo. Sin embargo, dos restricciones pagan su coste: los originales recibidos quedan en modo de solo lectura, y el borrado definitivo corresponde a una sola función con confirmación. La carpeta de contratos, que contiene datos personales, se limita a quien la necesita. El tratamiento de datos personales está regulado de forma distinta según el país; consulta la norma aplicable.

Cuando alguien externo colabora, dale acceso a lo que necesita durante el tiempo que lo necesita, y retíralo al terminar. Los enlaces abiertos a «cualquiera que lo tenga» se reenvían con facilidad y sobreviven al proyecto.

### El momento del ingreso

El orden se gana o se pierde cuando un archivo llega. Si entra con su nombre original, sin origen ni permiso anotados, con la intención de «arreglarlo luego», ya no se arregla. Conviene un único punto de entrada, una carpeta llamada por ejemplo `entrada`, donde se deja todo lo que llega y que se vacía en un plazo fijo.

Vaciarla significa hacer cinco cosas con cada archivo: comprobar que abre, anotar quién lo envió y cuándo, darle el nombre según la fórmula, registrar sus metadatos y moverlo a su sitio. El original recibido se conserva sin alterar. Si hay que convertirlo o retocarlo, se trabaja sobre una copia que declara de cuál deriva.

La comprobación de que abre parece obvia y ahorra disgustos. Un archivo truncado en la subida, una imagen que resulta ser una miniatura o un documento que pide una contraseña se detectan el día que llegan, cuando quien lo envió todavía lo recuerda y puede repetirlo. Seis meses después es posible que no conserve nada.

Para las imágenes, anota además las dimensiones en píxeles. Ese dato responde más tarde si la imagen sirve para un cartel o solo para pantalla, sin tener que abrirla. Para las fuentes tipográficas, guarda la licencia junto al archivo, porque los permisos de una fuente para imprimir, para incrustar en un EPUB y para usar en la web pueden ser distintos.

### Duplicados y originales repetidos

Los duplicados aparecen solos: el mismo archivo llega por correo y por carpeta compartida, o alguien hace una copia para probar. Antes de borrar, hay que saber si de verdad son iguales. Dos archivos con el mismo nombre pueden tener contenido distinto, y dos con nombres distintos pueden ser idénticos.

La forma fiable de comprobarlo es calcular una **suma de verificación**, una huella numérica obtenida del contenido. Si dos archivos producen la misma huella, son el mismo contenido a efectos prácticos; si cambia un solo dato, la huella es otra. En muchos sistemas basta una orden:

```bash
sha256sum *.pdf
```

La huella también sirve para saber, pasado el tiempo, si el archivo archivado sigue siendo el que se aprobó. Anótala junto a las salidas definitivas. Su límite es que solo dice si dos cosas son iguales, no cuál es la correcta ni cuánto difieren. Dos portadas exportadas en momentos distintos pueden verse iguales y tener huellas distintas porque el programa guardó una fecha dentro.

Cuando encuentres duplicados exactos, conserva el que está en su sitio y con datos, y elimina los otros después de comprobar que ninguna maqueta los enlaza. Cuando no sean exactos, no decidas por la fecha de modificación: abre, compara y pregunta.

### Enlaces que se rompen

Los programas de maquetación no suelen guardar las imágenes dentro del documento, sino una referencia a su ubicación. Si mueves o renombras una imagen, la maqueta pierde el vínculo. Por eso el orden se establece antes de maquetar, y los cambios posteriores se hacen con cuidado.

InDesign y otros programas permiten empaquetar un documento con sus imágenes y fuentes enlazadas en una carpeta. Al cerrar un título, ese paquete es un testimonio útil de lo que se usó. Comprueba las licencias de las fuentes antes de copiarlas, y abre el paquete en otro equipo para verificar que nada falta.

La misma lógica vale para las rutas dentro de un EPUB o de un proyecto en Markdown: rutas relativas, dentro de la carpeta del proyecto, y nunca rutas que apunten al escritorio de una persona.

### Metadatos en bloque y calidad del registro

Describir veintidós títulos de golpe tienta a rellenar en masa. Es razonable para campos que de verdad son comunes, como el identificador del título de todo lo que hay en una carpeta. Es peligroso para derechos o estados: asignar «vigente» o «uso libre» a todo lo que no sabes convierte un hueco en una afirmación falsa.

Un registro se degrada de maneras previsibles: fechas en formatos distintos, nombres de personas escritos de tres formas, campos con texto libre donde debía haber una lista. Una revisión periódica sencilla consiste en ordenar cada columna y mirar los valores distintos. Lo que aparece una sola vez suele ser una errata o un término que sobra.

Para los nombres de personas, usa una forma única y, si tu herramienta lo permite, una tabla aparte con sus datos de contacto y sus acuerdos. Así, cuando alguien cambie de correo, se corrige en un sitio.

### Retirar y archivar

Un catálogo también tiene material que ya no debe usarse: una portada sustituida, una fotografía cuyo permiso venció, un título descatalogado. Retirar no es borrar. Es sacarlo de las búsquedas habituales y dejar escrito por qué no se usa.

El material de títulos cerrados puede pasar a un archivo de acceso menos frecuente. Antes de moverlo, comprueba que el paquete está completo: fuente editable, salidas aprobadas, derechos y una nota con la versión de los programas utilizados. Sin esa nota, dentro de unos años tendrás archivos que no sabes con qué abrir.

Decide también qué se destruye y cuándo. Los datos personales no se conservan sin motivo indefinidamente, y los contratos pueden tener plazos de conservación fijados por la ley. Consulta la norma aplicable antes de borrar y antes de guardar para siempre.

### Buscar como prueba de diseño

Un sistema se juzga por las preguntas que responde. Antes de construirlo, escribe cinco que hayan surgido de verdad:

1. ¿Cuál es la portada vigente para imprenta del título 2023-004?
2. ¿Puedo usar su fotografía en un cartel?
3. ¿Qué interior se envió a la última reimpresión?
4. ¿Qué licencias vencen este semestre?
5. ¿Qué materiales de una ilustradora concreta tenemos?

Para cada una, comprueba qué campos hacen falta y cuántos pasos cuesta responder. Si una exige abrir archivos uno por uno, falta un campo. Si un campo no participa en ninguna pregunta, quizá sobra.

### ¿Hace falta un sistema especializado?

Con una docena de títulos y pocas personas, carpetas ordenadas y una hoja de registro pueden ser suficientes. Las señales de que se quedan cortas son reconocibles: el mismo archivo se usa en varios libros, varias personas editan el registro a la vez y lo dañan, hace falta controlar permisos finos, las búsquedas combinan muchos criterios o hay clientes que descargan materiales.

Si evalúas un producto, pregunta antes por la salida que por la entrada. ¿Puedes exportar todos los archivos con sus metadatos en un formato legible? ¿Qué ocurre si dejas de pagar? ¿Dónde se guardan los datos y quién accede? ¿Cómo se restauran? Los precios, planes y funciones cambian; no se consultaron para esta versión, así que revisa las condiciones vigentes y anota la fecha de consulta.

Una migración mal preparada traslada el desorden a un lugar más caro. Limpia nombres y metadatos antes, prueba con un solo título y compara recuentos de archivos antes y después.

### Sostener el sistema en el tiempo

Los esquemas mueren por abandono. Tres hábitos los mantienen: ningún archivo entra a las carpetas de salida sin registro; una vez al mes alguien revisa lo que quedó sin describir; y una vez al año se prueban las cinco preguntas con un título elegido al azar. Designa a una persona responsable. «Todos cuidamos el archivo» suele significar que nadie lo hace.

Documenta las convenciones en una página al principio de la carpeta principal. Si explicar el esquema a alguien nuevo lleva más de un cuarto de hora, probablemente es demasiado complejo.

### Que otra persona pueda usarlo

Un esquema se escribe para quien no lo diseñó. Antes de darlo por bueno, imagina a una persona que llega el primer día y recibe un encargo urgente: preparar los materiales de un título para una feria. Debería poder entrar en la carpeta principal, leer la página de convenciones, localizar el título por su identificador y reconocer qué archivo está vigente sin preguntar. Si en algún paso necesita que alguien le explique una excepción que no está escrita, ahí hay un hueco.

Las excepciones merecen un sitio propio. El fichero de notas de cada título puede recoger lo que no cabe en los campos: que una edición usó una fuente distinta, que una imagen se recortó a petición de su autora, que la segunda tirada cambió el papel y por eso cambió el ancho del lomo. Son datos pequeños que evitan repetir errores costosos, y se pierden si solo viven en un correo.

No intentes documentarlo todo. Anota lo que alguien necesitará para decidir y lo que te sorprendió a ti al reconstruirlo. Si hoy te costó una hora averiguar algo, dentro de un año le costará lo mismo a otra persona, salvo que lo dejes escrito.

## Ejemplo guiado

La editorial, las personas, los archivos y las licencias son ficticios.

El viernes, Irene Paz, que coordina Las Acequias, reúne los cuatro archivos de portada del libro «Huertas del río»:

```text
portada final.jpg            (en el escritorio de un equipo)
portada_final_BUENA.pdf      (en una carpeta compartida)
huertas-tapa-nueva.jpg       (en un correo)
PORTADA impresion v2.pdf     (en un disco externo)
```

No empieza por renombrar. Primero averigua. La imprenta conserva el nombre del archivo recibido en la orden de la tirada: corresponde al del disco externo. Lo abre, lo compara con un ejemplar físico y coinciden el subtítulo y el color del lomo. El archivo llamado «BUENA» tiene una errata en el subtítulo. Ya sabe cuál es el vigente para imprenta, y por qué.

Después averigua los derechos. En el correo de la fotógrafa, el permiso dice que la imagen se autoriza para cubierta e interior de la edición. No menciona publicidad. Irene no lo interpreta a su favor: escribe a la fotógrafa pidiendo permiso para el cartel y, mientras, prepara una alternativa solo tipográfica.

Entonces ordena. Crea la estructura del título y copia los archivos, sin borrar aún los de origen:

```text
2023-004_portada_imprenta_v02.pdf     estado: vigente
2023-004_portada_imprenta_v01.pdf     estado: retirado (errata en subtítulo)
2023-004_portada_web_v01.jpg          estado: retirado (deriva de v01)
```

El JPEG del correo resulta ser una reducción de la versión con errata. Es un derivado atrasado: hay que rehacerlo desde la versión vigente. Su registro antes y después:

> Antes: huertas-tapa-nueva.jpg, sin datos.
>
> Después: tipo portada; destino web; versión 02; deriva de imprenta v02; autoría de la imagen, L. Sosa; alcance, cubierta e interior; publicidad sin autorizar, consulta enviada.

El lunes llega la respuesta: la fotógrafa autoriza el cartel para esa librería y ese mes, con crédito visible. Irene actualiza el alcance con la fecha, adjunta el mensaje en `06-derechos` y genera el archivo del cartel como variante nueva.

Lo que cambia no es que ahora todo esté bonito. Cambia que la próxima vez las cinco preguntas se responden en un minuto, y que el permiso concedido no se confunde con un permiso general.

### Segundo caso: una imagen en dos libros

Meses después, Las Acequias prepara una antología y quiere usar en ella un mapa dibujado para otro título, también ficticio. Con las carpetas solas, alguien lo habría copiado a la carpeta nueva y habría seguido trabajando. Con el registro, Irene hace otra cosa. Busca el mapa, lee su alcance y encuentra que el ilustrador lo autorizó para «la obra Huertas del río y su difusión».

La antología es otra obra. No lo copia. Escribe al ilustrador explicando el uso, el formato y la tirada prevista, y anota en el registro la consulta y la fecha. Cuando llega la autorización, con condiciones propias sobre el crédito, no duplica el archivo maestro: añade a su ficha un segundo uso, con su documento, y genera desde él la variante que necesita la maqueta nueva.

Si más tarde el ilustrador entrega una versión corregida del mapa, la ficha muestra los dos títulos donde se usa. Sin esa relación, la corrección habría llegado a uno solo.

### Qué poner en la página de convenciones

La página que acompaña al catálogo es parte del sistema. Debe caber en una pantalla o dos y contener la estructura de carpetas, la fórmula de nombre con un ejemplo, la lista de tipos, destinos y estados, quién aprueba, dónde se guardan los permisos y qué hacer cuando algo no encaja.

Esa última línea evita las improvisaciones silenciosas. Ante un material de un tipo nuevo, la regla puede ser: se deja en la carpeta de entrada y se avisa a la persona responsable, que decide si amplía el vocabulario. Fecha cada cambio de la página. Cuando encuentres un archivo antiguo que no cumple la convención, la fecha te dirá si es un descuido o si es anterior a la regla.

## Práctica

### Materiales

Una carpeta de pruebas, una hoja de cálculo, entre quince y veinte archivos de muestra que puedes crear tú mismo, incluidas varias versiones confusas a propósito, y la plantilla de registro de decisiones del repositorio.

### Pasos y tiempos

**1. Preguntas (15 minutos).** Escribe cinco búsquedas que tu catálogo de prueba deba responder.

**2. Inventario (20 minutos).** Lista los archivos desordenados con su ubicación, tamaño y fecha, sin mover nada.

**3. Convención (20 minutos).** Define estructura de carpetas y fórmula de nombre. Escríbela en `esquema-activos.md` con tres ejemplos válidos y dos inválidos.

**4. Metadatos (25 minutos).** Define campos, marca los obligatorios y fija los vocabularios de tipo, destino y estado.

**5. Aplicación (30 minutos).** Copia los archivos a la estructura nueva, regístralos y marca los dudosos como «sin verificar».

**6. Permisos (10 minutos).** Haz una tabla de funciones y acciones.

**7. Prueba (20 minutos).** Pide a otra persona que responda las cinco preguntas solo con tu documento. Cronometra, anota dudas y corrige.

### Entregables

`esquema-activos.md`, `registro-activos.csv` y una captura o listado de la estructura de carpetas.

## Ejercicios

**Ejercicio 1. Versión o variante.** Clasifica: portada corregida, portada en blanco y negro para un catálogo, interior reimpreso con erratas arregladas, audio en dos formatos. Criterio: explicas qué sustituye a qué. Pista: pregunta si ambos pueden estar vigentes a la vez.

**Ejercicio 2. Mejorar nombres.** Renombra cinco archivos con nombres caóticos según tu fórmula. Criterio: los nombres son únicos, ordenan bien y no usan juicios como «final».

**Ejercicio 3. Derechos.** Redacta el campo de alcance para una ilustración autorizada solo para la edición impresa durante un plazo. Criterio: incluye soporte, usos, plazo, crédito y enlace al documento. Solución comentada: lo que no se menciona se anota como no verificado, sin suponerlo concedido.

**Ejercicio 4. Vocabulario.** Se han usado «ebook», «EPUB», «digital» y «libro electrónico» en el campo destino. Propón una lista y una regla. Criterio: cada valor antiguo tiene equivalencia y la lista distingue lo que de verdad es distinto.

**Ejercicio 5. Divergencia.** Un derivado dice salir de la versión 2 y el maestro va por la 4. Escribe el procedimiento. Criterio: incluye comprobar usos ya hechos del derivado atrasado.

**Ejercicio 6. Evaluar un producto.** Prepara diez preguntas para un proveedor de DAM. Criterio: al menos tres tratan la salida de datos y la recuperación.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Varios archivos «finales» | Nombres por estado de ánimo | Fórmula con versión y estado en el registro |
| La búsqueda no encuentra lo que existe | Términos libres y sinónimos | Vocabulario controlado y corrección de registros |
| Registro y carpetas no coinciden | Archivos añadidos sin describir | Regla de ingreso y revisión mensual |
| Se usa una imagen fuera de su permiso | Derechos no ligados al archivo | Campo de alcance y bloqueo de lo no verificado |
| Correcciones que desaparecen | Se editó un derivado | Corregir el maestro y regenerar |
| Nadie rellena los campos | Demasiados campos obligatorios | Reducir a los que responden preguntas reales |

El error con consecuencias más serias es suponer que tener un archivo equivale a poder usarlo. El más frecuente es diseñar el sistema ideal y no aplicarlo a lo ya existente: empieza por los títulos activos y deja el resto marcado como pendiente.

## Autoevaluación

**1. ¿Qué pregunta responde un DAM que una carpeta no?**

<details><summary>Respuesta</summary>

Búsquedas por propiedades que cruzan ubicaciones, como todas las imágenes de una autoría con cierto permiso. La carpeta solo responde por ruta y nombre.

</details>

**2. ¿Por qué no usar el título en el identificador de carpeta como único dato?**

<details><summary>Respuesta</summary>

Porque los títulos cambian y pueden repetirse. Un identificador interno estable evita romper referencias.

</details>

**3. ¿Qué diferencia hay entre versión y variante?**

<details><summary>Respuesta</summary>

La versión sustituye a la anterior en el tiempo. La variante es una adaptación paralela para otro destino y puede estar vigente junto a otras.

</details>

**4. ¿Basta con incrustar los derechos en la imagen?**

<details><summary>Respuesta</summary>

No. Ayuda, pero algunos procesos eliminan esos datos. El registro central y el documento del permiso son necesarios.

</details>

**5. Un campo de alcance está vacío. ¿Se puede usar el material en publicidad?**

<details><summary>Respuesta</summary>

No se debe suponer. Se marca como sin verificar y se consulta el acuerdo o a quien tiene los derechos.

</details>

**6. ¿Por qué no borrar versiones retiradas?**

<details><summary>Respuesta</summary>

Porque permiten saber qué se publicó en cada momento, comparar y responder reclamaciones. Se restringe su uso, no se destruye la historia.

</details>

**7. ¿Cuándo pasar a un sistema especializado?**

<details><summary>Respuesta</summary>

Cuando las carpetas y la hoja ya no responden las preguntas reales: reutilización frecuente, edición simultánea, permisos finos o descargas externas.

</details>

**8. ¿Qué preguntas primero a un proveedor?**

<details><summary>Respuesta</summary>

Cómo se sacan los archivos y sus metadatos, qué ocurre al cancelar, dónde se almacenan y cómo se recuperan.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Activo digital | digital asset | Archivo con valor de reutilización, descrito y con derechos conocidos |
| Gestión de activos digitales | digital asset management | Sistema para almacenar, describir, buscar y controlar archivos |
| Sistema de gestión editorial | publishing management system | Sistema que administra datos de títulos, contratos y calendario |
| Archivo maestro | master file | Original de mayor calidad del que salen los derivados |
| Derivado | derivative | Archivo generado a partir de un maestro para un destino |
| Vocabulario controlado | controlled vocabulary | Lista cerrada de valores para un campo |
| Permiso de acceso | access permission | Regla sobre quién puede ver o modificar |
| Alcance de licencia | licence scope | Usos, soportes, territorios y plazos autorizados |

## Evidencia y criterio de aceptación

El artefacto es `esquema-activos.md` con su registro de prueba. Lista de verificación:

- La estructura es igual para todos los títulos.
- La fórmula de nombre tiene ejemplos válidos e inválidos.
- Los metadatos incluyen estado, derechos y derivación.
- Hay vocabularios cerrados para los campos de filtro.
- Los permisos se asignan por función.
- Las cinco preguntas se probaron con otra persona.
- Lo desconocido está marcado, no supuesto.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Solo carpetas y nombres, sin estados ni derechos |
| Suficiente | Esquema completo y aplicado a los archivos de prueba |
| Sólido | Probado por otra persona, corregido y con reglas de mantenimiento |

## Límites

No se cubren la implantación de un producto concreto, las normas de preservación a largo plazo, el intercambio de datos comerciales con distribuidores ni la contabilidad de derechos. La catalogación y la preservación se desarrollan en la parte de bibliotecología.

Las convenciones son propuestas: cada organización adapta nombres y campos. Los derechos dependen de contratos y leyes; consulta a un profesional cuando haya duda. La accesibilidad también se gestiona: guarda con cada imagen su texto alternativo aprobado, para no redactarlo de nuevo en cada formato. Si una IA propone etiquetas o descripciones, revísalas, marca su origen y no subas materiales a servicios externos sin permiso.

### Preguntas frecuentes

**¿La nube compartida es un DAM?** Ofrece almacenamiento, permisos y búsqueda básica. Que alcance depende de si puede filtrar por los campos que necesitas.

**¿Una carpeta sincronizada es una copia de seguridad?** No necesariamente: un borrado puede propagarse. La clase sobre copias de seguridad lo desarrolla.

## Fuentes

- IPTC, Photo Metadata Standard: respalda los campos descriptivos y de derechos incrustados en imágenes (oficial; verificada: https://www.iptc.org/std/photometadata/documentation/userguide/; consultada el 2026-12-25).
- ISO 16684-1, plataforma de metadatos extensible XMP: respalda el modelo de metadatos incrustados (ficha confirmada: https://committee.iso.org/standard/75163.html; consultada el 2026-12-25; contenido no consultado; el título de la ficha respalda la atribución general).
- Dublin Core Metadata Initiative, términos de metadatos: respalda un vocabulario descriptivo general (oficial; verificada: https://www.dublincore.org/specifications/dublin-core/dcmi-terms/; consultada el 2026-12-25).
- EDItEUR, norma ONIX para libros: respalda el intercambio de datos de producto en el sector (oficial; verificada: https://www.editeur.org/8/ONIX/; consultada el 2026-12-25).
- Organización Mundial de la Propiedad Intelectual, materiales sobre derecho de autor: respaldan las nociones de autoría y licencia (oficial; verificada: https://www.wipo.int/en/web/copyright/faq-copyright; consultada el 2026-12-25).

## Conexiones y siguiente paso

Se relaciona con Bibliotecario/a editorial y documentalista, que convierte esta tarea en un oficio; con Control de versiones con Git para textos, para la historia del texto; y con Copias de seguridad y gestión de archivos, que protege lo que aquí ordenas.

Saber dónde está cada cosa no dice quién debe hacer qué ni para cuándo. La siguiente clase, Gestión de proyectos editoriales: Notion, Trello, Airtable, coordina tareas, responsables y fechas alrededor de esos mismos materiales.

---

<div align="center">

**[← Clase 25.23](../../25/23/README.md) · [📘 Bloque 25](../../../partes/25-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 25.25 →](../../25/25/README.md)**

[⏮ Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [Bloque 26 ⏭](../../../partes/26-tipografia-diseno-y-produccion-fisica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
