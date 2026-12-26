<div align="center">

# 📗 Clase 26.14 — Dislexia, baja visión y otras necesidades

**Bloque 26 · Digital publishing, EPUB y accesibilidad · clase 14 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 26.13](../../26/13/README.md) · [📘 Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.15 →](../../26/15/README.md)**

[⏮ Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [Bloque 27 ⏭](../../../partes/27-metadatos-identificadores-y-descubribilidad.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md) · [Especialista en accesibilidad editorial](../../../roles/especialista-accesibilidad.md) · [Especialista en metadatos e ONIX](../../../roles/especialista-metadatos-onix.md) · [Archivista y especialista en preservación digital](../../../roles/archivista-preservacion-digital.md)

## Antes de empezar

La clase anterior puso a prueba tu libro con un lector de pantalla y con personas. En las sesiones quizá oíste que alguien quería cambiar el fondo, que otra persona perdía el hilo de una línea larga o que un párrafo en cursiva se volvía ilegible. No todas las barreras de lectura se resuelven con estructura semántica: muchas dependen de cómo se ve el texto, de cuánto esfuerzo exige y de cuánto control conserva quien lee.

El caso es inventado. Paula Arroyo publica un libro de cuentos para un público amplio y ha cuidado mucho el diseño: una tipografía fina, texto justificado, márgenes estrechos, fondo color marfil fijo, nombres de personajes en colores y, en cada cuento, un epígrafe en cursiva y gris. Le escribe Ramón, que tiene baja visión, y una maestra, Inés, sobre una alumna con dislexia. Ambos dicen lo mismo de distinto modo: no pueden leerlo cómodos, y los ajustes de la aplicación no funcionan porque el libro los anula.

Producirás `guia-diseno.md`: una guía de decisiones que relacione necesidades, efectos y ajustes, aplicada a un EPUB propio, con comprobaciones. Necesitas el EPUB con el que has trabajado y una aplicación de lectura con ajustes de tipografía y tema.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Describir barreras de lectura asociadas a dislexia, baja visión, daltonismo, discapacidad motriz, cognitiva y fatiga visual sin reducir a las personas a una etiqueta.
2. Traducir cada barrera a decisiones de diseño verificables.
3. Permitir que el lector cambie tipografía, tamaño, espaciado y color sin que el libro lo impida.
4. Comprobar que el color nunca es la única señal y que el contraste es suficiente.
5. Evaluar con prudencia afirmaciones sobre tipografías especiales y otros remedios.
6. Redactar una guía de decisiones con límites explícitos.

## Por qué importa

Muchísimas personas leen con alguna dificultad en algún momento de su vida: con la edad, tras una operación, con dolor de cabeza, al sol, o de forma permanente. No todas usan lector de pantalla y la mayoría no se consideran personas con discapacidad. Lo que necesitan es casi siempre el control: agrandar, espaciar, cambiar colores, leer a su ritmo. Cuando un libro se lo quita para preservar su aspecto, la persona no tiene alternativa y abandona.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Tamaño y espaciado | El texto se reajusta a lo que la persona necesita | Sin reajuste, ampliar obliga a desplazarse |
| Contraste | Diferencia de luminosidad entre texto y fondo | Bajo contraste cansa y puede impedir leer |
| Color | Canal que no todos distinguen | No puede ser la única señal |
| Disposición | Líneas, márgenes y alineación afectan el recorrido | Influye en perder o no el renglón |
| Lenguaje y organización | Claridad y estructura reducen la carga | Facilita la comprensión sin infantilizar |
| Control del lector | Preferencias respetadas | Nadie conoce mejor la propia necesidad |

## La idea, paso a paso

### Las necesidades no son categorías cerradas

Decir «personas con dislexia» o «con baja visión» ayuda a recordar que existen, pero lleva a una trampa: creer que todas quieren lo mismo. Dos personas con el mismo diagnóstico pueden preferir fondos opuestos o tamaños muy distintos. Además, una misma persona puede tener varias situaciones a la vez y variar según el día o la luz.

Por eso la regla de diseño más útil no es «elige la fuente correcta» sino «permite cambiar». El ajuste por defecto debe ser razonable y la modificación, posible. Eso vale sobre todo para el texto fluido, que es el formato con más margen.

### Dislexia

La **dislexia** es una dificultad específica de aprendizaje que afecta principalmente a la lectura y la escritura, en particular al reconocimiento preciso y fluido de palabras. No es falta de inteligencia ni se arregla con un diseño. Lo que el diseño puede hacer es reducir obstáculos innecesarios.

Recomendaciones habituales en guías de asociaciones de dislexia incluyen tipografías claras, tamaño suficiente, interlineado generoso, separación entre párrafos, líneas no demasiado largas, alineación a la izquierda sin justificar, evitar el texto en mayúsculas continuas y las cursivas extensas, y fondos que no sean de un blanco muy intenso. Trátalas como puntos de partida, no como leyes.

Sobre las tipografías diseñadas para dislexia hay que ser prudentes. Algunos estudios han comparado fuentes como OpenDyslexic o Dyslexie con tipografías corrientes y no han encontrado mejoras consistentes en velocidad o precisión de lectura; la investigación no es uniforme y sigue abierta. La conclusión práctica: ofrecerlas como opción, si el lector las prefiere, está bien; imponerlas, o anunciar que hacen accesible un libro, no está justificado. El espaciado y el tamaño pueden importar tanto o más que la forma de la letra para algunas personas.

**Ejemplo.** Inés le cuenta a Paula que su alumna pierde el renglón con las líneas largas y el texto justificado, que deja ríos blancos entre palabras. Paula deja la alineación a la izquierda, reduce el ancho de línea y añade interlineado por defecto, pero no fija valores que impidan cambiarlos.

### Baja visión

**Baja visión** agrupa situaciones en que la persona ve, pero menos de lo que la corrección óptica ordinaria permite compensar. Sus efectos son diversos: visión borrosa, pérdida del centro o de la periferia del campo visual, sensibilidad a la luz, dificultad con contrastes bajos o fatiga rápida.

![Comparación de tres situaciones de baja visión distintas que piden ajustes diferentes: visión borrosa, visión en túnel y sensibilidad al brillo](../../../assets/diagramas/clases/26-14-2.svg)

La comparación muestra que tres experiencias muy distintas piden cosas que a veces se oponen. Sostiene que un solo «modo accesible» no alcanza y que el control del lector es la mejor respuesta. No pretende ser un inventario clínico: las combinaciones son muchas y solo la persona sabe cuál es la suya.

La ampliación es la herramienta más común. Para que funcione en un libro fluido, el tamaño debe expresarse en unidades relativas, nunca en valores absolutos que bloqueen la escala; las cajas no deben tener alturas fijas; las imágenes deben adaptarse al ancho; y las tablas deben ser manejables. Las pautas piden que el texto se pueda ampliar hasta el 200 por ciento sin pérdida de contenido ni función, y que el contenido se reajuste en anchos estrechos, con las excepciones que correspondan.

### Espaciado: un criterio concreto

Las pautas incluyen un criterio sobre el espaciado del texto que resulta muy útil como prueba: la persona debe poder fijar un interlineado de al menos 1,5 veces el tamaño de letra, un espacio después de párrafo de 2 veces, un espaciado entre letras de 0,12 veces y entre palabras de 0,16 veces sin perder contenido ni funcionalidad. Fíjate en lo que no dice: no exige que el libro venga así, sino que soporte que se ponga así. Puedes usar esos valores como prueba de estrés: aplícalos en una vista de navegador o con ajustes de la aplicación y mira si algo se solapa o desaparece.

### Contraste y color de fondo

El contraste es la diferencia de luminosidad entre el texto y el fondo. Las pautas fijan para el nivel AA una relación mínima de 4,5 a 1 en el texto normal y de 3 a 1 en el texto grande. Un gris claro sobre marfil, elegante en la pantalla del diseñador, puede quedar muy por debajo. Mide con una herramienta, no a ojo.

Algunas personas prefieren fondos oscuros o suaves porque el blanco les deslumbra. La mejor respuesta es no fijar colores en el texto y el fondo, y dejar que los temas de la aplicación actúen. Si fijas colores, comprueba que responden en los modos claro y oscuro. El error frecuente es fijar solo el color del texto, oscuro, sin fondo: en modo oscuro queda negro sobre negro. O fijar solo el fondo, con el texto heredado claro.

**Contraejemplo.** El libro de Paula declara texto gris oscuro y fondo marfil con prioridad máxima. Ramón activa el tema oscuro y no pasa nada: el libro lo ignora. Ramón necesitaba ese tema. La corrección es retirar las declaraciones de color del cuerpo y dejar que la aplicación decida, o ofrecer estilos que se adapten a la preferencia del sistema, comprobando en cada lector.

### Daltonismo y color

El **daltonismo**, o deficiencia en la percepción del color, hace que ciertos colores se confundan, con mucha frecuencia rojos y verdes, aunque hay otros tipos. La regla es simple: ninguna información puede depender solo del color. Los nombres de personajes en colores, las respuestas correctas en verde y las erróneas en rojo, las líneas de un gráfico, las marcas de un mapa: todos necesitan una segunda señal, como una palabra, un símbolo, un patrón o la posición.

Una prueba rápida: convierte la página a escala de grises. Si deja de entenderse algo, el color cargaba información. No basta con probar un simulador y darse por satisfecho; la escala de grises y la pregunta «¿qué se pierde sin color?» son más robustas.

### Discapacidad motriz

Algunas personas tienen dificultades de movimiento o temblor. Pueden usar teclado, conmutadores, control por voz, punteros oculares o pantallas táctiles con precisión limitada. En un libro lineal el problema se concentra en la navegación y los controles: enlaces demasiado pequeños o muy juntos, como una fila de números de notas; interacciones que exigen arrastrar o gestos complejos; límites de tiempo. Las soluciones: enlaces con área suficiente y separados, alternativas de un solo gesto, controles accesibles por teclado y nada que dependa de rapidez.

### Dificultades cognitivas y de atención

Las necesidades cognitivas son muy variadas: memoria, atención, comprensión de lenguaje complejo, orientación. Ayudan la organización clara, encabezados descriptivos, párrafos con una idea, resúmenes cuando el género lo permite, términos definidos, navegación previsible y ausencia de movimiento que distraiga. No significa simplificar la literatura ni infantilizar al lector adulto. Un poema difícil puede seguir siendo difícil; lo que no debe ser difícil es saber dónde estás y cómo volver.

El lenguaje claro es un recurso editorial propio: revisar frases muy largas, dobles negaciones o pronombres ambiguos beneficia a mucha gente, pero se decide con el autor según el propósito de la obra. En materiales informativos se puede ofrecer además una versión de lectura fácil, que es un producto distinto con metodología propia y preferiblemente validado con personas destinatarias.

### Fatiga visual y condiciones de lectura

No toda dificultad es permanente. La fatiga visual aparece con pantallas pequeñas, reflejos, poca luz o lectura prolongada. Los mismos ajustes, tamaño, espacio, contraste adecuado, modo oscuro, ayudan. Diseñar pensando en condiciones difíciles mejora la experiencia de todos, que es una de las razones para no tratar la accesibilidad como un caso especial.

### Control del lector: lo que el libro no debe anular

En un EPUB fluido, la hoja de estilo debe ser modesta. Evita declarar fuente, tamaño y color con prioridad máxima; usa unidades relativas; no fijes interlineados en valores absolutos; no uses texto como imagen; no uses posiciones absolutas. Si incrustas una fuente por razones editoriales, permite que el lector la cambie. Y prueba que las opciones de la aplicación realmente surten efecto.

![Cuatro cuadrantes que cruzan si el libro fija un aspecto o lo deja libre con si el lector puede cambiarlo, para decidir dónde intervenir](../../../assets/diagramas/clases/26-14-1.svg)

La matriz sirve para diagnosticar decisiones del libro. El peor cuadrante es el de lo fijo sin salida: un colorido fijado, un tamaño bloqueado o un texto convertido en imagen sin alternativa. Sostiene que no todo lo fijo es barrera, si hay una vía equivalente, como en un álbum de diseño fijo que ofrece además narración o versión de texto. No vale para juzgar si la alternativa es realmente equivalente: eso se comprueba con uso.

### Decisiones tipográficas sensatas

Sin convertir esta clase en una de tipografía, algunos criterios útiles. Elige una familia con formas distinguibles entre caracteres que suelen confundirse: la l minúscula, la I mayúscula y el número 1; la O y el cero. Evita pesos demasiado finos. Usa la cursiva para lo breve, no para párrafos enteros. No escribas largos tramos en mayúsculas. Cuida que los guiones de final de línea no sean constantes en anchos estrechos, y considera desactivar la partición automática para quien la prefiera, recordando que muchas aplicaciones deciden por sí mismas.

Las sangrías y el espacio entre párrafos separan de formas distintas. Para lectura en pantalla, un espacio claro entre párrafos suele ayudar a algunas personas a no perderse, pero en novela la sangría es una convención que puedes conservar si los ajustes del lector pueden cambiarla.

### Audio y voz como alternativa

Muchas personas con dislexia o baja visión escuchan el texto, con voz sintética o con narración. Un libro bien estructurado lee bien con la función de lectura en voz alta de la aplicación. No bloquees esa función sin una razón fuerte; más adelante verás que ciertos sistemas de protección pueden hacerlo. La narración sincronizada, en la que el texto se resalta mientras suena, se trata en la clase sobre audiolibros accesibles.

### Libros impresos

El texto digital permite ajustar, el papel no. Cuando publiques en papel, considera una edición de letra grande para el público que lo necesite, con decisiones claras de cuerpo, interlineado y papel, y sin reducir márgenes para compensar el número de páginas. Los reflejos de ciertos papeles satinados pueden molestar. No toda edición necesita versión grande; la demanda y el presupuesto se valoran con honestidad.

### Cómo se evalúa cada decisión

Una decisión de diseño no está tomada hasta que se comprueba. Cada fila de tu guía debe poder convertirse en una prueba: «tamaño relativo» se prueba ampliando al máximo; «sin color fijado» se prueba cambiando de tema; «segunda señal además del color» se prueba en escala de grises; «enlaces separados» se prueba pulsando en el teléfono. Si no puedes imaginar la prueba, probablemente es una intención y no una decisión.

![Secuencia de cinco pasos: describir la situación, identificar la barrera concreta, proponer un ajuste, probarlo y documentar qué queda sin resolver](../../../assets/diagramas/clases/26-14-3.svg)

El flujo pone la barrera concreta en el segundo paso, antes de cualquier solución. Sostiene que las soluciones nacen de tareas y no de catálogos de buenas prácticas. No es un protocolo para una sola persona: las soluciones deben evitar quitar opciones a otros, de modo que la prueba incluya también lectura ordinaria.

### Cuando los ajustes de la aplicación no alcanzan

Las aplicaciones de lectura difieren mucho. Algunas ofrecen varias fuentes, márgenes, interlineado y temas; otras, apenas tres tamaños. No puedes corregir las limitaciones de todas, pero sí evitar que tu libro agrave las que tienen, y documentar en qué aplicaciones probaste. Si tu público usa una concreta, por ejemplo la de una biblioteca, prueba allí.

### Ancho de línea, márgenes y recorrido de la vista

El ojo que lee una línea debe volver al principio de la siguiente. Si la línea es muy larga, es fácil saltarse un renglón o repetirlo; si es muy corta, el ritmo se rompe y aparecen muchas palabras partidas. No hay un número que valga para todos, pero conviene evitar que el libro fuerce líneas que ocupen toda la anchura de una pantalla grande. En un EPUB suele bastar con no fijar anchos y dejar que la aplicación gestione los márgenes; muchas permiten elegirlos. En una página web o un PDF, el ancho lo decides tú, y ahí sí conviene limitarlo.

Los márgenes tienen un efecto menos evidente: dan aire y señalan dónde empieza el texto. Márgenes estrechos para ganar páginas en papel cansan y dificultan sostener el libro sin tapar palabras. En pantalla, márgenes enormes obligan a pasar páginas a cada instante, algo especialmente molesto para quien usa un conmutador o tiene dificultad para tocar la pantalla. Lo sensato es el término medio y la posibilidad de ajustar.

### Imágenes, fondos y modo oscuro

El modo oscuro trae un problema propio con las imágenes. Un diagrama negro sobre fondo transparente se vuelve invisible cuando el fondo pasa a negro. Una ilustración con fondo blanco, en cambio, forma un rectángulo deslumbrante en medio de la pantalla. Las soluciones dependen del material: dar un fondo claro explícito a los diagramas que lo necesitan, preparar versiones que funcionen en ambos modos o usar gráficos vectoriales cuyos colores se adapten, sabiendo que el soporte varía. Prueba siempre los diagramas en ambos modos.

Los fondos con textura o fotografías detrás del texto reducen el contraste de forma desigual: hay letras sobre zonas claras y otras sobre zonas oscuras, y ninguna medida global lo refleja. Evítalos en texto corrido.

### Movimiento, destellos y sensibilidad sensorial

Algunas personas sienten mareo o molestia con animaciones, desplazamientos automáticos o efectos de paralaje; otras se distraen mucho; y ciertos destellos pueden provocar reacciones físicas graves en personas vulnerables. En un libro enriquecido, no reproduzcas nada de forma automática, permite detener lo que se mueve, respeta la preferencia del sistema de reducir movimiento si tu formato puede leerla y evita los destellos frecuentes. En una colección de cuentos con un adorno que parpadea, la respuesta correcta es quitar el parpadeo.

El sonido inesperado también molesta y puede tapar la voz del lector de pantalla. Cualquier audio debe empezar solo cuando la persona lo pide.

### Lectores que no son del idioma, o que aprenden

No toda dificultad nace de una discapacidad. Quien lee en un segundo idioma, quien aprende a leer de adulto o quien tiene una escolaridad interrumpida se beneficia de muchas de las mismas decisiones: estructura clara, términos definidos, oraciones que no escondan el sujeto, posibilidad de ampliar y de escuchar. El diseño para esas personas no debe etiquetarlas ni separarlas en una edición inferior. Si ofreces un glosario o notas de vocabulario, que sean opcionales y estén a la mano.

### Cuando las necesidades chocan

Un interlineado amplio ayuda a no perder el renglón y alarga el libro, lo que obliga a pasar más páginas. Un tema de fondo negro alivia la fotofobia y puede empeorar la legibilidad para quien ve halos. La justificación da un aspecto ordenado que algunos aprecian y produce huecos que perjudican a otros. No se resuelve eligiendo un bando. En texto digital se resuelve con ajustes; en papel, con ediciones o con decisiones que perjudiquen al menor número de personas y ofrezcan otra vía. Anota en la guía cada conflicto y qué decidiste.

### Preguntar preferencias sin pedir diagnósticos

Para saber qué necesitan tus lectores no hace falta que declaren nada médico. Pregunta por preferencias y por tareas: «¿qué ajustas cuando lees en pantalla?», «¿qué te hace abandonar un libro?», «¿en qué dispositivo lees?». Las respuestas orientan más que una etiqueta y respetan la privacidad. Recuerda que las preferencias expresadas y el rendimiento no siempre coinciden, y que ambos cuentan: si alguien prefiere una tipografía, ofrecerla tiene valor aunque no acelere su lectura.

### Cómo leer tablas, notas y referencias con poca vista o poca memoria

Las partes de un libro que exigen ir y volver son las que más castigan a quien ve poco o retiene con dificultad. Una tabla ancha, ampliada al máximo, muestra dos columnas y obliga a recordar qué fila era. Si puedes, ordena la tabla con la columna que identifica cada fila en primer lugar, evita las cabeceras muy largas, divide por temas y añade debajo, cuando tenga sentido, una frase que diga lo principal. Una persona que no puede recorrer la tabla entera obtiene así la conclusión, y quien necesita un dato concreto puede buscarlo.

Las notas plantean el mismo viaje. Un enlace de ida y vuelta, como el que viste en la clase de navegación, evita que alguien tenga que recordar dónde estaba. Las referencias internas del tipo «véase más arriba» no ayudan en un texto que se reajusta: mejor nombra el apartado y enlázalo. Y las instrucciones que dependen de la posición, como «el recuadro de la derecha», dejan de tener sentido cuando el recuadro cae debajo.

### Repeticiones, memoria y orientación

Para muchas personas la dificultad principal no es ver las letras, sino sostener el hilo. Una estructura previsible ayuda: apartados que empiezan diciendo de qué tratan, nombres que no cambian sin motivo para la misma cosa, listas cuando hay varios elementos paralelos y un resumen al final en los textos de estudio. En ficción, donde la confusión a veces es deliberada, la ayuda se ofrece fuera del texto, por ejemplo con una lista de personajes en los preliminares o al final, que quien la necesite puede consultar y quien no la necesite ignora.

Ten presente además la posición de lectura. La mayoría de las aplicaciones la recuerda; si tu libro tiene capítulos extensísimos sin divisiones, reanudar la lectura puede ser desorientador aunque se recuerde el punto. Subdividir con criterio ayuda a volver.

### De la guía a la política de la editorial

Lo aprendido en un libro debe convertirse en norma de la casa, o cada proyecto volverá a empezar. Una política breve puede decir: la plantilla EPUB no fija fuente, tamaño ni color del texto corrido; toda información con color lleva una segunda señal; el contraste de cada color de la paleta se mide una vez y se registra; las imágenes de texto se evitan; la prueba de tema oscuro y tamaño máximo está en la lista de control antes de publicar. Con cinco reglas comprobables, la accesibilidad deja de depender de la memoria de quien diseña ese mes.

## Ejemplo guiado

### Caso 1: los cuentos de Paula

Ficticio.

**Paso 1, describir.** Ramón lee en una tableta, con la letra grande y tema oscuro, por las noches. La alumna de Inés lee en un ordenador de la escuela, con letra media y poca paciencia.

**Paso 2, localizar barreras.** Ramón: el tema oscuro no actúa; la fuente fina se pierde; el epígrafe gris no se ve; los nombres coloreados no se distinguen en la escala en que ve. La alumna: pierde el renglón; la justificación forma huecos; la cursiva del epígrafe la detiene.

**Paso 3, proponer.** Quitar colores fijados del cuerpo; usar un peso regular; eliminar la justificación forzada y dejar la alineación a la izquierda; ancho de línea y márgenes en unidades relativas; epígrafes sin cursiva extensa y sin gris; los personajes identificados por nombre, con color opcional y además negrita sólo donde Paula lo quiera.

**Paso 4, probar.** Paula abre en dos aplicaciones, con tema claro y oscuro, en tamaños pequeño y máximo, y en gris. Escribe los resultados. En una aplicación el tema oscuro sigue sin actuar en los epígrafes: había una regla específica olvidada. La corrige.

**Paso 5, documentar.** Antes: un libro con aspecto fijado. Después: los ajustes funcionan; queda sin resolver que el mapa del cuento tercero es una imagen, para la que añade descripción y ofrece texto. Ramón confirma que puede leer. De la alumna no tiene confirmación; lo anota.

**Antes y después, fragmento de estilo.**

```css
/* antes */
body { font-family: "Fina" !important; font-size: 11px;
       color: #777 !important; background: #fdf8e8 !important;
       text-align: justify; line-height: 14px; }
/* después */
body { font-family: serif; line-height: 1.5; text-align: left; }
```

La versión final es más corta porque dejó de decidir lo que le correspondía al lector.

### Caso 2: un libro de actividades

Ficticio. Un cuaderno de ejercicios usa círculos verdes para respuestas correctas y rojos para incorrectas, y pide unir con líneas. Barreras: daltonismo, falta de movimiento fino, lector de pantalla. Decisiones: las respuestas llevan la palabra «correcto» o «incorrecto»; la unión se sustituye por desplegables o por una tabla de letras; la retroalimentación explica por qué. Se conserva el propósito, relacionar conceptos, y cambia el gesto. El resultado sirve a más gente, incluida la que prefiere responder en un teléfono.

### Caso 3: una guía que contradice su propio consejo

Ficticio. Samuel escribe para su equipo: «Para la dislexia usaremos letra especial de 14 puntos y fondo azul en todos los libros». Paula le pide que ponga cada frase a prueba. La letra especial: no hay evidencia firme de que mejore la lectura de todos, y si se fija, impide la elección. El tamaño en puntos: en texto fluido bloquea la escala o la confunde con la del lector. El fondo azul fijo: puede molestar a quien necesita otro color y anula el modo oscuro. La versión corregida dice: «La plantilla no fijará fuente, tamaño ni colores; incluiremos en la ayuda del libro cómo cambiarlos; probaremos con tema oscuro y letra grande; si un proyecto necesita una tipografía concreta, será opcional». La nueva regla es menos vistosa y mucho más útil.

### Cómo verificar una hoja de estilo sin conocer cada aplicación

No podrás probar en todos los lectores del mundo, pero sí reducir sorpresas con un método de eliminación. Empieza por una hoja de estilo casi vacía: deja que la aplicación ponga sus valores y comprueba que el texto, los encabezados y las listas se entienden. Luego añade reglas de una en una y prueba después de cada grupo: primero la jerarquía de tamaños, luego los espacios, luego los detalles de las figuras. Cuando algo deje de ajustarse, sabrás qué regla lo causó sin buscar entre cien líneas.

Anota además las reglas que dependen de una decisión estética y no de una necesidad. Si dudas de una, quítala: cada regla que no aporta es una oportunidad de chocar con una preferencia del lector. Y documenta en qué dos o tres aplicaciones probaste, con sus versiones, porque esa lista es parte de la verdad que puedes contar sobre el libro.

## Práctica

### Taller: guía de decisiones aplicada

**Materiales.** Tu EPUB, una o dos aplicaciones con temas, una herramienta de contraste, una forma de ver en escala de grises y, si es posible, una persona con alguna de estas necesidades dispuesta a probar, con consentimiento y compensación.

**Tiempo.** Unas tres horas.

1. **Inventario de decisiones (25 min).** Lista lo que el libro fija: fuentes, tamaños, colores, espaciado, anchos, imágenes de texto.
2. **Necesidades y barreras (20 min).** Para cuatro situaciones, escribe qué tarea podría fallar.
3. **Guía (30 min).** Tabla `guia-diseno.md`: necesidad, efecto, ajuste, cómo probarlo.
4. **Pruebas de estrés (45 min).** Tamaño máximo, espaciado ampliado, tema oscuro, gris.
5. **Correcciones (40 min).** Edita la hoja de estilo y el contenido.
6. **Verificación con persona (opcional, 45 min).** Observa sin explicar.
7. **Cierre (15 min).** Anota lo que queda sin resolver.

**Entregables.** `guia-diseno.md`, `epub-ajustado.epub` y capturas de antes y después.

## Ejercicios

### 1. Cuatro situaciones, cuatro barreras

Describe una tarea de tu libro que podría fallar para una persona con baja visión, con dislexia, con daltonismo y con temblor.

**Criterio:** cada barrera es concreta y observable. **Pista:** si escribes «le costará», precisa qué y dónde.

### 2. Hoja de estilo que no anula

Reescribe diez líneas de CSS que fijan demasiado.

**Criterio:** unidades relativas, sin prioridad forzada y sin color fijo en el cuerpo. **Solución comentada:** elimina declaraciones en lugar de sustituirlas cuando la aplicación ya lo hace.

### 3. Escala de grises

Revisa una página con gráficos en gris.

**Criterio:** ninguna información desaparece. **Pista:** añade patrones o etiquetas directas.

### 4. Afirmación publicitaria

Evalúa: «fuente especial que cura la dificultad de lectura».

**Criterio:** explica qué evidencia faltaría y redacta una alternativa honesta. **Solución:** ofrece la fuente como opción y no promete resultados.

### 5. Prueba de espaciado

Aplica los valores del criterio de espaciado y busca cortes.

**Criterio:** registras cada problema y su causa. **Pista:** busca alturas fijas y textos en imágenes.

### 6. Letra grande en papel

Decide si tu libro tendría una edición de letra grande.

**Criterio:** justificación con público, coste estimado sin cifras inventadas y alternativa digital. **Pista:** indica qué cambiarías además del cuerpo de letra.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Los ajustes del lector no actúan | Estilos forzados | Retirar prioridades y colores fijados |
| Texto negro sobre fondo oscuro | Solo se fijó el color del texto | Dejar que el tema decida o fijar ambos con cuidado |
| Información perdida en gris | Color como única señal | Añadir texto, símbolo o patrón |
| Recuadros que cortan texto al ampliar | Alturas fijas | Dejar que crezcan |
| Se impone una fuente para dislexia | Creer en remedios universales | Ofrecerla como opción |
| Cursiva o mayúsculas en párrafos largos | Decoración | Reservarlas a tramos breves |
| Todo el diseño pensado para una sola necesidad | Se diseña para un perfil | Probar combinaciones y dar control |

El error central es decidir por la persona. Cada vez que el libro fuerza un aspecto, alguien pierde una opción que necesitaba. El segundo es confiar en remedios con nombre atractivo sin comprobar su efecto.

## Autoevaluación

**1. ¿Por qué no existe una fuente que sirva a todas las personas con dislexia?**

<details><summary>Respuesta</summary>

Porque las necesidades varían y la evidencia sobre fuentes especiales no es concluyente. Lo razonable es ofrecer opciones y permitir ajustar tamaño y espaciado.

</details>

**2. ¿Qué diferencia a la baja visión de una sola necesidad?**

<details><summary>Respuesta</summary>

Agrupa situaciones distintas, como borrosidad, campo reducido o sensibilidad al brillo, que piden ajustes diferentes y a veces opuestos.

</details>

**3. ¿Qué pide el criterio de espaciado?**

<details><summary>Respuesta</summary>

Que el usuario pueda aumentar interlineado, espacio de párrafo, de letras y de palabras a ciertos mínimos sin pérdida, no que el texto venga así.

</details>

**4. ¿Cómo compruebas que el color no es la única señal?**

<details><summary>Respuesta</summary>

Viendo la página en escala de grises y preguntando qué información desaparece, además de buscar segunda señal en cada caso.

</details>

**5. Un libro fija texto gris y fondo crema. ¿Qué riesgos tiene?**

<details><summary>Respuesta</summary>

Bajo contraste, temas del lector ignorados y deslumbramiento o fatiga. Conviene no forzar colores y medir contraste si se fijan.

</details>

**6. ¿Qué barreras afectan a quien tiene temblor?**

<details><summary>Respuesta</summary>

Enlaces pequeños y juntos, gestos complejos, arrastres y límites de tiempo.

</details>

**7. ¿Significa la accesibilidad cognitiva simplificar la literatura?**

<details><summary>Respuesta</summary>

No. Significa evitar obstáculos innecesarios en organización y navegación; la dificultad propia de la obra puede conservarse.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Dislexia | dyslexia | Dificultad específica de aprendizaje que afecta la lectura y la escritura. |
| Baja visión | low vision | Visión reducida que la corrección ordinaria no compensa por completo. |
| Daltonismo | color vision deficiency | Dificultad para distinguir ciertos colores. |
| Contraste | contrast | Diferencia de luminosidad entre texto y fondo. |
| Unidad relativa | relative unit | Medida que escala con el tamaño elegido por el lector. |
| Lectura fácil | easy-to-read | Forma de redactar y presentar pensada para facilitar la comprensión, con metodología propia. |
| Edición en letra grande | large print | Edición impresa con cuerpo y disposición ampliados. |
| Ajuste del lector | user setting | Preferencia de presentación que la aplicación aplica sobre el libro. |

## Evidencia y criterio de aceptación

El artefacto es `guia-diseno.md` aplicada a un EPUB.

Lista de verificación:

- Cubre al menos cuatro necesidades con barrera concreta.
- Cada decisión tiene una prueba.
- La hoja de estilo no anula los ajustes del lector.
- El contraste se midió con herramienta.
- La información no depende solo del color.
- Se probó con tema oscuro y tamaño máximo.
- Se declaran limitaciones.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Necesidades | Etiquetas genéricas | Barreras concretas | Incluye combinaciones y conflictos |
| Decisiones | Recetas fijas | Ajustables y probadas | Verificadas con persona usuaria |
| Honestidad | Promete curas | Declara límites | Separa evidencia de preferencia |

## Límites

No es una guía médica ni terapéutica y no diagnostica. Las recomendaciones tipográficas son orientativas; la evidencia disponible es desigual y cambia. La lectura fácil requiere especialistas. Las obligaciones legales dependen de la ley aplicable y esto no es asesoría legal.

Sobre inteligencia artificial: puede sugerir ajustes, pero no sustituye la prueba con personas ni sabe qué necesita cada quien; si la usas, verifica y declara. Sobre ética y privacidad: no pidas diagnósticos; pregunta por preferencias y conserva solo lo necesario. Sobre derechos: no conviertas obras ajenas a versiones accesibles sin revisar las excepciones y licencias que correspondan, que varían según el país.

### ¿Debo poner un selector de tipografías en mi libro?

Normalmente la aplicación ya lo hace. No dupliques controles con código que quizá no funcionen; mejor no estorbar los de la aplicación.

### ¿Cómo sé si mis decisiones ayudaron?

Compara tareas antes y después, con las mismas condiciones: encontrar una escena, leer una tabla, volver de una nota. Anota lo que la persona logra y lo que dice que le costó. Si no puedes contar con nadie, al menos repite tus pruebas de estrés y registra qué se arregló. Evita declarar que el libro «ayuda a la dislexia» o «a la baja visión»; di qué permite ajustar y qué comprobaste, que es una afirmación que puedes sostener y que el lector puede verificar por sí mismo antes de comprar o pedir en préstamo.

### ¿Conviene ofrecer una versión especial para cada necesidad?

Rara vez como primera respuesta. Mantener varias versiones multiplica errores y suele dejarlas desactualizadas. Un solo archivo de texto fluido bien hecho cubre muchas situaciones a la vez. Las versiones especiales, como letra grande en papel o lectura fácil, tienen sentido cuando el formato o la metodología lo exigen y cuando hay quien las mantenga en el tiempo.

### ¿El modo oscuro es siempre mejor?

No. A algunas personas les ayuda y a otras les produce halos alrededor de las letras. Ofrece la elección.

## Fuentes

- W3C, *WCAG 2.2*, https://www.w3.org/TR/WCAG22/ . Qué respalda: contraste, redimensionado de texto, reajuste y espaciado (oficial, consultada el 2026-12-26).
- W3C, Web Accessibility Initiative, *Accessibility Principles*, https://www.w3.org/WAI/fundamentals/accessibility-principles/ . Qué respalda: no usar color como única señal, legibilidad y lenguaje (oficial, consultada el 2026-12-26).
- British Dyslexia Association, *Dyslexia Style Guide*. Qué respalda: recomendaciones tipográficas de partida (sugerida, no consultada en esta versión).
- Wery y Diliberto, estudio sobre la tipografía OpenDyslexic, *Annals of Dyslexia* (publicado en línea en 2016). Qué respalda: la ausencia de mejora observada con esa fuente en su muestra (sugerida, no consultada en esta versión; solo resumen secundario).
- W3C, *Cognitive Accessibility*, materiales de la Web Accessibility Initiative. Qué respalda: pautas complementarias para necesidades cognitivas (sugerida, no consultada en esta versión).
- Inclusion Europe, pautas europeas de lectura fácil. Qué respalda: metodología propia de lectura fácil con participación de destinatarios (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Se conecta con CSS para ebooks y compatibilidad en lectores, con Tipografía del bloque de diseño gráfico y tipografía, y con el bloque sobre psicología del lector. Se apoya en lo aprendido en Lectores de pantalla y pruebas con usuarios.

La siguiente es Metadatos de accesibilidad. Has hecho el libro más accesible; ahora tienes que decirlo con exactitud, para que una biblioteca, una tienda o una persona sepan qué encontrarán antes de abrirlo.

---

<div align="center">

**[← Clase 26.13](../../26/13/README.md) · [📘 Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.15 →](../../26/15/README.md)**

[⏮ Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [Bloque 27 ⏭](../../../partes/27-metadatos-identificadores-y-descubribilidad.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
