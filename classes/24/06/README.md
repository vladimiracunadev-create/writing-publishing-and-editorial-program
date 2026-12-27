<div align="center">

# 📗 Clase 24.06 — Obsidian

**Bloque 24 · Software y producción editorial · clase 6 de 29**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 24.05](../../24/05/README.md) · [📘 Bloque 24](../../../partes/24-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.07 →](../../24/07/README.md)**

[⏮ Bloque 23](../../../partes/23-autopublicacion-y-plataformas-online.md) · [Bloque 25 ⏭](../../../partes/25-tipografia-diseno-y-produccion-fisica.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Jefe/a de proyectos editoriales](../../../roles/jefe-proyectos-editoriales.md) · [Diseñador/a editorial y maquetador/a](../../../roles/disenador-editorial-maquetador.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Director/a de audiolibro y productor/a de audio](../../../roles/director-produccion-audio.md)

## Antes de empezar

Has visto procesadores de texto y un entorno de proyecto donde un libro se arma a partir de piezas ordenadas. Ambos se ocupan del manuscrito. Obsidian se ocupa de algo anterior y más duradero: lo que sabes, lo que leíste y las conexiones entre ello. De las clases anteriores traes la idea de que un formato abierto protege tu trabajo y la de que las piezas pequeñas se manejan mejor que un bloque enorme.

Obsidian es una aplicación que trabaja sobre una carpeta de archivos de texto escritos en Markdown, una notación ligera que estudiarás a fondo en la clase siguiente. A esa carpeta la llama bóveda. El programa es propietario, es decir, su código no es libre, pero tus notas son archivos de texto corriente que puedes abrir con cualquier editor. Esa distinción importa y volveremos a ella.

El caso conductor es ficticio. Casilda Obregón prepara un ensayo sobre la historia de los mercados de su ciudad. Ha leído libros, fotografiado actas en un archivo municipal y conversado con tres comerciantes. Tiene notas en el móvil, en cuadernos y en documentos sueltos. Cuando quiere escribir el capítulo sobre el mercado de abastos, no encuentra de dónde sacó que se trasladó de sitio. Ese es el problema que vamos a resolver.

Vas a producir una bóveda pequeña con diez fuentes enlazadas a un esquema de capítulos.

## Resultados de aprendizaje

Al finalizar podrás:

1. Explicar qué es una bóveda y qué queda en tus manos si dejas de usar el programa.
2. Crear notas de fuente con datos suficientes para volver a encontrar el origen de cada afirmación.
3. Distinguir en una nota la cita literal, la paráfrasis y tu comentario.
4. Usar enlaces internos, etiquetas, propiedades y carpetas sabiendo qué expresa cada recurso.
5. Construir un esquema de capítulos que enlace a las fuentes y detectar capítulos sin respaldo.
6. Diseñar una plantilla y una rutina de revisión que mantengan el orden al crecer la bóveda.
7. Evaluar los riesgos de complementos de terceros, sincronización y datos personales.

## Por qué importa

El problema auténtico de la no ficción no es tener poca información. Es no poder responder a la pregunta «¿de dónde sale esto?». Un dato sin origen no se puede verificar, no se puede citar y, si resulta falso, arrastra al libro entero. En ficción ocurre algo parecido con la coherencia: en el capítulo veinte no recuerdas si la casa tenía dos plantas o tres.

Una base de notas conectadas ayuda a ambas cosas si se usa con disciplina. Sin disciplina se convierte en un segundo desván, más bonito que el primero. La herramienta no aporta el criterio; lo hace visible.

| Tema | Mecanismo | Por qué importa |
|---|---|---|
| Bóveda | Carpeta local de archivos de texto | Tus notas existen fuera del programa |
| Nota de fuente | Una por obra, documento o entrevista | Cada afirmación puede rastrearse |
| Enlaces internos | Vínculo por el nombre de otra nota | Conecta ideas sin duplicarlas |
| Propiedades | Datos estructurados al inicio de la nota | Permiten ordenar y filtrar |
| Plantillas | Estructura repetible | Evita olvidar el dato que luego falta |
| Gráfico | Dibujo de notas y enlaces | Muestra aislamientos, no calidad |

## La idea, paso a paso

### La bóveda y los archivos

Una bóveda es una carpeta que tú eliges. Cada nota es un archivo con extensión .md dentro de ella. Los adjuntos, como imágenes o PDF, también son archivos en la carpeta. El programa añade una subcarpeta oculta con su configuración.

Las consecuencias son concretas. Puedes abrir una nota con un editor de texto sencillo. Puedes copiar toda la carpeta a un disco externo y eso es una copia completa. Puedes ponerla bajo control de versiones, como verás en la clase sobre Git. Si mañana el programa deja de convenirte, tus palabras siguen ahí.

Ahora el matiz. Algunas cosas que ves en pantalla dependen del programa. Los enlaces con doble corchete se leen como texto en otro editor, pero no necesariamente se convierten en vínculos. Ciertos bloques especiales, incrustaciones o funciones de complementos se quedan en código sin interpretar. «Mis datos son míos» es cierto para el texto; no lo es automáticamente para todo el comportamiento. Si te preocupa la portabilidad, limita el uso de funciones que solo existen allí.

Las condiciones de uso del programa, incluidas las que se refieren al uso profesional o comercial y a servicios de pago como sincronización o publicación, cambian. No se consultaron para esta versión: léelas en el sitio oficial antes de usarlo en un proyecto y anota la fecha de consulta.

### Una nota, una cosa

La unidad de trabajo es la nota. Su valor depende de que trate una sola cosa identificable: una fuente, un personaje, un lugar, un concepto o una afirmación. Una nota llamada «cosas del mercado» crece sin límite y no se puede enlazar con precisión, porque enlazarla es señalar un cajón entero.

El título es la dirección de la nota. Elige nombres que digan qué hay dentro y que no choquen. «Acta municipal sobre el traslado del mercado de abastos» sirve mejor que «acta 3». Evita en los nombres caracteres que den problemas entre sistemas, como las barras o los dos puntos.

No toda nota tiene que ser breve. Una ficha de un lugar imaginario puede ser larga. La regla no es de extensión sino de identidad: que puedas responder «esta nota es sobre X» sin añadir «y también».

### La nota de fuente

Para Casilda, la nota más importante es la de fuente. Hay una por cada libro, artículo, documento de archivo o conversación. Contiene lo necesario para citarla y para volver a ella: autor o responsable, título, fecha, dónde se encuentra (biblioteca, archivo y signatura, dirección electrónica), cuándo la consultaste y qué tipo de fuente es.

Luego viene el contenido, separado en tres clases que no deben mezclarse. La cita literal va entre comillas y con la página o el folio. La paráfrasis expresa la idea con tus palabras y también lleva referencia. El comentario es tuyo: dudas, contradicciones, usos posibles.

Esta separación protege contra un accidente frecuente: meses después copias una frase de tus notas creyendo que la escribiste tú. Es un plagio no intencionado, y sigue siendo plagio. Márcalo siempre en el momento de anotar, no después.

![Cuatro cuadrantes que cruzan notas propias o ajenas con notas ya procesadas o sin procesar, con la acción que corresponde a cada una](../../../assets/diagramas/clases/24-06-3.svg)

La matriz ayuda a decidir qué hacer al revisar una nota. Lo más urgente es el cuadrante de arriba: un fragmento ajeno sin fuente pierde valor cada día que pasa, porque olvidas de dónde salió. La división entre propio y ajeno no es siempre nítida, por ejemplo en la transcripción de una conversación en la que tú preguntas y otra persona cuenta; en ese caso marca quién dice cada cosa.

### Grados de certeza

No todo lo que anotas vale lo mismo, y la bóveda debe decirlo. Una fecha escrita en un documento de la época, una fecha afirmada por un historiador sin citar origen y una fecha que un vecino recuerda de oídas son tres cosas distintas. Si las tres acaban como frases iguales en una nota, dentro de un año las tratarás como iguales.

Una solución sencilla es una propiedad con pocos valores: «documentado», cuando has visto la fuente que lo registra; «referido», cuando alguien lo afirma y no has visto el origen; «inferido», cuando lo deduces tú; y «por verificar», cuando hay dudas o contradicción. No son categorías universales, son un acuerdo contigo mismo. Lo importante es que al redactar el capítulo el grado se note en la prosa: «el acta registra», «según Pardo», «cabe suponer».

Fíjate en que un documento antiguo tampoco es infalible. Un acta puede usar un nombre por costumbre, contener un error del escribiente o describir lo previsto y no lo ocurrido. «Documentado» significa que sabes dónde está escrito, no que la cosa esté probada para siempre.

### Entrevistas y notas de campo

La conversación es una fuente con reglas propias. La nota debe registrar con quién hablaste (o el seudónimo acordado), cuándo, en qué circunstancias, si grabaste y qué permiso te dieron. Distingue lo que la persona dijo textualmente, lo que resumiste en el momento y lo que anotaste después de memoria. Esa última categoría es la más frágil.

El permiso no es un trámite de una vez. Alguien puede aceptar que uses un recuerdo en general y no que aparezca su nombre junto a una crítica a un vecino. Anota las condiciones en la propia nota, en un lugar que no puedas pasar por alto, y revísalas antes de publicar. Guardar el acuerdo por escrito protege a las dos partes.

Cuando dos testimonios se contradicen, no elijas en silencio el que te gusta más. Crea una nota para la discrepancia, como hiciste con la fecha, y decide si el libro la mostrará.

### Enlaces internos

Un enlace interno se escribe poniendo el nombre de otra nota entre dobles corchetes. Si la nota no existe todavía, el enlace queda pendiente y puedes crearla después. El programa registra también los enlaces que llegan a una nota, llamados retroenlaces: al abrir la nota de un acta, ves qué capítulos y qué personajes la citan.

El enlace útil es el que puedes explicar. «Este acta contradice la fecha del libro de Pardo» es una relación. Enlazar dos notas porque ambas hablan de mercados no aporta, porque en este proyecto todo habla de mercados. Escribe el motivo junto al enlace, en la misma frase. Una frase como «Contradice la fecha que da [[Pardo, Historia del abasto]]» te seguirá sirviendo dentro de un año.

También se pueden enlazar partes de una nota, como un encabezado o un párrafo concreto. Es útil, pero es una de las funciones que viajan peor a otros programas.

Un detalle práctico: si renombras una nota desde el programa, este puede actualizar los enlaces que la señalan. Si la renombras desde el explorador de archivos, los enlaces quedan rotos.

### Etiquetas, propiedades y carpetas

Una etiqueta es una palabra precedida de almohadilla que agrupa notas. Las propiedades son datos con nombre al principio de la nota, guardados en un bloque de texto con un formato sencillo llamado YAML. Las carpetas son las de siempre.

![Tres columnas que comparan carpetas, etiquetas y enlaces según la clase de orden que expresa cada recurso y su límite](../../../assets/diagramas/clases/24-06-2.svg)

La comparación muestra que cada recurso expresa un orden distinto. Las carpetas obligan a elegir un único sitio, así que conviene usarlas para categorías que no se solapen: fuentes, lugares, capítulos, adjuntos. Las etiquetas permiten varias por nota y son buenas para estados, como «por verificar». Los enlaces dicen algo concreto entre dos elementos. Ninguna combinación es la correcta para todos; la figura deja de guiar cuando tu proyecto es tan pequeño que una sola carpeta basta.

Un ejemplo de propiedades en una nota de fuente:

```yaml
---
tipo: documento de archivo
responsable: Ayuntamiento (ficticio)
fecha_documento: 1921-03-14
consultado: 2026-02-03
estado: por verificar
---
```

Usa un vocabulario cerrado. Si a veces escribes «archivo», otras «doc. de archivo» y otras «acta» en el mismo campo, el filtro no servirá. Decide los valores posibles y anótalos en una nota de instrucciones de la propia bóveda. Para las fechas usa siempre el orden año, mes, día: se ordena bien y evita la confusión entre día y mes.

### Plantillas

Una plantilla es una nota modelo que se inserta al crear una nueva. El programa incluye esta función, que hay que activar e indicar en qué carpeta están las plantillas. Para la nota de fuente, la plantilla de Casilda pide tipo, responsable, fecha, ubicación y fecha de consulta, y tiene tres apartados: citas, paráfrasis y comentarios.

La plantilla convierte una buena intención en un hábito. Cuando estás en el archivo municipal, con poco tiempo, un formulario con los huecos a la vista te recuerda anotar la signatura. Si luego falta, no hay memoria que la reconstruya sin volver.

Que la plantilla sea corta. Un formulario de veinte campos no se rellena.

### El esquema de capítulos como mapa

El salto de coleccionar a escribir ocurre en el esquema. Casilda crea una nota llamada «Índice del ensayo» que enlaza a una nota por capítulo. En cada nota de capítulo formula qué quiere sostener y enlaza las fuentes que lo respaldan, diciendo para qué sirve cada una.

Este mapa revela huecos. Un capítulo con una tesis fuerte y un solo testimonio oral necesita más apoyo o una tesis más modesta. Una fuente que no enlaza a ningún capítulo puede sobrar, o puede anunciar un capítulo que no habías previsto. Con los retroenlaces puedes hacer el recorrido inverso: desde un documento, ver en qué partes del libro pesa.

El mismo principio vale para la construcción de mundos en ficción. Una nota por personaje, lugar o regla del mundo, enlazadas a las escenas donde aparecen. Cuando decides cambiar que el río fluye hacia el este, los retroenlaces te dicen qué escenas revisar. Solo si enlazaste.

### Construcción de mundos: la misma técnica en ficción

En una novela con un mundo inventado, la bóveda funciona como registro de continuidad. Cada regla, lugar y personaje tiene su nota, y cada nota distingue dos cosas que conviene no mezclar: lo que ya aparece en el texto y lo que tú sabes pero el lector aún no. Si escribiste en la nota que la hermana mayor murió, pero el manuscrito solo lo sugiere, el día que corrijas necesitas saberlo.

Añade a las notas de regla una línea de consecuencias. «En este pueblo no hay electricidad de noche» obliga a que nadie lea tarde sin vela, a que las fábricas paren y a que un viajero nocturno llame la atención. Escritas junto a la regla, esas consecuencias te avisan de contradicciones antes de que las encuentre un lector.

El riesgo específico de la ficción es construir sin escribir. Una enciclopedia del mundo puede crecer durante meses mientras no existe una sola escena. Pon un límite práctico: crea una nota cuando una escena la necesite o cuando una decisión deba recordarse.

### Buscar y preguntar a la bóveda

Los enlaces no son la única puerta de entrada. El programa permite buscar texto en todas las notas y filtrar por etiqueta o carpeta. Antes de crear una nota, busca: es frecuente descubrir que ya existe con otro nombre, y dos notas sobre lo mismo dividen la información y los enlaces. Si las encuentras, fúndelas y revisa qué apuntaba a cada una.

Puedes además preparar notas índice por pregunta, no solo por tema. «¿Quién administraba los puestos?» o «¿Qué precios conozco y de qué año son?» reúnen enlaces y muestran lo que sabes y lo que falta. Una pregunta bien formulada suele convertirse en una sección del libro.

### El gráfico de relaciones

El programa puede dibujar las notas como puntos y los enlaces como líneas. Es atractivo y se suele sobrevalorar. El gráfico muestra cuántas conexiones existen, no si son verdaderas, pertinentes o suficientes. Una nota muy conectada puede ser solo un nombre muy repetido.

Su uso razonable es de diagnóstico: localizar notas aisladas y preguntarte por qué lo están. Algunas estarán aisladas con toda justicia. Si un gráfico te lleva a añadir enlaces para que se vea denso, está trabajando contra ti.

### Capturar, procesar y revisar

![Ciclo de cinco pasos: capturar, identificar la fuente, reescribir con palabras propias, enlazar y usar en un capítulo, para volver a capturar](../../../assets/diagramas/clases/24-06-1.svg)

El ciclo resume la disciplina que sostiene la bóveda. Capturar es barato; lo que da valor son los tres pasos siguientes. El punto que más se salta es la reescritura, y es el que te obliga a comprobar si entendiste. El ciclo es un ideal: en una semana de archivo capturarás mucho y procesarás poco, y conviene reservar luego una sesión para ponerte al día.

Ten una sola bandeja de entrada, una carpeta donde cae todo lo recién capturado. Revísala en un momento fijo. Cada nota de la bandeja acaba de una de tres maneras: se completa y se mueve a su sitio, se fusiona con otra o se descarta.

Cuando la bóveda crece, el orden se mantiene con reglas pocas y escritas: cómo se nombran las notas, qué valores admite cada propiedad y qué significa cada etiqueta de estado. Guárdalas en una nota llamada «Cómo funciona esta bóveda». Te servirá cuando vuelvas tras tres meses y a quien te ayude.

### Complementos, sincronización y privacidad

El programa admite complementos desarrollados por terceros. Amplían mucho sus funciones y son código que se ejecuta en tu equipo con acceso a tus notas. Antes de instalar uno, pregunta quién lo mantiene, si se actualiza, qué hace con tus datos y si podrías seguir trabajando sin él. Para una bóveda con entrevistas, cuantos menos, mejor.

Para usar la bóveda en dos equipos hace falta sincronizar la carpeta, con el servicio del propio programa o con otro. Las dos precauciones son las de siempre: evita editar la misma nota en dos sitios a la vez y recuerda que sincronizar no es respaldar, porque un borrado también se sincroniza.

Si anotas lo que te contó un comerciante, estás guardando datos de una persona. Acuerda con ella qué puede publicarse, anonimiza si lo pidió y no dejes esas notas en una carpeta compartida por comodidad. La normativa sobre datos personales depende del lugar; infórmate, y ten presente que esto no es asesoría legal.

### Una rutina que se puede sostener

El orden de una bóveda no se gana en una tarde de limpieza. Se gana con gestos pequeños repetidos. Al terminar una sesión de lectura o de archivo, dedica diez minutos a la bandeja mientras recuerdas el contexto: completa las referencias, marca lo que es cita y borra lo que anotaste dos veces. Ese momento es el más barato, porque todavía sabes qué quisiste decir con «ojo con esto».

Una vez por semana, o cuando cierres una etapa, haz una revisión más amplia. Mira las notas con estado «por verificar» y decide cuál es la siguiente acción concreta para cada una: pedir un documento, releer una página, preguntar a una persona o aceptar que quedará como duda. Revisa los enlaces pendientes, que apuntan a notas que no existen; algunos serán erratas en el nombre y otros tareas olvidadas. Abre el índice del libro y pregúntate si la estructura sigue siendo la que quieres.

Al final de un proyecto, archiva sin destruir. Decide qué notas son reutilizables, como conceptos o fuentes generales, y cuáles pertenecen solo a ese libro, como las decisiones sobre capítulos. Conserva las referencias de todo lo que citaste: después de publicar pueden llegar preguntas de lectores, correcciones o una segunda edición, y entonces agradecerás poder volver a la página exacta.

Si la rutina te cuesta, simplifica el sistema antes que la disciplina. Quita un campo, una carpeta o una etiqueta que nunca usas. Un método modesto que mantienes vale más que uno completo que abandonas en el segundo mes.

### Cuándo conviene y cuándo no

Conviene para investigaciones largas, material que reutilizarás, ensayos con muchas fuentes y mundos de ficción complejos. No compensa para un cuento de una tarde o para quien ya tiene un sistema en papel o en un gestor de referencias que le funciona.

Un gestor de referencias, como Zotero, está pensado para bibliografía: recoge datos de publicaciones y genera citas en distintos estilos. Obsidian no sustituye eso. Muchas personas usan ambos: el gestor guarda la ficha bibliográfica y la bóveda guarda lo que pensaron al leer. Si los combinas, decide qué dato vive en cada sitio para no mantenerlo dos veces.

### Del conjunto de notas al párrafo

Enlazar no escribe. Para pasar de notas a prosa sirve un procedimiento corto. Abre la nota del capítulo y lee los comentarios de las fuentes enlazadas. Escribe en una frase lo que quieres sostener. Ordena debajo los apoyos en la secuencia en que un lector los necesitaría, no en la que los encontraste. Señala las objeciones, incluida la fuente que no encaja. Solo entonces redacta, con la bóveda a un lado y sin copiar párrafos de las notas.

La tentación de ensamblar notas una detrás de otra produce capítulos que suenan a fichero: cada párrafo presenta una fuente y ninguno avanza una idea. La prueba es leer las primeras frases de cada párrafo en fila. Si forman un razonamiento, hay capítulo; si forman un catálogo, falta todavía la tesis.

## Ejemplo guiado

Las personas, obras y documentos de este apartado son ficticios.

### La fecha que no cuadraba

Casilda tiene en su cuaderno: «el mercado se mudó en 1919, según Pardo». En el archivo fotografió un acta de 1921 que habla de obras «en el actual emplazamiento de la plaza vieja». Las dos cosas no pueden ser ciertas si «actual» significa lo que parece.

Crea primero dos notas de fuente con la plantilla. La del libro, «Pardo, Historia del abasto», contiene:

> **Cita:** «El traslado al nuevo recinto se completó en 1919» (p. 47).
> **Paráfrasis:** Pardo presenta el traslado como terminado antes de la década de 1920, sin indicar documento (p. 47).
> **Comentario:** No cita fuente. ¿De dónde lo toma?

La del documento, «Acta municipal de obras en la plaza vieja», contiene:

> **Cita:** «se acuerda reparar la cubierta del mercado en su actual emplazamiento de la plaza vieja» (folio 12).
> **Comentario:** En marzo de 1921 el mercado parece seguir en la plaza vieja. Contradice la fecha de [[Pardo, Historia del abasto]], salvo que hubiera dos mercados.

El comentario no resuelve; formula la duda y la alternativa. Casilda crea una nota «Fecha del traslado del mercado» que enlaza ambas fuentes, lleva la propiedad «estado: por verificar» y enumera tres explicaciones posibles: error de Pardo, traslado parcial o existencia de dos recintos. Anota qué buscaría para decidir: las actas de 1922 y 1923 y la prensa local.

En la nota del capítulo, la afirmación queda así, antes y después.

Antes: «El mercado se trasladó en 1919».

Después: «La fecha del traslado no está establecida. Un estudio posterior la sitúa en 1919 sin citar documento, pero un acta de 1921 todavía ubica el mercado en la plaza vieja ([[Fecha del traslado del mercado]])».

El segundo texto es más honesto y además más interesante. Casilda podrá cerrarlo si encuentra el documento que falta, y si no lo encuentra, podrá publicarlo como duda.

### El mapa de capítulos

Su «Índice del ensayo» enlaza cuatro capítulos. Al revisar los enlaces descubre que el capítulo sobre las vendedoras ambulantes solo se apoya en una conversación. Decide buscar padrones y ordenanzas antes de sostener generalizaciones, y lo marca con la etiqueta de estado «falta respaldo». El gráfico le muestra además una nota aislada sobre una fuente de agua. No la enlaza a la fuerza: la deja con un comentario que dice que quizá no pertenezca a este libro.

## Práctica

**Materiales:** Obsidian descargado desde su sitio oficial, o un editor de Markdown equivalente; diez fuentes reales de un tema que te interese (libros, artículos, documentos, una conversación consentida); tres preguntas de investigación.

**Tiempo orientativo:** tres horas, repartidas en dos sesiones.

1. **Bóveda (15 minutos).** Crea una carpeta nueva y ábrela como bóveda. Crea las carpetas «bandeja», «fuentes», «capitulos», «adjuntos» y «plantillas».
2. **Plantilla (20 minutos).** Escribe la plantilla de fuente con propiedades y tres apartados. Activa la función de plantillas.
3. **Diez fuentes (90 minutos).** Una nota por fuente. Cada una con datos completos, al menos una cita con ubicación o una paráfrasis con referencia, y un comentario tuyo.
4. **Esquema (30 minutos).** Crea un índice y al menos tres notas de capítulo. Enlaza cada fuente a un capítulo, escribiendo el motivo.
5. **Revisión (20 minutos).** Busca capítulos con un solo apoyo y fuentes sin uso. Márcalos.
6. **Portabilidad (10 minutos).** Abre tres notas con un editor de texto corriente y anota qué se ve distinto.
7. **Copia (5 minutos).** Copia la carpeta a otro soporte y ábrela.

**Entregables:** la bóveda comprimida, «como_funciona_la_boveda.md» y «huecos.md», con la lista de capítulos débiles y lo que buscarías. Antes de comprimir y compartir, retira o anonimiza datos personales.

## Ejercicios

**1. Separar voces.** Toma una nota tuya donde se mezclen lo leído y lo pensado, y sepárala en cita, paráfrasis y comentario. *Criterio de aceptación:* un tercero puede señalar quién dice cada línea. *Pista:* si no sabes si una frase es tuya, vuelve a la fuente antes de usarla.

**2. Enlaces con motivo.** Escribe tres enlaces explicando la relación. *Criterio:* cada frase usa un verbo de relación, como contradice, amplía, ejemplifica o depende de. *Solución comentada:* «amplía el dato de precios de [[otra nota]] para los años treinta» es útil; «ver también» no dice nada.

**3. Propiedades coherentes.** Define los valores permitidos para «tipo» y «estado». *Criterio:* ninguna nota usa un valor fuera de la lista. *Pista:* menos de seis valores por campo suele bastar.

**4. Rastrear una afirmación.** Elige una frase de un capítulo y llega hasta la página o folio que la sostiene. *Criterio:* lo logras en menos de un minuto siguiendo enlaces. Si no, explica qué dato faltó.

**5. Nota demasiado grande.** Divide una nota que trate tres asuntos. *Criterio:* cada resultado tiene un título que nombra una sola cosa y los enlaces antiguos siguen teniendo sentido. *Solución comentada:* conserva la original como nota índice que enlaza las tres, si otras notas ya apuntaban a ella.

**6. Plan de salida.** Describe cómo seguirías trabajando si no pudieras usar el programa. *Criterio:* indicas qué se conserva, qué se pierde y cómo compensarlo. *Pista:* mira tus pruebas del paso de portabilidad.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
|---|---|---|
| No sabes de dónde salió un dato | Se anotó sin fuente | No usarlo hasta recuperarla; capturar siempre el origen |
| Tus notas suenan a otro autor | Citas sin comillas ni referencia | Separar cita, paráfrasis y comentario |
| Muchos enlaces y ninguna claridad | Se enlaza por tema común | Enlazar solo con un motivo escrito |
| Los filtros devuelven resultados incompletos | Valores de propiedad inconsistentes | Fijar un vocabulario y corregir |
| La bandeja crece sin parar | No hay momento de revisión | Reservar una sesión y descartar sin culpa |
| Enlaces rotos | Renombrado fuera del programa | Renombrar desde el programa y revisar pendientes |
| Horas configurando complementos | La herramienta se volvió el proyecto | Volver a lo mínimo y escribir |

El error grave es confundir acumular con investigar. Quinientas notas capturadas y ninguna reescrita no forman un saber: forman un archivo que habrá que leer otra vez. El segundo error grave es pegar texto ajeno sin marcarlo. Ambos se evitan en el momento de anotar, cuando cuestan poco.

El tercero es entregar la bóveda como si fuera el libro. Las notas son material; el capítulo exige orden, argumento y voz, que no salen solos de los enlaces.

## Autoevaluación

**1. ¿Qué se conserva si dejas de usar Obsidian?**

<details><summary>Respuesta</summary>

Los archivos de texto y los adjuntos de la carpeta. Pueden dejar de funcionar los enlaces especiales, las incrustaciones y lo que dependa de complementos.

</details>

**2. ¿Por qué separar cita, paráfrasis y comentario?**

<details><summary>Respuesta</summary>

Para no atribuirte palabras o ideas ajenas y para saber qué puede verificarse en la fuente y qué es una interpretación tuya.

</details>

**3. ¿Qué diferencia una etiqueta de un enlace?**

<details><summary>Respuesta</summary>

La etiqueta agrupa notas que comparten un rasgo. El enlace afirma una relación concreta entre dos notas y puede acompañarse de su motivo.

</details>

**4. ¿Qué te dice una nota aislada en el gráfico?**

<details><summary>Respuesta</summary>

Solo que no tiene conexiones registradas. Puede ser material sin procesar, algo que no pertenece al proyecto o un olvido. Hay que mirarla, no enlazarla por estética.

</details>

**5. Tu capítulo afirma algo general con un solo testimonio. ¿Qué haces?**

<details><summary>Respuesta</summary>

Buscar más apoyo de otro tipo, o reducir la afirmación a lo que el testimonio permite decir, identificándolo como tal.

</details>

**6. ¿Sincronizar la carpeta equivale a tener copia de seguridad?**

<details><summary>Respuesta</summary>

No. La sincronización replica los cambios, también los borrados y los errores. La copia de seguridad guarda estados anteriores separados.

</details>

**7. ¿Qué preguntas harías antes de instalar un complemento?**

<details><summary>Respuesta</summary>

Quién lo mantiene, qué acceso tiene a las notas, si envía datos fuera, si se actualiza y si podrías seguir sin él.

</details>

**8. ¿Obsidian sustituye a un gestor de referencias?**

<details><summary>Respuesta</summary>

No necesariamente. El gestor recoge datos bibliográficos y genera citas con estilo. La bóveda sirve para pensar sobre las fuentes. Pueden combinarse si se decide qué vive en cada uno.

</details>

## Glosario

| Término | Inglés | Definición |
|---|---|---|
| Bóveda | vault | Carpeta de notas y adjuntos sobre la que trabaja Obsidian |
| Enlace interno | internal link | Vínculo de una nota a otra por su nombre |
| Retroenlace | backlink | Referencia a una nota desde otra, vista desde la nota citada |
| Etiqueta | tag | Palabra clave que agrupa notas |
| Propiedad | property | Dato con nombre guardado al inicio de una nota |
| Plantilla | template | Modelo de estructura para crear notas nuevas |
| Gráfico | graph view | Representación visual de notas y enlaces |
| Complemento | plugin | Módulo que añade funciones al programa |
| Paráfrasis | paraphrase | Expresión de una idea ajena con palabras propias y referencia |
| Procedencia | provenance | Origen e historia de un dato o documento |

## Evidencia y criterio de aceptación

El artefacto es una bóveda de notas con diez fuentes enlazadas a un esquema de capítulos.

**Lista de verificación:**

- Diez notas de fuente con datos de localización y fecha de consulta.
- Cita, paráfrasis y comentario diferenciados.
- Índice con al menos tres capítulos y enlaces con motivo.
- Una nota que explica las reglas de la bóveda.
- Lista de huecos de respaldo.
- Prueba de apertura en un editor corriente.
- Sin datos personales sin permiso en lo que se comparte.

| Nivel | Descripción |
|---|---|
| Insuficiente | Notas sueltas, sin origen o sin conexión con capítulos |
| Suficiente | Diez fuentes completas, enlazadas a un esquema |
| Sólido | Además, registra contradicciones, gradúa la certeza y propone cómo resolver cada hueco |

## Límites

La clase no cubre la configuración avanzada, los complementos concretos ni lenguajes de consulta sobre las notas. Las funciones y nombres de menú pueden cambiar entre versiones. La sintaxis de enlaces internos es propia de ciertas aplicaciones y no forma parte del Markdown común.

Una base de notas no verifica nada. Que una afirmación esté enlazada no la hace cierta; solo te permite volver a comprobarla. La evaluación de fuentes, con su autoridad, fecha e intereses, se estudia en la parte dedicada a investigación y documentación.

Las licencias, precios y servicios asociados al programa cambian y no se reproducen en esta clase. Revísalos y anota la fecha.

Sobre derechos: tomar notas de una obra para estudiarla es distinto de reproducir grandes partes en tu libro. Los límites de la cita dependen de la ley aplicable y esto no es asesoría legal. Sobre IA: si pides a un asistente que resuma una fuente, verifica cada afirmación contra el original, no anotes el resumen como cita, declara el uso y no subas entrevistas ni documentos sin permiso. Sobre accesibilidad: si compartes la bóveda, escribe textos descriptivos para imágenes y no dependas solo del color del gráfico para comunicar algo.

### Preguntas frecuentes

**¿Puedo escribir el libro entero dentro de la bóveda?** Puedes redactar capítulos como notas y convertirlos después. Si lo haces, separa la carpeta de manuscrito de la de investigación y prueba pronto la conversión.

**¿Cuántas notas necesito antes de escribir?** No hay un número. Empieza cuando puedas formular qué sostiene un capítulo y con qué apoyo.

## Fuentes

- Documentación de ayuda oficial de Obsidian. Qué respalda: bóvedas, enlaces internos, propiedades, plantillas, gráfico y complementos. (oficial; verificada: https://publish-01.obsidian.md/access/f786db9fac45774fa4f0d8112e232d67/Linking%20notes%20and%20files/Internal%20links.md , https://publish-01.obsidian.md/access/f786db9fac45774fa4f0d8112e232d67/Plugins/Graph%20view.md; consultada el 2026-12-25; verificados enlaces, gráfico y propiedades).
- Sönke Ahrens, How to Take Smart Notes. Qué respalda: la práctica de reescribir y conectar notas como método de trabajo. (ficha confirmada: https://archive.org/details/howtotakesmartno0000ahre; consultada el 2026-12-25; contenido no consultado).
- Umberto Eco, Cómo se hace una tesis. Qué respalda: la disciplina de las fichas de lectura y la separación entre cita y comentario. (ficha confirmada: https://archive.org/details/comosehaceunates0000ecou_y4o1; consultada el 2026-12-25; contenido no consultado).
- CommonMark, especificación de Markdown. Qué respalda: qué sintaxis es común y cuál es extensión de una aplicación. (oficial; verificada: https://spec.commonmark.org/0.31.2/; consultada el 2026-12-25).
- Documentación oficial de Zotero. Qué respalda: la función de un gestor de referencias como herramienta complementaria. (oficial; verificada: https://www.zotero.org/support/; consultada el 2026-12-25).

## Conexiones y siguiente paso

Esta clase enlaza con la parte dedicada a investigación y documentación, que enseña a evaluar fuentes, con «Markdown», que explica la notación de tus notas, y con «Control de versiones con Git para textos», que permite guardar la historia de una carpeta como esta. Se relaciona con «Scrivener» porque una bóveda puede alimentar un proyecto de escritura sin confundirse con él.

La siguiente clase es «Markdown». Ya la has usado sin estudiarla. Ahora verás qué reglas sigue, qué partes son comunes a todas las herramientas y cuáles dependen de cada una, y por qué escribir con marcas sencillas hace que un texto pueda convertirse en muchas cosas.

---

<div align="center">

**[← Clase 24.05](../../24/05/README.md) · [📘 Bloque 24](../../../partes/24-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.07 →](../../24/07/README.md)**

[⏮ Bloque 23](../../../partes/23-autopublicacion-y-plataformas-online.md) · [Bloque 25 ⏭](../../../partes/25-tipografia-diseno-y-produccion-fisica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
