<div align="center">

# 📗 Clase 49.10 — Simulador: lanzamiento de un libro

**Bloque 49 · Evaluación, portafolio y simuladores · clase 10 de 12**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 49.09](../../49/09/README.md) · [📘 Bloque 49](../../../partes/49-evaluacion-portafolio-y-simuladores.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 49.11 →](../../49/11/README.md)**

[⏮ Bloque 48](../../../partes/48-etica-sostenibilidad-y-responsabilidad-editorial.md) · [Bloque 50 ⏭](../../../partes/50-carrera-innovacion-y-proyecto-final.md)

</div>

---

## Antes de empezar

Ya dirigiste una editorial simulada, respondiste a una crisis y decidiste sobre un manuscrito. Ahora llega el momento en que un libro sale al mundo. Traes de Metadatos, identificadores y descubribilidad cómo describir un libro para que se encuentre, de Marketing del libro y comunidad cómo dirigir mensajes a lectores, y de producción cómo se preparan archivos. Aquí los pones en un solo calendario, con dependencias y responsables.

El caso conductor es inventado. Editorial Peumo publicará «Cuaderno de la marea alta», un libro de crónicas de una autora ficticia, Jimena Fernández, sobre tres pueblos costeros. El equipo quiere lanzarlo coincidiendo con una feria regional, dentro de catorce semanas. La autora ya escribió en sus redes «sale el mes que viene». La imprenta pide cinco semanas. La ficha de una tienda ficticia tarda un tiempo en aparecer. Hay que decidir qué se promete, a quién y cuándo.

Todas las fechas, plazos y servicios del simulador son ficticios. Vas a producir `cronograma.md`, `ficha-metadatos.md` y `plan-comunicacion.md`.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Construir un cronograma hacia atrás desde la fecha de venta, con hitos, dependencias y responsables.
2. Distinguir fecha anunciada, de entrega y de disponibilidad.
3. Completar una ficha de metadatos coherente entre canales.
4. Diseñar mensajes veraces por canal, con un calendario de acciones.
5. Identificar riesgos y preparar planes alternativos con fecha de activación.
6. Evaluar el lanzamiento sin atribuir a la comunicación lo que no puedes comprobar.

## Por qué importa

Un lanzamiento es el punto donde todos los trabajos anteriores chocan con el calendario. Si el metadato está mal, el libro no se encuentra; si la imprenta se retrasa, se anuncia un evento sin ejemplares; si la promoción promete algo que el libro no es, los lectores se decepcionan y devuelven. Además, muchos errores de un lanzamiento se ven en público y de inmediato.

Planificar no garantiza éxito comercial. Sirve para que lo que depende de ti ocurra, para detectar pronto lo que no y para decidir con calma qué hacer.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Cronograma | Hitos hacia atrás desde la venta | Revela si la fecha es posible |
| Dependencias | Una tarea no empieza sin otra | Un retraso se propaga |
| Metadatos | Descripción única y coherente | Hace que el libro se encuentre |
| Mensajes | Adaptados por canal y veraces | Informan sin prometer de más |
| Plan B | Disparador y alternativa | Evita improvisar bajo presión |

## La idea, paso a paso

### Qué es un lanzamiento

No es un día, sino un periodo que empieza cuando se puede anunciar el libro y termina cuando se revisa qué pasó. La fecha de venta es un hito central, pero buena parte del trabajo ocurre semanas antes (metadatos, prensa, preventa) y después (seguimiento, reposición, correcciones).

El lanzamiento tampoco es solo comunicación. Si no hay ejemplares, ni ficha, ni archivo digital, ninguna campaña lo compensa. Y al revés: un libro bien producido que nadie sabe que existe tampoco llega. Por eso el simulador pide las tres piezas a la vez, el cronograma, la ficha y el plan de comunicación, y no permite que una suplante a las otras. Si una falta, las demás describen un libro que no puede encontrarse, comprarse o entregarse.

### Empezar por el final

La herramienta básica es el **cronograma inverso**: fijas la fecha de venta y vas restando lo que tarda cada tarea, con holgura. Si el total no cabe, la fecha es la que debe cambiar o el alcance, no la realidad.

Supón catorce semanas. Contando hacia atrás en semanas respecto de la venta (S0):

- S-14: texto aprobado y contrato firmado.
- S-12: cubierta aprobada y metadatos principales completos.
- S-10: ficha enviada a distribuidor y tiendas; preventa posible.
- S-8: archivo de imprenta aprobado.
- S-7: inicio de impresión (con un plazo de cinco semanas).
- S-2: recepción de ejemplares; envío a librerías.
- S0: venta.
- S+4: primer balance.

La impresión termina en S-2 solo si se inicia en S-7 y no hay retraso. Hay una sola semana de holgura entre aprobar en S-8 y empezar en S-7, y dos semanas entre la llegada del stock y la venta. Si la aprobación de cubierta se atrasa dos semanas, todo lo que depende de ella se mueve, o se consume la holgura.

Los plazos reales varían: depende de la imprenta, del formato, de la época y del distribuidor. Pide confirmación por escrito y no supongas.

![Secuencia de dependencias de un lanzamiento: archivos aprobados, metadatos cargados, producción, distribución a tiendas y, al final, comunicación y evento](../../../assets/diagramas/clases/49-10-1.svg)

La secuencia muestra que la comunicación depende de todo lo anterior. Lo que se ve es un orden de dependencias y no de calendario: la prensa puede empezar antes de la venta, pero no antes de que texto y cubierta estén aprobados. Sostiene que un retraso temprano arrastra a los demás. Deja de valer si se lee como que nada puede hacerse en paralelo: los textos de venta se pueden redactar mientras se imprime, siempre que se sepa qué puede cambiar.

### Objetivo del lanzamiento

Antes del primer hito, escribe para qué lanzas. No es lo mismo querer presentar una autora nueva a las librerías de su región, mover el fondo de la colección, o conseguir lectores previos para un segundo libro. Cada objetivo cambia canales, presupuesto y criterio de éxito. Un objetivo útil es concreto y observable: «que las librerías de los tres pueblos tengan el libro en su primera semana» o «reunir cincuenta reservas antes de la venta». Las cifras del simulador son decisiones tuyas, no promesas, y deben ir rotuladas así.

Si el objetivo no cabe en los recursos, redúcelo pronto. Un plan modesto y cumplido enseña más que uno amplio abandonado a mitad de camino.

### Dependencias y responsables

Cada tarea del cronograma lleva: nombre, duración estimada, **dependencias** (qué debe terminar antes), **responsable** (una persona, no «el equipo»), fecha límite, y cómo se sabe que terminó. La última columna evita el clásico «ya casi».

Una tarea está terminada cuando alguien la acepta. «Cubierta aprobada» significa que la persona que aprueba la aprobó por escrito, con el archivo y la versión, no que el diseñador la envió.

Busca la **ruta crítica**: la cadena de tareas sin holgura cuyo retraso mueve el final. No necesitas un programa para verla: marca las que dependen unas de otras y no tienen margen. Vigílala cada semana.

### Tres fechas

![Comparación entre la fecha de publicación anunciada, la de entrega a distribución y la de disponibilidad real en tiendas](../../../assets/diagramas/clases/49-10-2.svg)

La comparación muestra que el mismo libro tiene al menos tres fechas que se mezclan en las conversaciones. Lo que se ve es que solo la última es lo que experimenta el comprador. Sostiene que se anuncia una fecha cuando las otras dos la permiten. Deja de valer si se supone que cada canal se comporta igual: una tienda puede mostrar la ficha antes de tener stock y una librería puede tardar en recibirlo.

La preventa agrega una obligación: lo que alguien paga hoy debe entregarse cuando dijiste. Si la fecha cambia, avisa y ofrece lo que corresponda según las condiciones y la ley aplicable.

### La ficha de metadatos

Los metadatos describen el libro para que sistemas y personas lo identifiquen y encuentren. La plantilla del programa incluye: título y subtítulo, autor y roles, idioma, ISBN por formato, editorial y sello, fecha, formato y páginas, precio y moneda, clasificación temática, palabras clave, sinopsis corta y larga, biografía, derechos territoriales, accesibilidad, licencia y cubierta.

Varias reglas prácticas:

- **Cada formato** (impreso, EPUB, audio) es un producto distinto y suele necesitar su propio identificador; verifica las reglas de la agencia que asigna el ISBN en tu país.
- **Coherencia:** título, autor y fecha deben coincidir en ficha, portada, página legal y tienda.
- **Clasificación:** elige la categoría que describe el libro y no la más amplia ni la que crees que vende más; una categoría engañosa molesta al lector. Sistemas como Thema o BISAC tienen sus propios esquemas y versiones.
- **Fuente única:** una ficha aprobada de la que se copia todo, como aprendiste en el registro de errores.

Para intercambiar datos entre empresas existe **ONIX para libros**, un estándar XML mantenido por EDItEUR; su página indica la versión 3.1 como la recomendada para implementaciones nuevas, con revisiones posteriores, y que la 2.1 quedó obsoleta. No necesitas generar ONIX para el simulador, pero conviene saber que la ficha que preparas es su materia prima.

### Derechos antes de publicar

Antes de anunciar, confirma que cada elemento del libro se puede usar: texto, fotografías, ilustraciones, citas largas, tipografías de la cubierta y mapas. Un permiso pendiente es un riesgo de calendario tanto como legal, porque retrasa la cubierta y con ella la ficha. Lleva una matriz sencilla con elemento, titular, permiso, alcance y vigencia. Si el plan incluye un fragmento de lectura en la web, comprueba que el contrato con la autora lo permite. La respuesta depende del contrato y de la ley aplicable; no es asesoría legal.

Ten en cuenta también los territorios, que suelen olvidarse en los lanzamientos pequeños. Si la tienda digital vende en varios países, la ficha declara dónde puedes venderlo; declarar más de lo que tienes es un incumplimiento que se descubre tarde.

### Sinopsis y veracidad

La sinopsis vende diciendo lo cierto. Debe dejar claro de qué trata el libro, para quién y en qué género, sin revelar lo que destruye la lectura ni prometer lo que no hay. «La crónica definitiva del mar» es una afirmación que nadie puede sostener; «tres crónicas sobre oficios de la costa» se puede comprobar.

No inventes elogios ni premios. Una cita de prensa o de un lector necesita su autor, su contexto y su permiso. No pagues ni publiques reseñas falsas. La clase de ética del marketing del bloque de marketing trata esto.

### El calendario de comunicación

Cada acción tiene objetivo, público, canal, mensaje, responsable, fecha y modo de saber si ocurrió. Un esquema de la plantilla del programa: con doce semanas, metadatos y preventa; con ocho, lectores previos y ejemplares de reseña; con cuatro, nota de prensa y dossier; con una, avisos a la comunidad; en la fecha, lanzamiento y presentación; cuatro semanas después, seguimiento.

Adapta los plazos a tu escala. Los medios y las librerías trabajan con anticipación distinta, y algunos cierran su programación mucho antes de lo que imaginas: pregunta.

### Mensajes por canal

El mensaje central es uno; la forma cambia.

- **Librerías:** datos de compra (ISBN, precio, fecha, condiciones de distribución) y una razón para exhibirlo.
- **Prensa:** un ángulo informativo y verificable, contacto y material en alta resolución.
- **Lectores:** de qué trata y dónde conseguirlo, con un fragmento.
- **Comunidad propia:** el proceso, con honestidad, y cómo participar.
- **Autora:** calendario acordado, qué puede anunciar y cuándo.

El acuerdo con la autora es crucial. Si anuncia una fecha antes que tú, el plan debe prevenirlo con un calendario compartido y una frase aprobada. Si ya lo hizo, como en el caso, se corrige juntos sin reproches.

### Ejemplares de lectura previa

Antes de la venta, muchas editoriales envían ejemplares a personas que pueden reseñar o recomendar: prensa, libreras, lectores previos. Para que sirva, hace falta tiempo (quien lee necesita semanas), un archivo o ejemplar que no cambiará en lo sustancial y una indicación clara de que es una versión anterior si lo es. Si el texto aún tiene pruebas sin corregir, dilo: «copia de lectura no corregida».

Las condiciones importan. No se pide una reseña positiva a cambio del ejemplar, y quien reseña debe poder decir que lo recibió, según las normas aplicables a la publicidad y la transparencia en su país. Verifica esas reglas. Lleva una tabla: a quién, cuándo, en qué formato y qué respondió. No persigas a quien no contesta más allá de un recordatorio amable.

### Preventa: qué abre y qué cierra

La preventa permite medir interés temprano y asegurar ventas, y da a las librerías una señal. Exige que la ficha esté correcta, porque el comprador decide con ella. Decide de antemano qué pasa si cambia la fecha, el precio o el formato, y cómo se gestionan reembolsos.

No leas la preventa como pronóstico fiable de las ventas totales. Un libro con una comunidad movilizada puede concentrar compras al inicio y decaer; otro puede vender poco al principio y crecer con recomendaciones. Anota la cifra como dato de interés inicial y no como promesa.

### Librerías y distribuidores

Las librerías necesitan información con tiempo y en una forma útil: identificador, precio, fecha de disponibilidad, condiciones de devolución, distribuidor al que pedir, y por qué les conviene tener el libro. Una nota de prensa general no suele ser lo que necesitan.

Coordina con el distribuidor quién informa a quién. Si ambos escriben con datos distintos, la librería dudará de los dos. Para una feria, confirma cantidad de ejemplares, lugar de entrega, horario, quién vende y cómo se devuelve lo no vendido. Los acuerdos se ponen por escrito.

### Prensa y medios

Un medio rara vez publica solo que un libro sale: suele publicar algo que interesa a sus lectores, y el libro entra como parte de esa historia. Busca el ángulo: una efeméride local, un tema de actualidad, la historia de la investigación. No fuerces una actualidad que no existe. Ofrece a cada medio material útil: resumen de tres líneas, datos de la autora, imagen con créditos y derechos resueltos, contacto y disponibilidad.

Si ofreces una exclusiva, cumple lo pactado: no envíes lo mismo a otro medio. Registra los envíos y las respuestas y respeta los silencios.

### Comunidad y redes

La comunidad propia no es un canal de publicidad ilimitada. Ofrece algo que valga: el proceso, una lectura, una conversación. Pide acciones concretas y pequeñas, como reservar o recomendar a alguien que disfrutaría el libro. Evita la urgencia inventada («quedan pocas unidades») cuando no es cierta.

Decide qué respondes y en qué plazo. Un lanzamiento genera preguntas sobre envíos, formatos y disponibilidad; una sección de respuestas preparada ahorra horas y errores.

### El dinero del lanzamiento

Aun con presupuesto pequeño, escribe las partidas: ejemplares de lectura y envíos, diseño de piezas, local y sonido del evento, desplazamiento de la autora, publicidad si la hay, imprevistos. Contrasta con lo que el título puede aportar: en el simulador de dirección calculaste la contribución; un lanzamiento que gasta más de lo que el título puede devolver debe justificarse por otra razón, como visibilidad del fondo, y decirlo.

### Accesibilidad y formatos

Si hay edición digital, prevé la accesibilidad desde la producción y no al final. El estándar **EPUB Accessibility 1.1** del W3C pide, entre otras cosas, cumplir al menos las pautas WCAG en nivel A (recomienda AA), declarar la conformidad en los metadatos del paquete e incluir metadatos de accesibilidad. En la Unión Europea, la Directiva 2019/882 incluye los libros electrónicos entre los servicios cubiertos y se aplica desde el 28 de junio de 2025; tiene condiciones y excepciones que debes verificar según tu caso. No es asesoría legal.

Para el lanzamiento significa: probar el archivo en varios lectores, incluir texto alternativo en imágenes y no anunciar «accesible» sin haberlo comprobado.

### Distribución

Antes de prometer disponibilidad, responde: ¿por qué canales?, ¿quién recibe el stock y cuándo?, ¿cuántos ejemplares por canal?, ¿cuáles son las condiciones de devolución?, ¿qué pasa con venta directa? Anota además quién repone si el primer envío se agota y en cuánto tiempo, porque la reposición suele decidir las ventas de las semanas siguientes. Los canales difieren en tiempos de alta de fichas, de recepción y de reposición, y cambian; verifica vigencia con cada uno. Para la feria, los ejemplares deben estar físicamente allí, no «en camino».

### Colchones y decisiones de último momento

La holgura no es pereza: es el precio de la incertidumbre. Ponla donde más duele, por lo general antes de imprenta y antes de la fecha de venta, y no la repartas en trozos diminutos que nadie ve. Cuando una tarea consume parte del colchón, anótalo; si al llegar a la mitad del calendario ya gastaste casi todo, tienes una señal temprana de que la fecha peligra.

Acuerda además una fecha de decisión irreversible: después de ella no se cambia la cubierta, el texto ni el precio. Sin esa frontera, una corrección de último momento altera un archivo que ya está en la imprenta, o una ficha que las librerías usaron para pedir. Si aparece un error grave después de la fecha, se trata como la crisis que es, con evaluación y aviso, y no como un cambio más.

### Qué se puede medir y cuándo

Define antes del lanzamiento dos o tres preguntas que puedas responder. Por ejemplo: ¿llegaron los ejemplares a tiempo a los puntos previstos?, ¿quedaron las fichas correctas en todos los canales?, ¿cuántas personas reservaron antes de la venta? Son observables. «¿Fue un éxito?» no es una pregunta medible sin decir qué éxito esperabas y con qué coste.

Fija también los momentos de revisión: una semana después, para detectar fallos de datos y de stock; cuatro semanas, para el primer balance; algunos meses más tarde, para ver si el libro sigue moviéndose. Los datos de cada canal llegan con distinto ritmo y algunos solo en liquidaciones posteriores, de modo que un balance temprano es provisional y debe decirlo.

### Riesgos y plan alternativo

![Cuatro cuadrantes que cruzan probabilidad e impacto de cada riesgo para decidir entre prevenir, vigilar, preparar respaldo o aceptar](../../../assets/diagramas/clases/49-10-3.svg)

El cuadro cruza probabilidad con impacto. Lo que se ve es que lo improbable pero grave no se ignora: se deja preparado. Sostiene que el esfuerzo de prevención se reparte. Deja de valer como cálculo exacto, porque las probabilidades en un simulador son juicios, y conviene escribir por qué se estiman así.

Cada riesgo serio lleva un **disparador** (dato y fecha) y una **alternativa**. Riesgo: retraso de imprenta. Disparador: si en S-8 no hay aprobación de archivo. Alternativa: mover la venta dos semanas y presentar en la feria con lectura y preventa, sin ejemplares. Alternativa secundaria: tirada corta digital de calidad comparable, si es viable y está presupuestada.

Riesgo de que la autora no pueda asistir: plan B con lectura grabada. Riesgo de error en la ficha: revisión cruzada en S-10. Riesgo de polémica: la clase de crisis.

### El evento

Un evento presencial es la parte más visible y la que menos admite improvisación, porque hay personas en un lugar a una hora. Define objetivo, lugar, fecha, duración, participantes, accesibilidad del espacio, presupuesto y quién vende. No pongas el evento antes de confirmar stock. Si es inevitable fijar la fecha antes, avisa de que habrá presentación y preventa, y no prometas ejemplares. Prevé quién abre, quién cobra, quién registra preguntas y qué pasa si asisten pocas o muchas personas.

### La reunión semanal del lanzamiento

Un cronograma se mantiene vivo con una reunión corta y regular, de quince a treinta minutos. No es para contar todo lo que hizo cada quien, sino para tres preguntas: ¿qué hito vence esta semana y está hecho según su prueba de término?, ¿qué dependencia está en riesgo?, ¿qué disparador se cumplió o está por cumplirse? Cada respuesta termina en una acción con nombre o en una decisión anotada.

Publica después un resumen de cinco líneas para quienes no asistieron, incluida la autora. El silencio entre reuniones es donde nacen los malentendidos: alguien cree que la cubierta está aprobada porque vio un correo, otra persona sigue trabajando con la versión anterior. Si cambia una fecha, el resumen lo dice en la primera línea, junto con las tareas que se movieron.

Cuando el equipo es una sola persona, la reunión es una revisión semanal frente al calendario, con las mismas tres preguntas. Escribir las respuestas obliga a ver que un hito se ha quedado en «casi» tres semanas seguidas, una señal que la memoria suele suavizar.

### Versiones y la fuente única

Durante un lanzamiento, los datos cambian: precio, fecha, subtítulo, número de páginas tras la maquetación definitiva. Cada cambio debe entrar primero en la ficha aprobada, con fecha y quién lo aprobó, y desde allí propagarse a fichas de tiendas, nota de prensa, sitio y materiales del evento. Mantén una lista de los lugares donde se copió cada dato, porque propagar de memoria deja siempre uno atrás.

Comprueba el resultado mirando cada canal como comprador. Una ficha enviada no es una ficha actualizada.

### Accesibilidad del evento y de los materiales

Pensar en quién no puede asistir o no puede leer tu material amplía el público y es parte del cuidado. Pregunta por el acceso físico al lugar y a los baños, ofrece asientos, considera micrófono y ubicación de quien habla, y publica con anticipación la información necesaria. En los materiales digitales, texto alternativo en las imágenes, contraste suficiente y texto real en lugar de imágenes con la fecha. Si grabas, anúncialo y pide consentimiento para registrar a quienes asisten.

### Después

A las cuatro semanas, compara con lo planeado: hitos cumplidos, errores, ventas donde haya dato, reseñas, asistencia. Cuidado con las causas: que las ventas suban tras una nota de prensa no prueba que la causara. Anota lo que observaste, lo que inferiste y lo que no puedes saber. Los datos de ventas de algunos canales llegan tarde o incompletos.

## Ejemplo guiado

Todo es ficticio.

### Caso: «Cuaderno de la marea alta»

**Paso 1, fecha.** La feria es en S0, a catorce semanas. Cronograma inverso: cabe, con dos semanas de holgura al final si todo se cumple.

**Paso 2, tarea en riesgo.** La cubierta espera una foto cuyos derechos no están confirmados. Depende de ella la ficha completa (S-12) y la preventa (S-10). Responsable: Jimena Salas, producción. Disparador: si no hay permiso escrito en S-13, se usa la ilustración alternativa ya presupuestada.

**Paso 3, autora.** Jimena Fernández anunció «el mes que viene». Acuerdan publicar juntas: «Nos equivocamos con la fecha: “Cuaderno de la marea alta” saldrá en la feria regional. La preventa abrirá cuando esté confirmada». Sin culpar.

**Paso 4, ficha (extracto, con datos inventados):**

| Campo | Valor |
| --- | --- |
| Título | Cuaderno de la marea alta |
| Autora | Jimena Fernández |
| Formatos | Rústica (ISBN ficticio 000-0-0000-0000-1), EPUB (ISBN ficticio 000-0-0000-0000-2) |
| Extensión | 168 páginas |
| Precio | 16 u (rústica), 9 u (digital) |
| Clasificación | crónica, oficios, zonas costeras |
| Sinopsis corta | Tres crónicas sobre pescadoras, mareas y los oficios que sostienen tres pueblos de la costa. |

**Paso 5, mensajes.** A librerías: ISBN, precio, fecha, condiciones y una frase sobre el interés local. A lectores: «Tres crónicas de oficios que viven con la marea. Lee un fragmento y resérvalo». A prensa: el ángulo de los oficios, con datos de la autora.

**Paso 6, cronograma (extracto).**

| Semana | Tarea | Depende de | Responsable | Se da por hecha cuando |
| --- | --- | --- | --- | --- |
| S-14 | Texto aprobado | Correcciones | Editor | Autora confirma por escrito |
| S-12 | Cubierta aprobada | Permiso de la foto | Producción | Archivo y versión firmados |
| S-10 | Fichas enviadas | Cubierta y texto | Metadatos | Confirmación de cada canal |
| S-8 | Archivo de imprenta | Pruebas cotejadas | Producción | Imprenta lo acepta |
| S-7 | Impresión | Archivo aceptado | Imprenta | Orden confirmada |
| S-4 | Nota de prensa | Ficha correcta | Comunicación | Enviada y registrada |
| S-2 | Ejemplares recibidos | Impresión | Producción | Conteo y revisión de muestra |
| S0 | Venta y presentación | Stock y fichas | Dirección | Se puede comprar en cada canal |

La última columna convierte «hecho» en algo que otra persona puede comprobar. Observa que en S-2 la tarea no es solo recibir cajas: se revisa una muestra, porque descubrir un pliego mal impreso el día de la feria no deja margen.

**Paso 7, suceso.** La imprenta avisa en S-7 de un atraso de dos semanas. Con los disparadores, decisión: la venta pasa a S+2, la presentación en la feria se mantiene como lectura con preventa y fecha de envío clara. Se avisa a librerías antes que al público. El mensaje público: «La feria tendrá lectura con la autora. El libro llegará dos semanas después; quienes reserven recibirán su ejemplar en cuanto llegue a nuestra bodega». No se dice «por causas ajenas» si la causa está en discusión.

**Paso 8, revisión de veracidad.** Antes de publicar, el equipo marca cada afirmación promocional. «La primera crónica sobre los oficios de la marea» se elimina, porque nadie puede comprobar que sea la primera. «Tres pueblos de la costa» se mantiene, porque el texto lo muestra. Una frase atribuida a una pescadora exige su consentimiento para usarse en la contraportada; al no tenerlo, se reemplaza por una descripción. La revisión toma veinte minutos y evita que la campaña prometa lo que el libro o las personas no dan.

**Balance (S+4).** Se cumplió la lectura; la preventa fue menor de lo previsto; la ficha de una tienda mostró la fecha antigua tres días. Cambio de proceso: revisar fichas en las tiendas después de cada cambio de fecha, no solo enviar la corrección.

**Antes:** «Sale en la feria, ya está anunciado». **Después:** fecha condicionada a hitos, plan B con disparador y mensajes que aguantan un retraso.

### Variante: un lanzamiento solo digital

Si Peumo lanzara solo el EPUB, desaparecen imprenta y distribución física, pero no los plazos. Las tiendas necesitan tiempo para revisar y publicar archivos, y pueden rechazar uno por errores; los canales actualizan a ritmos distintos; la preventa digital tiene reglas propias en cada plataforma. El cronograma reemplaza «impresión» por «validación del archivo», «alta en tiendas» y «comprobación de la ficha visible». La prueba de término es abrir el libro comprado en un dispositivo real, no ver el archivo en el ordenador.

El plan B cambia: ante un rechazo de la tienda, corregir y reenviar, o abrir la venta en un canal ya aprobado y avisar de los demás.

## Práctica

### Taller: tu lanzamiento

**Materiales.** El libro ficticio de esta clase u otro que definas, hoja de cálculo, plantillas de plan de lanzamiento y ficha de metadatos, el registro de errores.

**Tiempo.** Cuatro horas.

1. **Libro y objetivo (20 min).**
2. **Cronograma inverso (60 min).** Tareas, duración, dependencias, responsable y prueba de término.
3. **Ficha (45 min).** Completa y con fuente única.
4. **Plan de comunicación (60 min).** Cinco canales, mensaje, fecha y responsable.
5. **Riesgos (30 min).** Matriz, disparadores y alternativas.
6. **Suceso (20 min).** Un compañero introduce un retraso; actualiza.
7. **Revisión de veracidad (10 min).** Marca cada afirmación promocional y su respaldo.

**Entregables.** `cronograma.md`, `ficha-metadatos.md`, `plan-comunicacion.md`. Declara el uso de IA si la hubo y verifica cada dato.

## Ejercicios

### 1. Cronograma inverso

Calcula las fechas de una venta a dieciséis semanas con imprenta de seis y alta de ficha de cuatro.

**Criterio de aceptación:** ruta crítica marcada y holgura visible. **Pista:** empieza por S0 y resta.

### 2. Dependencias

Indica qué se detiene si la cubierta se retrasa dos semanas.

**Criterio:** distingue lo que se mueve de lo que puede avanzar. **Solución comentada:** el texto de prensa puede redactarse; la ficha completa y las imágenes no.

### 3. Corrige una sinopsis

Mejora «La obra maestra definitiva sobre el océano que cambiará tu vida».

**Criterio:** solo afirmaciones comprobables y un lector claro. **Pista:** di qué pasa y a quién.

### 4. Coherencia de ficha

Detecta errores en una ficha con dos fechas distintas y un ISBN igual para dos formatos.

**Criterio:** explica el efecto de cada error. **Pista:** piensa en lo que verá una librería.

### 5. Mensaje de retraso

Redacta uno para quienes compraron en preventa.

**Criterio:** nueva fecha o fecha de la próxima noticia, y opción. **Pista:** no prometas lo que no está confirmado.

### 6. Atribución prudente

Las ventas se duplican tras una entrevista. Escribe qué afirmarías.

**Criterio:** separa hecho, inferencia y lo que no sabes. **Pista:** busca otra causa posible.

**Variante adicional: prueba de término.** Escribe cómo sabrás que cinco tareas de tu cronograma están terminadas.

**Criterio:** cada prueba la puede verificar alguien distinto de quien hizo la tarea. **Pista:** «enviado» rara vez basta; busca la aceptación o la visibilidad del resultado.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Fecha anunciada sin imprenta confirmada | Entusiasmo | Anuncia cuando los hitos lo permitan |
| Tareas sin dueño | «El equipo lo hace» | Nombra una persona |
| Ficha distinta en cada canal | Copias sueltas | Fuente única aprobada |
| Promesas infladas | Deseo de vender | Cada afirmación con respaldo |
| Evento sin ejemplares | No se confirmó el stock | Verifica recepción |
| Sin plan B | Optimismo | Disparadores y alternativas |
| «La campaña funcionó» sin datos | Correlación leída como causa | Distingue observado e inferido |

El error más visible es anunciar lo que no existe todavía. El más dañino a la larga es publicar datos incoherentes: un libro con dos fechas o dos precios parece descuidado y puede confundir a sistemas y compradores.

## Autoevaluación

**1. ¿Para qué sirve el cronograma inverso?**

<details><summary>Respuesta</summary>

Para comprobar si la fecha es posible y ver qué hitos sostienen la venta.

</details>

**2. ¿Qué es la ruta crítica?**

<details><summary>Respuesta</summary>

La cadena de tareas dependientes y sin holgura cuyo retraso mueve el final.

</details>

**3. ¿Por qué distinguir tres fechas?**

<details><summary>Respuesta</summary>

Porque anunciar, entregar a distribución y estar disponible ocurren en momentos distintos; confundirlos genera promesas rotas.

</details>

**4. ¿Basta un ISBN para el impreso y el EPUB?**

<details><summary>Respuesta</summary>

Por lo general cada formato se identifica por separado; verifica la regla de tu agencia.

</details>

**5. ¿Qué es un disparador en este plan?**

<details><summary>Respuesta</summary>

Un dato con fecha que activa la alternativa, por ejemplo, no tener el archivo aprobado en una semana dada.

</details>

**6. ¿Qué hace veraz una sinopsis?**

<details><summary>Respuesta</summary>

Que describa contenido y público sin afirmaciones que no se puedan sostener ni elogios inventados.

</details>

**7. ¿Qué implica declarar accesibilidad?**

<details><summary>Respuesta</summary>

Haber comprobado el archivo contra criterios concretos y registrarlo en sus metadatos.

</details>

**8. ¿Qué puedes concluir de un alza de ventas?**

<details><summary>Respuesta</summary>

Que ocurrió; atribuirla a una acción exige descartar otras causas, algo que a menudo no puedes.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Cronograma inverso | backward scheduling | Planificación que parte de la fecha final. |
| Hito | milestone | Punto verificable del proyecto. |
| Dependencia | dependency | Relación que impide empezar una tarea sin otra. |
| Ruta crítica | critical path | Cadena sin holgura que determina la fecha final. |
| Preventa | pre-order | Venta anterior a la disponibilidad. |
| Metadatos | metadata | Datos que describen e identifican el libro. |
| ONIX | ONIX for Books | Estándar XML para intercambiar metadatos de libros. |
| Disparador | trigger | Condición que activa un plan alternativo. |

## Evidencia y criterio de aceptación

El artefacto son el cronograma, la ficha de metadatos y el plan de comunicación. El criterio: hitos y dependencias, ficha completa y mensajes por canal, con veracidad, fechas realistas y alternativa.

Lista de verificación:

- Cronograma inverso con responsables y prueba de término.
- Ruta crítica marcada.
- Ficha completa y coherente.
- Mensajes para al menos cuatro canales.
- Riesgos con disparador y alternativa.
- Preventa y evento condicionados a hitos.
- Afirmaciones promocionales con respaldo.
- Datos rotulados como ficticios.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Cronograma | Lista de fechas | Hitos y dependencias | Holgura y ruta crítica |
| Ficha | Campos vacíos | Completa | Coherente y con fuente única |
| Comunicación | Un mensaje | Por canal | Veraz y con seguimiento |
| Riesgos | Ninguno | Listados | Disparadores y plan B probado |

## Límites

El simulador no predice ventas ni reproduce condiciones de distribución reales. Los plazos, costos, reglas de tiendas y de agencias de ISBN varían y cambian: verifica vigencia. Las obligaciones de consumo, publicidad, accesibilidad y preventa dependen de la ley aplicable; no es asesoría legal.

Sobre ética: no uses datos personales de lectores sin base para ello, no compres reseñas y no presiones a la comunidad. Sobre IA: si redacta sinopsis o mensajes, verifica cada hecho. Sobre accesibilidad: los materiales de prensa y el evento también deben ser accesibles.

### ¿Cuánto tiempo antes debo empezar?

Depende del libro y del canal. Calcula hacia atrás y añade holgura en lugar de copiar un plazo ajeno.

### ¿Puedo reutilizar este plan para el siguiente libro?

Reutiliza la estructura: las tareas, las pruebas de término y la matriz de riesgos. No reutilices los plazos, los canales ni los mensajes sin revisarlos, porque cambian con el formato, el género, la época y el público. Empieza cada lanzamiento leyendo el balance del anterior: qué hito se atrasó, qué pregunta se repitió y qué ficha quedó mal. Esa lectura de diez minutos es la forma más barata de mejorar, y convierte cada lanzamiento en aprendizaje para el equipo y no solo para quien lo coordinó.

Guarda además los archivos definitivos con su versión y fecha, para saber qué circuló si alguien pregunta meses después.

### ¿Qué hago si la autora no quiere exponerse?

Se respeta. Acuerda qué acciones sí aceptará, como una entrevista escrita o una lectura grabada, y diseña el plan sin depender de su presencia. No publiques datos personales ni fotos sin consentimiento, y no insinúes que la ausencia es desinterés. Un libro puede presentarse con lectores, libreras u otras voces.

### ¿Y si no hay presupuesto para publicidad?

El plan puede apoyarse en librerías, comunidad, bibliotecas y prensa local, con acciones pequeñas y responsables claros.

## Fuentes

- EDItEUR, *ONIX for Books*, página de presentación. Qué respalda: la función del estándar y la versión recomendada (oficial, consultada el 2026-12-27). https://www.editeur.org/83/Overview/
- W3C, *EPUB Accessibility 1.1*, Recomendación. Qué respalda: requisitos de conformidad y metadatos de accesibilidad (oficial, consultada el 2026-12-27). https://www.w3.org/TR/epub-a11y-11/
- Unión Europea, Directiva (UE) 2019/882 sobre requisitos de accesibilidad de productos y servicios. Qué respalda: la inclusión de los libros electrónicos y la fecha de aplicación (oficial, consultada el 2026-12-27). https://eur-lex.europa.eu/eli/dir/2019/882/oj
- Agencia Internacional del ISBN, orientaciones de asignación por formato. Qué respalda: la identificación de productos editoriales (sugerida, no consultada en esta versión).
- EDItEUR, *Thema*, sistema de categorías temáticas. Qué respalda: la clasificación por temas en el comercio del libro (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Integra Metadatos, identificadores y descubribilidad, Marketing del libro y comunidad y Construcción integral de un libro. Aprovecha la clase Simulador: crisis editorial para los riesgos graves y deja evidencia para el Portafolio profesional del editor.

El siguiente paso es Auditoría de proyecto editorial. Allí revisarás este lanzamiento, u otro proyecto, con criterios explícitos, y convertirás lo que encontraste en hallazgos y acciones.

---

<div align="center">

**[← Clase 49.09](../../49/09/README.md) · [📘 Bloque 49](../../../partes/49-evaluacion-portafolio-y-simuladores.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 49.11 →](../../49/11/README.md)**

[⏮ Bloque 48](../../../partes/48-etica-sostenibilidad-y-responsabilidad-editorial.md) · [Bloque 50 ⏭](../../../partes/50-carrera-innovacion-y-proyecto-final.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
