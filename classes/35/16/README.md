<div align="center">

# 📗 Clase 35.16 — Accesibilidad en audio

**Bloque 35 · Audiolibro y oralidad · clase 16 de 18**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 35.15](../../35/15/README.md) · [📘 Bloque 35](../../../partes/35-audiolibro-y-oralidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 35.17 →](../../35/17/README.md)**

[⏮ Bloque 34](../../../partes/34-psicologia-del-lector.md) · [Bloque 36 ⏭](../../../partes/36-propiedad-intelectual-y-derechos.md)

</div>

---

**Roles que más usan esta parte:** [Narrador/a de audiolibros y actor/actriz de voz](../../../roles/narrador-audiolibros.md) · [Director/a de audiolibro y productor/a de audio](../../../roles/director-produccion-audio.md)

## Antes de empezar

De Metadatos y archivos de audio traes la organización por capítulos y los nombres ordenados. De Adaptar un texto para el oído, las decisiones sobre tablas, imágenes y notas. De Producción casera: equipo y espacio, la preferencia por una voz limpia. Aquí esas decisiones se miran desde la persona que escucha, o que no puede escuchar.

El caso es inventado. La tía Amalia, que casi no ve, recibe *Oficios del muelle* en una carpeta con catorce archivos. No puede saber cuál es el primero, porque el reproductor los lee como una ristra de números. Cuando encuentra el capítulo de las redes, oye «véase el cuadro» y nada más. Su vecino Eusebio, que es sordo y quería leer las historias de su propio oficio, no tiene ninguna alternativa escrita.

Tu producto es `accesibilidad-audiolibro.md`: una lista de verificación aplicada a tu capítulo, con transcripción y navegación probadas.

Las normas citadas fueron consultadas el 26 de diciembre de 2026. Qué obligaciones legales existen para un producto concreto depende del país y del tipo de obra y de entidad; esto no es asesoría legal.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Describir barreras distintas que encuentran personas ciegas, con baja visión, con dificultades de lectura y sordas.
2. Diseñar una navegación por capítulos que se entienda sin ver.
3. Convertir elementos no verbales en descripciones útiles.
4. Elaborar y revisar una transcripción.
5. Comprobar controles de reproducción y velocidad.
6. Probar con personas y con herramientas, y registrar resultados.
7. Declarar con honestidad qué se logró y qué no.

## Por qué importa

Para mucha gente el audio es la puerta de entrada a los libros. Pero que algo suene no lo hace accesible. Un archivo sin capítulos obliga a recorrer horas; un cuadro sin describir deja un hueco; un reproductor cuyos botones no se anuncian no se puede usar. Y el audio, por sí solo, excluye a quien no oye.

La accesibilidad añadida al final cuesta más y queda peor: hay que regrabar, reordenar y rehacer. Decidida en el guion, casi todo es preparación.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Navegación | Capítulos identificados y ordenados | Permite elegir y retomar |
| Descripción | Lo visual se dice en palabras | Evita pérdidas de contenido |
| Transcripción | Alternativa en texto | Da acceso sin oír |
| Controles | Pausa, velocidad, salto | Cada persona escucha a su manera |
| Claridad | Voz sin competencia sonora | Menos esfuerzo para entender |
| Pruebas | Con personas y sus herramientas | Descubren lo que la lista no ve |

## La idea, paso a paso

### No hay un solo oyente

Una persona ciega experta puede escuchar a gran velocidad y navegar con soltura si la estructura existe. Alguien que perdió visión hace poco quizá no domine el lector de pantalla. Una persona con baja visión usa la pantalla ampliada. Una con dislexia puede preferir oír mientras sigue el texto. Una con dificultades de atención puede necesitar saltos breves y marcas. Una persona sorda no usa el audio en absoluto, y una con hipoacusia puede usarlo si la voz es nítida y sin música debajo.

![Cuatro grupos de personas usuarias con su barrera principal ante un audiolibro y el apoyo que la reduce](../../../assets/diagramas/clases/35-16-1.svg)

La matriz resume barreras frecuentes. Sostiene que una sola solución no basta. Deja de valer si se toma como retrato de individuos: la discapacidad es diversa, se combina y cada persona tiene sus recursos. Pregunta en lugar de suponer.

### Navegar sin ver

La navegación empieza en el archivo. Cada capítulo, una unidad, con número y título reales: «03 Las redes», no «audio_final_3». El orden de reproducción debe ser el del libro y no depender de cómo ordene cada aparato los nombres; usa números con ceros delante. El título de la pista, en los metadatos, coincide con lo que dice la voz al empezar.

Cada capítulo comienza anunciándose. Si es largo, considera divisiones con un anuncio breve. Di al principio de la obra cuántos capítulos hay y qué materiales la acompañan. Los créditos y avisos deben ser localizables y saltables.

El W3C publicó en 2020 una recomendación llamada Audiobooks, que describe un formato con un manifiesto donde se declaran el orden de lectura, las duraciones, la portada y metadatos de accesibilidad. No todos los canales lo usan, y conviene conocerlo como referencia de lo que una buena estructura expresa.

### Decir lo que se ve

Para cada imagen, tabla, gráfico, mapa o esquema pregunta: ¿qué función cumple? Si informa, describe la información; si decora, basta omitirlo sin anunciarlo; si es central, puede necesitar una explicación larga.

Una **tabla** no se lee celda a celda. Anuncia qué contiene, cuántas columnas y cuál es la conclusión, y lee las cifras agrupadas de manera que se puedan retener. Ofrece además la tabla en un documento accesible.

**Ejemplo ficticio.** En lugar de «véase el cuadro», Nadia dice: «Sigue un cuadro con las tres medidas de malla que usaba Amalia. La más fina, para la sardina; la mediana, para la caballa; la más ancha, para el congrio. El cuadro completo está en el documento que acompaña al libro». La oyente sabe lo esencial y dónde hallar el resto.

Los cambios que el ojo percibe, como cursivas con sentido, una carta dentro del texto o un cambio de narrador, también se señalan. Las notas se integran o se agrupan con un criterio anunciado. No describas con adjetivos tuyos lo que la obra no dice.

### La voz y el fondo

Para quien tiene dificultades de audición, la música o el ambiente bajo la voz pueden volverla ininteligible. Las pautas WCAG 2.2 incluyen un criterio, de nivel AAA, sobre audio con voz: que no haya fondo, que se pueda apagar o que esté al menos 20 decibelios por debajo de la voz. Está pensado para contenido web y es un buen objetivo de referencia también aquí. Si hay dramatización, puede ofrecerse una versión solo de voz.

### Velocidad y control

Muchas personas cambian la velocidad. Eso lo aporta el reproductor, y tu parte es un audio que aguante: dicción clara, pausas reales, sin compresión agresiva. Escucha tu capítulo a una vez y media y comprueba que se entiende.

Si publicas en tu web, el reproductor es tu responsabilidad. No debe arrancar solo sin forma de detenerlo, ya que las WCAG piden control para audio automático de cierta duración. Sus botones necesitan nombre que el lector de pantalla anuncie, manejo con teclado, foco visible, tamaño suficiente y contraste. Debe recordar o permitir encontrar dónde se quedó, o al menos dar acceso por capítulos.

### La transcripción

Las WCAG, para contenido solo de audio pregrabado en la web, piden en nivel A una alternativa que presente información equivalente, con algunas excepciones. En un audiolibro, la alternativa natural suele ser el propio libro en formato accesible, siempre que coincida con lo que se oye. Si la versión de audio se adaptó, abrevió o dramatizó, el libro impreso no es equivalente: hace falta la transcripción del guion grabado, con las descripciones añadidas y, en una dramatización, quién habla y qué sonidos importan.

Una transcripción útil tiene encabezados por capítulo, orden correcto, texto seleccionable y no imágenes de texto, idioma declarado y descripciones. Se revisa contra el audio. Una generada automáticamente es un borrador: hay que corregir nombres, puntuación y omisiones.

La **sincronización** entre texto y audio, como permite EPUB con superposiciones multimedia, ayuda a quien sigue ambos. Requiere herramientas y lectores que la admitan; comprueba antes de prometerla.

Atención a los derechos: ofrecer texto es ofrecer la obra escrita. Debe estar permitido por tu acuerdo. El Tratado de Marrakech facilita ejemplares en formatos accesibles para personas ciegas, con baja visión u otras dificultades para leer impresos, mediante excepciones que cada país incorpora con sus condiciones; no cubre por sí solo cualquier distribución ni, en particular, a las personas sordas.

### Antes de pulsar reproducir

El acceso empieza en la ficha. Debe decir si es íntegro o adaptado, quién narra, si la voz es sintética, la duración, si hay música, qué materiales accesibles incluye y cómo obtenerlos. Las instrucciones de descarga deben poder seguirse con un lector de pantalla. Un enlace que diga «descargar transcripción» vale más que un «aquí».

### Las capas juntas

![Cinco capas desde el audio comprensible hasta las pruebas con personas usuarias, pasando por estructura, alternativa textual y reproductor](../../../assets/diagramas/clases/35-16-2.svg)

Las capas muestran que cada nivel se apoya en el anterior. Sostienen que de poco sirve una buena transcripción si no se puede encontrar, o buenos capítulos si no se entiende la voz. Dejan de valer como certificación: cumplir las cinco en tu lista no prueba que una persona concreta pueda usar el producto.

### Probar con personas

Define tareas: encontrar el capítulo tres, pausar y retomar, subir la velocidad, hallar el cuadro, abrir la transcripción. Pide a personas usuarias que las hagan con sus propios aparatos, sin guiarlas. Anota dónde se detienen. Remunera o reconoce su tiempo, pide consentimiento y no recojas datos de salud que no necesites.

Si aún no puedes, prueba tú con el lector de pantalla del sistema y con la pantalla apagada. Sirve para encontrar fallos gruesos y **no** equivale a la experiencia de quien lo usa a diario. Dilo así en tu informe.

![Ciclo de cuatro fases: preguntar a quienes usarán, diseñar desde el guion, probar con ellos y corregir y documentar](../../../assets/diagramas/clases/35-16-3.svg)

El ciclo coloca la pregunta antes del diseño. Sostiene que la accesibilidad no es una fase final. Deja de valer si la consulta es decorativa: pedir opinión y no poder cambiar nada gasta la buena voluntad de la gente.

### Declarar con honestidad

No escribas «totalmente accesible». Di lo comprobado: «Capítulos con título, cuadro descrito, transcripción revisada. Probado con lector de pantalla por el equipo; pendiente prueba con personas usuarias. Sin versión sincronizada». Ofrece una forma de avisar problemas.

### Qué es un lector de pantalla y qué espera encontrar

Un **lector de pantalla** es un programa que comunica por voz o en braille lo que hay en la pantalla: textos, botones, encabezados, enlaces. La persona no mira y elige; recorre elementos, salta entre encabezados, pide la lista de enlaces y activa controles con gestos o teclas. Todo eso depende de que la información esté declarada. Un botón dibujado sin nombre se anuncia como «botón», y nadie sabe qué hace. Un título que solo se ve grande, sin estar marcado como encabezado, no aparece en la lista de encabezados.

La voz del lector de pantalla y la de tu audiolibro pueden sonar a la vez. Por eso el audio no debe empezar solo al abrir una página, y los controles de pausa tienen que ser de los primeros elementos que se encuentren. Si quieres ver de qué se trata, activa el lector de tu teléfono, aprende el gesto para desactivarlo antes de empezar y prueba a reproducir tu capítulo desde una carpeta con los ojos cerrados.

### La página donde se ofrece la obra

Si distribuyes desde tu sitio, la página forma parte del producto. Debe tener un encabezado claro con el título, la información de la obra en texto y no dentro de una imagen de portada, una descripción alternativa de la portada, el fragmento de muestra con controles accesibles, el enlace a la transcripción junto al audio y un proceso de compra o descarga que se pueda completar con teclado. Los formularios necesitan etiquetas y mensajes de error que expliquen qué corregir.

Evita las trampas habituales: comprobaciones que solo se resuelven mirando imágenes, tiempos límite cortos, ventanas emergentes que roban la posición y enlaces repetidos con el mismo texto que llevan a sitios distintos. Si dependes de una tienda ajena, prueba su proceso y anota los obstáculos; puedes ofrecer una vía alternativa, como un correo de contacto.

### Dificultades de lectura, memoria y atención

El audio suele presentarse como solución para la dislexia y otras dificultades lectoras, y puede serlo, pero no para todo el mundo ni en cualquier forma. Escuchar exige retener, y una voz que avanza sin referencias pierde a quien se distrae o necesita volver atrás. Ayudan los capítulos cortos o las divisiones anunciadas, un resumen breve de dónde estamos cuando hay saltos, los nombres repetidos en lugar de pronombres lejanos y la posibilidad de retroceder unos segundos.

No simplifiques el texto de una obra literaria sin permiso ni lo presentes como equivalente. Una versión de lectura fácil es una adaptación distinta, con sus criterios y sus destinatarios, y requiere autorización y revisión con ellos.

### Varias lenguas en la misma obra

Los fragmentos en otra lengua necesitan una decisión para el audio y otra para el texto. En el audio, pronunciarlos con cuidado y, si la obra no los traduce, respetar esa elección o añadir una aclaración acordada con el autor. En la transcripción, marcar el idioma del fragmento cuando el formato lo permite, para que un lector de pantalla pueda cambiar de voz y no lo lea con las reglas del español.

### Preparar la transcripción paso a paso

Parte del guion de grabación aprobado, no del manuscrito. Quita las marcas internas, como respiraciones, avisos para el técnico o indicaciones de ritmo, y conserva lo que forma parte de la obra oída. Después escucha el audio final completo con el texto delante y corrige cada diferencia: cambios decididos en sala, palabras omitidas, frases repetidas que se eliminaron. Añade los encabezados de capítulo iguales a los títulos de las pistas.

Decide qué haces con lo que no son palabras. En una narración sencilla casi no habrá nada. En una pieza dramatizada, identifica a quien habla y anota entre corchetes los sonidos que aportan información: «[se cierra una puerta]», «[deja de oírse el motor]». No anotes cada ruido; anota los que el oyente usa para entender. La música se menciona cuando significa algo.

Exporta en un formato con estructura real, como un documento con estilos de encabezado, una página web o un EPUB, y prueba a saltar de capítulo en capítulo con el lector de pantalla. Un PDF hecho de imágenes no sirve. Ponle fecha y la versión de audio a la que corresponde, porque al sustituir un archivo habrá que actualizarla.

### Actualizar sin romper

Cada corrección de audio toca varias cosas: el archivo, la duración declarada, la transcripción, quizá la sincronización y la ficha. Incluye esa cadena en tu procedimiento de cambios. La descoordinación es difícil de ver para quien produce y muy evidente para quien sigue el texto mientras escucha.

Conserva los nombres y el orden de las pistas al reemplazar. Si cambias la división en capítulos, avisa: quien había llegado a la mitad puede perder su sitio.

### Cuánto describir

Hay dos fallos opuestos. El primero es callar: la imagen desaparece y el oyente no sabe que existía. El segundo es inundar: tres minutos de detalles sobre una fotografía que ilustraba una idea de una frase. Una buena descripción responde primero a qué es y para qué está, y luego da los detalles que el texto usa. Si puede haber interés en más, se ofrece en el documento complementario.

Redacta las descripciones con la persona autora o con quien conozca el material. Identificar a alguien en una foto, interpretar una expresión o decidir qué color importa son afirmaciones, y pueden ser falsas. Cuando no se sabe quién aparece, se dice que no se sabe. Sé coherente con los términos que usa la obra y no cambies el registro: la descripción suena como parte del libro, aunque se distinga como añadido si el autor así lo quiere.

Los mapas y esquemas piden pensar en recorrido. En vez de describir posiciones sueltas, ofrece un orden: desde el muelle hacia el norte, primero la lonja, después los varaderos y al final la escuela. Los gráficos se resumen con su tendencia y sus valores clave. Las líneas de tiempo se convierten en secuencia.

**Ejemplo ficticio.** La portada muestra unas manos anudando. La descripción breve dice: «Portada: las manos de una mujer mayor anudan una red verde». No añade que son manos cansadas ni que el día es frío, porque nada de eso está comprobado.

### Accesibilidad desde el contrato y el presupuesto

Si la transcripción, la prueba con usuarios o las descripciones no están en el encargo, nadie las hará. Escríbelas como entregables, con responsable, plazo y pago. Acuerda con la persona autora que las descripciones se incorporen y quién las aprueba. Comprueba que el permiso sobre la obra alcanza para publicar el texto junto al audio o entregarlo a quien lo pida. Y reserva tiempo entre la grabación final y la publicación para las pruebas; si el calendario termina en la exportación, las pruebas serán lo primero que desaparezca.

Cuando el presupuesto es pequeño, ordena las medidas por el daño que evita cada una. Sin orden ni títulos, la obra es casi inmanejable. Sin las descripciones, se pierde contenido. Sin texto, hay personas que quedan fuera por completo. La sincronización mejora mucho la experiencia de algunas y cuesta más. Declara qué quedó para después y no lo llames completo.

### Recoger avisos y responder

La accesibilidad no termina al publicar. Ofrece una vía de contacto que sea ella misma accesible: un correo escrito en texto, por ejemplo, además de cualquier formulario. Responde en un plazo razonable, agradece el aviso y distingue lo que puedes corregir pronto de lo que depende de un tercero. Si alguien necesita el contenido de un cuadro hoy, envíalo en texto mientras arreglas el archivo.

Lleva un registro de avisos y de cambios. Con el tiempo muestra patrones, como un reproductor concreto que desordena las pistas, y te da criterios para el siguiente título.

### Lo que la ley puede pedir

En varios lugares existen normas que exigen accesibilidad a ciertos productos, servicios o entidades, entre ellas algunas que alcanzan a los libros electrónicos y a las tiendas en línea, con excepciones y calendarios propios. Si te aplican depende del país, del tamaño y tipo de organización y del producto. Averígualo con una fuente oficial o asesoramiento antes de afirmar que cumples o que estás exento. Aunque no te obliguen, los criterios sirven para decidir mejor.

### Cómo escribir la lista de verificación

Una lista útil convierte cada intención en algo que otra persona pueda comprobar. «Buena navegación» no se puede marcar; «cada pista lleva número de dos cifras y el título del capítulo, y la voz dice ese título al empezar» sí. Junto a cada punto escribe cómo se comprueba, quién lo hizo, cuándo, con qué aparato y el resultado, que puede ser cumple, no cumple, no aplica o no probado. «No probado» es una respuesta honrada y distinta de «cumple».

Agrupa los puntos por momento: antes de grabar, al editar, al exportar, al publicar y después. Así cada persona ve su parte y los fallos se detectan donde todavía es barato arreglarlos. Revisa la lista tras cada prueba con usuarios: si descubren algo que no estaba, se añade; si un punto nunca detecta nada ni protege de un riesgo, se simplifica.

### Errores de una primera lista

La primera versión suele copiar criterios pensados para una web y aplicarlos sin filtro, o marcar como cumplido lo que solo se supone. Escuchar con auriculares en tu mesa no prueba que se entienda en una cocina con ruido; tener un documento de texto no prueba que se pueda navegar; que un programa diga que no encuentra errores no prueba que alguien lo haya usado. Escribe qué prueba cada comprobación y qué no.

### Entregar en manos, no solo en línea

No todas las personas compran en una tienda ni saben descargar archivos. Para un libro de interés local puede haber que pensar en otras vías: un préstamo a través de la biblioteca, un aparato sencillo ya cargado que se presta, una sesión para aprender a usar la aplicación o la ayuda de un familiar. Cada vía tiene que respetar los permisos y los acuerdos de distribución, así que confírmalo antes. Una ficha impresa en letra grande, con un teléfono de contacto, puede ser el primer paso de acceso para alguien que no navega.

Las instrucciones de uso merecen el mismo cuidado que la obra. Que sean breves, con un paso por frase, y grabadas también en audio. Deben explicar cómo empezar, detener, volver atrás, cambiar de capítulo y retomar al día siguiente. Pruébalas entregándolas a alguien y sin intervenir; donde pregunte, la instrucción está incompleta.

### Preguntar sin cargar

Quienes viven con una discapacidad reciben a menudo peticiones de opinión gratuitas y sin consecuencias. Si les pides ayuda, di cuánto tiempo llevará, qué se hará con lo que digan, si hay pago o reconocimiento y cuándo verán los cambios. Ofrece formatos cómodos para responder, por voz, por mensaje o en persona. Acepta que digan que no. Y después cuéntales qué se cambió y qué no, con la razón.

Evita, además, tratar a una sola persona como representante de un colectivo. Lo que a una le resulta cómodo puede estorbar a otra. Sus observaciones son muy valiosas para encontrar fallos, no para proclamar que la obra ya sirve a todos.

### Comprobar los archivos como los recibirá la gente

Antes de dar nada por probado, copia el paquete final a un aparato distinto del de producción, sin tus carpetas ni tus programas. Ábrelo como lo abriría una persona nueva. Comprueba que las pistas aparecen en orden, que los títulos se leen completos en una pantalla pequeña, que no quedaron archivos sobrantes y que la transcripción se abre sin programas especiales. Repítelo en al menos una segunda aplicación de audio, porque cada una ordena y muestra la información a su manera, y anota en la guía de uso lo que hayas observado.

### Ritmo, sonido y comodidad

La comodidad de escucha también es acceso. Cambios bruscos de volumen obligan a tocar los controles una y otra vez, algo costoso para quien los maneja con dificultad. Los golpes, silbidos o efectos estridentes pueden ser dolorosos para personas sensibles al sonido o con audífonos. Los silencios muy largos hacen pensar que el archivo terminó o se estropeó. Mantén niveles parejos entre capítulos, avisa de un sonido intenso si la obra lo necesita y revisa la escucha con auriculares y con altavoz pequeño.

El ritmo de narración no tiene que ser lento para ser accesible. Una dicción clara con pausas en los finales de idea se adapta mejor a distintas velocidades que una lectura arrastrada, que al acelerarse sigue siendo confusa y a velocidad normal cansa. Deja que cada persona elija con su reproductor.

### Cuando algo no se puede resolver

Habrá límites reales: un canal que no admite documentos complementarios, una aplicación que desordena las pistas, un permiso que no alcanza para publicar el texto. Escribe el límite, a quién afecta, qué alternativa ofreces y cuándo volverás a mirarlo. Si la alternativa es pedir algo por correo, comprueba que alguien contesta. Ocultar el problema deja a la persona descubrirlo después de pagar o de dedicar una tarde a intentarlo.

### Formar al equipo

Quienes graban, editan y publican no necesitan ser especialistas, pero sí haber visto una vez cómo se usa el resultado. Una sesión breve en la que alguien recorra una carpeta de audio con la pantalla apagada cambia más decisiones que un documento de normas. Después de esa sesión, los nombres de archivo y los anuncios de capítulo dejan de parecer un capricho. Dejad por escrito tres o cuatro reglas propias, con un ejemplo de cada una, y revisadlas al incorporar a alguien nuevo.

## Ejemplo guiado

### Caso 1: la carpeta de Amalia

Todo es ficticio.

**Paso 1.** Preguntan a Amalia qué usa: un teléfono con lector de pantalla y una aplicación de música.

**Paso 2.** Renombran archivos con dos cifras y título, completan metadatos y número de pista.

**Paso 3.** Nadia graba un anuncio inicial: número de capítulos y aviso de que hay un documento con los cuadros.

**Paso 4.** Reemplazan «véase el cuadro» por la descripción, en un repaso.

**Paso 5.** Preparan la transcripción a partir del guion v3, la cotejan con el audio y corrigen dos frases cambiadas en sala.

**Paso 6.** Con el permiso de Julián, Eusebio recibe el texto accesible.

**Paso 7.** Amalia prueba: encuentra los capítulos, pero en su aplicación el orden salta porque mezcla con otras canciones. Se le ofrece una lista ordenada y se anota la limitación.

### Caso 2: una tabla mal dicha

Primera versión: se leen doce cifras seguidas. Nadie recuerda ninguna. Segunda: «La tabla compara capturas de tres años. Lo que importa es que bajaron cada año; las cifras exactas están en el documento». Se conserva la conclusión del autor, se comprueba con él y no se inventa ninguna.

### Caso 3: la prueba con dos personas

Sigue siendo un caso inventado. Teresa invita a Amalia y a Eusebio, les explica qué va a observar y les pide permiso para tomar notas. A cada uno le da tareas, no instrucciones.

Amalia debe escuchar el capítulo de las redes, detenerlo, volver diez minutos después y encontrar el pasaje de las mallas. Encuentra el capítulo por el título. Al volver, su aplicación empieza desde el principio, y tarda en hallar el pasaje. No es un fallo de los archivos, pero conduce a dos cambios útiles: anunciar dentro del capítulo las partes con una frase y sugerir en la guía de uso una aplicación que recuerde la posición, probada antes por ella.

Eusebio debe localizar en el texto lo que se cuenta sobre el congrio. Lo consigue, y pregunta quién habla en un fragmento de entrevista: en el audio se distinguía por el cambio de tono y en la transcripción no hay ninguna marca. Se añade el nombre. Ninguna de las dos cosas estaba en la lista de verificación. Se anota quién probó, con qué, qué se cambió y qué queda pendiente, sin publicar datos personales.

### Qué enseñan estos casos

Lo común a los tres casos es que la mejora apareció al observar una tarea y no al preguntar si todo estaba bien. Elige una tarea pequeña, mira cómo se hace y cambia una cosa cada vez. Después vuelve a comprobarla con la misma persona, si quiere, y con otra que no conozca los archivos. Lo que funciona para quien ya aprendió el camino puede seguir siendo un obstáculo para quien llega por primera vez, con otro aparato, otra aplicación o menos experiencia con el lector de pantalla.

## Práctica

### Taller: lista de verificación aplicada

**Materiales.** Tu capítulo, su guion, un teléfono con lector de pantalla, al menos una persona probadora si es posible.

**Tiempo.** Unas dos horas y media.

1. **Inventario de elementos visuales (20 minutos).**
2. **Nombres, orden y anuncios (25 minutos).**
3. **Transcripción y cotejo (40 minutos).**
4. **Escucha acelerada (10 minutos).**
5. **Prueba de tareas (35 minutos).**
6. **Correcciones y declaración (20 minutos).**

**Entregables.** `accesibilidad-audiolibro.md`, la transcripción y el registro de pruebas.

## Ejercicios

### 1. Tres barreras

Para tres perfiles, describe una barrera de tu capítulo.

**Criterio:** barrera observable y solución. **Pista:** evita generalidades como «mejorar la accesibilidad».

### 2. Describir una imagen

Describe la misma fotografía para un catálogo y para una historia.

**Criterio:** cambia según la función. **Solución comentada:** en el catálogo importan objeto y medidas; en la historia, lo que el texto comenta.

### 3. Navegar a ciegas

Apaga la pantalla y busca el segundo capítulo.

**Criterio:** registras pasos y tropiezos. **Pista:** repite con otro reproductor.

### 4. Cotejo

Compara transcripción y audio de dos minutos.

**Criterio:** lista cada diferencia. **Pista:** hazlo primero sin mirar, escribiendo lo que oyes.

### 5. Declaración

Escribe la de tu capítulo.

**Criterio:** dice lo probado, lo pendiente y el contacto. **Pista:** quita «totalmente».

### 6. La página de la obra

Recorre con el teclado, sin ratón, la página donde ofrecerías tu capítulo hasta reproducirlo y descargar la transcripción.

**Criterio:** anotas cada punto donde pierdes el foco, no sabes qué activa un control o no puedes continuar. **Pista:** si todavía no tienes página, dibuja el orden de los elementos y el texto exacto de cada botón y enlace.

### 7. Puntos comprobables

Reescribe tres intenciones vagas como puntos de lista.

**Criterio:** cada uno dice qué se comprueba, cómo y con qué resultado posible. **Pista:** si dos personas pueden marcarlo de forma distinta, aún es vago.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Archivos sin orden | Nombres internos | Numerar y titular |
| «Véase la figura» | Texto no adaptado | Describir o resumir |
| Transcripción automática sin revisar | Prisa | Cotejar completa |
| Impreso ofrecido como equivalente | Se olvidan cambios | Transcribir lo grabado |
| Música bajo la voz | Gusto de producción | Bajar, quitar o versión limpia |
| «Es audio, ya es accesible» | Idea incompleta | Revisar barreras por perfil |

El error de fondo es diseñar para una persona imaginada. Se corrige preguntando a personas reales.

## Autoevaluación

**1. ¿Es accesible un audiolibro por ser audio?**

<details><summary>Respuesta</summary>

No necesariamente: puede carecer de navegación, descripciones o controles, y excluye a quien no oye si no hay texto.

</details>

**2. ¿Cuándo no basta el libro impreso como alternativa?**

<details><summary>Respuesta</summary>

Cuando el audio se adaptó, abrevió o dramatizó, o cuando el texto no está en formato accesible.

</details>

**3. ¿Cómo se trata una tabla?**

<details><summary>Respuesta</summary>

Anunciando su contenido y conclusión, agrupando cifras y ofreciendo la tabla en texto accesible.

</details>

**4. ¿Sustituye tu prueba con lector de pantalla a la de una persona usuaria?**

<details><summary>Respuesta</summary>

No. Encuentra fallos gruesos, pero no reproduce su experiencia.

</details>

**5. ¿Qué cubre el Tratado de Marrakech?**

<details><summary>Respuesta</summary>

Excepciones para formatos accesibles destinados a personas con ceguera, discapacidad visual u otras dificultades para acceder al texto impreso, según la ley de cada país.

</details>

**6. ¿Qué debe decir la ficha?**

<details><summary>Respuesta</summary>

Si es íntegro, quién narra o si es voz sintética, duración, materiales accesibles y cómo obtenerlos.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Accesibilidad | accessibility | Que personas con distintas capacidades puedan usar algo. |
| Transcripción | transcript | Versión en texto de lo que se oye. |
| Lector de pantalla | screen reader | Programa que comunica la pantalla por voz o braille. |
| Alternativa textual | text alternative | Texto que cumple la función de un contenido no textual. |
| Superposición multimedia | media overlay | Sincronización de audio y texto en EPUB. |
| Navegación | navigation | Forma de moverse entre partes. |
| Hipoacusia | hearing loss | Disminución de la audición. |

## Evidencia y criterio de aceptación

El artefacto es la lista de verificación de accesibilidad del audiolibro, con transcripción y navegación probadas.

Lista de verificación:

- Capítulos numerados, titulados y anunciados.
- Elementos visuales descritos.
- Transcripción cotejada.
- Voz clara a velocidad alta.
- Controles comprobados si publicas reproductor.
- Ficha informativa y contacto.
- Registro de pruebas con sus límites.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Navegación | Archivos sueltos | Ordenados y titulados | Probada con personas usuarias |
| Texto | Ausente | Transcripción revisada | Estructurada y, si procede, sincronizada |
| Honestidad | «Accesible» | Lista de lo hecho | Con pendientes y plan |

## Límites

Una lista de verificación recoge lo que ya sabemos que puede fallar. No anticipa la combinación de un aparato, una aplicación, una discapacidad y un hábito concretos, ni garantiza que alguien disfrute la obra. Tampoco sustituye el trabajo de especialistas cuando el proyecto es institucional, educativo o de amplia difusión, donde un fallo afecta a muchas personas y puede haber obligaciones formales. Tómala como un punto de partida que se corrige con cada prueba y con cada aviso recibido.

No cubre lengua de signos, braille ni certificación de conformidad, ni las obligaciones legales de tu país. Las WCAG se redactaron para contenido web y se usan aquí como referencia. Los reproductores de terceros están fuera de tu control.

Sobre inteligencia artificial: transcripciones y descripciones automáticas pueden inventar u omitir; revísalas y declara su uso. Sobre ética: no uses a personas con discapacidad como imagen de campaña sin permiso. Sobre derechos: el texto y las adaptaciones necesitan autorización o una excepción aplicable.

### ¿Y si no tengo presupuesto para todo?

Empieza por lo que más impide usar la obra: orden y títulos, descripciones y texto. Declara lo que falta y ponle fecha.

### ¿Basta con ofrecer una voz sintética que lea el libro electrónico?

Para algunas personas un libro electrónico bien estructurado, leído con sus propias herramientas, es justo lo que prefieren, porque controlan voz y velocidad y pueden pasar al braille. Para otras, una narración humana es lo que hace llevadera una obra larga. No son excluyentes. Pregunta a quienes quieres servir y no presentes la opción más barata como la preferida por ellos sin haberlo comprobado.

### ¿Quién responde de la accesibilidad?

Una persona con nombre, aunque las tareas se repartan. Sin responsable, cada una supone que otra revisó los títulos, las descripciones o la transcripción.

### ¿La versión accesible debe venderse aparte?

Conviene que las mejoras estén en la versión general siempre que se pueda, porque sirven a mucha gente y evitan que alguien reciba después un producto de segunda. Cuando haga falta un material distinto, facilita obtenerlo sin trámites innecesarios ni preguntas sobre la salud que no sean imprescindibles.

### ¿Cuándo se considera terminada la lista?

Para una publicación concreta, cuando cada punto tiene un resultado anotado, los incumplimientos conocidos están corregidos o declarados con su alternativa, la transcripción coincide con los archivos finales y hay alguien que recibirá los avisos. Para el proyecto en general no termina: se revisa con la siguiente obra, con lo que se aprendió de quienes la usaron.

## Fuentes

- W3C, *Web Content Accessibility Guidelines (WCAG) 2.2*. Qué respalda: alternativa para audio pregrabado, control de audio y criterio de sonido de fondo (oficial, consultada el 2026-12-26).
- W3C, *Audiobooks* (Recomendación, 2020). Qué respalda: manifiesto, orden de lectura, duraciones y metadatos de accesibilidad (oficial, consultada el 2026-12-26).
- OMPI, resumen del Tratado de Marrakech. Qué respalda: excepciones para formatos accesibles y sus beneficiarios (oficial, consultada el 2026-12-26).
- W3C, *EPUB 3*, superposiciones multimedia. Qué respalda: sincronización de texto y audio (sugerida, no consultada en esta versión).
- W3C WAI, orientaciones sobre transcripciones. Qué respalda: qué debe incluir una transcripción (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

El marco se desarrolla en Digital publishing, EPUB y accesibilidad. La estructura de archivos viene de Metadatos y archivos de audio y las decisiones de adaptación de Adaptar un texto para el oído. Las pruebas de escucha se apoyan en Dirigir una narración.

El siguiente paso es Marketing de audiolibros. Ya tienes una obra que se puede usar. Ahora hay que lograr que quienes la querrían sepan que existe, con muestras, fichas y conversaciones que no prometan lo que no hay.

---

<div align="center">

**[← Clase 35.15](../../35/15/README.md) · [📘 Bloque 35](../../../partes/35-audiolibro-y-oralidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 35.17 →](../../35/17/README.md)**

[⏮ Bloque 34](../../../partes/34-psicologia-del-lector.md) · [Bloque 36 ⏭](../../../partes/36-propiedad-intelectual-y-derechos.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
