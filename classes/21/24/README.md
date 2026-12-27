<div align="center">

# 📗 Clase 21.24 — Calendario de producción

**Bloque 21 · Editorial tradicional y cargos · clase 24 de 28**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 21.23](../../21/23/README.md) · [📘 Bloque 21](../../../partes/21-editorial-tradicional-y-cargos.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 21.25 →](../../21/25/README.md)**

[⏮ Bloque 20](../../../partes/20-construccion-integral-de-un-libro.md) · [Bloque 22 ⏭](../../../partes/22-autor-profesional-y-negocio.md)

</div>

---

**Roles que más usan esta parte:** [Editor/a de adquisiciones](../../../roles/editor-adquisiciones.md) · [Lector/a editorial y dictaminador/a](../../../roles/lector-editorial-dictaminador.md) · [Editor/a de colección o serie](../../../roles/editor-coleccion.md) · [Editor/a de revista y publicaciones seriadas](../../../roles/editor-revista.md) · [Gerente / director/a editorial](../../../roles/gerente-editorial.md) · [Publisher y fundador/a de microeditorial](../../../roles/publisher-microeditor.md)

## Antes de empezar

En Editor de producción y gestor de proyectos viste quién coordina que un libro llegue a tiempo, y en Catálogo: planificación y rotación decidiste en qué temporada sale cada uno. Ahora vas a convertir una fecha en una lista de pasos con día, responsable y margen.

El caso conductor es ficticio. La editorial Sal Gruesa quiere publicar un ensayo sobre la memoria de las salinas, *La cosecha blanca*, el 15 de octubre, coincidiendo con unas jornadas locales. Hoy es 1 de mayo. La autora, Irati Zubeldia, dice que le faltan «dos capítulos cortos». La responsable de producción, Celia Ramos, tiene que responder antes del viernes si la fecha es posible.

Vas a producir `calendario-produccion.csv` y `calendario-comentado.md`: un calendario retroactivo de un título con hitos, responsables y márgenes. Los plazos de esta clase son de ejemplo. Los reales salen de preguntar a quienes harán el trabajo, y ese es parte del aprendizaje.

Te bastan una hoja de cálculo y un calendario con los festivos de tu lugar. No hace falta ningún programa de gestión de proyectos: las ideas son las mismas y es mejor entenderlas sin que una herramienta las esconda.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Listar las etapas que llevan un libro de la aceptación a la librería y sus dependencias.
2. Construir un calendario hacia atrás desde una fecha de salida.
3. Distinguir días de trabajo, tiempo de espera y margen.
4. Identificar la cadena de tareas que determina la fecha final.
5. Responder a un retraso con opciones concretas y sus costes.
6. Comunicar el calendario de modo que cada persona sepa qué se espera de ella.

## Por qué importa

Casi todos los libros pueden hacerse deprisa. Lo que no se puede es hacerlos deprisa sin pagar en otro lado: en erratas, en una cubierta aprobada a ciegas, en horas extra, en un envío urgente o en un lanzamiento sin libros. El calendario sirve para saber antes qué se está pagando.

El daño de un plan optimista recae de forma desigual. Los primeros eslabones, escritura y edición, suelen alargarse; los últimos, corrección de pruebas y revisión de archivos, absorben el retraso encogiéndose. Justo las etapas que detectan errores son las que se sacrifican. Planificar es en parte protegerlas.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Hito | Momento verificable con una entrega | Permite saber si se avanza |
| Dependencia | Una tarea espera a otra | Explica cómo se propaga un retraso |
| Margen | Tiempo sin asignar antes de un compromiso | Absorbe lo que no se previó |
| Cálculo hacia atrás | Restar desde la fecha de salida | Revela pronto si el plan cabe |
| Responsable | Una persona por hito | Evita que todos esperen a alguien |
| Control | Revisión periódica con decisión | Convierte la lista en gestión |

## La idea, paso a paso

### Las etapas

Un recorrido habitual, que cada casa adapta, es este: entrega del original, edición de contenido, revisión de la autora, corrección de estilo, maqueta, primeras pruebas, corrección ortotipográfica, correcciones en maqueta, segundas pruebas, archivo final, prueba de impresión, impresión y acabado, transporte al almacén, distribución a librerías y lanzamiento.

En paralelo corren otras líneas: cubierta, desde el encargo hasta el archivo con el lomo definitivo; metadatos, que hay que enviar mucho antes de que exista el libro; comunicación; permisos de imágenes y citas; versiones digitales y accesibles. Un calendario que solo sigue el texto descubre tarde que falta un permiso o que la cubierta no tiene ancho de lomo porque nadie fijó el papel.

El lomo es un buen ejemplo de dependencia escondida. Su ancho depende del número de páginas y del papel. El número de páginas se sabe cuando la maqueta está avanzada. Si la cubierta se quiere cerrar antes, se cierra con un ancho provisional que alguien debe recordar actualizar.

### Tarea, duración y espera

Conviene separar tres cosas. El **trabajo** son las horas que alguien dedica. La **duración** son los días que pasan de principio a fin. La **espera** es el tiempo en que el libro está parado aguardando turno o respuesta.

La corrección de un manuscrito puede requerir treinta horas de trabajo y durar tres semanas, porque la correctora lo alterna con otros. La impresión puede tardar tres semanas de las cuales las máquinas trabajan un día. Cuando alguien dice «eso son dos tardes», pregunta cuándo serán esas dos tardes.

Las revisiones de autor son la espera más imprevisible. Fija con la persona autora, con fecha y antelación, las ventanas en que recibirá y devolverá material. Pregunta por viajes, exámenes, partos, mudanzas. No es una intromisión: es planificar con la vida real.

### Dependencias

Una **dependencia** existe cuando una tarea no puede empezar, o terminar, hasta que otra lo haga. La maqueta necesita el texto corregido; el índice analítico, las páginas definitivas; el archivo de cubierta, el lomo; la distribución, el libro impreso.

No todo depende de todo. El briefing de cubierta puede hacerse mientras se corrige. La campaña puede prepararse con capítulos sin corregir, si se avisa de que son provisionales. Buscar qué puede ir en **paralelo** acorta el plazo sin quitar calidad a ninguna tarea, siempre que no sea la misma persona la que tenga que hacer las dos cosas a la vez.

La cadena de tareas dependientes más larga determina la fecha más temprana posible. Se llama con frecuencia **ruta crítica**. Un día de retraso en ella es un día de retraso en el final, salvo que haya margen. Un retraso fuera de ella puede no notarse, hasta que consume su holgura y pasa a ser crítico.

### Calcular hacia atrás

![Secuencia de seis hitos ordenados hacia atrás, desde el libro en librerías hasta el cierre del texto entregado por el autor](../../../assets/diagramas/clases/21-24-1.svg)

La secuencia se lee de arriba abajo como un viaje al pasado: primero se pregunta cuándo debe estar el libro en la tienda, luego cuándo debe salir del almacén, y así hasta la fecha en que el texto tiene que estar cerrado. Es una sola línea y deja fuera las tareas paralelas, que se cuelgan después de ella como ramas.

El método tiene cuatro pasos. Fija la fecha de salida y pregunta qué tan fija es. Anota la duración de cada etapa, obtenida de quien la hará. Resta desde el final, contando días hábiles o semanas completas y saltando festivos y cierres. Compara la fecha que resulta para la primera tarea con hoy.

![Comparación entre sumar plazos desde hoy hacia adelante y restar plazos desde la fecha de salida hacia atrás](../../../assets/diagramas/clases/21-24-2.svg)

La diferencia entre las dos formas no es de aritmética, sino de qué deja ver. Hacia adelante se obtiene una fecha final que parece un resultado; hacia atrás se obtienen fechas límite que exigen un sí o un no de cada persona. Aun así, el cálculo hacia atrás puede engañar si las duraciones son deseos.

### Estimar una duración

Una estimación es una predicción, y mejora cuando se apoya en algo. La primera fuente es el historial: cuánto tardó la última vez un libro parecido. La segunda es la persona que hará la tarea, a quien conviene preguntar con datos, como la extensión, el número de imágenes o el estado del original, y no con un «¿cuánto tardarías en corregir un libro?». La tercera es una muestra: corregir diez páginas reales y extrapolar.

Una técnica sencilla es pedir tres cifras: si todo va bien, lo más probable y si las cosas se complican. No hace falta aplicar ninguna fórmula para sacarle partido. La distancia entre la primera y la tercera dice cuánta incertidumbre hay. Una maqueta de novela puede tener poca; la de un libro con doscientas tablas, mucha, y ahí es donde el margen tiene que estar.

Desconfía de la estimación dada a alguien que ya dijo qué respuesta quiere oír. «Necesitamos que sean dos semanas, ¿puedes?» casi siempre recibe un sí. Pregunta primero cuánto, y después negocia. Y anota cada cifra con su origen: «confirmado por la imprenta el 3 de mayo» pesa distinto que «supuesto».

### Del número de días a la fecha

Restar semanas parece trivial hasta que se hace en el calendario real. Decide si cuentas **días naturales** o **días hábiles** y escríbelo. Diez días hábiles son dos semanas si no hay festivos y algo más si los hay. Los festivos cambian por país, región y localidad, y quien imprime o traduce en otro lugar tiene los suyos.

Fija también cuándo se entrega dentro del día. Un archivo que llega un viernes a las once de la noche no empieza a trabajarse hasta el lunes. Para hitos críticos conviene escribir «antes de las doce», y evitar que venzan justo antes de un puente o de unas vacaciones.

En la hoja de cálculo, las funciones que suman o restan días laborables ahorran errores, siempre que la lista de festivos esté cargada. Aun así, revisa a ojo los hitos importantes sobre un calendario: un error de fórmula se ve mal entre números y muy bien entre casillas.

### El margen

El **margen** u holgura es tiempo previsto sin tarea asignada. No es pereza ni relleno: es el reconocimiento de que las estimaciones fallan. Puede repartirse en pequeñas reservas después de cada etapa o concentrarse antes del compromiso externo, como la entrega a imprenta.

Repartido en muchas etapas tiende a gastarse: quien sabe que tiene tres días de sobra suele usarlos. Concentrado y visible, con una persona que autorice su uso, se conserva mejor. Ninguna de las dos fórmulas es obligatoria. Lo importante es que el margen se vea y que se anote quién lo consumió y por qué.

No escondas margen mintiendo sobre la fecha límite. Si le dices a la autora que entregue el día 1 cuando necesitas el 20, lo descubrirá, y la próxima vez no creerá ninguna fecha. Puedes decir: «la fecha es el 1; tenemos una semana de reserva que no queremos usar».

### Los plazos externos

Algunas fechas no las decide la editorial. La imprenta tiene su cola y puede haber temporadas de saturación. El papel puede no estar disponible. El distribuidor pide la información de las novedades con antelación y tiene fechas de recepción. Las librerías hacen pedidos antes de que el libro exista. Las bibliotecas o las ayudas pueden tener convocatorias cerradas.

Pregunta esos plazos cada vez, porque cambian. Pide a la imprenta que confirme por escrito el plazo, desde qué hecho se cuenta, por ejemplo la aprobación de la prueba, y qué ocurre si el archivo llega tarde. «Tres semanas» desde el archivo no es lo mismo que desde la prueba aprobada.

El **identificador** y los metadatos también tienen su momento: la ficha se envía antes de que el libro exista, con datos que luego deben actualizarse si cambian precio, fecha o título.

### Quién hace y quién decide

Cada hito tiene una sola persona responsable de que ocurra, aunque trabajen varias. «Diseño y edición» como responsables de la cubierta significa que ambos pueden suponer que el otro avisará a la imprenta. Escribe un nombre.

Define además qué cuenta como hecho. «Pruebas revisadas» puede querer decir leídas, o leídas, anotadas y devueltas en el archivo acordado. Un hito verificable tiene una entrega: un archivo con nombre, un correo de aprobación, una orden firmada.

Anota quién puede aprobar cada cosa. Si la cubierta requiere el visto bueno de la dirección y la dirección está de viaje en esas fechas, el calendario debe saberlo. Las aprobaciones sin plazo son una de las esperas más largas y menos visibles.

### Calidad que no se comprime sin avisar

Hay etapas que se pueden acortar con más recursos y otras que no. Dos correctoras pueden repartirse un volumen grande, con un coste de coordinación y el riesgo de criterios distintos. La impresión urgente puede ser posible pagando más. La lectura de pruebas por alguien que no ha visto el texto necesita tiempo de atención, y leer el doble de rápido no encuentra los mismos errores.

Cuando se decide comprimir, se dice qué se pierde. «Saldrá a tiempo con una sola lectura de pruebas; el riesgo de erratas es mayor y lo asumimos» es una decisión. Quitar la segunda lectura sin decirlo es una sorpresa aplazada.

La accesibilidad merece mención propia. Las descripciones de imágenes, la estructura del archivo digital y su verificación llevan tiempo. Si no tienen fila en el calendario, se harán mal o no se harán.

### Lo que las pruebas necesitan

Las pruebas merecen un cálculo propio porque es donde más se recorta. Entre que la maqueta sale y vuelve corregida pasan varias manos: quien corrige, la autora, quien edita para reunir las dos listas de cambios, quien maqueta para introducirlos y alguien que verifica que entraron y que no movieron nada. Si el plan pone «pruebas: una semana», pregunta cuál de esos pasos se ha olvidado.

Decide de antemano quién reúne las correcciones. Dos archivos anotados en paralelo, introducidos por separado, producen contradicciones que nadie ve. Un único documento, con cada cambio y su estado, permite comprobar al final. Y fija qué tipo de cambios se admiten en cada vuelta: en la primera, errores y ajustes razonables; en la segunda, solo errores. Sin esa regla, la segunda vuelta vuelve a ser la primera y el calendario no converge.

### Controlar y corregir

![Ciclo de cuatro momentos que consiste en comprobar hitos, medir el desvío, decidir una respuesta y comunicarla](../../../assets/diagramas/clases/21-24-3.svg)

El ciclo es breve a propósito: quince minutos a la semana con la hoja abierta suelen bastar para un título. La clave está en «comprobar»: preguntar por una entrega concreta y no por una sensación de avance. El esquema no sustituye el aviso inmediato cuando algo grave ocurre entre dos revisiones.

Ante un desvío hay cuatro respuestas, de menor a mayor coste habitual. **Absorber** con el margen. **Comprimir** o solapar tareas, asumiendo riesgo o pago extra. **Recortar alcance**, por ejemplo dejar un anexo para la web. **Mover la fecha** y reorganizar lo que dependía de ella. Cuál es más barata depende del caso; a veces mover la fecha pronto cuesta menos que todo lo demás.

Conserva la versión original del calendario junto a la actual. La comparación enseña dónde se estimó mal y mejora el siguiente plan. Sin ella, cada retraso parece mala suerte.

### Varios libros a la vez

Un calendario por título no muestra que la maquetadora tiene tres primeras pruebas la misma semana. Hace falta además una vista por persona. Sumar las filas de todos los libros por responsable y por semana revela los choques con meses de antelación y permite mover lo que menos cueste.

Las herramientas de gestión ayudan a verlo, pero no estiman por ti. Una hoja bien cuidada supera a un programa sofisticado que nadie actualiza.

### Cada persona necesita su vista

El calendario completo tiene cincuenta filas y casi nadie necesita todas. A la autora le interesan sus entregas y las ventanas en que recibirá material; a comunicación, cuándo habrá un texto citable, una cubierta aprobada y ejemplares; a la dirección, el estado general y los riesgos. Prepara extractos del mismo documento, sin copiar fechas a mano, para que no nazcan versiones distintas.

Un mensaje útil a la autora no es una tabla pegada. Dice: recibirás las pruebas el lunes 6; tienes diez días; devuélvelas anotadas en el mismo archivo; los cambios de texto largos ya no caben y hay que consultarlos; si no puedes en esas fechas, avísame esta semana. Con eso sabe qué hacer, cuándo y qué pasa si no puede.

Al comunicar un cambio, di las tres cosas que cambian para quien lee y no todo lo que cambió. Y pide confirmación cuando la nueva fecha le afecte. El silencio no es un sí.

### Lo digital, el audio y lo accesible

Si el libro sale en varios formatos, cada uno tiene su cadena. El archivo digital suele partir del texto final, y si se genera antes de incorporar las últimas correcciones habrá dos versiones del libro. Anota como dependencia «texto congelado». El audio pide reparto de voz, grabación, escucha y correcciones; rara vez cabe en las mismas semanas si nadie lo previó.

La accesibilidad empieza en la edición: títulos bien jerarquizados, descripciones de imágenes redactadas por quien conoce el contenido, tablas simples. Dejarlo para después obliga a rehacer. Incluye una tarea de verificación del archivo digital con un responsable, no solo una de generación. Las exigencias legales sobre accesibilidad varían según el mercado y conviene comprobar cuáles se aplican.

### El calendario de una reimpresión

No todo libro nuevo necesita un calendario largo, y una reimpresión tampoco es un botón. Hay que revisar las erratas anotadas, decidir si se corrigen, actualizar créditos, comprobar que los archivos siguen abriendo, confirmar el papel y el precio y pedir plazo a la imprenta. Si cambia el número de páginas, cambia el lomo.

Calcula hacia atrás desde la fecha en que se prevé agotar las existencias, no desde el día en que ya no quedan. Es la misma lógica con menos filas. Una corrección introducida deprisa en una reimpresión puede descuadrar una página, de modo que incluso un cambio de una línea pide que alguien mire las páginas afectadas y las siguientes.

### Riesgos que se ven venir

Antes de dar el calendario por cerrado, dedica diez minutos a preguntar qué podría torcerlo. Una autora con un solo ordenador, una correctora sin suplente, un proveedor nuevo, un permiso sin respuesta, una cubierta que depende de una fotografía que aún no existe. Para cada riesgo anota la señal que avisaría y la respuesta prevista. Cuatro líneas bastan. No elimina los problemas, pero hace que, cuando lleguen, ya se haya pensado en ellos con calma.

Revisa esa lista en los controles semanales y borra lo que ya no pueda ocurrir. Una lista de riesgos que nunca cambia suele ser una lista que nadie mira.

### Aprender del cierre

Cuando el libro sale, dedica media hora a comparar el calendario original con lo ocurrido. Para cada desvío grande, anota qué pasó, cuándo se supo y qué se hizo. No busques culpables: busca patrones. Si las revisiones de autor siempre tardan el doble, la estimación está mal, no los autores. Si la cubierta siempre espera una aprobación, falta una fecha de aprobación en el plan.

Convierte cada hallazgo en un cambio concreto de la plantilla: una fila nueva, una duración corregida, una pregunta que hacer al aceptar un libro. Una plantilla que mejora con cada título acumula la memoria que las personas, con el tiempo, pierden o se llevan consigo.

### Cuando la fecha no es la tuya

Algunas fechas de salida las pide alguien de fuera: una institución que financia, una exposición, un curso, un aniversario. Antes de aceptarlas, separa tres cosas. Qué se necesita de verdad ese día, que a menudo son unos ejemplares para un acto y no la distribución completa. Quién asume el coste de correr. Y qué ocurre si no se llega.

A veces la solución es separar fechas: una pequeña tirada anticipada para el acto y la salida general semanas después, con el coste de dos pedidos a imprenta. Otras veces es un adelanto digital. Y algunas veces la respuesta honrada es que no. Aceptar en silencio una fecha inviable no la vuelve viable; solo traslada la conversación al momento en que es más cara.

Deja por escrito lo que se haya comprometido y con qué condiciones: «podemos entregar cien ejemplares el día 10 si recibimos el texto aprobado antes del día 1 del mes anterior». La condición protege a ambas partes, porque deja claro que el plazo depende también de quien lo pide.

### Aprobaciones y puertas de paso

Entre una etapa y la siguiente conviene una puerta: un momento breve en que alguien con autoridad dice «pasa» o «no pasa». Antes de maquetar, el texto está cerrado y la lista de imágenes completa. Antes de enviar a imprenta, las pruebas están firmadas, la cubierta tiene el lomo correcto, el identificador y el precio coinciden con la ficha y alguien revisó el archivo que realmente se manda.

Las puertas cuestan minutos y evitan errores que cuestan una tirada. Su riesgo es convertirse en ceremonia: una casilla que se marca sin mirar. Para que sirvan, cada una tiene pocas preguntas, verificables, y una sola persona que responde. Si la respuesta es no, el calendario muestra de inmediato qué se mueve.

## Ejemplo guiado

### La respuesta de Celia

Todos los datos son inventados. Fecha deseada en librerías: 15 de octubre. Celia pregunta a cada eslabón y obtiene: distribución, dos semanas desde la recepción en almacén; transporte, unos días, incluidos en esas dos semanas; impresión, tres semanas desde la prueba aprobada; prueba de impresión, una semana; correcciones finales y segundas pruebas, dos semanas; primeras pruebas y su revisión, tres; maqueta, dos; corrección de estilo, tres; revisión de la autora de esa corrección, dos; edición de contenido y cambios, cuatro.

Resta desde el 15 de octubre. El libro debe estar en almacén hacia el 1 de octubre. La prueba de impresión debe aprobarse hacia el 10 de septiembre y el archivo entregarse hacia el 3. Las correcciones finales empiezan hacia el 20 de agosto; las primeras pruebas, hacia el 30 de julio; la maqueta, hacia el 16 de julio; la revisión de la autora, hacia el 2 de julio; la corrección, hacia el 11 de junio; la edición de contenido, hacia el 14 de mayo.

Hoy es 1 de mayo. En principio quedan menos de dos semanas para que los «dos capítulos cortos» estén entregados, y el cálculo no tiene margen ni ha mirado agosto. Celia pregunta y averigua que la correctora no trabaja la primera quincena de agosto y que hay además otros cierres que afectan a las pruebas y a la imprenta. En total se pierden unas dos semanas: el texto tendría que haber estado completo hacia el 30 de abril, es decir, ayer. El plan, tal como está, no cabe.

### Las opciones que presenta

En lugar de responder «imposible» o «lo intentamos», escribe:

> «Para el 15 de octubre, contando los cierres del verano, necesitábamos el texto completo ayer, y sin ningún margen. Tres caminos: A) publicar el 3 de diciembre, con texto el 1 de junio y dos semanas de reserva; B) mantener octubre si el texto llega el 14 de mayo, con una sola ronda de pruebas y un sobrecoste de impresión urgente por confirmar; C) presentar en las jornadas un adelanto de veinte páginas y publicar el 3 de diciembre. Recomiendo A o C. Necesito respuesta el viernes.»

Irati reconoce que los capítulos no estarán antes de finales de mayo. La dirección elige C. Las jornadas tienen adelanto, el libro se programa para el 3 de diciembre y nadie tiene que fingir durante cinco meses.

### El mismo plan, roto en julio

Comienzos de agosto, ya con el plan de diciembre: la autora devuelve la revisión de la corrección con nueve días de retraso. El margen concentrado era de diez días laborables. Celia comprueba que la maquetadora puede empezar igual con los capítulos ya revisados y recibir los dos últimos una semana después. Absorbe cinco días con ese solape y cuatro con margen. Anota en la versión actual: «desvío de nueve días, causa: viaje no comunicado; margen restante, seis». Envía las nuevas fechas a corrección, diseño y comunicación el mismo día.

Observa lo que no hace: no recorta la segunda lectura de pruebas en silencio ni promete a ventas una fecha que aún depende de la imprenta.

### Un libro con imágenes

Segundo caso, inventado. Sal Gruesa prepara un libro de cuarenta fotografías antiguas con textos breves. Alguien propone usar la plantilla del ensayo, porque «tiene menos palabras». Celia añade las filas que faltan: localizar a los titulares de las fotos, pedir permisos, digitalizar, retocar, preparar pies, hacer pruebas de color y aprobar la reproducción.

La ruta crítica cambia. El texto ya no manda: mandan los permisos, cuya duración no controla nadie en la casa. Dos archivos no responden. Celia fija una fecha límite de permiso, el 30 de junio, con regla escrita: imagen sin autorización en esa fecha, se sustituye. Prepara cuatro sustitutas y lo acuerda con el autor de los textos antes de que haga falta.

También la prueba de color tiene dependencia propia: no se puede juzgar sin el papel definitivo. El papel debe decidirse antes que en el ensayo, y eso adelanta el presupuesto de imprenta. Un libro con menos palabras tiene un calendario más largo.

## Práctica

**Materiales:** hoja de cálculo, calendario del año y un título real o ficticio. **Tiempo:** unos 100 minutos.

1. **Etapas, 20 minutos.** Lista al menos doce tareas, con texto, cubierta, metadatos, comunicación y accesibilidad.
2. **Duraciones y dependencias, 25 minutos.** Para cada una anota duración, de qué depende y responsable. Marca las estimaciones que habría que confirmar.
3. **Cálculo hacia atrás, 25 minutos.** Desde la fecha de salida, obtén inicio y fin de cada tarea. Descuenta festivos y cierres.
4. **Margen y ruta, 15 minutos.** Coloca la reserva y colorea la cadena que determina la fecha.
5. **Simulacro, 15 minutos.** Introduce un retraso de dos semanas en corrección y escribe tres opciones.

Entrega `calendario-produccion.csv`, con columnas de hito, responsable, inicio, fin, dependencia, entrega verificable y margen, y `calendario-comentado.md`. Si usas inteligencia artificial para generar la lista o las fechas, decláralo y comprueba cada suma sobre un calendario real.

## Ejercicios

### 1. Trabajo o duración

Una tarea de doce horas la hará alguien que dedica cuatro horas semanales al libro.

**Criterio de aceptación:** calculas la duración y nombras un riesgo. **Solución:** tres semanas; cualquier urgencia de otro título la alarga.

### 2. Cuatro semanas hacia atrás

Salida el día 28 de un mes; distribución de una semana e impresión de dos; prueba de una.

**Criterio de aceptación:** fecha límite del archivo. **Solución comentada:** la suma son cuatro semanas, 28 días; restados al día 28 llevan al último día del mes anterior. Si cae en festivo o fin de semana, se adelanta.

### 3. Encontrar la ruta

Corrección de tres semanas seguida de maqueta de dos; en paralelo, cubierta de cuatro. Ambas deben acabar antes de imprimir.

**Criterio de aceptación:** dices qué cadena manda y cuánta holgura tiene la otra. **Solución:** texto, cinco semanas; cubierta tiene una semana de holgura.

### 4. Hitos verificables

Reescribe: «cubierta casi lista», «autor revisando», «imprenta avisada».

**Criterio de aceptación:** cada uno tiene una entrega comprobable. **Pista:** un archivo, una fecha, una confirmación escrita.

### 5. Tres opciones

La imprenta anuncia diez días más de plazo. Redacta el mensaje a la dirección.

**Criterio de aceptación:** opciones con efecto y coste, una recomendación y fecha de decisión. **Pista:** incluye qué pasa si no se decide.

### 6. El conjunto

Tres libros comparten maquetadora y sus primeras pruebas caen en la misma semana.

**Criterio de aceptación:** propones qué mover y justificas. **Pista:** mira cuál tiene más holgura y cuál un compromiso externo.

**Cómo saber si tu calendario funciona.** Entrégaselo a otra persona sin explicarlo y pídele que responda: qué vence la semana que viene, quién lo hace, qué pasa si se retrasa una semana y qué se decide con la dirección. Si no puede contestar alguna de las cuatro, falta una columna o una nota. Después, cambia una duración en la hoja y comprueba que las fechas anteriores se mueven solas; si tienes que reescribirlas a mano, los errores aparecerán en el primer cambio real.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| La fecha se descubre imposible en septiembre | Se planificó desde hoy | Calcular hacia atrás al aceptar |
| Pruebas leídas en una noche | El retraso se acumuló al final | Proteger revisión y margen |
| Todos creían que otro avisaba | Hitos con varios responsables | Un nombre por hito |
| Cubierta sin lomo | Dependencia no anotada | Fijar papel y páginas en el plan |
| Fechas que la imprenta no reconoce | Plazos supuestos | Confirmar por escrito cada vez |
| Nadie sabe qué versión vale | Calendarios copiados en correos | Un documento, con fecha de versión |

El más grave es comprimir en silencio las etapas de control, porque sus consecuencias aparecen cuando el libro ya está impreso. El más habitual es estimar en condiciones ideales, sin enfermedades, vacaciones ni otros títulos.

## Autoevaluación

**1. ¿Por qué calcular desde la fecha de salida?**

<details><summary>Respuesta</summary>

Porque muestra la fecha límite de cada paso y revela pronto si el plan cabe, cuando aún se puede decidir.

</details>

**2. ¿Qué es la ruta crítica?**

<details><summary>Respuesta</summary>

La cadena más larga de tareas dependientes; un retraso en ella, sin margen, desplaza el final.

</details>

**3. ¿Qué diferencia trabajo de duración?**

<details><summary>Respuesta</summary>

El trabajo son horas dedicadas; la duración, días transcurridos, incluidas colas y esperas.

</details>

**4. ¿Es honesto dar fechas anticipadas para tener colchón?**

<details><summary>Respuesta</summary>

Es preferible dar la fecha real y explicar que existe una reserva. Las fechas falsas minan la confianza cuando se descubren.

</details>

**5. ¿Qué respuestas hay ante un retraso?**

<details><summary>Respuesta</summary>

Absorber con margen, comprimir o solapar, recortar alcance o mover la fecha, con sus costes y riesgos.

</details>

**6. ¿Qué plazo debe confirmarse con la imprenta?**

<details><summary>Respuesta</summary>

La duración, desde qué hecho se cuenta, las fechas de cierre y qué ocurre si el archivo llega tarde.

</details>

**7. ¿Para qué guardar el calendario original?**

<details><summary>Respuesta</summary>

Para comparar estimación y realidad y corregir las siguientes.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Calendario retroactivo | backward schedule | Plan calculado desde la fecha final |
| Hito | milestone | Momento verificable del proyecto |
| Dependencia | dependency | Relación por la que una tarea espera otra |
| Ruta crítica | critical path | Cadena que determina la fecha final |
| Margen | buffer | Tiempo reservado para imprevistos |
| Primeras pruebas | first proofs | Primera versión maquetada para revisar |
| Archivo final | print-ready file | Archivo aprobado para imprimir |
| Fecha de salida | publication date | Día anunciado de disponibilidad |

## Evidencia y criterio de aceptación

La evidencia es un calendario retroactivo de un título con hitos, responsables y márgenes.

- [ ] Parte de una fecha de salida y su grado de firmeza.
- [ ] Incluye texto, cubierta, metadatos, comunicación y accesibilidad.
- [ ] Cada hito tiene responsable y entrega verificable.
- [ ] Las dependencias y la ruta crítica están marcadas.
- [ ] El margen es visible.
- [ ] Hay un simulacro de retraso con opciones.
- [ ] Las duraciones supuestas se identifican y se declara el uso de IA.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Lista de fechas sin responsables ni dependencias |
| Suficiente | Cálculo hacia atrás completo y viable, con margen |
| Sólido | Además muestra ruta crítica, respuestas a desvíos y choques con otros títulos |

## Límites

Los plazos de cada etapa dependen de la extensión, la complejidad, el equipo, el proveedor y la época. Los de esta clase son ficticios. Libros con muchas imágenes, fórmulas, traducción o revisión científica necesitan etapas que aquí no se desarrollan. La producción física se estudia en el bloque de tipografía y producción.

Un plazo comprometido por contrato tiene efectos que dependen del texto y de la ley aplicable; no es asesoría legal. Las condiciones de distribuidores y plataformas cambian y hay que verificar su vigencia.

La inteligencia artificial puede proponer una plantilla, pero suele inventar duraciones plausibles y equivocarse en el cálculo de fechas. No conoce tus festivos ni a tu gente. Un calendario también es una cuestión de trato: si solo se cumple a costa de noches y fines de semana, el plan está mal hecho.

### Preguntas frecuentes

#### ¿Cuánto margen hay que dejar?

No hay una regla. Depende de la incertidumbre y del coste de fallar. Mira tus desvíos anteriores.

#### ¿Y si la fecha la impone un acontecimiento?

Se calcula igual y se decide qué se recorta, sabiendo lo que se pierde.

## Fuentes

- Project Management Institute, *A Guide to the Project Management Body of Knowledge (PMBOK Guide)*. Qué respalda: dependencias, ruta crítica y reservas. (ficha confirmada: https://d-nb.info/954615077; consultada el 2026-12-25; contenido no consultado)
- *The Chicago Manual of Style*, University of Chicago Press, capítulos sobre el proceso editorial y las pruebas. Qué respalda: la secuencia de corrección y pruebas. (verificada: https://www.chicagomanualofstyle.org/book/ed18/frontmatter/toc.html; consultada el 2026-12-25)
- Marshall Lee, *Bookmaking: Editing, Design, Production*, W. W. Norton. Qué respalda: etapas de producción y sus relaciones. (ficha confirmada: http://catalogue.bnf.fr/ark:/12148/cb420277610; consultada el 2026-12-25; contenido no consultado)
- International Organization for Standardization, ISO 21502, orientaciones sobre gestión de proyectos. Qué respalda: planificación y control. (ficha confirmada: https://d-nb.info/1246285924; consultada el 2026-12-25; contenido no consultado)
- Frederick P. Brooks, *The Mythical Man-Month*, Addison-Wesley. Qué respalda: que añadir personas no acorta cualquier tarea. (ficha confirmada: http://catalogue.bnf.fr/ark:/12148/cb374989996; consultada el 2026-12-25; contenido no consultado)

## Conexiones y siguiente paso

Esta clase se apoya en Editor de producción y gestor de proyectos y en Catálogo: planificación y rotación, y se relaciona con Dossier de producción, con Responsable de metadatos y con Responsable de ventas y distribución.

Hasta aquí has planificado un libro aislado. En Edición de colecciones y series verás qué cambia cuando el calendario y el criterio deben sostener varios volúmenes que se presentan como un conjunto.

---

<div align="center">

**[← Clase 21.23](../../21/23/README.md) · [📘 Bloque 21](../../../partes/21-editorial-tradicional-y-cargos.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 21.25 →](../../21/25/README.md)**

[⏮ Bloque 20](../../../partes/20-construccion-integral-de-un-libro.md) · [Bloque 22 ⏭](../../../partes/22-autor-profesional-y-negocio.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
