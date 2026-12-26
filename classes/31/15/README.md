<div align="center">

# 📗 Clase 31.15 — Traducción asistida (TAO) y memorias de traducción

**Bloque 31 · Localización, traducción e internacionalización · clase 15 de 20**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 31.14](../../31/14/README.md) · [📘 Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 31.16 →](../../31/16/README.md)**

[⏮ Bloque 30](../../../partes/30-bibliotecologia-catalogacion-y-preservacion.md) · [Bloque 32 ⏭](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md)

</div>

---

**Roles que más usan esta parte:** [Traductor/a literario](../../../roles/traductor-literario.md) · [Gerente de derechos y licencias](../../../roles/gerente-derechos-licencias.md) · [Asesor/a de propiedad intelectual](../../../roles/asesor-propiedad-intelectual.md)

## Antes de empezar

De Traducir no ficción y textos técnicos traes el glosario terminológico con fuentes y la idea de que la exactitud y la coherencia mandan cuando el lector va a actuar con el texto. De Revisión de traducción y cotejo traes la distinción entre error, preferencia y falta de coherencia. De Tipografía multilingüe y codificación Unicode, la conciencia de que un archivo puede corromper caracteres sin avisar. En esta clase aprendes a usar las herramientas que guardan y reutilizan traducciones, sin dejarte llevar por ellas.

El caso conductor es el de Nuria Beltrán, personaje inventado. Nuria traduce un manual de jardinería comunitaria que se actualiza cada año. La edición anterior la tradujo otra persona, y ella la tiene en un PDF. La nueva edición repite un sesenta por ciento de las frases, o eso parece a simple vista. Nuria empieza copiando y pegando desde el PDF. Al tercer capítulo descubre que «mulch» aparece como «mantillo», «acolchado» y «cobertura»; que una frase copiada contiene un número que la nueva edición cambió; y que no sabe cuánto trabajo le queda.

Las herramientas de **traducción asistida**, o TAO, existen para situaciones así. Vas a producir tres archivos: `memoria.tmx` o su equivalente en hoja de cálculo, `glosario.csv` e `informe-repeticiones.md`, construidos a partir de un texto de unas dos mil palabras.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar cómo se segmenta un texto y cómo una memoria de traducción propone coincidencias.
2. Distinguir memoria de traducción, glosario y traducción automática.
3. Construir una memoria y un glosario a partir de un texto y analizar sus repeticiones.
4. Decidir cuándo aceptar, adaptar o descartar una coincidencia.
5. Mantener una memoria limpia, con criterios de depuración y de confidencialidad.
6. Explicar formatos de intercambio y qué se pierde al pasar de una herramienta a otra.

## Por qué importa

La coherencia es difícil de sostener con la memoria humana. En un texto de cien mil palabras, o en una serie que se actualiza, una decisión tomada en el primer capítulo se olvida. La herramienta recuerda. También ayuda a estimar: cuántas frases son nuevas, cuántas se repiten, cuántas se parecen. Pero la misma virtud puede convertirse en un defecto: si guardas un error, lo propondrá una y otra vez, con la autoridad de lo ya aprobado.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Segmentación | Divide el texto en unidades comparables | Define qué se puede reutilizar |
| Coincidencias | Puntúa el parecido con lo guardado | Ahorra trabajo y obliga a revisar |
| Glosario | Impone términos aprobados | Coherencia entre capítulos y personas |
| Intercambio | Formatos comunes entre herramientas | Evita quedar atado a un programa |
| Confidencialidad | La memoria contiene el texto | Contratos y datos en riesgo |

## La idea, paso a paso

### Qué hace una herramienta TAO

Una herramienta de traducción asistida es un entorno donde traduces con ayudas. Importa el documento, lo divide en unidades, te muestra cada una junto a un espacio para la traducción y guarda lo que escribes. Cuando aparece una unidad igual o parecida a algo que ya tradujiste, la sugiere. Además, puede resaltar términos del glosario y avisar de cifras que no coinciden, etiquetas perdidas o frases sin traducir.

Es importante el orden de las palabras: es la persona quien traduce; la herramienta asiste. No es lo mismo que la **traducción automática**, que genera una propuesta nueva mediante un modelo, aunque muchas herramientas permiten conectar un motor de traducción automática y eso borra la frontera en la pantalla. Más adelante volveremos a esa mezcla.

![Comparación en tres columnas entre memoria de traducción, glosario terminológico y traducción automática, según qué guardan o producen](../../../assets/diagramas/clases/31-15-2.svg)

Las tres columnas importan porque responden a preguntas distintas. La memoria pregunta «¿esto ya se dijo?»; el glosario, «¿cómo se llama aquí esta cosa?»; la traducción automática, «¿cómo podría decirse?». Solo las dos primeras nacen de decisiones humanas. La figura simplifica: una memoria puede contener segmentos que alguien aceptó de un motor sin revisarlos, y entonces su origen es mixto.

### Preparar el archivo antes de importarlo

La calidad de lo que sale depende de lo que entra. Un documento que fue convertido desde un PDF suele traer saltos de línea en mitad de las frases, guiones de fin de renglón convertidos en guiones reales y cabeceras repetidas intercaladas en el texto. Si lo importas así, el programa creará segmentos rotos que no coincidirán con nada y que ensuciarán la memoria.

Antes de importar, pide el archivo de origen en el formato en que se editó: el del procesador de textos o el de la maqueta. Si solo tienes un PDF, convierte, limpia y compara página por página antes de traducir. Une las frases partidas, elimina los saltos innecesarios, marca los títulos como títulos y las listas como listas, y confirma que las notas al pie no se hayan mezclado con el cuerpo. Es trabajo aburrido y ahorra horas después.

Las marcas de formato, llamadas a menudo etiquetas, también viajan. Una palabra en cursiva o un enlace aparecen como señales dentro del segmento que debes colocar en la traducción. Si las borras, se pierde el formato; si las pones mal, el archivo puede no abrirse. Revisa la exportación abriendo el documento final, no solo la pantalla de traducción.

### La segmentación

El programa no trabaja con ideas sino con **segmentos**, casi siempre frases delimitadas por puntuación, títulos, celdas de tabla o elementos de lista. Las reglas de segmentación dicen dónde cortar. Parece trivial y no lo es: un punto después de una abreviatura como «aprox.» puede partir una frase en dos; una lista mal marcada puede unir elementos.

La segmentación decide qué se reutiliza. Si una frase cambió una sola palabra, la herramienta aún la reconocerá como parecida; si la edición anterior la segmentó distinto, no la encontrará. Por eso, si vas a alinear una traducción antigua con su original para alimentar una memoria, el primer paso es revisar la segmentación.

La segmentación también condiciona la traducción. Traducir frase por frase invita a perder la conexión entre ellas: un pronombre que apunta a la frase anterior, una elipsis, una progresión. Lee el párrafo entero antes de traducir sus segmentos, y relee al final sin segmentos a la vista.

### Coincidencias: exactas, difusas y de contexto

Cuando aparece un segmento, la herramienta lo compara con los guardados y calcula un porcentaje de parecido. Los nombres varían entre programas, pero la lógica es común: una coincidencia **exacta** tiene el mismo texto; una **difusa** se parece en parte; algunas herramientas distinguen la coincidencia **de contexto**, cuando además coinciden los segmentos vecinos o el identificador del texto.

El porcentaje no mide calidad ni riesgo. Mide similitud superficial. «Riegue la planta cada día» y «No riegue la planta cada día» comparten casi todo el texto y significan lo contrario. «La junta directiva aprobó el plan» en un contrato de una asociación y «la junta del grifo» en un manual de fontanería comparten una palabra que no significa lo mismo.

![Cuatro cuadrantes que cruzan coincidencia alta o baja con contexto igual o distinto, para saber cuánto revisar la sugerencia](../../../assets/diagramas/clases/31-15-3.svg)

La matriz resume la actitud. La combinación más peligrosa es la de alta coincidencia y contexto distinto: la sugerencia parece tan buena que no se lee. La regla práctica es leer el original completo del segmento y sus vecinos antes de mirar la sugerencia, o al menos antes de confirmarla.

Contraejemplo: aceptar en bloque todas las coincidencias exactas sin abrirlas. Es rápido y propaga errores anteriores, cifras cambiadas y términos descartados.

### Cómo leer una sugerencia

Conviene un pequeño protocolo para que la sugerencia no mande. Primero, lee el segmento original como si no hubiera propuesta, y decide qué dice. Segundo, lee la propuesta y busca las diferencias entre el original nuevo y el que la generó; muchas herramientas las marcan con colores. Tercero, comprueba lo que más cambia de sentido: negaciones, cifras, unidades, nombres, modos verbales como «puede» o «debe», y conectores como «salvo» o «a menos que». Cuarto, adapta la frase al párrafo en que está, porque la coincidencia nació en otro lugar. Solo entonces confirma.

El modo verbal merece una nota. En instrucciones y normas, «debe», «puede» y «conviene» crean obligaciones distintas. Una sugerencia que dice «puede» donde el original nuevo ahora dice «debe» es un error pequeño en apariencia y grande en consecuencias, y la puntuación de parecido lo tratará como una diferencia mínima. Cuanto mayor sea la coincidencia, menos atención tenderás a prestar; por eso el protocolo importa justamente en las más altas.

### Penalizaciones y prioridades

Muchas herramientas permiten **penalizar** coincidencias de ciertas fuentes: una memoria antigua, una de otro cliente, una importada de un documento alineado sin revisar. Penalizar reduce su porcentaje para que te obligue a revisarlas. Puedes usar varias memorias a la vez, con prioridades: la del proyecto primero, la del cliente después, y las de referencia al final.

La prioridad es una decisión editorial: ¿vale más la traducción de la edición anterior o el criterio nuevo del glosario? Si el glosario cambió, la memoria antigua está desactualizada. Declara la jerarquía antes de empezar.

### Variables, números y textos que no se traducen

Muchos manuales contienen códigos de pieza, nombres de producto, medidas y marcadores que el programa del cliente sustituye más tarde, como el nombre del usuario en una frase. No se traducen y conviene protegerlos: algunas herramientas permiten bloquearlos; en una hoja, márcalos con un color o una columna.

Los números, en cambio, sí cambian de forma entre idiomas aunque el valor no cambie: el separador decimal, el de millares, el orden de la fecha y la posición del símbolo de unidad dependen de la convención de llegada. La herramienta puede colocar una coincidencia correcta con la convención equivocada. Ajusta el formato según la variedad del público y comprueba cada unidad. Si una medida se convierte, por ejemplo de galones a litros, esa decisión de localización se documenta y se calcula dos veces; la memoria no sabe aritmética.

### El glosario en la herramienta

El glosario integrado, llamado a veces base terminológica, no es una simple lista de equivalencias. Puede incluir definición, contexto, fuente, estado (propuesto, aprobado, rechazado), género gramatical y términos prohibidos. La herramienta resalta los términos en el segmento original y propone la forma aprobada.

El estado de cada término evita discusiones repetidas. Si «mulch» queda como «mantillo» aprobado y «cobertura» como rechazado con la razón, cualquiera sabe qué hacer. No conviertas en términos palabras generales: un glosario de quinientas entradas triviales hace ruido y se ignora.

Las herramientas suelen emparejar por forma, así que plurales y conjugaciones pueden escaparse. Revisa también los casos que no resaltó.

### Trabajar en equipo

Cuando dos o más personas traducen el mismo proyecto, la memoria compartida es a la vez una ventaja y un riesgo. Ventaja, porque las decisiones de una llegan a la otra en el momento. Riesgo, porque un error recién confirmado se propaga antes de que alguien lo revise.

Define roles: quién puede aprobar términos, quién puede editar la memoria, quién revisa. Reparte por capítulos con sentido y no por segmentos sueltos, para que cada persona pueda leer en contexto. Fija una reunión corta o un canal donde se plantean dudas y se anota la resolución en el glosario, no en un mensaje que se perderá. Y antes de entregar, haz una lectura completa de una sola persona que busque las junturas: cambios de tratamiento, de tiempo verbal o de término entre partes de distintas manos.

Los estados de cada segmento, como borrador, confirmado o revisado, existen para esto. Úsalos con un significado acordado. Si «confirmado» quiere decir cosas distintas para cada persona, la columna no sirve.

### Control de calidad automático

Al terminar, casi todas las herramientas pasan verificaciones: segmentos vacíos, números que difieren, etiquetas o marcas de formato perdidas, términos del glosario no usados, espacios dobles, puntuación final distinta. Son útiles porque encuentran lo que el ojo cansado no ve. No detectan sentido invertido, registro inadecuado ni una frase fluida y falsa.

Cada aviso se decide: algunos son falsos positivos, como un número escrito con palabras en el idioma de llegada. No los borres en masa; anota el motivo de los que ignores.

### El flujo completo de un encargo

Junta las piezas en un orden. Primero recibes el encargo y los archivos de origen, y preguntas por la memoria y el glosario existentes. Segundo, haces el análisis y confirmas plazo y alcance. Tercero, preparas el glosario con los términos críticos y los acuerdas antes de traducir, no después. Cuarto, traduces segmento a segmento leyendo párrafos completos. Quinto, pasas el control automático y decides cada aviso. Sexto, lees el texto exportado, sin la herramienta, como lo leerá su destinatario. Séptimo, incorporas la revisión y la devuelves a la memoria. Octavo, entregas y archivas con fecha, versión y notas.

El sexto paso es el que más se salta y el que más errores atrapa. Dentro de la herramienta, cada segmento es una casilla; en el documento, es una frase entre otras, junto a una imagen, en una tabla o en un título que se corta. Aparecen pronombres sin referente, repeticiones y textos que no caben. Un título que en inglés ocupaba una línea puede ocupar dos en español y empujar la página.

También conviene calcular la expansión. Un texto traducido puede ser más largo o más corto que el original según el par de idiomas y el género. No des por hecho un porcentaje: mide tu propia muestra y avisa a quien maqueta si el volumen cambia de forma notable.

### Qué hace la herramienta con las frases muy cortas

Los segmentos de una o dos palabras, como títulos de columnas, botones o rótulos de una tabla, merecen un cuidado aparte. «Open» puede ser verbo o adjetivo, y «Spring» puede ser primavera, resorte o manantial. Una coincidencia exacta de una palabra no garantiza nada, porque la herramienta no sabe en qué sentido se usó. Muchas permiten guardar contexto junto a la entrada, como el identificador del texto o una nota; aprovéchalo. Si tu herramienta no lo permite, anota el contexto en el comentario y ten presente que esa entrada corta es poco reutilizable.

Con los rótulos, además, la longitud importa. Una traducción correcta que no cabe en la celda o en el botón falla igual. Cuando conozcas el límite de caracteres, anótalo en el segmento y respétalo, con abreviaturas solo si el público las reconoce y están acordadas.

### Formatos de intercambio

Las herramientas guardan memorias en formatos propios y permiten exportar a formatos comunes. **TMX** se usa para intercambiar memorias de traducción, y **XLIFF** para transportar contenido localizable y sus traducciones entre herramientas; la versión 2.1 de XLIFF es un estándar de OASIS. Los glosarios suelen exportarse a hojas de cálculo o formatos terminológicos.

Exportar no garantiza que todo sobreviva: pueden perderse estados, notas, contexto o marcas de formato, y distintas herramientas interpretan de forma distinta algunos elementos. Haz una prueba de ida y vuelta antes de depender de ella. Y comprueba la codificación: un archivo con tildes rotas contamina la memoria entera.

### Cuando el cliente entrega su propia memoria

A veces el encargo llega con una memoria y un glosario ajenos y la instrucción de respetarlos. Revísalos antes de aceptar el plazo. Abre una muestra, busca contradicciones, comprueba la variedad de español y la fecha de las entradas. Si encuentras errores, no los corrijas en silencio ni los reproduzcas por obediencia: envía una lista breve con ejemplos, propón la corrección y pregunta quién decide. Deja escrito qué se acordó. El cliente es dueño de sus preferencias, pero tiene derecho a saber que una entrada guardada dice algo distinto de su original, porque después el error llevará su nombre.

### Alinear traducciones antiguas

**Alinear** es emparejar un original con su traducción existente para crear una memoria. Sirve cuando no hay memoria previa, como en el caso de Nuria. La alineación automática falla donde quien tradujo unió o separó frases, omitió o añadió texto. Revisa las parejas antes de cargarlas y penaliza el resultado. También confirma que tienes derecho a usar esa traducción anterior: su autora o la editorial pueden tener derechos sobre ella. Depende del contrato y de la ley aplicable; no es asesoría legal.

### El análisis de repeticiones

Antes de empezar, la herramienta puede producir un **análisis**: cuántos segmentos se repiten dentro del texto, cuántos coinciden con la memoria en distintos rangos de parecido y cuántos son nuevos. Sirve para planificar y para acordar tarifas cuando la práctica profesional distingue rangos, algo que se negocia y varía.

Lee el análisis con cuidado. «Repetido» puede querer decir una frase de tres palabras en una tabla; «nuevo» puede incluir nombres propios sin dificultad. Las cifras dan volumen, no esfuerzo. Un párrafo nuevo sobre un tema delicado puede costar más que diez segmentos repetidos.

### Medir tu propio ritmo

Para planificar con honestidad necesitas un dato que ninguna herramienta te da: cuánto tardas tú. Elige veinte segmentos representativos, unos nuevos, otros parecidos y otros exactos, y cronometra cada grupo por separado, incluyendo la lectura del contexto, la consulta de términos y la confirmación. No midas solo el tecleo. Repite la medición en un momento distinto del día, porque el primer rato de trabajo y el final de una jornada larga rinden de forma diferente.

Con esos tiempos puedes multiplicar por los volúmenes del análisis y obtener una estimación que puedes defender. Añade aparte la revisión, las consultas al cliente, la limpieza del archivo y el control final del documento exportado, que no aparecen en ningún recuento de segmentos. Si el texto incluye un tema que no conoces, reserva tiempo de investigación. Y escribe los supuestos junto a la cifra, para que puedas revisarla cuando el proyecto real los contradiga.

### Mantener la memoria

Una memoria no se archiva y ya está. Cada proyecto debería cerrarse actualizándola con las correcciones de la revisión; si las correcciones se hicieron en un PDF y nadie las devolvió, la memoria sigue guardando el error. Fecha las entradas, registra quién y para qué cliente, elimina duplicados contradictorios y separa memorias por cliente, dominio o variedad.

Una memoria mezclada de español de España y de México propondrá «ordenador» donde quieres «computadora». Sepáralas o etiquétalas.

### Confidencialidad y propiedad

La memoria contiene el texto del cliente y tu trabajo. Revisa qué dice el contrato sobre quién la posee y si puedes reutilizarla en otros encargos. No subas material inédito a un servicio en línea sin leer sus condiciones ni sin permiso. Elimina datos personales que no necesitas.

![Ciclo de cinco pasos: segmentar el texto, buscar coincidencias, decidir la traducción, confirmar y guardar, y mantener la memoria](../../../assets/diagramas/clases/31-15-1.svg)

El ciclo muestra que la memoria mejora solo si cierra: lo confirmado vuelve a la base y el mantenimiento la limpia. Sin el último paso, el ciclo acumula errores en lugar de acumular acierto. La figura no muestra la revisión por otra persona, que idealmente ocurre antes de dar por buena la memoria.

### Lo que la memoria no puede decidir por ti

Una memoria conserva soluciones, no razones. Ante una frase guardada como «Consulte a una persona especialista», no sabrás si se eligió por el público, por una preferencia del cliente o por prisa. Guarda las razones importantes en el glosario o en una nota de decisiones, porque sin ellas la próxima persona no sabrá si puede cambiar algo.

Tampoco decide cuándo una frase antigua debe cambiar aunque el original no lo haga. La lengua evoluciona, las recomendaciones de una materia se actualizan y el criterio de inclusión de una organización puede cambiar. Si el texto de origen sigue igual y tu criterio no, corrige la memoria y deja constancia de la fecha y del motivo. Una coincidencia exacta no es una garantía de que el texto siga siendo bueno.

### Cuándo no usarla

En una novela, la coincidencia exacta es rara y la frase suelta invita a perder el ritmo. Las herramientas pueden ayudar con nombres y términos, pero no son obligatorias; muchas personas traducen literatura fuera de ellas y usan una ficha de coherencia. La elección depende del texto, del encargo y de tu forma de trabajar.

## Ejemplo guiado

### Caso 1: tres segmentos del manual

Texto ficticio. La memoria de la edición anterior, alineada y revisada, contiene el par: «Add a layer of mulch around the plants.» / «Añada una capa de mantillo alrededor de las plantas.»

Segmento nuevo 1: «Add a layer of mulch around the plants.» Coincidencia exacta. Nuria lee el párrafo, ve que habla del mismo tema, comprueba el glosario y acepta.

Segmento nuevo 2: «Add a thin layer of mulch around young plants.» Coincidencia difusa alta. Adapta: «Añada una capa fina de mantillo alrededor de las plantas jóvenes.»

Segmento nuevo 3: «Do not add mulch around the stem.» Coincidencia baja. La memoria no tiene la negación ni el tallo. Traduce de cero con el término aprobado: «No coloque mantillo alrededor del tallo.»

Antes: copiar y pegar desde un PDF, con tres términos distintos. Después: un término aprobado y cada decisión basada en el original nuevo.

### Caso 2: un número que cambió

La memoria propone «Riegue dos veces por semana», exacta respecto a la frase inglesa anterior. Pero en la nueva edición el original dice tres veces. El análisis la muestra como coincidencia difusa alta porque solo cambia una palabra. El control de cifras no avisa si el número está escrito con letras. Nuria lo detecta porque lee el original. Añade una regla: todo segmento con cantidades se compara dos veces.

### Caso 3: el informe de repeticiones

En su texto ficticio de dos mil palabras, el análisis da: 180 segmentos, de ellos 24 repetidos dentro del documento, 40 con coincidencia alta frente a la memoria y 116 sin coincidencia útil. Nuria redacta en `informe-repeticiones.md` qué significan las cifras: que las repeticiones están sobre todo en tablas de advertencias, que las coincidencias altas requieren verificación de cantidades y que los 116 restantes incluyen un capítulo nuevo sobre plagas, con mayor dificultad terminológica. No convierte las cifras en una estimación de horas sin haber medido su propio ritmo en veinte segmentos.

### Caso 4: la alineación que salió torcida

Nuria alinea la traducción antigua con el original. En el capítulo dos, la herramienta empareja la frase inglesa sobre riego con la frase española sobre abonado, porque la traductora anterior había unido dos oraciones en una. Todo lo que sigue queda desplazado. Procedimiento: recorrer las parejas buscando diferencias grandes de longitud; en cada salto, unir o separar a mano; comprobar números como anclas, pues deben coincidir a ambos lados; marcar las parejas dudosas y excluirlas de la memoria. Antes: 180 parejas cargadas sin mirar. Después: 162 revisadas y 18 apartadas. Una memoria más pequeña y fiable vale más que una grande y torcida.

### Caso 5: un término que cambia a mitad de proyecto

La editora decide que se use «acolchado» y no «mantillo», porque la asociación lo prefiere. Nuria no corrige solo lo que ve. Cambia el estado de ambos términos en el glosario, busca en la memoria y en el documento todas las formas, incluidas las del plural y las derivadas, revisa cada una en contexto porque algunas pueden requerir otro artículo o concordancia, y vuelve a pasar el control de calidad. Registra en el informe la fecha y quién decidió. Así, la siguiente edición no resucitará el término antiguo.

### Lo que Nuria entrega

Al final del proyecto ficticio, la carpeta contiene la memoria con los pares revisados, un glosario de dieciocho términos con su estado, un informe de repeticiones y una nota de decisiones de media página. La nota dice qué memoria se penalizó y por qué, qué término cambió a mitad de camino y quién lo aprobó, qué parejas de la alineación quedaron fuera y qué frases con cantidades se verificaron dos veces. Una traductora que llegue el año siguiente podrá continuar sin reconstruir nada. Esa es la prueba de que las herramientas ayudaron: no que el trabajo fuera más rápido, sino que las decisiones quedaron visibles y corregibles.

## Práctica

**Taller: memoria y glosario de dos mil palabras.** Materiales: un texto de unas dos mil palabras con repeticiones (un manual, una guía de uso, unas instrucciones; inventado o con licencia), una herramienta TAO libre o la versión de prueba de una (por ejemplo OmegaT, de código abierto; verifica vigencia) o una hoja de cálculo. Tiempo estimado: cuatro horas.

1. (20 min) Lee el texto entero. Marca repeticiones y términos.
2. (30 min) Crea un glosario de al menos quince términos con estado, definición y fuente.
3. (20 min) Divide el texto en segmentos, en la herramienta o en la hoja.
4. (90 min) Traduce las primeras mil palabras, confirmando cada segmento.
5. (30 min) Modifica diez frases del resto para crear coincidencias difusas, o usa una segunda versión, y traduce observando las sugerencias.
6. (20 min) Exporta la memoria a TMX o CSV y vuelve a abrirla en otra aplicación; anota qué se perdió.
7. (30 min) Ejecuta o simula el control de calidad y redacta el informe de repeticiones.

Entregables: `memoria.tmx` o `memoria.csv`, `glosario.csv` e `informe-repeticiones.md`.

### Antes de cerrar el encargo

Una entrega ordenada ahorra problemas al siguiente proyecto. Exporta la memoria actualizada con las correcciones de la revisión, el glosario con sus estados y una nota corta con las decisiones que no caben en ninguno de los dos: la variedad de español elegida, el tratamiento al lector, el criterio sobre unidades y cualquier duda que quedó sin resolver. Nombra los archivos con el proyecto y la fecha, guarda una copia en un lugar acordado y elimina las copias sueltas que contengan texto confidencial y no deban conservarse, según el contrato. Si entregas la memoria al cliente, comprueba que no arrastra pares de otros encargos, un descuido que rompe la confidencialidad de terceros.

## Ejercicios

### 1. Segmenta a mano

Divide un párrafo con abreviaturas y una lista. **Criterio:** ninguna frase queda partida por una abreviatura. *Pista:* define una excepción para «aprox.» y «p. ej.».

### 2. Exacta pero falsa

Inventa un par que la memoria devolvería como exacto y que no sirva en su nuevo contexto. **Criterio:** explicas por qué el parecido engaña. *Solución posible:* una palabra con varias acepciones según el dominio, como «planta» en botánica y en industria.

### 3. Difusa con negación

Escribe dos frases que difieran en una negación y explica por qué el porcentaje no basta. **Criterio:** describes un paso de control que lo detecte.

### 4. Glosario con estado

Propón cinco entradas con término rechazado y motivo. **Criterio:** la razón permite decidir sin preguntar.

### 5. Ida y vuelta

Exporta e importa tu memoria y lista pérdidas. **Criterio:** verificas tildes, notas y estado, no solo el número de pares.

### 6. Política de memoria

Redacta en diez líneas qué entra, qué se borra, quién puede usarla y cuándo se penaliza. **Criterio:** incluye confidencialidad y variedad del idioma.

### 7. Limpia el origen

Toma un texto pegado desde un PDF y lista cinco defectos que corregirías antes de importarlo. **Criterio:** cada defecto se relaciona con un efecto en la memoria. *Solución posible:* saltos en mitad de frase, guiones de división, cabeceras intercaladas, notas mezcladas y listas sin marcar.

### 8. Decide la jerarquía

Tienes una memoria de la edición anterior, un glosario nuevo y una memoria general de otro cliente. Escribe la prioridad y las penalizaciones. **Criterio:** el glosario vigente prevalece sobre coincidencias antiguas y la memoria ajena no se usa sin permiso.

### 9. Mide tu ritmo

Cronometra veinte segmentos de tres tipos y estima el tiempo de un documento de doscientos segmentos con una distribución que tú declares. **Criterio:** incluyes revisión y exportación como partidas separadas y escribes los supuestos. *Pista:* no apliques el mismo tiempo a los tres tipos.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| La memoria repite un error | Se guardó sin revisión y no se actualizó | Corregir en la memoria y revisar las apariciones |
| Frases cortadas en dos | Segmentación mal configurada | Ajustar reglas y resegmentar antes de traducir |
| Texto sin cohesión | Traducir segmento a segmento sin leer el párrafo | Leer antes y releer sin segmentos |
| Términos cambiantes | No hay glosario o está desactualizado | Aprobar términos y revisar coincidencias antiguas |
| Variedades mezcladas | Una sola memoria para varios públicos | Separar o etiquetar y penalizar |
| Material confidencial expuesto | Subida sin revisar condiciones | Usar entornos autorizados y contrato |

El más grave es el primero porque se multiplica: cada reutilización da al error apariencia de decisión consolidada. El más sutil, la pérdida de cohesión: cada segmento es correcto y el conjunto suena a piezas.

## Autoevaluación

1. ¿Qué diferencia una memoria de un glosario?

<details><summary>Respuesta</summary>

La memoria guarda pares de segmentos completos ya traducidos; el glosario, términos aprobados con su contexto. Se usan para preguntas distintas.

</details>

2. ¿Qué mide el porcentaje de coincidencia?

<details><summary>Respuesta</summary>

La similitud superficial entre textos, no la calidad ni el riesgo de cambio de sentido.

</details>

3. ¿Por qué hay que leer el párrafo entero?

<details><summary>Respuesta</summary>

Porque pronombres, elipsis y progresión conectan frases que la segmentación separa.

</details>

4. ¿Qué es penalizar una memoria?

<details><summary>Respuesta</summary>

Bajar la puntuación de sus coincidencias para obligar a revisarlas cuando su origen es menos fiable.

</details>

5. ¿Qué puede perderse al exportar?

<details><summary>Respuesta</summary>

Estados, notas, contexto y marcas de formato; además, puede fallar la codificación.

</details>

6. ¿Qué no detectan los controles automáticos?

<details><summary>Respuesta</summary>

El sentido invertido, el registro inadecuado y frases fluidas pero falsas.

</details>

7. ¿Qué ocurre si las correcciones de la revisión no vuelven a la memoria?

<details><summary>Respuesta</summary>

La memoria sigue proponiendo la versión errónea en proyectos futuros.

</details>

8. ¿Por qué no convertir el análisis directamente en horas?

<details><summary>Respuesta</summary>

Porque las cifras indican volumen y parecido, no dificultad; hay que medir el propio ritmo en una muestra.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| TAO | CAT | Traducción asistida por ordenador |
| Memoria de traducción | Translation memory | Base de pares de segmentos traducidos |
| Segmento | Segment | Unidad en que se divide el texto |
| Coincidencia exacta | Exact match | Segmento idéntico ya guardado |
| Coincidencia difusa | Fuzzy match | Segmento parecido en parte |
| Base terminológica | Termbase | Glosario estructurado integrado |
| Alineación | Alignment | Emparejar un original con su traducción |
| TMX | TMX | Formato de intercambio de memorias |
| XLIFF | XLIFF | Formato de intercambio de localización |
| Penalización | Penalty | Reducción de puntuación de una fuente menos fiable |
| Control de calidad | QA check | Verificaciones automáticas de consistencia |

## Evidencia y criterio de aceptación

**Artefacto:** memoria, glosario e informe de repeticiones.

Lista de verificación:

- La memoria contiene pares alineados y sin errores conocidos.
- El glosario tiene quince términos o más, con estado y fuente.
- El informe explica segmentos repetidos, parecidos y nuevos.
- Se probó una exportación y se anotaron pérdidas.
- Hay política de mantenimiento y confidencialidad.
- Se muestran tres decisiones sobre coincidencias, con razón.

Rúbrica breve:

- **Insuficiente:** memoria sin revisión, sin glosario o informe de cifras sin interpretar.
- **Suficiente:** archivos correctos y coherentes, con decisiones explicadas.
- **Sólido:** además, detecta riesgos de contexto, gestiona variedades, prueba intercambio y deja reglas reutilizables.

## Límites

Esta clase enseña principios, no el manejo detallado de un programa; las funciones, nombres y porcentajes varían entre herramientas y versiones, así que verifica vigencia. Las tarifas por rangos de coincidencia son prácticas comerciales que cambian y se negocian; no se fija ninguna aquí.

La propiedad de una memoria depende del contrato y de la ley aplicable; no es asesoría legal. La integración de motores de traducción automática en la herramienta exige declarar su uso y revisar todo, como verás en la siguiente clase. En accesibilidad, conserva las etiquetas de idioma y la estructura del documento al importar y exportar, porque de ellas depende que el texto final se lea bien.

### ¿Puedo hacer todo esto con una hoja de cálculo?

Para aprender, sí: una columna de origen, otra de traducción, otra de estado y otra de notas reproducen la lógica. Lo que no tendrás es el cálculo de parecido ni la sugerencia automática, que puedes aproximar ordenando las frases alfabéticamente para agrupar las que empiezan igual. Para proyectos reales con repetición, una herramienta específica ahorra errores.

### ¿Me quita trabajo una memoria?

Puede quitar repeticiones, pero añade revisión y mantenimiento. El ahorro depende de cuánto se repita el texto y de la calidad de lo guardado.

### ¿Puedo usar la memoria de un cliente para otro?

Solo si tu contrato y la confidencialidad lo permiten. Por defecto, sepáralas.

### ¿La herramienta puede empeorar mi estilo?

Puede, si trabajas siempre casilla por casilla y aceptas lo que aparece. El riesgo se reduce leyendo párrafos completos, variando la construcción cuando el original no exige repetirla y releyendo el documento exportado como lector. Distingue también qué repeticiones son deliberadas. En unas instrucciones, repetir la misma fórmula ayuda a quien sigue los pasos; en un texto de divulgación, la misma estructura tres veces seguidas cansa. La memoria favorece la igualdad, y eres tú quien decide cuándo la igualdad es una virtud. Si notas que tus traducciones empiezan a sonar todas iguales, traduce de vez en cuando un fragmento sin sugerencias y compara.

## Fuentes

- OASIS, *XLIFF Version 2.1*, estándar de 2018. https://docs.oasis-open.org/xliff/xliff-core/v2.1/os/xliff-core-v2.1-os.html Qué respalda: finalidad del formato de intercambio de localización. (oficial, consultada el 2026-12-26)
- LISA y GALA, especificación *TMX* (Translation Memory eXchange). Qué respalda: intercambio de memorias. (sugerida, no consultada en esta versión)
- OmegaT, documentación del proyecto. Qué respalda: funciones de una herramienta TAO de código abierto. (sugerida, no consultada en esta versión)
- ISO 17100, *Translation services — Requirements for translation services*. Qué respalda: proceso, recursos y revisión en servicios de traducción. (sugerida, no consultada en esta versión)
- Bowker, Lynne. *Computer-Aided Translation Technology*, University of Ottawa Press. Qué respalda: principios de memorias y terminología. (sugerida, no consultada en esta versión)

## Conexiones y siguiente paso

Esta clase se apoya en Traducir no ficción y textos técnicos, de donde viene el glosario, y en Revisión de traducción y cotejo, que alimenta la memoria con correcciones. La siguiente clase, Traducción con IA: límites y revisión humana, aborda la tercera columna de la comparación: qué pasa cuando la propuesta no la escribió nadie y suena perfecta.

---

<div align="center">

**[← Clase 31.14](../../31/14/README.md) · [📘 Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 31.16 →](../../31/16/README.md)**

[⏮ Bloque 30](../../../partes/30-bibliotecologia-catalogacion-y-preservacion.md) · [Bloque 32 ⏭](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
