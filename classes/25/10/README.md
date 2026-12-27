<div align="center">

# 📗 Clase 25.10 — Resolución, formatos de imagen y PDF/X

**Bloque 25 · Tipografía, diseño y producción física · clase 10 de 24**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 25.09](../../25/09/README.md) · [📘 Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 25.11 →](../../25/11/README.md)**

[⏮ Bloque 24](../../../partes/24-software-y-produccion-editorial.md) · [Bloque 26 ⏭](../../../partes/26-digital-publishing-epub-y-accesibilidad.md)

</div>

---

**Roles que más usan esta parte:** [Corrector/a ortotipográfico y de pruebas](../../../roles/corrector-ortotipografico.md) · [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Diseñador/a editorial y maquetador/a](../../../roles/disenador-editorial-maquetador.md) · [Ilustrador/a](../../../roles/ilustrador.md) · [Diseñador/a de cubiertas](../../../roles/disenador-cubiertas.md) · [Especialista en preprensa y producción gráfica](../../../roles/especialista-preprensa.md)

## Antes de empezar

Ya sabes que el color de la pantalla no viaja intacto al papel y que la conversión es una decisión con momento y responsable. En la clase sobre cubiertas compusiste una imagen con título. Ahora toca mirar lo que hay debajo: la materia digital de las imágenes y el archivo que las reúne y las lleva a la imprenta.

El caso conductor es el de Nayeli Quiroga, personaje inventado, que prepara un libro de historia local titulado *La calle de los toneleros*. Tiene treinta y tantas fotografías de procedencias muy distintas: unas escaneadas de álbumes familiares, otras tomadas con un teléfono y alguna enviada por mensajería, además de un plano del barrio dibujado a mano. La imprenta le pidió «un PDF/X con sangrado y fuentes incrustadas». Nayeli no sabe qué significa la mitad de esa frase.

Vas a producir una **lista de verificación de un PDF/X con la resolución de cada imagen y el estado de las fuentes incrustadas**. Es un documento corto que responde a una pregunta: ¿este archivo se puede imprimir como esperamos?

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Distinguir píxeles, resolución efectiva y tamaño de salida.
2. Calcular si una imagen alcanza para un tamaño de página determinado.
3. Elegir entre JPEG, TIFF, PNG y formatos vectoriales según el contenido y el momento del trabajo.
4. Explicar por qué incrustar fuentes y qué puede impedirlo.
5. Describir qué es PDF/X, qué garantiza y qué no garantiza.
6. Revisar un archivo exportado y registrar hallazgos con su corrección.

## Por qué importa

Una imagen floja no avisa. En la pantalla del diseñador, reducida para que quepa la página entera, se ve bien. Impresa, con la vista a treinta centímetros, aparecen los cuadrados, los halos o una borrosidad que ningún impresor puede reparar, porque la información que falta no está en ninguna parte.

Y un archivo mal empaquetado produce sorpresas de otra clase: una letra sustituida por otra, una línea de texto que se desplaza, un logotipo que desaparece, una transparencia que se imprime como un rectángulo. Cada una es barata de detectar antes y cara después.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Píxeles | La imagen es una rejilla finita | Fija cuánto detalle existe |
| Resolución efectiva | Píxeles repartidos en el tamaño final | Predice la nitidez impresa |
| Formatos | Cada uno comprime o conserva distinto | Evita degradar al guardar |
| Vectores | La forma se describe con curvas | Mantiene nítidos planos y logotipos |
| Fuentes incrustadas | El archivo lleva las letras consigo | Impide sustituciones |
| PDF/X | Norma que restringe lo que un PDF puede contener | Reduce ambigüedades en el intercambio |

## La idea, paso a paso

### Una imagen es una cantidad de puntos

Una fotografía digital es una rejilla. Cada casilla, llamada **píxel**, guarda un color. Un archivo de 3.000 por 2.000 píxeles tiene seis millones de casillas y nada más. Esa es toda la información que hay.

El archivo en sí no tiene tamaño físico. No mide centímetros. Los adquiere cuando decides a qué tamaño lo vas a mostrar. La misma rejilla puede ocupar una estampilla o una pared: en el primer caso los píxeles quedan diminutos y apretados, en el segundo cada uno es un cuadrado visible.

Muchos archivos llevan escrita una cifra como «72 ppp». Es solo una etiqueta que sugiere un tamaño de salida. Cambiarla sin remuestrear no añade ni quita un solo píxel. Este es el malentendido más extendido: alguien abre una foto, ve 72, la cambia a 300 marcando la casilla que genera píxeles nuevos y cree haberla «mejorado». El programa ha inventado puntos promediando los vecinos. El archivo pesa más y no tiene más detalle.

### Resolución efectiva

La cifra que importa es la **resolución efectiva**: cuántos píxeles reales caen en cada pulgada del tamaño final. Se suele expresar en ppp, puntos o píxeles por pulgada; en inglés, *ppi* para la imagen y *dpi* para el dispositivo de salida, que no son lo mismo. La impresora tiene su propia rejilla, mucho más fina, con la que construye las tramas.

El cálculo es una división. Toma el ancho en píxeles. Toma el ancho final en milímetros y divídelo entre 25,4 para obtener pulgadas. Divide lo primero por lo segundo.

Un ejemplo. Una foto de 1.200 píxeles de ancho ocupará 100 milímetros. Son 100 entre 25,4, unas 3,94 pulgadas. 1.200 entre 3,94 da cerca de 305 ppp. Alcanza. La misma foto a página completa de 170 milímetros, unas 6,69 pulgadas, queda en unos 179 ppp. Ya no es lo mismo.

También se puede hacer al revés, que es lo más útil cuando pides imágenes: para ocupar 170 milímetros a 300 ppp necesitas 170 entre 25,4 por 300, unos 2.008 píxeles de ancho.

![Cinco pasos para saber si una imagen tiene píxeles suficientes para el tamaño al que se imprimirá en la página](../../../assets/diagramas/clases/25-10-1.svg)

La figura ordena el cálculo en cinco pasos y su conclusión es que no puedes juzgar una imagen sin saber a qué tamaño irá. Deja de valer como diagnóstico completo porque los píxeles miden cantidad, no calidad: una foto con muchos píxeles puede estar desenfocada, movida o haber sido ampliada antes por otra persona.

### ¿Cuánta resolución hace falta?

La orientación habitual para fotografías en impresión de libro es de unos 300 ppp al tamaño final. Para dibujos de línea en blanco y negro puro, sin grises, se suele pedir bastante más, del orden de 600 a 1.200, porque sus bordes duros delatan la escalera de píxeles. No son leyes. Dependen de la trama de impresión, el papel y la distancia de lectura. La imprenta o el servicio te darán su criterio; anótalo.

¿Qué pasa si una foto queda en 200? En papel absorbente y a tamaño moderado puede resultar aceptable. ¿Y en 100? Probablemente se note. La decisión es editorial: una imagen insustituible y pequeña de una fiesta de 1950 merece un lugar aunque sea imperfecta. Puedes imprimirla más pequeña, con lo que su resolución efectiva sube, o a su tamaño con una nota honesta en el pie. Lo que no conviene es fingir que no hay problema.

Tampoco conviene el exceso. Una imagen de 1.200 ppp efectivos no se ve mejor que una de 300 en una trama corriente; solo hace pesado el archivo. Muchas configuraciones de exportación remuestrean hacia abajo las que superan un umbral. Comprueba cuál es, porque un valor pensado para pantalla puede arruinarte todo el libro sin avisar.

### Gris, línea y profundidad de tono

No todas las imágenes son de color, y el modo en que están guardadas cambia cómo se tratan. Una imagen en **escala de grises** tiene para cada píxel un valor entre el negro y el blanco. Una imagen de **mapa de un bit**, a veces llamada de línea, solo admite dos estados: negro o blanco. Un tercer caso es la imagen en color que en el interior se imprimirá en negro.

Un grabado, un plano a tinta o una partitura piden tratarse como línea: bordes duros, sin grises intermedios, y por eso resoluciones altas. Una fotografía en blanco y negro pide escala de grises, aunque se llame «en blanco y negro»; si la conviertes a un bit, desaparecen las sombras suaves y quedan manchas. El contraejemplo es habitual: alguien escanea un retrato antiguo con el ajuste para documentos de texto y el rostro se vuelve una máscara.

Al convertir una foto de color a gris conviene hacerlo tú, mirando el resultado, y no dejarlo para el último paso automático. Los escaneos antiguos suelen salir apagados, con el negro que no llega a negro y el blanco amarillento. Ajustar los extremos de la escala devuelve cuerpo a la imagen. Hazlo con moderación: en papel absorbente las sombras tienden a cerrarse, así que una foto que en pantalla parece correcta puede quedar empastada. Si la imprenta te da una recomendación sobre puntos máximos y mínimos, úsala.

El **enfoque** digital, o *sharpening*, aumenta el contraste en los bordes. Un poco, aplicado al tamaño final, ayuda a compensar la suavidad que introduce la trama. Demasiado dibuja halos claros alrededor de las figuras. Y no rescata una foto movida: realza el defecto. Guarda siempre una copia sin enfocar.

La **profundidad de bits** indica cuántos niveles distintos puede guardar cada canal. Ocho bits son 256 niveles, suficientes para el resultado final. Dieciséis dan margen para correcciones fuertes sin que aparezcan escalones en los cielos o en los degradados, y se reducen a ocho al final. No todas las variantes de archivo admiten la profundidad alta en la entrega, otra razón para separar el archivo de trabajo del de salida.

### Imágenes de origen: escanear y pedir

Cuando escaneas, decides los píxeles. Si una foto de 9 centímetros de ancho se imprimirá a 18, la estás ampliando al doble, así que escanea a unos 600 para obtener 300 efectivos. La fórmula es: resolución de escaneo igual a resolución deseada por factor de ampliación.

Escanear una página ya impresa, por ejemplo un recorte de periódico, produce **muaré**, un dibujo de ondas que surge al superponer la trama del original con la rejilla del escáner y luego con la trama nueva. Los escáneres suelen ofrecer una función de destramado. Funciona a medias. El mejor remedio es encontrar la fotografía original.

Con las imágenes que envían otras personas, el enemigo es la mensajería. Muchas aplicaciones reducen y recomprimen las fotos al enviarlas. Pide el archivo original, enviado como documento o por un servicio de transferencia, y explica por qué. Una frase sirve: «Necesito el archivo tal como salió de la cámara, sin reenviar por el chat».

### Formatos de imagen

El formato decide cómo se guarda la rejilla. La diferencia principal es si la **compresión** pierde información.

**JPEG** comprime con pérdida. Descarta detalles que el ojo nota poco y logra archivos pequeños. Con calidad alta y guardado una vez, es perfectamente utilizable para fotografías. El daño se acumula si abres, retocas y vuelves a guardar varias veces: aparecen bloques y halos alrededor de los bordes. No sirve bien para texto o líneas finas.

**TIFF** admite guardar sin pérdida, con o sin compresión. Es el formato de trabajo habitual para imágenes que van a imprenta: pesa más, pero no se degrada al reguardar. Puede contener CMYK.

**PNG** comprime sin pérdida y admite transparencia. Es muy bueno para capturas de pantalla, gráficos con colores planos e imágenes para la web. No está pensado para CMYK, así que habrá una conversión más adelante.

También existen los formatos propios de cada programa, que conservan capas, y los formatos de cámara, que guardan los datos casi sin procesar. Consérvalos como originales; no suelen ser lo que se entrega.

Cambiar la extensión de un archivo no cambia su formato. Y pasar un JPEG dañado a TIFF no lo repara: conserva fielmente el daño.

### Vectores

Un **gráfico vectorial** no guarda puntos, sino instrucciones: una línea desde aquí hasta allá, una curva con tal forma, un relleno de tal color. Al ampliarlo se recalcula y sigue nítido. Los logotipos, planos, diagramas y gráficos de datos deberían ser vectoriales siempre que se pueda. Los formatos habituales son SVG, EPS y el propio PDF.

![Comparación entre imágenes de mapa de bits y gráficos vectoriales en cuanto a cómo guardan la forma y qué pasa al ampliarlas](../../../assets/diagramas/clases/25-10-2.svg)

La comparación muestra la diferencia de fondo y que un PDF puede mezclar ambos mundos. De ahí que «lo paso a PDF» no convierta nada: si metes una foto pequeña en un PDF, sigue siendo una foto pequeña. La figura no cubre la conversión automática de un dibujo en píxeles a trazos, que existe, da resultados variables y requiere revisión.

El plano dibujado a mano de Nayeli es un buen caso. Puede escanearlo a alta resolución como línea, o redibujarlo en un programa vectorial. Redibujarlo permite además ajustar el grosor de los trazos y el tamaño de los rótulos para que se lean en la página, cosa que un escaneo reducido no permite. Cuida los filetes muy finos: una línea de una fracción mínima de punto puede verse en pantalla y desaparecer en papel.

### Transparencias y enlaces

Los programas de diseño permiten sombras, fundidos y opacidades parciales. Son **transparencias**, y algunos procesos antiguos no las manejan: hay que «aplanarlas», es decir, convertirlas en objetos opacos equivalentes, lo que a veces produce líneas finas o cambios de color. Qué variante de archivo aceptas determina si pueden quedar vivas.

Los programas de maquetación no suelen copiar las imágenes dentro del documento: guardan un **enlace** al archivo externo y muestran una vista reducida. Si mueves o renombras la imagen, el enlace se rompe y al exportar puede salir la vista reducida. Antes de exportar, revisa el panel de enlaces y que no haya ninguno perdido ni desactualizado.

### Orden de archivos: el detalle que evita desastres

Buena parte de los errores de imagen no son técnicos, sino de organización. Treinta fotografías con nombres como «IMG_4021», «foto nueva» y «foto nueva final» producen tarde o temprano que entre la versión equivocada. Un sistema sencillo basta: un nombre con capítulo, número de figura y una palabra descriptiva, como `03-02-toneleria.tif`; tres carpetas, para originales intactos, copias de trabajo e imágenes finales; y una tabla que relacione cada archivo con su pie, su procedencia, su permiso y su estado.

La regla de oro es que el original no se toca. Se copia y se trabaja sobre la copia. Si dentro de un año hay una segunda edición en un formato mayor, volverás al original y no a una imagen ya recortada y convertida para otro papel. La tabla sirve además para algo que se olvida: saber de quién es cada foto y si autorizó el uso. Una imagen técnicamente perfecta sin permiso sigue siendo un problema.

Antes de entregar, usa la función de empaquetado que ofrecen muchos programas de maquetación: reúne en una carpeta el documento, las imágenes enlazadas y, cuando la licencia lo permite, las fuentes, junto con un informe. Esa carpeta es la fotografía del libro tal como se envió. Archívala con la fecha y el PDF exactos.

### Fuentes incrustadas

Una fuente es un archivo de software que describe las letras. Si tu PDF solo dice «usa la letra tal» y la máquina que lo abre no la tiene, la sustituye por otra con anchos distintos: las líneas se descolocan. **Incrustar** la fuente significa incluir en el PDF los datos necesarios para dibujar cada letra. Lo habitual es incrustar un **subconjunto**, solo los caracteres usados.

¿Qué puede impedirlo? Algunas fuentes traen en su licencia o en sus propios datos una restricción a la incrustación. Las licencias varían mucho: unas permiten imprimir pero no usar la letra en libros electrónicos, otras limitan el número de equipos. Lee la licencia antes de adoptar una familia, no la víspera de entregar. El cumplimiento depende de la licencia y la ley aplicable; no es asesoría legal.

Para comprobarlo, abre las propiedades del documento en un lector de PDF y mira la pestaña de fuentes. Cada una debe aparecer como incrustada o subconjunto incrustado. Presta atención a las que no recuerdas haber usado: suelen venir de un espacio en blanco, un pie de página o un gráfico importado.

Convertir todo el texto en curvas es un remedio que circula. Hace que no dependa de la fuente, pero impide corregir, puede engrosar ligeramente las letras y destruye la posibilidad de buscar texto. Úsalo, si acaso, en un logotipo o un título aislado, nunca en el interior.

### Qué es PDF/X

PDF es un formato muy flexible: admite vídeo, formularios, enlaces, fuentes sin incrustar, colores sin definir. Esa flexibilidad es un problema para imprimir. **PDF/X** es una familia de normas, publicada como ISO 15930, que restringe lo que un PDF puede contener cuando se destina a impresión. En términos generales exige que las fuentes estén incrustadas, que se declare la condición de impresión prevista mediante una intención de salida, que estén definidas las cajas que indican el corte y que no haya elementos que no se puedan imprimir de forma previsible.

Las variantes más nombradas son PDF/X-1a, que se limita a CMYK y colores directos y no admite transparencia viva; PDF/X-3, que permite además color gestionado; y PDF/X-4, que admite transparencias y color gestionado. La correcta es la que pida quien va a imprimir.

Lo que PDF/X **no** garantiza es igual de importante. No garantiza que las imágenes tengan resolución suficiente. No revisa la ortografía. No asegura que el negro del texto sea solo negro, ni que la página tenga el formato que acordaste, ni que el sangrado contenga imagen. Un archivo puede cumplir la norma y ser un mal libro.

![Cinco niveles anidados de comprobación de un archivo para imprenta, desde el estándar acordado hasta el detalle de cada imagen](../../../assets/diagramas/clases/25-10-3.svg)

Las capas van de lo general a lo particular. La conclusión es que la norma cubre una parte de la revisión y el resto depende de acuerdos y de mirar. Deja de valer en servicios automatizados que aceptan PDF corrientes y aplican sus propios controles: allí los requisitos son los del servicio, cambian y deben revisarse en cada envío.

### Cajas de página, en breve

Un PDF para imprenta distingue la **caja de corte**, el tamaño final de la página, y la **caja de sangrado**, algo mayor, que incluye la zona de imagen que se perderá al guillotinar. Si la foto debe llegar al borde, tiene que sobrepasar el corte; el valor habitual suele rondar los 3 milímetros, a confirmar. Estudiarás esto a fondo en la clase de preprensa. Aquí basta con comprobar que las páginas exportadas miden lo que deben y que el sangrado está incluido si se pidió.

### Exportar y revisar

El orden que funciona es este. Primero, pide las especificaciones. Segundo, revisa en el documento los enlaces y las fuentes. Tercero, exporta con el ajuste correspondiente y guarda ese ajuste con un nombre. Cuarto, abre el PDF resultante, no el documento original, y revísalo: tamaño de página, número de páginas, fuentes, resolución de imágenes, separaciones. Algunos programas profesionales incluyen una comprobación previa, llamada *preflight*, que compara el archivo con un conjunto de reglas. Es muy útil y solo detecta lo que sus reglas contemplan.

Quinto, mira cada página. Parece obvio y es lo que más se omite. Nombra el archivo con versión y fecha, y no sobrescribas uno ya enviado.

## Ejemplo guiado

El caso es ficticio. Nayeli recibe de una vecina este mensaje:

> «Te mandé la foto del taller de mi abuelo por el chat del grupo. Se ve preciosa en el teléfono, ponla grande, a doble página si quieres».

**Paso 1. Medir lo que llegó.** El archivo mide 960 por 640 píxeles. La doble página del libro tiene 340 milímetros de ancho, más el sangrado, unos 346. Son unas 13,6 pulgadas. 960 entre 13,6 da cerca de 70 ppp.

**Paso 2. Buscar el origen.** Nayeli no retoca nada todavía. Pregunta: «¿Tienes la foto en papel o el archivo de cuando la escanearon?». La vecina conserva la copia, de 13 centímetros de ancho.

**Paso 3. Calcular el escaneo.** Para ocupar 346 milímetros desde 130, la ampliación es de unas 2,7 veces. A 300 ppp de salida, hay que escanear a unos 800 ppp. Nayeli escanea a esa cifra y guarda en TIFF, sin filtros automáticos.

**Paso 4. Mirar de verdad.** El archivo tiene ahora unos 4.100 píxeles de ancho. Pero la copia en papel es pequeña y algo movida: hay más píxeles que detalle. Al ver al cien por cien, el rostro está difuso. Nayeli decide no usar la doble página. La coloca a 150 milímetros de ancho, donde se ve digna.

**Paso 5. Registrar.** Su lista de verificación dice:

| Imagen | Píxeles | Ancho final | ppp efectivos | Estado |
| --- | --- | --- | --- | --- |
| Taller, del chat | 960 | 346 mm | 70 | Rechazada |
| Taller, escaneada | 4.100 | 150 mm | Más de 300 | Aceptada, desenfoque propio del original |
| Plano del barrio | Vectorial | 120 mm | No aplica | Revisar grosor de filetes |
| Fiesta patronal, teléfono | 4.000 | 170 mm | Unos 600 | Aceptada; se remuestrea al exportar |
| Recorte de diario | 1.100 | 90 mm | Unos 310 | Muaré visible; buscar original |

**Paso 6. El archivo.** Nayeli exporta. Al abrir el PDF, la pestaña de fuentes muestra una letra que no reconoce, sin incrustar: viene de un espacio en el plano importado. Corrige el plano, vuelve a exportar y la lista de fuentes queda limpia. Mira página por página y descubre que una foto salió en baja: el enlace se había roto al ordenar carpetas. Lo restaura.

Y la nota a la vecina, antes y después. Antes, en su borrador: «Tu foto está mala». Después: «La que llegó por el chat es muy pequeña porque la aplicación la reduce. Escaneé tu copia y queda bien a media página. A doble página se vería borrosa. ¿Te parece?».

### Segundo caso: la letra del título

También inventado. El diseñador usó para los títulos una letra descargada de un sitio gratuito. Al exportar, el programa avisa que la fuente no permite incrustación. Nayeli no busca un truco para saltarse el aviso. Revisa la licencia, ve que solo autoriza uso personal y propone otra familia con una licencia que permite incrustar en libros impresos y electrónicos, cuyo texto guarda junto al proyecto. Cambia los estilos, revisa que los títulos no salten de línea y exporta de nuevo. El cambio le cuesta media tarde; descubrirlo con el libro impreso y distribuido habría costado mucho más.

### Tercer caso: la captura de pantalla en un manual

También ficticio. Nayeli añade un apéndice que explica cómo consultar el archivo digital del barrio y quiere mostrar la pantalla del buscador. La captura tiene 1.366 píxeles de ancho y la caja de texto del libro mide 110 milímetros, unas 4,33 pulgadas. La resolución efectiva es de unos 315 ppp: hay píxeles suficientes. Sin embargo, al imprimir una prueba los rótulos del buscador apenas se leen.

El problema no es la resolución, sino el tamaño de la letra capturada. Toda la pantalla se redujo para caber en la caja, y con ella los textos, que quedaron del equivalente a cuerpo cinco. Nayeli recorta la captura a la zona que explica, el cuadro de búsqueda y los tres primeros resultados, unos 700 píxeles de ancho, y la coloca a 90 milímetros. La resolución efectiva baja a unos 198 ppp, menor que la orientación para fotografías, pero las letras se leen al doble de tamaño. Guarda en PNG, porque los colores planos y los bordes del texto sufrirían con la compresión con pérdida, y no la remuestrea.

La enseñanza corrige una lectura demasiado mecánica de la clase: el número de ppp es un medio. El fin es que quien lee vea lo que necesita ver. En una captura, a veces conviene sacrificar píxeles por tamaño; en una fotografía de un grupo, donde importa reconocer caras, la decisión puede ser la contraria. En ambos casos decides imprimiendo una muestra al cien por cien y mirándola a la distancia de lectura.

## Práctica

**Materiales.** Cinco imágenes propias de distinto origen, una de ellas enviada por mensajería; un programa de maquetación o un procesador que exporte a PDF; un lector de PDF que muestre las propiedades y las fuentes; una hoja de cálculo.

**Tiempo estimado.** Unas dos horas y cuarto.

**Paso 1 (20 minutos).** Anota de cada imagen sus píxeles, formato y peso.

**Paso 2 (25 minutos).** Asigna un tamaño final en una página ficticia y calcula la resolución efectiva. Añade una columna con los píxeles que harían falta para 300.

**Paso 3 (20 minutos).** Guarda una copia de una foto como JPEG cinco veces seguidas, con calidad baja, y compárala ampliada con el original. Describe el daño.

**Paso 4 (30 minutos).** Monta cuatro páginas con texto, una foto a sangre, un gráfico vectorial y un título.

**Paso 5 (20 minutos).** Exporta. Si tu programa ofrece PDF/X, úsalo; si no, anótalo como limitación y revisa igual fuentes y resolución.

**Paso 6 (20 minutos).** Completa la lista de verificación abriendo el PDF exportado.

**Entregables.** `tabla-imagenes`, `lista-verificacion-pdf` y el PDF de cuatro páginas.

## Ejercicios

**Ejercicio 1. La división.** Una imagen de 2.400 por 1.600 píxeles irá a 200 milímetros de ancho. Calcula su resolución efectiva. *Criterio de aceptación:* muestras la conversión a pulgadas. *Solución comentada:* 200 entre 25,4 son 7,87; 2.400 entre 7,87 da unos 305 ppp.

**Ejercicio 2. El encargo de fotos.** Redacta el mensaje para pedir imágenes a diez colaboradores. *Criterio:* indica píxeles mínimos según tamaño, formato, cómo enviar, pie de foto y permiso de uso. *Pista:* escribe para quien no sabe qué es un píxel.

**Ejercicio 3. Elegir formato.** Decide formato para una fotografía que se retocará varias veces, una captura de pantalla y un logotipo. *Criterio:* justificas cada uno por compresión o vectores. *Solución:* TIFF para el retoque, PNG para la captura, vectorial para el logotipo.

**Ejercicio 4. Lectura de propiedades.** Abre un PDF que hayas recibido y anota sus fuentes. *Criterio:* distingues incrustadas, subconjuntos y no incrustadas y explicas el riesgo de las últimas.

**Ejercicio 5. Cumple y falla.** Describe tres defectos que un PDF/X válido podría tener. *Criterio:* ninguno de ellos lo impide la norma. *Pista:* piensa en resolución, texto y formato.

**Ejercicio 6. La imagen insustituible.** Una foto histórica da 140 ppp al tamaño previsto. Propón tres opciones con sus consecuencias. *Criterio:* incluyes reducir, mantener con advertencia y buscar otro original, y eliges una con motivo.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Foto pixelada | Pocos píxeles para el tamaño final | Calcular antes, reducir o conseguir el original |
| «Subí a 300» y sigue igual | Remuestreo que inventa puntos | Volver al origen o volver a escanear |
| Bloques y halos | JPEG guardado repetidamente | Trabajar desde el original y en formato sin pérdida |
| Ondas en un recorte | Muaré por trama sobre trama | Destramar con cuidado o hallar la fotografía |
| Letra sustituida | Fuente sin incrustar | Incrustar o cambiar de familia según licencia |
| Imagen borrosa solo en el PDF | Enlace roto o remuestreo agresivo | Revisar enlaces y ajustes de exportación |
| Franja blanca en el borde | Foto sin sangrado | Extender la imagen más allá del corte |

El error más grave es revisar el documento de trabajo y no el archivo exportado. Lo que la imprenta recibe es el PDF, y entre ambos pueden cambiar muchas cosas. El segundo es confiar en que la comprobación automática equivale a una revisión: un informe sin errores dice que se cumplen sus reglas, no que el libro esté bien.

## Autoevaluación

**1. ¿Tiene una imagen digital un tamaño en centímetros?**

<details><summary>Respuesta</summary>

No por sí misma. Tiene píxeles. El tamaño físico aparece al decidir cómo se reparten; la cifra de ppp guardada es solo una sugerencia.

</details>

**2. ¿Cómo sabes si 1.500 píxeles alcanzan para 127 milímetros?**

<details><summary>Respuesta</summary>

127 entre 25,4 son 5 pulgadas; 1.500 entre 5 da 300 ppp. Alcanza según la orientación habitual, si la foto está enfocada.

</details>

**3. ¿Por qué no basta subir la resolución en el programa?**

<details><summary>Respuesta</summary>

Porque los píxeles nuevos se calculan a partir de los existentes. Aumenta el archivo, no el detalle real.

</details>

**4. ¿Qué diferencia hay entre compresión con y sin pérdida?**

<details><summary>Respuesta</summary>

La primera descarta información que no vuelve y se acumula al reguardar; la segunda permite reconstruir los datos exactamente.

</details>

**5. ¿Qué es incrustar un subconjunto de una fuente?**

<details><summary>Respuesta</summary>

Incluir en el PDF solo los datos de los caracteres usados, suficientes para dibujarlos sin tener la fuente instalada.

</details>

**6. ¿Un PDF/X asegura buena calidad de imagen?**

<details><summary>Respuesta</summary>

No. Restringe el contenido para un intercambio fiable, pero no juzga si las fotografías tienen detalle suficiente.

</details>

**7. ¿Cuándo conviene un vectorial?**

<details><summary>Respuesta</summary>

Para logotipos, planos, diagramas y gráficos formados por líneas y rellenos, que deben mantenerse nítidos a cualquier tamaño.

</details>

**8. ¿Qué compruebas en el archivo exportado?**

<details><summary>Respuesta</summary>

Tamaño y número de páginas, sangrado, fuentes incrustadas, resolución de imágenes, color y separaciones, y una mirada a cada página.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Píxel | Pixel | Unidad mínima de una imagen de mapa de bits |
| Resolución efectiva | Effective resolution | Píxeles por pulgada al tamaño final |
| Remuestreo | Resampling | Cambio del número de píxeles de una imagen |
| Compresión con pérdida | Lossy compression | Reducción de peso descartando información |
| Muaré | Moiré | Patrón de interferencia entre tramas |
| Vectorial | Vector graphic | Gráfico descrito mediante trazos y rellenos |
| Incrustación | Font embedding | Inclusión de los datos de la fuente en el archivo |
| Intención de salida | Output intent | Declaración de la condición de impresión prevista |
| Caja de corte | Trim box | Límite del formato final de la página |
| Sangrado | Bleed | Zona que excede el corte |
| Enlace | Link | Referencia a un archivo de imagen externo |
| Comprobación previa | Preflight | Revisión automática contra reglas |

## Evidencia y criterio de aceptación

El artefacto es una **lista de verificación de un PDF/X con resolución de imágenes y fuentes incrustadas**, acompañada del archivo revisado.

Lista de verificación:

- Cada imagen tiene píxeles, tamaño final y resolución efectiva.
- Las imágenes por debajo del criterio tienen una decisión escrita.
- Las fuentes figuran con su estado de incrustación.
- Se indica la variante pedida, o que aún no se ha confirmado.
- Se comprobaron tamaño de página y sangrado.
- La revisión se hizo sobre el PDF exportado.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Lista genérica sin datos medidos |
| Suficiente | Datos de cada imagen y fuente, con hallazgos y correcciones |
| Sólido | Además, distingue lo que cubre la norma de lo que no y conserva versiones y licencias |

## Límites

Esta clase no enseña retoque fotográfico, restauración ni ilustración. No cubre en detalle las normas PDF/X ni sustituye a las herramientas profesionales de comprobación. Los umbrales de resolución son orientaciones que dependen del proceso.

Los requisitos de archivo de imprentas y plataformas cambian; no se consultaron para esta versión, así que revisa los del proveedor elegido y anota la fecha de consulta.

Las herramientas de ampliación con inteligencia artificial generan detalle plausible que no estaba en el original. En una fotografía documental eso puede alterar rostros, rótulos o paisajes. Si la usas, decláralo, compara con el original y no la presentes como testimonio fiel. Sobre derechos, poseer una copia en papel no equivale a tener permiso para publicarla; las fotografías pueden tener autor y las personas retratadas pueden tener derechos, según la ley aplicable; no es asesoría legal. Sobre accesibilidad, un pie de foto informativo ayuda a todos, y los libros electrónicos necesitarán además descripciones alternativas.

### Preguntas frecuentes

**¿Sirve la foto de un teléfono?** A menudo sí, por cantidad de píxeles. Comprueba enfoque, ruido y que no se haya reducido al enviarla.

**¿Qué ajuste de exportación elijo si no me dan ninguno?** Pregunta antes. Si no hay respuesta, documenta el que usaste y pide un ejemplar de prueba.

**¿Puedo usar imágenes sacadas de internet si tienen mucha resolución?** La cantidad de píxeles no dice nada sobre el permiso. Necesitas saber quién es el autor, con qué licencia se ofrece y si esa licencia cubre un libro impreso, su venta y su versión electrónica. Si no lo puedes establecer, no la uses. Algunos archivos y bibliotecas publican colecciones con condiciones explícitas; léelas y guarda copia con la fecha.

**¿Qué hago con un PDF que me entrega un colaborador con sus gráficos?** Revísalo como cualquier otro archivo: que sea realmente vectorial y no una foto metida en un PDF, que sus fuentes estén incrustadas y que sus colores coincidan con el plan del libro. Al ampliar mucho en el lector, un dibujo vectorial se mantiene nítido y una imagen incrustada muestra sus puntos.

**¿Cuánto debe pesar el archivo final?** No hay un tamaño correcto. Un libro de texto puede ocupar poco y uno de fotografías mucho. Lo que importa es que cumpla los límites del proveedor, si los hay, sin haberlos alcanzado a fuerza de destruir las imágenes. Si tienes que reducir peso, empieza por los excesos de resolución antes que por la compresión.

**¿Puedo entregar en RGB?** Algunas variantes y algunos servicios lo admiten y convierten. Acuérdalo, porque cambia quién controla el resultado.

## Fuentes

- ISO 15930, tecnología gráfica: intercambio de datos de preimpresión mediante PDF (PDF/X). Qué respalda: existencia y propósito de las variantes PDF/X (oficial; ficha confirmada: https://committee.iso.org/standard/55843.html , https://committee.iso.org/committee/52214/x/catalogue/p/1/u/0/w/0/d/0; consultada el 2026-12-25; contenido no consultado; las fichas respaldan la atribución general).
- ISO 32000, formato de documento portátil (PDF). Qué respalda: estructura del formato, fuentes incrustadas y cajas de página (oficial; ficha confirmada: https://committee.iso.org/standard/75839.html; consultada el 2026-12-25; contenido no consultado; las fichas respaldan la atribución general).
- W3C, especificaciones PNG y SVG. Qué respalda: características de esos formatos (oficial; verificada: https://www.w3.org/TR/png-3/ , https://www.w3.org/TR/SVG11/; consultada el 2026-12-25).
- Recomendación ITU-T T.81, base del formato JPEG. Qué respalda: compresión con pérdida de imágenes fotográficas (oficial; ficha confirmada: https://www.itu.int/rec/T-REC-T.81; consultada el 2026-12-25; contenido no consultado).
- Ghent Workgroup, especificaciones de intercambio de PDF para la industria gráfica. Qué respalda: criterios de comprobación previa (ficha confirmada: https://gwg.org/; consultada el 2026-12-25; contenido no consultado).
- Claudia McCue, *Real World Print Production*, Peachpit Press. Qué respalda: preparación de archivos, enlaces y transparencias (ficha confirmada: https://lccn.loc.gov/2006299391; consultada el 2026-12-25; contenido no consultado).

## Conexiones y siguiente paso

Esta clase prolonga Color: RGB, CMYK y Pantone, porque cada imagen llega con un color que habrá que convertir, y prepara Preprensa: sangrado, trazado y troquel, donde las cajas de página se vuelven medidas precisas. Cuando más adelante trabajes el libro digital, verás que las imágenes de pantalla se rigen por otras prioridades, como el peso del archivo y la adaptación a distintos tamaños.

El archivo está listo para viajar. Falta decidir sobre qué se imprimirá, y eso cambia el color, el grosor, el peso y el precio. En Papel: tipos, gramaje y volumen pasarás de los píxeles a las fibras.

---

<div align="center">

**[← Clase 25.09](../../25/09/README.md) · [📘 Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 25.11 →](../../25/11/README.md)**

[⏮ Bloque 24](../../../partes/24-software-y-produccion-editorial.md) · [Bloque 26 ⏭](../../../partes/26-digital-publishing-epub-y-accesibilidad.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
