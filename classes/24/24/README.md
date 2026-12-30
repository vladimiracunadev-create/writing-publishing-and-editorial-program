<div align="center">

# 📗 Clase 24.24 — Auditoría prepublicación

**Bloque 24 · Autopublicación y plataformas online · clase 24 de 25**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 24.23](../../24/23/README.md) · [📘 Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.25 →](../../24/25/README.md)**

[⏮ Bloque 23](../../../partes/23-premios-literarios-certamenes-internacionales-y-oportunidade.md) · [Bloque 25 ⏭](../../../partes/25-software-y-produccion-editorial.md)

</div>

---

**Roles que más usan esta parte:** [Autor/a independiente (autopublicado)](../../../roles/autor-independiente.md) · [Publisher y fundador/a de microeditorial](../../../roles/publisher-microeditor.md)

## Antes de empezar

A lo largo del bloque acumulaste decisiones: formatos, identificadores, archivos, metadatos, precios, canales, territorios, tratamiento fiscal y plan de reseñas. También hiciste pruebas físicas en la clase Pruebas físicas y QA. Ahora toca mirarlo todo junto, con una pregunta incómoda: **¿está el libro listo para salir?**

El caso conductor es inventado. Tomás Ríos va a publicar «Cuentos del muelle», una colección de diez relatos con seis fotografías, en ebook y tapa blanda. Lleva tres semanas diciendo que publicará «el viernes». El jueves por la noche descubre que no recuerda de dónde salió una de las fotos.

Vas a producir `auditoria-prepublicacion.md`: una lista de verificación completada, con la evidencia de cada comprobación, los hallazgos, su resolución y una firma con fecha.

Las políticas de las plataformas cambian y no se reproducen en esta clase. Cuando la auditoría pida comprobarlas, léelas en la fuente oficial y anota la fecha.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Construir una lista de verificación adaptada a un libro concreto, no copiada sin pensar.
2. Distinguir comprobar de creer, registrando evidencia verificable de cada punto.
3. Clasificar hallazgos por gravedad y decidir si bloquean la publicación.
4. Ordenar la revisión para que un cambio tardío no invalide el trabajo anterior.
5. Aplicar control de versiones a los archivos finales y volver a probar lo afectado por una corrección.
6. Firmar una decisión de publicar, aplazar o publicar con riesgos declarados.

## Por qué importa

Un error detectado en la mesa de trabajo cuesta minutos. El mismo error, con ejemplares ya vendidos, cuesta reimpresiones, devoluciones, reseñas sobre erratas y, en el peor caso, un problema de derechos que obliga a retirar el libro. La auditoría no garantiza perfección. Reduce la probabilidad de lo grave y deja constancia de lo que se sabía al publicar.

Su dificultad no es técnica, sino de ánimo. Cuando quieres publicar, tu atención tiende a confirmar que todo está bien. La auditoría es una forma de obligarte a buscar lo que está mal.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Texto y corrección | Lectura sobre la versión final | Las erratas se cuelan al maquetar |
| Archivos y formatos | Validación y vista previa | La aceptación del sistema no garantiza calidad |
| Portada | Medidas, legibilidad y derechos | Es lo primero que ve quien compra |
| Metadatos e identificadores | Coherencia entre ficha, libro y tienda | Los errores dejan fichas confusas |
| Derechos | Permiso documentado de cada material ajeno | Sin permiso no se publica |
| Precio y políticas | Cálculo y lectura con fecha | Evita pérdidas y sanciones |

## La idea, paso a paso

### Qué es una auditoría y qué no

Una **auditoría prepublicación** es una comprobación ordenada, con criterios escritos y evidencia, de que un libro cumple lo que prometes y lo que se te exige antes de ponerlo a la venta. No es una lectura más por placer, ni una corrección de estilo, ni una fe de que «ya lo revisé». Es distinta de la corrección de pruebas porque mira todo el producto, incluidos los datos y los permisos, y distinta del control de calidad de una fábrica porque en parte depende de juicios.

La diferencia esencial está entre **comprobar** y **recordar**. «Los enlaces funcionan» no es comprobación si no los pulsaste en el archivo que se publicará. «La foto es mía» no es comprobación si no sabes de qué archivo original salió. Cada punto de la lista pide una prueba: una captura, un registro, un documento, una medida o el nombre de quien revisó.

### Por qué una lista

Una lista de verificación ayuda porque la memoria se cansa y se salta lo que parece obvio. En sectores como la aviación o la cirugía se usan listas breves para pasos críticos; la idea de fondo, que el escritor médico Atul Gawande popularizó en su libro sobre el tema, es que la habilidad no inmuniza contra el olvido.

Pero una lista mala produce una falsa tranquilidad. Si tiene doscientos puntos genéricos, marcarás casillas sin mirar. Si tiene preguntas que no se pueden responder con evidencia, como «¿es bueno el libro?», no comprueba nada. Una buena lista es la de **tu** libro: incluye notas si tiene notas, mapas si tiene mapas, fórmulas si las tiene. Cada punto se responde con sí, no o no aplica, y «no aplica» también se justifica.

### Congelar la versión

Antes de revisar, fija qué se revisa. Pon los archivos finales candidatos en una carpeta, con nombre y número de versión, por ejemplo `cuentos-interior-v05.pdf`. Desde ese momento, todo cambio produce una versión nueva.

Sin esto ocurre lo típico: revisas un PDF, corriges en el documento fuente, exportas de nuevo, no revisas el nuevo y subes otro. La auditoría quedó sobre un archivo que no existe en la tienda. Si quieres máxima seguridad, anota una suma de verificación de cada archivo, que es una huella calculada por programa que cambia si el archivo cambia. No es obligatorio, pero permite demostrar que el archivo revisado es el subido.

### El orden importa

![Cuatro capas de revisión ordenadas desde los derechos hasta la apariencia final en la tienda, para revisar primero lo que puede invalidar el resto](../../../assets/diagramas/clases/24-24-3.svg)

Las capas muestran un orden de revisión: primero lo que puede invalidar todo, los derechos y la legalidad; después el contenido; luego cómo se ve cada formato; al final la ficha de venta. La conclusión es práctica: no inviertas horas afinando el interlineado si la foto de portada no tiene permiso. La figura deja de valer como secuencia cerrada, porque un problema en la ficha puede obligar a volver atrás, por ejemplo si el título elegido ya lo usa otra obra de modo que genera confusión o conflicto.

### Área 1: derechos y legalidad

Haz un inventario de todo lo que no creaste tú: fotografías, ilustraciones, tipografías, mapas, citas extensas, letras de canciones, textos de terceros, traducciones. Para cada uno anota titular, fuente, permiso o licencia, alcance (formatos, territorios, plazo, número de copias), obligación de crédito y dónde guardas la prueba.

Las trampas frecuentes son estas. «Estaba en internet» no es una licencia. «Es de una banco de imágenes gratuito» requiere leer las condiciones, porque algunas excluyen ciertos usos. Las personas reconocibles en una foto pueden requerir autorización según la ley aplicable y el contexto. Las tipografías incrustadas en el PDF o en el EPUB tienen licencias que a veces distinguen entre ambos usos. Las letras de canciones están protegidas y, aunque breves, suelen ser un problema.

Revisa también lo que afirma el texto sobre personas reales. Una acusación no probada puede ser difamación según la ley aplicable. En no ficción, comprueba las afirmaciones que puedan dañar si son falsas, como consejos de salud o seguridad. Esto depende de la ley aplicable; no es asesoría legal, y ante duda seria hay que consultar.

### Área 2: texto y corrección

La versión final debe haber pasado corrección. En la auditoría no se corrige de nuevo todo el libro: se comprueba que se hizo y se revisan los lugares donde las erratas sobreviven o nacen al maquetar. Mira portada interior, créditos, índice o sumario, titulillos, numeración de páginas, pies de imagen, primeras y últimas líneas de cada capítulo, cortes de palabras y páginas en blanco.

Verifica que el índice apunte a las páginas correctas en papel y a los destinos correctos en digital. Busca los restos de edición: comentarios ocultos, cambios rastreados, notas «revisar», texto de relleno. Un buscador de palabras como «XXX» o «pendiente» encuentra restos que el ojo pasa por alto, pero no sustituye la lectura.

### Área 3: archivos y formatos

Para el ebook: el archivo pasa un validador, como EPUBCheck para EPUB, sin errores; el índice de navegación funciona; las imágenes tienen texto alternativo cuando transmiten información; el orden de lectura es correcto; y se ve bien en al menos dos aplicaciones o dispositivos distintos. Un validador solo comprueba que el archivo cumple la especificación: no sabe si el capítulo tres se quedó sin su primer párrafo.

Para el impreso: el PDF usa el tamaño de corte elegido, con sangrado donde la imagen llega al borde; las fuentes están incrustadas; las imágenes tienen resolución suficiente para el tamaño final; los márgenes interiores respetan el grosor del libro; y el número de páginas coincide con el que usaste para calcular el lomo. Los requisitos concretos los fija cada impresor y cambian: consulta los suyos.

### Área 4: portada

Comprueba la cubierta completa: portada, lomo y contraportada. ¿El ancho del lomo corresponde al número final de páginas y al papel elegido? ¿El título se lee en miniatura? ¿El código de barras y el ISBN son los de esta edición? ¿El precio impreso, si lo hay, coincide con tu decisión? ¿Las citas de elogio están autorizadas y no alteradas? ¿Se ha reservado el espacio para el código que pide la plataforma?

### Área 5: ficha, identificadores y precio

Compara la ficha maestra de Distribución multicanal con lo que escribirás en cada panel y con lo que dice el libro. Título y subtítulo deben coincidir letra por letra entre portada, portada interior y ficha. El nombre de autor igual. El ISBN de cada formato, el número de edición, el idioma, la fecha y la categoría.

Recalcula el precio con los supuestos actuales: costo de impresión, comisión, descuento, retención e impuestos según corresponda. Si el margen es negativo o mínimo, es un hallazgo. Comprueba que la descripción no prometa lo que el libro no da.

### Área 6: políticas y normas

Lee las condiciones vigentes de cada plataforma que vayas a usar en lo que afecta a tu libro: contenido permitido, calidad, derechos, exclusividad, uso de inteligencia artificial y declaración asociada, y reseñas. Anota la fecha. Si tu libro tiene contenido generado con IA, identifica qué se declara en cada una. Algunas distinguen entre contenido generado y asistido; la distinción exacta la da cada plataforma y puede cambiar.

### Área 7: accesibilidad

La accesibilidad no es un extra al final. Comprueba jerarquía de encabezados, texto alternativo, contraste en tablas y figuras, que la información no dependa solo del color y que el ebook permita ampliar letra. Si declaras metadatos de accesibilidad, que sean verdaderos.

### Cómo registrar un hallazgo

Un **hallazgo** es una diferencia entre lo que debería ser y lo que es, con su evidencia. Anota: identificador, área, descripción concreta, dónde está, evidencia, gravedad, responsable, acción y estado. «La portada está rara» no sirve. «En la cubierta v03, el título del lomo invade la contraportada; ver captura» sí.

La **gravedad** se mide por el daño posible, no por cuánto te molesta. Tres niveles bastan. **Bloqueante**: impide publicar, por ejemplo falta de permiso, archivo que no abre, ISBN equivocado. **Importante**: daña la experiencia o la confianza, como varias erratas visibles o imágenes borrosas. **Menor**: detalle que no afecta comprensión ni legalidad.

![Cuatro cuadrantes que cruzan la gravedad del daño con el costo de corregir para ordenar las decisiones de una auditoría](../../../assets/diagramas/clases/24-24-2.svg)

La matriz cruza gravedad y costo de corregir. Lo grave se resuelve cueste lo que cueste o se detiene la salida; lo leve y caro puede esperar. Deja de valer si se usa para disfrazar de leve un problema grave porque arreglarlo es caro: la gravedad se evalúa antes y sin mirar el precio. Tampoco sirve para derechos, donde no hay «caro y por eso lo dejamos».

### Corregir sin crear errores

Toda corrección puede romper otra cosa. Un párrafo más largo mueve el salto de página, que puede dejar una línea suelta, que cambia el número de páginas, que cambia el lomo. Por eso, tras corregir, define el **alcance de la repetición**: qué debes volver a comprobar. Si cambiaste una coma, revisas esa página y las vecinas. Si cambiaste la tipografía, revisas todo el interior, el índice, el número de páginas y la cubierta. Si cambiaste la imagen de portada, revisas derechos y cubierta.

### Quién revisa

Una persona distinta de quien produjo ve más, porque no rellena con lo que sabe. Si puedes, pide a alguien que audite una parte, dándole la lista y los archivos, no tus explicaciones. Si trabajas solo, separa en el tiempo: deja pasar un día, cambia de dispositivo o imprime. Cambiar el formato de lectura descubre cosas que la pantalla oculta.

### La firma y la decisión

Al final se decide entre tres opciones. **Publicar**, si no hay bloqueantes y los importantes están resueltos. **Publicar con riesgo anotado**, si queda algo importante no resuelto que aceptas conscientemente y explicas. **Detener**, si queda un bloqueante. La firma lleva fecha y la versión de cada archivo. No te protege legalmente por sí sola, pero hace trazable qué se sabía y qué se decidió.

![Secuencia de cinco pasos de una auditoría prepublicación: congelar la versión, revisar por áreas, registrar hallazgos, corregir y firmar](../../../assets/diagramas/clases/24-24-1.svg)

El recorrido muestra que la auditoría no es una lectura única: hay un ciclo de registrar, corregir y repetir antes de firmar. La figura deja de valer si crees que termina para siempre. Después de publicar, cualquier cambio de archivo, de precio o de norma reabre una parte de la revisión.

### De la pregunta vaga al punto comprobable

Escribir buenos puntos es la habilidad central de la auditoría, y se aprende transformando preocupaciones. Empieza por lo que te inquieta, tradúcelo a algo observable y decide qué prueba lo demostraría. La tabla muestra algunos pasos de ese trabajo para un libro de relatos con fotos.

| Preocupación | Punto comprobable | Evidencia |
| --- | --- | --- |
| «Que no haya erratas graves» | Primeras y últimas páginas de cada relato leídas en el archivo final | Lista de páginas revisadas con iniciales |
| «Que las fotos se vean bien» | Cada imagen con resolución suficiente a su tamaño impreso | Informe del programa o propiedades de cada imagen |
| «Que se navegue en el lector» | Cada entrada del índice abre el relato correcto | Registro de diez pulsaciones en dos aplicaciones |
| «Que no me denuncien» | Cada material ajeno con permiso que cubre el uso | Documento de permiso archivado y su alcance |
| «Que no pierda dinero» | Margen por formato calculado con supuestos fechados | Hoja de cálculo con la fecha |

Observa dos cosas. Primera: la columna de evidencia obliga a definir el punto; si no puedes imaginar la prueba, el punto es vago. Segunda: algunos miedos no se convierten en un solo punto, sino en varios, y otros no se pueden comprobar. «Que guste» no entra en la auditoría. Pertenece a la edición y a los lectores de prueba, que ya ocurrieron antes.

### Leer con distintos modos

La misma página se ve distinta según cómo la leas, y cada modo descubre una clase de fallo. **Lectura en voz alta**: descubre palabras repetidas, frases rotas y diálogos sin atribución clara. **Lectura visual rápida**: descubre líneas sueltas, huecos, imágenes movidas y encabezados que cambiaron de estilo; miras las páginas como formas, sin leerlas. **Lectura en papel**: descubre contraste bajo, letra pequeña y márgenes que se comen el texto. **Lectura en un teléfono**: descubre tablas ilegibles y sangrías exageradas en el ebook. **Búsqueda automática**: descubre dobles espacios, comillas mezcladas y restos de edición.

No tienes que aplicar todos los modos a todas las páginas. Asigna cada modo a un riesgo. Si el libro tiene tablas, el teléfono es obligatorio. Si tiene mucho diálogo, la voz alta rinde. Anota qué modo usaste, porque «revisado» sin más no dice qué clase de error se buscó.

### Los créditos, esa página que nadie mira

La página de créditos concentra datos que viajan: título, autor, titular de los derechos y año, ISBN de la edición, número de edición, créditos de portada, ilustraciones y fotografías, y los avisos que hayas decidido. Se suele preparar pronto y olvidar. Comprueba que el ISBN sea el de ese formato y no el de otro, que la edición sea la que se publica, que los créditos coincidan con lo pactado en cada permiso y que no queden datos de la plantilla, como un sello que no es tuyo.

También revisa lo que la página promete. Si dice que ninguna parte puede reproducirse, pero incluyes material con licencia abierta que permite reutilizarlo, hay una contradicción que conviene resolver indicando las condiciones de cada material. Algunos países exigen menciones o depósito legal; depende de la ley aplicable y conviene averiguarlo antes de cerrar el archivo.

### La prueba de la compra

Hay una comprobación que se olvida: hacer el recorrido del comprador. Mira la vista previa de la tienda tal como se muestra, no solo el panel de autor. ¿Las categorías aparecen donde esperabas? ¿La muestra de lectura empieza donde debe? ¿Se ven acentos y eñes? ¿El precio es el que decidiste en la moneda que miras? Si el panel permite una vista previa antes de publicar, úsala y guarda capturas.

Parte de esto solo se puede comprobar después de publicar, cuando la ficha está viva. Por eso la auditoría tiene un segundo momento: una revisión pocos días después de la salida, con su propia lista corta. Anótala desde ahora para no olvidarla. Incluye comprar o previsualizar cada formato, comprobar que las ediciones aparecen enlazadas entre sí cuando corresponde y confirmar que no hay fichas duplicadas.

### Riesgos aceptados

Ninguna obra sale sin algo mejorable. Lo importante es que lo que dejas pendiente sea una decisión y no un accidente. Lleva un **registro de riesgos aceptados** con cuatro datos: qué queda pendiente, por qué se acepta, qué haría cambiar la decisión y cuándo se revisará. Por ejemplo: «la tapa blanda tiene un tono algo más oscuro que la pantalla en la foto tres; se acepta porque se lee bien en la prueba; si dos lectores lo señalan, se ajusta la imagen; revisar en dos meses».

No todo puede entrar ahí. Un permiso ausente, un dato falso que pueda dañar o una infracción de una norma de la plataforma no son riesgos que aceptar: son motivos para detener. La diferencia es quién paga el daño. Si solo lo pagas tú y lo entiendes, puedes decidir. Si lo paga un tercero que no lo sabe, no.

### Cuando el hallazgo llega después

Tras publicar aparecerán cosas. Define de antemano qué harás según la gravedad. Ante un problema de derechos o de seguridad, retira o suspende la venta mientras lo investigas. Ante un defecto importante, sube una versión corregida y anótalo. Ante una errata menor, acumúlala para un lote. Algunas plataformas permiten avisar de la actualización a quienes compraron el ebook bajo ciertas condiciones; no cuentes con ello sin leerlo.

Guarda la auditoría junto a los archivos de esa edición. Cuando prepares la segunda, será tu mejor punto de partida, porque muestra qué falló y qué puntos conviene añadir. Una lista de verificación que nunca cambia probablemente no está aprendiendo de tus errores.

### La auditoría de un libro distinto

La lista no se hereda sin cambios. Compara cómo cambian las prioridades en tres casos inventados. En un **libro de recetas**, un error en una cantidad o la omisión de un alérgeno puede dañar a alguien: se verifican cifras y unidades contra una fuente, idealmente cocinando. En un **manual técnico**, los comandos, capturas y versiones de programas envejecen: se ejecutan los pasos en una instalación limpia y se anota la versión usada. En un **álbum infantil impreso**, el color, el corte y la resistencia de la encuadernación pesan mucho, y la venta a menores puede activar exigencias de seguridad del producto que debes averiguar.

En los tres se mantiene la estructura: derechos, contenido, producto y venta. Lo que cambia es dónde está el daño posible, y ahí es donde se concentra el tiempo. Si repartes la misma atención a todo, lo peligroso recibe tan poca como lo trivial.

### Cuánto tiempo reservar

La auditoría se suele planificar como «una tarde» y termina ocupando varios días, sobre todo porque los hallazgos abren trabajo nuevo. Planifica hacia atrás desde la fecha que quieres anunciar. Reserva primero el tiempo de revisión, después un margen para corregir, otro para repetir lo afectado y, si hay impreso, el plazo de una nueva prueba física, que depende de fabricación y envío y no lo controlas. A eso súmale el tiempo que la plataforma se tome en revisar el archivo antes de ponerlo a la venta, cuyo plazo debes consultar.

Los permisos son lo más lento. Un titular puede tardar semanas en responder o no hacerlo. Por eso el inventario de derechos conviene empezarlo el día en que incluyes el material, no el día de la auditoría. Si llegas al final sin respuesta, tienes dos salidas honestas: sustituir el material o aplazar. Publicar «mientras contesta» no es una tercera.

Si la fecha es inamovible, como una presentación ya convocada, decide de antemano qué se puede recortar sin daño: por ejemplo, salir primero con el formato que ya está auditado y dejar el otro para después. Es preferible un formato bien comprobado a tres formatos a medias.

## Ejemplo guiado

Tomás, ficticio, ordena su semana.

### Paso 1: congelar

Crea la carpeta `auditoria/v05` con `interior.pdf`, `cubierta.pdf`, `cuentos.epub` y `ficha.md`. Anota la fecha.

### Paso 2: derechos

Inventaría las seis fotos. Cinco las tomó él y tiene los originales. La sexta, del faro, no está en su cámara. Encuentra el mensaje de su amiga Valentina Benítez, que se la envió hace un año con un «úsala si quieres». Es un permiso informal que no dice para qué. Tomás registra un hallazgo bloqueante: «foto del faro sin autorización clara para publicar y vender». Escribe a Valentina un texto de autorización que especifica libro, formatos, territorios, plazo, crédito y, si corresponde, pago. Mientras no lo tenga, no publica.

### Paso 3: hallazgos

Tras revisar registra lo siguiente:

| ID | Área | Hallazgo | Gravedad | Acción |
| --- | --- | --- | --- | --- |
| H1 | Derechos | Foto del faro sin autorización clara | Bloqueante | Obtener permiso o reemplazar |
| H2 | Archivos | El índice del ebook salta al relato anterior en dos entradas | Importante | Corregir anclas |
| H3 | Portada | Lomo calculado con un número de páginas antiguo | Bloqueante para impreso | Recalcular |
| H4 | Ficha | La descripción promete once cuentos y hay diez | Importante | Corregir |
| H5 | Texto | Doble espacio en la página de créditos | Menor | Corregir |

### Paso 4: antes y después

La descripción decía: «Once relatos que te llevarán al puerto de la infancia». Ahora dice: «Diez relatos sobre quienes viven junto a un muelle, con seis fotografías». Es menos grandilocuente y verdadera.

### Paso 5: repetir lo afectado

Al corregir anclas vuelve a validar el EPUB y prueba las diez entradas. Al recalcular el lomo genera la cubierta v06 y pide una nueva prueba física, porque el título del lomo es el punto más frágil.

### Paso 6: la decisión

El viernes llega sin autorización de la foto. Tomás decide no publicar ese día. Puede reemplazarla por una propia, y lo hace: cambia la imagen, repite la comprobación de derechos, el interior, el ebook y el número de páginas. Firma el lunes con H1 cerrado. Publicar el lunes con certeza es mejor que el viernes con una duda que podría costar el libro entero.

### Segundo caso: la auditoría de una segunda edición

Sofía Paredes, también inventada, corrige su manual de acuarela y quiere publicarlo como segunda edición. Piensa que no necesita auditar otra vez porque «solo» añadió un capítulo y cambió cuatro imágenes.

Su primer registro muestra lo contrario. El capítulo nuevo incluye una pintura hecha por una alumna, y no hay permiso escrito. Las imágenes nuevas vienen de un programa que exportó con un perfil de color distinto. El índice conserva la numeración antigua en una entrada. La página de créditos sigue diciendo «primera edición» y muestra el ISBN anterior. Y la descripción de la tienda no menciona el capítulo que justifica comprarla.

Sofía no repite la auditoría entera desde cero. Parte de la anterior, marca qué áreas tocó cada cambio y revisa esas completas, además de una pasada general por las demás. Consulta con su agencia ISBN si los cambios exigen identificador nuevo, pide el permiso a la alumna antes de cerrar el archivo y genera cubierta nueva porque cambió el número de páginas. El caso enseña que el tamaño de un cambio no se mide en páginas, sino en lo que arrastra.

## Práctica

**Taller: tu auditoría.** Tiempo orientativo: tres horas. Materiales: tus archivos finales o de práctica, la ficha maestra, la tabla de identificadores, el informe de prueba física si lo tienes y un validador de EPUB.

1. (20 minutos) Congela la versión en `auditoria/` y lista los archivos.
2. (30 minutos) Redacta `lista.md` con los puntos propios de tu libro, al menos veinticinco, con la evidencia esperada de cada uno.
3. (30 minutos) Inventaría derechos en `derechos.md`.
4. (60 minutos) Recorre las áreas y registra hallazgos en `hallazgos.md`.
5. (20 minutos) Corrige uno y anota qué volviste a comprobar.
6. (20 minutos) Escribe la decisión con fecha y versiones en `auditoria-prepublicacion.md`.

Si no tienes un libro, usa un cuento propio de pocas páginas y una imagen tuya. No uses material ajeno para practicar publicando.

## Ejercicios

### 1. Lista propia

Escribe diez puntos para un libro de recetas con fotos y tablas de medidas.

**Criterio de aceptación:** cada punto se puede responder con evidencia y al menos tres son específicos de recetas. **Pista:** piensa en cantidades, alergias y unidades.

### 2. Comprobar o recordar

Reescribe cinco frases como «los enlaces funcionan» en comprobaciones con evidencia.

**Criterio de aceptación:** cada una nombra qué se hizo, sobre qué archivo y qué prueba queda. **Solución comentada:** «pulsé los doce enlaces en `v05.epub` en dos aplicaciones y anoté el resultado».

### 3. Gravedad

Clasifica: un párrafo duplicado, un color algo distinto del previsto, un ISBN de otra edición, una foto sin permiso.

**Criterio de aceptación:** justificas por daño posible. **Pista:** dos son bloqueantes.

### 4. Alcance de la repetición

Tras añadir dos páginas al interior, lista lo que debes volver a revisar.

**Criterio de aceptación:** aparecen índice, numeración, saltos, lomo, cubierta y prueba. **Solución comentada:** el lomo es el que más se olvida.

### 5. Auditor externo

Prepara las instrucciones que darías a otra persona para auditar tu interior.

**Criterio de aceptación:** incluyen versión, lista, formato de hallazgo y lo que no debe corregir por su cuenta.

### 6. Decidir con riesgo

Quedan dos erratas menores y el plazo de una presentación es mañana. Redacta la decisión.

**Criterio de aceptación:** declaras el riesgo, el plan de corrección y por qué no es bloqueante.

### 7. Del miedo al punto

Convierte «que el libro no se vea casero» en tres puntos comprobables.

**Criterio de aceptación:** cada punto nombra un elemento, como márgenes, coherencia de estilos o resolución de la portada, y la evidencia esperada. **Solución comentada:** la palabra «casero» no se comprueba; sí se comprueban los rasgos que la producen.

### 8. Segunda revisión

Escribe la lista corta que aplicarías pocos días después de publicar.

**Criterio de aceptación:** incluye ficha visible, muestra de lectura, precio en la moneda principal, enlace entre ediciones, fichas duplicadas y archivo entregado. **Pista:** todo lo que no podías ver antes de que la ficha existiera.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Se sube un archivo no revisado | No se congeló la versión | Carpeta con nombres y números de versión |
| Lista marcada sin mirar | Demasiados puntos genéricos | Lista propia, con evidencia por punto |
| Permiso que aparece «después» | Se revisó derechos al final | Derechos primero |
| Corrección que rompe otra cosa | No se definió qué repetir | Alcance de repetición por cambio |
| Validador en verde y ebook roto | Se confundió validez con calidad | Probar en dispositivos y leer |
| Fecha que manda sobre el juicio | Anuncio antes de auditar | Anunciar fecha después de la auditoría |

El más peligroso es firmar por cansancio. Cuando llevas semanas con un libro, el deseo de terminar convierte hallazgos en «detalles». Por eso la gravedad se define antes de revisar y el criterio de bloqueo no se negocia con uno mismo el día de la salida. El segundo es tratar la auditoría como trámite de una sola persona: aunque estés solo, el registro te hace responder ante tu yo de mañana.

## Autoevaluación

1. ¿Qué distingue comprobar de recordar?

<details><summary>Respuesta</summary>

Comprobar deja una prueba sobre el archivo concreto que se publicará. Recordar es una creencia sin evidencia.

</details>

2. ¿Por qué se revisan primero los derechos?

<details><summary>Respuesta</summary>

Porque un problema de permiso puede impedir publicar y hacer inútil el trabajo posterior sobre ese material.

</details>

3. ¿Qué es un hallazgo bloqueante?

<details><summary>Respuesta</summary>

Uno que impide publicar, como falta de permiso, archivo que no abre o identificador equivocado.

</details>

4. ¿Qué comprueba un validador de EPUB?

<details><summary>Respuesta</summary>

Que el archivo cumple la especificación técnica. No comprueba que el contenido esté completo o se vea bien.

</details>

5. ¿Por qué un cambio en el interior puede afectar la cubierta?

<details><summary>Respuesta</summary>

Porque cambia el número de páginas y con él el ancho del lomo.

</details>

6. ¿Cuándo es aceptable publicar con un problema conocido?

<details><summary>Respuesta</summary>

Cuando no es bloqueante, se entiende el riesgo, queda anotado con un plan y no hay derechos ni daño a terceros implicados.

</details>

7. ¿Para qué sirve la firma?

<details><summary>Respuesta</summary>

Para dejar constancia de la versión revisada, la fecha y la decisión. No protege legalmente por sí sola.

</details>

8. ¿Cómo auditas si trabajas solo?

<details><summary>Respuesta</summary>

Separando en el tiempo, cambiando de dispositivo o imprimiendo, y siguiendo la lista con evidencia en vez de confiar en la memoria.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Auditoría prepublicación | Pre-publication audit | Comprobación ordenada y con evidencia antes de vender un libro |
| Lista de verificación | Checklist | Conjunto de puntos concretos que se comprueban uno por uno |
| Hallazgo | Finding | Diferencia registrada entre lo esperado y lo observado |
| Bloqueante | Blocker | Hallazgo que impide publicar |
| Congelar la versión | Version freeze | Fijar los archivos candidatos antes de revisar |
| Suma de verificación | Checksum | Huella calculada de un archivo que cambia si el archivo cambia |
| Sangrado | Bleed | Zona de la imagen que se extiende más allá del corte |
| Validador | Validator | Programa que comprueba el cumplimiento de una especificación |

## Evidencia y criterio de aceptación

El artefacto es `auditoria-prepublicacion.md`, con la lista completada y firmada y los hallazgos resueltos.

Lista de verificación:

- Versión congelada con nombre de cada archivo.
- Inventario de derechos con prueba de cada permiso.
- Lista propia con evidencia por punto y «no aplica» justificado.
- Hallazgos con gravedad, acción y estado.
- Repetición registrada tras cada corrección.
- Políticas leídas con fecha.
- Decisión firmada.

Rúbrica:

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Casillas marcadas sin evidencia o bloqueantes abiertos |
| Suficiente | Evidencia por punto, hallazgos clasificados y decisión firmada |
| Sólido | Además, alcance de repetición, segunda mirada y registro de riesgos aceptados |

## Límites

La auditoría no sustituye una corrección profesional, una revisión legal ni la prueba física. No cubre los requisitos específicos vigentes de cada plataforma, que cambian y no se reproducen en esta clase. No garantiza ausencia de errores.

Las exigencias varían según el género, el país y el público: un libro infantil puede tener normas de seguridad del producto, uno de salud pide verificación experta. Lo jurídico depende de la ley aplicable; no es asesoría legal. Si usas inteligencia artificial para buscar erratas o armar la lista, revisa lo que propone, no subas material ajeno sin permiso y decláralo con la plantilla de uso de IA. La ética aquí consiste en no publicar lo que sabes que puede dañar o engañar.

### ¿Cuántos puntos debe tener la lista?

Los que tu libro necesite y puedas responder con evidencia. Una novela sencilla puede caber en una página; un manual ilustrado pide más.

### ¿Puedo auditar un libro que todavía está cambiando?

Puedes hacer revisiones parciales, como el inventario de derechos o una prueba temprana del ebook, y conviene. Pero la auditoría que se firma se hace sobre una versión congelada. Lo anterior son ensayos que ahorran sorpresas, no la decisión.

### ¿Se puede automatizar?

En parte: validadores, búsqueda de restos, comprobación de enlaces. El juicio sobre derechos y sentido sigue siendo humano.

## Fuentes

- W3C, especificación EPUB y validador EPUBCheck. Qué respalda: validez técnica de publicaciones EPUB. (verificada: https://www.w3.org/TR/epub-33/ , https://www.w3.org/publishing/epubcheck/; consultada el 2026-12-25).
- W3C, EPUB Accessibility y Web Content Accessibility Guidelines. Qué respalda: criterios de accesibilidad. (verificada: https://www.w3.org/TR/epub-a11y-11/ , https://www.w3.org/TR/WCAG22/; consultada el 2026-12-25).
- ISO, familia PDF/X (ISO 15930). Qué respalda: requisitos de archivos PDF para intercambio en impresión. (ficha confirmada: https://committee.iso.org/standard/55843.html , https://committee.iso.org/committee/52214/x/catalogue/p/1/u/0/w/0/d/0; consultada el 2026-12-25; contenido no consultado; las fichas respaldan la atribución general).
- Atul Gawande, The Checklist Manifesto. Qué respalda: el uso de listas de verificación en tareas complejas. (ficha confirmada: https://lccn.loc.gov/2009046888; consultada el 2026-12-25; contenido no consultado).
- Organización Mundial de la Propiedad Intelectual (OMPI), materiales sobre derecho de autor. Qué respalda: nociones generales de autorización y licencias. (verificada: https://www.wipo.int/en/web/copyright/faq-copyright; consultada el 2026-12-25).
- Páginas de requisitos de cada plataforma e impresor. Qué respalda: especificaciones y políticas; cambian y requieren fecha. (sin confirmar: es una remisión genérica, no una fuente concreta).

## Conexiones y siguiente paso

Esta clase reúne Pruebas físicas y QA, Metadatos y descubribilidad y Precio, impresión y regalías, y se apoya en el bloque de Propiedad intelectual y derechos.

Con la auditoría en mano, el último paso del bloque es reunir todas las decisiones en un dossier. Eso es el Proyecto de autopublicación.

---

<div align="center">

**[← Clase 24.23](../../24/23/README.md) · [📘 Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.25 →](../../24/25/README.md)**

[⏮ Bloque 23](../../../partes/23-premios-literarios-certamenes-internacionales-y-oportunidade.md) · [Bloque 25 ⏭](../../../partes/25-software-y-produccion-editorial.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
