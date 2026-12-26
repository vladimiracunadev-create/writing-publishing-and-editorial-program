<div align="center">

# 📗 Clase 35.09 — Estándares técnicos de entrega (ACX y otros)

**Bloque 35 · Audiolibro y oralidad · clase 9 de 18**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 35.08](../../35/08/README.md) · [📘 Bloque 35](../../../partes/35-audiolibro-y-oralidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 35.10 →](../../35/10/README.md)**

[⏮ Bloque 34](../../../partes/34-psicologia-del-lector.md) · [Bloque 36 ⏭](../../../partes/36-propiedad-intelectual-y-derechos.md)

</div>

---

**Roles que más usan esta parte:** [Narrador/a de audiolibros y actor/actriz de voz](../../../roles/narrador-audiolibros.md) · [Director/a de audiolibro y productor/a de audio](../../../roles/director-produccion-audio.md)

## Antes de empezar

De Grabación, edición y masterización traes un capítulo terminado con su original y su registro. De Estudio, equipo y acústica traes la medición del silencio. Aquí vas a enfrentar ese archivo a una especificación ajena, escrita por quien lo va a aceptar o rechazar.

El caso es inventado. Teresa sube el primer capítulo de *Oficios del muelle* a un canal. Días después llega un aviso: rechazado. El mensaje dice que el nivel no cumple y que hay ruido. Bruno recuerda haber visto en un foro que «hay que dejarlo a menos veinte» y aplica más volumen. El siguiente envío falla por picos y por ruido. Nadie ha abierto la especificación.

Tu producto es `informe-verificacion.md`: la verificación técnica de un archivo contra los requisitos de una plataforma, con la fecha de consulta. Usa el capítulo que editaste o cualquier grabación propia de unos minutos.

Una advertencia sobre esta clase. Las especificaciones cambian, y en el momento de escribirla no fue posible leer la página de requisitos de ACX, el ejemplo más citado. Las cifras que aparecen son las ampliamente difundidas y se presentan como tales. Tu trabajo incluye abrir la fuente y corregirlas si difieren.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Leer una especificación de entrega y convertirla en una lista de pruebas comprobables.
2. Explicar qué miden formato, frecuencia de muestreo, tasa de bits, canales, RMS, sonoridad, pico y ruido de fondo.
3. Medir un archivo con un analizador y registrar método y resultado.
4. Verificar silencios de inicio y fin y estructura de capítulos.
5. Diagnosticar un rechazo y corregirlo en la etapa que lo produjo.
6. Redactar un informe de verificación fechado y reproducible.

## Por qué importa

Una especificación es la frontera entre tener un archivo y tener un producto publicable. El canal la usa para que miles de audiolibros suenen de forma parecida, se reproduzcan en sus aplicaciones y no molesten a sus clientes. No juzga si tu interpretación es buena; comprueba condiciones.

Un rechazo cuesta días, a veces semanas, y puede arrastrar un lanzamiento. Peor es el archivo que pasa los controles automáticos con un defecto que oyen los clientes. Verificar con método evita ambas cosas y además te da argumentos cuando contratas a otra persona: «cumple» deja de ser una opinión.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Especificación | Lista de condiciones del canal | Define qué se acepta |
| Formato | Cómo se codifica el audio | Un archivo ajeno no se procesa |
| Niveles | Medidas de la señal | Evitan capítulos bajos, fuertes o saturados |
| Ruido y silencios | Fondo y márgenes del archivo | Afectan comodidad y unión de pistas |
| Estructura | Qué va en cada archivo | Permite navegar y componer el libro |
| Fecha de consulta | Momento de lectura | Las reglas cambian |

## La idea, paso a paso

### Qué es y qué no es una especificación

Una **especificación de entrega** es el documento donde un canal dice qué condiciones deben cumplir los archivos, sus datos y a veces su contenido. No es un manual de calidad artística ni una ley. Puede incluir reglas sobre quién puede narrar, qué música se admite, cómo nombrar créditos y qué imagen de portada se exige.

Las especificaciones pertenecen a cada canal. ACX tiene la suya; un distribuidor tiene otra; una biblioteca puede heredar la de su proveedor; un pódcast sigue recomendaciones distintas. No hay un «estándar de audiolibro» que valga en todas partes. Existe una recomendación del W3C sobre audiolibros que describe cómo organizar una publicación de audio, pero no fija los niveles de las tiendas.

### Cómo leerla

Lee con lápiz, como un contrato. Separa lo **obligatorio** («debe») de lo **recomendado** («se sugiere»). Anota cada requisito en una fila con cuatro columnas: qué pide, sobre qué archivo, cómo lo comprobaré y qué resultado obtuve. Si un requisito no dice cómo medirse, anótalo y busca la aclaración en la ayuda del canal en lugar de suponerla.

Registra la dirección de la página, la fecha de consulta y, si aparece, la de actualización. Guarda una copia. Cuando algo falle, podrás saber si cambió la regla o cambió tu archivo.

![Cuatro capas anidadas de requisitos: formato del archivo, medidas de señal, estructura de los archivos y contenido y derechos](../../../assets/diagramas/clases/35-09-2.svg)

Las capas ordenan los requisitos de fuera adentro. Lo que sostiene la figura es que cumplir los niveles no basta si el contenido o los permisos no son admisibles. Deja de valer como orden de comprobación: en la práctica conviene confirmar primero los permisos y la admisión del tipo de narración, porque de nada sirve medir un archivo que no se podrá publicar.

### Formato del archivo

El **formato** describe cómo está guardado el audio. WAV guarda las muestras sin comprimir; FLAC comprime sin perder; MP3 y AAC comprimen descartando información que se percibe poco. En las entregas de audiolibro es común pedir MP3.

La **tasa de bits** es cuántos datos por segundo usa el archivo comprimido; se expresa en kbps. La **tasa constante**, CBR, usa siempre la misma; la variable cambia según el contenido, y algunos canales exigen la constante. La **frecuencia de muestreo** indica cuántas veces por segundo se midió la señal. Los **canales**: mono o estéreo, con la condición habitual de no mezclar unos capítulos y otros.

Para ACX se difunde que se pide MP3 de 192 kbps o más en tasa constante y 44,1 kHz. Compruébalo en la fuente.

**Contraejemplo.** Cambiar la extensión de un archivo de `.wav` a `.mp3` no lo convierte. El analizador, y el canal, leen el contenido, no el nombre.

### Nivel medio

El nivel medio responde a la pregunta «¿cuánto suena en general?». El **RMS** es un promedio de la energía, expresado en dBFS. La cifra difundida para ACX sitúa cada archivo entre -23 y -18 dB RMS.

La **sonoridad**, medida en LUFS o LKFS según recomendaciones de radiodifusión, intenta acercarse a la percepción humana. Se usa en pódcast y radio. Apple Podcasts recomienda una sonoridad general de alrededor de -16 LKFS, con una tolerancia de 1 dB, y un pico real no superior a -1 dB; son cifras para pódcast, no para audiolibros en una tienda.

No conviertas unas en otras de memoria. Mide la magnitud que pide el destino con una herramienta que la nombre.

El nivel se mide sobre el archivo completo. Un capítulo con un fragmento susurrado y otro gritado puede cumplir en promedio y resultar incómodo; el promedio no garantiza uniformidad interna.

### Picos

El **pico** es el instante más alto. Se limita para dejar margen y evitar distorsión al codificar y reproducir. La cifra difundida para ACX es que los picos no superen -3 dB. Si subes el nivel medio para cumplir y los picos se pasan, no basta con bajar todo, porque el medio volvería a quedar corto: hace falta controlar los picos con limitación o compresión suave, o revisar el golpe concreto que los causa.

Un caso típico: un solo golpe de mesa en un capítulo marca el pico y hace que la normalización deje todo lo demás muy bajo. Quitar el golpe resuelve más que cualquier proceso.

### Ruido de fondo

El **suelo de ruido** es el nivel cuando nadie habla. La cifra difundida para ACX es no superior a -60 dB RMS. Se mide en un tramo sin voz, sin respiraciones ni chasquidos, representativo del archivo.

La trampa es engañar a la medida: seleccionar el único medio segundo perfecto o pegar silencio digital. Lo primero deja el defecto para el oyente; lo segundo produce un salto audible y los revisores pueden detectarlo. El objetivo es que el fondo real sea bajo.

Recuerda que la masterización sube el ruido junto con la voz. Un original con -62 puede quedar en -55 tras ganar 7 dB. Por eso se mide al final.

### Silencios, créditos y estructura

Muchos canales piden un breve margen de fondo al comienzo y al final de cada archivo. Se difunde para ACX que sea de entre medio y un segundo al inicio y de uno a cinco al final. Comprueba la cifra.

En cuanto a la estructura, lo común es un archivo por capítulo o sección, con el encabezado leído al principio; créditos de apertura y de cierre en archivos propios; una muestra para la tienda de duración limitada; y un máximo de duración por archivo. Se difunde que ACX admite hasta 120 minutos por archivo y una muestra de hasta cinco minutos. Verifica.

También suele exigirse que el audio corresponda al libro publicado. Saltar capítulos o añadir publicidad puede causar rechazo aunque los niveles sean perfectos.

### Quién narra: una condición que no es técnica

Algunos canales limitan o regulan la narración sintética. Las reglas difieren: a fecha del 26 de diciembre de 2026, la ayuda de Spotify for Authors indica que acepta narración con voz digital y la señala en la descripción, mientras otros canales restringen la voz sintética a sus propios programas o exigen autorización. Lo verás en Voces sintéticas: ventajas, riesgos y ética. Para esta verificación basta con que la incluyas como requisito y lo compruebes en el canal elegido.

### Medir

Puedes usar el analizador de tu editor o una herramienta dedicada. Audacity, por ejemplo, permite obtener RMS y picos y medir un tramo de silencio, y existen complementos de comprobación; el propio canal puede ofrecer una utilidad de análisis. Ninguna comprueba todo. Una utilidad puede revisar formato y niveles sin detectar un error de lectura o un ruido intermitente.

Para cada medida anota herramienta, versión, selección y resultado. Si dos herramientas discrepan, averigua qué mide cada una antes de decidir que una falla. Deja margen: un resultado exactamente en el límite puede caer al otro lado en el analizador del canal.

![Seis pasos para verificar un archivo: abrir la especificación vigente, traducirla a pruebas, medir, escuchar, corregir en origen y documentar](../../../assets/diagramas/clases/35-09-1.svg)

El flujo coloca la escucha después de medir y la corrección en el origen. Sostiene que la conformidad tiene dos mitades, la medible y la audible. Deja de valer si el paso de corregir se hace sin repetir las medidas: cada cambio puede romper otra condición.

### Diagnosticar un rechazo

Lee el mensaje completo e identifica qué archivo y qué requisito. Reproduce la medida en tu copia. Si no coincide, comprueba que sea el mismo archivo que se subió. Localiza la etapa que produjo el fallo y corrígela allí. Vuelve a medir **todo**, no solo lo señalado. Anota el antes y el después.

![Cuatro cuadrantes que asignan cada tipo de rechazo a la etapa donde se resuelve: captación, montaje, masterización o exportación](../../../assets/diagramas/clases/35-09-3.svg)

La matriz recuerda que cada fallo tiene su taller. Lo que sostiene es que añadir volumen no arregla ruido ni formato. Deja de valer con fallos combinados, como el del caso de Teresa: subir el nivel agravó el ruido y disparó los picos.

### Margen de seguridad y coherencia

Cumplir por una décima es frágil. Fija objetivos internos algo más estrictos, por ejemplo apuntar al centro del intervalo de nivel y dejar el pico y el fondo con holgura. Y mide todos los archivos, no una muestra: el que falla suele ser el grabado el día del camión.

La coherencia también cuenta. Dos capítulos pueden cumplir y diferir varios decibelios entre sí. El oyente lo nota. Una tabla con las medidas de todos los archivos revela los valores atípicos de un vistazo.

### Traducir requisitos ambiguos

No todas las especificaciones están escritas con la precisión que querrías. «Sin ruidos extraños», «sonido uniforme» o «calidad profesional» son requisitos reales que ningún analizador mide. No los ignores: conviértelos en pruebas propias. «Sin ruidos extraños» puede significar que dos personas escuchen con auriculares y no señalen ningún sonido que distraiga. «Uniforme», que los niveles medios de todos los capítulos estén en un margen estrecho y que un oyente no tenga que tocar el volumen al pasar de uno a otro.

Escribe tu interpretación en el informe y márcala como propia. Así quien lo lea distingue lo que exige el canal de lo que tú decidiste comprobar. Si la ambigüedad puede costar un rechazo, pregunta al soporte y conserva la respuesta.

**Límite.** Tu prueba no obliga al revisor del canal, que puede entender otra cosa. Reduce el riesgo, no lo elimina.

### La portada y otros archivos que no suenan

La entrega suele incluir una imagen de portada con condiciones propias: tamaño mínimo, proporción, formato, texto permitido. Es habitual que los audiolibros pidan portada cuadrada, distinta de la del libro impreso, de modo que no basta con estirar o recortar la original; hay que recomponerla, lo que puede requerir permiso del ilustrador o fotógrafo según su licencia. Para ACX se difunde un mínimo de 2400 por 2400 píxeles; verifícalo.

Comprueba la portada como cualquier requisito: dimensiones reales del archivo, legibilidad del título en tamaño pequeño, coincidencia de título y nombres con los datos, y ausencia de elementos que el canal prohíbe, como precios o referencias a otras tiendas cuando así lo indique.

### Automatizar sin dejar de mirar

Cuando son veinte o cuarenta archivos, medir a mano invita a saltarse alguno. Hay herramientas que analizan una carpeta completa y generan una tabla. Son muy útiles, con dos precauciones. Comprueba primero con un par de archivos que sus resultados coinciden con tu medida manual, para saber qué está midiendo. Y lee la tabla buscando valores raros, no solo los que marca como fallo: un capítulo con nivel correcto pero muy distinto del resto merece escucha.

Guarda la salida junto al informe, con la fecha. Si después cambias un archivo, vuelve a analizarlo y actualiza la fila; una tabla de medidas de una versión anterior es peor que ninguna, porque tranquiliza sin motivo.

### La escucha de control: qué buscar

La parte no medible de la verificación necesita una guía, o se convierte en «lo oí y bien». Busca, como mínimo: que el archivo contenga lo que su nombre dice; que empiece con el encabezado previsto y termine donde debe; que no haya repeticiones, huecos, frases cortadas, instrucciones de sala ni conversaciones; que la voz no cambie bruscamente; que no aparezcan ruidos intermitentes; y que las pronunciaciones coincidan con el glosario.

Si no puedes escuchar todo, decláralo. Escuchar principio, final, los puntos de unión y varios tramos al azar es mejor que nada, pero el informe debe decir «muestreo», no «revisado». Para publicar, lo responsable es que cada minuto haya sido oído por alguien.

### Cuando la especificación cambia a mitad de proyecto

Un proyecto largo puede empezar con una regla y entregar con otra. Por eso conservar los originales y la cadena de procesos vale tanto: permite reexportar o remasterizar sin regrabar. Revisa la especificación al empezar, antes de la primera entrega y antes de cada envío posterior. Si cambió, anota la diferencia, evalúa qué archivos ya producidos afecta y decide. No mezcles dos criterios en el mismo libro sin saberlo.

**Ejemplo ficticio.** Teresa comprueba antes del envío y ve que el canal ha añadido una condición sobre los créditos de cierre. Solo hay que regrabar un archivo de unos segundos. Lo descubre en diez minutos de relectura y evita un rechazo.

### Requisitos que se aplican al libro completo

Hay condiciones que ningún archivo cumple por sí solo porque se refieren al conjunto. Que estén todas las partes, sin duplicados; que el orden coincida con el del libro; que la voz sea la misma o las voces previstas; que el nivel sea parejo entre el primero y el último; que los créditos de apertura y cierre nombren lo mismo que los datos; que la muestra pertenezca a la obra y no revele lo que no se quiere revelar.

Para comprobarlas necesitas una tabla del libro, con una fila por archivo: orden, nombre, título hablado, duración, nivel, pico, fondo y estado de escucha. Sumando las duraciones obtienes la total, que debe ser razonable respecto del número de palabras. Una duración muy inferior a la estimada puede delatar un capítulo cortado o un archivo que falta. Es una comprobación barata y atrapa errores que el análisis individual deja pasar.

**Ejemplo ficticio.** En la tabla de Teresa, el capítulo siete dura nueve minutos cuando por palabras debería rondar los dieciocho. Al escucharlo, termina a mitad de una frase: la exportación usó una selección que había quedado activa.

### Nombres y correspondencia

Aunque los datos se estudian en la clase siguiente, la verificación ya debe mirar los nombres de archivo. Deben permitir ordenar sin ambigüedad, con números de dos cifras, sin caracteres que el canal rechace y sin restos como versiones internas, si el canal no las admite. El título que se oye al comienzo de cada archivo debe coincidir con el que se declara. Un capítulo que se anuncia como cuarto y está cargado como quinto confunde al oyente y puede provocar una devolución del envío.

Conserva una correspondencia entre el nombre de entrega y tu nombre interno con versión. Si el canal obliga a un formato de nombre, no pierdas por ello la trazabilidad.

### Quién firma la verificación

Un informe sin autor no se puede consultar. Anota quién midió, quién escuchó y quién decidió que el archivo se envía. En un proyecto pequeño puede ser la misma persona, y entonces conviene dejar al menos un día entre editar y verificar, o pedir a otra que escuche una parte. La distancia permite oír lo que la familiaridad borra.

Si contratas la producción, pide el informe como parte de la entrega y decide antes qué pasa si el canal rechaza un archivo que el proveedor dio por bueno: quién corrige, en qué plazo y con qué coste. Ese acuerdo evita discutirlo con la fecha de lanzamiento encima.

### Qué no debe prometer un informe

Un informe de verificación dice que, en una fecha, unos archivos identificados cumplían los requisitos anotados según el método descrito. No dice que el canal los vaya a aceptar, ni que la obra sea buena, ni que los derechos estén en orden, ni que las reglas no hayan cambiado al día siguiente. Escribir esos límites al final no resta valor: hace creíble lo demás.

### Objetivos internos: más estrictos que el mínimo

Una práctica útil es escribir, junto al límite del canal, el objetivo propio. Si el requisito fija un intervalo de nivel, tu objetivo puede ser la zona central. Si fija un máximo de ruido, tu objetivo puede quedar varios decibelios por debajo. Si exige un silencio de entre dos valores, apunta a uno intermedio. La diferencia entre objetivo y límite es el colchón frente a las variaciones de herramienta, de sesión y de exportación.

El colchón tiene un coste si se exagera. Perseguir un fondo mucho más bajo de lo necesario puede llevar a filtros agresivos que dañan la voz, justo lo que la especificación pretendía evitar de otra manera. Fija márgenes razonables y justifícalos en una línea. Cuando un archivo quede entre el objetivo y el límite, no lo rehagas automáticamente: anótalo, escúchalo y decide.

**Ejemplo.** Bruno anota un objetivo de -63 para el fondo con un límite difundido de -60. Un capítulo queda en -61,5, sin ruidos audibles. Lo acepta, lo marca en la tabla y revisa el montaje antes de la siguiente sesión para recuperar el margen.

### Del informe a la prevención

Cada fallo encontrado en la verificación es información para las sesiones siguientes. Si el fondo sube en las tardes, cambia el horario. Si el silencio inicial falta, añade el paso a la lista de montaje. Si la exportación salió variable, guarda un ajuste predefinido con el nombre del destino. El informe deja de ser una inspección final y se convierte en la memoria de lo que el proyecto aprendió.

Conviene hacer una verificación temprana con el primer capítulo terminado, antes de grabar el resto. Es la forma más barata de descubrir que la ganancia, la sala o el formato no sirven. Algunos canales y técnicos ofrecen revisar una muestra; si es posible, aprovéchalo, y si no, hazlo tú con el mismo rigor que al final. Descubrir un problema de captación con un capítulo cuesta una tarde; descubrirlo con veinte puede costar el proyecto.

### Verificar entregas de terceros

Cuando recibes archivos de un estudio, de un narrador independiente o de un distribuidor que los reprocesó, verifica como si fueran tuyos. No es desconfianza: es que la responsabilidad ante el canal y ante el oyente suele ser de quien publica. Pide que la entrega venga con su propia tabla de medidas y compárala con la tuya en algunos archivos al azar. Si coinciden, ganas confianza en el resto; si no, averigua si cambió la herramienta, la versión del archivo o el método.

Acuerda por escrito la especificación de referencia, con su fecha, antes de encargar el trabajo. «Que cumpla los requisitos de la plataforma» deja abierta la pregunta de cuál y de cuándo. Adjunta la copia que leíste y aclara qué ocurre si cambia mientras se produce. Aclara también si la entrega incluye los originales sin procesar; sin ellos, cualquier ajuste posterior dependerá del proveedor.

**Contraejemplo.** Aceptar y pagar una entrega porque «suena muy bien», sin abrir la tabla ni escuchar más que el comienzo, traslada el problema al momento del envío, cuando ya no hay margen para pedir correcciones.

### Una lista mínima que cabe en una hoja

Para proyectos pequeños basta una hoja con estas preguntas, adaptadas al destino: ¿es el archivo correcto y la versión vigente?, ¿tiene el formato pedido?, ¿el nivel, el pico y el fondo están dentro y con margen?, ¿los silencios de inicio y fin son los previstos?, ¿el encabezado y el contenido coinciden?, ¿alguien lo oyó entero?, ¿quedó anotado? Si alguna respuesta es «no sé», el archivo todavía no está listo.

### Cerrar la verificación

Al terminar, anota en una línea el estado del envío: conforme en lo medido, conforme con reservas o no conforme, y qué falta. Esa línea es la que leerá quien decide publicar, y no debe obligarle a interpretar toda la tabla.

## Ejemplo guiado

### Caso 1: el informe de Teresa

Las medidas son inventadas y las cifras límite, las difundidas, pendientes de confirmar.

**Paso 1, fuente.** Teresa abre la ayuda del canal, copia dirección y fecha y transcribe los requisitos a su tabla.

**Paso 2, medir el archivo rechazado.**

| Requisito | Límite anotado | Medido | Estado |
| --- | --- | --- | --- |
| Formato | MP3 CBR 192 kbps o más, 44,1 kHz | MP3 variable, 44,1 kHz | No cumple |
| RMS | entre -23 y -18 | -17,1 | No cumple |
| Pico | -3 o menos | -0,4 | No cumple |
| Ruido | -60 o menos | -54 | No cumple |
| Silencio inicial | 0,5 a 1 s | 0,0 s | No cumple |

**Paso 3, diagnosticar.** El exceso de volumen añadido explica el RMS, el pico y en parte el ruido. El formato viene de la exportación. El silencio, del recorte en el montaje.

**Paso 4, corregir desde el montaje sin masterizar.** Restaura el margen inicial con tono de sala. Ajusta a -20,5 RMS con limitador a -3,5. Mide el fondo: -59. Todavía no.

**Paso 5, ir al origen.** Revisa el original: -65. El ascenso de nivel de este capítulo es de 8 dB, así que el fondo queda cerca de -57 sin tratamiento. Aplica un filtro de graves y una reducción muy leve sobre una copia, compara escuchando, y obtiene -62. La voz no muestra artefactos. Anota que las próximas sesiones deben grabarse con menos fondo y más ganancia útil.

**Paso 6, exportar y medir.** MP3 CBR 192, -20,4 RMS, pico -3,4, fondo -62, silencio 0,7 y 2 segundos. Escucha completa. Informe fechado.

### Caso 2: pasa la medida y falla la obra

Otro archivo ficticio cumple todos los números. Al escucharlo, el minuto seis repite un párrafo entero. Ningún analizador lo vio. El informe tiene por eso una fila de escucha con texto, con nombre de quien la hizo y fecha.

### Caso 3: discrepancia con el canal

Caso final, inventado. El canal informa de que un capítulo supera el ruido permitido. Teresa mide -63 y está convencida de que hay un error. Antes de responder, comprueba que el archivo subido es el mismo, comparando duración y fecha. Lo es. Entonces busca los tramos sin voz uno por uno y encuentra, en una pausa del minuto once, un zumbido de pocos segundos que mide -52. Ella había medido el silencio inicial, limpio.

El fallo era de su método: tomó el tramo más favorable. Atenúa el zumbido sustituyéndolo por tono de sala, que puede hacer porque no coincide con voz, mide de nuevo ese punto y otros tres, y reenvía. En el informe cambia la instrucción de medida: «revisar todas las pausas de más de un segundo y anotar la peor». La discrepancia sirvió para mejorar la prueba.

## Práctica

### Taller: verificar un archivo

**Materiales.** Capítulo exportado, editor con medidor, especificación oficial de un canal, guion, plantilla de tabla.

**Tiempo.** Unas dos horas.

1. **Leer la especificación (30 minutos).** Tabla de requisitos con fuente y fecha.
2. **Medir (30 minutos).** Cada requisito técnico, con método.
3. **Escuchar (20 minutos).** Con el texto.
4. **Corregir (30 minutos).** Si algo falla, en su origen; vuelve a medir todo.
5. **Informe (10 minutos).** Veredicto y pendientes.

**Entregables.** `informe-verificacion.md`, el archivo verificado y, si hubo cambios, el anterior.

## Ejercicios

### 1. De texto a prueba

Toma cinco requisitos de una especificación y escribe para cada uno cómo lo comprobarías.

**Criterio:** cada prueba produce sí, no o un número. **Pista:** si no puedes, falta una definición: búscala.

### 2. Origen del fallo

Asigna etapa a: zumbido, archivo en estéreo, pico de -1, cola de silencio de 12 segundos, nivel de -27.

**Criterio:** etapa y remedio. **Solución comentada:** captación, exportación o grabación, masterización o un golpe aislado, montaje, masterización.

### 3. Un golpe y el nivel

Añade un golpe a una copia y normaliza por pico.

**Criterio:** explicas por qué el nivel medio cayó. **Pista:** compara pico y RMS antes y después.

### 4. Dos canales

Compara los requisitos de dos destinos.

**Criterio:** al menos tres diferencias o la constatación de que un dato no consta. **Pista:** pódcast y audiolibro suelen medir el nivel de forma distinta.

### 5. Auditar un informe

Intercambia informes y busca una afirmación sin medida.

**Criterio:** localizas al menos una o justificas que no la hay. **Pista:** «suena limpio» no es una medida.

### 6. La peor pausa

En un archivo de al menos cinco minutos, mide cinco pausas distintas y localiza la más ruidosa.

**Criterio:** tabla con minuto y nivel de cada una y una conclusión sobre si el archivo cumple. **Pista:** no elijas las pausas que sabes limpias; recorre el archivo entero.

### 7. Tabla del libro

Construye la tabla completa para al menos cuatro archivos y compara la duración total con la estimada por palabras.

**Criterio:** identificas cualquier valor atípico y explicas su causa o la investigas. **Pista:** una diferencia grande en un solo capítulo importa más que una pequeña repartida entre todos; comprueba el final de ese archivo y el comienzo del siguiente.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Rechazo repetido | Se corrige a ciegas | Abre la especificación y mide cada fila |
| Cifras de un foro | No se verificó | Usa la fuente oficial y fecha la consulta |
| Cumple RMS y falla pico | Se subió volumen sin limitar | Controla picos y revisa golpes |
| Fondo alto tras masterizar | Se midió antes | Mide el exportado |
| Capítulos desiguales | Se verificó uno | Tabla de todos los archivos |
| Archivo perfecto con error de texto | Solo analizador | Escucha con guion |

El más común es confiar en una cifra recordada. El más engañoso, maquillar el silencio para aprobar. Una verificación honesta describe el archivo tal como lo oirá el cliente.

## Autoevaluación

**1. ¿Por qué hay que fechar la consulta?**

<details><summary>Respuesta</summary>

Porque los requisitos cambian; la fecha permite saber contra qué versión se verificó.

</details>

**2. ¿Qué diferencia hay entre RMS y pico?**

<details><summary>Respuesta</summary>

El RMS promedia la energía del archivo; el pico es su valor máximo. Dos archivos con igual pico pueden sonar muy distintos.

</details>

**3. ¿Se puede pasar de RMS a LUFS con una resta fija?**

<details><summary>Respuesta</summary>

No. Miden de forma distinta y su relación depende del contenido. Se mide lo que se pide.

</details>

**4. ¿Qué hace la masterización con el ruido?**

<details><summary>Respuesta</summary>

Si sube el nivel, sube también el fondo; por eso se mide tras el proceso.

</details>

**5. ¿Cumplir los niveles asegura la aceptación?**

<details><summary>Respuesta</summary>

No. Cuentan estructura, correspondencia con el libro, permisos, tipo de narración y datos.

</details>

**6. ¿Qué harías si tu medida no coincide con la del canal?**

<details><summary>Respuesta</summary>

Confirmar que es el mismo archivo, revisar método y selección, dejar margen y preguntar al soporte con los datos.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Especificación de entrega | delivery specification | Condiciones que un canal exige a los archivos. |
| Tasa de bits | bit rate | Datos por segundo de un archivo comprimido. |
| Tasa constante | constant bit rate, CBR | Codificación con la misma tasa en todo el archivo. |
| RMS | root mean square | Promedio de la energía de la señal. |
| Pico | peak | Valor máximo de la señal. |
| Suelo de ruido | noise floor | Nivel del fondo cuando no hay voz. |
| Sonoridad | loudness | Volumen percibido según métodos normalizados. |

## Evidencia y criterio de aceptación

El artefacto es un informe de verificación técnica contra los requisitos de una plataforma, con fecha.

Lista de verificación:

- Cita la fuente y la fecha de consulta.
- Cada requisito tiene método y resultado.
- Se midió el archivo exportado, identificado por nombre y versión.
- Hubo escucha con texto.
- Los fallos tienen etapa y corrección.
- Las cifras no confirmadas están marcadas.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Requisitos | De memoria | De la fuente, fechados | Con obligatorios y recomendados separados |
| Medición | Sin método | Completa | Con margen y todos los archivos |
| Diagnóstico | Más volumen | Corrige en origen | Previene para la sesión siguiente |

## Límites

La verificación que aquí se propone es la de un equipo pequeño con herramientas comunes. No sustituye el control propio del canal ni una revisión profesional de masterización cuando el proyecto lo justifique. Los instrumentos domésticos no están calibrados y los programas pueden calcular una misma magnitud con ligeras diferencias, de modo que los resultados cercanos a un límite deben tratarse como dudosos. Tampoco se enseña a reparar archivos muy dañados, para los que a menudo la respuesta correcta es volver a grabar. Y ninguna tabla reemplaza la escucha: el oyente no lee medidas, oye una voz contando algo durante horas, y esa experiencia es la que finalmente hay que proteger.

No se cubren todos los canales ni sus reglas de portada, precio o contenido. Las cifras atribuidas a ACX no se comprobaron en su página para esta versión; trátalas como hipótesis hasta leerla. Las mediciones caseras pueden diferir de las del canal.

Sobre inteligencia artificial: hay servicios que ajustan archivos a una especificación automáticamente; revisa el resultado, porque cumplir números no garantiza calidad, y no envíes material sin permiso. Sobre ética: no presentes como verificado lo que solo supones. Sobre derechos: la verificación técnica no confirma que puedas publicar. Sobre accesibilidad: el orden de capítulos y nombres claros que exige la estructura ayudan también a navegar.

### ¿Si el canal acepta, el archivo está bien?

Está admitido. Puede seguir teniendo errores de lectura, pronunciaciones o defectos que el control no mira. La responsabilidad sobre lo que oye el cliente sigue siendo tuya.

### ¿Qué conservo cuando el envío se acepta?

Guarda la copia exacta de los archivos enviados, la tabla de medidas, la especificación que leíste con su fecha y el aviso de aceptación. Si meses después el canal pide cambios o un oyente reporta un defecto, podrás saber qué versión está publicada, con qué criterio se aprobó y qué hay que tocar. No sobrescribas esa copia al hacer correcciones: crea una versión nueva y deja la anterior intacta. Anota en la misma carpeta la fecha de publicación y quién tiene acceso a la cuenta del canal, porque sin ese dato una corrección urgente puede quedarse esperando.

### ¿Cada cuánto debo releer la especificación?

Al menos al planificar el proyecto, antes de grabar, antes del primer envío y siempre que haya pasado tiempo desde la última lectura. Si el canal envía avisos de cambios, asigna a alguien que los lea. La fecha de tu informe indica contra qué se comprobó; no promete que siga vigente después.

### ¿Qué hago con un requisito que no entiendo?

No lo marques como cumplido. Anótalo como pendiente, busca en la ayuda del canal, pregunta a su soporte con un ejemplo concreto y, si contratas a un técnico, pídele que te muestre cómo lo comprueba. Un requisito sin prueba es una apuesta, y conviene saber que se está apostando.

### ¿Puedo confiar en una plantilla de exportación que encontré en internet?

Puede servir como punto de partida, nunca como prueba. No sabes de qué fecha es, para qué canal se hizo ni con qué material se probó. Úsala, exporta un archivo y mídelo contra la especificación que leíste tú. Si cumple, guarda la plantilla con un nombre que incluya el canal y la fecha de verificación. Si no, corrige el ajuste que falla y anota el cambio para la próxima vez.

## Fuentes

- ACX (Audible), «ACX Audio Submission Requirements». Qué respalda: requisitos de formato, nivel, ruido, silencios y estructura; las cifras de esta clase son las difundidas y deben confirmarse (sugerida, no consultada en esta versión: la página no se pudo leer).
- Apple, requisitos de audio de Apple Podcasts. Qué respalda: sonoridad en torno a -16 LKFS, pico real de -1 dB y formatos para pódcast (oficial, consultada el 2026-12-26).
- W3C, *Audiobooks*, recomendación de 2020. Qué respalda: estructura de una publicación de audio con orden de lectura y duraciones (oficial, consultada el 2026-12-26).
- Spotify, ayuda de Spotify for Authors sobre narración con voz digital. Qué respalda: que la admisión de voz sintética es una condición propia de cada canal (oficial, consultada el 2026-12-26).
- Audacity, manual y complementos de análisis. Qué respalda: la posibilidad de medir niveles y silencios con un editor gratuito (sugerida, no consultada en esta versión).
- Unión Internacional de Telecomunicaciones, recomendación ITU-R BS.1770. Qué respalda: la medición de sonoridad y pico real (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

El informe se apoya en Grabación, edición y masterización y en Estudio, equipo y acústica. Los datos que acompañan al archivo se ven en Metadatos y archivos de audio. La elección del canal viene de Mercado y plataformas de audiolibros, y el proyecto final del bloque pide este informe como prueba de entrega.

El siguiente paso es Metadatos y archivos de audio. El archivo ya suena y mide como debe. Falta que alguien pueda encontrarlo, saber quién lo narra y saltar al capítulo que busca.

---

<div align="center">

**[← Clase 35.08](../../35/08/README.md) · [📘 Bloque 35](../../../partes/35-audiolibro-y-oralidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 35.10 →](../../35/10/README.md)**

[⏮ Bloque 34](../../../partes/34-psicologia-del-lector.md) · [Bloque 36 ⏭](../../../partes/36-propiedad-intelectual-y-derechos.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
