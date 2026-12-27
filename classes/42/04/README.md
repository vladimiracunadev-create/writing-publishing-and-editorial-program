<div align="center">

# 📗 Clase 42.04 — Estudios de lectura y hábitos

**Bloque 42 · Datos, analítica y economía editorial · clase 4 de 18**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 42.03](../../42/03/README.md) · [📘 Bloque 42](../../../partes/42-datos-analitica-y-economia-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 42.05 →](../../42/05/README.md)**

[⏮ Bloque 41](../../../partes/41-historia-del-libro-y-de-la-edicion.md) · [Bloque 43 ⏭](../../../partes/43-critica-y-teoria-literaria.md)

</div>

---

**Roles que más usan esta parte:** [Gerente comercial y de ventas](../../../roles/gerente-comercial-ventas.md) · [Gerente de marketing editorial](../../../roles/gerente-marketing-editorial.md) · [Analista de datos editoriales](../../../roles/analista-datos-editoriales.md)

## Antes de empezar

En la clase anterior miraste el mercado: compradores, canales y competidores. Ahora cambias de protagonista y preguntas por las personas lectoras. No es lo mismo. Hay quien compra libros que no lee, quien lee libros que no compra y quien lee mucho sin que ningún ejemplar pase por una caja. De la psicología del lector traes la idea de que leer tiene motivos diversos; de la clase de fuentes, el hábito de preguntar quién produjo un número y qué cuenta.

El caso conductor es el de la editorial inventada **Ediciones Faro de Tinta**. La editora ficticia Lucía Paredes recibe de su gerencia un titular enviado por chat: «Cada vez se lee más». La gerencia quiere usarlo para justificar una tirada más grande. Lucía busca el estudio detrás del titular, descubre que la encuesta de este año cambió la definición de lector respecto de la anterior y tiene que explicar por qué las dos cifras no se pueden poner en la misma frase.

Vas a producir `ficha-estudio.md`: una **ficha crítica de un estudio de lectura** con metodología, hallazgos, límites y un uso editorial posible. Las cifras de los ejemplos son inventadas. Si eliges un estudio real para el taller, cítalo con su fecha y comprueba tú mismo lo que dice.

## Resultados de aprendizaje

Al terminar la clase podrás:

1. Leer la ficha técnica de una encuesta: población, muestra, método de selección, fecha, preguntas y margen de error.
2. Calcular de forma aproximada el margen de error de una proporción en una muestra aleatoria simple y explicar sus límites.
3. Distinguir lectura por gusto, por estudio y por trabajo, y explicar por qué cambia lo que puedes decidir.
4. Detectar cambios de definición, de pregunta o de método que impiden comparar dos estudios.
5. Evitar generalizaciones desde grupos pequeños o muestras autoseleccionadas.
6. Convertir un hallazgo en una hipótesis editorial comprobable, sin presentarla como hecho.

## Por qué importa

Los estudios de lectura son de las pocas ventanas a quienes no compran en tus canales. Orientan sobre qué edades leen más, qué formatos se usan, qué frena la lectura y por dónde llega un libro a las manos de la gente. Usados con cuidado, evitan decidir solo con los lectores que ya te conocen.

Usados con descuido, producen conclusiones falsas con apariencia científica. Una cifra con un decimal suena a certeza. Un titular que compara dos años parece decir algo sobre el país. Detrás puede haber un cambio de pregunta, una muestra por internet que no representa a nadie en particular o un grupo de treinta personas.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Ficha técnica | Declara a quién, cuándo y cómo se preguntó | Sin ella no sabes qué vale el resultado |
| Muestra | Una parte intenta representar un todo | La forma de elegirla pesa más que su tamaño |
| Margen de error | Mide la variación por azar al muestrear | No cubre preguntas mal hechas ni respuestas falsas |
| Definición de lector | Fija qué cuenta como lectura | Cambiarla cambia el resultado sin que nadie lea más |
| Motivo de lectura | Gusto, estudio o trabajo | Determina quién elige y quién paga |
| Generalización | Extiende un hallazgo a más personas | Tiene límites que conviene escribir |

## La idea, paso a paso

### Qué es un estudio de lectura

Un **estudio de lectura** es una investigación que intenta describir quién lee, cuánto, qué, en qué formato, dónde y por qué, o por qué no. Los hay de muchos tipos: encuestas nacionales a una muestra de la población, encuestas de consumo cultural que incluyen preguntas sobre libros, registros de préstamo de bibliotecas, estudios cualitativos con entrevistas y grupos, y análisis de uso en plataformas digitales.

Cada tipo ve cosas distintas. La encuesta pregunta y depende de lo que la persona recuerde y quiera contar. El registro de préstamos observa una conducta, pero solo de quienes usan la biblioteca. La entrevista explica motivos, sin poder decir cuántas personas los comparten. El uso de una plataforma observa con detalle a quienes ya la usan. Ninguno sustituye a los otros.

### La ficha técnica: tu primera lectura

Antes de mirar un solo resultado, busca la **ficha técnica**. Es el apartado donde el estudio declara cómo se hizo. Debe contestar al menos: qué población quiere describir, cuántas personas respondieron, cómo fueron elegidas, cuándo se recogieron los datos, por qué medio, cuál es el margen de error y si los resultados fueron ponderados.

Si no hay ficha técnica, no tienes un estudio: tienes una afirmación. Puede ser verdadera, pero no puedes evaluarla. Anótalo así en tu ficha crítica.

![Secuencia de seis pasos para leer un estudio de lectura: autor, población, muestra, preguntas, resultados y alcance de la conclusión](../../../assets/diagramas/clases/42-04-1.svg)

La secuencia propone el orden en que conviene leer. Lo que se ve es que los resultados aparecen en quinto lugar: primero hay que saber quién preguntó, a quién y cómo. Sostiene la conclusión de que una cifra sin contexto metodológico no se puede pesar. Deja de valer como garantía: un estudio puede pasar los seis pasos y aun así estar mal hecho en su ejecución, algo que la ficha no siempre revela.

### Población y muestra

La **población** es el conjunto completo del que se quiere hablar, por ejemplo «personas de 15 años o más que viven en el territorio». La **muestra** es la parte efectivamente preguntada. La razón de usar muestra es práctica: preguntar a todos es caro y lento.

Que la muestra represente a la población depende, sobre todo, de **cómo se eligió**. En una muestra **aleatoria**, cada persona de la población tiene una probabilidad conocida de ser elegida; eso permite calcular el error de muestreo. En una muestra **por conveniencia** o **autoseleccionada**, responde quien está a mano o quien quiere: un formulario en redes, un enlace en un boletín, los visitantes de una feria. Puede ser muy grande y no representar a nadie más que a sí misma.

Contraejemplo: Faro de Tinta publica una encuesta en su boletín y contestan 600 personas. El 90 % dice leer más de diez libros al año. Sería un error grave concluir que los lectores del país leen así. Quienes reciben el boletín de una editorial y además contestan son, casi por definición, lectores intensos.

### El margen de error

Cuando una muestra es aleatoria, el azar de la selección hace que el resultado varíe de una muestra a otra. El **margen de error** expresa cuánto. Para una proporción y una confianza del 95 %, una aproximación habitual en muestreo aleatorio simple es 1,96 multiplicado por la raíz cuadrada de p × (1 − p) / n, donde p es la proporción observada y n el tamaño de la muestra. El caso más desfavorable es p = 0,5.

Con n = 1.000, el margen es aproximadamente de 3,1 puntos porcentuales. Con n = 400, de 4,9. Con n = 100, de 9,8. Para un subgrupo de 80 personas, de cerca de 11. Fíjate en que reducir el margen a la mitad exige cuadruplicar la muestra.

El margen se lee así: si un estudio con 1.000 personas informa un 52 %, el valor de la población está, con esa confianza y bajo esos supuestos, razonablemente entre 49 % y 55 %. No significa que haya un 95 % de probabilidad de que «tu» número sea exacto, ni cubre errores de otro tipo.

El margen de error **no** incluye: preguntas mal redactadas, personas que no contestan y que son distintas de las que sí, respuestas exageradas para quedar bien, errores de digitación ni muestras que no son aleatorias. En muestras por conveniencia no tiene sentido publicarlo. Además, las muestras complejas, con estratos y ponderaciones, tienen un margen que la fórmula simple no calcula bien.

### No respuesta y deseabilidad social

Si de cada cien personas contactadas contestan veinte, el resultado describe a las veinte que contestan. Cuando quienes aceptan una encuesta sobre lectura son más lectores que quienes la rechazan, el porcentaje de lectores sube artificialmente. Es el **sesgo de no respuesta**.

La **deseabilidad social** es la tendencia a responder lo que suena bien. Leer se valora positivamente, así que algunas personas declaran leer más de lo que leen. La formulación de la pregunta influye: «¿Cuántos libros leyó en el último año?» puede producir respuestas infladas; «¿Recuerda el último libro que leyó? ¿Cuándo fue?» suele anclar en algo concreto. El **periodo de recuerdo** importa: preguntar por las últimas cuatro semanas es más preciso que por el último año, y da cifras menores, así que no son comparables.

### Definir «lector»

Ningún estudio mide «la lectura» a secas. Mide lo que definió. Algunos llaman lector a quien leyó al menos un libro completo en doce meses; otros a quien leyó cualquier texto, incluidas noticias o mensajes; otros excluyen la lectura obligatoria por estudio o trabajo; otros incluyen audiolibros. Cada decisión cambia el porcentaje.

Supón que una encuesta anterior preguntó «¿leyó algún libro en los últimos doce meses?» y obtuvo 52 %, y la nueva pregunta «¿ha leído o escuchado algún libro, artículo extenso o historia en los últimos doce meses?» y obtuvo 61 %. La diferencia de nueve puntos no puede atribuirse a que la gente lea más. Cambió la regla. Parte de la diferencia, quizá toda, proviene de incluir formas que antes no contaban.

Este es el ejemplo del temario: el porcentaje de lectores «creció», pero la definición cambió. Lo correcto es decir: «no son comparables» y, si el estudio publica una serie calculada con la definición antigua, usar esa.

![Cuatro cuadrantes que cruzan si cambió la definición con si cambió el resultado para interpretar dos encuestas sucesivas](../../../assets/diagramas/clases/42-04-3.svg)

El cuadro cruza si la regla cambió con si la cifra cambió. Lo que muestra es que solo en la mitad de arriba se puede hablar de cambio o estabilidad. Sostiene la conclusión de que antes de comparar hay que comparar definiciones. Deja de valer si se olvida el margen de error: con la misma regla, dos cifras distintas dentro del margen siguen sin demostrar un cambio.

### Lectura por gusto, por estudio y por trabajo

No toda lectura responde al mismo motivo, y el motivo cambia la decisión editorial. La lectura **por gusto** la elige quien lee; compite con series, juegos, redes y descanso. La lectura **por estudio** viene en gran medida definida por docentes, programas e instituciones. La **por trabajo** responde a una tarea y valora la utilidad y la rapidez de consulta.

Un estudio que mezcle las tres puede decir que un grupo «lee mucho» cuando en realidad lee por obligación. Para una editorial de narrativa importa la lectura por gusto; para un sello de textos universitarios, la de estudio. Revisa si el estudio las separa. Si no lo hace, anótalo como límite.

![Tres columnas que comparan la lectura por gusto, por estudio y por trabajo, con sus condiciones propias de elección y compra](../../../assets/diagramas/clases/42-04-2.svg)

La comparación muestra tres motivos con lógicas distintas de elección. La conclusión que sostiene es que un mismo porcentaje de «lectores» puede implicar acciones editoriales diferentes. Deja de valer en los casos mixtos, muy frecuentes: alguien puede leer por trabajo un libro que disfruta, o por gusto algo que empezó como tarea.

### Formatos y dispositivos

Un estudio puede preguntar por papel, pantalla y audio. Las categorías no son excluyentes: la misma persona alterna según el momento. Si las cifras suman más de 100 %, es porque se podía marcar más de una opción. Antes de decir «el 30 % lee en digital», pregunta: ¿digital como formato principal, como uso alguna vez o como compra? Son tres cosas distintas y llevan a decisiones distintas sobre qué formatos producir.

Recuerda además que la accesibilidad forma parte de la elección de formato. Para muchas personas, el audio o un libro digital con texto reflujable no son una preferencia sino la forma posible de leer. Un estudio que no pregunte por necesidades de acceso puede dejar invisible a un grupo importante.

### Subgrupos y la trampa de la tabla cruzada

Las encuestas suelen presentar resultados por edad, sexo, territorio o nivel educativo. Cada casilla tiene su propio tamaño de muestra. Un titular como «los jóvenes de la región norte prefieren la poesía» puede venir de veinte personas. Antes de creerlo, busca el tamaño del subgrupo. Si es pequeño, el margen es enorme.

Además, cuando se examinan muchos cruces, alguno aparecerá llamativo por azar. Si un estudio analiza cincuenta combinaciones y destaca la más sorprendente, desconfía más, no menos. La diferencia interesante merece replicarse antes de sostener una decisión.

### Correlación dentro de una encuesta

Una encuesta puede mostrar que quienes tienen muchos libros en casa leen más. Eso no dice que regalar libros haga leer. Los hogares con muchos libros pueden diferir en ingresos, educación y tiempo disponible, y la relación puede ir en ambos sentidos: leer lleva a acumular libros. La clase de estadística básica profundiza en esta diferencia; por ahora, redacta «se asocia con» y no «provoca».

### Cómo se formula una pregunta y cómo se tuerce

La redacción de una pregunta puede mover la respuesta sin que nadie mienta. Tres problemas son frecuentes. La pregunta **sugerente** insinúa la respuesta deseada: «¿Verdad que disfruta leer en su tiempo libre?». La pregunta **doble** mezcla dos cosas: «¿Le gusta leer y comprar libros?», donde alguien puede querer lo primero y no lo segundo y no sabe qué contestar. La pregunta **vaga** usa términos que cada persona interpreta a su manera: «¿Lee con frecuencia?». «Con frecuencia» significa todos los días para unos y una vez al mes para otros.

También importan las opciones de respuesta. Una escala con cuatro opciones positivas y una negativa empuja hacia el acuerdo. Una lista de géneros en la que el propio de la editorial aparece primero puede recibir más marcas. Y el orden de las preguntas crea contexto: si antes preguntaste si la lectura es buena para la sociedad, es más difícil que alguien admita luego que casi no lee.

Cuando leas un informe, copia en tu ficha la redacción exacta de la pregunta que sostiene cada hallazgo que te interesa. Si no está publicada, pon un signo de duda junto al hallazgo. Si diseñas tu propia encuesta, pruébala primero con cinco personas y pídeles que te digan con sus palabras qué entendieron. Se descubre enseguida dónde se atascan.

### Conductas declaradas y conductas observadas

Una encuesta registra lo que las personas **declaran**. Un registro de préstamos, de compras o de páginas leídas registra lo que **ocurrió** en cierto sistema. Ambas cosas pueden diferir, y ninguna es «la verdad» completa. El préstamo no prueba que el libro se leyera; la compra, tampoco; el archivo abierto en una plataforma, menos aún. La declaración, a su vez, puede recordar mal o embellecer.

Una forma útil de trabajar es preguntarte qué conducta observable se corresponde con la declaración. Si un estudio dice que un grupo lee mucho en audio, ¿tienes algún registro de escuchas de tus propios títulos en ese grupo? Si tu boletín declara querer ensayo, ¿qué abrió y qué compró? Cuando declaración y conducta coinciden, gana confianza el conjunto. Cuando discrepan, tienes una pregunta interesante: quizá quieren leer ese ensayo «algún día», o les interesa el tema pero no el precio.

### Métodos cualitativos: para entender motivos

No todo estudio busca porcentajes. Una serie de entrevistas o un grupo de conversación puede explicar **por qué** alguien abandonó un libro, qué le impide leer o cómo decide qué comprar. El resultado son motivos, patrones y palabras, no proporciones. Cuando una investigación cualitativa dice «varias personas mencionaron el precio», no está diciendo que el precio sea el principal freno de la población: está diciendo que existe como motivo y que merece medirse.

Para una editorial esto es muy valioso en una fase temprana. Las entrevistas sirven para escribir mejores preguntas y descubrir obstáculos que no habías imaginado, como la falta de tiempo en turnos partidos, la letra demasiado pequeña o la vergüenza de pedir consejo en una librería. Luego, una encuesta o una prueba puede medir cuánto pesa cada uno.

### No lectura: la otra mitad de la pregunta

Los informes suelen preguntar a quienes no leen por qué no lo hacen. Las razones declaradas suelen incluir falta de tiempo, preferencia por otras actividades, dificultades para comprender o falta de acceso. Conviene leerlas con prudencia, porque «no tengo tiempo» es una respuesta socialmente cómoda y puede esconder que no se encontró un libro que interese.

Para una editorial, los motivos de no lectura sugieren condiciones que sí puede mejorar, como extensión, formato accesible, precio, puntos de venta o mediación. No permiten prometer que un cambio convertirá a quienes no leen en lectores. Esa sería una afirmación causal que la encuesta no puede sostener.

### El recorrido del libro hasta las manos

Muchos estudios preguntan cómo consiguió la persona su último libro: compra en librería, en línea, préstamo de biblioteca, regalo, préstamo de un conocido, descarga, acceso por suscripción. Esta pregunta es útil porque conecta lectura y mercado. Si una parte importante del acceso ocurre por préstamo y regalo, las ventas subestiman la lectura y el gusto, y los canales que habría que cultivar incluyen bibliotecas y mediadores.

Ten presente que algunas vías, como las descargas no autorizadas, se declaran poco por razones evidentes. No las infieras de la diferencia entre lectores y compradores sin datos; esa resta mezcla préstamos, regalos y libros comprados antes.

### Cuando dos estudios discrepan

Es normal encontrar cifras distintas sobre lo mismo. Antes de elegir, haz una tabla con cinco columnas: población, definición, periodo de recuerdo, método de recogida y fecha. En la mayoría de los casos la discrepancia se explica sola. Si no, publica el rango y di qué columna sospechas. Elegir el número que favorece tu propuesta es el camino más corto hacia una decisión mala, y además es difícil de defender cuando alguien revisa las fuentes.

### Ponderación: una corrección con límites

Muchas encuestas **ponderan**: dan más peso a las respuestas de grupos que quedaron subrepresentados y menos a los que sobraron. Si la población tiene la mitad de personas menores de cierta edad y la muestra solo un 30 %, cada una de esas respuestas pesa más. Esto corrige desequilibrios conocidos, como edad o territorio, pero no desequilibrios que nadie midió. Si quienes contestaron son más lectores que quienes no lo hicieron, ajustar la edad no lo arregla. Además, los grupos con pocas respuestas y mucho peso vuelven inestables los resultados.

### Del hallazgo a la hipótesis editorial

Un hallazgo describe a una población. Una decisión editorial es sobre un libro, unos canales y un momento. Entre ambos hay un salto. La forma sana de darlo es convertir el hallazgo en una **hipótesis comprobable**. Si un estudio informa que un grupo de edad declara leer más en audio que el promedio, la hipótesis puede ser: «un título de narrativa breve en audio tendrá mejor recepción en ese grupo que el mismo en digital». Se comprueba con una prueba pequeña, no con la cita del estudio.

Escribe siempre la cadena: hallazgo, fuente con fecha, hipótesis, prueba, resultado esperado y qué resultado la refutaría. Si no puedes escribir lo último, la hipótesis no dice nada.

### Series largas y rupturas de serie

Cuando un organismo repite su encuesta durante años, la serie permite ver evolución, siempre que mantenga las reglas. Los buenos informes señalan las **rupturas de serie**, es decir, los momentos en que cambió el cuestionario, la población o el método, y a veces ofrecen un cálculo puente que aplica la definición antigua a los datos nuevos. Si existe, úsalo y dilo. Si no existe, traza la línea en dos tramos separados en tu gráfico y no los unas; una línea continua a través de una ruptura invita a leer un cambio que quizá solo sea de medición.

También conviene mirar el contexto de cada toma. Una encuesta realizada durante un periodo de confinamiento, una huelga o una crisis puede reflejar circunstancias excepcionales. No la descartes, pero no la trates como un punto más de la tendencia. Escribe al lado qué estaba ocurriendo.

### Ética de citar estudios en materiales comerciales

Hay una tentación específica en el mundo del libro: usar un estudio para promover. «Según una encuesta, leer en papel mejora la concentración» suena atractivo en una contracubierta, aunque el estudio no lo mostrara o solo lo sugiriera para un grupo. Antes de publicar una frase así, lee el original. Si afirma causalidad, mira el diseño: una encuesta no la demuestra. Si cuenta solo en un grupo, no lo generalices.

Citar mal un estudio daña a la editorial y a la conversación pública sobre la lectura. Una frase prudente, con fuente, fecha y alcance, resiste el escrutinio: «En una encuesta a 1.100 participantes de un panel en línea, el 61 % declaró haber leído o escuchado un libro o un artículo extenso en el último año». No es un eslogan, pero es cierta, y no expone a la editorial a que alguien encuentre la trampa.

### Comparar estudios de países o instituciones distintas

Comparar «cuánto lee» un país con otro requiere que hayan usado definiciones, preguntas, edades y fechas semejantes. Por eso existen propuestas de metodología común, como la que un organismo regional del libro publicó para medir el comportamiento lector en Iberoamérica. Aun con un marco común, cada estudio puede haberlo aplicado de forma distinta. Comprueba las preguntas antes de poner dos porcentajes en la misma tabla.

## Ejemplo guiado

### Caso: el titular «cada vez se lee más»

Todo es ficticio.

**Paso 1: localizar el estudio.** El titular remite a una encuesta de una consultora inventada, «Pulso Cultural». Lucía busca la ficha técnica.

**Paso 2: leer la ficha.** La edición de 2021: 1.200 personas de 18 años o más, muestra aleatoria telefónica, pregunta «¿leyó algún libro completo en los últimos doce meses?», 52 %. La de 2025: 1.100 personas de 15 o más, panel en línea, pregunta que incluye «escuchado» y «artículos extensos», 61 %.

**Paso 3: listar los cambios.** Cambiaron tres cosas a la vez: la edad mínima, el método de recogida y la definición. Cada una podría mover el resultado.

**Paso 4: redactar.** El antes: «La lectura creció nueve puntos en cuatro años». El después:

> «La encuesta de 2025 reporta 61 % de personas lectoras según una definición que incluye audio y artículos extensos, en población de 15 años o más, mediante panel en línea. La cifra de 2021 (52 %) usó otra definición, otra población y otro método. No son comparables. No podemos afirmar que se lea más».

**Paso 5: rescatar lo útil.** Para 2025, Lucía nota que el estudio separa lectura por gusto. Ese dato, con su margen, sí informa sobre el presente del grupo encuestado. Lo convierte en hipótesis: «Las personas que escuchan libros podrían responder a una edición en audio de narrativa breve». La prueba: publicar muestras gratuitas de dos relatos y medir interés durante un mes, sin prometer conclusiones generales.

**Paso 6: límites.** El panel en línea excluye a quienes no usan internet o no se inscriben en paneles. La decisión de tirada no puede descansar en esta encuesta.

### Cómo queda la ficha crítica

Así se ve un extracto de la ficha de Lucía, con texto de muestra inventado:

> **Estudio:** «Hábitos culturales 2025», consultora Pulso Cultural (ficticia).
> **Población:** 15 años o más. **Muestra:** 1.100, panel en línea, ponderada por edad y sexo.
> **Pregunta central:** incluye libro escuchado y artículo extenso. **Periodo:** doce meses.
> **Hallazgo 1:** 61 % declara haber leído o escuchado (base 1.100).
> **Hallazgo 2:** 18 % del grupo de 15 a 24 años escucha audiolibros (base 140; margen orientativo amplio y diseño no aleatorio).
> **Límites:** panel en línea; no comparable con 2021; sin desglose entre libro y artículo.
> **Uso posible:** hipótesis sobre audio; no sirve para fijar tirada.

Cada línea lleva su base o su razón. Quien lea la ficha en seis meses podrá saber qué se afirmó y por qué no se afirmó más.

### Caso breve: una autora y sus seguidores

Camila Rojas, autora ficticia, pregunta en sus redes qué formato prefieren para su próximo libro. Responden 85 personas; el 70 % dice papel. Puede usarlo como orientación de su comunidad activa. No puede decir «la mayoría de los lectores prefiere papel», porque sus seguidores no son una muestra de lectores, ni siquiera de sus compradores. Una comprobación mejor es mirar qué formato compraron quienes ya la leyeron, si tiene ese registro, y comparar con lo declarado.

### Comprobar la prueba de Lucía

La hipótesis sobre el audio merece un plan escrito antes de ejecutarse. Lucía define: se publicarán dos muestras de relatos en audio; se mirará cuántas personas las escuchan hasta el final y cuántas se suscriben a avisos; el resultado esperado es que al menos un número fijado de antemano pida el título completo; si nadie lo hace, la hipótesis queda debilitada, aunque no refutada para toda la población. Con pocas respuestas, la conclusión será «no vimos señales suficientes», no «a nadie le interesa el audio».

Escribir el umbral antes evita reinterpretar el resultado después. Sin umbral, cualquier cifra parece aceptable o decepcionante según el ánimo de quien la lee.

## Práctica

### Taller: ficha crítica de un estudio

**Materiales.** Un estudio de lectura público, con su informe completo o su ficha técnica; si no encuentras uno adecuado, usa el inventado de este capítulo. Hoja de cálculo y editor de texto.

**Tiempo.** 90 minutos.

1. **Identificación (10 min).** Título, autor, organismo, año, enlace o referencia, fecha de consulta.
2. **Ficha técnica (20 min).** Población, muestra, selección, fecha, método, ponderación, margen. Anota lo que falte.
3. **Definiciones (10 min).** Qué es «lector», «libro», «formato», periodo de recuerdo.
4. **Hallazgos (15 min).** Elige cinco y escribe cada uno con su base numérica y tamaño del subgrupo.
5. **Margen (10 min).** Calcula el margen aproximado para una muestra total y un subgrupo, si el diseño es aleatorio; si no, explica por qué no corresponde.
6. **Límites y uso (25 min).** Tres límites y dos hipótesis editoriales comprobables.

**Entregables.** `ficha-estudio.md` con metodología, hallazgos, límites y uso editorial posible; `hipotesis.md` con las pruebas.

**Revisión cruzada.** Si trabajas con otra persona, intercambien las fichas y pídanse mutuamente que encuentren una frase que afirme más de lo que la metodología permite. Corrijan esa frase y anoten qué palabra la hacía excesiva, como «la mayoría», «los lectores» o «provoca». Esa lista de palabras les servirá en los próximos informes.

## Ejercicios

### 1. Calcula el margen

Con una muestra aleatoria de 600 y p = 0,5, calcula el margen aproximado al 95 %.

**Criterio de aceptación:** muestra la fórmula y el resultado en puntos. **Solución comentada:** 1,96 × raíz(0,25 / 600) ≈ 0,040, es decir unos 4 puntos.

### 2. ¿Comparables?

Te dan dos estudios: uno pregunta por libros leídos en el último año a mayores de 18 y otro en las últimas cuatro semanas a mayores de 15. ¿Qué dices?

**Criterio:** identificas al menos dos diferencias y propones qué faltaría para comparar. **Pista:** periodo de recuerdo y población.

### 3. Encuesta de tu web

Explica qué puedes y qué no afirmar con 300 respuestas voluntarias a una encuesta de tu web.

**Criterio:** distingues descubrir de medir. **Solución comentada:** sirve para descubrir motivos y obstáculos entre quienes participan; no permite estimar porcentajes de la población.

### 4. Subgrupo minúsculo

Un informe dice que el 40 % de un grupo de 25 personas prefiere ensayo. Escribe cómo lo redactarías.

**Criterio:** indica el tamaño y evita generalizar. **Pista:** 40 % de 25 son 10 personas.

### 5. Del hallazgo a la prueba

Toma un hallazgo de lectura por formato y diseña una prueba barata que lo pueda refutar.

**Criterio:** define resultado esperado y resultado que refutaría. **Pista:** fija el número antes de mirar.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| «Se lee más» a partir de dos cifras | Definiciones o métodos distintos | Compara fichas antes que porcentajes |
| Un decimal que impresiona | Precisión aparente | Redondea y menciona el margen o su ausencia |
| Margen de error en encuesta voluntaria | Se aplica la fórmula a muestra no aleatoria | No publiques margen; describe la muestra |
| «Los jóvenes prefieren» con veinte casos | No se miró el tamaño del subgrupo | Informa el tamaño o no saques conclusión |
| Lectura de estudio contada como de gusto | No se separan los motivos | Busca la desagregación o declara el límite |
| Decidir tirada con una encuesta general | El hallazgo no describe tus canales | Conviértelo en hipótesis y prueba en pequeño |

El error más dañino es el primero, porque entra en informes, se repite y justifica inversiones. El segundo en importancia es el margen aplicado a muestras autoseleccionadas: viste de rigor un resultado que no lo tiene.

## Autoevaluación

**1. ¿Qué pesa más para que una muestra represente: el tamaño o la forma de elegirla?**

<details><summary>Respuesta</summary>

La forma de elegirla. Una muestra autoseleccionada muy grande puede estar muy sesgada. El tamaño reduce el error aleatorio, no el sistemático.

</details>

**2. Con n = 1.000 y p = 0,5, ¿cuál es el margen aproximado?**

<details><summary>Respuesta</summary>

Cerca de 3,1 puntos porcentuales al 95 %, bajo muestreo aleatorio simple.

</details>

**3. ¿Qué cubre el margen de error?**

<details><summary>Respuesta</summary>

La variación debida al azar de muestrear. No cubre preguntas ambiguas, no respuesta, deseabilidad social ni muestras no aleatorias.

</details>

**4. ¿Por qué una cifra de lectura puede subir sin que nadie lea más?**

<details><summary>Respuesta</summary>

Porque cambió la definición, la población, el periodo de recuerdo o el método de recogida, y eso amplía o reduce quién cuenta como lector.

</details>

**5. ¿Qué diferencia hay entre lectura por gusto y por estudio para una editorial?**

<details><summary>Respuesta</summary>

En el gusto elige quien lee y compite con otro ocio; en el estudio suele elegir una institución o docente. Cambian canales, argumentos y plazos.

</details>

**6. Una tabla cruzada muestra un resultado llamativo entre cincuenta comparaciones. ¿Qué haces?**

<details><summary>Respuesta</summary>

Tratarlo como hipótesis, revisar el tamaño del grupo y buscar su repetición en otro estudio o en una prueba propia.

</details>

**7. ¿Cómo redactarías una asociación entre libros en casa y hábito lector?**

<details><summary>Respuesta</summary>

«En el estudio, tener más libros en casa se asocia con leer más». No «provoca», porque hay otras variables y la dirección puede ser inversa.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Población | target population | Conjunto del que se quiere hablar. |
| Muestra | sample | Parte de la población que se observa. |
| Muestra aleatoria | random sample | Selección con probabilidad conocida para cada persona. |
| Autoselección | self-selection | Participan quienes deciden participar. |
| Margen de error | margin of error | Variación esperable por el azar del muestreo. |
| Ponderación | weighting | Ajuste del peso de cada respuesta para corregir desequilibrios. |
| No respuesta | nonresponse | Personas seleccionadas que no contestan. |
| Deseabilidad social | social desirability | Tendencia a responder lo que se considera bien visto. |
| Periodo de recuerdo | recall period | Plazo sobre el que se pregunta. |
| Ficha técnica | methodology note | Descripción de cómo se hizo el estudio. |

## Evidencia y criterio de aceptación

**Artefacto:** ficha crítica de un estudio de lectura con metodología, hallazgos, límites y uso editorial posible.

Lista de verificación:

- La ficha técnica está transcrita y sus ausencias señaladas.
- La definición de lector está citada o parafraseada con fidelidad.
- Cada hallazgo indica base numérica y tamaño del grupo.
- El margen de error se calcula o se explica por qué no corresponde.
- Hay tres límites concretos.
- Hay dos hipótesis con resultado que las refutaría.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Copia titulares sin metodología |
| Suficiente | Ficha completa, hallazgos con base y límites |
| Sólido | Además, comparabilidad analizada, margen bien usado e hipótesis refutables |

## Límites

Esta clase no enseña a diseñar una encuesta ni el muestreo complejo, que requieren formación estadística. La fórmula del margen de error es una aproximación para muestreo aleatorio simple y no debe aplicarse a cualquier diseño. Los estudios disponibles cambian con el tiempo y entre países; verifica edición y fecha.

Preguntar a lectores implica tratar datos personales cuando permiten identificarlos; recoger solo lo necesario y respetar la ley aplicable es parte del trabajo, y lo verás en la clase de ética y privacidad. Evita redactar hallazgos que estigmaticen a grupos por leer menos: las condiciones de acceso, tiempo e ingresos pesan mucho. Si usas inteligencia artificial para resumir un informe, contrasta cada cifra con el original, porque puede confundir porcentajes o inventar definiciones.

### ¿Sirve un estudio antiguo?

Sirve para entender una evolución si la definición se mantuvo, o como antecedente. Para decidir hoy, indica su fecha y busca señales más recientes.

### ¿Puedo mezclar datos de encuesta con mis ventas?

Puedes ponerlos juntos para pensar, pero no sumarlos. La encuesta habla de personas de una población; tus ventas, de transacciones en tus canales. Si las relacionas, escribe que es una comparación de contexto. Por ejemplo, que un formato se declare poco usado en la población no contradice que venda bien entre tus lectores fieles, que son un grupo particular.

### ¿Qué hago si el informe no publica el cuestionario?

Anótalo como límite importante. Sin la pregunta textual no sabes qué midieron.

## Fuentes

- CERLALC, Metodología común para explorar y medir el comportamiento lector, 2011: propuesta de marco conceptual y metodológico para obtener datos comparables en Iberoamérica (oficial, consultada el 2026-12-26 en la ficha de la publicación).
- Organismos estatales de estadística y de cultura, encuestas de participación o consumo cultural: ejemplo de estudios con ficha técnica; verificar edición (sugerida, no consultada en esta versión).
- Manuales introductorios de muestreo y encuestas: base de la aproximación del margen de error y sus supuestos (sugerida, no consultada en esta versión).
- Darrell Huff, Cómo mentir con estadísticas: advertencias clásicas sobre muestras y promedios (sugerida, no consultada en esta versión).
- Registros de préstamo y memorias de bibliotecas públicas: fuente complementaria sobre conducta observada; consultar vigencia y condiciones (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Conversa con Psicología del lector, con Análisis de mercado del libro y con Estadística básica para decisiones editoriales, que desarrolla la variabilidad y la causalidad. La clase de fuentes te dio las preguntas base.

La siguiente clase, Panel de control editorial, reúne en una sola vista los indicadores que de verdad apoyan decisiones. Verás que un panel no es el lugar para una cifra de encuesta que se actualiza cada varios años, y sí para las ventas, devoluciones y stock que cambian cada semana.

---

<div align="center">

**[← Clase 42.03](../../42/03/README.md) · [📘 Bloque 42](../../../partes/42-datos-analitica-y-economia-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 42.05 →](../../42/05/README.md)**

[⏮ Bloque 41](../../../partes/41-historia-del-libro-y-de-la-edicion.md) · [Bloque 43 ⏭](../../../partes/43-critica-y-teoria-literaria.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
