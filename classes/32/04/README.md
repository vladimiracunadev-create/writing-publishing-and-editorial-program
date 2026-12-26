<div align="center">

# 📗 Clase 32.04 — Investigación con IA

**Bloque 32 · IA aplicada al ecosistema editorial · clase 4 de 26**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 32.03](../../32/03/README.md) · [📘 Bloque 32](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 32.05 →](../../32/05/README.md)**

[⏮ Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [Bloque 33 ⏭](../../../partes/33-investigacion-y-documentacion.md)

</div>

---

**Roles que más usan esta parte:** [Especialista en IA editorial](../../../roles/especialista-ia-editorial.md)

## Antes de empezar

Vienes de Ideación con IA con una pregunta propia y una lista de comprobaciones pendientes. Ya sabes que un modelo compone texto verosímil, que la sensación de claridad no prueba nada y que no certifica si algo existe. Esta clase aplica todo eso al momento en que la tentación de creer es mayor: cuando necesitas saber algo y la respuesta llega completa, ordenada y en tu idioma.

El caso es inventado. Tomás Ibarra, maestro jubilado, escribe la historia del mercado cubierto de su ciudad. Sabe mucho de oídas: que se inauguró «antes de la guerra», que hubo un incendio, que una vendedora llamada Remedios encabezó una protesta. Pregunta a un asistente y recibe tres párrafos con fecha de inauguración, nombre del arquitecto, causa del incendio y una bibliografía de cinco títulos. Se pone contentísimo. Al ir a la biblioteca, dos de los libros no aparecen en ningún catálogo y el arquitecto citado había muerto años antes de la obra.

Vas a producir un informe llamado `contraste-investigacion.md` que toma diez afirmaciones de una respuesta generada, las contrasta con fuentes primarias o fiables y señala las que no existen o no se sostienen.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar por qué una respuesta generada no es una fuente, aunque acierte.
2. Usar una herramienta para orientarte: vocabulario, términos de búsqueda, tipos de archivo y preguntas.
3. Distinguir fuente primaria, secundaria y terciaria en tu propio tema.
4. Comprobar que una referencia existe y que dice lo que se le atribuye.
5. Reconocer los errores típicos: referencia inventada, mezcla de datos ciertos, desfase temporal y falso consenso.
6. Documentar una búsqueda de modo que otra persona pueda repetirla.
7. Decidir qué hacer con lo que no se puede verificar.

## Por qué importa

En un libro, una afirmación impresa adquiere autoridad. Alguien la citará, otro libro la repetirá y, dentro de unos años, un buscador la devolverá como si estuviera establecida. Si Tomás publica un arquitecto equivocado, puede fijar el error en la memoria de su ciudad justamente porque nadie más ha escrito sobre ese mercado.

El riesgo de una herramienta generativa en la investigación no es que se equivoque: las enciclopedias, los periódicos y las personas también se equivocan. Es que sus errores no dejan el rastro habitual. Un libro equivocado se puede localizar, fechar y discutir. Una respuesta compuesta en el momento mezcla lo cierto, lo aproximado y lo inventado con la misma sintaxis, y a menudo no hay de dónde tirar.

La utilidad también es real. Puede decirte cómo se llaman las cosas en los archivos, qué tipo de documento registraría una obra pública, qué preguntas no te habías hecho o cómo leer una abreviatura antigua. Bien usada, acorta el camino hasta la fuente. Lo que no hace es sustituir el último tramo.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Orientación | Propone términos, fuentes posibles y preguntas | Ahorra tiempo al empezar |
| No es fuente | Compone sin garantizar origen | No se cita como prueba |
| Referencias | Puede fabricar títulos y autores plausibles | Hay que comprobar existencia y contenido |
| Búsqueda conectada | Recupera páginas y las resume | Añade enlaces que también hay que leer |
| Triangulación | Varias fuentes independientes | La repetición no es independencia |
| Registro de búsqueda | Qué, dónde y cuándo | Permite repetir y declarar |

## La idea, paso a paso

### Qué significa que algo sea una fuente

Una **fuente** es algo a lo que puedes remitir a otra persona para que compruebe por sí misma: un documento, una obra, un registro, un testimonio identificado, un objeto. Sus rasgos útiles son que se puede localizar, que permanece razonablemente estable y que tiene un origen: alguien lo produjo, en un momento y por un motivo que se pueden examinar.

Una respuesta generada no cumple bien ninguno. No la puede localizar otra persona, porque quizá reciba otra distinta. Su origen es una mezcla que ni el proveedor puede descomponer frase por frase. No tiene un motivo que puedas interrogar. Por eso no es fuente primaria ni, en sentido estricto, secundaria. Si citas una respuesta porque es ella misma tu objeto de estudio (por ejemplo, un ensayo sobre cómo describen las herramientas los mercados), entonces sí es un documento, y se guarda con fecha e instrucción. Para saber cuándo se inauguró un mercado, no.

Que acierte no cambia la categoría. Un rumor acertado sigue siendo un rumor hasta que alguien encuentra el acta.

### Primaria, secundaria, terciaria

Una **fuente primaria** es la más cercana al hecho: el acta del ayuntamiento que aprueba la obra, el plano firmado, el periódico de aquellos días, la carta de una vendedora, el testimonio de quien lo vivió. Una **secundaria** analiza o interpreta fuentes primarias: un libro de historia local, un artículo académico. Una **terciaria** resume lo anterior: una enciclopedia, un manual, una cronología.

La categoría depende de la pregunta. El periódico de la época es primario para saber qué se dijo entonces, y puede no ser fiable para la causa del incendio, porque al día siguiente nadie la conocía. El testimonio de la nieta de Remedios es primario sobre lo que se cuenta en la familia y secundario sobre lo que ocurrió en la protesta. Primaria no quiere decir verdadera. Quiere decir cercana, y la cercanía hay que juzgarla.

![Capas anidadas desde el documento original hasta la respuesta generada, mostrando que cada capa añade una mediación y una posibilidad de error](../../../assets/diagramas/clases/32-04-2.svg)

Las capas muestran cómo cada mediación aleja del hecho y añade ocasiones de error. La respuesta generada aparece fuera del rastro: mezcla capas sin decir cuál usa. La figura sostiene que conviene bajar hacia el centro cuanto más pese la afirmación. No vale como escala de calidad: una buena monografía puede ser mucho más fiable que un documento primario aislado, escrito por alguien con interés en mentir.

### Para qué sí sirve: orientarte

Hay usos en los que el error de la herramienta es barato porque lo vas a comprobar enseguida.

**Vocabulario del tema.** Tomás no sabe que un mercado cubierto puede aparecer en los archivos como «plaza de abastos», «mercado de abastos» o por el nombre de la calle. Preguntar por sinónimos históricos le abre búsquedas que no se le habrían ocurrido.

**Mapa de fuentes posibles.** «¿Qué tipos de documentos suele generar una obra municipal y dónde acostumbran a guardarse?» La respuesta típica incluirá actas de plenos, expedientes de obra, licencias, boletines oficiales, hemeroteca y fotografías. No prueba que existan en su ciudad. Le dice qué pedir en el archivo.

**Preguntas que faltan.** «Hazme preguntas que un historiador haría sobre este mercado.» Aparecen la propiedad de los puestos, el precio del alquiler, quién quedó fuera al inaugurarse, qué había antes en el solar.

**Ayuda para leer.** Explicar una fórmula administrativa, convertir una medida antigua, resumir un texto largo que tú le entregas para decidir si lo lees entero. En todos los casos vuelves al original antes de afirmar nada.

Lo común a estos usos es que la salida no entra en el libro. Te mueve hacia donde está la prueba.

### La referencia inventada

El fallo más conocido es la **referencia fabricada**: un título que suena exacto, un autor verosímil, una editorial que existe, un año razonable. A veces es del todo inexistente. Con más frecuencia y más peligro es una mezcla: el autor existe y escribe sobre el tema, el título es parecido a otro, el año no corresponde. O la obra existe y no contiene lo que se le atribuye.

Comprobar tiene dos niveles, y hay que superar los dos.

El primer nivel es la **existencia**. Busca en el catálogo de una biblioteca nacional o en catálogos colectivos; para artículos, en bases de datos y registros de identificadores. Los que tienen DOI se pueden consultar en Crossref, cuya interfaz pública devuelve los metadatos que depositan los editores; un DOI que no resuelve o que lleva a otro título es una señal clara. No todo está catalogado: un folleto local puede existir y no aparecer. En ese caso anota «no localizado» y pregunta al archivo o a la biblioteca de la zona. «No localizado» no es «inexistente», pero tampoco permite citarlo.

El segundo nivel es el **contenido**. Abre la obra, busca el pasaje y comprueba que dice eso, con ese alcance. Este paso es el que casi todo el mundo se salta, porque encontrar el libro en el catálogo produce alivio. Una referencia real usada para sostener algo que no dice es un error tan grave como una inventada, y mucho más difícil de detectar.

No pidas a la herramienta que verifique sus propias referencias como si fuera un control. Puede confirmar con aplomo lo que acaba de inventar, o «corregirlo» por otra invención.

### Las mezclas, el desfase y el falso consenso

Más traicionero que lo completamente falso es el dato **mezclado**. Una inauguración real de un mercado de otra ciudad con el mismo nombre. Un incendio que ocurrió, con una causa tomada de otro. Un arquitecto que sí trabajó en la ciudad, pero décadas antes. Cada pieza es plausible y el conjunto es falso.

El **desfase temporal** aparece con lo que cambia: el nombre de una calle, la denominación de un archivo, una norma, el horario de consulta. La herramienta puede describir como actual lo que dejó de serlo. Verifica en la web oficial y anota la fecha.

El **falso consenso** ocurre cuando la respuesta presenta una sola versión sin decir que hay otras. Sobre hechos discutidos, o poco estudiados, el tono uniforme borra la duda. Pregunta expresamente «¿qué versiones hay y qué apoya cada una?», y aun así trata la lista como pistas. Desconfía en especial de «los historiadores coinciden en que» sin nombres.

Y hay una cuarta forma: la **confirmación inducida**. Si preguntas «¿verdad que el incendio fue provocado por los dueños?», es fácil que la respuesta acompañe la premisa. Formula preguntas neutras, «¿qué se sabe sobre la causa del incendio?», y después comprueba igualmente.

### Con búsqueda y con documentos propios

Muchos productos buscan en la web antes de responder o trabajan sobre archivos que les das. Eso reduce la invención pura y no elimina el trabajo.

![Comparación entre preguntar a un modelo sin documentos, usar uno con búsqueda web y usarlo sobre documentos que tú le entregas](../../../assets/diagramas/clases/32-04-3.svg)

La comparación muestra qué cambia en cada modo. Con búsqueda obtienes enlaces, pero la frase puede no corresponder a la página enlazada, la página puede copiar a otra y la selección puede favorecer lo que está mejor posicionado sobre lo más fiable. Sobre tus documentos, la respuesta se ciñe más, pero puede saltarse un pasaje, unir dos que hablan de cosas distintas o completar un hueco con lo aprendido. Las tres columnas terminan en el mismo sitio: abrir y leer. La figura no ordena productos concretos, que cambian deprisa.

Con documentos propios aplica una prueba: pide la cita literal y la página de cada afirmación, y coteja. Si la cita no aparece tal cual, desconfía del resto.

### Verificar: de la frase a la prueba

Una respuesta larga no se verifica «en conjunto». Se descompone.

![Secuencia de cinco pasos para convertir una respuesta generada en una afirmación usable: aislar, localizar la fuente, abrirla, cotejar y anotar el veredicto](../../../assets/diagramas/clases/32-04-1.svg)

La secuencia convierte un párrafo en líneas comprobables. Sostiene que el veredicto recae sobre una afirmación concreta y no sobre el texto entero, de modo que un párrafo puede tener dos confirmadas, una corregida y una inexistente. No alcanza para juicios e interpretaciones («fue un edificio decisivo para el barrio»), que no se confirman con un documento: se argumentan.

Aislar significa escribir una cosa por línea. «El mercado se inauguró en tal año, obra de tal arquitecto, y ardió una década después por un fallo eléctrico» son al menos cuatro afirmaciones: inauguración, autoría, incendio y causa. Si las verificas juntas, encontrarás la fecha y darás por buena la causa.

### Triangular sin engañarse

**Triangular** es apoyar una afirmación en fuentes independientes. La palabra importante es independientes. Diez páginas que repiten la misma frase con los mismos errores son una sola fuente copiada diez veces. Hoy parte de ese contenido repetido puede haber sido generado, lo que hace la trampa más frecuente. Busca de dónde toma cada una el dato. Si todas remiten a lo mismo, o a nada, tienes una fuente o ninguna.

Cuando las fuentes independientes discrepan, no promedies. Di que discrepan, explica cuál te parece más sólida y por qué. «Según el acta, las obras se recibieron en marzo; la prensa habla de una inauguración en mayo» es mejor historia que una fecha elegida en silencio.

### El diario de búsqueda

Anota cada búsqueda: fecha, lugar (catálogo, archivo, base), términos, resultados útiles y vacíos. Los vacíos cuentan: «no hay expediente de obra en el archivo municipal para esos años, según respuesta del personal» es un dato. El diario te evita repetir, permite que otra persona compruebe y es la base de una declaración honrada sobre el uso de herramientas.

Guarda las respuestas generadas que usaste como orientación, separadas de tus notas de fuentes. La regla material más útil de la clase es esta: **lo generado nunca vive en la misma carpeta que lo verificado**. Los errores entran en los libros cuando, meses después, ya no sabes si una frase de tus notas salió de un acta o de una conversación.

### Qué hacer con lo que no se verifica

Tienes cuatro salidas. Eliminarlo, que es la correcta para un dato accesorio. Atribuirlo como lo que es: «en el barrio se cuenta que». Dejarlo como pregunta abierta, lo que a menudo es lo más interesante del libro. O seguir buscando, con un plazo. La que no existe es escribirlo en indicativo porque suena bien y sería una pena perderlo.

### Cifras, citas y superlativos: las tres zonas de peligro

No todas las afirmaciones tienen el mismo riesgo. Tres clases merecen que les dediques atención aunque el resto del párrafo te parezca sólido.

Las **cifras** parecen exactas y por eso se creen. Un número de puestos, un coste de obra o un porcentaje generado puede no proceder de ninguna parte. Una cifra necesita además unidad, fecha y definición: «ochenta puestos» puede contar los del interior, los de la calle o las licencias concedidas. Cuando verifiques, copia la cifra con su unidad y con lo que la fuente dice que cuenta. Desconfía de los porcentajes sin base: «creció un tercio» no significa nada si no sabes respecto de qué.

Las **citas textuales** son la zona más delicada. Una frase entre comillas atribuida a una persona afirma que dijo exactamente eso. Una herramienta puede componer una frase con el tono de alguien, y suena mejor que las auténticas porque está hecha a la medida de tu argumento. No publiques entre comillas nada que no hayas visto en el original o en una fuente que lo reproduzca y diga de dónde lo toma. Si solo tienes una paráfrasis, escríbela como paráfrasis. Y si la cita está en otra lengua, anota quién la tradujo.

Los **superlativos y las primicias** («el primer mercado cubierto de la provincia», «la única mujer», «nunca antes») obligan a haber mirado todos los demás casos. Casi nadie lo ha hecho. A menudo el superlativo se origina en un folleto de la época o en el orgullo local y se repite sin examen. Puedes escribir «uno de los primeros que he documentado», que dice lo que sabes, o atribuir la primicia a quien la proclamó.

### Verificar en proporción

Comprobar tiene un coste, y en un libro largo no puedes dedicar una mañana a cada dato. Ordena las afirmaciones por dos preguntas: qué pasa si está mal y cuánto depende de ella lo que dices. Una afirmación que sostiene un capítulo, que afecta a la reputación de alguien, que puede influir en la salud o el dinero de un lector, o que nadie ha publicado antes, exige la mejor fuente disponible y a ser posible dos independientes. Un dato de ambiente, comprobable en una buena obra de referencia, puede resolverse con ella.

La proporción no es permiso para dejar cosas sin mirar. Es un orden de trabajo. Empieza por lo que más daño haría y reserva tiempo para el final, cuando aparecen las afirmaciones que no sabías que estabas haciendo: el pie de una foto, el texto de contraportada, la frase de una entrevista promocional.

### Lo que una herramienta puede hacer con la lista, y lo que no

Es razonable pedirle que te ayude a preparar la verificación: «enumera las afirmaciones comprobables de este párrafo mío, una por línea, sin juzgar si son ciertas». Ahorra tiempo y suele detectar supuestos que se te escaparon, como una relación de causa escondida en un «por eso». Comprueba la lista contra el párrafo, porque puede omitir líneas o añadir alguna que no escribiste.

También puede sugerir qué tipo de fuente resolvería cada línea. Lo que no debes delegar es el veredicto. La columna de veredicto es tuya, se escribe con el documento delante y lleva su localización: obra y página, expediente, fecha del periódico. Si en el espacio del apoyo solo puedes escribir «confirmado», no has confirmado nada que otra persona pueda revisar.

### Cuando las herramientas cambian la web que consultas

Investigas en un entorno donde parte de las páginas pueden haber sido compuestas automáticamente. Algunas señales invitan a la cautela: texto fluido y vacío, ausencia de autor y de fecha, fuentes que no se nombran, el mismo párrafo repetido en sitios sin relación. Ninguna es prueba de generación, y un texto escrito por una persona puede tener todas. No necesitas saber quién lo escribió para aplicar el criterio de siempre: ¿de dónde lo saca y puedo llegar hasta allí? Una página que no permite responder no apoya nada, la haya escrito quien la haya escrito.

Guarda copia o anota la fecha de consulta de las páginas que sí uses, porque pueden cambiar o desaparecer.

### Personas, archivos y permisos

La investigación toca a personas. No entregues a un servicio externo testimonios, cartas familiares ni datos de vivos sin permiso y sin saber qué hará el servicio con ellos. Los archivos tienen además condiciones de reproducción. Y una afirmación falsa sobre una persona identificable, por ejemplo atribuirle el incendio, puede dañar y tener consecuencias legales que dependen de la ley aplicable. En esos puntos, el listón de prueba sube y la consulta a un profesional está justificada.

### Cómo hablar con un archivo después de preguntar a una máquina

Las personas que atienden archivos y bibliotecas son la ayuda que más rinde y la que más se olvida. Llega con preguntas concretas y con lo que ya sabes distinguido de lo que supones: «busco documentos sobre la construcción del mercado; una fuente sin comprobar me da este año y este nombre; no los he confirmado». Di que la pista es generada si lo es. Ahorrarás a quien te ayuda el tiempo de buscar un libro fantasma y evitarás que tu suposición contamine la búsqueda.

Pregunta también por lo que no está: fondos sin catalogar, documentos en otro organismo, colecciones particulares, inventarios en papel. Buena parte de lo que necesita una historia local no está en internet ni, por tanto, en lo que un modelo pudo aprender. Esa ausencia es la razón más fuerte para no confundir la respuesta con el estado del conocimiento.

## Ejemplo guiado

### Caso: los tres párrafos de Tomás

Los datos, nombres y documentos son ficticios. La respuesta recibida decía, resumida:

> «El mercado se inauguró en 1928, proyecto del arquitecto Julián Ferrándiz. Sufrió un incendio en 1941 a causa de un cortocircuito. La vendedora Remedios Alcaraz lideró en 1952 una protesta por las tasas. Véanse: A. Soler, *Mercados de la provincia*; M. Vidal, *Hierro y abastos*…»

**Paso 1: aislar.** Tomás escribe diez líneas: año de inauguración; arquitecto; que hubo incendio; año del incendio; causa; que Remedios Alcaraz existió; que lideró una protesta; año de la protesta; existencia del libro de Soler; existencia del libro de Vidal.

**Paso 2: decidir dónde mirar.** Para la obra, actas de plenos y expediente. Para el incendio, hemeroteca. Para Remedios, padrón accesible según las normas del archivo, prensa y familia. Para los libros, catálogo nacional y biblioteca provincial.

**Paso 3: abrir y cotejar.** Las actas muestran la recepción de la obra en 1931. El plano está firmado por una arquitecta municipal, Pilar Ronda. La prensa confirma un incendio, pero en 1943, y dice que «se desconocen las causas». Una hoja sindical menciona en 1952 una reclamación de vendedoras sin nombrar a nadie. La familia Alcaraz recuerda que la abuela «dio la cara». El libro de Soler no aparece; el de Vidal existe y trata de otra provincia, sin mencionar este mercado.

**Paso 4: veredictos.**

| Afirmación | Veredicto | Apoyo |
| --- | --- | --- |
| Inauguración en 1928 | Corregida: recepción en 1931 | Acta de pleno |
| Arquitecto Ferrándiz | Corregida: firma Pilar Ronda | Plano del expediente |
| Hubo incendio | Confirmada | Prensa |
| Incendio en 1941 | Corregida: 1943 | Prensa |
| Causa eléctrica | Sin verificar; la prensa la desconoce | Ningún documento |
| Remedios Alcaraz existió | Confirmada | Familia y padrón |
| Lideró la protesta | Sin verificar; solo memoria familiar | Testimonio |
| Protesta en 1952 | Confirmada la reclamación | Hoja sindical |
| Libro de Soler | No localizado | Catálogos |
| Libro de Vidal | Existe y no dice nada de esto | Lectura del índice |

**Paso 5: reescribir.** Antes: «El mercado, obra de Julián Ferrándiz, se inauguró en 1928». Después: «El ayuntamiento recibió la obra en 1931, según el acta del pleno; el plano lleva la firma de la arquitecta municipal Pilar Ronda».

Sobre la protesta, Tomás escribe: «En 1952 las vendedoras reclamaron por las tasas. En su familia se recuerda a Remedios Alcaraz como quien dio la cara; no he encontrado un documento que la nombre». La frase es más larga, más honrada y, para un lector, más viva.

Observa el balance. La respuesta acertó en algo importante (hubo incendio, hubo reclamación) y habría llevado al libro cuatro errores y dos referencias inútiles. Su valor estuvo en decirle qué buscar.

### Segundo caso breve: preguntar de otra manera

En una segunda consulta, Tomás no pide hechos. Pide: «¿Con qué nombres podría figurar un mercado cubierto en actas municipales y qué series documentales convendría pedir?». Usa la lista para redactar su solicitud al archivo. No hay nada que verificar antes de usarla, porque el archivo mismo dirá qué existe.

### Cómo quedó la sesión en la declaración

Ficticio. En la nota final de su libro, Tomás escribe: «Usé un asistente de texto para obtener nombres con los que buscar en los archivos y para preparar listas de preguntas. Ningún dato de este libro procede de sus respuestas sin haber sido comprobado en un documento o testimonio identificado. Lo que no pude comprobar aparece atribuido a quien me lo contó». La nota describe un uso, un límite y un método, y cada frase puede contrastarse con su diario de búsqueda. No presume de infalibilidad: puede haber errores de lectura o de transcripción, y dice a quién escribir para corregirlos.

## Práctica

### Taller: diez afirmaciones contra las fuentes

**Materiales.** Un tema que puedas comprobar (local, familiar no sensible o de tu oficio); una herramienta generativa; acceso a catálogos, a una biblioteca o a webs oficiales; una hoja.

**Tiempo.** Unas dos horas y media, quizá en dos días si visitas un archivo.

1. **Preguntas neutras (15 min).** Escribe tres preguntas sin premisas. Pide respuesta con referencias.
2. **Aislar (20 min).** Numera al menos diez afirmaciones comprobables, incluidas dos referencias.
3. **Plan (15 min).** Para cada una, anota qué fuente la resolvería y dónde está.
4. **Buscar y abrir (60 min).** Comprueba existencia y contenido. Lleva el diario de búsqueda.
5. **Veredictos (20 min).** Confirmada, corregida, inexistente o no localizada, o sin verificar; con el apoyo de cada una.
6. **Reescribir (15 min).** Escribe un párrafo de ciento cincuenta palabras usando solo lo confirmado y atribuyendo lo dudoso.
7. **Balance (5 min).** Cuenta cuántas de cada veredicto y escribe qué te habría pasado sin comprobar.

**Entregables.** `contraste-investigacion.md` con la tabla y el párrafo, y `diario-busqueda.md`. Guarda la respuesta original en un archivo aparte, `respuesta-sin-verificar.txt`.

### Si dos personas verifican el mismo párrafo

Cuando trabajes con alguien, haced la descomposición por separado antes de buscar nada. Las diferencias entre las dos listas son instructivas: una persona habrá visto una causa donde la otra vio solo una fecha, o habrá tomado por opinión un dato comprobable. Acordad la lista común, repartid las líneas y revisad cruzado una muestra: cada una abre tres de las fuentes de la otra y comprueba que el pasaje dice lo anotado. No es desconfianza. Es la forma más barata de descubrir que un número se copió mal o que una paráfrasis fue más lejos que el documento. Anotad también las discrepancias que no resolváis, con las dos lecturas, para que quien edite el libro decida sabiendo que existen.

### Qué escribir cuando la respuesta fue útil

Conviene reconocer también los aciertos, porque el objetivo no es demostrar que la herramienta falla. En tu balance, anota qué pista te llevó a un documento que no habrías encontrado solo y cuánto tiempo costó comprobar las que no llevaban a ninguna parte. Con dos o tres investigaciones así tendrás una idea propia, fundada en tu tema y no en la publicidad ni en el miedo, de para qué te sirve consultarla y para qué no. Esa idea puede cambiar de un asunto a otro: donde hay mucho publicado en tu lengua, las orientaciones tienden a ser más útiles que sobre un mercado de barrio del que casi nadie escribió. Trátalo como una hipótesis de trabajo y vuelve a ponerla a prueba en cada proyecto.

## Ejercicios

### 1. Cuenta las afirmaciones

Toma un párrafo generado de ochenta palabras y descomponlo.

**Criterio de aceptación:** cada línea contiene una sola cosa que podría ser falsa por sí sola. **Solución comentada:** fechas, lugares, nombres, relaciones causales y superlativos («el primero», «el mayor») son afirmaciones separadas; los superlativos se olvidan y suelen ser los menos sostenibles.

### 2. Caza la referencia

Pide cinco referencias sobre un asunto muy específico y comprueba cada una en dos niveles.

**Criterio:** para cada una, resultado de existencia y de contenido, con el lugar consultado. **Pista:** buscar solo el título en un buscador general no basta; usa un catálogo.

### 3. Primaria para qué

Para tres documentos de tu tema, di para qué pregunta son primarios y para cuál no.

**Criterio:** al menos un documento cambia de categoría según la pregunta. **Pista:** piensa en quién lo escribió, cuándo y qué podía saber.

### 4. Pregunta inducida

Formula la misma cuestión con premisa («¿por qué fue provocado?») y sin ella. Compara.

**Criterio:** describes la diferencia observada o dices que no la hubo, sin generalizar de una prueba. **Pista:** abre conversaciones separadas para que una no condicione la otra.

### 5. La frase honrada

Reescribe tres afirmaciones sin verificar de modo que puedan publicarse sin engañar.

**Criterio:** el lector sabe quién lo dice y qué falta. **Solución comentada:** «se dice» sin sujeto es débil; «la familia recuerda» o «una hoja sindical afirma» permiten juzgar.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Citar libros que no existen | La forma de la referencia parece garantía | Comprobar existencia y contenido antes de anotarla |
| Encontrar el libro y darlo por bueno | Alivio al ver que existe | Abrirlo y localizar el pasaje |
| Contar copias como confirmaciones | Se confunde cantidad con independencia | Rastrear de dónde toma cada una el dato |
| Pedir a la herramienta que se verifique | Parece un segundo control | Verificar fuera |
| Mezclar notas generadas y verificadas | Comodidad | Carpetas separadas y etiqueta de origen |
| Preguntar confirmando lo que se quiere oír | Premisa dentro de la pregunta | Reformular en neutro |
| Escribir en indicativo lo dudoso | No querer perder la anécdota | Atribuir o dejar como pregunta |

El error más grave es el segundo. Quien descubre que hay referencias inventadas aprende a buscar en el catálogo, y muchos se detienen allí. Pero una obra real con un contenido atribuido falsamente supera esa comprobación y llega a imprenta con aspecto impecable. La regla es simple y laboriosa: no se cita lo que no se ha visto.

El de mezclar carpetas es el más silencioso. No duele el día que ocurre; aparece cuando ya no puedes reconstruir de dónde vino una frase y tienes que elegir entre borrarla o volver a investigar.

## Autoevaluación

**1. ¿Por qué una respuesta generada no es una fuente aunque acierte?**

<details><summary>Respuesta</summary>

Porque otra persona no puede localizarla ni rastrear de dónde sale cada frase, y puede variar. El acierto se establece con una fuente, no la sustituye.

</details>

**2. ¿Cuáles son los dos niveles de comprobación de una referencia?**

<details><summary>Respuesta</summary>

Que la obra exista con esos datos y que contenga lo que se le atribuye, con ese alcance.

</details>

**3. ¿«No localizado» equivale a «inexistente»?**

<details><summary>Respuesta</summary>

No. Algunas publicaciones locales no están catalogadas. Pero mientras no se localice y se lea, no se puede citar.

</details>

**4. Cinco webs dan la misma fecha con la misma redacción. ¿Cuántas fuentes tienes?**

<details><summary>Respuesta</summary>

Probablemente una, o ninguna si no dicen de dónde viene. La repetición no es independencia.

</details>

**5. ¿Qué usos de la herramienta tienen poco riesgo en investigación?**

<details><summary>Respuesta</summary>

Los que no introducen su salida en la obra y se comprueban enseguida: términos de búsqueda, tipos de documentos posibles, preguntas y ayuda para leer un texto que luego se coteja.

</details>

**6. ¿Qué mejora y qué no la búsqueda conectada?**

<details><summary>Respuesta</summary>

Aporta enlaces y reduce la invención sin base. No garantiza que la frase corresponda a la página, ni que la página sea fiable o independiente.

</details>

**7. ¿Qué haces con una anécdota valiosa sin documento?**

<details><summary>Respuesta</summary>

Atribuirla a quien la cuenta, dejarla como pregunta abierta o seguir buscando. No afirmarla como hecho.

</details>

**8. ¿Para qué sirve anotar las búsquedas sin resultados?**

<details><summary>Respuesta</summary>

Para no repetirlas, para que otra persona sepa qué se consultó y para poder decir con honradez que no se halló documentación.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Fuente primaria | primary source | Documento o testimonio cercano al hecho que se estudia. |
| Fuente secundaria | secondary source | Obra que analiza o interpreta fuentes primarias. |
| Fuente terciaria | tertiary source | Síntesis de referencia sobre lo ya estudiado. |
| Referencia fabricada | fabricated citation | Cita de una obra inexistente o con datos inventados. |
| Triangulación | triangulation | Apoyo de una afirmación en fuentes independientes. |
| DOI | digital object identifier | Identificador persistente de un objeto digital, habitual en artículos. |
| Diario de búsqueda | search log | Registro de qué se buscó, dónde, cuándo y con qué resultado. |
| Atribución | attribution | Indicación de quién sostiene una afirmación. |
| Premisa inducida | leading question | Suposición incluida en la pregunta que orienta la respuesta. |

## Evidencia y criterio de aceptación

El artefacto es `contraste-investigacion.md`: un informe que contrasta diez afirmaciones de una IA con fuentes primarias y señala las inexistentes.

Lista de verificación:

- Hay al menos diez afirmaciones aisladas, numeradas.
- Cada una tiene veredicto y apoyo localizable.
- Las referencias se comprobaron en existencia y contenido.
- Lo no localizado se distingue de lo desmentido.
- El diario de búsqueda permite repetir el trabajo.
- El párrafo final no afirma nada sin verificar.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Descomposición | Párrafos enteros con un veredicto | Una afirmación por línea | Incluye causas y superlativos |
| Fuentes | Páginas sin origen | Fuentes identificadas y abiertas | Primarias donde el peso lo exige, con discrepancias explicadas |
| Honradez | Oculta vacíos | Los marca | Propone cómo resolverlos |

## Límites

La clase enseña a no confundir una respuesta con una prueba. No sustituye la formación en historia, periodismo o documentación, ni la crítica de fuentes en profundidad, que se trabaja en el bloque de Investigación y documentación.

No todo es verificable. Hay hechos sin rastro y archivos perdidos. Reconocerlo forma parte del resultado. Los criterios de prueba varían entre disciplinas y géneros: una memoria personal admite el recuerdo como recuerdo; un reportaje exige confirmación independiente.

Las capacidades de búsqueda y de cita de los productos cambian deprisa. No asumas que una función se comporta igual que la última vez. Sobre acceso: no todo el mundo puede desplazarse a un archivo; muchos atienden consultas por correo o teléfono, y pedir copias accesibles es legítimo.

Sobre derechos y privacidad, cita con brevedad, respeta las condiciones de reproducción y no entregues a terceros testimonios que te confiaron. Nada de esto es asesoría legal.

### ¿Puedo citar la herramienta en la bibliografía?

Como apoyo de un hecho, no. Si la respuesta es objeto de tu estudio o la regla que te aplica exige declarar el uso, se describe con fecha, producto e instrucción en una nota o en la declaración.

### ¿Y si el tema es tan pequeño que no hay fuentes secundarias?

Entonces tu trabajo es precisamente crear la primera. Apóyate en documentos y testimonios identificados, di lo que no consta y conserva tu diario para quien venga después.

## Fuentes

- Crossref, documentación de la interfaz REST API. Qué respalda: que los metadatos depositados con DOI pueden consultarse públicamente para comprobar referencias (oficial, consultada el 2026-12-26).
- NIST, página oficial del *AI Risk Management Framework*. Qué respalda: la atención a la fiabilidad y al contexto de uso de los sistemas (oficial, consultada el 2026-12-26).
- Wayne C. Booth, Gregory G. Colomb, Joseph M. Williams y otros, *The Craft of Research*. Qué respalda: el paso de la pregunta a la evidencia y el uso de fuentes primarias y secundarias (sugerida, no consultada en esta versión).
- Umberto Eco, *Cómo se hace una tesis*. Qué respalda: la disciplina de citar solo lo consultado y distinguir lo visto de segunda mano (sugerida, no consultada en esta versión).
- Craig Silverman (ed.), *Verification Handbook*. Qué respalda: métodos de verificación de contenidos y de rastreo de origen (sugerida, no consultada en esta versión).
- UNESCO, Recomendación sobre la ética de la inteligencia artificial, 2021. Qué respalda: la supervisión humana y la transparencia (oficial, consultada el 2026-12-26).

## Conexiones y siguiente paso

La verificación se desarrolla en Alucinaciones y fact-checking. El bloque de Investigación y documentación profundiza en preguntas, tipos de fuente, catálogos y archivos, y Bibliotecología, catalogación y preservación explica cómo se describen las obras que buscas. El diario de hoy alimenta Registro de procedencia de intervenciones.

El siguiente paso es Consistencia con IA. Cambia la dirección de la mirada: en lugar de preguntar si algo es cierto en el mundo, preguntarás si tu texto se contradice a sí mismo, que es una tarea donde la herramienta tiene el material delante y, aun así, hay que vigilarla.

---

<div align="center">

**[← Clase 32.03](../../32/03/README.md) · [📘 Bloque 32](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 32.05 →](../../32/05/README.md)**

[⏮ Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [Bloque 33 ⏭](../../../partes/33-investigacion-y-documentacion.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
