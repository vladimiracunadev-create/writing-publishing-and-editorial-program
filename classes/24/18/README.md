<div align="center">

# 📗 Clase 24.18 — Pruebas físicas y QA

**Bloque 24 · Autopublicación y plataformas online · clase 18 de 25**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 24.17](../../24/17/README.md) · [📘 Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.19 →](../../24/19/README.md)**

[⏮ Bloque 23](../../../partes/23-premios-literarios-certamenes-internacionales-y-oportunidade.md) · [Bloque 25 ⏭](../../../partes/25-software-y-produccion-editorial.md)

</div>

---

**Roles que más usan esta parte:** [Autor/a independiente (autopublicado)](../../../roles/autor-independiente.md) · [Publisher y fundador/a de microeditorial](../../../roles/publisher-microeditor.md)

## Antes de empezar

Vienes de Paperback y POD y de Hardcover y POD, donde calculaste márgenes, sangrado y ancho de lomo, y de POD versus tirada, donde decidiste cómo fabricar. Todo eso ocurrió en una pantalla y en una hoja de cálculo. Ahora aparece el objeto.

Una **prueba física** es un ejemplar fabricado antes de la venta para comprobar cómo quedó el libro. En los servicios de impresión bajo demanda suele pedirse como copia de prueba, a veces marcada en la cubierta para que no se venda; en una imprenta, puede ser una maqueta, una prueba de color o un primer ejemplar completo. **QA**, del inglés *quality assurance*, nombra el conjunto de comprobaciones y procedimientos que buscan asegurar la calidad. Aquí lo usaremos en sentido práctico: saber qué revisar, cómo, con qué criterio y qué hacer con lo que encuentres.

El caso conductor es inventado. Carolina Quispe ha maquetado un libro de cuentos con ilustraciones a toda página en tres de ellos. La vista previa en pantalla se veía bien. Pide un ejemplar de prueba y, al abrirlo, descubre que las primeras letras de cada línea se hunden hacia el lomo en las páginas pares del centro del libro.

Vas a producir `informe-prueba.md`: un informe de prueba física con fotografías, defectos detectados, gravedad, causa probable, correcciones aplicadas y verificación.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar qué puede y qué no puede mostrar una vista previa en pantalla frente a un ejemplar impreso.
2. Diseñar una lista de revisión física ordenada desde el objeto hasta el texto.
3. Medir márgenes, sangrado y centrado de lomo y compararlos con las especificaciones.
4. Describir un defecto de modo que otra persona pueda localizarlo y corregirlo.
5. Distinguir error de archivo, error de proceso y variación dentro de tolerancia.
6. Decidir según gravedad y repetición si corriges, reclamas o aceptas.
7. Verificar una corrección sin introducir defectos nuevos.

## Por qué importa

La pantalla miente de maneras específicas. Muestra la página plana, cuando el libro tiene un lomo que se traga parte de ella. Muestra colores emitidos por luz, cuando el papel los refleja. Muestra cada página aislada y ampliada, cuando el lector sostiene dos a la vez a una distancia fija. Y muestra el archivo, no el resultado de imprimirlo, cortarlo y pegarlo.

Un error descubierto en la prueba cuesta el precio de un ejemplar y unos días. El mismo error descubierto por lectores cuesta devoluciones, reseñas, reimpresión y confianza. En una tirada, puede costar el lote entero.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Margen interior | El lomo curva la página y oculta parte | Afecta la lectura en cada doble página |
| Sangrado y corte | La guillotina tiene una tolerancia | Puede dejar filos blancos o cortar contenido |
| Color | Tinta sobre papel, no luz | Las imágenes pueden oscurecerse o perder matices |
| Lomo y cubierta | Dependen del número de páginas y del papel | Un título torcido se ve desde la estantería |
| Encuadernación | Pegado o cosido de las páginas | Determina si el libro resiste el uso |
| Registro de defectos | Foto, ubicación y medida | Permite corregir y reclamar |

## La idea, paso a paso

### Qué muestra la vista previa y qué no

Las plataformas ofrecen visores que simulan el libro y avisan de problemas detectables automáticamente: imágenes de baja resolución, elementos fuera del área segura, fuentes no incrustadas, medidas de cubierta que no encajan. Son útiles y conviene pasar por ellos primero, porque resuelven sin gasto lo que puede resolverse sin gasto.

Sus límites son los del medio. No pueden mostrar cuánto se hunde el texto en una encuadernación concreta, cómo absorbe la tinta el papel, si la cubierta se curva con la humedad, si el pegamento aguanta ni si el peso hace incómodo el libro. Tampoco juzgan el sentido: un visor no sabe que la ilustración de la página 31 corresponde al cuento de la página 45.

La aprobación automática de un archivo significa que cumple reglas mínimas del servicio. No significa que el libro esté bien.

### Pedir la prueba correcta

Para que una prueba enseñe algo debe parecerse a lo que se venderá: mismo formato, mismo papel, mismo tipo de interior (color o negro), mismo acabado de cubierta, mismo proceso y, si es posible, mismo lugar de fabricación. Una impresión casera encuadernada en la copistería sirve para revisar texto y ritmo de página; no sirve para aprobar color, lomo ni pegado.

Si el servicio tiene varios centros de impresión, el ejemplar que recibas corresponde a uno de ellos. Los de tus lectores pueden salir de otro, con pequeñas diferencias. Si vendes en regiones muy distintas y el libro es delicado, puede valer la pena pedir ejemplares enviados a direcciones de distintas zonas.

Pide al menos **dos ejemplares** cuando el libro sea exigente o vayas a ordenar una cantidad grande. Con uno solo no puedes distinguir un defecto del archivo (aparecerá en todos) de un accidente de fabricación (puede aparecer en uno).

Anota la fecha del pedido, la versión de los archivos y el nombre exacto que les diste. «interior-final-v2-bueno.pdf» no es un sistema. Algo como `cuentos-interior-v03.pdf`, con un registro de qué cambió en cada versión, sí lo es.

### Preparar la revisión

Reserva un rato sin prisa, buena luz (mejor luz de día indirecta), una regla metálica con milímetros, marcadores adhesivos, el teléfono para fotografiar, el PDF abierto para comparar y la especificación escrita: formato, márgenes, número de páginas, papel.

No intentes ver todo a la vez. El ojo que lee el texto no ve el margen; el que mide el margen no ve la errata. Haz **varias pasadas**, cada una con un objetivo.

![Capas de una revisión física que avanzan desde el objeto completo hasta la cubierta, las páginas y finalmente el texto](../../../assets/diagramas/clases/24-18-2.svg)

La figura ordena la revisión de fuera hacia dentro. Se ve que primero se juzga el objeto, luego la cubierta y el lomo, después la página y al final el texto. La razón es económica: un formato o un lomo equivocados obligan a rehacer el archivo y la paginación, así que conviene descubrirlos antes de gastar horas en comas. No vale como orden absoluto: si al abrir ves una errata en el título de portadilla, la anotas, claro, y sigues.

### Primera pasada: el objeto

Sostén el libro cerrado. Comprueba que el **formato** mide lo que pediste. Mira el **corte**: los tres cantos deben ser rectos y limpios, sin páginas que sobresalgan ni esquinas aplastadas. Sopesa: ¿es cómodo para el uso previsto?

Ábrelo por el principio, por la mitad y por el final. ¿Se abre sin forzar? ¿Quiere cerrarse solo? Un libro grueso en tapa blanda con margen interior escaso obliga a apretarlo, y apretarlo lo estropea. Pasa las páginas en abanico: ¿hay alguna suelta, pegada a otra, en blanco cuando no debía, repetida o fuera de orden?

La **encuadernación fresada** pega las hojas al lomo con adhesivo; la **cosida** une cuadernillos con hilo antes de encolar. Las cosidas suelen abrir mejor y resistir más, y no siempre están disponibles bajo demanda. Prueba la resistencia sin destrozar el único ejemplar: abre varias veces por la mitad y observa si aparece una grieta en el adhesivo o se desprende una hoja.

### Segunda pasada: cubierta y lomo

Mira la cubierta a la distancia de una mesa de librería y luego de cerca. ¿El título se lee? ¿Los colores se parecen a lo que esperabas? ¿Las zonas oscuras conservan detalle o son una mancha?

El **lomo** es la prueba de que el cálculo de ancho fue correcto. Si el título del lomo invade la cara delantera o trasera, mide cuánto. Un desplazamiento pequeño es habitual por tolerancia del plegado, y por eso se diseña con margen a ambos lados y sin líneas de color que terminen justo en el pliegue. En libros delgados, muchos servicios no permiten texto en el lomo, y con razón.

Revisa el **código de barras**: que no esté tapado por el diseño, que tenga zona clara alrededor y que un lector (una aplicación sirve como primera comprobación) devuelva el número correcto. Compara ese número con el ISBN de la página de créditos. Que coincidan parece obvio; es un error que ocurre al duplicar un proyecto anterior.

El **acabado** importa: el plastificado mate marca huellas y roces en colores oscuros; el brillante refleja. Deja el libro un día en la mesa y observa si la cubierta se curva.

En tapa dura, revisa además el ajuste de la tripa a las tapas, las guardas, las charnelas (la bisagra entre tapa y lomo) y, si hay sobrecubierta, que las solapas sujeten y el texto de sus pliegues no quede cortado.

### Tercera pasada: la página

Aquí se mide. El **margen interior** es el más traicionero porque parte de él desaparece en la curva del lomo. No midas solo con el libro forzado: ábrelo como lo abriría un lector y observa si tienes que empujar para leer el final o el principio de las líneas. Mide en páginas del comienzo, del centro y del final, pares e impares.

En el caso de Carolina, las páginas centrales tienen un margen interior que, medido plano desde el pliegue, coincide con lo que diseñó; pero la curva se come una porción. El error no está en la imprenta: diseñó un margen que solo funciona en una hoja plana.

Los **márgenes exteriores** deben permitir sostener el libro sin tapar el texto y tolerar pequeñas variaciones de corte. Si el número de página está muy cerca del borde, puede quedar mutilado en algunos ejemplares.

El **sangrado** es la porción de imagen o color que se extiende más allá de la línea de corte para que, aunque la guillotina se desvíe un poco, no quede un filo blanco. Mira cada ilustración a toda página por sus cuatro lados. Si hay filo blanco, falta sangrado o la imagen no llega a él. Si se cortó algo importante, estaba demasiado cerca del borde. La medida exigida la fija cada servicio.

Comprueba las **imágenes**: nitidez, escalones o manchas, detalles perdidos en sombras, dominantes de color. Una imagen puede tener suficientes píxeles y aun así verse apagada en papel sin estucar, que absorbe la tinta. La solución puede ser ajustar el archivo, cambiar de papel o aceptar el carácter del soporte.

Mira también el **traspaso**: en papel fino se transparenta lo impreso al otro lado. Y la coherencia de **folios**, cabeceras, inicios de capítulo y páginas en blanco.

### Color: de la luz a la tinta

El color merece una explicación aparte porque es donde la decepción aparece con más frecuencia. La pantalla produce color sumando luces y puede mostrar tonos muy saturados y brillantes. La imprenta produce color restando: la tinta filtra la luz que refleja el papel. El conjunto de colores que cada medio puede reproducir es distinto, de modo que algunos tonos de la pantalla sencillamente no existen en papel y se sustituyen por el más cercano. Los azules y verdes muy vivos suelen ser los más afectados.

El papel participa. Uno estucado mantiene la tinta en la superficie y da detalle y contraste; uno sin estucar la absorbe, el punto de tinta se expande y las sombras se cierran. Un papel color hueso cambia además los blancos, que dejan de serlo. Y la pantalla desde la que juzgas tiene su propio brillo: si lo tienes muy alto, todo lo impreso te parecerá oscuro.

Para una revisión útil, mira la prueba con luz de día indirecta y no bajo una lámpara amarilla. Compara por parejas concretas: piel de los personajes, zonas en sombra, degradados suaves, colores que se repiten de una página a otra. Pregunta qué función cumple cada imagen. Si la ilustración de un cuento depende de que se distinga un gato en la noche y el gato desaparece, es un defecto mayor, aunque el tono general guste.

En interior en blanco y negro ocurre algo parecido con los grises: dos grises distintos en pantalla pueden imprimirse iguales, y los gráficos que dependen de ese contraste dejan de leerse. Usa además del tono una trama, una etiqueta o una línea distinta.

### Cuarta pasada: texto y sentido

Aunque el manuscrito esté corregido, la maquetación introduce errores: líneas perdidas entre páginas, párrafos repetidos, comillas convertidas en otros signos, cursivas que desaparecieron, caracteres que la fuente no tiene, cortes de palabra mal puestos, índices con números antiguos.

Comprueba sistemáticamente lo que depende de la paginación: índice general, referencias del tipo «véase la página», índice analítico, créditos de imágenes. Si el índice dice que el cuarto cuento empieza en la 45, abre la 45.

Lee en voz alta algunas páginas de distintos puntos. Mira los finales de página: una sola línea de un párrafo aislada al principio o al final (líneas viudas y huérfanas) o una ilustración separada del texto al que acompaña.

Aquí conviene que lea **otra persona** que no haya visto el libro. Quien lo maquetó tiene en la cabeza cómo debe ser y completa lo que falta.

### La tapa dura y los libros especiales

Algunos objetos piden comprobaciones propias. En una tapa dura, apoya el libro cerrado sobre la mesa y mira si las tapas quedan planas y paralelas, o si una se arquea. Abre y cierra varias veces mirando la charnela: no debe crujir de forma alarmante ni rasgarse la guarda. Comprueba que la tripa está centrada entre las cejas, es decir, el borde de la tapa que sobresale respecto de las páginas.

En un libro ilustrado a doble página, comprueba qué parte de la imagen se pierde en el centro. Un rostro partido por el lomo no tiene arreglo en la imprenta; hay que rediseñar la composición. En un cuaderno o un libro de ejercicios, escribe en él: algunos papeles corren la tinta o la dejan pasar, y el lomo encolado puede impedir escribir cerca del centro. En un libro de cocina o un manual de taller, comprueba si se mantiene abierto sobre una mesa.

La regla general es probar el libro **en el uso para el que existe**. Una revisión solo visual aprueba un manual que luego nadie puede consultar con las manos ocupadas.

### Describir un defecto

«El margen está mal» no sirve. Un defecto bien descrito responde: dónde (página o zona), qué se observa, cuánto (medida o proporción), en cuántos ejemplares, qué se esperaba y qué imagen lo muestra. Por ejemplo, ficticio:

> D-04. Páginas pares de la 60 a la 110. Las primeras letras de cada línea quedan en la curva del lomo y obligan a forzar el libro. Margen interior medido: 13 mm. Esperado: lectura cómoda sin forzar. Se repite en los dos ejemplares. Foto: d04-p72.jpg.

Fotografía con luz pareja, una regla visible cuando haya medida y una toma general además del detalle. Las fotos con flash sobre cubierta plastificada no muestran nada.

### Gravedad, causa y decisión

Clasifica cada defecto por **gravedad**. Crítico: impide leer, altera el sentido, incumple una obligación o expone a un problema legal (texto ilegible, páginas faltantes, ISBN equivocado, imagen sin permiso descubierta al verla). Mayor: se nota y perjudica (texto incómodo en el lomo, lomo descentrado de forma evidente, imágenes muy oscuras). Menor: se ve si se busca.

Después busca la **causa**. Hay tres grandes familias. **Archivo o diseño**: se repite idéntico en todos los ejemplares y puedes corregirlo tú. **Proceso o fabricación**: aparece en unos sí y otros no, como manchas, hojas sueltas o cortes torcidos. **Tolerancia**: pequeñas variaciones que el proveedor declara como normales. Lo que es tolerable depende de sus especificaciones publicadas y de lo acordado, así que léelas antes de reclamar.

![Matriz de cuatro cuadrantes que cruza gravedad del defecto y si se repite en todos los ejemplares para decidir la acción](../../../assets/diagramas/clases/24-18-3.svg)

La matriz cruza gravedad y repetición. Lo repetible apunta al origen y se corrige allí; lo aislado se reclama y se comprueba con otra muestra. La conclusión es que la respuesta depende de ambas cosas y no solo de cuánto te molesta. Deja de valer cuando tienes un único ejemplar, porque no sabes si es repetible: en ese caso pide otro o busca en el archivo la causa antes de decidir.

### Un registro que sirva a otra persona

El registro de defectos es un documento de trabajo, y debe poder leerlo quien no estuvo presente. Basta una tabla con columnas fijas: código, versión del archivo, ejemplar, página, descripción, medida, gravedad, causa probable, decisión, responsable, fecha, estado. Los estados pueden ser abierto, corregido sin verificar, verificado y aceptado. La diferencia entre «corregido» y «verificado» es la más útil de todas: la primera dice que alguien cambió algo; la segunda, que alguien comprobó el resultado.

Numera las fotos con el código del defecto y guárdalas en una carpeta junto al informe. No borres defectos cerrados. Cuando prepares el siguiente libro, esa lista es tu mejor lista de revisión, porque recoge tus errores reales y no los genéricos. Con dos o tres libros descubrirás que tienes dos o tres descuidos recurrentes, y podrás prevenirlos en la plantilla de maquetación.

Si trabajas con otra persona, acordad quién decide sobre los desacuerdos. El diseñador puede considerar aceptable un margen que la autora ve incómodo. La pregunta que suele resolverlo es observable: ¿puede un lector leer la línea completa sin forzar el libro?

### Corregir sin romper

Corrige en el **archivo maestro** de maquetación y vuelve a exportar; no retoques el PDF con parches que se perderán en la siguiente versión. Ten presente que casi ningún cambio es local. Aumentar el margen interior reacomoda líneas, puede cambiar el número de páginas, y eso cambia el índice y el **ancho del lomo**, y por tanto la cubierta.

Por eso, después de corregir, vuelve a comprobar: número de páginas, índice y referencias, imágenes en su sitio, cubierta con el nuevo lomo. Comparar el PDF anterior con el nuevo, página a página o con una herramienta de comparación, revela cambios que no buscabas.

¿Hace falta otra prueba física? Si el cambio afecta a la geometría (márgenes, lomo, sangrado, cubierta, papel) o al color, sí. Si corregiste dos erratas sin mover líneas, puede bastar la comprobación en pantalla, y anótalo como decisión consciente.

![Ciclo de control de calidad en el que se pide una prueba física, se revisa con lista, se registran defectos, se corrige y se vuelve a verificar](../../../assets/diagramas/clases/24-18-1.svg)

El ciclo muestra que verificar es parte del trabajo de corregir, no un añadido. Se ve que la vuelta solo termina cuando no quedan defectos críticos ni mayores abiertos. No significa perseguir la perfección sin fin: los menores pueden quedar registrados y aceptados con una razón.

### Cuántos ejemplares mirar en una tirada

No puedes revisar mil libros página a página. La inspección por muestreo consiste en examinar una cantidad de ejemplares elegidos de distintas partes del lote y decidir sobre el conjunto según los defectos hallados. Existen normas que describen planes de muestreo, como la serie ISO 2859; no necesitas aplicarla formalmente en un proyecto pequeño, pero sí respetar su idea: muestra repartida, criterio fijado antes y registro.

Un procedimiento sencillo: abrir todas las cajas, tomar ejemplares de arriba, del medio y del fondo, revisar en ellos cubierta, corte, encuadernación y unas páginas fijas, y decidir de antemano qué hallazgo obliga a revisar la caja entera. Encontrar cero defectos en una muestra no prueba que no haya ninguno; reduce la probabilidad de que haya muchos.

### Reclamar al proveedor

Cuando el defecto es de fabricación, reclama pronto, porque suele haber plazos. Envía el número de pedido, las fotos, la descripción y lo que pides (reemplazo, reembolso, reimpresión). En una tirada, revisa una muestra de varias cajas antes de distribuir y conserva ejemplares defectuosos. Acordar de antemano qué se considera aceptable evita discusiones: una muestra aprobada y firmada sirve de referencia.

### Control después del lanzamiento

La prueba inicial no garantiza los ejemplares futuros, sobre todo bajo demanda. Pide de vez en cuando un ejemplar como lo haría un comprador, atiende los mensajes de lectores con fotos y repite la prueba cuando cambies archivo, papel, proveedor o formato. Lleva un registro de incidencias: si tres personas reportan hojas sueltas, ya no es un accidente.

### El calendario de las pruebas

La calidad necesita días, y los días se pierden sin que se note. Una ronda completa suma la preparación de archivos, la revisión automática del servicio, la fabricación, el envío, tu revisión, las correcciones y la nueva carga. Si el envío llega desde otro país, la parte que no controlas puede ser la más larga.

Planifica hacia atrás desde la fecha de salida. Supón, con cifras ficticias, que cada ronda te toma tres semanas y que quieres margen para dos. Si presentas el libro el primero de un mes, los archivos deberían estar listos unas siete u ocho semanas antes, contando una semana de holgura. Si ese plazo no cabe, es preferible mover la presentación o anunciarla sin prometer ejemplares que aprobar sin mirar.

No anuncies preventas con fecha de entrega antes de haber visto la primera prueba. Es la fuente más común de la presión que lleva a aprobar defectos conocidos.

### Legibilidad y accesibilidad en papel

Aprobar un libro incluye preguntarse quién podrá leerlo. Cuerpo de letra muy pequeño, gris claro sobre blanco, líneas larguísimas o texto sobre una ilustración cansan a muchos lectores y excluyen a algunos. Pide a una persona de más edad o con visión reducida que lea dos páginas y observa. Una edición digital accesible complementa, no corrige, un papel difícil.

## Ejemplo guiado

Todo es ficticio.

**Antes.** Carolina hojea la prueba cinco minutos, ve la cubierta bonita y escribe a un amigo: «Quedó perfecto, salvo que algo del medio se lee raro. Publico y luego veo».

**Paso 1: segunda muestra.** Antes de tocar nada pide otro ejemplar.

**Paso 2: cuatro pasadas.** Anota:

| Código | Hallazgo | Gravedad | Causa probable |
| --- | --- | --- | --- |
| D-01 | Cubierta curvada tras un día | Menor | Humedad o proceso |
| D-02 | Filo blanco en la base de una ilustración | Mayor | Imagen sin sangrado suficiente |
| D-03 | Índice indica la 45; el cuento empieza en la 47 | Crítico | Índice sin actualizar |
| D-04 | Texto hundido en el lomo, páginas centrales | Mayor | Margen interior insuficiente |
| D-05 | Mancha en una página de un solo ejemplar | Menor | Fabricación |

**Paso 3: decisiones.** D-02, D-03 y D-04 se corrigen en el archivo. D-05 se registra. D-01 se vigila en el segundo ejemplar.

**Paso 4: corrección.** Aumenta el margen interior y reduce ligeramente el exterior para conservar el ancho de línea. Regenera el índice desde los estilos. Extiende las tres ilustraciones hasta el sangrado.

**Paso 5: efectos.** El libro pasa de 132 a 136 páginas. Recalcula el lomo con la herramienta del servicio y ajusta la cubierta. Compara los dos PDF y descubre que una ilustración quedó ahora en página par y separada de su cuento. La reubica.

**Paso 6: nueva prueba.** Como cambió la geometría, pide otra.

**Después.**

> Prueba 2, archivos v03. D-02, D-03 y D-04 verificados en el ejemplar. D-01: la cubierta se mantiene plana tras tres días. D-05 no se repite. Queda un desplazamiento leve del título de lomo, dentro de lo que el proveedor describe como variación; aceptado. Aprobado para venta.

El informe no afirma que todos los ejemplares serán iguales. Afirma qué se comprobó, en qué versión y con qué resultado.

**Lo que aprendió para el siguiente.** Carolina añade a su plantilla un margen interior mayor para libros de más de cien páginas, un estilo de título que alimenta el índice automáticamente y una guía que marca el sangrado. En el calendario de su próximo libro reserva dos rondas de prueba con el tiempo de envío incluido. También anota que la segunda lectura la hizo un vecino que no conocía los cuentos y que fue él quien vio que una ilustración mostraba un perro donde el texto hablaba de un zorro. Ni el visor ni ella lo habrían señalado: para ambos, la imagen estaba en su sitio.

### Segundo caso: defecto de lote

Luis, personaje inventado, recibe 150 ejemplares de imprenta. Abre una caja y todo está bien. Antes de repartir, abre ejemplares de cada caja y en una encuentra doce con las últimas hojas mal pegadas. Separa la caja, fotografía, revisa las demás, escribe a la imprenta el mismo día citando la muestra aprobada. Si hubiera repartido primero, no habría podido saber cuántos estaban afectados ni dónde estaban.

## Práctica

**Materiales:** un libro impreso (puede ser una prueba tuya o cualquiera de tu estantería para ensayar el método), regla en milímetros, teléfono, marcadores, hoja de registro.

**Tiempo estimado:** dos horas y media.

1. **Especificación (15 minutos).** En `especificacion.md`, lo que el libro debería ser. Si usas uno ajeno, anota lo que puedes observar.
2. **Lista de revisión (20 minutos).** Escribe `lista-qa.md` con las cuatro pasadas y criterios observables.
3. **Revisión (60 minutos).** Recorre el libro. Mide márgenes en seis páginas y sangrado en tres imágenes.
4. **Registro (30 minutos).** En `informe-prueba.md`: tabla de defectos con código, ubicación, descripción, medida, gravedad, causa y foto.
5. **Decisión (15 minutos).** Para cada uno: corregir, reclamar o aceptar, con razón.
6. **Verificación (variable).** Si es tu libro, corrige, compara versiones y registra el resultado.

**Entregables:** `especificacion.md`, `lista-qa.md`, `informe-prueba.md` y la carpeta de fotos.

## Ejercicios

### 1. Describe mejor

Reescribe «las fotos se ven feas» como un defecto registrable.

**Criterio de aceptación:** incluye página, observación, comparación con lo esperado y foto propuesta.

**Solución comentada:** por ejemplo, «páginas 12 a 15: en las fotos 2 y 3 no se distinguen los rostros en las zonas de sombra, que en el archivo sí se ven». Ahora se puede buscar la causa.

### 2. Archivo o proceso

Clasifica: un filo blanco en la misma página de tres ejemplares; una página arrugada en uno; el título del lomo desplazado de forma distinta en cada uno.

**Criterio de aceptación:** justificas cada clasificación.

**Solución:** archivo o diseño; fabricación; variación de proceso, que será reclamable si supera lo acordado.

### 3. Efecto en cadena

Lista todo lo que hay que volver a comprobar si cambias el cuerpo de letra.

**Criterio de aceptación:** al menos seis elementos, incluidos lomo y cubierta.

**Pista:** sigue la pregunta «¿qué depende de la paginación?».

### 4. Mide un libro que te guste

Mide márgenes interior y exterior de dos libros de distinto grosor y describe cómo se leen.

**Criterio de aceptación:** dos tablas de medidas y una observación sobre la relación entre grosor y margen interior.

### 5. Reclamación

Redacta un mensaje a un proveedor por hojas desprendidas en 8 de 100 ejemplares (cifras ficticias).

**Criterio de aceptación:** pedido, hecho, cantidad, evidencia, referencia a lo acordado y solución solicitada, sin adjetivos agresivos.

### 6. Criterio de muestreo

Recibes 200 ejemplares en ocho cajas (cifra ficticia). Describe qué revisarás antes de repartirlos.

**Criterio de aceptación:** dices cuántos ejemplares por caja y de qué posición, qué miras en cada uno, qué hallazgo amplía la revisión y cómo lo registras.

**Solución comentada:** por ejemplo, tres por caja, de posiciones distintas, con revisión de cubierta, corte, pegado y seis páginas fijas; ante un defecto mayor, se revisa la caja completa. La cifra es una decisión proporcional al riesgo, no una garantía estadística.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Texto hundido en el lomo | Margen diseñado para página plana | Aumentar margen interior y probar |
| Filos blancos | Imagen sin sangrado | Extender hasta el sangrado exigido |
| Índice desfasado | Escrito a mano o sin actualizar | Generarlo y comprobarlo en la prueba |
| Lomo descentrado tras cambios | Cubierta no recalculada | Recalcular con las páginas finales |
| Defecto visto tarde | Revisión de una sola pasada | Pasadas separadas y segundo lector |
| Se aprueba sin prueba por prisa | Calendario sin holgura | Reservar tiempo para dos rondas |

El más caro es aprobar sin ver el objeto. El más frecuente después de una corrección es no revisar lo que la corrección movió. Planifica en el calendario al menos dos rondas de prueba, incluyendo envíos; si la primera sale perfecta, habrás ganado unos días.

## Autoevaluación

**1. ¿Qué no puede mostrar un visor en pantalla?**

<details><summary>Respuesta</summary>

La curva del lomo, el comportamiento de la tinta en el papel, la resistencia de la encuadernación, el peso, la curvatura de la cubierta y las variaciones de corte.

</details>

**2. ¿Por qué pedir dos ejemplares?**

<details><summary>Respuesta</summary>

Para distinguir lo que se repite (probablemente archivo o diseño) de lo aislado (probablemente fabricación). Con uno solo la causa queda abierta.

</details>

**3. ¿Qué es el sangrado y para qué sirve?**

<details><summary>Respuesta</summary>

La extensión de imagen o color más allá del corte, para absorber la tolerancia de la guillotina y evitar filos blancos.

</details>

**4. ¿Por qué cambiar el margen puede obligar a rehacer la cubierta?**

<details><summary>Respuesta</summary>

Porque puede cambiar el número de páginas, y el ancho del lomo depende de él y del papel.

</details>

**5. ¿Cuándo basta revisar en pantalla tras corregir?**

<details><summary>Respuesta</summary>

Cuando el cambio es puntual y no mueve líneas ni geometría, como una errata que no altera el salto de página. Conviene registrarlo como decisión.

</details>

**6. ¿Qué distingue un defecto crítico de uno mayor?**

<details><summary>Respuesta</summary>

El crítico impide leer, cambia el sentido, incumple una obligación o expone legalmente. El mayor perjudica visiblemente la experiencia sin llegar a eso.

</details>

**7. ¿Qué haces si un lector reporta una hoja suelta?**

<details><summary>Respuesta</summary>

Pedir foto y datos de compra, gestionar el reemplazo por el canal correspondiente, registrar la incidencia y vigilar si se repite; si se repite, informar al proveedor.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Prueba física | Proof copy | Ejemplar fabricado para revisar antes de vender |
| Control de calidad | Quality assurance | Procedimientos para comprobar y sostener la calidad |
| Sangrado | Bleed | Extensión de color o imagen más allá del corte |
| Margen interior | Gutter margin | Margen junto al lomo |
| Lomo | Spine | Canto encuadernado del libro |
| Tolerancia | Tolerance | Variación admitida respecto de la medida prevista |
| Encuadernación fresada | Perfect binding | Hojas unidas al lomo con adhesivo |
| Traspaso | Show-through | Impresión del reverso visible a través del papel |
| Líneas viudas y huérfanas | Widows and orphans | Líneas de un párrafo aisladas al inicio o final de página |

## Evidencia y criterio de aceptación

**Artefacto:** `informe-prueba.md` con fotografías, defectos y correcciones aplicadas.

- [ ] Versión de archivos, fecha y proveedor de la prueba.
- [ ] Cuatro pasadas realizadas.
- [ ] Cada defecto con ubicación, descripción, gravedad, causa y foto.
- [ ] Decisión para cada uno.
- [ ] Correcciones verificadas y efectos secundarios comprobados.
- [ ] Declaración de aprobado o no aprobado, con lo que queda aceptado.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Opiniones generales sin fotos ni ubicación |
| Suficiente | Defectos registrados y corregidos con verificación |
| Sólido | Además, causas distinguidas, muestras comparadas y seguimiento previsto |

## Límites

No se desarrolla la gestión profesional del color ni las pruebas de preimpresión con perfiles, que requieren equipo y formación específicos. Las medidas de sangrado y márgenes y las tolerancias las fija cada proveedor y cambian: verificar vigencia. Los plazos y derechos de reclamación dependen del contrato y de la ley aplicable; no es asesoría legal.

Si usas herramientas de inteligencia artificial para comparar versiones o revisar texto, no sustituyen la revisión del objeto y deben declararse. Accesibilidad: el control de calidad debe incluir la legibilidad para distintos lectores. Derechos: aprobar la prueba es un buen momento para confirmar que cada imagen impresa tiene permiso.

### Preguntas frecuentes

**¿Puedo aprobar solo con la vista previa si el libro es puro texto?** Puedes, y asumes un riesgo. Un libro simple tiene menos que revisar, no nada.

**¿Las copias de prueba sirven para reseñas?** Depende de las condiciones del servicio; las marcadas como no vendibles no son ejemplares comerciales. Léelas.

**¿Cuántas rondas son normales?** Las necesarias para cerrar lo crítico y lo mayor. Planifica al menos dos.

## Fuentes

- Amazon Kindle Direct Publishing, ayuda oficial sobre pruebas impresas, márgenes, sangrado y cubierta. Qué respalda: requisitos del servicio. (verificada: https://kdp.amazon.com/en_US/help/topic/GVBQ3CMEQW3W2VL6 , https://kdp.amazon.com/en_US/help/topic/G201953020; consultada el 2026-12-25).
- IngramSpark, guía oficial de creación de archivos. Qué respalda: especificaciones y revisión de ejemplares. (verificada: https://www.ingramspark.com/hubfs/downloads/file-creation-guide.pdf; consultada el 2026-12-25).
- ISO 12647, control de procesos de reproducción gráfica. Qué respalda: que el color y la reproducción admiten especificación y medición. (oficial; ficha confirmada: https://committee.iso.org/standard/57816.html , https://committee.iso.org/standard/57833.html; consultada el 2026-12-25; contenido no consultado; las fichas respaldan la atribución general).
- ISO 2859, procedimientos de muestreo para inspección por atributos. Qué respalda: la revisión de lotes mediante muestras. (oficial; ficha confirmada: https://committee.iso.org/standard/1141.html; consultada el 2026-12-25; contenido no consultado; la parte 1 de 1999 figura retirada y sustituida por ISO 2859-1:2026).
- Robert Bringhurst, The Elements of Typographic Style, Hartley & Marks. Qué respalda: proporciones de página, márgenes y legibilidad. (ficha confirmada: https://lccn.loc.gov/2004053913; consultada el 2026-12-25; contenido no consultado).

## Conexiones y siguiente paso

Se apoya en Paperback y POD, Hardcover y POD y POD versus tirada, y alimenta la Auditoría prepublicación, donde el informe de prueba será una de las condiciones de salida. También conversa con el bloque de software y producción editorial para prevenir en el archivo lo que aquí detectas en el papel.

El siguiente paso es Territorios e idiomas. Con un libro que ya resiste la mirada de cerca, toca decidir dónde se venderá, en qué moneda, con qué derechos y en qué variedad de la lengua.

---

<div align="center">

**[← Clase 24.17](../../24/17/README.md) · [📘 Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.19 →](../../24/19/README.md)**

[⏮ Bloque 23](../../../partes/23-premios-literarios-certamenes-internacionales-y-oportunidade.md) · [Bloque 25 ⏭](../../../partes/25-software-y-produccion-editorial.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
