<div align="center">

# 📗 Clase 24.14 — Adobe InDesign

**Bloque 24 · Software y producción editorial · clase 14 de 29**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 24.13](../../24/13/README.md) · [📘 Bloque 24](../../../partes/24-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.15 →](../../24/15/README.md)**

[⏮ Bloque 23](../../../partes/23-autopublicacion-y-plataformas-online.md) · [Bloque 25 ⏭](../../../partes/25-tipografia-diseno-y-produccion-fisica.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Jefe/a de proyectos editoriales](../../../roles/jefe-proyectos-editoriales.md) · [Diseñador/a editorial y maquetador/a](../../../roles/disenador-editorial-maquetador.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Director/a de audiolibro y productor/a de audio](../../../roles/director-produccion-audio.md)

## Antes de empezar

Has trabajado con estilos en un procesador, has maquetado con herramientas guiadas y has visto dónde se quedan cortas. Ahora entras en un programa de maquetación profesional, donde casi todo se puede decidir. Conviene que recuerdes tres ideas: un estilo describe la función de un elemento, hay una fuente única de contenido y un archivo no está terminado hasta que lo has revisado fuera del programa que lo creó.

El caso conductor es ficticio. La pequeña editorial Orilla Norte prepara un libro de ensayo, «Cartografías de la espera», de Daniel Rivas: ocho capítulos, notas al pie, doce fotografías en blanco y negro, dos tablas y un índice de nombres. Te encargan preparar una maqueta de muestra de ocho páginas que sirva para aprobar el diseño antes de componer el libro completo. Esa muestra debe incluir una apertura de capítulo, páginas de texto corrido con notas, una página con imagen y otra con tabla.

Vas a producir la maqueta con páginas maestras y estilos, un PDF conforme a una norma de intercambio para imprenta y un informe de la comprobación previa, lo que en el oficio se llama **preflight**.

InDesign es un producto comercial de Adobe que se ha ofrecido por suscripción. La página oficial, consultada el 2026-12-25, lo vende por suscripción. Sus condiciones, sus precios, los nombres de sus menús y sus funciones cambian, y no se reproducen aquí. Revisa la documentación oficial antes de contratar nada y anota la fecha de consulta. Si no tienes acceso, haz el taller con otra herramienta de maquetación que ofrezca los mismos conceptos, que son lo que se evalúa.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar la herencia entre documento, página maestra, marco y estilo.
2. Crear un documento a partir de especificaciones de imprenta consultadas y fechadas.
3. Definir estilos de párrafo y de carácter que gobiernen todo el texto sin ajustes manuales.
4. Hacer fluir un texto largo por marcos enlazados y colocar imágenes vinculadas.
5. Ejecutar una comprobación previa e interpretar sus avisos, incluidos los que no detecta.
6. Exportar un PDF para imprenta y entender qué exige la variante elegida.
7. Preparar la maqueta para una exportación a EPUB con orden de lectura coherente.

## Por qué importa

Un libro de ensayo con notas, imágenes y tablas tiene demasiadas piezas para resolverlas página a página. Cambia una nota y se mueven tres páginas. La editorial pide un cuerpo mayor y hay que reajustar ochenta títulos. La imprenta rechaza el archivo porque una fotografía está en un espacio de color que no admite. Un programa de maquetación existe para que esos cambios se hagan una sola vez, en el lugar correcto, y se propaguen.

Esa promesa solo se cumple si la maqueta está bien construida. Un documento de InDesign lleno de cajas sueltas y formatos aplicados a mano es tan frágil como un documento de oficina desordenado, y más difícil de arreglar porque parece profesional.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Páginas maestras | Elementos definidos una vez y heredados | Consistencia de folios, cabeceras y márgenes |
| Estilos | Reglas con nombre, con herencia entre ellas | Permiten cambiar el diseño sin recorrer el libro |
| Marcos enlazados | El texto fluye de un contenedor al siguiente | Los cambios se recolocan solos |
| Vínculos | La imagen se referencia, no se copia dentro | Hay que controlar el archivo real y su estado |
| Preflight y PDF/X | Reglas automáticas y una norma de intercambio | Reducen rechazos, no sustituyen la revisión |

## La idea, paso a paso

### Qué distingue a un maquetador

Un procesador de texto piensa en un **flujo continuo**: escribes y las páginas aparecen detrás. Un maquetador piensa en **objetos colocados sobre páginas**: marcos de texto, marcos de imagen, líneas, formas. El texto vive dentro de marcos y los marcos viven en páginas. Tú decides dónde está cada contenedor y cómo se comporta lo que contiene.

Esa diferencia explica las dos caras del programa. Puedes hacer un diseño que un procesador no permite: una foto que ocupa dos páginas, un texto que rodea una figura, una columna de notas marginales. Pero nada se coloca solo si no se lo has indicado. La libertad es responsabilidad.

![Cuatro niveles anidados de una maqueta: el documento, la página maestra, el marco y el texto con estilos, cada uno dentro del anterior](../../../assets/diagramas/clases/24-14-1.svg)

La figura muestra la jerarquía que da sentido a todo lo que sigue. Cada nivel hereda del que lo contiene, de modo que la pregunta ante cualquier problema es en qué nivel debe resolverse. Si el folio está mal en todas las páginas, el arreglo está en la maestra, no en cada página. Si todas las citas se ven mal, está en el estilo. La figura simplifica: en la práctica hay capas, estilos de objeto, de tabla y de celda que no aparecen en ella.

### Antes de abrir el programa: las especificaciones

El primer paso no se hace en InDesign. Se hace preguntando. Necesitas saber el tamaño final de página, si el interior es en negro o en color, qué papel se usará, cuánta **sangre** pide la imprenta, qué variante de PDF acepta, qué perfil de color y cuál es el margen mínimo interior. La sangre es la franja que se imprime por fuera de la línea de corte para que, si la guillotina se desvía un poco, no aparezca un filete blanco.

Esas respuestas dependen de la imprenta o del servicio y cambian. Pídelas por escrito o anota la página consultada con su fecha. Un valor frecuente de sangre es de tres milímetros, pero no lo uses por costumbre: usa el que te den.

Para la edición digital necesitas saber otra cosa: en qué tiendas se distribuirá, qué formato aceptan y si hay requisitos de accesibilidad que cumplir. En algunos mercados existen obligaciones legales sobre accesibilidad de libros digitales; cuáles se aplican depende de la ley del lugar y conviene consultarlo, porque esto no es asesoría legal.

Con las respuestas en la mano, creas el documento: tamaño de página, páginas enfrentadas, márgenes, número de columnas y sangre. Comprueba las unidades. Un documento creado en una unidad equivocada o con el tamaño de la sangre sumado al de la página produce un libro entero mal dimensionado.

### Páginas maestras

Una **página maestra** es una plantilla de página. En versiones recientes del programa Adobe usa otra denominación, como páginas principales o de origen según el idioma, así que verifica el nombre en la tuya. Lo que pongas en ella aparece en todas las páginas a las que se aplica: el marcador de folio, la cabecera, una línea decorativa, los marcos base.

Para «Cartografías de la espera» harían falta al menos tres: una para páginas de texto corriente, con autor en la izquierda y título del capítulo en la derecha; una para la apertura de capítulo, sin cabecera y quizá con el folio abajo; y una vacía para páginas en blanco. Puedes basar una maestra en otra, de modo que la de apertura herede los márgenes de la general y solo cambie lo necesario.

Dos detalles evitan problemas. El folio se escribe con el **marcador automático** de número de página, no tecleando un número. Y la cabecera con el título del capítulo puede tomarse automáticamente del texto mediante **variables de texto** que leen el párrafo con cierto estilo. Si la tecleas a mano en cada capítulo, un cambio de título te obligará a buscar todas las copias.

**Contraejemplo.** Alguien coloca el folio a mano, como texto, en cada página, porque la primera maqueta solo tenía cuatro. Cuando el libro llega a doscientas y se insertan dos páginas al principio, todos los números están mal.

### Estilos de párrafo y de carácter

Ya conoces los estilos, y aquí se vuelven más potentes. Un **estilo de párrafo** reúne letra, tamaño, interlínea, sangrías, espacio antes y después, alineación, partición y opciones de separación entre páginas. Un **estilo de carácter** se aplica a parte de un párrafo: una cursiva de título de obra, una versalita.

Los estilos pueden basarse en otros. Si «Texto sin sangría» se basa en «Texto base» y solo cambia la sangría, al modificar la letra del base cambia en los dos. Es herencia útil, y también una fuente de sorpresas si no sabes de quién depende cada uno.

Define el juego antes de colocar el texto largo. Para el ensayo bastarían: texto base, primer párrafo, título de capítulo, número de capítulo, epígrafe, cita en bloque, nota al pie, pie de foto, encabezado de tabla, celda de tabla, cabecera, folio e índice. Cada uno tiene una función. No crees «Texto base copia 3».

La **interlínea** y la **rejilla base** merecen atención. Si las líneas de dos páginas enfrentadas no quedan a la misma altura, el ojo lo nota. Alinear el texto a una rejilla de líneas base lo resuelve, a cambio de que todos los espacios verticales deban ser múltiplos de la interlínea. Es una disciplina que conviene decidir al principio.

La **partición y justificación** se configura en el estilo: cuántas letras como mínimo antes y después del guion, cuántos guiones seguidos, cuánto puede abrirse o cerrarse el espacio entre palabras. Declara el idioma correcto en el estilo, porque el diccionario de partición depende de él. Una palabra en otro idioma puede llevar un estilo de carácter con su propio idioma para que no se corte mal.

Hay dos recursos que ahorran mucho: los **estilos anidados**, que aplican un estilo de carácter automáticamente a la primera palabra o hasta cierto signo, y los estilos basados en patrones de búsqueda, conocidos como estilos **GREP**, que aplican formato donde encuentran un patrón. Sirven, por ejemplo, para que una sigla salga siempre en versalitas. Úsalos con prueba: un patrón demasiado amplio formatea lo que no querías.

### Colocar texto y enlazar marcos

El texto se importa desde el archivo del procesador con la orden de colocar. En las opciones de importación puedes decidir qué se conserva: estilos, formato local, saltos. Lo recomendable es conservar los estilos y **mapearlos**, es decir, indicar que el estilo «Heading 1» del original corresponde a «Título de capítulo» de la maqueta. Así las cursivas y las notas llegan, y el formato decorativo del original no contamina.

Los **marcos enlazados** forman una cadena. Cuando un marco se llena, el texto sigue en el siguiente. El programa indica con un aviso visible que queda texto sin colocar al final de la cadena; a ese texto se le suele llamar **texto desbordado**. Es uno de los errores más graves porque no se ve en el PDF: simplemente falta el final.

Un capítulo puede vivir en un documento propio y los documentos reunirse en un **libro**, una función que sincroniza estilos y numeración. Para una obra larga con varios colaboradores ayuda; para una muestra de ocho páginas sobra.

Para los ajustes finos tienes opciones de separación: mantener un título con el párrafo siguiente, evitar que una sola línea quede al principio o al final de una página, forzar que un título de capítulo empiece en página impar. Define esas reglas en el estilo, no con saltos manuales.

### Notas, tablas e índice

Las **notas al pie** se numeran solas y se colocan al pie del marco donde está su llamada. Configura su estilo, la separación y si la numeración reinicia en cada capítulo. Si una nota es muy larga puede partirse entre páginas; decide si lo toleras.

Las **tablas** viven dentro de un marco de texto. Define estilos de tabla y de celda, marca la fila de encabezado como tal para que se repita si la tabla continúa y para que la estructura llegue a las exportaciones. Una tabla hecha con tabuladores parece una tabla y no lo es.

El **índice** de nombres se construye con marcadores en el texto, no escribiendo los números de página a mano. Las páginas cambian hasta el último día. El índice se genera al final y se regenera si algo se mueve. La selección de entradas es un trabajo intelectual que el programa no hace.

La **tabla de contenido** se genera a partir de los estilos de título. Si un título no usa el estilo, no aparece. Otra vez la estructura declarada.

### Imágenes vinculadas

Al colocar una imagen, InDesign guarda por defecto un **vínculo** al archivo y muestra una vista de resolución reducida. El archivo real sigue fuera. Si lo mueves, renombras o modificas, el programa lo señala como ausente o desactualizado. El panel de vínculos es el inventario de las imágenes del libro.

Fíjate en dos valores que suele mostrar: la **resolución real** del archivo y la **resolución efectiva**, que es la que resulta después de escalarlo en la página. Una foto de buena resolución ampliada al doble tiene la mitad de resolución efectiva. La que importa para imprimir es la efectiva.

No estires una imagen de manera no proporcional. Mantén las proporciones y recorta con el marco. Y coloca imágenes con su derecho de uso ya resuelto: en la ficha de cada una debe constar quién la hizo, con qué permiso y cómo debe citarse.

### Preflight: comprobar antes de entregar

El **preflight** es una comprobación automática contra un perfil de reglas: fuentes ausentes, texto desbordado, vínculos rotos, resolución por debajo de un mínimo, espacios de color no permitidos, objetos sin sangre suficiente. El programa trae un perfil básico y permite crear perfiles a medida.

El perfil básico detecta poco. Crea uno con los requisitos de tu imprenta. Aun así, ningún preflight sabe si la foto correcta está en el sitio correcto, si un pie dice la verdad, si una línea ha quedado fea o si falta un párrafo que nunca se importó. **Cero errores significa que se cumplen las reglas comprobadas, nada más.**

Para recoger el trabajo existe la función de **empaquetar**, que reúne documento, fuentes permitidas por su licencia, imágenes vinculadas y un informe. Sirve para archivar o entregar. Revisa la licencia de las fuentes antes de enviar copias a terceros.

### Exportar para imprenta: PDF/X

**PDF/X** es una familia de normas ISO que restringe el PDF para intercambio en artes gráficas. Exige, entre otras cosas, que las fuentes estén incrustadas y que se declare la condición de impresión prevista. Las variantes difieren: PDF/X-1a, más antigua y restrictiva, trabaja con colores de cuatricromía y tintas planas y no admite transparencias activas; PDF/X-4 admite transparencias y gestión de color más flexible. Cuál usar lo decide la imprenta, no tu preferencia.

Al exportar, activa la sangre si el libro la requiere, incluye las marcas de corte solo si las piden y comprueba el perfil de salida. Después abre el PDF en un visor, mira el número de páginas, el tamaño, las fuentes incrustadas y las primeras y últimas páginas. Si dispones de herramientas de verificación de PDF, valida la conformidad.

### Exportar a EPUB

Desde la misma maqueta se puede exportar un EPUB reajustable, pero no sale bueno por accidente. El programa necesita saber el **orden de lectura**, que puede derivar de la disposición de las páginas o de un panel de artículos; qué etiqueta HTML corresponde a cada estilo de párrafo; dónde empieza cada archivo; y qué texto alternativo lleva cada imagen.

Configura el mapeo de etiquetas en los estilos: el título de capítulo como encabezado de primer nivel, la cita como cita en bloque, la lista como lista. Ancla las imágenes dentro del flujo de texto en el punto donde deben aparecer. Las cabeceras y los folios no deben pasar al EPUB, porque en un libro reajustable no tienen sentido.

![Comparación de lo que InDesign debe entregar en un PDF para imprenta y en un EPUB reajustable desde la misma maqueta](../../../assets/diagramas/clases/24-14-3.svg)

La comparación recuerda que son dos entregables con exigencias distintas aunque salgan del mismo documento. Una página impecable en PDF puede producir un EPUB con las notas al final de todo, las fotos agrupadas o los títulos sin jerarquía. La comparación no contempla el EPUB de diseño fijo, que conserva la página y tiene sus propias limitaciones.

### El orden de trabajo y las correcciones

Con los conceptos a la vista, conviene ordenarlos en el tiempo. Muchos problemas de una maqueta no vienen de desconocer una función, sino de haberla usado tarde.

![Seis pasos en secuencia: definir especificaciones, crear documento y maestras, definir estilos, colocar texto e imágenes, ajustar y verificar, y exportar](../../../assets/diagramas/clases/24-14-2.svg)

La secuencia pone las especificaciones y los estilos antes del texto largo porque son las decisiones que más cuesta cambiar después. El penúltimo paso no es el final: tras exportar se abre el archivo fuera del programa, y lo que se descubra allí devuelve el trabajo a un paso anterior. La figura es lineal para que se lea bien, pero en la práctica hay vueltas, sobre todo entre ajustar y colocar.

Las correcciones de texto llegan cuando la maqueta ya existe. Decide quién es dueño del texto a partir de ese momento. Lo habitual es que, una vez maquetado, **las correcciones se hagan en la maqueta** y el archivo del procesador quede como antecedente. Si el autor sigue cambiando su documento, habrá que volver a colocar y se perderán los ajustes. Comunícalo con claridad: se entrega un PDF, se marca sobre él y una persona integra.

Para que los ajustes finos no se conviertan en trampas, hazlos al final y de atrás hacia delante solo cuando sea necesario. Un salto forzado colocado para cuadrar la página 12 estorbará cuando entre una línea nueva en la página 9. Si tienes que forzar algo, usa opciones de separación en el párrafo y anota el caso.

La orden de **buscar y cambiar** es poderosa y peligrosa a la vez. Puede buscar texto, patrones GREP, glifos y formatos. Antes de un cambio global, busca primero y revisa algunos resultados; guarda una copia del documento; y después comprueba una muestra. Un patrón que elimina dobles espacios es seguro. Uno que sustituye guiones por rayas no lo es, porque hay guiones de palabras compuestas, de intervalos y de cortes que deben quedarse.

Antes de dar la maqueta por cerrada, haz una lectura en papel o en pantalla a página completa dedicada solo a la forma. No leas el contenido: mira huecos, líneas sueltas, columnas descuadradas, pies separados de su imagen, tablas cortadas. Leer para entender y mirar para maquetar son tareas distintas y, hechas a la vez, ambas salen peor.

Archiva también la historia. Guarda la versión del programa, el perfil de preflight, las fuentes usadas con su licencia y el PDF que se envió a imprenta, con un nombre que incluya la fecha. Cuando haya una reimpresión, necesitarás saber cuál fue exactamente el archivo que se imprimió, no el último que abriste.

### Coste y complejidad

La interfaz es amplia y se aprende por capas. No intentes aprenderlo todo: aprende lo que tu libro pide. El coste económico depende del plan vigente, que debes consultar, y se justifica con el volumen de trabajo y con la necesidad de intercambiar archivos con quienes usan la misma herramienta. Para un solo libro de texto corrido, casi siempre hay opciones más baratas. Para una editorial que compone varios títulos ilustrados, la situación es otra.

Considera también la compatibilidad hacia atrás. Un documento guardado en una versión nueva puede no abrirse en una anterior; existe un formato de intercambio, IDML, que ayuda a pasar entre versiones y hacia algunos programas, con pérdidas posibles que hay que revisar.

## Ejemplo guiado

El caso es inventado. Se compone la muestra de «Cartografías de la espera».

**Paso 1. Especificaciones.** La imprenta ficticia responde: corte de 140 por 215 milímetros, interior en negro, sangre de 3 milímetros, PDF/X-4, margen interior mínimo indicado para menos de trescientas páginas. Se archiva el correo con su fecha.

**Paso 2. Documento y maestras.** Páginas enfrentadas, márgenes con el interior más ancho que el exterior. Maestra «Texto» con folio automático y cabeceras; maestra «Apertura» basada en la anterior, sin cabecera.

**Paso 3. Estilos.** Se crean doce. Fragmento de muestra del original, escrito para este ejemplo:

> Esperar no es estar quieto. Quien aguarda en un andén ordena mentalmente las horas, calcula, se corrige.
>
> La sala de un consultorio tiene su propia geografía: la silla junto a la puerta, la que mira al reloj, la que nadie quiere.

El primer párrafo recibe «Primer párrafo», sin sangría; el segundo, «Texto base».

**Paso 4. Colocación.** Se importa el capítulo y se mapean estilos. Aparecen dos títulos de sección que en el original estaban en negrita manual; llegan como texto base. Se corrigen en el original y se vuelve a colocar, para no arreglarlo solo en la maqueta.

**Paso 5. Imagen.** La foto del andén tiene buena resolución real, pero al ampliarla a página completa la resolución efectiva cae por debajo del mínimo del perfil. Opciones: usarla a media página o pedir el archivo original mayor. Daniel envía el original y se sustituye el vínculo.

**Paso 6. Tabla.** La tabla de tiempos de espera tiene cinco columnas. Con el ancho disponible los encabezados se parten. Se reduce el cuerpo de la tabla un punto y se abrevian dos encabezados, explicando la abreviatura en una nota de tabla.

**Paso 7. Preflight.** El perfil propio marca un texto desbordado en la última página, que no se veía, y una fuente ausente en un pie importado. Se agrega una página y se sustituye la fuente por la del estilo.

**Paso 8. Exportación y revisión.** Se exporta PDF/X-4 con sangre. Al abrirlo, la cabecera de la apertura no aparece, como debía; una línea de una nota se parte entre dos páginas. Se ajusta el interlineado de notas y se reexporta. Se guarda el informe con la lista de avisos resueltos y pendientes.

**Antes y después.** Antes: cuatro cajas de texto independientes, folios tecleados y una foto incrustada sin referencia. Después: una cadena de marcos, folios automáticos y vínculos controlados. El aspecto puede ser idéntico. La diferencia se ve al cambiar el cuerpo de letra: en la segunda, el libro se recompone; en la primera, se rompe.

## Práctica

**Materiales.** El texto de prueba del bloque, dos imágenes propias o de licencia libre con su ficha, InDesign u otra herramienta de maquetación a la que tengas acceso legítimo y un visor de PDF.

**Tiempo estimado.** Unas cuatro horas.

1. **Especificaciones (30 minutos).** Elige un servicio de impresión real o uno ficticio declarado. Anota en `especificaciones.md` tamaño, sangre, color, PDF exigido y fecha.
2. **Documento y maestras (40 minutos).** Crea dos maestras como mínimo, con folio automático.
3. **Estilos (40 minutos).** Define al menos ocho estilos de párrafo y dos de carácter. Documenta de cuál depende cada uno.
4. **Contenido (60 minutos).** Coloca el texto en ocho páginas con marcos enlazados, una imagen, una tabla y una nota.
5. **Perfil y preflight (30 minutos).** Crea un perfil con tus reglas, ejecútalo y guarda el informe `preflight.txt`.
6. **Exportación (20 minutos).** Genera `muestra.pdf` con la variante elegida y, si la herramienta lo permite, `muestra.epub`.
7. **Prueba de cambio (20 minutos).** Aumenta el cuerpo del estilo base un punto, observa qué se descuadra y anota dónde había formato manual.

**Entregables.** `especificaciones.md`, el archivo de maqueta, `muestra.pdf`, `preflight.txt` y, si aplica, `muestra.epub`.

## Ejercicios

**1. Dónde arreglarlo.** Para cada síntoma, di el nivel que hay que tocar: el folio tiene letra equivocada; una cita suelta tiene distinta sangría; todos los pies de foto se ven pequeños; una página tiene un margen diferente.

*Criterio de aceptación:* cada respuesta señala maestra, estilo, ajuste local o documento, con razón.

*Solución comentada:* folio en la maestra o en su estilo; cita suelta con formato local que hay que borrar; pies en el estilo de pie; margen en la maestra aplicada o en un ajuste de página.

**2. Herencia.** Diseña tres estilos en los que dos dependan del primero y predice qué cambia al modificar el tamaño del base.

*Criterio de aceptación:* la predicción se comprueba y las diferencias se explican.

*Pista:* un atributo redefinido en el hijo deja de heredarse.

**3. Desbordamiento.** Provoca texto desbordado y descubre cómo lo señala el programa y el preflight.

*Criterio de aceptación:* describes el aviso y explicas por qué no se ve en el PDF.

**4. Resolución efectiva.** Coloca una imagen y escálala al 50 % y al 200 %. Calcula la resolución efectiva en cada caso.

*Criterio de aceptación:* cálculo mostrado y contrastado con el panel de vínculos.

*Solución comentada:* al reducir a la mitad se duplica; al duplicar se divide entre dos, porque los mismos píxeles cubren más superficie.

**5. Lectura del EPUB.** Exporta la muestra y abre el archivo en un lector. Compara el orden con el de la página.

*Criterio de aceptación:* lista de diferencias y el ajuste que corregiría cada una.

*Pista:* mira dónde quedaron las imágenes y las notas.

**6. Lo que preflight no ve.** Introduce tres errores que el perfil no detecte, como un pie equivocado, y propón cómo detectarlos.

*Criterio de aceptación:* cada error tiene un control humano asignado.

**7. Buscar y cambiar con seguridad.** Planea la sustitución de guiones que abren diálogo por rayas en un fragmento que también contenga palabras compuestas e intervalos de años.

*Criterio de aceptación:* el patrón no altera los guiones legítimos, se prueba sobre una copia y registras cuántos resultados revisaste.

*Pista:* un diálogo se reconoce por la posición del signo al comienzo del párrafo; los incisos del narrador requieren revisarlos uno a uno.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Folios equivocados | Números tecleados a mano | Usar el marcador automático en la maestra |
| Falta el final de un capítulo | Texto desbordado sin revisar | Revisar el aviso y el preflight antes de exportar |
| Cambiar la letra no afecta a partes | Formato local sobre los estilos | Borrar las anulaciones y volver al estilo |
| Imagen borrosa impresa | Resolución efectiva baja | Sustituir por un original mayor o reducir el tamaño |
| Aviso de vínculo ausente | Se movió o renombró el archivo | Mantener carpeta de vínculos y volver a enlazar |
| Filete blanco en el borde | Imagen sin llegar a la sangre | Extenderla hasta el borde de sangre |
| EPUB desordenado | Sin orden de lectura ni mapeo de etiquetas | Anclar objetos y configurar estilos para exportar |

El texto desbordado encabeza la lista por su silencio: nada se ve mal, solo falta. Junto a él, el formato local es el problema que más horas consume, porque cada anulación resiste los cambios globales y aparece de una en una. El programa puede señalar qué párrafos tienen anulaciones respecto de su estilo; úsalo antes de entregar.

El tercero es crear el documento sin especificaciones y descubrir al final que el tamaño no coincide con el de la imprenta. Cambiar el formato de un libro ya compuesto obliga a revisar cada página.

## Autoevaluación

**1. ¿Qué diferencia hay entre el flujo de un procesador y el de un maquetador?**

<details><summary>Respuesta</summary>

El procesador crea páginas a medida que escribes. El maquetador coloca contenedores sobre páginas y hace fluir el texto por los marcos que tú enlazas.

</details>

**2. ¿Por qué se definen los estilos antes de colocar el texto largo?**

<details><summary>Respuesta</summary>

Porque permite mapear los estilos del original al importar y evita aplicar formato a mano sobre cientos de párrafos.

</details>

**3. ¿Qué significa que el preflight no muestre errores?**

<details><summary>Respuesta</summary>

Que el documento cumple las reglas del perfil usado. No garantiza que el contenido sea correcto ni que se cumplan requisitos que el perfil no incluye.

</details>

**4. ¿Quién decide la variante de PDF/X?**

<details><summary>Respuesta</summary>

La imprenta o el servicio de impresión, según su flujo de producción. Hay que preguntarlo y fecharlo.

</details>

**5. ¿Qué es la resolución efectiva y por qué importa más que la del archivo?**

<details><summary>Respuesta</summary>

Es la densidad de píxeles que resulta al tamaño colocado en la página. Es la que verá la máquina de imprimir.

</details>

**6. ¿Qué hay que preparar para que un EPUB salga bien?**

<details><summary>Respuesta</summary>

Orden de lectura, correspondencia entre estilos y etiquetas, imágenes ancladas con texto alternativo y exclusión de elementos propios de la página impresa.

</details>

**7. ¿Cuándo no compensa usar esta herramienta?**

<details><summary>Respuesta</summary>

Cuando el libro es de texto corrido, se publica uno de vez en cuando y una herramienta más sencilla cumple las especificaciones con menor coste y aprendizaje.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| página maestra | parent page, master page | Plantilla cuyos elementos heredan las páginas |
| marco de texto | text frame | Contenedor por el que discurre el texto |
| texto desbordado | overset text | Texto que no cabe en la cadena de marcos |
| vínculo | link | Referencia a un archivo externo colocado |
| sangre | bleed | Zona impresa fuera de la línea de corte |
| comprobación previa | preflight | Revisión automática contra un perfil de reglas |
| PDF/X | PDF/X | Familia de normas de PDF para intercambio gráfico |
| resolución efectiva | effective resolution | Píxeles por pulgada al tamaño colocado |
| IDML | InDesign Markup Language | Formato de intercambio entre versiones y programas |

## Evidencia y criterio de aceptación

El artefacto es una maqueta de ocho páginas con páginas maestras y estilos, su PDF/X y el informe de preflight.

Lista de verificación:

- Las especificaciones están escritas, con origen y fecha.
- Los folios y cabeceras salen de las maestras.
- No quedan anulaciones de formato sin justificar.
- No hay texto desbordado ni vínculos ausentes.
- El PDF tiene el tamaño, la sangre y la variante acordados y se abrió fuera del programa.
- El informe distingue errores resueltos, avisos aceptados con razón y comprobaciones humanas.
- Las imágenes tienen ficha de procedencia y permiso.

Rúbrica:

- **Insuficiente:** la muestra se ve correcta pero está construida con formato manual o sin informe.
- **Suficiente:** maestras, estilos y exportación correctos, con preflight interpretado.
- **Sólido:** resiste un cambio global sin descuadres graves, documenta decisiones y señala qué no comprobó la máquina.

## Límites

La clase no es un curso completo del programa ni describe menús concretos. No cubre color avanzado, imposición, encuadernación ni automatización con scripts, que se tratan en otros lugares o requieren formación específica. Las especificaciones usadas en el ejemplo son ficticias y no sirven para un encargo real.

Las convenciones de maquetación varían: la posición del folio, el tratamiento de las notas o el inicio de capítulo en página impar dependen de la colección y del país. Sigue el manual de estilo de la editorial cuando exista.

Un asistente de IA puede ayudarte a redactar una expresión GREP o a explicar un aviso, pero prueba el patrón sobre una copia y no subas originales sin permiso. Declara su uso.

En accesibilidad, el PDF de imprenta no es un documento accesible por sí mismo; si se distribuye para lectura, necesita etiquetas y orden de lectura. En derechos, las fuentes, fotografías y plantillas tienen licencias con condiciones sobre incrustación y redistribución que hay que leer.

### Preguntas frecuentes

**¿Tengo que maquetar en este programa si la imprenta me pide PDF/X?** No. La imprenta pide un archivo que cumpla una norma, no un programa. Otras herramientas pueden generarlo; lo que importa es verificar el resultado.

**¿Puedo maquetar mientras el texto aún se está corrigiendo?** Puedes preparar maestras, estilos y una muestra, como en esta clase. Componer el libro completo antes de cerrar la corrección suele duplicar trabajo, porque cada cambio de fondo desplaza páginas, obliga a rehacer ajustes y puede alterar el índice.

## Fuentes

- Documentación oficial de Adobe InDesign. Respalda funciones, nombres de paneles y opciones de exportación. (verificada: https://helpx.adobe.com/indesign/desktop.html , https://www.adobe.com/products/indesign.html; consultada el 2026-12-25).
- ISO 15930, intercambio de datos digitales de preimpresión mediante PDF (PDF/X). Respalda los requisitos de las variantes. (oficial; ficha confirmada: https://committee.iso.org/standard/55843.html , https://committee.iso.org/committee/52214/x/catalogue/p/1/u/0/w/0/d/0; consultada el 2026-12-25; contenido no consultado; las fichas respaldan la atribución general).
- ISO 32000, Portable Document Format. Respalda la base del formato PDF. (oficial; ficha confirmada: https://committee.iso.org/standard/75839.html; consultada el 2026-12-25; contenido no consultado; el título de la ficha respalda la atribución general).
- W3C, EPUB 3.3. Respalda estructura y orden de lectura del libro digital. (oficial; verificada: https://www.w3.org/TR/epub-33/; consultada el 2026-12-25).
- Robert Bringhurst, The Elements of Typographic Style. Respalda criterios de composición. (ficha confirmada: https://lccn.loc.gov/2004053913; consultada el 2026-12-25; contenido no consultado).
- Jost Hochuli y Robin Kinross, Designing Books: Practice and Theory. Respalda el diseño del libro como conjunto. (ficha confirmada: https://services.dnb.de/sru/dnb?version=1.1&operation=searchRetrieve&query=idn%3D952797496&recordSchema=oai_dc; consultada el 2026-12-25; contenido no consultado).

## Conexiones y siguiente paso

Continúa lo aprendido en Word y estilos y contrasta con Vellum y herramientas de maquetación sencillas. Se enlaza con Originales para imprenta: PDF/X y Maquetación: mancha, márgenes y retícula, de la construcción del libro, y con QA digital, que sistematiza la revisión fuera del programa.

La siguiente clase, Affinity Publisher, estudia una alternativa de maquetación con los mismos conceptos. Lo que has aprendido aquí sobre maestras, estilos, vínculos y preflight te permitirá comparar con criterios y no con impresiones.

---

<div align="center">

**[← Clase 24.13](../../24/13/README.md) · [📘 Bloque 24](../../../partes/24-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.15 →](../../24/15/README.md)**

[⏮ Bloque 23](../../../partes/23-autopublicacion-y-plataformas-online.md) · [Bloque 25 ⏭](../../../partes/25-tipografia-diseno-y-produccion-fisica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
