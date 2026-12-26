<div align="center">

# 📗 Clase 32.06 — Análisis semántico con IA

**Bloque 32 · IA aplicada al ecosistema editorial · clase 6 de 26**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 32.05](../../32/05/README.md) · [📘 Bloque 32](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 32.07 →](../../32/07/README.md)**

[⏮ Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [Bloque 33 ⏭](../../../partes/33-investigacion-y-documentacion.md)

</div>

---

**Roles que más usan esta parte:** [Especialista en IA editorial](../../../roles/especialista-ia-editorial.md)

## Antes de empezar

Vienes de Consistencia con IA, donde comparabas datos puntuales que se pueden señalar con el dedo. Ahora vas a preguntar cosas menos tangibles: de qué trata cada parte, qué ideas vuelven, quiénes y qué aparecen, con qué tono, cómo se encadena un argumento. Traes también de la lectura crítica una distinción que conviene refrescar: una cosa es el asunto de un pasaje y otra lo que ese pasaje hace, como plantear un problema, ilustrarlo, objetar o concluir.

El caso es inventado. Rafael Montes tiene un ensayo de diez capítulos sobre el agua en las ciudades. Su editora le dice: «Siento que me cuentas lo mismo tres veces, pero no sé dónde». Rafael no lo ve: para él cada capítulo tiene su motivo. Pide a un asistente que agrupe los capítulos por temas y recibe cinco grupos con nombres convincentes. El capítulo sobre fuentes públicas y el de tuberías aparecen juntos bajo «infraestructura». Los capítulos cuatro y ocho, que cuentan casi la misma historia de un embalse con palabras distintas, quedan en grupos diferentes.

El artefacto de la clase es `mapa-tematico.md`: un mapa de un texto generado con ayuda de IA y contrastado con tu propia lectura humana.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Distinguir tema, entidad, tono, función y argumento, y pedirlos por separado.
2. Preparar un texto en unidades estables y citables.
3. Explicar por qué una agrupación depende del criterio, de la instrucción y del modelo.
4. Obtener un mapa temático y comprobarlo abriendo los pasajes.
5. Detectar repeticiones que comparten idea aunque no compartan palabras, y falsas repeticiones que comparten palabras y no idea.
6. Comparar el mapa generado con una lectura humana hecha antes y explicar las diferencias.
7. Convertir el análisis en decisiones de edición sin tratarlo como veredicto.

## Por qué importa

Quien escribe un libro largo conoce cada pasaje por la razón que lo llevó a escribirlo, y esa memoria le impide ver que dos razones distintas produjeron el mismo efecto en el lector. Quien edita necesita una vista de conjunto que la lectura lineal da con esfuerzo: dónde se concentra un asunto, dónde desaparece, qué promesa del primer capítulo no se cumple.

Un modelo puede producir esa vista en minutos. La producirá siempre, sea buena o mala, con etiquetas limpias y grupos equilibrados, y ahí está el peligro: un mapa ordenado convence aunque no corresponda al territorio. Además, el análisis se usa a veces para decidir sobre textos ajenos, por ejemplo para clasificar originales recibidos, y entonces un error de clasificación afecta a personas.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Segmentación | Define la unidad que se compara | Cambiar el corte cambia el resultado |
| Etiquetado | Asigna categorías a cada unidad | Depende de la lista y de la instrucción |
| Agrupación | Reúne por parecido | El parecido puede ser de tema, palabras o forma |
| Entidades | Nombra personas, lugares, organismos | Ayuda a índices; confunde homónimos |
| Tono | Clasifica actitud aparente | La ironía y la cita lo desorientan |
| Contraste humano | Abre los pasajes y discute | Convierte la hipótesis en juicio |

## La idea, paso a paso

### Qué significa analizar el sentido

Llamamos aquí **análisis semántico** a examinar de qué trata un texto y cómo se relacionan sus partes por su significado, no solo por sus palabras. Es un nombre amplio que reúne tareas distintas. Conviene pedirlas una a una porque fallan de modos distintos.

- **Extracción de temas:** de qué asuntos habla cada parte.
- **Reconocimiento de entidades:** qué personas, lugares, instituciones, obras y fechas se nombran.
- **Análisis de tono o actitud:** si un pasaje elogia, lamenta, ironiza, advierte.
- **Estructura argumentativa:** qué se afirma, qué lo apoya, qué se objeta y qué se concluye.
- **Similitud y agrupación:** qué pasajes se parecen y forman familias.

Ninguna de estas tareas tiene una respuesta única como la suma de dos números. Dos lectoras expertas pueden etiquetar de modo distinto el mismo párrafo y ambas tener razón según para qué etiquetan. Eso no significa que cualquier etiqueta valga: decir que un capítulo sobre tuberías trata de astronomía es falso. Entre lo claramente falso y lo discutible hay una franja amplia donde el propósito decide.

### Primero, para qué

Antes de pedir nada, escribe la pregunta editorial. «¿Dónde repito?», «¿qué capítulo no encaja con la promesa de la introducción?», «¿qué nombres deben ir al índice?», «¿en qué orden entenderá esto alguien que no sabe nada?». Cada una pide un análisis distinto.

Sin pregunta, obtendrás una descripción general que se parece al índice que ya tienes, con sinónimos. Con pregunta, puedes juzgar si el resultado sirve: ¿me señaló una repetición que puedo comprobar o me devolvió los títulos de capítulo con otras palabras?

### La unidad que se compara

Para analizar hay que cortar. La **segmentación** es la división del texto en unidades: capítulos, secciones, párrafos. La unidad decide lo que se puede ver. Con capítulos enteros, un asunto que ocupa tres párrafos queda diluido bajo la etiqueta dominante. Con párrafos, aparecen repeticiones finas, pero muchos párrafos solo se entienden junto a los vecinos y se etiquetan mal.

Numera las unidades y no cambies la numeración durante el análisis: 4.03 es el tercer párrafo del capítulo cuatro. Así cada afirmación del mapa remite a un sitio que puedes abrir. Si la herramienta dice «el agua como bien común aparece en varios capítulos», no tienes nada; si dice «4.03, 4.07 y 8.02», puedes mirar.

Segmentar por número fijo de caracteres, que es lo que hacen algunos procedimientos automáticos, puede partir un argumento por la mitad. Cuando puedas, corta por las unidades que el texto ya tiene.

### Cómo agrupa una máquina

Sin fórmulas: muchos sistemas representan cada pasaje como una lista de números que recoge regularidades de su significado aprendido, de modo que pasajes parecidos quedan cerca. A esa representación se le llama en inglés *embedding*. Otros productos sencillamente piden al modelo de lenguaje que lea y agrupe.

En ambos casos el parecido es el que el sistema aprendió, no el que tú necesitas. Puede juntar por vocabulario (dos pasajes con «presa», «caudal» y «hectómetros»), por registro (dos anécdotas en primera persona) o por tema. No suele decirte cuál usó, y si le preguntas, la explicación es otra salida generada que puede ser plausible y no corresponder al proceso.

![Comparación entre compartir vocabulario, compartir tema y cumplir la misma función, tres motivos distintos para juntar dos pasajes](../../../assets/diagramas/clases/32-06-2.svg)

La comparación separa tres motivos por los que dos pasajes pueden parecer lo mismo. Sostiene que antes de cortar una «repetición» hay que saber en qué se parecen. Las categorías se solapan en la práctica, y no sirven para casos en que dos pasajes comparten las tres cosas a propósito, como un estribillo estructural.

### El resultado depende de cómo se pide

Repite una petición cambiando algo y observa. Pide «cinco temas» y obtendrás cinco, aunque el libro tenga tres o nueve: el número lo pusiste tú. Ofrece una lista cerrada de categorías y todo entrará en ella, incluso lo que no encaja. Deja la lista abierta y aparecerán etiquetas distintas en cada ejecución, a veces sinónimas. Cambia el orden de los capítulos y puede cambiar qué se considera central.

Esto no invalida la herramienta. Te obliga a tratar cada mapa como **un** mapa. Una práctica sencilla: haz tres ejecuciones con variaciones pequeñas y marca qué se mantiene. Lo que aparece las tres veces merece atención; lo que solo aparece una es una sugerencia débil. La estabilidad tampoco prueba la verdad: un sesgo puede repetirse con toda constancia.

Incluye siempre una salida para lo que no encaja: «si un pasaje no pertenece claramente a ningún grupo, ponlo en "sin grupo" y explica por qué». Esa bolsa suele contener lo más interesante del libro.

### Temas y argumentos no son lo mismo

Un mapa temático dice que los capítulos cuatro y ocho hablan de embalses. No dice que ambos sostienen la misma conclusión ni con las mismas pruebas. Para eso pide la **estructura del argumento**: para cada capítulo, la afirmación principal en una frase, las razones, los ejemplos y la objeción que atiende, cada una con su referencia.

Esta tabla es la que descubre la repetición de Rafael: dos capítulos con la frase principal «las obras grandes aplazan el problema del consumo», ilustradas con historias distintas. También descubre lo contrario: capítulos con la misma etiqueta que defienden cosas opuestas sin que el libro lo reconozca.

Desconfía de las afirmaciones principales demasiado limpias. El modelo tiende a resumir con una tesis clara incluso lo que no la tiene. Si un capítulo tuyo recibe una tesis que no reconoces, puede ser un error del análisis o un aviso: quizá el capítulo no dice lo que creías. La única forma de saberlo es releerlo.

### Entidades: útiles y traicioneras

El reconocimiento de entidades ayuda a preparar índices onomásticos, a detectar variantes de nombres y a comprobar que cada institución se presenta antes de abreviarla. Sus fallos típicos: unir dos personas con el mismo apellido, separar a una persona nombrada de dos maneras, tomar un nombre de calle por una persona, pasar por alto las menciones indirectas («el ingeniero», «aquella alcaldesa»).

Un índice no es una lista de apariciones. Un índice útil distingue menciones de paso de tratamientos sustanciales y agrupa bajo conceptos que quizá no se nombran nunca. Esa selección es trabajo editorial, con la lista automática como materia prima.

### Tono y actitud

Clasificar el tono como «positivo», «negativo» o «neutro» sirve poco para un libro. La ironía, la cita de una opinión que se va a rebatir, el elogio envenenado o la ternura hacia algo lamentable desorientan la clasificación. Si el dato te importa, pide categorías propias y con ejemplos («explica», «denuncia», «recuerda», «bromea») y exige la frase que justifica cada etiqueta.

Nunca conviertas el tono detectado en una puntuación de calidad. Un capítulo «negativo» puede ser el mejor del libro.

### La lectura humana, antes

Haz tu mapa antes de ver el de la máquina. Después de verlo, es casi imposible no organizar la memoria según sus grupos. Basta con una hora: por cada capítulo, una frase con lo que afirma y dos o tres palabras de asunto, y una lista de las repeticiones que sospechas.

Mejor aún si quien lo hace no es el autor. Una lectora que no sabe por qué escribiste cada capítulo agrupa por efecto, que es lo que te interesa.

![Secuencia de cinco pasos: lectura humana previa, segmentación del texto, etiquetado, agrupación y contraste entre el mapa generado y la lectura propia](../../../assets/diagramas/clases/32-06-1.svg)

La secuencia coloca la lectura propia antes de la primera salida y el contraste al final. Sostiene que el mapa generado vale como segunda opinión, y que el resultado del trabajo son las diferencias explicadas, no el mapa. Deja de funcionar si el contraste se limita a mirar los dos cuadros sin abrir los pasajes, porque entonces se comparan etiquetas y no textos.

### Las diferencias son el hallazgo

Al comparar encontrarás cuatro situaciones. Coincidís en un grupo: probablemente está claro en el texto. La máquina ve un parecido que tú no: abre los pasajes; puede ser superficial o puede ser la repetición que no veías. Tú ves uno que ella no: suele ser un parecido de argumento o de función con vocabulario distinto. Discrepáis en la etiqueta: piensa qué etiqueta le sirve al lector.

No resuelvas por mayoría ni por autoridad. La pregunta es qué muestran los pasajes. Y anota los casos en que la máquina acertó contra tu lectura, porque ahí está su aportación, igual que los casos en que se equivocó, porque dicen dónde no fiarte.

### De mapa a decisión

Detectada una repetición, decide con el lector delante.

![Matriz que cruza si un pasaje repetido aporta algo nuevo con si el lector necesita que se le recuerde, para decidir entre conservar, fundir o cortar](../../../assets/diagramas/clases/32-06-3.svg)

El cuadro cruza novedad y necesidad de recuerdo. Sostiene que no toda repetición se corta: a veces es desarrollo y a veces es un apoyo para quien lee por capítulos sueltos. No reemplaza la lectura en contexto, porque fundir dos pasajes rompe transiciones, referencias posteriores y a veces el ritmo.

Las decisiones de estructura se verifican releyendo de corrido. Un mapa puede quedar impecable y el libro peor.

### Visualizaciones que persuaden

Algunas herramientas dibujan nubes, redes o mapas de colores. La distancia entre dos puntos en un dibujo que reduce muchas dimensiones a dos puede no significar lo que parece, y el tamaño de una palabra en una nube mide frecuencia, no importancia. Usa los dibujos para hacer preguntas y responde siempre en los pasajes. Si vas a publicar una figura así, explica cómo se hizo y qué no muestra.

### Usos con consecuencias para otros

Analizar tu libro es una cosa. Usar el mismo análisis para ordenar los originales que llegan a una editorial es otra. Un clasificador puede favorecer temas y formas de escribir que se parecen a lo que aprendió y relegar los demás, sin que nadie lo decida. Si se usa, debe ser como ayuda para repartir lecturas y no para rechazar, con revisión humana real, muestra de control y posibilidad de reconsiderar. Las obligaciones legales sobre decisiones automatizadas dependen de la ley aplicable y requieren asesoría.

### Escribir las categorías antes de etiquetar

Cuando el análisis importa, no dejes las categorías al azar de cada ejecución. Escribe un pequeño **libro de códigos**: el nombre de cada etiqueta, qué incluye, qué excluye y un ejemplo de cada cosa. Para el ensayo de Rafael, la etiqueta «demanda» incluye pasajes sobre cuánta agua se usa y por qué; excluye los que hablan de cuánta se trae; un ejemplo dentro es el párrafo sobre el riego de jardines y un ejemplo fuera, el de la altura de la presa.

El libro de códigos tiene tres efectos. Obliga a decidir qué te interesa antes de que la herramienta lo decida por ti. Permite que dos personas etiqueten lo mismo y comparen. Y convierte la discusión sobre un grupo en una discusión sobre una definición, que se puede corregir. Si la herramienta etiqueta con tu libro y falla en una categoría de forma repetida, a menudo la definición es ambigua también para una persona.

Probarlo es sencillo: etiqueta tú diez unidades, pide que etiquete las mismas con las mismas definiciones y mira las que difieren. No hace falta una estadística para aprender de cinco desacuerdos leídos con calma. Si vas a sacar conclusiones generales o publicar el resultado como estudio, entonces sí necesitas medir el acuerdo con un método reconocido y una muestra suficiente, y asesorarte.

### Lo que no está: analizar ausencias

Un mapa muestra lo que aparece. Muchas de las preguntas editoriales importantes son sobre lo que falta: la introducción promete hablar de las zonas rurales y no hay ningún pasaje; un ensayo sobre el agua en las ciudades no menciona nunca a quienes no tienen conexión; un manual explica cómo instalar y no cómo deshacer la instalación.

Una herramienta no descubre ausencias por sí sola, porque no sabe qué esperabas. Dale la lista de promesas: extrae de tu introducción y de tu índice cada cosa anunciada y pide, para cada una, las unidades donde se cumple, con cita, o la respuesta «no la encuentro». Comprueba las dos clases de respuesta. Un «sí» puede apoyarse en una mención de pasada que no cumple la promesa, y un «no la encuentro» puede deberse a que el asunto se trata con otras palabras.

También puedes preguntar qué esperaría un lector concreto y no encuentra. Las sugerencias tenderán a lo habitual en libros parecidos, así que trátalas como preguntas. Decidir que algo queda fuera es legítimo; lo que conviene evitar es que quede fuera sin haberlo decidido, o anunciado y no cumplido.

### Orden y dependencias

Otra pregunta que el mapa temático no responde es si el orden permite entender. Para eso interesa la **dependencia**: qué pasaje necesita que antes se haya explicado algo. Pide, unidad por unidad, los términos y supuestos que se usan sin definirse allí, y dónde se definen. Cualquier término usado antes de su definición es un candidato a moverse o a glosarse.

Esta lista es larga y tiene ruido: muchas palabras no necesitan definición para tu lector. Filtra con la persona a la que escribes en mente. Lo que queda suele señalar un capítulo que daba por sabido lo que explicaba el siguiente, un fallo frecuente en quien ha reordenado capítulos varias veces.

### El análisis como espejo y sus deformaciones

Un resumen o un mapa generado de tu libro es, en cierto modo, una lectura rápida hecha por alguien sin contexto. Puede servir para anticipar qué se lleva un lector con prisa. Pero tiene deformaciones conocidas que conviene esperar: tiende a suavizar las posiciones tajantes, a presentar como equilibrado lo que tomaba partido, a dar más peso a lo que aparece en encabezados y primeras frases, y a completar con generalidades los huecos. Trata estas como hipótesis que compruebas en tu material, no como leyes: pide el resumen de un capítulo cuya tesis conozcas bien y mira qué cambió.

Si tu libro defiende algo incómodo y el resumen dice que «explora distintas perspectivas», no asumas que el texto es tibio. Abre el capítulo y busca la frase donde tomas posición. Si no la encuentras, el resumen acertó sin querer.

### Contar también es analizar

Antes de recurrir a un modelo, mira lo que puedes contar con herramientas simples y exactas. La frecuencia de un término por capítulo, la longitud de las secciones, el número de veces que aparece cada nombre o el lugar donde una palabra clave desaparece son datos que no dependen de interpretación. No dicen qué significa el texto, pero sí dónde mirar.

La combinación es útil: el conteo señala que «demanda» no aparece en los tres primeros capítulos; la lectura decide si eso es un problema o si el asunto está presente con otras palabras. La respuesta generada entra después, para proponer pasajes que hablan de consumo sin usar el término. Cada instrumento cubre un hueco del otro, y ninguno decide solo.

### Confidencialidad y registro

El análisis suele requerir el texto completo. Valen las mismas cautelas de la clase anterior: condiciones del servicio, permiso, y alternativa local cuando haga falta. Registra instrucción, versión del texto, fecha y ejecuciones. Un mapa sin esos datos no se puede repetir ni discutir.

## Ejemplo guiado

### Caso 1: los dos embalses de Rafael

El libro, los capítulos y los resultados son ficticios.

**Paso 1: pregunta.** «¿Dónde sostengo dos veces lo mismo?»

**Paso 2: lectura propia.** Rafael escribe una frase por capítulo. Para el cuatro pone «historia del embalse del norte»; para el ocho, «por qué fallan las soluciones de ingeniería». Al obligarse a poner una frase que afirme algo, el cuatro le cuesta: descubre que lo definía por su asunto y no por lo que sostiene.

**Paso 3: primer análisis abierto.** Pide cinco grupos temáticos. Obtiene el mapa que ya conoces, con los capítulos cuatro y ocho separados: «memoria del territorio» y «gestión técnica».

**Paso 4: cambiar lo que se pide.** Segmenta por párrafos numerados y pide, para cada capítulo, afirmación principal, razones y ejemplos, con referencias, sin agrupar todavía.

> Capítulo 4. Afirma: la obra del embalse alivió la sequía por poco tiempo porque la ciudad aumentó su consumo (4.11, 4.14).
> Capítulo 8. Afirma: ampliar la oferta de agua sin tocar la demanda pospone la escasez (8.02, 8.09).

**Paso 5: abrir.** Rafael lee los cuatro párrafos. Dicen lo que el resumen indica. El cuatro lo cuenta con la historia de un pueblo; el ocho, con cifras generales.

**Paso 6: decidir.** El capítulo ocho no aporta una afirmación nueva, pero sí las cifras. Decide que el cuatro cuente la historia y establezca la idea, y que el ocho empiece con una frase de enlace y pase a lo que nadie había dicho: quién paga la ampliación. Dos párrafos se funden en el cuatro.

| Diferencia | Máquina | Rafael | Tras abrir |
| --- | --- | --- | --- |
| Caps. 4 y 8 | Grupos distintos | Distintos | Misma afirmación |
| Fuentes y tuberías | Mismo grupo | Distintos | Comparten vocabulario; funciones distintas |
| Cap. 6, crónica de un barrio | «Desigualdad» | «Memoria» | Sirve a ambas; se anuncia al principio |
| Párrafo 2.05 | Sin grupo | No visto | Digresión que se corta |

Fíjate: la repetición no apareció en el primer mapa. Apareció al pedir afirmaciones en lugar de temas. Y ninguno de los dos, máquina o autor, la había visto en la primera pasada.

### Caso 2: tres ejecuciones

Ficticio. Para comprobar estabilidad, Rafael pide tres veces grupos sobre el mismo archivo, cambiando el orden de los capítulos. En las tres, los capítulos de fuentes públicas quedan juntos. El capítulo seis cambia de grupo cada vez. Rafael no concluye que uno sea cierto: concluye que el seis está haciendo dos cosas y que el lector tampoco sabrá cuál, así que reescribe su primer párrafo.

### Caso 3: la promesa de la introducción

Ficticio. La introducción de Rafael anuncia tres cosas: cómo llega el agua, quién decide sobre ella y qué puede hacer un vecino. Extrae las tres promesas y pide las unidades donde se cumplen. La primera recibe decenas de referencias. La segunda, ocho, casi todas en el capítulo nueve. Para la tercera, la herramienta cita cuatro párrafos.

Rafael los abre. Tres son frases del tipo «la ciudadanía tiene un papel», sin decir cuál. Solo uno describe una acción concreta, la asistencia a una audiencia de tarifas. El análisis había contado menciones como cumplimiento. La decisión es editorial: o escribe el capítulo que prometió, o cambia la promesa. Elige añadir una sección al final del capítulo nueve con tres acciones que conoce de primera mano y retira de la introducción la frase más ambiciosa.

En su archivo de decisiones anota que la herramienta señaló los sitios y que el juicio de que no bastaban fue suyo, después de leerlos.

### Lo que el caso evita

Si Rafael hubiera dado por buena la respuesta «la tercera promesa se cumple en cuatro párrafos», habría publicado un libro que anuncia algo que no entrega, y los primeros en notarlo habrían sido sus lectores.

## Práctica

### Taller: un mapa y su contraste

**Materiales.** Un texto propio de al menos tres mil palabras con varias secciones; hoja de cálculo; herramienta generativa opcional y sus condiciones revisadas.

**Tiempo.** Unas dos horas y media.

1. **Pregunta (10 min).** Escribe qué quieres averiguar.
2. **Segmentar (20 min).** Numera las unidades.
3. **Mapa propio (40 min).** Una afirmación y hasta tres asuntos por unidad o sección, más repeticiones sospechadas.
4. **Mapa generado (25 min).** Pide por separado afirmaciones con referencias y luego grupos, con categoría «sin grupo».
5. **Estabilidad (15 min).** Repite dos veces con un cambio pequeño.
6. **Contraste (30 min).** Tabla de diferencias; abre los pasajes y resuelve.
7. **Decisiones (10 min).** Tres cambios propuestos o tres razones para no cambiar.

**Entregable.** `mapa-tematico.md` con ambos mapas, la tabla de diferencias y las decisiones. Guarda las salidas completas en `salidas-analisis.txt`.

Si no puedes usar una herramienta, pide a otra persona que haga el segundo mapa sin ver el tuyo; el contraste funciona igual.

### Cómo presentar el mapa a quien tiene que decidir

Un mapa de cuarenta filas no ayuda a una autora ni a una editora si llega sin orden. Preséntalo en una página con tres bloques. El primero dice qué pregunta se hizo, qué versión del texto se analizó y cómo: cuántas ejecuciones, con qué categorías y qué parte fue lectura humana. El segundo recoge como máximo cinco hallazgos, cada uno con sus pasajes, lo que se observó al abrirlos y la decisión que se propone. El tercero enumera lo que el análisis no puede decir, por ejemplo si el ritmo mejora con el cambio o si un lector concreto se perderá.

Redacta los hallazgos como observaciones sobre el texto y no como resultados de una máquina. «Los párrafos 4.11 y 8.02 sostienen la misma idea» se puede comprobar y discutir; «el sistema detectó un noventa por ciento de similitud» invita a creer en una cifra cuyo significado nadie en la mesa sabrá explicar. Si una herramienta ofrece puntuaciones de parecido, úsalas para ordenar qué mirar primero y no las traslades al informe como si midieran redundancia. Dos frases pueden puntuar alto por compartir forma y bajo aunque repitan una tesis.

Incluye siempre los desacuerdos que quedaron abiertos. Puede que la editora vea como repetición lo que la autora considera un eco deliberado. El mapa no lo resuelve; les da los dos pasajes uno al lado del otro, que es exactamente lo que faltaba cuando la queja era «siento que me repites».

### Cuándo dejar de analizar

El análisis produce material sin fin: siempre cabe otra agrupación. Pon un criterio de parada antes de empezar, por ejemplo tres preguntas y dos ejecuciones por cada una. Cuando las nuevas salidas solo cambien los nombres de los grupos, ya has visto lo que podían enseñarte. Lo que queda es releer el libro con los cambios hechos, que es la única prueba de que la estructura funciona para alguien que no tiene el mapa delante.

### Señales de que el mapa está inventando orden

Desconfía cuando todos los grupos tienen un tamaño parecido sin que tú lo pidieras, cuando las etiquetas son tan amplias que cualquier párrafo cabría en varias («sociedad», «reflexiones», «retos») o cuando una referencia citada no contiene el asunto de su grupo. Haz una prueba inversa: toma tres unidades al azar, oculta su etiqueta y clasifícalas tú con los nombres de los grupos. Si no sabes dónde ponerlas, las categorías no distinguen nada y conviene redefinirlas antes de sacar conclusiones sobre el libro.

## Ejercicios

### 1. Tema, función y afirmación

Para tres párrafos, escribe el asunto, lo que hacen y lo que afirman.

**Criterio de aceptación:** las tres respuestas son distintas en cada párrafo. **Solución comentada:** un párrafo narrativo puede no afirmar nada de modo explícito; anótalo así antes de inventarle una tesis.

### 2. Misma palabra, otra idea

Encuentra en un texto dos pasajes con vocabulario común y sentido opuesto o independiente.

**Criterio:** los citas y explicas por qué no deben agruparse. **Pista:** busca un concepto que primero defiendes y después matizas.

### 3. La lista cerrada

Clasifica diez párrafos con cuatro categorías fijas y luego con categorías libres.

**Criterio:** señalas qué se forzó en la primera versión. **Pista:** mira los casos donde dudaste entre dos.

### 4. Índice a partir de entidades

Obtén o compila las entidades de un capítulo y conviértelas en un índice de ocho entradas.

**Criterio:** hay al menos una entrada de concepto que no aparece literalmente y una mención descartada con razón. **Pista:** piensa qué buscaría el lector al volver al libro.

### 5. Explica una discrepancia

Toma un punto donde tu mapa y el otro difieran y argumenta cada posición.

**Criterio:** ambas se apoyan en frases citadas y la decisión dice a qué lector sirve. **Solución comentada:** «la máquina se equivocó» no es una explicación; di qué rasgo del pasaje la pudo orientar, marcándolo como suposición.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Tratar los grupos como la estructura real | Etiquetas limpias convencen | Abrir pasajes y repetir con variaciones |
| Mapa que repite el índice | No hay pregunta editorial | Escribirla y pedir afirmaciones |
| Grupos sin referencias | No se segmentó ni se numeró | Exigir unidades citables |
| Siempre salen cinco temas | El número iba en la petición | Pedir sin número y admitir «sin grupo» |
| Cortar por parecido de palabras | Confundir vocabulario con idea | Comparar afirmaciones |
| Mirar primero el mapa generado | Prisa | Hacer antes la lectura propia |
| Usar el tono como nota de calidad | Una etiqueta parece medida | Leer el pasaje y juzgar su función |

El error más grave es cortar o fundir capítulos a partir de un mapa sin releer. El coste no es solo un párrafo perdido: se rompen referencias, desaparece un ejemplo que sostenía algo tres capítulos después y el autor descubre el daño en pruebas.

El segundo es dejar que el análisis decida el orden de lectura de originales ajenos como si fuera neutral. No lo es, y quien queda al final de la cola no sabe que hubo una cola.

### Registro mínimo del análisis

Anota en una tabla corta cada ejecución: versión del archivo, instrucción copiada, categorías ofrecidas, fecha, producto y qué salida guardaste. Añade una columna de observaciones con lo que comprobaste y lo que no. Dentro de unos meses, cuando el libro haya cambiado, sabrás a qué texto se refería cada conclusión y podrás repetir la misma pregunta sobre la versión nueva para ver si la repetición desapareció de verdad o solo cambió de capítulo.

## Autoevaluación

**1. ¿Por qué pedir afirmaciones puede descubrir lo que los temas ocultan?**

<details><summary>Respuesta</summary>

Porque dos pasajes pueden tratar asuntos con etiquetas distintas y sostener lo mismo, o compartir etiqueta y sostener cosas opuestas.

</details>

**2. ¿Qué consecuencia tiene pedir un número fijo de temas?**

<details><summary>Respuesta</summary>

La salida se ajusta a ese número, aunque el texto tenga más o menos. La cifra refleja la petición y no el libro.

</details>

**3. ¿Qué demuestra que un grupo aparezca en tres ejecuciones?**

<details><summary>Respuesta</summary>

Que es estable ante esas variaciones y merece atención. No demuestra que sea correcto, porque un sesgo también puede repetirse.

</details>

**4. ¿Por qué hacer el mapa humano antes?**

<details><summary>Respuesta</summary>

Para evitar que las categorías generadas anclen la lectura y para tener algo independiente con que contrastar.

</details>

**5. ¿Vale como prueba la explicación que da el modelo sobre por qué agrupó algo?**

<details><summary>Respuesta</summary>

No. Es otra salida generada que puede sonar razonable sin reflejar el proceso. Se juzga el grupo leyendo los pasajes.

</details>

**6. ¿Cuándo conviene conservar una repetición?**

<details><summary>Respuesta</summary>

Cuando aporta desarrollo nuevo o cuando el lector necesita el recordatorio, por distancia o porque el libro se consulta por partes.

</details>

**7. Nombra dos fallos típicos del reconocimiento de entidades.**

<details><summary>Respuesta</summary>

Unir personas distintas con el mismo nombre y separar a una misma persona nombrada de dos formas. También omitir menciones indirectas.

</details>

**8. ¿Qué precaución exige clasificar originales ajenos?**

<details><summary>Respuesta</summary>

No rechazar por el resultado automático, mantener lectura humana con capacidad de cambiar el orden y revisar muestras, además de comprobar las obligaciones aplicables.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Análisis semántico | semantic analysis | Examen de qué trata un texto y cómo se relacionan sus partes por su sentido. |
| Segmentación | segmentation | División del texto en unidades estables para analizarlo. |
| Entidad | named entity | Persona, lugar, organismo, obra o fecha identificable. |
| Representación vectorial | embedding | Lista de números que sitúa pasajes parecidos cerca unos de otros. |
| Agrupación | clustering | Reunión de unidades según un criterio de parecido. |
| Modelado de temas | topic modeling | Familia de métodos que buscan asuntos recurrentes en un conjunto de textos. |
| Función de un pasaje | rhetorical function | Lo que hace en el conjunto: plantear, ilustrar, objetar, concluir. |
| Estabilidad | stability | Grado en que un resultado se mantiene al repetir con cambios pequeños. |
| Mapa temático | thematic map | Representación de qué asuntos aparecen, dónde y cómo se relacionan. |

## Evidencia y criterio de aceptación

El artefacto es `mapa-tematico.md`: un mapa temático de un texto generado con IA y contrastado con una lectura humana.

Lista de verificación:

- La pregunta editorial está escrita.
- El mapa humano es anterior al generado.
- Cada grupo remite a unidades numeradas.
- Se repitió el análisis y se anotó qué cambió.
- Las diferencias se resolvieron abriendo los pasajes.
- Hay decisiones de edición con su razón, o la razón de no cambiar.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Mapa | Lista de etiquetas | Grupos con referencias | Distingue tema, función y afirmación |
| Contraste | Se acepta o se rechaza en bloque | Diferencias revisadas | Explica qué puede haber orientado cada lectura |
| Decisión | No hay | Cambios razonados | Prevé efectos sobre el resto del libro |

## Límites

El análisis de esta clase es cualitativo y de oficio. No enseña a construir ni evaluar métodos estadísticos de modelado de temas, ni a medir el acuerdo entre etiquetadores de forma formal; si vas a publicar resultados como investigación, necesitas esa formación.

El rendimiento puede ser desigual entre lenguas, variedades y géneros. La poesía, el teatro y la prosa experimental resisten las etiquetas. Las representaciones aprendidas arrastran asociaciones de sus datos, asunto que trata la clase Sesgos y representación en modelos.

En accesibilidad, un mapa dibujado con colores y posiciones debe acompañarse de una tabla o descripción que diga lo mismo, porque no todo el mundo puede leer el dibujo. Y no entregues a un servicio externo textos que no tengas permiso para compartir.

### ¿Sirve para escribir la contraportada?

Puede recordarte asuntos que olvidaste mencionar. La contraportada, sin embargo, promete una experiencia a un lector, y eso no sale de una lista de temas.

### ¿Y para comparar mi libro con otros?

Requiere tener legítimamente los otros textos y permiso para procesarlos. No pegues obras ajenas completas en un servicio externo para compararlas.

## Fuentes

- David M. Blei, Andrew Y. Ng y Michael I. Jordan, «Latent Dirichlet Allocation», *Journal of Machine Learning Research*, 2003. Qué respalda: un método conocido de modelado de temas (sugerida, no consultada en esta versión).
- Nils Reimers e Iryna Gurevych, «Sentence-BERT», 2019. Qué respalda: la representación de frases para comparar su similitud (sugerida, no consultada en esta versión).
- Franco Moretti, *Graphs, Maps, Trees*. Qué respalda: el uso de mapas y gráficos como instrumentos de lectura que requieren interpretación (sugerida, no consultada en esta versión).
- NIST, página oficial del *AI Risk Management Framework*. Qué respalda: evaluar un sistema según su contexto y sus riesgos (oficial, consultada el 2026-12-26).
- UNESCO, Recomendación sobre la ética de la inteligencia artificial, 2021. Qué respalda: la supervisión humana en usos que afectan a personas (oficial, consultada el 2026-12-26).

## Conexiones y siguiente paso

Este trabajo prolonga Lectura crítica y comprensión y se apoya en Consistencia con IA. La medición de si un análisis es bueno se retoma en Evaluación y métricas de calidad editorial con IA, y el uso de clasificadores sobre personas en Sesgos y representación en modelos.

El siguiente paso es Corrección asistida. Vuelves al nivel de la frase, donde la herramienta propone cambios concretos sobre tus palabras y cada aceptación o rechazo deja una decisión que tendrás que poder justificar ante una norma.

---

<div align="center">

**[← Clase 32.05](../../32/05/README.md) · [📘 Bloque 32](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 32.07 →](../../32/07/README.md)**

[⏮ Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [Bloque 33 ⏭](../../../partes/33-investigacion-y-documentacion.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
