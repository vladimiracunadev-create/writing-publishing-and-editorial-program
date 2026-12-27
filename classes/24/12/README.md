<div align="center">

# 📗 Clase 24.12 — Atticus

**Bloque 24 · Software y producción editorial · clase 12 de 29**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 24.11](../../24/11/README.md) · [📘 Bloque 24](../../../partes/24-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.13 →](../../24/13/README.md)**

[⏮ Bloque 23](../../../partes/23-autopublicacion-y-plataformas-online.md) · [Bloque 25 ⏭](../../../partes/25-tipografia-diseno-y-produccion-fisica.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Jefe/a de proyectos editoriales](../../../roles/jefe-proyectos-editoriales.md) · [Diseñador/a editorial y maquetador/a](../../../roles/disenador-editorial-maquetador.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Director/a de audiolibro y productor/a de audio](../../../roles/director-produccion-audio.md)

## Antes de empezar

Llegas a esta clase con varias ideas ya trabajadas en el bloque. Sabes que se elige una herramienta a partir del producto que necesitas y no de su fama, que el formato a mano rompe las conversiones y que los estilos describen la función de cada párrafo. También conoces el texto de prueba del bloque: unas dos mil palabras con encabezados, una cita, una lista, una tabla, notas y una imagen. Si no lo tienes, prepáralo antes de seguir, porque sin un material fijo no podrás comparar nada.

El caso conductor es inventado. Tomás Ibarra ha terminado una novela corta, «La casa de los relojes parados», de unas cuarenta mil palabras repartidas en veintidós capítulos. Quiere publicarla por su cuenta en dos formatos: libro digital y libro en papel. Escribió en un procesador de textos, no quiere aprender un programa de maquetación profesional y dispone de un fin de semana para preparar los archivos. Una conocida le ha recomendado Atticus, una aplicación que reúne escritura y maquetación pensada para autores independientes.

Vas a producir un libro de prueba maquetado con una plantilla en una herramienta de este tipo y un documento llamado `comparacion-atticus.md` en el que compares sus exportaciones con las de otra herramienta. Ese segundo archivo es el que demuestra que entendiste la clase: cualquiera puede pulsar el botón de exportar, pero no cualquiera puede explicar qué salió bien, qué salió mal y por qué.

Una advertencia que vale para toda la clase. El precio, la forma de pago, las plataformas admitidas y las funciones de un producto comercial cambian. La página de presentación del fabricante, consultada el 2026-12-25, anuncia la aplicación para Windows, Mac, Linux y Chromebook, pero no se revisaron sus condiciones ni su documentación. Lo que aquí se diga sobre Atticus describe la categoría de herramienta y su forma general de trabajo; antes de decidir o de pagar, revisa las condiciones en la fuente oficial y anota la fecha de consulta.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar qué hace una aplicación que combina escritura y maquetación y qué deja fuera.
2. Preparar un manuscrito para que la importación reconozca su estructura.
3. Ordenar los elementos preliminares, el cuerpo y las páginas finales de un libro.
4. Elegir un tema o plantilla con criterios explícitos y no por gusto del momento.
5. Exportar un EPUB y un PDF y revisar cada uno con pruebas distintas.
6. Comparar la herramienta con una alternativa usando el mismo material y registrar el resultado.
7. Valorar el coste frente a opciones gratuitas sin apoyarte en condiciones que no verificaste.

## Por qué importa

Preparar el interior de un libro es una tarea con muchas decisiones pequeñas y repetidas: dónde empieza cada capítulo, cómo se ve el primer párrafo, qué pasa con los números de página, qué aparece en la cabecera, cómo se construye la tabla de contenido. Si cada una se resuelve a mano, el resultado es inconsistente y corregirlo lleva horas. Las aplicaciones de maquetación guiada existen para tomar buena parte de esas decisiones por ti y aplicarlas de manera uniforme.

Ese servicio tiene un precio que no es solo económico. Cuando la herramienta decide, tú decides menos. Para una novela de texto corrido eso suele ser una ventaja. Para un libro con tablas anchas, fórmulas, imágenes a sangre o dos columnas puede convertirse en un muro que descubres tarde. Saber dónde está el muro antes de invertir el fin de semana es la competencia que entrena esta clase.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Importación | La herramienta convierte tu documento a su estructura interna | Si la estructura entra mal, todo lo demás hereda el error |
| Temas | Un conjunto de decisiones de estilo aplicado de una vez | Da consistencia y limita la personalización |
| Elementos del libro | Piezas con función fija, como la página de derechos | Su orden y contenido afectan la lectura y la venta |
| Exportación | Genera archivos distintos desde el mismo contenido | Cada destino tiene reglas y fallos propios |
| Coste y dependencia | Dónde vive el proyecto y cómo sacas tu texto | Determina qué ocurre si cambias de herramienta |

## La idea, paso a paso

### Qué es una herramienta de escritura y maquetación

Conviene separar tres trabajos que a veces se confunden. **Escribir** es producir el texto. **Componer** o maquetar es decidir cómo se dispone ese texto en una página o en una pantalla. **Exportar** es generar el archivo que recibirá una tienda, una imprenta o un lector.

Un procesador de textos puede hacer los tres, pero fue pensado sobre todo para el primero y para documentos de oficina. Un programa de maquetación profesional domina el segundo y el tercero, con una curva de aprendizaje considerable. Entre ambos hay una categoría de aplicaciones dirigidas a quien publica su propio libro: ofrecen un editor para escribir o pegar el texto, un conjunto de diseños predefinidos y una exportación directa a los formatos habituales. Atticus es una de ellas. Vellum, que verás en la clase siguiente, es otra.

La idea central que las define es esta: **tú describes la estructura y eliges un estilo; la herramienta calcula la disposición**. No colocas cada línea. No mueves cajas de texto. Dices «aquí empieza un capítulo» y la aplicación decide, según el tema elegido, cuánto aire dejar arriba, con qué letra va el título y si hay una capitular.

De ahí se deduce casi todo lo demás. Funcionan muy bien cuando tu libro se parece a los libros para los que fueron diseñadas. Funcionan peor cuanto más se aleja tu contenido de ese modelo.

### Dónde vive tu proyecto

Antes de importar nada, averigua dónde se guarda el proyecto. Algunas herramientas trabajan en el navegador y guardan en servidores del proveedor; otras guardan en tu equipo; otras combinan ambas cosas y permiten trabajar sin conexión con sincronización posterior. No des por supuesto cuál es el caso: compruébalo en la documentación y haz la prueba de desconectar la red con un proyecto de ensayo.

La respuesta tiene tres consecuencias. La primera es la **disponibilidad**: si dependes de la conexión, una caída te deja sin acceso justo cuando ibas a corregir una errata. La segunda es la **confidencialidad**: un original inédito alojado en un servidor ajeno está sujeto a las condiciones de ese servicio, que conviene leer. La tercera es la **salida de datos**: necesitas poder sacar tu texto en un formato que otra herramienta abra.

Para la salida de datos hay una prueba sencilla y muy reveladora. Importa el texto de prueba, expórtalo y vuelve a abrirlo en tu procesador. ¿Siguen las notas? ¿La tabla? ¿Las cursivas? Lo que no vuelve es lo que perderías si un día te marchas. Haz esta prueba el primer día, no el último.

Y una regla que no admite excepciones razonables: conserva tu **manuscrito maestro** fuera de la aplicación. Decide cuál es la fuente única de contenido. Si corriges dentro de la herramienta, la fuente pasa a ser el proyecto de la herramienta y debes exportar copias fechadas. Si corriges fuera y reimportas, debes aceptar que perderás los ajustes hechos dentro. Lo que no funciona es corregir en los dos sitios.

### Preparar el manuscrito antes de importar

La importación es el momento más delicado. La aplicación lee un archivo, normalmente un documento de procesador de textos, e intenta adivinar su estructura. Adivina bien cuando la estructura está declarada y mal cuando solo está dibujada.

Declarada significa que cada título de capítulo usa un estilo de encabezado. Dibujada significa que escribiste «Capítulo 3» en negrita y más grande. A la vista son iguales. Para un programa, el primero es un encabezado y el segundo es un párrafo cualquiera con letra grande.

Revisa en tu original lo siguiente, en este orden:

1. Cada capítulo comienza con un párrafo en estilo de encabezado del mismo nivel.
2. No hay saltos de línea repetidos para empujar texto a la página siguiente.
3. No hay tabulaciones ni espacios al principio de los párrafos para simular sangría.
4. Los cambios de escena dentro de un capítulo usan una marca única, siempre la misma.
5. Las notas son notas automáticas y no números escritos a mano.
6. Las cursivas y negritas que significan algo están aplicadas; las decorativas, eliminadas.
7. Las imágenes están identificadas y tienes sus archivos originales aparte.

El punto cuatro merece atención en una novela. Muchos autores separan escenas con una línea en blanco. En pantalla esa línea puede desaparecer o quedar al final de una página, donde nadie la ve. Usa una marca visible y declarada, como tres asteriscos en un párrafo propio, y comprueba si la herramienta ofrece un elemento específico para la separación de escenas. Si lo ofrece, úsalo: así el adorno lo decide el tema y no tu tecleo.

Trabaja siempre sobre una **copia** del manuscrito. La limpieza incluye búsquedas y reemplazos, y un reemplazo mal planteado puede alterar cientos de párrafos en un segundo.

### Importar y verificar la estructura

Después de importar, no mires el diseño. Mira la lista de capítulos. Cuenta. Tomás tiene veintidós capítulos; si la aplicación muestra veintitrés, alguna línea se interpretó como título. Si muestra veinte, dos títulos no tenían el estilo correcto y sus capítulos quedaron pegados al anterior.

Luego haz un muestreo dirigido, no una lectura completa todavía. Abre el primer capítulo, el último y los que contengan algo especial: una carta incrustada, un poema, una lista, una nota. Comprueba las cursivas en dos o tres lugares que conozcas de memoria. Comprueba que los guiones de diálogo siguen siendo rayas y no se convirtieron en guiones cortos. Comprueba las comillas.

**Contraejemplo.** Alguien importa, ve que la portada de capítulo es bonita y exporta de inmediato. Dos semanas después un lector avisa de que el capítulo 11 empieza en mitad del 10. La herramienta no falló en silencio: la lista de capítulos mostraba uno menos desde el primer minuto. Nadie la contó.

### Los elementos del libro

Un libro no es solo su texto principal. Alrededor hay piezas con una función y un orden convencional. Las aplicaciones de este tipo suelen ofrecer una plantilla para cada una.

Entre los **preliminares** están la portadilla, la portada interior, la página de derechos, la dedicatoria, el epígrafe y el índice o tabla de contenido. En el **cuerpo** van la introducción o el prólogo, las partes y los capítulos. Entre las **páginas finales** están los agradecimientos, la nota sobre el autor, la lista de otros libros y, si los hay, apéndices o bibliografía.

Tres decisiones conviene tomar con criterio. La primera: qué dice la página de derechos. Debe identificar titular, año, edición y, cuando corresponda, identificadores y créditos. Lo que es obligatorio depende de la ley aplicable y del canal; esto no es asesoría legal. No copies la página de derechos de otro libro sin entender cada línea, porque puedes declarar cosas que no son ciertas en el tuyo.

La segunda: el epígrafe. Si citas versos o un párrafo ajeno, necesitas saber si puedes hacerlo. Que la herramienta tenga un hueco para el epígrafe no te autoriza a llenarlo con cualquier cosa.

La tercera: el orden entre digital y papel. En un libro en papel es habitual que los preliminares ocupen varias páginas antes del texto. En digital, muchas páginas previas retrasan el comienzo de la lectura y pueden consumir la muestra gratuita que ofrezca una tienda. Muchos editores mueven parte de ese material al final en la edición digital. Comprueba si la herramienta permite decidir en qué formato aparece cada elemento; si lo permite, úsalo en lugar de mantener dos proyectos.

![Secuencia de cinco pasos: limpiar el original, importar, ordenar los elementos del libro, aplicar un tema y exportar con revisión](../../../assets/diagramas/clases/24-12-1.svg)

La figura resume el recorrido completo. Su lectura importante es que la revisión del resultado no es el único control: hay uno en cada paso, y un error detectado en el primero cuesta minutos mientras que el mismo error detectado en el último obliga a repetir la cadena. El esquema deja de valer si decides corregir dentro de la aplicación después de exportar, porque entonces el original limpio ya no refleja el libro y la flecha de vuelta deja de existir.

### Temas y plantillas

Un **tema** es un paquete de decisiones: tipografía del cuerpo y de los títulos, aspecto de la apertura de capítulo, capitular o versalitas en la primera línea, adorno de separación de escenas, contenido de cabeceras y posición de los números de página. Cambiar de tema cambia todo a la vez, lo que te permite probar varias apariencias en minutos.

El riesgo es elegir por la miniatura. Elige con preguntas:

- ¿El cuerpo de letra se lee sin esfuerzo en una página impresa a tamaño real?
- ¿Los títulos de tus capítulos caben? Un título de doce palabras puede quedar horrible en un diseño pensado para «Uno», «Dos», «Tres».
- ¿El adorno de escena corresponde al tono del libro o distrae?
- ¿La tipografía cubre todos los signos que usas, como la raya, las comillas angulares o los caracteres de otra lengua?
- ¿La cabecera repite información útil?

Para el papel intervienen además el **tamaño de corte**, que es la dimensión final de la página, y los **márgenes**. El margen interior, el que queda hacia el lomo, necesita ser mayor cuanto más grueso es el libro, porque parte de la página se curva y desaparece en la encuadernación. Las medidas mínimas las fija cada imprenta o servicio de impresión y cambian: consúltalas en su documentación, anota la fecha y configura la herramienta después, no antes.

El tamaño de corte y el tema afectan el número de páginas, y el número de páginas afecta el ancho del lomo, el precio de impresión y el margen interior. Por eso estas decisiones se toman pronto y se revisan juntas. Cambiar el cuerpo de letra al final obliga a rehacer la cubierta.

### Exportar para pantalla y para papel

El **EPUB** es un formato de texto reajustable: el lector puede cambiar el tamaño y, a menudo, la letra. No tiene páginas fijas. El **PDF** para imprenta es lo contrario: cada página queda exactamente como la ves. Una misma herramienta genera ambos desde el mismo contenido, pero son productos distintos y se revisan con preguntas distintas.

En el PDF mira páginas. Busca líneas **viudas** y **huérfanas**, es decir, la última línea de un párrafo sola al comienzo de una página o la primera sola al final. Busca palabras cortadas de manera incorrecta: la partición silábica depende de que el idioma del libro esté bien declarado, y un libro en español con reglas de otra lengua produce cortes absurdos. Comprueba que las páginas enfrentadas terminen a la misma altura, que los capítulos abran donde esperas y que las páginas en blanco no lleven cabecera.

En el EPUB mira estructura y comportamiento. Ábrelo en dos lectores distintos. Cambia el tamaño de letra al máximo y al mínimo. Activa el modo nocturno. Usa la tabla de contenido y salta a tres capítulos. Pulsa una nota y vuelve. Si la herramienta permite validar o puedes pasar el archivo por un validador como EPUBCheck, hazlo: que abra en tu lector no significa que cumpla la especificación.

Fíjate en lo que no controlas. En un libro reajustable, la letra elegida en el tema puede ser sustituida por la preferencia del lector. No diseñes un efecto que solo funcione con una fuente concreta ni uses la tipografía como único portador de significado.

### Límites previsibles de una herramienta guiada

Anticipar límites es más útil que descubrirlos. Prueba temprano cualquiera de estos contenidos si tu libro los tiene: tablas con muchas columnas, imágenes que deban ocupar la página completa hasta el borde, texto a dos columnas, poemas con sangrados variables, notas muy largas, lenguas escritas de derecha a izquierda, fórmulas, índices analíticos.

Para cada uno hay tres salidas. Simplificar el contenido, por ejemplo convirtiendo una tabla ancha en una lista. Cambiar de herramienta para todo el libro. O generar esa parte fuera, como imagen, lo que casi siempre es una mala idea para texto, porque deja de poder leerse con lector de pantalla y no se ajusta al tamaño elegido por el lector.

Para Tomás, una novela sin tablas ni imágenes interiores, el riesgo es bajo. Para un recetario con fotos, ingredientes en columnas y pasos numerados, habría que probar mucho antes de decidir.

### Coste, forma de pago y alternativas

El coste se evalúa contra tres cosas: el número de libros que vas a producir, el tiempo que ahorras y lo que costaría dejar de usar la herramienta. Para un solo libro, una aplicación de pago puede salir cara frente a una alternativa gratuita que ya conoces. Para cinco libros al año, el ahorro de horas puede compensarla de sobra.

![Comparación entre compra única y suscripción según lo que se conserva, lo que se arriesga y cuándo conviene cada una](../../../assets/diagramas/clases/24-12-2.svg)

La figura compara tres modelos sin decir cuál usa ningún producto concreto, y esa abstención es deliberada: la forma de cobro de un fabricante puede cambiar. Lo que sostiene la figura es que cada modelo plantea una pregunta distinta que debes responder en la fuente oficial. No sirve para calcular el coste real, que necesita tus cifras y las condiciones vigentes el día en que decidas.

Las alternativas gratuitas razonables son un procesador libre con estilos y exportación a PDF, la conversión con Pandoc desde Markdown y, para papel, programas libres de maquetación. Ninguna es automáticamente mejor. Cambian el dinero por tiempo de aprendizaje y ajuste.

### Comparar de verdad

Comparar no es opinar. Es hacer la misma tarea con el mismo material en dos herramientas y registrar lo mismo en ambas. Define las medidas antes de empezar: minutos hasta obtener el primer archivo, número de correcciones manuales necesarias, errores de validación, problemas visibles en dos lectores y cosas que no pudiste hacer.

Define antes también qué resultado te haría elegir una u otra. Si no lo haces, es fácil decidir por cariño hacia la que probaste primero o hacia la que tiene la interfaz más agradable. La comodidad cuenta, pero debe figurar como un criterio con su peso y no disfrazarse de calidad.

Cuenta también el orden. La segunda herramienta que pruebas se beneficia de que ya limpiaste el manuscrito. Si puedes, parte en ambas del mismo archivo limpio y anota el tiempo de limpieza aparte.

## Ejemplo guiado

El siguiente caso es ficticio. Tomás Ibarra prepara «La casa de los relojes parados».

**Paso 1. El original.** Abre una copia y revisa el mapa de encabezados. Aparecen diecinueve entradas en lugar de veintidós. Tres capítulos tenían el título puesto en negrita a mano. Los corrige aplicando el estilo de encabezado.

Encuentra además este comienzo, que aquí se reproduce como texto de muestra:

> &emsp;&emsp;&emsp;El reloj del pasillo marcaba las cuatro y diez desde hacía once años.
>
> &emsp;&emsp;&emsp;- Nadie lo toca - dijo la abuela.

Hay dos defectos. La sangría está hecha con espacios y el diálogo usa guiones cortos con espacios, no rayas. Elimina los espacios iniciales y sustituye los guiones, revisando uno por uno los que no abren diálogo. El resultado queda así:

> El reloj del pasillo marcaba las cuatro y diez desde hacía once años.
>
> —Nadie lo toca —dijo la abuela.

**Paso 2. Importación.** Importa el documento en la aplicación. La lista muestra veintitrés capítulos. El intruso es una línea, «Carta de Elvira», que dentro del capítulo 9 tenía estilo de encabezado. No es un capítulo. Vuelve al original, le asigna un estilo de párrafo propio para el encabezado de la carta y reimporta. Ahora hay veintidós.

**Paso 3. Elementos.** Añade portada interior, página de derechos, dedicatoria y agradecimientos. Decide que en la edición digital los agradecimientos vayan al final y la dedicatoria se conserve al principio. Descarta un epígrafe tomado de una canción porque no tiene permiso ni sabe quién administra los derechos.

**Paso 4. Tema.** Prueba tres. El primero abre cada capítulo con una capitular grande; en los capítulos que empiezan con raya, la capitular queda mal y confunde el signo con la letra. El segundo usa versalitas en las primeras palabras y resuelve el problema. El tercero es bonito pero sus títulos no caben. Elige el segundo y anota la razón.

**Paso 5. Papel.** Consulta las especificaciones del servicio de impresión que piensa usar, anota la fecha, y configura tamaño de corte y márgenes. Exporta el PDF y lo recorre en vista de doble página. Halla dos viudas y un capítulo que termina con una sola línea en la última página. Resuelve el último cambiando una frase del original, con cuidado de no empeorar el texto para cuadrar la página.

**Paso 6. Digital.** Exporta el EPUB. Lo abre en dos lectores. En uno, la separación de escenas se ve centrada; en el otro, pegada al margen. Es una diferencia de interpretación del lector, visible pero no grave. La registra.

**Paso 7. Comparación.** Genera un EPUB y un PDF del mismo texto con su procesador de textos. El EPUB del procesador, si su versión lo permite, muestra menos control sobre las aperturas de capítulo. El PDF exige configurar a mano cabeceras distintas para páginas pares e impares. Tarda más, pero no cuesta dinero adicional. Escribe en su registro: «Para este libro y dos más previstos, la herramienta guiada ahorra tiempo suficiente; volveré a evaluar si escribo el recetario, que necesita columnas». La conclusión está atada a su caso y dice cuándo dejaría de valer.

## Práctica

**Materiales.** El texto de prueba del bloque, una aplicación de escritura y maquetación a la que tengas acceso legítimo (versión de prueba, demostración o licencia propia) y una segunda herramienta para comparar. Dos lectores de EPUB y un visor de PDF. Si no puedes acceder a Atticus, usa otra aplicación de la misma categoría y dilo en el informe. No uses un original confidencial para probar un servicio en línea.

**Tiempo estimado.** Unas tres horas, repartidas como sigue.

1. **Preparación (30 minutos).** Copia el texto de prueba como `prueba-original.docx` y revisa los siete puntos de limpieza. Anota lo que corriges en `limpieza.txt`.
2. **Importación y estructura (30 minutos).** Importa, cuenta capítulos y muestrea notas, tabla, lista, cita e imagen. Registra cada elemento como «entra», «entra con cambios» o «no entra».
3. **Elementos (20 minutos).** Añade página de derechos con datos claramente ficticios, dedicatoria y nota de autor.
4. **Tema (20 minutos).** Prueba tres temas. Para cada uno escribe una línea a favor y una en contra, con un ejemplo de tu texto.
5. **Exportación (30 minutos).** Genera `prueba-herramienta-a.epub` y `prueba-herramienta-a.pdf`. Revísalos con las listas de la sección anterior.
6. **Comparación (40 minutos).** Repite con la segunda herramienta y guarda `prueba-herramienta-b.epub` y `prueba-herramienta-b.pdf`.
7. **Informe (20 minutos).** Redacta `comparacion-atticus.md` con la tabla de medidas, los límites detectados, la fecha en que consultaste las condiciones y tu decisión.

**Entregables.** Los cuatro archivos exportados, `limpieza.txt` y `comparacion-atticus.md`.

## Ejercicios

**1. Declarado o dibujado.** Toma cinco títulos de un documento tuyo y determina cuáles son encabezados reales.

*Criterio de aceptación:* indicas para cada uno cómo lo comprobaste, no solo el resultado.

*Pista:* abre el panel de navegación o el mapa de encabezados; lo que no aparezca allí solo está dibujado.

**2. Conteo de capítulos.** Introduce a propósito en el texto de prueba un título en negrita manual y otro párrafo con estilo de encabezado que no sea título. Importa y describe qué ocurre.

*Criterio de aceptación:* predices el número de capítulos antes de importar y explicas cualquier diferencia.

*Solución comentada:* el primero se fusiona con el capítulo anterior; el segundo crea un capítulo de más. Ambos errores se compensan en el recuento total, y por eso además de contar hay que leer la lista de nombres.

**3. Reparto entre digital y papel.** Decide en qué posición irá cada elemento preliminar y final en cada formato.

*Criterio de aceptación:* cada cambio de posición tiene una razón relacionada con la lectura.

*Pista:* pregunta qué verá primero alguien que solo descarga la muestra.

**4. Prueba de salida.** Exporta tu proyecto en un formato editable o extrae el texto del EPUB y enumera lo perdido.

*Criterio de aceptación:* lista concreta, con al menos cursivas, notas, tabla e imagen comprobadas.

*Pista:* un EPUB es un archivo comprimido; puedes abrirlo con un editor de EPUB y leer los archivos XHTML.

**5. El caso que no cabe.** Añade al texto de prueba una tabla de seis columnas. Exporta y propón una solución que siga siendo legible con letra grande.

*Criterio de aceptación:* la solución funciona en un lector estrecho y no convierte texto en imagen.

*Solución comentada:* una tabla de seis columnas suele convertirse mejor en una ficha por fila, con el nombre del campo delante de cada dato. Se pierde la comparación visual y se gana legibilidad; conviene decirlo.

**6. Decisión con coste.** Calcula, con las condiciones que hayas consultado tú, el coste por libro para uno, tres y diez libros.

*Criterio de aceptación:* las cifras llevan fecha y fuente, y separas lo verificado de lo que supones.

*Pista:* incluye las horas; un ahorro de tiempo solo vale si usas ese tiempo.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Capítulos fusionados o sobrantes | Encabezados dibujados o estilos mal usados | Arreglar el original, reimportar y contar de nuevo |
| Sangrías dobles | Tabulaciones o espacios heredados | Eliminarlos en una copia antes de importar |
| Partición silábica extraña | Idioma del libro sin declarar o mal declarado | Ajustar el idioma y revisar el PDF |
| Correcciones que desaparecen | Se edita en el original y en la herramienta | Fijar una sola fuente y fechar las copias |
| Margen interior insuficiente | Se configuró sin mirar las especificaciones | Consultar la imprenta y revisar tras saber el número de páginas |
| EPUB que falla en una tienda | Solo se probó en un lector | Validar y abrir en más de un entorno |

El más grave es el de las dos fuentes. No produce un aviso ni un fallo visible; produce dos libros ligeramente distintos. La errata que corregiste en la herramienta vuelve cuando reimportas el original, y el lector de la edición en papel encuentra algo que el de la digital no. La cura es una decisión escrita, con una línea en tu registro que diga desde qué fecha la fuente es el proyecto y no el documento.

El segundo es confundir vista previa con prueba. La vista previa de una aplicación es una simulación calculada por la propia aplicación. Orienta, pero no sustituye abrir el archivo exportado en lectores independientes ni revisar un ejemplar impreso de prueba.

## Autoevaluación

**1. ¿Qué decides tú y qué decide la herramienta en una maquetación guiada?**

<details><summary>Respuesta</summary>

Tú declaras la estructura y eliges entre opciones de estilo; la herramienta calcula la disposición de líneas y páginas. Cuanto más dependa tu libro de colocar cosas con precisión, peor encaja este reparto.

</details>

**2. ¿Por qué se cuenta el número de capítulos inmediatamente después de importar?**

<details><summary>Respuesta</summary>

Porque es una comprobación rápida que detecta encabezados mal declarados antes de invertir tiempo en diseño. No es suficiente sola: dos errores opuestos pueden dar el número correcto, así que se lee también la lista de nombres.

</details>

**3. ¿Qué prueba revela mejor la dependencia de una herramienta?**

<details><summary>Respuesta</summary>

Exportar el contenido y abrirlo fuera. Lo que no se recupera, o exige rehacerse, es el coste real de marcharse.

</details>

**4. ¿Por qué no basta con revisar el PDF para dar por bueno el EPUB?**

<details><summary>Respuesta</summary>

Porque son productos distintos. El PDF tiene páginas fijas; el EPUB se reajusta según el lector y sus preferencias, y puede fallar en estructura, navegación o estilo sin que el PDF muestre nada.

</details>

**5. Un tema abre cada capítulo con capitular y tus capítulos empiezan con diálogo. ¿Qué haces?**

<details><summary>Respuesta</summary>

Pruebo cómo trata la herramienta la raya inicial. Si la capitular toma el signo o queda confusa, cambio la opción de apertura o elijo otro tema. No reescribo los comienzos de la novela para acomodar un adorno.

</details>

**6. ¿Cuándo tendría sentido abandonar la herramienta guiada?**

<details><summary>Respuesta</summary>

Cuando el contenido exige algo que no ofrece, como columnas, imágenes a sangre o índices complejos, y las alternativas de simplificar dañan el libro. Conviene detectarlo con una prueba temprana.

</details>

**7. ¿Qué debe acompañar cualquier afirmación sobre precio o funciones en tu informe?**

<details><summary>Respuesta</summary>

La fuente consultada y la fecha. Sin ellas, quien lea el informe no sabe si la condición sigue vigente.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| maquetación guiada | guided formatting | Composición en la que la herramienta calcula la disposición a partir de estructura y tema |
| tema | theme | Conjunto de decisiones de estilo que se aplica a todo el libro |
| preliminares | front matter | Piezas que preceden al texto principal |
| páginas finales | back matter | Piezas que siguen al texto principal |
| tamaño de corte | trim size | Dimensión final de la página impresa |
| margen interior | gutter margin | Margen que queda hacia el lomo |
| texto reajustable | reflowable text | Texto que se redistribuye según pantalla y preferencias |
| viuda y huérfana | widow and orphan | Línea de un párrafo aislada en una página distinta del resto |
| fuente única | single source | Archivo desde el que se generan todas las versiones |

## Evidencia y criterio de aceptación

El artefacto es un libro de prueba maquetado con una plantilla, con sus exportaciones, y el informe comparativo `comparacion-atticus.md`.

Lista de verificación:

- El manuscrito de partida tiene encabezados reales y ningún formato de relleno.
- El recuento y los nombres de capítulos coinciden con el original.
- Hay al menos página de derechos, un preliminar más y una página final.
- El EPUB se abrió en dos lectores y el PDF se revisó en doble página.
- La comparación usa el mismo material y las mismas medidas en ambas herramientas.
- Las condiciones comerciales citadas llevan fuente y fecha de consulta.
- El informe declara si se usó IA y para qué.

Rúbrica:

- **Insuficiente:** hay archivos exportados sin revisión registrada o la comparación se reduce a preferencias.
- **Suficiente:** la comparación tiene medidas comunes, registra problemas y llega a una decisión.
- **Sólido:** además, separa lo verificado de lo supuesto, muestra los límites con casos provocados y dice bajo qué cambios se revisaría la decisión.

## Límites

Esta clase no es un manual de la interfaz de Atticus. Los nombres de menús y la lista de funciones cambian, y no se reproducen en esta clase; usa la documentación oficial para eso y anota la fecha. Tampoco cubre el diseño de la cubierta, la composición profesional ni las especificaciones de una imprenta concreta.

Las convenciones de un libro varían según país, género y editorial: el orden de los preliminares, el lugar del índice o el aspecto del diálogo no son idénticos en todas partes. Aquí se describen usos frecuentes en español, no obligaciones.

Si usas un asistente de IA para limpiar el manuscrito o redactar una página, revisa cada cambio contra el original, registra el uso y no subas un texto ajeno o confidencial sin permiso. Recuerda que un asistente puede afirmar que una herramienta tiene funciones que no tiene.

En accesibilidad, un interior bonito no garantiza un libro accesible. Comprueba que la estructura de encabezados sea correcta, que las imágenes tengan texto alternativo si la herramienta lo permite y que nada dependa solo del color o de la forma de la letra.

En derechos, las tipografías, los adornos y las imágenes que incluya una plantilla tienen sus propias condiciones de uso. Revísalas antes de usarlos fuera de la aplicación.

### Preguntas frecuentes

**¿Puedo escribir toda la novela dentro de la aplicación?** Puedes, si te resulta cómodo y has comprobado que puedes sacar el texto. En ese caso, exporta copias fechadas con regularidad.

**¿Si mi libro ya está en un procesador, merece la pena?** Depende de cuánto ajuste necesite tu PDF hecho desde el procesador y de cuántos libros prevés. Hazlo con diez páginas antes de decidir.

## Fuentes

- Documentación oficial de Atticus. Respalda funciones, plataformas y condiciones vigentes. (verificada: https://www.atticus.io/; consultada el 2026-12-25; verificadas plataformas y funciones generales; las condiciones de uso no se abrieron).
- W3C, EPUB 3.3. Respalda la estructura y los requisitos del formato de libro digital. (oficial; verificada: https://www.w3.org/TR/epub-33/; consultada el 2026-12-25).
- Documentación oficial de EPUBCheck. Respalda la validación de un archivo EPUB. (verificada: https://www.w3.org/publishing/epubcheck/; consultada el 2026-12-25).
- The Chicago Manual of Style, University of Chicago Press. Respalda el orden convencional de las partes de un libro en el ámbito anglosajón. (ficha confirmada: https://www.chicagomanualofstyle.org/home.html; consultada el 2026-12-25; contenido no consultado).
- José Martínez de Sousa, Manual de estilo de la lengua española. Respalda usos editoriales y ortotipográficos en español. (ficha confirmada: https://trea.es/producto/manual-de-estilo-de-la-lengua-espanola/; consultada el 2026-12-25; contenido no consultado; 5.ª edición, 2012).
- Robert Bringhurst, The Elements of Typographic Style. Respalda criterios de composición de la página. (ficha confirmada: https://lccn.loc.gov/2004053913; consultada el 2026-12-25; contenido no consultado).

## Conexiones y siguiente paso

Esta clase se apoya en Elegir herramientas: criterios y flujo de trabajo, de donde sale la comparación con el mismo material, y en Word y estilos, que explica por qué la estructura declarada sobrevive a una importación. Se relaciona con Reedsy Studio, otra manera de producir un libro desde un entorno integrado, y con Proyecto EPUB + PDF, donde tendrás que generar ambos formatos desde una sola fuente.

La siguiente, Vellum y herramientas de maquetación sencillas, toma la misma categoría y hace la pregunta que aquí quedó abierta: cómo reconocer el momento en que la simplicidad deja de ayudarte y empieza a limitarte.

---

<div align="center">

**[← Clase 24.11](../../24/11/README.md) · [📘 Bloque 24](../../../partes/24-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.13 →](../../24/13/README.md)**

[⏮ Bloque 23](../../../partes/23-autopublicacion-y-plataformas-online.md) · [Bloque 25 ⏭](../../../partes/25-tipografia-diseno-y-produccion-fisica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
