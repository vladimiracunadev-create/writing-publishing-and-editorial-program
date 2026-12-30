<div align="center">

# 📗 Clase 26.21 — Autopsia de un libro físico defectuoso

**Bloque 26 · Tipografía, diseño y producción física · clase 21 de 24**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 26.20](../../26/20/README.md) · [📘 Bloque 26](../../../partes/26-tipografia-diseno-y-produccion-fisica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.22 →](../../26/22/README.md)**

[⏮ Bloque 25](../../../partes/25-software-y-produccion-editorial.md) · [Bloque 27 ⏭](../../../partes/27-digital-publishing-epub-y-accesibilidad.md)

</div>

---

**Roles que más usan esta parte:** [Corrector/a ortotipográfico y de pruebas](../../../roles/corrector-ortotipografico.md) · [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Diseñador/a editorial y maquetador/a](../../../roles/disenador-editorial-maquetador.md) · [Ilustrador/a](../../../roles/ilustrador.md) · [Diseñador/a de cubiertas](../../../roles/disenador-cubiertas.md) · [Especialista en preprensa y producción gráfica](../../../roles/especialista-preprensa.md)

## Antes de empezar

Llegas a esta clase después de recorrer el libro como objeto: la letra y la página, el color y el archivo, el papel, el formato, la encuadernación, los acabados, los métodos de impresión, la preprensa, las pruebas, los costos y la cotización. Hasta ahora has tomado decisiones hacia delante, para que algo salga bien. Ahora vas a recorrer el camino al revés: partes de algo que salió mal y reconstruyes qué decisión o qué paso lo produjo.

El caso conductor es este. Julián Vera, personaje inventado, coordina una colección de narrativa en una editorial pequeña. Recibe la tirada de una novela de 288 páginas en rústica fresada y, a las tres semanas, una librería le devuelve cinco ejemplares. En dos se desprenden hojas, en uno la cubierta se curva hacia fuera y en todos el título del lomo queda ligeramente desplazado hacia la portada. Julián piensa de inmediato que la imprenta usó mala cola. Puede que tenga razón, y puede que no. Tu trabajo es averiguarlo sin decidirlo antes de mirar.

Vas a producir un archivo llamado `autopsia-libro.md`: un informe de diagnóstico sobre un libro real con al menos dos defectos (o uno ficticio bien construido, si no tienes a mano ninguno), con descripción, evidencia, hipótesis, pruebas de descarte, causa probable con su grado de certeza y medidas preventivas. La palabra clave es probable. En este oficio casi nunca se tiene la prueba definitiva desde un solo ejemplar, y un buen informe dice hasta dónde llega.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Describir un defecto físico con precisión, localizándolo y midiéndolo, sin mezclar la observación con la explicación.
2. Clasificar un defecto según las etapas donde puede haber nacido: diseño, archivo, materiales, impresión, encuadernación o uso.
3. Proponer al menos dos causas alternativas para un mismo síntoma y señalar qué observación descartaría cada una.
4. Usar el patrón de la tirada (cuántos ejemplares fallan y de qué manera) como pista diagnóstica.
5. Redactar un informe que distinga hechos, inferencias y lo que aún no se sabe.
6. Convertir un diagnóstico en una medida preventiva concreta y comprobable en el archivo, la cotización o el control de recepción.
7. Comunicar un reclamo a una imprenta con respeto y con evidencia, sin asignar culpas antes de tiempo.

Ninguno exige que seas técnico de artes gráficas. Exigen que mires con método y que sepas cuándo llamar a quien sí lo es.

## Por qué importa

Un libro defectuoso tiene tres costos. El primero es material: ejemplares que no se pueden vender, reimpresiones, portes de ida y vuelta. El segundo es de confianza: un lector que abre un libro y se le queda una hoja en la mano duda de la editorial entera. El tercero es el menos visible y quizá el más caro: si no se entiende la causa, el defecto se repite en la siguiente tirada.

La reacción habitual ante un fallo es señalar al último que tocó el objeto. La imprenta entregó las cajas, así que la imprenta tiene la culpa. A veces es verdad. Pero un corte que se come el número de página puede deberse a un margen exterior demasiado estrecho en el diseño; un azul que salió violáceo puede venir de una conversión de color que nadie revisó; un lomo que se abre puede deberse a la combinación de un papel con fibra atravesada y una cola poco flexible. Las causas se suman y a menudo cruzan etapas. Quien sabe rastrearlas obtiene dos ventajas: arregla lo que puede arreglar y pide lo correcto a quien corresponde.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Descripción del síntoma | Separar lo que se ve de lo que se supone | Evita que la primera hipótesis contamine todo |
| Patrón en la tirada | Cuántos fallan y si fallan igual | Orienta entre causa sistemática y accidente |
| Cadena de etapas | Cada paso hereda lo del anterior | Impide culpar solo al último eslabón |
| Hipótesis y descarte | Buscar la observación que la refute | Protege contra el sesgo de confirmación |
| Prevención | Cambiar archivo, especificación o control | Convierte un problema en aprendizaje |

## La idea, paso a paso

### Qué es un defecto y qué no

Antes de diagnosticar hay que acordar qué se considera un fallo. Un defecto es una diferencia entre lo que el objeto es y lo que debía ser según lo acordado o lo razonablemente esperable para su uso. La definición tiene dos partes y ambas importan. «Lo acordado» es la especificación, la prueba firmada, la plantilla de la imprenta, las tolerancias pactadas. «Lo razonablemente esperable» es lo que cualquier lector asumiría: que las páginas no se caigan, que el texto no quede cortado.

De ahí se sigue que no todo lo que te disgusta es un defecto. Si aprobaste una prueba de color con un rojo apagado y la tirada salió igual de apagada, el resultado coincide con lo acordado: puede ser una mala decisión, pero no un incumplimiento. Si el corte varía medio milímetro entre ejemplares, puede estar dentro de la tolerancia normal de guillotinado. Pregunta a tu imprenta qué tolerancias aplica antes de tener un problema, no después. Esas cifras dependen del taller y del equipo, y no existe una única que sirva para todos.

Un contraejemplo útil: una lectora dice que «el libro se ve barato». No es un diagnóstico; es una impresión. Puede apuntar a algo concreto (papel muy transparente, cubierta que se raya, cola visible) o a una preferencia estética. Traducir la impresión a una observación medible es el primer trabajo.

### La regla de oro: describir antes de explicar

Cuando alguien dice «la cola es mala» ya ha mezclado dos cosas: el síntoma (se sueltan hojas) y la causa supuesta (la cola). En cuanto la causa entra en la frase, todo lo demás se interpreta para confirmarla. Por eso la primera sección de un informe describe sin explicar.

Una buena descripción responde a cinco preguntas. Qué se ve: «hojas completas separadas del bloque, con el borde del lomo limpio, sin restos de papel adheridos». Dónde: «entre las páginas 97 y 128». Cuánto: «cuatro hojas en un ejemplar, una en otro». Cuándo se notó: «tras unas tres semanas en librería». Cómo se provocó: «al abrir el libro a 180 grados con las manos».

Observa que el detalle del borde del lomo limpio es oro. Si el papel se hubiera desgarrado y dejado fibras en la cola, la unión habría sido más fuerte que el papel. Si la hoja sale limpia, la cola no llegó a anclar en él, y eso dirige la mirada hacia el fresado, la temperatura de aplicación, el papel o el tiempo de fraguado. Una descripción precisa ya descarta hipótesis.

### Documentar antes de manipular

Antes de doblar, abrir o arrancar, fotografía el ejemplar: cubierta, contracubierta, lomo, cortes, y cada zona afectada con una regla al lado. Anota de dónde viene, quién lo tuvo, en qué condiciones estuvo y la fecha. Si forma parte de un reclamo, guarda el ejemplar tal como está y numera los que recibas. Cada prueba destructiva (arrancar una hoja, cortar el lomo) se hace sobre un ejemplar extra, nunca sobre el único y nunca sobre un libro prestado o de biblioteca.

El motivo es práctico: un defecto manipulado deja de ser evidencia. Si despegas la cubierta para mirar la cola y luego la imprenta quiere examinarla, ya no sabrá si el daño era de fábrica o tuyo.

![Secuencia de seis pasos para diagnosticar un defecto: documentar, describir, contar, proponer causas, comprobar y prevenir](../../../assets/diagramas/clases/26-21-1.svg)

La figura muestra el orden que conviene respetar. Lo importante no es la cantidad de pasos, sino que contar ejemplares y proponer varias causas ocurren antes de comprobar ninguna. Si compruebas primero tu favorita, la encontrarás plausible. El esquema deja de valer en casos donde el riesgo apremia: si hay una tirada ya en imprenta con un fallo evidente, primero se detiene la máquina y luego se investiga.

### El patrón de la tirada

Un solo ejemplar dice poco. Antes de buscar causas, averigua cuántos fallan y si fallan igual. Revisa una muestra: abre varios ejemplares de cajas distintas, no solo los de arriba de la primera. No hay un tamaño de muestra universal; para un control de tirada formal existen planes de muestreo normalizados, como los de la serie ISO 2859, que la imprenta o un especialista puede aplicar. Para tu informe basta con declarar cuántos miraste y de dónde salieron.

![Cuatro cuadrantes que cruzan cuántos ejemplares fallan con si el defecto es constante o variable, para orientar la causa probable](../../../assets/diagramas/clases/26-21-3.svg)

La matriz resume la intuición: un defecto presente en todos los ejemplares y siempre en el mismo sitio apunta a algo fijado antes de imprimir o repetido por la máquina; uno que aparece en algunos y cambia de forma apunta a un proceso inestable o a algo posterior. No la uses como sentencia. Un archivo defectuoso puede producir síntomas que solo se ven con ciertas cubiertas o papeles, y un fallo de transporte puede dañar toda una paleta por igual. La matriz ordena las sospechas, no las confirma.

### Las etapas donde nace un defecto

Cada etapa hereda el trabajo de la anterior. Por eso el recorrido va desde el diseño hasta el uso, y en cada capa preguntas si el síntoma pudo nacer ahí.

![Capas de origen de un defecto, desde el diseño hasta el almacenamiento, porque cada etapa hereda lo que hizo la anterior](../../../assets/diagramas/clases/26-21-2.svg)

La capa de arriba es la más lejana del objeto físico y la que más fácilmente se olvida. Un defecto de diseño o de archivo no se arregla pidiendo a la imprenta que sea cuidadosa. La capa de abajo, el transporte y el uso, tampoco es culpa de la fábrica: un libro dejado al sol en un escaparate o apilado en una bodega húmeda cambia de forma. La limitación del esquema es que dibuja capas separadas, cuando en realidad se mezclan; el alabeo, por ejemplo, suele sumar material y ambiente.

### Defectos de texto e imagen cortados

Síntoma: números de página pegados al borde o cortados, textos que desaparecen en el lomo, imágenes con un filo blanco.

Causas posibles. En el diseño, márgenes insuficientes o texto fuera de la zona de seguridad. En el archivo, falta de sangrado: la imagen llega justo al borde del formato y, con cualquier variación del corte, aparece una línea blanca. En la imposición o el plegado, el desplazamiento de las páginas interiores en pliegos plegados y cosidos a caballete, por el grosor acumulado del papel, puede hacer que las hojas centrales tengan menos margen exterior que las de fuera; se llama desplazamiento o creep y se compensa al imponer. En el corte, una guillotina desajustada.

Cómo discriminar. Mira el mismo elemento en varias páginas y en varios ejemplares. Si el corte se mueve igual en todo el libro pero distinto entre ejemplares, apunta al guillotinado. Si el texto está siempre a la misma distancia de un borde que de por sí es pequeña, mide el archivo: el margen ya era escaso. Si el problema crece hacia el centro de un folleto grapado, piensa en desplazamiento.

El texto que se hunde en el lomo de un libro fresado tiene otra explicación habitual: el margen interior se diseñó como si el libro se abriera plano, y no lo hace. Los libros encolados sin costura pierden apertura, y cuanto más grueso el bloque, más margen interior hace falta.

### Color desviado y manchas

Síntoma: los colores de la cubierta o las ilustraciones no coinciden con lo esperado, hay dominantes, o dos mitades de la tirada se ven distintas.

Causas posibles. En el archivo, imágenes en RGB convertidas sin control, perfiles de color erróneos, colores directos convertidos a cuatricromía sin avisar, negros compuestos con demasiada tinta que no seca. En el material, un papel estucado, offset o ahuesado cambia mucho el resultado: un mismo archivo se ve más apagado y con más ganancia de punto en papel poroso. En la impresión, densidad de tinta mal ajustada, registro deficiente (los cuatro colores no coinciden y aparecen halos en los contornos) o secado insuficiente.

Dos fenómenos tienen nombre propio y se confunden a menudo. El repinte es tinta que pasa de una hoja a la otra porque se apilaron antes de secar: en las páginas enfrentadas aparece una sombra invertida. El transparentado es que la impresión del reverso se ve a través del papel, por baja opacidad. Se distinguen así: el repinte es espejo de la página de enfrente; el transparentado es espejo de la página de detrás de la misma hoja. Haz la prueba con una mano sobre la hoja: una hoja negra detrás hará evidente la transparencia.

Contraejemplo: dos libros comprados en años distintos difieren en color. Antes de concluir que la impresión es mala, considera que puede ser otra reimpresión, otro papel, otra máquina o una exposición a la luz distinta. Compara el colofón y las fechas si el libro los incluye.

### Cubiertas que se curvan, laminados que se agrietan y barnices que se rayan

Síntoma: la cubierta se abarquilla hacia dentro o hacia fuera; aparecen grietas blancas en la doblez del lomo; la película se desprende; la superficie oscura muestra cada huella y cada rasguño.

El alabeo suele ser un desequilibrio de humedad y tensiones entre las dos caras. Un laminado solo por un lado, combinado con un ambiente que cambia, hace que una cara absorba agua y se expanda más que la otra. La dirección de fibra influye mucho, y también el almacenamiento. La grieta en la doblez suele indicar una cartulina con la fibra atravesada al lomo, un hendido (la marca previa que facilita doblar) insuficiente o ausente, o una película poco flexible. El desprendimiento del laminado puede deberse a tinta mal curada antes de laminar o a presión y temperatura mal ajustadas. Los rasguños en negro mate no son siempre un defecto: es una propiedad conocida de ciertos acabados, y la pregunta correcta es si se eligió sabiéndolo.

### La dirección de fibra: el concepto que más explica

El papel fabricado en máquina no es igual en todas las direcciones. Las fibras tienden a alinearse con la dirección en que avanza la banda durante la fabricación. El papel se dobla más fácil a lo largo de la fibra y se expande más a través de ella cuando absorbe humedad. En un libro, la recomendación habitual es que la fibra corra paralela al lomo, tanto en el interior como en la cubierta. Así las hojas se abren mejor y las variaciones de humedad producen menos ondulación y tensión en la cola.

Cuando la fibra queda atravesada, el libro tiende a resistirse a abrirse, las hojas se ondulan, el lomo acumula tensión y puede agrietarse o soltar hojas. Para comprobarlo sin instrumentos puedes usar un ejemplar sacrificable: corta una tira de una hoja en cada sentido y sostén las dos por un extremo; la que se dobla menos tiene la fibra a lo largo. Otra pista es humedecer ligeramente un recorte: se curva en torno a un eje paralelo a la fibra. Estas pruebas son orientativas. La confirmación corresponde al proveedor o a la imprenta, que conocen cómo cortaron la hoja.

¿Por qué ocurre el error? Porque cambiar la orientación puede permitir más páginas por pliego y menos desperdicio. Es un conflicto real entre costo y calidad, y conviene que esté escrito en la especificación: «fibra paralela al lomo» es una línea corta que evita discusiones largas.

### Hojas sueltas y lomos que se abren

Síntoma: páginas que se desprenden, lomo que cruje o se parte, bloque que se separa de la cubierta.

En el fresado encolado, las hojas se cortan en el lomo, se rasca la superficie para exponer fibra y se aplica cola que sujeta el bloque y la cubierta. Las causas posibles se agrupan así. Fresado insuficiente o sucio: la cola no penetra. Cola aplicada a temperatura inadecuada o en capa demasiado delgada o desigual. Tiempo de fraguado insuficiente antes de cortar o empacar. Cola poco adecuada para ese papel: los papeles estucados y muy satinados agarran peor. Fibra atravesada. Bloque demasiado grueso para el método. Y, en el uso, forzar la apertura a golpes o exponerlo a calor o frío extremos.

Las colas termofusibles (hot-melt, habitualmente a base de EVA) y las de poliuretano reactivo (PUR) se comportan distinto. La PUR suele ofrecer más flexibilidad y resistencia a temperaturas, y por eso se propone para papeles difíciles o libros de uso intensivo, pero tarda más en curar, cuesta más y requiere equipo específico. No conviertas esto en regla: un libro fresado con hot-melt bien ejecutado puede durar muchos años.

En los libros cosidos el síntoma es otro: cuadernillos enteros que se sueltan, hilos rotos o páginas centrales abiertas. Allí conviene mirar el número de puntadas, la tensión del hilo y el encolado posterior.

### Orden y orientación de páginas

Síntoma: páginas repetidas, faltantes, invertidas o en desorden.

Casi siempre es un error de alzado (la reunión de los pliegos en orden), de plegado o de imposición. Se distingue mirando cuadernillos completos: si falta o se repite un bloque entero de 16 o 32 páginas, es alzado; si las páginas de un mismo pliego están barajadas, la imposición o el plegado; si la numeración salta solo en el archivo, el error está en la maqueta. El número de páginas de un cuadernillo depende del formato y de la máquina, así que confírmalo.

Muchas imprentas imprimen en el lomo de cada cuadernillo una pequeña marca escalonada que, una vez alzado correctamente, forma una diagonal. Sirve para detectar saltos antes de encuadernar. Si en tu ejemplar aún se ve parte de ella, es una pista excelente.

### Lomos torcidos y títulos desplazados

Síntoma: el título del lomo cae hacia la portada o la contraportada, la franja de color no coincide con la arista.

Causas posibles: el ancho de lomo del archivo no coincide con el grosor real del bloque, sea porque cambió el papel o el número de páginas, o porque se calculó con un volumen supuesto; el plegado de la cubierta quedó desplazado; o la tolerancia normal del proceso supera el margen que diste al diseño. Un lomo estrecho con texto grande y un borde de color que termina exactamente en la arista son diseños frágiles: cualquier variación pequeña se ve.

Para discriminar, mide el grosor real del bloque y compáralo con el usado para la cubierta. Si el archivo decía 14 mm y el bloque mide 16, la causa está en el cálculo o en un cambio no comunicado. Si el archivo coincide y algunos ejemplares se desvían hacia un lado y otros hacia otro, es variación de máquina.

### Hipótesis que se puedan refutar

Una hipótesis útil hace una predicción que podría fallar. «La cola es mala» no predice nada. «La cola no penetró porque el fresado fue insuficiente» predice que, al abrir un ejemplar sacrificable, el borde de las hojas sueltas estará liso y sin rascado. Si lo ves rascado y con restos de cola bien anclados, la hipótesis pierde fuerza.

Exígete siempre dos hipótesis en etapas distintas. Para las hojas sueltas: fresado deficiente (encuadernación) y fibra atravesada (material). Para el título desplazado: cálculo de lomo equivocado (archivo) y plegado desviado (acabado). Tener dos te obliga a buscar lo que las separa.

También conviene distinguir causa de condición. La fibra atravesada puede ser una condición que vuelve frágil al libro, y el calor de un escaparate el detonante que la rompe. Un informe que solo nombra el detonante deja intacta la fragilidad.

### Certeza declarada

Acompaña cada conclusión con un grado: «confirmada» (hay evidencia directa, como un ancho de lomo medido distinto del archivo), «probable» (varias señales coinciden y se descartaron alternativas), «posible» (compatible, sin descarte) o «desconocida». Escribir «probable» no es debilidad; es honestidad. Una imprenta toma más en serio un informe que reconoce sus límites que uno que afirma sin pruebas.

### Del diagnóstico a la prevención

Cada causa debe terminar en una acción con un responsable y un momento. Si la causa fue el margen interior, la acción es corregir la plantilla de maquetación antes de la próxima tirada. Si fue un lomo mal calculado, pedir a la imprenta el grosor confirmado con muestra de papel y actualizar el archivo de cubierta si cambia el número de páginas. Si fue la cola, pactar el tipo de encuadernación y una prueba de apertura en la recepción. Si fue el almacenamiento, cambiar el lugar donde se guardan las cajas. «Tener más cuidado» no es una medida: nadie puede comprobar que se cumplió.

### Comunicar el problema

Un reclamo eficaz describe, adjunta y pregunta. Describe el síntoma y el alcance, adjunta fotos con escala, el número de ejemplares revisados y la especificación o prueba acordada, y pregunta por datos que solo la imprenta tiene: lote de cola, orientación de la fibra, condiciones de secado, registro de la máquina. Evita afirmar la causa antes de conocerla. Los plazos para reclamar y lo que cubre cada parte dependen de tu contrato y de la ley aplicable; no es asesoría legal, y conviene leer las condiciones generales antes de firmar el pedido, además de revisar los ejemplares apenas lleguen.

### Lo que la autopsia no puede decir

Un solo ejemplar rara vez prueba la causa de una tirada. No puedes medir desde tu mesa la temperatura de la cola del día de la producción. Muchas pruebas concluyentes (resistencia de las hojas a la tracción, pruebas de flexión de páginas, análisis de la cola) requieren un laboratorio o equipo especializado. Declara esas fronteras en tu informe en lugar de rellenarlas con suposiciones.

## Ejemplo guiado

Caso ficticio: la novela de Julián Vera, con 288 páginas, rústica fresada, cubierta laminada mate.

### Paso 1: documentar y describir

Julián fotografía los cinco ejemplares devueltos con una regla y los numera. Escribe:

«Ejemplar 1: hojas 71 a 74 (páginas 141 a 148) separadas; borde del lomo liso, sin fibras adheridas. Ejemplar 2: una hoja separada (páginas 143 a 144); borde liso. Ejemplar 3: cubierta curvada hacia fuera unos 9 mm en el borde delantero, medida con el libro apoyado en mesa. Ejemplares 1 a 5: título del lomo desplazado hacia la portada entre 1 y 2 mm.»

Fíjate en que no dice por qué. Tampoco dice «pegado defectuoso».

### Paso 2: contar

Pide a la librería que abra diez ejemplares de otra caja y a su almacén que revise veinte de tres cajas distintas. Resultado ficticio: en los treinta, el título está desplazado en la misma dirección; dos más tienen una hoja suelta en la zona media; ninguno de los del almacén presenta curvatura, pero sí dos de los de la librería, que estuvieron en un escaparate con sol.

Ese reparto ya separa problemas. El desplazamiento es sistemático. Las hojas sueltas aparecen en una minoría y en la misma zona. La curvatura parece ligada al sitio.

### Paso 3: hipótesis

Para el lomo: H1, el ancho usado en la cubierta no coincide con el bloque real; H2, la cubierta se plegó desplazada. Para las hojas: H3, fresado o aplicación de cola deficiente en un tramo; H4, fibra atravesada. Para la curvatura: H5, sol y humedad sobre laminado de una sola cara; H6, fibra atravesada en la cubierta.

### Paso 4: comprobar

Julián revisa el archivo de cubierta: se usó un lomo de 16 mm. Mide el bloque de diez ejemplares sin la cubierta considerada y obtiene alrededor de 18 mm. Revisa el correo con la imprenta: al final de la producción se cambió a un papel ahuesado de mayor volumen. H1 queda confirmada. H2 pierde fuerza porque la desviación es consistente con la mitad de la diferencia de grosor.

Para las hojas, sacrifica un ejemplar de los dos nuevos: el fresado presenta una franja lisa en la zona central del lomo, como si la herramienta no hubiera rascado allí. Es compatible con H3. Luego hace la prueba de tiras con el papel interior: la fibra corre paralela al lomo, así que H4 pierde fuerza para el interior. H3 queda como probable.

Para la curvatura, el ejemplar del almacén guardado en sombra está plano; el de escaparate, curvado. La prueba de tiras en la cartulina sugiere fibra paralela al lomo, de modo que H6 pierde fuerza. H5 queda como probable.

### Paso 5: antes y después

El primer borrador de reclamo de Julián decía: «Los libros salieron mal por cola de mala calidad. Exijo reposición total». La versión revisada dice:

«Recibimos devoluciones de la novela entregada en la fecha del albarán. Revisamos 35 ejemplares de cuatro procedencias. El título del lomo está desplazado en todos: el archivo de cubierta usó 16 mm y el bloque mide cerca de 18 tras el cambio de papel; entendemos que debimos actualizar el archivo y queremos confirmar cuándo se comunicó el cambio. Cuatro ejemplares presentan hojas sueltas en la zona media; en uno observamos una franja sin fresar. Les pedimos revisar el ajuste de la fresadora y el lote, e indicarnos si conservan registro. Adjuntamos fotos con escala.»

La segunda versión reconoce la parte propia, separa los problemas y pide datos concretos. Eso abre la conversación en lugar de cerrarla.

### Paso 6: prevenir

Acciones: (a) la plantilla de cubierta solo se cierra cuando la imprenta confirma por escrito el grosor con el papel definitivo; (b) todo cambio de papel dispara una revisión de cubierta; (c) al recibir la tirada, abrir a 180 grados diez ejemplares de cajas distintas y revisar lomo y alineación; (d) indicar a las librerías que eviten la exposición directa al sol.

## Práctica

Taller de unas dos horas y media.

Materiales: un libro con algún defecto visible (de tu casa, de saldos, de una caja de descartes; nunca de biblioteca ni prestado), regla o calibre, cámara o teléfono, lápiz, un cuaderno, y si es posible un segundo ejemplar del mismo título. Si no tienes ninguno, construye un caso ficticio con datos inventados y señalados como tales.

1. (15 minutos) Fotografía el ejemplar completo y cada defecto con escala. Guarda las imágenes en una carpeta llamada `evidencia-autopsia`.
2. (25 minutos) Redacta la descripción sin ninguna palabra causal. Si aparece «porque», «por culpa» o «mal hecho», reescribe.
3. (20 minutos) Cuenta: revisa otros ejemplares si puedes y anota cuántos viste; si solo tienes uno, escríbelo y explica qué no puedes concluir.
4. (30 minutos) Para cada defecto, escribe dos hipótesis en etapas distintas y la observación que descartaría cada una.
5. (30 minutos) Comprueba lo que se pueda sin destruir; si destruyes, hazlo en el ejemplar extra. Anota resultados contrarios a tu favorita.
6. (20 minutos) Cierra con causa probable, grado de certeza y al menos dos medidas preventivas verificables.

Entregables: `autopsia-libro.md` con la carpeta de fotos y una `lista-recepcion.md` de cinco comprobaciones que harías al recibir una tirada.

## Ejercicios

### Ejercicio 1: separar síntoma y causa

Reescribe estas frases dejando solo la observación: «La imprenta escatimó en tinta», «Las páginas se caen por la cola barata», «El diseñador no supo hacer el lomo».

Criterio de aceptación: cada reescritura incluye qué se ve, dónde y cuánto, sin atribuir intención ni causa. Pista: pregunta «¿qué vería otra persona con el libro en la mano?».

### Ejercicio 2: elegir la etapa

Para cada síntoma indica dos etapas posibles: filo blanco en el borde de una imagen a sangre; rojo apagado en toda la tirada; un cuadernillo repetido.

Criterio de aceptación: dos etapas por síntoma con una observación que las separe. Solución comentada: el filo blanco puede venir del archivo sin sangrado (aparece siempre en el mismo borde del archivo) o del corte (varía entre ejemplares). El rojo apagado, de la conversión o del papel; compara con la prueba firmada. El cuadernillo repetido apunta a alzado, o a un archivo con páginas duplicadas; revisa la maqueta.

### Ejercicio 3: leer un patrón

Ficticio: de 50 ejemplares, 3 tienen la cubierta rayada, con rayas en lugares distintos. Indica qué etapa sospechas y qué verificarías.

Criterio de aceptación: nombras manipulación o transporte como sospecha principal y propones comprobar el embalaje, sin descartar un acabado frágil. Pista: el patrón variable y minoritario es la clave.

### Ejercicio 4: hipótesis refutable

Convierte «el papel es malo» en una hipótesis con predicción. Criterio de aceptación: incluye una propiedad concreta (opacidad, fibra, superficie) y una observación que podría contradecirla. Ejemplo de solución: «el papel tiene poca opacidad; si fuera así, al poner una hoja sobre una superficie negra veré el texto del reverso con claridad; si no lo veo, descarto».

### Ejercicio 5: reclamo

Redacta un reclamo de unas 150 palabras sobre un defecto ficticio. Criterio de aceptación: describe, cuenta, adjunta, referencia lo acordado y pregunta; no asigna culpa sin evidencia.

### Ejercicio 6: prevención

Toma una causa y diseña un control que la habría detectado antes de la tirada. Criterio de aceptación: dice quién, cuándo y con qué medida se comprueba. Pista: una prueba de máquina o una maqueta en blanco del lomo suele servir para problemas de grosor y apertura.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Culpar al primer sospechoso | La causa visible parece suficiente | Exigir dos hipótesis en etapas distintas |
| Informe sin medidas | Se describe con adjetivos | Incluir milímetros, páginas y número de ejemplares |
| Conclusión desde un solo ejemplar | No se preguntó por el patrón | Revisar una muestra de cajas distintas |
| Evidencia destruida | Se manipuló antes de fotografiar | Documentar primero y usar un ejemplar extra |
| Medidas vagas | Se escribe «más cuidado» | Definir una comprobación con responsable |
| Olvidar el propio archivo | Se asume que la fábrica falló | Revisar la especificación y el PDF enviado |
| Confundir preferencia con defecto | No hay referencia acordada | Comparar con prueba firmada y tolerancias |

El error más grave es el primero, porque contamina todos los demás: quien ya sabe la causa deja de medir y de contar. El segundo más grave es olvidar el propio archivo; revisar lo que enviaste cuesta unos minutos y a veces cambia el diagnóstico por completo.

## Autoevaluación

1. ¿Por qué se describe el síntoma antes de proponer causas?

<details><summary>Respuesta</summary>

Porque una causa incluida en la descripción sesga lo que se observa después y hace que se busquen solo confirmaciones.

</details>

2. ¿Qué sugiere que todos los ejemplares tengan el mismo desplazamiento del título?

<details><summary>Respuesta</summary>

Una causa sistemática, como un ancho de lomo erróneo en el archivo o un ajuste de máquina mantenido; no un accidente de transporte.

</details>

3. ¿Cómo distingues repinte de transparentado?

<details><summary>Respuesta</summary>

El repinte reproduce en espejo la página enfrentada; el transparentado muestra el reverso de la misma hoja.

</details>

4. ¿Por qué la dirección de fibra influye en hojas sueltas y ondulaciones?

<details><summary>Respuesta</summary>

El papel se expande más a través de la fibra y se dobla mejor a lo largo; con fibra atravesada, la apertura y la humedad generan más tensión en el lomo.

</details>

5. ¿Qué hace que una hipótesis sea útil?

<details><summary>Respuesta</summary>

Que predice una observación concreta que podría contradecirla.

</details>

6. ¿Qué diferencia hay entre causa condicionante y detonante?

<details><summary>Respuesta</summary>

La condicionante vuelve frágil al libro (fibra atravesada); el detonante produce la rotura (calor o apertura forzada). Hay que atender a ambas.

</details>

7. ¿Cuándo es honesto escribir «probable»?

<details><summary>Respuesta</summary>

Cuando varias señales coinciden y se descartaron alternativas razonables, pero falta evidencia directa.

</details>

8. ¿Qué medida preventiva sirve ante un cambio de papel?

<details><summary>Respuesta</summary>

Recalcular el lomo con el dato confirmado del proveedor y revisar la cubierta antes de imprimirla.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Defecto | defect | Diferencia entre el objeto y lo acordado o esperable para su uso |
| Dirección de fibra | grain direction | Orientación predominante de las fibras del papel según la fabricación |
| Fresado | spine milling | Corte y rascado del lomo para que la cola ancle en las fibras |
| Repinte | set-off | Transferencia de tinta fresca a la hoja vecina |
| Transparentado | show-through | Visibilidad de lo impreso en el reverso a través del papel |
| Registro | registration | Coincidencia exacta de las separaciones de color |
| Desplazamiento | creep | Avance de las páginas interiores en un plegado por el grosor acumulado |
| Alzado | gathering | Reunión ordenada de cuadernillos antes de encuadernar |
| Alabeo | curling, warping | Deformación de una hoja o cubierta que pierde la planitud |
| PUR | polyurethane reactive adhesive | Adhesivo que cura por reacción y suele ser más flexible que el hot-melt común |

## Evidencia y criterio de aceptación

El artefacto es `autopsia-libro.md` con sus fotografías y la lista de recepción.

Lista de verificación:

- Hay al menos dos defectos descritos sin atribuir causa.
- Cada defecto tiene localización y medida.
- Se declara cuántos ejemplares se revisaron.
- Cada defecto tiene dos hipótesis en etapas distintas con su prueba de descarte.
- La conclusión lleva grado de certeza.
- Hay medidas preventivas comprobables.
- Se indica qué no se pudo verificar.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Mezcla síntoma y causa, una sola hipótesis, medidas vagas |
| Suficiente | Descripción limpia, dos hipótesis y una comprobación por defecto |
| Sólido | Añade patrón de tirada, descarte razonado, certeza declarada y prevención con responsable |

## Límites

Esta clase no sustituye el dictamen de un laboratorio ni de un perito gráfico, y no enseña a ajustar máquinas. Los nombres de defectos y las tolerancias varían entre países, talleres y equipos; pregunta cómo los llama y mide tu proveedor. Las características de colas, papeles y acabados que ofrece cada empresa cambian: no se consultó ninguna ficha comercial para esta clase, revísalas tú y anota la fecha.

Los plazos, garantías y responsabilidades ante un defecto dependen del contrato y de la ley aplicable; no es asesoría legal. Si usas IA para interpretar fotos o proponer causas, trátala como generadora de hipótesis, no como prueba: una imagen no muestra temperatura ni lote. Declara su uso y no subas fotos con datos de terceros sin permiso.

Accesibilidad: acompaña las fotos con una descripción en texto, porque quien lee el informe puede no ver bien los detalles. Derechos: fotografiar un libro para documentar un defecto es distinto de reproducir sus páginas; limita las imágenes al detalle necesario.

### Preguntas frecuentes

¿Y si solo tengo un ejemplar? Describe, propone hipótesis y declara que no puedes separar fallo aislado de sistemático. Es un informe honesto y útil.

¿Debo saber de química de colas? No. Debes saber describir el borde, el patrón y el papel, y preguntar al taller lo demás.

## Fuentes

- ISO 2859 (serie), procedimientos de muestreo para inspección por atributos: respalda la idea de planes de muestreo para aceptar o rechazar lotes. (ficha confirmada: https://committee.iso.org/standard/1141.html; consultada el 2026-12-25; contenido no consultado; las fichas respaldan la atribución general; la parte 1 de 1999 figura retirada y sustituida por ISO 2859-1:2026).
- ISO 12647 (serie), control de procesos gráficos: respalda el control de color y la producción de pruebas. (ficha confirmada: https://committee.iso.org/standard/57816.html , https://committee.iso.org/standard/57833.html; consultada el 2026-12-25; contenido no consultado; las fichas respaldan la atribución general).
- ISO 15930 (serie), PDF/X: respalda las condiciones de entrega de archivos para impresión. (ficha confirmada: https://committee.iso.org/standard/55843.html; consultada el 2026-12-25; contenido no consultado; las fichas respaldan la atribución general).
- Helmut Kipphan, Handbook of Print Media (Springer): respalda la descripción de procesos de impresión y acabado. (ficha confirmada: https://lccn.loc.gov/2001034398; consultada el 2026-12-25; contenido no consultado).
- Arthur W. Johnson, The Thames and Hudson Manual of Bookbinding: respalda la comprensión de estructuras de encuadernación y la dirección de fibra. (ficha confirmada: https://lccn.loc.gov/78311571; consultada el 2026-12-25; contenido no consultado).

## Conexiones y siguiente paso

Esta clase se apoya en Encuadernación: rústica, tapa dura, cosido, hot-melt; en Preprensa: sangrado, trazado y troquel; en Pruebas de color y pruebas de máquina; y en Papel: tipos, gramaje y volumen. También dialoga con Cotización y trato con imprentas, donde se fijan las tolerancias y las condiciones que luego sirven para reclamar.

La siguiente clase, Sostenibilidad: papel, tintas y logística, cambia la pregunta. Aquí miraste lo que un libro falla para el lector; allí mirarás lo que cuesta al ambiente fabricarlo, moverlo y, a veces, destruirlo. Un libro que no se rompe y se vende bien ya desperdicia menos, y desde ahí se construye el resto.

---

<div align="center">

**[← Clase 26.20](../../26/20/README.md) · [📘 Bloque 26](../../../partes/26-tipografia-diseno-y-produccion-fisica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.22 →](../../26/22/README.md)**

[⏮ Bloque 25](../../../partes/25-software-y-produccion-editorial.md) · [Bloque 27 ⏭](../../../partes/27-digital-publishing-epub-y-accesibilidad.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
