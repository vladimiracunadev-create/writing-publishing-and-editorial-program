<div align="center">

# 📗 Clase 26.05 — Navegación, tabla de contenido y landmarks

**Bloque 26 · Digital publishing, EPUB y accesibilidad · clase 5 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 26.04](../../26/04/README.md) · [📘 Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.06 →](../../26/06/README.md)**

[⏮ Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [Bloque 27 ⏭](../../../partes/27-metadatos-identificadores-y-descubribilidad.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md) · [Especialista en accesibilidad editorial](../../../roles/especialista-accesibilidad.md) · [Especialista en metadatos e ONIX](../../../roles/especialista-metadatos-onix.md) · [Archivista y especialista en preservación digital](../../../roles/archivista-preservacion-digital.md)

## Antes de empezar

Ya sabes, por EPUB: estructura y paquete, que el libro lleva un documento de navegación declarado en el manifiesto y que el spine ordena los capítulos. También viste que el índice y la tabla de contenido del papel dependen de números de página, según Índice, tabla de contenido y paginación. Ahora vas a construir la manera en que alguien se mueve dentro de un libro que no tiene páginas fijas.

El caso es inventado. Elena Soto escribió *Manual de huerto urbano*, un libro de consulta con ocho capítulos, cada uno con varios apartados, notas y recuadros de consejo. La versión que entregó el proveedor tiene una tabla de contenido con ocho líneas: los capítulos. Una lectora ficticia, Marina Ortiz, quiere saber cuándo se riega el tomate, y tiene que pasar pantalla por pantalla porque el apartado sobre riego no está en ningún índice.

Vas a producir `nav.xhtml`, un documento de navegación con tabla de contenido, puntos de referencia y, si procede, lista de páginas, junto con `prueba-enlaces.md`, donde anotes cada enlace probado y su resultado. Trabaja sobre una copia de un libro con al menos tres capítulos, dos niveles de apartados y tres notas.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Distinguir tabla de contenido, lista de páginas y puntos de referencia y decir para qué sirve cada una.
2. Escribir un documento de navegación válido con listas anidadas y textos de enlace claros.
3. Decidir qué niveles de apartado merecen aparecer según el tipo de libro y el uso.
4. Construir notas con ida y vuelta que no hagan perder el lugar.
5. Verificar que cada enlace lleva a su destino y que la jerarquía coincide con los encabezados.
6. Mantener la navegación correcta después de editar el libro.

## Por qué importa

Un libro no siempre se lee de principio a fin. Un manual se consulta, una antología se picotea, un ensayo se relee por el capítulo que interesó. En papel, el grosor, las marcas y la memoria espacial ayudan. En digital, todo eso desaparece, y la navegación es lo único que queda para moverse. Cuando está mal, el libro existe pero no se puede usar.

La navegación también es un asunto de acceso. Una persona que usa un lector de pantalla no puede hojear con la vista: salta por los encabezados y por las listas de navegación. Para ella, un índice que omite apartados o que repite «Capítulo» sin título es un libro mucho más largo y cansado.

Además, la navegación rota es de los fallos que más se notan y más fácil se cuelan, porque nadie prueba los enlaces uno por uno si no se lo propone. Un enlace que lleva al principio del capítulo en lugar del apartado parece pequeño y destruye la confianza.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Tabla de contenido | Lista jerárquica de enlaces que el programa usa como menú | Es la puerta de entrada a cada parte |
| Puntos de referencia | Enlaces etiquetados según su función | Permiten saltar al inicio de la lectura o al índice |
| Lista de páginas | Enlaces a los puntos de la edición impresa | Coordina a quienes usan papel y archivo |
| Notas | Enlaces con regreso al lugar exacto | Evitan perder la lectura |
| Encabezados | Marcas en el texto de cada apartado | Sostienen la tabla de contenido y la voz |

## La idea, paso a paso

### Qué es el documento de navegación

El **documento de navegación** es un archivo XHTML obligatorio en EPUB 3. No es un adorno: el programa de lectura lo lee para construir su menú de contenidos. Se declara en el manifiesto con la propiedad `nav` y contiene uno o varios elementos `nav`, cada uno con un atributo `epub:type` que dice qué clase de lista es.

El primero y obligatorio es el de la **tabla de contenido**, con el valor `toc`. Los otros dos son opcionales: `page-list` para la lista de páginas y `landmarks` para los puntos de referencia. Este es un documento reducido:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<html xmlns="http://www.w3.org/1999/xhtml"
      xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="es" lang="es">
  <head><title>Contenido</title></head>
  <body>
    <nav epub:type="toc">
      <h1>Contenido</h1>
      <ol>
        <li><a href="cap01.xhtml">Elegir el lugar</a></li>
        <li><a href="cap02.xhtml">Regar sin ahogar</a>
          <ol>
            <li><a href="cap02.xhtml#cuando">Cuándo regar</a></li>
            <li><a href="cap02.xhtml#tomate">El tomate en maceta</a></li>
          </ol>
        </li>
      </ol>
    </nav>
  </body>
</html>
```

Observa la forma. Cada `nav` de este tipo tiene como contenido principal una lista ordenada, `ol`. Cada elemento, `li`, contiene un enlace y, si hay subapartados, otra lista dentro. La anidación expresa la jerarquía. Esta regularidad es lo que permite al programa dibujar un menú plegable.

El mismo documento puede aparecer como página visible del libro si lo incluyes en el spine. En ese caso, puedes usar el atributo `hidden` para que una lista no se muestre en la lectura continua pero siga disponible para la función de navegación; conviene comprobarlo en cada programa.

### La tabla de contenido y sus niveles

La tabla de contenido no tiene por qué repetir todos los encabezados. Tiene que ayudar a encontrar. En una novela, los capítulos bastan. En un manual de consulta, los apartados son lo que la gente busca.

Decide con dos preguntas: ¿qué buscará la persona? y ¿cuánto puede recorrer un menú sin perderse? Un menú de doscientas líneas es tan inútil como uno de ocho. Una estructura de dos o tres niveles suele bastar, y los niveles más finos se resuelven con un índice temático o con la búsqueda.

El texto de cada enlace debe entenderse fuera de su contexto. «Introducción» está bien si es única. «Riego» es mejor que «Apartado 2.1». Si cada capítulo tiene un recuadro llamado «Consejo», no lo pongas ocho veces en el índice: o le das un título específico, o no lo incluyes.

La jerarquía del índice debe coincidir con la de los encabezados. Si en el texto un apartado es de nivel dos y en el índice aparece en nivel tres, quien salta con la voz recibirá dos mapas distintos. Los **encabezados**, marcados con `h1` a `h6`, son la estructura interna; el índice es su reflejo seleccionado. La clase Estructura semántica y orden de lectura profundiza en la relación.

### Identificadores: el ancla de cada destino

Para enlazar un apartado dentro de un documento, el apartado necesita un `id`:

```xml
<h2 id="tomate">El tomate en maceta</h2>
```

El enlace `cap02.xhtml#tomate` lleva ahí. Conviene nombrar los identificadores por su contenido y no por su posición. Un `id="s3"` se vuelve engañoso cuando se inserta un apartado y el que era tercero pasa a ser cuarto. `id="tomate"` sigue siendo verdadero.

Los identificadores no se repiten dentro de un mismo documento y deben empezar por una letra, sin espacios. Algunas herramientas generan identificadores aleatorios; son válidos, pero hacen más difícil revisar el archivo.

Una regla práctica: cuando renombres o dividas un archivo, busca todas las referencias que lo mencionan. Los enlaces están en el índice, en las notas, en las remisiones internas, en la lista de páginas y en los puntos de referencia. Olvidar uno solo es el fallo típico.

### Puntos de referencia

Los **landmarks**, o puntos de referencia, son una lista pequeña de destinos con función reconocible. El programa puede usarlos para abrir el libro donde empieza la lectura o para ofrecer un acceso directo al índice.

```xml
<nav epub:type="landmarks" hidden="">
  <h2>Puntos de referencia</h2>
  <ol>
    <li><a epub:type="cover" href="portada.xhtml">Portada</a></li>
    <li><a epub:type="toc" href="nav.xhtml">Contenido</a></li>
    <li><a epub:type="bodymatter" href="cap01.xhtml">Comienzo del texto</a></li>
  </ol>
</nav>
```

Cada enlace lleva su propio `epub:type`. La especificación recomienda incluir, cuando existan, el comienzo del cuerpo del libro, `bodymatter`, y la tabla de contenido. Debe haber como máximo una lista de este tipo, sin sublistas, y no se deben repetir dos entradas con el mismo tipo que apunten al mismo lugar. No conviene convertir esta lista en una copia del índice.

El punto `bodymatter` es el más útil: evita que la persona abra el libro en la página de créditos y tenga que pasar varias pantallas. Su destino correcto es el primer texto que merece leerse, que puede ser un prólogo si forma parte de la obra.

Qué haga cada programa con estos puntos varía. Algunos los usan para decidir dónde abrir, otros los ignoran. Por eso son una ayuda y no una garantía.

### La lista de páginas

La **lista de páginas** asocia a cada página de la edición impresa un punto del texto. Permite que alguien pida «la página 54» y llegue al lugar. Se construye con dos piezas. Primero, marcadores en el texto en el punto donde empezaba cada página:

```xml
<span epub:type="pagebreak" role="doc-pagebreak"
      id="p54" aria-label="54"></span>
```

Segundo, una lista en el documento de navegación que enlaza cada marcador:

```xml
<nav epub:type="page-list" hidden="">
  <h2>Páginas de la edición impresa</h2>
  <ol>
    <li><a href="cap02.xhtml#p54">54</a></li>
  </ol>
</nav>
```

Si incluyes la lista, debe enlazar todos los marcadores que hayas puesto, y si corresponden a una edición impresa, los metadatos deben identificar de cuál se trata. La recomendación de accesibilidad de EPUB considera valiosa esta navegación cuando el libro equivale a una edición impresa que otras personas usan, como en la enseñanza.

No la inventes. Si no existe edición impresa con la que coordinar, no hay páginas que ofrecer. Y si las páginas se toman de un PDF de trabajo que no coincide con lo publicado, confundirás en lugar de ayudar.

![Comparación entre tabla de contenido, lista de páginas y puntos de referencia, con la pregunta que responde cada una](../../../assets/diagramas/clases/26-05-1.svg)

La figura separa las tres listas por la pregunta que responden. La conclusión es que no compiten y que cada una se diseña por su utilidad. Deja de valer si se piensa que todas son obligatorias: solo la tabla de contenido lo es, y las otras dos se justifican por el tipo de libro.

### Notas de ida y vuelta

Una nota en digital es un par de enlaces. El primero va de la llamada al texto de la nota. El segundo regresa del texto de la nota a la llamada. Sin el segundo, la persona queda perdida al final del capítulo.

```xml
<p>El tomate pide riego constante<a id="r1" href="#n1"
   epub:type="noteref" role="doc-noteref">1</a>.</p>

<aside id="n1" epub:type="footnote" role="doc-footnote">
  <p>Constante no significa abundante.
  <a href="#r1" role="doc-backlink">Volver</a></p>
</aside>
```

El marcado como nota permite que algunos programas la muestren en una ventana pequeña sin abandonar el párrafo. Otros saltan a ella. Por eso el enlace de regreso debe existir siempre, aunque en algunos lectores no se use.

![Recorrido de cuatro pasos desde la llamada de una nota hasta su texto y el regreso al punto de lectura](../../../assets/diagramas/clases/26-05-3.svg)

El recorrido muestra que la nota es un viaje de ida y vuelta. La conclusión es que una llamada sin regreso es un defecto aunque el programa ofrezca un botón de «atrás», porque ese botón no siempre está ni lleva al punto exacto. Deja de valer en los lectores que muestran la nota emergente, donde el regreso ocurre al cerrarla; aun así, inclúyelo para los demás.

Si tienes muchas notas, decide si van al final de cada capítulo, al final del libro o en un documento aparte marcado como contenido auxiliar. Cada opción tiene un coste. Al final del capítulo son fáciles de mantener; en un documento aparte permiten que la lectura seguida no las atraviese, pero exigen cuidar la vuelta.

### Enlaces internos y remisiones

Además del índice y las notas, un libro contiene remisiones: «véase el capítulo sobre el suelo», «como se dijo en el apartado de riego». Conviene convertirlas en enlaces, porque en digital la persona puede llegar de inmediato. El texto del enlace debe ser descriptivo. «Pulsa aquí» no dice nada cuando la voz recita una lista de enlaces.

Piensa en el regreso de las remisiones. A diferencia de las notas, no suelen tener un enlace de vuelta, y la persona depende del botón de retroceso del programa. Cuando una remisión es larga o muy frecuente, puede valer la pena dar el dato mismo en el lugar, en vez de enviar a buscarlo.

### Los enlaces externos

Un enlace a la web lleva fuera del libro. Puede no abrirse en un aparato sin conexión y puede dejar de existir con los años. Si la referencia es necesaria, cita el título y la fuente en el texto, de modo que el dato sobreviva aunque el enlace muera. Comprueba los enlaces externos antes de cada edición y anota la fecha.

### Comprobar de verdad

La validación detecta enlaces a archivos o identificadores que no existen. No detecta que un enlace lleve al lugar equivocado. «Cuándo regar» puede apuntar al apartado sobre abonado, ser un enlace válido y estar mal. Solo se ve recorriéndolo.

El recorrido útil es sistemático: abre el menú, toca cada entrada, comprueba que la primera línea visible es el título esperado, vuelve y sigue. Haz lo mismo con las notas. Después prueba con la voz del sistema: escucha qué anuncia al recorrer el menú y si distingue niveles.

![Ciclo de cuatro pasos para editar, regenerar la navegación, comprobar los destinos y probar el recorrido en un lector](../../../assets/diagramas/clases/26-05-2.svg)

El ciclo muestra que la navegación se rompe al editar y se arregla probando. La conclusión es que no es un paso único al final sino una comprobación que se repite después de cada cambio. Deja de valer si se cree que regenerar el índice basta: las notas y las remisiones manuales no siempre se actualizan con él.

### Mantener los enlaces al editar

Los cambios de última hora son el momento crítico. Se divide un capítulo en dos, se renombra un archivo, se borra un apartado, se cambia el título. Para sobrevivirlo, conviene trabajar con identificadores estables, con herramientas que actualicen las referencias al renombrar y con un registro de cambios. Si tu herramienta genera el índice a partir de los encabezados, revisa las etiquetas: un encabezado convertido en párrafo desaparece del menú sin aviso.

Cuando edites a mano, haz una búsqueda del nombre antiguo en todo el paquete antes de dar por cerrado el cambio. Y al final, vuelve a validar y a recorrer.

### La navegación para consultar y para leer

Los dos usos piden cosas distintas. Para leer seguido, el punto de inicio correcto y el regreso de las notas importan más que un menú detallado. Para consultar, importa el detalle del índice y las remisiones. Un mismo libro puede necesitar ambos, y por eso la decisión sobre niveles se toma sabiendo cómo se usará.

Si tu libro tiene un índice temático, consérvalo y convierte sus localizadores en enlaces. No es lo mismo que la tabla de contenido: reúne asuntos dispersos. La búsqueda del programa no lo sustituye, porque no sabe que «sequía» y «falta de agua» tratan lo mismo.

### Encabezados, menú y voz: tres miradas a la misma estructura

Conviene imaginar la estructura vista desde tres lugares. La persona que ve la página percibe la jerarquía por el tamaño y el espacio. El programa que construye el menú la toma de las listas anidadas de la navegación. La persona que escucha la recibe de los niveles de encabezado, por los que salta con una tecla o un gesto.

Cuando los tres coinciden, el libro se comporta como se espera. Cuando no, aparecen fallos que cada quien ve a medias. Un autor mira la página y todo parece en orden, mientras que quien escucha encuentra un capítulo cuyos apartados están marcados como párrafos en negrita y no puede saltar a ninguno. Por eso revisar la navegación implica mirar los encabezados, no solo el menú.

Hay también una relación con el número de apartados. Un capítulo de cuarenta páginas sin un solo apartado intermedio no ofrece ningún punto para saltar, por buena que sea la tabla de contenido. Si el texto no tiene subtítulos y son necesarios para consultar, la decisión de añadirlos es editorial y le corresponde a quien escribe, no a quien convierte.

### Figuras, tablas y recuadros como destinos

Las figuras, las tablas y los recuadros también se buscan. Para que se pueda saltar a ellos, cada uno necesita su identificador y un título visible que diga de qué trata. Una remisión como «véase el cuadro de riego» que enlaza el cuadro ahorra a la persona varias pantallas de búsqueda, y el regreso se hace con el botón de retroceso del programa.

Si el libro tiene muchas tablas de consulta, una lista propia al comienzo, con un enlace por tabla y su título descriptivo, es un servicio real. No la llenes con elementos decorativos: cada entrada de una lista de navegación debe corresponder a algo que alguien podría querer encontrar.

Cuando dudes de si algo merece entrada propia, imagina a alguien que ya leyó el libro y quiere volver a ese punto una semana después. Si lo nombraría y lo buscaría, dale un destino; si no, déjalo dentro de su apartado.

### Errores de origen que la navegación hereda

Muchos problemas de navegación nacen antes del EPUB, en el documento de trabajo. Si los títulos se hicieron a mano, agrandando y poniendo en negrita un párrafo, ninguna herramienta podrá generar un índice fiable. Si las notas se escribieron como números sueltos y texto al final, no habrá enlaces. Si las remisiones son «ver página 54» sin marca, no se convertirán solas.

La solución más barata está en el origen: estilos de título aplicados de forma consistente, notas creadas con la función de notas del procesador y remisiones marcadas como referencias cruzadas. Lo aprendiste en Word y estilos, y aquí se paga o se cobra. Cuando recibas un manuscrito sin estructura, avisa del coste antes de empezar y pide una ronda para marcarlo.

### Navegación en distintos tipos de libro

El diseño de la navegación cambia con el género, y ver varios casos evita aplicar una receta única.

En una **novela**, la tabla de contenido suele ser corta y sirve sobre todo para retomar la lectura. Si los capítulos no tienen título, una lista de «1, 2, 3» es aceptable, aunque añadir las primeras palabras de cada uno puede ayudar a reconocerlos. No conviene revelar en el índice un giro de la trama: un título de capítulo que anuncia la muerte de un personaje arruina la lectura de quien abre el menú. Es una decisión del autor, y merece que se la preguntes.

En una **antología**, el menú es la puerta principal. Cada cuento o poema tiene su entrada, con su autor si son varios. La jerarquía puede agrupar por partes. Aquí el fallo típico es poner el nombre del autor y omitir el título, o al revés.

En un **libro de texto o manual**, el índice debe llegar hasta los apartados que se buscan, y conviene ofrecer además listas de figuras, tablas o ejercicios. Estas listas pueden ser elementos `nav` adicionales, o secciones del propio libro con enlaces, según lo que soporte el programa. Si solo lo entiende el archivo y no la persona, pon la lista también como página visible.

En un **recetario**, se busca por ingrediente o por plato tanto como por capítulo. Un índice temático enlazado vale más que un menú profundo. Sus localizadores pueden ser los nombres de las recetas, que se entienden mejor que un número.

En un **libro de referencia**, como un diccionario, la navegación alfabética es el corazón del libro. Divide por letras y permite saltar entre ellas. El menú del programa no está pensado para miles de entradas.

La pregunta común a todos es qué hace una persona cuando abre el libro por segunda vez. Si la respuesta es «busca algo concreto», la navegación debe permitirlo sin pasar las pantallas.

### Probar la navegación con la voz

Escuchar un menú revela cosas que la vista perdona. Activa el lector de pantalla del sistema y recorre la tabla de contenido. ¿Anuncia que es una lista y cuántos elementos tiene? ¿Distingue los niveles anidados? ¿Lee los textos completos o los corta? ¿Repite «enlace» tantas veces que se pierde el título?

Después salta por encabezados dentro de un capítulo. Cada salto debe aterrizar en un apartado real. Si te encuentras con encabezados que son adornos, por ejemplo una frase destacada marcada como título para que se vea grande, corrígelos: estorban a quien navega.

Por último, prueba una nota con la voz. ¿Se anuncia la llamada como tal? ¿Puedes volver? Anota lo que escuchaste en palabras propias, porque «funciona» no dice nada a quien revise después.

No necesitas ser experto en la tecnología de apoyo para detectar lo grueso. Lo que sí necesitas es no sustituir la prueba con usuarios por tu experiencia improvisada: quienes la usan a diario tienen estrategias que tú desconoces, como verás en la clase sobre pruebas.

### Decidir qué hacer con las partes preliminares

Las primeras páginas de un libro, portada, créditos, dedicatoria, índice, agradecimientos, pueden separar a la persona del texto durante muchas pantallas. En digital puedes ordenar esas piezas en el spine pensando en quién abre el libro por primera vez: lo legal y lo de cortesía puede ir al final si la editorial y la autora lo permiten, o quedar donde está con un punto de inicio que salte hasta el texto.

La decisión no es solo técnica. Algunas menciones, como las licencias o los créditos, pueden tener condiciones sobre su posición. Antes de moverlas, revisa los acuerdos y, si hay duda, pregunta a quien corresponda; esto no es asesoría legal.

## Ejemplo guiado

Lucía Ferrer, editora ficticia, rehace la navegación del *Manual de huerto urbano*.

**Paso 1: inventario.** Lista los encabezados del texto. Hay ocho capítulos de nivel uno, veintiséis apartados de nivel dos y un puñado de nivel tres en el capítulo de plagas. Nota que dos apartados están marcados como párrafos en negrita y no como encabezados.

**Paso 2: corregir el origen.** Antes de tocar el índice, convierte esos dos en encabezados de nivel dos con `id` descriptivo.

**Paso 3: decidir niveles.** Marina buscará «riego» y «plagas». Incluye capítulos y apartados de nivel dos. Los de nivel tres del capítulo de plagas también, porque son los nombres de las plagas.

**Paso 4: escribir la tabla.** Antes:

> Capítulo 1 · Capítulo 2 · … · Capítulo 8

Después (fragmento ficticio):

> Regar sin ahogar: Cuándo regar; El tomate en maceta; Cómo saber si hay exceso de agua

**Paso 5: puntos de referencia.** Añade portada, contenido y comienzo del texto en el capítulo uno.

**Paso 6: páginas.** El libro tiene edición impresa de referencia usada en talleres. Añade los marcadores y la lista, e identifica la edición en los metadatos. Comprueba tres saltos al azar contra el libro en papel. Uno cae un párrafo antes: el marcador estaba antes del último párrafo de la página anterior. Lo mueve.

**Paso 7: notas.** Comprueba las notas y encuentra una que regresa a la llamada de otra nota: la copiaron sin cambiar el identificador. La corrige.

**Paso 8: registro.** En `prueba-enlaces.md` anota cada enlace, resultado y corrección. Las dos fallas encontradas habían pasado la validación. Ese es el argumento para no saltarse el recorrido.

### Segundo caso: la antología con índice mudo

Lucía recibe la antología *Ocho ventanas*, de varios autores ficticios. El menú muestra ocho líneas idénticas: «Cuento». Antes de tocar el código, abre un capítulo y ve que cada título está en un párrafo grande y que solo el primer documento tiene un encabezado con la palabra «Cuento». La herramienta generó el índice a partir de ese estilo genérico.

Antes, el menú ofrece ocho veces «Cuento». Después, cada entrada muestra título y autor, por ejemplo «La marea, por Javier Torres», y cada documento comienza con un encabezado de nivel uno con el título y debajo el nombre como texto. Lucía prefiere no fundirlos en el encabezado, porque el autor no es parte del título; en el índice sí los junta porque es una lista para elegir.

Comprueba con la voz: ahora puede distinguir las entradas al instante. El error no estaba en el índice sino en el estilo usado para marcar el título, y arreglarlo arregló las dos cosas a la vez. Lo registra en la hoja de decisiones para que el próximo libro de la colección no repita el patrón.

## Práctica

**Materiales.** Un libro de prueba con capítulos, apartados y notas, un editor de EPUB o de código, EPUBCheck, un lector de escritorio y la voz del sistema. Tiempo estimado: tres horas.

1. (20 minutos) Extrae la lista de encabezados y compárala con lo que ofrece el índice actual.
2. (30 minutos) Decide niveles según el tipo de libro y corrige encabezados mal marcados.
3. (40 minutos) Escribe la tabla de contenido anidada y los puntos de referencia. Declara el documento en el manifiesto.
4. (30 minutos) Implementa ida y vuelta de tres notas.
5. (20 minutos) Valida.
6. (30 minutos) Recorre todos los enlaces en el lector y con la voz; registra cada fallo.
7. (10 minutos) Cambia a propósito el nombre de un archivo, observa qué enlaces se rompen y repáralos.

**Entregables.** `nav.xhtml`, `prueba-enlaces.md` y el EPUB de prueba. Indica programas, versiones y fecha.

## Ejercicios

**1. Jerarquía.** Dado un libro con parte, capítulo, apartado y subapartado, decide qué niveles incluir para una novela histórica con partes y para un manual técnico. *Criterio de aceptación:* justificas con el uso de cada uno. *Pista:* piensa en lo que se busca.

**2. Textos de enlace.** Reescribe «Sección 3», «Más», «Ver aquí» y «Consejo». *Criterio de aceptación:* cada texto se entiende sin el párrafo que lo rodea. *Solución comentada:* usa el asunto del destino, por ejemplo «Cómo saber si hay exceso de agua».

**3. Puntos de referencia.** Un libro tiene portada, créditos, dedicatoria, prólogo y capítulos. ¿Dónde apuntas `bodymatter`? *Criterio de aceptación:* explicas por qué. *Pista:* el prólogo forma parte del texto si el autor lo escribió para ser leído antes.

**4. Romper y reparar.** Divide un capítulo en dos archivos y actualiza todos los enlaces. *Criterio de aceptación:* validación sin errores y recorrido completo sin fallos. *Pista:* busca el nombre antiguo en todo el paquete.

**5. Nota compartida.** Dos llamadas apuntan a la misma nota. Resuelve el regreso. *Criterio de aceptación:* la persona puede volver a la llamada de la que vino. *Solución comentada:* un solo enlace de regreso solo sirve a una; puedes ofrecer dos regresos etiquetados o duplicar la nota con identificadores distintos.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| El menú solo muestra capítulos | No se incluyeron apartados útiles | Añadir niveles según el uso |
| Un enlace lleva al principio del archivo | Fragmento inexistente o renombrado | Recuperar el identificador y revalidar |
| Una nota no permite volver | Falta el enlace de regreso | Añadirlo y comprobarlo |
| El libro abre en los créditos | Sin punto de inicio de lectura | Declarar `bodymatter` y probar |
| Un título falta en el menú | Se marcó como párrafo | Convertirlo en encabezado |
| Las páginas no coinciden | Se tomaron de una edición distinta | Identificar la fuente y corregir o retirar la lista |

El error más frecuente es confiar en la validación. Un enlace válido puede ser un enlace equivocado. El más costoso es el encabezado falso, porque estropea a la vez el menú, el estilo y la voz.

## Autoevaluación

**1. ¿Cuál de las tres listas es obligatoria?**

<details><summary>Respuesta</summary>

La tabla de contenido, identificada como `toc`. La lista de páginas y los puntos de referencia son opcionales.

</details>

**2. ¿Para qué sirve un punto de referencia de cuerpo del libro?**

<details><summary>Respuesta</summary>

Para señalar dónde empieza el texto principal, de modo que un programa pueda abrir allí o saltar allí, si lo admite.

</details>

**3. ¿Qué no detecta la validación?**

<details><summary>Respuesta</summary>

Que un enlace válido lleve a un lugar distinto del esperado, o que el texto del enlace no diga nada, o que falte un apartado en el índice.

</details>

**4. ¿Por qué nombrar un identificador por su contenido?**

<details><summary>Respuesta</summary>

Porque sigue siendo verdadero aunque se reordenen o inserten apartados, y facilita revisar los enlaces.

</details>

**5. ¿Cuándo tiene sentido una lista de páginas?**

<details><summary>Respuesta</summary>

Cuando existe una edición impresa que otras personas usan y necesitan coordinar con la digital, y se puede construir con fidelidad e identificar la edición.

</details>

**6. ¿Qué debe tener una nota además del enlace de ida?**

<details><summary>Respuesta</summary>

Un enlace de regreso a la llamada exacta y un marcado que la identifique como nota.

</details>

**7. ¿Puede el índice tener niveles distintos de los encabezados?**

<details><summary>Respuesta</summary>

Puede omitir niveles, pero no debe contradecirlos, porque quien usa la voz combina ambos para orientarse.

</details>

**8. Renombraste un capítulo. ¿Qué revisas?**

<details><summary>Respuesta</summary>

Manifiesto, spine, tabla de contenido, puntos de referencia, lista de páginas, notas y remisiones internas. Luego validas y recorres.

</details>

**9. ¿Qué diferencia un índice temático de una tabla de contenido?**

<details><summary>Respuesta</summary>

La tabla sigue el orden del libro y refleja su estructura; el índice reúne asuntos repartidos y los ordena por tema o alfabeto.

</details>

**10. Un índice muestra entradas idénticas. ¿Dónde está probablemente la causa?**

<details><summary>Respuesta</summary>

En el origen: un mismo texto marcado como título en todos los capítulos, mientras el título real va en un párrafo corriente. Al corregir la marca, el índice se regenera bien y la voz también distingue los capítulos.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Documento de navegación | navigation document | XHTML que contiene las listas de navegación de un EPUB. |
| Tabla de contenido | table of contents | Lista jerárquica de partes del libro con enlaces. |
| Punto de referencia | landmark | Enlace etiquetado con la función de su destino. |
| Lista de páginas | page list | Enlaces a los marcadores de página de una edición impresa. |
| Marcador de página | page break marker | Elemento que señala en el texto dónde empezaba una página impresa. |
| Ancla | anchor | Punto con identificador al que puede apuntar un enlace. |
| Llamada de nota | note reference | Enlace en el texto que lleva a una nota. |
| Enlace de regreso | backlink | Enlace que devuelve desde la nota a la llamada. |

## Evidencia y criterio de aceptación

El artefacto es el documento de navegación con tabla de contenido, puntos de referencia y prueba de enlaces.

Lista de verificación:

- El documento está declarado con la propiedad correspondiente y es válido.
- La jerarquía coincide con los encabezados.
- Los textos de enlace se entienden fuera de contexto.
- Cada nota va y vuelve.
- La prueba registra cada enlace, su resultado y la corrección.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Solo capítulos, sin probar los enlaces. |
| Suficiente | Niveles justificados, notas con regreso y enlaces probados en un lector. |
| Sólido | Además, comprobación con voz, puntos de referencia útiles, resolución de un cambio de archivo y registro reproducible. |

## Límites

La clase no cubre índices temáticos complejos, navegación en obras con audio sincronizado ni menús de aplicaciones. El comportamiento de puntos de referencia, listas ocultas y notas emergentes varía según el programa; comprueba con los que usen tus lectores y con fecha.

Sobre accesibilidad: una buena navegación es una condición importante, pero no basta. El orden de lectura, las descripciones y el contraste se tratan aparte. Las convenciones editoriales sobre el índice y las notas cambian entre géneros y lenguas.

Sobre derechos y ética: no inventes una paginación impresa que no existe ni modifiques remisiones de una obra ajena sin autorización. Sobre inteligencia artificial: si generas títulos de enlace automáticamente, revísalos; suelen inventar asuntos que el apartado no trata. Declara su uso.

### ¿Debo incluir en el índice la página de créditos?

Depende. Suele ser útil que sea alcanzable, pero no es lo que la persona busca. Puede ir al final o fuera de los niveles principales.

### ¿Qué hago si el programa no muestra niveles?

Algunos presentan la lista plana o limitada. Escribe textos de enlace que se entiendan también así, sin depender de la sangría para saber a qué capítulo pertenecen.

### ¿Cuánto debe tardar una persona en llegar a lo que busca?

No hay un número universal. Como criterio de trabajo, pide a alguien que no conozca el libro que encuentre tres datos concretos y observa qué hace. Si abandona el menú y empieza a pasar pantallas, o si usa la búsqueda porque el índice no le dice nada, tienes una pista de qué falta. Anota las palabras que intentó buscar: suelen ser mejores títulos de apartado que los que pensaste tú. Esta observación no reemplaza las pruebas con usuarios, pero cuesta poco y enseña mucho antes de publicar.

## Fuentes

- W3C, EPUB 3.3, Recomendación. Qué respalda: la obligatoriedad del documento de navegación, las reglas de la lista de páginas y de los puntos de referencia y el atributo `hidden` (oficial, consultada el 2026-12-26).
- W3C, EPUB Accessibility 1.1. Qué respalda: cuándo es conveniente la navegación por páginas y la identificación de la fuente de paginación (oficial, consultada el 2026-12-26).
- W3C, Digital Publishing WAI-ARIA Module. Qué respalda: los roles para notas, llamadas, regresos y saltos de página (sugerida, no consultada en esta versión).
- W3C, Web Content Accessibility Guidelines (WCAG) 2.2. Qué respalda: que la estructura y el propósito de los enlaces se puedan determinar (oficial, consultada el 2026-12-26).
- The Chicago Manual of Style. Qué respalda: convenciones sobre índices, notas y remisiones en publicaciones (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

La navegación continúa lo que viste en EPUB: estructura y paquete y traduce al medio digital lo que aprendiste en Índice, tabla de contenido y paginación. Los encabezados que la sostienen son el asunto de Estructura semántica y orden de lectura. En la siguiente clase, Imágenes, fuentes y multimedia en EPUB, incorporarás al libro los recursos que no son texto, cuidando su peso, su licencia y sus alternativas.

---

<div align="center">

**[← Clase 26.04](../../26/04/README.md) · [📘 Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.06 →](../../26/06/README.md)**

[⏮ Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [Bloque 27 ⏭](../../../partes/27-metadatos-identificadores-y-descubribilidad.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
