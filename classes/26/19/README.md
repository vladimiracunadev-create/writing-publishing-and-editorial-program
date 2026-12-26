<div align="center">

# 📗 Clase 26.19 — DRM, marca de agua y protección

**Bloque 26 · Digital publishing, EPUB y accesibilidad · clase 19 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 26.18](../../26/18/README.md) · [📘 Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.20 →](../../26/20/README.md)**

[⏮ Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [Bloque 27 ⏭](../../../partes/27-metadatos-identificadores-y-descubribilidad.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md) · [Especialista en accesibilidad editorial](../../../roles/especialista-accesibilidad.md) · [Especialista en metadatos e ONIX](../../../roles/especialista-metadatos-onix.md) · [Archivista y especialista en preservación digital](../../../roles/archivista-preservacion-digital.md)

## Antes de empezar

En las clases anteriores construiste y probaste libros digitales: sabes qué hay dentro de un EPUB, cómo se comprueba, cómo se lee con tecnología de apoyo y qué exige la normativa sobre accesibilidad. Esta clase introduce una capa que no mejora el contenido ni ayuda a leer, pero que condiciona todo lo anterior: la protección contra la copia.

El caso conductor es inventado. Elena Robledo, autora ficticia de «Recetario de la abuela Ramona», va a vender su libro en línea. Le preocupa que una sola compra termine circulando en un grupo de mensajería. Su distribuidora, también ficticia, le ofrece «activar la protección» con un clic. Elena no sabe qué hace ese clic, ni qué les pasará a las lectoras que amplían mucho la letra o usan un lector de pantalla, ni si las bibliotecas podrán prestar el libro.

Vas a producir `proteccion-titulo.md`: un análisis de pros y contras de tres modelos de protección para un título concreto, con una recomendación y sus condiciones.

Una advertencia antes de empezar: el objetivo no es enseñar a romper protecciones, y no lo haremos. Tampoco es una opinión jurídica. Lo que sigue depende de la plataforma, del contrato y de la ley aplicable; no es asesoría legal.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar en términos generales cómo funciona el DRM de un libro digital: cifrado, licencia y aplicación compatible.
2. Distinguir DRM, marca de agua social, otras medidas y simple aviso de derechos.
3. Prever los efectos de cada modelo sobre accesibilidad, préstamo, portabilidad y conservación.
4. Probar qué puede y qué no puede hacer un lector con un archivo protegido.
5. Comparar tres modelos para un título concreto y recomendar uno con condiciones verificables.
6. Comunicar al lector con claridad qué restricciones tiene lo que compra.

## Por qué importa

Proteger es comprensible: escribir un libro cuesta, y ver que se copia sin permiso duele. Pero la protección tiene un precio que no paga quien copia, sino quien compró. Quien quiere copiar un texto suele encontrar formas; quien quiere leer con su voz sintética habitual puede encontrarse con una puerta cerrada.

La decisión también es contractual y de largo plazo. Un sistema de protección crea dependencia de una empresa y de un programa. Si el servicio cierra o cambia, ¿sigue funcionando el libro que alguien pagó? Y en la venta a bibliotecas, la protección va de la mano del modelo de préstamo: sin ella muchas editoriales no ofrecen préstamo digital, y con ella el préstamo tiene sus propias reglas.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Cifrado y licencia | Sin clave no se lee | Controla quién y dónde, y también limita |
| Marca de agua | Datos visibles o ocultos del comprador | Disuade sin restringir el uso |
| Accesibilidad | El sistema debe convivir con la tecnología de apoyo | Puede excluir a lectores |
| Préstamo | La licencia fija plazos y copias | Hace posible prestar y también limita |
| Conservación | El acceso depende de un servicio | Lo comprado puede dejar de abrirse |
| Ley | Algunos países prohíben eludir protecciones | El marco afecta a todos los actores |

## La idea, paso a paso

### Qué protege y qué no protege el derecho de autor

Antes de hablar de tecnología, separa dos cosas. El **derecho de autor** es una protección legal que, en general, nace con la obra y decide quién puede copiarla, distribuirla o adaptarla, con excepciones que varían. Una **medida técnica de protección** es un mecanismo que dificulta hacerlo. La primera existe aunque no uses ninguna medida; la segunda no crea derechos nuevos.

Esto importa porque se oye a menudo «sin DRM cualquiera puede copiarlo legalmente». Falso: que el archivo se pueda copiar no autoriza a distribuirlo. También se oye lo contrario: «con DRM está protegido». Tampoco es cierto en sentido absoluto: la protección reduce la facilidad de copia, no la elimina.

Muchos países han adoptado, siguiendo acuerdos internacionales de la Organización Mundial de la Propiedad Intelectual, normas que protegen las medidas técnicas y sancionan eludirlas, con excepciones que varían mucho. Por eso no daremos instrucciones para saltarse nada, y por eso la excepción que conozcas en un país no vale automáticamente en otro.

### Cómo funciona el DRM

**DRM** es la sigla en inglés de gestión de derechos digitales. En un libro digital, casi todos los sistemas comparten un esquema. El contenido se **cifra**: se transforma con una clave de modo que sin ella es un galimatías. Una **licencia** entrega la forma de descifrarlo a quien tiene derecho: un usuario, un dispositivo o una cuenta. Y una **aplicación compatible** sabe interpretar la licencia, descifrar y mostrar el texto, aplicando además las restricciones.

Las restricciones más habituales son el número de dispositivos, la prohibición o limitación de copiar y pegar, la limitación de impresión, la caducidad de un préstamo y la posibilidad de revocar el acceso.

![Secuencia de cinco momentos en la vida de un libro con DRM: cifrado, compra o préstamo, licencia, lectura en una aplicación y caducidad o cierre del servicio](../../../assets/diagramas/clases/26-19-2.svg)

El recorrido de la figura muestra que el libro protegido no es un objeto sino una relación que depende de varias piezas. La conclusión importante está en el último paso: hay que preguntar siempre qué queda cuando termina la licencia o el servicio. La figura deja de valer para sistemas sin licencia externa, como una contraseña fija en un PDF, que son mucho más débiles y tienen otros efectos.

En un EPUB, la especificación prevé archivos auxiliares dentro del contenedor: uno declara qué recursos están cifrados y otro puede guardar información de derechos. Por eso un EPUB protegido no se abre con cualquier programa: el programa no tiene la clave ni entiende la licencia. Las tiendas grandes usan sus propios sistemas, y los de unas no se leen en las aplicaciones de otras.

No confundas el cifrado de protección con la **ofuscación de fuentes** que permite la especificación EPUB. La ofuscación mezcla el archivo de una tipografía para cumplir ciertas licencias de fuente; no protege el texto del libro.

### Un estándar abierto: LCP

Existe una alternativa que busca no depender de un solo proveedor. **Readium LCP** (Licensed Content Protection) es un sistema de protección desarrollado por el consorcio EDRLab y publicado, según este, como norma ISO/IEC 23078-2:2024. Usa una frase de acceso del usuario para abrir la publicación y puede usarse en tiendas y bibliotecas.

El propio EDRLab afirma que se diseñó para no bloquear las tecnologías de apoyo, porque el texto sigue siendo texto y puede pasar a voz sintética o conservar descripciones y semántica. Es una afirmación del promotor: sirve como punto de partida para probar, no como prueba. Que un sistema respete la accesibilidad en su diseño no garantiza que cada aplicación que lo usa la respete.

### Adobe, Amazon, Apple y los demás

Los principales ecosistemas tienen sus sistemas propios: las aplicaciones de Amazon, de Apple y la tecnología de Adobe usada por muchas tiendas y bibliotecas son ejemplos habituales. Sus detalles técnicos, condiciones y políticas cambian, así que no los describimos aquí: consulta la documentación vigente del que te afecte. Lo que sí es estable es la pregunta que debes hacer: ¿con qué programas y aparatos podrá leer quien compre, y quién decide eso?

Una consecuencia frecuente es el **ecosistema cerrado**: el lector acumula libros en una tienda y le cuesta irse porque su biblioteca no se abre en otro sitio. Desde el punto de vista del editor, el sistema elegido por la tienda se aplica sobre tu libro y tu margen de decisión puede limitarse a activar o desactivar una casilla.

### Marca de agua social

La **marca de agua social**, a veces llamada filigrana digital, no cifra nada. Inserta datos que identifican la compra, como el nombre o un número de pedido, visibles en alguna página o escondidos en el archivo. Quien lo comparte sabe que se puede rastrear.

Tiene ventajas claras: el archivo se abre en cualquier programa compatible, la accesibilidad no se ve afectada por el sistema, el lector puede hacer copias para sí según lo permitan la ley y las condiciones, y no hay un servicio que pueda desaparecer. Tiene límites: se puede quitar con esfuerzo, no impide copiar y trata datos personales, por lo que hace falta informar, usar lo mínimo y respetar la normativa de protección de datos. No conviene imprimir el correo o la dirección de quien compra en cada página: además de la privacidad, afea la lectura.

Ejemplo de buena práctica inventada: una línea discreta al final: «Ejemplar de compra registrada con el código R-4821. Gracias por apoyar a la autora». Contraejemplo: el nombre completo, correo y dirección en el pie de cada página, que además estorba a quien amplía la letra y deja datos expuestos si el archivo se pierde.

Cuida que la marca no rompa la accesibilidad: que sea texto marcado correctamente y no interrumpa el orden de lectura a cada párrafo.

![Comparación de tres modelos: sin protección, marca de agua social y DRM con cifrado y licencia, con lo que cada uno permite y exige](../../../assets/diagramas/clases/26-19-1.svg)

La figura resume el intercambio. A medida que aumentas la restricción, ganas control y pierdes compatibilidad. No es una escala de seguridad en la que más sea mejor. Y no vale para una obra cuya licencia sea abierta: ahí la pregunta de protegerse no se plantea, sino la de cumplir la licencia.

### Efectos sobre la accesibilidad

Aquí está el núcleo ético de la clase. Un sistema puede afectar a la accesibilidad de varias formas: impidiendo que el lector de pantalla acceda al texto; obligando a usar una aplicación que no es accesible; desactivando la voz sintética; impidiendo cambiar la letra o los colores; exigiendo pasos de instalación o activación que una persona no puede completar sola; o impidiendo exportar notas.

El European Accessibility Act, que estudiaste, incluye entre los requisitos para libros electrónicos que las medidas de gestión de derechos digitales no bloqueen las funciones de accesibilidad. Esa exigencia no prohíbe proteger; exige que proteger no excluya. Cómo se aplica a tu caso depende de la ley nacional y de los hechos.

Fuera de Europa, el Tratado de Marrakech pide a los países adheridos que cuiden que las medidas tecnológicas no impidan a las personas beneficiarias disfrutar de las excepciones para copias accesibles. De nuevo, los detalles dependen de cómo cada país lo incorporó.

La accesibilidad no se comprueba leyendo una promesa comercial. Se comprueba con una prueba: abrir el libro protegido con las aplicaciones objetivo, activar el lector de pantalla del sistema, navegar por encabezados, pedir voz en alta, ampliar el texto, cambiar el tema, y repetirlo desde el primer paso de la compra.

### Préstamo y bibliotecas

El préstamo digital necesita algún modo de limitar cuántas personas tienen acceso y por cuánto tiempo, porque una copia digital no se gasta. Los modelos habituales en la industria combinan plazos y número de usuarios: una copia por persona a la vez, con lista de espera; un número limitado de préstamos o un plazo tras el que la licencia vence; acceso simultáneo para muchas personas con otro precio; o pago por cada uso. Las condiciones exactas varían entre plataformas y contratos, y cambian; verificar vigencia.

Para el autor o sello, elegir sin protección o sin un sistema compatible con préstamo puede cerrar el canal bibliotecario en la práctica, aunque legalmente no sea obligatorio. Pregunta a la biblioteca o distribuidora qué admite antes de decidir. Para el lector, el préstamo con protección implica que el libro dejará de abrirse al vencer el plazo, lo cual es aceptable si se explica.

### Compra, licencia y lo que el lector cree tener

Muchas tiendas venden en realidad una **licencia de uso**, no una copia que se pueda transferir o revender. La palabra «comprar» del botón puede llevar a creer algo distinto. Las condiciones de cada tienda lo aclaran y cambian. El principio para tu comunicación es simple: di con palabras claras qué puede hacer quien paga. ¿Cuántos dispositivos? ¿Puede leerlo sin conexión? ¿Puede prestarlo a su familia? ¿Qué pasa si cambia de aparato?

### Conservación

Una biblioteca personal o institucional quiere abrir sus libros dentro de veinte años. La protección complica eso porque añade una dependencia: la clave, el servidor de licencias y el programa. Cuando un servicio cierra, a veces se ofrece una solución, y a veces no. Los archivos sin protección y en formatos abiertos tienen mejores posibilidades de seguir abriéndose, aunque ningún formato es eterno.

Como editor, guarda tus propios originales y archivos de producción sin protección en un lugar seguro y con copias. Es la única forma de poder corregir, reeditar o cambiar de proveedor dentro de diez años.

### Efectos sobre la experiencia del lector

Más allá de la accesibilidad, la protección introduce pasos: crear cuentas, instalar aplicaciones, autorizar dispositivos, recordar una frase de acceso. Cada paso es una oportunidad de abandonar y una fuente de consultas. Si vendes directamente, esas consultas llegan a ti. Calcula el tiempo de soporte antes de activar nada.

Además, la protección puede afectar a usos legítimos, como copiar una cita para un trabajo, hacer anotaciones que se exporten o leer en un dispositivo poco común. Esos usos están regulados por las excepciones de cada país y por las condiciones de la tienda. La tecnología a veces prohíbe lo que la ley permitiría.

### Quién decide, y en qué momento

Rara vez la decisión la toma una sola persona. La autora puede tener en su contrato una cláusula que fije o permita fijar la protección; la editorial decide según su política; la distribuidora ofrece opciones; cada tienda aplica las suyas; y la biblioteca acepta o rechaza. Antes de opinar, averigua quién puede decidir qué y en qué documento está escrito. En el caso de Elena, que autopublica, buena parte depende de la casilla de la distribuidora, pero la tienda de un país puede aplicar su propio sistema encima.

El momento importa porque algunas decisiones no se pueden cambiar para los ejemplares ya vendidos. Una vez que un lector compró un archivo protegido, desactivar la protección en tu panel puede no afectar a su copia. Lee las condiciones vigentes del canal sobre este punto antes de publicar y anota la fecha. Decidir antes de publicar, con pruebas en un ejemplar de prueba, es mucho más barato que rectificar después.

### La protección desde el punto de vista de cada actor

Conviene escuchar cómo ve el asunto cada quien, porque las discusiones se atascan cuando se habla como si solo hubiera dos bandos. Para quien escribe, la protección responde a un temor concreto: perder ingresos de una obra que costó meses. Para el sello, puede ser una condición para que una distribuidora o una plataforma acepte el título. Para la biblioteca, es el mecanismo que le permite prestar con plazos acordados. Para la tienda, a veces es también un modo de que sus clientes sigan en su programa. Para quien lee, es una serie de pasos que puede no notar o que puede dejarle fuera.

Ninguna de esas posiciones es absurda, y por eso un análisis honesto las escribe todas antes de recomendar. La pregunta que ordena la conversación es quién asume el coste de cada medida. Si el coste cae en personas con discapacidad que pagaron el libro, la medida tiene que justificarse mucho mejor o cambiar. Y si el beneficio es para una sola de las partes, conviene decirlo sin disfrazarlo de protección para todos.

### Otras medidas que se confunden con protección

Conviene distinguir medidas menores que a veces se presentan como si fueran DRM. La **contraseña** de un PDF puede impedir abrirlo o limitar la copia, pero una contraseña compartida viaja con el archivo y las restricciones de permisos dependen de que el programa las respete. Algunas de esas restricciones pueden, además, impedir que la tecnología de apoyo lea el texto si no se configura el permiso correspondiente: compruébalo siempre en el PDF que entregas.

La **conversión a imágenes** de cada página para que no se pueda copiar destruye la accesibilidad por completo: no hay texto que leer, ampliar con calidad ni buscar. Es la peor protección posible y debe descartarse. El **registro de descargas** limitadas y los enlaces que caducan controlan la entrega, no el archivo; son útiles para reducir el abuso sin afectar la lectura, siempre que el lector pueda volver a descargar lo que pagó cuando tenga un problema.

El **aviso de derechos** en la primera página no impide nada, pero comunica con claridad qué se permite y qué no, y ofrece un modo de pedir permiso. Es barato, accesible y honesto. A menudo conviene combinarlo con la marca de agua.

### Cómo evaluar el riesgo de copia sin inventar datos

Es tentador decir «sin protección se venderá la mitad». No hay base para una cifra así, y los estudios sobre el efecto de la protección en las ventas no permiten una conclusión general que puedas aplicar a tu libro. Lo que sí puedes hacer es razonar sobre tu caso: quién es el público, cómo comparte hoy, qué precio tiene, si el libro se copia fácilmente de todos modos, si tienes comunidad que aprecie el apoyo directo, si hay alternativas como precio asequible, acceso fácil y agradecimiento.

Otra alternativa es el propio servicio: actualizaciones, materiales adicionales o una relación directa que vuelva la copia menos atractiva. No sustituyen la ley, pero reducen el incentivo.

![Cuatro cuadrantes que cruzan la exposición a la copia con la diversidad de necesidades y dispositivos del público del libro](../../../assets/diagramas/clases/26-19-3.svg)

La matriz sirve para ordenar la conversación, no para calcular. Coloca el libro según dos preguntas: cuánto riesgo de copia te parece y cuán diversos son los aparatos y necesidades de tu público. Deja de valer si la biblioteca o la plataforma exigen un sistema concreto: en ese caso la decisión se traslada a si aceptas las condiciones.

### Cómo probar un ejemplar protegido, paso a paso

Una prueba útil recorre el camino completo del lector, no solo la última pantalla. Empieza como si no supieras nada del sistema y anota dónde te detienes.

1. **Comprar o tomar prestado** con un ejemplar de prueba legítimo. Anota qué cuentas pide, qué datos recoge y si el formulario se completa solo con teclado.
2. **Instalar o abrir la aplicación.** ¿Está disponible para los sistemas de tu público? ¿Se puede instalar sin ayuda? ¿Los botones tienen nombre para el lector de pantalla?
3. **Activar la licencia.** ¿Qué pide? ¿Se anuncian los errores? Una frase de acceso mal escrita debe explicarse en texto.
4. **Leer.** Activa el lector de pantalla y recorre por encabezados, lee una tabla, escucha la descripción de una imagen y abre una nota.
5. **Ajustar.** Cambia tamaño, fuente, márgenes y tema. Comprueba que nada quede cortado.
6. **Salir y volver.** ¿Recuerda la posición? ¿Funciona sin conexión?
7. **Cambiar de aparato.** ¿Puedes leer en otro? ¿Qué hay que hacer y cuántas veces se permite?
8. **Terminar.** En un préstamo, ¿qué ocurre al vencer y qué se conserva de tus notas?

Para cada paso anota resultado, aplicación y versión, sistema y fecha. Un resultado del tipo «no pude completar el paso 3 con teclado» es más útil para decidir que diez párrafos sobre principios. Si no puedes probar un paso porque no tienes el aparato, escribe «no probado» y no lo cuentes como aprobado.

Lo ideal es que además una persona que usa tecnología de apoyo cada día haga el recorrido, con consentimiento, tareas claras y compensación justa, como viste en la clase sobre pruebas. Ella puede encontrar en dos minutos una barrera que tú no verás en una hora.

### Qué hacer cuando algo falla después de vender

La protección crea un tipo de soporte nuevo: alguien escribe que no puede abrir lo que pagó. Prepara una respuesta antes de que ocurra. Debe incluir cómo recibir la incidencia por un canal accesible, qué datos pedir (solo los necesarios), cuánto tardarás en contestar y qué solución ofreces cuando no hay arreglo técnico, como un archivo en otra vía que tus contratos permitan o el reembolso.

Ejemplo de mensaje, inventado: «Gracias por avisar. Para ayudarte necesito saber qué programa y sistema usas y en qué paso se detiene. No envíes contraseñas. Si no logramos resolverlo en tres días hábiles, te ofreceremos una alternativa o la devolución». No prometas lo que el contrato con la distribuidora no permite, y anota cada incidencia: tres iguales indican un problema del sistema y no del lector.

Define también el **plan de salida**. Si el proveedor de protección cambia sus condiciones o cierra, ¿cómo recuperas tus archivos y cómo ayudas a los compradores? Si no tienes respuesta, anótalo como riesgo abierto en tu análisis; no es un detalle menor.

## Ejemplo guiado

### Caso: el recetario de Elena

Todo es inventado. Elena vende un recetario de sesenta páginas. Su público incluye personas mayores que amplían mucho la letra, una lectora ciega que sigue su blog y cocineros que consultan desde el teléfono en la cocina.

**Paso 1, hechos.** Venta en web propia y en dos tiendas, con intención de ofrecerlo a una biblioteca comarcal. Precio bajo. Contenido con fotografías con texto alternativo y listas de ingredientes marcadas.

**Paso 2, tres modelos.** Sin protección, marca de agua y DRM.

| Criterio | Sin protección | Marca de agua | DRM |
| --- | --- | --- | --- |
| Copia | No se dificulta | Se disuade | Se dificulta |
| Lector de pantalla | Sin efecto | Sin efecto si es texto correcto | Depende de la aplicación |
| Ampliación y temas | Sin efecto | Sin efecto | Depende de la aplicación |
| Biblioteca | Depende de su sistema | Depende de su sistema | Suele ser requisito según plataforma |
| Soporte al cliente | Bajo | Bajo | Medio o alto |
| Privacidad | Sin datos | Datos mínimos del comprador | Cuenta y licencia |
| Conservación | Mejor | Mejor | Depende del servicio |

**Paso 3, probar.** Elena pide a su distribuidora un ejemplar protegido de prueba. Lo abre con la aplicación que la lectora ciega suele usar, activa el lector de pantalla y comprueba que no anuncia el texto del cuerpo, solo los botones de la aplicación. Es un resultado ficticio, pero verosímil: basta un caso así para que la casilla no se active sin más.

**Paso 4, decidir.** Recomienda marca de agua en su web, sin protección añadida en tiendas que lo permitan y, para la biblioteca, el sistema que la plataforma exija solo después de probarlo con tecnología de apoyo.

**Paso 5, comunicar.** Antes y después del texto en la ficha:

> Antes: «Libro protegido».
>
> Después: «Puedes leer este libro en los programas de EPUB que prefieras. Incluye un código de compra al final. Puedes usarlo en tus propios dispositivos; no está permitido redistribuirlo. Si usas tecnología de apoyo y algo no funciona, escríbenos a la dirección de contacto del libro».

### Segundo caso breve: el préstamo

La biblioteca responde que usa una plataforma que requiere protección. Elena pregunta: ¿qué sistema, qué aplicaciones, cuál es la forma accesible de tomar prestado y leer, y qué pasa al vencer el plazo? Recibe una respuesta parcial y la anota como pendiente. Acuerda probar en la aplicación indicada antes de firmar. La conclusión provisional es «sí, condicionado a prueba», no «sí».

### Tercer caso: el aviso que sustituye a la protección

Un sello ficticio de poesía publica tiradas cortas y conoce a buena parte de sus lectores. Activa protección en todos sus libros por costumbre. Cuando revisa las consultas del año, descubre que la mayoría son de compradores que no logran abrir el archivo en su aparato, y ninguna sobre copias. Decide, en los canales que lo permiten, pasar a marca de agua con un código y un texto amable: «Este ejemplar es tuyo. Si quieres compartirlo, regala otro; así seguimos publicando». Mantiene la protección donde la plataforma la impone.

Antes de extender la medida, el sello escribe qué observará: consultas de acceso, devoluciones y avisos de copia. No afirma de antemano que venderá más ni menos. Revisará a los seis meses con esos datos, sabiendo que no puede separar el efecto de la medida de todo lo demás que cambie en ese tiempo.

## Práctica

Duración: dos horas. Materiales: un título propio o ficticio, dos aplicaciones de lectura, un lector de pantalla gratuito y las condiciones vigentes de una plataforma que te interese.

1. **Ficha del título (15 minutos).** Público, canales, precio relativo, usos previstos. Entrega `ficha-titulo.md`.
2. **Hechos de la plataforma (30 minutos).** Lee las condiciones oficiales sobre protección y préstamo; anota fecha y lo que no dicen.
3. **Tabla de tres modelos (30 minutos).** Copia el formato del ejemplo y añade criterios que importen a tu público.
4. **Prueba (30 minutos).** Si dispones de un ejemplar protegido legítimo, ábrelo y prueba con lector de pantalla, ampliación y cambio de tema. Si no, escribe el guion de prueba y señálalo como no ejecutado.
5. **Recomendación (15 minutos).** Entrega `proteccion-titulo.md` con modelo elegido, condiciones, texto de comunicación y fecha de revisión.

No intentes retirar ni eludir ninguna protección: no es parte del taller.

## Ejercicios

**1. Clasifica medidas.** Di si son DRM, marca de agua, aviso legal u otra: contraseña de apertura en un PDF, número de pedido en la última página, licencia que caduca a las tres semanas, texto «todos los derechos reservados». *Criterio:* una línea de razón en cada uno. *Pista:* pregunta si restringe o solo informa o identifica.

**2. Efectos accesibles.** Para cada modelo anota dos efectos posibles en una persona que usa voz sintética. *Criterio:* específicos y verificables. *Solución orientativa:* con DRM, la aplicación puede no exponer el texto; con marca de agua repetida, la voz puede leer el código en cada página.

**3. Redacta la ficha.** Escribe en lenguaje sencillo las condiciones de uso de tu libro. *Criterio:* dispositivos, préstamo, sin conexión y contacto. *Pista:* léelas en voz alta a alguien.

**4. Guion de prueba.** Define seis pasos para probar un libro protegido, desde la compra. *Criterio:* cada paso con resultado esperado. *Orientación:* incluye activar la cuenta solo con teclado.

**5. Cambio de escenario.** El libro pasa a ser un manual para una universidad. ¿Qué criterios cambian? *Criterio:* al menos préstamo, tecnología de apoyo, acceso simultáneo y conservación.

**6. Argumento contrario.** Escribe el mejor argumento contra tu propia recomendación. *Criterio:* uno serio, con la condición que te haría cambiar de decisión.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Activar la protección sin probar | Comodidad de la casilla | Probar con un ejemplar antes de publicar |
| «El DRM evita la piratería» | Confundir obstáculo con imposibilidad | Hablar de dificultar y disuadir |
| Marca de agua con datos sensibles | Exceso de celo | Usar código y el mínimo de datos |
| Lector de pantalla mudo | La aplicación no expone el texto | Cambiar sistema o desactivarlo |
| Sin originales propios | Todo se delegó en la plataforma | Guardar archivos sin proteger con copias |
| Ficha que dice «comprar» sin explicar | Se copia el texto de la tienda | Explicar qué puede hacer el lector |
| Aplicar la misma receta a todo | Se busca simplicidad | Decidir por título y canal |

Los errores más graves dejan a alguien sin acceso a lo que pagó: una protección que bloquea la tecnología de apoyo y un servicio de licencias que se apaga sin alternativa. Ambos se previenen con una prueba y con una pregunta sobre qué pasa al final.

## Autoevaluación

**1. ¿Qué tres piezas comparten casi todos los sistemas de DRM de libros?**

<details><summary>Respuesta</summary>

Cifrado del contenido, licencia que autoriza el descifrado y aplicación compatible que aplica las condiciones.

</details>

**2. ¿En qué se diferencia la marca de agua del DRM?**

<details><summary>Respuesta</summary>

La marca identifica la compra sin restringir el uso; el DRM restringe con cifrado y licencia.

</details>

**3. ¿Por qué el DRM no crea derechos de autor?**

<details><summary>Respuesta</summary>

Porque los derechos nacen de la ley; la protección técnica solo dificulta ciertos usos y puede estar amparada por normas contra su elusión.

</details>

**4. ¿Qué exige el European Accessibility Act sobre la protección en ebooks?**

<details><summary>Respuesta</summary>

Que las medidas de gestión de derechos no bloqueen las funciones de accesibilidad. Su aplicación concreta depende de la ley nacional.

</details>

**5. ¿Por qué conviene probar en la aplicación y no solo confiar en el estándar?**

<details><summary>Respuesta</summary>

Porque que un sistema se diseñe para ser accesible no garantiza que cada aplicación que lo usa lo sea.

</details>

**6. ¿Qué riesgo de conservación introduce la protección?**

<details><summary>Respuesta</summary>

Depende de un servidor, una clave y un programa; si desaparecen, el libro puede dejar de abrirse.

</details>

**7. ¿Qué conviene comunicar antes de vender?**

<details><summary>Respuesta</summary>

Dispositivos admitidos, lectura sin conexión, préstamo, caducidad, datos que se tratan y forma de pedir ayuda.

</details>

**8. ¿Qué dato no deberías inventar al argumentar?**

<details><summary>Respuesta</summary>

El efecto en ventas o en copia: no hay una cifra general aplicable a tu título.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| DRM | digital rights management | Gestión de derechos con cifrado y licencias que restringe el uso |
| Cifrado | encryption | Transformación que impide leer sin clave |
| Licencia | license | Autorización de uso con condiciones |
| Marca de agua social | social watermarking | Datos que identifican la compra sin restringir |
| Medida técnica de protección | technological protection measure | Mecanismo que dificulta usos no autorizados |
| LCP | Licensed Content Protection | Sistema de protección del consorcio EDRLab |
| Ofuscación de fuentes | font obfuscation | Mezcla de archivos de tipografía previstos en EPUB |
| Préstamo digital | digital lending | Acceso temporal a una publicación por una biblioteca |
| Ecosistema cerrado | walled garden | Tienda cuyos libros no se abren fuera de sus programas |

## Evidencia y criterio de aceptación

El artefacto es `proteccion-titulo.md`: análisis de pros y contras de tres modelos para un título concreto.

Lista de verificación:

- Título, público y canales descritos.
- Tres modelos comparados con criterios de accesibilidad, préstamo, privacidad, conservación y soporte.
- Condiciones de plataforma con fecha de consulta.
- Pruebas ejecutadas o declaradas como no ejecutadas.
- Recomendación con condiciones que la harían cambiar.
- Texto de comunicación al lector en lenguaje claro.
- Aclaración de que no es asesoría legal.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Recomienda por intuición y sin mencionar acceso |
| Suficiente | Compara tres modelos con efectos sobre lectores y condiciones |
| Sólido | Además, prueba con tecnología de apoyo y plan de salida |

## Límites

No explicamos cómo funciona la criptografía ni cómo eludir protecciones. Las condiciones de tiendas, sistemas y bibliotecas cambian a menudo; verifica su vigencia. La legalidad de ciertos usos, la protección contra la elusión y las excepciones difieren por país; consulta la ley aplicable, esto no es asesoría legal.

Privacidad: la marca de agua y las licencias implican datos personales; recoge lo mínimo, informa y protege. Uso de IA: si usas un asistente para comparar condiciones, verifica cada afirmación en la fuente oficial y declara el uso. Accesibilidad: entrega tu análisis con encabezados y tablas correctas. Derechos: si el libro incluye imágenes o textos ajenos, la protección que apliques no puede contradecir sus licencias, especialmente si son abiertas.

### ¿La protección afecta también al audio?

Sí puede. Los audiolibros y los libros con narración sincronizada tienen sus propios sistemas y condiciones, y la aplicación debe permitir controlar velocidad, saltar y usar la tecnología de apoyo. Aplica la misma lista de pruebas al archivo de audio, y en particular comprueba que el índice se pueda navegar sin mirar la pantalla.

### ¿Cómo lo explico a mi distribuidora sin discutir?

Lleva hechos y una pregunta concreta: «Probé el ejemplar en esta aplicación, con esta versión, y el lector de pantalla no anuncia el texto. ¿Qué opciones de protección tienen, cuáles han probado con tecnología de apoyo y cómo desactivarla en este título?». Una pregunta con evidencia abre más puertas que una objeción general.

### ¿Puedo proteger un libro con licencia abierta?

Muchas licencias abiertas prohíben aplicar medidas que impidan a otros ejercer los permisos concedidos. Lee la licencia concreta antes de decidir.

### ¿Y si la tienda no me deja desactivarlo?

Entonces tu decisión es si vendes allí. Comunica las condiciones con claridad y ofrece, si puedes, otra vía.

## Fuentes

- EDRLab, documentación sobre Readium LCP. Qué respalda: funcionamiento general, publicación como ISO/IEC 23078-2:2024 y afirmaciones de accesibilidad del promotor. (oficial, consultada el 2026-12-26)
- Unión Europea, Directiva (UE) 2019/882, anexo I, requisitos para libros electrónicos. Qué respalda: que la gestión de derechos no bloquee la accesibilidad. (oficial, consultada el 2026-12-26 en la reproducción del sitio de legislación del Reino Unido)
- Organización Mundial de la Propiedad Intelectual, Tratado de Marrakech. Qué respalda: relación entre medidas tecnológicas y excepciones de accesibilidad. (sugerida, no consultada en esta versión)
- Organización Mundial de la Propiedad Intelectual, Tratado sobre Derecho de Autor. Qué respalda: protección jurídica de las medidas tecnológicas. (sugerida, no consultada en esta versión)
- W3C, EPUB 3.3, apartados de cifrado, derechos y ofuscación de fuentes. Qué respalda: archivos auxiliares del contenedor. (oficial, consultada el 2026-12-26)

## Conexiones y siguiente paso

Se apoya en «EPUB: estructura y paquete», donde viste el contenedor; en «Normativa de accesibilidad: European Accessibility Act y otras»; y en «Lectores de pantalla y pruebas con usuarios». El bloque de propiedad intelectual y derechos trata a fondo licencias, excepciones y contratos.

La siguiente clase, «Apps de lectura y plataformas de préstamo digital», mira desde el otro lado: los programas y servicios donde el lector abre el libro, con y sin protección.

---

<div align="center">

**[← Clase 26.18](../../26/18/README.md) · [📘 Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.20 →](../../26/20/README.md)**

[⏮ Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [Bloque 27 ⏭](../../../partes/27-metadatos-identificadores-y-descubribilidad.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
