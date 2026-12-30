<div align="center">

# 📗 Clase 26.23 — Libros accesibles impresos: braille y letra grande

**Bloque 26 · Tipografía, diseño y producción física · clase 23 de 24**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 26.22](../../26/22/README.md) · [📘 Bloque 26](../../../partes/26-tipografia-diseno-y-produccion-fisica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.24 →](../../26/24/README.md)**

[⏮ Bloque 25](../../../partes/25-software-y-produccion-editorial.md) · [Bloque 27 ⏭](../../../partes/27-digital-publishing-epub-y-accesibilidad.md)

</div>

---

**Roles que más usan esta parte:** [Corrector/a ortotipográfico y de pruebas](../../../roles/corrector-ortotipografico.md) · [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Diseñador/a editorial y maquetador/a](../../../roles/disenador-editorial-maquetador.md) · [Ilustrador/a](../../../roles/ilustrador.md) · [Diseñador/a de cubiertas](../../../roles/disenador-cubiertas.md) · [Especialista en preprensa y producción gráfica](../../../roles/especialista-preprensa.md)

## Antes de empezar

En Legibilidad y lectura continua aprendiste que una letra se lee mejor o peor según su forma, su tamaño, el interlineado y la longitud de la línea. En Retícula, mancha y márgenes viste cómo se ordena una página, y en las clases de papel y encuadernación, cómo se vuelve objeto. Hasta aquí has pensado, sobre todo, en una persona lectora que ve con comodidad un libro convencional. Esta clase amplía quién está al otro lado.

El caso conductor es este. Nicolás Pardo, personaje inventado, publicó un libro de relatos de 200 páginas sobre la vida en un puerto. Una lectora mayor le escribe: «Me gustaría leerlo, pero la letra es demasiado pequeña para mí». Semanas después, una profesora le cuenta que un alumno ciego de su grupo quisiera leer un relato para comentarlo en clase. Nicolás quiere hacer algo y no sabe por dónde empezar, ni qué le corresponde a él, qué a una organización especializada y qué a la ley.

Vas a producir `edicion-letra-grande.md`: la especificación de una edición en letra grande de un texto concreto, con tamaño, familia, contraste, interlineado, página, estimación de extensión y peso, plan de prueba y lista de contactos a buscar para braille.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Distinguir las necesidades que atienden la letra grande, el braille y el libro táctil.
2. Elegir tamaño, familia, interlineado, contraste y papel de una edición ampliada y justificar cada elección.
3. Estimar la extensión y el peso de una edición en letra grande a partir del texto original, con supuestos explícitos.
4. Explicar en qué consiste la transcripción a braille y por qué requiere especialistas.
5. Preparar un archivo fuente estructurado y descripciones de imágenes que faciliten ediciones accesibles.
6. Identificar qué derechos y permisos conviene revisar antes de producir una versión accesible.
7. Planificar una prueba con personas lectoras y recoger sus observaciones con respeto.

## Por qué importa

Un libro que no se puede leer no llega, por muy bueno que sea. Las personas con visión reducida, ceguera o dificultades para manejar un libro forman parte del público, incluidas muchas personas mayores que han leído toda la vida y ahora encuentran letra diminuta. Accesibilidad no es un favor ni un añadido de última hora: es decidir que ese público cuenta.

También es un problema de planificación. Una edición accesible que se piensa al final suele salir cara y tarde, y a veces no sale. Si el archivo original está bien estructurado, con títulos reales y descripciones de imágenes, la versión ampliada o el braille exigen menos reconstrucción. La misma disciplina que ayuda al libro digital ayuda al impreso.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Letra grande | Mayor altura de letra, aire y contraste | Devuelve la lectura con los ojos a quien ve poco |
| Braille | Código táctil de puntos en relieve | Permite alfabetización y lectura autónoma sin vista |
| Libro táctil | Relieve, texturas y objetos | Hace perceptibles ilustraciones y conceptos |
| Archivo estructurado | Jerarquías y descripciones | Reduce el costo de cada versión |
| Derechos | Permisos y excepciones | Permite producir y distribuir sin infringir |

## La idea, paso a paso

### A quién servimos: no hay un solo lector

La discapacidad visual no es una sola cosa. Hay personas que ven borroso, otras que tienen visión en una zona reducida del campo, otras sensibles al brillo, otras que no perciben ciertos colores y otras que no ven nada. Hay quien sabe braille desde la infancia y quien perdió la vista de adulto y no lo aprendió. Hay personas con dificultades motoras que no pueden sostener un libro pesado. Cada necesidad pide una solución distinta, y ninguna edición las cubre todas.

La consecuencia práctica: antes de diseñar, pregunta. ¿Para quién es esta edición? ¿Qué usan hoy? ¿Prefieren papel, audio o una pantalla con ampliación? Un audiolibro puede servir mejor a alguien que una edición impresa enorme, y una persona con lector de pantalla puede preferir un archivo accesible. La pregunta no es «¿qué edición hago?», sino «¿qué permite a esta persona leer?».

![Comparación entre letra grande, braille y libros táctiles según a quién sirven y cómo se producen](../../../assets/diagramas/clases/26-23-1.svg)

La comparación separa tres caminos que a veces se confunden. La letra grande se lee con la vista, así que todo gira en torno a tamaño y contraste. El braille se lee con el tacto y es otro sistema de escritura. El libro táctil transforma imágenes. La figura simplifica: hay lectores que usan dos a la vez y productos que combinan braille y texto impreso en la misma página.

### Letra grande: el tamaño no se mide solo en puntos

En una edición en letra grande se aumentan el cuerpo de la letra y el espacio que la rodea. Varias organizaciones especializadas recomiendan cuerpos a partir de 16 o 18 puntos, pero las cifras difieren y conviene consultar la guía vigente de la entidad con la que trabajes; aquí no se consultaron para fijar un mínimo, así que trátalo como punto de partida a probar.

Además, el número de puntos engaña. Dos letras del mismo cuerpo pueden tener alturas de minúscula muy distintas. La altura de la x, que conoces de Anatomía de la letra, es lo que determina el tamaño que se percibe en el texto corrido. Una familia con x alta a 16 puntos puede verse más grande que otra con x baja a 18. Por eso se especifica cuerpo y familia juntos, y se aprueba con una muestra impresa al tamaño final.

### Familia, peso y formas

Para letra grande interesa que los signos no se confundan: una «I» mayúscula, una «l» minúscula y un «1» distinguibles; una «rn» que no parezca «m»; ojos abiertos en «a», «e» y «c». El peso no debe ser muy fino, porque los trazos delicados desaparecen para quien tiene poco contraste, ni tan grueso que cierre los espacios internos. Las sin serifa se recomiendan a menudo, pero una romana robusta y abierta puede funcionar igual de bien. No hay una familia universal: decide probando.

Hay familias diseñadas pensando en la baja visión, como la Atkinson Hyperlegible, difundida por el Braille Institute. Es una opción entre varias, no una obligación. Comprueba su licencia antes de usarla en un producto, y pruébala con tu texto y tus acentos.

Evita para texto largo la cursiva, las mayúsculas seguidas y el texto sobre fondos con textura. Para resaltar usa negrita con moderación o el propio contexto. Si tu texto usa la cursiva con valor de significado (títulos, voces extranjeras), conserva la distinción de otro modo y explícalo.

### Aire: interlineado, párrafos, línea y márgenes

Un cuerpo mayor exige más interlineado; una proporción entre 1,25 y 1,5 veces el cuerpo es un punto de partida razonable para probar. Las líneas no deben ser tan cortas que obliguen a cortar la lectura continuamente, ni tan largas que sea difícil encontrar el inicio de la siguiente. La alineación a la izquierda con margen derecho irregular mantiene el espacio entre palabras constante, lo que ayuda; la justificación puede abrir huecos grandes, sobre todo con letra grande y columnas estrechas. La partición de palabras conviene reducirla o evitarla.

Separa los párrafos de manera clara, con una línea en blanco o una sangría notable, y deja márgenes amplios. El margen interior importa especialmente: si el texto se hunde en el lomo, quien usa una lupa o acerca el libro no lo alcanza. Las páginas también sirven para orientarse: encabezados repetidos, números grandes, comienzos de capítulo reconocibles y un índice con la misma letra ampliada.

![Capas de decisiones de una edición en letra grande, desde el tamaño de la letra hasta la manejabilidad del libro](../../../assets/diagramas/clases/26-23-3.svg)

La capas recuerdan que el tamaño es solo la primera decisión. Puedes subir la letra a 20 puntos y arruinar el resultado con un papel brillante que refleja, o con un libro de dos kilos que nadie puede sostener. El orden de las capas no es de importancia absoluta: para una persona sensible al brillo, el papel puede pesar más que el cuerpo.

### Contraste, color y papel

El contraste es la diferencia de luminosidad entre texto y fondo. La combinación segura es tinta muy oscura sobre papel claro mate. Un blanco muy brillante puede deslumbrar; un ahuesado suave suele ser cómodo, pero reduce algo el contraste, así que pruébalo. Evita el texto en gris, el texto sobre fotografías y la información que dependa solo del color. Si la cubierta lleva el título sobre una imagen, añade un fondo liso detrás.

El papel debe ser opaco: el transparentado crea un ruido visual que a quien ve poco le cuesta filtrar. Gramaje, volumen y tipo de superficie se deciden con muestras. Un estucado brillante puede parecer lujoso y ser una mala elección.

### Cuántas páginas: la estimación que nadie debe saltarse

La ampliación multiplica la extensión, y eso cambia el costo, el lomo, el peso y a veces obliga a dividir en volúmenes. Estímalo antes.

El método es sencillo. Primero, cuenta los caracteres del original, con espacios, con ayuda del archivo. Segundo, compón una página de muestra con la especificación nueva y cuenta cuántos caracteres caben en una página llena. Tercero, divide y añade margen para comienzos de capítulo, párrafos cortos y preliminares.

Ejemplo con datos inventados: el libro de Nicolás tiene unos 380.000 caracteres. En una muestra con formato de 17 por 24 centímetros, cuerpo de 18 puntos e interlineado de 25, caben unos 850 caracteres por página ya descontando el espacio de párrafos. La división da unas 447 páginas de texto. Con preliminares, inicios de relato y páginas en blanco, la estimación puede rondar 470. La muestra real manda: esta cifra es un cálculo de planificación, no una promesa.

El peso se calcula como en la clase de sostenibilidad: con 472 páginas son 236 hojas; cada una mide 0,17 × 0,24 metros, es decir, 0,0408 metros cuadrados; con 90 gramos, el interior pesa unos 866 gramos, más cubierta. Para una persona mayor es mucho. De ahí dos salidas: dividir en dos volúmenes de unas 236 páginas, o reducir el gramaje si la opacidad lo permite.

Decisión y consecuencia: dos volúmenes duplican cubiertas y encuadernación, pero permiten sostener el libro. La tirada será probablemente pequeña, así que la impresión digital o bajo demanda suele encajar, y las opciones de papel y encuadernación de cada servicio cambian: no se consultaron, revísalas y anota la fecha.

### Lo que no es texto corrido: notas, tablas, poesía y adornos

El cuerpo principal es la parte fácil. Los problemas aparecen en lo demás, y conviene inventariarlo antes de estimar nada.

Las notas al pie suelen componerse en una letra menor. En una edición ampliada eso anula el propósito: quien no puede leer el texto pequeño no leerá la nota. La solución es componerlas en un cuerpo cercano al del texto y decidir su posición. Al pie mantienen la cercanía, pero con letra grande una nota larga puede ocupar media página y partirse. Al final del capítulo no estorban, pero obligan a ir y volver en un libro pesado. Elige según cuánto importe cada nota para entender el texto, y señala las llamadas con un tamaño que se vea, no con un superíndice diminuto.

Las tablas sufren mucho. Cinco columnas que cabían en un cuerpo de 9 no caben a 18. Puedes reorganizarlas como listas, dividirlas, girarlas o reducir el contenido. Girar la página obliga a girar el libro, algo difícil con un volumen grueso o con una lupa fija. Convertir cada fila en un pequeño bloque con etiquetas repetidas suele leerse mejor, aunque ocupe más.

La poesía plantea un conflicto entre la intención del autor y la caja ampliada. Un verso largo que se parte puede parecer dos versos. La convención habitual es sangrar la continuación para que se vea que pertenece a la línea anterior, y explicarlo en una nota inicial. Antes de decidirlo, consulta al autor: un espacio o un corte pueden tener valor de sentido.

Los adornos tipográficos, las capitulares con florituras, los títulos en versalitas finas y los números de página diminutos también se revisan. Si algo existe para orientar, debe verse; si solo decora, puede simplificarse.

### Dificultades que no son de la vista

La letra grande ayuda a veces a personas sin baja visión, pero no la confundas con una solución para todo. Algunas personas tienen dificultades específicas de lectura, como la dislexia; la investigación sobre qué familias o ajustes les ayudan no es concluyente, y lo prudente es ofrecer aire, líneas cómodas, buena estructura y, cuando se pueda, versiones en audio o digitales que cada persona ajuste. No anuncies una familia como remedio sin evidencia.

Las dificultades motoras o de fuerza afectan la manipulación. Para ellas pesan la apertura plana, el peso, el formato y el grosor. Un libro que se cierra solo obliga a sujetarlo con las dos manos. Las dificultades cognitivas pueden pedir frases claras y organización visible, pero adaptar el lenguaje es una tarea de redacción distinta, con su propio oficio y sus propias personas lectoras de prueba; no la improvises al cambiar el cuerpo de la letra.

### Planificar costo, plazo y disponibilidad

Una edición accesible cuesta trabajo aunque su tirada sea pequeña. Los conceptos habituales son recomposición, revisión de pruebas, descripciones, derechos, impresión, encuadernación, envío y, en braille, transcripción y revisión especializada. No uses cifras de otros proyectos: pide cotizaciones comparables, como aprendiste en Cotización y trato con imprentas.

Ordena el calendario con dependencias. Primero los derechos, porque sin ellos no hay nada que hacer. Luego el archivo estructurado, del que dependen la muestra y la transcripción. La prueba con lectores requiere encontrar a personas y darles tiempo. La producción en braille tiene sus propios plazos, que fija quien la hace. Si la petición tiene fecha, como el alumno que debe comentar el relato en clase, dilo desde el primer mensaje y pregunta qué se puede entregar a tiempo, aunque sea una solución provisional autorizada.

Sobre disponibilidad, decide cómo se conseguirá la edición dentro de un año. Guarda el archivo maestro, la especificación aprobada y los contactos. Si la edición se imprime a demanda, comprueba que el servicio admite el cuerpo de papel, el formato y el número de páginas que necesitas; esas condiciones cambian, no se consultaron para esta clase, y conviene revisarlas y anotar la fecha. Una edición accesible que desaparece tras la primera tirada obliga a la siguiente persona a empezar de nuevo.

### Braille: otro sistema, no una ampliación

El braille es un sistema de lectura táctil basado en una celda de seis puntos en relieve, dispuestos en dos columnas de tres. Cada combinación representa letras, signos, números o abreviaturas. No es una fuente tipográfica que puedas elegir en el programa de maquetación: el texto debe transcribirse según las reglas del braille de la lengua.

Existen grados. El braille integral transcribe letra por letra; el estenográfico o contraído usa abreviaturas para ahorrar espacio y acelerar la lectura, con reglas propias de cada lengua. La conveniencia depende del público: una persona que empieza puede necesitar integral. En español, la Comisión Braille Española y la ONCE son referentes de normas y servicios; en otros países habrá organismos equivalentes. Verifica qué se usa en tu país.

La transcripción requiere especialistas porque intervienen decisiones que un programa automático no resuelve bien: cómo marcar cursivas, cómo tratar notas, tablas, poesía y saltos; cómo numerar; dónde dividir los volúmenes. Los traductores automáticos ayudan, pero el resultado necesita revisión por alguien que lea braille. Contraejemplo: convertir el PDF y enviarlo a imprimir en relieve sin revisión produce errores que el autor, que no lee braille, no verá.

El braille ocupa más que la tinta impresa: una página contiene bastante menos texto y el papel es más grueso, así que un libro habitual se vuelve varios volúmenes. No calcules tú la cifra: pide a quien transcribe una estimación con tu archivo. La producción suele hacerse con impresoras de relieve o con otras técnicas, y la encuadernación debe permitir apertura plana y no aplastar los puntos.

### Libros táctiles e ilustraciones

En los libros infantiles o educativos, las imágenes pueden volverse táctiles con relieves, texturas o piezas. Traducir una imagen al tacto no es copiarla en relieve: el dedo percibe de forma secuencial y con menos resolución, así que hay que simplificar, separar elementos y explicar. Una ilustración con diez objetos solapados no se entiende tocándola. Suele diseñarse con especialistas y probarse con niños y niñas ciegos, o con personas que conozcan su manera de explorar. Además, las piezas sueltas requieren cuidado de seguridad en libros para menores, y las normas de juguetes y productos infantiles pueden aplicar; depende de la ley aplicable.

Para imágenes en ediciones de letra grande, amplía, limpia el fondo y añade una descripción en texto. Las descripciones deben decir lo que importa para el sentido, no todo lo visible.

### El archivo estructurado como punto de partida

Un original en el que los títulos son estilos de título, las listas son listas, las notas están enlazadas, el idioma está indicado y cada imagen tiene descripción se convierte con menos trabajo en EPUB, en letra grande y en braille. Es la misma lógica de la clase Jerarquías y estilos de párrafo. Un documento donde los títulos se hicieron aumentando la letra a mano obliga a reconstruirlo todo.

Guarda ese archivo maestro junto a una nota: qué estilos usa, qué descripciones faltan y qué convenciones especiales hay (voces, acotaciones, poesía). Será lo que entregues al transcriptor.

### Derechos y excepciones

Producir una versión accesible implica reproducir y distribuir una obra, así que hay que mirar derechos. Muchas leyes incluyen excepciones para personas con discapacidad visual, y el Tratado de Marrakech, administrado por la Organización Mundial de la Propiedad Intelectual, facilita el intercambio de ejemplares en formato accesible en los países que lo aplican. Las excepciones suelen tener condiciones sobre quién puede producir, para quién y sin ánimo de lucro, y no son iguales en todas partes. No es asesoría legal: consulta la ley aplicable y el contrato del autor.

Si la editorial quiere vender una edición en letra grande en el mercado, normalmente es una edición comercial con sus derechos pactados, no un uso de excepción. Pregunta quién tiene esos derechos: el autor, la editorial original o una tercera.

![Secuencia de seis pasos para planificar una edición accesible, desde conocer a las personas lectoras hasta difundirla](../../../assets/diagramas/clases/26-23-2.svg)

El recorrido coloca los derechos antes del diseño porque un permiso denegado invalida todo el trabajo posterior. La figura es lineal, pero la práctica vuelve atrás: tras una prueba con lectores es normal cambiar la especificación y recalcular páginas.

### Trabajar con organizaciones especializadas

Las entidades que atienden a personas con discapacidad visual, las bibliotecas accesibles y los transcriptores aportan normas, experiencia y lectores. Contáctalos con un propósito claro: qué obra, qué público, qué plazo, qué presupuesto y qué derechos tienes. No les pidas trabajo gratuito sin decirlo, y respeta sus tiempos. Pregunta también por vías de distribución: muchas personas acceden por bibliotecas especializadas más que por librerías.

### Probar con personas lectoras

La prueba es pequeña y concreta: unas pocas páginas impresas en tamaño y papel finales, leídas en condiciones normales por personas del público. Pregunta qué cuesta, qué se pierde, cómo sostienen el libro y si encuentran el inicio del capítulo. Observa sin corregir. Agradece, no publiques datos personales ni fotos sin consentimiento, y explica qué cambiarás. Si solo pruebas con personas cercanas a ti que ven bien, no has probado.

### Leer las pruebas de una edición ampliada

Recomponer un libro significa que vuelve a haber pruebas, con sus errores propios. Un texto corregido hace años puede recuperar problemas al cambiar de caja. Revisa líneas que terminan en una sola palabra corta, páginas que empiezan con la última línea de un párrafo, títulos que quedan solos al pie, versos partidos sin sangría, llamadas de nota que no coinciden y referencias a páginas del original que ya no sirven. Un índice que apunta a la numeración antigua es un fallo grave: hay que regenerarlo.

Decide también qué pasa con la correspondencia entre ediciones. En un club de lectura o en un aula, quien usa la edición ampliada necesita seguir a quien cita «la página 34» de la original. Una solución es indicar en el margen o entre corchetes, con un tamaño visible y discreto, dónde empieza cada página del original, y explicarlo al principio. Otra es citar por capítulo y párrafo. Ninguna es obligatoria, pero alguien tiene que pensarlo antes de imprimir.

Compara el texto de la edición nueva con el archivo maestro, sin confiar en la vista: la función de comparar documentos de tu programa detecta frases perdidas al reflujar. Y si la prueba del impresor cambia márgenes o escala, mídela con regla, porque una impresión reducida al noventa y tantos por ciento puede pasar desapercibida y restar justo lo que habías ganado.

### Cómo se cuenta la edición

En el catálogo y en la cubierta, di lo que es: «edición en letra grande, cuerpo 18, dos volúmenes». Quien compra o pide prestado debe poder saber si le sirve. Evita términos que infantilicen o que presenten la accesibilidad como gesto heroico.

## Ejemplo guiado

Caso ficticio: la edición ampliada de los relatos de Nicolás Pardo.

### Paso 1: entender el público

La lectora y dos personas de su club usan lupa y prefieren papel. La profesora necesita braille para un solo relato. Son dos proyectos distintos, y el braille no se resuelve con la letra grande.

### Paso 2: derechos

El contrato de Nicolás, inventado, le reserva las ediciones en otros formatos. Confirma que puede encargar la versión y pregunta a un asesor sobre la excepción para el braille escolar.

### Paso 3: antes

La primera idea de Nicolás era: «Ampliamos el PDF al 140 % y lo imprimimos en A4». Ampliar escala todo: la línea queda larguísima, los márgenes cambian sin criterio, el texto sigue justificado y el peso de la hoja A4 es incómodo. Además, el PDF escalado no deja ajustar el interlineado.

### Paso 4: después

La especificación nueva, ficticia:

- Formato 17 por 24 centímetros.
- Familia sin serifa abierta, cuerpo 18 puntos, interlineado 25.
- Alineación a la izquierda, sin partición de palabras, línea de unos 43 caracteres.
- Márgenes: interior 22 milímetros, exterior 18, superior 18, inferior 22.
- Negro puro sobre papel mate opaco de tono ligeramente ahuesado.
- Cursiva de voces reemplazada por comillas, con nota al inicio.
- Dos volúmenes de unas 236 páginas, encuadernación que abra bien.
- Estimación de unos 866 gramos de papel interior para el conjunto, 433 por volumen.

### Paso 5: prueba

Imprime ocho páginas. La lectora dice que se pierde al volver de línea. Nicolás aumenta el interlineado a 27 y recalcula: caben unos 800 caracteres, las páginas suben a unas 500. Acepta el coste porque la prueba lo pide, y anota la razón.

### Paso 6: braille

Para el relato de la profesora, Nicolás contacta con una entidad local, envía el archivo estructurado, explica el plazo escolar y pide estimación y revisión por una persona lectora de braille. No intenta convertirlo por su cuenta.

### Segundo caso: una guía con notas y una tabla

Caso ficticio. Una asociación vecinal quiere en letra grande una guía de 40 páginas sobre los trámites del mercado del barrio. Tiene notas al pie, una tabla de horarios de seis columnas y avisos en rojo.

El primer intento aumenta todo el documento a 18 puntos. La tabla se sale de la página, las notas quedan a 14 y los avisos rojos, sobre un fondo rosado, casi no se distinguen. Una persona del grupo de prueba lee el horario equivocado porque las columnas se desalinearon.

La segunda versión cambia la estructura, no solo el tamaño. Cada día de la semana es un bloque con su título y, debajo, «Apertura», «Cierre» y «Puesto de atención» en líneas separadas. Las notas pasan al texto entre paréntesis cuando son breves y a un apartado al final cuando son largas. Los avisos llevan la palabra «Aviso», un recuadro grueso y texto negro, de modo que no dependen del color. La guía crece de 40 a unas 90 páginas y pasa a un anillado que abre plano.

La lección es doble. El contenido difícil se rediseña, no se amplía. Y la persona que falló al leer el horario aportó la información más valiosa: un error de lectura en la prueba es un defecto del diseño, no de quien lee.

## Práctica

Taller de dos a tres horas.

Materiales: un texto propio de al menos 2.000 palabras (o uno de dominio público), un programa de texto o maquetación, impresora, regla y, si puedes, una persona dispuesta a probar.

1. (20 minutos) Define el público y escribe qué necesita.
2. (25 minutos) Elige dos especificaciones y compón una página de muestra de cada una.
3. (20 minutos) Imprime y léelas con luz normal y con gafas empañadas como aproximación muy limitada; no sustituye a una persona con baja visión.
4. (30 minutos) Estima caracteres, páginas, peso y número de volúmenes.
5. (30 minutos) Ajusta a partir de la prueba y anota el cambio.
6. (20 minutos) Redacta un correo a una entidad especializada con obra, público, plazo y preguntas, sin enviarlo hasta revisar derechos.

Entregables: `edicion-letra-grande.md`, `muestra-letra-grande.pdf` y `contacto-braille.md`.

## Ejercicios

### Ejercicio 1: identificar el camino

Para cada caso elige la vía y justifica: persona con baja visión que lee novelas; niña ciega que aprende a leer; persona ciega adulta que no sabe braille.

Criterio de aceptación: tres respuestas distintas y razonadas. Pista: la tercera probablemente prefiera audio o lector de pantalla, pero se pregunta.

### Ejercicio 2: estimar páginas

Original de 250.000 caracteres y muestra de 900 por página. Criterio de aceptación: unas 278 páginas de texto más margen declarado para inicios y preliminares.

### Ejercicio 3: corregir una especificación

«Cuerpo 18, justificado, gris 60 %, papel brillante, cursiva para los pensamientos». Criterio de aceptación: señala cuatro problemas y propone cambios. Solución: justificación abre huecos, gris baja contraste, brillo deslumbra, cursiva larga cansa.

### Ejercicio 4: descripción de imagen

Describe una ilustración ficticia de un puerto al amanecer en dos frases para un relato. Criterio de aceptación: dice lo que sirve al sentido, sin adornos. Ejemplo: «Un barco pequeño espera en el muelle vacío. Un hombre mayor mira hacia el agua con las manos en los bolsillos».

### Ejercicio 5: derechos

Escribe tres preguntas para saber si puedes producir una edición accesible. Criterio de aceptación: cubren titular, excepción y finalidad. Pista: distingue venta comercial de uso para una persona concreta.

### Ejercicio 6: volúmenes

Si un interior de 472 páginas y 90 gramos pesa unos 866 gramos, propone dos soluciones para reducir el peso por unidad. Criterio de aceptación: dos opciones con su contrapartida.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Escalar el PDF | Se cree que ampliar es adaptar | Recomponer con especificación propia |
| Elegir solo por puntos | Se ignora la altura de la x | Aprobar con muestra impresa |
| Papel brillante | Se busca apariencia | Elegir mate opaco y probar |
| Libro inmanejable | No se estimaron páginas | Dividir en volúmenes |
| Braille automático sin revisión | Se confía en el programa | Trabajar con transcriptor y lector |
| Descripción decorativa | Se describe todo lo visible | Escribir lo que aporta al sentido |
| Ignorar derechos | Se supone que accesibilidad autoriza todo | Revisar ley y contrato |

El más grave es producir braille sin revisión de una persona que lo lea, porque el error queda oculto para quien decide. Muy cerca está el de escalar el PDF, que da apariencia de accesibilidad sin darla.

## Autoevaluación

1. ¿Por qué no basta el número de puntos para definir la letra grande?

<details><summary>Respuesta</summary>

Porque familias distintas tienen alturas de x distintas; se percibe la altura real de la minúscula y el conjunto de la página.

</details>

2. ¿Por qué suele preferirse la alineación a la izquierda?

<details><summary>Respuesta</summary>

Mantiene constante el espacio entre palabras y evita huecos, que se agravan con letra grande.

</details>

3. ¿Por qué se estiman las páginas antes de diseñar en firme?

<details><summary>Respuesta</summary>

Porque la extensión cambia costo, peso, lomo y número de volúmenes.

</details>

4. ¿Qué diferencia braille integral de contraído?

<details><summary>Respuesta</summary>

El integral transcribe letra por letra; el contraído usa abreviaturas con reglas propias de cada lengua.

</details>

5. ¿Por qué el braille no es una fuente tipográfica?

<details><summary>Respuesta</summary>

Porque exige transcripción con reglas, decisiones de formato y revisión, y se percibe por el tacto.

</details>

6. ¿Qué consideración de derechos hay antes de vender una edición ampliada?

<details><summary>Respuesta</summary>

Quién tiene los derechos de ese formato; una venta comercial no suele apoyarse en la excepción para discapacidad. Depende de la ley aplicable.

</details>

7. ¿Por qué simplificar una ilustración táctil?

<details><summary>Respuesta</summary>

El tacto explora de forma secuencial y con menos resolución; los elementos solapados confunden.

</details>

8. ¿Qué hace que una prueba con lectores sea útil?

<details><summary>Respuesta</summary>

Participan personas del público, con muestra final, en condiciones reales, y se cambia algo según lo observado.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Baja visión | low vision | Visión reducida que no se corrige por completo con gafas comunes |
| Letra grande | large print | Edición con cuerpo, aire y contraste aumentados |
| Braille | braille | Sistema táctil de lectura y escritura basado en celdas de puntos |
| Celda braille | braille cell | Unidad de hasta seis puntos que forma un signo |
| Braille contraído | contracted braille | Variante con abreviaturas reglamentadas |
| Transcripción | transcription | Conversión de un texto a braille según sus normas |
| Gráfico táctil | tactile graphic | Imagen en relieve diseñada para explorarse con los dedos |
| Contraste | contrast | Diferencia de luminosidad entre texto y fondo |
| Descripción de imagen | image description | Texto que transmite lo relevante de una imagen |
| Formato accesible | accessible format | Versión que permite el acceso a personas con discapacidad |

## Evidencia y criterio de aceptación

El artefacto es `edicion-letra-grande.md` con su muestra impresa.

Lista de verificación:

- Define el público y la forma de lectura.
- Especifica familia, cuerpo, interlineado, alineación, márgenes, tinta y papel.
- Estima caracteres, páginas, peso y volúmenes con supuestos.
- Recoge al menos una observación de prueba y el cambio que produjo, o declara que no se hizo.
- Incluye preguntas de derechos y contactos para braille.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Solo sube el cuerpo, sin estimación ni razones |
| Suficiente | Especificación completa con estimación y muestra |
| Sólido | Prueba con personas lectoras, ajustes documentados y plan de derechos y distribución |

## Límites

Esta clase no enseña a transcribir braille ni a fabricar libros táctiles, y no sustituye las guías de las organizaciones especializadas. Las recomendaciones de tamaño y diseño varían entre países y entidades, y las normas de braille dependen de la lengua. Las condiciones de servicios de impresión, transcripción o distribución cambian; no se consultaron para esta versión, revísalas tú y anota la fecha.

Sobre derechos, todo depende de la ley aplicable y del contrato; no es asesoría legal. Sobre IA: las descripciones generadas automáticamente pueden inventar detalles o perder lo importante; revísalas y declara su uso. Ética: cuenta con las personas lectoras como expertas en su propia experiencia, y no recojas datos de salud más allá de lo necesario.

### Preguntas frecuentes

¿Basta con un archivo digital ampliable? A veces sí, y conviene ofrecerlo; pero quien prefiere papel necesita la edición impresa.

¿Puedo usar mi impresora de casa para una persona concreta? Para pruebas sí. Para distribuir, revisa derechos y calidad de encuadernación.

## Fuentes

- Organización Mundial de la Propiedad Intelectual, Tratado de Marrakech para facilitar el acceso a las obras publicadas a las personas ciegas, con discapacidad visual o con otras dificultades para acceder al texto impreso (2013): respalda la existencia de excepciones e intercambio de formatos accesibles. (oficial; verificada: https://www.wipo.int/en/web/treaties/ip/marrakesh/index; consultada el 2026-12-25).
- Comisión Braille Española (ONCE), documentos técnicos sobre signografía braille: respalda la referencia a normas de braille en español. (verificada: https://www.once.es/servicios-sociales/braille/comision-braille-espanola; consultada el 2026-12-25).
- Braille Authority of North America y sus códigos: respalda que las reglas de braille dependen de la lengua y la región. (ficha confirmada: https://www.brailleauthority.org/; consultada el 2026-12-25; contenido no consultado; la página confirma el organismo y sus códigos).
- Royal National Institute of Blind People (RNIB), guías sobre impresión clara y letra grande: respalda criterios de tamaño y contraste. (verificada: https://media.rnib.org.uk/documents/Complete_Product_Design_Guide.pdf , https://www.rnib.org.uk/living-with-sight-loss/independent-living/leisure/reading-and-books/large-and-giant-print/; consultada el 2026-12-25).
- American Printing House for the Blind, pautas para materiales en letra grande y gráficos táctiles: respalda los criterios de diseño accesible. (ficha confirmada: https://www.aph.org/resources/large-print-guidelines/; consultada el 2026-12-25; contenido no consultado; la página confirma las pautas de letra grande; los gráficos táctiles no se comprobaron).
- Braille Institute, familia Atkinson Hyperlegible: respalda la existencia de una familia diseñada para baja visión. (verificada: https://www.brailleinstitute.org/freefont/; consultada el 2026-12-25).

## Conexiones y siguiente paso

Esta clase se apoya en Legibilidad y lectura continua; en Retícula, mancha y márgenes; en Jerarquías y estilos de párrafo; en Papel: tipos, gramaje y volumen; y en Sostenibilidad: papel, tintas y logística, cuyo cálculo de peso has reutilizado. La parte sobre publicación digital, EPUB y accesibilidad continúa el tema con formatos que permiten ampliar y escuchar.

La siguiente clase, Proyecto: especificación técnica para imprenta, reúne el bloque entero. Allí entregarás un documento que una imprenta pueda cotizar. Puedes incluir en él una variante accesible, como una especificación paralela en letra grande, y comprobar que el plan de accesibilidad no quedó en una buena intención.

---

<div align="center">

**[← Clase 26.22](../../26/22/README.md) · [📘 Bloque 26](../../../partes/26-tipografia-diseno-y-produccion-fisica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.24 →](../../26/24/README.md)**

[⏮ Bloque 25](../../../partes/25-software-y-produccion-editorial.md) · [Bloque 27 ⏭](../../../partes/27-digital-publishing-epub-y-accesibilidad.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
