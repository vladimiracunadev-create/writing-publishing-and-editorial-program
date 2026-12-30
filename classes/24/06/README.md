<div align="center">

# 📗 Clase 24.06 — ISBN, ASIN, sello y ediciones

**Bloque 24 · Autopublicación y plataformas online · clase 6 de 25**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 24.05](../../24/05/README.md) · [📘 Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.07 →](../../24/07/README.md)**

[⏮ Bloque 23](../../../partes/23-premios-literarios-certamenes-internacionales-y-oportunidade.md) · [Bloque 25 ⏭](../../../partes/25-software-y-produccion-editorial.md)

</div>

---

**Roles que más usan esta parte:** [Autor/a independiente (autopublicado)](../../../roles/autor-independiente.md) · [Publisher y fundador/a de microeditorial](../../../roles/publisher-microeditor.md)

## Antes de empezar

Vienes de preparar la tapa blanda, la tapa dura y el ebook. Tienes, o imaginas, un libro que existirá en varios formatos. Ahora surge una pregunta que muchos autores contestan mal con total confianza: «¿Qué número le pongo a cada cosa?». La respuesta mezcla una norma internacional, decisiones de tu sello y códigos internos que las tiendas inventan para su propio catálogo.

El caso que nos acompaña es ficticio. Valeria Contreras escribió un ensayo breve titulado *Caminar la ciudad*. Quiere venderlo en ebook, en rústica y, más adelante, en tapa dura. Ha leído en un foro que «con un ISBN basta» y en otro que «Amazon te lo regala, no hace falta comprar nada». Ambas afirmaciones son incompletas y, seguidas al pie de la letra, producirían un catálogo desordenado.

Vas a producir una tabla llamada `identificadores.md` con cada formato, su identificador, el sello que figura como editor, la agencia o plataforma que lo asigna y la justificación de cada elección. Nada de esta clase te obliga a comprar códigos hoy: puedes dejar celdas marcadas como «por asignar».

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar qué identifica un ISBN y qué no identifica.
2. Diferenciar ISBN, ASIN y otros códigos internos de tienda, y saber para qué sirve cada uno.
3. Asignar un identificador distinto a cada formato y decidir cuándo una revisión exige uno nuevo.
4. Comparar un ISBN propio con uno gratuito de plataforma según sello, portabilidad y control.
5. Comprobar el dígito de control de un ISBN-13 y detectar errores de transcripción.
6. Mantener un registro de identificadores coherente con la ficha de metadatos de cada canal.

## Por qué importa

Los identificadores parecen burocracia, hasta que fallan. Una librería pide por ISBN y recibe la edición equivocada. Una biblioteca cataloga dos libros distintos como uno. Una tienda no deja subir tu rústica porque el número ya pertenece al ebook. Un autor cambia de proveedor y descubre que su código gratuito no puede viajar con él. Cada uno de esos problemas se evita con una tabla hecha antes de subir el primer archivo.

Además, el identificador tiene una dimensión de identidad: responde a la pregunta «¿quién publica este libro?». Si quieres que tu sello figure, la decisión se toma antes de publicar, porque después cuesta cambiarla.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| ISBN | Número normalizado por producto editorial | Permite pedir, catalogar y registrar ventas sin ambigüedad |
| Un código por formato | Cada producto se distingue | Evita confundir ebook, rústica y dura |
| ASIN y códigos de tienda | Identificador interno de un catálogo | No sustituyen al ISBN fuera de esa tienda |
| Sello editorial | El prefijo del ISBN se asocia a quien lo obtiene | Decide quién figura como editor |
| Ediciones | Cambios sustanciales crean productos nuevos | Protege al lector de recibir otra cosa |

## La idea, paso a paso

### Qué es un ISBN y para qué nació

El **ISBN** (*International Standard Book Number*, número internacional normalizado del libro) es un identificador regulado por la norma ISO 2108 y administrado por una agencia internacional que delega en agencias nacionales o regionales. Su función es que distintos actores de la cadena del libro (editores, librerías, distribuidoras, bibliotecas) puedan referirse sin duda al mismo producto.

No es un permiso para publicar, no protege tus derechos de autor y no certifica calidad. Estas tres confusiones son frecuentes. Un libro puede publicarse sin ISBN en muchos contextos; tener ISBN no te convierte en dueño de nada que no fuera ya tuyo; y ninguna agencia evalúa si el libro es bueno. Lo que hace el número es identificar.

Desde 2007 el ISBN tiene trece dígitos y empieza por un prefijo, 978 o 979, que lo integra en el sistema de códigos de barras comercial. Los demás bloques representan, de forma simplificada, un grupo (país o área lingüística), un elemento del titular (quién lo obtuvo), un elemento de publicación (cuál de sus productos) y un dígito de control. Los guiones que ves entre bloques ayudan a leerlo; su longitud varía.

### El dígito de control, o cómo detectar un error de transcripción

El último dígito de un ISBN-13 se calcula a partir de los doce anteriores. Sirve para que un sistema note que alguien copió mal un número. El cálculo es sencillo: multiplica los doce primeros dígitos alternando los pesos 1 y 3, suma los resultados, calcula el resto de dividir por 10 y resta ese resto de 10. Si el resultado es 10, el dígito de control es 0.

Practica con el número inventado 978-000000001-? (no corresponde a ningún libro real). Los doce dígitos son 9, 7, 8, 0, 0, 0, 0, 0, 0, 0, 0, 1. Con pesos 1, 3, 1, 3, y así sucesivamente, obtienes 9, 21, 8, 0, 0, 0, 0, 0, 0, 0, 0, 3. La suma es 41. El resto de dividir 41 por 10 es 1, y 10 menos 1 es 9. El dígito de control sería 9.

No necesitas hacerlo a mano cada vez, pero saber cómo funciona te permite detectar que un número copiado en un formulario tiene una cifra cambiada: la validación fallará. Un límite: el dígito de control detecta muchos errores de una cifra o algunas transposiciones, no todos, y un número válido puede no estar asignado a tu libro.

### Un identificador por producto, no por título

La idea que más se malinterpreta es que un ISBN pertenece «al libro». Pertenece a un **producto editorial**: una edición en un formato concreto, tal como se vende. Tu novela puede existir como rústica, tapa dura, EPUB, PDF de venta y audiolibro, y cada uno de esos productos se identifica por separado.

![Capas anidadas que van de la obra intelectual a la edición, el formato y el ejemplar concreto, indicando dónde se asigna el identificador](../../../assets/diagramas/clases/24-06-1.svg)

Las capas de la figura ayudan a ubicar el nivel correcto. La obra es la creación intelectual, que no cambia porque la imprimas en otro cartón. La edición es una versión editada concreta. El formato es el producto que se vende y ahí se asigna el ISBN. El ejemplar es la copia individual que alguien posee, y todas las copias de un mismo producto comparten el número. La conclusión es que no debes preguntar cuántos ISBN tiene tu novela, sino cuántos productos distintos ofreces. Deja de valer en casos límite, como las reimpresiones con cambios menores o los paquetes de varios libros, donde hay que seguir las reglas de la agencia.

¿Por qué la distinción? Imagina una librería que recibe un pedido con el ISBN de tu libro. Si ebook y rústica compartieran número, no sabría qué entregar. El sistema funciona porque el número contiene esa información en forma indirecta: apunta a una ficha que dice formato, editor, año y demás.

Los ebooks tienen un matiz. Las recomendaciones internacionales contemplan identificar por separado los formatos digitales que se venden como productos distintos; en la práctica, algunas tiendas no exigen ISBN para un ebook y le asignan su propio código. Que no se exija no significa que no convenga. Si tu ebook se distribuye por varias vías, un ISBN propio puede facilitar su seguimiento; verifica qué requiere cada canal.

### ASIN y otros códigos de catálogo

El **ASIN** (*Amazon Standard Identification Number*) es el código interno con el que Amazon identifica cada producto de su catálogo. Se asigna automáticamente cuando publicas allí. No lo compras ni lo eliges, y solo tiene sentido dentro de esa tienda. Un ebook publicado en KDP recibe un ASIN; una rústica con ISBN suele quedar asociada en el catálogo a ese número y puede mostrar además identificadores propios.

Otras plataformas hacen lo mismo con sus propios códigos. La regla que te evita errores es esta: un identificador interno sirve para **buscar en esa tienda**, y un ISBN sirve para que **el mercado del libro** reconozca el producto. Cuando en una nota de prensa escribas cómo encontrar tu libro, el ISBN es útil para una librería y un enlace es útil para un lector; el ASIN solo para quien esté en Amazon.

También existe el **EAN**, el código de barras de trece dígitos usado en el comercio. El ISBN-13 puede representarse como EAN, y eso es lo que aparece impreso en la contracubierta. Algunos autores creen que deben comprar un código de barras aparte; en general se genera a partir del ISBN, y muchas plataformas lo colocan solas. Comprueba el requisito del canal antes de pagar por uno.

### Sello y editor: quién figura como responsable

Cuando obtienes un ISBN propio, tu nombre o el de tu sello queda asociado a él en el registro de la agencia. Si usas un código **gratuito** de una plataforma, el editor que figura puede ser la propia plataforma o una denominación genérica como «publicación independiente», según las condiciones. Eso no transfiere tus derechos de autor por sí solo, pero sí cambia cómo aparece tu libro en catálogos.

Un **sello editorial** es el nombre bajo el que publicas. Puedes usar tu nombre, una marca propia o una sociedad. Decidirlo tiene consecuencias: el nombre debe no confundirse con el de otra editorial, puede requerir registro según la ley de tu país y conviene que sea coherente en portada, página de créditos y metadatos. Esta clase no es asesoría legal sobre marcas ni sociedades.

![Comparación entre un ISBN adquirido por el autor o su sello y uno gratuito asignado por una plataforma, según quién figura y dónde sirve](../../../assets/diagramas/clases/24-06-3.svg)

La comparación pone lado a lado lo que ganas y lo que cedes. Con ISBN propio pagas y administras, pero controlas quién figura y puedes llevar el producto a otros canales con el mismo número, dentro de las reglas. Con el gratuito ahorras dinero y trámite, a cambio de estar atado a ese canal y de que el registro muestre a otro como editor. La conclusión no es que uno sea siempre mejor. Para un proyecto familiar de una sola tienda, el gratuito puede bastar; para un autor que quiere sello propio, librerías y varios canales, el propio suele ser la elección razonable. La figura deja de valer si las condiciones de una plataforma cambian; verifica vigencia.

### Cómo se obtiene en la práctica

El ISBN se solicita a la agencia de tu país o región, o a un distribuidor autorizado. En Chile, la agencia es la Cámara Chilena del Libro; en otros países puede ser una biblioteca nacional, una asociación de editores o una empresa autorizada. Los precios, los trámites y los plazos cambian, y en algunos lugares el número es gratuito. No memorices cifras: ve a la fuente oficial y anota la fecha.

Antes de solicitar, ten listos estos datos: título y subtítulo definitivos, autor, formato, número de páginas o extensión, sello, año previsto y, según la agencia, precio y materia. Si cambias el título después, pregunta qué procede. No solicites un número «por si acaso» sin saber a qué producto irá: acabas con códigos huérfanos y un registro confuso.

Algunas agencias venden bloques de varios números, más baratos por unidad. Si sabes que publicarás varios productos, puede convenir, pero solo si gestionarás la lista: cada número asignado se anota y no se reutiliza. Un ISBN usado no se traslada a otro libro aunque el primero haya sido retirado.

### Qué exige una edición nueva

No todo cambio pide un ISBN nuevo. Aquí conviene razonar en vez de recordar una lista.

![Secuencia de cuatro preguntas para decidir si un cambio en un libro exige un identificador nuevo: formato, contenido, sello y simple corrección](../../../assets/diagramas/clases/24-06-2.svg)

El flujo ordena las preguntas según su peso. Cambiar de formato siempre crea otro producto. Un cambio sustancial del contenido (ampliar capítulos, reescribir partes, actualizar datos importantes, añadir prólogo que cambie el libro) suele justificar una nueva edición con nuevo número, porque quien compra la segunda edición espera algo distinto de la primera. Corregir erratas o cambiar el precio normalmente no lo exige. La figura deja de valer en zonas grises: ¿es sustancial cambiar la portada? En general, una portada nueva sin cambios de texto no crea un producto nuevo, pero algunas cadenas pueden pedir distinción. Ante la duda, consulta la guía de tu agencia.

Dos ejemplos. Valeria corrige doce erratas y un número mal escrito: reimpresión corregida, mismo ISBN, con una nota de versión en su registro. Dos años después añade tres capítulos y reordena el libro: «segunda edición, revisada y ampliada», ISBN nuevo y una advertencia clara en la ficha.

El motivo de fondo es la honestidad con el comprador. Quien pide el número antiguo debe recibir lo que ese número prometió. Si tus cambios rompen esa promesa, el producto es otro.

### Cambiar de plataforma sin perder el hilo

Supón que publicaste la rústica con el código gratuito de una plataforma y ahora quieres llegar a librerías con otro servicio. El código gratuito normalmente no puede usarse fuera. Tendrás que obtener un ISBN propio para la nueva edición y puede que la tienda cree una ficha distinta. Las reseñas quizá no se unifiquen. No es irreversible, pero cuesta: tiempo, fichas duplicadas y lectores confundidos.

Por eso la decisión se toma mirando el plan de distribución completo, no la comodidad del primer día. Si hay alguna probabilidad de vender la rústica en más de un lugar, un ISBN propio desde el comienzo evita el rodeo.

### El mismo ISBN en dos canales

¿Puedes usar un ISBN propio en dos servicios de impresión a la vez? Suele ser posible que el mismo producto impreso se fabrique por distintos proveedores si las especificaciones coinciden, pero las condiciones de cada servicio pueden limitarlo, y pueden aparecer conflictos en los catálogos, como dos proveedores reclamando el mismo número. Verifica las reglas vigentes antes y documenta qué proveedor sirve qué mercado. Esta es una de las razones por las que el proyecto de distribución multicanal se planifica antes de publicar.

Lo que no debes hacer es usar el mismo ISBN para dos productos diferentes: distinto tamaño de corte, distinta encuadernación o distinto contenido. Aunque el proveedor lo aceptara, el catálogo quedaría mal.

### La página de créditos y el depósito legal

El ISBN suele imprimirse en la **página de créditos** (también llamada página legal), junto con el título, el autor, el sello, el año, la edición, la información de derechos y los créditos de diseño o ilustración. Cada formato muestra su propio número. Si imprimes en la rústica el ISBN del ebook, el ejemplar físico queda mal identificado.

En varios países existe además el **depósito legal**: la obligación de entregar ejemplares a una biblioteca u organismo cuando se publica. Sus reglas, quién debe cumplirlas y en qué plazos dependen de la ley aplicable, y son distintas del ISBN. Consulta la normativa de tu país y, si hay dudas, a la institución responsable. Esto no es asesoría legal.

### Registrar los identificadores

Construye una tabla maestra. Una fila por producto, con columnas: título, formato, edición, ISBN o código interno, quién lo asigna, sello que figura, fecha de asignación, canales donde se usa, estado (activo, retirado) y archivo asociado. Guárdala junto a los archivos finales y haz copia de seguridad.

El registro resuelve problemas reales. Cuando una librería escribe «no encuentro su libro», puedes responder con el número exacto del formato que tiene disponible. Cuando hagas una segunda edición, sabrás qué número retirar. Cuando una plataforma te pida «ISBN de la versión impresa», no lo confundirás con el digital.

### Series, volúmenes y paquetes

¿Qué ocurre si publicas una serie? Cada volumen es un producto y necesita sus propios identificadores por formato. La serie se declara en los metadatos, no en el ISBN. Si algún día vendes los tres volúmenes en un estuche como un solo producto comercial, ese conjunto puede requerir su propio identificador, distinto del de cada tomo, siguiendo las reglas de la agencia. Para los libros seriados que aparecen con periodicidad existe además otro identificador, el ISSN, que corresponde a publicaciones continuadas como revistas; no lo uses como sustituto del ISBN de un libro.

Los audiolibros también son productos propios. Aunque partan del mismo texto, tienen otro formato, otra duración, a veces un narrador acreditado y otra cadena de distribución. Si piensas hacer uno, incluye una fila en tu tabla aunque quede marcada como futura.

### Cuándo el nombre del sello se vuelve una decisión de largo plazo

Valeria quiere publicar tres ensayos en los próximos años. Elegir «Paso Lento» como sello para los tres crea una identidad reconocible en el catálogo. Cambiarlo entre libros la fragmenta. Antes de decidir, conviene comprobar que el nombre no esté usado por otra editorial en el mismo mercado, que se pueda escribir sin ambigüedad y que no prometa una especialidad que no sostendrás. Si más adelante otra persona se suma al proyecto, habrá que acordar por escrito quién es titular del nombre; las reglas dependen de la ley aplicable.

### Traducciones, coediciones y obras de varias manos

Una traducción es un producto nuevo, con su propio identificador, porque el idioma cambia lo que recibe el comprador. Además, detrás hay una cadena de derechos: quien traduce puede tener derechos sobre su traducción y el titular de la obra original tiene que haber autorizado la versión. El número no resuelve nada de eso. Antes de pedirlo, ten por escrito quién puede publicar la traducción, en qué territorios y durante cuánto tiempo. Las condiciones dependen del contrato y de la ley aplicable; no es asesoría legal.

En una coedición, dos entidades publican juntas. Hay que acordar quién solicita el ISBN, qué sellos aparecen en la página de créditos y quién actualiza la ficha cuando cambie algo. Si cada parte solicita su propio número para el mismo objeto físico, el catálogo mostrará dos productos que en realidad son uno. Si las dos venden ediciones distintas, con cubiertas y sellos propios, entonces sí son dos productos. La pregunta útil es siempre la misma: ¿lo que una librería recibirá es exactamente el mismo objeto?

En las antologías, el identificador corresponde al volumen. Los cuentos o ensayos de cada colaborador no reciben un ISBN propio por estar dentro. Lo que sí necesitas es un registro aparte de autorizaciones por texto, porque retirar una colaboración puede obligar a publicar una edición nueva del conjunto.

### Lo que va en la contracubierta: código de barras y precio

El código de barras que se imprime atrás representa el ISBN del formato impreso y permite que una caja registradora lo lea. A su lado puede aparecer un código complementario con el precio en ciertos mercados; en otros no se usa y el precio va en una etiqueta o no va. No copies la costumbre de un libro extranjero sin comprobar la del mercado donde venderás.

Hay tres comprobaciones prácticas. Primera, que el código tenga fondo claro, contraste suficiente y aire alrededor; una ilustración que invada la zona puede impedir la lectura. Segunda, que el número bajo las barras coincida con el de la página de créditos. Tercera, que si el proveedor coloca el código automáticamente, tu diseño deje libre el espacio indicado en la plantilla. Si pones tú uno y el proveedor otro, se superponen.

Ten en cuenta también la consecuencia de imprimir el precio en la cubierta. Si luego lo subes, los ejemplares ya fabricados muestran una cifra antigua, y en impresión bajo demanda tendrás que actualizar el archivo. Mantener el precio fuera del arte te deja más libertad, siempre que el canal lo permita.

### Cuando algo sale mal: corregir un registro

Los errores ocurren: título con una errata en la ficha de la agencia, formato mal declarado, un número publicado en la contracubierta que pertenece a otra edición. El orden para arreglarlos importa. Primero, detén lo que siga propagando el error, por ejemplo retirando temporalmente la publicación afectada. Segundo, corrige en la fuente: la agencia que asignó el código. Tercero, actualiza las fichas de cada tienda y distribuidor. Cuarto, revisa los archivos impresos. Quinto, anota en tu registro qué pasó y en qué fecha.

No esperes que la corrección se refleje al instante. Las bases de datos comerciales copian información unas de otras y algunas conservan durante mucho tiempo la versión antigua. Por eso es mejor revisar tres veces antes de publicar que perseguir después una ficha equivocada por media docena de catálogos. Un ejemplo ficticio: Daniel Reyes asignó a su tapa dura el número que ya figuraba como rústica. Lo advirtió cuando una librería recibió un pedido cruzado. Tuvo que obtener un número nuevo para la dura, cambiar el archivo de cubierta, pedir otra prueba y escribir a los distribuidores. Una fila más en una hoja de cálculo le habría ahorrado semanas.

## Ejemplo guiado

### Caso: la tabla de Valeria

Los personajes, el sello y los números son ficticios. Ningún número de esta sección debe usarse en un libro real.

**Paso 1, listar productos.** Valeria quiere: EPUB en tiendas, rústica bajo demanda y, el año que viene, tapa dura. No planea audiolibro. Son tres productos.

**Paso 2, decidir el sello.** Quiere que aparezca «Ediciones Paso Lento», un nombre inventado por ella. Comprueba que no coincida con una editorial conocida en su país y anota que consultará si debe registrarlo.

**Paso 3, decidir qué códigos compra.** Para rústica y dura quiere ISBN propio, porque pretende venderlas también en librerías. Para el EPUB, duda. La tienda principal no lo exige, pero piensa distribuir por un agregador; decide un ISBN propio para el EPUB para mantener el mismo registro.

**Paso 4, la tabla antes.** Su primer borrador decía:

> Caminar la ciudad. ISBN: 978-XX-XXXX-XXX-X (para todo).

Ese borrador falla porque supone que un único número identifica tres productos.

**Paso 5, la tabla después.** La versión corregida:

| Producto | Identificador | Asigna | Sello | Canales |
| --- | --- | --- | --- | --- |
| EPUB | ISBN propio A (por asignar) | Agencia del país | Ediciones Paso Lento | Tiendas y agregador |
| Rústica | ISBN propio B (por asignar) | Agencia del país | Ediciones Paso Lento | Impresión bajo demanda |
| Tapa dura | ISBN propio C (futuro) | Agencia del país | Ediciones Paso Lento | Por decidir |
| Ficha en tienda | ASIN (automático) | La tienda | No aplica | Solo esa tienda |

**Paso 6, verificar el dígito.** Cuando reciba el primer número, copiará los trece dígitos, calculará el de control y comparará con el recibido. Luego comprobará que la página de créditos de cada formato muestre su propio número.

**Paso 7, anotar consultas pendientes.** Si el proveedor de impresión admite ISBN propio, si el código de barras se genera solo y qué exige el depósito legal en su país.

El cambio entre antes y después no es de formato sino de concepto: de «un número para el libro» a «un número para cada producto».

### Caso breve: la corrección que no era corrección

Marcelo Torres, personaje inventado, publicó una guía de senderos. Actualiza mapas, añade cinco rutas y elimina dos que ya no existen, y sube el archivo con el mismo ISBN porque «es el mismo libro». Un lector que compró la versión anterior pregunta por las rutas nuevas; una librería tiene ejemplares antiguos con el mismo número y los vende como actuales.

El cambio era sustancial: el contenido útil es distinto y la promesa al comprador también. Marcelo debió publicar una segunda edición, con nuevo ISBN, indicarlo en la portada y en la ficha y registrar la retirada de la primera.

## Práctica

### Taller: tu registro de identificadores

**Materiales.** Los datos de un título (real o inventado), una hoja de cálculo o un archivo de texto, y el sitio oficial de la agencia ISBN de tu país y de un canal de venta.

**Tiempo.** Unos 60 minutos.

1. **Inventario (10 min).** Escribe todos los productos que piensas ofrecer en dos años, incluidos los que quizá no hagas. Márcalos como seguros o posibles.
2. **Reglas de la agencia (15 min).** Anota cómo se solicita, qué datos pide, si tiene costo y qué plazo declara. Añade la fecha de consulta.
3. **Reglas del canal (15 min).** Comprueba si exige ISBN para ebook e impresión, si ofrece uno gratuito y qué limitaciones tiene.
4. **Decisión de sello (10 min).** Elige nombre, escribe tres comprobaciones pendientes y explica por qué.
5. **Tabla (10 min).** Completa una fila por producto con identificador, asignador, sello, canales y estado.

**Entregables.** `identificadores.md` con la tabla y las justificaciones; `fuentes-consultadas.md` con URL, fecha y resumen de cada condición.

Añade al final una prueba de coherencia: entrega la tabla a otra persona y pídele que te diga, sin más explicación, qué número usar para pedir la rústica. Si duda, tu tabla necesita una columna más clara.

## Ejercicios

### 1. Cuántos identificadores

Un autor vende un libro en rústica, tapa dura, EPUB y PDF. ¿Cuántos productos ofrece y qué identificadores necesitaría si quiere ISBN en todos?

**Criterio de aceptación:** responde cuatro y explica por qué la obra es una sola. **Pista:** piensa en lo que pide una librería.

### 2. Calcula el control

Con los doce dígitos inventados 978000000002, calcula el dígito de control.

**Criterio:** muestra los pesos y la suma. **Solución comentada:** los dígitos 9, 7, 8, 0, 0, 0, 0, 0, 0, 0, 0, 2 con pesos 1 y 3 alternados dan 9, 21, 8, 0, 0, 0, 0, 0, 0, 0, 0, 6; la suma es 44; el resto al dividir por 10 es 4; 10 menos 4 es 6. El dígito es 6.

### 3. ¿Nuevo código?

Clasifica: (a) se corrige una tilde; (b) se pasa de rústica a dura; (c) se traduce al inglés; (d) se añade un capítulo de ochenta páginas; (e) se baja el precio.

**Criterio:** cada caso con razón. **Pista:** en (c) cambia el idioma, y una traducción es otra edición del producto, con sus propios derechos.

### 4. Elegir ISBN propio o gratuito

Escribe la recomendación para una persona que quiere imprimir veinte recetas para su familia y otra para una que quiere librerías.

**Criterio:** la recomendación difiere y cada una nombra la consecuencia de elegir lo contrario. **Pista:** el sello y la portabilidad son el centro.

### 5. Audita una página de créditos

Redacta la página de créditos de un EPUB y la de una rústica del mismo título, con datos inventados señalados.

**Criterio:** cada una muestra su propio ISBN y ambas coinciden en título, autor, sello y edición. **Pista:** escribe «ficticio» junto a los números.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| El mismo ISBN en ebook y rústica | Creer que el número identifica la obra | Un identificador por producto |
| La librería no puede pedir el libro | Se anunció el ASIN como si fuera ISBN | Publicar el ISBN del formato impreso |
| Editor no deseado en el catálogo | Se usó el código gratuito sin leer condiciones | Decidir sello antes de publicar |
| Código de una edición reutilizado | Se quiso ahorrar un número | Nunca reasignar; obtener uno nuevo |
| Página de créditos con número equivocado | Se copió la plantilla entre formatos | Revisar créditos por producto |
| Segunda edición con el mismo ISBN | Se trató un cambio mayor como errata | Evaluar sustancialidad y avisar al lector |
| Comprar código de barras innecesario | Confundir EAN con trámite separado | Verificar qué genera el canal |

El más grave es el segundo ISBN reutilizado, porque contamina los catálogos de terceros que tú no controlas. Una vez que una distribuidora asocia ese número a una ficha antigua, puede costar mucho corregirla. La prevención es un registro que marque cada número como usado.

El más frecuente es el primero. Suele originarse en una frase mal entendida: «un libro, un ISBN». La versión correcta es «un producto, un ISBN».

## Autoevaluación

**1. ¿El ISBN protege tus derechos de autor?**

<details><summary>Respuesta</summary>

No. Identifica un producto editorial. Los derechos de autor nacen y se protegen según la ley aplicable, con independencia del ISBN.

</details>

**2. ¿Por qué una rústica y una tapa dura del mismo título necesitan números distintos?**

<details><summary>Respuesta</summary>

Porque son productos distintos que alguien pedirá, catalogará y venderá por separado. El número debe permitir saber cuál se quiere.

</details>

**3. ¿Qué es un ASIN y cuándo sirve?**

<details><summary>Respuesta</summary>

Es el código interno de Amazon para un producto de su catálogo. Sirve para localizarlo en esa tienda y no sustituye al ISBN en el resto del mercado del libro.

</details>

**4. Si usas el ISBN gratuito de una plataforma y luego quieres cambiar de proveedor, ¿qué ocurre?**

<details><summary>Respuesta</summary>

Normalmente ese código no puede usarse fuera, así que habrá que obtener un ISBN para la nueva edición, lo que puede crear fichas separadas. Verifica las condiciones vigentes.

</details>

**5. ¿Qué distingue una reimpresión corregida de una nueva edición?**

<details><summary>Respuesta</summary>

La magnitud del cambio para quien compra. Correcciones de erratas mantienen la promesa del producto; contenido ampliado, reorganizado o actualizado de manera importante la altera y justifica identificador nuevo.

</details>

**6. ¿Para qué sirve el dígito de control y qué no garantiza?**

<details><summary>Respuesta</summary>

Ayuda a detectar errores de transcripción. No garantiza que el número esté asignado ni que corresponda a tu libro.

</details>

**7. ¿Qué datos mínimos pondrías en tu registro?**

<details><summary>Respuesta</summary>

Título, formato, edición, identificador, quién lo asigna, sello, fecha, canales, estado y archivo asociado. Con ellos puedes responder pedidos y preparar nuevas ediciones.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| ISBN | International Standard Book Number | Identificador normalizado de un producto editorial. |
| ASIN | Amazon Standard Identification Number | Código interno del catálogo de Amazon. |
| EAN | European Article Number | Código de barras comercial que puede representar el ISBN-13. |
| Sello editorial | imprint | Nombre bajo el que se publica un libro. |
| Edición | edition | Versión de una obra distinguible por cambios relevantes. |
| Reimpresión | reprint | Nueva impresión de la misma edición, con o sin erratas corregidas. |
| Página de créditos | copyright page | Página con los datos editoriales y legales del libro. |
| Depósito legal | legal deposit | Obligación legal de entregar ejemplares a un organismo. |

## Evidencia y criterio de aceptación

El artefacto es la tabla de identificadores por formato, con sello y agencia ISBN elegidos, en `identificadores.md`.

Lista de verificación:

- Cada producto tiene su propia fila.
- Se distingue ISBN de códigos internos de tienda.
- El sello elegido está escrito y sus comprobaciones pendientes anotadas.
- La agencia y sus condiciones tienen fecha de consulta.
- Los números ficticios o por asignar están señalados.
- Se indica qué cambios futuros obligarían a un nuevo identificador.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Correspondencia | Un número para todo | Uno por formato | Además cubre futuras ediciones |
| Justificación | Sin razones | Razón por cada elección | Compara alternativa y consecuencias |
| Verificación | Sin fuente | Fuente y fecha | Comprueba dígito y créditos |

## Límites

Esta clase no sustituye las reglas de la agencia ISBN de tu país ni las condiciones de las plataformas, que cambian. No trata en profundidad los metadatos asociados a un identificador, que verás en el bloque de Metadatos, identificadores y descubribilidad, ni la protección jurídica de tu obra, que pertenece a Propiedad intelectual y derechos.

Las convenciones varían: algunos países no cobran el ISBN, otros lo asignan mediante asociaciones privadas y las exigencias de depósito legal son distintas en cada jurisdicción. Sobre inteligencia artificial: no le pidas que te «genere» un ISBN ni confíes en un número que proponga, porque inventar un identificador puede coincidir con el de otro producto. Sobre ética: no asignes a tu libro el número de otra obra para aprovechar su visibilidad. Sobre accesibilidad: escribir los identificadores como texto seleccionable en la ficha y no solo como imagen ayuda a quienes usan lectores de pantalla.

### ¿Puedo publicar sin ISBN?

Depende del canal y del país. Algunas tiendas no lo exigen para ebooks, pero la venta en librerías y muchos catálogos sí suelen requerirlo para impresos. Consulta las reglas vigentes.

### ¿Cambiar la portada obliga a pedir otro número?

Por lo general, una renovación de cubierta sin cambios de contenido ni de formato mantiene el producto. Aun así, avisa en la ficha y conserva la imagen anterior en tu registro, porque un comprador puede reclamar que recibió otra portada. Algunas distribuidoras o cadenas tienen criterios propios, así que confirma antes si vendes a través de ellas.

### ¿El ISBN caduca?

No como un permiso. El número queda asociado al producto aunque deje de venderse, y no debe reutilizarse.

## Fuentes

- ISO 2108, *Information and documentation: International Standard Book Number (ISBN)*. Qué respalda: la estructura y el alcance del ISBN (ficha confirmada: https://committee.iso.org/standard/65483.html; consultada el 2026-12-25; contenido no consultado; el título de la ficha respalda la atribución general).
- International ISBN Agency, *ISBN Users' Manual*. Qué respalda: asignación por formato y edición, y cuándo se requiere un número nuevo (oficial; verificada: https://www.isbn-international.org/sites/default/files/ISBN%20International%20Users%20Manual%20-%207th%20edition_absolutely_final.docx; consultada el 2026-12-25).
- Cámara Chilena del Libro, información sobre la agencia ISBN de Chile. Qué respalda: el trámite en Chile (verificada: https://camaradellibro.cl/wp-content/uploads/2026/03/Informe_ISBN_2025.pdf; consultada el 2026-12-25; el informe confirma que la Cámara es la agencia ISBN de Chile, no describe el trámite paso a paso).
- GS1, documentación sobre códigos de barras EAN. Qué respalda: la relación entre código de barras e identificador (verificada: https://ref.gs1.org/standards/genspecs/; consultada el 2026-12-25).
- Amazon Kindle Direct Publishing, ayuda oficial sobre ISBN. Qué respalda: la asignación de códigos propios y gratuitos (oficial; verificada: https://kdp.amazon.com/en_US/help/topic/G201834170; consultada el 2026-12-25).
- The University of Chicago Press, *The Chicago Manual of Style*. Qué respalda: la composición de la página de créditos (ficha confirmada: https://www.chicagomanualofstyle.org/home.html; consultada el 2026-12-25; contenido no consultado).

## Conexiones y siguiente paso

Los identificadores conectan con Paperback y POD y con Hardcover y POD, donde crecen los productos, y con Distribución multicanal, donde un número mal gestionado genera conflictos. Volverás a ellos en Metadatos, identificadores y descubribilidad.

El siguiente paso es EPUB, PDF y archivos: ya sabes cuántos productos tienes; ahora toca preparar y validar el archivo de cada uno.

---

<div align="center">

**[← Clase 24.05](../../24/05/README.md) · [📘 Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.07 →](../../24/07/README.md)**

[⏮ Bloque 23](../../../partes/23-premios-literarios-certamenes-internacionales-y-oportunidade.md) · [Bloque 25 ⏭](../../../partes/25-software-y-produccion-editorial.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
