<div align="center">

# 📗 Clase 43.10 — Estadística básica para decisiones editoriales

**Bloque 43 · Datos, analítica y economía editorial · clase 10 de 18**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 43.09](../../43/09/README.md) · [📘 Bloque 43](../../../partes/43-datos-analitica-y-economia-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 43.11 →](../../43/11/README.md)**

[⏮ Bloque 42](../../../partes/42-historia-del-libro-y-de-la-edicion.md) · [Bloque 44 ⏭](../../../partes/44-critica-y-teoria-literaria.md)

</div>

---

**Roles que más usan esta parte:** [Gerente comercial y de ventas](../../../roles/gerente-comercial-ventas.md) · [Gerente de marketing editorial](../../../roles/gerente-marketing-editorial.md) · [Analista de datos editoriales](../../../roles/analista-datos-editoriales.md)

## Antes de empezar

En las clases anteriores mediste, organizaste y graficaste. Muchas veces aparecieron diferencias: más clics en un correo, más páginas leídas en una semana, un título que vende algo más que otro. Ahora aprendes a preguntar si esas diferencias significan algo. No hace falta ser matemático. Basta con sumar, dividir, ordenar y razonar.

El caso conductor es la editorial inventada **Ediciones Faro de Tinta**. Su editora ficticia, Lucía Paredes, ve que un título vendió este mes un 20 % más que su promedio. La gerencia propone duplicar la promoción. Lucía revisa los últimos seis meses y descubre que el título suele subir y bajar en ese margen sin que nadie haga nada. El dato es cierto; la señal, no está clara.

Vas a producir `cuaderno-estadistica.md`: un **cuaderno de ejercicios con cinco casos resueltos y una explicación de en qué caso no se debe concluir**. Todos los números de los ejemplos son inventados.

## Resultados de aprendizaje

Al terminar la clase podrás:

1. Calcular e interpretar media, mediana, rango, desviación típica y porcentajes con su base.
2. Describir la variabilidad normal de una serie antes de juzgar un cambio.
3. Diferenciar muestra y población y explicar por qué una muestra pequeña es inestable.
4. Separar correlación de causalidad y proponer explicaciones alternativas.
5. Reconocer la regresión a la media y los sesgos de selección en decisiones editoriales.
6. Redactar una conclusión con su grado de incertidumbre, o decidir no concluir.

## Por qué importa

Las cifras de una editorial pequeña son pequeñas. Con veinte, cincuenta o doscientos ejemplares al mes, el azar mueve mucho: un pedido de un colegio, un feriado, un comentario en la radio. Quien trata cada movimiento como señal cambia de estrategia cada semana y no aprende nada. Quien ignora todos los movimientos se entera tarde de los reales.

La estadística básica no elimina la incertidumbre. La hace visible y permite decidir de manera proporcionada.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Media y mediana | Dos formas de centro | Un extremo puede engañar |
| Dispersión | Cuánto se alejan los valores | Define lo que es normal |
| Muestra | Parte que representa | Poca muestra, mucha inestabilidad |
| Correlación | Dos cosas varían juntas | No prueba causa |
| Regresión a la media | Lo extremo suele ser seguido de algo menos extremo | Evita atribuir méritos falsos |
| Incertidumbre | Lo que no sabemos | Orienta decisiones reversibles |

## La idea, paso a paso

### Describir antes de concluir

El primer trabajo es **describir**: cuántos datos hay, de qué periodo, cuál es el centro, cuánto se dispersan y qué valores raros aparecen. Solo después se **infiere**, es decir, se intenta decir algo más allá de los datos observados. Muchos errores vienen de saltarse el primer paso.

Ordena los valores y míralos. Dibuja una serie en el tiempo. A menudo una lista de seis números y una línea muestran lo que un promedio esconde.

### La media

La **media** aritmética es la suma dividida entre el número de casos. Las ventas mensuales inventadas de un título, 80, 110, 95, 130, 90 y 105, suman 610; su media es 610 / 6, unos 101,7.

La media resume bien cuando los valores están repartidos de forma parecida alrededor del centro. Es sensible a los extremos. Tampoco representa un caso real: ningún mes vendió 101,7 ejemplares.

### La mediana

La **mediana** es el valor del centro cuando los datos están ordenados. En la serie anterior, ordenada, 80, 90, 95, 105, 110, 130, hay un número par de datos, así que la mediana es el promedio de los dos centrales, (95 + 105) / 2 = 100.

Su virtud se ve cuando hay un extremo. Supón meses con 20, 22, 23, 25 y 400, porque en el último una institución hizo un pedido grande. La media es 490 / 5 = 98, que no describe ningún mes corriente. La mediana es 23.

![Comparación de cómo un solo mes excepcional arrastra la media mientras la mediana casi no cambia en la misma serie de ventas](../../../assets/diagramas/clases/43-10-1.svg)

La comparación muestra dos centros que responden preguntas distintas. La media sirve para totales: media por meses da el volumen. La mediana describe un mes típico. Sostiene la recomendación de mirar ambas y, si difieren mucho, explicar por qué. Deja de valer con muy pocos datos: con tres valores ni media ni mediana dicen mucho.

### La dispersión: rango y desviación

La **dispersión** dice cuánto se separan los datos entre sí. El **rango** es el máximo menos el mínimo: en la primera serie, 130 − 80 = 50. Es fácil, pero depende solo de dos valores.

La **desviación típica** resume la distancia habitual a la media. Se calcula promediando los cuadrados de las diferencias con la media y tomando la raíz; en una muestra se divide por el número de casos menos uno. Para la serie anterior es de unos 17,5. La hoja de cálculo la obtiene con la función de desviación estándar de muestra. No necesitas calcularla a mano, sí saber leerla: si la media es unos 102 y la desviación unos 18, un mes de 120 está dentro de lo habitual.

Un complemento útil es el **rango intercuartílico**, la amplitud del tramo central donde cae la mitad de los datos. Resiste los extremos mejor que el rango.

### El caso del 20 %

El ejemplo del temario. La media es 101,7. Un mes de 122 ejemplares es un 20 % superior. La desviación típica es 17,5, así que 122 queda a algo más de una desviación por encima. En la propia historia ya hubo 130. No hay señal clara: la subida es compatible con la variación normal.

No significa que no haya pasado nada. Significa que este dato solo no permite saberlo. Para tener una señal harían falta, por ejemplo, varios meses seguidos por encima, o un salto muy superior al rango habitual, o una causa identificada y comprobable.

![Secuencia de preguntas para decidir si un cambio merece atención: tamaño, variación habitual, repetición, causa plausible y costo de equivocarse](../../../assets/diagramas/clases/43-10-2.svg)

La secuencia recorre las preguntas previas. La conclusión que sostiene es que el porcentaje solo no dice nada sin historia. Deja de valer cuando hay un cambio conocido y enorme, como un título adoptado por un programa de lectura: ahí la causa se conoce y la serie anterior deja de ser referencia.

### Variabilidad aleatoria en cuentas pequeñas

Cuando cuentas sucesos, como ventas sueltas, el azar tiene un tamaño aproximado. En muchos fenómenos de conteo independientes, la variación típica es del orden de la raíz cuadrada del número esperado. Si vendes alrededor de 100 ejemplares, fluctuaciones de unos 10 son corrientes; con 16, fluctuaciones de unos 4, que en porcentaje es un 25 %. Por eso los porcentajes de una venta pequeña saltan tanto. Es una aproximación y supone sucesos independientes: un pedido de cuarenta ejemplares de una sola escuela la rompe, porque no son cuarenta decisiones independientes.

Esa es una de las lecciones más importantes: cuenta **decisiones**, no solo unidades. Cien ejemplares de un pedido son un solo acto.

### Muestra y población

La **población** es el conjunto del que quieres hablar y la **muestra** lo observado. Al preguntar a 20 lectores, el resultado cambiaría mucho si preguntaras a otros 20. Con 2.000 elegidos al azar, cambiaría poco. El tamaño reduce el azar, pero no corrige sesgos: 2.000 voluntarios entusiastas siguen siendo voluntarios entusiastas, como viste en los estudios de lectura.

Con muestras pequeñas, informa el número de casos junto al porcentaje: «6 de 10» dice más que «60 %».

### Porcentajes, puntos y tasas

Un porcentaje necesita base. Si las devoluciones suben del 10 % al 15 %, son cinco **puntos** porcentuales y un 50 % más en términos relativos. Los promedios de porcentajes suelen engañar: para la tasa global de dos títulos, suma devoluciones y entregas y divide, no promedies las dos tasas. Con entregas de 1.000 y 100 y devoluciones de 100 y 40, la tasa global es 140 / 1.100, cerca de 12,7 %, no el promedio de 10 % y 40 %, que sería 25 %.

### Correlación

Dos variables están **correlacionadas** cuando tienden a moverse juntas: suben a la vez o una sube cuando la otra baja. El **coeficiente de correlación** resume la fuerza de una relación lineal en una escala de menos uno a uno; la hoja lo calcula. Un valor alto no dice que una cause la otra y uno cercano a cero no dice que no haya relación, porque puede ser curva. Mira siempre la nube de puntos.

### Causa: las explicaciones alternativas

Supón que los libros con más reseñas venden más. Puede que las reseñas causen ventas, que las ventas causen reseñas, que un tercer factor como la fama del autor cause ambas, o que sea casualidad. Cuatro historias, el mismo número.

![Cuatro cuadrantes que separan una relación con causa, con variable oculta, con dirección invertida o fruto de la casualidad](../../../assets/diagramas/clases/43-10-3.svg)

El cuadro obliga a considerar las cuatro antes de elegir. Sostiene la conclusión de que la correlación abre la pregunta y no la responde. Deja de valer en experimentos bien diseñados, donde el azar controla las demás variables, como en la prueba A/B de la clase anterior.

### Regresión a la media

Cuando seleccionas algo porque fue excepcional, lo siguiente tiende a ser menos excepcional, sin que nadie haya hecho nada. El título que más vendió este mes probablemente venderá algo menos el próximo; el que peor vendió, algo más. Si castigas al peor con un cambio de portada y luego mejora, puedes creer que la portada funcionó cuando habría mejorado igual. Para saberlo, necesitas comparar con títulos similares que no cambiaste.

Este efecto aparece en ventas, clics, devoluciones y evaluaciones. Es de los más fáciles de olvidar y de los más caros.

### Sesgo de selección y de supervivencia

Si comparas la venta media de los libros que reimprimiste con la de los que no, ya elegiste por sus ventas: los reimpresos vendieron bien por definición. Si estimas cuánto vende un libro de autor local mirando los que siguen en catálogo, omites los descatalogados. Antes de comparar, pregunta cómo entró cada caso a tu lista.

### Muchas comparaciones

Si miras veinte cruces, alguno parecerá llamativo por azar. Decide antes qué comparación importa. Las que aparecen al explorar son hipótesis para probar, no resultados.

### Intervalos e incertidumbre

En lugar de un solo número, puedes dar un intervalo: «la venta mensual habitual va de unos 85 a 120». Para proporciones en muestras aleatorias, la clase de estudios de lectura mostró el margen de error. No hace falta una fórmula para todo: un rango basado en la historia, con su explicación, comunica incertidumbre.

### Cómo calcular la desviación, paso a paso

Vale la pena hacerlo una vez a mano para saber qué significa. Con la serie 80, 110, 95, 130, 90 y 105, la media es 101,7. Las diferencias con la media son aproximadamente −21,7, 8,3, −6,7, 28,3, −11,7 y 3,3. Las positivas y las negativas se anulan si se suman, por eso se elevan al cuadrado: 469, 69, 44, 803, 136 y 11, que suman cerca de 1.533. Se divide por 5, el número de casos menos uno, y resulta aproximadamente 307. La raíz cuadrada es 17,5. Ese es el tamaño habitual de la distancia a la media.

Fíjate en que un solo mes, el de 130, aporta más de la mitad de la suma de cuadrados. Los extremos pesan mucho en la desviación, igual que en la media. Si la serie tiene un pedido excepcional, conviene calcularla con y sin él y mostrar ambos resultados, explicando cuál se usará para planificar.

### Series en el tiempo: tendencia, temporada y ruido

Una serie mensual mezcla al menos tres cosas: una **tendencia**, si hay un movimiento sostenido; una **temporada**, patrones que se repiten cada año; y el **ruido**, las oscilaciones sin explicación. Seis meses casi nunca permiten separar las dos primeras. Si el título vende más en diciembre, su promedio del segundo semestre no debe usarse para juzgar marzo.

Una herramienta sencilla es la **media móvil**: promediar los últimos tres meses y avanzar de uno en uno. Suaviza el ruido y deja ver el rumbo, a costa de reaccionar con retraso. Con 80, 110 y 95 el primer promedio es 95; con 110, 95 y 130, 111,7; con 95, 130 y 90, 105; con 130, 90 y 105, 108,3. La serie suavizada sube y baja mucho menos que la original, y no muestra una tendencia clara.

### El mismo título contra sí mismo y contra otros

Hay dos comparaciones posibles para saber si algo es raro. La **comparación propia** mira la historia del título: es la mejor cuando ha estado estable. La **comparación con pares** mira libros parecidos en el mismo periodo: sirve cuando todo el mercado se mueve, como en una temporada de regalos, y para una novedad sin historia. Ambas tienen huecos. Los pares deben ser realmente comparables: mismo género, antigüedad, canal y precio aproximado. Si no puedes juntarlos, dilo.

Cuando las dos comparaciones coinciden, tu juicio se sostiene mejor. Cuando discrepan, por ejemplo tu título sube pero todos suben, la subida probablemente no es mérito de tu acción.

### El grupo de comparación

Para saber si una acción tuvo efecto, necesitas saber qué habría pasado sin ella. Como no puedes vivir los dos mundos, buscas un sustituto: un grupo de comparación. En una prueba al azar, el sustituto es bueno. En la vida diaria se usa un conjunto de títulos parecidos sin la acción, o el mismo título en periodos comparables. Cuanto más difiera el sustituto, más débil la conclusión. Escribe siempre contra qué comparaste.

Sin grupo, una frase como «después de la acción subieron las ventas» describe orden temporal y nada más.

### Diferencias prácticas y diferencias estadísticas

Que una diferencia sea detectable no significa que importe. Con una lista enorme, un cambio de medio punto en clics puede no deberse al azar y, aun así, no cambiar ninguna decisión. Al revés, una diferencia grande en una muestra pequeña puede ser práctica y no demostrable. Pregunta dos cosas por separado: ¿creo que la diferencia es real?, y si lo es, ¿cambiaría lo que hago?

### El costo de los dos errores

Puedes equivocarte de dos maneras: actuar creyendo que hay efecto cuando no lo hay, o no actuar cuando sí lo hay. Cuál es más grave depende del caso. Si duplicar una promoción cuesta poco y se puede deshacer, probar con datos débiles es razonable. Si reimprimir diez mil ejemplares compromete la caja, necesitas evidencia más fuerte. Exigir la misma certeza para todo es tan poco práctico como exigir ninguna.

### Cómo decir incertidumbre en palabras

Las palabras importan. «Probablemente», «no descartamos», «los datos son compatibles con», «no tenemos suficiente información» son expresiones precisas cuando se usan con una razón. Evita «casi seguro» sin base. Una buena frase lleva el dato, la referencia y la reserva: «122 ejemplares frente a un promedio de 101,7; dentro de la oscilación de los últimos seis meses». Quien la lea puede formar su propio juicio.

### Lo que una hoja no te dirá

La hoja calcula lo que le pides. No sabe si las filas son decisiones independientes, si cambió la definición, si faltan libros descatalogados ni si la temporada distorsiona. Esas preguntas se contestan con conocimiento del negocio. Por eso la estadística básica es, sobre todo, una forma de interrogar datos con lo que sabes de tu oficio: un pedido escolar, una liquidación tardía o un cambio de distribuidora explican más que cualquier fórmula.

### Gráficos que ayudan a pensar

Antes de calcular, dibuja. Un **diagrama de puntos** de la serie muestra los extremos; una línea con la media marcada muestra cuántos meses quedan por encima o por debajo. Si ves que casi todos los meses altos ocurren en temporada escolar, el promedio anual engaña. Si ves un solo punto disparado, pregunta por él. La mirada detecta patrones que una cifra oculta, y también inventa patrones donde hay ruido, por lo que conviene confirmar con los números y con lo que se conoce del periodo.

### El tiempo que necesitas para aprender algo

Muchas preguntas exigen más meses de los que hay. Si un título vende alrededor de 20 al mes, una diferencia de 3 es indistinguible del azar durante mucho tiempo. No esperes que un mes resuelva lo que requiere un año. Puedes juntar varios títulos parecidos para acumular casos, pero entonces respondes sobre el conjunto, no sobre uno. Decide qué pregunta puedes contestar con tu volumen y cuál dejarás abierta.

### Cómo agrupar sin borrar lo importante

Para tener suficientes casos se agrupa: todos los títulos de divulgación, todo el año, todas las librerías. Agrupar reduce el ruido y puede esconder lo que buscas. Puede ocurrir incluso que una relación que se ve dentro de cada grupo se invierta al juntarlos, porque los grupos tienen tamaños distintos. Imagina que dos canales tienen devoluciones que bajan, cada uno por su lado, pero el canal que más devuelve pasa a pesar más en el total: la tasa global sube aunque ambos mejoraron. Cuando veas un resultado global, mira también las partes, y cuando veas las partes, mira cómo cambió su peso.

El ejemplo con cifras inventadas: en el primer semestre, el canal A entrega 900 y devuelve 90 (10 %) y el canal B entrega 100 y devuelve 30 (30 %), global 12 %. En el segundo, A entrega 200 y devuelve 18 (9 %) y B entrega 800 y devuelve 232 (29 %), global 25 %. Ambos canales mejoraron un punto y el total empeoró trece. El cambio está en la mezcla.

### Registrar lo que esperabas

Antes de mirar el resultado de una acción, escribe qué esperas y en qué rango: «creo que venderemos entre 90 y 120 este mes». Luego compara. Este hábito combate la tentación de reinterpretar cualquier cifra como confirmación de lo que creías. Con el tiempo descubrirás si tiendes a ser optimista o pesimista, y podrás corregirlo. Es una forma barata de calibración que ningún programa hace por ti.

### Lo atípico: borrar, separar o explicar

Un valor muy distinto del resto se llama **atípico**. La tentación es borrarlo para que el promedio «quede bien». No lo hagas sin motivo. Primero averigua si es un error de registro, por ejemplo un cero de más al digitar, o un hecho real, como un pedido institucional. Si es un error, corrígelo y anótalo. Si es real, decide si pertenece a la pregunta: para planificar la venta corriente, el pedido escolar puede tratarse aparte; para saber cuánto ingresó el título en el año, debe contarse.

En ambos casos, escribe qué hiciste con él y muestra el resultado con y sin el valor. Quien lea tu informe podrá ver cuánto depende la conclusión de un solo dato. Si depende mucho, tu conclusión es frágil y hay que decirlo.

### Relaciones que no son líneas

La correlación habitual mide relación en línea recta. Algunas relaciones son curvas: por ejemplo, promocionar poco puede no hacer nada, promocionar algo puede ayudar y promocionar en exceso puede cansar a la lista. Un coeficiente cercano a cero podría esconder esa forma. La nube de puntos la revela. Desconfía de cualquier número que resuma una relación que no hayas visto dibujada.

También hay relaciones que dependen de un grupo: el precio bajo puede acompañar más unidades en digital y no en papel. Si separas por formato, la imagen cambia. Separar es útil siempre que los grupos sigan teniendo casos suficientes.

### Una comprobación barata: mirar el pasado

Antes de dar por nueva una diferencia, busca en tu propio historial si ya ocurrió algo parecido sin ninguna acción. Si el título subió un 20 % en tres ocasiones anteriores sin motivo, una cuarta no tiene por qué significar nada especial. Esta revisión del pasado es la forma más rápida de calibrar tu intuición y no requiere fórmulas.

### La historia detrás de cada número

Cada cifra tiene una historia: quién la registró, con qué regla, en qué circunstancias. Antes de aplicar una fórmula, pregunta por ella. Un mes con pocas ventas puede deberse a que la distribuidora cerró por inventario; un mes alto, a que se reingresaron pedidos atrasados. La estadística trata los números como si fueran comparables; tu conocimiento decide si de verdad lo son. Cuando anotes un caso raro, escribe la causa conocida o «causa desconocida», y no inventes una para que la serie tenga sentido.

También conviene conocer lo que no está en los datos. Si no registras las ventas en mano de una autora durante sus charlas, el patrón de tus cifras omitirá una parte. Un promedio puede ser exacto sobre lo que registras y engañoso sobre lo que ocurre.

### Cuando el resultado te conviene

El sesgo más difícil de ver es el propio. Si la cifra confirma lo que propusiste, la aceptarás con menos preguntas. Invierte el ejercicio: ¿qué dirías si el mismo número favoreciera la propuesta de otra persona? Si las objeciones que le harías valen también aquí, aplícalas. Escribir la decisión y el criterio antes de ver los datos, como hiciste con la prueba de la clase anterior, reduce mucho este problema.

### Simular para entender el azar

Si quieres sentir cuánto varía el azar, haz un experimento barato: lanza una moneda veinte veces, anota las caras y repítelo diez veces. Verás resultados desde pocas hasta muchas caras sin que la moneda haya cambiado. Una hoja puede hacer lo mismo con números aleatorios. Luego mira tu serie de ventas con esa experiencia: cuántas de sus subidas y bajadas podrían aparecer en un juego de azar. No es un modelo de tu negocio, pero enseña a no ver causas en cada oscilación.

### Elegir el periodo de referencia

Un promedio depende de qué meses incluyes. Si tomas los tres mejores, todo parece bajo; si tomas los tres peores, todo parece alto. Define la referencia antes de mirar el mes que quieres juzgar, por ejemplo «los seis meses anteriores sin promoción», y mantén la regla. Si cambias la referencia después de ver el resultado, la comparación deja de ser una prueba y se convierte en una justificación.

### Lo que se aprende de un error propio

Guarda las conclusiones que resultaron equivocadas. Una nota breve con lo que creíste, con qué datos y qué pasó después vale más que muchos ejemplos de manual. Con el tiempo verás tus patrones: si confundes temporada con efecto, si subestimas los pedidos grandes, si confías en muestras de veinte. Conviene revisarlas en equipo sin buscar culpables, porque el objetivo es que el siguiente juicio sea un poco mejor calibrado que el anterior.

### Cuándo no concluir

No concluyas cuando: hay muy pocos casos, los datos cambiaron de definición, el cambio está dentro de la variación habitual, hay varias acciones simultáneas sin forma de separarlas, la selección de casos sesga, o el periodo es demasiado corto para un fenómeno estacional. Decir «no lo sé todavía» es una conclusión legítima si dices qué dato falta.

### Decidir sin certeza

No concluir no es no decidir. Puedes elegir acciones **reversibles** y baratas mientras juntas evidencia: una tirada corta, una promoción de prueba, un plazo de revisión. Escribe qué resultado te haría cambiar. Y compara el costo de los dos errores posibles: actuar sobre ruido frente a no actuar sobre una señal real.

## Ejemplo guiado

### Cinco casos resueltos

Todos ficticios.

**Caso 1: el 20 %.** Serie: 80, 110, 95, 130, 90, 105; este mes, 122. Media 101,7, desviación 17,5, mediana 100. Conclusión: dentro de lo habitual. Acción: ninguna especial; seguir.

**Caso 2: la media engañosa.** Cinco meses: 20, 22, 23, 25, 400. Media 98, mediana 23. Conclusión: un pedido excepcional. Acción: planificar con 23 más pedidos institucionales aparte, estimados por separado.

**Caso 3: el peor título.** De diez títulos, uno vendió 4 este mes contra una media propia de 12. Se le cambia la portada y el mes siguiente vende 11. No se puede concluir que fue la portada: la regresión a la media y el azar en cuentas tan pequeñas pueden explicarlo. Se necesitaría comparar con otros títulos flojos sin cambio y más meses.

**Caso 4: reseñas y ventas.** Ocho títulos: los que tienen más reseñas venden más. Los de autor con más trayectoria tienen ambas cosas. Conclusión: asociación con una posible tercera variable. Acción: no invertir en reseñas compradas; observar el efecto de una acción concreta.

**Caso 5: la tasa global.** Título A: 1.000 entregados, 100 devueltos. Título B: 100 entregados, 40 devueltos. Tasa global 12,7 %, no 25 %. Conclusión: el promedio simple exagera el peso del título pequeño.

**El caso en que no se debe concluir.** El caso 3 es el ejemplo: un solo mes, cifras mínimas, selección por extremo y una acción sin grupo de comparación. La redacción correcta es: «el título pasó de 4 a 11 unidades; no podemos atribuirlo al cambio de portada».

### Qué habría cambiado la conclusión

Para que el juicio sea honrado, conviene escribir qué evidencia lo habría hecho distinto. En el caso 1, dos o tres meses seguidos sobre 120, o un salto claro sobre todo lo anterior, habrían dado motivos para investigar una causa. En el caso 3, comparar el título flojo con cuatro títulos igual de flojos a los que no se les cambió la portada habría permitido ver si mejoraron parecido. En el caso 4, observar el mismo autor antes y después de una acción de reseñas, con un periodo comparable, habría acercado la respuesta. Anotar la evidencia faltante convierte un «no sé» en un plan.

### Cómo presentar los cinco casos en el cuaderno

Cada caso ocupa una página con la misma estructura: pregunta, datos, cálculo, lectura, alternativas, decisión y qué dato faltaría. La estructura repetida no es relleno: obliga a no saltarse las alternativas cuando el resultado te gusta, y permite a otra persona revisar rápido. En el caso 2, por ejemplo, la sección de alternativas pregunta si el pedido de 400 podría repetirse; si la respuesta es sí, porque la institución compra cada año, el mes excepcional pasa a ser parte de la temporada y la planificación cambia.

### Cómo escribe Lucía su conclusión

Antes: «La promoción funciona, las ventas subieron 20 %; dupliquemos el gasto». Después: «Las ventas de este mes (122) superan en un 20 % el promedio de seis meses (101,7), pero caen dentro de la variación habitual (desviación típica cercana a 18; ya hubo un mes de 130). No hay evidencia suficiente de efecto. Propongo mantener el gasto un mes más y comparar con las semanas sin promoción».

## Práctica

### Taller: cuaderno de cinco casos

**Materiales.** Hoja de cálculo y una serie de al menos seis periodos, propia o inventada.

**Tiempo.** 110 minutos.

1. **Describir (20 min).** Media, mediana, rango, desviación y gráfico de la serie.
2. **Juzgar un cambio (15 min).** Compara el último valor con la historia.
3. **Extremo (15 min).** Inserta un valor raro y observa media y mediana.
4. **Correlación (20 min).** Elige dos variables, dibuja la nube y escribe cuatro explicaciones.
5. **Regresión a la media (15 min).** Construye o busca un ejemplo.
6. **Tasa global (10 min).** Calcula bien y mal y compara.
7. **No concluir (15 min).** Explica un caso y qué dato faltaría.

**Entregables.** `cuaderno-estadistica.md` con los cinco casos y la explicación del no concluir; la hoja con los cálculos.

**Si no tienes datos.** Construye una serie de doce meses con una regla que tú decidas, por ejemplo una base de veinte unidades más oscilaciones al azar, y añade un mes con una acción. Entrega la serie a otra persona sin contarle la regla y pídele que diga si la acción tuvo efecto.

**Revisión en pareja.** Intercambia el cuaderno con otra persona y pídele que intente refutar una de tus conclusiones: buscando una tercera variable, señalando una selección o mostrando que la diferencia cabe en la variación. Si lo consigue, reescribe la conclusión con la reserva que faltaba. Si no lo consigue, anota qué intentó; eso también es información sobre la solidez de tu juicio.

## Ejercicios

Resuelve cada ejercicio mostrando el cálculo y una frase de lectura. La cifra sola no cuenta como respuesta.

### 1. Centro

Calcula media y mediana de 12, 15, 14, 13, 60.

**Criterio de aceptación:** ambas y una frase sobre cuál describe mejor. **Solución comentada:** media 22,8, mediana 14; el 60 arrastra la media.

### 2. Base

Las devoluciones pasan de 2 a 6 ejemplares sobre 100 entregas. Redacta en puntos y en porcentaje relativo.

**Criterio:** ambas formas. **Solución comentada:** sube cuatro puntos, del 2 % al 6 %, o el triple, un 200 % más.

### 3. Alternativas

Para «quienes asisten a la feria compran más en la web», escribe tres explicaciones distintas de causa directa.

**Criterio:** cada una verificable. **Pista:** interés previo, cercanía geográfica, fecha.

### 4. Ruido

Un título suele vender alrededor de 9 al mes. Este mes vendió 13. ¿Señal?

**Criterio:** razonas con la variación. **Solución comentada:** la raíz de 9 es 3, así que 13 está a poco más de una variación típica; no hay señal.

### 5. Selección

Explica por qué el promedio de ventas de los libros reimpresos no sirve para pronosticar una novedad.

**Criterio:** identifica la selección. **Pista:** ¿qué les pasó a los que no se reimprimieron?

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Celebrar cada subida | No se conoce la variación | Compara con la historia |
| Promedio que no describe nada | Valores extremos | Añade mediana y explica |
| «A causa B» porque van juntas | Variables ocultas | Lista alternativas |
| Creer que el cambio arregló lo malo | Regresión a la media | Compara con casos sin cambio |
| Promediar tasas | Pesos distintos | Suma numeradores y denominadores |
| Porcentajes de muy pocos casos | Muestra mínima | Muestra el conteo |

El error más costoso es atribuir causa a una coincidencia y repetir la «receta». El más frecuente es reaccionar ante el ruido. Ambos se frenan con la misma pregunta: ¿cuánto se movería esto si no hubiera pasado nada?

## Autoevaluación

**1. ¿Cuándo usar mediana?**

<details><summary>Respuesta</summary>

Cuando hay valores extremos o la distribución es muy asimétrica y quieres describir un caso típico.

</details>

**2. ¿Qué mide la desviación típica?**

<details><summary>Respuesta</summary>

La distancia habitual de los valores respecto de la media; ayuda a saber si un cambio es común.

</details>

**3. ¿Por qué un 20 % más puede no ser señal?**

<details><summary>Respuesta</summary>

Porque si la serie oscila habitualmente en márgenes similares, el dato es compatible con la variación normal.

</details>

**4. ¿Qué es la regresión a la media?**

<details><summary>Respuesta</summary>

La tendencia de un valor extremo a ser seguido por otro más cercano al promedio, sin intervención.

</details>

**5. Da dos razones para que correlación no sea causa.**

<details><summary>Respuesta</summary>

Una tercera variable puede mover ambas y la dirección puede ser la inversa; además existe la coincidencia.

</details>

**6. ¿Cómo calculas la tasa global de devolución?**

<details><summary>Respuesta</summary>

Sumando devoluciones y entregas de todos y dividiendo, no promediando tasas.

</details>

**7. ¿Cuándo no concluirías?**

<details><summary>Respuesta</summary>

Con pocos casos, definiciones cambiadas, varias causas simultáneas, selección sesgada o variación compatible con el azar.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Media | mean | Suma dividida entre el número de casos. |
| Mediana | median | Valor central de los datos ordenados. |
| Desviación típica | standard deviation | Distancia habitual respecto de la media. |
| Rango | range | Máximo menos mínimo. |
| Muestra | sample | Parte observada de una población. |
| Correlación | correlation | Variación conjunta de dos variables. |
| Causalidad | causation | Un hecho produce otro. |
| Regresión a la media | regression to the mean | Vuelta hacia el promedio tras un extremo. |
| Variable de confusión | confounder | Factor que afecta a ambas variables. |

## Evidencia y criterio de aceptación

**Artefacto:** cuaderno de ejercicios con cinco casos resueltos y una explicación de en qué caso no se debe concluir.

Lista de verificación:

- Cinco casos con datos, cálculo y conclusión.
- Media y mediana cuando hay extremos.
- Variación habitual considerada.
- Al menos un caso de correlación con alternativas.
- Explicación clara del caso sin conclusión.
- Datos inventados marcados.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Cálculos sin interpretación |
| Suficiente | Cinco casos correctos con conclusión prudente |
| Sólido | Además, alternativas causales, variación y decisiones reversibles |

## Límites

Es una introducción. No cubre pruebas de hipótesis, intervalos formales, regresión ni análisis de series; para decisiones grandes consulta a quien tenga formación. Las aproximaciones, como la de la raíz cuadrada, suponen condiciones que a menudo no se cumplen. La estadística no resuelve juicios de valor sobre qué publicar.

Ten cuidado con los datos de personas: agrupar no siempre protege, porque los grupos pequeños pueden identificar a alguien. Si usas inteligencia artificial para calcular, comprueba los resultados en la hoja y declara el uso; puede dar números falsos con seguridad. Comunica la incertidumbre con palabras claras para que nadie con poca formación quede fuera de la discusión.

### ¿Debo calcular la desviación siempre?

No. A veces basta mirar la serie y decir su rango habitual. La calculas cuando la decisión sea importante o haya desacuerdo.

### ¿Sirve la estadística si tengo muy pocos libros?

Sirve sobre todo para no engañarte: te recuerda cuánto puede moverse un número por azar y qué preguntas hacer. Con pocos libros, la conversación con libreros y lectores pesa más que cualquier cálculo.

### ¿Qué hago si la gerencia quiere un sí o un no?

Ofrece una respuesta con condiciones: «todavía no sé; si me das tres meses y un título de comparación, podré decir algo; mientras tanto, mantengo el gasto». Una respuesta con plazo y dato suele ser aceptable y es más honrada que un sí inventado.

### ¿Cuántos datos son suficientes?

Depende de la variación y del efecto. Con series muy variables, más. Seis periodos son un mínimo pobre; un año permite ver estacionalidad.

## Fuentes

- Darrell Huff, Cómo mentir con estadísticas: introducción clásica a promedios, muestras y correlaciones engañosas (sugerida, no consultada en esta versión).
- Manuales introductorios de estadística descriptiva: definiciones de media, mediana y dispersión (sugerida, no consultada en esta versión).
- Daniel Kahneman, Pensar rápido, pensar despacio: discusión de la regresión a la media y de los juicios con pocos casos (sugerida, no consultada en esta versión).
- Judea Pearl y Dana Mackenzie, El libro del porqué: discusión sobre causalidad (sugerida, no consultada en esta versión).
- Documentación de las funciones estadísticas de tu hoja de cálculo (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Se une a Estudios de lectura y hábitos, a Analítica web y de campañas y a Visualización de datos editoriales. Da herramientas para las clases siguientes.

La siguiente, Pronóstico de ventas y de tirada, usa todo esto para estimar cuánto se venderá y cuánto imprimir, con escenarios y márgenes de incertidumbre.

---

<div align="center">

**[← Clase 43.09](../../43/09/README.md) · [📘 Bloque 43](../../../partes/43-datos-analitica-y-economia-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 43.11 →](../../43/11/README.md)**

[⏮ Bloque 42](../../../partes/42-historia-del-libro-y-de-la-edicion.md) · [Bloque 44 ⏭](../../../partes/44-critica-y-teoria-literaria.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
