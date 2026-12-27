<div align="center">

# 📗 Clase 25.09 — Color: RGB, CMYK y Pantone

**Bloque 25 · Tipografía, diseño y producción física · clase 9 de 24**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 25.08](../../25/08/README.md) · [📘 Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 25.10 →](../../25/10/README.md)**

[⏮ Bloque 24](../../../partes/24-software-y-produccion-editorial.md) · [Bloque 26 ⏭](../../../partes/26-digital-publishing-epub-y-accesibilidad.md)

</div>

---

**Roles que más usan esta parte:** [Corrector/a ortotipográfico y de pruebas](../../../roles/corrector-ortotipografico.md) · [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Diseñador/a editorial y maquetador/a](../../../roles/disenador-editorial-maquetador.md) · [Ilustrador/a](../../../roles/ilustrador.md) · [Diseñador/a de cubiertas](../../../roles/disenador-cubiertas.md) · [Especialista en preprensa y producción gráfica](../../../roles/especialista-preprensa.md)

## Antes de empezar

En las clases anteriores aprendiste a elegir letras, a construir la página y a componer una cubierta que se entienda de un vistazo. Cuando hablaste de la cubierta ya apareció el color como herramienta de jerarquía: atrae, separa el título del fondo y sugiere un género. Faltaba una pregunta incómoda. Ese color que elegiste, ¿existe fuera de tu pantalla?

El caso conductor es el de Ramiro Ossandón, personaje inventado, que prepara la cubierta de un poemario titulado *Luz de estero*, también ficticio. El autor quiere un azul «eléctrico», el mismo que ve en su teléfono, con el título en un naranja muy vivo. La tirada es pequeña, el presupuesto es corto y la presentación tiene fecha.

Vas a producir una **tabla de un mismo color en RGB, CMYK y directo con observaciones del cambio visual**. No necesitas equipos de medición. Necesitas entender qué representa cada número, qué se puede prometer y qué solo se sabrá al ver una prueba.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar la diferencia entre mezclar luces y mezclar tintas.
2. Describir qué es una gama y por qué algunos colores de pantalla no se pueden imprimir en cuatricromía.
3. Decidir si un proyecto justifica una tinta directa.
4. Reconocer la función de un perfil de color y pedirlo correctamente a una imprenta.
5. Detectar problemas frecuentes en negros, coberturas de tinta y sobreimpresiones.
6. Registrar un color en tres sistemas sin presentar las equivalencias como exactas.
7. Comunicar a un autor, con honestidad, qué cambiará al imprimir.

## Por qué importa

El color es la parte del libro sobre la que más se discute y menos se acuerda por escrito. Alguien dice «quiero ese azul», otra persona responde «sí», y cada una está mirando algo distinto: un teléfono con el brillo al máximo, un monitor de oficina, una impresora doméstica. Cuando llegan los ejemplares, el azul es más apagado y nadie sabe quién falló.

Casi nunca falló una sola persona. Falló la suposición de que un color es una cosa fija que viaja intacta. En realidad es el resultado de una luz, una superficie y un ojo, y si cambias cualquiera de los tres cambia lo que ves. Quien edita no necesita ser especialista en gestión del color, pero sí saber dónde se produce la diferencia para anunciarla a tiempo y reducirla.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Síntesis aditiva | La pantalla suma luces | Explica los colores intensos que ves al diseñar |
| Síntesis sustractiva | La tinta absorbe parte de la luz | Explica por qué el papel apaga y oscurece |
| Gama | Cada sistema alcanza un conjunto de colores | Anticipa qué tonos cambiarán |
| Perfil | Describe cómo responde un dispositivo o condición | Permite convertir con criterio |
| Color directo | Tinta preparada aparte | Da consistencia a un tono concreto, con costo |
| Separaciones | Una plancha o canal por tinta | Revela errores que la pantalla oculta |

## La idea, paso a paso

### Qué es un color para quien imprime

Para trabajar basta una idea: el color que percibes depende de la luz que llega a tus ojos. Esa luz puede salir directamente de una fuente, como una pantalla, o rebotar en una superficie, como la cubierta de un libro. En el segundo caso hay un tercer actor, la iluminación del lugar. La misma cubierta se ve distinta bajo un tubo fluorescente, una bombilla cálida o la luz de una ventana.

De ahí salen dos consecuencias prácticas. La primera: no puedes juzgar un impreso sin decir bajo qué luz lo miraste. La industria gráfica usa cabinas de visionado con una iluminación normalizada, cercana a una luz de día llamada D50, para que dos personas en dos lugares puedan comparar. Si no tienes cabina, mira las pruebas cerca de una ventana sin sol directo y, además, bajo la luz donde se venderá o leerá el libro. La segunda: tu ojo se adapta. Después de mirar un rato una pantalla azulada, el papel te parece amarillo. Por eso conviene comparar muestras una junto a otra y no de memoria.

### RGB: mezclar luces

Las pantallas forman los colores sumando luz roja, verde y azul. De ahí las siglas **RGB**. Cada punto de la pantalla tiene las tres, y la intensidad de cada una se suele expresar en una escala de 0 a 255. Con las tres apagadas ves negro; con las tres al máximo, blanco. Se llama **síntesis aditiva** porque agregar luz aclara.

Los números RGB, por sí solos, no definen un color exacto. El valor 0, 80, 255 significa «nada de rojo, algo de verde, todo el azul que este aparato pueda dar», y cada aparato puede dar un azul distinto. Para que los números signifiquen algo hay que decir en qué **espacio de color** están escritos. El más extendido en pantallas y en la web es sRGB, definido en una norma internacional. Existen espacios más amplios, como Adobe RGB, que muchas cámaras ofrecen.

La consecuencia es directa. Si recibes una fotografía sin indicación de espacio y el programa supone uno equivocado, los colores se verán lavados o exagerados antes siquiera de pensar en la imprenta. El primer cuidado es conservar esa indicación, que viaja dentro del archivo como perfil incrustado.

Un contraejemplo frecuente: alguien copia el código hexadecimal de un color de una página web, como los que empiezan por almohadilla, y lo entrega a la imprenta como «el color oficial del libro». Ese código es otra forma de escribir tres valores RGB. No dice qué tintas usar ni en qué proporción.

### CMYK: mezclar tintas

El papel no emite luz. La tinta actúa como un filtro: absorbe una parte de la luz que la atraviesa y deja que el resto rebote en el papel. Las tres tintas primarias de imprenta son cian, magenta y amarillo. Cada una quita sobre todo uno de los componentes: el cian quita rojo, el magenta quita verde, el amarillo quita azul. Al superponerlas se absorbe cada vez más y el resultado se oscurece. Por eso se llama **síntesis sustractiva**.

En teoría, las tres juntas al máximo darían negro. En la práctica dan un marrón oscuro y turbio, además de cargar el papel de tinta. Se añade entonces una cuarta, el negro, designada con la K. Las cuatro forman la **cuatricromía**, o **CMYK**.

Los valores CMYK se expresan en porcentajes de 0 a 100. No significan «cantidad de litros», sino cuánta superficie cubre la **trama**: una rejilla de puntos tan pequeños que el ojo los funde. Un 30 de cian es una zona donde los puntos cubren alrededor del 30 por ciento. Con una lupa puedes ver esa trama en casi cualquier libro ilustrado; hazlo una vez y entenderás mucho de lo que sigue.

Aquí el papel entra en la mezcla. El blanco del CMYK es el del soporte, no hay tinta blanca en la cuatricromía ordinaria. Si el papel es crema, todos los colores se entibian. Si es absorbente, como muchos papeles sin estucar, los puntos se expanden al penetrar en las fibras y la imagen se oscurece y pierde detalle. Este aumento aparente del punto se llama **ganancia de punto**, y las imprentas lo compensan si saben con qué condiciones trabajan.

![Comparación de RGB, CMYK y color directo según de dónde sale la luz o la tinta y para qué soporte se usa cada uno](../../../assets/diagramas/clases/25-09-1.svg)

La primera figura pone los tres sistemas lado a lado. La conclusión es que no son tres «dialectos» del mismo color, sino tres procedimientos físicos distintos: uno emite, otro filtra con cuatro tintas y otro aplica una tinta ya mezclada. Deja de valer como descripción completa cuando hay más tintas, como en algunos sistemas de gama ampliada o en ciertas impresoras de inyección con varias tintas claras; el principio de filtrar la luz sigue siendo el mismo, pero los números cambian.

### La gama: lo que cada sistema no alcanza

La **gama** es el conjunto de colores que un dispositivo o proceso puede reproducir. Ningún sistema los cubre todos. Las gamas de una pantalla y de una cuatricromía se solapan mucho, pero no coinciden. Los azules intensos, los violetas, algunos verdes y los naranjas muy luminosos que una pantalla muestra con facilidad suelen quedar fuera de lo que cuatro tintas logran sobre papel. También ocurre al revés en menor medida: ciertos cianes y amarillos densos de imprenta exceden algunas pantallas.

Cuando conviertes un color que está fuera de la gama de destino, el programa tiene que sustituirlo por uno cercano que sí se pueda imprimir. No hay magia que lo evite. Tu azul eléctrico saldrá como un azul más oscuro o más apagado. El naranja vivo del título se acercará a un naranja más terroso.

La manera de hacer esa sustitución se llama **intención de conversión**. Dos aparecen a menudo. La *colorimétrica relativa* conserva los colores que ya caben y lleva los que no caben al borde de la gama; puede aplanar matices en zonas saturadas. La *perceptual* comprime el conjunto para mantener las relaciones entre tonos; puede alterar un poco colores que sí cabían. No hay una siempre mejor. En una fotografía con muchos tonos intensos conviene comparar ambas en pantalla y elegir mirando los detalles.

### Perfiles: el traductor y sus límites

Un **perfil de color**, habitualmente en el formato definido por el International Color Consortium y conocido como perfil ICC, describe cómo responde un dispositivo o una condición de impresión concreta: este monitor, este papel con esta máquina y estas tintas. Con el perfil de origen y el de destino, el programa calcula qué números CMYK producirán una apariencia cercana a la del original.

Hay perfiles de condiciones normalizadas, como los basados en los datos de caracterización de la entidad alemana Fogra para papeles estucados y sin estucar, o los que se usan en otros mercados. La norma ISO 12647 establece condiciones de control para distintos procesos, entre ellos el offset. No necesitas memorizarlos. Necesitas hacer una pregunta: «¿Con qué perfil de salida debo entregar, para este papel?». Si la imprenta responde con un nombre, úsalo. Si responde «mándalo en RGB, nosotros convertimos», anótalo, porque entonces la conversión, y su resultado, quedan en sus manos y conviene ver una prueba.

El error típico es convertir dos veces. Se pasa la imagen a un CMYK cualquiera, luego alguien la vuelve a RGB para retocarla y después se convierte otra vez con otro perfil. Cada paso por un espacio más estrecho descarta información que no vuelve. Guarda siempre el original en RGB y convierte una sola vez, al final, desde una copia.

Los perfiles tienen límites. Un monitor sin calibrar miente aunque el perfil de salida sea correcto. Una **prueba en pantalla**, que simula el papel dentro del programa, orienta sobre qué tonos cambiarán, pero sigue siendo luz emitida: no reproduce el brillo, la textura ni el reflejo del laminado.

### Colores directos

Un **color directo**, también llamado plano o *spot*, es una tinta preparada antes de imprimir, con un tono determinado, que se aplica con su propia plancha. Pantone es el nombre comercial de una empresa cuyos muestrarios son muy usados para identificar esos tonos; no es el único sistema y sus condiciones de licencia y disponibilidad son comerciales, cambian, no se consultaron para esta versión y debes revisarlas anotando la fecha.

¿Qué ganas? Consistencia: el azul sale de una tinta, no de la coincidencia de cuatro tramas. Acceso a tonos que la cuatricromía no alcanza, incluidos algunos muy intensos, metalizados o fluorescentes. Y limpieza: un texto pequeño en color directo es un solo golpe de tinta, sin el riesgo de que cuatro planchas queden desalineadas y aparezca un halo.

¿Qué pagas? Una tinta más significa, en offset, otra plancha y otro cuerpo de impresión o una pasada adicional. En tiradas cortas ese costo de preparación pesa mucho. Muchas máquinas digitales, además, no aplican tintas directas: simulan el tono con sus propias tintas o tóneres, y la palabra «Pantone» en tu archivo no garantiza nada. Hay que preguntar.

El mismo código de tinta se ve distinto según el papel. Por eso los muestrarios distinguen versiones para papel estucado y sin estucar, identificadas con letras como C y U. Elegir el color mirando la muestra estucada e imprimir sobre papel absorbente es un contraejemplo clásico de promesa mal hecha.

Los muestrarios físicos envejecen: la exposición a la luz y el uso alteran el tono. Un abanico viejo y manoseado no es una referencia fiable. Las equivalencias CMYK que muestran los programas para un color directo son aproximaciones calculadas para ciertas condiciones; cuando el directo está fuera de la gama de cuatro tintas, la «equivalencia» es solo lo más parecido posible.

![Cuatro situaciones que cruzan si el libro lleva imágenes a todo color y si exige un tono exacto, con la solución que suele convenir](../../../assets/diagramas/clases/25-09-3.svg)

La matriz resume la decisión. Lo que sostiene es que la tinta directa se justifica por una necesidad de tono, no por prestigio, y que las fotografías a todo color obligan a la cuatricromía aunque además añadas un directo. No vale sin consultar la tecnología de impresión: en digital la columna de «directo» puede no existir, y en una tirada larga de offset el costo adicional por ejemplar puede volverse pequeño.

### Negro no es un solo negro

El texto corrido se imprime normalmente solo con la tinta negra: 0, 0, 0, 100. Es nítido y no depende de que varias planchas coincidan. Un error grave y habitual es que el texto de un interior llegue a la imprenta compuesto por las cuatro tintas, porque se creó como negro RGB y se convirtió. A la vista en pantalla no se nota; en papel aparecen bordes coloreados y, en muchos servicios, el interior se cobra o se procesa como color.

En cambio, una mancha grande de solo negro puede verse gris oscuro y poco densa. Para superficies amplias, como el fondo de una cubierta, se usa a veces un **negro enriquecido**, que añade al 100 de negro ciertos porcentajes de las otras tintas. Los valores recomendados varían según imprenta y papel: pídelos. Nunca uses el negro enriquecido en letra pequeña o filetes finos.

Existe además el llamado **negro de registro**, 100 en las cuatro tintas, reservado para las marcas que sirven para alinear planchas. Usarlo en un diseño deposita un exceso de tinta que puede no secar.

### Cobertura total de tinta

Si sumas los porcentajes de las cuatro tintas en un punto obtienes la **cobertura total**. El máximo matemático es 400. Ningún papel trabaja bien con eso: la tinta tarda en secar, se transfiere al pliego de encima o satura las sombras. Cada condición de impresión fija un límite, habitualmente más alto en estucados que en papeles sin estucar. El número concreto pídeselo a la imprenta. Un perfil de salida correcto ya limita la cobertura al convertir imágenes, pero no corrige los colores que definiste a mano en el programa de diseño.

### Sobreimpresión y calado

Cuando un objeto está encima de otro, hay dos posibilidades. Lo normal es que se **cale**: en la plancha de abajo se deja un hueco para que las tintas no se mezclen. La alternativa es que **sobreimprima**: una tinta se deposita encima de la otra. El texto negro pequeño suele sobreimprimirse, para que un leve desajuste no deje una rendija blanca. En cambio, un objeto claro marcado por error como sobreimpresión puede desaparecer o cambiar de color al imprimir, aunque en tu pantalla se vea perfecto. La mayoría de los programas profesionales tiene una vista de salida o de separaciones que simula ambas cosas. Aprende a activarla.

### Del archivo al ejemplar

![Recorrido de un color desde el archivo original hasta el ejemplar impreso, con las conversiones y comprobaciones intermedias](../../../assets/diagramas/clases/25-09-2.svg)

El flujo muestra dónde puedes intervenir. La conclusión es que la conversión es una decisión con momento y responsable, no algo que «pasa solo», y que la prueba es el único paso donde alguien ve el resultado antes de gastar toda la tirada. El esquema deja de valer en impresión a una tinta, donde el problema se reduce a cómo pasan los colores a grises, y en servicios automatizados que no ofrecen prueba de color: allí tu prueba es un ejemplar de muestra, con las variaciones que ese servicio tenga de una máquina a otra.

### Cuando el interior va en negro

Muchos libros llevan cubierta en color e interior a una tinta. Las ilustraciones en color se convertirán a escala de grises, y dos colores muy distintos, un rojo y un verde de igual luminosidad, pueden volverse el mismo gris. Un gráfico que dependía del color queda mudo. La solución es editorial antes que técnica: usar diferencias de claridad, tramas, etiquetas directas o símbolos. Esto ayuda además a lectores con dificultades para distinguir colores, que son una parte real del público aunque no lo digan.

### Color y lectura

La cuatricromía no cambia lo que aprendiste sobre contraste. Un título naranja sobre azul puede vibrar en pantalla y perderse impreso si ambos se oscurecen y sus luminosidades se acercan. Antes de enamorarte de una pareja de colores, mírala en escala de grises. Si el título desaparece, depende solo del tono y conviene separar más la claridad.

### Cómo hablar del color con un autor

Buena parte del oficio aquí es de conversación. Promete procedimientos, no resultados idénticos. «Vamos a acercarnos a ese azul, te mostraré una prueba y aprobarás sobre ella» es una frase que puedes cumplir. «Saldrá igual que en tu teléfono» no lo es. Deja por escrito sobre qué objeto se aprobó el color, con fecha, y conserva ese objeto protegido de la luz. Cuando haya una reimpresión, será tu referencia, y aun así conviene advertir que pueden existir diferencias entre tiradas dentro de una tolerancia que se acuerda con la imprenta.

## Ejemplo guiado

El caso es ficticio. Ramiro escribe la primera petición del autor tal como llegó:

> «Quiero la tapa de *Luz de estero* con el azul de mi pantalla, bien encendido, y el nombre en naranja, que grite. Ah, y que no se vea opaco».

**Paso 1. Traducir el deseo a requisitos.** Ramiro pregunta qué es lo esencial: ¿el tono exacto del azul, la intensidad general o que el título se lea desde lejos? El autor responde que lo que más le importa es que la tapa «no parezca apagada» y que el título destaque. Eso cambia el problema: no hay un color corporativo que respetar, sino un efecto que lograr.

**Paso 2. Anotar el origen.** El azul del boceto está en sRGB, 0, 82, 255. El naranja, 255, 110, 0. Ramiro anota que son valores de diseño, no de imprenta.

**Paso 3. Preguntar condiciones.** La imprenta, inventada para el ejemplo, contesta que la cubierta irá en cartulina estucada a una cara, impresa en digital, con laminado, y que entreguen con un perfil concreto que le indican. No admite tintas directas en esa máquina.

**Paso 4. Simular.** Ramiro activa la prueba en pantalla con ese perfil. El azul baja de intensidad y vira un poco hacia el violeta; el naranja se apaga menos, pero pierde luminosidad. Los valores CMYK que propone el programa en su simulación son, para este ejemplo, cercanos a 90, 65, 0, 0 el azul y 0, 65, 95, 0 el naranja. No son universales: con otro perfil saldrían otros.

**Paso 5. Explorar el directo.** Busca en un muestrario un azul y un naranja cercanos al boceto. Como la máquina no los admite, la columna sirve para entender la distancia entre el deseo y lo posible, y para presupuestar una alternativa en offset que el autor descarta por costo.

**Paso 6. Rediseñar en vez de resignarse.** En lugar de perseguir el azul imposible, oscurece deliberadamente el fondo hasta un azul profundo que la máquina reproduce con seguridad y aclara el naranja. El contraste de claridad aumenta: en la vista en grises el título ahora se distingue mucho mejor. La tapa «grita» por contraste, no por saturación.

**Paso 7. Probar.** Pide un ejemplar de prueba. Lo mira junto a la ventana y bajo la luz de la librería donde será la presentación.

La tabla que entrega queda así, en versión antes y después:

| Uso | RGB del boceto | CMYK propuesto | Directo de referencia | Observación |
| --- | --- | --- | --- | --- |
| Fondo, versión 1 | 0, 82, 255 | 90, 65, 0, 0 | Azul intenso cercano | Más apagado y algo violáceo en simulación |
| Fondo, versión 2 | 20, 45, 120 | 100, 85, 25, 10 | No necesario | Estable; la prueba coincide razonablemente |
| Título, versión 1 | 255, 110, 0 | 0, 65, 95, 0 | Naranja vivo cercano | Pierde luminosidad; se confunde en grises |
| Título, versión 2 | 255, 165, 60 | 0, 40, 80, 0 | No necesario | Buen contraste con el fondo oscuro |

Y la nota al autor:

> «El azul de tu pantalla no se puede imprimir con este sistema. Te propongo un azul más profundo y un naranja más claro. En la prueba el título se lee desde tres pasos. Si quieres el tono original, hay que pasar a otra tecnología con una tinta aparte, y te doy ese presupuesto por separado. Aprobamos sobre el ejemplar de prueba, no sobre la pantalla».

Observa que Ramiro no culpa a la imprenta ni esconde el cambio. Explica la causa, ofrece una solución, pone precio a la alternativa y fija el objeto de aprobación.

### Segundo caso: el logotipo de la asociación

También inventado. Una asociación de vecinos publica un folleto y exige su verde institucional. El manual de identidad entrega un color directo y «su equivalente» en CMYK. Al imprimir en digital, el equivalente sale amarillento. Ramiro no discute el manual: imprime una tira con cinco variaciones del verde, cambiando en pasos pequeños el amarillo y el cian, sobre el papel definitivo. La asociación elige una mirando la tira, y se anota: «verde para este papel y esta máquina», con fecha. La equivalencia oficial era un punto de partida, no una verdad.

## Práctica

**Materiales.** Un programa de diseño o de imagen que permita ver valores RGB y CMYK y simular un perfil; si no dispones de uno de pago, hay alternativas libres con funciones parciales, y debes comprobar cuáles ofrece la que uses. Una impresora cualquiera. Un libro o revista a color, una lupa y, si consigues uno prestado, un muestrario de tintas.

**Tiempo estimado.** Unas dos horas.

**Paso 1 (15 minutos).** Mira con lupa tres zonas de un impreso a color: un tono de piel, un azul del cielo y un negro grande. Anota qué puntos ves y de qué colores.

**Paso 2 (20 minutos).** Elige tres colores para una cubierta ficticia tuya: uno muy saturado, uno medio y uno oscuro. Anota sus valores RGB y el espacio en que están.

**Paso 3 (25 minutos).** Simula la salida con dos perfiles distintos, uno para estucado y otro para sin estucar. Registra los valores CMYK resultantes y describe con palabras el cambio: más oscuro, menos vivo, vira hacia otro tono.

**Paso 4 (20 minutos).** Si tienes muestrario, busca el directo más cercano a cada color. Si no, escribe en la columna «pendiente de muestrario» y explica qué preguntarías. No copies un código de una web y lo des por bueno.

**Paso 5 (20 minutos).** Imprime los tres colores y míralos bajo dos iluminaciones. Recuerda que tu impresora doméstica no representa la imprenta; sirve solo para entrenar la observación.

**Paso 6 (20 minutos).** Redacta una nota de cinco líneas para un autor imaginario explicando qué cambiará y cómo se aprobará.

**Entregables.** `color-tres-sistemas`, una tabla con columnas de uso, RGB con espacio declarado, CMYK con perfil declarado, directo o pendiente, observación y condición de luz; y `nota-al-autor`.

## Ejercicios

**Ejercicio 1. Aditiva o sustractiva.** Explica qué pasa al combinar rojo y verde en una pantalla y al superponer magenta y amarillo en papel. *Criterio de aceptación:* nombras el resultado y el mecanismo de cada caso. *Solución comentada:* en pantalla, rojo y verde suman luz y se percibe amarillo; en papel, magenta quita verde y amarillo quita azul, queda sobre todo rojo.

**Ejercicio 2. Cobertura.** Calcula la cobertura total de 70, 60, 60, 100 y de 40, 30, 30, 100, y di qué preguntarías antes de usar cualquiera como fondo. *Criterio:* sumas correctas y una pregunta sobre el límite de esa condición de impresión. *Solución:* 290 y 200; el límite lo fija la imprenta según papel y proceso.

**Ejercicio 3. El gris traidor.** Convierte a grises un gráfico de tres líneas diferenciadas solo por color. *Criterio:* rediseñas para que se distinga sin color, con al menos dos recursos. *Pista:* trazo continuo, discontinuo y etiquetas junto a cada línea.

**Ejercicio 4. Encuentra el riesgo.** Un archivo tiene texto de 8 puntos en cuatro tintas, un fondo en negro de registro y un logotipo blanco marcado como sobreimpresión. *Criterio:* identificas el efecto probable de cada error y su corrección. *Pista:* ¿qué tinta blanca hay en cuatricromía?

**Ejercicio 5. ¿Directo o no?** Un cuaderno sin fotografías lleva dos colores de marca y una tirada larga en offset. Argumenta si usarías dos directas. *Criterio:* consideras costo de preparación, consistencia, tirada y alternativa en cuatricromía, y señalas qué dato de cotización falta.

**Ejercicio 6. Reimpresión.** Seis meses después, la segunda tirada se ve algo distinta. Redacta las preguntas que harías antes de reclamar. *Criterio:* preguntas por referencia aprobada, papel, máquina, perfil, archivo usado, luz de comparación y tolerancia pactada.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Colores apagados respecto de la pantalla | Tonos fuera de la gama de impresión | Simular con el perfil de destino y avisar antes |
| Texto del interior con halos de color | Negro compuesto por cuatro tintas | Definirlo solo en el canal negro y revisar separaciones |
| Fondo negro grisáceo | Solo tinta negra en una mancha grande | Usar el negro enriquecido que indique la imprenta |
| Pliegos manchados | Cobertura total excesiva | Respetar el límite del proceso |
| Un elemento desaparece | Sobreimpresión activada en un objeto claro | Revisar en vista de salida y quitarla |
| Imagen sin detalle en sombras | Conversión repetida o papel absorbente no previsto | Partir del original RGB y usar el perfil correcto |
| El directo sale distinto | Muestrario de otro papel o máquina que lo simula | Confirmar tecnología y aprobar en el soporte real |

El error más costoso es aprobar un color en pantalla. No porque las pantallas sean malas, sino porque muestran otra cosa. El segundo es tratar las equivalencias entre sistemas como si fueran una tabla de conversión de unidades. Convertir metros a centímetros no pierde nada; convertir un color entre sistemas sí puede perder.

## Autoevaluación

**1. ¿Por qué RGB aclara al sumar y CMYK oscurece?**

<details><summary>Respuesta</summary>

Porque en RGB cada canal añade luz emitida, mientras que en CMYK cada tinta absorbe parte de la luz que rebota en el papel. Más tinta significa menos luz de vuelta.

</details>

**2. ¿Qué significa que un color está fuera de gama?**

<details><summary>Respuesta</summary>

Que el proceso de destino no puede reproducirlo y habrá que sustituirlo por uno cercano. La apariencia cambiará.

</details>

**3. ¿Basta escribir 0, 80, 255 para definir un color?**

<details><summary>Respuesta</summary>

No. Hay que indicar el espacio de color, y aun así el aparato que lo muestre debe estar en condiciones de representarlo.

</details>

**4. ¿Qué preguntas a la imprenta antes de convertir?**

<details><summary>Respuesta</summary>

El perfil de salida para ese papel y proceso, el límite de cobertura, los valores de negro enriquecido y si admite tintas directas.

</details>

**5. ¿Cuándo tiene sentido una tinta directa?**

<details><summary>Respuesta</summary>

Cuando un tono concreto debe ser consistente o no se alcanza con cuatro tintas, la tecnología lo permite y el costo de preparación se justifica para la tirada.

</details>

**6. ¿Por qué el texto corrido va solo en negro?**

<details><summary>Respuesta</summary>

Porque una sola plancha da bordes nítidos, sin riesgo de desajuste entre tintas, y no convierte un interior de una tinta en uno de color.

</details>

**7. ¿Qué valor tiene la simulación en pantalla?**

<details><summary>Respuesta</summary>

Orienta sobre qué tonos cambiarán si el monitor está razonablemente ajustado. No reproduce papel, brillo ni acabado y no sustituye la prueba física.

</details>

**8. ¿Qué escribes al aprobar un color?**

<details><summary>Respuesta</summary>

Sobre qué objeto se aprobó, en qué papel y proceso, con qué archivo, quién y cuándo, y bajo qué luz se comparó.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Síntesis aditiva | Additive mixing | Formación de colores sumando luces |
| Síntesis sustractiva | Subtractive mixing | Formación de colores restando luz con filtros o tintas |
| Cuatricromía | Process color | Impresión con cian, magenta, amarillo y negro |
| Gama | Gamut | Conjunto de colores que un sistema puede reproducir |
| Perfil de color | ICC profile | Descripción de la respuesta de un dispositivo o condición |
| Color directo | Spot color | Tinta preparada aparte, impresa con su propia plancha |
| Trama | Halftone screen | Patrón de puntos que simula tonos intermedios |
| Ganancia de punto | Dot gain | Aumento aparente del punto al imprimir |
| Negro enriquecido | Rich black | Negro reforzado con otras tintas para manchas grandes |
| Cobertura total | Total area coverage | Suma de porcentajes de tinta en un punto |
| Sobreimpresión | Overprint | Impresión de una tinta encima de otra sin calar |
| Separaciones | Separations | Imágenes de cada tinta por separado |

## Evidencia y criterio de aceptación

El artefacto es una **tabla de un mismo color en RGB, CMYK y directo con observaciones del cambio visual**, referida al menos a tres colores.

Lista de verificación:

- El espacio RGB está declarado.
- El perfil o condición usado para CMYK está declarado.
- La columna de directo indica referencia y tipo de papel, o explica por qué falta.
- Cada fila describe el cambio observado con palabras.
- Se indica si la observación es en pantalla, en impresora doméstica o en prueba de imprenta.
- No se presenta ninguna equivalencia como exacta.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Números sin espacio ni perfil y equivalencias presentadas como idénticas |
| Suficiente | Tres sistemas registrados con condiciones declaradas y cambios descritos |
| Sólido | Además, propone rediseño cuando hace falta, revisa separaciones y redacta la nota de aprobación |

## Límites

Esta clase no te convierte en especialista en gestión del color. No explica colorimetría, medición con espectrofotómetro, calibración de monitores ni control de máquina. Las diferencias entre colores se cuantifican con fórmulas como las de la familia Delta E; si una imprenta te habla de tolerancias en esos términos, pide que te las traduzcan a muestras que puedas ver.

Las condiciones normalizadas y los perfiles habituales varían entre regiones y se actualizan. Los muestrarios, las licencias y los servicios que aceptan tintas directas dependen de políticas comerciales que cambian; no se consultaron para esta versión, así que revísalas y anota la fecha de consulta antes de depender de ellas.

Si una herramienta de inteligencia artificial te sugiere «el equivalente Pantone» de un color, no lo des por válido: puede inventar códigos o mezclar ediciones de muestrarios. Compruébalo en una fuente del fabricante o en el muestrario físico y declara el uso.

Sobre accesibilidad, no transmitas información solo mediante color. Sobre derechos, un color de identidad puede estar asociado a una marca; usar signos distintivos ajenos tiene límites que dependen de la ley aplicable, y esto no es asesoría legal.

### Preguntas frecuentes

**¿Diseño desde el principio en CMYK?** Depende del proyecto. Para una cubierta de tipografía y planos, puede evitarte sorpresas. Para fotografías, suele convenir conservar el original en RGB, simular la salida y convertir al final.

**¿Y el libro digital?** Las pantallas trabajan en RGB. Si usaste una cubierta convertida a CMYK para la versión electrónica, puede verse apagada o mal interpretada. Exporta cada destino desde el original.

**¿La impresora de casa sirve como prueba?** No para aprobar. Tiene otras tintas, otro papel y su propio tratamiento del color.

**¿Qué hago si la imprenta no quiere dar un perfil?** Pregunta qué condición normalizada usan de referencia y pide un ejemplar o pliego de muestra. Si tampoco es posible, déjalo por escrito como riesgo asumido.

## Fuentes

- International Color Consortium, especificación de perfiles ICC. Qué respalda: estructura y función de los perfiles de color (oficial; verificada: https://www.color.org/icc_specs2/; consultada el 2026-12-25).
- IEC 61966-2-1, espacio de color sRGB. Qué respalda: definición del espacio RGB de uso común (oficial; ficha confirmada: https://webstore.iec.ch/en/publication/6169; consultada el 2026-12-25; contenido no consultado; el resumen de la ficha respalda la definición).
- ISO 12647, control de procesos de impresión gráfica, con su parte para offset. Qué respalda: condiciones normalizadas de reproducción (oficial; ficha confirmada: https://committee.iso.org/standard/57816.html , https://committee.iso.org/standard/57833.html; consultada el 2026-12-25; contenido no consultado; las fichas respaldan la atribución general).
- ISO 3664, condiciones de visualización en tecnología gráfica y fotografía. Qué respalda: iluminación para comparar pruebas e impresos (oficial; ficha confirmada: https://committee.iso.org/standard/43234.html; consultada el 2026-12-25; contenido no consultado; las fichas respaldan la atribución general; la edición de 2009 está retirada, sustituida por ISO 3664:2025; la referencia a la luz D50 consta en https://www.eci.org/doku.php?id=en:colorstandards_offset).
- Fogra, datos de caracterización para condiciones de impresión. Qué respalda: existencia de referencias para perfiles (ficha confirmada: https://eci.org/ , https://fogra.org/; consultada el 2026-12-25; contenido no consultado; la ECI distribuye perfiles basados en datos de caracterización Fogra).
- Bruce Fraser, Chris Murphy y Fred Bunting, *Real World Color Management*, Peachpit Press. Qué respalda: conversión, perfiles e intenciones (ficha confirmada: https://lccn.loc.gov/2004559374; consultada el 2026-12-25; contenido no consultado).

## Conexiones y siguiente paso

Esta clase continúa lo trabajado en Cubierta: composición, color y lectura, donde el color era una decisión de diseño, y añade las condiciones materiales que la hacen posible. Se conecta hacia delante con Pruebas de color y pruebas de máquina, donde aprenderás a aprobar formalmente, y con Acabados: laminado, barniz, estampado, porque un laminado altera cómo se percibe el tono.

El color vive casi siempre dentro de imágenes y dentro de un archivo que hay que entregar. En Resolución, formatos de imagen y PDF/X verás cuántos píxeles hacen falta, qué formato conserva qué y cómo empaquetar todo para que la imprenta reciba lo que creíste enviar.

---

<div align="center">

**[← Clase 25.08](../../25/08/README.md) · [📘 Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 25.10 →](../../25/10/README.md)**

[⏮ Bloque 24](../../../partes/24-software-y-produccion-editorial.md) · [Bloque 26 ⏭](../../../partes/26-digital-publishing-epub-y-accesibilidad.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
