<div align="center">

# 📗 Clase 38.11 — Calendario maestro y gestión de capacidad

**Bloque 38 · Dirección y gerencia editorial · clase 11 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 38.10](../../38/10/README.md) · [📘 Bloque 38](../../../partes/38-direccion-y-gerencia-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 38.12 →](../../38/12/README.md)**

[⏮ Bloque 37](../../../partes/37-la-editorial-como-empresa.md) · [Bloque 39 ⏭](../../../partes/39-cadena-de-suministro-distribucion-y-ventas.md)

</div>

---

**Roles que más usan esta parte:** [Editor/a de colección o serie](../../../roles/editor-coleccion.md) · [Gerente / director/a editorial](../../../roles/gerente-editorial.md) · [Jefe/a de proyectos editoriales](../../../roles/jefe-proyectos-editoriales.md) · [Showrunner y jefe/a de guionistas](../../../roles/showrunner.md)

## Antes de empezar

Ya sabes qué publicarás, cómo se aprueba, cuánto cuesta y con qué personas y proveedores cuentas. Ahora falta ponerlo en el tiempo. En el bloque de la editorial como empresa estudiaste la gestión de proyectos; en el de editorial tradicional, el calendario de producción de un título. Aquí miras todos los títulos a la vez, porque lo que en un libro parece holgado, con veinte libros se vuelve imposible.

El caso es Puerto Aldaba, editorial inventada. En el plan del año hay veinte novedades, varias reimpresiones y dos libros ilustrados. Tres de las novedades llegan a corrección la misma quincena de septiembre y solo hay un corrector en plantilla. Comercial quiere todo antes de la temporada navideña. Inés Barahona, gerente, necesita saber qué es posible antes de prometer. Las horas y fechas del caso son ficticias.

El artefacto es `calendario-maestro.md`, con su tabla: calendario anual, carga por área, cuellos de botella y ajustes propuestos.

Ten a mano una lista de títulos con fecha deseada y lo que sepas de duraciones reales de etapas anteriores.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Construir un calendario maestro con etapas, dependencias, responsables y fechas externas.
2. Calcular capacidad disponible por área distinguiéndola de la teórica.
3. Estimar carga por título con base en historia y supuestos declarados.
4. Detectar cuellos de botella y su efecto en el resto.
5. Elegir entre adelantar, mover, reducir alcance, sumar capacidad o cancelar.
6. Incluir márgenes para imprevistos sin esconderlos.
7. Mantener el plan vivo y comunicar los cambios.

## Por qué importa

Prometer fechas sin mirar capacidad es la forma más común de crear crisis en una editorial. El problema no aparece en enero, cuando se hace el plan, sino en octubre, cuando tres libros esperan a la misma persona y ya no hay tiempo para elegir. Entonces se sacrifica la calidad o se atrasa la publicación.

El calendario maestro adelanta esa conversación. Permite decidir en frío qué se mueve y avisar a autores, imprentas y librerías con meses de margen.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Calendario maestro | Todos los títulos y etapas en una vista | Muestra choques |
| Dependencia | Una etapa espera a otra | Un atraso se propaga |
| Capacidad | Horas realmente disponibles | Limita lo que se puede prometer |
| Carga | Horas que pide cada etapa | Permite comparar |
| Cuello de botella | Recurso que limita el flujo | Es donde actuar |
| Margen | Tiempo reservado | Absorbe lo imprevisto |

## La idea, paso a paso

### Qué es un calendario maestro

Un **calendario maestro** es una vista única de todos los títulos de un periodo, con sus etapas, responsables, fechas y recursos. No es la suma de calendarios sueltos pegados uno debajo de otro: su valor es que deja ver dónde coinciden las exigencias sobre el mismo recurso.

Cada fila puede ser un título y cada columna una semana o un mes. Cada etapa lleva color y, además del color, una sigla, para que se lea sin verlo. Una hoja de cálculo basta para una casa pequeña; los programas especializados ayudan cuando el volumen crece.

### Qué entra en el calendario

El error más frecuente es llenar el calendario solo con novedades. El equipo dedica una parte grande de su tiempo a trabajo que no lleva la palabra lanzamiento: reimpresiones con correcciones, nuevas ediciones, cambios de precio y de metadatos, contraportadas y fichas, materiales para derechos, respuestas a consultas de autoría, liquidaciones, preparación de ferias y revisión de contratos. Si no aparece, la capacidad parece mayor de lo que es.

No hace falta anotar cada minuto. Agrupa el trabajo recurrente en bloques mensuales por área, con una estimación basada en unas semanas de registro. Por ejemplo, con cifras inventadas, fondo y consultas pueden consumir treinta horas al mes de corrección y veinte de maquetación. Ese bloque se resta antes de asignar un solo libro nuevo.

Incluye también los títulos aprobados que aún no tienen texto. Ocupan una reserva provisional, marcada como tal, para que el comité sepa cuánto queda libre antes de aprobar otro. Sin esa reserva, cada aprobación parece caber porque se mira por separado.

### Las etapas y sus dependencias

Las etapas típicas son: entrega del manuscrito, edición, revisión con la autoría, corrección de estilo, maquetación, pruebas, archivo final, impresión, distribución y lanzamiento. No todas aplican a todos. Un libro digital no tiene imprenta; un ilustrado añade ilustración y permisos.

Una **dependencia** existe cuando una etapa no puede empezar hasta que otra termine. La maquetación espera la corrección de estilo; la imprenta, el archivo aprobado. Algunas etapas pueden solaparse, como la portada mientras se edita, y ahí se gana tiempo. Escribe las dependencias, porque con ellas sabrás qué atraso se propaga.

La cadena de etapas más larga hasta la publicación marca el mínimo posible. Es la **ruta crítica**: un atraso en ella atrasa el libro; en otra rama, quizá no.

### Hitos que se puedan comprobar

Una etapa que «va bien» no informa. Un **hito** es un hecho que se cumplió o no: manuscrito completo recibido, informe de edición enviado, texto aprobado por la autora, pruebas marcadas, archivo final validado, ejemplares en almacén. Cada uno tiene fecha prevista, fecha real y responsable.

Define qué significa cada hito. «Manuscrito recibido» puede entenderse como un borrador incompleto; si se quiere el texto completo con figuras y permisos solicitados, escríbelo. Muchos atrasos nacen de dar por cumplido algo a medias y descubrirlo en la etapa siguiente, cuando ya es caro.

Pon hitos de decisión además de hitos de trabajo: la fecha en que se confirma la portada, la fecha límite para cambiar la extensión, el día en que se decide si un título entra en la temporada o pasa al año siguiente. Sin ellos, las decisiones se toman por defecto cuando ya no quedan opciones.

### Duraciones basadas en hechos

Estima cuánto dura cada etapa con tu historia. Si en los últimos libros la edición con la autoría tomó entre seis y diez semanas, no planifiques cuatro. Anota rango y causa: libro con muchas figuras, autoría que entrega tarde, traducción.

Distingue **duración** de **esfuerzo**. La revisión con la autora puede durar seis semanas en el calendario y exigir solo veinte horas de la editora; la corrección puede durar dos semanas y exigir sesenta. El calendario muestra duraciones; la capacidad, esfuerzo.

### Estimar con rangos

Una duración única invita a creer que es segura. Anota tres valores: el habitual, uno favorable y uno desfavorable que hayas visto. Para la edición con autoría de un ensayo, con cifras inventadas, podrían ser ocho, seis y trece semanas. El calendario usa el habitual, y el margen del conjunto cubre parte de la distancia al desfavorable.

Di también de qué depende el peor caso: una autora con otro trabajo, permisos de imágenes, una traducción de referencia que no llega. Con esa nota puedes preguntar antes y reducir la incertidumbre. Un libro con muchas condiciones abiertas merece una fecha provisional, no una anunciada.

Cuando un título no tiene antecedentes, como tu primer ilustrado, usa la estimación de quien hará el trabajo y añade una holgura mayor. Después registra lo real; esa será tu base para el siguiente.

### Fechas externas

Algunas fechas no las decides: temporadas comerciales, cierres de catálogo de distribuidores, ferias, efemérides, convocatorias de fondos, inicio de cursos, turnos de imprenta. Ponlas primero. Planifica hacia atrás desde ellas y comprueba si la entrega del manuscrito llega a tiempo.

Planificar hacia atrás puede dar un resultado incómodo: que el libro debía haber empezado hace dos meses. Mejor saberlo ahora.

![Secuencia de cinco pasos: inventariar títulos, definir etapas y duraciones, fijar fechas externas, sumar carga por área y ajustar](../../../assets/diagramas/clases/38-11-1.svg)

La secuencia pone las fechas externas antes de sumar carga, porque ellas fijan el marco. La figura es un orden de trabajo, no una sola pasada: al ver la carga cambiarás fechas y tendrás que volver a comprobar dependencias. No sirve para proyectos con alcance incierto, como una obra en investigación, que piden hitos de revisión en vez de fechas fijas.

### Capacidad

La **capacidad** es la cantidad de trabajo que un área puede hacer en un periodo. No es el total de horas del contrato.

![Comparación entre la capacidad teórica, que son todas las horas del contrato, y la disponible tras descontar ausencias y tareas fijas](../../../assets/diagramas/clases/38-11-2.svg)

La comparación recuerda que el calendario se llena con capacidad disponible. Con cifras inventadas: una persona de jornada completa tiene unas ciento sesenta horas al mes. Se restan vacaciones repartidas, festivos, reuniones, administración, consultas, formación y un margen para imprevistos. Pueden quedar cien. Planificar con ciento sesenta asegura un atraso. La figura no dice qué porcentaje restar: mídelo en tu casa.

Calcula por área y, si hay una persona única, por persona. Los externos también tienen capacidad limitada y contratos que la condicionan.

### Cómo medir la capacidad sin vigilar a nadie

Para saber cuántas horas hay de verdad, durante cuatro semanas cada persona anota en bloques de media hora en qué trabajó, por categorías sencillas: título, fondo, consultas, reuniones, administración, imprevistos. Explica antes que se usa para planificar y no para juzgar, que no se compararán personas y qué pasará con los datos. Si la gente teme el registro, anotará lo que cree que se espera.

Con los resultados, calcula la proporción de tiempo que queda para trabajo planificado. Puede salir más baja de lo que nadie suponía. Esa es la cifra del calendario. Repite la medición cuando cambie el equipo, las herramientas o el tipo de libros.

Los datos sobre jornadas y actividad de personas identificables están sujetos a normas de protección de datos y laborales. Recoge lo mínimo, limita el acceso y consulta lo que sea necesario.

### La capacidad por persona y por habilidad

Sumar horas de todo el equipo da una cifra que no sirve. Las horas de diseño no corrigen y las de corrección no maquetan. Haz la cuenta por habilidad y anota quién puede cubrir qué. Si dos personas comparten una habilidad pero una solo puede hacer la versión simple de la tarea, la capacidad de la versión compleja es la de una sola.

Considera también el ritmo. Una persona puede tener veinte horas libres en un mes repartidas en ratos de una hora entre reuniones; una revisión que pide concentración no cabe ahí aunque la suma lo diga. Planifica bloques de trabajo continuo y protégelos.

Los colaboradores externos amplían la capacidad solo si hay encargo, instrucciones y alguien que revise. Cuenta esas horas de coordinación y revisión como parte de la carga interna.

### La carga

La **carga** es el esfuerzo que piden las etapas. Estima por unidades: páginas corregidas por hora, libros maquetados por semana, portadas por mes. Ajusta por dificultad. Con cifras inventadas: un corrector revisa diez páginas por hora en texto corrido; un ensayo de 240 páginas pide veinticuatro horas, más consultas y una segunda pasada.

No confíes en tasas de otras casas sin verificarlas. Mide las tuyas durante unos meses y actualiza.

Incluye el trabajo que no se ve: reimpresiones, actualizaciones de metadatos, respuestas a autores, contraportadas, materiales de campaña. Suele ocupar más que la diferencia entre un plan posible y uno imposible.

### Una cuenta de carga paso a paso

Toma un ensayo ficticio de 240 páginas. Corrección de estilo a diez páginas por hora: veinticuatro horas. Consultas y respuestas de la autora: cuatro. Lectura de pruebas a veinte páginas por hora: doce. Revisión de correcciones introducidas: tres. Total, cuarenta y tres horas de corrección. Si se hubiera contado solo la primera pasada, la estimación sería casi la mitad.

Haz lo mismo para maquetación, edición y producción, y reparte las horas en las semanas donde cae cada etapa, no en el mes de publicación. Un libro que sale en noviembre carga a corrección en agosto y septiembre, y a maquetación en septiembre y octubre. Por eso el cuello suele aparecer semanas antes de las fechas visibles.

### Cuellos de botella

Un **cuello de botella** es el recurso cuya capacidad limita lo que el conjunto produce. Se reconoce porque el trabajo se acumula delante de él mientras otras áreas esperan. Eliyahu Goldratt, en la teoría de las restricciones, sostuvo que mejorar otras partes no aumenta el resultado mientras la restricción siga igual.

Ante un cuello, primero protégelo: que no reciba trabajo incompleto ni encargos que otra persona puede hacer. Luego, ordena su cola. Después, considera sumar capacidad. Al resolver uno, suele aparecer otro.

### Distinguir el cuello de un atasco pasajero

No todo lo que se acumula es un cuello de botella. Una pila de pruebas puede deberse a una semana con dos libros grandes y desaparecer sola. Antes de contratar o reorganizar, mira varios meses: ¿el trabajo se acumula siempre en el mismo sitio?, ¿las etapas posteriores esperan con frecuencia?, ¿el retraso persiste cuando baja la entrada?

Pregunta también por lo que parece cuello y es otra cosa. Si la corrección recibe textos a medio editar, devuelve y vuelve a recibir, el problema está antes. Si las pruebas esperan la firma de una sola persona, la restricción es una decisión y no un oficio. Cada diagnóstico pide un remedio distinto, y el más caro, sumar personas, no sirve cuando la causa es la calidad de lo que entra o una aprobación que nadie tiene tiempo de dar.

### Personas únicas y habilidades cruzadas

El cuello más común en una casa pequeña no es un área sino una persona: la única que sabe maquetar ilustrados, la que lleva los metadatos, la que puede firmar. Marca en el calendario las tareas que solo una persona puede hacer. Sus vacaciones y bajas son entonces fechas externas que hay que planificar.

A medio plazo, forma a una segunda persona en las tareas críticas, empezando por las más simples y con instrucciones escritas. No es un lujo: reduce el riesgo y da holgura en los picos. La formación consume horas y también debe estar en el plan, idealmente en los meses de menor carga.

No confundas polivalencia con que todos hagan todo. Algunas tareas exigen oficio y experiencia; asignarlas a quien no los tiene traslada el cuello a la revisión.

### No lo llenes todo

Cuando la ocupación se acerca al total, las colas crecen de forma desproporcionada: cualquier retraso ya no tiene dónde absorberse. Es una observación conocida de la teoría de colas; para una casa editorial basta la consecuencia práctica: reservar holgura es parte del plan y no desperdicio. Cuánta, depende de la variabilidad de tus entregas.

Hay dos tipos de margen: el de cada etapa, pequeño, y el del conjunto, por ejemplo unas semanas sin encargos fijos en cada área antes de la temporada alta. Escríbelos como tales. Un margen escondido dentro de cada duración se consume sin que nadie lo vea.

### Varios libros en vuelo

Cuando hay demasiados trabajos abiertos a la vez, cada uno avanza más despacio porque las personas saltan entre ellos y pierden tiempo en retomar el hilo. Limitar el número de libros en una etapa, por ejemplo dos en corrección a la vez, hace que cada uno salga antes aunque parezca que se trabaja menos.

Existe una relación conocida, asociada a John Little, entre la cantidad de trabajo en curso, el ritmo con que sale y el tiempo que cada unidad tarda en atravesar el proceso: a igual ritmo de salida, más trabajo en curso significa más espera. Se aplica bajo condiciones de estabilidad, así que úsala para razonar y no como una fórmula exacta para tu casa.

En la práctica, antes de empezar un título nuevo pregunta cuál termina primero. Si nadie puede contestar, quizá haya que cerrar antes de abrir.

### Qué hacer cuando no cabe

Hay cinco respuestas. **Adelantar** trabajo que tiene holgura. **Mover** la fecha de un título. **Reducir alcance**: menos ilustraciones, sin índice si no es esencial. **Sumar capacidad**: externo con la preparación necesaria y presupuesto aprobado. **Cancelar** o aplazar a otro año.

Cada una tiene costo. Sumar externo exige tiempo de coordinación; mover afecta a la autoría y a comercial; reducir puede dañar la obra. Elige con criterio: valor del título, compromisos contractuales, temporada y caja.

Horas extra repetidas no son una sexta respuesta: agotan y empeoran el error.

### El costo de mover un título

Mover una fecha parece gratis en la hoja y no lo es. Puede perderse una temporada, un espacio en el catálogo de la distribuidora o la relación con un acontecimiento que daba sentido al libro. El dinero ya invertido tarda más en volver, la autora reorganiza su agenda y el equipo debe retomar un trabajo interrumpido.

Antes de mover, escribe esos efectos junto a la fecha nueva y avisa a quien pueda amortiguarlos. A veces la comparación muestra que reducir alcance o sumar un colaborador cuesta menos. Otras, que publicar más tarde y bien es claramente preferible. Lo que no conviene es mover títulos en cadena cada mes: indica que la capacidad o la estimación están mal y hay que revisar el plan entero.

### Priorizar con reglas visibles

Define de antemano cómo se ordena cuando chocan: compromisos contractuales, fechas externas irreversibles, valor estratégico, estado del manuscrito. Un libro cuyo texto no está listo no debe desplazar a otro que sí. Decide quien tiene la autoridad y deja constancia.

### Escenarios antes de comprometer

Antes de publicar el calendario, pruébalo con dos o tres alteraciones plausibles: un manuscrito grande llega seis semanas tarde, la imprenta alarga su plazo en dos semanas, una persona clave se ausenta un mes. Observa qué títulos se mueven, qué fechas externas peligran y cuánto margen queda.

No necesitas preparar un plan completo para cada una, sino saber cuál haría más daño y qué decisión tomarías primero. Si un solo imprevisto hunde la temporada, el plan no tiene margen suficiente o depende demasiado de una persona. Corrígelo ahora, cuando el costo es mover una celda.

### Cancelar con criterio

Cancelar o aplazar un título aprobado es la decisión que más se evita y la que a veces salva a los demás. Considéralo cuando el texto no está listo sin fecha realista, cuando cambió la razón que lo justificaba o cuando su costo de capacidad desplaza varios libros mejores. Revisa el contrato y las obligaciones antes de anunciar nada, porque las consecuencias dependen de lo pactado y de la ley.

Quien decide es quien tiene la autoridad, normalmente con el comité si fue quien aprobó. Comunica a la autora primero, con la razón verdadera y las opciones que puedas ofrecer. Registra la decisión para no reabrirla en cada reunión.

### El calendario de lanzamientos y la atención

La capacidad no termina cuando el libro llega al almacén. Cada lanzamiento pide notas de prensa, envíos a medios y librerías, presentaciones y respuestas. Si salen cuatro libros la misma semana, comercial y comunicación son el cuello, y algunos quedarán sin atención aunque producción haya cumplido.

Reparte las salidas considerando quién las acompaña y a qué públicos se dirigen. Dos ensayos sobre temas cercanos en la misma quincena compiten por los mismos espacios. A veces conviene que un libro esté listo antes y espere su fecha; eso cuesta almacenaje y caja, y debe decidirse, no ocurrir por azar.

Incluye en el calendario las tareas de lanzamiento con su carga y sus fechas previas: portada definitiva para el catálogo, ficha completa para la distribuidora, ejemplares de anticipo. Muchas dependen de decisiones de meses atrás.

### Imprevistos con nombre

Algunos imprevistos se repiten tanto que dejan de serlo: una baja en invierno, correcciones de última hora de una autora, un archivo que vuelve de imprenta, una reimpresión urgente antes de navidad. Registra durante un año lo que rompió el plan y cuántas horas costó. Con ese dato, el margen deja de ser una intuición y puede defenderse ante quien quiera llenarlo.

Separa los imprevistos que se pueden prevenir de los que solo se pueden absorber. Un archivo mal preparado se previene con una lista de comprobación; una enfermedad no. A los primeros dedica una acción concreta con responsable; para los segundos, reserva tiempo y define quién cubre a quién. Y revisa si el margen se usó: si nunca se toca, puede ser excesivo; si se agota cada mes, el plan base está mal calculado.

### Calendario y autores

El calendario depende de entregas que no controlas. Pide fecha de entrega con anticipo de aviso, haz un control intermedio y ten un plan si llega tarde: cambiar el orden, usar el hueco para otro título o mover. No comuniques como segura una fecha que depende de un texto no entregado.

### Quién actualiza y quién consulta

Un calendario que todos pueden editar termina con versiones contradictorias; uno que solo una persona toca se desactualiza cuando ella falta. Define un responsable del documento, que mantiene la versión oficial, y un responsable por hito, que informa su estado. Los demás consultan.

Usa una sola copia compartida, con la fecha de la última actualización visible. Distingue fechas confirmadas, provisionales y deseadas con una palabra, no solo con color. Cuando alguien de comercial necesite una fecha para una librería, debe saber de un vistazo cuál puede dar. Guarda una copia mensual, para poder ver qué cambió y cuándo, y responder sin discusiones de memoria.

### Acordar el calendario con todas las áreas

Un plan redactado por una sola persona se cumple poco, porque cada área descubre después que le asignaron semanas imposibles. Antes de darlo por aprobado, envía a cada responsable la parte que le toca y pide tres cosas: qué fechas no puede cumplir, qué supuesto es falso y qué necesita recibir para cumplir las demás. Pon un plazo corto para contestar.

Resuelve las contradicciones en una reunión, con la tabla de carga a la vista. Las objeciones que no se atienden se anotan como riesgos, con su señal y su responsable. Al terminar, todos deben saber qué prometieron. Aprobar el calendario no lo vuelve inmutable: significa que los cambios siguientes se deciden a la vista, con las mismas personas informadas, y que nadie mantiene una versión paralela con sus propias fechas.

### Mantenerlo vivo

Una vez al mes, compara hitos cumplidos con plan, registra causas y ajusta. Conserva la versión original para aprender.

![Ciclo de cuatro momentos: comparar avance con plan, detectar el cuello de botella, decidir cambios y comunicar a los afectados](../../../assets/diagramas/clases/38-11-3.svg)

El ciclo muestra que comunicar es parte de la decisión. Un cambio decidido y no avisado no cambia nada para quien sigue la fecha vieja. La figura no fija frecuencia; en temporada alta se revisa cada semana.

## Ejemplo guiado

### Caso 1: tres novedades en corrección

Ficticio. En la segunda quincena de septiembre llegan a corrección tres libros: ensayo A, 240 páginas; ensayo B, 320; ilustrado C, 160 con muchas leyendas. Con la tasa medida de la casa, piden 24, 32 y 28 horas, total 84. El corrector tiene en esa quincena unas 50 disponibles tras reimpresiones y consultas.

No cabe. Inés revisa: B tiene una fecha externa, una feria en noviembre. A no tiene fecha externa. C depende de permisos de imágenes aún pendientes.

Decisión: B pasa primero; C espera los permisos y se corrige después; A se adelanta a la quincena anterior pidiendo a la editora entregar el texto diez días antes, lo que ella confirma. Se contrata a una correctora externa para la segunda pasada de C, con presupuesto aprobado y libro de estilo enviado antes. Comercial recibe la nueva fecha de C.

El cuello era el corrector, pero la causa incluía permisos y entregas concentradas.

### Caso 2: planificar hacia atrás

Libro que debe estar en librerías el 20 de noviembre. Distribución, dos semanas; imprenta, tres; archivo final antes del 16 de octubre; pruebas, dos semanas; maquetación, tres; corrección de estilo, tres; edición con autoría, ocho. Sumando hacia atrás, el manuscrito debía llegar a mediados de junio. Si hoy es julio y no ha llegado, la decisión no es correr sino mover, reducir o cambiar la forma de salida.

### Caso 3: una tabla mínima

| Área | Capacidad sep. | Carga sep. | Diferencia |
| --- | --- | --- | --- |
| Corrección | 100 | 134 | -34 |
| Maquetación | 120 | 96 | +24 |
| Edición | 200 | 190 | +10 |

La tabla muestra dónde actuar. La holgura de maquetación no sirve para corregir salvo que alguien esté formado.

### Caso 4: el aviso que llega tarde

Ficticio. Producción sabía desde agosto que el ilustrado C no tendría permisos a tiempo. Lo anotó en su lista y no lo dijo. En octubre comercial anunció a las librerías la fecha de diciembre. Cuando se supo, hubo pedidos que cancelar y una autora ofendida.

Inés no busca culpables. Pregunta por el sistema: el calendario no tenía hito de permisos ni regla de aviso. Añade el hito «permisos confirmados» antes de maquetar, un responsable, y la regla de que cualquier hito vencido se informa en la reunión semanal con su efecto en la fecha de salida. Acuerda con comercial que las fechas no se anuncian a clientes mientras haya un hito crítico pendiente, salvo como provisionales y por escrito.

Tres meses después otro permiso se atrasa. Aparece en la reunión a tiempo, se cambia el orden de dos títulos y la fecha anunciada no se toca.

### Caso 5: ajustar una temporada entera

Ficticio. La suma de septiembre a noviembre pide 410 horas de corrección y la capacidad disponible es de 300, incluida la externa habitual. Inés prepara dos opciones para el comité. La primera mueve dos ensayos sin fecha externa a enero y febrero: libera 86 horas y retrasa ingresos. La segunda conserva las fechas y contrata una correctora para 70 horas: cuesta dinero y exige que alguien dedique unas diez horas a instruirla y revisar.

El comité elige mover un ensayo y contratar para 40 horas. Quedan cuadradas las cuentas con un margen pequeño, así que se fija un punto de control a comienzos de octubre: si para entonces dos hitos van atrasados más de una semana, se mueve el segundo ensayo. La autora afectada recibe la noticia con la nueva fecha y el motivo.

## Práctica

### Taller: tu calendario anual

**Materiales.** Lista de títulos, personas, hoja de cálculo y fechas externas.

**Paso 1, 30 minutos.** Lista todos los trabajos, incluido el fondo.

**Paso 2, 30 minutos.** Define etapas, dependencias y duraciones con su fuente.

**Paso 3, 20 minutos.** Marca fechas externas.

**Paso 4, 45 minutos.** Calcula capacidad disponible por área.

**Paso 5, 45 minutos.** Estima carga mensual y detecta cuellos.

**Paso 6, 30 minutos.** Propón ajustes con costo.

**Paso 7, 20 minutos.** Escribe `calendario-maestro.md`, con supuestos y fecha de revisión.

Para terminar, mueve a propósito la entrega de un manuscrito seis semanas en tu calendario y sigue el efecto celda por celda. Anota qué dependencias tuviste que recordar de memoria: son las que faltan por escribir.

Pide además a alguien de comercial que lea el calendario y marque las fechas que da por prometidas. Si alguna no está respaldada por hitos, acuerden cómo se comunicará hasta entonces.

Deja anotado en el propio archivo qué tres supuestos sostienen el plan y cómo sabrás que dejaron de ser ciertos. Revísalos en la reunión del mes siguiente antes de mirar cualquier fecha.

### Cierre del taller: defender el plan

Presenta el calendario en diez minutos a otra persona como si fuera el directorio. Tiene que poder responder: qué sale, cuándo, qué recurso limita, qué se ha movido y por qué, y qué decisión necesitas. Si la presentación recorre filas en lugar de responder a esas preguntas, resume antes de enviarla.

## Ejercicios

### 1. Dependencias

Ordena diez etapas e indica cuáles solapan. **Criterio de aceptación:** cada flecha tiene razón.

### 2. Capacidad

Calcula la disponible de una persona de 160 horas con 10 por ciento de vacaciones, 15 de reuniones y 10 de imprevistos sobre el total. **Criterio:** muestra la cuenta. **Solución comentada:** 160 menos 16, 24 y 16 dan 104.

### 3. Carga

Con 12 páginas por hora, estima 360 páginas. **Criterio:** 30 horas más consultas y segunda pasada declaradas.

### 4. Cuello

Identifica el de una tabla y propón dos acciones. **Criterio:** una protege el cuello.

### 5. No cabe

Elige entre las cinco respuestas para un caso. **Criterio:** costo y afectados.

### 6. Comunicación

Redacta el aviso de cambio a un autor. **Criterio:** nueva fecha, causa verdadera y qué necesita de él.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Todo se atrasa en octubre | Capacidad teórica | Calcula la disponible |
| Fechas copiadas del año anterior | Sin historia real | Usa duraciones medidas |
| El atraso de un libro arrastra otros | Sin dependencias visibles | Márcalas y vigila la ruta |
| Se presiona a todos | No se ve el cuello | Identifícalo y protégelo |
| Márgenes que desaparecen | Ocultos | Decláralos |
| Nadie conoce el cambio | Falta aviso | Comunicar es un paso |
| El plan no incluye el fondo | Solo novedades | Suma reimpresiones y tareas |

El más dañino es prometer fechas externas antes de mirar capacidad. Lo sigue resolver con horas extra lo que es un problema de plan.

## Autoevaluación

1. ¿Qué ventaja tiene el calendario maestro sobre calendarios sueltos?

<details><summary>Respuesta</summary>

Muestra los choques sobre recursos compartidos.

</details>

2. ¿Qué diferencia hay entre duración y esfuerzo?

<details><summary>Respuesta</summary>

Duración es tiempo de calendario; esfuerzo, horas de trabajo.

</details>

3. ¿Qué es la ruta crítica?

<details><summary>Respuesta</summary>

La cadena de dependencias que fija la fecha mínima; su atraso mueve la publicación.

</details>

4. ¿Qué haces con un cuello de botella?

<details><summary>Respuesta</summary>

Protegerlo, ordenar su cola y después valorar sumar capacidad.

</details>

5. ¿Por qué no planificar al cien por ciento?

<details><summary>Respuesta</summary>

Porque la variabilidad no tiene dónde absorberse y las colas crecen.

</details>

6. ¿Qué respuestas tienes si no cabe?

<details><summary>Respuesta</summary>

Adelantar, mover, reducir alcance, sumar capacidad o cancelar.

</details>

7. ¿Por qué conservar la versión original?

<details><summary>Respuesta</summary>

Para comparar y mejorar estimaciones.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Calendario maestro | master schedule | Vista conjunta de títulos, etapas y recursos |
| Dependencia | dependency | Etapa que espera a otra |
| Ruta crítica | critical path | Cadena que fija la fecha mínima |
| Capacidad | capacity | Trabajo posible en un periodo |
| Carga | workload | Esfuerzo que se pide |
| Cuello de botella | bottleneck | Recurso que limita el flujo |
| Holgura | slack | Tiempo que puede atrasarse sin mover el final |
| Margen | buffer | Reserva para imprevistos |

## Evidencia y criterio de aceptación

El artefacto es `calendario-maestro.md`, con calendario anual, carga por área, cuellos de botella y ajustes.

Lista de verificación:

- Todos los trabajos incluidos.
- Etapas y dependencias visibles.
- Capacidad disponible calculada con supuestos.
- Carga estimada con fuente.
- Cuellos identificados.
- Ajustes con costo, responsable y aviso.
- Fecha de revisión.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Lista de fechas sin capacidad |
| Suficiente | Carga por área y ajustes |
| Sólido | Además, dependencias, márgenes, escenarios y seguimiento |

## Límites

Las estimaciones son aproximaciones y el trabajo creativo varía. Las cifras del caso son inventadas. Las condiciones de jornada y vacaciones dependen de la ley aplicable; esto no es asesoría legal.

Si usas IA para armar o revisar el calendario, verifica sumas y dependencias y no le des datos personales del equipo. Declara el uso.

Haz la hoja accesible: no dependas solo de colores y usa encabezados claros.

### Preguntas frecuentes

**¿Qué herramienta uso?** La que el equipo actualice de verdad; una hoja simple es preferible a un programa abandonado.

**¿Y si las autorías siempre entregan tarde?** Úsalo como dato, pide antes, pacta entregas parciales y planifica con ese rango.

**¿Con cuánta antelación debo planificar?** Con la que exijan las fechas externas y las entregas: en una casa como la del caso, al menos un año en trazo grueso y el trimestre siguiente en detalle. Lo lejano se actualiza cuando haya más información y no se presenta como seguro.

**¿Quién puede cambiar una fecha?** Lo dice el mandato y sus límites. Los responsables de área ajustan dentro de su margen; mover una publicación anunciada suele requerir a la gerencia y avisar a comercial, autoría y proveedores.

**¿Qué hago con un encargo urgente que no estaba en el plan?** Estima su carga, mira qué desplaza y decide quien tiene autoridad. Aceptarlo sin mover nada es elegir que otro título se atrase sin saber cuál.

**¿Cómo evito que el calendario se vuelva un trámite?** Úsalo para decidir. Si en la reunión mensual solo se lee y nadie cambia nada ni pregunta, está mostrando información que no importa o que no se cree. Pregunta en cada revisión qué decisión se necesita esta semana, quién la toma y cuándo. Borra columnas que nadie consulta y añade las que habrían evitado el último atraso.

**¿Se incluye el tiempo de la gerencia?** Sí. Las aprobaciones, el comité, las negociaciones y las revisiones de dirección también tienen capacidad limitada, y con frecuencia son el cuello que nadie anota porque incomoda reconocerlo. Si varias etapas esperan una firma, pon esa firma como hito con fecha, define quién puede sustituirte y reserva en tu agenda los bloques en que se harán las revisiones.

**¿Qué nivel de detalle necesita el directorio?** Poco: los títulos con su mes, el recurso que limita, los riesgos principales y las decisiones que se piden. El detalle semanal queda en la versión de trabajo, disponible si alguien lo pide.

## Fuentes

- Eliyahu M. Goldratt, *The Goal*. Respalda la idea de restricción o cuello de botella. (sugerida, no consultada en esta versión)
- Donald G. Reinertsen, *The Principles of Product Development Flow*. Respalda la relación entre ocupación, colas y holgura. (sugerida, no consultada en esta versión)
- Project Management Institute, *A Guide to the Project Management Body of Knowledge (PMBOK Guide)*. Respalda dependencias, ruta crítica y gestión de recursos. (sugerida, no consultada en esta versión)
- ISO 21502, *Project, programme and portfolio management. Guidance on project management*. Respalda el marco de planificación. (sugerida, no consultada en esta versión)
- Giles Clark y Angus Phillips, *Inside Book Publishing*. Respalda el contexto de calendarios de producción. (sugerida, no consultada en esta versión)

## Conexiones y siguiente paso

Se apoya en Gestión de proyectos y equipos, Calendario de producción y Gestión de proveedores: imprentas, diseño, traducción. Alimenta Indicadores de gestión y tablero directivo.

Un plan cumplido puede publicar igualmente algo que dañe a alguien o a la casa. En Gestión de riesgos editoriales y legales definirás revisiones y responsables antes de publicar.

---

<div align="center">

**[← Clase 38.10](../../38/10/README.md) · [📘 Bloque 38](../../../partes/38-direccion-y-gerencia-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 38.12 →](../../38/12/README.md)**

[⏮ Bloque 37](../../../partes/37-la-editorial-como-empresa.md) · [Bloque 39 ⏭](../../../partes/39-cadena-de-suministro-distribucion-y-ventas.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
