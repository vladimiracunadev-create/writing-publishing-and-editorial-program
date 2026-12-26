<div align="center">

# 📗 Clase 33.16 — Trazabilidad: de la nota al texto final

**Bloque 33 · Investigación y documentación · clase 16 de 18**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 33.15](../../33/15/README.md) · [📘 Bloque 33](../../../partes/33-investigacion-y-documentacion.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 33.17 →](../../33/17/README.md)**

[⏮ Bloque 32](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md) · [Bloque 34 ⏭](../../../partes/34-psicologia-del-lector.md)

</div>

---

**Roles que más usan esta parte:** [Escritor/a de no ficción y ensayista](../../../roles/escritor-no-ficcion-ensayista.md) · [Periodista y cronista](../../../roles/periodista-cronista.md) · [Divulgador/a científico](../../../roles/divulgador-cientifico.md) · [Editor/a académico y científico](../../../roles/editor-academico-cientifico.md)

## Antes de empezar

Traes de este bloque notas con código y localizador, una biblioteca de referencias, una hoja de verificación y un dossier con hallazgos. Ahora falta el último eslabón: poder ir desde una frase del libro publicado hasta la fuente de la que salió, y volver.

El caso conductor es el de Mario Benítez, personaje inventado, que escribe un libro sobre la historia de los mercados de su comarca. Ha reescrito el capítulo tres cuatro veces. La primera versión tenía las referencias junto a cada párrafo. La cuarta tiene párrafos fundidos, divididos y movidos. Cuando la correctora le pregunta de dónde salió que el mercado se trasladó «por las quejas del vecindario», Mario no sabe si la frase se apoya en un acta, en una entrevista o en su propia inferencia.

Vas a producir `trazabilidad.md`: una tabla que enlaza veinte afirmaciones del texto con nota, fuente y página.

## Resultados de aprendizaje

Al terminar podrás:

1. Definir trazabilidad y explicar qué errores permite corregir.
2. Elegir un sistema de marcas adecuado a tu manuscrito y herramientas.
3. Construir una tabla que enlace afirmaciones, notas, fuentes y localizadores.
4. Mantener la correspondencia tras reescrituras.
5. Detectar notas huérfanas, frases sin apoyo y referencias desplazadas.
6. Responder con rapidez a una duda de corrector o lector.
7. Limpiar las marcas antes de publicar sin perder el rastro.

## Por qué importa

Una duda que llega en maqueta tiene un plazo de horas. Si buscar la fuente de una frase exige recordar y abrir archivos, se corrige a ciegas o se borra lo que era cierto. Además, las reescrituras rompen los vínculos de forma silenciosa: la referencia queda junto a otra frase y nadie lo nota.

La trazabilidad también es una defensa. Permite demostrar que no inventaste y aislar un error sin dudar del resto del libro.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Identificador | Marca que viaja con la afirmación | No se pierde al mover |
| Tabla | Fila por afirmación | Permite ver huecos |
| Localizador | Punto exacto | Comprobar en segundos |
| Actualización | Revisar tras reescribir | Evita desajustes |
| Limpieza | Quitar marcas y conservar tabla | Publica sin ruido |

## La idea, paso a paso

### Qué es la trazabilidad

**Trazabilidad** es la propiedad de poder recorrer el camino de un dato en las dos direcciones. Hacia atrás: desde la frase hasta la nota, de la nota a la fuente y de la fuente al punto exacto. Hacia delante: desde una fuente hasta todas las frases que dependen de ella. La segunda dirección casi siempre se olvida y es la que importa cuando descubres que una fuente era errónea.

No es lo mismo que una bibliografía. La bibliografía dice qué obras se usaron, pero no qué frase viene de cuál. La nota al pie lo dice en parte, pero no registra cuándo la frase se verificó, si es cita o inferencia ni de qué hallazgo depende.

### Qué necesita trazarse

No todo. Traza lo que un lector podría tomar como hecho: cifras, fechas, nombres, causas, citas, juicios sobre personas y afirmaciones centrales de la tesis. Las opiniones claramente propias y las transiciones no lo necesitan, aunque las inferencias sí: marca que son tuyas y en qué se basan.

Una regla útil: si alguien pudiera preguntar «¿de dónde sacas eso?», debe haber una fila.

### Los cuatro elementos de una fila

Cada fila tiene: identificador de la afirmación; texto de la afirmación, o su resumen con la página o el párrafo; nota o hallazgo del que depende; fuente y localizador. Añade tipo (hecho, cita, inferencia), grado de apoyo, fecha de verificación y estado (verificada, pendiente, atribuida, retirada).

![Secuencia de cinco eslabones desde la frase publicada hasta el punto exacto de la fuente consultada](../../../assets/diagramas/clases/33-16-1.svg)

La figura muestra la cadena de cinco eslabones. Sostiene que romper cualquiera deja la frase sin respaldo demostrable, aunque sea cierta. Deja de valer si se entiende que todo eslabón exige un documento aparte: en proyectos pequeños, nota y ficha pueden estar en la misma fila.

### Identificadores estables

Un identificador no depende de la posición. No uses «página 45, línea 3», que cambia con la maqueta. Usa algo como [A017] y deja que A017 viaje con la idea. Los números no necesitan orden: una afirmación nueva puede ser A140 aunque vaya en el capítulo uno. No reutilices un número retirado.

Para los pasajes largos que dependen de varias fuentes, divide en afirmaciones. «El mercado se trasladó en 1954 por las quejas» contiene dos: la fecha y la causa. Cada una puede tener un apoyo distinto, y la causa suele ser la débil.

### Cómo marcar

Hay tres maneras habituales, con ventajas y problemas. Los **comentarios** del procesador de textos son visibles al revisar, pero pueden perderse al exportar o al cambiar de programa. Los **identificadores** escritos en el propio texto, entre corchetes, viajan con la frase aunque la muevas y hay que eliminarlos antes de publicar. La **tabla externa** sola no ensucia el texto, pero se desincroniza en cuanto reescribes. Los anclajes internos de un procesador o un sistema de control de versiones pueden ayudar, según las herramientas.

![Comparación entre marcar con comentarios, con identificadores en el texto y con una tabla externa](../../../assets/diagramas/clases/33-16-2.svg)

La comparación recoge los tres métodos. Sostiene que combinar identificadores en el texto con una tabla suele ser lo más robusto para un libro. Deja de valer si tu editorial trabaja en un flujo que no admite corchetes; acuerden antes la alternativa.

### Del manuscrito a la maqueta

Cuando el texto pasa a maquetación, las marcas pueden mostrarse, convertirse en notas o desaparecer. Antes de enviar, guarda una versión con marcas, genera las notas y referencias definitivas y entrega una versión limpia. Conserva la versión marcada y la tabla, con la fecha, para las correcciones posteriores. Al corregir pruebas, usa el texto con marcas como referencia y aplica los cambios también allí.

### Mantener la correspondencia al reescribir

Toda reescritura puede romper vínculos. Tres casos: la frase se mueve (el identificador debe ir con ella), se divide (cada parte necesita su apoyo) o se funde (la nueva necesita ambos identificadores). Cuando condenses dos afirmaciones en una, comprueba que la nueva frase no diga más que las originales. Es un fallo común: al fundir, aparece una causa que ninguna fuente tenía.

![Ciclo de cuatro pasos para que la trazabilidad siga siendo válida después de cambiar el texto](../../../assets/diagramas/clases/33-16-3.svg)

El ciclo muestra el mantenimiento. Sostiene que la trazabilidad no se termina: se repite en cada ronda. Deja de valer si el muestreo se toma como verificación completa; solo detecta problemas del sistema.

### Huérfanas y sin apoyo

Dos problemas opuestos. Una **nota huérfana** ya no sostiene ninguna frase. No la borres: márcala sin uso, por si el pasaje vuelve. Una **frase sin apoyo** no tiene nota: o la documentas, o la conviertes en opinión explícita, o la retiras. Busca ambas ordenando la tabla y comparando con las marcas del texto.

### La dirección hacia delante

Cuando una fuente resulte errónea o se retire, filtra la tabla por su código y revisarás todas las frases dependientes. Sin esta dirección tendrías que releer el libro entero buscando. Vale también cuando aparece una fuente mejor: sabrás dónde sustituir.

### Responder a una duda

Cuando un corrector o lector pregunte, responde con la frase exacta, la fuente y el punto, y con el tipo: «el documento dice esto; la causa es mi inferencia a partir de aquello». Si la fuente no sostiene la frase, dilo y corrige. La trazabilidad no sirve para defender lo indefendible.

### Versiones

Guarda versiones fechadas del texto y de la tabla, y anota qué cambió. Si usas un sistema de control de versiones, el historial te dice cuándo cambió una frase y con qué justificación. Si no, un nombre con fecha y una línea de cambios bastan.

### Cuándo empezar

La trazabilidad que se monta al final es arqueología: hay que reconstruir de dónde salió cada frase cuando ya no lo recuerdas. La que se monta mientras escribes cuesta segundos por afirmación. El mejor momento es el primer borrador: al escribir una frase que afirma algo, pon entre corchetes el código de la nota de la que sale. Si no hay nota, escribe [sin apoyo]. Esas dos marcas convierten los huecos en una lista visible y evitan que una frase sin base se integre en el texto como si la tuviera.

Si empiezas tarde, no intentes trazarlo todo de golpe. Prioriza las afirmaciones que dañarían a alguien si fueran falsas, después las centrales y por último las de ambiente, igual que en la verificación.

### Afirmaciones compuestas y cómo cortarlas

Muchas frases mezclan hecho, fecha, causa y juicio. «Aquel año, el mercado, que ya era insuficiente, se trasladó por fin gracias a la presión vecinal». Contiene al menos cuatro cosas: que era insuficiente (un juicio), la fecha, el traslado y la causa. La trazabilidad exige preguntar por cada una. El juicio puede ser tuyo y decirse así; la fecha, de un acta; la causa, de una inferencia. Cuando cortas la frase en piezas, muchas veces descubres que una palabra como «por fin» o «gracias a» introducía una valoración que nadie documentó.

Los conectores causales merecen una revisión propia. Subraya en tu capítulo «porque», «por», «gracias a», «debido a», «lo que provocó» y comprueba que cada uno tiene apoyo. Es la revisión más rentable de todas.

### La tabla: columnas mínimas y columnas útiles

Empieza con seis columnas: identificador, resumen de la afirmación, nota, fuente, localizador y estado. Añade tipo y grado cuando el libro tenga afirmaciones discutidas. Una columna de capítulo ayuda a revisar por partes, y una de «sensible» señala las que requieren asesoramiento. No metas en la tabla las citas completas ni tus reflexiones; para eso están las notas. Si la tabla es demasiado ancha, nadie la mantiene.

Puedes llevarla en una hoja de cálculo, que permite filtrar por fuente y por estado, o en un documento de texto si es corta. Lo importante es poder filtrar y ordenar, y que la tabla y el texto se actualicen en el mismo acto.

### Qué pasa con las ideas que no vienen de una fuente

Algunas frases son tuyas: interpretaciones, comparaciones, conclusiones. También se trazan cuando el lector podría confundirlas con hechos. En la columna de tipo, escribe «inferencia» y en la de fuente, los elementos en los que se apoya. Así, si una de esas piezas cae, sabrás que la inferencia tambalea. Una conclusión que depende de tres notas es vulnerable a la caída de cualquiera de ellas, y conviene que se vea.

### Las imágenes, tablas y cuadros

Los pies de foto, las leyendas, las cifras de una tabla y los rótulos de un mapa son afirmaciones y necesitan filas. Se olvidan porque no están en el cuerpo del texto y porque se corrigen en otra fase, a veces por otra persona. Añade a la tabla una columna para el tipo de elemento y revisa estos con el mismo rigor. Una fecha errónea en un pie se lee antes que el capítulo.

### Lo que la trazabilidad no registra

La trazabilidad dice de dónde sale una frase, no si la fuente tenía razón. Una afirmación puede estar perfectamente trazada y ser falsa porque la fuente lo era. Por eso la tabla lleva un campo de grado de apoyo y otro de verificación separados del de origen. También hay conocimientos que están en tu oficio y que no puedes atribuir a un documento concreto; si son relevantes, anótalos como experiencia propia y decide si basta.

### Una ronda de actualización, paso a paso

Después de una reescritura grande, dedica una sesión a ponerlo al día. Primero busca en el texto todos los identificadores y compáralos con la tabla: los que faltan en el texto pueden ser huérfanos o haber desaparecido con un párrafo cortado; los que faltan en la tabla son afirmaciones nuevas sin registrar. Segundo, lee los párrafos que cambiaron y comprueba que cada identificador sigue junto a la idea que sostiene. Tercero, busca frases nuevas que afirmen algo y no tengan marca. Cuarto, actualiza estados. Para un capítulo, suele ser cuestión de minutos si se hace pronto.

Pon la fecha de la ronda en la tabla. Si más tarde aparece un desajuste, sabrás entre qué versiones se produjo.

### Muestreo con criterio

Comprobar todas las filas en cada ronda es imposible. Elige una muestra que incluya las afirmaciones nuevas, las que cambiaron y unas cuantas de las antiguas al azar. Para cada una, sigue la cadena completa hasta el punto de la fuente y compara las palabras, no solo la idea. Si encuentras un error, pregúntate si es un caso aislado o un patrón: por ejemplo, que al fundir párrafos se pierdan causas, o que las páginas de una fuente estén mal. Un patrón se corrige en todo el libro.

### La trazabilidad en equipo

Cuando intervienen autor, editora, corrector y maquetador, cada uno puede romper vínculos sin saberlo. Acordad reglas sencillas: no se borran marcas sin avisar, toda frase nueva con un hecho lleva marca o un aviso, y las correcciones de datos se anotan en la tabla. El corrector no tiene por qué conocer las fuentes, pero sí saber que un identificador no es un error tipográfico. Explícalo en el encargo.

Cuando las correcciones llegan como cambios en un documento, revísalas con el filtro de las marcas antes de aceptarlas en bloque. Es común que una corrección de estilo cambie «se estima» por «se sabe» sin que nadie lo note.

### Del libro a la reedición

Una segunda edición es el momento en que la tabla paga su coste. Filtra las afirmaciones sensibles al tiempo y compruébalas; revisa las fuentes que hayan sido corregidas o sustituidas; incorpora las correcciones de lectores y apunta en la tabla la edición en que cambiaron. Sin tabla, la revisión de una reedición suele limitarse a corregir erratas, porque nadie sabe qué comprobar.

### Qué hacer con los errores descubiertos tarde

Si encuentras una afirmación mal apoyada después de publicar, no la escondas. Usa la tabla para saber si hay otras que dependen de la misma fuente, anota la corrección, comunícala a la editorial y decide la vía: fe de erratas, cambio en la siguiente impresión o nota en la edición digital. Contesta a quien te avisó con la verdad y agradece. Un libro que corrige bien gana credibilidad.

### Ejemplo de conversación con la correctora

Imagina que la correctora escribe: «La frase del capítulo tres sobre las quejas me parece muy categórica; ¿de dónde sale?». Buscas la marca A032 en el texto, abres la tabla, ves que dice inferencia, con la carta y la entrevista como apoyo, y respondes con las dos fuentes y con la propuesta de redacción. La conversación dura dos minutos y termina con un texto mejor. Sin marca, habría terminado con una frase borrada por precaución o mantenida por inercia.

### Elegir los identificadores para no confundirse

Un identificador útil es corto, visible y fácil de buscar. Usar una letra y tres cifras, por ejemplo A001, permite localizarlo con la función de búsqueda sin confundirlo con años o páginas. No uses los códigos de fuente como identificadores de afirmación: son cosas distintas, y una afirmación puede tener varias fuentes. Si tu libro tiene varios capítulos escritos en paralelo, asigna a cada capítulo un bloque de números, o incluye el capítulo en el código, de modo que dos personas no generen el mismo.

Evita marcas que un programa pueda interpretar como formato, como asteriscos o llaves que algunas herramientas tratan de manera especial. Los corchetes suelen ser seguros, pero prueba con tu programa: inserta, exporta a otro formato y comprueba que siguen ahí.

### La tabla como herramienta de escritura

La tabla no sirve solo para defenderse. Leerla por capítulos muestra dónde se concentran las pruebas y dónde hay un párrafo entero sostenido por una sola fuente o por ninguna. Puede revelar que todo el argumento de un apartado depende de una entrevista, lo cual no es un defecto si el apartado trata de esa experiencia y sí lo es si pretende generalizar. Con esa vista, puedes decidir dónde buscar más, dónde rebajar el tono y dónde acortar.

### Cuando la fuente no permite citar el punto

Algunas fuentes no tienen páginas ni minutos: una web continua, un documento sin foliar, una conversación no grabada. Anota el localizador que puedas: título de sección, orden del párrafo, fecha y hora de la conversación, y guarda la copia o la nota que permita reconstruir el contexto. Di en la tabla que el localizador es aproximado. Es preferible una indicación honesta y aproximada que una precisión inventada.

### Por qué se rompe la trazabilidad y cómo verlo venir

Las roturas tienen causas repetidas. La primera es mover un párrafo sin mover la marca, sobre todo al reorganizar capítulos. La segunda es cortar texto y pegar en otro lugar una versión que habías guardado antes, con marcas antiguas. La tercera es que una fuente se sustituya por otra mejor y las filas sigan apuntando a la anterior. La cuarta es que dos personas editen copias distintas y una se imponga sobre la otra. La quinta es la conversión de formatos, que pierde comentarios o anclas.

Cada causa tiene un momento en que se puede vigilar: al reorganizar, al pegar desde un archivo viejo, al cambiar una fuente, al fusionar copias y al exportar. Si programas una comprobación breve en esos momentos, casi ningún fallo llega a la imprenta.

### Indicadores sencillos

Puedes seguir tres números en la hoja: afirmaciones registradas, afirmaciones verificadas y afirmaciones sin apoyo o pendientes. No son una medida de calidad, pero muestran si el trabajo avanza y dónde se acumula la deuda. Una tasa de pendientes que sube cuando se acerca la entrega es una señal para hablar con la editora antes, no después. Anota además cuánto tardas en responder a una duda de muestra: si supera unos pocos minutos, algo en la estructura está fallando.

### La relación con el dossier y la hoja de verificación

El dossier sintetiza lo investigado y la hoja de verificación comprueba afirmaciones. La trazabilidad las enlaza con el texto: una fila puede apuntar a un hallazgo del dossier o a una línea de la hoja, además de a la fuente. Así, cuando un hallazgo cambie de grado, sabrás qué frases ajustar, y cuando una afirmación se verifique, su estado se actualiza en un solo sitio. Si los tres documentos usan los mismos códigos, moverse entre ellos es inmediato.

No hace falta duplicar datos. Deja que la tabla de trazabilidad contenga solo los enlaces y que cada documento conserve su contenido.

### Trazar sin ahogar la escritura

El riesgo contrario es que el método paralice. Si cada frase se interrumpe para registrar, pierdes el ritmo. Alterna: escribe de corrido y, al terminar un apartado, marca las afirmaciones mientras las tienes frescas. Usa marcas provisionales rápidas, como [?] o [N], que completarás después. Lo único que no se puede dejar para mucho más tarde es el origen: recordar al día siguiente de dónde sacaste algo es fácil; recordarlo tres meses después, no.

### Entregar la versión limpia

Para quitar las marcas sin dejar restos, haz la limpieza en una copia, con una búsqueda que localice el patrón exacto de tus identificadores, y revisa después que no queden dobles espacios ni signos de puntuación huérfanos. Haz una lectura de la versión limpia antes de enviarla. Guarda juntas, con la misma fecha, la versión limpia, la marcada y la tabla. Si la limpieza se hace a mano, pide que otra persona revise un capítulo al azar en busca de corchetes olvidados.

### Cuando la afirmación depende de varias fuentes en desacuerdo

Si una frase se apoya en fuentes que no coinciden, la fila debe mostrarlo. Escribe en la columna de fuente todas las pertinentes, marca cuál apoya y cuál contradice, y refleja la discrepancia en el estado, por ejemplo «en disputa». La redacción del texto ha de seguir ese estado: atribuir o mostrar las dos versiones. Así, si más adelante aparece un documento decisivo, sabrás exactamente qué frase revisar y en qué sentido, sin tener que reconstruir el debate desde cero.

La misma fila sirve para recordar las promesas hechas a las personas entrevistadas: si una cita solo puede usarse de cierta manera o bajo seudónimo, añade esa condición en una columna de restricciones. Una correctora que acorta una frase debe verla antes de cambiarla.

### Trazar citas textuales

Las citas entre comillas merecen un trato propio, porque cualquier cambio las falsea. Para cada una, la fila debe decir de qué documento o grabación sale, en qué punto y si es literal, traducida o editada con consentimiento. Si recortaste palabras, anota dónde y por qué; si tradujiste, quién tradujo y dónde está el original. Antes de imprimir, compara cada cita con su origen letra por letra, no de memoria ni contra una nota copiada de otra nota. Es habitual que una cita se suavice un poco en cada versión hasta que ya no la reconocería quien la dijo.

Marca además las citas en la tabla para que la correctora no «mejore» su gramática. Una corrección de estilo dentro de unas comillas convierte lo que alguien dijo en lo que tú habrías querido que dijera.

### Cifras derivadas y cálculos propios

Algunas cifras del texto no están en ninguna fuente: las calculaste tú, por ejemplo un porcentaje, una diferencia entre dos años o una conversión de unidades. La fila debe conservar las cifras de partida, con su fuente, y la operación realizada. Así otra persona puede repetirla y, si cambia un dato de partida, sabrás que la derivada cambia también. Sin ese registro, un porcentaje correcto se vuelve indefendible y un error de cuenta pasa inadvertido.

Ten cuidado con las comparaciones entre fuentes que no miden lo mismo. Si restas dos cifras que proceden de métodos distintos, el resultado puede parecer exacto y no significar nada. Anota esa advertencia en la columna de límites.

### Qué hacer cuando no hay herramienta

No necesitas un programa especial. Un documento con corchetes y una hoja de cálculo bastan. Lo que hace que funcione es la disciplina de tres gestos: marcar al escribir, mover la marca con la frase y revisar tras cada ronda. Una herramienta sofisticada sin esos gestos produce la misma confusión, solo que con más menús. Elige la más sencilla que tu editorial pueda abrir y que sepas mantener cansado, a las once de la noche y con la maqueta esperando.

### Cómo se presenta al lector

El lector no ve tus identificadores, pero sí se beneficia de ellos: las notas, la lista de fuentes y las atribuciones en el texto salen de la tabla. Decide qué parte de la cadena se muestra, según el género. En un ensayo académico, casi toda afirmación relevante lleva nota; en divulgación, suele bastar una nota de fuentes por capítulo y atribuciones en la frase. En cualquier caso, la versión interna conserva el detalle, de modo que puedes publicar ligero sin haber perdido nada.

### El momento de la maqueta

La maqueta introduce su propio riesgo. El texto se vuelca en otro programa, las notas se renumeran, los pies de foto se escriben de nuevo y a veces alguien corrige directamente sobre las páginas compuestas sin tocar tu archivo. Si la corrección solo vive en la maqueta, tu versión marcada queda atrasada y la siguiente edición partirá de un texto viejo. Acordad que cada cambio de contenido hecho en pruebas se comunica y se replica en la versión marcada y, si afecta a un dato, en la tabla.

Al revisar pruebas, lleva la tabla abierta y comprueba tres cosas: que cada nota numerada apunta a la referencia correcta, que ningún pie de foto cambió una fecha o un nombre y que las salvedades no desaparecieron para que un párrafo cupiera en la página. Esta última es frecuente: se corta «según el acta» para ganar una línea y la afirmación pasa a sonar propia y segura. Si hay que recortar, busca otra frase.

### Qué aprendes sobre tu propia escritura

Tras unas rondas, la tabla devuelve información que no buscabas. Verás qué tipo de frase se te escapa sin apoyo, en qué capítulos tiendes a afirmar causas y qué fuentes usas demasiado. Apunta dos o tres de esos patrones y tenlos presentes en el siguiente borrador. Quizá descubras que las transiciones bonitas son donde nacen tus afirmaciones sin base, o que confías más en lo que te contaron de viva voz que en lo que leíste. Corregir el hábito ahorra más trabajo que corregir cada frase por separado.

### Una prueba antes de extender el sistema

Antes de aplicar las marcas a todo el libro, pruébalas en un solo capítulo durante una ronda completa: escribir, reescribir, pasar por corrección y limpiar. Verás qué columnas no rellenas nunca, qué marcas estorban y en qué paso se pierden. Ajusta el método con esa experiencia y solo entonces extiéndelo. Cambiar de sistema con medio libro marcado es mucho más costoso que dedicar una semana a probarlo al principio. Anota las reglas que decidas en media página, para aplicarlas igual en el capítulo doce que en el primero.

Si trabajas con una editora, enséñale el capítulo de prueba. Ella puede decirte qué formato soporta su flujo y qué necesita ver para revisar, antes de que el método esté demasiado asentado para cambiarlo.

Y cuando cierres una ronda, dedica un minuto a anotar qué filas quedan pendientes y quién las resolverá. Una tabla con pendientes visibles y con dueño es fiable; una que aparenta estar completa porque nadie actualizó los estados es peor que no tener ninguna, porque invita a confiar sin comprobar. Si trabajas solo, ponte a ti mismo una fecha para cada una y revísala antes de entregar.


Escribe la fecha de la última ronda en un lugar visible, de modo que quien abra la tabla sepa hasta dónde llega su vigencia.

## Ejemplo guiado

Mario rehace el capítulo tres. Todo es inventado.

**Pasaje.** «El mercado se trasladó a la plaza nueva en 1954, por las quejas del vecindario, y allí permaneció hasta que se construyó el pabellón».

**Descomposición.** A031: traslado en 1954. A032: causa, quejas. A033: permanencia hasta el pabellón.

| Id | Afirmación | Nota | Fuente y punto | Tipo | Estado |
| --- | --- | --- | --- | --- | --- |
| A031 | Traslado en 1954 | N12 | Acta F03, folio 8 | Hecho | Verificada |
| A032 | Por quejas | N18, N19 | Carta F07; entrevista E02 min 9 | Inferencia | Matizar |
| A033 | Permanece hasta el pabellón | — | — | Sin apoyo | Pendiente |

**Qué aparece.** La carta menciona quejas por suciedad y el acta cita «razones de tráfico». La causa única era una fusión de Mario. A033 no tiene apoyo.

**Nueva versión.** «El mercado se trasladó a la plaza nueva en 1954 [A031]. El acta habla de razones de tráfico, y una carta de vecinos se quejaba de la suciedad [A032]. Más tarde se construyó un pabellón [A034]».

A034 sustituye a A033 cuando encuentra un documento de la obra, aunque sin la fecha del traslado al pabellón, que no afirma.

**Respuesta a la correctora.** «La fecha está en el acta, folio 8. La causa: dos motivos documentados; el texto ya no afirma que fuera uno». La respuesta tarda un minuto.

**La ronda de actualización.** Tras la cuarta reescritura, Mario busca las marcas en el capítulo y compara. Encuentra dos identificadores que ya no están en el texto, porque borró un párrafo sobre horarios; marca sus filas sin uso. Encuentra tres frases nuevas con fechas y sin marca, las documenta o las convierte en preguntas. Anota la fecha de la ronda. En el muestreo de cinco filas descubre que una página del acta estaba mal copiada: el folio era el 18 y no el 8 que había puesto. Corrige la tabla y revisa las otras referencias al mismo libro de actas.

Segundo caso: una fuente, F07, resulta ser una copia tardía con errores. Mario filtra la columna de fuente y encuentra seis afirmaciones que dependen de ella. Las revisa una a una.

## Práctica

**Materiales:** un capítulo o texto de dos a tres páginas y tus notas; dos horas.

**Paso 1 (20 minutos).** Marca veinte afirmaciones comprobables con identificadores.

**Paso 2 (40 minutos).** Construye la tabla con nota, fuente, página, tipo y estado.

**Paso 3 (20 minutos).** Reescribe un apartado moviendo y fundiendo frases, y actualiza.

**Paso 4 (15 minutos).** Busca huérfanas y frases sin apoyo.

**Paso 5 (15 minutos).** Muestrea cinco filas hasta la fuente.

**Paso 6 (10 minutos).** Genera una versión limpia y guarda la marcada.

**Prueba de la pregunta.** Pide a otra persona que señale tres frases al azar del texto limpio. Cronometra cuánto tardas en mostrar la fuente y el punto de cada una. Anota dónde tropezaste y ajusta la tabla.

**Entregables:** `trazabilidad.md` con veinte filas, texto marcado y texto limpio.

## Ejercicios

**Ejercicio 1.** Divide tres frases complejas en afirmaciones. Criterio: cada una con un solo hecho o relación.

**Ejercicio 2.** Elige un método de marca para tu herramienta y justifica. Criterio: dices qué riesgo tiene y cómo lo reduces.

**Ejercicio 3.** Funde dos frases y comprueba que no nace una causa. Criterio: la nueva no dice más que las originales.

**Ejercicio 4.** Simula que una fuente es errónea y lista las frases afectadas. Criterio: filtro por código y acción para cada una.

**Ejercicio 5.** Responde por escrito a una duda de corrector en cinco líneas. Criterio: fuente, punto, tipo y acción.

**Ejercicio 6.** Audita cinco filas de un compañero. Criterio: informe de fallos y una mejora.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Referencia junto a otra frase | Reescritura sin mover marca | Identificador que viaja |
| Causa sin fuente | Fusión de frases | Descomponer y verificar |
| No se sabe qué depende de una fuente | Solo dirección hacia atrás | Columna de código y filtro |
| Tabla desfasada | Se actualiza al final | Actualizar por ronda |
| Corchetes en el libro impreso | Sin limpieza | Versión limpia comprobada |
| Páginas de maqueta como identificador | Posición cambiante | Códigos estables |

El más grave es la fusión inadvertida: el texto suena más fluido y afirma más. Revisa los conectores «por», «porque» y «gracias a» después de cada reescritura.

El segundo es abandonar la tabla cuando aprieta el plazo, que es cuando más se necesita.

## Autoevaluación

1. ¿En qué dos direcciones sirve la trazabilidad?

<details><summary>Respuesta</summary>

De la frase a la fuente y de la fuente a las frases que dependen de ella.

</details>

2. ¿Qué afirmaciones se trazan?

<details><summary>Respuesta</summary>

Las que un lector pueda tomar como hecho y las inferencias relevantes.

</details>

3. ¿Por qué el identificador no puede depender de la posición?

<details><summary>Respuesta</summary>

Porque la posición cambia con reescrituras y maqueta.

</details>

4. ¿Qué pasa al fundir frases?

<details><summary>Respuesta</summary>

Puede aparecer una relación que ninguna fuente sostiene.

</details>

5. ¿Qué es una nota huérfana?

<details><summary>Respuesta</summary>

Una que ya no sostiene ninguna frase; se marca y se conserva.

</details>

6. ¿Qué haces si la fuente no sostiene la frase?

<details><summary>Respuesta</summary>

Corregir, atribuir o retirar, y decirlo.

</details>

7. ¿Qué se guarda al publicar?

<details><summary>Respuesta</summary>

La versión marcada y la tabla, con fecha, además del texto limpio.

</details>

8. ¿Basta un muestreo para verificar?

<details><summary>Respuesta</summary>

No, sirve para detectar fallos del sistema.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Trazabilidad | traceability | Seguir un dato de texto a fuente y viceversa |
| Identificador | identifier | Código estable de una afirmación |
| Localizador | locator | Punto exacto en la fuente |
| Huérfana | orphan note | Nota sin uso |
| Versión limpia | clean copy | Texto sin marcas de trabajo |
| Inferencia | inference | Conclusión propia a partir de datos |
| Muestreo | sampling check | Comprobación de una parte |
| Control de versiones | version control | Registro de cambios fechados |

## Evidencia y criterio de aceptación

Entrega `trazabilidad.md` con veinte afirmaciones enlazadas con nota, fuente y página.

Lista de verificación:

- Cada fila tiene identificador, nota, fuente, localizador y tipo.
- Las inferencias están marcadas.
- No quedan frases sin apoyo sin señalar.
- La tabla refleja la última reescritura.
- Cinco filas muestreadas llevan a la fuente.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Referencias sueltas sin identificadores. |
| Suficiente | Veinte filas completas. |
| Sólido | Además, actualización tras reescritura, huérfanas y dirección hacia delante probada. |

## Límites

No sustituye la verificación ni garantiza que las fuentes sean correctas. Las funciones de procesadores y gestores cambian; verifica su vigencia. El mercado, los documentos y las personas son inventados.

No subas a servicios compartidos tablas con datos personales de testigos; los derechos y la privacidad dependen de la ley aplicable y no es asesoría legal. Las herramientas de inteligencia artificial pueden reescribir y romper vínculos o inventar causas; revisa tras usarlas. Las tablas deben ser legibles con lector de pantalla, con encabezados claros.

### Preguntas frecuentes

**¿Veinte filas bastan para un libro?** No; es el ejercicio. Un libro completo puede tener cientos, y conviene empezar por las centrales.

**¿Puedo trazar después de terminar el libro?** Puedes, priorizando lo sensible y lo central, pero cuesta mucho más y habrá afirmaciones cuyo origen ya no recuerdes; para ellas, documenta de nuevo o retíralas.

**¿Qué hago si el programa elimina las marcas al exportar?** Prueba la exportación con dos marcas antes de usar el sistema en todo el libro. Si se pierden, usa identificadores escritos como texto en lugar de comentarios o campos ocultos.

**¿Se publica la tabla?** Normalmente no; sirve de respaldo interno.

## Fuentes

- Wayne C. Booth, Gregory G. Colomb y Joseph M. Williams, The Craft of Research, ediciones sucesivas. Qué respalda: la relación entre afirmación y evidencia. (sugerida, no consultada en esta versión)
- International Fact-Checking Network, Código de principios. Qué respalda: identificar las fuentes de modo que se pueda replicar la comprobación. (oficial, consultada el 2026-12-26) https://ifcncodeofprinciples.poynter.org/the-commitments
- Chicago Manual of Style, edición vigente. Qué respalda: la correspondencia entre notas y bibliografía. (sugerida, no consultada en esta versión)
- Zotero, documentación de inicio. Qué respalda: la inserción de citas vinculadas en procesadores. (oficial, consultada el 2026-12-26) https://www.zotero.org/support/quick_start_guide

## Conexiones y siguiente paso

Ya puedes seguir cada dato hasta su origen. Antes del proyecto final, la clase Revisión sistemática y estado del arte enseña a hacer lo mismo con la literatura existente sobre un tema, y el Proyecto: dossier de investigación para un libro reunirá la tabla con el dossier.

---

<div align="center">

**[← Clase 33.15](../../33/15/README.md) · [📘 Bloque 33](../../../partes/33-investigacion-y-documentacion.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 33.17 →](../../33/17/README.md)**

[⏮ Bloque 32](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md) · [Bloque 34 ⏭](../../../partes/34-psicologia-del-lector.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
