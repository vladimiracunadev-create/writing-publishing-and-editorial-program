<div align="center">

# 📗 Clase 30.24 — Simulador: auditoría de un catálogo

**Bloque 30 · Bibliotecología, catalogación y preservación · clase 24 de 24**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 30.23](../../30/23/README.md) · [📘 Bloque 30](../../../partes/30-bibliotecologia-catalogacion-y-preservacion.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 31.01 (otro bloque) →](../../31/01/README.md)**

[⏮ Bloque 29](../../../partes/29-revistas-y-publicaciones-seriadas.md) · [Bloque 31 ⏭](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md)

</div>

---

**Roles que más usan esta parte:** [Indexador/a y documentalista](../../../roles/indexador-documentalista.md) · [Bibliotecario/a y catalogador/a](../../../roles/bibliotecario-catalogador.md) · [Archivista y especialista en preservación digital](../../../roles/archivista-preservacion-digital.md) · [Mediador/a lector y bibliotecario/a escolar](../../../roles/mediador-lector-bibliotecario-escolar.md)

## Antes de empezar

En Proyecto: catalogar una colección pequeña construiste un catálogo. Ahora recibes uno que no hiciste, con errores sembrados, y debes decidir qué está mal, cuánto y qué arreglar primero. Es un cambio de postura: ya no te defiendes a ti mismo, sino que evalúas el trabajo de otras personas, que quizá tomaron decisiones por razones que no ves.

Te conviene haber visto Calidad de metadatos y auditoría en Metadatos, identificadores y descubribilidad, porque las dimensiones de calidad son parecidas, aunque aquí se miran desde la biblioteca. Traes además Registros MARC en la práctica, Control de autoridades y Catálogos en línea (OPAC) y descubrimiento.

El caso es ficticio. La biblioteca del Ateneo de Los Álamos tiene un catálogo de 1.200 registros hecho a lo largo de diez años por cuatro personas y un voluntario. Las usuarias se quejan de que «hay libros que no aparecen» y «la misma autora sale tres veces». La nueva responsable, Teresa Villar, te pide un informe en dos semanas. No puede prometer contratar a nadie.

Tu producto es `informe-auditoria.md`: muestra, errores por tipo, causas y plan de correcciones priorizado. Este simulador te entrega un conjunto pequeño de registros para practicar; el método sirve para el conjunto grande.

## Resultados de aprendizaje

Al terminar podrás:

1. Definir el objetivo y el alcance de una auditoría de catálogo.
2. Elegir y justificar una muestra reproducible, incluida la estratificación.
3. Clasificar los fallos por tipo y gravedad y distinguirlos de decisiones defendibles.
4. Cuantificar errores sin extrapolar más de lo que la muestra permite.
5. Identificar causas en el proceso, no solo síntomas en los registros.
6. Priorizar correcciones realistas con responsables y una forma de comprobar si funcionan.

## Por qué importa

Un catálogo defectuoso no suele anunciarse. Las personas buscan, no encuentran y suponen que el libro no está. La biblioteca compra uno que ya tenía o no ofrece el que tiene. La confianza se pierde en silencio. Auditar permite pasar de «esto está mal» a «esto está mal en esta proporción, por esta causa y se corrige así».

El mismo método sirve a una editorial que revisa sus metadatos antes de enviarlos a distribuidores y bibliotecas. Los errores se propagan: un dato mal puesto en origen acaba en muchos catálogos.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Objetivo | Define qué se mide y para qué | Evita informes sin decisión |
| Muestra | Representa lo que se quiere saber | Permite cuantificar con prudencia |
| Criterios | Reglas declaradas antes | Evita juzgar por gusto |
| Gravedad | Cuánto afecta a quien busca | Ordena la acción |
| Causa | Proceso que produce el error | Evita que vuelva |
| Seguimiento | Medir de nuevo | Muestra si sirvió |

## La idea, paso a paso

### Qué es auditar

**Auditar** un catálogo es examinar una parte, o el todo, contra criterios declarados para juzgar su calidad y proponer mejoras. No es corregir todo mientras se mira: corregir sin contar pierde la información sobre qué fallaba y con qué frecuencia. Primero se observa y se registra; después se corrige.

### Antes de mirar registros, conocer su historia

Dedica la primera media jornada a entender cómo se hizo el catálogo. ¿Quién catalogó y cuándo? ¿Cambió el programa? ¿Hubo una importación masiva desde hojas de cálculo? ¿Existe un manual, aunque sea viejo? Las respuestas te dicen dónde esperar problemas. Si hubo una importación en cierto año, es razonable sospechar de campos mal asignados en los registros creados entonces, y conviene que ese periodo sea un estrato de la muestra.

Habla con quien usa el catálogo desde el mostrador. Suele saber qué libros «nunca aparecen», qué búsquedas fallan y qué atajos ha aprendido para compensar. Esas quejas no son medición, pero son hipótesis de partida que luego puedes comprobar. Anótalas aparte de los hallazgos para que no se confundan con ellos.

Acuerda también con la responsable quién puede ver el informe y qué pasa con los nombres de quienes catalogaron. El objetivo es mejorar el proceso, no asignar culpas, y decirlo al principio cambia la disposición de las personas a ayudar.

### Objetivo y alcance

Pregunta qué decisión depende del informe. ¿Se quiere saber si vale la pena una campaña de corrección?, ¿preparar una migración a otro sistema?, ¿responder a las quejas? La respuesta determina qué medir. Para las quejas de Los Álamos, pesan los errores que impiden encontrar: duplicados, nombres, materias y títulos.

Declara lo que queda fuera. «No se revisa la exactitud de fechas de nacimiento ni los registros de revistas.» Es una frase que protege de expectativas.

### Criterios

Escribe las reglas contra las que se juzga: campos obligatorios, vocabulario usado, política de autoridades, sistema de clasificación, manual de la biblioteca si existe. Si no hay manual, construye criterios mínimos y declara que son los tuyos. Sin criterios, cada hallazgo es una opinión.

Las dimensiones útiles: **completitud** (faltan datos), **exactitud** (el dato no coincide con el ejemplar), **consistencia** (mismo caso tratado distinto), **validez** (estructura, códigos), **unicidad** (duplicados), **accesibilidad del recurso** (enlaces que funcionan). Cada error se asigna a una principal.

### Construir una hoja de criterios

Traduce las reglas en preguntas de sí o no que otra persona pueda contestar igual. «¿Tiene el registro año de publicación?», «¿el título coincide con la portada?», «¿el nombre del autor principal tiene autoridad?», «¿la materia pertenece a la lista vigente?», «¿el enlace responde y muestra el recurso descrito?». Cada pregunta incluye cómo comprobarla y qué cuenta como fallo.

Prueba la hoja en diez registros antes de lanzarte. Descubrirás preguntas ambiguas, como una que pide «materia adecuada» sin decir adecuada según qué. Redáctala de nuevo o sepárala. Las preguntas que requieren juicio se marcan, para contarlas aparte y no presentar opiniones como mediciones.

Si la auditoría la hacen dos personas, califiquen juntas una tanda y comparen. Las diferencias muestran dónde el criterio aún no es claro, algo que conviene resolver antes de sumar resultados.

### Muestrear

Revisar 1.200 registros en dos semanas no es realista. Se toma una **muestra**. Su calidad depende de cómo se elige, no solo de su tamaño. Elegir los que se ven raros mide lo raro. Tomar uno de cada tantos desde un punto al azar es sencillo y reproducible. **Estratificar** significa asegurar representación de grupos distintos, por ejemplo por decada de catalogación, por persona que catalogó o por tipo de material, porque cada grupo puede fallar de forma distinta.

Ejemplo ficticio: 1.200 registros, muestra de 120, uno de cada diez. Si hay tres periodos de 400, 40 de cada uno. Declara el punto de inicio para que otra persona reproduzca la muestra.

No prometas precisión estadística que no puedes sostener. Con 120 registros puedes detectar problemas frecuentes y estimar proporciones aproximadas; los muy raros pueden no aparecer. Si necesitas cifras con margen declarado, pide ayuda a quien sepa de muestreo.

![Secuencia de seis pasos de una auditoría: definir objetivo, muestrear, revisar con criterios, clasificar fallos, buscar causas y priorizar acciones](../../../assets/diagramas/clases/30-24-1.svg)

El flujo muestra que las causas y las acciones son la parte final y la que convierte el recuento en informe. Sostiene que la revisión debe ser anterior a la solución. Deja de valer como secuencia estricta: al buscar causas quizá debas volver a la muestra para comprobar una hipótesis.

### Tipos de error

**Duplicados:** dos registros para la misma manifestación. Ojo: dos ediciones distintas no son duplicado. Se detectan comparando ISBN, título, año, extensión.

**Nombres sin autoridad:** «Vidal, Elena», «E. Vidal», «Elena Vidal Ruiz» como tres personas. Se detectan ordenando la lista de autores y buscando parecidos.

**Clasificaciones incoherentes:** dos libros del mismo tema en números lejanos sin razón.

**Materias:** sinónimos mezclados, términos demasiado generales, ausencia.

**Campos vacíos:** año, ISBN, editorial, ubicación.

**Errores de estructura:** indicadores imposibles, subcampos sin código, ISBN con dígito incorrecto.

**Enlaces rotos:** direcciones en los registros que ya no responden o responden con otra cosa.

**Datos de ejemplar:** el catálogo dice disponible y no está, o la ubicación no corresponde.

### Detectar duplicados con método

Un duplicado no siempre es evidente. Ordena la tabla por título normalizado, es decir, sin mayúsculas, tildes ni artículos iniciales, y revisa las vecinas. Luego ordena por ISBN y busca repetidos. Para los libros sin ISBN, combina año, extensión y primer autor. Ninguna regla decide sola; señalan candidatos que se comprueban.

Cuidado con los falsos positivos. Un mismo título y autor puede ser una edición de bolsillo, una traducción o un volumen de una serie. Un mismo ISBN puede aparecer en registros distintos porque se asignó mal en origen o porque son reimpresiones. Antes de unir, mira la portada y la página de créditos de los ejemplares. Si no puedes, deja los registros separados con una nota de «posible duplicado».

La fusión de registros también exige decidir qué dato prevalece y qué pasa con los ejemplares y préstamos vinculados. Haz una copia antes y comprueba que no quede ningún ejemplar huérfano.

### Error o decisión

![Comparación entre un error de catalogación, que incumple una regla o el ejemplar, y una decisión defendible distinta de la propia](../../../assets/diagramas/clases/30-24-3.svg)

La comparación pide una pregunta antes de marcar: ¿contradice una regla, el ejemplar o la estructura? Sostiene que distinto de lo que tú harías no es necesariamente error. Deja de valer cuando la decisión existe pero no se aplica de manera consistente; entonces es un error de consistencia.

**Ejemplo.** Un registro usa CDU y otro Dewey. Si la biblioteca decidió CDU para adultos y Dewey para infantil y lo anotó, es defendible. Si cada persona usó la que sabía, es un problema.

### Contar

Registra cada error con: identificador del registro, campo, tipo, descripción, evidencia, gravedad y si puede ser decisión. Un registro puede tener varios errores; decide si cuentas errores o registros afectados y decláralo. «El 30 % de los registros tiene algún error» no es lo mismo que «hay 30 errores por cada 100 registros».

Un recuento pequeño, ficticio: en 120 registros, 38 tienen al menos un error; se anotaron 57 errores. Puedes decir «aproximadamente un tercio de la muestra tiene algún error». No «un tercio del catálogo» sin matiz; di «en la muestra» y lo que sugiere.

### Calcular y contar con honradez

Una tabla de hallazgos permite varias cuentas. La proporción de registros con algún error responde cuántos registros necesitan atención. El número de errores por registro responde cuánto trabajo hay. La proporción por tipo dice dónde concentrar esfuerzos. Cada una tiene su denominador: para «enlaces rotos», el denominador son los registros que tienen enlace, no los 120 de la muestra.

Ejemplo ficticio. De 120 registros, 40 tienen enlace; 10 fallan. Decir «el 8 % de los registros tiene enlace roto» es cierto y engañoso; decir «uno de cada cuatro enlaces revisados falla» describe mejor el problema de los enlaces. Elige la cifra según la pregunta y escribe siempre el denominador.

No redondees para impresionar ni ocultes lo que no pudiste comprobar. Si diez registros no se cotejaron porque el ejemplar estaba prestado, dilo y explica qué se hizo con ellos.

### Gravedad

Define niveles antes de revisar. **Crítico:** impide encontrar o entrega información falsa que afecta decisiones, como un duplicado que confunde disponibilidad o un título equivocado. **Importante:** dificulta, como materias ausentes o nombres sin autoridad. **Menor:** no impide el uso, como puntuación irregular.

### La severidad según quien usa

La misma falta puede pesar de forma distinta según el público. Un año vacío molesta a quien investiga y apenas a quien busca una novela. Una materia ausente en un libro infantil impide que una maestra encuentre lo que necesita para una actividad. Al definir la gravedad, escribe qué tarea del usuario se bloquea: encontrar, identificar, elegir u obtener, que son los fines habituales de un catálogo.

Esta forma de pensar ayuda cuando hay que defender una prioridad ante quien paga. En lugar de «los indicadores están mal», puedes decir «el título aparece en el lugar equivocado de la lista alfabética, así que la persona no lo encuentra». La explicación vale más que la jerga.

### Causas

Un error repetido suele tener causa: falta de manual, copia sin cotejo, formulario que permite dejar campos vacíos, importación que mezcla formatos, rotación de personas sin traspaso. Pregunta «¿por qué ocurrió esto?» varias veces hasta llegar a algo que se pueda cambiar. La explicación «alguien se equivocó» casi nunca basta.

**Ejemplo.** Los nombres duplicados se concentran en los registros del voluntario. La causa probable no es descuido, sino que nadie le enseñó a consultar la autoridad. La acción es formación y una lista compartida, no un reproche.

Declara cuando una causa es hipótesis y cómo comprobarla.

### Priorizar

![Matriz de cuatro cuadrantes que cruza impacto del error en quien busca con esfuerzo para corregirlo](../../../assets/diagramas/clases/30-24-2.svg)

La matriz cruza el daño con el esfuerzo. Sostiene que las correcciones con gran efecto y poco coste van primero, y que lo posiblemente costoso se planifica. Deja de valer si el esfuerzo se estima sin probar: haz una prueba de diez registros antes de prometer plazos.

Para cada acción define: qué se hace, quién, cuánto tarda (estimación medida), cómo se sabrá que funcionó y qué se deja sin corregir. Incluye medidas preventivas, como un campo obligatorio o una revisión mensual.

### Acciones preventivas

Corregir el pasado sin cambiar la forma de trabajar garantiza que el informe del año que viene sea igual. Acompaña cada tipo de error con una medida que lo frene en origen: un campo obligatorio en el formulario, una lista desplegable de materias, una consulta de autoridades antes de crear un nombre nuevo, una revisión mensual de enlaces, una guía de una página para quien se incorpora.

Asigna un dueño a cada medida y una fecha. Las medidas sin responsable se convierten en buenas intenciones. Y no propongas más de las que la biblioteca puede sostener: tres medidas cumplidas valen más que doce anunciadas.

### Comprobar el resultado

Después de corregir, vuelve a muestrear con el mismo método. Si los duplicados no bajan, la causa no era la que pensaste. Guarda la primera medición para comparar.

### Cuidado con las correcciones masivas

Cambiar cientos de registros de una vez ahorra tiempo y propaga errores igual de rápido. Haz una copia antes, prueba en pocos registros, revisa el resultado y conserva la lista de lo cambiado para poder deshacer.

### El informe que alguien leerá

Escribe el informe pensando en una persona con poco tiempo. Empieza con un resumen de media página: qué se preguntó, qué se encontró, qué hacer primero. Sigue con el método, para que sea reproducible, después los resultados con tablas y ejemplos, las causas y el plan. Deja los detalles de cada registro en un anexo.

Incluye también lo que funciona bien. Si las autoridades de autores locales están impecables, decirlo ayuda a entender qué prácticas conservar y hace que las críticas se reciban mejor. Sé preciso en los elogios, igual que en los errores.

Termina con los límites: tamaño de la muestra, lo no comprobado, las decisiones que requieren una conversación con la biblioteca y los supuestos que hiciste.

### Niveles de revisión: estructura, ejemplar y búsqueda

No todos los errores se ven con la misma herramienta. La revisión de **estructura** se puede hacer con un programa o una hoja: campos vacíos, indicadores imposibles, dígitos de control, rangos de años absurdos. Es rápida y cubre todos los registros, así que conviene ejecutarla sobre el catálogo entero aunque la muestra sea pequeña.

La revisión de **ejemplar** compara el registro con el libro físico o con su versión digital. Es lenta y es la única que detecta un título equivocado perfectamente formado. Por eso se hace sobre la muestra. La revisión de **búsqueda** prueba lo que haría una persona: tres autores conocidos, tres materias, dos títulos con artículo. Detecta problemas que ninguna de las otras muestra, como un índice del sistema que no incluye variantes.

Combinar los tres niveles permite decir qué parte del problema está en los datos y qué parte en la herramienta de búsqueda, dos cosas que se corrigen de maneras distintas y a veces con responsables distintos.

### Sospechar de los números limpios

Cuando una revisión automática dice que el 100 % de los registros tiene materia, revisa la muestra antes de celebrarlo. Puede que todos tengan el valor «Sin clasificar» o «General», introducido para que el formulario no protestara. La completitud medida por presencia de texto no mide calidad. Añade a la hoja una pregunta sobre si el valor sirve, y cuenta por separado los genéricos.

Algo parecido ocurre con fechas iguales en cientos de registros o con la misma editorial escrita como relleno. Ordena cada columna y mira los valores repetidos; los patrones extraños aparecen en segundos y suelen señalar una causa en la importación o en el formulario.

### Proteger los datos durante la auditoría

Exportar el catálogo completo para revisarlo puede sacar información que no hace falta, como datos de préstamos o de socios. Pide solo los campos bibliográficos y de ejemplar. Si recibes más de lo necesario, avisa y borra el exceso. Guarda el archivo en un lugar con acceso restringido y elimínalo cuando termine el encargo, según lo acordado.

Si el informe incluye capturas, revisa que no aparezcan nombres de usuarios o de empleados. Parece un detalle y es una de las formas más comunes de filtrar información sin querer.

### Estimar el coste de corregir

Una prioridad sin esfuerzo estimado es un deseo. Toma diez casos de cada tipo, corrígelos y anota el tiempo, incluida la búsqueda del ejemplar, la comprobación y el registro del cambio. Con ese promedio y la proporción hallada en la muestra puedes proyectar la magnitud del trabajo, siempre como estimación y con un margen que reconozca los casos difíciles.

Ejemplo ficticio. Si el 8 % de la muestra tiene duplicados probables y el catálogo tiene 1.200 registros, cabe esperar del orden de unas decenas de pares, pero la cifra exacta solo la dará la revisión completa. Si cada par cuesta unos diez minutos comprobados, la campaña es de algunas jornadas, no de una tarde ni de tres meses. Esa escala es lo que necesita la persona que decide.

Incluye en la estimación el trabajo de prevención: redactar la lista de materias, explicar la autoridad a las demás personas, cambiar un formulario. Suele ser poco comparado con corregir, y por eso es donde más rinde.

### Cuándo decir que no conviene corregir

Algunas faltas no merecen el esfuerzo. Un campo de dimensiones vacío en una biblioteca que no lo usa, una puntuación irregular que no altera la búsqueda, una nota antigua que ya no aporta. Proponer dejarlas así, con razones, es parte del juicio profesional y libera recursos para lo que de verdad cuesta encontrar un libro.

Escríbelo como decisión y no como olvido: qué se deja, por qué, y qué cambiaría tu respuesta, como una migración a un sistema que sí exija esos campos.

### Presentar incertidumbre sin paralizar

Quien decide quiere una respuesta, y la auditoría rara vez da certezas completas. La solución no es esconder la duda ni repetirla en cada línea, sino ponerla donde importa. Di qué afirmas con seguridad, como que hay registros duplicados con ejemplares que lo confirman; qué estimas, como la proporción aproximada en el conjunto; y qué no sabes, como el estado de los registros que no se revisaron.

Acompaña cada incertidumbre de lo que la reduciría y cuánto cuesta: ampliar la muestra, pedir los ejemplares, preguntar a quien hizo la importación. Así la persona puede elegir si vale la pena pagar por saber más antes de actuar o si basta con empezar por lo seguro.

Empezar por lo seguro suele ser la mejor opción. Corregir los duplicados confirmados no necesita esperar a conocer la proporción exacta, y los resultados de la primera tanda informan cómo seguir.

## Ejemplo guiado

### El catálogo de práctica

Todo lo que sigue es ficticio. Recibes ocho registros:

1. «La casa del río», Vidal, Elena, 1998, ISBN vacío.
2. «La casa del río», Vidal, E., 1998, misma extensión, ISBN vacío.
3. «La casa del río», Vidal, Elena, 2010, segunda edición, 224 p.
4. «Huerta para principiantes», Salas, P., materia «Huertos».
5. «El huerto urbano», Salas Ríos, Pedro, materia «Horticultura».
6. «Historia de Los Álamos», año vacío, clasificación 946 en Dewey.
7. «Oficios de la sierra», enlace a una guía que devuelve error.
8. «Cuentos para dormir», campo de título con «CUENTOS PARA DORMIR.» y materia «Novela».

**Paso 1. Revisar.** Con criterios: autoridad para nombres repetidos, un término por concepto, año obligatorio.

**Paso 2. Hallazgos.** Registros 1 y 2: probable duplicado (mismo título, año y extensión); se comprueba con el ejemplar. El 3 no es duplicado, es otra edición. «Vidal, E.» y «Vidal, Elena» sin autoridad. «Salas, P.» y «Salas Ríos, Pedro»: probable misma persona, a comprobar con la portada. Materias sinónimas «Huertos» y «Horticultura». Año vacío en el 6. Enlace roto en el 7. En el 8, título en mayúsculas y materia de género equivocado.

**Paso 3. Distinguir.** El 946 es defendible para una historia local; no es error si la biblioteca usa Dewey de modo consistente. El 8: las mayúsculas son error de transcripción si la regla es la de la lengua; la materia «Novela» para cuentos es inexacta.

**Paso 4. Gravedad.** Duplicado y nombres: críticos o importantes, porque confunden disponibilidad. Enlace y año: importantes. Mayúsculas: menor.

**Paso 5. Causas hipotéticas.** No hay autoridad de nombres ni lista de materias; el enlace se copió sin control.

**Paso 6. Plan.** Primero unir el duplicado tras comprobar el ejemplar; luego crear autoridades para los nombres repetidos; fijar lista de materias; completar el año desde el ejemplar; corregir el enlace o retirarlo; corregir título y materia.

**Antes y después.** Antes: «el catálogo está mal». Después: ocho registros revisados, hallazgos con evidencia, una decisión defendible separada y seis acciones ordenadas.

### Caso 2: el enlace y la migración

El siguiente caso es ficticio. Al revisar una tanda, veinte registros tienen en el campo de enlace la dirección de una carpeta compartida de un antiguo empleado. Los enlaces fallan para todos salvo para él. La causa es un proceso de importación que copió la ruta local en lugar de la pública.

La corrección masiva es tentadora, pero primero se comprueba en cinco registros que la ruta pública exista para el mismo archivo. Se descubre que dos archivos ya no están en ninguna parte, así que no hay dirección válida. Se retira el enlace en esos, se anota y se informa a quien gestiona las copias. La medida preventiva es simple: el formulario rechaza rutas que empiecen como carpetas locales.

### Caso 3: una queja que no era un error

Una usuaria dice que un libro «no aparece». Teresa lo busca y está. La usuaria buscaba por el nombre de la autora tal como lo conoce, una forma que no figura como variante. No hay dato erróneo, pero sí una falta de acceso. El hallazgo se anota en unicidad de nombres, no como falsa alarma, y la acción es añadir la variante a la autoridad.

### Caso 4: dos prioridades que chocan

Teresa quiere unir todos los duplicados antes de la apertura de la sala; una compañera prefiere completar las materias para una actividad escolar. Las dos cosas son razonables. Se apoyan en la matriz: los duplicados confunden disponibilidad todos los días y unirlos requiere cotejar ejemplares, con un esfuerzo medido de pocos minutos por par; las materias de la actividad afectan a un conjunto pequeño y conocido de libros.

La solución no es elegir un bando. Primero se completan las materias de los treinta libros de la actividad, que se puede hacer en una tarde, y después se abordan los duplicados por tandas semanales con copia previa. El informe deja escrito el razonamiento, de modo que si la actividad cambia de fecha, la prioridad puede revisarse sin discutir desde cero.

### Lo que el simulador no puede enseñar solo

Los ocho registros del ejemplo caben en una pantalla y sus errores se ven con facilidad. Un catálogo real esconde problemas entre miles de filas, con excepciones heredadas y sin nadie que recuerde por qué existen. Para acercarte a esa situación, pide a otra persona que construya el conjunto ensuciado, mezcle errores con decisiones legítimas y no te diga cuántos sembró. Al terminar, compara sus sembrados con tus hallazgos: cuántos encontraste, cuántos marcaste sin serlo y por qué.

Esa comparación es la misma que hiciste al evaluar un índice automático: hay aciertos, ruido y silencio. Te muestra qué tipos de fallo se te escapan y qué criterio debes afinar para la auditoría de verdad.

## Práctica

**Materiales.** El conjunto de ocho registros, más otros veinte que inventes tú o pidas a alguien que ensucie a propósito con errores sin decirte cuántos; una hoja de cálculo.

**Tiempo.** Tres a cuatro horas.

**Pasos.**

1. Define objetivo, alcance y criterios (30 minutos).
2. Elige una muestra y declara el método (15 minutos).
3. Revisa y anota cada error con evidencia (90 minutos).
4. Clasifica por tipo y gravedad; marca las decisiones defendibles (30 minutos).
5. Busca causas y propone cómo comprobarlas (30 minutos).
6. Prioriza y redacta el informe (45 minutos).

**Entregables.** `informe-auditoria.md`, `hallazgos.csv` y `criterios.md`.

## Ejercicios

**1. Objetivo.** Redacta el de la auditoría para una migración. *Criterio:* cambia qué se mide respecto a las quejas.

**2. Duplicado.** Dos registros con mismo título y distinto ISBN. *Solución comentada:* pueden ser formatos o ediciones distintas; se comprueban ejemplares, año y extensión antes de unir.

**3. Muestra.** De 900 registros de tres periodos, elige 90. *Criterio:* método reproducible y estratificado.

**4. Gravedad.** Clasifica seis hallazgos. *Criterio:* justificas por efecto en quien busca.

**5. Causa.** Para materias duplicadas, da dos causas posibles y cómo distinguirlas. *Pista:* mira quién catalogó y cuándo.

**6. Priorizar.** Coloca cinco acciones en la matriz. *Criterio:* estimas esfuerzo con una prueba.

**7. Denominador.** Te dicen que «el 5 % de los registros tiene un enlace roto». Escribe tres preguntas que harías. *Criterio:* preguntas por el denominador, el método de selección y la fecha de comprobación.

**8. Automático.** Diseña dos comprobaciones de estructura y una que requiera ejemplar. *Criterio:* explicas por qué la tercera no puede automatizarse con seguridad.

**9. Estimación.** Mide el tiempo de corregir cinco casos y proyecta la campaña con un rango. *Criterio:* presentas un intervalo, explicas los supuestos y no ofreces una cifra única como certeza.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Informe sin cifras | No se registró | Anotar cada hallazgo |
| Muestra sesgada | Elegir lo sospechoso | Método reproducible |
| Ediciones unidas | Confundir niveles | Comparar ejemplares |
| Estilo propio como error | Sin criterios | Separar error y decisión |
| Solo síntomas | No se preguntó por qué | Buscar la causa |
| Plan irreal | Sin estimar esfuerzo | Probar en pocos registros |

El más grave es corregir en masa sin copia ni comprobación. El segundo, culpar a personas y no a procesos, que además impide que se cuenten los errores.

## Autoevaluación

**1. ¿Por qué no corregir mientras auditas?**

<details><summary>Respuesta</summary>

Porque se pierde la medida de qué fallaba y con qué frecuencia.

</details>

**2. ¿Qué hace que una muestra sea buena?**

<details><summary>Respuesta</summary>

Método reproducible y representación de los grupos relevantes; el tamaño no compensa una selección sesgada.

</details>

**3. ¿Qué diferencia error y decisión?**

<details><summary>Respuesta</summary>

El error contradice la regla, el ejemplar o la estructura; la decisión es una opción válida y consistente.

</details>

**4. ¿Cuándo dos registros son duplicados?**

<details><summary>Respuesta</summary>

Cuando describen la misma manifestación; se confirma con los ejemplares.

</details>

**5. ¿Cómo se informa una proporción?**

<details><summary>Respuesta</summary>

Con la referencia a la muestra, qué se contó y sus límites.

</details>

**6. ¿Qué es una causa de proceso?**

<details><summary>Respuesta</summary>

Algo del modo de trabajar que produce el error y que se puede cambiar.

</details>

**7. ¿Qué exige una corrección masiva?**

<details><summary>Respuesta</summary>

Copia previa, prueba, revisión y registro para deshacer.

</details>

**8. ¿Cómo se sabe si sirvió?**

<details><summary>Respuesta</summary>

Muestreando de nuevo con el mismo método y comparando.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| auditoría | audit | Examen contra criterios declarados |
| muestra | sample | Parte elegida para revisar |
| estratificación | stratification | Muestreo que representa grupos |
| completitud | completeness | Presencia de datos requeridos |
| unicidad | uniqueness | Ausencia de duplicados |
| gravedad | severity | Efecto del error en el uso |
| causa raíz | root cause | Origen que se puede modificar |
| seguimiento | follow-up | Nueva medición tras corregir |

## Evidencia y criterio de aceptación

El artefacto es `informe-auditoria.md`.

- [ ] Objetivo, alcance y criterios declarados.
- [ ] Muestra con método reproducible.
- [ ] Errores cuantificados por tipo y gravedad.
- [ ] Decisiones defendibles separadas.
- [ ] Causas con su grado de certeza.
- [ ] Plan priorizado con dueño, esfuerzo y medida de éxito.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Medición | Impresiones | Recuento | Recuento con límites |
| Causas | No hay | Plausibles | Comprobadas o marcadas como hipótesis |
| Plan | Lista de deseos | Acciones | Priorizado, medible y realista |

## Límites

El simulador usa datos inventados y pequeños: no representa la variedad de un catálogo real ni sustituye un estudio estadístico. No cubre migraciones de sistemas ni interoperabilidad avanzada. Uso de IA: puede señalar candidatos, pero puede proponer uniones falsas; comprueba con el ejemplar. Ética y privacidad: no copies datos de usuarios al informe y trata con respeto el trabajo ajeno. Accesibilidad: entrega el informe con encabezados y tablas legibles.

### ¿Qué hago si no tengo los ejemplares?

Declara que no pudiste verificar exactitud y limita el juicio a estructura y consistencia, o pide una muestra física.

### ¿Cuánto debe durar la auditoría?

Lo que permita revisar una muestra útil y redactar el informe. Acordar el plazo forma parte del alcance.

### ¿Debo incluir en el informe quién cometió cada error?

No conviene. Puedes analizar por periodo o por proceso, que explica mejor las causas y protege la colaboración. Si hace falta formación personalizada, se trata en privado.

### ¿Qué hago si encuentro un error grave a mitad de la auditoría?

Anótalo, comunícalo de inmediato a la responsable si daña a usuarios, como datos personales expuestos, y sigue registrando. No lo corrijas en silencio, porque desaparecería de la medición.

### ¿Sirve comparar con el catálogo de otra biblioteca?

Sirve como referencia de cómo describió otra persona el mismo libro, no como verdad. Comprueba siempre con tu ejemplar, porque pueden tener otra edición o criterios distintos.

### ¿Qué hago con las discrepancias sobre lo que es un error?

Escribe las dos posturas, consulta el manual y, si no resuelve, decide con la responsable y documenta la regla. Los desacuerdos no resueltos son hallazgos: indican un vacío de criterio.

### ¿Cuántas veces conviene repetir la auditoría?

Después de corregir y luego con la periodicidad que la biblioteca pueda sostener. Una revisión pequeña y regular suele dar más que una gran campaña aislada.

### ¿Puedo usar una hoja de cálculo para auditar un catálogo grande?

Sí, si puedes exportar los campos necesarios sin perder caracteres ni convertir identificadores en números. Para miles de registros, filtros y tablas dinámicas ayudan, pero el juicio de muestra y el cotejo con ejemplares siguen siendo humanos.

### ¿Debo auditar también las autoridades?

Si la queja es que una autora aparece varias veces, sí: revisa las autoridades asociadas a los nombres de la muestra, comprueba que las variantes remitan a la forma preferida y que no haya dos autoridades para la misma persona. Las autoridades huérfanas, sin ningún registro asociado, se anotan sin eliminarlas automáticamente, porque pueden servir para una compra futura o para un libro aún sin catalogar.

### ¿Qué pasa si la biblioteca no acepta el plan?

Pregunta qué restricción lo impide y propone una versión más pequeña con el mismo criterio, por ejemplo corregir solo lo crítico este trimestre. Deja constancia de los riesgos que quedan abiertos, sin dramatizar, para que la decisión sea informada y pueda revisarse.

### ¿Qué entrego si el plazo se acorta a la mitad?

Entrega menos alcance con el mismo rigor: una muestra más pequeña y declarada, solo los errores críticos y una lista clara de lo que no se revisó. Es más útil que un informe completo en apariencia y sin evidencia detrás. Avisa del cambio de alcance antes de la entrega, no dentro de ella, para que quien decide pueda ajustar sus expectativas y, si quiere, ampliar el plazo.

### ¿Cómo presento el informe a quien catalogó?

Antes de entregarlo, conversa sobre los hallazgos más importantes y pide que corrijan lo que hayas entendido mal. Quien hizo el trabajo conoce excepciones que no están escritas y puede convertir un supuesto error en una decisión documentada. Agradece esa información y ajusta el recuento si corresponde, dejando constancia del cambio. Este paso mejora la exactitud del informe y la disposición a aplicar el plan, porque las personas sostienen con más ganas una mejora que ayudaron a definir que una que les llegó como reproche.

### ¿Qué hago con lo que aprendí al terminar?

Guarda la hoja de criterios, el método de muestreo y la tabla de tiempos junto al informe. La siguiente auditoría podrá comparar resultados en condiciones parecidas y sabrá cuánto cuesta cada tipo de corrección. Anota también qué preguntas resultaron ambiguas y qué habrías medido de otro modo, porque el método mejora igual que el catálogo cuando se revisa con honestidad. Fija con la responsable una fecha concreta para la nueva medición antes de despedirte. Sin esa cita en el calendario, el plan se diluye entre las tareas diarias y nadie sabrá si las correcciones redujeron de verdad los problemas que las usuarias señalaron.

## Fuentes

- Biblioteca del Congreso de Estados Unidos, *MARC 21 Format for Bibliographic Data*. Qué respalda: validez de campos e indicadores (sugerida, no consultada en esta versión).
- IFLA, *Declaración de principios internacionales de catalogación*. Qué respalda: los fines del catálogo, como encontrar e identificar (sugerida, no consultada en esta versión).
- Thomas R. Bruce y Diane I. Hillmann, estudio sobre la calidad de metadatos. Qué respalda: dimensiones de calidad como completitud y exactitud (sugerida, no consultada en esta versión).
- ISO 2859, *Sampling procedures for inspection by attributes*. Qué respalda: la idea de inspeccionar por muestras, no su aplicación directa a catálogos (sugerida, no consultada en esta versión).
- Manual de catalogación y políticas de la propia biblioteca. Qué respalda: los criterios locales de juicio (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Aplica Registros MARC en la práctica, Control de autoridades y Catálogos en línea (OPAC) y descubrimiento, y se compara con Calidad de metadatos y auditoría en Metadatos, identificadores y descubribilidad.

Con esta clase cierras el bloque. El siguiente, Localización, traducción e internacionalización, empieza con Traducción literaria: panorama y oficio. Llévate una idea: un libro traducido necesita un catálogo que diga quién escribió, quién tradujo y desde qué lengua, o su camino se pierde.

---

<div align="center">

**[← Clase 30.23](../../30/23/README.md) · [📘 Bloque 30](../../../partes/30-bibliotecologia-catalogacion-y-preservacion.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 31.01 (otro bloque) →](../../31/01/README.md)**

[⏮ Bloque 29](../../../partes/29-revistas-y-publicaciones-seriadas.md) · [Bloque 31 ⏭](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
