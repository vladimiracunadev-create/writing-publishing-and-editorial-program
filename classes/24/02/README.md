<div align="center">

# 📗 Clase 24.02 — Word y estilos

**Bloque 24 · Software y producción editorial · clase 2 de 29**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 24.01](../../24/01/README.md) · [📘 Bloque 24](../../../partes/24-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.03 →](../../24/03/README.md)**

[⏮ Bloque 23](../../../partes/23-autopublicacion-y-plataformas-online.md) · [Bloque 25 ⏭](../../../partes/25-tipografia-diseno-y-produccion-fisica.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Jefe/a de proyectos editoriales](../../../roles/jefe-proyectos-editoriales.md) · [Diseñador/a editorial y maquetador/a](../../../roles/disenador-editorial-maquetador.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Director/a de audiolibro y productor/a de audio](../../../roles/director-produccion-audio.md)

## Antes de empezar

En Elegir herramientas: criterios y flujo de trabajo decidiste qué programas usar según tu proyecto y te llevaste un texto de prueba de unas dos mil palabras. Hoy lo abres en un procesador de texto y aprendes a decirle al programa **qué es** cada cosa, en lugar de decirle solo **cómo debe verse**. Traes además, de Jerarquía tipográfica interior, la idea de que los niveles de un libro tienen que distinguirse de manera coherente.

Usaremos Microsoft Word como referencia, porque es muy extendido en el trabajo editorial. Los conceptos sirven en otros procesadores. Los nombres de los menús cambian entre versiones, idiomas y sistemas; si no encuentras una opción donde se indica, búscala en la ayuda oficial de tu versión.

El caso conductor es inventado. Santiago Paredes entrega a la correctora un manuscrito de no ficción sobre huertos escolares. Lo escribió durante dos años, dando formato con lo que tenía a mano: negrita y letra grande para los títulos, la barra espaciadora para centrar, tabulaciones para la sangría y números escritos a mano en las notas. La correctora responde: «No puedo generar el índice y la numeración de notas está rota».

Vas a producir un documento de prueba con estilos limpios, notas automáticas y un mapa de encabezados.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Distinguir formato directo de estilo y explicar por qué importa la diferencia.
2. Crear y modificar estilos de párrafo y de carácter con herencia.
3. Estructurar un documento con encabezados reales que alimenten el mapa y el índice.
4. Usar listas, notas, pies de imagen y referencias automáticas.
5. Limpiar un manuscrito con formato manual sin perder contenido.
6. Preparar el documento para entregarlo a correctora o maquetación y verificarlo.

## Por qué importa

Un documento puede verse impecable y estar mal construido. La pantalla no distingue una línea en negrita grande de un título: ambos se parecen. El programa sí distingue, y de esa distinción dependen el índice automático, el mapa de navegación, la exportación a EPUB, la accesibilidad para lectores de pantalla y la velocidad de cualquier cambio de diseño.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Estilo de párrafo | Conjunto de propiedades con nombre | Cambiar uno cambia todos |
| Estilo de carácter | Formato aplicado a palabras | Permite cursivas con sentido |
| Encabezado | Estilo que declara nivel | Alimenta índice, mapa y accesibilidad |
| Lista y nota automática | El programa numera | Insertar no obliga a renumerar |
| Formato directo | Se pega al texto sin nombre | Se acumula y se descontrola |
| Limpieza | Quitar residuos manuales | Evita que fallen conversión y maqueta |

## La idea, paso a paso

### Forma y función

Cada párrafo de un libro cumple una función: título de capítulo, subtítulo, cuerpo, primer párrafo tras un título, cita larga, pie de imagen, epígrafe. Su aspecto expresa esa función. Si separas ambas cosas, puedes cambiar el aspecto sin cambiar la función.

El **formato directo** es el que aplicas seleccionando texto y eligiendo fuente, tamaño o sangría con los botones. Vive pegado a ese texto y no dice nada sobre lo que es. Un **estilo** es un conjunto de propiedades con un nombre que aplicas a un párrafo o a unas palabras. El nombre es la información nueva: este párrafo es un «Título 2», este otro una «Cita».

![Comparación entre aplicar formato manual párrafo por párrafo y aplicar estilos con nombre que se modifican en un solo lugar](../../../assets/diagramas/clases/24-02-1.svg)

La comparación muestra la consecuencia práctica. Con formato manual, para cambiar la sangría de cuatrocientos párrafos los tienes que tocar o seleccionar, con riesgo de dejar algunos fuera. Con estilos, cambias una definición. La figura deja de valer si alguien aplicó estilos y después los cubrió con formato directo encima: en ese caso el cambio en el estilo puede no verse, porque lo directo se impone. Por eso usar estilos incluye no pisarlos.

### Estilos de párrafo y de carácter

Un **estilo de párrafo** gobierna el párrafo entero: sangría, alineación, interlineado, espacio antes y después, además de fuente y tamaño. Un **estilo de carácter** gobierna una porción de texto dentro del párrafo: énfasis, títulos de obras, términos en otro idioma, código.

Word tiene además estilos vinculados, que funcionan como párrafo o como carácter según lo que selecciones. Conviene saberlo porque puede producir resultados inesperados si aplicas un estilo de párrafo a solo una palabra.

¿Por qué molestarse con estilos de carácter si existe el botón de cursiva? La cursiva del botón es suficiente en muchos casos y la maqueta la conserva. El estilo de carácter aporta cuando hay más de una razón para la cursiva: si los títulos de libros y los extranjerismos comparten aspecto hoy, pero mañana quieres tratarlos distinto, solo podrás si los marcaste distinto. Decide según el libro: en una novela, probablemente basta con énfasis; en un ensayo con muchas obras citadas, vale la pena.

### El estilo Normal y la herencia

Los estilos se **basan** unos en otros. El que sirve de base transmite sus propiedades a los derivados, que solo declaran lo que cambian. En Word, muchos estilos derivan de «Normal». Esto es útil y peligroso: cambiar la fuente en Normal cambia todo lo que la hereda.

![Cuatro capas anidadas en las que un estilo base define propiedades que otros estilos heredan y sobre las que se aplica el formato directo](../../../assets/diagramas/clases/24-02-2.svg)

Las capas muestran el orden en que se resuelven las propiedades: lo base, lo que cambia el derivado, lo que añade el carácter y, encima de todo, lo aplicado a mano. La conclusión es que para diagnosticar un párrafo raro conviene mirar de fuera hacia dentro: primero si tiene formato directo, después qué estilo es y de cuál hereda. Deja de valer como descripción exacta de todos los casos, porque temas, plantillas y ajustes del documento también intervienen.

Una práctica sana es crear un estilo propio para el cuerpo del libro, por ejemplo «Cuerpo», en lugar de usar Normal para todo. Así los cambios del cuerpo no arrastran encabezados, tablas y notas.

### El estilo del párrafo siguiente

Cada estilo de párrafo puede definir qué estilo tendrá el que sigue al pulsar Intro. Si al título de capítulo le sigue un «Primer párrafo» sin sangría, y a este le sigue «Cuerpo» con sangría, escribes sin elegir nada. En tradición tipográfica en muchas lenguas, el primer párrafo tras un título no lleva sangría, aunque las normas de cada casa varían.

### Encabezados reales

Los estilos de encabezado, «Título 1», «Título 2» y siguientes, declaran **nivel**. El 1 puede ser el capítulo, el 2 un apartado, el 3 un subapartado. No elijas el nivel por el tamaño que da: elige el nivel por la estructura y después ajusta el aspecto.

Reglas útiles: no saltes niveles; no uses un encabezado para resaltar una frase; no escribas «Capítulo 1» con negrita manual. Si tu libro tiene partes, decide qué nivel ocupan y mantén la coherencia.

Lo que obtienes es considerable. El **panel de navegación** muestra el mapa de encabezados y permite saltar y reordenar secciones. La **tabla de contenido automática** se construye con esos niveles y se actualiza. Las exportaciones convierten los encabezados en estructura que un lector de pantalla puede recorrer, aunque hay que comprobarlo en el archivo final.

### El mapa como diagnóstico

Abre el panel y léelo como si fuera el índice de otra persona. ¿Aparece un párrafo entero como título? Alguien aplicó un encabezado por error. ¿Falta un capítulo? Se hizo con negrita manual. ¿Hay un nivel 3 sin nivel 2? La jerarquía está rota. El mapa de encabezados es, a la vez, herramienta de orden y prueba de calidad. Forma parte de la evidencia de esta clase: captúralo o copia la lista.

### Sangrías, espacios y saltos

El formato manual deja residuos invisibles. Muestra las marcas de formato con el botón ¶ y verás puntos por cada espacio, flechas por tabulaciones y un ¶ por cada párrafo.

Los errores típicos son: tabulaciones para sangrar, varios espacios para centrar o alinear, párrafos vacíos para separar y saltos de línea en medio de una frase para que «quede bonito». Cada uno falla cuando cambia el tamaño de la página o se convierte a EPUB.

Las soluciones están en el estilo: la sangría de primera línea se define en el párrafo; el centrado, con alineación; el espacio entre bloques, con espacio antes o después; y el salto entre capítulos, con un salto de página o con la propiedad del estilo que hace que comience en página nueva.

### Qué define un buen estilo de cuerpo

El cuerpo es el estilo que más páginas ocupa, así que merece una decisión por cada propiedad. **Fuente y tamaño**: elige algo cómodo para trabajar; la tipografía final puede decidirse en la maquetación. **Interlineado**: define un valor y no lo compenses con líneas vacías. **Sangría de primera línea** o **espacio entre párrafos**: usa uno de los dos sistemas, no ambos, porque los dos marcan la separación y juntos se ven redundantes. **Alineación**: justificar o alinear a la izquierda afecta los huecos entre palabras; para un manuscrito de trabajo, la alineación izquierda suele leerse bien. **Idioma**: si el estilo declara español, el corrector ortográfico y la partición de palabras funcionan como esperas, y las exportaciones pueden conservar esa información, que ayuda a un lector de pantalla a pronunciar.

El idioma merece atención aparte. Si tu libro incluye pasajes en otra lengua, márcalos en esa lengua. Un párrafo en inglés leído con voz española resulta casi incomprensible para quien depende de la lectura en voz alta.

### Control de líneas y saltos

Los estilos de párrafo también gobiernan la relación con la página. Puedes pedir que un título **se mantenga con el siguiente**, para que no quede solo al pie; que un párrafo no se parta; o que se evite la línea suelta al principio o al final de una página, lo que se llama control de viudas y huérfanas, con nombres que varían según la tradición. Puedes indicar que un capítulo empiece en página nueva.

Si en lugar de eso empujas el texto con varias pulsaciones de Intro, el arreglo dura hasta la siguiente corrección. Añades dos líneas arriba y el título aparece a mitad de la página, con un hueco antes. La regla es declarar la intención en el estilo y dejar que el programa calcule.

### Secciones, encabezados de página y numeración

Un documento puede dividirse en **secciones** para que partes distintas tengan márgenes, orientación, numeración o encabezados propios. Se usa, por ejemplo, cuando las páginas preliminares van con números romanos y el cuerpo empieza en uno. Es una función potente y una fuente de confusión, porque los encabezados de una sección suelen vincularse con la anterior hasta que los desvinculas.

Para un manuscrito que irá a maquetación, menos es más. Numera las páginas, pon un encabezado sencillo si te lo piden y deja el diseño de folios y titulillos para la etapa de composición. Lo que construyas aquí probablemente se rehará allí.

### Tablas

Una tabla es para datos que se leen por filas y columnas. Marca su primera fila como encabezado para que se repita si salta de página y para que la información de qué es cada columna viaje con el archivo. Evita usar tablas como recurso para colocar cosas en la página: un lector de pantalla las anuncia como tablas y la conversión a EPUB puede deformarlas. Evita también las celdas combinadas cuando no sean imprescindibles.

### Buscar y reemplazar con criterio

La herramienta de buscar y reemplazar es la más útil para limpiar y la más peligrosa. Puede buscar texto, marcas especiales como tabulaciones o saltos, y también formato: por ejemplo, todo lo que esté en cursiva aplicada a mano, para asignarle un estilo de carácter sin perder ninguna.

Tres hábitos te protegen. Trabaja sobre una copia. Antes de reemplazar todo, usa «buscar siguiente» sobre varios casos para ver qué atrapas. Y anota cuántos reemplazos hizo el programa: si esperabas treinta y dijo cuatrocientos, deshaz y piensa.

Hay un caso delicado en español: las comillas, las rayas y los signos de apertura. Convertir guiones en rayas de diálogo con un reemplazo ciego puede transformar palabras compuestas y rangos de números. Busca el patrón concreto, como un guion al inicio de párrafo, y revisa.

### Cambios rastreados y comentarios

Los estilos conviven con el **control de cambios**, que registra inserciones, borrados y cambios de formato para que otra persona los acepte o rechace. Antes de limpiar un documento grande, decide si el control está activado. Limpiar con él activado produce cientos de marcas de formato que entierran las correcciones de verdad. Una práctica sana es limpiar y estructurar antes de enviar a corrección, aceptar esa versión como punto de partida y activar el control a partir de ahí.

Antes de compartir, revisa que no viajen comentarios privados ni cambios antiguos. Ocultar las marcas en la pantalla no las elimina del archivo: hay que aceptarlas o rechazarlas, y borrar los comentarios, o quien lo abra podrá verlos.

### Proteger el trabajo

Un documento largo puede dañarse. Activa el guardado automático si tu entorno lo permite, conserva versiones numeradas en los hitos y guarda una copia fuera del equipo. El historial de versiones de los servicios en la nube ayuda, pero tiene sus propios límites de conservación; no lo des por eterno. La clase Copias de seguridad y gestión de archivos desarrolla la estrategia completa.

Si un documento empieza a comportarse de forma extraña, con estilos que saltan o listas que no obedecen, una salida es guardar una copia, pegar el contenido por partes en un documento nuevo basado en tu plantilla y aplicar estilos. Compara recuentos al terminar.

### La limpieza paso a paso

![Secuencia de cinco pasos para convertir un documento con formato manual en uno con estilos, verificando que no se pierda contenido](../../../assets/diagramas/clases/24-02-3.svg)

La secuencia muestra que limpiar no empieza reemplazando, sino protegiendo el original y mirando lo que hay. La conclusión es que verificar contra el original es parte del trabajo y no un extra: sin recuentos no sabes si perdiste un párrafo. Deja de valer si el documento tiene cambios rastreados sin resolver, objetos complejos o cuadros de texto flotantes; en esos casos hay pasos previos, como decidir qué hacer con cada cambio o mover el texto de los cuadros al flujo principal, donde los estilos y el mapa pueden verlo.

### Listas automáticas

Una lista numerada creada con las herramientas del programa sabe que es una lista. Si insertas un elemento, renumera. Si escribes «1.», «2.» a mano, tendrás que rehacer la numeración y el lector de pantalla no sabrá que es una lista. Las listas de varios niveles se configuran aparte y suelen ser el lugar donde los documentos se desordenan: define una para tu libro y úsala, en lugar de crear formatos distintos en cada capítulo.

Comprueba que la numeración **reinicie** donde debe. Una lista que sigue desde la del capítulo anterior es un fallo corriente.

### Notas al pie y finales

Las notas automáticas se insertan desde la sección de referencias del programa. El número se coloca en el texto, el contenido va al pie de la página o al final, y la numeración se recalcula al insertar o borrar. Puedes decidir si reinicia por capítulo, en función de cómo dividas el documento.

Las notas escritas a mano, con un superíndice y un texto pegado al final, no se actualizan, se separan de su referencia al maquetar y no se enlazan en digital. Reemplázalas una por una, comprobando cada correspondencia.

### Pies, figuras y referencias cruzadas

Word permite insertar un **título** o rótulo a una figura o tabla, que se numera solo, y hacer **referencias cruzadas** que remiten a él. «Véase la figura 4» escrito a mano queda mal cuando insertas una figura antes. La referencia cruzada se actualiza, aunque normalmente hay que **actualizar los campos** antes de entregar; si no, puede mostrar un número antiguo o un mensaje de error.

Añade **texto alternativo** a las imágenes que transmiten información. Describe lo que la imagen aporta, no «imagen de». Las imágenes decorativas pueden marcarse como tales si tu versión lo permite.

### Plantillas

Una **plantilla** es un documento que guarda estilos, márgenes y ajustes para crear otros iguales. Sirve para series de libros y para que dos personas usen los mismos nombres. Si la correctora y la maquetación esperan ciertos nombres de estilo, acuérdalos y ponlos en la plantilla. Una lista de diez nombres bien definidos vale más que cuarenta estilos a medio usar.

Cuidado al pegar texto desde otro documento o desde la web: puede traer sus estilos y crear duplicados como «Cuerpo1» o fuentes ajenas. Pega conservando solo el texto y aplica tu estilo.

### Nombrar los estilos

El nombre de un estilo es un mensaje para quien venga después: la correctora, la maquetadora o tú dentro de un año. Nombra por **función**, no por aspecto. «Cita» sigue siendo verdad cuando cambies la sangría; «Cursiva sangrada 11» deja de serlo al primer cambio de diseño. Usa nombres cortos, sin variantes casi iguales, y anota en una tabla para qué sirve cada uno y cuándo no usarlo.

| Estilo | Para qué | Cuándo no |
| --- | --- | --- |
| Título 1 | Inicio de capítulo o ensayo | Para resaltar una frase |
| Primer párrafo | El que sigue a un título o a un corte | En medio de un apartado |
| Cuerpo | Texto corriente | Citas largas y listas |
| Cita | Cita extensa en bloque | Diálogo de una novela |
| Separador de escena | Marca de cambio de escena | Como adorno entre párrafos |
| Obra | Título de libro o película dentro del texto | Énfasis de una palabra |

El separador de escena merece una nota. En muchas novelas un cambio de escena se marca con una línea en blanco o con un signo. Si usas solo un párrafo vacío, la marca puede desaparecer al maquetar o al convertir, sobre todo si cae al final de una página. Un estilo propio con un signo visible hace que la intención sobreviva.

Acuerda además qué pasa con lo que no encaja. Si aparece una carta dentro de un capítulo o un mensaje de teléfono, no improvises formato directo: crea un estilo, ponle nombre y añádelo a la tabla. Así la excepción queda declarada y todas sus apariciones pueden tratarse juntas.

### Entregar y verificar

Antes de enviar: actualiza el índice y los campos; busca dobles espacios y tabulaciones; revisa el mapa; comprueba que no queden comentarios ni cambios sin aceptar que no quieras compartir; y revisa los metadatos del archivo, que pueden contener tu nombre o rutas. Guarda una copia con número de versión.

El formato de entrega habitual es DOCX. Si vas a enviar PDF para lectura, comprueba las fuentes y que los enlaces funcionen. Cada destino puede pedir algo distinto.

## Ejemplo guiado

Volvemos a Santiago. Todo es ficticio.

### Paso 1: duplicar

Copia el manuscrito como `huertos-original.docx` y trabaja en `huertos-v02.docx`. Anota el recuento de palabras y el número de notas.

### Paso 2: mirar

Muestra las marcas. Un fragmento, antes, se veía así (representado aquí con texto):

> &emsp;Capitulo 3 escrito centrado con espacios y en letra 18
>
> &emsp;Tabulación, luego: «Los niños riegan los lunes.¹»
>
> &emsp;Párrafo vacío

### Paso 3: estilos

Define «Título 1» para capítulos, con página nueva; «Primer párrafo» sin sangría; «Cuerpo» con sangría de primera línea; «Cita»; y «Pie». Configura que a Título 1 le siga Primer párrafo y a este le siga Cuerpo.

### Paso 4: aplicar

Asigna primero los capítulos y revisa el mapa: aparecen once de doce. El que falta estaba escrito como texto en negrita. Lo corrige. Después aplica el cuerpo y busca las excepciones.

### Paso 5: limpiar

Con buscar y reemplazar elimina tabulaciones al inicio y dobles espacios, repitiendo hasta que no quede ninguno. Antes de usar un reemplazo global, mira algunos casos: un doble espacio dentro de una tabla de ejemplo podría tener sentido, y un reemplazo ciego lo rompería.

### Paso 6: notas

Reinserta las veintitrés notas como automáticas. Al terminar, el número coincide con el original.

### Paso 7: comprobar

Inserta la tabla de contenido, revisa que los doce capítulos estén y compara recuentos. Después cambia la sangría del estilo Cuerpo: todos los párrafos cambian a la vez. Esa es la prueba de que el documento ya está construido y no solo pintado.

El mapa final, en texto, queda así:

> Preparar el terreno
>
> &emsp;Elegir el lugar
>
> &emsp;Medir la luz
>
> Sembrar con la clase

### Segundo caso: un libro de ensayos con muchas citas

Valentina Ferreira, inventada, reúne doce ensayos sobre ciudad y memoria. Cada uno fue escrito en un momento distinto, con su propia costumbre: uno usa citas en cursiva, otro las sangra con tabulaciones, un tercero las pone entre comillas dentro del párrafo.

Su problema no es limpiar, sino **decidir**. Define una regla: las citas breves van dentro del párrafo entre comillas angulares; las largas, en párrafo aparte con el estilo «Cita», sin comillas y con la referencia en nota. Define «Cita» basado en «Cuerpo», con sangría a ambos lados y sin sangría de primera línea, y un estilo de carácter para títulos de obras.

Al aplicarlo descubre que dos ensayos citan la misma fuente con datos distintos. El estilo no resuelve eso, pero al homogeneizar lo hizo visible, porque las notas quedaron una junto a otra. Anota la duda para verificarla en la fuente. También decide que cada ensayo empiece en página nueva desde el estilo de «Título 1», y que las notas reinicien en cada ensayo, para lo que divide el documento en secciones.

El resultado sirve a la correctora, que recibe doce textos con las mismas reglas, y a la maquetadora, que puede asignar un diseño a cada nombre de estilo sin interpretar intenciones.

### Comprobar la exportación

El ejemplo termina con un paso que se suele omitir: mirar qué pasa al salir del programa. Santiago exporta a PDF y revisa que los marcadores de navegación reflejen los capítulos, si su versión ofrece crearlos a partir de los encabezados. Después guarda una copia en otro formato que su editorial acepte y la abre en otro programa. Comprueba cuatro cosas: que las notas siguen enlazadas, que la tabla conserva su fila de encabezado, que la imagen mantiene el texto alternativo y que las comillas, las eñes y las rayas no cambiaron.

No todas las exportaciones conservan todo, y el comportamiento cambia entre versiones. Por eso no basta con confiar en que «tiene estilos»: el criterio es lo que aparece en el archivo entregado. Si algo se pierde, decide si se corrige en el origen, en el destino o si se informa a quien lo recibe, y anótalo.

## Práctica

**Taller: documento con estilos.** Tiempo orientativo: dos horas. Materiales: el texto de prueba de dos mil palabras y un procesador de texto con estilos.

1. (10 minutos) Guarda una copia y anota palabras, notas e imágenes.
2. (20 minutos) Define en `plantilla.dotx`, o en el formato de tu programa, al menos seis estilos de párrafo y dos de carácter.
3. (30 minutos) Aplícalos a todo el texto y muestra las marcas para quitar residuos.
4. (20 minutos) Añade notas automáticas, una tabla con encabezado, una imagen con texto alternativo y rótulo, y una referencia cruzada.
5. (15 minutos) Inserta la tabla de contenido y actualiza campos.
6. (15 minutos) Modifica una propiedad de un estilo y confirma que cambia en todo.
7. (10 minutos) Exporta `mapa-encabezados.md` con la lista de niveles y guarda `prueba-estilos.docx`.

## Ejercicios

### 1. Cambiar de una vez

Modifica la sangría de todos los párrafos mediante el estilo.

**Criterio de aceptación:** un solo cambio afecta a todo el cuerpo y los párrafos sin sangría siguen así. **Pista:** si alguno no cambia, tiene formato directo u otro estilo.

### 2. Reparar el mapa

Un documento tiene un título de nivel 3 justo después de un nivel 1. Corrígelo.

**Criterio de aceptación:** la jerarquía no salta niveles y el aspecto se ajusta sin cambiar el nivel. **Solución comentada:** el nivel expresa estructura; el tamaño se define en el estilo.

### 3. Notas

Convierte cinco notas manuales en automáticas.

**Criterio de aceptación:** al insertar una nueva entre ellas, la numeración se actualiza sola y cada nota conserva su texto.

### 4. Limpieza

Un capítulo usa tabulaciones y líneas vacías. Límpialo.

**Criterio de aceptación:** no quedan tabulaciones de sangría ni párrafos vacíos como separación y el recuento de palabras no cambió. **Pista:** compara antes y después.

### 5. Estilo de carácter

Define un estilo para títulos de obras y otro para extranjerismos y aplícalos.

**Criterio de aceptación:** cambiar uno no afecta al otro. **Solución comentada:** esa independencia es la razón de tener dos nombres.

### 6. Entrega

Prepara una lista de diez comprobaciones antes de enviar tu documento.

**Criterio de aceptación:** cada punto se puede verificar e incluye campos, cambios rastreados y metadatos.

### 7. Citas homogéneas

Toma tres citas con tres formatos distintos y unifícalas con una regla escrita.

**Criterio de aceptación:** la regla distingue citas breves y largas, se aplica con estilos y no queda formato directo. **Pista:** define primero la regla y luego el estilo.

### 8. Documento enfermo

Recibe o crea un documento con listas desordenadas y estilos duplicados, y reconstrúyelo sobre tu plantilla.

**Criterio de aceptación:** los recuentos coinciden, no quedan duplicados y las listas reinician donde deben. **Solución comentada:** pegar solo texto y aplicar estilos es más lento al principio y más seguro que intentar reparar cada duplicado.

### 9. Tabla de estilos

Escribe la tabla de estilos de tu libro, con función y casos en que no se usan.

**Criterio de aceptación:** cada nombre describe una función, no un aspecto, y otra persona puede etiquetar una página de tu texto usando solo la tabla. **Pista:** si duda entre dos nombres, la definición necesita un ejemplo.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| El índice no muestra capítulos | Títulos hechos con negrita manual | Aplicar estilos de encabezado |
| Cambiar el estilo no tiene efecto | Formato directo encima | Borrar el formato directo y reaplicar |
| Todo cambió al tocar Normal | Herencia | Usar un estilo propio para el cuerpo |
| Sangrías desiguales | Tabulaciones y espacios | Sangría definida en el estilo |
| Numeración que no reinicia | Listas mal encadenadas | Configurar reinicio en la lista |
| Estilos duplicados | Pegado desde otra fuente | Pegar solo texto y aplicar estilo |
| «Error: origen de la referencia no encontrado» | Referencia a un elemento borrado | Rehacerla y actualizar campos |

El más dañino es la mezcla: documentos que usan estilos a medias, con formato directo encima. Parecen ordenados y se comportan como los manuales, lo que confunde a quien recibe el archivo. El segundo es limpiar sin copia: un reemplazo global equivocado puede unir párrafos o borrar texto, y sin duplicado no hay vuelta.

## Autoevaluación

1. ¿Qué información añade un estilo que el formato directo no tiene?

<details><summary>Respuesta</summary>

La función del texto, expresada en un nombre que el programa puede usar para índice, navegación, conversión y cambios globales.

</details>

2. ¿Cuándo conviene un estilo de carácter?

<details><summary>Respuesta</summary>

Cuando varias razones comparten aspecto y quieres poder tratarlas por separado, o cuando un destino necesita distinguirlas.

</details>

3. ¿Por qué no saltar niveles de encabezado?

<details><summary>Respuesta</summary>

Porque la jerarquía comunica estructura a personas y programas; un salto confunde el índice y la navegación.

</details>

4. ¿Cómo diagnosticas un párrafo que no cambia al modificar el estilo?

<details><summary>Respuesta</summary>

Comprobando si tiene formato directo, qué estilo tiene realmente y de cuál hereda.

</details>

5. ¿Qué ventaja tiene la referencia cruzada?

<details><summary>Respuesta</summary>

El número se actualiza con el documento; hay que actualizar campos antes de entregar.

</details>

6. ¿Cómo separas capítulos sin párrafos vacíos?

<details><summary>Respuesta</summary>

Con salto de página o con la propiedad del estilo que empieza en página nueva y con espaciado definido.

</details>

7. ¿Qué revisas antes de enviar un documento?

<details><summary>Respuesta</summary>

Mapa de encabezados, campos actualizados, comentarios y cambios, residuos manuales, metadatos y versión.

</details>

8. ¿Qué prueba demuestra que los estilos funcionan?

<details><summary>Respuesta</summary>

Cambiar una propiedad de un estilo y comprobar que todos los párrafos de ese tipo cambian y los demás no.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Estilo de párrafo | Paragraph style | Propiedades con nombre aplicadas a un párrafo completo |
| Estilo de carácter | Character style | Propiedades con nombre aplicadas a parte de un párrafo |
| Formato directo | Direct formatting | Formato aplicado a mano sin nombre |
| Herencia | Inheritance | Transmisión de propiedades de un estilo base a otro |
| Panel de navegación | Navigation pane | Vista del mapa de encabezados |
| Campo | Field | Contenido calculado por el programa, como números o índices |
| Referencia cruzada | Cross-reference | Remisión automática a otro elemento del documento |
| Plantilla | Template | Documento base con estilos y ajustes reutilizables |

## Evidencia y criterio de aceptación

El artefacto es el documento de prueba con estilos limpios, notas automáticas y mapa de encabezados.

Lista de verificación:

- Todos los párrafos tienen un estilo con función.
- Los encabezados forman una jerarquía sin saltos.
- No hay tabulaciones de sangría, dobles espacios ni párrafos vacíos de relleno.
- Notas y listas son automáticas.
- Imágenes con texto alternativo y tabla con encabezado.
- Tabla de contenido actualizada.
- Recuentos de palabras, notas e imágenes coinciden con el original.

Rúbrica:

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Aspecto correcto pero sin estilos o con notas manuales |
| Suficiente | Estilos aplicados, notas automáticas y mapa coherente |
| Sólido | Además, herencia deliberada, plantilla, texto alternativo y verificación de recuentos |

## Límites

La clase no cubre macros, combinación de correspondencia, maquetación avanzada ni todas las funciones de Word. Los nombres de los menús y algunas capacidades varían entre versiones de escritorio, web y móvil; comprueba la tuya en la documentación oficial. Un documento con buenos estilos no es un libro maquetado: la composición final puede hacerse en otro programa.

Las convenciones de sangría, numeración de notas y niveles cambian según la casa editorial y la lengua. La inteligencia artificial puede sugerir pasos, pero puede inventar menús que no existen; verifícalos y declara su uso. Sobre accesibilidad, los encabezados reales y el texto alternativo son una base, no una garantía: revisa el archivo final. Sobre derechos, no uses fuentes ni imágenes sin licencia.

### ¿Puedo usar el botón de negrita?

Sí, para un énfasis puntual. Lo que no debe hacer el botón es fingir una estructura, como un título.

### ¿Y si la correctora devuelve el archivo con cambios?

Revísalos con control de cambios y conserva los estilos. Ese trabajo se trata en Colaboración y control de cambios.

### ¿Debo maquetar el libro en Word?

Puedes, en libros sencillos, si el resultado cumple lo que pide el destino y lo compruebas. Para interiores complejos suele usarse un programa de maquetación. En ambos casos, un documento con estilos limpios es el mejor punto de partida.

### ¿Por qué mi índice no se actualiza solo?

La tabla de contenido es un campo: refleja el documento en el momento en que se calculó. Actualízala antes de guardar la versión que vas a entregar y revisa que los números de página coincidan.

### ¿Qué hago si la editorial me envía su propia plantilla?

Úsala y pregunta lo que no entiendas. Sus nombres de estilo suelen estar conectados con su proceso de maquetación, así que cambiarlos o crear variantes puede romper pasos posteriores que tú no ves. Copia tu texto como texto sin formato a un documento basado en esa plantilla, aplica sus estilos y revisa las cursivas, que es lo que más se pierde al pegar de ese modo. Si tu libro tiene un elemento que la plantilla no prevé, avisa y acordad cómo marcarlo, sin inventar un estilo por tu cuenta.

### ¿Es lo mismo que el libro se vea bien en pantalla?

No. La pantalla muestra una versión del aspecto en tu equipo, con tus fuentes y tu programa. En otro equipo puede haber sustituciones, y en digital el lector cambia el tamaño de letra. La estructura es lo que sobrevive a esos cambios.

### ¿Cuántos estilos necesito?

Los que correspondan a funciones distintas de tu libro. Una novela puede arreglarse con media docena; un manual con recuadros, advertencias y pasos pedirá más. Si tienes dos estilos que siempre se ven y se usan igual, probablemente sean uno.

## Fuentes

- Microsoft, documentación de ayuda de Word sobre estilos, encabezados, notas y referencias. Qué respalda: funciones y ubicación de opciones; cambia por versión. (verificada: https://support.microsoft.com/en-us/word/customize-or-create-new-styles; consultada el 2026-12-25; verificados los estilos, no notas ni referencias).
- Ecma International, norma ECMA-376 Office Open XML. Qué respalda: representación de estilos y estructura en DOCX. (verificada: https://ecma-international.org/publications-and-standards/standards/ecma-376/; consultada el 2026-12-25).
- Microsoft, orientación sobre accesibilidad en documentos de Office. Qué respalda: uso de encabezados y texto alternativo. (verificada: https://support.microsoft.com/en-us/accessibility/word/make-your-word-documents-accessible-to-people-with-disabilities; consultada el 2026-12-25).
- W3C, Web Content Accessibility Guidelines. Qué respalda: principios de estructura y alternativas textuales. (verificada: https://www.w3.org/TR/WCAG22/; consultada el 2026-12-25).
- Robert Bringhurst, The Elements of Typographic Style. Qué respalda: criterios tipográficos sobre sangría y jerarquía. (ficha confirmada: https://lccn.loc.gov/2004053913; consultada el 2026-12-25; contenido no consultado).

## Conexiones y siguiente paso

Se relaciona con Jerarquía tipográfica interior, con Colaboración y control de cambios y con el bloque de Corrección y edición profesional.

La siguiente clase, Google Docs, lleva estas ideas a un documento en línea donde varias personas trabajan a la vez.

---

<div align="center">

**[← Clase 24.01](../../24/01/README.md) · [📘 Bloque 24](../../../partes/24-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.03 →](../../24/03/README.md)**

[⏮ Bloque 23](../../../partes/23-autopublicacion-y-plataformas-online.md) · [Bloque 25 ⏭](../../../partes/25-tipografia-diseno-y-produccion-fisica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
