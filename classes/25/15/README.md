<div align="center">

# 📗 Clase 25.15 — Affinity Publisher

**Bloque 25 · Software y producción editorial · clase 15 de 29**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 25.14](../../25/14/README.md) · [📘 Bloque 25](../../../partes/25-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 25.16 →](../../25/16/README.md)**

[⏮ Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [Bloque 26 ⏭](../../../partes/26-tipografia-diseno-y-produccion-fisica.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Jefe/a de proyectos editoriales](../../../roles/jefe-proyectos-editoriales.md) · [Diseñador/a editorial y maquetador/a](../../../roles/disenador-editorial-maquetador.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Director/a de audiolibro y productor/a de audio](../../../roles/director-produccion-audio.md)

## Antes de empezar

En la clase sobre Adobe InDesign aprendiste los cuatro niveles de una maqueta: documento, página maestra, marco y estilo. También aprendiste a comprobar antes de exportar y a abrir el resultado fuera del programa. Esta clase aplica los mismos conceptos a otra aplicación y añade una habilidad nueva: **evaluar una alternativa** sin confundir lo diferente con lo peor ni lo barato con lo suficiente.

El caso conductor es inventado. Nora Salgado dirige una asociación vecinal que publica cada año dos materiales: un folleto de dieciséis páginas sobre las fiestas del barrio y un libro pequeño de memorias, del que ahora tiene listo el primer capítulo. No puede asumir pagos recurrentes altos y ha oído que Affinity Publisher es una alternativa de maquetación profesional. Su diseñador voluntario, Iván, usa InDesign en su trabajo y quiere saber si podrán intercambiar archivos.

Vas a producir un capítulo maquetado con estilos, su exportación a PDF y una tabla de diferencias con InDesign. Si no tienes InDesign, compara con los conceptos y el comportamiento descritos en la clase anterior o con la otra herramienta que hayas usado, y declara qué no pudiste verificar.

Una precisión importante sobre las condiciones comerciales. Affinity Publisher pertenece a una familia de programas que ha cambiado de propietario y de forma de comercialización a lo largo del tiempo, y es posible que su nombre, su licencia o su presentación no sean los que leas en materiales antiguos. **No des por hecho que se vende mediante pago único ni que funciona de una manera concreta.** La página oficial de Affinity, consultada el 2026-12-25, la presenta como una aplicación gratuita que exige una cuenta de Canva e incluye las herramientas de maquetación; antes de decidir, revísala de nuevo y anota la fecha de consulta.

Dato con fecha, consultado el 25 de diciembre de 2026: la prensa especializada informó de que en octubre de 2025 Canva reunió Affinity Photo, Designer y Publisher en una sola aplicación gratuita, con algunas funciones reservadas a una suscripción, y dejó de vender las aplicaciones por separado (MacRumors, «Canva relaunches Affinity as free app», 31 de octubre de 2025). Las condiciones pueden haber cambiado de nuevo: revísalas antes de decidir.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Trasladar los conceptos de maestras, estilos, marcos enlazados y preflight a una aplicación distinta.
2. Maquetar un capítulo y un folleto con la misma disciplina de estilos.
3. Aprovechar la integración entre maquetación, imagen y vector sabiendo sus riesgos.
4. Exportar un PDF para un destino concreto y verificarlo.
5. Probar el intercambio de archivos con otra herramienta y clasificar las diferencias.
6. Redactar una recomendación con condiciones que indiquen cuándo cambiaría.

## Por qué importa

Muchas publicaciones se hacen fuera de las grandes editoriales: asociaciones, bibliotecas, autores, centros educativos. Tienen necesidades reales de maquetación y presupuestos pequeños. Elegir una alternativa puede ser una buena decisión o una trampa que se descubre cuando la imprenta rechaza un archivo o cuando un colaborador no puede abrirlo.

La diferencia está en el método. Quien cambia de herramienta porque «es igual pero más barata» no ha comprobado ninguna de las dos afirmaciones. Quien dice «para mis publicaciones cumple estos cinco requisitos, falla en este y lo resuelvo así» sabe lo que hace y puede explicarlo a su junta, a su editor o a su imprenta.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Estilos y maestras | Los mismos principios con otros nombres y opciones | El conocimiento se transfiere |
| Integración con imagen y vector | Herramientas de una familia comparten formato | Ahorra pasos y puede ocultar el archivo original |
| Importación de intercambio | Se lee un formato de otro programa | Condiciona la colaboración |
| Exportación a PDF | Ajustes de sangre, color y norma | Es el producto que llega a la imprenta |
| Licencia y continuidad | Condiciones del proveedor en el tiempo | Afecta si podrás abrir el trabajo mañana |

## La idea, paso a paso

### Conceptos que viajan

Lo primero que descubrirás es que casi todo lo importante tiene equivalente. Hay páginas maestras, estilos de párrafo y de carácter con herencia, marcos de texto que se enlazan, imágenes colocadas, tablas, índices, tabla de contenido, comprobación previa y exportación a PDF. Los nombres y la ubicación de las opciones cambian; el razonamiento no.

Conviene hacer una **tabla de correspondencias** el primer día. En una columna anota el concepto tal como lo aprendiste; en otra, cómo se llama y dónde está en el programa nuevo; en una tercera, una observación: «igual», «funciona de otra manera» o «no lo encontré». La tercera etiqueta es valiosa y honesta. «No lo encontré» no significa «no existe»: significa que debes buscar en la documentación antes de afirmar nada.

El riesgo de transferir conceptos es la **falsa familiaridad**. Dos botones con el mismo nombre pueden comportarse de manera distinta. Un ejemplo frecuente entre programas de maquetación es la forma de aplicar una maestra ya usada en una página con contenido, o cómo se desprende un elemento heredado para modificarlo. Pruébalo en un documento pequeño antes de confiar en la costumbre.

### Documento y maestras

El punto de partida sigue siendo el mismo: especificaciones antes que diseño. Para el libro de memorias, Nora necesita tamaño de corte, margen interior, sangre y condiciones de color de la imprenta del barrio. Para el folleto, además, necesita saber el tipo de encuadernación. Un folleto grapado por el centro obliga a que el número total de páginas sea **múltiplo de cuatro**, porque cada hoja plegada aporta cuatro páginas. Dieciséis funciona; diecisiete no.

El grapado produce además un efecto llamado **desplazamiento** o arrastre: las hojas interiores sobresalen un poco respecto de las exteriores y, al cortar, pierden algo de margen exterior. En dieciséis páginas es pequeño; en muchas más, visible. No lo corrijas a ciegas: pregunta a la imprenta si lo compensa ella en la imposición.

La **imposición** es la colocación de las páginas en los pliegos para que, al doblar, queden en orden. Normalmente la hace la imprenta. Entrega páginas sueltas en orden salvo que te pidan otra cosa, y no confundas la vista de páginas enfrentadas con un PDF impuesto.

Las maestras del capítulo de memorias son dos: texto corriente y apertura. El folleto necesita quizá tres: texto con columnas, página de fotografías y programa de actos.

### Estilos y flujo de texto

Define los estilos antes de colocar el texto largo y conserva las mismas funciones que en tu trabajo anterior: texto base, primer párrafo, título, pie de foto, cita, nota. Si importas un documento de procesador, comprueba qué ocurre con los estilos de origen. Puede que lleguen como estilos nuevos, que haya que fusionar con los tuyos, o que llegue formato local sobre el texto. Revísalo en el primer capítulo, no en el último.

Los marcos enlazados funcionan según la lógica conocida: el texto pasa al siguiente marco, y lo que no cabe queda oculto con un aviso. Busca cómo señala el programa ese desbordamiento y cómo lo detecta la comprobación previa.

Para un libro de memorias con testimonios, un recurso útil es un estilo distinto para la voz citada. Fragmento de muestra, escrito para este ejemplo:

> El año que se inundó la calle Baja, mi madre subió las sillas a la mesa y nos sentó encima de ellas. Desde allí arriba cenamos.
>
> Nadie del barrio recuerda la fecha exacta, pero todos recuerdan las sillas.

El primer párrafo es testimonio; el segundo, comentario de quien edita. Si ambos usan el texto base, el lector no sabe quién habla. Si el testimonio usa un estilo de cita con sangrado, se distingue sin depender de un color.

### Columnas, rejilla y texto alrededor de imágenes

El folleto plantea un problema que el libro de memorias casi no tiene: meter información variada en poco espacio sin que parezca un montón. La herramienta para eso es la **retícula**, una división de la página en columnas y espacios que se repite. No es una jaula; es un acuerdo sobre dónde pueden empezar y terminar las cosas.

Para dieciséis páginas de fiestas bastan dos o tres columnas. Una columna única en una página ancha produce líneas larguísimas. Tres columnas en una página pequeña producen líneas de cuatro palabras, con la justificación abriendo huecos. Prueba con tu texto real y lee un párrafo entero en papel antes de decidir. Si las columnas son estrechas, el texto alineado a la izquierda sin justificar suele dar mejor resultado que el justificado.

El **medianil** es el espacio entre columnas. Si es demasiado fino, el ojo salta de una a la otra; si es demasiado ancho, las columnas parecen piezas sueltas. Fíjalo en el documento y no lo improvises en cada página.

Los programas de maquetación permiten **ceñir texto** a una imagen: el texto la rodea. Es útil con moderación. Comprueba tres cosas: que quede una separación constante, que las líneas junto a la imagen no tengan solo una o dos palabras y que el orden de lectura siga siendo evidente. Una foto colocada en el centro de una columna, con texto a ambos lados, obliga al lector a decidir por dónde seguir. Colócala al borde de la columna o entre dos párrafos.

Las fotos de grupo de una fiesta tienen mucha información pequeña. Si las reduces a un sello, nadie se reconoce y pierden sentido. Es preferible publicar tres a buen tamaño que doce ilegibles, y decir en el pie quién aparece solo si tienes permiso para nombrar.

El pie de foto va **junto a su foto** y no al otro lado de la página. Cuando una página tiene varias, acuerda una lectura, por ejemplo de izquierda a derecha y de arriba abajo, y escribe los pies siguiéndola. Parece un detalle; es el que evita que se atribuya a una persona el nombre de otra, un error que en una publicación vecinal se recuerda años.

### Integración entre maquetación, imagen y vector

Una característica que se suele destacar de esta familia es que la maquetación, el retoque de imagen y el dibujo vectorial comparten base y formato, de modo que en algunas configuraciones se puede editar una imagen o un dibujo sin salir del documento de maquetación. Comprueba cómo se ofrece en la versión actual antes de contar con ello, porque la presentación de estas funciones ha variado.

La ventaja es evidente: corriges el encuadre o el tono de una foto y ves el resultado en la página. El riesgo está en el control del original.

![Comparación de tres formas de modificar una imagen colocada en la maqueta: en otro programa, desde la maqueta y con el archivo incrustado](../../../assets/diagramas/clases/25-15-2.svg)

La figura contrasta tres caminos. En el primero hay un archivo con nombre que puedes revisar, fechar y devolver a su estado anterior. En el segundo puedes perder de vista qué modificaste y dónde quedó el cambio. En el tercero la imagen viaja con el documento, lo que evita vínculos rotos y también engorda el archivo y complica la actualización. La figura no dice cuál es mejor; dice que para cada uno debes saber dónde vive el original.

La regla práctica: **conserva siempre una copia intacta de la imagen recibida** en una carpeta que no edites. Trabaja sobre copias. Anota en la ficha de cada imagen los ajustes hechos. Esa ficha importa cuando alguien pregunta por qué la foto de 1974 se ve más clara que el original prestado por una vecina.

Hay además una cuestión de honestidad documental. En un libro de memorias, limpiar rayas y polvo de una fotografía es restaurar; borrar a una persona o unir dos fotos es alterar un documento. Si haces lo segundo por razones de privacidad, dilo en el pie.

### Privacidad y permisos en materiales comunitarios

Las publicaciones vecinales tienen un problema que las editoriales conocen bien y las asociaciones a veces descubren tarde: las personas de las fotos y los testimonios son reales y cercanas. Antes de maquetar, pregunta por cada imagen quién la tomó, quién la presta, si se puede publicar y si las personas reconocibles han sido consultadas. Con menores, extrema la cautela. Lo que la ley exija depende del lugar; esto no es asesoría legal. La maqueta no resuelve un permiso que falta.

### Comprobar antes de exportar

Ya conoces la idea de la comprobación previa. Lo que cambia de un programa a otro es qué revisa por defecto y cómo se configura. Abre el panel correspondiente y lee la lista de reglas activas antes de fiarte de un resultado limpio. Un panel sin avisos puede significar que todo está bien o que casi nada se está mirando.

Para las publicaciones de Nora, las reglas mínimas son texto desbordado, imágenes ausentes o cambiadas, resolución por debajo del umbral que pida la imprenta, fuentes que faltan, objetos que se salen o no llegan a la sangre y colores fuera de lo acordado. Si el programa no permite alguna, escríbela en una lista manual. La lista manual no es un atraso: es la memoria de la asociación para la publicación del año siguiente.

Cada aviso se resuelve o se acepta, y aceptar exige una frase. «Resolución baja en la foto de 1974: es la única copia que existe; se publica a un cuarto de página y se indica en el pie que es una reproducción de un original deteriorado». Esa frase convierte un defecto silencioso en una decisión visible que alguien puede discutir.

Añade dos comprobaciones que ninguna máquina hará: que las fechas, horarios y lugares del programa de actos coincidan con la fuente oficial de la organización, y que los nombres propios estén bien escritos. En un folleto, un horario equivocado es un fallo mucho peor que una línea huérfana. Pide a una segunda persona que coteje los datos contra el listado original sin mirar la maqueta anterior.

### Exportar el PDF

El diálogo de exportación ofrece variantes de PDF, entre ellas perfiles pensados para imprenta y para pantalla, además de opciones de sangre, marcas, compresión e incrustación de fuentes. Elige según lo que te pidieron, no según el nombre más profesional del menú.

Comprueba en el archivo exportado, abierto en un visor independiente:

- Tamaño de página y sangre.
- Número de páginas y orden.
- Fuentes incrustadas.
- Imágenes nítidas y sin zonas pixeladas.
- Partición de palabras correcta en español.
- Negro del texto: que no salga compuesto de los cuatro colores si la imprenta lo pide solo en negro.
- Cabeceras, folios y páginas en blanco.

El punto del negro merece explicación. En impresión a color, un texto pequeño formado por la suma de cian, magenta, amarillo y negro puede verse borroso si las planchas no casan al milímetro. Por eso el texto se imprime normalmente solo con la tinta negra. Comprueba con la herramienta de separaciones del visor, o pídelo a la imprenta.

Sobre el libro digital: no des por hecho que esta aplicación exporte EPUB. Si la necesidad de EPUB es real, compruébalo antes de elegirla. Si no lo ofrece, la ruta habitual es mantener el texto con estilos limpios fuera y generar el EPUB con un procesador, con Pandoc o con un editor de EPUB. Eso significa que tendrás **dos ramas de producción** y que las correcciones deben llegar a las dos.

### Intercambio con InDesign

Aquí está la pregunta de Iván. Los programas de maquetación no comparten su formato nativo. Lo habitual es pasar por **IDML**, el formato de intercambio de Adobe, que algunas alternativas pueden abrir. Comprueba si la versión que usas lo importa y si puede exportarlo; no des por hecho que el viaje funciona en los dos sentidos. Un PDF sirve para ver y revisar, pero no para seguir maquetando con comodidad.

La prueba se hace con un documento representativo y no con una página vacía. Debe incluir maestras, estilos heredados, una tabla, notas, una imagen vinculada, un texto que rodea una figura, una variable de cabecera y partición activa.

![Cuatro cuadrantes sobre lo que puede ocurrir al pasar un documento de un programa a otro, desde lo que llega intacto hasta lo que se pierde sin aviso](../../../assets/diagramas/clases/25-15-3.svg)

La matriz ordena lo que encontrarás. El cuadrante peligroso es el tercero: cambios que no saltan a la vista, como una palabra que ahora se corta en otro punto, un color convertido o una cabecera que quedó como texto fijo. Para hallarlos hay que buscarlos a propósito, comparando página por página los dos PDF. La figura no predice qué función caerá en cada cuadrante; eso depende de las versiones y solo la prueba lo dice.

La conclusión operativa suele ser esta: el intercambio sirve para **migrar** un trabajo, con revisión, y no para **alternar** entre programas cada semana. Si dos personas van a tocar el mismo documento, acordad un programa. Si eso es imposible, repartid por etapas: una persona maqueta y la otra marca cambios sobre PDF.

### Comparar el resultado

Nora quiere saber si la salida es equivalente. Para responder, maqueta el mismo capítulo en ambos programas con las mismas medidas, letras y estilos, exporta con ajustes equivalentes y compara. Mira la partición y la justificación, porque cada motor de composición reparte el texto a su modo y el número de páginas puede variar. Mira el interletraje, las notas, las líneas sueltas y el tamaño del archivo.

Una diferencia en los saltos de línea no es un fallo. Es la consecuencia de que dos algoritmos toman decisiones distintas. Lo que importa es si cada resultado cumple las especificaciones y se lee bien. Distingue en tu tabla entre **diferencia**, **limitación** y **defecto**: una diferencia es algo que sale distinto y es aceptable; una limitación es algo que no se puede hacer; un defecto es algo que sale mal.

### Licencia, continuidad y coste

Cuando la condición de un producto cambia, lo que te protege no es la promesa antigua sino tu propia organización. Guarda el instalador si la licencia lo permite, anota la versión, conserva los textos en formatos abiertos o muy extendidos, archiva los PDF finales y ten las imágenes fuera del documento. Lee qué permite la licencia sobre uso comercial y sobre cuántos equipos.

Comprueba también los requisitos de cuenta: si el programa exige identificarse o conectarse periódicamente, anótalo como un riesgo de continuidad. Y revisa los elementos incluidos, como fuentes o imágenes de muestra, cuyas condiciones de uso pueden no ser las del programa.

### La continuidad en una organización pequeña

En una asociación, quien maqueta suele cambiar de un año a otro. La publicación siguiente no debe empezar de cero. Prepara una carpeta de relevo con una estructura sencilla: una subcarpeta con las imágenes originales intactas, otra con los textos en formato editable, otra con los archivos de maqueta, otra con los PDF enviados a imprenta y un documento breve que explique el conjunto.

Ese documento contesta preguntas concretas. ¿Con qué programa y versión se hizo? ¿Dónde está la licencia y a nombre de quién? ¿Qué letras se usaron y con qué permiso? ¿Qué pidió la imprenta y quién es el contacto? ¿Qué problemas aparecieron y cómo se resolvieron? ¿Qué permisos de imagen caducan o eran solo para esa edición? El último punto es importante: una vecina que autorizó una foto para las memorias no autorizó necesariamente su uso en el folleto del año siguiente.

Guarda además una **plantilla** limpia del folleto, con maestras y estilos y sin contenido del año. Así la próxima persona parte de decisiones ya probadas. Prueba la carpeta de la forma más honesta: pide a alguien que no participó que abra la plantilla y produzca una página siguiendo solo el documento. Lo que tenga que preguntarte es lo que falta escribir.

Por último, acuerda dónde vive la carpeta. Si está en una cuenta personal, se irá con esa persona. Debe estar en un espacio que la organización controle, con al menos dos personas con acceso y una copia separada.

![Cinco pasos en secuencia para evaluar un programa alternativo: fijar requisitos, repetir la misma tarea, comparar salidas, probar el intercambio y decidir](../../../assets/diagramas/clases/25-15-1.svg)

El recorrido resume el método de evaluación y vale para cualquier herramienta, no solo para esta. Su último paso es el que más se olvida: una decisión sin condiciones de revisión se convierte en costumbre. La figura deja de ser suficiente cuando hay muchas personas implicadas; entonces hacen falta además formación, soporte y un plan de migración de archivos antiguos.

## Ejemplo guiado

El caso es ficticio.

**Paso 1. Requisitos.** Nora escribe cinco: tamaño del libro según la imprenta; folleto grapado de dieciséis páginas; texto negro en una sola tinta; que Iván pueda revisar; sin pagos que la asociación no pueda sostener. Añade uno deseable: tener el libro también en digital.

**Paso 2. Comprobación de condiciones.** Visita la documentación oficial, anota la fecha y copia en su acta lo que dice sobre licencia y formatos. Lo que no encuentra lo marca como «pendiente».

**Paso 3. Capítulo.** Maqueta «El año de las sillas» con maestras de texto y apertura, seis estilos y una fotografía prestada. La comprobación previa señala que la foto tiene resolución insuficiente al tamaño elegido. Pide a la vecina permiso para escanear de nuevo el original en papel y la sustituye.

**Paso 4. Un defecto de texto.** En la primera exportación, un apellido del barrio aparece cortado de forma que se lee mal. Añade la palabra a las excepciones de partición o evita el corte en ese punto, y reexporta. El cambio queda registrado.

**Paso 5. Folleto.** Compone las dieciséis páginas. Al principio tenía dieciocho. En lugar de reducir el cuerpo de letra hasta que duela, recorta un texto de bienvenida repetido y une dos páginas de horarios. Antes y después: tres columnas apretadas de horarios pasan a una tabla con día, hora y lugar, con fila de encabezado.

**Paso 6. Intercambio.** Iván le envía un IDML de una página de prueba. Se abre; el texto y los estilos llegan, la variable de cabecera aparece como texto fijo y una tabla cambia el ancho de columnas. En su matriz, la primera va a «llega distinto y no se ve» y la segunda a «llega distinto y se ve».

**Paso 7. Decisión.** «Maquetaremos el folleto y las memorias en la alternativa. Iván revisará PDF y marcará cambios. No intercambiaremos archivos de maqueta. El libro digital se producirá aparte desde el texto corregido. Revisaremos la decisión si cambian las condiciones de licencia o si se incorpora una persona que necesite editar la maqueta».

La decisión incluye una renuncia explícita, la del digital integrado, y dice cómo se cubre. Ese es el tipo de recomendación que una junta puede aprobar con los ojos abiertos.

## Práctica

**Materiales.** El texto de prueba del bloque, dos imágenes con ficha, la aplicación de maquetación evaluada con licencia legítima, un visor de PDF y, si es posible, InDesign o la herramienta que usaste en la clase anterior.

**Tiempo estimado.** Unas tres horas y media.

1. **Condiciones (20 minutos).** Consulta la fuente oficial y escribe `condiciones.md` con fecha, licencia, formatos de entrada y salida y lo pendiente.
2. **Correspondencias (20 minutos).** Crea la tabla de conceptos en `correspondencias.md`.
3. **Capítulo (60 minutos).** Maquétalo con dos maestras y al menos seis estilos.
4. **Folleto (40 minutos).** Compón ocho páginas con columnas y una tabla. Comprueba el múltiplo de cuatro.
5. **Verificación (20 minutos).** Ejecuta la comprobación previa y anota los avisos.
6. **Exportación (20 minutos).** Genera `capitulo.pdf` y `folleto.pdf`.
7. **Comparación (30 minutos).** Redacta `diferencias.md` con la tabla de diferencias, limitaciones y defectos y tu recomendación.

**Entregables.** Los cuatro documentos de texto, los dos PDF y los archivos de maqueta.

## Ejercicios

**1. Múltiplo de cuatro.** Un folleto grapado tiene veintidós páginas de contenido. Propón tres soluciones.

*Criterio de aceptación:* cada solución da un múltiplo de cuatro e indica qué cuesta.

*Solución comentada:* recortar a veinte, ampliar a veinticuatro con contenido útil o dejar dos páginas con un uso real, como notas o un plano. La cuarta opción, achicar la letra, debe justificarse con una prueba de lectura.

**2. Falsa familiaridad.** Busca una función que ya conocías y comprueba en un documento pequeño si se comporta igual.

*Criterio de aceptación:* describes la expectativa, la prueba y el resultado.

*Pista:* prueba a modificar en una página un elemento que viene de la maestra y luego cambia la maestra.

**3. Ficha de imagen.** Completa la ficha de dos imágenes, incluidos permisos y ajustes.

*Criterio de aceptación:* otra persona podría saber qué se cambió y si puede publicarla.

**4. Separaciones.** Verifica en el PDF si el texto negro usa solo la tinta negra.

*Criterio de aceptación:* indicas el método usado y el resultado, o por qué no pudiste comprobarlo.

*Pista:* algunos visores muestran las separaciones; si no, pregunta a la imprenta.

**5. Intercambio.** Si dispones de un archivo IDML propio o de prueba, ábrelo y clasifica cinco observaciones en la matriz.

*Criterio de aceptación:* al menos una observación se buscó comparando página por página.

**6. Recomendación con condiciones.** Escribe en ciento cincuenta palabras la decisión para una biblioteca que publica un boletín mensual.

*Criterio de aceptación:* incluye requisitos, una renuncia y la condición de revisión.

*Solución comentada:* un boletín mensual castiga las herramientas lentas; la plantilla, los estilos y quién la mantiene pesan más que las funciones de libro.

**7. Página de programa.** Convierte una lista de actos escrita como párrafo en una tabla o una estructura equivalente con día, hora, lugar y actividad.

*Criterio de aceptación:* una persona encuentra en pocos segundos qué ocurre un día concreto a una hora concreta, y los datos coinciden con la lista original.

*Pista:* ordena primero por día y hora; la hora va al comienzo de cada fila y siempre con el mismo formato.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| La imprenta rechaza el folleto | Número de páginas no múltiplo de cuatro | Ajustar el contenido antes de cerrar |
| Se afirma un precio que ya no existe | Se copió de un material antiguo | Consultar la fuente oficial y fechar |
| Imagen original sobrescrita | Se editó sin copia | Carpeta de originales que no se toca |
| Cabecera igual en todos los capítulos | La variable llegó como texto fijo | Buscar y reconstruir tras importar |
| Falta el libro digital al final | No se verificó la salida antes de elegir | Comprobar formatos en los requisitos |
| Dos versiones del mismo documento | Se alterna entre programas | Acordar un solo archivo maestro |

El más dañino para una organización pequeña es decidir a partir de una descripción desactualizada. Se presupuesta mal, se promete una función que ya no está o se descarta una opción por una condición que cambió. La cura cuesta diez minutos: consultar y fechar.

El segundo es el archivo único en el ordenador de una sola persona. Si Nora es la única que sabe dónde está el folleto y con qué se hizo, la continuidad de la publicación depende de su disponibilidad. Una carpeta compartida, una nota con la versión del programa y un responsable suplente resuelven casi todo.

## Autoevaluación

**1. ¿Qué parte de lo aprendido en otro programa se transfiere y qué parte no?**

<details><summary>Respuesta</summary>

Se transfieren los conceptos y el razonamiento sobre herencia y comprobación. No se transfieren los nombres, la ubicación de las opciones ni necesariamente el comportamiento exacto.

</details>

**2. ¿Por qué un folleto grapado exige múltiplos de cuatro?**

<details><summary>Respuesta</summary>

Porque cada hoja plegada produce cuatro páginas; no se puede grapar media hoja sin un procedimiento distinto.

</details>

**3. ¿Qué riesgo introduce editar imágenes sin salir de la maqueta?**

<details><summary>Respuesta</summary>

Perder el control del original y de los cambios realizados. Se mitiga con copias intactas y fichas.

</details>

**4. ¿Cómo se comprueba el intercambio entre programas?**

<details><summary>Respuesta</summary>

Con un documento representativo que incluya las funciones que usas, comparando las salidas página por página y buscando cambios poco visibles.

</details>

**5. ¿Qué diferencia hay entre diferencia, limitación y defecto?**

<details><summary>Respuesta</summary>

La diferencia sale distinta y es aceptable; la limitación es algo que no se puede hacer; el defecto es un resultado incorrecto. Cada uno pide una respuesta distinta.

</details>

**6. ¿Qué haces si necesitas EPUB y la herramienta no lo genera?**

<details><summary>Respuesta</summary>

Planificar una segunda rama desde el texto corregido y decidir cómo llegarán las correcciones a ambas, o elegir otra herramienta.

</details>

**7. ¿Qué debe incluir una recomendación?**

<details><summary>Respuesta</summary>

Requisitos, pruebas realizadas, renuncias, fecha de las condiciones consultadas y los cambios que obligarían a revisarla.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| encuadernación a caballete | saddle stitching | Grapado por el centro de hojas plegadas |
| imposición | imposition | Colocación de páginas en el pliego para que queden en orden |
| arrastre | creep | Desplazamiento de las hojas interiores en un cuadernillo |
| formato de intercambio | interchange format | Archivo pensado para pasar trabajo entre programas |
| falsa familiaridad | false familiarity | Suponer que algo parecido se comporta igual |
| separación de color | color separation | Descomposición de la imagen en las tintas de impresión |
| archivo maestro | master file | Versión desde la que se corrige y se exporta |

## Evidencia y criterio de aceptación

El artefacto es el capítulo maquetado con estilos, su PDF y la tabla de diferencias con InDesign.

Lista de verificación:

- Las condiciones comerciales tienen fuente y fecha, y lo no verificado está marcado.
- El capítulo usa maestras y estilos sin formato manual injustificado.
- El folleto de prueba tiene un número de páginas compatible con su encuadernación.
- Los PDF se abrieron fuera del programa y se revisaron con la lista común.
- La tabla separa diferencias, limitaciones y defectos.
- Las imágenes tienen ficha y permiso.
- La recomendación dice cuándo se revisará.

Rúbrica:

- **Insuficiente:** tabla de impresiones generales o sin prueba con el mismo material.
- **Suficiente:** maqueta correcta, comparación basada en pruebas y recomendación clara.
- **Sólido:** además, prueba el intercambio, detecta cambios poco visibles y organiza la continuidad.

## Límites

No se afirma qué funciones tiene hoy la aplicación, ni su precio, ni su nombre comercial, ni su licencia: todo ello cambia; solo se recogen los datos fechados que figuran arriba. La comparación con InDesign que hagas vale para las versiones que probaste y para tu tipo de documento; no es un juicio general.

No se cubren imposición avanzada, tintas especiales ni automatización. Las convenciones de folletos y memorias locales son libres en gran medida; prioriza lectura y respeto a las personas retratadas.

Si usas un asistente de IA para redactar pies o resumir testimonios, contrasta cada dato con la persona o el documento, no permitas que invente fechas ni nombres y declara el uso. No subas testimonios personales a un servicio sin consentimiento.

En accesibilidad, un folleto en PDF para pantalla debe poder leerse ampliado y con orden lógico; ofrece también el programa de actos como texto en una página web o un mensaje si es posible. En derechos, las fotografías familiares prestadas tienen autor y titulares, aunque nadie recuerde quién las tomó; documenta lo que sepas.

### Preguntas frecuentes

**¿Puedo abrir archivos antiguos de InDesign?** El formato nativo no suele abrirse en otros programas. Pide un IDML o un PDF y prevé revisión.

**¿Conviene esperar a que todo esté escrito antes de maquetar?** Puedes preparar maestras y estilos con un texto provisional mientras los vecinos entregan testimonios. La composición definitiva, en cambio, conviene hacerla cuando los textos estén revisados y los permisos confirmados, para no rehacer páginas porque alguien retira una foto a última hora.

**¿Una alternativa sirve para un trabajo profesional?** Sirve si el resultado cumple las especificaciones y el flujo se sostiene. Eso se demuestra con pruebas, no con la categoría del producto.

## Fuentes

- Documentación oficial de Affinity Publisher y de su propietario actual. Respalda funciones, formatos y condiciones de licencia vigentes. (verificada: https://www.affinity.studio/page-layout-software; consultada el 2026-12-25; Affinity es hoy una aplicación gratuita de Canva que reúne la maquetación y exige cuenta).
- Documentación oficial de Adobe InDesign sobre IDML y exportación. Respalda el formato de intercambio. (verificada: https://helpx.adobe.com/indesign/desktop.html; consultada el 2026-12-25; verificada la exportación; el detalle de IDML consta en https://www.affinity.studio/page-layout-software).
- ISO 15930, PDF/X. Respalda los requisitos del PDF para intercambio gráfico. (oficial; ficha confirmada: https://committee.iso.org/standard/55843.html , https://committee.iso.org/committee/52214/x/catalogue/p/1/u/0/w/0/d/0; consultada el 2026-12-25; contenido no consultado; las fichas respaldan la atribución general).
- ISO 32000, Portable Document Format. Respalda la base del formato PDF. (oficial; ficha confirmada: https://committee.iso.org/standard/75839.html; consultada el 2026-12-25; contenido no consultado; el título de la ficha respalda la atribución general).
- Robert Bringhurst, The Elements of Typographic Style. Respalda criterios de composición para comparar resultados. (ficha confirmada: https://lccn.loc.gov/2004053913; consultada el 2026-12-25; contenido no consultado).

## Conexiones y siguiente paso

Se apoya en Adobe InDesign, con el mismo juego de conceptos, y en Elegir herramientas: criterios y flujo de trabajo, para decidir con requisitos. Se relaciona con Illustrator, Inkscape y vectores y con Photoshop, GIMP y tratamiento de imagen, que profundizan en lo que aquí se toca dentro de la maqueta.

La siguiente, Scribus y alternativas libres, lleva la pregunta un paso más allá: qué ocurre cuando además de evitar una suscripción quieres un programa de código abierto, y qué significa eso en la práctica para tus archivos y tu aprendizaje.

---

<div align="center">

**[← Clase 25.14](../../25/14/README.md) · [📘 Bloque 25](../../../partes/25-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 25.16 →](../../25/16/README.md)**

[⏮ Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [Bloque 26 ⏭](../../../partes/26-tipografia-diseno-y-produccion-fisica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
