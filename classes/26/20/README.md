<div align="center">

# 📗 Clase 26.20 — Apps de lectura y plataformas de préstamo digital

**Bloque 26 · Digital publishing, EPUB y accesibilidad · clase 20 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 26.19](../../26/19/README.md) · [📘 Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.21 →](../../26/21/README.md)**

[⏮ Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [Bloque 27 ⏭](../../../partes/27-metadatos-identificadores-y-descubribilidad.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md) · [Especialista en accesibilidad editorial](../../../roles/especialista-accesibilidad.md) · [Especialista en metadatos e ONIX](../../../roles/especialista-metadatos-onix.md) · [Archivista y especialista en preservación digital](../../../roles/archivista-preservacion-digital.md)

## Antes de empezar

Hasta ahora miraste el libro desde dentro: estructura, estilo, navegación, validación, accesibilidad, audio, interacción y protección. Ahora cambias de lado. El libro terminado cae en manos de alguien que lo abre con un programa que tú no escribiste, en un aparato que no elegiste, desde una tienda o una biblioteca con sus propias reglas.

El caso conductor es inventado. Carolina Ibáñez, coordinadora ficticia de una pequeña editorial de divulgación, acaba de publicar un libro sobre aves urbanas. Tres lectores le escriben la misma semana. Uno dice que en su teléfono las imágenes se ven diminutas. Otra, que en su biblioteca el libro aparece pero no puede ampliar la letra más allá de cierto tamaño. Un tercero, que la tabla de especies sale partida. Carolina no sabe qué corregir: ¿el libro, la aplicación o nada?

Vas a producir `matriz-apps.md`: una matriz de aplicaciones y plataformas con formatos admitidos, condiciones y pruebas realizadas.

Una advertencia de método: las condiciones comerciales, los formatos admitidos y las funciones cambian con frecuencia. Todo lo que anotes lleva fecha y debe verificarse en la documentación oficial vigente.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Distinguir aplicación de lectura, tienda, suscripción y plataforma de préstamo, y explicar cómo se combinan.
2. Predecir qué partes de un libro puede alterar cada aplicación y cuáles dependen del archivo.
3. Comparar modelos de acceso según quién paga, cuánto dura y qué pasa al terminar.
4. Diseñar y ejecutar pruebas iguales en varias aplicaciones, incluidas las de accesibilidad.
5. Diagnosticar si un problema es del archivo, de la aplicación, del dispositivo o de las condiciones.
6. Elaborar una matriz fechada que sirva para decidir canales y dar apoyo a los lectores.

## Por qué importa

Un libro que funciona en tu ordenador puede fallar donde realmente se lee. La mayoría de lectores no sabe ni quiere saber qué es un manifiesto: abren la aplicación que ya tienen. Si la letra no crece, culpan al libro, y con razón desde su punto de vista.

Para quien publica, la elección de canales decide quién puede encontrar el libro y cómo. Una plataforma de biblioteca puede llegar a lectores que no compran; una suscripción puede dar visibilidad a cambio de condiciones de pago distintas; una venta directa te da control y también el soporte. Ninguna es la mejor en abstracto.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Aplicación | Interpreta el archivo a su manera | El mismo EPUB se ve distinto |
| Canal | Tienda, suscripción o préstamo | Determina acceso, precio y condiciones |
| Formatos | Cada canal admite los suyos | Obliga a producir y probar salidas |
| Accesibilidad | La aplicación también debe ser accesible | Un buen archivo no basta |
| Soporte | Los problemas llegan a ti | Necesitas saber reproducirlos |
| Vigencia | Condiciones y funciones cambian | Lo probado caduca |

## La idea, paso a paso

### Cuatro piezas que suelen confundirse

Cuando un lector dice «en la app», puede referirse a cosas distintas. Separarlas es el primer paso para resolver cualquier problema.

La **aplicación de lectura** es el programa que interpreta el archivo: muestra el texto, permite cambiar letra y tema, buscar, marcar, escuchar. Algunas vienen con el dispositivo y otras se instalan.

La **tienda** es donde se compra. A veces la tienda y la aplicación son del mismo proveedor y van unidas; otras veces descargas un archivo y lo abres con la aplicación que quieras.

La **suscripción** es un modelo de pago por periodo que da acceso a un catálogo, cuyo contenido puede entrar y salir.

La **plataforma de préstamo** es el servicio que usan las bibliotecas para ofrecer libros por un tiempo limitado, con turnos y renovaciones.

Una misma obra puede pasar por varias. Un lector puede tomar prestado un título en la plataforma de su biblioteca, leerlo en la aplicación de esa plataforma y, más tarde, comprarlo en una tienda para releerlo en otra aplicación.

![Cuatro capas anidadas que van del archivo del libro a la tienda o biblioteca, pasando por la aplicación de lectura y el dispositivo](../../../assets/diagramas/clases/26-20-1.svg)

La figura muestra que la experiencia es el resultado de cuatro capas. Cuando algo falla, conviene preguntarse en qué capa: el archivo, la aplicación, el aparato o el servicio. Deja de valer como orden estricto porque algunas plataformas transforman el archivo antes de entregarlo: entonces la capa del archivo ya no es la tuya.

### Qué hace una aplicación con tu libro

Una aplicación de lectura recibe tu EPUB y lo dibuja según sus reglas. Puede usar tu hoja de estilo o imponer la suya; permitir al lector cambiar la tipografía; aplicar tema oscuro; dividir las páginas de otra manera; ignorar propiedades que no admite; reducir las imágenes al ancho de la pantalla; y ofrecer o no voz sintética, narración sincronizada o scripts.

Todo esto ya lo anticipaste al estudiar el CSS para ebooks. La novedad es que ahora hay que comprobarlo en el programa real. Para tu libro de aves, las preguntas son: ¿se respetan los estilos de los nombres científicos en cursiva? ¿La tabla de especies se puede desplazar o se corta? ¿Las imágenes se amplían al tocarlas? ¿Las notas aparecen en una ventana emergente o saltan a otro sitio? ¿Se respeta el texto alternativo con voz?

Ejemplo de diferencia frecuente: una aplicación muestra las notas como ventana flotante gracias a la semántica que las marca; otra las trata como enlaces corrientes. El archivo es el mismo y ambas respuestas son válidas; lo que falla es la expectativa de que se vea igual.

### Formatos admitidos

Cada canal admite ciertos formatos. EPUB es el formato abierto más extendido para texto que fluye. Algunas tiendas reciben EPUB y lo convierten a su formato interno antes de entregarlo; otras tienen requisitos propios sobre tamaño, portada o validación. El PDF se admite en muchos lugares pero no se adapta bien a pantallas pequeñas, como viste. Los audiolibros tienen sus propios requisitos.

No escribas en tu matriz «admite EPUB» sin decir en qué sentido: ¿se sube?, ¿se descarga?, ¿se lee tal cual o se convierte? La respuesta cambia tus pruebas, porque si la plataforma convierte, debes revisar la vista previa y el resultado final, como hiciste con la conversión para Kindle.

### Algunas aplicaciones y lo que declaran

Los nombres ayudan a concretar, con la advertencia de que funciones y políticas cambian.

**Thorium Reader**, desarrollado por el consorcio EDRLab, es un programa de escritorio gratuito y de código abierto que declara admitir EPUB con texto que fluye y de diseño fijo, audiolibros, PDF, formatos DAISY y publicaciones protegidas con el sistema LCP, además de narración sincronizada. Es útil como banco de pruebas porque permite abrir muchos casos.

**Libby**, de OverDrive, es la aplicación asociada a numerosas bibliotecas. Su documentación describe el uso con lectores de pantalla para buscar, tomar prestado y leer, el ajuste del tamaño de letra con una opción para tamaños mayores y el respeto a varios ajustes de accesibilidad del dispositivo, como el modo oscuro o la reducción de movimiento.

Las aplicaciones de **Kindle**, **Apple Books**, **Google Play Libros** y **Kobo** son otras habituales. No describimos aquí sus detalles porque dependen de la versión y del sistema: abre su documentación y pruébalas. Una afirmación que no comprobaste en tu matriz no debería pasar de «declarado por el proveedor, no probado».

Distingue siempre tres estados: declarado (lo dice el proveedor), probado (lo comprobaste en una fecha) y no probado. Mezclarlos es el origen de muchas respuestas falsas a lectores.

### Venta, suscripción y préstamo

Cada modelo responde distinto a quién paga, cuánto dura el acceso y qué se mide.

![Comparación entre venta individual, suscripción y préstamo bibliotecario según quién paga, cuánto dura el acceso y qué mide](../../../assets/diagramas/clases/26-20-2.svg)

En la venta individual el lector paga un título y conserva el acceso mientras la licencia y el servicio existan. En la suscripción paga por un periodo y lee mientras mantenga el pago y el título siga en el catálogo. En el préstamo, la biblioteca paga y el lector accede por un plazo, con turnos si hay más demanda que copias. La figura deja de valer en las combinaciones: hay bibliotecas con acceso simultáneo a todo un catálogo y tiendas que ofrecen préstamo entre usuarios.

Para el autor y la editorial, los ingresos se calculan de forma distinta: por venta, por páginas leídas o por uso en ciertos programas, por licencia a bibliotecas. No damos cifras ni porcentajes: dependen del contrato y cambian. Antes de aceptar, lee qué se mide, cuándo se paga, qué exclusividad se pide y cómo se sale.

La **exclusividad** merece atención especial. Algunos programas exigen que la versión digital no esté disponible en otros sitios durante un periodo. Puede convenir o no, y cambia lo que puedes prometer a tus lectores y a las bibliotecas. Verifica la condición vigente en la documentación oficial.

### Cómo funciona el préstamo digital

El préstamo de libros electrónicos en bibliotecas suele funcionar con acuerdos entre la biblioteca, un proveedor de plataforma y las editoriales. La biblioteca adquiere licencias; los usuarios entran con su carné o cuenta, toman prestado, leen en la aplicación indicada y el préstamo vence. En España, por ejemplo, existe el servicio público de préstamo eBiblio, con condiciones propias. Otras redes y países usan plataformas distintas.

Lo que un lector vive depende de decisiones de ese acuerdo: cuántos préstamos a la vez, cuánto duran, si se puede renovar, si hay reserva, en cuántos aparatos se puede leer, si funciona sin conexión. Anota en tu matriz solo lo que confirmaste.

El préstamo importa para la accesibilidad porque muchas personas con discapacidad leen a través de bibliotecas. Si la aplicación de la biblioteca no funciona con su tecnología de apoyo, el libro de la biblioteca no existe para ellas. Existen además servicios específicos de bibliotecas para personas ciegas que producen o prestan copias accesibles, en parte bajo las excepciones de derechos que mencionamos con el Tratado de Marrakech.

### Accesibilidad de la aplicación y de la plataforma

Un archivo perfecto no basta si no se puede usar el camino hasta él. Comprueba cuatro momentos. **Buscar y descubrir:** ¿el catálogo muestra información de accesibilidad de los metadatos? ¿Los filtros funcionan con teclado? **Obtener:** ¿se puede comprar o tomar prestado sin ratón? **Leer:** ¿la aplicación funciona con lector de pantalla, ampliación y temas? **Gestionar:** ¿se puede renovar, devolver y encontrar lo guardado?

Recuerda lo que viste en normativa: el comercio electrónico y los libros electrónicos son servicios contemplados en la norma europea, y el requisito de que las características de accesibilidad puedan descubrirse se apoya en los metadatos. Cuando una plataforma no muestra los metadatos que tú pusiste, anótalo: es un problema de la cadena que puedes reportar.

### Diagnosticar de quién es el problema

Volvamos a las tres quejas de Carolina. Para cada una, el método es el mismo: reproducir, comparar, aislar.

**Reproducir:** pide al lector aplicación, versión, sistema, aparato y qué hizo. Sin eso no hay diagnóstico.

**Comparar:** abre el mismo archivo en otra aplicación. Si el fallo aparece en todas, sospecha del archivo. Si solo en una, sospecha de la aplicación o de cómo trata una característica que usas.

**Aislar:** crea un archivo mínimo con solo la tabla o la imagen conflictiva. Si el fallo persiste, ya tienes un caso claro para corregir o para informar al proveedor.

Las imágenes diminutas suelen deberse a anchos fijos o a imágenes de baja resolución en el archivo; la letra limitada puede ser una función de la aplicación o una hoja de estilo que fija tamaños; la tabla partida suele ser el formato de la tabla frente a una pantalla estrecha. La primera y la última admiten remedio en el archivo; la segunda exige comprobar si el archivo impone tamaños antes de culpar a la aplicación.

### Tareas de prueba, una por una

Las tareas iguales son el corazón de la matriz, así que merece la pena definirlas con precisión. Una tarea bien escrita dice qué hacer y qué resultado se espera, sin indicar cómo hacerlo en cada aplicación.

**Abrir y orientarse.** «Abre el libro y di en qué capítulo está el apartado sobre gorriones». Comprueba que la tabla de contenido muestre niveles útiles y que se pueda llegar sin desplazarse página a página.

**Ampliar.** «Aumenta la letra al máximo y lee la primera página del capítulo dos». Anota si algo se corta, si el texto se superpone, si las imágenes quedan fuera y si aparece desplazamiento horizontal.

**Cambiar tema.** «Activa el tema oscuro y lee la tabla». Un texto con color fijo en el archivo puede quedar invisible sobre fondo oscuro, un fallo clásico y fácil de prevenir no declarando colores de texto sin necesidad.

**Escuchar.** «Activa el lector de pantalla y busca el nombre latino del vencejo». Comprueba que el idioma marcado cambie la pronunciación cuando la voz lo admite y que la descripción de la imagen se anuncie una sola vez.

**Consultar una nota.** «Abre la nota sobre el periodo de cría y vuelve al punto de partida». El regreso es la parte que más falla.

**Cerrar y reanudar.** «Cierra la aplicación, ábrela mañana y continúa donde estabas». Si no recuerda la posición, anótalo: para quien lee despacio o se orienta con dificultad, perderse cada vez es una barrera.

Estas seis tareas se pueden adaptar a cualquier libro. Si el tuyo tiene ejercicios interactivos, audio o fórmulas, añade la tarea que los ejercita.

### El dispositivo: la capa que se olvida

Dos personas con la misma aplicación pueden vivir experiencias distintas porque sus aparatos lo son. El tamaño de la pantalla decide cuánto texto cabe y si una tabla se puede leer sin desplazarse. El sistema operativo aporta voces de síntesis, idiomas disponibles, ajustes de tamaño de letra globales, reducción de movimiento y modos de alto contraste. Un lector electrónico de tinta electrónica ofrece buena legibilidad y batería larga, pero refresca despacio, no reproduce vídeo en muchos casos y puede no tener salida de audio. Una tableta lo contrario.

Cuando una queja no se reproduce en tu equipo, pide estos datos antes de concluir que no existe. Anota el sistema y su versión, el modelo si es relevante y si el lector usa alguna ayuda técnica. No pidas más de lo necesario: para diagnosticar una tabla partida basta con la pantalla y la aplicación, no con datos personales. En tu matriz, la columna del aparato permite ver si un fallo aparece solo en pantallas pequeñas, lo que orienta la corrección hacia anchos y disposición y no hacia la estructura.

Hay un caso particular: los usuarios de línea braille. Reciben el texto a través del lector de pantalla y dependen de que la estructura esté bien marcada para saber dónde están. No todos los lectores de pantalla y aplicaciones funcionan bien juntos con braille. Si tu público lo usa, pruébalo con alguien que domine el aparato o declara que no lo probaste.

### Elegir canales: una decisión con criterios

Con la matriz delante puedes decidir con razones. Define primero qué buscas: llegar a lectores que compran, a usuarios de bibliotecas, a estudiantes de una institución o a todos. Luego valora cada canal con criterios que puedas verificar: si admite tu formato sin transformarlo de forma que pierdas estructura, si su aplicación funciona con la tecnología de apoyo de tu público, si muestra tus metadatos, qué exige en condiciones, qué trabajo de mantenimiento añade y cómo se sale.

Ejemplo inventado: Carolina descarta, por ahora, un canal que exige exclusividad porque quiere que las bibliotecas tengan el libro. Acepta otro que convierte el archivo, a condición de revisar cada actualización en su vista previa. Deja en espera un tercero cuya documentación no explica cómo se corrige un archivo publicado. Cada decisión queda con su razón y una fecha para revisarla, de modo que cuando cambien las condiciones sabrá qué volver a mirar.

Recuerda que añadir canales añade trabajo: cada uno necesita su versión de prueba, su ficha y su seguimiento. Un equipo pequeño hace bien en empezar con pocos, comprobarlos a fondo y ampliar cuando pueda sostenerlos.

### La descripción en el catálogo

Antes de abrir el libro, el lector lo encuentra en un catálogo. Allí solo ve lo que la tienda o la biblioteca muestran de tus metadatos: título, autor, descripción, formato, a veces idioma y accesibilidad. Si una persona necesita saber si el libro tiene texto alternativo y la ficha no lo dice, comprará a ciegas o no comprará. Comprueba cómo aparece cada dato en cada canal después de publicar, porque algunas plataformas recortan descripciones, cambian categorías o no muestran los metadatos de accesibilidad aunque los reciban.

Anota en tu matriz una fila aparte para el descubrimiento: qué se ve en la ficha, qué falta y a quién se puede pedir la corrección. Es un trabajo pequeño que evita muchas devoluciones y mensajes de soporte. El bloque de metadatos profundiza en los formatos que usan las distribuidoras para enviar esta información.

### Idiomas, voces y escrituras

Si tu libro mezcla lenguas o usa escrituras que no son la latina, prueba cómo las trata cada aplicación. La marca de idioma en el marcado ayuda a elegir la voz y la separación de sílabas, pero el resultado depende de las voces instaladas en el aparato. Un nombre científico en latín puede leerse con la voz del español y sonar extraño sin que haya error en tu archivo. Anota lo que oyes y decide si basta o si conviene escribir una aclaración en el texto, sobre todo cuando la pronunciación cambia el sentido.

### Sin conexión, sincronización y memoria

Muchos lectores viajan, tienen conexiones débiles o usan datos móviles caros. Comprueba qué ocurre sin conexión: ¿se puede abrir un libro ya descargado?, ¿el préstamo sigue vigente?, ¿se sincronizan después las notas y la posición? Comprueba también qué pasa al vencer un préstamo mientras no hay red.

La sincronización entre aparatos es cómoda y también implica datos: la plataforma sabe qué lees, cuándo y hasta dónde. Para un libro sobre salud o sobre un tema sensible esto importa. No controlas la política de privacidad del proveedor, pero puedes leerla y avisar si hay algo que el lector deba saber antes de elegir canal.

### Condiciones que conviene leer antes de firmar

Una plataforma no se evalúa solo por cómo muestra el texto. Antes de enviar un libro, busca respuesta a estas preguntas en su documentación oficial y, si no está, pregúntalas por escrito. ¿Qué formatos y validaciones exige en la entrada? ¿Transforma el archivo y deja revisar el resultado? ¿Permite activar o desactivar protección y en qué momento? ¿Cómo y cuándo paga, y qué informes entrega? ¿Pide exclusividad y durante cuánto tiempo? ¿Cómo se retira un título y qué ocurre con quienes ya lo compraron o lo tienen en préstamo? ¿Cómo se corrige un archivo publicado y si los compradores reciben la versión nueva?

La última pregunta se olvida y afecta directamente a la accesibilidad. Si descubres que faltan textos alternativos y los corriges, ¿llega la corrección a quien ya compró? En algunos canales sí, en otros no, o solo a petición. Si no llega, tendrás que avisar y ofrecer una vía.

Para cada respuesta guarda la fecha y la fuente. Una respuesta por correo de un representante es útil pero conviene contrastarla con las condiciones publicadas, que son las que suelen prevalecer en caso de duda. No es asesoría legal; si el acuerdo es relevante, pide que alguien lo revise.

### La matriz: el instrumento de la clase

Una matriz honesta nace de pruebas comparables.

![Secuencia de cinco pasos para comparar aplicaciones: elegir usuarios, fijar un archivo de prueba, probar las mismas tareas, anotar versiones y fechas, y revisar](../../../assets/diagramas/clases/26-20-3.svg)

La secuencia insiste en usar el mismo archivo y las mismas tareas. Si cambias el archivo entre aplicaciones, ya no comparas aplicaciones. La última etapa, revisar, es la que la mayoría omite: sin fecha de revisión, la matriz envejece y engaña. La figura deja de valer si tu público usa un solo canal; entonces basta una prueba profunda en ese canal.

Las columnas mínimas: canal o aplicación, versión, sistema y aparato, formatos admitidos, tareas probadas, resultados, condiciones relevantes, estado (declarado, probado, no probado) y fecha. Para las tareas, usa las mismas en todas: abrir, navegar por el índice, ampliar la letra al máximo, cambiar el tema, leer la tabla, escuchar con lector de pantalla, abrir una nota y volver, y reanudar tras cerrar.

### Qué hacer con los resultados

Una matriz sirve para tres decisiones. Primera, corregir el archivo cuando el fallo es tuyo. Segunda, informar al proveedor cuando es suyo, con un caso mínimo y la versión. Tercera, avisar al lector cuando no puedes arreglarlo: «la aplicación X no muestra las notas emergentes; aparecen al final del capítulo».

No conviene producir un EPUB distinto para cada aplicación, salvo que el canal lo exija: multiplica los errores. Es mejor un archivo robusto y pocas excepciones documentadas.

## Ejemplo guiado

### Caso: las tres quejas sobre las aves

Todo es ficticio. Carolina prepara un archivo de prueba: un capítulo con la tabla de especies, una imagen grande, una nota y un fragmento en latín.

**Paso 1, recoger datos.** Escribe a los tres lectores preguntando aplicación, versión y aparato. Responden dos.

**Paso 2, reproducir.** En la primera aplicación la imagen se ve pequeña. Revisa el archivo: la imagen tiene un ancho fijo en píxeles. Cambia a un ancho máximo relativo y al abrir se amplía. Era del archivo.

**Paso 3, la letra.** En la aplicación de la biblioteca ficticia, la lectora no pasa de cierto tamaño. Carolina abre el EPUB en otra aplicación y la letra crece sin límite aparente. Revisa su CSS: no fija tamaños. Vuelve a la aplicación de biblioteca y descubre una opción para tamaños mayores que la lectora no había activado. Era de la interfaz. Anota la instrucción en la ayuda.

**Paso 4, la tabla.** En una pantalla estrecha la tabla de seis columnas se corta en todas las aplicaciones. Es del archivo. Divide la tabla en dos de tres columnas con el nombre de la especie repetido y comprueba que el lector de pantalla anuncia las cabeceras.

**Paso 5, la matriz.**

| Canal | Imagen | Letra máxima | Tabla | Estado |
| --- | --- | --- | --- | --- |
| Aplicación A (escritorio) | Correcta tras cambio | Correcta | Correcta tras cambio | Probado |
| Aplicación B (biblioteca) | Correcta | Activar opción | Correcta | Probado |
| Aplicación C (teléfono) | No probada | No probada | No probada | No probado |

El antes y el después de la respuesta a la lectora:

> Antes: «El libro funciona correctamente, revise su aparato».
>
> Después: «Reproducimos el tamaño de letra: en esta aplicación hay que activar la opción de tamaños mayores en el menú de texto. Probamos con la versión disponible hoy; si no aparece, díganos qué versión tiene».

### Segundo caso breve: elegir canal de biblioteca

Una red de bibliotecas ficticia pide el libro. Carolina pregunta por formato de entrega, sistema de protección, aplicación de lectura, número de préstamos y plazo. Pide un ejemplar de prueba y prueba la toma en préstamo con teclado antes de decir que sí. La respuesta final es un acuerdo condicionado a corregir un botón sin etiqueta que encontró y que la plataforma se compromete a revisar.

### Tercer caso: el fallo que no era de nadie que se pensaba

Ficticio. Un lector escribe que su libro comprado en una tienda se ve con una tipografía extraña y sin cursivas. Carolina reproduce con un ejemplar comprado en la misma tienda y ve el fallo; al abrir su EPUB original en otras dos aplicaciones, las cursivas aparecen. Sospecha de la tienda, pero antes compara el archivo entregado con el suyo: no puede abrir el entregado porque está protegido. Aísla lo que sí puede: revisa su CSS y ve que la cursiva depende de una fuente incrustada con una sola variante. Si la tienda reemplaza la fuente, la cursiva desaparece.

La corrección fue marcar el énfasis con las etiquetas semánticas correspondientes y no depender de una variante de fuente concreta. Vuelve a subirlo, revisa la vista previa de la tienda y comprueba después de la actualización. En la matriz anota: «Probado en vista previa; pendiente de confirmar en el ejemplar actualizado del lector». No escribe «resuelto» hasta tener esa confirmación.

Este caso enseña que a veces el problema es la interacción entre tu decisión y la de la plataforma. Ni tu archivo estaba mal en abstracto ni la tienda hizo algo prohibido; la solución fue depender menos de lo que no controlas.

### El soporte como fuente de información

Las consultas de lectores son datos. Lleva un registro simple: fecha, canal, aplicación, problema, causa encontrada, solución y estado. No guardes datos personales que no necesites. Al cabo de unos meses verás patrones: un canal que concentra fallos, un elemento de tu diseño que siempre causa dudas, una ayuda que conviene publicar antes de que pregunten.

Cuando un patrón apunta a tu archivo, corrígelo en la plantilla y no solo en un libro, para que no reaparezca. Cuando apunta a la aplicación, envía el caso mínimo al proveedor con la versión y el resultado esperado. Las empresas responden mejor a un archivo que reproduce el fallo que a una queja general.

## Práctica

Duración: dos horas y media. Materiales: un EPUB propio o de licencia abierta con una tabla, una imagen, una nota y un título largo; tres aplicaciones o plataformas; un lector de pantalla.

1. **Público y tareas (15 minutos).** Define dos perfiles de lector y ocho tareas. Entrega `tareas.md`.
2. **Archivo de prueba (20 minutos).** Valídalo con EPUBCheck y guarda su versión.
3. **Condiciones (30 minutos).** Lee la documentación oficial de formatos, préstamo y accesibilidad de cada canal; anota fecha y lo que no dice.
4. **Pruebas (60 minutos).** Ejecuta las tareas en cada aplicación. Registra resultado, versión y aparato.
5. **Matriz y decisión (25 minutos).** Entrega `matriz-apps.md` con estado de cada dato, decisiones y fecha de revisión.

## Ejercicios

**1. Separa piezas.** Clasifica cinco ejemplos ficticios como aplicación, tienda, suscripción o préstamo. *Criterio:* cada uno con razón. *Pista:* pregunta quién paga y cuánto dura el acceso.

**2. Declarado o probado.** Toma tres funciones anunciadas por un proveedor y redacta cómo probarlas. *Criterio:* acción, resultado esperado y dónde se anota. *Solución orientativa:* «soporta voz»: abrir capítulo con nota e imagen, activar lector de pantalla y anotar qué anuncia.

**3. Diagnóstico.** Un lector dice que un enlace de nota lleva a una página en blanco. Propón pasos. *Criterio:* reproducir, comparar, aislar. *Pista:* revisa identificadores y el orden de lectura.

**4. Condiciones.** Redacta cinco preguntas para una plataforma de préstamo. *Criterio:* cubren plazos, aparatos, sin conexión, accesibilidad y fin del acuerdo.

**5. Priorizar.** Con diez hallazgos inventados, ordénalos por gravedad. *Criterio:* pérdida de acceso primero; cada orden justificado.

**6. Ficha de ayuda.** Escribe una guía de una página para lectores sobre cómo ampliar letra y activar lectura en voz alta en una aplicación que probaste. *Criterio:* cada paso comprobado y con fecha.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| «Funciona en mi equipo» | Prueba en una sola aplicación | Probar en las del público |
| Mezclar anuncios y pruebas | Comodidad | Usar estados declarado, probado, no probado |
| Comparar con archivos distintos | Cambios entre pruebas | Congelar el archivo de prueba |
| Sin versión ni fecha | Prisa | Registrar siempre |
| Culpar a la aplicación sin aislar | Intuición | Crear caso mínimo |
| Olvidar el camino de compra o préstamo | Atención en la lectura | Probar buscar, obtener y gestionar |
| Matriz que nunca se revisa | Falta de responsable | Fecha de revisión y dueño |

El error más dañino es responder a un lector con seguridad sobre algo no probado. El segundo es no anotar versiones: sin ellas, un fallo corregido en la aplicación seguirá circulando como verdad durante meses.

## Autoevaluación

**1. ¿Cuáles son las cuatro capas de una experiencia de lectura?**

<details><summary>Respuesta</summary>

El archivo, la aplicación, el dispositivo y la tienda o biblioteca.

</details>

**2. ¿Por qué el mismo EPUB puede verse distinto?**

<details><summary>Respuesta</summary>

Cada aplicación aplica sus reglas, ajustes del lector y soporte de características, y puede ignorar o sustituir estilos.

</details>

**3. ¿Qué diferencia hay entre suscripción y préstamo?**

<details><summary>Respuesta</summary>

En la suscripción paga el lector por un periodo y el catálogo puede cambiar; en el préstamo paga la biblioteca y el acceso es temporal con turnos.

</details>

**4. ¿Qué significa «declarado, probado, no probado»?**

<details><summary>Respuesta</summary>

Distingue lo que dice el proveedor, lo que comprobaste en una fecha y lo que aún no se ha comprobado.

</details>

**5. ¿Cómo aíslas un fallo?**

<details><summary>Respuesta</summary>

Reproduciendo con los datos del lector, comparando en otra aplicación y creando un archivo mínimo con solo el elemento conflictivo.

</details>

**6. ¿Por qué no basta con un archivo accesible?**

<details><summary>Respuesta</summary>

Porque también la búsqueda, la compra o préstamo y la aplicación deben poder usarse con tecnología de apoyo.

</details>

**7. ¿Qué preguntarías antes de aceptar exclusividad?**

<details><summary>Respuesta</summary>

Alcance, duración, qué se impide, cómo se mide y paga, y cómo se sale; verificando las condiciones vigentes.

</details>

**8. ¿Por qué registrar el sistema y la versión?**

<details><summary>Respuesta</summary>

Porque el comportamiento cambia con las actualizaciones y sin ellos la prueba no se puede repetir.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Aplicación de lectura | reading system / reading app | Programa que interpreta y muestra la publicación |
| Plataforma de préstamo | lending platform | Servicio que gestiona préstamos digitales de una biblioteca |
| Suscripción | subscription | Pago periódico por acceso a un catálogo |
| Licencia de biblioteca | library license | Permiso de préstamo con condiciones |
| Exclusividad | exclusivity | Compromiso de no ofrecer la obra en otros canales |
| Matriz de compatibilidad | compatibility matrix | Tabla de pruebas por canal, versión y resultado |
| Sincronización | sync | Copia de posición y notas entre aparatos |
| Caso mínimo | minimal test case | Archivo reducido que reproduce un fallo |

## Evidencia y criterio de aceptación

El artefacto es `matriz-apps.md`: matriz de apps y plataformas con formatos admitidos, condiciones y pruebas.

Lista de verificación:

- Al menos tres canales con versión, sistema y fecha.
- Formatos admitidos, indicando si se convierten.
- Condiciones relevantes con fuente oficial.
- Tareas iguales en todos, con resultado.
- Accesibilidad probada en lectura y en obtención.
- Estado de cada dato: declarado, probado o no probado.
- Decisiones y fecha de revisión.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Lista de nombres sin pruebas ni fechas |
| Suficiente | Tres canales probados con tareas iguales y condiciones |
| Sólido | Además, casos mínimos, ayuda al lector y plan de revisión |

## Límites

No ofrecemos un catálogo completo de plataformas ni cifras de ingresos. Las funciones, precios, formatos y condiciones cambian; verifica su vigencia en la documentación oficial. El préstamo y las excepciones de derechos varían por país; depende de la ley aplicable y no es asesoría legal.

Privacidad: las pruebas con lectores reales exigen consentimiento y mínimo de datos. No compartas datos de quienes escriben a soporte. Uso de IA: si resumes condiciones con un asistente, verifica cada punto y decláralo. Accesibilidad: tu matriz y la ayuda al lector deben ser accesibles. Derechos: no copies capturas de interfaces con contenido ajeno en materiales públicos.

### ¿Cuántas aplicaciones hay que probar?

No hay un número mágico. Las que usa tu público, al menos una de escritorio y una móvil, y la de la biblioteca si vas a prestar. Declara lo que no probaste.

### ¿Vale un emulador?

Sirve para detectar problemas de tamaño, no para afirmar cómo funciona la voz o el préstamo en un aparato real.

### ¿Qué hago si una aplicación ignora mi hoja de estilo?

Acepta que puede ocurrir y diseña para que el libro se entienda sin ella. Si la estructura semántica es correcta, los encabezados siguen siendo encabezados y las listas siguen siendo listas, aunque el aspecto cambie. Anota en la matriz qué estilos se ignoran y si alguno llevaba información; si la llevaba, el problema no es la aplicación sino que la información dependía del aspecto.

### ¿Debo pedir a los lectores que usen una aplicación concreta?

Es mejor sugerir y explicar que exigir. Di qué aplicaciones probaste y qué funciona en cada una, y deja que cada persona elija según sus ayudas técnicas. Exigir una aplicación puede excluir a quien ya domina otra.

## Fuentes

- EDRLab, documentación de Thorium Reader. Qué respalda: formatos y funciones declaradas. (oficial, consultada el 2026-12-26)
- OverDrive, documentación sobre funciones de accesibilidad de Libby. Qué respalda: uso con lectores de pantalla, tamaños de letra y ajustes del dispositivo. (oficial, consultada el 2026-12-26)
- Unión Europea, Directiva (UE) 2019/882. Qué respalda: libros electrónicos y comercio electrónico como servicios y requisito de descubrimiento mediante metadatos. (oficial, consultada el 2026-12-26 en la reproducción del sitio de legislación del Reino Unido)
- Ministerio de Cultura de España, servicio eBiblio. Qué respalda: existencia de un servicio público de préstamo digital. (sugerida, no consultada en esta versión)
- W3C, EPUB 3.3 y Reading Systems. Qué respalda: comportamiento esperado de los sistemas de lectura. (sugerida, no consultada en esta versión)
- Documentación oficial de las tiendas y plataformas concretas que evalúes. Qué respalda: formatos y condiciones vigentes. (sugerida, no consultada en esta versión)

## Conexiones y siguiente paso

Se apoya en «CSS para ebooks y compatibilidad en lectores», en «Ebooks en Kindle y conversión» y en «DRM, marca de agua y protección». Se relaciona con el bloque de bibliotecología, catalogación y preservación, y con el de cadena de suministro, distribución y ventas.

La siguiente clase es «Proyecto: EPUB3 accesible validado», donde reunirás todo el bloque en una entrega.

---

<div align="center">

**[← Clase 26.19](../../26/19/README.md) · [📘 Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.21 →](../../26/21/README.md)**

[⏮ Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [Bloque 27 ⏭](../../../partes/27-metadatos-identificadores-y-descubribilidad.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
