<div align="center">

# 📗 Clase 31.11 — Escrituras CJK

**Bloque 31 · Localización, traducción e internacionalización · clase 11 de 20**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 31.10](../../31/10/README.md) · [📘 Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 31.12 →](../../31/12/README.md)**

[⏮ Bloque 30](../../../partes/30-bibliotecologia-catalogacion-y-preservacion.md) · [Bloque 32 ⏭](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md)

</div>

---

**Roles que más usan esta parte:** [Traductor/a literario](../../../roles/traductor-literario.md) · [Gerente de derechos y licencias](../../../roles/gerente-derechos-licencias.md) · [Asesor/a de propiedad intelectual](../../../roles/asesor-propiedad-intelectual.md)

## Antes de empezar

De Tipografía multilingüe y codificación Unicode traes tres ideas que aquí son imprescindibles: un carácter es una unidad abstracta con un código, un glifo es el dibujo con que se muestra, y una fuente contiene un conjunto limitado de glifos. De Escrituras de derecha a izquierda (RTL) traes otra: la dirección de la escritura cambia el libro entero, no solo la línea. Y de la parte de tipografía y producción traes la costumbre de revisar una prueba impresa antes de dar nada por bueno.

El caso conductor es el de Elena Cortés, personaje inventado. Elena edita un libro ilustrado sobre huertos escolares y ha licenciado sus derechos para tres ediciones: una en chino para lectores de China continental, una en japonés y una en coreano. La traductora de cada idioma le entrega el texto. Elena abre la maqueta en español, pega el texto japonés en la caja donde estaba el párrafo original y ve algo que parece razonable. Envía el PDF a la editorial japonesa. La respuesta es breve y amable: hay líneas que comienzan con un punto, la letra de algunos caracteres tiene una forma que allí se percibe como china y el libro debería leerse de derecha a izquierda.

Elena no cometió errores de traducción. Cometió el error de creer que maquetar es llenar cajas con texto. Cada una de las tres escrituras trae su propia lógica, y esa lógica no se ve si no lees el idioma.

Vas a producir un archivo `ficha-cjk.md`: la ficha técnica de los requisitos de maquetación de uno de estos idiomas, con fuentes, dirección, saltos de línea y la lista de comprobaciones que pedirías a una persona lectora. No necesitas saber chino, japonés ni coreano. Necesitas saber qué preguntar y qué verificar.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Distinguir las escrituras del chino, el japonés y el coreano y explicar por qué no se maquetan igual.
2. Explicar por qué un mismo código puede necesitar un dibujo distinto según el idioma declarado.
3. Decidir entre escritura horizontal y vertical y deducir sus efectos sobre el orden de páginas.
4. Describir las reglas básicas de salto de línea y detectar infracciones visibles en una prueba.
5. Evaluar una fuente según cobertura, formas regionales, licencia y peso de archivo.
6. Redactar una ficha técnica que permita a una maquetadora ejecutar el trabajo y a una lectora revisarlo.

## Por qué importa

Un lector de japonés que encuentra un punto al principio de una línea reacciona como reaccionarías tú ante una coma al principio de un renglón. No es un detalle estético: comunica que el libro no se cuidó, y esa impresión contamina todo lo demás, incluida la traducción. El daño puede ser mayor que el de una errata, porque se repite en cada página.

Hay además riesgos materiales. Una fuente sin cobertura suficiente produce cuadros vacíos en nombres propios. Un PDF con fuentes CJK incrustadas por completo pesa mucho y puede exceder los límites de una plataforma. Un libro impreso encuadernado por el lado equivocado no se arregla después del tiraje.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Repertorio amplio | Miles de caracteres en uso | Una fuente corriente no los cubre |
| Formas regionales | Un mismo código admite dibujos distintos | El lector percibe el idioma equivocado |
| Sin espacios entre palabras | El corte de línea se decide por reglas | Puntos o paréntesis mal colocados |
| Escritura vertical | Columnas de derecha a izquierda | Cambia la encuadernación y el orden |
| Ruby | Anotación pequeña junto al texto | Pide interlínea y revisión propia |

## La idea, paso a paso

### Tres idiomas, no uno

La sigla CJK reúne chino, japonés y coreano porque comparten un problema técnico: necesitan muchos más signos que un alfabeto latino y ocupan, en general, un cuadrado de tamaño uniforme. Pero son idiomas distintos, con escrituras distintas y públicos distintos. Tratar «lo asiático» como un solo bloque es el primer error, y conviene desmontarlo antes de hablar de fuentes.

El **chino** escrito usa caracteres llamados han, que representan sobre todo sílabas con significado. Existen dos grandes conjuntos de formas: el simplificado, habitual en China continental y en Singapur, y el tradicional, habitual en Taiwán, Hong Kong y en muchas comunidades fuera de China. No son dos tipografías. Son dos repertorios con diferencias de forma y, a veces, de correspondencia: varios caracteres tradicionales pueden haberse fundido en uno solo simplificado, de modo que convertir automáticamente en una u otra dirección puede producir errores. Además, cambian palabras y usos entre regiones, igual que el español cambia entre países.

El **japonés** combina tres sistemas en la misma línea: kanji, de origen chino, y dos silabarios, hiragana y katakana. A eso se suman letras latinas y cifras, muy frecuentes. Los kanji llevan el peso léxico, el hiragana expresa terminaciones y partículas, y el katakana suele servir para préstamos, nombres extranjeros y énfasis. Una línea japonesa es, por tanto, una mezcla de densidades visuales, y esa mezcla es parte de la lectura.

El **coreano** usa hangul, un alfabeto cuyas letras se agrupan en bloques que corresponden a sílabas. Visualmente cada bloque ocupa un cuadrado, por lo que a simple vista se parece a los otros dos. Pero por dentro funciona como un alfabeto y, a diferencia del chino y del japonés, separa las palabras con espacios.

![Comparación en tres columnas entre chino, japonés y coreano: qué signos usa cada uno, cómo separa palabras y qué cuidado pide al maquetar](../../../assets/diagramas/clases/31-11-1.svg)

La figura resume lo que debes recordar antes de abrir un programa de maquetación: hay tres preguntas distintas. La tabla de signos, la separación de palabras y el cuidado particular cambian de un idioma a otro. La comparación simplifica a propósito. No recoge que en textos chinos y japoneses aparecen palabras latinas con espacios, ni que el coreano puede incluir de vez en cuando caracteres han, por ejemplo en textos académicos o nombres.

### El problema del mismo código y otro dibujo

Unicode, al codificar los caracteres han, reunió en un solo código muchos caracteres que comparten origen y significado aunque sus formas difieran ligeramente entre países. Esta decisión se conoce como **unificación han**. La consecuencia práctica es importante: el número que está guardado en tu archivo no siempre dice qué dibujo debe verse. Lo dice, sumado a ese número, el **idioma declarado** y la **fuente elegida**.

Piénsalo con una analogía modesta. Una letra «a» escrita a mano por dos personas se reconoce como la misma letra y, sin embargo, sus trazos varían. En los caracteres han la variación es más fina y más sistemática: la posición de un punto, la dirección de un trazo, la forma de un radical. Un lector nativo la percibe de inmediato y puede leerla como un texto en otro idioma o como un texto descuidado.

El mecanismo para resolverlo tiene dos piezas. La primera es etiquetar el idioma del texto con precisión. Las etiquetas de idioma siguen la recomendación conocida como BCP 47, formada en la actualidad por dos documentos de la serie RFC. En ellas puedes distinguir, por ejemplo, `zh-Hans` (chino en escritura simplificada), `zh-Hant` (chino en escritura tradicional), `ja` (japonés) y `ko` (coreano). En una maqueta de HTML o EPUB esa etiqueta va en el atributo `lang`; en un programa de autoedición suele elegirse el idioma como propiedad del estilo de carácter o de párrafo. La segunda pieza es usar una fuente diseñada para esa región, no una fuente «CJK» genérica que se haya dibujado pensando en otro país.

Contraejemplo: alguien pega el texto japonés en una caja cuyo estilo está configurado como «chino (simplificado)» y con una fuente china. Todo se ve, no hay cuadros vacíos, y sin embargo varios caracteres salen con forma china. La prueba de que un texto «se ve» no demuestra que se vea bien. Este fallo es silencioso para quien no lee el idioma, y por eso es el más peligroso.

### Cuántos signos y cuánto pesa

Una fuente latina suele tener unos cientos de glifos. Una fuente CJK completa tiene muchos miles. No hace falta memorizar cifras; basta con entender las consecuencias.

La primera es la **cobertura**. Ninguna fuente contiene todo lo que Unicode codifica, y los nombres propios y términos especializados son el lugar donde fallan las fuentes incompletas. Debes probar la fuente con el texto real del libro, no con una muestra de la propia fundición.

La segunda es el **peso**. Incrustar una fuente CJK entera en un PDF o en un EPUB engorda el archivo. La solución habitual es **subconjuntar**, es decir, incluir solo los glifos que el libro usa. Es razonable, pero trae un riesgo: si alguien corrige el texto después y añade un carácter que no estaba, el glifo faltará. Cada corrección exige volver a generar el subconjunto y revisar. También debes comprobar que la **licencia** de la fuente permite la incrustación y el subconjunto, porque las condiciones varían.

La tercera es la **selección de pesos**. Las familias CJK suelen ofrecer menos variantes que las latinas, y muchas no tienen cursiva. En general la cursiva no es un recurso de énfasis en estas escrituras; se usan otros medios, como un cambio de grosor, de familia o puntos de énfasis junto a los caracteres. Si tu original usa cursiva para títulos de obras o para pensamientos, hay que decidir con la traductora cómo se expresará, porque inclinar artificialmente los caracteres produce formas deformadas.

Como ejemplos de familias amplias, existen las Noto CJK de Google y las Source Han de Adobe, distribuidas con licencias abiertas. Verifica siempre la licencia y la versión en la fuente oficial antes de incluirlas en un libro comercial.

### Horizontal y vertical

El chino, el japonés y el coreano pueden escribirse en horizontal, de izquierda a derecha, o en vertical. En la escritura vertical los caracteres se leen de arriba abajo y las columnas avanzan de derecha a izquierda. Cuál se use depende del país, del género y de la tradición.

El documento de requisitos de composición china publicado por el W3C señala que las publicaciones de Taiwán y Hong Kong suelen usar la vertical, mientras que en China continental la mayoría son horizontales. Para el japonés, los requisitos del W3C indican que las novelas suelen componerse en vertical y que esa forma seguirá siendo importante. En coreano la composición horizontal domina en la edición actual, aunque la vertical existe.

La dirección arrastra la **encuadernación**. Un libro japonés compuesto en vertical suele encuadernarse por la derecha, y sus páginas avanzan de derecha a izquierda, como el libro árabe que viste en la clase anterior. Uno compuesto en horizontal suele encuadernarse por la izquierda. No son detalles que puedan decidirse al final: la disposición de cubierta, contracubierta, lomo, márgenes interiores e imposición en la imprenta dependen de ello.

En la composición vertical aparecen problemas que no existen en la horizontal. Las cifras y las siglas latinas pueden colocarse de tres maneras: en pie, girando cada letra; tumbadas, girando toda la secuencia un cuarto de vuelta; o, para grupos muy cortos, horizontales dentro de la columna, técnica que en japonés se llama **tate-chu-yoko**. Si tienes una fecha como «2026» en una columna, la elección cambia cómo se lee. Los paréntesis, las comillas y el guion largo también tienen formas específicas para vertical, y una fuente debe incluirlas.

![Cuatro cuadrantes que cruzan escritura horizontal o vertical con libro impreso o digital, con la consecuencia principal de cada combinación](../../../assets/diagramas/clases/31-11-3.svg)

La matriz te ayuda a anticipar consecuencias antes de elegir. Las combinaciones impresas tienen efectos que no se corrigen después; las digitales dependen del dispositivo y obligan a probar en lectores reales. La matriz no dice cuál es «mejor»: la decisión depende del público, del género y de lo que espera la editorial local.

En EPUB, el orden de avance de las páginas se declara en el paquete del libro y la dirección de la escritura se expresa en la hoja de estilo, con propiedades como `writing-mode`. No todos los lectores las respetan igual, así que la comprobación en dispositivos es obligatoria.

### Cortar líneas sin espacios

En español, la línea se rompe en un espacio o con un guion. En chino y japonés no hay espacios entre palabras, de modo que la línea puede romperse, en principio, entre casi cualquier par de caracteres. La restricción es otra: hay signos que **no pueden empezar** una línea y signos que **no pueden terminarla**.

El ejemplo más fácil: un punto, una coma o un paréntesis de cierre no deben quedar al comienzo de una línea; un paréntesis de apertura no debe quedar al final. En japonés este conjunto de reglas se conoce como **kinsoku**, y los requisitos del W3C dedican apartados separados a los caracteres que no pueden iniciar y a los que no pueden cerrar línea. También hay grupos que no conviene separar, como los puntos suspensivos o la raya doble: el documento de requisitos chinos indica que no se parten entre líneas.

El programa de maquetación resuelve el conflicto de distintas maneras. Puede empujar un carácter a la línea siguiente, comprimir ligeramente los espacios de la puntuación o dejar que un punto sobresalga del margen, recurso llamado puntuación colgante. Cada opción altera el aspecto del párrafo. No eliges entre «bien» y «mal», sino entre varios compromisos que la tradición editorial local acepta en distinto grado.

La base técnica de todo esto es un algoritmo publicado por el consorcio Unicode, el anexo estándar número 14, que define clases de caracteres y oportunidades de salto de línea y que puede adaptarse a cada idioma y estilo. No tienes que leerlo entero. Te sirve saber que existe una norma común, que los programas la aplican con ajustes propios y que esos ajustes son los que debes configurar y revisar.

En coreano la situación cambia porque sí hay espacios. El documento de requisitos de hangul del W3C describe que el final de línea puede decidirse por carácter o por palabra, y que se puede elegir para todo el documento o para un párrafo. Romper por palabra suele ser más legible en textos de lectura corrida, a costa de espacios más irregulares. En HTML la propiedad `word-break: keep-all` pide que no se partan las palabras coreanas; comprueba siempre el resultado.

Contraejemplo: activar la partición silábica del español en un texto coreano o dejar que un programa configurado en inglés corte líneas japonesas. El resultado puede ser legible a primera vista y romper normas en cada página.

### Puntuación de ancho completo

En estas escrituras, muchos signos de puntuación ocupan un cuadrado completo, como un carácter más: el punto japonés y chino es un pequeño círculo, las comas pueden tener formas propias y los paréntesis suelen ser de ancho completo. El documento de requisitos chinos apunta, además, que la posición de la puntuación dentro del cuadrado varía según la región: en Taiwán y Hong Kong suele centrarse, mientras que en China continental suele colocarse junto al texto que marca.

Las consecuencias son dos. No sustituyas la puntuación de la traductora por signos latinos para «uniformar», porque cambiarás la convención. Y no confíes en el programa para corregirlo: si el texto mezcla puntos de ancho completo y de medio ancho, el problema está en el archivo de origen y conviene resolverlo con quien tradujo.

Las comillas merecen atención. En China continental se usan comillas curvas en horizontal y corchetes angulares tipo esquina en vertical; en japonés los corchetes de esquina son los habituales para el diálogo. Que un signo exista en la fuente no significa que sea el adecuado para ese idioma.

### Ruby: la anotación junto a la palabra

**Ruby** es un texto pequeño colocado junto a otro para indicar su lectura o aclarar su sentido. En japonés se le llama furigana cuando muestra la pronunciación de un kanji. Los requisitos del W3C le dedican una sección entera, lo que da idea de su importancia: se decide a qué caracteres se asocia, qué tamaño tiene, a qué lado va y qué ocurre si la anotación es más larga que la base.

En un libro infantil japonés, muchas palabras pueden llevar furigana porque el lector aún no conoce los caracteres. Elena, con su libro de huertos escolares, debe preguntar a la editorial japonesa para qué edad se destina, porque de ello depende cuánto ruby hace falta. Esa decisión afecta la interlínea: si las anotaciones no caben, las líneas se ven apretadas o irregulares.

En HTML existe el elemento `ruby` con sus componentes para asociar anotación y base. En autoedición, las funciones para ruby dependen del programa y de la configuración. No las improvises con texto superpuesto a mano: se desplaza en cuanto cambia una línea.

### Cifras, letras latinas y espaciado

Las obras CJK incluyen con frecuencia palabras latinas, marcas, unidades y cifras. Cada salto entre escrituras necesita un pequeño margen para no verse pegado, y las tradiciones difieren sobre cuánto. Los programas suelen añadirlo de forma automática con ajustes de composición, pero conviene probarlos con el texto real.

También importa el tamaño óptico. Un carácter han con muchos trazos a tamaño muy pequeño se convierte en una mancha, especialmente en papel absorbente. El cuerpo, la interlínea y el papel deben probarse juntos; una maqueta que funciona en pantalla puede fallar impresa. En pies de foto y notas, donde se suele reducir el cuerpo, comprueba los caracteres más densos.

### Índices, orden y búsqueda

El problema no termina en la página corrida. Un libro de no ficción suele tener índice, y ordenar un índice en estas escrituras no es ordenar letras. En japonés es habitual ordenar por la lectura, es decir, por cómo se pronuncia el término, no por la forma escrita del kanji; de ahí que el índice necesite que alguien aporte la lectura de cada entrada. En chino existen varios criterios, como el orden por la romanización pinyin o por número de trazos, y cada mercado tiene preferencias. En coreano se sigue el orden de las letras del hangul.

La consecuencia práctica es clara: no puedes generar el índice de la edición traducida ordenando la columna en una hoja de cálculo y confiar en el resultado. Pide a la traductora el criterio y, si hace falta, una columna con la lectura de cada término. Si el original tiene un índice alfabético en español, su estructura no se conserva: las entradas cambian de lugar, algunas se funden y otras se separan. Presupuesta ese trabajo como indización, no como copia.

La búsqueda en digital plantea algo parecido. Si el texto está codificado correctamente, el lector puede buscar; si una palabra se convirtió en imagen para esquivar un problema de fuente, desaparece de la búsqueda y de la lectura en voz alta.

### De la ficha al trabajo

Todo lo anterior se convierte en un orden de decisiones que puedes seguir.

![Secuencia de cinco pasos para definir una maqueta CJK: fijar idioma y variante, dirección, fuente, reglas de corte y prueba con lectora nativa](../../../assets/diagramas/clases/31-11-2.svg)

El flujo pone primero lo que condiciona lo demás: no puedes elegir fuente sin saber la región, ni configurar cortes sin saber la dirección y el idioma. Termina en una revisión con quien lee el idioma, porque ninguna de las comprobaciones anteriores sustituye ese juicio. El flujo no es rígido: una prueba temprana puede devolverte al paso de la fuente.

### Lo que puedes verificar sin leer el idioma

No leer chino o japonés no te deja sin recursos. Puedes comprobar que no aparezcan cuadros vacíos ni signos de sustitución; que ningún signo de puntuación quede al inicio de línea; que los números coincidan con el original; que las etiquetas de idioma estén declaradas; que la fuente usada sea la indicada y que esté incrustada; que la paginación avance en el sentido decidido; que las cubiertas, el lomo y la numeración correspondan a esa dirección; y que el número de líneas por página no varíe sin motivo.

Lo que no puedes comprobar es el sentido, la naturalidad, las formas regionales finas ni si las anotaciones son correctas. Para eso se necesita una persona competente en ese idioma y esa región, con tiempo presupuestado para revisar la prueba maquetada, no solo el texto en un documento.

### Trabajar con la editorial local y con la imprenta

Cuando la edición la publica una editorial local, esta suele tener criterios propios de composición. Pide su guía de estilo antes de maquetar y respeta sus decisiones aunque te sorprendan. Cuando maquetas tú para vender en ese mercado, contrata una revisión tipográfica de alguien que conozca la tradición.

Con la imprenta hablas de encuadernación por la derecha si procede, de imposición y de papel. Un archivo correcto puede imprimirse mal si la imprenta supone que el libro se abre como los demás. Escríbelo en la orden de producción y pide una prueba encuadernada o, al menos, un plegado de muestra.

## Ejemplo guiado

### Caso 1: la línea japonesa con un punto al inicio

Elena recibe la observación y revisa su PDF. El texto es ficticio y dice, en su traducción española de partida: «Los niños plantan las semillas y apuntan la fecha.» En la maqueta, la línea se ha cortado justo antes del punto, que aparece solo al comienzo de la línea siguiente.

Paso 1: diagnosticar. Abre el estilo de párrafo y comprueba el idioma. Está definido como «español», heredado de la plantilla original. El programa aplica reglas de salto pensadas para español y, al no haber espacios, deja que el punto baje.

Paso 2: corregir la causa. Define el idioma del estilo como japonés, activa el conjunto de prohibiciones de inicio y final de línea que ofrece el programa y aplica la fuente japonesa elegida. No inserta saltos manuales para «arreglar» las líneas malas, porque se descolocarían con cualquier corrección.

Paso 3: comprobar. Recorre las páginas buscando líneas que empiecen por punto, coma o paréntesis de cierre, y líneas que terminen con paréntesis de apertura. Anota las que queden y pide a la editorial su criterio: empujar el carácter anterior, comprimir o dejar colgar.

Antes: idioma heredado, fuente latina con reemplazo automático, puntos al inicio de línea. Después: idioma japonés declarado, fuente regional incrustada, sin signos prohibidos al inicio. Queda por confirmar el ruby, que solo la editorial puede decidir.

### Caso 2: tres ediciones, tres fichas

Elena escribe una ficha por idioma. Para el chino de China continental: idioma `zh-Hans`, composición horizontal, encuadernación por la izquierda, fuente de la familia para chino simplificado, puntuación según las convenciones de esa región, revisión por una lectora de esa región. Para el japonés: idioma `ja`, composición que la editorial local debe confirmar (para un libro ilustrado escolar podría ser horizontal; en una novela la expectativa sería otra), prohibiciones de salto activadas, ruby según la edad. Para el coreano: idioma `ko`, horizontal, encuadernación izquierda, corte por palabra, fuente hangul con licencia verificada.

Lo que aprende Elena es que la ficha no es la misma plantilla rellenada tres veces. Comparten campos, pero cada campo tiene su propia respuesta y, a veces, su propia pregunta pendiente. Elena anota como pendiente en el japonés «confirmar dirección antes de maquetar cubierta», y no comienza esa cubierta hasta tener la respuesta.

### Caso 3: el nombre que no aparece

En la edición china, el nombre de una agrónoma ficticia incluye un carácter poco frecuente. En la primera prueba aparece como un cuadro. El texto del archivo es correcto; la fuente no tiene ese glifo. Las soluciones posibles, en orden de preferencia: elegir una fuente con mayor cobertura de la misma familia; usar una fuente de respaldo con diseño compatible solo para ese carácter; o confirmar con la autora si existe una grafía habitual distinta. Cambiar el nombre por uno parecido sin consultar es la única opción inaceptable.

## Práctica

**Taller: la ficha técnica CJK.** Materiales: un procesador de textos o programa de maquetación que admita fuentes CJK, un párrafo en uno de los tres idiomas obtenido de una fuente que puedas citar, o un texto de prueba como los de las páginas de requisitos del W3C, y una fuente con licencia abierta. Tiempo estimado: dos horas y media.

1. (15 min) Elige un idioma y una región. Escribe quién leerá el libro y para qué. Declara el idioma con su etiqueta.
2. (30 min) Lee los apartados pertinentes de los requisitos del W3C para ese idioma: dirección, puntuación y salto de línea. Anota tres reglas concretas, con el apartado de donde salen.
3. (20 min) Elige una fuente. Registra nombre, versión, licencia y si permite incrustación y subconjunto.
4. (30 min) Maqueta una página con tu párrafo, un número, una palabra latina y un nombre. Genera el PDF y comprueba que la fuente está incrustada.
5. (20 min) Reduce la caja para forzar saltos de línea. Busca signos prohibidos al inicio y al final. Anota lo que encuentres y lo que corregiste.
6. (20 min) Declara la dirección, el lado de encuadernación y el avance de páginas. Si es vertical, muestra cómo tratas las cifras.
7. (15 min) Escribe la lista de cinco preguntas que harás a la persona lectora.

Entregables: `ficha-cjk.md` con las decisiones, `prueba-cjk.pdf` con la página y `preguntas-revision.md`. Si no puedes leer el texto, acláralo en la ficha: es un dato útil, no una debilidad.

## Ejercicios

### 1. Tres etiquetas

Escribe la etiqueta de idioma que usarías para un libro en chino tradicional destinado a Taiwán, otro en chino simplificado y otro en coreano. **Criterio:** cada etiqueta distingue escritura o idioma sin ambigüedad. *Pista:* revisa cómo se combinan idioma, escritura y región; `zh-Hant-TW` añade la región a la escritura.

### 2. La línea rota

Se te da un párrafo maquetado donde una línea empieza con coma y otra termina con paréntesis de apertura. Propón dos correcciones que no sean insertar saltos manuales. **Criterio:** las correcciones actúan sobre la causa. *Solución:* declarar el idioma y activar las prohibiciones; ajustar compresión de puntuación o puntuación colgante.

### 3. Vertical y lomo

Una editorial quiere una novela japonesa en vertical con cubierta idéntica a la edición española. Explica qué está mal en el plan. **Criterio:** mencionas encuadernación, lomo, orden de páginas e imposición. *Pista:* la cubierta frontal de un libro encuadernado por la derecha no es la misma cara que en tu libro habitual.

### 4. Cuadros vacíos

Aparecen dos cuadros en una maqueta china. Escribe el procedimiento de diagnóstico en cinco pasos. **Criterio:** distingues texto mal codificado de fuente sin glifo. *Solución:* copiar el carácter en otro programa; consultar su código; revisar cobertura de la fuente; cambiar o completar la fuente; repetir la incrustación y revisar.

### 5. El ruby que no cabe

En un libro infantil japonés las líneas con anotaciones quedan apretadas. Propón dos decisiones y sus costos. **Criterio:** cada solución nombra lo que sacrifica. *Pista:* interlínea mayor implica más páginas; menos anotaciones implica un texto más difícil para su lector.

### 6. Coreano y cortes

Explica por qué no sirven para el coreano las reglas de salto que usarías en japonés. **Criterio:** mencionas los espacios entre palabras y la elección entre corte por carácter o por palabra. *Solución:* el coreano separa palabras, y el corte por palabra suele preferirse en lectura corrida; configura el programa y comprueba los huecos resultantes.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Puntos y comas al inicio de línea | Idioma no declarado o prohibiciones desactivadas | Definir el idioma del estilo y activar las reglas |
| Formas que parecen de otro idioma | Fuente o etiqueta de otra región | Usar fuente regional y la etiqueta correcta |
| Cuadros vacíos en nombres | Fuente sin cobertura o subconjunto viejo | Cambiar fuente, regenerar y revisar |
| Cursiva deformada | Inclinación artificial de glifos | Usar el recurso de énfasis propio del idioma |
| Libro vertical encuadernado a la izquierda | Plantilla latina heredada | Decidir dirección y lomo antes de diseñar |
| Archivo demasiado pesado | Fuentes incrustadas completas | Subconjuntar con licencia que lo permita |

El más grave es el silencioso de las formas regionales, porque nadie del equipo lo advierte y el lector sí. El segundo es la plantilla heredada: copiar el diseño en español y cambiar el texto parece eficiente y produce, a la vez, errores de idioma, de salto, de fuente y de lomo. Empieza cada edición declarando idioma y dirección y construye desde ahí.

## Autoevaluación

1. ¿Por qué no basta con que el texto japonés «se vea» en la maqueta?

<details><summary>Respuesta</summary>

Porque puede verse con una fuente o etiqueta de otra región, con formas de caracteres que un lector percibe como equivocadas, o con saltos de línea prohibidos. Verse es solo el primer filtro.

</details>

2. ¿Qué aporta la etiqueta de idioma si el código de carácter ya está guardado?

<details><summary>Respuesta</summary>

Por la unificación han, un mismo código puede corresponder a dibujos distintos según el idioma. La etiqueta permite al programa y a la fuente elegir la forma adecuada, además de aplicar reglas de salto correctas.

</details>

3. ¿Cuál de las tres escrituras separa las palabras con espacios?

<details><summary>Respuesta</summary>

El coreano. El chino y el japonés no suelen separar palabras, así que sus reglas de salto se basan en qué signos pueden empezar o terminar una línea.

</details>

4. ¿Qué decisiones arrastra la escritura vertical?

<details><summary>Respuesta</summary>

Lado de encuadernación, orden de páginas, cubierta y lomo, tratamiento de cifras y siglas latinas, formas de paréntesis y comillas, y la imposición en imprenta.

</details>

5. ¿Qué riesgo trae subconjuntar una fuente?

<details><summary>Respuesta</summary>

Si se corrige el texto y aparece un carácter nuevo, el subconjunto no lo incluye. Hay que regenerarlo y revisar después de cada cambio, además de comprobar que la licencia lo permite.

</details>

6. ¿Qué puedes revisar sin leer el idioma y qué no?

<details><summary>Respuesta</summary>

Puedes revisar cuadros vacíos, signos mal colocados, cifras, etiquetas, fuentes incrustadas y paginación. No puedes juzgar sentido, naturalidad ni formas finas; para eso hace falta una persona competente.

</details>

7. ¿Por qué no debes insertar saltos manuales para arreglar una línea mala?

<details><summary>Respuesta</summary>

Porque arreglan el síntoma en una versión y se descolocan con la siguiente corrección, o cambian al variar el ancho en digital. Hay que corregir la configuración de salto.

</details>

8. ¿Qué es el ruby y quién decide cuánto poner?

<details><summary>Respuesta</summary>

Una anotación pequeña junto al texto base que indica lectura o sentido. Cuánto usar depende del público y de las convenciones locales; lo decide la editorial junto a la traductora.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| CJK | CJK | Siglas de chino, japonés y coreano |
| Carácter han | Han character | Signo de origen chino usado en chino, japonés y en ocasiones coreano |
| Unificación han | Han unification | Codificación común de caracteres han de formas regionales distintas |
| Hiragana y katakana | Hiragana, katakana | Silabarios japoneses |
| Hangul | Hangul | Alfabeto coreano agrupado en bloques silábicos |
| Kinsoku | Kinsoku shori | Reglas japonesas de inicio y final de línea |
| Escritura vertical | Vertical writing | Composición en columnas de arriba abajo, de derecha a izquierda |
| Tate-chu-yoko | Tate-chu-yoko | Grupo corto horizontal dentro de una columna vertical |
| Ruby | Ruby | Anotación pequeña asociada a un texto base |
| Subconjunto de fuente | Font subsetting | Inclusión de solo los glifos usados en un archivo |
| Puntuación colgante | Hanging punctuation | Signo que sobresale del margen de la línea |

## Evidencia y criterio de aceptación

**Artefacto:** `ficha-cjk.md`, acompañada de la prueba en PDF y la lista de preguntas.

Lista de verificación:

- Declara idioma, escritura y región con su etiqueta.
- Declara dirección, lado de encuadernación y avance de página.
- Nombra la fuente, su versión y licencia, y confirma la incrustación.
- Describe al menos tres reglas de salto o puntuación, con su origen.
- Incluye una prueba con cifras, palabras latinas y un nombre propio.
- Indica qué se revisó sin leer el idioma y qué queda para una persona competente.

Rúbrica breve:

- **Insuficiente:** plantilla genérica «para Asia», sin idioma ni dirección, o sin prueba.
- **Suficiente:** decisiones correctas para el idioma elegido, fuente justificada y prueba sin fallos evidentes.
- **Sólido:** además, anticipa consecuencias de producción, distingue lo confirmado de lo pendiente y formula preguntas precisas a la lectora.

## Límites

Esta clase ofrece un mapa de requisitos para pedir y revisar trabajo, no forma a una maquetadora CJK. Los documentos del W3C son extensos y algunos son borradores de notas que pueden cambiar; revisa la versión vigente. Las convenciones varían entre países, editoriales y géneros, y ninguna regla aquí sustituye la guía de estilo de la editorial local.

El soporte de la escritura vertical y del ruby en programas y dispositivos de lectura varía; verifica vigencia y prueba en el entorno real. Las licencias de fuentes dependen de cada contrato y de la ley aplicable; esto no es asesoría legal.

La IA puede ayudar a convertir entre simplificado y tradicional o a localizar problemas, pero sus resultados no son fiables sin revisión competente y debes declarar su uso. No envíes texto inédito a servicios cuyas condiciones no hayas leído.

En accesibilidad, declarar correctamente el idioma ayuda a los lectores de pantalla a pronunciar el texto. Las imágenes de texto, comunes cuando una fuente falla, lo vuelven inaccesible; evítalas.

### ¿Puedo convertir automáticamente entre simplificado y tradicional?

Puedes usarlo como borrador, sabiendo que la correspondencia no siempre es de uno a uno y que cambia el vocabulario regional. Una persona competente debe revisar.

### ¿Y si la plataforma no admite vertical?

Pregunta a la editorial local si una edición digital horizontal es aceptable. Es una decisión de mercado, no solo técnica, y conviene dejarla escrita.

## Fuentes

- W3C, *Requirements for Chinese Text Layout*, nota en borrador del grupo de internacionalización. https://www.w3.org/TR/clreq/ Qué respalda: dirección, puntuación y saltos de línea en chino. (oficial, consultada el 2026-12-26)
- W3C, *Requirements for Japanese Text Layout*, nota de 2020. https://www.w3.org/TR/jlreq/ Qué respalda: kinsoku, ruby, vertical y encuadernación en japonés. (oficial, consultada el 2026-12-26)
- W3C, *Requirements for Hangul Text Layout and Typography*, nota en borrador. https://www.w3.org/TR/klreq/ Qué respalda: espacios y corte de línea en coreano. (oficial, consultada el 2026-12-26)
- Consorcio Unicode, *Unicode Standard Annex #14: Unicode Line Breaking Algorithm*. https://www.unicode.org/reports/tr14/ Qué respalda: oportunidades de salto de línea. (oficial, consultada el 2026-12-26)
- RFC Editor, BCP 47 (RFC 5646 y RFC 4647). https://www.rfc-editor.org/info/bcp47 Qué respalda: etiquetas de idioma. (oficial, consultada el 2026-12-26)
- W3C, *EPUB 3.3*, recomendación. Qué respalda: declaración del avance de página en el paquete. (sugerida, no consultada en esta versión)
- Lunde, Ken. *CJKV Information Processing*, O'Reilly. Qué respalda: codificación y tipografía de estas escrituras. (sugerida, no consultada en esta versión)

## Conexiones y siguiente paso

Esta clase se apoya en Tipografía multilingüe y codificación Unicode, que explicó la diferencia entre carácter, glifo y fuente, y prolonga la idea de Escrituras de derecha a izquierda (RTL) de que la dirección cambia el libro. Se conecta con Mercados y territorios editoriales, donde decidirás si conviene una edición en uno de estos idiomas. La siguiente clase, Idiomas con alfabetos no latinos, deja los miles de signos para ocuparse de alfabetos y abugidas como el cirílico, el griego o el devanagari, y del problema que más dolores de cabeza da en ellos: cómo pasar los nombres de una escritura a otra sin perder coherencia.

---

<div align="center">

**[← Clase 31.10](../../31/10/README.md) · [📘 Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 31.12 →](../../31/12/README.md)**

[⏮ Bloque 30](../../../partes/30-bibliotecologia-catalogacion-y-preservacion.md) · [Bloque 32 ⏭](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
