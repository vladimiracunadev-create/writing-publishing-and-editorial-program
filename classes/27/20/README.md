<div align="center">

# 📗 Clase 27.20 — Gestión de metadatos a escala

**Bloque 27 · Metadatos, identificadores y descubribilidad · clase 20 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 27.19](../../27/19/README.md) · [📘 Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 27.21 →](../../27/21/README.md)**

[⏮ Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [Bloque 28 ⏭](../../../partes/28-publicacion-cientifica-y-editorial-academica.md)

</div>

---

**Roles que más usan esta parte:** [Redactor/a y copywriter](../../../roles/redactor-copywriter.md) · [Indexador/a y documentalista](../../../roles/indexador-documentalista.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md) · [Especialista en metadatos e ONIX](../../../roles/especialista-metadatos-onix.md) · [Bibliotecario/a y catalogador/a](../../../roles/bibliotecario-catalogador.md)

## Antes de empezar

A lo largo del bloque has construido fichas, auditado muestras, fijado nombres y probado búsquedas. Todo ello con un libro o con unas decenas. Aquí el número crece, y con él cambia la naturaleza del problema.

El caso es inventado. Editorial Cumbre tiene cerca de mil títulos, muchos con tapa blanda, tapa dura y electrónico, que suman unos dos mil quinientos productos. La editora de catálogo, Beatriz Solano, recibe la orden de subir un 6 por ciento los precios de una colección de ciento veinte libros antes del primero de mes. Hoy el precio está en la hoja de cálculo de producción, en el sistema de la distribuidora, en tres tiendas y en la web de la editorial, y no siempre coincide. Su compañero propone repartirse las fichas y cambiarlas a mano entre los dos.

Vas a producir `flujo-metadatos.md`: el diseño de un flujo con fuente maestra, validaciones, responsables, control de versiones y calendario.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar por qué los problemas de metadatos crecen más deprisa que el catálogo y qué los frena.
2. Diseñar una base maestra con un modelo de datos, identificadores y relaciones entre obras y productos.
3. Definir validaciones automáticas y distinguirlas de las decisiones que exigen una persona.
4. Asignar responsabilidades por dato y establecer un control de versiones.
5. Planificar cambios masivos con prueba, aprobación, envío y posibilidad de volver atrás.
6. Fijar indicadores y un calendario que mantengan el sistema vivo.

No diseñarás un programa informático. Diseñarás un proceso, que puede apoyarse en una hoja de cálculo, en una base de datos o en un sistema especializado de gestión de títulos. Elegir herramienta viene después de saber qué debe hacer.

## Por qué importa

Con diez libros, puedes recordar. Con mil, no. Los errores dejan de ser accidentes aislados y se vuelven sistemáticos: un mismo fallo se repite en cientos de fichas, y corregirlo a mano cuesta más de lo que el equipo puede dar. Además, las correcciones a mano introducen errores nuevos.

Beatriz hace una cuenta rápida. Ciento veinte libros por dos formatos y cinco lugares dan mil doscientos campos que cambiar. A un minuto por campo, son veinte horas, sin contar comprobaciones ni los errores de copiar. Con una fuente única, una fórmula y exportaciones, el mismo cambio es una tarde, sobre todo de revisión.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Base maestra | Un valor vigente por dato | Acaba con las copias divergentes |
| Modelo de datos | Entidades y campos definidos | Permite automatizar |
| Validación | Reglas antes de salir | Detiene errores masivos |
| Roles | Cada dato tiene quien decide | Evita cambios contradictorios |
| Versiones | Se sabe qué cambió y cuándo | Permite volver atrás |
| Calendario | Revisiones con fecha | Los datos no envejecen solos |

## La idea, paso a paso

### Qué cambia cuando crecen los números

El esfuerzo de mantener datos no crece solo con el número de títulos. Crece con títulos por formatos por canales por frecuencia de cambio. Añadir un canal multiplica el trabajo de todas las fichas; vender en otro país añade precios, idiomas y territorios. Por eso un equipo que iba bien con doscientos títulos puede hundirse con seiscientos sin haber hecho nada distinto.

La consecuencia es que hay que mover el esfuerzo desde la corrección hacia la prevención, y desde las fichas hacia las reglas. Una regla bien escrita trabaja en todas las fichas a la vez.

**Límite.** No todo equipo necesita un sistema grande. La señal no es el número, sino los síntomas: no saber cuál es el valor bueno, arreglar lo mismo dos veces, miedo a cambiar algo, depender de la memoria de una persona.

### La fuente de verdad

La **base maestra** es el único lugar donde un dato se decide y se cambia. Todo lo demás son copias generadas desde allí. No significa que sea el único lugar donde se ve.

![Comparación entre corregir a mano en cada tienda y corregir una vez en la base maestra y volver a exportar](../../../assets/diagramas/clases/27-20-2.svg)

La comparación contrasta las dos respuestas ante un error urgente. Sostiene que el arreglo en el canal tiene una vida corta: la siguiente exportación lo pisa. No vale cuando el canal no toma tus datos, por ejemplo una ficha creada a mano por una tienda; allí hay que corregir en el canal y, además, registrarlo, porque nadie lo actualizará por ti.

La regla práctica es: corrige en la base y exporta. Si una urgencia obliga a tocar un canal, abre una tarea para reflejar el cambio en la base ese mismo día. Lo que no está en la base se perderá.

### El modelo de datos

Antes de cargar mil registros, decide qué entidades tienes. Como mínimo: **obra**, el contenido intelectual; **producto**, cada edición y formato con su ISBN; **persona o entidad**, con su registro de autoridad; y **serie** o colección. Cada producto pertenece a una obra; cada obra tiene personas con funciones.

Separar obra y producto ahorra mucho. La descripción, la autoría y la materia son de la obra y se escriben una vez. El precio, las medidas, la disponibilidad son del producto. Si repites la autoría en cada formato, algún día tendrás tres grafías.

Para cada campo, define: nombre, tipo, si es obligatorio y cuándo, valores admitidos, quién decide, de dónde viene y a qué campo de cada salida va. Esa lista se llama **diccionario de datos**. Es un documento pequeño y es el que más trabajo ahorra.

**Ejemplo.** «precio_publico: número con dos decimales; obligatorio para productos activos; moneda en campo aparte; decide dirección comercial; sale en tienda, distribuidor y web; no sale en biblioteca».

### Identificadores internos

Cada registro necesita una clave propia, estable, que no cambie aunque cambien título o ISBN. Sirve para enlazar tablas, para seguir el historial y para comparar con exportaciones. El ISBN es un excelente identificador externo, pero un libro en preparación puede no tenerlo todavía, y algunos objetos de tu catálogo, como un pack o un material promocional, pueden no llevarlo.

### Validación automática

Las reglas que viste en la auditoría se convierten en **controles de entrada** y de salida. En la entrada impiden guardar lo imposible: un ISBN con dígito de control erróneo, una fecha que no existe, un producto activo sin precio. En la salida impiden enviar un archivo que no cumpla el esquema del destino o que incluya cambios no aprobados.

Distingue tres niveles de severidad. **Bloqueo**: no se puede guardar ni exportar. **Aviso**: se puede continuar tras confirmar. **Información**: queda en un informe. Si todo bloquea, la gente busca atajos; si nada bloquea, las reglas no sirven.

Las reglas entre campos son las más valiosas: fecha de publicación posterior a la de creación, formato electrónico sin peso, precio de tapa dura no inferior al de blanda salvo marca explícita, territorio coherente con el contrato. Y las reglas sobre el conjunto: dos productos con el mismo ISBN, dos series con nombres casi iguales.

**Contraejemplo.** Una regla «la descripción debe tener al menos doscientos caracteres» se cumple con doscientas letras cualesquiera. Sirve para señalar vacíos, no para asegurar calidad.

### Lo que decide una persona

Una regla no sabe si la descripción es fiel, si la categoría es la adecuada o si la accesibilidad declarada se cumple. Para eso hay **aprobación**: una persona revisa y firma con su nombre y fecha. Reserva la aprobación para lo que de verdad exige juicio; si todo necesita firma, las firmas se vuelven automáticas.

Puede haber aprobación por lotes: ante un cambio de precio por fórmula, se revisa la fórmula, una muestra de resultados y los extremos, no los ciento veinte uno a uno.

### Roles y responsabilidades

Escribe quién puede hacer qué con cada grupo de datos. Un reparto habitual: edición decide título, autoría, descripción y materia; producción, medidas, peso y páginas; comercial, precio, descuento y disponibilidad; derechos, territorios y licencias; una persona de catálogo vela por el conjunto, las reglas y las exportaciones. En un equipo de dos, una persona ocupa varios papeles, pero conviene saber con qué sombrero actúa.

Cada dato debe tener **un solo dueño**. Cuando dos personas pueden cambiar la fecha de publicación, la fecha tendrá dos versiones. Los demás pueden proponer cambios.

### Control de versiones e historial

Un sistema a escala debe contestar: ¿qué valía este campo el lunes?, ¿quién lo cambió?, ¿qué archivo enviamos a la distribuidora? Para eso se guarda el **historial de cambios** por registro y una copia fechada de cada exportación.

Con una hoja de cálculo, al menos: copia fechada antes de un cambio masivo, una pestaña de registro y ningún borrado sin anotar. Con una base de datos, los cambios se registran automáticamente si se diseña para ello. Lo importante es poder **volver atrás**: un cambio masivo equivocado sin copia previa es de los errores más costosos.

### Cambios masivos sin desastres

Un cambio masivo se planifica como una pequeña operación. Primero, define el alcance con una consulta, y revisa la lista resultante: ¿son exactamente los ciento veinte libros? Segundo, define la regla: subir 6 por ciento y redondear a dos decimales, o a la cifra que use tu mercado. Tercero, prueba en una copia y compara antes y después. Cuarto, revisa extremos: el más barato, el más caro, los que tengan precio vacío o especial. Quinto, aprueba. Sexto, aplica y exporta. Séptimo, verifica en destino una muestra. Octavo, anota.

![Secuencia de cinco etapas: entrada en la base maestra, validación automática, aprobación, exportación por canal y verificación en destino](../../../assets/diagramas/clases/27-20-1.svg)

La secuencia muestra por qué la validación y la aprobación preceden a la exportación. Sostiene que la verificación final no es opcional, porque un archivo enviado puede no aplicarse. Deja de valer como línea recta: un error en destino obliga a volver a la base, corregir y repetir desde la validación, no a parchear en el final.

Cuida la fecha de efecto. Cambiar el precio en la base el día 20 con efecto el día 1 requiere que los canales admitan precios programados o que alguien envíe el día adecuado. Averigua cómo actúa cada destino.

### Exportaciones y sincronización

Cada canal recibe lo que necesita en el formato que admite: un feed ONIX, una hoja de cálculo, un formulario. Las exportaciones se generan desde la base con un **mapeo** documentado. No se editan a mano; si un canal pide un valor distinto, se define una regla o un campo específico en la base, con su motivo.

Decide si envías el catálogo completo o solo los cambios. El completo es simple y corrige divergencias, pero pesa más. El incremental es ligero, pero un envío perdido deja huecos que no se notan. Muchas cadenas combinan ambos: cambios frecuentes y un envío completo periódico. La especificación ONIX permite indicar el tipo de notificación de cada registro, incluida la baja.

Registra qué se envió, cuándo y qué respondió el destino. Los informes de error de los receptores son datos: léelos.

### Indicadores y calendario

Unos pocos indicadores bastan: porcentaje de productos activos sin campo obligatorio, errores de validación por semana, reclamaciones por tipo, tiempo desde que se detecta un error hasta que se corrige en destino. Compara con tu línea base de la auditoría.

El calendario mantiene vivo el sistema: diario o semanal, disponibilidad y errores de envío; mensual, muestra de calidad; trimestral, revisión de reglas y listas de códigos; anual, revisión de roles y diccionario; y antes de cada lanzamiento, los campos de ese título. Pon cada tarea a nombre de alguien.

### Las personas y el sistema

Los sistemas fallan cuando se imponen sin enseñar. Documenta los pasos en una página, explica por qué existe cada regla y recoge las quejas: si una validación se salta constantemente, quizá esté mal. Evita que solo una persona sepa hacer las exportaciones; prevé quién la sustituye.

### Lo que sostiene todo lo demás

![Cuatro niveles de un sistema de metadatos desde los acuerdos entre personas hasta las salidas de cada canal](../../../assets/diagramas/clases/27-20-3.svg)

Las capas muestran el sistema desde la base hasta lo que se ve. Sostiene que las salidas, que es lo visible, dependen de la base, que depende del modelo y de las reglas, que dependen de acuerdos entre personas. Cuando algo falla en una ficha de tienda, la causa puede estar varias capas más abajo. Deja de valer como orden de construcción estricto: en la práctica se descubren reglas nuevas al exportar, y se vuelve a subir y bajar muchas veces. Lo que conserva su validez es que ningún programa compensa la falta de acuerdo sobre quién decide.

### Los campos que cambian y los que no

No todos los datos envejecen al mismo ritmo, y tratarlos igual desperdicia esfuerzo. Los **estables**, como título, autoría, ISBN o número de páginas de una edición, se fijan con mucho cuidado una vez y apenas se tocan. Los **periódicos**, como precio, fecha prevista, disponibilidad o descripción promocional, cambian con frecuencia y conviene que su actualización sea rápida y segura. Los **externos**, como las reseñas o las categorías que asigna una tienda, no los decides.

Clasifica tus campos así en el diccionario de datos. Para los estables, el control fuerte va en la creación. Para los periódicos, en la automatización y la verificación. Para los externos, en la vigilancia. Un sistema que pide tres firmas para cambiar la disponibilidad llegará siempre tarde; uno que permite cambiar un ISBN con un clic está esperando un accidente.

### Altas: el momento en que se evita casi todo

La mayor parte de los errores nacen cuando se crea el registro. Ahí se decide qué se copia, qué se teclea y qué se hereda. Una **plantilla de alta** con campos obligatorios, listas cerradas y valores por defecto solo donde de verdad son siempre iguales reduce la mayoría de los fallos antes de que existan.

No copies un libro anterior como punto de partida salvo que la copia vacíe lo específico. La descripción arrastrada de otro título es un clásico, como viste en la auditoría. Si varias obras comparten datos, como la serie o el sello, que se hereden de la entidad serie y no se copien.

Define también estados de registro: borrador, en revisión, aprobado, publicado, retirado. Un borrador no se exporta. Un publicado no cambia sin dejar rastro. Los estados evitan que una ficha a medias llegue a una tienda porque alguien pulsó exportar demasiado pronto.

### Bajas y libros que se retiran

Sacar un libro del catálogo también es un cambio a escala. No se borra la fila: se cambia su estado y se comunica a los destinos con el tipo de notificación que cada uno admita. El historial conserva el registro, porque las facturas, las devoluciones y las bibliotecas lo seguirán necesitando.

Revisa dependencias: un pack que incluye el libro retirado, una serie que queda con un hueco, una página web que todavía ofrece comprarlo. Un sistema que entiende relaciones puede listar esos casos; una hoja obliga a buscarlos a mano, y hay que escribir el paso en el procedimiento.

### Importar datos de otros

A escala se importan datos: de imprentas, de colaboradores, de un distribuidor, de una editorial que se adquiere. Trátalos como mercancía sin revisar. Antes de incorporarlos, comprueba el formato, los identificadores, las fechas y la codificación de caracteres; empareja por ISBN y muestra las diferencias en lugar de sobrescribir.

Decide para cada campo qué fuente gana en caso de conflicto, y escríbelo. La imprenta suele mandar en las medidas reales, comercial en el precio, edición en la autoría. Cargar un archivo entero con la regla «lo último gana» es la forma más rápida de borrar correcciones hechas a mano durante años.

Cuidado con las codificaciones: un archivo abierto con la codificación equivocada convierte las tildes y la eñe en signos extraños, y si se guarda así el daño se propaga. Comprueba unas cuantas filas con caracteres especiales antes y después de cada importación.

### Trabajar en equipo sin pisarse

Dos personas editando la misma hoja producen versiones que se sobrescriben. Las soluciones van desde acordar turnos hasta usar un sistema con permisos y registro de cambios. En cualquier caso, avisa cuando empieces un cambio masivo, para que nadie exporte a mitad.

Un tablero sencillo de tareas, con estado, responsable y fecha, evita que un problema detectado se quede en un correo. Cada reclamación de un destino se convierte en tarea, con el valor correcto y la evidencia. Al cerrarla, anota si fue un caso aislado o si apunta a una regla que falta.

### Cuánto automatizar primero

Empieza por lo que más duele y más se repite. Si el precio cambia a menudo, automatiza su exportación; si el ISBN se teclea mal, pon la validación del dígito de control en el alta. Automatizar un proceso confuso solo produce confusión más rápida, así que antes escríbelo en pasos y pruébalo a mano. Después cambia una pieza cada vez y mide con los indicadores si mejoró.

Guarda también un modo manual para emergencias, documentado, con la obligación de reflejar después en la base lo que se tocó. Un sistema que no admite excepciones acaba rodeado de excepciones ocultas.

### Cómo medir si el sistema mejora algo

Antes de cambiar el proceso, anota unas pocas cifras: cuánto se tarda hoy en aplicar un cambio de precio a una colección, cuántas fichas salen con errores en una muestra y cuántas reclamaciones llegan por datos en un mes. No hace falta que sean exactas; hace falta que se midan igual después. Tres meses más tarde, vuelve a mirarlas con los mismos criterios.

Cuidado con las cifras que se pueden cumplir sin mejorar. Si el objetivo es «cero campos vacíos», alguien rellenará con guiones. Si es «cero errores de validación», alguien relajará la regla. Acompaña cada indicador de forma con una comprobación de contenido, aunque sea una muestra pequeña, y pregunta a quienes reciben los datos si notan diferencia. Ellos ven lo que tus informes no.

Si las cifras no se mueven, no defiendas el diseño: busca dónde se rompe. Suele ser en un paso que nadie hace porque es incómodo, como la verificación en destino. Simplifícalo o repártelo antes de añadir más reglas.

### Elegir herramienta

Una hoja de cálculo bien diseñada sirve para catálogos pequeños: tablas separadas, listas desplegables, fórmulas de validación y copia fechada. Sus límites aparecen con la edición simultánea, el historial y las relaciones entre tablas. Una base de datos o un sistema de gestión editorial resuelven eso a cambio de coste, migración y aprendizaje. Antes de decidir, escribe los requisitos y prueba con datos reales tuyos, incluidos los difíciles: apellidos compuestos, series, ediciones retiradas.

No migres datos sucios sin limpiarlos ni medirlos. El sistema nuevo no los arregla solo.

### Cómo es una hoja que hace de base maestra

Si empiezas con una hoja de cálculo, dale la forma de una base y no de un listado. Una pestaña para obras, otra para productos, otra para personas, otra para series. Cada fila tiene su clave; los productos guardan la clave de su obra, y las obras la de sus autorías. Ninguna pestaña repite lo que vive en otra: el nombre de la autora se escribe una vez, en personas, y se trae con una fórmula de búsqueda.

Añade una pestaña de diccionario, con la definición de cada columna, y otra de listas, con los valores admitidos para formato, estado, disponibilidad o idioma. Las celdas de entrada ofrecen esas listas y rechazan lo demás. Una columna de «última modificación» y otra de «quién» no sustituyen a un historial, pero ayudan. Las columnas calculadas para validar, como «ISBN correcto» o «falta precio», pueden filtrarse para ver de golpe lo pendiente.

Separa las pestañas de salida: cada una toma de las demás lo que un destino necesita, con sus nombres de columna. Nadie escribe en ellas. Si alguien necesita cambiar algo que ve en una salida, va a la pestaña de origen. Esta disciplina permite, más adelante, trasladar todo a una base de datos sin rehacer el diseño, porque el diseño ya estaba.

### Versiones del propio modelo

No solo cambian los datos: cambia la forma de guardarlos. Un día añades un campo de accesibilidad, o divides «medidas» en tres columnas, o una lista de códigos publica una entrega nueva. Trata esos cambios como cambios de sistema: descríbelos, pruébalos con datos reales, actualiza el diccionario y los mapeos y avisa a quien consume las salidas. Guarda la fecha a partir de la cual rige cada versión.

Los formatos externos también evolucionan. Anota en cada exportación qué versión del estándar y qué entrega de listas de códigos utilizaste. Cuando un destino rechace un archivo que antes aceptaba, esa nota te dirá por dónde empezar. Revisa periódicamente las novedades del organismo que mantiene cada estándar y decide con calma cuándo adoptarlas, sin esperar a que un rechazo te obligue.

Un detalle que se olvida: cuando retiras un campo, comprueba que ninguna salida lo use todavía. Los mapeos rotos no siempre dan error; a veces exportan una columna vacía y nadie lo ve hasta que una tienda muestra un libro sin materia.

## Ejemplo guiado

### Caso: la subida de precios de Cumbre

Todo es ficticio.

**Paso 1, situación inicial.** Beatriz descarga las cinco fuentes y las empareja por ISBN. De los doscientos cuarenta productos afectados, veintitrés tienen precios distintos entre la hoja de producción y la distribuidora.

**Paso 2, decidir la fuente.** Con dirección comercial acuerda que la hoja de la distribuidora refleja lo cobrado y se toma como punto de partida para los que difieren, revisados uno a uno. Se carga todo en la base maestra con el origen anotado.

**Paso 3, regla.** Precio nuevo igual al anterior por 1,06, redondeado a la decena de céntimo más próxima. La colección tiene tres libros con precio especial de campaña: se excluyen con una marca y un motivo.

**Paso 4, prueba.** En una copia calcula los nuevos precios y revisa los extremos. Detecta un producto sin precio, activo por error: era una edición descatalogada. Corrige su estado.

**Paso 5, aprobación.** Dirección comercial revisa la fórmula, veinte casos al azar y todos los extremos, y firma con fecha de efecto el día 1.

**Paso 6, exportación.** Genera el archivo para la distribuidora y las actualizaciones para tiendas y web. Una tienda no admite programar el cambio; queda una tarea para el día 1 con responsable.

**Paso 7, verificación.** El día 2 comprueba una muestra de treinta productos en cada destino. Dos conservan el precio antiguo en una tienda; reclama con el archivo enviado como evidencia.

**Paso 8, diseño resultante.** Antes, el dato vivía en seis sitios. Después, el flujo escrito dice: el precio lo decide comercial, se guarda en la base, se valida (número positivo, moneda presente, coherencia entre formatos), se aprueba en lotes de más de diez, se exporta por un mapeo y se verifica en destino. Se revisa cada trimestre.

El cambio de precios fue la excusa. Lo que queda es un proceso que servirá para el próximo cambio, sea de precio, de fecha o de territorio.

### Caso: la migración que arrastró una columna

Segundo caso, inventado. Cumbre pasa de hojas sueltas a una base única. Quien importa asigna la columna «Fecha» de la hoja de producción a «fecha de publicación». Era la fecha de entrega a imprenta. La validación no protesta: son fechas posibles. Las tiendas reciben publicaciones adelantadas en un mes para todo lo que está en preparación.

El error se detecta porque una librera pregunta por un libro que la ficha da por publicado. Beatriz lo resuelve en orden. Primero detiene las exportaciones. Después restaura la copia anterior a la importación, que había guardado con fecha. Define las columnas en el diccionario de datos, con ejemplos, separa las dos fechas y prueba la importación con veinte registros que conoce de memoria. Solo entonces vuelve a cargar y exportar, y avisa a los destinos de los valores correctos.

Lo que añade al procedimiento es concreto: toda columna importada se mapea a un campo con definición escrita, y nadie exporta después de una importación sin comparar una muestra. Una regla que compara la fecha de publicación con la de entrega a imprenta habría avisado, y la incorpora.

## Práctica

### Taller: diseña tu flujo

**Materiales.** Una hoja de cálculo o papel; una lista de veinte libros, reales o inventados, con dos formatos en algunos; las fichas anteriores.

**Tiempo.** Unas dos horas.

1. **Entidades (20 min).** Dibuja obra, producto, persona y serie y sus relaciones.
2. **Diccionario (30 min).** Define quince campos con tipo, obligatoriedad, dueño y salidas.
3. **Reglas (20 min).** Escribe diez validaciones con su severidad.
4. **Roles y versiones (15 min).** Quién cambia qué y cómo se guarda el historial.
5. **Simulacro (25 min).** Planifica un cambio masivo de fecha o precio y ejecútalo sobre una copia.
6. **Calendario (10 min).** Tareas, frecuencia y responsable.

**Entregables.** `flujo-metadatos.md` con el diseño y el registro del simulacro.

## Ejercicios

### 1. Cuenta el esfuerzo

Con 300 obras, dos formatos por obra y cuatro canales, calcula cuántos cambios manuales exigen una actualización de todas las descripciones y otra de todos los precios.

**Criterio:** declaras la unidad de cada dato y el supuesto sobre cómo organiza cada canal sus fichas. **Solución comentada:** hay 600 productos, así que los precios suman 2400 cambios en los canales. Las descripciones son 1200 si cada canal tiene una ficha por obra y 2400 si tiene una por producto. Con base maestra cambias 300 descripciones y 600 precios, o una sola fórmula para los precios, y el resto lo hacen las exportaciones.

### 2. Clasifica reglas

Di si bloquean, avisan o informan: ISBN inválido; descripción corta; tapa dura más barata que blanda.

**Criterio:** justifica con el daño posible. **Pista:** el último puede ser una decisión legítima.

### 3. Un dueño

Asigna dueño a título, peso, precio y territorio, y di quién puede proponer.

**Criterio:** uno solo decide cada dato. **Pista:** quien propone no es quien aprueba.

### 4. Vuelta atrás

Describe cómo deshacer un cambio masivo de precios ya enviado.

**Criterio:** incluye copia previa, nueva exportación, verificación y aviso a destinos. **Pista:** enviar la versión anterior no anula ventas hechas con el precio erróneo.

### 5. Elige herramienta

Lista cinco requisitos que te harían dejar la hoja de cálculo.

**Criterio:** son comprobables. **Solución comentada:** varias personas editando, historial automático, relaciones entre tablas, exportaciones programadas, permisos por dato.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Arreglos que vuelven a romperse | Se corrigió en el canal | Corregir en la base y exportar |
| Nadie sabe cuál es el precio bueno | Varias fuentes activas | Declarar una base maestra y su dueño |
| Cambio masivo equivocado sin remedio | No había copia | Copia fechada y prueba previa |
| Validaciones que todos saltan | Demasiados bloqueos | Ajustar severidad y revisar reglas |
| Envíos que no se aplican y nadie nota | No se verifica en destino | Muestra de comprobación y lectura de errores |
| Sistema que solo entiende una persona | Sin documentación | Escribir pasos y designar suplente |

El más peligroso es el cambio masivo sin prueba: una fórmula mal aplicada llega a cientos de fichas y a clientes en pocas horas. El remedio cuesta una copia y veinte minutos de revisión.

El más lento y persistente es la erosión: poco a poco se vuelve a editar en los canales, porque es más rápido, hasta que la base deja de ser verdad. Se combate con auditorías periódicas y haciendo que corregir en la base sea fácil.

## Autoevaluación

**1. ¿Qué es la base maestra?**

<details><summary>Respuesta</summary>

El único lugar donde un dato se decide y se cambia; las demás copias se generan desde allí.

</details>

**2. ¿Por qué separar obra y producto?**

<details><summary>Respuesta</summary>

Porque algunos datos son comunes a todos los formatos y otros propios de cada uno. Separarlos evita repetirlos y que diverjan.

</details>

**3. ¿Qué debe decidir una persona y no una regla?**

<details><summary>Respuesta</summary>

Lo que exige juicio, como la fidelidad de una descripción, la adecuación de una categoría o el respaldo de una declaración.

</details>

**4. ¿Qué pasos mínimos lleva un cambio masivo?**

<details><summary>Respuesta</summary>

Alcance, regla, prueba en copia, revisión de extremos, aprobación, aplicación, exportación, verificación y registro.

</details>

**5. ¿Qué riesgo tiene enviar solo cambios?**

<details><summary>Respuesta</summary>

Que un envío perdido deje huecos inadvertidos; se compensa con un envío completo periódico y con verificación.

</details>

**6. ¿Qué es un diccionario de datos?**

<details><summary>Respuesta</summary>

La definición de cada campo: tipo, obligatoriedad, valores, responsable, origen y destino en cada salida.

</details>

**7. ¿Qué indica que ya no basta la hoja de cálculo?**

<details><summary>Respuesta</summary>

Síntomas como ediciones simultáneas que se pisan, falta de historial o relaciones que no se pueden mantener.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Base maestra | master database | Fuente única donde se deciden y cambian los datos. |
| Diccionario de datos | data dictionary | Definición de cada campo y sus reglas. |
| Validación | validation | Comprobación automática de reglas antes de guardar o enviar. |
| Exportación | export | Archivo o ficha generado desde la base para un destino. |
| Envío incremental | delta feed | Archivo que contiene solo lo cambiado. |
| Historial de cambios | change log | Registro de qué cambió, cuándo y quién. |
| Vuelta atrás | rollback | Restauración de una versión anterior de los datos. |

## Evidencia y criterio de aceptación

El artefacto es `flujo-metadatos.md`: un diseño de flujo de metadatos con fuente maestra, validación, responsables y frecuencia.

Lista de verificación:

- Entidades y relaciones definidas.
- Diccionario con dueño único por campo.
- Validaciones con severidad.
- Historial y copia antes de cambios masivos.
- Exportaciones generadas, no editadas.
- Verificación en destino prevista.
- Calendario con responsables.
- Simulacro documentado.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Fuente | Varias fuentes activas | Base maestra declarada | Con historial y vuelta atrás |
| Control | Sin reglas | Validaciones y roles | Severidades probadas y aprobación por lotes |
| Operación | Cambios a mano | Exportación y calendario | Verificación e indicadores |

## Límites

No enseña a programar ni a administrar bases de datos, ni compara productos comerciales de gestión de títulos. La elección de herramienta depende del tamaño, el presupuesto y los destinos. Las condiciones de los canales para precios programados, envíos y bajas varían: verifica vigencia. Los cambios de precio pueden estar sujetos a la ley aplicable; no es asesoría legal.

Si usas inteligencia artificial para generar o completar campos en masa, el riesgo se multiplica por el número de registros: exige revisión por muestra, marca el origen y nunca generes precios, fechas, ISBN ni derechos. Declara su uso. Protege la base: contiene condiciones comerciales y datos personales, así que limita accesos y haz copias de seguridad. En accesibilidad, las pantallas y hojas compartidas deben poder usarse sin depender del color.

### ¿Se puede automatizar todo?

No. Se automatiza la comprobación de forma y el transporte. Decidir qué es cierto y qué conviene decir sigue siendo de personas.

### ¿Qué pasa si el equipo es una sola persona?

El diseño sigue sirviendo, reducido. Una base maestra, un diccionario corto, unas pocas reglas, una copia antes de cada cambio masivo y un calendario. Los roles son sombreros que te pones por turnos: separa el momento de decidir del momento de revisar, idealmente en días distintos, y pide a otra persona que mire los cambios que no se pueden deshacer. Documenta lo suficiente para que alguien pueda continuar si faltas.

### ¿Y si un destino solo admite formularios manuales?

Trátalo como una salida más, con su columna de mapeo. Genera desde la base una hoja con exactamente lo que hay que copiar, en el orden del formulario, y registra quién la cargó y cuándo. No resuelve el esfuerzo, pero evita que cada carga sea una decisión nueva.

### ¿Cómo se convence a quien prefiere editar en la tienda?

Con un ejemplo propio. Muestra una corrección hecha en un canal que desapareció tras el siguiente envío. Después haz que corregir en la base sea igual de cómodo: acceso sencillo, respuesta rápida y exportación frecuente. La disciplina dura cuando no cuesta más que el atajo.

### ¿Cuándo conviene revisar el diseño completo?

Cuando cambie algo que el diseño daba por supuesto: un canal nuevo con exigencias distintas, una línea de productos que no encaja en las entidades, como audio o material didáctico, una fusión de catálogos o la salida de la persona que lo mantenía. Revisa entonces entidades, diccionario y roles antes de añadir parches. Fuera de esos momentos, una revisión anual breve, con quienes usan los datos en la mesa, basta para retirar reglas que ya no sirven y añadir las que las reclamaciones han ido pidiendo. Deja por escrito qué decidieron y por qué, para que la siguiente revisión parta de ahí y no de la memoria.

### ¿Qué documentación mínima debo dejar?

El diccionario de datos, la lista de reglas, el mapeo de cada salida, los pasos de un cambio masivo y el nombre de quien decide cada grupo. Cabe en pocas páginas y conviene que quien llega nuevo pueda seguirla sin ayuda.

### ¿Puede convivir una base maestra con sistemas antiguos?

Sí, durante una transición, si declaras para cada campo cuál manda mientras tanto y fijas una fecha para apagar la copia antigua. Sin esa fecha, la convivencia se vuelve permanente.

## Fuentes

- EDItEUR, especificación ONIX para libros. Qué respalda: el envío de registros de producto, el tipo de notificación y las actualizaciones (sugerida, no consultada en esta versión).
- EDItEUR, lista de códigos de ONIX sobre estado editorial (https://ns.editeur.org/onix/en/64). Qué respalda: los estados citados de forma general (oficial, consultada el 2026-12-26).
- DAMA International, Data Management Body of Knowledge (DMBOK). Qué respalda: la idea de fuente única, roles y calidad de datos (sugerida, no consultada en esta versión).
- ISO 8000, serie sobre calidad de datos. Qué respalda: la gestión de la calidad de datos maestros (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Esta clase lleva Calidad de metadatos y auditoría a un sistema permanente y usa Datos de autoridad y control de nombres como una de sus tablas. Depende de ONIX para libros para las salidas y prepara el bloque de datos, analítica y economía editorial.

El siguiente paso es el Proyecto: ficha de metadatos completa multicanal. Allí aplicarás el diseño a un título concreto y entregarás una ficha maestra y cuatro versiones coherentes.

---

<div align="center">

**[← Clase 27.19](../../27/19/README.md) · [📘 Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 27.21 →](../../27/21/README.md)**

[⏮ Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [Bloque 28 ⏭](../../../partes/28-publicacion-cientifica-y-editorial-academica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
