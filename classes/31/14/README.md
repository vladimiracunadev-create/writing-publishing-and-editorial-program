<div align="center">

# 📗 Clase 31.14 — Subtitulado y adaptación cultural

**Bloque 31 · Localización, traducción e internacionalización · clase 14 de 20**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 31.13](../../31/13/README.md) · [📘 Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 31.15 →](../../31/15/README.md)**

[⏮ Bloque 30](../../../partes/30-bibliotecologia-catalogacion-y-preservacion.md) · [Bloque 32 ⏭](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md)

</div>

---

**Roles que más usan esta parte:** [Traductor/a literario](../../../roles/traductor-literario.md) · [Gerente de derechos y licencias](../../../roles/gerente-derechos-licencias.md) · [Asesor/a de propiedad intelectual](../../../roles/asesor-propiedad-intelectual.md)

## Antes de empezar

De las clases del bloque traes el hábito de decidir qué sobrevive en una traducción y de anotar el costo de cada decisión. De Localización de libros: más allá de traducir traes la lista de elementos localizables: referencias, unidades, imágenes, tono. En esta clase las aplicas a un medio donde el tiempo y el espacio son duros: el vídeo subtitulado, y también la viñeta y el texto gráfico, donde el globo tiene el tamaño que tiene. No hace falta que sepas editar vídeo; sí que puedas reproducir un clip y anotar tiempos.

El caso conductor es el de Hugo Lanza, personaje inventado. La editorial donde trabaja prepara un tráiler de un libro ilustrado y una entrevista de un minuto con la autora, hablada en inglés, para su público en español. Hugo transcribe todo, lo traduce con cuidado y lo pega como subtítulos. Cuando ve el resultado, no se puede leer: hay tres líneas en pantalla, algunas duran medio segundo y una broma sobre un programa de televisión que nadie de su público conoce deja al espectador en silencio. Hugo tradujo las palabras y olvidó el reloj.

Vas a producir dos archivos: `clip-subtitulado.srt`, con los subtítulos de un clip de un minuto, y `adaptaciones.md`, con tus criterios de síntesis y una lista de las adaptaciones culturales con su razón.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar por qué subtitular exige condensar y qué elementos se conservan primero.
2. Segmentar y temporizar subtítulos de manera legible, con criterios declarados.
3. Calcular la velocidad de lectura de un subtítulo y ajustar lo que la exceda.
4. Distinguir subtítulos para personas oyentes de subtítulos para personas sordas o con dificultades auditivas.
5. Decidir cuándo mantener, explicar, sustituir u omitir una referencia cultural.
6. Revisar un clip terminado detectando errores que no se ven en el archivo de texto.

## Por qué importa

El contenido audiovisual y gráfico acompaña cada vez más a los libros: tráileres, entrevistas, clases, adaptaciones, webcómics. Un libro bien traducido presentado con subtítulos ilegibles transmite descuido. Y el problema no es solo de imagen: para muchas personas, los subtítulos son la única vía de acceso al sonido.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Tiempo de lectura | Se lee en la ventana que dura la imagen | Sin tiempo no hay comprensión |
| Condensación | Se conserva sentido con menos palabras | El habla es más rápida que la lectura |
| Segmentación | Se cortan líneas por unidades de sentido | El ojo lee por grupos |
| Accesibilidad | Se describe lo sonoro relevante | Incluye a quien no oye |
| Adaptación cultural | Se ajusta lo que el público no reconoce | Conserva el efecto |

## La idea, paso a paso

### Leer mientras miras

El espectador hace tres cosas a la vez: mira la imagen, escucha o intenta escuchar y lee. Cada subtítulo compite por atención con la escena. Por eso el objetivo no es transcribir todo lo que se dice, sino entregar, en el tiempo disponible, lo que se necesita para entender y sentir la escena.

Esto explica por qué la síntesis no es traición. El habla espontánea tiene muletillas, repeticiones, reformulaciones y frases sin terminar. La imagen y el tono de voz ya comunican parte de la información. Un subtítulo que reproduce cada «bueno, o sea, yo diría que» obliga a leer mucho para saber poco.

Contraejemplo: condensar hasta borrar la personalidad. Si un personaje habla con rodeos porque está nervioso, eliminar todos sus titubeos cambia quién es. La regla es conservar lo que tiene función y quitar lo que no. Para saberlo, necesitas ver la escena.

### Los parámetros y de dónde salen

El subtitulado trabaja con límites: cuántos caracteres por línea, cuántas líneas, cuánto dura cada subtítulo, cuántos caracteres por segundo se pueden leer. No hay un único número universal; cada cliente, emisora o plataforma fija los suyos, y conviene pedirlos por escrito antes de empezar.

Como ejemplo real de una guía pública, la de Netflix para español establece un máximo de 42 caracteres por línea y dos líneas, con una velocidad de lectura de hasta 17 caracteres por segundo en programas para adultos y 13 en programas infantiles. Su guía general indica una duración mínima de cinco sextos de segundo y máxima de siete segundos por subtítulo. Son reglas de esa plataforma en la fecha consultada, no leyes de la lectura; verifica vigencia y usa las del cliente que tengas. Te sirven como punto de partida razonado para practicar.

Los números no sustituyen el juicio. Un subtítulo que cumple el límite pero parte un nombre de su apellido sigue siendo malo.

### Calcular la velocidad de lectura

La velocidad en caracteres por segundo se calcula dividiendo los caracteres del subtítulo, incluidos espacios y puntuación según la convención que hayas declarado, entre su duración en segundos.

Ejemplo ficticio. El subtítulo «No pensé que fuera a quedarme tanto tiempo.» tiene 43 caracteres. Si dura 2 segundos, la velocidad es 21,5 caracteres por segundo: demasiado para un límite de 17. Tienes dos caminos: alargar la duración, si la imagen lo permite, hasta al menos 2,6 segundos; o condensar. «No creí que me quedaría tanto.» tiene 30 caracteres y en 2 segundos da 15. Elegiste el segundo camino porque el plano cambia a los 2 segundos.

Observa que la condensación conserva la idea de sorpresa ante la duración. Si escribieras «No creí quedarme», perderías «tanto tiempo», que era el punto.

### Segmentar: dónde cortar

La segmentación decide qué va en cada línea y en cada subtítulo. La regla general es cortar en los límites naturales de la frase: después de la puntuación, antes de una conjunción, entre sujeto y predicado cuando es posible. Lo que conviene evitar es separar artículo y sustantivo, preposición y su término, verbo auxiliar y principal, nombre y apellido.

Antes: «La semana pasada conocí a la / profesora que me enseñó a escribir.» Después: «La semana pasada conocí / a la profesora que me enseñó a escribir.» La segunda línea tiene 40 caracteres y está dentro del límite; la primera dejaba un artículo colgado.

Cuando hay dos hablantes en un mismo subtítulo, se indica con un guion por cada uno, con las convenciones que pida el cliente. En la guía citada, el guion va seguido de un espacio y solo hay un hablante por línea.

![Secuencia de cinco pasos para crear un subtítulo: ver y entender la escena, segmentar, condensar, temporizar y revisar viendo el vídeo](../../../assets/diagramas/clases/31-14-1.svg)

El flujo muestra por qué no basta con traducir una transcripción: primero entiendes la escena, después decides los cortes y solo al final compruebas viendo. La flecha es simplificada; en la práctica vuelves atrás muchas veces, sobre todo entre condensar y temporizar.

### Temporizar

La entrada del subtítulo debe coincidir con el comienzo del habla o ligeramente después, y la salida, con un tiempo razonable de lectura que no invada la siguiente intervención. Importan también los cambios de plano: un subtítulo que se mantiene a través de un corte puede hacer que el espectador lo relea. Muchos programas permiten ajustar a los fotogramas; en una práctica, basta con décimas de segundo.

El formato **SRT** es de los más sencillos para practicar: un número, la línea de tiempo de entrada y salida, el texto y una línea en blanco. No guarda estilos complejos ni posiciones finas. Existen otros formatos, como WebVTT, pensado para la web, o formatos basados en XML para entornos profesionales. Pide siempre el formato que requiere el destino.

### Cambios de plano, silencios y ritmo

La temporización no es solo aritmética. El cine y el vídeo tienen un ritmo propio de montaje, y el subtítulo debe respetarlo. Cuando un texto permanece en pantalla mientras la imagen salta a otro plano, muchos espectadores vuelven a leerlo desde el principio, como si fuera nuevo. Por eso es habitual intentar que la salida coincida con el corte o quede claramente antes o después, según la norma del cliente.

Los silencios también dicen cosas. Si un personaje tarda dos segundos antes de confesar algo, adelantar el subtítulo con la confesión destruye el suspense: el espectador la lee antes de oírla. En esos casos, divide el texto y deja que la segunda parte aparezca cuando se pronuncia. La regla puede formularse así: el subtítulo no debe saber más que la escena en ese momento.

El caso contrario son los diálogos muy rápidos. Cuando dos personas se pisan las frases, no hay tiempo para todo. Elige la línea que hace avanzar la escena, conserva quién dice qué y omite las interjecciones. Si las dos líneas importan, usa un subtítulo de dos hablantes con guiones.

### Cifras, unidades, canciones y lenguaje fuerte

Las cifras ahorran espacio frente a las palabras, pero siguen la convención del cliente. Las unidades plantean la misma decisión de localización que en un libro: convertir millas en kilómetros ayuda, salvo que la distancia sea parte de la identidad de la escena o aparezca escrita en un cartel. Las cifras redondeadas en el habla («unos cincuenta») no deben convertirse en cifras falsamente exactas.

Las canciones son un caso de permisos además de traducción. Las letras están protegidas, y subtitularlas o traducirlas puede requerir autorización específica. Si la canción es esencial para la trama, se traduce su sentido sin pretender cantarlo; si es fondo, basta con indicarlo en la versión accesible. No copies letras ajenas en tus materiales de práctica.

El lenguaje fuerte pide atención a la intensidad y al público. Algunos clientes piden moderarlo, otros exigen fidelidad. Escrito, un insulto suele pesar más que dicho, y esa asimetría puede justificar un término algo más suave que conserve la función. Sea cual sea la decisión, debe ser constante en todo el material y estar anotada.

### Coherencia en series y colecciones

Si subtitulas una serie de entrevistas o varios vídeos de una colección, la coherencia vale tanto como en una novela. Mantén una ficha con nombres, cargos, títulos de libros, fórmulas de tratamiento y decisiones culturales. Un espectador que ve el segundo vídeo y encuentra el mismo título traducido de otra forma pensará que se trata de otra obra. Los títulos de libros deben coincidir con los que figuran en las ediciones publicadas en el idioma de llegada.

La ficha conviene que sea la misma que usa la traductora del libro. Así, la autora habla en el vídeo de sus personajes con los mismos nombres que el lector encontrará en las páginas. Es un detalle pequeño que el público nota cuando falla.

### Subtítulos y subtítulos para personas sordas

Los subtítulos tradicionales para oyentes en otro idioma transmiten el diálogo y el texto relevante en pantalla. Los **subtítulos para personas sordas o con dificultades auditivas** incluyen además lo que se oye y se necesita para entender: quién habla cuando no se ve, sonidos significativos, música, risas, el tono cuando cambia el sentido. Las pautas de accesibilidad web del W3C definen los subtítulos o «captions» como alternativas sincronizadas para el habla y para la información sonora relevante, y señalan que en algunos países se les llama igualmente «subtítulos».

Las consecuencias son prácticas. Un golpe en la puerta que explica por qué el personaje calla debe aparecer: «[golpes en la puerta]». Un fondo musical irrelevante no necesita descripción. El criterio es la función en la historia, no la lista de todos los ruidos.

No confundas la traducción con la accesibilidad. Un vídeo en español con subtítulos para hispanohablantes sordos no es un vídeo traducido, y un vídeo traducido con subtítulos para oyentes no es accesible para quien no oye.

### Subtitular, doblar o superponer voz

Subtitular conserva la voz original y cuesta relativamente poco, a cambio de exigir lectura y condensación. El **doblaje** sustituye la voz y obliga a ajustar la duración, los movimientos de boca y la interpretación; su costo y complejidad son mayores. La **voz superpuesta**, frecuente en documentales y entrevistas, deja oír la voz original al fondo mientras otra la traduce.

![Comparación en tres columnas entre subtitulado, doblaje y voz superpuesta, con lo que conserva y lo que sacrifica cada una](../../../assets/diagramas/clases/31-14-3.svg)

Las tres columnas muestran qué se pierde en cada caso; no hay un ganador. La elección depende del público, de la tradición del mercado, del presupuesto y de la finalidad. Para el tráiler de Hugo, subtitular es razonable; para un público infantil que aún no lee con fluidez, probablemente no.

### La hoja de encargo

Casi todos los problemas de un subtitulado nacen de preguntas que nadie hizo al principio. Antes de tocar el vídeo, escribe una hoja de encargo de una página. Debe decir quién verá el material y dónde, si será con sonido o en silencio, como ocurre a menudo en los móviles; qué variedad de español se espera; si hace falta una versión accesible además de la traducida; qué límites de líneas, caracteres y velocidad se aplican; qué formato de archivo pide el destino; si los subtítulos irán incrustados en la imagen o en un archivo aparte; y quién aprueba y en qué plazo.

La diferencia entre incrustados y en archivo aparte merece atención. Los incrustados se ven igual en todas partes, pero no se pueden apagar, traducir a otro idioma ni adaptar al tamaño de pantalla, y un error obliga a volver a exportar el vídeo. El archivo aparte es editable y accesible a las preferencias de cada espectador, pero depende de que la plataforma lo muestre bien. Si puedes, conserva siempre el archivo de texto aunque publiques la versión incrustada.

En los formatos verticales de redes sociales, los botones y textos de la propia aplicación tapan parte de la imagen. Comprueba en un teléfono real que el subtítulo no queda cubierto ni se sale de la zona visible. Las proporciones y las zonas seguras varían según la plataforma y cambian con el tiempo: verifícalas al publicar.

### Referencias culturales

Una referencia cultural es cualquier elemento que se entiende porque el público comparte un contexto: un programa, un personaje, una comida, una festividad, un refrán, un sistema escolar. Las estrategias habituales son mantenerla, explicarla brevemente, sustituirla por otra de efecto similar, generalizarla («un concurso de televisión») u omitirla.

La decisión depende de dos preguntas: ¿el público la reconoce? y ¿la escena la necesita? La matriz siguiente las cruza.

![Cuatro cuadrantes que cruzan si el público reconoce la referencia con si es esencial para la escena, para decidir mantener, explicar, sustituir u omitir](../../../assets/diagramas/clases/31-14-2.svg)

Úsala como primera aproximación. No capta las consideraciones políticas o éticas, por ejemplo cuando sustituir una referencia borra un contexto que importa, ni la continuidad: si la referencia reaparece más adelante o está en la imagen, sustituirla puede romper la coherencia. Si el objeto que se menciona se ve en pantalla, no puedes cambiarlo por otro.

### El humor

El humor es la prueba más exigente. Un juego de palabras depende de una coincidencia del idioma de origen; una broma sobre una persona famosa depende de un conocimiento compartido. La pregunta útil es qué efecto se busca: ¿una sonrisa, un alivio, una crítica? Si el efecto puede conservarse con otra broma coherente con la escena, se sustituye y se anota. Si no, una frase neutra honesta es mejor que un chiste forzado.

Contraejemplo: poner una referencia muy local del público de llegada en un personaje que vive en otro país. El espectador se pregunta cómo conoce ese programa. La adaptación no debe mentir sobre dónde ocurre la historia.

### Texto en pantalla y texto gráfico

No todo lo que hay que traducir se oye. Carteles, mensajes de teléfono, títulos de capítulo y leyendas pueden necesitar subtítulo, siempre que no solape la voz. Decide una prioridad: si el cartel es esencial y coincide con el diálogo, quizá convenga un subtítulo en otra posición, si el formato lo permite.

En cómics y libros ilustrados, el globo tiene un tamaño fijo y la onomatopeya forma parte del dibujo. El texto traducido suele ser más largo o más corto que el original. Puedes condensar, ajustar el cuerpo dentro de lo legible, redibujar el globo si tienes permiso y presupuesto, o añadir una nota para una onomatopeya integrada. Cambiar el dibujo requiere autorización del titular: la adaptación gráfica es también cuestión de derechos.

### Onomatopeyas, rotulación y orden de lectura

Las onomatopeyas son lenguaje y dibujo a la vez. Un golpe, un ladrido o un timbre se representan de forma distinta en cada lengua, y a veces están pintados dentro de la imagen, con color y perspectiva. Hay tres caminos: redibujar, añadir una pequeña traducción junto al original o dejarlo tal cual si el público lo entiende. La decisión depende de cuánto pesa en la narración y de lo que permite el contrato.

La rotulación tiene sus propias reglas: el tipo de letra comunica tono, los tamaños indican volumen de voz y los globos encadenados marcan el orden. Si el nuevo texto no cabe con la letra original, no reduzcas sin medida: la lectura se vuelve incómoda, sobre todo para lectores jóvenes. Es preferible condensar con la autora o la editora, o pedir un ajuste de dibujo.

El orden de lectura también viaja. En las historietas que se leen de derecha a izquierda, como muchas japonesas, convertir el orden invirtiendo las viñetas altera la composición del dibujo: letreros al revés, personajes zurdos que no lo eran. Muchas ediciones en otros idiomas conservan el orden original y explican cómo leer. Es una decisión de editorial y de licencia, que se pacta antes.

### Probar con quien va a leer

El mejor criterio final es observar a alguien que no conoce el material. Muéstrale el clip una sola vez, sin pausas, y pregúntale qué entendió, quién habló y qué le hizo gracia. Si no recuerda una información importante, quizá el subtítulo fue demasiado rápido; si se ríe en otro sitio, quizá la broma cambió de lugar.

No confundas esta prueba con una encuesta: dos o tres personas no representan a un público. Sirve para descubrir fallos evidentes, no para certificar calidad. Para la versión accesible, lo adecuado es que participen personas sordas o con dificultades auditivas, con respeto por su tiempo y remunerándolas cuando corresponde.

### Derechos y permisos

Subtitular o doblar un contenido ajeno suele requerir autorización, igual que traducir un libro. La entrevista de una autora, la música de un tráiler o las imágenes de una adaptación tienen titulares. Confirma qué puedes usar y en qué territorios y plataformas antes de publicar. No es asesoría legal; la respuesta depende de la ley aplicable y de los contratos.

### Trabajar con la persona que habla

En una entrevista, la autora puede haber usado expresiones que desea conservar, o nombres que necesitan una forma precisa. Pide la lista de nombres y términos, verifica la transcripción y, si el contenido es sensible, acuerda si puede revisar. La condensación nunca debe cambiar lo que dijo: es el límite que separa resumir de poner palabras en su boca.

### Cuánto cuesta en tiempo y cómo planificarlo

Un minuto de vídeo no es un minuto de trabajo. Hay que verlo varias veces, transcribir, traducir, condensar, temporizar, calcular, revisar y corregir. No existe una proporción fija, porque depende de la densidad del habla, de la calidad del sonido, de la cantidad de referencias y de tu práctica. La forma honesta de presupuestar es medir: cronometra cuánto tardas en el primer minuto de un proyecto, separa las tareas y usa tu propio dato como base, añadiendo margen para la revisión de otra persona y para los cambios que pida el cliente.

Ten presente también el orden de las aprobaciones. Si la autora revisa la transcripción antes de que traduzcas, evitas traducir frases que luego cambiará. Si aprueba el texto antes de temporizar, no rehaces tiempos. Cada vuelta atrás después de la temporización cuesta más que en el papel, porque un cambio de dos palabras puede obligar a mover todo lo que viene después. Fija por escrito cuántas rondas de cambios están incluidas y qué ocurre con las siguientes.

## Ejemplo guiado

### Caso 1: un fragmento de la entrevista

Texto ficticio. La autora dice en inglés algo cuya traducción literal sería: «Bueno, la verdad es que, cuando empecé el libro, no tenía ni la menor idea de que me iba a llevar, no sé, casi cuatro años, ¿sabes?, y eso que yo pensaba que era un librito pequeño.»

Paso 1: identificar lo esencial: no imaginaba que tardaría casi cuatro años; creía que era un libro pequeño. Muletillas: «bueno, la verdad es que», «no sé», «¿sabes?».

Paso 2: dividir en dos subtítulos. Primero (00:00,000 a 00:03,000): «Cuando empecé, no imaginaba / que me llevaría casi cuatro años.» La segunda línea tiene 33 caracteres. Total: 60 caracteres, 3 segundos, 20 por segundo. Excede los 17.

Paso 3: ajustar. La autora tarda cuatro segundos y medio en decirlo, así que puedo dar 4 segundos al primero: 15 por segundo. Segundo (00:04,100 a 00:06,300): «Y yo creía que era un librito.» Son 30 caracteres en 2,2 segundos: unos 13,6 por segundo.

Antes: un bloque de cuatro líneas. Después: dos subtítulos legibles que conservan la sorpresa y la autoironía.

### Caso 2: la broma del concurso

La autora dice que terminó el manuscrito «con menos tiempo que un concursante» de un programa que en el público español no se conoce. La imagen no muestra el programa. La referencia no es esencial, pero sirve para dar un tono ligero. Opciones: generalizar («contrarreloj, como en un concurso»), sustituir por un programa local (descartado: ella no lo conoce y sería inventar lo que dijo) u omitir. Hugo escribe «Lo terminé contrarreloj, como en un concurso.» y anota en `adaptaciones.md` que se perdió el nombre del programa y por qué.

### Caso 3: sonido relevante

En el tráiler, antes de una frase, se oye cerrarse un libro y el personaje dice «Se acabó». En la versión para personas sordas se añade «[libro que se cierra]»; en la versión traducida para oyentes, no hace falta. Hugo genera dos archivos y los nombra con claridad.

### Caso 4: dos hablantes que se interrumpen

Escena ficticia: la entrevistadora dice «¿Y entonces abandonaste el proyecto?» mientras la autora responde «No, no, jamás, solo lo guardé un tiempo». Hay 2,5 segundos. Todo junto no cabe con holgura. Paso 1: identificar qué hace avanzar: la pregunta sobre abandono y la corrección. Paso 2: usar un subtítulo con dos guiones: «- ¿Abandonaste el proyecto? / - No, solo lo guardé.» La primera línea tiene 27 caracteres y la segunda 21, 48 en total; en 3 segundos serían unos 16 por segundo, así que se pide prolongar medio segundo si el plano lo permite. Antes: un subtítulo de 70 caracteres ilegible. Después: el conflicto se entiende y se conserva quién dijo qué. Se pierde «jamás», que añadía énfasis, y queda anotado.

### Caso 5: el cartel que importa

En el vídeo aparece un cartel con el nombre de una biblioteca y, a la vez, la autora habla de su infancia. Ambos textos compiten. Hugo decide que el nombre de la biblioteca solo importa porque la autora la menciona dos frases después, de modo que no subtitula el cartel en ese momento y asegura que el nombre quede claro cuando lo dice. Anota la decisión. Si el cartel fuera la única información sobre el lugar, habría que darle prioridad y condensar la voz.

### Lo que anota la hoja de decisiones

Al final de los casos, Hugo tiene una tabla con cuatro columnas: minuto, texto de partida, solución y razón. En una fila escribe que cambió «concursante» por una fórmula general; en otra, que dejó el nombre de la biblioteca sin subtitular en su primera aparición; en otra, que alargó un subtítulo medio segundo. Esa tabla permite que la autora o la editora discutan decisiones concretas sin revisar el vídeo entero, y sirve de memoria cuando meses después alguien pida otra versión. También muestra lo que se perdió, que es parte honesta del trabajo y protege de la ilusión de que la traducción fue completa.

## Práctica

**Taller: subtitular un minuto.** Materiales: un clip de un minuto del que tengas derecho de uso (grabado por ti o con licencia abierta), un editor de subtítulos o un editor de texto, y una hoja de cálculo. Tiempo estimado: tres horas.

1. (20 min) Mira el clip tres veces. Anota quién habla, qué se ve y qué sonidos importan.
2. (30 min) Transcribe el diálogo en la lengua de partida.
3. (40 min) Traduce y condensa; marca lo que eliminas y por qué.
4. (30 min) Segmenta y temporiza.
5. (20 min) Calcula en la hoja los caracteres por línea y por segundo. Corrige los que excedan tus límites declarados.
6. (20 min) Ve el clip con los subtítulos, sin sonido y después con sonido, y corrige.
7. (20 min) Redacta la lista de adaptaciones con la razón de cada una.

Entregables: `clip-subtitulado.srt` y `adaptaciones.md`, con los parámetros usados y la fecha en que consultaste la guía.

### Antes de entregar: una pasada con lista

Antes de cerrar, recorre el archivo con preguntas fijas. ¿Hay subtítulos que se solapan en el tiempo? ¿Alguno dura menos del mínimo o más del máximo declarado? ¿Algún nombre aparece escrito de dos maneras? ¿Se ha perdido una negación al condensar? Esta última merece atención especial, porque al recortar una frase es fácil que desaparezca un «no» o un «apenas» y el sentido se invierta sin que la línea suene rara. Compara cada subtítulo condensado con lo dicho, no solo con su traducción literal. Comprueba también que el archivo se abre en el reproductor de destino con los acentos y signos correctos: un fallo de codificación convierte las tildes y las aperturas de interrogación en símbolos extraños, y es un error que se ve en cada línea.

## Ejercicios

### 1. Condensa

Reduce a un máximo de 34 caracteres: «Yo, la verdad, es que no sé si voy a poder llegar a tiempo mañana». **Criterio:** conserva duda, plazo y primera persona. *Solución posible:* «No sé si llegaré a tiempo mañana.»

### 2. Calcula

Un subtítulo de 58 caracteres dura 3 segundos. Calcula la velocidad y propón dos soluciones. **Criterio:** operación correcta y soluciones distintas. *Solución:* unos 19,3 caracteres por segundo; alargar a 3,5 segundos o condensar a unos 50 caracteres.

### 3. Segmenta

Divide en dos líneas: «Mi hermana y yo crecimos en una casa llena de libros que nadie leía». **Criterio:** no separas artículo de sustantivo ni preposición de su término. *Pista:* el relativo es un buen punto de corte.

### 4. Matriz

Elige cuatro referencias de una película o cómic y colócalas en los cuadrantes. **Criterio:** cada una con decisión y costo.

### 5. Sonidos

Escribe los subtítulos para personas sordas de una escena inventada con un teléfono que suena fuera de plano. **Criterio:** describes solo lo que tiene función.

### 6. Globo fijo

Tienes un globo para 28 caracteres y una frase de 41. Propón tres salidas. **Criterio:** cada una con costo y si requiere permiso.

### 7. Suspense

Un personaje tarda en revelar un nombre. Escribe cómo repartirías la frase «Fui yo quien escribió la carta» en el tiempo. **Criterio:** la revelación no aparece antes de pronunciarse y cada parte es legible. *Solución:* dividir en dos subtítulos y sincronizar el segundo con el momento de la confesión.

### 8. Ficha de serie

Construye una ficha de cinco entradas para una serie de entrevistas sobre un mismo libro. **Criterio:** incluye nombres, título publicado, tratamiento y una decisión cultural con su razón.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Tres líneas en pantalla | Transcripción completa sin condensar | Sintetizar y repartir en más subtítulos |
| Subtítulos que desaparecen antes de leerse | No se calcula la velocidad | Alargar o condensar |
| Cortes que rompen la frase | Ajuste por longitud, no por sentido | Cortar en límites sintácticos |
| Referencia que nadie entiende | Se trasladó sin pensar en el público | Aplicar la matriz y documentar |
| Personaje que cita cosas que no conoce | Adaptación excesiva | Respetar el mundo de la historia |
| Subtítulos sin sonidos para sordos | Se confundió traducir con accesibilidad | Crear versión accesible |

El fallo más común es el primero, y nace de una idea comprensible: que más palabras son más fidelidad. En pantalla ocurre lo contrario. El más serio, en accesibilidad, es llamar accesibles a subtítulos que solo traducen diálogos.

## Autoevaluación

1. ¿Por qué condensar no es necesariamente traicionar?

<details><summary>Respuesta</summary>

Porque el habla trae repeticiones y la imagen comunica parte; el objetivo es entregar en el tiempo disponible lo necesario, conservando sentido y personalidad.

</details>

2. ¿Cómo calculas la velocidad de lectura?

<details><summary>Respuesta</summary>

Caracteres del subtítulo, con la convención declarada de espacios y puntuación, divididos entre su duración en segundos.

</details>

3. ¿Qué límites deberías pedir al cliente?

<details><summary>Respuesta</summary>

Caracteres por línea, número de líneas, velocidad máxima, duración mínima y máxima, formato de archivo y convenciones de puntuación.

</details>

4. ¿En qué se diferencian los subtítulos para sordos?

<details><summary>Respuesta</summary>

Incluyen la información sonora relevante y, cuando hace falta, quién habla; no solo el diálogo.

</details>

5. ¿Cuándo sustituirías una referencia?

<details><summary>Respuesta</summary>

Cuando el público no la reconoce, la escena la necesita, no está visible en imagen ni se repite de forma que la sustitución rompa la coherencia.

</details>

6. ¿Qué no puedes hacer al condensar una entrevista?

<details><summary>Respuesta</summary>

Cambiar lo que la persona dijo o atribuirle una opinión que no expresó.

</details>

7. ¿Por qué revisar el clip sin sonido?

<details><summary>Respuesta</summary>

Para comprobar que los subtítulos se leen a tiempo y se entienden por sí mismos, como los verá quien no oye.

</details>

8. ¿Qué permiso podrías necesitar para redibujar un globo?

<details><summary>Respuesta</summary>

La autorización del titular del material gráfico; depende del contrato y de la ley aplicable.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Subtítulo | Subtitle | Texto sincronizado que traduce o transcribe lo dicho |
| Subtítulos para sordos | SDH, captions | Texto sincronizado con diálogo y sonidos relevantes |
| Velocidad de lectura | Reading speed | Caracteres por segundo que exige un subtítulo |
| Segmentación | Segmentation | Reparto del texto en líneas y subtítulos |
| Temporización | Timing, spotting | Fijación de entradas y salidas |
| Condensación | Condensation | Reducción del texto conservando sentido |
| Doblaje | Dubbing | Sustitución de las voces |
| Voz superpuesta | Voice-over | Voz traducida sobre la original |
| SRT | SubRip | Formato de texto simple para subtítulos |
| Referencia cultural | Cultural reference | Elemento que depende de un contexto compartido |

## Evidencia y criterio de aceptación

**Artefacto:** `clip-subtitulado.srt` y `adaptaciones.md`.

Lista de verificación:

- Declara los parámetros usados, su origen y fecha.
- Ningún subtítulo excede los límites declarados sin justificación.
- Las líneas no rompen unidades de sentido.
- Existe una lista de adaptaciones con razón y pérdida.
- El clip se revisó viéndolo, con y sin sonido.
- Se indica si la versión es para oyentes o accesible.

Rúbrica breve:

- **Insuficiente:** transcripción sin síntesis, tiempos imposibles o referencias sin tratar.
- **Suficiente:** legible, coherente y con criterios básicos.
- **Sólido:** además, justifica cada adaptación, documenta pérdidas, separa accesibilidad de traducción y señala permisos.

## Límites

Esta clase no forma a una subtituladora profesional ni a un director de doblaje. Los parámetros dependen del cliente y cambian; los citados son de una guía concreta consultada en la fecha indicada. Las convenciones de guiones, cursivas y puntuación difieren entre países y medios. Los derechos de audiovisual, música e imagen dependen de la ley aplicable y de contratos; no es asesoría legal.

Las herramientas de transcripción y traducción automática producen borradores con errores de nombres, negaciones y cortes; revisa todo y declara su uso. No subas grabaciones de personas a servicios cuyas condiciones no conozcas. La accesibilidad no termina en los subtítulos: también hay audiodescripción y transcripciones, que aquí no se desarrollan.

### ¿Debo traducir las groserías?

Traduce su función y su intensidad, considerando que en texto escrito pueden sonar más fuertes que habladas. Sigue las normas del cliente y anota la decisión.

### ¿Los subtítulos automáticos de las plataformas me sirven?

Sirven como borrador de transcripción. Fallan con nombres propios, acentos, solapamientos y puntuación, y no deciden qué condensar. Corrígelos viendo el vídeo, y nunca publiques sin esa revisión si el contenido representa a tu editorial o a una persona real.

### ¿Debo subtitular la música de fondo?

En la versión accesible, solo si tiene función: anticipa un peligro, marca un recuerdo o explica una reacción. Si no, una descripción breve al inicio puede bastar, o nada.

### ¿Qué hago si no entiendo una frase del audio?

No la adivines. Escucha con auriculares, pide el guion o pregunta a quien habló. Si sigue siendo ininteligible, márcalo en tu hoja y decide con la persona responsable si se indica como inaudible o se omite.

### ¿Puedo superar el límite por un caso justificado?

Solo si el cliente lo permite y lo documentas; mejor condensar que normalizar excepciones.

### ¿Sirve la misma traducción para el subtítulo y para la transcripción publicada?

No conviene. La transcripción para leer con calma puede conservar lo que el subtítulo tuvo que quitar, y ofrece otra vía de acceso a quien prefiere texto. Prepárala como documento propio, con los hablantes identificados, y deja claro que la versión en pantalla está condensada.

## Fuentes

- Netflix, guía de estilo de texto temporizado para español (castellano y latinoamericano). https://partnerhelp.netflixstudios.com/hc/en-us/articles/217349997-Castilian-Latin-American-Spanish-Timed-Text-Style-Guide Qué respalda: caracteres por línea, líneas, velocidad de lectura y guiones de esa plataforma. (oficial, consultada el 2026-12-26)
- Netflix, requisitos generales de la guía de texto temporizado. https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements Qué respalda: duración mínima y máxima. (oficial, consultada el 2026-12-26)
- W3C, *Understanding Success Criterion 1.2.2: Captions (Prerecorded)*. https://www.w3.org/WAI/WCAG22/Understanding/captions-prerecorded.html Qué respalda: contenido de los subtítulos accesibles. (oficial, consultada el 2026-12-26)
- Díaz Cintas, Jorge y Remael, Aline. *Audiovisual Translation: Subtitling*, Routledge. Qué respalda: técnicas y criterios de subtitulado. (sugerida, no consultada en esta versión)
- UNE 153010, norma española sobre subtitulado para personas sordas. Qué respalda: convenciones de accesibilidad en España. (sugerida, no consultada en esta versión)

## Conexiones y siguiente paso

Esta clase aplica los criterios de Localización de libros: más allá de traducir a un medio con límites de tiempo, y se conecta con el bloque de guion, dramaturgia y escritura audiovisual, donde el diálogo se escribe para ser oído. La siguiente, Traducción asistida (TAO) y memorias de traducción, deja el vídeo y vuelve al volumen de texto: cómo las herramientas te ayudan a mantener la coherencia cuando hay miles de segmentos y muchas repeticiones.

---

<div align="center">

**[← Clase 31.13](../../31/13/README.md) · [📘 Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 31.15 →](../../31/15/README.md)**

[⏮ Bloque 30](../../../partes/30-bibliotecologia-catalogacion-y-preservacion.md) · [Bloque 32 ⏭](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
