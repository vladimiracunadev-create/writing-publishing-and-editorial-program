<div align="center">

# 📗 Clase 27.22 — Simulador: corregir un feed ONIX defectuoso

**Bloque 27 · Metadatos, identificadores y descubribilidad · clase 22 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 27.21](../../27/21/README.md) · [📘 Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 28.01 (otro bloque) →](../../28/01/README.md)**

[⏮ Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [Bloque 28 ⏭](../../../partes/28-publicacion-cientifica-y-editorial-academica.md)

</div>

---

**Roles que más usan esta parte:** [Redactor/a y copywriter](../../../roles/redactor-copywriter.md) · [Indexador/a y documentalista](../../../roles/indexador-documentalista.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md) · [Especialista en metadatos e ONIX](../../../roles/especialista-metadatos-onix.md) · [Bibliotecario/a y catalogador/a](../../../roles/bibliotecario-catalogador.md)

## Antes de empezar

Es la última clase del bloque y funciona como un simulacro. Has leído registros ONIX, has auditado fichas, has preparado productos para distribución y has construido una ficha multicanal. Ahora el problema llega al revés: alguien te envía un archivo ya hecho y tiene errores.

El caso es ficticio. Trabajas en la distribuidora Norte Libros. La editorial Ventana Norte envía un feed ONIX con un producto, la edición electrónica de *Cartas desde el faro*, de Lucía Arbó. El sistema lo rechaza en parte y acepta otra parte con datos raros. Te piden que lo corrijas hoy. El archivo contiene cinco fallos sembrados: un ISBN con un dígito erróneo, un precio sin moneda, una fecha imposible, una clasificación inexistente y una afirmación de accesibilidad sin sustento.

Vas a producir `feed-corregido.xml` y `informe-correcciones.md`, con cada error, su causa probable, su efecto en un canal y la corrección.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Leer la estructura de un registro ONIX 3.0 y localizar cada dato en su bloque.
2. Distinguir los errores que detecta una validación de los que solo detecta una revisión de significado.
3. Explicar qué efecto produce cada fallo en una tienda, una distribuidora o ante una persona lectora.
4. Corregir solo con fuentes y dejar retenido lo que no se puede sostener.
5. Redactar un informe de correcciones que otra persona pueda verificar.
6. Proponer controles que eviten que cada error se repita.

## Por qué importa

Un feed es un conducto. Lo que entra mal se reproduce en todos los sistemas que lo leen, a veces en minutos. Y corregir un feed tiene sus propias trampas: arreglar un síntoma que no se entiende, inventar un valor para que el archivo pase o cambiar en tu sistema algo que el remitente volverá a sobrescribir mañana.

La habilidad que se practica aquí es la del diagnóstico. No se trata de hacer que desaparezcan los mensajes de error, sino de que los datos sean ciertos.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Estructura ONIX | Bloques y códigos con significado | Saber dónde está cada dato |
| Validación | Comprueba forma, no verdad | No basta con que pase |
| Fuente de verdad | Ficha maestra y documentos | Impide inventar valores |
| Efecto en canal | Cada fallo daña algo concreto | Ordena la urgencia |
| Informe | Causa, cambio y prueba | Permite revisar y prevenir |

## La idea, paso a paso

### Cómo está organizado un mensaje ONIX

Un mensaje ONIX es un archivo XML. Tiene una **cabecera**, con quién envía y cuándo, y uno o varios **productos**. Cada producto lleva una referencia propia del remitente, un tipo de notificación, identificadores y varios bloques: la descripción del producto, el material de acompañamiento como textos e imágenes, la información de publicación y la de suministro.

Este es el archivo defectuoso. Usa los nombres largos de etiqueta de ONIX 3.0; los datos, incluido el ISBN, son ficticios, y está recortado a lo necesario para el ejercicio.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<ONIXMessage release="3.0" xmlns="http://ns.editeur.org/onix/3.0/reference">
  <Header>
    <Sender><SenderName>Ventana Norte</SenderName></Sender>
    <SentDateTime>20270301</SentDateTime>
  </Header>
  <Product>
    <RecordReference>ventananorte.example-0002</RecordReference>
    <NotificationType>03</NotificationType>
    <ProductIdentifier>
      <ProductIDType>15</ProductIDType>
      <IDValue>9789569990053</IDValue>
    </ProductIdentifier>
    <DescriptiveDetail>
      <ProductComposition>00</ProductComposition>
      <ProductForm>ED</ProductForm>
      <ProductFormDetail>E101</ProductFormDetail>
      <ProductFormFeature>
        <ProductFormFeatureType>09</ProductFormFeatureType>
        <ProductFormFeatureValue>04</ProductFormFeatureValue>
      </ProductFormFeature>
      <ProductFormFeature>
        <ProductFormFeatureType>09</ProductFormFeatureType>
        <ProductFormFeatureValue>15</ProductFormFeatureValue>
      </ProductFormFeature>
      <TitleDetail>
        <TitleType>01</TitleType>
        <TitleElement>
          <TitleElementLevel>01</TitleElementLevel>
          <TitleText>Cartas desde el faro</TitleText>
        </TitleElement>
      </TitleDetail>
      <Contributor>
        <ContributorRole>A01</ContributorRole>
        <PersonName>Lucía Arbó</PersonName>
      </Contributor>
      <Language>
        <LanguageRole>01</LanguageRole>
        <LanguageCode>spa</LanguageCode>
      </Language>
      <Subject>
        <SubjectSchemeIdentifier>10</SubjectSchemeIdentifier>
        <SubjectCode>FIC999999</SubjectCode>
      </Subject>
    </DescriptiveDetail>
    <PublishingDetail>
      <Publisher>
        <PublishingRole>01</PublishingRole>
        <PublisherName>Ventana Norte</PublisherName>
      </Publisher>
      <PublishingStatus>02</PublishingStatus>
      <PublishingDate>
        <PublishingDateRole>01</PublishingDateRole>
        <Date dateformat="00">20270230</Date>
      </PublishingDate>
    </PublishingDetail>
    <ProductSupply>
      <SupplyDetail>
        <Supplier>
          <SupplierRole>01</SupplierRole>
          <SupplierName>Ventana Norte</SupplierName>
        </Supplier>
        <ProductAvailability>10</ProductAvailability>
        <Price>
          <PriceType>02</PriceType>
          <PriceAmount>9.00</PriceAmount>
        </Price>
      </SupplyDetail>
    </ProductSupply>
  </Product>
</ONIXMessage>
```

### Leer el mensaje sin memorizarlo

Recorre el archivo de arriba abajo con una pregunta por bloque. En la cabecera: quién lo envía y cuándo. En el producto: qué registro es (`RecordReference`) y qué hace este envío con él (`NotificationType`). En el identificador: qué tipo (`ProductIDType`, 15 es ISBN-13) y qué valor. En `DescriptiveDetail`: qué es el objeto. En `PublishingDetail`: quién lo publica y en qué situación. En `ProductSupply`: quién lo sirve y a qué precio.

La **referencia del registro** es estable: identifica esta ficha en el sistema del remitente y sirve para que las actualizaciones encuentren el registro anterior. No la cambies al corregir, o el receptor creará un producto nuevo y dejará el viejo con sus errores.

El **tipo de notificación** dice cómo tratar el envío. En la lista consultada, el 01 es un aviso temprano, el 02 un aviso anticipado confirmado, el 03 una notificación confirmada en la publicación, el 04 una actualización parcial por bloques y el 05 una baja del registro. El 03 está pensado para el momento de la publicación o después, normalmente con el libro en la mano. Aquí el archivo dice 03 para un libro que todavía no está publicado, algo que conviene consultar con el remitente. No entra en los cinco fallos sembrados: es una duda que un buen informe recoge.

Fíjate también en la diferencia entre enviar un registro completo y un 04. Con los tipos habituales, el registro que llega sustituye al anterior entero, de modo que un archivo recortado puede borrar lo que no repite. Con una actualización parcial solo se reemplazan los bloques enviados. Antes de mandar una corrección, confirma qué espera el receptor.

### Los niveles de comprobación

![Cuatro niveles de comprobación de un feed, desde la sintaxis XML hasta la correspondencia con el libro real](../../../assets/diagramas/clases/27-22-2.svg)

Las capas muestran que cada comprobación ve una cosa distinta. Sostiene que aprobar la validación contra el esquema es necesario e insuficiente. Deja de valer como orden rígido: a veces una revisión del significado descubre antes que el validador un elemento mal puesto. Lo que no cambia es que ningún programa te dirá si la accesibilidad declarada es verdad.

Un archivo puede estar **bien formado** (las etiquetas abren y cierran) y no ser **válido** respecto al esquema. Puede ser válido y contener un ISBN con dígito erróneo, una fecha inexistente escrita como ocho cifras o un código de materia que no está en la lista, porque el esquema comprueba sobre todo la estructura y los tipos, no todas las reglas de negocio ni la verdad de lo declarado. La moneda, por ejemplo, puede declararse por defecto en la cabecera, así que un precio sin ella no es necesariamente un error de esquema.

### El método completo

![Secuencia de seis pasos: guardar copia, comprobar estructura, revisar significado, explicar el efecto, corregir en origen y volver a comprobar](../../../assets/diagramas/clases/27-22-1.svg)

La secuencia resume la jornada de trabajo en seis pasos. Se ve que la comprobación de estructura precede a la de significado, y que explicar el efecto va antes de corregir: si no puedes decir qué daño causa un valor, probablemente aún no lo entiendes. Sostiene que el archivo recibido se conserva y que el trabajo se cierra con una verificación, no con el envío. Deja de valer ante un daño en curso, donde primero se bloquea la oferta y después se sigue la secuencia con calma.

### Los códigos son el idioma del mensaje

Buena parte de lo que parece jerga en un feed son códigos de listas publicadas y versionadas. `ProductForm` ED indica un producto digital descargable y el detalle E101, el formato EPUB. `ProductComposition` 00 señala un producto de un solo elemento. `TitleType` 01 es el título distintivo del producto y `TitleElementLevel` 01, el nivel del producto. `ContributorRole` A01 es autoría. `LanguageRole` 01 es el idioma del texto y `spa`, el español.

En publicación, el estado 02 significa próximo y la fecha con función 01 es la de publicación. En suministro, el proveedor con función 01 es la editorial que sirve a revendedores, y la disponibilidad 10, aún no disponible.

No te fíes de tu memoria, tampoco de esta lista, al corregir un archivo real: abre la lista de la entrega que use el receptor. Un código puede haber sido añadido, desaconsejado o redefinido. Cuando no sepas qué significa uno, búscalo antes de tocar nada; cuando lo encuentres, anota el significado junto al hallazgo en el informe, para que quien lo lea no tenga que repetir la búsqueda.

### Qué no está sembrado y conviene mirar

Un buen diagnóstico no se detiene en lo que te han anunciado. Recorre el archivo una vez más buscando ausencias. No hay nombre ordenado de la autora, que algunos receptores usan para clasificar. No hay texto descriptivo ni imagen de cubierta. No hay territorio de venta ni derechos. No se declara si el archivo lleva protección técnica. La fecha de envío es anterior a la publicación, lo que refuerza la duda sobre el tipo de notificación.

Ninguna de esas ausencias es necesariamente un error: depende de lo que exija el acuerdo y de que el fragmento está recortado. Anótalas en un apartado distinto, como observaciones, y no las mezcles con los fallos confirmados. Si las presentas como errores, el remitente perderá confianza en los cinco que sí lo son.

### Antes de tocar: guardar y situar

Copia el archivo recibido sin modificarlo. Anota cuándo llegó, de quién y qué dijo tu sistema al cargarlo. Los mensajes de rechazo son pistas, no diagnósticos: un sistema puede decir «producto duplicado» cuando en realidad el ISBN está mal escrito.

Identifica la **fuente de verdad** para cada dato: la ficha maestra del remitente, el archivo EPUB, el contrato. En la distribuidora no eres la fuente de los datos de la editorial: puedes detectar, proponer y retener, pero el valor correcto lo confirma quien lo decide. Esta distinción evita el peor resultado, un valor que parece bien y que nadie autorizó.

### Error 1: el ISBN

El valor es 9789569990053. Los doce primeros dígitos son 978956999005. Las posiciones impares, 9, 8, 5, 9, 9 y 0, suman 40; las pares, 7, 9, 6, 9, 0 y 5, suman 36 y por tres dan 108. El total es 148, el resto entre 10 es 8 y el dígito de control es 2. El número declarado termina en 3: es inválido.

**Causa probable.** Un tecleo. Pero no la des por segura: puede haber un error en otro dígito, y entonces corregir el último produce un número válido que pertenece a otro producto o a ninguno. El dígito de control detecta que algo está mal, no dice qué.

**Efecto.** Muchos sistemas rechazan el número. Si lo aceptan, el pedido y la existencia se enlazan a una referencia que no coincide con el archivo real, y la tienda puede crear una ficha duplicada.

**Corrección.** Consultar la asignación del remitente. En la ficha maestra del EPUB consta 9789569990052. Se sustituye por ese valor y se anota la fuente. No se escribe ningún número porque «da válido».

### Error 2: el precio sin moneda

El bloque de precio tiene tipo 02 e importe 9.00 y ninguna moneda. En la lista consultada, el tipo 02 es precio recomendado con impuestos incluidos.

**Causa probable.** El remitente confiaba en una moneda por defecto que no escribió, o el campo se perdió al exportar.

**Efecto.** El receptor no sabe si son 9 unidades de su moneda o de otra. Puede rechazar el precio o, peor, asumir la suya y vender a un importe equivocado.

**Corrección.** Preguntar la moneda y el territorio, y añadir el código de moneda. Para el ejercicio, la ficha maestra dice que la venta es en el país de la editorial. Como el caso no sitúa a la editorial en ningún país, escribimos el marcador `MONEDA-POR-CONFIRMAR`, que en un envío real se sustituye por el código de tres letras de la moneda según la norma ISO 4217. No envíes un marcador. Añade también el territorio del precio si aplica, y revisa si el tipo de precio es el que la editorial quiere: en algunos países el precio de un libro es fijo y le correspondería otro tipo.

### Error 3: la fecha imposible

La fecha de publicación dice 20270230, con formato 00, es decir, año, mes y día. Febrero no tiene día 30.

**Causa probable.** Una fórmula que sumó días a un fin de mes sin controlar, o un tecleo de la fecha prevista.

**Efecto.** El receptor la rechaza, la vacía o la convierte en otra fecha, por ejemplo en marzo, sin avisar. Las preventas y el orden de novedades se calculan mal.

**Corrección.** Preguntar la fecha. El calendario de la editorial para la edición electrónica dice 10 de mayo de 2027, igual que la tapa blanda: 20270510. No la cambies por 28 de febrero porque sea «lo más cercano»: sería inventar un dato con apariencia de correcto. Con la fecha futura, revisa el tipo de notificación: un registro anticipado no debería decir que está confirmado en publicación.

### Error 4: la clasificación inexistente

El código `FIC999999`, con esquema 10, que corresponde a BISAC, se inventó para este ejercicio. En un caso real, confirmas la existencia del código en la lista vigente del organismo que mantiene el esquema, y no en la memoria.

**Causa probable.** Un valor de relleno, un error de copia o un código retirado.

**Efecto.** El libro puede quedar sin categoría, o en una genérica, o rechazarse. Quien explore la sección de novela juvenil no lo verá.

**Corrección.** La ficha maestra dice «novela juvenil» en lenguaje claro. Se busca en la lista vigente el código que describe ficción juvenil y el más específico que el libro justifica, y se anota la edición de la lista y la fecha. Si no tienes acceso a la lista, no escribas un código de memoria: retira el elemento o déjalo en manos del remitente y señálalo. Para que el ejemplo corregido sea legible, usaremos el prefijo `JUV` con un marcador que también debes sustituir.

### Error 5: la accesibilidad sin sustento

El archivo declara, con el tipo de característica 09, los valores 04 y 15. En la lista consultada, 04 significa que cumple EPUB Accessibility 1.1 y 15 que ofrece descripciones alternativas textuales completas.

**Causa probable.** Se copió la plantilla de otro producto, o se marcó «lo que debería».

**Efecto.** Una tienda o un centro educativo presenta el libro como accesible. Quien lo compra descubre que no lo es. Es el error con daño más directo a personas y el que más cuesta reparar en confianza.

**Corrección.** Revisar la evidencia. El registro de inspección del EPUB, que viste en el proyecto, anota índice navegable, orden de lectura y un mapa con descripción breve, y ninguna evaluación de conformidad. Se sustituye la declaración por los valores que la evidencia sostiene: navegación por tabla de contenidos (11), orden de lectura único (13) y descripciones alternativas breves (14). Se retiran 04 y 15. Si no hubiera inspección, el valor adecuado sería declarar que se desconoce (08). No se declara conformidad sin evaluación y sin identificar quién la hizo.

### El archivo corregido, fragmento a fragmento

Estas son las partes que cambian. Los marcadores señalan lo que requiere el dato real antes de cualquier envío.

```xml
<NotificationType>02</NotificationType>
<IDValue>9789569990052</IDValue>

<ProductFormFeature>
  <ProductFormFeatureType>09</ProductFormFeatureType>
  <ProductFormFeatureValue>11</ProductFormFeatureValue>
</ProductFormFeature>
<ProductFormFeature>
  <ProductFormFeatureType>09</ProductFormFeatureType>
  <ProductFormFeatureValue>13</ProductFormFeatureValue>
</ProductFormFeature>
<ProductFormFeature>
  <ProductFormFeatureType>09</ProductFormFeatureType>
  <ProductFormFeatureValue>14</ProductFormFeatureValue>
</ProductFormFeature>

<SubjectCode>JUV-POR-CONFIRMAR</SubjectCode>
<Date dateformat="00">20270510</Date>

<Price>
  <PriceType>02</PriceType>
  <PriceAmount>9.00</PriceAmount>
  <CurrencyCode>MONEDA-POR-CONFIRMAR</CurrencyCode>
</Price>
```

El 02 del tipo de notificación indica un aviso anticipado confirmado, que corresponde a un libro aún no publicado según la lista de tipos de notificación; verifícalo en la versión vigente. Los marcadores `JUV-POR-CONFIRMAR` y `MONEDA-POR-CONFIRMAR` hacen visible lo pendiente. Un archivo con marcadores **no se envía**: es un borrador de trabajo.

### Entender antes de corregir

![Cuatro cuadrantes que cruzan si se entiende el error con si se tiene la fuente del valor correcto](../../../assets/diagramas/clases/27-22-3.svg)

El cuadro cruza comprensión y fuente. Sostiene que solo en un cuadrante es legítimo corregir sin más, y que en los demás hay que pedir, estudiar o retener. Deja de valer ante urgencias con daño activo, como un precio que ya se está cobrando mal: entonces se retira o bloquea la oferta, que no requiere saber el valor correcto, y se investiga después.

La tentación de «arreglar» lo que no se entiende es fuerte cuando el validador insiste. Borrar el elemento que da error suele hacer desaparecer el mensaje y también la información.

### Error a error, ¿qué control lo habría evitado?

Cada fallo del archivo señala un punto del proceso sin protección. El ISBN erróneo pide una validación del dígito en el momento de dar de alta el producto, y que el número se copie desde el registro de asignación en lugar de teclearse. El precio sin moneda pide que el campo de moneda sea obligatorio siempre que haya importe, aunque exista una moneda por defecto. La fecha imposible pide un campo de tipo fecha, que no admita texto, y un aviso si la publicación anunciada ya ha pasado.

La clasificación inexistente pide una lista cerrada en la entrada, actualizada cuando cambie la edición del esquema, de modo que nadie pueda escribir un código libre. La accesibilidad sin sustento pide una regla distinta: el campo solo se puede rellenar si hay un registro de inspección del mismo archivo y la misma versión, con nombre y fecha. Ningún programa juzgará si la descripción de un mapa es útil, pero sí puede impedir que se declare algo sin que nadie haya mirado.

Proponer controles forma parte de la corrección. Sin ellos, el informe resuelve el archivo de hoy y deja intacta la causa. Preséntalos como sugerencias concretas y proporcionadas: una editorial de dos personas quizá no monte un sistema, pero sí puede añadir una fórmula a su hoja y una casilla de «inspección adjunta».

### Cuando el archivo es grande

El ejercicio tiene un producto. Un feed real puede traer miles. El método es el mismo, pero cambia el orden de trabajo. Primero mira el informe del validador y agrupa los mensajes por tipo, porque doscientos mensajes iguales suelen ser un solo problema. Después aplica reglas automáticas a todos los registros: dígito de control, fechas posibles, precio con moneda, códigos en lista. Revisa a mano una muestra de los que pasaron, porque las reglas no ven la verdad.

Decide también qué hacer con los registros dudosos: cargar los correctos y retener los demás suele ser mejor que rechazar todo el envío, siempre que tu sistema lo permita y avises de cuáles quedan fuera. Envía al remitente la lista con la referencia de registro, el campo y el valor, para que pueda corregir en origen sin adivinar.

### Cómo se construye un efecto verosímil

Explicar el efecto de un fallo no es adivinar el comportamiento de un sistema que no conoces. Se razona en tres pasos. Primero, qué necesita el receptor de ese dato: identificar, cobrar, ordenar por fecha, clasificar o informar a quien compra. Segundo, qué puede hacer cuando el dato no sirve: rechazar el registro, ignorar el elemento, sustituirlo por un valor propio o aceptarlo tal cual. Tercero, quién nota cada una de esas salidas y cuándo.

El rechazo es la salida menos mala, porque se ve. La aceptación silenciosa es la peor, porque el error aparece semanas después en boca de una persona lectora o de una librería. Escribe el efecto en condicional y señala cuál sería el peor caso: «si la tienda acepta el precio sin moneda y asume la suya, vendería a un importe no autorizado». Esa frase basta para justificar la prioridad sin afirmar lo que no has comprobado.

Cuando tengas acceso al destino, verifica y sustituye la hipótesis por la observación. El informe gana valor si distingue las dos.

### Priorizar

No todos los errores urgen igual. Primero, los que pueden causar un daño inmediato a alguien: la accesibilidad falsa y el precio. Después, los que impiden identificar el producto: el ISBN, sin el cual el resto no se enlaza. Luego la fecha y la materia. En la práctica, corrige el ISBN pronto porque de él dependen las consultas, pero no publiques nada hasta que accesibilidad y precio estén resueltos.

### Volver a comprobar

Comprueba que el XML está bien formado y valida contra el esquema de ONIX que use tu receptor, en la versión que declara el archivo. Vuelve a calcular el dígito de control. Revisa la fecha en un calendario, la materia en la lista, el precio con la ficha y la accesibilidad contra el registro de inspección. Compara el archivo nuevo con el recibido, línea a línea, para asegurarte de que solo cambió lo previsto.

Después de enviar, mira cómo quedó en el destino. Y comprueba que la editorial corrigió en su sistema, porque si no, mañana te llegará otra vez el original.

### El informe

Por cada error: ubicación, valor recibido, por qué es un error, efecto en un canal concreto, valor propuesto, fuente, quién confirma, estado. Añade un apartado de controles para prevenirlo y otro de dudas abiertas, como el tipo de notificación y el tipo de precio.

El informe se escribe para quien envió el archivo. Sin reproches: «en el precio falta el código de moneda; ¿cuál corresponde?» es útil. «Mandaron el precio mal» no lo es.

### Comunicar mientras corriges

Un feed defectuoso genera espera: la editorial quiere ver su libro cargado y la librería pregunta. Di pronto qué está retenido, por qué y qué necesitas. Una respuesta breve con los campos concretos y una hora para la siguiente noticia evita correos cruzados. No prometas una fecha de carga que depende de datos que aún no tienes.

Deja registro de cada confirmación, con quién la dio y cuándo. Una respuesta por teléfono se resume después en un mensaje: «según hablamos, la moneda es la del país y la fecha es el 10 de mayo; si no es así, avisa antes de las cuatro». Si mañana alguien discute el dato, tendrás de dónde salió.

### Cuándo dar el archivo por corregido

Fija las condiciones de cierre antes de empezar a editar. El archivo está corregido cuando no contiene marcadores, cada valor cambiado tiene una fuente y un nombre detrás, lo que no se pudo confirmar se ha retirado y anotado, el XML está bien formado, la validación disponible no informa errores y la comparación con el original muestra solo los cambios previstos. Y el trabajo entero está cerrado cuando además has visto el dato en el destino.

Si al final del día falta una de esas condiciones, dilo con precisión. «Corregidos cuatro de cinco; la materia está retirada a la espera de la editorial; pendiente de verificar en destino mañana» es un estado que cualquiera puede retomar. «Casi listo» no lo es. Quien releve tu turno debe poder continuar leyendo solo el informe, sin reconstruir la conversación ni preguntarte qué querías decir con cada cambio. Esa es la prueba más exigente de que el informe está completo, y puedes hacerla pidiendo a un compañero que te explique el estado del archivo a partir de tus notas.

## Ejemplo guiado

### Caso: la jornada de diagnóstico

Todo es ficticio. A las nueve guardas el archivo original y el mensaje de rechazo, que dice solo que un producto tiene un identificador no válido. Calculas el dígito y confirmas el fallo. No lo corriges todavía.

A las diez recorres el resto y marcas los otros cuatro hallazgos, además de la duda sobre el tipo de notificación. Escribes un correo único a la editorial, no cinco:

> «Antes de cargar Cartas desde el faro (referencia ventananorte.example-0002) necesito confirmar: el ISBN declarado no pasa el dígito de control (¿es 9789569990052?); el precio no tiene moneda; la fecha 20270230 no existe; el código de materia FIC999999 no lo encontramos; y la accesibilidad declara conformidad y descripciones completas, ¿existe informe? Mientras, retenemos la publicación».

A mediodía responden: el ISBN es el que propones, moneda del país, fecha 10 de mayo, materia juvenil que consultarán, y no hay informe de conformidad. Envían el registro de inspección.

A las dos corriges con lo confirmado. La moneda ya viene con su código real, así que sustituyes el marcador. La materia no ha llegado: decides, con la editorial, enviar sin el elemento de materia y completarlo mañana. Lo anotas en el informe como pérdida temporal. No dejas el marcador.

A las tres validas, comparas líneas, envías como actualización con la misma referencia de registro y, a la mañana siguiente, verificas en el destino. El precio y la fecha se ven bien; la accesibilidad muestra las tres funciones.

Antes y después: un archivo con cinco afirmaciones falsas o incompletas pasó a uno con datos confirmados y una ausencia declarada. El informe propone tres controles para la editorial: cálculo del dígito al asignar, fecha elegida con selector de calendario y ninguna declaración de accesibilidad sin archivo de inspección asociado.

### Caso breve: el mismo archivo dos veces

Una semana después llega otra actualización de la editorial, idéntica al original defectuoso. Su sistema no se corrigió. Tienes el informe: comparas, detectas que es la versión antigua, no la cargas y respondes con la referencia y los cambios ya confirmados. Si la hubieras aceptado, habrías borrado tus correcciones. Esta es la razón por la que el origen importa más que el archivo.

### Caso para pensar: el error que no estaba en la lista

Supón, también de forma ficticia, que al verificar en el destino descubres que la autora figura como «Arbo, Lucia», sin tildes. El feed corregido las llevaba. No es uno de los fallos sembrados ni un error del archivo: puede ser cómo el receptor almacena o muestra los caracteres.

El diagnóstico sigue el mismo método. Guarda una captura, comprueba que tu archivo declara la codificación UTF-8 y contiene las tildes, y pregunta al responsable del sistema receptor si convierte caracteres. No cambies el nombre en tu archivo para adaptarlo. Anota la incidencia con la referencia del registro y haz seguimiento. Si la causa estuviera en tu lado, por ejemplo una exportación que perdió la codificación, la corrección iría al proceso y habría que revisar todos los registros enviados desde entonces, no solo este.

La lección es que verificar en destino no sirve solo para confirmar tus arreglos. Es la única forma de ver lo que ocurre después de que el archivo sale de tus manos.

## Práctica

### Simulador: tu feed

**Materiales.** El fragmento defectuoso de esta clase, copiado en un archivo; un editor de texto; una hoja para el cálculo del dígito; los documentos ficticios que tú redactes como fuentes (ficha, calendario, inspección). Opcional, un validador XML.

**Tiempo.** Unas dos horas.

1. **Preparar fuentes (20 min).** Escribe la ficha maestra ficticia y el registro de inspección que usarás.
2. **Localizar (25 min).** Sin mirar la solución, marca los errores y las dudas.
3. **Explicar (20 min).** Efecto en un canal para cada uno.
4. **Corregir (25 min).** `feed-corregido.xml` sin marcadores: decide qué hacer con lo que no puedas sostener.
5. **Comprobar (15 min).** XML bien formado, cálculo, comparación línea a línea.
6. **Informar (15 min).** `informe-correcciones.md`.

**Entregables.** Los dos archivos y la lista de controles propuestos.

**Variante en pareja.** Una persona siembra dos errores nuevos en la copia corregida; la otra los busca.

## Ejercicios

### 1. Calcula

Comprueba 9789569990045.

**Criterio:** sumas 40 y 105, total 145, control 5, válido. **Pista:** pesos 1 y 3 alternos desde la izquierda.

### 2. Válido pero falso

Escribe dos cambios que dejen el XML válido y los datos falsos.

**Criterio:** ninguno altera etiquetas; explicas qué comprobación lo detectaría. **Solución comentada:** una fecha posible pero equivocada o un precio con moneda y cifra errónea; solo los detecta la comparación con la fuente.

### 3. Efecto por canal

Para el precio sin moneda, describe el efecto en una tienda, en la distribuidora y en la persona compradora.

**Criterio:** tres efectos distintos y verosímiles, sin afirmar el comportamiento de un sistema concreto. **Pista:** incluye el rechazo y la suposición silenciosa.

### 4. Sin fuente

La editorial no responde sobre la accesibilidad y hay prisa. ¿Qué envías?

**Criterio:** declaras que se desconoce o retiras las afirmaciones y explicas por qué; no mantienes las originales. **Pista:** la urgencia no crea evidencia.

### 5. Control preventivo

Propón un control automático para cada uno de los cinco errores y di cuál no puede automatizarse del todo.

**Criterio:** cuatro controles y una explicación sobre la accesibilidad. **Solución comentada:** se puede exigir que exista un informe asociado, pero no juzgar automáticamente su verdad.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| El archivo valida y sigue mal | Se confundió estructura con verdad | Revisar significado contra la fuente |
| Se «corrigió» el último dígito del ISBN | Se confió en que sea el único fallo | Pedir el número asignado |
| Producto duplicado tras corregir | Cambió la referencia de registro | Conservar la referencia y enviar actualización |
| La fecha nueva es inventada | Se eligió la más cercana | Confirmar con el calendario del remitente |
| Los errores vuelven | No se corrigió el origen | Informar y pedir el cambio en su sistema |
| Marcadores enviados | No se revisó el archivo final | Buscar marcadores antes de enviar |

El error de actitud más grave es hacer pasar el archivo. Quien borra, inventa o ajusta para que no haya mensajes entrega un archivo limpio y falso, que ya nadie mirará.

## Autoevaluación

**1. ¿Qué diferencia un XML bien formado de uno válido?**

<details><summary>Respuesta</summary>

Bien formado cumple la sintaxis de XML; válido además respeta el esquema de elementos y orden de ONIX.

</details>

**2. ¿Por qué el dígito de control no basta para corregir un ISBN?**

<details><summary>Respuesta</summary>

Porque indica que algo falla, no cuál dígito. El número correcto lo confirma el registro de asignación.

</details>

**3. ¿Qué pasa si cambias `RecordReference` al corregir?**

<details><summary>Respuesta</summary>

El receptor puede crear un registro nuevo y conservar el antiguo con sus errores.

</details>

**4. ¿Qué haces si un precio está mal y se está vendiendo?**

<details><summary>Respuesta</summary>

Detener o bloquear la oferta según lo que permita el canal, avisar al remitente y confirmar el valor antes de reactivar.

</details>

**5. ¿Por qué no sirve «lo que debería tener» en accesibilidad?**

<details><summary>Respuesta</summary>

Porque la declaración describe el archivo real; las personas deciden confiando en ella.

</details>

**6. ¿Qué compruebas al terminar además de validar?**

<details><summary>Respuesta</summary>

Dígito, fecha, materia en la lista, precio con moneda, evidencia de accesibilidad, diferencias línea a línea y el dato en el destino.

</details>

**7. ¿Qué incluye el informe por cada error?**

<details><summary>Respuesta</summary>

Ubicación, valor recibido, razón, efecto, valor nuevo, fuente, quién confirma y estado.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Feed | feed | Archivo de datos enviado de un sistema a otro. |
| Esquema | schema | Definición de la estructura que un XML debe cumplir. |
| Referencia de registro | record reference | Clave estable del remitente para un producto. |
| Tipo de notificación | notification type | Código que indica cómo tratar el registro. |
| Dígito de control | check digit | Último dígito, calculado, que detecta errores de escritura. |
| Lista de códigos | codelist | Valores permitidos para un elemento, publicados por versiones. |
| Marcador de posición | placeholder | Texto provisional que debe sustituirse antes de enviar. |

## Evidencia y criterio de aceptación

El artefacto es un feed ONIX corregido más un informe con cada error, su causa y su corrección.

Lista de verificación:

- El archivo original se conserva intacto.
- Los cinco errores están localizados y explicados con su efecto.
- El ISBN corregido está confirmado por una fuente y pasa el cálculo.
- El precio tiene moneda real, y la fecha existe y está confirmada.
- La materia está confirmada o retirada y anotada.
- La accesibilidad declarada coincide con la evidencia.
- No quedan marcadores; el XML está bien formado y se validó contra el esquema cuando se dispone de él.
- El informe propone controles preventivos.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Diagnóstico | Faltan errores | Los cinco localizados | Además las dudas adicionales razonadas |
| Corrección | Valores inventados | Con fuente | Lo no sostenible retenido y explicado |
| Informe | Lista de cambios | Causa y efecto | Controles y seguimiento en destino |

## Límites

El fragmento es pedagógico y está recortado: un producto real suele necesitar más elementos, como textos, territorios y derechos de venta, y puede exigir otro orden o detalle según la versión y el receptor. No sustituye la especificación ni las guías de implantación. Las listas de códigos cambian por entregas; anota la que uses. El código BISAC corresponde a una lista con sus propias condiciones de uso.

La obligación de declarar accesibilidad y las reglas de precios dependen de la ley aplicable; no es asesoría legal. Los ISBN son ficticios y no deben usarse.

Si usas inteligencia artificial para leer o corregir un feed, comprueba cada cambio contra una fuente: puede inventar códigos o reparar la sintaxis alterando datos. Declara su uso y no subas archivos con condiciones comerciales a servicios sin permiso. En accesibilidad, entrega el informe en un formato legible y sin depender del color.

### ¿Tengo que corregir yo o devolverlo?

Depende del acuerdo. En general conviene que quien decide el dato lo corrija en su origen. Tu papel como receptor es detectar, explicar, proteger a quien compra y comprobar.

### ¿Y si no tengo un validador?

Comprueba al menos que el XML está bien formado, abriéndolo con un programa que interprete XML, y revisa el orden de los elementos contra la especificación. Declara en el informe que no se validó contra el esquema. No afirmes que el archivo «valida» si nadie lo ha validado.

### ¿Puedo practicar con un feed real de mi trabajo?

Solo si tienes permiso, sobre una copia, sin enviarla y retirando antes las condiciones comerciales y los datos de personas que no necesites. Para aprender el método, el archivo ficticio es suficiente y no arriesga nada.

### ¿Qué hago si el remitente insiste en mantener un dato que creo falso?

Explica la evidencia que tienes y qué daño puede causar, por escrito y sin reproches, y eleva la decisión a quien tenga autoridad en tu organización. No publiques una afirmación de accesibilidad que sabes sin sustento ni la cambies a escondidas por otra: retén el registro o publica sin esa declaración si el acuerdo lo permite, y deja constancia de la razón.

## Fuentes

- EDItEUR, especificación ONIX para libros 3.0 (nombres de referencia). Qué respalda: la estructura de mensaje, producto, bloques y elementos usados en el fragmento (sugerida, no consultada en esta versión; valida el archivo contra el esquema oficial).
- EDItEUR, lista de códigos 196, detalles de accesibilidad, emisión 75 (https://ns.editeur.org/onix/en/196). Qué respalda: los valores 04, 08, 11, 13, 14 y 15 (oficial, consultada el 2026-12-26).
- EDItEUR, lista de códigos 1, tipos de notificación (https://ns.editeur.org/onix/en/1). Qué respalda: el significado de los códigos 01 a 05 (oficial, consultada el 2026-12-26).
- EDItEUR, lista de códigos 58, tipos de precio (https://ns.editeur.org/onix/en/58). Qué respalda: el significado del tipo 02 (oficial, consultada el 2026-12-26).
- EDItEUR, lista de códigos 27, identificadores de esquema de materia (https://ns.editeur.org/onix/en/27). Qué respalda: que 10 corresponde a BISAC (oficial, consultada el 2026-12-26).
- EDItEUR, lista de códigos 64 y 65, estado editorial y disponibilidad (https://ns.editeur.org/onix/en/65). Qué respalda: el estado próximo y la disponibilidad aún no disponible (oficial, consultada el 2026-12-26).
- Agencia Internacional del ISBN, manual del usuario del ISBN. Qué respalda: el dígito de control (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Este simulador aplica ONIX para libros, Calidad de metadatos y auditoría y Metadatos para librerías y distribuidores, y usa la declaración que aprendiste en Metadatos de accesibilidad y de derechos. Los controles que propones alimentan Gestión de metadatos a escala.

Con esta clase termina el bloque de metadatos y descubribilidad. El camino continúa con la escritura y los lectores en otros bloques, y los datos que has aprendido a cuidar volverán en bibliotecología, en distribución y en la analítica editorial. Guarda tu informe: es un buen modelo para la próxima vez que un archivo llegue mal, porque llegará.

---

<div align="center">

**[← Clase 27.21](../../27/21/README.md) · [📘 Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 28.01 (otro bloque) →](../../28/01/README.md)**

[⏮ Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [Bloque 28 ⏭](../../../partes/28-publicacion-cientifica-y-editorial-academica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
