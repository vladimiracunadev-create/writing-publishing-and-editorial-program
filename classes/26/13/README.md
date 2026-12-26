<div align="center">

# 📗 Clase 26.13 — Lectores de pantalla y pruebas con usuarios

**Bloque 26 · Digital publishing, EPUB y accesibilidad · clase 13 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 26.12](../../26/12/README.md) · [📘 Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.14 →](../../26/14/README.md)**

[⏮ Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [Bloque 27 ⏭](../../../partes/27-metadatos-identificadores-y-descubribilidad.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md) · [Especialista en accesibilidad editorial](../../../roles/especialista-accesibilidad.md) · [Especialista en metadatos e ONIX](../../../roles/especialista-metadatos-onix.md) · [Archivista y especialista en preservación digital](../../../roles/archivista-preservacion-digital.md)

## Antes de empezar

Ya preparaste un capítulo con encabezados, listas, tablas y notas correctas, describiste imágenes y recorriste las pautas. Todo eso son hipótesis sobre cómo funcionará tu libro. Esta clase es donde se ponen a prueba. Vas a aprender a usar un lector de pantalla, el teclado y la ampliación para detectar problemas por tu cuenta, y luego a organizar una sesión con personas que usan tecnologías de apoyo, sin convertirlas en comprobadoras gratuitas de tus errores.

El caso es inventado. Ana Soto prepara para una asociación de vecinos un libro digital de memoria del barrio: capítulos con testimonios, fotografías con descripción, un mapa, una cronología en tabla y notas con fuentes. El validador no muestra errores y ella está satisfecha. La asociación invita a Julián, que es ciego y lee con lector de pantalla, y a Rosa, que tiene baja visión y amplía mucho. En diez minutos aparecen cosas que Ana no había visto: la cronología se oye como una ristra de fechas, las notas no permiten volver y el mapa, al ampliar, queda fuera de la pantalla.

Producirás `protocolo-prueba.md` y `resultados-prueba.md`: tareas, consentimiento, hallazgos con evidencia y correcciones. Necesitas el capítulo de la clase anterior u otro libro digital propio, un lector de pantalla gratuito o el de tu sistema, y, para la sesión, una o dos personas que acepten participar.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Hacer una autoprueba con teclado, ampliación y lector de pantalla, distinguiendo sus límites.
2. Recorrer un libro digital con las órdenes básicas de un lector de pantalla y registrar lo que oyes.
3. Diseñar tareas observables que respondan a usos reales del libro.
4. Obtener consentimiento informado, acordar compensación y cuidar los datos de participantes.
5. Observar una sesión sin guiar ni defender, separando lo que viste de lo que interpretaste.
6. Priorizar hallazgos por su efecto y comprobar las correcciones.

## Por qué importa

Un libro puede cumplir en el papel y fallar en el uso. Las herramientas automáticas miden una parte; la inspección manual descubre otra; solo el uso revela si la tarea se puede completar en la práctica, con los programas reales y con las estrategias de cada persona, que no son las tuyas. Quien usa un lector de pantalla a diario navega de un modo que un autor novato no imagina.

Además, involucrar a personas usuarias es una cuestión de respeto. Se diseña con ellas y no solo para ellas. Eso exige tratarlas como colaboradoras con conocimiento experto: con información clara, tiempos cuidados y pago justo.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Autoprueba | Simular usos con teclado, zoom y voz | Quita errores evidentes antes de molestar a otros |
| Lector de pantalla | Convierte la estructura en voz o braille | Muestra lo que la máquina realmente entrega |
| Tareas | Acciones con un final observable | Transforman opiniones en hechos |
| Consentimiento | Acuerdo informado y revocable | Protege a la persona y tus datos |
| Observación | Registrar sin intervenir | Evita que tu ayuda oculte el problema |
| Priorización | Efecto en la tarea y alcance | Decide qué arreglar primero con razones |

## La idea, paso a paso

### Qué es un lector de pantalla

Un **lector de pantalla** es un programa que convierte lo que hay en la pantalla en voz o en salida braille, y que permite a la persona moverse y actuar con órdenes, habitualmente de teclado o, en dispositivos táctiles, con gestos. No lee «la imagen» de la pantalla: consulta la estructura que las aplicaciones exponen, por eso la semántica de la clase anterior es su materia prima.

Hay varios. En Windows, NVDA es gratuito y de código abierto, y JAWS es comercial y muy extendido. En Apple, VoiceOver viene integrado en el sistema, y en Android, TalkBack. Las aplicaciones de lectura de EPUB no responden igual a todos, y cada combinación de programa, aplicación y sistema puede comportarse distinto. Anota siempre la combinación exacta con sus versiones.

### Aprender lo mínimo para probar

No necesitas dominar un lector de pantalla para usarlo como herramienta de revisión, pero sí aprender a no mirar la pantalla y a moverte como lo haría alguien. En modo de lectura, los lectores para ordenador ofrecen navegación rápida por tipo de elemento: con una sola tecla se salta al siguiente encabezado, enlace o tabla, y hay una ventana que lista encabezados y enlaces. En NVDA, por ejemplo, la tecla H salta al siguiente encabezado, T a la siguiente tabla y una combinación abre la lista de elementos. Consulta la guía de tu versión, porque los atajos se configuran y cambian, y algunas aplicaciones de lectura manejan el teclado a su manera.

Lo importante es el recorrido: escuchar desde el principio durante un rato; saltar por encabezados; abrir la lista de enlaces y ver si se entienden fuera de contexto; entrar en una tabla y moverte por celdas; activar una nota y volver; pasar de capítulo; y buscar una palabra.

Silencia tu expectativa. Si ves el texto a la vez, tu cerebro completa lo que el programa no dijo. Cubre la pantalla o baja el brillo al mínimo y apunta lo que oyes literalmente.

### La prueba con teclado

Sin ratón ni dedo, recorre las funciones del libro. Comprueba que se alcanzan todos los controles y enlaces con la tecla de tabulación u otras órdenes, que el foco se ve, que el orden tiene sentido, que no quedas atrapado en un componente y que puedes activar y desactivar lo que se abre. En un libro lineal, la prueba es breve; con desplegables, reproductores o cuestionarios, es la que más fallos destapa.

### La prueba de ampliación

Aumenta el tamaño de la letra al máximo de la aplicación y, aparte, usa la ampliación del sistema. Busca texto cortado, superpuesto o desaparecido; columnas que obligan a desplazarse de lado; imágenes que no se reescalan; tablas que se salen; botones que quedan fuera. Prueba modo oscuro y un tema de alto contraste si existen. Quien amplía mucho solo ve un fragmento de la página y pierde el contexto, de modo que las relaciones que dependen de la posición se rompen: un rótulo lejos de su campo, una leyenda lejos de su gráfico.

### Los límites de la autoprueba

Tu uso del lector de pantalla será torpe y distinto del de alguien experto. Puedes declarar como problema algo que una persona resuelve con un atajo, o pasar por alto lo que a ella le frustra. La autoprueba sirve para eliminar defectos evidentes y preparar la sesión, no para sustituirla. Las guías del consorcio web recomiendan hacer primero una revisión inicial, evaluar a lo largo del desarrollo y combinar la participación de usuarios con la comprobación contra criterios, porque ninguna de las dos basta sola.

![Ciclo de cinco etapas de una prueba de accesibilidad: preparar el archivo, probarlo uno mismo, observar a personas usuarias, corregir y volver a comprobar](../../../assets/diagramas/clases/26-13-1.svg)

El ciclo coloca la sesión con personas después de la autoprueba y antes de la corrección, y devuelve el trabajo a una nueva comprobación. La conclusión es que la prueba no es un trámite final, sino un bucle que se cierra cuando las tareas funcionan. No significa que se repita indefinidamente: el ciclo termina cuando lo pendiente queda declarado y decidido.

### Qué preguntar antes de reclutar

Decide primero qué quieres saber. «¿Es accesible?» no se puede probar; «¿puede alguien encontrar el testimonio de la calle del Molino y volver a la nota?» sí. Define el público del libro y a quién necesitas: quien usa lector de pantalla, quien amplía, quien usa teclado o conmutador, quien tiene dificultades de lectura. No existe la persona representativa de una discapacidad, y lo que diga una no vale para todas. Con pocas personas obtendrás hallazgos valiosos, no estadísticas.

Recluta a través de asociaciones, bibliotecas o redes, explicando con claridad en qué consiste, cuánto dura y qué se paga. No pidas a amistades que hagan de voluntarias eternas. Pregunta qué necesitan para participar: formato de los documentos, transporte, tiempo adicional, intérprete, uso de su propio equipo. Que usen su equipo suele ser mejor, porque conocen su configuración.

### Consentimiento y datos

Antes de empezar, la persona debe saber quién organiza, para qué, qué se observará, si se grabará pantalla o voz, quién verá los registros, cuánto se conservarán, cómo pedir que se borren y que puede parar o retirarse sin consecuencias. Escríbelo en un formato accesible y léelo en voz alta si hace falta. Pide permiso específico para grabar. Recoge solo lo que necesitas: no hace falta el diagnóstico médico de nadie para saber que usa un lector de pantalla. Guarda los datos con acceso limitado y usa códigos en lugar de nombres en las notas. Las normas sobre protección de datos dependen de la ley aplicable; esto no es asesoría legal.

La compensación debe reconocer tiempo y experiencia. Acuérdala antes, págala aunque la sesión se interrumpa, y ofrece una forma que la persona pueda usar. No la cambies según el número de errores encontrados.

### Diseñar tareas

Una buena tarea describe un objetivo real sin decir cómo lograrlo. «Busca la historia sobre la panadería y averigua en qué año cerró» es buena; «Pulsa el encabezado del capítulo tres» no, porque ya dice el camino. Cada tarea necesita un final observable y un criterio de éxito. Prepara entre cuatro y seis, ordenadas de más sencilla a más exigente, y que toquen lo que el libro pide: encontrar, leer una tabla, consultar una nota, comprender una imagen o un mapa, moverse entre capítulos.

Redacta también las preguntas de cierre y un plan para cuando algo falle: si la persona no logra la tarea en un tiempo razonable, se le agradece, se anota y se pasa a la siguiente. No se examina a nadie.

![Secuencia de seis momentos de una sesión de prueba: acogida, consentimiento, preguntas de contexto, tareas, preguntas finales y cierre con pago](../../../assets/diagramas/clases/26-13-3.svg)

El flujo muestra una sesión de una hora, con los momentos humanos antes y después de las tareas. Sostiene que el consentimiento y el contexto no son un preámbulo que se pueda recortar, y que el cierre abierto recoge lo que las tareas no preguntaron. No vale como horario rígido: algunas personas necesitarán más tiempo o pausas, y se planifica con holgura.

### Moderar sin estorbar

Durante la sesión, tu papel es observar. Explica que se prueba el libro y no a la persona, que no hay respuestas equivocadas y que puede pensar en voz alta si quiere; con el lector de pantalla hablando, a veces es más cómodo comentar al terminar cada tarea. Evita «¿has visto que...?» y «es que ahí va un botón». Si te preguntan cómo se hace algo, responde «¿cómo lo harías tú?». Si se atasca mucho, pregunta qué esperaba que ocurriera.

Guarda silencio aunque te cueste. La urge de explicar el diseño es la forma más común de perder el hallazgo. Si algo te duele, anótalo y sigue.

### Tomar notas útiles

Separa en columnas lo observado, lo dicho y tu interpretación. Observado: «oyó "enlace, 3" en la nota y no volvió». Dicho: «no sé cómo regresar». Interpretación: «falta enlace de vuelta o no se anuncia». Anota la hora, la tarea, la combinación de programas y si completó con o sin ayuda. Si grabas, úsalo para verificar, no para sustituir las notas.

### Distinguir el origen del problema

No todo lo que falla es culpa del libro. La causa puede estar en el marcado, en la aplicación de lectura, en el lector de pantalla, en la configuración o en la familiaridad de la persona con la herramienta. Para distinguirlas, prueba el mismo archivo en otra aplicación o repite el paso con otro lector. Si el problema aparece en varias combinaciones, probablemente es tuyo. Si aparece en una, documenta la combinación y decide si puedes rodearlo sin romper las demás.

### Priorizar y decidir

Cada hallazgo se valora por dos preguntas: ¿impide la tarea o la dificulta?, ¿afecta a una zona o al libro entero? El esfuerzo de arreglar es un tercer dato, útil para ordenar entre iguales, pero no para disimular la gravedad. Un problema que impide, aunque sea difícil, va primero.

![Cuatro cuadrantes que cruzan si el hallazgo impide o solo dificulta una tarea con si afecta a una zona o a todo el libro](../../../assets/diagramas/clases/26-13-2.svg)

La matriz sostiene una política sencilla de decisión y obliga a mirar el alcance, porque un defecto repetido en la plantilla pesa más que uno aislado. No vale cuando la tarea afectada es marginal y otra local es esencial: un fallo en el único mapa de una guía puede ser más grave que un defecto general menor. Ajusta con el propósito del libro.

### Comprobar la corrección

Arreglar no termina el trabajo. Repite la tarea afectada con la nueva versión y, si es posible, con la misma persona, pagando ese tiempo también. Vigila las regresiones: una corrección puede romper otra cosa. Registra versión, resultado y lo que quede pendiente.

### Informar sin exagerar

El informe dice qué se probó, con quién en términos generales, con qué combinaciones, qué se logró, qué no y qué límites tiene. No afirmes que «las personas ciegas pueden leerlo» a partir de una sesión. Di «una persona usuaria de lector de pantalla completó las cinco tareas con esta combinación». Pide permiso antes de citar frases y devuelve el informe o un resumen a quien participó.

### Braille, gestos y dispositivos táctiles

La voz no es la única salida. Algunas personas leen con línea braille, que presenta el texto en una fila de celdas. En braille importan cosas que con voz pasan inadvertidas: la ortografía exacta, porque se lee letra a letra; los espacios y separadores usados como adorno, que llenan la línea de signos; y las abreviaturas sin desarrollar. Si tus participantes usan braille, inclúyelo en el contexto de la sesión y no des por hecho que la experiencia es la misma que con voz.

En teléfonos y tabletas, el lector de pantalla se maneja con gestos: deslizar para pasar al siguiente elemento, tocar dos veces para activar, y un menú para elegir qué tipo de elemento recorrer. Muchas personas leen precisamente en el teléfono, de modo que una prueba hecha solo en ordenador puede perder el escenario principal. Antes de la sesión, pregunta dónde suele leer cada persona y prueba tú ese entorno al menos una vez.

### Probar temprano y en pequeño

No esperes a tener el libro terminado. Un capítulo de muestra con una tabla, una nota y una imagen compleja basta para detectar problemas de plantilla que, si se descubren al final, obligan a rehacer treinta capítulos. Las pruebas informales al principio, una persona intentando encontrar un dato en un borrador durante veinte minutos, pueden ahorrar más que una sesión formal al final. El pago y el consentimiento siguen siendo necesarios, aunque la sesión sea breve.

También puedes probar prototipos de la interacción más arriesgada antes de construirla. Si tu libro tendrá un cuestionario, prueba primero una sola pregunta con sus controles. Cambiar el diseño de una pregunta es fácil; cambiar cincuenta no.

### Sesiones a distancia

Las sesiones remotas amplían quién puede participar y ahorran desplazamientos, pero añaden fricciones: compartir pantalla con lector de pantalla puede requerir ajustes, el audio de la voz sintética y el de la persona se mezclan, y la videollamada puede no ser accesible. Envía las instrucciones en texto plano y por adelantado, comprueba la herramienta de videollamada en privado antes de la cita y prepara una alternativa, como que la persona describa lo que oye mientras tú miras el mismo archivo por tu lado. Si grabas, pide el permiso de nuevo al comenzar.

### Cuando no puedas reclutar a nadie

Ocurre: no hay presupuesto, plazo o contactos. No lo disimules. Haz la autoprueba con las tres vías, usa criterios, documenta y declara que no se hizo prueba con personas usuarias. Puedes pedir a una asociación o a un servicio especializado una revisión, o programar la sesión para la siguiente versión. Lo que no puedes es afirmar que se probó con usuarios porque tú simulaste serlo, ni tapar tus ojos y declarar que sabes lo que vive una persona ciega: la simulación enseña a detectar errores, no a entender una experiencia.

### Cómo registrar la combinación de programas

Un hallazgo sin contexto es difícil de repetir. Anota siempre cinco datos: dispositivo y sistema, aplicación de lectura y versión, lector de pantalla y versión, ajustes relevantes (tamaño, tema, velocidad de voz) y versión del archivo. Con eso, quien corrija puede reproducir el fallo y, más tarde, comprobar que desapareció. Si una persona prefiere no compartir su configuración completa, anota lo que sí comparta y sigue: su privacidad va antes que tu comodidad.

### Un guion de autoprueba que puedas repetir

Para que la autoprueba no dependa de tu memoria, escribe un guion corto y úsalo en cada versión del libro. Por ejemplo: abrir el archivo en la aplicación elegida y anotar qué anuncia al empezar; pedir la lista de encabezados y compararla con el índice; saltar al segundo capítulo desde el documento de navegación; escuchar el primer párrafo de ese capítulo y el párrafo anterior a una figura; escuchar la alternativa de la figura; entrar en la tabla y moverse a la tercera celda de la segunda fila, comprobando qué cabeceras se anuncian; activar la primera nota y volver; buscar una palabra conocida; ampliar al máximo y pasar por la tabla y la figura; activar el modo oscuro.

Son diez pasos y se completan en poco tiempo cuando ya los conoces. Su valor está en que la segunda vez puedes comparar: si en la versión anterior la nota volvía y ahora no, encontraste una regresión antes que nadie. Guarda el guion y sus resultados con la versión del archivo.

### Lo que la herramienta automática aporta antes de probar

Antes de escuchar, pasa el validador y, si dispones de ella, una herramienta de comprobación de accesibilidad para EPUB. No porque sustituya al uso, sino porque limpia el ruido: imágenes sin alternativa, idioma ausente o identificadores repetidos son fallos que no merecen el tiempo de una persona participante. Guarda el informe, anota qué corregiste antes de la sesión y conserva lo que la herramienta marcó como aviso para verificarlo a mano. Si una sesión descubre algo que la herramienta podría haber visto, es una señal de que te saltaste el paso o de que conviene añadirlo a tu lista de producción.

Recuerda también el sentido contrario: que la herramienta no señale nada no dice que las tareas se puedan completar. En el caso de Ana el archivo validaba sin errores y la cronología seguía siendo ininteligible al oído.

### Escuchar la velocidad y las pausas

Las personas que usan voz sintética a diario suelen escuchar a velocidades muy altas y saltan lo que no les interesa. Eso cambia qué defectos pesan. Un título repetido, una etiqueta decorativa anunciada en cada página o una alternativa larga y vacía se vuelven intolerables a la quinta vez, aunque cada una parezca menor. En cambio, una pronunciación rara de un apellido puede importar poco. Pregunta a tus participantes qué les molesta repetido; la respuesta suele señalar defectos de plantilla.

También conviene observar lo que no dicen. Alguien que deja de usar la navegación y lee línea por línea quizá haya perdido la confianza en la estructura. Alguien que vuelve atrás muchas veces puede estar verificando algo que no entendió. No lo interpretes solo: pregúntalo al final.

### Participación justa a lo largo del tiempo

Una colaboración sana se parece a un encargo profesional más que a un favor. Define con claridad el trabajo, su duración y el pago; confirma la cita con antelación; envía material en formato accesible; evita cambiar la hora a última hora; y, si vas a pedir una segunda ronda, pacta su precio. Algunas organizaciones ofrecen servicios de evaluación con personas con discapacidad: valora contratarlos si tu equipo no tiene experiencia en moderar.

Piensa además en quién queda fuera de tus canales habituales: personas mayores que no se identifican como usuarias de tecnología de apoyo, pero amplían la letra; lectores de habla materna distinta; quienes usan un teléfono modesto. La prueba con la tecnología más reciente y el ordenador de un profesional no representa a todos.

### Escribir un hallazgo que alguien pueda arreglar

Un hallazgo mal escrito se queda sin resolver aunque sea importante. Usa una ficha corta con seis campos: dónde ocurre, qué tarea afecta, qué se hizo, qué se observó, qué se esperaba y con qué combinación. Añade una propuesta solo si tienes una, y márcala como propuesta, porque quien corrige puede conocer una solución mejor. Por ejemplo, ficticio: «Capítulo cuatro, nota 2. Tarea: consultar la fuente y seguir leyendo. Se activó la referencia; se oyó el texto de la nota; al continuar, la lectura siguió por las demás notas. Se esperaba volver al párrafo. Aplicación de escritorio con lector de pantalla. Propuesta: enlace de vuelta en cada nota».

Evita escribir «las notas no funcionan». No dice cuáles, ni cómo, ni en qué entorno, y obliga a repetir el trabajo. Una buena ficha permite que otra persona reproduzca el fallo en cinco minutos.

Agrupa las fichas por causa probable y ponles identificador corto. Cuando vuelvas a probar, anota junto a cada una el resultado y la fecha. Ese registro, pequeño y aburrido, es la prueba de que las correcciones se hicieron y de que no se perdió ninguna observación por el camino, algo que interesa a quien encargó el libro y a quien evaluó su accesibilidad.

### De un hallazgo a una causa común

Cuando dos o tres hallazgos parecen distintos, busca la raíz. Si la nota no vuelve, la lista de encabezados está vacía y las figuras no se anuncian, quizá el problema es una conversión que ignora la estructura, y arreglar cada síntoma a mano sería perder el tiempo. Corrige la exportación o la plantilla y repite las pruebas. Ahorra trabajo y evita que el próximo libro repita los mismos defectos. Añade esa causa a la lista de control de producción, que es donde el aprendizaje de la prueba se convierte en práctica.

## Ejemplo guiado

### Caso 1: la prueba de Ana

Personas y datos ficticios. Las preguntas y los registros son de ejemplo.

**Paso 1, autoprueba.** Ana recorre el EPUB con NVDA en una aplicación de lectura de escritorio. Escucha la cronología: «1958, calle del Molino, inauguración, 1961». Descubre que es una tabla sin cabeceras. Corrige. Al ampliar, el mapa fija su anchura; lo hace fluido y añade una lista textual de calles.

**Paso 2, protocolo.** Escribe cinco tareas: (1) encontrar el capítulo de la panadería; (2) decir en qué año cerró; (3) consultar la nota de la primera cita y volver; (4) averiguar qué calles cruzan la plaza; (5) saber qué muestra la fotografía del mercado.

**Paso 3, acuerdo.** Con Julián y Rosa pacta una hora cada uno, pago fijo, equipo propio, grabación solo de audio si aceptan y códigos P1 y P2.

**Paso 4, sesiones.** P1 completa la tarea uno saltando por encabezados. En la dos duda: la fecha del cierre está en el texto, pero también en la tabla con un formato distinto, y no sabe cuál vale. En la tres llega a la nota y no encuentra la vuelta. En la cuatro responde con la lista textual. En la cinco comenta que la descripción dice «mercado» y nada más.

P2 amplía al máximo. En la tarea dos, la tabla se corta y debe desplazarse. En la cuatro, el mapa ampliado pierde la leyenda. Dice que le gustaría poder cambiar el color del fondo.

**Paso 5, registro.** Ana anota: «P1, tarea 3, observado: activa "1", llega a "1. Entrevista con...", pulsa repetidamente sin volver; dicho: "me he perdido". Interpretación: falta enlace de regreso».

**Paso 6, priorizar.** La nota sin vuelta impide y es general: va primero. La descripción pobre del mercado dificulta y es local. La tabla que se corta al ampliar impide parcialmente y es local; la divide en dos. El fondo es un ajuste de la aplicación; documenta la limitación.

**Antes y después.** Antes: «validado, listo». Después: notas con regreso, descripción que nombra puestos, productos y gente, tabla dividida. Se repiten las tareas tres y cinco con P1, se paga la media hora extra y se comprueba. El informe declara que P2 no repitió por disponibilidad y que el cambio de la tabla se verificó solo por autoprueba.

### Caso 2: una pregunta que dirige

Ficticio. Ana había escrito: «¿Te ha resultado fácil encontrar el índice?». La pregunta presupone que lo encontró y sugiere la respuesta. La reformula: «Cuéntame cómo llegaste al índice, o qué hiciste para buscarlo». Con la primera forma habría oído un «sí» cortés; con la segunda, oye que se saltó el documento de navegación y recorrió línea por línea porque no encontró los puntos de referencia. Esa diferencia cambia la corrección: el problema estaba en los landmarks.

## Práctica

### Taller: autoprueba y sesión

**Materiales.** Tu libro digital, lector de pantalla, teclado, ajustes de ampliación, plantilla de consentimiento y hoja de tareas, y una o dos personas participantes si las consigues con consentimiento y compensación.

**Tiempo.** Dos horas de preparación y autoprueba, una hora por sesión y una hora de análisis.

1. **Autoprueba (45 min).** Teclado, ampliación y escucha. Registra hallazgos.
2. **Corrección rápida (20 min).** Resuelve lo evidente.
3. **Protocolo (30 min).** Escribe tareas, criterios, consentimiento y plan de compensación.
4. **Prueba piloto (15 min).** Haz las tareas con un colega para detectar instrucciones confusas.
5. **Sesión (60 min).** Según el flujo, con notas en tres columnas.
6. **Análisis (45 min).** Prioriza con la matriz y escribe `resultados-prueba.md`.
7. **Comprobación (30 min).** Repite las tareas afectadas tras corregir.

**Entregables.** `protocolo-prueba.md` y `resultados-prueba.md`. Si no hay participantes, declara que la sesión quedó pendiente y entrega el protocolo con los resultados de la autoprueba.

## Ejercicios

### 1. Escuchar sin mirar

Escucha dos páginas de un libro con la pantalla tapada y anota todo lo que no entendiste.

**Criterio:** cada problema indica qué se oyó y qué debía entenderse. **Pista:** apunta también palabras mal pronunciadas y símbolos extraños.

### 2. Reescribir tareas

Mejora: «Haz clic en el menú y abre el capítulo dos».

**Criterio:** la nueva describe un objetivo, no el camino. **Solución:** «Quieres leer sobre los comienzos del mercado; encuéntralo».

### 3. Consentimiento en lenguaje claro

Redacta media página.

**Criterio:** dice qué, para qué, qué se graba, conservación, retirada y pago. **Pista:** léelo a alguien ajeno y pide que lo resuma.

### 4. Observar o interpretar

Separa en columnas cinco frases como «no le gustó», «pulsó tres veces», «se perdió».

**Criterio:** las interpretaciones se marcan como tales. **Solución:** «pulsó tres veces» es observado; «no le gustó» es interpretación salvo que lo haya dicho.

### 5. Priorizar

Coloca seis hallazgos imaginarios en la matriz.

**Criterio:** justificación por tarea y alcance. **Pista:** define antes la tarea principal del libro.

### 6. Aislar la causa

Un botón no se anuncia en una aplicación. Diseña la prueba para saber si es tu libro.

**Criterio:** dos combinaciones distintas y una inspección del marcado. **Pista:** compara con un botón nativo en la misma aplicación.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| «Funciona» porque lo escuchó el autor mirando | La vista completa lo que la voz omite | Cubrir la pantalla y anotar literal |
| Participantes como revisores gratuitos | Se busca ahorrar | Pagar y planificar |
| Tareas que dictan el camino | Se teme que fallen | Describir el objetivo |
| El moderador explica el diseño | Cuesta escuchar | Callar y preguntar qué esperaban |
| Se generaliza de una persona | Se confunde caso con grupo | Declarar alcance |
| Se corrige y no se vuelve a probar | Plazo | Reservar una segunda ronda |
| Datos personales innecesarios | Recoger por si acaso | Minimizar y usar códigos |

El error más serio es usar la sesión como certificado: un par de personas satisfechas no prueban conformidad con un estándar. El segundo es la condescendencia: hablar al acompañante en lugar de a la persona, tomarle el ratón, interpretar su silencio. Pregunta antes de ayudar.

## Autoevaluación

**1. ¿Qué lee un lector de pantalla?**

<details><summary>Respuesta</summary>

La estructura y el texto que las aplicaciones exponen, no la apariencia. Por eso la semántica del archivo determina en buena parte lo que se oye.

</details>

**2. ¿Para qué sirve la autoprueba y qué no permite concluir?**

<details><summary>Respuesta</summary>

Para quitar errores evidentes y preparar tareas. No permite concluir cómo lo usará una persona experta ni que el libro sea accesible.

</details>

**3. ¿Qué debe contener el consentimiento?**

<details><summary>Respuesta</summary>

Quién, para qué, qué se observa y graba, quién ve los datos, cuánto se conservan, cómo retirarse y la compensación.

</details>

**4. ¿Por qué una buena tarea no dice cómo hacerla?**

<details><summary>Respuesta</summary>

Porque el camino es precisamente lo que quieres observar. Si lo dictas, no sabrás si la persona lo habría encontrado.

</details>

**5. Un problema aparece en una sola combinación. ¿Qué haces?**

<details><summary>Respuesta</summary>

Documentar la combinación, comprobar el marcado, buscar una alternativa que no rompa las otras y declarar la limitación si persiste.

</details>

**6. ¿Cómo priorizas?**

<details><summary>Respuesta</summary>

Por si impide o dificulta la tarea y por si afecta a una zona o al libro; el esfuerzo ordena entre iguales pero no rebaja gravedad.

</details>

**7. Sin participantes, ¿qué escribes?**

<details><summary>Respuesta</summary>

Que se hizo autoprueba y revisión contra criterios, que no hubo prueba con personas usuarias y cuándo se prevé.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Lector de pantalla | screen reader | Programa que convierte la pantalla en voz o braille y permite manejarla. |
| Modo de lectura | browse mode | Modo en que el lector recorre el contenido con órdenes rápidas. |
| Consentimiento informado | informed consent | Acuerdo consciente y revocable tras conocer qué implica participar. |
| Tarea | task | Objetivo concreto con final observable. |
| Moderación | facilitation | Conducción de la sesión sin guiar la solución. |
| Piensa en voz alta | think aloud | Comentar lo que se hace mientras se hace. |
| Regresión | regression | Fallo nuevo introducido al corregir otro. |
| Combinación de programas | setup | Sistema, aplicación, lector y versiones con que se probó. |

## Evidencia y criterio de aceptación

El artefacto son `protocolo-prueba.md` y `resultados-prueba.md`.

Lista de verificación:

- Autoprueba con teclado, ampliación y lector, con la combinación anotada.
- Tareas con objetivo y criterio de éxito.
- Consentimiento y compensación definidos.
- Hallazgos separados en observado, dicho e interpretado.
- Prioridad justificada.
- Correcciones verificadas o declaradas pendientes.
- Datos personales minimizados.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Protocolo | Preguntas vagas | Tareas y consentimiento claros | Incluye piloto y plan de ajustes |
| Hallazgos | Opiniones | Evidencia reproducible | Distingue causa y alcance |
| Cierre | Sin reprobar | Correcciones comprobadas | Devuelve resultados a participantes |

## Límites

Esta clase no forma especialistas en investigación con usuarios ni sustituye un protocolo de ética si lo exige tu institución. Los atajos y comportamientos cambian con versiones y configuraciones; verifica vigencia. Las personas con discapacidades cognitivas, auditivas o motrices pueden requerir métodos y apoyos distintos.

La protección de datos y el consentimiento dependen de la ley aplicable; no es asesoría legal. Sobre inteligencia artificial: no subas grabaciones ni transcripciones de participantes a un servicio sin permiso explícito, y no sustituyas a personas usuarias con simulaciones generadas. Sobre ética: paga, respeta el tiempo, devuelve resultados. Sobre accesibilidad de tu propio proceso: el consentimiento, las instrucciones y la videollamada deben ser accesibles.

### ¿Sirve probar con los ojos cerrados?

Sirve para notar defectos evidentes, como un botón sin nombre, pero no te convierte en usuario experto ni reproduce la vida con ceguera. Quien ha aprendido a usar un lector de pantalla tiene estrategias que tú no tienes, y quien ve parcialmente usa una combinación de vista y voz. Úsalo como ejercicio técnico, nunca como sustituto ni como demostración de empatía pública.

### ¿Qué hago si un participante no quiere ser grabado?

Acepta sin insistir y toma notas. Puedes pedir que alguien más observe y anote, con su conocimiento. La negativa no cambia la compensación ni el trato, y conviene decirlo al plantear la pregunta.

### ¿Cuántas personas necesito?

No hay un número que garantice nada. Con pocas ya se descubren problemas importantes; mejor varias sesiones pequeñas a lo largo del proyecto que una grande al final. Di siempre con cuántas y de qué perfiles.

## Fuentes

- W3C, Web Accessibility Initiative, *Involving Users in Evaluating Web Accessibility*, https://www.w3.org/WAI/test-evaluate/involving-users/ . Qué respalda: combinar usuarios con evaluación, no generalizar, declarar alcance (oficial, consultada el 2026-12-26).
- NV Access, *NVDA User Guide*. Qué respalda: navegación rápida y lista de elementos (sugerida, no consultada en esta versión; verificar los atajos de tu versión).
- Apple, documentación de VoiceOver. Qué respalda: el lector de pantalla integrado en sus sistemas (sugerida, no consultada en esta versión).
- Google, documentación de TalkBack. Qué respalda: el lector de pantalla de Android (sugerida, no consultada en esta versión).
- W3C, *WCAG 2.2*, https://www.w3.org/TR/WCAG22/ . Qué respalda: criterios contra los que comparar los hallazgos (oficial, consultada el 2026-12-26).

## Conexiones y siguiente paso

Se apoya en Estructura semántica y orden de lectura, Texto alternativo y descripciones de imágenes y Navegación, tabla de contenido y landmarks, y en QA digital del bloque de herramientas. Alimenta la Auditoría de accesibilidad de un libro existente y se relaciona con el bloque de psicología del lector.

La siguiente es Dislexia, baja visión y otras necesidades. Allí se amplía la mirada: no toda barrera se detecta con un lector de pantalla, y muchas personas necesitan simplemente poder cambiar cómo se ve el texto.

---

<div align="center">

**[← Clase 26.12](../../26/12/README.md) · [📘 Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.14 →](../../26/14/README.md)**

[⏮ Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [Bloque 27 ⏭](../../../partes/27-metadatos-identificadores-y-descubribilidad.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
