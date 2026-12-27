<div align="center">

# 📗 Clase 24.17 — Photoshop, GIMP y tratamiento de imagen

**Bloque 24 · Software y producción editorial · clase 17 de 29**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 24.16](../../24/16/README.md) · [📘 Bloque 24](../../../partes/24-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.18 →](../../24/18/README.md)**

[⏮ Bloque 23](../../../partes/23-autopublicacion-y-plataformas-online.md) · [Bloque 25 ⏭](../../../partes/25-tipografia-diseno-y-produccion-fisica.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Jefe/a de proyectos editoriales](../../../roles/jefe-proyectos-editoriales.md) · [Diseñador/a editorial y maquetador/a](../../../roles/disenador-editorial-maquetador.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Director/a de audiolibro y productor/a de audio](../../../roles/director-produccion-audio.md)

## Antes de empezar

Ya has colocado imágenes en maquetas y has visto que un aviso de «resolución baja» puede detener una exportación. Esta clase explica de dónde sale ese aviso y qué hacer con él. Recordarás de clases anteriores que se trabaja sobre copias, que cada imagen necesita una ficha y un permiso, y que el archivo se comprueba fuera del programa que lo generó.

El caso conductor es ficticio. Carmen Ledesma prepara un libro sobre los oficios de un pueblo. Tiene una fotografía de su abuelo en el taller de cerería: una copia en papel de trece por dieciocho centímetros, con una esquina doblada, una mancha amarillenta y poco contraste. Quiere que ocupe media página en el libro impreso y que aparezca también en la edición digital.

Vas a producir esa imagen, o una equivalente tuya, en **dos versiones**, una para imprenta y otra para EPUB, con una ficha de parámetros que permita repetir el proceso. Como herramientas se usan Photoshop, comercial, y GIMP, de código abierto; los conceptos valen para otras. Las funciones y condiciones de ambos cambian; verifícalas en la documentación oficial y anota la fecha, porque para esta versión no se consultó.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Calcular los píxeles necesarios para un tamaño impreso y detectar cuándo no alcanzan.
2. Distinguir recorte, redimensionado y remuestreo, y sus efectos sobre la calidad.
3. Corregir tono, contraste y defectos sin destruir el original.
4. Explicar la diferencia entre RGB, CMYK y escala de grises y preguntar a la imprenta lo necesario.
5. Elegir formato y compresión según el destino.
6. Entregar dos versiones con una ficha de parámetros completa.
7. Reconocer cuándo una edición altera el valor documental de una imagen.

## Por qué importa

Una imagen mal preparada arruina una página que por lo demás está bien. Se ve borrosa, grisácea, con bloques de compresión o con colores que no se parecen a los de la pantalla. Y suele descubrirse tarde, cuando el libro está impreso.

El error también ocurre al revés. Quien incluye en un libro digital la fotografía a resolución de imprenta produce un archivo enorme que tarda en abrir, ocupa memoria en lectores modestos y puede superar límites o encarecer la distribución según las condiciones de cada tienda, que hay que verificar. Cada destino pide su versión.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Píxeles y tamaño | La densidad depende del tamaño final | Determina si la imagen se verá nítida |
| Remuestreo | Crea o elimina píxeles calculando | No recupera detalle que no existe |
| Edición no destructiva | Los cambios se guardan aparte | Permite volver atrás y justificar |
| Modo de color | Cómo se codifica cada color | Evita sorpresas entre pantalla y papel |
| Formato y compresión | Cómo se guarda y cuánto se pierde | Afecta calidad, peso y compatibilidad |

## La idea, paso a paso

### Qué es una imagen rasterizada

Una imagen **rasterizada**, o de mapa de bits, es una rejilla de puntos llamados **píxeles**. Cada uno tiene un color. Una foto de 1.800 por 1.200 píxeles tiene 1.800 columnas y 1.200 filas. No hay nada más: el detalle que puede mostrar está limitado por esa rejilla.

Los píxeles no tienen tamaño físico hasta que decides dónde se mostrarán. Los mismos 1.800 píxeles pueden ocupar quince centímetros de papel o una pared entera. En el segundo caso cada píxel se ve como un cuadro.

La relación entre píxeles y tamaño se expresa en **píxeles por pulgada**, abreviados ppi. Una pulgada son 2,54 centímetros. En impresión se habla también de **puntos por pulgada** o dpi, que en sentido estricto se refiere a la máquina de imprimir o al escáner; en la práctica se usan a veces como sinónimos y conviene saber de qué se habla.

### La cuenta que evita casi todos los problemas

Para saber cuántos píxeles necesitas:

> &emsp;píxeles = tamaño impreso en pulgadas × densidad en ppi

Carmen quiere la foto a 12 centímetros de ancho. Doce entre 2,54 da 4,72 pulgadas. A 300 ppi, una cifra muy usada como referencia para fotografía impresa, salen unos 1.417 píxeles de ancho. El valor que exige tu imprenta puede ser otro: pregúntalo.

La cuenta inversa sirve para saber hasta dónde llega lo que ya tienes. Si el archivo mide 900 píxeles de ancho, a 300 ppi da tres pulgadas, unos 7,6 centímetros. A doce centímetros quedaría en unos 190 ppi, probablemente blando.

La cifra de 300 es una convención para imágenes de tono continuo, como las fotografías. El **dibujo de línea**, negro puro sobre blanco, como un grabado, suele pedir densidades mucho mayores, porque los bordes duros delatan la rejilla. Consulta lo que pida la imprenta.

Atención a un malentendido muy extendido. Cambiar el número de ppi que figura en el archivo, **sin remuestrear**, no cambia la imagen: solo cambia la etiqueta que dice a qué tamaño se imprimiría. Una foto de 900 píxeles no mejora por decir «300».

### Obtener el mejor original

Antes de editar, consigue la mejor fuente posible. Si existe el negativo o un archivo de cámara, mejor que una copia. Si solo hay una copia en papel, escanéala con cuidado.

Para escanear, limpia el cristal, no apliques filtros automáticos agresivos y elige una resolución que dé los píxeles que necesitas con margen. La copia de Carmen mide 13 por 18 y la quiere a 12 de ancho: escanear a 600 le da unos 3.000 píxeles en el lado de 13 centímetros, de sobra para recortar y conservar un maestro amplio. Guarda el escaneo en un formato sin pérdida, como TIFF o PNG, y no lo vuelvas a tocar.

Una foto descargada de una red social o enviada por mensajería suele llegar reducida y recomprimida. Pide el archivo original. Y si la foto no es tuya, pide también el permiso.

Si el original está impreso en una revista o un libro, al escanearlo pueden aparecer patrones de interferencia llamados **muaré**, por la trama de puntos de la impresión. Hay filtros que lo reducen a costa de detalle. Además, reproducir lo ya publicado plantea preguntas de derechos.

### Recortar, redimensionar y remuestrear

Son tres operaciones distintas.

**Recortar** elimina parte de la imagen. Reduce los píxeles disponibles: si cortas la mitad del ancho, te queda la mitad de los píxeles. Recorta con la proporción del hueco de la maqueta en mente, y deja margen si la imagen va a sangre.

**Redimensionar sin remuestrear** cambia el tamaño impreso declarado sin tocar los píxeles.

**Remuestrear** cambia el número de píxeles, calculando valores nuevos. Reducir suele funcionar bien. Ampliar inventa píxeles a partir de sus vecinos: la imagen se ve más suave, no más detallada. Existen métodos avanzados de ampliación, algunos basados en aprendizaje automático, que producen resultados que parecen nítidos porque **generan detalles plausibles**. En una fotografía documental, un detalle plausible puede ser falso: una letra en un cartel, un rasgo de un rostro. Si usas uno, decláralo, y no lo uses donde el detalle sea la información.

### Editar sin destruir

La edición **destructiva** modifica los píxeles; al guardar encima, lo anterior desaparece. La **no destructiva** guarda las correcciones como instrucciones separadas que puedes ajustar o quitar.

En Photoshop las **capas de ajuste** y los objetos inteligentes cumplen esa función. GIMP trabaja con capas y, según la versión, ofrece filtros que se pueden reeditar; comprueba lo que permite la tuya. Cuando no haya ajuste reversible, duplica la capa antes de modificarla y conserva la original oculta.

Guarda un **maestro** con capas en el formato nativo del programa (PSD o XCF) o en un TIFF. De él derivan las versiones finales. Nunca uses como maestro un JPEG que abres y vuelves a guardar, porque cada guardado puede degradarlo un poco más.

![Secuencia de seis pasos: conservar el original, evaluar, corregir sin destruir, guardar un maestro y derivar una versión para imprenta y otra para EPUB](../../../assets/diagramas/clases/24-17-1.svg)

La secuencia muestra que las dos versiones finales salen del mismo maestro y no una de la otra. Si derivas la de imprenta a partir de la de pantalla, heredas su escasez de píxeles; si derivas la de pantalla a partir de la de imprenta ya convertida a cuatricromía, puedes heredar una pérdida de color. La figura no vale cuando el destino exige retoques propios: entonces cada rama tendrá sus ajustes, anotados en la ficha.

### No todas las imágenes son fotografías

El procedimiento cambia según lo que la imagen contiene, y aplicar a todas el mismo tratamiento es una fuente frecuente de malos resultados. Conviene reconocer al menos cuatro casos.

El **tono continuo** es la fotografía o la pintura: transiciones suaves entre valores. Admite niveles, enfoque ligero y compresión con pérdida a calidad alta.

El **dibujo de línea** es negro sobre blanco sin grises: un grabado, un plano a tinta, una partitura escaneada. Aquí interesa que el trazo sea nítido y el fondo blanco de verdad. Se escanea en grises a densidad alta, se ajusta con niveles y, si procede, se aplica un **umbral**, que convierte cada píxel en negro o blanco según su luminosidad. Un umbral mal elegido rompe las líneas finas o engorda las sombras. Prueba varios y compara ampliando. No guardes dibujo de línea en JPEG: la compresión deja una nube gris alrededor de cada trazo.

La **captura de pantalla** tiene bordes duros y texto pequeño. Su problema es que nace con pocos píxeles. Ampliarla con un método de suavizado emborrona las letras; a veces es mejor un remuestreo que respete los píxeles, o volver a hacer la captura con la interfaz ampliada o en una pantalla de mayor densidad. Guárdala en PNG. Antes de publicarla, revisa que no muestre nombres, correos o notificaciones ajenas.

La **imagen con transparencia**, como un adorno o una firma, necesita un formato que la conserve, como PNG o TIFF. Piensa dónde irá: un trazo negro sobre fondo transparente desaparece en un lector con modo oscuro. En la versión digital puede ser preferible un fondo claro explícito o una versión que se adapte, y siempre hay que probarlo con el fondo invertido.

### Metadatos escondidos

Un archivo de imagen puede llevar información que no se ve: cámara, fecha, ajustes y a veces las coordenadas del lugar donde se tomó. Se suele llamar metadatos EXIF, e IPTC o XMP para autoría y derechos. Esto es útil en tu maestro, porque documenta origen y autor. Puede ser un problema en el archivo publicado si revela el domicilio de una persona.

Decide qué viaja en la versión final. Conserva autoría y aviso de derechos si corresponde; elimina ubicación y datos personales que nadie necesita. Los programas suelen ofrecer opciones de exportación para ello. Compruébalo abriendo las propiedades del archivo exportado, no confiando en la casilla.

### Muchas imágenes a la vez

Un libro de oficios no tiene una foto, tiene sesenta. La disciplina que funciona con una se hunde si no se organiza.

Usa nombres estables y ordenables que no dependan de la página, porque las páginas cambian. Por ejemplo, capítulo, número de orden y descripción breve: `c03-02-cereria-maestro.tif`. Evita espacios, tildes y nombres como «foto buena.jpg». Mantén carpetas separadas para originales, maestros, imprenta y digital.

Lleva una hoja de cálculo o una tabla con una fila por imagen: archivo, procedencia, permiso, tamaño previsto, píxeles disponibles, estado y observaciones. La columna de píxeles disponibles, rellenada al principio, avisa de qué imágenes no podrán ir grandes antes de que el diseño cuente con ello.

Los procesos por lotes, mediante acciones en Photoshop o mediante funciones de automatización en otros programas, pueden reducir y convertir muchas derivadas. Úsalos solo en la última etapa, sobre copias, y con un muestreo posterior. Cada imagen necesita su corrección de tono; el lote sirve para lo que es igual en todas, como el formato de salida.

### Tono y contraste

Una foto vieja suele tener el blanco amarillento y el negro grisáceo. El **histograma** es un gráfico que muestra cuántos píxeles hay de cada luminosidad, de negro a la izquierda a blanco a la derecha. Si la curva ocupa solo el centro, faltan negros y blancos: poco contraste.

Las herramientas de **niveles** y **curvas** permiten decir qué valor debe ser negro y cuál blanco, y cómo se reparten los intermedios. Ajusta con moderación. Si empujas demasiado, las sombras se empastan y las luces se queman: zonas planas donde antes había textura. Mira el histograma y mira la foto a tamaño real.

En papel, la tinta tiende a expandirse un poco, fenómeno conocido como **ganancia de punto**, y las imágenes pueden imprimirse más oscuras y apagadas que en pantalla, sobre todo en papeles sin estucar. Por eso una sombra que en pantalla apenas se distingue puede desaparecer. Pide una prueba cuando la imagen importe.

Para la mancha amarillenta, convertir a escala de grises la elimina visualmente en parte. Pero piensa si el tono de la copia es información: un libro sobre objetos del pasado quizá quiera conservar el aspecto de la fotografía tal como está. Es una decisión editorial; escríbela.

### Defectos y retoque

Las herramientas de clonado y corrección copian textura de una zona sana sobre una dañada. Sirven para polvo, rayas y dobleces pequeños. Trabaja en una capa nueva y amplía para ver lo que haces.

Con la esquina doblada de Carmen hay una frontera. Reconstruir un fondo liso de pared es razonable. Inventar la mano que la doblez tapó es crear algo que nadie fotografió. En ese caso es preferible recortar o dejar el daño visible.

![Cuatro cuadrantes que cruzan el tipo de imagen, documental o ilustrativa, con el tipo de cambio, técnico o de contenido](../../../assets/diagramas/clases/24-17-3.svg)

La matriz separa dos preguntas que suelen mezclarse: qué clase de imagen es y qué clase de cambio haces. En una imagen documental, el cambio de contenido compromete la confianza del lector. En una ilustración, el problema es sobre todo el derecho de su autor sobre la obra. La frontera entre técnico y contenido no siempre es nítida: un recorte que deja fuera a una persona puede cambiar lo que la foto cuenta.

### Color: RGB, CMYK y grises

**RGB** describe el color como mezcla de luz roja, verde y azul; es el modo de las pantallas. **CMYK** describe mezcla de tintas cian, magenta, amarillo y negro; es el de la impresión a color habitual. **Escala de grises** usa un solo canal de luminosidad.

Hay colores de pantalla que las tintas no pueden reproducir: quedan fuera de la **gama** de la impresión. Al convertir, se sustituyen por otros cercanos, y los azules o verdes intensos suelen apagarse.

La conversión a CMYK depende del **perfil**, que corresponde a una combinación de máquina, tinta y papel. No existe un CMYK universal. Muchas imprentas piden imágenes en RGB con perfil incrustado y convierten ellas; otras exigen CMYK con un perfil concreto. Pregunta antes de convertir, y si conviertes, hazlo al final, desde el maestro en RGB.

Photoshop permite trabajar y convertir a CMYK. En GIMP el soporte de CMYK ha sido históricamente limitado y ha ido cambiando: verifica en tu versión qué puede previsualizar y exportar. Si no alcanza, entrega en RGB o grises según acuerdo, o convierte con otra herramienta.

Para interior en una tinta, convierte a grises y ajusta el contraste **después** de convertir, porque dos colores distintos pueden volverse el mismo gris.

### Enfoque

El remuestreo suaviza. Un enfoque ligero al final, sobre la versión ya en su tamaño de salida, recupera sensación de nitidez. No crea detalle y, en exceso, produce halos claros alrededor de los bordes. Aplícalo en la derivada, no en el maestro, porque cada tamaño pide un grado distinto.

### Formatos y compresión

**TIFF** admite compresión sin pérdida y es habitual para imprenta. **PNG** es sin pérdida y adecuado para capturas, gráficos y transparencias. **JPEG** comprime con pérdida: descarta información que el ojo nota menos; a calidad alta es apenas visible y a calidad baja aparecen bloques y halos. EPUB 3 admite como tipos de imagen básicos JPEG, PNG, GIF, SVG y, desde su versión 3.3, WebP, aunque conviene probar el comportamiento en los lectores a los que apuntas.

![Comparación entre la versión de una imagen para imprenta y la versión para libro digital en tamaño, color, formato y peso](../../../assets/diagramas/clases/24-17-2.svg)

La comparación muestra que no hay una «mejor calidad» en abstracto, sino adecuación al destino. Para la versión digital, decide el ancho en píxeles según cómo se mostrará: una foto a ancho de pantalla rara vez necesita los miles de píxeles de un maestro. Las pantallas de alta densidad piden más que las antiguas, y el lector puede querer ampliar, así que deja margen sin exagerar. El esquema no cubre libros de diseño fijo con ampliación intensiva.

### Comprobar la imagen dentro del libro

Una imagen no está terminada cuando se ve bien en el editor, sino cuando funciona donde se va a leer. Son dos comprobaciones distintas.

En la maqueta, coloca la versión de imprenta al tamaño previsto y mira tres cosas. La primera, la resolución efectiva que indica el programa: confirma que tu cálculo era correcto y que nadie escaló el marco después. La segunda, la relación con la página: una foto oscura junto a texto ligero pesa más de lo que parecía aislada, y a veces pide aligerar las sombras o darle más aire. La tercera, el pie: que esté junto a su imagen, que identifique lo que se ve y que cite a quien corresponda.

Después exporta el PDF y ábrelo fuera. Las opciones de exportación pueden volver a comprimir o reducir las imágenes sin que lo notes. Amplía una zona con detalle y compárala con tu derivada. Si ha perdido nitidez, revisa los ajustes de compresión y de reducción de resolución del exportador.

En el libro digital, abre el EPUB en al menos dos lectores. Comprueba que la imagen no se sale de la pantalla en un teléfono, que no queda diminuta en una tableta, que el pie no se separa de ella en una página distinta y que se ve aceptable en modo oscuro y en una pantalla en grises. Activa la lectura en voz alta si tienes una a mano y escucha cómo se anuncia la imagen. Si oyes el nombre del archivo, falta el texto alternativo.

Anota lo que viste en la ficha. Una frase como «probado en dos lectores; en el de tinta electrónica las sombras pierden detalle, aceptado» es suficiente y evita que alguien repita la misma investigación.

### Cuando el original no alcanza

A veces la cuenta dice que la imagen no puede ir al tamaño que quieres y no hay otra copia. No es un fracaso; es una decisión con varias salidas. Puedes publicarla más pequeña, que suele ser la mejor. Puedes acompañar la reducida con un detalle recortado solo si el detalle tiene píxeles suficientes para su propio tamaño. Puedes encargar un dibujo basado en ella, declarado como tal. O puedes publicarla grande y blanda, diciendo en el pie que se reproduce desde un original pequeño, cuando su valor testimonial lo justifique.

Lo que no conviene es disimular. Un enfoque exagerado o una ampliación generativa producen una apariencia de calidad que engaña al lector y, si la imagen es un documento, también a quien investigue con tu libro en la mano.

### Texto dentro de la imagen y texto alternativo

No pongas texto importante dentro de la imagen si puede ir como texto del libro: un pie de foto compuesto se amplía, se busca y se lee en voz alta. En la versión digital, escribe **texto alternativo** que diga lo que la imagen aporta en ese punto. Para la foto de Carmen: «Un hombre con delantal sumerge mechas en un recipiente; detrás cuelgan velas en racimos». No digas «foto del abuelo», que no dice qué se ve; el parentesco puede ir en el pie.

## Ejemplo guiado

El caso es inventado.

**Paso 1. Original y ficha.** Carmen escanea la copia a 600 en color, guarda `cereria-original.tif` y abre una ficha: procedencia, álbum familiar; autor desconocido; quién la presta; permiso de la familia; daños observados.

**Paso 2. Evaluación.** El histograma muestra que faltan negros y blancos. La doblez toca la pared, no al hombre ni las velas.

**Paso 3. Maestro.** Duplica, endereza y recorta dejando margen. Añade un ajuste de niveles. Clona textura de pared sobre la doblez en una capa aparte. Guarda `cereria-maestro`.

**Antes y después.** Antes: blancos beis, negros grises, raya blanca diagonal en la esquina. Después: rango tonal completo sin sombras empastadas, esquina continua, grano conservado. No elimina el grano, porque forma parte de la copia.

**Paso 4. Decisión de color.** El interior va a una tinta. Convierte a grises y reajusta el contraste.

**Paso 5. Versión imprenta.** La foto irá a 12 centímetros. Remuestrea, si hace falta, a unos 1.417 píxeles de ancho a 300 ppi, el valor que su imprenta ficticia ha confirmado. Enfoca levemente. Guarda `cereria-imprenta.tif`.

**Paso 6. Versión EPUB.** Desde el maestro, en RGB o grises según quiera el aspecto, reduce a 1.200 píxeles de ancho y guarda como JPEG de calidad alta. Mira el peso y la abre al 100 % para buscar artefactos.

**Paso 7. Comprobación.** Coloca la de imprenta en la maqueta: el panel de vínculos indica la resolución efectiva esperada. Abre la del EPUB en un lector con ampliación. Imprime la página en su impresora para ver las sombras, sabiendo que no sustituye una prueba de imprenta.

**Ficha final.** Tamaño impreso, píxeles, ppi, modo de color, formato, calidad, correcciones, perfil, fecha y persona. Con ella, alguien puede rehacer ambas versiones desde el original.

### Segundo caso: un plano dibujado

Carmen tiene además un plano del taller hecho por su tío con bolígrafo azul en una hoja cuadriculada. También es un caso inventado. El tratamiento es distinto del de la fotografía.

Lo que importa en el plano son las líneas y los rótulos: dónde estaba la caldera, dónde los moldes. La cuadrícula es ruido. Escanea en color a densidad alta. Como el trazo es azul y la cuadrícula gris claro, mira los canales por separado: en alguno la cuadrícula casi desaparece y el trazo queda oscuro. Parte de ese canal, ajusta niveles hasta que el papel sea blanco y revisa que ninguna línea fina se haya cortado.

Los rótulos manuscritos son apenas legibles al reducir el plano a media página. Hay dos opciones. Conservar la letra del tío y añadir en el pie una leyenda numerada con la transcripción, o borrar los rótulos y componerlos como texto. La primera respeta el documento; la segunda se lee mejor. Carmen conserva el dibujo y añade números pequeños en una capa aparte, con su leyenda compuesta debajo. Declara en el pie que los números fueron añadidos.

El texto alternativo del plano no puede ser «plano del taller». Debe decir lo que alguien necesita saber: «Plano de una habitación rectangular; la caldera está al fondo a la izquierda, la mesa de moldes en el centro y la puerta a la calle en el lado corto derecho». Si hay más información, ofrécela en el texto del libro, donde todos la aprovechan.

Este plano también muestra un límite de la imagen rasterizada: si quisieras redibujarlo limpio y ampliable, lo harías con vectores, que es el tema de la clase siguiente.

## Práctica

**Materiales.** Una fotografía propia o de dominio público, con defectos si es posible; un escáner o el archivo original; GIMP o Photoshop con licencia legítima; una maqueta o un documento de prueba y un lector de EPUB.

**Tiempo estimado.** Unas dos horas y media.

1. **Original y derechos (20 minutos).** Crea la carpeta `original/` y la ficha.
2. **Cálculo (15 minutos).** Define tamaño impreso y calcula píxeles.
3. **Maestro (50 minutos).** Recorte, tono y defectos en capas.
4. **Derivada de imprenta (20 minutos).** Guarda `imagen-imprenta`.
5. **Derivada digital (20 minutos).** Guarda `imagen-epub`.
6. **Comprobación (20 minutos).** Colócalas, mídelas y amplíalas.
7. **Ficha (15 minutos).** Completa `ficha-parametros.md` con texto alternativo.

**Entregables.** Original intacto, maestro, dos derivadas y ficha.

## Ejercicios

**1. La cuenta.** Calcula los píxeles para imprimir a 300 ppi una imagen de 8 por 10 centímetros.

*Criterio de aceptación:* muestra conversión y resultado.

*Solución comentada:* 8 cm son 3,15 pulgadas y 10 cm son 3,94; salen alrededor de 945 por 1.181 píxeles.

**2. Hasta dónde llega.** Un archivo mide 1.000 píxeles de ancho. ¿Qué ancho impreso da a 300 ppi?

*Criterio de aceptación:* respuesta en centímetros y alternativas si se quiere más grande.

*Pista:* divide, convierte y compara con la opción de pedir otro original.

**3. Etiqueta frente a píxeles.** Cambia los ppi de un archivo con y sin remuestreo y compara dimensiones.

*Criterio de aceptación:* explicas por qué una operación no altera la imagen.

**4. Compresión.** Guarda una misma imagen en JPEG a calidad alta y baja. Amplía y compara peso y defectos.

*Criterio de aceptación:* tabla con peso y defectos observados.

*Pista:* mira bordes con texto y cielos lisos.

**5. Alternativo.** Escribe tres textos alternativos para la misma foto en tres contextos: oficios, moda, historia familiar.

*Criterio de aceptación:* cada uno destaca lo relevante para su contexto sin inventar.

*Solución comentada:* cambia el foco: la técnica, la ropa, la persona. Si no sabes quién es, no lo digas.

**6. Frontera documental.** Describe tres cambios y sitúalos en la matriz.

*Criterio de aceptación:* indicas qué declararías en el pie o la nota.

**7. Umbral.** Escanea un dibujo a lápiz o tinta propio y prueba tres umbrales distintos.

*Criterio de aceptación:* comparas los tres ampliados y al tamaño impreso, señalas qué líneas se pierden y justificas tu elección, incluida la de no usar umbral.

*Pista:* un trazo a lápiz con presión variable suele perder los finales suaves; puede convenir dejarlo en grises.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Foto borrosa impresa | Pocos píxeles para el tamaño | Original mayor o tamaño menor |
| Pixelada pese a «300 ppi» | Se cambió solo la etiqueta o se amplió | Calcular píxeles reales |
| Original perdido | Se guardó encima | Carpeta de originales intacta |
| Sombras empastadas | Contraste excesivo o ganancia de punto | Suavizar sombras y pedir prueba |
| Colores apagados | Conversión a cuatricromía no prevista | Previsualizar con el perfil acordado |
| Bloques y halos | JPEG recomprimido o calidad baja | Derivar desde el maestro |
| EPUB muy pesado | Se usó la versión de imprenta | Versión propia para pantalla |

El más irreversible es sobrescribir el original. No hay ajuste que devuelva los píxeles perdidos, y con una fotografía familiar prestada puede no haber segunda oportunidad. La carpeta intacta y la copia de seguridad son el control más barato de todo el bloque.

El segundo es editar mirando solo al 25 %. A esa escala no se ven ni los halos ni los parches clonados repetidos. Revisa al 100 % y también a tamaño impreso.

## Autoevaluación

**1. ¿Cuántos píxeles de ancho pide una imagen de 10 cm a 300 ppi?**

<details><summary>Respuesta</summary>

Unos 1.181: diez entre 2,54 son 3,94 pulgadas, por 300.

</details>

**2. ¿Por qué ampliar no recupera detalle?**

<details><summary>Respuesta</summary>

Porque los píxeles nuevos se calculan a partir de los existentes o se generan por un modelo; no proceden de la escena fotografiada.

</details>

**3. ¿Qué ventaja tiene un ajuste en capa aparte?**

<details><summary>Respuesta</summary>

Puede modificarse o quitarse después y deja constancia de lo hecho.

</details>

**4. ¿Por qué no hay un único CMYK?**

<details><summary>Respuesta</summary>

Porque la conversión depende de la combinación de máquina, tinta y papel descrita en un perfil.

</details>

**5. ¿Cuándo usar PNG en vez de JPEG?**

<details><summary>Respuesta</summary>

Con capturas, gráficos de bordes duros, texto o transparencia, donde la compresión con pérdida se nota.

</details>

**6. ¿Qué debe llevar la ficha de parámetros?**

<details><summary>Respuesta</summary>

Procedencia y permiso, tamaño y píxeles, modo y perfil, formato y calidad, correcciones, fecha y responsable.

</details>

**7. ¿Cuándo una corrección deja de ser técnica?**

<details><summary>Respuesta</summary>

Cuando cambia lo que la imagen afirma que ocurrió o estaba presente: añadir, quitar o combinar elementos.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| píxel | pixel | Unidad mínima de una imagen rasterizada |
| ppi | pixels per inch | Densidad de píxeles al tamaño mostrado |
| remuestreo | resampling | Cálculo de un nuevo número de píxeles |
| histograma | histogram | Gráfico de distribución de luminosidad |
| capa de ajuste | adjustment layer | Corrección que se aplica sin alterar la imagen base |
| gama | gamut | Conjunto de colores reproducibles por un dispositivo |
| perfil de color | color profile | Descripción del comportamiento de color de un dispositivo |
| ganancia de punto | dot gain | Expansión de la tinta que oscurece la impresión |
| compresión con pérdida | lossy compression | Reducción de tamaño que descarta información |

## Evidencia y criterio de aceptación

El artefacto es una imagen en dos versiones, para imprenta y para EPUB, con ficha de parámetros.

Lista de verificación:

- Existe el original sin modificar.
- El cálculo de píxeles figura y coincide con la derivada.
- Las dos derivadas salen del maestro.
- El modo de color responde a un acuerdo o está marcado como pendiente.
- La ficha incluye permisos, correcciones y texto alternativo.
- Se revisó al 100 % y en el destino.

Rúbrica:

- **Insuficiente:** una sola versión, sin original o sin parámetros.
- **Suficiente:** dos versiones adecuadas y ficha completa.
- **Sólido:** además, decisiones documentales razonadas y proceso reproducible por otra persona.

## Límites

No se cubre fotografía, calibración profesional ni retoque avanzado. Las cifras de densidad son referencias habituales, no requisitos universales; manda la especificación del destino. La calidad final en papel solo la demuestra una prueba impresa.

Las herramientas con IA que rellenan, amplían o colorean generan contenido que no estaba en la foto. En un libro documental evítalo o decláralo claramente, y no subas fotografías de personas a servicios externos sin consentimiento.

En derechos, poseer la copia en papel no equivale a ser titular de los derechos sobre la imagen; la situación depende de la ley aplicable y no es asesoría legal. En ética, considera a las personas retratadas y a sus familias.

### Preguntas frecuentes

**¿Sirve una foto del móvil de una copia en papel?** A veces, si no hay otra opción, con luz difusa y sin reflejos. Un escaneo suele ser más regular.

**¿A qué densidad debo escanear?** A la que dé los píxeles que necesitas tras el recorte, con margen. Para una copia pequeña que quieres ampliar, la densidad sube en la misma proporción que la ampliación: doblar el tamaño impreso pide doblar la densidad de escaneo. Más allá del detalle que la copia contiene, solo obtienes archivos grandes con el mismo contenido.

**¿Puedo usar imágenes generadas por IA para rellenar huecos?** No en un libro que documenta hechos sin declararlo, porque el lector supondrá que son testimonios. Si las usas como ilustración, identifícalas como tales, registra la herramienta y revisa las condiciones de uso vigentes.

**¿Debo colorear una foto antigua?** Es una intervención de contenido. Si lo haces, dilo en el pie y conserva la versión original.

**¿Qué hago con una foto en la que aparece alguien que no puedo identificar?** Publica la duda como duda. Puedes escribir que la persona no ha sido identificada y ofrecer una vía de contacto para quien la reconozca. No le pongas un nombre por parecido, porque un pie impreso se repite después como si fuera un dato comprobado.

## Fuentes

- Documentación oficial de GIMP. Respalda capas, niveles, curvas y exportación. (ficha confirmada: https://docs.gimp.org/; consultada el 2026-12-25; contenido no consultado).
- Documentación oficial de Adobe Photoshop. Respalda capas de ajuste, remuestreo y conversión de color. (verificada: https://helpx.adobe.com/photoshop/desktop.html; consultada el 2026-12-25).
- W3C, EPUB 3.3. Respalda los tipos de imagen admitidos. (oficial; verificada: https://www.w3.org/TR/epub-33/; consultada el 2026-12-25).
- W3C, Web Content Accessibility Guidelines (WCAG) 2.2. Respalda el texto alternativo. (oficial; verificada: https://www.w3.org/TR/WCAG22/; consultada el 2026-12-25).
- Bruce Fraser, Chris Murphy y Fred Bunting, Real World Color Management. Respalda perfiles y conversión de color. (ficha confirmada: https://lccn.loc.gov/2004559374; consultada el 2026-12-25; contenido no consultado).
- ISO 12647, control de procesos de impresión. Respalda que la reproducción depende de condiciones de impresión definidas. (oficial; ficha confirmada: https://committee.iso.org/standard/57816.html; consultada el 2026-12-25; contenido no consultado; el título de la ficha respalda la atribución general).

## Conexiones y siguiente paso

Se relaciona con Ilustraciones, figuras y permisos, donde se trata quién puede autorizar una imagen, y con Adobe InDesign, donde se colocan y se comprueba su resolución efectiva. Se enlaza con Pruebas de color y ploteado para confirmar el resultado en papel.

La siguiente, Illustrator, Inkscape y vectores, presenta la otra gran familia gráfica: dibujos descritos por trazos, que no dependen de una rejilla y que para diagramas, mapas y logotipos resuelven problemas que aquí no tenían solución.

---

<div align="center">

**[← Clase 24.16](../../24/16/README.md) · [📘 Bloque 24](../../../partes/24-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.18 →](../../24/18/README.md)**

[⏮ Bloque 23](../../../partes/23-autopublicacion-y-plataformas-online.md) · [Bloque 25 ⏭](../../../partes/25-tipografia-diseno-y-produccion-fisica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
