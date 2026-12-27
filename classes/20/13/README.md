<div align="center">

# 📗 Clase 20.13 — Ilustraciones, figuras y permisos

**Bloque 20 · Construcción integral de un libro · clase 13 de 23**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 20.12](../../20/12/README.md) · [📘 Bloque 20](../../../partes/20-construccion-integral-de-un-libro.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 20.14 →](../../20/14/README.md)**

[⏮ Bloque 19](../../../partes/19-correccion-y-edicion-profesional.md) · [Bloque 21 ⏭](../../../partes/21-editorial-tradicional-y-cargos.md)

</div>

---

**Roles que más usan esta parte:** [Autor/a independiente (autopublicado)](../../../roles/autor-independiente.md) · [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Jefe/a de proyectos editoriales](../../../roles/jefe-proyectos-editoriales.md) · [Diseñador/a editorial y maquetador/a](../../../roles/disenador-editorial-maquetador.md) · [Ilustrador/a](../../../roles/ilustrador.md) · [Diseñador/a de cubiertas](../../../roles/disenador-cubiertas.md)

## Antes de empezar

Has definido la página y los estilos. Ahora entran los elementos que más problemas dan cuando se dejan para el final: fotografías, dibujos, mapas, gráficos, esquemas y reproducciones de documentos. Cada uno plantea tres preguntas a la vez: si aporta algo, si se imprimirá bien y si tienes derecho a usarlo. Las tres se responden por separado y una respuesta favorable en una no dice nada de las otras.

El caso conductor es inventado. Elena Duarte prepara una guía de paseos por un valle imaginario, con diez ilustraciones. Tiene fotos de su teléfono, un mapa que copió de una página web, un grabado antiguo que encontró escaneado, un dibujo que le hizo su sobrino, una foto de una amiga donde aparecen dos niños y tres imágenes descargadas de un buscador. En su carpeta se llaman «IMG_4411», «mapa bueno» y «sinnombre(3)». Quiere mandar la guía a imprenta el mes que viene.

Vas a producir `tabla-ilustraciones.md`: un registro con una fila por imagen que recoja función, origen, autoría, licencia o permiso, resolución en tamaño final, modo de color, pie, crédito, texto alternativo y estado.

Una advertencia desde el principio: lo relativo a derechos depende de la ley aplicable y del contrato o licencia concretos. Esta clase te enseña a documentar y a reconocer cuándo hay una duda; no es asesoría legal.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Decidir si una imagen cumple una función y descartar las que solo rellenan.
2. Calcular la resolución efectiva de una imagen para un tamaño de impresión dado.
3. Elegir formato de archivo y modo de color según el tipo de imagen y su destino.
4. Distinguir obra propia, encargo, licencia, permiso y dominio público, y saber qué documentar en cada caso.
5. Redactar numeración, pie, crédito, llamada en el texto y texto alternativo.
6. Llevar un registro que permita saber, meses después, de dónde salió cada imagen y con qué condiciones.

## Por qué importa

Una imagen mal resuelta se ve borrosa o con dientes de sierra en una tirada que ya está pagada. Una imagen sin derechos puede obligar a retirar ejemplares, pagar o rehacer la edición. Ambas cosas se descubren tarde si nadie las miró a tiempo, porque en la pantalla todo se ve bien y porque nadie pregunta por una foto mientras no haya un libro a la venta.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Función | La imagen explica, documenta, orienta o ambienta | Decide tamaño, lugar y si debe estar |
| Resolución | Píxeles repartidos en una medida física | Determina la nitidez impresa |
| Formato y color | Cómo se guardan los datos y los tonos | Evita pérdidas y sorpresas en imprenta |
| Derechos | Titular, licencia y alcance del uso | Evita infracciones y retiradas |
| Personas y bienes | Imagen y privacidad de quienes aparecen | Puede requerir consentimiento aparte |
| Pie y crédito | Identificar y atribuir | Informa al lector y cumple condiciones |

## La idea, paso a paso

### Para qué está la imagen

Antes de preocuparte por los píxeles, pregunta qué perdería el lector si la quitaras. Una ilustración puede **explicar** (un esquema de cómo se ata un nudo), **documentar** (la fotografía de una carta), **orientar** (un mapa) o **ambientar** (una viñeta al inicio de capítulo). Las cuatro son legítimas, pero tienen exigencias distintas. La que explica debe poder leerse con detalle y estar junto a la frase que la menciona. La que ambienta puede ser pequeña y repetirse.

Si no sabes decir cuál es su función, probablemente sobra. Cada imagen añade trabajo de permisos, de preparación y de maquetación, y a veces obliga a un papel mejor o a imprimir a color.

**Contraejemplo.** Elena quiere abrir cada paseo con una foto de flores tomada en otro lugar. Es bonita, pero el lector la tomará por una vista del recorrido. No solo no orienta: confunde.

### Imágenes de mapa de bits y vectoriales

Hay dos grandes familias de imágenes digitales. Las de **mapa de bits** son cuadrículas de puntos de color llamados píxeles: las fotografías y los escaneos. Tienen un número fijo de píxeles; al ampliarlas, cada uno ocupa más y aparecen la borrosidad o los escalones.

Las **vectoriales** describen formas mediante líneas y curvas calculables: logotipos, muchos gráficos, mapas dibujados en un programa de ilustración. Se amplían sin perder nitidez. Cuando puedas elegir, un mapa o un diagrama conviene en vector. Ten en cuenta que un archivo con extensión propia de vector puede contener dentro una foto pegada, que seguirá teniendo sus límites.

### Resolución efectiva

La **resolución** de impresión relaciona píxeles con medida. Se expresa habitualmente en **píxeles por pulgada** (ppp o ppi). Lo que importa no es la cifra que el archivo lleva anotada, sino la **resolución efectiva**: los píxeles que hay, divididos por las pulgadas que ocuparán en la página.

La cuenta es corta. Una pulgada son 25,4 milímetros. Si una foto tiene 2.400 píxeles de ancho y la vas a imprimir a 104 milímetros, ese ancho son unas 4,09 pulgadas, y 2.400 dividido por 4,09 da cerca de 586 ppp. Sobra. Si la imagen tiene 800 píxeles, da unos 195 ppp. Insuficiente para la referencia habitual.

Esa referencia, muy extendida en imprenta para fotografías, ronda los 300 ppp al tamaño final. Las ilustraciones de línea pura, en blanco y negro sin grises, suelen pedir bastante más, del orden de 600 a 1.200, porque los bordes duros delatan los escalones. Son valores orientativos; la imprenta que va a producir puede pedir otros.

De la fórmula sale su inversa, muy útil: el ancho máximo imprimible en pulgadas es el número de píxeles dividido por la resolución que necesitas. Con 2.400 píxeles y 300 ppp puedes llegar a 8 pulgadas, unos 203 milímetros.

Tres trampas frecuentes. Primera: cambiar en el programa la cifra de ppp sin añadir píxeles no mejora nada; solo cambia el tamaño teórico. Segunda: ampliar artificialmente una imagen pequeña inventa píxeles a partir de los vecinos, y aunque algunas herramientas lo disimulan bien, no recuperan información y pueden alterar detalles, algo serio en una imagen documental. Tercera: las imágenes enviadas por aplicaciones de mensajería suelen llegar reducidas; pide el original.

### Formatos de archivo

El **TIFF** conserva la imagen sin pérdida y admite CMYK; es un formato de trabajo tradicional para imprenta. El **JPEG** comprime descartando información: con calidad alta es aceptable para fotografías, pero cada vez que abres, modificas y guardas de nuevo puedes acumular deterioro, visible sobre todo en bordes y cielos. El **PNG** comprime sin pérdida y va bien para capturas y dibujos con zonas planas, aunque no está pensado para CMYK. Para vectores, **SVG**, **EPS** o **PDF** según el programa.

La regla práctica es guardar el original tal como llegó, trabajar sobre una copia y exportar a partir de ella. Convertir un JPEG a TIFF evita pérdidas futuras, pero no devuelve las pasadas.

### Color y grises

La pantalla compone el color sumando luz roja, verde y azul (**RGB**). La imprenta de color suele componerlo superponiendo tintas cian, magenta, amarilla y negra (**CMYK**). No todos los colores que una pantalla muestra pueden reproducirse con esas tintas, de modo que algunos azules, verdes o naranjas vivos se apagan. La conversión y sus pruebas se tratan en Pruebas de color y ploteado.

Si el interior es en blanco y negro, convierte las imágenes a grises de forma controlada, no automática. Dos colores muy distintos pueden tener la misma luminosidad y fundirse: la ruta roja y la ruta verde de un mapa se convierten en dos líneas idénticas. Cambia el trazo, continuo y discontinuo, o añade rótulos. Aclara además un poco las sombras si la prueba lo pide, porque el papel absorbe la tinta y oscurece el resultado, sobre todo en papeles sin estuco.

### Escanear bien a la primera

Muchas ilustraciones de un libro nacen en papel: dibujos, cartas, fotografías antiguas. El escaneo es el momento de decidir la calidad, porque repetirlo más tarde puede no ser posible si el original se devolvió a su dueño.

Calcula la resolución de escaneo a partir del tamaño final, no del original. Si una foto de 9 centímetros de ancho se imprimirá a 9 centímetros, escanear a 300 ppp basta en principio; si se ampliará al doble, necesitas 600. Una estampilla reproducida a toda página pide mucho más. Ante la duda, escanea con holgura: reducir es fácil y ampliar no.

Limpia el cristal, coloca el original derecho y guarda en un formato sin pérdida. Si el original es un impreso, puede aparecer **muaré**, un dibujo de ondas que surge al superponer la trama de puntos del impreso con la cuadrícula del escáner. Muchos programas de escaneo ofrecen un filtro para atenuarlo. No corrijas en exceso: en un documento, las manchas y dobleces pueden ser parte de la información. Si retocas, anótalo, y di en el pie que la imagen ha sido restaurada cuando el cambio afecte a lo que el lector puede concluir.

### Capturas de pantalla

Los manuales usan capturas y tienen un problema propio: sus dimensiones en píxeles son las de la pantalla, a menudo modestas para imprimirlas grandes. Una captura de 1.200 píxeles de ancho a 100 milímetros da unos 305 ppp; la misma a 180 milímetros baja a unos 170 y las letras pequeñas se deshacen.

Recorta a la zona de la que hablas en lugar de reducir toda la pantalla, porque así el texto de la captura queda legible. Guarda en formato sin pérdida y evita remuestrear. Revisa que no aparezcan nombres, correos, pestañas o notificaciones. Las interfaces de programas pueden estar protegidas y sus titulares suelen publicar condiciones de uso de capturas; consúltalas. Y recuerda que la interfaz cambiará: indica la versión en el pie o en una nota.

### Gráficos que no engañan

Un gráfico es una afirmación. Antes de cuidar su aspecto, comprueba los datos y su fuente, y anótala bajo la figura. Un eje de barras que no empieza en cero exagera las diferencias; un gráfico circular con muchas porciones no se puede comparar; unas cifras sin unidad no significan nada.

Redibuja los gráficos con la fuente y los grosores del libro en lugar de pegar la salida de una hoja de cálculo. Los rótulos deben quedar, al tamaño final, en un cuerpo comparable al de los pies. Las líneas muy finas pueden desaparecer al imprimir. Redibujar datos de otra publicación no borra las obligaciones de citar la fuente, y según el caso puede requerir permiso, especialmente si se copia el diseño o una selección original.

### Obras de arte y obras que salen en tus fotos

Fotografiar un cuadro, un mural, una escultura o la página de un libro ajeno no te convierte en titular de lo reproducido. Algunas leyes permiten fotografiar obras situadas de forma permanente en la vía pública y otras lo limitan o no lo contemplan. Las cubiertas de libros y los carteles también son obras. Si aparecen como asunto principal de tu imagen, trátalos como material ajeno y apúntalo en la fila.

### Color o blanco y negro: la decisión y su precio

Imprimir a color encarece, y en algunos sistemas de producción basta una página en color para que todo el interior se presupueste como color; en otros se puede limitar a determinados pliegos. Pregunta antes de diseñar. Si el presupuesto obliga al blanco y negro, decide qué imágenes pierden su función sin color y busca soluciones: un esquema en lugar de la foto, rótulos, tramas o una galería digital complementaria, teniendo presente que un enlace puede dejar de funcionar y que el libro debe entenderse sin él.

### De quién es una imagen

Aquí conviene separar ideas que se mezclan. El objeto y la obra son cosas distintas: poseer una foto en papel o un archivo descargado no te da derecho a publicarlo. Que algo esté en internet sin marca visible no lo libera. Y citar la fuente, por sí solo, no sustituye a un permiso.

**Obra propia.** La hiciste tú. Aun así puede haber terceros: personas retratadas, obras ajenas fotografiadas, lugares con normas de acceso.

**Obra de encargo o regalo.** El dibujo del sobrino o la foto de la amiga tienen autor, que no eres tú. Pide una autorización escrita que diga qué puedes hacer, dónde, durante cuánto tiempo y cómo se le acredita. Si es menor de edad, quien puede autorizar es su representante, según la ley aplicable. Haber pagado un encargo no significa necesariamente haber adquirido todos los derechos.

**Licencia abierta.** Las licencias Creative Commons son las más conocidas. **BY** exige atribución; **SA**, compartir las adaptaciones con la misma licencia; **NC** excluye usos comerciales; **ND** no permite distribuir adaptaciones. **CC0** es una renuncia a los derechos en la medida que la ley permita. Un libro que se vende es, en principio, un uso comercial. Lee la licencia concreta y su versión, guarda una captura con fecha y comprueba que quien la puso tenía derecho a hacerlo.

**Bancos de imágenes.** Sus condiciones varían mucho: tiradas máximas, uso en cubierta, uso en productos, atribución. «Gratis» no significa «para cualquier cosa».

**Dominio público.** Obras cuyo plazo de protección terminó o que nunca estuvieron protegidas. Los plazos dependen del país. Un grabado antiguo puede estar en dominio público y, sin embargo, la institución que te facilita la reproducción puede imponer condiciones de uso; si la fotografía de una obra genera o no derechos propios varía según la legislación.

**Excepciones como la cita.** Muchas leyes permiten ciertos usos sin permiso, con requisitos estrictos y distintos en cada país. Reproducir una imagen como simple ilustración rara vez encaja sin más. No des por hecho que se aplica: consúltalo.

![Cuatro cuadrantes que cruzan origen propio o ajeno con situación de derechos clara o dudosa y señalan la acción en cada caso](../../../assets/diagramas/clases/20-13-2.svg)

La matriz sirve como primer filtro. El cuadrante que más engaña es el de la imagen propia con dudas: se piensa que por haber apretado el botón todo está resuelto. El esquema no sustituye el análisis de cada licencia ni dice nada sobre el país donde publicas.

### Personas, lugares y marcas

Además del derecho de autor hay otros derechos. Una persona reconocible puede tener protegida su imagen y su intimidad, con especial cuidado si es menor. Que posara para una foto familiar no implica que aceptara aparecer en un libro a la venta. Pide consentimiento escrito y específico, o elige otra toma. Las matrículas, los nombres en un buzón o una pantalla encendida también son datos que conviene revisar.

Los mapas merecen atención aparte: la mayoría de los mapas en línea están protegidos y tienen condiciones de reutilización y atribución. Dibujar encima de una captura no la convierte en tuya. Puedes encargar un mapa propio, o usar datos abiertos respetando su licencia.

### Cómo pedir un permiso

Un correo de permiso útil es concreto. Identifica la imagen, explica el libro, indica tirada prevista, formatos, territorios, idiomas, lugar de la imagen (interior o cubierta), crédito propuesto y fecha en que necesitas respuesta. Pregunta si hay coste. El silencio no es un sí. Guarda la respuesta junto al registro. Los textos de solicitud no se envían solos: léelos y envíalos tú.

### Número, pie, crédito y llamada

La **numeración** permite referirse a cada figura sin ambigüedad, sobre todo si no cae junto a su mención. Puede ser corrida en todo el libro o por capítulo (3.1, 3.2). Las tablas suelen numerarse aparte. En un libro de narrativa con viñetas decorativas no hace falta numerar.

El **pie** dice qué estamos viendo y por qué. «Puente» no basta; «Puente de madera donde empieza la subida; el paso se cierra con lluvia» orienta. El pie no debe repetir el párrafo vecino.

El **crédito** atribuye: autor, fuente y licencia cuando corresponda, en el pie o en una lista de créditos, según lo que la licencia o el permiso exijan. La **llamada** es la remisión en el texto: «(figura 2.3)». No escribas «la imagen de abajo», porque al maquetar puede quedar arriba o en otra página.

El **texto alternativo** es una descripción para quien no ve la imagen y aparece en los formatos digitales preparados para ello. Describe la información que la imagen transmite, no su estética. Las puramente decorativas se marcan como tales para que el lector de pantalla las salte.

### Colocación en la página

Coloca cada imagen lo más cerca posible después de su primera mención, a un tamaño que se integre en la retícula: el ancho de la mancha, media mancha o la columna lateral, con un alto que ocupe líneas enteras. Las imágenes que llegan hasta el borde de la página necesitan **sangrado**, una franja adicional que se cortará, habitualmente de unos tres milímetros; confirma la cifra con quien imprime. No dejes elementos importantes cerca del corte ni cruzando el lomo.

![Secuencia de seis pasos que sigue una ilustración: decidir su función, localizar origen, comprobar derechos, verificar calidad, preparar el archivo y colocarla con pie y crédito](../../../assets/diagramas/clases/20-13-1.svg)

El recorrido muestra que los derechos se comprueban antes de preparar el archivo: no tiene sentido retocar durante una hora una imagen que no podrás usar. Deja de ser lineal cuando un permiso tarda; en ese caso se maqueta con la imagen marcada como provisional y con una alternativa prevista.

### Cuando la imagen y el texto se contradicen

Hay un control que no es técnico ni jurídico y que se olvida: comprobar que lo que se ve coincide con lo que se dice. El texto habla de una puerta verde y la foto, en grises, no permite saberlo; el párrafo cuenta tres arcos y el dibujo muestra cuatro; el mapa sitúa la fuente al norte y la descripción al sur. Los lectores encuentran estas discrepancias con facilidad y, a partir de ellas, dudan de todo lo demás.

Haz una pasada dedicada solo a esto. Lee cada llamada, mira la figura y comprueba nombres, cantidades, orientación y fechas. Revisa también que ninguna imagen se haya volteado en espejo para que «mire hacia dentro» de la página: invierte rótulos, manos y lugares, y en una imagen documental falsea lo que muestra. Si el recorte elimina algo que el texto menciona, cambia el recorte o el texto.

El mismo control vale para el orden. Al mover un capítulo, la numeración automática se actualiza, pero un pie que dice «el mismo puente, visto desde abajo» puede quedar antes de la foto a la que se refiere. Los pies y las llamadas deben entenderse solos.

### Nombres y carpetas

Usa nombres que ordenen: `fig-03-puente-madera.tif`. Sin espacios ni caracteres raros. Mantén tres carpetas: originales sin tocar, preparadas y permisos. Un cambio de imagen se anota en el registro. Parece burocracia hasta el día en que la imprenta pide reemplazar una y hay cuatro versiones del mismo puente.

### Imágenes generadas con IA

Si usas imágenes producidas por un sistema de IA, decláralo. Las condiciones de uso dependen del servicio, la protección que puedan tener varía según la jurisdicción y está en evolución, y algunas plataformas de publicación piden informar; verifica la política vigente. No presentes como documental una imagen generada: un paisaje inventado en una guía puede llevar a alguien a buscar un sendero que no existe.

## Ejemplo guiado

Sigamos el registro ficticio de Elena.

### Paso 1: función

Revisa las diez. Retira dos fotos de flores que no corresponden al valle. Quedan ocho: cinco fotos, un mapa, un grabado y un dibujo.

### Paso 2: origen y derechos

El mapa copiado de una web no tiene permiso. Decide encargar un mapa esquemático propio a una ilustradora, con un acuerdo escrito que incluya el uso en papel y digital. El grabado procede de un escaneo sin procedencia; Elena busca la misma obra en una biblioteca que publica sus condiciones de reutilización, las guarda con fecha y sustituye el archivo. Para el dibujo del sobrino, menor de edad, redacta una autorización que firma su madre. La foto de la amiga con dos niños se descarta: no tiene consentimiento de las familias y hay una toma del mismo lugar sin personas.

Las tres imágenes del buscador habían sido sustituidas o retiradas. Ninguna llega a la versión final sin una fila completa.

### Paso 3: calidad

La foto del puente mide 4.032 píxeles de ancho; a 104 milímetros da cerca de 985 ppp, sobra. La del mirador, recibida por mensajería, mide 1.000 píxeles: a ese ancho da unos 244 ppp. Elena pide el original y recibe uno de 4.000.

### Paso 4: grises

El interior va en blanco y negro. El mapa encargado distinguía las rutas por color; pide a la ilustradora trazos continuo, discontinuo y de puntos, con una leyenda.

### Paso 5: la fila

| Campo | Contenido |
| --- | --- |
| Figura | 2 |
| Archivo | fig-02-puente-madera.tif |
| Función | Documentar el inicio de la subida |
| Autoría y derechos | Foto propia; sin personas ni marcas |
| Resolución a 104 mm | Unos 985 ppp |
| Pie | Puente de madera donde empieza la subida; con lluvia se cierra |
| Crédito | Fotografía de la autora |
| Texto alternativo | Puente estrecho de tablas con barandilla en un solo lado, sobre un arroyo |
| Estado | Lista |

### Antes y después

Antes, «mapa bueno» e «IMG_4411», sin saber de dónde salían. Después, ocho filas, cada una con una respuesta a la pregunta «¿puedo y podré demostrarlo?», y dos pendientes señalados: la confirmación de sangrado de la imprenta y la entrega del mapa.

### Segundo caso: una memoria familiar

Bruno Salas, personaje inventado, prepara un libro de memorias con fotografías de un álbum heredado. Cree que, por ser suyas las copias, no tiene nada que comprobar.

Al abrir las filas aparecen tres situaciones distintas. Una foto de estudio lleva al dorso el sello de un fotógrafo: hay que averiguar si sus derechos siguen vigentes según la ley aplicable y quién los tiene. Varias instantáneas las tomaron parientes que han muerto, de modo que puede haber herederos con derechos además de Bruno. Y una muestra a una persona viva en una habitación de hospital: aunque la foto sea antigua, publicarla puede afectar a su intimidad.

Bruno consulta a sus primos, escribe a la persona retratada, que prefiere que no salga, y la sustituye por una imagen del edificio. Anota en la fila del retrato de estudio lo que sabe y lo que no, y pide orientación profesional antes de incluirlo. La lección es que la antigüedad y la posesión reducen ciertas dudas solo cuando alguien las ha comprobado.

En lo técnico, las copias miden 6 por 9 centímetros y Bruno quiere dos a página completa, con unos 100 milímetros de ancho. La ampliación es de casi 1,7 veces, así que escanea a 600 ppp y conserva el archivo sin compresión con pérdida.

### Preguntas frecuentes sobre el registro

**¿Necesito una fila para cada viñeta decorativa repetida?** Basta una, indicando dónde se repite, siempre que sea el mismo archivo y la misma licencia.

**¿Qué pasa si hago una segunda edición o un libro digital?** Revisa cada permiso: puede limitar tirada, formato, idioma, territorio o plazo. Una autorización para imprimir un número de ejemplares no cubre por sí sola la versión electrónica.

**¿Sirve un permiso dado de palabra?** Puede tener algún valor según el lugar, pero es difícil de probar. Pide que te lo confirmen por escrito.

**¿Puedo modificar una imagen con licencia abierta?** Depende de la licencia. Recortar, virar o combinar puede considerarse adaptación. Lee las condiciones e indica los cambios cuando la licencia lo exija.

### Ejercicio de lectura: interrogar una imagen

Antes de pasar a la práctica, toma una sola imagen de tu proyecto y respóndele en voz alta cinco preguntas. ¿Qué verá en ella alguien que no estuvo allí? ¿Qué parte es la que importa y ocupa suficiente espacio? ¿Qué detalle podría identificar a una persona o un domicilio? ¿Qué pasaría si se imprimiera algo más oscura? ¿Quién podría decir, con razón, que no autorizó su uso?

Las respuestas suelen cambiar el plan. Una foto que te parecía imprescindible resulta ser un recuerdo personal que solo tú entiendes; otra que ibas a poner pequeña contiene el único detalle que explica el párrafo. Mirar así lleva dos minutos por imagen y evita buena parte de las sustituciones de última hora, que son las más caras porque obligan a recomponer páginas ya revisadas.

## Práctica

**Materiales:** entre seis y diez imágenes de tu proyecto, un programa que muestre las dimensiones en píxeles, una hoja de cálculo o un archivo de texto. **Tiempo estimado:** dos horas.

1. **Función (15 minutos).** Escribe para cada imagen una frase con lo que aporta. Elimina las que no la tengan.
2. **Origen (25 minutos).** Anota de dónde salió cada archivo y quién la creó. Marca las que no puedas rastrear.
3. **Derechos (30 minutos).** Para cada ajena, localiza y guarda la licencia o redacta la solicitud de permiso, sin enviarla hasta revisarla.
4. **Calidad (20 minutos).** Calcula la resolución efectiva al tamaño previsto.
5. **Preparación (20 minutos).** Copia, renombra, convierte a grises si corresponde y revisa a tamaño real impreso.
6. **Textos (20 minutos).** Redacta pie, crédito, llamada y texto alternativo.

Entrega `tabla-ilustraciones.md` y, si tienes pendientes, `solicitudes-permiso.md`. No pongas en el registro datos personales que no sean necesarios, y guarda los consentimientos en un lugar privado, fuera de cualquier repositorio público.

## Ejercicios

### Ejercicio 1: resolución

Una imagen de 1.500 por 1.000 píxeles se imprimirá a 120 milímetros de ancho. Calcula la resolución efectiva.

**Criterio de aceptación:** conversión a pulgadas y división escritas.

**Solución comentada:** 120 entre 25,4 son 4,72 pulgadas; 1.500 entre 4,72 da unos 318 ppp. Cumple la referencia habitual para fotografía.

### Ejercicio 2: tamaño máximo

Indica el ancho máximo a 300 ppp de una imagen de 900 píxeles.

**Criterio de aceptación:** respuesta en milímetros.

**Pista:** 900 entre 300 son 3 pulgadas, unos 76 milímetros.

### Ejercicio 3: licencias

Tienes una foto con licencia que exige atribución y excluye el uso comercial. ¿Puedes ponerla en un libro que venderás?

**Criterio de aceptación:** respuesta razonada con una alternativa.

**Solución comentada:** en principio no; la atribución no elimina la restricción. Puedes pedir permiso específico al titular o elegir otra imagen.

### Ejercicio 4: pies

Reescribe tres pies pobres, como «Vista», «Mi abuelo» y «Gráfico 1».

**Criterio de aceptación:** cada pie dice qué se ve y por qué está, sin repetir el texto vecino.

**Pista:** añade lugar, momento o la conclusión que el gráfico permite.

### Ejercicio 5: texto alternativo

Describe un mapa con tres rutas para alguien que no lo ve.

**Criterio de aceptación:** se entiende de dónde a dónde va cada ruta.

**Solución comentada:** «Mapa esquemático: desde la plaza salen tres rutas; la corta bordea el arroyo hasta el puente, la media sube al mirador y la larga enlaza ambos por la loma». Si es muy complejo, la descripción completa puede ir en el texto.

### Ejercicio 6: auditoría

Entrega tu registro a otra persona y pídele que elija dos filas y compruebe las pruebas.

**Criterio de aceptación:** localiza la licencia o permiso sin preguntarte.

**Pista:** si tiene que preguntar, falta un enlace o un nombre de archivo en la fila.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Foto borrosa en imprenta | Pocos píxeles para el tamaño | Calcular antes, pedir original o reducir |
| Cambiar ppp no mejora nada | Se confunde la etiqueta con los píxeles | Contar píxeles y medida final |
| Rutas indistinguibles en grises | Se distinguían solo por color | Usar trazo, forma o rótulos |
| Reclamación por una imagen | Se tomó de internet sin permiso | Registrar origen y retirar lo dudoso |
| No se sabe de dónde salió | Falta de registro y nombres | Fila por imagen desde que entra |
| «La figura de abajo» no está abajo | Llamada por posición | Llamar por número |
| Borde blanco en imagen a sangre | Falta de sangrado | Ampliar la imagen más allá del corte |

El error de mayores consecuencias es asumir que encontrar equivale a poder usar. El más frecuente, descubrir la baja resolución cuando la maqueta ya está hecha. Ambos se previenen con el mismo gesto: abrir la fila en el momento en que la imagen entra en tu carpeta.

## Autoevaluación

1. ¿Qué es la resolución efectiva?

<details><summary>Respuesta</summary>

Los píxeles de la imagen divididos por la medida física en pulgadas a la que se imprimirá.

</details>

2. ¿Por qué conviene un mapa en formato vectorial?

<details><summary>Respuesta</summary>

Porque líneas y rótulos se mantienen nítidos a cualquier tamaño y se pueden editar.

</details>

3. ¿Citar la fuente basta para usar una imagen ajena?

<details><summary>Respuesta</summary>

En general no. Hace falta licencia, permiso o que se aplique una excepción legal; atribuir es una condición frecuente, no una autorización.

</details>

4. ¿Qué significan NC y ND?

<details><summary>Respuesta</summary>

NC excluye el uso comercial; ND no permite distribuir obras adaptadas.

</details>

5. ¿Una foto tuya está siempre libre de problemas?

<details><summary>Respuesta</summary>

No. Pueden aparecer personas, menores, obras ajenas o lugares con condiciones.

</details>

6. ¿Qué pasa al pasar a grises un gráfico de colores?

<details><summary>Respuesta</summary>

Colores de luminosidad parecida se confunden; hay que diferenciar con trazos, tramas o rótulos y probarlo impreso.

</details>

7. ¿Para qué sirve el texto alternativo?

<details><summary>Respuesta</summary>

Para que quien usa lector de pantalla reciba la información de la imagen en formatos digitales accesibles.

</details>

8. ¿Qué haces si un permiso no llega?

<details><summary>Respuesta</summary>

No publicas la imagen; el silencio no autoriza. Usas la alternativa prevista.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Mapa de bits | raster image | Imagen formada por una cuadrícula de píxeles |
| Vectorial | vector graphic | Imagen descrita mediante formas calculables |
| Resolución efectiva | effective resolution | Píxeles por pulgada al tamaño de impresión |
| Sangrado | bleed | Franja extra que se corta para que el color llegue al borde |
| Licencia | licence | Autorización de uso con condiciones |
| Dominio público | public domain | Situación de una obra sin derechos patrimoniales vigentes |
| Atribución | attribution | Reconocimiento de autoría y fuente |
| Pie de figura | caption | Texto que acompaña y explica la imagen |
| Texto alternativo | alt text | Descripción para quien no percibe la imagen |
| Permiso | clearance | Autorización específica del titular |

## Evidencia y criterio de aceptación

**Artefacto:** `tabla-ilustraciones.md` con todas las imágenes del proyecto.

Lista de verificación:

- Cada imagen tiene función declarada.
- Consta origen, autoría y licencia o permiso, con la prueba localizable.
- La resolución efectiva está calculada al tamaño final.
- Hay pie, crédito cuando corresponde, llamada y texto alternativo o marca de decorativa.
- Las imágenes con personas tienen consentimiento o se descartaron.
- Los pendientes tienen responsable, fecha y alternativa.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Sin origen o con imágenes dudosas dadas por buenas |
| Suficiente | Registro completo con calidad y derechos comprobados |
| Sólido | Además, pruebas impresas, alternativas previstas y textos alternativos útiles |

## Límites

La clase no enseña retoque fotográfico ni ilustración, y no resuelve casos jurídicos. Las leyes de derecho de autor, imagen y datos personales difieren entre países y cambian; ante un libro con riesgo, consulta a un profesional. Las condiciones de bancos de imágenes, plataformas e imprentas cambian: verifica su vigencia y anota la fecha de consulta.

### Accesibilidad

El texto alternativo y el uso de señales distintas del color son parte del trabajo desde el principio. Añadirlos al final obliga a reconstruir de memoria qué pretendía mostrar cada imagen.

### Uso de IA

Un asistente puede proponer borradores de pies o textos alternativos; revísalos mirando la imagen, porque puede describir cosas que no están. Las imágenes generadas se declaran. No subas a un servicio externo fotos de personas sin autorización.

### Ética

Tener permiso no resuelve todo. Retratar a alguien en una situación vulnerable, o ilustrar un problema social con caras identificables, puede causar daño aunque sea lícito.

## Fuentes

- Creative Commons, textos de las licencias CC y de CC0. Qué respalda: condiciones BY, SA, NC, ND y renuncia de CC0. (oficial; verificada: https://creativecommons.org/cc-licenses/; consultada el 2026-12-25)
- Organización Mundial de la Propiedad Intelectual (OMPI), *Convenio de Berna para la Protección de las Obras Literarias y Artísticas*. Qué respalda: protección de obras sin formalidades y marco internacional. (oficial; verificada: https://www.wipo.int/treaties/en/ip/berne/summary_berne.html; consultada el 2026-12-25)
- W3C, *Web Content Accessibility Guidelines (WCAG)*. Qué respalda: texto alternativo y uso del color. (oficial; verificada: https://www.w3.org/TR/WCAG22/; consultada el 2026-12-25)
- Michael Freeman, *The Photographer's Eye*. Qué respalda: lectura y composición de imágenes. (ficha confirmada: https://d-nb.info/1226170471; consultada el 2026-12-25; contenido no consultado)
- The University of Chicago Press, *The Chicago Manual of Style*. Qué respalda: pies, créditos, numeración y permisos de ilustraciones. (verificada: https://www.chicagomanualofstyle.org/book/ed18/frontmatter/toc.html; consultada el 2026-12-25)
- José Martínez de Sousa, *Manual de edición y autoedición*. Qué respalda: tratamiento editorial de ilustraciones. (ficha confirmada: https://www.goodreads.com/book/show/2998903; consultada el 2026-12-25; contenido no consultado)

## Conexiones y siguiente paso

El registro que has creado alimentará el Dossier de producción y la Lista de verificación final antes de publicar. Los derechos se estudian con más detalle en la parte dedicada a Propiedad intelectual y derechos. La preparación de color continúa en Pruebas de color y ploteado, y la comprobación técnica, en Originales para imprenta: PDF/X.

Hay una imagen que todavía no has tratado y que es la primera que verá tu lector. La siguiente clase, Diseño de cubierta, se ocupa de ella.

---

<div align="center">

**[← Clase 20.12](../../20/12/README.md) · [📘 Bloque 20](../../../partes/20-construccion-integral-de-un-libro.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 20.14 →](../../20/14/README.md)**

[⏮ Bloque 19](../../../partes/19-correccion-y-edicion-profesional.md) · [Bloque 21 ⏭](../../../partes/21-editorial-tradicional-y-cargos.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
