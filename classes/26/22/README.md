<div align="center">

# 📗 Clase 26.22 — Auditoría de accesibilidad de un libro existente

**Bloque 26 · Digital publishing, EPUB y accesibilidad · clase 22 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 26.21](../../26/21/README.md) · [📘 Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 27.01 (otro bloque) →](../../27/01/README.md)**

[⏮ Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [Bloque 27 ⏭](../../../partes/27-metadatos-identificadores-y-descubribilidad.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md) · [Especialista en accesibilidad editorial](../../../roles/especialista-accesibilidad.md) · [Especialista en metadatos e ONIX](../../../roles/especialista-metadatos-onix.md) · [Archivista y especialista en preservación digital](../../../roles/archivista-preservacion-digital.md)

## Antes de empezar

En el proyecto anterior construiste un EPUB accesible y lo sometiste a tus propias pruebas. Ahora cambias de papel: recibes un libro que otra persona hizo, que ya está publicado, y debes decir qué tan accesible es, con qué evidencia y qué habría que hacer. Traes la estructura semántica y el orden de lectura, las pruebas con lectores de pantalla y usuarios, la validación, los metadatos de accesibilidad y el panorama normativo.

El caso conductor es inventado. Rodrigo Robledo, personaje ficticio, representa a una biblioteca comunitaria que ofrece a sus usuarios «Historias del puerto», un libro de relatos y fotografías publicado hace unos años bajo una licencia abierta. Una usuaria que usa lector de pantalla se quejó: «no puedo saber dónde empieza cada relato». Rodrigo pide una auditoría. No quiere un sermón ni una lista interminable; quiere saber qué pasa, qué es grave y qué se puede hacer.

Vas a producir un informe de auditoría con alcance, método, herramientas, pruebas con lector de pantalla, hallazgos por criterio, gravedad, recomendaciones priorizadas y plan de corrección. Un requisito previo: audita solo un libro que tengas permiso para examinar o que sea de licencia abierta, y trabaja sobre una copia.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Definir el alcance y los límites de una auditoría y obtener el permiso que corresponda.
2. Elegir un método reproducible que combine revisión del archivo, herramientas y pruebas de uso.
3. Registrar hallazgos con evidencia que otra persona pueda repetir.
4. Vincular cada hallazgo a un principio de accesibilidad y a una acción concreta.
5. Clasificar por gravedad y extensión y priorizar un plan de corrección.
6. Redactar conclusiones que distingan lo comprobado, lo inferido y lo supuesto, sin exagerar ni minimizar.

## Por qué importa

Una auditoría mal hecha hace daño de dos maneras. Si es superficial, da tranquilidad falsa: el libro pasa un comprobador automático y nadie vuelve a mirarlo. Si es desmesurada, llena cien páginas de observaciones sin prioridad y el responsable no sabe por dónde empezar, así que no empieza. La buena auditoría permite actuar.

También tiene una dimensión de respeto. Quien escribió el libro, quien lo maquetó y quien lo publicó trabajaron con las herramientas y conocimientos que tenían. El informe juzga el libro y no a las personas, y dice lo que funciona además de lo que falla.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Alcance | Se declara qué se revisó y qué no | Evita que se lea como certificación total |
| Método | Criterios y pasos repetibles | Otra persona puede verificar |
| Evidencia | Ubicación, acción y resultado | Convierte opiniones en hallazgos |
| Gravedad | Según el efecto en el acceso | Ordena el trabajo |
| Recomendación | Acción concreta en el origen | Permite corregir |
| Honestidad | Distingue certeza y duda | Protege a lectores y a responsables |

## La idea, paso a paso

### Qué es una auditoría y qué no

Una **auditoría de accesibilidad** es un examen sistemático de un producto frente a criterios declarados, con un resultado documentado. No es una opinión general («el libro me parece bien»), ni un mero informe de una herramienta, ni una certificación legal. Una certificación, cuando existe, la otorga quien tiene facultades para ello según un esquema definido; tu informe describe lo que observaste.

Distingue también auditar de arreglar. Puedes proponer cómo corregir, pero si corriges mientras auditas dejas de saber qué encontraste. Primero registra, después repara.

### El permiso y los datos

Un libro publicado no es tuyo para copiarlo, modificarlo o difundirlo. Si auditas una obra ajena, necesitas permiso del titular o una licencia que lo permita, y aun así respeta sus condiciones. No publiques fragmentos extensos en tu informe: cita lo mínimo necesario para identificar el problema. Si el archivo está protegido, no lo desprotejas: audita lo que puedas por las vías legítimas y declara la limitación. Depende de la ley aplicable; no es asesoría legal.

Acuerda también quién verá el informe. Un informe de accesibilidad puede contener datos de la biblioteca, de la usuaria que se quejó o de la plataforma. No pongas nombres de personas que prueban sin su consentimiento.

### Reunir el contexto antes de abrir el archivo

Antes de mirar el libro conviene saber para qué se quiere la auditoría y para quién. No es lo mismo un sello que prepara una nueva edición, una biblioteca que decide si ofrecer un título o una persona que reclama porque no puede leerlo. El propósito cambia la profundidad, el orden y la forma de las conclusiones.

Haz unas pocas preguntas y anota las respuestas. ¿Qué motivó el encargo? ¿Quién lee el libro y con qué aparatos? ¿Hay quejas concretas? ¿Se puede modificar la obra o solo informar? ¿Quién tomará las decisiones y en qué plazo? ¿Existe una versión fuente, además del archivo publicado? La última es decisiva, porque sin fuente las correcciones se harán sobre el archivo de salida, con más riesgo y menos mantenimiento.

Escribe también qué no prometes. Si el encargo pide «certificar que cumple», responde con precisión que puedes auditar frente a criterios declarados e informar, y que la certificación o el dictamen legal son otra cosa. Aclararlo al principio evita decepciones al final.

### Delimitar el alcance

El alcance responde a: qué obra y versión, qué formato, qué partes, frente a qué criterios, con qué herramientas, en qué aparatos, con qué fecha y qué queda fuera. Si el libro es largo, se audita una **muestra** representativa, elegida con criterio y declarada: la portada y créditos, el índice, un capítulo típico, cada tipo de elemento (tabla, imagen, nota, fórmula) al menos una vez y todo lo que la queja mencione.

Ejemplo del caso: el libro tiene doce relatos, veinte fotografías, un índice, notas de la editora y un mapa. Se audita la navegación completa, tres relatos, todas las fotografías con su texto alternativo, el mapa y las notas. No se auditan los otros nueve relatos en detalle, aunque sí se comprueba que sus encabezados existan.

Contraejemplo: «revisé el libro» sin decir cuánto. El lector del informe supondrá todo, y tú solo viste dos capítulos.

### Cómo elegir una muestra que no engañe

Una muestra es una apuesta razonada: lo que veas en ella se usará para hablar del libro. Elige con tres criterios. **Variedad**: incluye cada tipo de contenido que aparezca. **Riesgo**: añade lo que suele fallar, como tablas, gráficos, notas, fórmulas, fragmentos en otro idioma y páginas con diseño especial. **Uso**: incluye el recorrido que un lector hace de verdad, desde abrir hasta encontrar y volver.

Añade además una parte elegida al azar, por ejemplo un capítulo cualquiera, para no confirmar solo tus sospechas. Y antes de cerrar, pregúntate: si hubiera un problema grave en lo que no miré, ¿lo habría detectado alguna comprobación global, como la validación o el comprobador automático? Lo global cubre algunas cosas, como idioma declarado o alternativas ausentes, y deja otras, como la calidad de las descripciones, sin mirar. Dilo en los límites.

Si la muestra revela un patrón, amplíala para confirmarlo antes de extender la conclusión. Si el patrón se sostiene en más capítulos, puedes inferir con más fundamento; si no, ajusta el hallazgo.

### Elegir los criterios

Los criterios permiten que el juicio no dependa del gusto. Para un EPUB, las referencias razonables son la especificación EPUB Accessibility y las pautas WCAG, con sus cuatro principios: perceptible, operable, comprensible y robusto. Indica qué versión usas y qué nivel tomas como objetivo. Cada hallazgo se vincula a un principio y, cuando puedas, a un criterio concreto; consulta el texto para no citarlo mal.

Cuando el libro está en el ámbito de una norma legal, como se estudió en la clase de normativa, añade una columna aparte con el requisito correspondiente, sin afirmar incumplimiento legal: esa conclusión la toma quien tiene competencia. Puedes decir «este hallazgo se relaciona con el requisito de navegación del anexo de la directiva», con la cautela de que no es un dictamen.

### Qué funciona también se registra

Un informe que solo enumera fallos pierde información útil. Anota lo que sí funciona, con la misma precisión: «la tabla de contenido enlaza a los doce relatos», «el texto se amplía sin recortes en las dos aplicaciones probadas», «el idioma está declarado». Esto tiene tres efectos. Quien corrige sabe qué no tocar. La usuaria o la biblioteca saben qué pueden usar ya, mientras se arregla el resto. Y el equipo original recibe una valoración justa, lo que hace más probable que actúe.

No infles esta sección para suavizar un bloqueo. Cada punto positivo necesita la misma evidencia que los negativos.

### El método en seis fases

![Secuencia de seis fases de una auditoría de accesibilidad: acordar alcance, preparar método, explorar, probar, clasificar hallazgos e informar](../../../assets/diagramas/clases/26-22-1.svg)

Las fases avanzan desde el acuerdo hasta el informe. La secuencia sostiene que las pruebas de uso vienen después de explorar el archivo, porque al saber cómo está hecho puedes elegir mejor qué tareas probar. Deja de valer como orden rígido en una auditoría urgente a partir de una queja: entonces se empieza reproduciendo la queja y luego se completa el método.

### Explorar el archivo

Trabaja sobre una copia. Ábrela como archivo comprimido o con un editor y mira: el documento del paquete, los metadatos, el manifiesto, el spine, el documento de navegación, las hojas de estilo y algunos documentos de contenido. Pasa EPUBCheck y un comprobador automático como Ace by DAISY y guarda sus informes completos con la versión usada.

Preguntas guía en esta fase: ¿existe el documento de navegación y coincide con los encabezados? ¿Los encabezados son etiquetas de encabezado o texto en negrita? ¿Las imágenes tienen texto alternativo, o están marcadas como decorativas, o ninguna de las dos cosas? ¿Hay texto en forma de imagen? ¿El idioma está declarado? ¿Las tablas tienen cabeceras? ¿Hay estilos que fijen tamaños o colores? ¿Qué declaran los metadatos de accesibilidad y qué muestra el contenido?

Para cada dato anota dónde: archivo y línea o fragmento. La ubicación exacta es la mitad de la evidencia.

### Cómo leer un informe automático

Un comprobador automático entrega una lista de mensajes con gravedades propias. No las copies sin más. Para cada mensaje decide si es un fallo real, un falso positivo o algo que requiere juicio. Una imagen sin texto alternativo suele ser un fallo real, pero puede ser decorativa y estar mal marcada: la corrección es distinta. Un aviso sobre un encabezado vacío puede deberse a un adorno mal maquetado.

Agrupa los mensajes repetidos en un solo hallazgo con el número de casos, y abre algunos para comprobar que la herramienta acierta. Luego busca lo que la herramienta no ve: descripciones erróneas, orden de lectura absurdo, tablas con sentido perdido, enlaces que llevan a otro sitio, contraste en imágenes con texto. Esa segunda búsqueda es el trabajo que distingue una auditoría de un escaneo.

Guarda el informe completo como anexo. Quien verifique podrá comparar la versión nueva con la antigua y ver si los mensajes desaparecen.

### Probar el uso

El archivo puede parecer correcto y ser incómodo, o al revés. Define tareas como hiciste en el proyecto, incluida la de la queja. Ejecuta con lector de pantalla, con teclado, con letra muy grande y con tema oscuro, en al menos dos aplicaciones. Para cada tarea anota qué hiciste, qué oíste o viste y qué esperabas.

Ejemplo de registro: «Aplicación X, versión indicada, sistema indicado, lector de pantalla indicado. Tarea: saltar al relato tres por encabezados. Resultado: la lista de encabezados está vacía. Esperado: un encabezado por relato». Esto es evidencia reproducible. En cambio, «la navegación está mal» no lo es.

Si hay personas usuarias que puedan colaborar, con consentimiento, tareas y compensación justa, su observación es muy valiosa. Indica en el informe si participaron y cuántas, sin datos que las identifiquen, y no generalices lo que dijo una como si fuera de todas.

### Las tareas que no pueden faltar

Para que dos auditores obtengan resultados comparables, parte de una lista común y añade las tareas propias del libro. Abrir el libro y saber qué es. Encontrar la tabla de contenido y saltar a un capítulo. Moverse por encabezados. Recorrer una imagen informativa y decir qué aporta. Leer una tabla y contestar una pregunta sobre ella. Abrir una nota y volver. Cambiar el tamaño de letra y el tema. Cerrar y reanudar.

Añade la tarea de la queja tal como la describió la persona, con sus palabras, y prueba a reproducirla en su aplicación y sistema si puedes saber cuáles son. Si no logras reproducirla, no la descartes: registra en qué condiciones lo intentaste y pregunta más. Muchas quejas reales dependen de una combinación concreta de programa, ajustes y lector de pantalla.

Cuida el orden. Haz las tareas antes de mirar demasiado el código de la parte que pruebas, para no resolver con tu conocimiento interno lo que un lector no sabría. Y anota también el esfuerzo: completar una tarea en dos gestos no es lo mismo que completarla tras cinco intentos.

### Cómo se escribe un hallazgo

Un buen hallazgo tiene campos fijos: identificador, título corto, ubicación, pasos para reproducir, resultado observado, resultado esperado, criterio o principio, a quién afecta, gravedad, recomendación y estado de certeza. La disciplina del formato evita el ensayo libre.

Ejemplo ficticio:

> **H-02. Los títulos de relato no son encabezados.** Ubicación: `relato3.xhtml`, primer párrafo. Pasos: abrir lista de encabezados con el lector de pantalla. Observado: ninguno. Esperado: título de cada relato. Principio: perceptible y operable; relación y navegación por estructura. Afecta a: quienes navegan por encabezados. Gravedad: alta. Recomendación: marcar como `h1` o `h2` según jerarquía en la fuente y regenerar. Certeza: comprobado en tres relatos; inferido en los demás por usar la misma clase de estilo.

Fíjate en la última línea: el hallazgo se comprobó en tres y se extiende a los demás por inferencia, y lo dice. Si el comprobador automático apunta a veinte casos y solo viste cinco, di cuántos viste y cuántos señaló la herramienta.

### Los tres niveles de certeza

![Comparación de tres niveles de certeza de una afirmación en un informe: comprobado, inferido y supuesto, con su forma de escribirse](../../../assets/diagramas/clases/26-22-3.svg)

La figura separa lo que viste de lo que deduces y de lo que no miraste. La conclusión que sostiene es que la utilidad del informe depende de que nadie confunda las tres cosas. Deja de valer como clasificación estricta cuando una inferencia es casi segura: igual escríbela como inferencia, porque el coste de hacerlo es mínimo y el de equivocarte, grande.

### Gravedad y prioridad

La **gravedad** mide el efecto en el acceso. Una escala simple: bloqueante, no se puede leer o completar una tarea; alta, se puede con gran esfuerzo o pérdida de información; media, dificulta; baja, molesta o es mejora. La extensión, cuántas veces se repite, completa el juicio.

![Cuatro cuadrantes que cruzan si un fallo impide o solo dificulta el acceso con si afecta a pocas o a muchas partes del libro](../../../assets/diagramas/clases/26-22-2.svg)

La matriz ordena el trabajo: lo que impide y es extendido va primero. Un fallo puntual que impide acceder a una fotografía clave va antes que muchos márgenes incómodos. Deja de valer cuando el elemento puntual es el único que contiene una información necesaria, como un mapa sin alternativa en un libro que depende de él: entonces es bloqueante aunque sea uno solo.

No uses la gravedad para presionar. Si etiquetas todo como bloqueante, el responsable deja de creerte. Explica cada nivel con su efecto.

### Vincular cada hallazgo a un principio

El vínculo con los cuatro principios ayuda a explicar por qué importa un fallo. **Perceptible**: la información no llega, como una imagen sin alternativa. **Operable**: no se puede actuar, como un control sin teclado o una estructura que no permite navegar. **Comprensible**: se recibe pero no se entiende, como un idioma no declarado que hace pronunciar mal o una tabla sin cabeceras claras. **Robusto**: la tecnología de apoyo no puede interpretar el marcado, como un elemento construido sin semántica.

Un mismo fallo puede tocar varios principios. Elige el principal y menciona el secundario si cambia la recomendación. No fuerces el vínculo: si algo es una preferencia tuya de diseño sin efecto en el acceso, escríbelo como sugerencia aparte, sin principio ni gravedad. Mezclar gustos con barreras es una de las formas más rápidas de perder la confianza de quien lee el informe.

### Recomendaciones que se puedan ejecutar

Cada recomendación dice qué cambiar, dónde y cómo comprobar que funcionó. «Mejorar la accesibilidad de las imágenes» no sirve. «Añadir texto alternativo a las 14 fotografías informativas, marcar como decorativas las 6 de adorno y comprobar cada una con lector de pantalla» sí. Distingue corregir la causa de parchear: si todos los títulos comparten un estilo, el cambio está en la plantilla.

Cuando hay varias soluciones, ofrece opciones con su coste aproximado en trabajo, sin inventar horas. «Cambiar el estilo en la fuente y regenerar» es poco trabajo; «describir veinte fotografías con contexto» requiere a alguien que conozca el libro. Ofrece también alivios temporales: mientras se corrige, la biblioteca puede publicar una guía de orientación o un índice alternativo.

### Auditar textos alternativos con contexto

Las imágenes merecen un tratamiento aparte, porque una herramienta solo sabe si hay un texto, no si es bueno. Para cada imagen de la muestra pregunta qué función cumple en esa página y compara la respuesta con el texto. ¿Transmite lo que aporta? ¿Repite el pie de foto sin añadir nada? ¿Describe colores y formas cuando lo que importaba era la relación entre elementos? ¿Es un nombre de archivo? ¿Debería estar marcada como decorativa?

Cuando no conoces lo que la imagen quería decir, no lo inventes. Escribe «la descripción no permite saber qué relación tiene con el relato; hace falta confirmación de la autora». Ese hallazgo es honesto y señala a quién preguntar. Las descripciones generadas automáticamente que aparezcan en el libro se revisan igual que las demás: el origen no cambia el criterio.

### Lo que no se puede comprobar

Algunas cosas quedan fuera: el comportamiento en aplicaciones que no probaste, la experiencia de grupos que no participaron, la exactitud de descripciones de imágenes que solo el autor conoce, la legalidad del caso. Enuméralas. Esta sección no debilita el informe: lo hace creíble.

### El plan de corrección

El plan convierte los hallazgos en trabajo ordenado. Para cada bloque indica qué se hará, quién podría hacerlo, qué se necesita (la fuente, permisos, alguien que conozca las imágenes), cuándo se revisará y cómo se sabrá que quedó resuelto. Agrupa los cambios que comparten causa: si tres hallazgos se arreglan modificando la plantilla, preséntalos como una sola tarea con tres comprobaciones.

Ordena por fases cortas. La primera corrige lo que engaña y lo que bloquea; la segunda, lo que dificulta mucho; la tercera, mejoras. Una fase inicial pequeña y alcanzable suele ser la diferencia entre un informe que se ejecuta y uno que se archiva. No prometas plazos que no puedas sostener: propón, y deja que quien tiene los recursos confirme.

Añade el mantenimiento. ¿Qué se hará para que el problema no vuelva? Una plantilla con estilos de encabezado, una lista de comprobación antes de publicar, un responsable de revisar descripciones. La auditoría que termina en «se corrigió este libro» deja intacto el proceso que produjo el fallo.

### La estructura del informe

Un informe útil empieza por lo que el lector necesita decidir.

1. **Resumen** de una página: estado general, lo bloqueante, lo que funciona y lo que hacer primero.
2. **Alcance y método**: obra, versión, muestra, criterios, herramientas, versiones, fechas, participantes.
3. **Hallazgos**, ordenados por gravedad.
4. **Aspectos que funcionan**.
5. **Recomendaciones priorizadas y plan**, con responsables sugeridos y fechas propuestas.
6. **Límites y certeza**.
7. **Anexos**: informes automáticos, registro de pruebas, declaración de IA.

El informe mismo debe ser accesible: encabezados reales, tablas con cabeceras, texto alternativo en capturas, nada solo en color. Sería incoherente entregar una auditoría que la persona afectada no puede leer.

### El resumen de una página

Muchas personas solo leerán la primera página, así que tiene que sostenerse sola. Escribe en tres o cuatro frases el estado general, sin jerga; nombra lo bloqueante y a quién afecta; di qué funciona; indica las tres primeras acciones; y cierra con el alcance en una línea, para que nadie extienda la conclusión más allá. Evita las puntuaciones inventadas y los porcentajes de accesibilidad: un número único aparenta una precisión que el método no tiene.

Ejemplo ficticio: «En la muestra examinada, una persona que usa lector de pantalla puede abrir el libro y llegar a cada relato desde el índice, pero no puede saltar entre relatos por encabezados ni saber qué muestran las fotografías ni el mapa. Además, los metadatos afirman que hay texto alternativo y no lo hay. Primero: corregir esa afirmación; segundo: marcar encabezados; tercero: describir imágenes. Se revisaron la navegación, tres relatos, las fotografías, el mapa y las notas».

### Comunicar sin exagerar ni suavizar

Elige palabras exactas. «No se pudo navegar por relatos» en lugar de «desastre». «No se probó en lectores de libros electrónicos» en lugar de «funciona en todos». Evita afirmar intenciones («lo hicieron con descuido») y evita también suavizar un bloqueo hasta volverlo invisible («podría mejorarse»). El tono que ayuda a corregir es firme sobre los hechos y amable con las personas.

## Ejemplo guiado

### Caso: «Historias del puerto»

Todo es ficticio. Rodrigo da permiso y confirma que la licencia permite examinar el archivo y adaptarlo.

**Alcance.** Versión del EPUB del sitio de la biblioteca; navegación completa; relatos uno, seis y doce; las veinte fotografías; el mapa; las notas. Fuera: versión en papel, otros nueve relatos en detalle, aplicaciones móviles distintas de dos.

**Exploración.** EPUBCheck señala un error y varias advertencias. El comprobador automático indica imágenes sin alternativa. Los metadatos declaran que el libro tiene texto alternativo.

**Pruebas.** Con lector de pantalla en una aplicación, la lista de encabezados aparece vacía: coincide con la queja. Las fotografías se anuncian como «imagen» y en tres casos con un nombre de archivo. El mapa no tiene descripción. La tabla de contenido enlaza a los relatos y funciona.

**Antes y después de la redacción.** Primer borrador de Rodrigo:

> «El libro no es accesible, está todo mal hecho y no cumple la ley».

Redacción final:

> «En la muestra examinada, los títulos de relato no están marcados como encabezados, por lo que no se puede saltar entre ellos con esa función; la tabla de contenido sí permite llegar a cada uno. Las fotografías y el mapa carecen de descripción, y los metadatos declaran texto alternativo que no está presente. No se evaluó el cumplimiento legal».

**Hallazgos priorizados.**

| Id | Hallazgo | Gravedad | Certeza |
| --- | --- | --- | --- |
| H-01 | Metadatos declaran texto alternativo ausente | Alta | Comprobado |
| H-02 | Títulos de relato no son encabezados | Alta | Comprobado en tres |
| H-03 | Mapa sin descripción | Bloqueante para su información | Comprobado |
| H-04 | Fotografías sin descripción | Alta | Comprobado |
| H-05 | Error de validación en el paquete | Media | Comprobado |

Fíjate en que H-01 va primero en la corrección, aunque su efecto directo sea menor: mientras el libro declare algo falso, engaña a quien lo busca por esa característica. La recomendación inmediata es quitar o corregir esa declaración antes incluso de describir las fotografías.

**Plan.** Primera semana: corregir metadatos y publicar una nota en la ficha. Segunda: marcar encabezados en la fuente y regenerar; validar. Siguientes: describir fotografías y mapa con ayuda de alguien que conozca las historias; repetir pruebas con la usuaria si quiere participar.

**Límites declarados.** «No se probó en lectores de tinta electrónica ni con línea braille. La descripción de las fotografías requiere información que no está en el archivo».

### Segundo caso breve: verificar la corrección

Un mes después, Rodrigo pide revisar. No basta leer que se hizo: se repiten exactamente los pasos de cada hallazgo. H-02 queda resuelto en los doce relatos, comprobado uno por uno. H-04 queda resuelto en dieciocho fotografías; en dos, la descripción dice «foto del puerto», genérica: el hallazgo se reescribe como parcial, con su razón.

### Tercer caso: un hallazgo que resultó ser otra cosa

Durante la auditoría del mismo libro inventado, Rodrigo anota que una nota de la editora «no se puede leer». Antes de escribir el hallazgo, repite la tarea en la segunda aplicación y ahí funciona. Abre el archivo y el marcado de la nota es correcto. Vuelve a la primera aplicación y descubre que, con la letra al máximo, la ventana emergente sale fuera de la pantalla y se puede desplazar con un gesto que él no conocía. El hallazgo cambia: ya no es «la nota no se puede leer» sino «en la aplicación y el tamaño indicados, la nota emergente requiere desplazamiento sin indicación visible». La gravedad baja de alta a media, la recomendación es informar al proveedor y no modificar el libro, y la certeza queda como comprobada en esa configuración.

El caso muestra por qué no conviene escribir conclusiones con la primera observación. Reproducir, comparar y aislar, como viste al estudiar las aplicaciones de lectura, también forma parte de auditar.

### Cómo responder a las objeciones

Al entregar, es normal recibir respuestas como «en mi aparato funciona» o «nadie más se ha quejado». Contesta con evidencia y no con insistencia. Ofrece repetir juntos los pasos del hallazgo en la configuración indicada; si en la suya no se reproduce, anota ambas configuraciones y ajusta el alcance. Que nadie se haya quejado no prueba que no haya barrera: quien no puede usar un libro suele abandonarlo sin escribir.

Si te muestran que te equivocaste, corrige el informe y deja constancia del cambio. Una auditoría que se puede revisar es más fiable que una que se defiende a toda costa.

## Práctica

Duración: entre seis y ocho horas. Materiales: un EPUB de licencia abierta o con permiso escrito, EPUBCheck, un comprobador automático, un lector de pantalla, dos aplicaciones de lectura y las plantillas del repositorio.

1. **Permiso y alcance (45 minutos).** `alcance-auditoria.md` con obra, versión, muestra, criterios, fuera de alcance y licencia o permiso.
2. **Método (30 minutos).** Tareas, herramientas, versiones y formato de hallazgo.
3. **Exploración (90 minutos).** Informes automáticos y notas con ubicación.
4. **Pruebas de uso (2 horas).** Registro por tarea en `registro-pruebas.md`.
5. **Hallazgos (60 minutos).** Fichas completas, con certeza.
6. **Priorización y plan (45 minutos).** Matriz y calendario propuesto.
7. **Informe (90 minutos).** `informe-auditoria.md` y declaración de IA.

## Ejercicios

**1. Alcance.** Para un manual de trescientas páginas, propón una muestra y justifícala. *Criterio:* cubre cada tipo de elemento y declara lo que queda fuera. *Pista:* piensa en qué se repite y qué es único.

**2. Reescribir hallazgos.** Convierte «las tablas están mal» en una ficha completa con datos inventados. *Criterio:* otra persona puede repetir los pasos. *Solución orientativa:* ubicación, tarea, lo oído y lo esperado.

**3. Certeza.** Clasifica cinco afirmaciones como comprobado, inferido o supuesto. *Criterio:* una frase de razón en cada una.

**4. Gravedad.** Asigna gravedad a: índice sin enlaces, color usado como única señal en un gráfico, margen estrecho, imagen decorativa anunciada. *Criterio:* explica el efecto. *Pista:* piensa quién y cómo se queda sin información.

**5. Metadatos falsos.** Explica qué recomendarías y con qué urgencia si un libro declara una característica ausente. *Criterio:* corrige primero la declaración y propone plan.

**6. Informe accesible.** Toma tu informe y compruébalo con lector de pantalla. *Criterio:* encabezados, tablas y enlaces navegables; corrige lo que falle.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Informe de herramienta pegado | Se confunde auditoría con escaneo | Añadir pruebas de uso y análisis |
| Cien hallazgos sin orden | Falta priorizar | Gravedad, extensión y plan |
| «No cumple la ley» | Se salta a una conclusión legal | Describir hechos y derivar a quien corresponda |
| Hallazgos no repetibles | Faltan ubicación y pasos | Usar ficha fija |
| Muestra presentada como total | Alcance mal declarado | Separar comprobado e inferido |
| Se corrige mientras se audita | Prisa | Registrar primero |
| Tono acusatorio | Frustración | Hablar del libro y de los hechos |

El error más grave es afirmar más de lo comprobado. Perjudica a la biblioteca, que puede tomar decisiones equivocadas, y a la usuaria, que puede creer resuelto lo que no se miró.

## Autoevaluación

**1. ¿Qué diferencia una auditoría de un informe de herramienta?**

<details><summary>Respuesta</summary>

La auditoría tiene alcance, método, criterios, pruebas de uso, análisis y prioridades; la herramienta solo señala indicios automáticos.

</details>

**2. ¿Qué campos hacen repetible un hallazgo?**

<details><summary>Respuesta</summary>

Ubicación, pasos, resultado observado y esperado, herramientas y versiones, y certeza.

</details>

**3. ¿Por qué declarar lo que no se revisó?**

<details><summary>Respuesta</summary>

Para que el informe no se lea como una garantía total y el responsable sepa qué queda por comprobar.

</details>

**4. ¿Qué es más urgente, una declaración falsa en los metadatos o un margen incómodo?**

<details><summary>Respuesta</summary>

La declaración falsa: engaña a quien busca esa característica y puede tener consecuencias.

</details>

**5. ¿Qué principio se asocia a un capítulo sin encabezados?**

<details><summary>Respuesta</summary>

Perceptible, porque la estructura no se transmite, y operable, porque no se puede navegar por ella.

</details>

**6. ¿Puede tu informe concluir que el libro incumple una norma legal?**

<details><summary>Respuesta</summary>

No como dictamen. Puede señalar la relación entre hallazgos y requisitos y derivar la conclusión a quien tenga competencia.

</details>

**7. ¿Qué haces si el archivo está protegido?**

<details><summary>Respuesta</summary>

No desprotegerlo; auditar lo que sea posible por vías legítimas y declarar la limitación o pedir un archivo al titular.

</details>

**8. ¿Cómo se verifica una corrección?**

<details><summary>Respuesta</summary>

Repitiendo los mismos pasos en la versión nueva y registrando el resultado, sin fiarse del aviso de que está hecho.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Auditoría | audit | Examen sistemático frente a criterios declarados |
| Alcance | scope | Qué se revisa y qué queda fuera |
| Muestra | sample | Partes representativas examinadas |
| Hallazgo | finding | Observación documentada con evidencia |
| Gravedad | severity | Efecto del fallo en el acceso |
| Recomendación | recommendation | Acción propuesta para corregir |
| Reproducible | reproducible | Que otra persona puede repetir y obtener lo mismo |
| Certeza | confidence | Grado en que una afirmación se ha comprobado |
| Verificación | verification | Repetición de pruebas tras la corrección |

## Evidencia y criterio de aceptación

El artefacto es `informe-auditoria.md` con alcance, método, hallazgos con evidencia y plan priorizado.

Lista de verificación:

- Permiso o licencia registrado.
- Alcance, muestra y exclusiones declarados.
- Criterios, herramientas, versiones y fechas.
- Pruebas con lector de pantalla y teclado.
- Cada hallazgo con ubicación, pasos, principio, gravedad, acción y certeza.
- Sección de lo que funciona.
- Plan priorizado y límites.
- Informe accesible y declaración de IA.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Lista de quejas o informe automático sin método |
| Suficiente | Cada hallazgo tiene evidencia, principio y acción, y hay plan |
| Sólido | Además, participación de usuarios, certeza clara y verificación prevista |

## Límites

La auditoría de una muestra no garantiza el libro completo ni su comportamiento en todos los programas. No sustituye un dictamen legal ni una certificación. Las pautas y especificaciones cambian; anota la versión y vuelve a revisar. No cubre PDF ni audio en profundidad, aunque el método se adapta.

Ética: respeta a los autores y a las personas usuarias; no publiques el informe sin acordarlo. Derechos: trabaja sobre copia y según la licencia. Uso de IA: puede ayudar a redactar o resumir, pero no es evidencia: nunca escribas un hallazgo que no hayas comprobado, y declara su uso. No subas a servicios externos obras o datos sin permiso. Accesibilidad: el informe debe poder leerlo quien se quejó.

### ¿Qué hago si el responsable no quiere corregir?

Entrega el informe con los hechos y el impacto, propone alivios y deja constancia. La decisión y sus consecuencias son suyas; no modifiques la obra sin derecho a hacerlo.

### ¿Cuánto debe durar una auditoría?

Depende del libro y del alcance. Mide tu primera auditoría por fases y usa ese dato para estimar las siguientes.

## Fuentes

- W3C, EPUB Accessibility 1.1. Qué respalda: criterios de evaluación, metadatos y declaración de conformidad. (oficial, consultada el 2026-12-26)
- W3C, Web Content Accessibility Guidelines. Qué respalda: principios y criterios a los que se vinculan los hallazgos. (sugerida, no consultada en esta versión)
- W3C, EPUBCheck, documentación del proyecto. Qué respalda: validación de formato. (sugerida, no consultada en esta versión)
- DAISY Consortium, Ace by DAISY. Qué respalda: comprobación automática de accesibilidad. (sugerida, no consultada en esta versión)
- Unión Europea, Directiva (UE) 2019/882. Qué respalda: requisitos de libros electrónicos a los que se puede relacionar un hallazgo. (oficial, consultada el 2026-12-26 en la reproducción del sitio de legislación del Reino Unido)
- W3C, Website Accessibility Conformance Evaluation Methodology. Qué respalda: ideas de alcance y muestreo, originalmente para sitios web. (sugerida, no consultada en esta versión)

## Conexiones y siguiente paso

Reúne «Estructura semántica y orden de lectura», «Lectores de pantalla y pruebas con usuarios» y «Normativa de accesibilidad: European Accessibility Act y otras», y usa la base de «Proyecto: EPUB3 accesible validado».

Con este informe cierras el bloque de libros digitales y accesibilidad. El siguiente comienza con «Qué son los metadatos y por qué importan»: los datos que permiten que un libro, ya accesible, se encuentre y se reconozca.

---

<div align="center">

**[← Clase 26.21](../../26/21/README.md) · [📘 Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 27.01 (otro bloque) →](../../27/01/README.md)**

[⏮ Bloque 25](../../../partes/25-tipografia-diseno-y-produccion-fisica.md) · [Bloque 27 ⏭](../../../partes/27-metadatos-identificadores-y-descubribilidad.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
