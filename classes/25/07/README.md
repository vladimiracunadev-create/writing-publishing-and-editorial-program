<div align="center">

# 📗 Clase 25.07 — Jerarquías y estilos de párrafo

**Bloque 25 · Tipografía, diseño y producción física · clase 7 de 24**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 25.06](../../25/06/README.md) · [📘 Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 25.08 →](../../25/08/README.md)**

[⏮ Bloque 24](../../../partes/24-software-y-produccion-editorial.md) · [Bloque 26 ⏭](../../../partes/26-digital-publishing-epub-y-accesibilidad.md)

</div>

---

**Roles que más usan esta parte:** [Corrector/a ortotipográfico y de pruebas](../../../roles/corrector-ortotipografico.md) · [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Diseñador/a editorial y maquetador/a](../../../roles/disenador-editorial-maquetador.md) · [Ilustrador/a](../../../roles/ilustrador.md) · [Diseñador/a de cubiertas](../../../roles/disenador-cubiertas.md) · [Especialista en preprensa y producción gráfica](../../../roles/especialista-preprensa.md)

## Antes de empezar

En la parte sobre software aprendiste, con Word y estilos, que un estilo es un conjunto de atributos con nombre. En Tipografía para texto, títulos y notas armaste una hoja con la letra de cada elemento. En Retícula, mancha y márgenes fijaste la página y su ritmo vertical. Esta clase une las tres cosas: transforma las decisiones en un sistema que el programa puede aplicar, revisar y cambiar.

La idea central es separar dos preguntas. La primera es qué es este fragmento: un título de capítulo, una cita, un paso numerado. La segunda es cómo se ve. Los estilos responden la primera al asignar un nombre y la segunda en la definición de ese nombre. Cuando las separas, puedes cambiar el aspecto sin volver a identificar nada.

El caso conductor es el de Palmira Antivil, personaje inventado, que recibe el manuscrito de un manual de huerta escrito por cuatro personas. Cada una formateó a su gusto. Hay títulos en negrita de 14, otros en mayúsculas de 12, advertencias en rojo, sangrías hechas con la barra espaciadora y listas numeradas a mano. Tiene que maquetarlo y, en dos semanas, llegarán cambios.

La evidencia es una **guía de estilos con niveles, parámetros y un capítulo de prueba maquetado con ellos**.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Definir una jerarquía de niveles que refleje la estructura del contenido.
2. Distinguir estilos de párrafo de estilos de carácter y usar cada uno para lo suyo.
3. Organizar estilos con herencia para que un cambio se propague de forma prevista.
4. Configurar espacios, sangrías, saltos y reglas de conservación dentro del estilo.
5. Limpiar un original formateado a mano sin perder cursivas ni distinciones de sentido.
6. Documentar una guía de estilos que otra persona pueda aplicar.
7. Explicar por qué los estilos son la base de la estructura en formatos digitales accesibles.

## Por qué importa

Una página permite ver qué importa más porque alguien lo decidió y lo aplicó con constancia. Si el nivel dos cambia de aspecto entre capítulos, la persona no sabe si bajó o subió en la estructura. En un manual, puede no darse cuenta de que una advertencia pertenece al paso anterior.

Los estilos tienen además un efecto de producción. Un sumario se genera solo si los títulos están marcados como títulos. La cornisa puede tomar el nombre del capítulo. La exportación a un libro electrónico produce encabezados que un lector de pantalla puede recorrer. Nada de eso funciona con un párrafo que solo «parece» un título.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Jerarquía | Niveles ordenados y distinguibles | Permite entender y navegar |
| Estilo de párrafo | Atributos aplicados al párrafo entero | Coherencia y cambios globales |
| Estilo de carácter | Atributos aplicados a un fragmento | Conserva énfasis y funciones internas |
| Herencia | Un estilo se basa en otro | Cambios controlados y menos repetición |
| Estructura | El nombre declara la función | Sumarios, exportación y accesibilidad |

## La idea, paso a paso

### Jerarquía: primero es estructura

Jerarquizar es ordenar por dependencia: una parte contiene capítulos, un capítulo contiene secciones, una sección puede contener subsecciones. Antes de pensar en tamaños, escribe el esquema del libro como una lista sangrada. Si ahí hay un problema, el diseño no lo resolverá.

Problemas habituales del esquema: un nivel con un solo hijo, que suele indicar que sobra; un salto del nivel uno al tres; títulos del mismo nivel que no son del mismo tipo, como «Riego», «Cómo plantar ajos» y «Advertencia», o una profundidad de cinco niveles que nadie distinguirá. Son asuntos editoriales que se consultan con la autoría.

Una pauta razonable para muchos libros es que tres niveles de títulos dentro del capítulo ya son bastantes. No es un límite legal: una obra de referencia puede necesitar más y entonces suele numerarlos para que la posición sea evidente.

### Cómo se hace visible un nivel

La vista ordena por señales: tamaño, peso, blanco, posición, caja, estilo y color. Cada nivel debe tener una combinación distinta y la diferencia debe ir en el sentido correcto: lo que manda no puede verse menos que lo que depende de ello.

El blanco es especialmente eficaz. Un título se entiende como comienzo de lo que sigue cuando tiene más espacio por encima que por debajo. Si los dos espacios son iguales, parece flotar entre dos bloques. Si hay más debajo, se pega al texto anterior.

Un ejemplo con texto a 10,5 sobre 14: nivel uno, 16 puntos, redonda, dos líneas de aire antes; nivel dos, 11 puntos en seminegrita, una línea antes; nivel tres, 10,5 en cursiva, media línea antes. Se distinguen aislados. El contraejemplo: 16, 15 y 14 puntos, todos en negrita, con el mismo espacio. Solo se sabe el nivel comparando, y nadie lee así.

### Estilos de párrafo y de carácter

Un **estilo de párrafo** se aplica al párrafo completo. Controla familia, cuerpo, interlineado, alineación, sangrías, espacios anterior y posterior, tabulaciones, partición, idioma y comportamiento en los saltos de página.

Un **estilo de carácter** se aplica a un fragmento dentro del párrafo: una palabra extranjera, el título de un libro citado, el nombre de un botón, el término que se define. Solo debe declarar lo que cambia; todo lo demás lo hereda del párrafo. Así, «énfasis» funciona igual en el texto que en una nota: se vuelve cursivo sin cambiar de tamaño.

La tentación es dar formato directo: seleccionar y pulsar la cursiva. Se ve igual, pero el programa no sabe si es un énfasis, un título o un nombre científico. Si mañana la norma pide otra marca para uno de esos casos, habrá que revisar todas las cursivas a ojo. No hace falta un estilo por cada matiz; hace falta uno por cada función que puedas necesitar tratar distinto.

### Nombrar por función

«Negrita 12 rojo» describe un aspecto que puede cambiar. «Advertencia» describe una función que no cambia. Usa nombres de función: Capítulo, Sección, Texto, Texto primero, Cita, Lista numerada, Advertencia, Pie de foto. Agrupa o prefija para que se encuentren: «Título 1», «Título 2», «Lista, números», «Lista, viñetas».

Acuerda los nombres con quienes entregan originales. Si el procesador y el maquetador usan los mismos, la importación puede asignarlos automáticamente. Si no, habrá que hacer una correspondencia.

### Herencia

La mayoría de programas permiten **basar** un estilo en otro. El hijo copia los atributos del padre y solo declara las diferencias. Si cambias la familia en el padre, los hijos la cambian, salvo que hayan fijado la suya.

![Niveles anidados que muestran un estilo base del que derivan el cuerpo de texto, sus variantes y finalmente los estilos de carácter](../../../assets/diagramas/clases/25-07-1.svg)

La primera figura muestra la cadena desde un estilo base. La conclusión es que las decisiones comunes se toman una vez y las particulares quedan a la vista. Deja de valer cuando la cadena se alarga y cruza tipos distintos: si el título se basa en el texto, subir la sangría del texto sangrará los títulos sin que nadie lo haya querido. Los títulos suelen merecer su propia rama.

Antes de cambiar un padre, mira quiénes dependen de él. Y después del cambio revisa páginas con todos los tipos de elementos, no solo la que estabas mirando.

Muchos programas permiten además definir el **estilo siguiente**: al terminar un título, el párrafo nuevo toma «Texto primero», y después «Texto». Ahorra clics y evita que el primer párrafo quede con sangría.

### Cuando la jerarquía se numera

Numerar títulos añade una señal que no depende de la vista: «3.2.1» dice por sí solo que se trata del tercer nivel. Es habitual en manuales, normas internas y obras académicas, donde hay remisiones del tipo «véase 3.2». En narrativa y ensayo literario suele sobrar.

Si numeras, hazlo con la numeración automática ligada a los estilos de título, de modo que insertar un apartado renumere los siguientes. Y comprueba las remisiones: un número escrito a mano en mitad de un párrafo no se enterará del cambio. La numeración tampoco arregla una estructura confusa. Si el lector necesita «4.3.2.1.5» para situarse, el libro pide reorganizarse.

### Los comienzos y finales de bloque

Muchos problemas de jerarquía aparecen en las fronteras. Un título seguido inmediatamente de otro título suma dos espacios anteriores y deja un hueco exagerado. Una lista que termina antes de un párrafo sin separación parece continuar. Una cita en bloque seguida de la explicación del autor debe dejar claro dónde vuelve su voz.

Se resuelven definiendo qué ocurre en cada combinación frecuente. Algunos programas permiten ajustar el espacio entre párrafos del mismo estilo de forma distinta al de estilos diferentes; otros obligan a crear una variante, como «Sección tras capítulo». Haz variantes solo para combinaciones que se repitan. La prueba consiste en poner juntas, en una página de ensayo, todas las parejas posibles de elementos y mirar. Es una página que nadie leerá y que evita muchos disgustos.

### El estilo como acuerdo de trabajo

En un equipo, los estilos son un contrato. La autoría puede entregar con un juego reducido: título de capítulo, dos niveles de subtítulo, texto, cita, lista, nota. La edición revisa que cada párrafo tenga el correcto. La maquetación define su aspecto. La corrección señala cuando algo está mal marcado, no solo mal escrito.

Para que funcione, entrega una plantilla y una nota de media página con tres reglas, por ejemplo: no uses la barra espaciadora para sangrar; no des formato directo a los títulos; si no encuentras el estilo que necesitas, escribe un comentario. La tercera es la más importante, porque sin ella cada persona inventa su solución. Las notas largas con cuarenta instrucciones no se leen.

Al recibir los archivos, comprueba antes de editar. Un recorrido rápido por el esquema del documento muestra en segundos si los títulos están marcados. Corregirlo en ese momento cuesta minutos; hacerlo después de la maqueta cuesta una nueva ronda de pruebas.

### Espacios, sangrías y saltos dentro del estilo

Lo que muchas personas hacen con la tecla de retorno o la barra espaciadora tiene un lugar en la definición. La sangría de primera línea es un atributo. El blanco antes y después, otro. El comienzo de capítulo en página nueva o en página impar, otro.

Las reglas de conservación evitan desastres sin tocar nada a mano. «Conservar con el siguiente» impide que un título quede solo al pie. «Mantener líneas juntas» evita que un párrafo breve o una advertencia se parta. El control de líneas viudas y huérfanas fija cuántas líneas como mínimo pueden quedar separadas. Úsalas con medida: si todo debe conservarse con todo, el programa producirá páginas medio vacías.

### Listas, tablas y elementos especiales

Las listas numeradas deben usar la numeración automática vinculada al estilo. Una numeración escrita a mano se rompe cuando se inserta un paso. Define si la lista reinicia en cada sección y comprueba las referencias del tipo «ver paso 4», que no se actualizan solas salvo que sean referencias cruzadas reales.

Las tablas pueden tener estilos propios de tabla y celda, además de los de párrafo para su contenido. Marca la fila de encabezado como tal: permite que se repita si la tabla salta de página y, en formatos accesibles, que se anuncie qué es cada columna.

Los recuadros y advertencias conviene definirlos como estilo, con su filete o fondo, y con la palabra que los identifica. Si la única señal es el color rojo, se perderá en una impresión en negro y para quien no distingue bien los colores.

### Coherencia y modificabilidad

![Comparación entre aplicar atributos sueltos en cada párrafo y asignar estilos con nombre según su función](../../../assets/diagramas/clases/25-07-2.svg)

La comparación expone el costo diferido del formato manual: no se nota hasta que hay que cambiar. La conclusión es que los estilos se rentabilizan con la primera corrección global. No valen como garantía: un documento puede tener estilos y estar lleno de excepciones locales encima. Muchos programas señalan esas **sobrescrituras** con una marca; revísalas y decide si sobran o si revelan un estilo que falta.

El ejemplo típico es cambiar el cuerpo de todos los subtítulos. Con estilos, se modifica un número. Sin ellos, hay que buscar cada uno y confiar en no olvidar ninguno. Y después del ajuste, vigila la paginación: un cambio de medio punto puede mover saltos, sumario y referencias.

### Sumarios, cornisas y referencias

Un sumario automático recoge los párrafos con ciertos estilos y sus páginas. Por eso un título sin estilo desaparece del índice, y un párrafo de texto con estilo de título aparece donde no debe. Revisar el sumario es una forma rápida de auditar la estructura. Las cornisas variables y las referencias cruzadas funcionan por el mismo principio. Actualízalos al final y vuelve a revisarlos.

### Estructura para la publicación digital y la accesibilidad

En un libro electrónico, el estilo se traduce, si la exportación está bien configurada, en marcas de estructura y reglas de presentación. En HTML, un título de nivel dos es un encabezado de nivel dos; un párrafo grande y en negrita sigue siendo un párrafo. Las tecnologías de apoyo permiten saltar de encabezado en encabezado solo si existen.

Por eso, muchos programas permiten asociar a cada estilo una etiqueta de exportación. Define la correspondencia: Capítulo a encabezado de nivel uno, Sección a nivel dos, Cita a cita en bloque, Lista a lista. El aspecto lo decidirá la hoja de estilos del libro digital y, en parte, la persona lectora. Lo estudiarás en la parte sobre publicación digital, EPUB y accesibilidad.

### Limpiar un original ajeno

![Secuencia de seis pasos para convertir un documento formateado a mano en uno estructurado con estilos sin perder información](../../../assets/diagramas/clases/25-07-3.svg)

La secuencia protege la información antes de ordenar. La conclusión es que no se debe «borrar todo el formato» de entrada, porque con él desaparecen cursivas, superíndices o distinciones que significaban algo. El esquema deja de bastar si el documento tiene tablas complejas, ecuaciones o control de cambios pendiente; resuélvelos aparte y antes.

La búsqueda y sustitución por atributos ayuda: puedes buscar todo lo que esté en cursiva y aplicarle el estilo «énfasis» de una vez. Activa la visualización de caracteres ocultos para ver dobles retornos, tabulaciones y espacios repetidos. Haz cada sustitución global sobre una copia y comprueba cuántos cambios informa; una cifra inesperada es una alarma.

### Cuántos estilos

Tan pocos como permita la estructura y tantos como funciones reales haya. Cinco estilos no alcanzan para un manual con pasos, advertencias, tablas y glosario. Sesenta, con nombres como «Texto 2 bis», indican que cada excepción se convirtió en estilo. Revisa periódicamente cuáles no se usan y cuáles son idénticos.

### Estilos de objeto, de tabla y páginas tipo

Los programas de maquetación extienden la misma idea a otros elementos. Un **estilo de objeto** fija cómo se comporta un marco: su filete, su fondo, su margen interior, cómo lo rodea el texto. Un **estilo de tabla** reúne líneas y rellenos, y un estilo de celda, la alineación y el aire de cada casilla. Una **página maestra** o página tipo contiene lo que se repite en muchas páginas: folio, cornisa, posición de la mancha.

La lógica no cambia: se define una vez, se aplica muchas y se corrige en un solo lugar. En el manual de huerta, el recuadro de advertencia puede combinar un estilo de objeto para el marco y un estilo de párrafo para su texto. Si las fotografías llevan todas el mismo margen respecto al pie, eso también es un estilo y no una medida que alguien recuerda.

Conviene no confundir niveles. La página maestra no decide la jerarquía del texto, y el estilo de párrafo no debería simular la posición de un folio a fuerza de saltos de línea. Cada herramienta tiene su trabajo, y una maqueta ordenada se reconoce porque al preguntar dónde se cambia algo hay una sola respuesta.

### Versiones y cambios tardíos

El libro real cambia mientras se maqueta. Llega una sección nueva, desaparece otra, la autoría reordena capítulos. Con un sistema de estilos, lo nuevo entra ya formateado si viene marcado; sin él, cada añadido trae su propio aspecto.

Guarda una copia del archivo antes de cada cambio grande y anota en un registro breve qué se modificó: «cuerpo de Sección de 14 a 13,5; motivo, dos títulos pasaban a tres líneas». Después de modificar, repite la comprobación de sumario, referencias, saltos y páginas enfrentadas. Si el cambio llegó con las pruebas ya revisadas, avisa a quien corrigió que la paginación se movió, porque sus anotaciones de página dejarán de coincidir. Es un detalle de coordinación que ahorra confusiones caras.

También conviene decidir qué no se cambia. Si el índice alfabético ya está hecho sobre páginas definitivas, un ajuste de medio punto puede invalidarlo. En esa fase, una mejora menor de diseño suele esperar a la siguiente edición; anótala para no perderla.

## Ejemplo guiado

El caso es ficticio. Palmira trabaja en el manual «Huerta en patio chico».

**Antes.** Un fragmento del original:

> SEMBRAR EL AJO
> Elija dientes firmes. No use los que estén blandos.
> OJO: no regar en exceso el primer mes!!
> 1) separar los dientes 2) enterrar con la punta arriba 3) cubrir

El título está en mayúsculas escritas así, la advertencia en rojo, los pasos en una sola línea y las sangrías hechas con espacios.

**Paso 1: copia e inventario.** Guarda el original con fecha. Anota: títulos de tres niveles, texto, advertencias, pasos, nombres científicos en cursiva, tablas de siembra y pies.

**Paso 2: esquema.** Capítulo «Hortalizas de bulbo»; sección «Ajo»; subsecciones «Cuándo», «Cómo sembrar», «Cuidados». Descubre que un autor puso «Ajo» como capítulo y lo consulta.

**Paso 3: definir estilos.**

| Estilo | Basado en | Parámetros principales | Siguiente |
| --- | --- | --- | --- |
| Base | — | Familia de texto, idioma español | — |
| Texto | Base | 10,5/14, justificado, sangría | Texto |
| Texto primero | Texto | Sin sangría | Texto |
| Capítulo | Base | 20/28, página nueva | Texto primero |
| Sección | Base | 14/14, 28 antes y 14 después, conservar con siguiente | Texto primero |
| Subsección | Base | 10,5/14 seminegrita, 14 antes, conservar con siguiente | Texto primero |
| Paso | Texto | Numeración automática, sin justificar | Paso |
| Advertencia | Texto | Filete lateral, líneas juntas | Texto primero |
| Científico (carácter) | — | Cursiva | — |
| Atención (carácter) | — | Seminegrita | — |

Comprueba el ritmo: la sección usa 28 de espacio, 14 de su línea y 14 después, que suman cuatro líneas de 14.

**Paso 4: aplicar.** Primero los títulos, luego bloques especiales y al final el texto. Las cursivas pasan a «Científico» antes de limpiar.

**Después:**

> Sembrar el ajo
> Elija dientes firmes y descarte los blandos.
> Atención: no riegue en exceso durante el primer mes.
> 1. Separe los dientes. 2. Entiérrelos con la punta hacia arriba. 3. Cúbralos.

En la maqueta, cada paso ocupa su línea. Los cambios de redacción, como unificar el tratamiento de «usted» y quitar las exclamaciones, se marcan y se envían a la autoría; no se mezclan con la limpieza de formato.

**Paso 5: la corrección global.** Dos semanas después piden que las advertencias se vean más. Palmira cambia el estilo: añade la palabra «Atención» con su estilo de carácter y engruesa el filete. Las 23 advertencias del libro, cifra de este ejemplo, cambian a la vez. Después recorre las páginas y encuentra dos saltos nuevos, que resuelve ajustando un pie de foto.

**Paso 6: comprobar.** Genera el sumario y ve que falta «Riego del ajo»: era un párrafo con formato directo. Lo asigna y vuelve a generar. Exporta un EPUB de prueba y recorre los encabezados en el lector.

### Segundo caso: dos voces que se confunden

También es un ejemplo inventado. Un libro de conversaciones reúne preguntas de una entrevistadora y respuestas de un carpintero de ribera. En el original, las preguntas van en negrita y las respuestas en redonda, todo a mano. Algunas respuestas tienen varios párrafos, y en ellos el autor de la transcripción olvidó a veces quién hablaba.

Palmira define «Pregunta», «Respuesta primera» y «Respuesta continuación». La pregunta se distingue por una inicial de quien habla, cursiva y más blanco por encima. La respuesta primera lleva la inicial del carpintero. Las continuaciones van con sangría y sin inicial. Además configura «Pregunta» para conservar con el siguiente, de manera que ninguna quede al pie separada de su respuesta.

La decisión de no depender de la negrita tiene motivo. Con más de cien preguntas, los bloques negros convertirían cada página en un tablero, y la voz protagonista quedaría visualmente por debajo de las preguntas. La cursiva con aire distingue sin imponerse. En la prueba, una lectora abre el libro por una página cualquiera y sabe quién habla en cada párrafo, salvo en dos que empiezan en la página anterior. Palmira añade a la cornisa de la página impar el tema de la conversación, pero no intenta resolver con diseño esos dos casos: propone dividir los párrafos largos, y el autor acepta uno y rechaza el otro.

El caso deja una enseñanza. El inventario de funciones encontró una tercera función, la continuación, que no se veía en el original. Los estilos obligan a preguntar qué es cada cosa, y a veces la respuesta revela un problema del texto que el formato a mano ocultaba.

### Revisar sin leer y leer sin revisar

Para aprobar un capítulo de prueba haz dos recorridos. En el primero no leas: pasa las páginas en vista reducida y comprueba que los niveles se distinguen, que los espacios se repiten igual y que no hay páginas medio vacías. En el segundo, lee como un lector que busca algo: la sección sobre riego, la advertencia de un paso, el pie de una tabla. Si tardas en encontrarlo, la jerarquía no está cumpliendo su trabajo, por ordenada que se vea.

Anota cada hallazgo con su estilo afectado. «La advertencia de la página 7 se ve como nota: revisar el estilo Advertencia» es una corrección que se aplica una vez y arregla todas. «Poner más grande esto de la página 7» invita a un retoque local que dentro de un mes nadie sabrá explicar.

## Práctica

**Materiales.** Un capítulo propio o inventado de al menos 1.500 palabras con tres niveles, una cita, una lista, una nota y alguna cursiva; un programa con estilos; la hoja tipográfica y la plantilla de las clases anteriores.

**Tiempo estimado.** Unas tres horas.

**Paso 1 (20 minutos).** Escribe el esquema de niveles y corrige incoherencias.

**Paso 2 (20 minutos).** Lista las funciones de párrafo y de carácter y nómbralas.

**Paso 3 (50 minutos).** Crea los estilos con herencia, estilo siguiente, espacios en múltiplos de línea y reglas de conservación.

**Paso 4 (40 minutos).** Aplícalos al capítulo. No uses formato directo.

**Paso 5 (20 minutos).** Genera un sumario y activa la señal de sobrescrituras. Corrige.

**Paso 6 (20 minutos).** Simula dos cambios globales: cuerpo de subtítulos y marca de advertencias. Registra qué se movió.

**Paso 7 (10 minutos).** Redacta la guía: tabla de estilos, esquema de herencia y tres reglas de uso.

**Entregables.** `guia-de-estilos` y `capitulo-de-prueba` en el formato del programa y en PDF.

## Ejercicios

**Ejercicio 1. Esquema.** Toma un libro de no ficción y reconstruye sus niveles. *Criterio de aceptación:* lista sangrada de un capítulo y cómo se distingue cada nivel. *Pista:* mira blancos además de tamaños.

**Ejercicio 2. Función.** Renombra «azul grande», «texto chico», «cursiva», «rojo». *Criterio:* nombres de función y una pregunta cuando no puedas saber qué significaba. *Solución comentada:* «rojo» podría ser advertencia, corrección pendiente o enlace; hay que preguntar, no adivinar.

**Ejercicio 3. Herencia.** Dibuja la cadena de tus estilos y predice qué cambia si modificas la sangría del texto. *Criterio:* predicción escrita y comprobada.

**Ejercicio 4. Ritmo.** Con línea de 13 puntos, ajusta un título de dos líneas a 18 puntos de interlineado para que el conjunto sume múltiplos de 13. *Criterio:* cuenta a la vista. *Solución:* las dos líneas suman 36; con 65 como objetivo, o sea cinco líneas, quedan 29 para repartir, por ejemplo 20 antes y 9 después.

**Ejercicio 5. Rescate.** Limpia un párrafo inventado con sangrías de espacios, dobles retornos y dos cursivas. *Criterio:* cursivas conservadas y caracteres ocultos limpios.

**Ejercicio 6. Traspaso.** Pide a otra persona que añada una sección con tu guía. *Criterio:* cero formato directo y lista de dudas resueltas en la guía.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Subtítulos distintos entre capítulos | Formato a mano | Asignar estilo y eliminar sobrescrituras |
| Falta un título en el sumario | No tiene estilo de título | Asignarlo y regenerar |
| Cursivas desaparecidas | Se borró el formato antes de marcarlas | Restaurar de la copia y convertir primero |
| Título solo al pie | Falta conservar con el siguiente | Activarlo en el estilo |
| Páginas con huecos grandes | Demasiadas reglas de conservación | Aflojar las menos necesarias |
| Cambio que altera lo que no debía | Herencia no prevista | Revisar dependientes y separar ramas |
| Numeración rota | Números escritos a mano | Usar lista automática |

El más grave es aplicar formato directo «solo por esta vez» al final de la producción. Las excepciones no se anuncian, sobreviven a la siguiente edición y aparecen en la exportación digital como rarezas. Si la excepción tiene una razón que puede repetirse, crea un estilo; si no la tiene, probablemente sobra.

El segundo es arreglar la estructura con diseño. Si hay seis niveles que confunden, el problema es del texto: propón reorganizarlo.

## Autoevaluación

**1. ¿Qué diferencia hay entre estilo de párrafo y de carácter?**

<details><summary>Respuesta</summary>

El de párrafo afecta al párrafo completo, incluidos espacios y saltos; el de carácter, solo a un fragmento y solo en lo que declara.

</details>

**2. ¿Por qué nombrar por función?**

<details><summary>Respuesta</summary>

Porque el aspecto puede cambiar y la función no. Permite modificar el diseño sin que los nombres mientan y facilita la exportación.

</details>

**3. ¿Qué es la herencia y qué riesgo tiene?**

<details><summary>Respuesta</summary>

Un estilo toma atributos de otro. Un cambio en el padre se propaga, a veces a elementos que no se esperaba.

</details>

**4. ¿Por qué un título necesita más blanco arriba que abajo?**

<details><summary>Respuesta</summary>

Para que se perciba unido al contenido que encabeza.

</details>

**5. ¿Qué haces antes de borrar el formato de un original?**

<details><summary>Respuesta</summary>

Guardar copia, inventariar qué significan las distinciones y convertir en estilos las que deben sobrevivir.

</details>

**6. ¿Cómo auditas rápidamente la estructura?**

<details><summary>Respuesta</summary>

Generando el sumario o viendo el esquema del documento y comparándolo con el previsto.

</details>

**7. ¿Basta que un título se vea grande en el libro electrónico?**

<details><summary>Respuesta</summary>

No. Debe exportarse como encabezado del nivel correcto para que se pueda navegar.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Jerarquía | Hierarchy | Orden de importancia y dependencia |
| Estilo de párrafo | Paragraph style | Atributos con nombre para párrafos |
| Estilo de carácter | Character style | Atributos con nombre para fragmentos |
| Herencia | Inheritance | Un estilo basado en otro |
| Sobrescritura | Override | Cambio local sobre un estilo |
| Estilo siguiente | Next style | Estilo del párrafo que se crea a continuación |
| Conservar con el siguiente | Keep with next | Impide separar un párrafo del que sigue |
| Sumario | Table of contents | Lista de títulos con su localización |
| Referencia cruzada | Cross-reference | Remisión que puede actualizarse |
| Etiqueta de exportación | Export tag | Marca de estructura asignada a un estilo |
| Guía de estilos | Style guide | Documento de niveles, parámetros y reglas |

## Evidencia y criterio de aceptación

El artefacto es una **guía de estilos con niveles, parámetros y un capítulo de prueba maquetado con ellos**.

Lista de verificación:

- Esquema de niveles coherente.
- Estilos de párrafo y carácter nombrados por función.
- Parámetros y herencia documentados.
- Capítulo sin formato directo injustificado.
- Sumario generado correcto.
- Cambio global probado y efectos anotados.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Estilos sin función o formato a mano predominante |
| Suficiente | Sistema aplicado y documentado en un capítulo |
| Sólido | Además, herencia razonada, exportación con estructura verificada y guía usada por otra persona |

La distinción entre «guía de estilos» de maqueta y «hoja de estilo» editorial merece cuidado: la segunda recoge ortografía y convenciones de redacción. Si tu proyecto tiene ambas, que se citen y no se contradigan.

## Límites

Los nombres de las funciones varían entre programas y versiones; los conceptos se trasladan, los menús no. No se explica aquí la programación de hojas de estilo en cascada ni la composición automatizada desde marcado, que tienen su propio aprendizaje.

Si una herramienta de inteligencia artificial asigna estilos o reestructura un texto, coteja todo contra la copia: puede alterar palabras además del formato. No subas originales confidenciales a servicios sin permiso y declara el uso.

En accesibilidad, los estilos son condición necesaria pero no suficiente: faltan textos alternativos, orden de lectura y pruebas. Sobre derechos, reorganizar la estructura o cambiar la redacción de una obra requiere acuerdo de quien corresponda según contrato y ley aplicable; no es asesoría legal.

### Preguntas frecuentes

**¿Sirven los estilos para un poemario?** Sí. Verso, verso sangrado, separación de estrofa y título son funciones. Lo que no hay que automatizar es el corte de verso, que es del autor.

**¿Puedo tener estilos para correcciones pendientes?** Puedes usar uno de resaltado temporal, con nombre claro, y comprobar que no quede ninguno antes de exportar.

**¿Qué hago si el programa de maquetación y el procesador no coinciden en los nombres?** Prepara una tabla de correspondencia antes de importar y prueba con un capítulo corto. Comprueba después que las cursivas, las listas y las notas llegaron como esperabas, porque son lo que más suele alterarse al pasar de un programa a otro. Si algo falla, corrige la tabla o el original y vuelve a importar, en lugar de arreglarlo a mano en la maqueta.

**¿Cuándo congelar los estilos?** Cuando el capítulo de prueba está aprobado. A partir de ahí, cada cambio de definición se anota con fecha y motivo, y se revisa la paginación completa. No significa que no se pueda cambiar, sino que ya no es gratis y todos deben saberlo.

**¿Los estilos sirven si el libro es muy corto?** Sí, aunque el ahorro sea menor. Un folleto de ocho páginas también se corrige, se traduce, se reedita o se convierte a otro formato. Crear cinco estilos toma pocos minutos y deja el archivo legible para quien lo abra después. Lo que puedes ahorrarte es la guía extensa: una tabla breve dentro de la carpeta del proyecto suele bastar.

**¿Qué hago con un elemento que aparece una sola vez?** Si tiene una función propia, como una dedicatoria o un colofón, merece su estilo, porque así queda identificado y puede exportarse correctamente. Si es una variación caprichosa de algo que ya existe, usa el estilo existente. La pregunta que decide no es cuántas veces aparece, sino si alguien necesitará tratarlo de otra manera.

**¿Debo enseñar la guía a la autoría?** Comparte la parte que le afecta: qué estilos usar al escribir y qué no tocar. Los parámetros tipográficos pueden interesarle, pero no los necesita para entregar bien, y una guía demasiado técnica desanima. Explica el motivo de cada regla en una frase; las personas respetan mejor una norma cuyo sentido entienden, y te avisarán cuando su texto tenga algo que la guía no previó.

**¿Cómo sé si el sistema quedó bien?** Pide un cambio y observa cuánto trabajo cuesta. Si se resuelve en una definición y una revisión de páginas, el sistema funciona. Si obliga a recorrer el libro retocando párrafos, todavía hay formato a mano escondido.

## Fuentes

- Robert Bringhurst, *The Elements of Typographic Style*, Hartley & Marks. Qué respalda: jerarquías, títulos, citas y ritmo vertical (ficha confirmada: https://lccn.loc.gov/2004053913; consultada el 2026-12-25; contenido no consultado).
- Ellen Lupton, *Thinking with Type*, Princeton Architectural Press. Qué respalda: jerarquía visual y organización del texto (ficha confirmada: https://lccn.loc.gov/2023022254; consultada el 2026-12-25; contenido no consultado; 3.ª edición, 2024).
- WHATWG, *HTML Living Standard*. Qué respalda: semántica de encabezados, listas, citas y tablas (oficial; verificada: https://html.spec.whatwg.org/multipage/; consultada el 2026-12-25).
- W3C, *Web Content Accessibility Guidelines (WCAG) 2.2*. Qué respalda: que la información y las relaciones de la presentación puedan determinarse por programa, y que el color no sea el único medio (oficial; verificada: https://www.w3.org/TR/WCAG22/; consultada el 2026-12-25).
- W3C, *EPUB 3.3*. Qué respalda: la base de contenido estructurado en las publicaciones electrónicas (oficial; verificada: https://www.w3.org/TR/epub-33/; consultada el 2026-12-25).

## Conexiones y siguiente paso

Esta clase convierte en sistema lo decidido en Tipografía para texto, títulos y notas y en Retícula, mancha y márgenes, y retoma Word y estilos. Se proyecta hacia la parte sobre publicación digital, EPUB y accesibilidad, donde verás que un buen estilo se vuelve estructura navegable.

Con el interior resuelto, falta la cara del libro. En Cubierta: composición, color y lectura aplicarás la jerarquía a un espacio pequeño que debe informar y atraer a la vez, a tamaño real y en miniatura.

---

<div align="center">

**[← Clase 25.06](../../25/06/README.md) · [📘 Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 25.08 →](../../25/08/README.md)**

[⏮ Bloque 24](../../../partes/24-software-y-produccion-editorial.md) · [Bloque 26 ⏭](../../../partes/26-digital-publishing-epub-y-accesibilidad.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
