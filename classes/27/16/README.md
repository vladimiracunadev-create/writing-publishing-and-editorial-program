<div align="center">

# 📗 Clase 27.16 — Metadatos de accesibilidad y de derechos

**Bloque 27 · Metadatos, identificadores y descubribilidad · clase 16 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 27.15](../../27/15/README.md) · [📘 Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 27.17 →](../../27/17/README.md)**

[⏮ Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [Bloque 28 ⏭](../../../partes/28-publicacion-cientifica-y-editorial-academica.md)

</div>

---

**Roles que más usan esta parte:** [Redactor/a y copywriter](../../../roles/redactor-copywriter.md) · [Indexador/a y documentalista](../../../roles/indexador-documentalista.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md) · [Especialista en metadatos e ONIX](../../../roles/especialista-metadatos-onix.md) · [Bibliotecario/a y catalogador/a](../../../roles/bibliotecario-catalogador.md)

## Antes de empezar

En el bloque de publicación digital viste cómo se construye un EPUB accesible y por qué la estructura, los textos alternativos y la navegación importan. En este bloque has visto cómo viajan los datos de un libro y has aprendido a auditarlos. Ahora juntas dos familias de metadatos que tienen algo en común: son **promesas**. La accesibilidad dice a una persona qué podrá hacer con el archivo; los derechos dicen qué puede hacerse legalmente con la obra.

El caso es ficticio. La editorial Lumbre prepara la versión electrónica de *Aves de los humedales*, una guía con texto, sesenta fotografías, cuatro mapas y unos audios con cantos de aves. Un centro educativo pregunta si un alumno ciego podrá usarla y si el profesorado puede proyectar los mapas en clase. La editora, Nadia Ferrer, iba a contestar que sí a las dos cosas. No había comprobado ninguna.

Vas a producir `declaracion-accesibilidad-derechos.md`: la declaración de un título, con los valores que iría en el archivo y en la ficha comercial y, junto a cada afirmación, la evidencia que la sostiene.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar qué comunican los metadatos de accesibilidad y a quién le sirven.
2. Elegir valores de modos de acceso, funciones y riesgos a partir de la inspección del archivo.
3. Redactar un resumen de accesibilidad comprensible y sin afirmaciones que no puedas probar.
4. Distinguir titularidad, licencia, territorio de venta y restricciones de uso en la ficha.
5. Registrar la evidencia de cada declaración y decidir cuándo caduca.
6. Reconocer cuándo una cuestión exige consejo especializado.

No aprenderás aquí a hacer accesible un archivo, que requiere el trabajo del bloque de publicación digital, sino a contar con exactitud lo que ese trabajo consiguió y lo que no.

## Por qué importa

Una persona ciega o con baja visión que compra un libro electrónico apoyándose en una declaración falsa descubre el problema después de pagar. Un centro que adquiere cien licencias creyendo que las imágenes tienen descripción tiene que improvisar adaptaciones. Declarar de más es peor que no declarar, porque sustituye una duda que se puede aclarar por una confianza que no se merece.

Con los derechos ocurre algo parecido. Una ficha que ofrece un libro para su venta en un territorio donde no tienes permiso, o que anuncia una licencia abierta sobre fotografías que no son tuyas, crea un problema que no se resuelve corrigiendo el texto, porque otras personas pueden haber actuado confiando en él.

Además, la accesibilidad de ciertos productos y servicios, entre ellos los libros electrónicos, está regulada en algunos lugares. En la Unión Europea, la Directiva (UE) 2019/882 sobre requisitos de accesibilidad de productos y servicios se aplica desde el 28 de junio de 2025, con excepciones y plazos transitorios que dependen del caso y de su transposición nacional. Si te afecta, consúltalo con quien conozca la ley aplicable; esto no es asesoría legal.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Modos de acceso | Indican por qué sentidos llega el contenido | Quien lee sabe si puede percibirlo |
| Funciones | Enumeran ayudas incluidas | Permiten buscar libros que las tengan |
| Riesgos | Avisan de elementos que pueden dañar | Protegen antes de abrir |
| Licencia y territorio | Delimitan usos y ventas | Evitan conceder lo que no se tiene |
| Evidencia | Une cada afirmación a una comprobación | Hace honesta y revisable la declaración |

## La idea, paso a paso

### Dos familias, una misma regla

![Comparación entre metadatos de accesibilidad, que describen el archivo, y metadatos de derechos, que describen permisos](../../../assets/diagramas/clases/27-16-2.svg)

La comparación separa lo que describe el archivo de lo que describe permisos. Sostiene que se comprueban de formas distintas: la accesibilidad inspeccionando el contenido; los derechos revisando contratos, licencias y autorizaciones. Deja de valer cuando se cruzan, por ejemplo cuando una protección técnica contra copias impide que un lector de pantalla lea el texto: entonces una decisión sobre derechos cambia la accesibilidad, y las dos declaraciones deben revisarse juntas.

La regla común es sencilla de decir y exigente de cumplir: **declara solo lo que puedes comprobar**. Cuando no lo sabes, el silencio o el reconocimiento de la duda es más útil que una suposición optimista.

### Para quién se escriben los metadatos de accesibilidad

Sirven a tres lectores. A la **persona** que decide si el libro le servirá, que necesita una explicación clara. A la **máquina** de una tienda o una biblioteca, que necesita valores normalizados para filtrar y mostrar. Y a las **instituciones** que compran y deben justificar que cumplen sus propios requisitos.

Por eso conviven dos formas: campos con valores de un vocabulario y un resumen en lenguaje corriente. Los campos permiten buscar «libros con texto alternativo»; el resumen explica que las fotografías tienen descripción breve y los mapas no.

La especificación EPUB Accessibility 1.1 del W3C, consultada en su recomendación de octubre de 2024, exige para la información de descubrimiento declarar los modos de acceso, las funciones de accesibilidad y los riesgos, y recomienda añadir un resumen y los modos de acceso suficientes. Las propiedades proceden del vocabulario de schema.org y se escriben en el archivo de paquete del EPUB.

### Modos de acceso y modos suficientes

El **modo de acceso** dice qué capacidades de percepción hacen falta para el contenido tal como está: textual, visual, auditivo, entre otros. *Aves de los humedales* tiene texto, fotografías y audios: textual, visual y auditivo.

El **modo de acceso suficiente** responde a otra pregunta: ¿con qué combinación de modos se puede obtener todo lo esencial? Si las fotografías y los mapas tienen alternativas textuales que transmiten la información y los audios van acompañados de una transcripción o descripción, bastaría el modo textual. Si los mapas no tienen alternativa, el texto no es suficiente, porque se pierde información.

**Ejemplo.** Nadia comprueba que las sesenta fotografías tienen descripción, pero dos mapas solo tienen como alternativa la palabra «mapa». No puede declarar que el modo textual es suficiente. La lista de modos de acceso no cambia al arreglarlo; lo que cambia es lo que puede prometer como suficiente.

**Límite.** Decidir si una alternativa transmite la información es un juicio, no una comprobación mecánica. Un validador ve que hay texto alternativo, no que diga lo importante.

### Las funciones de accesibilidad

Las **funciones** son ayudas presentes en el contenido. El vocabulario incluye, entre otras, textos alternativos, descripciones largas, tabla de contenidos navegable, orden de lectura, navegación estructural mediante encabezados, posibilidad de transformar la presentación del texto, saltos de página equivalentes a la edición impresa, fórmulas en un formato accesible y audio sincronizado con el texto.

Cada una se declara cuando está realmente y de forma suficiente. Tabla de contenidos significa que existe y que sus enlaces llevan donde dicen. Navegación estructural significa que los encabezados marcan la jerarquía, no que haya texto en negrita grande. Transformación de la presentación significa que quien lee puede cambiar tamaño, fuente y espaciado sin que el contenido se rompa, lo que no ocurre en una maquetación fija.

Declarar «texto alternativo» con la mitad de las imágenes vacías engaña aunque la etiqueta, técnicamente, exista en alguna. Si la función es parcial, explícalo en el resumen y valora no declarar el valor.

Una imagen puramente decorativa, como una viñeta, lleva el texto alternativo vacío a propósito para que el lector de pantalla la salte. Eso es correcto y no cuenta como falta.

### Riesgos

Los **riesgos** avisan de elementos que pueden causar daño o malestar a algunas personas: destellos, simulación de movimiento, sonidos. Se declara cuando existen y también cuando se ha comprobado que no existen. Si no se ha comprobado, hay un valor para decir que se desconoce.

No confundas «no lo he pensado» con «no hay». En *Aves de los humedales* los audios suenan solo cuando la persona pulsa; Nadia revisa que ninguno se active solo y que no haya animaciones. Con esa revisión puede declarar ausencia de destellos y de simulación de movimiento. Sobre el sonido, decide según lo que comprobó y lo explica.

### El resumen de accesibilidad

El **resumen** es un texto breve en lenguaje claro. Dice qué ayudas hay, qué falta y, si procede, contra qué norma se evaluó. No es un texto de ventas.

Compara:

> «Este libro es totalmente accesible y cumple todos los estándares».

> «Texto reajustable con encabezados e índice navegable. Las fotografías tienen descripción breve. Dos de los cuatro mapas no tienen descripción equivalente. Los audios de cantos tienen nombre de la especie pero no transcripción fonética».

El primero no dice nada comprobable y usa un absoluto. El segundo permite a una persona decidir. Además reconoce carencias, que es precisamente lo que hace creíbles las demás afirmaciones.

### Conformidad: decir que se cumple una norma

Declarar **conformidad** es más fuerte que enumerar funciones: afirma que el contenido cumple los requisitos de una especificación en un nivel. La especificación consultada define la forma de la declaración, que nombra la versión de EPUB Accessibility, la versión de las pautas WCAG y el nivel, por ejemplo «EPUB Accessibility 1.1 - WCAG 2.2 Level AA». Pide además indicar quién realizó la evaluación.

No escribas esa frase porque el validador automático no muestre errores. Las herramientas detectan una parte de los problemas; la conformidad exige también revisión humana de cosas como la calidad de las alternativas o el orden de lectura. Si no se hizo esa evaluación completa, no declares conformidad. Declarar funciones concretas comprobadas sigue siendo valioso.

### Del archivo a la ficha comercial

En el paquete de un EPUB estas propiedades se escriben como elementos de metadatos con el prefijo de schema. Un fragmento ilustrativo:

```xml
<meta property="schema:accessMode">textual</meta>
<meta property="schema:accessMode">visual</meta>
<meta property="schema:accessMode">auditory</meta>
<meta property="schema:accessibilityFeature">tableOfContents</meta>
<meta property="schema:accessibilityFeature">readingOrder</meta>
<meta property="schema:accessibilityFeature">alternativeText</meta>
<meta property="schema:accessibilityHazard">noFlashingHazard</meta>
<meta property="schema:accessibilitySummary">Texto reajustable con índice navegable. Dos mapas sin descripción equivalente.</meta>
```

El fragmento es un ejemplo incompleto del caso ficticio: un archivo real necesita el resto de metadatos del paquete y sus valores deben salir de la inspección.

En la ficha comercial en ONIX, la accesibilidad se expresa con características de la forma del producto cuyos valores salen de una lista de códigos específica. En la lista consultada hay códigos para el resumen, para la especificación cumplida (por ejemplo EPUB Accessibility 1.1), para funciones como la navegación por tabla de contenidos, el orden de lectura único o las descripciones alternativas breves, para las versiones y niveles de WCAG, para quién certifica y para declarar que la accesibilidad se desconoce o que es limitada. También para excepciones previstas en la legislación europea.

Archivo y ficha deben decir lo mismo. Si la tienda muestra «con descripciones» porque la ficha lo dice y el archivo que se descarga es una versión anterior sin ellas, el problema es el mismo que mentir.

### Quién puede hacer qué: la titularidad

Los metadatos de derechos empiezan por quién es titular y en virtud de qué. La autora de un texto y quien lo publica pueden no ser la misma persona en cuanto a derechos: un contrato puede ceder o licenciar ciertos usos durante un tiempo y en unos territorios. Las fotografías, mapas, audios y traducciones pueden tener titulares propios.

La ficha suele incluir un **aviso de derechos**, como el símbolo de copyright con año y nombre. Ese aviso informa; no crea derechos que no existan y, según el país, puede no ser necesario para que la obra esté protegida. La duración y el alcance de la protección dependen de la ley aplicable.

Antes de declarar, haz un inventario de componentes. Texto: autora, con contrato. Fotografías: dos fotógrafos, con permiso escrito para libro impreso y electrónico. Mapas: elaborados a partir de datos de un tercero, con sus condiciones. Audios: grabaciones de una fonoteca con licencia. Cada componente tiene un permiso con un alcance, y el libro solo puede prometer lo que permite el más restrictivo para cada uso.

### Territorios y restricciones de venta

Los **derechos de venta** dicen en qué países se puede vender el producto y con qué exclusividad. Un sistema comercial necesita saberlo para no ofrecer el libro donde no corresponde. En ONIX hay un bloque dedicado a ello, que distingue venta exclusiva, no exclusiva y exclusión.

«Todo el mundo» es una afirmación fuerte. Si tu contrato de traducción solo cubre ciertos países, declarar el mundo entero invita a una venta que no puedes autorizar. Y si no sabes el alcance, la respuesta es revisar el contrato, no elegir la opción más cómoda.

### Licencias abiertas y usos permitidos

Una **licencia** es un permiso con condiciones. Algunas obras se publican con licencias Creative Commons, que permiten ciertos usos sin pedir autorización: la atribución es condición común, y las variantes añaden compartir igual, uso no comercial o sin obras derivadas. Existe además una dedicación al dominio público llamada CC0.

Dos cuidados. Estas licencias no se retiran respecto de quienes ya recibieron la obra bajo ellas, de modo que la decisión pesa. Y solo puedes licenciar lo que es tuyo o lo que tienes permiso para licenciar: si las fotografías no lo permiten, la licencia del libro debe excluirlas de forma visible.

Los identificadores normalizados de licencia, como la dirección oficial de cada una, evitan ambigüedades: «uso libre» no es una licencia.

### Protección técnica y accesibilidad

La protección técnica contra la copia, conocida como **DRM**, es un dato que afecta al uso. Puede limitar en cuántos dispositivos se abre o si se puede copiar texto. Algunas configuraciones dificultan las tecnologías de apoyo. Declara si el archivo la lleva y prueba, con las aplicaciones previstas, que la lectura con voz funciona. Una restricción que la persona descubre al intentar usar el libro es una mala sorpresa que un dato habría evitado.

### La evidencia

Cada afirmación necesita un rastro: qué se comprobó, con qué herramienta o método, en qué versión del archivo, quién y cuándo, y con qué resultado. Para derechos, el documento que lo sostiene: contrato, permiso escrito, licencia.

La evidencia tiene fecha de caducidad en la práctica. Si cambias el archivo, la comprobación de accesibilidad de la versión anterior no cubre la nueva. Si un permiso vence, el derecho que declaraste desaparece. Anota el vencimiento en el calendario.

![Cuatro cuadrantes que cruzan si algo está comprobado con si se cumple, para decidir qué se declara](../../../assets/diagramas/clases/27-16-3.svg)

El cuadro cruza lo que has comprobado con lo que se cumple. Sostiene que la zona peligrosa es la de creer cumplir sin haber comprobado, porque se parece mucho al primer cuadrante desde fuera. Deja de valer para las cumplimentaciones parciales: cuando algo se cumple a medias, no hay cuadrante, hay que describirlo en el resumen.

### El recorrido completo de una declaración

![Secuencia de cinco pasos: inspeccionar el archivo, anotar evidencia, decidir qué se puede afirmar, declarar y revisar tras cambios](../../../assets/diagramas/clases/27-16-1.svg)

La secuencia muestra que la declaración es el cuarto paso y no el primero. Se ve que cada afirmación llega precedida de una inspección y una nota de evidencia, y que el ciclo se reabre cuando cambia el archivo. Sostiene una disciplina de trabajo: si te piden la declaración antes de haber mirado, la respuesta es un plazo. No representa el proceso de arreglar el archivo, que ocurre entre la inspección y la declaración y puede llevar varias vueltas; tampoco sirve para los permisos, que se comprueban con documentos y no leyendo el libro.

### Cómo se inspecciona sin ser experto

No necesitas dominar la especificación para descubrir muchos problemas. Hay pruebas al alcance de cualquiera con un poco de paciencia, y cada una responde a una pregunta concreta.

Abre el índice y pulsa cada entrada: ¿llega donde dice? Activa la función de voz y deja que lea un capítulo: ¿anuncia los títulos como títulos, salta los adornos, lee las notas en un momento razonable? Aumenta el tamaño del texto al máximo: ¿se reorganiza o se corta? Cambia a fondo oscuro: ¿desaparece algún texto o gráfico? Mira cada imagen y tápala: ¿la descripción te permite saber lo que necesitabas saber? Busca las tablas: ¿puedes entender a qué columna pertenece cada dato cuando se leen en voz alta?

Anota cada respuesta, incluidas las favorables. Estas pruebas no equivalen a una evaluación completa de conformidad ni sustituyen a quien usa a diario una tecnología de apoyo, pero te dan evidencia para declarar funciones concretas y para no declarar las que fallan. Además enseñan algo que ningún informe automático enseña: cómo suena tu libro.

### Imágenes, mapas y tablas: el juicio sobre la alternativa

Escribir una alternativa textual es decidir qué información aporta la imagen en ese contexto. La misma fotografía de una garza pide cosas distintas según el capítulo: en el de identificación, el color del pico y la forma de las patas; en el de hábitat, que está en aguas poco profundas entre juncos. Una alternativa que dice «foto de un ave» no sustituye nada.

Los mapas y gráficos complejos suelen necesitar dos niveles: una alternativa corta que diga qué es y una descripción larga, en el propio texto o enlazada, que transmita relaciones, por ejemplo qué zonas tienen nidificación y cómo se sitúan respecto del río. Si esa información ya está en el texto contiguo, la alternativa puede remitir a él.

Una tabla escrita como imagen es un obstáculo: no se puede recorrer ni ampliar bien. Declarar descripciones largas cuando solo hay una frase genérica es otra forma de declarar de más.

### Formatos distintos, declaraciones distintas

La declaración es de un producto concreto. El EPUB reajustable, el PDF, la edición en audio y el libro impreso del mismo título tienen características diferentes y no comparten ficha de accesibilidad.

Un PDF puede estar etiquetado, con estructura que un lector de pantalla interpreta, o ser una sucesión de páginas sin orden accesible. Existe una norma de accesibilidad para PDF, conocida como PDF/UA, y la lista de códigos de ONIX consultada tiene entradas para sus dos partes. La misma prudencia que con EPUB: declarar conformidad exige haber evaluado contra esa norma.

Un audiolibro es accesible para quien no ve la página, y puede no serlo para quien no oye o necesita navegar con precisión. Decir que un audiolibro es «la versión accesible» de un libro con fotografías omite que las fotografías no están. Declara navegación por capítulos si existe y di qué pasa con el material visual.

En el libro impreso, las características relevantes son otras: tamaño de letra, contraste, papel con brillo, encuadernación que se abre plana. Los formatos comerciales permiten describir algunas; lo que no tenga código puede explicarse en texto.

### Excepciones legales y cómo no usarlas

Algunas normas prevén excepciones, por ejemplo cuando cumplir supone una carga desproporcionada o cambiaría de forma sustancial el producto, y el tratamiento de las empresas muy pequeñas puede ser distinto. La lista de códigos de ONIX consultada incluye entradas para declarar varias excepciones europeas. Que exista el código no significa que te corresponda. Acogerse a una excepción es una decisión jurídica con requisitos y, normalmente, documentación que justifique por qué se aplica; consúltala con quien conozca la ley que te afecta. No la marques para evitar el trabajo de comprobar.

Distinto es lo que ocurre con las excepciones de derechos de autor en favor de personas con discapacidad, que en varios países permiten a entidades autorizadas producir copias accesibles. Su alcance y sus beneficiarios dependen de la ley. No las presentes como un permiso general para copiar.

### Derechos que caducan y que cambian

Los permisos tienen fechas. Un contrato de cesión puede durar cinco años; una licencia de imagen puede limitarse a cierta tirada o a ciertos formatos; una autorización de audio puede renovarse cada año. Cuando vencen, el producto que los usa puede tener que retirarse, modificarse o renegociarse.

Por eso la ficha de derechos no es un campo fijo, sino un registro con fechas y alertas. Anota quién la revisa, con cuánta antelación y qué pasa si no se renueva. Si el libro cambia de titular o de editorial, los derechos se revisan de nuevo antes de actualizar los metadatos, y el orden importa: primero el documento, después el dato.

También hay obras sin titular localizable o en las que se discute quién lo es. No las declares como libres porque nadie responde. La respuesta depende de la ley aplicable y merece consejo especializado.

### Quién responde por cada declaración

Una declaración sin responsable se queda vieja sin que nadie lo note. Reparte tres papeles, aunque los ocupe la misma persona. Quien **comprueba** inspecciona el archivo o reúne los permisos y deja la evidencia. Quien **aprueba** decide qué se publica con esa evidencia y puede decir que no. Quien **mantiene** vigila los cambios, los vencimientos y las quejas.

Conviene además fijar cuándo se hace cada cosa. La inspección de accesibilidad va sobre el archivo final y antes de cargar la ficha; si se hace sobre una versión anterior, algo puede haberse roto después. Los permisos se piden antes de maquetar, no cuando el libro está listo, porque sustituir un mapa al final cuesta mucho más. Y el contacto para dudas de accesibilidad se publica junto a la declaración, para que quien encuentre un problema sepa a quién escribir.

## Ejemplo guiado

### Caso: la declaración de Aves de los humedales

Todo lo que sigue es ficticio.

**Paso 1, inventario.** Nadia lista componentes: texto, 60 fotografías, 4 mapas, 24 audios, índice, glosario.

**Paso 2, inspección.** Pasa un comprobador automático, que no informa errores de estructura. Luego recorre el libro con un lector de pantalla y con el texto ampliado. Descubre que dos mapas dicen solo «mapa», que un cuadro de especies se lee como texto suelto sin encabezados de columna y que los audios se activan solo al pulsarlos, pero sus botones se anuncian como «botón».

**Paso 3, arreglar lo posible.** Pide descripciones para los mapas, corrige la tabla y nombra cada botón con la especie. Vuelve a comprobar. Los audios siguen sin transcripción del canto; decide describirlos en palabras cuando haya quien pueda hacerlo y, mientras, decirlo.

**Paso 4, decidir qué declarar.** Antes, su borrador decía:

> «EPUB accesible, conforme a todas las normas, apto para personas ciegas».

Después:

> «Texto reajustable con encabezados, índice navegable y orden de lectura coherente. Fotografías y mapas con descripción. La tabla de especies tiene encabezados de columna. Los audios de cantos se identifican por la especie, sin descripción escrita del sonido. No se ha realizado una evaluación completa de conformidad».

**Paso 5, derechos.** Revisa los permisos. Uno de los fotógrafos autorizó impreso y electrónico solo en dos países. Los mapas se pueden reproducir con atribución. Los audios tienen licencia que no permite redistribuirlos sueltos. Nadia declara como territorio de venta de la versión electrónica los dos países, hasta negociar la ampliación, y avisa al centro educativo de que la proyección de mapas en clase depende de las condiciones de los mapas y de la ley aplicable, y que no puede prometerla sin revisarlas.

**Paso 6, respuesta al centro.** En lugar de «sí a todo», envía el resumen, las carencias, la fecha de la comprobación y una fecha para la siguiente revisión. El centro puede decidir con información.

La hoja de evidencia recoge, por ejemplo: «Descripciones de mapas: revisadas por dos personas en la versión 1.2 del archivo; resultado, cuatro de cuatro con nombres de lugares y relación espacial».

### Caso: la traducción que no cubre el audio

Segundo caso, inventado y más breve. La editorial Lumbre tiene un contrato de traducción para un ensayo que permite imprimirlo y publicarlo en formato electrónico en su país. Un año después alguien propone lanzar el audiolibro y cargarlo en la ficha como una edición más.

Nadia busca la cláusula y no menciona el audio. La respuesta correcta no es suponer que está incluido porque «es el mismo libro». Escribe al titular de los derechos, pide la autorización específica y, mientras no la tenga por escrito, no crea la ficha del producto, no le asigna fecha ni lo anuncia. Cuando llega el permiso, limitado a tres años, registra el vencimiento y declara el territorio que consta en él.

La lección: los derechos se piden por uso, y un metadato de producto es ya una oferta. Anunciar un formato para «ver si interesa» puede comprometer relaciones que cuesta recuperar.

## Práctica

### Taller: declarar solo lo comprobado

**Materiales.** Un EPUB de prueba propio o uno que tengas derecho a inspeccionar, un lector con función de voz o un lector de pantalla, un comprobador de accesibilidad si dispones de él, y los permisos o supuestos ficticios de cada componente.

**Tiempo.** Unos 100 minutos.

1. **Inventario (15 min).** Lista componentes y, para cada uno, origen y titular.
2. **Inspección (30 min).** Recorre índice, encabezados, imágenes, tablas y audios. Anota cada comprobación con su resultado.
3. **Valores (20 min).** Elige modos, funciones y riesgos solo de lo comprobado.
4. **Resumen (10 min).** Escribe el resumen con carencias incluidas.
5. **Derechos (15 min).** Para cada componente, permiso, alcance, territorio y vencimiento.
6. **Revisión (10 min).** Otra persona intenta refutar cada afirmación con la evidencia.

**Entregables.** `declaracion-accesibilidad-derechos.md` y `evidencia.md`.

## Ejercicios

### 1. Corrige un resumen

Reescribe «Libro 100 % accesible para todos».

**Criterio:** describe funciones concretas y al menos una limitación o el alcance de la comprobación. **Pista:** si no inspeccionaste nada, la respuesta honesta es que se desconoce.

### 2. Elige los modos

Un audiolibro con un cuadernillo de imágenes sin descripción: ¿qué modos de acceso tiene y cuál es suficiente?

**Criterio:** auditivo y visual; el auditivo solo es suficiente si las imágenes no aportan información necesaria o se describen en el audio. **Solución comentada:** la suficiencia depende del contenido, no del formato.

### 3. El permiso más restrictivo

Texto con licencia libre, fotografías con permiso solo para un país. ¿Qué declaras sobre la venta mundial?

**Criterio:** la venta del conjunto se limita o se sustituyen las fotografías. **Pista:** revisa qué se puede hacer con cada parte por separado.

### 4. Función dudosa

El índice existe pero tres enlaces llevan al capítulo equivocado. ¿Declaras tabla de contenidos?

**Criterio:** se corrige antes; si no se puede, no se declara como función y se explica. **Pista:** la etiqueta promete que funciona.

### 5. Caducidad

Haz un calendario de revisión para una declaración: qué eventos obligan a repetirla.

**Criterio:** al menos cuatro, incluyendo nueva versión del archivo, cambio de protección, vencimiento de permisos y cambio de norma. **Solución comentada:** cada evento debe tener un responsable.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Se declara conformidad porque el validador pasó | Se confunde estructura correcta con accesibilidad | Declarar funciones comprobadas y evaluar aparte |
| Resumen con absolutos | Se escribe como reclamo | Describir lo que hay y lo que falta |
| Ficha y archivo dicen cosas distintas | Se actualizó uno solo | Cambiar la fuente y regenerar ambos |
| Licencia abierta sobre material ajeno | No se inventariaron componentes | Excluir o sustituir lo que no se puede licenciar |
| Territorio mundial sin contrato que lo cubra | Opción por defecto | Derivar el territorio de los permisos |
| Permiso vencido que sigue declarado | No hay calendario | Registrar vencimientos y revisar |

El más grave es el primero, porque el daño lo sufre quien confió. Un validador mide lo que puede medir. No sabe si la descripción de un mapa sirve ni si el orden de lectura tiene sentido.

El segundo en importancia es declarar «ninguno» en riesgos sin haber mirado. Es una afirmación de seguridad y alguien puede abrir el libro confiando en ella.

## Autoevaluación

**1. ¿Qué diferencia hay entre modo de acceso y modo suficiente?**

<details><summary>Respuesta</summary>

El modo de acceso enumera las capacidades que el contenido emplea; el suficiente dice con qué combinación se obtiene todo lo esencial.

</details>

**2. ¿Por qué un resumen con limitaciones es mejor que uno solo positivo?**

<details><summary>Respuesta</summary>

Porque permite decidir y muestra que se comprobó. Ocultar carencias traslada el problema a quien compra.

</details>

**3. ¿Puedes declarar texto alternativo si las imágenes decorativas lo tienen vacío?**

<details><summary>Respuesta</summary>

Sí, si las informativas tienen alternativa suficiente; el texto vacío en las decorativas es correcto y permite saltarlas.

</details>

**4. ¿Qué significa que no se sepa si hay riesgos?**

<details><summary>Respuesta</summary>

Que no se ha comprobado. Debe declararse así si el formato lo permite, no afirmar que no los hay.

</details>

**5. ¿Qué limita el territorio de venta de un libro con varios componentes?**

<details><summary>Respuesta</summary>

El permiso más restrictivo de los componentes que incluye, además de los contratos sobre el texto.

</details>

**6. ¿Por qué se revisa la accesibilidad tras corregir una errata?**

<details><summary>Respuesta</summary>

Porque es un archivo nuevo. Una corrección pequeña suele bastar con una revisión acotada, pero hay que confirmar que no rompió estructura o enlaces y registrarlo.

</details>

**7. ¿Qué acompaña a una declaración de conformidad?**

<details><summary>Respuesta</summary>

La especificación y nivel evaluados, quién evaluó, cuándo y la evidencia que la sostiene.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Modo de acceso | access mode | Vía de percepción que el contenido requiere o emplea. |
| Texto alternativo | alternative text | Texto que sustituye a una imagen para quien no la ve. |
| Conformidad | conformance | Cumplimiento declarado de los requisitos de una especificación. |
| Riesgo de accesibilidad | accessibility hazard | Elemento del contenido que puede dañar o molestar, como destellos. |
| Licencia | licence | Permiso para usar una obra bajo condiciones. |
| Derechos de venta | sales rights | Territorios y modalidad en que puede venderse un producto. |
| DRM | digital rights management | Protección técnica que restringe usos de un archivo. |
| Evidencia | evidence | Registro que permite comprobar una afirmación. |

## Evidencia y criterio de aceptación

El artefacto es `declaracion-accesibilidad-derechos.md`: una declaración de accesibilidad y de derechos de un título, con la evidencia de cada afirmación.

Lista de verificación:

- Modos, funciones y riesgos proceden de una inspección fechada.
- El resumen menciona carencias y alcance.
- No se declara conformidad sin evaluación completa e identificación de quien evaluó.
- Cada componente tiene titular o permiso, alcance y vencimiento.
- Archivo y ficha coinciden.
- Se indica cuándo se revisará de nuevo.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Accesibilidad | Afirmaciones genéricas | Valores con comprobación | Revisión manual y carencias explicadas |
| Derechos | Aviso de copyright solo | Permisos por componente | Territorios y vencimientos derivados |
| Evidencia | Ausente | Por afirmación | Reproducible por un tercero |

## Límites

Esta clase no certifica accesibilidad ni enseña a evaluar WCAG a fondo. No es asesoría legal sobre propiedad intelectual, contratos, excepciones para personas con discapacidad, licencias ni la directiva citada: todo depende de la ley aplicable. Las especificaciones y listas de códigos se actualizan; anota la versión que usas.

Si usas inteligencia artificial para proponer textos alternativos, revísalos uno a uno: pueden describir lo que no está o ignorar lo esencial de un mapa. Declara su uso y no envíes material con derechos a servicios que no lo permitan. La accesibilidad se evalúa mejor con personas que usan tecnologías de apoyo; si puedes, invítalas y reconoce su trabajo, incluido su pago. Guarda los permisos en un lugar privado: contienen datos personales.

### ¿Tengo que declarar algo si no sé nada del archivo?

Es preferible decir que se desconoce a dejar que se interprete una ausencia como «sin problemas». Algunos formatos tienen un código para ello. Y añade un plan para comprobarlo.

### ¿Qué hago si alguien me dice que la declaración no es cierta?

Agradece el aviso y pide detalles: qué aplicación y tecnología de apoyo usó, en qué parte del libro y qué ocurrió. Intenta reproducirlo. Si tiene razón, corrige primero la declaración, porque eso se hace en minutos y detiene nuevas decisiones equivocadas, y luego planifica el arreglo del archivo. Si no consigues reproducirlo, no concluyas que se equivoca: puede tratarse de una combinación que no probaste. Anótalo, pregunta y deja constancia. Ofrece a quien compró una vía clara de respuesta y un contacto responsable.

### ¿Puede una editorial pequeña hacer todo esto?

Puede hacer una versión proporcionada. Un inventario de componentes en una hoja, seis pruebas manuales por libro, un resumen honesto y una carpeta de permisos no exigen un departamento. Lo que sí exigen es decidir quién responde por cada declaración y reservar tiempo en el calendario antes de publicar. Si no hay tiempo para comprobar, se declara menos, no más.

### ¿Se hereda la declaración en una reedición?

No automáticamente. Una reedición puede traer imágenes nuevas, otra maquetación o permisos distintos. Parte de la declaración anterior como lista de comprobación, verifica cada punto sobre el archivo nuevo y revisa los contratos. Lo que no vuelvas a comprobar no se copia.

### ¿Cómo se lo explico a quien no conoce estos términos?

Traduce cada valor a una frase sobre lo que la persona podrá hacer. En lugar de «orden de lectura», escribe que la voz recorre el texto en el orden en que se piensa leer. En lugar de «navegación estructural», que se puede saltar de un capítulo a otro y de un apartado a otro. En derechos, en lugar de «licencia no exclusiva», di qué se le permite hacer con el archivo y qué no, con las palabras de las condiciones y sin ampliarlas. Si una frase sencilla obliga a prometer más de lo que dice el dato técnico, la frase está mal. Pide a alguien de fuera que la lea y te cuente qué entendió que podía hacer: esa respuesta es la prueba de que el resumen comunica lo que declaras.

## Fuentes

- W3C, EPUB Accessibility 1.1, recomendación del 17 de octubre de 2024 (https://www.w3.org/TR/epub-a11y-11/). Qué respalda: la información de descubrimiento, la forma de la declaración de conformidad y la identificación de quien evalúa (oficial, consultada el 2026-12-26).
- EDItEUR, lista de códigos 196 de ONIX, detalles de accesibilidad de publicaciones electrónicas, emisión 75 (https://ns.editeur.org/onix/en/196). Qué respalda: los códigos de accesibilidad en la ficha comercial (oficial, consultada el 2026-12-26).
- W3C, Web Content Accessibility Guidelines (WCAG) 2.2. Qué respalda: los niveles de conformidad citados (sugerida, no consultada en esta versión).
- Unión Europea, Directiva (UE) 2019/882 sobre requisitos de accesibilidad de productos y servicios. Qué respalda: la existencia de obligaciones para libros electrónicos y su fecha de aplicación (sugerida, no consultada en esta versión).
- Creative Commons, textos oficiales de las licencias 4.0 y de CC0. Qué respalda: las condiciones de las licencias abiertas (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Esta clase continúa el bloque de publicación digital, EPUB y accesibilidad desde el lado de los datos y enlaza con Propiedad intelectual y derechos, donde los contratos y licencias se estudian a fondo. Usa Calidad de metadatos y auditoría para exigir evidencia y Metadatos para librerías y distribuidores para el territorio y la venta.

El siguiente paso es Metadatos en EPUB y PDF. Aquí has visto algunos metadatos que viven dentro del archivo; allí abrirás el paquete completo y las propiedades del documento para comprobar que lo de dentro no contradice a lo de fuera.

---

<div align="center">

**[← Clase 27.15](../../27/15/README.md) · [📘 Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 27.17 →](../../27/17/README.md)**

[⏮ Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [Bloque 28 ⏭](../../../partes/28-publicacion-cientifica-y-editorial-academica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
