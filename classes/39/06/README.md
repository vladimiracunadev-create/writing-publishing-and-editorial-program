<div align="center">

# 📗 Clase 39.06 — Ventas directas y suscripciones

**Bloque 39 · Cadena de suministro, distribución y ventas · clase 6 de 16**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 39.05](../../39/05/README.md) · [📘 Bloque 39](../../../partes/39-cadena-de-suministro-distribucion-y-ventas.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 39.07 →](../../39/07/README.md)**

[⏮ Bloque 38](../../../partes/38-direccion-y-gerencia-editorial.md) · [Bloque 40 ⏭](../../../partes/40-marketing-del-libro-y-comunidad.md)

</div>

---

**Roles que más usan esta parte:** [Gerente comercial y de ventas](../../../roles/gerente-comercial-ventas.md) · [Especialista en preprensa y producción gráfica](../../../roles/especialista-preprensa.md) · [Analista de datos editoriales](../../../roles/analista-datos-editoriales.md) · [Librero/a](../../../roles/librero.md) · [Organizador/a de ferias y festivales](../../../roles/organizador-ferias-festivales.md)

## Antes de empezar

En Cadena del libro: autor a lector viste que acortar la cadena deja más dinero por ejemplar y traslada a quien vende las tareas de los intermediarios. En Logística y almacenaje calculaste lo que cuesta enviar un libro solo. Ahora juntas las dos cosas para responder una pregunta práctica: ¿cuándo conviene que la editorial venda sin intermediarios, y en qué forma?

El caso es el ficticio de Faro Chico y *Huertos en poco espacio*. La autora, Elisa Mardones, tiene una lista de correo de unas 1.200 personas que han asistido a sus talleres, y la editorial piensa usar una preventa para financiar parte de la impresión. También ha surgido la idea de una suscripción: cuatro libros o cuadernos al año sobre vida práctica. Las cifras de la clase son inventadas y sirven para aprender a calcular.

Vas a producir `oferta-directa.md`: una propuesta de oferta directa o suscripción con precios, costos y plan operativo. Te servirá traer `costo-logistico.csv` y `escenarios-ingresos.csv`.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Distinguir tienda propia, venta en eventos, preventa, club y suscripción, y decir qué promete cada una.
2. Calcular el margen de un pedido directo con todos sus costos.
3. Diseñar una preventa con umbral, condiciones y plan alternativo.
4. Evaluar una suscripción considerando bajas, costos recurrentes y obligaciones.
5. Planificar la operación: cobro, preparación, envío, atención y devoluciones.
6. Identificar obligaciones de protección de datos, consumo y comunicaciones que debes verificar.

## Por qué importa

La venta directa atrae por dos razones reales. La primera, el dinero: sin descuento de librería ni comisión de distribución, cada ejemplar deja mucho más. La segunda, la relación: sabes quién compra, puedes escuchar, avisar de un nuevo título y entender qué interesa. Son ventajas valiosas, sobre todo para sellos pequeños.

El precio de esas ventajas es el trabajo. Hay que atraer compradores, cobrar de forma segura, preparar, enviar, responder, reponer lo perdido y cumplir las normas de consumo. Y hay una trampa específica de la preventa y la suscripción: cobras antes de entregar. Eso es útil para financiar, pero crea una promesa que, si no se cumple, daña la confianza y puede tener consecuencias legales.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Tienda propia | La editorial cobra y envía | Más margen y más trabajo |
| Preventa | El lector paga antes de que exista el objeto | Financia y mide interés, con compromiso de entrega |
| Suscripción | Cobro periódico a cambio de entregas | Ingreso previsible mientras se cumpla la promesa |
| Eventos | Venta presencial con trato directo | Margen y conocimiento, costo de presencia |
| Datos | Información de quien compra | Utilidad y responsabilidad legal |

## La idea, paso a paso

### Qué es vender directo

Hay **venta directa** cuando la editorial, o el autor, vende al lector final sin que una librería o un distribuidor compre o revenda el libro. No significa que no haya terceros: pueden participar una plataforma de pago, un proveedor de tienda en línea, un transportista, o un organizador de feria que cobra por el espacio. Lo directo es la relación de venta.

Las formas principales son cinco. La **tienda propia** en la web. La **venta presencial** en ferias, talleres y presentaciones. La **preventa**, cobrada antes de que el libro esté disponible. El **club**, donde un grupo recibe beneficios, a veces con actividades. Y la **suscripción**, donde alguien paga periódicamente a cambio de entregas. Las fronteras se mezclan: un club puede ser también una suscripción.

### El margen de un pedido directo

El precio entero no es ingreso libre. De un pedido hay que restar la comisión del cobro, el costo de la tienda (hospedaje, programa, dominio), la preparación y el envío si los pagas, la impresión, la regalía y los impuestos que correspondan. Si el envío lo paga el comprador, sale de la resta, pero entra en la experiencia.

Calculemos sobre *Huertos*, con números del ejercicio. Precio 15.000. Comisión de cobro, supuesta en 3 %, 450. Preparación y material, 1.050. Impresión, 3.000. Regalía del 10 %, 1.500. El envío lo paga el comprador aparte. Quedan 9.000 u.m. antes de los costos fijos de la tienda, del trabajo de atención y de impuestos. Compáralo con los 1.800 que quedaban en el camino del distribuidor. La diferencia es grande, y también lo es el trabajo necesario para vender uno más.

Los **costos fijos** merecen su línea. Si la tienda cuesta 30.000 al mes y hay un trabajo mensual de administración que valoras en 90.000, se necesitan 14 ventas directas al mes solo para pagarlos. Una tienda que vende tres libros al mes puede ser un buen escaparate y un mal negocio; decide cuál de los dos quieres.

### La tienda propia

Una **tienda propia** necesita, como mínimo, un catálogo correcto, un medio de pago confiable, una política de envíos y devoluciones visible, un aviso sobre el uso de datos y alguien que responda. Las soluciones alojadas reducen el trabajo técnico y suelen cobrar una cuota y comisiones; conviene revisar sus condiciones vigentes antes de decidir y verificar qué pasa con tus datos si te vas.

El problema habitual no es montarla, sino que alguien llegue. Una web sin visitas no vende. Las visitas vienen de la lista de correo, de redes, de buscadores, de la autora, de eventos y de medios. Si no tienes ninguna de esas fuentes, la tienda propia puede ser el último eslabón que construyas y no el primero.

### El recorrido del comprador en la tienda

Piensa en la tienda desde quien llega. Primero debe entender **qué se vende** en pocos segundos: cubierta, título, autora, una frase clara y el precio. Después busca lo que le permite confiar: quién está detrás, cómo contactar, cuánto costará el envío y cuándo llegará. Por último paga, y espera una confirmación que le diga qué compró, a qué dirección va y qué pasará ahora.

Cada obstáculo pierde compradores. El costo de envío que aparece recién en el último paso, el formulario que exige crear una cuenta sin necesidad, la ausencia de medios de pago que la persona usa o una página que no se lee bien en el teléfono son causas habituales de abandono. No hace falta una tasa de referencia para actuar: puedes observar a tres personas comprando y anotar dónde dudan.

Una ficha de producto para venta directa puede decir más que la de una librería: un índice comentado, tres páginas de muestra, respuestas a las preguntas reales de los talleres. Para *Huertos*, la pregunta frecuente de si sirve para un balcón con poca luz merece una respuesta honesta en la propia ficha, incluso si la respuesta es «para algunas plantas sí y para otras no». Vender a quien el libro no le sirve produce devoluciones y mala fama.

### Cobro, documentos e impuestos

El cobro suele pasar por un proveedor de pago que retiene una comisión y deposita el resto en un plazo. Antes de elegir, averigua la comisión, el plazo de abono, qué ocurre con los contracargos, es decir, cuando el comprador desconoce una operación ante su banco, y si la herramienta permite reembolsos parciales. Guarda los comprobantes y concilia: cada pedido debe corresponder a un ingreso.

Vender genera obligaciones tributarias y de documentación que dependen del país y de cómo esté constituida tu actividad. Puede que debas emitir un documento por cada venta, registrar el impuesto o declarar ingresos de origen extranjero. Consúltalo antes de abrir, porque corregir ventas ya hechas sin documento es mucho más difícil. Esto no es asesoría tributaria.

Nunca guardes tú mismo números de tarjetas. Deja esa parte al proveedor, que tiene las medidas para hacerlo, y limita quién puede ver los pedidos.

### Atraer compradores sin perseguirlos

La tienda necesita visitas y las visitas vienen de una razón. Las fuentes más accesibles para un sello pequeño son la **lista de correo** de quienes pidieron recibir noticias, las actividades de la autora, los artículos útiles que alguien busca, las colaboraciones con organizaciones afines y las apariciones en medios. La publicidad pagada puede sumar, pero exige medir cuánto cuesta cada venta que produce y compararlo con el margen.

Con un margen de 9.000 por ejemplar, gastar 4.000 en publicidad para conseguir una venta deja 5.000; gastar 12.000 la convierte en pérdida. La cifra relevante no es cuántas personas vieron el anuncio, sino cuántas compraron y cuánto costó cada una. Si no puedes atribuir las ventas con seguridad, di que la relación es aproximada y no la presentes como hecho.

Para *Huertos*, un calendario de siembra gratuito descargable, con opción de suscribirse al boletín, da un motivo para volver y no obliga a comprar. La suscripción al boletín debe ser voluntaria y la baja, visible en cada envío.

### La venta en eventos

En una feria, un taller o una presentación, el lector toca el libro, habla con quien lo hizo y decide en el momento. El margen es alto y no hay envío, pero hay costos: inscripción o espacio, traslado, tiempo de personas, material de exposición, cambio y medios de pago. Para calcular, divide el costo total del evento por lo que queda en cada venta: ese es el número de ejemplares que debes vender para no perder.

**Ejemplo.** Un puesto cuesta 80.000 u.m. y el traslado 20.000. Cada venta deja 10.500 tras impresión, regalía y comisión. Hacen falta diez ventas para cubrir los 100.000, sin contar tu tiempo. Si en una feria parecida vendiste cuatro, la decisión necesita otra justificación, como contactos o visibilidad, que debe declararse y medirse. La clase Ferias del libro y eventos desarrolla este cálculo.

### Vender en talleres: un canal propio de los libros prácticos

Los libros que enseñan a hacer algo tienen una ventaja: se venden bien donde se está haciendo. Un taller de siembra en el que cada asistente puede comprar el libro al final reúne demostración, confianza y ocasión. El precio puede presentarse junto al del taller, como dos cosas separadas, o como un paquete, siempre que las normas de precio y de consumo lo permitan y que quien asiste pueda elegir.

La contabilidad debe separar ambas partes. El taller tiene sus costos, como el local, los materiales y el tiempo de la autora, y su ingreso propio; el libro tiene los suyos. Si se mezclan, parecerá que el libro se vende solo gracias a una actividad que en realidad pierde dinero, o al revés. Acuerda además con la autora quién organiza, quién cobra y cómo se reparte, antes de anunciar.

Lleva medios de pago que la gente use, cambio suficiente y una lista para anotar ventas y ejemplares entregados. Al volver, cuenta las existencias y concilia con el dinero. La diferencia se explica fácil el mismo día y muy mal un mes después.

### La preventa

En una **preventa** el lector paga, o reserva con pago, un libro que todavía no está disponible. Sirve para tres cosas: financiar parte de la producción, medir interés antes de fijar la tirada y concentrar ventas en el lanzamiento. A cambio, asumes una obligación: entregar lo prometido en la fecha anunciada o devolver el dinero según las condiciones y la ley.

Antes de abrirla, define cinco cosas. El **precio** y qué incluye. La **fecha estimada** de entrega, con margen. La **política** de devolución y cambio. Qué ocurre si no se alcanza el mínimo o si el proyecto se cancela. Y cómo se informará de demoras. Publícalo donde se compra.

El **umbral** es la cantidad de pedidos que justifica seguir. Con una impresión de 3.000.000 u.m. y un margen de 12.000 por pedido directo antes de imprimir (15.000 menos comisión, material y regalía), se necesitan 250 pedidos para pagar la tirada. Si la lista tiene 1.200 personas, eso significa que más de una de cada cinco compra. Puede ser posible con un público muy cercano y es una meta ambiciosa. No asumas que una lista grande compra: prueba con una comunicación y mide.

![Secuencia de seis pasos de una preventa: calcular, anunciar, cobrar, producir, entregar e informar de cualquier cambio](../../../assets/diagramas/clases/39-06-1.svg)

La secuencia muestra que la preventa empieza con un cálculo y termina con un balance, no con el cobro. Sostiene que la obligación dura hasta la entrega y que la comunicación de demoras forma parte del proceso. No reemplaza los requisitos legales de la venta a distancia ni las reglas de las plataformas de financiación colectiva, si las usas.

### La preventa frente al micromecenazgo

El micromecenazgo usa una plataforma para reunir aportes a cambio de recompensas. Se parece a la preventa, con diferencias: la plataforma cobra comisión, a veces solo se ejecuta el cobro si se alcanza la meta, y las recompensas pueden ir más allá del libro. Las condiciones de cada plataforma cambian; hay que leerlas vigentes, incluido el tratamiento de los impuestos y la responsabilidad ante los aportantes. No asumas que un apoyo es un regalo sin obligaciones.

### Los clubes

Un **club** ofrece pertenencia: libros con descuento donde la ley lo permita, encuentros, contenidos, lecturas conjuntas. Su valor es la comunidad. Funciona cuando hay un interés compartido y alguien la cuida. Su costo principal es el tiempo de moderar y organizar. Un club sin actividad termina siendo una lista de descuentos, que además puede tensar la relación con librerías.

### La suscripción

En una **suscripción** la persona paga cada mes o cada año y recibe entregas. Para la editorial el atractivo es la previsibilidad: saber cuánto entrará permite planificar. El riesgo es la obligación recurrente: si no hay un libro listo, o si sube el costo del envío, la promesa se rompe.

Hay dos variables que deciden. La primera es la **tasa de baja**: qué proporción de suscriptores cancela en cada periodo. Si de 200 suscriptores se va cada mes un 5 % de los que quedan, el primer mes son 10 y al cabo de un año, si no entra nadie, quedan alrededor de 108. La segunda es el **costo de adquirir** un suscriptor, en tiempo o publicidad. Si cuesta más atraer a alguien que lo que dejará durante su permanencia, la suscripción crece perdiendo.

El pago por adelantado anual da caja y reduce bajas, pero aumenta la obligación y la exposición si no cumples. La renovación automática, la cancelación y los avisos tienen reglas propias de protección al consumidor en cada país. Una buena práctica es que cancelar sea tan sencillo como suscribirse.

![Ciclo de cinco momentos de una suscripción que se repite: cobrar, seleccionar o producir, enviar, atender y renovar o cancelar](../../../assets/diagramas/clases/39-06-2.svg)

El ciclo muestra que cada periodo vuelve a empezar el compromiso. La conclusión es que una suscripción es un proceso continuo, no una venta grande. Deja de valer si las entregas no tienen periodicidad fija, por ejemplo en un club sin envíos, donde la promesa es de otro tipo y se mide por actividades.

### Las cuentas de una suscripción en el tiempo

Sigamos a un grupo. Supón 100 suscriptores a 48.000 al año, cobrados mes a mes en cuotas de 4.000, con un costo variable promedio por mes de 2.733, que son los 32.800 anuales repartidos. Cada suscriptor deja unos 1.267 al mes antes de estructura. Si permanece doce meses, deja alrededor de 15.200; si se va al tercero, deja 3.800.

Si atraer un suscriptor cuesta 6.000 entre publicidad y tiempo, quien permanece un año lo compensa con holgura y quien se va en tres meses, no. Por eso la tasa de baja no es un dato de administración: decide si crecer es buena idea. Antes de invertir en atraer, averigua por qué se van. Una encuesta de dos preguntas al cancelar, opcional, da pistas: demasiado caro, demasiados libros sin leer, contenido repetido, problemas de entrega.

Hay además un desfase. Las cuotas mensuales dan poco al comienzo, mientras los libros deben imprimirse en cantidad. Con un libro por trimestre, la imprenta cobra antes de que se hayan reunido las tres cuotas. Calcula el saldo mes a mes, como en el calendario de Consignación, devolución y descuentos, y decide si necesitas un plan anual, un adelanto o una tirada menor.

### Entregar varios títulos sin cansar

Las suscripciones que sostienen a sus miembros suelen combinar regularidad y criterio: algo que la persona no habría elegido sola pero agradece recibir. Eso exige una línea editorial clara. Si cada entrega parece escogida por lo que sobraba en bodega, la confianza se gasta rápido. Anuncia el tema o el periodo, permite saltar un envío si tu operación lo soporta y avisa con tiempo de los cambios.

También puedes ofrecer niveles, como solo digital o impreso, pero cada nivel multiplica la operación, las preguntas y los errores. Empieza con uno.

### La oferta: qué se vende exactamente

Una oferta clara dice qué recibe la persona, cuándo, cuánto cuesta en total, cómo se envía y qué pasa si algo falla. Compara dos frases. «Suscríbete a Faro Chico y recibe sorpresas»: no permite saber qué se paga. «Cuatro envíos al año, uno cada tres meses: un libro de vida práctica y una ficha impresa; 48.000 al año, envío incluido en la ciudad, cancelación en cualquier momento antes del siguiente cargo»: permite decidir.

El **precio** se fija a partir de costos y valor percibido. Para cuatro envíos, con libro a 4.000 de impresión y regalía media, material de 700 y envío de 3.500, cada entrega cuesta unas 8.200, sin contar tiempo ni ficha: 32.800 al año. A 48.000 quedan 15.200 para estructura, comisiones, riesgo y trabajo. Si el envío se encarece un 30 %, se restan 4.200.

### Fijar el precio directo sin dañar otros canales

Donde hay precio fijo, la venta directa no puede rebajarlo libremente; donde no lo hay, puede, pero tensa la relación con las librerías. La solución habitual es mantener el precio de tapa y ofrecer valor propio: dedicatoria, material complementario, envío incluido a partir de cierta cantidad o acceso a una actividad. Comprueba que esos beneficios no estén prohibidos como descuento encubierto en tu país. La clase Precios fijos y políticas de descuento lo desarrolla.

### La operación: el trabajo que no se ve

Escribe el recorrido de un pedido: llega, se confirma el pago, se revisa la dirección, se prepara, se despacha, se avisa, se atiende y se cierra. Asigna a cada paso una persona, un tiempo y un plazo. Agrega los casos anormales: pago rechazado, sin stock, paquete perdido, libro dañado, comprador que quiere cambiar de dirección. Para cada uno, escribe la respuesta por defecto.

El **servicio al cliente** es parte del producto. Responder en un plazo anunciado, con nombre propio y solución concreta, convierte un reclamo en confianza. El silencio la destruye.

### Devoluciones y reclamos en la venta directa

Escribe la política antes de la primera venta y ponla donde se lee antes de pagar. Debe decir en qué casos se devuelve el dinero, en qué plazo, quién paga el envío de vuelta, en qué estado debe llegar el libro y cómo se pide. La normativa de consumo suele fijar mínimos que la política no puede rebajar, y varía de un país a otro.

Distingue los reclamos. Un libro defectuoso se repone o se reembolsa sin discusión. Un paquete perdido se gestiona con el transportista, pero el comprador necesita respuesta mientras tanto. Un arrepentimiento puede o no ser un derecho según el lugar y el tipo de producto. Una plantilla de respuesta para cada caso, con nombre y fecha de resolución, ahorra tiempo y evita improvisar con enojo.

Registra cada reclamo con su causa. Si tres personas dicen que llegó con esquinas dobladas, el problema está en el embalaje y se resuelve en la logística, no en el correo de disculpa.

### Los datos de quien compra

Para vender necesitas nombre, dirección, contacto y datos de pago, que suele manejar el proveedor de cobro. Cada dato tiene una **finalidad**. Pedir la fecha de nacimiento para enviar un libro no la tiene. Para enviar boletines o promociones se requiere, en muchas jurisdicciones, un consentimiento separado, con una forma simple de darse de baja. Guarda lo mínimo, protege el acceso y define cuánto tiempo conservarás.

El bloque de Propiedad intelectual y derechos trató la protección de datos de autores y lectores. Aquí se aplica: antes de abrir la tienda, lee la norma que te corresponda o pide orientación. No es asesoría legal.

![Cuatro cuadrantes que cruzan la capacidad de llegar a los lectores con la capacidad operativa de cumplir los pedidos](../../../assets/diagramas/clases/39-06-3.svg)

El cuadro cruza dos capacidades que la venta directa exige. Sostiene que una buena comunidad sin operación produce reclamos y una buena operación sin público produce una tienda vacía. No asigna puntos ni reemplaza las cifras; es un primer filtro antes de calcular.

### Cuándo cerrar un canal

Decidir de antemano cuándo parar evita sostener por inercia algo que no funciona. Un criterio puede ser que, tras seis meses, las ventas directas no cubran sus costos fijos y el tiempo que exigen, y que tampoco aporten algo que valga por sí mismo, como preventas útiles o contacto con lectores. Cerrar no es fracasar: es liberar horas para lo que sí rinde. Si cierras, avisa, completa los pedidos pendientes y explica dónde seguirá disponible el libro.

### Cuánto trabajo cabe en una persona

Antes de abrir un canal, escribe cuántas horas semanales puede dedicarle alguien sin descuidar la edición. Suma atención de mensajes, preparación, viajes al transportista, conciliación de cobros, actualización de la tienda y redacción de avisos. Con seis horas disponibles y veinte minutos por pedido entre todo, caben unos dieciocho pedidos por semana. Si la campaña promete cien en una semana, hace falta ayuda, un operador o un plazo más largo, y esa decisión se toma antes de cobrar.

El límite también protege a la persona. Las campañas que se apoyan en noches sin dormir funcionan una vez. Un canal directo sostenible se dimensiona para la semana corriente y tiene previsto qué hacer en la semana excepcional: horarios anunciados de respuesta, días de despacho y un texto listo que explique un retraso sin excusas largas.

### Probar antes de prometer

Antes de una suscripción, prueba con una venta única o una preventa acotada. Antes de una tienda con envíos a todo el país, empieza por tu ciudad. Antes de imprimir cientos para eventos, lleva treinta. Cada prueba te da datos: cuántos compran, cuánto cuesta atender, qué falla. Decide de antemano qué resultado te hará continuar, cambiar o parar.

## Ejemplo guiado

### Caso 1: la preventa de Huertos

Todo es inventado.

**Paso 1, objetivo.** Faro Chico quiere cubrir parte de la impresión de 1.000 ejemplares (3.000.000) antes de imprimir.

**Paso 2, margen.** Por pedido directo: 15.000 menos 450 de cobro, 1.050 de preparación y 1.500 de regalía dejan 12.000 para pagar impresión y estructura. El envío lo paga el comprador.

**Paso 3, meta realista.** En una campaña anterior de la autora, ficticia, compraron 60 de cada 1.000 personas contactadas. Con 1.200 contactos serían 72 pedidos, que dejan 864.000. No cubre la tirada: cubre una parte y sirve como prueba.

**Paso 4, decisión.** Faro Chico imprimirá igualmente, con financiación propia, y usará la preventa para medir. No exigirá mínimo, pero sí publicará fecha y política de devolución.

**Paso 5, texto de la oferta.**

> «Preventa de *Huertos en poco espacio*. Precio 15.000, más envío según tu zona. Entrega estimada entre el 10 y el 20 de septiembre. Si cambiara la fecha, te avisaremos antes del 1 de septiembre y podrás pedir la devolución completa. Incluye una ficha de siembra por estación. Despachamos los martes y viernes».

**Paso 6, seguimiento.** La editorial registra pedidos, origen (correo, redes, evento) e incidencias. Al cierre comparará la conversión con la supuesta.

### Caso 2: la suscripción que no se abrió

La idea inicial era «cuatro libros al año». Al calcular, Faro Chico vio que solo tenía dos títulos previstos. Abrir la suscripción habría creado una promesa imposible. Reescribió la oferta, ficticia, así: «Dos libros al año y dos cuadernos de actividades», con una prueba de un año sin renovación automática. El cambio no garantiza éxito; reduce la diferencia entre lo prometido y lo producible.

### Caso 3: el pedido que salió mal

Caso ficticio. Un comprador escribe: «Pedí dos ejemplares y llegó uno. Era un regalo para el sábado».

**Paso 1, comprobar.** Se revisa el pedido, la lista de preparación y el peso declarado al despachar. El paquete salió con el peso de un solo libro: el error fue de preparación.

**Paso 2, responder pronto.** Respuesta redactada como muestra:

> «Lamentamos el error: el pedido eran dos y enviamos uno. El segundo sale hoy y esperamos que llegue el viernes. Si prefieres que te devolvamos su valor, respóndenos antes de las cinco de la tarde. No tienes que devolver nada».

**Paso 3, corregir el proceso.** Desde ese día, cada paquete con más de un ejemplar se pesa antes de cerrarlo y el peso se compara con el esperado, 260 gramos por libro más el embalaje.

**Paso 4, registrar.** El costo del reenvío se anota como incidencia. Si se repite, no es una excepción: hay que cambiar la forma de preparar.

**Paso 5, seguir.** El viernes la editorial revisa el estado del envío sin esperar a que el comprador pregunte, y le escribe una línea si hay demora. Un aviso propio, aunque traiga una mala noticia, deja a la persona margen para resolver su regalo de otra forma.

El caso muestra que la disculpa resuelve la relación y el registro resuelve el futuro. Además, evita prometer lo que no se controla: se dice «esperamos que llegue», no «llegará».

## Práctica

### Taller: tu oferta directa

**Materiales.** `costo-logistico.csv`, `escenarios-ingresos.csv`, una hoja de cálculo y, si tienes, datos de tu lista o redes.

**Tiempo.** Unos 100 minutos.

1. **Elegir forma (10 min).** Tienda, evento, preventa o suscripción, con la razón.
2. **Público (10 min).** A quién llegas realmente y cuántos.
3. **Margen (20 min).** Calcula por pedido y los costos fijos mensuales.
4. **Meta (15 min).** Cantidad necesaria y supuesto de conversión, declarado.
5. **Oferta (15 min).** Redacta el texto con precio, fecha, envío y devolución.
6. **Operación (20 min).** Recorrido del pedido con responsables y casos anormales.
7. **Datos y prueba (10 min).** Qué datos pides, con qué fin, y el criterio para seguir o parar.

**Entregables.** `oferta-directa.md` y `flujo-pedidos.md`.

### Ensayo general

Haz un pedido de prueba desde fuera: compra como lo haría un desconocido y anota cada duda o fallo.

## Ejercicios

### 1. Umbral de una tienda

Costos fijos 120.000 al mes, margen por venta 9.000. ¿Cuántas ventas cubren los fijos?

**Criterio de aceptación:** cálculo. **Solución:** 13,33; hacen falta 14 ventas, sin ganar nada todavía.

### 2. Bajas de suscripción

Empiezas con 100 suscriptores y pierdes 6 % de los que quedan cada mes. ¿Cuántos quedan a los tres meses?

**Criterio:** muestra la serie. **Solución:** 94, 88,36 y cerca de 83.

### 3. Preventa con demora

Redacta el aviso a los compradores cuando la imprenta se atrasa dos semanas.

**Criterio:** informa nueva fecha, opciones y plazo para elegir, sin culpar a terceros. **Pista:** el comprador quiere saber qué puede hacer.

### 4. Datos mínimos

Lista los datos que pedirías para un envío y justifica cada uno.

**Criterio:** nada sin finalidad y tiempo de conservación declarado. **Pista:** separa envío de marketing.

### 5. Comparar canales

Calcula el margen de 100 ejemplares vendidos en directo y por distribuidor con los supuestos de la clase.

**Criterio:** incluye horas. **Pista:** 9.000 y 1.800 son cifras antes de fijos; compara también el esfuerzo de vender cien.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Tienda sin ventas | No hay fuente de visitas | Crear relación antes o combinar canales |
| Preventa incumplida | Fecha sin margen | Calcular hacia atrás y avisar pronto |
| Pérdida en cada envío | No se calculó el costo | Cobrar envío o rediseñar |
| Suscripción sin contenido | Promesa mayor que la producción | Ofrecer solo lo que puedes entregar |
| Reclamos sin respuesta | Sin responsable ni plazo | Asignar y anunciar tiempos |
| Base de datos excesiva | Se pidió todo «por si acaso» | Recoger solo lo necesario |

El error más grave es cobrar sin poder entregar. No es solo un problema de reputación: puede haber obligaciones legales de devolución. El más frecuente es subestimar el trabajo de atención. Si cada pedido genera un mensaje y cada mensaje toma cinco minutos, cien pedidos son más de ocho horas que nadie había presupuestado.

## Autoevaluación

**1. ¿Qué es lo directo en la venta directa?**

<details><summary>Respuesta</summary>

La relación de venta entre editorial o autor y lector, sin que un comercio compre o revenda el libro. Pueden seguir existiendo proveedores de pago, tienda o transporte.

</details>

**2. ¿Por qué el margen mayor no basta para decidir?**

<details><summary>Respuesta</summary>

Porque exige atraer compradores, operar y atender, y tiene costos fijos. Importa lo que queda al final y cuántas ventas se logran.

</details>

**3. ¿Qué debe publicarse al abrir una preventa?**

<details><summary>Respuesta</summary>

Precio y contenido, fecha estimada, condiciones de devolución, qué pasa si se cancela o no alcanza el mínimo, y cómo se informarán los cambios.

</details>

**4. ¿Qué dos variables deciden la salud de una suscripción?**

<details><summary>Respuesta</summary>

La tasa de baja y el costo de adquirir suscriptores, junto con la capacidad de entregar lo prometido.

</details>

**5. ¿Cuándo conviene probar antes de lanzar?**

<details><summary>Respuesta</summary>

Casi siempre que la demanda es incierta: una preventa acotada o un evento dan datos a bajo riesgo, con un criterio definido para seguir o parar.

</details>

**6. ¿Por qué separar el consentimiento de marketing?**

<details><summary>Respuesta</summary>

Porque comprar no equivale en todas las jurisdicciones a aceptar publicidad. La persona debe poder elegir y darse de baja. Hay que verificar la norma aplicable.

</details>

**7. ¿Cómo evitar tensiones con librerías?**

<details><summary>Respuesta</summary>

Mantener el precio de tapa, ofrecer valor propio lícito, comunicar dónde comprar y no hacer promociones agresivas sin avisar.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Venta directa | direct-to-consumer | Venta sin comercio intermediario entre editorial o autor y lector. |
| Preventa | pre-order | Cobro o reserva antes de que el producto esté disponible. |
| Micromecenazgo | crowdfunding | Aportes de muchas personas a un proyecto a cambio de recompensas. |
| Suscripción | subscription | Pago periódico por entregas o acceso. |
| Tasa de baja | churn rate | Proporción de suscriptores que cancela en un periodo. |
| Costo de adquisición | acquisition cost | Lo que cuesta, en dinero o tiempo, conseguir un cliente. |
| Umbral | threshold | Mínimo de pedidos que justifica continuar. |
| Consentimiento | consent | Autorización libre e informada para un tratamiento de datos. |

## Evidencia y criterio de aceptación

El artefacto es `oferta-directa.md`: propuesta de oferta directa o suscripción con precios, costos y plan operativo.

Lista de verificación:

- La oferta dice qué, cuándo, cuánto, cómo se envía y cómo se devuelve.
- Hay margen por pedido y costos fijos.
- La meta se apoya en un supuesto declarado.
- El flujo de pedidos tiene responsables, plazos y casos anormales.
- Se detallan datos recogidos, finalidad y conservación.
- Hay criterio para continuar, modificar o parar.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Oferta | Vaga | Completa y comprensible | Probada con una persona ajena |
| Números | Solo precio | Margen y umbral | Escenarios y sensibilidad |
| Operación | No descrita | Flujo básico | Casos anormales y plan de demora |

## Límites

La clase no cubre la construcción técnica de una tienda, la seguridad informática ni la contabilidad. Las condiciones de plataformas de pago, de tienda y de financiación colectiva cambian: verifícalas vigentes. Todas las cifras son inventadas.

Las ventas a distancia, las suscripciones, los impuestos y la protección de datos están regulados de manera distinta en cada país; esto no es asesoría legal. En accesibilidad, comprueba que la tienda se pueda usar con teclado y lector de pantalla, con textos claros y formularios con etiquetas. Si usas inteligencia artificial para redactar ofertas o responder clientes, revisa cada dato, no le des información personal innecesaria y declara su uso cuando corresponda.

### ¿Debo vender en mi web si ya tengo distribuidor?

Se puede, si el acuerdo lo permite. Revisa la cláusula de exclusividad antes, como viste en Distribuidores y mayoristas. Muchas editoriales mantienen la tienda propia sobre todo como punto de información, preventas, fondo difícil de encontrar y contacto con lectores, sin buscar competir por precio con las librerías.

### ¿Puedo usar la lista de talleres de la autora para vender?

Depende de para qué dieron su correo y de la norma aplicable. Que sea la autora quien envíe su propio mensaje, con opción de baja, suele ser más claro que traspasar la lista a la editorial sin aviso.

### ¿Qué hago si quiero cerrar una suscripción?

Avisa con anticipación, completa o devuelve lo cobrado y no entregado, deja de cargar y borra o conserva los datos según corresponda.

## Fuentes

- Giles Clark y Angus Phillips, *Inside Book Publishing*, varias ediciones. Qué respalda: la venta directa como canal de la editorial (sugerida, no consultada en esta versión).
- Michael Bhaskar, *The Content Machine*, 2013. Qué respalda: la relación directa con lectores en la edición contemporánea (sugerida, no consultada en esta versión).
- John B. Thompson, *Book Wars*, 2021. Qué respalda: los cambios en canales directos, suscripciones y micromecenazgo (sugerida, no consultada en esta versión).
- Parlamento Europeo y Consejo, Reglamento (UE) 2016/679, General de Protección de Datos. Qué respalda: principios de finalidad y minimización de datos en la Unión Europea (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Esta clase usa lo aprendido en Logística y almacenaje y en Consignación, devolución y descuentos. Los eventos se desarrollan en Ferias del libro y eventos y los precios en Precios fijos y políticas de descuento. Para construir la comunidad que la venta directa necesita, el bloque de Marketing del libro y comunidad es el siguiente lugar.

El siguiente paso es Ventas institucionales y compras públicas. Allí el comprador deja de ser una persona con un carrito y pasa a ser una organización con reglas, plazos y documentos. La lógica cambia por completo: lo que allí pesa es cumplir un procedimiento.

---

<div align="center">

**[← Clase 39.05](../../39/05/README.md) · [📘 Bloque 39](../../../partes/39-cadena-de-suministro-distribucion-y-ventas.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 39.07 →](../../39/07/README.md)**

[⏮ Bloque 38](../../../partes/38-direccion-y-gerencia-editorial.md) · [Bloque 40 ⏭](../../../partes/40-marketing-del-libro-y-comunidad.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
