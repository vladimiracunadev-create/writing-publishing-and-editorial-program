<div align="center">

# 📗 Clase 28.21 — Derechos de autor y licencias Creative Commons en ciencia

**Bloque 28 · Publicación científica y editorial académica · clase 21 de 30**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 28.20](../../28/20/README.md) · [📘 Bloque 28](../../../partes/28-publicacion-cientifica-y-editorial-academica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 28.22 →](../../28/22/README.md)**

[⏮ Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [Bloque 29 ⏭](../../../partes/29-revistas-y-publicaciones-seriadas.md)

</div>

---

**Roles que más usan esta parte:** [Divulgador/a científico](../../../roles/divulgador-cientifico.md) · [Editor/a académico y científico](../../../roles/editor-academico-cientifico.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md)

## Antes de empezar

Vienes de estudiar el acceso abierto, con sus vías, sus costes y sus políticas, y de recorrer la integridad científica y las retractaciones. Allí apareció varias veces una palabra que dejamos pendiente: licencia. Decir que un artículo está abierto responde a la pregunta de quién puede leerlo sin pagar. No responde a otra igual de importante: qué puede hacer con él quien lo lee.

También traes de la clase sobre figuras, tablas y datos suplementarios una advertencia: un material que encuentras en línea no es por eso de uso libre. Y de Preparar un manuscrito para revisión, la costumbre de leer la guía de autores antes de firmar nada. Aquí juntas esas piezas.

El caso conductor es este. Ximena Robles, investigadora inventada de una universidad también inventada, ha recibido la aceptación de su artículo sobre la lectura en bibliotecas escolares. La revista le envía un «acuerdo de publicación» de dos páginas con casillas. Su financiadora exige que el artículo pueda reutilizarse de forma amplia. Ximena quiere además usar en su futura tesis las figuras del artículo y colgar una copia en el repositorio de su universidad. No sabe si puede hacer las tres cosas a la vez. Al terminar la clase sabrás qué preguntar, qué leer y qué dejar en manos de un profesional.

Vas a producir dos archivos: `cuadro-licencias.md`, con las licencias Creative Commons y sus condiciones explicadas con tus palabras, y `analisis-acuerdo.md`, donde desmontas un acuerdo de publicación cláusula por cláusula.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar la diferencia entre titularidad, cesión, licencia exclusiva y licencia no exclusiva con un ejemplo propio de cada una.
2. Describir las seis licencias Creative Commons y CC0, con la condición que añade cada elemento.
3. Separar el derecho de acceso, el de reutilización y el de depósito, que se confunden con facilidad.
4. Elegir una licencia para un caso descrito, justificar la elección y señalar lo que pierde quien la usa.
5. Leer un acuerdo de publicación e identificar qué conserva la autoría, qué entrega y qué plazos o condiciones aparecen.
6. Redactar un aviso de licencia y una atribución completos, incluidos los materiales de terceros excluidos.
7. Reconocer cuándo una duda excede lo que puede resolver una lectura informada y requiere asesoramiento jurídico.

## Por qué importa

El artículo de Ximena se escribió con dinero público, con trabajo de participantes y con horas de revisores. Si las condiciones de reutilización son confusas, una profesora que quiera incluir una figura en su material de clase no sabrá si puede, un traductor no se atreverá a traducirlo y un proyecto que analiza miles de textos lo dejará fuera. Si, en cambio, la autora firma sin leer, puede descubrir años después que necesita permiso para reproducir su propio gráfico.

El problema no es abstracto para quien trabaja en edición. La persona que prepara el paquete de producción debe poner el aviso correcto en el PDF, en el HTML y en los metadatos, y esos tres lugares tienen que decir lo mismo. La persona que recibe una solicitud de reproducción debe saber quién puede concederla. La que coordina un número especial debe asegurarse de que las imágenes de cada autor vienen con sus permisos.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Titularidad | Determina quién puede autorizar | Un permiso dado por quien no puede darlo no sirve |
| Cesión o licencia | El contrato reparte facultades | Decide qué podrás hacer con tu propio texto |
| Licencias CC | Autorizan de antemano a cualquiera | Evitan pedir permiso caso por caso |
| Material de terceros | Queda fuera de la licencia general | Es la fuente más común de usos indebidos |
| Metadatos de licencia | Permiten que programas la lean | Sin ellos, la apertura no se detecta |

## La idea, paso a paso

### El punto de partida: nace con dueño

En la mayoría de los ordenamientos, una obra original queda protegida desde que se expresa, sin necesidad de registrarla. El Convenio de Berna, que vincula a un número muy amplio de países, recoge que el ejercicio de los derechos no depende de formalidades. Eso significa que el silencio no libera nada: un artículo sin aviso de licencia no es de uso libre, sino protegido sin permisos explícitos.

La **titularidad** es la condición de ser quien puede autorizar o prohibir ciertos usos. Suele corresponder a quien crea la obra, pero hay excepciones que dependen de la ley aplicable y de los contratos: obras hechas en el marco de un empleo, encargos, proyectos financiados con cláusulas propias, o normas universitarias sobre la producción de su personal. Por eso la primera pregunta de cualquier análisis es «¿quién es titular?» y no «¿quién escribió?». No siempre coinciden. Esta clase no evalúa tu caso y no es asesoría legal.

Con varios autores, la pregunta se complica. En un artículo con seis firmas, los derechos pueden ser compartidos, y normalmente una persona de contacto firma en nombre de todas, declarando que tiene autorización para hacerlo. Si esa declaración es falsa, el problema llega después. Un editor cuidadoso pide que conste.

Los **derechos morales**, como el de ser reconocido como autor o el de oponerse a ciertas deformaciones, se tratan de forma distinta según el país y en muchos no pueden cederse. La atribución que exigen las licencias abiertas no sustituye ese régimen; convive con él.

![Secuencia de cinco pasos desde que nace la obra hasta que un tercero la reutiliza, pasando por el contrato, la licencia y las condiciones](../../../assets/diagramas/clases/28-21-1.svg)

La figura recorre el camino completo, desde que la obra existe hasta que alguien ajeno la usa. Lo que sostiene es que la licencia pública no aparece de la nada: depende de quién tenía los derechos al firmar y de lo que ese acuerdo dejó libre. Si fallas en el primer eslabón, todo lo que viene después se apoya en una autorización dudosa. El dibujo simplifica en un punto: no muestra las excepciones legales, que permiten ciertos usos sin licencia ni permiso, ni los casos en que varias personas o instituciones comparten la titularidad y deben actuar juntas.

### Tres verbos que se confunden: ceder, licenciar, permitir

Cuando una revista publica tu artículo necesita facultades para reproducirlo y distribuirlo. Puede obtenerlas de varias maneras.

Con una **cesión** transfieres la titularidad de determinadas facultades patrimoniales a la otra parte. Desde ese momento, si quieres hacer algo que entra en lo cedido, necesitas su permiso o una excepción prevista en el contrato o en la ley. La cesión puede ser total o parcial, con límites de tiempo, territorio y formato, según lo que el ordenamiento permita.

Con una **licencia exclusiva** sigues siendo titular, pero solo la otra parte puede ejercer lo licenciado mientras dure. En la práctica, para ti se parece mucho a una cesión, y ese parecido explica que se confundan.

Con una **licencia no exclusiva** autorizas a la otra parte a usar la obra y conservas la posibilidad de usarla y de autorizar a otros. Es el esquema que encaja con muchas revistas de acceso abierto: la autora retiene sus derechos y concede a la revista permiso de primera publicación, y además la obra sale con una licencia abierta.

![Tres columnas que comparan qué conserva el autor tras ceder derechos, licenciar en exclusiva o licenciar sin exclusividad](../../../assets/diagramas/clases/28-21-2.svg)

Las tres columnas muestran lo que queda en tus manos en cada figura. La conclusión es que no basta con que el acuerdo diga «la autora conserva los derechos»: hay que ver qué concede en exclusiva, porque una licencia exclusiva amplia puede vaciar esa conservación. La comparación deja de valer cuando la ley aplicable trata estas categorías de otro modo o limita la cesión; entonces las columnas son una orientación para preguntar, no una respuesta.

**Ejemplo.** Ximena lee: «La autora concede a la revista una licencia exclusiva, mundial, por toda la duración de los derechos, para publicar el artículo en cualquier formato». El encabezado del documento dice «usted conserva los derechos». Las dos cosas son ciertas a la vez, y el efecto práctico es que no puede autorizar a otra editorial a publicar el texto. **Contraejemplo.** «La autora concede a la revista el derecho no exclusivo de primera publicación». Aquí puede incluir el artículo en una compilación propia sin pedir nada, aunque tal vez deba citar la primera publicación.

### Qué hace una licencia Creative Commons

Una **licencia Creative Commons** es un permiso público estandarizado: el titular autoriza de antemano a cualquier persona a usar la obra bajo condiciones fijas. No sustituye al derecho de autor; se apoya en él. Precisamente porque eres titular puedes decir «quien quiera, puede, si cumple esto».

El mecanismo tiene tres capas que conviene conocer. El texto legal, que es la licencia propiamente dicha. El resumen para personas, que explica las condiciones con lenguaje llano y no la reemplaza. Y la información legible por máquinas, que permite a buscadores y repositorios detectar qué permisos tiene un documento. Si tu PDF dice «CC BY» pero los metadatos no dicen nada, una persona lo sabrá y un programa no.

Cuatro elementos se combinan. **BY** exige atribución. **SA**, de compartir igual, exige que las adaptaciones se distribuyan con la misma licencia o con una compatible. **NC** limita a usos no comerciales. **ND** impide distribuir adaptaciones. Con ellos se forman seis licencias, todas en su versión 4.0 según la propia organización: CC BY, CC BY-SA, CC BY-ND, CC BY-NC, CC BY-NC-SA y CC BY-NC-ND.

Aparte está **CC0**, que no es una licencia con condiciones sino una renuncia lo más amplia posible a los derechos, en la medida en que la ley lo permita. Se usa sobre todo en datos y metadatos. Con CC0 la atribución deja de ser una obligación jurídica de la licencia, aunque las normas académicas sigan pidiendo citar la fuente. Son dos sistemas distintos: uno es legal, el otro es de honestidad intelectual.

Las licencias tienen dos rasgos que sorprenden. El primero es que, una vez concedidas, no se pueden retirar para quienes ya recibieron la obra bajo sus condiciones: puedes dejar de ofrecerla, pero las copias legítimas anteriores conservan sus permisos. Por eso la elección merece calma. El segundo es que si alguien incumple las condiciones, pierde los permisos, con la posibilidad de recuperarlos en ciertas circunstancias previstas en el texto de la versión 4.0.

### BY: atribuir bien

La atribución no es «ponga el nombre en algún sitio». Las orientaciones de Creative Commons recomiendan recordar cuatro datos: título, autor, fuente y licencia, a lo que la versión 4.0 añade indicar si se hicieron cambios. En un manual escolar, una atribución completa de una figura adaptada podría decir: «Figura adaptada de “Lectura en bibliotecas escolares” (título ficticio), de Ximena Robles, publicada en la revista inventada Cuadernos de Alfabetización, con licencia CC BY 4.0. Se tradujeron los rótulos y se simplificó la leyenda».

El enlace a la fuente y a la licencia debe acompañar al material en el formato en que sea razonable. En un libro impreso puede ir en el pie o en una lista de créditos; en una diapositiva, junto a la imagen. El criterio es que quien vea el material pueda saber de dónde viene y qué puede hacer con él.

### ND y SA: adaptar

Las adaptaciones son el terreno donde más se discute. Traducir, resumir en profundidad, convertir un artículo en guion o redibujar una figura con cambios creativos pueden ser adaptaciones. Cambiar el formato de un archivo, en principio, no. La frontera depende de la ley aplicable y de cuánto aporte creativo haya.

Con **ND**, cualquiera puede copiar y distribuir el artículo entero, incluso con fines comerciales según la variante, pero no puede distribuir una traducción sin permiso. Para una revista que quiere evitar versiones deformadas, suena atractivo. El coste es que una traducción útil queda bloqueada hasta que alguien escriba pidiendo autorización, y muchas veces nadie escribe.

Con **SA**, las adaptaciones son posibles, pero deben salir abiertas con la misma licencia. Esto mantiene la apertura, a cambio de dificultar la mezcla con materiales bajo otras licencias. Un editor que quiera reunir en un volumen fragmentos con SA y fragmentos con NC descubrirá incompatibilidades. La mezcla de licencias es un problema real de producción, no una curiosidad.

### NC: la palabra que más dudas crea

La condición NC prohíbe usos principalmente dirigidos a una ventaja comercial o una compensación monetaria. La definición existe en el texto legal, pero aplicarla a casos concretos deja márgenes. Una universidad privada que cobra matrícula, ¿usa comercialmente una figura al proyectarla? Una empresa que incluye el artículo en una formación interna, ¿y una editorial sin ánimo de lucro que vende un libro al precio de coste?

No siempre hay respuesta clara. La consecuencia práctica es que NC desanima usos que quizá el autor habría querido permitir, porque el usuario prudente evita el riesgo. Si eliges NC para impedir que una empresa venda tu artículo, piensa qué más estás bloqueando: repositorios con modelos mixtos, proyectos de educación abierta, medios con publicidad.

### La matriz de decisión

Dos preguntas simples ordenan la elección: ¿permites usos comerciales?, ¿permites que se distribuyan adaptaciones?

![Cuatro cuadrantes que cruzan permitir usos comerciales con permitir adaptaciones y muestran qué licencia resulta en cada caso](../../../assets/diagramas/clases/28-21-3.svg)

El cuadro cruza las dos respuestas y sitúa las seis licencias. Lo que sostiene es que elegir no es buscar «la mejor», sino decidir qué dos puertas dejas abiertas. Deja de valer cuando hay obligaciones previas: si tu financiador o tu institución exigen una licencia concreta, la matriz no decide por ti, y tampoco decide si quieres algo más abierto que una licencia, como CC0 para datos.

Las políticas de acceso abierto de muchos financiadores piden CC BY para los artículos, porque permite minería de textos, traducción y reutilización sin negociaciones. Verifica siempre la política vigente que te corresponde; cambian, y algunas admiten excepciones justificadas para ciertos materiales o disciplinas, como imágenes de colecciones o entrevistas a personas.

### Acceso, reutilización y depósito: tres derechos distintos

Un artículo puede ser **legible gratis** sin permitir reutilizarlo: está en la web de la revista, pero con todos los derechos reservados. Puede permitir **reutilización** porque lleva una licencia abierta. Y puede tener reglas propias de **depósito**, es decir, de qué versión puedes colgar en un repositorio y cuándo.

Las versiones importan. La versión enviada es la que mandaste antes de la revisión. La versión aceptada, o manuscrito aceptado, ya incorpora los cambios tras la revisión pero no lleva la maquetación de la editorial. La versión publicada, o de registro, es el PDF o la página oficial. Un acuerdo puede permitir depositar la aceptada tras un embargo y prohibir la publicada. Si la licencia CC BY se aplica a la versión publicada, normalmente ya puedes depositarla, con la atribución correcta.

Para consultar las condiciones generales de revistas existen servicios como el Open policy finder de Jisc, que sustituye a los antiguos servicios Sherpa. Es una guía útil, pero la autoridad es el acuerdo que tú firmaste y la política oficial de la revista en la fecha en que la consultes.

### El acuerdo de publicación, cláusula por cláusula

Un acuerdo suele recoger, en distinto orden, estas piezas. Aprender a buscarlas convierte dos páginas densas en una lista manejable.

1. **Quiénes firman** y en nombre de quién.
2. **Qué obra**: título, versión, materiales incluidos.
3. **Qué se transfiere o licencia**: cesión, exclusividad, ámbito, formatos, duración, territorio.
4. **Qué retiene la autoría**: usos en tesis, docencia, depósito, presentaciones.
5. **Licencia pública** con la que sale el artículo, si la hay.
6. **Garantías** que da el autor: originalidad, permisos de terceros, ausencia de publicación previa, respeto a la privacidad.
7. **Indemnidad**: quién responde si algo resulta falso o infringe derechos. Esta cláusula merece especial cuidado y, si es amplia, asesoramiento.
8. **Costes**: cargos por publicar, color, páginas.
9. **Correcciones y retractaciones**: cómo se gestionan.
10. **Ley aplicable y jurisdicción**.

Las garantías son el punto donde la clase sobre figuras se vuelve contrato. Si incluyes un mapa de un atlas sin permiso y firmas que todo material ajeno está autorizado, la declaración es falsa y puede tener consecuencias para ti.

Algunas instituciones y organizaciones han propuesto anexos, llamados a veces adendas de autor, para retener derechos frente a una revista que pide cesión. Se añaden al contrato y la revista puede aceptarlos o no. Antes de usar uno, consulta a tu biblioteca, que suele conocer las opciones de tu institución.

### Material de terceros dentro de un artículo abierto

Una licencia CC BY en la portada no convierte en CC BY una fotografía ajena que reprodujiste con permiso. El permiso que te dieron seguramente cubre tu artículo, no que cualquiera la reutilice. La solución es marcarlo: en el pie de la figura, «Reproducida con permiso del archivo ficticio Archivo de Río Claro; no está cubierta por la licencia de este artículo».

El mismo cuidado vale para escalas y cuestionarios publicados, obras de arte, capturas de pantalla, mapas con licencia propia y citas extensas. Algunos ordenamientos permiten citas con fines de crítica, comentario o docencia bajo condiciones, pero el alcance de esas excepciones varía mucho; no las supongas universales.

### Metadatos y aviso visible

El aviso de licencia debe aparecer en la versión publicada y, en lo posible, en los metadatos. Un aviso completo nombra al titular del derecho de autor, el año, la licencia con su versión y su dirección oficial, e indica las excepciones. En JATS, que ya conoces, existe una zona para permisos con elementos como `permissions`, `copyright-statement` y `license`, de modo que la licencia viaje dentro del XML y no solo pintada en el PDF.

El fallo típico es la incoherencia: el PDF dice CC BY, la página web dice «todos los derechos reservados» y el registro del indexador no dice nada. Ante la contradicción, un reutilizador prudente se abstiene. Corregirlo es trabajo editorial y debe documentarse.

### Licencias en datos y código

Los datos suplementarios y el código suelen necesitar su propia decisión. CC BY o CC0 son frecuentes en datos; para software existen licencias específicas de código, y las licencias CC no se recomiendan para programas. Además, los datos pueden estar sometidos a protección de datos personales, a consentimientos firmados por participantes o a acuerdos con comunidades. Una licencia abierta no anula esas obligaciones. Si el consentimiento prometió acceso restringido, no puedes publicar el fichero con CC0.

### Quién gestiona los permisos cuando pasan los años

Un artículo sigue circulando mucho después de que la autora cambie de correo, la revista cambie de editorial o la sociedad que la publicaba se fusione con otra. La licencia abierta resiste bien ese paso del tiempo, porque no depende de que nadie conteste una solicitud: los permisos ya están dados. Los permisos caso por caso, en cambio, se vuelven frágiles. Si un profesor quiere reproducir una figura de un artículo con todos los derechos reservados y no encuentra a quién escribir, lo normal es que renuncie.

Para la revista, esto se traduce en una tarea concreta: conservar los acuerdos firmados, saber qué versión de la licencia se aplicó a cada artículo y registrar qué materiales quedaron excluidos. Cuando cambia la política, los artículos antiguos no cambian con ella. Un número de hace cinco años puede tener condiciones distintas del actual, y el equipo debe poder responder con seguridad cuál es cada una. Una hoja con identificador del artículo, licencia, exclusiones y ubicación del acuerdo firmado resuelve la mayoría de las consultas en minutos y protege a quien llegue después.

### Preguntas frecuentes

**¿Puedo cambiar de licencia después?** Puedes ofrecer la obra bajo condiciones distintas en el futuro si eres titular y no has concedido exclusividad, pero no retirar las ya otorgadas a quienes las recibieron.

**¿Una revista puede usar CC BY y cobrar por el PDF impreso?** Sí, nada impide vender copias; otras personas también podrían hacerlo dentro de las condiciones.

**¿Si pago el APC ya es mío todo?** No. El pago financia el proceso; lo que puedes hacer depende del acuerdo y de la licencia.

**¿Y la inteligencia artificial?** El uso de textos licenciados para entrenar o analizar sistemas se discute de forma activa en varios países, y la respuesta depende de la ley aplicable y de las condiciones de la licencia. No la des por resuelta.

## Ejemplo guiado

### El acuerdo de Ximena

Este acuerdo es ficticio, escrito para la clase. No es un modelo y no debe copiarse.

> «1. La Autora concede a Cuadernos de Alfabetización una licencia exclusiva, mundial y por toda la duración de los derechos para publicar el Artículo en cualquier formato. 2. El Artículo se publicará bajo CC BY-NC-ND 4.0. 3. La Autora podrá depositar la versión aceptada en el repositorio de su institución doce meses después de la publicación. 4. La Autora garantiza que posee todos los permisos necesarios sobre materiales de terceros. 5. La Autora asumirá cualquier reclamación derivada del incumplimiento de la garantía anterior».

**Paso 1: quién y qué.** Ximena es la autora de contacto de un artículo con una coautora, Ana Paz. El texto solo menciona a «la Autora». Anota la primera pregunta: ¿está habilitada para firmar por Ana? Si no lo consta, pedirá una firma de ambas o una autorización escrita.

**Paso 2: transferencia.** Licencia exclusiva, mundial, por toda la duración. Aunque no use la palabra cesión, mientras dure no puede autorizar a otra editorial a publicar el artículo. Si quería incluirlo en un volumen colectivo, necesitará permiso de la revista.

**Paso 3: licencia pública.** CC BY-NC-ND. Cualquiera podrá compartir el artículo íntegro sin fines comerciales, con atribución. Nadie podrá distribuir una traducción sin permiso. Su financiadora pide «reutilización amplia»; Ximena busca el texto exacto de la política y comprueba que exige CC BY para artículos. Hay un conflicto entre el acuerdo y su obligación de financiación. No puede firmar así sin preguntar.

**Paso 4: depósito.** Permite la versión aceptada a los doce meses. Si la financiadora pide acceso inmediato, el embargo tampoco encaja. Además, el texto no dice nada de la tesis. Ximena anota: «¿Puedo reproducir figuras propias en mi tesis? ¿Con qué atribución?».

**Paso 5: garantías e indemnidad.** La cláusula 5 le pide asumir cualquier reclamación. No hay límite ni condición. Aunque ella haya pedido los permisos, quiere saber qué cubre. Esta es la cláusula que marca para consultar a la asesoría de su universidad.

**Paso 6: responder.** Redacta un correo breve: «Estimado equipo editorial: mi financiación exige publicar con CC BY y permitir el depósito sin embargo. ¿La revista ofrece esa modalidad? Además, somos dos autoras; adjunto la autorización de mi coautora. Sobre la cláusula 5, ¿podrían precisar su alcance? Mi universidad revisará el texto antes de la firma». Nota que no acusa a nadie: informa obligaciones y pide opciones.

**Antes y después.** Antes de este análisis, Ximena habría marcado la casilla «acepto». Después tiene tres preguntas concretas, una obligación que comprobar y una persona a quien acudir. Supongamos que la revista responde que ofrece CC BY con licencia no exclusiva para autores con financiación que lo exija. El nuevo aviso podría quedar así:

> «© 2027 Ximena Robles y Ana Paz. Este artículo se distribuye con licencia Creative Commons Atribución 4.0 Internacional. La fotografía de la figura 2 procede del archivo ficticio de Río Claro, se reproduce con permiso y no está cubierta por esta licencia».

El año es ilustrativo. Fíjate en que el aviso distingue la obra propia de lo ajeno.

## Práctica

### Taller: cuadro de licencias y lectura de un acuerdo

**Materiales.** La página oficial de las licencias de Creative Commons, un acuerdo de publicación o las condiciones para autores de una revista real de tu área (solo para lectura; no firmes nada), y un archivo de texto. Si no encuentras un acuerdo, usa el ficticio de arriba.

**Tiempo.** Unos 90 minutos.

1. **Cuadro (25 min).** En `cuadro-licencias.md` crea una tabla con las seis licencias y CC0 y cuatro columnas: qué permite, qué exige, qué prohíbe y para qué material la usarías. Escribe con tus palabras; no copies el resumen.
2. **Prueba de casos (15 min).** Debajo del cuadro inventa cinco usos (traducir, vender en antología, proyectar en clase, redibujar una figura, incluir en un corpus de minería) y decide para cada licencia si el uso está permitido, prohibido o dudoso.
3. **Lectura del acuerdo (30 min).** En `analisis-acuerdo.md`, copia cada cláusula resumida con tus palabras y clasifícala según las diez piezas de la lista. Marca las que faltan.
4. **Obligaciones externas (10 min).** Anota la política de tu institución o financiador, con la fecha de consulta. Si no tienes, escribe una ficticia.
5. **Carta de preguntas (10 min).** Redacta un correo de no más de ciento cincuenta palabras con las preguntas que quedaron abiertas.

**Entregables:** `cuadro-licencias.md`, `analisis-acuerdo.md` y `preguntas-revista.md`.

## Ejercicios

### 1. Cesión o licencia

Clasifica tres cláusulas inventadas: «transfiere todos los derechos patrimoniales», «autoriza sin exclusividad la primera publicación», «concede en exclusiva la publicación en formato digital durante tres años».

**Criterio:** cada clasificación indica qué puede seguir haciendo el autor. **Solución comentada:** la primera es una cesión, con efectos que dependen de la ley; la segunda deja libres casi todos los usos; la tercera bloquea el formato digital para terceros, pero no el impreso.

### 2. Elegir con razones

Una revista de historia local quiere que las escuelas reutilicen y traduzcan sus artículos, pero teme que una empresa los venda en un libro. Recomienda una licencia.

**Criterio:** la respuesta compara al menos dos opciones y nombra lo que se pierde. **Pista:** CC BY-NC-SA permite traducir, pero crea dudas sobre usos comerciales y restringe mezclas.

### 3. La figura prestada

Un artículo CC BY incluye un grabado reproducido con permiso de una biblioteca. Redacta el pie de figura y la nota de licencia.

**Criterio:** deja claro qué no cubre la licencia y quién autorizó. **Pista:** el permiso debe mencionarse sin prometer a terceros derechos que no tienes.

### 4. Coherencia de metadatos

Te dan un PDF con «CC BY 4.0», una web con «todos los derechos reservados» y un XML sin permisos. Escribe el plan de corrección.

**Criterio:** identifica cuál es la licencia correcta antes de corregir, comprueba el acuerdo firmado y documenta la fecha de cada cambio. **Solución comentada:** no se elige por mayoría; se vuelve al documento firmado y, si es contradictorio, se consulta a la autoría.

### 5. Datos con consentimiento

Una base de entrevistas se quiere publicar con CC0. El formulario prometía que solo investigadores accederían. Explica qué harías.

**Criterio:** reconoce que el consentimiento limita la licencia y propone acceso restringido con documentación abierta. **Pista:** FAIR no exige apertura total.

### 6. Carta de respuesta

Recibes la petición de una profesora que quiere traducir un artículo CC BY-ND. Contesta como coordinación editorial.

**Criterio:** indica quién puede autorizar, qué información se necesita y el plazo de respuesta, sin prometer lo que no depende de la revista.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| «Está en internet, se puede usar» | Se confunde acceso con permiso | Busca la licencia; sin ella, pide autorización |
| «Puse CC BY a la foto de otra persona» | Se cree que la licencia del artículo lo cubre todo | Excluye el material ajeno de forma visible |
| Elegir NC sin pensar | Parece prudente | Escribe qué usos quieres impedir y cuáles se bloquean de paso |
| Firmar una cesión cuando el financiador pide CC BY | No se leyeron ambas obligaciones | Compara política y acuerdo antes de firmar |
| Atribución sin licencia ni cambios | Se cree que basta el nombre | Incluye título, autoría, fuente, licencia y modificaciones |
| Aviso distinto en PDF y web | Producción sin control de metadatos | Define una fuente única y revisa cada salida |
| Querer retirar la licencia | No se sabía que era irrevocable para copias ya obtenidas | Decide antes; después solo puedes cambiar ofertas futuras |

El error más costoso es firmar sin cotejar obligaciones. La cláusula puede parecer inofensiva y chocar con una condición de financiación que afecta a tu informe final o a tu siguiente convocatoria. El segundo es el más silencioso: la figura ajena bajo una licencia abierta. Quien reutiliza actuará de buena fe y el problema acabará volviendo a la revista y a ti.

## Autoevaluación

**1. ¿Un artículo sin aviso de licencia es de dominio público?**

<details><summary>Respuesta</summary>

No. En general está protegido desde que se creó y sin permisos explícitos. Para reutilizarlo necesitas autorización o una excepción aplicable, cuyo alcance depende de la ley.

</details>

**2. ¿Qué diferencia una licencia exclusiva de una no exclusiva para el autor?**

<details><summary>Respuesta</summary>

En la exclusiva, mientras dure, solo la otra parte puede ejercer lo licenciado; el autor sigue siendo titular, pero no puede autorizar a terceros en ese ámbito. En la no exclusiva, puede usar la obra y autorizar a otros.

</details>

**3. ¿Qué licencia permitiría traducir y vender la traducción, citando la autoría?**

<details><summary>Respuesta</summary>

CC BY. También CC BY-SA, con la obligación de publicar la traducción bajo la misma licencia o una compatible. Las variantes NC y ND lo impiden o lo condicionan.

</details>

**4. ¿Por qué ND no es lo mismo que «no se puede copiar»?**

<details><summary>Respuesta</summary>

Porque permite copiar y distribuir la obra íntegra. Lo que impide es distribuir adaptaciones, como una traducción o una versión modificada, sin autorización.

</details>

**5. ¿Qué es CC0 y en qué se diferencia de CC BY?**

<details><summary>Respuesta</summary>

CC0 es una renuncia amplia a los derechos en lo que la ley permita, sin exigir atribución como condición legal. CC BY conserva los derechos y autoriza el uso con la condición de atribuir. Citar sigue siendo una norma académica con CC0.

</details>

**6. Tu acuerdo permite depositar la versión aceptada tras un embargo. ¿Puedes colgar el PDF maquetado de la revista hoy?**

<details><summary>Respuesta</summary>

No según esa cláusula: es otra versión y antes del plazo. Habría que mirar si una licencia pública o una política posterior lo permite.

</details>

**7. ¿Qué harías antes de firmar una cláusula de indemnidad muy amplia?**

<details><summary>Respuesta</summary>

Pedir a la revista que precise su alcance, revisar tus permisos y consultar a la asesoría jurídica o a la biblioteca de tu institución. No es una duda que resuelva una lectura sin formación legal.

</details>

**8. ¿Por qué conviene que la licencia esté en los metadatos?**

<details><summary>Respuesta</summary>

Porque los buscadores, repositorios y programas de minería la leen ahí. Si solo está dibujada en el PDF, la apertura pasa inadvertida y puede haber contradicciones entre copias.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Titularidad | ownership | Condición de poder autorizar o prohibir usos de una obra. |
| Cesión | assignment | Transferencia de facultades patrimoniales a otra parte. |
| Licencia exclusiva | exclusive license | Permiso que solo la parte licenciada puede ejercer mientras dure. |
| Licencia no exclusiva | non-exclusive license | Permiso que no impide otros permisos sobre la misma obra. |
| Atribución | attribution | Reconocimiento de autoría, fuente, licencia y cambios. |
| Adaptación | adaptation | Obra derivada con transformación de la original, como una traducción. |
| Embargo | embargo | Plazo durante el cual no puede depositarse o difundirse una versión. |
| Versión aceptada | accepted manuscript | Texto tras la revisión por pares, sin la maquetación editorial. |
| Renuncia CC0 | CC0 waiver | Declaración que renuncia a derechos en la medida legalmente posible. |

## Evidencia y criterio de aceptación

**Artefacto:** el cuadro de licencias CC con condiciones y un acuerdo de publicación analizado (`cuadro-licencias.md`, `analisis-acuerdo.md`, `preguntas-revista.md`).

**Lista de verificación**

- El cuadro incluye las seis licencias y CC0, con lo que permite, exige y prohíbe cada una.
- Hay cinco usos probados contra las licencias, con al menos un caso marcado como dudoso y explicado.
- El análisis identifica titular, transferencia, licencia pública, depósito, garantías e indemnidad, o señala que faltan.
- Las obligaciones externas llevan fecha de consulta.
- Las preguntas son concretas y no afirman conclusiones legales.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Copia resúmenes, confunde acceso con licencia o no detecta las exclusividades. |
| Suficiente | Cuadro correcto y acuerdo recorrido con preguntas razonables. |
| Sólido | Detecta conflictos entre acuerdo y política, separa material de terceros y propone redacción de aviso coherente con metadatos. |

## Límites

Esta clase no enseña derecho de autor de ningún país ni sustituye a un profesional. La titularidad en relaciones laborales, el alcance de las excepciones de cita, la validez de ciertas cesiones y los derechos morales cambian de un ordenamiento a otro; la profundización está en la parte sobre propiedad intelectual y derechos. Las políticas de financiadores, revistas y repositorios cambian con frecuencia y debes comprobarlas con fecha.

En ética, abrir no es la única virtud: hay datos y obras de comunidades cuyo uso requiere consentimiento y respeto que una licencia no resuelve. En accesibilidad, una licencia permisiva facilita crear versiones accesibles, pero el aviso debe escribirse como texto, no solo como un logotipo, para que un lector de pantalla lo anuncie. Si usas inteligencia artificial para resumir un acuerdo, no le confíes la interpretación: puede omitir una condición. Declara su uso y contrasta cada afirmación con la cláusula original. No subas contratos con datos personales a servicios externos sin autorización.

## Fuentes

- Creative Commons, descripción de las licencias CC y sus condiciones. Respalda la lista de las seis licencias, los elementos y la versión 4.0. (oficial, consultada el 2026-12-26)
- Creative Commons, textos legales de las licencias 4.0 y de CC0 1.0. Respalda la irrevocabilidad, la definición de uso no comercial y la renuncia. (sugerida, no consultada en esta versión)
- Organización Mundial de la Propiedad Intelectual, Convenio de Berna para la Protección de las Obras Literarias y Artísticas. Respalda la protección sin formalidades. (sugerida, no consultada en esta versión)
- Jisc, Open policy finder. Respalda que sustituye a los servicios Sherpa y resume políticas de editoriales. (sugerida, no consultada en esta versión)
- National Information Standards Organization, ANSI/NISO Z39.96, JATS. Respalda la zona de permisos del XML. (sugerida, no consultada en esta versión)

## Conexiones y siguiente paso

Esta clase completa lo que viste en Acceso abierto: vías, licencias y políticas y da base legal introductoria a Figuras, tablas y datos suplementarios y a Datos abiertos y reproducibilidad. La profundización está en Propiedad intelectual y derechos.

La siguiente es Repositorios institucionales. Ya sabes qué versión puedes depositar y bajo qué condiciones; ahora verás dónde se deposita, con qué metadatos, qué identificador la hace estable y quién la conserva.

---

<div align="center">

**[← Clase 28.20](../../28/20/README.md) · [📘 Bloque 28](../../../partes/28-publicacion-cientifica-y-editorial-academica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 28.22 →](../../28/22/README.md)**

[⏮ Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [Bloque 29 ⏭](../../../partes/29-revistas-y-publicaciones-seriadas.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
