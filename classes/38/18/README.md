<div align="center">

# 📗 Clase 38.18 — Gobernanza de datos y metadatos en la organización

**Bloque 38 · Dirección y gerencia editorial · clase 18 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 38.17](../../38/17/README.md) · [📘 Bloque 38](../../../partes/38-direccion-y-gerencia-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 38.19 →](../../38/19/README.md)**

[⏮ Bloque 37](../../../partes/37-la-editorial-como-empresa.md) · [Bloque 39 ⏭](../../../partes/39-cadena-de-suministro-distribucion-y-ventas.md)

</div>

---

**Roles que más usan esta parte:** [Editor/a de colección o serie](../../../roles/editor-coleccion.md) · [Gerente / director/a editorial](../../../roles/gerente-editorial.md) · [Jefe/a de proyectos editoriales](../../../roles/jefe-proyectos-editoriales.md) · [Showrunner y jefe/a de guionistas](../../../roles/showrunner.md)

## Antes de empezar

En el bloque de metadatos, identificadores y descubribilidad aprendiste qué describe un libro y cómo circula esa descripción. En la clase sobre transformación digital de la editorial propusiste un registro maestro para que la ficha de cada título no se escribiera cuatro veces. Ahora falta la regla organizativa: quién responde por cada dato, dónde vive la versión verdadera, quién puede verlo o cambiarlo y cómo se protege.

El caso es Puerto Aldaba, editorial inventada de unos veinte títulos al año. Todo es ficticio. La web muestra un precio, el catálogo de la distribuidora otro y el contrato menciona un tercero; una autora aparece con dos grafías; una hoja de regalías depende del ordenador de una sola persona. Inés Barahona, la gerente, quiere que no vuelva a ocurrir.

Vas a producir `politica-datos.md`: responsables, registro maestro de títulos, reglas de acceso y plan de respaldo.

El tratamiento de datos personales está regulado de forma distinta según el país. Esta clase no es asesoría legal.

## Resultados de aprendizaje

Al finalizar podrás:

1. Inventariar los datos que maneja una editorial y clasificarlos por sensibilidad.
2. Asignar a cada dato una fuente, un dueño y una regla de actualización.
3. Diseñar un registro maestro de títulos con identificadores y campos bien definidos.
4. Definir reglas de calidad de datos y cómo se corrigen.
5. Establecer accesos por función y su revisión.
6. Planificar respaldo y restauración, y comprobarlos.
7. Reconocer cuándo una cuestión de datos requiere asesoría.

## Por qué importa

Los datos son parte del activo de la casa: saber qué contratos existen, cuándo vencen, qué se vendió, qué derechos están libres y cómo describir cada obra vale tanto como el fondo mismo. Cuando se dispersan, la editorial toma decisiones sobre cifras que no coinciden, paga liquidaciones con errores o no encuentra un permiso cuando se lo piden.

El problema no se resuelve comprando una base de datos. Se resuelve acordando quién es responsable de cada cosa. Sin ese acuerdo, la mejor herramienta se llena de registros duplicados y campos a medias.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Inventario | Lista de datos y dónde viven | No se gobierna lo que no se conoce |
| Dueño | Persona que responde por un dato | Alguien decide y corrige |
| Fuente única | Un lugar autoritativo | Evita versiones contradictorias |
| Calidad | Reglas de validez y corrección | Las decisiones dependen de ella |
| Acceso | Permisos por función | Protege personas y negocio |
| Respaldo | Copias probadas | Permite recuperarse |

## La idea, paso a paso

### Qué significa gobernar datos

Gobernar datos es acordar reglas sobre quién decide, quién escribe, quién puede leer, cómo se corrige y cuánto se conserva. No es un departamento ni un programa. En una editorial pequeña puede ser una página y tres reuniones al año, siempre que las reglas existan y se usen.

Distingue gobierno de administración. Administrar es hacer las tareas diarias: cargar, copiar, respaldar. Gobernar es decidir las reglas y comprobar que se cumplen. La gerencia no necesita cargar fichas, pero sí asegurar que alguien responde por ellas.

### Inventariar los datos

Haz una tabla con: nombre del conjunto de datos, ejemplos, dónde está hoy, quién lo escribe, quién lo usa, sensibilidad y qué pasa si se pierde o se equivoca. Los conjuntos habituales son: títulos y metadatos; autores y colaboradores, con datos personales; contratos y derechos; ventas y devoluciones; liquidaciones y pagos; costos y presupuesto; proveedores; clientes de la tienda y suscriptores; archivos de producción; claves y accesos.

No persigas el inventario perfecto. Empieza por lo que más daño causa si falla. En Puerto Aldaba, contratos, liquidaciones y ficha de títulos.

El inventario suele descubrir copias olvidadas: listas de correo en un ordenador personal, una hoja de regalías antigua, un archivo de manuscritos en un correo de alguien que ya se fue.

### Dueños y custodios

Para cada conjunto nombra un **dueño**: la persona que decide qué significa cada campo, qué valores son válidos y cuándo se cambia. Puede haber un **custodio** que lo mantiene técnicamente. El dueño no escribe necesariamente todos los datos; responde por que sean correctos.

Ejemplo ficticio: ficha de título, dueña la coordinación editorial; precio, decide comercial y registra en la ficha; identificadores, producción; contratos, administración con revisión de gerencia; ventas, finanzas a partir de los informes de distribuidores.

Sin suplente, el dueño se vuelve un punto único de falla. Cada rol crítico necesita otra persona que sepa hacerlo.

### La fuente única de verdad

![Comparación entre tener el mismo dato copiado en varios lugares y tener un registro maestro del que los demás leen](../../../assets/diagramas/clases/38-18-3.svg)

La comparación muestra que con copias sueltas las diferencias aparecen cuando ya causaron daño. La conclusión es que escribir una vez y leer muchas reduce las contradicciones. La figura deja de valer si el registro maestro recibe datos erróneos: entonces reparte el error a todas partes con gran eficiencia, y por eso necesita validación.

La fuente única no obliga a un solo programa. Puede haber un sistema de contabilidad como fuente de cifras de dinero y una ficha como fuente de datos bibliográficos. Lo importante es que para cada dato esté escrito cuál manda. Cuando un sistema externo no acepta recibir datos, programa una comparación periódica y anota quién corrige.

### El registro maestro de títulos

El registro maestro es la ficha de cada obra con los campos que usan las demás áreas. Campos habituales: identificador interno; ISBN por formato y edición; título y subtítulo; autores y roles, con grafías autorizadas; colección; formato; páginas; precio por formato y mercado; fecha de publicación; estado; idioma; categorías temáticas; descripción; disponibilidad; derechos disponibles y territorios; enlace a contrato y a archivos.

El identificador interno no debe cambiar aunque cambie el título. El ISBN identifica una forma concreta de publicación según las reglas de su agencia; no reutilices uno ni uses el mismo para formatos distintos sin verificar qué exige la norma.

Define cada campo: qué significa, formato, obligatoriedad, quién lo escribe y en qué momento se congela. «Fecha de publicación» puede ser la anunciada, la real o la primera disponibilidad: elige y nombra.

### Metadatos para terceros

Distribuidores, librerías y catálogos reciben descripciones de tus libros. ONIX for Books es un estándar XML que EDItEUR describe como el formato internacional para representar y comunicar información de producto del libro; la versión 3.1 es la que la propia organización señala para nuevas implementaciones. Que tu registro sea compatible con lo que te piden evita reescribirlo para cada receptor, pero no todos aceptan lo mismo ni del mismo modo: comprueba los requisitos de cada socio.

No confundas el estándar con la calidad del dato. Un mensaje bien formado puede contener un precio equivocado. La calidad la pone tu proceso.

### Reglas de calidad

Un dato es bueno cuando sirve para el uso que se le da. Criterios útiles: completitud (no faltan los campos obligatorios), exactitud (coincide con la realidad), coherencia (no contradice otros datos), actualidad y unicidad (sin duplicados). Para cada campo importante escribe una comprobación: el precio es un número positivo en la moneda indicada; la fecha no es anterior a la firma del contrato; dos registros no comparten ISBN.

Parte de la validación puede automatizarse; otra requiere leer. La grafía de un nombre propio se compara con el contrato y se confirma con la persona.

### Corregir en el origen

Cuando aparece un error, corrígelo en la fuente y propaga. Corregir solo el lugar donde se vio deja el error vivo en otras copias y vuelve al siguiente envío. Registra la corrección: qué, cuándo, por qué y quién. Avisa a quienes recibieron el dato anterior, porque no todos se actualizan solos.

### El ciclo de vida

![Secuencia de cómo nace un dato, se valida, se guarda en la fuente única, se distribuye, se corrige y se archiva](../../../assets/diagramas/clases/38-18-1.svg)

El recorrido muestra que un dato tiene principio y fin. La conclusión es que el diseño empieza antes de la primera carga y termina con una regla de archivo. No incluye las obligaciones legales concretas sobre conservación, que dependen de la ley y del tipo de dato.

Algunos datos deben conservarse mucho tiempo, como contratos vigentes y contabilidad; otros deben eliminarse cuando dejan de ser necesarios, como datos personales de una candidatura rechazada. Define plazos con asesoría y aplícalos. Guardar todo para siempre no es prudente: aumenta el daño posible de una filtración.

### Los contratos como datos

Un contrato es un documento, pero también contiene datos que la editorial necesita consultar sin abrirlo: partes, obra, derechos cedidos, idiomas, territorios, formatos, plazo, condiciones de regalías, fechas de liquidación, opciones, obligaciones y vencimientos. Si esos datos solo viven en el texto firmado, nadie sabrá a tiempo que una cesión vence o que un derecho está libre.

Crea para cada contrato una ficha con esos campos, con enlace al documento firmado y a sus anexos. La ficha no sustituye al texto: resume, y ante discrepancia manda el contrato. Pide que dos personas cotejen la ficha cuando se crea, porque un error en el territorio o en el plazo puede llevar a vender algo que no se tiene.

Fija alertas de vencimiento con antelación suficiente para decidir, no para descubrir que ya pasó. Una alerta a seis meses permite conversar con el autor; una alerta el mismo día solo genera urgencia. Quién recibe la alerta y qué hace con ella se escribe como cualquier otra responsabilidad.

### Ventas y liquidaciones

Los informes de venta de distribuidoras y plataformas llegan con formatos, monedas, fechas de corte y categorías distintas. Si se copian a mano cada vez de forma diferente, los errores entran sin que nadie note. Define un formato interno común y una tabla de equivalencias: cómo se traduce cada columna del informe externo a tus campos.

Guarda el archivo original tal como llegó, sin editarlo. Los ajustes van en una copia o en una tabla aparte, con la razón. Así puedes volver al origen cuando alguien pregunte. Conciliar significa comparar el total de tu registro con el total del informe y explicar cada diferencia.

Las liquidaciones se calculan a partir de esos datos y del contrato. Una revisión por una segunda persona antes de enviar es barata comparada con corregir un pago. Conserva la versión enviada y la base de cálculo. Los plazos y las obligaciones de transparencia dependen del contrato y de la ley; no inventes reglas.

### Identificadores que no se confunden

Además del ISBN, una editorial maneja identificadores propios de obra, contrato, autor y proveedor. Un identificador sirve para no depender de nombres que cambian o se repiten. Dos autores pueden llamarse igual; una obra puede tener tres ediciones; un título puede cambiar antes de publicarse.

Haz que el identificador interno no signifique nada que pueda dejar de ser cierto. Un código con el año y la colección parece cómodo hasta que un título cambia de colección. Mejor un número estable y los atributos en campos. Asigna el identificador al crear el proyecto, antes de que existan archivos o contratos, y úsalo en todos.

Distingue la obra, que es el texto o la creación, de la publicación, que es cada forma en que sale: tapa blanda, tapa dura, digital, audio, traducción. Muchos errores de metadatos nacen de mezclar esos niveles.

### Grafías y autoridades de nombre

El nombre de una persona es parte de su identidad y de la descubribilidad del libro. Fija la forma autorizada, confirmada con la persona, y registra variantes solo para búsquedas. No normalices acentos, apellidos o partículas por comodidad del sistema. Si una plataforma no admite un carácter, documenta la excepción y verifica cómo se mostrará.

Haz lo mismo con colecciones y categorías: una lista controlada evita «Ensayo», «ensayo» y «Ensayos» como tres colecciones distintas. Quien pueda añadir un valor nuevo debe ser poca gente, y el pedido de un valor nuevo debe contestarse rápido para que nadie lo invente por su cuenta.

### Migrar y deduplicar

Antes de cargar datos antiguos en el registro nuevo, limpia. Busca duplicados por identificador y también por título parecido y autor. Cuando dos registros describen lo mismo, decide cuál se conserva, qué datos se toman de cada uno y deja constancia de la fusión. Nunca borres sin guardar el original.

Define qué calidad mínima exige un registro para entrar. Si un título antiguo no tiene datos completos, márcalo como incompleto con su lista de faltantes en lugar de rellenar con suposiciones. Un campo vacío honesto es mejor que uno inventado, porque el vacío se ve y la invención no.

### Medir la calidad de los datos

Lo que no se mide se deteriora. Cada trimestre toma una muestra de títulos y compara la ficha con el libro y con lo que muestran los socios. Cuenta discrepancias por campo. Si el precio y la disponibilidad concentran los errores, revisa cómo se actualizan. No persigas cero en todo; prioriza los campos que afectan ventas, pagos o derechos.

Recoge también los avisos de fuera: un librero que no encuentra el libro, un autor que ve mal su nombre. Son datos sobre tus datos. Regístralos con fecha y causa y compruébalos después de la corrección.

### Los datos cuando termina una relación

Cuando un autor, un colaborador, un proveedor o un empleado deja de trabajar con la casa, hay datos que se conservan por contrato o por ley, datos que se devuelven y datos que se eliminan. Define cada caso. Si un proveedor guardaba tu lista de clientes, pide confirmación de entrega o de eliminación según el acuerdo.

Para el equipo, la salida incluye cambiar claves compartidas, retirar accesos, transferir cuentas y entregar documentos. Hazlo como lista y no como memoria, y el mismo día. Trata con respeto a la persona: no es una sospecha, es una rutina que protege a todos.

### Cuánto gobierno es suficiente

El exceso también es un problema. Si cada cambio de un campo necesita tres aprobaciones, la gente anotará fuera del sistema. Ajusta las reglas al riesgo: cambios de descripción con un responsable, cambios de datos económicos o de derechos con revisión, cambios de datos personales con registro.

Comienza con pocas reglas, comprueba que se cumplen y añade cuando un problema lo justifique. Una política de cuatro páginas que se usa protege más que un documento de cuarenta que se archivó.

### Pactar con quienes comparten tus datos

Distribuidoras, librerías y plataformas reciben tus datos y a veces los modifican para su propio sistema. Acuerda quién puede cambiar qué y cómo se avisa. Pregunta cuánto tarda una actualización en reflejarse, porque de eso depende cuándo puedes anunciar un precio nuevo. Guarda un registro de envíos con fecha y versión para saber qué recibió cada uno.

Si un tercero muestra un dato equivocado, no basta con corregir en tu casa: solicita la corrección y compruébala. Define cuánto tiempo esperas antes de insistir y quién hace el seguimiento.

### Cómo saber si el registro se está usando

Un registro maestro puede existir y no usarse. Las señales son conocidas: alguien sigue pidiendo el precio por mensaje, aparecen hojas paralelas, los campos se completan después de publicar. No lo tomes como desobediencia; pregunta qué hace que el registro sea incómodo. A veces falta una vista rápida, a veces un campo tarda demasiado en actualizarse, a veces nadie explicó que era la fuente.

Arregla el obstáculo y retira la copia paralela con fecha. Si permites que la hoja antigua viva «para consulta», en pocas semanas volverá a ser la que manda. Conserva lo antiguo en modo de solo lectura y deja claro cuál es vigente.

### Sensibilidad y accesos

![Capas de acceso a los datos, desde la información pública hasta los datos personales y financieros restringidos](../../../assets/diagramas/clases/38-18-2.svg)

Las capas muestran que no todo lo que circula merece la misma protección. La conclusión es que el acceso se concede por necesidad de la función. La figura no dice cómo proteger técnicamente cada nivel ni reemplaza la norma aplicable.

Define roles de acceso y concede lo mínimo necesario. Quién puede leer las ventas, quién puede editar precios, quién ve las liquidaciones de un autor. Usa cuentas individuales y no compartidas, para saber quién hizo qué. Revisa los accesos cada cierto tiempo y el mismo día en que alguien deja la editorial o cambia de función.

Evita compartir datos por canales improvisados: un archivo con datos bancarios enviado por mensajería a un grupo es un riesgo innecesario.

### Privacidad desde el diseño

Recoge solo lo necesario, informa para qué, limita quién lo ve y fija cuánto tiempo se guarda. En la Unión Europea el Reglamento General de Protección de Datos fija principios y obligaciones, incluidas responsabilidades ante incidentes; otros países tienen sus propias normas. Averigua cuáles te alcanzan, especialmente si vendes en el extranjero.

Los datos de salud, menores u otras categorías delicadas merecen protección adicional. Si un libro contiene datos personales de terceros, la privacidad del contenido se trata en la revisión previa; aquí hablamos de la información que la editorial gestiona.

### Proveedores que tratan datos

Imprentas, plataformas de correo, contabilidad en la nube y distribuidores reciben datos. Pregunta qué hacen con ellos, dónde se guardan, quién accede, qué pasa si termina la relación y cómo avisan de un incidente. Pon las respuestas en el contrato cuando corresponda, con asesoría.

### Claves y accesos críticos

Guarda las claves en un gestor de contraseñas con acceso de emergencia definido. Activa la verificación en dos pasos. La cuenta de la web, el dominio, la tienda, la distribuidora y el correo principal no deben depender de una persona. Comprueba que la recuperación funciona.

No escribas claves en hojas compartidas ni en correos. Si ocurrió, cámbialas.

### Respaldo y restauración

Una regla común es tener varias copias, en soportes distintos y al menos una fuera del lugar habitual. No te fíes del nombre de la regla; comprueba qué protege. Sincronizar no es respaldar: un borrado se replica. Las copias deben conservar versiones anteriores.

Define dos preguntas por cada conjunto: cuánto dato se puede perder (un día, una semana) y cuánto tiempo se puede estar sin él. De ahí salen la frecuencia y el método. Prueba restaurar al menos una vez al año un archivo y un conjunto completo, y anota el tiempo que tomó.

### Incidentes de datos

Define qué es un incidente, quién lo recibe, qué se hace primero (contener, preservar pruebas, evaluar), a quién se avisa y en qué plazo según la ley. Practica un escenario: un correo con datos enviado al destinatario equivocado. No esperes a que ocurra para descubrir que nadie sabe a quién llamar.

### Datos en los archivos de producción

Los archivos del libro también llevan datos: nombres de autor en propiedades del documento, comentarios internos en un PDF, capas ocultas con textos descartados, información de ubicación en fotografías. Enviar un archivo a imprenta o publicar uno digital sin limpiar puede revelar lo que no querías. Incluye en la puerta final una revisión de propiedades, comentarios y metadatos incrustados.

Define además qué versión de cada archivo se conserva como definitiva y dónde. El archivo que se imprimió es parte del registro de la obra: servirá para reimprimir, para resolver una disputa y para saber qué texto llegó al lector. Guárdalo con nombre claro, fecha y la referencia de la puerta que lo aprobó, y protégelo contra cambios.

### Quién decide cuando dos áreas discrepan

Habrá choques: comercial quiere cambiar el título corto para que quepa en una plataforma y edición defiende el subtítulo; finanzas pide categorías que producción no usa. Sin regla, gana quien insiste. La política debe decir quién decide cada tipo de campo y cuál es el camino cuando no hay acuerdo, normalmente la gerencia con los argumentos por escrito.

Registra la decisión con su razón. La próxima vez que alguien proponga el cambio, habrá una respuesta disponible y un momento claro para revisarla.

### Formar en el uso de los datos

Las reglas funcionan cuando quien escribe un dato entiende para qué sirve. Explica con ejemplos propios qué pasa si un campo queda mal: un libro que no aparece en una búsqueda, una liquidación equivocada, un derecho que no se puede ofrecer. Una sesión corta por función, con la ficha abierta y un caso real de la casa, enseña más que leer la política completa. Repite cuando entra alguien nuevo y cuando cambia un campo. Deja a mano una guía de una página con las definiciones que más se consultan, un ejemplo correcto de cada una y el nombre de quien resuelve las dudas; y pide que se anoten las dudas repetidas, porque señalan definiciones que aún no están claras.

Celebra las detecciones. Quien encuentra un precio erróneo antes de que llegue a la librería ha evitado un problema, y decirlo refuerza que mirar los datos forma parte del oficio editorial y no es una tarea administrativa menor.

### Derechos y datos en las alianzas

Cuando se comparte información con un socio o se plantea una venta de sello, los datos de la editorial pasan a ser material de análisis. Tenerlos ordenados permite responder rápido y con precisión qué títulos tienen qué derechos, cuáles vencen y qué contratos exigen consentimiento para cambiar de titular. Comparte solo lo necesario, con acuerdo de confidencialidad y sin datos personales que no hagan falta. Lo que se comparta se registra: qué, a quién, cuándo y con qué condiciones. La clase siguiente trata la evaluación de alianzas y muestra por qué esta disciplina se vuelve decisiva justo en ese momento.

### Introducir el gobierno sin agobiar

Empieza por el registro maestro de títulos, donde el dolor es visible. Limpia y deduplica antes de cargar. Fija dueños y una reunión trimestral de calidad de datos. Añade contratos después. Explica el porqué al equipo y ofrece apoyo; la disciplina de datos es un cambio de hábitos.

### La historia de un dato

Muchos problemas no se resuelven con el valor actual sino con la pregunta «¿cuándo cambió y por qué?». El precio que tenía un libro el día de una liquidación, la fecha que se anunció antes de un aplazamiento o el territorio que figuraba antes de una enmienda pueden ser decisivos. Si el registro solo guarda el último valor, esa memoria desaparece.

Para los campos económicos, de derechos y de fechas, guarda la historia: valor anterior, valor nuevo, fecha efectiva, quién lo cambió y motivo. No hace falta hacerlo para todo; una corrección de tilde no necesita expediente. El criterio es si alguien podría reclamar, liquidar o auditar con ese dato.

Cuida también la diferencia entre fecha del cambio y fecha de vigencia. Un precio puede decidirse en marzo y regir desde mayo. Mezclarlas lleva a publicar el precio antes de tiempo o a liquidar con el equivocado.

### Exportar para no quedar cautivo

Un registro que solo se puede consultar dentro de un programa es un riesgo. Comprueba periódicamente que puedes sacar todos los datos, con sus relaciones y adjuntos, en un formato que otro sistema pueda leer. Guarda una exportación junto a los respaldos. No basta con que el proveedor afirme que es posible: hazlo y ábrelo.

Documenta el significado de cada columna de la exportación. Dentro de unos años nadie recordará qué quiere decir una abreviatura, y sin esa explicación la copia vale mucho menos de lo que parece.

### La conversación sobre quién puede ver qué

Fijar accesos a veces incomoda, porque suena a desconfianza. Explícalo como protección de las personas y del equipo: si alguien no tiene un dato, tampoco puede ser culpado de su filtración ni verse obligado a responder por él. Cuenta el criterio con franqueza y revisa las excepciones que el trabajo diario pida.

Un ejemplo ficticio: comercial pedía ver las liquidaciones para responder a autores. Se le dio acceso al estado de cada liquidación y a la fecha de envío, no a los montos ni a las cuentas bancarias. La necesidad real era informar, y bastaba con eso.

### Datos de lectores y clientes

La tienda y el boletín acumulan correos, direcciones y compras. Pide solo lo que necesitas para cumplir el servicio y explica para qué. No uses esos datos para fines distintos sin base legal; revisa las reglas de consentimiento para comunicaciones comerciales según el país. Permite darse de baja con facilidad y cumple la baja.

Separa esta información de la producción editorial. Quien maqueta no necesita ver direcciones de compradores. Y si la tienda usa un proveedor externo, revisa qué almacena y bajo qué condiciones.

### Una revisión anual de la política

Una vez al año, contesta: ¿siguen los dueños en sus puestos?, ¿hay conjuntos de datos nuevos?, ¿algún acceso quedó abierto?, ¿se probó la restauración?, ¿hubo incidentes y qué cambiaron? Anota las respuestas y las acciones con fecha. Esta revisión corta mantiene viva la política y la conecta con el plan de continuidad.

Presenta a la dirección un resumen de una página: riesgos abiertos, decisiones que se necesitan y recursos. El directorio no necesita los detalles técnicos, pero sí saber que las claves dependen de una persona o que la copia nunca se restauró.

### Por dónde empezar mañana

Si todo parece demasiado, elige tres acciones pequeñas y reales: nombrar un dueño para la ficha de títulos, escribir las cinco definiciones de los campos que más se discuten y restaurar un archivo desde una copia. Con esas tres habrás descubierto casi todos los problemas que vienen después y tendrás argumentos concretos para pedir tiempo y recursos. El gobierno de datos empieza por un primer compromiso que se cumple.

### Informes a partir de datos fiables

Los tableros dependen de la fuente. Antes de publicar un indicador, concilia con contabilidad y anota el corte. Una cifra cuyo origen nadie puede explicar no debería llevar al directorio a decidir.

## Ejemplo guiado

### Caso 1: tres precios

Ficticio. Inés rastrea el precio de un ensayo. El contrato cita el precio inicial propuesto; la web muestra el precio anterior a un ajuste; la distribuidora tiene el vigente. Decide que el precio vigente vive en la ficha maestra y lo define como «precio de venta al público por formato y mercado, con fecha de vigencia». El contrato no se corrige, porque recoge un acuerdo histórico, pero se anota que sus cláusulas económicas se leen junto a la historia de precios.

Carga las tres cifras con fechas, corrige la web desde la ficha y avisa a la distribuidora de que confirme. Añade una comprobación semanal de precios entre ficha y web durante un mes. Dueña: comercial; suplente: coordinación.

### Caso 2: un campo definido

Antes (texto inventado): «Autor: nombre».

Después: «Autor: nombre tal como figura en el contrato y confirmado por la persona; si firma con seudónimo, seudónimo en el campo público y nombre legal en el campo restringido; dueño: coordinación editorial; se congela al enviar a imprenta; cambios posteriores con registro».

El segundo resuelve qué hacer con el seudónimo sin exponer a nadie.

### Caso 3: un derecho que se descubre tarde

Ficticio. Una agencia pregunta si Puerto Aldaba puede ofrecer los derechos de audio de un ensayo de hace seis años. Nadie lo sabe de memoria. La búsqueda en correos y carpetas toma tres días. El contrato dice que la cesión incluyó libro impreso y digital, y nada sobre audio. Con asesoría se concluye que no se puede ofrecer sin un acuerdo nuevo con la autora.

Inés convierte el incidente en regla: cada contrato tiene ficha con formatos, territorios, idiomas y plazo; los vigentes se cargan primero, empezando por los de autores con más obras; y una segunda persona coteja cada ficha. El costo fueron tres días y una oportunidad que quedó en suspenso; con fichas, la respuesta habría tomado minutos y sin riesgo de prometer algo que no se tenía.

## Práctica

### Taller: tu política de datos

**Materiales:** tu lista de títulos, un contrato modelo, hoja de cálculo y tu plan de respaldo actual, si existe.

**Paso 1 (30 minutos).** Inventario de datos con sensibilidad y daño posible. Entregable: `inventario-datos.md`.

**Paso 2 (30 minutos).** Asigna dueño, custodio y suplente.

**Paso 3 (45 minutos).** Construye el registro maestro con cinco títulos, definiendo cada campo. Entregable: `registro-maestro.csv`.

**Paso 4 (20 minutos).** Escribe tres comprobaciones de calidad y la regla de corrección.

**Paso 5 (25 minutos).** Define niveles de acceso y la rutina de altas y bajas.

**Paso 6 (30 minutos).** Plan de respaldo con pérdida y caída tolerables; restaura un archivo de prueba y anota el tiempo. Compila `politica-datos.md`.

Antes de cerrar la política, pide a una persona que no la escribió que responda tres preguntas solo con ella: dónde está el precio vigente, quién puede cambiarlo y cómo se recupera el archivo de un libro. Si no puede contestarlas en pocos minutos, falta una definición o un enlace.

## Ejercicios

### 1. Quién manda

Para descripción, precio y ventas, indica fuente y dueño.

**Criterio de aceptación:** una sola fuente por dato y un suplente.

### 2. Definir un campo

Define «fecha de publicación».

**Criterio de aceptación:** dos personas cargan la misma fecha con la misma regla.

**Solución comentada:** fecha de primera disponibilidad al público en la modalidad principal; se distinguen anunciada y real en dos campos.

### 3. Accesos

Asigna niveles a: sinopsis, costo de impresión, cuenta bancaria de un autor.

**Criterio de aceptación:** justificados por sensibilidad y función.

### 4. Corregir bien

Un nombre está mal en la web y en la distribuidora. Describe los pasos.

**Criterio de aceptación:** corrección en origen, propagación, aviso y comprobación.

### 5. Respaldo

Explica por qué una carpeta sincronizada no basta.

**Criterio de aceptación:** menciona borrado, versiones y prueba de restauración.

### 6. Incidente

Se envió a un proveedor una hoja con liquidaciones. Escribe las primeras acciones.

**Criterio de aceptación:** contención, preservación, evaluación, asesoría y registro.

**Pista:** la obligación de avisar depende de la ley aplicable.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Datos distintos en cada lugar | Sin fuente definida | Registro maestro y propagación |
| Nadie corrige | Sin dueño | Asignar persona y suplente |
| Campos a medias | Sin definición ni obligatoriedad | Definir y validar |
| Todos ven todo | Comodidad | Accesos por función |
| Se pierde información al irse alguien | Cuentas personales | Cuentas de la casa y documentación |
| La copia no restaura | Nunca se probó | Prueba programada |

Los dos más graves son la dependencia de cuentas personales y el respaldo sin prueba. Ambos se descubren en el peor momento y con pocas opciones.

## Autoevaluación

1. ¿Qué diferencia gobernar de administrar datos?

<details><summary>Respuesta</summary>

Gobernar es decidir reglas y responsables; administrar es ejecutar las tareas diarias.

</details>

2. ¿Puede haber varias fuentes autoritativas?

<details><summary>Respuesta</summary>

Sí para datos distintos, siempre que para cada dato esté claro cuál manda.

</details>

3. ¿Por qué corregir en el origen?

<details><summary>Respuesta</summary>

Para que el error no reaparezca en la siguiente copia.

</details>

4. ¿Qué es un dueño de dato?

<details><summary>Respuesta</summary>

Quien decide significado y validez y responde por su corrección.

</details>

5. ¿Qué aporta ONIX y qué no?

<details><summary>Respuesta</summary>

Un formato común para comunicar información de producto; no garantiza que el contenido sea correcto.

</details>

6. ¿Cómo se concede acceso?

<details><summary>Respuesta</summary>

Según lo que la función necesita, con cuentas individuales y revisión.

</details>

7. ¿Por qué no guardar todo para siempre?

<details><summary>Respuesta</summary>

Aumenta el daño de una filtración y puede incumplir normas de conservación.

</details>

8. ¿Qué dos preguntas guían el respaldo?

<details><summary>Respuesta</summary>

Cuánto dato puedes perder y cuánto tiempo puedes estar sin él.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Gobernanza de datos | data governance | Reglas sobre responsabilidad, calidad, acceso y vida de los datos |
| Dueño del dato | data owner | Persona que responde por un dato |
| Registro maestro | master record | Ficha autoritativa de cada entidad |
| Metadatos | metadata | Datos que describen una obra |
| ISBN | ISBN | Identificador de una forma de publicación del libro |
| ONIX | ONIX | Estándar XML de información de producto del libro |
| Respaldo | backup | Copia recuperable de datos |
| Acceso mínimo | least privilege | Conceder solo lo necesario |
| Incidente | incident | Suceso que afecta la seguridad o integridad de datos |

## Evidencia y criterio de aceptación

**Artefacto:** `politica-datos.md` con responsables, registro maestro, reglas de acceso y plan de respaldo.

Lista de verificación:

- Hay inventario con sensibilidad.
- Cada conjunto tiene dueño y suplente.
- El registro define cada campo.
- Existen comprobaciones y regla de corrección.
- Los accesos son por función y se revisan.
- Hay respaldo con restauración probada.
- Se declara qué requiere asesoría.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Inventario | Parcial sin sensibilidad | Conjuntos críticos | Incluye copias y terceros |
| Registro | Lista de títulos | Campos definidos | Validación y propagación |
| Acceso | Compartido | Por función | Altas, bajas y revisión |
| Continuidad | Copia sin probar | Respaldo definido | Restauración probada con tiempos |

## Límites

La clase no diseña infraestructura ni sustituye a especialistas en seguridad. Las obligaciones de privacidad, conservación y notificación dependen de la ley aplicable y requieren asesoría. Las especificaciones de metadatos y de identificadores cambian; verifica la vigencia en sus organismos y lo que exige cada socio.

La IA puede sugerir limpiezas o categorías, pero sus propuestas se revisan y no debe recibir datos personales ni contratos sin autorización. Ética: los datos de personas son préstamos de confianza. Accesibilidad: la política debe ser legible y usable por todos. Derechos: el registro no sustituye los contratos.

### Preguntas frecuentes

**¿Basta una hoja de cálculo?** Para pocos títulos y disciplina, puede; revisa cuando se vuelva un cuello de botella.

**¿Quién ve las liquidaciones?** Solo quienes las preparan, aprueban o la persona autora, según acuerdos.

**¿Qué hago con datos antiguos desordenados?** Prioriza los vigentes, archiva el resto y limpia por partes.

## Fuentes

- EDItEUR, *ONIX for Books, Release 3.1*. Respalda la descripción de ONIX como estándar XML de información de producto y su versión recomendada. (oficial, consultada el 2026-12-26)
- International ISBN Agency, *ISBN Users' Manual*. Respalda las reglas de asignación de identificadores por formato y edición. (sugerida, no consultada en esta versión)
- Unión Europea, *Reglamento (UE) 2016/679*. Respalda principios de tratamiento de datos personales en ese marco. (sugerida, no consultada en esta versión)
- DAMA International, *DAMA-DMBOK: Data Management Body of Knowledge*. Respalda los conceptos de gobierno, dueños y calidad de datos. (sugerida, no consultada en esta versión)
- Organización Internacional de Normalización, *ISO/IEC 27001*. Respalda el marco de gestión de seguridad de la información. (sugerida, no consultada en esta versión)

## Conexiones y siguiente paso

Se apoya en Metadatos, identificadores y descubribilidad, en Transformación digital de la editorial y en Política de calidad editorial y procesos. Alimenta Sucesión, continuidad y gestión del conocimiento.

Con los datos ordenados, la editorial puede evaluar con honestidad una alianza o una compra. En Alianzas, coediciones y fusiones aprenderás a comparar catálogos, culturas y cifras antes de unirse a otra casa.

---

<div align="center">

**[← Clase 38.17](../../38/17/README.md) · [📘 Bloque 38](../../../partes/38-direccion-y-gerencia-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 38.19 →](../../38/19/README.md)**

[⏮ Bloque 37](../../../partes/37-la-editorial-como-empresa.md) · [Bloque 39 ⏭](../../../partes/39-cadena-de-suministro-distribucion-y-ventas.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
