<div align="center">

# 📗 Clase 21.25 — Edición de colecciones y series

**Bloque 21 · Editorial tradicional y cargos · clase 25 de 28**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 21.24](../../21/24/README.md) · [📘 Bloque 21](../../../partes/21-editorial-tradicional-y-cargos.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 21.26 →](../../21/26/README.md)**

[⏮ Bloque 20](../../../partes/20-construccion-integral-de-un-libro.md) · [Bloque 22 ⏭](../../../partes/22-autor-profesional-y-negocio.md)

</div>

---

**Roles que más usan esta parte:** [Editor/a de adquisiciones](../../../roles/editor-adquisiciones.md) · [Lector/a editorial y dictaminador/a](../../../roles/lector-editorial-dictaminador.md) · [Editor/a de colección o serie](../../../roles/editor-coleccion.md) · [Editor/a de revista y publicaciones seriadas](../../../roles/editor-revista.md) · [Gerente / director/a editorial](../../../roles/gerente-editorial.md) · [Publisher y fundador/a de microeditorial](../../../roles/publisher-microeditor.md)

## Antes de empezar

En Líneas y colecciones editoriales definiste el criterio de una colección, y en Calendario de producción aprendiste a fechar un título hacia atrás. Ahora las dos cosas se combinan: vas a editar varios libros que el lector recibirá como parte de una misma cosa.

El caso conductor es ficticio. La editorial Puente Seco lanza «Cuadernos de oficio», una serie de ensayos breves, cada uno escrito por una persona distinta sobre un trabajo manual: el primero sobre encuadernación, el segundo sobre cestería, el tercero sobre reparación de relojes. Quien coordina es Leonor Vidal. El primer volumen está casi listo; la autora del segundo pregunta cuántas páginas debe escribir; el del tercero ha enviado un texto del doble de largo que el primero y sin bibliografía.

Vas a producir un archivo llamado `manual-serie.md` con las reglas de diseño, estructura, numeración y calendario de una serie, escrito de modo que una persona nueva pueda editar el volumen siguiente sin preguntarte.

Si no tienes una serie en mente, usa la ficticia o imagina una tuya. Ayuda mucho tener en la mesa tres o cuatro libros de una misma colección y compararlos: qué se repite, qué varía y dónde crees que alguien se saltó una regla.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Distinguir colección, serie, obra en varios volúmenes y obras completas.
2. Decidir qué elementos son fijos y cuáles variables en un conjunto de libros.
3. Elegir un sistema de numeración y de orden, con sus consecuencias.
4. Coordinar varios autores con criterios comunes sin uniformar sus voces.
5. Planificar un calendario que soporte el retraso de un volumen.
6. Redactar un manual de serie que otra persona pueda aplicar.

## Por qué importa

Un lector que compra el segundo volumen de una serie espera reconocerlo. Si cambia el tamaño, el lomo salta en la estantería; si cambia la estructura sin aviso, pierde la forma de usarlo; si el tono pasa de divulgativo a académico, se siente en otra casa. Cada incumplimiento es pequeño y juntos deshacen la promesa.

Para la editorial, una serie bien gobernada ahorra decisiones: no hay que diseñar de nuevo, ni discutir cada vez cómo se citan las fuentes. Mal gobernada, multiplica el trabajo, porque cada volumen reabre lo ya decidido y acaba siendo una excepción. Además, los problemas se arrastran: una mala decisión en el primer libro condiciona a todos los demás.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Coherencia | Elementos fijos compartidos | El lector reconoce y sabe usar el libro |
| Numeración | Orden visible y estable | Guía la compra y condiciona el calendario |
| Autoría múltiple | Criterios comunes con voces distintas | Evita uniformidad y dispersión |
| Continuidad de diseño | Plantillas y sistema de cubierta | Reduce coste y errores |
| Obras completas | Criterios textuales explícitos | Decide qué versión queda como referencia |
| Manual de serie | Memoria escrita de decisiones | La serie sobrevive a las personas |

## La idea, paso a paso

### Colección, serie y obra en volúmenes

Las palabras se usan de formas distintas según el país y la casa, así que conviene decir qué entiende cada una. En esta clase, una **colección** agrupa libros independientes bajo un criterio y una apariencia comunes. Una **serie** es un conjunto con un vínculo más estrecho, por tema, estructura o continuidad, y a menudo numerado. Una **obra en varios volúmenes** es una sola obra repartida, donde un tomo suelto está incompleto. Las **obras completas** reúnen la producción de una persona según criterios de edición.

La diferencia no es académica. En una colección puedes publicar el título que quieras cuando esté listo. En una novela en tres partes, la segunda no puede salir antes que la primera. En unas obras completas, hay que decidir desde el principio qué se considera «completo». Cuanto más estrecho es el vínculo, más rígido el calendario y más cara la corrección de un error inicial.

Existen también formas mixtas, como series dentro de colecciones o números monográficos de una revista. La regla práctica es preguntar tres cosas: si cada libro se entiende solo, si el orden importa y si el lector espera tenerlos todos.

### La promesa de la serie

Antes de hablar de márgenes hay que escribir qué se promete. Una frase basta si es precisa: «ensayos breves en los que una persona que ejerce un oficio explica cómo se aprende y qué se pierde cuando desaparece». Eso excluye la historia académica del gremio y el manual paso a paso, aunque ambos hablen de cestería.

La promesa sirve para decidir en los casos dudosos. ¿Entra un volumen escrito por un sociólogo que no ejerce el oficio? Según esa frase, no. Si la editorial quiere que entre, debe cambiar la frase a sabiendas y no hacer una excepción silenciosa. Cambiar de promesa a mitad de serie afecta a quien compró los primeros.

![Cuatro niveles anidados de una serie, desde la promesa al lector en el exterior hasta la voz propia de cada volumen en el centro](../../../assets/diagramas/clases/21-25-1.svg)

Las capas muestran que lo que más se repite está fuera y lo más libre, dentro. Un volumen puede decidir casi todo sobre su tema, poco sobre su estructura y nada sobre el formato. El esquema es una guía: algunas series dejan variar la cubierta de forma radical y mantienen solo una voz; lo importante es que la elección de qué es fijo se haya hecho.

### Elementos fijos y variables

Haz dos listas. Los **fijos** no se discuten en cada volumen: formato, encuadernación, papel, retícula, tipografía, sistema de cubierta, lomo, estructura general, criterios de citación y de estilo, extensión aproximada, precio o franja. Los **variables** son los que cada libro decide: color dentro de una gama, imagen, número de capítulos dentro de un margen, apéndices.

Fijar demasiado ahoga. Si todos los volúmenes deben tener exactamente seis capítulos, el relojero que necesita cinco inventará un sexto de relleno. Fijar demasiado poco disuelve la serie. Un rango, «entre cinco y siete capítulos, con una sección final común», suele servir mejor que un número.

Cada elemento fijo debería tener su razón anotada. «Extensión de veinticinco mil a treinta mil palabras, para que se lea en una tarde y el lomo admita título horizontal». Cuando alguien pida saltársela, la razón permite juzgar si la petición la respeta.

### Extensión, lomo y coste

La extensión no es solo literaria. Determina páginas, y las páginas determinan lomo, peso, coste de impresión y precio. Un volumen del doble de largo no cabe en el precio de la serie o rompe su economía. Por eso el manual da la extensión con una tolerancia y dice qué pasa si se excede: se recorta, se ajusta la composición dentro de límites legibles o se aprueba como excepción con su precio.

Lo que no conviene es encajar el texto largo reduciendo el cuerpo de letra y los márgenes. El lector lo nota, se perjudica la accesibilidad y el volumen deja de parecer de la familia.

### Numeración y orden

Numerar es prometer. El número en el lomo invita a completar la colección y a preguntar cuándo sale el siguiente. También fija un orden que puede volverse incómodo.

Hay varias opciones. **Numerar por orden de publicación**: el número se asigna cuando el volumen va a imprenta, no cuando se contrata; así un retraso no deja huecos. **Numerar por orden de lectura**: necesario cuando hay continuidad, obliga a publicar en secuencia. **No numerar**: máxima libertad, menos impulso de colección. 

Un error frecuente es anunciar el número y el tema de volúmenes que aún no tienen texto. Si el tres se cae, queda un hueco visible o hay que renumerar, lo que rompe catálogos, pedidos y bibliotecas. Los números ya publicados no se reutilizan.

Cada volumen necesita además sus identificadores. Un libro recibe su ISBN por edición y formato; la serie, en algunos casos, puede tener un ISSN, que identifica publicaciones que continúan sin un final previsto y lo asigna la agencia nacional correspondiente. Antes de decidir si aplica, consulta esa agencia, porque los criterios son suyos. En los metadatos, el nombre de la serie y el número deben escribirse siempre igual.

### Varios autores, una serie

Cuando cada volumen tiene autor distinto, quien coordina la serie hace de puente. Su primera herramienta es entregar las reglas **antes** de que la persona escriba, no como corrección posterior. La segunda es un capítulo de muestra temprano, que permite hablar de tono y estructura cuando cambiar es barato.

Coherencia no es homogeneidad. Se puede exigir que cada capítulo abra con una escena del taller y dejar libre cómo se escribe. No se debe reescribir a un autor para que suene como el anterior. La pregunta para cada intervención es si protege la promesa o solo el gusto del coordinador.

Los contratos individuales conviene que sean compatibles: mismos derechos, territorios y duración siempre que sea posible. Si el volumen dos vence antes que los demás o no autoriza el audio, la serie no se podrá reeditar ni licenciar como conjunto. Las diferencias de porcentaje pueden existir, pero hay que registrarlas. Lo que sea válido depende de la ley aplicable y esto no es asesoría legal.

Si hay prólogo común, firma de una dirección de serie o un apéndice compartido, decide quién es titular de esos textos, qué se paga por ellos y qué ocurre si esa persona deja el proyecto.

### Criterios de estilo compartidos

La **hoja de estilo de la serie** recoge lo que se decide una vez: cómo se escriben las cifras, las medidas, los nombres de herramientas, las voces de otras lenguas, las citas y las notas. Cada volumen añade su hoja propia para su vocabulario, sin contradecir la común.

Los oficios plantean un caso típico: el mismo utensilio tiene nombres distintos según la región. La regla puede ser conservar el nombre que usa quien escribe y explicar el equivalente la primera vez. Se anota para que el siguiente volumen haga lo mismo.

### Continuidad de diseño

El diseño de serie se construye pensando en el volumen que todavía no existe. La cubierta debe funcionar con un título de una palabra y con uno de ocho; con una imagen clara y con una oscura. El lomo, con veinte páginas más o menos. Prueba el sistema con casos extremos inventados antes de aprobarlo.

Guarda plantillas maestras con estilos de párrafo nombrados, rejilla, y archivo de cubierta con zonas fijas y variables. Anota las licencias de tipografías e imágenes, porque una fuente licenciada para un proyecto puede no cubrir otros usos. Cuando alguien cambie la plantilla, debe quedar registrado y decidirse si los volúmenes anteriores se actualizan al reimprimir.

### Reedición de obras completas

Reunir la obra de una persona plantea decisiones que no existen en un libro nuevo. ¿«Completo» incluye juvenilia, cartas, borradores, textos que ella rechazó? ¿Se toma como base la primera edición, la última revisada en vida o un manuscrito? ¿Se corrigen erratas en silencio o se señalan? ¿Se moderniza la ortografía?

No hay una respuesta única, y cada tradición filológica tiene la suya. Lo imprescindible es declararlo en una nota editorial, aplicarlo igual en todos los tomos y conservar el registro de las intervenciones. Cambiar de criterio en el tomo cuatro deja al lector sin saber si una diferencia es de la autora o de la edición.

Además hay derechos: textos que pertenecen a otras editoriales, herederos, traducciones. Conviene resolverlo antes de anunciar «obras completas», porque basta un título no disponible para que el adjetivo sea falso.

### Coherencia entre volúmenes: lo que hay que revisar

La coherencia no se comprueba sola. Antes de enviar un volumen nuevo, ponlo al lado de los anteriores y recórrelos con una lista corta: el orden de las páginas preliminares, la forma de los títulos de capítulo, el folio y las cabeceras, la disposición de las notas, el formato de la bibliografía, los créditos, la solapa o contracubierta y la lista de «otros títulos de la serie». Son los sitios donde las diferencias se cuelan porque nadie los lee con atención.

Revisa además las afirmaciones que se cruzan. Si el volumen de encuadernación dice que un gremio desapareció en una década y el de cestería cita el mismo gremio con otra, alguien se equivoca o habla de cosas distintas. Un índice interno de nombres, herramientas y fechas, alimentado con cada libro, permite detectarlo sin releerlo todo. No tiene que publicarse.

Las remisiones entre volúmenes merecen prudencia. «Como se verá en el tomo cuatro» envejece mal si ese tomo cambia de número, de título o no llega a existir. En una serie de libros independientes, la regla segura es remitir solo a lo ya publicado.

### El calendario de una serie

Una serie tiene un ritmo que el lector y las librerías aprenden: dos volúmenes al año, por ejemplo. El calendario se construye con varios libros en fases distintas al mismo tiempo: mientras uno se imprime, otro se corrige y un tercero se escribe.

Mantén un **colchón de volúmenes**, es decir, no empieces a publicar cuando solo el primero está escrito, si el ritmo anunciado es exigente. Cuántos tener listos depende del riesgo que se acepte y del dinero disponible, porque cada texto terminado y no publicado es inversión detenida.

![Cuatro cuadrantes que cruzan si el orden de los volúmenes importa y si la fecha está comprometida para decidir la respuesta](../../../assets/diagramas/clases/21-25-3.svg)

La matriz ordena la respuesta al retraso con las dos preguntas que más pesan. El cuadrante más duro es el de orden fijo y fecha anunciada, y por eso las series con continuidad deberían anunciar menos y más tarde. El esquema no incluye el coste para las personas autoras ni los pagos vinculados a fechas, que también cuentan.

### Las cuentas de una serie

Una serie tiene costes que se pagan una vez y costes que se repiten. El diseño del sistema, las plantillas y el manual se pagan al principio y se reparten entre todos los volúmenes. La edición, la corrección, la maqueta y la impresión de cada uno se pagan cada vez. Por eso el primer libro suele parecer caro y los siguientes, más baratos. Esa ventaja solo existe si de verdad se publican los siguientes y si respetan la plantilla: cada excepción de diseño devuelve parte del coste inicial.

El precio común ayuda a quien compra y complica a quien calcula. Si un volumen cuesta más de imprimir, por páginas o por imágenes, la casa gana menos con él o sube su precio y rompe la regularidad. Fija una franja y un máximo de páginas compatible. Antes de anunciar el precio de la serie, calcula el caso más caro que las reglas permiten, no el promedio.

Las ventas tampoco se reparten por igual. Es frecuente que el primer volumen se venda más, porque es la puerta de entrada, y que los siguientes dependan de él. Puede ocurrir al revés cuando un autor tardío atrae a su propio público. No lo supongas: compara volumen a volumen cuando tengas datos y decide las reimpresiones por separado, sin olvidar que un número agotado en medio de la colección molesta más que un título suelto agotado.

### Paquetes, estuches y reimpresiones

Vender varios volúmenes juntos, en un estuche o a precio conjunto, parece trivial y tiene consecuencias: un identificador propio para el conjunto, existencias de todos a la vez y reglas sobre regalías de cada autor cuando el precio se reparte. Si los contratos no lo prevén, habrá que pedir conformidad. Las leyes sobre precio del libro, donde existen, pueden limitar descuentos o ventas conjuntas; verifícalo en el mercado correspondiente.

Al reimprimir un volumen antiguo después de haber afinado el diseño, decide si se actualiza o se conserva. Actualizar mejora el conjunto y crea dos estados del mismo libro; conservar mantiene la historia y deja visible la diferencia. Cualquiera de las dos opciones es defendible si se anota y se comunica a quien lleva los metadatos. Lo mismo vale para las correcciones de contenido: un dato erróneo del volumen uno se corrige en la reimpresión, y si afecta a lo que dicen los demás, se revisa también.

### La dirección de una serie

Algunas colecciones las dirige una persona externa, experta en el tema, que propone autores y revisa contenidos. Aporta criterio y contactos. También abre preguntas que deben resolverse por escrito: quién decide el último sí, quién edita el texto, cómo se paga, si la dirección figura en los créditos, qué pasa con los volúmenes contratados si esa persona se va y si el nombre o el concepto de la serie le pertenecen a ella, a la casa o a ambos.

El reparto típico que evita choques separa niveles: la dirección externa propone y valora el contenido; la editorial decide la contratación, el dinero, el diseño y el calendario. Cualquiera que sea el reparto, un autor no debería recibir instrucciones contradictorias de dos personas. Establece un solo canal de cambios para el texto.

También hay que vigilar la cercanía. Quien dirige una serie puede proponer a colegas, discípulos o a sí mismo. No es necesariamente un problema, pero debe declararse y evaluarse como cualquier otra propuesta.

### Licenciar y traducir una serie

Una serie puede interesar fuera como conjunto. Quien la adquiere en otra lengua quizá quiera todos los volúmenes, algunos o solo el concepto. Para responder hay que saber, volumen por volumen, qué derechos tiene la casa, en qué territorio, hasta cuándo y con qué reparto. Si el diseño incorpora fotografías con permiso limitado, el comprador tendrá que negociarlo aparte.

También conviene decidir qué del sistema viaja: el nombre, la cubierta, la numeración. Una edición extranjera que publica el tres primero y sin número puede ser razonable comercialmente, pero la casa debe haberlo autorizado. Registrar esas condiciones desde el principio ahorra reconstruirlas cuando llega la oferta y hay prisa.

### Abrir, pausar y cerrar

Una serie puede terminar. Puede haberse previsto un número de volúmenes o cerrarse porque dejó de sostenerse. Define desde el principio con qué señales se revisará: ventas respecto de la estimación, disponibilidad de autores, capacidad del equipo. Si se cierra, se informa a los autores con contrato, se cumple lo pactado y se comunica a lectores y librerías con honestidad. No dejes un tercer tomo anunciado durante años.

### El manual de serie

El **manual** es el documento que contiene la promesa, las reglas, las razones, las plantillas, el calendario, los responsables y el registro de excepciones. Debe ser corto para que se lea: unas pocas páginas y anexos. Tiene fecha y versión, y alguien que lo mantiene.

![Secuencia de cinco pasos para incorporar un volumen nuevo, desde comprobar el encaje hasta actualizar el manual con lo aprendido](../../../assets/diagramas/clases/21-25-2.svg)

La secuencia cierra con una actualización, que es la parte que más se olvida. Cada volumen plantea algo que nadie previó; si la respuesta queda en un correo, el siguiente la volverá a discutir o la resolverá de otro modo. El flujo supone volúmenes independientes; en una obra continua, el encaje se comprueba sobre el plan completo y no libro a libro.

### Pensar la serie desde el metadato

Una parte de la coherencia no se ve en la mesa sino en los catálogos. Si el volumen uno declara la serie como «Cuadernos de oficio», el dos como «Cuadernos de Oficio (Puente Seco)» y el tres la omite, las tiendas no los agrupan y quien busca el conjunto no lo encuentra. El manual debe dar la cadena exacta, con sus mayúsculas, el campo donde va el número y la forma de escribirlo, «2» y no «II» o «núm. 2», según lo que se decida.

Incluye también las palabras que comparten todos los volúmenes en la descripción y las que distinguen cada uno. Una frase fija sobre la serie ayuda, pero no debe ocupar el espacio que necesita el libro concreto. Cada vez que salga un título, revisa las fichas de los anteriores: el enlace «otros libros de la serie» envejece solo.

## Ejemplo guiado

### El texto demasiado largo

Todos los personajes y textos son inventados. Fabián Ordás entrega el volumen sobre relojes con cincuenta y ocho mil palabras; la serie pide entre veinticinco y treinta mil. No trae bibliografía.

Leonor revisa primero si el problema es suyo. El encargo que envió decía «un texto breve». No daba cifras ni pedía fuentes. La responsabilidad es compartida, y eso cambia el tono de la conversación.

Después lee contra la promesa. Encuentra tres materiales: el aprendizaje del autor en el taller, que responde exactamente; una historia del reloj mecánico de veinte mil palabras; y un anexo técnico de reparaciones. La propuesta: conservar el primero, reducir la historia a lo que ayude a entender el oficio y sacar el anexo, que podría publicarse en la web del sello.

El mensaje que prepara:

> Antes: «Fabián, es larguísimo, hay que cortar la mitad. Las reglas son las reglas.»
>
> Después: «Fabián, las páginas del taller son justo lo que la serie busca. El volumen tiene que quedar en unas treinta mil palabras para mantener formato y precio, y no te di esa cifra al encargarlo. Te propongo conservar íntegros los capítulos del aprendizaje, condensar la parte histórica a unas seis mil y publicar el anexo técnico en nuestra web. Hablémoslo antes de que toques nada.»

Fabián acepta condensar y pide conservar el anexo en el libro. Acuerdan cuatro páginas. Leonor escribe en el manual: extensión con cifra y tolerancia, bibliografía breve obligatoria y capítulo de muestra antes del texto completo. La regla nueva nace del caso.

### La página del manual

Extracto ficticio de «Cuadernos de oficio»:

> **Promesa.** Una persona que ejerce un oficio explica cómo se aprende.
> **Extensión.** De 25.000 a 30.000 palabras; más de 33.000 requiere aprobación escrita.
> **Estructura.** De cinco a siete capítulos; el último, «Lo que no se puede enseñar»; glosario del taller; bibliografía de hasta dos páginas.
> **Numeración.** Se asigna al enviar a imprenta. No se anuncian números de volúmenes sin texto cerrado.
> **Diseño.** Plantilla común; color propio de una gama de ocho; una fotografía de manos en la cubierta.
> **Excepciones.** Se anotan con fecha, motivo y quién las aprueba.

El caso de la fotografía de manos se prueba pronto: la autora de cestería no quiere aparecer ni parcialmente. Se admite la fotografía de la pieza en proceso y se anota como excepción. Si las excepciones se repiten, la regla está mal y hay que reescribirla.

El extracto ocupa menos de una página y ya resuelve las preguntas que hicieron los tres primeros autores. Lo que no responde todavía, como el número de fotografías interiores, se anota al pie como pendiente, con nombre y fecha, para que nadie crea que la omisión es una libertad.

### Cuando el dos no llega

El volumen de cestería se retrasa tres meses por una lesión de la autora. El orden es libre y la fecha de primavera estaba anunciada. Leonor adelanta relojes, que ya está corregido; como el número se asigna al enviar a imprenta, relojes será el dos y no queda hueco. Avisa a distribución del cambio de título en primavera, envía a la autora un mensaje sin reproches con nueva fecha y revisa que ningún material impreso mencione un orden.

### Cuatro tomos de una autora

Segundo caso, también ficticio. Puente Seco quiere reunir los cuentos de Amalia Ríos, fallecida, cuyos herederos apoyan el proyecto. El título propuesto es «Cuentos completos».

Leonor inventaría primero. Hay tres libros publicados en vida, doce cuentos sueltos en revistas y una carpeta con diez textos inéditos, algunos tachados. Uno de los libros pertenece todavía, por contrato, a otra editorial. Antes de cualquier diseño hay tres preguntas: ¿se puede incluir ese libro?, ¿qué quería la autora para los inéditos?, ¿qué versión se toma cuando un cuento cambió entre la revista y el libro?

Los herederos responden que no hay instrucciones escritas. Se decide: texto base, la última versión publicada en vida; los inéditos no tachados, en un apéndice identificado como tal; los tachados, fuera; las variantes importantes, en una nota breve. Como el libro cedido a otra casa no se libera hasta dentro de dos años, se descarta llamar «completos» a la colección y se anuncia como «Cuentos reunidos, tomos I a III», dejando abierta la incorporación.

La nota editorial que encabeza el primer tomo, texto inventado, dice: «Reunimos aquí los cuentos que Amalia Ríos publicó en libro y en revistas, salvo los de un volumen cuyos derechos no están hoy disponibles. Seguimos la última versión que ella vio impresa. Corregimos erratas evidentes sin señalarlo y conservamos su puntuación. Los textos que no publicó aparecen aparte». Cuatro frases dicen qué hay, qué falta y por qué se puede confiar en lo que se lee.

## Práctica

**Materiales:** tres o cuatro libros de una colección real para observar, editor de texto y hoja de cálculo. **Tiempo:** unos 120 minutos.

1. **Observar, 25 minutos.** Compara los libros reales: anota fijos, variables y posibles excepciones, sin afirmar intenciones que no puedes comprobar.
2. **Promesa y reglas, 30 minutos.** Define tu serie y redacta elementos fijos y variables con su razón.
3. **Numeración y metadatos, 15 minutos.** Elige sistema y escribe cómo se nombrará la serie en cada catálogo.
4. **Calendario, 30 minutos.** Planifica tres volúmenes solapados en una hoja, `calendario-serie.csv`.
5. **Prueba de fuego, 20 minutos.** Inventa un volumen que no encaja del todo y resuélvelo con el manual. Corrige lo que no sirvió.

Entrega `manual-serie.md` y el calendario. Si usas inteligencia artificial para proponer temas o reglas, decláralo y comprueba que no invente series, normas de identificadores ni ejemplos presentados como reales.

## Ejercicios

### 1. Clasifica

Una trilogía, una biblioteca de clásicos sin numerar y las cartas reunidas de una autora en cuatro tomos.

**Criterio de aceptación:** dices para cada una si el orden importa y si un tomo se entiende solo. **Pista:** las respuestas condicionan el calendario.

### 2. Fijo o variable

Clasifica diez elementos de tu serie y justifica tres.

**Criterio de aceptación:** cada fijo tiene una razón comprobable. **Solución comentada:** si la razón es «queda bien», es una preferencia y puede ser variable.

### 3. El número

Anunciaste seis volúmenes numerados y el cuarto se cancela. Propón qué hacer.

**Criterio de aceptación:** consideras catálogos, lectores y contratos. **Solución posible:** si aún no salió ninguno de los posteriores, el siguiente toma el cuatro y se corrigen los anuncios; si ya salió el cinco, no se renumera y se explica el hueco.

### 4. La excepción

Un autor quiere una cubierta distinta. Responde por escrito.

**Criterio de aceptación:** valoras la promesa y ofreces una alternativa dentro del sistema. **Pista:** pregunta qué quiere lograr con el cambio.

### 5. Criterio textual

Redacta la nota editorial de unas obras reunidas ficticias.

**Criterio de aceptación:** dice qué se incluye, qué se excluye, texto base y tipo de correcciones. **Pista:** evita «completas» si no lo son.

### 6. Traspaso

Entrega tu manual a otra persona y pídele que planifique el volumen cuatro.

**Criterio de aceptación:** lo hace sin consultarte más de dos veces y sus preguntas quedan incorporadas. **Pista:** anota cada duda como una carencia del documento.

**Ensaya una decisión difícil.** Antes de dar el manual por bueno, escribe en él qué harías ante tres situaciones: un volumen que llega un año tarde, una persona autora que quiere retirar su libro de la serie y una propuesta excelente que no cumple la promesa. Para cada una, indica quién decide y en qué plazo. No hace falta acertar con la solución; hace falta que exista un camino antes de que la urgencia lo improvise.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Cada volumen parece de otra casa | Reglas en la cabeza de alguien | Manual y plantillas |
| Voces uniformadas | Se confunde coherencia con estilo único | Fijar estructura, no la voz |
| Huecos en la numeración | Se numeró al contratar | Numerar al imprimir o anunciar menos |
| Un tomo del doble de grosor | No se dio extensión | Cifra, tolerancia y muestra temprana |
| Ritmo roto tras el segundo | No hay colchón | Escribir y producir solapado |
| La serie no puede licenciarse junta | Contratos dispares | Alinear derechos y plazos |

El más costoso es lanzar sin probar el sistema con casos extremos: las correcciones posteriores obligan a elegir entre incoherencia y reimpresión. El más frecuente es no registrar excepciones, que acaban redefiniendo la serie sin que nadie lo decidiera.

## Autoevaluación

**1. ¿Qué distingue una serie de una obra en varios volúmenes?**

<details><summary>Respuesta</summary>

En la serie cada libro suele poder leerse solo; en la obra en volúmenes un tomo está incompleto. Eso condiciona orden y calendario.

</details>

**2. ¿Cuándo conviene asignar el número?**

<details><summary>Respuesta</summary>

Si el orden es libre, al enviar a imprenta, para no dejar huecos por cancelaciones o retrasos.

</details>

**3. ¿Por qué no resolver un exceso de extensión con letra pequeña?**

<details><summary>Respuesta</summary>

Perjudica la lectura y la accesibilidad y rompe la familia del diseño.

</details>

**4. ¿Qué debe contener una nota editorial de obras reunidas?**

<details><summary>Respuesta</summary>

Alcance, exclusiones, texto base, criterios de corrección y modernización e intervenciones.

</details>

**5. ¿Qué es un colchón de volúmenes y qué cuesta?**

<details><summary>Respuesta</summary>

Textos terminados antes de necesitarse. Protege el ritmo a cambio de inversión detenida.

</details>

**6. ¿Cómo se mantiene la voz de cada autor?**

<details><summary>Respuesta</summary>

Fijando estructura y criterios, y justificando cada intervención por la promesa y no por el gusto.

</details>

**7. ¿Qué señal indica que una regla está mal?**

<details><summary>Respuesta</summary>

Que se piden y conceden excepciones repetidas por buenas razones.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Serie | series | Conjunto de obras con vínculo estrecho, a menudo numerado |
| Obra en varios volúmenes | multi-volume work | Obra única repartida en tomos |
| Obras completas | collected works | Reunión de la producción según criterios declarados |
| Manual de serie | series bible | Documento con reglas y decisiones de la serie |
| Elemento fijo | fixed element | Rasgo común que no se decide por volumen |
| Texto base | copy-text | Versión tomada como referencia al editar |
| ISSN | ISSN | Identificador de recursos que continúan |
| Colchón | backlog | Volúmenes preparados antes de su fecha |

## Evidencia y criterio de aceptación

La evidencia es un manual de serie con reglas de diseño, estructura, numeración y calendario.

- [ ] La promesa cabe en una frase y excluye algo.
- [ ] Fijos y variables tienen razón.
- [ ] La numeración y los metadatos están definidos.
- [ ] Hay calendario de al menos tres volúmenes solapados y plan de retraso.
- [ ] Las excepciones tienen registro.
- [ ] Una persona ajena pudo aplicarlo.
- [ ] Se declara el uso de IA.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Descripción de la apariencia sin reglas |
| Suficiente | Manual aplicable con calendario y numeración |
| Sólido | Además justifica, prueba casos extremos y prevé cambios y cierre |

## Límites

No se desarrolla la edición crítica, que tiene métodos propios, ni la gestión de publicaciones periódicas. Las prácticas de numeración e identificadores dependen de agencias y normas que conviene consultar en su versión vigente. Los contratos y derechos de obras reunidas dependen de la ley aplicable y requieren asesoría; nada de esto lo es.

La inteligencia artificial puede ayudar a comparar volúmenes o a detectar discrepancias de estilo, pero confunde variaciones legítimas con errores y puede borrar rasgos de una voz. Los textos de autores no deben cargarse en servicios externos sin permiso.

Un diseño de serie debe probarse también para quien lee con dificultad: contraste en todos los colores de la gama, tamaño de letra suficiente y lomo legible. Y la promesa de completar una serie es un compromiso con quien compró el primer volumen.

### Preguntas frecuentes

#### ¿Cuántos volúmenes hacen falta para que sea una serie?

Depende de la intención declarada. Lo que la define es el vínculo y la promesa de continuidad, no un número.

#### ¿Puedo cambiar el diseño a mitad de camino?

Sí, con decisión explícita, pensando en quien colecciona y en si las reimpresiones se actualizan.

## Fuentes

- *The Chicago Manual of Style*, University of Chicago Press. Qué respalda: tratamiento de series, volúmenes y portadillas. (verificada: https://www.chicagomanualofstyle.org/book/ed18/frontmatter/toc.html; consultada el 2026-12-25)
- Agencia Internacional del ISBN, manual de usuario. Qué respalda: asignación de identificadores por edición y formato, también en obras en varios volúmenes. (verificada: https://www.isbn-international.org/content/isbn-assignment; consultada el 2026-12-25)
- Centro Internacional del ISSN, criterios de asignación. Qué respalda: identificación de recursos continuados. (verificada: https://www.issn.org/understanding-the-issn/what-is-an-issn/; consultada el 2026-12-25)
- Robert Bringhurst, *The Elements of Typographic Style*, Hartley & Marks. Qué respalda: coherencia tipográfica. (ficha confirmada: http://catalogue.bnf.fr/ark:/12148/cb42459814j; consultada el 2026-12-25; contenido no consultado)
- Philip Gaskell, *A New Introduction to Bibliography*, Oxford University Press. Qué respalda: la atención a ediciones y estados de un texto. (ficha confirmada: http://catalogue.bnf.fr/ark:/12148/cb37437058n; consultada el 2026-12-25; contenido no consultado)

## Conexiones y siguiente paso

Esta clase desarrolla Líneas y colecciones editoriales y usa Calendario de producción. Se relaciona con Diseñador/a editorial y maquetador/a, con Responsable de metadatos, con Contrato de edición y con el bloque de revistas y publicaciones seriadas.

Hasta aquí una sola casa decidía. En Edición de coediciones verás qué cambia cuando dos o más editoriales comparten un libro o una serie.

---

<div align="center">

**[← Clase 21.24](../../21/24/README.md) · [📘 Bloque 21](../../../partes/21-editorial-tradicional-y-cargos.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 21.26 →](../../21/26/README.md)**

[⏮ Bloque 20](../../../partes/20-construccion-integral-de-un-libro.md) · [Bloque 22 ⏭](../../../partes/22-autor-profesional-y-negocio.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
