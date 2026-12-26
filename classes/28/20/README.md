<div align="center">

# 📗 Clase 28.20 — Retractaciones y correcciones

**Bloque 28 · Publicación científica y editorial académica · clase 20 de 30**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 28.19](../../28/19/README.md) · [📘 Bloque 28](../../../partes/28-publicacion-cientifica-y-editorial-academica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 28.21 →](../../28/21/README.md)**

[⏮ Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [Bloque 29 ⏭](../../../partes/29-revistas-y-publicaciones-seriadas.md)

</div>

---

**Roles que más usan esta parte:** [Divulgador/a científico](../../../roles/divulgador-cientifico.md) · [Editor/a académico y científico](../../../roles/editor-academico-cientifico.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md)

## Antes de empezar

En Integridad: plagio, fabricación y revistas depredadoras aprendiste a actuar ante una sospecha sin convertirla en veredicto. Allí el caso de los párrafos sin cita terminaba en una corrección. Ahora estudiamos en detalle qué son esos avisos, cuándo corresponde cada uno y cómo se redactan y publican.

El caso conductor es ficticio. Tomasa Quilodrán, ya con su artículo publicado en *Cuadernos de Cuencas*, descubre que una columna de la hoja de datos tenía un error: en dos tramos los valores de ancho de franja estaban intercambiados. Aparte, en la misma revista, otro artículo de un autor inventado, Jacinto Alcoreza, recibe una alerta grave: las fotografías de sus muestras parecen repetidas y no puede aportar los archivos originales. Ximena Antilef, la editora técnica, tiene que preparar dos avisos muy distintos.

Aprenderás a distinguir fe de erratas, corrección, expresión de preocupación y retractación, a decidir con criterios, a redactar avisos claros y a mantener visible la historia del artículo en la web, en el PDF, en el XML y en las bases. Producirás un aviso de corrección y otro de retractación para dos casos simulados.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Distinguir los tipos de aviso y explicar qué afirma cada uno sobre el artículo.
2. Decidir qué aviso corresponde a partir del alcance del problema y de las pruebas.
3. Redactar un aviso con hechos, sin eufemismos ni acusaciones innecesarias.
4. Publicar el aviso de forma enlazada y visible, sin borrar el original.
5. Actualizar metadatos, versiones y destinos para que el estado sea conocido.
6. Manejar desacuerdos de autores, presiones y plazos con un proceso claro.
7. Explicar qué pasa con las citas a un artículo corregido o retractado.

## Por qué importa

Todo registro contiene errores. La diferencia entre una publicación fiable y una que no lo es no está en la ausencia de equivocaciones, sino en lo que hace cuando aparecen. Una revista que corrige con claridad enseña que el registro se cuida. Una que sustituye archivos en silencio o esconde retractaciones para proteger su reputación deja a lectores y bases creyendo cosas que se saben falsas.

Para Tomasa la corrección es incómoda, pero importante: alguien podría usar el ancho de franja para recomendar un diseño. Para el artículo de Jacinto, el riesgo es mayor: si las imágenes no son lo que dicen, otros podrían construir sobre algo inexistente.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Aviso | Publicación propia que informa del problema | Se puede citar y encontrar |
| Enlace doble | Artículo y aviso se remiten entre sí | Quien llega a uno ve el otro |
| Visibilidad | Marca en web y PDF y en metadatos | Evita usar lo que ya no vale |
| Historia | El original se conserva | Se sabe qué se afirmó y cuándo |
| Proporción | El aviso responde al alcance | No condena de más ni minimiza |

## La idea, paso a paso

### Corregir el registro no es reescribirlo

El **registro** es el conjunto de lo publicado tal como quedó a disposición de todos. Otras personas lo citan, lo copian y deciden a partir de él. Por eso, una vez publicada, una versión no se modifica a escondidas: si cambia algo que afecta el sentido, se anuncia.

Los retoques que no cambian nada sustantivo, como un espacio de más, pueden corregirse según la política de la revista, preferiblemente registrándose. Pero la frontera debe fijarse antes, no según la conveniencia del momento. Una pregunta ayuda: ¿alguien que citó la versión anterior se equivocaría por no saber este cambio? Si la respuesta es sí, hace falta un aviso.

**Contraejemplo.** Una cifra de la tabla principal está mal. El editor sube un PDF nuevo sin decir nada y con la misma fecha. Quien descargó antes tiene una versión; quien descarga después, otra; ambas parecen idénticas. Nadie puede saber cuál es la buena. Eso es peor que el error.

### Error de quién: autor, editorial o sistema

Antes de elegir el aviso conviene saber dónde nació el problema, porque afecta la redacción y la responsabilidad. Puede ser de la autora, como una cifra mal transcrita; de la editorial, como una tabla mal compuesta al maquetar o un nombre mal escrito en los metadatos; o de un sistema, como una conversión que perdió signos al generar la versión web. A veces hay varios a la vez: la autora entregó una cifra ambigua y la maqueta la empeoró.

Identificar el origen no sirve para buscar culpables sino para corregir la causa. Si el error fue de producción, la revista debe revisar su puerta de control, como viste en el flujo de producción: quizá haga falta comparar tablas originales y compuestas. Si fue de la autora, la revista puede mejorar sus instrucciones o pedir los datos. Y si el aviso dice que el error fue de producción, protege a la autora, que de otro modo cargaría con una sospecha que no le corresponde.

También hay que distinguir los errores en los **metadatos**: un apellido mal separado o una afiliación incorrecta no altera los hallazgos, pero sí afecta a la persona y a cómo se la encuentra. Se corrigen y se comunican según la política, y se vuelven a enviar a los destinos.

### Los tipos de aviso

![Comparación en tres columnas entre corrección, expresión de preocupación y retractación, según lo que se sabe y lo que se afirma sobre el artículo](../../../assets/diagramas/clases/28-20-1.svg)

La comparación ordena los tres avisos principales según lo que se sabe. Sostiene que la elección depende del alcance del problema y del estado de las pruebas, no de la incomodidad del equipo. Deja de valer en los nombres: distintas editoriales llaman de formas distintas a sus notas, así que lo que importa es qué afirma cada una.

La **fe de erratas** y la **corrección** reparan errores acotados. Muchas editoriales distinguen la primera, por fallos introducidos en la producción, de la segunda, por errores de los autores; otras usan un solo término. Conviene que la revista defina los suyos y explique en el aviso quién introdujo el error cuando se sepa.

La **expresión de preocupación** alerta de una duda seria que aún no se ha podido resolver: hay razones para pensar que algo falla, pero la investigación tarda o no es concluyente. Las guías de COPE la tratan como un instrumento con criterios propios; no es una retractación suave ni una forma de evitar decidir. Debe revisarse cuando haya nueva información.

La **retractación** declara que los hallazgos no deben considerarse fiables, sea por error grave, por mala conducta, por publicación duplicada, por falta de derechos o por un proceso de revisión comprometido, entre otras razones. Una retractación no es un castigo: es una advertencia sobre el contenido. Un error honrado puede requerirla.

También existe la **retirada**, a veces usada para versiones todavía no asignadas a un número, y en casos muy excepcionales, como riesgos legales o de daño, se restringe el contenido. Aun entonces debe quedar constancia de que existió y por qué se restringió, en la medida en que la ley lo permita.

### Razones de retractación que no son fraude

Conviene tener presente la variedad de motivos, porque el lector que ve «retractado» tiende a imaginar lo peor. Un error honrado en el análisis que cambia el resultado. Una contaminación de muestras descubierta después. Una publicación duplicada por un fallo de la revista, que publicó el mismo artículo dos veces. La falta de autorización para usar datos o materiales, o de aprobación ética cuando era necesaria. Un proceso de revisión comprometido por terceros sin que los autores lo supieran. Un problema de derechos sobre una parte sustancial del contenido.

El aviso debe nombrar la razón real. Si todos los avisos usan la misma fórmula genérica, el lector no puede distinguir al equipo que detectó su propio error y lo comunicó del que fabricó datos, y esa confusión desanima justamente la conducta que más se quiere fomentar. Decir con claridad que la retractación se debe a un error detectado por los propios autores es justo y alienta a otros a hacer lo mismo.

### Cómo decidir

Para elegir, responde cuatro preguntas en orden. ¿Qué se ha comprobado? ¿Afecta las conclusiones principales? ¿Se puede arreglar sin rehacer el artículo? ¿Hay dudas pendientes que requieren otra instancia?

Para el caso de Tomasa: el intercambio de anchos está comprobado en la hoja original; se recalcula el análisis y la conclusión sobre la vegetación se mantiene, aunque cambia una frase sobre el ancho; se arregla con una tabla corregida; no hay dudas pendientes. Es una corrección.

Para Jacinto: las zonas repetidas están comprobadas por dos personas; las imágenes son la evidencia central; el autor no aporta originales; hay que consultar a su institución. Si la respuesta tarda, una expresión de preocupación; si la institución confirma o las pruebas son suficientes, retractación. No se decide por la sola sospecha.

Si el error afecta las conclusiones pero el autor propone una versión reanalizada, algunas revistas publican retractación con republicación, con nueva revisión. No todas lo hacen, y debe quedar claro qué pasa con cada versión.

### La expresión de preocupación con cuidado

La expresión de preocupación merece un párrafo propio porque es la más fácil de usar mal. No sirve para señalar una sospecha débil ni para quedar bien con quien denunció: difundir una duda sin fundamento puede dañar tanto como una acusación. Debe basarse en hechos concretos y en una expectativa razonable de que la aclaración tardará o no llegará.

El texto explica qué se cuestiona, qué se está haciendo y qué no se sabe aún, sin anticipar el resultado. Una forma útil es: «La redacción tiene dudas sobre las imágenes de la figura 3 y ha pedido información a la institución del autor. Mientras no se resuelva, se recomienda interpretar esos resultados con cautela. Se actualizará este aviso cuando haya novedades». Y hay que cumplir la última frase: un aviso de preocupación que nadie actualiza queda como una sombra permanente sobre el artículo y las personas. Cada cierto plazo, alguien debe revisar el estado y decidir si se retira el aviso, se corrige o se retracta.

### Quién decide y quién firma

La decisión suele ser del editor responsable o de la revista, con la colaboración de los autores y, cuando corresponde, de su institución. No depende de que los autores estén de acuerdo: una retractación puede publicarse sin su firma, indicando quién está de acuerdo y quién no. Las guías de COPE contemplan esta situación; verifica la versión vigente.

El aviso debe decir quién lo emite: autores, editor o ambos. Un lector no puede juzgar un aviso anónimo y sin fecha.

### Escuchar antes de decidir

Antes de escribir cualquier aviso conviene abrir una conversación ordenada con quienes firman. La redacción envía los hechos concretos, con los pasajes o datos señalados, pide explicación y documentos en un plazo razonable y explica qué opciones existen. No se anticipa el resultado. Si hay varios autores, se escribe a todos o se confirma que el autor de correspondencia informó a los demás, porque a veces solo una persona conoce el problema y las demás tienen derecho a saberlo.

La respuesta puede aportar lo que la redacción no tenía: un registro original, una explicación técnica, una autorización que nadie había visto. También puede no llegar. El silencio no paraliza el proceso: se anota, se insiste una vez con un plazo claro y, si sigue sin respuesta, se consulta a la institución o se decide con lo que hay. Lo que no se hace es esperar para siempre ni decidir sin haber dado la oportunidad.

Para los casos que exigen investigación institucional, la revista comunica a la institución los hechos observados y pide información, respetando la confidencialidad. La institución puede tardar y puede no contestar; por eso la política debe prever qué hace la revista mientras tanto.

### Redactar el aviso

Un buen aviso responde seis preguntas: qué artículo (título, autores, datos de publicación, identificador), qué tipo de aviso, qué problema, qué afecta y qué no, quién lo decide y en qué fecha. Es breve, concreto y sin lenguaje evasivo.

Compara. «Los autores desean aclarar algunos aspectos menores» no informa. «En la tabla 2, los valores de ancho de franja de los tramos 4 y 7 aparecen intercambiados. El análisis se recalculó; la diferencia entre tramos con y sin vegetación se mantiene, pero ya no se observa relación con el ancho» informa, y el lector sabe qué hacer.

Evita adjetivos sobre las personas. Si hubo una investigación que concluyó algo, cítalo con precisión; si no hubo, no insinúes. No difames: un hecho comprobado es distinto de una conjetura, y la ley aplicable a la difamación varía; no es asesoría legal.

El aviso también puede reconocer a quien advirtió el problema, si esa persona lo acepta.

### Publicar de modo que se vea

El aviso es una publicación propia, con su identificador y sus metadatos, y debe poder leerse sin pago aunque el artículo lo requiera. El artículo original y el aviso se enlazan en los dos sentidos. En la web, una marca visible arriba del texto. En el PDF, una marca que no se confunda con decoración. En la referencia bibliográfica, el aviso aparece como relacionado.

![Cuatro capas que muestran que el texto original se conserva, marcado como retractado, con su aviso enlazado y con los metadatos actualizados alrededor](../../../assets/diagramas/clases/28-20-3.svg)

Las capas muestran que el original permanece en el centro, rodeado de señales cada vez más externas. Sostienen que retractar no es borrar. Deja de aplicarse cuando una obligación legal o un riesgo serio exige restringir el contenido; aun entonces conviene que quede constancia del motivo.

### Metadatos, versiones y destinos

Publicar en tu web no basta. Las bases, los repositorios y los buscadores muestran lo que recibieron. Actualiza los metadatos con la relación entre artículo y aviso, usando los mecanismos que ofrezca la agencia de registro del identificador; envía de nuevo a los directorios; avisa al repositorio institucional donde esté depositada una copia. En XML, la relación puede marcarse con elementos de artículo relacionado. Verifica después, porque algunas copias no se actualizan solas.

Los gestores bibliográficos y algunas herramientas pueden avisar de retractaciones, pero no todas ni a tiempo. Por eso quien cita debe comprobar el estado antes de enviar un manuscrito, como viste en la clase sobre citas.

Conviene conservar las versiones con fecha, como aprendiste en el flujo de producción, para poder decir exactamente qué se leyó y cuándo.

### Avisar a quien lo necesita

Publicar un aviso es necesario, pero algunas personas se enteran mejor si alguien se lo cuenta. Los autores deben conocer el texto final antes de publicarse, aunque no lo aprueben. Los revisores que evaluaron el trabajo pueden ser informados si la política lo contempla, sin exponer su identidad. Quien advirtió el problema merece saber que se actuó. Y si el resultado erróneo pudo orientar decisiones con riesgo, como una recomendación técnica, la revista puede escribir a las entidades que se sabe que lo usaron, sin añadir al aviso afirmaciones que no estén comprobadas.

Cuando los coautores no sabían del problema, la comunicación personal tiene además un valor humano: les permite preparar su propia explicación ante su institución y revisar otros trabajos en los que hayan usado los mismos datos.

### Proceso, plazos y presiones

![Seis pasos para pasar de una alerta sobre un artículo publicado a un aviso enlazado, con los metadatos actualizados y el expediente cerrado](../../../assets/diagramas/clases/28-20-2.svg)

El flujo muestra que el aviso no nace al escribirlo. Sostiene que registrar y comunicar son partes del trabajo, y que termina cuando los destinos se actualizan. Deja de ser secuencial cuando la urgencia obliga a advertir antes de que la investigación termine.

Las presiones aparecen pronto: el autor que pide que no se publique nada, la institución que pide esperar, el equipo que teme dañar la reputación de la revista. Una política escrita ayuda: plazos orientativos para cada paso, quién decide y cómo apelar. El tiempo importa porque cada mes sin aviso es un mes en que el error se cita.

Hay que pensar también en las personas. Una retractación puede afectar carreras, incluidas las de coautores sin responsabilidad. Se puede ser claro y justo a la vez: distinguir lo comprobado, decir quién no participó cuando sea verificable y permitir una respuesta.

### Qué pasa con quien citó

Un artículo retractado sigue en la literatura que lo citó. Quien lo usó como apoyo puede tener que revisar su propio trabajo. La revista puede informar cuando detecta citas en sus propios artículos y, si afectan conclusiones, evaluar una corrección. Los índices pueden tratar de forma especial esas citas; como viste, algunos indicadores han cambiado el cómputo de citas a artículos retractados.

Citar un artículo retractado puede ser legítimo, por ejemplo para estudiar el caso, pero debe decirse que está retractado.

### Errores de la propia revista

Las revistas también se equivocan: publican una versión anterior a las pruebas aprobadas, cambian el orden de los autores al componer, pierden un párrafo en la conversión a la web. La tentación de arreglarlo sin decir nada es fuerte porque el fallo es propio. Es justamente cuando más importa la claridad. El aviso dice que el error fue de la revista, qué se corrigió y desde cuándo está la versión correcta. Si los autores ya habían compartido la versión errónea, la revista puede escribirles para que lo sepan.

Además, conviene revisar el circuito que falló. Si se publicó una versión equivocada, quizá faltaba una puerta que comparase el archivo publicado con el aprobado. Un aviso corrige el caso; el cambio en el proceso evita el siguiente.

### Alcance de la marca y lectura en otras partes

Un lector puede llegar al artículo por muchos caminos: el buscador, el PDF que guardó hace un año, una cita en otro trabajo, una copia en un repositorio, una presentación que alguien compartió. La marca en tu web solo alcanza a quien entra por la puerta principal. Por eso la propagación a metadatos y destinos no es un lujo. Aun así, habrá copias que no cambien nunca.

La revista puede reducir ese problema con medidas sencillas: poner en la portada del PDF la fecha y la versión, ofrecer una dirección estable donde consultar el estado actual y enviar el aviso a quienes pidieron el artículo o lo citaron en ella cuando sea razonable y respete la privacidad. Ninguna medida llega a todos, y es mejor decirlo que suponer que el registro quedó limpio.

### Plantilla mínima para no olvidar nada

Antes de publicar un aviso, comprueba estos puntos como quien revisa una lista de vuelo: identificación completa del artículo; tipo de aviso escrito en el título; descripción del problema en lenguaje comprensible; efecto sobre los resultados; quién lo emite y quiénes están de acuerdo o no; fecha; acceso libre; enlace desde y hacia el artículo; marca visible en web y PDF; metadatos enviados; copias de repositorio avisadas; expediente guardado. Ningún punto es difícil; lo difícil es recordarlos todos cuando hay presión.

### Qué no hacer con el PDF y la web

Hay soluciones que parecen elegantes y esconden el problema. Reemplazar el PDF conservando el mismo nombre y fecha borra la historia. Añadir el aviso solo al final del documento hace que muchos no lo vean. Ponerlo en una página de novedades sin enlazar el artículo no llega a quien entra por el buscador. Marcar la retractación con una banda de color sin texto no llega a quien no ve el color ni a un lector de pantalla. Cambiar el título del artículo sin dejar el original altera las referencias que otros ya escribieron.

La práctica prudente es sumar, no sustituir: el original conservado, la versión corregida identificada como tal si la hay, el aviso enlazado y la marca visible y legible. Cada versión con su fecha. Así, quien citó hace un año puede saber qué leyó y qué cambió.

### Cuando la política no existe

Muchas revistas pequeñas descubren su primer caso sin tener nada escrito. No es motivo para paralizarse. En ese momento conviene tomar tres decisiones provisionales y dejarlas por escrito: quién coordina el caso, qué plazo se da para responder y dónde se guarda el expediente. Después, sirviéndose de las guías de ética reconocidas, se decide el caso con prudencia y se anota lo que faltaba para convertirlo en política cuando haya calma.

Lo que no conviene es inventar reglas a medida del resultado que se desea. Si la revista nunca pensó qué hacer con un autor conocido del comité, el primer caso no es el momento de decidir que se trata distinto. La igualdad de trato se defiende precisamente cuando cuesta, y quien está implicado por amistad o por interés se aparta y lo dice.

## Ejemplo guiado

Todo es ficticio. **Caso A: corrección.** Tomasa escribe a Ximena: descubrió el intercambio al preparar un nuevo análisis.

**Paso 1: registrar.** Se anota la fecha, la alerta y la versión publicada.

**Paso 2: comprobar.** Ximena compara la hoja cruda con la tabla publicada; confirma el intercambio. Tomasa rehace el análisis.

**Paso 3: decidir.** Corrección: la conclusión principal se sostiene, cambia una frase.

**Paso 4: redactar.**

> **Corrección.** En «Vegetación de orilla y arrastre de sedimento en un río pequeño», de Tomasa Quilodrán, los valores de ancho de franja de los tramos 4 y 7 aparecen intercambiados en la tabla 2. Con los valores correctos, la diferencia entre tramos con y sin vegetación se mantiene. La relación descrita entre ancho de franja y sedimento no se observa; la frase correspondiente en la discusión queda corregida. El error fue de la autora al transcribir la hoja de campo. La autora y la redacción aprueban este aviso. Fecha.

**Paso 5: publicar.** Aviso propio con identificador ficticio, marca en el artículo, PDF corregido con nota que remite al aviso, XML actualizado.

**Paso 6: cerrar.** Envían los metadatos nuevos y comprueban el directorio y el repositorio.

**Caso B: retractación.** Para Jacinto, la institución responde que no encontró archivos originales y que las imágenes no pueden respaldar el resultado.

> **Retractación.** La redacción retracta el artículo «Muestras de suelo y cobertura en una quebrada», de Jacinto Alcoreza. Las fotografías presentadas como muestras distintas en la figura 3 contienen zonas idénticas y el autor no ha podido aportar los archivos originales. La institución del autor informó que los registros disponibles no permiten respaldar las observaciones. Por ello, los resultados del artículo no deben considerarse fiables. El autor no está de acuerdo con la retractación. Fecha.

**Lo que no dice.** No afirma que hubo intención de engañar, porque nadie lo ha determinado. Dice lo comprobado y por qué el resultado no es fiable.

**Antes y después.** El primer borrador de Ximena decía «imágenes manipuladas fraudulentamente». La versión final es más precisa y más defendible.

**Caso C: la preocupación que no se resolvió.** Ficticio también. Meses después, *Cuadernos* sigue esperando respuesta sobre un tercer artículo. La redacción había publicado una expresión de preocupación y había fijado revisarla a los seis meses. Llegado el plazo, la institución informa que no puede localizar los registros porque el equipo se disolvió. Ximena presenta al comité lo que se sabe y lo que no. El comité decide que las dudas afectan la evidencia central y que no habrá forma de despejarlas: retracta, y explica que la causa es la imposibilidad de verificar los datos, sin afirmar fraude. Si las dudas hubieran sido periféricas, habría podido actualizar el aviso y mantener el artículo. La fecha de revisión, escrita de antemano, evitó que la preocupación se quedara eternamente en un limbo.

## Práctica

**Taller: dos avisos y su circuito.** Duración orientativa: dos horas y media.

**Materiales.** Un artículo real o inventado; las guías vigentes de COPE sobre retractación y expresión de preocupación, si puedes consultarlas; un editor de texto.

**Pasos.**

1. (20 minutos) Escribe una política de una página: tipos, criterios, quién decide, plazos y visibilidad, en `politica.md`.
2. (30 minutos) Simula dos casos con pruebas y fechas inventadas en `casos.md`.
3. (30 minutos) Redacta `aviso-correccion.md`.
4. (30 minutos) Redacta `aviso-retractacion.md`.
5. (25 minutos) Escribe la lista de actualizaciones: web, PDF, XML, identificador, directorios, repositorio, con responsable y comprobación, en `circuito.md`.
6. (15 minutos) Pide a otra persona que lea cada aviso y diga qué partes del artículo siguen siendo fiables. Si no puede, reescribe.

**Entregables.** Los cinco archivos.

Usa nombres y revistas ficticios; no redactes avisos sobre personas reales como ejercicio.

**Ensayo en voz alta.** Antes de entregar, lee cada aviso como si fueras el autor afectado, luego como un lector apurado y por último como alguien que quiere usar el resultado para una decisión práctica. El primero detecta injusticias de tono; el segundo, frases que no se entienden; el tercero, omisiones sobre qué sigue siendo válido. Anota en `lectura-tres-veces.md` qué cambiaste en cada pasada.

**Extensión opcional.** Prepara el marcado mínimo de la relación entre tu artículo simulado y su aviso, usando la estructura que aprendiste en las clases sobre JATS. No hace falta validar todo un documento: basta un fragmento que identifique el aviso y a qué artículo se refiere, con un comentario que explique qué querrías que leyera un sistema externo. Guarda el fragmento como `relacion.xml`.

## Ejercicios

**1. Elegir aviso (básico).** Seis situaciones inventadas. *Criterio:* tipo y razón. *Pista:* mira qué se sabe y qué se ve afectado.

**2. Quitar eufemismos (básico).** Reescribe tres avisos vagos. *Criterio:* el lector sabe qué cambia. *Solución comentada:* nombra tabla, cifra y efecto.

**3. Autor en desacuerdo (intermedio).** Redacta la respuesta a un autor que se opone. *Criterio:* explica el proceso, ofrece plazo y no amenaza. *Pista:* separa lo comprobado de lo que él discute.

**4. Preocupación (intermedio).** Redacta una expresión de preocupación cuya investigación sigue. *Criterio:* dice qué se revisa y que habrá actualización. *Solución comentada:* no concluye.

**5. Circuito roto (avanzado).** El repositorio sigue mostrando el original sin marca. Diseña cómo detectarlo y arreglarlo. *Criterio:* responsable, frecuencia y comprobación. *Pista:* busca por el identificador.

**6. Cadena de citas (avanzado).** Un artículo de la propia revista se apoya en el retractado. Decide qué hacer. *Criterio:* evalúa peso de la cita y propone acción. *Solución comentada:* si la conclusión depende de él, correspondería revisar y quizá corregir.

**Cierre del taller.** Relee la política que escribiste al principio y compara con lo que hiciste en los casos. Si un caso te obligó a improvisar, la política tiene un hueco: rellénalo ahora, cuando todavía no hay presión real. Las políticas que se escriben después de una crisis suelen reaccionar a ese caso concreto y olvidan los demás.

Comprueba también los dos avisos contra la lista de la sección anterior, uno por uno, y marca lo que falte antes de entregar. Un olvido en una práctica es gratis; en una revista real se convierte en un artículo que sigue circulando sin señal alguna.

Si el ejercicio se hace en grupo, repartan los papeles de autor, editor y lector, y roten en el segundo caso: cambiar de lugar enseña qué información necesita cada uno y en qué momento, algo que una sola perspectiva no muestra.

Anota por último, junto a los demás entregables, cuánto tardaste en cada aviso: esa cifra, propia y modesta, ayudará a fijar plazos realistas en tu política, que de otro modo serían una simple suposición sobre el trabajo que cuesta redactar bien y comprobar cada una de las afirmaciones.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| PDF sustituido en silencio | Miedo a admitir el error | Publica aviso y conserva la versión |
| Aviso vago | Deseo de no incomodar | Di qué, dónde y qué afecta |
| Aviso escondido tras pago | No se configuró el acceso | Hazlo libre |
| Original borrado | Se confunde retractar con eliminar | Conserva y marca |
| Destinos desactualizados | Falta circuito | Actualiza y comprueba |
| Acusaciones no probadas | Indignación | Limita a lo comprobado |
| Demora de años | No hay plazos ni responsable | Fija ambos |

El error más grave es ocultar. Una revista que esconde sus avisos para proteger su nombre termina perdiendo exactamente lo que quería proteger, porque alguien siempre descubre la diferencia. El segundo es la demora indefinida: esperar a que la institución decida durante años deja el error circulando sin advertencia, que es para lo que existe la expresión de preocupación.

Cuando dudes entre corregir y retractar, escribe primero el aviso de corrección y pregúntate si, leyéndolo, alguien podría seguir confiando en las conclusiones principales. Si el texto necesita explicar que casi nada se sostiene, probablemente no es una corrección. Ese ejercicio de escritura ayuda a decidir mejor que una discusión abstracta sobre categorías.

Otro error menos visible es tratar el aviso como un asunto de una sola persona. Quien redacta necesita una segunda lectura, quien publica necesita saber qué actualizar y quien mantiene el sitio necesita comprobar que la marca no desaparece con la próxima actualización de la plantilla.

## Autoevaluación

**1. ¿Una retractación implica fraude?**

<details><summary>Respuesta</summary>

No necesariamente; también cubre errores honrados que invalidan resultados.

</details>

**2. ¿Cuándo usarías una expresión de preocupación?**

<details><summary>Respuesta</summary>

Ante una duda seria que aún no se ha resuelto, con seguimiento y sin concluir.

</details>

**3. ¿Qué debe decir un aviso de corrección?**

<details><summary>Respuesta</summary>

Qué artículo, qué error, dónde, qué afecta y qué no, quién lo aprueba y cuándo.

</details>

**4. ¿Se borra el artículo retractado?**

<details><summary>Respuesta</summary>

En general no; se conserva marcado y enlazado al aviso, salvo obligaciones legales o riesgos que exijan restringirlo.

</details>

**5. ¿Qué haces si un autor no está de acuerdo?**

<details><summary>Respuesta</summary>

Escucharlo, seguir el proceso, decidir con pruebas e indicar su desacuerdo en el aviso si corresponde.

</details>

**6. ¿Por qué actualizar metadatos?**

<details><summary>Respuesta</summary>

Porque bases y buscadores muestran lo recibido; sin actualizar, el estado no se conoce.

</details>

**7. ¿Puede citarse un artículo retractado?**

<details><summary>Respuesta</summary>

Sí, si se declara su estado y la razón de citarlo, por ejemplo para analizarlo.

</details>

**9. Un aviso de preocupación lleva un año sin novedades. ¿Qué haces?**

<details><summary>Respuesta</summary>

Revisar el estado, pedir información de nuevo y decidir: actualizar el aviso, retirarlo, corregir o retractar, explicando por qué. Dejarlo sin seguimiento deja una sombra sin resolver.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Fe de erratas | erratum | Aviso de error de producción |
| Corrección | correction | Aviso de error acotado que se repara |
| Expresión de preocupación | expression of concern | Alerta sobre una duda sin resolver |
| Retractación | retraction | Declaración de que los hallazgos no son fiables |
| Retirada | withdrawal | Sacar un texto de circulación, a veces previo a número |
| Registro publicado | scholarly record | Conjunto de lo publicado y sus cambios |
| Artículo relacionado | related article | Vínculo entre artículo y aviso |
| Versión de registro | version of record | Versión publicada definitiva |
| Republicación | retraction and republication | Retractar y publicar versión revisada |
| Identificador | identifier | Código persistente que localiza el aviso |

## Evidencia y criterio de aceptación

La evidencia es un **aviso de corrección y otro de retractación redactados para dos casos simulados**.

Lista de verificación:

- Cada aviso identifica artículo, problema, alcance, quién decide y fecha.
- El tipo corresponde a las pruebas descritas.
- No hay juicios sobre intenciones no probadas.
- Se indica el enlace entre artículo y aviso y cómo se ve.
- Se listan destinos a actualizar con responsable.
- Un lector sabe qué sigue siendo fiable.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Aviso vago o con acusaciones, sin circuito |
| Suficiente | Dos avisos claros y tipos correctos |
| Sólido | Además, política, circuito verificable y trato justo a las personas |

## Límites

Las definiciones, plazos y formas varían entre editoriales y disciplinas, y las guías se actualizan: verifica la versión vigente de las que sigas. La presente clase no pudo abrir el texto completo de las guías de retractación de COPE, así que no atribuye detalles que dependan de ellas. Las consecuencias legales dependen de la ley aplicable; esto no es asesoría legal. Ante amenazas o riesgos de difamación, pide apoyo jurídico antes de publicar.

La IA puede ayudar a redactar un borrador, pero no debe decidir ni inventar hechos; revisa cada afirmación contra el expediente y declara el uso según la política. Cuida la accesibilidad de la marca de retractación: no puede depender solo de un color o de una imagen que un lector de pantalla no anuncie. Protege los datos personales y la identidad de quien avisó.

### ¿Cuánto tiempo después se puede retractar?

No hay un límite natural: el registro se corrige cuando se sabe que está mal, aunque pasen años, según la política de la revista y lo que la ley permita.

## Fuentes

- Committee on Publication Ethics (COPE), *Retraction Guidelines* (actualizadas en 2025) y guía sobre expresiones de preocupación. Respalda la distinción entre avisos y el papel del editor. (sugerida, no consultada en esta versión; no se pudo abrir el texto)
- ICMJE, *Recommendations*, apartado sobre correcciones y retractaciones. Respalda el enlace entre aviso y artículo. (sugerida, no consultada en esta versión)
- NISO, recomendación sobre comunicación de retractaciones y avisos (CREC). Respalda la conveniencia de propagar el estado en metadatos. (sugerida, no consultada en esta versión)
- Crossref, documentación sobre actualizaciones de registro (Crossmark). Respalda la comunicación de cambios a través de metadatos. (sugerida, no consultada en esta versión)
- NISO, ANSI/NISO Z39.96-2024, *JATS*. Respalda los elementos de relación entre artículos. (sugerida, no consultada en esta versión)

## Conexiones y siguiente paso

Continúa Integridad: plagio, fabricación y revistas depredadoras y se apoya en Flujo de producción con XML para mantener las versiones. Se relaciona con Ética, errores y rectificaciones, del periodismo, por la misma responsabilidad con lo publicado, y con Citas, referencias y gestores bibliográficos, porque quien cita debe comprobar el estado.

La siguiente clase, Derechos de autor y licencias Creative Commons en ciencia, aborda quién puede copiar, adaptar y redistribuir lo publicado, incluido un aviso, y cómo elegir las condiciones sin sorpresas.

---

<div align="center">

**[← Clase 28.19](../../28/19/README.md) · [📘 Bloque 28](../../../partes/28-publicacion-cientifica-y-editorial-academica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 28.21 →](../../28/21/README.md)**

[⏮ Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [Bloque 29 ⏭](../../../partes/29-revistas-y-publicaciones-seriadas.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
