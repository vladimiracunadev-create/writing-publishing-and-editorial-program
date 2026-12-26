<div align="center">

# 📗 Clase 28.12 — Flujo de producción con XML

**Bloque 28 · Publicación científica y editorial académica · clase 12 de 30**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 28.11](../../28/11/README.md) · [📘 Bloque 28](../../../partes/28-publicacion-cientifica-y-editorial-academica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 28.13 →](../../28/13/README.md)**

[⏮ Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [Bloque 29 ⏭](../../../partes/29-revistas-y-publicaciones-seriadas.md)

</div>

---

**Roles que más usan esta parte:** [Divulgador/a científico](../../../roles/divulgador-cientifico.md) · [Editor/a académico y científico](../../../roles/editor-academico-cientifico.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md)

## Antes de empezar

En JATS XML: fundamentos marcaste un artículo breve: viste la cabecera, el cuerpo y la parte final, enlazaste citas con referencias y validaste el archivo. Quedó un objeto aislado, guardado en una carpeta. Una revista no funciona con objetos aislados. Funciona con un recorrido que se repite cada número, con varias personas, plazos y errores que aparecen en el momento menos cómodo.

El caso conductor es ficticio. La revista *Cuadernos de Cuencas* publica dos números al año. Ximena Antilef, su editora técnica, ha heredado un proceso que consiste en maquetar cada artículo en un programa de diseño, exportar el PDF, copiar y pegar el texto en la página web y escribir a mano los datos en los formularios de los directorios. El artículo de Tomasa Quilodrán sobre vegetación de orilla está por publicarse. Una semana antes, Ximena descubre que en el último número el resumen de la web no coincidía con el del PDF. Nadie supo cuál era el bueno.

Vas a diseñar un flujo en el que un único archivo XML sea la fuente de todas las salidas. Aprenderás a situar cada paso, a definir qué se comprueba antes de pasar al siguiente y a decidir qué hacer cuando algo falla. La evidencia será un diagrama de un flujo XML con entradas, validaciones y salidas y un caso probado.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar el principio de fuente única y las condiciones bajo las que se cumple de verdad.
2. Dibujar un flujo de producción con sus entradas, transformaciones, controles y salidas.
3. Comparar las estrategias de generar el XML al principio, a mitad o al final, con sus costos.
4. Definir puertas de control que distingan lo que puede comprobar un programa y lo que exige una persona.
5. Probar el flujo con una corrección real y demostrar que todas las salidas cambian.
6. Registrar versiones de manera que se pueda reconstruir qué se publicó y cuándo.
7. Estimar la inversión inicial y decidir qué parte automatizar primero.

## Por qué importa

El recorrido de Ximena tiene tres copias del mismo contenido: la maqueta, la página web y los formularios. Cada copia es una oportunidad de divergencia. Cuando algo se corrige en una y no en las otras, el artículo deja de ser una cosa y pasa a ser tres versiones parecidas. Quien lee el PDF y quien lee la web pueden citar frases distintas. Y la base de datos, que recibe los metadatos una vez, seguirá mostrando lo que se envió aunque el sitio diga otra cosa.

Un flujo con XML como origen no elimina el trabajo ni los errores. Cambia dónde viven. Un error en la fuente se propaga a todo, lo que parece malo, pero significa que corregirlo una vez lo corrige en todas partes. Esa es la promesa. Para cumplirla hace falta disciplina, herramientas y una decisión explícita sobre quién puede cambiar qué.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Fuente única | Todas las salidas derivan de un archivo | Evita versiones que se contradicen |
| Transformación | Un programa convierte XML en otro formato | Permite PDF, HTML y EPUB sin reescribir |
| Puertas de control | Condiciones para avanzar al paso siguiente | Detectan errores cuando son baratos |
| Versionado | Se conserva cada estado publicado | Permite responder qué decía el artículo |
| Depósito | Envío de metadatos y texto a servicios | Hace que el artículo se encuentre y se conserve |

## La idea, paso a paso

### Qué significa que salgan varios productos de un archivo

Un **flujo de producción** es la secuencia de pasos, con sus responsables y condiciones, que convierte un manuscrito aceptado en publicación. En un flujo con XML como **fuente única** (en inglés se habla de *single source publishing*), existe un archivo que contiene la versión de referencia del texto y sus metadatos, y las demás formas se producen a partir de él.

Las salidas habituales son tres. El **PDF** imita una página: conserva la composición, se imprime bien y es cómodo para citar por número de página. El **HTML** se adapta a la pantalla, admite enlaces y suele ser lo más accesible si está bien hecho. El **EPUB** sirve para lectores electrónicos y reacomoda el texto según el tamaño de letra que elija quien lee. A ellas se suma el envío de metadatos o del XML completo a servicios externos.

La diferencia con copiar y pegar es la dirección. En el método de Ximena, las salidas se alimentan unas a otras: la web copia del PDF, el formulario copia de la web. En el flujo con fuente única, todas descienden del mismo origen y ninguna es madre de otra. Si detectas una errata en la web, no la corriges en la web.

**Contraejemplo.** Una revista produce un XML cada número para cumplir con un directorio, pero la maqueta del PDF se hace aparte, a partir del documento del procesador de texto. Tiene XML y no tiene fuente única. Los dos archivos pueden discrepar tanto como antes, y además hay que mantener ambos.

### Las transformaciones

Para pasar del XML a una salida se usa una **transformación**: un conjunto de reglas que dice, para cada elemento, qué producir. El lenguaje clásico para escribirlas es XSLT (también del W3C). Una regla podría decir: el elemento `article-title` se convierte en el encabezado principal de la página web; cada `sec` produce una sección con su encabezado del nivel que corresponda según su profundidad; cada `fig` produce una figura con su pie y su texto alternativo.

Para el PDF hay varios caminos. Uno transforma el XML en un formato de composición de páginas; otro genera HTML y usa las propiedades de CSS para medios impresos; otro importa el XML en un programa de maquetación con estilos asignados a cada elemento. Ninguno es superior en abstracto. El primero es muy automatizable y exige conocimiento especializado. El segundo aprovecha habilidades web. El tercero permite retoques finos y arriesga la fuente única, porque el retoque vive en la maqueta.

No necesitas escribir transformaciones para diseñar un flujo, pero sí saber qué pueden y qué no. Una transformación no adivina. Si el XML no dice que un párrafo es una cita extensa, la salida no lo sangrará. Si las figuras no tienen texto alternativo, la web tampoco. La calidad de las salidas tiene como techo la calidad del marcado.

También hay contenidos que se resisten. Una tabla muy ancha puede verse bien en el PDF apaisado y desbordar la pantalla de un teléfono. Una fórmula compleja puede romperse en EPUB. Cada salida necesita reglas propias y revisión propia; fuente única no significa revisión única.

### El mapa del flujo

![Siete pasos en secuencia desde el manuscrito aceptado hasta el depósito en índices, pasando por marcado, validación, salidas y revisión de pruebas](../../../assets/diagramas/clases/28-12-1.svg)

La secuencia muestra un diseño habitual en que la corrección precede al marcado y las pruebas de autor vienen después de generar las salidas. Sostiene una idea: cada etapa recibe algo cerrado por la anterior y entrega algo verificable. Deja de valer como receta si tu revista marca desde el envío o si no hay pruebas de autor, casos en los que cambian los puntos de control, no el principio.

Para dibujar tu propio flujo, escribe en cada paso cuatro cosas: **qué entra**, **qué se hace**, **quién lo hace** y **qué condición permite avanzar**. Sin la cuarta, el diagrama es un dibujo bonito. Con ella, es un procedimiento. «Marcado: entra el texto corregido; la proveedora externa lo marca; avanza si valida contra el esquema y el inventario coincide» dice mucho más que una caja con la palabra «XML».

### Cuándo nace el XML

La decisión de diseño con más consecuencias es el momento del marcado.

![Tres estrategias comparadas según el momento en que se produce el XML: al principio, a mitad del proceso o al final](../../../assets/diagramas/clases/28-12-2.svg)

La comparación ordena tres estrategias. Sostiene que ninguna es gratis: marcar pronto adelanta esfuerzo y protege la coherencia; marcar tarde aplaza la inversión y multiplica copias. No dice cuál elegir, porque depende del volumen de artículos, de las habilidades disponibles y de cuántos cambios tardíos tolera la revista.

**XML al principio.** El manuscrito se convierte a XML apenas se acepta, o incluso antes, y la corrección se hace sobre él. La ventaja es que no hay traspasos posteriores. La dificultad es que correctoras y autoras deben trabajar sobre un formato que no conocen o con un editor que se lo oculte.

**XML a mitad.** Se corrige en el procesador de texto, que todos saben usar, y se marca cuando el texto está estable. Desde ahí, todo cambio se hace en el XML. El punto delicado es la frontera: debe quedar escrito que, a partir del marcado, el documento del procesador ya no se toca.

**XML al final.** Se maqueta el PDF y luego alguien extrae el contenido y lo marca. Suele nacer de una exigencia tardía de un directorio. El proceso funciona, pero es frágil: la extracción desde PDF puede perder guiones, mezclar columnas, convertir ligaduras en símbolos extraños y deshacer tablas. Y la fuente real sigue siendo la maqueta.

### Puertas de control

Una **puerta de control** es una condición que debe cumplirse para pasar de etapa. Conviene distinguir tres clases.

Las **automáticas** las ejecuta un programa: el XML está bien formado, valida contra el esquema, todos los `rid` apuntan a un `id`, los archivos gráficos referidos existen, las imágenes tienen la resolución mínima pedida. Son baratas, repetibles y ciegas al sentido.

Las **mixtas** usan un programa para señalar y una persona para decidir: un comprobador de enlaces indica que una dirección no responde; alguien determina si cambió o si el servidor estaba caído. Un informe de nombres con un solo apellido sugiere revisar, no corregir.

Las **humanas** requieren juicio: el pie de la figura describe lo que la figura muestra, el texto alternativo sirve, la afiliación es la que la autora declaró, el resumen de la web es el mismo del PDF y ambos dicen lo que dice el artículo.

El criterio de diseño es comprobar cada cosa lo antes posible. Un permiso de figura que falta se resuelve con un correo antes del marcado; después de publicar, es un problema público. Y ninguna puerta debe poder saltarse sin dejar rastro. Si la prisa obliga a avanzar con un punto pendiente, se anota quién lo decidió, por qué y cuándo se revisará.

### Las pruebas de autor

Las **pruebas** son la versión compuesta que se envía a la autora antes de publicar. Sirven para detectar errores introducidos en producción, no para reescribir el artículo. Esa distinción debe estar escrita, porque si la autora añade un párrafo en pruebas, lo que se publica ya no es lo que se revisó.

Los cambios de la autora vuelven al XML. Si ella anota en el PDF, alguien traslada cada anotación a la fuente y regenera. Lo cómodo es corregir en la maqueta; ahí se rompe la fuente única y el problema aparecerá en la próxima salida.

Hay un caso límite frecuente: la corrección que afecta el sentido. Si Tomasa descubre en pruebas que una cifra de la tabla principal estaba mal, no basta con cambiarla. El editor debe saberlo, comprobar si cambia las conclusiones y decidir si se necesita nueva revisión.

### Corregir en la fuente

![Ciclo de cuatro pasos ante un error detectado: corregir en el XML, volver a validar, regenerar las salidas y comprobar el resultado](../../../assets/diagramas/clases/28-12-3.svg)

El ciclo muestra el recorrido de toda corrección. La conclusión que sostiene es que un cambio no termina cuando se escribe: termina cuando se comprueba en las salidas y se registra. Deja de valer para retoques puramente visuales, como una línea huérfana en el PDF, que se resuelven en las reglas de composición y no en el contenido; aun así, conviene anotarlos para que no se pierdan al regenerar.

### Versiones y registro

Un flujo serio responde en cualquier momento a la pregunta: ¿qué decía el artículo el día que se publicó? Para eso se guardan los estados. No hace falta una herramienta sofisticada; hace falta una convención. Un sistema de control de versiones guarda cada cambio con su autor, fecha y mensaje. Una carpeta por versión publicada, con un nombre ordenable y un archivo de registro, también sirve si se respeta.

Cada entrada del registro dice qué cambió, por qué, quién lo pidió y quién lo hizo. «Arreglos varios» no es un registro. «Se corrige el volumen en la tercera referencia, detectado por la autora en pruebas» sí.

Después de publicar, las reglas cambian. Un error sustantivo no se sustituye en silencio: se comunica con un aviso, como verás en Retractaciones y correcciones. El XML corregido y el aviso quedan relacionados, y la versión anterior se conserva.

### Depósito y distribución

La última etapa envía el resultado fuera. Los metadatos van a la agencia de registro del identificador, si la revista usa DOI; el texto o los datos descriptivos van a directorios e índices; una copia puede ir a un archivo de preservación. Cada destino pide su formato y sus campos, y sus requisitos cambian: verifica la documentación vigente antes de automatizar.

El depósito es un traspaso, y todo traspaso puede fallar en silencio. Comprueba la recepción: que el identificador resuelve a la página correcta, que el directorio muestra el título y los nombres bien escritos, que las tildes no llegaron convertidas en signos extraños. La codificación de caracteres es un punto clásico de fallo entre sistemas.

### Qué entra al flujo

Casi todos los tropiezos de la producción nacen en la entrada. Un flujo necesita definir qué es un paquete completo antes de aceptarlo. Para un artículo suele incluir el texto en su versión aceptada, las figuras como archivos separados y no pegadas en el documento, las tablas como tablas, la lista de autores con sus afiliaciones confirmadas, las declaraciones de financiación y conflictos, los permisos de material ajeno y el resumen en las lenguas que pida la revista.

La figura pegada dentro del documento es el caso típico. El procesador de texto puede haberla reducido y comprimido sin avisar. Si producción la extrae de ahí, obtendrá una versión degradada, y el problema aparecerá cuando ya no quede tiempo para pedir el original. Pide los archivos por separado desde el envío y revísalos al recibirlos.

El paquete de entrada tiene además una función de acuerdo. Cuando la autora entrega y la editora confirma que está completo, ambas saben desde dónde se empieza. Todo lo que llegue después es un cambio, con su costo y su registro, y no una pieza que simplemente faltaba.

### Quién puede tocar qué

Un flujo con fuente única necesita decidir permisos. Si cualquiera puede abrir el XML y arreglar algo, la fuente única se convierte en una fuente única llena de cambios que nadie recuerda. Conviene que haya una persona responsable del archivo en cada momento, que entregue la posta de forma explícita: de la proveedora a la editora técnica, de la editora técnica a quien publica.

El problema de dos personas editando a la vez es real y silencioso. Una guarda su versión, la otra guarda la suya encima y el primer cambio desaparece sin dejar huella. Un sistema de control de versiones avisa del choque; una convención sencilla, como anunciar en un canal común quién tiene el archivo, lo previene en equipos muy pequeños.

También hay que decidir qué ocurre con las herramientas que ocultan el XML. Algunos editores muestran el texto como en un procesador y guardan las etiquetas por detrás. Facilitan el trabajo de correctoras y autoras, pero no eliminan la necesidad de que alguien mire la estructura de vez en cuando, porque un texto puede verse bien y haber perdido una marca.

### El calendario del número

Un flujo también es un reloj. Las etapas tienen duración y dependencias: no se generan pruebas sin marcado, no se deposita sin publicar. Si el número tiene fecha, se calcula hacia atrás: publicación, depósito, aprobación de pruebas, envío de pruebas, marcado, corrección, cierre de originales.

Las esperas externas son las que más descuadran. Una autora que tarda en aprobar, un permiso que no llega, una proveedora con cola. Por eso conviene fijar plazos explícitos y prever qué pasa si se incumplen: el artículo pasa al número siguiente o se publica en línea por adelantado, según lo que permita la política de la revista. Decidirlo antes evita negociar bajo presión, que es cuando se saltan las puertas de control.

Publicar artículos a medida que están listos, sin esperar el número completo, reduce los atascos, pero cambia cosas: la paginación, la forma de citar y la fecha que figura en los metadatos. Si la revista lo adopta, el XML debe poder actualizarse cuando el artículo se asigne a un número, y ese cambio debe seguir el mismo ciclo que cualquier corrección.

### Cuando el flujo falla

Todo flujo tiene un mal día: la proveedora entrega un archivo que no valida, la herramienta que genera el PDF deja de funcionar tras una actualización o el directorio rechaza un envío sin explicar por qué. Conviene haber decidido de antemano qué se hace.

Primero, aislar. Si una salida falla, comprueba si falla también con un artículo anterior que funcionaba. Si ese también falla, el problema está en la herramienta; si no, está en el archivo nuevo. Segundo, no parchear en la salida para cumplir el plazo sin anotarlo. Si no queda más remedio que retocar un PDF a mano, se registra, se abre una tarea para llevar el cambio a la fuente y se marca ese PDF como excepción. Tercero, conservar la última configuración que funcionaba: plantillas, reglas de transformación y versiones de programas. Poder volver atrás convierte una crisis en una molestia.

Después del mal día, dedica media hora a preguntar qué puerta habría detectado el problema antes. A veces la respuesta es añadir un control; otras, quitar uno que todos se saltan porque no sirve.

### La inversión inicial

El obstáculo real es el costo de empezar: escribir o adaptar transformaciones, diseñar plantillas, aprender, probar. Para una revista pequeña puede parecer desproporcionado. La respuesta sensata no es todo o nada. Puedes empezar por lo que más duele: generar los metadatos y la página web desde el XML y dejar el PDF para después. O usar una plataforma que incluya parte de la conversión. O encargar el marcado y mantener en casa los controles.

Para decidir, mide antes. Cuenta cuántas veces se copia cada dato, cuántas horas consume cada número y qué errores se publicaron en el último año. Con esos datos propios, por modestos que sean, la conversación deja de ser sobre gustos. Recuerda que también hay un costo de mantenimiento: las normas cambian, las herramientas se actualizan y alguien debe saber arreglar la transformación cuando la persona que la escribió se haya ido.

## Ejemplo guiado

El caso es ficticio. Ximena decide probar el flujo con el artículo de Tomasa antes de aplicarlo al número completo.

**Paso 1: escribir el flujo actual.** Dibuja lo que ocurre hoy, sin mejorarlo: documento aceptado, maqueta, PDF, copia a la web, formularios. Marca con un punto rojo cada copia manual. Son cuatro: título y resumen a la web, datos a dos formularios, referencias a la página. El dibujo le muestra por qué el resumen divergió: se corrigió en la maqueta después de copiarlo a la web.

**Paso 2: elegir el momento del marcado.** La correctora trabaja en procesador de texto y no habrá recursos para cambiarlo este año. Elige XML a mitad. Escribe la regla de frontera: «Una vez que el texto entra a marcado, el documento corregido se archiva como referencia y no se modifica. Todo cambio posterior se hace en el XML».

**Paso 3: definir puertas.** Antes de marcar: figuras en su formato final, permisos en la carpeta, nombres y afiliaciones confirmados por las autoras. Después de marcar: validación, inventario coincidente. Antes de publicar: pruebas aprobadas, resumen idéntico en todas las salidas, texto alternativo revisado.

**Paso 4: probar con un error.** Aquí está el caso probado. Tomasa, al leer las pruebas, avisa de que un tramo del río aparece como «tramo 6» en el texto y como «tramo 8» en la tabla. La primera reacción de Ximena es abrir la maqueta. Se detiene. Sigue el ciclo: busca el dato en la libreta de campo que le envía Tomasa, confirma que es el ocho, corrige en el XML, valida, regenera PDF y HTML, y compara ambos. Descubre algo más: el texto alternativo de la figura también menciona el tramo seis. Nadie lo habría visto en el PDF, porque el texto alternativo no se imprime.

**Paso 5: registrar.** Anota: «Corrección de número de tramo en párrafo de resultados y texto alternativo de la figura 1. Solicitada por la autora en pruebas. Verificada contra libreta de campo. Sin efecto en conclusiones, según la autora y el editor».

**Paso 6: repetir con un caso incómodo.** Ximena no se queda con la prueba fácil. Toma un segundo artículo del número, inventado como el primero, que tiene una ecuación y un nombre de autora con dos apellidos y una partícula. Lo pasa por el mismo recorrido. La ecuación se ve bien en el PDF y aparece como imagen sin descripción en la web. El nombre queda ordenado por la partícula en el envío al directorio. Ninguno de los dos problemas lo habría mostrado el primer artículo. Anota ambos, corrige el nombre en la fuente tras preguntar a la autora y deja la ecuación como requisito pendiente para la proveedora.

La lección es que un caso probado no es una garantía general. Elige los casos de prueba por lo que puede fallar: el artículo con más tablas, el de nombres más complejos, el que tiene material en otra lengua.

**Antes y después.** Antes, la corrección habría ocurrido en la maqueta, el PDF quedaría bien y la web seguiría con el error. Después, las salidas coinciden y queda constancia de por qué cambió. La prueba no demuestra que el flujo sea infalible: demuestra que un cambio se propaga y que alguien supo dónde buscar.

**Lo que Ximena anota como pendiente.** La tabla principal se ve mal en el teléfono. La regla de transformación no prevé tablas anchas. No la arregla retocando el HTML a mano; abre una tarea para ajustar la transformación y, mientras tanto, documenta la limitación.

## Práctica

**Taller: diseña y prueba un flujo.** Duración orientativa: tres horas.

**Materiales.** El archivo `articulo-breve.xml` de la clase anterior; una herramienta que convierta XML en HTML (puede ser una hoja XSLT sencilla, un conversor disponible o, si no puedes ejecutar nada, una simulación a mano muy rigurosa); un programa de diagramas o papel; un editor de texto.

**Pasos.**

1. (30 minutos) Dibuja `flujo-actual.md`: cómo se produciría hoy tu artículo sin fuente única. Señala cada copia manual.
2. (40 minutos) Diseña `flujo-xml.md` con un diagrama y, por cada paso, entrada, acción, responsable y condición de avance.
3. (20 minutos) Escribe la lista de controles en `controles.md`, separados en automáticos, mixtos y humanos.
4. (40 minutos) Genera al menos dos salidas desde tu XML. Si simulas, escribe la regla aplicada a cada elemento.
5. (30 minutos) Caso probado: pide a otra persona que señale un error en una salida. Corrige en la fuente, regenera y compara. Documenta en `caso-probado.md` qué cambió en cada salida.
6. (20 minutos) Escribe en media página qué automatizarías primero y por qué, con los datos de tu propio conteo de copias.

**Entregables.** `flujo-actual.md`, `flujo-xml.md`, `controles.md`, `caso-probado.md`.

Si no logras ejecutar ninguna transformación, dilo en el informe. Una simulación honesta vale; un resultado inventado no.

## Ejercicios

**1. Contar copias (básico).** Describe un proceso real que conozcas, aunque no sea editorial, en el que el mismo dato se escriba en varios lugares. *Criterio:* identificas el origen legítimo del dato y cada copia. *Pista:* pregunta qué ocurre si el dato cambia mañana.

**2. Puertas con condición (básico).** Convierte estas etapas en puertas verificables: «revisar figuras», «mirar referencias», «aprobar el PDF». *Criterio:* cada condición se puede responder con sí o no y tiene responsable. *Solución comentada:* «revisar figuras» podría ser «cada figura tiene archivo en el formato pedido, texto alternativo y permiso archivado».

**3. Elegir el momento (intermedio).** Para una revista con cuatro artículos al año y otra con doscientos, recomienda cuándo generar el XML. *Criterio:* la recomendación usa volumen, habilidades y cambios tardíos, y dice qué dato te haría cambiar de opinión. *Pista:* la frecuencia cambia cuánto se amortiza la inversión.

**4. Corrección tardía (intermedio).** Una autora pide añadir dos referencias en pruebas. Escribe la respuesta y el procedimiento. *Criterio:* distingue error de producción y cambio de contenido, e indica quién decide. *Solución comentada:* no lo decide quien maqueta; el editor valora si el cambio altera lo revisado.

**5. Fallo silencioso (avanzado).** Diseña una comprobación que detecte que un depósito llegó incompleto o con caracteres dañados. *Criterio:* dice qué se consulta, cuándo, contra qué y qué se hace si falla. *Pista:* compara el dato de origen con lo que muestra el destino, no con lo que creíste enviar.

**6. Plan de salida (avanzado).** La persona que escribió las transformaciones deja la revista. Redacta el documento que debería haber dejado. *Criterio:* otra persona con conocimientos básicos podría generar el próximo número. *Solución comentada:* versiones de herramientas, pasos en orden, ejemplo de entrada y salida esperada, problemas conocidos.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| PDF y web discrepan | Se corrigió en una salida | Prohíbe editar salidas y regenera desde la fuente |
| El proveedor entrega y nadie revisa | No hay criterios de aceptación | Define puertas y un inventario de comparación |
| Cambios que reaparecen | Se retocó la maqueta y luego se regeneró | Lleva el cambio a la fuente o a las reglas |
| Nadie sabe qué versión se publicó | No hay registro | Conserva cada estado publicado con fecha y motivo |
| Todo se atasca al final | Permisos y nombres se piden tarde | Adelanta esas comprobaciones al inicio |
| La web es ilegible en teléfonos | La salida no se probó aparte | Revisa cada formato en su contexto de uso |
| El índice muestra signos extraños | Problema de codificación al depositar | Verifica en el destino y declara UTF-8 |

El error más grave es confundir tener un XML con tener un flujo. El archivo es una pieza; el flujo incluye la regla de dónde se corrige. Sin esa regla, la revista paga el costo del marcado y conserva el problema que quería resolver. El segundo es automatizar un proceso confuso: un programa ejecutará la confusión con gran rapidez. Primero se entiende y se escribe el recorrido; después se automatiza.

## Autoevaluación

**1. ¿Qué es la fuente única?**

<details><summary>Respuesta</summary>

Un archivo de referencia del que derivan todas las salidas, de modo que las correcciones se hacen en él y se propagan al regenerar.

</details>

**2. ¿Basta con entregar un XML a un directorio para tenerla?**

<details><summary>Respuesta</summary>

No. Si el PDF y la web se producen por otro camino, existen dos orígenes que pueden discrepar.

</details>

**3. ¿Qué puede comprobar un validador y qué no?**

<details><summary>Respuesta</summary>

Puede comprobar la forma y las reglas del esquema, y con reglas adicionales, algunos enlaces o archivos. No puede saber si los datos son verdaderos ni si el texto alternativo sirve.

</details>

**4. ¿Qué riesgo tiene generar el XML desde el PDF final?**

<details><summary>Respuesta</summary>

La extracción puede dañar guiones, columnas, caracteres y tablas, y la maqueta sigue siendo la fuente real, así que las divergencias persisten.

</details>

**5. Una autora corrige una cifra importante en pruebas. ¿Qué haces?**

<details><summary>Respuesta</summary>

Avisar al editor, verificar el dato, decidir si afecta las conclusiones o exige nueva revisión, corregir en la fuente, regenerar y registrar.

</details>

**6. ¿Qué cuatro datos debe tener cada paso del diagrama?**

<details><summary>Respuesta</summary>

Qué entra, qué se hace, quién lo hace y qué condición permite avanzar.

</details>

**7. ¿Cómo comprobarías un depósito?**

<details><summary>Respuesta</summary>

Consultando el destino después del envío: que el identificador resuelve, que título, nombres y caracteres se ven bien y que los campos coinciden con la fuente.

</details>

**8. Una revista pequeña no puede automatizar todo. ¿Por dónde empieza?**

<details><summary>Respuesta</summary>

Por lo que genera más copias y errores según su propio registro, a menudo metadatos y web, dejando el resto para una etapa posterior con la frontera claramente escrita.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Flujo de producción | production workflow | Secuencia de pasos, responsables y condiciones hasta publicar |
| Fuente única | single source publishing | Todas las salidas derivan de un mismo archivo |
| Transformación | transformation | Reglas que convierten un formato en otro |
| XSLT | XSL Transformations | Lenguaje del W3C para transformar documentos XML |
| Puerta de control | quality gate | Condición que debe cumplirse para avanzar |
| Pruebas | proofs | Versión compuesta que se revisa antes de publicar |
| Depósito | deposit | Envío de texto o metadatos a un servicio externo |
| Control de versiones | version control | Registro de cambios con autor, fecha y motivo |
| Codificación | character encoding | Forma en que las letras se guardan como números |
| Preservación | preservation | Conservación del contenido a largo plazo |

## Evidencia y criterio de aceptación

La evidencia es un **diagrama de un flujo XML con entradas, validaciones y salidas y un caso probado**.

Lista de verificación:

- El diagrama muestra un único origen para las salidas.
- Cada paso tiene entrada, acción, responsable y condición de avance.
- Los controles están separados según los ejecute un programa o una persona.
- El caso probado muestra un error, la corrección en la fuente y el efecto en cada salida.
- Hay un registro de versión comprensible para un tercero.
- Se declaran las limitaciones conocidas y lo que aún es manual.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | El diagrama es una lista de cajas sin condiciones, o no hay prueba |
| Suficiente | Hay fuente única, controles y un caso probado con al menos dos salidas |
| Sólido | Además registra versiones, prevé fallos de depósito y justifica qué automatizar primero |

## Límites

La clase describe el diseño general, no una herramienta concreta. Cada plataforma y cada proveedor resuelven las transformaciones a su manera, y algunas ofertas anuncian conversión automática que funciona bien solo con documentos muy disciplinados. Pide una prueba con tus propios artículos antes de comprometerte, y verifica vigencia y condiciones de cualquier servicio comercial.

No todas las publicaciones necesitan este flujo. Una obra única, con diseño muy elaborado y sin necesidad de varios formatos, puede no justificarlo. Los libros ilustrados o la poesía con disposición visual significativa plantean problemas que una transformación general no resuelve.

Las herramientas de inteligencia artificial pueden ayudar a convertir o a sugerir marcado, pero introducen un riesgo particular en un flujo automatizado: un dato inventado o un párrafo alterado se propagará a todas las salidas. Cualquier paso que use IA necesita comparación con el original y declaración según la política de la revista. Tampoco debe enviarse material inédito a servicios externos sin autorización.

La accesibilidad debe ser una puerta de control y no un retoque final: estructura correcta, texto alternativo útil, tablas navegables. Los derechos de figuras y textos se verifican antes de producir; lo jurídico depende de la ley aplicable y esto no es asesoría legal.

### ¿Qué hago con los números antiguos?

No hace falta convertirlos todos para empezar. Aplica el flujo desde un número determinado y deja constancia de cuál. Convertir el archivo histórico es un proyecto distinto, con su propio presupuesto y su propio control, porque sus originales suelen ser solo PDF o papel escaneado y el riesgo de introducir errores es alto. Si decides hacerlo, prioriza lo que más se consulta y compara cada artículo convertido con su versión publicada, que sigue siendo la referencia de lo que se dijo.

### ¿Y si mi revista usa una plataforma que ya genera todo?

Aprovecha lo que hace, pero averigua de dónde salen sus salidas. Si el HTML y el PDF se suben por separado, la plataforma no garantiza que coincidan: el control sigue siendo tuyo.

## Fuentes

- NISO, ANSI/NISO Z39.96-2024, *JATS: Journal Article Tag Suite*, versión 1.4. Respalda el formato fuente del flujo. (sugerida, no consultada en esta versión)
- World Wide Web Consortium, *XSL Transformations (XSLT)*, recomendación. Respalda la existencia de un lenguaje normalizado de transformación. (sugerida, no consultada en esta versión)
- World Wide Web Consortium, *EPUB* y *Web Content Accessibility Guidelines*. Respaldan los requisitos de las salidas adaptables y accesibles. (sugerida, no consultada en esta versión)
- Public Knowledge Project, documentación de Open Journal Systems. Respalda cómo una plataforma gestiona envíos, producción y publicación; la función concreta depende de la versión. (sugerida, no consultada en esta versión)
- Crossref, documentación sobre registro de metadatos y DOI. Respalda el depósito de metadatos asociados a identificadores. (sugerida, no consultada en esta versión)
- JATS4R, recomendaciones de uso. Respalda la conveniencia de marcar de forma que otros puedan reutilizar. (sugerida, no consultada en esta versión)

## Conexiones y siguiente paso

Esta clase continúa JATS XML: fundamentos y se apoya en Plataformas editoriales: OJS y otras, que alojan buena parte del recorrido. Prepara Indexación: Scopus, Web of Science, DOAJ, SciELO, Redalyc, porque los metadatos que salen de tu flujo son los que esos servicios leen, y Retractaciones y correcciones, donde el registro de versiones deja de ser una comodidad y pasa a ser una obligación ante los lectores. Se relaciona con Digital publishing, EPUB y accesibilidad en la producción de salidas adaptables.

La siguiente clase, Citas, referencias y gestores bibliográficos, mira de cerca una pieza del XML que has visto pasar: la lista de referencias. Allí aprenderás a construirla bien desde que investigas, para no arreglarla en la última noche antes de publicar.

---

<div align="center">

**[← Clase 28.11](../../28/11/README.md) · [📘 Bloque 28](../../../partes/28-publicacion-cientifica-y-editorial-academica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 28.13 →](../../28/13/README.md)**

[⏮ Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [Bloque 29 ⏭](../../../partes/29-revistas-y-publicaciones-seriadas.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
