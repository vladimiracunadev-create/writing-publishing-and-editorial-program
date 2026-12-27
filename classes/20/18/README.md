<div align="center">

# 📗 Clase 20.18 — Archivos digitales: EPUB y PDF

**Bloque 20 · Construcción integral de un libro · clase 18 de 23**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 20.17](../../20/17/README.md) · [📘 Bloque 20](../../../partes/20-construccion-integral-de-un-libro.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 20.19 →](../../20/19/README.md)**

[⏮ Bloque 19](../../../partes/19-correccion-y-edicion-profesional.md) · [Bloque 21 ⏭](../../../partes/21-editorial-tradicional-y-cargos.md)

</div>

---

**Roles que más usan esta parte:** [Autor/a independiente (autopublicado)](../../../roles/autor-independiente.md) · [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Jefe/a de proyectos editoriales](../../../roles/jefe-proyectos-editoriales.md) · [Diseñador/a editorial y maquetador/a](../../../roles/disenador-editorial-maquetador.md) · [Ilustrador/a](../../../roles/ilustrador.md) · [Diseñador/a de cubiertas](../../../roles/disenador-cubiertas.md)

## Antes de empezar

Tienes un libro maquetado para imprimir y sabes preparar su archivo para la imprenta. Ahora el mismo contenido tiene que llegar a pantallas: un teléfono, un lector de tinta electrónica, una tableta, un ordenador, un lector de pantalla que lo lee en voz alta. La pregunta cambia. Antes era «¿saldrá impreso como lo diseñé?»; ahora es «¿podrá leerlo bien quien lo abra, con su aparato y sus ajustes?».

El caso conductor es inventado. Tomás Solís ha maquetado un manual de reparación de pequeños electrodomésticos. Tiene tablas de averías con cinco columnas, fotos con pies, notas, avisos de seguridad y remisiones a páginas. Exporta el PDF y, además, usa un conversor automático para obtener un EPUB a partir de ese PDF. En el teléfono, el PDF obliga a ampliar y desplazar a los lados. El EPUB muestra palabras cortadas con guiones en mitad de línea, los números de página incrustados entre frases, las tablas deshechas y los avisos convertidos en párrafos corrientes. Una remisión dice «véase la página 47» en un archivo que no tiene página 47.

Vas a producir `capitulo.epub` y `capitulo.pdf` del mismo capítulo, junto a `notas-diferencias.md`, con las diferencias, los problemas encontrados, los dispositivos probados y lo que quedó sin resolver.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar la diferencia entre un formato de página fija y uno adaptable, y elegir según el contenido y el lector.
2. Describir las partes de un EPUB y para qué sirve cada una.
3. Preparar un original con estructura semántica que produzca un EPUB utilizable.
4. Decidir cómo tratar tablas, imágenes, notas y remisiones en cada formato.
5. Validar un EPUB y probar ambos archivos en varios entornos.
6. Aplicar requisitos básicos de accesibilidad y declarar lo que no se comprobó.

## Por qué importa

Un archivo digital defectuoso llega a todos sus compradores a la vez y puede recibir reseñas antes de que lo sepas. Y a diferencia de una página impresa, no controlas la pantalla donde se abre. Quien aumenta la letra porque ve mal, quien lee de noche con fondo oscuro o quien escucha el libro mientras trabaja dependen de cómo esté construido el archivo por dentro, no de cómo se veía en tu equipo.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Página fija | Posiciones absolutas | Conserva diseño; se adapta mal a pantallas pequeñas |
| Texto adaptable | Recomposición según pantalla y preferencias | Legible en muchos aparatos; pierdes control fino |
| Estructura semántica | Cada elemento declara qué es | Permite navegar y leer en voz alta |
| Navegación | Índice interno y enlaces | Sustituye a las páginas como orientación |
| Validación | Comprobación contra la especificación | Detecta archivos que fallarán |
| Prueba en dispositivos | Lectura real | Descubre lo que la validación no ve |

## La idea, paso a paso

### Dos ideas de lo que es un libro

En el libro impreso, la página es una decisión. Sabes qué hay en la 47, dónde cae cada figura y qué líneas comparten una cara. El **PDF** conserva exactamente eso: es una colección de páginas con cada elemento en su sitio.

En el **EPUB** adaptable no hay página fija. El texto es una corriente que se reparte según el tamaño de la pantalla, el cuerpo que elija la persona, la fuente, los márgenes y la orientación del aparato. Lo que en un teléfono son cuatro pantallas, en una tableta puede ser una. No puedes saber qué habrá arriba de cada una.

![Comparación entre PDF, que conserva la página tal como se diseñó, y EPUB, que reorganiza el texto según la pantalla y las preferencias de quien lee](../../../assets/diagramas/clases/20-18-1.svg)

La comparación no declara un ganador. Un PDF es adecuado cuando la disposición es parte del sentido, como en una partitura, un cómic o un libro de diseño, o cuando se va a imprimir en casa. Un EPUB adaptable es preferible para texto continuo que se leerá en pantallas diversas. La figura deja de aplicarse al **EPUB de diseño fijo**, una variante que conserva posiciones, útil en álbumes ilustrados, que comparte con el PDF las dificultades en pantallas pequeñas y no es compatible de forma uniforme.

### Elegir empieza por el uso

Antes de exportar, piensa en situaciones concretas y no en formatos. Una persona lee tu novela en el metro, con una mano, en un teléfono. Otra consulta tu manual con las manos sucias, buscando una avería. Una tercera imprime en casa una plantilla a tamaño real. Cada situación pide cosas distintas: recomposición del texto, búsqueda y saltos rápidos, fidelidad de medidas.

Un libro puede necesitar los dos archivos, y entonces el trabajo no se duplica si el original está bien estructurado, pero sí crece: hay dos pruebas, dos descargas que describir y, quizá, dos identificadores. Decide qué formatos ofrecerás según quién los usará y cuánto puedes revisar. Es preferible un solo archivo bien probado que tres que nadie abrió.

### Qué es un EPUB

**EPUB** es un formato abierto de publicación digital cuya especificación mantiene el W3C. Por dentro es un archivo comprimido, de la familia ZIP, que contiene documentos parecidos a páginas web. Si haces una copia, le cambias la extensión y lo descomprimes, verás carpetas y archivos que puedes reconocer.

Los contenidos son documentos **XHTML**, una forma estricta del lenguaje de marcado web, y hojas de estilo **CSS**, que describen la apariencia. Hay un **documento de paquete**, un archivo que declara los metadatos, lista todos los recursos y fija el **orden de lectura**. Hay un **documento de navegación**, que contiene el índice que el lector muestra en su menú. Y hay unos pocos archivos de control que permiten al programa reconocer el conjunto.

![Capas anidadas del paquete EPUB: el contenedor comprimido, el documento de paquete con metadatos y orden, la navegación y los contenidos con sus estilos](../../../assets/diagramas/clases/20-18-2.svg)

Las capas muestran que el texto que ves es solo el nivel más interior. Muchos problemas están fuera de él: un capítulo ausente en el orden de lectura no se ve aunque el archivo exista; un índice mal construido deja a la persona sin forma de saltar. El dibujo simplifica: no detalla archivos auxiliares ni las diferencias entre versiones.

### Cómo mirar dentro sin miedo

Abrir un EPUB por dentro enseña mucho y no rompe nada si trabajas sobre una copia. Descomprímela y localiza el documento de paquete. Verás una sección de metadatos, una lista de recursos, llamada manifiesto, y una secuencia que indica el orden de lectura. Comprueba que cada capítulo aparezca en ambas y en el orden correcto.

Abre después un documento de contenido con un editor de texto. No necesitas entender todo: busca cómo quedaron marcados los títulos. Si ves un párrafo con una clase que dice «titulo grande» y no un elemento de título, ya sabes por qué no aparece en el índice, y sabes que la solución está en los estilos del original. Mira también las imágenes: cada una debería tener su atributo de texto alternativo.

Editar ahí dentro es posible, pero exige volver a empaquetar respetando las reglas del contenedor, y cualquier exportación nueva perderá los cambios. Para quien empieza, la inspección sirve para diagnosticar; la corrección, mejor en el origen.

### Estructura semántica

**Semántico** significa que el marcado dice qué es cada cosa y no solo cómo se ve. Un título se marca como título de un nivel; una lista, como lista; una cita, como cita; una tabla, como tabla con sus encabezados. Un párrafo grande y en negrita que parece un título no es un título para la máquina.

Esta es la razón por la que la hoja de estilos de Jerarquía tipográfica interior vuelve a ser importante. Si el original usa estilos de título coherentes, la exportación puede convertirlos en niveles y generar la navegación. Si todo es formato a mano, el resultado es una masa de párrafos.

Otras señales semánticas: el **idioma** del documento y de los fragmentos en otra lengua, que determina cómo lo pronuncia un sintetizador de voz y cómo se dividen las palabras; el **texto alternativo** de las imágenes; y el orden lógico del contenido, que debe coincidir con el orden en que se quiere leer, sin depender de cajas colocadas por posición.

### Preparar el original

Limpia antes de exportar. Quita los saltos de línea forzados dentro de los párrafos, los guiones de división puestos a mano, los espacios repetidos usados para alinear y las líneas en blanco usadas para empujar a la página siguiente. Sustituye los saltos de página manuales por la propiedad correspondiente en el estilo de capítulo. Todo lo que dibujaste con espacios se romperá.

Parte siempre del original y no del PDF. Un PDF describe posiciones; convertirlo obliga a adivinar dónde empieza un párrafo, qué es un título y qué un folio. Los conversores aciertan a veces y fallan de maneras como las que sufrió Tomás. Si solo existe el PDF, cuenta con revisar el resultado línea a línea.

### Apariencia: sugerir, no imponer

En un EPUB adaptable, tu hoja de estilos propone y el programa de lectura, con las preferencias de la persona, dispone. Trabaja con medidas relativas, que escalan con el cuerpo elegido, en lugar de tamaños fijos. No fijes un color de texto y de fondo que haga ilegible el modo oscuro. No obligues un interlineado cerrado ni bloquees el tamaño.

Puedes incrustar fuentes si su licencia lo permite, pero el lector puede sustituirlas y algunas aplicaciones las ignoran. No uses una fuente especial para representar un significado: si desaparece, el significado se pierde. Comprueba los caracteres poco comunes, como símbolos técnicos, en varios lectores.

### Saltos, aperturas y finales

En el papel, decides que cada capítulo empiece en página impar. En el archivo adaptable no hay páginas impares. Lo que puedes pedir es que cada capítulo comience en una pantalla nueva, algo que se consigue separando los capítulos en documentos o indicando un salto en el estilo. Las páginas en blanco del impreso sobran.

Revisa los preliminares. En pantalla, obligar a pasar por anteportada, portada, derechos, dedicatoria y un índice largo antes de la primera línea de texto resulta pesado, y las muestras gratuitas de algunas tiendas se consumen en ellos. Muchas ediciones digitales acortan los preliminares y mueven parte de los créditos al final. Lo que no puede desaparecer son los datos que identifican la obra y sus condiciones de uso; qué es obligatorio depende del país.

Quita también lo que solo tenía sentido en papel: «espacio para tus notas», «recorta por la línea de puntos», «en la solapa». Lee el libro digital como alguien que no conoce la edición impresa. Cada referencia al objeto físico es un punto donde esa persona se pregunta si le falta algo.

### Imágenes

Una imagen en pantalla necesita suficientes píxeles para verse nítida al ampliar, pero sin pesar tanto que la descarga y la apertura se resientan; algunas tiendas cobran o limitan según el tamaño. Usa JPEG para fotografías, PNG para dibujos y capturas, y SVG para gráficos vectoriales cuando el destino lo admita. Color en RGB.

Haz que la imagen se ajuste al ancho disponible sin deformarse, y que el pie permanezca junto a ella, agrupados como figura. Revisa los gráficos con letra pequeña: en un teléfono pueden ser ilegibles. A veces conviene rehacerlos con menos columnas o rótulos más grandes. El texto que importa no debe ir solo dentro de una imagen.

### Tablas

Las tablas son el punto más difícil. Una pantalla estrecha no puede mostrar cinco columnas con frases. En PDF se conservan, pero la persona tendrá que ampliar. En EPUB el programa las comprime, las corta o permite desplazarlas, según cuál sea.

Las opciones son varias. **Simplificar** la tabla, quitando columnas que repiten información. **Partirla** en tablas menores. **Convertirla** en una lista estructurada, donde cada fila se vuelve un apartado con sus campos: pierde la comparación de un vistazo, pero se lee en cualquier pantalla. **Ofrecer** además una imagen o un archivo descargable como complemento, nunca como único acceso. Elige según para qué se consulta. Y marca siempre las celdas de encabezado, para que un lector de pantalla pueda decir a qué columna pertenece cada dato.

**Ejemplo.** La tabla de Tomás con síntoma, causa, comprobación, herramienta y solución se transforma en el EPUB en fichas: un subtítulo por síntoma y debajo cuatro campos. **Contraejemplo:** la misma tabla convertida en imagen se ve igual que el PDF, no se puede buscar ni leer en voz alta y se hace minúscula en el teléfono.

### Notas, enlaces y remisiones

Las notas al pie no existen como tales cuando no hay pie de página. En EPUB suelen colocarse al final del capítulo o del libro, enlazadas desde la llamada, con un enlace de vuelta. Algunos lectores muestran la nota en una ventana emergente si está marcada como tal.

Las remisiones a números de página pierden sentido. Sustitúyelas por remisiones a secciones o figuras numeradas, con enlace: «véase Cambiar el fusible». Si el libro existe también impreso y quieres que puedan coordinarse, por ejemplo en un aula, el EPUB puede incluir una lista de páginas que corresponde a la edición en papel. Es una mejora de accesibilidad que requiere preparación.

El índice analítico del impreso remite a páginas. En digital puede convertirse en enlaces o suprimirse confiando en la búsqueda, que no equivale a un índice: no agrupa conceptos ni sinónimos.

### La cubierta y los metadatos

El EPUB lleva su imagen de cubierta, solo el frente, declarada como tal para que las aplicaciones la muestren. Lleva además metadatos: título, autoría, idioma, identificador y otros. Deben coincidir con la ficha del libro. Cada formato es una edición distinta a efectos de identificación: si usas ISBN, lo habitual es que el EPUB tenga uno diferente del impreso. Las reglas las fija la agencia correspondiente; consúltalas, como verás en ISBN y depósito legal.

### El PDF para lectura

No es el mismo archivo que el de imprenta. Para leer en pantalla conviene quitar sangrado y marcas, usar color RGB, incluir la cubierta, activar marcadores y enlaces en la tabla de contenido, declarar el idioma y el título en las propiedades y reducir el peso sin destruir la legibilidad de las imágenes.

Un PDF puede llevar **etiquetas**, una estructura interna que indica títulos, párrafos, listas, tablas y orden de lectura. La norma ISO 14289, conocida como PDF/UA, define requisitos de accesibilidad para PDF. Exportar con etiquetas es un comienzo, no una prueba de conformidad: hay que revisarlo. Aun etiquetado, un PDF se adapta peor que un EPUB a pantallas pequeñas.

### Validar

**EPUBCheck** es el validador de referencia, mantenido bajo el W3C. Señala errores de estructura: archivos ausentes, marcado mal formado, identificadores duplicados, enlaces rotos. Un EPUB con errores puede ser rechazado por tiendas o fallar en algunos lectores. Corrige hasta que no queden errores y revisa las advertencias una a una.

Validar no es probar. Un EPUB puede ser perfectamente válido y tener los capítulos en desorden, las tablas ilegibles y el texto alternativo de todas las imágenes igual a «imagen». Para accesibilidad existen herramientas de comprobación que señalan carencias, y aun así hace falta criterio humano.

### Probar

Abre el EPUB en al menos tres entornos distintos: por ejemplo, una aplicación en el teléfono, un lector de tinta electrónica o su simulador, y un programa de escritorio. En cada uno, cambia el tamaño de letra al máximo, activa el modo oscuro, gira la pantalla, usa el índice, sigue una nota y vuelve, busca una palabra y, si puedes, escucha un fragmento con el lector de pantalla.

Anota dispositivo, aplicación y versión, ajuste y lo observado. Los programas cambian; una prueba sin esos datos no se puede repetir. Algunas tiendas convierten el EPUB a sus propios formatos y ofrecen un previsualizador: úsalo, sabiendo que simula.

### Accesibilidad como requisito

La accesibilidad no es un añadido. Es lo que permite usar el libro a personas ciegas, con baja visión, con dificultades de lectura o motoras, y mejora la experiencia de todas. La especificación EPUB Accessibility del W3C describe requisitos, apoyada en las pautas WCAG para contenido web. En la Unión Europea, la Directiva 2019/882 incluye los libros electrónicos entre los servicios sujetos a requisitos de accesibilidad, aplicables desde junio de 2025 con sus condiciones y excepciones; si publicas allí, averigua qué te obliga. Depende de la normativa de cada país y no es asesoría legal.

Los mínimos razonables: estructura con niveles correctos, navegación completa, idioma declarado, texto alternativo útil, encabezados de tabla, contraste suficiente, nada comunicado solo por color o posición, y metadatos de accesibilidad que describan con verdad lo que el archivo ofrece.

### Mantener dos formatos en el tiempo

Los archivos digitales se pueden actualizar después de publicados, y eso es una ventaja y un riesgo. Ventaja, porque una errata se corrige sin reimprimir. Riesgo, porque es fácil acabar con versiones distintas en distintas tiendas, o con un EPUB corregido y un PDF antiguo.

Lleva un registro de versiones con fecha, formato, cambios y canales actualizados. Corrige en el original, exporta todos los formatos, vuelve a validar y repite al menos las pruebas afectadas. Ten presente que las tiendas no siempre envían la actualización a quienes ya compraron y que un cambio amplio de contenido puede tratarse como nueva edición, con sus propios datos. Consulta las reglas vigentes de cada canal.

Nombra los archivos con formato y versión, igual que hiciste con los de imprenta. Guarda exactamente lo que subiste a cada sitio. Cuando alguien te escriba diciendo que una nota no funciona, la primera pregunta será qué archivo tiene, qué aparato y qué aplicación; con tu registro podrás reproducirlo.

### Protección y distribución

La gestión digital de derechos, **DRM**, restringe copia o dispositivos. La decisión suele tomarse al distribuir, depende de la tienda y tiene efectos sobre quien compra, incluida la posibilidad de usar tecnologías de apoyo o de conservar el libro. No es un arreglo del archivo ni sustituye a los derechos legales. Infórmate antes de elegir.

![Secuencia de seis pasos para producir EPUB y PDF desde un original estructurado: estructurar, adaptar, exportar, validar, probar en dispositivos y corregir en origen](../../../assets/diagramas/clases/20-18-3.svg)

El recorrido muestra que los dos formatos salen del mismo original estructurado y que los arreglos vuelven a él. Deja de cumplirse cuando un EPUB se edita a mano para ajustes finos; en ese caso hay que documentar los cambios, porque una nueva exportación los borrará.

### Un método de decisión para cada elemento

Cuando algo no encaja en el formato adaptable, no improvises caso por caso. Pasa cada elemento difícil por tres preguntas. Primera: **¿qué información aporta?** A menudo descubres que un recuadro decorativo no aporta ninguna y puede desaparecer, o que un gráfico complejo resume una sola comparación que cabe en una frase. Segunda: **¿qué parte de su forma es necesaria?** En una receta, el orden de los pasos; no que estén en dos columnas. Tercera: **¿cómo se percibe sin ver la disposición?** Imagina que alguien te lo lee por teléfono. Si se entiende, el marcado probablemente pueda ser sencillo; si no, falta texto que explique la relación.

Con las respuestas eliges entre conservar, reorganizar, describir o sustituir. Escribe la decisión en tus notas junto al elemento. Cuando aparezca otro igual en el capítulo nueve, ya sabrás qué hacer, y el libro será coherente.

**Ejemplo.** Un margen con definiciones breves, útil en el impreso, se reorganiza como enlaces desde el término a un glosario. **Contraejemplo:** insertar cada definición en mitad de la frase donde caía en la página interrumpe la lectura y la voz sintética la leerá como parte del párrafo.

### Lo que una tienda hace con tu archivo

Entre tu EPUB y la persona que lee suele haber un intermediario. Una tienda puede convertirlo, añadir su protección, generar una muestra, aplicar sus propios estilos por defecto y mostrarlo en aplicaciones que no conoces. Por eso las pruebas en tu equipo son necesarias pero no suficientes.

Después de publicar, descarga o revisa la muestra tal como la recibe un comprador, cuando el canal lo permita. Comprueba cubierta, índice, primer capítulo y metadatos visibles. Si algo difiere de lo que probaste, documenta la diferencia y consulta la guía vigente del canal antes de cambiar el archivo a ciegas. Un ajuste que arregla una aplicación puede estropear otra, así que vuelve a probar el conjunto.

## Ejemplo guiado

Rehagamos el trabajo ficticio de Tomás con un capítulo: «Planchas que no calientan».

### Paso 1: diagnóstico

Abandona la conversión desde el PDF. Revisa el original: subtítulos a mano, tabla de cinco columnas, seis fotos sin texto alternativo, tres remisiones a páginas y avisos hechos con un cuadro flotante.

### Paso 2: estructura

Aplica estilos de título de dos niveles. Convierte los cuadros flotantes en párrafos con estilo «Aviso», situados en el lugar del texto donde deben leerse, y con la palabra «Aviso» escrita, de modo que no dependa del fondo gris.

### Paso 3: tabla

Para el EPUB, cada síntoma se convierte en un apartado. Fragmento de muestra, ficticio:

> **La suela queda fría**
>
> Causa probable: cable interrumpido.
>
> Comprobación: con la plancha desenchufada, revisa el cable de extremo a extremo.
>
> Qué hacer: si está dañado, no lo empalmes; acude a un servicio técnico.

En el PDF mantiene la tabla, en página apaisada dentro del documento.

### Paso 4: remisiones y notas

«Véase la página 47» pasa a «Véase Cambiar el fusible térmico», enlazado. Las notas quedan al final del capítulo, con retorno.

### Paso 5: imágenes

Cada foto recibe texto alternativo que dice lo que hay que mirar: «Detalle del cable junto a la entrada, con el aislante agrietado». El diagrama de piezas, ilegible en teléfono, se divide en dos.

### Paso 6: validar y probar

EPUBCheck señala un identificador duplicado y una imagen no declarada. Los corrige en origen y vuelve a exportar. Prueba en teléfono, tableta y ordenador.

| Entorno | Problema | Decisión |
| --- | --- | --- |
| Teléfono, letra máxima | Un código largo se sale de la pantalla | Permitir que se divida |
| Teléfono, modo oscuro | Aviso con texto negro sobre fondo oscuro | Quitar color de texto fijo |
| Tableta | Pie separado de la foto | Agrupar como figura |
| Escritorio | Sin incidencias | Ninguna |

### Antes y después

Antes: un EPUB que reproducía los accidentes de la página. Después: un capítulo navegable, con fichas en lugar de tabla, avisos que se anuncian con palabras y remisiones que funcionan. El PDF sigue siendo la versión para imprimir en el taller. No son dos copias del mismo objeto: son dos soluciones para dos usos.

En sus notas, Tomás declara: «No probado en lector de tinta electrónica ni con lector de pantalla; pendiente antes de publicar».

### Segundo caso: un poemario

Elena Solís, inventada, convierte sus poemas. En el teléfono, los versos largos se parten y parecen dos. Define un estilo en el que la continuación del verso se sangra, mantiene cada estrofa como bloque y añade una nota inicial que explica cómo se señalan las continuaciones. No intenta forzar el ancho con una imagen de cada poema, porque perdería la voz del lector de pantalla y el ajuste de tamaño. El formato adaptable no le permite garantizar el corte; sí le permite que el corte se entienda.

### Preguntas frecuentes

**¿Puedo publicar solo el PDF como libro electrónico?** Puedes si el canal lo admite y el uso lo justifica. Avisa en la descripción de que es de página fija para que quien compra sepa cómo se verá en un teléfono. Para texto continuo, un EPUB suele servir mejor.

**¿Los números de página desaparecen para siempre?** En la lectura adaptable no hay una paginación única, aunque las aplicaciones muestren posiciones o porcentajes. Si necesitas citar, ofrece secciones numeradas o incluye la lista de páginas de la edición impresa.

**¿Cuánto texto alternativo escribo?** El que transmita la función de la imagen en ese lugar. Una foto de ambiente puede necesitar una línea o marcarse como decorativa; un diagrama puede requerir una explicación en el propio texto, que además ayuda a todos.

**¿Puedo controlar dónde cae cada línea?** En un formato adaptable, no. Si el corte es parte de la obra, explícalo al lector y usa estilos que hagan visible la continuación, o considera la página fija sabiendo lo que se pierde.

## Práctica

**Materiales:** un capítulo de al menos ocho páginas con una tabla, dos imágenes y una nota; un programa que exporte EPUB y PDF; EPUBCheck o un servicio que lo use; dos o tres dispositivos o aplicaciones. **Tiempo estimado:** tres horas.

1. **Auditar el original (30 minutos).** Lista formato a mano, objetos flotantes, remisiones a páginas e imágenes sin descripción.
2. **Estructurar (40 minutos).** Aplica estilos, idioma, texto alternativo y encabezados de tabla.
3. **Decidir diferencias (20 minutos).** Escribe qué se tratará distinto en cada formato y por qué.
4. **Exportar y validar (30 minutos).** Genera ambos archivos y corrige errores en origen.
5. **Probar (40 minutos).** Recorre la lista de ajustes en cada entorno y anota.
6. **Informe (20 minutos).** Completa las notas, incluido lo no probado.

Entrega `capitulo.epub`, `capitulo.pdf` y `notas-diferencias.md`. No subas un texto inédito a un conversor en línea sin conocer qué hace con él.

## Ejercicios

### Ejercicio 1: elegir formato

Elige PDF, EPUB adaptable o diseño fijo para: una novela, un libro de patrones de costura a escala y un álbum ilustrado.

**Criterio de aceptación:** elección y razón ligada al uso.

**Solución comentada:** novela, EPUB adaptable; patrones, PDF, porque la escala impresa importa; álbum, diseño fijo o PDF, advirtiendo sus límites en teléfonos.

### Ejercicio 2: semántica

De un capítulo, indica tres elementos que se ven como algo que no están declarados.

**Criterio de aceptación:** cada uno con la corrección en el original.

**Pista:** busca negritas sueltas, listas hechas con guiones y separadores de espacios.

### Ejercicio 3: tabla

Convierte una tabla de cuatro columnas en una lista estructurada.

**Criterio de aceptación:** ningún dato se pierde y cada campo se identifica.

**Solución comentada:** la primera columna suele dar el título de cada ficha y las demás, campos con su nombre; anota qué comparación se pierde.

### Ejercicio 4: remisiones

Reescribe cinco remisiones a páginas para un archivo adaptable.

**Criterio de aceptación:** cada una apunta a una sección o figura que existe.

**Pista:** si la sección no tiene nombre claro, mejora el título.

### Ejercicio 5: validez y calidad

Describe un EPUB válido y malo con tres defectos.

**Criterio de aceptación:** ninguno sería detectado por el validador.

**Solución comentada:** orden de capítulos absurdo, textos alternativos vacíos de sentido y avisos distinguidos solo por color.

### Ejercicio 6: prueba a ciegas

Pide a alguien que encuentre una sección y vuelva de una nota en tu EPUB sin ayuda.

**Criterio de aceptación:** registras dónde dudó y qué cambiarás.

**Pista:** observa sin explicar.

### Cierre de la práctica: una nota honesta

Termina las notas con tres líneas: qué funciona bien, qué funciona con reservas y qué no comprobaste. La segunda es la más valiosa, porque distingue un defecto asumido de uno desconocido. Por ejemplo: la tabla convertida en fichas se lee bien, pero ya no permite comparar herramientas de un vistazo. Quien revise después sabrá que fue una decisión y podrá discutirla con argumentos.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Guiones y folios en medio del texto | Conversión desde PDF | Exportar desde el original |
| Sin índice navegable | Títulos sin estilo | Aplicar niveles y regenerar |
| Texto invisible en modo oscuro | Colores fijados | Dejar que el lector decida |
| Tabla cortada | Demasiadas columnas | Simplificar, partir o convertir |
| Remisiones que no llevan a nada | Números de página heredados | Enlazar a secciones |
| Capítulo que falta | No está en el orden de lectura | Revisar el paquete y validar |
| Imagen muda | Sin texto alternativo | Describir lo que informa |

El error de concepto es pensar el libro como una serie de páginas y tratar el EPUB como un PDF encogido. El de proceso, dar el archivo por bueno porque se abre en un solo programa.

Otro fallo habitual es probar solo con la letra por defecto. Muchos defectos aparecen únicamente al ampliar: rótulos que se cortan, imágenes que empujan el pie a otra pantalla, palabras largas que desbordan. Incluye siempre el tamaño mayor y la pantalla más estrecha que tengas en la primera ronda de pruebas, no en la última.

## Autoevaluación

1. ¿Qué distingue un EPUB adaptable de un PDF?

<details><summary>Respuesta</summary>

El EPUB recompone el texto según pantalla y preferencias; el PDF mantiene páginas fijas.

</details>

2. ¿Qué es el documento de paquete?

<details><summary>Respuesta</summary>

El archivo que declara metadatos, recursos y orden de lectura del EPUB.

</details>

3. ¿Por qué importa marcar el idioma?

<details><summary>Respuesta</summary>

Para que la voz sintética pronuncie bien y se apliquen reglas adecuadas de división y revisión.

</details>

4. ¿Qué pasa con las notas al pie?

<details><summary>Respuesta</summary>

Al no haber pie fijo, se enlazan al final del capítulo o del libro, o se muestran en ventana si el lector lo permite.

</details>

5. ¿EPUBCheck garantiza accesibilidad?

<details><summary>Respuesta</summary>

No. Comprueba conformidad estructural; la accesibilidad requiere otras comprobaciones y juicio humano.

</details>

6. ¿Cuándo una tabla puede convertirse en lista?

<details><summary>Respuesta</summary>

Cuando cada fila se consulta por separado y la comparación entre columnas es secundaria.

</details>

7. ¿Por qué el PDF de imprenta no sirve para leer en pantalla?

<details><summary>Respuesta</summary>

Lleva sangrado y marcas, color de imprenta, y carece a menudo de enlaces, marcadores y etiquetas.

</details>

8. ¿Qué debe constar en una prueba?

<details><summary>Respuesta</summary>

Dispositivo, aplicación y versión, ajustes, observaciones y lo que no se probó.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| EPUB | EPUB | Formato abierto de publicación digital basado en tecnologías web |
| Texto adaptable | reflowable | Contenido que se recompone según la pantalla |
| Diseño fijo | fixed layout | EPUB que conserva posiciones por página |
| Marcado semántico | semantic markup | Marcas que declaran qué es cada elemento |
| Documento de paquete | package document | Declaración de metadatos, recursos y orden |
| Orden de lectura | spine | Secuencia en que se presentan los documentos |
| Documento de navegación | navigation document | Índice interno del EPUB |
| PDF etiquetado | tagged PDF | PDF con estructura lógica interna |
| Validador | validator | Programa que comprueba la conformidad |
| DRM | digital rights management | Sistema que restringe el uso de un archivo |

## Evidencia y criterio de aceptación

**Artefacto:** `capitulo.epub`, `capitulo.pdf` y `notas-diferencias.md`.

Lista de verificación:

- Ambos proceden del mismo original estructurado.
- El EPUB no tiene errores de validación o se explican los pendientes.
- Hay navegación, idioma, texto alternativo y encabezados de tabla.
- Las remisiones y notas funcionan.
- Se probó en al menos dos entornos con letra grande y modo oscuro.
- Las diferencias y lo no probado están escritos.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Conversión automática sin revisar ni probar |
| Suficiente | Dos archivos correctos, validados y probados |
| Sólido | Además decisiones de adaptación razonadas, revisión de accesibilidad y registro repetible |

## Límites

No se enseña a programar XHTML o CSS, ni a construir audiolibros, aplicaciones o EPUB multimedia; el nivel técnico se profundiza en la parte dedicada a Digital publishing, EPUB y accesibilidad. Las especificaciones se revisan y los lectores y tiendas difieren y cambian: verifica la vigencia y prueba de nuevo cuando actualices.

### Accesibilidad

No declares una conformidad que no has evaluado. Si hay carencias, dilo en los metadatos y en las notas, y planifica su corrección. Cuando puedas, incluye en las pruebas a personas que usan tecnologías de apoyo, con su consentimiento y reconociendo su tiempo.

### Uso de IA

Un asistente puede proponer textos alternativos o detectar formato a mano; revisa cada descripción contra la imagen. No confíes en que un archivo generado sea válido sin pasarlo por el validador. Declara el uso.

### Derechos y ética

Incrustar fuentes y reutilizar imágenes en digital requiere que la licencia lo cubra. Un permiso para papel puede no incluir la versión electrónica.

## Fuentes

- W3C, especificación *EPUB 3.3*. Qué respalda: estructura del contenedor, documento de paquete, navegación y diseño fijo. (oficial; verificada: https://www.w3.org/TR/epub-33/; consultada el 2026-12-25)
- W3C, *EPUB Accessibility 1.1*. Qué respalda: requisitos y metadatos de accesibilidad. (oficial; verificada: https://www.w3.org/TR/epub-a11y-11/; consultada el 2026-12-25)
- W3C, *Web Content Accessibility Guidelines (WCAG)*. Qué respalda: contraste, estructura y alternativas textuales. (oficial; verificada: https://www.w3.org/TR/WCAG22/; consultada el 2026-12-25)
- W3C, EPUBCheck, validador de conformidad. Qué respalda: validación de archivos EPUB. (oficial; verificada: https://www.w3.org/publishing/epubcheck/; consultada el 2026-12-25)
- Organización Internacional de Normalización, ISO 32000 (PDF) e ISO 14289 (PDF/UA). La ficha abierta es la de ISO 14289; ISO 32000 queda sin confirmar. Qué respalda: PDF etiquetado y requisitos de accesibilidad. (oficial; ficha confirmada: https://doi.org/10.3403/bsiso14289; consultada el 2026-12-25; contenido no consultado)
- Unión Europea, Directiva (UE) 2019/882 sobre requisitos de accesibilidad de productos y servicios. Qué respalda: inclusión de los libros electrónicos. (oficial; verificada: https://www.legislation.gov.uk/eudr/2019/882/chapter/I; consultada el 2026-12-25)
- Matt Garrish y Markus Gylling, *EPUB 3 Best Practices*. Qué respalda: prácticas de construcción de EPUB. (ficha confirmada: https://d-nb.info/1026938996; consultada el 2026-12-25; contenido no consultado)

## Conexiones y siguiente paso

Esta clase reutiliza la estructura de Jerarquía tipográfica interior, las descripciones de Ilustraciones, figuras y permisos y contrasta con Originales para imprenta: PDF/X. La parte dedicada a Software y producción editorial trata las herramientas, y la de Digital publishing, EPUB y accesibilidad lleva el formato más lejos.

Tus archivos existen. Para que alguien los encuentre necesitan datos que los describan de manera igual en todas partes. Ese es el trabajo de Ficha del libro y metadatos.

---

<div align="center">

**[← Clase 20.17](../../20/17/README.md) · [📘 Bloque 20](../../../partes/20-construccion-integral-de-un-libro.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 20.19 →](../../20/19/README.md)**

[⏮ Bloque 19](../../../partes/19-correccion-y-edicion-profesional.md) · [Bloque 21 ⏭](../../../partes/21-editorial-tradicional-y-cargos.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
