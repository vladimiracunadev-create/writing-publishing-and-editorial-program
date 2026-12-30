<div align="center">

# 📗 Clase 24.03 — Kindle y ebook

**Bloque 24 · Autopublicación y plataformas online · clase 3 de 25**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 24.02](../../24/02/README.md) · [📘 Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.04 →](../../24/04/README.md)**

[⏮ Bloque 23](../../../partes/23-premios-literarios-certamenes-internacionales-y-oportunidade.md) · [Bloque 25 ⏭](../../../partes/25-software-y-produccion-editorial.md)

</div>

---

**Roles que más usan esta parte:** [Autor/a independiente (autopublicado)](../../../roles/autor-independiente.md) · [Publisher y fundador/a de microeditorial](../../../roles/publisher-microeditor.md)

## Antes de empezar

En la clase anterior viste cómo entra un libro en KDP y que la vista previa no garantiza calidad. Ahora miras el objeto digital: qué es un ebook por dentro y cómo se prepara para pantallas y aplicaciones que tú no eliges. Lo que aprendas vale para cualquier tienda, no solo para Kindle.

El caso conductor es inventado. Bárbara Benítez tiene una novela en un procesador de textos. Para marcar capítulos agrandó la letra y puso negrita; para empezar página nueva pulsó la tecla de salto de línea muchas veces; las sangrías las hizo con espacios. En su computador se ve impecable. Convierte el archivo y lo abre en el teléfono: los capítulos empiezan a mitad de pantalla, no hay índice, las sangrías bailan y una escena separada por un asterisco queda sola al pie.

Vas a producir un archivo llamado `informe-ebook.md`, acompañado de un ebook de prueba revisado en tres aplicaciones o dispositivos de lectura distintos, con el registro de fallos y correcciones.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar qué es un ebook reflowable y en qué se diferencia de una página fija.
2. Preparar un manuscrito con estructura semántica en lugar de apariencia manual.
3. Construir un índice navegable, enlaces internos y notas que funcionen.
4. Incorporar imágenes con texto alternativo y decidir qué hacer con tablas y contenidos complejos.
5. Probar un ebook en tres entornos con ajustes distintos y registrar los fallos.
6. Decidir cuándo un libro no es buen candidato para un ebook reflowable.

## Por qué importa

El ebook cuesta poco de reproducir, se entrega al instante, ocupa nada en una mochila y permite a muchas personas ampliar la letra, cambiar el contraste o escuchar el texto. Para algunos lectores es la única forma cómoda de leer. Ese potencial se pierde cuando el archivo imita una página de papel a base de trucos.

Además, un ebook defectuoso se devuelve, recibe reseñas sobre el formato y puede ser señalado por la tienda. Los errores no se ven en tu pantalla porque tu pantalla es solo una de miles de combinaciones posibles.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Reflujo | El texto se recompone según pantalla y ajustes | No hay páginas fijas que controlar |
| Semántica | Cada elemento se marca por lo que es | La aplicación puede mostrarlo y navegarlo bien |
| Navegación | Índice y enlaces conectan partes | Permite orientarse sin hojear |
| Imágenes y tablas | No se adaptan como el texto | Son la fuente habitual de fallos |
| Accesibilidad | Estructura, alternativas y orden de lectura | Permite leer con tecnologías de apoyo |
| Pruebas | Varios lectores y ajustes | Revela lo que una sola pantalla oculta |

## La idea, paso a paso

### Qué es un ebook

Un **ebook** es un libro en forma de archivo que se lee con una aplicación o un dispositivo. El formato abierto de referencia es **EPUB**, cuyo estándar mantiene el consorcio de la web, el W3C. En esencia, un EPUB es un paquete comprimido que contiene documentos parecidos a páginas web, imágenes, hojas de estilo, un índice de navegación y un archivo que declara qué hay dentro y en qué orden se lee.

Las tiendas pueden aceptar EPUB y convertirlo a su formato interno. Amazon, por ejemplo, usa formatos propios para Kindle a partir de lo que cargas. No necesitas conocerlos: necesitas entregar un archivo bien estructurado y revisar el resultado.

Un PDF no es lo mismo. Conserva la página tal como se diseñó, lo que es útil para imprimir y molesto en un teléfono. Verás los archivos con detalle más adelante en este bloque.

### Reflujo: perder el control de la página

En un ebook **reflowable**, o de texto fluido, no existen páginas fijas. La aplicación calcula en cada momento cuánto texto cabe, según el tamaño de la pantalla, la letra, los márgenes, el interlineado y la orientación que eligió el lector. Lo que en tu archivo estaba en la página doce puede estar en la pantalla treinta o en la siete.

De aquí salen reglas. No puedes pedir que el lector vea «la tabla de la izquierda». No puedes confiar en saltos de línea para separar capítulos. No puedes alinear columnas con espacios. No conviene fijar el tipo de letra ni el tamaño en unidades absolutas, porque quien necesita ampliar lo necesita de verdad.

Cuesta aceptarlo si te gusta la maqueta. La compensación es que el mismo libro funciona para una persona con visión reducida en una tableta y para otra que lee en el autobús.

![Comparación entre un ebook reflowable, que se adapta a la pantalla, y uno de diseño fijo, que conserva la posición de cada elemento](../../../assets/diagramas/clases/24-03-1.svg)

La comparación muestra dos contratos distintos con el lector. El reflowable promete adaptación a cambio de control; el diseño fijo promete composición a cambio de adaptación. La mayoría de las novelas y ensayos de texto piden lo primero. La frontera no es absoluta: hay libros mixtos, y un reflowable puede incluir imágenes grandes bien tratadas.

### Semántica: decir qué es cada cosa

**Marcar semánticamente** es indicar la función de cada elemento: esto es un título de capítulo, esto un párrafo, esto una cita, esto una lista, esto una nota. La apariencia se define aparte, en estilos.

En un procesador de textos la herramienta son los **estilos**. En vez de poner negrita grande a un título, le aplicas «Título 1». En vez de sangrar con espacios, defines la sangría en el estilo del párrafo. Para que un capítulo empiece en pantalla nueva, configuras el salto de página en el estilo del título o insertas un salto de página, no una fila de líneas vacías.

Las consecuencias son enormes. El convertidor construye el índice a partir de los títulos. El lector de pantalla puede saltar de capítulo en capítulo. Puedes cambiar toda la apariencia en un solo lugar. Y el mismo maestro sirve para exportar varios formatos.

Ejemplo. Bárbara aplica estilos: título de capítulo, primer párrafo sin sangría, párrafo normal, separador de escena. Contraejemplo: texto que «parece» título porque está centrado y grande; para la máquina es un párrafo más y no aparecerá en el índice.

Los separadores de escena merecen cuidado. Una línea en blanco puede desaparecer en la conversión o caer al final de una pantalla y volverse invisible. Es más seguro un signo visible, centrado, con su propio estilo.

### Estilos de una novela, uno por uno

Para que la idea no quede en abstracto, este es un juego mínimo de estilos para un texto narrativo, con la razón de cada uno.

**Título de capítulo**, como encabezado de nivel 1, con salto de página previo: alimenta el índice. **Subtítulo**, nivel 2, solo si el libro tiene apartados reales. **Primer párrafo**, sin sangría, porque tras un título la sangría no separa nada. **Párrafo corriente**, con sangría de primera línea y sin espacio entre párrafos, que es la costumbre en narrativa; en ensayo técnico puede preferirse espacio y sin sangría, pero no ambas cosas. **Separador de escena**, centrado, con un signo visible. **Cita o carta**, con margen a ambos lados, para que se distinga sin depender de la cursiva. **Lista**, hecha con la función de listas y no con guiones escritos a mano.

Las cursivas y negritas puntuales sí se aplican al texto, con moderación, porque expresan énfasis o títulos de obras. Lo que no debe hacerse es usarlas para fabricar jerarquías.

Deja que el lector mande en lo demás. Si tu hoja de estilos impone color de texto y color de fondo, en modo oscuro puede aparecer texto negro sobre negro. Lo prudente es no fijar colores salvo que tengan una función, y aun entonces acompañarlos de otra señal.

### Caracteres, idioma y puntuación

Usa los caracteres correctos: la raya de diálogo en español, las comillas que elijas de forma uniforme, los signos de apertura. Declara el idioma del libro y marca los fragmentos en otra lengua cuando sea posible, porque afecta la división de palabras, el diccionario y la voz del lector de pantalla.

No insertes guiones para partir palabras a mano: al reacomodar el texto aparecerán en medio de una línea. Evita los espacios múltiples y las tabulaciones. Antes de convertir, activa la vista de caracteres no imprimibles y mira qué hay realmente en tu archivo: a menudo sorprende.

### Qué hay dentro

Un ebook bien hecho combina cuatro cosas: contenido con estructura, un orden de lectura y navegación, metadatos y estilos.

![Cuatro capas de un libro electrónico desde el contenido con estructura hasta la presentación, pasando por navegación y metadatos](../../../assets/diagramas/clases/24-03-2.svg)

Las capas sirven para diagnosticar. Si el índice falla, mira la estructura antes que los estilos. Si un lector de pantalla lee en desorden, mira la secuencia. La figura es un esquema de funciones, no el árbol de archivos de un EPUB, que tiene sus propias reglas técnicas.

### Navegación, enlaces y notas

El **índice de navegación** es el menú que la aplicación ofrece para saltar entre partes. Conviene que incluya capítulos y apartados importantes, con nombres que se entiendan fuera de contexto. Puede haber además un índice visible dentro del texto, con enlaces.

Los **enlaces internos** llevan de un punto a otro: una remisión a un capítulo, una nota, un término del glosario. Las notas al pie del papel no existen como tales en un texto fluido; suelen convertirse en notas enlazadas, con ida y vuelta. Prueba ambas direcciones. Una nota que te lleva y no te devuelve deja al lector perdido.

El índice alfabético con números de página pierde sentido sin páginas. Puede rehacerse con enlaces, lo que es trabajo, o sustituirse por la búsqueda de la aplicación, que no distingue entre una mención y un tratamiento. En un libro de consulta, esa diferencia importa.

Los enlaces externos caducan. Incluye solo los necesarios, con un texto que diga adónde llevan, y recuerda que algunas tiendas restringen enlaces a competidores.

### Páginas iniciales y finales

El libro impreso abre con portadilla, portada, créditos y a veces varias páginas en blanco. En una pantalla, cada una es un toque más antes de llegar al texto, y muchas tiendas muestran a quien explora una muestra del comienzo. Si la muestra se gasta en dedicatorias, agradecimientos largos y un índice de tres pantallas, el posible comprador decide sin haber leído una línea de tu novela.

Conserva lo necesario al inicio: título, autoría y créditos breves. Lleva agradecimientos, notas extensas y publicidad de otros libros al final. Elimina las páginas en blanco y las referencias a «la página siguiente» o «véase la página 40», que no significan nada: cámbialas por enlaces o por el nombre del apartado.

En las páginas finales puedes invitar a suscribirte o a conocer otro libro. Hazlo una vez y con medida, y comprueba las restricciones de la tienda sobre enlaces y promociones.

La **cubierta** del ebook es una imagen que se verá sobre todo pequeña. Debe leerse el título en miniatura y sobrevivir a una pantalla en grises. Prueba reducirla hasta el ancho de un pulgar. Sigue las medidas y proporciones que pida cada tienda, que conviene consultar en la fuente y anotar con fecha.

### Imágenes

Una imagen no refluye: se escala. En una pantalla pequeña, un mapa con rótulos diminutos queda ilegible. Prepara imágenes con resolución suficiente, recorte limpio y rótulos grandes, y considera dividir una figura compleja en varias. Vigila el peso: imágenes enormes vuelven lento el libro y, en algunas condiciones de venta, afectan el ingreso.

Cada imagen informativa necesita **texto alternativo**: una descripción que transmite su función a quien no la ve. No es el pie de foto ni el nombre del archivo. Para un plano: «Plano de la casa: la cocina comunica con el patio por una única puerta, al fondo». Las imágenes puramente decorativas se marcan para que se ignoren.

No pongas texto dentro de una imagen si puede ser texto. Una carta escaneada de tu novela no se puede ampliar bien ni escuchar; escríbela con un estilo propio.

### Tablas, poesía y otros casos difíciles

Las tablas anchas sufren en pantallas estrechas. Opciones: reducir columnas, convertir la tabla en una serie de fichas o dividirla. Evita convertirla en imagen.

En poesía, el verso es una unidad. Si la línea no cabe, la aplicación la partirá; conviene un estilo con sangría francesa, de modo que la continuación se distinga de un verso nuevo. Las disposiciones visuales complejas quizá pidan diseño fijo o el papel.

El código, las fórmulas, los guiones de teatro y los cómics plantean sus propios problemas. Pregunta siempre qué se rompe si la letra se duplica.

### Accesibilidad

La **accesibilidad** consiste en que personas con distintas capacidades y tecnologías puedan leer. No es un añadido: casi todo lo que hace accesible un ebook mejora la lectura de todos. Existe una especificación del W3C sobre accesibilidad en EPUB que se apoya en las pautas WCAG de la web, y en algunos territorios hay obligaciones legales para los libros electrónicos, como las derivadas del Acta Europea de Accesibilidad. Averigua si te alcanzan según dónde vendas; depende de la ley aplicable.

Lo básico: estructura de encabezados sin saltos arbitrarios, texto alternativo, orden de lectura lógico, idioma declarado, índice, contraste que no dependa de un color impuesto y ninguna información transmitida solo por color. Y no bloquees los ajustes de letra del lector.

### Las ventajas y los límites

A favor: coste de reproducción muy bajo, entrega inmediata, sin almacén ni envíos, actualización posible, ajuste de lectura, búsqueda y diccionario.

En contra: no controlas la maqueta; las aplicaciones interpretan los estilos de manera distinta; los libros muy ilustrados o de formato complejo pierden; el lector a veces no recibe las correcciones automáticamente; las copias no autorizadas son fáciles; y la protección contra copia, donde se ofrece, puede dificultar la lectura legítima y el uso de ayudas técnicas. Activarla o no es una decisión con costes en ambos sentidos.

### Actualizar sin romper

Un ebook puede corregirse después de publicado, lo que es una ventaja y una tentación. Guarda cada versión exportada con número y fecha, y anota qué cambió. Antes de subir una versión nueva, repite al menos las pruebas de las partes afectadas y una pasada rápida por el índice.

Recuerda que quien ya compró puede no recibir la actualización, y que algunas aplicaciones conservan la posición de lectura y los subrayados según la estructura del archivo: cambios grandes pueden desordenarlos. Para una errata de salud, seguridad o un dato que pueda perjudicar, no basta con actualizar en silencio: avisa por tus canales y en la descripción.

### Cómo leer un informe del validador

Los mensajes de un validador suenan técnicos, pero siguen un patrón: indican la gravedad, el archivo, la línea y una descripción. Los **errores** impiden considerar el archivo conforme y conviene resolverlos todos. Las **advertencias** señalan algo dudoso que hay que mirar. Si el problema nace de la herramienta que exporta, cambiar la opción de exportación o el estilo en el maestro suele ser más estable que editar el paquete a mano.

No edites el interior del EPUB sin saber qué haces y sin copia. Y no des por resuelto un error porque la tienda aceptó el archivo: otra tienda, u otra aplicación, puede ser más estricta.

### Herramientas y flujo

Puedes generar un ebook desde un procesador de textos, desde un programa de maquetación, con herramientas gratuitas como las de la tienda o programas como Calibre o Sigil, o desde un texto marcado con un convertidor. La herramienta importa menos que mantener un **archivo maestro**: un solo original del que salen todas las versiones. Si corriges en el archivo exportado y no en el maestro, la siguiente exportación revive el error.

Para comprobar la validez técnica de un EPUB existe **EPUBCheck**, el validador oficial asociado al estándar. Para revisar accesibilidad hay herramientas como Ace, del consorcio DAISY. Un archivo válido puede seguir siendo ilegible: el validador no sabe si tu índice tiene sentido.

### Probar en tres entornos

Probar tres veces lo mismo no sirve. Elige entornos que difieran: un teléfono pequeño, una tableta o lector de tinta electrónica y una aplicación de computador; o, si no tienes los aparatos, tres aplicaciones distintas y el simulador de la tienda, sabiendo que un simulador no es el aparato real.

En cada uno cambia la letra al máximo y al mínimo, activa el modo oscuro, gira la pantalla y, si puedes, la lectura en voz alta. Recorre apertura, índice, todos los comienzos de capítulo, todos los separadores, notas, imágenes y final.

![Ciclo de control de calidad del ebook: generar, validar, leer en tres entornos, registrar fallos y corregir en el archivo maestro](../../../assets/diagramas/clases/24-03-3.svg)

El ciclo muestra que corregir es volver al maestro, no parchear la salida. Sostiene la costumbre de registrar cada fallo con entorno y pasos, porque «se ve raro» no se puede arreglar. Deja de bastar cuando un defecto es propio de una aplicación concreta: entonces decides si adaptas el archivo sin dañar los demás o si lo documentas y lo aceptas.

### El libro escuchado en voz alta

Muchas personas leen un ebook escuchándolo con un lector de pantalla o con la función de voz de la aplicación. Esa lectura recorre el archivo en su orden interno, pronuncia según el idioma declarado y se apoya en la estructura para saltar. Probarla unos minutos revela fallos que la vista no detecta.

Escucha un separador hecho con muchos signos: la voz puede recitarlos uno a uno. Un símbolo decorativo de una fuente especial puede sonar como un carácter extraño o no sonar. Una palabra en mayúsculas escritas a mano puede deletrearse en algunos sistemas; es preferible escribirla con su grafía normal y aplicar el aspecto de mayúsculas con estilo. Las siglas, los números romanos y las abreviaturas pueden leerse de forma inesperada.

No puedes controlar cada voz, y no conviene deformar el texto para una en particular. Sí puedes asegurar lo estructural: orden correcto, encabezados reales, idioma declarado, alternativas en las imágenes y ningún contenido que exista solo como dibujo de letras. La voz sintética de una aplicación tampoco es un audiolibro, que es otra edición con narración, derechos y producción propios.

Ejemplo. En la novela de Bárbara, los capítulos alternan dos narradoras y ella lo señalaba solo con un color distinto. En voz alta, y en un lector de tinta en grises, el cambio desaparece. Añade el nombre de la narradora al título de cada capítulo. La solución sirve a quien escucha, a quien lee sin color y también a quien simplemente se distrajo.

### Qué corregir y qué aceptar

No todo lo que se ve distinto es un fallo. Que una aplicación use otra letra, márgenes más anchos o un interlineado propio forma parte del acuerdo del texto fluido. Es un fallo cuando se pierde contenido, orden, significado o la posibilidad de navegar y ajustar. Clasifica tus hallazgos en tres grupos: bloquean la lectura, la dificultan o solo difieren de tu preferencia. Corrige todos los del primero, casi todos los del segundo y deja escritos los del tercero con la razón por la que los aceptas. Así evitas dos extremos: publicar un libro roto o perseguir durante semanas una apariencia idéntica que el formato no promete.

### Entregar el ebook a otra persona

Antes de darlo por terminado, deja que lo lea alguien que no haya visto el proceso, en su propio aparato y con sus ajustes. No le pidas opinión sobre la historia. Pídele tres tareas: llegar al capítulo cinco, abrir una nota y volver, y encontrar quién es la autora. Observa sin ayudar. Donde dude, hay un problema de navegación que tú ya no puedes ver porque conoces el archivo.

Pregunta después si cambió algún ajuste para leer cómoda. Si tuvo que desactivar el modo oscuro, o no consiguió ampliar la letra, registra el caso como un fallo y busca el estilo que lo provoca. Si lo leyó sin pensar en el formato, es la mejor señal que puedes obtener de una prueba pequeña, aunque no garantice lo que ocurrirá en otros aparatos.

Cierra el informe con una lista breve de lo que no probaste, por ejemplo un sistema operativo, un lector de pantalla concreto o una tienda. Decirlo permite que quien publique después sepa dónde mirar y evita que una revisión parcial se presente como completa. Un informe honesto de tres entornos vale más que una afirmación general de compatibilidad que nadie comprobó.

### Del ebook de prueba al ebook publicado

El archivo que apruebas aquí todavía no es el que verá el comprador. La tienda puede convertirlo, añadir su cubierta y generar una muestra. Cuando publiques, descarga o abre el libro tal como se entrega y revisa de nuevo el comienzo, el índice, una nota y una imagen. Si difiere de tu prueba, anota en qué y decide si se corrige en el maestro o si depende de la tienda.

Comprueba también que la descripción no prometa rasgos que el archivo no tiene, como lectura en voz alta, índice alfabético o imágenes ampliables. Sobre accesibilidad, declara solo lo que verificaste: una afirmación falsa perjudica precisamente a quien confía en ella para comprar.

## Ejemplo guiado

### Caso 1: la novela de Bárbara

Todo es ficticio.

**Paso 1, mirar el archivo.** Activa los caracteres ocultos: hay filas de saltos de línea, sangrías de espacios y títulos sin estilo.

**Paso 2, limpiar.** Trabaja sobre una copia. Elimina saltos repetidos y espacios iniciales con buscar y reemplazar, revisando antes de reemplazar todo, para no unir párrafos.

**Paso 3, aplicar estilos.** Antes, el comienzo de capítulo era así:

> CAPÍTULO 3, centrado y en negrita grande, seguido de seis líneas vacías y un párrafo que empieza con cinco espacios.

Después:

> «3. La llave del galpón», con estilo de título de nivel 1 y salto de página previo; primer párrafo sin sangría; los siguientes con sangría definida en el estilo.

El título ahora dice algo en el índice.

**Paso 4, exportar y validar.** Genera el EPUB, lo pasa por el validador y aparecen dos avisos: falta el idioma y una imagen sin descripción. Corrige en el maestro.

**Paso 5, probar.** Registra:

| Fallo | Entorno | Causa | Arreglo |
| --- | --- | --- | --- |
| Separador solo al pie | Teléfono, letra grande | Línea vacía como separador | Signo visible con estilo propio |
| Carta ilegible | Lector de tinta | Era una imagen | Convertida en texto con sangría |
| Índice muestra «3» sin nombre | Aplicación de computador | Título partido en dos párrafos | Unido en un solo encabezado |

**Paso 6, repetir.** Vuelve a generar y revisa los tres puntos y una muestra del resto, porque un arreglo puede romper otra cosa.

### Caso 2: cuando no conviene

Ignacio Ferrada, inventado, ha hecho un libro de observación de aves con fichas a doble página, ilustración a la izquierda, texto a la derecha y flechas que señalan detalles. Al convertirlo a texto fluido, las flechas apuntan a nada. Compara dos salidas: diseño fijo, que en un teléfono obliga a ampliar y arrastrar; o rediseño, con cada ave como una sección, imagen seguida de texto y los detalles descritos por escrito en vez de flechas. Elige rediseñar para el ebook y conservar la doble página en papel. El rediseño cuesta trabajo y produce un libro distinto, que describe así en la ficha para que nadie espere el otro.

### Caso 3: un ensayo con notas

Mónica Benítez, inventada, convierte un ensayo de sesenta mil palabras con 140 notas y una bibliografía. En el impreso las notas van al pie. En el primer ebook, cada llamada abre el final del libro y no hay forma de volver salvo retroceder a mano.

Mira el maestro y descubre que escribió los números como superíndices sueltos y la lista de notas como texto al final. Para la máquina no había relación alguna entre ambos. Rehace las llamadas con la función de notas del procesador y vuelve a exportar. Ahora cada número lleva a su nota y hay regreso.

Después lee una muestra con la letra al máximo. Los números de llamada son difíciles de tocar cuando hay dos seguidos. Funde esas dos notas en una. Revisa las direcciones web de la bibliografía, que en pantalla estrecha se parten de forma extraña, y confirma que cada enlace funciona y que el texto visible sigue siendo comprensible. Por último, decide no rehacer el índice alfabético con enlaces en esta versión, lo declara en una nota al lector y lo deja como mejora prevista, porque prefiere decir lo que falta a fingir que la búsqueda lo reemplaza.

Su informe registra las tres decisiones con su razón. Cuando una lectora pregunte por el índice, la respuesta ya está pensada.

## Práctica

### Taller: un ebook de prueba

**Materiales.** Un texto propio de al menos tres capítulos, con una imagen, una nota y un separador de escena; un procesador de textos con estilos; una herramienta de conversión; un validador; tres entornos de lectura.

**Tiempo.** Tres a cuatro horas.

1. **Copia e inspección (20 min).** Guarda el original aparte y lista los trucos manuales.
2. **Estilos (40 min).** Define y aplica los necesarios; no más.
3. **Navegación y notas (20 min).** Índice y enlaces de ida y vuelta.
4. **Imagen (15 min).** Prepárala y escribe su alternativa.
5. **Metadatos (10 min).** Título, autoría, idioma.
6. **Exportar y validar (20 min).** Anota avisos y correcciones.
7. **Pruebas (60 min).** Tres entornos con letra máxima, mínima y modo oscuro.
8. **Registro y corrección (30 min).** Arregla en el maestro y vuelve a generar.

**Entregables.** `maestro` con estilos, `libro-prueba.epub` e `informe-ebook.md` con entornos, versiones de las aplicaciones, fallos, causas y arreglos.

## Ejercicios

### 1. Trucos y estructura

Lista cinco trucos manuales de formato y la solución con estilos de cada uno.

**Criterio de aceptación:** cada solución sobrevive a duplicar la letra. **Pista:** piensa en espacios, saltos, negritas, mayúsculas y columnas.

### 2. Texto alternativo

Escribe alternativas para un retrato decorativo, un mapa con una ruta y un gráfico de ventas inventado.

**Criterio:** cada una transmite la función, no solo la apariencia. **Solución comentada:** el retrato decorativo se marca como decorativo si el texto ya dice quién es; el mapa describe recorrido y puntos; el gráfico dice la tendencia y ofrece los datos.

### 3. Tabla rebelde

Convierte una tabla de seis columnas en un formato legible en teléfono.

**Criterio:** no se pierde ningún dato ni la relación entre ellos. **Pista:** una ficha por fila con etiquetas repetidas.

### 4. Informe de fallo

Redacta un reporte para quien maqueta: el índice salta mal en una aplicación.

**Criterio:** entorno, versión, pasos, resultado esperado y obtenido. **Pista:** evita «no funciona».

### 5. Candidato o no

Decide el tipo de ebook para una novela, un poemario visual, un manual con código y un álbum infantil.

**Criterio:** una razón ligada al reflujo para cada uno. **Pista:** pregunta qué significado depende de la posición.

### 6. Accesibilidad

Revisa un ebook propio con la lectura en voz alta de una aplicación durante diez minutos.

**Criterio:** tres observaciones con propuesta. **Pista:** escucha cómo suenan separadores, siglas y notas.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Capítulos que empiezan a media pantalla | Saltos de línea como salto de página | Salto de página en el estilo |
| Índice vacío o incompleto | Títulos sin estilo de encabezado | Aplicar niveles de título |
| Sangrías irregulares | Espacios y tabulaciones | Sangría definida en el estilo |
| Imagen ilegible | Rótulos pequeños pensados para papel | Rediseñar o describir en texto |
| Letra que no se puede ampliar | Tamaño o fuente impuestos | Usar medidas relativas y no forzar |
| Error que vuelve | Se corrigió la salida y no el maestro | Corregir el maestro y regenerar |
| «En mi pantalla se ve bien» | Un solo entorno de prueba | Tres entornos y ajustes extremos |

El más grave es dar por bueno el archivo tras una sola pantalla, porque los lectores descubren lo demás. El segundo, convertir contenido en imágenes para conservar el diseño: deja fuera a quien no puede verlas y empeora la lectura de todos.

## Autoevaluación

**1. ¿Por qué un ebook reflowable no tiene páginas estables?**

<details><summary>Respuesta</summary>

Porque la aplicación recompone el texto según la pantalla y los ajustes del lector. La cantidad por pantalla cambia en cada combinación.

</details>

**2. ¿Qué diferencia un título con estilo de uno con negrita grande?**

<details><summary>Respuesta</summary>

El primero declara su función: aparece en el índice y permite navegar. El segundo solo cambia la apariencia.

</details>

**3. ¿Basta que el validador no marque errores?**

<details><summary>Respuesta</summary>

No. Comprueba la conformidad técnica, no la legibilidad, el sentido del índice ni la calidad de las alternativas.

</details>

**4. ¿Qué es un buen texto alternativo?**

<details><summary>Respuesta</summary>

El que transmite la función de la imagen en ese contexto, con la información que un lector vidente obtendría y que no está ya en el texto.

</details>

**5. ¿Cómo elegir tres entornos útiles?**

<details><summary>Respuesta</summary>

Que difieran en tamaño y tecnología de pantalla y en aplicación, y probar en cada uno ajustes extremos.

</details>

**6. ¿Cuándo un ebook fluido no es buena idea?**

<details><summary>Respuesta</summary>

Cuando el significado depende de la posición, como en cómics, álbumes o poesía visual. Entonces se considera diseño fijo, rediseño o solo papel.

</details>

**7. ¿Qué costes tiene la protección contra copia?**

<details><summary>Respuesta</summary>

Puede limitar la lectura en ciertos dispositivos y el uso legítimo o accesible, a cambio de dificultar copias. No impide toda copia.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Ebook | e-book | Libro en archivo que se lee con aplicación o dispositivo. |
| EPUB | EPUB | Formato abierto de publicación digital mantenido por el W3C. |
| Reflowable | reflowable | Contenido que se recompone según pantalla y ajustes. |
| Diseño fijo | fixed layout | Publicación digital que conserva la composición de cada página. |
| Marcado semántico | semantic markup | Indicar la función de cada elemento, no solo su aspecto. |
| Texto alternativo | alt text | Descripción que sustituye a una imagen para quien no la ve. |
| Archivo maestro | master file | Original único del que se generan las versiones. |
| Validación | validation | Comprobación automática de conformidad con un estándar. |

## Evidencia y criterio de aceptación

El artefacto es un ebook de prueba revisado en tres aplicaciones o dispositivos de lectura distintos, con su `informe-ebook.md`.

Lista de verificación:

- El maestro usa estilos y no trucos manuales.
- El índice navega a todos los capítulos.
- Las notas van y vuelven.
- Cada imagen informativa tiene alternativa.
- El idioma y los datos básicos están declarados.
- Se validó el archivo y se anotó el resultado.
- Tres entornos identificados, con ajustes probados.
- Los fallos tienen causa, arreglo y nueva comprobación.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Estructura | Apariencia manual | Estilos coherentes | Semántica completa y maestro reutilizable |
| Pruebas | Una pantalla | Tres entornos | Ajustes extremos y voz alta |
| Registro | «Se ve raro» | Fallo y arreglo | Reproducible, con causa y comprobación |
| Accesibilidad | No considerada | Alternativas e índice | Revisión con herramienta y escucha |

## Límites

La clase no enseña a programar un EPUB desde cero ni cubre audio sincronizado, interactividad o formatos especializados. Las capacidades de las aplicaciones y los requisitos de cada tienda cambian: verificar vigencia. Una revisión con tres entornos reduce riesgos y no los elimina; no sustituye una auditoría de accesibilidad hecha por especialistas ni la prueba con personas usuarias de tecnologías de apoyo.

Las convenciones tipográficas, como sangrías, comillas o rayas, varían entre lenguas y editoriales. Las obligaciones de accesibilidad dependen del país; no es asesoría legal. Si usas inteligencia artificial para escribir textos alternativos, revísalos uno por uno, porque puede describir mal o inventar. Usa solo imágenes y tipografías cuya licencia permita incrustarlas y distribuirlas en un ebook.

### ¿Puedo convertir mi PDF de imprenta?

Puedes intentarlo, pero el PDF no conserva la estructura de forma fiable y suelen aparecer líneas cortadas, encabezados repetidos y guiones. Es mejor partir del maestro.

### ¿Cuántas páginas tiene un ebook?

No tiene un número estable. Algunas tiendas muestran una estimación o la equivalencia con una edición impresa; no la uses como referencia dentro del texto.

## Fuentes

- W3C, *EPUB 3.3*, recomendación. Qué respalda: la estructura de un EPUB, su navegación y sus metadatos (oficial; verificada: https://www.w3.org/TR/epub-33/; consultada el 2026-12-25).
- W3C, *EPUB Accessibility 1.1*, recomendación. Qué respalda: los requisitos de accesibilidad para publicaciones EPUB (oficial; verificada: https://www.w3.org/TR/epub-a11y-11/; consultada el 2026-12-25).
- W3C, *Web Content Accessibility Guidelines 2.2*. Qué respalda: texto alternativo, contraste y uso del color (oficial; verificada: https://www.w3.org/TR/WCAG22/; consultada el 2026-12-25).
- W3C, EPUBCheck, validador de conformidad. Qué respalda: la comprobación técnica de archivos (oficial; verificada: https://www.w3.org/publishing/epubcheck/; consultada el 2026-12-25).
- DAISY Consortium, Ace y base de conocimiento sobre publicación accesible. Qué respalda: la revisión de accesibilidad y buenas prácticas (verificada: https://daisy.github.io/ace/ , https://kb.daisy.org/publishing/; consultada el 2026-12-25).
- Amazon, pautas de publicación de Kindle. Qué respalda: la preparación de archivos para esa plataforma (oficial; verificada: https://kdp.amazon.com/en_US/help/topic/G200645680 , https://kdp.amazon.com/en_US/help/topic/G200634390; consultada el 2026-12-25).

## Conexiones y siguiente paso

Esta clase se apoya en Amazon KDP: flujo, políticas, ventajas y desventajas. Prepara Metadatos y descubribilidad, se retoma en EPUB, PDF y archivos y se profundiza en el bloque de publicación digital, EPUB y accesibilidad.

El siguiente paso es Paperback y POD. Pasarás del texto que fluye a la página que no se mueve, donde cada milímetro cuenta y un error se imprime. Conserva tu maestro: de él saldrá también el interior impreso.

---

<div align="center">

**[← Clase 24.02](../../24/02/README.md) · [📘 Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.04 →](../../24/04/README.md)**

[⏮ Bloque 23](../../../partes/23-premios-literarios-certamenes-internacionales-y-oportunidade.md) · [Bloque 25 ⏭](../../../partes/25-software-y-produccion-editorial.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
