<div align="center">

# 📗 Clase 42.06 — Analítica de plataformas de autopublicación

**Bloque 42 · Datos, analítica y economía editorial · clase 6 de 18**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 42.05](../../42/05/README.md) · [📘 Bloque 42](../../../partes/42-datos-analitica-y-economia-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 42.07 →](../../42/07/README.md)**

[⏮ Bloque 41](../../../partes/41-historia-del-libro-y-de-la-edicion.md) · [Bloque 43 ⏭](../../../partes/43-critica-y-teoria-literaria.md)

</div>

---

**Roles que más usan esta parte:** [Gerente comercial y de ventas](../../../roles/gerente-comercial-ventas.md) · [Gerente de marketing editorial](../../../roles/gerente-marketing-editorial.md) · [Analista de datos editoriales](../../../roles/analista-datos-editoriales.md)

## Antes de empezar

En las clases anteriores mediste tus propios registros y diseñaste un panel. Ahora te encuentras con datos que otros producen para ti: los que entregan las plataformas de autopublicación y de distribución digital. De la clase sobre autopublicación traes el funcionamiento de estas plataformas; de la de economía del autor que verás después, el vocabulario de regalías.

El caso conductor es una autora inventada, **Camila Rojas**, que publica una novela breve en tres plataformas. Una semana hace una promoción y, al mirar su panel, ve que las páginas leídas se han multiplicado y las ventas casi no se han movido. ¿Fracasó la promoción? ¿Tuvo éxito? Antes de responder necesita saber qué cuenta cada cifra, cuándo se actualiza y qué no puede ver.

Vas a producir `informe-plataformas.md`: un **informe comparativo de los datos disponibles en tres plataformas**, con definiciones y fecha de consulta. Las condiciones y los informes de las plataformas cambian con frecuencia; lo que aquí se describe se consultó en una fecha concreta y debes verificar su vigencia.

## Resultados de aprendizaje

Al terminar la clase podrás:

1. Describir los tipos de informes habituales: ventas o pedidos, lectura por suscripción, regalías estimadas y pagos, tráfico y promociones.
2. Distinguir un pedido, un pedido procesado, una regalía estimada, una confirmada y un pago.
3. Explicar retrasos y diferencias de fecha que impiden sumar o comparar cifras directamente.
4. Analizar un resultado de promoción sin confundir páginas leídas con unidades vendidas.
5. Documentar las definiciones de tres plataformas con fecha de consulta.
6. Reconocer lo que los informes no muestran sobre las personas lectoras.

## Por qué importa

Para muchos autores autopublicados el panel de la plataforma es la única ventana a sus ventas. Si lo lee mal, decidirá sobre precio, publicidad y próximos libros con una imagen distorsionada. Puede creer que ganó dinero que aún está sin confirmar, o que una campaña no hizo nada porque mira solo una métrica.

Cada plataforma construye sus cifras con reglas propias. No existe una «venta» universal: la fecha que cuenta, el momento en que se procesa un pedido, la moneda y la forma de tratar un reembolso cambian. Por eso el trabajo de esta clase es leer definiciones antes que números.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Pedido y procesamiento | Una compra pasa por estados antes de contar | El recuento inicial no es definitivo |
| Lectura por suscripción | Se mide en páginas u otra unidad | No equivale a ejemplares vendidos |
| Regalías | Se estiman y luego se confirman | No son caja hasta que se pagan |
| Retrasos | Cada informe se actualiza a su ritmo | Las comparaciones inmediatas engañan |
| Definiciones | Cada empresa cuenta a su manera | Sumar entre plataformas requiere reglas |
| Datos del lector | Casi no se entregan | No sabes quién compró ni si terminó |

## La idea, paso a paso

### Qué entregan las plataformas

Los informes de una plataforma de autopublicación o de distribución digital suelen reunir varias familias. **Ventas o pedidos**: cuántas unidades se compraron, de qué formato y en qué tienda o país. **Lectura por suscripción**: cuando el libro está disponible en un servicio de tarifa plana, alguna medida de lectura, como páginas. **Regalías**: cuánto corresponde al autor, a veces estimado y a veces confirmado. **Pagos**: cuánto se transfirió y cuándo. **Promociones y publicidad**: resultados de ofertas y campañas dentro de la tienda. Algunas añaden **tráfico** o vistas de la ficha del libro, y **reseñas** visibles.

No todas ofrecen todo. Un agregador que reparte tu libro a muchas tiendas depende de lo que cada tienda le comunique. Una tienda con su propio programa de suscripción puede medir lectura; otra, no. Antes de comparar, haz el inventario de qué existe en cada una.

### La vida de una venta

Una compra no es un punto, es un camino con estados. Alguien pide el libro; la tienda procesa el pago o el envío; la venta aparece en un informe; el mes se cierra y las cifras se consolidan; semanas o meses después llega el pago. En cualquier paso puede haber cancelaciones o reembolsos.

Un ejemplo documentado: la ayuda de Amazon KDP, consultada el 2026-12-26, indica que los pedidos de ebooks aparecen en el tablero dentro de las 24 horas, que los de libros impresos aparecen dentro de las 24 horas posteriores al envío y que los pagos se realizan 60 días después del final del mes en que se informó la venta. Son condiciones de una empresa en una fecha; no las traslades a otra, y verifica si siguen vigentes.

La consecuencia práctica es que el número que ves hoy sobre hoy es el menos fiable de todos.

![Secuencia de estados de una venta en una plataforma: pedido, procesamiento, aparición en informes, cierre mensual y pago](../../../assets/diagramas/clases/42-06-1.svg)

La secuencia muestra por qué un mismo libro puede tener varias cifras correctas a la vez según en qué estado se mire. Sostiene la conclusión de que hay que declarar el estado: pedido, procesado, estimado o pagado. Deja de valer si se asume que todas las plataformas tienen las mismas etapas o plazos, o que la secuencia es lineal cuando hay reembolsos que vuelven atrás.

### Regalías estimadas, confirmadas y pagadas

Una **regalía** es la parte que corresponde al autor por una venta o lectura según las condiciones aceptadas. En los informes aparece a menudo una **estimación**, calculada antes de que se confirme el cobro. Puede variar por el tipo de cambio, por devoluciones o porque la base de cálculo, como el valor de una página leída, se fija al cierre del mes.

No sumes estimaciones como si fueran ingresos. En tu planilla crea tres columnas: **estimado**, **confirmado** y **pagado**. Cuando un estimado se confirma, se mueve; cuando se paga, también. Así puedes decir: «este mes estimo tanto; me han confirmado tanto de meses anteriores; han entrado en mi cuenta tanto». Esa separación te protege de gastar dinero que aún no existe.

### Páginas leídas: otra unidad

En los modelos de suscripción, el autor suele cobrar según lectura y no según compra. La plataforma define una unidad, a veces una **página normalizada**, para que distintos tamaños de letra y dispositivos sean comparables. En KDP esa unidad se conoce como KENP, y la ayuda indica que las cifras mensuales pueden cambiar y se finalizan hacia el día 15 del mes siguiente, además de que los acumulados tardan uno o dos días en aparecer en el tablero.

Las páginas leídas no son unidades vendidas, ni lectores, ni libros terminados. Si tu libro tiene 250 páginas normalizadas y el informe muestra 12.000 páginas en una semana, podrías decir que equivale a 48 lecturas completas del libro, pero solo como equivalencia aritmética: pueden ser cien personas que leyeron 120 páginas cada una, o diez que lo releyeron. El informe no lo dice.

![Tres medidas de una plataforma que no se suman entre sí: unidades compradas, páginas leídas por suscripción y regalías estimadas o confirmadas](../../../assets/diagramas/clases/42-06-2.svg)

La comparación separa tres magnitudes. Lo que se ve es que cada una responde a una pregunta distinta: cuántos, cuánto se leyó, cuánto corresponde pagar. Sostiene la regla de no sumarlas. Deja de valer si una plataforma publica una conversión propia; aun así, la conversión es una regla suya y debe quedar escrita.

### La promoción de Camila

El ejemplo del temario: tras una promoción, las páginas leídas suben y las ventas no. Con cifras inventadas: la semana anterior, 38 unidades y 3.000 páginas; la semana de la promoción, 40 unidades y 12.000 páginas.

Hay varias explicaciones posibles, y el panel solo no decide entre ellas. Quizá la promoción llegó a personas suscritas al servicio, que leyeron sin comprar. Quizá hubo un grupo que ya tenía el libro pendiente y lo leyó esa semana. Quizá el aumento viene de ventas o préstamos anteriores cuya lectura se registra con retraso. O la promoción apenas influyó y una mención en otra parte explica el salto. Camila puede contrastar: ¿cuándo empezó a subir la lectura, antes o después de la promoción?, ¿qué pasaba el año anterior en esas semanas?, ¿hubo otra acción simultánea?

La conclusión prudente es: «la lectura registrada aumentó durante la promoción; las unidades no variaron de forma apreciable; no puedo atribuir el aumento a la promoción con los datos disponibles». Es menos satisfactoria y más útil.

### Retrasos y fechas que no coinciden

Las plataformas cuentan el tiempo de formas distintas. Algunas fechan la venta en su zona horaria, de modo que una compra del primero de enero en un país puede aparecer como del 31 de diciembre. La ayuda de Google Play Books, consultada el 2026-12-26, advierte que sus fechas de informe usan hora del Pacífico, que sus informes de ventas están disponibles uno o dos días después de la transacción y que los de ingresos aparecen alrededor de cinco días hábiles después de terminado el mes. También distingue la fecha de la transacción de la fecha en que el editor recibió el pago.

Si comparas el mes de una plataforma, basado en la fecha de compra, con el mes de otra, basado en la fecha de cobro, habrás comparado meses distintos. Anota en tu informe qué fecha usa cada una.

### Cifras estimadas en los agregadores

Un agregador muestra lo que las tiendas le comunican y, en ocasiones, completa los huecos con estimaciones. La ayuda de Draft2Digital consultada el 2026-12-26 explica que sus gráficos muestran cifras estimadas a partir de clics en el botón de compra, que un clic no garantiza una compra completada, y que las cifras que sirven para la contabilidad son las finales de las tiendas en los informes de regalías. Es un buen ejemplo de por qué hay que leer la definición: el gráfico sirve para ver tendencia, no para declarar unidades.

Si tu panel mezcla esos clics con ventas confirmadas de otra tienda, inflará resultados sin que nadie lo note. Marca cada cifra con su naturaleza.

### Lo que no te dicen

Las plataformas rara vez entregan datos sobre quién compró. No sabrás edad, motivo, si el comprador ya te conocía ni si terminó el libro, salvo lo que la tienda publique de forma agregada. Tampoco sabrás por qué la tienda mostró tu libro a unas personas y no a otras: los algoritmos de recomendación no son públicos y solo se infieren.

Las reseñas son voluntarias y autoseleccionadas, como viste al hablar de fuentes. Sirven para descubrir problemas, por ejemplo errores de maquetación que varios mencionan, no para medir la opinión del conjunto.

![Cuatro cuadrantes que cruzan dato disponible o ausente con dato sobre el libro o sobre la persona lectora](../../../assets/diagramas/clases/42-06-3.svg)

El cuadro cruza lo que el informe tiene o no con si se refiere al libro o a la persona. La conclusión que sostiene es que casi todo lo disponible trata sobre transacciones y muy poco sobre lectores. Deja de valer en los casos en que tú misma recoges datos con consentimiento, por ejemplo mediante un boletín, que ya no son datos de la plataforma.

### Posiciones y categorías

Muchas tiendas muestran una posición del libro dentro de una categoría. Es un número relativo que depende de la categoría, del periodo y de una fórmula no publicada. Puede subir porque vendiste más o porque otros vendieron menos. Una captura de «número uno» en una categoría muy pequeña puede corresponder a muy pocas unidades. No la uses como medida de ventas ni la presentes como mérito sin contexto.

### Comparar tres plataformas

Para un informe comparativo, usa siempre las mismas preguntas: ¿qué informes ofrece?, ¿qué unidad cuenta cada uno?, ¿qué fecha usa?, ¿con qué retraso?, ¿es estimado o confirmado?, ¿en qué moneda?, ¿qué descargas permite?, ¿cómo trata reembolsos?, ¿qué datos de lector entrega? Donde no encuentres la respuesta, escribe «no documentado» en lugar de suponerla.

Para sumar entre plataformas, define una unidad común y sus exclusiones. Por ejemplo: «unidades confirmadas por compra, sin préstamos ni páginas leídas, fecha de transacción, cierre del mes». Lo que no encaje queda en columnas separadas. Y convierte monedas con un criterio escrito y una fecha, o no las sumes.

### Descargar, guardar y no perder historia

Los paneles cambian de diseño, limitan el periodo visible o sustituyen informes. Descarga tus datos con una periodicidad fija y guarda los archivos originales con la fecha en el nombre. No todos los informes se pueden descargar; la ayuda de KDP, por ejemplo, señala que algunos sí y otros no. Si algo solo se ve en pantalla, anota la cifra con la fecha y una captura, sabiendo que es evidencia débil.

Al descargar, revisa el formato de fecha y el separador decimal, porque una hoja de cálculo puede interpretar mal un archivo de otro país y convertir una cifra en otra. La clase de hojas de cálculo trata este problema.

### Publicidad dentro de la plataforma

Algunas tiendas ofrecen publicidad de pago con su propio informe: impresiones, clics, gasto y ventas atribuidas. La atribución la define la plataforma, con una ventana de tiempo que puede contar ventas que habrían ocurrido igual. Compara el gasto con las regalías confirmadas, no con el precio de venta, y sé cauta al atribuir. La clase de analítica de campañas desarrolla estas métricas.

### Cambios de reglas

Las condiciones de una plataforma pueden cambiar: porcentajes, programas, formas de calcular. Si tu serie muestra un salto, revisa antes si hubo un anuncio de cambio. Guarda copia o nota de las condiciones vigentes en cada periodo, con la fecha. Sin ese registro, atribuirás a tus acciones efectos que vinieron de una regla nueva.

### Reembolsos, devoluciones y ventas que se deshacen

Una venta puede deshacerse. En los formatos digitales, la persona puede solicitar un reembolso según las reglas de la tienda; en los impresos puede haber devoluciones o pedidos anulados antes del envío. En los informes, el reembolso puede aparecer como una línea negativa, a veces en un periodo posterior al de la venta. Google Play Books, por ejemplo, documenta que sus líneas de transacción distinguen entre ventas y reembolsos, y que la fecha de cobro de un reembolso corresponde al pago que afectó.

Para tu planilla, no borres la venta original. Registra el reembolso como un movimiento aparte con su fecha, igual que hiciste con las devoluciones de librería. Así las ventas netas se calculan sin perder el rastro. Una tasa de reembolsos anormalmente alta merece revisión: puede indicar que la descripción promete algo distinto de lo que el libro entrega, que el archivo tiene fallos de maquetación o que alguien compró por error. El informe no te dirá cuál; las reseñas y la revisión del archivo sí pueden orientar.

### Monedas y países

Muchas plataformas venden en varias tiendas nacionales y pagan según la moneda de cada una o convierten a una sola. Los totales convertidos dependen del tipo de cambio aplicado y de la fecha de conversión. Dos meses con las mismas unidades pueden dar regalías diferentes solo por el cambio.

La regla útil es analizar en **unidades** para entender la demanda y en **moneda original** para entender el ingreso, convirtiendo solo para totales y dejando escrito el tipo de cambio y su fecha. Si observas que «bajaron los ingresos», comprueba primero si bajaron las unidades, el precio, la proporción de países o el cambio. Son causas distintas con respuestas distintas.

### Préstamos, descargas gratuitas y muestras

No toda descarga es una venta. Algunos sistemas permiten prestar un libro, descargarlo gratis durante una promoción o leer una muestra. Las cifras de descargas gratuitas pueden ser enormes comparadas con las ventas y son fáciles de presentar como éxito. Separa siempre las **unidades pagadas** de las **gratuitas** y de las muestras.

Una promoción gratuita puede tener sentido si su objetivo es dar a conocer una serie o reunir reseñas, pero solo puedes juzgarlo si definiste antes qué esperabas medir: por ejemplo, ventas del segundo libro en las semanas siguientes. Sin esa definición, el número de descargas es un adorno.

### Libros en serie y el efecto sobre otros títulos

Para autores con varios títulos, la unidad de análisis no siempre es el libro. Una promoción del primer volumen puede no mover sus ventas y sí las de los siguientes, o ninguna. Si miras solo la ficha del libro promocionado, no verás el efecto en la serie. Construye una tabla por serie o por autor, con las unidades de cada título por semana, y marca las acciones. No atribuyas a la acción todo aumento posterior: la comparación con semanas equivalentes y sin acciones es la única defensa razonable, y aun así débil.

Camila, en el ejemplo, tiene una sola novela breve. Para ella la pregunta de serie no aplica todavía; su utilidad es saberlo antes de publicar un segundo libro y preparar la planilla.

### El informe de tráfico y la vista previa

Algunas tiendas informan visitas a la ficha o a la vista previa. Google Play Books, en la ayuda consultada, define la «visita al libro» como una persona única que ve el libro en Google Books, distingue las visitas en que se abrieron páginas de muestra e incluye una tasa de clics en el enlace de compra. También advierte que el tráfico de Google Play no está incluido en ese informe. Es un ejemplo claro de por qué el alcance de un número es parte del número: quien lo lea como «visitas en Google Play» se equivocará.

Si tienes visitas y ventas, puedes calcular una **conversión** aproximada: ventas divididas por visitas. Con cifras inventadas, 12 ventas sobre 400 visitas, 3 %. Pero verifica que ambas se refieran al mismo periodo, la misma tienda y las mismas personas. Si las visitas son de un sistema y las ventas de otro, la división no describe nada. Con pocas unidades, además, el porcentaje cambia mucho por una sola venta.

### Cuando las cifras de una plataforma no cuadran entre sí

Dentro de la misma empresa puede haber informes que no coinciden. Las propias ayudas lo explican en parte: distintos informes se actualizan con ritmos distintos, usan zonas horarias distintas o presentan estimaciones frente a pagos. Antes de sospechar un error, pregunta: ¿ambos informes miden lo mismo?, ¿la misma fecha de corte?, ¿la misma zona?, ¿uno es estimado y otro confirmado?

Si después de eso la diferencia persiste, guarda las capturas y los archivos con fecha y contacta con el soporte. Pregunta de forma concreta: «el informe A del mes tal muestra tantas unidades y el informe B tantas; ambos descargados el día tal; ¿qué explica la diferencia?». Una consulta así recibe respuesta más útil que «las cuentas están mal».

### Dependencia de una sola fuente

Si todo tu negocio se mide con el panel de una sola plataforma, un cambio en sus informes puede dejarte sin serie comparable. Guarda tu propio registro mensual con pocas columnas: unidades pagadas, páginas, estimado, confirmado y pagado, con la fecha de descarga. Es poco trabajo y conserva tu historia aunque cambie el diseño o se cierre un programa. La clase sobre economía de plataformas extiende esta idea a la dependencia de la distribución misma.

### Información que solo puedes obtener preguntando

Cuando el informe calla, a veces puedes preguntar. A tus lectores cercanos, cómo encontraron el libro; a quienes te invitan a talleres, cuántos ejemplares se vendieron; a una librería que te vende, si alguien lo pidió. Son respuestas pequeñas y autoseleccionadas, pero llenan huecos sobre motivos que ninguna plataforma entrega. Anótalas como testimonios, con fecha, y no las conviertas en porcentajes.

### La frecuencia de revisión y el error de la primera semana

La primera semana de una publicación es la más observada y la menos informativa. Los primeros pedidos suelen venir de personas cercanas, los informes aún están incompletos y las cifras de lectura tardan en acumularse. Si ajustas el precio, cambias la portada y compras publicidad en esos días, no sabrás qué hizo efecto. Fija de antemano cuándo evaluarás, por ejemplo al cerrar el primer mes completo, y qué indicadores mirarás. Entre tanto, revisa solo errores graves: una ficha mal escrita, un archivo defectuoso, un precio equivocado. Esos sí se corrigen de inmediato.

### Una plantilla mensual que sobrevive a los cambios

Una plantilla mínima lleva estas columnas: mes, plataforma, formato, unidades pagadas, unidades gratuitas, páginas leídas, regalía estimada, regalía confirmada, regalía pagada, moneda, tipo de cambio y fecha de descarga. La última columna es la que más se olvida y la que permite saber si una cifra era provisional cuando se anotó. Cuando una plataforma corrige un mes pasado, añade una fila de ajuste en lugar de reescribir la anterior. Así puedes explicar por qué un total de marzo cambió en mayo sin depender de tu memoria.

### Qué pedir a quien te distribuye

Si publicas a través de una editorial, un colectivo o un agregador, acordar por escrito qué datos recibirás evita discusiones posteriores: qué informe, con qué periodicidad, con qué definiciones, en qué formato descargable y durante cuánto tiempo se conservará. Pide también que te avisen de cambios en la forma de informar. Muchos desacuerdos sobre «las ventas» son, en realidad, desacuerdos sobre qué se entregaría y cuándo. Los términos contractuales dependen de cada caso y de la ley aplicable; la consulta con un profesional puede ser oportuna antes de firmar.

Para un autor con editorial, además, el informe de la plataforma no sustituye a la liquidación de regalías. La liquidación sigue las reglas del contrato, que pueden incluir reservas por devoluciones o deducciones que ninguna plataforma muestra. Compara ambas y pregunta las diferencias con respeto y con datos.

### Datos de tus lectores y la tentación de reunirlos

Para compensar lo que la plataforma no muestra, podrías invitar a lectores a tu boletín desde el propio libro. Es una práctica común y puede ser legítima si informas qué harás con los datos, pides consentimiento y permites darse de baja. Revisa también las condiciones de la tienda sobre enlaces dentro del libro, que cambian y deben verificarse. El tratamiento de datos personales depende de la ley aplicable.

## Ejemplo guiado

### Caso: tres plataformas, una novela

El siguiente informe es un ejercicio. Las cifras son inventadas y las descripciones de las plataformas se basan en sus páginas de ayuda consultadas el 2026-12-26, que debes volver a comprobar.

**Paso 1: inventario de informes.**

| Aspecto | Tienda con suscripción (KDP) | Tienda Google Play Books | Agregador (Draft2Digital) |
| --- | --- | --- | --- |
| Unidad principal | Pedidos y páginas KENP | Transacciones de venta | Estimaciones y regalías por tienda |
| Retraso documentado | Horas a días; KENP final hacia el 15 | 1 a 2 días; ingresos tras el mes | Depende de cada tienda |
| Estimado o final | Estimado hasta el cierre | Ventas y, aparte, ingresos | Gráficos estimados; regalías finales |
| Fecha usada | Según informe | Transacción y cobro, hora del Pacífico | Según la tienda de origen |
| Datos del lector | Muy limitados | Muy limitados | Muy limitados |

**Paso 2: regla de suma.** Camila decide: sumar solo compras confirmadas, sin préstamos ni páginas; dejar las páginas aparte; no sumar monedas sin conversión fechada.

**Paso 3: analizar la semana de la promoción.** Antes: «La promoción fracasó: casi no vendí». Con las páginas añadidas sin pensarlo: «Fue un éxito: cuatro veces más lectura». Ambas son precipitadas.

**Paso 4: redacción.**

> «En la semana de la promoción la lectura registrada en el servicio de suscripción subió de 3.000 a 12.000 páginas (unas 48 equivalencias de libro completo, no lectores) y las compras pasaron de 38 a 40. La lectura comenzó a subir dos días antes de la promoción, así que otra causa es posible. Repetiré la comprobación con una segunda promoción en un mes sin otras acciones».

**Paso 5: qué pediría a la plataforma y no tiene.** El perfil de quien leyó y el origen del salto. Queda como hueco declarado.

### Cómo presentar el hallazgo a otra persona

Si Camila tiene que explicar la semana a una socia o a quien le ayuda con la difusión, conviene un formato de cuatro líneas: qué se esperaba, qué se observó, qué no se sabe y qué se hará. En su caso: «Esperaba más compras con la oferta. Observé compras casi iguales y muchas más páginas leídas. No sé si la promoción causó la lectura, porque empezó antes. Repetiré la oferta en un mes sin otras acciones y anotaré el día de inicio». Cabe en un mensaje breve y evita que la socia recuerde solo «las páginas se cuadruplicaron».

Observa también qué se omite: no se dice cuántas personas leyeron, porque no se sabe, ni se presenta la equivalencia de libros completos como lectores. La disciplina de no afirmar lo que el informe no contiene es parte del informe mismo.

### Lo que Camila decide no hacer

Con los datos en la mano, Camila descarta tres reacciones tentadoras. No baja el precio de forma permanente, porque no sabe si el precio fue la causa de algo. No suspende la suscripción, porque la lectura registrada puede sostener una parte del ingreso cuando se cierre el mes y todavía no lo sabe. Y no anuncia en sus redes que su libro «se cuadruplicó», porque las páginas no son lectores y alguien podría pedirle cuentas. Decidir no actuar, con la razón escrita, es una decisión válida y a menudo la más prudente mientras el mes no cierra.

### Caso breve: el anticipo imaginario

Ignacio Reyes, ficticio, ve 600 unidades monetarias de regalías estimadas y encarga una portada nueva por 500 dando por hecho el ingreso. Al cierre, el estimado baja a 520 por reembolsos y tipo de cambio, y el pago llega dos meses después. No perdió dinero, pero se quedó sin caja entretanto. La regla que se impone: gastar sobre lo pagado, planificar con lo confirmado y observar lo estimado.

## Práctica

### Taller: informe comparativo

**Materiales.** Las páginas de ayuda de tres plataformas, tus informes si los tienes (o datos inventados), hoja de cálculo.

**Tiempo.** 120 minutos.

1. **Elección (5 min).** Tres plataformas, al menos una con suscripción o lectura.
2. **Lectura de ayuda (35 min).** Busca definiciones de cada informe. Anota dirección y fecha de consulta.
3. **Tabla (25 min).** Completa las preguntas comparativas; escribe «no documentado» donde corresponda.
4. **Descarga de muestra (15 min).** Si tienes cuenta, descarga un informe y revisa formato de fechas y decimales. Si no, crea un archivo inventado y marca «ficticio».
5. **Regla de suma (10 min).** Escribe qué sumarás y qué no.
6. **Caso (20 min).** Analiza una promoción real o inventada con hipótesis alternativas.
7. **Límites (10 min).** Lista lo que nadie de las tres te dice.

**Entregables.** `informe-plataformas.md` con la tabla, la fecha de consulta y la regla de suma; la hoja con los datos.

**Comprobación final.** Antes de entregar, elige tres cifras de tu informe al azar y responde para cada una: ¿qué unidad es?, ¿a qué fecha corresponde?, ¿es estimada, confirmada o pagada?, ¿de qué pantalla o archivo salió y cuándo? Si no puedes contestar las cuatro, la cifra no está lista para usarse.

## Ejercicios

Van de la lectura de estados a la formulación de hipótesis, en orden de dificultad creciente. Hazlos con tus datos si los tienes; si no, inventa cifras, márcalas como ficticias y conserva la regla de suma que escribiste en el taller.

### 1. Clasifica cifras

Indica si cada una es pedido, procesado, estimado, confirmado o pagado: un aviso de compra de hoy; la regalía de un mes aún no cerrado; una transferencia recibida; una venta de impreso ya enviada.

**Criterio de aceptación:** una razón por caso. **Pista:** pregunta si el dinero ya se movió.

### 2. Equivalencias prudentes

Un libro de 200 páginas normalizadas registra 9.000 páginas. ¿Qué puedes decir?

**Criterio:** no hablas de lectores. **Solución comentada:** equivale a 45 lecturas completas en aritmética; puede haber más o menos personas y no sabes si terminaron.

### 3. Meses que no coinciden

Una plataforma fecha por transacción en hora del Pacífico y otra por fecha de cobro. ¿Cómo comparas enero?

**Criterio:** propones una regla y declaras la limitación. **Pista:** si puedes, usa fecha de transacción en ambas; si no, presenta por separado.

### 4. Sumar sin inflar

Tienes clics de compra de un agregador y ventas confirmadas de otra tienda. Explica por qué no se suman y cómo mostrarlos.

**Criterio:** columnas separadas y etiquetas. **Pista:** un clic no garantiza una compra.

### 5. Hipótesis alternativas

Para un salto de páginas leídas, escribe tres causas distintas de la promoción y un dato que distinguiría cada una.

**Criterio:** cada dato es obtenible. **Pista:** mira el momento de inicio del salto.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Celebrar regalías estimadas como ingreso | No se separan estados | Columnas de estimado, confirmado y pagado |
| Sumar páginas y unidades | Unidades distintas tratadas como una | Indicadores separados |
| Juzgar una promoción el mismo día | Retrasos de actualización | Espera los plazos documentados |
| Comparar meses de plataformas sin revisar fechas | Zona horaria y criterio de fecha | Anota qué fecha usa cada una |
| Posición en ranking como volumen de ventas | Se confunde posición relativa con unidades | Repórtala como señal y con categoría |
| Perder el historial | No se descargan datos | Descarga periódica y copia original |

El error más caro es tratar estimaciones como dinero disponible. El más frecuente es juzgar una acción con datos incompletos porque el panel se ve actualizado. Ambos se evitan con una disciplina simple: antes de opinar sobre una cifra, decir su estado, su fecha y su unidad.

## Autoevaluación

**1. ¿Por qué un pedido no equivale a un ingreso?**

<details><summary>Respuesta</summary>

Porque puede cancelarse o reembolsarse, no estar procesado y no haberse pagado. El ingreso se conoce al confirmarse y la caja al pagarse.

</details>

**2. ¿Qué es una página normalizada y para qué sirve?**

<details><summary>Respuesta</summary>

Una unidad definida por la plataforma para comparar lectura entre dispositivos y tamaños de letra, y repartir pagos en modelos de suscripción. No es una página impresa ni un lector.

</details>

**3. Las páginas suben y las ventas no. ¿Qué concluyes?**

<details><summary>Respuesta</summary>

Que la lectura registrada aumentó y las compras no. La causa requiere más datos: momento del salto, otras acciones, comparación con periodos anteriores.

</details>

**4. ¿Por qué comparar fechas de dos plataformas puede fallar?**

<details><summary>Respuesta</summary>

Porque usan zonas horarias y criterios distintos, como fecha de transacción o de cobro.

</details>

**5. ¿Qué vale un gráfico basado en clics de compra?**

<details><summary>Respuesta</summary>

Para ver tendencia y reacción a una acción, no para contabilidad ni para declarar unidades vendidas.

</details>

**6. ¿Qué datos sobre la persona lectora suelen faltar?**

<details><summary>Respuesta</summary>

Identidad, motivo de compra, si terminó el libro y qué pensó, salvo reseñas voluntarias o agregados limitados.

</details>

**7. ¿Qué regla usarías para planificar gastos?**

<details><summary>Respuesta</summary>

Gastar sobre lo pagado, planificar con lo confirmado y tratar lo estimado como señal.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Pedido procesado | processed order | Compra que la tienda ya validó según su regla. |
| Regalía estimada | estimated royalty | Cálculo provisional antes del cierre o pago. |
| Página normalizada | normalized page | Unidad de lectura definida por una plataforma. |
| Agregador | aggregator | Servicio que distribuye un libro a varias tiendas. |
| Reembolso | refund | Devolución del dinero de una compra. |
| Atribución | attribution | Regla que asigna una venta a una acción. |
| Ventana de atribución | attribution window | Plazo en que se cuenta esa asignación. |
| Fecha de transacción | transaction date | Momento de la compra o reembolso. |
| Fecha de cobro | earnings date | Momento en que el editor recibe el pago. |

## Evidencia y criterio de aceptación

**Artefacto:** informe comparativo de los datos disponibles en tres plataformas con definiciones y fecha de consulta.

Lista de verificación:

- Tres plataformas con las mismas preguntas.
- Cada definición con dirección y fecha de consulta.
- Estados estimado, confirmado y pagado separados.
- Regla de suma escrita con exclusiones.
- «No documentado» donde no hay respuesta.
- Un caso analizado con hipótesis alternativas.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Capturas de paneles sin definiciones ni fechas |
| Suficiente | Tabla comparativa completa y fechada |
| Sólido | Además, regla de suma, caso con alternativas y huecos declarados |

## Límites

Las plataformas, sus informes, retrasos y condiciones cambian; todo lo descrito corresponde a la fecha de consulta y debe verificarse. Esta clase no compara cuál es mejor ni recomienda ninguna. Tampoco trata impuestos sobre regalías ni retenciones, que dependen de la ley aplicable; consulta a quien corresponda.

Si recoges datos de tus lectores para completar lo que las plataformas no dan, hazlo con consentimiento, lo mínimo necesario y respeto de la ley. Al usar inteligencia artificial para interpretar un informe, no pegues datos personales ni cifras confidenciales sin autorización, y comprueba lo que afirme sobre las condiciones de una plataforma, porque puede estar desactualizado. En accesibilidad, si compartes el informe, usa tablas con encabezados.

### ¿Con qué frecuencia debo mirar mis informes?

La que te permita decidir. Semanal para detectar problemas y mensual para cerrar cifras suele bastar. Mirarlos cada hora produce ansiedad, no información.

### ¿Qué hago si una plataforma deja de ofrecer un informe?

Conserva lo que descargaste, anota la fecha del cambio en tu serie y busca si existe un informe sustituto con otra definición. Si la definición cambia, no unas las series como si fueran la misma; preséntalas en tramos.

### ¿Puedo confiar en una captura de otro autor?

Solo como anécdota. No sabes qué periodo, categoría, estado ni si es representativa.

## Fuentes

- Amazon KDP, ayuda sobre KDP Reports: tipos de informes, plazos de actualización, cierre de KENP y pagos (oficial, consultada el 2026-12-26).
- Google Play Books Partner Center, ayuda sobre informes: informes de ventas, ingresos y tráfico de vista previa, fechas y plazos (oficial, consultada el 2026-12-26).
- Draft2Digital, ayuda sobre las cifras estimadas de sus gráficos: origen de las estimaciones y uso de los informes de regalías (oficial, consultada el 2026-12-26).
- Documentación de cada plataforma que incluyas en tu informe: definiciones y condiciones vigentes (sugerida, no consultada en esta versión).
- Alianza de Autores Independientes (ALLi), materiales sobre autopublicación: orientación de una asociación, no fuente primaria de las condiciones de las plataformas (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Se conecta con Autopublicación y plataformas online, con Autor profesional y negocio y, más adelante, con Economía de plataformas y algoritmos y Economía del autor.

La siguiente clase, Analítica web y de campañas, te lleva a medir lo que ocurre fuera de las tiendas: tu web, tu boletín y tus campañas, donde sí controlas parte de la medición y donde el respeto por la privacidad es especialmente delicado.

---

<div align="center">

**[← Clase 42.05](../../42/05/README.md) · [📘 Bloque 42](../../../partes/42-datos-analitica-y-economia-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 42.07 →](../../42/07/README.md)**

[⏮ Bloque 41](../../../partes/41-historia-del-libro-y-de-la-edicion.md) · [Bloque 43 ⏭](../../../partes/43-critica-y-teoria-literaria.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
