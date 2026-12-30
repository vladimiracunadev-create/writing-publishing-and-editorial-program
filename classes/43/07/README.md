<div align="center">

# 📗 Clase 43.07 — Analítica web y de campañas

**Bloque 43 · Datos, analítica y economía editorial · clase 7 de 18**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 43.06](../../43/06/README.md) · [📘 Bloque 43](../../../partes/43-datos-analitica-y-economia-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 43.08 →](../../43/08/README.md)**

[⏮ Bloque 42](../../../partes/42-historia-del-libro-y-de-la-edicion.md) · [Bloque 44 ⏭](../../../partes/44-critica-y-teoria-literaria.md)

</div>

---

**Roles que más usan esta parte:** [Gerente comercial y de ventas](../../../roles/gerente-comercial-ventas.md) · [Gerente de marketing editorial](../../../roles/gerente-marketing-editorial.md) · [Analista de datos editoriales](../../../roles/analista-datos-editoriales.md)

## Antes de empezar

En la clase anterior leíste informes que otros construyen. Ahora mides lo que ocurre en espacios donde controlas algo más: tu sitio web, tu boletín, tus campañas. De las clases de marketing del libro traes la idea de público, mensaje y canal; de la clase de metadatos, que la descubribilidad depende de cómo te encuentran.

El caso conductor es la editorial inventada **Ediciones Faro de Tinta**. Su editora ficticia, Lucía Paredes, va a anunciar un libro a la lista de correo. Tiene dos asuntos en mente. Envía el primero a la mitad de la lista y el segundo a la otra mitad. El segundo obtiene más clics y alguien propone adoptar para siempre esa fórmula. Antes de hacerlo, Lucía necesita saber si la diferencia es real, si se puede atribuir al asunto y si respeta a las personas a quienes escribe.

Vas a producir `plan-medicion.md`: un **plan de medición de una campaña** con objetivo, métricas, fuente de datos y criterio de éxito. Las cifras de los ejemplos son inventadas.

## Resultados de aprendizaje

Al terminar la clase podrás:

1. Formular un objetivo de campaña y elegir las métricas que lo reflejan, descartando las decorativas.
2. Definir visita, fuente de tráfico, clic, conversión y costo por resultado sin confundirlos.
3. Diseñar y leer una prueba A/B sencilla con un solo cambio y una regla de decisión escrita antes.
4. Distinguir correlación de causa y reconocer una muestra demasiado pequeña para concluir.
5. Etiquetar enlaces para saber de dónde llega cada visita.
6. Planificar la medición respetando la privacidad, el consentimiento y la accesibilidad.

## Por qué importa

Promocionar un libro cuesta dinero y sobre todo tiempo. Sin medir, se repite lo que se hace por costumbre y se abandona lo que parece no funcionar sin saberlo. Medir mal es casi peor: atribuir a un anuncio las ventas que habrían ocurrido igual, o sacar una regla de diez clics.

Además, medir lectores es tratar datos sobre personas. El boletín, las cookies de una web y los enlaces rastreados pueden decir mucho sobre alguien. Un buen plan de medición recoge lo justo para decidir y lo explica con claridad a quien lo recibe.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Objetivo | Define qué cambio buscas | Sin él, cualquier cifra sirve |
| Fuente de tráfico | Indica de dónde llega la visita | Permite invertir donde funciona |
| Conversión | Proporción que hace lo deseado | Une interés con resultado |
| Costo por resultado | Gasto dividido por acciones logradas | Compara esfuerzos distintos |
| Prueba A/B | Compara versiones con grupos al azar | Permite sospechar causa |
| Privacidad | Limita qué y cómo se mide | Protege a lectores y a la editorial |

## La idea, paso a paso

### Empieza por el objetivo

Una campaña sin objetivo se evalúa con la cifra que mejor la hace ver. Escribe el objetivo como un cambio observable, con plazo y cantidad aproximada: «conseguir 40 reservas del libro antes del día de lanzamiento», «sumar 150 suscriptores interesados en divulgación antes de la feria». Un objetivo como «dar visibilidad» no dice cómo sabrás si lo lograste.

Del objetivo sale la **métrica principal**, la que decide si la campaña funcionó, y una o dos **métricas de apoyo** que ayudan a explicar el resultado. Y conviene una **métrica de contrapeso** que vigile el daño posible, por ejemplo las bajas del boletín si envías más correos.

### El recorrido de la persona

Entre el mensaje y el resultado hay pasos. Alguien ve un anuncio o recibe un correo, hace clic, llega a una página, lee y, a veces, reserva. En cada paso se pierde gente. Medir por etapas te permite ver dónde. Si muchas personas hacen clic y casi nadie reserva, quizá la página no cumple lo que prometió el mensaje; si casi nadie hace clic, el problema puede estar en el asunto, el momento o la relevancia.

![Secuencia desde que alguien ve un mensaje hasta que compra o se suscribe, pasando por clic, visita a la página y acción deseada](../../../assets/diagramas/clases/43-07-1.svg)

La secuencia muestra cinco etapas. La conclusión que sostiene es que cada etapa responde a una pregunta distinta y requiere su propia métrica. Deja de valer si se supone que las personas siguen el camino en línea recta: muchas ven el anuncio hoy, compran en una librería la semana siguiente y ningún sistema lo conecta.

### Visitas, sesiones y personas

Una **visita** o sesión es un periodo de actividad en tu sitio; una **persona** puede hacer varias, y un mismo navegador puede ser usado por varias personas. Las herramientas de analítica estiman usuarios con identificadores que se pierden al borrar cookies, cambiar de dispositivo o rechazar el seguimiento. Cuando informes «usuarios», escribe que es una estimación de la herramienta.

Una **página vista** cuenta cargas, no lecturas. Quien abre tu página y la cierra al segundo cuenta igual que quien la lee completa. El tiempo en página y la profundidad de desplazamiento son aproximaciones con sus propios errores. No las conviertas en «interés» sin más.

### Fuentes de tráfico y enlaces etiquetados

La **fuente de tráfico** dice de dónde llega una visita: un buscador, una red social, el boletín, un enlace en otro sitio o la dirección escrita a mano. Las herramientas la deducen y a veces se equivocan o la dejan como «directa» cuando no tienen información.

Para mejorarla se añaden **parámetros de campaña** a los enlaces. La ayuda de Google Analytics, consultada el 2026-12-26, describe los parámetros conocidos como UTM y recomienda incluir siempre la fuente, el medio y el nombre de la campaña, usar nombres coherentes en minúsculas porque distinguen mayúsculas y revisar la información en los informes de adquisición de tráfico. Un ejemplo ficticio de enlace para el boletín podría indicar fuente «boletin», medio «correo» y campaña «lanzamiento-faros».

Dos cuidados. Nunca pongas en la dirección datos personales, como nombres o correos, porque las direcciones quedan registradas en muchos sitios. Y mantén un registro de los enlaces que creaste, con su fecha y su propósito, para no inventar nombres distintos para lo mismo.

### Conversión

Una **conversión** es la acción que consideras éxito: compra, reserva, alta. En algunas herramientas el concepto se llama **evento clave**; la ayuda de Google Analytics lo define como un evento que mide una acción especialmente importante para el éxito del negocio. La **tasa de conversión** es conversiones dividido por el número de oportunidades, que puedes definir como visitas, clics o envíos. Dilo siempre: una tasa sobre visitas no es la misma que sobre envíos.

Ejemplo ficticio: un correo llega a 1.000 personas, 90 hacen clic y 9 reservan. La tasa de clic sobre envíos es 9 %; la conversión sobre clics, 10 %; sobre envíos, 0,9 %. Las tres cifras son correctas y responden preguntas distintas.

### Costo por resultado

El **costo por resultado** es el gasto total dividido por el número de resultados. Si un anuncio cuesta 120 unidades monetarias y produce 30 clics, el costo por clic es 4. Si de ellos salen 6 ventas, el costo por venta es 20. Si el margen de contribución por ejemplar es 5, cada venta atribuida pierde 15, a menos que la campaña genere valor posterior, como lectores que compran otros títulos. Ese valor futuro es una hipótesis hasta que lo mides.

Incluye el tiempo cuando sea relevante. Una campaña «gratis» que ocupa tres días de trabajo cuesta tres días. Compararla con un anuncio de pago sin contar esas horas favorece injustamente a la que parece gratuita.

### Aperturas de correo y por qué se volvieron poco fiables

Las herramientas de correo suelen estimar aperturas cargando una imagen invisible. Los clientes de correo pueden bloquear imágenes o cargarlas automáticamente. La guía de Apple sobre Protección de Privacidad de Mail, consultada el 2026-12-26, indica que la función impide que los remitentes vean si se abrió un mensaje y oculta la dirección de red. Por tanto, parte de las aperturas que informa tu herramienta puede no reflejar que alguien leyó, y otra parte puede no registrarse.

La consecuencia práctica es no usar la apertura como métrica principal. El clic sobre un enlace y la acción posterior son señales más sólidas, aunque también imperfectas, porque algunos sistemas de seguridad pueden abrir enlaces de forma automática.

### La prueba A/B

Una **prueba A/B** compara dos versiones de algo entre grupos similares. Para que la diferencia se pueda atribuir a la versión, se necesitan cinco condiciones: grupos formados **al azar**, **un solo cambio**, envío en el **mismo momento**, **misma métrica** y **mismo plazo** de observación, y una regla de decisión escrita **antes** de ver los resultados.

Dividir la lista en orden alfabético o por antigüedad no es azar: puede separar a los suscriptores más fieles de los recientes. Una hoja de cálculo permite asignar un número aleatorio a cada persona y ordenar por él antes de partir la lista.

![Dos versiones de un mismo correo enviadas a mitades aleatorias de la lista, comparadas con la misma métrica y el mismo plazo](../../../assets/diagramas/clases/43-07-2.svg)

La comparación muestra que lo único que debe diferir es la versión. Sostiene la conclusión de que si cambian el asunto y la hora a la vez, no sabrás cuál produjo el efecto. Deja de valer como garantía de causalidad general: la prueba dice algo sobre esa lista, en ese momento, para ese mensaje.

### ¿La diferencia es real?

El ejemplo: se envían 500 correos con asunto A y 500 con asunto B. A obtiene 40 clics, 8 %; B, 55, 11 %. La diferencia es de 3 puntos. Con grupos de ese tamaño, el azar puede producir diferencias parecidas. Un cálculo estadístico habitual para dos proporciones da un valor z cercano a 1,6, que no alcanza el umbral de 1,96 usado con un 95 % de confianza. Traducido: la diferencia es compatible con que no haya diferencia alguna.

Eso no prueba que sean iguales. Prueba que esta prueba no basta para decidir. Lo prudente es repetir en otros envíos, acumular evidencia o quedarse con B como preferencia provisional si no cuesta nada, sin convertirlo en regla. Si las listas fueran de 100 cada una, con 8 y 11 clics, la incertidumbre sería mucho mayor y la conclusión, nula.

![Cuatro cuadrantes que cruzan lista grande o pequeña con diferencia grande o pequeña entre versiones para decidir qué concluir](../../../assets/diagramas/clases/43-07-3.svg)

El cuadro cruza el tamaño de la lista y el de la diferencia. Lo que se ve es que solo una esquina ofrece una señal razonablemente clara. Sostiene la regla de no decidir con poco. Deja de valer como frontera exacta: «grande» y «chico» dependen de la variabilidad de la métrica y del costo de equivocarse.

### No mires todo el rato

Si revisas los resultados cada hora y detienes la prueba cuando B va ganando, aumentas la probabilidad de encontrar una diferencia por casualidad. Define de antemano el plazo y el número de envíos, y decide al final. Lo mismo vale para probar muchas versiones o mirar muchas métricas: cuantas más comparaciones, más fácil hallar una llamativa que no se repetirá.

### Correlación y causa

Si las ventas subieron la semana de la campaña, puede ser por la campaña, por la temporada, por una reseña, por un feriado o por azar. Que dos cosas coincidan no prueba que una cause la otra. Para sospechar causa, pregunta: ¿la supuesta causa ocurrió antes del efecto?, ¿hay un mecanismo creíble?, ¿se descartaron otras variables?, ¿se repite?

Una prueba A/B bien hecha es de las pocas herramientas que permiten sospechar causa con fundamento, porque el azar reparte entre ambos grupos todo lo que no controlas. Fuera de ella, habla de «coincidencia» o «asociación».

### Atribución: a quién se le anota la venta

La **atribución** es la regla que asigna un resultado a una acción. «Último clic» anota la venta a lo último en que la persona hizo clic; otras reglas reparten entre varios pasos. Ninguna es la verdad: son convenciones. Una persona puede ver una publicación, buscar el título días después y comprar en una librería física. Ningún sistema lo sabrá.

Cuando informes, escribe la regla y la ventana de tiempo, y reconoce lo no medible. Un cupón o código propio para ferias o librerías, o preguntar «¿cómo se enteró?», son formas imperfectas y útiles de capturar parte de lo que no se ve.

### Privacidad, consentimiento y minimización

Medir implica recoger datos. Recoge lo mínimo necesario para la decisión. Explica en lenguaje claro qué recoges y para qué. Pide consentimiento donde la ley lo exija y ofrece darse de baja en cada correo con un solo paso. Conserva los datos solo el tiempo necesario. El principio de minimización aparece, por ejemplo, en el Reglamento General de Protección de Datos europeo, que pide que los datos personales sean adecuados y limitados a lo necesario; la ley aplicable depende del país y de dónde estén los lectores, y esto no es asesoría legal.

Evita usar datos de lectura para perfilar de forma que la persona no esperaría. Que sea técnicamente posible saber que alguien abrió tres veces un correo sobre duelo no significa que sea correcto usarlo para insistir.

### Accesibilidad de lo que mides

Un asunto, un correo y una página deben poder leerse con lector de pantalla, con buen contraste y sin depender solo de imágenes. No es solo una obligación ética: si parte de tu público no puede usar la página, tu tasa de conversión mide una barrera, no el interés. Los botones deben tener texto descriptivo, las imágenes texto alternativo y el color no debe ser la única señal.

### La página de destino

La **página de destino** es la que recibe a quien hizo clic. Es parte de la campaña aunque no se cree para ella. Si el correo promete un primer capítulo y la página pide registrarse, llenar cinco campos y buscar un botón, la conversión medirá el obstáculo. Revisa que la página diga lo mismo que el mensaje, que el precio y el plazo estén visibles, que cargue bien en un teléfono y que la acción deseada se encuentre sin desplazarse demasiado.

Antes de lanzar, recórrela tú y pide a otra persona que lo haga sin ayuda. Anota dónde duda. Muchas «bajas conversiones» se deben a un formulario que falla en ciertos navegadores, a un enlace mal escrito o a un botón invisible para un lector de pantalla. Una prueba de cinco minutos las descubre antes de que las lea la estadística.

### Elegir la métrica principal según el momento

La métrica depende de la fase. Antes de que el libro exista, puede ser el número de personas que piden aviso de disponibilidad. En el lanzamiento, reservas o ventas. Meses después, ventas sostenidas o invitaciones de clubes de lectura. Usar la misma métrica para todo lleva a juzgar mal: una campaña de anticipación que no vende nada puede haber cumplido si reunió interesados, y una de lanzamiento que solo reúne «me gusta» no.

Cuidado con las **métricas de vanidad**, las que suben con facilidad y no conectan con ninguna decisión: seguidores, impresiones, reacciones. No son inútiles para todo, pero rara vez deberían ser la principal. Pregunta qué harías si bajaran a la mitad. Si la respuesta es «nada», no las uses como criterio de éxito.

### Alcance, frecuencia y saturación

En las campañas de pago, el **alcance** es cuántas personas distintas reciben un anuncio y la **frecuencia** cuántas veces en promedio. Una frecuencia alta puede mostrar que estás insistiendo al mismo grupo pequeño. El costo por clic puede subir a medida que el anuncio se agota. No son problemas que una tasa única muestre; mira la evolución día a día.

Con el boletín ocurre algo parecido: más envíos producen más clics totales y también más bajas y más correos ignorados. Un plan sensato fija una frecuencia máxima y la respeta, aunque una semana concreta «pida» un envío extra.

### El costo completo de una campaña

Para comparar esfuerzos, reúne todos los gastos: publicidad pagada, diseño, ilustraciones con licencia, herramientas, envíos, ejemplares regalados y horas de trabajo. Si regalas diez ejemplares para reseñas, su costo de impresión y envío es parte de la campaña. Si el diseño sirvió también para el catálogo, reparte el costo con un criterio y escríbelo.

Con el costo completo puedes estimar el **punto de equilibrio** de la acción: cuántas ventas atribuibles harían falta para cubrirlo, dividiendo el gasto por el margen de contribución unitario. Con gasto de 150 y margen de 5, se requieren 30 ventas. Si la campaña espera unas diez, la decisión no puede justificarse por ventas inmediatas, y tendrá que justificarse por otra cosa que también debes nombrar.

### Grupos de control sin anuncio

A veces no hay dos versiones, sino la pregunta de si la acción sirvió para algo. Una forma es reservar al azar una parte de la lista que no recibe el mensaje y comparar lo que hace cada grupo en el mismo plazo. Si quienes recibieron el correo compran un poco más que quienes no, hay una señal del efecto. Si compran lo mismo, quizá habrían comprado igual.

Este método tiene un costo: privas a algunas personas del anuncio. Con listas pequeñas, además, las diferencias casi nunca alcanzan a distinguirse del azar. Úsalo cuando la decisión sea grande y la lista lo permita, y explícalo en el informe como una aproximación.

### Lo que puede salir mal en la recogida

Los datos de analítica fallan de varias maneras. Los bloqueadores de publicidad y las decisiones de no aceptar cookies dejan fuera a parte de la gente. Los programas automáticos visitan páginas y simulan clics. Un fragmento de código instalado dos veces duplica visitas. Una página sin el código deja un hueco que parece una caída. Antes de interpretar un cambio brusco, revisa la instalación y el calendario de cambios técnicos.

Cuando el dato dependa de consentimiento, declara que es parcial. No intentes recuperar lo que la persona rechazó con otros métodos para adivinar quién es: sería contrario a su decisión y, según la ley aplicable, puede ser ilícito.

### Lo cualitativo como complemento

Una pregunta abierta en el formulario de reserva, como «¿qué te animó a reservarlo?», o tres conversaciones con lectores pueden explicar lo que las tasas no. Anota las respuestas con sus palabras. No las conviertas en porcentajes si son pocas. Lo que sí pueden hacer es sugerir la siguiente hipótesis para una prueba.

### Informar resultados sin exagerar

El informe de una campaña debería decir cinco cosas: qué se buscaba, qué se hizo, qué se observó, qué no se sabe y qué se hará. Incluye las cifras absolutas junto a los porcentajes, la regla de atribución y la ventana de tiempo. Evita verbos causales cuando solo hay coincidencia: «coincidió con», «después de», no «generó».

Cuando un resultado sea decepcionante, repórtalo igual. Los equipos que solo publican éxitos repiten errores que ya habían cometido. Una frase como «no detectamos efecto con este tamaño de lista» es un aprendizaje legítimo.

### El calendario de la campaña

Ordena en una línea de tiempo cuándo se envía cada mensaje, cuándo se abre la reserva, cuándo llega el libro y cuándo se mide. El plazo de observación debe ser suficiente para que actúe quien necesita más de un día, pero no tan largo que se mezcle con otras acciones. Si el libro llega a librerías dos semanas después del correo, las ventas en tiendas físicas no estarán en tus enlaces: anótalo como parte que no verás y, si puedes, pide a un par de librerías que anoten menciones del anuncio.

### Registro de cambios y contexto

Anota en un diario cada acción: fecha, mensaje, lista, gasto, enlace y cualquier suceso externo relevante. Dentro de un mes no recordarás que ese pico coincidió con una entrevista. El diario es el mejor antídoto contra atribuciones falsas.

### Cuando no hay suficiente volumen

Muchas editoriales pequeñas tienen listas de cientos de personas y visitas de decenas al día. Con ese volumen, las pruebas rara vez concluyen. No finjas lo contrario. Usa las métricas para detectar problemas evidentes, como un enlace roto o una página que no carga, y para aprender cualitativamente: pide a tres lectores que naveguen mientras comentan. Ese método encuentra barreras que ninguna tasa revela.

### Probar algo más que el asunto

El asunto es fácil de probar, pero no siempre es lo que más importa. Puedes comparar dos descripciones del libro en la página, dos textos del botón, dos precios de reserva cuando la ley y las condiciones lo permiten y se informen con claridad, o dos momentos de envío. Cuanto más cercano esté el cambio a la decisión que te interesa, más útil será el resultado. Si tu problema es que la gente hace clic y no reserva, probar asuntos no lo resolverá.

Antes de elegir qué probar, escribe la hipótesis completa: «Creo que mostrar el índice en la página aumentará las reservas porque quien duda podrá ver el contenido. Si no aumentan, buscaré otra causa». Una hipótesis con mecanismo enseña algo tanto si se cumple como si no. Una prueba sin ella solo entrega un ganador sin explicación.

Evita las pruebas que engañan a las personas, como mostrar un descuento falso o una escasez que no existe. Además de dañar la confianza, puede infringir normas de protección al consumidor según el país.

### Repetibilidad y memoria de las pruebas

Guarda cada prueba en una ficha con fecha, hipótesis, versiones, tamaño, métrica, resultado y conclusión. Antes de diseñar la siguiente, revisa las anteriores. Muchas editoriales repiten la misma comparación cada seis meses porque nadie recuerda qué pasó. Con las fichas puedes ver, además, si una preferencia se sostiene a lo largo de varias tandas o si cambió con el tiempo.

Una ficha también registra los fallos: la prueba que se cortó antes, el enlace mal etiquetado, el grupo que recibió ambos correos. Esos errores enseñan a diseñar mejor la siguiente y conviene tratarlos sin culpas.

### Cuando la venta ocurre fuera de internet

Gran parte de la compra de libros impresos sucede en mostradores y ferias que ninguna herramienta digital observa. Para acercarte a esas ventas puedes usar un código o una señal propia, preguntar en la caja cómo conoció el libro, acordar con una o dos librerías que anoten quién llega mencionando el anuncio y comparar las entregas y liquidaciones de las semanas posteriores con las de semanas sin campaña.

Cada método capta una parte distinta y todos tienen huecos. El código solo registra a quien lo recuerda, la pregunta depende de la atención de quien atiende y la comparación de liquidaciones llega con meses de retraso. Preséntalos como indicios que se refuerzan cuando coinciden, nunca como una medición completa. Y explica al equipo que la ausencia de registro no es ausencia de efecto: es un límite de lo que puedes ver.

Si la campaña va dirigida a instituciones, como bibliotecas o establecimientos, el resultado puede tardar meses en aparecer, atado a sus calendarios de compra. Anota el plazo en el plan para que nadie declare un fracaso en la segunda semana.

### Lo que la medición no dice

Una campaña puede construir confianza sin vender esta semana. Un correo generoso puede fortalecer la relación y no producir conversiones. Las métricas miden acciones, no afecto, ni reputación, ni el valor de una comunidad. Decide qué parte de tu objetivo se mide y cuál se juzga de otro modo.

## Ejemplo guiado

### Caso: los dos asuntos

Todo es ficticio.

**Antes.** «El asunto B funcionó mejor. Usaremos siempre preguntas en el asunto».

**Paso 1: datos.** A: 500 envíos, 40 clics, 5 reservas. B: 500 envíos, 55 clics, 6 reservas. Textos inventados: A, «Ya está aquí Faros del sur»; B, «¿Sabes quién cuida un faro hoy?».

**Paso 2: verificar condiciones.** La lista se dividió al azar y se envió a la misma hora. Cambió solo el asunto. Bien.

**Paso 3: tasas.** Clics: 8 % y 11 %. Reservas sobre envíos: 1 % y 1,2 %.

**Paso 4: incertidumbre.** La diferencia de clics no alcanza el umbral habitual. La de reservas es una sola reserva: no dice nada.

**Paso 5: contrapeso.** Bajas: 3 en A, 7 en B. Con cifras tan pequeñas tampoco concluye, pero merece vigilarse.

**Paso 6: redacción.**

> «B obtuvo más clics (11 % frente a 8 %), pero con 500 envíos por grupo la diferencia puede deberse al azar. Las reservas son prácticamente iguales. No adoptamos regla. Repetiremos la comparación en los dos próximos envíos con la misma estructura y vigilaremos las bajas».

**Después.** La decisión es reversible y honesta. Además, Lucía anota que las preguntas en el asunto no siempre son adecuadas: un libro sobre un tema delicado puede pedir un tono sobrio.

### El plan escrito antes de enviar

Lo que Lucía habría querido tener antes del envío cabe en media página. Texto de muestra, ficticio:

> **Objetivo:** 25 reservas del libro antes del lanzamiento.
> **Métrica principal:** reservas sobre envíos. **De apoyo:** clic sobre envíos. **Contrapeso:** bajas.
> **Fuente:** herramienta de correo y formulario de reservas; enlaces con parámetros de campaña.
> **Prueba:** un solo cambio, el asunto; lista partida al azar; envío el martes a las diez.
> **Plazo:** siete días. **Regla:** no adoptar una fórmula por una sola prueba; repetir si la diferencia no supera la incertidumbre.
> **Privacidad:** solo nombre y correo; baja en un paso.
> **No mediremos:** ventas en librerías físicas, salvo lo que informen dos librerías.

La última línea evita que alguien, después, crea que el plan medía más de lo que medía. Con este texto delante, la discusión del resultado dura cinco minutos.

### Después del resultado

La prueba no acaba con la tabla. Lucía anota lo que observó, repite la comparación en los dos envíos siguientes con el mismo diseño y junta los clics de las tres tandas solo si las condiciones fueron equivalentes. Si B sigue por delante en las tres, la evidencia crece; si se alternan, la diferencia inicial probablemente fue azar. En cualquiera de los dos casos, habrá aprendido algo sobre su lista sin comprometer la relación con sus lectores.

### Caso breve: un anuncio que parecía barato

Tomás Vidal, ficticio, paga 60 por un anuncio y obtiene 3 ventas con 4 de margen cada una. Ingreso de margen: 12. Pérdida: 48. El informe de la red dice «costo por clic bajo», que no responde a lo que Tomás quería saber. La decisión es no repetirlo en esa forma y, antes de probar otra, revisar si la página de destino carga bien en móvil.

## Práctica

### Taller: plan de medición

**Materiales.** Hoja de cálculo, texto de dos versiones de un mensaje, una lista real con consentimiento o una inventada.

**Tiempo.** 100 minutos.

1. **Objetivo (10 min).** Cambio observable, cantidad y plazo.
2. **Métricas (15 min).** Principal, apoyo y contrapeso, con fórmula.
3. **Enlaces (10 min).** Crea los parámetros de campaña y un registro.
4. **Prueba (20 min).** Hipótesis, un solo cambio, asignación al azar, plazo, regla de decisión escrita antes.
5. **Privacidad (15 min).** Qué se recoge, para qué, cuánto tiempo, cómo se da de baja.
6. **Accesibilidad (10 min).** Revisa asunto, texto, contraste y enlaces.
7. **Lectura (20 min).** Con cifras inventadas, escribe la conclusión con su incertidumbre.

**Entregables.** `plan-medicion.md` y la hoja con la asignación aleatoria y el registro de enlaces.

**Revisión antes de enviar.** Recorre tú mismo el camino completo como si fueras destinatario, en un teléfono y en un computador: abre el correo, haz clic, llega a la página, completa la acción y date de baja. Comprueba que cada enlace lleva los parámetros correctos y que la baja funciona. Corrige antes de enviar; los errores en una campaña no se deshacen.

## Ejercicios

### 1. Define el objetivo

Convierte «que la gente conozca el libro» en un objetivo medible.

**Criterio de aceptación:** cambio observable, cantidad y plazo. **Pista:** elige una acción que puedas contar.

### 2. Tres tasas

Con 2.000 envíos, 120 clics y 18 compras, calcula clic sobre envíos, compra sobre clics y compra sobre envíos.

**Criterio:** con fórmulas. **Solución comentada:** 6 %, 15 % y 0,9 %.

### 3. Costo por venta

Gasto 90, 45 clics, 3 ventas, margen 7. ¿Conviene repetir?

**Criterio:** calcula costo por venta y compara con margen. **Solución comentada:** 30 por venta, frente a 7 de margen; pierde 23 por venta atribuida. Solo se justificaría por un valor posterior demostrado.

### 4. Prueba mal hecha

Alguien envía A el lunes a los antiguos y B el jueves a los nuevos. Enumera qué está mal.

**Criterio:** al menos tres defectos. **Pista:** azar, momento y composición de los grupos.

### 5. Plan de privacidad

Para un formulario de reserva, decide qué campos pedir y justifica cada uno.

**Criterio:** cada campo tiene un uso; nada de «por si acaso». **Pista:** pregunta qué harías sin él.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| «Funcionó» sin objetivo previo | La métrica se elige después | Escribe objetivo y regla antes |
| Regla a partir de 100 envíos | Muestra pequeña | Repite y declara incertidumbre |
| Apertura como éxito | Aperturas distorsionadas | Usa clics y acciones posteriores |
| Ventas atribuidas a la campaña por coincidir | Correlación tomada por causa | Busca otras causas, prueba controlada |
| Cambiar asunto, hora y precio a la vez | Sin control de variables | Un cambio por prueba |
| Pedir datos «por si acaso» | Falta de minimización | Cada campo con su uso |

El error más grave es el de privacidad, porque afecta a personas y no solo a la decisión. El más común es concluir con pocos datos y convertirlo en regla. La regla queda en el equipo años después de que se olvidó de dónde salió.

## Autoevaluación

**1. ¿Qué diferencia hay entre clic sobre envíos y conversión sobre clics?**

<details><summary>Respuesta</summary>

La primera mide cuántos de los contactados hicieron clic; la segunda, cuántos de quienes hicieron clic completaron la acción. Sus denominadores son distintos.

</details>

**2. ¿Qué necesita una prueba A/B para sugerir causa?**

<details><summary>Respuesta</summary>

Asignación al azar, un solo cambio, mismo momento, misma métrica y plazo, y regla de decisión previa.

</details>

**3. Con 8 % y 11 % y 500 por grupo, ¿adoptas B?**

<details><summary>Respuesta</summary>

No como regla: la diferencia puede deberse al azar. Se repite o se trata como preferencia provisional si no cuesta.

</details>

**4. ¿Por qué las aperturas pueden engañar?**

<details><summary>Respuesta</summary>

Porque los clientes de correo pueden bloquear o cargar automáticamente las imágenes que las registran y algunas funciones de privacidad ocultan si se abrió.

</details>

**5. ¿Qué no debe ir en un parámetro de enlace?**

<details><summary>Respuesta</summary>

Datos personales como nombre o correo, porque las direcciones quedan registradas en sistemas ajenos.

</details>

**6. ¿Qué es una métrica de contrapeso?**

<details><summary>Respuesta</summary>

Una que vigila el daño posible, como bajas del boletín o quejas, mientras se persigue la principal.

</details>

**7. ¿Qué haces con muy poco volumen?**

<details><summary>Respuesta</summary>

No concluir con tasas; detectar errores evidentes y aprender con observación y conversaciones.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Conversión | conversion | Acción considerada éxito. |
| Evento clave | key event | Acción marcada como importante en una herramienta. |
| Fuente de tráfico | traffic source | Origen de una visita. |
| Parámetro de campaña | UTM parameter | Etiqueta en un enlace para identificar la campaña. |
| Prueba A/B | A/B test | Comparación de dos versiones con grupos al azar. |
| Costo por resultado | cost per result | Gasto dividido por acciones logradas. |
| Atribución | attribution | Regla que asigna un resultado a una acción. |
| Métrica de contrapeso | counter-metric | Medida que vigila efectos no deseados. |
| Minimización de datos | data minimization | Recoger solo lo necesario. |

## Evidencia y criterio de aceptación

**Artefacto:** plan de medición de una campaña con objetivo, métricas, fuente de datos y criterio de éxito.

Lista de verificación:

- Objetivo con cantidad y plazo.
- Métrica principal, de apoyo y de contrapeso.
- Fuente y fórmula de cada una.
- Regla de decisión escrita antes.
- Apartado de privacidad y accesibilidad.
- Lectura de resultados con incertidumbre.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Lista de cifras sin objetivo |
| Suficiente | Objetivo, métricas con fórmula y criterio de éxito |
| Sólido | Además, prueba bien diseñada, límites, privacidad y accesibilidad |

## Límites

La clase no enseña estadística inferencial completa ni configura herramientas concretas; sus nombres, informes y funciones cambian y deben verificarse. El cálculo de la prueba es orientativo. No cubre el detalle legal del envío de correos comerciales ni del uso de cookies, que depende de la ley aplicable; no es asesoría legal.

Las campañas pueden tentar a presionar: asuntos engañosos, urgencias falsas o segmentaciones invasivas dañan la confianza y pueden incumplir normas. Si usas inteligencia artificial para escribir variantes de un asunto, revisa que no prometan lo que el libro no ofrece, decláralo en la plantilla y no introduzcas listas de correos en servicios sin autorización.

### ¿Vale la pena medir con una lista de 200 personas?

Sí, para detectar errores y aprender de las respuestas; no para sacar reglas de diferencias pequeñas.

### ¿Qué hago con quienes no abren nunca?

No los borres por una señal tan débil como la apertura. Puedes enviar un mensaje preguntando si desean seguir recibiendo, con la baja a la vista, y respetar la respuesta o el silencio según lo que tu política declare y la ley permita.

### ¿Puedo comprar una lista de correos para tener más volumen?

No es una buena idea y puede ser ilícito según la ley aplicable. Las personas de una lista comprada no te pidieron nada, las respuestas serán malas, las quejas pueden dañar tus envíos y el resultado no describirá a tus lectores. Crece con consentimiento, aunque sea más lento.

### ¿Necesito una herramienta de analítica en mi web?

Solo si vas a usar sus datos para decidir. Cada herramienta añade recogida de datos y obligaciones.

## Fuentes

- Google Analytics, ayuda sobre parámetros de campaña (UTM) en direcciones de destino (oficial, consultada el 2026-12-26).
- Google Analytics, ayuda sobre eventos y eventos clave (oficial, consultada el 2026-12-26).
- Apple, guía de usuario de iPhone sobre Protección de Privacidad de Mail (oficial, consultada el 2026-12-26).
- W3C, Pautas de Accesibilidad para el Contenido Web (WCAG) 2.2 (oficial, consultada el 2026-12-26).
- Reglamento (UE) 2016/679, artículo 5, principios sobre minimización y finalidad (sugerida, no consultada en esta versión en su texto oficial).
- Manuales introductorios de estadística sobre comparación de proporciones (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Se enlaza con Marketing del libro y comunidad, con Metadatos, identificadores y descubribilidad y con Ética y privacidad de datos. Los cálculos de incertidumbre se profundizan en Estadística básica para decisiones editoriales.

La siguiente clase, Hojas de cálculo para editores, te da la herramienta con que ordenar todo lo que has ido recogiendo: tablas limpias, fórmulas, tablas dinámicas y documentación.

---

<div align="center">

**[← Clase 43.06](../../43/06/README.md) · [📘 Bloque 43](../../../partes/43-datos-analitica-y-economia-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 43.08 →](../../43/08/README.md)**

[⏮ Bloque 42](../../../partes/42-historia-del-libro-y-de-la-edicion.md) · [Bloque 44 ⏭](../../../partes/44-critica-y-teoria-literaria.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
