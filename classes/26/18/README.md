<div align="center">

# 📗 Clase 26.18 — Libros interactivos y enriquecidos

**Bloque 26 · Digital publishing, EPUB y accesibilidad · clase 18 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 26.17](../../26/17/README.md) · [📘 Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.19 →](../../26/19/README.md)**

[⏮ Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [Bloque 27 ⏭](../../../partes/27-metadatos-identificadores-y-descubribilidad.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md) · [Especialista en accesibilidad editorial](../../../roles/especialista-accesibilidad.md) · [Especialista en metadatos e ONIX](../../../roles/especialista-metadatos-onix.md) · [Archivista y especialista en preservación digital](../../../roles/archivista-preservacion-digital.md)

## Antes de empezar

Vienes de la clase sobre audio sincronizado, donde viste que cada medio añadido exige texto preparado, pruebas y metadatos sinceros. Traes también las clases sobre texto que fluye o diseño fijo, semántica y orden de lectura, pruebas con lector de pantalla y los principios perceptible, operable, comprensible y robusto. Aquí aplicas todo ello a lo que más fácilmente se rompe: la interacción.

El caso conductor es ficticio. Ana Belmonte, personaje inventado, prepara «Matemáticas para la cocina», un libro de apoyo para adultos que vuelven a estudiar. Quiere que cada capítulo tenga ejercicios que se corrijan solos, un deslizador para cambiar las porciones de una receta y un pequeño vídeo de cómo medir. Su editorial teme que «quede pobre» sin efectos. Tu trabajo será decidir con criterio qué entra, qué se queda en texto y qué sale.

Vas a producir un prototipo de un elemento interactivo con su alternativa accesible y un registro de pruebas en dos lectores: `prototipo-interactivo/` y `pruebas-interaccion.md`.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Justificar una interacción por el aprendizaje o la experiencia que aporta, y rechazarla cuando solo aporta efecto.
2. Explicar cómo se incluyen audio, vídeo, animación, formularios y scripts en un EPUB y qué limita su comportamiento.
3. Aplicar mejora progresiva para que el contenido se lea completo aunque la interacción falle.
4. Diseñar controles operables con teclado, con nombre, rol y estado comprensibles para las tecnologías de apoyo.
5. Ofrecer una alternativa equivalente para vídeo, audio, gráficos interactivos y actividades.
6. Probar y documentar el comportamiento en al menos dos lectores y decidir a partir de la evidencia.

## Por qué importa

La interacción promete mucho: probar y equivocarse, ver cómo cambia un valor, elegir un camino en un relato. Puede cumplir la promesa. También puede convertir una página clara en un aparato que solo funciona en un programa concreto, que no se puede usar sin ratón y que desaparece cuando el lector desactiva los scripts.

Hay además un riesgo de calendario. Una interacción no se termina cuando funciona en tu ordenador; hay que mantenerla cuando cambian los lectores. Un libro impreso que se compró hace diez años se abre igual. Un libro con scripts puede dejar de responder en la siguiente actualización.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Propósito | La interacción sirve a un objetivo | Evita adornos caros que distraen |
| Soporte | Cada lector implementa lo suyo | Lo que funciona en uno falla en otro |
| Teclado y foco | Todo control se alcanza y se opera | Sin ello, una parte del público queda fuera |
| Alternativa | La misma función sin el efecto | Protege cuando falla el script o el medio |
| Mantenimiento | El código envejece | Planificar pruebas futuras tiene coste |

## La idea, paso a paso

### Qué es «enriquecido» y qué no

Un **libro interactivo o enriquecido** añade al texto y a las imágenes elementos que cambian con el tiempo o responden al lector: audio, vídeo, animaciones, cuestionarios, simulaciones, mapas en los que se puede explorar, decisiones que ramifican un relato. El término es amplio, y conviene separar dos familias.

La primera son los **medios**: sonido e imagen en movimiento que se reproducen. La segunda son las **interacciones**: el lector hace algo y el libro responde. Un vídeo se ve; un cuestionario se contesta. La diferencia importa porque los problemas de acceso son distintos. Un vídeo necesita subtítulos y descripción; un cuestionario necesita controles que se puedan operar y resultados que se anuncien.

Un libro con muchos enlaces internos no es «interactivo» en este sentido, aunque permita saltar. Los enlaces son navegación, la conocida de clases anteriores, y conviene no inflar el término para vender.

### La primera pregunta: para qué

Antes de decidir tecnología, escribe en una frase qué podrá hacer o comprender el lector gracias a la interacción que no podría con una página bien hecha. Si no logras escribirla, ya tienes la respuesta.

Buenos motivos: practicar y recibir corrección inmediata; explorar cómo cambia un resultado al cambiar una entrada; escuchar una pronunciación; ver un gesto que no se describe bien con palabras; elegir un recorrido de lectura. Malos motivos: «queda moderno», «la competencia lo tiene», «ya tenemos el vídeo».

Ejemplo de la cocina: el deslizador que recalcula las cantidades para más personas sirve, porque el objetivo es practicar la proporción y ver el efecto. Una animación de una cuchara que gira junto a cada título no sirve a nada y distrae a quien tiene dificultades de atención.

![Cuatro cuadrantes que cruzan el aporte al aprendizaje o la historia con el riesgo de excluir lectores al añadir interacción](../../../assets/diagramas/clases/26-18-1.svg)

La matriz te obliga a mirar dos ejes a la vez. El aporte pide pensar en el lector; el riesgo, en quien no puede usar el efecto. Su conclusión es dura y útil: lo que aporta poco y arriesga mucho no se incluye, aunque sea atractivo. Deja de valer cuando la interacción es la obra misma, como en una ficción ramificada, donde el aporte no es separable y el trabajo se concentra en que la vía accesible sea realmente equivalente.

### Tres clases de interacción y lo que piden

No toda interacción es igual, y agruparlas por lo que hacen ayuda a saber qué preparar.

La **interacción de revelado** muestra u oculta contenido: una pista, una solución, una nota ampliada. Es la más sencilla y la más segura si se construye con el elemento de HTML pensado para desplegar detalles, o con un enlace a la sección correspondiente. Su riesgo principal es esconder algo esencial: si para entender el capítulo hay que abrir el desplegable, no lo ocultes.

La **interacción de respuesta** recoge algo del lector y devuelve una valoración: cuestionarios, huecos para rellenar, emparejamientos. Exige etiquetas claras, mensajes anunciados y explicaciones que enseñen. Su riesgo es el formato visual de la respuesta: líneas que unen dos columnas con el dedo, por ejemplo, no tienen equivalente evidente por teclado.

La **interacción de exploración** permite manipular un modelo: deslizadores, mapas, gráficos que filtran. Es la que más aprende quien la usa bien y la más difícil de hacer accesible, porque el resultado cambia de forma continua y puede no comunicarse. Su alternativa suele ser una tabla con los casos más importantes y una explicación de la relación entre entrada y salida: «cada persona de más suma 75 gramos». Esa frase transmite la idea que el deslizador ayudaba a descubrir.

Reconocer a cuál pertenece tu actividad te dice de antemano qué prueba necesitará y qué alternativa escribir.

### Audio y vídeo dentro del EPUB

EPUB permite incluir audio y vídeo con los elementos de HTML. Los archivos se declaran en el manifiesto y el documento los referencia con controles visibles para reproducir, pausar y ajustar el volumen. Tres reglas evitan la mayoría de problemas.

Primera: **no reproducir solo**. Un sonido que empieza al abrir una página puede tapar la voz del lector de pantalla. Si algo suena automáticamente, debe poder pararse.

Segunda: **subtítulos y transcripción**. Los subtítulos acompañan al vídeo para quien no oye; la transcripción es texto completo, con quién habla y qué sonidos importan, para quien no puede o no quiere verlo. Cuando lo que muestra la imagen no se deduce del sonido, hace falta también descripción de lo visual, en audio o en texto.

Tercera: **formatos y peso**. No todos los lectores reproducen todos los formatos y algunos no reproducen vídeo en absoluto. Declara un respaldo: el texto que aparece si el medio no se puede reproducir, que debe contener la información y no solo «su lector no admite vídeo».

Ejemplo: el vídeo de Ana sobre cómo medir harina muestra que se nivela la taza con el filo de un cuchillo. La narración dice «así, sin apretar». Sin imagen, «así» no significa nada. La transcripción correcta dice: «Llena la taza con cuchara, sin presionar, y pasa el lomo de un cuchillo por el borde para retirar el exceso».

### Animación y movimiento

Las animaciones con CSS o SVG pueden explicar procesos. También pueden causar malestar y distraer. Tres cuidados: ofrecer pausa o control cuando el movimiento dura o se repite; respetar la preferencia del sistema de reducir movimiento cuando el lector la tenga activada, cosa que el CSS permite detectar; y evitar parpadeos rápidos, que pueden provocar crisis en algunas personas. WCAG fija un límite relacionado con no destellar más de tres veces por segundo.

Contraejemplo: un diagrama de fracciones que gira sin parar mientras el lector intenta leer el párrafo de al lado. Aporta nada y compite con el texto.

### Scripts: lo que el lector permite

La interacción compleja se programa con JavaScript. EPUB 3 admite scripts, pero con una distinción importante. Hay scripts **ligados al contenedor**, que viven dentro de un marco o de un elemento concreto y solo afectan a él, y scripts **a nivel del documento**, que pueden actuar sobre toda la página. La especificación recomienda que los sistemas de lectura los traten con cautela, y muchos restringen lo que hacen o no ejecutan ninguno. Además, los documentos con scripts deben declararlo en el paquete para que el lector lo sepa.

La consecuencia práctica es que no puedes suponer que tu script correrá. Puede que no haya acceso a la red, que el almacenamiento para guardar respuestas no persista o que ciertas funciones estén bloqueadas. Comprueba cada cosa en los lectores objetivo y no diseñes una actividad que dependa de un servidor si quieres que funcione sin conexión.

Hay también una dimensión de privacidad: si la actividad envía respuestas fuera del dispositivo, estás tratando datos de personas, quizá de menores. Debe haber información clara, base legal y la menor recogida posible. Depende de la ley aplicable; no es asesoría legal. Para un libro, lo más sencillo suele ser no enviar nada.

### Ejercicio guiado dentro de la idea: un mapa explorable

Supón que un libro de viajes, inventado, ofrece un mapa con ocho puntos; al tocar cada uno aparece un texto. Hazte cuatro preguntas. ¿Se alcanza cada punto con el teclado y en qué orden? ¿Cómo se llama cada punto cuando lo anuncia un lector de pantalla: «botón, mercado de San Isidro» o solo «imagen»? ¿Qué pasa con letra grande, cuando los puntos se superponen? ¿Qué verá quien no ejecuta scripts?

La alternativa más robusta es una lista de los ocho lugares, cada uno como enlace a su apartado, colocada junto al mapa. El mapa queda como apoyo visual con texto alternativo que explica qué muestra: «mapa del centro con ocho lugares numerados, del uno al ocho de norte a sur». La lista es la base y el mapa, la mejora. Fíjate en que además la lista es más rápida para muchas personas que sí ven, lo cual es habitual: la vía accesible a menudo resulta mejor para todos.

### Mejora progresiva

La **mejora progresiva** es la estrategia que evita que todo dependa de lo más frágil. Se construye en capas.

![Tres capas de mejora progresiva: contenido legible sin nada más, estilo encima e interacción por script como última capa opcional](../../../assets/diagramas/clases/26-18-2.svg)

Primero el contenido en XHTML, que se entiende completo sin nada más. Después la presentación con CSS, que ayuda a leer. Encima, la interacción opcional. Si la capa superior falla, el lector conserva las dos de abajo. La figura sostiene que la alternativa no es un parche que se añade al final: es la base sobre la que se construye. No vale como excusa para dejar la interacción sin accesibilidad: la capa superior, para quien la usa, también debe cumplir.

Aplicado al cuestionario: la base es la pregunta, las opciones como lista y las respuestas explicadas en una sección aparte con enlace. El estilo las separa. El script, si existe, permite marcar una opción y muestra la explicación en el momento. Sin script, el lector responde mentalmente o en papel y sigue el enlace. Nadie pierde información.

### Controles que se puedan usar

Un control accesible cumple cuatro condiciones que WCAG recoge en distintos criterios. Se puede **alcanzar y operar con teclado**, sin quedar atrapado. Tiene un **foco visible**. Tiene **nombre, rol y valor** que las tecnologías de apoyo pueden conocer: este es un botón, se llama «Comprobar», está activado o no. Y **no depende solo del color, del sonido o del gesto**: si arrastrar es la única forma de ordenar pasos, ofrece botones para subir y bajar.

La manera más segura de cumplirlo es usar controles nativos de HTML: botones, casillas, botones de opción, campos de texto, listas desplegables. Ya traen teclado, rol y comportamiento. Construir un botón con un bloque de texto y un color obliga a reimplementar todo y suele quedar incompleto.

Un detalle que se olvida: el **mensaje de resultado**. Si al pulsar «Comprobar» aparece «Correcto» en verde en otra parte de la página, una persona con lector de pantalla puede no enterarse. El texto debe decirlo, no solo el color, y debe anunciarse o recibir el foco. La semántica para mensajes de estado existe en ARIA; úsala con prudencia y verifica que el lector la respete.

Sobre el tamaño: los controles muy pequeños son difíciles de pulsar con dedos temblorosos. WCAG 2.2 incluye un criterio sobre tamaño mínimo de los objetivos; diseña con holgura.

### Actividades y evaluación

Una actividad bien diseñada da **retroalimentación que enseña**. «Incorrecto» no enseña nada. «Si la receta es para cuatro y necesitas seis, multiplica por uno y medio; 200 gramos se convierten en 300» sí. Esta explicación es además el texto de la alternativa estática: escribirla bien sirve a las dos vías.

No pongas límites de tiempo si no son parte del objetivo, y si los hay, permite ampliarlos o quitarlos. No obligues a memorizar respuestas anteriores para continuar. Permite deshacer. Y si la actividad puntúa, piensa quién verá la puntuación.

### Ficción y narraciones ramificadas

En un relato con decisiones, la interacción es la estructura. Se puede resolver con enlaces normales: cada opción lleva a un apartado. Es robusto, funciona en casi cualquier lector y accesible si los enlaces dicen adónde llevan. «Abrir la puerta» es mejor que «opción A». Añade un apartado con el mapa de ramas para quien quiera volver atrás, y comprueba que no quedan caminos sin salida.

Un relato ramificado con variables que cambian, puntuación y estado guardado ya depende de scripts y se parece más a una aplicación que a un libro. Decide si eso es un libro o un juego, porque las pruebas y el mantenimiento cambian.

### Guardar el progreso y el regreso al texto

Muchos proyectos quieren que el lector continúe donde quedó, con sus respuestas anteriores. En un libro digital, guardar datos en el dispositivo no es algo que puedas dar por hecho: algunos lectores lo restringen, otros lo borran al actualizar el libro. Si el libro dice «tus respuestas se guardan» y no es cierto, el lector pierde trabajo.

Diseña de modo que el valor no dependa de la memoria del programa. Permite que cada actividad se entienda sola, sin resultados previos, y si necesita acumular algo, ofrece una tabla para anotar o una descarga de una hoja para imprimir. Dilo claramente: «las respuestas no se guardan al cerrar».

También importa el regreso. Tras resolver una actividad o abrir una explicación, el lector debe poder volver al punto de lectura. Pon un enlace «volver al ejercicio» y comprueba que lleva al lugar exacto. Cuando el foco salta a otro sitio sin aviso, quien usa lector de pantalla se pierde.

### Guía de prueba para medios e interacción

Antes de dar por bueno un elemento, recorre esta secuencia y anota cada resultado.

1. **Sin scripts.** ¿El contenido completo está disponible y no quedan controles muertos?
2. **Solo teclado.** ¿Se alcanza todo, en orden lógico, con foco visible y sin trampas?
3. **Lector de pantalla.** ¿Cada control tiene nombre y estado? ¿Se anuncia el resultado?
4. **Letra grande y pantalla pequeña.** ¿Nada se corta ni se superpone?
5. **Tema oscuro y alto contraste.** ¿Siguen visibles los controles y el foco?
6. **Sin conexión.** ¿Funciona lo que prometes que funciona?
7. **Sonido.** ¿Nada suena solo y todo se puede pausar?
8. **Dos lectores distintos.** ¿Qué cambia? Anota versión y fecha.

Esta secuencia es barata y descubre la mayoría de fallos antes de que los descubra un comprador. No sustituye a las pruebas con personas que usan tecnologías de apoyo, que ven problemas de uso que una lista no capta.

### Diseño fijo e interacción

El diseño fijo, que viste antes, a menudo acompaña a los libros ilustrados interactivos. Tiene un coste adicional: no hay reorganización del texto, la ampliación puede recortar y las zonas sensibles al toque pueden quedar fuera de la vista. Si necesitas diseño fijo, planifica el orden de lectura de cada página y ofrece una vía lineal.

### El coste que no se ve: mantener

Cada interacción crea una obligación futura. Alguien tendrá que comprobarla cuando cambie un lector, cuando cambie una norma o cuando un lector escriba que dejó de funcionar. Antes de aprobarla, responde tres preguntas: quién la revisará, con qué frecuencia y qué harás si falla. Si la respuesta es «nadie», es mejor la versión estática.

Para mantener con menos esfuerzo, usa el menor código posible, evita depender de bibliotecas externas que no controlas, incluye todo lo necesario dentro del archivo y documenta qué hace cada pieza. Guarda junto al proyecto la versión estática: si un día debes retirar el script, el libro ya está completo y solo tendrás que quitar una capa.

Piensa también en la coherencia entre ejercicios. Si el primero se corrige con un botón y el segundo con un enlace, el lector debe aprender dos veces. Define un patrón único para todo el libro: dónde aparece la pregunta, cómo se responde, dónde se lee la explicación y cómo se vuelve. La coherencia es una forma de accesibilidad, porque reduce la carga de quien tiene dificultades de memoria o de atención.

### La interacción en la edición educativa

En un libro de estudio, el uso pedagógico añade exigencias. La actividad debe corresponder a un objetivo del capítulo y no medir otra cosa, como la velocidad de los dedos o la vista. Un estudiante con dificultades motrices que entiende la proporción no debe fallar porque no pudo arrastrar una ficha a tiempo. Si la actividad evalúa, la alternativa debe evaluar lo mismo con la misma exigencia.

Las escuelas suelen tener equipos variados y conexiones irregulares. Pregunta, antes de producir, qué programas usan y si permiten ejecutar scripts. Una respuesta de dos líneas puede ahorrar la mitad del proyecto. Si no hay respuesta, diseña para el caso más restrictivo y ofrece lo demás como mejora. Acompaña el libro con una nota para el docente que diga qué actividades requieren un lector concreto y cuál es la vía equivalente en papel, para que no tenga que descubrirlo en clase.

### Cómo decidir en orden

El procedimiento que resume todo es este.

![Secuencia de cinco pasos: objetivo, alternativa estática, diseño de la interacción, pruebas con teclado y lector, y decisión final](../../../assets/diagramas/clases/26-18-3.svg)

Observa que la versión estática aparece en segundo lugar, antes de programar nada. Es intencionado: si la versión estática ya cumple el objetivo, has ahorrado meses. Si no lo cumple, te dirá exactamente qué debe aportar la interacción. La secuencia deja de valer como línea recta: tras las pruebas, casi siempre hay que volver a diseñar.

### Metadatos y honestidad

Un libro con medios e interacción debe declarar lo que ofrece y sus peligros. Si hay destellos, movimiento o sonido, el metadato de peligros lo comunica. Si la actividad no tiene vía equivalente para algún público, el resumen de accesibilidad debe decirlo. Recuerda que la declaración de conformidad solo puede apoyarse en lo comprobado.

### Límites técnicos que conviene anticipar

Un lector puede mostrar el libro en una sola columna o en dos, en tema oscuro, con letra grande, con la interacción encerrada en una zona con desplazamiento propio. Un deslizador puede quedar partido entre dos páginas. Las fórmulas o los canvas pueden no verse. Por eso, prueba con tamaños de letra grandes y con pantallas pequeñas, que es donde aparecen los fallos que el diseño a pantalla completa oculta.

## Ejemplo guiado

### Caso: el ejercicio de proporciones

Ficticio. Ana quiere que el lector calcule la cantidad de arroz para más personas.

**Objetivo.** «El lector calcula una proporción con una receta y reconoce el factor multiplicador».

**Versión estática.** Texto: «La receta rinde para 4 personas y usa 300 gramos de arroz. ¿Cuánto necesitas para 6? Anota tu respuesta y luego sigue el enlace». En la sección de respuestas: «El factor es 6 dividido entre 4, es decir, 1,5. 300 multiplicado por 1,5 son 450 gramos».

**Interacción.** Añade un campo numérico con etiqueta «Gramos de arroz para 6 personas», un botón «Comprobar» y un mensaje de resultado. Versión mínima del marcado, inventada:

```html
<label for="r1">Gramos de arroz para 6 personas</label>
<input id="r1" type="number" inputmode="numeric"/>
<button type="button" id="b1">Comprobar</button>
<p id="m1" role="status"></p>
<p><a href="#resp1">Ver la explicación</a></p>
```

El script compara el valor y escribe en el párrafo de estado «Correcto: 450 gramos» o una pista, «Revisa el factor: ¿cuántas veces caben 4 personas en 6?». El enlace sigue presente y funciona sin script.

**Pruebas.** En el primer lector de prueba el script se ejecuta: con teclado se llega al campo, al botón y al enlace; el lector de pantalla anuncia la etiqueta y, al pulsar, el mensaje. En el segundo, que no ejecuta scripts, el campo aparece pero el botón no hace nada, lo que confunde. Ana decide ocultar por defecto el botón y el campo y mostrarlos solo cuando el script corre, dejando la pregunta y el enlace siempre visibles. Antes y después:

> Antes: botón visible que no responde.
>
> Después: sin script, pregunta y enlace; con script, campo, botón y mensaje.

### Los resultados de la prueba, registrados

La tabla de Ana, inventada, muestra cómo dejar constancia que otro pueda repetir.

| Prueba | Lector A | Lector B | Acción |
| --- | --- | --- | --- |
| Sin script | Pregunta y enlace visibles | Igual | Ninguna |
| Teclado | Campo, botón, enlace en orden | Botón muerto antes del cambio | Ocultar por defecto |
| Lector de pantalla | Anuncia etiqueta y resultado | No anuncia el mensaje | Añadir foco al mensaje y repetir |
| Letra grande | El botón salta de línea | Sin cambios | Aceptable |
| Tema oscuro | Foco poco visible | Visible | Cambiar estilo del foco |

La última columna es lo que convierte una observación en trabajo. Sin ella, la tabla es un diario; con ella, es un plan. Y la columna por lector evita la frase engañosa «funciona», que oculta en cuál.

### Segundo caso: el vídeo

El vídeo de medir harina pesa mucho y uno de los lectores no lo reproduce. Ana escribe la transcripción descrita, añade tres fotografías con texto alternativo que muestran los pasos y sustituye el vídeo por las imágenes en esa edición. Deja el vídeo como recurso opcional con respaldo textual en la edición para lectores que lo admiten. La decisión, anotada: «El gesto se entiende con tres fotos; el vídeo aporta poco frente a su peso y su riesgo».

### Tercer caso: el relato con decisiones

Ficticio. Guillermo Arce, personaje inventado, escribe un relato educativo sobre primeros auxilios en la cocina en el que el lector decide qué hacer ante una quemadura leve. La primera versión usa imágenes con zonas pulsables y un script que cuenta puntos. En las pruebas, el lector de pantalla no identifica las zonas, y en uno de los lectores el script no corre, de modo que el relato se detiene en la primera escena.

La segunda versión usa enlaces con texto: «Poner la mano bajo agua corriente» y «Aplicar mantequilla». Cada opción lleva a un apartado que explica la consecuencia y ofrece volver a decidir. La puntuación desaparece porque no aportaba al aprendizaje. El resultado funciona en ambos lectores, se navega con teclado y la explicación de cada error enseña más que un número. Antes y después, en la nota de diseño:

> Antes: «Experiencia interactiva inmersiva con puntuación».
>
> Después: «Cuatro decisiones mediante enlaces; cada respuesta explica por qué. No requiere scripts».

Como el tema toca salud, además comprueba la información con una fuente sanitaria vigente y la declara; la interacción no reemplaza la revisión del contenido.

## Práctica

Duración: dos horas y media. Materiales: un editor de EPUB o de texto, un conversor, dos lectores distintos, un lector de pantalla y un tema de tu elección.

1. **Objetivo (15 minutos).** Escribe la frase de propósito en `objetivo.md`.
2. **Versión estática (30 minutos).** Redacta pregunta, explicación y enlace. Valida con EPUBCheck.
3. **Interacción (45 minutos).** Añade un control nativo y un mensaje de estado. Guarda los archivos en `prototipo-interactivo/`.
4. **Pruebas (40 minutos).** En dos lectores: teclado, lector de pantalla, texto ampliado, script desactivado, tema oscuro. Anota en `pruebas-interaccion.md` versión, fecha y resultado.
5. **Decisión (20 minutos).** Conservar, simplificar o retirar, con dos razones basadas en los resultados.

## Ejercicios

**1. Filtra ideas.** Evalúa cinco propuestas inventadas (música de fondo, mapa explorable, cuestionario, animación decorativa, pronunciación de palabras) con la matriz. *Criterio:* cada una tiene cuadrante y razón. *Pista:* escribe el objetivo antes de puntuar.

**2. Transcribe un vídeo.** Toma un clip propio de un minuto y redacta transcripción con lo visual que no se oye. *Criterio:* una persona que no lo ve puede repetir la acción. *Solución orientativa:* reemplaza «así» y «aquí» por descripciones.

**3. Arrastrar sin arrastrar.** Diseña una actividad de ordenar cinco pasos sin depender del arrastre. *Criterio:* operable solo con teclado, con posición anunciada. *Pista:* botones «subir» y «bajar» con el nombre del paso.

**4. Revisa el foco.** Recorre tu prototipo con teclado y anota el orden. *Criterio:* coincide con el orden lógico y siempre es visible. *Orientación:* evita valores de orden de tabulación forzados.

**5. Sin script.** Desactiva los scripts y describe qué falta. *Criterio:* no se pierde información; si se pierde, propón arreglo.

**6. Defiende una retirada.** Elige una interacción atractiva y argumenta en media página por qué no debería entrar. *Criterio:* cita el objetivo, el riesgo y el coste de mantenimiento, y propone la alternativa que sí se publica. *Pista:* imagina que la retiras dentro de un año porque dejó de funcionar y explica qué perdería el lector.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Botón que no responde | El lector no ejecuta scripts | Ocultar por defecto; dar vía estática |
| «Correcto» no se oye | Cambio visual sin anuncio | Texto en región de estado y probar |
| Sonido que se inicia solo | Reproducción automática | Quitarla o dar control inmediato |
| Vídeo sin información alternativa | Se cree que con verlo basta | Subtítulos, transcripción y descripción |
| Actividad solo con ratón | Gesto de arrastrar como única vía | Botones y teclado |
| Letra grande rompe el control | Medidas fijas | Unidades relativas y prueba de ampliación |
| Interacción sin propósito | Se añadió por moda | Aplicar la matriz y retirar |

Los dos más graves son perder información y atrapar al lector. Un control que impide salir con el teclado deja sin libro a quien depende de él. Una actividad que solo existe como efecto, sin explicación en texto, roba contenido a quien no puede usarla.

## Autoevaluación

**1. ¿Qué pregunta precede a cualquier tecnología?**

<details><summary>Respuesta</summary>

Para qué: qué podrá hacer o comprender el lector que no podría con una página bien hecha.

</details>

**2. ¿Por qué no puedes suponer que un script se ejecutará?**

<details><summary>Respuesta</summary>

Los sistemas de lectura implementan los scripts de forma distinta, los restringen o no los ejecutan.

</details>

**3. ¿Qué es la mejora progresiva?**

<details><summary>Respuesta</summary>

Construir contenido completo, luego presentación y por último interacción opcional, de modo que al fallar una capa superior nada se pierda.

</details>

**4. ¿Qué necesita un vídeo informativo?**

<details><summary>Respuesta</summary>

Subtítulos, transcripción o alternativa textual, descripción de lo visual relevante, controles y un respaldo cuando no se reproduce.

</details>

**5. ¿Por qué preferir controles nativos?**

<details><summary>Respuesta</summary>

Ya traen manejo por teclado, rol y estado que las tecnologías de apoyo conocen; reconstruirlos suele quedar incompleto.

</details>

**6. ¿Cómo debe comunicarse un resultado correcto o incorrecto?**

<details><summary>Respuesta</summary>

Con texto que explique, no solo con color o sonido, y de forma que la tecnología de apoyo lo anuncie o reciba el foco.

</details>

**7. ¿Cuándo sería razonable retirar una interacción?**

<details><summary>Respuesta</summary>

Cuando aporta poco, excluye a una parte del público o su mantenimiento supera su valor.

</details>

**8. ¿Qué datos puede implicar un cuestionario y qué prudencia exige?**

<details><summary>Respuesta</summary>

Respuestas e identidad, quizá de menores; recoger lo mínimo, informar, tener base legal y, si es posible, no enviar nada.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Libro enriquecido | enhanced ebook | Libro digital con medios o interacciones añadidos |
| Mejora progresiva | progressive enhancement | Construir de lo básico a lo opcional |
| Script ligado al contenedor | container-constrained script | Script que solo afecta a una zona concreta |
| Respaldo | fallback | Contenido alternativo cuando algo no se puede mostrar |
| Foco | focus | Elemento que recibirá la acción del teclado |
| Transcripción | transcript | Texto con lo dicho y lo relevante que suena o se ve |
| Subtítulos | captions | Texto sincronizado con el audio de un vídeo |
| Región de estado | status region | Zona cuyos cambios se anuncian a la tecnología de apoyo |
| Narración ramificada | branching narrative | Relato cuyo camino depende de decisiones |

## Evidencia y criterio de aceptación

El artefacto es un prototipo de un elemento interactivo con alternativa accesible y pruebas en dos lectores.

Lista de verificación:

- Objetivo escrito y ligado al lector.
- Versión estática completa, funcional sin script.
- Controles nativos con nombre claro y teclado.
- Resultado comunicado en texto y anunciado.
- Alternativa para cualquier audio o vídeo.
- Registro de dos lectores con versión y fecha.
- Decisión final razonada.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Efecto sin propósito, sin alternativa ni pruebas |
| Suficiente | Alternativa completa, teclado y dos lectores probados |
| Sólido | Además, prueba con una persona usuaria, peligros declarados y plan de mantenimiento |

## Límites

No enseñamos programación en profundidad ni el desarrollo de aplicaciones. El soporte de scripts, medios y ARIA cambia entre lectores y versiones: nada de lo que probaste hoy está garantizado mañana. Verifica las especificaciones y la documentación de cada plataforma vigente.

Derechos: cada audio, vídeo, música o biblioteca de código que incluyas necesita licencia compatible; guarda la prueba. No copies contenidos de otros libros. Uso de IA: si generas voces, imágenes o código, revisa todo y declara; el código generado puede fallar en accesibilidad sin avisar. Ética: cuando el público incluye menores o personas vulnerables, la privacidad manda sobre la analítica.

### ¿Puedo reutilizar una actividad web ya hecha?

A veces, pero un EPUB no es un navegador completo. Lo que dependa de un servidor, de la red o de funciones restringidas puede fallar. Trátalo como un desarrollo nuevo y pruébalo de cero.

### ¿Cómo declaro los peligros?

Revisa cada medio y animación: destellos, movimiento y sonido. Si después de comprobarlo no hay ninguno, puedes declararlo así; si no lo revisaste, no afirmes que no los hay. El metadato de peligros tiene que salir de una inspección real, capítulo por capítulo, y repetirse cuando añadas un medio nuevo. Anota en el registro de pruebas qué archivos miraste y con qué fecha, para que la declaración tenga respaldo cuando alguien pregunte.

### ¿La interacción sustituye una clase o un tutor?

No. Puede dar práctica y corrección inmediata, pero solo sobre lo que diseñaste. Di qué hace y qué no.

### ¿Cómo pruebo si no tengo muchos dispositivos?

Elige al menos dos programas de lectura distintos, en dos sistemas si puedes, y uno que se sepa que no ejecuta scripts para comprobar la vía estática. Anota qué no pudiste probar. Una declaración honesta del alcance de las pruebas vale más que la impresión de haberlo probado todo.

## Fuentes

- W3C, EPUB 3.3, apartados sobre scripts, medios y respaldos. Qué respalda: contextos de script, declaración de contenido con scripts y respaldos. (oficial, consultada el 2026-12-26)
- W3C, Web Content Accessibility Guidelines 2.2. Qué respalda: criterios de teclado, foco, nombre y rol, mensajes de estado, destellos y tamaño de objetivos. (sugerida, no consultada en esta versión)
- W3C, EPUB Accessibility 1.1. Qué respalda: metadatos de peligros y declaración de conformidad. (oficial, consultada el 2026-12-26)
- W3C, WAI-ARIA y ARIA Authoring Practices. Qué respalda: patrones de controles y regiones de estado. (sugerida, no consultada en esta versión)
- DAISY Consortium, materiales sobre medios e interacción accesibles. Qué respalda: buenas prácticas en libros enriquecidos. (sugerida, no consultada en esta versión)

## Conexiones y siguiente paso

Se apoya en «EPUB reflowable y fixed layout», en «Estructura semántica y orden de lectura» y en «Lectores de pantalla y pruebas con usuarios». Se relaciona con el bloque de adaptación, transmedia y narrativa multiformato, donde la interacción es una decisión narrativa, y con el de edición educativa, técnica y especializada, donde las actividades tienen su propia lógica.

La siguiente clase, «DRM, marca de agua y protección», cambia de pregunta: cómo se protege un libro digital sin dejar fuera a quien lo compró.

---

<div align="center">

**[← Clase 26.17](../../26/17/README.md) · [📘 Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.19 →](../../26/19/README.md)**

[⏮ Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [Bloque 27 ⏭](../../../partes/27-metadatos-identificadores-y-descubribilidad.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
