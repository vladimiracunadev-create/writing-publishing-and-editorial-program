<div align="center">

# 📗 Clase 24.25 — Gestión de proyectos editoriales: Notion, Trello, Airtable

**Bloque 24 · Software y producción editorial · clase 25 de 29**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 24.24](../../24/24/README.md) · [📘 Bloque 24](../../../partes/24-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.26 →](../../24/26/README.md)**

[⏮ Bloque 23](../../../partes/23-autopublicacion-y-plataformas-online.md) · [Bloque 25 ⏭](../../../partes/25-tipografia-diseno-y-produccion-fisica.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Jefe/a de proyectos editoriales](../../../roles/jefe-proyectos-editoriales.md) · [Diseñador/a editorial y maquetador/a](../../../roles/disenador-editorial-maquetador.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Director/a de audiolibro y productor/a de audio](../../../roles/director-produccion-audio.md)

## Antes de empezar

En la clase anterior ordenaste archivos. Ahora ordenas trabajo: quién hace qué, para cuándo, con qué material y qué pasa cuando algo se atrasa. En la parte sobre profesiones del libro conociste el calendario de producción y la figura que coordina un título; aquí llevas esas ideas a una herramienta concreta.

El caso conductor es el de Damián Ferreyra, personaje inventado, que coordina la publicación de un libro de ensayos breves en una asociación cultural. Participan la autora, un corrector, una diseñadora y él. Todo se habla por mensajes. A tres semanas de la presentación descubre que la diseñadora esperaba el texto corregido, el corrector esperaba respuestas de la autora y la autora creía que el libro ya estaba en maqueta. Nadie había mentido; nadie tenía la misma foto.

Vas a producir un archivo llamado `tablero-proyecto.md`, con la definición de estados, campos, responsables y fechas de un título de prueba, acompañado del tablero construido en la herramienta que elijas, o en una hoja de cálculo.

No hace falta pagar nada para aprender la lógica. Los planes, límites y precios de Notion, Trello y Airtable cambian, no se consultaron para esta versión y debes revisarlos en sus sitios oficiales, anotando la fecha de consulta.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Descomponer un proyecto editorial en entregables y tareas con un responsable cada una.
2. Definir estados con condiciones de salida verificables.
3. Representar dependencias y calcular hacia atrás desde una fecha de publicación.
4. Distinguir lo que ofrece un tablero, una base de registros y un espacio de páginas.
5. Construir un tablero mínimo y usarlo en un ciclo de seguimiento.
6. Detectar bloqueos y comunicar cambios de fecha a tiempo.
7. Elegir herramienta según el equipo, los datos y la posibilidad de salir de ella.

## Por qué importa

Un libro atraviesa varias manos en un orden que no se puede invertir sin coste. Si se maqueta antes de cerrar la corrección, cada cambio tardío obliga a recomponer páginas. Si el índice se prepara antes de fijar la paginación, hay que rehacerlo. La gestión de proyectos no es burocracia: es respetar esas dependencias y hacer visible dónde se rompen.

También protege a las personas. Cuando los plazos no están escritos, el atraso de una etapa lo absorbe en silencio quien viene al final, casi siempre con noches de trabajo y más errores.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Tareas y entregables | Se divide el proyecto en resultados comprobables | Permite asignar y saber cuándo terminó |
| Estados | Cada etapa tiene entrada y salida | Evita pasar trabajo incompleto |
| Dependencias | Unas tareas esperan a otras | Revela el camino que fija la fecha |
| Responsables | Una persona por tarea | Elimina la suposición de que otro lo hace |
| Seguimiento | Revisión periódica y decisiones | Convierte el tablero en información viva |
| Herramienta | Vistas y datos sobre el mismo trabajo | Debe servir al equipo, no al revés |

## La idea, paso a paso

### Qué es un proyecto editorial

Un **proyecto** es un esfuerzo con principio, fin y un resultado concreto. Publicar un libro lo es. Mantener el catálogo al día no, porque no termina: es una operación continua. La distinción importa porque el proyecto se planifica hacia una fecha y la operación se organiza como rutina.

Dentro del proyecto hay **entregables**, resultados que se pueden mostrar, como el texto corregido aprobado o el archivo de cubierta para imprenta, y **tareas**, las acciones que los producen. «Ver lo de la portada» no es ninguna de las dos. «Enviar tres bocetos de cubierta a la autora» sí es una tarea, y «cubierta aprobada» sí es un entregable.

La prueba para una tarea bien escrita es que dos personas coincidan en si está hecha. Si pueden discutirlo, reescríbela con verbo, objeto y criterio.

### Descomponer sin perderse

Parte del resultado final y pregunta qué necesitas tener antes. Para publicar el libro de ensayos necesitas archivos finales, datos de publicación y materiales de presentación. Para los archivos finales necesitas pruebas aprobadas; para las pruebas, maqueta; para la maqueta, texto corregido y diseño interior aprobado.

No bajes al detalle de cada clic. Una buena tarea dura entre unas horas y unos pocos días. Si dura tres semanas, no sabrás que va mal hasta el final. Si dura cinco minutos, mantener el tablero costará más que el trabajo. Las comprobaciones pequeñas caben en una lista dentro de la tarjeta.

No olvides lo que nadie asigna: pedir el ISBN donde corresponda, reunir permisos de imágenes o citas, redactar la contracubierta, preparar el colofón, cumplir el depósito que exija la ley del país. Esas tareas huérfanas son las que detienen un libro en la última semana.

### Estados con puerta de salida

Un **estado** indica en qué etapa está un título o una tarea. Su utilidad depende de que tenga una **condición de salida**: lo que debe ser cierto para pasar al siguiente.

![Secuencia de seis estados por los que pasa un libro, desde manuscrito recibido hasta publicado, con una condición de salida en cada uno](../../../assets/diagramas/clases/24-25-1.svg)

El flujo muestra seis etapas y, en cada una, la condición que abre la puerta. La conclusión es que mover una tarjeta es afirmar que algo comprobable ocurrió, no que alguien se cansó de esa etapa. La figura deja de valer como secuencia estricta: la cubierta y la campaña suelen avanzar en paralelo con el interior, y una prueba puede devolver el trabajo a corrección.

Damián tenía una etapa implícita llamada «casi listo» para el texto. No tenía condición de salida, así que cada persona la entendía a su modo. Al escribir «corrección termina cuando no queda ninguna consulta abierta y la autora confirma por escrito», la ambigüedad desaparece.

Define también qué significa devolver. Si la diseñadora encuentra el texto incompleto, la tarjeta vuelve a corrección con una nota que dice qué falta. No es un castigo: es registrar dónde está realmente el trabajo.

Algunos equipos añaden un estado «bloqueado». Suele funcionar mejor una marca que no mueva la tarjeta de su etapa, con dos datos: de quién depende y desde cuándo.

### Un responsable, y qué significa

Cada tarea tiene un **responsable**, la persona que responde de que se haga. Puede pedir ayuda o delegar partes, pero es una. Cuando una tarjeta tiene tres nombres, cada uno supone que otro la lleva.

Responsable no es lo mismo que aprobador. La diseñadora es responsable de los bocetos; la autora opina; Damián aprueba según lo que acordó la asociación. Escribe quién aprueba cada entregable antes de empezar, porque los conflictos sobre portadas suelen ser conflictos sobre quién decide.

Con colaboradores externos, aclara además qué acordaron entregar, en qué formato y cuántas rondas de cambios incluye. El tablero recuerda el acuerdo; no lo sustituye.

### Dependencias y fecha hacia atrás

Una **dependencia** existe cuando una tarea no puede empezar, o terminar, hasta que otra lo haga. La cadena más larga de tareas dependientes determina la duración mínima del proyecto: se llama **camino crítico**. Un atraso en ella atrasa la publicación; un atraso fuera de ella puede absorberse, hasta cierto punto.

Para fijar fechas, empieza por el final. Supón que la presentación es el día 30 y que la imprenta, ficticia en este ejemplo, pide diez días hábiles. Los archivos deben salir antes del día 14, con un margen para rechazos. Las pruebas necesitan su revisión antes de eso, y así hasta el día de hoy. Si el cálculo cae en el pasado, lo sabes el primer día, cuando aún puedes elegir: mover la presentación, reducir alcance o buscar otro proveedor.

El **margen** es tiempo reservado para lo imprevisto. No lo repartas escondido dentro de cada tarea, porque se consume sin que nadie lo vea. Ponlo como bloque visible antes de los hitos y decide quién puede gastarlo.

Los plazos ajenos se preguntan, no se suponen. Cuánto tarda una imprenta, una plataforma en revisar un archivo o una agencia en asignar un identificador varía y cambia; confirma con cada una y anota la fecha de la consulta.

### Tres formas de mirar el mismo trabajo

![Comparación de tres formas de organizar el trabajo: tablero de tarjetas, base de registros relacionados y páginas de documentos](../../../assets/diagramas/clases/24-25-2.svg)

La comparación describe el centro de gravedad de cada enfoque. Un tablero de columnas y tarjetas, el que popularizó la práctica kanban y que Trello ofrece como vista principal, responde «¿dónde está cada cosa?». Una base de registros como Airtable responde «¿qué títulos cumplen estas condiciones y con qué se relacionan?». Un espacio como Notion combina páginas de texto con bases y vistas, y sirve cuando la documentación y las tareas deben estar juntas. La conclusión es que se elige por la pregunta que más haces. La figura deja de valer como descripción exhaustiva: las tres ofrecen varias vistas y funciones que cambian con el tiempo.

El mismo registro puede verse como tablero, tabla, calendario o lista. Esto es lo valioso: el dato se escribe una vez y cada persona mira lo suyo. La diseñadora filtra sus tarjetas; Damián mira el calendario; la autora ve solo lo que espera su respuesta.

Una hoja de cálculo también sirve. Tiene menos automatismos y ninguna vista de tarjetas, pero la mayoría ya sabe usarla y se exporta sin drama. Elegir lo más simple que responda tus preguntas es una buena decisión.

### Campos: los justos

Para un título de prueba bastan: nombre de la tarea, entregable al que pertenece, estado, responsable, fecha comprometida, dependencia, marca de bloqueo y enlace al material. El enlace apunta al archivo en tu sistema de activos; no adjuntes copias en la tarjeta, porque enseguida habrá dos versiones.

Cada campo adicional debe ganarse su sitio. ¿Qué decisión tomarás con él? «Prioridad» con cinco niveles suele acabar con todo en el más alto. «Horas estimadas» solo sirve si alguien compara después con las reales.

En una base con varias tablas, separa títulos, tareas y personas, y relaciónalas. Así el nombre de la autora se escribe una vez. Es potente y pide más diseño inicial; para un solo libro, una tabla basta.

### Limitar lo que está en curso

Cuando todo está empezado, nada termina. Poner un **límite de trabajo en curso**, por ejemplo dos títulos a la vez en corrección porque hay un solo corrector, hace visible el cuello de botella. Si llega un tercero, la conversación obligada es qué se pospone, y ocurre antes de que el atraso se descubra solo.

No es una ley. En un equipo de voluntarios con disponibilidad irregular, el límite puede expresarse en horas semanales que cada persona declara. Lo importante es que la capacidad aparezca en la planificación.

### El ritmo de seguimiento

![Ciclo semanal de cuatro pasos: actualizar tarjetas, detectar bloqueos, decidir prioridades y comunicar acuerdos](../../../assets/diagramas/clases/24-25-3.svg)

El ciclo muestra que el tablero no se mantiene solo: se actualiza, se miran los bloqueos, se decide y se comunica, y vuelve a empezar. La conclusión es que la reunión útil habla de lo detenido y de las decisiones, no recita avances. La figura deja de valer en equipos que no pueden reunirse; entonces el mismo ciclo se hace por escrito con un día fijo para actualizar.

Media hora semanal suele bastar para un título. Las preguntas son tres: qué está bloqueado, qué fecha peligra y qué decisión hace falta. Cada respuesta termina en una acción con nombre y fecha.

Cuando una fecha cambia, no la sobrescribas sin rastro. Anota la anterior, la nueva y el motivo. Al cerrar el proyecto, esa historia enseña dónde fallan tus estimaciones.

### Avisos y mensajes

El tablero no reemplaza la conversación; la ordena. Acuerda dónde se pregunta y dónde se registra. Una regla sencilla: se puede hablar en cualquier canal, pero lo que cambia una fecha, un alcance o una aprobación se escribe en la tarjeta. Si no está ahí, no está decidido.

Las notificaciones automáticas ayudan hasta que son tantas que se silencian. Activa pocas: asignación, mención y fecha próxima.

Los automatismos de la herramienta, como mover una tarjeta al marcar una lista, son útiles cuando reflejan una condición real. Si la tarjeta avanza porque se marcó una casilla que nadie comprobó, el tablero miente más rápido.

### Privacidad, acceso y salida

Un tablero acumula datos personales, borradores, precios y conversaciones. Decide quién entra, con qué permisos y cuándo se le retira. Un tablero público por descuido expone a la autora. No guardes en tarjetas contraseñas, datos bancarios ni documentos de identidad.

Antes de adoptar una herramienta, exporta una prueba y mira qué sale: ¿las relaciones, los comentarios, los adjuntos? Si al dejar el servicio solo recuperas una lista de títulos, sabes a qué te comprometes. Guarda una exportación periódica junto con tus copias de seguridad.

### Cuando el sistema estorba

Las señales son claras: las reuniones tratan sobre el tablero y no sobre el libro, hay campos vacíos en casi todas las tarjetas, las personas llevan su propia lista aparte o alguien dedica horas a ponerlo al día por los demás. La respuesta es quitar, no añadir. Vuelve a los estados, al responsable, a la fecha y al bloqueo.

Un buen tablero se entiende en un minuto por alguien que llega nuevo. Si necesita un manual largo, está modelando una organización que no existe.

### La reunión de arranque

Antes de la primera tarjeta conviene una conversación con una agenda corta. Se acuerda qué se va a publicar, en qué formatos, para qué fecha y por qué esa fecha. Se pregunta a cada persona cuánto tiempo tiene disponible por semana y qué semanas no estará. Se decide quién aprueba cada entregable y qué pasa si no responde en el plazo.

La disponibilidad real es el dato que más se omite. Un plan puede ser impecable y suponer jornadas completas de alguien que dedica cuatro horas a la semana. Si la corrección de un libro requiere cuarenta horas, en ese ritmo son diez semanas, por muy corta que parezca la tarea en el tablero. Distingue siempre **esfuerzo**, las horas de trabajo, de **duración**, el tiempo de calendario.

Las estimaciones deben venir de quien hará la tarea, con una pregunta concreta: «¿cuándo me lo puedes devolver, sabiendo lo demás que tienes?». Pide además un supuesto: «contando con que el texto llegue sin imágenes pendientes». Cuando el supuesto falle, la conversación sobre la nueva fecha no empieza de cero.

Deja escrito en una página lo acordado. Ese documento, a veces llamado acta de arranque, es corto y se revisa cuando algo grande cambia: el formato, el presupuesto, la fecha o una persona.

### Alcance y cambios

El **alcance** es lo que el proyecto incluye. Crece de a poco: un prólogo más, unas fotografías, una edición en otra lengua. Cada añadido parece pequeño y arrastra tareas que nadie calculó, como permisos, pies de foto, textos alternativos, maqueta y una nueva revisión.

No se trata de prohibir cambios, sino de que tengan precio visible. Ante una propuesta, responde tres cosas: qué tareas nuevas implica, qué fecha mueve y qué se podría quitar para compensar. Quien decide lo hace entonces con la información completa.

Damián recibe a mitad de proyecto la idea de añadir doce fotografías. Anota las tareas que nacen, comprueba que el permiso de cuatro imágenes no está claro y propone incluirlas en una segunda edición digital. La respuesta puede ser sí o no; lo que evita es el «claro, mándalas» que descubre su coste en la semana de imprenta.

### Riesgos

Un **riesgo** es algo que puede pasar y afectaría al proyecto. Una lista de cinco líneas basta: qué puede ocurrir, cómo lo sabrías pronto, qué harías y quién vigila. Para un libro pequeño suelen aparecer los mismos: una persona clave que no puede continuar, un permiso que no llega, un proveedor con plazos más largos, un archivo perdido, pruebas que vuelven con más cambios de los previstos.

La señal temprana es lo valioso. «Permiso de la fotografía sin respuesta a los diez días» activa la búsqueda de una alternativa mientras aún hay tiempo. Sin señal, el riesgo se convierte en problema el día de la entrega.

No confundas la lista de riesgos con una colección de preocupaciones. Si no harías nada ante uno, no hace falta vigilarlo.

### Varios títulos a la vez

Con un solo libro, el tablero muestra etapas. Con cinco, muestra competencia por las mismas personas. La vista útil pasa a ser la carga: cuántas tareas tiene cada responsable en las próximas semanas. Ahí se ve que dos maquetas caen en los mismos días, aunque cada calendario por separado fuera razonable.

Para ese caso ayudan las plantillas de proyecto: el mismo conjunto de tareas y dependencias que se copia para cada título nuevo y luego se ajusta. Ahorra olvidos. Revisa la plantilla al cerrar cada libro, añadiendo lo que faltó y quitando lo que nunca se usó.

### Cerrar el proyecto

Un proyecto se cierra a propósito. Se comprueba que los archivos finales están en el sistema de activos con su estado, que los pagos y ejemplares comprometidos están anotados para quien los gestione, que los accesos de colaboradores se retiraron y que el tablero se archiva.

Después, media hora de revisión con dos preguntas: qué fecha estimamos peor y qué haríamos distinto. Se habla de procesos, no de culpas. Si la corrección tardó el doble porque las consultas se acumularon sin respuesta, la mejora es concreta: en el próximo libro se responden por tandas cada semana. Anótalo en la plantilla, que es el único lugar donde la lección se aplicará sola.

### Aprobaciones y silencios

Muchos atrasos no ocurren porque alguien trabaje despacio, sino porque algo espera una respuesta. Una muestra enviada y no contestada, una portada «que todos están mirando», una consulta que la autora piensa responder el fin de semana. En el tablero, esas esperas conviene verlas como tareas con fecha y responsable, igual que las demás: «aprobar la muestra» es trabajo de quien aprueba.

Acuerda desde el principio qué significa el silencio. Que una falta de respuesta equivalga a aprobación es cómodo y peligroso, porque puede publicar algo que nadie miró. Es más seguro que el silencio active un aviso y, pasado otro plazo, una llamada o una decisión sobre la fecha final. Pide la respuesta en una forma concreta: «aprobado» o una lista de cambios numerados, en el mismo sitio donde se envió.

Cuando quien aprueba es un grupo, como la junta de una asociación, nombra a una persona que recoja las opiniones y entregue una sola respuesta. Seis comentarios contradictorios sobre una portada no son una decisión, y la diseñadora no debería tener que arbitrar entre ellos.

### Indicadores que ayudan y que engañan

Algunas herramientas dibujan gráficos de avance. Con un solo libro, el porcentaje de tarjetas cerradas dice poco: diez tareas pequeñas terminadas no compensan una maquetación que no empezó. Es más informativo mirar tres cosas sencillas: cuántas fechas comprometidas se cumplieron en la última semana, cuánto margen queda antes del siguiente hito y cuál es la tarjeta bloqueada más antigua.

No uses el tablero para vigilar personas. Si cada movimiento se interpreta como medida de rendimiento, la gente dejará de marcar bloqueos y de admitir retrasos, que es justo la información que necesitas. Un equipo que puede escribir «no voy a llegar» a tiempo vale más que un tablero impecable.

### Escribir para quien no estuvo

Las tarjetas se leen semanas después, a veces por alguien que se incorpora. Una nota que dice «según lo hablado» no informa a nadie. Escribe lo decidido, quién lo decidió y la fecha, con las frases suficientes para entenderlo sin contexto.

Lo mismo vale para el traspaso. Si una persona deja el proyecto, el tablero debería permitir que otra continúe: qué está hecho, dónde están los archivos vigentes, qué espera respuesta y qué se prometió a terceros. Haz la prueba antes de necesitarla. Pide a alguien ajeno que lea el tablero cinco minutos y explique en qué punto está el libro. Lo que no pueda explicar es lo que hoy solo está en tu cabeza.

### Proveedores y colaboradores externos

Parte del trabajo de un libro ocurre fuera del equipo: la imprenta, quien asigna identificadores, una plataforma de distribución, un traductor. No van a mover tus tarjetas, así que alguien de dentro debe representarlos en el tablero. La tarea no es «imprimir», que no está en tu mano, sino «enviar archivos a imprenta» y después «confirmar recepción y fecha de entrega».

Pide por escrito lo que condiciona tu calendario: qué necesita recibir el proveedor, en qué especificaciones, cuánto tarda desde que todo está correcto y qué pasa si rechaza un archivo. Ese último caso es el que rompe planes, porque el plazo suele empezar a contar de nuevo. Registra la respuesta en la tarjeta con la fecha en que la recibiste.

Con las personas que colaboran por encargo, el tablero debe reflejar también las rondas acordadas. Si el acuerdo incluye dos rondas de cambios en la cubierta y ya van dos, la siguiente petición es una conversación sobre alcance antes de ser una tarea. Mostrar el recuento en la tarjeta evita que se descubra cuando llega una factura o un malestar.

Decide además qué verá la persona externa. Invitarla al tablero completo le enseña conversaciones y datos que quizá no le correspondan. A menudo es mejor enviarle su encargo con fecha y material, y que alguien actualice su tarjeta al recibir noticias.

## Ejemplo guiado

El proyecto, las personas, los plazos y los textos son ficticios.

Damián reúne al equipo una hora. No abre ninguna herramienta todavía. Escribe el resultado: «libro de ensayos impreso y EPUB disponibles en la presentación». Pide a cada persona qué necesita recibir para empezar lo suyo y qué entrega. De ahí salen las dependencias.

Antes, el estado del proyecto según los mensajes:

> «Ya casi estoy con la corrección, me faltan unas cositas.» &emsp; «Cuando tengas el texto me avisas.» &emsp; «¿Entonces ya se está diseñando?»

Después, las tarjetas:

| Tarea | Responsable | Fecha | Depende de | Condición de hecho |
| --- | --- | --- | --- | --- |
| Responder 14 consultas | Autora | día 3 | — | Cada consulta con respuesta |
| Cerrar corrección | Corrector | día 5 | consultas | Archivo sin consultas abiertas |
| Muestra de interior | Diseñadora | día 4 | — | Ocho páginas enviadas |
| Aprobar muestra | Damián | día 6 | muestra | Sí por escrito o lista de cambios |
| Maquetar libro | Diseñadora | día 11 | corrección y muestra | Pruebas en PDF |
| Revisar pruebas | Autora y corrector, coordina corrector | día 14 | maqueta | Una sola lista consolidada |
| Archivos finales | Diseñadora | día 17 | pruebas | Pasan el control acordado |

La muestra de interior no depende de la corrección: puede adelantarse con dos ensayos ya cerrados. Eso libera varios días del camino crítico. La revisión de pruebas tiene dos participantes y un solo coordinador, que entrega una lista única.

Damián calcula hacia atrás desde la imprenta, que confirmó diez días hábiles, y descubre que no queda margen. Lo dice ese mismo día. La asociación decide presentar con una tirada corta de impresión digital y el EPUB, y pedir la tirada mayor después. No es la solución soñada; es una decisión tomada a tiempo.

La semana siguiente la autora no respondió las consultas. La tarjeta queda marcada como bloqueada desde el día 3. En el seguimiento no se discute la culpa: se acuerda una llamada de una hora para resolver las consultas juntos. Damián anota el cambio:

> Cerrar corrección: día 5 pasa a día 7. Motivo: consultas resueltas en llamada el día 6. Efecto: maquetación pasa a empezar el 8; se consume margen de revisión.

El tablero no hizo el trabajo. Hizo que el atraso se viera dos días después de producirse y no dos semanas.

### Contraste: el mismo atraso sin tablero

Imagina la misma situación gestionada solo con mensajes. Damián pregunta a la autora cómo va, ella responde que bien, el corrector espera sin insistir porque no quiere molestar y la diseñadora reserva la semana que creía acordada. Cuando el texto llega, esa semana ya pasó y tiene otro encargo. Nadie tomó una mala decisión a sabiendas: faltó un lugar donde la espera fuera visible y tuviera fecha.

Con la tarjeta bloqueada, en cambio, el aviso a la diseñadora sale en cuanto se sabe que el texto se mueve. Ella puede reorganizarse o decir que la nueva fecha no le sirve, y entonces hay todavía margen para hablarlo. Este es el criterio para juzgar tu tablero: no cuántas funciones tiene, sino con cuántos días de ventaja te entera de un problema.

Esa medida también sirve para decidir qué quitar. Si un campo o un estado nunca ha adelantado una noticia ni cambiado una decisión, prescinde de él en el siguiente libro y observa si alguien lo echa de menos.

## Práctica

### Materiales

Una herramienta de tableros o una hoja de cálculo, el título de prueba del bloque, un calendario y una persona que haga de colaboradora, aunque sea de forma simulada.

### Pasos y tiempos

**1. Resultado (10 minutos).** Escribe en una frase qué habrá al terminar y para qué fecha.

**2. Entregables (20 minutos).** Lista entre cinco y ocho y quién aprueba cada uno.

**3. Tareas (25 minutos).** Descompón en tareas de horas o pocos días con criterio de hecho.

**4. Dependencias y fechas (30 minutos).** Dibuja la cadena, calcula hacia atrás, marca el camino crítico y un margen visible.

**5. Tablero (25 minutos).** Construye estados con condiciones de salida y carga las tarjetas.

**6. Simulación (20 minutos).** Introduce un atraso y una devolución. Ejecuta el ciclo de seguimiento y registra las decisiones.

**7. Salida (10 minutos).** Exporta los datos y anota qué se conserva y qué se pierde.

### Entregables

`tablero-proyecto.md`, la exportación del tablero y una captura o tabla del estado tras la simulación.

## Ejercicios

**Ejercicio 1. Reescribir tareas.** Convierte «portada», «ver lo del ISBN» y «correcciones» en tareas comprobables. Criterio: verbo, objeto, responsable y condición. Pista: cada una puede ser más de una tarea.

**Ejercicio 2. Condiciones de salida.** Escribe la de «diseño aprobado» y la de «publicado». Criterio: otra persona puede decir sí o no sin consultarte.

**Ejercicio 3. Camino crítico.** Con las tareas A (3 días), B (5 días, tras A), C (2 días, tras A) y D (1 día, tras B y C), di la duración mínima y qué puede atrasarse. Solución comentada: la cadena A, B, D suma 9 días; C puede atrasarse hasta 3 sin mover el final, si nada más cambia.

**Ejercicio 4. Recorte.** Tu tablero tiene catorce campos. Deja los necesarios y justifica cada uno. Criterio: cada campo sostiene una decisión concreta.

**Ejercicio 5. Comunicar un atraso.** Redacta en menos de ochenta palabras el aviso de un cambio de fecha. Criterio: qué cambia, por qué, qué efecto tiene y qué se necesita decidir.

**Ejercicio 6. Elegir herramienta.** Compara dos opciones para un equipo de cuatro personas con una prueba real. Criterio: tabla con tiempo de aprendizaje, vistas necesarias, coste consultado con fecha y prueba de exportación.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Tarjetas que nunca se cierran | Tareas sin criterio de hecho | Reescribir con condición verificable |
| Todos creían que otro lo hacía | Varios responsables o ninguno | Una persona por tarea |
| El atraso aparece al final | Tareas demasiado grandes y sin revisión | Dividir y revisar bloqueos cada semana |
| Se maqueta un texto que aún cambia | Dependencia ignorada | Exigir la condición de salida antes de pasar |
| El tablero está desactualizado | Nadie tiene rutina para moverlo | Día fijo y campos mínimos |
| No se sabe qué versión usar | Adjuntos copiados en tarjetas | Enlazar al archivo vigente |

El error más costoso es planificar hacia delante sin mirar la fecha final: produce calendarios cómodos que no llegan. El más común es confundir tener una herramienta con tener un acuerdo sobre cómo se usa.

## Autoevaluación

**1. ¿Qué diferencia hay entre entregable y tarea?**

<details><summary>Respuesta</summary>

El entregable es un resultado comprobable; la tarea es la acción que lo produce. Se aprueban los primeros y se asignan las segundas.

</details>

**2. ¿Para qué sirve la condición de salida de un estado?**

<details><summary>Respuesta</summary>

Para que mover una tarjeta signifique lo mismo para todos y no pase trabajo incompleto a la etapa siguiente.

</details>

**3. ¿Qué es el camino crítico?**

<details><summary>Respuesta</summary>

La cadena más larga de tareas dependientes. Fija la duración mínima; un atraso en ella mueve el final.

</details>

**4. ¿Por qué el margen debe ser visible?**

<details><summary>Respuesta</summary>

Porque escondido dentro de cada tarea se consume sin decisión. Visible, se sabe cuánto queda y quién puede usarlo.

</details>

**5. ¿Cuándo basta una hoja de cálculo?**

<details><summary>Respuesta</summary>

Cuando hay pocos títulos y personas y las preguntas se responden con filtros. La herramienta más simple que funciona es preferible.

</details>

**6. ¿Qué haces con una tarea bloqueada?**

<details><summary>Respuesta</summary>

Anotas de quién depende y desde cuándo, y decides una acción concreta: preguntar, reunirse, reasignar o cambiar fechas y comunicarlo.

</details>

**7. ¿Qué compruebas antes de adoptar un servicio en línea?**

<details><summary>Respuesta</summary>

Permisos, privacidad, coste vigente con fecha de consulta y qué datos puedes exportar y en qué formato.

</details>

**8. Tu equipo lleva listas paralelas. ¿Qué indica?**

<details><summary>Respuesta</summary>

Que el tablero no les sirve o les cuesta demasiado. Hay que preguntar qué necesitan ver y simplificar.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Entregable | deliverable | Resultado concreto y comprobable de una parte del proyecto |
| Estado | status | Etapa en que se encuentra una tarea o un título |
| Condición de salida | exit criterion | Lo que debe cumplirse para pasar de etapa |
| Dependencia | dependency | Relación por la que una tarea espera a otra |
| Camino crítico | critical path | Cadena de tareas que fija la duración mínima |
| Margen | buffer | Tiempo reservado para imprevistos |
| Trabajo en curso | work in progress | Tareas empezadas y no terminadas |
| Tablero kanban | kanban board | Vista de columnas por etapa con tarjetas |
| Bloqueo | blocker | Impedimento que detiene una tarea |

## Evidencia y criterio de aceptación

El artefacto es `tablero-proyecto.md` con el tablero de un título de prueba. Lista de verificación:

- Cada tarea tiene un responsable, una fecha y un criterio de hecho.
- Los estados tienen condiciones de salida.
- Las dependencias y el camino crítico están identificados.
- Hay margen visible.
- Se simuló un atraso y se registró la decisión.
- Los materiales están enlazados, no duplicados.
- Se probó la exportación.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Lista de tareas sin responsables, fechas o condiciones |
| Suficiente | Tablero completo y coherente para un título |
| Sólido | Calculado hacia atrás, probado con un atraso y simplificado tras el uso |

## Límites

No se enseña dirección de proyectos certificada, presupuestos, contratación ni la gestión de un programa de muchos títulos. Las metodologías mencionadas se presentan como ideas útiles, sin seguirlas en todo su rigor.

Los plazos de cada proveedor y las funciones de cada herramienta cambian y se verifican en la fuente. Las obligaciones legales, como identificadores o depósitos, dependen del país y de la ley aplicable; no es asesoría legal. Considera la accesibilidad de la herramienta para todo el equipo, incluido su uso con teclado y lector de pantalla, y no confíes solo en colores para marcar estados. Si usas funciones de IA del servicio para resumir o planificar, revisa qué datos procesa, comprueba sus fechas y declara el uso.

### Preguntas frecuentes

**¿Necesito un tablero si trabajo solo?** Una lista con estados y fechas ayuda igual, sobre todo para ver dependencias con terceros.

**¿Cada libro un tablero?** Con pocos títulos, un tablero común con filtro por título permite ver la carga de cada persona.

## Fuentes

- Documentación oficial de Trello: respalda el modelo de tableros, listas y tarjetas (oficial; verificada: https://trello.com/guide/trello-101; consultada el 2026-12-25).
- Documentación oficial de Airtable: respalda el modelo de bases, tablas, relaciones y vistas (oficial; verificada: https://support.airtable.com/articles/1747995963-introduction-to-airtable-basics , https://support.airtable.com/articles/1484376934-understanding-linked-record-relationships-in-airtable , https://support.airtable.com/articles/5189551686-getting-started-with-airtable-views; consultada el 2026-12-25).
- Documentación oficial de Notion: respalda el modelo de páginas y bases de datos (oficial; verificada: https://www.notion.com/help/what-is-a-database; consultada el 2026-12-25).
- Project Management Institute, A Guide to the Project Management Body of Knowledge: respalda las nociones de entregable, dependencia y camino crítico (ficha confirmada: https://lccn.loc.gov/2017032505; consultada el 2026-12-25; contenido no consultado).
- David J. Anderson, Kanban: respalda el tablero por etapas y los límites de trabajo en curso (ficha confirmada: https://archive.org/details/kanbansuccessful0000ande; consultada el 2026-12-25; contenido no consultado).

## Conexiones y siguiente paso

Se apoya en Sistemas de gestión editorial y DAM, donde están los materiales que aquí enlazas, y en Calendario de producción y Editor de producción y gestor de proyectos, de la parte sobre profesiones del libro.

El momento en que más se rompe la coordinación es cuando dos personas tocan el mismo texto. La siguiente clase, Colaboración y control de cambios, establece las reglas para que ningún cambio se pierda ni se aplique dos veces.

---

<div align="center">

**[← Clase 24.24](../../24/24/README.md) · [📘 Bloque 24](../../../partes/24-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.26 →](../../24/26/README.md)**

[⏮ Bloque 23](../../../partes/23-autopublicacion-y-plataformas-online.md) · [Bloque 25 ⏭](../../../partes/25-tipografia-diseno-y-produccion-fisica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
