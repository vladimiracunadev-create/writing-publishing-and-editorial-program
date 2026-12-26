<div align="center">

# 📗 Clase 32.16 — Copyright, procedencia y privacidad

**Bloque 32 · IA aplicada al ecosistema editorial · clase 16 de 26**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 32.15](../../32/15/README.md) · [📘 Bloque 32](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 32.17 →](../../32/17/README.md)**

[⏮ Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [Bloque 33 ⏭](../../../partes/33-investigacion-y-documentacion.md)

</div>

---

**Roles que más usan esta parte:** [Especialista en IA editorial](../../../roles/especialista-ia-editorial.md)

## Antes de empezar

De Pipeline multiagente + humano traes un plano de cómo circula el material por etapas. Ahora vas a preguntarte por ese material: a quién pertenece, quién puede verlo, qué puede hacerse con él y qué ocurre con lo que la herramienta devuelve. De las clases anteriores traes también el registro de instrucciones y resultados, que aquí se vuelve una pieza de defensa.

Una advertencia que vale para toda la clase: esto no es asesoría legal. El derecho de autor, la protección de datos y los contratos dependen de la ley aplicable, del país, del texto firmado y del caso concreto. La clase te enseña a reconocer las preguntas, a no hacer cosas claramente arriesgadas y a saber cuándo llevar el asunto a una persona competente, con la información ordenada.

El caso conductor es inventado. Valeria Rojas recibe en la editorial de Lucía Ferrer el original de una autora, Inés Campos: un libro de memorias familiares con nombres reales, referencias a una enfermedad de su padre y tres poemas de otra persona citados completos. Para preparar el texto de contracubierta, Valeria está a punto de pegar el manuscrito entero en un servicio gratuito de IA. Le llevaría cinco minutos. La clase consiste en mirar despacio esos cinco minutos.

Vas a producir un archivo llamado `lista-legal-privacidad.md`: una lista de verificación para un uso concreto de IA, con las preguntas sobre derechos, datos y contratos, la respuesta que conoces, la que no conoces y los puntos que necesitan asesoría.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Separar en un caso concreto las cuestiones de derecho de autor, de datos personales y de confidencialidad.
2. Analizar qué derechos intervienen sobre el material que entra en una herramienta.
3. Explicar por qué una salida generada puede no estar protegida y por qué puede, a la vez, infringir derechos ajenos.
4. Leer las condiciones de un servicio buscando conservación, entrenamiento, terceros y titularidad.
5. Reducir los datos personales que entran en una herramienta sin estropear la tarea.
6. Identificar qué preguntas deben ir a asesoría y qué documentos acompañarlas.

## Por qué importa

El problema de Valeria no es que la tecnología sea peligrosa en abstracto. Es que un gesto muy pequeño, copiar y pegar, hace varias cosas a la vez: entrega a una empresa una obra inédita que la editorial quizá no tiene permiso de compartir; envía datos sobre la salud de una persona identificable que no sabe nada; transmite poemas de un tercero; y todo ello bajo unas condiciones que nadie de la editorial ha leído.

Si algo sale mal, no habrá un único perjudicado ni una única norma. La autora puede considerar roto su contrato o su confianza. La persona enferma o su familia puede alegar que se trataron sus datos. Y la contracubierta que salga puede parecerse demasiado a otra, o contener una frase que la editorial no pueda reclamar como suya.

A la vez, la respuesta no es prohibirlo todo. Muchas tareas pueden hacerse sin riesgo apreciable si se prepara el material: la contracubierta puede redactarse a partir de una sinopsis de diez líneas escrita por Valeria, sin nombres ni diagnósticos. Saber qué separar permite usar la herramienta y dormir tranquila.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Derechos sobre lo que entra | Copiar y transmitir son actos que pueden requerir permiso | Un uso interno no es automáticamente libre |
| Condiciones del servicio | Contrato que fija conservación, uso y titularidad | Decide qué pasa con tu material después |
| Datos personales | Información sobre personas identificables | La protege la ley aunque el texto sea ficción aparente |
| Protección de lo generado | Muchas leyes exigen autoría humana | Puede que no puedas impedir que otros lo copien |
| Parecido con obras ajenas | Una salida puede reproducir expresión existente | Publicarla puede infringir, sin intención |
| Procedencia | Registro de qué entró y qué salió | Permite responder a una reclamación |

## La idea, paso a paso

### Tres protecciones distintas

Cuando alguien pregunta «¿puedo subir esto?», suele estar haciendo tres preguntas mezcladas. Conviene separarlas porque se responden de forma distinta.

El **derecho de autor** protege las obras originales: la forma concreta en que alguien expresó algo, no las ideas ni los hechos sueltos. Lo autoriza quien tiene los derechos, que puede ser la autora, sus herederos o una editorial por contrato. La **protección de datos personales** protege a las personas sobre las que se habla, sean o no autoras. La **confidencialidad** nace de un acuerdo o de una obligación de secreto y puede cubrir cosas que no son obra ni dato personal, como las condiciones de un contrato o el calendario de un lanzamiento.

![Comparación entre derecho de autor, datos personales y confidencialidad: qué protege cada uno, quién puede autorizar y qué ocurre si la obra es pública](../../../assets/diagramas/clases/32-16-2.svg)

La comparación muestra que las tres tienen protagonistas diferentes, y de ahí la conclusión: resolver una no resuelve las otras. Que la autora permita usar herramientas no autoriza a enviar datos de su padre; que un texto no tenga datos de nadie no lo hace compartible si es inédito y ajeno. El cuadro deja de valer si se lee como una lista cerrada: pueden intervenir además marcas, derecho a la propia imagen, honor, leyes sectoriales o las normas de una institución.

### Lo que entra: derechos sobre el material de partida

Meter un texto en una herramienta externa implica, como mínimo, hacer una copia y transmitirla. Si el texto es tuyo por completo, la decisión es tuya. Si no lo es, necesitas saber con qué título lo tienes.

Una editorial que recibe un original para valorarlo no adquiere con ello derechos sobre la obra. Una que ha firmado un contrato de edición tiene los derechos que el contrato le cede, para los fines que dice. Que ese contrato permita publicar no responde necesariamente a si permite entregar el texto a un tercero para procesarlo. Algunos contratos recientes ya lo regulan; muchos anteriores no lo mencionan. El silencio no es un permiso claro, y la salida más limpia es preguntar por escrito.

Dentro de una obra hay a menudo obras de otras personas: citas largas, poemas, letras de canciones, fotografías, ilustraciones. La editorial puede tener licencia para reproducirlas en el libro y en nada más. Los tres poemas del manuscrito de Inés están en ese caso, y además habrá que comprobar si la propia publicación está autorizada, al margen de cualquier herramienta.

Los textos en dominio público pueden usarse sin permiso de autoría, pero el dominio público depende del país y de fechas, y una edición o traducción reciente de un texto antiguo puede tener derechos propios.

**Ejemplo y contraejemplo.** Pegar tu propio artículo para que te señalen erratas es una decisión tuya, revisable según las condiciones del servicio. Pegar la traducción que te entregó una colaboradora, cuyo contrato no dice nada de herramientas externas, para que la «mejore» afecta a sus derechos y a su trabajo, y requiere hablar con ella.

### Entradas que no parecen entradas

No todo lo que sale de la editorial sale por el cuadro de texto. Un archivo adjunto lleva a menudo comentarios, control de cambios, el nombre de quien lo editó y versiones anteriores de frases borradas. Una fotografía puede llevar la fecha y el lugar donde se tomó. Una captura de pantalla para pedir ayuda con una fórmula puede mostrar, al margen, la lista de anticipos pagados a tus autoras. Una herramienta integrada en el correo o en el procesador de textos puede leer el documento abierto sin que tú copies nada.

Por eso el inventario de entradas se hace mirando el archivo real y los permisos de la herramienta, no la intención. Antes de adjuntar, acepta o elimina los cambios en una copia, borra comentarios y propiedades del documento y recorta las capturas. Antes de activar un asistente integrado, averigua a qué carpetas y mensajes tiene acceso.

### A dónde va: leer las condiciones

Las **condiciones del servicio** son el contrato entre quien usa la herramienta y quien la ofrece. No hace falta entenderlo todo. Hay cinco cosas que conviene buscar y anotar con la fecha de consulta.

Primera, **conservación**: cuánto tiempo guarda el servicio lo que envías y si puedes borrarlo. Segunda, **entrenamiento**: si usa tus contenidos para mejorar sus modelos, si se puede desactivar y si la desactivación cubre también lo ya enviado. Tercera, **acceso de terceros**: si personas de la empresa pueden leer conversaciones, por ejemplo al revisar abusos, y qué subcontratistas intervienen. Cuarta, **titularidad y licencia**: qué dice sobre los derechos de lo que envías y de lo que recibes, y qué licencia concedes. Quinta, **responsabilidad**: qué garantiza el proveedor y qué carga sobre ti si la salida infringe derechos.

Las condiciones de una cuenta gratuita personal y las de un contrato de empresa del mismo proveedor pueden ser muy distintas. «Lo usamos en la oficina» no aclara nada: importa qué cuenta, qué plan y qué ajustes. Y cambian, así que una revisión de hace un año no basta.

Que un proveedor diga que «el usuario es propietario de las salidas» significa que, entre él y tú, no las reclama. No puede darte un derecho de autor que la ley no reconozca, ni protegerte de un tercero cuyo texto se haya reproducido.

### Lo que sale: ¿es protegible?

En muchos ordenamientos el derecho de autor exige autoría humana. La Oficina de Derechos de Autor de Estados Unidos publicó en enero de 2025 la segunda parte de su informe sobre inteligencia artificial, dedicada a esta cuestión. Concluye que el material generado puramente por IA, o con control humano insuficiente sobre los elementos expresivos, no queda protegido; que dar instrucciones, con la tecnología disponible cuando se escribió el informe, no basta por sí solo para convertir a quien las da en autor; y que sí puede protegerse la expresión humana que se perciba en el resultado, así como la selección, coordinación, arreglo o modificación creativa que haga una persona. El análisis es caso por caso. También señala que usar IA como herramienta de ayuda, o incluir material generado en una obra mayor, no quita la protección al conjunto.

Eso describe el criterio de una oficina de un país. Otros pueden tratarlo de modo distinto y los tribunales pueden matizarlo. La consecuencia práctica, sin embargo, es razonable en cualquier sitio: si el valor de algo que publicas depende de que nadie más pueda copiarlo, por ejemplo una ilustración central o un texto de marca, apoyarlo en una generación sin trabajo humano sustancial es arriesgado.

Fíjate en el matiz sobre el registro. Para sostener que hubo aportación humana necesitas poder mostrarla: versiones anteriores, lo que la herramienta propuso y lo que tú escribiste, cambiaste u ordenaste. El registro de procedencia no crea derechos, pero ayuda a probar hechos.

### Lo que sale: ¿infringe algo?

Que una salida no esté protegida no la hace libre de riesgo. Un modelo puede producir fragmentos muy parecidos a textos o imágenes existentes, sobre todo si se le pide «al estilo de» una persona concreta, que continúe una obra conocida o que reproduzca un personaje protegido. El estilo como tal no suele estar protegido, pero la expresión concreta, los personajes y ciertas imágenes reconocibles pueden estarlo, y las marcas tienen su propio régimen.

Quien publica responde de lo que publica. Decir «lo generó la máquina» no es, en principio, una defensa con la que convenga contar. Las medidas útiles son modestas: no pedir imitaciones de autorías vivas, buscar frases llamativas entre comillas antes de publicarlas, comparar imágenes generadas con búsquedas visuales y descartar lo que recuerde demasiado a algo concreto. Ninguna garantiza nada.

### Datos personales

Un **dato personal** es información sobre una persona identificada o identificable. En la Unión Europea lo regula el Reglamento General de Protección de Datos, y otros países tienen leyes propias con conceptos parecidos y diferencias importantes. Algunas categorías, como las relativas a la salud, las creencias o la vida sexual, reciben en el reglamento europeo una protección reforzada.

Un manuscrito de memorias está lleno de datos personales: la autora, su familia, vecinos, médicos. Que la autora decida contar su historia no autoriza a cualquiera a tratar esa información de cualquier manera. Enviar el texto a un proveedor es un tratamiento, puede implicar una transferencia a otro país y requiere una base legal que no se presume.

La herramienta más práctica es la **minimización**: usar solo los datos que la tarea necesita. Para una contracubierta no hacen falta nombres, fechas ni diagnósticos. Valeria puede escribir: «memorias de una hija sobre los últimos años de su padre, en un pueblo, con humor y sin sentimentalismo». El resultado será igual de útil y no habrá salido ningún dato.

La **seudonimización** consiste en sustituir los datos que identifican por etiquetas, guardando aparte la correspondencia. Reduce el riesgo, pero el texto sigue pudiendo contener pistas que permiten reconocer a alguien: «el único farmacéutico del pueblo» identifica tanto como un nombre. Por eso seudonimizar no es lo mismo que anonimizar.

### El semáforo de entradas

Para decidir deprisa en el día a día, dos preguntas cubren la mayoría de los casos: ¿tengo permiso para hacer esto con este material? ¿contiene información sensible sobre alguien o secretos?

![Matriz de cuatro cuadrantes que cruza si tienes permiso para usar un material y si contiene datos sensibles, para decidir si puede entrar en una herramienta externa](../../../assets/diagramas/clases/32-16-3.svg)

La matriz da cuatro respuestas, desde «puede entrar» hasta «no entra y avisa». Lo que sostiene es que la ausencia de permiso bloquea por sí sola, aunque el contenido parezca inocuo. No vale cuando la duda está en una de las dos preguntas: «creo que tenemos permiso» se trata como que no lo tienes hasta comprobarlo.

### El camino completo

![Secuencia de cuatro preguntas que se hacen ante cualquier uso de IA: qué entra, a dónde va, qué sale y quién responde de publicarlo](../../../assets/diagramas/clases/32-16-1.svg)

El flujo resume las cuatro preguntas en el orden del recorrido del material. Lo que muestra es que los riesgos no viven en un solo punto: entrada, destino, salida y publicación tienen cada uno el suyo. El dibujo se queda corto en proyectos con muchas etapas, donde las cuatro preguntas se repiten en cada traspaso.

### Obligaciones de transparencia y norma europea

El Reglamento de Inteligencia Artificial de la Unión Europea, Reglamento (UE) 2024/1689, establece obligaciones graduadas, entre ellas de transparencia sobre ciertos contenidos generados y, para quienes proveen modelos de propósito general, de contar con una política de respeto al derecho de autor europeo y publicar un resumen del contenido usado para entrenar. Las fechas de aplicación son escalonadas y han estado en discusión, así que conviene comprobarlas en la fuente vigente antes de sacar conclusiones. Para una editorial que usa herramientas, lo importante es no suponer que cumplir las reglas de una plataforma equivale a cumplir la ley, ni al revés.

### Contratos con quienes crean contigo

Gran parte de los riesgos de una editorial no se resuelven mirando la ley general, sino los acuerdos que firma. Con la inteligencia artificial han aparecido preguntas que muchos contratos anteriores no contestan, y conviene revisarlas en las dos direcciones.

La primera dirección es qué puede hacer la editorial con lo que recibe. ¿Puede procesar el texto, la traducción o las ilustraciones con herramientas externas? ¿Para qué tareas: revisión de erratas, textos promocionales, adaptaciones, voz sintética? ¿Puede usarse para entrenar o ajustar un modelo, propio o ajeno? Son permisos distintos, y es razonable que alguien acepte el primero y rechace el último.

La segunda dirección es qué declara quien entrega. Una editorial querrá saber si el texto o las imágenes contienen material generado, con qué grado de intervención humana y si la persona puede garantizar que tiene los derechos que cede. Pedirlo sin definir los términos produce respuestas inútiles: «no usé IA» puede convivir con haber usado un corrector automático. Por eso conviene nombrar usos concretos en lugar de la etiqueta general.

Una cláusula clara dice qué se permite, qué se prohíbe, qué hay que comunicar, qué pasa con los datos y qué ocurre si cambia la herramienta. Redactarla es trabajo jurídico. Lo que sí puedes hacer tú es llevar a esa redacción la lista de tareas reales, porque una cláusula escrita sin conocer el trabajo suele prohibir lo que ya se hace o permitir lo que nadie quería.

No olvides a quienes no firman contrato contigo y aparecen en la obra: la persona entrevistada, quien cede una foto familiar, el participante de un taller cuyo relato se reproduce. Lo que consintieron al hablar contigo probablemente no incluía que su testimonio pasara por un servicio externo.

### Voz e imagen de las personas

La voz, el rostro y el nombre de una persona pueden estar protegidos con independencia de cualquier obra. Clonar la voz de una narradora, generar un retrato realista de una persona viva para una portada o atribuir a alguien una frase inventada plantea problemas de consentimiento, honor, propia imagen y engaño al público que no se resuelven con el derecho de autor.

La Oficina de Derechos de Autor de Estados Unidos dedicó la primera parte de su informe, publicada en julio de 2024, a las réplicas digitales, y recomendó legislar a nivel federal. Que una oficina recomiende una ley indica que la protección existente le pareció insuficiente, al menos allí. En cada país la respuesta es distinta.

La regla prudente es sencilla: no generes la voz ni la imagen reconocible de nadie sin su permiso escrito, específico para ese uso, con duración y ámbito, y con la posibilidad de saber cómo se usará. La clase Voz sintética trata el caso del audiolibro.

### Qué hacer cuando algo ya salió mal

Tarde o temprano alguien envía lo que no debía o publica algo que provoca una queja. Improvisar empeora las cosas, así que conviene tener escritos los primeros pasos.

Primero, **detén** el uso: no envíes más material y no borres todavía tus propios registros, que necesitarás. Segundo, **anota** qué salió, cuándo, a qué servicio, con qué cuenta y quién lo hizo. Tercero, usa las opciones de **borrado o retirada** que ofrezca el proveedor y guarda la respuesta, sin prometer a nadie que eso elimina todas las copias. Cuarto, **avisa** dentro de la editorial a quien tenga la responsabilidad; si hay datos personales, puede haber plazos legales de notificación que corren desde que se conoce el hecho, y eso se consulta de inmediato. Quinto, **habla** con las personas afectadas según el consejo recibido, con hechos y sin minimizar.

Una cultura donde quien se equivoca teme contarlo garantiza que te enterarás tarde. Vale más agradecer el aviso y arreglar el procedimiento que hizo fácil el error.

### Qué llevar a asesoría

Una consulta útil no es «¿podemos usar IA?». Es algo como: «queremos usar tal servicio, con tal plan, para tal tarea, con este material, del que tenemos estos contratos; estas son sus condiciones consultadas en tal fecha; nuestras dudas son estas tres». Con eso, quien asesora puede responder, y tú ahorras tiempo y dinero.

Van a asesoría, como mínimo: cláusulas de contratos de autoría, traducción o ilustración; tratamientos de datos sensibles o de menores; publicaciones donde lo generado es parte esencial; reclamaciones recibidas; y cualquier uso que, de salir mal, no puedas deshacer.

## Ejemplo guiado

Caso ficticio, con respuestas que ilustran el método y no resuelven ningún caso real.

**Antes.** La intención de Valeria: «Pego el manuscrito completo y pido una contracubierta vendedora».

Recorre las cuatro preguntas. **Qué entra:** el original de Inés Campos, inédito; datos de salud de su padre, nombrado; tres poemas de otra persona. **A dónde va:** un servicio gratuito cuyas condiciones no ha leído. **Qué sale:** un texto breve, quizá con tópicos, quizá con un detalle íntimo que la autora no querría en la contracubierta. **Quién publica:** la editorial.

Semáforo: permiso, no comprobado; sensibles, sí. No entra.

**Después.** Valeria escribe su propia ficha de doce líneas: tema, tono, época aproximada, dos escenas descritas sin nombres y el lector al que se dirige. Consulta las condiciones de la herramienta aprobada por la editorial y anota la fecha. Pide cinco arranques de contracubierta, descarta tres por genéricos, reescribe uno y completa a mano el resto. Registra la ficha, la instrucción, las cinco propuestas y el texto final.

Y abre un fragmento de `lista-legal-privacidad.md`:

| Pregunta | Respuesta | Estado |
| --- | --- | --- |
| ¿Permite el contrato procesar el original con terceros? | No lo menciona | Consultar a asesoría y preguntar a la autora |
| ¿Hay autorización para los tres poemas? | No consta | Bloquea la publicación, no solo el uso de IA |
| ¿Se informó a las personas nombradas? | No consta | Asesoría |
| ¿Entra algún dato personal en la herramienta? | No, solo la ficha redactada | Verificado releyendo la ficha |
| ¿Conserva o entrena con lo enviado? | Según condiciones consultadas en la fecha anotada | Revisar en seis meses o ante cambios |

El resultado más valioso no fue la contracubierta. Fue descubrir el problema de los poemas, que habría existido con o sin inteligencia artificial y que nadie había mirado.

### Lo que cambió entre el antes y el después

Compara las dos versiones. En la primera, la herramienta recibía una obra completa que la editorial solo tenía para valorar, y todo el riesgo se asumía para ahorrar media hora de resumen. En la segunda, el resumen lo hace una persona que ha leído el libro, y la herramienta trabaja sobre palabras que la editorial escribió. La calidad del resultado depende ahora de lo bien que Valeria entienda la obra, que es exactamente de lo que debería depender una contracubierta.

Queda un cabo suelto que conviene reconocer. La propia ficha describe la historia de una familia real. Sin nombres ni diagnósticos identifica mucho menos, pero la editorial la publicará asociada a la autora. Lo que diga la contracubierta sobre su padre necesita el visto bueno de Inés, lo haya redactado quien lo haya redactado.

### Segundo caso: la portada con un parecido

Jorge genera para otro libro, también inventado, una ilustración de cubierta. Pidió «un faro al atardecer, estilo de grabado antiguo». No nombró a ningún artista. El resultado le gusta, y en una esquina aparece algo que recuerda a una firma ilegible.

Esa marca es una señal para detenerse. No demuestra que la imagen copie una obra concreta: los modelos de imagen pueden añadir trazos con forma de firma porque aparecen en muchas imágenes. Tampoco demuestra lo contrario. Jorge hace una búsqueda visual inversa, no encuentra nada parecido y anota que la búsqueda no es exhaustiva. Borra la falsa firma, redibuja el faro a partir de fotografías que tiene permiso para usar, cambia la composición y conserva las capas de su archivo.

En el registro escribe qué herramienta usó, la instrucción, la imagen de partida y lo que hizo después. En la lista de publicación marca que la plataforma de destino puede pedir declarar imágenes generadas aunque se hayan modificado, así que hay que consultar su política antes de subir. Si el resultado final conserva partes sustanciales de la generación, no presume exclusividad sobre ellas y se lo dice a Lucía antes de usar la imagen también en mercancía.

El caso muestra que «no encontré nada» es un dato con alcance limitado y que la decisión de publicar sigue siendo de una persona que acepta un riesgo conocido.

## Práctica

**Materiales.** Un uso de IA real o planeado. Las condiciones de una herramienta que uses o que podrías usar. Si no usas ninguna, elige las de un servicio de tu interés y léelas sin crear cuenta.

**Paso 1 (15 minutos).** Describe el uso en `caso.md`: tarea, material, herramienta, quién publica.

**Paso 2 (20 minutos).** Haz el inventario de lo que entra: obras y sus titulares, personas identificables, secretos. Marca lo que no sabes.

**Paso 3 (30 minutos).** Lee las condiciones y anota en `condiciones.md` las cinco respuestas, con fecha de consulta y el apartado donde lo dice. Si no lo encuentras, escribe «no encontrado».

**Paso 4 (15 minutos).** Reescribe la entrada aplicando minimización. Compara qué pierde la tarea.

**Paso 5 (25 minutos).** Completa `lista-legal-privacidad.md` con las preguntas, respuestas, estado y destinatario de cada duda.

**Paso 6 (10 minutos).** Redacta la consulta a asesoría en menos de una página.

**Entregables:** `caso.md`, `condiciones.md`, `lista-legal-privacidad.md` y la consulta redactada.

## Ejercicios

**1. Separa las tres protecciones.** «Quiero subir las actas de nuestro jurado para resumirlas.»
*Criterio de aceptación:* identifica confidencialidad y datos personales y razona si hay obra protegida. *Pista:* los comentarios del jurado hablan de personas y de originales ajenos.

**2. La cláusula ausente.** Redacta el mensaje a una ilustradora cuyo contrato no menciona herramientas de IA.
*Criterio de aceptación:* dice qué se quiere hacer, con qué, qué pasa con sus imágenes, pide respuesta por escrito y no presume el sí.

**3. Minimiza.** Toma un párrafo inventado con un nombre, un barrio, una profesión y una enfermedad y prepáralo para pedir una revisión de claridad.
*Criterio de aceptación:* no permite identificar a la persona y conserva la dificultad de redacción. *Solución comentada:* no basta con cambiar el nombre; hay que cambiar o borrar la combinación de barrio y profesión.

**4. ¿Protegible?** Compara tres portadas hipotéticas: generada con una sola instrucción; generada y luego redibujada en gran parte; diseñada a mano con un fondo generado.
*Criterio de aceptación:* razona sobre aportación humana perceptible, sin afirmar un resultado seguro, y dice qué pruebas guardarías.

**5. Lee una condición.** Elige una frase de unas condiciones sobre uso de contenidos y explícala en lenguaje sencillo.
*Criterio de aceptación:* distingue licencia concedida, finalidad y duración, y marca lo que no está claro.

**6. Consulta completa.** Convierte «¿es legal?» en tres preguntas concretas para tu caso.
*Criterio de aceptación:* cada una puede responderse y va acompañada del documento pertinente.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Se sube un original recibido para valorar | Se cree que tenerlo da derecho a usarlo | Pedir permiso o trabajar sin el texto |
| «El proveedor dice que la salida es mía» | Se confunde contrato con protección legal | Distinguir lo que cede el proveedor de lo que reconoce la ley |
| Datos de terceros en la instrucción | Se pega el documento entero por comodidad | Minimizar antes de enviar |
| Se desactiva el entrenamiento y se sube todo | Se cree que era el único riesgo | Revisar conservación, acceso y permisos |
| Imitación de una autora viva | Se piensa que el estilo no tiene dueño y todo vale | No pedir imitaciones y comprobar parecidos |
| No se puede probar la aportación humana | No se guardaron versiones | Registrar entradas, salidas y cambios |

El más frecuente es el tercero, porque pegar entero es más rápido que escribir una ficha. El más difícil de reparar es el primero: lo enviado no vuelve, aunque borres la conversación de tu pantalla.

## Autoevaluación

**1. ¿Qué diferencia hay entre derecho de autor y protección de datos en un libro de memorias?**

<details><summary>Respuesta</summary>

El primero protege la expresión de quien escribe; la segunda, a las personas de las que se habla. Puede tenerse autorización de una y faltar la de otra.

</details>

**2. ¿Valorar un manuscrito autoriza a procesarlo con una herramienta externa?**

<details><summary>Respuesta</summary>

No se puede presumir. Depende del acuerdo y de la ley aplicable; lo prudente es pedir permiso expreso.

</details>

**3. Nombra cinco cosas que buscar en las condiciones de un servicio.**

<details><summary>Respuesta</summary>

Conservación, entrenamiento, acceso de terceros, titularidad y licencia, y reparto de responsabilidad.

</details>

**4. Según el informe de la Oficina de Derechos de Autor de Estados Unidos de 2025, ¿bastan las instrucciones para ser autor de la salida?**

<details><summary>Respuesta</summary>

No por sí solas, con la tecnología disponible al escribirse. Puede protegerse la expresión humana perceptible y la selección, arreglo o modificación creativa, caso por caso. Es el criterio de un país.

</details>

**5. Si una salida no está protegida, ¿puede infringir?**

<details><summary>Respuesta</summary>

Sí. Puede reproducir expresión ajena, un personaje o una marca. Son cuestiones independientes.

</details>

**6. ¿Por qué seudonimizar no equivale a anonimizar?**

<details><summary>Respuesta</summary>

Porque la correspondencia existe y el contexto puede identificar a la persona aunque no aparezca su nombre.

</details>

**7. ¿Qué es minimizar?**

<details><summary>Respuesta</summary>

Usar solo la información que la tarea necesita, por ejemplo una ficha redactada en vez del manuscrito.

</details>

**8. ¿Qué acompaña a una buena consulta legal?**

<details><summary>Respuesta</summary>

La tarea, la herramienta y el plan, el material, los contratos, las condiciones con fecha y las dudas concretas.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Derecho de autor | copyright | Protección legal de la expresión original de una obra |
| Titular de derechos | rights holder | Quien puede autorizar o prohibir un uso |
| Dato personal | personal data | Información sobre una persona identificada o identificable |
| Confidencialidad | confidentiality | Deber de no revelar, por acuerdo o por secreto |
| Condiciones del servicio | terms of service | Contrato entre usuario y proveedor de una herramienta |
| Minimización | data minimisation | Tratar solo los datos necesarios |
| Seudonimización | pseudonymisation | Sustituir identificadores guardando aparte la correspondencia |
| Autoría humana | human authorship | Aportación creativa de una persona exigida para proteger |
| Dominio público | public domain | Obras cuyo uso no requiere permiso de explotación |
| Licencia | licence | Permiso para usar una obra en condiciones definidas |

## Evidencia y criterio de aceptación

El artefacto es `lista-legal-privacidad.md`. Comprueba que:

- describe el uso, la herramienta y el plan con fecha;
- inventaría obras, titulares, personas y secretos que entran;
- recoge las cinco respuestas de las condiciones o declara que no se encontraron;
- aplica minimización y muestra la entrada final;
- distingue lo verificado, lo desconocido y lo que requiere asesoría;
- no afirma conclusiones legales que no tienen respaldo.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | «Sin problemas» sin inventario ni condiciones |
| Suficiente | Tres protecciones separadas, condiciones anotadas y dudas señaladas |
| Sólido | Además minimiza, cita apartados, redacta la consulta y fija cuándo revisar |

## Límites

Una lista de verificación también puede volverse un trámite. Si se rellena después de haber usado la herramienta, o si todas las casillas dicen «sí» sin un documento detrás, da una tranquilidad falsa y además deja constancia escrita de una comprobación que no ocurrió. Úsala antes, con los papeles delante, y permite que la respuesta sea «no lo sé». Esa respuesta es la que protege, porque detiene el uso hasta que alguien averigüe.

Piensa además en la proporción. Exigir consulta jurídica para cada petición de sinónimos hará que nadie consulte nada cuando de verdad importe. Conviene acordar de antemano qué usos son corrientes y quedan cubiertos por una regla general, cuáles piden una anotación y cuáles no pueden empezar sin visto bueno. Ese reparto es una decisión de la editorial, se revisa cuando cambian las herramientas o las normas, y debe estar escrito donde lo encuentre quien acaba de incorporarse.

La clase no resuelve qué es legal en tu país ni interpreta contratos. La relación entre entrenamiento de modelos y derechos de autor se discute en tribunales y parlamentos; se trata en Datos de entrenamiento y licencias. Los contratos editoriales y las licencias se estudian a fondo en el bloque de propiedad intelectual y derechos.

Las referencias a Estados Unidos y a la Unión Europea son ejemplos de marcos concretos, no el mapa del mundo. Si publicas en varios países, pueden aplicarse varias normas a la vez.

Hay además cuestiones éticas que la ley no cierra. Que algo sea lícito no significa que la autora, la traductora o la ilustradora lo acepten. Contarles de antemano cómo se usan las herramientas con su trabajo evita conflictos que ningún contrato arregla después.

Sobre accesibilidad: redacta la lista con lenguaje claro y estados escritos con palabras, para que pueda usarla cualquier persona del equipo, también con lector de pantalla.

### Preguntas frecuentes

**Si borro la conversación, ¿desaparece lo que envié?** No necesariamente. Depende de las condiciones de conservación del servicio; compruébalas.

**¿Una herramienta instalada en mi ordenador elimina el problema?** Reduce la transmisión a terceros si de verdad no envía nada fuera, cosa que hay que verificar. No resuelve el permiso sobre el material ni los derechos sobre la salida.

**¿Puedo citar los poemas si son pocos versos?** Los límites de la cita dependen de cada ley y del uso. No hay un número universal; consulta.

**¿Basta con que la autora diga que sí por teléfono?** Te orienta, pero no te protege bien ni a ti ni a ella. Confírmalo por escrito, describiendo la tarea, la herramienta y el material, para que las dos partes recuerden lo mismo dentro de un año y para que quien herede el proyecto sepa qué se autorizó.

## Fuentes

- Oficina de Derechos de Autor de Estados Unidos, *Copyright and Artificial Intelligence, Part 2: Copyrightability*, enero de 2025. Qué respalda: la exigencia de autoría humana, el papel de las instrucciones y de la modificación creativa (oficial, consultada el 2026-12-26).
- Reglamento (UE) 2024/1689, de Inteligencia Artificial. Qué respalda: las obligaciones de transparencia y las de los proveedores de modelos de propósito general sobre derechos de autor; las fechas deben verificarse (sugerida, no consultada en esta versión).
- Reglamento (UE) 2016/679, General de Protección de Datos. Qué respalda: el concepto de dato personal, las categorías especiales, la minimización y la seudonimización (sugerida, no consultada en esta versión).
- Convenio de Berna para la Protección de las Obras Literarias y Artísticas. Qué respalda: el marco internacional de protección de las obras (sugerida, no consultada en esta versión).
- Directiva (UE) 2019/790 sobre los derechos de autor en el mercado único digital. Qué respalda: las excepciones de minería de textos y datos y la reserva de derechos (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Esta clase se apoya en IA asistida vs generada para distinguir cuánta aportación humana hubo, y en Pipeline multiagente + humano para localizar por dónde circula el material. Continúa en Datos de entrenamiento y licencias, en Seguridad y confidencialidad de manuscritos y en Registro de procedencia de intervenciones.

Además de la ley, quien publica acepta las reglas de cada tienda y distribuidora, que no son iguales entre sí y cambian. Ese es el tema de Políticas de plataformas sobre IA, donde aprenderás a consultarlas, fecharlas y convertirlas en acciones antes de subir un libro.

---

<div align="center">

**[← Clase 32.15](../../32/15/README.md) · [📘 Bloque 32](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 32.17 →](../../32/17/README.md)**

[⏮ Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [Bloque 33 ⏭](../../../partes/33-investigacion-y-documentacion.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
