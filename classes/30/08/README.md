<div align="center">

# 📗 Clase 30.08 — Catálogos en línea (OPAC) y descubrimiento

**Bloque 30 · Bibliotecología, catalogación y preservación · clase 8 de 24**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 30.07](../../30/07/README.md) · [📘 Bloque 30](../../../partes/30-bibliotecologia-catalogacion-y-preservacion.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 30.09 →](../../30/09/README.md)**

[⏮ Bloque 29](../../../partes/29-revistas-y-publicaciones-seriadas.md) · [Bloque 31 ⏭](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md)

</div>

---

**Roles que más usan esta parte:** [Indexador/a y documentalista](../../../roles/indexador-documentalista.md) · [Bibliotecario/a y catalogador/a](../../../roles/bibliotecario-catalogador.md) · [Archivista y especialista en preservación digital](../../../roles/archivista-preservacion-digital.md) · [Mediador/a lector y bibliotecario/a escolar](../../../roles/mediador-lector-bibliotecario-escolar.md)

## Antes de empezar

Has construido hasta ahora las piezas: la clasificación, las materias, la descripción, el registro MARC y las autoridades. Todas estaban pensadas para un momento que todavía no hemos observado: el instante en que alguien escribe algo en una caja de búsqueda. En esta clase te pones al otro lado de la pantalla.

Recuerda de la clase Descubribilidad en buscadores y catálogos, del bloque de metadatos, que encontrar depende de los datos y de cómo un sistema los ordena. Aquí estudiarás el catálogo de una biblioteca como lo usaría una persona con una necesidad real, y aprenderás a distinguir si un fallo está en los datos, en la interfaz, en la colección o en la forma de buscar.

Necesitas acceso a un catálogo en línea real (de una biblioteca pública, universitaria o nacional), una hoja para anotar y, si puedes, otra persona que busque sin que le digas cómo.

El caso es ficticio. Camila Cerda, encargada de la biblioteca de un instituto, recibe quejas: «el catálogo no encuentra nada». El profesorado dice que los libros están en los estantes y no salen; el alumnado, que salen demasiadas cosas sin relación. Camila tiene que averiguar qué ocurre de verdad. Producirás `informe-opac.md`: un informe de uso de un OPAC real con diez búsquedas, sus resultados y los problemas encontrados.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar qué es un OPAC, qué es un sistema de descubrimiento y en qué se diferencian.
2. Describir cómo un sistema indiza, compara y ordena resultados y qué puede y no puede saber.
3. Diseñar búsquedas de prueba que cubran título, autoría, materia, identificador y lenguaje coloquial.
4. Atribuir cada fallo a datos, interfaz, colección o estrategia con evidencia.
5. Evaluar la accesibilidad y la claridad de la interfaz desde el punto de vista de distintas personas.
6. Redactar recomendaciones priorizadas y verificables para mejorar un catálogo.

## Por qué importa

El catálogo en línea es, para muchas personas, la única conversación que tendrán con la biblioteca. Si responde con una pantalla vacía ante una pregunta razonable, concluyen que no hay nada y no vuelven. Si responde con cien resultados sin orden, se rinden. La colección, por buena que sea, queda detrás de un muro que nadie ve desde dentro.

Para quien publica, el OPAC es donde sus metadatos se ponen a prueba. Una materia genérica, un título sin variante o un nombre sin control hacen que la obra no aparezca cuando alguien la necesita, y nadie recibe un aviso.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Indexación | El sistema prepara listas de palabras y campos | Lo no indizado no se encuentra |
| Relevancia | Una regla decide el orden | El primer resultado parece el mejor |
| Facetas | Filtros por autor, fecha, formato | Permiten pasar de muchos a pocos |
| Disponibilidad | Dato de ejemplar en tiempo real | Evita viajes inútiles |
| Accesibilidad | Interfaz usable con teclado y lector | Sin ella hay personas excluidas |
| Registro de consultas | Lo que se busca y no se halla | Guía las mejoras |

## La idea, paso a paso

### Qué es un OPAC

**OPAC** significa catálogo de acceso público en línea. Es la interfaz por la que cualquiera consulta los registros de la biblioteca: qué tiene, dónde está, si está disponible, y a menudo permite renovar o reservar. No es la colección ni el sistema de gestión completo: es la ventana pública sobre una parte de él.

Detrás suele haber un **sistema integrado de gestión de bibliotecas**, que administra adquisiciones, catalogación, circulación y usuarios. El OPAC lee de ahí. Por eso un problema en la pantalla puede originarse en catalogación, en circulación o en la configuración del propio buscador.

Los catálogos de ficha de papel tenían una virtud y un límite: se buscaba por autor, título o materia en cajones ordenados, y solo por eso. El catálogo en línea busca por cualquier palabra y combina filtros. Gana en flexibilidad y pierde en transparencia, porque ya no ves el orden que te ofrece.

### Los sistemas de descubrimiento

Un **sistema de descubrimiento** permite buscar en una sola caja en varias fuentes: el catálogo local, bases de datos contratadas, revistas, repositorios. Para lograrlo suele construir un índice central con metadatos de muchos proveedores y lo consulta, en lugar de preguntar a cada fuente en el momento.

![Comparación entre el catálogo en línea de una biblioteca y un sistema de descubrimiento que busca en varias fuentes a la vez](../../../assets/diagramas/clases/30-08-2.svg)

La comparación muestra que el OPAC responde por la colección propia y que el descubrimiento amplía el alcance. Sostiene que más amplitud trae más resultados y también más problemas: duplicados, calidad desigual y la confusión entre «existe en una base» y «puedes leerlo». Deja de valer como frontera rígida, porque muchos sistemas actuales combinan ambas cosas y muestran en la misma pantalla los libros del estante y los artículos en línea.

Para Camila, el detalle práctico es este: si su buscador mezcla fuentes, al decir «no aparece» hay que saber en cuál se esperaba encontrarlo.

### Cómo se busca por dentro

Cuando escribes algo, ocurren varias cosas que casi nadie ve. El sistema separa el texto en palabras. Puede ignorar mayúsculas y tildes, o no. Puede eliminar palabras muy frecuentes. Puede añadir variantes, como plurales, o no. Compara esas palabras con **índices**, listas preparadas de antemano que apuntan a los registros. Y ordena.

Cada una de esas decisiones es configurable y explica fallos concretos. Si no ignora tildes, «arbol» no encontrará «árbol». Si elimina «no» como palabra vacía, una búsqueda sobre un título que la contenga puede cambiar. Si no indiza el campo de materias, los encabezamientos que tanto trabajaste no sirven en la búsqueda general.

![Secuencia de cinco etapas de una búsqueda: la persona escribe, el sistema interpreta, compara con índices, ordena resultados y la persona filtra](../../../assets/diagramas/clases/30-08-1.svg)

El recorrido muestra que la respuesta depende de varias etapas, no de una sola. Sostiene que antes de culpar al catalogador conviene saber qué hace el sistema con las palabras. Deja de valer para sistemas que usan otros métodos, como la búsqueda por similitud de significado, donde las etapas son menos visibles; aun así, las preguntas sobre datos, orden y filtros siguen siendo útiles.

### Operadores y búsqueda avanzada

Muchos catálogos permiten combinar términos. **Y** restringe: ambas palabras deben estar. **O** amplía: basta una. **NO** excluye. Las comillas buscan una frase exacta, y algunos sistemas usan un comodín para truncar, como buscar la raíz de una palabra con terminaciones distintas. No todos implementan lo mismo ni con los mismos símbolos: se consulta la ayuda y se prueba.

**Ejemplo.** «huertos Y ciudad» devuelve libros sobre huertos urbanos; «huertos O jardines» amplía; «jardines NO ornamentales» puede excluir lo que no se quiere, aunque también libros que mencionan la palabra de pasada. El operador de exclusión es potente y peligroso.

La búsqueda por campos, como «autor» o «materia», suele ser más precisa que la general, pero exige saber qué se busca y cómo está escrito.

### La relevancia no es la verdad

El orden por **relevancia** se calcula con reglas: por ejemplo, dar más peso a las coincidencias en el título que en una nota, o favorecer obras recientes o muy prestadas. Es útil y no es neutral. Una regla que favorece lo más prestado hará que lo ya popular se vea más y que lo raro se vea menos.

Pregúntate siempre por qué un resultado está primero. Si el sistema no lo explica, pruébalo: cambia el orden por fecha o por título y compara. Informa a las personas de que pueden cambiarlo.

### Facetas y disponibilidad

Las **facetas** son filtros derivados de los datos: autor, año, lengua, formato, materia, ubicación. Permiten reducir una lista larga. Su calidad es exactamente la de los datos: si la lengua está mal codificada, la faceta por lengua engaña; si las materias están dispersas, la faceta las muestra dispersas.

La **disponibilidad** combina el registro bibliográfico con datos de ejemplar: en qué sede, en qué estante, si está prestado, si es solo de sala. Un error aquí produce el fallo más irritante: la persona va, no encuentra, y deja de confiar. La comprobación periódica del inventario reduce ese problema.

### Las agrupaciones por obra

Algunos catálogos agrupan ediciones y formatos de una misma obra. Ahorra ruido y ayuda a elegir. También puede ocultar diferencias que importan, como la edición que un profesor pidió o la traducción concreta. Una buena interfaz agrupa y permite desplegar.

### Qué puede no saber el sistema

Un buscador no sabe lo que quieres. No entiende que «el libro azul de la mesa» se refiere a una cubierta. No infiere que «para mi hijo de ocho años» pide un público. Algunos sistemas intentan interpretar la intención; aun así, lo que no está en los datos no se puede recuperar. Por eso el personal sigue siendo necesario.

### Diseñar pruebas

Para evaluar un OPAC, diseña búsquedas que representen situaciones reales. Un conjunto razonable:

- Un título conocido, con y sin artículo inicial.
- Un título mal recordado, con una palabra errada.
- Una autora por un solo apellido.
- Un nombre con variantes, como los de la clase Control de autoridades.
- Un tema en lenguaje coloquial.
- El mismo tema con el término controlado.
- Un identificador, como el ISBN con y sin guiones.
- Una búsqueda que debería no encontrar nada.
- Una con filtro de público o lengua.
- Una orientada a disponibilidad.

Para cada una, escribe **antes** qué esperas. Sin expectativa previa, casi cualquier resultado parece aceptable.

### Clasificar la causa

![Cuatro cuadrantes de causas de una búsqueda fallida: datos, interfaz, colección y persona usuaria](../../../assets/diagramas/clases/30-08-3.svg)

El cuadro separa cuatro orígenes que desde fuera se ven igual: no encuentro. Sostiene que cada uno tiene su remedio y que repararlo en el cuadrante equivocado es perder tiempo. Deja de valer si se creen excluyentes: a menudo un fallo tiene dos causas a la vez, por ejemplo datos pobres y filtro poco visible.

Para atribuir causa, usa evidencia: abre el registro que esperabas y comprueba si el término está en un campo indizado; busca por otra vía; pide a otra persona que repita la búsqueda; consulta la colección en la estantería.

### La privacidad de las búsquedas

Lo que una persona busca puede revelar salud, orientación, problemas legales o creencias. Los registros de consultas son útiles para mejorar, pero deben recogerse sin identificar a nadie, con la menor retención posible y según la normativa. Si solo necesitas saber qué se busca y no se encuentra, no necesitas saber quién lo busca.

### Accesibilidad

Una interfaz accesible puede usarse con teclado, se lee con un lector de pantalla, tiene contraste suficiente, textos claros en los botones y mensajes de error comprensibles. Las pautas WCAG del W3C son la referencia habitual. Una comprobación sencilla: intenta completar una búsqueda entera sin ratón y con la pantalla ampliada. Si te atascas, otras personas también.

### Mensajes cuando no hay resultados

La pantalla vacía es una oportunidad o una pared. Un buen mensaje sugiere comprobar la escritura, ofrece términos relacionados, permite pedir ayuda o solicitar una compra o un préstamo entre bibliotecas. Un mensaje que solo dice «0 resultados» abandona a la persona.

### La ficha: la última parada antes de ir al estante

Cuando la lista de resultados hace su trabajo, la persona abre una ficha. Ahí decide si ese es el libro y si puede tenerlo. Una ficha útil pone primero lo que permite decidir: título completo y subtítulo, responsables con su función, edición y año, una materia o un resumen que aclare de qué trata, y la disponibilidad con la ubicación y la signatura bien visibles.

Lo que estorba es lo contrario: campos internos como el número de control, códigos sin traducir, notas de procesamiento pensadas para el personal y una lista larga de materias que se repiten entre sí. Mostrar todo no es ser transparente; es obligar a la persona a filtrar.

Comprueba también lo que falta. Si hay dos ediciones, ¿se ve cuál es más reciente? Si es una traducción, ¿se ve quién tradujo? Si el ejemplar es de sala, ¿lo dice antes de que la persona suba al segundo piso? Si el libro está en préstamo, ¿ofrece reservar o buscar otro ejemplar? Cada una de estas preguntas corresponde a un dato del registro o del ejemplar que alguien puede haber dejado sin rellenar, y la ficha es el lugar donde esa omisión se hace visible.

Haz esta comprobación con un registro tuyo de la práctica anterior. Si al verlo como lectora descubres que no puedes responder una de las preguntas, vuelve al registro, localiza el campo y corrígelo; después anota en tu informe que el problema era de datos, no de la pantalla.

### Enlaces que hacen crecer una búsqueda

El buen catálogo no termina en la ficha. Permite pulsar una materia y ver los demás libros de ese tema, tocar un nombre y ver sus obras, recorrer la serie, ver qué más hay en ese número de clasificación. Cada salto convierte un dato catalogado en una ruta. Si los campos no son enlaces o los enlaces llevan a búsquedas mal armadas, ese trabajo queda oculto.

Comprueba en tu prueba cuántos de esos saltos funcionan. A veces se descubre que una materia enlaza a una búsqueda de texto libre y trae libros que no la tienen, porque el sistema busca las palabras y no el encabezamiento.

### El móvil y las pantallas pequeñas

Muchas personas consultan el catálogo desde el teléfono, de pie, con prisa. Una ficha que obliga a desplazarse para ver la disponibilidad, o un botón de reserva fuera de la pantalla, convierte un sistema correcto en uno inútil. Prueba en pantalla pequeña antes de dar por buena cualquier mejora.

### Interoperabilidad

El catálogo no vive solo. Sus registros pueden aparecer en catálogos colectivos o en buscadores mediante protocolos de consulta o de recolección. Algunos, como Z39.50 o SRU, permiten que un programa consulte a otro. Esto amplía la visibilidad de las obras y también propaga errores, por lo que la calidad en origen importa fuera de la propia biblioteca.

### Seguir una búsqueda de principio a fin

Veamos un recorrido entero con una necesidad inventada, para que se note cuántas decisiones caben en unos segundos. Una estudiante escribe «pajaros ciudad guia». El sistema, según cómo esté configurado, puede ignorar las tildes ausentes y encontrar «pájaros», o no. Busca las tres palabras en los campos indizados. Halla catorce registros: algunos las tienen en el título, otros en una nota, otros en la materia. Los ordena con su regla.

La estudiante ve primero un libro sobre aves de jaula, porque una nota menciona «ciudad» y el título contiene «pájaros». El libro que necesitaba, una guía de observación urbana, está en el séptimo lugar: su título dice «aves», no «pájaros». Aquí conviven dos causas. El término que usó ella no coincide con el del libro, y no hay una remisión entre ambos. Y la relevancia premia coincidencias literales.

Ella puede usar una faceta de materia, si la interfaz la muestra, y encontrar el tema «aves urbanas» u otro que la biblioteca use. O puede rendirse. La diferencia entre las dos cosas depende de que la faceta sea visible, de que su etiqueta se entienda y de que la materia esté asignada. Quien evalúa el catálogo debe observar cada uno de esos puntos por separado: con una respuesta general, «no funciona», no se arregla nada.

### Las palabras de la pantalla

El lenguaje de la interfaz es parte del servicio. «Ejemplar no circulante», «signatura», «reserva» o «depósito» son términos internos que muchas personas no comprenden. Si un botón dice «hacer petición» y otro «reservar», alguien puede creer que son cosas distintas. Un catálogo claro usa palabras del público o explica las del oficio junto a donde aparecen.

Haz la prueba de leer en voz alta las etiquetas de la ficha a una persona que no sea del sector. Anota dónde pregunta «¿qué significa?». Cada pregunta señala un texto que conviene reescribir, y es un cambio barato comparado con una migración.

### Resultados duplicados y agrupaciones

El ruido más habitual en un sistema de descubrimiento son los duplicados: el mismo artículo que llega por dos proveedores, el mismo libro en papel y electrónico, dos registros del mismo ejemplar creados por una importación descuidada. Algunos sistemas agrupan automáticamente comparando identificadores y títulos. La agrupación puede equivocarse en las dos direcciones: separar lo que es igual por una diferencia mínima en la puntuación, o unir ediciones distintas porque comparten título.

Cuando pruebes, abre grupos y comprueba que todo lo que contienen es lo que parece. Si en un grupo aparece una traducción junto al original sin indicarlo, anótalo: una persona que necesita la versión en una lengua concreta podría pedir la equivocada.

### Disponibilidad que miente

La disponibilidad es el dato más volátil y el que más daño hace cuando falla. Un ejemplar puede figurar como disponible y estar perdido, mal colocado, en una mesa de la sala o esperando a ser devuelto a su sitio. La pantalla solo conoce lo que alguien registró.

La comprobación más honesta es caminar. Toma veinte ejemplares marcados como disponibles y búscalos en la estantería. Anota cuántos están, cuántos aparecen en otro sitio y cuántos no aparecen. Ese porcentaje es una medida útil de la fiabilidad del catálogo y también del trabajo de colocación. No lo conviertas en culpa personal: muchas veces la causa es un procedimiento, como no registrar el uso en sala o no revisar los carros.

### Lo que dicen las consultas fallidas

Cada búsqueda sin resultados es una pregunta que la biblioteca no respondió. Juntadas y sin identificar a nadie, muestran patrones: erratas recurrentes, términos coloquiales sin remisión, temas que se piden y no están, confusiones sobre cómo buscar.

Léelas en tres montones. En el primero, lo que se arregla en los datos: falta una variante, una materia, un identificador. En el segundo, lo que se arregla en la configuración o el texto: ignorar tildes, sugerir correcciones, explicar mejor. En el tercero, lo que se arregla en la colección: nada sobre un tema que la gente busca. Este último montón se entrega a quien selecciona y es la conexión más directa entre la pantalla y las compras.

### Probar con personas

Una prueba con usuarios no necesita un laboratorio. Pide a tres o cuatro personas que realicen tareas concretas, por ejemplo encontrar un libro sobre un tema y saber si pueden llevárselo, y observa sin ayudar. Anota dónde dudan, qué escriben y qué no ven. Pídeles que digan en voz alta lo que piensan.

Explica que se evalúa el sistema y no a ellas, pide permiso, no grabes datos personales y deja que abandonen cuando quieran. Tres personas no representan a una comunidad, pero revelan los problemas más evidentes, que suelen ser los que más pesan. No conviertas sus reacciones en estadística.

### Cuando el problema es del proveedor

Muchas bibliotecas no controlan el código del buscador. Pueden configurar algunas cosas y pedir otras. Una buena petición describe la conducta observada, los pasos para reproducirla, lo que se esperaba y el impacto. «El buscador funciona mal» no se puede tratar; «al escribir un ISBN con guiones no se encuentra un registro que sí aparece sin ellos; adjunto dos ejemplos» sí.

Lleva registro de lo pedido, la respuesta y la fecha, porque las mejoras pueden tardar o no llegar, y la biblioteca debe poder explicar qué ha hecho y qué no está en su mano.

### Ordenar mejoras

No todo se puede arreglar a la vez. Prioriza por tres preguntas: ¿cuántas personas afecta?, ¿qué gravedad tiene (no encuentra frente a encuentra con molestia)? y ¿cuánto cuesta corregirlo? Un cambio de configuración que hace que las tildes no importen puede resolver más que un mes de catalogación; una campaña de limpieza de autoridades puede ser larga y necesaria.

## Ejemplo guiado

### Caso 1: el catálogo de Camila

Los hechos son ficticios. Camila diseña diez búsquedas y anota antes lo que espera.

1. «la ciudad y los pájaros» (título de un libro que tiene): aparece, pero en la posición ocho. Causa probable: la relevancia da peso a otros campos; además el artículo se ordena mal.
2. «ciudad pajaros», sin tildes: no aparece. Causa: interfaz o configuración.
3. El apellido de una autora con dos apellidos, solo el segundo: no aparece. Causa: falta la variante de autoridad.
4. «medio ambiente»: seis libros. Con «ecología», catorce distintos. Causa: materias dispersas.
5. «libros para la ansiedad»: cero. Causa: estrategia y falta de remisión; hay materias de salud mental con otro nombre.
6. ISBN con guiones: no aparece; sin guiones, sí. Causa: normalización del identificador.
7. «diccionario inglés»: aparece. Bien.
8. Un tema que sabe que no tiene: mensaje «0 resultados», sin ayuda. Causa: interfaz.
9. Filtro por lengua «francés»: tres libros, pero la estantería tiene cinco. Causa: datos, el campo de lengua está mal en dos.
10. Un libro marcado como disponible que no está en el estante: inventario.

**Antes:** «el catálogo no encuentra nada». **Después:** diez hechos con su causa probable, separados en configuración (2, 6), datos (3, 4, 9), inventario (10), interfaz (8) y estrategia (5), con uno que necesita investigar (1).

### Caso 2: priorizar

Camila puntúa cada problema por alcance, gravedad y coste. Las tildes y el ISBN son baratos y graves: van primero, pidiendo al proveedor que ajuste la configuración. La lengua mal codificada es un trabajo acotado de dos horas. Las materias dispersas requieren un plan de varias semanas con la lista elegida. El mensaje sin resultados se mejora con un texto. El inventario se programa al final del trimestre.

No promete plazos que no controla. Y añade una medida de verificación: repetir las diez búsquedas tras cada cambio y anotar el resultado.

### Caso 3: una prueba con tres personas

Camila pide a una profesora, a un alumno de catorce años y a una madre voluntaria que encuentren «algo para entender el cambio climático que se entienda» y digan si pueden llevárselo. Todo lo que sigue es inventado.

La profesora busca «cambio climático», encuentra treinta resultados y usa la faceta de año. Encuentra su libro y la ficha le dice que está disponible. Tardó poco. El alumno escribe «calentamiento», obtiene tres resultados, uno de ellos sobre calentamiento antes de hacer deporte, y cree que la biblioteca no tiene más. La madre escribe la frase completa que le encargaron y recibe cero resultados.

Camila no interrumpe. Después anota tres cosas: la palabra del alumno no remite al término usado; un resultado sobre deporte aparece por homonimia sin distinguir; las frases largas fallan y la pantalla no ayuda. Propone añadir remisiones, revisar cómo se indiza y escribir un mensaje útil. La prueba no midió a la comunidad, pero mostró en media hora tres fallos que las diez búsquedas propias no habían revelado, porque Camila ya sabía cómo preguntar.

### Cómo presentar el informe

Un buen informe se lee en dos niveles. La primera página dice qué se probó, qué se encontró y qué se propone hacer primero, en frases que entienda quien decide el presupuesto. El resto guarda las pruebas: la tabla de búsquedas, las capturas sin datos personales y los registros que se abrieron.

Separa lo que viste de lo que interpretas. «La búsqueda por ISBN con guiones no devolvió el libro» es un hecho; «el proveedor no normaliza el identificador» es una hipótesis hasta comprobarlo. Si el informe mezcla ambas, cualquier error en la hipótesis desacredita los hechos. Y acompaña cada recomendación con la forma de verificarla, para que dentro de un mes alguien pueda decir si se cumplió.

## Práctica

### Taller: diez búsquedas en un OPAC real

**Materiales.** Un catálogo público en línea; la lista de diez tipos de búsqueda; una hoja; teclado sin ratón para la parte de accesibilidad. Tiempo: 100 minutos.

1. **Contexto (10 min).** Anota qué biblioteca, qué cubre su catálogo y si parece tener descubrimiento. Guarda la fecha.
2. **Expectativas (15 min).** Escribe las diez búsquedas y qué esperas antes de ejecutarlas.
3. **Ejecución (30 min).** Registra resultados, posición del que buscabas y número total.
4. **Diagnóstico (20 min).** Abre registros y atribuye causa. Marca la certeza: comprobada, probable o desconocida.
5. **Accesibilidad (10 min).** Repite dos búsquedas solo con teclado y ampliando al doble.
6. **Recomendaciones (15 min).** Tres, priorizadas, cada una con cómo se comprobaría.

**Entregables.** `informe-opac.md` con contexto, tabla de búsquedas, diagnóstico y recomendaciones.

**Ética.** No pruebes intentando acceder a cuentas ajenas ni a zonas restringidas. No hagas consultas masivas que puedan sobrecargar el servicio. Describe, no ridiculices: el informe sirve para mejorar.

## Ejercicios

### 1. Predice el resultado

Explica qué sería distinto entre buscar «árbol», «arbol» y «árboles» en un sistema sin normalizar.

**Criterio:** nombra tildes y plural, y propone la prueba. **Pista:** depende de la configuración, no del catalogador.

### 2. Atribuye la causa

Un libro no aparece por traductor. Lista tres causas posibles y cómo descartarías cada una.

**Criterio:** dato ausente, campo no indizado, forma de nombre. **Solución comentada:** abre el registro; si el nombre está en un campo de texto y no en un punto de acceso, el problema es de catalogación o de indexación.

### 3. Mejora un mensaje

Reescribe «0 resultados» para que ayude.

**Criterio:** ofrece al menos dos caminos sin prometer lo que la biblioteca no hace. **Pista:** ortografía, términos relacionados, preguntar.

### 4. Relevancia sospechosa

Un buscador muestra primero un manual antiguo. Propón tres hipótesis y cómo probarlas.

**Criterio:** cada hipótesis tiene una prueba cambiando orden o palabras.

### 5. Privacidad

Diseña el registro de consultas fallidas sin identificar personas.

**Criterio:** define qué se guarda, cuánto tiempo y quién lo ve. **Pista:** la marca temporal exacta puede identificar a alguien en un centro pequeño.

### 6. Faceta engañosa

La faceta «formato» muestra «libro» para audiolibros. Describe el origen probable y el arreglo.

**Criterio:** relaciona con campos de tipo de contenido y de soporte y pide una muestra.

### 7. Compara dos catálogos

Ejecuta las mismas cinco búsquedas en dos catálogos de bibliotecas distintas y describe las diferencias de resultados, de orden y de mensajes.

**Criterio de aceptación:** separa las diferencias que se deben a la colección de las que parecen deberse al sistema o a los datos, y justifica cada atribución con una prueba. **Pista:** busca un libro que ambas tengan, para aislar el efecto de la colección. **Solución comentada:** si una encuentra sin tildes y la otra no con el mismo registro visible, la diferencia es de configuración; si una no tiene el libro, no es un fallo de búsqueda.

### 8. Explica un fallo a quien decide

Elige un fallo de tu informe y escribe cuatro frases para una persona que no conoce el catálogo: qué pasa, a quién afecta, qué propones y cómo sabremos que se arregló.

**Criterio de aceptación:** no usa jerga sin explicarla y no promete lo que no controlas. **Pista:** empieza por la persona afectada y no por el campo del registro. **Solución comentada:** si tu primera frase contiene una etiqueta MARC, reescríbela en términos de lo que alguien intenta hacer y no consigue.

### Volver a probar

Un informe sin segunda vuelta queda a medias. Fija una fecha para repetir las mismas búsquedas, con las mismas palabras y en el mismo orden, y coloca los resultados en columnas junto a los anteriores. La comparación te dirá si el cambio resolvió el problema, si lo trasladó a otro sitio o si no tuvo efecto.

Presta atención a los efectos secundarios. Hacer que el buscador ignore tildes mejora muchas búsquedas, pero puede juntar palabras que solo se distinguían por ellas. Añadir una remisión puede traer resultados de un tema cercano que no se esperaba. Ampliar la relevancia de las materias puede bajar el título exacto que antes salía primero. Ninguno de estos efectos invalida la mejora, y todos deben anotarse para poder decidir con el conjunto a la vista.

Si una mejora no se nota, no concluyas que el diagnóstico era falso sin comprobar antes que el cambio se aplicó: muchas configuraciones solo tienen efecto después de reconstruir los índices, y un registro corregido puede tardar en aparecer. Anota cuándo se hizo el cambio y cuándo lo volviste a probar, para que otra persona pueda reproducirlo. Guarda también las búsquedas que ya funcionaban: la segunda vuelta sirve para confirmar que siguen funcionando, porque una mejora que arregla tres fallos y rompe dos aciertos no es una mejora clara y conviene saberlo antes de darla por buena. Si ocurre, revisa qué ajuste lo causó, deshazlo si hace falta y anota la razón junto al resultado, para que quien venga después no repita la prueba a ciegas ni vuelva a proponer un cambio que ya se descartó con motivo.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Culpar al usuario | No se prueba el sistema | Repetir la búsqueda con expectativa |
| Probar solo títulos conocidos | Se busca lo que ya se sabe | Incluir lenguaje coloquial y errores |
| Ignorar el orden | Se cuentan resultados, no posiciones | Anotar dónde sale lo buscado |
| Corregir registros cuando el fallo es de configuración | No se diagnosticó | Separar causas antes de actuar |
| Confundir existe con disponible | Se mezclan fuentes | Mostrar claramente acceso y ubicación |
| Guardar consultas identificables | Se recoge por si acaso | Minimizar y anonimizar |
| Prometer plazos sin control | Se quiere tranquilizar | Separar lo propio de lo del proveedor |

El más grave es corregir sin diagnosticar, porque consume tiempo y no resuelve. El segundo es evaluar con búsquedas fáciles: un OPAC puede pasar con títulos exactos y fallar con cualquier pregunta real.

## Autoevaluación

**1. ¿En qué se diferencia un OPAC de un sistema de descubrimiento?**

<details><summary>Respuesta</summary>

El OPAC consulta el catálogo de la biblioteca; el descubrimiento busca a la vez en varias fuentes mediante un índice común o consultas combinadas.

</details>

**2. ¿Por qué el primer resultado no es necesariamente el mejor?**

<details><summary>Respuesta</summary>

Porque el orden sigue reglas configuradas, que pueden favorecer campos, fechas o popularidad, no la pertinencia para la persona.

</details>

**3. Un ISBN con guiones no encuentra el libro. ¿Qué hipótesis haces?**

<details><summary>Respuesta</summary>

Que el sistema no normaliza el identificador; se prueba sin guiones y se revisa la configuración y cómo está registrado.

</details>

**4. ¿Qué es una faceta y de qué depende su calidad?**

<details><summary>Respuesta</summary>

Un filtro calculado a partir de datos del registro; es tan fiable como esos datos estén codificados.

</details>

**5. ¿Por qué escribir la expectativa antes de buscar?**

<details><summary>Respuesta</summary>

Para no dar por bueno cualquier resultado y poder decir si el sistema cumplió.

</details>

**6. ¿Cómo distingues un hueco de colección de un fallo de datos?**

<details><summary>Respuesta</summary>

Comprobando por otras vías, con términos alternativos y en la estantería. Si no hay ningún ejemplar, es la colección.

</details>

**7. ¿Qué prueba mínima de accesibilidad harías?**

<details><summary>Respuesta</summary>

Completar una búsqueda con solo teclado y con ampliación, y revisar que un lector de pantalla pueda identificar los botones.

</details>

**8. ¿Qué datos de consultas guardarías?**

<details><summary>Respuesta</summary>

El texto buscado sin resultado y agregados, sin identificar a la persona y con retención corta, según la norma aplicable.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| OPAC | OPAC | Catálogo público en línea de una biblioteca. |
| Sistema de descubrimiento | discovery system | Buscador que integra varias fuentes. |
| Índice | index | Estructura preparada para encontrar registros. |
| Relevancia | relevance ranking | Orden calculado de los resultados. |
| Faceta | facet | Filtro derivado de los datos. |
| Operador booleano | boolean operator | Y, O, NO para combinar términos. |
| Truncamiento | truncation | Búsqueda por la raíz de una palabra. |
| Ruido | noise | Resultados no pertinentes. |
| Silencio | silence | Pertinentes que no aparecen. |
| Disponibilidad | availability | Estado actual de un ejemplar. |

## Evidencia y criterio de aceptación

El artefacto es `informe-opac.md`: un informe de uso de un OPAC real con diez búsquedas, resultados y problemas encontrados.

Lista de verificación:

- Biblioteca, fecha y alcance del catálogo indicados.
- Diez búsquedas de tipos variados con expectativa previa.
- Resultados y posición anotados.
- Causa atribuida con grado de certeza.
- Comprobación de teclado y ampliación.
- Tres recomendaciones priorizadas y verificables.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Impresiones generales sin búsquedas reproducibles. |
| Suficiente | Diez búsquedas documentadas con problemas y causas probables. |
| Sólido | Además distingue causas con pruebas, incluye accesibilidad y propone cómo verificar mejoras. |

## Límites

Los catálogos y sus configuraciones cambian; lo observado vale para su fecha. No conoces el interior del sistema desde fuera, así que las causas técnicas son hipótesis. No tratamos la selección de software ni su instalación. Los datos de consultas están sujetos a la ley de protección de datos aplicable; no es asesoría legal.

### ¿Un buscador con IA resuelve los problemas?

Puede entender mejor preguntas vagas, pero también inventar respuestas, mezclar fuentes o presentar como existente un libro que no está. Si se usa, debe mostrar de dónde sale cada resultado y permitir comprobarlo. Declara su uso.

Sobre derechos y ética: no copies interfaces ni textos protegidos en tu informe más allá de lo necesario, y respeta las condiciones de uso del servicio que evalúas.

## Fuentes

- W3C, *Web Content Accessibility Guidelines (WCAG)*. Qué respalda: criterios de accesibilidad de interfaces web. (sugerida, no consultada en esta versión)
- NISO, *Z39.50 Information Retrieval Application Service Definition and Protocol Specification*. Qué respalda: la consulta entre sistemas. (sugerida, no consultada en esta versión)
- Library of Congress, *SRU (Search/Retrieval via URL)*. Qué respalda: un protocolo de búsqueda por web. (sugerida, no consultada en esta versión)
- Marshall Breeding, informes sobre sistemas de gestión y descubrimiento en bibliotecas. Qué respalda: el panorama de estos sistemas. (sugerida, no consultada en esta versión)
- IFLA, *Statement of International Cataloguing Principles* (2016). Qué respalda: el catálogo al servicio de las necesidades de la persona usuaria. (sugerida, no consultada en esta versión; existencia vista solo en resultados de búsqueda)

## Conexiones y siguiente paso

El catálogo depende de Registros MARC en la práctica, Control de autoridades y Encabezamientos de materia y tesauros. Enlaza con Descubribilidad en buscadores y catálogos, del bloque de metadatos, y prepara Simulador: auditoría de un catálogo.

La siguiente clase, Colecciones: selección, desarrollo y expurgo, atiende el último cuadrante de la figura: cuando la búsqueda no encuentra porque la biblioteca no tiene, y cómo se decide qué entra y qué sale.

---

<div align="center">

**[← Clase 30.07](../../30/07/README.md) · [📘 Bloque 30](../../../partes/30-bibliotecologia-catalogacion-y-preservacion.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 30.09 →](../../30/09/README.md)**

[⏮ Bloque 29](../../../partes/29-revistas-y-publicaciones-seriadas.md) · [Bloque 31 ⏭](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
