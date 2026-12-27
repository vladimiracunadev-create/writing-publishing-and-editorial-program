<div align="center">

# 📗 Clase 40.14 — Publicidad paga: Amazon Ads, Meta y otras

**Bloque 40 · Marketing del libro y comunidad · clase 14 de 26**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 40.13](../../40/13/README.md) · [📘 Bloque 40](../../../partes/40-marketing-del-libro-y-comunidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 40.15 →](../../40/15/README.md)**

[⏮ Bloque 39](../../../partes/39-cadena-de-suministro-distribucion-y-ventas.md) · [Bloque 41 ⏭](../../../partes/41-historia-del-libro-y-de-la-edicion.md)

</div>

---

**Roles que más usan esta parte:** [Autor/a independiente (autopublicado)](../../../roles/autor-independiente.md) · [Redactor/a y copywriter](../../../roles/redactor-copywriter.md) · [Gerente de marketing editorial](../../../roles/gerente-marketing-editorial.md) · [Diseñador/a de cubiertas](../../../roles/disenador-cubiertas.md) · [Especialista en metadatos e ONIX](../../../roles/especialista-metadatos-onix.md) · [Analista de datos editoriales](../../../roles/analista-datos-editoriales.md)

## Antes de empezar

De Público objetivo y posicionamiento traes la descripción de tu lector y tus comparables. De Sinopsis, solapas y textos de venta, la frase gancho y los textos cortos que ahora tendrás que condensar todavía más. De Sitio web y SEO, la página a la que puedes enviar tráfico. De La editorial como empresa y de Autor profesional y negocio, la costumbre de saber cuánto te queda por cada ejemplar vendido. Esta clase se apoya en todo eso porque la publicidad no arregla nada: solo lleva gente hacia lo que ya existe.

El caso es inventado. Rosa Quiroga ha publicado por su cuenta *La huerta del balcón*, un libro práctico para cultivar verduras en espacios pequeños. Lleva tres meses a la venta, tiene una ficha correcta, unas pocas reseñas de lectores reales y ventas muy lentas. Un domingo lee que «con anuncios se disparan las ventas», carga una tarjeta en una plataforma, escribe treinta palabras sueltas y deja un presupuesto diario sin fecha de fin. Diez días después ha gastado más de lo que ha ingresado y no sabe qué pasó. Te pide que la ayudes a rehacer la prueba con cabeza.

Vas a producir `plan-campana-prueba.md`, con presupuesto, segmentación, dos anuncios y criterio de parada, y `registro-campana.csv`, donde anotarás cada día o cada semana lo que gastas y lo que obtienes. Si no vas a gastar dinero real, harás el ejercicio completo con cifras ficticias: la lógica es la misma y no cuesta nada equivocarse sobre el papel.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar con tus palabras qué es una subasta publicitaria y por qué no gana siempre quien más ofrece.
2. Calcular el margen por ejemplar y el gasto máximo que puedes permitirte por cada venta.
3. Elegir entre segmentación por búsqueda, por libros afines y por intereses según tu libro.
4. Escribir dos anuncios que difieran en una sola variable y que no prometan lo que el libro no da.
5. Redactar, antes de gastar, una regla de parada con cifras y fechas.
6. Leer los datos de una campaña distinguiendo lo que muestran de lo que solo sugieren.

No se te pide dominar una plataforma concreta. Las pantallas, los nombres de los botones, las tarifas y las políticas cambian con frecuencia, y cualquier detalle de ese tipo se verifica vigente antes de usarlo. Se te pide entender el mecanismo, que cambia mucho menos.

## Por qué importa

La publicidad paga es la única parte del marketing del libro en la que puedes perder dinero deprisa mientras duermes. Un boletín mal escrito cuesta una tarde; una campaña sin tope puede costar el ingreso de meses. A la vez, es una de las pocas formas de poner un libro delante de personas que no te conocen, sin depender de que alguien quiera recomendarte. Por eso conviene mirarla sin entusiasmo ni rechazo, como una herramienta con un precio y un riesgo.

Hay además una razón de honestidad. Un anuncio es un texto de venta comprimido, y la tentación de exagerar aumenta cuando quedan pocos caracteres. «El mejor libro sobre huertos» no se puede sostener; «cultiva tomates, lechugas y aromáticas en un balcón de dos metros» describe lo que el libro contiene, si de verdad lo contiene.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Subasta | Varias ofertas compiten por un mismo espacio | Explica por qué el precio por clic no es fijo |
| Margen | Lo que ingresas menos lo que cuesta cada ejemplar | Marca el límite de lo que puedes gastar por venta |
| Segmentación | Criterio para decidir quién ve el anuncio | Evita pagar por personas que no leerían el libro |
| Anuncio | Mensaje que provoca o no un clic | Es la parte que tú controlas por completo |
| Regla de parada | Condición escrita antes de gastar | Protege contra el «un poco más, a ver» |
| Atribución | Criterio con que se asigna una venta a un anuncio | Determina cuánto puedes creer en el informe |

## La idea, paso a paso

### Qué compras cuando pagas publicidad

Cuando pagas un anuncio no compras ventas. Compras la posibilidad de que un mensaje aparezca ante alguien. Si la persona lo ve y no hace nada, has comprado una impresión. Si pulsa, has comprado un clic. Si además compra el libro, has obtenido una venta, pero eso ya no lo decide la plataforma sino la persona, la ficha, el precio, la portada y el momento.

Piensa en una cadena con cuatro eslabones: mostrar, atraer, convencer y entregar. El anuncio trabaja sobre los dos primeros. La ficha del libro trabaja sobre el tercero. La disponibilidad trabaja sobre el cuarto. Si el libro figura como agotado o tarda semanas en llegar, el anuncio más brillante paga clics que terminan en nada.

De aquí sale la primera regla práctica: antes de anunciar, revisa que la cadena esté entera. Abre la página a la que enviarás a la gente desde un teléfono. Comprueba portada, precio, formatos, sinopsis, muestra de lectura y botón de compra. Rosa descubrió que su ficha mostraba una sinopsis antigua, con el subtítulo de un borrador. Había pagado diez días de visitas hacia un texto que no describía su libro.

### La subasta, explicada sin misterio

La mayoría de las plataformas publicitarias reparten sus espacios mediante subastas automáticas. Cada vez que hay un hueco disponible, el sistema compara los anuncios que podrían ocuparlo y elige uno. Tú no estás presente: fijas de antemano cuánto estás dispuesto a pagar y el sistema puja por ti.

La idea importante es que la puja no lo decide todo. La guía de Amazon Ads para autores indica que la puja y la relevancia del anuncio para la búsqueda del lector determinan juntas si el anuncio se muestra. Otras plataformas describen mecanismos parecidos, en los que pesa también la estimación de que la persona reaccione. No conoces la fórmula exacta ni la necesitas. Necesitas entender la consecuencia: un anuncio poco relacionado con lo que la persona busca puede no mostrarse aunque pujes mucho, o mostrarse caro y sin resultado.

Un ejemplo. Rosa incluyó en su primera campaña la palabra «jardín». Quien busca «jardín» puede querer muebles de exterior, una novela con esa palabra en el título o un manual de paisajismo para grandes fincas. Su libro habla de macetas en un balcón. La palabra es amplia, hay mucha competencia por ella y casi ninguna de esas personas es su lectora. En cambio, «cultivar tomates en maceta» la buscará menos gente, pero casi toda quiere lo que ella ofrece.

El contraejemplo también enseña. No toda búsqueda muy específica sirve: si escribes una frase tan larga que nadie la teclea, el anuncio no se muestra nunca. No gastas, lo cual no es grave, pero tampoco aprendes. La prueba consiste en encontrar expresiones lo bastante concretas para que sean tuyas y lo bastante comunes para que alguien las use.

### Cómo se cobra

En el modelo de **coste por clic** pagas cuando alguien pulsa el anuncio. Es el modelo que la guía de Amazon Ads describe para los anuncios de productos patrocinados. En el modelo de **coste por mil impresiones** pagas por las veces que el anuncio se muestra, pulsen o no. Algunas redes permiten elegir qué quieres que optimicen: clics, visualizaciones, visitas a tu sitio.

La diferencia tiene consecuencias. Si pagas por clic, un anuncio que nadie pulsa no te cuesta dinero, pero tampoco sirve. Si pagas por impresiones, un anuncio flojo te cuesta lo mismo que uno bueno. Para una primera prueba con poco dinero, pagar por clic suele ser más fácil de entender, porque cada gasto corresponde a una acción visible.

Dos palabras más. **Puja** es lo máximo que ofreces por un clic o por un millar de impresiones. **Presupuesto** es el tope que la campaña puede gastar en un día o en total. Son cosas distintas y conviene fijar ambas. Una puja baja con presupuesto sin límite sigue siendo una campaña sin límite. Lee además en las condiciones de la plataforma cómo se aplica el presupuesto diario, porque algunas permiten que un día concreto se gaste algo más y lo compensen otro día; verifica la regla vigente.

### La aritmética que no puedes saltarte

Antes de abrir ninguna plataforma, haz una cuenta en papel. Todas las cifras que siguen son inventadas y sirven solo para mostrar el método.

Rosa vende el libro en papel a 18 unidades de su moneda. De esa cifra, la tienda retiene su parte y hay un coste de impresión. Supón que a ella le quedan 6 por ejemplar. Ese es su **margen unitario**: el dinero que de verdad entra con cada venta, antes de impuestos y antes de publicidad.

Si para vender un ejemplar mediante anuncios gasta 4, le quedan 2. Si gasta 6, ha trabajado gratis. Si gasta 9, paga 3 por el privilegio de vender. Ese número, el gasto publicitario dividido entre las ventas atribuidas, se llama **coste por venta** o coste de adquisición.

Ahora añade los clics. Si cada clic cuesta 0,30 y de cada veinte personas que entran una compra, el coste por venta es 0,30 multiplicado por 20, es decir, 6. Justo el margen: no gana ni pierde. Para ganar necesita clics más baratos, una ficha que convenza a más gente o un margen mayor.

Fíjate en lo que revela esta cuenta. La proporción de visitantes que compran, llamada **conversión**, pesa tanto como el precio del clic. Si la ficha mejora y compra una de cada diez personas, el coste por venta baja a 3 sin tocar la campaña. Por eso, cuando una campaña pierde dinero, el primer sospechoso no siempre es la puja.

Hay excepciones legítimas. Si el libro es el primero de una serie, parte de quienes lo compran pueden comprar después los siguientes, y entonces puedes aceptar perder un poco en el primero. Si vendes un curso o una consulta asociados al libro, el ejemplar es una puerta. Pero esas cuentas solo valen si tienes datos propios sobre cuántos pasan al segundo paso. «Seguro que después compran más» no es un dato.

### La segmentación: a quién le hablas

Segmentar es decidir quién puede ver el anuncio. Hay tres familias principales, y la figura final de esta clase las compara. La primera parte de lo que la persona **busca**: eliges palabras o expresiones y el anuncio aparece cuando alguien las escribe. La segunda parte de lo que la persona **está mirando**: eliges libros o categorías y el anuncio aparece en sus páginas. La tercera parte de **quién es o qué le interesa**, según lo que la red social infiere de su actividad.

La guía de Amazon Ads para autores distingue una modalidad automática, en la que el sistema decide a partir de los datos del libro, y dos manuales, por palabras clave y por productos. La automática sirve para descubrir búsquedas que no habrías imaginado; las manuales sirven para concentrar el gasto en lo que ya sabes. Una secuencia razonable es empezar con una automática de tope bajo, leer qué búsquedas trajeron clics y después mover las buenas a una campaña manual.

En las manuales aparece además el **tipo de concordancia**, que regula cuánto debe parecerse la búsqueda del lector a tu expresión. Cuanto más estricta, menos apariciones y más precisas; cuanto más abierta, más apariciones y más ruido. Los nombres y el comportamiento exacto de cada tipo varían, así que léelos en la ayuda vigente antes de elegir.

Para una red social, el razonamiento cambia. La persona no está buscando un libro: está mirando fotos de amigos o videos. Tu anuncio interrumpe. Eso exige un mensaje que se entienda en un segundo y una imagen que se reconozca en pantalla pequeña. La intención de compra suele ser menor que en una tienda, y conviene contarlo en las expectativas.

### Los comparables como punto de partida

En la segmentación por libros afines, tus comparables de Público objetivo y posicionamiento se convierten en objetivos. Elige obras que tu lector haya podido leer y que el tuyo complemente. Rosa escogió manuales de cultivo en maceta y libros sobre vida sostenible en pisos pequeños.

Evita dos tentaciones. La primera es apuntar solo a los superventas del tema: tienen mucha competencia y sus visitantes buscan precisamente ese libro. La segunda es apuntar a obras que no tienen nada que ver porque venden mucho. Pagarás visitas de personas que no quieren lo tuyo.

Ten presente también que usar el nombre de otra persona o de otra obra en el **texto** del anuncio es un asunto distinto de usarlo como criterio de segmentación. Muchas plataformas restringen lo primero, y además pueden entrar en juego marcas y normas de competencia. Depende de la ley aplicable y de la política vigente; no es asesoría legal.

### El anuncio: pocas palabras y una promesa cumplible

Un anuncio tiene una tarea modesta: hacer que la persona adecuada pulse y que la inadecuada siga de largo. Lo segundo es tan valioso como lo primero cuando pagas por clic. Si tu texto es vago y atractivo, atraerás curiosos que no comprarán y pagarás cada uno.

Compara estas dos versiones, escritas para el caso:

> «El libro que cambiará tu vida verde. Descúbrelo ya.»

> «Tomates, lechugas y hierbas en un balcón pequeño. Calendario de siembra y macetas paso a paso.»

La primera no dice qué es, promete algo imposible de comprobar y podría anunciar cualquier cosa. La segunda dice para quién es, qué contiene y en qué formato. Quien no tenga balcón no pulsará, y eso está bien.

En una tienda, a menudo el anuncio es la propia portada con título, precio y valoración. Ahí el margen de redacción es mínimo y la portada hace casi todo el trabajo. Si la portada no se lee en miniatura, ningún ajuste de puja lo compensará: vuelve a Título, subtítulo y portada como marketing.

### Probar una cosa cada vez

Publicar dos anuncios sirve para aprender algo. Para que aprendas, deben diferir en **una sola** variable: el texto, la imagen o el público. Si cambias las tres y uno funciona mejor, no sabrás por qué.

Rosa probó dos textos con la misma portada y la misma segmentación. El anuncio A hablaba de «ahorrar en la compra»; el B, de «cosechar en poco espacio». Tras la prueba, B tuvo más clics en proporción a sus apariciones. ¿Demuestra que la gente no quiere ahorrar? No. Demuestra que, en esa plataforma, con ese público y en esas fechas, el segundo texto atrajo más pulsaciones. Es una pista para la siguiente prueba, no una ley.

Además, con pocos datos las diferencias pueden ser azar. Si A tiene tres clics y B tiene cinco, no hay nada que concluir. No existe un número mágico, pero sí una actitud: cuanto más pequeña la muestra, más prudente la frase con la que la resumes.

### La regla de parada

Escribe antes de empezar en qué condiciones apagarás la campaña. Si lo decides sobre la marcha, decidirá la esperanza. Una regla útil tiene tres partes: un tope total de gasto, un plazo y un umbral de rendimiento.

Ejemplo ficticio para Rosa: «Tope total de 90. Duración máxima de 21 días. Si al gastar 45 no hay ninguna venta atribuida, pauso y reviso la ficha. Si el coste por venta acumulado supera 8 al llegar a 60, paro. Si es igual o menor que 5, puedo renovar con el mismo tope, sin subirlo».

Observa que la regla contempla qué hacer cuando no hay ventas, cuando las hay caras y cuando las hay rentables. No deja ningún caso a la improvisación. Y prohíbe la reacción más habitual ante un mal resultado, que es subir el presupuesto para «dar tiempo al algoritmo».

![Secuencia de seis pasos de una campaña de prueba: tope de gasto, meta, segmentación, anuncios, lectura de datos y decisión de parar o seguir](../../../assets/diagramas/clases/40-14-1.svg)

La figura muestra la campaña como una secuencia que empieza por el dinero que puedes perder y termina en una decisión. Lo que sostiene es que la parada no es un fracaso añadido al final, sino una pieza que se diseña desde el principio. Deja de valer si la tomas como lineal: en la práctica volverás a los pasos anteriores varias veces, y cada vuelta debe tener su propio tope.

### Atribución: qué venta es de quién

El informe de una plataforma dice cuántas ventas «atribuye» a tu anuncio. La atribución es una convención: la plataforma decide que una compra hecha dentro de cierto plazo después de un clic cuenta para la campaña. Ese plazo y esa regla varían, y conviene leerlos.

Esto produce dos errores opuestos. Puede contarse como fruto del anuncio una compra que habría ocurrido igual, por ejemplo la de alguien que ya te seguía y pulsó el anuncio por comodidad. Y pueden no contarse ventas que sí provocó, como la de quien vio el anuncio y compró el libro en una librería de su barrio.

Por eso conviene mirar dos cosas a la vez: lo que dice el informe y lo que pasa con tus ventas totales. Si el informe muestra diez ventas y tus ventas totales no se mueven respecto a las semanas anteriores, sospecha. La guía de Amazon Ads menciona un indicador que compara el gasto publicitario con las ventas totales, no solo con las atribuidas, precisamente para mirar el conjunto. Lo trabajarás a fondo en Medición de campañas.

### Leer los datos sin engañarte

Los datos básicos de casi cualquier campaña son impresiones, clics, gasto y ventas atribuidas. De ellos salen tres cocientes. La **proporción de clics** divide clics entre impresiones y habla del anuncio y del público. El **coste por clic** divide gasto entre clics y habla de la subasta. La **conversión** divide ventas entre clics y habla sobre todo de la ficha y del precio.

![Cuatro cuadrantes que cruzan muchos o pocos clics con muchas o pocas ventas para saber qué parte de la cadena revisar en cada caso](../../../assets/diagramas/clases/40-14-2.svg)

Los cuatro cuadrantes muestran que un mismo mal resultado puede venir de sitios distintos y que cada uno pide un arreglo diferente. La conclusión es que no se responde a todo subiendo la puja. El límite es que la matriz separa en cuatro casillas lo que en realidad es gradual, y que con muy pocos datos un anuncio puede saltar de una casilla a otra por azar.

No mires la campaña cada hora. Los informes suelen actualizarse con retraso, las ventas pueden registrarse días después y los cambios frecuentes impiden saber qué efecto tuvo cada uno. Fija un día de revisión, anota las cifras y modifica como mucho una cosa.

### Elegir plataforma

La plataforma se elige por dónde está el lector y por qué tipo de intención tiene allí. Una tienda de libros reúne personas con la tarjeta a mano; una red social reúne personas que no pensaban comprar; un buscador reúne personas con una pregunta. Ningún orden es universal.

Considera también el idioma y el país. No todas las tiendas permiten anunciar en todos los mercados, ni todos los formatos pueden anunciarse igual. La ayuda de KDP enumera los mercados admitidos y requisitos como tener el libro reclamado en la página de autor para ciertos casos; comprueba la lista vigente antes de planificar. Si tus lectores compran sobre todo en librerías físicas, quizá ningún anuncio de tienda en línea sea tu mejor gasto.

![Comparación entre anuncios por búsqueda en una tienda, por libros afines y por intereses en una red social](../../../assets/diagramas/clases/40-14-3.svg)

La comparación ordena las tres formas de elegir público según la cercanía de la persona a la decisión de compra. Sirve para ajustar expectativas: no pidas a una interrupción lo que da una búsqueda. No la leas como una jerarquía fija, porque un libro muy visual puede rendir mejor interrumpiendo que respondiendo a búsquedas que casi nadie hace.

### Cuándo no anunciar

A veces la decisión correcta es no gastar. No anuncies si el margen es tan pequeño que casi cualquier clic te deja en pérdida; si la ficha está incompleta; si el libro no tiene todavía ninguna señal de que interese a alguien fuera de tu círculo; si no puedes permitirte perder la cifra entera; o si no vas a tener tiempo de revisar los resultados.

Tampoco anuncies para calmar la ansiedad. Un libro lento provoca ganas de hacer algo, y pagar es la acción más rápida. Pregúntate antes si el problema es de visibilidad o de propuesta. Si las pocas personas que llegan a la ficha no compran, traer más gente solo multiplicará el problema.

## Ejemplo guiado

El caso completo es inventado, incluidas las cifras, y no indica qué resultados cabe esperar en ninguna plataforma.

### Primer intento: lo que salió mal

Rosa gastó 120 en diez días. Su informe mostraba 40.000 impresiones, 300 clics y 5 ventas atribuidas. La cuenta es rápida: coste por clic de 0,40; proporción de clics de 0,75 por ciento; conversión de una venta por cada sesenta clics; coste por venta de 24. Con un margen de 6 por ejemplar, cada venta le costó cuatro veces lo que ingresaba.

Antes de tocar la puja, miró las tres cosas que la cadena pide. Las expresiones eran genéricas: «jardín», «plantas», «libros de regalo». La ficha tenía la sinopsis antigua. El presupuesto diario no tenía fecha de fin. Había tres fallos independientes, y subir o bajar la puja no resolvía ninguno.

### Segundo intento: el plan escrito

Corrigió la ficha y esperó unos días para ver las ventas sin publicidad: esa sería su línea de base, el ritmo con el que comparar. Fueron dos ejemplares en una semana.

Después escribió el plan:

> **Meta:** saber si las búsquedas sobre cultivo en maceta traen compradores a un coste por venta igual o menor que 5.
>
> **Tope:** 90 en total, 21 días como máximo, presupuesto diario de 4.
>
> **Segmentación:** doce expresiones concretas sobre balcón, maceta y huerto urbano, y seis libros afines.
>
> **Anuncios:** A, «Cosecha en poco espacio»; B, «Ahorra cultivando en casa». Misma portada.
>
> **Parada:** pausa a los 45 sin ventas; fin a los 60 si el coste por venta supera 8.
>
> **Revisión:** lunes y jueves.

Fíjate en que la meta no es «vender más», sino responder una pregunta. Si la respuesta es «no», la campaña habrá cumplido su función con 90 como mucho.

### Lo que ocurrió y cómo se interpretó

Al cabo de 21 días había gastado 78, con 195 clics y 13 ventas atribuidas. Coste por clic de 0,40; conversión de una venta por cada quince clics; coste por venta de 6. La conversión mejoró mucho respecto al primer intento, y la explicación más probable es la suma de una ficha corregida y un público más preciso. No puede separar cuánto se debe a cada cosa, porque cambió ambas.

El coste por venta, 6, iguala el margen. No pierde y no gana. Su regla no decía qué hacer entre 5 y 8, y ahí descubrió un hueco en el plan. Lo anotó y decidió no renovar tal cual, sino quitar las expresiones que habían gastado sin vender y repetir con 45 de tope.

Las ventas totales de esas tres semanas fueron 21, frente a un ritmo previo de unas 6 en el mismo plazo. La diferencia, 15, es compatible con las 13 atribuidas. Tampoco es una prueba: en esas fechas empezaba la temporada de siembra. Rosa escribió en su registro: «Las ventas subieron durante la campaña; parte puede deberse a la primavera. Repetir en un mes sin temporada antes de concluir».

Esa frase es el resultado más valioso del ejercicio. Dice lo que se vio, lo que puede haberlo causado y lo que falta por comprobar.

## Práctica

Taller de unas tres horas, más el tiempo que dure la prueba si decides hacerla con dinero.

**Materiales:** la ficha de tu libro (real o hipotético), tu ficha de público, el precio y el margen, una hoja de cálculo.

**Paso 1 (30 minutos). La cadena.** Abre la página de destino desde un teléfono y revisa portada, precio, sinopsis, formatos, muestra y botón. Anota cada fallo en `plan-campana-prueba.md` y corrígelo si puedes.

**Paso 2 (30 minutos). La aritmética.** Escribe precio, lo que retiene el canal, coste de producción y margen. Calcula el coste por venta máximo y, suponiendo tres niveles de conversión (una de cada diez, veinte y cuarenta visitas), el coste por clic máximo que soportarías en cada uno.

**Paso 3 (40 minutos). La segmentación.** Haz una lista de veinte expresiones que una persona escribiría buscando tu libro sin conocerlo y diez libros afines. Marca cada una como concreta, amplia o dudosa y descarta las amplias.

**Paso 4 (30 minutos). Dos anuncios.** Escribe dos versiones que difieran en una sola variable. Junto a cada afirmación, anota en qué parte del libro se sostiene.

**Paso 5 (20 minutos). La regla de parada.** Redacta tope, plazo y umbrales, incluidos los casos intermedios.

**Paso 6 (20 minutos). El registro.** Crea `registro-campana.csv` con las columnas fecha, gasto, impresiones, clics, ventas atribuidas, ventas totales, cambio realizado y observaciones.

**Paso 7 (10 minutos). La declaración.** Si usaste IA para proponer expresiones o textos, declara el uso y confirma que no introdujo cifras, premios ni reseñas inventadas.

**Entregables:** `plan-campana-prueba.md` y `registro-campana.csv`.

## Ejercicios

### Ejercicio 1: margen y límite

Un libro se vende a 15, el canal retiene 6 y producirlo cuesta 4. Calcula el margen y el coste por venta a partir del cual pierdes dinero.

**Criterio de aceptación:** muestra la resta y formula el límite en una frase. **Solución comentada:** el margen es 5; gastar más de 5 por venta es pérdida, salvo que tengas datos propios de compras posteriores.

### Ejercicio 2: el clic máximo

Con ese margen de 5, compra una de cada veinticinco personas que llegan a la ficha. ¿Cuánto puedes pagar como mucho por clic para no perder?

**Criterio:** la cifra correcta y la operación. **Pista:** divide el margen entre el número de clics necesarios para una venta. El resultado es 0,20.

### Ejercicio 3: podar expresiones

De esta lista para un recetario de panes sin gluten, decide cuáles conservas y por qué: «libros», «pan», «pan sin gluten casero», «recetas para celíacos», «cocina», «masa madre sin trigo».

**Criterio:** una razón por cada expresión, referida a la intención de quien busca. **Solución comentada:** descarta «libros» y «cocina» por amplias; «pan» es dudosa; las otras tres describen una necesidad concreta. «Masa madre sin trigo» exige comprobar que el libro trata ese método.

### Ejercicio 4: una sola variable

Te dan dos anuncios que cambian a la vez texto, imagen y público. Reescribe el diseño de la prueba para que puedas aprender algo.

**Criterio:** se identifica la variable que se prueba y se fijan las otras dos. **Pista:** empieza por la que más dudas te genere.

### Ejercicio 5: regla de parada completa

Escribe una regla para una prueba con tope de 60 que no deje ningún resultado sin decisión prevista.

**Criterio:** contempla cero ventas, ventas con pérdida, punto de equilibrio y ganancia, con cifras y fechas. **Pista:** revisa que los intervalos no dejen huecos, como le pasó a Rosa.

### Ejercicio 6: interpretar un informe

Una campaña muestra 20.000 impresiones, 40 clics y 4 ventas. Di qué está funcionando y qué no.

**Criterio:** calcula proporción de clics (0,2 por ciento) y conversión (una de cada diez) y propone qué revisar. **Solución comentada:** quien llega compra con frecuencia, pero pulsa poca gente; revisa portada, texto o precisión del público antes que la ficha. Con solo cuatro ventas, la conclusión es provisional.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| El gasto crece sin que sepas cuándo parará | Presupuesto diario sin fecha ni tope total | Fija tope total, fecha de fin y regla de parada |
| Muchos clics y casi ninguna venta | La ficha, el precio o el público no encajan | Corrige la ficha y precisa la segmentación antes de pujar más |
| Casi ninguna impresión | Expresiones demasiado raras o puja muy baja | Añade expresiones afines y sube con límite |
| No sabes qué anuncio fue mejor ni por qué | Cambiaste varias variables a la vez | Prueba una variable cada vez |
| El informe dice que vendes y tus totales no se mueven | La atribución cuenta compras que habrían ocurrido | Compara con la línea de base |
| Anuncio rechazado o cuenta suspendida | Texto que incumple la política de la plataforma | Lee la política vigente y reescribe sin superlativos |
| Subes el presupuesto tras un mal resultado | La esperanza sustituye a la regla | Aplica lo escrito y abre una prueba nueva con tope propio |

El más grave es el primero, porque es el único que puede causar un daño económico serio. Todos los demás se aprenden con poco dinero si existe un tope. El penúltimo merece atención por otra razón: una cuenta publicitaria suspendida puede afectar a futuras campañas, y las posibilidades de recurso dependen de cada plataforma.

## Autoevaluación

**1. ¿Por qué no gana siempre la puja más alta?**

<details><summary>Respuesta</summary>

Porque muchas plataformas combinan la puja con la relevancia del anuncio o con la probabilidad estimada de que la persona reaccione. Un anuncio mal relacionado con la búsqueda puede mostrarse poco aunque ofrezca más. La fórmula concreta varía y no se conoce con detalle.

</details>

**2. ¿Qué diferencia hay entre puja y presupuesto?**

<details><summary>Respuesta</summary>

La puja es el máximo que ofreces por una acción, como un clic. El presupuesto es el tope de gasto de la campaña en un día o en total. Una puja baja no protege si el presupuesto no tiene límite.

</details>

**3. Si el coste por venta iguala el margen, ¿la campaña ha sido inútil?**

<details><summary>Respuesta</summary>

No necesariamente. No ha ganado dinero, pero ha podido aportar información sobre qué expresiones y textos funcionan y ha puesto ejemplares en manos de lectores. Que eso justifique repetirla depende de si tienes datos sobre su efecto posterior, no de suposiciones.

</details>

**4. ¿Por qué conviene medir las ventas antes de anunciar?**

<details><summary>Respuesta</summary>

Porque sin línea de base no puedes saber cuánto cambió. Aun con ella, la comparación no prueba causalidad: pueden intervenir la temporada, una mención en un medio o un cambio de precio.

</details>

**5. Un anuncio muy llamativo y vago obtiene muchos clics. ¿Es buena noticia?**

<details><summary>Respuesta</summary>

No, si pagas por clic y esas personas no compran. El anuncio debe atraer a quien puede querer el libro y dejar pasar a quien no. Además, la vaguedad suele ir acompañada de promesas que no se pueden sostener.

</details>

**6. ¿Para qué sirve una campaña automática si no eliges las expresiones?**

<details><summary>Respuesta</summary>

Para descubrir búsquedas y páginas que no habías pensado. Con un tope bajo, revisas cuáles trajeron clics y ventas y las trasladas a una campaña manual donde controlas el gasto.

</details>

**7. ¿Cuándo es razonable perder dinero en el primer libro de una serie?**

<details><summary>Respuesta</summary>

Cuando tienes datos propios de qué proporción de lectores compra los siguientes y la ganancia esperada de esas compras compensa la pérdida, y además puedes permitirte que no ocurra. Sin esos datos es una apuesta.

</details>

**8. ¿Qué significa que una venta esté «atribuida» a un anuncio?**

<details><summary>Respuesta</summary>

Que la plataforma, según su propia regla de plazos y acciones, la asigna a la campaña. No significa que sin el anuncio no habría ocurrido, ni que sean todas las que el anuncio provocó.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Subasta publicitaria | ad auction | Sistema automático que elige qué anuncio ocupa un espacio |
| Puja | bid | Máximo que ofreces por un clic o por impresiones |
| Presupuesto | budget | Tope de gasto de una campaña por día o total |
| Impresión | impression | Cada vez que el anuncio se muestra |
| Coste por clic | cost per click | Gasto dividido entre clics |
| Proporción de clics | click-through rate | Clics divididos entre impresiones |
| Conversión | conversion rate | Compras divididas entre visitas o clics |
| Coste por venta | cost per acquisition | Gasto dividido entre ventas atribuidas |
| Margen unitario | unit margin | Lo que te queda por ejemplar antes de publicidad |
| Segmentación | targeting | Criterio que decide quién puede ver el anuncio |
| Atribución | attribution | Regla que asigna una venta a una acción publicitaria |
| Línea de base | baseline | Comportamiento previo con el que se compara |

## Evidencia y criterio de aceptación

El artefacto es el par formado por `plan-campana-prueba.md` y `registro-campana.csv`.

Lista de verificación:

- La página de destino está revisada y sus fallos anotados.
- El margen y el coste por venta máximo aparecen calculados.
- La segmentación justifica cada grupo de expresiones o libros.
- Los dos anuncios difieren en una sola variable y sus afirmaciones se sostienen en el libro.
- La regla de parada tiene tope, plazo y umbrales sin huecos.
- El registro permite comparar gasto, resultados y línea de base.
- El uso de IA, si lo hubo, está declarado.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Aritmética | No hay margen o está mal | Margen y límite correctos | Escenarios de conversión y decisión derivada |
| Segmentación | Términos genéricos | Expresiones justificadas | Grupos separados y plan para depurarlos |
| Anuncios | Superlativos o varias variables | Una variable y texto verificable | Hipótesis explícita para la prueba |
| Parada | Ausente o vaga | Tope y umbrales | Cubre todos los resultados y prevé revisiones |
| Lectura de datos | Afirma causas sin base | Distingue atribución de efecto | Propone cómo comprobarlo |

## Límites

Esta clase enseña a diseñar una prueba pequeña, no a gestionar campañas grandes ni a manejar las funciones avanzadas de una plataforma, como audiencias similares, píxeles de seguimiento o automatizaciones de puja. Las tarifas, los formatos, los países admitidos y las políticas cambian: verifica la vigencia en la ayuda oficial el día que vayas a gastar.

No hay garantía de retorno. Un diseño correcto puede terminar en que la publicidad no es rentable para tu libro, y ese es un resultado válido.

Hay cuestiones legales. Los anuncios están sujetos a normas de publicidad y de protección del consumidor, y el seguimiento de personas mediante herramientas en tu sitio puede exigir consentimiento. Depende de la ley aplicable; no es asesoría legal. La publicidad dirigida a menores tiene restricciones adicionales que verás en Marketing de literatura infantil.

Cuida también la accesibilidad: un anuncio cuyo mensaje vive solo en una imagen con letra diminuta excluye a parte del público. Usa texto alternativo donde la plataforma lo permita. Respeta los derechos de las imágenes, tipografías y citas que incluyas: que tengas el libro no significa que puedas usar cualquier elemento de él en publicidad.

Sobre la IA: puede proponer listas de expresiones y variantes de texto, pero también inventa datos con aplomo. Todo lo que se publique pasa por tu comprobación y se declara según la plantilla del programa.

### Preguntas frecuentes

**¿Cuánto dinero hace falta para empezar?** No hay una cifra correcta. La que puedas perder sin problema. Con muy poco aprenderás menos, pero aprenderás.

**¿Debo contratar a alguien?** Puede tener sentido si el presupuesto es grande. Pide acceso propio a la cuenta, informes completos y que la regla de parada sea tuya.

**¿Y los servicios que prometen ventas?** Desconfía de cualquier promesa de resultados. Nadie controla la decisión de compra de los lectores.

## Fuentes

- Amazon Ads, guía para autores sobre anuncios de productos patrocinados. Qué respalda: cobro por clic, papel de la puja y la relevancia, tipos de segmentación y requisitos para anunciar libros (oficial, consultada el 2026-12-26).
- Kindle Direct Publishing, ayuda sobre publicidad de libros. Qué respalda: tipos de anuncio, mercados admitidos, moderación previa y diferencias entre informes (oficial, consultada el 2026-12-26).
- Meta, documentación de ayuda sobre la subasta de anuncios. Qué respalda: la combinación de puja, probabilidad de reacción y calidad (sugerida, no consultada en esta versión).
- Philip Kotler y Kevin Lane Keller, *Dirección de marketing*, Pearson. Qué respalda: fundamentos de segmentación y comunicación pagada (sugerida, no consultada en esta versión).
- Federal Trade Commission, guías sobre endosos y publicidad. Qué respalda: que la publicidad debe poder reconocerse y no engañar (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Esta clase usa lo construido en Público objetivo y posicionamiento, Sinopsis, solapas y textos de venta, Título, subtítulo y portada como marketing y Sitio web y SEO. Se completa con Medición de campañas, donde afinarás la comparación con la línea de base, y con Marketing de fondo y largo plazo, donde una publicidad modesta puede acompañar un relanzamiento.

El siguiente paso es Reseñas y prelectores (ARC). Verás por qué las opiniones de lectores reales influyen en lo que ocurre después del clic y cómo pedirlas sin comprarlas ni condicionarlas.

---

<div align="center">

**[← Clase 40.13](../../40/13/README.md) · [📘 Bloque 40](../../../partes/40-marketing-del-libro-y-comunidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 40.15 →](../../40/15/README.md)**

[⏮ Bloque 39](../../../partes/39-cadena-de-suministro-distribucion-y-ventas.md) · [Bloque 41 ⏭](../../../partes/41-historia-del-libro-y-de-la-edicion.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
