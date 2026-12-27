<div align="center">

# 📗 Clase 42.01 — Fuentes de datos editoriales

**Bloque 42 · Datos, analítica y economía editorial · clase 1 de 18**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 41.22 (otro bloque)](../../41/22/README.md) · [📘 Bloque 42](../../../partes/42-datos-analitica-y-economia-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 42.02 →](../../42/02/README.md)**

[⏮ Bloque 41](../../../partes/41-historia-del-libro-y-de-la-edicion.md) · [Bloque 43 ⏭](../../../partes/43-critica-y-teoria-literaria.md)

</div>

---

**Roles que más usan esta parte:** [Gerente comercial y de ventas](../../../roles/gerente-comercial-ventas.md) · [Gerente de marketing editorial](../../../roles/gerente-marketing-editorial.md) · [Analista de datos editoriales](../../../roles/analista-datos-editoriales.md)

## Antes de empezar

Esta clase abre el bloque de datos. Traes de las clases de gestión una idea de cómo funciona el negocio: una editorial imprime, distribuye, cobra con demora, recibe devoluciones y paga derechos. De las clases sobre metadatos sabes que un libro viaja por catálogos y tiendas acompañado de información que alguien cargó. Ahora vas a preguntarte de dónde salen los números con los que se decide y cuánto puedes fiarte de ellos.

El caso conductor es el de **Ediciones Faro de Tinta**, una editorial pequeña e inventada que publica divulgación y narrativa breve. Su editora, Lucía Paredes, también ficticia, tiene que responder el viernes a una pregunta de la gerencia: «¿Conviene publicar otro libro de divulgación sobre el mar el año que viene?». Lucía abre su planilla de ventas, recuerda que un librero le dijo que «ese tema se mueve», encuentra en una noticia una cifra sobre el mercado del libro y siente que ya tiene algo. Tiene, en realidad, tres cosas de naturaleza muy distinta: un registro propio, una opinión de un canal y un titular sin ficha.

Vas a construir un **inventario de diez fuentes** (`inventario-fuentes.md`), con tipo, cobertura, fecha, costo, limitaciones y uso posible. No es una lista de enlaces: es un documento que dice para qué sirve cada fuente y para qué no. Lo vas a reutilizar en casi todas las clases que siguen.

## Resultados de aprendizaje

Al terminar la clase podrás:

1. Clasificar una fuente como propia, de terceros o pública, y explicar qué control tienes sobre cada una.
2. Describir qué cuenta exactamente una fuente, con unidad, periodo y exclusiones.
3. Identificar al menos tres sesgos habituales en datos del libro y decir en qué dirección desvían.
4. Cruzar dos fuentes por título o por categoría sin mezclar definiciones incompatibles.
5. Registrar la procedencia de cada dato de modo que otra persona pueda reconstruirlo.
6. Decidir qué fuente es suficiente para una pregunta concreta y cuándo hay que decir «no lo sabemos».

## Por qué importa

Los errores más caros de una decisión editorial con datos no suelen estar en el cálculo. Están antes: en haber tomado un número que medía otra cosa. Una cifra de «ejemplares vendidos» puede significar libros que compró un lector, libros que salieron de la bodega hacia una librería o libros facturados a una distribuidora. Las tres cosas se llaman igual en una conversación y difieren mucho en una cuenta bancaria.

Además, cada fuente fue creada por alguien con un propósito. Un registro de ISBN existe para identificar publicaciones, no para decirte cuántos libros se venden. Un panel de ventas de librerías existe para informar a sus suscriptores sobre los canales que cubre, no sobre los que no cubre. Tu planilla existe para facturar y controlar inventario, y por eso puede no saber nada del lector. Si conoces el propósito de origen, sabes qué preguntas puede contestar.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Origen del dato | Alguien registra un hecho con una finalidad | La finalidad limita qué puedes concluir |
| Definición | Se fija qué se cuenta y qué no | Dos fuentes con el mismo nombre pueden no ser comparables |
| Cobertura | Se observa una parte del universo | Lo no observado no es cero |
| Actualidad | El dato tiene periodo y fecha de publicación | Un número viejo puede describir otro mercado |
| Sesgo | La forma de recoger desvía el resultado | Saber la dirección evita decisiones torcidas |
| Trazabilidad | Se anota de dónde salió cada cifra | Permite revisar, corregir y discutir |

## La idea, paso a paso

### Un dato es un hecho registrado por alguien

Un **dato** es el registro de un hecho: «el 3 de marzo salieron doce ejemplares del título tal hacia la librería tal». Para que exista hace falta que alguien haya decidido anotar ese hecho, con cierta unidad, en cierto momento y en cierto sistema. Lo que nadie anotó no está perdido en alguna parte esperando que lo encuentres: simplemente no existe como dato.

Esto tiene una consecuencia práctica inmediata. Cuando Lucía quiere saber cuántos lectores compraron su libro sobre faros, su planilla no puede responder. Registra lo que la editorial envió a la distribuidora. Entre ese envío y la mano del lector hay una cadena de hechos que otros registran, o no registran. Antes de buscar un número, pregúntate quién pudo haber presenciado el hecho que te interesa. Si la respuesta es «nadie que yo conozca», tienes un hueco de información, no un problema de búsqueda.

El dato crudo tampoco decide nada. Se convierte en **indicador** cuando lo transformas para comparar, y en apoyo de una decisión cuando lo pones frente a una pregunta. Esa cadena dato, indicador, decisión volverá en la clase siguiente. Aquí te ocupas del primer eslabón.

### Fuentes propias: lo que puedes auditar

Las **fuentes propias** son los registros que produce tu organización o tú como autor: facturas, guías de despacho, inventario, devoluciones recibidas, ventas en ferias, ventas directas desde tu web, suscripciones al boletín, consultas de lectores, presupuestos de imprenta.

Su gran virtud es que puedes revisarlas hasta el origen. Si una cifra te parece rara, puedes abrir la factura, contar cajas o preguntar a quien la digitó. Puedes decidir qué definición usar y mantenerla estable. Su gran debilidad es que solo ven lo que pasa por tus manos. Una editorial que vende casi todo a través de una distribuidora conoce muy bien lo que despacha y muy poco lo que ocurre después.

Ejemplo: Faro de Tinta vende en tres vías, la distribuidora, las ferias y su tienda en línea. En las dos últimas sabe cuándo se compró y a qué precio. En la primera sabe cuánto entregó y, meses después, cuánto le devolvieron. Si suma las tres cifras como «ventas», mezcla compras reales de lectores con existencias en tránsito. La solución no es renunciar a la planilla, sino separar las columnas y nombrarlas: **venta a lector** (ferias y web) y **entrega a canal** (distribuidora).

Contraejemplo: un autor autopublicado guarda capturas de pantalla de su panel de la plataforma y las llama «mis datos». No lo son del todo. Los produce la plataforma con sus definiciones; el autor no puede auditarlos ni corregirlos. Es una fuente de terceros a la que tiene acceso privilegiado.

Los datos propios también se degradan. Si dos personas escriben el título de formas distintas, «Faros del sur» y «Los faros del Sur», una tabla contará dos libros. Si alguien anota las devoluciones como ventas negativas y otra persona las anota en una hoja aparte, los totales no cuadran. La calidad de la fuente propia depende de reglas de registro escritas y respetadas.

### Fuentes de terceros: útiles y con letra pequeña

Las **fuentes de terceros** son datos que produce otra organización sobre hechos que también te afectan: informes de tu distribuidora, liquidaciones de una librería en consignación, paneles de ventas que algunas empresas venden por suscripción, informes de plataformas de autopublicación, estadísticas de tiendas en línea, estudios de consultoras, estadísticas de gremios.

El mecanismo es siempre el mismo: el tercero observa su parte del mundo y la entrega con sus propias reglas. Por eso debes pedir, o buscar, tres cosas. La **cobertura**: qué puntos de venta, países, formatos y canales incluye. La **definición**: si «venta» es el paso por caja, el pedido, el envío o el cobro. La **calidad del cálculo**: si la cifra es un conteo o una estimación construida a partir de una muestra.

Un panel de librerías, por ejemplo, puede registrar el paso por caja en una red de establecimientos. Será muy informativo sobre lo que ocurre en esa red y silencioso sobre ferias, ventas directas, librerías no adheridas y muchos canales digitales. Si tu libro se vende sobre todo en talleres y ferias, el panel dirá que casi no vende, y estará en lo correcto respecto de lo que observa y equivocado respecto de tu libro.

Las liquidaciones de consignación merecen atención propia. La librería informa periódicamente qué vendió. Si liquida cada tres meses, el dato de marzo te llega en abril o más tarde. Si no liquida, el silencio no significa que no haya vendido. Lucía aprende a marcar en su inventario, para cada librería, la fecha de la última liquidación recibida. Un título sin venta informada en una librería que no liquida desde hace ocho meses no es un título detenido: es un título sin información.

### Fuentes públicas: contexto amplio y con retraso

Las **fuentes públicas** son registros y publicaciones accesibles a cualquiera, producidos por bibliotecas, agencias de identificación, organismos estatales, cámaras del libro o institutos de estadística. Incluyen catálogos de bibliotecas nacionales, registros de ISBN, encuestas de consumo cultural, estadísticas de comercio exterior y estudios de organismos regionales dedicados al libro y la lectura.

Dan perspectiva. Permiten saber, por ejemplo, cuántos títulos se registran en una materia en un país. Sus límites son de dos tipos. Primero, miden lo que su mandato pide: un registro de ISBN cuenta identificadores asignados, que se asignan por publicación y por formato, así que un mismo texto en tapa blanda, EPUB y audiolibro puede aparecer varias veces. Además, hay obras que nunca pidieron ISBN y registros que corresponden a libros que no llegaron a publicarse. Segundo, se publican con retraso: la estadística de un año suele aparecer bien avanzado el siguiente, si no más tarde.

Cuando cruces títulos entre fuentes, el ISBN es tu mejor llave, porque identifica una publicación en un formato concreto. No identifica «la obra» en abstracto. Si sumas por ISBN, sumas formatos separados; si quieres ventas de la obra, tienes que agrupar tú y dejar escrita la regla.

![Tres capas anidadas de fuentes: datos propios en la base, datos de terceros en medio y datos públicos en el nivel exterior de contexto](../../../assets/diagramas/clases/42-01-1.svg)

La figura ordena las tres familias como capas: en el centro, lo que controlas; alrededor, lo que otros observan de tu actividad; fuera, el paisaje general. Sostiene una regla de trabajo: para decidir sobre un título concreto empiezas por dentro y usas las capas exteriores para situar el resultado. Deja de valer si la lees como una escala de calidad. Un dato propio mal registrado puede ser peor que una estadística pública bien documentada, y en algunas preguntas, como el tamaño de un segmento, la capa exterior es la única que sirve.

### Primarias, secundarias y el viaje del número

Además de propia, de terceros o pública, una fuente puede ser **primaria** (produjo el dato observando o registrando el hecho) o **secundaria** (lo recogió de otra y lo repite, resume o interpreta). Una nota de prensa que dice «el mercado creció» es secundaria respecto del informe que la originó.

El problema de las fuentes secundarias es que el número viaja perdiendo piezas. Primero se cae la unidad, luego el periodo, luego el país, y al final queda «el 30 % de los libros» sin que nadie sepa de qué libros, de dónde ni cuándo. La regla es sencilla y exigente: si vas a apoyar una decisión en una cifra, llega a la fuente primaria o declara que no llegaste. No copies un porcentaje desde un artículo que lo copió de otro.

Lucía encuentra la noticia sobre «el auge de la divulgación» y busca el informe citado. Si lo encuentra, anota qué midió, por ejemplo facturación o unidades, y en qué canales. Si no lo encuentra, escribe en el inventario: «cifra periodística sin fuente localizada; no usar para decidir». Esa línea tiene valor: evita que dentro de un mes alguien vuelva a traer el mismo número como si fuera nuevo.

### Qué cuenta exactamente: unidad, periodo y alcance

Toda cifra necesita tres apellidos. La **unidad**: ejemplares, ISBN, obras, dinero, personas, visitas. El **periodo**: de qué fecha a qué fecha. El **alcance**: qué territorio, canales y formatos abarca. Sin los tres, un número no es comparable con nada.

Mira estas dos frases inventadas: «Vendimos 600 en el año» y «La categoría registró 420 títulos». La primera no dice si son ejemplares entregados o vendidos a lector, ni si el año es calendario o de doce meses hacia atrás. La segunda no dice si son títulos nuevos o todos los disponibles, ni si incluye reediciones y formatos. Si divides una por otra obtienes un número que parece preciso y no significa nada.

Hay una trampa específica con las unidades monetarias. Una fuente puede informar el precio de venta al público con impuestos; otra, el ingreso neto del editor después del descuento de la librería. Comparar ambas infla o reduce tu resultado sin que cambie nada en la realidad. En la clase sobre economía de la industria verás cómo se reparte el precio; por ahora, anota siempre si una cifra en dinero es precio de tapa, ingreso del editor, margen o regalía.

### Cobertura: lo que no se observa no es cero

La **cobertura** es la porción del universo que la fuente observa. Si una fuente cubre una parte, tienes dos caminos: decir que tu resultado vale solo para esa parte, o estimar el resto con un supuesto explícito. Lo que no puedes hacer es tratar lo no observado como inexistente.

Imagina que el informe de la distribuidora muestra cero ventas de un título infantil en una ciudad. Puede ser que no haya vendido allí, o que la distribuidora no opere en esa ciudad, o que las librerías de allí compren directamente. Cada explicación lleva a una acción distinta. Antes de concluir «allí no interesa», pregunta: «¿podría esta fuente haber visto una venta allí si hubiera ocurrido?». Esta pregunta, muy simple, evita gran parte de los errores de cobertura.

La cobertura también es temporal. Un sistema que se implantó a mitad de año no tiene el primer semestre. Si comparas años completos con un año parcial, inventas una caída o un salto.

### Sesgos: la dirección del error

Un **sesgo** es una desviación sistemática: la fuente se equivoca más en una dirección que en otra, por la forma en que recoge. A diferencia del error aleatorio, no desaparece juntando más datos. Cuatro sesgos aparecen una y otra vez en el mundo del libro.

El **sesgo de canal** ocurre cuando solo ves un canal y lo tomas por el total. Favorece los libros que se venden bien en ese canal y castiga los de nicho.

El **sesgo de supervivencia** ocurre cuando analizas solo los títulos que siguen activos. Si borraste de la planilla los libros descatalogados, el promedio de tu catálogo parecerá mejor de lo que fue y tus pronósticos para una novedad saldrán optimistas.

El **sesgo de autoselección** aparece en reseñas, encuestas voluntarias y comentarios: responden quienes quieren responder, que suelen ser los muy satisfechos o los muy molestos. Sirven para descubrir problemas y motivos, no para estimar qué porcentaje de lectores piensa algo.

El **sesgo de definición cambiante** se produce cuando la fuente cambia qué cuenta: una plataforma redefine una métrica, una encuesta reformula una pregunta, tú empiezas a registrar las ventas de feria en otra columna. El salto en la serie es real en la tabla y falso en el mundo.

Saber la dirección es lo que hace útil al sesgo. Si tus reseñas en línea provienen sobre todo de lectores entusiastas de una comunidad, puedes usarlas para aprender qué valoran los fieles, no para anticipar cómo recibirá el libro un público nuevo.

![Secuencia de cinco preguntas sobre una fuente: quién la produce, qué cuenta, a quién cubre, cuándo y con qué sesgo](../../../assets/diagramas/clases/42-01-2.svg)

La secuencia de la figura es el interrogatorio mínimo que conviene hacer antes de copiar un número a tu inventario. Lo que muestra es que las preguntas van encadenadas: no puedes juzgar el sesgo si no sabes qué se cuenta ni a quién se cubre. Sostiene la idea de que una fuente se evalúa, no se cree. No vale como sello de aprobación: una fuente puede contestar las cinco preguntas con claridad y aun así ser irrelevante para lo que quieres decidir.

### Cruzar fuentes sin mezclar definiciones

Cruzar es juntar información de dos fuentes sobre la misma cosa. Para hacerlo necesitas una **llave** común (ISBN, título normalizado, código interno, fecha, territorio) y definiciones compatibles.

El ejemplo del temario es el de una editorial que compara sus lanzamientos con el registro de títulos nuevos del país para estimar su **cuota de títulos**. Supón, con cifras inventadas, que Faro de Tinta publicó 14 títulos de divulgación en un año y que, según el registro consultado, se asignaron ISBN a 420 publicaciones de esa materia. La cuenta directa es 14 / 420, aproximadamente 3,3 %. Antes de creerla, revisa: ¿los 14 son obras y los 420 son ISBN? Si cada obra de Faro salió en papel y en digital, serían 28 ISBN, y la cuota por ISBN sería 28 / 420, cerca de 6,7 %. Ninguna de las dos es «la» cuota hasta que declares la unidad. Además, cuota de títulos no es cuota de ventas: puedes publicar el 3 % de los títulos y vender mucho menos o mucho más.

La **triangulación** es usar dos o tres fuentes imperfectas para comprobar si apuntan en la misma dirección. Si la planilla, las liquidaciones y las consultas de lectores sugieren que un tema tiene demanda, la conclusión es más sólida que con una sola. No es una suma ni un promedio: es un contraste. Si discrepan, la discrepancia es información y conviene entenderla antes de elegir la que más te gusta.

### Costo, acceso y condiciones de uso

Una fuente tiene un costo, y no siempre es dinero. Puede costar una suscripción, horas de limpieza, una solicitud formal o el compromiso de no redistribuir. Algunos informes comerciales se venden con licencia que prohíbe publicar sus cifras. Algunas plataformas permiten descargar datos para uso propio y restringen otros usos. Lee las condiciones antes de citar una cifra en un informe que circulará, y anota la restricción en el inventario.

El costo también se compara con el valor de la decisión. Para decidir una tirada de trescientos ejemplares, pagar un estudio caro no tiene sentido: el estudio costaría más que el riesgo que reduce. Para un lanzamiento grande puede ser razonable. Escribe junto a cada fuente «qué decisión la justifica».

### Trazabilidad: la ficha de procedencia

La **trazabilidad** es la posibilidad de rehacer el camino desde una conclusión hasta el registro que la sostiene. Se consigue con un hábito barato. Cada vez que traigas un número, anota: fuente, documento o pantalla concreta, fecha de consulta, periodo medido, definición usada, transformación aplicada y quién lo hizo. Guarda una copia del archivo original sin tocar y trabaja en otra.

Con esto, cuando alguien pregunte «¿de dónde salió ese 3,3 %?», no tendrás que confiar en tu memoria. Y cuando descubras que una cifra estaba mal, sabrás qué conclusiones dependen de ella. La trazabilidad también protege contra la tentación de ajustar un número hasta que cuadre: si cada cambio deja huella, se ve.

### Calidad de la fuente: cinco cosas que revisar

Puedes puntuar cada fuente con una escala sencilla, sin convertirla en ciencia. **Exactitud**: ¿lo registrado coincide con lo ocurrido? Se comprueba con una muestra, por ejemplo veinte facturas contra la planilla. **Completitud**: ¿faltan filas o campos? **Consistencia**: ¿la misma cosa se escribe igual en todas partes? **Actualidad**: ¿sirve para la pregunta de hoy? **Accesibilidad**: ¿podrás volver a obtenerlo el año próximo, o dependes de una captura de pantalla?

![Cuatro cuadrantes que cruzan confianza alta o baja en una fuente con utilidad alta o baja para la pregunta planteada](../../../assets/diagramas/clases/42-01-3.svg)

El cuadro de la figura cruza confianza con utilidad y obliga a una decisión para cada fuente: apoyarse en ella, usarla como contexto, tratarla como indicio o descartarla. La conclusión que sostiene es que «confiable» y «útil» no son lo mismo: un catálogo de biblioteca puede ser muy exacto y no ayudarte en nada a decidir un precio. Deja de valer si la confianza se asigna por prestigio y no por comprobación. Además, la posición de una fuente cambia con la pregunta: la misma estadística es contexto para una decisión y base para otra.

### Saber decir «no lo sabemos»

La última habilidad de esta clase es la más incómoda. Habrá preguntas para las que ninguna fuente disponible alcanza. La respuesta correcta no es rellenar el hueco con la cifra más a mano, sino decir qué falta y qué costaría saberlo. «No tenemos datos de venta a lector en librerías; para tenerlos habría que pactar liquidaciones trimestrales con tres librerías» es una respuesta profesional. Lleva además a una acción.

Nada de esto exige parálisis. Se puede decidir con información incompleta, siempre que la incompletitud esté escrita y la decisión sea proporcionada: una tirada corta con posibilidad de reimprimir es una manera de decidir sin saber demasiado.

## Ejemplo guiado

### Caso: el inventario de Lucía para la pregunta del mar

Todo lo que sigue es ficticio y sirve para practicar el razonamiento.

**Paso 1: precisar la pregunta.** La pregunta original, «¿conviene otro libro de divulgación sobre el mar?», es demasiado abierta. Lucía la convierte en dos: «¿Cómo se comportaron nuestros títulos sobre temas marinos en los últimos 24 meses?» y «¿Qué sabemos de la oferta y la demanda de ese tema fuera de nuestros canales?». La primera se responde con fuentes propias; la segunda exige capas exteriores.

**Paso 2: listar lo que ya tiene.** Anota la planilla de ventas, las liquidaciones de consignación, el registro de ferias, la tienda en línea y el boletín. Para cada una escribe qué cuenta.

**Paso 3: examinar la primera fuente.** Antes, su planilla decía solo «ventas: 610». Después de revisar descubre que mezclaba entregas a la distribuidora con ventas directas. La ficha queda así:

> Fuente: planilla interna de movimientos. Tipo: propia, primaria. Unidad: ejemplares. Periodo: últimos 24 meses. Contiene: entregas a canal (480) y ventas a lector en ferias y web (130). Excluye: devoluciones pendientes de ingreso. Limitación: la entrega a canal no es venta. Uso: detectar ritmo de reposición; no sirve para estimar demanda por sí sola.

**Paso 4: examinar una fuente de terceros.** La librería «La Boya», inventada, liquida cada trimestre. La última liquidación es de hace siete meses. Lucía anota que sus cifras están desfasadas y agrega como acción pedir la liquidación pendiente antes del viernes.

**Paso 5: añadir contexto público.** Consulta el catálogo de la biblioteca nacional y el registro de ISBN para contar publicaciones sobre el tema. Anota que cuenta registros, no ventas, y que ha contado por título, agrupando formatos a mano.

**Paso 6: descartar.** La noticia sobre el «auge de la divulgación» no cita informe localizable. Va al inventario como descartada, con la razón.

**Paso 7: redactar la respuesta.** El antes habría sido: «Sí, el tema se mueve». El después es:

> «Con nuestros datos, los dos títulos marinos entregaron al canal 480 ejemplares y vendimos a lector 130 en 24 meses. No sabemos cuántos del canal llegaron a lectores porque falta una liquidación. El registro público muestra oferta existente en el tema, pero no ventas. Recomiendo pedir liquidaciones y decidir en un mes; si hay que decidir ahora, una tirada corta con posibilidad de reimpresión».

La respuesta es menos entusiasta y mucho más útil: dice qué se sabe, qué no y qué hacer.

### Caso breve: un autor y su panel

Tomás Vidal, autor ficticio, quiere saber si su libro de cuentos «funciona». Su panel de la plataforma muestra unidades y lecturas. No muestra quién compró ni por qué. Tomás añade dos fuentes: los correos que le escriben lectores, que sirven para entender motivos y están autoseleccionados, y el registro de ventas en mano de sus presentaciones. Anota que ninguna representa a «los lectores en general» y que, para su pregunta real, si le conviene reimprimir ejemplares para vender en talleres, la fuente decisiva es la tercera, la más modesta.

## Práctica

### Taller: inventario de diez fuentes

**Materiales.** Una hoja de cálculo o un archivo de texto, acceso a tus propios registros si los tienes, y conexión para revisar al menos tres fuentes públicas. Si no tienes datos propios, inventa una editorial y marca todo como ficticio.

**Tiempo.** Unos 90 minutos.

1. **Pregunta (10 min).** Escribe una decisión concreta que quieras apoyar, con verbo y plazo: «decidir antes de fin de mes si reimprimimos X».
2. **Lluvia de fuentes (15 min).** Anota al menos quince posibles fuentes sin filtrar. Incluye propias, de terceros y públicas.
3. **Selección (10 min).** Quédate con diez, procurando que haya al menos tres de cada familia.
4. **Fichas (30 min).** Para cada una registra: nombre, tipo (propia, terceros, pública; primaria o secundaria), qué cuenta y unidad, cobertura, periodo y fecha, costo de acceso, restricciones de uso, sesgo probable con su dirección y uso posible.
5. **Comprobación (15 min).** Elige una fuente propia y contrasta diez registros contra documentos originales. Anota cuántos coinciden.
6. **Clasificación (10 min).** Coloca las diez en el cuadro de confianza y utilidad y marca cuál usarás como base de tu pregunta.

**Entregables.** `inventario-fuentes.md` con la tabla de diez fuentes; `ficha-pregunta.md` con la decisión, la fuente base, las fuentes de contraste y lo que no sabes; y una copia sin modificar de cada archivo original que hayas usado.

Anota en la ficha si usaste un asistente de inteligencia artificial para proponer fuentes. Si lo hiciste, verifica que cada una exista y diga lo que se le atribuye: un asistente puede inventar organismos, informes y cifras con apariencia convincente.

## Ejercicios

### 1. Clasifica ocho fuentes

Clasifica como propia, de terceros o pública: factura de imprenta, panel de ventas por suscripción, catálogo de biblioteca nacional, informe de la distribuidora, encuesta de consumo cultural de un instituto estatal, formulario de tu web, reseñas en una tienda en línea, registro de ferias.

**Criterio de aceptación:** cada clasificación lleva una frase sobre qué control tienes. **Pista:** que un dato trate sobre tu libro no lo vuelve propio.

### 2. Los tres apellidos

Toma tres cifras sobre libros de una noticia o de un informe y reescríbelas con unidad, periodo y alcance. Si falta alguno, escribe «no informado».

**Criterio:** ninguna cifra queda usada si faltan dos de los tres. **Solución comentada:** «el digital creció un 12 %» podría ser facturación o unidades, de un año o de un trimestre; sin eso solo puedes citar que alguien lo afirmó.

### 3. Dirección del sesgo

Para cada situación indica hacia dónde se desvía el resultado: (a) promedias las ventas solo de títulos vigentes; (b) preguntas en tu boletín si volverían a comprar; (c) usas un panel de librerías para un libro que se vende en talleres.

**Criterio:** dirección y motivo. **Pista:** (a) infla el promedio, (b) infla la lealtad, (c) reduce la venta aparente.

### 4. Cuota con dos unidades

Una editorial ficticia publica 9 obras de poesía, cada una en papel y digital. El registro consultado anota 300 ISBN de poesía en el año. Calcula la cuota por ISBN y explica por qué no puedes calcular la cuota por obras con estos datos.

**Criterio:** 18 / 300 = 6 % por ISBN, y explicación de que el registro no agrupa obras. **Pista:** para la cuota por obras necesitarías saber cuántas obras hay detrás de los 300 identificadores.

### 5. Plan para un hueco

Describe un dato que necesitas y no existe en tus fuentes. Diseña una forma realista de empezar a recogerlo, con responsable, frecuencia y costo aproximado en tiempo.

**Criterio:** la propuesta es ejecutable en un mes y recoge solo lo necesario. **Pista:** piensa en el momento en que el hecho ocurre y quién está presente.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Se llama «venta» a todo lo que sale de bodega | No se distingue canal de lector | Separa columnas y nombra cada tipo de movimiento |
| Se cita un porcentaje sin saber de qué | Se copió una fuente secundaria | Busca el origen o declara que no se encontró |
| Se concluye «no interesa» por un cero | La fuente no cubre ese lugar o canal | Pregunta si podría haber observado la venta |
| Dos totales no cuadran | Definiciones o periodos distintos | Alinea unidad, fechas y devoluciones antes de comparar |
| El inventario es una lista de enlaces | Falta el uso y el límite de cada fuente | Añade qué contesta y qué no |
| Nadie puede reconstruir una cifra | No se anotó procedencia | Ficha de origen y copia sin tocar |

El error más grave es el del cero interpretado como ausencia de demanda, porque lleva a abandonar títulos o zonas sin haber mirado. El segundo es la cifra huérfana: circula en reuniones, se vuelve «sabida» y termina justificando una tirada. Frente a ambos, el remedio es el mismo: antes de usar un número, decir de dónde viene y qué no puede ver.

## Autoevaluación

**1. ¿Por qué el informe de tu plataforma de autopublicación no es, estrictamente, un dato propio?**

<details><summary>Respuesta</summary>

Porque lo produce la plataforma con sus definiciones y reglas de actualización. Tienes acceso a él, pero no puedes auditar el origen ni decidir qué cuenta. Conviene tratarlo como fuente de terceros y anotar la fecha de consulta.

</details>

**2. Una distribuidora informa cero ventas en una región. ¿Qué preguntas antes de concluir algo?**

<details><summary>Respuesta</summary>

Si la distribuidora opera allí, si el informe incluye todos los canales, qué periodo cubre y si las librerías de esa zona compran por otra vía. El cero solo significa ausencia de demanda si la fuente podía haber registrado una venta.

</details>

**3. ¿Qué diferencia hay entre una fuente primaria y una secundaria, y por qué importa?**

<details><summary>Respuesta</summary>

La primaria registró el hecho; la secundaria repite o interpreta. Importa porque al pasar de mano se pierden unidad, periodo y alcance. Para decidir conviene llegar al origen o declarar que no se llegó.

</details>

**4. ¿Cómo puede el sesgo de supervivencia afectar un pronóstico?**

<details><summary>Respuesta</summary>

Si los títulos comparables se eligen solo entre los que siguen en catálogo, se excluyen los que fracasaron y el promedio sube. La estimación para la novedad queda optimista.

</details>

**5. Divides los títulos publicados por tu editorial entre los ISBN registrados en el país. ¿Qué está mal?**

<details><summary>Respuesta</summary>

Las unidades no coinciden: títulos u obras frente a identificadores, que se asignan por publicación y formato. Hay que convertir ambas cifras a la misma unidad o no calcular la cuota.

</details>

**6. ¿Cuándo no vale la pena pagar por una fuente?**

<details><summary>Respuesta</summary>

Cuando su costo supera el riesgo que reduce o cuando no cubre los canales relevantes para la pregunta. Hay que escribir qué decisión justificaría el gasto.

</details>

**7. ¿Qué anotarías para que otra persona pueda reconstruir una cifra?**

<details><summary>Respuesta</summary>

Fuente, documento concreto, fecha de consulta, periodo medido, definición, transformaciones aplicadas, autor del cálculo y copia del original sin modificar.

</details>

**8. Las reseñas de tu libro son muy favorables. ¿Puedes afirmar que gusta a la mayoría de quienes lo compraron?**

<details><summary>Respuesta</summary>

No. Quienes escriben reseñas se eligen a sí mismos y suelen ser los más entusiastas o molestos. Sirven para conocer motivos y problemas, no proporciones.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Dato | data point | Registro de un hecho con una unidad y un momento. |
| Fuente propia | first-party source | Registro producido por tu organización o por ti. |
| Fuente de terceros | third-party source | Dato producido por otra organización sobre hechos que te afectan. |
| Fuente primaria | primary source | La que observó o registró el hecho. |
| Cobertura | coverage | Parte del universo que una fuente observa. |
| Sesgo | bias | Desviación sistemática en una dirección. |
| Sesgo de supervivencia | survivorship bias | Analizar solo lo que sigue existiendo y olvidar lo desaparecido. |
| Triangulación | triangulation | Contraste de varias fuentes independientes sobre una misma pregunta. |
| Trazabilidad | traceability | Posibilidad de reconstruir el origen de una cifra. |
| Consignación | consignment | Entrega en la que se paga lo vendido y se devuelve el resto. |

## Evidencia y criterio de aceptación

**Artefacto:** `inventario-fuentes.md` con diez fuentes y su ficha, acompañado de `ficha-pregunta.md`.

Lista de verificación:

- Hay al menos tres fuentes de cada familia: propias, de terceros y públicas.
- Cada fuente tiene unidad, cobertura, periodo, fecha de consulta, costo y restricción de uso.
- Cada fuente declara un sesgo probable y su dirección.
- Se comprobó una muestra de una fuente propia contra documentos.
- La ficha de pregunta dice qué fuente es base, cuáles contrastan y qué falta.
- Los datos inventados están marcados como tales.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Lista de enlaces o nombres sin definiciones ni límites |
| Suficiente | Diez fichas completas con uso y limitación, y una pregunta concreta |
| Sólido | Además, comprobación de muestra, sesgos con dirección, triangulación razonada y huecos con plan de recogida |

## Límites

Esta clase no enseña a calcular indicadores ni a analizar mercados; eso viene en las dos clases siguientes. Tampoco es una guía de proveedores: qué paneles, registros y organismos existen, qué cubren, cuánto cuestan y en qué condiciones se usan depende del país y cambia con el tiempo, así que debes verificar la vigencia antes de citar cualquiera.

Los datos de lectores y compradores pueden ser datos personales. Recoger, cruzar y conservar esos datos está sujeto a la ley aplicable; nada de lo aquí dicho es asesoría legal. La clase Ética y privacidad de datos se ocupa de esto.

Sobre accesibilidad: un inventario compartido debe poder leerse con un lector de pantalla. Usa tablas con encabezados, sin celdas combinadas, y no transmitas el nivel de confianza solo con colores. Sobre derechos: copiar un informe de pago en un documento que circula puede incumplir su licencia; resume y cita.

Sobre uso de IA: puede ayudar a redactar fichas o a proponer dónde buscar, pero no es fuente. Registra su uso y comprueba cada referencia.

### ¿Necesito diez fuentes de verdad para una editorial diminuta?

El número es un ejercicio para que exploren las tres familias. En el trabajo diario, tres o cuatro fuentes bien entendidas bastan para la mayoría de las decisiones.

### ¿Y si mis fuentes se contradicen?

No elijas la que te conviene. Revisa unidad, periodo y cobertura. Si la contradicción sigue, repórtala y decide con la prudencia que corresponda, por ejemplo con una apuesta reversible.

## Fuentes

- Agencia Internacional del ISBN, Manual del usuario del ISBN (edición vigente): respalda que las distintas formas de producto que se publican por separado llevan identificadores distintos (sugerida, no consultada en esta versión).
- CERLALC, Metodología común para explorar y medir el comportamiento lector, 2011: ejemplo de marco para producir datos comparables sobre lectura entre países (oficial, consultada el 2026-12-26 en la ficha de la publicación).
- Amazon KDP, ayuda sobre KDP Reports: respalda que una plataforma define sus propias métricas y plazos de actualización; verificar vigencia (oficial, consultada el 2026-12-26).
- Google Play Books Partner Center, ayuda sobre informes: respalda que los informes de ventas y de ingresos tienen definiciones y plazos distintos (oficial, consultada el 2026-12-26).
- Cámara Chilena del Libro y organismos equivalentes de cada país, estadísticas del libro y registros de ISBN: fuentes sectoriales para contexto de producción (sugerida, no consultada en esta versión).
- John B. Thompson, Merchants of Culture: contexto sobre la estructura de la edición comercial angloamericana (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Se apoya en Metadatos, identificadores y descubribilidad, porque el identificador es la llave para cruzar fuentes, y en Cadena de suministro, distribución y ventas, que explica por qué una entrega no es una venta. Prepara Análisis de mercado del libro y Ética y privacidad de datos.

La siguiente clase, Indicadores de ventas y rotación, toma los registros que acabas de inventariar y los convierte en números comparables: ventas netas, devoluciones, rotación, días de stock y margen. Llega a ella con al menos una fuente propia cuya definición puedas explicar sin dudar.

---

<div align="center">

**[← Clase 41.22 (otro bloque)](../../41/22/README.md) · [📘 Bloque 42](../../../partes/42-datos-analitica-y-economia-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 42.02 →](../../42/02/README.md)**

[⏮ Bloque 41](../../../partes/41-historia-del-libro-y-de-la-edicion.md) · [Bloque 43 ⏭](../../../partes/43-critica-y-teoria-literaria.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
