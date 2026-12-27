<div align="center">

# 📗 Clase 19.22 — Corrección de tablas, listas y elementos gráficos

**Bloque 19 · Corrección y edición profesional · clase 22 de 36**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 19.21](../../19/21/README.md) · [📘 Bloque 19](../../../partes/19-correccion-y-edicion-profesional.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 19.23 →](../../19/23/README.md)**

[⏮ Bloque 18](../../../partes/18-oratoria-y-entrevista.md) · [Bloque 20 ⏭](../../../partes/20-construccion-integral-de-un-libro.md)

</div>

---

**Roles que más usan esta parte:** [Editor/a de adquisiciones](../../../roles/editor-adquisiciones.md) · [Editor/a de desarrollo](../../../roles/editor-desarrollo.md) · [Editor/a de línea y corrector/a de estilo](../../../roles/editor-linea-correccion-estilo.md) · [Corrector/a ortotipográfico y de pruebas](../../../roles/corrector-ortotipografico.md) · [Lector/a editorial y dictaminador/a](../../../roles/lector-editorial-dictaminador.md) · [Editor/a de revista y publicaciones seriadas](../../../roles/editor-revista.md)

## Antes de empezar

Vienes de revisar notas, bibliografía e índices, donde aprendiste que cada remisión es una promesa que hay que comprobar. Las tablas, listas, figuras y recuadros son otra clase de promesa: interrumpen la prosa para decir algo de un modo más compacto. También traes la verificación de datos, la tipografía de signos y la hoja de estilo, que ahora aplicas a un territorio donde suelen olvidarse.

El caso conductor es inventado. Valentín Reyes, personaje ficticio, escribe una guía práctica para montar un huerto en azoteas. Incluye tablas de riego, listas de materiales, fotografías con pie y un gráfico de temperaturas. Ana, la correctora, lee el manuscrito de principio a fin y todo parece correcto. En una segunda pasada descubre que el texto menciona la «Fig. 4» y la imagen que aparece se rotula «Figura 5», y que la lista de materiales habla de tres sacos cuando la tabla dice cuatro.

Vas a producir `revision-de-elementos.md`: una revisión de tablas, listas y figuras de un texto con las referencias cruzadas verificadas y una lista de incidencias.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Inventariar los elementos fuera del párrafo corrido y revisarlos en una pasada propia.
2. Detectar errores de numeración, rótulos y referencias cruzadas.
3. Comprobar una tabla por filas, columnas, unidades, sumas y fuente.
4. Revisar listas por paralelismo, puntuación y correspondencia con lo anunciado.
5. Verificar pies, etiquetas de gráficos y recuadros frente al texto y la imagen.
6. Comprobar legibilidad y accesibilidad básica en la salida final.

## Por qué importa

Estos elementos suelen quedar fuera de la lectura continua. Quien corrige sigue la frase y salta la tabla porque no se «lee»; quien maqueta los coloca donde caben; quien escribe los copia de otro archivo. Por eso acumulan errores que la lectura del texto nunca encuentra.

Además, el lector confía especialmente en ellos. En una guía, la tabla de riego es lo que se consulta con la manguera en la mano. Una unidad equivocada puede arruinar un cultivo; en otros libros, con dosis o medidas de seguridad, puede causar daño. Y una figura mal referida hace perder tiempo y confianza.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Numeración | Identifica cada elemento | Permite remitir sin ambigüedad |
| Rótulos | Dicen qué se ve | Si fallan, el lector mira mal |
| Referencias cruzadas | Unen texto y elemento | Los cambios las rompen |
| Tablas | Organizan datos en filas y columnas | Un desplazamiento cambia el significado |
| Listas | Presentan elementos en serie | Exigen estructura paralela |
| Gráficos y recuadros | Codifican datos o apartan información | Tienen texto propio que también falla |
| Accesibilidad | Alternativas y encabezados | El contenido llega a más lectores |

## La idea, paso a paso

### Un párrafo aparte para cada elemento

El primer principio es simple: todo lo que no es prosa corrida merece su propia pasada. No basta con «mirar las figuras mientras leo», porque la atención va al texto y el ojo registra la imagen como paisaje.

Empieza con un inventario. Recorre el manuscrito solo buscando tablas, figuras, listas y recuadros. Anota número, título, página o capítulo y, en una columna, dónde se mencionan. El inventario hace visibles cosas que la lectura no ve: un salto de la tabla 2 a la 4, dos figuras con el mismo título, un recuadro que nadie menciona.

### La numeración

Los elementos se numeran en una o varias series: tablas por un lado, figuras por otro. Puede ser continua en todo el libro o reiniciarse por capítulo («Tabla 3.2»). Lo que se exige es una serie consecutiva, sin repeticiones ni huecos, y un orden que coincida con la primera mención.

Los cambios son la fuente principal de errores. Al borrar una tabla o intercambiar dos, los números escritos a mano no se mueven. La función de referencias automáticas del procesador ayuda, pero requiere actualizar los campos antes de exportar y no sirve para menciones escritas como texto plano. Un aviso de «error, no se encuentra el origen de la referencia» impreso en el libro es el síntoma de que alguien no lo hizo.

### Los títulos de los elementos

El título de una tabla o figura debe poder leerse solo. Quien hojea el libro, o consulta una lista de tablas al principio, no tiene el párrafo que la presenta. «Resultados» no informa nada; «Litros de riego por planta según la estación» dice qué hay dentro. Revisa que los títulos compartan forma: todos con o sin punto final, todos nominales, todos con la unidad en el mismo lugar.

La posición del rótulo es una convención. Es habitual que las tablas lleven título arriba y las figuras pie abajo, pero lo que cuenta es que el libro sea uniforme y que la hoja de estilo lo declare. Cuando el libro incluye una lista de tablas o de figuras, se coteja como un sumario: cada título y número coincide con el del cuerpo y, sobre la maqueta, cada página.

Un detalle que se escapa: el título se cambia en el cuerpo y no en la lista, o al revés. Si la lista se genera automáticamente, hay que actualizarla; si se escribió a mano, se compara línea por línea.

### Referencias cruzadas

Una referencia cruzada es cualquier remisión de un lugar del libro a otro: «véase la tabla 2», «como muestra la figura de la página 41», «en el capítulo anterior». Se revisan en dos sentidos. Del texto al elemento: ¿el número mencionado existe y es el que habla de eso? Del elemento al texto: ¿está mencionado en algún sitio?

Comprueba el significado, no solo el número. La «tabla 2» puede existir y ser otra tabla. Elige la frase que la menciona y pregúntate si la tabla contiene lo que la frase promete. «La tabla 2 muestra el riego en verano» y una tabla de abonos es una referencia equivocada aunque los números cuadren.

Las expresiones «arriba», «abajo», «en la página siguiente» son frágiles porque la maqueta las desmiente. Es preferible remitir por número. «La siguiente figura» tiene el mismo problema si la figura salta de página; se consulta o se sustituye según la hoja.

La forma de la remisión también se unifica: «figura 4» o «fig. 4», con o sin mayúscula, entre paréntesis o en la oración. En el caso de Valentín, «Fig. 4» y «Figura 5» combinan dos errores: la forma y el número.

### Las tablas

Una tabla se lee en dos direcciones y por eso tiene dos puntos de fallo. Revísala así. Primero los *encabezados*: cada columna y cada fila se identifican; las unidades aparecen en el encabezado, no repetidas en cada celda. Segundo, el *título*: dice qué contiene, de dónde y de qué período si procede. Tercero, el *interior*: coherencia de unidades, número de decimales, alineación de cifras (por la coma o punto decimal o a la derecha), celdas vacías explicadas (no es lo mismo cero, sin dato o no aplica). Cuarto, la *fuente* y las notas propias de la tabla.

Las sumas y porcentajes se comprueban. Una fila de totales que no coincide con sus sumandos puede deberse al redondeo, y en ese caso se declara, o a un error. Los porcentajes de una distribución que suman 103 sin explicación son motivo de consulta. No corrijas la cifra por tu cuenta: señala la discrepancia, porque puede estar mal el total, un sumando o ambos.

Las tablas importadas de una hoja de cálculo conservan a veces formatos engañosos: fechas convertidas en números, ceros a la izquierda eliminados, filas ocultas que no aparecen. Comparar con la fuente, si el autor la facilita, es la forma fiable de saberlo.

### Leer una tabla en voz alta

Una técnica eficaz es leer cada fila como una oración completa: «El tomate, en verano, necesita dos litros al día». Si la oración suena absurda o le falta algo, hay un problema de encabezado, de unidad o de dato. La técnica obliga a cruzar el encabezado con la celda, que es justo el paso que la mirada rápida omite.

Después lee por columnas, comparando valores entre sí. Un número de magnitud muy distinta a los demás puede ser correcto o un error de unidad. No se corrige: se señala como valor atípico con una pregunta. En el huerto de Valentín, un «500» entre «2» y «1» es la señal de alarma.

El orden de las filas también se examina. Puede seguir el alfabeto, la cronología, el tamaño o la lógica del cultivo. Si el título promete un orden y no se cumple, el lector buscará mal. Una tabla ordenada a medias suele indicar que se añadieron filas al final sin reordenar.

### Las listas

Una lista sirve cuando los elementos comparten una función. Revisa tres cosas. El *paralelismo*: si el primer elemento empieza con infinitivo, todos; si son sustantivos, todos. «Regar, el abono y que se vea el sol» no es una lista, es una confusión. La *puntuación*: los elementos pueden terminar en punto, en coma o sin signo, según la estructura; lo que se exige es coherencia, y las reglas académicas sobre listas se consultan si hay duda. El *conteo*: si la introducción dice «cinco pasos», hay cinco.

El orden importa. En las listas numeradas, el número implica secuencia o jerarquía: pasos en orden de ejecución. Si el orden es arbitrario, viñetas. Si es alfabético, verifica que lo sea. En las instrucciones, comprueba que ningún paso presuponga algo que aparece después: en la guía de Valentín, «coloca la manta de drenaje» después de «llena de tierra» sería un error de contenido disfrazado de lista.

La *numeración automática* puede reiniciarse donde no debe o continuar desde una lista anterior. Se ve como un paso 7 que abre un procedimiento.

### Listas anidadas y listas dentro de la oración

Las listas también viven dentro de un párrafo: «Necesitas tres cosas: luz, agua y paciencia». Se revisan igual: conteo, paralelismo y puntuación, con las comas o los punto y coma que correspondan. Cuando los elementos contienen comas propias, el punto y coma evita que se confundan.

En las listas anidadas, cada nivel debe usar un marcador distinto y constante y depender lógicamente del anterior. Un subelemento que en realidad es un elemento principal mal sangrado altera la jerarquía y, en instrucciones, puede hacer creer que un paso es opcional. Los tres niveles suelen ser ya demasiados para leer cómodamente; si hacen falta, propón reorganizar en apartados.

La introducción de la lista y sus elementos forman una oración lógica. «Debes: regar temprano; las hojas secas; revisar el drenaje» mezcla verbo y sustantivo y deja la oración sin sentido en el segundo elemento. Léela completando la introducción con cada elemento por separado.

### Pies, rótulos y leyendas

El pie de figura identifica lo que se ve. Se comprueba que describa la imagen que está al lado y no otra, que los nombres coincidan con el texto, que la posición («a la izquierda») sea correcta y que el crédito y la licencia figuren cuando corresponda. Las fotografías pueden estar invertidas en espejo o intercambiadas; el pie es la única pista.

Los créditos son asunto serio: la falta de permiso de una imagen tiene consecuencias legales que dependen de la ley aplicable. El corrector no decide si el uso está permitido, pero avisa cuando falta la atribución o la declaración de origen que la casa exige.

### Gráficos y esquemas

Los gráficos tienen texto dentro: ejes, unidades, leyendas, etiquetas. Ese texto se corrige como cualquier otro y a menudo está en un archivo de imagen que el corrector no puede editar. Hay que señalarlo al diseñador con localización exacta.

Comprueba la correspondencia entre gráfico y afirmación. Si el texto dice «la temperatura sube todo el verano» y el gráfico baja en agosto, alguno está mal. Comprueba también el eje: un eje vertical que no empieza en cero puede exagerar diferencias en gráficos de barras. No es una falta de ortografía, pero se informa porque afecta a la honestidad de lo presentado.

Que el color sea el único modo de distinguir series falla al imprimir en blanco y negro y para muchos lectores. Se sugiere añadir patrones o etiquetas directas.

### Cuando la imagen lleva texto en otro idioma o con errores

Los gráficos y capturas de pantalla reproducidos de otras fuentes traen a veces rótulos en otra lengua o erratas propias. No se modifican sin más: alterar una imagen de un tercero puede cambiar lo que documenta y afecta a los derechos. Las opciones son traducir en el pie o en una leyenda aparte, pedir una versión autorizada o rehacer el gráfico con los datos, citando su origen. La elección corresponde al autor y a la editorial.

Las capturas de pantalla envejecen y pueden mostrar datos personales: nombres, direcciones de correo, fotos. Revisa que no aparezcan sin autorización y avisa si es el caso. La protección de datos depende de la ley aplicable.

### Recuadros

Un recuadro separa información: un consejo, una advertencia, una biografía breve. Revisa que su título sea coherente con otros, que no contradiga el texto, que no sea imprescindible para entender la secuencia si está fuera de ella y que las advertencias de seguridad estén donde se necesitan, no dos páginas después. Los recuadros que repiten el párrafo aportan poco: es una observación para el autor, no una corrección.

![Cuatro cuadrantes: contenido propio, coherencia con el texto, forma visual y acceso para quien no ve la imagen](../../../assets/diagramas/clases/19-22-2.svg)

La matriz resume las cuatro preguntas que conviene hacer a cada tabla o figura. Contenido y coherencia son trabajo de corrector; forma y acceso se comparten con diseño. La matriz no establece prioridad: una figura impecable en forma y falsa en contenido es peor que una fea y cierta.

### Accesibilidad básica

El contenido que se ve debe poder llegar a quien no lo ve. Las imágenes informativas necesitan *texto alternativo*: una descripción que transmita la información pertinente, no «imagen» ni la repetición del pie. Las imágenes decorativas pueden marcarse como tales. Las tablas necesitan encabezados identificados como tales en el formato, para que un lector de pantalla anuncie a qué columna pertenece cada dato, y conviene evitar celdas combinadas y tablas hechas con tabuladores o como imagen. Las pautas WCAG del W3C sirven como referencia para contenido digital; el nivel exigido depende del proyecto y de la normativa que se le aplique.

### Relación entre elemento y texto

Más allá de la forma, el corrector mira si el elemento y el párrafo se apoyan. Hay tres situaciones problemáticas. La primera es la contradicción: dicen cosas distintas. La segunda es la redundancia total: el texto repite la tabla fila por fila, y conviene proponer que el párrafo interprete en lugar de repetir. La tercera es el huérfano: el elemento no se menciona ni se explica, y el lector no sabe por qué está allí.

Ninguna de las dos últimas se arregla corrigiendo. Se informan al autor con una frase concreta: «La tabla 3 repite el párrafo anterior; puedes dejar en el texto solo la conclusión». Es una sugerencia de edición, y la decisión es suya.

También comprueba que las abreviaturas y símbolos usados en un elemento estén explicados en él o en el texto cercano. Una tabla con «T.ª» y «H.R.» obliga a adivinar a quien no es del oficio. Una nota al pie de la tabla resuelve.

### Tablas que no deberían ser tablas

A veces el autor pone en una tabla lo que es texto: dos columnas con consejos largos, o una sola columna con una lista. En pantalla parece ordenado, pero en la maqueta las celdas largas obligan a cortes incómodos y un lector de pantalla anuncia filas y columnas sin sentido. La pregunta para decidir es si los datos se cruzan: una tabla sirve cuando cada celda pertenece a la vez a una fila y a una columna que importan.

El caso contrario también existe. Un párrafo que enumera seis plantas con sus litros en verano e invierno es casi ilegible, y una tabla lo resolvería. Como corrector puedes sugerirlo con un ejemplo de cómo quedaría. No lo conviertas sin acuerdo: cambia el espacio que ocupa la página y puede alterar la maqueta, las referencias y el índice. La sugerencia va con su motivo y su efecto.

### Versiones de los archivos gráficos

Las imágenes viajan por separado del texto y ahí nace un error difícil de ver: se corrige el gráfico, pero la maqueta sigue usando el archivo anterior. Pide que cada archivo tenga un nombre que identifique el elemento y la versión, y lleva en tu registro cuál está aprobado. Cuando llegue una prueba nueva, no des por hecho que incluye las correcciones; compara el elemento con lo que pediste.

Lo mismo ocurre con las tablas que se pegan como imagen desde una hoja de cálculo. Un cambio en los datos no llega solo al libro. Si la tabla está como imagen, además, no se puede buscar en ella, no la lee un lector de pantalla y cualquier errata obliga a rehacerla. Recomienda que las tablas sean texto con formato de tabla siempre que el flujo de producción lo permita, y explica al autor por qué.

Cuando el diseñador te devuelve un elemento corregido, revísalo completo, no solo el punto marcado. Al reescribir una etiqueta es fácil introducir una errata nueva en la de al lado, y la segunda errata es la que nadie busca.

### La maqueta final

La maqueta añade errores que no existían. Una tabla partida entre páginas sin repetir encabezados; un título que queda al pie y su tabla arriba; una figura reescalada con texto ilegible; una fila que desaparece porque la caja es más pequeña. En las pruebas, comprueba que cada elemento esté entero, cerca de su primera mención y con su rótulo. En un ebook, una tabla ancha puede hacerse ilegible en pantalla pequeña: pruébala en más de un tamaño.

### Organizar la pasada

![Secuencia de cinco pasos: inventariar tablas, figuras y listas, revisar numeración, leer su contenido, cruzar menciones y comprobar la maqueta](../../../assets/diagramas/clases/19-22-1.svg)

El flujo asegura que la numeración se cierre antes de cruzar menciones, porque cruzar contra números que van a cambiar es trabajo perdido. La última estación, la maqueta, no puede saltarse aunque el manuscrito estuviera limpio. La figura supone que los elementos están fijados; si el autor los sigue cambiando, repite desde el inventario la parte afectada.

### Probar con un lector ajeno

Cuando un elemento es crítico, por ejemplo un procedimiento o una tabla de cantidades, pide a alguien que no escribió el libro que haga lo que la figura o la lista indican, al menos sobre el papel. Las ambigüedades que tú has dejado de ver, porque ya sabes lo que se quiso decir, aparecen en minutos. No hace falta un estudio: basta observar dónde se detiene, qué pregunta y qué paso interpreta mal.

Si la prueba práctica excede tu encargo, puedes hacerla solo como lectura: recorre los pasos imaginando cada acción y anota qué material, medida o momento falta. Informa lo que viste, no lo que supones que hará el lector.

### Numeración y orden al mover capítulos

Cuando la editorial cambia el orden de los capítulos tarde en el proceso, las series numeradas por capítulo se desajustan en bloque. No revises solo los elementos del capítulo movido: revisa todas las remisiones que apuntan a él y las que salen de él hacia otros. Un inventario actualizado convierte esa tarea en una comparación de dos listas.

### Gravedad y destinatario

Clasifica cada hallazgo: crítico, si puede inducir a error práctico (dosis, unidad, pie intercambiado); importante, si rompe la remisión o la coherencia; menor, si es de forma. Y marca a quién va: autor (dato), diseño (imagen), corrección (texto). Un hallazgo sin destinatario suele quedarse sin resolver.

## Ejemplo guiado

El material es ficticio.

> Para una jardinera de un metro necesitas tres sacos de sustrato. El riego de verano se indica en la tabla 1 (ver Fig. 4).

Tabla 1 (título: Riego):

| Planta | Verano | Invierno |
| --- | --- | --- |
| Tomate | 2 L diarios | 1 |
| Lechuga | 1 L | 0,5 L |
| Albahaca | 500 | — |

Figura 5. Jardinera con drenaje.

Lista de materiales:

> Materiales: 4 sacos de sustrato; manta de drenaje; regar con cuidado; una pala.

**Paso 1: inventario.** Tabla 1, figura 5, una lista. No hay figura 4.

**Paso 2: remisiones.** «(ver Fig. 4)» no corresponde a nada. La figura 5 muestra drenaje, no riego, así que la remisión puede estar mal de sentido además de número.

**Paso 3: tabla.** El título «Riego» no dice unidad ni periodo. «1» sin unidad, «500» sin unidad, el guion largo sin explicar. «2 L diarios» tiene periodo, las otras celdas no.

**Paso 4: lista.** Paralelismo roto: «regar con cuidado» no es un material. Sacos: 4 en la lista, 3 en el texto.

**Paso 5: consultas.** Se preguntan las unidades y el periodo, qué significa el guion, cuántos sacos, qué figura se quería citar.

**Antes y después** (tras suponer las respuestas: litros por planta y día, sin riego de albahaca en invierno porque no se cultiva, cuatro sacos, y la figura 5 es correcta pero la remisión a ella debe moverse al montaje):

> Para una jardinera de un metro necesitas cuatro sacos de sustrato. El riego de verano e invierno se indica en la tabla 1. La figura 1 muestra cómo colocar el drenaje.

Tabla 1. Riego por planta, en litros al día:

| Planta | Verano | Invierno |
| --- | --- | --- |
| Tomate | 2 | 1 |
| Lechuga | 1 | 0,5 |
| Albahaca | 0,5 | No se cultiva |

Materiales: cuatro sacos de sustrato, una manta de drenaje y una pala.

La figura 5 se renumera como 1 porque es la única del capítulo: la numeración por orden de mención lo exige. El consejo de regar con cuidado se traslada a un recuadro o al texto. Ana anota además que «500» se ha convertido en 0,5 litros **porque el autor confirmó que eran mililitros**. Sin esa confirmación, convertirlo habría sido inventar.

En la maqueta, por último, Ana detecta que la tabla queda partida entre dos páginas. Pide que no se divida o que repita encabezados.

### Segundo caso: un gráfico que contradice

El texto dice: «Las azoteas orientadas al norte alcanzan su máximo en enero». El pie del gráfico dice «Temperatura media en azotea, orientación norte» y las barras marcan julio como máximo. En un libro escrito para el hemisferio sur, enero sería el mes cálido; para el norte, julio. Ana no decide: pregunta dónde se tomaron los datos. Valentín responde que copió el gráfico de una fuente de otra región. El hallazgo es crítico, porque afecta a la recomendación de cultivo, y necesita nueva fuente, permiso y quizá un gráfico nuevo. Es un problema de fondo que se envía al autor y al editor, no una errata.

### Tercer caso: una lista que promete y no cumple

El texto anuncia: «Antes de plantar, haz estas cuatro comprobaciones». Siguen: «Que la azotea soporte el peso; el desagüe; pesar los sacos; que dé sol; la impermeabilización».

Hay cinco elementos para cuatro anunciados, con tres construcciones distintas. Ana no puede saber cuál sobra: quizá «pesar los sacos» es parte de la primera comprobación. La propuesta, para que el autor confirme, es:

> Antes de plantar, comprueba cuatro cosas: que la azotea soporte el peso (pesa los sacos para calcularlo), que el desagüe funcione, que la impermeabilización esté en buen estado y que dé suficiente sol.

Además, el soporte de peso de una azotea es una cuestión de seguridad. El corrector señala que la comprobación debería hacerla un profesional y que el texto no dice cómo. Esa observación va marcada como crítica, para que el autor y el editor decidan qué añadir. Ana no escribe la recomendación técnica por su cuenta.

### Cuarto caso: una figura que nadie puede leer

En la maqueta de Valentín, el gráfico de temperaturas se redujo para caber junto a una columna. Las etiquetas de los meses quedaron tan pequeñas que Ana solo las distingue ampliando el PDF. En el archivo original se veían bien, así que el autor está convencido de que no hay problema.

La nota útil describe el efecto y propone salidas: «En la página de prueba, las etiquetas del eje no se leen al tamaño impreso. Propongo ocupar el ancho completo, abreviar los meses o dividir el gráfico en dos. Necesito ver una nueva prueba». Se dirige a diseño, con copia al editor, y queda abierta hasta que Ana compruebe la versión nueva sobre papel o al tamaño real.

Al recibir la corrección, Ana no mira solo las etiquetas. Comprueba que el gráfico siga teniendo los mismos datos, que la numeración no haya cambiado, que el pie siga al lado y que el texto de la página no se haya movido de forma que desplace otros elementos. Toda corrección en la maqueta puede producir un efecto unas líneas más abajo.

## Práctica

### Taller: revisar los elementos de un capítulo

**Materiales:** un texto con al menos dos tablas, dos figuras y dos listas (propio o construido por ti con errores sembrados que no mires durante un día); una hoja de cálculo; un programa que exporte a PDF.

**Tiempo:** dos horas y media.

1. **Inventario (20 minutos).** Tabla con número, título, página y menciones.
2. **Numeración (15 minutos).** Verifica series y orden.
3. **Contenido (40 minutos).** Aplica las cuatro preguntas a cada tabla y figura; comprueba sumas y unidades.
4. **Listas (15 minutos).** Paralelismo, puntuación, conteo.
5. **Remisiones (20 minutos).** En los dos sentidos.
6. **Acceso y salida (25 minutos).** Escribe el texto alternativo de dos imágenes, exporta a PDF y revisa cortes. Estrecha márgenes para provocar fallos.
7. **Informe (15 minutos).** `revision-de-elementos.md`: inventario, tabla de incidencias con gravedad y destinatario, consultas y lo no comprobado.

## Ejercicios

### 1. Caza del número

Inventa un capítulo con cinco remisiones y dos errores, uno de número y otro de sentido.

**Criterio de aceptación:** otra persona los encuentra y distingue su tipo. **Pista:** el de sentido usa un número existente.

### 2. La suma que no cierra

Una tabla tiene porcentajes 33, 33 y 33. ¿Qué haces?

**Criterio:** explicas el redondeo y propones nota, sin cambiar un valor por tu cuenta. **Solución:** suman 99; se pide el dato original o se añade «las cifras no suman 100 por redondeo» si el autor lo confirma.

### 3. Lista paralela

Corrige: «Para empezar necesitas: semillas, que haya sol, regar y una maceta».

**Criterio:** elementos de la misma función gramatical y lógica. **Solución comentada:** separar materiales (semillas, maceta) de condiciones (sol) y de acciones (regar).

### 4. Texto alternativo

Redacta la alternativa de un gráfico de barras ficticio con tres meses.

**Criterio:** dice tipo de gráfico, variable y patrón principal con valores. **Pista:** imagina que se lo cuentas por teléfono a alguien que necesita decidir.

### 5. Rotulación incorrecta

Un pie dice «Figura 3: la planta de la izquierda es albahaca» y la imagen muestra la albahaca a la derecha.

**Criterio:** consulta antes de cambiar, porque la imagen puede estar invertida.

### 6. Tabla en pantalla pequeña

Propón cómo adaptar una tabla de seis columnas a un ebook.

**Criterio:** opciones razonadas (dividir, transponer, convertir en lista) sin perder datos.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| «Fig. 4» remite a «Figura 5» | Cambios sin actualizar | Cruce completo tras cada cambio |
| Unidades mezcladas | Datos de varias fuentes | Unificar tras confirmar |
| Suma errónea | Redondeo o copia | Comprobar y consultar |
| Lista no paralela | Escritura rápida | Reagrupar por función |
| Pie intercambiado | Colocación manual | Comparar imagen y pie |
| Tabla cortada | Maqueta | Pruebas y repetición de encabezados |
| Imagen sin alternativa | Olvido | Añadir en el archivo digital |

El más peligroso es convertir unidades por suposición. La cifra queda con aspecto de correcta y nadie volverá a dudar. El segundo es revisar solo en el archivo de trabajo, cuando el problema nace en la maqueta.

## Autoevaluación

**1. ¿Por qué hacer una pasada aparte?**

<details><summary>Respuesta</summary>

Porque la lectura continua salta o pasa por encima de estos elementos y sus errores no aparecen.

</details>

**2. ¿Qué dos sentidos tiene el cruce de remisiones?**

<details><summary>Respuesta</summary>

Del texto al elemento y del elemento al texto, comprobando número y contenido.

</details>

**3. ¿Qué diferencia hay entre celda vacía, cero y «no aplica»?**

<details><summary>Respuesta</summary>

Sin dato, valor nulo medido y caso al que no corresponde la medida. Confundirlos cambia la información.

</details>

**4. ¿Qué exige una lista paralela?**

<details><summary>Respuesta</summary>

Elementos de la misma función gramatical y del mismo tipo lógico.

</details>

**5. ¿Qué haces si un total no suma?**

<details><summary>Respuesta</summary>

Señalarlo y consultar; puede ser redondeo o error en cualquiera de las cifras.

</details>

**6. ¿Qué problema trae depender solo del color?**

<details><summary>Respuesta</summary>

Se pierde al imprimir en blanco y negro y para quien no distingue colores.

</details>

**7. ¿Qué revisarías en la maqueta que no en el manuscrito?**

<details><summary>Respuesta</summary>

Cortes entre páginas, escala, posición respecto de la mención y legibilidad.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Pie de figura | caption | Texto que identifica una imagen |
| Referencia cruzada | cross-reference | Remisión de un lugar del libro a otro |
| Encabezado de tabla | table header | Fila o columna que nombra lo que sigue |
| Leyenda | legend | Clave de los símbolos o colores de un gráfico |
| Recuadro | sidebar | Bloque separado del texto principal |
| Texto alternativo | alt text | Descripción para quien no ve la imagen |
| Paralelismo | parallelism | Misma estructura en elementos equivalentes |

## Evidencia y criterio de aceptación

El artefacto es `revision-de-elementos.md`.

Lista de verificación:

- Inventario completo con menciones.
- Series consecutivas y remisiones comprobadas en ambos sentidos.
- Tablas con unidades, título y fuente revisados; sumas verificadas.
- Listas paralelas y contadas.
- Incidencias con gravedad y destinatario.
- Texto alternativo y revisión en salida.
- Lo no comprobado, declarado.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Comentarios sueltos sobre aspecto |
| Suficiente | Inventario y cruce con incidencias claras |
| Sólido | Gravedad, destinatarios, accesibilidad y maqueta comprobados |

## Límites

La clase no enseña diseño de información ni estadística: no certifica que un gráfico sea el adecuado ni que un análisis sea correcto. Los permisos de imágenes y datos dependen de la ley y de las licencias aplicables; no es asesoría legal. Las exigencias de accesibilidad y las convenciones de títulos y pies varían entre casas, sectores y países; verifica las del encargo.

Un asistente de inteligencia artificial puede redactar un texto alternativo o revisar una tabla, pero puede describir algo que no está o alterar cifras. Compara siempre con el original, decláralo y no subas imágenes o datos sin permiso.

### ¿Quién corrige el texto dentro de una imagen?

Quien tenga el archivo editable: normalmente diseño o el autor. El corrector localiza y describe el cambio, y luego comprueba la versión nueva.

### ¿Debo rehacer una tabla mal hecha?

Depende del encargo. Si el problema es de forma y puedes corregirlo en el archivo, hazlo con control de cambios. Si hay que reestructurar datos o decidir qué comparar, es trabajo de edición o de diseño y se propone, con su alcance, antes de hacerlo.

### ¿Cuánto tiempo hay que reservar?

Depende de la densidad de elementos. Un libro con muchas tablas puede requerir casi tanto tiempo como su prosa. Conviene declararlo al presupuestar y medirlo en una muestra antes de comprometer un plazo, en lugar de suponer que las páginas con figuras se leen más rápido porque tienen menos palabras.

### ¿Y si no puedo comprobar los datos de una tabla?

Revisa lo interno: unidades, sumas, orden y coherencia con el texto. Después deja por escrito que los valores no se cotejaron con su fuente, para que nadie lo dé por hecho.

### ¿Sirve una lista de comprobación?

Sí, si es corta y la adaptas a cada libro: numeración, títulos, unidades, menciones, fuente, maqueta y acceso. Marcar una casilla no sustituye mirar el elemento; la lista solo evita que olvides una de las preguntas cuando llevas muchas figuras seguidas y la atención empieza a caer.

## Fuentes

- *The Chicago Manual of Style*, University of Chicago Press: respalda criterios sobre tablas, figuras y pies. (verificada: https://www.chicagomanualofstyle.org/book/ed18/frontmatter/toc.html; consultada el 2026-12-25)
- José Martínez de Sousa, *Manual de estilo de la lengua española*, Trea: respalda criterios de presentación en español. (ficha confirmada: http://catalogue.bnf.fr/ark:/12148/cb456316790; consultada el 2026-12-25; contenido no consultado)
- W3C, *Web Content Accessibility Guidelines (WCAG)*: respalda el texto alternativo, encabezados de tabla y uso del color. (verificada: https://www.w3.org/TR/WCAG22/; consultada el 2026-12-25)
- Edward Tufte, *The Visual Display of Quantitative Information*, Graphics Press: respalda la atención a la honestidad de gráficos. (ficha confirmada: http://catalogue.bnf.fr/ark:/12148/cb48507876k; consultada el 2026-12-25; contenido no consultado)
- Real Academia Española y ASALE, *Ortografía de la lengua española*, Espasa, 2010: respalda símbolos y puntuación de listas. (ficha confirmada: http://catalogue.bnf.fr/ark:/12148/cb42370616r; consultada el 2026-12-25; contenido no consultado)

## Conexiones y siguiente paso

Se apoya en la verificación de datos, en la consistencia de nombres y datos y en la hoja de estilo. El bloque de estructura del libro profundiza en ilustraciones, figuras y permisos, y la corrección de textos técnicos usa mucho estas revisiones.

La clase siguiente cambia de terreno: en la poesía y el teatro el blanco, el corte de línea y el formato ya no son presentación, sino parte del sentido, y corregir exige otra prudencia.

---

<div align="center">

**[← Clase 19.21](../../19/21/README.md) · [📘 Bloque 19](../../../partes/19-correccion-y-edicion-profesional.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 19.23 →](../../19/23/README.md)**

[⏮ Bloque 18](../../../partes/18-oratoria-y-entrevista.md) · [Bloque 20 ⏭](../../../partes/20-construccion-integral-de-un-libro.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
