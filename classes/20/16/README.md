<div align="center">

# 📗 Clase 20.16 — Pruebas de color y ploteado

**Bloque 20 · Construcción integral de un libro · clase 16 de 23**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 20.15](../../20/15/README.md) · [📘 Bloque 20](../../../partes/20-construccion-integral-de-un-libro.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 20.17 →](../../20/17/README.md)**

[⏮ Bloque 19](../../../partes/19-correccion-y-edicion-profesional.md) · [Bloque 21 ⏭](../../../partes/21-editorial-tradicional-y-cargos.md)

</div>

---

**Roles que más usan esta parte:** [Autor/a independiente (autopublicado)](../../../roles/autor-independiente.md) · [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Jefe/a de proyectos editoriales](../../../roles/jefe-proyectos-editoriales.md) · [Diseñador/a editorial y maquetador/a](../../../roles/disenador-editorial-maquetador.md) · [Ilustrador/a](../../../roles/ilustrador.md) · [Diseñador/a de cubiertas](../../../roles/disenador-cubiertas.md)

## Antes de empezar

Has aprobado una cubierta mirándola en una pantalla. Todavía no sabes cómo se verá en papel. Esta clase trata de esa distancia: por qué existe, qué herramientas permiten anticiparla y cómo decidir si la diferencia es aceptable.

El caso conductor es inventado. Marta Ortiz publica un libro de relatos con una cubierta dominada por un azul eléctrico, intenso y luminoso, con el título en naranja vivo. En su monitor es espléndida. La imprenta entrega cien ejemplares y el azul es un tono apagado, tirando a morado, y el naranja parece ladrillo. Nadie se equivocó al imprimir: el archivo pedía colores que las tintas sobre ese papel no podían producir, y nadie lo miró antes.

Vas a producir `informe-prueba-color.md`, un informe que registre qué se probó, en qué condiciones, qué diferencias se observaron y qué decisión se tomó.

No necesitas equipo profesional para aprender el razonamiento. Para evaluar color con rigor sí hacen falta pruebas y condiciones controladas que normalmente ofrece una imprenta o un servicio de preimpresión.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar por qué un color de pantalla puede no reproducirse en papel.
2. Distinguir RGB, CMYK, tintas directas, perfil de color y condición de impresión.
3. Elegir qué tipo de prueba responde a cada duda.
4. Revisar un ploteado o prueba de imposición buscando fallos de paginación, corte y contenido.
5. Evaluar una prueba de color con un método y unas condiciones que hagan comparable el juicio.
6. Redactar una observación que la imprenta pueda ejecutar y una decisión con su motivo.

## Por qué importa

Una tirada no se deshace. Cuando descubres el problema con los ejemplares en la mano, las opciones son aceptarlo, reimprimir pagando o discutir de quién es la responsabilidad. Las tres son peores que dedicar unos días y algo de dinero a probar antes.

La discusión sobre responsabilidad suele girar en torno a una pregunta: ¿había una referencia aprobada? Si la había, se compara. Si no, cada parte recuerda lo que vio en su pantalla, y dos pantallas no muestran lo mismo.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| RGB y CMYK | Sumar luz frente a restarla con tintas | Explica colores irreproducibles |
| Perfil de color | Describe cómo se comporta un dispositivo o proceso | Permite convertir y simular con criterio |
| Papel | Absorbe, difunde y tiñe | Cambia contraste y saturación |
| Prueba de color | Simula una condición de impresión | Sirve de referencia acordada |
| Ploteado | Reproduce la disposición de páginas | Detecta errores de montaje y contenido |
| Decisión escrita | Fija qué se aprobó | Evita disputas y repeticiones |

## La idea, paso a paso

### Dos maneras de hacer color

Una pantalla emite luz. Cada punto combina rojo, verde y azul; con los tres al máximo ves blanco y con los tres apagados, negro. Es la síntesis **aditiva**, que se abrevia **RGB**.

El papel no emite nada: refleja la luz que recibe. Las tintas funcionan como filtros que absorben parte de ella. En la impresión de cuatro colores se usan cian, magenta, amarillo y negro, **CMYK**, en tramas de puntos diminutos que el ojo mezcla. Es una síntesis **sustractiva**. El blanco es el del papel; donde no hay tinta, se ve el soporte con su tono, que puede ser crema, azulado o grisáceo.

De aquí se deduce lo que le pasó a Marta. Una pantalla puede producir un azul muy saturado encendiendo casi solo el canal azul con intensidad. Las tintas, que solo restan luz a lo que el papel refleja, no alcanzan esa luminosidad.

![Comparación entre el color en pantalla, formado sumando luz roja, verde y azul, y el color impreso, formado por tintas que restan luz sobre un papel](../../../assets/diagramas/clases/20-16-1.svg)

La comparación explica la causa, no la magnitud. Cuánto cambia un color concreto depende de las tintas, el papel, la máquina y la conversión. Deja de describir bien la situación en procesos con más tintas o con pantallas de tinta electrónica, que funcionan de otro modo.

### Los números de un color

En un programa de diseño, un color se escribe con cifras. En RGB son tres valores, a menudo de 0 a 255; en CMYK, cuatro porcentajes de tinta. Conviene entender que esas cifras no describen un color por sí mismas: describen una instrucción para un dispositivo. El mismo 100 por ciento de cian produce tonos distintos con tintas y papeles distintos, y el mismo trío RGB se ve diferente en dos monitores sin ajustar.

Por eso no basta con dictar valores por correo y esperar coincidencia. Un color queda definido con sus cifras más el espacio o perfil al que pertenecen. También existen sistemas de medida independientes del dispositivo, como CIELAB, que describe un color por su luminosidad y dos ejes cromáticos. Con instrumentos, las imprentas miden así y calculan diferencias. No necesitas manejarlos, pero sí saber que «igual» en preimpresión se refiere a una diferencia dentro de una tolerancia acordada, no a una identidad absoluta.

### La gama

El conjunto de colores que un dispositivo puede reproducir se llama **gama**. La gama de un buen monitor y la de una impresión sobre papel no coinciden: hay colores que la pantalla muestra y la tinta no, y algunos, menos, al revés. Los que quedan fuera se dicen **fuera de gama**.

Cuando se convierte un archivo, esos colores se sustituyen por otros reproducibles cercanos. La sustitución puede hacerse de varias maneras, llamadas **propósitos de conversión** o intenciones de representación. Dos comunes son la conversión perceptiva, que comprime toda la gama para conservar las relaciones entre tonos, y la colorimétrica relativa, que respeta los colores que caben y recorta los que no. Cuál conviene depende de la imagen; los programas permiten simular ambas.

Los que suelen dar problemas son los azules intensos, los verdes muy vivos, los naranjas y los rosas fluorescentes. Los tonos tierra, apagados, se reproducen con más fidelidad. Es una razón práctica para probar pronto cualquier color que sea parte de la identidad del libro.

### Cómo detectar el problema antes

No hace falta esperar a la imprenta para sospechar. Tres señales en tu diseño anuncian riesgo: colores que «vibran» o parecen encendidos; degradados amplios de un solo tono, donde la conversión puede producir escalones visibles; y diferencias muy finas de las que depende la lectura, como un título azul oscuro sobre negro o un gris claro sobre crema.

El primer caso se revisa con el aviso de gama. El segundo, simulando y ampliando. El tercero, convirtiendo a grises y aumentando la distancia de observación. En las tres situaciones la solución más segura suele estar en el diseño y no en la conversión: elegir colores que el proceso puede dar y separar más los valores claros de los oscuros. Cuanto antes lo hagas, menos cuesta, porque una paleta se cambia en una tarde y una cubierta impresa no.

Guarda la paleta definitiva con sus valores, el perfil y el papel en tus notas de producción. Si el libro forma parte de una colección, el siguiente volumen empezará desde una base comprobada y no desde el recuerdo de cómo se veía.

### Perfiles y condiciones de impresión

Un **perfil de color**, habitualmente en formato ICC, es un archivo que describe cómo un dispositivo o un proceso produce los colores. Con el perfil de origen y el de destino, el programa puede convertir de uno a otro.

No existe «el CMYK». La mezcla necesaria para un mismo color cambia según se imprima en papel estucado o sin estucar, en prensa offset o en impresión digital. Cada combinación es una **condición de impresión** y puede tener un perfil. En Europa son conocidos los perfiles derivados de los datos de caracterización de la organización FOGRA para offset; en otras regiones se usan otras referencias. Lo que importa para ti es preguntar a la imprenta qué perfil pide para tu papel y no elegirlo por costumbre.

Convertir dos veces, o convertir a un perfil que no corresponde, degrada el resultado. Conserva siempre el original en RGB o en su estado de partida y genera desde él la versión para cada destino.

### El papel cambia el resultado

El mismo archivo impreso en dos papeles parece dos cubiertas. El papel **estucado**, con una capa que cierra la superficie, mantiene la tinta arriba y da colores más vivos y detalle. El **sin estuco**, como el de muchos interiores, la absorbe: el punto de la trama se expande, fenómeno llamado **ganancia de punto**, las sombras se cierran y la saturación baja. Un papel crema desplaza todos los tonos claros.

En las cubiertas interviene además el **laminado**, que puede intensificar o suavizar. Una prueba sin laminado no muestra ese efecto; si es decisivo, pide muestra con el acabado.

### Negros, cobertura y tintas directas

Un negro hecho solo con tinta negra puede verse grisáceo en una superficie grande. Para darle profundidad se añade algo de las otras tintas, lo que se llama negro enriquecido. En cambio, el texto pequeño debe ir solo en negro: si usa cuatro tintas, cualquier mínimo desajuste entre ellas lo emborrona.

La suma de los porcentajes de las cuatro tintas en un punto es la **cobertura total**. Demasiada tinta tarda en secar, mancha y pierde detalle. Cada condición de impresión tiene un máximo recomendado; pide la cifra a tu imprenta.

Una **tinta directa** es una tinta preparada de un color concreto, que se imprime por separado. Permite tonos fuera del alcance de CMYK y mayor constancia, con coste adicional. Las guías de muestras, como las de Pantone, sirven de referencia; fíjate en que la muestra corresponda al tipo de papel, y en que una guía envejece y sus colores se alteran.

### La pantalla no es una referencia

Cada monitor muestra los colores a su manera según su calidad, sus ajustes, la luz de la sala y el paso del tiempo. Calibrar y perfilar el monitor con un instrumento reduce la variación. Aun así, seguirá siendo luz emitida.

La **simulación en pantalla** o prueba digital en monitor aplica el perfil de destino para mostrar aproximadamente cómo quedará, incluso con el tono del papel. Es muy útil para detectar colores fuera de gama y decidir antes de gastar. No es una referencia contractual si el monitor no está controlado.

### Tipos de prueba

La **impresión casera** sirve para comprobar tamaños, lomo, márgenes y erratas. No sirve para juzgar color: usa otras tintas, otro papel y su propia conversión.

La **prueba de color** profesional se produce en un sistema calibrado que simula una condición de impresión determinada. Cuando cumple una especificación reconocida y se acuerda como referencia, suele llamarse prueba de contrato; la norma ISO 12647-7 trata los requisitos de las pruebas digitales. Pide que indique qué condición simula. Simula color, no necesariamente la textura del papel final ni el acabado.

El **ploteado** es, en el uso habitual de las imprentas, una prueba de la disposición: las páginas impresas en plóter en el orden y la posición que tendrán en el pliego, a veces dobladas y cortadas como el libro. También recibe nombres tradicionales como ferro o azul. Sirve para revisar que estén todas, en orden y bien colocadas. Su color no suele ser fiable; pregunta qué garantiza.

La **muestra física** o ejemplar de prueba es un libro producido en el sistema real o en uno equivalente. En impresión digital o bajo demanda suele ser posible y accesible. Muestra color, papel, peso, apertura y lomo juntos.

![Cuatro tipos de prueba, en pantalla, casera, de contrato y ploteado o muestra física, y lo que cada una permite verificar y lo que no](../../../assets/diagramas/clases/20-16-2.svg)

La matriz empareja cada prueba con una pregunta. Su utilidad es evitar pedir una para responder lo que solo otra puede. Los nombres varían entre talleres y países, así que describe lo que necesitas comprobar además de nombrarlo. Deja de valer cuando un servicio ofrece una sola opción; entonces anota qué queda sin verificar.

### Imposición y pliegos

Para entender el ploteado ayuda saber cómo se imprime un libro. En muchos procesos, las páginas no se imprimen de una en una sino varias en una hoja grande, que luego se dobla y se corta. La disposición de las páginas en esa hoja se llama **imposición**: en la hoja plana, la página 1 puede estar junto a la 16 y cabeza abajo respecto de otra, y solo al doblar quedan en orden.

El conjunto doblado es un **pliego** o cuadernillo, con un número de páginas habitual como 8, 16 o 32. De ahí que convenga que el total del libro sea múltiplo de la cifra que indique la imprenta. Si tu libro tiene 162 páginas y el taller trabaja en pliegos de 16, habrá que sumar blancas hasta 176 o ajustar el contenido hasta 160, o preguntar por medios pliegos.

En un libro grapado o cosido a caballete aparece además el **desplazamiento**: las páginas interiores sobresalen algo más que las exteriores y, al cortar, pierden margen. Con muchas hojas el efecto es visible y la imprenta lo compensa. Si tu diseño tiene marcos cercanos al borde, ese es el motivo por el que se descentran; aleja los marcos del corte o prescinde de ellos.

### Cómo se revisa un ploteado

El ploteado llega al final, cuando todos están cansados del libro. Tiene un método propio: no es momento de reescribir, sino de comprobar que la producción reproduce lo aprobado.

Recorre en pasadas separadas. **Primera:** paginación completa, sin páginas repetidas ni ausentes, capítulos empezando donde deben. **Segunda:** cortes y márgenes, que nada se acerque al borde ni se pierda en el lomo. **Tercera:** elementos repetidos, folios y titulillos. **Cuarta:** imágenes, que sea cada una la correcta, con su pie y sin voltear. **Quinta:** primeras páginas, página de derechos, identificadores y créditos. **Sexta:** comparación al azar de líneas de inicio y fin de página con el PDF aprobado, para detectar que no se haya recompuesto el texto por una fuente sustituida.

Si aparece una errata, decide con criterio: corregirla en esta fase puede costar y retrasar, y cada cambio puede introducir otro. Las erratas graves, en datos legales, nombres o sentido, se corrigen. Después de cualquier corrección, pide un nuevo archivo y revisa la zona afectada y las páginas vecinas.

### Cómo se evalúa el color

El color se percibe según la luz. La misma prueba se ve cálida bajo una bombilla y fría junto a una ventana nublada. En artes gráficas se usan cabinas con iluminación normalizada, ligada a la norma ISO 3664 y a un iluminante de referencia llamado D50. Si no tienes cabina, evalúa al menos siempre en el mismo lugar, con luz abundante y neutra, sobre un fondo gris o blanco, sin colores fuertes alrededor, y anótalo.

Compara siempre contra algo acordado: la prueba firmada, una muestra de color, un libro anterior de la colección. La memoria del color es mala. Mira primero el conjunto y luego zonas críticas: tonos de piel, grises que deben ser neutros, el color identitario, las sombras con detalle y los textos sobre fondos.

Ten presente la diversidad de visión: algunas personas distinguen peor ciertos pares de colores, y conviene que al menos dos personas miren, sin que la evaluación dependa de una sola percepción.

### Escribir observaciones y decidir

«El azul está mal» no permite actuar. Escribe: «En la cubierta, el fondo se ve más violáceo y oscuro que en la referencia firmada; el título pierde contraste». La imprenta sabrá si puede ajustar, y cómo.

Hay tres decisiones posibles. **Aprobar**, con fecha y firma sobre la prueba. **Corregir y volver a probar**, indicando qué se cambia y quién lo hace. **Aceptar la diferencia**, sabiendo por qué: cambiar el color costaría más de lo que aporta. La tercera es legítima cuando se toma a la vista de una prueba; no lo es cuando se descubre después.

![Secuencia de cinco pasos: acordar la condición de impresión, convertir y simular, pedir la prueba, evaluarla con luz adecuada y decidir por escrito](../../../assets/diagramas/clases/20-16-3.svg)

El flujo pone el acuerdo de la condición al comienzo, porque convertir o probar sin saber dónde se imprimirá produce información de poco valor. No garantiza coincidencia exacta: toda impresión tiene una variación tolerada dentro de la tirada y entre tiradas. Pregunta cuál es la tolerancia del taller.

### Quién responde de qué

Las condiciones de la imprenta suelen establecer que, una vez aprobada la prueba, los defectos que ya estaban en ella son responsabilidad de quien firmó, y que las diferencias de la tirada respecto de la prueba, fuera de tolerancia, se reclaman al taller. La redacción concreta y sus efectos dependen del acuerdo y de la ley aplicable; no es asesoría legal. Léela antes de firmar.

Pregunta también el plazo para reclamar, qué muestra debes conservar y si hay un margen de ejemplares de más o de menos respecto de lo pedido, práctica habitual en algunos talleres. Al recibir los libros, abre varias cajas, no solo la de arriba, y compara ejemplares con la referencia bajo la misma luz. Anota cuántos revisaste y qué viste. Si hay un defecto, fotografíalo como apoyo, sabiendo que la fotografía no reproduce el color con fidelidad y que la evidencia es el ejemplar.

### Impresión bajo demanda y variación

En la impresión bajo demanda cada ejemplar puede salir de una máquina distinta, en plantas distintas. No suele haber pruebas de contrato ni ajustes a medida. Conviene diseñar con margen: colores que soporten variación, contraste suficiente sin depender de matices finos, textos lejos del corte y del pliegue. Pide ejemplar de prueba, y si es posible más de uno. Verifica las especificaciones vigentes de la plataforma.

### Interior en blanco y negro

También hay que probar el gris. Las fotografías se oscurecen en papel poroso, los fondos suaves pueden desaparecer o empastarse y los filetes finos se rompen. Imprime una muestra con las imágenes más delicadas, la más oscura y la más clara, antes de dar por buena la conversión de las demás.

### Planificar las pruebas en el calendario

Las pruebas consumen días: preparar el archivo, producirlas, enviarlas, evaluarlas, corregir y a veces repetir. Si el calendario no los contempla, el primer retraso se resuelve saltando la prueba. Reserva desde el principio un tramo para ella y supón al menos una repetición.

Ordena además las dudas por fecha. El color identitario se prueba pronto, incluso con un fragmento de la cubierta, cuando todavía se puede cambiar de paleta. El papel se decide con muestras antes de maquetar, porque afecta al lomo y a las imágenes. El ploteado llega al final, con el texto cerrado. Probar todo al final concentra las sorpresas en el momento en que no queda margen.

Cuando el presupuesto es muy pequeño, prioriza: un ejemplar de prueba del sistema real suele responder más preguntas que varias simulaciones. Y si decides no hacer ninguna prueba, escríbelo como un riesgo asumido, con quién lo asumió, en lugar de dejar que parezca que se comprobó.

## Ejemplo guiado

Retomemos el caso ficticio de Marta, ahora antes de imprimir la segunda edición.

### Paso 1: acordar la condición

Pregunta a la imprenta. Cubierta en cartulina estucada con laminado mate, interior en papel crema sin estuco. La imprenta indica el perfil que quiere para la cubierta y el máximo de cobertura. Marta anota la respuesta y la fecha.

### Paso 2: simular

Activa en su programa la simulación con ese perfil y el aviso de colores fuera de gama. El azul y el naranja quedan marcados. En la simulación, el azul se vuelve violáceo.

### Paso 3: decidir un color posible

En lugar de dejar que la conversión decida, prueba tres azules que caben en la gama. Elige uno más profundo y menos eléctrico, y sube la luminosidad del naranja para conservar el contraste. Vuelve a revisar en grises y en miniatura.

### Paso 4: pedir la prueba

Solicita una prueba de color de la cubierta y una muestra del laminado mate. Para el interior, un ploteado.

### Paso 5: evaluar

Recibe la prueba. La mira junto a la ventana, a la misma hora, con su editora. El azul coincide con la intención. El laminado mate lo apaga un poco; lo consideran aceptable. El texto de contracubierta, en blanco fino sobre azul, se ve débil: cambian a un peso mayor y piden repetir solo esa comprobación.

### Paso 6: revisar el ploteado

Encuentra que la página 57 está en blanco donde debía haber una ilustración y que un folio aparece en una página vacía. Corrigen, reciben nuevas páginas y comprueban las dos caras de esas hojas.

### El informe

| Elemento | Observado | Decisión |
| --- | --- | --- |
| Fondo de cubierta | Coincide con la referencia; algo apagado con mate | Aprobado |
| Texto de contracubierta | Trazo débil | Cambiar peso y volver a probar |
| Página 57 | Falta ilustración | Corregir archivo |
| Folio en blanca | Sobra | Aplicar maestra en blanco |

Anota además: condición simulada, fecha, luz utilizada, personas presentes y nombres de los archivos aprobados.

### Antes y después

Antes, la decisión se tomó en un monitor y la sorpresa llegó con las cajas. Después, el color se eligió dentro de lo posible, hay una referencia firmada y los dos errores de montaje se corrigieron cuando costaban minutos. El azul final no es el que Marta imaginó primero: es el mejor que el proceso podía darle, y lo sabe.

### Segundo caso: un interior con fotografías

Bruno Duarte, también inventado, prepara un libro de oficios con retratos en blanco y negro. En pantalla tienen un detalle delicado en las ropas oscuras. Imprime una muestra en el papel previsto y las chaquetas son manchas uniformes. Aclara los medios tonos en copias de trabajo, repite la muestra con tres imágenes representativas y aplica el ajuste al resto solo cuando las tres funcionan. No toca los originales y apunta los valores usados. Con el ajuste aceptado, pide un ejemplar de prueba antes de autorizar la tirada.

### Preguntas frecuentes sobre pruebas

**¿Siempre hay que pagar una prueba de color?** No siempre. Para un interior de solo texto en negro puede bastar un ploteado o un ejemplar de prueba. Conviene cuando el color identifica el libro, hay imágenes exigentes o la tirada es grande. Compara el precio de la prueba con el coste de repetir.

**¿Puedo aprobar una prueba a partir de una fotografía que me envían?** No para el color. La cámara, la luz del taller y tu pantalla introducen tres transformaciones. Sirve para ver que no falta nada.

**¿Y si no puedo ir a la imprenta?** Pide que envíen la prueba física y acuerda cómo se devuelve firmada o cómo se confirma por escrito qué ejemplar se aprobó, con una marca identificable.

**¿Una reimpresión necesita nueva prueba?** Si cambian papel, máquina, taller o archivo, conviene. Si nada cambia, la referencia anterior ayuda, pero las guías y pruebas envejecen y la luz las altera; guárdalas en sobre cerrado.

Un apunte de método para terminar este recorrido: separa siempre lo que observaste de lo que supones. «El azul se ve más oscuro» es una observación; «la imprenta cargó demasiada tinta» es una hipótesis que quizá sea falsa, porque el papel o la conversión producen efectos parecidos. Si mezclas ambas en el mensaje, la conversación empieza a la defensiva. Describe, pregunta por la causa y propón cómo comprobarla.

## Práctica

**Materiales:** el boceto de tu cubierta, dos imágenes del interior, un programa con simulación de color o, en su defecto, acceso a dos pantallas e impresora, dos papeles distintos. **Tiempo estimado:** dos horas.

1. **Cuestionario a la imprenta (20 minutos).** Redacta las preguntas sobre papel, perfil, cobertura, tipos de prueba, plazo y precio. No lo envíes sin revisarlo.
2. **Comparación de pantallas (15 minutos).** Mira la cubierta en dos dispositivos y anota diferencias.
3. **Simulación (25 minutos).** Activa la vista de prueba con un perfil CMYK y señala los colores que cambian.
4. **Dos papeles (25 minutos).** Imprime el mismo archivo en papel liso y en papel poroso. Describe lo observado, recordando que la impresora casera no es referencia de color.
5. **Revisión de disposición (20 minutos).** Imprime ocho páginas, dóblalas como un pliego y aplica las seis pasadas.
6. **Informe (15 minutos).** Redacta observaciones y decisiones.

Entrega `informe-prueba-color.md` y `preguntas-imprenta.md`.

## Ejercicios

### Ejercicio 1: explicar

Explica en cinco líneas a alguien sin formación por qué su foto se ve distinta impresa.

**Criterio de aceptación:** menciona luz emitida, luz reflejada, tintas y papel sin jerga sin definir.

**Pista:** compara una ventana iluminada con un cartel.

### Ejercicio 2: elegir prueba

Indica qué prueba pedirías para: verificar el orden de páginas; confirmar un color corporativo; comprobar cómo se abre el libro.

**Criterio de aceptación:** tres elecciones con su límite.

**Solución comentada:** ploteado, prueba de color controlada y muestra física encuadernada. El ploteado no garantiza color; la prueba de color no muestra la apertura.

### Ejercicio 3: observación útil

Reescribe «la foto sale fea» en una observación ejecutable.

**Criterio de aceptación:** localiza, describe el cambio respecto de una referencia y señala importancia.

**Solución comentada:** «Figura 4: las sombras de la puerta pierden el detalle visible en la prueba firmada; es importante porque el texto se refiere a la cerradura».

### Ejercicio 4: texto en cuatro tintas

Explica qué riesgo tiene un texto de 8 puntos compuesto con las cuatro tintas y cómo lo corriges.

**Criterio de aceptación:** menciona el desajuste entre tintas y propone negro solo.

**Pista:** imagina que una de las planchas se desplaza una fracción de milímetro.

### Ejercicio 5: aceptar o repetir

Una prueba muestra un verde algo más apagado en un elemento decorativo, con entrega en dos días. Decide y justifica.

**Criterio de aceptación:** la decisión considera función del color, coste y plazo, y queda escrita.

**Solución comentada:** aceptar es razonable si el verde no identifica nada; si es el color de una colección, merece consultar plazo de una nueva prueba.

### Ejercicio 6: ploteado con trampa

Pide a alguien que altere dos cosas en una copia de ocho páginas y encuéntralas.

**Criterio de aceptación:** las hallas con las pasadas, sin leer todo de seguido.

**Pista:** revisa una sola cosa en cada pasada.

### Repaso antes de firmar

Antes de poner tu nombre en una prueba, responde en voz alta: ¿sé qué representa esta prueba y qué no? ¿La estoy mirando con la luz que anoté? ¿La comparo contra algo acordado o contra mi recuerdo? ¿He revisado también lo que no me preocupaba, como la página de derechos y el lomo? ¿El archivo que se va a imprimir es exactamente el que generó esta prueba? Si alguna respuesta es negativa, todavía no toca firmar. Son cinco preguntas que caben en una tarjeta junto a la mesa de revisión.

Guarda junto a esa tarjeta una muestra de lo aprobado, rotulada con la fecha, el papel y el nombre del archivo, en un lugar seco y sin luz directa. Cuando llegue la siguiente reimpresión, tendrás algo físico contra lo que comparar y una nota que dice en qué condiciones se aceptó, sin depender de que quien decidió entonces siga disponible o lo recuerde igual.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Color apagado tras imprimir | Colores fuera de gama sin revisar | Simular y elegir colores reproducibles |
| Se aprueba mirando un teléfono | No hay referencia controlada | Pedir prueba y firmarla |
| Se juzga color con la impresora de casa | Confundir tipos de prueba | Usar la casera solo para composición |
| Texto emborronado | Negro compuesto en letra pequeña | Negro de una sola tinta |
| Manchas o repintado | Cobertura excesiva | Respetar el máximo indicado |
| Errores de montaje en la tirada | No se revisó el ploteado | Pasadas separadas y firma |
| Disputa sobre lo aprobado | Visto bueno de palabra | Fecha, firma y nombre de archivo |

El error decisivo es confiar en la pantalla. El más traicionero es firmar un ploteado hojeándolo, porque la firma traslada a quien firma la responsabilidad de lo que estaba a la vista.

Conviene añadir un fallo de coordinación: cambiar el archivo después de aprobar la prueba sin volver a avisar. Basta corregir una tilde y exportar de nuevo con otros ajustes para que la referencia deje de corresponder. Si hay un cambio posterior, por pequeño que parezca, informa, indica las páginas afectadas y pide que se comprueben esas y sus vecinas antes de imprimir.

## Autoevaluación

1. ¿Por qué no coinciden pantalla y papel?

<details><summary>Respuesta</summary>

Porque una emite luz sumando canales y el otro la refleja a través de tintas que la restan, sobre un soporte con su propio tono. Sus gamas difieren.

</details>

2. ¿Qué es un perfil de color?

<details><summary>Respuesta</summary>

Una descripción de cómo un dispositivo o proceso reproduce el color, que permite convertir y simular.

</details>

3. ¿Sirve cualquier CMYK?

<details><summary>Respuesta</summary>

No. Depende de la condición de impresión; hay que preguntar qué perfil corresponde.

</details>

4. ¿Para qué sirve un ploteado?

<details><summary>Respuesta</summary>

Para revisar disposición, paginación, cortes y contenido antes de producir; no suele garantizar color.

</details>

5. ¿Qué es la ganancia de punto?

<details><summary>Respuesta</summary>

El aumento del punto impreso al extenderse la tinta, que oscurece, sobre todo en papel sin estuco.

</details>

6. ¿Por qué importa la luz al evaluar?

<details><summary>Respuesta</summary>

Porque el color percibido depende de ella; para comparar hace falta que sea constante y, si se puede, normalizada.

</details>

7. ¿Cuándo es legítimo aceptar una diferencia?

<details><summary>Respuesta</summary>

Cuando se ve en una prueba, se valora su efecto y coste y se deja constancia.

</details>

8. ¿Qué cambia en impresión bajo demanda?

<details><summary>Respuesta</summary>

Hay menos control por ejemplar; conviene diseñar con margen de tolerancia y revisar muestras.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Gama | gamut | Conjunto de colores que un medio puede reproducir |
| Perfil de color | ICC profile | Descripción del comportamiento cromático de un medio |
| Prueba de color | colour proof | Simulación controlada del resultado impreso |
| Ploteado | plotter proof | Prueba de disposición de páginas antes de imprimir |
| Ganancia de punto | dot gain | Crecimiento del punto de trama al imprimir |
| Cobertura total | total area coverage | Suma de porcentajes de tinta en un punto |
| Tinta directa | spot colour | Tinta preparada de un color específico |
| Negro enriquecido | rich black | Negro reforzado con otras tintas |
| Estucado | coated paper | Papel con capa que cierra su superficie |
| Visto bueno | sign-off | Aprobación escrita para producir |

## Evidencia y criterio de aceptación

**Artefacto:** `informe-prueba-color.md`.

Lista de verificación:

- Constan papel, proceso y perfil indicados por quien imprime, o su ausencia.
- Se dice qué tipo de prueba se hizo y qué no puede verificar.
- Se anotan luz, fecha y participantes.
- Cada diferencia está localizada y descrita contra una referencia.
- Cada una tiene una decisión con motivo y responsable.
- Figura el nombre del archivo aprobado o pendiente.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Opiniones generales sin referencia ni decisión |
| Suficiente | Diferencias localizadas, condiciones anotadas y decisiones claras |
| Sólido | Además anticipa problemas con simulación, elige pruebas según la duda y declara incertidumbres |

## Límites

Toda prueba es una aproximación con un alcance declarado. Ninguna promete que cada ejemplar será idéntico a otro, y una buena práctica consiste en decir qué margen de variación consideras aceptable antes de ver la tirada.

No se enseña calibración de equipos, gestión de color avanzada ni los procesos de una prensa. Las normas citadas se actualizan y los talleres tienen especificaciones propias; consulta la vigente. Las plataformas de impresión cambian sus requisitos.

### Accesibilidad

El contraste debe sobrevivir a la impresión, no solo cumplirse en pantalla. Revisa texto pequeño sobre fondos de color y no confíes la información únicamente al tono.

### Uso de IA

Un asistente puede ayudarte a redactar preguntas y observaciones. No puede ver tu prueba bajo la luz de tu sala ni sustituir a la imprenta. No aceptes valores de cobertura o perfiles que proponga sin confirmarlos.

### Ética y entorno

Probar evita tiradas desechadas, que son papel y dinero perdidos. Comunica los errores propios a la imprenta con franqueza y no traslades a otro un visto bueno que diste tú.

## Fuentes

- Organización Internacional de Normalización, serie ISO 12647 de control de procesos gráficos, incluida la ISO 12647-7 sobre pruebas. Qué respalda: condiciones de impresión y requisitos de pruebas. (oficial; ficha confirmada: https://d-nb.info/1164533800; consultada el 2026-12-25; contenido no consultado)
- Organización Internacional de Normalización, ISO 3664 sobre condiciones de visualización. Qué respalda: iluminación normalizada para evaluar color. (oficial; ficha confirmada: https://d-nb.info/1030624402; consultada el 2026-12-25; contenido no consultado)
- International Color Consortium, especificación de perfiles ICC. Qué respalda: definición y uso de perfiles. (oficial; verificada: https://www.color.org/icc_specs2/; consultada el 2026-12-25)
- FOGRA, datos de caracterización para impresión. Qué respalda: referencias usadas para perfiles offset. (verificada: https://fogra.org/en/information/work-tools/characterisation-data; consultada el 2026-12-25)
- Bruce Fraser, Chris Murphy y Fred Bunting, *Real World Color Management*. Qué respalda: gama, perfiles, conversión y simulación. (ficha confirmada: https://www.peachpit.com/store/real-world-color-management-9780321267221; consultada el 2026-12-25; contenido no consultado)
- Helmut Kipphan, *Handbook of Print Media*. Qué respalda: procesos de impresión, tinta y papel. (ficha confirmada: http://catalogue.bnf.fr/ark:/12148/cb377597329; consultada el 2026-12-25; contenido no consultado)

## Conexiones y siguiente paso

Esta clase se apoya en Tamaño, formato y papel, porque el soporte condiciona el color, y en Diseño de cubierta. El informe se incorporará al Dossier de producción y sus comprobaciones a la Lista de verificación final antes de publicar. Se profundiza en la parte dedicada a Tipografía, diseño y producción física.

Ya sabes comprobar cómo se verá. Falta entregar a la imprenta un archivo que diga exactamente lo que quieres. Eso es lo que hace Originales para imprenta: PDF/X.

---

<div align="center">

**[← Clase 20.15](../../20/15/README.md) · [📘 Bloque 20](../../../partes/20-construccion-integral-de-un-libro.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 20.17 →](../../20/17/README.md)**

[⏮ Bloque 19](../../../partes/19-correccion-y-edicion-profesional.md) · [Bloque 21 ⏭](../../../partes/21-editorial-tradicional-y-cargos.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
