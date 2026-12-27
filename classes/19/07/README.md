<div align="center">

# 📗 Clase 19.07 — Corrección de pruebas

**Bloque 19 · Corrección y edición profesional · clase 7 de 36**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 19.06](../../19/06/README.md) · [📘 Bloque 19](../../../partes/19-correccion-y-edicion-profesional.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 19.08 →](../../19/08/README.md)**

[⏮ Bloque 18](../../../partes/18-oratoria-y-entrevista.md) · [Bloque 20 ⏭](../../../partes/20-construccion-integral-de-un-libro.md)

</div>

---

**Roles que más usan esta parte:** [Editor/a de adquisiciones](../../../roles/editor-adquisiciones.md) · [Editor/a de desarrollo](../../../roles/editor-desarrollo.md) · [Editor/a de línea y corrector/a de estilo](../../../roles/editor-linea-correccion-estilo.md) · [Corrector/a ortotipográfico y de pruebas](../../../roles/corrector-ortotipografico.md) · [Lector/a editorial y dictaminador/a](../../../roles/lector-editorial-dictaminador.md) · [Editor/a de revista y publicaciones seriadas](../../../roles/editor-revista.md)

## Antes de empezar

Has visto cómo el texto se corrige como archivo: construcción, coherencia, ortografía y tipografía. Ahora el mismo texto está **compuesto**: tiene páginas, márgenes, folios y títulos colocados. La corrección de pruebas revisa lo que quedó mal después de maquetar.

El caso conductor es la maqueta inventada de un libro de Jazmín Salazar, *Cuadernos de taller*, de unas ciento sesenta páginas. Cuando llega la primera prueba, se ven cosas que no existían en el manuscrito: una línea suelta al inicio de una página, un capítulo que empieza en página par cuando la maqueta exigía impar, la palabra «con-» partida y seguida de una continuación desafortunada, una cabecera con el título del capítulo anterior y una remisión a «la página 45» cuando la tabla ahora está en la 47. Ninguno de esos fallos es de redacción. Todos son de la página.

Vas a producir un archivo llamado `prueba-marcada.md`: una prueba marcada con erratas, cada una con su símbolo y página. Te apoyarás en Corrección ortotipográfica y prepararás Marcas de corrección y símbolos y Corrección de pruebas de imprenta, que añade la parte física.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Distinguir una prueba de un manuscrito y explicar qué problemas nuevos introduce la composición.
2. Detectar viudas, huérfanas, particiones problemáticas, calles y saltos de página defectuosos.
3. Verificar folios, cornisas, títulos, numeraciones, índices y remisiones.
4. Comparar una prueba con la anterior para descubrir cambios no deseados.
5. Marcar cada falla con su página, línea y símbolo o instrucción inequívoca.
6. Decidir qué cambios son oportunos en esta fase según gravedad y costo.
7. Organizar la revisión por capas para no saltarte elementos.

## Por qué importa

La prueba es la última barrera antes de imprimir o publicar. Lo que pasa aquí llega al lector. Además, los errores de maquetación son distintos de los lingüísticos: no los produce el autor ni se ven en el archivo de texto. Aparecen cuando el texto se vierte en una caja de cierto ancho, con una tipografía concreta y unas reglas de corte.

Cambiar en prueba cuesta. Una frase alargada puede empujar un renglón a la página siguiente, desplazar un capítulo y descuadrar el índice. Por eso el corrector de pruebas trabaja con una disciplina opuesta a la del editor de línea: toca lo imprescindible y prevé las consecuencias.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Composición | El texto se ajusta a una caja y genera cortes | Crea fallas que no estaban |
| Elementos fijos | Folios y cornisas se generan por plantilla | Un error se repite en cadena |
| Remisiones | Apuntan a páginas o elementos que se movieron | Envían al lector al sitio equivocado |
| Comparación | Prueba nueva frente a la anterior | Detecta pérdidas y cambios no pedidos |
| Marcado | Instrucciones inequívocas | Evita que se aplique mal |

## La idea, paso a paso

### Qué es una prueba

Una **prueba** es una copia de la obra compuesta, en papel o en un formato de página fija, destinada a revisarse antes de la versión definitiva. Históricamente se hablaba de **galeradas** para las primeras tiras de texto sin paginar y de **primeras** y **segundas pruebas** ya paginadas; hoy muchos equipos solo manejan archivos de página, pero los nombres siguen en uso con sentidos que varían entre talleres. Antes de empezar, pregunta qué fase tienes delante y qué se espera de ella.

La **corrección de pruebas** consiste en leer esas páginas buscando erratas que sobrevivieron, errores nuevos introducidos al maquetar y defectos de composición, y en marcarlos para que quien compone los corrija. Quien corrige pruebas, en general, no edita el archivo de maqueta: señala.

### El recorrido de una prueba

![Secuencia de seis momentos desde la primera maquetación hasta el visto bueno para imprimir, con marcado, aplicación y verificación de cambios](../../../assets/diagramas/clases/19-07-1.svg)

La secuencia muestra el ciclo completo: el texto compuesto se lee y se marca, otra persona aplica los cambios y una nueva prueba permite comprobarlos, seguida de una revisión de conjunto antes del visto bueno. La conclusión es que la corrección de pruebas no es una sola lectura, sino un intercambio entre quien señala y quien compone, y que cada vuelta necesita verificación. El esquema deja de valer como calendario fijo: un folleto corto puede resolverse con una sola prueba, y un libro con muchas tablas puede necesitar varias.

Antes de recibir la primera prueba, pide tres cosas. La primera, el archivo de texto aprobado, contra el que podrás comparar. La segunda, las pautas de maqueta de la colección: en qué página empiezan los capítulos, qué elementos llevan cornisa, qué hacer con las líneas sueltas y con las particiones. La tercera, la hoja de estilo, para no marcar como error lo que fue una decisión. Sin esas tres cosas trabajarás por intuición y señalarás como fallas cosas que son intencionales.

### Lo que la maquetación introduce

Al pasar el texto a la maqueta ocurren transformaciones: se importan estilos, se fijan anchos de columna, se parten palabras automáticamente, se insertan imágenes y notas. Cada una puede fallar.

Son frecuentes los **problemas de importación**: se pierde la cursiva de un título, aparece un doble espacio, una comilla recta sobrevive, un párrafo se une con el siguiente o se separa, un carácter se convierte en otro por un problema de fuente. También puede **perderse texto**: un bloque que no cupo en el marco y quedó oculto es un defecto grave y poco visible, porque la página se ve perfectamente normal.

Por eso una prueba no se lee solo buscando erratas: también se comprueba que esté todo, cosa que la clase Cotejo y lectura de confrontación desarrolla con detalle.

### Las zonas donde se esconden los errores

Hay lugares de una página compuesta que se leen menos y concentran más fallos. Los **primeros y últimos renglones** de cada página son el lugar de cortes y repeticiones. Los **principios de capítulo** suelen tener letra capital, versalitas o un estilo especial que puede perder una tilde o repetir una letra. Las **tablas** pierden alineación o filas. Los **pies de figura** se desplazan y acaban bajo la imagen equivocada. Los **textos dentro de imágenes** quedaron fuera de la corrección del archivo porque son parte de la ilustración.

Recorre también las páginas preliminares: portada, créditos, dedicatoria, índice. Se suelen maquetar aparte y con prisa. Un error en la portada o en el nombre de la autora es de los más visibles. Y no olvides la cubierta si forma parte de tu encargo: título, subtítulo, lomo y texto de contraportada deben coincidir con el interior.

### Viudas, huérfanas y líneas sueltas

Una **viuda** y una **huérfana** son líneas aisladas de un párrafo que quedan separadas del resto por un salto de página o de columna. La terminología no es uniforme: según la tradición, se llama viuda a la última línea de un párrafo que aparece sola al principio de una página y huérfana a la primera línea que queda sola al final. Algunos talleres usan los términos al revés, así que describe lo que ves: «una sola línea del párrafo al inicio de la página 37».

Muchas editoriales piden evitar al menos las que consisten en una línea muy corta al inicio de página. Los remedios son de composición: ajustar el espaciado del párrafo, repartir líneas entre páginas enfrentadas o, con permiso, modificar una palabra. El corrector marca; no decide qué técnica usar salvo que se le pida.

### Particiones de palabras

Los programas parten palabras con un guion al final de línea, según reglas de la lengua configuradas. Conviene comprobar que la configuración de idioma sea la correcta: un libro en español partido con reglas de otro idioma produce cortes absurdos. Revisa también las particiones que generan palabras malsonantes o ambiguas, las que separan una sigla o un nombre propio y las series largas de guiones seguidos al margen derecho, que muchas normas de composición limitan.

Una partición correcta puede ser fea o confusa: si al cortar una palabra queda una sílaba que se lee como otra, el lector tropieza. Se marca para que se ajuste.

### El color de la página

Los tipógrafos hablan del **color** de la página para referirse a la densidad de gris que forma el texto visto de lejos. Una página con color desigual tiene párrafos apretados junto a otros muy abiertos, lo que suele deberse a ajustes forzados para evitar líneas sueltas o a una justificación con pocas posibilidades de corte. No es una errata, pero sí un defecto que el lector siente como cansancio.

Para detectarlo, entorna los ojos o reduce la vista de la doble página hasta que las letras no se distingan. Los bloques más oscuros o más claros saltan a la vista. Márcalos indicando el párrafo y describe lo que ves, por ejemplo «espacios muy abiertos en las tres últimas líneas». Quien compone sabrá qué herramienta usar. No propongas reducir el cuerpo o el interlineado solo en ese párrafo: esa solución rompe la uniformidad de la obra.

### Calles y ríos

Cuando los espacios entre palabras se alinean verticalmente en varias líneas seguidas, se forman **calles** o ríos blancos que atraen la vista y rompen la lectura. Se ven mejor alejando la página o girándola. Son habituales en columnas estrechas y justificadas. Márcalas indicando las líneas; la solución suele ser ajustar el espaciado o la partición.

### Sangrías, espacios y jerarquías

Una composición correcta mantiene la jerarquía visual. Comprueba que el primer párrafo tras un título lleve o no sangría según la pauta de la colección, y que sea igual en todo el libro. Los espacios antes y después de las citas largas, las listas y los subtítulos deben ser constantes. Un subtítulo que se ha quedado con el estilo de párrafo normal se confunde con el texto y desaparece del índice automático.

Revisa además que los niveles de título sean reconocibles entre sí. Si el nivel dos y el tres se ven casi iguales, el lector pierde la estructura. Es una observación de diseño que conviene comunicar a quien compone, sin imponer una solución.

### Aperturas, blancos y páginas

Las convenciones de la colección suelen fijar que los capítulos empiecen en página impar, que va a la derecha, con el folio oculto y sin cornisa. Si en la maqueta de Jazmín un capítulo empieza en la par, la corrección implica añadir o quitar una página, y eso desplaza las siguientes. Comprueba la regla antes de marcarlo como error: otras colecciones permiten empezar en cualquiera.

Los blancos al final de capítulo pueden ser normales. Un blanco inesperado en medio, en cambio, sugiere que una imagen o una tabla saltó de sitio y dejó un hueco.

### Elementos fijos: folios, cornisas y títulos

El **folio** es el número de página; la **cornisa** o titulillo, el encabezado que repite título de libro, parte o capítulo. Se generan por plantillas, así que un error en una plantilla se repite en decenas de páginas. Comprueba que la numeración sea continua, que las romanas de las preliminares, si las hay, terminen donde empiezan las arábigas y que las páginas sin folio visible cuenten en la numeración.

En las cornisas, revisa que el texto corresponda al capítulo, que no estén en las aperturas si la maqueta las excluye y que no haya cabeceras de capítulo anterior en la primera página del siguiente.

Los **títulos** deben ser idénticos en la apertura, el índice y las cornisas, salvo abreviaciones pactadas. Un título **huérfano**, que queda al final de una página sin al menos unas líneas de texto, se marca.

### Comprobar los folios con un método

Para verificar la numeración no basta con pasar las páginas de prisa. Anota, al inicio y al final de cada capítulo, el número de página. Comprueba que el primero sea consecutivo al último del capítulo anterior, considerando las páginas en blanco que cuentan aunque no muestren folio. Revisa que las preliminares no salten ni repitan y que la numeración del índice coincida con esa lista. Es un control de dos minutos que evita un defecto que el lector percibe de inmediato.

### Numeraciones, notas y remisiones

Sigue las secuencias: capítulos, apartados, figuras, tablas, ecuaciones y notas. Comprueba que no haya saltos ni repeticiones. En las notas al pie, verifica que cada llamada tenga su nota, en la misma página cuando así lo exige la maqueta, y que la nota que continúa en otra página lo haga de forma comprensible.

Las **remisiones** («véase la página 45», «en la figura 3») son las que más fallan cuando el texto se mueve. Haz una lista de todas y compruébalas una a una cuando las páginas estén estables. En una segunda prueba, incluso una corrección pequeña anterior puede haber desplazado la tabla a otra página.

### El índice

El **índice** se revisa contra el texto, no contra el índice anterior. Cada título debe coincidir y cada página ser correcta. Si hay índice analítico, comprueba una muestra o, mejor, todas las entradas afectadas por cambios de paginación. Cualquier cambio posterior que mueva páginas obliga a regenerarlo y volver a verificarlo.

### Leer por capas

![Tres niveles de revisión de una página compuesta: la vista de conjunto, los elementos de la página y la lectura de cada línea](../../../assets/diagramas/clases/19-07-2.svg)

La figura muestra que una página se mira de tres maneras. Lo que se ve es que el detalle no basta: una errata se descubre leyendo, pero un folio repetido se ve pasando páginas y un margen desigual se ve alejando la vista. La conclusión es que conviene hacer al menos tres recorridos distintos. Deja de valer en un documento de una sola página, donde las tres miradas ocurren casi a la vez.

El orden práctico suele ser: primero la vista de conjunto, pasando dobles páginas; después los elementos fijos en serie, de la primera a la última página; al final la lectura línea por línea. Hacer las cornisas todas seguidas permite ver la que no corresponde.

### Comparar con la prueba anterior

La **comparación** consiste en poner la prueba nueva junto a la anterior marcada y comprobar dos cosas: que cada corrección pedida se aplicó bien y que no cambió nada más. Los errores de aplicación son comunes: se corrige una letra en la línea equivocada, se borra una palabra vecina o se introduce un salto que arrastra texto.

Mira también más allá de la línea corregida. Si el cambio alargó un párrafo, comprueba las líneas siguientes, los saltos de página y las remisiones. Cuando existen herramientas de comparación de archivos, ayudan a localizar diferencias, pero no juzgan si son correctas ni ven todo lo visual.

### Marcar sin ambigüedad

Cada falla debe poder localizarse y entenderse sin conversación. Indica página, línea y la instrucción. Las convenciones de signos, como marcas en el texto repetidas en el margen, forman un sistema que se verá en Marcas de corrección y símbolos; si el equipo trabaja con comentarios digitales, escribe instrucciones claras: «Cambiar “hubo” por “había”», «Subir la línea suelta a la página anterior».

Numera las marcas o ponlas en una tabla si el equipo lo prefiere. Si una falla se repite, indica que es global y da dos ejemplos, pero confirma que quien compone buscará todas.

### Integridad del texto: contar y comprobar

Antes de leer línea por línea, haz tres comprobaciones rápidas que detectan las pérdidas grandes. Primera, compara el índice con el original: ¿están todos los capítulos y apartados? Segunda, revisa el comienzo y el final de cada capítulo contra el archivo aprobado. Tercera, compara el número de figuras, tablas y notas de ambos. Si las cuentas no coinciden, hay algo perdido o duplicado y conviene localizarlo antes de seguir.

Ten presente que las notas al pie y los recuadros son especialmente vulnerables al importar, porque a veces quedan en una capa que no se imprime o se anclan a un párrafo que se movió. Busca cada llamada de nota y comprueba que su texto exista y corresponda. Un recuadro que aparece junto a un tema que no es el suyo confunde tanto como una errata.

### Qué no hacer en pruebas

![Cuatro cuadrantes que cruzan la gravedad del problema con el costo de arreglarlo en pruebas, para decidir qué hacer](../../../assets/diagramas/clases/19-07-3.svg)

La matriz cruza gravedad y costo. La conclusión es que la gravedad manda, pero el costo decide quién debe aprobar. Deja de valer cuando hay un riesgo legal o de integridad, como un dato falso sobre una persona: ese problema se eleva de inmediato, cueste lo que cueste, a quien puede decidir.

En pruebas no se mejora el estilo por gusto. Si una frase es correcta y podría ser más bonita, se deja. Si es incorrecta, se corrige con la mínima intervención, preferiblemente con una sustitución de longitud similar para no mover líneas. El corrector que reescribe en pruebas convierte la última fase en una primera.

### Leer como si fuera la primera vez

Quien corrige pruebas suele haber visto ya el texto, y la familiaridad hace que el ojo complete lo que no está. Hay formas de romper esa costumbre. Lee en otro soporte que el usado para la corrección anterior. Recorre los títulos y pies de figura seguidos, fuera de contexto. Para las erratas de letra, algunas personas leen en voz alta o siguiendo la línea con una regla, lo que impide saltar. Otras leen los párrafos en orden inverso cuando buscan errores mecánicos, porque así no se dejan llevar por el sentido.

Ninguna técnica reemplaza la atención descansada. Planifica sesiones cortas y deja las aperturas y las páginas preliminares para cuando estés más fresco. Si trabajas contra el reloj, di con franqueza qué parte no pudiste revisar en lugar de declarar el libro revisado.

### Archivos de página fija y pantalla

Muchas pruebas llegan como PDF. Ventajas: la composición es estable y se puede anotar. Riesgos: en pantalla se leen peor los espacios y la doble página. Activa la vista de dos páginas con cubierta para ver las aperturas como en el libro. Si puedes, imprime una muestra. Las herramientas de búsqueda del visor ayudan con palabras, pero no detectan calles ni blancos.

### Nombrar y guardar las versiones

La mayoría de los desastres en pruebas no son de lectura sino de archivos: se marca una versión vieja, se envía el PDF equivocado o dos personas corrigen copias distintas. Usa un nombre con título, fase, número y fecha, por ejemplo `cuadernos-prueba2-2026-03-04.pdf`, y no reutilices un nombre para un contenido distinto. Antes de empezar a leer, confirma con quien compone cuál es la versión vigente.

Conserva cada prueba marcada tal como la enviaste. Si más tarde se discute si una falla se señaló, el archivo responde. Guarda también la lista de decisiones de la fase de pruebas, incluidas las que se rechazaron y quién las rechazó.

### Quién da el visto bueno

El **visto bueno** (o «para imprenta») es la aprobación de una versión por quien está autorizado. No es tarea del corrector salvo que se acuerde. Guarda la versión aprobada y el historial de cambios, porque las disputas sobre quién aprobó qué son comunes y se resuelven con los archivos, no con la memoria.

### Organizar el trabajo cuando hay varias personas

En equipos pequeños, dos personas pueden revisar la misma prueba. Lo útil es repartir tareas en vez de duplicarlas: una hace los elementos fijos y las remisiones, otra lee línea por línea. Después se consolidan las marcas en un solo documento para que quien compone no reciba instrucciones contradictorias. Si dos personas marcan de distinta forma la misma línea, se resuelve antes de enviar.

El autor también revisa, pero su lectura no sustituye la del corrector: conoce demasiado bien su texto y tiende a reescribir. Conviene enviarle la prueba con una instrucción clara sobre qué puede cambiar y con qué plazo. Sus correcciones se revisan con la misma cautela, porque una frase nueva es una frase sin corregir.

## Ejemplo guiado

### Caso 1: tres páginas de la maqueta

El fragmento es una descripción ficticia de lo que Jazmín ve en sus páginas 36 a 38.

La página 36 termina con el título «El papel y la fibra» solo, sin texto debajo. La 37 empieza con una línea de tres palabras que cierra el párrafo anterior al título que ya apareció. En la 38, la cornisa dice «Capítulo 2» cuando el capítulo en curso es el 3. En la línea 12 la palabra «construcción» aparece partida como «const-rucción», un corte que contradice las reglas del español y que suele delatar un idioma mal configurado en la maqueta, y en la línea 20 hay un doble espacio antes de «costura».

**Paso 1, vista de conjunto.** Se ve el título huérfano y la línea suelta.

**Paso 2, elementos fijos.** La cornisa de la 38 está equivocada. Se comprueba si ocurre en otras páginas del capítulo 3: sí, en todas, de modo que es la plantilla.

**Paso 3, línea por línea.** El doble espacio y la partición.

**Marcado.**

| Pág. | Línea | Falla | Instrucción |
| --- | --- | --- | --- |
| 36 | última | Título sin texto | Llevar el título a la página 37 con su texto |
| 37 | 1 | Línea suelta de cierre | Evitar la línea aislada |
| 38 | cornisa | Capítulo equivocado | Corregir plantilla del capítulo 3; revisar todas |
| 38 | 12 | Partición incorrecta | Cambiar «const-rucción» por «cons-trucción» y revisar el idioma de partición |
| 38 | 20 | Doble espacio | Dejar un espacio |

**Paso 4, segunda prueba.** Jazmín comprueba que el título pasó a la 37, pero la corrección de la línea suelta ha empujado texto y ahora una remisión de la página 80 a la tabla de la página 39 es falsa: la tabla está en la 40. Se marca en la nueva prueba. Este caso muestra por qué una corrección nunca se da por cerrada hasta ver sus efectos.

### Caso 2: un error nuevo y silencioso

> «La cola de conejo se prepara al baño maría, sin que hierva».

En la prueba anterior la frase decía eso. En la nueva, por un fallo al aplicar otra corrección, quedó «La cola de conejo se prepara al baño maría, que hierva». La frase es gramatical y no se detecta leyendo sola, pero es exactamente lo contrario de la instrucción. Solo la comparación con la prueba anterior la encuentra. La marca es: «Reponer “sin” antes de “que hierva”», con prioridad alta porque la instrucción invertida podría arruinar el trabajo del lector.

### Caso 3: el índice que quedó atrás

Imagina que tras la segunda prueba se añadió una fotografía en el capítulo 4. El capítulo 5 se desplazó una página, pero el índice ya se había verificado y nadie lo regeneró. El índice anuncia «La costura francesa» en la página 98 y el texto está en la 99. El lector abre la 98 y encuentra el final de otro apartado.

El remedio no es corregir el número a mano sin más. Primero se pregunta cómo se genera el índice: si es automático, se actualiza desde los estilos y se verifica entero; si es manual, se revisan todas las entradas posteriores a la página desplazada. Luego se revisan las remisiones internas. Este caso muestra por qué el índice y las remisiones se comprueban cuando la paginación está cerrada, y se vuelven a mirar después de cualquier cambio que mueva contenido.

## Práctica

### Taller: marca una prueba

**Materiales.** Un texto propio de unas diez páginas maquetado en un procesador con columnas o una plantilla de libro, exportado a PDF. Pide a un compañero que introduzca de forma deliberada ocho fallos sin decirte cuáles.

**Tiempo.** Unas dos horas.

1. **Preparación (10 min).** Anota las reglas de la maqueta: apertura de capítulos, folios, cornisas.
2. **Vista de conjunto (20 min).** Dobles páginas, blancos, aperturas, calles.
3. **Elementos fijos (20 min).** Folios, cornisas, títulos, numeraciones.
4. **Línea por línea (40 min).** Erratas, particiones, líneas sueltas.
5. **Remisiones e índice (15 min).**
6. **Comparación (15 min).** Coteja con la versión anterior del texto.

**Entregables.** `prueba-marcada.md` con una tabla de fallas (página, línea, símbolo o instrucción, gravedad) y el PDF anotado.

**Comprobación.** Cuenta cuántos de los ocho fallos sembrados detectaste y en qué recorrido aparecieron los que se escaparon.

### Variante: prueba en papel

Si puedes imprimir unas páginas, marca en ellas a mano con un bolígrafo de color visible y anota en el margen la corrección junto a la línea. Compara con tu marcado en pantalla. Muchas personas descubren que en papel ven mejor los problemas de composición y en pantalla localizan antes las repeticiones de una palabra mediante la búsqueda. No hay un soporte mejor en general; conoce cuál te deja escapar cada tipo de falla y combínalos según el encargo.

### Nota de entrega de la prueba

Cierra el taller redactando una nota de no más de diez líneas que resuma qué revisaste, qué encontraste ordenado por gravedad y qué no pudiste comprobar. Separa tres grupos: lo corregido y verificado, lo marcado que falta aplicar y lo que requiere una decisión de otra persona. La prueba de calidad es sencilla: quien lea solo la nota debe saber si puede aprobar la versión o qué le falta para poder hacerlo. Si no pudiste revisar el índice o las remisiones porque las páginas aún cambiarán, dilo con esas palabras para que nadie lo dé por hecho.

## Ejercicios

### 1. Clasifica fallas

Para diez fallas inventadas, decide si nacieron en el manuscrito o en la composición.

**Criterio de aceptación:** cada respuesta razonada. **Solución comentada:** las particiones, cornisas y líneas sueltas son de composición; una concordancia suele ser del texto, aunque a veces un cambio mal aplicado la rompe.

### 2. La regla antes del error

Ante un capítulo que empieza en par, escribe qué preguntarías antes de marcarlo.

**Criterio:** la pregunta remite a la norma de la colección. **Pista:** mira cómo empiezan los demás.

### 3. Lista de remisiones

Extrae todas las remisiones de un texto y diseña cómo verificarlas.

**Criterio:** incluyes figuras, tablas, páginas y «más arriba». **Pista:** «como vimos antes» también es una remisión.

### 4. Instrucciones inequívocas

Reescribe cinco marcas vagas («arregla esto», «queda raro»).

**Criterio:** otra persona puede aplicarlas sin preguntar. **Pista:** verbo, texto original y texto nuevo.

### 5. Comparación dirigida

Toma dos versiones de una página con tres diferencias y encuéntralas sin herramienta.

**Criterio:** las tres localizadas y descritas. **Pista:** lee de atrás hacia delante por párrafos.

### 6. Decide en la matriz

Clasifica cinco problemas inventados en la matriz de gravedad y costo.

**Criterio:** justificas quién debe aprobar. **Pista:** un nombre mal escrito en la portada no es leve.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Se lee como manuscrito | No se miran los elementos de página | Recorrer en capas |
| Remisiones falsas al imprimir | Verificación antes de estabilizar páginas | Revisar al final |
| Correcciones mal aplicadas | No se compara con la anterior | Cotejar cada cambio y su entorno |
| Cambios de estilo en prueba | Confundir fases | Intervención mínima |
| Instrucciones que se entienden mal | Marcas vagas | Página, línea, original y nuevo |
| Se asume que todo el texto está | No se comprueba integridad | Cotejar contra el original |

El más grave es el último: un párrafo ausente puede no notarse en una lectura fluida porque las frases de alrededor se unen de modo plausible. Verifica principios y finales de capítulo y cada cambio de página.

El segundo es el tercero. La confianza en que «ya lo marqué» lleva a no mirar. Cada corrección es una intervención que puede fallar, y la comprobación es parte del encargo.

## Autoevaluación

**1. ¿Por qué pueden aparecer errores nuevos en pruebas?**

<details><summary>Respuesta</summary>

Porque la maquetación importa estilos, corta líneas, coloca elementos y aplica correcciones, y cada paso puede alterar o perder texto.

</details>

**2. ¿Qué es una línea huérfana o viuda?**

<details><summary>Respuesta</summary>

Una línea aislada de su párrafo por un salto de página o columna; la asignación de cada nombre varía según la tradición, así que conviene describirla.

</details>

**3. ¿Por qué verificar las remisiones al final?**

<details><summary>Respuesta</summary>

Porque cambios posteriores mueven páginas y vuelven falsas las que antes eran correctas.

</details>

**4. ¿Qué haces si una frase correcta te parece fea en prueba?**

<details><summary>Respuesta</summary>

Dejarla. No es fase de estilo; cambiarla puede mover páginas.

</details>

**5. Una cornisa está mal en una página. ¿Qué compruebas?**

<details><summary>Respuesta</summary>

Todas las páginas del capítulo: suele ser un fallo de plantilla que se repite.

</details>

**6. ¿Qué dos cosas verifica la comparación con la prueba anterior?**

<details><summary>Respuesta</summary>

Que los cambios pedidos se aplicaron bien y que no cambió nada más.

</details>

**7. ¿Quién da el visto bueno?**

<details><summary>Respuesta</summary>

La persona autorizada según el acuerdo; no necesariamente el corrector.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Prueba | proof | Copia compuesta de la obra para revisar. |
| Galerada | galley proof | Prueba temprana sin paginar; uso variable. |
| Viuda y huérfana | widow and orphan | Líneas aisladas de su párrafo por un salto. |
| Calle | river | Alineación vertical de espacios blancos. |
| Folio | folio | Número de página. |
| Cornisa | running head | Encabezado repetido en las páginas. |
| Remisión | cross-reference | Referencia a otro lugar de la obra. |
| Visto bueno | sign-off | Aprobación de una versión para producir. |

## Evidencia y criterio de aceptación

El artefacto es `prueba-marcada.md`: una prueba marcada con erratas, cada una con su símbolo y página.

Lista de verificación:

- Cada falla tiene página, línea y símbolo o instrucción.
- Se revisaron folios, cornisas, títulos, numeraciones e índice.
- Las remisiones se comprobaron.
- Hubo comparación con la versión anterior.
- No hay cambios de gusto.
- Los problemas graves se elevaron.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Detección | Solo erratas evidentes | Erratas y defectos de página | Incluye efectos en cadena |
| Marcado | Ambiguo | Aplicable sin consulta | Con prioridad y alcance global |
| Verificación | No compara | Compara cambios | Comprueba entorno y remisiones |

## Límites

La corrección de pruebas no sustituye la edición ni la corrección anterior: si la prueba llega llena de errores, el problema es de proceso y debe decirse. Las convenciones de composición varían entre editoriales, países y géneros; la que aquí se describe no es universal. Los libros electrónicos de texto fluido no tienen páginas fijas, por lo que varias de estas comprobaciones no aplican igual: lo verás en Corrección de ebooks y archivos digitales.

Las herramientas de comparación y de inteligencia artificial pueden ayudar a encontrar diferencias o erratas, pero no ven bien los problemas visuales y pueden señalar cosas correctas. Úsalas como apoyo, no como visto bueno, respeta la confidencialidad y declara su uso. En accesibilidad, si el producto final es digital, la estructura de encabezados y el texto alternativo se revisan con criterios propios. Lo legal de los contenidos depende de la ley aplicable; esto no es asesoría legal.

### ¿La prueba digital necesita la misma revisión que la de papel?

Necesita la misma exigencia, con comprobaciones adaptadas. En un PDF para imprenta se revisa la página como en papel. En un archivo destinado a leerse en pantallas conviene probar además que los enlaces del índice lleven a donde dicen y que las notas se puedan abrir y cerrar sin perder el lugar.


Depende de la complejidad. Un texto corrido puede necesitar menos que un libro con tablas, imágenes e índices. No hay un número universal: conviene planificar al menos una segunda para verificar la primera.

### ¿Cuánto debe durar una sesión de lectura de pruebas?

La que puedas sostener con atención plena. Si empiezas a releer un renglón varias veces o a no recordar la página que acabas de pasar, detente. Anotar la hora y la página donde paraste ayuda a retomar sin dejar un tramo sin leer ni revisar dos veces el mismo.

### ¿Qué hago si detecto un error después del visto bueno?

Avisa enseguida a quien tomó la decisión de producir, con página y descripción exactas. Puede que todavía se pueda detener la impresión o corregir un archivo digital; si no, se anota para la siguiente reimpresión o para una fe de erratas. Lo importante es informar sin demora y sin ocultar, porque cuanto antes se sepa, más opciones hay.

### ¿Puedo corregir directamente en la maqueta?

Solo si ese es tu encargo y dominas el programa. En caso contrario, marca y deja que quien compone aplique, para no romper estilos sin darte cuenta.

## Fuentes

- José Martínez de Sousa, *Manual de edición y autoedición*, Pirámide. Qué respalda: fases de pruebas y composición. (ficha confirmada: https://www.goodreads.com/book/show/2998903; consultada el 2026-12-25; contenido no consultado)
- ISO 5776, *Graphic technology. Symbols for text correction*, Organización Internacional de Normalización. Qué respalda: la existencia de un sistema de signos de corrección. (sin confirmar)
- *The Chicago Manual of Style*, University of Chicago Press. Qué respalda: la revisión de pruebas y elementos de página. (verificada: https://www.chicagomanualofstyle.org/book/ed18/frontmatter/toc.html; consultada el 2026-12-25)
- Robert Bringhurst, *The Elements of Typographic Style*, Hartley & Marks. Qué respalda: criterios de composición como líneas sueltas y partición. (ficha confirmada: http://catalogue.bnf.fr/ark:/12148/cb42459814j; consultada el 2026-12-25; contenido no consultado)
- Real Academia Española y ASALE, *Ortografía de la lengua española*. Qué respalda: división de palabras a fin de línea. (oficial; ficha confirmada: http://catalogue.bnf.fr/ark:/12148/cb42370616r; consultada el 2026-12-25; contenido no consultado)

## Conexiones y siguiente paso

Esta clase recoge el texto que dejó Corrección ortotipográfica y lo mira compuesto. Los signos se desarrollan en Marcas de corrección y símbolos, la parte física en Corrección de pruebas de imprenta y los formatos digitales en Corrección de ebooks y archivos digitales.

El siguiente paso es Cotejo y lectura de confrontación. Ya has visto que una comparación puede encontrar lo que ninguna lectura sola descubre. Ahora aprenderás a hacerla de forma sistemática para comprobar que el texto nuevo reproduce fielmente el anterior.

---

<div align="center">

**[← Clase 19.06](../../19/06/README.md) · [📘 Bloque 19](../../../partes/19-correccion-y-edicion-profesional.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 19.08 →](../../19/08/README.md)**

[⏮ Bloque 18](../../../partes/18-oratoria-y-entrevista.md) · [Bloque 20 ⏭](../../../partes/20-construccion-integral-de-un-libro.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
