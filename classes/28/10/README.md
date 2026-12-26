<div align="center">

# 📗 Clase 28.10 — Plataformas editoriales: OJS y otras

**Bloque 28 · Publicación científica y editorial académica · clase 10 de 30**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 28.09](../../28/09/README.md) · [📘 Bloque 28](../../../partes/28-publicacion-cientifica-y-editorial-academica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 28.11 →](../../28/11/README.md)**

[⏮ Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [Bloque 29 ⏭](../../../partes/29-revistas-y-publicaciones-seriadas.md)

</div>

---

**Roles que más usan esta parte:** [Divulgador/a científico](../../../roles/divulgador-cientifico.md) · [Editor/a académico y científico](../../../roles/editor-academico-cientifico.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md)

## Antes de empezar

Ya sabes qué decisiones toman autores, revisores y editores. Hasta ahora las imaginaste en correos y documentos sueltos. Hoy entran en una herramienta: una plataforma que guarda quién es cada persona, qué puede ver, en qué etapa está cada manuscrito, qué mensajes se enviaron y qué versión es la vigente.

El caso conductor es ficticio. La Escuela de Humanidades de una universidad inventada quiere lanzar «Cuadernos del Litoral», una revista semestral de historia y geografía local. La profesora Rayén Curiñanco será la editora. Tiene dos revisores de confianza, un corrector con medio tiempo y ninguna experiencia en software editorial. Hasta ahora recibían artículos por correo, y en el último número perdieron el informe de un revisor y publicaron la versión equivocada de una figura.

Vas a producir una revista de prueba configurada, o una simulación documentada si no puedes instalar nada, con secciones, roles y un envío de prueba, y el archivo `configuracion-revista.md` que explica cada decisión.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar para qué sirve una plataforma editorial y qué no resuelve por sí sola.
2. Describir los roles principales y sus permisos, con su relación con las etapas del flujo.
3. Planificar la configuración de una revista: secciones, formularios, políticas y mensajes.
4. Ejecutar un envío de prueba de extremo a extremo y registrar los fallos.
5. Proteger la revisión anónima, los datos personales y las copias de seguridad.
6. Comparar opciones de alojamiento y sus costos en tiempo y dependencia.
7. Relacionar la plataforma con metadatos, identificadores y depósito.

## Por qué importa

El correo y las carpetas compartidas funcionan para tres artículos al año, hasta que dejan de hacerlo. Un adjunto se pierde, dos personas editan versiones distintas, el nombre de un revisor viaja en el archivo que recibe el autor, una decisión queda sin registrar. Una plataforma no vuelve buena a una revista, pero hace que las reglas sean visibles y que los errores sean más difíciles.

El riesgo inverso es instalar la herramienta y creer que el trabajo está hecho. Una revista con diez roles mal asignados, mensajes sin traducir y políticas vacías funciona peor que una hoja de cálculo bien llevada. Lo que importa es configurar con un flujo pensado, probarlo antes de abrir envíos y mantenerlo.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Roles | Permisos ligados a funciones | Evitan que cada cual vea lo que no debe |
| Etapas | El manuscrito avanza con estados | Permiten saber qué falta |
| Secciones | Agrupan tipos con reglas propias | Ajustan el proceso a cada contribución |
| Plantillas de correo | Mensajes consistentes | Reducen olvidos y errores de tono |
| Metadatos | Datos estructurados del artículo | Alimentan índices y buscadores |
| Mantenimiento | Actualizaciones y copias | Sin ello la revista es frágil |

## La idea, paso a paso

### Qué es una plataforma editorial

Una **plataforma editorial** es un sistema que gestiona el ciclo de vida de una publicación: recibir envíos, organizar la evaluación, preparar la producción y publicar en línea. La más conocida en muchas revistas académicas, sobre todo institucionales, es **Open Journal Systems**, abreviada OJS, un programa de código abierto desarrollado por el Public Knowledge Project. El mismo proyecto ofrece otros programas, como uno para libros.

Existen sistemas comerciales usados por grandes editoriales y servicios que integran el envío con la producción. Sus nombres y funciones cambian; no los enumeraremos. Lo que aprenderás aquí sobre roles, etapas y pruebas sirve en cualquiera.

**Límite.** Una plataforma no decide, no corrige ni verifica la verdad de nada. No sustituye una política de revisión ni una persona que responda. Tampoco garantiza preservación: eso exige medidas aparte.

### Cómo se organiza el trabajo en OJS

La documentación de la versión 3.5 describe roles con distintos niveles de permiso. Los nombres pueden cambiarse y la configuración varía, así que comprueba la tuya. La lógica es la siguiente.

El **administrador del sitio** se ocupa de la instalación entera, que puede albergar varias revistas. Los **gestores de la revista**, entre ellos quien edita la revista y quien dirige la producción según cómo se configure, acceden a todo el flujo y a los ajustes. Los **editores de sección** y editores invitados pueden usar el flujo editorial pero no cambiar ajustes de la revista. Los **asistentes** ven solo las etapas asignadas a su función: corrector, diseñador, maquetador, corrector de pruebas, indizador y otros. Los **revisores** acceden a la revisión solo cuando se les asigna. Los **autores** hacen envíos. Los **lectores** ven la parte pública, el nivel mínimo que tiene toda persona registrada.

La razón de fondo es el principio de **menor privilegio**: cada persona con el acceso que necesita para su tarea y no más. Un corrector no necesita ver los informes de revisión; un revisor no necesita ver los otros informes antes de entregar el suyo, ni, en un modelo anónimo, el nombre del autor.

**Ejemplo.** En «Cuadernos del Litoral», Rayén es gestora de la revista; su colega de geografía es editora de sección; el corrector entra como asistente en la etapa de corrección; los dos especialistas figuran como revisores y solo aparecen en los envíos que se les asignan. El administrador es el técnico del área de informática.

### Las etapas del manuscrito

![Cinco etapas de un envío en una plataforma editorial: envío, revisión, corrección, producción y publicación con sus responsables](../../../assets/diagramas/clases/28-10-1.svg)

El flujo muestra las etapas que recorre un envío. Las guías de distintas versiones las agrupan de forma algo distinta: en la de usuarios de la versión 3.5 aparecen como envío y revisión, corrección y producción, mientras que versiones anteriores separan envío y revisión. Comprueba la que instales. Lo relevante es que cada etapa tiene responsables, archivos propios y un punto de decisión para pasar a la siguiente. El diagrama deja de valer si la revista publica antes de revisar o si parte del trabajo ocurre fuera de la plataforma, caso en que hay que registrar lo que pase allí.

En la etapa de **envío**, el autor acepta las condiciones, elige la sección, sube archivos y rellena metadatos. Una persona comprueba que esté completo y asigna un editor. En la **revisión**, se invita a revisores, se fijan plazos, se reciben informes y el editor decide: aceptar, pedir revisiones, reenviar a otra ronda, rechazar. En la **corrección**, el corrector trabaja sobre la versión aceptada, el autor revisa las dudas y se fija el texto. En la **producción**, se maqueta y se generan las **galeradas**, los archivos finales que verá el público, como PDF o HTML; el autor y un corrector de pruebas las revisan. En la **publicación**, se asigna el artículo a un número o a publicación continua, se completan metadatos y se hace público.

### Configurar en orden

![Cinco capas de configuración de una revista desde los datos de la publicación hasta un envío de prueba que verifica todo](../../../assets/diagramas/clases/28-10-2.svg)

Las capas ordenan el trabajo de puesta en marcha: no tiene sentido ajustar plantillas de correo antes de saber quién interviene, ni abrir envíos antes de probarlos. La figura no muestra la instalación técnica, que va por debajo de todo, ni el mantenimiento, que no termina nunca.

**Identidad.** Nombre de la revista, descripción del enfoque y alcance, idiomas, dirección de contacto, número de identificación de la publicación cuando se obtenga, equipo editorial y políticas visibles: revisión, acceso abierto, licencia, ética, envíos, cargos. Una página de políticas incompleta es el primer defecto que ve un autor atento o un directorio.

**Personas y roles.** Se registra a cada persona con su correo institucional y se le invita con el rol correspondiente. Con la versión 3.5, según su documentación, la asignación de roles funciona mediante invitaciones que la persona acepta; para eso el servidor debe poder enviar correo, algo que configura quien administra. Se revisan los permisos cada cierto tiempo y se retira el rol a quien ya no participa.

**Secciones y formularios.** Una **sección** agrupa un tipo de contribución, como artículos, reseñas o notas, con sus reglas: si lleva revisión por pares, qué datos se piden, qué extensión se admite, quién la gestiona. No crees secciones que no vayas a usar. Los formularios de revisión pueden guiar al revisor con preguntas sobre aporte, métodos, claridad y recomendación.

**Flujo y mensajes.** Se define el modelo de revisión, por ejemplo doble anónimo, los plazos de respuesta y de informe, los recordatorios y las plantillas de correo. Lee cada plantilla antes de usarla: suelen venir en inglés o con un tono que no es el de tu revista. Traduce, adapta y prueba que las variables se rellenen con los nombres correctos.

**Prueba de extremo a extremo.** La verás abajo.

### Revisión anónima en la plataforma

La plataforma puede ocultar identidades en la interfaz, pero no lee dentro de tus archivos. Si el documento subido lleva el nombre del autor en el texto, en las propiedades o en el nombre del archivo, el revisor lo verá. La comprobación que aprendiste al preparar un manuscrito es ahora tarea de la revista: antes de enviar el archivo a un revisor, alguien lo abre y revisa. Lo mismo con los informes: un revisor puede firmar sin querer en las propiedades de un documento con comentarios.

### Metadatos: el trabajo silencioso

Los campos de título, resumen, autores, afiliaciones, identificadores de investigador, palabras clave, financiación, referencias y licencia forman los metadatos del artículo. De ellos se alimentan los buscadores, los directorios y los registros de identificadores. Un error aquí se multiplica. La regla es revisar los metadatos al recibir el envío y otra vez antes de publicar, contra la versión final del texto, porque los autores cambian títulos y resúmenes en la revisión.

OJS puede conectarse con servicios de identificadores y de exportación mediante módulos, llamados **complementos**; la disponibilidad depende de la versión y de los acuerdos que la revista tenga, por ejemplo con una agencia de DOI. No asumas que un DOI se crea solo: hace falta un registro y un depósito.

### Alojamiento y mantenimiento

![Comparación entre instalar la plataforma por cuenta propia y usar un servicio de alojamiento con soporte](../../../assets/diagramas/clases/28-10-3.svg)

La comparación resume la decisión. La instalación propia da control sobre datos y personalización, pero alguien debe actualizar el programa, vigilar la seguridad, hacer copias y restaurarlas si algo falla. El servicio alojado reduce esas tareas a cambio de un costo y de depender de un tercero; antes de contratar, pregunta cómo se exportan los datos si te vas. Ninguna opción es correcta en general: depende de quién pueda hacerse cargo dentro de cinco años.

Tres cuidados son imprescindibles en cualquiera. **Actualizaciones**, porque un programa sin parches puede ser atacado. **Copias de seguridad** probadas: una copia que nunca se restauró no es una garantía. **Preservación**: los artículos deben guardarse en un sistema o servicio de conservación a largo plazo, además de la web. El proyecto que desarrolla OJS ofrece una red de preservación para revistas que cumplan sus condiciones; verifica si aplica en tu caso.

### Datos personales

La plataforma guarda nombres, correos, afiliaciones, informes y decisiones. Es información personal sujeta a normas que varían según el país; no es asesoría legal. Como mínimo: recoge lo necesario, informa para qué se usa, limita el acceso, protege las cuentas con contraseñas únicas y verificación adicional si la hay, y ten un procedimiento para dar de baja o corregir datos.

No compartas cuentas. Si dos personas usan la misma, el registro de quién hizo qué deja de servir.

### Probar antes de abrir

Crea cuentas de prueba con correos propios distintos para cada rol: autor, editor, revisor y corrector. Envía un artículo ficticio. Recorre cada etapa y anota: qué mensaje llega a quién, qué ve cada rol, si los plazos se calculan, si el archivo anónimo lo es, si se puede volver atrás, qué pasa al rechazar y si los metadatos se publican bien. Usa datos ficticios y borra después lo que no deba quedar, o mantén una instalación separada solo para pruebas.

**Contraejemplo.** Abrir los envíos y «ver cómo va» convierte a los primeros autores en probadores sin saberlo y expone sus manuscritos a errores de permisos.

### Cuando algo no está en la plataforma

Siempre quedan cosas fuera: una conversación con un revisor, una consulta a la biblioteca, una decisión del comité. Regístralas en la nota del envío o en el historial de la revista. La regla de la clase anterior sigue vigente: un tercero debe poder reconstruir lo que pasó.

### Migrar desde el correo

Cuando una revista pasa del correo a una plataforma, conviene no intentar reconstruir todo el pasado. Se puede elegir una fecha de corte: los envíos anteriores terminan por el camino antiguo, documentados, y los nuevos entran por el sistema. Los artículos ya publicados pueden cargarse después como archivo, con metadatos revisados uno a uno. Las cuentas de autores antiguos no se crean en bloque sin informar a las personas.

### Plazos y recordatorios que no agobian

La plataforma puede enviar avisos solos, y por eso conviene decidir su frecuencia antes de activarlos. Un recordatorio unos días antes de vencer y otro poco después suelen bastar; una cadena diaria cansa al revisor y puede llevarlo a no aceptar la próxima vez. Cada mensaje automático debería decir qué se espera, para cuándo, cómo entrar y a quién escribir si no se puede cumplir.

Revisa también lo que ocurre cuando alguien responde al correo automático. Si la respuesta llega a una bandeja que nadie mira, se pierden peticiones de prórroga y declaraciones de conflicto. Configura una dirección atendida y prueba el recorrido con una cuenta ficticia.

### Cuando el equipo es muy pequeño

Muchas revistas funcionan con una o dos personas. La plataforma permite que una misma persona tenga varios roles, pero eso borra controles. Conviene anotar quién hizo qué y, para las decisiones delicadas, pedir una segunda mirada externa, aunque sea un miembro del comité. Cuatro reglas bastan para empezar: una sola sección de investigación, un formulario corto de revisión, dos recordatorios por plazo y una revisión mensual de lo pendiente.

**Límite.** Si no puedes sostener ni siquiera eso, quizá la revista deba publicar menos o esperar. Una plataforma no crea tiempo.

### Formularios de revisión que ayudan

El formulario es la conversación que propones al revisor. Si es un solo cuadro de texto, algunos informes serán excelentes y otros de tres líneas. Si tiene veinte casillas obligatorias, el revisor marcará cualquier cosa para terminar. Un punto intermedio pide cuatro cosas en texto, el resumen del trabajo, lo que funciona, lo que afecta las conclusiones y lo menor, y una recomendación elegida de una lista con sus definiciones visibles.

Pregunta aparte por el conflicto de intereses y permite responder «tengo un vínculo y lo describo». Añade un campo de comentarios solo para el editor, separado y bien rotulado, porque un error frecuente es escribir en el cuadro equivocado y que el autor lea lo confidencial. Prueba el formulario tú mismo, con un artículo ficticio, y cronometra cuánto tarda completarlo.

**Ejemplo.** La primera versión del formulario de Rayén preguntaba «calidad científica: de uno a cinco». Ningún número decía qué arreglar. La sustituyó por «¿qué afirmación del texto no queda sostenida y por qué?».

### Los números y el archivo

Una revista puede publicar por **números** cerrados o en **publicación continua**, asignando los artículos a un volumen a medida que terminan. La plataforma admite formas de organizar ambas, según la versión; la decisión es editorial y debe constar en las políticas. Con números cerrados, un artículo aceptado puede esperar meses; con publicación continua, sale antes, pero hay que cuidar la paginación o la numeración de cada artículo para que se pueda citar de forma estable.

Publicado el artículo, no sustituyas su archivo en silencio. Si hay que corregir, usa la función de versiones que ofrezca tu instalación o sigue el procedimiento de corrección de la revista, dejando visible qué cambió y cuándo. La clase de retractaciones y correcciones lo desarrolla.

### Del flujo declarado al configurado

Antes de tocar la pantalla conviene dibujar en papel el flujo que la revista quiere seguir, con sus decisiones y sus excepciones. ¿Quién recibe el aviso de un envío nuevo? ¿Qué pasa si la persona asignada está de vacaciones? ¿Cuántos días puede pasar un envío sin responsable? ¿Quién puede rechazar sin revisión? Si el papel no responde, la plataforma tampoco lo hará y cada cual improvisará.

Después se compara el dibujo con lo que la herramienta permite. A veces coincide; a veces la herramienta tiene un paso que no querías o le falta uno que sí. No fuerces la revista entera a la herramienta ni inventes trucos frágiles para forzar la herramienta a la revista: decide qué pasos se hacen dentro y cuáles quedan fuera, y anota cómo se registran estos últimos.

**Ejemplo.** En Cuadernos del Litoral, el comité quiere ver los resúmenes antes de invitar revisores. La plataforma no tiene un paso para eso. Rayén decide hacer esa consulta por correo al comité y dejar una nota en el envío con la fecha y el resultado, en lugar de dar a siete personas acceso a todos los manuscritos.

### Qué ve cada persona: comprobarlo de verdad

Configurar roles y creer que funcionan no es lo mismo. La prueba consiste en entrar con cada cuenta de prueba y describir lo que aparece. ¿Ve la revisora el nombre del autor en la lista, en el historial o en los nombres de los archivos? ¿Puede el autor ver los comentarios confidenciales al editor? ¿Puede el corrector abrir los informes? ¿Puede alguien borrar un envío?

Anota lo que viste, con la versión del programa. Muchas veces el fallo está en un detalle: un archivo de informe que el editor marcó para compartir con el autor sin advertir que llevaba el nombre del revisor, o un correo que copia a todos los participantes. La comprobación de una hora evita una disculpa difícil.

### Publicar no es el final: exportar y depositar

Una vez publicado el artículo, la revista puede tener que enviar datos a otros sistemas: registrar identificadores, depositar metadatos en un directorio, entregar el archivo a un servicio de preservación, informar a un índice. Cada destino tiene su formato y sus condiciones. Algunas tareas las realiza un complemento; otras, una persona. Haz una lista de destinos, con quién envía, cuándo y cómo se comprueba que llegó.

**Contraejemplo.** Suponer que el DOI «ya está» porque aparece en la página del artículo, sin comprobar que resuelve y que los metadatos registrados son los correctos. El lector que hace clic encuentra un error meses después.

### Mantenimiento: un calendario mínimo

El entusiasmo del lanzamiento no dura. Conviene fijar tareas con fecha: cada semana, revisar envíos sin movimiento; cada mes, verificar que los correos salen y las copias se hacen; cada seis meses, revisar roles y retirar accesos, leer las políticas y actualizar lo que cambió; cada año, probar una restauración completa y revisar la versión instalada. Asigna cada tarea a una persona y a un sustituto.

Un documento corto de traspaso, con las cuentas administrativas custodiadas de forma segura y sin contraseñas escritas en archivos compartidos, permite que la revista sobreviva a la salida de quien la montó.

### Cuando la herramienta falla

Los errores suceden: el correo deja de salir, una actualización cambia una pantalla, un archivo no se sube. Ten un procedimiento sencillo: anotar el síntoma, la hora y lo que se hacía; comprobar la documentación y el foro de la comunidad del programa; contactar a quien administra; no borrar ni reinstalar a ciegas. Antes de actualizar, haz una copia y prueba la actualización en la instalación de práctica. Si un autor quedó afectado, avísale con claridad y ofrece otra vía registrada.

### Autores que no conocen la plataforma

No todas las personas que envían manuscritos dominan estas herramientas. Las instrucciones para autores deberían explicar, en una página, cómo registrarse, qué archivos preparar, cómo anonimizar y a quién escribir si algo falla. Un formulario con campos obligatorios sin explicación produce envíos incompletos y correos de ida y vuelta. Prueba el envío con alguien ajeno al equipo y observa dónde se detiene; ahí está la frase que falta.

Si la revista publica en español, traduce la interfaz y los mensajes en la medida en que la versión lo permita, y revisa que no queden frases a medias en otro idioma. La accesibilidad también cuenta: que se pueda navegar con teclado, que los botones tengan nombre y que los mensajes de error digan qué corregir.

## Ejemplo guiado

La revista, las personas y los mensajes son ficticios.

### Paso 1: decidir antes de tocar

Rayén escribe una hoja: dos secciones, «Artículos», con revisión doble anónima de dos especialistas, y «Reseñas», con revisión editorial; publicación semestral; licencia CC BY; sin cargos; plazos de dos semanas para responder la invitación y cuatro para informar; el informática administra; ella y la editora de geografía deciden.

### Paso 2: roles

Invita a cada persona a su rol. El corrector recibe solo la etapa de corrección. Las dos especialistas aparecen como revisoras.

### Paso 3: plantillas

La plantilla de invitación traducida dice: «Le invitamos a evaluar un manuscrito para la sección de artículos. La revisión es anónima en ambos sentidos. Si tiene un vínculo con el tema o sus autores, por favor indíquelo antes de aceptar. Le pedimos responder en dos semanas».

### Paso 4: el envío de prueba

Con una cuenta de autor ficticia, sube «Las lagunas costeras en la cartografía de 1910», con un archivo que deliberadamente dejó su nombre en las propiedades. La editora lo abre antes de invitar y lo detecta. Se añade a la lista de recepción: revisar propiedades del archivo. Con la cuenta de revisora comprueba que no ve el nombre del autor. Se envía el informe, se decide «revisiones menores», el autor ficticio responde, el corrector edita y el maquetador sube un PDF.

### Paso 5: los fallos

El registro de la prueba anota: el recordatorio automático no llegaba porque el envío de correo no estaba configurado; la plantilla de rechazo seguía en inglés; el resumen publicado era el del primer envío y no el corregido; el enlace de contacto de la página de políticas estaba vacío. Se corrigen los cuatro y se repite la prueba de las partes afectadas.

### Antes y después

**Antes:** artículos por correo, informes en bandejas personales, versiones con nombres confusos. **Después:** cada envío con su historial, roles definidos, mensajes propios y una lista de recepción. Los errores del primer día quedaron en una cuenta de prueba, no en el primer autor real.

### Paso 6: escribir la configuración

En `configuracion-revista.md` anota cada decisión con su razón, por ejemplo «sin cargos porque la escuela asume el alojamiento», la versión instalada, quién administra, dónde están las copias y cuándo se revisan los roles. Si mañana Rayén se va, otra persona podrá continuar.

### Segundo caso: la revista que dependía de una sola cuenta

Una revista ficticia de educación, «Aula Abierta del Sur», llevaba tres años con una plataforma que solo manejaba una persona, con la cuenta de administrador, y que usaba esa misma cuenta para editar, corregir y publicar. Cuando cambió de trabajo, nadie sabía dónde estaban las copias ni cuál era el correo que recibía los avisos.

El nuevo equipo no intenta arreglar todo en un día. Primero recupera el acceso por las vías previstas por la institución y cambia las credenciales. Segundo, crea cuentas personales con los roles mínimos. Tercero, localiza las copias y restaura una en un entorno de prueba para comprobar que abren los artículos. Cuarto, escribe la página de traspaso y fija el calendario de mantenimiento.

**Antes:** un sistema que solo una persona sabía usar y sin copias comprobadas. **Después:** tres personas con roles distintos, una copia restaurada y un documento de una página. La mejora no vino de instalar nada nuevo, sino de repartir y escribir lo que antes estaba en la cabeza de alguien.

## Práctica

### Taller: montar una revista de prueba

**Materiales.** Una instalación de prueba de OJS, local o facilitada por tu institución, o, si no puedes, una hoja de cálculo que simule la plataforma; la documentación de la versión que uses; y entre dos y tres horas.

Si instalas, sigue la documentación oficial y hazlo en un entorno de práctica, nunca sobre un sitio en uso. No descargues instaladores de sitios que no sean los del proyecto. Si no puedes instalar, no lo sustituyas por capturas de internet: simula.

1. **Plan (20 min).** Secciones, roles, modelo de revisión, plazos y políticas en `configuracion-revista.md`.
2. **Identidad y roles (25 min).** Configura o anota en la simulación. Crea cuentas ficticias.
3. **Secciones y formulario (20 min).** Dos secciones y un formulario de revisión con cuatro preguntas.
4. **Plantillas (15 min).** Adapta tres mensajes: invitación, decisión y publicación.
5. **Envío de prueba (40 min).** Recorre las etapas con un artículo ficticio de una página.
6. **Control de anonimato y metadatos (15 min).** Comprueba lo que ve cada rol y lo que se publica.
7. **Registro de fallos (15 min).** Qué falló, causa, arreglo y estado.

**Entregables.** `configuracion-revista.md`, `prueba-envio.md` y, si usaste una instalación, una descripción textual de lo que se ve. En la simulación, la hoja debe tener columnas de envío, etapa, responsable, fecha, versión y siguiente acción.

## Ejercicios

### 1. Mapa de permisos

Para autor, revisor, editor de sección, corrector y gestor, indica qué ve cada uno de un envío doble anónimo.

**Criterio de aceptación:** ningún rol ve lo que no necesita y lo justificas. **Solución comentada:** el corrector no necesita informes; el autor no necesita ver la identidad de los revisores.

### 2. Secciones

Diseña dos secciones para una revista de ciencias de la educación y sus reglas.

**Criterio:** cada una dice tipo, evaluación y extensión. **Pista:** si dos secciones tienen reglas idénticas, quizá sean una.

### 3. Plantilla

Reescribe una invitación automática fría para que sea clara y respetuosa.

**Criterio:** plazo, modelo de revisión, declaración de conflictos y cómo responder. **Pista:** evita prometer reconocimiento que no existe.

### 4. Prueba de fallos

Inventa tres cosas que podrían salir mal en un envío y cómo las detectarías antes de publicar.

**Criterio:** una afecta anonimato, otra metadatos y otra copias. **Solución comentada:** para copias, restaura una en un entorno de prueba y abre un artículo.

### 5. Alojamiento

Recomienda instalación propia o alojada para la escuela del caso.

**Criterio:** nombra responsable, costo en tiempo, plan de salida y riesgo principal. **Pista:** pregunta qué pasa si el técnico se va.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Todos son administradores | Comodidad al inicio | Asignar el menor acceso necesario |
| Plantillas en otro idioma | No se revisaron | Leer y adaptar cada una |
| Anonimato roto | Se confía en la plataforma | Abrir y limpiar los archivos |
| Metadatos viejos publicados | No se actualizan tras revisar | Comparar con la versión final |
| Sin copias probadas | Se supone que el servidor las hace | Restaurar de prueba periódicamente |
| Cuentas compartidas | Ahorro de tiempo | Una cuenta por persona |

El más grave es dar permisos amplios a todos. Permite borrar o alterar por error y expone informes e identidades. El segundo es no probar las copias: se descubre que no sirven el día que se necesitan.

Un tercero, menos visible, es abrir la revista con las políticas a medio escribir. Los primeros autores envían confiando en lo que no está dicho, y cuando surja una duda sobre cargos, licencia o plazos no habrá un texto común al que volver. Antes de abrir, lee la página pública como si fueras un autor que no conoce al equipo y completa lo que falte.

## Autoevaluación

**1. ¿Qué resuelve una plataforma y qué no?**

<details><summary>Respuesta</summary>

Organiza envíos, roles, etapas, mensajes y publicación. No decide, no verifica la verdad del contenido ni garantiza preservación por sí sola.

</details>

**2. ¿Qué es el principio de menor privilegio aquí?**

<details><summary>Respuesta</summary>

Cada persona tiene solo el acceso necesario para su tarea, lo que protege datos, anonimato y registro.

</details>

**3. ¿Por qué no basta con activar la revisión anónima?**

<details><summary>Respuesta</summary>

Porque los archivos pueden contener identidad en el texto, las propiedades o el nombre. Hay que revisarlos.

</details>

**4. ¿Qué es una galerada?**

<details><summary>Respuesta</summary>

El archivo final de publicación, como PDF o HTML, que se revisa antes de hacerse público.

</details>

**5. ¿Qué debe anotar un registro de pruebas?**

<details><summary>Respuesta</summary>

Qué se probó, qué falló, la causa, el arreglo y si se volvió a probar.

</details>

**6. ¿Qué preguntas antes de contratar un alojamiento?**

<details><summary>Respuesta</summary>

Cómo se actualiza, cómo se hacen y restauran copias, qué ocurre con los datos, cómo se exportan y cuánto cuesta.

</details>

**7. ¿Por qué se revisan los metadatos dos veces?**

<details><summary>Respuesta</summary>

Porque título, resumen y autores pueden cambiar en la revisión, y los metadatos publicados deben coincidir con la versión final.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Plataforma editorial | journal management system | Sistema que gestiona envíos, revisión y publicación. |
| Rol | role | Conjunto de permisos ligado a una función. |
| Sección | section | Agrupación de un tipo de contribución con sus reglas. |
| Galerada | galley | Archivo final de publicación que ve el lector. |
| Complemento | plugin | Módulo que añade funciones a la plataforma. |
| Menor privilegio | least privilege | Acceso limitado a lo necesario. |
| Copia de seguridad | backup | Réplica de datos para recuperarlos. |
| Instalación de prueba | test installation | Entorno separado para ensayar sin riesgo. |

## Evidencia y criterio de aceptación

El artefacto es una instalación o demostración configurada con una revista, secciones, roles y un envío de prueba, con `configuracion-revista.md`. Si no es posible instalar, vale la simulación documentada, declarándolo.

Lista de verificación:

- La revista tiene identidad y políticas visibles.
- Hay al menos dos secciones con reglas distintas.
- Los roles respetan el menor privilegio.
- El envío recorre todas las etapas.
- Se comprobó el anonimato y los metadatos publicados.
- El registro de fallos existe y se volvió a probar lo corregido.
- Los datos son ficticios.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Configuración | Valores por defecto | Decisiones explicadas | Coherente con las políticas |
| Prueba | Solo el envío | Todo el flujo | Casos de error y vuelta atrás |
| Seguridad | Sin considerar | Roles y anonimato | Copias restauradas y plan de salida |

## Límites

Las funciones, los nombres de los roles y las etapas de OJS cambian entre versiones: confirma la que uses en la documentación oficial. No se explica aquí la instalación técnica ni la administración de servidores, ni la integración con agencias de identificadores, que requieren acuerdos propios.

Sobre datos personales y contratos con proveedores, depende de la ley aplicable; no es asesoría legal. Sobre inteligencia artificial: algunas plataformas o complementos pueden incorporar funciones automáticas; comprueba qué datos envían fuera antes de activarlas. Sobre accesibilidad: elige un tema legible, comprueba la navegación con teclado y describe las imágenes.

### ¿Puedo empezar sin plataforma?

Sí, si mantienes un registro disciplinado y pocas piezas. Planifica el paso antes de que el volumen crezca.

### ¿OJS publica automáticamente en índices?

No. Algunos índices exigen solicitud, criterios y a veces exportaciones específicas. La plataforma ayuda a tener metadatos ordenados; la admisión la decide cada índice.

### ¿Cómo practico si no tengo servidor?

La simulación en una hoja de cálculo enseña lo esencial: estados, responsables, versiones y registro. Añade una columna de «quién puede ver» y rellénala fila por fila. Si tu institución usa la plataforma, pide una revista de prueba a quien administra; no experimentes en la revista real.

### ¿Quién debería ser administrador de la instalación?

Alguien con competencia técnica, con un sustituto y con un acuerdo institucional claro, no necesariamente la persona que edita la revista. El administrador puede ver y cambiar mucho, así que su función debe estar definida: qué puede hacer por iniciativa propia, qué solo a petición de la dirección editorial y cómo queda constancia. En equipos pequeños las dos figuras coinciden a veces; en ese caso, escribe igualmente qué tareas corresponden a cada papel.

### ¿Qué hago con las cuentas de quien se va del equipo?

Retira o ajusta sus roles el mismo día que termina su función, sin borrar el historial de lo que hizo, porque forma parte del registro de la revista. Reasigna sus envíos pendientes a otra persona y avisa a autores y revisores afectados de quién les atenderá. Si compartía alguna contraseña de servicios externos, cámbiala.

### ¿Sirve la plataforma para un libro colectivo?

Puedes adaptar parte del flujo, pero un libro tiene capítulos que dependen entre sí, un índice común y un cierre único que una revista no necesita. El mismo proyecto que desarrolla OJS ofrece un programa pensado para libros; antes de elegir, haz la prueba con dos capítulos ficticios y comprueba si el flujo acompaña la revisión de conjunto. La clase de actas y volúmenes colectivos describe qué hay que coordinar, con herramienta o sin ella.

### ¿Se puede cambiar la configuración con envíos en curso?

Algunas cosas sí y otras afectan a lo que ya está dentro, como el modelo de revisión, las secciones o los plazos. Prueba el cambio en la instalación de práctica, avisa a los implicados y anota la fecha. Cambiar las reglas a mitad de un proceso sin decirlo perjudica a quien envió confiando en otras.

## Fuentes

- Public Knowledge Project, *Learning OJS 3.5*, guía de gestores sobre usuarios y roles. Qué respalda: roles, niveles de permiso, etapas y creación de usuarios por invitación (oficial, consultada el 2026-12-26).
- Public Knowledge Project, documentación general de Open Journal Systems. Qué respalda: flujo editorial, producción y publicación (sugerida, no consultada en esta versión más allá de su índice).
- Public Knowledge Project, información sobre la red de preservación PKP PN. Qué respalda: la conservación de revistas que cumplen condiciones (sugerida, no consultada en esta versión).
- Crossref, documentación de registro y depósito de DOI. Qué respalda: la necesidad de un registro para asignar identificadores (sugerida, no consultada en esta versión).
- OWASP Foundation, guías sobre control de acceso. Qué respalda: el principio de menor privilegio (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

La plataforma da forma a lo que viste en Gestión de revisiones y decisiones editoriales y en Preparar un manuscrito para revisión. Continúa en JATS XML: fundamentos y en Flujo de producción con XML. El bloque de software y producción editorial y el de metadatos e identificadores amplían lo técnico.

El siguiente paso es JATS XML: fundamentos. Has visto que el artículo tiene metadatos y archivos; ahora verás cómo se marca su estructura para que las máquinas la entiendan y de un mismo original salgan varios formatos. Guarda el artículo ficticio de la prueba: será un buen texto para marcar.

---

<div align="center">

**[← Clase 28.09](../../28/09/README.md) · [📘 Bloque 28](../../../partes/28-publicacion-cientifica-y-editorial-academica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 28.11 →](../../28/11/README.md)**

[⏮ Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [Bloque 29 ⏭](../../../partes/29-revistas-y-publicaciones-seriadas.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
