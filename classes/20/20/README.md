<div align="center">

# 📗 Clase 20.20 — ISBN y depósito legal

**Bloque 20 · Construcción integral de un libro · clase 20 de 23**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 20.19](../../20/19/README.md) · [📘 Bloque 20](../../../partes/20-construccion-integral-de-un-libro.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 20.21 →](../../20/21/README.md)**

[⏮ Bloque 19](../../../partes/19-correccion-y-edicion-profesional.md) · [Bloque 21 ⏭](../../../partes/21-editorial-tradicional-y-cargos.md)

</div>

---

**Roles que más usan esta parte:** [Autor/a independiente (autopublicado)](../../../roles/autor-independiente.md) · [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Jefe/a de proyectos editoriales](../../../roles/jefe-proyectos-editoriales.md) · [Diseñador/a editorial y maquetador/a](../../../roles/disenador-editorial-maquetador.md) · [Ilustrador/a](../../../roles/ilustrador.md) · [Diseñador/a de cubiertas](../../../roles/disenador-cubiertas.md)

## Antes de empezar

En Ficha del libro y metadatos dejaste, probablemente, un campo con la palabra «pendiente»: el identificador. En Páginas preliminares reservaste un lugar en la página de derechos para él y quizá para una línea de depósito legal. Ahora vas a entender qué son esas dos cosas, por qué no son la misma y cómo se gestionan sin improvisar.

El caso conductor es ficticio. Renata Solís coordina una pequeña asociación vecinal que ha reunido relatos de sus socios en un libro, *Voces del pasaje*. Quieren una tirada en tapa blanda, un EPUB para quienes viven fuera y, si sobra presupuesto, unos ejemplares en tapa dura para regalar a las bibliotecas del barrio. Un socio afirma que «se saca un ISBN y sirve para todo». Otra dice que «sin depósito legal no se puede imprimir». El tesorero pregunta si el ISBN registra los derechos de autor. Ninguna de las tres afirmaciones puede darse por buena sin mirar.

Vas a producir `registro-identificadores.md`: una tabla con cada producto que vas a publicar, su identificador o su estado, los trámites asociados, las fechas, la persona responsable y el país cuyas reglas aplicas, con la fuente oficial consultada y la fecha de consulta.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar qué identifica un ISBN y qué no acredita.
2. Reconocer la estructura de un ISBN de trece cifras y comprobar su dígito de control.
3. Determinar cuántos identificadores necesita un proyecto según formatos y ediciones.
4. Diferenciar ISBN, código de barras, ISSN, depósito legal y registro de derechos.
5. Localizar la agencia y la autoridad competentes de un país y anotar lo consultado.
6. Mantener un registro de identificadores y trámites que otra persona pueda continuar.

## Por qué importa

Un libro circula entre sistemas que no leen su portada como tú: catálogos de librerías, almacenes, programas de facturación, bibliotecas. Necesitan saber sin ambigüedad de qué objeto se habla. Dos ediciones con el mismo título y el mismo autor pueden diferir en precio, páginas, traducción o encuadernación; si comparten número, alguien recibirá el producto equivocado.

Los trámites administrativos, por su parte, tienen plazos y responsables que la ley de cada país define. Ignorarlos puede traer sanciones o simplemente dejar la obra fuera de la memoria bibliográfica nacional. Y aplicarles las reglas de otro país, leídas en un foro, es una manera segura de equivocarse.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| ISBN | Número asignado a una edición en un formato | Permite pedir, vender y contar el producto correcto |
| Dígito de control | Cálculo sobre las doce cifras anteriores | Detecta muchos errores al teclear |
| Código de barras | Representación gráfica del número | Permite leerlo en caja y en almacén |
| Depósito legal | Entrega de ejemplares a una institución | Conserva el patrimonio; donde es obligatorio, se sanciona omitirlo |
| Derecho de autor | Nace y se prueba según la ley aplicable | No depende del ISBN |
| Registro interno | Tabla de productos, números y trámites | Evita reutilizar números y olvidar obligaciones |

## La idea, paso a paso

### Identificar no es proteger ni aprobar

Un **identificador** es una etiqueta única que permite señalar una cosa sin confundirla con otra. El **ISBN**, siglas en inglés de número internacional normalizado de libro, identifica publicaciones de carácter monográfico: libros y productos afines, cada uno en una edición y un formato determinados.

Conviene decir con claridad lo que no hace. No concede derechos de autor ni prueba quién escribió la obra. No es un permiso para publicar. No certifica calidad. No garantiza que una librería pida el libro ni que aparezca en ningún sitio. Tampoco sustituye un contrato. Si el tesorero de la asociación cree que al obtener el número queda «registrada» la autoría de los relatos, está mezclando dos cosas: la autoría y los derechos se rigen por la legislación de propiedad intelectual o derecho de autor de cada lugar, y los registros de obras, cuando existen, son trámites aparte.

La norma internacional que define el sistema es la ISO 2108. La coordina una agencia internacional y la aplican agencias nacionales o regionales, que son las que asignan números a quienes publican en su territorio. En algunos países la agencia depende de una cámara del libro, en otros de la biblioteca nacional, en otros de una empresa; el coste, los requisitos y los plazos cambian mucho. Por eso la pregunta útil no es «cuánto cuesta un ISBN», sino «cuál es mi agencia y qué pide hoy».

### Qué hay dentro de las trece cifras

Los ISBN actuales tienen trece cifras, separadas por guiones o espacios en cinco grupos: un prefijo, un elemento de grupo de registro que indica país, región o área lingüística, un elemento del titular, un elemento de la publicación y un dígito de control. La longitud de los tres elementos centrales varía, así que no se puede cortar el número a ojo.

No necesitas descifrar cada grupo. Sí te sirve saber dos consecuencias. La primera: el elemento del titular vincula el número con quien lo obtuvo. Si usas un número que te «presta» una plataforma o un intermediario, en los catálogos puede figurar ese intermediario como responsable editorial. La segunda: los números no son intercambiables ni se inventan.

Los libros más antiguos llevan ISBN de diez cifras. Son válidos para esas publicaciones y se pueden convertir a la forma de trece, recalculando el último dígito.

### El dígito de control

La última cifra se calcula a partir de las doce anteriores. El procedimiento es este: se multiplican las cifras alternadamente por 1 y por 3, empezando por 1; se suman los productos; se divide la suma entre 10 y se toma el resto; el dígito de control es 10 menos ese resto, y si el resto es cero, el dígito es cero.

Hazlo con las doce cifras 978000000000, que aquí solo sirven para calcular y no identifican ningún libro que debas usar. Los pesos alternos dan: 9×1, 7×3, 8×1 y luego ceros. La suma es 9 + 21 + 8, o sea 38. El resto de dividir 38 entre 10 es 8. El dígito de control es 2.

¿Para qué sirve? Si alguien teclea mal una sola cifra, la suma deja de cuadrar y el sistema puede rechazar el número. No detecta todos los errores; por ejemplo, ciertas transposiciones de cifras contiguas pasan la prueba. Y, sobre todo, un número con el dígito correcto no tiene por qué existir ni ser tuyo. La comprobación matemática descarta errores de escritura; la comprobación de pertenencia exige mirar tu registro y el de la agencia.

### Un número por producto

La regla práctica es: cada edición en cada formato que se pueda pedir por separado lleva su propio ISBN. La tapa blanda es un producto. La tapa dura es otro. El EPUB es otro. Un PDF que se vende por separado, otro. El audiolibro, otro.

Para Renata, con tapa blanda, EPUB y tapa dura, son tres productos y, por tanto, tres números si todos se distribuyen. El socio del «uno para todo» está equivocado en cuanto a la práctica del sistema: con un único número, una librería que pida ese código no sabría si va a recibir el ejemplar barato o el de regalo.

Hay matices. En los formatos digitales, las reglas sobre distintas protecciones o distintos archivos pueden exigir identificadores separados si el comprador puede distinguirlos; consulta el manual vigente y a tu agencia. Algunas plataformas asignan un identificador propio y no exigen ISBN para vender dentro de ellas. Ese código interno sirve allí y no en el resto de la cadena. Verifica sus condiciones actuales antes de depender de él.

¿Y lo que no se vende? Un archivo de trabajo, una prueba para correctores o un ejemplar de revisión interna no son productos en circulación y normalmente no necesitan número propio. Si las bibliotecas del barrio van a catalogar la tapa dura regalada, en cambio, tenerlo facilita su tarea.

### Cuándo un cambio pide un número nuevo

La distinción clave es entre **reimpresión** y **nueva edición**. Reimprimir es volver a producir el mismo producto, quizá corrigiendo erratas menores. La guía de asignación de la agencia internacional del ISBN, consultada el 25 de diciembre de 2026, indica conservar el número en una reimpresión si no cambian el editor, el texto ni la encuadernación, y asignar uno nuevo ante un cambio de texto sustancial; las correcciones mínimas quedan en la frontera y conviene consultarlas. Una nueva edición cambia el contenido de manera que importa al comprador: texto revisado o ampliado, prólogo nuevo de peso, ilustraciones distintas, otra traducción.

![Secuencia de cuatro preguntas para decidir si un cambio en el libro requiere un identificador distinto, ante la duda se consulta a la agencia](../../../assets/diagramas/clases/20-20-2.svg)

La secuencia se lee de arriba abajo y se detiene en cuanto una respuesta es afirmativa. Sostiene que la pregunta decisiva es si quien compra recibiría algo distinto de lo que cree pedir. No es un reglamento: las fronteras, como cuánta corrección convierte una reimpresión en edición nueva o qué pasa con un cambio de cubierta, se resuelven con el manual del sistema y, cuando haya duda, con la agencia.

Dos ejemplos ficticios. La asociación corrige seis erratas y una tilde antes de imprimir más ejemplares: reimpresión, mismo número. Un año después añade cuatro relatos nuevos y un epílogo: edición ampliada, número nuevo, mención de edición en la página de derechos y ficha actualizada.

El error simétrico también existe: asignar un número nuevo a cada reimpresión. Fragmenta las ventas entre registros y hace creer que hay varias versiones cuando solo hay una.

### No se reutiliza

Un número asignado a un producto no se pasa a otro, aunque el primero se agote, se retire o nunca llegue a imprimirse tras haber sido comunicado. Los catálogos conservan registros durante años, y el número seguirá apuntando al producto antiguo. Si obtuviste un bloque de diez y uno quedó asociado a un proyecto cancelado, márcalo en tu registro como anulado y consulta a la agencia qué hacer.

### Dónde aparece

El ISBN se indica en la página de derechos, precedido de la sigla y, si hay varios formatos, con una nota que diga a cuál corresponde cada uno. En el producto impreso suele aparecer además en la contracubierta, dentro del **código de barras**.

El código de barras no es el ISBN: es su representación gráfica, en el formato EAN-13, que las lectoras de caja entienden. El número se obtiene de la agencia; la imagen del código se genera a partir de él, con un programa o un proveedor. Algunos incluyen un código suplementario para el precio; si tu mercado lo usa depende de sus costumbres.

Para que se lea, el código necesita tamaño suficiente, contraste alto, una zona despejada a sus lados y no quedar cortado ni sobre el lomo. Sigue las medidas que indique la especificación o la imprenta, y prueba con un lector o una aplicación en una impresión a tamaño real. Una lectura en pantalla no demuestra que la impresión funcione.

### ISBN, ISSN y otros identificadores

El **ISSN** identifica publicaciones seriadas, como revistas, y algunas colecciones numeradas que continúan en el tiempo. Un libro que forma parte de una serie puede tener su ISBN y, además, la serie su ISSN. Si la asociación convirtiera *Voces del pasaje* en un anuario sin final previsto, tendría que preguntar qué identificador o identificadores corresponden.

El **DOI** identifica objetos digitales, como artículos o capítulos académicos, y permite enlaces persistentes. No reemplaza al ISBN en la venta de libros. El identificador interno de una tienda o el código de tu almacén sirven dentro de su sistema.

### El depósito legal

El **depósito legal** es, en los países que lo tienen, la obligación de entregar ejemplares de lo publicado a una o varias instituciones, habitualmente la biblioteca nacional u otras designadas. Su finalidad es conservar la producción cultural y permitir consultarla y describirla.

No tiene la misma forma en todas partes. Cambian quién está obligado (el editor, el impresor, el productor, quien autoedita), qué se deposita (impresos, digitales, sonoros), cuántos ejemplares, en qué plazo, si se solicita un número antes de imprimir y si ese número debe figurar en el libro, y qué ocurre si no se cumple. En algunos lugares el ejemplar impreso no puede ponerse en circulación sin cierto trámite previo; en otros la entrega es posterior. Por eso la afirmación «sin depósito legal no se puede imprimir» puede ser verdad en un sitio y falsa en otro.

El método que te protege es siempre el mismo. Primero, determina el país o la jurisdicción que corresponde, que normalmente tiene que ver con dónde está quien publica o quien imprime, según diga la norma. Segundo, busca la norma y la página oficial de la institución depositaria. Tercero, anota obligado, ejemplares, plazo, procedimiento y comprobante. Cuarto, registra la fecha de consulta. Si tu caso es dudoso, por ejemplo porque editas en un país e imprimes en otro, pregunta por escrito a la institución o a un profesional. Esta clase no da asesoría legal.

![Comparación entre el ISBN, que identifica una edición en un formato, y el depósito legal, que entrega ejemplares a una institución](../../../assets/diagramas/clases/20-20-1.svg)

La comparación pone frente a frente los dos trámites que más se mezclan. La conclusión es que responden a preguntas distintas, identificar un producto para que circule y entregar ejemplares para que se conserven, y que por tanto se piden en lugares distintos y se comprueban por separado. No vale como descripción de cada país: en algunos, una misma institución gestiona ambos o los enlaza en un solo formulario, y aun así siguen siendo dos cosas.

### Obligatorio, habitual y conveniente

Al informarte, clasifica cada requisito en una de tres cajas. **Obligatorio** es lo que una norma vigente exige, con consecuencias si falta. **Habitual** es lo que piden los canales: una distribuidora puede no aceptar libros sin ISBN aunque ninguna ley lo exija para publicar. **Conveniente** es lo que facilita la vida: tener número en un libro que solo se regalará.

La diferencia cambia las decisiones. Si algo es obligatorio, no se negocia y se planifica. Si es habitual, depende de los canales que hayas elegido. Si es conveniente, se pondera contra el coste.

### Quién figura como editor

Quien solicita el número suele quedar registrado como editor o sello responsable. En autopublicación, puede ser la propia persona autora. En el caso de Renata, hay que decidir si lo solicita la asociación o un socio a título personal. No es un detalle: los números, los datos de contacto y las obligaciones quedan ligados a ese titular, y si el socio se marcha, la asociación puede encontrarse sin control sobre su propio registro.

Cuando una empresa de servicios ofrece «ISBN incluido», pregunta a nombre de quién queda, si podrás usarlo con otra imprenta o distribuidora y qué ocurre si rompes la relación. Las respuestas, por escrito.

### El registro y el calendario

Un **registro de identificadores** es una tabla sencilla: número, título, edición, formato, estado (reservado, asignado, publicado, anulado), fecha, responsable y dónde se ha declarado. Junto a ella, otra tabla de trámites: nombre, institución, país, plazo, fecha de cumplimiento, comprobante y fuente consultada.

El momento importa. El número conviene tenerlo antes de cerrar la página de derechos y la cubierta, porque va impreso. La ficha y los canales lo necesitan antes del anuncio. Los trámites de depósito se sitúan donde indique la norma, antes o después de imprimir. Pon esas fechas en el calendario de producción y reserva margen: una agencia o una oficina pueden tardar más de lo que esperas.

![Ciclo de cinco momentos: inventariar productos, asignar identificador, imprimir y declarar, cumplir trámites y revisar el registro](../../../assets/diagramas/clases/20-20-3.svg)

El ciclo muestra que el registro no se cierra al publicar. Cada formato nuevo o cada edición revisada lo vuelve a abrir. La figura sostiene la utilidad de un documento vivo con responsable. Deja de valer si se entiende como que todos los trámites se repiten siempre: una reimpresión idéntica puede no requerir nada, o requerir solo lo que la norma local diga sobre tiradas.

### Casos que obligan a pensar

Las reglas generales cubren casi todo, pero algunas situaciones confunden y vale la pena razonarlas antes de que aparezcan con prisa.

**Un estuche o paquete.** Si vendes juntos el libro y un cuaderno, o dos volúmenes dentro de una caja, el conjunto puede pedirse como una cosa. Entonces hay dos preguntas: si el conjunto es un producto con su propio identificador y si cada volumen se venderá además por separado. Si la respuesta a ambas es sí, hay un número para cada volumen suelto y otro para el conjunto. Antes de decidir qué se identifica y cómo se marca el envoltorio, consulta el manual, porque no todos los acompañamientos son publicaciones identificables con ISBN.

**Una coedición.** Dos entidades publican juntas, por ejemplo la asociación de Renata y una biblioteca municipal ficticia. ¿Quién pone el número? Puede ponerlo una de las dos para un producto compartido, o cada una el suyo si venden productos con su propio sello. Lo importante es que quede escrito antes de maquetar quién lo solicita, qué logotipo figura, quién actualiza la ficha y quién atiende los pedidos. Si se deja para el final, suele aparecer el mismo libro con dos números y dos descripciones distintas sin que nadie lo haya querido.

**Una traducción.** El libro traducido es otro producto, con su lengua, su título y con frecuencia otra editorial. Tiene su propio identificador. Conviene que la ficha y la página de derechos indiquen el título original y la traducción de la que se trata, pero ninguna de esas menciones comparte el número del original.

**Una cubierta nueva.** Cambiar solo la cubierta de un libro, por ejemplo para una reimpresión conmemorativa, puede o no pedir número nuevo según si el comprador o el canal necesitan distinguirla. Si las librerías pudieran devolver un ejemplar porque esperaban la otra, es una señal de que conviene diferenciarlas. Aquí la respuesta pertenece al manual y a la agencia, no a la intuición.

**Un libro gratuito.** Que no tenga precio no lo saca de la categoría de publicación. Si se distribuye y conviene que bibliotecas o catálogos lo distingan, puede llevar número. Y el depósito, donde exista, no depende necesariamente de que el libro se venda.

En todos estos casos la herramienta es la misma: escribe el caso en dos o tres frases, di qué recibe cada destinatario y envíalo a quien pueda responder. Una consulta escrita y contestada vale como comprobante en tu carpeta; una conversación recordada, no.

### Auditar un registro heredado

A veces no empiezas de cero. Recibes una hoja con números, una caja de libros y la explicación de alguien que ya no participa. Antes de usar nada, audita.

Empieza por comprobar el dígito de control de cada número: es la criba más rápida y detecta errores de copia. Sigue con la correspondencia: toma cada libro físico, lee su página de derechos y su código de barras y compáralos con la fila de la hoja. Busca después números repetidos en productos distintos y productos sin número. Por último, mira cómo figuran en los catálogos a los que tengas acceso y apunta las diferencias sin corregirlas a ciegas.

No borres filas que parezcan sobrantes. Márcalas con un estado, como «sin verificar», y añade qué falta para resolverlo. Un número que no entiendes puede estar asociado a un ejemplar depositado, a un pedido antiguo o a un archivo digital que alguien sigue vendiendo. La destrucción de información es el único error de una auditoría que no se puede deshacer.

### Cómo escribir las fuentes consultadas

Anotar «lo vi en la web oficial» sirve de poco dentro de un año. Para cada consulta registra el nombre de la institución, el título de la página o de la norma, la fecha en que la leíste, la frase o el apartado que responde tu duda, resumido con tus palabras, y lo que quedó sin responder. Si recibiste una contestación por correo, guarda el mensaje en la carpeta del proyecto y cita su fecha.

Esta costumbre distingue tres grados de certeza que en una conversación se mezclan: lo que dice la norma, lo que te respondió la institución para tu caso y lo que tú supones. Marca el tercero como suposición. Cuando revises el registro, serán las primeras líneas que mirar.

## Ejemplo guiado

### Caso 1: los tres productos de la asociación

Todo es ficticio, incluidos los estados y las fechas relativas.

**Paso 1, inventario.** Renata lista: tapa blanda para venta y socios; EPUB para residentes fuera; tapa dura para bibliotecas. Pregunta si la tapa dura se hará de verdad. El tesorero confirma que depende del presupuesto. La anota como «condicional».

**Paso 2, contar.** Dos productos seguros y uno condicional: necesitan dos identificadores ya y un tercero si se aprueba. Averiguan si conviene pedir un bloque según las tarifas de su agencia.

**Paso 3, titular.** Deciden que solicite la asociación, con un correo institucional y dos personas autorizadas.

**Paso 4, consultar fuentes.** Buscan la agencia del ISBN de su país y la norma de depósito. Anotan en el registro:

> Consulta: página oficial de la agencia y texto de la norma de depósito. Fecha: el día de la consulta. Dudas abiertas: ¿la tapa dura regalada cuenta para el depósito?, ¿el EPUB se deposita?

No rellenan las respuestas con lo que «les suena»: envían las dos dudas por escrito.

**Paso 5, colocar.** En la página de derechos escriben, con los huecos marcados de forma visible para que la lista de verificación los detecte:

> ISBN (tapa blanda): [pendiente de asignación]
>
> ISBN (EPUB): [pendiente de asignación]
>
> Depósito legal: [según respuesta de la institución]

Cuando llegan los números, los copian del correo de la agencia, sin teclearlos de memoria, comprueban el dígito de control y generan el código de barras para la contracubierta impresa. El EPUB lleva su identificador en los metadatos internos y en su propia página de derechos, no el de la tapa blanda.

**Paso 6, comprobar.** Una socia imprime la cubierta a tamaño real y escanea el código con su teléfono. El número leído coincide con el de la tabla. Lo anota con su nombre y la fecha.

### Caso 2: la reedición

Un año después, *Voces del pasaje* se agota. Piden «reimprimir añadiendo dos cuentos y quitando uno que un autor ha retirado». El tesorero quiere reutilizar todo, número incluido.

Renata pasa la secuencia. ¿Cambia el formato? No. ¿Cambia el contenido de fondo? Sí: entran dos relatos y sale uno. Es una edición nueva. Asigna un número nuevo, añade «segunda edición» en la página de derechos, actualiza cubierta y código de barras, crea una ficha nueva y marca la anterior como agotada sin borrar su número. Además vuelve a preguntar si la nueva edición debe depositarse, en lugar de suponer que el trámite anterior la cubre. Y revisa que el autor que retira su cuento tenga derecho a hacerlo según lo que firmó; eso es un asunto de derechos, no de identificadores.

## Práctica

### Taller: registro de identificadores y trámites

**Materiales.** Tu proyecto de libro; tres libros impresos de tu casa; acceso a las páginas oficiales de la agencia del ISBN y de la institución de depósito de tu país; una hoja de cálculo o texto.

**Tiempo.** Unos 90 minutos.

1. **Mirar libros (15 min).** En tres libros, localiza el ISBN en la página de derechos y en la contracubierta, la mención de edición y cualquier línea de depósito. Anota diferencias.
2. **Comprobar dígitos (10 min).** Calcula a mano el dígito de control de esos tres ISBN y verifica que coincide.
3. **Inventario de productos (10 min).** Lista formatos y ediciones de tu proyecto. Marca cuáles son seguros y cuáles condicionales.
4. **Fuentes oficiales (25 min).** Localiza agencia y norma. Anota obligado, coste o tarifas si se publican, plazo, ejemplares, procedimiento y fecha de consulta. Lo que no encuentres, escríbelo como pregunta.
5. **Clasificar requisitos (10 min).** Pon cada uno en obligatorio, habitual o conveniente, con la razón.
6. **Registro y calendario (15 min).** Completa las dos tablas y sitúa cada trámite respecto al cierre de cubierta y a la impresión.
7. **Relevo (5 min).** Pide a otra persona que lea el registro y diga qué hay que hacer a continuación. Si no puede, mejora los estados y responsables.

No es necesario solicitar un número real para completar el taller. Usa marcas visibles de «pendiente»; no escribas cifras inventadas en un archivo que pueda llegar a imprenta.

**Entregable.** `registro-identificadores.md`.

## Ejercicios

### 1. Cuenta productos

Un recetario saldrá en tapa dura, tapa blanda, EPUB y audiolibro, y habrá un PDF de prueba para dos revisoras. ¿Cuántos identificadores necesitas?

**Criterio de aceptación:** número razonado y exclusión justificada. **Solución comentada:** cuatro para los productos en circulación; el PDF de prueba no se vende ni se distribuye como producto. Si ese PDF se pusiera a la venta, pasaría a ser el quinto.

### 2. Calcula el control

Calcula el dígito para las doce cifras 978111111111, usadas solo como ejercicio.

**Criterio:** se muestran los productos, la suma y el resto. **Solución:** pesos 1 y 3 alternos sobre 9, 7, 8 y nueve unos. La suma es 9 + 21 + 8, más los nueve unos, que con pesos 3, 1, 3, 1, 3, 1, 3, 1, 3 dan 19. Total 57. Resto 7. Dígito 3.

### 3. Reimpresión o edición

Clasifica: (a) corregir tres erratas; (b) cambiar la traducción; (c) subir el precio; (d) pasar de tapa blanda a tapa dura; (e) añadir un capítulo.

**Criterio:** cada respuesta explica qué recibe el comprador. **Pista:** el precio es un dato comercial que se actualiza en la ficha, no una edición.

### 4. Desmonta una afirmación

Responde por escrito a: «Con el ISBN nadie puede copiar mi libro».

**Criterio:** distingue identificación, derecho de autor y prueba de autoría sin afirmar reglas que no hayas verificado. **Pista:** di qué hace el número antes de decir qué no hace.

### 5. Mapa de trámites de otro país

Elige un país distinto del tuyo y localiza quién está obligado al depósito y en qué plazo.

**Criterio:** la respuesta cita la fuente oficial y la fecha de consulta, o declara que no la encontraste. **Pista:** busca la página de la biblioteca nacional.

### 6. Traspaso de titular

Redacta cinco preguntas para una empresa que ofrece publicar tu libro «con ISBN incluido».

**Criterio:** cubren titularidad, uso fuera de la empresa, baja, datos visibles en catálogos y coste. **Pista:** imagina que dentro de un año quieres cambiar de proveedor.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Un mismo número en tapa y EPUB | Se cree que identifica la obra | Un número por producto; actualizar ficha y páginas de derechos |
| Número nuevo en cada reimpresión | Confusión entre tirada y edición | Reservarlo para cambios de formato o de contenido |
| Se reutiliza un número retirado | Se ve como recurso desaprovechado | Marcar como anulado y no volver a usarlo |
| Código de barras que no lee | Reducido, recortado o sin contraste | Seguir medidas y probar en impresión real |
| Trámite copiado de otro país | Se confió en un foro | Consultar la norma y la institución propias, con fecha |
| ISBN tomado de otra edición | Se reutilizó el archivo anterior | Revisar la página de derechos en la lista final |
| El titular es una persona que ya no está | Se solicitó a título individual | Decidir titular y accesos antes de pedir |
| Se cree protegida la autoría | Se confunde identificar con registrar derechos | Informarse aparte sobre derecho de autor |

El error con peores consecuencias prácticas es el número compartido, porque contamina pedidos, existencias y liquidaciones, y deshacerlo exige corregir registros en manos de terceros. El más frecuente al reeditar es arrastrar la página de derechos antigua; por eso el identificador debe compararse con el registro, y no con la memoria, antes de enviar cualquier archivo.

## Autoevaluación

**1. ¿Qué identifica exactamente un ISBN?**

<details><summary>Respuesta</summary>

Una publicación monográfica en una edición y un formato concretos, es decir, un producto que puede distinguirse y pedirse. No identifica la obra abstracta ni a una persona.

</details>

**2. ¿Un dígito de control correcto garantiza que el número es válido para tu libro?**

<details><summary>Respuesta</summary>

No. Solo indica coherencia aritmética. Puede pertenecer a otro libro o no haber sido asignado. Hay que contrastarlo con la asignación de la agencia y con tu registro.

</details>

**3. ¿Qué diferencia hay entre ISBN y código de barras?**

<details><summary>Respuesta</summary>

El primero es el número; el segundo, su representación gráfica legible por máquina. El código se genera a partir del número y debe probarse impreso.

</details>

**4. ¿Por qué el depósito legal no puede describirse igual para todos?**

<details><summary>Respuesta</summary>

Porque lo regula cada país: obligado, formatos, número de ejemplares, plazos y efectos cambian. Hay que acudir a la norma y a la institución correspondientes.

</details>

**5. Una plataforma ofrece su propio código. ¿Qué límite tiene?**

<details><summary>Respuesta</summary>

Funciona dentro de su sistema. Fuera de él puede no servir para pedidos, bibliotecas o distribución. Conviene verificar sus condiciones vigentes.

</details>

**6. ¿Cuándo una revisión exige identificador nuevo?**

<details><summary>Respuesta</summary>

Cuando el contenido o el formato cambian de modo que el comprador recibe algo distinto, como una edición ampliada o una traducción nueva. Las correcciones menores de reimpresión no. Ante la duda, se consulta.

</details>

**7. ¿Qué debe contener el registro para que otra persona lo continúe?**

<details><summary>Respuesta</summary>

Número, producto, estado, responsable, fechas, dónde se declaró, trámites con comprobante y fuentes consultadas con su fecha, además de las dudas abiertas.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| ISBN | ISBN | Número internacional que identifica una edición de una publicación monográfica en un formato. |
| Agencia ISBN | ISBN agency | Entidad que asigna números en un país, región o área. |
| Dígito de control | check digit | Cifra calculada que permite detectar errores al escribir el número. |
| EAN-13 | EAN-13 | Formato de código de barras con el que se representa el ISBN. |
| ISSN | ISSN | Identificador de publicaciones seriadas y otros recursos continuados. |
| Depósito legal | legal deposit | Obligación, donde existe, de entregar ejemplares a instituciones designadas. |
| Reimpresión | reprint | Nueva producción del mismo producto sin cambios que lo distingan. |
| Nueva edición | new edition | Versión con cambios de contenido relevantes que se identifica aparte. |
| Titular | registrant | Persona o entidad a la que se asignó el número. |

## Evidencia y criterio de aceptación

El artefacto es `registro-identificadores.md`: un registro de identificadores y trámites con fechas, responsables y país aplicable.

Lista de verificación:

- Cada producto figura con formato y edición.
- Cada uno tiene número o estado «pendiente» explícito; no hay cifras inventadas.
- El país o jurisdicción está indicado.
- Los trámites dicen obligado, plazo, comprobante y fuente con fecha.
- Se distingue lo obligatorio de lo habitual y lo conveniente.
- Las dudas abiertas están escritas con a quién se preguntará.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Inventario | Confunde obra y producto | Un identificador por producto | Prevé ediciones y anulaciones |
| Fuentes | Sin fuente o de terceros | Oficiales con fecha | Distingue dudas y respuestas por escrito |
| Continuidad | Solo lo entiende quien lo hizo | Estados y responsables claros | Superó la prueba de relevo |

## Límites

Esta clase no describe la legislación de ningún país ni las tarifas de ninguna agencia, porque difieren y cambian. Tampoco es asesoría legal. Las reglas finas del sistema ISBN para casos especiales, como paquetes de varios libros, contenidos por fragmentos o productos mixtos, están en el manual oficial.

Las exigencias de imprentas, distribuidoras y plataformas son condiciones comerciales: verifica su vigencia. Fuera del depósito pueden existir otras obligaciones, fiscales o de registro, que dependen de tu actividad y que aquí no se tratan.

Una herramienta de inteligencia artificial puede explicarte conceptos, pero no es fuente para plazos ni requisitos: puede mezclar países o citar normas derogadas o inexistentes. Si la usas, verifica cada dato en la fuente oficial y declara el uso. No publiques en un registro compartido datos personales de socios o autores que no sean necesarios.

### ¿Puedo publicar sin ISBN?

Que puedas o no depende de la norma aplicable y de los canales. En muchos contextos una obra para uso privado o reparto limitado circula sin él, y varios canales comerciales lo exigen. Compruébalo para tu caso.

### ¿El ISBN caduca?

El número asignado a un producto sigue identificándolo aunque el libro se agote. Lo que sí puede cambiar son las condiciones de la agencia sobre los números aún no usados; consúltalas.

### ¿Qué hago si imprimí con un número equivocado?

Primero mide el alcance: cuántos ejemplares, dónde están y qué canales han recibido ese dato. Según la respuesta, las salidas van desde una etiqueta que cubra el código hasta corregir en la reimpresión, pasando por avisar a la distribuidora y a la agencia. No ocultes el error ni reasignes el número erróneo a otra cosa. Anota en el registro qué ocurrió, qué ejemplares están afectados y qué se decidió, para que la siguiente persona entienda por qué hay libros con un dato distinto.

## Fuentes

- ISO 2108, *Information and documentation — International Standard Book Number (ISBN)*. Qué respalda: la definición y la estructura del identificador. (oficial; ficha confirmada: https://doi.org/10.31030/9777091; consultada el 2026-12-25; contenido no consultado)
- International ISBN Agency, *ISBN Users' Manual*. Qué respalda: la asignación por edición y formato y los casos de nueva edición y reimpresión. (oficial; verificada: https://www.isbn-international.org/content/isbn-assignment; consultada el 2026-12-25)
- GS1, *General Specifications*. Qué respalda: el código de barras EAN-13 y su representación. (oficial; ficha confirmada: https://ref.gs1.org/standards/genspecs/; consultada el 2026-12-25; contenido no consultado)
- ISO 3297, *International Standard Serial Number (ISSN)*. Qué respalda: el identificador de publicaciones seriadas. (oficial; ficha confirmada: https://d-nb.info/986395013; consultada el 2026-12-25; contenido no consultado)
- IFLA, materiales sobre depósito legal. Qué respalda: el propósito de conservación y la variedad de modelos nacionales. (sin confirmar)
- Agencia nacional del ISBN y biblioteca nacional de tu país. Qué respalda: los requisitos vigentes aplicables a tu caso. (sin confirmar)

## Conexiones y siguiente paso

Esta clase completa lo que Páginas preliminares: portada, legales, dedicatoria dejó anunciado en la página de derechos y alimenta la Ficha del libro y metadatos. El bloque Metadatos, identificadores y descubribilidad amplía el panorama de identificadores, y el de propiedad intelectual trata los derechos que un número no concede.

El siguiente paso es Dossier de producción. Ya tienes especificaciones, archivos, ficha e identificadores repartidos en varios documentos. Ahora vas a reunirlos de forma que alguien pueda reimprimir o continuar el libro sin preguntarte nada.

---

<div align="center">

**[← Clase 20.19](../../20/19/README.md) · [📘 Bloque 20](../../../partes/20-construccion-integral-de-un-libro.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 20.21 →](../../20/21/README.md)**

[⏮ Bloque 19](../../../partes/19-correccion-y-edicion-profesional.md) · [Bloque 21 ⏭](../../../partes/21-editorial-tradicional-y-cargos.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
