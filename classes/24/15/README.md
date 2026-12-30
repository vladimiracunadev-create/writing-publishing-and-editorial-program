<div align="center">

# 📗 Clase 24.15 — Plataformas de lectura por suscripción

**Bloque 24 · Autopublicación y plataformas online · clase 15 de 25**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 24.14](../../24/14/README.md) · [📘 Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.16 →](../../24/16/README.md)**

[⏮ Bloque 23](../../../partes/23-premios-literarios-certamenes-internacionales-y-oportunidade.md) · [Bloque 25 ⏭](../../../partes/25-software-y-produccion-editorial.md)

</div>

---

**Roles que más usan esta parte:** [Autor/a independiente (autopublicado)](../../../roles/autor-independiente.md) · [Publisher y fundador/a de microeditorial](../../../roles/publisher-microeditor.md)

## Antes de empezar

Ya calculaste cuánto recibes por cada ejemplar vendido en Precio, impresión y regalías, estudiaste la exclusividad en KDP Select y exclusividad y en las dos clases anteriores viste que algunas tiendas y agregadores ofrecen incluir tu libro en servicios de lectura por cuota. Ahora toca entender el dinero que hay detrás de esa casilla.

En una **suscripción de lectura**, la persona paga una cantidad periódica y puede leer o escuchar muchos títulos de un catálogo. No compra tu libro. Entre los servicios conocidos están Kindle Unlimited (de Amazon, que sus páginas oficiales consultadas el 2026-12-25 llaman Kindle+), Kobo Plus, Everand (antes parte de Scribd) y Storytel, centrado sobre todo en audio. Sus catálogos, países y formas de pago cambian: verificar vigencia.

El caso conductor es inventado. Carolina Ramírez ha escrito una serie de tres novelas policiales ambientadas en un puerto y, aparte, un manual breve para redactar cartas formales. Quiere saber si inscribir algo de eso en una suscripción le conviene, y con qué libro empezar.

Vas a producir `suscripcion.md` y una hoja de cálculo: una simulación de ingreso por suscripción frente a venta directa, con todos los supuestos a la vista, y una decisión por título.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar cómo una cuota fija se convierte en pagos variables a autores y editores.
2. Distinguir pago por páginas o tiempo, por umbral de lectura y por préstamo o licencia.
3. Calcular el ingreso por lector en suscripción y compararlo con la regalía de una venta, con supuestos explícitos.
4. Estimar cuántos lectores por suscripción equivalen a una venta y cómo cambia al variar los supuestos.
5. Analizar la canibalización y el descubrimiento sin darlos por hechos.
6. Diseñar una prueba con plazo, métricas y condición de salida.
7. Reconocer prácticas de manipulación de lecturas y evitarlas.

## Por qué importa

La suscripción cambia qué se vende. En una venta, el lector paga antes de leer y tú cobras lo mismo tanto si termina el libro como si lo abandona en la página diez. En muchos modelos de suscripción, en cambio, lo que se mide es la lectura, o al menos que haya empezado y avanzado. Un libro puede venderse bien y rendir poco en suscripción, o al revés.

Además, el valor de la unidad medida no suele ser fijo. Depende de cuánto dinero se reparte y de cuánta lectura hubo en total, dos cifras que no controlas. Planificar ingresos como si el valor fuera estable es una fuente frecuente de decepciones.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Fondo común | Una bolsa de dinero se reparte según lectura medida | Tu valor unitario depende de lo que hagan otros |
| Unidad de medida | Páginas, minutos, porcentaje leído o préstamo | Premia distintos tipos de libro |
| Canibalización | Lectores que habrían comprado leen por cuota | Puede restar ventas |
| Descubrimiento | Probar un autor no cuesta más al suscrito | Puede sumar lectores nuevos |
| Exclusividad | Algunos programas la exigen | Cierra otros canales mientras dura |
| Medición | Informes del servicio | Es tu única base para decidir |

## La idea, paso a paso

### Qué compra el suscriptor

El suscriptor compra **acceso**, no ejemplares. Mientras paga, puede abrir lo que haya en el catálogo; si deja de pagar, el acceso termina. Para el lector voraz es un buen trato. Para quien lee dos libros al año, probablemente no. Por eso los suscriptores no son una muestra del conjunto de lectores: tienden a leer mucho y a concentrarse en ciertos géneros donde el catálogo es amplio y la lectura encadenada, como la novela romántica o la policial. Esta es una observación general plausible, no una cifra; comprueba en tu categoría qué libros aparecen en el servicio.

De esto sale una primera pregunta para Carolina: ¿sus lectores son de los que leen mucho y encadenan series? Si la respuesta es sí para las novelas y no para el manual, ya tiene una diferencia.

### El fondo común

El modelo más conocido funciona así. El servicio decide cuánto dinero destina en un periodo a pagar a quienes publican. Suma toda la lectura medida en ese periodo. Divide lo primero por lo segundo y obtiene un valor por unidad. Tu pago es tu lectura multiplicada por ese valor.

![Secuencia de cinco pasos que muestra cómo la cuota de los lectores se convierte en un fondo y después en el pago por tu libro](../../../assets/diagramas/clases/24-15-1.svg)

La figura muestra el recorrido desde la cuota hasta tu ingreso. Se ve que hay dos pasos que no dependen de ti: el tamaño del fondo y la lectura total del servicio. La conclusión es que puedes tener el mismo número de páginas leídas dos meses seguidos y cobrar distinto. La figura deja de valer para los servicios que pagan una cantidad pactada por préstamo o una parte fija del precio de lista; ahí no hay división de un fondo, o no de esa manera.

En Kindle Unlimited, según su documentación pública, el pago de los libros inscritos en KDP Select se calcula a partir de un fondo global y de las **páginas normalizadas** leídas, una medida del propio servicio (conocida por las siglas KENP) pensada para que cambiar el tamaño de letra no altere el recuento. El número de páginas normalizadas de tu libro no es el número de páginas impresas. El valor por página varía de un mes a otro. No escribas en tu plan una cifra que leíste en un foro: consulta los informes y anuncios vigentes.

### Otras unidades de medida

No todos miden páginas. Algunos servicios consideran el **tiempo** de lectura o escucha. Otros pagan cuando el lector supera un **umbral**, por ejemplo cierto porcentaje del libro, y entonces cuentan una lectura completa a efectos de pago. Otros negocian con editores **licencias o pagos por préstamo**. Algunos combinan varias fórmulas.

![Comparación de tres modelos de pago en suscripciones: por páginas leídas, por umbral de lectura alcanzado y por préstamo o licencia](../../../assets/diagramas/clases/24-15-2.svg)

La comparación ordena las tres familias según lo que premian. En el pago por páginas o tiempo, cada tramo leído cuenta, así que importa que el lector no abandone. En el pago por umbral, el tramo inicial es decisivo y lo que venga después no añade pago. En el pago por préstamo, la decisión de abrir pesa más que la de terminar. Lo que no muestra la figura es que un mismo servicio puede cambiar de familia, o aplicar reglas distintas a editoriales grandes y a autores que llegan por agregador; por eso hay que leer el contrato que te toca a ti.

### Lo que la unidad de medida hace con los libros

Un modelo de pago no es neutral: cambia qué libros rinden. Si se paga por página leída, una novela larga que se devora entera genera más que una corta, y un libro de consulta donde cada lector mira diez páginas genera muy poco, aunque sea excelente. Si se paga por umbral, un libro corto alcanza el umbral con menos esfuerzo.

Esto crea tentaciones: alargar artificialmente, partir una obra en trozos o poner al principio material para inflar el avance. Además de ser mala edición, muchas de estas maniobras están prohibidas por las políticas de contenido y pueden cerrar la cuenta. La pregunta editorial correcta es otra: dado el libro que tiene sentido escribir, ¿qué modelo le conviene? No al revés.

**Ejemplo.** El manual de cartas de Carolina se consulta: alguien busca el modelo de una reclamación, lo copia y lo cierra. En páginas leídas, ese lector vale poco. En venta, vale lo mismo que un lector que lo estudie entero.

**Contraejemplo.** Las novelas de la serie se leen de corrido y quien termina la primera suele empezar la segunda. En suscripción, ese encadenamiento multiplica la lectura sin que el lector tenga que decidir una compra en cada paso.

### Calcular el ingreso por lector

Para comparar necesitas pasar ambos modelos a la misma unidad: **ingreso por persona que se interesa en el libro**. Todas las cifras que siguen son ficticias.

Venta: la primera novela de Carolina le deja 2,80 por ejemplar digital. El ingreso por comprador es 2,80, lo lea o no.

Suscripción por páginas: supón que la novela equivale a 350 páginas normalizadas y que el valor por página es 0,004. Una lectura completa deja 1,40. Pero no todos terminan. Si en promedio cada lector que la abre lee el 60 por ciento, el ingreso medio por lector es 0,84.

Bajo esos supuestos, hacen falta unos 3,3 lectores por suscripción para igualar una venta. Cambia un supuesto y cambia todo. Si el promedio leído sube a 85 por ciento, el ingreso por lector es 1,19 y bastan 2,4. Si el valor por página baja a 0,003 con 60 por ciento, el ingreso es 0,63 y hacen falta 4,4.

La enseñanza está en la sensibilidad: pequeños cambios en supuestos que no controlas mueven mucho el resultado. Por eso la simulación debe presentar un rango, no un número.

### El lector que habría comprado y el que no

La cuenta anterior compara un lector con otro, pero la decisión depende de **de dónde salen** los lectores por suscripción. Hay dos grupos.

El primero habría comprado el libro. Si ahora lo lee por cuota, pierdes la diferencia entre la regalía y lo que cobras por su lectura. Esto se llama **canibalización**.

El segundo no lo habría comprado: lo abrió porque probar no le costaba nada adicional. Todo lo que cobras por él es ganancia, y si termina la primera novela quizá compre o lea las siguientes.

El problema es que normalmente no sabes en qué proporción están. Puedes aproximarte observando ventas antes y después de inscribir, pero las ventas cambian por muchas razones: la temporada, una reseña, una campaña, la publicación de un nuevo tomo. Una comparación simple no aísla el efecto. Sé honesto en tu informe: «las ventas bajaron y en el mismo periodo terminó la promoción; no puedo atribuirlo».

Puedes poner la incertidumbre en la cuenta. Supón que por cada 100 lectores por suscripción, 20 habrían comprado. Con las cifras anteriores, cobras 100 por 0,84, es decir, 84,00, y dejas de ganar 20 ventas por 2,80, es decir, 56,00. El saldo es 28,00 a favor. Si los que habrían comprado son 40, dejas de ganar 112,00 y el saldo es 28,00 en contra. El punto de equilibrio está en 30 de cada 100. No sabes si tu cifra real es 10 o 50, pero sabes qué número tendrías que creer para que la decisión cambie.

### Exclusividad: la otra mitad de la cuenta

Algunos programas exigen que el libro digital no se ofrezca en ningún otro sitio mientras esté inscrito; KDP Select es el ejemplo más citado, con periodos de inscripción definidos y renovación que conviene revisar. Otros servicios permiten estar a la vez en varias tiendas.

Si hay exclusividad, a la cuenta hay que restar las ventas que hoy haces en otras tiendas y los lectores que dejarían de encontrarte allí, incluidas las bibliotecas si tu vía de préstamo depende de otro canal. También la incluye tu propio sitio: vender o regalar el archivo completo puede incumplir la condición, así que lee qué se permite, qué fragmentos puedes publicar y qué pasa con una versión por entregas anterior. La clase KDP Select y exclusividad detalla el análisis.

La exclusividad afecta normalmente al formato indicado en el contrato (el digital), no al impreso ni al audio, pero eso se confirma leyendo, no suponiendo.

### Visibilidad y descubrimiento

Las tiendas pueden considerar las lecturas por suscripción en sus listas o recomendaciones. No conocemos los algoritmos con detalle y no conviene afirmar que una inscripción «sube en el ranking». Lo razonable es tratarlo como hipótesis: medir lectores, reseñas y paso a otros libros durante la prueba.

El **paso de lectura** entre tomos es la señal más útil en una serie. Si de cada 100 lectores del primero, 45 empiezan el segundo y 30 el tercero (cifras ficticias), un lector nuevo del primer tomo vale mucho más que su primera lectura. Se calcula sumando lo que aportan en promedio los tres tomos. Con 0,84 por tomo, serían 0,84 más 0,45 por 0,84 más 0,30 por 0,84: en total 1,47 por lector inicial.

### Informes y medición

Antes de inscribir, anota tu línea base: ventas por tienda y por mes de los últimos seis meses, si las tienes. Durante la prueba registra unidades vendidas, lectura medida, pagos, reseñas nuevas y acontecimientos externos (promociones, publicaciones, fechas señaladas).

Define de antemano qué resultado te haría continuar. Por ejemplo: «ingreso total del título (ventas más lectura) al menos igual al promedio anterior, durante tres meses completos, sin campañas que distorsionen». Decidir el criterio después de ver los datos invita a elegir el que confirma lo que querías.

Recuerda el retraso de los pagos: lo leído en un mes se liquida más tarde, y por agregador aún más.

### Leer un informe sin engañarte

Los informes suelen mostrar una cifra diaria o mensual de lectura medida y, a veces, un número de préstamos o de lectores. Lo que casi nunca dicen es quién leyó ni dónde se detuvo cada uno. Con datos agregados es fácil contar historias.

Mira este informe inventado de la primera novela:

> Mes 1: 9.800 páginas. Mes 2: 4.100 páginas. Mes 3: 12.600 páginas. Ventas: 14, 12 y 13 copias.

Una lectura apresurada dirá que el mes 2 fue un fracaso y el mes 3 una recuperación. Antes de concluir, mira qué más pasó. En el mes 3 Carolina publicó una nota en la radio local. En el mes 2 no hubo nada. Además, 12.600 páginas pueden ser 36 lecturas completas de 350 páginas o 120 personas que abandonaron cerca de la página 100: el total no distingue. Para acercarte a la diferencia, compara con la lectura del segundo tomo semanas después. Si casi nadie llega al segundo, algo ocurre en el primero o en la transición.

Otra precaución: las lecturas pueden aparecer en el informe en el día en que se leen y no en el día en que se tomó prestado el libro. Un lector que descargó en mayo puede leer en agosto. No atribuyas a la campaña de esta semana todo lo que hoy aparece.

Lleva un diario mínimo junto a los números, con una línea por suceso: fecha, qué hiciste o qué pasó, qué título afecta. Sin ese diario, a los tres meses nadie recuerda por qué subió la curva.

### Qué puedes mejorar en el libro y qué no

Si la suscripción muestra que muchos empiezan y pocos terminan, tienes una señal editorial. Las mejoras legítimas son las mismas que harías para cualquier lector: un comienzo que entre antes en materia, preliminares breves en la versión digital, un índice útil, capítulos con un cierre que invite a seguir porque la historia lo pide, y un final de libro que indique con claridad cuál es el tomo siguiente.

Ten en cuenta dónde colocar las cosas. En una edición digital, diez páginas de dedicatorias, prólogos y agradecimientos antes del primer capítulo consumen la muestra gratuita y la paciencia. Puedes llevar parte de ese material al final. Algunas tiendas han advertido contra reordenar el contenido para inflar la lectura medida; la regla práctica es que cada cambio debe poder defenderse como mejora para el lector.

Lo que no debes hacer es convertir una novela en tres fragmentos sin cierre para cobrar tres veces, ni añadir capítulos de relleno. El lector lo nota, y las reseñas lo dicen.

### Suscripción, biblioteca y venta no son lo mismo

Es fácil meter en un mismo saco todo lo que no sea «comprar». Conviene separarlos. En una **biblioteca**, una institución adquiere un ejemplar o una licencia y presta a sus usuarios, que no pagan por ello; el pago a quien publica depende de la compra o licencia y del modelo acordado. En algunos países existe además una remuneración por préstamo público, gestionada según la ley aplicable. En una **suscripción comercial**, el lector paga a una empresa y esa empresa reparte según sus reglas. En una **venta**, el lector adquiere una licencia de acceso a tu libro concreto por un precio que tú fijaste o conoces.

La diferencia importa para la exclusividad. Un programa exclusivo puede impedir el préstamo digital a través de otros proveedores mientras dure. Si las bibliotecas son parte de tu propósito, esa es una pérdida que no aparece en una hoja que solo suma ingresos.

### Decidir por título y por momento

No inscribes un autor, inscribes obras. En un catálogo puedes tener la serie en un modelo y el manual en otro, siempre que las condiciones lo permitan. También puedes cambiar con el tiempo: exclusividad durante el lanzamiento, cuando no hay otras ventas que perder, y distribución amplia cuando el libro ya tiene lectores en varias tiendas. O lo contrario: un libro antiguo que casi no se vende puede encontrar en un catálogo por cuota lectores que no lo habrían pagado.

El **primer tomo de una serie** merece un análisis aparte porque su función es atraer. Puedes aceptar un ingreso bajo en él si el paso de lectura es alto. Pero escribe esa intención y el número que la justifica; de lo contrario, «es para atraer» sirve para explicar cualquier mal resultado.

Por último, pregunta qué pasa al salir. Los lectores que tenían el libro abierto en la suscripción quizá conserven acceso durante un tiempo, según las reglas del servicio, y la exclusividad suele mantenerse hasta el final del periodo comprometido aunque hayas cancelado la renovación. Comprueba la fecha exacta antes de subir el libro a otra parte.

### Lo que no debes hacer

Un fondo común se reparte entre todos. Inflar lecturas con programas automáticos, intercambios organizados de «te leo y me lees», pagos a granjas de clics o libros rellenos para acumular páginas perjudica a otros autores y a los lectores, incumple las condiciones y puede considerarse fraude según la ley aplicable. Las plataformas investigan patrones anómalos, pueden retener pagos y cerrar cuentas, a veces también ante actividad que el autor dice no haber contratado. Desconfía de quien ofrezca «promoción» que garantiza páginas leídas. No es marketing.

Si detectas en tus informes una subida inexplicable, avisa al soporte y deja constancia. Actuar pronto es mejor que disfrutar del dato.

### Audio y suscripción

En audio la lógica es parecida y la unidad suele ser el tiempo escuchado o la escucha que supera un umbral. Producir un audiolibro cuesta más que un libro digital, por narración y edición de sonido, así que la cuenta incluye recuperar esa inversión. Los contratos de producción y distribución de audio tienen sus propias condiciones de exclusividad y duración, a veces largas. Este programa los trata aparte; aquí basta con no trasladar sin más las conclusiones del texto al audio.

![Matriz de cuatro cuadrantes que cruza si el libro se lee entero con si sus lectores están suscritos para orientar la decisión](../../../assets/diagramas/clases/24-15-3.svg)

La matriz resume la orientación inicial cruzando el modo de lectura con la presencia de suscriptores entre tu público. La esquina favorable es la del libro que se lee entero y cuyos lectores ya usan el servicio. Sirve para elegir qué probar primero, no para decidir sin medir. Deja de valer cuando el servicio paga por umbral o por préstamo, donde un libro de consulta puede comportarse de otra forma, y cuando hay exclusividad, que añade un coste que la matriz no refleja.

## Ejemplo guiado

Datos y personajes ficticios.

**Antes.** Carolina piensa: «Inscribo los cuatro libros. En suscripción te lee más gente, así que gano más».

La frase junta dos afirmaciones sin probar (más gente y más ingreso) y trata como iguales libros que se leen de maneras distintas.

**Paso 1: línea base.** En los últimos seis meses vendió, de media mensual, 20 copias del primer tomo, 10 del segundo, 7 del tercero y 15 del manual. De las ventas de las novelas, una parte pequeña viene de otra tienda, donde además una biblioteca adquirió el primer tomo por medio de un agregador.

**Paso 2: supuestos.** Valor por página entre 0,003 y 0,0045; lectura media entre 55 y 80 por ciento; proporción de lectores que habrían comprado entre 15 y 40 por ciento. Los escribe en una hoja con su origen: «supuesto propio, sin dato».

**Paso 3: tres escenarios.** Prudente, central y favorable. En el central, el ingreso por lector de la primera novela es de unos 0,84 y el paso de lectura hacia los tomos siguientes lo eleva a cerca de 1,47.

**Paso 4: coste de la exclusividad.** Sumar las ventas en otra tienda y decidir si acepta dejar de estar en el préstamo bibliotecario durante la inscripción. Para ella esto último pesa: la biblioteca es de su puerto.

**Paso 5: el manual.** Con lectura media estimada del 15 por ciento, el ingreso por lector es muy bajo y hay más probabilidad de que quien lo necesite lo compre. Queda fuera.

**Paso 6: alternativa sin exclusividad.** Comprueba si un servicio sin exigencia de exclusividad llega a sus lectores. Si la hay, probarlo primero cuesta menos.

**Después.**

> Manual: solo venta. Novelas: prueba en un servicio sin exclusividad durante tres meses completos. No inscribo en un programa exclusivo mientras la biblioteca local sea un objetivo. Criterio para continuar: ingreso total de la serie igual o superior a la media anterior, sin campañas en el periodo. Revisión: fecha anotada en el calendario.

**Paso 7: qué pasa a los tres meses.** Supón, siempre en la ficción, que la prueba termina con 11 copias del primer tomo de media, frente a 14 de la línea base, y con lectura medida que aporta lo equivalente a otras 6 copias. En dinero, la serie queda algo por encima de la media anterior. Pero el diario muestra que en el segundo mes hubo una feria local donde vendió ejemplares impresos y habló de la serie. Carolina anota: «resultado compatible con continuar, no concluyente». Alarga la prueba tres meses más con la misma regla, en lugar de declarar un éxito.

La decisión no dice que la suscripción exclusiva sea mala. Dice que, con lo que Carolina valora y lo poco que sabe, el coste de equivocarse es mayor por esa vía.

### Segundo caso: un título nuevo sin historia

Un autor inventado lanza una primera novela. No tiene línea base ni otras tiendas con ventas. Para él, la canibalización es casi hipotética y el problema es que nadie lo conoce. Una inscripción exclusiva de un periodo, con revisión al final, puede ser una prueba barata: pierde poco y aprende cuánto se lee del libro, dato que la venta no le daría. Si la mayoría abandona en el primer capítulo, el informe le está hablando del comienzo de la novela, no del modelo de pago.

## Práctica

**Materiales:** hoja de cálculo, las condiciones oficiales vigentes de un programa con exclusividad y de otro sin ella, datos de ventas propios o inventados y señalados como tales.

**Tiempo estimado:** dos horas.

1. **Condiciones (30 minutos).** En `condiciones.md`, para cada programa: unidad de medida, forma de cálculo, exclusividad, duración y renovación, forma de salir, países. Fuente y fecha.
2. **Línea base (15 minutos).** Tabla de ventas mensuales por título y tienda.
3. **Modelo (35 minutos).** Hoja con celdas de entrada separadas: regalía por venta, extensión normalizada, valor por unidad, porcentaje leído, proporción que habría comprado, paso entre tomos. Fórmulas visibles.
4. **Sensibilidad (20 minutos).** Varía cada supuesto por separado y anota cuál cambia más el resultado.
5. **Decisión (20 minutos).** En `suscripcion.md`, decisión por título, criterio de continuidad, plazo y condición de salida.

**Entregables:** `condiciones.md`, la hoja y `suscripcion.md`.

## Ejercicios

### 1. Valor del fondo

Fondo ficticio de 100.000 unidades monetarias y 25.000.000 de páginas leídas. Calcula el valor por página y lo que cobra un libro con 12.000 páginas leídas. Repite con 32.000.000 de páginas totales.

**Criterio de aceptación:** muestras la división y explicas en una frase por qué cambia el pago.

**Solución:** 0,004 y 48,00. Con la lectura total mayor, el valor es 0,003125 y cobra 37,50: el mismo esfuerzo de tus lectores vale menos porque el fondo se reparte entre más lectura.

### 2. Lectores por venta

Regalía de 3,50; libro de 200 páginas; valor por página 0,0035; lectura media 70 por ciento. ¿Cuántos lectores igualan una venta?

**Criterio de aceptación:** resultado con un decimal y el supuesto más frágil señalado.

**Solución:** ingreso por lector 200 por 0,7 por 0,0035, es decir, 0,49. Hacen falta 7,1 lectores.

### 3. Equilibrio de canibalización

Con el ejercicio anterior, ¿qué proporción de lectores por suscripción que habrían comprado anula la ganancia?

**Criterio de aceptación:** expresas la proporción y la interpretas.

**Pista y solución:** divide el ingreso por lector entre la regalía: 0,49 entre 3,50 es 0,14. Si más de 14 de cada 100 habrían comprado, pierdes.

### 4. Tu libro y la unidad

Describe cómo se lee un libro tuyo (entero, por partes, para consultar, repetidas veces) y qué modelo lo favorece o perjudica.

**Criterio de aceptación:** argumentas desde el uso real, con al menos un contraejemplo.

### 5. Diseña la prueba

Redacta una prueba de tres meses para un título.

**Criterio de aceptación:** línea base, métricas, criterio de continuidad fijado de antemano, acontecimientos a anotar y procedimiento de salida.

**Pista:** si no puedes decir qué resultado te haría salir, no es una prueba.

### 6. Lee el informe

Un título muestra 6.000 páginas en un mes y 9.000 en el siguiente; en el segundo hubo una reseña en un boletín local y además se publicó el tomo siguiente. Escribe qué puedes afirmar y qué no.

**Criterio de aceptación:** separas la observación (subieron las páginas) de las dos causas posibles y propones un dato que ayudaría a distinguirlas.

**Solución comentada:** puedes afirmar el aumento y que coincidió con dos sucesos. No puedes repartirlo entre ellos. Ayudaría ver la lectura del tomo nuevo y comparar con meses sin sucesos, aunque ni así tendrás certeza.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Presupuesto que no se cumple | Valor por unidad tomado como fijo | Usar rango y revisar cada mes |
| Caen las ventas y no se sabe por qué | No había línea base ni registro de sucesos | Registrar antes y durante |
| Infracción de exclusividad | El archivo seguía en otra tienda o en el sitio propio | Retirar y verificar antes de inscribir |
| Libro de consulta que rinde casi nada | Modelo por páginas para lectura parcial | Mantenerlo en venta |
| Cuenta bajo revisión | Lecturas infladas por servicios dudosos | No contratar; avisar al soporte |
| Renovación no deseada | No se revisó el final del periodo | Anotar fecha y decidir antes |

Los errores de exclusividad y de lecturas artificiales son los más graves porque pueden afectar a toda la cuenta, no a un libro. El de las previsiones es el más común, y se cura enseñando el rango en lugar de la cifra optimista.

## Autoevaluación

**1. ¿Por qué el mismo número de páginas puede pagarse distinto en dos meses?**

<details><summary>Respuesta</summary>

Porque en un modelo de fondo común el valor por página es el fondo dividido por la lectura total, y ambas cifras cambian de un periodo a otro.

</details>

**2. ¿Qué libro favorece un pago por umbral de lectura?**

<details><summary>Respuesta</summary>

Uno cuyo comienzo retiene bien y en el que alcanzar el umbral es fácil, por ejemplo un libro corto. Lo leído después del umbral no suma pago, aunque sí importa para la reputación y el paso a otros títulos.

</details>

**3. ¿Qué es la canibalización y por qué cuesta medirla?**

<details><summary>Respuesta</summary>

Es la pérdida de ventas cuando quien habría comprado lee por cuota. Cuesta medirla porque no observas qué habría hecho esa persona y las ventas cambian por muchas causas a la vez.

</details>

**4. ¿Qué hay que restar si el programa exige exclusividad?**

<details><summary>Respuesta</summary>

Las ventas y préstamos que hoy se producen fuera, la presencia en esos canales y el valor de poder ofrecer el archivo en tu propio sitio. También el riesgo de depender de un solo servicio.

</details>

**5. ¿Por qué conviene fijar el criterio de continuidad antes de la prueba?**

<details><summary>Respuesta</summary>

Para no escoger después la métrica que confirme la preferencia previa. Un criterio escrito antes permite decidir aunque el resultado decepcione.

</details>

**6. ¿Por qué el paso de lectura importa en una serie?**

<details><summary>Respuesta</summary>

Porque un lector nuevo del primer tomo puede leer los siguientes; su valor es la suma esperada de esas lecturas, no solo la primera.

</details>

**7. Un servicio te promete miles de páginas leídas por un pago. ¿Qué haces?**

<details><summary>Respuesta</summary>

No contratarlo. Es probable que implique actividad artificial prohibida, con riesgo de retención de pagos o cierre de cuenta. Si ya hubo actividad anómala, comunícalo al soporte.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Suscripción de lectura | Reading subscription | Acceso a un catálogo a cambio de una cuota periódica |
| Fondo común | Royalty pool | Dinero que se reparte entre quienes publican según la lectura |
| Página normalizada | Normalized page | Unidad del servicio para medir lectura con independencia del tamaño de letra |
| Umbral de lectura | Read-through threshold | Porcentaje que debe alcanzarse para que una lectura genere pago |
| Canibalización | Cannibalization | Ventas perdidas porque el lector usa otra vía menos rentable |
| Paso de lectura | Series read-through | Proporción de lectores que continúa con el tomo siguiente |
| Línea base | Baseline | Datos anteriores a un cambio con los que comparar |
| Exclusividad | Exclusivity | Obligación de no ofrecer la obra en otros canales |

## Evidencia y criterio de aceptación

**Artefacto:** hoja de simulación y `suscripcion.md`.

- [ ] Condiciones de al menos un programa con fuente y fecha.
- [ ] Ingreso por venta y por lector en suscripción en la misma unidad.
- [ ] Todos los supuestos visibles y marcados como dato o hipótesis.
- [ ] Tres escenarios y análisis de sensibilidad.
- [ ] Coste de la exclusividad considerado cuando aplique.
- [ ] Decisión por título con plazo y criterio de salida.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Una sola cifra sin supuestos ni fuentes |
| Suficiente | Comparación con escenarios y decisión justificada |
| Sólido | Además, equilibrio de canibalización, sensibilidad y prueba diseñada |

## Límites

Las cifras de la clase son inventadas y no anticipan lo que pagará ningún servicio. Las condiciones, países y métodos de cálculo cambian: verificar vigencia. No se abordan las bibliotecas públicas con licencias propias ni los acuerdos negociados por grandes editoriales. Los contratos de exclusividad y la tributación de estos ingresos dependen de la ley aplicable; no es asesoría legal ni financiera.

Si usas inteligencia artificial para construir la hoja, revisa cada fórmula a mano con un caso sencillo y regístralo en tu declaración de uso. Sobre ética, los fondos comunes son un bien compartido: manipularlos quita dinero a otros autores. Sobre accesibilidad, la suscripción no garantiza que la aplicación ni tu archivo sean utilizables con lector de pantalla; compruébalo.

### Preguntas frecuentes

**¿La suscripción es mala para los autores?** No hay respuesta general. Depende del libro, del público, de la exclusividad y de cuánto valoras otros canales.

**¿Puedo entrar y salir cuando quiera?** Depende del contrato: hay periodos mínimos y renovaciones automáticas en algunos programas.

**¿Las lecturas cuentan como ventas en los listados?** No lo des por sentado; consulta lo que el servicio publica.

## Fuentes

- Amazon Kindle Direct Publishing, ayuda oficial sobre KDP Select, Kindle+ (antes Kindle Unlimited) y el cálculo por páginas normalizadas. Qué respalda: fondo, unidad de medida y exclusividad. (verificada: https://kdp.amazon.com/en_US/help/topic/G200798990 , https://kdp.amazon.com/en_US/help/topic/G201541130; consultada el 2026-12-25; las páginas llaman Kindle+ a la suscripción).
- Rakuten Kobo, condiciones de Kobo Plus para quienes publican con Kobo Writing Life. Qué respalda: participación y forma de pago vigente. (sin confirmar: el sitio oficial de Kobo bloqueó la consulta; comprueba el dato allí antes de decidir).
- Everand, información para editores y condiciones del servicio. Qué respalda: modelo de acceso por cuota. (verificada: https://support.scribd.com/hc/en-us/articles/210129486-Everand-Subscriber-Agreement; consultada el 2026-12-25; acuerdo de suscriptores, no condiciones para editores).
- Storytel, información corporativa y para editores. Qué respalda: suscripción centrada en audio. (verificada: https://www.storytelgroup.com/en/; consultada el 2026-12-25).
- Carl Shapiro y Hal R. Varian, Information Rules, Harvard Business School Press. Qué respalda: lógica económica del acceso, el agrupamiento y los precios de bienes de información. (ficha confirmada: https://lccn.loc.gov/98024923; consultada el 2026-12-25; contenido no consultado).

## Conexiones y siguiente paso

Esta clase amplía KDP Select y exclusividad y usa el cálculo de Precio, impresión y regalías. Se relaciona con Smashwords, Streetlib y otros agregadores, que pueden llevar tu libro a varias suscripciones, y con Reseñas, ranking y algoritmos.

El siguiente paso es Wattpad, Substack y publicación por entregas. Allí la relación con el lector también es continua, pero eres tú quien marca el ritmo de entrega y quien debe decidir qué ocurre con los derechos cuando las entregas se convierten en libro.

---

<div align="center">

**[← Clase 24.14](../../24/14/README.md) · [📘 Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.16 →](../../24/16/README.md)**

[⏮ Bloque 23](../../../partes/23-premios-literarios-certamenes-internacionales-y-oportunidade.md) · [Bloque 25 ⏭](../../../partes/25-software-y-produccion-editorial.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
