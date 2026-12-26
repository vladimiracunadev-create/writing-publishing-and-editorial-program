<div align="center">

# 📗 Clase 27.02 — ISBN: estructura, asignación y errores

**Bloque 27 · Metadatos, identificadores y descubribilidad · clase 2 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 27.01](../../27/01/README.md) · [📘 Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 27.03 →](../../27/03/README.md)**

[⏮ Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [Bloque 28 ⏭](../../../partes/28-publicacion-cientifica-y-editorial-academica.md)

</div>

---

**Roles que más usan esta parte:** [Redactor/a y copywriter](../../../roles/redactor-copywriter.md) · [Indexador/a y documentalista](../../../roles/indexador-documentalista.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md) · [Especialista en metadatos e ONIX](../../../roles/especialista-metadatos-onix.md) · [Bibliotecario/a y catalogador/a](../../../roles/bibliotecario-catalogador.md)

## Antes de empezar

En la clase anterior armaste un inventario de metadatos y viste que casi todo se cuelga de un identificador. También sabes, por el bloque de producción, que un mismo libro puede salir en tapa dura, en tapa blanda, como archivo electrónico o como audiolibro, y que cada uno es un producto que se fabrica, se precia y se vende por separado.

El caso que seguiremos es inventado. Ediciones Tres Orillas, la pequeña editorial de Julia Sandoval, va a publicar un ensayo de Rodrigo Ferrán titulado *Los mapas que mienten*. Saldrá en tapa blanda, en EPUB y en PDF. Seis meses después habrá una reimpresión con correcciones de erratas; un año después, una edición revisada con dos capítulos nuevos; y alguien propone además una versión en tapa dura para una campaña escolar. Julia tiene un bloque de números comprado a la agencia de su país y una duda: ¿cuántos necesita y cuándo?

Al terminar habrás producido una hoja `isbn-por-formato.md` o `.csv` con el ISBN de cada formato de un título, con la verificación del dígito de control hecha a mano y con la decisión razonada sobre si cada cambio posterior exige un número nuevo.

## Resultados de aprendizaje

Al terminar podrás:

1. Explicar qué identifica un ISBN y qué no identifica.
2. Reconocer las cinco partes de un ISBN de trece dígitos y entender para qué sirve cada una.
3. Calcular el dígito de control y detectar un número mal transcrito.
4. Convertir un ISBN de diez dígitos a la forma de trece y explicar el límite de esa conversión.
5. Decidir, con criterios, si un cambio en un libro requiere un ISBN nuevo.
6. Identificar errores de asignación habituales y proponer la corrección menos dañina.
7. Registrar la relación entre los distintos productos de una misma obra.

## Por qué importa

El ISBN es la llave con la que el comercio pide, factura, repone y devuelve libros, y la que muchas bibliotecas y catálogos usan para encontrar un registro existente. Si dos productos comparten número, el sistema no puede distinguirlos: alguien pedirá la tapa dura y recibirá la blanda, o un informe de ventas sumará dos cosas que se venden a precios distintos. Si un mismo producto tiene dos números, se divide su historial y la librería puede no ver existencias.

El error no se arregla borrando una casilla. Un ISBN que ya circuló queda asociado al producto en bases de datos ajenas, y reutilizarlo para otra cosa mezcla registros durante mucho tiempo. Por eso la decisión conviene tomarla antes de publicar.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Estructura | Prefijo, grupo, titular, publicación y control | Permite entender de dónde sale un número y qué no dice |
| Dígito de control | Suma ponderada de los doce primeros | Detecta buena parte de las transcripciones erróneas |
| Asignación | Cada producto distinto recibe su propio número | Evita confusiones de pedido, precio y formato |
| Cambios | Se evalúa si el producto es intercambiable | Decide cuándo una revisión es otra edición |
| Registro | Se anota la relación entre los números | Permite agrupar las ventas y los catálogos por obra |

## La idea, paso a paso

### Qué identifica un ISBN

ISBN son las siglas de *International Standard Book Number*. Es un identificador de **producto editorial**: una edición y un formato concretos publicados por un titular determinado. Desde 2007 tiene trece dígitos. La norma internacional que lo define es la ISO 2108, y la gestión se apoya en una agencia internacional y en agencias nacionales o regionales que asignan bloques de números.

Lo que no identifica es igual de importante. No identifica la **obra** en abstracto: la misma novela en tapa blanda y en EPUB lleva números distintos. No identifica un **ejemplar** concreto: dos copias de la misma tirada comparten número. No prueba **autoría ni derechos**, ni registra legalmente el libro, ni garantiza que esté en venta, ni certifica calidad. Es una etiqueta para reconocer un producto, no un sello de propiedad.

**Contraejemplo.** Alguien dice «ya tengo ISBN, así que nadie puede copiar mi libro». Es falso: el número no crea ni protege derechos de autor. Esos derechos dependen de la ley aplicable y de otros mecanismos, y se tratan en el bloque de propiedad intelectual. Lo que sí ofrece el ISBN es una forma inequívoca de pedir ese producto.

### Las cinco partes

Un ISBN de trece dígitos se puede leer como cinco elementos separados por guiones. Los guiones no son decorativos: marcan dónde acaba cada elemento, y su posición no es fija porque los elementos tienen longitud variable.

![Secuencia de los cinco elementos de un ISBN de trece dígitos: prefijo, grupo de registro, titular, publicación y dígito de control](../../../assets/diagramas/clases/27-02-1.svg)

La figura recorre los elementos en el orden en que aparecen. La conclusión es que un ISBN se construye de lo general a lo particular: primero el espacio de numeración, luego el grupo, luego quien recibió el bloque, luego el producto y al final una comprobación. Deja de valer si se intenta leer un número sin guiones adivinando los cortes: para saber dónde termina el grupo o el titular hace falta consultar los rangos vigentes publicados por la agencia internacional, que se actualizan.

El **prefijo** es 978 o 979. Con la forma de diez dígitos agotándose, se adoptó el formato de trece y se abrió el prefijo 979 para ampliar la capacidad. El **grupo de registro** señala un país, una región o un área lingüística; por ejemplo, el grupo 84 corresponde a España, y las agencias latinoamericanas tienen sus propios grupos. El **elemento del titular** identifica a la editorial o persona que recibió el bloque; cuanto más corto es, más publicaciones puede numerar, y por eso las grandes editoriales suelen tener titulares cortos. El **elemento de publicación** distingue cada producto. El **dígito de control** cierra.

Una consecuencia práctica: comparte con otra persona un ISBN y no estará compartiendo un código secreto; solo una etiqueta. Pero el titular tampoco es intercambiable: un número del bloque de una editorial no debe usarlo otra, porque los sistemas asocian ese rango al primero.

### De diez a trece

Muchos libros antiguos llevan un ISBN de diez dígitos. Para pasarlo a trece se antepone 978, se quita el dígito de control antiguo y se calcula uno nuevo con la regla de trece. El dígito de control de diez y el de trece son distintos porque se calculan de modo distinto; en el de diez podía aparecer una X que representaba el valor diez.

La conversión vale para identificar el mismo producto en la forma moderna; no crea un producto nuevo ni permite usar el 978 convertido para otra cosa. Y no es reversible con todos los números: un ISBN que empieza con 979 no tiene forma de diez dígitos.

**Ejemplo inventado.** El número ficticio de diez dígitos 84-0099-001-? se convierte escribiendo 978 delante de los nueve primeros, 840099001, lo que da doce dígitos: 978840099001. Falta calcular el control.

### El dígito de control, paso a paso

El dígito de control detecta transcripciones erróneas, no asignaciones incorrectas. El procedimiento del ISBN de trece dígitos es el siguiente:

1. Toma los doce primeros dígitos.
2. Multiplica los de posición impar (primero, tercero, quinto…) por 1 y los de posición par (segundo, cuarto…) por 3.
3. Suma los doce productos.
4. Calcula el resto de dividir esa suma entre 10.
5. Si el resto es 0, el control es 0; si no, es 10 menos el resto.

Probemos con 978840099001. Las posiciones impares son 9, 8, 4, 0, 9 y 0 (posiciones 1, 3, 5, 7, 9, 11): suman 30. Las pares son 7, 8, 0, 9, 0 y 1 (posiciones 2, 4, 6, 8, 10, 12): suman 25, y multiplicadas por 3 dan 75. El total es 105. El resto de 105 entre 10 es 5, así que el control es 10 menos 5, es decir, 5. El número completo es 9788400990015, que con guiones puede escribirse 978-84-009900-1-5. Los guiones de este ejemplo son ilustrativos: el corte real depende de los rangos asignados.

Para verificar un número ya completo, haz la misma suma ponderada con los trece dígitos, incluido el control con peso 1, y el total debe ser múltiplo de 10. Para 9788400990015 la suma es 105 más 5, o sea 110: correcto.

**Qué detecta y qué no.** Cualquier error en un solo dígito cambia la suma de modo que el control deja de cuadrar. Muchos intercambios de dos dígitos vecinos también se detectan, pero no todos: si dos dígitos contiguos difieren en 5, al intercambiarlos la suma ponderada cambia en un múltiplo de 10 y el control sigue pareciendo correcto. Además, un número bien formado puede no haberse asignado nunca, o pertenecer a otro libro. Por eso el control es una primera barrera y la comparación con la ficha y la agencia es la segunda.

### Un ISBN por producto

La regla que resuelve la mayoría de dudas es esta: si dos cosas no se pueden vender o entregar indistintamente, no deben compartir número. Tapa dura y tapa blanda son productos distintos porque cambian el objeto, el precio y la disponibilidad. Los archivos EPUB y PDF son distintos porque un lector que quiere uno no acepta el otro. Un audiolibro es otro producto. Una edición en otra lengua es otra publicación.

En libros electrónicos la práctica de asignar un ISBN por cada formato técnico y protección es la recomendación general de la agencia internacional, aunque las plataformas cerradas a veces usan sus propios códigos y no exigen ISBN. Si vendes el EPUB solo en una tienda que no lo exige, puedes quedarte sin número, pero entonces otras tiendas y bibliotecas no podrán identificarlo con la misma llave. Verificar vigencia de cada plataforma.

Para Julia, *Los mapas que mienten* necesita desde el principio tres números: tapa blanda, EPUB y PDF. Si además comercializa dos EPUB distintos, por ejemplo uno con protección y otro sin ella, tendrá que decidir con su distribuidor si son productos que se venden y se entregan por separado.

### Cuándo un cambio pide otro número

Aquí está la zona delicada. La pregunta correcta no es «¿he cambiado algo?» sino «¿un comprador o un sistema necesita distinguir esta versión de la anterior?».

![Cuatro cuadrantes que cruzan si cambia el contenido y si cambia el formato o producto, para orientar la decisión de asignar un ISBN nuevo](../../../assets/diagramas/clases/27-02-2.svg)

El cuadro cruza dos cambios independientes: el contenido y el formato. Sostiene que casi cualquier cambio de formato pide número nuevo y que el contenido lo pide cuando es sustancial. No vale como sustituto del juicio: «sustancial» no tiene umbral numérico, y la agencia nacional puede orientar en casos límite.

Cambios que habitualmente **piden un ISBN nuevo**: una edición revisada con texto añadido o reescrito de forma significativa; un cambio de formato o de encuadernación; una nueva lengua; una nueva editorial que asume la publicación; una edición ampliada con material que cambia el valor del producto.

Cambios que habitualmente **no lo piden**: una reimpresión idéntica; la corrección de erratas menores; un cambio de precio; un diseño nuevo de cubierta si el contenido es el mismo y los ejemplares siguen siendo intercambiables; un cambio de imprenta o de papel que no altera el producto de manera perceptible para quien lo compra.

En la práctica hay casos grises. Una cubierta nueva en una edición conmemorativa que se vende a la vez que la original puede necesitar número propio para que las librerías distingan cuál piden. Un prólogo breve añadido puede justificar número si se anuncia como algo distinto; si es parte de una corrección discreta, puede no justificarlo. En los casos grises conviene escribir la razón y preguntar a la agencia.

Para el ensayo de Rodrigo: la reimpresión con erratas conserva los números; la edición revisada con dos capítulos pide nuevos números para cada formato que se publique; la tapa dura escolar pide un número propio, aunque el texto sea idéntico al de la tapa blanda.

### Quién asigna y cómo se compra

El ISBN lo asigna la agencia nacional o regional correspondiente al país o a la zona donde está domiciliada la editorial o quien autopublica. Las condiciones varían: en algunos países son gratuitos, en otros se compran de uno en uno o por bloques. Las plataformas de autopublicación pueden ofrecer un número propio gratuito; en ese caso el titular que figura en el registro suele ser la plataforma y no tú, y el número puede no ser usable fuera de ella. Verifica las condiciones antes de aceptarlo, porque el dato afecta a cómo se te identifica como editor.

Un bloque de diez números parece mucho para un libro, pero se gasta rápido: tres formatos en la primera edición y tres en la revisada ya son seis. La planificación conviene hacerla contando ediciones previsibles.

### Errores de asignación y cómo corregirlos

El primer error es **compartir un número** entre formatos. La corrección es asignar uno nuevo al formato que aún no ha circulado mucho, conservar el original en el que ya se distribuyó más y avisar a los receptores. No se debe «cambiar» el producto que tiene historial.

El segundo es **reutilizar** un número de un libro descatalogado para uno nuevo. No se hace: el número anterior sigue asociado al antiguo en catálogos, bibliotecas y bases de datos. Los números no se reciclan.

El tercero es **transcribir mal** el número en la cubierta, los créditos o la ficha. Se detecta con el control y la comparación. Si el libro ya está impreso, la corrección puede requerir una etiqueta con el código correcto y avisar a la distribución.

El cuarto es **usar el número de otra persona**, por ejemplo de un libro de ejemplo que se quedó en la plantilla. La solución es inmediata: detener el envío y asignar uno propio.

El quinto es **asignar sin registrar**: un número usado que nadie anotó se vuelve a usar por descuido. La hoja de control lo evita.

### Series, volúmenes y obras compuestas

Cuando un libro forma parte de una serie o se publica en varios tomos, aparece una pregunta que la regla de un número por producto contesta sin dificultad, aunque conviene mirarla. Cada tomo que se vende por separado es un producto y lleva su número. Si además los tomos se venden juntos en un estuche, el estuche es otro producto y puede llevar un número propio, distinto de los de cada tomo. El motivo es práctico: una librería puede pedir el estuche completo o un solo volumen, y el sistema necesita saber cuál de las dos cosas se ha pedido y a qué precio.

Imagina, como caso inventado, una trilogía de cuentos titulada *Orillas*. Los tres volúmenes en tapa blanda usan tres números; sus EPUB, otros tres; y el estuche de los impresos, uno más. Son siete números para lo que el público percibe como «la trilogía». El nombre de la serie y el lugar de cada tomo no van en el ISBN: se declaran como metadatos del registro, en campos de serie. Aquí se ve bien la división del trabajo: el identificador distingue, la descripción agrupa.

**Límite.** No todo grupo de libros es una serie. Varios títulos con la misma línea gráfica o el mismo tema pueden ser una colección editorial sin orden de lectura. Declarar un número de tomo donde no lo hay provoca que una tienda muestre «libro 1» a quien busca empezar una historia que no existe.

### Impresión bajo demanda, reimpresiones y ejemplares especiales

La impresión bajo demanda fabrica cada ejemplar cuando se pide. Esto no altera la lógica del identificador: si el objeto que se vende es indistinguible para quien compra del de una tirada convencional, suele conservar el número; si cambian las medidas, el tipo de encuadernación o algo que la persona percibiría, es un producto distinto. El punto a vigilar es que una plataforma de impresión bajo demanda puede tener medidas disponibles distintas de las de tu imprenta habitual. Antes de reutilizar un número, comprueba que el objeto que saldrá de allí coincide con el descrito en el registro.

Las reimpresiones merecen registrarse aunque no pidan número. Anotar «segunda impresión, con tres erratas corregidas en las páginas tales» sirve cuando alguien compara dos ejemplares y cree que uno es falso, o cuando una biblioteca pregunta si hay cambios sustantivos.

Los ejemplares firmados, las cubiertas exclusivas para una librería o las ediciones con un obsequio adherido son otra zona de juicio. Si la librería que la vende la trata como un artículo diferente, con su precio y su existencia propios, un número distinto evita que el sistema le entregue la edición corriente. Si es un adorno que no cambia cómo se pide ni se cobra, no hace falta. Pregunta a quien distribuye antes de decidir.

### Errores de lectura de los guiones y los espacios

En un texto, el ISBN puede aparecer con guiones, con espacios o sin separación, y sigue siendo el mismo número. Los sistemas suelen guardar solo los trece dígitos, sin guiones, y muestran los guiones como ayuda de lectura. Por eso al comparar dos fuentes conviene quitar separadores antes de cotejar. Una hoja de cálculo puede además convertir una columna de números en notación científica o perder ceros; guarda el ISBN como texto para que no se altere. Este fallo, tan doméstico, es responsable de envíos con identificadores mutilados.

Otra trampa es confundir el ISBN con un código interno de la editorial o con el número de referencia de una tienda, que también pueden ser largos. Si el número no empieza por 978 o 979 y no tiene trece dígitos, no lo trates como ISBN. Y si empieza por 979-0, se trata de un identificador de música notada, el ISMN, que comparte forma pero es otro sistema; este caso es un buen recordatorio de que la forma no basta para saber qué identifica un número.

### La hoja de control

Un bloque de números sin registro es una trampa. La hoja mínima tiene: número, producto (título, formato, edición), estado (libre, reservado, usado, publicado), fecha, responsable y nota de relación. La relación se anota para que se pueda agrupar: estos tres números son la primera edición de la misma obra; estos tres, la edición revisada; este es la tapa dura escolar.

Agrupar es útil para informes y catálogos, porque el lector pregunta por la obra y el sistema vende productos. Algunos estándares de la industria usan un identificador de obra o relaciones explícitas entre productos; ONIX, por ejemplo, permite declarar obras relacionadas. No asumas que el receptor agrupa solo porque los títulos se parecen.

![Ciclo de cuatro pasos para asignar, verificar, registrar y comprobar un ISBN, que vuelve a empezar con cada nueva edición](../../../assets/diagramas/clases/27-02-3.svg)

El ciclo resume el procedimiento completo y por qué no termina con la asignación. La conclusión es que el último paso, comprobar, es donde se descubren los errores de copia. Deja de valer si se aplica solo al primer lanzamiento: cada edición nueva abre otro ciclo y revisa las relaciones antiguas.

### Dónde aparece el ISBN

El número figura normalmente en la página de créditos y en la contracubierta, donde acompaña al código de barras. En un archivo electrónico también se declara como identificador interno, como verás en Metadatos en EPUB y PDF. La coherencia entre estos lugares es una prueba rápida: si la contracubierta dice un número y los créditos otro, uno de los dos está mal o los créditos listan varios formatos y falta indicar cuál es cuál. Es buena práctica etiquetar en créditos: «ISBN tapa blanda», «ISBN EPUB», y así sucesivamente. Si el número aparece sin etiqueta, una librería o una biblioteca puede copiar el equivocado.

El **GTIN** de trece cifras del libro coincide con su ISBN, y por eso el código de barras lo codifica directamente; las diferencias entre ambos conceptos las tratarás en ISNI, GTIN y códigos de barras.

### Lo que dice y no dice el número en una tienda

Un ISBN permite a la tienda enlazar la ficha, pero no contiene precio, título ni fecha. Toda esa información la aporta el registro que envías. Dos tiendas pueden mostrar datos distintos para el mismo número porque recibieron versiones distintas del registro. Cuando algo falle, separa las preguntas: ¿está mal el número, o el registro asociado al número? La primera se resuelve con asignación; la segunda, con metadatos.

## Ejemplo guiado

### Caso 1: planificar los números del ensayo

Datos ficticios. Julia tiene este bloque, inventado para practicar, de diez números que empiezan en 978-84-009900. Para ilustrar, usaremos cuatro de ellos; los guiones son aproximados y los números no deben usarse en producción.

**Paso 1: listar productos.** Primera edición: tapa blanda, EPUB, PDF. Después, edición revisada en los mismos tres formatos, más tapa dura escolar de la primera edición.

**Paso 2: asignar.** Tapa blanda primera edición: 978-84-009900-1-5. EPUB: 978-84-009900-2-2. PDF: 978-84-009900-3-9. Tapa dura escolar: 978-84-009901-0-7.

**Paso 3: verificar cada dígito de control.** Para 978840099002: impares 9, 8, 4, 0, 9, 0 suman 30; pares 7, 8, 0, 9, 0, 2 suman 26, por 3 son 78; total 108; resto 8; control 2. Para 978840099003: pares 7, 8, 0, 9, 0, 3 suman 27, por 3 son 81; total 111; resto 1; control 9. Los dos coinciden con los escritos arriba.

**Paso 4: registrar la relación.** La hoja agrupa: «obra: Los mapas que mienten; edición 1: tapa blanda, EPUB, PDF, tapa dura escolar».

**Paso 5: decidir los cambios posteriores.** Reimpresión con erratas: sin números nuevos, se anota «reimpresión corregida» con fecha. Edición revisada: nuevos números, se anota que sustituye a la anterior en cada formato. Aviso a distribuidores de que la primera edición queda en estado agotado o retirado cuando corresponda.

### Caso 2: un número compartido ya en la calle

Ficticio. Se descubre que el EPUB salió con el mismo ISBN que la tapa blanda. Han vendido 300 ejemplares impresos y 40 copias digitales.

**Análisis.** El impreso tiene historial mayor. El EPUB todavía circula poco. La corrección es asignar un número nuevo al EPUB, actualizar el archivo (identificador interno), la ficha y la página de créditos en la próxima versión, y avisar a las plataformas donde se vendió, preguntando cómo sustituyen el identificador sin duplicar el producto.

**Antes y después** de la hoja:

> Antes: «9788400990015 — tapa blanda y EPUB».
>
> Después: «9788400990015 — tapa blanda (conserva); 9788400990022 — EPUB (asignado el 3 de marzo por corrección; se informó a las plataformas)».

Julia anota además la lección: la columna «formato» de la hoja no admitirá dos valores en una fila.


### Caso 3: revisar la hoja antes de enviar a imprenta

Este ejemplo es inventado. La diseñadora, Inés Roldán, entrega a Julia la contracubierta con el código de barras y un número impreso debajo: 978-84-009900-1-5. La página de créditos muestra en cambio 978-84-009900-2-2 para «tapa blanda». El archivo de la hoja de control dice que el dígito de la tapa blanda es el primero y el del EPUB el segundo.

**Análisis.** No hace falta adivinar. La hoja es la fuente de verdad y coincide con la contracubierta; lo erróneo está en los créditos, donde alguien pegó el número del EPUB junto a la etiqueta de la tapa blanda. Ambos números son válidos para el control, de modo que la verificación aritmética no habría detectado nada: el fallo es de asignación cruzada y solo aparece al comparar.

**Corrección.** Julia pide a Inés que cambie la línea de créditos, comprueba que los tres formatos aparezcan con su etiqueta, y anota en la hoja «créditos corregidos antes de imprimir, comparado con la contracubierta». Después escanea el código de la prueba de imprenta para comprobar que devuelve el mismo número que está escrito debajo.

**Lo que enseña.** El control del dígito y la comparación cruzada detectan fallos distintos. El primero atrapa la cifra mal copiada; el segundo, el número correcto puesto en el lugar equivocado. Hacen falta los dos.

## Práctica

### Taller: ISBN de un título

**Materiales.** Un libro real con varios formatos si es posible (o ficticio), calculadora, hoja de cálculo, acceso a la información de la agencia de tu país.

**Tiempo.** Unos 70 minutos.

1. **Recolección (10 min).** Anota todos los ISBN que encuentres en el libro, en la tienda y en un catálogo, con la fecha de consulta.
2. **Verificación (20 min).** Para cada uno, calcula a mano el dígito de control mostrando la suma. Marca correcto o erróneo.
3. **Asignación (15 min).** Crea la hoja con un número por producto. Si el título es ficticio, usa números claramente marcados como inventados.
4. **Cambios hipotéticos (15 min).** Decide, para cinco cambios (cubierta, erratas, capítulo nuevo, precio, tapa dura), si piden ISBN nuevo, con una frase de razón.
5. **Comprobación cruzada (10 min).** Compara los números entre cubierta, créditos y catálogos.

**Entregables.** `isbn-por-formato.md` con la hoja, las sumas y las decisiones.

## Ejercicios

### 1. Calcula el control

Calcula el dígito de control de 978840099010 (ficticio).

**Criterio:** muestra las sumas impar y par. **Solución comentada:** impares 9, 8, 4, 0, 9, 1 suman 31; pares 7, 8, 0, 9, 0, 0 suman 24, por 3 son 72; total 103; resto 3; control 7. El número completo es 9788400990107.

### 2. Detecta la errata

El número 9788400990105 aparece en una etiqueta. Di si es válido.

**Criterio:** aplicas la suma de trece dígitos. **Pista:** compáralo con el ejercicio anterior; el control debe ser 7, así que la suma no es múltiplo de 10.

### 3. Errores que el control no ve

Construye un número válido cambiando dos dígitos vecinos que difieran en 5 en algún ISBN ficticio, y explica por qué pasa la comprobación.

**Criterio:** la suma ponderada cambia en un múltiplo de 10. **Pista:** al intercambiar pesos 1 y 3 en dos dígitos a y b, la suma cambia en 2 por la diferencia entre ellos.

### 4. Decide

Una editorial cambia la imprenta y el papel, con el mismo texto y la misma encuadernación. ¿ISBN nuevo?

**Criterio:** responde según si el producto es intercambiable para quien compra. **Pista:** normalmente no, salvo que el cambio altere lo que se vende o el receptor necesite distinguirlo.

### 5. Plan de bloque

Tienes diez números y un libro con previsión de tres formatos y dos ediciones en tres años. ¿Te alcanzan para un segundo libro con dos formatos?

**Criterio:** cuenta productos. **Solución comentada:** seis del primero y dos del segundo suman ocho; quedan dos para formatos no previstos, y conviene saber ya cómo pedir más.

### Solución comentada de una decisión difícil

Supón que la edición revisada de *Los mapas que mienten* no añade capítulos, sino que reordena tres y corrige un apartado que contenía una afirmación equivocada. ¿Es otra edición? El texto ya no coincide, y alguien que citó la página 140 de la versión anterior no la encontrará en la nueva. Pero no hay capítulos añadidos. La decisión razonable empieza por preguntar qué distingue el comprador y qué distingue la biblioteca. Si la corrección cambia lo que el libro sostiene y la editorial la anunciará como revisada, conviene un número nuevo. Si es una enmienda menor de una frase, puede tratarse como reimpresión corregida con nota. Lo que no es razonable es decidir en silencio: la razón debe quedar escrita para que, cuando alguien pregunte en dos años, se pueda reconstruir.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Un número para tapa dura y blanda | Se cree que identifica la obra | Un número por producto; anotar la relación |
| Se recicla un número antiguo | Se quiere ahorrar | No reutilizar; el anterior sigue en catálogos |
| Dígito de control erróneo en cubierta | Copia a mano sin verificar | Calcular antes de enviar a imprenta y revisar el código de barras |
| Créditos con varios números sin etiqueta | Falta decir qué formato es cada uno | Etiquetar cada ISBN en la página de créditos |
| Número de plataforma usado en otra tienda | Se cree que es propio | Revisar condiciones; asignar número propio si se quiere usar en varios canales |
| Cambio de precio con ISBN nuevo | Se confunde el producto con su oferta | El precio va en metadatos, no en el identificador |

El error de compartir número es el que más daño reparte, porque afecta a pedidos, ventas e informes a la vez, y su corrección obliga a avisar a terceros. El de reutilizar es el que más tarda en desaparecer. Ambos se evitan con la hoja de control.

## Autoevaluación

**1. ¿Qué identifica un ISBN?**

<details><summary>Respuesta</summary>

Un producto editorial concreto: una edición y formato de una publicación. No la obra abstracta ni un ejemplar individual, y no acredita derechos.

</details>

**2. ¿Por qué el ISBN de diez y el de trece del mismo libro terminan en dígitos distintos?**

<details><summary>Respuesta</summary>

Porque al anteponer 978 cambian las posiciones y el método de cálculo, y el control se vuelve a calcular con la regla de trece.

</details>

**3. ¿Qué hace el dígito de control y qué no hace?**

<details><summary>Respuesta</summary>

Detecta los errores de un solo dígito y muchos intercambios, pero no todos, y no comprueba que el número esté asignado al libro correcto.

</details>

**4. ¿Una reimpresión sin cambios pide ISBN nuevo?**

<details><summary>Respuesta</summary>

No. Es el mismo producto. Se puede anotar la reimpresión en la página de créditos o en la hoja de control.

</details>

**5. ¿Qué haces si descubres que dos formatos comparten número?**

<details><summary>Respuesta</summary>

Asignar uno nuevo al que tenga menos historial, actualizar archivo, créditos y ficha, y avisar a los receptores para evitar duplicados.

</details>

**6. ¿Cómo se sabe dónde cortar los guiones?**

<details><summary>Respuesta</summary>

Por los rangos de grupos y titulares que publica la agencia internacional y actualizan las agencias; no se deduce del número solo.

</details>

**7. ¿Qué arriesgas al aceptar el ISBN gratuito de una plataforma?**

<details><summary>Respuesta</summary>

Que figure la plataforma como titular y que el número no pueda usarse en otros canales. Hay que leer sus condiciones vigentes.

</details>

**8. ¿Por qué conviene guardar el ISBN como texto en una hoja de cálculo?**

<details><summary>Respuesta</summary>

Porque una columna numérica puede transformarlo en notación científica o alterar ceros, y entonces se envía un identificador mutilado. Como texto se conserva íntegro.

</details>

**9. ¿Un estuche con tres tomos necesita su propio número?**

<details><summary>Respuesta</summary>

Si se vende como producto aparte, sí, además de los números de cada tomo. Así los pedidos distinguen el conjunto de los volúmenes sueltos.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| ISBN | International Standard Book Number | Identificador de trece dígitos de un producto editorial. |
| Prefijo | GS1 prefix | Primeros tres dígitos, 978 o 979. |
| Grupo de registro | registration group | Elemento que señala país, región o área lingüística. |
| Elemento del titular | registrant element | Parte asignada a quien recibió el bloque. |
| Dígito de control | check digit | Cifra calculada para detectar errores de transcripción. |
| Agencia ISBN | ISBN agency | Organismo que asigna números en un país o región. |
| Producto | product | Unidad que se vende y entrega: edición y formato concretos. |
| Edición | edition | Versión de una publicación distinguible de otras por su contenido o forma. |

## Evidencia y criterio de aceptación

El artefacto es la hoja de ISBN por formato de un título, con los cálculos de control y las decisiones sobre cambios.

Lista de verificación:

- Un número distinto para cada producto.
- Cada dígito de control calculado a mano y correcto.
- La relación entre formatos y ediciones anotada.
- Cinco decisiones sobre cambios, cada una con razón.
- Comparación entre cubierta, créditos y un catálogo, con fecha.
- Los números inventados están marcados como ficticios.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Cálculo | Errores o sin mostrar | Correcto y mostrado | Además explica qué error no detectaría |
| Asignación | Formatos compartidos | Uno por producto | Planifica ediciones futuras y el bloque |
| Decisiones | Sin razones | Razonadas | Distingue casos grises y a quién consultar |

## Límites

No cubre los procedimientos, tarifas o requisitos de cada agencia nacional, que varían y cambian; consulta la de tu país. No trata el ISMN para música notada ni identificadores de obra. Las plataformas pueden no exigir ISBN para ciertos formatos y aplicar sus propios códigos; verificar vigencia. Lo relativo a depósito legal y derechos depende de la ley aplicable y no es asesoría legal.

Si usas un asistente de IA para calcular o redactar la hoja, comprueba cada dígito a mano o con una hoja de cálculo, porque puede fallar en sumas y proponer números verosímiles; declara su uso. No inventes un ISBN para una prueba que alguien pueda confundir con un producto real.

### ¿Puedo poner el ISBN de una edición en la segunda si cambié «poco»?

Depende de si «poco» es algo que un comprador necesita distinguir. Si hay dudas, escribe lo que cambió y consulta a la agencia antes de imprimir.

### ¿El ISBN es obligatorio para publicar?

En muchos contextos no es una obligación legal universal, pero sí un requisito práctico de librerías, distribuidores y bibliotecas. La obligación concreta depende del país y del canal.

### ¿Qué pasa si no tengo presupuesto para más números?

No reutilices uno: es preferible publicar un formato sin ISBN en el canal que no lo exija, o posponerlo, antes que compartir el número de otro producto. Averigua si tu agencia ofrece compra unitaria o bloques mayores.

## Fuentes

- International ISBN Agency, *ISBN Users' Manual*, séptima edición. Qué respalda: estructura, asignación y criterios sobre cambios que piden un nuevo número (oficial, consultada el 2026-12-26 la página del manual; el texto completo no se revisó en esta versión).
- International Organization for Standardization, ISO 2108, Information and documentation, International Standard Book Number (ISBN). Qué respalda: la definición normativa del identificador (sugerida, no consultada en esta versión).
- International ISBN Agency, rangos de grupos y titulares publicados. Qué respalda: la posición de los guiones (sugerida, no consultada en esta versión).
- Agencia del ISBN de tu país. Qué respalda: requisitos, tarifas y orientación en casos límite (sugerida, no consultada en esta versión).
- GS1, especificaciones generales. Qué respalda: la relación entre el número de producto y el código de barras (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

El ISBN reaparece en Metadatos para librerías y distribuidores, en Metadatos en EPUB y PDF y en el Simulador: corregir un feed ONIX defectuoso, donde un dígito erróneo es una de las fallas sembradas. Su relación con la identificación de personas y de productos se completa en ISNI, GTIN y códigos de barras.

El siguiente paso es ISSN, DOI, ORCID y otros identificadores. Allí verás que no todo lo que se publica es un libro: una revista, un artículo y una persona autora necesitan llaves distintas. Guarda tu hoja; te servirá para contrastar qué se identifica en cada caso.

---

<div align="center">

**[← Clase 27.01](../../27/01/README.md) · [📘 Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 27.03 →](../../27/03/README.md)**

[⏮ Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [Bloque 28 ⏭](../../../partes/28-publicacion-cientifica-y-editorial-academica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
