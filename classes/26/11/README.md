<div align="center">

# 📗 Clase 26.11 — Texto alternativo y descripciones de imágenes

**Bloque 26 · Digital publishing, EPUB y accesibilidad · clase 11 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 26.10](../../26/10/README.md) · [📘 Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.12 →](../../26/12/README.md)**

[⏮ Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [Bloque 27 ⏭](../../../partes/27-metadatos-identificadores-y-descubribilidad.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md) · [Especialista en accesibilidad editorial](../../../roles/especialista-accesibilidad.md) · [Especialista en metadatos e ONIX](../../../roles/especialista-metadatos-onix.md) · [Archivista y especialista en preservación digital](../../../roles/archivista-preservacion-digital.md)

## Antes de empezar

En las clases anteriores aparecieron varias veces las imágenes: al incluirlas en el EPUB, al etiquetar un PDF y al revisar un libro contra las pautas. En todas se repetía la misma instrucción: que tengan texto alternativo. Es fácil de enunciar y difícil de hacer bien. Escribir «imagen», «foto» o el nombre del archivo satisface a una máquina y no dice nada a una persona.

El caso es inventado. Teresa Quiroga escribe un libro de divulgación sobre el agua en la ciudad, con un mapa de la red de alcantarillado, tres gráficos, fotografías antiguas, dibujos de herramientas, una infografía del ciclo del agua y algunas viñetas de adorno. Su editor, Samuel Ortiz, le pide «los alt» antes de maquetar. Teresa responde en una tarde con frases como «mapa», «gráfico de consumo» y «foto histórica». Samuel tiene que explicarle por qué eso no sirve y cómo se piensa una descripción.

Vas a producir `descripciones.md`: diez imágenes de distinto tipo, cada una con su clasificación, su descripción breve, su descripción larga si la necesita y una frase que justifique las decisiones. Puedes usar imágenes propias o de licencia que lo permita.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Clasificar una imagen como decorativa, informativa, funcional, de texto o compleja según su papel en el contexto.
2. Escribir alternativas breves que cumplan el mismo propósito que la imagen.
3. Construir descripciones largas para gráficos, mapas y diagramas con estructura y datos.
4. Evitar repetir pie y texto cercano, completando solo lo que falta.
5. Decidir cuánto decir sobre personas, arte y contenido sensible sin inventar.
6. Comprobar tus descripciones con una prueba de uso, no solo de presencia.

## Por qué importa

Quien no ve una imagen necesita obtener de otro modo lo que la imagen aporta. No es un añadido amable: en un libro de texto, un gráfico sin descripción puede hacer imposible responder el ejercicio; en un manual, un dibujo sin descripción puede impedir montar la pieza. Las pautas de accesibilidad lo recogen como criterio de nivel A, es decir, de los más básicos.

El beneficio va más allá de la ceguera. Una descripción aparece cuando la imagen no carga, ayuda a quien usa lectura en voz alta mientras cocina o viaja, facilita la búsqueda y obliga al autor a preguntarse para qué puso la imagen. A veces la respuesta es «para nada», y el libro mejora sin ella.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Propósito | La alternativa sustituye la función, no los píxeles | Evita descripciones literales inútiles |
| Contexto | El mismo objeto informa cosas distintas según el libro | No hay alternativa válida para todos los usos |
| Decorativas | Se ocultan con alternativa vacía | Evita ruido que cansa y confunde |
| Complejas | Breve más larga, con datos consultables | Un gráfico no cabe en una frase |
| Coherencia | La descripción no contradice pie ni texto | Dos versiones distintas hacen dudar de ambas |
| Veracidad | Solo se describe lo que se ve o se sabe | Inventar información engaña a quien no puede comprobar |

## La idea, paso a paso

### Qué es el texto alternativo

El **texto alternativo** es un texto asociado a una imagen que cumple su propósito cuando la imagen no se puede percibir. En los documentos web y en el EPUB se escribe en el atributo de alternativa del elemento de imagen; en procesadores y maquetadores hay un campo específico; en el PDF se guarda en la etiqueta de la figura. La persona que usa un lector de pantalla suele oír que hay una imagen y a continuación ese texto.

La palabra importante es propósito. La alternativa no es una descripción fotográfica exhaustiva ni el título de la imagen: es lo que pondrías en su lugar si no pudieras incluirla. Imagina que lees el libro en voz alta a alguien por teléfono y llegas a la imagen. ¿Qué dirías para que no se pierda nada de lo que el texto necesita? Eso es.

### Las categorías y sus reglas

La guía de imágenes del consorcio web distingue varios tipos que sirven como mapa. **Informativas**: fotografías o ilustraciones que transmiten algo; necesitan al menos una descripción breve de la información esencial. **Decorativas**: solo adornan; llevan alternativa vacía, que indica al programa que las salte. **Funcionales**: actúan como enlace o botón; se describe la acción, no el dibujo. **De texto**: imágenes que contienen palabras; se evitan salvo logotipos y, si existen, la alternativa las reproduce. **Complejas**: gráficos y diagramas; se ofrece un equivalente completo en texto. **Grupos**: varias imágenes que transmiten una sola idea; una lleva la descripción del conjunto y las otras se ocultan.

La categoría no está en la imagen. La pone el uso. Una fotografía de una hoja enferma es informativa en un manual de cultivo y decorativa como fondo de una portadilla. Un icono de lupa es funcional si abre la búsqueda y decorativo si acompaña la palabra «buscar».

![Secuencia de cinco preguntas para clasificar una imagen: si aporta algo, si tiene función, si contiene texto, si es compleja y qué dice ya el texto cercano](../../../assets/diagramas/clases/26-11-1.svg)

La secuencia de preguntas va desde la más barata a la más exigente, y la última, sobre el entorno, se aplica en todos los casos. Sostiene que la mayoría de las decisiones se toman antes de escribir una palabra. No sirve como árbol cerrado: hay imágenes que cumplen dos papeles, como un botón que además muestra una portada, y entonces debe comunicarse la acción y, si importa, la identidad de lo que se muestra.

### Decorativa: el valor de callar

Marcar una imagen como decorativa es una decisión, no un olvido. En un archivo web o EPUB, la forma habitual es una alternativa vacía, escrita como comillas sin nada dentro; en un PDF, marcar el objeto como artefacto. Si en cambio se omite el atributo por completo, muchos lectores anuncian el nombre del archivo, y la persona oye algo como «guion bajo cero siete punto jota pe ge».

¿Cuándo es decorativa? Cuando quitarla no quita información, ni instrucción, ni tono que el lector necesite. Las orlas, separadores, texturas y viñetas repetidas suelen serlo. Una ilustración de ambiente en una novela puede no serlo: si fija el aspecto de un lugar que el texto no describe, aporta algo. Ante la duda razonable, una descripción corta es preferible a un silencio que oculta contenido; pero no conviertas cada adorno en un párrafo.

**Contraejemplo.** Teresa describe la viñeta de gota de agua que encabeza cada capítulo: «Pequeña gota azul con brillo en la parte superior que simboliza la vida». Quien escucha oye esto doce veces. Es decorativa: alternativa vacía.

### Informativa: decir lo que importa

Para una imagen informativa, escribe lo esencial en una o dos frases, empezando por lo más importante. No anuncies «imagen de», porque el lector de pantalla ya dice que es una imagen; sí conviene indicar el tipo cuando cambia el sentido, como «dibujo técnico», «mapa» o «fotografía de 1912».

Compara estas tres alternativas para un dibujo de una llave de paso cortada por la mitad. «Llave». «Dibujo de una llave de paso con varias partes de colores». «Llave de paso en corte: al girar la manilla, un disco interior se coloca de través y detiene el flujo». La primera no informa, la segunda describe el aspecto, la tercera transmite lo que la imagen enseña: el mecanismo.

La longitud depende del propósito. No hay un número mágico de caracteres, aunque la alternativa breve conviene que sea breve porque muchos programas la leen de una vez, sin poder detenerse ni navegar dentro de ella. Si necesitas más de un par de frases, es señal de que hace falta una descripción larga aparte.

### El contexto decide

Una fotografía de un puente antiguo dice cosas distintas en tres libros. En una guía de viaje interesa reconocerlo y saber que se cruza a pie. En un manual de restauración, el tipo de arco y las grietas visibles en el apoyo izquierdo. En una novela ilustrada, la niebla y la soledad que prolongan el capítulo. La misma imagen, tres alternativas legítimas, y ninguna sirve en los otros dos libros.

![Comparación de la descripción de una misma fotografía de un puente según aparezca en una guía de viaje, un manual de ingeniería o una novela ilustrada](../../../assets/diagramas/clases/26-11-2.svg)

La comparación muestra que el objeto fotografiado no basta para escribir: hay que saber qué libro es y qué hace la imagen en esa página. La conclusión práctica es que las descripciones las escriben mejor quienes conocen el texto, o al menos con el texto delante, y que reutilizarlas entre libros exige revisarlas. No significa que la descripción pueda inventar lo que el contexto desearía ver: el puente sin niebla no se vuelve brumoso porque la novela lo pida.

### No repetir el pie ni el párrafo

El **pie de figura** y la alternativa hacen trabajos distintos. El pie lo ven y oyen todos: identifica, atribuye, comenta. La alternativa sustituye a la imagen. Si el pie dice «Figura 3. Consumo de agua por barrio en 2024», la alternativa no debe repetirlo; debe decir lo que muestran las barras. Si el párrafo anterior ya enumera los valores, la alternativa puede remitir: «gráfico de barras con los datos del párrafo anterior; el barrio norte duplica al centro».

Cuidado con la trampa contraria: fiarse del pie y dejar la alternativa vacía. Un pie como «La antigua casa de bombas» no permite imaginar lo que la fotografía enseña. Y si la imagen queda oculta, la persona oye un pie que habla de algo que no puede recibir.

### Imágenes de texto

Un cartel, una captura de pantalla, una cita compuesta como diseño: cuando las palabras están dentro de la imagen, no existen para los programas. La regla es evitarlas y usar texto real con estilo. Cuando son inevitables, como en un documento histórico reproducido, la alternativa o un bloque contiguo transcribe el contenido. En un manuscrito fotografiado, transcribe respetando su ortografía y señala las partes ilegibles con una marca acordada, sin adivinarlas.

Para una captura de pantalla de un programa, no transcribas todos los menús: transcribe lo que el texto quiere que veas, por ejemplo «ventana de exportación con la casilla de crear PDF etiquetado marcada».

### Complejas: gráficos, mapas, diagramas e infografías

Un gráfico es un argumento hecho imagen. Describirlo bien es describir el argumento y permitir consultar los datos. El patrón que funciona tiene tres niveles: qué es, qué muestra y con qué datos. La alternativa breve cubre los dos primeros; la descripción larga, los tres.

Para un gráfico de líneas de ejemplo, ficticio: breve, «Gráfico de líneas del consumo mensual en dos barrios durante un año; el barrio norte consume más todos los meses y la diferencia crece en verano». Larga: un párrafo que indique ejes y unidades, seguido de una tabla con los doce valores de cada barrio. No menciones que la línea es roja salvo que el texto se refiera a «la línea roja»; en ese caso, di ambas cosas: «la línea roja, barrio norte».

Los **mapas** exigen pensar qué relación importa. Si es la ruta, descríbela como recorrido, en orden. Si es la distribución, agrupa por zonas. Si es una ubicación, di dónde está respecto de referencias comunes. Un mapa de alcantarillado completo no se narra calle por calle: se dice la idea y se ofrece, si hace falta, una lista de los colectores principales y lo que recogen.

Los **diagramas de flujo** se vuelven listas ordenadas con sus bifurcaciones: «Si el agua supera el nivel, se abre el aliviadero; si no, sigue a la planta». Los **ciclos** se narran empezando por un punto y diciendo que vuelve a él. Las **infografías** se descomponen en secciones con encabezado, para que la persona pueda saltar entre ellas.

![Tres niveles para describir un gráfico, desde la identificación y la tendencia principal hasta los datos completos en tabla](../../../assets/diagramas/clases/26-11-3.svg)

Las tres capas muestran que se puede dar mucho sin obligar a escucharlo todo. Sostienen una decisión de diseño: la alternativa da el mensaje y la descripción larga permite profundizar. Deja de valer en gráficos cuyo interés es la distribución completa de cientos de puntos: ahí una tabla íntegra puede ser inmanejable y conviene resumir patrones y ofrecer los datos en un archivo aparte.

### Dónde colocar la descripción larga

Hay varias opciones. En el cuerpo, como texto visible que acompaña a la figura: beneficia a todos y es la más robusta. En una sección al final del capítulo o del libro, con enlace de ida y vuelta: despeja la página. En un desplegable de tipo resumen y detalle: compacto, aunque su soporte en aplicaciones de lectura varía y hay que probarlo. Existen mecanismos de referencia desde la imagen hacia un texto largo, con soporte desigual; no confíes en ellos sin probar.

En el PDF, la opción más fiable suele ser texto visible o un apéndice con enlaces. Sea cual sea, menciona en la alternativa breve que hay descripción extensa y dónde.

### Fórmulas y notación

Las ecuaciones como imagen son un caso difícil. En un EPUB se prefiere marcarlas con el lenguaje de marcado matemático, que permite a algunos programas navegarlas, pero el soporte varía según lector. Si quedan como imagen, la alternativa las verbaliza sin ambigüedad: «fracción cuyo numerador es a más b y cuyo denominador es c», no «a más b entre c», que puede leerse de dos maneras. Con partituras y química el problema es parecido y puede exigir ayuda especializada.

### Personas, identidad y contenido sensible

Cuando hay personas, describe lo que es pertinente para el propósito. Si el libro dice quiénes son y tienes permiso, nómbralas. Si no, no adivines identidad, nacionalidad, edad exacta, orientación ni estado de salud a partir del aspecto. «Una mujer mayor con delantal sostiene una palangana» describe; «una humilde abuela triste» interpreta. Los rasgos físicos como color de piel se mencionan cuando importan para el contenido, por ejemplo en un libro sobre representación en la prensa, y de forma coherente para todas las personas, no solo para algunas.

Las imágenes duras, de violencia o enfermedad, se describen con la misma honestidad que las demás, avisando cuando el libro lo haga con los lectores que ven. No suavices hasta ocultar ni añadas crudeza que la imagen no tiene.

### Arte e ilustración

Una obra de arte admite dos necesidades: saber qué hay y tener una experiencia de ella. La alternativa puede dar la primera, y el cuerpo del libro la segunda. Describe composición, figuras, luz y color cuando el texto habla de ellos. Evita presentar tu interpretación como hecho: «la figura mira al suelo» es observable; «la figura se arrepiente» es lectura, y si la incluyes atribúyela.

En álbumes y cómics, la imagen cuenta parte de la historia. La descripción debe entregar esa parte en el ritmo del relato, con escenas, no con inventarios. Es casi un trabajo de adaptación y conviene que participe el autor o el ilustrador.

### Proceso editorial: quién escribe y cuándo

Las descripciones escritas al final, con prisa, por quien no conoce el texto, son las que dicen «gráfico». Conviene pedirlas al autor junto con las imágenes, con una plantilla que incluya función, alternativa breve, descripción larga y fuente. El editor revisa coherencia, y producción comprueba que se hayan incrustado. Anota en el manifiesto de imágenes de tu proyecto las que son decorativas, para que nadie las rellene después por cumplir.

Las herramientas de inteligencia artificial pueden proponer borradores. Reconocen objetos generales y suelen fallar en el propósito, en los datos de gráficos y en lo que no se ve: pueden inventar texto, cifras o identidades. Úsalas, si las usas, como punto de partida y revisa cada una contra la imagen; declara el uso.

### Cómo probar una descripción

La mejor prueba es de uso. Lee el texto alrededor y la alternativa sin mirar la imagen y contesta la pregunta que el libro espera que el lector pueda contestar. O pide a alguien que no haya visto la imagen que lo haga. Si el libro pide comparar dos barrios y la alternativa solo dice «gráfico de consumo», la prueba falla, por muy bien escrita que esté. Luego mira la imagen y busca contradicciones.

### Ejemplos de mejora en serie

Practicar con versiones sucesivas enseña más que memorizar reglas. Toma la fotografía ficticia de una obra en la calle. Versión uno: «Obra». No dice nada. Versión dos: «Fotografía en color de varios trabajadores con cascos amarillos y una máquina grande junto a un hoyo en la calzada». Describe el aspecto. Versión tres: depende del libro. En el capítulo sobre reparación de tuberías: «Trabajadores sustituyen un tramo de tubería al fondo de una zanja abierta en la calzada». En el capítulo sobre el impacto de las obras en el comercio: «Una zanja corta la acera frente a tres tiendas y obliga a los peatones a rodearla». Ambas describen la misma foto, y ambas son correctas porque sirven al texto que las rodea.

Haz el mismo ejercicio con un diagrama. «Diagrama del ciclo» no informa. «Diagrama con flechas azules y un sol arriba» describe el dibujo. «Ciclo del agua en la ciudad: captación en el embalse, potabilización, distribución, uso doméstico, alcantarillado, depuración y retorno al río» entrega la secuencia, que es lo que el autor quería enseñar. Fíjate en que desaparecen el sol y el color, salvo que el texto se apoye en ellos.

### Errores de formato que anulan una buena descripción

Una descripción excelente puede no llegar. Comprueba que el campo correcto la recibió: a veces se escribe en el título de la imagen, que muchos programas no anuncian, o en el pie, mientras la alternativa queda vacía. Comprueba que la conversión la conservó: al exportar de un maquetador a EPUB o PDF, la alternativa puede perderse según la opción elegida. Y comprueba que no quedó en un comentario interno o en metadatos del archivo de imagen que el libro no usa.

La manera de verificarlo es abrir el archivo final, no el original. En un EPUB puedes descomprimir una copia y buscar los elementos de imagen en los documentos de contenido; en un PDF, mirar las propiedades de cada figura en el panel de etiquetas. Lo que no está en el archivo entregado no existe para el lector.

### Coherencia a lo largo del libro

Un libro con sesenta imágenes necesita criterios comunes, o cada descripción sonará escrita por una persona distinta. Acuerda cómo se nombran los tipos (mapa, dibujo, fotografía), el orden en que se mencionan los elementos, cómo se indican las unidades en los gráficos y si las personas se identifican por nombre o por función. Recoge esas reglas en la misma hoja de estilo editorial que ya usas para mayúsculas y cifras. Revisar las descripciones juntas, sin las imágenes, delata las repeticiones y los tonos discordantes.

### Libros de texto y ejercicios: cuando describir puede revelar la respuesta

En material educativo aparece un dilema propio. Si una pregunta pide identificar qué instrumento aparece en un dibujo, una alternativa que diga «brújula» entrega la respuesta; una que no la describa deja al estudiante sin posibilidad de contestar. La salida es describir lo observable con el mismo nivel de detalle que ofrece la imagen a quien la ve: «instrumento redondo con una aguja que gira sobre una esfera marcada con letras en los cuatro extremos». El estudiante tiene entonces que reconocerlo, igual que su compañera.

Lo mismo ocurre con un gráfico cuya tendencia se pide interpretar. La alternativa no debe decir «muestra que el consumo se estanca», sino dar los valores para que la persona deduzca. Esto exige coordinar la descripción con quien redactó el ejercicio, y revisar la prueba con la pregunta delante. Una descripción útil en el capítulo puede ser una descripción tramposa en la evaluación.

Hay un caso límite: actividades que dependen esencialmente de ver, como emparejar tonos de color. Allí conviene ofrecer una actividad equivalente que persiga el mismo objetivo de aprendizaje, y decirlo en el libro, en lugar de forzar una descripción que no puede sostener la tarea.

### El idioma, los símbolos y las abreviaturas en la alternativa

La alternativa la lee una voz sintética. Escribe de modo que suene bien: unidades completas o abreviaturas que el programa pronuncie correctamente, números sin formatos ambiguos, sin flechas ni símbolos decorativos. Una flecha escrita como carácter puede anunciarse de forma extraña o no anunciarse; di «conduce a» o «sube». Las siglas poco conocidas se desarrollan la primera vez. Si la imagen contiene texto en otro idioma, transcríbelo y señala el idioma, porque muchos campos de alternativa no permiten marcar un cambio de lengua dentro de ellos.

La puntuación también importa. Las comas y los puntos producen pausas y ayudan a entender una enumeración. Una alternativa de tres líneas sin puntuación se oye como un torrente.

### Cuando hay muchas imágenes iguales

Los catálogos, los atlas de especies o los recetarios con una fotografía por plato plantean el problema de la repetición. Treinta alternativas que digan «plato servido» no sirven, y treinta párrafos detallados cansan. Pregunta qué distingue cada imagen para la tarea del lector. En un recetario, quizá el aspecto final que permite saber si salió bien: «lentejas espesas, con trozos de zanahoria visibles y sin caldo suelto». En un atlas, los rasgos que separan especies parecidas, siempre en el mismo orden para poder compararlas. El orden fijo, por ejemplo forma, color, tamaño relativo, rasgo diagnóstico, permite a quien escucha saltar directamente a lo que busca.

Si la imagen repite lo que el texto ya detalla, puede bastar identificarla: «Fotografía del plato terminado». Esa frase es legítima cuando el libro no pide nada más de la foto, y conviene decidirlo conscientemente en lugar de aplicarla a todas por comodidad.

## Ejemplo guiado

### Caso 1: tres imágenes de Teresa

Todo lo siguiente es ficticio.

**Imagen A, mapa de la red.** Versión de Teresa: «Mapa». Paso 1: ¿informa? Sí; el texto explica que el agua de lluvia y la residual van juntas en la parte antigua. Paso 2: la relación importante es por zonas. Paso 3, escribe la breve: «Mapa de la red de alcantarillado: en el casco antiguo un solo conducto recoge lluvia y aguas residuales; en los barrios nuevos hay dos separados. Descripción extensa a continuación». Paso 4, la larga nombra las zonas, los dos colectores principales y el punto donde llegan a la depuradora. Teresa verifica en el mapa que no ha cambiado ningún nombre.

**Imagen B, fotografía antigua.** Versión de Teresa: «Foto histórica». El texto habla de cómo se acarreaba el agua antes de las cañerías. La fotografía muestra a dos personas con cántaros junto a una fuente. Nueva alternativa: «Fotografía en blanco y negro: dos mujeres llenan cántaros en una fuente de piedra mientras otra persona espera con un recipiente». No dice el año porque la fuente de la imagen no lo da con seguridad; el pie indica «fecha aproximada, sin confirmar».

**Imagen C, gráfico de barras.** Versión de Teresa: «Gráfico de consumo». Datos inventados: cuatro décadas y litros por persona y día: 110, 160, 190, 140. Breve: «Gráfico de barras del consumo diario por persona en cuatro décadas: sube hasta la tercera y baja en la cuarta». Larga: tabla con los cuatro valores y una frase sobre el cambio. Teresa descubre que su texto decía «el consumo no ha dejado de crecer». La descripción la obligó a leer su propio gráfico y corrigió la frase.

### Caso 2: un botón y una portada

Ficticio. En la edición digital, al final hay una imagen de la portada del siguiente libro de la autora, que enlaza a una tienda. Primera propuesta: «Portada verde con letras blancas y dibujo de un río». Problema: la imagen es un enlace. Alternativa correcta: «Ver la ficha de "Ríos bajo la calle" en la tienda». El diseño de la portada no es lo que la persona necesita para decidir si pulsa. Si además el texto comentara la ilustración, se describiría en el cuerpo.

Samuel añade una prueba: recorre el libro escuchando solo las imágenes. Oye tres veces «enlace, imagen, ver», y lo corrige en la página de recursos, donde los tres iconos repetidos no se distinguían entre sí.

### Caso 3: el mismo dibujo, antes de pedir ayuda

Ficticio. Teresa tiene un dibujo de una bomba manual y no sabe qué escribir. Samuel le propone contestar tres preguntas en voz alta, como si hablara por teléfono. ¿Para qué está el dibujo en la página? Para que se entienda por qué el agua sube al mover la palanca. ¿Qué partes necesita nombrar el texto? La palanca, el pistón y las dos válvulas. ¿Qué ocurre, en orden? Al bajar la palanca sube el pistón, se abre la válvula inferior y entra agua; al subirla, se cierra esa válvula y el agua pasa por la superior hacia el caño.

La alternativa breve resume: «Bomba manual en corte: al mover la palanca, un pistón y dos válvulas hacen subir el agua hasta el caño». La larga recoge la secuencia en dos pasos numerados. Teresa nota que el párrafo del libro nunca nombraba las válvulas, aunque la figura dependía de ellas, y añade una frase al texto. Otra vez la descripción mejoró el libro para todos.

## Práctica

### Taller: diez descripciones con criterio

**Materiales.** Diez imágenes: al menos dos fotografías, un gráfico, un mapa o diagrama, una decorativa, una con texto, una funcional y una con personas. El texto donde irán. Un lector de pantalla o la función de lectura de tu sistema.

**Tiempo.** Unas dos horas y media.

1. **Inventario (15 min).** Numera las imágenes y anota para qué está cada una.
2. **Clasificación (15 min).** Asigna categoría y justifica en una frase.
3. **Borrador breve (30 min).** Escribe las alternativas sin mirar el pie, luego compáralas.
4. **Descripciones largas (35 min).** Para el gráfico y el mapa, estructura y tabla.
5. **Prueba de uso (30 min).** Pide a alguien que responda una pregunta por imagen usando solo texto y descripción.
6. **Incrustación (20 min).** Colócalas en un EPUB o documento y escucha el recorrido.
7. **Revisión (10 min).** Anota qué cambiaste y por qué.

**Entregables.** `descripciones.md` con tabla por imagen y, si incrustaste, el archivo actualizado.

## Ejercicios

### 1. Decorativa o no

Decide para seis adornos y fotos de un libro imaginario: una greca, el logotipo del sello, un retrato del autor, una textura de papel, un icono de advertencia junto a un párrafo, una ilustración de capítulo.

**Criterio:** justificación por función. **Solución comentada:** greca y textura, decorativas; el icono de advertencia comunica que el párrafo es un aviso, de modo que necesita alternativa o que la palabra «aviso» esté en el texto; el logotipo, si identifica al sello, dice su nombre.

### 2. Tres contextos

Describe la misma fotografía para tres libros distintos que inventes.

**Criterio:** las tres difieren en lo que priorizan y ninguna inventa elementos. **Pista:** escribe antes la pregunta que cada libro quiere responder.

### 3. Gráfico a texto

Toma un gráfico propio y escribe la breve y la larga.

**Criterio:** otra persona puede redibujarlo de modo aproximado a partir de la larga. **Pista:** ejes, unidades, valores, tendencia.

### 4. Quitar lo que sobra

Reduce a la mitad esta alternativa sin perder información pertinente: «En esta imagen se puede ver una fotografía en la que aparece un perro de color marrón que está sentado, bastante tranquilo, en la puerta de una casa de color blanco».

**Criterio:** conserva lo que importa según un contexto que declares. **Solución:** por ejemplo, «Perro marrón sentado ante la puerta de una casa blanca».

### 5. Personas sin suposiciones

Describe una fotografía con varias personas.

**Criterio:** no atribuyes identidad, emoción ni rasgos que no puedas sostener. **Pista:** marca cada adjetivo y pregunta si se ve o si lo supones.

### 6. Auditar un capítulo

Escucha un capítulo ajeno o propio con imágenes y anota cada fallo.

**Criterio:** cada hallazgo dice qué se oyó, qué debería haberse entendido y propuesta. **Pista:** las imágenes sin alternativa suelen delatarse por el nombre del archivo.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Se oye el nombre del archivo | Falta el atributo de alternativa | Añadir descripción o alternativa vacía |
| «Imagen de imagen de...» | Se repite lo que el programa anuncia | Empezar por el contenido |
| Adornos descritos sin fin | Confundir presencia con información | Marcarlos como decorativos |
| La alternativa copia el pie | No se distinguen funciones | Completar lo que el pie no dice |
| Gráfico descrito por colores | Se describe el dibujo, no el dato | Contar tendencia, valores y ofrecer tabla |
| Identidades o emociones supuestas | Se interpreta como si fuera un hecho | Describir lo observable y atribuir lo demás |
| Alternativas generadas sin revisar | Confianza en la herramienta | Verificar cada una contra la imagen y el texto |

El error más dañino es la descripción falsa, peor que la ausente. Quien no ve la imagen no puede comprobarla y creerá lo que oye. Un valor inventado en un gráfico descrito puede acabar citado en un trabajo. El segundo es la descripción genérica, que cumple el comprobador y no la persona.

## Autoevaluación

**1. ¿Qué significa que la alternativa sustituya la función de la imagen?**

<details><summary>Respuesta</summary>

Que entrega lo que la imagen aporta en esa página: información, acción o tono necesario, y no un inventario de su aspecto.

</details>

**2. ¿Qué ocurre si omites el atributo de alternativa en una imagen decorativa?**

<details><summary>Respuesta</summary>

Muchos programas anuncian el nombre del archivo. La forma correcta es declarar la alternativa vacía o marcarla como artefacto, según el formato.

</details>

**3. ¿Por qué no repetir el pie?**

<details><summary>Respuesta</summary>

La persona oiría dos veces lo mismo y seguiría sin recibir lo que la imagen muestra. El pie identifica; la alternativa sustituye.

</details>

**4. ¿Cómo describirías un gráfico complejo?**

<details><summary>Respuesta</summary>

Con una alternativa breve que diga qué es y qué muestra, y una descripción larga con ejes, unidades, datos en tabla y la conclusión, mencionando dónde encontrarla.

</details>

**5. Una imagen enlaza a otra página. ¿Qué escribes?**

<details><summary>Respuesta</summary>

La acción o el destino del enlace, porque eso es lo que la persona necesita para decidir si lo activa.

</details>

**6. ¿Qué harías con la fecha de una foto antigua que no conoces?**

<details><summary>Respuesta</summary>

No inventarla. Omitirla o indicar que no está confirmada, y describir lo que sí se ve.

</details>

**7. ¿Cómo pruebas que una descripción sirve?**

<details><summary>Respuesta</summary>

Alguien que no ve la imagen responde, con texto y descripción, la pregunta que el libro espera que se pueda responder.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Texto alternativo | alt text | Texto que cumple el propósito de una imagen que no se percibe. |
| Alternativa vacía | empty alt | Indicación de que una imagen es decorativa y debe saltarse. |
| Descripción larga | long description | Explicación extensa de una imagen compleja, fuera de la alternativa breve. |
| Imagen informativa | informative image | Imagen que transmite contenido necesario. |
| Imagen funcional | functional image | Imagen que actúa como control o enlace. |
| Pie de figura | caption | Texto visible que identifica o comenta la imagen. |
| Imagen de texto | image of text | Palabras representadas como gráfico. |
| Imagen compleja | complex image | Gráfico, mapa o diagrama cuyo contenido no cabe en una frase. |

## Evidencia y criterio de aceptación

El artefacto es `descripciones.md` con diez imágenes.

Lista de verificación:

- Cada imagen tiene categoría y justificación.
- Las decorativas están marcadas como tales.
- Las informativas describen lo pertinente en el contexto.
- Las complejas tienen breve y larga con datos consultables.
- Ninguna descripción repite el pie ni contradice el texto.
- Se registra una prueba de uso con su resultado.
- Se indica la procedencia y el permiso de las imágenes.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Clasificación | Todas iguales | Categorías justificadas | Resuelve casos mixtos con razón |
| Contenido | Genérico o literal | Cumple el propósito | Además se probó con otra persona |
| Complejas | Solo una frase | Breve y larga | Datos estructurados y navegables |

## Límites

Esta clase no cubre la audiodescripción de vídeo ni las transcripciones de audio, que tienen convenciones propias, ni la producción de gráficos táctiles, que requiere especialistas. Las preferencias sobre extensión y estilo varían entre personas y comunidades usuarias; cuando puedas, pregunta.

El soporte de los mecanismos de descripción larga varía entre aplicaciones; prueba. Las normas y guías cambian, verifica vigencia. Sobre derechos: describir una imagen no te da permiso para reproducirla. Sobre privacidad: en fotografías de personas reales, la descripción puede revelar datos; aplica el mismo cuidado que al publicar la imagen. Sobre inteligencia artificial: no subas imágenes con datos personales a servicios sin autorización, verifica cada borrador y declara el uso.

### ¿Cuántos caracteres debe tener una alternativa?

No hay un límite universal que garantice calidad. Algunas herramientas recomiendan frases cortas. Escribe lo necesario en la breve y traslada lo extenso a la larga.

### ¿Se describe el color?

Cuando transmite información o el texto lo menciona. Muchas personas ciegas conocen el significado cultural de los colores y los agradecen cuando importan.

## Fuentes

- W3C, Web Accessibility Initiative, *Images Tutorial*, https://www.w3.org/WAI/tutorials/images/ . Qué respalda: las categorías de imágenes y sus alternativas (oficial, consultada el 2026-12-26).
- W3C, *WCAG 2.2*, criterio de contenido no textual, https://www.w3.org/TR/WCAG22/ . Qué respalda: la exigencia de alternativas textuales (oficial, consultada el 2026-12-26).
- DAISY Consortium, materiales sobre descripción de imágenes en publicaciones accesibles. Qué respalda: prácticas para imágenes complejas y flujo editorial (sugerida, no consultada en esta versión).
- National Center for Accessible Media (NCAM), pautas de descripción de imágenes para materiales científicos y educativos. Qué respalda: descripciones de gráficos y diagramas (sugerida, no consultada en esta versión).
- W3C, *MathML*, especificación del lenguaje de marcado matemático. Qué respalda: la alternativa de marcar fórmulas en lugar de usarlas como imagen (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Esta clase completa Imágenes, fuentes y multimedia en EPUB y el tratamiento de figuras de PDF accesible; se relaciona con Ilustraciones, figuras y permisos, del bloque de producción, y con el bloque de inteligencia artificial aplicada al ecosistema editorial cuando se usan generadores de descripciones.

La siguiente es Estructura semántica y orden de lectura. Has descrito lo que no se puede ver; ahora verás cómo hacer que la estructura del texto también se pueda percibir sin mirar la página.

---

<div align="center">

**[← Clase 26.10](../../26/10/README.md) · [📘 Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.12 →](../../26/12/README.md)**

[⏮ Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [Bloque 27 ⏭](../../../partes/27-metadatos-identificadores-y-descubribilidad.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
