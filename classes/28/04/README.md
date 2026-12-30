<div align="center">

# 📗 Clase 28.04 — ISNI, GTIN y códigos de barras

**Bloque 28 · Metadatos, identificadores y descubribilidad · clase 4 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 28.03](../../28/03/README.md) · [📘 Bloque 28](../../../partes/28-metadatos-identificadores-y-descubribilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 28.05 →](../../28/05/README.md)**

[⏮ Bloque 27](../../../partes/27-digital-publishing-epub-y-accesibilidad.md) · [Bloque 29 ⏭](../../../partes/29-publicacion-cientifica-y-editorial-academica.md)

</div>

---

**Roles que más usan esta parte:** [Redactor/a y copywriter](../../../roles/redactor-copywriter.md) · [Indexador/a y documentalista](../../../roles/indexador-documentalista.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md) · [Especialista en metadatos e ONIX](../../../roles/especialista-metadatos-onix.md) · [Bibliotecario/a y catalogador/a](../../../roles/bibliotecario-catalogador.md)

## Antes de empezar

Traes dos cosas de clases anteriores. La primera es que un ISBN identifica un producto concreto y se puede comprobar con un dígito de control. La segunda es que una persona puede firmar de varias formas y que identificadores como ORCID ayudan a reconocerla. Esta clase une ambas líneas por los extremos: cómo se identifica a quien crea en el ecosistema cultural más allá de la investigación y cómo un número impreso como barras permite que una caja registradora reconozca tu libro sin que nadie lo teclee.

El caso conductor es inventado. Tomás Iribarne ha autopublicado un libro de relatos, *Lejos del muelle*, firmado con el seudónimo «T. Arenal». Quiere venderlo en la librería de su barrio y en una feria. La librera le pide que el ejemplar traiga código de barras legible, y un amigo le recomienda que registre su identidad como autor para que sus obras no se mezclen con las de un homónimo. Tomás copia un código de barras de internet, lo pega en la contracubierta, lo reduce hasta que cabe en una esquina y lo imprime sobre una foto. En la librería no se lee.

Al terminar tendrás un código de barras generado y comprobado para un ISBN de práctica, con una nota escrita sobre su zona de silencio, su tamaño, su contraste y el resultado de la lectura, además de una línea que distingue qué identificador corresponde al producto y cuál a la persona.

## Resultados de aprendizaje

Al terminar podrás:

1. Explicar qué identifica un ISNI y en qué se diferencia de ORCID y de un nombre.
2. Explicar qué es un GTIN y por qué el ISBN de trece cifras funciona como tal.
3. Distinguir identificación de producto, de obra y de persona sin confundirlas.
4. Describir las partes de un símbolo EAN-13 y la función de la zona de silencio.
5. Generar y comprobar un código de barras antes de enviarlo a imprenta.
6. Diagnosticar por qué un código no se lee y proponer la corrección adecuada.
7. Decidir cuándo conviene añadir un código complementario de precio y qué hay que verificar.

## Por qué importa

El código de barras es el metadato que tiene consecuencias físicas. Si no se lee, alguien tiene que teclear trece cifras en una cola, o el sistema de la tienda rechaza el artículo, o un distribuidor devuelve cajas para que se reetiqueten. No es un problema que se descubra en la pantalla de quien diseña: aparece en el mostrador, cuando ya hay ejemplares impresos.

Y la confusión entre identificar un producto y identificar a una persona causa otro daño, más lento: las obras de dos autores con el mismo nombre se mezclan en catálogos, o una editorial intenta usar el ISBN para «registrar» a la autora y descubre tarde que ese número no dice nada de ella.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| ISNI | Número estable para identidades públicas creativas | Separa homónimos y une variantes de nombre |
| GTIN | Número comercial global de un producto | Permite que cualquier punto de venta lo reconozca |
| EAN-13 | El GTIN de trece cifras dibujado como barras | Se lee a máquina sin teclear |
| Zona de silencio | Blanco obligatorio a los lados | Sin él, el lector no sabe dónde empieza |
| Verificación | Probar la impresión real | Detecta fallos que la pantalla oculta |

## La idea, paso a paso

### Qué hace un identificador de personas

El **ISNI** (International Standard Name Identifier) es un identificador de dieciséis caracteres definido por la norma ISO 27729 para las **identidades públicas** de personas y organizaciones que intervienen en la creación, producción o distribución de contenidos: autores, músicos, intérpretes, traductores, editoriales, entre otros. Lo asigna la agencia internacional ISNI y sus agencias de registro, que reciben datos de fuentes como catálogos bibliotecarios y sociedades de gestión.

Lo importante es la expresión «identidad pública». El ISNI no es un documento de identidad civil ni pretende saber quién es la persona en privado. Si alguien publica con un seudónimo y la editorial decide que ese seudónimo es una identidad pública independiente, puede tener su propio ISNI, separado del nombre civil, respetando el deseo de no vincularlos. Las políticas concretas sobre seudónimos y vinculación deben consultarse en la agencia.

Para Tomás, «T. Arenal» es la firma con la que quiere ser reconocido. Lo que identifica no es un libro, sino la identidad bajo la que aparecen varios libros. Si mañana publica otro, el mismo identificador de persona se reutiliza; el ISBN, en cambio, será nuevo.

**ISNI y ORCID.** ORCID se orienta a quienes investigan y lo crea la persona; ISNI se orienta al ecosistema creativo amplio y suele asignarse mediante agencias a partir de datos comprobados. Ambos usan un formato de dieciséis caracteres con dígito de control y ORCID ocupa un espacio reservado dentro de esa numeración, pero son servicios distintos, con reglas distintas. Una persona puede tener los dos.

**Límite.** Tener un ISNI no acredita derechos, no verifica autoría de cada obra por sí solo y no impide que alguien escriba mal tu nombre. Como cualquier identificador, depende de que los registros asociados estén bien.

### Homónimos, variantes y seudónimos

Imagina tres personas inventadas llamadas «Marta Vilar»: una escribe poesía, otra hace ilustraciones y la tercera investiga biología. Sin un identificador, un catálogo puede juntar sus obras. Con uno por identidad, cada una conserva su lista, aunque sus nombres sean iguales. El problema inverso también existe: una sola persona que firma «M. Vilar», «Marta Vilar Soler» y «Marta Vilar» en tres obras. Aquí el identificador **reúne**, no separa.

El seudónimo complica el asunto porque hay dos decisiones legítimas distintas. Una es vincular el seudónimo con el nombre civil, porque la autora lo declara públicamente. Otra es mantenerlos separados, porque la autora quiere que no se asocien. Ninguna puede decidirse por quien carga la ficha. Y hay un aspecto de datos personales que depende de la ley aplicable: publicar un vínculo que la persona no quiere puede causarle daño.

**Contraejemplo.** Usar la biografía de la solapa como identificador no sirve: es texto, cambia, se abrevia y se traduce. Lo que identifica es el número, y la descripción acompaña.

### Producto, obra, persona

Tres preguntas, tres objetos distintos. La **obra** es la creación: la novela como texto, que puede tener ediciones en tapa dura, blanda, EPUB, audio y traducciones. El **producto** es cada una de esas cosas que se venden. La **persona** (u organización) es quien la crea o publica. Un identificador de un tipo no sirve para otro.

![Tres columnas que distinguen identificar un producto, una obra y una persona, con el identificador habitual de cada una](../../../assets/diagramas/clases/28-04-1.svg)

Las tres columnas muestran que cada objeto pide una llave propia y que un solo número no puede cargar con las tres. La conclusión es práctica: antes de pedir o anotar un número, di en voz alta qué está identificando. Deja de valer si se cree que las categorías no se relacionan: se relacionan precisamente mediante los registros, que dicen que este producto contiene tal obra y que esta persona la creó. Para las obras existen esquemas específicos en algunos sectores; en el libro, buena parte de la relación se expresa como metadatos de obras relacionadas más que como un identificador único universalmente usado.

Aplicado al caso: el ISBN de la tapa blanda de *Lejos del muelle* identifica ese producto; el ISNI o ORCID, si Tomás tuviera uno, identificaría su identidad de autor; el relato suelto que se publicó antes en una revista es parte de la obra y no comparte el ISBN del libro.

### El GTIN: el número del comercio

El **GTIN** (Global Trade Item Number) es el número con el que el sistema de estándares GS1 identifica artículos comerciales en todo el mundo. Tiene varias longitudes; la de trece cifras es la que corresponde a los códigos EAN-13 habituales en libros. El ISBN de trece dígitos, que empieza por 978 o 979, **es** un GTIN-13 reservado para publicaciones: por eso un libro no necesita un segundo número comercial distinto para su código de barras.

La equivalencia tiene consecuencias. El número que se escribe en la contracubierta y el que se codifica en barras deben ser el mismo y el mismo que figura en la ficha. Si el libro tiene un segundo producto, como un estuche, este tendrá su propio número y código. Si vendes un artículo que no es libro, como una bolsa o un cuaderno sin ISBN, necesitará su propio GTIN obtenido por las vías de GS1, y no sirve inventar uno con prefijo 978.

El **dígito de control** del GTIN-13 se calcula con los mismos pesos alternos 1 y 3 que viste en ISBN. No es coincidencia: es el mismo número. Si ya lo comprobaste como ISBN, está comprobado como GTIN.

### De los dígitos a las barras

Un código de barras **no contiene información distinta** del número. Es el número escrito en un alfabeto de barras oscuras y espacios claros que un lector óptico puede interpretar. El EAN-13 divide su ancho en unidades llamadas **módulos**; cada dígito codificado ocupa siete módulos; hay barras de guarda al principio, en el centro y al final; y, en total, el símbolo tiene 95 módulos sin contar los márgenes. El primer dígito del número no se dibuja como barras propias: se deduce del patrón con que se codifican los seis siguientes.

![Capas anidadas del símbolo de barras: zona en blanco exterior, guardas, datos codificados y número legible](../../../assets/diagramas/clases/28-04-3.svg)

Las capas, de fuera adentro, muestran que el símbolo no empieza en la primera barra: empieza en el blanco que la precede. Se ve que las guardas orientan y que las cifras legibles son un respaldo para la persona, no para la máquina. Deja de valer como descripción exacta de la codificación, que la norma define barra por barra; para imprimir basta con que una herramienta correcta genere el dibujo y que tú respetes tamaño, márgenes y contraste.

### La zona de silencio

La **zona de silencio** es el espacio en blanco, sin tinta, sin texto y sin elementos gráficos, que debe rodear las barras por la izquierda y por la derecha. El lector lo usa para reconocer que lo siguiente es el inicio de un código y no parte del fondo. En el EAN-13 se expresa en múltiplos del ancho de módulo: once módulos a la izquierda y siete a la derecha. Al tamaño nominal, con un módulo de 0,33 milímetros, son unos 3,6 milímetros a la izquierda y 2,3 a la derecha.

Las cifras legibles, y en ocasiones un pequeño signo «mayor que» a la derecha como guía, sirven en la práctica para recordar dónde termina el margen. Si alguien recorta la caja blanca para «aprovechar el espacio», o pone un filete decorativo o una foto pegada a las barras, rompe la zona. El síntoma es un código que se lee a veces, según el ángulo, o que solo se lee con el teléfono y no con el lector de la caja.

**Ejemplo.** Tomás ajustó el código al borde del lomo, dejando medio milímetro a la izquierda. El lector no encontraba el inicio. Ampliar el margen en blanco lo resolvió sin cambiar ni un dígito.

### Tamaño y magnificación

El símbolo tiene un tamaño nominal y un margen de escalado. La práctica de GS1 permite en general una magnificación entre el ochenta y el doscientos por ciento del nominal. Al nominal, el símbolo completo con sus márgenes mide en torno a 37 milímetros de ancho, y las barras necesitan una altura mínima cercana a los 23 milímetros. Reducirlo más allá del mínimo vuelve las barras tan finas que la tinta las ensancha o las desdibuja; aumentarlo demasiado puede dificultar la lectura con algunos equipos. Comprueba la especificación vigente y las exigencias de tu distribuidor, que pueden ser más estrictas.

Un error frecuente es **truncar**: acortar la altura de las barras para que quepan. Hay lectores que aún lo leen, pero la lectura omnidireccional, desde distintos ángulos, se pierde. Si el diseño exige ahorrar espacio, resuélvelo moviendo el bloque o cambiando la composición, no mutilando el código.

Otro error es **escalar una imagen de baja resolución**. Un código hecho de píxeles y ampliado tiene bordes difusos y anchos de barra irregulares. El archivo debe generarse como vectores o con resolución suficiente para que cada módulo tenga un ancho entero de puntos de la máquina de impresión.

### Color, fondo y acabado

El lector necesita **contraste** entre barras y fondo. La combinación segura es negro sobre blanco. Barras de colores claros, fondos oscuros o barras rojas pueden fallar, porque muchos lectores emplean luz roja y perciben el rojo como si fuera blanco. Un fondo transparente sobre una fotografía es una trampa: en pantalla se ve nítido y en el papel el lector no distingue barras de imagen.

El **acabado** también cuenta. Un barniz o un laminado brillante puede reflejar la luz hacia el lector; un papel muy absorbente puede hacer que la tinta se extienda. Por eso la prueba decisiva se hace sobre el soporte que se va a usar y no sobre una impresión casera en papel distinto.

### Cómo se genera y se comprueba

![Secuencia de seis pasos para generar y comprobar un código de barras EAN-13 a partir de un ISBN antes de imprimir](../../../assets/diagramas/clases/28-04-2.svg)

El flujo ordena el trabajo de modo que el fallo más barato se descubra primero. Comprobar el número antes de generar evita imprimir barras perfectas de un número equivocado. La conclusión es que la lectura con el soporte final es un paso, no un detalle. Deja de valer si se cree que leerlo con una aplicación de teléfono equivale a una verificación industrial: las aplicaciones son tolerantes y un verificador, según la norma ISO/IEC 15416, califica aspectos como el contraste y la regularidad de las barras. Para una tirada grande o un cliente exigente, pide al impresor o a un servicio de verificación un informe de calidad.

Para generar, usa una herramienta que aplique la norma, preferiblemente la que te ofrezca la agencia, el distribuidor o el programa de maquetación, y que exporte en vectores. Desconfía de las imágenes encontradas en la web: no sabes qué número codifican ni si respetan las medidas.

### El código complementario de precio

Junto al EAN-13 puede imprimirse un pequeño **complemento de cinco dígitos**, llamado a veces EAN-5 o add-on, que en algunos mercados transmite un precio sugerido y su moneda, y en otros no se usa. La práctica varía por país y por canal; en unos es habitual que incluya precio, y en otros los distribuidores prefieren un complemento vacío o ninguno. No lo añadas por imitar la contracubierta de otro libro: pregunta al distribuidor o a la librería qué esperan y verifica su vigencia.

El riesgo de imprimir un precio en barras es evidente: si el precio cambia, el ejemplar queda con un dato obsoleto. Algunas editoriales lo aceptan porque su mercado lo pide; otras ponen el precio solo en la ficha y en una etiqueta.

### Cuando el código ya está impreso y falla

Si los ejemplares están impresos, hay varias salidas ordenadas de menor a mayor coste. Si el número es correcto y el fallo es de imagen (tamaño, margen, contraste), una **etiqueta** adhesiva con el código bien generado y con su blanco alrededor suele resolver, siempre que el distribuidor la admita. Si el número es erróneo, hay que etiquetar y además revisar todas las fichas y avisar. Reimprimir es la opción más cara y solo se justifica cuando el canal no acepta etiquetas. En todos los casos, registra qué se hizo y en qué ejemplares.

### Qué pide cada rol

La **autora** quiere que su nombre no se confunda; la **diseñadora** necesita saber dónde va el código y qué espacio blanco exige; la **imprenta** vigila la nitidez y avisa de problemas de tinta; la **librera** escanea y detecta fallos; la **distribuidora** puede exigir medidas concretas; la **editora** responde de que número, créditos y ficha coincidan. Una revisión que involucre a la diseñadora y a quien vende evita la mayoría de los rechazos.

### Leer un símbolo a mano

No necesitas descifrar las barras para trabajar con códigos, pero conviene saber leer las pistas visibles. Bajo un EAN-13 se ve un dígito suelto a la izquierda, seguido de dos grupos de seis dígitos separados por las barras de guarda, que sobresalen un poco más que las demás. El dígito suelto es el primero del número y no tiene barras propias. Si el número impreso bajo las barras tiene menos de trece cifras o no coincide con el de la ficha, ya sabes que algo falla antes de encender ningún lector.

Las guardas también ayudan a detectar recortes: deben verse enteras al principio, en el centro y al final. Si la guarda derecha quedó mutilada por el corte de la cubierta, ningún lector leerá el código, por bueno que sea el contraste. Este caso ocurre cuando el código se coloca demasiado cerca del borde y la guillotina se desvía un poco del punto previsto, algo que entra dentro de las tolerancias normales de una encuadernación. Deja un margen de seguridad respecto del corte, además de la zona de silencio propia del símbolo.

### Dónde colocar el código

La costumbre en muchos mercados sitúa el código en la parte inferior de la contracubierta, cerca del lomo, pero no es una ley universal y conviene respetar lo que pida el distribuidor. Más importante que la posición es que quede en una superficie plana, lejos de pliegues y del lomo, donde la curva distorsiona las barras, y fuera de zonas que una faja o una etiqueta de tienda puedan cubrir. Si el libro lleva sobrecubierta, el código de la sobrecubierta y el de la tapa, cuando ambos existen, deben codificar el mismo número.

En ediciones pequeñas, como libros de bolsillo muy estrechos o folletos, el espacio puede ser escaso. La solución no es reducir el símbolo por debajo del mínimo, sino reorganizar la contracubierta, quitar adornos o acortar el texto.

### Identificar a las organizaciones y a quien publica

Las organizaciones también necesitan distinguirse: un sello editorial puede cambiar de nombre, fusionarse o convivir con otro de denominación parecida. El ISNI puede asignarse a una editorial como identidad, y los catálogos usan además sus propias formas autorizadas. En el registro de un libro conviene separar el nombre del **sello** (la marca bajo la que se publica) del nombre de la **entidad jurídica** que responde por él, porque no siempre coinciden y los sistemas pueden pedir uno u otro. En una autopublicación, la plataforma a veces aparece como editora; comprueba qué nombre quedará visible antes de aceptar.

En el caso de Tomás, el sello que eligió para su libro es «Edición del autor». No es una organización con identidad propia, y ponerla como si lo fuera solo confundiría. Anota en cambio su identidad de autor, el nombre de publicación y el contacto de quien vende, y no inventes una entidad para rellenar el campo.

### Qué cambia cuando el libro es digital

Un EPUB o un PDF no necesitan un código de barras impreso, porque no pasan por una caja. Sí necesitan su identificador de producto en los metadatos internos y en las fichas. Cuando una librería física vende un código de descarga en una tarjeta, esa tarjeta es un objeto que sí puede llevar un código, pero el número que codifica corresponde a lo que la tienda cobra y entrega, y habrá que acordarlo con quien la distribuya. No des por hecho que el ISBN del EPUB es el adecuado para una tarjeta impresa sin preguntar.

### Errores de cadena: del archivo al estante

La cadena puede romperse en cualquier eslabón. La diseñadora recibe un número equivocado por correo; la imprenta reduce el fichero para ajustar el lomo; el distribuidor pega una etiqueta propia encima; la librería tiene una base de datos con un número distinto. Cada uno cree que el problema está en otro sitio. Un protocolo corto ayuda a saber dónde: comparar el número bajo las barras con el de créditos, escanear y comparar con el de la ficha, preguntar al sistema de la tienda qué registro asocia a ese número. Con esas tres respuestas se sabe si falló la impresión, el número o el registro.

Este razonamiento también se aplica a las devoluciones. Si un lote vuelve porque «no pasa», pide una foto del código y el resultado de una lectura con su equipo antes de reimprimir. A veces el problema está en el lector mal configurado y basta probar otro aparato.

## Ejemplo guiado

### Caso 1: el código de Tomás

Todos los números son ficticios.

**Paso 1: confirmar el número.** Tomás abre su hoja: tapa blanda, ISBN 978-84-009902-7-5 (inventado). Comprueba el dígito de control: impares 9, 8, 4, 0, 9, 2 suman 32; pares 7, 8, 0, 9, 0, 7 suman 31, por 3 son 93; total 125; resto 5; control 5. Coincide.

**Paso 2: descartar el código pegado.** El que había pegado venía de internet; al escanearlo devuelve otro número. Es un error grave: se habría vendido como otro libro. Lo elimina.

**Paso 3: generar.** Con una herramienta de la agencia, exporta el EAN-13 en formato vectorial, al cien por ciento del tamaño nominal.

**Paso 4: maquetar.** Coloca el código en la contracubierta, abajo a la derecha, dentro de una caja blanca que respeta los márgenes. No lo pone sobre la foto del muelle.

**Paso 5: prueba impresa.** Imprime la contracubierta en el papel y acabado previstos; escanea con un lector de caja si la librera se lo presta y con el teléfono. Ambos devuelven 9788400990275.

**Antes y después.**

> Antes: código de 18 mm de ancho sobre fotografía oscura, sin margen blanco, número distinto del de créditos.
>
> Después: código de tamaño nominal, negro sobre caja blanca, con el número del formato correcto y zonas de silencio a ambos lados, comprobado en papel.

### Caso 2: la ficha del autor

Tomás publicó dos libros como «T. Arenal» y una reseña académica con su nombre civil. Quiere saber si debe unirlos.

**Análisis.** Primero decide él si el seudónimo y el nombre civil deben vincularse públicamente. Decide no vincularlos. La ficha registrará «T. Arenal» como nombre en los libros y no mencionará el nombre civil. Si solicita un identificador para la identidad de autor, será para «T. Arenal» como identidad pública. La hoja interna puede anotar la relación con acceso restringido, si la ley y el acuerdo lo permiten, y nunca se exporta a los canales.

**Resultado.** Una línea en el inventario: «Identidad de autor: T. Arenal. Identificador de persona: pendiente de solicitar. Vínculo con nombre civil: no publicar». La restricción es un metadato administrativo que protege a una persona.

### Caso 3: la feria

Ficticio. Tomás lleva sus libros a una feria donde los puestos cobran con un lector portátil. El primer día, la mitad de los ejemplares no lee. Revisa el montón: las copias que fallan tienen una pegatina de precio colocada a medias sobre el margen izquierdo del código. Al cubrir parte de la zona de silencio, el lector no encontraba el inicio.

La corrección es simple y barata: colocar las etiquetas de precio en otra zona, comprobar un ejemplar de cada caja con el lector y anotar en la hoja de operación la posición permitida. Tomás aprende que el espacio en blanco no es un sobrante de diseño; es parte del código y debe respetarse incluso después de la imprenta.

## Práctica

### Taller: un código comprobado

**Materiales.** Un ISBN de práctica (ficticio y marcado como tal), una herramienta generadora de EAN-13 que respete la norma, un programa que permita colocar vectores, una impresora, una regla y un lector o aplicación de escaneo.

**Tiempo.** Unos 80 minutos.

1. **Verificar el número (10 min).** Calcula el control a mano.
2. **Generar (10 min).** Exporta el EAN-13 vectorial.
3. **Medir (10 min).** Mide con regla el ancho, el alto y los márgenes; compara con los valores de referencia y anota la magnificación aproximada.
4. **Colocar (20 min).** Diseña una contracubierta simple con el código y un fondo de color; crea una segunda versión defectuosa a propósito (sin margen y sobre foto).
5. **Imprimir y escanear (20 min).** Prueba ambas versiones, anota resultado, distancia y ángulo.
6. **Informe (10 min).** Redacta la nota sobre la zona de silencio y el resultado.

**Entregables.** `codigo-barras.svg` (o PDF vectorial), `pruebas-escaneo.md` con las dos versiones y `nota-identificadores.md`, donde distingas producto, obra y persona.

## Ejercicios

### 1. ¿Qué identifica?

Clasifica: ISBN de un EPUB, ISNI de una ilustradora, código EAN de una bolsa de tela promocional, seudónimo.

**Criterio de aceptación:** cada uno con el objeto identificado. **Solución comentada:** el primero, producto; el segundo, identidad pública; el tercero, producto comercial no libro (con su propio GTIN); el seudónimo no es un identificador, sino un nombre.

### 2. Diagnóstico de lectura fallida

Un código se lee con el teléfono y no con el lector de la librería. Enumera tres causas y la prueba de cada una.

**Criterio:** incluye margen, contraste y tamaño. **Pista:** los teléfonos toleran más defectos que los lectores de caja.

### 3. Rediseña

Una contracubierta tiene el código rojo sobre fondo crema. Propón una versión corregida y explica por qué.

**Criterio:** explica el efecto de la luz del lector. **Pista:** piensa qué color «ve» un lector que ilumina en rojo.

### 4. Cálculo de márgenes

Con un módulo de 0,33 mm, calcula la zona izquierda (11 módulos) y la derecha (7).

**Criterio:** muestra la multiplicación. **Solución:** 11 × 0,33 = 3,63 mm; 7 × 0,33 = 2,31 mm.

### 5. Homónimos

Tres autoras ficticias comparten nombre. Diseña las columnas mínimas para no mezclar sus obras.

**Criterio:** incluye forma de nombre, identificador, fechas o contexto y lista de obras; no publica datos privados innecesarios. **Pista:** la fecha de nacimiento no es siempre necesaria ni apropiada.

### 6. Decisión con el precio

Tu distribuidor pide o no pide complemento de precio según el país. Escribe la pregunta exacta que le harías.

**Criterio:** la pregunta nombra mercado, moneda, formato y qué hacer ante un cambio de precio.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| El código no se lee en caja | Falta zona de silencio o es demasiado pequeño | Restaurar márgenes y tamaño; probar impreso |
| Lee otro número | Se copió un código ajeno | Generar el propio a partir del ISBN verificado |
| Lectura intermitente | Fondo con imagen o barniz reflectante | Caja blanca mate y contraste alto |
| Barras borrosas | Imagen de píxeles ampliada | Exportar en vectores |
| El precio del código quedó viejo | Se imprimió complemento sin pensarlo | Decidir con el canal; usar etiqueta o quitarlo |
| Obras de dos personas mezcladas | Solo hay nombres, sin identificador | Separar identidades y anotar fuentes |

El más grave es el segundo: un código equivocado hace que el sistema venda un libro por otro, y eso contamina inventarios y cuentas. Se evita con la regla de que nadie pega un código sin escanearlo y comparar el número con la ficha.

## Autoevaluación

**1. ¿Por qué el ISBN sirve como GTIN?**

<details><summary>Respuesta</summary>

Porque las trece cifras del ISBN pertenecen al espacio de números de producto de GS1 para publicaciones; el código de barras codifica ese mismo número.

</details>

**2. ¿Qué contiene un código EAN-13 además del número?**

<details><summary>Respuesta</summary>

Nada más: codifica los trece dígitos con barras y guardas. Los demás datos, como precio o título, están en los sistemas, salvo el complemento de precio, que es un símbolo aparte.

</details>

**3. ¿Para qué sirve la zona de silencio?**

<details><summary>Respuesta</summary>

Para que el lector reconozca dónde empieza y termina el código. Sin blanco suficiente confunde el fondo con barras y no lee o lee de forma intermitente.

</details>

**4. ¿Por qué un código rojo puede fallar?**

<details><summary>Respuesta</summary>

Porque muchos lectores iluminan con luz roja y el rojo se comporta como fondo claro, de modo que las barras desaparecen para la máquina.

</details>

**5. ¿ISNI y ORCID son lo mismo?**

<details><summary>Respuesta</summary>

No. Comparten formato y ORCID usa un rango dentro de esa numeración, pero tienen propósitos, gestión y formas de asignación distintos.

</details>

**6. ¿Cómo debe tratarse un seudónimo cuyo vínculo con el nombre civil no quiere publicarse?**

<details><summary>Respuesta</summary>

Como identidad pública con su propio registro, sin exportar la relación. La relación, si se guarda, debe ser de acceso restringido y conforme a la ley aplicable.

</details>

**7. ¿Qué prueba harías antes de imprimir mil ejemplares?**

<details><summary>Respuesta</summary>

Imprimir una muestra en el soporte y acabado finales, escanearla con lectores reales y comparar el número con créditos y ficha; para clientes exigentes, pedir una verificación de calidad.

</details>

**8. ¿Qué identifica un ISNI de una editorial?**

<details><summary>Respuesta</summary>

La identidad pública de la organización, no sus libros. Los libros siguen llevando su propio ISBN y la relación con el sello se declara en los metadatos.

</details>

**9. ¿Qué tres comprobaciones separan un fallo de impresión de uno de registro?**

<details><summary>Respuesta</summary>

Comparar el número bajo las barras con créditos, escanear y comparar con la ficha, y preguntar qué registro asocia el sistema a ese número. Según cuál falle, el problema está en la impresión, en el número o en el registro.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| ISNI | International Standard Name Identifier | Identificador de identidades públicas de personas y organizaciones. |
| GTIN | Global Trade Item Number | Número de identificación comercial de un artículo. |
| EAN-13 | European Article Number | Símbolo de barras que codifica un número de trece dígitos. |
| Módulo | module | Unidad mínima de ancho del símbolo. |
| Zona de silencio | quiet zone | Blanco obligatorio a los lados del código. |
| Magnificación | magnification | Escalado del símbolo respecto del tamaño nominal. |
| Complemento de precio | price add-on | Símbolo de cinco dígitos junto al principal, de uso variable. |
| Seudónimo | pseudonym | Nombre distinto del civil con el que alguien publica. |
| Identidad pública | public identity | Forma bajo la que una persona o entidad es conocida en lo creativo. |

## Evidencia y criterio de aceptación

El artefacto es un código de barras generado y comprobado para un ISBN, con una nota sobre su zona de silencio.

Lista de verificación:

- El ISBN se verificó a mano.
- El código está en formato vectorial o de resolución suficiente.
- Se midieron márgenes y tamaño.
- Se probó impreso y el número leído coincide.
- La nota explica qué es la zona de silencio y cómo se comprobó.
- Los números usados están marcados como ficticios y no se publican como reales.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Número | Sin comprobar | Control verificado | Compara además créditos y ficha |
| Símbolo | No se lee | Se lee impreso | Documenta margen, tamaño y contraste |
| Distinción | Mezcla producto y persona | Los separa | Añade obra y relaciones entre ellos |

## Límites

No cubre la codificación barra por barra ni la certificación de calidad industrial, que requiere equipos y normas específicas. Las exigencias de tamaño, acabado o complemento de precio de distribuidores y países varían y deben verificarse vigentes. Los procedimientos para obtener ISNI o GTIN de otros artículos dependen de las agencias correspondientes.

Sobre datos personales: identificar personas implica decisiones que dependen de la ley aplicable; esto no es asesoría legal. Sobre IA: no pidas a un asistente que «genere» un número o un código para producción; puede inventar. Úsalo, si acaso, para revisar una lista de comprobación y declara el uso. Sobre accesibilidad: el número legible bajo las barras permite teclearlo si el lector falla o si alguien no puede usar la cámara; consérvalo.

### ¿Puedo reducir el código para que quepa en un lomo?

En general no conviene. Busca otro lugar en la contracubierta. El lomo es estrecho y curvo, y un código reducido o torcido suele fallar.

### ¿Necesito ISNI para publicar?

No es un requisito general para publicar. Ayuda a reconocer identidades y algunos sistemas lo usan; decide según tu contexto.

### ¿Y si mi librería no lee el código pero mi teléfono sí?

No concluyas que el problema es de su equipo. El teléfono tolera defectos que un lector de caja rechaza. Mide los márgenes, comprueba el tamaño y el contraste del ejemplar real y pide, si puedes, que lo prueben con otro lector. Con esas tres cosas en la mano podrás decir a tu imprenta o a tu diseñadora qué hay que corregir, en lugar de repetir que «en mi teléfono funciona». Anota además el modelo de lector si la librería lo conoce, porque un equipo antiguo puede requerir condiciones más estrictas.

Si el ejemplar cumple todo y solo ese lector falla, guarda el resultado de tu prueba y pide al establecimiento que revise su configuración. Un informe escrito, con fecha y fotografía, evita que la misma discusión se repita en la próxima entrega y da a la librera algo concreto que revisar y corregir.

## Fuentes

- GS1, *GS1 General Specifications*. Qué respalda: GTIN, símbolos EAN, zonas de silencio y magnificación (sugerida, no consultada en esta versión; los valores de márgenes se contrastaron con documentos de cambios de GS1 el 2026-12-26).
- International Organization for Standardization, ISO 27729, International Standard Name Identifier (ISNI). Qué respalda: el alcance del ISNI (sugerida, no consultada en esta versión).
- ISNI International Agency, documentación sobre identidades públicas. Qué respalda: asignación y uso (sugerida, no consultada en esta versión).
- ISO/IEC 15420, especificación de la simbología EAN/UPC. Qué respalda: estructura del símbolo (sugerida, no consultada en esta versión).
- ISO/IEC 15416, verificación de la calidad de impresión de códigos lineales. Qué respalda: la evaluación de calidad del código (sugerida, no consultada en esta versión).
- International ISBN Agency, *ISBN Users' Manual*. Qué respalda: la relación entre ISBN y código de barras (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Se relaciona con ISBN: estructura, asignación y errores, que da el número, y con Datos de autoridad y control de nombres, donde la identidad de persona se gestiona en detalle. El código reaparece en Metadatos para librerías y distribuidores.

El siguiente paso es Clasificaciones temáticas: BISAC, Thema, CDU, Dewey. Ya sabes nombrar sin ambigüedad el producto y a la persona; ahora toca decir de qué trata el libro en un idioma que los sistemas compartan.

---

<div align="center">

**[← Clase 28.03](../../28/03/README.md) · [📘 Bloque 28](../../../partes/28-metadatos-identificadores-y-descubribilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 28.05 →](../../28/05/README.md)**

[⏮ Bloque 27](../../../partes/27-digital-publishing-epub-y-accesibilidad.md) · [Bloque 29 ⏭](../../../partes/29-publicacion-cientifica-y-editorial-academica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
