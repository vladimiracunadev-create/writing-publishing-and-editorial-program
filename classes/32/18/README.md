<div align="center">

# 📗 Clase 32.18 — Humano vs IA vs humano+IA

**Bloque 32 · IA aplicada al ecosistema editorial · clase 18 de 26**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 32.17](../../32/17/README.md) · [📘 Bloque 32](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 32.19 →](../../32/19/README.md)**

[⏮ Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [Bloque 33 ⏭](../../../partes/33-investigacion-y-documentacion.md)

</div>

---

**Roles que más usan esta parte:** [Especialista en IA editorial](../../../roles/especialista-ia-editorial.md)

## Antes de empezar

A lo largo del bloque has visto usos de la inteligencia artificial en ideación, investigación, consistencia, corrección, edición, traducción, imagen, voz y marketing. En cada uno se repetía una advertencia: comprueba. Ahora vas a dar un paso más y preguntar si el uso compensa, comparando. Traes de Corrección asistida el registro de sugerencias aceptadas y rechazadas y de Pipeline multiagente + humano la idea de sembrar errores para probar un flujo.

El caso conductor es inventado. En la editorial de Lucía Ferrer, Mateo sostiene que corrige mejor solo. Valeria asegura que con una herramienta se tarda la mitad. Lucía escucha las dos cosas y nota que ninguno ha medido nada: Mateo recuerda las veces que la herramienta estropeó una frase y Valeria las veces que encontró algo que se le había pasado. Deciden hacer una prueba pequeña con capítulos de unas tres mil palabras.

La prueba no va a decidir quién tiene razón sobre la inteligencia artificial en general. Va a responder a algo mucho más estrecho: para corregir este tipo de texto, con esta herramienta, en estas condiciones, ¿qué forma de trabajo da mejor resultado y a qué coste? Vas a producir un archivo llamado `experimento.md` con tres variantes de una tarea, criterios fijados de antemano, resultados y una conclusión que declare sus límites.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Formular una pregunta de comparación acotada y ligada a una decisión.
2. Definir antes de empezar criterios de calidad, daño, tiempo, coste y riesgo.
3. Preparar material con respuestas conocidas, incluidas trampas.
4. Controlar las ventajas injustas: orden, aprendizaje, conocimiento previo y puntuación interesada.
5. Calcular e interpretar aciertos, omisiones y cambios indebidos.
6. Extraer una conclusión proporcionada a una muestra pequeña y decidir cuándo repetir.

## Por qué importa

Las decisiones sobre herramientas se toman a menudo con la anécdota más vívida. Un acierto sorprendente convence a una persona; un disparate convence a otra. Ambos ocurrieron, y ninguno dice con qué frecuencia. Sin medir, gana quien habla con más seguridad.

Comparar mal es casi peor que no comparar, porque produce cifras que parecen zanjar la cuestión. Si la herramienta recibe un texto fácil y la persona uno difícil, si quien puntúa quiere que gane una opción, si solo se cuenta el tiempo de generar y no el de revisar, el número será preciso y falso.

Además, lo que está en juego no es solo productividad. Se decide qué hace una persona en su trabajo, qué se le paga y qué calidad recibe el lector. Una decisión así merece algo mejor que una impresión y algo más modesto que una proclama.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Pregunta acotada | Fija tarea, material y decisión | Impide conclusiones que la prueba no sostiene |
| Criterios previos | Se escriben antes de ver resultados | Evita elegir la medida que favorece |
| Errores sembrados | Se sabe de antemano qué hay que encontrar | Permite contar omisiones |
| Trampas | Cosas correctas que parecen errores | Permite contar daños |
| Puntuación a ciegas | No se sabe qué variante produjo cada salida | Reduce la preferencia de quien evalúa |
| Coste completo | Incluye preparar, revisar y corregir | La rapidez de generar engaña |

## La idea, paso a paso

### Qué se compara exactamente

«Humano contra IA» no es una comparación: es un eslogan. Lo comparable es una **tarea** concreta, hecha de formas concretas, sobre un material concreto. Corregir erratas y puntuación en un capítulo de divulgación es una tarea. «Editar el libro» son veinte.

Las tres variantes habituales son: una persona sola, una herramienta sola y una persona que trabaja con la herramienta. La tercera no es una sino muchas. La persona puede revisar las propuestas una a una, puede leer primero sin ayuda y consultar después, o puede partir del texto ya cambiado por la herramienta. Cada orden produce resultados distintos, así que escribe cuál pruebas.

![Comparación de tres formas de hacer la misma corrección: solo persona, solo herramienta y persona que revisa las propuestas de la herramienta](../../../assets/diagramas/clases/32-18-1.svg)

La figura recuerda que ninguna variante es pura ventaja. Lo que sostiene es que la combinación no suma automáticamente: una persona puede dejar de buscar donde la herramienta no marcó nada, o aceptar un cambio por inercia. Este efecto se suele llamar **sesgo de automatización**, la tendencia a confiar de más en la propuesta de un sistema. El cuadro no vale si se toman las tres como únicas opciones; a veces la mejor variante es persona más una comprobación mecánica sencilla, sin ningún modelo.

### Cuatro maneras de trabajar juntos

Merece la pena detenerse en la variante combinada, porque bajo ese nombre caben prácticas muy distintas y sus resultados no se trasladan de una a otra.

En la primera, **persona primero**, se corrige sin ayuda y después se consultan las propuestas como segunda mirada. Protege la atención propia y suele costar más tiempo. En la segunda, **herramienta primero con marcas visibles**, la persona revisa cada propuesta y además lee el resto. Es rápida y corre el riesgo de que lo no marcado se lea en diagonal. En la tercera, **herramienta primero con cambios aplicados**, la persona recibe el texto ya modificado. Es la más peligrosa: lo que se borró no está a la vista, y para detectar un cambio de sentido hay que comparar con el original, cosa que la prisa suele omitir. En la cuarta, **reparto por tipo**, cada parte se ocupa de clases de error distintas, por ejemplo una comprobación automática de dobles espacios y nombres inconsistentes, y una persona para el sentido.

La cuarta no siempre requiere un modelo de lenguaje. Buscar un nombre escrito de dos formas puede hacerlo una función del procesador de textos. Antes de comparar herramientas sofisticadas, incluye en la prueba la opción más sencilla que podría resolver la misma parte del problema. Si no está, atribuirás a la inteligencia artificial un beneficio que habrías obtenido con una búsqueda.

En todas ellas, la regla de trabajo importa tanto como la herramienta: cómo se presentan las propuestas, si se aceptan una a una o en bloque, si hay un botón para aceptarlo todo. Prueba la disposición que de verdad usarás.

### La pregunta y la decisión

Antes de diseñar, escribe qué decidirás con el resultado. «Vamos a saber si usamos la herramienta como primera pasada en las guías prácticas durante el próximo semestre.» Esa frase limita el material, el plazo y el tipo de libro, y te dice qué diferencia importaría.

Añade qué resultado te haría cambiar de práctica. Por ejemplo: adoptar la variante combinada solo si detecta al menos tantos errores como la persona sola, no introduce ningún cambio de sentido sin detectar y reduce el tiempo total. Fijar el umbral antes impide moverlo después para que salga lo que ya preferías.

### Criterios: qué es «mejor»

La calidad de una corrección no es un número. Se descompone en criterios que se puedan observar.

**Errores detectados**: cuántos de los que sabías que había fueron corregidos bien. **Errores omitidos**: cuántos quedaron. **Cambios indebidos**: modificaciones de algo que estaba bien. **Cambios de sentido**: el subconjunto grave de los anteriores, que merece cuenta aparte. **Tiempo total** de persona, desde que abre el material hasta que entrega, incluyendo preparar la instrucción y revisar. **Coste** del servicio, si lo hay. **Riesgo**: qué datos salieron de casa y qué pasaría si se filtraran.

Dos medidas resumen lo principal. La **cobertura** es la proporción de errores reales que se detectaron: detectados dividido entre existentes. La **precisión** es la proporción de cambios que eran correctos: cambios acertados dividido entre cambios hechos. Una variante que cambia todo puede tener alta cobertura y pésima precisión. Una que cambia solo lo evidente, al revés. Hacen falta las dos.

No promedies cosas de distinta gravedad sin avisar. Una coma omitida y una negación borrada no valen lo mismo. Puedes dar pesos a cada tipo, siempre que los fijes antes y muestres también las cuentas sin ponderar.

![Cuatro cuadrantes que cruzan errores detectados con cambios indebidos para mostrar que una variante que encuentra mucho puede también estropear mucho](../../../assets/diagramas/clases/32-18-3.svg)

La matriz cruza las dos cuentas y muestra que detectar mucho no basta. Sostiene que la decisión sobre una variante depende de cuánto daño introduce y de si ese daño se ve. Deja de valer cuando los ejes se calculan con muy pocos casos: con cinco errores sembrados, uno de diferencia mueve la variante de cuadrante.

### El material: saber la respuesta

Para contar omisiones necesitas saber qué había que encontrar. La forma práctica es **sembrar errores**: tomar un texto revisado con cuidado e introducir un número conocido de fallos de los tipos que te importan. Erratas, concordancias, puntuación que cambia el sentido, un nombre escrito de dos maneras, una fecha incompatible con otra.

Siembra también **trampas**: cosas correctas que parecen errores. Un regionalismo legítimo, una repetición deliberada, un nombre propio poco común, una fragmentación intencionada en un diálogo. Las trampas miden la tendencia a normalizar.

Ten en cuenta dos límites. Los errores sembrados se parecen a lo que imaginas, no necesariamente a lo que ocurre; conviene inspirarlos en los que has visto en originales reales, sin copiar texto ajeno. Y el texto «revisado» de partida puede tener errores que nadie vio: cuando una variante encuentre algo no previsto, compruébalo y, si es real, añádelo a la lista para todas.

**Ejemplo.** En un capítulo de divulgación inventado, se siembran: diez erratas, cinco fallos de concordancia, cinco comas que alteran el sentido y tres incoherencias de datos. Y cuatro trampas. Son veintitrés errores y cuatro cosas que no deben tocarse.

**Contraejemplo.** Sembrar solo letras cambiadas. Cualquier corrector automático las encuentra y la herramienta parecerá imbatible en una tarea que no es la que te preocupaba.

### Condiciones justas

Una comparación es justa cuando las diferencias en el resultado se pueden atribuir a la forma de trabajo y no a otra cosa. Varias cosas la estropean.

El **orden y el aprendizaje**: si Mateo corrige el capítulo primero solo y luego con la herramienta, la segunda vez ya conoce los errores. Nadie debe ver dos veces el mismo material. Usa textos distintos de dificultad parecida y alterna qué texto va con qué variante. A ese reparto cruzado se le llama a veces **contrabalanceo**.

La **diferencia entre personas**: si Mateo hace una variante y Valeria otra, comparas a Mateo con Valeria. Con dos personas y dos textos, cada una puede probar ambas formas de trabajo en textos distintos. Con una sola persona, dilo: tus resultados son sobre esa persona.

La **pericia con la herramienta**: comparar a alguien con veinte años de oficio contra la primera instrucción improvisada no es justo para la herramienta, ni al contrario. Permite una práctica previa con material que no entra en la prueba y fija la instrucción antes de empezar.

El **tiempo disponible**: si una variante tiene una hora y otra media tarde, la diferencia es del reloj. Fija el mismo límite o deja que cada quien termine y mide cuánto tardó, pero no mezcles.

La **variabilidad de la herramienta**: la misma instrucción puede dar salidas distintas. Ejecuta la variante automática varias veces y anota el rango, no solo la mejor.

### El sesgo de automatización, visto de cerca

Conviene entender por qué revisar propuestas es una tarea distinta de buscar errores. Cuando buscas, recorres el texto preguntando qué puede estar mal. Cuando revisas, vas saltando de marca en marca preguntando si esta propuesta está bien. La segunda pregunta es más estrecha, y la atención tiende a seguir su forma.

Dos fallos nacen de ahí. El de **omisión**: no ves un error porque el sistema no lo señaló. El de **comisión**: aceptas una propuesta equivocada porque venía bien presentada. Tu experimento puede medir los dos por separado. Para el primero, siembra errores que la herramienta probablemente no detecte, como una fecha que contradice otra tres páginas antes, y observa si la persona los encuentra igual que cuando trabaja sola. Para el segundo, mira cuántas de las propuestas malas se aceptaron.

Si aparecen, hay remedios modestos antes que descartar la herramienta: leer una vez sin marcas, aceptar de una en una, ver siempre el texto original al lado, hacer pausas. Y cada remedio es una variante nueva, con su propio tiempo, que merece probarse en lugar de darse por eficaz.

### Puntuar sin saber de quién es

Quien puntúa tiene preferencias, aunque no lo quiera. Si sabe que una salida viene de la herramienta, puede ser más severo o más indulgente. La **puntuación a ciegas** elimina la etiqueta: las salidas se renombran con letras al azar, se les quitan rastros de formato que delaten su origen y otra persona guarda la correspondencia.

Contar errores sembrados es casi mecánico. Juzgar si un cambio empeora una frase no lo es. Para lo segundo, escribe de antemano la regla: se considera indebido todo cambio que no corrija un error identificado según la norma consultada o el libro de estilo, o que altere el sentido o la voz. Si hay dos puntuadores, que puntúen por separado una parte y comparen; las discrepancias muestran dónde la regla es vaga.

### El tiempo que no se ve

La generación dura segundos y por eso domina la impresión. El coste real incluye preparar el archivo, quitar datos sensibles, redactar y ajustar la instrucción, copiar el resultado, revisar cambio por cambio, arreglar formato perdido y registrar. Cronometra todo.

Distingue además el **coste de arranque**, que se paga una vez, como aprender y escribir la instrucción, del **coste por unidad**, que se paga en cada capítulo. En un capítulo piloto el arranque pesa mucho; en un catálogo, poco. Informa de los dos separados.

Incluye el coste de los fallos que escapen. Es difícil de poner en cifras, así que descríbelo: una errata en una guía es molesta; una cantidad equivocada en una receta puede hacer daño.

### Cuándo se paga solo

Con los dos tipos de coste puedes hacer una cuenta sencilla. Supón, con cifras inventadas, que preparar la instrucción, probarla y aprender el manejo lleva seis horas, y que después cada capítulo ahorra veinte minutos. Seis horas son 360 minutos; divididas entre 20, dan 18. A partir del capítulo dieciocho, el tiempo invertido se recupera. En un libro de doce capítulos no se recupera; en una colección de cinco libros parecidos, sí, siempre que la herramienta no cambie por el camino y la instrucción siga sirviendo.

La cuenta tiene tres agujeros que debes nombrar. No incluye el precio del servicio. Supone que el ahorro es constante, cuando los capítulos difíciles pueden no ahorrar nada. Y no incluye el mantenimiento: volver a probar cuando el producto se actualiza. Aun así, es mejor que la intuición, porque obliga a preguntar cuántos capítulos así vas a tener de verdad.

![Secuencia de seis pasos: formular la pregunta, fijar criterios, preparar material con errores conocidos, repartir las variantes, puntuar a ciegas y decidir con límites](../../../assets/diagramas/clases/32-18-2.svg)

El flujo ordena el experimento de la pregunta a la decisión. Sostiene que los criterios y el material se cierran antes de ejecutar y que la puntuación a ciegas va antes de saber quién gana. No pretende ser un protocolo científico completo: con una muestra tan pequeña sirve para decidir en tu casa, no para publicar un hallazgo.

### Leer resultados con pocas cifras

Con veintitrés errores y dos textos, una diferencia de uno o dos aciertos no significa nada: podría cambiar al repetir. Informa de las cuentas tal cual, «detectó 19 de 23», antes que de porcentajes con decimales que sugieren una exactitud inexistente.

Mira los errores uno a uno. A menudo lo más informativo no es cuántos, sino cuáles. Si la herramienta encuentra todas las erratas y ninguna incoherencia de datos, y la persona al contrario en parte, las dos se complementan de una manera que la cifra total no muestra. Ese patrón sugiere un reparto de tareas mejor que un ganador.

Distingue lo observado de lo interpretado. Observado: la variante combinada dejó pasar dos comas que la persona sola corrigió. Interpretación posible: al revisar propuestas se leyó menos entre ellas. La interpretación es una hipótesis que la siguiente prueba puede examinar.

### Desviaciones y resultados que no gustan

Casi ninguna prueba sale como se planeó. Se interrumpe un cronometraje, alguien ve la clave sin querer, la herramienta falla a mitad. Decide cuanto antes qué harás: repetir esa parte con material nuevo, excluirla diciendo por qué o conservarla marcada. Lo que no vale es excluir en silencio justo el dato que estropea la conclusión.

Puede ocurrir también que las variantes queden empatadas. No es un fracaso. Significa que, con este material, no se ve una diferencia que justifique cambiar, o que la prueba era demasiado pequeña para verla. Las dos lecturas llevan a la misma decisión provisional: seguir como estabas, anotar lo aprendido sobre qué errores encuentra cada forma y volver a probar si cambia algo que haga esperar otra cosa.

### Lo que la prueba no puede medir

Hay efectos que no aparecen en un capítulo. Cómo evoluciona el criterio de una correctora que pasa meses aceptando propuestas. Si las voces de distintos autores se van pareciendo. Qué aprende una persona nueva que nunca corrigió sin ayuda. Cuánto confía un autor al saber cómo se corrigió su libro.

No los conviertas en números inventados. Escríbelos como riesgos que se observarán, con una fecha para volver sobre ellos. Y ten presente que la conclusión caduca: cambia la herramienta, cambia el tipo de texto o cambia el equipo, y hay que medir de nuevo.

### Calidad que solo ve el lector

Los criterios de taller miran el texto como lo mira quien lo corrige. A veces la decisión depende de otra cosa: si las instrucciones se entienden, si un capítulo se sigue sin perderse, si una descripción despierta interés sin engañar. Para eso hace falta preguntar a personas parecidas a quienes leerán el libro, con una tarea concreta. En una guía de jardinería, por ejemplo, pedir que alguien diga qué haría primero después de leer el apartado sobre riego. Si la mitad entiende lo contrario, ninguna cuenta de erratas lo habría mostrado.

Es una prueba pequeña y barata, y tiene las mismas reglas que las demás: versiones sin etiqueta, la misma pregunta para todas, anotar lo que la persona hace y no solo lo que opina, y no generalizar a partir de tres lecturas.

Elige a esas personas con criterio. Quien ya conoce el tema entenderá un apartado aunque esté mal explicado, porque completa lo que falta; quien no tiene ningún interés quizá no llegue al final y no te diga nada útil. Busca lectores que se parezcan al público en lo que importa para la tarea, dales el mismo tiempo para cada versión y evita explicarles lo que quisiste decir. Si preguntan, anota la pregunta: señala el lugar donde el texto no se sostiene solo, que es justo lo que querías averiguar.

### Informar sin trampa

El informe debe permitir que otra persona discrepe con fundamento. Incluye la pregunta, los criterios, el material o su descripción, las instrucciones, las condiciones, las cuentas por variante, los casos graves, las desviaciones respecto al plan y la conclusión con su alcance. Si algo salió mal, por ejemplo una interrupción que estropeó un cronometraje, dilo.

Y habla con las personas antes de medir. Mateo debe saber que se evalúa una forma de trabajo y no su valía, y qué se hará con los datos. Una prueba usada para vigilar a alguien produce resistencia y resultados deformados, con razón.

## Ejemplo guiado

Todas las cifras de este ejemplo son inventadas para mostrar el método. No describen el rendimiento de ninguna herramienta ni de ninguna persona.

**Antes.** La prueba que Valeria propuso: «Le paso el capítulo a la herramienta y vemos si queda bien». No hay criterios, ni respuesta conocida, ni comparación, y «queda bien» lo decidirá quien ya tiene opinión.

**Después.** Pregunta: ¿conviene usar la herramienta como apoyo en la corrección de guías prácticas? Material: dos capítulos inventados, A y B, con veintitrés errores sembrados y cuatro trampas cada uno. Variantes: persona sola, herramienta sola y persona que primero lee y marca y después consulta las propuestas. Mateo corrige A solo y B combinado; Valeria, B sola y A combinada, para que nadie vea dos veces el mismo texto. La herramienta procesa ambos tres veces. Puntúa Lucía, con las salidas renombradas.

Regla de decisión escrita antes: adoptar la combinada si en ambos capítulos detecta al menos tanto como la persona sola, ningún cambio de sentido llega al final y el tiempo por capítulo no aumenta.

| Variante (ficticia) | Detectados de 23 | Cambios indebidos | Cambios de sentido | Minutos por capítulo |
| --- | --- | --- | --- | --- |
| Persona, A / B | 18 / 19 | 1 / 0 | 0 / 0 | 95 / 90 |
| Herramienta, A / B (rango) | 14-17 / 15-16 | 6-9 / 5-7 | 1-2 / 0-1 | 6 / 6 |
| Combinada, A / B | 21 / 20 | 2 / 1 | 0 / 0 | 80 / 85 |

Lucía no dice «gana la combinada». Escribe: en los dos capítulos la combinada detectó dos y un error más que la persona sola, con uno o dos cambios indebidos menores y sin cambios de sentido; el tiempo bajó entre cinco y quince minutos. La herramienta sola introdujo cambios de sentido en alguna ejecución y queda descartada como variante única. Al mirar cuáles, las incoherencias de datos solo las detectaron con regularidad las personas.

Decisión: usar la combinada, con lectura propia antes de consultar, en guías prácticas, durante seis meses, registrando los cambios rechazados. Alcance: dos personas, dos capítulos, una herramienta en una fecha. La diferencia en aciertos es pequeña y podría no repetirse. Mateo pide una condición, que se acepta: la herramienta no se usa en los libros de narrativa sin una prueba aparte.

### Segundo caso: cuando no hay respuesta correcta

Valeria quiere repetir la prueba con textos de contracubierta, también en la editorial inventada. Aquí no hay errores sembrados que contar: dos contracubiertas pueden ser correctas y una mejor para este libro.

Cambian los criterios y el método. Fijan antes cuatro preguntas: ¿dice de qué trata el libro sin prometer lo que no cumple?, ¿se entiende a quién va dirigido?, ¿suena a este libro y no a cualquiera?, ¿contiene algún dato que no esté en la ficha? La última se responde con sí o no y es eliminatoria. Las otras tres las valoran dos personas que no escribieron ninguna versión, en una escala de tres grados descrita con palabras, sin saber el origen de cada texto. Además, cada una elige cuál pondría en la cubierta y explica por qué.

Hay tres variantes: escrita por Valeria desde cero, generada a partir de la ficha y elegida entre cinco, y escrita por Valeria después de leer las cinco. Como Valeria no puede olvidar lo que leyó, usan dos libros distintos y alternan.

El resultado, inventado, es incómodo: las dos evaluadoras coinciden en eliminar una generada porque menciona una ciudad que no figura en la ficha, y discrepan sobre las demás. La conclusión honrada no es un ganador. Es que la prueba detectó un riesgo de datos añadidos, que la preferencia de dos lectoras no basta para decidir y que para hacerlo harían falta más libros y lectores del público al que se dirigen. Valeria decide conservar la escritura propia y usar la herramienta solo para buscar verbos cuando se atasca.

El contraste entre los dos casos enseña a elegir el método según la tarea. Donde hay clave, cuentas. Donde hay juicio, recoges valoraciones a ciegas y dices que son valoraciones.

## Práctica

**Materiales.** Una tarea editorial breve, dos textos propios o inventados de extensión parecida, cronómetro, una herramienta aprobada si dispones de ella. Sin herramienta, compara dos formas humanas de trabajo, por ejemplo corregir en pantalla y en papel: el método es el mismo.

**Paso 1 (15 minutos).** Escribe en `pregunta.md` la tarea, la decisión y la regla que la determinará.

**Paso 2 (20 minutos).** Define criterios y cómo se cuentan. Anota pesos si los usas.

**Paso 3 (40 minutos).** Prepara los dos textos con errores sembrados y trampas. Guarda la clave en `clave.md` sin mostrarla a quien corrige.

**Paso 4 (60 minutos).** Ejecuta las variantes. Cronometra todas las fases.

**Paso 5 (30 minutos).** Renombra las salidas y puntúa a ciegas. Si trabajas a solas, deja pasar un día antes de puntuar y reconoce la limitación.

**Paso 6 (25 minutos).** Redacta `experimento.md` con tabla, casos graves, observaciones separadas de interpretaciones, límites y decisión.

**Entregables:** `pregunta.md`, `clave.md` y `experimento.md`.

## Ejercicios

**1. Acota la pregunta.** Reescribe «¿Es mejor la IA para hacer libros?».
*Criterio de aceptación:* nombra tarea, material, variantes y decisión. *Pista:* elige una sola tarea.

**2. Calcula.** En un texto con 20 errores, una variante hizo 25 cambios, de los cuales 16 corregían errores sembrados. Halla cobertura y precisión.
*Criterio de aceptación:* muestra las divisiones. *Solución comentada:* cobertura 16/20, o 80 %; precisión 16/25, o 64 %, suponiendo que ninguno de los otros nueve cambios era una mejora real, lo que hay que revisar uno a uno.

**3. Detecta la ventaja injusta.** «Ana corrigió sola el capítulo 1; después, con la herramienta, el mismo capítulo, y tardó la mitad.»
*Criterio de aceptación:* identifica el aprendizaje del material y propone un reparto cruzado.

**4. Diseña trampas.** Escribe cuatro fragmentos correctos que una corrección apresurada cambiaría.
*Criterio de aceptación:* cada uno explica por qué es correcto y con qué norma o intención se sostiene.

**5. Pondera.** Asigna pesos a errata, concordancia, coma que cambia sentido y dato incoherente.
*Criterio de aceptación:* justifica por consecuencia para el lector y muestra cómo cambia el resultado respecto a la cuenta simple.

**6. Concluye con modestia.** Redacta la conclusión de una prueba de un solo texto.
*Criterio de aceptación:* dice qué se observó, qué no se puede afirmar y qué prueba vendría después.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Gana la opción que ya se prefería | Criterios elegidos después | Escribir criterios y regla antes |
| La herramienta parece perfecta | Errores demasiado fáciles | Sembrar tipos relevantes y trampas |
| La segunda variante siempre mejora | Se reutiliza el texto | Textos distintos y reparto cruzado |
| La rapidez es espectacular | No se cuenta la revisión | Cronometrar todo el ciclo |
| Porcentajes con decimales | Falsa precisión sobre pocos casos | Dar cuentas y declarar la muestra |
| Se extiende a todo el catálogo | Generalización | Alcance explícito y nueva prueba |

El más difícil de ver es el primero, porque nadie siente que esté haciendo trampa. Simplemente, ante los resultados, el criterio que favorece lo propio parece el importante. La única defensa es la fecha de un documento escrito antes.

## Autoevaluación

**1. ¿Por qué «humano contra IA» no es una pregunta útil?**

<details><summary>Respuesta</summary>

No fija tarea, material, forma de trabajo ni decisión. Cualquier resultado podría interpretarse como se quiera.

</details>

**2. ¿Qué miden la cobertura y la precisión?**

<details><summary>Respuesta</summary>

La cobertura, qué parte de los errores existentes se detectó. La precisión, qué parte de los cambios hechos era correcta.

</details>

**3. ¿Para qué sirven las trampas?**

<details><summary>Respuesta</summary>

Para medir los cambios indebidos sobre cosas correctas, como regionalismos o repeticiones intencionadas.

</details>

**4. ¿Qué es puntuar a ciegas?**

<details><summary>Respuesta</summary>

Evaluar sin saber qué variante produjo cada salida, con la correspondencia guardada por otra persona.

</details>

**5. ¿Por qué la variante combinada puede rendir peor que la persona sola?**

<details><summary>Respuesta</summary>

Porque las propuestas pueden orientar la atención: se lee menos donde no hay marcas y se aceptan cambios por inercia.

</details>

**6. ¿Qué incluye el tiempo real?**

<details><summary>Respuesta</summary>

Preparación, instrucción, generación, revisión, arreglos y registro, separando el coste de arranque del de cada unidad.

</details>

**7. ¿Cuándo caduca la conclusión?**

<details><summary>Respuesta</summary>

Cuando cambia la herramienta, el tipo de texto, el equipo o las condiciones, y en la fecha de revisión fijada.

</details>

**8. ¿Qué haces con un efecto que no puedes medir?**

<details><summary>Respuesta</summary>

Describirlo como riesgo a observar, con fecha de revisión, sin inventar un número.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Variante | condition | Cada forma de trabajo que se compara |
| Error sembrado | seeded error | Fallo introducido a propósito y anotado |
| Trampa | decoy | Elemento correcto que puede parecer erróneo |
| Cobertura | recall | Errores detectados entre los existentes |
| Precisión | precision | Cambios correctos entre los hechos |
| Puntuación a ciegas | blind scoring | Evaluación sin conocer el origen de cada salida |
| Contrabalanceo | counterbalancing | Reparto cruzado de textos, personas y variantes |
| Sesgo de automatización | automation bias | Confiar de más en lo que propone un sistema |
| Coste de arranque | setup cost | Esfuerzo que se paga una sola vez |
| Umbral de decisión | decision threshold | Resultado fijado de antemano que cambia la práctica |

## Evidencia y criterio de aceptación

El artefacto es `experimento.md`. Debe cumplir:

- pregunta, variantes y decisión explícitas;
- criterios y regla escritos antes de ejecutar;
- material con clave y trampas;
- ninguna persona repite un texto;
- cuentas por variante, con casos graves descritos;
- tiempo completo;
- conclusión con alcance y fecha de revisión.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Impresiones sobre una sola salida |
| Suficiente | Tres variantes, criterios previos y cuentas comparables |
| Sólido | Además puntuación ciega, reparto cruzado, análisis de cuáles errores y límites honrados |

## Límites

Medir también cambia lo que se mide. Quien sabe que está en una prueba suele leer con más cuidado del que tendrá un viernes por la tarde con tres entregas pendientes, y ese exceso de atención afecta más a unas variantes que a otras. Por eso conviene, después de adoptar una práctica, seguir anotando durante el trabajo normal lo que se escapa y lo que se estropea: las erratas que avisa un lector, los cambios de sentido detectados en pruebas de imprenta, el tiempo real de una temporada. Si esas notas contradicen el experimento, creételas y vuelve a medir.

Tampoco compares una vez y cierres la conversación. Una prueba es un argumento, no una sentencia, y el equipo puede tener razones que no caben en la tabla para preferir otra forma de trabajar.

Una prueba de este tamaño orienta una decisión local. No mide «la capacidad de la IA» ni la de una profesión, y no permite inferencias estadísticas. Para afirmaciones generales harían falta muchas más personas, textos y repeticiones, y alguien con formación en diseño experimental.

Los errores sembrados no reproducen toda la dificultad de un original. En edición de fondo o en literatura, donde no hay una respuesta correcta conocida, el método se debilita mucho: allí puedes comparar valoraciones de lectores a ciegas, sabiendo que miden preferencias.

Si la prueba usa textos ajenos o datos personales, aplica lo visto sobre derechos y privacidad. Medir el trabajo de personas puede estar regulado por la ley laboral o de datos; depende de la ley aplicable y esto no es asesoría legal.

Sobre accesibilidad, comprueba que la forma de trabajo comparada sea utilizable por quien la va a usar. Marcas que solo se distinguen por color, paneles que un lector de pantalla no anuncia o una interfaz que obliga a usar el ratón pueden cambiar por completo el resultado para una persona concreta. Si el equipo es diverso, pruébalo con quienes lo componen y no supongas que la variante más rápida para uno lo es para todos.

Y una cuestión ética: el resultado informa la decisión, no la toma. Que una forma sea más barata no dice si la editorial quiere trabajar así ni cómo repartir lo que se ahorre.

### Preguntas frecuentes

**¿Cuántos errores hay que sembrar?** No hay un número mágico. Más casos dan cuentas menos frágiles, pero un texto lleno de fallos se corrige de otra manera. Procura que la densidad se parezca a la de tus originales y repite con otro texto.

**¿Puedo puntuar con otra IA?** Puede ayudar a comparar contra la clave, pero sus juicios habría que verificarlos. Para contar errores sembrados basta una revisión atenta.

**¿Puedo reutilizar el material sembrado para la siguiente medición?** Solo con personas que no lo hayan visto. Conviene guardar varios juegos y anotar quién conoce cada uno. Con la herramienta puedes repetir el mismo material para comprobar si una versión nueva se comporta de otra manera, recordando que un texto publicado o compartido podría dejar de ser una prueba limpia.

**¿Debo compartir el informe con la autora del libro?** Si la decisión afecta a cómo se trabajará su obra, sí, al menos un resumen claro: qué se probó, qué se decidió y qué revisión humana habrá. Permite que objete antes y no después.

**¿Y si nadie quiere ser cronometrado?** Que cada persona anote sus tiempos y entregue solo el total por variante, sin nombres cuando sea posible.

## Fuentes

- NIST, *Artificial Intelligence Risk Management Framework* (AI RMF 1.0). Qué respalda: medir el desempeño en el contexto de uso antes de decidir (sugerida, no consultada en esta versión).
- NIST, *Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile* (NIST AI 600-1). Qué respalda: la atención a la configuración entre personas y sistemas como fuente de riesgo (sugerida, no consultada en esta versión).
- Raja Parasuraman y Victor Riley, «Humans and Automation: Use, Misuse, Disuse, Abuse», *Human Factors*, 1997. Qué respalda: la confianza excesiva o escasa en sistemas automáticos (sugerida, no consultada en esta versión).
- Donald T. Campbell y Julian C. Stanley, *Experimental and Quasi-Experimental Designs for Research*. Qué respalda: las amenazas a una comparación, como el orden y el aprendizaje, y el contrabalanceo (sugerida, no consultada en esta versión).
- Real Academia Española y Asociación de Academias de la Lengua Española, *Ortografía de la lengua española*. Qué respalda: la norma contra la que se juzga un cambio de puntuación u ortografía (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Esta clase recoge Corrección asistida y Edición asistida y las somete a comparación. Se relaciona con Evaluación y métricas de calidad editorial con IA, que amplía los criterios y la rúbrica, y con Registro de procedencia de intervenciones, que permite reconstruir qué hizo cada variante.

Medir dice qué forma de trabajo conviene. No dice qué ocurrió en una obra concreta ya terminada. Para eso está Auditoría de obra asistida: cómo revisar hacia atrás un libro en cuyo proceso intervino la IA, contrastar lo que se declaró con lo que se hizo y proponer correcciones.

---

<div align="center">

**[← Clase 32.17](../../32/17/README.md) · [📘 Bloque 32](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 32.19 →](../../32/19/README.md)**

[⏮ Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [Bloque 33 ⏭](../../../partes/33-investigacion-y-documentacion.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
