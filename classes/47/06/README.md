<div align="center">

# 📗 Clase 47.06 — Documentación de software y APIs

**Bloque 47 · Edición educativa, técnica y especializada · clase 6 de 17**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 47.05](../../47/05/README.md) · [📘 Bloque 47](../../../partes/47-edicion-educativa-tecnica-y-especializada.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 47.07 →](../../47/07/README.md)**

[⏮ Bloque 46](../../../partes/46-escena-pantalla-y-produccion-de-obras.md) · [Bloque 48 ⏭](../../../partes/48-etica-sostenibilidad-y-responsabilidad-editorial.md)

</div>

---

**Roles que más usan esta parte:** [Mediador/a lector y bibliotecario/a escolar](../../../roles/mediador-lector-bibliotecario-escolar.md) · [Docente y tallerista de escritura](../../../roles/docente-tallerista-escritura.md)

## Antes de empezar

En Edición técnica: manuales y documentación escribiste un procedimiento para alguien frente a un objeto. Ahora el objeto es un programa, quien lee suele ser otra persona que programa, y el producto puede cambiar cada semana. Vas a necesitar la idea de una acción por paso y la de probar el texto, además del control de versiones que se trató en Control de cambios en Word y Google Docs y las herramientas de texto plano como Markdown que viste en la parte de software editorial.

El caso conductor, inventado. Una biblioteca municipal ofrece a otras instituciones una interfaz para consultar su catálogo. La programadora Sara Ortiz entrega a la editora Tamara Robledo un archivo que dice: «GET /libros devuelve libros. Acepta filtros. Ver código». Un equipo de una escuela intentó usarlo y abrió once consultas al soporte, casi todas sobre lo mismo: cómo buscar por título y qué pasa cuando no hay resultados.

Vas a producir un archivo llamado `doc-endpoint.md`: la página de un punto de acceso con propósito, petición, respuesta, errores, versión y ejemplo probado, más una nota de versión y la lista de cómo se mantendrá.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Distinguir tutorial, guía práctica, referencia y explicación, y decidir qué necesita quien lee.
2. Explicar qué es una API, una petición, una respuesta y un código de estado a alguien que no programa.
3. Documentar un punto de acceso con parámetros, ejemplos, errores y versión.
4. Escribir ejemplos de código que se puedan ejecutar y mantener sin exponer secretos.
5. Aplicar un versionado y redactar notas de cambios que permitan decidir si actualizar.
6. Organizar la edición de documentación en texto plano con revisión y control de cambios.
7. Planificar la prueba de la documentación con alguien que no conozca el producto.

## Por qué importa

La documentación es parte del producto. Una interfaz sin ella obliga a cada integrador a adivinar, a preguntar o a leer el código. Las consultas repetidas al soporte son el síntoma más barato de medir: cada una señala algo que el texto no dijo o no dejó encontrar.

El problema específico de este campo es el tiempo. Un libro impreso se corrige en la siguiente edición; una documentación desactualizada engaña hoy. Un ejemplo que ya no funciona hace que la persona desconfíe de todos los demás.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Tipo de documento | Responde a una necesidad concreta | Evita mezclar enseñar, resolver y consultar |
| Referencia | Describe de forma completa y uniforme | Permite confiar sin leer el código |
| Ejemplo ejecutable | Muestra una petición y su respuesta reales | Se copia y se adapta con menos errores |
| Versión | Identifica qué texto corresponde a qué producto | Evita seguir instrucciones obsoletas |
| Docs como código | Texto y cambios en el mismo flujo | Reduce el desfase |

## La idea, paso a paso

### Qué es una API, explicado sin programar

Una **interfaz de programación de aplicaciones**, o API, es un acuerdo sobre cómo un programa puede pedirle algo a otro. En el caso de la biblioteca, el programa de la escuela pregunta «dame los libros cuyo título contenga "río"» y el programa de la biblioteca contesta con una lista. No hace falta abrir la web ni hacer clic: la conversación ocurre entre programas.

En las API web que siguen el estilo más común, la pregunta es una **petición** con un método, que indica la intención, como GET para consultar; una ruta, que indica el recurso, como /libros; y, a veces, parámetros. La **respuesta** lleva un **código de estado**, un número que resume el resultado, y un cuerpo con datos, a menudo en formato JSON. Un 200 suele significar que la consulta salió bien; la familia de los 400 señala un problema con la petición; la de los 500, un problema del servidor.

Quien edita no necesita programar la API. Sí necesita entender qué se pide, qué se obtiene y qué puede salir mal, lo suficiente para detectar que el texto no lo dice.

### Cuatro tipos de documentación

![Cuatro cuadrantes según el marco Diátaxis: tutorial, guía práctica, referencia y explicación, cada uno para una necesidad distinta](../../../assets/diagramas/clases/47-06-1.svg)

La figura recoge la distinción que propone el marco Diátaxis: tutoriales orientados al aprendizaje, guías prácticas orientadas a una tarea, referencia orientada a la información y explicación orientada a la comprensión. Lo que se ve es que responden a preguntas diferentes de una misma persona en momentos distintos. La conclusión para Tamara es que la frase «Ver código» no cubre ninguno. La matriz es una herramienta de organización, no un molde obligatorio: un proyecto pequeño puede tener una sola página con secciones bien separadas, y algunos contenidos quedan en una frontera.

Un **tutorial** lleva de la mano por un camino seguro: «consulta tu primer libro». Una **guía práctica** resuelve algo concreto: «cómo paginar una búsqueda grande». La **referencia** enumera cada parámetro sin dramatismo. La **explicación** cuenta por qué los resultados se ordenan por relevancia y no por fecha.

Mezclarlos produce el texto que todos conocen: la referencia interrumpida por historias, o el tutorial que se desvía a enumerar veinte opciones antes de dejarte probar una.

### Explicar y referir

La referencia se escribe con uniformidad casi austera: cada parámetro con su nombre, tipo, si es obligatorio, valor por defecto, límites y ejemplo. La explicación puede discutir alternativas, advertir sobre malentendidos y contar el diseño. Cambia el tono y cambia la forma de leer: la referencia se consulta buscando un nombre; la explicación se lee seguida.

Un defecto frecuente en referencia es la descripción que repite el nombre: «limit: el límite». Dice mejor: «limit: cantidad máxima de resultados por página. Entero entre 1 y 100. Si se omite, se devuelven 20». Los valores de este ejemplo son inventados; en un proyecto real se toman del código o de quien lo mantiene y se verifican.

### La página de un punto de acceso

![Secuencia de lectura de una página de documentación de un punto de acceso: propósito, autenticación, petición, respuesta, errores y versión](../../../assets/diagramas/clases/47-06-3.svg)

La secuencia muestra el orden en que suele leer quien integra: para qué sirve, cómo identificarse, qué enviar, qué recibir y qué puede salir mal. Lo que sostiene es que la respuesta y los errores son tan parte del contrato como la petición. La figura deja de valer en interfaces que no son de petición y respuesta, como las que envían eventos; ahí habrá que describir cuándo llegan y en qué orden.

La página de Tamara debe decir: propósito; método y ruta; autenticación; parámetros con tipo, obligatoriedad y límites; ejemplo de petición; ejemplo de respuesta; descripción de los campos; errores con causa y solución; paginación; límites de uso si existen; y versión.

### Ejemplos ejecutables

Un ejemplo vale cuando se puede copiar, pegar y ver algo. Usa datos ficticios pero verosímiles y marcados como tales. Nunca incluyas claves, contraseñas o tokens reales: usa marcadores evidentes como TU_CLAVE, y explica de dónde se obtiene la propia. Publicar un secreto en un ejemplo es un incidente, no una errata; se revoca, no solo se borra.

Muestra la petición completa y la respuesta correspondiente, de modo que se puedan comparar campo por campo. Muestra además el caso vacío: cuando no hay resultados, la respuesta de la biblioteca es una lista vacía con código 200, no un error. Esta frase habría evitado varias de las once consultas.

Los ejemplos deben ejecutarse regularmente. Muchos equipos los prueban de forma automática contra un entorno de prueba; aunque sea manual, registra la fecha y la versión en que se probaron.

### Errores que ayudan

Un apartado de errores útil asocia cada código y mensaje con su causa probable y con lo que puede hacer la persona. «400: el parámetro limit supera el máximo. Envíe un valor entre 1 y 100». No basta con la lista de códigos estándar: interesa lo que esta interfaz devuelve y en qué circunstancias. Incluye también los errores que no dependen de quien consulta, como una interrupción, y qué conviene hacer, por ejemplo reintentar con espera.

### Especificaciones que describen la interfaz

Para interfaces HTTP existe la especificación OpenAPI, que describe en un archivo estructurado las rutas, operaciones, parámetros y respuestas; la versión 3.2.1 está fechada en septiembre de 2026. Con ese archivo se pueden generar referencias navegables y comprobar coherencia. No genera buenas explicaciones por sí sola: las descripciones de cada campo siguen siendo texto que alguien debe escribir y editar. Si el equipo ya usa OpenAPI, la edición se hace sobre las descripciones de ese archivo, y no sobre un documento aparte que se quedará atrás. Comprueba qué versión de la especificación admiten las herramientas del proyecto antes de usar rasgos recientes.

### Versiones y compatibilidad

Los programas de los demás dependen de que la interfaz se comporte como la documentación dice. Por eso los cambios se clasifican. El **versionado semántico** 2.0.0 usa tres números, mayor, menor y parche: el mayor sube con cambios incompatibles, el menor al añadir funciones compatibles y el parche al corregir errores sin romper. No todos los proyectos lo siguen; lo importante es que el criterio esté escrito y se cumpla.

La documentación debe indicar a qué versión corresponde y conservar la de versiones todavía en uso. Si un parámetro se va a retirar, la página lo marca como obsoleto, dice desde cuándo, qué lo sustituye y cuándo dejará de funcionar.

### Notas de versión que permiten decidir

Una nota de cambios no es el historial de confirmaciones del repositorio. Quien integra quiere saber: ¿esto me afecta?, ¿tengo que cambiar algo?, ¿qué gano? Agrupa en «cambios que rompen», «novedades», «correcciones» y «obsoleto». Cada entrada dice qué cambia desde el punto de vista de quien usa y qué hacer. «Refactor del módulo de búsqueda» no le dice nada; «La búsqueda por título ahora ignora tildes» sí.

### Texto plano y control de versiones

Muchos equipos escriben documentación en **Markdown** u otro formato de texto plano, guardado junto al código en un sistema de control de versiones. La práctica se conoce como **documentación como código**. Permite ver qué cambió línea por línea, revisar antes de publicar y publicar automáticamente.

Para editar así necesitas unas habilidades concretas: leer una comparación de cambios, proponer modificaciones en una rama o sugerencia, comentar sin reescribir y respetar la convención del equipo. No necesitas ser especialista en la herramienta, pero sí no enviar un documento adjunto que alguien tenga que transcribir.

### Mantener al día

![Ciclo de cinco pasos para mantener documentación al día: cambiar el producto, actualizar el texto, revisar, probar ejemplos y publicar con versión](../../../assets/diagramas/clases/47-06-2.svg)

El ciclo muestra que la documentación se actualiza como parte del cambio, no después. Sostiene que un cambio visible para quien integra no está terminado hasta que su texto está revisado. Deja de valer si la revisión se vuelve un trámite: aprobar sin probar el ejemplo mantiene el ritmo y deja pasar errores. Una práctica útil es que quien cambia el producto escriba el primer borrador, porque sabe qué cambió, y que quien edita lo vuelva legible para quien no lo sabe.

Asigna dueños: cada página tiene una persona o equipo responsable y una fecha de última verificación. Las páginas sin dueño se pudren primero.

### Encontrar y ser encontrado

La documentación se entra por cualquier sitio, muchas veces desde un buscador. Cada página necesita un título que diga qué resuelve, una frase inicial que confirme que es la correcta, su versión y enlaces a lo anterior y lo siguiente. Los mensajes de error, escritos literalmente, ayudan a quien los pega en la búsqueda. Comprueba la búsqueda interna con las palabras de los usuarios y no solo con los nombres internos.

### Lenguaje y consistencia

Fija el vocabulario: «consulta», «petición», «solicitud» y «llamada» no deben alternarse al azar para la misma cosa. Los nombres de parámetros y campos se escriben exactamente como en el código, con su mayúscula, en formato de código. No traduzcas identificadores. Usa la segunda persona de forma constante y evita prometer lo que no está garantizado, como «siempre» o «instantáneo».

### Accesibilidad en documentación

Los ejemplos de código deben ser texto seleccionable, no capturas. Las tablas necesitan encabezados. Los diagramas requieren descripción. El resaltado de sintaxis no debe depender solo del color para comunicar algo importante. Las animaciones de interfaz, si existen, se acompañan con pasos escritos.

### Probar la documentación

Pide a alguien que no conozca la interfaz que complete una tarea solo con el texto: «encuentra los libros cuyo título contenga "río" y muéstrame la segunda página». Cronometra, observa y anota dónde se detiene. Si abre el código para entender, falta documentación. Si prueba tres cosas que la página no describe, falta un caso. Compara después con las consultas al soporte, que son otra fuente de datos.

### Qué no puede garantizar el texto

La documentación describe un comportamiento, no lo asegura. Si la respuesta real difiere de lo descrito, hay un error en uno de los dos, y alguien tiene que decidir cuál. La edición no arbitra eso sola: avisa, registra y pide confirmación. Tampoco sustituye las condiciones de uso, licencias o acuerdos de servicio, que tienen autores y valor propios.

### La guía de inicio: los primeros diez minutos

El documento que más decide si alguien se queda es la guía de inicio. Promete algo pequeño y real: hacer la primera consulta y ver una respuesta. Para cumplirlo debe declarar lo que hace falta tener (una clave, una herramienta para enviar peticiones), dar los pasos en orden y mostrar qué se verá al acertar. No explica todas las opciones ni la arquitectura. Cada desvío es una ocasión de perder a la persona.

Un buen criterio de edición es preguntar en cada párrafo si hace falta para llegar al primer resultado. Lo que no hace falta va a otra página con un enlace al final. El contraejemplo es la guía que empieza con la historia del proyecto, sigue con cómo instalar cuatro lenguajes distintos y recién en la página cinco muestra una petición: quien venía a probar ya se fue.

Prueba la guía desde cero, en un equipo limpio o pidiendo a alguien que nunca la usó. Los pasos que el autor da por sentados, como instalar una herramienta o configurar una variable, aparecen allí.

### Paginación y grandes cantidades

Cuando una respuesta puede tener miles de elementos, la interfaz la entrega por páginas. La documentación tiene que decir cómo se pide la siguiente, cómo se sabe que no quedan más, cuál es el tamaño máximo y qué pasa si los datos cambian mientras se recorren. Este último punto se olvida: si la biblioteca añade un libro entre la página uno y la dos, un elemento puede repetirse o saltarse, según cómo esté construida la interfaz. No hace falta que quien edita lo resuelva; sí que pregunte y que el texto lo advierta.

Explica la paginación con un ejemplo que tenga más de una página, por pequeño que sea. Un ejemplo con un solo resultado oculta justo lo que la persona va a necesitar.

### Límites de uso y buen comportamiento

Muchas interfaces limitan cuántas peticiones se pueden hacer en un tiempo. La página debe decir el límite si existe, cómo se informa al superarlo y qué hacer, por ejemplo esperar antes de reintentar. No inventes cifras ni las copies de otro servicio: tómalas de quien administra la interfaz y anota la fecha. Recomendar reintentos sin espera puede empeorar una sobrecarga.

### Autenticación y datos sensibles

Explica cómo se obtiene la credencial, dónde se envía y cómo protegerla, sin convertir la página en un curso de seguridad. Di claramente que no se incluya en la dirección, en repositorios públicos ni en capturas compartidas, y a quién avisar si se expuso. Si los datos devueltos contienen información de personas, la documentación debe indicar qué restricciones de uso tienen; la ley aplicable y los acuerdos con el titular deciden cuáles. No hagas de la ausencia de una nota una autorización implícita.

### Guías prácticas que parten de una tarea

Una buena guía práctica tiene un título con forma de tarea: «Cómo mostrar solo los libros disponibles». Empieza diciendo qué supone que ya sabes, da los pasos con las peticiones correspondientes y termina con una comprobación. No enseña los fundamentos ni describe todos los parámetros. Si necesita mucha explicación previa, quizá debería dividirse.

Las guías se escogen según las tareas que la gente intenta. Las consultas al soporte, los foros del proyecto y la observación de una prueba son buenas fuentes. Escribir guías sobre lo que al equipo le parece interesante llena el sitio y deja sin respuesta lo que se pregunta a diario.

### Explicaciones que valen la espera

La explicación responde a «por qué»: por qué la búsqueda ignora tildes, por qué los identificadores no son correlativos, por qué hay dos versiones activas. No es una disculpa ni un anuncio. Puede mostrar alternativas descartadas y sus costos, lo que ayuda a que quien integra tome decisiones compatibles. Su lugar es una página propia, enlazada desde la referencia, para que no interrumpa a quien busca un dato.

### Cómo revisar una documentación ajena

Cuando te encargan editar documentación existente, no empieces por el estilo. Haz primero un inventario: qué páginas hay, de qué tipo es cada una, qué versión describen y cuándo se tocaron. Después elige las tres tareas más frecuentes y recórrelas. Anota dónde fallan, qué falta y qué contradice al producto. Solo entonces ordena el vocabulario y las formas.

Entrega un informe con problemas clasificados por gravedad: comportamiento falso, ejemplo roto, información ausente, confusión de tipos, estilo. Quien tiene un equipo ocupado actuará sobre los dos primeros; los demás pueden planificarse. Un informe que mezcla comas con credenciales expuestas no permite priorizar.

### Cambios sugeridos frente a reescritura

En un repositorio, proponer cambios pequeños y explicados facilita la revisión. Una reescritura completa de cien líneas obliga a quien programa a releerlo todo y puede introducir errores técnicos sin que nadie los vea. Cambia un tema cada vez, explica el motivo en la propuesta y marca las dudas como preguntas, no como correcciones. «¿Seguro que devuelve 200 con lista vacía?» protege más que cambiar la frase por intuición.

### Tipos de dato que confunden

Los campos de una respuesta necesitan descripción precisa. Una fecha debe decir su formato y su zona horaria, porque «03/04» se lee de dos maneras según el país; un formato internacional como año, mes y día evita la ambigüedad. Un valor booleano debe explicar qué significa cada estado: «disponible: true» puede querer decir que hay un ejemplar en la sala o que la obra puede pedirse. Un campo que a veces falta o llega vacío se declara así, con la diferencia entre ausente, nulo y cadena vacía si el sistema la hace.

Los identificadores merecen una frase sobre su estabilidad. Si pueden cambiar al migrar el catálogo, quien integra no debería guardarlos como referencia permanente. Ese dato, que solo conoce quien mantiene el sistema, puede ahorrar meses de errores a las escuelas.

### Idempotencia y efectos

Las consultas como la búsqueda no cambian nada: repetirlas es inofensivo. Las operaciones que crean, modifican o borran sí tienen efectos, y la documentación debe decirlo antes del ejemplo. Si repetir una petición de reserva crea dos reservas, hay que advertirlo y explicar cómo evitarlo cuando la interfaz lo permita. Es la misma lógica de la advertencia antes del paso que aprendiste con el purificador, aplicada a un programa.

Ofrece siempre un entorno de prueba cuando exista, y di claramente si los ejemplos van contra él o contra los datos reales. Copiar un ejemplo de borrado que apunta al sistema real es un accidente que la documentación puede prevenir.

### Cómo se publica y se archiva

El sitio de documentación suele tener un selector de versiones. Comprueba que la página que encuentra un buscador no sea una antigua sin aviso: muchas veces la versión más visitada es la que ya no debería usarse. Coloca en las antiguas una franja visible que diga qué versión describen y dónde está la vigente. Cuando retires una versión, conserva un archivo consultable si hay quien todavía la usa, y anuncia la fecha con margen suficiente para que las instituciones planifiquen el cambio.

Un registro de redirecciones evita que los enlaces guardados en correos o manuales ajenos terminen en una página vacía. Si renombras una sección, deja que la dirección anterior lleve a la nueva.

### Medir sin engañarse

Los sitios de documentación suelen ofrecer cifras de visitas. Una página muy visitada puede ser muy útil o muy confusa, porque la gente vuelve a ella sin encontrar la respuesta. Combina las cifras con consultas al soporte y observación directa antes de decidir. Los botones de «¿te sirvió?» aportan una señal débil: responde poca gente y casi siempre la que está enfadada o muy satisfecha.

### Un repaso antes de publicar

Antes de dar por buena una página, léela como quien llega desde un buscador sin contexto. ¿Sabe en las tres primeras líneas qué hace, a qué versión se refiere y qué necesita para probarlo? Abre cada enlace, copia cada ejemplo tal cual aparece publicado, porque la conversión a la web a veces altera comillas, guiones o sangrías y el texto que funcionaba en el borrador deja de funcionar en pantalla. Revisa también el ancho: un bloque de código que se sale de un teléfono obliga a desplazarse y a perder la línea. Estas comprobaciones llevan minutos y evitan que el primer lector sea quien las haga.

### Contraejemplo de página engañosa

Imagina una página con título claro, tabla ordenada y ejemplo bonito, fechada hace dos versiones. El parámetro que muestra ya no existe. Es peor que una página pobre, porque inspira confianza. La defensa no es escribir mejor, sino mostrar la versión, asignar un responsable y probar el ejemplo cada vez que cambia el producto. La apariencia de cuidado sin verificación es el riesgo característico de este género.

### Traducir documentación

Si la documentación se publica en más de un idioma, decide cuál es la fuente y cómo se marca el desfase. Una traducción que se quedó una versión atrás debe decirlo en la propia página. Los códigos, nombres de campos y rutas no se traducen; los comentarios dentro de los ejemplos sí pueden traducirse si no alteran la ejecución. Mantén el glosario bilingüe para que «deprecated» sea siempre el mismo término en castellano.

### Documentar para agentes y para personas

Cada vez más la documentación se lee también por herramientas automáticas que ayudan a programar. Eso no cambia las reglas básicas y las refuerza: nombres exactos, ejemplos correctos, errores descritos y versiones visibles. Un texto ambiguo se interpreta mal en cadena y la herramienta puede presentar el error con seguridad. No escribas para la herramienta a costa de la persona; escribe de forma que ambas puedan comprobar lo que dices.

## Ejemplo guiado

### Caso 1: la página de la búsqueda

Todo lo que sigue es ficticio.

**Antes:** «GET /libros devuelve libros. Acepta filtros. Ver código».

**Después**, el comienzo de la página:

> **Buscar libros por título.** Devuelve libros del catálogo cuyo título contiene el texto indicado, en páginas.
>
> Método y ruta: GET /libros
>
> Autenticación: envíe su clave en la cabecera Authorization. Pídala a la biblioteca; no la incluya en la dirección.

Y una tabla de parámetros:

| Nombre | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| titulo | texto | no | Fragmento del título; no distingue mayúsculas ni tildes |
| pagina | entero | no | Empieza en 1; por defecto 1 |
| limit | entero | no | De 1 a 100; por defecto 20 |

El ejemplo de petición y respuesta:

```json
GET /libros?titulo=rio&limit=2
Authorization: Bearer TU_CLAVE

200
{
  "total": 1,
  "pagina": 1,
  "resultados": [
    { "id": "lib-014", "titulo": "El río lento", "disponible": true }
  ]
}
```

Debajo, el caso vacío: si no hay coincidencias, total es 0 y resultados es una lista vacía, con estado 200. Luego, los errores: 401 si falta la clave o no es válida; 400 si limit está fuera de rango.

Tamara pregunta a Sara dos cosas que el código resolvía y el texto no: si la búsqueda ignora tildes y qué pasa al pedir una página inexistente. Sara comprueba: ignora tildes; la página inexistente devuelve lista vacía. Ambas respuestas se anotan con su fecha.

**Prueba.** Un voluntario consigue la primera consulta en pocos minutos, pero pregunta cómo sabe cuántas páginas hay. Se añade: «número de páginas = total dividido por limit, redondeado hacia arriba».

### Caso 2: una nota de versión

Sara renombra «limit» a «tamano» en la versión siguiente. Su nota inicial decía: «Renombrado parámetro». Tamara la reescribe: «Cambio que rompe: el parámetro limit pasa a llamarse tamano. Las peticiones con limit devolverán error 400 a partir de la versión 3.0.0. Cambie el nombre en su código antes de actualizar». Y propone que durante una versión menor se admitan ambos con aviso. Sara acepta, porque el costo de soportar dos nombres un tiempo es menor que romper las integraciones de las escuelas sin aviso.

### Caso 3: las once consultas

Tamara pide a soporte las consultas sin datos personales y las clasifica. Seis preguntan cómo buscar por título, tres qué significa una lista vacía, una pide el límite máximo y una reporta un error real de codificación de caracteres en los títulos. Esa clasificación decide el orden de trabajo: el ejemplo de búsqueda y el caso vacío van arriba de la página; el límite entra en la tabla; el error se envía a Sara como defecto del sistema, no como texto pendiente.

Un mes después, con la página nueva, se vuelve a contar. Si las preguntas sobre búsqueda bajan, hay un indicio favorable, sin atribuir toda la causa al texto, porque pueden haber cambiado también los usuarios o la temporada.

## Práctica

### Taller: documenta un punto de acceso

**Materiales.** Una API pública con documentación que puedas consultar, o una inventada con respuestas que definas tú y declares ficticias; un editor de texto; opcionalmente una herramienta para enviar peticiones; una persona ajena.

**Tiempo.** Unas tres horas.

1. **Necesidad (15 min).** Escribe la tarea que alguien quiere lograr y el tipo de documento que corresponde.
2. **Explorar (30 min).** Haz las peticiones o define las respuestas, incluido el caso vacío y dos errores.
3. **Página (50 min).** Redacta las partes de la figura 3 en Markdown.
4. **Ejemplo (25 min).** Prueba o comprueba cada ejemplo y anota fecha y versión.
5. **Nota de versión (15 min).** Simula un cambio incompatible y redacta la nota.
6. **Prueba (25 min).** Pide completar la tarea sin ayuda.
7. **Plan de mantenimiento (20 min).** Dueño, fecha de revisión y disparadores.

**Entregables.** `doc-endpoint.md`, `nota-version.md` y `plan-mantenimiento.md`.

## Ejercicios

### 1. Clasifica

Toma diez fragmentos de documentación y di si son tutorial, guía, referencia o explicación.

**Criterio de aceptación:** cada clasificación con una razón. **Pista:** pregunta qué quiere hacer quien lee en ese momento.

### 2. Arregla una descripción circular

Reescribe cinco descripciones del tipo «status: el estado».

**Criterio:** cada una dice valores posibles, significado y efecto. **Solución comentada:** si no conoces los valores, el ejercicio es escribir la pregunta que harías a quien programa.

### 3. Caso vacío y errores

Documenta tres situaciones distintas del éxito.

**Criterio:** cada una tiene estado, ejemplo y acción. **Pista:** clave caducada, parámetro mal escrito, lista vacía.

### 4. Nota de cambios

Convierte cinco mensajes de confirmación en una nota para integradores.

**Criterio:** se distingue lo que rompe de lo que no. **Pista:** elimina lo que no afecte a quien usa.

### 5. Encuentra el secreto

Revisa un ejemplo y localiza datos que no deberían publicarse.

**Criterio:** lista de datos y sustitutos. **Pista:** claves, correos reales, rutas internas, identificadores de personas.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| «Ver código» como documentación | Se escribió para quien ya sabe | Describe propósito, petición, respuesta y errores |
| Ejemplo que falla | Nadie lo ejecutó tras el último cambio | Probarlo en el flujo de publicación |
| Referencia con anécdotas | Se mezclaron tipos | Separar explicación en su página |
| Clave real en un ejemplo | Copiado desde una sesión | Marcadores y revocación inmediata |
| Cambios sin aviso | No hay criterio de versiones | Escribir política y notas por versión |
| Caso vacío omitido | Solo se probó el éxito | Documentar vacíos y errores |

Los dos más graves son la credencial publicada, porque abre el sistema a terceros, y la documentación que describe un comportamiento que ya no existe, porque engaña con apariencia de autoridad.

## Autoevaluación

**1. ¿Qué diferencia a un tutorial de una guía práctica?**

<details><summary>Respuesta</summary>

El tutorial enseña a quien empieza con un camino seguro; la guía ayuda a quien ya sabe a resolver una tarea concreta.

</details>

**2. ¿Por qué documentar el caso sin resultados?**

<details><summary>Respuesta</summary>

Porque quien integra necesita saber si la lista vacía es éxito o error, y escribir su programa en consecuencia.

</details>

**3. Un equipo borra una clave publicada por error. ¿Basta?**

<details><summary>Respuesta</summary>

No. Pudo copiarse y queda en historiales. Hay que revocarla y generar otra, además de retirarla.

</details>

**4. ¿Qué indica subir el número mayor en versionado semántico?**

<details><summary>Respuesta</summary>

Que hay cambios incompatibles con la versión anterior, que pueden obligar a modificar el código de quien integra.

</details>

**5. ¿Qué aporta escribir documentación en texto plano con control de versiones?**

<details><summary>Respuesta</summary>

Permite ver y revisar cambios línea por línea, atarlos a cambios del producto y conservar el historial.

</details>

**6. ¿Qué debe saber una nota de cambios desde la perspectiva de quien lee?**

<details><summary>Respuesta</summary>

Si le afecta, qué tiene que cambiar, desde cuándo y qué obtiene.

</details>

**7. ¿Qué señales indican que la documentación falla?**

<details><summary>Respuesta</summary>

Consultas repetidas al soporte, personas que leen el código para entender, ejemplos que fallan y tareas que no se completan en la prueba.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| API | application programming interface | Acuerdo para que un programa solicite funciones o datos a otro. |
| Endpoint | endpoint | Ruta concreta a la que se envían peticiones. |
| Parámetro | parameter | Dato que modifica una petición. |
| Código de estado | status code | Número que resume el resultado de una petición HTTP. |
| Referencia | reference documentation | Descripción completa y uniforme para consultar. |
| Documentación como código | docs as code | Escribir y revisar documentación con las herramientas del desarrollo. |
| Obsoleto | deprecated | Funcionalidad que sigue pero se retirará. |
| Token | token | Credencial que autoriza el acceso y no debe publicarse. |

## Evidencia y criterio de aceptación

El artefacto es `doc-endpoint.md`: página de un punto de acceso con ejemplo, errores y versión.

Lista de verificación:

- Propósito en una frase y método y ruta correctos.
- Parámetros con tipo, obligatoriedad, límites y valor por defecto.
- Ejemplo de petición y respuesta que coinciden y se comprobaron.
- Caso vacío y al menos dos errores con acción.
- Ningún secreto real.
- Versión, fecha y responsable.
- Prueba con persona ajena registrada.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Completitud | Solo éxito | Errores y vacíos | Límites, paginación y obsolescencia |
| Ejemplos | No comprobados | Comprobados y fechados | Comprobados en el flujo de publicación |
| Utilidad | Requiere leer el código | Tarea completable | Tarea completable por alguien nuevo sin ayuda |

## Límites

No aprendes aquí a diseñar ni a programar APIs, ni seguridad de sistemas. La autenticación, el tratamiento de datos y los límites de uso requieren especialistas y, a veces, revisión legal. Los formatos y herramientas cambian; verifica versiones antes de afirmar compatibilidad.

Los ejemplos con personas o instituciones son ficticios. Si usas inteligencia artificial para redactar, comprueba cada parámetro, código y comportamiento contra el sistema real: las herramientas inventan opciones que suenan lógicas. No pegues en servicios externos código ni claves de un cliente sin autorización.

### ¿Basta con la referencia generada automáticamente?

Sirve para la exactitud de nombres y tipos, si el archivo de origen está al día. No basta para quien empieza, que necesita un camino, un ejemplo con contexto y una explicación de los errores probables.

### ¿Cuántos ejemplos en cuántos lenguajes?

Empieza con uno en el formato más neutro, que suele ser la petición HTTP, y añade lenguajes solo cuando puedas mantenerlos todos. Cinco ejemplos desactualizados son peores que uno correcto, porque la persona no sabe cuál creer.

### ¿Quién debería escribir el primer borrador?

Normalmente quien implementa el cambio, porque lo conoce. La persona editora lo vuelve útil para quien no lo conoce, pregunta lo implícito y comprueba la coherencia. Funciona mejor como revisión conjunta que como traspaso.

## Fuentes

- Diátaxis, marco para organizar documentación, https://diataxis.fr/. Qué respalda: la distinción entre tutoriales, guías, referencia y explicación (oficial, consultada el 2026-12-27).
- OpenAPI Initiative, *OpenAPI Specification*, versión 3.2.1, https://spec.openapis.org/oas/latest.html. Qué respalda: la descripción estructurada de rutas, operaciones y respuestas (oficial, consultada el 2026-12-27).
- *Semantic Versioning 2.0.0*, https://semver.org/. Qué respalda: el significado de las cifras mayor, menor y parche (oficial, consultada el 2026-12-27).
- IETF, RFC 9110, *HTTP Semantics*. Qué respalda: métodos y códigos de estado de HTTP (sugerida, no consultada en esta versión).
- Anne Gentle, *Docs Like Code*. Qué respalda: el trabajo de documentación con herramientas de desarrollo (sugerida, no consultada en esta versión).
- W3C, *Web Content Accessibility Guidelines (WCAG) 2.2*, https://www.w3.org/TR/WCAG22/. Qué respalda: texto real y alternativas en contenido web (oficial, consultada el 2026-12-27).

## Conexiones y siguiente paso

Continúa Edición técnica: manuales y documentación y se apoya en Markdown, Pandoc y flujos de texto plano de la parte de software editorial y en Verificación de datos y citas. La idea de versiones reaparece en Edición jurídica y legislativa.

El siguiente paso es Edición jurídica y legislativa. Cambia el objeto, pero sigue la pregunta central: qué versión de la verdad está leyendo la persona y cómo lo sabe.

---

<div align="center">

**[← Clase 47.05](../../47/05/README.md) · [📘 Bloque 47](../../../partes/47-edicion-educativa-tecnica-y-especializada.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 47.07 →](../../47/07/README.md)**

[⏮ Bloque 46](../../../partes/46-escena-pantalla-y-produccion-de-obras.md) · [Bloque 48 ⏭](../../../partes/48-etica-sostenibilidad-y-responsabilidad-editorial.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
