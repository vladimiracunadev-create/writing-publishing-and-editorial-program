<div align="center">

# 📗 Clase 26.06 — Imágenes, fuentes y multimedia en EPUB

**Bloque 26 · Digital publishing, EPUB y accesibilidad · clase 6 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 26.05](../../26/05/README.md) · [📘 Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.07 →](../../26/07/README.md)**

[⏮ Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [Bloque 27 ⏭](../../../partes/27-metadatos-identificadores-y-descubribilidad.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md) · [Especialista en accesibilidad editorial](../../../roles/especialista-accesibilidad.md) · [Especialista en metadatos e ONIX](../../../roles/especialista-metadatos-onix.md) · [Archivista y especialista en preservación digital](../../../roles/archivista-preservacion-digital.md)

## Antes de empezar

Sabes abrir un EPUB y declarar recursos en el manifiesto, como viste en EPUB: estructura y paquete, y escribir un estilo que no desborde imágenes, según CSS para ebooks y compatibilidad en lectores. De la parte 24 traes la experiencia de preparar imágenes en Photoshop, GIMP y tratamiento de imagen y de dibujar vectores en Illustrator, Inkscape y vectores. Aquí juntas todo eso para decidir qué entra en el libro, con qué peso, con qué permiso y con qué alternativa.

El caso es inventado. Marina Ortiz prepara *Cuaderno de aves de la laguna*, una guía ilustrada de la autora ficticia Elena Soto. El EPUB de prueba pesa demasiado, tarda en abrir en un aparato modesto y las fotografías son enormes, algunas tomadas directamente del teléfono. El libro además usa una tipografía que alguien «encontró» en una computadora y una grabación del canto de un ave que nadie sabe de quién es.

Vas a producir un EPUB con imágenes optimizadas, una fuente incrustada con su licencia y una ficha de pesos `ficha-recursos.md` donde consten origen, derechos, tamaño antes y después y alternativa de cada recurso.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Elegir un formato de imagen según su contenido y justificarlo.
2. Reducir dimensiones y peso sin perder lo que la imagen debe comunicar.
3. Declarar correctamente imágenes, fuentes y audio o vídeo en el paquete.
4. Comprobar si una fuente puede incrustarse y documentar la licencia.
5. Acompañar cada recurso multimedia con una alternativa textual o temporal.
6. Registrar en una ficha el origen, los derechos y el peso de cada recurso.

## Por qué importa

Un libro que pesa mucho se descarga mal, ocupa memoria y puede atascar un aparato de lectura sencillo. Además, algunas tiendas cobran o limitan según el tamaño del archivo, de acuerdo con sus condiciones vigentes. Optimizar no es un capricho: es respetar a quien lee con una conexión lenta o un aparato antiguo.

Los recursos también traen riesgos que el texto no tiene. Una fotografía, una tipografía o una grabación suelen tener titular, y usarlos sin permiso es un problema que no se arregla con una buena maquetación. Una editorial responsable sabe de dónde viene cada pieza.

Y hay un problema de acceso: cuanto más dice un libro con imágenes y sonidos, más personas quedan fuera si no hay alternativas. Un canto de ave que se ofrece solo como audio no existe para quien no oye, y un mapa sin descripción no existe para quien no ve.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Formato de imagen | Cada uno comprime de manera distinta | El mismo dibujo puede pesar diez veces más |
| Dimensiones | Píxeles que no se verán pesan igual | Descargas lentas sin ganancia |
| Fuentes incrustadas | Archivo de tipografía dentro del libro | Exige licencia y puede ser sustituida |
| Audio y vídeo | Recursos con tiempo que el lector controla | Necesitan subtítulos o transcripción |
| Derechos | Cada recurso tiene titular y condiciones | Publicar sin permiso tiene consecuencias |

## La idea, paso a paso

### Todo recurso es un archivo declarado

En un EPUB, una imagen no está «dentro» del capítulo: es un archivo aparte, guardado en una carpeta y mencionado desde el documento. Cada archivo se declara en el manifiesto con su tipo de medio. El capítulo lo llama con una etiqueta:

```xml
<figure>
  <img src="../imagenes/garza-gris.jpg"
       alt="Garza de perfil, plumaje gris y cuello en forma de S."/>
  <figcaption>Figura 4. La garza gris de la laguna.</figcaption>
</figure>
```

Tres cosas trabajan juntas. El archivo da la imagen. El texto alternativo, en `alt`, la describe para quien no la ve. El pie, en `figcaption`, aporta lo que todos deben leer. No son intercambiables: repetir el pie en el texto alternativo hace que se escuche dos veces.

La especificación fija un conjunto de **tipos de medios básicos** que los programas deben manejar. Entre las imágenes están GIF, JPEG, PNG, SVG y WebP en la versión 3.3; la versión 3.4, que a la fecha de esta clase es Recomendación Candidata, añade AVIF y JPEG XL. Que un formato figure como básico no garantiza que todos los programas en uso lo abran, sobre todo los más antiguos. Si tu público usa aparatos viejos, los formatos clásicos son la elección prudente.

### Elegir el formato

La elección depende de lo que hay en la imagen.

**JPEG** comprime descartando detalle que el ojo suele notar poco. Funciona bien con fotografías, con sus transiciones suaves. Con texto, líneas finas o colores planos produce manchas alrededor de los bordes. Además, cada vez que guardas un JPEG vuelves a descartar información, así que trabaja desde el original.

**PNG** comprime sin perder nada. Es ideal para capturas de pantalla, dibujos de línea, áreas de color plano y cuando se necesita transparencia. Con una fotografía suele pesar mucho más que un JPEG de calidad equivalente a la vista.

**SVG** no guarda píxeles sino formas descritas. Escala sin perder nitidez y en esquemas sencillos pesa muy poco. Puede contener texto que la voz alcanza, aunque el soporte varía. Un SVG generado por un programa de dibujo puede arrastrar capas ocultas y miles de puntos, y conviene limpiarlo. Se escribe en texto y se declara en el manifiesto como los demás recursos.

**GIF** conserva pocos colores y admite animación. Para animaciones con sentido hay que pensar en el control de quien lee, como verás más abajo.

![Cuatro cuadrantes con formatos según el tipo de imagen: fotografía, dibujo lineal, captura con texto y esquema escalable](../../../assets/diagramas/clases/26-06-1.svg)

La matriz cruza el tipo de contenido con el formato. La conclusión es que no existe el mejor formato en abstracto: la foto y el esquema piden cosas distintas. Deja de valer en los casos mixtos, como una foto con etiquetas, donde conviene dejar la foto en su formato y añadir las etiquetas como texto o como leyenda numerada en lugar de pintarlas encima.

### Dimensiones, resolución y peso

Conviene separar tres cosas que se confunden. Las **dimensiones** son cuántos píxeles tiene la imagen de ancho y de alto. La **resolución** expresada en puntos por pulgada relaciona esos píxeles con un tamaño impreso, y en pantalla lo que cuenta son los píxeles. El **peso** es cuánto ocupa el archivo, y depende de dimensiones, formato y compresión.

La imprenta de la que viene la imagen pide muchos píxeles para que no se vea borrosa en papel. La pantalla suele necesitar bastantes menos, porque la imagen se mostrará en un ancho limitado. Si pasas al libro digital el archivo de imprenta tal cual, llevas píxeles que nadie verá.

¿Cuántos píxeles hacen falta? Depende de la pantalla y de si la persona ampliará. Una imagen decorativa puede ser pequeña. Un mapa que se ampliará para leer nombres necesita más. La guía de cada plataforma puede recomendar medidas y limitar el peso, y esas cifras cambian: verifica la vigencia antes de fijarlas.

El método que funciona es: decide dónde se verá, fija las dimensiones, exporta con distintos niveles de calidad, compara a tamaño real y elige el más ligero que no muestra defectos. Anota el peso antes y después. Ese registro es la parte que más se olvida y la que más ayuda cuando alguien pregunta por qué el libro pesa lo que pesa.

También hay metadatos dentro de las fotos. Un archivo de teléfono puede llevar la fecha, el modelo del aparato e incluso la ubicación donde se tomó. Publicarlo así puede exponer a personas o lugares, por ejemplo nidos de especies sensibles. Limpia esos datos antes de incluir la imagen.

### Color y contraste

Las imágenes hechas para imprenta suelen usar el modelo de color de tinta, mientras las pantallas usan el de luz. Convierte a un espacio de color de pantalla antes de incluirlas y revisa que los tonos no se hayan apagado. Muchos aparatos muestran en escala de grises: si un mapa distingue zonas solo por color, en esos aparatos se confunden. Añade tramas, etiquetas o símbolos.

En una imagen con texto, el contraste de las letras contra el fondo importa igual que en el texto normal. Pero la mejor solución sigue siendo que ese texto exista como texto.

### Imágenes en el estilo

La hoja de estilo debe impedir que una imagen desborde la pantalla:

```css
img { max-width: 100%; height: auto; }
```

En un aparato de texto que fluye, una imagen alta puede quedar en otra pantalla que su pie. Puedes pedir que la figura no se parta:

```css
figure { break-inside: avoid; page-break-inside: avoid; }
```

Es una petición, no una orden. Prueba con la letra grande, cuando el texto empuja la figura de un sitio a otro.

### Fuentes incrustadas y licencias

Una **fuente incrustada** es un archivo de tipografía que viaja dentro del EPUB y se declara en la hoja de estilo con `@font-face`:

```css
@font-face {
  font-family: "Titular";
  src: url("../fuentes/titular.woff2");
}
h1 { font-family: "Titular", serif; }
```

La fuente se declara también en el manifiesto, con su tipo de medio. Entre los tipos básicos están TrueType, OpenType, WOFF y WOFF2.

Antes de cualquier cuestión técnica está la **licencia**. Una tipografía es obra con titular, y la licencia de escritorio que permite usarla para componer un libro impreso no siempre permite incrustarla en un archivo que se distribuye. Algunas licencias, como la SIL Open Font License, permiten el uso y la redistribución con condiciones que hay que leer; otras son comerciales y distinguen entre usos. Guarda el texto de la licencia junto al proyecto y anota qué cubre. Si no puedes averiguar de quién es la fuente, no la incluyas. Lo que corresponda jurídicamente depende de la ley aplicable y del contrato; esto no es asesoría legal.

El formato EPUB prevé una **ofuscación** de fuentes, que dificulta extraerlas. No es una protección fuerte y no sustituye a la licencia. Úsala solo si la licencia lo pide.

Pregunta además si la incrustación aporta. El lector puede sustituir la fuente, algunos programas la ignoran y cada archivo suma peso. Para el cuerpo del texto suele bastar la tipografía del programa. Tiene sentido incrustar cuando la fuente expresa algo, por ejemplo un título de colección, o cuando contiene caracteres que otras no tienen.

Puedes reducir el archivo de una fuente dejando solo los caracteres que usas, lo que se llama crear un subconjunto, si la licencia permite modificarla. Cuidado: al añadir texto nuevo, por ejemplo una errata corregida con una letra distinta, puede faltar el carácter y aparecer un cuadro vacío.

### Audio y vídeo

El audio y el vídeo se incrustan con las etiquetas `audio` y `video`. Entre los tipos básicos de audio están MP3, AAC en contenedor MP4 y Opus. El vídeo no tiene un tipo básico obligatorio en la especificación, así que no hay garantía de que un programa dado lo reproduzca.

```xml
<audio controls="controls" src="../audio/canto-garza.mp3">
  <p>Tu aplicación no reproduce audio. Descripción: graznido
  grave y repetido en series cortas.</p>
</audio>
```

El atributo `controls` da a la persona el botón de reproducir y detener. No pongas sonido que arranque solo: sorprende, puede tapar la voz de un lector de pantalla y en un lugar público avergüenza. El texto entre las etiquetas es la salida si el programa no lo reproduce.

El peso del audio y del vídeo crece con la duración y la calidad. Un solo minuto de vídeo puede pesar más que todo el texto del libro. Antes de incluirlo, pregunta si aporta comprensión o es un adorno.

Algunas plataformas no admiten multimedia o lo limitan. Si tu libro depende de ella, comprueba cada destino antes de producir.

### Alternativas para lo que tiene tiempo

Para un audio, la alternativa habitual es una **transcripción** o una descripción textual equivalente. Para un vídeo con habla, subtítulos que transcriban lo dicho y los sonidos relevantes; para lo que se ve y no se dice, una audiodescripción o un texto que lo cuente. Las pautas WCAG recogen estos casos en sus criterios sobre contenido multimedia, con distintos niveles de conformidad.

Los contenidos que parpadean con rapidez pueden provocar crisis en algunas personas; evítalos. Los movimientos que se repiten sin parar distraen y deben poder detenerse.

El canto del ave de la guía pide una descripción que diga lo que aporta: cómo suena, cuándo se oye. Una descripción como «sonido de garza» no sirve a nadie.

### La portada y las imágenes repetidas

La portada es la imagen que más se ve: en la biblioteca, en la tienda, en pequeño. Su archivo se declara con la propiedad `cover-image` y debe leerse bien reducida. Algunas plataformas piden además su propio archivo de portada, con medidas que fijan ellas.

Los adornos que se repiten, como un separador o una viñeta, se guardan una sola vez y se reutilizan. Si son puramente decorativos, su texto alternativo debe estar vacío, `alt=""`, para que la voz los pase por alto. Un texto alternativo ausente no es lo mismo que uno vacío: el primero puede hacer que la herramienta lea el nombre del archivo.

### Figuras complejas: gráficos, mapas y esquemas

Una fotografía se describe con una frase o dos. Un gráfico con datos necesita más: la conclusión y los valores. La solución habitual es un texto alternativo breve que diga qué es y qué muestra, y a continuación, en el cuerpo del libro, la información completa como tabla o como párrafo. La tabla además sirve a quien ve con dificultad y prefiere leer números a comparar barras.

Un mapa pide decidir qué se quiere que la persona averigüe. Si el mapa muestra dónde viven tres especies, el texto puede decir en qué zonas está cada una. Si sirve para orientarse en un sendero, hacen falta referencias de paso en orden. La descripción no copia el dibujo: traduce su función. La clase sobre texto alternativo desarrolla el método.

Un esquema con muchas flechas se entiende mejor si el texto lo recorre como secuencia. Marina ensaya con el esquema de vuelo de la guía: «El ave sube en círculos, planea hacia el este y desciende sobre el agua». Si la voz puede contarlo, el esquema cumple su función sin la vista.

### Animaciones y movimiento

Un GIF animado o un vídeo corto en bucle atraen la mirada y pueden impedir leer el texto de al lado. La persona debe poder detenerlos, y el libro debe seguir teniendo sentido sin el movimiento. Si la animación explica un proceso, una serie de imágenes fijas numeradas suele decir lo mismo con menos riesgos y se comporta de igual modo en todos los aparatos, incluidos los que no animan.

Los aparatos de tinta electrónica son un caso claro: su pantalla se refresca despacio y el movimiento se ve entrecortado o no se ve. Si tu público los usa, no cuentes con la animación para transmitir nada esencial.

### Tipos de medio y extensiones

El tipo de medio declarado debe corresponder al contenido real del archivo. Cambiar la extensión de un archivo no cambia su formato: un PNG renombrado a `.jpg` seguirá siendo PNG, el manifiesto dirá otra cosa y algunos programas fallarán. Lo mismo ocurre con audios exportados con una extensión que no corresponde a su contenido.

```xml
<item id="garza" href="imagenes/garza-gris.jpg" media-type="image/jpeg"/>
<item id="mapa" href="imagenes/mapa-laguna.svg" media-type="image/svg+xml"/>
<item id="titular" href="fuentes/titular.woff2" media-type="font/woff2"/>
<item id="canto" href="audio/canto-garza.mp3" media-type="audio/mpeg"/>
```

Cuando un documento contiene SVG insertado en el propio XHTML, el manifiesto debe marcar ese documento con la propiedad correspondiente. Las herramientas lo suelen hacer solas; si escribes a mano, la validación te lo recordará.

### Recursos remotos

Un EPUB puede enlazar ciertos recursos fuera del paquete, pero eso significa que dependen de la red y de que el servidor siga existiendo. Además, pedir un recurso remoto puede permitir a un tercero saber que alguien está leyendo. Para un libro, que debe funcionar dentro de diez años y sin conexión, lo prudente es incluir lo necesario en el paquete. Si decides usar algo remoto, comprueba qué admite la especificación para ese tipo de recurso, decláralo como tal y ofrece una alternativa local.

### Lo que la tienda hace con tus archivos

Las plataformas suelen transformar los recursos al publicar: recomprimen imágenes, sustituyen fuentes o retiran multimedia. El libro que probaste no es necesariamente el que recibe la persona. Por eso conviene revisar la vista previa oficial de cada destino y, cuando sea posible, comprar o descargar un ejemplar de prueba después de publicar. La clase Ebooks en Kindle y conversión muestra cómo se hace en un caso concreto.

### Qué pasa si el recurso no carga

Prevé el fallo. Un formato no admitido, una ruta rota o una fuente rechazada no deben borrar información. Las figuras con texto alternativo conservan el sentido; el audio con descripción dentro de la etiqueta muestra algo; la fuente con una familia genérica de respaldo se sustituye. Comprueba cada caso renombrando temporalmente un archivo y mirando qué queda.

### Presupuesto de peso

Antes de optimizar archivo por archivo, ayuda fijar un **presupuesto**: cuánto puede pesar el libro y cómo se reparte. No hay una cifra correcta para todos; depende del público, de la plataforma y del tipo de obra. Una guía ilustrada admite más que una novela. Lo importante es decidirlo antes y revisar si se cumple.

El presupuesto cambia las conversaciones. En lugar de discutir si una foto es «demasiado grande», se pregunta si cabe en lo asignado a fotos y qué habría que sacrificar. Si la autora quiere añadir veinte fotos más, se ve de inmediato su coste. También ayuda a detectar el exceso de recursos decorativos, que suman sin aportar.

Marina reparte en su ficha una parte para fotografías, otra para la fuente, otra para el audio y deja un margen. Cuando al final sobra, no se llena por llenar.

### Quién decide qué se recorta

Reducir calidad es una decisión editorial y no solo técnica. Una fotografía que muestra el patrón del plumaje, que es justo lo que la guía quiere enseñar, no admite la misma compresión que una foto ambiental. Quien escribe el libro y quien lo edita deben decir qué detalle importa, y quien produce debe mostrar el resultado a tamaño real antes de aprobarlo.

Para las imágenes importantes conviene guardar una copia de mayor calidad y ofrecerla como recurso aparte, si la plataforma lo permite y el peso lo justifica. No des por hecho que la persona podrá ampliar: depende de su programa.

### La ficha de recursos

La ficha reúne por cada recurso: nombre del archivo, qué es, de dónde viene, quién tiene los derechos y con qué permiso, peso antes y después, dimensiones, alternativa y estado de la prueba. Parece burocracia y es la memoria del libro. Cuando haya que hacer una segunda edición, una traducción o responder una reclamación, estará ahí.

![Secuencia de seis pasos desde el original hasta la prueba en lectores: derechos, copia, tamaño, formato, alternativa y ficha](../../../assets/diagramas/clases/26-06-2.svg)

El flujo ordena las decisiones desde el derecho de uso hasta la prueba. La conclusión es que un recurso sin permiso o sin alternativa no llega al libro, por bonito que sea. Deja de valer como secuencia rígida en el trabajo real, donde probar puede obligar a volver a exportar, y ese regreso es normal.

### Medir el conjunto

El peso total del libro es la suma de todo. Antes de optimizar, averigua qué pesa. Abre el paquete descomprimido y ordena por tamaño: con frecuencia unas pocas imágenes o una fuente sin subconjunto explican la mayor parte. Actúa sobre lo grande; recortar decimales a veinte iconos no cambia nada.

Después de reducir, revisa en el aparato más modesto que tengas. Observa cuánto tarda en abrir, en pasar de capítulo y en ampliar una imagen. El peso es un indicio; la experiencia es la prueba.

### Actualizar sin perder el hilo

Cuando cambie un recurso, por ejemplo una foto nueva o una grabación por fin autorizada, actualiza la ficha, el pie y la alternativa a la vez. Es habitual sustituir la imagen y dejar la descripción antigua, que entonces contradice lo que se ve. Borra además el archivo anterior y su declaración para que no viaje sin uso dentro del paquete.

### Una revisión final de lo que no es texto

Antes de entregar, recorre el libro mirando solo los recursos. Abre cada figura con la letra grande y comprueba que el pie sigue a su lado o, al menos, que la relación se entiende. Activa la voz y escucha qué dice en cada una. Reproduce cada audio con auriculares y sin ellos y detén cada vídeo a mitad de camino. Desactiva la red y abre el libro de nuevo para confirmar que nada falta. Marca en la ficha el resultado de cada comprobación y la fecha. Esta pasada lleva poco tiempo y atrapa fallos que ni la validación ni una lectura rápida descubren.

### Resolver dónde guardar y cómo nombrar

Ordena las carpetas por tipo, como `imagenes`, `fuentes` y `audio`, y usa nombres en minúsculas sin espacios que digan qué es cada cosa, por ejemplo `garza-gris.jpg` en lugar de `IMG_4821.JPG`. Un nombre descriptivo ayuda a quien revisa y evita confundir versiones. Conserva fuera del paquete una carpeta de originales, para no guardar en el libro lo que es material de trabajo.

## Ejemplo guiado

Marina y Lucía Ferrer, editora ficticia, revisan la guía de aves. Las cifras del caso son inventadas, solo para mostrar el registro.

**Inventario.** Cuarenta fotografías, un mapa, tres esquemas de vuelo, una fuente de título y un audio. Al ordenar por tamaño, las fotos de teléfono encabezan la lista.

**Fotos.** La foto `IMG_4821.JPG` mide varios miles de píxeles de ancho y pesa varios megabytes. Se decide el ancho en el que se verá en el libro, se redimensiona la copia, se exporta en JPEG con calidad media y se compara a tamaño real. Se renombra `garza-gris.jpg`. Antes: 4,1 MB (dato ficticio). Después: 180 KB (dato ficticio). Se borran los datos de ubicación.

**Mapa.** Venía como imagen con nombres pintados. Marina lo rehace en SVG con las zonas marcadas por trama además de color y deja los nombres como texto. Añade debajo una lista de las zonas, que se escucha sin ver el mapa.

**Fuente.** La tipografía «encontrada» no tiene licencia conocida. Lucía no la admite. Eligen una con licencia abierta que permite incrustar, guardan el texto de la licencia en el proyecto y la usan solo en los títulos.

**Audio.** Nadie sabe de quién es la grabación. Se retira hasta localizar al titular. Mientras tanto, el texto describe el canto con palabras. Cuando consigan una grabación con permiso escrito, la añadirán con controles y la misma descripción.

**Antes y después.** Antes: libro pesado, con recursos sin origen. Después: peso reducido de forma clara, todas las piezas con titular y condiciones anotadas, y una prueba en un aparato de tinta electrónica en el que las fotos se ven en grises y el mapa se distingue por las tramas.

### Segundo caso: la portada que se ve borrosa en la tienda

Lucía recibe un aviso: la portada de la guía se ve nítida al abrir el libro y borrosa en la biblioteca de una aplicación. Comprueba y ve que el paquete señala como portada una imagen pequeña que se generó como miniatura durante una prueba, mientras la página inicial muestra la grande. La propiedad de portada apuntaba al archivo equivocado.

Antes: la miniatura declarada como portada. Después: la propiedad pasa al archivo grande, la miniatura se borra junto con su declaración y se revisa que el título siga legible cuando la aplicación lo reduce. Para la tienda, preparan el archivo de portada que la plataforma pide según sus condiciones vigentes, sin suponer que coincide con el del paquete. El caso enseña a mirar cada lugar donde aparece la imagen y no solo el que tienes delante.

## Práctica

**Materiales.** Un libro de prueba con al menos cinco imágenes (propias o con licencia clara), un editor de imagen, un editor de EPUB, una fuente con licencia que permita incrustación y un audio propio de pocos segundos. Tiempo estimado: tres horas y media.

1. (20 minutos) Haz el inventario: cada recurso, su origen, su licencia y su peso.
2. (60 minutos) Redimensiona y exporta las imágenes, comparando dos calidades.
3. (20 minutos) Convierte un esquema a SVG o crea uno sencillo.
4. (30 minutos) Incrusta la fuente con respaldo genérico y guarda la licencia.
5. (30 minutos) Añade el audio con controles y su descripción.
6. (20 minutos) Declara todo en el manifiesto y valida.
7. (30 minutos) Prueba en dos lectores, anota fallos y completa la ficha.

**Entregables.** `libro-recursos.epub`, `ficha-recursos.md` y la carpeta `licencias/`. Anota programas, versiones y fecha.

## Ejercicios

**1. Elegir formato.** Para una foto de un paisaje, una captura de una hoja de cálculo, un logotipo y un diagrama de flujo, elige formato. *Criterio de aceptación:* cada elección cita una propiedad del contenido. *Pista:* piensa en bordes y en degradados.

**2. Adelgazar.** Toma una foto grande y produce tres versiones. *Criterio de aceptación:* tabla con dimensiones, peso y defecto observado a tamaño real. *Solución comentada:* la más pequeña sin defectos visibles suele bastar; si amplías mapas o detalles, conserva más píxeles.

**3. Leer una licencia.** Elige una fuente y resume en cinco líneas qué permite respecto de incrustar, modificar y vender el libro. *Criterio de aceptación:* citas el apartado de la licencia y señalas lo que no queda claro. *Pista:* lo que no está permitido por escrito no lo des por hecho.

**4. Describir un sonido.** Escribe la alternativa de una grabación de lluvia en un libro infantil. *Criterio de aceptación:* dice lo que aporta a la historia. *Solución comentada:* «lluvia fina que se hace fuerte y cubre la voz de la abuela» informa; «sonido de lluvia» no.

**5. Simular un fallo.** Renombra un archivo de imagen y describe qué recibe la persona. *Criterio de aceptación:* indicas si queda información suficiente y corriges si no. *Pista:* mira el texto alternativo y el pie.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| El libro pesa mucho y abre lento | Imágenes de imprenta o de teléfono sin reducir | Redimensionar, comprimir y medir |
| Texto borroso en un esquema | Exportado como JPEG | Usar PNG o SVG |
| Cuadro vacío en lugar de letra | Subconjunto de fuente incompleto | Regenerar el subconjunto o la fuente completa |
| Zonas de un mapa iguales en grises | Solo se diferenciaban por color | Añadir tramas y etiquetas |
| Sonido que irrumpe al abrir | Reproducción automática | Quitarla y dejar controles |
| La voz lee el nombre del archivo | Falta el atributo alternativo | Poner descripción o dejarlo vacío si es decorativa |

El error más serio es incluir un recurso sin saber de quién es. Los demás se arreglan con una nueva exportación; este puede obligar a retirar el libro. El segundo es olvidar la alternativa, porque excluye a parte del público sin que la editorial lo note.

## Autoevaluación

**1. ¿Por qué un esquema con líneas finas no debe ir en JPEG?**

<details><summary>Respuesta</summary>

Porque la compresión con pérdida produce manchas alrededor de bordes nítidos. PNG o SVG conservan las líneas.

</details>

**2. ¿Qué diferencia hay entre dimensiones y peso?**

<details><summary>Respuesta</summary>

Las dimensiones son los píxeles de ancho y alto; el peso es lo que ocupa el archivo, que depende además del formato y de la compresión.

</details>

**3. ¿Basta tener licencia para usar una fuente en el papel?**

<details><summary>Respuesta</summary>

No necesariamente. La licencia debe permitir incrustarla en un archivo que se distribuye. Hay que leerla.

</details>

**4. ¿Qué diferencia hay entre no poner texto alternativo y ponerlo vacío?**

<details><summary>Respuesta</summary>

Vacío indica que la imagen es decorativa y puede saltarse. Ausente puede hacer que la herramienta anuncie el nombre del archivo o una etiqueta sin sentido.

</details>

**5. ¿Por qué no usar reproducción automática?**

<details><summary>Respuesta</summary>

Porque interrumpe, puede tapar la voz de una tecnología de apoyo y quita el control a la persona.

</details>

**6. ¿Qué alternativa acompaña a un vídeo con diálogo?**

<details><summary>Respuesta</summary>

Subtítulos con lo dicho y los sonidos relevantes, y una descripción de lo visual que no se deduzca del audio.

</details>

**7. ¿Qué datos ocultos revisas en una foto?**

<details><summary>Respuesta</summary>

Los metadatos: fecha, aparato y sobre todo ubicación, que pueden exponer personas o lugares.

</details>

**8. ¿Por qué probar con un aparato modesto?**

<details><summary>Respuesta</summary>

Porque el peso y la complejidad se notan ahí antes que en una computadora potente.

</details>

**9. ¿Qué anota una ficha de recursos?**

<details><summary>Respuesta</summary>

Archivo, origen, titular y permiso, dimensiones, peso antes y después, alternativa y resultado de la prueba.

</details>

**10. Un recurso remoto ahorra peso. ¿Qué pierdes?**

<details><summary>Respuesta</summary>

Funcionamiento sin conexión, permanencia a largo plazo y privacidad, porque el servidor puede saber quién pide el archivo. Además exige declararlo y ofrecer alternativa.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Compresión con pérdida | lossy compression | Reducción de peso que descarta información de la imagen. |
| Compresión sin pérdida | lossless compression | Reducción de peso que permite recuperar exactamente el original. |
| Gráfico vectorial | vector graphics | Imagen descrita con formas que se escalan sin perder nitidez. |
| Incrustar | embed | Incluir un archivo, como una fuente, dentro del libro. |
| Subconjunto | subset | Versión de una fuente con solo algunos de sus caracteres. |
| Ofuscación | obfuscation | Alteración que dificulta extraer una fuente, sin protegerla con fuerza. |
| Transcripción | transcript | Texto que recoge lo que dice o suena en un audio. |
| Subtítulos | captions | Texto sincronizado con el habla y los sonidos de un vídeo. |

## Evidencia y criterio de aceptación

El artefacto es el EPUB con imágenes optimizadas, fuente incrustada con licencia y la ficha de pesos.

Lista de verificación:

- Cada recurso figura en el manifiesto y en la ficha.
- Hay peso antes y después de cada imagen.
- La licencia de la fuente está guardada y permite el uso.
- Todo lo sonoro y visual tiene alternativa.
- No queda ubicación ni dato personal en las fotos.
- Se probó en al menos dos lectores.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Recursos sin origen ni alternativa. |
| Suficiente | Imágenes optimizadas, licencia documentada y alternativas. |
| Sólido | Además, comparación de calidades, simulación de fallos y ficha que otra persona puede auditar. |

## Límites

La clase no es un curso de tratamiento de imagen ni de producción de audio o vídeo. No cubre la sincronización de narración con texto, que se estudia en Audiolibros accesibles y sincronización, ni los libros interactivos. Las condiciones de peso, medidas y multimedia cambian entre plataformas: verifica la vigencia.

Los derechos sobre imágenes, voces y tipografías dependen de la ley aplicable y de cada licencia; esto no es asesoría legal. Si en una foto o grabación aparecen personas, pueden existir derechos de imagen y obligaciones de consentimiento. Sobre inteligencia artificial: las imágenes o voces generadas también pueden tener condiciones de uso y deben declararse; además, una descripción generada puede inventar detalles, así que revísala.

Sobre ética: no alteres una fotografía documental de forma que cambie lo que muestra, y si lo haces, dilo.

### ¿Qué hago con una imagen que no puedo describir bien?

Pregunta a quien la hizo o a quien escribió el libro qué quiso mostrar. Si nadie puede decirlo, quizá la imagen no aporta y conviene retirarla o marcarla como decorativa. Una descripción inventada es peor que una honesta y breve: no atribuyas a la imagen detalles que no ves ni afirmes identidades de personas o especies sin confirmarlas.

### ¿Y si la autora insiste en una fuente sin permiso?

Explica que publicarla expone a la editorial y a ella misma, y ofrece alternativas parecidas con licencia clara. Muestra los dos resultados en pantalla. Si no hay acuerdo, el libro puede salir con la tipografía del programa: la obra sigue siendo la misma y nadie habrá usado algo ajeno.

### ¿Uso imágenes de dominio público sin preocuparme?

Comprueba que realmente lo sean en el territorio donde publicas y que la reproducción concreta que tomas no tenga condiciones propias. Anota la fuente.

### ¿Conviene usar siempre el formato más nuevo?

No. Un formato reciente puede pesar menos y no abrirse en parte de los aparatos. Elige según tu público y prueba.

## Fuentes

- W3C, EPUB 3.3, Recomendación. Qué respalda: los tipos de medios básicos de imagen, audio y fuentes, y la necesidad de alternativas para recursos externos a ellos (oficial, consultada el 2026-12-26).
- W3C, EPUB 3.4, borrador de Recomendación Candidata. Qué respalda: la incorporación de AVIF y JPEG XL como tipos básicos (oficial, consultada el 2026-12-26).
- W3C, Web Content Accessibility Guidelines (WCAG) 2.2. Qué respalda: los criterios sobre contenido multimedia, control de audio y destellos (oficial, consultada el 2026-12-26).
- SIL International, SIL Open Font License, versión 1.1. Qué respalda: un ejemplo de licencia que permite incrustar y redistribuir fuentes con condiciones (sugerida, no consultada en esta versión).
- W3C, Scalable Vector Graphics (SVG). Qué respalda: la descripción vectorial de imágenes (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Esta clase aplica Photoshop, GIMP y tratamiento de imagen e Illustrator, Inkscape y vectores al libro digital, y se apoya en EPUB: estructura y paquete. Las descripciones se trabajan a fondo en Texto alternativo y descripciones de imágenes, y los permisos reaparecen en el bloque sobre propiedad intelectual y derechos. En la siguiente, Validación con EPUBCheck, comprobarás que todo lo que has declarado existe y cumple la especificación.

---

<div align="center">

**[← Clase 26.05](../../26/05/README.md) · [📘 Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.07 →](../../26/07/README.md)**

[⏮ Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [Bloque 27 ⏭](../../../partes/27-metadatos-identificadores-y-descubribilidad.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
