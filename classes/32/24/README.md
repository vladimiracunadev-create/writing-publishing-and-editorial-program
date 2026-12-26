<div align="center">

# 📗 Clase 32.24 — Seguridad y confidencialidad de manuscritos

**Bloque 32 · IA aplicada al ecosistema editorial · clase 24 de 26**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 32.23](../../32/23/README.md) · [📘 Bloque 32](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 32.25 →](../../32/25/README.md)**

[⏮ Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [Bloque 33 ⏭](../../../partes/33-investigacion-y-documentacion.md)

</div>

---

**Roles que más usan esta parte:** [Especialista en IA editorial](../../../roles/especialista-ia-editorial.md)

## Antes de empezar

De Copyright, procedencia y privacidad traes el semáforo de entradas y las cinco preguntas sobre las condiciones de un servicio. De Agentes editoriales, el mínimo privilegio y el riesgo de que un documento traiga instrucciones escondidas. De Datos de entrenamiento y licencias, la preocupación por lo que se hace con las obras. Aquí se reúnen en una política que alguien pueda cumplir un martes cualquiera.

El caso conductor es inventado. La editorial de Lucía Ferrer tiene en lectura el original de una novela cuya autora, Inés Campos, ha pedido discreción hasta el anuncio. En una semana ocurren tres cosas: Valeria la pega en un asistente gratuito para pedir ideas de sinopsis; Jorge la reenvía a su correo personal para leerla en casa; y un lector externo pide «que se la manden por donde sea». Ninguno quería hacer daño. Nadie tenía una regla que mirar.

Vas a producir un archivo llamado `politica-manuscritos.md`: una política de seguridad para originales con niveles de sensibilidad, herramientas y canales permitidos en cada nivel, responsables y pasos ante un incidente. No te convertirá en especialista en seguridad. Te permitirá evitar lo evitable y saber cuándo llamar a quien sí lo es.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Identificar qué material de una editorial es sensible y por qué motivo.
2. Seguir el recorrido de un original y localizar los puntos por donde puede salir.
3. Evaluar una herramienta externa según conservación, uso, acceso, ubicación y salida.
4. Asignar a cada nivel de sensibilidad herramientas, canales y condiciones.
5. Aplicar medidas básicas de acceso, cuentas, copias y envío.
6. Reconocer riesgos específicos de asistentes conectados y agentes.
7. Redactar los primeros pasos ante un incidente, con responsables.

## Por qué importa

Un manuscrito inédito tiene un valor que depende en parte de que nadie más lo tenga. Puede contener secretos de una trama, datos de personas reales, una investigación que aún no se puede contar o simplemente el trabajo de años de alguien que lo confió a la editorial. Si sale antes de tiempo, no hay forma de devolverlo dentro.

El riesgo rara vez se parece a una película. Es un enlace abierto a cualquiera, una contraseña compartida por todo el equipo, un portátil sin bloqueo, un archivo enviado al «Carlos» equivocado por el autocompletado, un texto pegado en un servicio porque había prisa. Las herramientas de IA añaden una salida más, especialmente cómoda.

Prohibirlo todo no funciona: la gente seguirá necesitando leer en casa y resumir, y lo hará a escondidas. Una política útil ofrece una manera permitida y sencilla de hacer lo que hace falta.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Clasificación | Cada material tiene un nivel | Permite no tratar todo igual |
| Recorrido | El archivo pasa por personas y sistemas | Cada paso puede crear una copia |
| Herramienta externa | Un tercero recibe el contenido | Sus condiciones deciden qué pasa |
| Acceso | Quién puede abrir, editar o compartir | Menos accesos, menos fugas |
| Ingeniería social | Alguien pide el archivo con un engaño | La técnica no basta |
| Incidente | Algo ya salió | La rapidez y el registro limitan el daño |

## La idea, paso a paso

### Qué hay que proteger y por qué

La seguridad de la información suele describirse con tres propiedades. **Confidencialidad**: que solo acceda quien debe. **Integridad**: que el contenido no se altere sin autorización. **Disponibilidad**: que esté cuando se necesita. En una editorial, las tres importan. Que se filtre un original es un fallo de la primera; que se envíe a imprenta una versión antigua o modificada, de la segunda; que el único archivo se pierda la víspera, de la tercera.

Haz el inventario antes que las reglas: originales recibidos, obras en producción, contratos, liquidaciones, informes de lectura, datos de autores y colaboradores, materiales bajo embargo. Para cada uno, quién lo necesita y qué pasaría si saliera, se alterara o desapareciera.

### Clasificar en pocos niveles

![Cuatro niveles anidados de sensibilidad del material editorial, desde lo público hasta lo restringido, cada uno con más condiciones que el anterior](../../../assets/diagramas/clases/32-24-1.svg)

La figura propone cuatro niveles. Sostiene que las condiciones se acumulan: lo que vale para lo confidencial vale, con más exigencia, para lo restringido. No es una escala obligatoria; una editorial de dos personas puede tener tres niveles y una con material sensible de salud necesitar más reglas.

**Público** es lo ya difundido. Ojo: publicado no significa libre de derechos. **Interno** es lo que no dañaría mucho pero no está pensado para fuera. **Confidencial** es el nivel por defecto de todo original ajeno. **Restringido** reúne lo que causaría daño serio: memorias con datos de salud, investigaciones con fuentes protegidas, obras con acuerdo específico de secreto.

La regla del **nivel por defecto** ahorra discusiones: todo lo que llega de una autora es confidencial hasta que alguien decida otra cosa. Y la regla de mezcla: un documento toma el nivel de su parte más sensible. Un informe interno que copia tres páginas de un original es confidencial.

Marca el nivel donde se vea: en el nombre de la carpeta o en la primera página. Una clasificación que vive solo en la política no la recuerda nadie.

### Pensar en quién y cómo

Antes de elegir medidas, imagina los sucesos concretos que quieres evitar. No hace falta un método formal: basta preguntar quién podría provocar qué, por dónde, y qué pasaría después.

Los protagonistas suelen ser más corrientes de lo que se piensa. Una persona del equipo con prisa o sin información. Un colaborador que ya terminó y conserva copias y accesos. Alguien de su casa que usa el mismo ordenador. Un delincuente que envía engaños al azar y acierta. Un interesado en adelantar la noticia. Un proveedor que cambia sus condiciones o sufre un incidente propio. Cada uno pide una respuesta distinta: la formación sirve para el primero y es inútil contra el quinto.

Escribe cinco o seis historias de una línea, como «el lector externo reenvía el archivo a una amiga» o «se pierde el portátil de Jorge en el tren». Para cada una pregunta qué la hace posible, qué la detendría y qué harías si ocurre. Esas líneas son más útiles que una lista de controles copiada, porque obligan a comprobar si tus medidas tocan tus riesgos.

Ten presente que no puedes eliminarlos todos. Se trata de reducir los probables, preparar los graves y aceptar de forma consciente el resto. Lo que se acepta se escribe, con nombre de quien lo aceptó.

### El recorrido y sus copias

![Secuencia de seis etapas en la vida de un manuscrito dentro de una editorial, desde que llega hasta que se archiva o se borra, con sus puntos de fuga](../../../assets/diagramas/clases/32-24-2.svg)

El recorrido muestra que un original cambia de manos y de estado. Sostiene que cada paso puede multiplicar copias, y que no se puede proteger ni borrar lo que no se sabe dónde está. El dibujo simplifica: en la práctica hay idas y vueltas, y copias que se crean solas, en descargas, adjuntos, sincronizaciones y copias de seguridad.

Recorre tu propio proceso y anota en cada paso dónde queda una copia. Suele aparecer alguna sorpresa: la carpeta de descargas de un ordenador compartido, el historial de mensajería de un teléfono personal, la papelera sincronizada.

La mejor reducción de riesgo es tener **un lugar** para cada original, con permisos, y compartir acceso en vez de enviar archivos. Un acceso se puede retirar; un adjunto, no. Recuerda que retirar el acceso no borra lo que la persona ya descargó.

### Accesos, cuentas y dispositivos

Las medidas básicas protegen más que cualquier sofisticación mal usada.

**Cuentas personales e intransferibles**: si todos usan la misma contraseña, no se sabe quién hizo qué ni se puede retirar el acceso a una sola persona. **Contraseñas largas y distintas**, guardadas en un gestor. **Segundo factor de autenticación** en correo y almacenamiento; el correo primero, porque desde él se recuperan las demás cuentas. **Mínimo acceso**: cada persona ve lo que necesita. **Caducidad** en los enlaces compartidos y nada de «cualquiera con el enlace» para material confidencial. **Bloqueo y cifrado** de portátiles y teléfonos. **Actualizaciones** al día. **Baja de accesos** el mismo día en que alguien termina su colaboración.

Sobre las **copias de seguridad**: al menos una separada del equipo habitual y comprobada restaurando algo de verdad. Una copia que nunca se probó es una esperanza. Sincronizar no es respaldar: si borras o alteras un archivo, la sincronización puede repetir el daño.

### Lo que viaja dentro del archivo y fuera de la pantalla

Un documento lleva más que su texto visible. Los comentarios, el control de cambios, las propiedades con nombres de autor, las versiones anteriores y las imágenes incrustadas con sus datos pueden revelar lo que creías quitado. Antes de enviar fuera, prepara una copia limpia: acepta o rechaza cambios, borra comentarios, revisa las propiedades. En un PDF, cubrir un nombre con un rectángulo negro no lo elimina; el texto puede seguir debajo. Usa una función que borre de verdad y comprueba buscando la palabra después.

El nombre del archivo también informa. Una denominación con el título secreto y el nombre de la autora, visible en una notificación o en una carpeta compartida, adelanta la noticia sin que nadie abra nada. Para obras bajo discreción se usan nombres en clave acordados.

Y no todo es digital. Las pruebas impresas se dejan en el tren, se tiran enteras a la papelera o quedan en la bandeja de la impresora. La pantalla se lee por encima del hombro en una cafetería, y el título se comenta en voz alta en una llamada. Numera las copias en papel de lo restringido, anota quién las tiene, recógelas y destrúyelas de forma que no puedan recomponerse.

### Proveedores que también tienen tu original

La imprenta, el estudio de maquetación, la distribuidora, el servicio de conversión a libro electrónico y la empresa que mantiene tus ordenadores pueden tener acceso al material. No están fuera de la política porque estén fuera de la oficina. Pregunta a cada uno cómo te llegará el envío seguro, quién de su equipo lo verá, si usan herramientas de IA sobre tus archivos, cuánto los conservan y cómo te avisan de un incidente. Las respuestas van al encargo o al contrato.

Envíales lo que necesitan y cuando lo necesitan. La distribuidora puede preparar la ficha comercial sin tener el texto completo meses antes del lanzamiento. Cada entrega adelantada sin motivo alarga el tiempo en que algo puede salir.

### Conservar y borrar

Guardar todo para siempre parece prudente y aumenta lo que se puede filtrar. Decide plazos por tipo: originales rechazados, obras publicadas, contratos, informes de lectura, datos de contacto. Algunos plazos los impone la ley o el contrato; otros son decisión tuya y deben comunicarse en las bases o condiciones de envío.

Borrar bien exige saber dónde están las copias, y por eso el inventario y el lugar único vuelven a pagar aquí. Incluye la papelera, los adjuntos del correo, las descargas y lo que guarden los colaboradores, a quienes se pide confirmación escrita. De las copias de seguridad quizá no puedas retirar un archivo suelto; anota cuánto tardan en sobrescribirse y no prometas un borrado inmediato que no puedes cumplir.

### Entradas y salidas de personas

El momento en que alguien llega y el momento en que se va concentran muchos fallos. Al llegar: cuenta propia, segundo factor, explicación de los niveles con ejemplos reales, firma de la obligación de confidencialidad y accesos solo a lo que va a usar. Al irse: retirada de accesos el mismo día, devolución de equipos y copias, traspaso de los archivos que solo esa persona tenía y revisión de enlaces que creó. Una lista breve de casillas, con responsable, evita depender de la memoria en una semana en la que todo el mundo está ocupado.

### Aprobar una herramienta

Las personas descubren herramientas nuevas más deprisa de lo que se escriben políticas. Ofrece un camino corto para pedir la aprobación: qué tarea, qué material, enlace a las condiciones. Una persona responde en un plazo acordado con sí, no o sí para ciertos niveles, y lo anota en una lista visible. Si pedirlo tarda un mes, nadie lo pedirá.

La lista de aprobadas dice también para qué. Una herramienta válida para textos promocionales ya publicados puede no serlo para originales. Y revisa las aprobaciones cuando el proveedor cambie condiciones o añada funciones, como conectarse al correo, que alteran lo que evaluaste.

### Herramientas externas y asistentes

Cuando un texto entra en un servicio de IA, sale de tu control en la medida que digan sus condiciones. Antes de aprobar una herramienta, responde por escrito, con fecha.

¿Cuánto tiempo **conserva** lo enviado y se puede borrar? ¿Lo usa para **entrenar** o mejorar el servicio, y la exclusión está activada en tu cuenta? ¿**Quién** puede verlo, incluidas personas de la empresa y subcontratistas? ¿**Dónde** se procesa, si eso importa legalmente? ¿Qué **compromiso contractual** hay, y es el plan que usas o uno más caro? ¿Qué pasa si **avisan de un incidente**, y cómo te avisan? ¿Cómo se **cancela** y qué ocurre con los datos?

Una cuenta gratuita personal suele ofrecer menos control que un contrato de empresa, pero no lo presupongas en ninguna dirección: léelo. Las condiciones cambian; pon fecha de revisión.

Una herramienta que funciona en tu propio equipo, sin enviar nada fuera, reduce la exposición a terceros. Verifica que de verdad no envía nada y recuerda que sigue habiendo un archivo que proteger.

### Asistentes conectados y agentes

Un asistente integrado en el correo o el almacenamiento puede leer mucho más de lo que tú le muestras. Al activarlo, comprueba a qué carpetas llega y con los permisos de quién. Si los permisos de tus carpetas son demasiado amplios, el asistente encontrará y resumirá para alguien lo que esa persona nunca habría ido a buscar.

Con agentes aparece además la **inyección de instrucciones** que viste antes: un original recibido puede contener texto que intente que el agente envíe, copie o cambie algo. OWASP señala que no existe una prevención completa, así que la defensa es limitar lo que el agente puede hacer. Un agente que lee originales de desconocidos no debería poder enviar correo ni acceder a otros originales.

La guía de OWASP sobre divulgación de información sensible recomienda, entre otras cosas, sanear los datos, limitar accesos y educar a las personas para que no envíen lo que no deben, y advierte que las restricciones escritas en la instrucción pueden saltarse. En la práctica editorial: no confíes en decirle a la herramienta «no reveles esto»; no le des lo que no debe revelar.

### Integridad: saber cuál es la versión buena

Se habla mucho de fugas y poco de alteraciones. Un capítulo que alguien sobrescribe con una versión antigua, una cifra cambiada por un autocompletado, un archivo que un asistente «limpió» por iniciativa propia: ninguno sale de la editorial y todos pueden acabar impresos.

Las defensas son de oficio. Una sola versión de trabajo identificada, historial activado, nombres que digan el estado y una regla sobre quién puede editar en cada fase. Cuando el texto pasa a maquetación, el archivo de texto deja de cambiar, y si hay que cambiarlo se hace por un canal que quede anotado. Antes de enviar a imprenta, comprueba que el archivo es el aprobado, comparando fecha, tamaño o una suma de comprobación, que es un número calculado a partir del contenido y que cambia si cambia un solo carácter.

Dar permiso de edición a una herramienta automática sobre la versión de trabajo es, en este sentido, un riesgo de integridad. Que proponga cambios sobre una copia y que una persona los traslade, o que los haga con marcas visibles que alguien acepta una a una.

### Casi incidentes

Por cada fuga hay varias que casi ocurren: el correo que se detuvo antes de enviarse, el enlace abierto que alguien vio a tiempo, el original que estuvo a punto de pegarse en un servicio. Son la información más barata que tendrás sobre dónde falla tu sistema.

Anótalos en una lista sin nombres de culpables: fecha, qué casi pasó, qué lo detuvo, qué lo hizo posible. Revísala cada pocos meses. Si tres veces alguien estuvo a punto de enviar al destinatario equivocado, el problema es el autocompletado del correo, no tres personas distraídas, y la medida puede ser dejar de enviar originales por correo. Una lista vacía durante un año probablemente no significa que no pasó nada, sino que nadie lo está contando.

### El engaño

Parte de las fugas empieza con alguien que pide el archivo haciéndose pasar por quien no es: un supuesto agente literario, un periodista, un «compañero» con una dirección casi igual a la real, un formulario falso de inicio de sesión. A esto se le llama **ingeniería social**, y ninguna clasificación la detiene sola.

Acuerda costumbres. Ante una petición inesperada de un original, se confirma por un canal distinto y ya conocido, no respondiendo al mismo mensaje. La prisa y el secreto son señales para ir más despacio. Nadie es sancionado por comprobar, ni siquiera si quien pedía era la directora.

### Trabajar fuera de la oficina

Leer en casa, viajar o trabajar desde una biblioteca son necesidades normales y la política debe nombrarlas. En redes ajenas, asegúrate de que la conexión con tus servicios va cifrada y evita iniciar sesión desde equipos que no controlas. No uses memorias USB encontradas ni prestadas. Bloquea la pantalla aunque te levantes un minuto. Si compartes casa y ordenador, crea una sesión propia para el trabajo, de modo que otra persona no abra sin querer lo que hay en ella. Ninguna de estas medidas es sofisticada, y todas fallan si no se explican con la razón que las sostiene.

### Compartir con colaboradores

Lectores, correctores, traductores e ilustradores necesitan el material. Antes de dárselo: acuerdo de confidencialidad o cláusula en el encargo, qué herramientas pueden usar, cuánto tiempo conservan las copias, cómo confirman el borrado y a quién avisan si algo pasa. Entrega solo lo necesario; quien ilustra la cubierta quizá necesite un resumen y dos escenas, no la novela.

Para obras especialmente delicadas existen medidas como marcar cada copia con el nombre de quien la recibe. Puede disuadir y ayudar a rastrear; no impide copiar.

### Embargos y anuncios

Un **embargo** es el compromiso de no difundir algo antes de una fecha y hora. Protege un anuncio, una campaña o un acuerdo. Para que funcione hay que decir por escrito qué está embargado, hasta cuándo, con qué huso horario y qué se puede hacer mientras tanto: leer sí, comentar en redes no, por ejemplo.

Las herramientas automáticas pueden romper un embargo sin que nadie lo pretenda. Una publicación programada con la fecha mal puesta, una ficha que la tienda muestra antes de tiempo, un asistente que resume el documento en un tablero que ve más gente de la prevista. Revisa lo programado la víspera, comprueba qué ven las cuentas ajenas al proyecto y no cargues el texto completo en sistemas públicos antes de que haga falta. Si el embargo se rompe, se aplica la hoja de incidentes: avisar, contener lo que se pueda y contarlo a quien confió en él.

### Priorizar

![Matriz de cuatro cuadrantes que cruza la probabilidad de un incidente con la gravedad de su daño para decidir dónde poner esfuerzo](../../../assets/diagramas/clases/32-24-3.svg)

La matriz cruza probabilidad y gravedad. Sostiene que lo primero es lo probable y grave, que en una editorial pequeña suele ser el envío descuidado y no el ataque sofisticado. Su límite es que la probabilidad se estima a ojo: revísala con los incidentes y casi incidentes que anotes.

### Cuando algo sale

Ten una hoja visible con estos pasos. **Avisar** enseguida a la persona responsable, con nombre y suplente. **Contener**: retirar enlaces y accesos, cambiar contraseñas, pedir al destinatario equivocado que borre y confirme. **No destruir** evidencia ni tus registros. **Anotar** qué, cuándo, cómo, a quién y qué se hizo. **Valorar** si hay datos personales o contratos afectados, porque puede haber plazos legales de notificación y conviene consultar de inmediato. **Informar** a la autora con hechos. **Corregir la causa**.

No prometas que algo se borró si no puedes saberlo. «Hemos pedido la eliminación y nos han confirmado tal cosa» es exacto.

### Decirlo a quienes envían su obra

La política interna tiene una cara pública. En las bases de un premio o en las condiciones de envío, unas líneas claras dan confianza y evitan malentendidos: quién leerá el original, si se usan herramientas automáticas sobre él y para qué, cuánto se conserva, cómo pedir que se borre y a quién escribir ante una duda. No hace falta describir tus defensas; sí lo que haces con su trabajo.

Si no usas ninguna herramienta de IA sobre los originales recibidos, dilo solo si puedes sostenerlo, incluyendo las funciones integradas en tu correo o tu almacenamiento. Y si más adelante cambias de práctica, avisa antes de aplicarla a lo que ya te habían enviado con otras condiciones.

Ensaya la política una vez al año con una situación inventada y el equipo delante, sin avisar de cuál será. Alguien ha recibido un enlace sospechoso, una autora pregunta si su libro pasó por un servicio externo o un colaborador no responde y tiene la única copia de unas correcciones. Se descubre enseguida qué teléfono falta, qué permiso solo tiene una persona y qué paso nadie entiende. Corrige esas tres cosas y anota la fecha del ensayo; una hora bien usada vale más que releer el documento en silencio.

Designa además un suplente para cada responsabilidad y comprueba que tenga de verdad los permisos que necesitará. Los incidentes no esperan a que vuelva de vacaciones la única persona que sabe retirar un acceso, ni respetan el horario de oficina. Deja la hoja de pasos también fuera del sistema que podría estar afectado: una copia impresa o en el teléfono de quien coordina sirve cuando precisamente lo que falla es la cuenta donde se guardaba. Actualiza esa copia cada vez que cambie un nombre o un teléfono.

### Que la política se cumpla

Dos páginas que se leen valen más que veinte que no. Incluye la vía permitida para cada necesidad corriente, revisa al incorporar a alguien, haz un repaso anual y pregunta qué regla estorba. Cuando una regla se salta siempre, o está mal o no tiene una alternativa razonable.

## Ejemplo guiado

Ficticio: personas, obras y herramientas.

**Antes.** La única norma escrita: «Los originales son confidenciales. Usen el sentido común».

Los tres incidentes de la semana caben dentro de ese sentido común según quien los cometió.

**Después.** Lucía reúne al equipo y pregunta qué necesitaban. Valeria, ideas para la sinopsis. Jorge, leer en casa. El lector externo, recibir el original.

Extracto de `politica-manuscritos.md`:

| Necesidad | Confidencial (por defecto) | Restringido |
| --- | --- | --- |
| Leer fuera | Carpeta de la editorial con segundo factor | Solo en equipo de la editorial |
| Pedir ayuda a IA | Herramienta aprobada; nunca cuentas personales | No entra el texto; solo fichas redactadas sin datos |
| Enviar a externos | Enlace nominal con caducidad, tras acuerdo | Igual, con copia marcada y aprobación |
| Conservar tras rechazar | Plazo fijado y borrado anotado | Devolver o borrar según acuerdo |

Para Valeria: la sinopsis se trabaja a partir de una ficha escrita por ella. Para Jorge: acceso en su portátil de trabajo y, si usa el personal, solo a través de la carpeta, sin descargar. Para el lector: firma la cláusula y recibe un enlace a su nombre.

Sobre lo ya ocurrido, sin reproches: Valeria borra la conversación, comprueba las condiciones del servicio y anota que no puede asegurar la eliminación. Jorge borra el correo en su cuenta y en la papelera y lo confirma. Lucía informa a Inés: su texto se introdujo en un servicio externo; explica cuál, qué se sabe de su conservación y qué se ha cambiado. Inés no se alegra, y dice que prefiere saberlo.

Un mes después, un correo que parece de Inés pide «la última versión a esta dirección nueva». Jorge llama por teléfono antes de enviar. No era ella.

### Segundo caso: el portátil que no aparece

Tres meses después, en este relato inventado, Valeria deja su mochila en un autobús. Dentro va el portátil. Llama a las ocho de la tarde, preocupada y segura de que la van a reñir.

Jorge, que es el suplente, sigue la hoja. Pregunta si el equipo tenía bloqueo y cifrado: sí. Cambia desde otro ordenador las contraseñas del correo y del almacenamiento y cierra las sesiones abiertas. Anota la hora de la pérdida, la del aviso y lo que hizo. Preguntan qué había guardado en local: ella cree que solo la carpeta sincronizada de dos libros, y revisando el registro de sincronización aparece también un formulario con datos de participantes de un taller, descargado semanas antes.

Ese archivo cambia el caso. El cifrado reduce mucho el riesgo, pero hay datos personales y Lucía consulta a la mañana siguiente si existe obligación de notificar y en qué plazo. No lo decide ella de memoria.

La mochila aparece a los dos días. No hay señales de acceso, aunque nadie puede afirmarlo con certeza. Las mejoras son pequeñas: no descargar formularios al equipo, una revisión mensual de la carpeta de descargas y añadir a la hoja el teléfono de un segundo suplente. Y Lucía agradece en la reunión que Valeria avisara la misma tarde.

## Práctica

**Materiales.** Tu forma real de trabajar, o la de una organización ficticia de tres a cinco personas. Las condiciones de una herramienta de almacenamiento y una de IA.

**Paso 1 (20 minutos).** En `inventario.md`, lista materiales, nivel, quién los necesita y daño posible.

**Paso 2 (20 minutos).** Dibuja el recorrido de un original y marca cada copia.

**Paso 3 (25 minutos).** Evalúa las dos herramientas con las siete preguntas; anota «no encontrado» donde corresponda.

**Paso 4 (30 minutos).** Redacta `politica-manuscritos.md` en un máximo de dos páginas: niveles, vías permitidas, accesos, colaboradores, incidentes, responsables, revisión.

**Paso 5 (15 minutos).** Simulacro en papel: «enviaste el original a la persona equivocada». Recorre tus pasos y anota lo que faltó.

**Paso 6 (10 minutos).** Elige tres medidas para esta semana, con responsable.

**Entregables:** `inventario.md`, `politica-manuscritos.md` y `simulacro.md`.

## Ejercicios

**1. Clasifica.** Catálogo publicado, informe de lectura, contrato, memorias con datos médicos, plan de redes.
*Criterio de aceptación:* nivel y motivo. *Pista:* aplica la regla de la parte más sensible.

**2. Vía permitida.** Alguien necesita un resumen de un original para una reunión en una hora.
*Criterio de aceptación:* opción realista dentro de la política, sin cuentas personales.

**3. El enlace.** Describe los riesgos de «cualquiera con el enlace puede editar».
*Criterio de aceptación:* confidencialidad e integridad y configuración corregida.

**4. Mensaje sospechoso.** Redacta un correo falso creíble, señala sus pistas y la comprobación.
*Criterio de aceptación:* la verificación usa otro canal conocido. No lo envíes a nadie.

**5. Evalúa condiciones.** Responde las siete preguntas sobre una herramienta.
*Criterio de aceptación:* con apartado y fecha. *Solución comentada:* si no encuentras la conservación, la conclusión es no aprobar para confidencial hasta saberlo.

**6. Aviso a la autora.** Redacta la comunicación de un incidente.
*Criterio de aceptación:* hechos, lo que no se sabe, acciones y contacto, sin promesas imposibles.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Originales en cuentas personales | No hay vía cómoda para leer fuera | Ofrecerla y explicarla |
| Contraseña compartida | Comodidad al empezar | Cuentas individuales con segundo factor |
| Enlaces eternos | Nadie los revisa | Caducidad y revisión trimestral |
| «La herramienta no entrena, vale» | Se ignoran conservación y acceso | Las siete preguntas |
| Nadie avisa de un error | Miedo a la reprimenda | Agradecer el aviso y arreglar el proceso |
| La copia de seguridad no restaura | Nunca se probó | Prueba periódica |

El de peor consecuencia es el silencio tras un error, porque cada hora reduce lo que se puede contener. La forma en que respondas al primero que lo cuente decidirá si habrá un segundo.

## Autoevaluación

**1. ¿Qué tres propiedades se protegen?**

<details><summary>Respuesta</summary>

Confidencialidad, integridad y disponibilidad.

</details>

**2. ¿Cuál es el nivel por defecto de un original ajeno?**

<details><summary>Respuesta</summary>

Confidencial, hasta que se decida otra cosa.

</details>

**3. ¿Por qué compartir acceso y no adjuntos?**

<details><summary>Respuesta</summary>

El acceso se puede retirar y deja una sola copia de referencia, aunque lo ya descargado permanece.

</details>

**4. ¿Qué preguntas haces a una herramienta externa?**

<details><summary>Respuesta</summary>

Conservación, entrenamiento, acceso, ubicación, compromiso del plan, aviso de incidentes y cancelación.

</details>

**5. ¿Qué límite pones a un agente que lee originales de desconocidos?**

<details><summary>Respuesta</summary>

Sin envío ni acceso a otros materiales, porque el documento puede traer instrucciones.

</details>

**6. ¿Cómo verificas una petición inesperada?**

<details><summary>Respuesta</summary>

Por un canal distinto y ya conocido.

</details>

**7. ¿Sincronizar equivale a respaldar?**

<details><summary>Respuesta</summary>

No. La sincronización puede replicar borrados o alteraciones.

</details>

**8. ¿Primeros dos pasos ante un incidente?**

<details><summary>Respuesta</summary>

Avisar a quien tiene la responsabilidad y contener, sin destruir evidencia.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Confidencialidad | confidentiality | Acceso solo para quien debe |
| Integridad | integrity | Sin alteraciones no autorizadas |
| Disponibilidad | availability | Accesible cuando se necesita |
| Clasificación | classification | Asignar un nivel de sensibilidad |
| Mínimo privilegio | least privilege | Solo el acceso necesario |
| Segundo factor | two-factor authentication | Segunda prueba además de la contraseña |
| Ingeniería social | social engineering | Engaño a personas para obtener acceso |
| Cifrado | encryption | Transformar datos para que solo se lean con clave |
| Embargo | embargo | Prohibición de difundir antes de una fecha |
| Incidente | security incident | Suceso que compromete la información |

## Evidencia y criterio de aceptación

El artefacto es `politica-manuscritos.md`. Comprueba que:

- hay niveles con ejemplos y un nivel por defecto;
- cada necesidad corriente tiene una vía permitida;
- las herramientas aprobadas tienen evaluación fechada;
- se regulan accesos, bajas, colaboradores y conservación;
- los pasos ante incidente tienen nombres y suplentes;
- existe fecha de revisión;
- se declara qué requiere especialista o asesoría.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Frases generales sin vías ni responsables |
| Suficiente | Niveles, herramientas permitidas, accesos e incidentes |
| Sólido | Además simulacro realizado, vías probadas por el equipo y revisión programada |

## Límites

La seguridad compite con la comodidad todos los días, y la comodidad gana cuando la regla no tiene en cuenta cómo se trabaja. No midas tu política por lo exigente que parece sino por lo que ocurre un viernes a última hora. Si para cumplirla hay que dar seis pasos para leer un capítulo, habrá copias fuera antes de un mes. Prueba cada vía permitida con quien la va a usar, cronométrala y arregla lo que estorbe antes de exigir nada.

Recuerda que una política escrita puede además comprometerte: si anuncias a las autoras medidas que no aplicas, el daño tras un incidente será mayor. Promete lo que haces y amplía la promesa cuando amplíes la práctica.

Esta clase ofrece higiene básica, no una auditoría de seguridad. Si manejas datos sensibles, obras de alto valor o fuentes en peligro, busca a una persona especialista. Las obligaciones sobre datos personales y notificación de brechas dependen de la ley aplicable; no es asesoría legal.

Las funciones y condiciones de las herramientas cambian; verifica su vigencia. Ninguna política elimina el riesgo ni protege de alguien con acceso legítimo que decide filtrar.

Cuida la proporción y la privacidad de tu equipo: registrar accesos para proteger originales no autoriza a vigilar la vida de nadie, y en dispositivos personales hay que acordar qué puede y qué no puede hacer la editorial.

Sobre accesibilidad, las medidas de seguridad no deben excluir: ofrece métodos de segundo factor alternativos y asegúrate de que la vía aprobada funciona con lectores de pantalla.

### Preguntas frecuentes

**¿Puedo usar mi ordenador personal?** Depende de tu política. Si se permite, con bloqueo, actualizaciones, sin usuarios compartidos y sin copias locales de lo restringido.

**¿Y si la autora misma sube su obra a una herramienta?** Es su obra y su decisión, salvo que haya pactado otra cosa. Conviene informarla de lo que la editorial hace y de lo que puede implicar para un anuncio o un contrato con terceros, y pedirle que avise si lo ha hecho.

**¿Una editorial de dos personas necesita todo esto?** Necesita lo proporcional: cuentas separadas, segundo factor, un lugar para los originales, una herramienta aprobada o ninguna, y saber a quién llamar. Cabe en una página.

**¿Es seguro el correo?** Sirve para muchas cosas, pero el adjunto se multiplica y no se retira. Para originales, mejor acceso compartido.

**¿Cuánto guardo los originales rechazados?** Lo que digan tus bases, tus acuerdos y la ley. Decídelo, comunícalo y cúmplelo.

## Fuentes

- OWASP GenAI Security Project, «LLM02:2025 Sensitive Information Disclosure». Qué respalda: los riesgos de exposición de información y mitigaciones como saneamiento, control de acceso y educación de usuarios (oficial, consultada el 2026-12-26).
- OWASP GenAI Security Project, «LLM01:2025 Prompt Injection». Qué respalda: la inyección a través de documentos y la falta de una prevención completa (oficial, consultada el 2026-12-26).
- ISO/IEC 27001, sistemas de gestión de la seguridad de la información. Qué respalda: el enfoque de inventario, clasificación, controles e incidentes (sugerida, no consultada en esta versión).
- Reglamento (UE) 2016/679, General de Protección de Datos. Qué respalda: la seguridad del tratamiento y la notificación de violaciones de datos (sugerida, no consultada en esta versión).
- NIST, guías de identidad digital (serie SP 800-63). Qué respalda: recomendaciones sobre contraseñas y autenticación (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Esta clase completa Copyright, procedencia y privacidad y aplica lo visto en Agentes editoriales. Se relaciona con el bloque sobre la editorial como empresa, donde la política encaja con contratos y responsabilidades.

Ya sabes proteger el material. Falta dejar constancia de lo que se hace con él: quién intervino, con qué y qué decidió. Esa es la tarea de Registro de procedencia de intervenciones, base de las auditorías y declaraciones que has visto.

---

<div align="center">

**[← Clase 32.23](../../32/23/README.md) · [📘 Bloque 32](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 32.25 →](../../32/25/README.md)**

[⏮ Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [Bloque 33 ⏭](../../../partes/33-investigacion-y-documentacion.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
