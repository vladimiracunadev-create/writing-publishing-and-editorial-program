<div align="center">

# 📗 Clase 28.16 — Datos abiertos y reproducibilidad

**Bloque 28 · Publicación científica y editorial académica · clase 16 de 30**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 28.15](../../28/15/README.md) · [📘 Bloque 28](../../../partes/28-publicacion-cientifica-y-editorial-academica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 28.17 →](../../28/17/README.md)**

[⏮ Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [Bloque 29 ⏭](../../../partes/29-revistas-y-publicaciones-seriadas.md)

</div>

---

**Roles que más usan esta parte:** [Divulgador/a científico](../../../roles/divulgador-cientifico.md) · [Editor/a académico y científico](../../../roles/editor-academico-cientifico.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md)

## Antes de empezar

En Figuras, tablas y datos suplementarios preparaste las piezas que muestran tus resultados y viste que detrás de cada figura hay un origen que permite rehacerla. Ahora damos el paso completo: que otra persona pueda recorrer ese camino. También apareció una tensión, la de proteger lo que no debe publicarse, y aquí la trataremos de frente.

El caso conductor es ficticio. Tomasa Quilodrán ha medido sedimento en ocho tramos durante tres lluvias. Sus datos están en una hoja de cálculo que ha modificado muchas veces, con colores que significan cosas que solo ella recuerda. Algunas columnas tienen notas sobre el dueño del predio de cada tramo, con nombre y teléfono. La revista *Cuadernos de Cuencas*, inventada, le pide que declare la disponibilidad de los datos. Ximena Antilef, la editora, le pregunta si otra persona podría obtener la figura 1 a partir de lo que entregue. Tomasa duda.

Aprenderás qué son los datos abiertos, qué significan los principios FAIR, en qué se diferencian reproducir y replicar, cómo documentar y proteger datos, cómo elegir un repositorio y una licencia y cómo escribir una declaración de disponibilidad honrada. Producirás un plan de gestión de datos de una página.

No necesitas programar, aunque si sabes hacerlo, mejor. Necesitas paciencia para describir lo obvio, porque lo obvio para ti es opaco para cualquier otra persona.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Distinguir datos crudos, datos procesados, metadatos, código y documentación.
2. Explicar los principios FAIR y por qué no significan que todo sea público.
3. Diferenciar reproducibilidad de replicación y decir qué prueba cada una.
4. Organizar un conjunto de datos con diccionario de variables y nombres comprensibles.
5. Decidir qué se comparte, qué se restringe y qué se protege, con razones.
6. Elegir repositorio, formato y licencia, verificando las condiciones vigentes.
7. Redactar un plan de gestión de datos y una declaración de disponibilidad que digan la verdad.

## Por qué importa

Un artículo afirma cosas basándose en datos que el lector no ve. La confianza en ese gesto descansa, en parte, en que alguien podría comprobarlo. Cuando los datos se pierden, se quedan en una computadora que ya no existe o nadie entiende sus columnas, la afirmación queda sin posibilidad de comprobación, aunque no sea falsa.

Compartir bien también sirve a quien investiga. Otras personas pueden usar tus mediciones para preguntas que no pensaste, citando tu trabajo. Y la persona que más se beneficia de una buena documentación suele ser uno mismo, dos años después, cuando ya no recuerda qué significaba la columna marcada como «ajuste2».

No todo puede abrirse. Los datos sobre personas, comunidades, especies amenazadas o propiedad privada pueden dañar si se publican sin cuidado. La edición académica pide algo más fino que «publica todo»: compartir tanto como sea posible y tan restringido como sea necesario, explicando la razón.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Datos crudos | Se conservan sin modificar | Permiten volver al principio |
| Documentación | Explica variables, método y límites | Sin ella, los datos son números mudos |
| FAIR | Cuatro propiedades comprobables | Orienta sin exigir apertura total |
| Reproducibilidad | Rehacer el análisis desde los datos | Detecta errores de cálculo y de relato |
| Licencia | Condiciones claras de reuso | Sin ella, otros no saben qué pueden hacer |

## La idea, paso a paso

### Qué llamamos datos

**Datos** son los registros sobre los que se apoya una investigación: mediciones, respuestas a encuestas, transcripciones, imágenes, grabaciones, series de textos, anotaciones de archivo. Depende de la disciplina. Para quien estudia historia, los documentos transcritos pueden ser datos; para quien estudia ríos, los pesos del sedimento.

Conviene distinguir capas. Los **datos crudos** son los registros tal como se obtuvieron: la hoja de campo, la salida del instrumento. Los **datos procesados** son el resultado de limpiar, transformar o combinar los crudos. El **código** o el procedimiento describe cómo se pasa de unos a otros. Los **metadatos** describen el conjunto: quién, cuándo, dónde, con qué instrumento, con qué licencia. Y la **documentación** explica cómo leerlo todo.

Si solo se comparte la última tabla, se esconde el camino. Si solo se comparte lo crudo sin explicación, nadie puede usarlo. Lo compartible es el conjunto que permite ir de uno a otro.

### Cómo se ve en distintas disciplinas

La palabra «datos» hace pensar en tablas de números, y eso deja fuera buena parte de la investigación. Vale la pena mirar tres casos inventados para ver cómo cambia la práctica sin cambiar las preguntas.

Una lingüista graba conversaciones para estudiar cómo se piden las cosas. Sus datos crudos son los audios; los procesados, las transcripciones anotadas. Compartir los audios puede identificar a las personas por la voz, así que quizá solo comparta transcripciones con nombres reemplazados, con acceso controlado, y describa con detalle las convenciones de anotación. Un historiador fotografía libros parroquiales en un archivo. Sus fotos pueden estar sujetas a las condiciones del archivo; lo que sí puede depositar es su base de registros, con la signatura de cada documento para que otro pueda volver a la fuente. Una ingeniera ensaya materiales: genera muchas curvas desde un instrumento, en un formato propietario; para que se puedan usar, las convierte a un formato abierto y describe la calibración.

En los tres casos aparecen las mismas preguntas: qué es lo original, cómo se pasa de él a lo analizado, qué puede ver otra persona y con qué condiciones, y qué explicación necesita para entenderlo.

### Datos abiertos

Los **datos abiertos** son los que cualquiera puede usar, modificar y compartir con pocas condiciones, como atribuir. Abierto no es lo mismo que «está en internet»: un archivo colgado sin licencia y en un formato que nadie puede leer no es abierto en ningún sentido útil.

Tampoco significa gratuito en todos los sentidos ni sin responsabilidad. Alguien preparó esos datos y alguien los mantiene. Y la apertura se decide dentro de límites legales y éticos.

### Los principios FAIR

En 2016 un grupo amplio de autores publicó los **principios FAIR** para la gestión de datos científicos. La sigla reúne cuatro propiedades en inglés: *findable*, *accessible*, *interoperable*, *reusable*; en español, localizables, accesibles, interoperables y reutilizables.

![Cuatro cuadrantes con las propiedades de localizable, accesible, interoperable y reutilizable, cada una con una pregunta que la comprueba](../../../assets/diagramas/clases/28-16-1.svg)

La matriz convierte cada letra en una pregunta que puedes contestar con sí o no. Sostiene que FAIR es una evaluación de propiedades concretas y no un sello que se pide. Deja de valer si se toma como lista exhaustiva: cada principio tiene subpuntos más precisos y las comunidades los interpretan para su tipo de datos.

**Localizable** significa que el conjunto tiene un identificador persistente y metadatos ricos que aparecen en un buscador o catálogo. **Accesible** significa que, con ese identificador, se llega al conjunto o a las condiciones para obtenerlo, mediante protocolos comunes; los metadatos deberían seguir disponibles aunque los datos ya no lo estén. **Interoperable** significa que se usan formatos y vocabularios compartidos, de modo que otros programas y personas puedan combinarlos. **Reutilizable** significa que hay licencia clara, procedencia documentada y descripción suficiente.

FAIR no exige que todo sea abierto. Un conjunto con datos de salud puede ser localizable y describirse bien, con acceso controlado mediante un comité, y cumplir los principios. Este matiz es la diferencia entre una política razonable y una exigencia dañina.

### Reproducir, replicar, revisar

Las palabras varían entre disciplinas, así que conviene definirlas en cada contexto. Aquí usamos una convención frecuente.

![Tres columnas que distinguen repetir el análisis con los mismos datos, repetir el estudio con datos nuevos y revisar la lógica sin ejecutar nada](../../../assets/diagramas/clases/28-16-3.svg)

La comparación distingue tres cosas que a menudo se mezclan. Sostiene que reproducir es la prueba más barata y que no dice nada sobre si el fenómeno existe fuera de esos datos. Deja de valer donde no hay código ni datos numéricos, como en muchas investigaciones cualitativas, que ofrecen transparencia de otra manera: explicando las decisiones de codificación e interpretación.

**Reproducir** es tomar los mismos datos y el mismo procedimiento y obtener los mismos resultados. Si no coinciden, hay un error de cálculo, una versión equivocada o un paso no descrito. **Replicar** es hacer un estudio nuevo con la misma pregunta y método y ver si el resultado aparece otra vez. Un estudio puede reproducirse perfectamente y no replicarse: los cálculos estaban bien, pero el hallazgo dependía de las condiciones del primer lugar.

**Contraejemplo.** Alguien publica sus datos y su código, y por eso anuncia que su conclusión está comprobada. Está comprobado el cálculo, no la conclusión. El diseño puede tener un sesgo que ninguna ejecución revela.

### Datos y software como productos que se citan

Cuando depositas un conjunto con identificador, puede citarse como cualquier otra publicación, con responsables, año, título, repositorio, versión e identificador. Citar datos ajenos es parte de la integridad: quien los produjo trabajó, y quien lee necesita saber cuáles se usaron exactamente. Si reutilizas un conjunto, cita su versión, porque una actualización puede alterar los resultados.

Algunas revistas permiten publicar además un **artículo de datos**, cuyo objeto es describir el conjunto, su obtención y sus posibles usos, sin presentar conclusiones. Es una manera de dar crédito a un trabajo que de otro modo quedaría escondido. No todas las disciplinas lo valoran igual; consulta las políticas de la revista.

Y conviene distinguir las versiones: el conjunto publicado con el artículo debe quedar fijo, identificado como la versión en que se basa el texto, aunque después sigas añadiendo mediciones. Un enlace a una carpeta que cambia cada mes hace imposible saber qué datos respaldan qué afirmación.

### Planificar antes de medir

Un **plan de gestión de datos** es un documento breve que responde, antes o al inicio del trabajo, qué datos se producirán, en qué formatos, dónde se guardarán, quién puede acceder, qué riesgos hay, qué se compartirá, con qué licencia y durante cuánto tiempo. Muchos financiadores lo exigen y cada uno tiene su formato; verifica el que corresponda.

![Seis pasos para preparar datos compartibles: planificar, registrar, limpiar sin destruir, documentar, proteger y depositar](../../../assets/diagramas/clases/28-16-2.svg)

El flujo ordena las acciones desde el plan hasta el depósito. Sostiene que la protección y la documentación son pasos del camino, no un trámite final. Deja de ser lineal en la práctica: se vuelve atrás cuando aparece un riesgo que no estaba previsto.

Planificar evita el desastre común de querer anonimizar al final, cuando la información personal se mezcló por todas partes, o de descubrir que el consentimiento obtenido no permitía compartir nada.

### Organizar para que otro entienda

La regla de partida: **los datos crudos no se tocan**. Se copian y se trabaja sobre la copia. Si detectas un error, lo corriges con un paso documentado, no encima.

Una tabla de datos se entiende mejor si tiene una fila por observación y una columna por variable, con un solo tipo de información en cada celda. Los colores no deben significar nada: lo que dice un color debe estar en una columna. Las fechas en un formato inequívoco, como año-mes-día. Los nombres de columna cortos y sin espacios ambiguos, explicados en el diccionario.

El **diccionario de variables** dice, para cada columna, su nombre, qué representa, su unidad, los valores posibles, cómo se codifican los faltantes y con qué instrumento se midió. Es el documento que más falta y el que más se agradece.

Los archivos se guardan preferiblemente en formatos abiertos, como CSV para tablas o texto plano para descripciones, con la codificación declarada. Los nombres de archivo deben ordenar y decir: `sedimento_tramos_crudo_2025.csv` es mejor que «copia de copia». Un archivo de lectura inicial, habitualmente llamado README, explica qué hay, cómo se relaciona y por dónde empezar.

### Controles de calidad antes de compartir

Antes de depositar, los datos merecen una revisión propia, distinta de la corrección del texto. Busca valores imposibles, como un peso negativo o una fecha fuera del periodo del estudio. Comprueba que las unidades sean las mismas en toda la columna: es común que una persona anote gramos y otra kilogramos. Mira los duplicados. Cuenta las filas y compáralas con lo que esperabas: ocho tramos por tres lluvias son veinticuatro filas, y si hay veintitrés alguna debe estar explicada.

No borres valores raros porque estorban. Un dato extremo puede ser un error o puede ser el fenómeno más interesante. La regla es investigar, decidir con una razón escrita y, si lo excluyes del análisis, conservarlo en los datos y declararlo. Borrar para que la figura quede limpia se parece demasiado a la falsificación que verás en la clase de integridad.

Estas revisiones se pueden escribir como comprobaciones automáticas, incluso sencillas, y ejecutarse cada vez que se añaden datos. Lo importante es que alguien lea el resultado y no confíe en que, porque el programa no se quejó, todo está bien.

### Proteger: lo que no debe salir

Datos sobre personas identificables, sean nombres, direcciones, voces, imágenes o combinaciones que permitan reconocerlas, requieren cuidado especial y están sujetos a la ley aplicable; esto no es asesoría legal.

**Seudonimizar** es reemplazar identificadores por códigos, conservando aparte la clave. Los datos siguen siendo personales porque se pueden volver a vincular. **Anonimizar** pretende que no sea posible identificar a nadie, ni siquiera combinando. Es mucho más difícil de lo que parece: la edad, el lugar y el oficio juntos pueden señalar a una sola persona en una comunidad pequeña.

Las técnicas incluyen quitar identificadores, agrupar valores en rangos, reducir la precisión de las coordenadas o eliminar registros raros. Cada una pierde información; anota qué se perdió, porque afecta lo que otros pueden concluir.

Además de las personas, hay otras sensibilidades: la ubicación exacta de una especie amenazada, sitios patrimoniales, conocimientos de comunidades indígenas sobre cuyo uso ellas tienen derecho a decidir. Los principios CARE, propuestos para datos relativos a pueblos indígenas, subrayan precisamente el beneficio colectivo y la autoridad de control. La apertura técnica no sustituye el consentimiento ni la gobernanza.

### Consentimiento: lo que se prometió manda

El consentimiento informado que firmó o aceptó una persona define parte de lo que puedes hacer después. Si se le prometió que sus datos se usarían solo para ese estudio, depositarlos abiertamente rompe la promesa aunque les quites el nombre. Si el formulario no habló de compartir, no lo des por autorizado.

La consecuencia de planificación es clara: el formulario se escribe pensando en el destino de los datos, con lenguaje comprensible, y se prevé cómo retirar un registro si alguien cambia de opinión, hasta donde sea posible. Los comités de ética de cada institución tienen sus reglas, y la ley aplicable también. Lo que no corresponde es que la editora de una revista decida sola que unos datos sensibles pueden abrirse porque mejorarían la transparencia.

### Elegir repositorio y licencia

Un **repositorio de datos** guarda conjuntos con metadatos, asigna normalmente un identificador persistente y se compromete a conservarlos. Puede ser disciplinar, institucional o generalista. Al elegir, pregunta: ¿acepta mi tipo de dato?, ¿asigna identificador?, ¿permite versiones y acceso restringido?, ¿quién lo mantiene y con qué plan de continuidad?, ¿qué cuesta?, ¿qué límites de tamaño tiene? Las condiciones cambian; verifícalas en su documentación.

Una página personal o un enlace a un servicio de almacenamiento común no es un repositorio: no garantiza estabilidad ni identificación.

La **licencia** dice qué pueden hacer otros. Para datos, muchas comunidades prefieren CC0, que renuncia a derechos en la medida permitida, o CC BY, que exige atribución. La elección depende de la procedencia: no puedes licenciar lo que no es tuyo, y si usaste datos de terceros, sus condiciones siguen mandando. Recuerda que muchos hechos aislados no están protegidos por derecho de autor, mientras que bases de datos pueden tener protección en algunas jurisdicciones; depende de la ley aplicable.

### El código y el entorno

Si hiciste el análisis con código, compártelo con los datos. No hace falta que sea elegante; hace falta que funcione y se entienda. Anota la versión de los programas y bibliotecas, porque los cambios de versión alteran resultados. Indica en qué orden se ejecutan los archivos. Ponle una licencia propia para software; las licencias Creative Commons no suelen recomendarse para código.

Si usaste una hoja de cálculo, describe los pasos en texto con suficiente precisión para rehacerlos, o mejor, evita fórmulas que dependan de celdas movidas a mano.

### Conservar y revisar después

Depositar no termina el trabajo. Los repositorios permiten a menudo publicar versiones nuevas: si descubres un error en un dato, no sustituyas en silencio el archivo. Publica una versión, explica qué cambió y, si afecta las conclusiones del artículo, avisa a la revista para que decida si corresponde una corrección. Quien ya usó la versión anterior necesita saberlo.

Piensa también en cuánto tiempo conservar. Algunas instituciones y financiadores fijan plazos; verifica los tuyos. Y piensa en quién responderá cuando no estés: un contacto institucional, una coautora o el propio repositorio. Un conjunto sin un responsable claro envejece mal, porque las preguntas quedan sin respuesta y los errores sin corregir.

### La declaración de disponibilidad

Muchas revistas piden una **declaración de disponibilidad de datos**: dónde están, cómo se accede y, si no se comparten, por qué. Escríbela con precisión. «Los datos están disponibles previa solicitud razonable» es frecuente y, en la práctica, a veces no se cumple; si la usas, di quién responde, bajo qué condiciones y por qué no hay depósito. Mejor: «Los datos de sedimento y el diccionario están en el repositorio X con identificador Y; las coordenadas exactas se reservan para proteger a los propietarios».

### El papel de quien edita

Una editora no puede rehacer todos los análisis que publica, y tampoco debe fingir que lo hace. Su aporte es crear condiciones para que la comprobación sea posible y para que las promesas se cumplan. Eso incluye pedir la declaración de disponibilidad desde el envío y no en el último momento, comprobar con calma que los enlaces e identificadores funcionan y conducen a lo que dicen, verificar que el archivo depositado se abre, mirar si el nombre de las variables coincide con lo descrito en el artículo y preguntar cuando una restricción no viene justificada.

También le corresponde una política clara. La revista debe decir qué espera compartir, qué excepciones acepta y quién decide sobre ellas. Exigir lo mismo a un estudio con datos de laboratorio y a una investigación con testimonios sería injusto. Y debe contemplar el tiempo: un enlace que funcionaba al publicar puede dejar de hacerlo, así que conviene preferir identificadores persistentes y revisar de vez en cuando los artículos antiguos.

La revisión por pares puede incluir los datos si los revisores aceptan la tarea y tienen las competencias. No conviene dar a entender que los datos fueron revisados cuando solo se comprobó que existían; la diferencia debe quedar escrita en la política editorial.

### Lo que un tercero puede y no puede comprobar

Tener datos y código abiertos no convierte al lector en juez omnisciente. Puede comprobar que los números del artículo salen de los archivos, probar otra forma razonable de analizarlos y ver si la conclusión resiste, detectar valores imposibles o duplicados. No puede comprobar que el instrumento estuviera bien calibrado el día de la medición ni que no hubiera un derrumbe que nadie anotó. Por eso la documentación debe incluir incidencias y límites: lo que el archivo no puede mostrar, alguien tiene que contarlo.

Por último, una comprobación modesta evita muchos disgustos: abre tú mismo, desde otra computadora si puedes, el archivo depositado, descargándolo como lo haría un desconocido. A veces se subió la versión equivocada, el archivo está vacío o las tildes aparecen rotas, y solo se descubre mirando lo que de verdad quedó publicado y accesible, no lo que creíste haber enviado.

## Ejemplo guiado

Todo es ficticio. La hoja de Tomasa tiene estas columnas: «tramo», «dueño», «fono», «L1», «L2», «L3», «obs», y celdas en verde que indican vegetación.

**Paso 1: separar.** Guarda el archivo original sin tocar como crudo. En una copia retira «dueño» y «fono», que no son variables del estudio. Los conserva aparte, protegidos, porque necesita volver a pedir acceso a los predios. No se depositan.

**Paso 2: sacar el significado de los colores.** Crea la columna «vegetada» con valores sí y no. El color deja de importar.

**Paso 3: reorganizar.** Cambia las tres columnas de lluvias por una fila por tramo y lluvia: tramo, lluvia, fecha, intensidad, sedimento_kg_m, vegetada, observación.

**Paso 4: diccionario.** Para sedimento: «masa de sedimento seco recogido en la trampa por metro lineal de orilla, en kilogramos; faltante codificado como celda vacía con razón en observación».

**Paso 5: el faltante.** La tercera lluvia del tramo cinco no tiene dato porque la trampa se volcó. No escribe cero. Cero significaría que no llegó sedimento, lo contrario de lo ocurrido.

**Paso 6: el camino.** Escribe un guion corto que lee la tabla limpia y dibuja la figura 1. Al ejecutarlo en otra computadora, falla porque usaba una ruta propia. Lo corrige con rutas relativas y anota la versión del programa.

**Paso 7: coordenadas.** Los tramos están en propiedades privadas. Publica la ubicación aproximada a nivel de cuenca y reserva las coordenadas exactas, con la explicación en la declaración.

**Antes y después.** Antes, solo Tomasa podía rehacer la figura, y no siempre. Después, Ximena sigue el README, ejecuta el guion y obtiene la figura. Aparece una discrepancia en el promedio del tramo tres respecto del texto del artículo. El promedio del texto se había calculado con una versión anterior de la hoja. Se corrige el texto. Ese es el beneficio de reproducir antes de publicar: el error aparece cuando todavía es barato.

**Declaración final.** «Los datos de sedimento, el diccionario de variables y el guion que genera las figuras están depositados en un repositorio (identificador ficticio) con licencia CC BY 4.0. Los datos de contacto de propietarios no se comparten. Las coordenadas exactas se reservan y pueden solicitarse a la autora con justificación».

### Segundo caso: un pedido de datos que no puede atenderse tal cual

Un investigador inventado, Ismael Catrileo, escribe a Tomasa: quiere las coordenadas exactas de los ocho tramos para repetir las mediciones. La tentación es contestar de inmediato o ignorar el correo. Ximena le propone otro camino.

Primero, releer la declaración publicada: dice que las coordenadas se reservan y pueden solicitarse con justificación. Segundo, revisar lo pactado con los propietarios: autorizaron el estudio, no que terceros entraran a sus predios. Tercero, responder con honestidad: se le puede dar la ubicación aproximada, explicar el método para elegir tramos comparables y, si los propietarios aceptan, ponerlos en contacto. Cuarto, registrar la solicitud, la respuesta y la razón.

El caso enseña que «disponible previa solicitud» implica trabajo posterior. Quien lo escribe debe poder responder, y conviene dejar indicado quién contestará cuando cambie de institución.

## Práctica

**Taller: tu plan de gestión de datos.** Duración orientativa: tres horas.

**Materiales.** Un conjunto de datos propio o inventado, con al menos cinco variables y veinte filas; un editor de texto; una hoja de cálculo; la documentación vigente de un repositorio que puedas consultar; si sabes, un lenguaje de programación.

**Pasos.**

1. (25 minutos) Escribe en una página `plan-datos.md` con: tipos de datos, formatos, almacenamiento, responsables, riesgos, qué se comparte, repositorio, licencia, restricciones y plazos.
2. (20 minutos) Copia tus datos y marca el original como crudo.
3. (40 minutos) Ordena la copia: una fila por observación, sin colores con significado, faltantes explícitos.
4. (30 minutos) Crea `diccionario.md` y `README.md`.
5. (30 minutos) Identifica datos sensibles. Decide quitar, agrupar o restringir, y anota qué se pierde.
6. (20 minutos) Redacta `declaracion-disponibilidad.md`.
7. (20 minutos) Prueba de tercero: otra persona recibe la carpeta y trata de obtener un resultado sencillo, como el promedio de una columna por grupo. Anota dónde se atascó.

**Entregables.** El plan, el diccionario, el README, la declaración y los datos preparados.

No uses datos reales de personas para practicar sin consentimiento y sin las autorizaciones que correspondan. Con datos inventados el ejercicio enseña lo mismo.

**Para quien edita.** Si no tienes datos propios, haz la práctica como revisor de un envío. Pide a un compañero un conjunto pequeño inventado con un README incompleto a propósito. Intenta reproducir un resultado, registra cada duda y redacta la devolución que enviarías, separando lo que impide publicar de lo que mejoraría el depósito. Guarda `informe-editor.md`. La diferencia entre ambas categorías es la parte difícil, y la que más te servirá en una revista real.

### Qué escribir en el README

Un buen archivo de lectura inicial contesta, en este orden, las preguntas que se haría alguien que acaba de descargar la carpeta. Qué es este conjunto y a qué artículo acompaña. Quién lo produjo y cómo contactar. Qué archivos hay y qué contiene cada uno. En qué orden conviene abrirlos o ejecutarlos. Qué se necesita para usarlos, incluidas versiones de programas. Qué limitaciones conocidas tiene: mediciones perdidas, instrumentos que cambiaron, decisiones discutibles. Con qué licencia se comparte y cómo citarlo.

Escríbelo pensando en una persona competente que no conoce tu proyecto y no puede preguntarte. Si tienes que explicar algo de viva voz al hacer la prueba de tercero, esa explicación falta en el README.

## Ejercicios

**1. Clasificar capas (básico).** Para un estudio inventado, separa crudos, procesados, código, metadatos y documentación. *Criterio:* cada elemento tiene una sola categoría y justificación. *Pista:* pregunta si se obtuvo o se derivó.

**2. Colores mudos (básico).** Toma una hoja con formato de color y conviértela en columnas. *Criterio:* la información sobrevive a una exportación en texto plano. *Solución comentada:* si algo desaparece al exportar a CSV, estaba en la forma y no en los datos.

**3. FAIR sin apertura total (intermedio).** Diseña la descripción de un conjunto de entrevistas que no puede publicarse. *Criterio:* cumple localizable y describe el acceso controlado. *Pista:* los metadatos pueden ser públicos aunque los datos no.

**4. Riesgo de reidentificación (intermedio).** Dada una tabla inventada con edad, oficio, localidad y diagnóstico, señala qué combinaciones identifican y propón medidas. *Criterio:* explicas qué se pierde con cada medida. *Solución comentada:* rangos de edad y localidad más amplia reducen riesgo y precisión a la vez.

**5. Reproducción fallida (avanzado).** Introduce un paso no documentado en tu análisis y pide a alguien que reproduzca. *Criterio:* documentan cómo descubrieron el fallo y lo corriges. *Pista:* las rutas, el orden y las versiones son los sospechosos habituales.

**6. Elegir repositorio (avanzado).** Compara tres opciones con criterios explícitos. *Criterio:* tabla con identificador, acceso restringido, costo, continuidad y fecha de consulta. *Solución comentada:* no elijas solo por comodidad; la continuidad decide si el enlace seguirá vivo.

**Cierre del taller.** Vuelve a tu plan de una página y marca cada punto con «hecho», «pendiente» o «no aplica», con una frase que justifique los dos últimos. Un plan que no se revisa se convierte pronto en una declaración de buenas intenciones. Fija además cuándo lo volverás a mirar: al terminar la recogida, antes de enviar el manuscrito y al publicar. En esos tres momentos cambian los riesgos, lo que puedes compartir y lo que has prometido, y es más barato ajustar entonces que corregir un artículo ya publicado.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Nadie entiende las columnas | No hay diccionario | Escríbelo mientras recoges los datos |
| No se sabe qué es original | Se editó encima del crudo | Conserva el crudo y trabaja en copias |
| Significado en colores | La hoja se usó como cuaderno | Convierte cada señal en una columna |
| Ceros donde no hubo medición | Se rellenaron huecos | Codifica los faltantes y explica la razón |
| Personas reconocibles | Se quitaron solo los nombres | Revisa combinaciones y restringe |
| El enlace a los datos muere | Almacenamiento sin compromiso de conservación | Usa un repositorio con identificador |
| El análisis no se repite | Faltan versiones y orden de pasos | Documenta entorno y secuencia |

El error más grave es publicar datos que dañan a alguien, porque casi no tiene marcha atrás: una vez copiados, los archivos no se recogen. El segundo es una declaración que promete más de lo que se cumple. Si escribes que los datos están disponibles y nadie responde, el artículo pierde credibilidad y la revista también.

Muchos de estos problemas se previenen con un hábito pequeño: escribir el diccionario mientras se recogen los datos y no al final. En el momento sabes qué significa cada columna; seis meses después, tienes que reconstruirlo y lo harás mal. La documentación escrita a tiempo cuesta minutos; la reconstruida cuesta días y deja dudas que no se resuelven.

## Autoevaluación

**1. ¿Qué diferencia hay entre reproducir y replicar?**

<details><summary>Respuesta</summary>

Reproducir usa los mismos datos y procedimiento; replicar recoge datos nuevos para ver si el hallazgo vuelve a aparecer.

</details>

**2. ¿FAIR obliga a publicar todos los datos?**

<details><summary>Respuesta</summary>

No. Pide que sean localizables, accesibles según condiciones claras, interoperables y reutilizables; el acceso puede estar controlado.

</details>

**3. ¿Por qué un faltante no es un cero?**

<details><summary>Respuesta</summary>

Porque cero es un valor medido y el faltante indica que no hay medición; confundirlos cambia los promedios y las conclusiones.

</details>

**4. ¿Seudonimizar es lo mismo que anonimizar?**

<details><summary>Respuesta</summary>

No. La seudonimización permite volver a vincular con la clave, así que los datos siguen siendo personales.

</details>

**5. ¿Qué debe decir un diccionario de variables?**

<details><summary>Respuesta</summary>

Nombre, significado, unidad, valores posibles, codificación de faltantes y forma de medición.

</details>

**6. ¿Qué evalúas en un repositorio?**

<details><summary>Respuesta</summary>

Aceptación del tipo de dato, identificador persistente, versiones, acceso restringido, continuidad, costo y límites, verificados en su documentación.

</details>

**7. ¿Qué mejora una buena declaración de disponibilidad?**

<details><summary>Respuesta</summary>

Dice dónde están, cómo se accede, qué se reserva y por qué, sin prometer lo que no se puede cumplir.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Datos crudos | raw data | Registros tal como se obtuvieron |
| Datos procesados | processed data | Resultado de limpiar o transformar los crudos |
| Diccionario de variables | data dictionary | Descripción de cada variable |
| FAIR | FAIR principles | Localizables, accesibles, interoperables y reutilizables |
| Reproducibilidad | reproducibility | Obtener lo mismo con los mismos datos y método |
| Replicación | replication | Repetir el estudio con datos nuevos |
| Seudonimización | pseudonymization | Sustituir identificadores conservando una clave aparte |
| Anonimización | anonymization | Impedir que se pueda identificar a las personas |
| Repositorio de datos | data repository | Servicio que conserva y describe conjuntos de datos |
| Plan de gestión de datos | data management plan | Documento que anticipa cómo se cuidan los datos |

## Evidencia y criterio de aceptación

La evidencia es un **plan de gestión de datos de una página con formato, repositorio, licencia y restricciones**.

Lista de verificación:

- El plan cabe en una página y contesta todos los puntos con datos concretos.
- Distingue crudo y procesado.
- Indica formatos, repositorio con sus condiciones consultadas y licencia.
- Explica qué se restringe y por qué.
- El diccionario y el README permiten usar el conjunto a un tercero.
- La declaración de disponibilidad es coherente con el plan.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Frases genéricas, sin restricciones pensadas o sin diccionario |
| Suficiente | Plan concreto y datos comprensibles, con algún riesgo poco analizado |
| Sólido | Prueba de tercero superada, riesgos justificados y decisiones trazables |

## Límites

Esta clase no sustituye la formación en ética de la investigación ni los comités de tu institución. Las normas sobre datos personales, consentimiento y propiedad varían por país y disciplina; consulta a quien corresponda. Lo dicho sobre licencias y protección de bases de datos es orientación general y no asesoría legal.

En investigación cualitativa, histórica o artística, «reproducir» puede tener poco sentido literal; la transparencia se logra explicando fuentes y decisiones. Algunos archivos no permiten redistribuir copias de sus documentos.

Los servicios de inteligencia artificial pueden ayudar a escribir diccionarios o limpiar texto, pero subir datos sensibles a un tercero puede ser una divulgación no autorizada. No lo hagas sin permiso y revisa toda transformación que produzcan, porque pueden cambiar valores sin avisar. La accesibilidad también aplica: formatos de texto y descripciones claras permiten que más personas usen los datos.

### ¿Y si mis datos son pequeños?

El tamaño no cambia los principios. Un conjunto de veinte filas bien descrito es más útil que mil mal descritas, y el plan de una página cuesta menos que rehacer todo el trabajo cuando falla la memoria.

## Fuentes

- Wilkinson, M. D. y coautores, *The FAIR Guiding Principles for scientific data management and stewardship*, Scientific Data, 2016. Respalda los cuatro principios. (sugerida, no consultada en esta versión)
- Global Indigenous Data Alliance, *CARE Principles for Indigenous Data Governance*. Respalda la atención al control colectivo sobre los datos. (sugerida, no consultada en esta versión)
- Creative Commons, información sobre CC0 y CC BY. Respalda las condiciones de reuso de las licencias. (sugerida, no consultada en esta versión)
- re3data, registro de repositorios de datos de investigación. Respalda la existencia de un directorio para localizarlos. (sugerida, no consultada en esta versión)
- DataCite, documentación sobre identificadores y metadatos de datos. Respalda el uso de identificadores persistentes para conjuntos. (sugerida, no consultada en esta versión)
- National Academies of Sciences, Engineering, and Medicine, *Reproducibility and Replicability in Science*, 2019. Respalda la distinción entre reproducir y replicar. (sugerida, no consultada en esta versión)

## Conexiones y siguiente paso

Sigue a Figuras, tablas y datos suplementarios y se relaciona con Investigación y documentación en el cuidado de las fuentes. Continuará en Repositorios institucionales y en Preprints y ciencia abierta, que sitúan el depósito dentro de una cultura de apertura, y en Derechos de autor y licencias Creative Commons en ciencia, donde las licencias se estudian con más detalle. La integridad de los datos vuelve a aparecer al tratar la fabricación y la falsificación.

La siguiente clase, Indexación: Scopus, Web of Science, DOAJ, SciELO, Redalyc, cambia de escala: de tus datos a la revista entera, y a las bases que deciden qué revistas aparecen en ellas.

---

<div align="center">

**[← Clase 28.15](../../28/15/README.md) · [📘 Bloque 28](../../../partes/28-publicacion-cientifica-y-editorial-academica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 28.17 →](../../28/17/README.md)**

[⏮ Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [Bloque 29 ⏭](../../../partes/29-revistas-y-publicaciones-seriadas.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
