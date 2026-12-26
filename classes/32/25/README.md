<div align="center">

# 📗 Clase 32.25 — Registro de procedencia de intervenciones

**Bloque 32 · IA aplicada al ecosistema editorial · clase 25 de 26**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 32.24](../../32/24/README.md) · [📘 Bloque 32](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 32.26 →](../../32/26/README.md)**

[⏮ Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [Bloque 33 ⏭](../../../partes/33-investigacion-y-documentacion.md)

</div>

---

**Roles que más usan esta parte:** [Especialista en IA editorial](../../../roles/especialista-ia-editorial.md)

## Antes de empezar

Todo el bloque ha ido pidiendo lo mismo con distintas palabras: guarda la instrucción, anota la decisión, conserva las versiones. En Auditoría de obra asistida viste lo que pasa sin ello: media obra queda como «no determinable». En Políticas de plataformas sobre IA, que no se puede declarar con exactitud lo que no se recuerda. En Detección de texto generado: límites, que la historia del proceso es mejor evidencia que cualquier puntuación. Ahora vas a construir esa pieza.

El caso conductor es inventado. Daniel Ruiz está escribiendo para la editorial de Lucía Ferrer un capítulo sobre huertos escolares. Usa una herramienta para proponer un esquema, resumir sus notas y simplificar dos párrafos. Tres meses después, la maestra entrevistada pregunta si una frase entrecomillada es suya, y una tienda pide saber si hay texto generado. Daniel recuerda que «la usó un poco». Con eso no puede contestar a ninguna de las dos.

Vas a producir un archivo llamado `registro-procedencia.md`: una hoja completada para un capítulo, con enlaces o referencias a las versiones guardadas. La meta no es el registro más detallado posible, sino el más pequeño que responda a las preguntas que de verdad te van a hacer y que puedas mantener sin abandonar a la segunda semana.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar qué es la procedencia y qué preguntas debe poder responder un registro.
2. Diseñar los campos mínimos de una entrada y ajustar el detalle al riesgo.
3. Organizar versiones y salidas de modo que los enlaces sigan funcionando.
4. Anotar intervenciones humanas y automáticas, incluidas las descartadas cuando importan.
5. Derivar del registro una declaración de uso fiel.
6. Conocer los límites: qué no prueba un registro y qué datos no debe contener.
7. Sostener el hábito con un procedimiento proporcionado.

## Por qué importa

La memoria reconstruye. Pasadas unas semanas, confundimos lo que escribimos con lo que aceptamos, y lo que la herramienta sugirió con lo que ya pensábamos. No es deshonestidad: es cómo recordamos. El registro traslada la historia a un sitio que no cambia con el tiempo ni con lo que nos gustaría que hubiera pasado.

Sirve a la obra, porque permite corregir en el origen: si una fuente resulta falsa, sabes qué otros pasajes salieron de ella. Sirve a las personas, porque muestra el trabajo de quien escribió, corrigió o tradujo. Y sirve ante terceros, para declarar, responder reclamaciones o demostrar aportación humana.

También puede volverse un problema: un registro que copia datos personales en diez sitios, que se usa para vigilar o que consume más tiempo que el trabajo. Diseñarlo bien es decidir qué no se anota.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Procedencia | Historia de cómo llegó algo a su forma | Permite explicar, corregir y responder |
| Entrada de registro | Unidad que anota una intervención | Hace la historia consultable |
| Versiones | Estados conservados del texto | Muestran qué cambió realmente |
| Identificadores | Códigos que enlazan entrada, salida y texto | Evitan perderse entre archivos |
| Proporción | Detalle según el riesgo | Hace el hábito sostenible |
| Declaración | Resumen público o contractual | Debe poder rastrearse al registro |

## La idea, paso a paso

### Qué es la procedencia

La **procedencia** de una obra es la historia documentada de su creación y modificación: quién hizo qué, con qué medios, cuándo y a partir de qué. La palabra viene de los archivos y del coleccionismo, donde saber por qué manos pasó un documento o un cuadro es parte de saber qué es.

Aplicada a un texto, responde preguntas concretas. ¿De dónde salió este dato? ¿Quién redactó este párrafo? ¿Qué herramienta intervino en él y para qué? ¿Quién lo revisó? ¿Qué decía antes? ¿Con qué permiso se usó este material?

Diseña hacia atrás desde esas preguntas. Si un campo no ayuda a contestar ninguna que puedas recibir, sobra. Si una pregunta probable no tiene campo, falta.

Un registro no es lo mismo que una **declaración**. La declaración es un resumen para alguien: «las ilustraciones se generaron con tal herramienta y se retocaron». El registro es la materia de la que ese resumen se extrae y contra la que se puede comprobar.

### La entrada mínima

![Secuencia de cinco momentos que anota una entrada de registro de procedencia: contexto, petición, resultado, revisión humana y decisión con su versión](../../../assets/diagramas/clases/32-25-1.svg)

La figura ordena los cinco momentos de una entrada. Sostiene que una anotación sin revisión ni decisión cuenta solo la mitad: dice qué se pidió y no qué pasó con ello. Deja de valer para usos que no producen una salida separable, como un corrector que marca mientras escribes; allí basta una nota por sesión.

Los campos, con su razón. **Identificador**: un código corto y único, como `C3-007`, para citar la entrada desde otros documentos. **Fecha** y **persona**. **Ubicación**: capítulo y apartado, mejor que número de página, que cambia. **Versión de partida**. **Herramienta** y versión o plan si constan; si el producto no dice qué modelo usa, escribe «no consta» y la fecha. **Para qué**: en una frase. **Instrucción**: el texto exacto o un enlace a él. **Material enviado**: qué archivos o fragmentos, sin copiarlos otra vez si son sensibles. **Salida**: guardada tal como llegó. **Revisión**: qué se comprobó, contra qué, por quién. **Decisión**: aceptado, aceptado con cambios, descartado; y la versión resultante.

La instrucción y la salida se guardan **sin retocar**. Si las limpias para que se vean mejor, ya no son prueba de lo que ocurrió.

**Contraejemplo.** «Mayo: usé IA en el capítulo 3.» No dice qué herramienta, sobre qué apartado, qué produjo ni qué quedó. Es un recuerdo por escrito, no un registro.

### Una entrada leída de principio a fin

Veamos cómo suena una entrada completa antes de resumirla en una tabla. Todo es inventado. `C2-004`, doce de marzo, Daniel. Capítulo dos, apartado sobre suelo, versión de partida `cap2-v3`. Herramienta: el asistente aprobado por la editorial; versión del modelo, no consta. Propósito: convertir en pasos numerados un párrafo propio sobre cómo preparar un bancal. Instrucción: archivo de salidas con el mismo identificador, donde se pide no añadir cantidades ni materiales que no estén en el párrafo. Material enviado: solo ese párrafo, sin datos de personas. Salida: guardada tal cual. Revisión: Daniel compara paso por paso con su párrafo y encuentra un paso nuevo, «añade arena», que él no había escrito; consulta su fuente, que no lo recomienda para este caso. Decisión: aceptado con cambios; se elimina el paso añadido y se reordenan dos. Versión resultante: `cap2-v4`.

Nota lo que permite esta entrada meses después. Si alguien pregunta por qué el texto está en pasos, se sabe. Si un lector discute lo de la arena, se sabe que se descartó y por qué. Y si el equipo quiere decidir si sigue usando la herramienta para este tipo de tarea, tiene un caso documentado en el que añadió contenido pese a que se le pidió que no lo hiciera.

Escribirla llevó unos minutos, y la mayor parte del contenido ya existía en archivos. Lo único que solo Daniel podía aportar era qué comprobó y qué decidió, que es precisamente lo que se olvida primero.

### No todo necesita el mismo detalle

![Tres capas de registro, desde la anotación breve para usos menores hasta la ficha completa con salidas y fuentes para lo de mayor riesgo](../../../assets/diagramas/clases/32-25-2.svg)

Las capas muestran tres niveles. Sostienen que el detalle crece con el riesgo y con la probabilidad de que alguien pregunte. No valen como reparto fijo: un uso menor puede volverse delicado si el texto trata de una persona o de salud.

Una **nota breve** basta para pedir sinónimos o comprobar una duda que luego verificas en una fuente. Una **entrada completa** corresponde a cualquier salida que pueda acabar en la obra o la modifique: resúmenes que sirven de base, párrafos reescritos, traducciones, imágenes. Un **expediente**, para lo de riesgo alto, añade fuentes, comprobación dato a dato, permisos y firma de quien aprobó.

Decide el reparto antes de empezar el proyecto y escríbelo en la primera página del registro. Así nadie tiene que juzgar cada vez, con prisa, si algo merece anotarse.

### Las palabras del campo de decisión

Conviene que el campo de decisión use pocos valores y que todos signifiquen lo mismo para todos. Una propuesta que funciona: **aceptado sin cambios**, la salida entró tal cual; **aceptado con cambios**, entró modificada y se indica qué se modificó en lo esencial; **usado como orientación**, no entró texto, pero influyó en una decisión; **descartado**, no influyó de forma apreciable; y **pendiente**, todavía sin revisar.

La diferencia entre las tres primeras es la que más importará más tarde. Una plataforma puede tratar de forma distinta el texto que procede de una herramienta y el texto tuyo que una herramienta revisó, y «usado» a secas no permite saber cuál fue. El valor «pendiente» cumple otra función: al cerrar una versión, ninguna entrada puede quedar así. Si queda, hay material en la obra que nadie ha decidido.

Acompaña la decisión con una frase de motivo cuando no sea evidente. «Descartado porque añadía una recomendación que no está en la entrevista» enseña algo a quien venga después sobre cómo se comporta la herramienta en esta tarea, y permite revisar la decisión si cambian las circunstancias.

### También lo humano

Un registro que solo anota a las máquinas cuenta una historia torcida. Incluye las intervenciones humanas que importan: quién escribió la primera versión, quién hizo la edición de fondo, quién verificó datos, quién aprobó. No hace falta anotar cada coma: el historial de versiones ya lo guarda.

Anota también las **decisiones de rechazar** cuando tengan peso. Que la herramienta propuso suprimir una advertencia de seguridad y la editora se negó es información útil: explica el texto final y alerta para la siguiente ocasión.

### Instrucciones que merecen guardarse bien

La instrucción es el campo que más se resume y el que más se echa de menos. «Le pedí que lo simplificara» no permite saber si se le dijo que conservara las advertencias, para qué lectores o con qué material. Cuando algo salió mal, esa diferencia separa un fallo de la herramienta de un encargo incompleto.

Guarda el texto íntegro, incluidas las indicaciones fijas que tengas configuradas en el producto, porque también condicionan la salida y suelen olvidarse. Si la conversación tuvo varios turnos, conserva la secuencia: el resultado final puede depender de una corrección hecha tres mensajes antes. Si usas la misma instrucción muchas veces, dale nombre y versión, por ejemplo `resumen-entrevista-v2`, y cítala en las entradas en lugar de copiarla. Cuando la cambies, crea una versión nueva y no edites la anterior: las entradas antiguas deben seguir apuntando a lo que realmente se pidió.

No esperes que repetir la misma instrucción devuelva el mismo resultado. Muchas herramientas varían entre ejecuciones y cambian con las actualizaciones. Por eso se guarda la salida y no solo la petición: la receta no reconstruye el plato.

### Varias personas en el mismo registro

Cuando intervienen autora, editora, traductora y corrector, el registro necesita reglas comunes o se convierte en cuatro cuadernos incompatibles. Acuerda un formato de identificador que no choque, por ejemplo con las iniciales de la etapa; un único lugar; las palabras que se usarán en el campo de decisión; y quién revisa que esté completo al cerrar cada etapa.

Cada persona anota lo suyo y responde de ello. Quien recibe el trabajo comprueba que las entradas de la etapa anterior existan antes de continuar, igual que comprobaría que recibió todos los capítulos. Ese control en el traspaso es mucho más eficaz que una revisión general al final, porque quien sabe qué ocurrió todavía está disponible y todavía lo recuerda.

A quienes colaboran desde fuera pídeles solo lo necesario y dáselo hecho: una hoja con tres o cuatro campos y un ejemplo relleno. El encargo dice qué se registra y cuándo se entrega. Si exiges a un ilustrador una ficha de veinte columnas, la rellenará de memoria el último día.

### Cambios que no pasan por una conversación

Muchas intervenciones ocurren sin pedir nada en una ventana de texto: el autocompletado, una función que reescribe la frase seleccionada, el relleno generativo en un editor de imágenes, la traducción automática del navegador desde la que alguien copió. No todas pueden anotarse una a una.

Haz al empezar un inventario de las funciones que el equipo tiene activas y decide para cada una: desactivada en este proyecto, permitida con una nota general o permitida con entrada. Para imágenes, conservar el archivo de capas suele mostrar qué se añadió. Revisa el inventario cuando una actualización incorpore funciones, porque pueden aparecer activadas sin que nadie las haya elegido.

### Versiones y enlaces

El registro apunta a archivos, y los archivos se mueven. Usa una estructura estable:

`proyecto/versiones/`, `proyecto/salidas/`, `proyecto/fuentes/` y el registro en la raíz. Nombra las salidas con el identificador de su entrada, por ejemplo `C3-007-salida.txt`. No renombres lo ya citado. Prefiere rutas relativas dentro del proyecto a direcciones de un servicio que puede cerrarse.

Una conversación que vive solo en la cuenta de una herramienta **no está guardada**: puede borrarse, cambiar el plan o desaparecer el servicio. Exporta o copia lo pertinente.

Un sistema de **control de versiones**, como Git, registra cada cambio confirmado con autoría, fecha y diferencia respecto al anterior, y permite volver atrás. Es muy útil con archivos de texto y menos cómodo con documentos de procesador. No es infalsificable: la historia puede reescribirse y la fecha depende del equipo. Si no quieres aprenderlo ahora, numera versiones y no sobrescribas.

Para demostrar que un archivo no ha cambiado puedes anotar su **suma de comprobación**, un número calculado a partir del contenido que varía si cambia un carácter. Demuestra identidad entre dos copias, no quién las hizo ni si dicen la verdad.

### Fuentes, permisos y aprobaciones

La procedencia no es solo quién tecleó. Para muchas preguntas, lo que importa es de dónde salió la información y con qué derecho está allí. Por eso el registro tiene dos listas pequeñas junto a las entradas.

La de **fuentes** asigna un identificador a cada documento, entrevista, imagen o base de datos: título, autor u origen, fecha, fecha de consulta y condiciones de uso. Las entradas y las comprobaciones la citan por su código. La de **permisos** anota para cada material ajeno quién autorizó, qué autorizó, hasta cuándo y dónde está el documento firmado, sin copiar en el registro los datos personales que contenga.

Las **aprobaciones** cierran el circuito: quién dio por buena cada versión y qué miró. «Aprobado por Lucía» vale menos que «aprobado por Lucía tras cotejar las citas del capítulo con las grabaciones; no revisó las cifras, que comprobó Mateo». La segunda dice qué se puede preguntar a cada uno.

### Marcas en los archivos y credenciales

En imágenes, audio y vídeo existe la posibilidad de que el propio archivo lleve información sobre su historia. La especificación **C2PA** define credenciales firmadas que pueden indicar cuándo y con qué herramientas se creó o editó un contenido, incluida la IA, de manera que las alteraciones se detecten. Su documentación advierte que eso no prueba que el contenido sea verdadero, que depende de quién firma y que la información puede faltar o perderse.

Si tus programas la generan, consérvala y anota en el registro que existe. No sustituye tu hoja: muchas herramientas no la escriben, algunos procesos la eliminan y en el texto corriente no suele haber nada equivalente.

### Comprobar que el registro está completo

Puedes revisar un registro sin fiarte de quien lo escribió, incluido tú. Compara dos versiones consecutivas con la función de comparar documentos y busca cada bloque añadido o reescrito. Para cada uno pregunta si hay una entrada o una explicación evidente. Los cambios menores de estilo no la necesitan; un párrafo nuevo con datos, sí.

Haz la prueba inversa con las salidas: toma dos o tres marcadas como descartadas y busca alguna de sus frases distintivas en el texto final. Si aparece, la decisión está mal anotada. Y toma una marcada como aceptada sin cambios y compara palabra por palabra.

No hace falta hacerlo con todo. Una muestra al cerrar cada capítulo basta para detectar hábitos, como anotar siempre «con cambios» aunque no se tocó nada, o dejar sin entrada lo que se hizo desde el teléfono. Cuando encuentres un desajuste, corrige con una nota fechada y, sobre todo, pregunta qué lo hizo fácil. Si la herramienta se usa en un dispositivo donde anotar es incómodo, la solución está ahí.

### De registro a declaración

Al cerrar la obra, agrupa las entradas por elemento y por tipo de intervención. De ahí salen la declaración para cada plataforma, con sus definiciones, la frase para los créditos y la respuesta a preguntas concretas.

Comprueba en las dos direcciones. Cada frase de la declaración debe apoyarse en entradas. Y cada entrada con efecto en la obra debe estar cubierta por la declaración o por una razón escrita para no incluirla, por ejemplo que las reglas del canal no piden declarar la asistencia.

No entregues el registro entero como declaración. Contiene nombres, notas internas y quizá material ajeno. Se comparte lo pertinente, con quien corresponde.

### El registro como prueba de aportación humana

En Copyright, procedencia y privacidad viste que, en algunos ordenamientos, proteger una obra hecha con ayuda de IA exige mostrar qué aportó una persona. Un registro que conserva tu texto de partida, la salida y la versión final permite ver esa aportación con ejemplos concretos: la estructura que decidiste, los párrafos que reescribiste, el material que seleccionaste y ordenaste. No convierte en protegible lo que la ley no proteja ni fija qué cantidad de cambio basta, pero transforma una afirmación general en algo que se puede examinar. Si esa cuestión importa en tu proyecto, conserva las versiones intermedias y no solo la primera y la última, porque el recorrido es parte de lo que se quiere mostrar.

### Qué no prueba un registro

Un registro muestra lo que alguien anotó. Puede estar incompleto, tener errores o haberse escrito para parecer bien. No demuestra por sí solo que no hubo usos fuera de él.

Gana fuerza cuando se escribe en el momento, cuando las entradas coinciden con las diferencias entre versiones, cuando no se reescriben sino que se corrigen añadiendo una nota, y cuando otra persona revisa de vez en cuando una muestra. Si detectas un hueco, anótalo como hueco: «entre estas fechas no registré; recuerdo tal cosa». Rellenar de memoria y presentarlo como si fuera del día destruye el valor de todo lo demás.

### Datos personales y vigilancia

El registro puede acumular lo que menos conviene duplicar: fragmentos de entrevistas, nombres, correcciones de una persona concreta. Aplica la minimización: enlaza en lugar de copiar, usa etiquetas para personas entrevistadas y guarda la correspondencia aparte. Protégelo con el nivel de la parte más sensible y decide cuánto se conserva.

Y aclara para qué sirve. Un registro creado para la obra no debería acabar midiendo cuántas veces alguien pide ayuda. Si las personas temen eso, registrarán menos.

### Cuánto tiempo y en qué formato guardarlo

Un registro que no se puede abrir dentro de cinco años no sirve para la reclamación que llegue dentro de cinco años. Prefiere formatos sencillos y abiertos, como texto plano, tablas exportables y PDF para las copias cerradas. Si usas una aplicación especializada, comprueba antes que puedes sacar todo, con los enlaces y las fechas.

Al terminar la obra, congela una copia: registro, versión final, salidas y fuentes, con sus sumas de comprobación si quieres poder demostrar después que no se tocaron. Anota hasta cuándo se conserva y quién decide su destrucción. El plazo depende de tus contratos, de las reglas del canal y de la ley aplicable, y los datos personales que haya dentro no deben vivir más de lo justificado solo porque el resto del expediente lo haga.

Piensa también en la retirada de permisos. Si una persona entrevistada pide después que no se use su testimonio, o vence la licencia de una imagen, la lista de fuentes y la de permisos te dicen en qué pasajes, archivos y materiales de difusión aparece. Qué obligación tienes al recibir esa petición depende de lo pactado y de la ley aplicable, pero en cualquier caso necesitas saber dónde está antes de poder responder. Anota la solicitud, la consulta que hiciste y lo que se cambió, con la misma fecha y el mismo formato que cualquier otra entrada.

Lo mismo ocurre con una reedición o una adaptación a otro formato. Antes de reutilizar un pasaje, una imagen o una traducción, la lista de permisos permite comprobar si la autorización cubría ese nuevo uso o solo la primera publicación. Si el documento no lo aclara, se anota como duda pendiente y se consulta antes de producir, no cuando el archivo ya está en la imprenta y cambiar una sola página cuesta tiempo, dinero y explicaciones a todos.

### Sostener el hábito

![Ciclo de cuatro pasos para mantener el registro al día: guardar la versión, pedir o trabajar, anotar en el momento y cerrar la sesión revisando lo pendiente](../../../assets/diagramas/clases/32-25-3.svg)

El ciclo coloca la anotación inmediatamente después del trabajo y añade un cierre de sesión. Sostiene que el registro fracasa por aplazamiento, no por dificultad. No funciona si la plantilla es tan larga que anotar lleva más que la tarea: entonces hay que acortarla o subir el umbral de lo que exige entrada completa.

Tres trucos ayudan: tener la hoja abierta mientras trabajas, con los campos repetidos ya rellenos; guardar la salida antes de empezar a editarla; y revisar al final del día si las diferencias de versión tienen explicación.

## Ejemplo guiado

Todo es ficticio.

**Antes.** La nota de Daniel: «Capítulo 3: IA para esquema y algo de redacción».

**Después.** Primera página del registro: obra, capítulo, responsable, carpetas, regla de detalle (nota breve para consultas; entrada completa para todo lo que toque el texto; expediente para citas y datos sobre menores).

Entradas:

| Id | Para qué | Revisión | Decisión |
| --- | --- | --- | --- |
| C3-001 | Proponer un esquema a partir de mis objetivos | Comparado con mi índice previo | Tomo el orden de dos apartados |
| C3-002 | Resumir notas de la entrevista con la maestra (anonimizadas) | Cotejado frase por frase con la grabación | Corregido; no se cita desde el resumen |
| C3-003 | Simplificar dos párrafos sobre riego | Comprobado sentido; consultada fuente de horticultura | Uno aceptado con cambios; otro descartado |

Detalle de C3-002: instrucción en `salidas/C3-002-instruccion.txt`; salida en `salidas/C3-002-salida.txt`; al cotejar, el resumen atribuye a la maestra «los niños cuidan el huerto a diario» y la grabación dice «cuando les toca, por turnos». Corregido en `versiones/cap3-v4`.

Cuando la maestra pregunta por la frase entrecomillada, Daniel busca en el texto final, sigue la versión, encuentra que la cita procede de la grabación, minuto anotado, y no del resumen. Puede responder y enviarle el fragmento.

A la tienda, según sus definiciones vigentes consultadas ese día, contesta a partir de C3-001 a C3-003: el párrafo aceptado con cambios fue reescrito por la herramienta a partir de un texto propio. Cómo lo clasifica esa tienda lo decide leyendo su política, y anota la decisión.

Al revisar, Lucía nota un hueco: la versión cinco tiene un párrafo nuevo sin entrada. Daniel lo escribió él, en el tren, sin herramienta. Añaden una nota con la fecha de hoy que dice exactamente eso, sin fingir que se anotó entonces.

### Segundo caso: una fuente que cae

Ya publicado otro libro de la misma colección, inventado, el equipo descubre que un documento municipal usado para escribir sobre compostaje fue retirado porque contenía una cantidad equivocada. Hay que saber dónde llegó esa cifra.

Jorge busca en el registro el identificador de la fuente. Aparece en tres entradas: un resumen que sirvió de base al capítulo cuatro, una tabla reformateada con una herramienta y un texto de contracubierta. Dos de las tres incluyen la cantidad. La tercera no. Sin el registro habría tenido que releer el libro buscando cifras sin saber cuáles venían de allí.

Corrigen los archivos digitales, preparan la fe de erratas del impreso y anotan la intervención como una entrada más, con la fuente nueva que la respalda. Y descubren una mejora: en varias entradas el campo de material decía «documento del ayuntamiento» sin fecha ni versión. Desde entonces cada fuente tiene su propio identificador y una ficha con título, origen, fecha de consulta y copia cuando la licencia lo permite.

El caso enseña que el registro no solo mira al pasado para declarar. Es un índice de dependencias: dice qué partes de la obra se apoyan en qué, y por lo tanto qué se tambalea cuando algo de abajo falla.

## Práctica

**Materiales.** Un capítulo o texto de entre mil quinientas y tres mil palabras en el que vayas a trabajar. Una hoja de cálculo o un archivo de texto. La plantilla de declaración de uso de IA del repositorio. Si no usas herramientas, registra intervenciones de otras personas o correctores automáticos.

**Paso 1 (15 minutos).** Escribe las cinco preguntas que podrían hacerte sobre ese texto.

**Paso 2 (20 minutos).** Diseña la plantilla y la regla de detalle en `registro-procedencia.md`. Elimina campos que no respondan ninguna pregunta.

**Paso 3 (10 minutos).** Crea las carpetas y guarda la versión de partida.

**Paso 4 (60 minutos).** Trabaja en el texto con al menos cuatro intervenciones, anotando cada una en el momento.

**Paso 5 (20 minutos).** Redacta la declaración a partir del registro y comprueba las dos direcciones.

**Paso 6 (20 minutos).** Pide a alguien, o hazlo al día siguiente, que responda tres de tus preguntas usando solo el registro. Corrige lo que no se pueda contestar.

**Entregables:** `registro-procedencia.md`, las carpetas de versiones y salidas, y `declaracion.md`.

## Ejercicios

**1. Completa la entrada.** «Traduje un párrafo con una herramienta.» Añade lo que falta.
*Criterio de aceptación:* todos los campos, con «no consta» donde no se sepa.

**2. Elige el nivel.** Buscar un sinónimo; reescribir una advertencia de seguridad; generar una imagen de cubierta.
*Criterio de aceptación:* nota, expediente y entrada o expediente, con razón. *Pista:* consecuencia si sale mal.

**3. Hueco honrado.** Faltan dos semanas de registro. Redacta la nota.
*Criterio de aceptación:* fechada hoy, distingue recuerdo de dato y no inventa detalles.

**4. Enlaces rotos.** Propón cómo evitar que las salidas dependan de una cuenta externa.
*Criterio de aceptación:* copia local, nombres por identificador y rutas relativas.

**5. Declaración fiel.** A partir de las tres entradas del ejemplo, escribe dos frases para los créditos.
*Criterio de aceptación:* concretas, sin exagerar ni ocultar. *Solución comentada:* por ejemplo, que se usó una herramienta para ordenar el esquema, resumir notas propias cotejadas y simplificar un párrafo revisado por el autor.

**6. Minimiza.** Revisa una entrada que copia una entrevista completa.
*Criterio de aceptación:* sustituye por referencia, etiqueta y ubicación.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Registro reconstruido al final | Se deja para después | Anotar en el momento y cerrar sesiones |
| Hay instrucción y no decisión | Se piensa en la herramienta, no en la obra | Campo de decisión obligatorio |
| Salidas perdidas | Vivían en la cuenta del servicio | Copiarlas al proyecto |
| Nadie encuentra nada | Sin identificadores ni estructura | Códigos y carpetas estables |
| Se abandona a la semana | Plantilla excesiva | Niveles de detalle |
| El registro duplica datos sensibles | Se pega todo | Enlazar y etiquetar |

El más frecuente es el primero. El que más daño hace a la credibilidad es presentar lo reconstruido como anotado en su día: basta una incoherencia para que nadie confíe en el resto.

## Autoevaluación

**1. ¿En qué se diferencian registro y declaración?**

<details><summary>Respuesta</summary>

El registro es la historia detallada; la declaración, un resumen para un destinatario, que debe apoyarse en ella.

</details>

**2. ¿Por qué guardar la salida sin retocar?**

<details><summary>Respuesta</summary>

Porque es la evidencia de lo que se recibió; editada ya no permite comparar.

</details>

**3. ¿Qué escribes si no sabes qué versión del modelo usaste?**

<details><summary>Respuesta</summary>

«No consta», con el producto, el plan si se conoce y la fecha.

</details>

**4. ¿Cuándo anotas algo rechazado?**

<details><summary>Respuesta</summary>

Cuando la decisión explica el texto o advierte de un riesgo.

</details>

**5. ¿Qué demuestra una suma de comprobación?**

<details><summary>Respuesta</summary>

Que dos copias son idénticas. No quién las creó ni si son veraces.

</details>

**6. ¿Qué límite tiene C2PA según su documentación?**

<details><summary>Respuesta</summary>

No prueba la veracidad, depende de la confianza en quien firma y puede faltar o perderse.

</details>

**7. ¿Cómo corriges una entrada errónea?**

<details><summary>Respuesta</summary>

Añadiendo una nota fechada, sin borrar lo anterior.

</details>

**8. ¿Qué haces si anotar tarda más que la tarea?**

<details><summary>Respuesta</summary>

Simplificar campos o ajustar el nivel de detalle al riesgo.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Procedencia | provenance | Historia documentada de creación y cambios |
| Registro | log | Conjunto de entradas fechadas |
| Entrada | log entry | Anotación de una intervención |
| Identificador | identifier | Código único para citar algo |
| Versión | version | Estado conservado de un archivo |
| Control de versiones | version control | Sistema que guarda la historia de cambios |
| Suma de comprobación | checksum or hash | Número derivado del contenido de un archivo |
| Credencial de contenido | content credential | Historia firmada asociada a un archivo |
| Trazabilidad | traceability | Posibilidad de seguir algo hasta su origen |
| Declaración de uso | use statement | Resumen de qué herramientas se usaron y cómo |

## Evidencia y criterio de aceptación

El artefacto es `registro-procedencia.md` con sus archivos. Verifica que:

- cada entrada tiene identificador, fecha, persona, herramienta, propósito, salida, revisión y decisión;
- los enlaces a versiones y salidas funcionan;
- la regla de detalle está escrita;
- hay intervenciones humanas y automáticas;
- los huecos aparecen declarados;
- la declaración se rastrea a entradas;
- no se duplican datos sensibles.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Notas vagas, sin versiones ni decisiones |
| Suficiente | Entradas completas, archivos enlazados y declaración coherente |
| Sólido | Además otra persona responde preguntas solo con el registro, y hay niveles, minimización y huecos honrados |

## Límites

Un registro impecable puede acompañar un libro malo. Documentar que una cifra se aceptó sin comprobar no la corrige, y una casilla de revisión marcada no dice con qué atención se miró. El registro hace visibles las decisiones; juzgarlas sigue siendo trabajo de alguien que lea, contraste y esté dispuesto a devolver un capítulo.

Cuidado también con la sensación de exactitud que da una tabla ordenada. Quien la consulte tenderá a creer que lo que no aparece no ocurrió. Escribe en la primera página qué se registra, qué se decidió no registrar y desde cuándo, para que los silencios se puedan interpretar. Un alcance declarado convierte una ausencia en información; sin él, es solo una duda más.

El registro no garantiza calidad, legalidad ni autoría. No es un sello ni una certificación, y su valor probatorio depende de la ley aplicable y del caso; no es asesoría legal.

No hay un formato obligatorio universal. Contratos, plataformas, premios o instituciones pueden pedir datos propios; adapta los campos y verifica la vigencia de sus reglas.

Las herramientas integradas pueden intervenir sin que quede rastro visible, por ejemplo con sugerencias al escribir. Decide cómo tratarlas y dilo en la primera página.

Por accesibilidad, usa tablas con encabezados, estados en palabras y una plantilla que pueda rellenarse con teclado.

### Preguntas frecuentes

**¿Sirve la función de historial del procesador de textos?** Es muy útil como respaldo. No dice qué herramienta se usó ni qué se comprobó; complétala.

**¿Debo registrar el corrector ortográfico?** Normalmente basta mencionarlo una vez en la primera página, con la advertencia de que sus propuestas las acepta o rechaza quien escribe. Si ese corrector incorpora funciones que reescriben frases enteras, trátalas aparte según la regla de detalle.

**¿Vale la pena registrar si nadie me lo pide?** Sí, al menos en forma breve. El momento en que te lo pidan llegará después de que hayas olvidado, y entonces ya no podrás crearlo. Además, releerlo al terminar un proyecto muestra qué peticiones ahorraron tiempo, cuáles produjeron trabajo extra y dónde aparecieron errores, que es información útil para decidir cómo trabajar la próxima vez.

**¿Puede la herramienta redactar mi registro?** Puede ayudar a ordenar anotaciones, pero el registro debe apoyarse en archivos reales. Un resumen escrito por un modelo sobre lo que «hicisteis» puede añadir u omitir cosas con la misma soltura que en cualquier otro texto. Comprueba contra las salidas guardadas.

**¿Quién custodia el registro?** La persona responsable de la obra, con copia donde el contrato lo diga y con plazo de conservación.

## Fuentes

- C2PA, *Content Credentials Explainer*, versión 2.2. Qué respalda: qué registra una credencial de procedencia, la detección de alteraciones y sus límites (oficial, consultada el 2026-12-26).
- Amazon Kindle Direct Publishing, «Content Guidelines». Qué respalda: un ejemplo de obligación que requiere saber qué se generó y qué se asistió (oficial, consultada el 2026-12-26).
- W3C, *PROV-Overview*, familia de documentos sobre procedencia. Qué respalda: el modelo de entidades, actividades y agentes para describir procedencia (sugerida, no consultada en esta versión).
- Scott Chacon y Ben Straub, *Pro Git*, Apress. Qué respalda: el funcionamiento del control de versiones (sugerida, no consultada en esta versión).
- Plantilla de declaración de uso de IA del repositorio de este programa. Qué respalda: la estructura de la declaración (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Este registro es la base de Auditoría de obra asistida, alimenta Políticas de plataformas sobre IA y ofrece la alternativa a los detectores. Encaja en los pasos de Pipeline multiagente + humano y se protege según Seguridad y confidencialidad de manuscritos.

Tienes ya todas las piezas. La última clase, Proyecto humano+IA auditable, te pide usarlas juntas sobre una obra breve: planificar, producir, verificar, declarar, evaluar y someterlo todo a una auditoría que otra persona pueda seguir.

---

<div align="center">

**[← Clase 32.24](../../32/24/README.md) · [📘 Bloque 32](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 32.26 →](../../32/26/README.md)**

[⏮ Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [Bloque 33 ⏭](../../../partes/33-investigacion-y-documentacion.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
