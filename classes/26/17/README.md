<div align="center">

# 📗 Clase 26.17 — Audiolibros accesibles y sincronización

**Bloque 26 · Digital publishing, EPUB y accesibilidad · clase 17 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 26.16](../../26/16/README.md) · [📘 Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.18 →](../../26/18/README.md)**

[⏮ Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [Bloque 27 ⏭](../../../partes/27-metadatos-identificadores-y-descubribilidad.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md) · [Especialista en accesibilidad editorial](../../../roles/especialista-accesibilidad.md) · [Especialista en metadatos e ONIX](../../../roles/especialista-metadatos-onix.md) · [Archivista y especialista en preservación digital](../../../roles/archivista-preservacion-digital.md)

## Antes de empezar

Traes de clases anteriores la idea de que un libro digital describe su estructura y que el sistema de lectura decide cómo presentarlo. Sabes marcar encabezados y orden de lectura, probar con un lector de pantalla y declarar metadatos de accesibilidad veraces. En la clase sobre normativa viste que la norma europea pide que, si un libro electrónico incluye audio junto al texto, ambos estén sincronizados. Aquí aprendes qué significa eso en la práctica.

El caso conductor es inventado. Rodrigo Ferrán, editor ficticio de un sello de divulgación, quiere publicar «El huerto en el balcón», un libro breve de veinte páginas, en una edición que se pueda escuchar mientras se lee. Sus destinatarios incluyen personas con baja visión, lectores con dislexia y alguien que quiere escuchar el capítulo sobre riego mientras trabaja con las plantas. Rodrigo cree que basta con «ponerle un audio». Vas a ver por qué hace falta mucho más y por qué no siempre hace falta todo.

Vas a producir `plan-audiolibro-accesible.md`: formato elegido, estructura, método de sincronización, guion de pruebas y metadatos.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Diferenciar un audiolibro, un EPUB con narración sincronizada y la lectura con voz sintética, y elegir con razones.
2. Explicar cómo un documento de sincronía empareja fragmentos de texto con intervalos de audio.
3. Decidir la granularidad de la sincronización según el público, el texto y el presupuesto.
4. Planificar navegación, notas, tablas e imágenes en una obra que se escucha.
5. Preparar un guion de grabación con decisiones de pronunciación y de lectura de elementos no textuales.
6. Diseñar pruebas de sincronía y de uso, y declarar en metadatos solo lo comprobado.

## Por qué importa

Escuchar un libro abre la puerta a quien no puede ver bien la pantalla, a quien se cansa con la letra o a quien tiene dificultades para decodificar. Seguir el texto mientras suena ayuda a muchas personas a mantener el lugar y a reconocer palabras. No ayuda a todo el mundo igual: hay quien prefiere solo el audio y quien se distrae con el resaltado. Por eso el diseño debe permitir elegir.

El coste de hacerlo mal es alto y silencioso. Un audio desfasado dos segundos convierte la ayuda en ruido. Una tabla leída celda tras celda sin cabeceras se vuelve incomprensible. Una nota al pie que interrumpe una frase sin aviso hace perder el hilo. Y un archivo que declara narración cuando solo la tiene el primer capítulo engaña justo a quien más lo necesita.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Formato | Audio solo, sincronizado o sintético | Cambia coste, navegación y experiencia |
| Sincronía | Pares de texto e intervalos de tiempo | Permite resaltar y saltar con precisión |
| Granularidad | Palabra, frase o párrafo | Decide utilidad y cantidad de trabajo |
| Navegación | Índice, marcas y saltos | Escuchar sin poder moverse es una prisión |
| Narración | Guion y criterios de lectura | Evita ambigüedad con cifras, siglas y notas |
| Verificación | Pruebas en lectores reales | El archivo correcto puede sonar mal |

## La idea, paso a paso

### Tres cosas que se llaman «audiolibro»

Cuando alguien pide «el audio», puede querer tres productos distintos, y confundirlos hace perder meses.

El **audiolibro** en sentido estricto es una colección de archivos de sonido con un orden y un índice. No contiene necesariamente el texto. Se navega por capítulos o por marcas, y el lector no puede ver la palabra que está sonando. Es el formato de las plataformas de escucha.

El **EPUB con narración sincronizada** es un libro electrónico normal, con su texto, más archivos de audio y unos documentos que dicen qué trozo de sonido corresponde a qué trozo de texto. El sistema de lectura puede resaltar la frase mientras suena y permitir saltar tocando cualquier párrafo. Si el lector no soporta la sincronía, muestra el libro como cualquier otro.

La **voz sintética** no necesita grabación. El programa de lectura o el sistema operativo convierten el texto en voz. Su calidad depende de la voz disponible, de la pronunciación de nombres y siglas y, sobre todo, de la estructura del texto. Un libro bien marcado se escucha bien con voz sintética; uno con títulos falsos y tablas como imágenes se escucha mal.

![Comparación de tres productos: audiolibro solo audio, EPUB con narración sincronizada y EPUB leído con voz sintética](../../../assets/diagramas/clases/26-17-1.svg)

La figura pone los tres lado a lado. Permite ver que la narración sincronizada combina lo mejor de ambos mundos a cambio de más trabajo, y que la voz sintética es la opción que ya tienes si cuidaste la estructura. Deja de valer si imaginas que son excluyentes: una misma obra puede ofrecer audiolibro comercial y, además, un EPUB que se lea con voz sintética.

Para Rodrigo, la primera decisión es esta. Si su público principal quiere seguir el texto con la voz, necesita sincronía. Si solo quiere escuchar en el coche, un audiolibro basta. Si el presupuesto no permite grabar, la prioridad es un EPUB con estructura impecable, que ya es una gran mejora sobre nada.

### La sincronía por dentro

En EPUB 3, la narración sincronizada se llama **media overlays** (superposiciones de medios). La especificación define un documento propio, derivado de un subconjunto del lenguaje SMIL, que describe la sincronía.

La pieza central es el **par**: un par une un elemento de texto, señalado por su archivo y su identificador, con un tramo de audio, señalado por el archivo de sonido y los instantes de inicio y fin. Los pares se ordenan en secuencias que reproducen el orden de lectura. Un ejemplo simplificado e inventado:

```xml
<par id="p1">
  <text src="capitulo1.xhtml#frase01"/>
  <audio src="audio/capitulo1.mp3" clipBegin="0:00:00.000" clipEnd="0:00:03.400"/>
</par>
<par id="p2">
  <text src="capitulo1.xhtml#frase02"/>
  <audio src="audio/capitulo1.mp3" clipBegin="0:00:03.400" clipEnd="0:00:07.900"/>
</par>
```

Lee el ejemplo como una tabla de dos columnas: a la izquierda «qué resaltar», a la derecha «qué sonar». El resto es declaración. En el documento del paquete, cada capítulo que tiene sincronía señala su documento de superposición; los archivos de audio figuran en el manifiesto; se indica la duración de cada superposición y la total; y se puede definir el nombre de la clase de estilo que el lector aplicará al fragmento que suena, para que puedas diseñar el resaltado sin depender solo del color.

Los detalles de atributos y valores están en la especificación, que conviene abrir en su versión vigente antes de producir: aquí importa que entiendas el mecanismo para depurarlo cuando falle. Cuando el resaltado se atrasa, casi siempre es porque un tiempo de inicio o fin no coincide con la grabación. Cuando no resalta nada en un capítulo, suele faltar la declaración en el paquete o el identificador no existe.

### Identificadores: la costura entre texto y audio

Para que el par funcione, cada fragmento de texto que quieras resaltar necesita un identificador único dentro de su documento. Esto se prepara antes de grabar. Si tu texto es:

`<p><span id="frase01">El riego por la mañana reduce la evaporación.</span> <span id="frase02">Al mediodía, el agua se pierde antes de llegar a la raíz.</span></p>`

tienes dos destinos. Los identificadores deben ser estables: si reescribes una frase después de grabar, el audio dejará de corresponder. De ahí una regla de producción: **cerrar el texto antes de grabar**. Cualquier corrección posterior obliga a regrabar el tramo y ajustar sus tiempos.

Contraejemplo: marcar el capítulo entero como un único fragmento. Técnicamente válido, el lector verá resaltada toda la página durante ocho minutos, lo que no ayuda a seguir nada y no permite saltar a una frase.

### Granularidad: cuánto trocear

La **granularidad** es el tamaño de cada fragmento sincronizado. Puede ser una palabra, una oración, un párrafo o un bloque mayor. Cuanto más fina, más precisa la ayuda y más trabajo cuesta.

- **Palabra por palabra** ayuda al aprendizaje de la lectura, pero multiplica los pares y es muy sensible a errores de tiempo; en prosa adulta puede resultar parpadeante.
- **Oración** suele ser un buen equilibrio para prosa: el ojo encuentra el lugar y la sincronía es manejable.
- **Párrafo** es barato y sirve a quien solo quiere no perderse entre secciones; en párrafos largos deja de guiar.

![Cuatro cuadrantes que cruzan granularidad fina o amplia con producción manual o automatizada en la sincronización de audio y texto](../../../assets/diagramas/clases/26-17-3.svg)

La matriz cruza granularidad con forma de producción. La automatización, mediante alineadores que calculan los tiempos a partir del audio y el texto, ahorra mucho trabajo y también introduce errores en nombres propios, cifras, lenguas extranjeras y pausas largas. Trátala como borrador que se revisa de principio a fin. La matriz deja de servir si la lees como receta: el público manda, y un libro infantil de cuarenta frases puede justificar la opción más cara.

Ejemplo de decisión: Rodrigo elige frases para el texto corrido y elementos de lista para las listas de materiales, porque su lector con las manos en la tierra querrá volver a «la tercera herramienta» sin escuchar todo de nuevo.

### La cadena completa, de principio a fin

Antes de entrar en los detalles de lectura, conviene ver el orden de trabajo entero. Muchos proyectos fracasan porque empiezan grabando, que es la parte más visible, cuando casi todo lo que decide el resultado ocurre antes y después.

![Secuencia de seis pasos para pasar de un capítulo marcado a una narración sincronizada y probada en lectores reales](../../../assets/diagramas/clases/26-17-2.svg)

La secuencia se lee de arriba abajo y cada paso depende del anterior. El texto preparado con identificadores permite grabar sabiendo dónde se cortará; la grabación estable permite marcar tiempos que no se muevan; los tiempos permiten crear el documento de sincronía; la declaración en el paquete hace que el lector lo encuentre; y la prueba descubre lo que ninguna de las etapas anteriores puede ver sola. La figura sostiene una conclusión práctica: un error en los primeros pasos se multiplica hacia abajo. Deja de valer si el proyecto usa voz sintética, porque entonces desaparecen la grabación y el marcado de tiempos y el trabajo se concentra en el texto y las pruebas.

En un equipo pequeño, una sola persona puede recorrer los seis pasos, pero conviene que la prueba la haga otra. Quien marcó los tiempos conoce de memoria lo que debería sonar y deja de oír los desfases pequeños.

Planifica también el orden entre capítulos. Es prudente producir primero un capítulo completo, desde el texto hasta la prueba en lectores, antes de grabar el resto. Ese primer capítulo revela si el guion está completo, cuánto tarda cada paso y qué lector falla. Descubrirlo cuando ya grabaste diez capítulos es mucho más caro. Llama a esa prueba temprana «capítulo piloto» y registra sus tiempos: serán la base honesta de tu calendario.

### Qué se lee y qué se salta

Un texto contiene cosas que no se leen igual que la prosa. La especificación contempla dos mecanismos que conviene entender.

El primero, la **posibilidad de omitir** (skippability), permite que el lector active o desactive ciertos elementos, como números de página o notas, para que no interrumpan. El segundo, la **posibilidad de salir** (escapability), permite abandonar de un salto una estructura larga anidada, como una tabla o una lista, sin escuchar todos sus elementos. Para que el sistema pueda ofrecer estas opciones, los fragmentos deben llevar la semántica que los identifica, algo que ya practicaste al marcar roles.

Sin estos mecanismos, el lector queda atrapado. Imagina una tabla de calendario de siembra con doce meses y seis columnas: escucharla entera para llegar a la frase siguiente son minutos. Con posibilidad de salida, un gesto basta.

Los lectores no siempre implementan estos mecanismos. Por eso además del marcado conviene tomar decisiones editoriales: un resumen antes de una tabla larga («a continuación, un calendario por meses con tres datos por cultivo») deja elegir antes de escuchar.

### Imágenes, tablas, notas y cifras en el oído

La narración exige decidir qué se hace con lo que no es prosa. Escríbelo en un **guion de lectura**, un documento que el narrador sigue:

- **Imágenes informativas:** se lee la descripción breve, anunciada como descripción. Las decorativas no se leen.
- **Gráficos complejos:** se anuncia el mensaje principal y se ofrece la descripción larga como apartado opcional.
- **Tablas:** se anuncia cuántas filas y columnas tiene y se leen las cabeceras con cada dato cuando haga falta para entenderlo.
- **Notas:** decide si se leen en el momento, al final del párrafo o como opción. Di siempre «nota» y «fin de la nota».
- **Cifras, unidades y siglas:** define cómo se pronuncian. «3-5 cm» se lee «de tres a cinco centímetros»; una sigla que se deletrea se escribe así en el guion.
- **Nombres extranjeros:** acuerda la pronunciación antes y regístrala.
- **Signos que cambian el sentido:** la ironía entre comillas puede necesitar entonación.

Un ejemplo de fallo real y frecuente: una lista numerada de pasos que la voz lee como una sola oración, sin anunciar los números. El lector no sabe cuántos pasos hay. El remedio empieza en el texto: marcar la lista como lista, y en la grabación decir «paso uno».

### Voz humana o sintética

La voz humana transmite intención, ritmo y humor; requiere sala, equipo, tiempo y un narrador con derechos contratados. La voz sintética es rápida y barata, se regenera cuando corriges el texto y puede sonar plana o equivocarse en nombres y abreviaturas. No hay una respuesta única.

Hay decisiones de derechos que no puedes pasar por alto. El narrador tiene derechos sobre su interpretación y el contrato debe decir qué usos permite; los usos de voces sintéticas y la clonación de voces tienen condiciones legales y contractuales que varían. Depende de la ley aplicable; no es asesoría legal. Y si usas una voz generada por IA para la versión publicada, informa al lector: es un dato que le importa.

### Formatos fuera del EPUB

Para el audiolibro sin texto visible hay dos referencias que conviene conocer. El consorcio W3C tiene una recomendación llamada **Audiobooks**, de 2020, que define un manifiesto en formato JSON-LD con el orden de lectura de los archivos de audio, los recursos complementarios como la portada, las duraciones y la conformidad. El empaquetado recomendado es un formato ligero propio, pero no obligatorio. Esa recomendación no define cómo sincronizar texto y audio.

El formato **DAISY**, desarrollado por el consorcio del mismo nombre, tiene una larga historia en servicios de bibliotecas para personas ciegas y ofrece navegación detallada en audio y texto. Las tiendas comerciales, a su vez, piden sus propios requisitos de archivo, portada, niveles de sonido y estructura de capítulos, que cambian: consulta su documentación vigente antes de grabar, no después. El bloque dedicado a audiolibro y oralidad trata la producción sonora con más detalle.

La consecuencia práctica: **conserva un máster** de audio sin compresión agresiva, el guion de lectura y el archivo de tiempos, para generar salidas distintas sin regrabar.

### Cuánto cuesta y cómo estimarlo sin inventar

No existe una cifra universal de cuánto tarda o cuesta una narración sincronizada, y conviene desconfiar de quien la ofrece sin ver tu texto. Lo que sí puedes hacer es medir tu propio piloto. Anota cuántos minutos de audio final obtienes, cuántos minutos de trabajo te llevó cada paso (preparar, grabar, editar, marcar, ensamblar, probar) y cuántas correcciones hubo. Con la proporción entre trabajo y audio final puedes proyectar el libro completo y añadir un margen.

Ejemplo ficticio: Rodrigo mide que un capítulo de cuatro minutos de audio le llevó, entre todo, una mañana. El libro tiene ocho capítulos de longitud parecida. No concluye que tardará ocho mañanas, porque las tablas y las listas costaron más que la prosa y hay dos capítulos llenos de tablas. Separa los capítulos en «prosa» y «con estructuras» y estima cada grupo con su propio dato. La estimación sigue siendo aproximada, y así la escribe.

Las decisiones que más cambian el coste son la granularidad, la cantidad de estructuras que requieren lectura especial, la elección de voz y el número de idiomas o nombres que exijan consulta de pronunciación. La decisión que más cambia la calidad, en cambio, es revisar todo de principio a fin. Si el presupuesto obliga a elegir, es preferible sincronizar bien una parte declarada como tal que sincronizar mal el libro entero.

### Versiones, archivos y mantenimiento

Una narración sincronizada es un sistema con varias piezas que deben ir juntas. Si cambia una, las otras pueden quedar rotas sin que ningún aviso lo señale. Por eso conviene llevar un registro de versiones: texto, audio, tiempos, documento de sincronía y paquete, cada uno con fecha y con nota de qué cambió.

Una convención sencilla: nombrar los audios por capítulo y versión, por ejemplo `cap02_v3.wav`, y guardar el guion de lectura al lado. Cuando corriges una errata, sigue siempre los mismos pasos: cambiar el texto, decidir si afecta a lo que se oye, regrabar el tramo si afecta, volver a medir los tiempos del tramo y de los siguientes si la duración cambió, validar y escuchar otra vez desde un poco antes del cambio. Ese último paso evita el error clásico de arreglar una frase y desplazar todas las que vienen detrás.

El mantenimiento también incluye a los lectores. Una actualización de un programa puede cambiar cómo se resalta o cómo se anuncian las notas. Repite una prueba corta cada cierto tiempo, con fecha, y conserva el resultado para saber cuándo dejó de funcionar algo.

### Grabar con criterio

No necesitas un estudio profesional para un prototipo, pero sí constancia. Una sala sin eco, el mismo micrófono a la misma distancia, un nivel estable y silencios coherentes evitan que dos capítulos parezcan libros distintos. Graba por tramos cortos y numera los archivos: `c01_s01.wav`. Anota errores en el momento.

El peso del archivo importa. El audio ocupa mucho más que el texto, y un libro de varias horas puede superar los límites de una tienda o resultar difícil de descargar con una conexión débil. Decide la compresión con pruebas de escucha y registra los parámetros. Si la descarga es pesada, avísalo al lector en la ficha.

### Navegar escuchando

Un lector que escucha necesita saber dónde está y cómo ir a otra parte. Da un índice que coincida con el texto, marcas en los capítulos y, si el formato lo permite, la opción de volver unos segundos y cambiar la velocidad. Comprueba que a velocidad alta no se rompa la sincronía. Evita reproducir música o efectos que compitan con la voz sin poder apagarlos; si hay sonido que se inicie solo, debe poder detenerse, algo que WCAG trata en sus criterios sobre control de audio.

El documento de navegación del EPUB sigue siendo necesario: la sincronía no lo sustituye. Y el texto del índice también puede sincronizarse para que el lector con baja visión escuche los títulos antes de elegir.

### Probar de verdad

Probar significa escuchar el libro entero en al menos un lector que soporte la sincronía y comprobar en otros que el texto sigue funcionando aunque ignoren el audio. Anota la versión de cada programa y la fecha, porque el soporte cambia. Un programa de escritorio de código abierto como Thorium Reader declara soporte para narración sincronizada; verifica su versión vigente.

Lista mínima de pruebas: el resaltado coincide al principio, a la mitad y al final de cada capítulo; tocar una frase reproduce desde ahí; las notas y tablas se comportan como el guion; la velocidad se puede cambiar; sin audio, el libro se lee bien; con lector de pantalla activado, no suenan dos voces a la vez sin control. Este último conflicto es real: quien usa un lector de pantalla puede preferir su voz y necesita poder apagar la grabada.

Después, prueba con personas. Pide que lleguen al capítulo de riego, que repitan una instrucción, que salten una tabla. Observa sin explicar. Los problemas de sincronía los detectas tú; los de comprensión, casi solo quien usa el libro.

### Metadatos veraces

Si el libro tiene narración sincronizada en todos los capítulos, dilo: el metadato de características de accesibilidad admite valores para la sincronización entre audio y texto, y el de modos de acceso debe incluir el auditivo cuando corresponda. La especificación EPUB Accessibility trata la sincronía como un objetivo que pide, para declararse completa, audio de todo el texto visible y alternativas para los medios visuales, y recomienda orden de lectura, posibilidad de omitir y de salir, y reproducción del documento de navegación. Revisa la versión vigente antes de declarar.

Contraejemplo: «sincronizado» cuando solo el prólogo tiene audio. Lo veraz es declarar lo que hay, describir en el resumen de accesibilidad que la narración es parcial y planificar el resto.

## Ejemplo guiado

### Caso: un capítulo de «El huerto en el balcón»

Todo es ficticio. El capítulo empieza así:

> Regar no es echar agua: es dar a la raíz el tiempo de beber. Si la tierra está seca en la superficie pero húmeda a un dedo de profundidad, espera. Las macetas pequeñas se secan antes que las grandes. Nota: esta regla falla en suelos muy arenosos.

**Paso 1, preparar el texto.** Rodrigo marca cuatro fragmentos, uno por frase, más la nota como elemento aparte con su semántica. Cierra el texto.

**Paso 2, guion de lectura.** Anota: «“un dedo” se lee como está, sin convertir a centímetros. La nota se anuncia con “nota” y “fin de la nota” y debe poder omitirse».

**Paso 3, grabar.** Lee la narradora, también inventada, Sofía Arjona. Comete una repetición en la segunda frase. Graba el tramo de nuevo y lo sustituye; anota el cambio.

**Paso 4, tiempos.** Con un programa de audio marca: fragmento 1 de 0,000 a 4,200; fragmento 2 de 4,200 a 11,100; fragmento 3 de 11,100 a 14,000; nota de 14,000 a 18,300.

**Paso 5, documento de sincronía y paquete.** Crea los pares, declara el audio y la duración, añade el estilo de resaltado con fondo y subrayado, no solo color.

**Paso 6, probar.** En el primer lector de prueba el resaltado de la segunda frase empieza con retraso. Revisa: el inicio marcado era 4,800, no 4,200. Corrige. En el segundo lector, que no admite la omisión, la nota suena igualmente. Rodrigo cambia la decisión editorial: mueve las notas breves al final del párrafo para que la interrupción sea menor.

Antes y después, en la nota de producción:

> Antes: «El audio está listo».
>
> Después: «Capítulo 1 sincronizado por frases. Probado el 26 de diciembre de 2026 en dos lectores: uno resalta y salta; el otro muestra el texto e ignora la omisión de notas. Pendiente: probar con una persona usuaria y medir el peso final».

### Segundo caso: la tabla de siembra

La tabla de meses de siembra se graba como descripción previa («tabla de tres columnas: cultivo, mes de siembra y mes de cosecha, con ocho cultivos») y luego fila a fila, repitiendo las cabeceras en las dos primeras. Una tester ficticia tarda casi un minuto en llegar al final. Con un punto de salida marcado y el aviso previo, decide saltar la tabla en dos segundos y vuelve a ella cuando la necesita.

### Tercer caso: la misma voz para dos públicos

Rodrigo quiere que el libro sirva a una lectora con baja visión y a un niño que aprende a leer. La narración pensada para adultos va a una velocidad cómoda y por frases. Para el niño probaría resaltado más fino y pausas más largas. Decide no producir dos versiones de audio, porque duplicaría el trabajo y las correcciones, y en su lugar comprueba que el cambio de velocidad funciona y que el resaltado se ve con fondo y con subrayado. Anota en el plan la pregunta abierta: ¿necesita ese público granularidad por palabra? Solo una prueba con el niño y su familia, con consentimiento, puede responderla. La decisión queda escrita con su razón, de modo que se pueda cambiar si la prueba dice otra cosa.

## Práctica

Duración aproximada: dos horas. Materiales: un texto propio o de licencia abierta de una o dos páginas, un teléfono o micrófono, un editor de audio gratuito, un editor de EPUB y un lector que admita sincronía.

1. **Decidir (15 minutos).** Escribe en `decision-formato.md` cuál de los tres formatos conviene y para quién, con una razón contra cada alternativa.
2. **Marcar (20 minutos).** Asigna identificadores a diez frases y a una nota o lista.
3. **Guion (20 minutos).** Redacta `guion-lectura.md` con decisiones sobre cifras, siglas, imágenes y tablas.
4. **Grabar y medir (30 minutos).** Graba, escucha y anota inicio y fin de cada fragmento en `tiempos.csv`.
5. **Ensamblar y probar (25 minutos).** Crea un par por fragmento o, si no puedes ensamblar el EPUB, simula la sincronía leyendo el texto mientras reproduces el audio y anota desfases.
6. **Plan (20 minutos).** Reúne todo en `plan-audiolibro-accesible.md` con formato, estructura, sincronización, pruebas, peso, derechos de la voz y metadatos previstos.

## Ejercicios

**1. Elegir formato.** Para un recetario, un ensayo y un cuento infantil, elige audio solo, sincronizado o sintético. *Criterio:* cada elección menciona público, navegación y coste. *Pista:* piensa qué hace el lector con las manos mientras escucha.

**2. Escribir pares.** Con tres frases y tiempos inventados, redacta los tres pares en XML. *Criterio:* cada texto apunta a un identificador existente y los intervalos no se solapan. *Solución:* sigue el ejemplo y revisa que el fin de uno coincida con el inicio del siguiente o deje una pausa justificada.

**3. Guion para una tabla.** Define cómo leer una tabla de cuatro columnas. *Criterio:* anuncia dimensiones, cabeceras y cómo saltarla. *Pista:* prueba a escuchar tu propio guion sin mirar la tabla.

**4. Diagnosticar desfase.** El resaltado se adelanta medio segundo solo en el capítulo dos. Propón tres causas y su comprobación. *Criterio:* causa y prueba emparejadas. *Orientación:* tiempos mal anotados, audio sustituido sin actualizar marcas, o conversión del formato de audio que añadió un silencio inicial.

**5. Metadato honesto.** Redacta un resumen de accesibilidad para narración parcial. *Criterio:* dice qué capítulos la tienen y cuáles no, sin adjetivos publicitarios.

**6. Sin audio.** Abre tu EPUB con la sincronía desactivada y anota qué se degrada. *Criterio:* el libro sigue navegable y comprensible; si no, corrige.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Resaltado desfasado | Tiempos mal anotados o audio reemplazado | Revisar marcas tras cada cambio de audio |
| No resalta un capítulo | Falta declaración o identificador | Comprobar paquete e identificadores; validar |
| La tabla no se puede saltar | No hay semántica ni salida | Marcar la estructura y anunciarla antes |
| Dos voces a la vez | Lector de pantalla y narración juntos | Permitir pausar y apagar la narración |
| Libro muy pesado | Audio sin optimizar | Comprimir con pruebas de escucha y avisar |
| Sincronía declarada y parcial | Etiqueta puesta por adelantado | Declarar solo lo cubierto |
| Corrección del texto rompe el audio | Texto no cerrado antes de grabar | Congelar versión y registrar cambios |

El más costoso es el último, porque se paga en cada corrección. El más dañino para el lector es declarar sincronía que no existe: una persona puede comprar el libro precisamente por ese dato.

## Autoevaluación

**1. ¿Qué une un par en la sincronía de EPUB?**

<details><summary>Respuesta</summary>

Un fragmento de texto, identificado por archivo e identificador, con un intervalo de un archivo de audio.

</details>

**2. ¿Qué diferencia hay entre un audiolibro y un EPUB sincronizado?**

<details><summary>Respuesta</summary>

El audiolibro es sonido con índice; el EPUB sincronizado conserva el texto y lo resalta mientras suena, permitiendo saltar desde el texto.

</details>

**3. ¿Por qué conviene cerrar el texto antes de grabar?**

<details><summary>Respuesta</summary>

Porque cada cambio obliga a regrabar el tramo y ajustar tiempos; los identificadores deben mantenerse estables.

</details>

**4. ¿Qué granularidad recomendarías para prosa adulta y por qué?**

<details><summary>Respuesta</summary>

Con frecuencia la oración, porque guía sin parpadeos y es manejable; depende del público y del presupuesto.

</details>

**5. ¿Qué resuelven la omisión y la salida?**

<details><summary>Respuesta</summary>

La omisión permite no escuchar elementos como notas o números de página; la salida permite abandonar una tabla o lista larga. Dependen de la semántica y del soporte del lector.

</details>

**6. ¿Qué define la recomendación Audiobooks del W3C y qué no?**

<details><summary>Respuesta</summary>

Define un manifiesto JSON-LD con orden de lectura y recursos para audiolibros; no define la sincronización entre texto y audio.

</details>

**7. ¿Qué pruebas mínimas harías además de la validación?**

<details><summary>Respuesta</summary>

Sincronía en inicio, mitad y final de capítulos, salto por toque, comportamiento de notas y tablas, cambio de velocidad, lectura sin audio y convivencia con lector de pantalla.

</details>

**8. ¿Cuándo sería mejor no grabar narración?**

<details><summary>Respuesta</summary>

Cuando el presupuesto no permite hacerlo bien o el texto cambia constantemente; una estructura impecable para voz sintética puede dar más valor que una grabación desfasada.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Narración sincronizada | media overlay | Audio grabado emparejado con fragmentos de texto |
| SMIL | SMIL | Lenguaje de marcado para sincronizar medios, del que EPUB toma un subconjunto |
| Par | parallel (par) | Unión de un fragmento de texto y un intervalo de audio |
| Granularidad | granularity | Tamaño de cada fragmento sincronizado |
| Omisión | skippability | Posibilidad de no reproducir ciertos elementos |
| Salida | escapability | Posibilidad de abandonar una estructura sin recorrerla |
| Alineador | forced aligner | Programa que calcula tiempos a partir de texto y audio |
| Audiolibro | audiobook | Obra en audio con orden de lectura y navegación |
| Voz sintética | synthetic speech, TTS | Voz generada por un programa a partir de texto |

## Evidencia y criterio de aceptación

El artefacto es `plan-audiolibro-accesible.md`, con el prototipo de sincronía o su simulación documentada.

Lista de verificación:

- Formato elegido con razones y público definido.
- Estructura y navegación descritas, con tratamiento de tablas, notas e imágenes.
- Método de sincronización y granularidad justificados.
- Guion de lectura con pronunciaciones y decisiones.
- Plan de pruebas en al menos dos lectores, incluida la lectura sin audio.
- Metadatos previstos coherentes con lo cubierto.
- Peso estimado y derechos de la voz anotados.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | «Añadir audio» sin estructura, tiempos ni pruebas |
| Suficiente | Formato, sincronía y pruebas definidos y coherentes |
| Sólido | Prototipo probado, guion completo, derechos y metadatos sinceros |

## Límites

No cubrimos en detalle la producción sonora profesional, los requisitos de cada tienda ni los contratos con narradores. El soporte de la sincronía varía mucho entre lectores; lo que funciona en uno puede ignorarse en otro. Las especificaciones tienen versiones: verifica la vigente.

La grabación de voces implica derechos y, en algunos casos, datos personales; la clonación de voz sintética sin permiso puede ser ilícita y siempre es éticamente problemática. Depende de la ley aplicable; no es asesoría legal. No subas a servicios externos audios o textos inéditos sin autorización.

Uso de IA: si usas voz sintética o alineación automática, declara la herramienta y revisa todo el resultado. Accesibilidad: el audio es una ayuda, no un reemplazo del texto; una persona sorda o sordociega seguirá necesitando que el texto sea perfecto. Para personas sordas, el material de audio que aporte información propia requiere transcripción.

### ¿Basta con la voz sintética para cumplir?

No hay una respuesta general. La voz sintética puede hacer accesible un libro bien estructurado, pero lo que exige una norma concreta depende de su texto y del caso. Comprueba con tu fuente oficial.

### ¿Qué hago si mi lector no muestra la sincronía?

Primero distingue si es un problema de tu archivo o del programa. Abre el mismo archivo en otro lector que la admita. Si ahí funciona, el archivo está bien en ese punto y el problema es de soporte; anótalo y avisa en la ficha. Si tampoco funciona, revisa la declaración en el paquete y los identificadores, y valida.

### ¿Puedo generar la voz sintética y sincronizarla como si fuera grabada?

Técnicamente es posible: el audio generado se sincroniza igual que el grabado. Debes revisar cada tramo, declarar la herramienta, confirmar que sus condiciones permiten el uso comercial y decidir si aporta frente a la voz del sistema del lector, que ya puede leer un texto bien marcado.

### ¿Qué pasa con los lectores sordos?

La narración no les quita nada si el texto es completo, pero cualquier sonido que aporte información propia, como una explicación que no está escrita, necesita transcripción. El texto es la base que nunca debe quedar en segundo lugar.

## Fuentes

- W3C, EPUB 3.3, capítulo de Media Overlays. Qué respalda: modelo de sincronía basado en SMIL, pares de texto y audio, omisión y salida. (oficial, consultada el 2026-12-26)
- W3C, EPUB Accessibility 1.1. Qué respalda: objetivos para la reproducción sincronizada de texto y audio y metadatos de accesibilidad. (oficial, consultada el 2026-12-26)
- W3C, Audiobooks, recomendación de 2020. Qué respalda: manifiesto JSON-LD, orden de lectura y empaquetado recomendado. (oficial, consultada el 2026-12-26)
- EDRLab, documentación de Thorium Reader. Qué respalda: soporte declarado de narración sincronizada. (oficial, consultada el 2026-12-26)
- DAISY Consortium, especificaciones y materiales sobre libros en audio accesibles. Qué respalda: navegación y formatos usados en servicios para personas ciegas. (sugerida, no consultada en esta versión)
- W3C, Web Content Accessibility Guidelines. Qué respalda: criterios sobre control de audio y alternativas. (sugerida, no consultada en esta versión)

## Conexiones y siguiente paso

Se apoya en «Estructura semántica y orden de lectura», porque la sincronía y la voz sintética heredan la calidad del marcado, y en «Metadatos de accesibilidad», que comunica lo conseguido. Se relaciona con el bloque de audiolibro y oralidad, donde la producción sonora se trata a fondo.

La siguiente clase, «Libros interactivos y enriquecidos», pregunta cuándo añadir más medios e interacción aporta algo y qué hay que preparar para que nadie quede fuera.

---

<div align="center">

**[← Clase 26.16](../../26/16/README.md) · [📘 Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 26.18 →](../../26/18/README.md)**

[⏮ Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [Bloque 27 ⏭](../../../partes/27-metadatos-identificadores-y-descubribilidad.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
