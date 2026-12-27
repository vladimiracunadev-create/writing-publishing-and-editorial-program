<div align="center">

# 📗 Clase 49.06 — Registro de errores y mejora continua

**Bloque 49 · Evaluación, portafolio y simuladores · clase 6 de 12**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 49.05](../../49/05/README.md) · [📘 Bloque 49](../../../partes/49-evaluacion-portafolio-y-simuladores.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 49.07 →](../../49/07/README.md)**

[⏮ Bloque 48](../../../partes/48-etica-sostenibilidad-y-responsabilidad-editorial.md) · [Bloque 50 ⏭](../../../partes/50-carrera-innovacion-y-proyecto-final.md)

</div>

---

## Antes de empezar

En las clases anteriores aprendiste a evaluar trabajos, a juntar evidencias y a escuchar a otra persona. De todo eso salen problemas: una nota que señalaste, un criterio que falló, una pieza que nadie entendió. Esta clase los recoge y les da un destino. Traes además la clase Errores frecuentes del español escrito, del bloque de lengua, donde viste que muchos fallos se repiten con patrones reconocibles.

El caso conductor es inventado. En una pequeña editorial, Eugenia Paz envía a imprenta un libro de relatos. Llegan 800 ejemplares y una lectora avisa: en la página legal dice que la primera edición es de un año anterior al real. La imprenta no tiene la culpa; el archivo decía eso. La primera reacción en la oficina es preguntar quién lo escribió. Esa pregunta, sola, no evitará que vuelva a pasar. La segunda pregunta es mejor: «¿por qué nada lo detuvo antes de imprimir?».

Vas a producir `registro-errores.md`, un registro de diez errores con causa, corrección y cambio de proceso.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Registrar un error con hechos observables, sin mezclar descripción y juicio.
2. Distinguir la corrección del caso del cambio de proceso.
3. Investigar causas con preguntas que lleguen al proceso y reconocer los límites de los métodos.
4. Estimar gravedad y frecuencia para priorizar.
5. Verificar si un cambio funcionó y si creó problemas nuevos.
6. Mantener un registro honesto y no punitivo que proteja a las personas.

## Por qué importa

Los errores de un proyecto editorial tienen costos desiguales. Una coma fuera de lugar casi nunca importa; una fecha, un nombre de autor, un precio o un identificador equivocado pueden obligar a reimprimir, generar reclamos o hacer que un libro no aparezca en las búsquedas. Y los errores se repiten: si nadie toca la causa, la próxima tirada tendrá un fallo parecido en otro sitio.

El registro sirve para aprender de cada ciclo sin depender de la memoria. También protege a las personas: cuando la conversación se organiza alrededor de causas y controles, se culpa menos y se informa más. Y donde se informa más, los problemas se ven antes.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Registro | Se anota el hecho con detalle suficiente | La memoria cambia y borra |
| Causa | Se busca qué permitió el fallo | Sin ella la corrección no previene |
| Detección | Se anota quién y cómo lo descubrió | Indica qué barrera funciona y cuál no |
| Cambio de proceso | Se modifica un paso, control o plantilla | Previene la repetición |
| Verificación | Se comprueba después | Un cambio no probado es una esperanza |

## La idea, paso a paso

### Qué es un error en un proceso

Un **error** es una diferencia no buscada entre lo que debía ocurrir y lo que ocurrió. Puede estar en el producto (una errata), en el proceso (un paso que se saltó) o en la decisión (un precio que no cubría los costos). No todo lo que te disgusta es un error: una decisión discutible, tomada con información suficiente, es un desacuerdo, y registrarla como error lleva a discusiones inútiles.

La frontera no siempre es limpia. Una sinopsis que no vende puede ser un desacierto y no un error: hubo criterio, hubo una apuesta y el resultado fue peor de lo esperado. Se puede aprender de ella, pero el aprendizaje es sobre cómo decidir y probar, no sobre qué paso faltó. Anótalo con esa etiqueta, «apuesta que no funcionó», para que no se mezcle con las fallas de ejecución y no empuje a prohibir toda apuesta por miedo a que alguna salga mal.

Conviene distinguir además tres cosas que se mezclan. El **síntoma** es lo que se observa: la lectora ve el año equivocado. El **error** es el fallo concreto: el año en la página legal no corresponde. La **causa** es lo que hizo posible el fallo: se copió la plantilla del libro anterior y nadie comprobó los datos variables. Si tratas el síntoma como causa, «se equivocó el año», no hay nada que cambiar salvo pedir más atención.

También vale registrar los **casi errores**: el precio equivocado que alguien vio antes de enviar el archivo. Muestran dónde fallan las barreras sin haber pagado el costo.

### Las fichas del registro

Un registro útil tiene campos que obligan a pensar. Para cada caso:

1. **Identificador** y fecha.
2. **Hecho:** qué, dónde y cuándo, con la mayor precisión.
3. **Detección:** quién y cómo lo descubrió.
4. **Impacto:** a quién afectó o pudo afectar y cuánto.
5. **Contención:** qué se hizo de inmediato.
6. **Causa:** qué permitió que ocurriera y que no se detectara.
7. **Corrección:** cómo se arregló este caso.
8. **Cambio de proceso:** qué se modifica para el futuro, quién y para cuándo.
9. **Verificación:** cómo y cuándo se comprobará.
10. **Estado:** abierto, en prueba o cerrado.

La guía de errores y simuladores del programa resume esta idea en una cadena: síntoma, causa, impacto, corrección, prevención y evidencia. Los campos anteriores la desarrollan.

### Describir sin juzgar

«Carlos se descuidó con la fecha» mezcla nombre, juicio y suposición. «La página legal indica un año anterior al de publicación; se detectó por aviso de una lectora dos semanas después de la distribución» describe un hecho que cualquiera puede comprobar.

La diferencia no es cortesía. Quien describe con juicios deja de investigar, porque ya tiene culpable. Quien describe con hechos sigue preguntando: ¿de dónde salió ese año?, ¿quién debía revisarlo?, ¿con qué lista?, ¿había tiempo?

### Contener antes de analizar

Antes de buscar causas, detén el daño. Si el error está en un archivo digital en venta, sustituyelo o retira la venta mientras tanto, según las opciones del canal. Si está impreso y distribuido, evalúa qué hacer: fe de erratas, etiqueta, reimpresión, aviso. Si afecta a una persona, avisa a quien corresponda.

La contención tiene sus riesgos: un parche apresurado puede introducir un segundo error. Haz una comprobación mínima del arreglo, aunque haya prisa. Anota además quién tomó la decisión de contener y con qué información, porque después servirá para revisar si el umbral para actuar era el correcto.

### Buscar la causa

El error tiene casi siempre más de una causa: una que lo produce y otra que no lo detiene. Pregunta por las dos.

Una técnica conocida es preguntar **por qué** varias veces. Año equivocado. ¿Por qué? Se copió la plantilla anterior. ¿Por qué no se actualizó? No hay lista de datos variables. ¿Por qué no se vio en pruebas? La revisión de pruebas se centró en el texto de los cuentos. ¿Por qué? El encargo de la revisión decía «revisar el texto» y la página legal no se consideraba texto. Allí aparece un cambio posible: definir qué incluye la revisión.

El método de los porqués es útil y limitado. Puede crear una cadena única donde hubo varias causas, y el número cinco no tiene nada de mágico: se para cuando llegas a algo que puedes cambiar. Tampoco sirve parar en «porque se equivocó»: eso es volver al síntoma. Las personas se equivocan; el proceso debe contar con ello.

Cuando hay varias causas, dibuja ramas: fecha mal escrita en el origen, plantilla sin campos marcados, revisión sin alcance definido, plazo comprimido por un retraso anterior.

### Contra la causa única

Es tentador encontrar «la» causa y cerrar el caso. La mayoría de los errores que llegan al lector tienen una combinación: algo que lo introdujo, algo que permitió que siguiera y, a veces, algo que hizo que nadie lo viera. Buscar una sola causa lleva a arreglar la primera que se encontró y a dejar las demás intactas.

Un modo de evitarlo es escribir tres preguntas en cada ficha: ¿qué lo produjo?, ¿qué lo dejó pasar?, ¿qué hizo que costara detectarlo? En el caso de una errata en el apellido de un autor, pudo producirse al reteclear el nombre, pasar porque el control de la cubierta no comparaba con la ficha y costar detectarse porque el ojo lee lo que espera cuando ya conoce el nombre.

Cada respuesta apunta a un remedio distinto: no reteclear sino copiar de la fuente aprobada; comparar explícitamente; pedir a alguien que no conozca el nombre que lo deletree desde la cubierta.

### El sesgo de retrospectiva

Cuando ya sabes cómo terminó, los signos anteriores parecen obvios. «¿Cómo no lo viste?» suele significar «yo lo veo ahora, sabiendo el final». Este sesgo distorsiona el análisis: convierte una decisión razonable en negligencia y oculta las verdaderas dificultades, como el exceso de información o la falta de tiempo.

Para combatirlo, reconstruye qué se sabía en cada momento, con qué señales y con qué presión. Pregunta a quien estuvo qué habría necesitado para verlo. La respuesta suele ser un cambio de proceso mucho más útil que cualquier reproche: un aviso visible, una revisión en un momento distinto o un dato presentado de otra manera.

### Barreras y agujeros

James Reason propuso mirar los accidentes como el paso a través de varias barreras, cada una con agujeros, que solo a veces se alinean. Es una imagen útil para la edición: entre el manuscrito y el libro hay varios filtros, y un error visible al lector es el que atravesó todos.

![Cuatro barreras sucesivas que un error puede atravesar: autor, corrección, revisión de pruebas y control final antes de imprimir](../../../assets/diagramas/clases/49-06-2.svg)

La figura muestra cuatro barreras de un proceso editorial. Lo que se ve es que un mismo dato puede fallar en el origen y sobrevivir porque cada barrera tiene un encargo distinto y ninguna lo miraba. Sostiene que conviene preguntar no solo quién introdujo el fallo sino qué capa debió verlo. Deja de valer si se entiende como que añadir barreras siempre mejora: cada control cuesta tiempo, y cuando hay muchos, cada persona puede confiar en la siguiente y mirar menos.

### Tipos de fallo y remedios distintos

Ayuda distinguir, sin pretensión de clasificar a las personas:

- **Despiste**: sabías lo correcto y ejecutaste otra cosa (pegaste el archivo viejo). Remedio: controles, nombres claros, menos interrupciones.
- **Olvido**: te saltaste un paso. Remedio: lista de verificación.
- **Desconocimiento**: no sabías la regla. Remedio: formación, referencia accesible.
- **Regla equivocada o ambigua**: seguiste una instrucción que era mala. Remedio: cambiar la instrucción.
- **Presión**: sabías y podías, pero no había tiempo. Remedio: plazos realistas o decisiones explícitas sobre qué se omite.

Pedir «más cuidado» solo responde a una fracción del despiste, y ni siquiera bien. Los remedios de diseño, como que un campo variable aparezca resaltado hasta que se rellene, son más fiables que la voluntad.

### Corrección, cambio y verificación

La **corrección** arregla este caso. El **cambio de proceso** reduce la probabilidad de que se repita o aumenta la de detectarlo. Un buen cambio es concreto: no «revisar mejor las fechas», sino «el archivo de la página legal lleva los campos año, ISBN y depósito resaltados; antes de enviar a imprenta otra persona los contrasta con la ficha del libro y firma la lista».

La **verificación** dice cómo sabrás que funcionó: «en los tres próximos libros, revisar la lista firmada y anotar si aparece algún dato variable erróneo». Sin ella el cambio puede quedar en el papel.

![Secuencia de seis pasos para convertir un error en mejora: describir, contener, investigar la causa, corregir, cambiar el proceso y comprobar que funciona](../../../assets/diagramas/clases/49-06-1.svg)

La secuencia muestra que la corrección del caso está en el medio y no al final. Lo que se ve es que después de arreglar quedan dos pasos que suelen omitirse, y son los que convierten el incidente en aprendizaje. Sostiene que un registro sin cambio de proceso es un archivo de disgustos. Deja de valer para errores únicos y triviales: no todo merece investigación, y el exceso de papeleo hace que la gente deje de registrar.

### Cuánto investigar: gravedad y frecuencia

![Cuatro cuadrantes que cruzan la gravedad del daño posible con la frecuencia del error para decidir prioridad de mejora](../../../assets/diagramas/clases/49-06-3.svg)

El cuadro cruza el daño posible con la repetición. Lo que se ve es que la frecuencia sola no decide: un fallo raro y grave pide una barrera propia. Sostiene que el esfuerzo de mejora se distribuye según consecuencias. Deja de valer como fórmula: gravedad y frecuencia se estiman, a veces con pocos casos, y algo que parece leve puede tener un efecto que aún no conoces.

Estima la gravedad con preguntas: ¿hay riesgo legal o para alguna persona?, ¿obliga a reimprimir o retirar?, ¿afecta a que el libro se encuentre o se venda?, ¿molesta al lector sin consecuencias? Los errores que afectan derechos, datos personales o seguridad no se resuelven solo con un cambio de lista: se escalan.

### Probar el cambio

Un cambio de proceso es una hipótesis. Un marco sencillo para ponerlo a prueba es planificar, hacer, verificar y actuar, asociado al trabajo de mejora de la calidad difundido por Shewhart y Deming. Planificas el cambio y qué esperas; lo aplicas en un proyecto; comparas; decides mantener, ajustar o retirar.

Cuidado con dos espejismos. Que no haya errores después no prueba que el cambio funcionara: pudo ser un periodo tranquilo, o que ahora nadie informe. Y que aparezcan más casos registrados puede significar que la gente empezó a registrar, no que el proceso empeorara.

### Listas de verificación que funcionan

Una lista útil es corta, específica y se usa en un momento definido: antes de enviar a imprenta, al recibir pruebas, al publicar metadatos. Cada ítem se puede comprobar con sí o no. Una lista larga se marca sin mirar. Ítems como «todo está bien» no dicen nada.

Distingue listas de **hacer y confirmar** (trabajas y luego verificas) de listas de **leer y hacer** (paso a paso). Para tareas que dominas, la primera molesta menos; para tareas raras, la segunda protege mejor. Y revisa la lista cuando el proceso cambie: una lista obsoleta es peor que ninguna porque da confianza falsa.

### Un registro honesto y sin culpa

Anotar un error propio cuesta. Si quien lo registra termina señalado, pronto nadie registrará. Una cultura sin culpa no significa que nada tenga responsables: hay deberes y, en casos de mala fe o negligencia grave, consecuencias. Significa que la primera pregunta es sobre el sistema, y que informar un fallo se trata como contribución.

Como autor o estudiante trabajando solo, el enemigo es la vergüenza. Registra igual: nadie más lo verá si no quieres, y en dos meses te dirá qué repites.

Sobre privacidad: el registro puede contener nombres de autores, clientes o colaboradores. Guarda solo lo necesario, limita el acceso y usa roles en lugar de nombres cuando el nombre no aporte. El tratamiento de datos personales depende de la ley aplicable.

### Revisar el conjunto

Cada cierto tiempo, lee el registro entero y busca patrones: errores en datos legales, fallos cuando el plazo se comprime, problemas con archivos que tienen versiones duplicadas, correcciones que introdujeron erratas. Cuenta por categoría con prudencia: diez casos no son estadística, pero sí son una señal. Elige uno o dos patrones y actúa; el resto puede esperar.

### Cuando el error es de otra persona

Si eres quien detecta el fallo de un colega o proveedor, informa con hechos, sin juicio y con la prueba. Pregunta cómo ocurrió antes de proponer soluciones, porque puede haber una restricción que no ves. Y registra el problema como un fallo del circuito entre ambos, no solo de la otra parte: el encargo, el formato de entrega y el control de recepción son tuyos también.

### El momento de la revisión posterior

Para un incidente importante conviene una revisión breve y estructurada, poco después de la contención, cuando los detalles aún están frescos. Se invita a quienes participaron, se presenta la línea de tiempo y se pide a cada uno que cuente qué sabía en cada momento. La regla útil es juzgar las decisiones con la información disponible entonces, no con la que tienes ahora. Desde el futuro todo parece obvio, y esa claridad retrospectiva es engañosa.

Una línea de tiempo ayuda mucho: cuándo se entregó el archivo, cuándo se revisó, quién vio qué, cuándo apareció el primer aviso. Muestra huecos que la memoria rellena sola, como los días en que nadie miraba porque cada uno creía que el otro lo hacía.

Termina la reunión con pocas acciones, cada una con dueño y fecha, y deja para después las ideas que nadie puede asumir. Diez promesas sin responsable son menos que una sola cumplida.

### Registrar lo que salió bien

El registro tiende a llenarse de fallos. Añade también los aciertos que te gustaría repetir: la revisión cruzada que detectó una errata en la cubierta, el mensaje temprano de la imprenta que permitió reorganizar. Entender por qué algo funcionó protege esa práctica de desaparecer cuando alguien, apurado, decide que se puede omitir.

No conviertas esta sección en autocelebración. Se anota igual que un fallo: hecho, qué permitió que saliera bien y qué conviene conservar.

### Errores de traspaso

Buena parte de los fallos editoriales ocurren cuando algo cambia de manos: del autor al corrector, del corrector al diseñador, del diseñador a la imprenta, de producción a marketing. En cada traspaso se pierde contexto. Se envía el archivo equivocado, se supone que alguien ya aplicó los cambios, se copia un dato desde un correo antiguo.

Un remedio sencillo es el paquete de entrega: el archivo con nombre y versión, una nota de tres líneas con qué se cambió y qué queda pendiente, y la confirmación de recepción. Si registras un fallo de traspaso, el cambio de proceso suele estar ahí, en la nota o en la confirmación, y no en una instrucción general de comunicarse mejor.

### Cuando el cambio es caro

No todo arreglo es posible. Revisar cada metadato con dos personas puede costar más de lo que una microeditorial puede pagar. En ese caso, decide en voz alta qué riesgo aceptas y anótalo: «no habrá segunda revisión de las palabras clave; revisaremos ISBN, fecha, precio y nombre». Es distinto a no haber pensado en ello.

Vuelve sobre esa decisión si cambian las condiciones, por ejemplo cuando suben las tiradas o entra un libro con datos legales complejos. Un riesgo aceptado con fecha de revisión es una decisión; uno olvidado es una casualidad esperando ocurrir.

### Errores del propio registro

El registro puede fallar. Puede estar desactualizado, lleno de entradas abiertas que nadie mira, escrito con tal detalle que nadie lo lee o con tan poco que nadie entiende. Ponle un responsable, una frecuencia de revisión y un criterio para cerrar entradas: cambio aplicado, verificado y, si corresponde, comunicado.

### Registrar cuando trabajas solo

Si no tienes equipo, faltan las segundas firmas y las reuniones, pero el método sigue sirviendo. Sustituye a la otra persona por una distancia en el tiempo: revisa los datos variables al día siguiente, en otro formato. Lee en voz alta los nombres letra por letra. Comprueba cifras contra la fuente, no contra tu memoria. Y anota en el registro cuándo no hiciste el control, porque esa es la información que mostrará si tus problemas vienen de la prisa.

Un registro personal de errores cabe en un archivo con una línea por caso. No necesita solemnidad: necesita continuidad, y una revisión mensual de diez minutos para mirar qué se repite.

## Ejemplo guiado

Todo lo que sigue es ficticio.

### Caso 1: la página legal

**Hecho.** En la tirada de 800 ejemplares de un libro de relatos, la página legal indica un año anterior. **Detección:** aviso de una lectora a las dos semanas. **Impacto:** dato erróneo en catálogo y posible confusión en registros; sin daño a personas. **Contención:** se comunica al distribuidor y se corrige la ficha en línea; se decide una etiqueta correctora en los ejemplares aún en almacén.

**Causas.** La plantilla de la página legal se copió del libro anterior; los campos variables no estaban marcados; la revisión de pruebas tenía como alcance «el texto»; la fecha de envío se adelantó y el control final se acortó.

**Corrección.** Archivo corregido para la reimpresión y etiqueta. **Cambio de proceso:** (1) plantilla con los campos variables resaltados y sin valores anteriores, de modo que un campo vacío sea visible; (2) lista de control final de cinco datos (título, autor, año, ISBN, depósito), contrastados con la ficha del libro por otra persona; (3) el alcance de la revisión de pruebas incluye páginas preliminares; (4) si el plazo se comprime, el control final no se omite: se reduce otra tarea por decisión explícita.

**Verificación:** en los dos próximos libros se revisa la lista firmada. **Estado:** en prueba.

**Antes:** «se equivocaron en el año, hay que tener más cuidado». **Después:** cuatro cambios concretos, con quién y cuándo.

### Caso 2: el metadato de fecha

En un simulador se publicó una fecha de venta equivocada en la ficha de una tienda ficticia. Detección: comparación manual con el calendario antes del lanzamiento, por un compañero. Causa: la fecha se copió de un documento de planificación antiguo. Cambio: la ficha toma la fecha de un único calendario maestro, y se añade una segunda revisión antes de publicar. Verificación: en el siguiente ejercicio, comprobar que ficha y calendario coinciden. Aquí la detección funcionó antes del daño, así que es un casi error, y el registro muestra qué barrera sirvió.

### Caso 3: diez entradas para el artefacto

Un registro de muestra, con filas breves. Las categorías sirven para ver patrones.

| Nº | Hecho | Causa | Corrección | Cambio de proceso |
| --- | --- | --- | --- | --- |
| 1 | Año erróneo en página legal | Plantilla copiada | Etiqueta y archivo nuevo | Campos resaltados y doble control |
| 2 | Fecha de venta equivocada en ficha | Documento antiguo | Ficha corregida | Calendario maestro único |
| 3 | Apellido del autor sin tilde en portada | Texto del brief sin verificar | Cubierta corregida | Nombres copiados de la ficha aprobada por el autor |
| 4 | Comillas mezcladas | Sin hoja de estilo | Unificación | Hoja de estilo antes de corregir |
| 5 | Enlace roto en el ebook | Sin prueba en dispositivo | Enlace reparado | Lista de prueba del archivo exportado |
| 6 | Presupuesto sin envío | Partida olvidada | Cifra revisada | Plantilla de costos con partidas fijas |
| 7 | Informe sin recomendación | Encargo ambiguo | Informe completado | Pedir la decisión esperada antes de empezar |
| 8 | Archivo de prueba antiguo enviado a imprenta | Nombres parecidos | Reenvío correcto | Convención de nombres con versión y fecha |
| 9 | Imagen sin permiso casi incluida | Sin registro de derechos | Retirada | Matriz de derechos antes de maquetar |
| 10 | Respuesta al autor fuera de plazo | Sin calendario | Disculpa y nuevo plazo | Fecha de respuesta en el registro de recepción |

Al revisar la tabla, los errores 1, 2, 3 y 8 comparten un patrón: datos copiados de una fuente no autorizada. Un solo cambio, definir la ficha aprobada como fuente única, atacaría varios a la vez. Los errores 7 y 10 señalan otro patrón distinto, el de compromisos sin escribir: nadie había fijado qué se esperaba ni cuándo. Es un hallazgo que no se ve mirando las filas de una en una.

Elige entonces el primer patrón por sus consecuencias, porque afecta a datos que aparecen en catálogos y portadas, y deja el segundo para el mes siguiente. Escribe esa prioridad y su razón en `plan-de-mejora.md`: así, cuando alguien pregunte por qué no se arregló todo, habrá una respuesta.

### Caso 4: el cambio que creó otro problema

La editorial añadió la doble firma en la lista de control final. En el siguiente libro, ambas personas firmaron sin contrastar, cada una confiando en que la otra había comparado los datos con la ficha. El error no se repitió por azar, porque nadie había cambiado el año en la plantilla, pero el control existía solo en el papel.

La verificación lo detectó porque pedía algo más que la firma: que quien firmara copiara al lado el dato leído en la ficha. Al faltar las copias, se vio que el paso no se cumplía. El cambio corregido: una persona lee en voz alta los cinco datos desde la ficha mientras la otra los localiza en el archivo. Es más lento que firmar y menos fácil de fingir.

La lección: un control que no deja rastro de haberse hecho se degrada. Y los cambios se prueban con la misma desconfianza que las correcciones.

### Caso 5: un error de decisión

Un título de poesía ficticio se imprime en 2.000 ejemplares porque el coste unitario baja a partir de esa cantidad. Un año después quedan 1.600 en almacén. No hubo errata. La causa del problema fue una decisión tomada mirando el coste por unidad y no la demanda probable. El registro lo describe como tal: hecho, información que había entonces (ventas de dos títulos comparables), qué se ignoró, y cambio: ninguna tirada de poesía se fija sin una estimación de demanda escrita y un umbral de reimpresión.

Nota el cuidado: con la información de entonces, pudo parecer razonable. Lo que se corrige es el proceso de decidir, no la persona que decidió.

## Práctica

### Taller: tu registro de errores

**Materiales.** Tus trabajos recientes, los comentarios de la coevaluación, correos o notas donde aparecieran problemas y una hoja de cálculo.

**Tiempo.** Dos horas, más una revisión posterior.

1. **Recolecta (30 min).** Anota todos los fallos que recuerdes y busca evidencia de cada uno.
2. **Selecciona diez (10 min).** Incluye al menos dos casi errores.
3. **Describe (20 min).** Hecho, detección e impacto, sin juicios.
4. **Causas (30 min).** Pregunta por qué y por qué no se detectó; admite más de una.
5. **Cambios (20 min).** Para cada uno, un cambio concreto, responsable (tú) y fecha.
6. **Patrones (10 min).** Agrupa y elige uno para actuar primero.
7. **Verificación (en dos semanas).** Comprueba y actualiza estados.

**Entregables.** `registro-errores.md` con la tabla y `plan-de-mejora.md` con el patrón elegido, el cambio y la forma de comprobarlo. Si usaste IA para agrupar, verifica cada asignación y declara el uso; no le entregues información de terceros.

## Ejercicios

### 1. De juicio a hecho

Reescribe: «El diseñador mandó cualquier cosa», «Nunca revisamos bien», «Fue mi torpeza».

**Criterio de aceptación:** cada versión describe qué ocurrió, dónde y cómo se detectó. **Pista:** quita los adjetivos y pregunta qué vería alguien que no estuvo.

### 2. Dos causas

Para «el libro llegó tarde a la presentación», propone una causa de origen y una de detección.

**Criterio:** las dos apuntan a cosas que se pueden cambiar. **Solución comentada:** origen, plazo de imprenta no confirmado por escrito; detección, nadie comparó el calendario con la fecha del evento a mitad de proceso.

### 3. Prioriza

Coloca cinco errores en la matriz de gravedad y frecuencia y elige uno.

**Criterio:** justifica la elección por consecuencias. **Pista:** no elijas el más fácil solo porque es fácil; anótalo aparte como mejora rápida.

### 4. Convierte «más cuidado»

Transforma tres promesas de atención en cambios de diseño.

**Criterio:** cada cambio funciona aunque la persona esté cansada. **Pista:** campos obligatorios, resaltados, listas cortas, segunda firma.

### 5. Verificación que no engañe

Diseña cómo comprobarás un cambio y qué resultado te haría retirarlo.

**Criterio:** la verificación tiene fecha, fuente de datos y condición de fracaso. **Pista:** si ningún resultado te haría cambiar de opinión, no es una verificación.

### 6. Registro de un casi error

Recuerda un fallo que alguien detectó antes de que causara daño y regístralo.

**Criterio:** dice qué barrera funcionó y cómo conservarla. **Pista:** agradece explícitamente a quien detectó; refuerza que informar es útil.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| El mismo fallo reaparece | Se corrigió el caso y no el proceso | Exige cambio y verificación en cada entrada |
| Registro con culpables | Se confunde error con persona | Describe hechos y pregunta por barreras |
| Entradas abiertas eternas | Sin responsable ni fecha | Asigna dueño y revisión periódica |
| Nadie registra | Miedo o burocracia | Simplifica y agradece los avisos |
| Listas que nadie mira | Largas y genéricas | Cortas, específicas y con momento de uso |
| «Más cuidado» como remedio | Se evita analizar causas | Busca cambios de diseño |
| Datos personales en la tabla | Falta criterio de privacidad | Usa roles y limita el acceso |

El error más costoso del registro es convertirlo en un tribunal. Desde ese momento los datos que recibes son defensivos y el registro deja de describir la realidad. El segundo es no verificar: llenas la tabla, anotas cambios y crees haber mejorado.

## Autoevaluación

**1. ¿Qué diferencia hay entre corrección y cambio de proceso?**

<details><summary>Respuesta</summary>

La corrección arregla el caso concreto; el cambio modifica un paso, control o diseño para reducir que se repita o detectarlo antes.

</details>

**2. ¿Por qué preguntar también por qué no se detectó?**

<details><summary>Respuesta</summary>

Porque los errores visibles suelen atravesar varias barreras. Mejorar la detección protege incluso contra causas que no prevés.

</details>

**3. ¿Qué límites tiene preguntar cinco veces por qué?**

<details><summary>Respuesta</summary>

Puede simplificar causas múltiples en una sola cadena, y el número cinco no es obligatorio. Se detiene donde hay algo que se puede cambiar.

</details>

**4. ¿Qué es un casi error y por qué registrarlo?**

<details><summary>Respuesta</summary>

Un fallo detectado antes del daño. Muestra qué barrera funcionó y qué otras no, sin pagar el costo.

</details>

**5. ¿Puede aumentar el número de errores registrados y ser buena noticia?**

<details><summary>Respuesta</summary>

Sí, si la gente empezó a informar más. Por eso no se interpreta el recuento sin saber cómo cambió el hábito de registro.

</details>

**6. ¿Cuándo no conviene investigar a fondo?**

<details><summary>Respuesta</summary>

Cuando el fallo es leve, aislado y sin consecuencias; se corrige, se anota y se observa si reaparece.

</details>

**7. ¿Qué cambios se escalan en lugar de resolverse en el equipo?**

<details><summary>Respuesta</summary>

Los que implican riesgo legal, derechos, datos personales o seguridad de alguien; requieren a quien tenga responsabilidad y, a menudo, asesoría especializada.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Error | error | Diferencia no buscada entre lo que debía ocurrir y lo que ocurrió. |
| Casi error | near miss | Fallo detectado antes de causar daño. |
| Causa raíz | root cause | Condición de fondo que, cambiada, reduce la repetición; puede haber varias. |
| Contención | containment | Acción inmediata para limitar el daño. |
| Barrera | barrier | Control o paso que puede detener un fallo. |
| Lista de verificación | checklist | Lista breve de puntos comprobables en un momento definido. |
| Cultura sin culpa | blameless culture | Práctica que investiga el sistema antes de juzgar personas. |
| Mejora continua | continuous improvement | Ciclo de aprender, cambiar y comprobar. |

## Evidencia y criterio de aceptación

El artefacto es un registro de diez errores con causa, corrección y cambio de proceso.

Lista de verificación:

- Diez entradas, con al menos dos casi errores.
- Cada hecho describe sin juzgar.
- Hay causa de origen y de detección cuando corresponde.
- Cada corrección y cada cambio son distintos.
- El cambio tiene responsable, fecha y verificación.
- Se identificó al menos un patrón.
- No hay datos personales innecesarios.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Descripción | Juicios y nombres | Hechos precisos | Incluye detección e impacto |
| Causas | «Falta de cuidado» | Causa en el proceso | Varias causas y barreras |
| Cambios | Promesas | Acciones concretas | Verificables y probadas |
| Aprendizaje | Lista suelta | Patrones | Priorización razonada y seguimiento |

## Límites

Un registro no sustituye el control de calidad ni las responsabilidades contractuales. Algunos errores tienen consecuencias legales, y decidir cómo comunicar o compensar requiere asesoría: esto no es asesoría legal.

Las prácticas cambian con el tamaño del equipo. En una microeditorial, el registro puede ser una hoja; en una organización grande, parte de un sistema de gestión de calidad. No copies el formato de otro sin preguntarte si alguien lo llenará.

Sobre inteligencia artificial: una herramienta puede agrupar entradas o sugerir causas, pero tiende a proponer explicaciones plausibles sin pruebas. Contrasta cada causa con hechos y declara el uso.

Sobre ética y accesibilidad: el registro debe poder consultarse por quienes lo usan, con encabezados claros y sin depender de colores. Y nadie debería sufrir represalias por informar de buena fe.

### ¿Debo compartir mi registro en el portafolio?

Puedes incluir un caso anonimizado que muestre cómo aprendiste, siempre que no exponga a terceros. No compartas la tabla completa sin revisarla.

### ¿Y si el error lo cometió una herramienta?

Regístralo igual que cualquier otro. Un corrector automático que cambió un apellido, una plantilla que rompió las cursivas al exportar o un asistente que inventó una fecha son fallos del proceso en el que la herramienta se usó sin comprobación suficiente. La pregunta sigue siendo qué control debió detectarlo y quién responde por el resultado. La herramienta no responde; la persona que la puso en el flujo, sí. El cambio suele ser una comprobación explícita de la salida antes de que pase a la siguiente etapa.

### ¿Cuántos errores debería tener un registro?

No hay una cifra buena. Un registro vacío rara vez significa que no haya errores; suele significar que nadie los anota. Uno enorme puede revelar que se anota cualquier cosa o que el proceso está roto. Mira si las entradas llevan a cambios: esa es la medida útil, no el recuento.

### ¿Qué pasa si no sé la causa?

Escribe «causa no determinada» y qué información haría falta. Inventar una causa plausible lleva a cambios inútiles.

## Fuentes

- James Reason, *Human Error*, Cambridge University Press, 1990. Qué respalda: la visión de los fallos como producto de sistemas y barreras, no solo de individuos (sugerida, no consultada en esta versión).
- W. Edwards Deming, *Out of the Crisis*, MIT Press, 1986. Qué respalda: la mejora de procesos y el ciclo de planificar y comprobar asociado a su obra (sugerida, no consultada en esta versión).
- Atul Gawande, *The Checklist Manifesto*, Metropolitan Books, 2009. Qué respalda: el diseño y uso de listas de verificación breves (sugerida, no consultada en esta versión).
- Donald A. Norman, *The Design of Everyday Things*, edición revisada, 2013. Qué respalda: la distinción entre despistes y equivocaciones y el diseño que los previene (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

El registro recoge lo que salió de Autoevaluación y coevaluación y se apoya en Errores frecuentes del español escrito para clasificar fallos de lengua. Alimenta Auditoría de proyecto editorial, que revisa si los controles existen y se usan, y Certificación interna de competencias, donde la capacidad de aprender de errores cuenta como evidencia.

El siguiente paso es Simulador: dirigir una editorial por un año. Allí los errores no serán erratas sueltas sino consecuencias de decisiones de catálogo, dinero y plazos. Abre ya un registro de decisiones: lo usarás junto a este.

---

<div align="center">

**[← Clase 49.05](../../49/05/README.md) · [📘 Bloque 49](../../../partes/49-evaluacion-portafolio-y-simuladores.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 49.07 →](../../49/07/README.md)**

[⏮ Bloque 48](../../../partes/48-etica-sostenibilidad-y-responsabilidad-editorial.md) · [Bloque 50 ⏭](../../../partes/50-carrera-innovacion-y-proyecto-final.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
