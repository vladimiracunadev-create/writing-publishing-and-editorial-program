<div align="center">

# 📗 Clase 30.13 — Indexación de libros: índices analíticos

**Bloque 30 · Bibliotecología, catalogación y preservación · clase 13 de 24**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 30.12](../../30/12/README.md) · [📘 Bloque 30](../../../partes/30-bibliotecologia-catalogacion-y-preservacion.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 30.14 →](../../30/14/README.md)**

[⏮ Bloque 29](../../../partes/29-revistas-y-publicaciones-seriadas.md) · [Bloque 31 ⏭](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md)

</div>

---

**Roles que más usan esta parte:** [Indexador/a y documentalista](../../../roles/indexador-documentalista.md) · [Bibliotecario/a y catalogador/a](../../../roles/bibliotecario-catalogador.md) · [Archivista y especialista en preservación digital](../../../roles/archivista-preservacion-digital.md) · [Mediador/a lector y bibliotecario/a escolar](../../../roles/mediador-lector-bibliotecario-escolar.md)

## Antes de empezar

Vienes de estudiar cómo una biblioteca describe un libro entero para que otros lo encuentren: clasificación, encabezamientos de materia, catalogación y control de autoridades. Aquí el problema es el mismo en una escala más pequeña. Ya no se trata de decir de qué trata el libro, sino de decir en qué página trata de cada cosa. El índice analítico es, en cierto modo, un catálogo interior.

También conviene que recuerdes, de Construcción integral de un libro, que el índice suele ir al final, que sus páginas se calculan cuando el interior ya está compuesto y que por eso aparece tarde en el calendario de producción. Ese detalle técnico condiciona casi todo lo que vas a hacer.

El caso conductor es ficticio. Ediciones Marjal prepara un ensayo de unas doscientas páginas titulado «La imprenta en los pueblos de la sierra», de la historiadora inventada Pilar Ocampo. La editora, Nieves, quiere un índice porque el libro se usará en talleres y bibliotecas. La autora ha enviado una lista de sesenta nombres «importantes» sacada de memoria y sin páginas. Tu trabajo es convertir esa intención en un índice que sirva.

El producto de esta clase es un archivo llamado `indice-capitulo.md`: el índice analítico de un capítulo, con al menos treinta entradas, subencabezamientos donde hagan falta, referencias cruzadas y una nota breve con las decisiones que tomaste.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar qué aporta un índice analítico frente a una búsqueda de palabras en un archivo digital.
2. Decidir qué pasajes merecen un localizador y cuáles son menciones de paso, justificando el criterio.
3. Redactar encabezamientos y subencabezamientos que respondan a las preguntas probables de una persona lectora.
4. Construir referencias «véase» y «véase también» sin bucles ni callejones sin salida.
5. Ordenar alfabéticamente con una regla declarada, incluidos nombres compuestos, artículos, siglas y cifras.
6. Verificar un índice contra las páginas finales y corregir localizadores desplazados.
7. Escribir una nota introductoria que declare las convenciones usadas.

## Por qué importa

Un libro de no ficción rara vez se lee una sola vez de la primera página a la última. Se vuelve a él para recuperar un dato, comprobar una afirmación, preparar una clase o citar un párrafo. En ese segundo uso, el índice es la puerta. Si no existe, o si es una lista de palabras con veinte números sin explicar, la persona tiene que hojear, confiar en la memoria o rendirse.

En una biblioteca esto pesa todavía más, porque la persona que consulta quizá no ha leído el libro. El catálogo la lleva hasta el ejemplar y el índice la lleva hasta el pasaje. Son dos niveles de acceso que se complementan.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Selección de pasajes | Se distingue tratamiento de mención | Evita listas inútiles de números |
| Término de entrada | Se elige la palabra que buscará quien lee | Un concepto mal nombrado no se encuentra |
| Variantes | Referencias «véase» desde otros nombres | La persona llega aunque use otra palabra |
| Relaciones | Referencias «véase también» | Abre lecturas que no se habrían pensado |
| Orden | Una regla de alfabetización declarada | Permite hallar sin adivinar |
| Verificación | Se coteja con las pruebas finales | Un número erróneo destruye la confianza |

## La idea, paso a paso

### Qué es un índice analítico

Un **índice analítico** es una lista ordenada de temas, nombres, lugares y obras tratados en un libro, cada uno acompañado de **localizadores** que señalan dónde. Un localizador suele ser un número de página o un rango, aunque en obras legales o técnicas puede ser un número de párrafo, y en un libro electrónico puede ser un enlace directo al pasaje.

La palabra «analítico» marca la diferencia. No se trata de recoger palabras, sino de analizar qué se dice. Si un capítulo explica durante cuatro páginas que los impresores de un pueblo necesitaban permiso de la autoridad para publicar, ese pasaje trata de la censura previa aunque la palabra «censura» no aparezca ni una vez. El índice debe llevar hasta allí a quien busque «censura».

**Contraejemplo.** En el mismo capítulo se dice: «Aquel año, lejos de la censura y de los rumores de la capital, la feria fue animada». La palabra está, pero el pasaje no dice nada sobre censura. Si el índice la recoge, envía a la persona a una frase vacía.

![Comparación entre un índice analítico, que selecciona conceptos, y una concordancia, que lista todas las apariciones de palabras](../../../assets/diagramas/clases/30-13-3.svg)

La comparación de la figura enfrenta dos herramientas que a menudo se confunden. La conclusión que sostiene es que una concordancia responde a la pregunta «¿dónde está esta palabra?», mientras que un índice responde a «¿dónde se trata este asunto?». Deja de valer como juicio de utilidad absoluta: una concordancia es muy valiosa para estudiar el vocabulario de una obra o para localizar una frase exacta, y en un libro digital la búsqueda de texto cumple parte de esa función. No sustituye, en cambio, el criterio de quien decidió qué es relevante.

### Quién hace el índice y cuándo

Puede hacerlo una persona especializada en indización, la autora, alguien del equipo editorial o una combinación. Cada opción tiene consecuencias. La autora conoce el argumento, pero suele ver como evidentes relaciones que una persona lectora no ve, y tiende a indizar según su propio vocabulario. Quien indiza de forma profesional llega con distancia y con oficio, pero necesita tiempo y contexto. Una solución habitual es que la indizadora proponga y la autora revise, sin reescribirlo todo.

El momento es el otro condicionante. El índice se termina cuando el interior está paginado de forma definitiva. Puedes empezar antes, seleccionando conceptos y marcando pasajes en un borrador, pero los números se fijan al final. Si después se mueve una ilustración y el texto se corre tres páginas, el índice entero queda desplazado. Por eso el calendario debe reservar días para indizar y para verificar, y la persona que maqueta debe avisar de cualquier cambio de paginación.

En Ediciones Marjal, Nieves fija el acuerdo por escrito: la maqueta se congela antes de la indización y cualquier corrección posterior que cambie de página un texto se comunica. No es burocracia; es la forma de que el último número de la lista siga siendo verdad.

### Leer antes de marcar

El primer paso es leer el libro entero, o al menos la parte que vas a indizar, sin marcar nada todavía. Necesitas saber cuál es el argumento, qué conceptos se repiten, qué nombres son protagonistas y cuáles son secundarios. Si empiezas a anotar en la primera página, acabarás con entradas generosas para lo que viste primero y pobres para lo que apareció después.

![Secuencia de seis pasos para indizar: leer entero, marcar pasajes, nombrar conceptos, agrupar variantes, ordenar y verificar páginas](../../../assets/diagramas/clases/30-13-1.svg)

La secuencia de la figura muestra que la marca de pasajes viene después de la comprensión y antes del nombre definitivo. La conclusión es que nombrar es una operación posterior a entender. La figura no vale como proceso estrictamente lineal: al agrupar variantes descubrirás pasajes que habías pasado por alto y volverás atrás. Lo que sí conviene respetar es la verificación final como último paso, porque todo lo anterior cambia.

### Qué pasajes merecen un localizador

La pregunta útil es: si alguien busca este término y llega a esta página, ¿encuentra algo que justifique el viaje? Hay señales de que sí: se define el concepto, se explica cómo funciona, se ofrece un dato, se discute una interpretación, se narra un episodio sobre esa persona o se compara con otro elemento.

Hay señales de que no: el nombre aparece en una lista de agradecimientos o en una enumeración, se menciona como ejemplo sin desarrollo, está en una nota que solo remite a una fuente o se usa como referencia temporal. Una nota al pie puede merecer localizador si añade contenido; no, si solo da la signatura de un documento.

No existe un número universal de páginas mínimas. Un dato crucial de una sola línea, como la fecha de fundación de la primera imprenta estudiada, puede merecer entrada. La regla es la utilidad, y la utilidad depende del público previsto.

**Ejemplo.** En el capítulo de Pilar Ocampo aparece Eusebio Lanza, impresor inventado, en siete páginas. En cuatro se cuenta cómo montó su taller y por qué lo cerró. En dos se le nombra como comprador de papel dentro de una lista. En una figura su firma en un pie de imagen sin comentario. El índice recoge las cuatro páginas del relato, con subencabezamientos, y descarta las otras tres, salvo que la firma sea prueba de algo que el texto discute.

### Exhaustividad y profundidad

Dos decisiones fijan el tamaño del índice. La **exhaustividad** es cuántos asuntos del texto entran. La **especificidad** es con cuánto detalle se nombran. Un índice muy exhaustivo y poco específico acumula entradas generales con muchos números; uno poco exhaustivo y muy específico deja fuera asuntos que alguien buscará.

El espacio disponible limita ambas. Antes de empezar pregunta cuántas páginas hay para el índice, con qué cuerpo de letra y a cuántas columnas. Si la editorial reserva seis páginas y tu índice ocupa catorce, tendrás que recortar, y es mejor recortar por criterio que por las últimas letras del alfabeto.

En el caso de Marjal, la autora propone sesenta nombres. Nieves calcula que caben unas cuatrocientas líneas. Después de leer, decide que los nombres importantes no son sesenta sino unos treinta con desarrollo, y que el espacio liberado debe dedicarse a conceptos como «aprendizaje del oficio», «suministro de papel» o «permisos de impresión», que la autora no había listado porque no eran nombres.

### Elegir el término

El encabezamiento es la palabra por la que la persona entra. Elige la que usará el público previsto, no la más elegante. En un libro divulgativo quizá convenga «censura» y no «control gubernativo de la imprenta»; en una obra especializada, el término técnico puede ser el correcto, con una referencia desde el común.

Prefiere sustantivos o frases nominales. «Imprimir sin permiso» funciona peor que «impresión clandestina». Evita encabezamientos que empiecen por palabras vacías como «el», «la», «los problemas de» o «aspectos de», porque nadie busca por ahí.

Sé consistente con el número y el género. Si usas «bibliotecas» en una entrada, no abras después «biblioteca» como si fuera otra cosa. Muchas convenciones prefieren el plural para clases de objetos y el singular para conceptos abstractos; lo que importa es que declares la tuya y la sigas.

Aquí reaparece lo que aprendiste con el control de autoridades. Si un autor del texto firma a veces con su nombre civil y a veces con un apodo, elige una forma preferida para el índice y remite desde la otra. Si el libro trata de una obra conocida por un título corto y por uno largo, haz lo mismo.

### Entradas, subencabezamientos y rangos

Cuando una entrada reúne muchos localizadores, la persona no sabe a cuál ir. Entonces se divide en **subencabezamientos**, que dicen qué aspecto se trata en cada grupo. No hay un umbral obligatorio; muchas guías sugieren subdividir cuando los números se acumulan hasta el punto de no orientar, y cinco o seis localizadores sueltos ya son una señal para mirarlo.

Un subencabezamiento debe leerse junto con el principal. «Lanza, Eusebio: apertura del taller, 34-37; deudas con el proveedor, 41; cierre, 52-53». La persona entiende cada tramo sin ir a mirarlo.

**Contraejemplo.** «Lanza, Eusebio, 34, 35, 36, 37, 41, 52, 53» obliga a probar siete páginas. Además, «34, 35, 36, 37» puede querer decir cuatro menciones sueltas o una discusión continua. El rango «34-37» comunica continuidad; los números separados comunican apariciones aisladas. Usa cada forma con ese sentido y no unas veces una y otras la otra por comodidad.

No subdividas en exceso. Si cada subentrada tiene un solo localizador y todas dicen casi lo mismo, has convertido el índice en un resumen. Junta lo que la persona buscaría junto.

![Cuatro niveles de una entrada de índice: encabezamiento, subencabezamiento, localizadores de página y referencias cruzadas](../../../assets/diagramas/clases/30-13-2.svg)

Las capas de la figura muestran cómo cada nivel añade precisión: primero el concepto, después el aspecto, después el lugar exacto y, por último, el camino a conceptos vecinos. Sostiene que las referencias cruzadas son parte de la entrada y no un adorno. Deja de valer en índices muy breves, donde un solo nivel basta y añadir jerarquía solo agrega ruido.

### Referencias cruzadas

La referencia **véase** lleva desde un término que no usas al que sí usas: «Impresión clandestina, véase imprenta sin permiso». No tiene localizadores propios. La referencia **véase también** se añade a una entrada con localizadores y señala otra relacionada: «Censura, 12-15, 40; véase también permisos de impresión».

Reglas prácticas. Primero, toda referencia debe llegar a una entrada que exista; parece obvio y es el error más frecuente cuando el índice se recorta. Segundo, evita los bucles: «A, véase B» y «B, véase A» no llevan a ninguna parte. Tercero, no encadenes: si «C» remite a «B» y «B» remite a «A», lleva «C» directamente a «A». Cuarto, si la entrada de destino es muy corta, a veces es más útil duplicar los localizadores que hacer viajar a la persona. «Lanza, Eusebio, 34» bajo dos nombres ocupa menos que la remisión.

### Orden alfabético

Ordenar parece mecánico hasta que aparecen los casos difíciles. Hay dos métodos principales. En el orden **palabra por palabra**, se compara la primera palabra completa antes de mirar la siguiente, de modo que «San Juan» precede a «Sanjurjo». En el orden **letra por letra** se ignoran los espacios, y «Sanjurjo» puede preceder a «San Martín». Ambos son legítimos; mezclar no lo es.

Los artículos iniciales de títulos suelen posponerse o ignorarse al ordenar: un periódico llamado «La Voz de la Sierra» se busca por «Voz». Los nombres con partículas, como «de», «del» o «van», siguen la convención de la lengua y del país de la persona; para una fuente fiable puedes consultar las autoridades de una biblioteca nacional. Las siglas se ordenan como se leen o como letras, según tu regla. Las cifras pueden ir al principio o alfabetizadas como palabras. Lo importante es que lo decidas, lo apliques siempre y lo expliques en la nota introductoria si puede sorprender.

No confíes en la ordenación automática de un procesador de texto sin revisarla. El programa ordena caracteres, no conceptos: puede colocar las letras con tilde en un lugar extraño, separar «ñ» de forma inadecuada según la configuración o poner primero las mayúsculas.

### Presentación

La maqueta del índice es parte de su utilidad. Se compone normalmente en dos columnas y cuerpo menor. Las subentradas pueden ir sangradas, una por línea, o seguidas separadas por punto y coma; la primera forma se lee mejor y ocupa más. Si una entrada continúa en la columna o página siguiente, repite el encabezamiento con la indicación «(continuación)».

Declara al inicio las convenciones: qué significa un número en cursiva o en negrita, si hay localizadores para ilustraciones, cómo se citan las notas. Una fórmula como «n» tras el número para indicar una nota es habitual, pero hay que decirlo.

### El índice en formato digital

En un libro electrónico reflowable no hay páginas fijas. El índice puede enlazar directamente al pasaje, y en ese caso el texto del enlace puede ser un número de página impresa, si el libro conserva esa correspondencia, o un identificador de orden. Si vienes de Digital publishing, EPUB y accesibilidad, recordarás que EPUB permite señalar saltos de página impresa y estructurar la navegación. Un índice con enlaces que caen al comienzo de un capítulo de cuarenta páginas no ha resuelto nada. Cada enlace debe apuntar al párrafo correcto.

### La longitud de los rangos y los pasajes partidos

Una decisión pequeña que cambia la experiencia es cómo señalar una discusión que no es continua. Si un tema ocupa de la página 40 a la 46 pero en medio hay dos páginas sobre otro asunto, el rango «40-46» promete continuidad que no existe. Lo honrado es «40-42, 45-46». La persona sabe así que hay dos tramos.

Otra cuestión es cómo abreviar los números. «134-137» puede escribirse «134-7» en algunas convenciones, con la ventaja de ahorrar espacio y el riesgo de confundir. Si abrevias, hazlo siempre igual, y nunca de modo que alguien tenga que calcular. En obras con varios tomos, el localizador incluye el tomo, y la nota inicial debe explicar la forma.

Evita también las indicaciones vagas como «y siguientes», que dicen dónde empieza algo pero no dónde termina. La persona no sabe si debe leer dos páginas o veinte.

### Índices de nombres, de obras y de materias

Algunos libros separan el índice onomástico, de personas, del índice de materias. La separación ayuda cuando hay muchos nombres y el público busca sobre todo por persona, como en una historia de autores. Perjudica cuando obliga a mirar dos veces o cuando los nombres y los conceptos se relacionan. Para un libro de mediano tamaño, un índice único suele ser lo más cómodo, con las obras en cursiva para distinguirlas.

### Indizar material que no es texto corrido

Las ilustraciones, los cuadros, los mapas y las notas merecen una decisión aparte. Si una imagen muestra un taller con su prensa y el texto apenas la comenta, la persona que busca «prensa» querrá verla igualmente. Se puede señalar con el número en cursiva o con una marca como «il.», declarada al inicio. Los cuadros con datos que no se repiten en el texto son candidatos naturales, porque allí hay información que de otro modo quedaría invisible.

Los apéndices plantean otra duda. Una lista de impresores con sus años de actividad puede indizarse nombre a nombre o mediante una sola entrada que remita al apéndice entero. La primera opción infla el índice; la segunda oculta los nombres. Una salida intermedia es indizar en el apéndice solo a quienes también aparecen en el texto y declarar que el resto figura en la lista, que ya está ordenada alfabéticamente.

### Revisar el índice como texto

Cuando termines de introducir localizadores, lee el índice entero de principio a fin como si fuera un texto. Verás cosas que no se ven entrada por entrada: dos entradas vecinas que dicen lo mismo con palabras distintas, un subencabezamiento que no se entiende sin abrir la página, una persona con muchísimos localizadores y otra igual de importante con uno solo. La desproporción suele delatar que leíste un capítulo con más atención que otro.

Haz además la prueba contraria: escribe cinco preguntas que alguien podría traer al libro y busca las respuestas solo por el índice. Si una pregunta legítima no tiene camino, falta una entrada o una referencia. Esta prueba es más reveladora que contar entradas.

### Trabajar con la autora sin perder el criterio

La revisión del índice por la autora es valiosa y delicada. Ella detecta errores de interpretación que nadie más verá: que dos personajes con el mismo apellido son padre e hijo, que un «taller» del capítulo tres es el mismo «obrador» del capítulo cinco o que un término que parecía menor es la clave de su argumento. Pero también puede querer que aparezcan los nombres de sus colaboradores, de instituciones que la apoyaron o de conceptos que aparecen solo una vez porque a ella le interesan.

Para ordenar esa conversación, pídele comentarios sobre tres cosas concretas: qué asunto importante falta, qué entrada está mal nombrada y qué relación entre entradas no has visto. No le pidas que reescriba la lista. Cuando propongas no aceptar algo, explica con la misma pregunta de siempre, qué encontraría una persona que llegara a esa página. Si no encontraría nada, la entrada no entra, aunque el nombre sea querido.

Deja además un registro breve de los cambios. Sirve para el caso de una segunda edición, en la que se añade un capítulo y alguien tiene que entender por qué se eligió «impresión, licencias de» y no otra forma. Un índice hereda decisiones, y las decisiones sin explicación se rehacen desde cero.

### Juzgar la calidad

Un índice bueno se reconoce por varias cosas comprobables. Los localizadores son exactos. Las entradas largas están subdivididas. Las variantes remiten. No hay entradas que solo repiten el tema general del libro: en un libro sobre imprentas, «imprenta» con cien números no orienta, y debe deshacerse en aspectos. Los asuntos importantes tienen más desarrollo que los menores. Puede leerse de arriba abajo y da una idea del contenido.

La norma ISO 999 ofrece orientaciones sobre contenido, organización y presentación de índices. Como toda norma, puede revisarse o sustituirse, así que comprueba cuál es la edición vigente antes de citarla como requisito.

## Ejemplo guiado

### Caso 1: un párrafo de práctica

El siguiente fragmento es ficticio, escrito para esta clase, y supongamos que ocupa las páginas 57 y 58.

«Antes de abrir su taller en Robledal, Eusebio Lanza había sido cajista en la ciudad. Allí aprendió que un impreso sin licencia podía costar la prensa. Por eso pidió permiso antes de tirar la primera hoja, aunque la respuesta tardó cinco meses y el alquiler siguió corriendo. Mientras esperaba, compró papel a fiado a la viuda Ferrán, que controlaba la distribución en toda la comarca. La deuda lo acompañó hasta el cierre del negocio.»

**Paso 1: asuntos.** Persona: Eusebio Lanza. Persona y función: la viuda Ferrán como proveedora. Lugar: Robledal. Conceptos: aprendizaje del oficio en la ciudad; permiso de impresión; demora administrativa; compra de papel a crédito; cierre del taller.

**Paso 2: qué entra.** «Ciudad» no entra: es genérica y solo sitúa. Robledal entra si el libro tiene varios pueblos y se trata como lugar, no solo como dirección. La demora entra bajo «licencias», no como entrada propia.

**Paso 3: redacción.** Una primera propuesta, antes de revisar:

- Lanza, Eusebio, 57-58
- licencia, 57
- papel, 57
- Ferrán, viuda, 57
- deuda, 58

**Paso 4: mejora.** La propuesta repite palabras sin explicar aspectos y no tiene remisiones. La versión revisada:

- Ferrán, viuda de: distribución de papel en la comarca, 57
- impresión, licencias de: demora en concederlas, 57; riesgo de imprimir sin ellas, 57
- Lanza, Eusebio: aprendizaje como cajista, 57; deudas y cierre, 58; solicitud de licencia, 57
- licencias de impresión, véase impresión, licencias de
- papel: compra a crédito, 57; distribución, véase también Ferrán, viuda de
- Robledal, apertura del taller de Lanza en, 57

Nota que la remisión desde «licencias de impresión» protege a quien no piensa en «impresión» como primera palabra. También podrías invertir la decisión y preferir «licencias de impresión»; cualquiera es defendible si es estable.

**Paso 5: verificación.** Vuelve al paginado final. Si la demora aparece en la página 58 porque el salto cae a mitad del párrafo, corrige. Cada localizador se comprueba con el texto delante, no de memoria.

### Caso 2: recortar sin destruir

Nieves dispone de menos líneas que las que tiene el primer borrador. La autora propone eliminar todos los subencabezamientos. Nieves no acepta, porque dejaría listas de diez números. En su lugar aplica tres recortes en orden: quita menciones que no desarrollan nada, fusiona subentradas cercanas y elimina remisiones hacia entradas de un solo localizador, sustituyéndolas por la repetición del número. Después revisa que ninguna referencia apunte a una entrada borrada. El índice baja a la extensión prevista sin perder caminos de acceso.

## Práctica

**Materiales.** Un capítulo de no ficción de entre diez y veinte páginas con paginado fijo, que puede ser de un libro que tengas, usado solo para practicar sin redistribuirlo; una hoja de cálculo; lápiz o un lector de PDF que permita marcar.

**Tiempo.** Unas tres horas repartidas en dos sesiones.

**Pasos.**

1. Lee el capítulo completo sin marcar. Escribe en dos o tres líneas de qué trata (15 minutos).
2. Segunda lectura con marcas en el margen. Anota en la hoja: término provisional, página y tipo (persona, lugar, concepto, obra) (60 minutos).
3. Agrupa sinónimos y decide la forma preferida. Crea las remisiones (30 minutos).
4. Subdivide las entradas con muchos localizadores y revisa los rangos (30 minutos).
5. Ordena con la regla que elijas y escríbela en la nota inicial (15 minutos).
6. Al día siguiente, verifica cada localizador abriendo la página. Anota cuántos errores encontraste (30 minutos).

**Entregables.** `indice-capitulo.md` con la nota de convenciones y el índice; `decisiones-indice.md` con al menos cinco decisiones razonadas, entre ellas una mención que descartaste y por qué; y la hoja `marcas.csv` con tus anotaciones.

## Ejercicios

**1. Mención o tratamiento.** Escribe cinco frases de invención propia que nombren «biblioteca»; al menos dos deben ser menciones de paso. *Criterio:* cada frase lleva una decisión y una razón. *Pista:* pregúntate qué sabría más una persona tras leerla.

**2. Dividir una entrada.** Tienes «papel, 3, 8, 12, 19, 20, 21, 33, 40». Inventa los aspectos y redacta subencabezamientos. *Criterio:* cada localizador queda bajo una subentrada comprensible y los números consecutivos forman rango solo si la discusión es continua. *Solución comentada:* «suministro, 3, 8; precio, 12, 33; calidad y conservación, 19-21; impuestos, 40» sería una respuesta válida; lo importante es que los aspectos sean distinguibles.

**3. Remisiones.** Diseña referencias para un libro que usa «edición clandestina», «impresión sin permiso» y «folletos anónimos». *Criterio:* ninguna forma un bucle y todas llegan a una entrada con localizadores. *Pista:* no todas son sinónimas; los folletos anónimos pueden merecer «véase también».

**4. Alfabetizar.** Ordena de las dos maneras: «San Martín», «Sanjurjo», «San Juan», «sanidad». *Criterio:* obtienes dos listas distintas y explicas la regla de cada una. *Solución comentada:* palabra por palabra, «San Juan, San Martín, sanidad, Sanjurjo»; letra por letra, «sanidad, Sanjuan, Sanjurjo, Sanmartín», es decir, «sanidad, San Juan, Sanjurjo, San Martín».

**5. Auditar un índice ajeno.** Elige el índice de un libro impreso y comprueba quince localizadores. *Criterio:* tabla con entrada, página, resultado (correcto, desplazado, mención vacía) y una conclusión prudente. *Pista:* quince son una muestra, no el índice entero.

**6. Recorte razonado.** Reduce tu índice en una cuarta parte. *Criterio:* explicas qué quitaste en cada ronda y ninguna remisión queda huérfana.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Entradas con muchos números seguidos | No se subdividió | Agrupar por aspectos con subencabezamientos |
| Falta un tema tratado a fondo | Se indizó por palabras y no por ideas | Releer preguntando de qué trata cada pasaje |
| «Véase» a una entrada inexistente | Recorte sin revisión | Comprobar cada remisión al final |
| Localizadores desplazados | Indizado antes de congelar la maqueta | Verificar contra las pruebas definitivas |
| Dos entradas para lo mismo | No hay forma preferida | Unificar y remitir desde la variante |
| Entrada con el tema del libro entero | Se copió el título como concepto | Descomponer en aspectos concretos |

El error más costoso es el localizador falso, porque quien lo sufre deja de confiar en todo el índice. El segundo es indizar solo lo que se puede contar, los nombres, y olvidar los conceptos, que son la parte que más distingue un índice pensado de una lista automática. Si solo puedes revisar una cosa, revisa los localizadores de las entradas principales.

## Autoevaluación

**1. ¿Por qué una búsqueda de texto no sustituye un índice analítico?**

<details><summary>Respuesta</summary>

Porque la búsqueda encuentra cadenas de caracteres, no asuntos. No recupera los pasajes que tratan un tema con otras palabras y devuelve menciones irrelevantes. El índice incorpora el juicio de quien decidió qué es un tratamiento útil.

</details>

**2. ¿Qué diferencia hay entre «véase» y «véase también»?**

<details><summary>Respuesta</summary>

«Véase» conduce desde un término que no tiene localizadores al que sí los tiene. «Véase también» añade a una entrada con localizadores un camino hacia otra relacionada.

</details>

**3. ¿Cuándo conviene usar un rango de páginas?**

<details><summary>Respuesta</summary>

Cuando la discusión es continua a lo largo de esas páginas. Si son apariciones aisladas, se escriben los números separados, para no sugerir una continuidad que no existe.

</details>

**4. Una autora entrega una lista de nombres. ¿Por qué no basta?**

<details><summary>Respuesta</summary>

Porque deja fuera conceptos, lugares y relaciones, no dice en qué páginas se tratan y puede incluir nombres de mención pasajera. Es una buena fuente de candidatos, no un índice.

</details>

**5. ¿Qué pasa si se corrigen las pruebas después de indizar?**

<details><summary>Respuesta</summary>

Los números pueden desplazarse. Hay que identificar desde qué página cambia la paginación y verificar de nuevo, o fijar por acuerdo que no se cambie el interior tras congelar la maqueta.

</details>

**6. ¿Qué decisión de alfabetización debe declararse?**

<details><summary>Respuesta</summary>

Al menos si el orden es palabra por palabra o letra por letra y cómo se tratan artículos, partículas, siglas y cifras cuando pueda sorprender.

</details>

**7. ¿Por qué un índice de cuatro columnas de números sin subentradas es un problema?**

<details><summary>Respuesta</summary>

Porque obliga a probar página por página. Los subencabezamientos informan qué aspecto se trata en cada lugar y permiten elegir.

</details>

**8. ¿Cómo cambia el índice en un EPUB reflowable?**

<details><summary>Respuesta</summary>

Los localizadores pasan a ser enlaces al pasaje, quizá con número de página impresa como referencia. Lo esencial es que el enlace llegue al párrafo correcto y sea accesible.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| índice analítico | back-of-book index | Lista ordenada de temas y nombres de un libro con sus localizadores |
| localizador | locator | Indicación del lugar donde se trata algo, como una página |
| encabezamiento | heading | Término por el que se ordena y busca una entrada |
| subencabezamiento | subheading | Aspecto del encabezamiento principal |
| referencia véase | see reference | Remisión desde un término no usado al usado |
| referencia véase también | see also reference | Remisión entre entradas relacionadas |
| concordancia | concordance | Lista de apariciones de palabras en un texto |
| exhaustividad | exhaustivity | Proporción de los asuntos del texto que se indizan |
| especificidad | specificity | Grado de detalle con que se nombra cada asunto |

## Evidencia y criterio de aceptación

El artefacto es `indice-capitulo.md`, acompañado de `decisiones-indice.md`.

Lista de verificación:

- [ ] Al menos treinta entradas, entre nombres y conceptos.
- [ ] Al menos cinco entradas con subencabezamientos.
- [ ] Al menos tres referencias «véase» y tres «véase también».
- [ ] Todas las referencias llegan a una entrada existente y ninguna forma bucle.
- [ ] Convenciones de orden y marcas declaradas al inicio.
- [ ] Todos los localizadores verificados contra el texto paginado.
- [ ] Cinco decisiones razonadas, una de ellas un descarte.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Selección | Solo nombres o menciones | Nombres y conceptos con criterio | Cubre lo que un público real buscaría y explica descartes |
| Estructura | Listas de números | Subentradas donde hacen falta | Aspectos claros y remisiones útiles |
| Exactitud | Errores de página | Verificado | Verificado y con registro de la comprobación |
| Consistencia | Formas mezcladas | Regla aplicada | Regla declarada y casos difíciles resueltos |

## Límites

Esta clase enseña el índice de un libro impreso o electrónico de texto continuo. No cubre índices de obras de referencia muy extensas, índices legales con sistemas de párrafos, índices acumulativos de revistas ni la indización de bases de datos, que tienen reglas propias. Las convenciones de alfabetización y presentación varían entre lenguas, países y editoriales; consulta el libro de estilo de tu casa antes de decidir.

El uso de programas para proponer términos se trata en la clase siguiente. Si usas inteligencia artificial para generar candidatos o resúmenes, regístralo en la declaración de uso, no entregues al sistema textos que no puedas compartir y verifica cada propuesta contra la página. Un localizador inventado por un sistema automático puede parecer perfectamente verosímil.

En accesibilidad, un índice digital necesita estructura navegable y enlaces cuyo texto se entienda fuera de contexto. En derechos, indizar una obra no autoriza a copiar pasajes largos; el índice señala, no reproduce. La ética aparece también en la elección de términos para personas y grupos: usa formas respetuosas y, si el texto histórico emplea expresiones ofensivas, decide con la autora cómo nombrarlas y remitir desde ellas.

### ¿Cuántas páginas debe ocupar un índice?

No hay proporción obligatoria. Depende del tipo de libro, del público y del espacio pactado. Una obra de consulta puede justificar un índice mucho más largo que un ensayo breve.

### ¿Puede el índice hacerlo la autora sin ayuda?

Puede, y a veces lo hace muy bien. Le conviene pedir a otra persona que busque cinco asuntos en él sin explicaciones y observar dónde se atasca.

### ¿Se indizan los agradecimientos y la bibliografía?

Normalmente no, salvo que contengan discusión propia. Decláralo si tu público podría esperar lo contrario.

### ¿Qué hago si el libro cambia mientras indizo?

Anota la versión del texto sobre la que trabajas, con su fecha, en la cabecera de tu archivo de marcas. Si llega una nueva, compara los saltos de página antes de seguir y revisa primero los localizadores posteriores al primer cambio. Saber sobre qué prueba se hizo cada número evita corregir a ciegas.

## Fuentes

- ISO 999, *Information and documentation — Guidelines for the content, organization and presentation of indexes*. Qué respalda: orientaciones sobre contenido, orden y presentación de índices (sugerida, no consultada en esta versión).
- Nancy C. Mulvany, *Indexing Books*, University of Chicago Press. Qué respalda: práctica profesional de selección, estructura y referencias cruzadas (sugerida, no consultada en esta versión).
- *The Chicago Manual of Style*, capítulo dedicado a los índices. Qué respalda: convenciones de alfabetización y presentación en el ámbito anglosajón (sugerida, no consultada en esta versión).
- José Martínez de Sousa, *Manual de estilo de la lengua española*, Trea. Qué respalda: convenciones tipográficas y de índices en español (sugerida, no consultada en esta versión).
- W3C, especificación EPUB vigente. Qué respalda: navegación y enlaces en publicaciones digitales (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Este trabajo dialoga con Encabezamientos de materia y tesauros, porque ambos obligan a elegir un término y sus relaciones, y con Control de autoridades, que resuelve las variantes de nombres. Con Construcción integral de un libro comparte la disciplina del paginado y del calendario.

La siguiente clase, Indexación automática y asistida, toma el índice que acabas de construir como referencia humana. Lo compararás con una propuesta generada por un programa y decidirás qué se aprovecha, qué se descarta y cómo se declara. Conserva tus `marcas.csv`: serán la mejor vara para medir.

---

<div align="center">

**[← Clase 30.12](../../30/12/README.md) · [📘 Bloque 30](../../../partes/30-bibliotecologia-catalogacion-y-preservacion.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 30.14 →](../../30/14/README.md)**

[⏮ Bloque 29](../../../partes/29-revistas-y-publicaciones-seriadas.md) · [Bloque 31 ⏭](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
