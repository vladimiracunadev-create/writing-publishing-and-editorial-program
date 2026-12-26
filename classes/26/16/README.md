<div align="center">

# 📗 Clase 26.16 — Normativa de accesibilidad: European Accessibility Act y otras

**Bloque 26 · Digital publishing, EPUB y accesibilidad · clase 16 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 26.15](../../26/15/README.md) · [📘 Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.17 →](../../26/17/README.md)**

[⏮ Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [Bloque 27 ⏭](../../../partes/27-metadatos-identificadores-y-descubribilidad.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md) · [Especialista en accesibilidad editorial](../../../roles/especialista-accesibilidad.md) · [Especialista en metadatos e ONIX](../../../roles/especialista-metadatos-onix.md) · [Archivista y especialista en preservación digital](../../../roles/archivista-preservacion-digital.md)

## Antes de empezar

En las clases anteriores construiste la base que hace posible hablar de leyes sin quedarte en abstracciones. Ya sabes qué es un EPUB y cómo se valida, qué piden los principios WCAG y la especificación EPUB Accessibility, cómo se escribe un texto alternativo, cómo se prueba con un lector de pantalla y cómo se declaran los metadatos de accesibilidad. Esta clase no añade una técnica nueva. Añade una pregunta que cambia las prioridades: ¿esto es solo una buena práctica o, en tu caso, además es una obligación?

Antes de avanzar, una advertencia que vale para cada página. Esta clase es un panorama para orientarte. No es asesoría legal y no sustituye la lectura del texto oficial ni la consulta con un profesional que conozca tu país. La respuesta depende de la ley aplicable, y las leyes cambian.

El caso que nos acompañará es inventado. Editorial Candela Sur es un sello pequeño de cuatro personas. Publica ensayo y manuales prácticos en español. Vende libros electrónicos en su propia web, a través de tiendas internacionales y, desde hace un año, a lectores de varios países europeos. Una distribuidora le envía un correo que dice, sin más explicaciones: «Desde el año pasado sus ebooks deben cumplir la normativa europea de accesibilidad. Confirmen». La responsable de producción, Irene Vallejos, personaje ficticio, tiene que contestar. No sabe si la norma le alcanza, ni qué significa «cumplir», ni qué podría presentar si alguien lo preguntara.

Vas a producir un documento llamado `normas-aplicables.md`: un resumen de las normas que podrían aplicar a un caso concreto, propio o ficticio, con fuente oficial, fecha de consulta, lo que sabes, lo que no sabes y qué harás.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Distinguir entre ley, norma técnica, guía y compromiso voluntario, y explicar por qué la confusión entre ellas produce errores caros.
2. Describir en términos generales qué hace el European Accessibility Act, a qué afecta en el mundo del libro y desde cuándo se aplica.
3. Reunir los hechos de un caso que determinan si una norma puede alcanzarlo: producto o servicio, público, mercado, tamaño y fechas.
4. Traducir un requisito legal redactado en términos generales a comprobaciones observables sobre un archivo y un servicio.
5. Reconocer las excepciones habituales, como la microempresa o la carga desproporcionada, sin tratarlas como salidas automáticas.
6. Redactar un resumen de normas aplicables que separe hechos, inferencias y preguntas abiertas para una asesoría jurídica.

## Por qué importa

Una persona que no puede leer un libro porque su archivo no funciona con su lector de pantalla pierde algo concreto: un curso, una noticia, una novela que sus amistades comentan. Esa es la razón de fondo, y existe con o sin ley. La ley añade consecuencias para quien vende: requerimientos de autoridades, reclamaciones de consumidores, rechazo de una tienda o una biblioteca, sanciones que cada país define.

Hay además un problema práctico. Las respuestas rápidas suelen ser falsas en las dos direcciones. «Somos pequeños, no nos afecta» puede ser cierto para un servicio y falso para un producto, o dejar de serlo al crecer. «Todo nuestro catálogo tiene que ser perfecto mañana» paraliza a un equipo pequeño y no distingue entre lo nuevo y lo antiguo, ni entre un libro y la web que lo vende. Lo útil es un método para preguntar en orden.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Tipo de texto | Ley, norma técnica o guía tienen fuerza distinta | Evita tratar un consejo como obligación o al revés |
| Ámbito | La norma enumera productos y servicios | Decide si tu actividad está dentro |
| Territorio | Importa dónde se ofrece al público | Vender desde fuera no siempre te excluye |
| Excepciones | Tienen condiciones y exigen justificación | No se activan por el solo deseo de usarlas |
| Evidencia | Se guarda cómo se comprobó y cuándo | Sin ella no puedes responder a una autoridad ni a un lector |

## La idea, paso a paso

### Cuatro clases de texto que conviene no mezclar

Cuando alguien dice «la normativa de accesibilidad», puede referirse a cosas muy distintas. Conviene separarlas desde el principio, porque cada una responde a una pregunta diferente.

Una **ley** o un reglamento es un texto aprobado por una autoridad competente que crea obligaciones. Dice quién debe hacer algo, qué debe lograr, desde cuándo y qué ocurre si no lo hace. Una **directiva** de la Unión Europea es un tipo particular: fija objetivos que cada Estado miembro debe incorporar a su propio derecho mediante una ley nacional. Por eso, ante una directiva, casi siempre hay dos textos que mirar: el europeo y el del país.

Una **norma técnica** es un documento elaborado por un organismo de normalización o un consorcio que describe cómo lograr algo. Las pautas WCAG y la especificación EPUB Accessibility pertenecen a este grupo. Por sí solas no obligan a nadie. Adquieren fuerza cuando una ley o un contrato remiten a ellas, o cuando una norma europea armonizada se publica para dar presunción de conformidad.

Una **guía** explica y recomienda. La publican organismos, asociaciones o empresas. Es valiosa para aprender, pero no sustituye ni a la ley ni a la norma.

Un **compromiso voluntario** es lo que tu organización decide prometer: una declaración de accesibilidad en tu web, una cláusula en un contrato con una biblioteca. No nace de una ley, pero una vez prometido puede obligarte frente a quien confió en ello.

El error típico consiste en leer una guía y afirmar «la ley exige texto alternativo de no más de tantas palabras». Las leyes rara vez descienden a ese detalle. Dicen que la información debe ser perceptible y que el contenido no textual debe tener alternativas; la longitud y la forma se deciden con las normas técnicas y con criterio.

![Tres niveles anidados: la ley que obliga, la norma técnica que ayuda a demostrar cumplimiento y la prueba que confirma el uso real](../../../assets/diagramas/clases/26-16-2.svg)

La figura muestra esta relación de dentro hacia fuera. La ley fija la obligación, la norma técnica ofrece un camino reconocido y la prueba demuestra que lo recorriste. Sirve para recordar que ninguna de las tres reemplaza a las otras. Deja de valer si la tomas como jerarquía rígida: hay países donde la ley nombra una versión concreta de una norma técnica y entonces esa versión es obligatoria, y hay otros donde la referencia es abierta.

### El European Accessibility Act: qué es

El nombre común **European Accessibility Act** designa la Directiva (UE) 2019/882 sobre los requisitos de accesibilidad de los productos y servicios. Se publicó en 2019, los Estados miembros tenían hasta el 28 de junio de 2022 para adoptar sus leyes y esas medidas se aplican desde el 28 de junio de 2025.

Su idea general es armonizar. Antes, cada país podía exigir cosas distintas y una empresa que vendía en varios mercados tenía que adaptarse a cada uno. La directiva fija requisitos comunes para una lista cerrada de productos y servicios. Lo de «cerrada» importa: no se aplica a todo lo digital, sino a lo que enumera.

En esa lista aparecen, entre otras cosas, los lectores de libros electrónicos como producto, los **libros electrónicos y el software especializado** como servicio prestado a consumidores, y los servicios de comercio electrónico. Fíjate en lo que implica para un sello: puede estar afectado por dos vías. Sus ebooks, y también la tienda en línea con la que los vende directamente.

La directiva define el libro electrónico y su software especializado como un servicio que consiste en suministrar archivos digitales con la versión electrónica de un libro, junto con el programa especializado para acceder a ellos y leerlos. Es decir, la mirada no está puesta solo en el archivo, sino en la forma en que el lector llega a él y lo usa.

### Quién tiene qué obligaciones

La directiva distingue papeles. Para los productos habla de fabricantes, importadores y distribuidores. Para los servicios, de prestadores de servicios. Como el libro electrónico figura entre los servicios, un editor o una plataforma que lo ofrece al consumidor suele analizarse como prestador, aunque el reparto exacto en una cadena con autor, editor, distribuidor, tienda y aplicación de lectura es precisamente una de las preguntas que conviene llevar a una asesoría.

Al prestador de servicios la directiva le pide, en términos generales, que diseñe y preste el servicio conforme a los requisitos; que prepare información pública sobre cómo cumple, en formatos accesibles; que tenga procedimientos para mantener la conformidad cuando el servicio cambie; y que, si detecta un incumplimiento, adopte medidas correctoras e informe a las autoridades competentes. Ninguna de estas obligaciones se satisface con un archivo perfecto entregado una sola vez. Implican un sistema.

Piensa en Candela Sur. Si cambia de plantilla de maquetación y la nueva pierde los encabezados, el servicio dejó de cumplir aunque el año anterior todo estuviera bien. El procedimiento que la directiva tiene en mente es, en lenguaje de tu oficio, un control de calidad permanente, como el que viste al validar cada versión antes de publicarla.

### Qué se le pide a un libro electrónico

El anexo de la directiva recoge requisitos generales para servicios y requisitos adicionales para algunos. Para los libros electrónicos, en resumen:

- Si el libro incluye audio junto al texto, ambos deben estar sincronizados.
- Los archivos no deben impedir que las tecnologías de apoyo funcionen correctamente.
- El lector debe poder acceder al contenido, navegar por él y comprender su estructura y disposición, incluidas las disposiciones dinámicas, con flexibilidad en la presentación.
- Debe ser posible que haya presentaciones alternativas del contenido que funcionen con distintas tecnologías de apoyo, de modo que resulte perceptible, comprensible, operable y robusto.
- Las características de accesibilidad deben poder descubrirse, es decir, informarse mediante metadatos.
- Las medidas de gestión de derechos digitales no deben bloquear las funciones de accesibilidad.

Léelos de nuevo y notarás que reconoces cada uno. La sincronización aparece en la clase sobre audiolibros accesibles. La compatibilidad con tecnologías de apoyo y la navegación son la estructura semántica, el orden de lectura y el documento de navegación. La flexibilidad de presentación es el diseño que fluye y el respeto a las preferencias del lector. Los metadatos son la clase anterior. La protección digital es un tema que estudiarás pronto. La norma no inventa un mundo aparte: pide que lo que aprendiste esté hecho.

Aquí aparece una traducción que debes practicar. «Flexibilidad en la presentación» no se comprueba mirando una frase. Se comprueba abriendo el libro en dos aplicaciones, aumentando la letra, cambiando la tipografía y el tema de color, y viendo que nada se corta ni se superpone. Cada requisito general necesita una o varias pruebas concretas, con resultado anotado.

### Microempresas: una excepción que se entiende mal

La directiva define **microempresa** como la que ocupa a menos de diez personas y cuyo volumen de negocios anual o balance general anual no supera los dos millones de euros. Las microempresas que **prestan servicios** quedan exentas de los requisitos de accesibilidad de esos servicios y de las obligaciones asociadas.

Candela Sur tiene cuatro personas. Si además cumple el umbral económico, podría estar exenta como prestadora de servicios. Pero antes de celebrarlo, mira lo que la frase no dice. No dice que la excepción alcance a los productos: quien fabrica o distribuye un producto cubierto tiene que mirar sus reglas. No dice que la ley nacional sea idéntica en redacción a lo que leíste: hay que abrir la del país. No dice que las tiendas y bibliotecas que compran sus libros no puedan exigir accesibilidad por contrato. Y no dice que la excepción sea permanente: si el sello contrata a seis personas más, la situación cambia.

Además, una tienda que sí está obligada puede pedir a sus proveedores archivos accesibles, porque su propio servicio depende de ellos. Así es como una norma que no te alcanza directamente acaba llegando a tu puerta. El correo de la distribuidora puede ser exactamente eso: no una afirmación sobre tus obligaciones legales, sino una condición comercial suya. Son preguntas distintas y se responden de manera distinta.

### Alteración fundamental y carga desproporcionada

La directiva admite que un requisito no se aplique en la medida en que cumplirlo obligue a una modificación sustancial que altere la naturaleza básica del producto o servicio, o suponga una carga desproporcionada. No es una puerta abierta. El operador tiene que evaluar, documentar la evaluación, conservarla y, en el caso de los servicios, revisarla periódicamente. Si recibió financiación externa para mejorar la accesibilidad, no puede alegar la carga desproporcionada.

Ejemplo inventado: un sello tiene un libro de poesía visual donde la disposición de las letras forma dibujos. Convertirlo en texto que fluye destruiría la obra. Puede haber un argumento de alteración fundamental respecto de la reorganización del texto, pero no respecto de todo: se puede ofrecer una descripción de cada composición, una lectura lineal alternativa, una navegación correcta y metadatos sinceros. La excepción se aplica requisito por requisito, no al libro entero por comodidad.

Contraejemplo: «corregir los textos alternativos de nuestros ochenta manuales cuesta mucho» no es por sí mismo una evaluación. Falta comparar el coste con los recursos, el beneficio para las personas usuarias y la frecuencia de uso, y dejarlo por escrito. Cómo se hace esa comparación lo detalla la norma y su transposición; esta clase no te da una fórmula porque no debe inventarla.

### Fechas: lo nuevo, lo antiguo y lo que ya estaba en marcha

La fecha de aplicación general es el 28 de junio de 2025. Hay además un periodo transitorio que termina el 28 de junio de 2030 para que los prestadores puedan seguir usando productos que ya utilizaban legítimamente para servicios similares, y reglas sobre contratos anteriores que pueden continuar sin cambios hasta que expiren, por un máximo de cinco años. La norma también excluye ciertos contenidos, como los medios pregrabados basados en el tiempo y los formatos de archivo ofimáticos publicados antes de la fecha de aplicación, y determinado contenido de terceros o de archivo.

Para un catálogo, la pregunta práctica es qué pasa con los ebooks publicados antes de junio de 2025 que se siguen vendiendo después. No la respondas por intuición: es un punto donde la redacción de la ley nacional y la interpretación importan. Lo que sí puedes hacer sin esperar respuesta es inventariar el catálogo con su fecha de publicación, estado de accesibilidad y ventas, para que quien te asesore tenga hechos.

### Cumplimiento, supervisión y sanciones

Cada Estado designa cómo se vigila la norma y qué sanciones aplica; la directiva solo exige que sean efectivas, proporcionadas y disuasorias, y que vayan acompañadas de medidas correctoras. Los consumidores y determinadas entidades pueden reclamar ante tribunales u órganos administrativos según lo que prevea el derecho nacional. Por eso no tiene sentido hablar de «la multa europea»: no hay una sola.

España, por ejemplo, incorporó la directiva mediante la Ley 11/2023, publicada en el Boletín Oficial del Estado el 9 de mayo de 2023; su parte sobre accesibilidad de productos y servicios sigue el calendario europeo. Si vendes en otro país de la Unión, tendrás que localizar su propia ley de transposición en su diario oficial.

### Un puente técnico: el mapeo con EPUB

El consorcio W3C publicó una nota de grupo que relaciona los requisitos de la directiva sobre libros electrónicos con las especificaciones EPUB, incluida EPUB Accessibility. Es una ayuda valiosa: muestra qué parte de cada exigencia se atiende con el formato y qué parte depende del sistema de lectura o del servicio de distribución. Es una nota, no una ley ni una decisión judicial. Úsala para planificar pruebas, no para afirmar que un archivo conforme a la especificación queda automáticamente a salvo.

De esa división sale una conclusión que sorprende a muchos: un EPUB impecable vendido en una tienda que no se puede usar con teclado sigue siendo un problema para el lector. La accesibilidad de un libro electrónico es la de toda la cadena.

### Otras normas: Estados Unidos

Fuera de Europa los marcos son distintos, y confundirlos es frecuente. En Estados Unidos, el Departamento de Justicia aprobó en 2024 una regla del título II de la ley para estadounidenses con discapacidades que obliga a los gobiernos estatales y locales a que sus contenidos web y aplicaciones móviles cumplan WCAG 2.1 nivel AA. En abril de 2026 aplazó un año los plazos: según la información oficial consultada, las entidades con 50.000 habitantes o más tienen hasta el 26 de abril de 2027, y las menores y los distritos especiales hasta el 26 de abril de 2028.

No es una ley sobre editoriales. Pero una universidad pública o una biblioteca municipal que deba cumplirla puede exigir accesibilidad a los materiales que adquiere. De nuevo, la obligación llega por el cliente. Y esas fechas pueden volver a moverse: verifica su vigencia en la fuente oficial antes de repetirlas. Existen además otras reglas en ese país sobre compras federales y sobre educación; no las desarrollamos aquí porque sin abrirlas no deben resumirse.

### Derecho de autor y accesibilidad: el Tratado de Marrakech

Hay una norma internacional que se confunde a menudo con una obligación de accesibilidad y no lo es. El **Tratado de Marrakech**, administrado por la Organización Mundial de la Propiedad Intelectual, pide a los países adheridos que establezcan limitaciones al derecho de autor para que entidades autorizadas puedan producir y distribuir copias accesibles para personas ciegas, con baja visión o con otras dificultades para acceder al texto impreso, e intercambiarlas entre países bajo ciertas condiciones.

No ordena a un editor que publique accesible. Permite que otros hagan accesible lo que el editor no hizo. Los dos caminos se complementan: un libro que nace accesible llega antes, a más personas y con mejor calidad que una adaptación posterior. Si tu país es parte del tratado, su ley de derecho de autor te dirá quién puede hacer copias y en qué condiciones.

### ¿Y América Latina y otros países?

Muchos países han ratificado la Convención de las Naciones Unidas sobre los Derechos de las Personas con Discapacidad y varios tienen leyes generales de inclusión o reglas sobre sitios web del sector público. El alcance sobre libros electrónicos comerciales varía mucho y no conviene generalizar. Si publicas desde o hacia la región, busca tres cosas en las fuentes oficiales: la ley general de discapacidad o inclusión, la reglamentación de accesibilidad digital y la ley de derecho de autor con sus excepciones. Si no encuentras nada específico para ebooks, escribe exactamente eso, con fecha: «no localizado», que es distinto de «no existe».

### El método: de la pregunta al expediente

Ahora junta todo en un procedimiento que sirve para cualquier país.

![Secuencia de seis preguntas para decidir si una norma de accesibilidad alcanza un catálogo digital y qué hay que documentar en cada paso](../../../assets/diagramas/clases/26-16-1.svg)

La secuencia de la figura avanza de los hechos hacia el texto legal y no al revés. Primero describes qué ofreces y a quién; después dónde; solo entonces buscas la norma que nombra tu actividad. Luego miras excepciones y transiciones, traduces requisitos a pruebas y dejas constancia. Deja de valer como lista lineal cuando aparece un hecho nuevo, por ejemplo un mercado o un producto nuevo: entonces vuelves al primer paso.

Para el primer paso, anota el producto o servicio, el formato, el canal, el público (consumidores o instituciones), los países de venta, el número de personas empleadas y las cifras que determinen tamaño, con la advertencia de que esas cifras son datos internos que no deben circular sin motivo. Para el tercero, cita artículo o apartado, no solo el nombre de la norma. Para el último, pon responsable y fecha de revisión.

### Cuánta certeza tienes

No toda duda pesa igual. Conviene separar la certeza sobre si te alcanza de la urgencia del plazo.

![Cuatro cuadrantes que cruzan si la norma te alcanza con seguridad o con dudas y si el plazo ya venció o todavía no](../../../assets/diagramas/clases/26-16-3.svg)

La matriz ordena el trabajo. Cuando estás seguro y el plazo ya pasó, no sirve seguir discutiendo el alcance: hay que auditar y corregir. Cuando la duda es grande y el plazo vigente, la consulta jurídica es urgente, y llegas mejor preparado con hechos ordenados. Cuando aún no rige, lo más barato es que todo lo nuevo salga accesible desde el origen. La matriz simplifica: un mismo catálogo puede ocupar varios cuadrantes a la vez, uno por mercado.

### Contraejemplos de cumplimiento aparente

Tres situaciones muestran dónde falla la ilusión de cumplir. Primera: un sello añade a sus metadatos la declaración de conformidad porque «la herramienta la pone sola», sin haber probado nada. Segunda: publica una declaración de accesibilidad en su web copiada de otra empresa, con promesas que no puede sostener. Tercera: encarga una certificación de un título y la presenta como válida para todo el catálogo. En los tres casos el papel dice más que la realidad, y eso agrava el problema en lugar de resolverlo. Declarar menos con evidencia es más seguro y más honesto, como viste con los metadatos.

## Ejemplo guiado

### Caso: la respuesta de Candela Sur

Todo lo que sigue es ficticio. Irene decide no contestar el correo de la distribuidora el mismo día. Primero escribe los hechos.

| Hecho | Valor en el caso ficticio |
| --- | --- |
| Actividad | Venta de ebooks EPUB en web propia y por tiendas |
| Público | Consumidores; algunas bibliotecas |
| Países | Origen fuera de la UE; ventas en España y dos países más de la UE |
| Personas | Cuatro |
| Cifras económicas | Por debajo del umbral, según su contabilidad |
| Catálogo | 38 ebooks, 30 publicados antes de junio de 2025 |

Antes, su borrador de respuesta decía: «Confirmamos que todos nuestros libros cumplen la normativa europea». Irene lo tacha. No ha probado ningún archivo y no sabe siquiera qué norma, en sentido legal, la alcanza.

Después, divide el problema en tres preguntas. Primera: ¿la norma obliga directamente a Candela Sur? Posible exención de microempresa para servicios, pendiente de confirmar en la ley de cada país y de aclarar cómo trata a un prestador establecido fuera de la Unión. Segunda: ¿la distribuidora lo exige como condición? Hay que pedirle el texto: qué requisitos, qué evidencia, para qué títulos, desde cuándo. Tercera: ¿en qué estado están los archivos? Eso se puede saber ya.

Selecciona tres títulos representativos: un ensayo sin imágenes, un manual con tablas y otro con muchas fotografías. Pasa EPUBCheck, revisa encabezados y navegación, abre cada uno con un lector de pantalla y mira los metadatos. El ensayo está casi bien; el manual con tablas tiene tablas como imágenes; el de fotografías carece de texto alternativo.

La respuesta que envía, también ficticia, dice:

> «Estamos revisando la accesibilidad de nuestro catálogo. No podemos declarar conformidad sin haber comprobado cada título. Hemos auditado una muestra de tres: uno requiere ajustes menores y dos requieren correcciones de estructura y descripciones. Los títulos nuevos se publicarán con las comprobaciones descritas en nuestro procedimiento. Para responder a su pregunta sobre requisitos legales necesitamos saber qué condiciones aplican ustedes, a qué títulos y con qué plazo. Enviaremos un calendario de correcciones antes del fin del próximo mes.»

Fíjate en lo que la respuesta evita: no afirma cumplimiento, no niega la obligación, no promete más de lo que puede hacer y no habla de sanciones. Separa hechos de dudas.

### Segundo caso breve: la tienda propia

Candela Sur descubre que su tienda web usa un botón de compra que no recibe el foco con el teclado. Aunque sus ebooks quedaran perfectos, un lector que navega sin ratón no podría comprarlos. Irene añade a su expediente una línea separada para el comercio electrónico, con la misma estructura de hechos, requisito, prueba y decisión. Sin esta separación, el problema habría quedado invisible porque nadie lo buscaba en «los libros».

## Práctica

Taller de unos noventa minutos. Materiales: un caso propio o el de Candela Sur, acceso a fuentes oficiales, las plantillas de informe del repositorio y un archivo de texto.

1. **Hechos (15 minutos).** Completa la tabla de actividad, público, países, personas, catálogo y canales. Marca con «?» lo que no sepas. Entrega `hechos-caso.md`.
2. **Fuente oficial (25 minutos).** Localiza el texto de la directiva o de la ley de un país relevante en su sitio oficial. Anota artículo, fecha de consulta y dirección exacta solo si la abriste tú. Si no puedes abrirlo, escríbelo así. Entrega `fuentes-consultadas.md`.
3. **Ámbito y excepciones (15 minutos).** Responde, citando el apartado, si la actividad está enumerada, si hay excepción posible y qué condición falta por verificar.
4. **Requisitos a pruebas (20 minutos).** Toma tres requisitos para ebooks y escribe para cada uno una prueba observable con resultado esperado.
5. **Resumen (15 minutos).** Redacta `normas-aplicables.md` con cuatro apartados: lo que sabemos, lo que inferimos, lo que no sabemos y qué haremos, con responsable y fecha de revisión.

Criterio de cierre del taller: otra persona debe poder leer tu resumen y saber qué comprobar para contradecirlo.

## Ejercicios

**1. Clasifica textos.** Di si cada uno es ley, norma técnica, guía o compromiso voluntario: una especificación del W3C, una directiva europea, un artículo de blog de una empresa de software, una declaración de accesibilidad en la web de una tienda. *Criterio:* cuatro aciertos con una frase de justificación. *Pista:* pregúntate quién puede exigir su cumplimiento y por qué.

**2. ¿Producto o servicio?** Clasifica un lector de libros electrónicos físico, un EPUB vendido en una tienda, una aplicación de préstamo y la web de una librería. *Criterio:* cada respuesta se apoya en la lista de la directiva. *Solución comentada:* el lector físico aparece como producto; el libro electrónico con su software y el comercio electrónico como servicios; la aplicación de préstamo conviene examinarla como software especializado del servicio de libro electrónico, y es razonable consultar el caso concreto.

**3. Excepción de microempresa.** Una empresa de ocho personas con facturación superior al umbral económico, pero balance por debajo, vende ebooks. ¿Puede considerarse microempresa? *Criterio:* razonar con la definición sin afirmar el resultado legal sin mirar la redacción. *Pista:* la definición usa «o» para las dos cifras; eso orienta, pero la ley nacional y los criterios de cómputo deciden.

**4. Traducir requisito.** Convierte «los archivos no deben impedir el funcionamiento de las tecnologías de apoyo» en tres pruebas. *Criterio:* cada prueba dice herramienta, acción y resultado esperado. *Solución orientativa:* abrir con un lector de pantalla y recorrer por encabezados; comprobar que la protección no bloquea la voz sintética; navegar solo con teclado hasta una nota y volver.

**5. Reescribe una promesa.** Mejora «Nuestros libros son 100 % accesibles y cumplen todas las leyes». *Criterio:* sin absolutos, con alcance, método, fecha y vía de contacto. *Pista:* nombra qué probaste y qué queda pendiente.

**6. Cambio de escenario.** Candela Sur crece a doce personas. Enumera qué apartados de tu expediente debes revisar. *Criterio:* al menos tamaño, excepción, prestación de servicio, contratos y calendario.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| «Somos pequeños, no nos afecta» | Se lee la excepción como general | Separar productos, servicios, contratos y país |
| «Cumplimos porque EPUBCheck no da errores» | Se confunde validación técnica con conformidad | Añadir pruebas de accesibilidad y uso |
| Citar una multa única europea | Se ignora la transposición nacional | Mirar la ley de cada país |
| Declarar conformidad de todo el catálogo con una muestra | Presión comercial | Declarar por título y con método |
| Copiar fechas de un blog | Comodidad | Abrir la fuente oficial y anotar fecha de consulta |
| Tratar una nota técnica como ley | Parece oficial | Identificar el tipo de documento |
| Olvidar la web de venta | La atención se concentra en el archivo | Auditar la cadena completa |

Los errores más graves son los de afirmación. Un incumplimiento reconocido con plan de corrección es un problema que se gestiona; una declaración falsa añade engaño al incumplimiento. El segundo error grave es el silencio interno: si nadie es responsable de revisar la norma, el expediente envejece y nadie lo nota hasta que llega una reclamación.

## Autoevaluación

**1. ¿Por qué una directiva europea suele exigir mirar dos textos?**

<details><summary>Respuesta</summary>

Porque fija objetivos que cada Estado incorpora con su propia ley. La redacción, las autoridades y las sanciones concretas se encuentran en la norma nacional.

</details>

**2. ¿Desde cuándo se aplican las medidas del European Accessibility Act?**

<details><summary>Respuesta</summary>

Desde el 28 de junio de 2025, con plazos transitorios para algunos casos, como el que llega hasta el 28 de junio de 2030 para ciertos productos usados en la prestación de servicios.

</details>

**3. Un sello tiene siete personas y bajo volumen. ¿Está exento de todo?**

<details><summary>Respuesta</summary>

No se puede afirmar. La exención de microempresa de la directiva se refiere a servicios. Debe confirmarse en la ley nacional, mirar si hay productos implicados y si sus clientes exigen accesibilidad por contrato.

</details>

**4. ¿Qué pide la directiva sobre protección digital de ebooks?**

<details><summary>Respuesta</summary>

Que las medidas de gestión de derechos no bloqueen las funciones de accesibilidad. No prohíbe toda protección; exige que no impida el acceso.

</details>

**5. ¿En qué se diferencia el Tratado de Marrakech de una norma de accesibilidad para editores?**

<details><summary>Respuesta</summary>

Establece excepciones al derecho de autor para que entidades autorizadas produzcan y compartan copias accesibles. No ordena al editor publicar accesible.

</details>

**6. ¿Qué debe acompañar a una alegación de carga desproporcionada?**

<details><summary>Respuesta</summary>

Una evaluación documentada, conservada y revisada según lo que exija la norma, aplicada requisito por requisito. No basta con decir que es caro.

</details>

**7. ¿Por qué una tienda obligada puede afectar a un editor exento?**

<details><summary>Respuesta</summary>

Porque su servicio depende de los archivos que recibe y puede exigirlos accesibles por contrato. La obligación llega como condición comercial.

</details>

**8. ¿Qué significa escribir «no localizado» en tu resumen?**

<details><summary>Respuesta</summary>

Que buscaste en ciertas fuentes en una fecha y no hallaste el dato. No equivale a afirmar que no existe.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Directiva | directive | Acto de la Unión Europea que cada Estado miembro debe incorporar a su derecho |
| Transposición | transposition | Adopción de la ley nacional que aplica una directiva |
| European Accessibility Act | European Accessibility Act | Nombre común de la Directiva (UE) 2019/882 |
| Prestador de servicios | service provider | Quien ofrece un servicio al público en el sentido de la norma |
| Microempresa | microenterprise | En la directiva, menos de diez personas y cifras anuales dentro del umbral fijado |
| Carga desproporcionada | disproportionate burden | Excepción que exige evaluar y documentar que el coste supera lo razonable |
| Norma técnica | technical standard | Documento que describe cómo lograr un resultado y puede ser referido por una ley |
| Norma armonizada | harmonised standard | Norma europea cuyo cumplimiento da presunción de conformidad en lo que cubre |
| Excepción de derecho de autor | copyright limitation | Uso permitido sin autorización del titular bajo condiciones legales |

## Evidencia y criterio de aceptación

El artefacto es `normas-aplicables.md`, un resumen de las normas aplicables a un caso.

Lista de verificación:

- El caso está descrito con actividad, público, países, tamaño y catálogo.
- Cada norma citada indica tipo de documento, apartado, fuente oficial y fecha de consulta.
- Las excepciones se presentan con sus condiciones y lo que falta comprobar.
- Hay al menos tres requisitos traducidos a pruebas observables.
- Se separan hechos, inferencias y preguntas abiertas.
- Aparece la frase que aclara que no es asesoría legal y quién debe consultarse.
- Hay responsable y fecha de revisión.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Afirma cumplimiento o exención sin fuente ni hechos |
| Suficiente | Fuente oficial, fechas, hechos del caso y dudas marcadas |
| Sólido | Además traduce requisitos a pruebas, separa canales y países y propone calendario realista |

## Límites

Esta clase no interpreta tu contrato, no decide si estás obligado y no reproduce la totalidad de los artículos ni de los anexos. Las normas cambian; las fechas estadounidenses, por ejemplo, ya se aplazaron una vez. Antes de decidir, vuelve a la fuente.

No cubre en detalle la normativa de países fuera de los mencionados ni las reglas sobre compras públicas o educación, que pueden ser determinantes para editoriales escolares.

Si usas una herramienta de IA para resumir una ley, trata su resultado como borrador que puede inventar artículos, plazos o excepciones. Comprueba cada dato en el texto oficial y declara su uso. No introduzcas en servicios externos cifras internas ni datos de clientes.

Ética: cumplir el mínimo legal no garantiza que las personas puedan leer. La pregunta que manda sigue siendo si alguien con una discapacidad puede comprar, abrir, recorrer y comprender tu libro. Accesibilidad: tu propio resumen y tus declaraciones públicas deben ser accesibles, con encabezados, texto claro y tablas con cabeceras. Derechos: cita textos legales desde su fuente oficial y no copies guías comerciales con derechos.

### ¿Puedo poner en mi web «conforme al European Accessibility Act»?

Es una frase arriesgada. La conformidad legal depende de hechos que un sello rara vez puede certificar solo. Es más seguro describir qué comprobaste, con qué método y cuándo, y qué sigue pendiente, y consultar antes de usar la referencia legal.

## Fuentes

- Unión Europea, Directiva (UE) 2019/882 sobre los requisitos de accesibilidad de los productos y servicios. Qué respalda: ámbito, definiciones, excepciones, transición, anexo sobre libros electrónicos. (oficial, consultada el 2026-12-26 en la reproducción del sitio de legislación del Reino Unido; confirma el texto en EUR-Lex)
- España, Ley 11/2023, de 8 de mayo, publicada en el Boletín Oficial del Estado. Qué respalda: transposición española y fecha de publicación. (oficial, consultada el 2026-12-26 solo en su preámbulo y datos iniciales)
- W3C, EPUB Accessibility, EU Accessibility Act Mapping, nota de grupo. Qué respalda: la relación entre requisitos de la directiva y las especificaciones EPUB. (sugerida, no consultada en esta versión)
- Departamento de Justicia de Estados Unidos, ADA.gov, regla web del título II y su aplazamiento de 2026. Qué respalda: estándar WCAG 2.1 AA y fechas de cumplimiento. (oficial, consultada el 2026-12-26)
- Organización Mundial de la Propiedad Intelectual, Tratado de Marrakech. Qué respalda: finalidad de las excepciones para copias accesibles. (sugerida, no consultada en esta versión)
- W3C, Web Content Accessibility Guidelines. Qué respalda: principios y criterios usados como referencia técnica. (sugerida, no consultada en esta versión)

## Conexiones y siguiente paso

Se apoya en «Accesibilidad: principios WCAG y EPUB Accessibility», en «Metadatos de accesibilidad» y en «Lectores de pantalla y pruebas con usuarios», que aportan las pruebas con las que un requisito se vuelve verificable. Se relaciona con los bloques de propiedad intelectual y derechos, y de aspectos legales del oficio, donde estudiarás contratos y excepciones con más detalle. Lo usarás de forma directa en «Auditoría de accesibilidad de un libro existente».

La siguiente clase, «Audiolibros accesibles y sincronización», toma uno de los requisitos que acabas de leer, la sincronización entre audio y texto, y lo convierte en un trabajo concreto de producción y prueba.

---

<div align="center">

**[← Clase 26.15](../../26/15/README.md) · [📘 Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.17 →](../../26/17/README.md)**

[⏮ Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [Bloque 27 ⏭](../../../partes/27-metadatos-identificadores-y-descubribilidad.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
