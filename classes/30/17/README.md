<div align="center">

# 📗 Clase 30.17 — Preservación digital: formatos, migración y OAIS

**Bloque 30 · Bibliotecología, catalogación y preservación · clase 17 de 24**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 30.16](../../30/16/README.md) · [📘 Bloque 30](../../../partes/30-bibliotecologia-catalogacion-y-preservacion.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 30.18 →](../../30/18/README.md)**

[⏮ Bloque 29](../../../partes/29-revistas-y-publicaciones-seriadas.md) · [Bloque 31 ⏭](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md)

</div>

---

**Roles que más usan esta parte:** [Indexador/a y documentalista](../../../roles/indexador-documentalista.md) · [Bibliotecario/a y catalogador/a](../../../roles/bibliotecario-catalogador.md) · [Archivista y especialista en preservación digital](../../../roles/archivista-preservacion-digital.md) · [Mediador/a lector y bibliotecario/a escolar](../../../roles/mediador-lector-bibliotecario-escolar.md)

## Antes de empezar

En Preservación física: conservación y restauración aprendiste que un objeto de papel se degrada despacio y que su daño suele verse. Un archivo digital es distinto: no amarillea, no huele a moho, y sin embargo puede dejar de abrirse de un día para otro, o abrirse con contenido alterado sin que nadie lo note. Las razones son otras y el método también.

De Digital publishing, EPUB y accesibilidad traes la idea de que un libro digital es un conjunto de archivos con estructura, hojas de estilo, imágenes y metadatos. De Archivística básica para editoriales, que cada documento necesita contexto y responsable. No hace falta saber programar.

El caso es ficticio. Ediciones Marjal tiene los libros de doce años repartidos entre un disco externo, la nube personal de una antigua colaboradora y los correos de la imprenta. Cuando quiere reeditar un título de 2015, descubre que el archivo de maquetación pide una versión antigua del programa y tipografías que ya no están instaladas. El libro existe impreso; el archivo, a medias.

Vas a producir `plan-preservacion-digital.md`: formatos, copias, verificación y calendario de migración para una colección pequeña.

## Resultados de aprendizaje

Al terminar podrás:

1. Explicar por qué guardar un archivo no equivale a preservarlo.
2. Elegir formatos de conservación con criterios explícitos y saber qué se pierde al convertir.
3. Diseñar un sistema de copias en lugares y medios distintos y verificarlas con sumas de control.
4. Describir las funciones principales del modelo OAIS y aplicarlas a una escala pequeña.
5. Comparar migración, emulación y conservación de bits.
6. Definir metadatos de preservación, responsables y calendario de revisión.

## Por qué importa

Buena parte de lo que una editorial produce hoy nace digital. El interior de un libro, la cubierta, la versión EPUB, los metadatos que alimentan tiendas y bibliotecas, las licencias de imágenes. Si esos archivos se pierden, se pierde la posibilidad de reimprimir, corregir, adaptar a accesibilidad, licenciar una traducción o depositar una copia. Recuperar desde un ejemplar impreso es posible, pero es caro, pierde calidad y no recupera la estructura.

El peligro principal no suele ser una catástrofe espectacular, sino la suma de descuidos: un solo disco, una contraseña de alguien que se fue, un formato propietario, una copia automática que copió también el error. La preservación digital es el trabajo continuado de que un archivo siga siendo legible, auténtico y localizable.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Copias | Varias, en lugares distintos | Un fallo único no destruye todo |
| Integridad | Sumas de control periódicas | Detecta corrupción silenciosa |
| Formatos | Documentados y ampliamente usados | Sobreviven al programa que los creó |
| Metadatos | Describen qué es y cómo abrirlo | Sin ellos el archivo es un enigma |
| Planificación | Se vigila la obsolescencia | Se migra antes de que sea tarde |
| Responsabilidad | Alguien lo hace y lo registra | El esfuerzo no depende de la memoria |

## La idea, paso a paso

### Guardar no es preservar

Guardar es colocar un archivo en algún sitio. **Preservar** es garantizar que dentro de diez o veinte años alguien pueda encontrarlo, abrirlo, entenderlo y confiar en que no ha cambiado. Son cuatro condiciones, y cada una puede fallar por separado.

Puedes tener el archivo y no encontrarlo porque se llama «doc_final3». Puedes encontrarlo y no abrirlo porque el formato exige un programa que ya no funciona. Puedes abrirlo y no entenderlo porque nadie anotó qué versión es. Puedes entenderlo y no saber si es el que se publicó. Por eso la preservación combina tecnología, descripción y organización.

**Contraejemplo.** «Está en la nube» suena a resuelto. Un servicio en la nube puede sincronizar un borrado accidental, cerrar, cambiar sus condiciones o bloquear una cuenta. Puede ser una de las copias, nunca la única garantía.

### Las amenazas

Conviene nombrarlas. El **fallo de soporte**: discos que se estropean, memorias que pierden datos. La **corrupción silenciosa**: un bit cambia y el archivo parece entero. La **obsolescencia** de formatos, programas y dispositivos. El **error humano**: borrar, sobrescribir, mover. Los **ataques**, como el cifrado malicioso. La **pérdida institucional**: cambia el personal, se cierra la empresa, caduca un contrato. Y la **pérdida de contexto**: se conserva el archivo sin saber qué es.

Ninguna medida protege contra todas. Por eso se combinan copias, verificación, formatos, descripción y gobierno.

### Inventariar antes de proteger

No puedes preservar lo que no sabes que tienes. El primer trabajo es un inventario: qué colecciones hay, dónde están físicamente, cuántos archivos, de qué formatos, de qué fechas, cuánto ocupan y quién los controla. Es frecuente descubrir que lo más importante está en el lugar menos previsto, como la carpeta de descargas de alguien o el adjunto de un correo de imprenta.

Para cada grupo anota además si existe otra copia en otro sitio. Esa columna, «copia única», es la que decide la urgencia: algo valioso con copia única va primero, aunque esté en un disco nuevo. Algo repetido en varios lugares puede esperar.

El inventario también descubre duplicados con nombres distintos. Dos archivos con la misma huella son idénticos aunque se llamen de otra forma, y dos con nombres iguales y huellas diferentes son versiones que hay que entender antes de borrar nada. La huella es, también aquí, una herramienta para pensar.

### Copias: la regla y su razón

Una guía práctica muy difundida propone tener al menos tres copias, en dos tipos de soporte o sistema, con una fuera del lugar principal, a menudo resumida como «3-2-1». No es una norma ni una garantía; es una manera de recordar la idea de fondo: las copias deben fallar de forma independiente. Dos carpetas en el mismo disco no son dos copias. Un disco en la misma mesa que el original comparte el robo, el incendio y la inundación.

Algunas amenazas, como un borrado accidental o un cifrado malicioso, se propagan por las copias sincronizadas. Por eso conviene que al menos una sea difícil de modificar: desconectada o con versiones que no se pueden sobrescribir durante un tiempo.

Además, una copia no comprobada es una suposición. Restaura de vez en cuando un archivo desde cada copia y ábrelo.

### Soportes: ninguno es eterno

Un disco duro mecánico puede fallar por el desgaste de sus piezas; una memoria de estado sólido o una tarjeta puede perder datos si se guarda sin alimentar durante mucho tiempo o se desgasta con el uso; un disco óptico puede degradarse según su fabricación y cómo se almacenó; una cinta requiere equipos específicos para leerla. No hace falta memorizar duraciones, que varían enormemente. Basta con dos hábitos: no confiar en un soporte como único depósito y renovar periódicamente, pasando los datos a un soporte nuevo y comprobando las huellas.

La renovación no es migración. Mover los mismos bits de un disco viejo a uno nuevo no cambia el formato. Cambiar un archivo de un formato a otro sí, y por eso se documentan como eventos distintos.

Guarda también los soportes en las condiciones que aprendiste en la clase anterior: lejos del calor, la humedad y los campos que puedan dañarlos, rotulados con lo que contienen y la fecha.

### Integridad: sumas de control

Una **suma de control** o huella es un valor calculado a partir de todo el contenido de un archivo mediante un algoritmo. Si cambia un solo carácter, la huella cambia. Guardas la huella cuando el archivo entra y la recalculas en las revisiones. Si coincide, el contenido no ha cambiado; si no, algo pasó.

![Ciclo de cuatro pasos para mantener la integridad: calcular suma de control, comparar, reparar desde una copia sana y registrar](../../../assets/diagramas/clases/30-17-2.svg)

El ciclo de la figura muestra que la verificación solo sirve si hay una copia sana desde la que reparar y si se registra lo ocurrido. Sostiene que detectar sin poder reparar es la mitad del trabajo. Deja de valer si las copias se dañaron todas antes de la primera huella: la suma compara, no adivina cómo era el original. Por eso se calcula al ingresar.

La huella no demuestra que el archivo sea el correcto, ni quién lo creó. Un archivo equivocado, guardado desde el principio, conservará una huella perfecta. Por eso se verifica el contenido en el ingreso: abrirlo, comparar con la versión publicada, anotar.

### Elegir un algoritmo y guardar las huellas

Las huellas se calculan con algoritmos como los de la familia SHA-2, disponibles en casi cualquier sistema. Para detectar corrupción accidental cualquier algoritmo moderno sirve; para resistir manipulaciones intencionadas conviene uno criptográfico vigente, no uno antiguo cuya debilidad se conoce. Anota siempre qué algoritmo usaste, porque una huella sin algoritmo no se puede comprobar.

Guarda las huellas en un archivo de texto junto a los paquetes y también en otro lugar. Si solo viven en el mismo disco que los datos, un daño puede alterar las dos cosas. El formato puede ser tan sencillo como una línea por archivo con la huella y la ruta relativa. Así, mover el paquete entero no rompe las referencias.

Hay que cuidar un detalle práctico: algunos programas modifican un archivo al abrirlo y guardarlo, por ejemplo actualizando metadatos, y la huella cambia sin que el contenido visible haya cambiado. Por eso los archivos archivados se abren en copias de trabajo y no se guardan encima del original.

### Formatos

Un buen formato de conservación suele tener especificación pública, amplio uso, pocas dependencias externas, capacidad de guardar metadatos y posibilidad de validarse. Son preferencias, no certezas.

Para texto y documentos fijos, **PDF/A**, una variante de PDF definida en la norma ISO 19005, exige que se incrusten las tipografías y limita elementos que dependen de fuera del archivo. Para libros reflowables, **EPUB** se basa en tecnologías web abiertas y conserva estructura. Para imágenes, los formatos sin pérdida como TIFF suelen usarse como originales y los comprimidos como derivados. Para datos tabulares, texto delimitado con la codificación declarada.

Conserva además el archivo de trabajo original del programa de maquetación junto con la salida estable. El primero permite corregir mientras el programa exista; la segunda muestra cómo se publicó. Guardar solo uno deja un hueco.

**Límite.** PDF/A no conserva todo: un documento con elementos interactivos o multimedia puede perderlos, y el hecho de llamarse PDF/A no garantiza que cumpla. Hay programas validadores para comprobarlo.

### Validar no es mirar

Abrir un archivo y ver que se muestra bien no comprueba que cumpla su especificación. Los visores toleran muchos fallos que un sistema futuro quizá no tolere. Un **validador** revisa la estructura contra las reglas del formato y produce un informe. Para PDF/A y para EPUB existen herramientas de validación; el nombre y la versión de la que uses deben quedar anotados en el registro, porque distintas versiones pueden informar cosas distintas.

Un informe sin errores tampoco es una garantía de calidad. Un EPUB puede ser válido y tener un orden de lectura absurdo, imágenes sin texto alternativo o capítulos en el orden equivocado. La validación comprueba la forma; la revisión humana, el contenido.

### Qué se pierde al convertir

Cada conversión puede perder algo: tipografías sustituidas, saltos de línea distintos, pérdida de capas, pérdida de la estructura de encabezados, de textos alternativos de imágenes o de metadatos. Antes de migrar, define las **propiedades significativas**, es decir, lo que debe sobrevivir: el texto, el orden de lectura, las imágenes a cierta resolución, las notas enlazadas, la accesibilidad. Después compara. Una migración sin comprobación es una apuesta.

Conserva el original aunque migres. Un conversor mejor, dentro de unos años, quizá haga un trabajo que hoy no puede.

### Migrar, emular, conservar

![Comparación de tres estrategias de preservación: migrar a formatos nuevos, emular el entorno antiguo y conservar los bits originales](../../../assets/diagramas/clases/30-17-3.svg)

La comparación separa tres estrategias que se complementan. La conclusión que sostiene es que conservar los bits es la base de todas: sin ellos no hay nada que migrar ni emular. Deja de valer si se piensa que hay que elegir una sola. Una editorial puede guardar los originales, migrar periódicamente la salida de lectura y, en casos raros, como un libro interactivo, documentar el entorno para emularlo.

### Metadatos incrustados y metadatos externos

Algunos datos viajan dentro del archivo, como el título, el autor o el idioma en las propiedades de un PDF o en el paquete de un EPUB. Otros viven fuera, en una ficha o una base de datos. Cada lugar tiene una ventaja. Lo incrustado acompaña al archivo aunque alguien lo copie suelto; lo externo se corrige sin tocar el objeto ni cambiar su huella.

Una práctica sensata es incrustar lo básico, identificación y derechos, y guardar el resto fuera, relacionado por un identificador estable. Cuida que no se contradigan. Si la ficha dice que es la segunda edición y el archivo declara la primera, alguien tendrá que averiguar cuál es cierta dentro de diez años, probablemente sin la persona que lo sabía.

### El modelo OAIS

**OAIS**, el modelo de referencia para un sistema abierto de información archivística, está publicado como ISO 14721; comprueba la edición vigente antes de citarlo. No es un programa ni una certificación de tu carpeta: es un vocabulario y un esquema de responsabilidades para organizaciones que se comprometen a conservar información para una comunidad.

Distingue tres paquetes. El **paquete de información de entrega** es lo que envía quien produce. El **paquete de información archivística** es lo que el archivo guarda, ya enriquecido con metadatos y preparado para durar. El **paquete de difusión** es lo que recibe quien consulta. No son necesariamente los mismos archivos: el depositante puede enviar un PDF con hojas sueltas y el archivo convertirlo, describirlo y entregar otra cosa.

También describe funciones: ingreso, almacenamiento archivístico, gestión de datos, administración, planificación de la preservación y acceso.

![Secuencia de cinco etapas inspiradas en OAIS: paquete de entrega, ingreso, almacenamiento, planificación de preservación y acceso](../../../assets/diagramas/clases/30-17-1.svg)

La figura reduce el modelo a un recorrido de un libro. Sostiene que la preservación empieza antes de guardar, en el ingreso, y que la planificación es una tarea permanente. Deja de valer como descripción de la norma, que es mucho más detallada y no es un simple flujo lineal.

### Comunidad designada

OAIS pide pensar en la **comunidad designada**: para quién se conserva y qué sabe ya. Una comunidad de especialistas en un formato necesita menos explicación que un público general. Para Marjal, la comunidad puede ser el equipo editorial futuro y quienes investiguen la historia local. De ahí se deduce qué hay que documentar: glosar abreviaturas internas, explicar qué es cada versión, incluir las tipografías permitidas.

### Metadatos de preservación

Para cada archivo o paquete anota: identificador, título y versión, formato y versión del formato, tamaño, huella y algoritmo, fecha de ingreso, programa que lo creó, derechos, dependencias (tipografías, enlaces) y eventos, como migraciones y verificaciones. El diccionario PREMIS, mantenido por la Biblioteca del Congreso de Estados Unidos, ofrece un modelo para este tipo de metadatos. Una hoja de cálculo disciplinada es mejor que una base de datos abandonada.

### Organizar el paquete

Un paquete razonable de un libro puede contener: archivos de salida (PDF/A del interior y la cubierta, EPUB validado), archivos de trabajo, imágenes originales, lista de tipografías y licencias, metadatos, permisos, un archivo de texto que explique qué contiene y la lista de huellas. Los nombres sin caracteres problemáticos y una estructura estable ahorran errores.

### La preservación de lo que no es un libro

Un editor conserva también bases de datos de suscriptores, sitios web de promoción, pistas de audio de un audiolibro y correos de decisiones. Cada uno tiene su problema. Una base de datos vale por sus relaciones; exportarla a una tabla plana puede perder los vínculos. Un sitio web cambia todos los días y lo que se quiere conservar quizá sea una instantánea fechada. El audio necesita guardar los originales sin compresión con pérdida y las derivadas por separado.

No tienes que resolver todo a la vez. Basta con que cada tipo de contenido tenga una línea en el plan: qué se guarda, en qué forma, quién responde y qué se pierde con esa forma. Lo que no esté en el plan se acaba perdiendo por omisión.

Para la web, además, se pueden usar servicios de archivo que capturan páginas en una fecha. Son útiles y no los controlas, así que no sustituyen una copia propia de lo esencial.

### Autenticidad

La **autenticidad** es la posibilidad de confiar en que el objeto es lo que dice ser. Se apoya en la cadena de custodia: quién lo entregó, cuándo, qué se le hizo. Cada intervención se registra. Si migras un archivo, el nuevo se relaciona con el anterior y ambos quedan documentados.

### Calendario y responsables

Define ritmos. Verificación de huellas: cada cierto tiempo, con mayor frecuencia para lo más valioso. Restauración de prueba: al menos una vez al año. Revisión de formatos y dependencias: anual, o cuando un programa anuncie fin de soporte. Cambio de soportes antes de que envejezcan. Revisión de accesos cuando alguien entra o sale. Cada tarea con nombre y registro.

### Depender de terceros

Si usas un servicio de almacenamiento o un repositorio externo, comprueba cómo salir: formato de exportación, metadatos incluidos, plazos, coste. Las condiciones cambian, así que verifica su vigencia. Un repositorio de confianza puede ser un socio; la norma ISO 16363 describe criterios para auditar la fiabilidad de repositorios digitales, útil como lista de preguntas aunque no busques certificación.

### Niveles para no querer hacerlo todo de golpe

Cuando el plan completo parece inalcanzable, conviene pensar en escalones. Un primer escalón puede ser saber qué tienes y tener dos copias en lugares distintos. El segundo añade huellas al ingreso y una tercera copia difícil de modificar. El tercero suma metadatos ordenados, validación de formatos y verificaciones programadas. El cuarto, vigilancia de obsolescencia, planes de migración probados y control de accesos con registro.

La escala de niveles de preservación digital de la National Digital Stewardship Alliance sigue esta lógica de progreso gradual y sirve como lista para identificar qué falta. No hay obligación de llegar arriba en todo: una pequeña editorial puede decidir que el nivel adecuado para sus archivos finales es más alto que para sus materiales de promoción. Lo que importa es decidirlo, escribirlo y saber qué riesgo se acepta.

### Derechos, licencias y lo que no se puede copiar

Preservar implica copiar, y copiar está regulado. Una tipografía licenciada puede prohibir que la redistribuyas o que la conserves fuera de cierto equipo; una fotografía puede tener permiso solo para una edición; un programa puede no permitir instalarlo en una máquina virtual. Las excepciones legales para la conservación varían mucho entre países y suelen estar pensadas para instituciones determinadas. Depende de la ley aplicable y de las licencias, así que no des por hecho que porque el fin es conservar, está permitido.

En la práctica, conserva lo que tienes derecho a conservar, documenta las dependencias que no puedes guardar y, cuando negocies contratos, pide expresamente permiso para conservar copias de preservación. Es mucho más fácil al firmar que diez años después.

### Cuánto cuesta y qué se puede delegar

Preservar tiene costes que no se ven en la compra del disco: tiempo de inventario, de verificación, de actualizar formatos, de atender un fallo. Estímalos antes de prometer nada. Una pequeña editorial puede hacerlo ella misma, pagar un servicio o combinar ambas cosas. Si delega, la responsabilidad no desaparece: hay que saber qué hace el proveedor, cómo lo prueba y qué ocurre si se termina el contrato.

Pregunta por tres cosas concretas al contratar. Qué comprobaciones de integridad hace y si te muestra los resultados. En cuántos lugares guarda las copias y si son independientes entre sí. Y cómo recuperas todo, con metadatos, en un formato que puedas usar. Si las respuestas son vagas, anótalo como riesgo aceptado o busca otra opción.

También puede haber vías institucionales. Algunos depósitos legales admiten archivos digitales y ciertas bibliotecas aceptan publicaciones de editoriales en sus repositorios. Las condiciones dependen de cada país e institución, así que conviene preguntar directamente y no suponer que el depósito sustituye tu propio plan: la institución conserva lo que recibe según sus fines, y quizá no los archivos de trabajo que tú necesitarías para reimprimir.

### Un incidente que enseña

Supón que alguien sobrescribe por error el archivo de cubierta de un libro con una versión a medio corregir, y que la sincronización lo replica a la nube en pocos minutos. El disco no falló, no hubo ataque y aun así dos copias quedaron mal. Lo único que salva es una versión anterior conservada o una copia que la sincronización no alcanzó, y la huella permite saber que el archivo actual no es el que se aprobó.

De este caso salen tres ajustes. Los archivos aprobados se guardan en una carpeta de solo lectura, separada de la de trabajo. El servicio de almacenamiento debe conservar versiones anteriores durante un plazo conocido, cuyo alcance hay que comprobar. Y al aprobar un libro se registra la huella de sus salidas, para poder detectar más tarde cualquier sustitución. Ninguna de las tres medidas es cara, y juntas convierten un desastre en un incidente de una tarde.

### Explicar el valor a quien decide

La preservación es un trabajo invisible hasta que falta, y eso la hace difícil de financiar. Ayuda traducirla a preguntas que interesan a quien decide: ¿podríamos reimprimir este título mañana?, ¿cuánto tardaríamos en localizar el archivo y los permisos?, ¿qué pasaría si se rompe este disco hoy? Responder con una prueba real, como restaurar un libro concreto y cronometrarlo, persuade más que cualquier exposición sobre obsolescencia.

Presenta también lo que ya está resuelto, para que la petición no parezca que todo está mal. Y pide cosas pequeñas con fecha y responsable: comprar dos soportes, reservar media jornada al trimestre, añadir una cláusula sobre copias de preservación en los contratos nuevos.

Una última recomendación práctica: revisa el plan cuando cambie algo importante, como un nuevo formato de publicación, un proveedor distinto o una función que la editorial empiece a ofrecer, como el audiolibro. El plan que describía solo libros impresos quedará corto el día que aparezcan pistas de audio, y conviene ampliarlo antes de tener que improvisar.

## Ejemplo guiado

### Caso: rescatar el título de 2015

El caso es ficticio.

**Paso 1. Reunir.** Nieves localiza el archivo de maquetación, un PDF de imprenta que envió el taller y una copia del libro impreso. Faltan dos tipografías.

**Paso 2. Comprobar.** Abre el PDF y lo compara página por página con un ejemplar. Coinciden. Calcula la huella y la anota.

**Paso 3. Decidir.** El PDF se convierte a PDF/A y se valida; el validador avisa de una fuente no incrustada. Se corrige en la conversión usando la fuente con licencia disponible y se compara de nuevo.

**Paso 4. Archivar.** Crea un paquete con PDF original, PDF/A, maquetación, imágenes, lista de dependencias y un texto explicativo: «La maquetación requiere una versión anterior del programa; las fuentes que faltan no se redistribuyen». Copia a dos lugares.

**Paso 5. Registrar.** Ficha con huella, fechas, evento de conversión y responsable.

**Antes y después.** Antes: un archivo que no abre y la esperanza de que el taller lo conserve. Después: paquete verificado, con sus límites escritos.

### Caso 1 bis: decidir qué se conserva de una edición

Antes de cerrar el paquete, Nieves discute con el equipo qué entra. La versión impresa definitiva entra sin duda. Las tres rondas de pruebas no necesitan preservación digital activa; las dos con correcciones significativas se archivan según la tabla de la clase de archivística. Las imágenes originales entran porque permitirían una reedición con mejor calidad. Las exportaciones intermedias de baja resolución se descartan, porque se pueden generar de nuevo a partir de los originales. La decisión queda escrita, y evita que dentro de unos años alguien tema borrar por no saber qué es cada cosa.

### Caso 2: una verificación que falla

Seis meses después, una huella no coincide en una de las copias. No entra en pánico: comprueba las otras dos, que coinciden con el registro; reemplaza la dañada, vuelve a calcular y anota el incidente. Revisa la salud del disco y lo sustituye. El sistema funcionó porque había varias copias independientes y una huella anterior.

### Caso 3: un proveedor anuncia el cierre

El siguiente escenario es ficticio. El servicio donde Marjal guardaba la copia remota avisa de que cerrará en noventa días. Como el plan preveía una salida, Nieves sabe qué hacer: descarga el contenido con la estructura de carpetas, compara las huellas con las registradas, anota diferencias y busca otro lugar. Descubre que la exportación no incluye los comentarios añadidos en la plataforma, que no estaban en los archivos. Aprende que todo lo importante debe vivir en los archivos o en la ficha, y no solo en la interfaz de un tercero.

Si no hubiera existido el plan, noventa días habrían parecido muchos y se habrían convertido en una semana de urgencia al final. La prueba de salida anual, con un subconjunto pequeño, habría revelado antes la pérdida de comentarios.

## Práctica

**Materiales.** Un conjunto de entre cinco y diez archivos propios, dos ubicaciones de almacenamiento y una herramienta que calcule huellas (la mayoría de sistemas operativos la tienen).

**Tiempo.** Dos a tres horas.

**Pasos.**

1. Inventaría los archivos con formato, tamaño y programa (20 minutos).
2. Define propiedades significativas de dos de ellos (20 minutos).
3. Convierte uno a un formato de conservación y compara (30 minutos).
4. Calcula huellas y guárdalas en una tabla (20 minutos).
5. Copia a otra ubicación, verifica huellas y abre un archivo restaurado (20 minutos).
6. Escribe calendario, responsables y plan de salida (30 minutos).

**Entregables.** `plan-preservacion-digital.md`, `inventario-huellas.csv` y el registro de la prueba de restauración.

## Ejercicios

**1. Cuatro condiciones.** Para un archivo tuyo, di si cumple: localizable, legible, entendible, auténtico. *Criterio:* con prueba para cada una.

**2. Copias.** Te dan «disco del ordenador, carpeta duplicada en el mismo disco, nube sincronizada». Di cuántas copias independientes hay. *Solución comentada:* como mucho dos sistemas, y la nube puede propagar borrados; falta una copia difícil de modificar.

**3. Huella.** Calcula la de un archivo, cambia una letra y vuelve a calcular. *Criterio:* explicas qué prueba y qué no.

**4. Pérdidas de conversión.** Convierte un documento con notas y tablas. *Criterio:* lista de lo que cambió y si era significativo. *Pista:* revisa orden de lectura y enlaces.

**5. Calendario.** Redacta un año de tareas. *Criterio:* cada una tiene responsable y registro.

**6. Salida.** Describe cómo recuperarías tus archivos si tu proveedor cerrara. *Criterio:* pasos, formatos, plazo y lo que hoy no sabes.

**7. Contradicción de metadatos.** El archivo declara «segunda edición» y la ficha «primera». Describe cómo averiguarías cuál es correcta y cómo lo registrarías. *Criterio:* usas al menos dos evidencias y conservas la constancia de la corrección. *Pista:* compara con el ejemplar impreso y con la fecha del archivo de imprenta.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Un solo disco | Se cree que guardar basta | Copias en lugares distintos |
| Copias que no abren | Nunca se restauraron | Prueba periódica |
| Nadie sabe qué versión es | Sin metadatos | Ficha por paquete |
| Archivo que no abre | Formato dependiente | Salida estable y originales |
| Conversión que destruye notas | No se comparó | Definir propiedades y revisar |
| Huellas solo tras el daño | No se calcularon al ingresar | Calcular en la entrada |

El más grave es tener una sola copia. El segundo, confiar en una copia que nunca se ha probado.

## Autoevaluación

**1. ¿Por qué no basta guardar?**

<details><summary>Respuesta</summary>

Porque preservar exige localizar, abrir, entender y confiar en el archivo a lo largo del tiempo.

</details>

**2. ¿Qué demuestra una huella igual?**

<details><summary>Respuesta</summary>

Que el contenido no cambió respecto del momento en que se calculó. No demuestra que ese contenido fuera el correcto.

</details>

**3. ¿Qué es la migración y su riesgo?**

<details><summary>Respuesta</summary>

Convertir a un formato vigente; puede perder rasgos, por eso se comparan propiedades significativas y se conserva el original.

</details>

**4. ¿Qué es OAIS?**

<details><summary>Respuesta</summary>

Un modelo de referencia, publicado como ISO 14721, para organizar sistemas que se comprometen a conservar información para una comunidad.

</details>

**5. ¿Cuáles son sus tres paquetes?**

<details><summary>Respuesta</summary>

De entrega, archivístico y de difusión.

</details>

**6. ¿Por qué una copia sincronizada no basta?**

<details><summary>Respuesta</summary>

Porque puede copiar un borrado o un cifrado malicioso. Se necesita una copia con versiones o desconectada.

</details>

**7. ¿Qué es la comunidad designada?**

<details><summary>Respuesta</summary>

El público para el que se conserva; determina cuánto contexto hay que documentar.

</details>

**8. ¿Qué anotas en una migración?**

<details><summary>Respuesta</summary>

Archivo de origen y destino, herramienta, fecha, responsable, comprobaciones y pérdidas detectadas.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| preservación digital | digital preservation | Mantener archivos legibles, auténticos y localizables |
| suma de control | checksum | Valor que identifica el contenido de un archivo |
| migración | migration | Conversión a un formato vigente |
| emulación | emulation | Recreación de un entorno antiguo |
| propiedades significativas | significant properties | Rasgos que deben sobrevivir |
| OAIS | Open Archival Information System | Modelo de referencia de archivo |
| paquete archivístico | archival information package | Objeto preparado para conservar |
| obsolescencia | obsolescence | Pérdida de soporte o compatibilidad |

## Evidencia y criterio de aceptación

El artefacto es `plan-preservacion-digital.md`.

- [ ] Inventario con formatos y dependencias.
- [ ] Copias en al menos dos ubicaciones independientes.
- [ ] Huellas calculadas y guardadas.
- [ ] Prueba de restauración registrada.
- [ ] Calendario de verificación y migración con responsables.
- [ ] Plan de salida de servicios externos.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Copias | Una | Varias | Independientes, probadas y con una protegida |
| Formatos | Sin criterio | Justificados | Propiedades significativas y validación |
| Continuidad | Acción única | Calendario | Calendario, responsables y registro |

## Límites

No cubre el diseño de repositorios institucionales, la auditoría formal de confianza, la preservación de software complejo, de web o de datos de investigación. Las herramientas, formatos y servicios cambian: verifica la vigencia. Los derechos sobre tipografías, imágenes y software condicionan qué puede copiarse; depende de la ley y de las licencias. Uso de IA: no subas originales a servicios sin permiso, y no confíes en una conversión automática sin comparar.

Accesibilidad: al migrar, comprueba que se mantengan la estructura y los textos alternativos. Ética: decide con honradez qué no podrás conservar y comunícalo.

### ¿Con qué frecuencia debo verificar?

No hay una cifra válida para todos. Depende del valor, del volumen y del soporte. Lo importante es fijarla y cumplirla.

### ¿El papel sigue siendo útil?

Una copia impresa puede ayudar a recuperar contenido, pero no reemplaza los archivos ni su estructura.

### ¿Me basta con guardar todo en PDF?

Depende de lo que quieras recuperar. Un PDF fija la apariencia, pero no reemplaza la estructura reflowable ni los archivos de trabajo. Guarda lo que necesitarás para las tareas que puedas prever.

### ¿Y si no puedo abrir un archivo antiguo hoy?

No lo borres. Conserva los bits, anota qué es y de dónde salió, y busca el programa o la conversión más adelante, o ayuda especializada. Perder los bits cierra cualquier posibilidad futura.

### ¿La IA puede ayudarme a preservar?

Puede ayudar a clasificar o a proponer descripciones de archivos, pero no sustituye las huellas, las copias ni la comprobación humana. No le entregues originales sin permiso y verifica cada descripción contra el archivo.

### ¿Cuántas versiones debo conservar?

Las que expliquen decisiones o permitan rehacer una salida publicada. Las exportaciones intermedias que se regeneran a partir de los originales pueden descartarse, con la decisión anotada.

### ¿Qué relación tiene esto con la accesibilidad?

Una relación directa. Los archivos estructurados, con encabezados, orden de lectura y textos alternativos, son los que más se prestan a convertirse en el futuro a formatos accesibles. Si conservas solo una imagen de cada página, quien necesite ampliar o escuchar el texto tendrá que reconstruirlo desde cero, con errores y coste. Incluir la estructura entre las propiedades significativas es, por eso, una decisión de preservación y también de acceso.

### ¿Qué hago cuando alguien del equipo se va?

Antes de su salida, transfiere archivos, contraseñas y conocimiento. Pide que te explique qué contiene cada carpeta que solo esa persona entiende, anótalo en el texto explicativo de los paquetes y comprueba que puedes abrirlos sin su cuenta. Revoca accesos cuando ya no sean necesarios y conserva el registro de quién hizo qué.

### ¿Cómo sé que mi plan sirve?

Ponlo a prueba una vez al año con un simulacro. Elige un título al azar, finge que se perdió el equipo principal y recupera desde una copia todo lo necesario para reimprimirlo: archivos, fuentes autorizadas, permisos y notas. Cronometra, anota cada obstáculo y corrige el plan. Las dificultades que aparecen suelen ser humildes, como una contraseña que solo conocía una persona o un nombre de carpeta que nadie entiende, y son precisamente las que ningún documento prevé hasta que se ensaya.

### ¿Qué hago primero si hoy no tengo nada de esto?

Haz una segunda copia de lo irreemplazable en otro lugar físico y ábrela para comprobar que funciona. Después anota qué contiene. Ese gesto cabe en una tarde y reduce el riesgo más grande, que es depender de un solo disco. Las huellas, los formatos y el calendario pueden llegar en las semanas siguientes, por orden de importancia de cada colección.

## Fuentes

- ISO 14721:2025, *Space data system practices — Reference model for an open archival information system (OAIS)*. Qué respalda: paquetes, funciones y comunidad designada (sugerida, no consultada en esta versión).
- ISO 19005, *Document management — Electronic document file format for long-term preservation (PDF/A)*. Qué respalda: la variante de PDF orientada a la conservación (sugerida, no consultada en esta versión).
- ISO 16363, *Audit and certification of trustworthy digital repositories*. Qué respalda: preguntas para juzgar la fiabilidad de un repositorio (sugerida, no consultada en esta versión).
- Biblioteca del Congreso de Estados Unidos, *PREMIS Data Dictionary for Preservation Metadata*. Qué respalda: metadatos y eventos de preservación (sugerida, no consultada en esta versión).
- National Digital Stewardship Alliance, *Levels of Digital Preservation*. Qué respalda: una escala para planificar mejoras graduales (sugerida, no consultada en esta versión).
- W3C, especificación EPUB vigente. Qué respalda: estructura de publicaciones digitales (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Enlaza con Digital publishing, EPUB y accesibilidad y con Bibliotecas digitales y repositorios, donde estas ideas se aplican a colecciones de acceso público. La descripción de dependencias y eventos prolonga Archivística básica para editoriales.

La siguiente clase, Persistencia de enlaces y URN, se ocupa de un problema hermano: cuando el archivo está a salvo pero la dirección por la que se llegaba a él ya no existe.

---

<div align="center">

**[← Clase 30.16](../../30/16/README.md) · [📘 Bloque 30](../../../partes/30-bibliotecologia-catalogacion-y-preservacion.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 30.18 →](../../30/18/README.md)**

[⏮ Bloque 29](../../../partes/29-revistas-y-publicaciones-seriadas.md) · [Bloque 31 ⏭](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
