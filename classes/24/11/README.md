<div align="center">

# 📗 Clase 24.11 — IngramSpark

**Bloque 24 · Autopublicación y plataformas online · clase 11 de 25**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 24.10](../../24/10/README.md) · [📘 Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.12 →](../../24/12/README.md)**

[⏮ Bloque 23](../../../partes/23-premios-literarios-certamenes-internacionales-y-oportunidade.md) · [Bloque 25 ⏭](../../../partes/25-software-y-produccion-editorial.md)

</div>

---

**Roles que más usan esta parte:** [Autor/a independiente (autopublicado)](../../../roles/autor-independiente.md) · [Publisher y fundador/a de microeditorial](../../../roles/publisher-microeditor.md)

## Antes de empezar

Has publicado, o planeas publicar, en una tienda en línea. Pero quieres algo más: que tu libro pueda pedirse en una librería de tu barrio, que una biblioteca lo encuentre en sus canales habituales, que alguien lo encargue sin pasar por una tienda concreta. Para eso existen servicios que conectan la impresión bajo demanda con redes de distribución. Uno de los más conocidos es **IngramSpark**, del grupo Ingram.

El caso de esta clase es inventado. Inés Contreras escribió una guía de aves de humedales de su región, de 160 páginas, pensada para visitantes, escuelas y guardaparques. Una librería local y la biblioteca municipal le han dicho que «si está en el catálogo, se puede pedir». Inés cree que basta con subir el libro y que las librerías lo tendrán en sus mesas. No es así, y entender por qué le ahorrará dinero y decepciones.

Vas a producir una **ficha técnica de IngramSpark con descuento, devoluciones y costos** para un título: `ingramspark.md`. Las cifras de los ejemplos son ficticias; las condiciones reales se consultan en la fuente oficial y se anotan con fecha.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar qué hace una plataforma de impresión y distribución y qué no hace.
2. Preparar los requisitos de archivos, identificador y metadatos para publicar por esta vía.
3. Calcular la compensación por ejemplar con un descuento dado y el precio mínimo.
4. Elegir un descuento y una política de devoluciones con razones y riesgos.
5. Diseñar cómo una librería o biblioteca podría llegar a pedir el libro.
6. Coordinar esta vía con otras sin conflictos de identificador, precio ni metadatos.

## Por qué importa

Muchos autores confunden estar **disponible** con estar **presente**. Una plataforma puede hacer que un libro figure en catálogos que las librerías consultan, pero ninguna librería está obligada a pedirlo, exhibirlo o recomendarlo. El acceso abre una puerta; la demanda la abren los lectores, tu difusión y las relaciones con quienes venden.

A la vez, entrar al circuito comercial trae reglas que la venta directa en una tienda no tiene: descuentos a revendedores, devoluciones, plazos de pago. Aceptarlas sin entenderlas puede dejarte con un saldo negativo.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Distribución mayorista | El título entra en catálogos que se consultan para pedir | Permite que librerías lo encarguen |
| Descuento | Parte del precio que se cede a quien revende | Define tu ingreso y el interés del librero |
| Devoluciones | Ejemplares no vendidos pueden volver | Pueden revertir ventas y costar dinero |
| ISBN propio | Tu número identifica el producto | Figura tu sello y puedes moverte entre canales |
| Archivos | PDF según especificaciones | Un rechazo retrasa la publicación |

## La idea, paso a paso

### Qué es un mayorista y qué hace un distribuidor

En la cadena del libro hay varios papeles. La **imprenta** fabrica ejemplares. El **distribuidor** lleva el catálogo de editores a los puntos de venta y gestiona pedidos. El **mayorista** compra o almacena libros y los suministra a librerías, que piden a un solo proveedor muchos títulos de muchas editoriales. En la práctica, algunas empresas combinan funciones.

IngramSpark combina impresión bajo demanda con acceso a la red de distribución de Ingram. El editor sube archivos y datos; el título aparece en la base que consultan librerías, bibliotecas y vendedores en línea; cuando alguien pide, se imprime y se envía. El alcance concreto, los países donde se fabrica y los canales cambian, así que verifica vigencia en la documentación oficial.

![Secuencia de seis eslabones desde los archivos del editor hasta que una librería o biblioteca pide un ejemplar a través de una red mayorista](../../../assets/diagramas/clases/24-11-1.svg)

La figura recorre los eslabones y muestra dos cosas que suelen olvidarse. La primera: entre el catálogo y el lector hay una decisión humana, la de la librería o la biblioteca, que no puedes comprar con la plataforma. La segunda: el dinero llega al final y puede restarse después. La figura deja de valer como secuencia única: un lector puede encargar directamente por internet a una tienda que se abastece de la red, sin pasar por ninguna librería física.

### Qué significa que una librería «pueda» pedirlo

Que un título esté en catálogo significa que un librero puede buscarlo por ISBN y cursar un pedido en sus condiciones habituales. Para decidirlo mira cosas muy concretas: el descuento que recibe, si puede devolver lo que no venda, el precio al público, el plazo de entrega y si cree que alguien lo comprará. Un libro con descuento bajo y sin devoluciones puede figurar en el catálogo y no llegar nunca a una mesa.

Algunas librerías solo encargan lo que un cliente pide, sin tener existencias. Es un resultado útil: tu lector puede encargarlo en su librería habitual. Pide con claridad qué hace cada librería en lugar de suponerlo.

### Requisitos antes de subir nada

Necesitas, en términos generales: una cuenta, un título con metadatos completos, un identificador ISBN, un archivo PDF de interior y uno de cubierta según las especificaciones, el precio, el descuento, la política de devoluciones y la elección de mercados. Los detalles exactos cambian.

Sobre el **ISBN**: usar uno propio hace que figure tu sello y que puedas usar el mismo producto en otros canales dentro de las reglas. Si el servicio ofrece uno gratuito, lee qué editor figurará y qué limitaciones tiene. Si ya publicaste la rústica con el ISBN gratuito de otra plataforma, no podrás reutilizarlo aquí; necesitarás uno propio y habrá que decidir cómo conviven ambas fichas.

Sobre los **archivos**: el PDF de interior debe respetar tamaño de corte, márgenes y sangrado, con fuentes incrustadas; la cubierta se calcula con la plantilla que genera el servicio para tus páginas, papel y formato. No reutilices la plantilla de otra plataforma aunque el tamaño se parezca: el grosor del papel y el lomo pueden diferir. Puede pedirse una variante específica de PDF para impresión; comprueba cuál.

Sobre los **metadatos**: el catálogo mayorista alimenta a otros, así que la materia (con esquemas como BISAC o Thema), el público y la descripción deben estar cuidados. Un error se copia muchas veces y tarda en corregirse.

### El descuento, explicado con cuentas

El **descuento mayorista** (en inglés *wholesale discount*) es el porcentaje del precio de lista que se rebaja a la cadena de venta. La compensación del editor por cada ejemplar es, de forma simplificada:

> compensación = precio de lista × (1 − descuento) − costo de impresión

Ejemplo inventado para Inés: precio 18,00; impresión 6,20. Con descuento 40 %, 18,00 × 0,60 = 10,80; menos 6,20 = 4,60. Con descuento 55 %, 18,00 × 0,45 = 8,10; menos 6,20 = 1,90.

El **precio mínimo** con un descuento es impresión / (1 − descuento). Con 55 %: 6,20 / 0,45 ≈ 13,78. Bajo ese precio pierdes en cada venta.

Puede haber además otras tarifas, cargos por cambios de archivo, costos de distribución o diferencias por mercado. No las des por inexistentes: busca la lista vigente y anótala.

La tentación es poner el descuento más bajo permitido para ganar más por ejemplar. El efecto puede ser que ninguna librería lo quiera. La tentación opuesta es poner el más alto y descubrir que la compensación es minúscula. La respuesta depende de dónde quieras vender: si tu objetivo es la venta en línea, un descuento menor puede bastar; si quieres mesas de librería, un descuento habitual en ese comercio suele ser necesario. Pregunta a las librerías que te interesan qué condiciones manejan y verifica el rango que permite el servicio.

### Devoluciones: el riesgo que no se ve al publicar

Muchas librerías trabajan con la posibilidad de devolver lo que no venden. En IngramSpark el editor puede elegir entre no aceptar devoluciones o aceptarlas, con la opción de que los ejemplares se destruyan o se le envíen. Las condiciones exactas cambian.

![Comparación entre no aceptar devoluciones, aceptarlas destruyendo el ejemplar y aceptarlas recibiendo el ejemplar de vuelta](../../../assets/diagramas/clases/24-11-2.svg)

Las tres posturas cambian quién asume el riesgo. Si no aceptas, evitas cargos, pero algunas librerías no harán pedidos anticipados. Si aceptas y destruyen, pagas el cargo del ejemplar sin recibirlo. Si aceptas y recibes, pagas además envíos y gestionas ejemplares que pueden llegar dañados. La figura no dice cuál elegir; obliga a decidir con la cuenta delante. Deja de valer si el servicio modifica sus opciones, o si vendes en mercados donde funcionan de otra manera.

Cuenta inventada. Inés vende 80 ejemplares a librerías con 40 % de descuento, compensación 4,60: 368,00. Luego le devuelven 20. Si el cargo por cada devolución es el precio al que los recibió la cadena (10,80 en este ejemplo), se descuentan 216,00 y queda 152,00, antes de cualquier envío. Veinte devoluciones de 80 borran más de la mitad del ingreso. Si las librerías pidieron sin convicción, el riesgo es real; si pides tú con ellas cantidades pequeñas, se reduce.

Las reglas sobre el importe que se cobra por devolución varían; lee la explicación oficial antes de activarlas.

### Precio en varios mercados

El precio de lista se fija por mercado o moneda según las opciones disponibles. Cada mercado tiene su costo de impresión y su uso local de precios e impuestos. Si imprimes en el precio de la contracubierta una cifra de un solo país, quedará mal en los demás. Algunos editores omiten el precio en el arte; otros lo incluyen porque algunas librerías lo esperan. Averigua qué pide tu mercado.

### Bibliotecas

Las bibliotecas compran por sus propios procesos, a menudo con proveedores autorizados, presupuestos y criterios de selección. Estar en un catálogo mayorista facilita la orden, pero no la provoca. Inés puede proponer el libro a la biblioteca municipal con una ficha, su ISBN, los datos de público y un argumento: sirve para visitas escolares a los humedales. También puede preguntar por el depósito legal, que es una obligación distinta y depende de la ley aplicable.

### Coordinar con otras plataformas

Muchos autores usan una plataforma para su venta en una tienda concreta y otra para librerías. Funciona si se cuidan tres cosas. Primera, el **ISBN**: el mismo producto puede fabricarse en más de un proveedor si las condiciones de ambos lo permiten y las especificaciones coinciden; si no, usa números distintos y explica la diferencia. Segunda, la **activación de canales**: si activas en una plataforma una opción de distribución ampliada que duplica la de otra, pueden aparecer dos ofertas del mismo libro con datos distintos. Desactiva una de las dos. Tercera, el **precio**: diferencias sin motivo generan quejas de librerías y ajustes automáticos en tiendas.

Antes de activar, dibuja una tabla: canal, proveedor, ISBN, precio, descuento, devoluciones. Si una fila se repite, revísala.

### Cuando no hay demanda que distribuir

![Cuatro cuadrantes que cruzan estar o no en el catálogo mayorista con que exista o no un motivo para que la librería lo pida](../../../assets/diagramas/clases/24-11-3.svg)

El cuadro separa dos cosas que la publicidad de los servicios suele mezclar. Estar en catálogo es una condición técnica y comercial; tener demanda es que alguien quiera el libro. La combinación más frustrante es la del cuadrante superior derecho: todo está bien configurado y no llega ningún pedido. La respuesta no es cambiar de plataforma ni subir el descuento sin más, sino preguntarse quién conoce el libro y por qué lo pediría. El cuadrante inferior izquierdo recuerda lo contrario: si hay personas que ya lo quieren y el canal no existe, la venta directa o la consignación resuelven sin esperar. El cuadro no mide cantidades ni plazos; sirve para elegir dónde poner el esfuerzo.

La demanda se puede construir con acciones pequeñas y honestas. Una presentación en la librería con el grupo que ya se interesa por el tema, una charla en la escuela, una nota en el boletín del parque, una reseña de alguien que conoce la materia. Inés tiene ventajas naturales: su libro es local y útil. Puede ofrecer una caminata de observación y presentar la guía al final. Ninguna de esas actividades la hace una plataforma, y todas multiplican el valor de figurar en catálogo.

### Calendario: de la subida al primer pedido

Conviene pensar el proceso en semanas y no en horas. Primero se preparan archivos y datos; después se envían y el servicio los revisa; si hay observaciones, se corrigen y se reenvían. Luego llega la prueba, se revisa y se aprueba. Solo entonces se habilita la distribución, y los datos tardan en propagarse a tiendas y catálogos. No confíes en plazos que leíste hace tiempo: consulta los vigentes y añade margen.

Si tienes una fecha fija, por ejemplo el día de una presentación, cuenta hacia atrás. Ejemplo inventado para Inés: la presentación es el 20 de octubre. Los ejemplares deben estar en la librería una semana antes. El envío se calcula con holgura. La aprobación de la prueba debe quedar semanas antes de eso, y la subida de archivos antes aún. Si una revisión devuelve el archivo por un problema de sangrado, el calendario debe aguantarlo sin cancelar el evento. Como plan de respaldo, ten ejemplares comprados a costo de autor.

Una preventa tiene sentido cuando hay lectores esperando y puedes cumplir la fecha. Si la anuncias y el archivo definitivo no está, perderás confianza y, según el canal, puedes recibir penalizaciones. Verifica las reglas antes de activarla.

### Metadatos que miran las librerías

Un librero decide en segundos. La ficha que ve suele incluir título, autor, editorial, formato, páginas, precio, materia y descripción corta. Si la materia está mal elegida, la guía de aves puede aparecer en una estantería de jardinería y nadie la encontrará. Si la descripción empieza con un relato sobre la inspiración de la autora, el librero no sabrá si es una guía de campo o un libro de memorias.

Escribe una descripción pensada para quien compra para revender: qué es, para quién, qué contiene y por qué se vende allí. «Guía de campo de las aves de los humedales del valle, con 60 especies, mapas y calendario de observación; para visitantes, escuelas y familias» le dice mucho más que «un canto a la naturaleza». Ojo con las cifras: solo pon número de especies o mapas si el libro realmente los tiene.

Declara además el público y, si es infantil o escolar, el rango de edad con honestidad. Las bibliotecas lo usan para decidir en qué sección iría.

### Cómo leer una liquidación

El informe de ventas parece simple hasta que aparecen devoluciones de meses anteriores. Toma cada informe y anota en tu propia hoja: ejemplares vendidos por mercado, precio de lista, descuento aplicado, costo de impresión, compensación, ejemplares devueltos, importe cargado y cargos por cambios o envíos. Compara la compensación que ves con la que calculaste. Si difieren, mira primero el mercado (otro costo de impresión o impuesto), luego la moneda y después si hay cargos que no habías incluido.

Un saldo negativo en un periodo no significa necesariamente que el proyecto fracasó: puede tratarse de devoluciones de ventas anteriores. Pero sí significa que debes revisar la política de devoluciones y la forma en que se hicieron esos pedidos. Guarda todos los informes: los necesitarás para tu contabilidad.

### Comparar antes de elegir proveedor

Esta no es la única forma de llegar a librerías. Algunos proveedores de impresión por pedido ofrecen su propia distribución ampliada, algunas asociaciones de autores tienen acuerdos con distribuidores y muchos editores pequeños trabajan con un distribuidor local. La comparación honesta usa los mismos criterios para todos: qué canales alcanza en tus mercados, qué condiciones aplica, cuánto cuesta por ejemplar, qué control tienes sobre precio, identificador y archivos, cómo se paga y cómo se sale.

No elijas por la promesa más amplia. «Disponible en miles de puntos» puede querer decir que el título aparece en bases de datos, no que esté en los estantes. Pregunta cuántas librerías de tu zona trabajan con ese catálogo y, mejor aún, pregúntales a ellas.

### Producción: prueba, cambios y fechas

Pide la prueba física antes de abrir la distribución. El servicio y el proveedor de otra plataforma pueden imprimir distinto el mismo archivo: color, papel y encuadernación varían. Lo que aprobaste en un sitio no se traslada automáticamente a otro.

Cambiar archivos después puede tener costo o requerir revisión. Cambiar metadatos tarda en propagarse. Si quieres preventa o fecha de salida fija, pon margen suficiente para revisiones, y recuerda que el catálogo puede mostrar fechas y datos antiguos durante un tiempo.

### Cómo presentar el libro a una librería

La plataforma te pone en catálogo, pero la conversación la tienes tú. Una hoja para librerías incluye título, autor, ISBN, editorial o sello, precio, formato, páginas, fecha, público, por qué interesa a su clientela y cómo pedirlo. Incluye también el descuento y si admites devoluciones: son lo primero que mirarán.

Prueba con una o dos librerías antes de enviar mensajes a cincuenta. Pregunta: «¿Qué necesitarías para pedir tres ejemplares?». La respuesta puede revelar condiciones que no conocías, como que solo trabajan en consignación. La **consignación** (dejas ejemplares y te pagan los vendidos) es una vía distinta, con un acuerdo propio por escrito, y puede usar ejemplares comprados a costo de autor.

### Ejemplares propios: pedir para vender o regalar

Además de la distribución, puedes comprar ejemplares al costo de impresión más envío para presentaciones, ferias, consignaciones o reseñas. Calcula el costo puesto en tus manos, incluidos envío y eventuales derechos de importación, que dependen del país. Un ejemplar que cuesta imprimir 6,20 puede costarte bastante más al llegar, y con esa cifra real debes fijar lo que cobrarás en una feria.

Pide cantidades pequeñas la primera vez. Si sobran, habrás perdido poco; si faltan, puedes repetir el pedido teniendo en cuenta el plazo de fabricación. Anota a quién diste cada ejemplar de cortesía: te servirá para saber qué reseñas llegaron y para tu contabilidad.

Si además vendes esos ejemplares tú mismo, registra esas ventas por separado de los informes del servicio. Así no contarás dos veces el mismo ingreso y sabrás qué canal funciona en tu zona.

### Pagos y reportes

Los ingresos llegan según calendario del servicio, con informes de ventas y devoluciones por separado. Concilia cada periodo: ejemplares pedidos, devueltos, compensación y cargos. Guarda los informes para tu contabilidad y revisa los impuestos con un contador; la retención y la declaración dependen de la ley aplicable.

### Lo que cuesta publicar por esta vía además de imprimir

El costo de impresión y el descuento son lo visible. Hay otros costos que suelen quedar fuera de la hoja y conviene anotarlos desde el principio. Las pruebas y sus envíos, que pueden repetirse si el primer ejemplar muestra un defecto. Los cambios de archivo después de publicar, si el servicio los cobra. El ISBN propio, cuando tiene costo. Las horas de preparar la hoja para librerías, de hacer seguimiento y de conciliar informes. Los ejemplares para presentaciones, reseñistas o bibliotecas, comprados a costo más envío. Y, si ofreces consignación, el tiempo de entregar, contar y cobrar.

Súmalos en una tabla aparte y divídelos por la compensación por ejemplar. Con las cifras inventadas de Inés, si prueba, envíos e ISBN suman 120,00 y la compensación es 4,60, necesita 27 ejemplares vendidos solo para recuperar esos gastos, sin contar la preparación del libro. Saber ese número cambia la conversación: si la librería calcula que pedirá cinco, tendrás que buscar el resto en otras vías o aceptar que esta es una inversión en presencia.

Esa última posibilidad es legítima. Hay autores que quieren que su libro esté en la biblioteca del pueblo aunque no recuperen el dinero. Lo importante es decirlo con claridad en tu ficha técnica y no confundir presencia con ganancia.

### Cerrar o cambiar: cómo salir de la distribución

Antes de entrar, averigua cómo se sale. Pregunta qué pasa al desactivar un título: cuánto tarda en dejar de poder pedirse, si las librerías con pedidos pendientes los reciben, si los catálogos externos conservan la ficha y durante cuánto tiempo, y si quedan cargos abiertos por devoluciones posteriores. Una venta de hoy puede volver dentro de unos meses, así que cerrar no detiene de inmediato todos los movimientos.

Cuando retires un producto, anota la fecha en tu registro de identificadores y marca el ISBN como fuera de circulación, sin reasignarlo. Conserva los informes finales. Si sustituyes la edición por otra, explica en la ficha nueva qué cambió para que las librerías no mezclen ambas.

## Ejemplo guiado

### Caso 1: la ficha de Inés

Datos ficticios.

**Paso 1, objetivo.** Que visitantes y escuelas puedan conseguir la guía en la librería local y que la biblioteca pueda pedirla.

**Paso 2, requisitos.** Anota con fecha: tamaños de corte, papel a color (sus aves necesitan color), ISBN, archivo de interior, plantilla de cubierta, mercados.

**Paso 3, cuentas.** Precio 18,00. Impresión ficticia a color 6,20. Descuento 40 %: compensación 4,60. Descuento 55 %: 1,90. Precio mínimo con 55 %: 13,78.

**Paso 4, librería.** Pregunta a la librería local. Le responden que necesitan al menos un 40 % y prefieren poder devolver. Inés valora: con devoluciones, veinte libros no vendidos le costarían caro. Ofrece en cambio consignación de diez ejemplares, con su propio acuerdo, y deja la distribución sin devoluciones.

**Paso 5, ficha antes.**

> «Libro de aves. Precio 18. Disponible en catálogo».

**Ficha después.**

> «Guía de aves de los humedales del valle. ISBN propio (por asignar). Sello: Inés Contreras Ediciones. 160 páginas a color. Precio 18,00. Descuento 40 %. Sin devoluciones. Público: visitantes, escuelas y guardaparques. Condiciones consultadas el día anotado. Riesgo: sin devoluciones algunas librerías no la pedirán; alternativa: consignación».

**Paso 6, prueba.** Recibe la prueba y detecta que dos fotografías de aves en vuelo se ven planas. Ajusta las imágenes y pide otra antes de activar la distribución.

**Paso 7, seguimiento.** Fija una revisión a los seis meses: pedidos, consignación y si la biblioteca respondió. Decide de antemano que si no hay pedidos en librerías, no subirá el descuento sin antes preguntar por la causa.

### Caso 2: un descuento sin sentido

Marcelo Salas, personaje inventado, publica una novela de 320 páginas con impresión de 7,40 y precio 15,00. Elige 55 % de descuento porque leyó que «las librerías quieren más». Su compensación sería 15,00 × 0,45 − 7,40 = −0,65: pierde en cada venta. El mínimo con ese descuento es 16,45. Debe subir el precio, reducir el descuento o renunciar a ese canal. No hay truco que lo evite, y la ficha calculada lo muestra antes de publicar.

### Caso 3: activar sin mirar lo ya activado

Este último caso es inventado. Camila Reyes tenía su rústica publicada en una tienda con una opción de distribución ampliada encendida desde hacía meses. Decidió usar IngramSpark para llegar a librerías y subió el mismo libro con su ISBN propio. Unas semanas después, una librera le escribió: veía dos ofertas, con descuentos distintos y una fecha de publicación que no coincidía.

La revisión siguió un orden. Primero hizo la tabla de canales, que nunca había hecho, y encontró las dos vías solapadas. Luego leyó las condiciones de cada servicio sobre uso del mismo identificador y sobre la distribución ampliada. Desactivó una de las opciones y anotó la fecha. Después esperó, porque las bases comerciales no se actualizan al instante, y volvió a comprobar la ficha tres semanas más tarde. Finalmente escribió a la librera explicando qué ficha usar para encargar.

La lección no es que usar dos proveedores sea un error. Es que cada activación es una promesa comercial que alguien más puede leer, y que un canal olvidado sigue encendido aunque tú ya no lo recuerdes. Una columna llamada «activo desde» en tu tabla habría bastado para verlo antes.

## Práctica

### Taller: tu ficha técnica

**Materiales.** Datos de un título (real o inventado), hoja de cálculo, documentación oficial del servicio y, si puedes, una librería a la que preguntar.

**Tiempo.** Unos 90 minutos.

1. **Objetivo (10 min).** Di qué quieres que ocurra y en qué lugares.
2. **Requisitos (20 min).** Anota archivos, ISBN, tamaños, tintas, mercados y tarifas, con fecha.
3. **Cuentas (20 min).** Calcula compensación con tres descuentos, el precio mínimo y un escenario con devoluciones.
4. **Decisión (15 min).** Elige descuento y devoluciones y escribe la razón y el riesgo.
5. **Librería (15 min).** Redacta la hoja para librerías y una pregunta concreta.
6. **Coordinación (10 min).** Haz la tabla de canales para evitar duplicados.

**Entregables.** `ingramspark.md` con la ficha, `compensacion.csv` y la hoja para librerías en `ficha-libreria.md`.

## Ejercicios

### 1. Compensación

Precio 20,00, impresión 7,00, descuento 45 %. ¿Compensación y precio mínimo?

**Criterio de aceptación:** muestra los cálculos. **Solución comentada:** 20,00 × 0,55 = 11,00; menos 7,00 = 4,00. Mínimo 7,00 / 0,55 ≈ 12,73.

### 2. Devoluciones

Con 60 ventas, compensación 4,00 y 15 devoluciones cargadas a 11,00 cada una, ¿resultado?

**Criterio:** separa ventas y devoluciones. **Solución:** 240,00 menos 165,00 = 75,00, antes de envíos.

### 3. Librería real

Formula tres preguntas que harías a una librería antes de decidir condiciones.

**Criterio:** cada respuesta posible cambiaría una decisión. **Pista:** descuento, devoluciones, consignación.

### 4. Catálogo y demanda

Clasifica tu libro en uno de los cuadrantes y propón una acción.

**Criterio:** la acción ataca la causa del cuadrante. **Pista:** si está en catálogo sin demanda, el problema es de difusión, no de distribución.

### 5. Conflicto de fichas

Describe qué ocurriría si activas distribución ampliada en dos proveedores con el mismo ISBN y cómo lo evitarías.

**Criterio:** identifica al menos dos efectos posibles y una medida. **Pista:** la tabla de canales.

### 6. Argumentar el no

Escribe por qué no usarías esta vía para un título concreto.

**Criterio:** incluye costo y público. **Pista:** un libro para un solo grupo cerrado quizá se venda mejor directo.

Antes de dar por terminada la ficha, pídele a otra persona que la lea y conteste: cuánto recibirás por un ejemplar, qué pasa si la librería lo devuelve y cómo puede pedirlo. Si no sabe responder alguna de las tres, falta un dato o está escondido en tus notas. Corrígelo antes de abrir la distribución, porque después cada cambio tarda en propagarse y puede encontrarse con pedidos ya hechos con las condiciones anteriores.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Esperar el libro en las mesas | Confundir catálogo con presencia | Trabajar la demanda y las librerías |
| Compensación negativa | Descuento alto y precio bajo | Calcular el mínimo antes |
| Saldo con cargos | Devoluciones sin entenderlas | Leer y simular |
| Dos fichas del mismo libro | Dos distribuciones activadas | Tabla de canales |
| Archivo rechazado | Plantilla de otro proveedor | Generar la del servicio |
| Sello inesperado | ISBN gratuito sin leer | Decidir identificador antes |
| Prueba no pedida | Confiar en otra plataforma | Prueba por proveedor |

El más caro es el de las devoluciones, porque llega después de haber contado la venta como hecha. El más común es esperar que la distribución cree demanda; ningún catálogo sustituye el trabajo de que alguien quiera leer el libro.

## Autoevaluación

**1. ¿Qué diferencia hay entre estar en catálogo y estar en la librería?**

<details><summary>Respuesta</summary>

En catálogo significa que puede pedirse; en la librería, que alguien decidió comprarlo o exhibirlo. La plataforma solo asegura lo primero.

</details>

**2. ¿Cómo se calcula la compensación simplificada?**

<details><summary>Respuesta</summary>

Precio de lista por uno menos el descuento, menos el costo de impresión, sin contar otros cargos.

</details>

**3. ¿Por qué no basta subir el descuento para vender más?**

<details><summary>Respuesta</summary>

Porque la librería también evalúa demanda, devoluciones y precio, y un descuento mayor reduce tu ingreso hasta hacerlo negativo.

</details>

**4. ¿Qué riesgo implica aceptar devoluciones con destrucción?**

<details><summary>Respuesta</summary>

Que te cobren ejemplares que no recibirás y que se descuenten de ingresos ya contados.

</details>

**5. ¿Qué pasa con el ISBN gratuito de otra plataforma?**

<details><summary>Respuesta</summary>

Normalmente no puede usarse aquí; habrá que asignar un ISBN propio y coordinar ambas fichas.

</details>

**6. ¿Para qué sirve la prueba física si ya aprobaste otra?**

<details><summary>Respuesta</summary>

Para comprobar cómo imprime este proveedor: color, papel, lomo y encuadernación pueden diferir.

</details>

**7. ¿Qué es la consignación y en qué difiere de una venta mayorista?**

<details><summary>Respuesta</summary>

Dejas ejemplares en la tienda y cobras los vendidos; no es un pedido a través del mayorista, necesita acuerdo propio y el riesgo de lo no vendido sigue siendo tuyo.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Mayorista | wholesaler | Proveedor que suministra libros de muchas editoriales a las librerías. |
| Distribuidor | distributor | Quien lleva el catálogo de editores a los puntos de venta. |
| Descuento mayorista | wholesale discount | Rebaja del precio de lista concedida a la cadena de venta. |
| Compensación | publisher compensation | Importe que recibe el editor por ejemplar. |
| Devolución | return | Retorno de ejemplares no vendidos según acuerdo. |
| Consignación | consignment | Entrega de ejemplares que se pagan solo si se venden. |
| Catálogo | catalog | Listado de títulos que pueden pedirse. |
| Prueba física | proof copy | Ejemplar impreso para revisar antes de publicar. |

## Evidencia y criterio de aceptación

El artefacto es la ficha técnica de IngramSpark con descuento, devoluciones y costos para un título.

Lista de verificación:

- Requisitos y tarifas con fecha de consulta.
- Identificador y sello definidos.
- Compensación con al menos tres descuentos y precio mínimo.
- Escenario con devoluciones.
- Política elegida, con razón y riesgo.
- Hoja para librerías y tabla de canales.
- Prueba física prevista.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Cuentas | Sin mínimo | Tres escenarios | Incluye devoluciones y cargos |
| Decisión | Por defecto | Justificada | Consultada con un librero |
| Coordinación | Sin tabla | Sin duplicados | Con calendario de revisión |

## Límites

Esta clase no garantiza que un libro entre en librerías ni reproduce tarifas, descuentos permitidos o políticas del servicio, que cambian. No trata en profundidad la cadena de distribución tradicional, que se estudia en Cadena de suministro, distribución y ventas. No es asesoría legal, contable ni tributaria.

Las convenciones de descuento, devolución y consignación varían mucho entre países y entre librerías. Sobre ética: no presentes como «disponible en librerías» un libro que solo puede pedirse; es más honesto decir «puede encargarse». Sobre derechos: confirma que puedes distribuir en los territorios que marques. Sobre accesibilidad: ofrece también formato digital accesible cuando corresponda. Sobre inteligencia artificial: si la usas para resumir las condiciones, verifica con el documento oficial.

### ¿Puedo usar IngramSpark solo para librerías?

Es un uso habitual, pero revisa que no se solapen canales y lee las condiciones vigentes de ambas plataformas.

### ¿Qué hago si una librería pide el libro y no aparece?

Comprueba primero el ISBN que le diste y que corresponde al formato impreso. Después verifica que la distribución esté habilitada en su mercado y que haya pasado el tiempo de propagación. Si todo coincide, escribe al soporte del servicio con el número, la fecha de activación y el nombre del sistema que usa la librería. Mientras se resuelve, puedes ofrecerle ejemplares directos con un acuerdo sencillo por escrito, para no perder el pedido.

### ¿Conviene activar la distribución antes de tener lectores?

No hay una respuesta única. Figurar temprano no suele perjudicar si la ficha es correcta y las devoluciones están desactivadas, pero tampoco vende por sí solo. Si todavía vas a corregir el texto o la cubierta, espera: cambiar después cuesta más que publicar una semana tarde.

### ¿Puedo cambiar el descuento más adelante?

Suele ser posible, aunque el cambio tarda en llegar a los catálogos y puede afectar pedidos en curso. Anota la fecha, comunica a las librerías con las que trabajas y recalcula el mínimo antes de confirmarlo.

### ¿Los ebooks también pueden distribuirse así?

El servicio ofrece distribución digital; sus condiciones son distintas de las del impreso y conviene evaluarlas aparte, teniendo en cuenta exclusividades vigentes.

## Fuentes

- IngramSpark, guías oficiales de archivos, precios, descuentos y devoluciones. Qué respalda: los requisitos y condiciones del servicio (oficial; verificada: https://www.ingramspark.com/hubfs/downloads/file-creation-guide.pdf , https://www.ingramspark.com/blog/making-your-book-returnable , https://www.ingramspark.com/blog/why-should-i-discount-my-book; consultada el 2026-12-25).
- Ingram Content Group, información oficial sobre sus servicios de distribución. Qué respalda: la relación entre impresión y red mayorista (oficial; verificada: https://www.ingramcontent.com/publishers/distribution , https://www.ingramspark.com/how-it-works/distribute; consultada el 2026-12-25).
- International ISBN Agency, manual del usuario del ISBN. Qué respalda: el uso de identificadores por producto (oficial; verificada: https://www.isbn-international.org/sites/default/files/ISBN%20International%20Users%20Manual%20-%207th%20edition_absolutely_final.docx; consultada el 2026-12-25).
- Giles Clark y Angus Phillips, *Inside Book Publishing*. Qué respalda: distribución, descuentos y devoluciones en el comercio del libro (ficha confirmada: https://lccn.loc.gov/2013047921; consultada el 2026-12-25; contenido no consultado).
- Alliance of Independent Authors, guías sobre distribución impresa. Qué respalda: experiencias de autores independientes (ficha confirmada: https://www.allianceindependentauthors.org/; consultada el 2026-12-25; contenido no consultado).

## Conexiones y siguiente paso

Esta clase usa las cuentas de Precio, impresión y regalías y la tabla de ISBN, ASIN, sello y ediciones. Se amplía en Distribución multicanal y en el bloque de Cadena de suministro, distribución y ventas, donde se estudian distribuidores y mayoristas.

Guarda `ingramspark.md` con su fecha de consulta, junto a los archivos finales, y vuelve a ella antes de activar cualquier otro canal, porque sirve para detectar solapamientos y para recordar por qué elegiste ese descuento. El siguiente paso es Draft2Digital: la otra cara de la distribución, centrada en el ebook y en tiendas digitales.

---

<div align="center">

**[← Clase 24.10](../../24/10/README.md) · [📘 Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.12 →](../../24/12/README.md)**

[⏮ Bloque 23](../../../partes/23-premios-literarios-certamenes-internacionales-y-oportunidade.md) · [Bloque 25 ⏭](../../../partes/25-software-y-produccion-editorial.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
