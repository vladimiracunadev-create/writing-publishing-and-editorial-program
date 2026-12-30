<div align="center">

# 📗 Clase 43.11 — Pronóstico de ventas y de tirada

**Bloque 43 · Datos, analítica y economía editorial · clase 11 de 18**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 43.10](../../43/10/README.md) · [📘 Bloque 43](../../../partes/43-datos-analitica-y-economia-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 43.12 →](../../43/12/README.md)**

[⏮ Bloque 42](../../../partes/42-historia-del-libro-y-de-la-edicion.md) · [Bloque 44 ⏭](../../../partes/44-critica-y-teoria-literaria.md)

</div>

---

**Roles que más usan esta parte:** [Gerente comercial y de ventas](../../../roles/gerente-comercial-ventas.md) · [Gerente de marketing editorial](../../../roles/gerente-marketing-editorial.md) · [Analista de datos editoriales](../../../roles/analista-datos-editoriales.md)

## Antes de empezar

En la clase anterior aprendiste a describir series, a valorar la variación y a no confundir señal con ruido. Ahora vas a mirar hacia delante. De las clases de producción física traes que imprimir tiene costos fijos y variables; de la de cadena de suministro, que las devoluciones llegan tarde y que reimprimir toma semanas.

El caso conductor es la editorial inventada **Ediciones Faro de Tinta**. Su editora ficticia, Lucía Paredes, tiene que decidir cuántos ejemplares imprimir de una novela de relatos sobre pescadores, de una autora nueva en la casa. La gerencia propone mil, porque «a mayor tirada, menor costo por ejemplar». Lucía sospecha que mil es demasiado, pero necesita mostrar en números y con supuestos por qué.

Vas a producir `pronostico.md` y una hoja con **tres escenarios, supuestos escritos, tirada recomendada y riesgo de cada decisión**. Las cifras son inventadas y sirven para aprender el método.

## Resultados de aprendizaje

Al terminar la clase podrás:

1. Definir con precisión qué pronosticas, en qué plazo y con qué unidades.
2. Construir una base a partir de series propias o de títulos comparables elegidos con criterios.
3. Aplicar ajustes declarados por promoción, precio, temporada y canal.
4. Armar escenarios bajo, medio y alto y explicar qué distingue cada uno.
5. Comparar tiradas según su resultado en cada escenario, incluida la opción de reimprimir.
6. Revisar el pronóstico con las primeras ventas y aprender de su error.

## Por qué importa

La tirada es una de las decisiones que más dinero comprometen en una editorial pequeña, y se toma antes de saber lo que ocurrirá. Imprimir de más inmoviliza caja y acumula ejemplares que quizá terminen saldados o destruidos. Imprimir de menos deja el libro agotado cuando empieza a venderse, o obliga a reimprimir a mayor costo y con prisa.

Nadie conoce el futuro. Un pronóstico no es una profecía: es una forma ordenada de decir qué creemos, por qué, y qué haremos si nos equivocamos.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Definición | Qué se cuenta y en cuánto tiempo | Sin ella no se puede comparar con lo real |
| Comparables | Libros parecidos como referencia | Dan una base cuando no hay historia |
| Ajustes | Supuestos sobre lo que cambia | Muestran de dónde sale cada número |
| Escenarios | Tres futuros coherentes | Ocultar la incertidumbre engaña |
| Costos asimétricos | Sobrar y faltar no cuestan igual | Orientan la tirada |
| Revisión | Contrastar con lo real | Convierte errores en aprendizaje |

## La idea, paso a paso

### Qué se pronostica exactamente

«Cuánto se venderá» es demasiado vago. Define: **unidades netas** o entregas; en qué **canales**; en qué **plazo**, por ejemplo los primeros doce meses; y en qué **formato**. Un pronóstico de entregas al canal no es uno de ventas a lector. Para decidir la tirada interesa cuántos ejemplares físicos saldrán de tu bodega sin volver, más los que necesitas para exhibición, prensa, autor y archivo.

Define también cuándo comprobarás el resultado. Un pronóstico que no tiene fecha de revisión no se aprende de él.

### De dónde sale la base

Hay dos caminos principales. Si tienes **series históricas** de productos estables, como un manual que se vende cada año, puedes proyectar con el promedio o el patrón estacional. Para un libro nuevo no hay serie: se usan **títulos comparables**, libros parecidos en género, público, precio, canal y autor. El tercer camino, **preventas y reservas**, complementa a los otros cuando existe.

### Elegir comparables

Un comparable bueno comparte lo que mueve las ventas. Si la autora es nueva, no uses como comparable el libro de una autora consagrada solo porque trata del mismo tema. Incluye libros que fracasaron, no solo los que anduvieron bien; si miras solo los reimpresos, tu base saldrá inflada, como viste al hablar de supervivencia. Escribe por qué elegiste cada uno y por qué descartaste otros.

Supón tres comparables inventados de la casa, con ventas netas del primer año: 420, 360 y 300. Su promedio es 360 y su rango, de 300 a 420. La nueva autora no tiene público previo, pero el libro tendrá lanzamiento en dos ferias. Un ajuste de más 10 % por promoción prevista lleva la base a 396. Ese 10 % es un supuesto, y hay que escribirlo como tal, no como un dato.

### Ajustes declarados

Ajustar es corregir la base por lo que difiere. Anota cada ajuste, su razón y su magnitud. Los habituales: **promoción** (ferias, prensa, comunidad del autor), **precio** (más alto o bajo que los comparables), **temporada** (lanzamiento cerca de una fecha de regalos), **canales** (una distribuidora nueva, una cadena que acepta el libro), **formato** (un libro más grande se expone menos).

No amontones ajustes optimistas. Cinco aumentos del 10 % encadenados casi multiplican por 1,6 la base. Pregunta por cada uno qué evidencia lo respalda. Los que no tengan evidencia van en el escenario alto, no en el medio.

![Secuencia para pronosticar: definir qué y en qué plazo, reunir comparables, ajustar con supuestos, abrir escenarios y revisar con lo real](../../../assets/diagramas/clases/43-11-1.svg)

La secuencia muestra cómo se arma el número: definición, base, ajustes, escenarios y comparación con lo real. Sostiene que la cifra final debe poder rehacerse paso a paso. Deja de valer cuando no hay ningún comparable ni historia: entonces el pronóstico es casi una apuesta y conviene que la tirada sea mínima.

### Escenarios

Un pronóstico único oculta la incertidumbre. Tres **escenarios** la muestran: uno **bajo**, uno **medio** y uno **alto**. No son el promedio más y menos un porcentaje; cada uno cuenta una historia coherente. Bajo: las librerías piden poco, la prensa no llega, el libro se mueve en el círculo cercano. Medio: el lanzamiento cumple lo habitual de los comparables. Alto: una reseña o una recomendación multiplica la visibilidad y las librerías reponen.

Para la novela de Lucía, con cifras inventadas: bajo, 240; medio, 380; alto, 560. Escribe junto a cada uno las condiciones que lo harían plausible. Así, cuando lleguen las primeras señales, podrás ver en cuál estás.

Asignar probabilidades es opcional y subjetivo. Puede ayudar a comparar opciones, por ejemplo 30 %, 50 % y 20 %, siempre que digas que son juicios y no mediciones.

### Los costos asimétricos

Sobrar y faltar no cuestan lo mismo. Si sobra, pierdes el dinero de la impresión de los ejemplares no vendidos, más el almacenaje y el costo de saldarlos. Si falta, pierdes el margen de las ventas que no hiciste, la disponibilidad en librerías y quizá la oportunidad de la temporada. Cuál pesa más depende del libro: un anuario se vuelve inútil al acabar el año; una novela de fondo puede venderse despacio durante años.

![Comparación entre el costo de imprimir de más, que inmoviliza dinero, y el de imprimir de menos, que pierde ventas y disponibilidad](../../../assets/diagramas/clases/43-11-2.svg)

La comparación recuerda que no hay tirada sin riesgo, solo riesgos distintos. Sostiene que la decisión se toma ponderando qué error duele más y qué se puede corregir. Deja de valer si el plazo de reimpresión es muy corto y barato: entonces faltar es casi gratis y conviene imprimir poco.

### Comparar tiradas en cada escenario

Usa números sencillos e inventados: el costo fijo de preparar una tirada es 400, cada ejemplar cuesta 3 de imprimir y la editorial ingresa 10 por ejemplar vendido. Los ejemplares no vendidos se suponen sin valor, que es una simplificación prudente.

Para una tirada de 300: si la demanda es 240, ingresa 2.400 y gasta 1.300, resultado 1.100. Con demanda 380 o 560 vende solo 300, ingresa 3.000, resultado 1.700. Para 500: con 240, 2.400 menos 1.900 da 500; con 380, 3.800 menos 1.900 da 1.900; con 560 vende 500, 5.000 menos 1.900, 3.100. Para 700: con 240, resultado negativo de 100; con 380, 1.300; con 560, 3.100.

| Tirada | Demanda 240 | Demanda 380 | Demanda 560 |
| --- | --- | --- | --- |
| 300 | 1.100 | 1.700 | 1.700 |
| 500 | 500 | 1.900 | 3.100 |
| 700 | −100 | 1.300 | 3.100 |

Con los pesos 30 %, 50 % y 20 %, el resultado esperado es 1.520 para 300, 1.720 para 500 y 1.240 para 700. La tirada de mil que proponía la gerencia costaría 3.400 y en el mejor escenario vendería 560, con un ingreso de 5.600: resultado 2.200, pero con 240 perdería 1.000.

### La opción de reimprimir

La tabla anterior trata la tirada como una sola decisión. En la práctica, muchas veces se puede **reimprimir**. Supón que tras imprimir 300 puedes pedir otra tirada pagando de nuevo el costo fijo de 400 y 3 por ejemplar, con tiempo suficiente. Con demanda 240, no reimprimes: 1.100. Con 380, reimprimes 100, pagas 700 y vendes 80 más, que ingresan 800: resultado 1.800. Con 560, reimprimes 300, pagas 1.300 y vendes 260 más: 2.600, resultado 3.000. El esperado es 1.830, más que cualquiera de las tiradas únicas.

La conclusión depende de condiciones que hay que comprobar: que la reimpresión llegue antes de perder las ventas, que la librería no retire el libro mientras tanto y que el costo sea el supuesto. Si reimprimir tarda ocho semanas y el libro es de temporada, la opción vale mucho menos. La flexibilidad es valiosa, pero no gratis.

### Preventas y reservas

Las **reservas** informan sobre el interés antes de imprimir. Sirven para mover un escenario, no para calcular la demanda total: quienes reservan suelen ser los más cercanos. Una relación entre reservas y ventas finales solo se puede conocer con tu propia historia; no la inventes. Anota cuántas reservas hubo en cada lanzamiento y cuántas ventas vinieron después, y dentro de algunos libros tendrás una referencia propia.

### Devoluciones y ejemplares no vendibles

El pronóstico de entregas puede ser mayor que el de ventas netas. Si entregas 500 y esperas 25 % de devoluciones, las netas serán 375. Parte de los devueltos puede volver dañada. Reserva además ejemplares para autor, prensa, archivo y envíos, que no generan ingreso. En el ejemplo de Lucía, 30 ejemplares van a esos fines: la tirada de 300 deja 270 para la venta, y los escenarios deben calcularse sobre ese número. Incluir este detalle cambia la tabla, así que escríbelo y rehazlo.

### Planificar con el ritmo, no solo con el total

No basta saber cuántos, también cuándo. Un título que vende 360 en doce meses puede haber vendido 200 en los dos primeros y el resto goteando. Si la reimpresión depende del ritmo, define un punto de revisión: a las seis semanas, si las entregas netas superan cierta cantidad, se pide la reimpresión; si no, se espera. Ese umbral se decide antes, con los supuestos de la tabla.

![Ciclo de revisión del pronóstico: pronosticar, observar las primeras ventas, comparar con el escenario y actualizar la decisión](../../../assets/diagramas/clases/43-11-3.svg)

El ciclo muestra la revisión como parte del pronóstico y no como una corrección vergonzosa. Sostiene que cada lanzamiento enseña algo para el siguiente. Deja de valer si no se registra: los pronósticos que no se comparan con lo real se repiten con el mismo error.

### Medir el error

El **error** es la diferencia entre lo pronosticado y lo real. Puedes medirlo en unidades o en porcentaje del real. Con pronóstico 380 y venta 300, el error es 80, un 27 % del real. Lo importante es la dirección: si sueles equivocarte hacia arriba, hay optimismo en tus supuestos. Registra cada lanzamiento y revisa la tendencia de tus errores una vez al año.

### Series propias: el caso de los libros que se repiten

Para productos estables, como un manual que se usa cada año, una serie propia es mejor guía que cualquier comparable. Supón ventas netas anuales inventadas de 310, 330 y 320. La media es 320 y el rango, estrecho: el escenario medio puede ser 320, el bajo 300 y el alto 340, salvo que sepas de un cambio, como un programa que deja de usarlo o una nueva edición. Si la serie baja de forma sostenida, 340, 310, 280, el promedio 310 sobrestimará; proyectar la tendencia, unos 250, es más prudente, aunque las tendencias no duran para siempre.

Cuando hay estacionalidad, proyecta mes a mes. Un libro que vende la mitad de su año en tres meses necesita que el stock esté listo antes, no repartido en doce partes iguales. El plazo de reposición se cruza con este calendario: pedir en febrero para marzo es muy distinto de pedir en septiembre para octubre.

### Curvas de lanzamiento de los comparables

Además del total, compara la **forma**. Si los comparables vendieron cerca de la mitad de su primer año en los dos primeros meses, las primeras seis semanas de tu libro permiten proyectar el resto con menos incertidumbre. Construye para cada comparable la proporción acumulada al final de cada mes. Con tres libros inventados cuyo mes dos acumula 50 %, 40 % y 45 % del primer año, un libro que lleva 150 entregas netas a los dos meses podría terminar entre 300 y 375 (150 / 0,50 y 150 / 0,40). El método da un rango, no un número, y falla si la promoción o la distribución difieren mucho.

Es una técnica sencilla y muy útil para la decisión de reimprimir, siempre que los comparables tengan datos mensuales. Si solo tienes totales anuales, no inventes la curva.

### Canales por separado

Un pronóstico por canal permite ver qué parte es más segura. Para Lucía: librerías por distribuidora, 250; ferias, 80; web propia, 50; total 380. Cada línea tiene su propia incertidumbre. Las librerías dependen de cuántas acepten el libro y devuelvan; las ferias, de las fechas confirmadas; la web, del tamaño de la lista. Si la distribuidora no confirma, el escenario bajo se mueve de forma concreta y discutible. La suma de los canales en escenario alto no es necesariamente el alto total, porque no todos irán bien a la vez.

### La tirada mínima razonable

Antes de optimizar, comprueba los mínimos: exhibición en librerías, ejemplares para prensa y autor, y la cantidad que la imprenta acepta. Si la tirada mínima del proveedor es 500 y la demanda probable es 150, la elección no es entre 150 y 300, sino entre 500, otra imprenta con mínimos menores o impresión bajo demanda. Averigua estas condiciones antes de armar la tabla.

### Saldar y destruir: el final de la tirada

La tabla supuso que el ejemplar no vendido no vale nada. En la práctica puede venderse en saldo, donarse o destruirse. Cada salida tiene ingreso, costo y efectos sobre la marca y los derechos: un saldo barato puede molestar a la autora y a librerías, y algunas cláusulas exigen avisarle antes. Incluye el valor de recuperación solo si es real y lo has hecho antes, y no permitas que «siempre se pueden saldar» justifique una tirada exagerada.

### Sensibilidad: qué supuesto pesa más

Una forma práctica de concentrar el esfuerzo es mover un supuesto cada vez y ver cuánto cambia la decisión. En la tirada de 500, si el costo unitario sube de 3 a 4, el costo total pasa de 1.900 a 2.400 y el resultado con demanda 380 baja de 1.900 a 1.400. Si el ingreso por ejemplar cae de 10 a 9, baja a 1.520. Si la demanda cae de 380 a 300, baja a 1.100. En este ejemplo, la demanda es lo que más pesa, así que vale más la pena mejorar ese supuesto que negociar el costo. Repite el ejercicio con tus números; no siempre gana el mismo.

### Preguntar antes de imprimir

Cuando el supuesto que más pesa es la demanda, busca formas baratas de reducirlo: enviar el primer capítulo a cinco libreros y preguntar cuántos pedirían; abrir una preventa con una condición clara; anunciar el libro en una feria y contar interesados. Ninguna de estas señales es una venta, pero permite mover un escenario de «adivinado» a «indicado». Escribe cuánto vale cada señal para ti antes de recogerla.

### Comunicar el pronóstico

Presenta la tabla, los supuestos, el plazo de revisión y lo que se hará en cada caso. Evita la frase «se venderán 380». Di «el escenario medio es 380, con un rango de 240 a 560 bajo estos supuestos». Si la gerencia quiere un solo número para el presupuesto, da el medio y acompáñalo del bajo, porque es el que protege la caja.

### Pronosticar para un catálogo entero

Cuando pronosticas diez lanzamientos a la vez, los errores individuales se compensan en parte: unos libros venderán más y otros menos. El total del catálogo suele ser más predecible que cada título, salvo que todos compartan un mismo supuesto optimista o una misma dependencia, como una distribuidora. Por eso la planificación de caja puede usar el total con un margen y la tirada de cada libro debe usar su propio rango.

Lleva una tabla de catálogo con, para cada lanzamiento, escenario medio, bajo, tirada, fecha de revisión y resultado real. Al año, podrás calcular cuántos libros cayeron bajo el escenario bajo. Si son muchos más de los que esperabas, tu escenario bajo no era suficientemente bajo. Este es un dato muy valioso sobre tu propio juicio y casi nadie lo recoge.

### El calendario de la decisión

Entre la decisión y el libro hay una cadena de plazos: cerrar el archivo, pedir cotización, confirmar, imprimir, encuadernar, transportar, distribuir a las librerías. Cuenta hacia atrás desde la fecha en que necesitas el libro en tienda. Si la suma es de nueve semanas, la revisión a las seis semanas después del lanzamiento puede llegar tarde para una reimpresión que demora nueve. En ese caso conviene revisar antes, imprimir más al inicio o acordar un plazo más corto con la imprenta. El pronóstico y el calendario se deciden juntos.

### La tentación de usar el pronóstico como meta

El pronóstico describe lo que crees probable; una meta, lo que quieres lograr. Si la gerencia convierte el escenario alto en la meta del equipo y la tirada se calcula con él, el riesgo se mezcla con el deseo. Mantén separadas ambas cosas en el documento: «pronóstico para decidir tirada» y «objetivo comercial». Un equipo puede aspirar al alto y, al mismo tiempo, imprimir para el medio con plan de reposición.

### Documentar el cambio de idea

Los supuestos cambian: cae una feria, la autora consigue una entrevista, la distribuidora rechaza el título. Actualiza el pronóstico con fecha y razón, sin borrar la versión anterior. La historia de cambios muestra cuándo y por qué se movió la estimación y protege a quien decidió con la información de entonces.

### Costo unitario frente a costo total

La frase «imprimiendo más, cada libro sale más barato» es cierta y engañosa. Con costo fijo 400 y unitario 3, el costo medio de 300 ejemplares es 4,33, el de 500 es 3,80 y el de 1.000 es 3,40. El ahorro por unidad existe, pero solo se cobra en los ejemplares que vendes. Si la tirada de 1.000 vende 380, los 620 restantes cuestan 1.860 en impresión sin haber aportado ingreso, sin contar bodega. La pregunta correcta no es cuánto cuesta cada ejemplar impreso, sino cuánto cuesta cada ejemplar vendido y cuánto dinero queda inmovilizado. Calcula ambos y muéstralos juntos.

Del mismo modo, la disponibilidad de caja es una restricción y no un detalle. Un proyecto con buen resultado esperado puede ser imposible si exige pagar de golpe más de lo que la editorial tiene, o si compromete el dinero de la siguiente novedad. El pronóstico debe presentarse junto a esa restricción, de modo que la mejor opción financiera factible no sea la mejor en abstracto.

### Aprender de la historia propia

Cada lanzamiento añade un dato a tu archivo de pronósticos: qué dijiste, qué pasó, cuánto y en qué dirección te equivocaste y qué supuesto falló. Después de unos cuantos, verás qué ajustes funcionan en tu casa, por ejemplo si tus ferias suman de verdad el 10 % o casi nada. Ese archivo es un comparable mucho mejor que cualquier libro ajeno, porque refleja tu forma de lanzar.

### Cuando hay reediciones o ediciones de bolsillo

Para una reedición o una edición en otro formato, la referencia natural es la historia de la propia obra. Pero cuidado: parte de la demanda ya se satisfizo y la nueva versión puede quitar ventas a la anterior en lugar de sumar. Pronostica la obra en conjunto, con una estimación de cuántas ventas del formato nuevo serían adicionales y cuántas sustituyen a otras. Si no puedes estimar la sustitución, haz un escenario en el que la mayor parte sustituye; es el que evita imprimir de más.

Lo mismo ocurre cuando un libro impreso coexiste con su versión digital. No proyectes cada formato por separado como si sus compradores fueran distintos; suma con una hipótesis explícita sobre el solapamiento.

### Negociar el costo fijo y los plazos

La tabla depende de dos cifras que puedes mejorar antes de decidir: el costo fijo de preparar la tirada y el plazo de reposición. Pregunta a la imprenta si conserva las planchas o los archivos y cuánto baja el costo de una segunda tirada, si admite reimpresiones pequeñas y en cuántos días. Si la segunda tirada no paga de nuevo todo el costo fijo, la estrategia de imprimir corto y reponer gana fuerza. Pide las cifras por escrito con su fecha de validez; un presupuesto vencido puede llevar a una decisión sobre números que ya no existen.

Negocia también con la distribuidora cuánto tardan en estar los ejemplares en las librerías después de llegar a la bodega. Muchas roturas de stock se deben a ese tramo y no a la imprenta.

### Riesgos que no aparecen en la tabla

La tabla mira unidades y dinero. Hay otros riesgos que conviene anotar al lado: que el papel o la encuadernación no estén disponibles en la fecha, que la autora cambie el texto a último momento, que un error de portada obligue a reimprimir, que un canal retire el libro. No todos se cuantifican, pero sí se pueden prever con una respuesta: a quién avisar, qué costo tendría y qué plazo perdería. Una tirada prudente también deja margen para corregir un error sin arruinar el proyecto.

### Decidir con otras personas

Una tirada rara vez la decide una sola persona. Quien edita conoce el libro, quien vende conoce a las librerías y quien administra conoce la caja. Pídeles que escriban su escenario bajo y medio antes de reunirse, para evitar que todos se alineen con la primera cifra que se diga en voz alta. En la reunión, discutan las diferencias de supuestos y no las de opinión. Al final, una persona decide y queda escrito qué se supuso, para que en la revisión nadie tenga que reconstruirlo de memoria. Si alguien discrepa, anota también su escenario: cuando lleguen los resultados, podrá compararse con los demás sin que nadie tenga que reivindicar nada. El propósito no es saber quién tenía razón, sino mejorar el criterio común para el siguiente lanzamiento.

### Señales tempranas que merecen atención

En las primeras semanas mira, además de las entregas, cuántas librerías reponen, cuántas devuelven pronto, si hay pedidos repetidos y si las consultas de lectores crecen o se apagan. Una reposición es una señal más fuerte que un primer pedido, porque indica que el libro salió de la mesa. Anota también la fecha de cada señal: un pedido tardío puede llegar cuando ya no quede tiempo para reimprimir. Ninguna de estas señales es concluyente sola, pero juntas permiten decidir si el escenario que se está cumpliendo es el bajo, el medio o el alto.

### Libros sin comparables

Hay libros que no se parecen a nada. Entonces el pronóstico debe admitir su debilidad: rango muy amplio, tirada corta, impresión bajo demanda como alternativa o preventa como condición. Imprimir bajo demanda evita inventario a cambio de un costo unitario más alto. Compara ambos casos con el mismo método, incluyendo que la tienda puede exigir plazos o condiciones distintas.

### El factor humano

Quien pronostica suele querer el libro. El cariño por el proyecto infla la base. Antes de decidir, pide a otra persona que proponga su escenario bajo sin ver el tuyo. Si ambas estimaciones difieren mucho, investiga por qué. La diferencia enseña dónde están los supuestos dudosos.

## Ejemplo guiado

### Caso: la tirada de la novela de relatos

Ficticio.

**Antes.** «Imprimamos mil; el costo unitario baja».

**Paso 1: definición.** Ventas netas en los primeros doce meses, todos los canales, en papel.

**Paso 2: comparables.** 420, 360 y 300, tres autores sin trayectoria previa en la casa, mismo precio y distribuidora.

**Paso 3: ajuste.** Ferias de lanzamiento: más 10 %; base 396. El escenario medio se redondea a 380 porque dos comparables salieron en mejor época.

**Paso 4: escenarios.** 240, 380, 560 con sus condiciones.

**Paso 5: tabla de tiradas.** Como arriba.

**Paso 6: restricciones.** Caja disponible para producción: 2.000. La tirada de 700 cuesta 2.500 y queda fuera. La de 500 cuesta 1.900.

**Paso 7: recomendación escrita.**

> «Recomiendo imprimir 300 y reservar la decisión de reimprimir en la semana sexta si las entregas netas superan 120. El costo inicial es 1.300. Riesgo: rotura de stock si la demanda es alta y la reimpresión tarda. Alternativa si el plazo de reimpresión supera cuatro semanas: imprimir 500 (1.900), con riesgo de 200 ejemplares sin vender en el escenario bajo, descontados los de autor y prensa».

**Paso 8: registro.** Se anota la fecha del pronóstico, los supuestos y la fecha de revisión.

**Después.** La gerencia acepta 300 y el plan de revisión. Si a la sexta semana las entregas fueran 60, no se reimprime; si fueran 150, se pide de inmediato.

### Lo que el escenario bajo enseña

Lucía dedica tiempo al escenario bajo porque es el que puede hacer daño. Con demanda 240 y tirada de 500, quedarían 260 ejemplares sin vender, menos los 30 de autor y prensa: unos 230 en bodega, que costaron 690 en impresión. Con la tirada de 300 quedan unos 30. La diferencia de dinero inmovilizado, junto con el resultado del escenario medio, es lo que hace razonable la recomendación corta con plan de reposición. Si el escenario bajo no le diera miedo a nadie, la elección podría ser otra.

### Seis semanas después

Para completar el ejercicio, imaginemos que a la sexta semana las entregas netas son 135. El umbral era 120, así que se pide reimpresión. Antes de pedir, Lucía comprueba dos cosas: que las 135 no incluyan un pedido grande de una sola librería que aún puede devolver, y que la imprenta confirme el plazo. La mitad de las 135 corresponde a tres librerías con buena liquidación; la reimprime por 150 ejemplares y no por 300, ajustando hacia la prudencia. Anota la decisión y el motivo. No es un fracaso del pronóstico que la cifra cambie: es el método funcionando.

### Caso breve: un autor con bajo demanda

Tomás Vidal, ficticio, piensa imprimir 200 para vender en talleres. Sus talleres de los últimos doce meses vendieron, en total, 90 ejemplares de su libro anterior. Con ese comparable, 200 le duraría más de dos años si el interés se mantiene. Imprime 60 y repone según se agoten. Sacrifica algo de precio unitario para no tener cajas en casa.

## Práctica

### Taller: tres escenarios y una tirada

**Materiales.** Hoja de cálculo, tres comparables propios o inventados, costos de impresión supuestos.

**Tiempo.** 120 minutos.

1. **Definición (10 min).** Qué, plazo, canales, fecha de revisión.
2. **Comparables (20 min).** Tabla con razones de elección y de descarte.
3. **Ajustes (15 min).** Cada uno con evidencia o marcado como supuesto.
4. **Escenarios (15 min).** Con condiciones.
5. **Tabla de tiradas (30 min).** Al menos tres tiradas en tres escenarios, incluidos ejemplares no vendibles.
6. **Reimpresión (15 min).** Calcula la opción y sus condiciones.
7. **Recomendación (15 min).** Una página con tirada, riesgo y revisión.

**Entregables.** `pronostico.md` y la hoja con la tabla.

**Contraste.** Antes de cerrar, pide a otra persona su escenario bajo sin mostrarle el tuyo y compara. Si difieren mucho, identifica en qué supuesto está la diferencia y cómo se podría comprobar antes de imprimir.

## Ejercicios

Cada ejercicio pide una cifra y el supuesto que la sostiene; sin el supuesto, la respuesta está incompleta.

### 1. Base con comparables

Con comparables 250, 310 y 190, calcula promedio y rango y aplica un ajuste de −15 % por precio más alto.

**Criterio de aceptación:** base ajustada y supuesto escrito. **Solución comentada:** promedio 250, rango 190 a 310, base ajustada 212,5.

### 2. Resultado por tirada

Costo fijo 400, unitario 3, ingreso 10. ¿Resultado de imprimir 400 con demanda 250?

**Criterio:** cálculo visible. **Solución comentada:** ingreso 2.500, costo 1.600, resultado 900.

### 3. Punto de equilibrio de una tirada

¿Cuántos ejemplares de 500 hay que vender para cubrir su costo?

**Criterio:** dividir costo entre ingreso. **Solución comentada:** 1.900 / 10 = 190.

### 4. Escenarios con historia

Escribe las condiciones de un escenario alto sin usar la palabra «éxito».

**Criterio:** hechos observables. **Pista:** reposiciones de librerías, reseñas, invitaciones.

### 5. Error

Pronosticaste 500 y vendiste 350. Calcula el error y propone dos causas comprobables.

**Criterio:** error en unidades y porcentaje sobre el real. **Solución comentada:** 150 unidades, 43 % sobre el real.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Tirada grande por costo unitario | Se olvida el dinero inmovilizado | Compara resultado por escenario |
| Un solo número | Se oculta la incertidumbre | Tres escenarios con condiciones |
| Comparables solo exitosos | Supervivencia | Incluye los que no anduvieron |
| Ajustes optimistas encadenados | Deseo | Cada ajuste con evidencia |
| Olvidar ejemplares no vendibles | Cálculo sobre la tirada total | Réstalos antes |
| No revisar tras el lanzamiento | El pronóstico se archiva | Fecha de revisión y umbral |

El error más dañino es justificar una tirada grande por el costo unitario: un ejemplar barato que no se vende sale carísimo. El segundo, no registrar los errores, condena a repetirlos.

## Autoevaluación

**1. ¿Qué debes definir antes de pronosticar?**

<details><summary>Respuesta</summary>

Unidades, canales, formato, plazo y fecha de revisión.

</details>

**2. ¿Por qué un comparable de autor famoso puede engañar?**

<details><summary>Respuesta</summary>

Porque su público previo mueve ventas que un autor nuevo no tendrá.

</details>

**3. ¿Qué distingue un escenario de un porcentaje arbitrario?**

<details><summary>Respuesta</summary>

Una historia coherente con condiciones observables.

</details>

**4. ¿Cuándo conviene imprimir más de una vez la mitad?**

<details><summary>Respuesta</summary>

Cuando la reimpresión es rápida, el costo fijo es moderado y la demanda muy incierta.

</details>

**5. ¿Por qué no usar las reservas como demanda total?**

<details><summary>Respuesta</summary>

Quienes reservan son los más cercanos; la relación con la venta total solo se conoce con historia propia.

</details>

**6. ¿Qué significa que tus errores sean siempre hacia arriba?**

<details><summary>Respuesta</summary>

Que hay optimismo sistemático en la base o en los ajustes y hay que corregirlo.

</details>

**7. Calcula las netas si entregas 600 y devuelven el 20 %.**

<details><summary>Respuesta</summary>

480 ejemplares netos, antes de descontar daños o ejemplares de prensa.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Pronóstico | forecast | Estimación ordenada de un resultado futuro. |
| Comparable | comparable title | Libro usado como referencia. |
| Escenario | scenario | Futuro coherente con supuestos. |
| Tirada | print run | Ejemplares impresos de una vez. |
| Reimpresión | reprint | Nueva tirada del mismo libro. |
| Preventa | preorder | Pedido previo a la disponibilidad. |
| Error de pronóstico | forecast error | Diferencia entre estimado y real. |
| Impresión bajo demanda | print on demand | Producción por ejemplar o lotes mínimos. |
| Valor esperado | expected value | Promedio ponderado por probabilidades supuestas. |

## Evidencia y criterio de aceptación

**Artefacto:** hoja de pronóstico con tres escenarios, supuestos escritos, tirada recomendada y riesgo de cada decisión.

Lista de verificación:

- Definición completa del objeto y plazo.
- Comparables justificados.
- Ajustes con evidencia o marcados como supuestos.
- Tres escenarios con condiciones.
- Tabla de tiradas y opción de reimpresión.
- Recomendación, riesgo y revisión.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Una cifra sin supuestos |
| Suficiente | Escenarios, tabla y recomendación |
| Sólido | Además, restricciones de caja, plazos, ejemplares no vendibles y plan de revisión |

## Límites

Los modelos aquí son simples: no usan estadística avanzada ni descuentan el valor del dinero en el tiempo ni impuestos. Los costos de impresión y los plazos dependen de cada proveedor y cambian; pide cotizaciones con fecha. Las probabilidades son juicios, no mediciones. El tratamiento contable de las existencias depende de normas y de la ley aplicable.

Destruir ejemplares sobrantes tiene un costo ambiental y simbólico que conviene considerar al fijar la tirada. Si usas inteligencia artificial para proponer escenarios, no le entregues datos confidenciales sin autorización y comprueba los cálculos. Presenta las tablas con encabezados claros y no marques el resultado negativo solo con color.

### ¿Cuántos escenarios hacen falta?

Tres suelen bastar. Más pueden confundir sin mejorar la decisión.

### ¿Qué hago si el primer mes no se parece a nada?

Comprueba primero los datos: un pedido grande, una devolución temprana o una liquidación pendiente pueden distorsionarlo. Si el dato es firme, mira en qué escenario cae, actualiza los supuestos y decide con el plazo de reposición delante, sin abandonar la tabla.

### ¿Puedo pronosticar un libro digital con este método?

Sí para unidades y ingresos; la tirada desaparece como problema y la incertidumbre pasa al gasto de producción y promoción. Conviene comparar los escenarios con el punto de equilibrio de ese gasto.

### ¿Y si la gerencia exige la tirada grande?

Muestra la tabla y el dinero inmovilizado en el escenario bajo, y propón un umbral de reimpresión. La decisión final puede no ser tuya; tu trabajo es que se tome con los números a la vista.

## Fuentes

- Manuales de gestión de inventarios y de decisiones bajo incertidumbre: base del valor esperado y de la asimetría de costos (sugerida, no consultada en esta versión).
- John B. Thompson, Merchants of Culture: riesgo de tirada y devoluciones en la edición comercial angloamericana (sugerida, no consultada en esta versión).
- Cotizaciones de imprentas, con fecha: costos fijos y unitarios que deben verificarse (sugerida, no consultada en esta versión).
- Rob J. Hyndman y George Athanasopoulos, Forecasting: Principles and Practice, para quien quiera métodos con series (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Se enlaza con Tipografía, diseño y producción física, con Cadena de suministro, distribución y ventas y con Estadística básica para decisiones editoriales.

La siguiente clase, Elasticidad de precios, pregunta qué pasa con la demanda cuando cambias el precio, un supuesto que hasta ahora dabas por fijo.

---

<div align="center">

**[← Clase 43.10](../../43/10/README.md) · [📘 Bloque 43](../../../partes/43-datos-analitica-y-economia-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 43.12 →](../../43/12/README.md)**

[⏮ Bloque 42](../../../partes/42-historia-del-libro-y-de-la-edicion.md) · [Bloque 44 ⏭](../../../partes/44-critica-y-teoria-literaria.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
