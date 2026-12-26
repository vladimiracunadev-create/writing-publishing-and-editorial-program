<div align="center">

# 📗 Clase 28.18 — Indicadores bibliométricos y su crítica

**Bloque 28 · Publicación científica y editorial académica · clase 18 de 30**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 28.17](../../28/17/README.md) · [📘 Bloque 28](../../../partes/28-publicacion-cientifica-y-editorial-academica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 28.19 →](../../28/19/README.md)**

[⏮ Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [Bloque 29 ⏭](../../../partes/29-revistas-y-publicaciones-seriadas.md)

</div>

---

**Roles que más usan esta parte:** [Divulgador/a científico](../../../roles/divulgador-cientifico.md) · [Editor/a académico y científico](../../../roles/editor-academico-cientifico.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md)

## Antes de empezar

En Indexación: Scopus, Web of Science, DOAJ, SciELO, Redalyc viste que algunas bases registran qué trabajos citan a cuáles. A partir de esos registros se calculan cifras que pasan de la tabla de una empresa a la conversación de un departamento, y de ahí a las decisiones sobre quién recibe un contrato.

El caso conductor es ficticio. En la facultad de Tomasa Quilodrán se discute una nueva norma de evaluación: «se valorará el factor de impacto de la revista». Tomasa acaba de publicar en *Cuadernos de Cuencas*, una revista inventada sin ese indicador. Un colega, Efraín Huilcapán, que trabaja en biología celular, tiene artículos en revistas con cifras mucho mayores. El decano pide a Ximena Antilef, editora técnica y miembro del comité, una nota que explique qué miden esas cifras y qué no.

Aprenderás cómo se calculan los indicadores más conocidos, por qué un mismo número significa cosas distintas en campos distintos, qué críticas han recibido y cómo escribir sobre ellos sin idolatrarlos ni despreciarlos. Producirás un análisis de tres indicadores de una revista con sus límites y una nota crítica.

La matemática es sencilla: divisiones, conteos y un par de definiciones. Lo difícil es el juicio.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar qué cuenta una cita y por qué no equivale a calidad.
2. Calcular e interpretar el factor de impacto, con su ventana y sus límites.
3. Calcular el índice h de un conjunto pequeño de datos y decir qué esconde.
4. Reconocer otros indicadores de revista y de artículo y las alternativas.
5. Identificar sesgos de disciplina, de lengua, de antigüedad y de tipo de documento.
6. Describir formas de manipulación y señales que las sugieren sin acusar sin prueba.
7. Redactar una nota que use indicadores como contexto y nunca como sentencia sobre una persona.

## Por qué importa

Una cifra es cómoda. Permite comparar en un instante lo que requiere horas de lectura, parece objetiva y evita discutir. Por eso se usa para decidir asuntos serios. El problema es que la comodidad no garantiza pertinencia: un número puede ser exacto y contestar a una pregunta que nadie hizo.

Quien trabaja en edición académica se encuentra con estas cifras todo el tiempo: en la portada de una revista, en la carta de un autor, en la política de una institución. Saber leerlas protege a los autores, a la revista y a las decisiones que se toman. Y como editor o editora, además, tienes la tentación de mejorar tus propios números con prácticas que dañan la integridad.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Cita | Registro de que un trabajo menciona otro | Es el ladrillo de casi todo indicador |
| Factor de impacto | Promedio de citas por artículo citable en una ventana | Se usa mucho fuera de su propósito |
| Índice h | Combina cantidad y citas de una persona | Depende de la edad y del campo |
| Normalización | Comparar con lo esperado en un campo | Reduce, no elimina, sesgos |
| Uso responsable | Juicio experto apoyado, no sustituido | Protege carreras y diversidad |

## La idea, paso a paso

### Qué es una cita

Cuando un artículo menciona otro en su lista de referencias, una base de citas registra un enlace. La suma de enlaces que recibe un trabajo es su número de citas en esa base. Parece simple, y hay varias cosas escondidas.

Primero, depende de la **base**: cada una cubre distintas revistas, libros y lenguas, así que el mismo artículo puede tener cifras diferentes en cada una. Segundo, una cita no dice **por qué** se citó. Se puede citar para apoyarse, para criticar, para mencionar un antecedente de pasada o por cortesía. Un trabajo muy refutado puede acumular muchas. Tercero, las citas llegan con **tiempo**: un artículo de hace un mes tendrá pocas sin que eso diga nada sobre él.

**Ejemplo.** Un artículo presenta un método equivocado y veinte trabajos lo citan para advertirlo. Su contador sube. Quien mira solo el número verá influencia; quien lee las citas verá una advertencia.

**Contraejemplo.** Un estudio muy útil para agricultores de una cuenca puede leerse, aplicarse y cambiar prácticas sin generar casi citas académicas, porque sus usuarios no publican artículos. Su efecto existe y el indicador no lo ve.

### Las distribuciones antes que los promedios

Antes de mirar indicadores con nombre, conviene entender la forma que suelen tener los datos de citas. Imagina veinte artículos. Si las citas se repartieran de manera pareja, cada uno tendría una cantidad parecida y el promedio describiría bien a cualquiera. En la práctica es raro. Suele haber unos pocos trabajos muy citados, un grupo con pocas citas y bastantes sin ninguna.

Ante una forma así, hay tres resúmenes que dicen cosas distintas. El **promedio** suma todo y divide, y se deja arrastrar por los valores altos. La **mediana** es el valor del medio y describe mejor al caso típico. La **proporción de artículos sin citas** muestra cuántos quedan fuera de la conversación en la ventana elegida. Ninguno basta solo; juntos dan una imagen honrada, y además cuestan muy poco de calcular.

Por eso, cuando alguien presenta una sola cifra, la pregunta útil es: ¿cómo se distribuye lo que se promedia? Si no lo sabe, pide los datos o declara que no se puede concluir mucho. Y ten presente que la ventana importa: dos años pueden favorecer a campos rápidos y perjudicar a los lentos, donde un trabajo alcanza su mayor uso mucho después.

### El factor de impacto

El **factor de impacto** (en inglés, *Journal Impact Factor*) es un indicador de revista publicado por Clarivate en sus Journal Citation Reports. En su forma clásica, para un año dado se divide el número de citas recibidas ese año por lo que la revista publicó en los dos años anteriores, entre el número de elementos citables publicados en esos dos años. Los elementos citables son artículos y revisiones.

Un ejemplo inventado. Una revista publicó 40 artículos citables en 2023 y 60 en 2024. En 2025, los trabajos de 2023 y 2024 recibieron 250 citas. El cociente es 250 entre 100, es decir, 2,5. Ese número dice que, en promedio, hubo dos citas y media por artículo citable en esa ventana.

Observa lo que no dice. No dice que cada artículo recibiera dos citas y media. Las distribuciones de citas suelen ser muy desiguales: unos pocos trabajos concentran muchas y la mayoría recibe pocas o ninguna. Si de los 100 artículos del ejemplo, cinco reciben 150 de las 250 citas, los otros 95 se reparten 100. El promedio de 2,5 no describe al artículo típico.

Hay además un detalle técnico que se discute: en el numerador pueden contarse citas a materiales, como editoriales o cartas, que no entran en el denominador. Eso puede inflar el cociente. Desde la edición de 2025, con datos de 2024, Clarivate dejó de contar las citas desde y hacia artículos retractados para este indicador, según su comunicación. Los cálculos y sus reglas cambian: verifica la guía vigente.

Cada base de revistas que publica este indicador cubre solo las suyas. Que una revista no tenga factor de impacto no dice que sea mala: dice que no está en ese cálculo.

### Otros indicadores de revista

**CiteScore** es un indicador de Scopus que usa una ventana de cuatro años: citas recibidas en un periodo de cuatro años por los documentos publicados en ese periodo, divididas por el número de documentos. La definición exacta y los tipos de documento incluidos conviene verificarlos en la documentación de Scopus, porque se han modificado. Como usa otra ventana y otra base, sus cifras no se comparan directamente con el factor de impacto.

Existen además indicadores que ponderan según de dónde viene la cita, como **SJR**, y otros que ajustan según las costumbres de citación del campo, como **SNIP**. Intentan corregir defectos reales, con supuestos que también conviene entender. No es necesario que sepas sus fórmulas para preguntar: ¿qué se corrige y cómo?

Los **cuartiles** dividen las revistas de una categoría en cuatro grupos según un indicador. Una revista puede estar en el primer cuartil en una categoría y en el tercero en otra. Decir «revista Q1» sin decir en qué categoría, año y base es una afirmación incompleta.

### El índice h

En 2005 el físico Jorge Hirsch propuso el **índice h** para resumir la producción de una persona. Una persona tiene índice h si h de sus trabajos han recibido al menos h citas cada uno y el resto no supera h.

Calculemos con datos inventados. Una investigadora tiene trabajos con 30, 18, 12, 6, 4, 2, 1 y 0 citas. Ordenados de mayor a menor, comparamos la posición con las citas: posición 1, 30 citas; posición 2, 18; posición 3, 12; posición 4, 6; posición 5, 4. En la posición 4 las citas (6) todavía son al menos 4; en la 5 las citas (4) ya no llegan a 5. El índice h es 4.

Mira lo que se pierde. El artículo de 30 citas y uno de 4 cuentan de forma parecida para el índice: que el primero tenga 30 o 3000 no lo cambia. Tampoco distingue quién hizo el trabajo principal en una autoría de veinte personas. Y crece con los años, porque una cita no se borra: comparar el índice de alguien con veinte años de carrera con el de alguien con tres es comparar tiempos.

### Lo que un indicador de revista sí puede informar

Sería un error concluir que no sirve para nada. Una cifra de revista puede ayudar a una biblioteca a priorizar suscripciones junto con el uso local, a una editora a observar si su publicación circula más que antes entre otras de la base, o a un comité a detectar un cambio brusco que merece explicación. En cada caso se trata de describir el comportamiento de un conjunto y de hacerse preguntas, no de dictar sentencias.

Para *Cuadernos de Cuencas*, que no está en las bases que calculan estas cifras, tiene más sentido mirar otras señales: quién envía artículos, desde dónde se descargan, qué trabajos locales citan los suyos, si organismos regionales usan sus resultados en informes. Son datos parciales y cada uno tiene sesgos, pero responden mejor a las preguntas de una revista que sirve a una comunidad concreta. Construir un registro propio y honrado, con su método escrito, es más útil que perseguir un número ajeno.

La regla de fondo es declarar siempre qué se mide, con qué fuente y qué se deja fuera. Una cifra sin esas tres cosas es una opinión disfrazada de dato.

### Por qué no se comparan campos distintos

Cada comunidad cita a su manera. En unas, los artículos tienen largas listas y las citas llegan pronto; en otras, las listas son cortas, los trabajos tardan años en ser citados y los libros pesan más que los artículos. Los equipos también varían de tamaño.

Para Tomasa y Efraín esto es decisivo. Una revista con un indicador de 10 en biología celular y otra con 1 en estudios de cuencas regionales no dicen que la primera sea diez veces mejor. Pueden reflejar comunidades de tamaño, ritmo y costumbre distintos. Comparar esos números directamente es como comparar pesos en unidades diferentes.

La **normalización por campo** compara las citas de un trabajo con las esperadas en trabajos del mismo campo, año y tipo. Mejora la comparación, pero depende de cómo se definan los campos: una investigación interdisciplinaria puede caer en una categoría que no le corresponde y parecer baja o alta por ello.

### Citas de libros, datos y contribuciones que no son artículos

Buena parte de lo que las personas aportan no cabe en la contabilidad de artículos. Un libro puede tardar años en ser citado y circular por bibliotecas que ninguna base revisa. Un conjunto de datos, un programa, una traducción, un informe para un municipio, la dirección de una tesis o el trabajo de edición de un volumen colectivo son contribuciones reales que un contador de citas apenas ve. Si la evaluación solo cuenta lo que las bases cuentan, empuja a las personas a abandonar lo demás.

Por eso algunas evaluaciones piden que cada persona presente unas pocas contribuciones, elegidas por ella, con una explicación de su importancia y de su papel. Es más trabajo para quien evalúa, pero permite ver lo que un número oculta. El riesgo es que un relato bien escrito pese más que el trabajo; se reduce pidiendo evidencia concreta para cada afirmación, como un enlace al producto, una constancia de uso o una descripción verificable de la contribución.

En la autoría de muchas personas, conviene además saber qué hizo cada una. Existen clasificaciones de roles de contribución que algunas revistas piden declarar; ayudan a no atribuir a todos lo mismo ni a la primera persona todo.

### Sesgos

Los sesgos conocidos incluyen la **lengua** (las bases cubren mejor el inglés), la **región**, el **tipo de documento** (las revisiones tienden a recibir más citas que los estudios originales, así que una revista que publica muchas sube), la **antigüedad**, el **tamaño de la comunidad** y el **género** y otras desigualdades en las prácticas de citación, documentadas en parte por estudios y debatidas en su magnitud. Ninguno se arregla con más decimales.

### Métricas de artículo y alternativas

Se puede contar citas por artículo, lo que evita atribuir a cada uno el promedio de su revista. También existen **métricas alternativas** que registran menciones en medios, redes, documentos de políticas o descargas. Muestran atención, que no es lo mismo que calidad: un artículo con un título sorprendente puede circular mucho por las razones equivocadas.

Las descargas miden uso de una plataforma, pueden incluir máquinas y no se comparan bien entre sitios. Los datos de uso, sin embargo, pueden ser muy útiles para una revista que quiere saber si la leen.

### La responsabilidad de quien edita

La presión por mejorar indicadores llega también a las revistas. Algunas decisiones son legítimas: publicar trabajos de calidad, mejorar metadatos para que se encuentren, facilitar el acceso abierto, atender con seriedad a autores y revisores, cumplir los plazos. Todas pueden aumentar el uso y las citas como consecuencia de servir mejor.

Otras son atajos. Rechazar estudios sólidos porque su tema cita poco, inclinar la revista hacia revisiones para subir el promedio, pedir a autores que citen artículos de la casa, encadenar editoriales llenas de autocitas o retrasar la publicación de ciertos artículos para que caigan en una ventana favorable. Algunas de estas prácticas pueden no estar prohibidas expresamente en todas partes, y aun así alteran lo que la revista es y lo que dice medir. Un comité puede adoptar una regla sencilla: cualquier cambio de política editorial debe poder explicarse con razones científicas o de servicio a los lectores, sin mencionar el indicador. Si no puede, conviene no adoptarlo.

### Cuando la medida se vuelve meta

![Ciclo de cuatro momentos: se mide, se premia la cifra, las personas la persiguen y la cifra deja de reflejar lo que medía](../../../assets/diagramas/clases/28-18-3.svg)

El ciclo muestra cómo un indicador puede dejar de medir lo que medía cuando se premia. Sostiene que el efecto no requiere mala fe de cada persona: basta con que las reglas recompensen la cifra. Deja de ser inevitable si las decisiones combinan información de distinto tipo y si se vigilan las distorsiones.

Las formas de manipulación incluyen la autocitación excesiva, los acuerdos entre revistas o grupos para citarse, los editores o revisores que exigen citar trabajos sin razón científica, la fragmentación de un estudio en varios artículos para multiplicar cifras y la publicación preferente de revisiones. Algunas bases han suspendido indicadores de revistas con patrones anómalos de citación. Una señal no es una prueba: una revista pequeña de un tema muy especializado puede citarse mucho a sí misma por razones legítimas. Investiga antes de concluir.

### Tiempo, edad de los trabajos y comparaciones justas

Las citas se acumulan, así que la antigüedad influye en casi cualquier conteo. Un artículo de hace seis años ha tenido más oportunidades que uno del año pasado. Comparar dos trabajos sin fijar la ventana favorece al viejo; comparar dos personas sin considerar los años de trayectoria, interrupciones por enfermedad, cuidados o cambios de país favorece a quien tuvo una trayectoria continua.

La comparación justa fija el periodo, el tipo de documento y el campo, y aun así conviene leer con cautela los grupos pequeños: con pocos casos, un solo trabajo muy citado cambia todo. Cuando los números son tan pequeños, una tabla comparativa de cifras transmite una precisión que no existe. En esos casos es preferible describir: qué se publicó, dónde, con quién y con qué efecto observable.

### El uso responsable

Dos documentos son referencia frecuente. La **Declaración de San Francisco sobre la Evaluación de la Investigación**, de 2012, conocida como DORA, recomienda no usar indicadores de revista como el factor de impacto como sustituto de la calidad de artículos individuales ni para decidir contratación, promoción o financiación. El **Manifiesto de Leiden**, publicado en 2015, propone principios para usar métricas con criterio, entre ellos que la evaluación cuantitativa apoye el juicio experto, que se tengan en cuenta las diferencias de campo y que los datos sean transparentes. Existen iniciativas posteriores para reformar la evaluación; su alcance y adhesión cambian.

![Tres columnas que comparan los indicadores de revista, de artículo y de persona, con lo que resumen y la conclusión que no permiten](../../../assets/diagramas/clases/28-18-1.svg)

La comparación ordena las medidas por nivel. Sostiene que cada número responde a una pregunta sobre su nivel y no sobre los de abajo o arriba. Deja de valer si se trata como regla sin excepciones: hay comparaciones de conjunto que pueden informar políticas, siempre con cautela.

### Preguntas antes de usar un número

![Cinco preguntas en secuencia para interpretar un número: qué cuenta, en qué ventana, contra quién, qué distorsiona y para qué decisión](../../../assets/diagramas/clases/28-18-2.svg)

El flujo ofrece un filtro. Sostiene que el orden obliga a definir antes de juzgar. Deja de valer como garantía: responder las cinco preguntas no convierte un indicador mal elegido en bueno.

### Leer lo que dice una portada

Las revistas y las personas presentan sus cifras de muchas maneras. Con las preguntas anteriores puedes traducir cada frase. «Factor de impacto 3,2» exige saber de qué año y de qué fuente. «Cuartil 2» necesita la categoría y la base. «Más de diez mil lecturas» pide saber qué cuenta como lectura y si las máquinas fueron descontadas. «Índice h de la revista» requiere la ventana y la base, porque se calcula también para revistas y cambia con ambas.

Cuando una revista desconocida exhibe un «factor» con decimales muy precisos y nombre parecido a uno conocido, pregunta quién lo calcula y con qué datos. Si no hay respuesta verificable, el número es decoración o algo peor. Volverás a este punto en la clase sobre integridad.

Para escribir tu propia portada, usa la misma vara: informa lo verificable, con fuente y año, y prefiere describir el proceso de evaluación, los plazos reales y el alcance, que son cosas que un autor puede usar para decidir.

### Segundo caso: la carta de un autor

Todo es ficticio. Un autor escribe a *Cuadernos*: «Necesito que mi artículo tenga impacto. ¿Qué indicador tiene su revista y cuándo aparecerán mis citas?». Ximena responde sin adornos. La revista no figura en las bases que calculan factor de impacto, así que no puede ofrecer uno. Las citas dependen de quién lea y escriba sobre el tema y del tiempo que tarde, algo que nadie puede prometer. Sí puede decirle qué hace la revista para que el artículo se encuentre: metadatos completos, acceso abierto, identificadores y envío a los directorios en que está. Y le ofrece algo más útil: ideas para difundir el resultado a quienes podrían usarlo, como organismos de la cuenca y docentes.

La respuesta puede no gustar, pero permite al autor decidir con información. Si necesita un indicador concreto por las reglas de su institución, debe saberlo ahora y no después de publicar.

### Cómo presentar cifras sin engañar

Cuando una cifra deba aparecer en un informe, sea de un comité, de una biblioteca o de la propia revista, preséntala de modo que nadie pueda malentenderla. Incluye junto al número su fuente, el año, la ventana y la categoría. Evita decimales que sugieren una exactitud que el dato no tiene. Muestra la distribución o, al menos, la mediana junto al promedio. No ordenes personas en una lista de mejor a peor por un solo valor, porque las diferencias pequeñas parecen grandes y las posiciones se recuerdan más que las advertencias.

Las figuras merecen la misma prudencia que viste en la clase sobre figuras y tablas: ejes completos, unidades y ninguna escala que exagere. Y conviene escribir una frase final que diga qué no puede concluirse. No es una fórmula defensiva; es información que protege a la persona que leerá el informe sin conocer el método.

## Ejemplo guiado

Todos los datos de esta sección son ficticios. Ximena prepara la nota para el decano.

**Paso 1: la pregunta.** El decano quiere saber si puede usar el factor de impacto para evaluar a los profesores. Ximena reformula: ¿qué queremos saber de cada persona? Si es la calidad de sus trabajos, hay que leerlos.

**Paso 2: los casos.** Efraín tiene artículos en una revista con factor 8. Tomasa, en *Cuadernos*, sin factor. Ximena muestra con un ejemplo que dentro de una revista con factor 8 puede haber artículos con cero citas.

**Paso 3: la distribución.** Presenta una revista inventada con 20 artículos y estas citas: 40, 25, 3, 2, 2, 1, 1, 1, 1, 1, y diez con cero. La suma es 77; el promedio es 3,85; el valor central, el del medio de la lista ordenada, es 0,5. Un promedio de casi cuatro describe muy mal a un artículo típico.

**Paso 4: el campo.** Compara con cuidado: la biología celular y los estudios de cuencas regionales citan a ritmos distintos. No usa la diferencia de factores como diferencia de calidad.

**Paso 5: la recomendación.** Escribe:

> Los indicadores de revista pueden describir la circulación de una publicación en una base determinada, pero no permiten concluir sobre un artículo ni sobre una persona. Proponemos que la evaluación lea una selección de trabajos elegida por cada docente, considere contribuciones distintas del artículo (datos, informes técnicos, docencia, transferencia) y, si usa cifras, las informe con su fuente, fecha y campo, sin fijar umbrales automáticos.

**Antes y después.** La norma original decía «se valorará el factor de impacto». La nueva versión no prohíbe los números; los pone donde pueden ayudar y quita donde dañarían. El decano pregunta cómo se hará en la práctica, que es la pregunta correcta: hace falta más tiempo de lectura y criterios escritos. Ximena no lo oculta.

### Tercer caso: un salto que pide explicación

Una revista ficticia de la región ve cómo su indicador casi se duplica en un año. El comité quiere anunciarlo. Antes, alguien mira de dónde vienen las citas: la mitad procede de tres artículos de un mismo número especial de otra revista, que la cita en bloque. No prueba nada por sí mismo; un número especial sobre el mismo tema puede citar mucho con razones legítimas. El comité lee las citas, comprueba que responden al argumento y pregunta a los editores del especial. Con la explicación en la mano decide anunciar el dato con el contexto, o no anunciarlo si la explicación no convence. La clave es que la cifra abrió una pregunta, y la respuesta salió de leer.

## Práctica

**Taller: tres indicadores de una revista.** Duración orientativa: tres horas.

**Materiales.** Una revista real con indicadores públicos o los datos inventados de esta clase; acceso, si lo tienes, a las páginas de la base que los publica; una hoja de cálculo.

**Pasos.**

1. (20 minutos) Elige la revista y escribe qué decisión se tomaría con los datos.
2. (50 minutos) Recoge tres indicadores, con fuente, año y fecha de consulta. Si no tienes acceso, calcula los tuyos a partir de una lista inventada de artículos y citas, y declara que son ficticios.
3. (40 minutos) Calcula a mano el promedio, la mediana y el índice h de una lista de veinte artículos en `calculos.csv`.
4. (30 minutos) Para cada indicador, anota en `analisis.md` qué cuenta, qué ventana usa, qué no ve y qué puede distorsionarlo.
5. (30 minutos) Escribe `nota-critica.md` de una página para un lector no especialista.
6. (10 minutos) Pide a otra persona que diga qué concluiría. Si concluye algo sobre una persona, reescribe.

**Entregables.** `calculos.csv`, `analisis.md` y `nota-critica.md`.

**Extensión opcional.** Repite los cálculos quitando el artículo más citado y anota cuánto cambian el promedio, la mediana y el índice h. La comparación muestra con claridad qué medidas dependen de un solo caso. Guarda el resultado junto a `calculos.csv` y añade dos líneas a la nota crítica sobre lo que aprendiste.

Antes de entregar, haz una comprobación cruzada: rehaz un cálculo por un camino distinto, por ejemplo ordenando a mano la lista y contando posiciones, y compara con lo que dio la hoja de cálculo. Un error de ordenación altera el índice h y la mediana sin que se note a simple vista.

## Ejercicios

**1. Promedio y mediana (básico).** Calcula ambos para la lista 12, 9, 3, 1, 0, 0, 0. *Criterio:* explicas cuál describe mejor lo típico. *Solución comentada:* el promedio es 25 entre 7, cerca de 3,6; la mediana es 1. La mayoría está lejos del promedio.

**2. Índice h (básico).** Calcula h para 10, 8, 5, 4, 3, 0. *Criterio:* muestras la comparación por posición. *Solución comentada:* posición 4 con 4 citas cumple, posición 5 con 3 no: h es 4.

**3. Dos campos (intermedio).** Inventa dos revistas de campos con ritmos distintos y explica por qué sus cifras no se comparan. *Criterio:* mencionas tamaño, ventana y costumbres. *Pista:* piensa cuándo llegan las primeras citas.

**4. Señales de distorsión (intermedio).** Dada una tabla inventada con autocitas muy altas, propón qué revisar. *Criterio:* distingues explicación legítima de sospechosa y no acusas. *Solución comentada:* revisar temas, tamaño del área y si las citas aportan.

**5. Reescribir una norma (avanzado).** Reformula «se premiará publicar en Q1» con criterios que respeten diversidad. *Criterio:* dice qué se evalúa, quién y con qué evidencia. *Pista:* añade lectura cualitativa y contribuciones distintas.

**6. Política de la revista (avanzado).** Redacta las reglas internas para evitar manipular citas: autocitas, peticiones de revisores y editoriales. *Criterio:* dice qué se prohíbe, cómo se detecta y a quién se avisa. *Solución comentada:* exigir justificación a cualquier cita pedida por editor o revisor es una medida simple.

Comparte la nota con alguien que no trabaje en investigación y pregúntale qué le queda claro. Si piensa que un número alto significa que el trabajo es bueno, todavía falta explicar la diferencia entre ser citado y ser correcto. Si piensa que ningún número sirve, falta explicar para qué sí pueden usarse. La nota acertada deja a la persona en el medio, con preguntas concretas que hacer la próxima vez que le muestren una cifra, y con la idea de que leer el trabajo sigue siendo parte de cualquier juicio serio.

Guarda además, junto al documento, la fecha de la nota: dentro de un año las cifras y las reglas habrán cambiado.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| «Artículo de impacto 8» | Se atribuye el promedio de la revista | Informa las citas del artículo y su contexto |
| Comparar personas de campos distintos | Se ignora la costumbre de citar | No compares sin normalización y juicio |
| Cifras sin fecha ni base | Se copia de una web | Anota fuente, año y consulta |
| Índice h como resumen de calidad | Se olvida edad y coautoría | Lee trabajos y contexto |
| Acusación por autocitas | Se confunde señal con prueba | Investiga antes de concluir |
| Menciones en redes como mérito | Se confunde atención con calidad | Di qué es la métrica |
| Editor que pide citar la revista | Deseo de subir el indicador | Prohíbelo y exige razón científica |

El error más grave es decidir la vida profesional de alguien con un promedio calculado sobre otros artículos. No es un error técnico menor: es una injusticia que se reviste de objetividad. El segundo es reemplazar un número por otro y creer resuelto el problema. Cambiar factor de impacto por índice h mantiene la tentación de no leer.

Una forma de prevenir estos errores es escribir siempre la frase completa: qué indicador, de qué fuente, de qué año, para qué categoría y con qué límite. Si la frase no cabe, probablemente la conclusión que querías sacar tampoco cabe en el número.

## Autoevaluación

**1. ¿Qué mide el factor de impacto?**

<details><summary>Respuesta</summary>

El promedio, en un año, de citas recibidas por los elementos de una revista de los dos años anteriores, dividido por sus elementos citables.

</details>

**2. ¿Por qué no describe al artículo típico?**

<details><summary>Respuesta</summary>

Porque las citas se distribuyen de forma muy desigual y unos pocos trabajos elevan el promedio.

</details>

**3. ¿Qué índice h tiene alguien con 5, 5, 5, 5, 5?**

<details><summary>Respuesta</summary>

Cinco trabajos con al menos cinco citas: h es 5.

</details>

**4. ¿Qué recomienda DORA sobre indicadores de revista?**

<details><summary>Respuesta</summary>

No usarlos como sustituto de la calidad de artículos ni para decidir contratación, promoción o financiación.

</details>

**5. ¿Qué es la normalización por campo?**

<details><summary>Respuesta</summary>

Comparar las citas con lo esperado para trabajos del mismo campo, año y tipo, con la limitación de cómo se definan los campos.

</details>

**6. ¿Qué dicen las métricas alternativas?**

<details><summary>Respuesta</summary>

Muestran atención en distintos canales; no prueban calidad ni exactitud.

</details>

**7. ¿Qué harías si un revisor pide citar cinco trabajos suyos sin razón?**

<details><summary>Respuesta</summary>

Avisar al editor, que no debe imponerlos sin justificación científica y debe revisar la conducta.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Cita | citation | Registro de que un trabajo menciona otro |
| Factor de impacto | Journal Impact Factor | Cociente de citas sobre elementos citables en dos años |
| CiteScore | CiteScore | Indicador de Scopus con ventana de cuatro años |
| Índice h | h-index | Número h de trabajos con al menos h citas |
| Cuartil | quartile | Uno de cuatro grupos ordenados por un indicador |
| Mediana | median | Valor central de una lista ordenada |
| Normalización | field normalization | Comparación con lo esperado en el campo |
| Métrica alternativa | altmetric | Medida de atención fuera de las citas |
| Autocita | self-citation | Cita a trabajos propios o de la misma revista |
| Evaluación cualitativa | qualitative assessment | Juicio basado en la lectura del trabajo |

## Evidencia y criterio de aceptación

La evidencia es un **análisis de tres indicadores de una revista con sus límites y una nota crítica**.

Lista de verificación:

- Cada indicador tiene fuente, año y fecha de consulta, o se declara ficticio.
- Se explica qué cuenta, qué ventana usa y qué no ve.
- Los cálculos a mano son correctos.
- La nota no atribuye un promedio a un artículo ni a una persona.
- Se mencionan campo y distorsiones posibles.
- La recomendación dice qué usar en lugar o además de las cifras.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Cifras sin fuente o conclusiones sobre personas a partir de la revista |
| Suficiente | Análisis correcto y límites declarados |
| Sólido | Nota clara para no especialistas, con distribución, campo y propuesta viable |

## Límites

La clase no cubre toda la cienciometría ni las fórmulas de cada indicador. Las definiciones y coberturas cambian; verifica siempre la documentación vigente. Los debates sobre la reforma de la evaluación son abiertos y cada institución y país tienen sus reglas.

Que estos indicadores sean imperfectos no significa que toda cifra sea inútil: usadas como descripción de un conjunto, con transparencia, pueden ayudar. La crítica tampoco exime de evaluar con rigor y con sus propios sesgos el juicio experto, que también se equivoca.

Las herramientas de inteligencia artificial pueden explicar mal una fórmula o inventar valores de indicadores; no las uses como fuente de cifras. Protege los datos personales de evaluaciones y evita publicar tablas que ordenen personas por un número. Y cuida la accesibilidad de las gráficas: no dependas del color.

### ¿Y si mi institución exige una cifra?

Entrégala con su fuente, año, campo y una frase sobre lo que no dice. Y propón, por las vías que correspondan, que la norma admita también el contenido de los trabajos.

## Fuentes

- Clarivate, *Journal Citation Reports Reference Guide*. Respalda la definición del factor de impacto y sus reglas. (oficial, consultada el 2026-12-26 mediante búsqueda; verificar la guía vigente)
- Hirsch, J. E., *An index to quantify an individual's scientific research output*, Proceedings of the National Academy of Sciences, 2005. Respalda la definición del índice h. (sugerida, no consultada en esta versión)
- *Declaration on Research Assessment* (DORA), 2012. Respalda la recomendación sobre indicadores de revista. (oficial, consultada el 2026-12-26)
- Hicks, D. y coautores, *Bibliometrics: The Leiden Manifesto for research metrics*, Nature, 2015. Respalda los principios de uso responsable. (sugerida, no consultada en esta versión)
- Elsevier, documentación de CiteScore en Scopus. Respalda la ventana de cuatro años. (sugerida, no consultada en esta versión)
- Committee on Publication Ethics (COPE), materiales sobre manipulación de citas. Respalda el rechazo de citas impuestas. (sugerida, no consultada en esta versión)

## Conexiones y siguiente paso

Continúa Indexación: Scopus, Web of Science, DOAJ, SciELO, Redalyc, de cuyas bases salen muchas cifras, y se relaciona con Citas, referencias y gestores bibliográficos, donde nace cada enlace. Se conecta con Datos, analítica y economía editorial en el uso prudente de números y con el proyecto final, donde incluirás la revista elegida y justificarás por qué.

La siguiente clase, Integridad: plagio, fabricación y revistas depredadoras, trata qué pasa cuando las presiones por publicar y por subir cifras llevan a romper las reglas, y cómo reconocerlo sin acusar sin prueba.

---

<div align="center">

**[← Clase 28.17](../../28/17/README.md) · [📘 Bloque 28](../../../partes/28-publicacion-cientifica-y-editorial-academica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 28.19 →](../../28/19/README.md)**

[⏮ Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [Bloque 29 ⏭](../../../partes/29-revistas-y-publicaciones-seriadas.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
