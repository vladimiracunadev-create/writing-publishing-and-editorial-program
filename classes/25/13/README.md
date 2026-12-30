<div align="center">

# 📗 Clase 25.13 — Vellum y herramientas de maquetación sencillas

**Bloque 25 · Software y producción editorial · clase 13 de 29**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 25.12](../../25/12/README.md) · [📘 Bloque 25](../../../partes/25-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 25.14 →](../../25/14/README.md)**

[⏮ Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [Bloque 26 ⏭](../../../partes/26-tipografia-diseno-y-produccion-fisica.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Jefe/a de proyectos editoriales](../../../roles/jefe-proyectos-editoriales.md) · [Diseñador/a editorial y maquetador/a](../../../roles/disenador-editorial-maquetador.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Director/a de audiolibro y productor/a de audio](../../../roles/director-produccion-audio.md)

## Antes de empezar

En la clase anterior preparaste un manuscrito para que una aplicación de escritura y maquetación reconociera su estructura, contaste capítulos, ordenaste las piezas del libro y comparaste dos exportaciones. Aquí vas a reutilizar ese material limpio. La pregunta cambia: ya no es cómo se usa una herramienta guiada, sino cómo se juzga lo que produce y hasta dónde llega.

El caso conductor es ficticio. Lucía Ferrer autopublica novelas cortas de misterio. Su nueva obra, «El inventario de la señora Bru», tiene treinta capítulos breves, varios mensajes de teléfono incrustados en la narración, dos listas de objetos y una carta manuscrita que ella imagina reproducida con letra de puño. Ha visto en libros de otros autores un interior muy cuidado y le han dicho que Vellum lo consigue casi sin esfuerzo. Su ordenador, sin embargo, no es necesariamente el que la aplicación necesita.

Vellum se toma aquí como representante de una familia: aplicaciones de maquetación guiada con estilos predefinidos, vista previa por dispositivo y exportación directa a libro digital y a archivo de imprenta. El sitio oficial, consultado el 2026-12-25, lo ofrece solo para Mac, con macOS 14 o posterior; la plataforma, el precio y la forma de licencia pueden cambiar. Antes de contar con él, revisa la documentación oficial y anota la fecha de consulta.

Vas a producir un interior maquetado, su vista previa en papel y en lector, y un documento `cuatro-decisiones.md` en el que comparas cuatro decisiones de estilo con sus pruebas. Si no tienes acceso a Vellum, puedes hacer el taller completo con otra herramienta guiada; lo que se evalúa es tu juicio.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Describir qué automatiza una maquetación guiada y qué principios tipográficos aplica por ti.
2. Evaluar una apertura de capítulo, un párrafo corriente, una cabecera y una separación de escenas con criterios explícitos.
3. Interpretar una vista previa por dispositivo y saber qué no demuestra.
4. Probar una decisión de estilo cambiando una sola variable.
5. Reconocer las señales de que la simplicidad se ha convertido en un límite.
6. Resolver un contenido especial sin sacrificar la legibilidad ni la accesibilidad.
7. Registrar la dependencia de plataforma como un riesgo del proyecto.

## Por qué importa

Un interior cuidado casi no se nota. Quien lee una novela bien compuesta no piensa en los márgenes ni en la interlínea: sigue la historia. Quien lee una mal compuesta se cansa sin saber por qué, pierde el renglón, tropieza con cortes raros. Las herramientas guiadas ponen un nivel razonable de composición al alcance de quien no ha estudiado tipografía, y eso es un beneficio real.

El problema aparece cuando se confunde «se ve bonito en mi pantalla» con «está bien». Una plantilla puede ser elegante en la miniatura y fatigosa en una página impresa. Puede verse perfecta en la vista previa y comportarse de otra manera en el aparato del lector. Para decidir necesitas saber qué mirar.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Estilos predefinidos | Decisiones tipográficas empaquetadas | Ahorran tiempo y fijan el margen de maniobra |
| Vista previa | Simulación de cómo se mostrará | Orienta temprano, pero no prueba el comportamiento real |
| Exportación directa | Un proyecto genera varios archivos | Reduce copias divergentes del contenido |
| Límites de personalización | Solo se cambia lo que la aplicación expone | Decide qué contenidos caben |
| Plataforma | La aplicación exige un sistema concreto | Afecta coste, colaboración y continuidad |

## La idea, paso a paso

### Qué significa «sencilla»

Una herramienta es sencilla cuando **reduce el número de decisiones que puedes tomar**. No es un defecto. Es su diseño. En un programa profesional puedes fijar la posición de cualquier elemento, definir decenas de estilos y controlar la partición de cada línea. En una guiada eliges un estilo de libro, ajustas unas pocas opciones y la aplicación resuelve el resto.

La reducción funciona porque los libros de texto corrido se parecen mucho entre sí. Tienen capítulos, párrafos, algún cambio de escena y pocas excepciones. Quien diseña la aplicación puede anticipar esos casos y dar para cada uno una solución probada. Tú compras, o tomas prestado, el criterio de otra persona.

La consecuencia es doble. Mientras tu libro sea un caso previsto, obtendrás un resultado bueno y consistente con poco trabajo. Cuando tu libro traiga un caso no previsto, no habrá dónde resolverlo, o la solución será un arreglo frágil. Por eso la primera tarea no es explorar plantillas, sino **hacer el inventario de lo especial** que tiene tu manuscrito.

El inventario de Lucía es este: mensajes de teléfono, dos listas, una carta que quiere «manuscrita», treinta aperturas de capítulo con títulos que son nombres de objetos, y ningún índice analítico ni notas. Cada uno de esos elementos se prueba antes de decidir.

### Los principios que la herramienta aplica por ti

Si no sabes qué está haciendo la aplicación, no puedes juzgarlo. Estos son los elementos que conviene mirar.

**La mancha y los márgenes.** La mancha es el bloque de página ocupado por texto. Los márgenes la rodean y cumplen funciones: dejan sitio para sostener el libro, para la encuadernación y para el descanso de la vista. El margen interior debe crecer con el número de páginas.

**La longitud de línea.** Una línea demasiado larga hace difícil volver al principio de la siguiente; una demasiado corta corta las frases en exceso y obliga a muchos saltos. Como orientación usada con frecuencia en tipografía, se busca algo en torno a las sesenta o setenta pulsaciones en texto corrido, sin que sea una ley. Depende de la letra, del tamaño y del tipo de texto.

**La interlínea.** Es la distancia entre líneas. Poca apelmaza; mucha deshace el párrafo y aumenta las páginas y, con ellas, el coste de impresión.

**La sangría y el primer párrafo.** En narrativa es habitual sangrar la primera línea de cada párrafo, salvo el que sigue a un título o a un cambio de escena. La sangría marca el comienzo; si el párrafo ya empieza donde empieza el capítulo, no hace falta.

**La justificación y la partición.** El texto justificado alinea ambos márgenes repartiendo el espacio entre palabras. Para hacerlo bien necesita dividir palabras. Sin partición aparecen huecos grandes; con partición en un idioma mal declarado aparecen cortes incorrectos.

**Las cabeceras y los folios.** El folio es el número de página. La cabecera suele repetir autor, título o capítulo. En las páginas de apertura de capítulo normalmente se omite, porque el título ya está a la vista.

Cuando abras la vista previa, recorre esta lista. Es la diferencia entre «me gusta» y «la línea es cómoda, el primer párrafo no lleva sangría y la cabecera desaparece en las aperturas».

### La apertura de capítulo

Es lo que más diferencia un estilo de otro y lo que más atrae la atención al elegir. Suele combinar cuánto espacio queda arriba, cómo se presenta el número, cómo se presenta el título, si hay un adorno o una imagen y cómo arranca el primer párrafo, con capitular, versalitas o nada.

Evalúala con el peor caso de tu libro, no con el más corto. Busca el título más largo, el capítulo que empieza con diálogo, el que empieza con una fecha o una cifra y el que empieza con un mensaje de teléfono. Lucía descubre que un capítulo abre con «17:40. No vengas.» Una capitular que toma la cifra «1» y deja el «7» en el cuerpo convierte la hora en algo ilegible.

Piensa también en el ritmo. Treinta aperturas con gran espacio superior en un libro de capítulos de cuatro páginas significan mucho blanco. No es un error, pero cuesta papel y puede dar sensación de interrupción. Si la herramienta permite reducir ese espacio o elegir que los capítulos empiecen en cualquier página y no solo en la derecha, compara el número total de páginas en ambos casos.

### Separaciones, mensajes y listas

La **separación de escena** debe ser visible incluso cuando cae al final o al principio de una página. Un simple blanco no cumple esa condición. Un adorno o tres asteriscos centrados sí. Comprueba cómo lo trata la herramienta en un salto de página.

Los **mensajes de teléfono** plantean una tentación: imitar la pantalla con globos, colores o alineación a izquierda y derecha. Antes de hacerlo pregúntate qué necesita saber quien lee: quién habla y cuándo. Eso se puede expresar con sangrado, con el nombre delante y con una tipografía ligeramente distinta. Los globos dibujados pueden verse bien en un soporte y romperse en otro. El color no existe en muchos lectores de tinta electrónica. Si la herramienta ofrece un elemento propio para este tipo de contenido, pruébalo con letra grande antes de adoptarlo.

Las **listas** deben ser listas de verdad, no líneas que empiezan con un guion escrito. Así el libro digital declara su estructura y un lector de pantalla puede anunciarla.

La **carta manuscrita** es el caso más interesante. Si la reproduce como imagen, conserva el efecto visual, pero el texto deja de poder ampliarse, buscarse o leerse en voz alta, y en un lector pequeño puede resultar diminuto. Si la compone como texto con un estilo de cita y una letra cursiva, pierde el dibujo del trazo y conserva todo lo demás. Una solución intermedia es el texto compuesto como carta y, aparte, una imagen decorativa de la firma con texto alternativo. La decisión correcta depende de si la forma de la letra es información del relato. Si la detective deduce algo por la forma de una «g», el lector necesita verla y necesita además una descripción escrita.

### La vista previa por dispositivo

Las herramientas guiadas suelen mostrar cómo quedará el libro en varios aparatos: un teléfono, una tableta, un lector de tinta electrónica, la página impresa. Es muy útil para descubrir pronto que un título se parte mal en pantalla estrecha.

Pero una vista previa es un **cálculo de la propia aplicación sobre cómo cree que se comportará otro programa**. El lector real puede imponer su tipografía, su interlínea, sus márgenes y su color de fondo. Puede ignorar parte de la hoja de estilo. Puede haber cambiado desde que la aplicación se actualizó.

Por eso la regla es: la vista previa sirve para descartar, no para aprobar. Si algo se ve mal allí, corrígelo. Si se ve bien, pásalo por lectores reales y, para el papel, pide o imprime una prueba. Para el papel, imprimir unas páginas en tu impresora al tamaño exacto, sin ajustar a la hoja, y recortarlas ya te dice más sobre el cuerpo de letra que cualquier pantalla.

![Comparación entre lo que se controla en la edición en papel y lo que se controla en un lector digital reajustable](../../../assets/diagramas/clases/25-13-2.svg)

La comparación muestra por qué un mismo proyecto da dos resultados con distinto grado de control. En el papel, lo que apruebas es lo que se imprime, salvo variaciones de producción. En el lector, apruebas una intención que el aparato interpreta. El esquema no vale para el EPUB de diseño fijo, que se usa en otros tipos de libro y no es lo habitual en una novela.

### Imágenes dentro de un interior guiado

Aunque tu libro sea de texto, es probable que quiera alguna imagen: un plano, un adorno de apertura, una firma, un logotipo de colección. Las herramientas guiadas suelen admitirlas con pocas opciones de tamaño y posición, y eso tiene consecuencias.

La primera es que la imagen no se quedará donde tú la imaginas. En un texto reajustable no hay «abajo a la derecha de la página 40», porque la página 40 no existe igual en todos los aparatos. La imagen va **anclada a un punto del texto** y aparece allí. Escribe tu narración de modo que no dependa de la posición: «el plano que sigue» funciona; «el plano de la página de la izquierda» no.

La segunda es la calidad. En papel, una imagen pequeña estirada se ve borrosa o con dientes. Antes de insertarla calcula si sus píxeles alcanzan para el tamaño impreso, algo que verás con detalle en la clase sobre tratamiento de imagen. No confíes en que se vea bien en pantalla, porque la pantalla suele mostrarla mucho más pequeña.

La tercera es la sangre, es decir, la imagen que llega hasta el borde cortado. Requiere que el archivo tenga un margen exterior que la guillotina eliminará. No todas las herramientas guiadas lo generan y no todos los servicios de impresión lo admiten en un interior. Si tu libro depende de imágenes a sangre, comprueba este punto antes que cualquier otro.

La cuarta es la descripción. Un adorno puramente decorativo no necesita que un lector de pantalla lo anuncie una y otra vez; un plano sí necesita una descripción que diga lo que el lector debe saber de él. Averigua si la aplicación permite escribir ese texto alternativo. Si no lo permite y el plano es necesario para entender el relato, puedes añadir la descripción en el propio texto, donde beneficia a todos.

### Corregir con la herramienta en medio

La maquetación no es el último paso del texto. Después de ver el libro compuesto aparecen erratas, líneas feas y dudas. Conviene tener previsto cómo entran esas correcciones.

Quien corrige necesita ver las páginas, no el proyecto. Lo habitual es entregarle el PDF exportado para que marque sobre él, y que una sola persona traslade las marcas al proyecto. Así se evita que dos copias del texto evolucionen por separado. Acordad de antemano cómo se identifica cada marca: número de página, línea y cambio propuesto. Las páginas cambian al corregir, de modo que la referencia vale solo para la versión que se envió; pon la fecha y la versión en el nombre del archivo, por ejemplo `inventario-bru-pruebas-v1.pdf`.

Cada cambio puede mover las líneas siguientes. Una palabra añadida arrastra un párrafo, el párrafo empuja una línea a la página siguiente y de pronto hay una viuda nueva o un capítulo que termina con una sola línea. Por eso, tras integrar las correcciones, no basta con mirar los puntos cambiados: recorre las páginas desde cada cambio hasta el final del capítulo.

Hay una distinción útil entre corregir errores y ajustar la página. Corregir una errata siempre se hace. Reescribir una frase para que una línea suba es una intervención en el texto que debe aprobar quien lo firma. En una maquetación profesional se ajusta a menudo con el espaciado; en una guiada quizá no puedas, y la tentación de tocar las palabras es mayor. Regístralo cuando ocurra.

Cierra con una comparación de versiones. Extrae el texto de la versión anterior y de la nueva, o compara los manuscritos maestros, y confirma que solo cambió lo acordado. Es un control barato que detecta el párrafo borrado por un arrastre accidental.

### Cambiar una decisión cada vez

La facilidad de cambiar de estilo invita a probar combinaciones al azar. Se acaba con una preferencia que no sabes explicar. Es mejor un procedimiento pequeño.

![Ciclo de cuatro pasos para decidir un estilo: formular la duda, cambiar una sola cosa, mirar en los dos soportes y registrar](../../../assets/diagramas/clases/25-13-3.svg)

El ciclo dice que cada vuelta responde una sola duda. Su valor está en el segundo paso: si cambias a la vez la letra, el tamaño y la interlínea y el resultado mejora, no sabes cuál de las tres cosas lo hizo. El ciclo deja de ser práctico cuando la herramienta solo permite cambiar estilos completos; en ese caso compara los paquetes enteros y anota que no puedes separar las variables.

Las cuatro decisiones que se proponen para el taller son: apertura de capítulo, adorno de escena, cuerpo e interlínea, y contenido de cabeceras. Para cada una formula la duda, por ejemplo «¿el cuerpo pequeño ahorra páginas sin cansar?», y decide de antemano cómo lo vas a comprobar.

### Exportación directa

La comodidad de generar todos los archivos desde un proyecto es su mayor ventaja. Evita que la edición en papel y la digital acumulen diferencias. Para que se mantenga, las correcciones deben hacerse en el proyecto y los archivos exportados no deben retocarse a mano. Si editas el EPUB con otra herramienta para arreglar un detalle, la siguiente exportación borrará el arreglo. Si es inevitable, documéntalo como un paso fijo que se repite tras cada exportación.

Muchas aplicaciones generan archivos ajustados a tiendas concretas. Comprueba qué cambia entre ellos; a veces son metadatos o enlaces, a veces nada relevante. Los requisitos de cada tienda son políticas comerciales que cambian, así que verifícalos en su documentación y anota la fecha.

Antes de dar por terminado, valida el EPUB y ábrelo fuera de la aplicación. En el PDF comprueba tamaño de página, fuentes incrustadas y márgenes. Las propiedades del documento en un visor de PDF suelen mostrar el tamaño y las fuentes.

### La dependencia de plataforma

Una aplicación disponible para un solo sistema operativo condiciona más que la compra. Si tu correctora necesita abrir el proyecto y no tiene ese sistema, no podrá. Si tu ordenador se estropea, necesitas otro del mismo tipo para volver a exportar. Si la empresa deja de actualizar el programa, un sistema futuro podría no ejecutarlo.

Nada de esto obliga a descartarla. Obliga a protegerte: conserva el manuscrito maestro en un formato abierto o muy extendido, guarda los archivos finales de cada edición, anota la versión de la aplicación y las opciones elegidas, y ten escrito cómo rehacerías el libro con otra herramienta. Ese último párrafo es tu plan de salida.

Usar servicios que ofrecen un equipo remoto para ejecutar un programa de otra plataforma es posible en algunos casos, pero añade coste, subida de originales a terceros y condiciones de licencia que hay que leer. No lo des por resuelto sin comprobarlo.

### Señales de que la simplicidad ya es un límite

Reconócelas pronto:

- Estás escribiendo espacios, saltos o caracteres invisibles para forzar una posición.
- Conviertes texto en imagen para que se vea como quieres.
- Mantienes una lista de retoques que hay que repetir después de cada exportación.
- Cambias tu contenido para que quepa en la plantilla y el cambio empeora el libro.
- No puedes cumplir un requisito de la imprenta o de la tienda.

Una sola señal en un punto menor puede tolerarse. Varias, o una sola en un punto central del libro, indican que necesitas otra herramienta. Cambiar a mitad cuesta menos de lo que parece si tu manuscrito tiene estilos limpios.

![Cuatro cuadrantes que cruzan la complejidad del contenido con la necesidad de control visual para orientar la elección](../../../assets/diagramas/clases/25-13-1.svg)

La matriz sitúa la decisión en dos ejes: cuánto se aparta tu contenido del texto corrido y cuánto control visual necesitas de verdad. Muchas personas creen estar en el cuadrante de mucho control porque imaginan posibilidades que su libro no requiere. La figura sirve para orientar y no para medir: la frontera entre cuadrantes la decides con pruebas sobre tus casos especiales.

## Ejemplo guiado

El caso es inventado. Lucía prepara «El inventario de la señora Bru».

**Paso 1. Inventario de lo especial.** Anota: cuatro tandas de mensajes, dos listas, una carta, títulos largos en tres capítulos («La cucharilla que no era de plata»), un capítulo que abre con una hora.

**Paso 2. Acceso.** Comprueba en la documentación oficial en qué sistemas funciona la aplicación y anota la fecha. Su equipo no está entre ellos. Una amiga le presta el suyo para una tarde. Escribe en su registro: «Riesgo: no puedo reexportar sola. Guardar manuscrito maestro y archivos finales».

**Paso 3. Fragmento de prueba.** En lugar de importar todo, prepara un documento de doce páginas con todos los casos especiales. Este es el fragmento de mensajes tal como estaba:

> [Bru] ¿has visto la cucharilla?? :(
> [Nora] cuál
> [Bru] LA de plata

Lo reescribe como texto narrativo compuesto:

> &emsp;**Bru:** ¿Has visto la cucharilla?
>
> &emsp;**Nora:** ¿Cuál?
>
> &emsp;**Bru:** La de plata.

La segunda versión pierde los signos repetidos y el emoticono. Lucía decide que la urgencia de Bru puede mostrarse en la acción siguiente, y conserva la mayúscula de «LA» solo si el personaje la usaría. Es una decisión literaria, no técnica, y por eso la toma ella y no la herramienta.

**Paso 4. Estilos.** Prueba tres. Elige uno cuya apertura usa versalitas y no capitular, porque el capítulo de la hora queda legible. Activa el inicio de capítulo en cualquier página y observa que el libro pierde un buen número de páginas en blanco. Anota el recuento de la aplicación en ambos casos.

**Paso 5. La carta.** La forma de la letra no es una pista del misterio. La compone como texto con estilo de carta. Así se amplía y se lee en voz alta.

**Paso 6. Vista previa y prueba real.** En la vista previa de teléfono el título largo ocupa tres líneas, aceptable. Exporta y abre en un lector real: el adorno de escena se ve, pero la tipografía elegida es sustituida por la del lector. Lo registra como comportamiento esperado.

**Paso 7. Papel.** Imprime cuatro páginas a escala exacta y las recorta. El cuerpo le parece pequeño. Sube un paso, vuelve a imprimir y compara. Acepta unas páginas más.

**Resultado.** Su documento de decisiones tiene cuatro entradas como esta: «Cuerpo: probé dos tamaños impresos a escala; el menor me obligaba a acercar la página; elijo el mayor; coste: más páginas; revisar lomo de cubierta». Cada entrada se puede discutir porque dice qué se probó.

## Práctica

**Materiales.** El manuscrito limpio de la clase anterior, una herramienta guiada a la que tengas acceso legítimo, un lector de EPUB, un visor de PDF y, si es posible, una impresora.

**Tiempo estimado.** Unas tres horas.

1. **Inventario (20 minutos).** Lista los elementos especiales en `inventario.md`.
2. **Fragmento de prueba (30 minutos).** Reúne en diez o doce páginas todos los casos, incluido el título más largo.
3. **Maquetación (30 minutos).** Importa, elige un estilo de partida y verifica estructura.
4. **Cuatro decisiones (50 minutos).** Aplica el ciclo a apertura, adorno, cuerpo e interlínea y cabeceras. Guarda capturas o páginas de cada alternativa.
5. **Exportación (20 minutos).** Genera `interior-prueba.pdf` y `interior-prueba.epub`.
6. **Prueba fuera (30 minutos).** Abre el EPUB en un lector y cambia tamaño y fondo; imprime cuatro páginas a escala.
7. **Registro (20 minutos).** Redacta `cuatro-decisiones.md` con duda, alternativas, prueba, elección y coste, más el plan de salida.

**Entregables.** `inventario.md`, los dos archivos exportados y `cuatro-decisiones.md`.

## Ejercicios

**1. Mirar con lista.** Toma una novela impresa que tengas a mano y describe márgenes, sangría, apertura, cabecera y separación de escenas.

*Criterio de aceptación:* cinco observaciones concretas y ninguna del tipo «se ve bien».

*Pista:* mira dónde desaparece la cabecera y qué hace el primer párrafo tras un blanco.

**2. El peor caso.** Identifica en tu texto el título, el comienzo y el elemento que más probablemente romperán una plantilla.

*Criterio de aceptación:* explicas el mecanismo por el que cada uno puede fallar.

*Solución comentada:* los candidatos típicos son títulos largos, aperturas con cifra, raya o comilla, y contenido con varias columnas. La razón es que las plantillas suponen una primera letra ordinaria y una sola columna.

**3. Imagen o texto.** Para una carta, un cartel y un mapa, decide cuál va como imagen.

*Criterio de aceptación:* cada decisión indica qué gana, qué pierde y qué texto alternativo lleva.

*Pista:* pregunta si la forma visual es información.

**4. Una variable.** Compara dos interlíneas sin cambiar nada más y registra páginas totales e impresión de lectura.

*Criterio de aceptación:* el registro permite repetir la prueba.

**5. Vista previa frente a realidad.** Compara la vista previa con dos lectores reales y anota tres diferencias o declara que no las hallaste y cómo buscaste.

*Criterio de aceptación:* se indican los lectores, sus ajustes y la fecha.

*Pista:* prueba el tamaño de letra máximo y el modo oscuro.

**6. Plan de salida.** Escribe cómo rehacer el libro si mañana no pudieras abrir la aplicación.

*Criterio de aceptación:* nombra el archivo fuente, las decisiones de estilo anotadas, la herramienta alternativa y lo que se perdería.

*Solución comentada:* si no puedes nombrar el archivo fuente en una frase, aún no tienes plan.

**7. Ronda de corrección.** Introduce cinco cambios marcados sobre el PDF de prueba, trasládalos al proyecto y vuelve a exportar.

*Criterio de aceptación:* el registro muestra los cinco cambios aplicados, las páginas afectadas después de cada uno y ninguna modificación no solicitada.

*Pista:* incluye un cambio que añada una línea entera al comienzo de un capítulo y observa hasta dónde llega su efecto.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Capitular que rompe horas o diálogos | Se eligió la apertura con el caso fácil | Probar con el peor comienzo del libro |
| Escenas que se funden | Separación hecha con un blanco | Usar un elemento visible y declarado |
| Huecos grandes entre palabras | Justificación sin partición correcta | Declarar el idioma y revisar las líneas |
| Letra incómoda en papel | Se decidió mirando la pantalla | Imprimir a escala y recortar |
| Arreglos que se pierden | Se retocó el archivo exportado | Corregir en el proyecto o documentar el paso |
| No se puede reexportar | Dependencia de un equipo ajeno | Guardar fuente, finales y plan de salida |
| Texto ilegible al ampliar | Se usó imagen para texto | Componerlo como texto con estilo |

El error más costoso es maquetar el libro entero antes de probar los casos especiales. Se descubre el límite al final, cuando hay horas invertidas y la tentación de forzar la plantilla es mayor. El fragmento de prueba de doce páginas existe para evitarlo.

El segundo es atribuir a la herramienta un juicio que es tuyo. La aplicación no sabe si el emoticono pertenece a la voz del personaje, si la carta necesita verse dibujada o si treinta aperturas amplias convienen a tu ritmo. Te ofrece opciones; el criterio lo pones tú.

## Autoevaluación

**1. ¿Qué hace que una herramienta sea sencilla y por qué eso es a la vez ventaja y riesgo?**

<details><summary>Respuesta</summary>

Reduce las decisiones disponibles. Ahorra trabajo y da consistencia en los casos previstos, pero no ofrece salida para los que no anticipó.

</details>

**2. ¿Por qué se prueba con el título más largo y no con uno corriente?**

<details><summary>Respuesta</summary>

Porque los fallos aparecen en los extremos. Si el diseño resuelve el peor caso, los corrientes no suelen dar problemas.

</details>

**3. ¿Qué puede y qué no puede demostrar una vista previa?**

<details><summary>Respuesta</summary>

Puede revelar problemas evidentes. No puede demostrar cómo se comportará un lector concreto, que aplica sus propias preferencias y su propio motor.

</details>

**4. ¿Cuándo tiene sentido reproducir un texto como imagen?**

<details><summary>Respuesta</summary>

Cuando la forma visual es información necesaria. Aun así debe acompañarse de texto alternativo o de la transcripción, porque la imagen no se amplía ni se lee en voz alta.

</details>

**5. Cambiaste letra e interlínea a la vez y te gusta más. ¿Qué sabes?**

<details><summary>Respuesta</summary>

Que la combinación te gusta más, pero no qué cambio lo produjo ni si el otro empeora algo. Hay que repetir separando variables si la herramienta lo permite.

</details>

**6. ¿Qué dos señales indican que necesitas otra herramienta?**

<details><summary>Respuesta</summary>

Por ejemplo, forzar posiciones con caracteres invisibles y mantener retoques manuales tras cada exportación. Ambas muestran que trabajas contra el programa.

</details>

**7. ¿Cómo se registra la dependencia de plataforma?**

<details><summary>Respuesta</summary>

Como un riesgo con su consecuencia y su mitigación: quién no puede abrir el proyecto, qué se guarda fuera y cómo se rehace el libro.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| mancha | text block | Área de la página ocupada por el texto |
| interlínea | leading | Distancia vertical entre líneas de base |
| sangría de primera línea | first-line indent | Espacio al inicio de un párrafo |
| apertura de capítulo | chapter opening | Disposición de la primera página de un capítulo |
| folio | folio | Número de página |
| versalitas | small caps | Mayúsculas dibujadas a la altura de las minúsculas |
| capitular | drop cap | Letra inicial de mayor tamaño que ocupa varias líneas |
| vista previa | preview | Simulación del resultado dentro de la aplicación |
| plan de salida | exit plan | Forma prevista de rehacer el trabajo sin la herramienta |

## Evidencia y criterio de aceptación

El artefacto es un interior maquetado con su vista previa y el documento `cuatro-decisiones.md`.

Lista de verificación:

- Existe un inventario de elementos especiales y cada uno fue probado.
- Hay cuatro decisiones de estilo con alternativas comparadas y prueba descrita.
- El EPUB se abrió fuera de la aplicación y el PDF se revisó a tamaño real o impreso.
- Ningún texto necesario quedó solo como imagen sin alternativa.
- El plan de salida está escrito.
- Las condiciones de plataforma y licencia llevan fecha de consulta.

Rúbrica:

- **Insuficiente:** se eligió un estilo por apariencia sin probar casos especiales.
- **Suficiente:** las cuatro decisiones tienen razón y prueba, y el resultado abre correctamente.
- **Sólido:** además, reconoce límites con ejemplos, distingue lo que mostró la vista previa de lo que mostraron los lectores y deja el proyecto reproducible.

## Límites

No se enseña la interfaz de Vellum ni de ninguna aplicación concreta, y no se afirman sus funciones actuales. Las cifras orientativas de longitud de línea son una convención tipográfica, no una norma, y varían con la letra, el idioma y el público. Los libros ilustrados, académicos o técnicos tienen exigencias que aquí no se tratan.

Un asistente de IA puede ayudarte a generar el fragmento de prueba con casos extremos, pero no puede mirar tus páginas impresas por ti. Si reescribe mensajes o cartas, revisa que no cambie la voz del personaje y registra el uso.

En accesibilidad, usa listas, encabezados y citas reales, ofrece texto alternativo y no confíes la identificación de hablantes al color. En derechos, los adornos y tipografías incluidos en una aplicación tienen condiciones propias; si exportas un archivo que las incrusta, comprueba que tu licencia lo permite. No copies de otro libro un adorno o diseño reconocible.

### Preguntas frecuentes

**¿Vellum es mejor que Atticus?** No hay una respuesta general. Depende de tu equipo, de tu contenido y de las condiciones del momento. Compara con el mismo material.

**¿Puedo usar la herramienta solo para el EPUB?** Sí, si el resultado sirve y puedes justificar el coste. Vigila entonces que el texto del papel y el digital salgan de la misma fuente corregida.

**¿Qué hago si el estilo que me gusta falla en un solo capítulo?** Primero averigua si el fallo viene del texto, como un título muy largo, o del diseño. Si es del título, pregúntate si acortarlo mejora el libro; si no lo mejora, prueba otro estilo. No conviene tener un capítulo compuesto con trucos, porque cada nueva exportación obliga a comprobarlo y la siguiente persona que abra el proyecto no sabrá por qué está así. Anota el caso en tu registro: es la clase de detalle que dentro de un año habrás olvidado.

**¿Y si quiero el mismo diseño en toda una colección?** Guarda por escrito cada opción elegida, además de la plantilla: tamaño de corte, cuerpo, interlínea, apertura, adorno y cabeceras. Con esa ficha podrás repetir el aspecto en el libro siguiente aunque la aplicación cambie, y también explicárselo a quien haga las cubiertas para que interior y exterior parezcan de la misma familia.

## Fuentes

- Documentación oficial de Vellum. Respalda plataforma, funciones de exportación y condiciones. (verificada: https://vellum.pub/ , https://help.vellum.pub/; consultada el 2026-12-25; el precio no se comprobó).
- Robert Bringhurst, The Elements of Typographic Style. Respalda longitud de línea, interlínea y composición de la página. (ficha confirmada: https://lccn.loc.gov/2004053913; consultada el 2026-12-25; contenido no consultado).
- Jost Hochuli, El detalle en la tipografía. Respalda el cuidado de letra, palabra, línea y columna. (ficha confirmada: https://services.dnb.de/sru/dnb?version=1.1&operation=searchRetrieve&query=idn%3D993107346&recordSchema=oai_dc; consultada el 2026-12-25; contenido no consultado; registro de la edición inglesa, Detail in Typography, Hyphen Press, 2008).
- W3C, EPUB 3.3. Respalda el carácter reajustable y la estructura del libro digital. (oficial; verificada: https://www.w3.org/TR/epub-33/; consultada el 2026-12-25).
- W3C, Web Content Accessibility Guidelines (WCAG) 2.2. Respalda criterios sobre texto alternativo y uso del color. (oficial; verificada: https://www.w3.org/TR/WCAG22/; consultada el 2026-12-25).

## Conexiones y siguiente paso

Se apoya en Atticus, con el mismo manuscrito limpio, y en Elegir herramientas: criterios y flujo de trabajo, para registrar riesgos. Se relaciona con Kindle Create, otra herramienta guiada orientada a una plataforma, y con QA digital, donde la prueba en lectores reales se vuelve un procedimiento.

La siguiente, Adobe InDesign, está en el extremo opuesto: casi todo se puede decidir. Verás qué se gana con ese control y cuánto trabajo y disciplina exige para no convertirse en un desorden más difícil de corregir que el de cualquier plantilla.

---

<div align="center">

**[← Clase 25.12](../../25/12/README.md) · [📘 Bloque 25](../../../partes/25-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 25.14 →](../../25/14/README.md)**

[⏮ Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [Bloque 26 ⏭](../../../partes/26-tipografia-diseno-y-produccion-fisica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
