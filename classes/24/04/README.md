<div align="center">

# 📗 Clase 24.04 — Paperback y POD

**Bloque 24 · Autopublicación y plataformas online · clase 4 de 25**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 24.03](../../24/03/README.md) · [📘 Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.05 →](../../24/05/README.md)**

[⏮ Bloque 23](../../../partes/23-premios-literarios-certamenes-internacionales-y-oportunidade.md) · [Bloque 25 ⏭](../../../partes/25-software-y-produccion-editorial.md)

</div>

---

**Roles que más usan esta parte:** [Autor/a independiente (autopublicado)](../../../roles/autor-independiente.md) · [Publisher y fundador/a de microeditorial](../../../roles/publisher-microeditor.md)

## Antes de empezar

En Kindle y ebook aprendiste a soltar el control de la página. Ahora lo recuperas entero, con sus obligaciones. Un libro impreso tiene un tamaño, un grosor y unos bordes, y cualquier decisión mal tomada queda fija en cada ejemplar.

Trabajarás con medidas. Todas las cifras de tolerancias, grosores y márgenes de esta clase son ejemplos o valores habituales que debes reemplazar por los de tu imprenta o plataforma, verificando su vigencia.

El caso conductor es inventado. Rocío Orrego va a publicar una colección de crónicas en tapa blanda. Diseñó la portada en una imagen del tamaño de la página, escribió el título en el lomo «a ojo», dejó márgenes iguales a los cuatro lados y usó una foto sacada de un mensaje de teléfono. La plataforma acepta los archivos tras dos intentos. Cuando llega el ejemplar, el texto se hunde en el pliegue, el título del lomo invade la portada, hay un filo blanco en un borde y la foto se ve borrosa.

Vas a producir un archivo llamado `medidas-paperback.md`, acompañado de un archivo de interior y otro de cubierta con medidas calculadas y comprobadas.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar cómo funciona la impresión bajo demanda y cuándo conviene frente a una tirada.
2. Elegir formato de corte, papel y tinta con razones y conocer su efecto en el coste.
3. Definir márgenes, medianil, sangrado y zona segura para un interior.
4. Calcular el ancho del lomo y las dimensiones del pliego de cubierta.
5. Comprobar resolución, color, tipografías incrustadas y número de páginas antes de cargar.
6. Revisar una prueba física con una lista de control y decidir qué corregir.

## Por qué importa

El papel no tiene botón de ampliar. Un margen interior escaso obliga a forzar la encuadernación para leer. Una imagen sin resolución se ve borrosa en todos los ejemplares. Un lomo mal calculado desplaza título y contraportada. Estos errores se descubren tarde, a menudo cuando el comprador ya tiene el libro.

La impresión bajo demanda hace posible publicar sin almacén, pero no elimina el oficio de imprenta. Lo que antes revisaba un jefe de producción, ahora lo revisas tú.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Impresión bajo demanda | Cada ejemplar se fabrica al pedirlo | Elimina inventario a cambio de coste unitario |
| Formato de corte | Define el tamaño final | Cambia páginas, coste y comodidad |
| Márgenes y medianil | Reservan espacio para manos y encuadernación | El texto se puede leer sin forzar el libro |
| Sangrado | Excedente que se corta | Evita filos blancos |
| Lomo | Depende de páginas y papel | Determina el ancho de la cubierta |
| Prueba física | Objeto real en la mano | Muestra lo que la pantalla no puede |

## La idea, paso a paso

### Cómo funciona la impresión bajo demanda

La **impresión bajo demanda**, o POD por sus siglas en inglés, fabrica un ejemplar cuando hay un pedido. El archivo queda almacenado; la imprenta imprime las hojas, encuaderna la cubierta, corta y envía. Suele usar impresión digital, que no requiere preparar planchas y hace rentable producir de uno en uno.

**Tapa blanda**, o paperback en el uso corriente de las plataformas, es el libro con cubierta de cartulina pegada a un bloque de hojas en el lomo, lo que se llama encuadernación a la americana o rústica fresada.

A cambio de no tener inventario, aceptas un catálogo cerrado de formatos, papeles y acabados, un coste por ejemplar más alto que el de una tirada grande y una variación entre ejemplares: el corte y la posición de la cubierta pueden moverse un poco de uno a otro. Ese movimiento es una **tolerancia** de fabricación, y tu diseño debe soportarla.

![Comparación entre impresión bajo demanda, sin inventario y con mayor coste unitario, y tirada, con inversión inicial y menor coste por ejemplar](../../../assets/diagramas/clases/24-04-3.svg)

La comparación muestra un intercambio entre riesgo y coste unitario. Sostiene que la demanda conviene cuando no sabes cuánto venderás o vendes poco y disperso, y la tirada cuando tienes ventas seguras, canal y espacio. No fija una cifra de cambio, que depende de presupuestos reales, y los acabados o la calidad pueden decidir antes que el precio. Hay una clase dedicada a esa comparación.

### Elegir el formato de corte

El **formato de corte**, o tamaño de corte, es el ancho y alto del libro terminado. Las plataformas ofrecen una lista; algunas medidas se usan mucho en novela, otras en manuales o cuadernos. No todas las combinaciones de tamaño, papel y tinta están disponibles en todos los mercados ni canales.

Decide mirando tres cosas. El **género**: toma libros comparables de tu biblioteca y mídelos. El **contenido**: tablas, imágenes o código piden más ancho; la prosa agradece una caja estrecha, con líneas que el ojo recorre sin perderse. El **coste**: un formato pequeño produce más páginas, y el coste suele depender de ellas.

Elige el formato antes de maquetar. Cambiarlo después obliga a recomponer el interior, recalcular el lomo y rehacer la cubierta.

### Papel y tinta

El papel puede ser blanco o de tono crema, con diferentes gramajes según la oferta. El crema cansa menos a muchos lectores en prosa larga; el blanco suele servir mejor a imágenes y diagramas. La tinta puede ser negra o de color, a veces con varias calidades de color a precios distintos.

En impresión de color bajo demanda, normalmente si una sola página va en color, todo el interior se factura como color. Verifícalo, porque puede multiplicar el coste. Una alternativa es convertir las figuras a escala de grises y comprobar que se distinguen sin color, lo que además ayuda a lectores con daltonismo.

El papel tiene **opacidad** limitada: en hojas finas se transparenta el reverso. Y afecta al grosor, es decir, al lomo.

### La página: márgenes y medianil

Los márgenes dan aire a la mancha de texto, dejan sitio para los pulgares y protegen contra el corte. El margen interior, junto al pliegue, se llama **medianil** y es el más delicado: en una encuadernación pegada, el libro no se abre plano y parte de la página se curva hacia dentro. Cuantas más páginas, más medianil hace falta.

Por eso las páginas pares e impares tienen márgenes en espejo: el interior está a la derecha en las pares y a la izquierda en las impares. Los márgenes iguales a cuatro lados de Rocío producen texto hundido.

Cada plataforma publica mínimos según el número de páginas. Un mínimo evita el rechazo, no asegura comodidad. Imprime dos páginas enfrentadas a tamaño real, dóblalas y pégalas a un taco de papel para sentirlo.

### Las partes del libro y dónde caen

Antes de maquetar conviene saber qué páginas va a tener el libro, porque cada una ocupa sitio y todas cuentan para el lomo y el coste. La convención más extendida en libros en español abre con una portadilla, que suele llevar solo el título; sigue la portada, con título, autoría y sello; luego la página de créditos, con la información legal y el identificador; y después, según el caso, dedicatoria, epígrafe, índice y prólogo. Al final pueden ir apéndices, bibliografía, agradecimientos y el colofón.

No todas son obligatorias por costumbre, y algunos datos de la página de créditos pueden ser exigidos por la ley o por el registro de tu país. Averígualo. El orden exacto y la posición del índice varían entre tradiciones editoriales; lo importante es que sea coherente y que las aperturas principales caigan donde las esperas.

La **paridad** importa. Las páginas impares quedan a la derecha. Si quieres que cada capítulo abra a la derecha, a veces aparecerá una página en blanco antes; esa página cuenta, se paga y no lleva folio ni cabecera. En un libro de muchos capítulos cortos, esta sola decisión puede sumar bastantes páginas. Comparar ambas opciones toma cinco minutos y puede cambiar el precio mínimo.

Para revisar la paridad, mira el PDF en vista de dos páginas, con la primera sola a la derecha. Un programa que muestre la uno junto a la dos te engañará sobre qué queda enfrentado con qué.

### Sangrado y zona segura

El corte no es exacto. Si una imagen o un fondo debe llegar al borde, se extiende más allá de la línea de corte: ese excedente es el **sangrado**, habitualmente del orden de tres milímetros, según lo que pida la imprenta. Sin sangrado, un desplazamiento mínimo deja un filo blanco.

Lo contrario ocurre con el texto. Debe quedar dentro de una **zona segura**, separada de la línea de corte, para que un desplazamiento no lo mutile ni lo deje pegado al borde.

![Tres zonas anidadas de una página impresa: el área con sangrado, el formato de corte y la zona segura para texto](../../../assets/diagramas/clases/24-04-2.svg)

Las tres cajas explican los dos errores opuestos: fondos que se quedan cortos y letras que llegan demasiado lejos. La conclusión es que el fondo debe sobrar y el texto debe retirarse. La figura no representa la asimetría del interior: el borde del pliegue no se sangra ni se corta como los demás y requiere su propia holgura.

Activar sangrado en el interior cambia el tamaño de página del archivo: se añade excedente arriba, abajo y en el borde exterior. Sigue la indicación exacta de la plataforma. Si ninguna página necesita llegar al borde, un interior sin sangrado es más simple.

### Caja, línea y ritmo

La legibilidad no depende de una sola cifra. Intervienen el diseño de la letra, su cuerpo, el interlineado y el largo de la línea. Dos tipografías con el mismo número de puntos pueden verse muy distintas de tamaño, de modo que no copies un número: imprime una página de muestra.

Una línea demasiado larga hace que el ojo se pierda al volver; una demasiado corta rompe las frases y, justificada, abre huecos grandes entre palabras. Muchos manuales de tipografía recomiendan para texto corrido líneas de alrededor de sesenta a setenta caracteres, como orientación y no como regla. Cuéntalos en tu muestra, con espacios.

Activa la división de palabras en el idioma correcto y revisa que no se encadenen varias líneas seguidas terminadas en guion ni queden cortes absurdos en nombres propios. Busca los **ríos**, esas franjas blancas que serpentean por un párrafo justificado. Se corrigen ajustando la división, la redacción si eres el autor, o el espaciado con mucha moderación.

Las correcciones de maqueta se hacen al final, porque cualquier cambio de texto reacomoda lo que sigue. Recorre el libro de principio a fin después de la última corrección: un arreglo en la página 20 puede dejar una línea suelta en la 34.

### El interior: tipografía y maquetación

El interior se entrega normalmente en PDF, con todas las **tipografías incrustadas**, para que la imprenta no sustituya ninguna. Comprueba la licencia de cada fuente.

Una maqueta cuidada atiende a: cuerpo e interlineado legibles a tamaño real; justificación con división de palabras correcta del idioma; ausencia de **viudas y huérfanas**, esas líneas sueltas al comienzo o al final de página; capítulos con un comienzo coherente; folios y cabeceras en su sitio, y ausentes en las páginas en blanco y en las portadillas; y el orden de las páginas iniciales, con portadilla, portada, página de créditos y demás.

Por convención, la primera página es impar y queda a la derecha. El **número de páginas** cuenta caras, no hojas, incluidas las blancas. La imprenta puede exigir un mínimo, un máximo y a veces un múltiplo, y añadir páginas para completar.

Las imágenes del interior necesitan resolución suficiente al tamaño en que se imprimen. La referencia habitual es de unos 300 píxeles por pulgada para fotografías. Lo que cuenta son los píxeles disponibles: una imagen de 900 píxeles de ancho da cerca de tres pulgadas, unos 7,6 centímetros, a esa resolución. Cambiar el número en el programa sin añadir píxeles reales no mejora nada, y ampliar por software no recupera detalle.

### El lomo

El **ancho de lomo** se calcula multiplicando el número de páginas por el grosor que aporta cada página según el papel. Cuidado con la unidad: algunas fórmulas usan grosor por página y otras por hoja, que son dos páginas.

Ejemplo con un factor inventado de 0,06 milímetros por página: un libro de 240 páginas tiene un lomo de 240 por 0,06, es decir, 14,4 milímetros. Con 300 páginas serían 18. La cifra real de tu papel la publica la imprenta, que además suele ofrecer una calculadora o una plantilla. Úsala.

Si cambias el interior y gana dieciséis páginas, el lomo del ejemplo crece casi un milímetro y toda la cubierta se mueve. Por eso la cubierta final se hace después de cerrar el interior.

Con lomos estrechos el texto no cabe con holgura, y muchas plataformas solo lo permiten a partir de cierto número de páginas. Aunque quepa, deja margen a los lados: el pliegue puede desplazarse.

### El pliego de cubierta

La cubierta impresa es una sola pieza que, vista desde fuera, tiene de izquierda a derecha: contraportada, lomo y portada. Sus dimensiones son:

- ancho total: sangrado, más ancho de corte, más lomo, más ancho de corte, más sangrado;
- alto total: sangrado, más alto de corte, más sangrado.

Ejemplo, siempre con cifras de ejemplo: corte de 140 por 215 milímetros, lomo de 14,4 y sangrado de 3,2. El ancho es 3,2 más 140 más 14,4 más 140 más 3,2: 300,8 milímetros. El alto es 3,2 más 215 más 3,2: 221,4 milímetros.

Dentro del pliego, reserva el espacio del **código de barras** en la contraportada, con fondo y tamaño según indique la plataforma, y no pongas allí texto. Mantén texto y logotipos alejados de cortes y pliegues. Evita marcos finos paralelos al borde: el menor desplazamiento los hace verse torcidos. Por la misma razón, es arriesgado un cambio brusco de color justo en el pliegue del lomo.

La cubierta suele llevar un laminado mate o brillante. El mate disimula reflejos y puede marcar roces en tonos oscuros; el brillante intensifica colores y muestra huellas. Pide prueba del que elijas.

### Color

La pantalla emite luz y mezcla rojo, verde y azul; la imprenta deposita tintas y refleja la luz. Por eso un azul eléctrico o un verde muy vivo pueden apagarse al imprimir, y los oscuros pueden empastarse. Algunas imprentas piden archivos en el modelo de cuatro tintas, CMYK, y ciertos estándares de PDF para imprenta, como la familia PDF/X; otras aceptan RGB y convierten. Sigue su especificación y juzga el color en la prueba, no en tu monitor.

### Antes de cargar: comprobaciones

Abre el PDF final y revisa: tamaño de página correcto, fuentes incrustadas, imágenes con resolución, número de páginas, márgenes en espejo, ninguna marca de corte si no la piden, sin contraseña ni comentarios. Mide el pliego. Usa la vista previa de la plataforma y atiende cada aviso.

Una aprobación automática comprueba requisitos, no tu contenido: no detectará que repetiste un capítulo o que la contraportada describe otra versión.

### Archivos, versiones y respaldo

En un proyecto de impresión se acumulan copias: interior, interior corregido, final, final bueno. Define un nombre que diga qué es, para qué formato y qué versión, por ejemplo título, pieza, medida, número y fecha. Guarda aparte el archivo editable y el PDF exportado, junto con las fuentes y las imágenes originales con sus licencias.

Cuando apruebes una prueba, congela esa versión. Anota en la tabla de medidas el formato, el papel, las páginas, el lomo y la fecha de la especificación que usaste. Si meses después pides una reimpresión corregida y la plantilla cambió, sabrás comparar.

Una prueba que se pide, se envía y se revisa tarda días o semanas según dónde vivas, y puede pagar envío y aduana. Ponlo en el calendario y en el presupuesto, contando con al menos una segunda ronda. Planificar una sola prueba equivale a suponer que no encontrarás nada.

Algunas plataformas marcan la prueba con una banda o leyenda que impide venderla, y ofrecen además ejemplares de autor a precio de coste. Son cosas distintas: la primera sirve para revisar antes de publicar; los segundos, para tus presentaciones una vez publicado el libro. Verifica cómo lo llama y lo cobra tu proveedor.

### La prueba física

Pide un ejemplar de prueba antes de aprobar. Revísalo con regla, luz natural y tiempo. Hojea, lee un capítulo entero, ábrelo como lo abriría un lector, mira el lomo de frente y la cubierta junto a la pantalla. Anota cada hallazgo con página y medida.

No todo defecto es tuyo. Una mancha o una página mal cortada puede ser un fallo del ejemplar, que se reclama. Un margen escaso es de diseño y se repetirá. Si dudas, pide un segundo ejemplar y compara.

![Seis pasos en secuencia para preparar un libro en tapa blanda: formato, papel, interior, lomo, cubierta y prueba física](../../../assets/diagramas/clases/24-04-1.svg)

El orden importa porque cada paso alimenta al siguiente: el formato condiciona las páginas, las páginas y el papel el lomo, y el lomo la cubierta. La secuencia sostiene la regla de no encargar la cubierta final antes de cerrar el interior. Se rompe en parte cuando diseñas el concepto de portada por adelantado, lo que es razonable si sabes que las medidas finales llegarán después.

### Precio y conexiones

El coste de impresión se descuenta de cada venta y depende de páginas, tinta, formato y mercado. Antes de cerrar la maqueta, calcula con la herramienta oficial qué precio mínimo admite la plataforma y cuánto queda. Si la cifra no funciona, puedes revisar formato o cuerpo de letra, sin sacrificar legibilidad. La clase sobre precio, impresión y regalías desarrolla este cálculo, y Hardcover y POD muestra cómo cambian las medidas en tapa dura.

### Cómo pedir y leer especificaciones

Cada imprenta describe sus requisitos a su manera. Antes de maquetar, reúne en una sola hoja: formatos admitidos, papeles y tintas, mínimo y máximo de páginas, márgenes según páginas, sangrado, forma de calcular el lomo, versión de PDF, modelo de color, posición del código de barras y motivos frecuentes de rechazo. Anota dónde lo leíste y en qué fecha.

Si trabajas con una imprenta local, pregunta por escrito lo que no aparezca. Una pregunta útil es concreta: «¿Qué grosor tiene un libro de 228 páginas en este papel?». Puedes pedir una maqueta en blanco, es decir, un volumen con el papel y las páginas reales pero sin imprimir, para medir el lomo y sentir el peso.

Cuando dos proveedores difieren, no promedies sus cifras. Haz un archivo para cada uno, porque un pliego pensado para un grosor de papel no calza exactamente en otro. Y si la plantilla oficial contradice tu cálculo, revisa primero las unidades y el número de páginas: la confusión entre página y hoja duplica o reduce a la mitad el lomo.

### La revisión con otra persona

Tú ya conoces el texto, así que tus ojos completan lo que falta. Entrega la prueba a alguien que no haya participado y pídele que la trate como un libro comprado. Que mire la cubierta a dos metros y diga de qué género parece; que busque un capítulo por el índice; que lea varias páginas y señale dónde se cansa. No le expliques tus decisiones antes.

Tú haces en paralelo la revisión fría. Comprueba cada entrada del índice contra su página, recorre las cabeceras, mira los comienzos y finales de capítulo y lee la contraportada en voz alta. Verifica que el identificador de la página de créditos sea el de este formato y que el código de barras se lea con una aplicación, si tienes una.

Junta ambas listas y ordénalas: errores que impiden aprobar, mejoras que harías si hay otra ronda y diferencias que aceptas. Aprobar con pequeñas imperfecciones conocidas es una decisión legítima; aprobar sin haber mirado no lo es. Deja escrito quién aprobó, qué versión y en qué fecha.

### Cuando la corrección llega tarde

A veces el fallo aparece con ejemplares ya vendidos. Primero mide su alcance: es una errata menor, un dato que puede perjudicar o un defecto que impide leer. Después decide. La errata menor se anota y se corrige en la próxima carga. El dato dañino pide corregir de inmediato, pausar la venta si hace falta y avisar por tus canales. El defecto de fabricación de un ejemplar se reclama al vendedor o a la plataforma, según sus condiciones.

Registra cada caso con fecha, origen y arreglo. Ese registro te muestra en qué etapa se te escapan las cosas y qué punto añadir a tu lista de control para el libro siguiente.

## Ejemplo guiado

### Caso 1: rehacer el libro de Rocío

Todo es ficticio; las medidas y factores son ejemplos.

**Paso 1, formato.** Mide tres libros de crónicas y elige 140 por 215 milímetros.

**Paso 2, papel.** Crema, tinta negra. Las dos fotos irán en grises.

**Paso 3, interior.** Antes, márgenes de 15 milímetros en los cuatro lados. Después: medianil de 22, exterior de 15, superior de 17 e inferior de 20, en espejo. Con la nueva caja, el libro pasa de 208 a 228 páginas. Ella comprueba los mínimos vigentes y dobla una prueba casera.

**Paso 4, foto.** La del mensaje tiene 800 píxeles de ancho. A 300 por pulgada da unos 6,8 centímetros. Quiere imprimirla a 11: necesitaría unos 1.300 píxeles. Pide el original al autor de la foto, con permiso escrito. Lo obtiene.

**Paso 5, lomo.** Con el factor de ejemplo, 228 por 0,06 da 13,7 milímetros.

**Paso 6, pliego.** Ancho: 3,2 más 140 más 13,7 más 140 más 3,2 son 300,1. Alto: 221,4. Extiende el fondo hasta el borde del pliego, retira textos al menos unos milímetros de cortes y pliegues y reserva el código.

**Paso 7, prueba.** Registra:

| Hallazgo | Medida u observación | Tipo | Decisión |
| --- | --- | --- | --- |
| Título del lomo descentrado | Cerca de 1 mm hacia la portada | Tolerancia | Reducir cuerpo para ganar holgura |
| Foto de la página 57 oscura | Sombras sin detalle | Diseño | Aclarar y volver a probar |
| Errata en contraportada | Falta una tilde | Contenido | Corregir archivo de cubierta |
| Lectura junto al pliegue | Cómoda | Diseño | Mantener medianil |

**Paso 8, segunda prueba.** La foto mejora. Aprueba y archiva los archivos con un nombre de versión y la tabla de medidas.

**Antes y después.** Antes, el libro «entraba» en la plataforma. Después, se puede leer, y ella sabe por qué mide lo que mide.

### Caso 2: un libro demasiado delgado

Lucas Ferrada, inventado, tiene un poemario de 56 páginas y quiere el título en el lomo. Con el factor de ejemplo, el lomo mide 3,4 milímetros, insuficiente para texto legible con holgura y posiblemente por debajo del mínimo de páginas que su plataforma exige para escribir en él. Valora añadir páginas en blanco para engordarlo y lo descarta: subiría el coste y engañaría sobre el contenido. Deja el lomo de color liso, continuo entre ambas caras, y cuida que la portada identifique el libro.

### Caso 3: el manual con esquemas

Joaquín Salvatierra, inventado, prepara un manual de jardinería con cuarenta esquemas, algunos a página completa. En su borrador los esquemas llegan hasta el borde «para que se vean grandes», con rótulos pegados al margen y líneas finas en gris claro.

Al imprimir una muestra casera descubre tres cosas. Los rótulos junto al corte quedarían dentro de la zona de riesgo. Las líneas claras casi desaparecen. Los esquemas a doble página pierden el centro en el pliegue, justo donde puso las etiquetas.

Decide no usar sangrado en los esquemas, que quedan dentro de la caja de texto; engrosa los trazos y oscurece los grises; y convierte cada doble página en dos figuras separadas y numeradas. El libro gana páginas, así que recalcula el lomo y el coste, y comprueba que el precio mínimo sigue siendo aceptable. Como el formato elegido obliga a rótulos pequeños, compara con uno más ancho y cambia antes de encargar la cubierta.

El cambio de formato le cuesta una tarde de recomposición. Hecho después de la cubierta, habría costado rehacer ambas piezas.

## Práctica

### Taller: interior y cubierta medidos

**Materiales.** Un texto de al menos treinta páginas o un bloque de muestra, programa de maquetación o procesador que exporte PDF, programa de diseño, regla, impresora doméstica, plantilla o calculadora oficial de una plataforma. La prueba profesional es opcional si no vas a publicar.

**Tiempo.** Cuatro horas.

1. **Ficha (15 min).** Formato, papel, tinta y páginas estimadas, con razones.
2. **Comparables (15 min).** Mide dos libros: formato, márgenes y lomo.
3. **Interior (80 min).** Márgenes en espejo, estilos, folios y páginas iniciales.
4. **Comprobación del PDF (20 min).** Tamaño, fuentes, imágenes, páginas.
5. **Lomo y pliego (30 min).** Muestra las operaciones con unidades y la fuente del factor.
6. **Cubierta (50 min).** Guías de corte, pliegue, zona segura y código.
7. **Maqueta casera (30 min).** Imprime a escala real, recorta, pliega y envuelve un libro de grosor similar.
8. **Revisión (20 min).** Lista de control y correcciones.

**Entregables.** `interior.pdf`, `cubierta.pdf` y `medidas-paperback.md`, con la fecha de consulta de las especificaciones y fotografías de la maqueta si quieres.

## Ejercicios

### 1. Calcular un pliego

Corte de 150 por 230 milímetros, 320 páginas, factor de ejemplo 0,055 por página, sangrado 3.

**Criterio de aceptación:** operaciones con unidades. **Solución comentada:** el lomo es 17,6; el ancho, 3 más 150 más 17,6 más 150 más 3, es 323,6; el alto, 236.

### 2. Efecto de una corrección

El mismo libro gana 24 páginas. ¿Cuánto cambia el ancho?

**Criterio:** explicas qué archivos hay que rehacer. **Solución:** el lomo crece 1,32 milímetros y el ancho total igual; hay que ajustar la cubierta y recentrar el lomo.

### 3. Resolución

Tienes una imagen de 1.800 por 1.200 píxeles. ¿Hasta qué tamaño la imprimes a 300 por pulgada?

**Criterio:** respuesta en pulgadas y centímetros. **Solución:** 6 por 4 pulgadas, unos 15,2 por 10,2 centímetros.

### 4. Diagnóstico

Un ejemplar tiene filo blanco en el borde inferior y otro no.

**Criterio:** dos hipótesis y cómo distinguirlas. **Pista:** revisa primero si tu fondo llega al borde del pliego con sangrado; si llega, puede ser un defecto de corte fuera de tolerancia.

### 5. Color o no

Un manual tiene veinte páginas con diagramas en color. Decide.

**Criterio:** comparas coste consultado con fecha, legibilidad en grises y alternativas. **Pista:** usa patrones y etiquetas además del color.

### 6. Lista de control

Redacta tu lista para revisar una prueba.

**Criterio:** al menos doce puntos verificables entre cubierta, interior y objeto. **Pista:** cada punto se contesta con sí, no o una medida.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Texto hundido en el pliegue | Medianil escaso o márgenes simétricos | Márgenes en espejo y medianil según páginas |
| Filo blanco en el borde | Fondo sin sangrado | Extender hasta el borde del área con sangrado |
| Título del lomo sobre la portada | Lomo calculado a ojo o sin holgura | Usar factor oficial y dejar margen |
| Imagen borrosa | Pocos píxeles para el tamaño | Conseguir el original o imprimir más pequeño |
| Letra sustituida | Fuentes no incrustadas | Incrustar y verificar el PDF |
| Colores apagados | Se juzgó en pantalla | Ajustar y aprobar con prueba |
| Rechazo por dimensiones | Plantilla de otra versión | Regenerar con páginas y papel finales |
| Errata descubierta por un comprador | Se aprobó sin prueba | Pedir y leer el ejemplar antes |

El más grave es aprobar sin prueba física: todos los demás errores se detectan con ella. Después, hacer la cubierta antes de cerrar el interior, que produce correcciones en cadena y archivos con medidas que ya no corresponden.

## Autoevaluación

**1. ¿Qué ganas y qué pierdes con la impresión bajo demanda?**

<details><summary>Respuesta</summary>

Ganas no invertir en inventario ni almacenar; pierdes economía de escala, parte de las opciones de acabado y aceptas cierta variación entre ejemplares.

</details>

**2. ¿Por qué el medianil depende del número de páginas?**

<details><summary>Respuesta</summary>

Porque un bloque más grueso se abre peor y esconde más superficie junto al pliegue.

</details>

**3. ¿Qué diferencia hay entre sangrado y zona segura?**

<details><summary>Respuesta</summary>

El sangrado extiende fondos más allá del corte; la zona segura retira hacia dentro lo que no puede cortarse. Uno sobra hacia fuera y la otra protege hacia dentro.

</details>

**4. ¿Qué datos necesitas para el ancho del pliego?**

<details><summary>Respuesta</summary>

Ancho de corte, sangrado y lomo; el lomo requiere el número final de páginas y el grosor del papel.

</details>

**5. ¿Subir la cifra de resolución en el programa mejora una foto?**

<details><summary>Respuesta</summary>

No si no hay más píxeles reales. La calidad depende de los píxeles disponibles para el tamaño impreso.

</details>

**6. ¿Cómo distingues un defecto de ejemplar de un error de diseño?**

<details><summary>Respuesta</summary>

Comparando con el archivo y con otro ejemplar. Si el archivo está bien y solo uno falla, apunta a fabricación; si se repite y corresponde al archivo, es diseño.

</details>

**7. ¿Por qué no rellenar páginas para tener lomo?**

<details><summary>Respuesta</summary>

Encarece, puede molestar al comprador y puede contravenir reglas de calidad. Es mejor renunciar al texto en el lomo.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Impresión bajo demanda | print on demand | Fabricación de cada ejemplar cuando se pide. |
| Tapa blanda | paperback | Libro con cubierta flexible pegada al lomo. |
| Formato de corte | trim size | Ancho y alto finales del libro. |
| Medianil | gutter | Margen interior, junto a la encuadernación. |
| Sangrado | bleed | Excedente impreso que se elimina al cortar. |
| Zona segura | safe area | Área donde el contenido no corre riesgo de corte. |
| Lomo | spine | Canto encuadernado cuyo ancho depende de páginas y papel. |
| Incrustación de fuentes | font embedding | Inclusión de las tipografías en el archivo. |
| Tolerancia | tolerance | Variación admitida en la fabricación. |

## Evidencia y criterio de aceptación

El artefacto es un archivo interior y uno de cubierta de un paperback con medidas calculadas y comprobadas, documentados en `medidas-paperback.md`.

Lista de verificación:

- Formato, papel y tinta elegidos con razones.
- Márgenes en espejo y medianil acorde a las páginas.
- Fuentes incrustadas e imágenes con resolución suficiente.
- Lomo y pliego calculados con operaciones visibles y fuente del factor.
- Sangrado, zona segura y espacio de código respetados.
- Especificaciones con fecha de consulta.
- Prueba o maqueta medida, con hallazgos y decisiones.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Medidas | A ojo | Calculadas | Contrastadas con plantilla oficial y medidas en objeto |
| Interior | Márgenes simétricos | En espejo y legible | Sin líneas sueltas y con páginas iniciales correctas |
| Cubierta | Solo portada | Pliego completo | Con holguras ante tolerancias |
| Prueba | Ninguna | Revisada | Registro que separa diseño, contenido y fabricación |

## Límites

La clase no enseña tipografía avanzada, preparación de color profesional ni encuadernaciones distintas de la tapa blanda pegada. Los formatos, grosores, mínimos, márgenes y costes son de cada proveedor y cambian: verificar vigencia. No cubre requisitos legales de la página de créditos o del depósito, que dependen del país; no es asesoría legal.

Las convenciones varían: la orientación del texto del lomo, el orden de las páginas preliminares o la posición del índice no son iguales en todas las tradiciones. En accesibilidad, el impreso admite decisiones que ayudan: cuerpo generoso, buen contraste, papel sin brillo y figuras que no dependan del color; una edición en letra grande necesita sus propias medidas y su propio identificador. Si usas inteligencia artificial para la imagen de cubierta, revisa derechos, resolución y obligación de declarar. Toda fotografía, ilustración y fuente necesita licencia para uso comercial impreso.

### ¿Puedo usar la misma cubierta en otra imprenta?

Normalmente no sin ajustarla: cambian el grosor del papel, el sangrado y las plantillas. Conserva el archivo editable por capas.

### ¿Se puede corregir después de publicar?

Suele poder cargarse un archivo nuevo, que pasa por revisión. Los ejemplares vendidos no cambian, y ciertos cambios, como el formato, pueden exigir una edición nueva con otro identificador.

## Fuentes

- Kindle Direct Publishing, ayuda oficial sobre libros de tapa blanda: tamaños de corte, márgenes, sangrado y cubierta. Qué respalda: requisitos y calculadora de esa plataforma (oficial; verificada: https://kdp.amazon.com/en_US/help/topic/GVBQ3CMEQW3W2VL6 , https://kdp.amazon.com/en_US/help/topic/G201953020 , https://kdp.amazon.com/en_US/help/topic/G201834340; consultada el 2026-12-25).
- IngramSpark, guía oficial de creación de archivos. Qué respalda: requisitos de interior y cubierta para su impresión bajo demanda (oficial; verificada: https://www.ingramspark.com/hubfs/downloads/file-creation-guide.pdf; consultada el 2026-12-25).
- Robert Bringhurst, *The Elements of Typographic Style*. Qué respalda: principios de caja, márgenes y lectura (ficha confirmada: https://lccn.loc.gov/2004053913; consultada el 2026-12-25; contenido no consultado).
- Jorge de Buen Unna, *Manual de diseño editorial*. Qué respalda: partes del libro, retícula y composición en español (ficha confirmada: https://trea.es/producto/manual-de-diseno-editorial/; consultada el 2026-12-25; contenido no consultado; 5.ª edición, 2020).
- ISO, familia de normas ISO 15930, PDF/X. Qué respalda: el intercambio de archivos para impresión (ficha confirmada: https://committee.iso.org/standard/55843.html , https://committee.iso.org/committee/52214/x/catalogue/p/1/u/0/w/0/d/0; consultada el 2026-12-25; contenido no consultado; las fichas respaldan la atribución general).
- Agencia Internacional del ISBN, manual del usuario. Qué respalda: identificador distinto por formato (oficial; verificada: https://www.isbn-international.org/sites/default/files/ISBN%20International%20Users%20Manual%20-%207th%20edition_absolutely_final.docx; consultada el 2026-12-25).

## Conexiones y siguiente paso

Esta clase toma el texto maestro de Kindle y ebook y lo lleva al objeto. Se conecta con Hardcover y POD, con Precio, impresión y regalías, con POD versus tirada y con Pruebas físicas y QA, donde la revisión del ejemplar se hace a fondo.

El siguiente paso es Hardcover y POD. Verás qué cambia cuando la cubierta deja de ser una cartulina plegada: otros formatos, otros márgenes, otras plantillas y un coste que obliga a preguntarse si tu lector pagará la diferencia. Lleva contigo `medidas-paperback.md`: compararás cifra por cifra.

---

<div align="center">

**[← Clase 24.03](../../24/03/README.md) · [📘 Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.05 →](../../24/05/README.md)**

[⏮ Bloque 23](../../../partes/23-premios-literarios-certamenes-internacionales-y-oportunidade.md) · [Bloque 25 ⏭](../../../partes/25-software-y-produccion-editorial.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
