<div align="center">

# 📗 Clase 26.08 — Ebooks en Kindle y conversión

**Bloque 26 · Digital publishing, EPUB y accesibilidad · clase 8 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 26.07](../../26/07/README.md) · [📘 Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.09 →](../../26/09/README.md)**

[⏮ Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [Bloque 27 ⏭](../../../partes/27-metadatos-identificadores-y-descubribilidad.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md) · [Especialista en accesibilidad editorial](../../../roles/especialista-accesibilidad.md) · [Especialista en metadatos e ONIX](../../../roles/especialista-metadatos-onix.md) · [Archivista y especialista en preservación digital](../../../roles/archivista-preservacion-digital.md)

## Antes de empezar

Ya sabes validar un EPUB con Validación con EPUBCheck y escribir un estilo robusto con CSS para ebooks y compatibilidad en lectores. En Kindle y ebook, de la parte sobre plataformas, conociste el panorama comercial, y en Kindle Create y Calibre viste las herramientas. Esta clase mira el momento técnico que ocurre entre tu archivo y la pantalla de la persona: la **conversión**.

Antes de empezar, un aviso que vale para toda la clase: las condiciones y formatos que admite Amazon para Kindle cambian. Lo que sigue se basa en la ayuda oficial de Kindle Direct Publishing consultada el 26 de diciembre de 2026. Verifica la vigencia antes de actuar.

El caso es inventado. Elena Soto publica de forma independiente su novela *Los patios de agosto*. Ha validado su EPUB sin errores. Al subirlo y revisar la vista previa, las sangrías de los versos que abren cada capítulo desaparecen, una imagen del plano de la casa se ve minúscula y el salto de escena no se distingue. Lucía Ferrer, la editora que la asesora, quiere que aprenda a diagnosticar y no solo a «probar suerte».

Vas a producir `registro-kindle.md`, con la conversión, la vista previa, las diferencias frente al original y las correcciones.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar qué ocurre con un archivo entre la carga y el dispositivo de lectura.
2. Elegir una vía de entrega según el tipo de libro y sus límites.
3. Usar la vista previa oficial para revisar tamaños, orientaciones y ajustes.
4. Identificar y clasificar diferencias entre el original y la versión convertida.
5. Corregir en la fuente las causas más comunes de estilos e imágenes mal resueltos.
6. Registrar la conversión de forma que se pueda repetir y auditar.

## Por qué importa

La plataforma no publica tu archivo tal cual. Lo transforma. Puede conservar casi todo o descartar estilos, cambiar tipografías, recortar imágenes o alterar el índice. Si no miras el resultado, quien compra verá algo que tú nunca viste.

Además, la vía elegida decide quién podrá leer el libro. La ayuda de Kindle indica que los libros que fluyen permiten cambiar la letra y son compatibles con lectores de pantalla y pantallas braille, mientras que las réplicas de la página impresa no permiten cambiar el tamaño de la letra ni son accesibles a esos lectores. Elegir por comodidad puede dejar fuera a parte del público.

Un tercer motivo es el tiempo. Corregir un libro ya publicado exige subir otra versión y esperar el proceso de la tienda. Cada error que detectas antes es una corrección que no tienes que repetir a la vista de quien lee.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Conversión | La tienda transforma el archivo que entregas | El resultado puede diferir del original |
| Formato de entrada | Cada uno conserva distinta información | Decide cuánto control tienes |
| Vista previa | Simula dispositivos y ajustes | Descubre fallos antes de publicar |
| Vía de publicación | Fluir, réplica o cómic y libro infantil | Determina adaptación y acceso |
| Vigencia | Las condiciones cambian | Lo recordado puede haber dejado de ser cierto |

## La idea, paso a paso

### Qué significa convertir

**Convertir** es leer un archivo en un formato y escribir otro que represente, lo mejor posible, el mismo libro. Nada garantiza una correspondencia uno a uno. Cada formato tiene capacidades distintas: un elemento que existe en el original puede no tener equivalente en el destino, o la herramienta puede interpretarlo de forma particular.

Por eso dos archivos idénticos en la pantalla de tu computadora pueden producir libros diferentes. Lo que cuenta es la información del archivo, no su aspecto. Un título marcado como título se reconoce; un párrafo en negrita grande puede convertirse en un párrafo en negrita grande y nada más. El índice no lo verá.

![Recorrido de cinco pasos: fuente del libro, archivo de entrega, conversión de la plataforma, revisión en vista previa y libro en el dispositivo](../../../assets/diagramas/clases/26-08-1.svg)

El recorrido muestra que la conversión es un paso con vida propia entre tu archivo y el dispositivo. La conclusión es que la revisión debe hacerse después de convertir y no antes. Deja de valer si imaginas que la vista previa es el último eslabón: los ajustes de la persona y la actualización de su aparato todavía pueden cambiar cómo se ve.

### Qué formatos admite la plataforma

Según la ayuda oficial consultada, para libros electrónicos Kindle Direct Publishing admite, entre otros, **EPUB**, documentos de **Word** (DOC y DOCX) y el **paquete KPF** que genera Kindle Create. También figuran HTML comprimido, RTF, texto plano y, para algunos idiomas, entre ellos el español, PDF. La página indica además que desde marzo de 2025 no se aceptan archivos MOBI para libros de diseño fijo.

No todos conservan lo mismo. El texto plano pierde casi toda la estructura. Un documento de Word con estilos bien aplicados puede convertirse de forma limpia; uno con espacios, tabulaciones y saltos repetidos produce resultados impredecibles. El EPUB es el formato con el que controlas más si sabes construirlo, y la ayuda indica que debe cumplir las directrices de publicación de Kindle y recomienda comprobarlo con la herramienta de vista previa antes de subirlo.

La elección práctica depende de tu flujo. Si tu fuente es un EPUB validado y cuidado, úsalo. Si trabajas en Word, asegura estilos de título y párrafo coherentes. Si el libro tiene una maqueta compleja y eres cómodo con la herramienta oficial, KPF es la vía que Kindle describe como diseñada para evitar problemas de formato.

### Tres rutas para tres clases de libro

La ayuda de la plataforma describe rutas distintas. La del **texto que fluye**, para libros con mucho texto, donde la letra se ajusta y la compatibilidad es amplia. La de **réplica de impreso**, para obras de maqueta compleja que no pueden fluir: conserva la disposición, funciona solo en algunos aparatos, no permite cambiar la letra y no es accesible a los lectores de pantalla. Y la de **cómics, novelas gráficas y libros infantiles**, con lectura guiada de una viñeta a otra, que tampoco admite lectores de pantalla. La propia ayuda aconseja convertir a texto que fluye cuando sea posible.

![Comparación entre libro que fluye, réplica de página impresa y ediciones ilustradas o de cómic según lo que puede ajustar quien lee](../../../assets/diagramas/clases/26-08-2.svg)

La comparación pone lado a lado lo que cada ruta permite ajustar. La conclusión es que la comodidad de conservar la maqueta se paga en acceso. Deja de valer como descripción permanente: las herramientas y sus capacidades cambian, así que consulta la ayuda vigente antes de decidir.

El vínculo con lo que estudiaste es directo. En EPUB reflowable y fixed layout preguntaste qué significa la posición. Aquí esa respuesta elige una ruta concreta de una tienda concreta, con sus condiciones.

### La vista previa oficial

**Kindle Previewer** es una aplicación gratuita de escritorio que permite ver cómo se mostrará el libro antes de publicarlo. Según su ayuda, permite previsualizar por tipo de dispositivo, orientación, tipografía y tamaño; ofrece las categorías de tableta, teléfono y lector de tinta; permite ver las páginas con imágenes, listas o tablas en un solo recorrido y avanzar automáticamente por todo el libro. Está disponible para Windows y para Mac con procesador de Apple según la ayuda consultada.

También informa si el libro admite la **composición tipográfica mejorada**, una función que aplica mejoras de tipografía y disposición a los libros que fluyen. Si no la admite, algunas funciones de navegación por tablas o listas no aparecen. Conviene mirar el dato y, si el libro no la admite, buscar la causa antes de dar la conversión por buena.

La vista previa es una simulación. Es la mejor aproximación disponible antes de publicar, no una copia exacta de cada aparato. Si tienes un Kindle o la aplicación de lectura, prueba también ahí cuando puedas.

Recorre el libro con método. Elige el tamaño de letra mayor y el más pequeño; cambia la orientación; visita el índice, las notas, las tablas, las imágenes y los saltos de escena. Anota cada diferencia con la ubicación aproximada y una captura.

### Preparar un documento de Word para convertir

Muchas personas parten de Word, y ahí se decide buena parte de la calidad. La regla es la misma que aprendiste en Word y estilos: que cada elemento tenga su estilo y que el formato no se logre a golpes de teclado.

Los títulos de capítulo llevan un estilo de título, no un texto más grande puesto a mano. Las sangrías de primera línea se definen en el estilo de párrafo y no con tabulaciones ni espacios. La separación entre párrafos se ajusta en el estilo y no con líneas vacías. Los saltos entre capítulos se hacen con salto de página y no con una cadena de saltos de línea. Las notas se insertan con la función de notas. Las imágenes van en línea con el texto, sin flotar, porque una imagen flotante en una disposición que se recompone puede aparecer donde menos se espera.

Haz una pasada de limpieza antes de subir: activa la vista de marcas de formato y busca tabulaciones, dobles espacios, saltos repetidos y texto oculto. Lo que ves como un detalle en la pantalla de Word puede convertirse en un hueco enorme o en una sangría doble en el aparato.

Una tabla de contenido creada a partir de los estilos de título suele convertirse mejor que una escrita a mano. Aun así, compruébalo en la vista previa, porque el resultado depende de la conversión y no de lo que muestra tu procesador.

### Cuando la entrada es un PDF

La plataforma admite PDF para algunos idiomas, entre ellos el español, según la ayuda consultada. Eso no lo convierte en una buena fuente por defecto. Un PDF describe posiciones y no estructura: la conversión tiene que adivinar qué es un título, dónde termina un párrafo y qué líneas pertenecen a una misma columna. Los guiones de final de línea pueden quedar dentro de las palabras, los encabezados de página pueden colarse en medio del texto y las notas pueden aparecer en cualquier parte.

Si el original es un documento de maquetación y tienes acceso a él, exporta desde allí a un formato con estructura. Parte de un PDF solo cuando no haya otra cosa, y cuenta con una revisión a fondo.

### Qué pasa con las notas y las tablas

Las notas convertidas suelen mostrarse como ventana emergente o como salto, según la marca y el aparato. Comprueba las dos cosas: que la llamada lleva a la nota correcta y que se puede volver. Las notas de una fuente mal marcada a veces quedan como texto suelto al final.

Las tablas son frágiles. La plataforma puede encoger una tabla grande o dividirla mal. Prueba la tabla más ancha con la letra máxima en un teléfono. Si no se puede leer, reestructúrala en la fuente: menos columnas, varias tablas o una lista.

### Los estilos que se ignoran o cambian

El síntoma más habitual es una regla que «no hace caso». Las causas suelen ser las que viste en CSS: la plataforma impone sus propias decisiones sobre ciertos aspectos, respeta las preferencias de la persona, o no admite la propiedad.

La estrategia es la misma que para cualquier lector. Reduce la dependencia de reglas sofisticadas. Usa unidades relativas. Haz que la estructura lleve el significado: un salto de escena se expresa mejor con un separador visible que con un espacio en blanco, y un verso con una clase propia y sangría sencilla suele sobrevivir mejor que un posicionamiento complejo.

Cuando una regla importante desaparece, pregúntate si hay otra manera de transmitir la misma función. A veces la hay en el texto mismo. A veces la función no sobrevive y hay que decirlo.

### Las imágenes mal ajustadas

Una imagen puede verse minúscula porque su tamaño se declaró en píxeles o porque sus dimensiones eran pequeñas. O puede desbordar porque se le impuso un ancho fijo. La regla que no falla en exceso es limitar el ancho máximo y dejar la altura automática:

```css
img { max-width: 100%; height: auto; }
figure.plano img { width: 100%; }
```

Para un plano o un mapa con detalles, las dimensiones del archivo deben bastar para ampliar sin borrosidad. La plataforma puede recomendar medidas y limitar el peso; verifica su guía. Y las imágenes con texto siguen planteando el mismo problema de siempre: en la pantalla pequeña no se leen. Ofrece el contenido también como texto.

### El índice y la navegación convertidos

La tabla de contenido se construye desde la información estructural del archivo. Comprueba que el menú de la aplicación muestre los capítulos y que cada enlace lleve al inicio correcto. Si usas Word, el índice depende de los estilos de título; si usas EPUB, del documento de navegación. Una conversión puede tolerar un índice hecho a mano dentro del texto que no alimenta el menú, y quien lee lo notará al buscarlo.

Comprueba dónde abre el libro. Si abre en los créditos, revisa los puntos de referencia como viste en Navegación, tabla de contenido y landmarks, sabiendo que la plataforma decide qué hace con ellos.

### Aislar la causa de una diferencia

Cuando algo se ve mal, no cambies tres cosas a la vez. Haz una copia, modifica una sola y vuelve a convertir. Si el fallo desaparece, encontraste la causa; si no, deshaz y prueba otra. El método es lento y enseña mucho.

Un libro de prueba mínimo ayuda todavía más: un archivo corto con solo el elemento que falla. Con él puedes probar variantes en minutos y sin arriesgar el libro completo. Cuando tengas la solución, la pasas al original y compruebas allí, porque el resto de la hoja puede interactuar con la nueva regla.

También conviene mirar el mismo archivo en otro lector de EPUB. Si el fallo aparece allí, está en tu archivo. Si solo aparece en la vista previa de la tienda, está en la conversión o en sus preferencias. Esta comparación acota el problema antes de buscar.

### Metadatos y portada: parte del mismo proceso

El título, el autor, el idioma y la portada se indican en el formulario de la plataforma además de estar dentro del archivo. Si no coinciden, la ficha de venta puede decir una cosa y la portada del archivo otra. Revísalos a la vez y trata la ficha de la tienda como parte de la entrega.

El idioma declarado importa porque influye en la partición de palabras y en la lectura en voz alta. Un libro en español declarado como inglés puede sonar extraño aunque se vea bien.

### Actualizar un libro publicado

Cuando corrijas, subirás un archivo nuevo. Qué reciben quienes ya compraron depende de las reglas vigentes de la tienda y no conviene suponerlo. Guarda la versión anterior, anota qué cambió y por qué, y revisa otra vez la vista previa del archivo nuevo entero, no solo de la parte corregida: una regla de estilo cambiada puede afectar a otra zona.

### Conversión con otras herramientas

Calibre y herramientas similares convierten formatos en tu computadora. Son útiles para inspeccionar y probar. Pero el resultado que produces tú no es el que produce la tienda con el mismo archivo, así que no sustituyen la vista previa oficial. Si conviertes para entregar, entrega el formato que la plataforma admite y revisa su versión, no la tuya.

Y recuerda lo que no se debe hacer: convertir obras ajenas protegidas para redistribuirlas o eludir protecciones no es una práctica de taller, y lo que se permite depende de la ley aplicable.

### La accesibilidad del libro convertido

Elegir la ruta de texto que fluye abre la puerta a la ampliación y a los lectores de pantalla, pero no garantiza que el libro sea accesible. Si las imágenes no tienen texto alternativo, la voz no sabrá decir qué muestran. Si los títulos no están marcados, no se podrá saltar entre capítulos. Si la información depende solo del color, se pierde en una pantalla de tinta.

Haz una prueba breve con la voz en la aplicación o el aparato que tengas. Escucha el comienzo de un capítulo, una imagen, una nota y una lista. Anota qué se oye. Si no dispones de ninguno, dilo en el registro y no afirmes que se comprobó.

La declaración de accesibilidad que ofrezca la plataforma, si la hay, y los metadatos del archivo deben reflejar solo lo que hayas verificado. La clase Metadatos de accesibilidad enseña a escribirlos con veracidad.

### Qué pasa cuando las condiciones cambian

Las herramientas y los requisitos de una tienda cambian con el tiempo. Un procedimiento aprendido hace un año puede estar obsoleto. Tres hábitos protegen de las sorpresas. Primero, consulta la ayuda oficial al comenzar cada proyecto y anota la fecha. Segundo, conserva el archivo fuente en formatos abiertos y bien estructurados, de modo que puedas generar otra entrega si cambia lo que se admite. Tercero, registra qué herramienta y qué versión usaste.

El fin del formato MOBI para libros de diseño fijo es un ejemplo de que lo que una vez fue habitual puede dejar de aceptarse. Quien guardaba solo ese archivo tuvo que reconstruir desde otro origen.

Cuando leas un tutorial o un foro, mira la fecha y contrástalo con la ayuda. La experiencia ajena sirve para saber dónde mirar, no para dar por cierto un requisito.

### Lo que controlas y lo que no

Ayuda escribir dos columnas antes de publicar. En la de lo que controlas: el texto, la estructura, los estilos que propones, las imágenes y sus dimensiones, la navegación, los metadatos que rellenas. En la de lo que no controlas: cómo interpreta la tienda cada regla, qué ajustes hará la persona, qué aparato tendrá y cómo será la siguiente actualización.

Trabaja sobre la primera y comunica la segunda. Así evitarás promesas imposibles, y cuando alguien te escriba con un problema podrás situarlo: si es de la primera, lo corriges; si es de la segunda, lo explicas, lo anotas y ves si hay una alternativa en el propio contenido.

### Muestras antes del libro entero

Si tu libro tiene algo poco común, como poesía visual, fórmulas, texto en varias lenguas o escritura de derecha a izquierda, prepara una muestra corta con ese elemento antes de producir todo. Conviértela y mírala. Un cuarto de hora ahorra semanas cuando descubres que la plataforma no admite algo que dabas por hecho.

Con las fórmulas, por ejemplo, el soporte difiere entre programas y la alternativa habitual es una imagen con descripción. Con los idiomas, conviene consultar en la ayuda cuáles admite la tienda y en qué formatos, porque la lista cambia. Anota el resultado de la muestra y la decisión, y no extrapoles de una prueba con un elemento a todos los demás.

La muestra sirve además para hablar con quien escribió la obra. Una pantalla con su propio poema convence más que una explicación sobre formatos, y le permite decidir con información si acepta la versión convertida, si la adapta o si prefiere otra ruta.

### Cómo escribir el registro

Un registro útil se entiende sin preguntar a quien lo hizo. Empieza con el archivo de entrada, su nombre, formato, tamaño y el resultado de la validación. Sigue con la herramienta de vista previa y su versión, la fecha y la página de ayuda consultada. Después, una tabla con ubicación, diferencia, gravedad, causa probable, cambio hecho y resultado tras volver a convertir. Termina con lo que quedó pendiente y lo que no pudiste comprobar.

Distingue con claridad lo observado de lo que supones. «La sangría desaparece en la vista de teléfono» es una observación. «La plataforma no admite sangrías negativas» es una hipótesis que habría que probar con una muestra mínima antes de afirmarla. Esa distinción evita que una sospecha se convierta en regla de la casa y se repita durante años sin que nadie la verifique.

Si el libro tiene varias entregas, encadena los registros y señala qué cambió entre una y otra. Cuando aparezca un problema nuevo, podrás ver si nació de tu cambio, de la herramienta o de una condición distinta de la tienda.

### El ciclo de revisión

![Ciclo de cuatro pasos para convertir, comparar con el original, corregir en la fuente y volver a convertir](../../../assets/diagramas/clases/26-08-3.svg)

El ciclo insiste en que la corrección vuelve a la fuente. La conclusión es que cada retoque hecho solo en la versión convertida se pierde en la siguiente entrega. Deja de valer cuando la plataforma permite ajustes que no existen en tu fuente, por ejemplo en los campos del formulario: regístralos aparte para no olvidarlos.

Fija un criterio de parada antes de empezar, porque siempre quedará alguna diferencia. **Grave**: texto perdido, orden alterado, imagen ilegible, índice roto. **Molesta**: espacio irregular, sangría distinta que confunde. **Aceptable**: tipografía o márgenes distintos que no afectan el sentido. Las graves se arreglan; las demás se valoran.

## Ejemplo guiado

Lucía y Elena diagnostican *Los patios de agosto*. Todo es ficticio.

**Paso 1: inventario de elementos delicados.** Versos de apertura, plano de la casa, saltos de escena, índice y dos notas.

**Paso 2: vista previa.** Con la letra mayor en tinta y en teléfono, apuntan tres diferencias: versos sin sangría, plano diminuto, saltos de escena invisibles.

**Paso 3: versos.** La regla usaba sangría negativa en un contenedor con posicionamiento. Antes:

```css
.verso { position: relative; left: 40px; }
```

Después:

```css
.verso { margin-left: 2em; text-indent: -2em; }
```

En la nueva vista previa las continuaciones se ven metidas. Si algún ajuste las aplana, cada verso sigue en su párrafo y se distingue.

**Paso 4: plano.** La imagen tenía un ancho fijo pequeño y sus dimensiones eran reducidas. Se sustituye por una versión más grande, se quita el ancho fijo y se añade una lista con los nombres de las habitaciones bajo el plano. En el teléfono la lista se lee aunque los nombres del dibujo no.

**Paso 5: saltos.** Eran tres párrafos vacíos. Se sustituyen por un separador con asterismo marcado como `hr` con estilo, y se comprueba que la voz lo trata como separación.

**Paso 6: registro.** En `registro-kindle.md` anotan versión del archivo, versión de la vista previa, ajustes, fecha de consulta de las condiciones, diferencias con su gravedad y corrección.

**Antes y después.** Antes: EPUB validado y aspecto no revisado. Después: tres diferencias graves resueltas en la fuente y dos aceptables documentadas, como la tipografía sustituida por la del aparato. Elena no puede prometer que se verá idéntico en todos los Kindle, y lo sabe.

### Segundo caso: el manual hecho en Word

Lucía atiende también a Javier Torres, que quiere publicar un manual de jardinería escrito en Word. La vista previa muestra un índice de dos líneas, huecos de media pantalla antes de cada sección y una foto en medio de una lista de pasos.

Al activar las marcas de formato, la causa se ve: los títulos son texto en negrita de mayor tamaño, los huecos son seis saltos de línea seguidos y las fotos flotan. Antes: se ven bien en la página de Word y mal en el aparato. Después: aplica estilos de título a las secciones, sustituye los saltos por espacio definido en el estilo, pone las fotos en línea con el texto, inserta el índice automático y vuelve a convertir. El índice aparece completo y las fotos quedan entre los pasos que ilustran.

Ninguno de los cambios exigió conocer la conversión por dentro. Bastó con dar al archivo la información que la herramienta necesita. Es el argumento más fuerte para invertir en estructura antes de pensar en apariencia.

## Práctica

**Materiales.** Tu libro en EPUB validado o en Word con estilos, Kindle Previewer descargado de la ayuda oficial (o, si tu sistema no lo admite, la vista previa en línea de la plataforma), una cuenta de autoedición solo si ya tienes una y quieres usarla, y tu registro. No publiques nada para hacer el taller. Tiempo estimado: tres horas.

1. (20 minutos) Lee la página oficial sobre formatos admitidos y anota la fecha.
2. (20 minutos) Haz el inventario de elementos delicados de tu libro.
3. (40 minutos) Abre el archivo en la vista previa y recorre los tres tipos de dispositivo con la letra mayor y la menor.
4. (30 minutos) Compara con el original y clasifica cada diferencia.
5. (40 minutos) Corrige las graves en la fuente y vuelve a convertir.
6. (20 minutos) Verifica el índice, el punto de apertura y la compatibilidad con la composición mejorada.
7. (10 minutos) Redacta el registro.

**Entregables.** `registro-kindle.md`, capturas antes y después y la versión corregida del archivo fuente. Si no puedes usar la herramienta oficial, escríbelo y explica qué usaste en su lugar y qué límites tiene.

## Ejercicios

**1. Elegir ruta.** Para una novela, un libro de ejercicios con huecos, un cómic y un atlas, elige la ruta. *Criterio de aceptación:* cada elección nombra un coste de acceso. *Pista:* revisa qué admite lectores de pantalla.

**2. Leer la ayuda.** Busca en la documentación oficial qué formatos se admiten hoy y compara con lo que dice esta clase. *Criterio de aceptación:* citas fecha y diferencia, si la hay. *Solución comentada:* si cambió, lo correcto es usar la información nueva y registrarlo.

**3. Diagnosticar.** «El índice solo muestra la primera parte». Da dos causas posibles según el formato de entrada. *Criterio de aceptación:* una para Word y otra para EPUB. *Pista:* estilos de título y documento de navegación.

**4. Sobrevivir sin estilo.** Toma un elemento que dependa de CSS y propón cómo mantener su sentido si la regla desaparece. *Criterio de aceptación:* la información sigue en el texto o la estructura. *Solución comentada:* para una carta, fórmula de saludo, firma y separación.

**5. Informar a una autora.** En ciento cincuenta palabras, explica por qué su libro no se verá idéntico en la tienda. *Criterio de aceptación:* sin jerga, con lo que sí se controla. *Pista:* orden, estructura y distinciones.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Índice vacío o incompleto | Títulos sin estilo o navegación mal construida | Corregir estilos o documento de navegación |
| Imagen minúscula | Ancho fijo o dimensiones pequeñas | Usar máximo del ancho y un original suficiente |
| Saltos de escena invisibles | Se usaron líneas en blanco | Poner un separador visible |
| Versos deshechos | Dependencia de posición absoluta | Sangría con margen y un elemento por verso |
| La voz no lee el libro | Se eligió réplica de impreso sin necesidad | Valorar la ruta de texto que fluye |
| Fallo que vuelve tras cada carga | Se corrigió solo la versión convertida | Corregir la fuente |

El más costoso es publicar sin revisar la vista previa. El más silencioso es elegir una ruta que excluye a lectores sin haberlo decidido.

## Autoevaluación

**1. ¿Qué hace la conversión?**

<details><summary>Respuesta</summary>

Lee un formato y escribe otro que representa el mismo libro. Como los formatos difieren, parte de la información puede perderse o interpretarse de otra manera.

</details>

**2. ¿Qué formatos admite la plataforma para ebooks según la ayuda consultada?**

<details><summary>Respuesta</summary>

Entre otros, EPUB, Word, el paquete KPF de Kindle Create, HTML comprimido, RTF, texto plano y PDF para algunos idiomas, con el español incluido. Hay que verificar la vigencia.

</details>

**3. ¿Qué limita la réplica de impreso?**

<details><summary>Respuesta</summary>

No permite cambiar el tamaño de la letra, funciona solo en algunos aparatos y no es accesible a lectores de pantalla.

</details>

**4. ¿Qué simula la vista previa?**

<details><summary>Respuesta</summary>

Tipos de dispositivo, orientación, tipografías y tamaños. Es una aproximación y no sustituye la prueba en aparatos reales.

</details>

**5. Una regla de estilo no se respeta. ¿Qué haces?**

<details><summary>Respuesta</summary>

Buscar si la plataforma la admite o si las preferencias la pisan, simplificar y asegurar que la función no dependa solo de esa regla.

</details>

**6. ¿Por qué corregir en la fuente?**

<details><summary>Respuesta</summary>

Porque los retoques hechos solo en la versión convertida se pierden al volver a convertir y la siguiente edición repetiría el fallo.

</details>

**7. ¿Sustituye Calibre a la vista previa oficial?**

<details><summary>Respuesta</summary>

No. Su conversión no es la de la tienda. Sirve para inspeccionar, no para certificar el resultado.

</details>

**8. ¿Qué anotas sobre la documentación?**

<details><summary>Respuesta</summary>

La página, la fecha de consulta y lo que afirmaba, porque puede cambiar.

</details>

**9. ¿Por qué un PDF es una fuente arriesgada para convertir?**

<details><summary>Respuesta</summary>

Porque describe posiciones y no estructura. La conversión debe adivinar títulos, párrafos y columnas, y pueden aparecer guiones, encabezados y notas en lugares equivocados.

</details>

**10. ¿Cómo sabes si un fallo es de tu archivo o de la conversión?**

<details><summary>Respuesta</summary>

Abre el archivo de partida en otro lector de EPUB. Si falla también allí, el problema está en el archivo. Si solo falla en la vista previa de la tienda, está en la conversión o en sus preferencias.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Conversión | conversion | Transformación de un formato a otro. |
| Vista previa | previewer | Simulación de cómo se verá el libro antes de publicarlo. |
| Paquete de Kindle Create | Kindle Package Format | Archivo KPF que genera la herramienta oficial de creación. |
| Réplica de impreso | print replica | Edición que conserva la maqueta de la página impresa. |
| Composición tipográfica mejorada | enhanced typesetting | Función de Kindle que aplica mejoras de tipografía y disposición a libros que fluyen. |
| Vista guiada | guided view | Lectura que amplía una zona tras otra en cómics y libros ilustrados. |
| Directrices de publicación | publishing guidelines | Requisitos que la plataforma fija para los archivos. |

## Evidencia y criterio de aceptación

El artefacto es el registro de una conversión a Kindle con vista previa, diferencias y correcciones.

Lista de verificación:

- Constan el archivo de entrada, su validación y la fecha de consulta de las condiciones.
- Se revisaron los tres tipos de dispositivo y la letra mínima y máxima.
- Cada diferencia tiene gravedad, causa probable y corrección o razón para aceptarla.
- Las correcciones graves se hicieron en la fuente.
- El registro dice qué no se pudo comprobar.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Una captura sin comparación ni correcciones. |
| Suficiente | Diferencias registradas y graves corregidas. |
| Sólido | Además justifica la ruta elegida por su acceso, verifica condiciones vigentes y separa hecho de suposición. |

## Límites

La clase no cubre precios, regalías, derechos territoriales ni la gestión de la ficha comercial, que se estudian en el bloque de plataformas. Tampoco describe en detalle los formatos internos con que la tienda entrega los libros ni las especificaciones de imagen, peso y estilo, que hay que leer en su guía.

Las condiciones son de una empresa y cambian: verifica la vigencia. Las ventajas que aquí se atribuyen a una ruta son las que describe la propia ayuda de la plataforma, que documenta su producto. No constituyen una comparación independiente con otras tiendas.

Sobre derechos: publica solo lo que tienes derecho a publicar, incluidas imágenes y fuentes; las condiciones de la plataforma son un contrato y esto no es asesoría legal. Sobre inteligencia artificial: la tienda puede pedir declarar contenido generado con ella, y eso se comprueba en su política vigente. Sobre accesibilidad: la compatibilidad con lectores de pantalla no garantiza que un libro concreto sea accesible.

### ¿Puedo probar sin publicar?

Sí. La vista previa de escritorio no publica nada. Guarda el archivo y tus notas fuera de la plataforma hasta decidir.

### ¿Con qué frecuencia debo volver a revisar un libro publicado?

No hay un calendario obligatorio. Es sensato hacerlo cuando subas una corrección, cuando la tienda anuncie un cambio en formatos o requisitos y cuando alguien informe de un problema. Anota cada revisión con su fecha.

### ¿Si el EPUB valida, la tienda lo aceptará?

No necesariamente. La tienda puede tener requisitos propios además del formato. La validación ayuda y no sustituye la revisión.

## Fuentes

- Amazon KDP, «What file formats are supported for eBook manuscripts?», ayuda oficial. Qué respalda: formatos de entrada admitidos, recomendación de validar con la vista previa y el fin de los archivos MOBI para diseño fijo desde marzo de 2025 (oficial, consultada el 2026-12-26).
- Amazon KDP, «Kindle Previewer», ayuda oficial. Qué respalda: tipos de dispositivo, orientaciones, tipografías, comprobación de elementos y composición tipográfica mejorada (oficial, consultada el 2026-12-26).
- Amazon KDP, «Paths to Getting Your Content on Kindle», ayuda oficial. Qué respalda: las rutas de texto que fluye, réplica de impreso y cómic o libro infantil y sus límites de accesibilidad (oficial, consultada el 2026-12-26).
- Amazon, Kindle Publishing Guidelines. Qué respalda: los requisitos técnicos de la plataforma (sugerida, no consultada en esta versión).
- W3C, EPUB 3.3, Recomendación. Qué respalda: el formato de partida y su documento de navegación (oficial, consultada el 2026-12-26).

## Conexiones y siguiente paso

Esta clase usa lo que practicaste en Kindle Create y Calibre y en el bloque de autopublicación, y lo lleva a una revisión ordenada. La relación con las tiendas de préstamo reaparece en Apps de lectura y plataformas de préstamo digital. En la siguiente, PDF accesible, volverás a la página fija para hacer que también ella pueda leerse con tecnología de apoyo.

---

<div align="center">

**[← Clase 26.07](../../26/07/README.md) · [📘 Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.09 →](../../26/09/README.md)**

[⏮ Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [Bloque 27 ⏭](../../../partes/27-metadatos-identificadores-y-descubribilidad.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
