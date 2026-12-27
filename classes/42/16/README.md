<div align="center">

# 📗 Clase 42.16 — Economía de plataformas y algoritmos

**Bloque 42 · Datos, analítica y economía editorial · clase 16 de 18**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 42.15](../../42/15/README.md) · [📘 Bloque 42](../../../partes/42-datos-analitica-y-economia-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 42.17 →](../../42/17/README.md)**

[⏮ Bloque 41](../../../partes/41-historia-del-libro-y-de-la-edicion.md) · [Bloque 43 ⏭](../../../partes/43-critica-y-teoria-literaria.md)

</div>

---

**Roles que más usan esta parte:** [Gerente comercial y de ventas](../../../roles/gerente-comercial-ventas.md) · [Gerente de marketing editorial](../../../roles/gerente-marketing-editorial.md) · [Analista de datos editoriales](../../../roles/analista-datos-editoriales.md)

## Antes de empezar

En la clase anterior calculaste cuántos ejemplares recuperan la inversión de un libro. La cuenta suponía que los lectores podían encontrarlo. Ahora te preguntas quién decide si lo encuentran. De metadatos, identificadores y descubribilidad traes la ficha del libro; de autopublicación y plataformas, los canales; de inteligencia artificial aplicada al ecosistema editorial, la idea de sistemas que ordenan y recomiendan sin explicar del todo cómo.

El caso conductor es la editorial inventada **Ediciones Faro de Tinta**. Su editora ficticia, Lucía Paredes, descubre que la tienda que reúne la mayor parte de sus ventas digitales cambió una regla y, en el mismo mes, las ventas de todo el catálogo en esa tienda bajaron. No puede saber la causa exacta. Sí puede medir cuánto depende de esa puerta.

Vas a producir `plataformas.md`: un **análisis de dependencia de plataformas de un catálogo con riesgos, alternativas y fecha de consulta**. Las cifras son inventadas; las reglas de las plataformas cambian y deben verificarse.

## Resultados de aprendizaje

Al terminar la clase podrás:

1. Explicar el papel de una plataforma como intermediario que ordena, muestra y cobra.
2. Distinguir lo que una plataforma declara de lo que infieres sobre su algoritmo.
3. Medir la concentración de ventas por canal y simular el efecto de un cambio.
4. Identificar riesgos de dependencia: visibilidad, condiciones, datos y acceso.
5. Proponer alternativas realistas con su costo y su plazo.
6. Registrar fuentes, fechas y cambios sin prometer resultados.

## Por qué importa

Las plataformas concentran compradores, cobros y recomendaciones. Para una editorial pequeña o un autor, estar en ellas abre puertas que de otro modo estarían cerradas. El precio de esa apertura es que otro decide cómo se ordena la estantería, qué porcentaje se retiene y qué está permitido. Si casi todo tu ingreso pasa por una sola, un cambio que no controlas puede convertir un año bueno en uno difícil.

No se trata de abandonarlas, sino de saber cuánto dependes y qué harías si la situación cambiara.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Intermediación | La plataforma conecta y cobra | Define condiciones |
| Visibilidad | Búsqueda, listas y recomendación | Sin ella no hay compras |
| Algoritmo | Reglas automáticas no publicadas | Solo se infiere |
| Reseñas y posición | Señales que otros ven | Influyen en la decisión |
| Concentración de canal | Mucho ingreso en una puerta | Riesgo de cambio |
| Datos | La plataforma sabe más que tú | Limita la relación directa |

## La idea, paso a paso

### Qué es una plataforma

Una **plataforma** es un servicio que pone en contacto a quienes ofrecen con quienes buscan, y que establece las reglas de ese encuentro. Una tienda en línea de libros, un servicio de suscripción de lectura, una red social o un buscador lo son en distinto grado. Unas cobran comisión por venta, otras venden publicidad y otras las dos cosas.

Quien publica no compra un espacio fijo: accede a condiciones que la empresa puede modificar, según los términos aceptados y la ley aplicable.

### Qué hace una plataforma por ti

Reúne compradores, gestiona pagos y entregas, ofrece búsqueda, a veces imprime bajo demanda, muestra reseñas y puede recomendar tu libro a quien no te conocía. Es trabajo real que costaría mucho reproducir. Por eso la pregunta no es si usarlas sino en qué proporción y con qué red de seguridad.

### El algoritmo y lo que puedes saber de él

Un **algoritmo** es un conjunto de pasos que una máquina sigue para ordenar o seleccionar. Las plataformas usan algoritmos para decidir qué aparece primero en una búsqueda o en una lista. En general no publican la fórmula completa y la cambian con el tiempo. Lo que puedes hacer es leer lo que declaran, observar lo que ocurre y formular hipótesis con cautela.

Cuando alguien afirma saber exactamente cómo funciona el algoritmo de una tienda, pide la fuente. Sin documentación oficial, es una inferencia, quizá basada en pocos casos.

### Documentado, observado e inferido

Separa tres tipos de enunciado. **Documentado**: la plataforma lo dice en sus reglas, con fecha. **Observado**: viste que algo cambió en tus datos o en la tienda. **Inferido**: explicas el cambio con una causa que no puedes comprobar. «Las ventas bajaron un 20 % en marzo» es observado. «La tienda penaliza los libros sin reseñas recientes» es inferido si nadie lo documenta.

En tu entregable, cada afirmación lleva una de esas etiquetas.

### La visibilidad como circuito

![Ciclo en que la visibilidad trae visitas, las visitas pueden traer ventas y reseñas, y esas señales pueden influir en la visibilidad siguiente](../../../assets/diagramas/clases/42-16-1.svg)

El ciclo sugiere cómo la visibilidad y las ventas pueden reforzarse. La conclusión que sostiene es que un libro sin visitas difícilmente genera señales, y sin señales puede seguir sin visitas. Deja de valer como certeza: no sabes qué señales pesan ni cuánto, y otras causas, como un artículo en prensa o una campaña externa, rompen el ciclo desde fuera.

### Reseñas y puntuaciones

Las reseñas informan a quien duda y pueden influir en lo que la plataforma muestra. Con pocas, la puntuación media se mueve mucho con una sola opinión: con cuatro reseñas de 5 y una de 1, la media es 4,2; una reseña más de 1 la baja a 3,7. No compres reseñas ni ofrezcas recompensas a cambio de opiniones positivas: engaña a lectores, suele estar prohibido por las reglas y puede infringir la ley. Pedir a quien recibió un ejemplar que opine libremente, declarando la relación cuando corresponda, es distinto. Revisa las reglas vigentes.

### Rankings y listas

Una posición en una lista refleja ventas o actividad en un periodo corto y en una categoría concreta. Ser primero en una categoría pequeña puede significar pocas ventas. No presentes un ranking momentáneo como prueba de éxito sostenido, ni ocultes su categoría y fecha.

### Recomendaciones

Las tiendas sugieren libros según lo que la persona vio o compró, lo que compraron otros parecidos y, quizá, acuerdos comerciales. No sabes la mezcla. Sí puedes cuidar lo que está en tus manos: título, descripción, categorías y palabras clave veraces que ayuden a ubicar el libro donde pertenece. Las categorías engañosas pueden traer visitas equivocadas y sanciones.

### Publicidad en la plataforma

Muchas plataformas venden posiciones destacadas. Es un gasto que puede dar visibilidad temporal y debe evaluarse como cualquier campaña: cuánto cuesta cada venta atribuida y cuánto deja. Si el margen por libro es 4 y el anuncio cuesta 6 por venta, pierdes 2 por cada una. La atribución que ofrece la plataforma puede incluir compras que habrían ocurrido sin el anuncio.

### Poder de negociación

Cuando una plataforma reúne a muchos compradores, los vendedores pequeños tienen poco margen para negociar. Aceptan comisiones, plazos y cambios de términos. No significa que todo cambio sea abusivo, pero sí que debes prever cómo responderás. Algunas normativas, como las que en ciertos lugares regulan la relación entre plataformas y empresas usuarias, establecen obligaciones de transparencia y preaviso; consulta si alguna te aplica. No es asesoría legal.

### Medir la concentración de canal

Calcula qué parte del ingreso neto llega por cada canal. Supuesto, con 100 de ingreso: tienda A, 70; tienda B, 20; venta directa y librerías, 10. La cifra principal es el 70 %. Para resumir varios canales puedes sumar los cuadrados de las proporciones: 0,49 más 0,04 más 0,01, es decir 0,54. Cuanto más cerca de 1, más concentrado. No existe un umbral universal; sirve para comparar tu propia situación a lo largo del tiempo. Ojo: si agrupas canales distintos en una línea, la cifra engaña.

### Simular un cambio

Supón que en la tienda A las ventas caen un 30 %. El ingreso total baja 0,70 por 30, es decir 21 puntos, a 79. Si la caída es total, por cierre de cuenta, queda el 30 %. Con gastos generales que requieren 75 de cada 100, el primer escenario deja un margen mínimo y el segundo no sobrevive. Haz la cuenta con tus datos.

Simula también un aumento de comisión. Por cada 100 de ventas brutas en A, con una retención del 30 % recibes 70; si pasa al 40 %, recibes 60, un 14 % menos en ese canal con las mismas ventas.

### Los cuatro riesgos de dependencia

**Visibilidad**: cambia cómo se ordena y te encuentran menos. **Condiciones**: cambian comisiones, precios permitidos o reglas de contenido. **Acceso**: una cuenta se suspende, por error o por incumplimiento, y todo el catálogo desaparece a la vez. **Datos**: no conoces a tus compradores y no puedes contactarlos sin la plataforma.

![Cuatro cuadrantes que cruzan probabilidad alta o baja de un cambio con impacto alto o bajo en los ingresos para priorizar respuestas](../../../assets/diagramas/clases/42-16-2.svg)

El cuadro cruza probabilidad e impacto. Sostiene que no todos los riesgos piden la misma respuesta. Deja de valer si las probabilidades se inventan con precisión falsa: usa «alta» o «baja» y escribe por qué.

### Lo propio, lo compartido y lo ajeno

![Tres capas de control: lo propio como fichas y lista de correo, lo compartido como acuerdos con tiendas y lo ajeno como algoritmos y reglas](../../../assets/diagramas/clases/42-16-3.svg)

Las capas separan lo que puedes mover. La conclusión que sostiene es que la respuesta al riesgo consiste en engrosar lo propio. Deja de valer si crees que lo propio es gratis: un sitio, una lista y unos archivos exigen mantenimiento, consentimiento y trabajo.

### Alternativas y diversificación

Entre las alternativas: vender en varias tiendas, trabajar con agregadores que distribuyen a muchas, venta directa en sitio propio, librerías independientes, ferias, bibliotecas, boletín de correo y alianzas con otras editoriales. Cada una tiene costo, plazo y límites. La exclusividad que algunas plataformas ofrecen a cambio de beneficios reduce la diversificación por contrato; compara lo que ganas con lo que dejas y cuánto dura el compromiso.

Diversificar no es estar en todas partes. Es no tener un único punto cuyo fallo te deje sin nada.

### Guardar lo tuyo

Conserva fuera de las plataformas los archivos fuente, portadas, metadatos, contratos, ISBN, historial de ventas descargado y, con consentimiento, los correos de tus lectores. Si la cuenta desaparece, podrás publicar en otra parte en días y no en meses.

### Los tipos de plataforma que intervienen

No todas cumplen la misma función y conviene listarlas por separado. Las **tiendas** venden ejemplares o archivos. Las **suscripciones** ofrecen lectura a cambio de una cuota y reparten el dinero según sus propias reglas, por ejemplo por páginas leídas o por préstamos. Las **redes sociales** muestran publicaciones y pueden traer visitas, pero no venden necesariamente. Los **buscadores** dirigen a quien busca hacia una tienda o un sitio. Los **agregadores** reparten un libro a varias tiendas y cobran por el servicio. Un catálogo puede depender de varias a la vez sin notarlo, porque una red trae el tráfico y una tienda cobra.

Para cada una anota qué hace por ti, cuánto cuesta y qué pasaría si desapareciera mañana.

### La dependencia de tráfico

Aunque vendas en varias tiendas, quizá casi todos tus compradores lleguen desde una sola red o un solo buscador. Si esa fuente cambia su forma de mostrar enlaces, las tres tiendas bajan a la vez y parecerá que cada una decidió algo. Mira de dónde llegan las visitas, con las herramientas que tengas y respetando la privacidad. La concentración de tráfico se mide igual que la de ventas.

Los parámetros de campaña que viste en la clase de analítica web ayudan a separar lo que viene de tu boletín de lo que viene de una búsqueda o de una publicación. Sin ellos, casi todo aparece como tráfico directo o desconocido.

### Lectura por suscripción

En las suscripciones, el ingreso no depende de un precio por ejemplar sino de cuánto se lee y de cómo se reparte un fondo o una tarifa, según las reglas de cada servicio. El valor por lectura puede variar de un periodo a otro. Antes de depender de ellas, observa varios periodos, lee la regla de reparto y revisa si exigen exclusividad. No proyectes el mejor mes como si fuera el normal.

### Los datos que la plataforma conserva

La tienda sabe quién compró, qué miró antes y cuánto leyó. Tú, por lo general, recibes cantidades, fechas y a veces país. Esa asimetría limita tu capacidad para saber si vuelven los lectores o qué les interesa. Puedes compensarla con relación directa, por ejemplo un boletín con suscripción clara y voluntaria, sin intentar extraer datos que no te corresponden.

### Cambios de términos

Las condiciones pueden cambiar con aviso, a veces breve. Al recibir un aviso, pregúntate: qué cambia, desde cuándo, a qué títulos afecta, cuánto dinero representa y qué puedo hacer antes. Guarda el texto anterior y el nuevo. Algunas condiciones obligan a aceptar para seguir publicando; decidir no aceptar es legítimo, pero requiere haber preparado el traslado.

### Suspensiones y errores

Una cuenta puede suspenderse por una reclamación de derechos, un contenido marcado por error o un incumplimiento. Ten a mano la documentación que prueba tus derechos sobre textos, imágenes y portadas, y conoce el procedimiento de reclamación. Escribe de antemano quién responde y con qué datos. Responde con calma y hechos; no abras otra cuenta para esquivar la suspensión, porque las reglas suelen prohibirlo y empeora la situación.

### Cómo probar un cambio en tu ficha

Para aprender sobre visibilidad, cambia una sola cosa por vez: la descripción o las categorías, no ambas. Registra la fecha, observa un periodo comparable y revisa visitas y compras. Con pocas ventas, casi nunca podrás concluir; dilo así. No hagas pruebas que engañen a lectores, como categorías que no corresponden, para ver si el sistema reacciona.

### La relación con las librerías

Las librerías físicas y las tiendas independientes son canales con sus propias dinámicas: la recomendación la hace una persona. No reemplazan el volumen de una gran plataforma en todos los casos, pero reducen la concentración y sostienen presencia local. Requieren trabajo de distribución, visitas y condiciones claras. Incluye en tu análisis cuánto cuesta mantener esa relación.

### El costo de la diversificación

Cada canal nuevo exige subir archivos, mantener precios coherentes, conciliar liquidaciones, atender dudas y vigilar reglas. Con cinco canales que aportan poco, puedes gastar más horas que dinero recibes. Prioriza dos o tres alternativas con criterio: cuánto pueden aportar, cuánto cuestan y cuánto reducen el riesgo. Revisa en unos meses y cierra las que no rindan.

### Una hoja de dependencia

Resume todo en una tabla con columnas: canal, parte del ingreso, parte del tráfico, costo, regla clave con fecha, riesgo principal, alternativa y responsable. Ninguna celda debe quedar vacía sin una marca que diga «no lo sé». Esa hoja se actualiza cada semestre y permite comparar la concentración con la anterior.

### Cuando una plataforma ofrece más a cambio de exclusividad

La oferta puede incluir herramientas de promoción, mayor porcentaje o inclusión en un programa. Calcula qué ingresos perderías en los demás canales, qué ganarías con el beneficio en un escenario prudente y cuánto tiempo estarás obligado. Si no puedes salir antes del plazo, trata esa decisión con el cuidado de cualquier contrato. La respuesta correcta depende de cuánto venden hoy los otros canales, no de la promesa.

### Cómo leer un aviso oficial

Un aviso de cambio suele mezclar lo que se modifica con explicaciones y ejemplos. Busca cinco cosas: a quién aplica, desde qué fecha, qué regla anterior sustituye, qué debes hacer y qué ocurre si no lo haces. Copia la frase exacta que describe el cambio en tu registro, junto con la dirección y la fecha en que la leíste. Si el aviso es ambiguo, pregunta al soporte y guarda la respuesta. Una interpretación tuya, por razonable que sea, sigue siendo una inferencia hasta que la confirmen.

### Separar la caída propia de la del mercado

Antes de atribuir una baja a una plataforma, pregunta si el resto de tu actividad también bajó. Si caen las ventas en la tienda A, en las librerías y en la web al mismo tiempo, es poco probable que la causa sea una regla de A. Si solo cae A mientras lo demás se mantiene, la sospecha gana fuerza, aunque no se confirme. Comparar canales es el control más barato que tienes. También ayuda comparar con el mismo mes del año anterior, cuando existe historia.

### Los cambios de precio permitido

Algunas plataformas fijan rangos de precio para ciertos beneficios o exigen que el precio no sea más alto que en otros sitios. Una condición así limita lo que puedes hacer en la venta directa o en otras tiendas. Antes de ofrecer un descuento propio, revisa si la regla lo impide y qué consecuencias tendría. Anota la condición con su fecha: es parte de la dependencia, aunque no aparezca en ninguna cifra de ventas.

### La portabilidad de tu audiencia

Los seguidores de una red social no son tuyos: la plataforma decide cuántos ven cada publicación y puede limitar o cerrar la cuenta. Un boletín con consentimiento es más portátil, porque puedes llevar la lista a otro proveedor respetando la ley. No conviertas seguidores en contactos sin que ellos lo pidan. Invitar a suscribirse, explicando qué recibirán, es la vía honrada.

### El plan de contingencia

Un plan de contingencia cabe en una página. Dice qué dispara la acción, por ejemplo una caída de ventas de más de un umbral durante dos meses o una notificación de suspensión; qué se hace el primer día, la primera semana y el primer mes; quién lo hace; qué archivos se necesitan y dónde están; y cómo se avisa a autores y lectores. Ensáyalo una vez: intenta publicar un título en otra tienda con los archivos guardados y anota lo que falló. Descubrirás así que faltaba una portada con las medidas correctas o que nadie recuerda la contraseña.

### Las reglas sobre contenido

Cada tienda define qué contenidos acepta y cómo se etiquetan, incluidos los generados con inteligencia artificial cuando lo exija. Un libro puede ser retirado o perder visibilidad por no cumplir. Revisa las reglas de contenido antes de publicar y declara lo que la plataforma pida. No las supongas iguales en todas; escribe cuál consultaste y cuándo.

### El tiempo como recurso

La dependencia también es de horas. Si una sola persona sabe cargar libros, leer informes y contestar reclamaciones, el riesgo no está solo fuera. Documenta los pasos, comparte accesos con las medidas de seguridad que correspondan y evita que las contraseñas vivan en la memoria de alguien. La continuidad de tu presencia en las plataformas depende de que otra persona pueda tomar el relevo.

### Cuando varias editoriales se unen

Las editoriales pequeñas pueden compartir distribución, una tienda común, ferias o información no sensible sobre cómo les afecta un cambio. La cooperación reparte costos y aumenta la voz. Cuida lo que se comparte: acordar precios entre competidores puede infringir las leyes de competencia. Antes de coordinar algo comercial, consulta qué está permitido.

### La parte del catálogo que depende más

La concentración del total puede esconder diferencias entre libros. Uno puede vender casi solo en una tienda y otro, casi solo en librerías. Calcula la parte del canal principal por título o por línea. Con datos inventados de Faro de Tinta, la tienda A aporta 70 % del ingreso total, pero 95 % del de la colección digital de relatos y apenas 20 % de la poesía. Un cambio en A no afecta por igual, y el plan puede priorizar la colección más expuesta.

Esa vista también muestra qué enseña un canal. Si la poesía se vende en presentaciones y librerías, quizá haya allí una forma de relación que los relatos todavía no intentan.

### El margen de cada canal

Un canal que aporta mucho ingreso puede dejar poco margen, y uno pequeño, mucho. Resta comisión, publicidad en la plataforma, costos de entrega y horas. La dependencia que importa para sobrevivir es la de margen, no solo la de ventas. Si A aporta 70 % del ingreso pero, tras publicidad, solo 55 % del margen, el escenario de su caída es menos grave de lo que parecía, y la publicidad merece una revisión propia.

### Lo que no conviene hacer ante una caída

Cambiar todo a la vez, bajar precios en pánico, comprar reseñas, abrir cuentas paralelas o publicar versiones infladas del libro para ocupar más resultados son reacciones que suelen empeorar la situación y algunas infringen reglas. La primera respuesta es mirar datos y avisos; la segunda, un solo cambio cuyo efecto puedas observar; la tercera, fortalecer lo propio. Esta disciplina parece lenta y evita que una mala semana se transforme en un daño permanente.

### Informar a los autores

Si una baja afecta las liquidaciones, los autores lo notarán. Explica qué se observó, qué se sabe y qué no, y qué se hará. Evita prometer que las ventas volverán o culpar sin pruebas. Si la editorial depende de un canal para pagar regalías, los autores merecen conocer ese riesgo, en los términos que permitan los contratos y la confidencialidad.

### Una mirada a largo plazo

La dependencia no se reduce en un mes. Un sitio propio, una lista de lectores con consentimiento, relaciones con librerías o un fondo que se venda en varios lugares se construyen con trimestres y años. Fija una meta modesta y comprobable, por ejemplo que la parte del canal principal baje algunos puntos en un año sin perder ingreso total, y revisa cada semestre. Si la meta se cumple a costa de horas que no tienes, ajústala. La resiliencia se sostiene con hábitos que caben en tu vida de trabajo, no con un proyecto heroico de una sola vez.

### Qué pedir a una plataforma antes de decidir

Antes de concentrar un lanzamiento en un canal, reúne por escrito las respuestas a unas preguntas: qué porcentaje retiene y sobre qué base, con qué plazo paga, qué informes entrega y si se pueden descargar, cómo se suspende una cuenta y cómo se reclama, qué exclusividad exige y cómo se sale, y con cuánta antelación avisa de los cambios. Si una pregunta no tiene respuesta publicada, anótalo como riesgo. Comparar estas respuestas entre dos o tres canales suele decir más que comparar solo el porcentaje.

### El registro de incidencias

Crea una tabla con fecha, canal, qué ocurrió, qué hiciste y cómo terminó: una ficha que desapareció, un precio mostrado mal, una liquidación incompleta, un aviso de contenido. Con el tiempo verás si un canal da problemas repetidos y cuánto tarda en resolverlos. Esa historia propia es una evidencia que ningún comentario en redes puede sustituir, y sirve cuando negocias o reclamas.

### Ética de la visibilidad

Competir por atención no autoriza cualquier medio. Las categorías falsas, los títulos que imitan a un libro conocido, las reseñas pagadas como si fueran libres o los comentarios negativos sobre la competencia dañan a lectores y a otros autores. Además de arriesgar sanciones, erosionan la confianza en todo el ecosistema. Puedes pedir apoyo, anunciar con transparencia y mejorar tus fichas; no puedes engañar a quien busca.

### Cuando la plataforma también compite contigo

En algunos casos la empresa que gestiona la tienda publica sus propios libros o promueve servicios que rivalizan con los tuyos. Entonces quien ordena la estantería tiene además un interés en lo que se muestra. No puedes saber desde fuera si eso altera tu posición y no conviene afirmarlo sin prueba. Sí puedes anotarlo como una razón más para no depender de un solo lugar, y revisar qué dicen sus reglas y las normas aplicables sobre el trato a terceros.

### Lo que sigue siendo tuyo

Tus obras, según los contratos que hayas firmado, tus metadatos bien escritos, la calidad de cada ficha, la relación con quienes te leen y tu manera de explicar para quién es cada libro no desaparecen cuando cambia una regla. Invertir en eso es la defensa más estable. Un lector que sabe el nombre de tu editorial puede buscarla en otro lugar; uno que solo llegó por una recomendación automática, probablemente no.

### De la cifra a la decisión

Un porcentaje de dependencia no dice por sí mismo qué hacer. Depende de cuánto margen quedaría si el canal fallara, de cuánto tardarías en reemplazarlo y de cuántos meses puedes sostener con lo demás. Calcula ese último número: si los ingresos de otros canales y tu reserva alcanzan para cuatro meses y el traslado tardaría seis, tienes un hueco concreto que resolver. Es una pregunta más útil que discutir si setenta por ciento es mucho.

### Preparar la conversación con la plataforma

Si necesitas reclamar o pedir explicaciones, escribe con datos: fechas, identificadores de los libros, capturas y una descripción breve de lo observado, sin acusaciones. Pregunta qué regla se aplicó y qué puedes corregir. Guarda cada respuesta. Un mensaje ordenado tiene más posibilidades de recibir una contestación útil que una queja general, y deja constancia si más adelante hace falta acudir a un organismo competente.

### Fecha de consulta

Todo lo que copies de una regla lleva la fecha en que la leíste. Sin esa marca, dentro de seis meses no sabrás si tu análisis describe la norma vigente o una que ya cambió. Escríbela junto a la cita, no solo al final del documento, porque distintas reglas se habrán leído en días distintos. En el caso de Lucía, cada fila de la hoja tiene su propia columna de consulta y una nota cuando no pudo abrir la página oficial.

### Un ejemplo de lectura prudente

Supón que un colega cuenta que sus ventas subieron tras cambiar las palabras clave y te aconseja hacer lo mismo. Es un caso, en otro catálogo, en otro momento, quizá con una reseña o una campaña de por medio. Puedes probar la idea en un título, con su registro y su plazo, pero no adoptarla como regla. Lo mismo vale para los consejos que circulan sobre horarios de publicación o longitudes de descripción: son hipótesis hasta que los compruebes en tus datos, y aun entonces con la cautela de las muestras pequeñas.

Pregunta siempre quién gana si aceptas el consejo. Quien vende cursos o servicios sobre algoritmos tiene un interés en que creas que existe una receta.

### Vigilar los cambios

Elige una periodicidad, por ejemplo mensual, para leer los avisos de cada plataforma, y conserva una copia de las reglas relevantes con su fecha. Cuando observes una caída, comprueba primero tus datos, luego tus fichas y, después, los avisos oficiales. Explica con etiquetas de documentado, observado e inferido.

## Ejemplo guiado

### Caso: la caída de marzo

Ficticio.

**Antes.** «La tienda A nos hundió con su algoritmo». Es una causa sin prueba.

**Paso 1: observar.** Ventas de A en unidades: 400 en febrero, 280 en marzo. Las otras dos, sin cambios relevantes.

**Paso 2: descartar.** Se revisan fichas y precios: sin cambios. Febrero tuvo una promoción de una semana que sumó unas 60 ventas.

**Paso 3: ajustar.** Sin la promoción, febrero serían unas 340. La caída comparable es de 340 a 280, alrededor del 18 %, no del 30 %.

**Paso 4: documentar.** La tienda publicó un cambio en la forma de ordenar categorías el 3 de marzo, según un aviso simulado.

**Paso 5: etiquetar.** Documentado: el cambio anunciado. Observado: caída de 340 a 280. Inferido: parte de la caída puede deberse al cambio; no se puede separar de la estacionalidad.

**Paso 6: responder.** Revisar categorías de los títulos, mantener el boletín, ampliar la presencia en B y medir en tres meses.

**Después.** El análisis dice cuánto depende la editorial de A, qué riesgo asume y qué hará, sin afirmar saber lo que el algoritmo hace.

### La respuesta en tres tiempos

Lucía escribe qué hará cuándo. Esta semana: descargar los informes de los doce meses, guardar archivos y metadatos y revisar las categorías de los tres títulos principales. Este trimestre: publicar el catálogo digital en una segunda tienda, sin exclusividad, e invitar en el sitio a suscribirse al boletín con una explicación clara. Este año: visitar librerías y medir otra vez la concentración. Para cada acción pone responsable y un resultado observable.

También anota lo que no hará: no abandonar la tienda A ni gastar en publicidad para compensar la caída antes de saber su causa. La gerencia pregunta si el plan garantiza recuperar las ventas. Responde que no: reduce la exposición a una sola puerta y permite detectar antes el próximo cambio.

### Caso breve: un solo título y una sola tienda

Marina, ficticia, vende todo su libro en exclusiva en una plataforma. Su riesgo es alto en acceso y visibilidad, pero el impacto económico es pequeño porque sus ingresos principales no vienen del libro. Decide mantener la exclusividad hasta que venza el plazo, guardar los archivos y revisar entonces.

## Práctica

### Taller: análisis de dependencia

**Materiales.** Ventas por canal de doce meses, propias o inventadas, y las condiciones actuales de cada plataforma.

**Tiempo.** 130 minutos.

1. **Ingreso por canal (20 min).** Neto y porcentaje.
2. **Concentración (10 min).** Principal y suma de cuadrados.
3. **Reglas (30 min).** Lee condiciones oficiales; anota fecha.
4. **Riesgos (25 min).** Los cuatro tipos y la matriz.
5. **Escenarios (20 min).** Caída, comisión y cierre.
6. **Alternativas (15 min).** Costo, plazo y responsable.
7. **Revisión (10 min).** Fecha.

**Entregables.** `plataformas.md` y la tabla.

**Prueba de contingencia.** Simula que mañana no puedes entrar en tu canal principal. Con solo tus archivos guardados, intenta preparar la publicación de un título en otro y anota cada cosa que te faltó. Ese listado es la parte más útil del taller y suele revelar huecos que la matriz de riesgos no muestra.

## Ejercicios

Van de calcular a preparar una respuesta. En cada uno, indica qué parte es cálculo, qué parte observación y qué parte juicio.

### 1. Concentración

Canales 50, 30 y 20. Calcula la suma de cuadrados.

**Criterio de aceptación:** resultado correcto. **Solución comentada:** 0,25 más 0,09 más 0,04, 0,38.

### 2. Escenario

El canal principal, 60 % del ingreso, cae 25 %. ¿Cuánto baja el total?

**Criterio:** puntos porcentuales. **Solución comentada:** 15, hasta 85.

### 3. Etiquetas

Clasifica: «la tienda subió la comisión según su aviso», «vendimos menos», «odia los libros cortos».

**Criterio:** una etiqueta cada uno. **Solución comentada:** documentado, observado, inferido sin fundamento.

### 4. Reseñas

Cinco reseñas de 4 y una nueva de 1. ¿Media?

**Criterio:** cálculo. **Solución comentada:** 21 entre 6, 3,5.

### 5. Plan

Diseña una respuesta a la suspensión de una cuenta.

**Criterio:** pasos, archivos y plazo. **Pista:** qué puedes hacer el primer día sin la plataforma.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| «El algoritmo me castiga» | Inferencia presentada como hecho | Etiquetar y buscar fuente |
| Todo en una tienda | Comodidad | Medir y diversificar |
| Comprar reseñas | Prisa | Pedir opiniones libres |
| Citar un ranking sin categoría | Entusiasmo | Fecha y categoría |
| No guardar archivos | Confianza | Copia propia |
| Reglas de memoria | No se revisan | Fecha de consulta |

El error más caro es descubrir la dependencia el día que algo falla. El más común es explicar cualquier cambio con el algoritmo y dejar de mirar lo que sí se puede mejorar.

## Autoevaluación

**1. ¿Qué diferencia hay entre observado e inferido?**

<details><summary>Respuesta</summary>

Lo observado está en tus datos; lo inferido es una causa que propones y no puedes comprobar.

</details>

**2. ¿Qué mide la suma de cuadrados de las proporciones?**

<details><summary>Respuesta</summary>

La concentración entre canales; más cerca de 1, más concentrado.

</details>

**3. ¿Cuáles son los cuatro riesgos de dependencia?**

<details><summary>Respuesta</summary>

Visibilidad, condiciones, acceso y datos.

</details>

**4. ¿Por qué no comprar reseñas?**

<details><summary>Respuesta</summary>

Engaña a lectores, suele incumplir las reglas y puede ser ilegal.

</details>

**5. ¿Es un número uno en una categoría prueba de éxito?**

<details><summary>Respuesta</summary>

No sin conocer categoría, fecha y ventas.

</details>

**6. ¿Qué conservarías fuera de la plataforma?**

<details><summary>Respuesta</summary>

Archivos fuente, portadas, metadatos, contratos, ISBN, historial y contactos consentidos.

</details>

**7. ¿Cuándo una caída de ventas no es culpa de la tienda?**

<details><summary>Respuesta</summary>

Cuando se explica por promociones anteriores, estacionalidad o cambios propios; hay que descartarlos.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Plataforma | platform | Intermediario que conecta oferta y demanda con reglas. |
| Algoritmo | algorithm | Pasos automáticos para ordenar o seleccionar. |
| Visibilidad | visibility | Probabilidad de que se muestre algo. |
| Ranking | ranking | Posición en una lista según un criterio. |
| Exclusividad | exclusivity | Compromiso de no ofrecer en otros canales. |
| Concentración | concentration | Peso de pocos canales en el total. |
| Agregador | aggregator | Servicio que distribuye a varias tiendas. |
| Contingencia | contingency | Plan para si algo ocurre. |

## Evidencia y criterio de aceptación

**Artefacto:** análisis de dependencia de plataformas de un catálogo con riesgos, alternativas y fecha de consulta.

Lista de verificación:

- Ingreso por canal y concentración.
- Reglas citadas con fecha.
- Afirmaciones etiquetadas.
- Cuatro riesgos evaluados.
- Escenarios calculados.
- Alternativas con costo y plazo.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Opinión sobre el algoritmo sin datos |
| Suficiente | Concentración, riesgos y alternativas |
| Sólido | Además, escenarios, etiquetas, fechas y plan de contingencia |

## Límites

No puedes conocer los algoritmos privados. Tus datos solo muestran tu parte del mercado. Las reglas y porcentajes cambian; verifica su vigencia. La normativa sobre plataformas difiere entre países y no es asesoría legal.

No recopiles datos de usuarios de una plataforma sin permiso ni infrinjas sus condiciones para estudiarla. Si usas inteligencia artificial, no le entregues credenciales ni datos privados y declara el uso. Presenta la matriz con texto además de color.

### ¿Debo salir de la plataforma más grande?

No necesariamente. Mide cuánto aporta y cuánto arriesgas, y construye alternativas antes de decidir.

### ¿Qué hago si no puedo descargar los informes?

Anota las cifras que la pantalla muestre, con la fecha, y declara la limitación. Pide al soporte una exportación. Un canal que no te deja conservar tu propia historia también es un riesgo que se registra.

### ¿Es mejor tener muchos canales pequeños?

No siempre. Muchos canales cuestan atención; importa más que ninguno concentre tanto que su fallo te deje sin ingresos, y que puedas atenderlos bien.

### ¿Puedo saber qué hace que el algoritmo me recomiende?

Solo en parte. Lee la documentación, prueba cambios en tus fichas de a uno y concluye con límites.

## Fuentes

- Amazon KDP, ayuda sobre KDP Reports: informes disponibles, plazos de actualización y diferencias entre estimaciones y pagos (oficial, consultada el 2026-12-26).
- Google Play Books Partner Center, ayuda sobre informes: visitas al libro, clics de compra y fechas de ganancias (oficial, consultada el 2026-12-26).
- Condiciones de uso y contenido de cada plataforma en que publiques, con fecha (sugerida, no consultada en esta versión).
- Reglamento (UE) 2019/1150 sobre equidad y transparencia para las empresas usuarias de servicios de intermediación en línea, como ejemplo de regulación (sugerida, no consultada en esta versión).
- John B. Thompson, Book Wars: la revolución digital en la edición y el peso de las plataformas (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Se une a Metadatos, identificadores y descubribilidad, a Autopublicación y plataformas y a IA aplicada al ecosistema editorial.

La siguiente clase, Ética y privacidad de datos, se ocupa de los datos de las personas: qué puedes recoger, para qué y por cuánto tiempo.

---

<div align="center">

**[← Clase 42.15](../../42/15/README.md) · [📘 Bloque 42](../../../partes/42-datos-analitica-y-economia-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 42.17 →](../../42/17/README.md)**

[⏮ Bloque 41](../../../partes/41-historia-del-libro-y-de-la-edicion.md) · [Bloque 43 ⏭](../../../partes/43-critica-y-teoria-literaria.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
