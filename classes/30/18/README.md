<div align="center">

# 📗 Clase 30.18 — Persistencia de enlaces y URN

**Bloque 30 · Bibliotecología, catalogación y preservación · clase 18 de 24**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 30.17](../../30/17/README.md) · [📘 Bloque 30](../../../partes/30-bibliotecologia-catalogacion-y-preservacion.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 30.19 →](../../30/19/README.md)**

[⏮ Bloque 29](../../../partes/29-revistas-y-publicaciones-seriadas.md) · [Bloque 31 ⏭](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md)

</div>

---

**Roles que más usan esta parte:** [Indexador/a y documentalista](../../../roles/indexador-documentalista.md) · [Bibliotecario/a y catalogador/a](../../../roles/bibliotecario-catalogador.md) · [Archivista y especialista en preservación digital](../../../roles/archivista-preservacion-digital.md) · [Mediador/a lector y bibliotecario/a escolar](../../../roles/mediador-lector-bibliotecario-escolar.md)

## Antes de empezar

En Preservación digital: formatos, migración y OAIS conseguiste que un archivo siga existiendo y siendo legible. Falta una mitad del problema: que alguien pueda llegar hasta él. Un documento perfectamente conservado en un servidor al que ningún enlace conduce es, para quien lee, lo mismo que perdido.

Traes además, de ISSN, DOI, ORCID y otros identificadores, la idea de que un identificador es una etiqueta única asignada según reglas, y de Bibliotecas digitales y repositorios, que las instituciones ofrecen acceso estable a sus colecciones. No necesitas saber de redes; basta con usar un navegador y una hoja de cálculo.

El caso es ficticio. Ediciones Marjal publicó hace seis años un ensayo con ochenta notas, muchas con direcciones web. Una lectora escribe: «Varios enlaces de la bibliografía no funcionan». Nieves quiere saber cuántos, por qué y qué hacer en la segunda edición.

Tu producto es `auditoria-enlaces.md`: veinte enlaces de un documento, con su estado, la causa del fallo y una alternativa persistente.

## Resultados de aprendizaje

Al terminar podrás:

1. Explicar por qué una URL deja de funcionar o cambia de contenido.
2. Distinguir una URL, un URN y un DOI, y describir cómo resuelve un identificador persistente.
3. Auditar enlaces de un documento con una muestra declarada y un registro reproducible.
4. Elegir la mejor alternativa para cada fallo: identificador, copia archivada o sustitución de la fuente.
5. Redactar referencias que aguanten mejor el paso del tiempo.
6. Proponer un mantenimiento periódico con responsables.

## Por qué importa

Una cita es una promesa: quien lee puede comprobar lo que se afirma. Si el enlace lleva a una página de error, la promesa se rompe. Peor es cuando el enlace funciona pero la página ya no dice lo que decía, porque quien lee creerá que el libro mintió o, al contrario, dará por buena una versión que nadie revisó.

El fenómeno es conocido como **deterioro de enlaces**. No hace falta una cifra para tomárselo en serio: cualquier persona que haya revisado una bibliografía de hace unos años ha encontrado algunos rotos. Para una editorial, un libro impreso no se actualiza solo, y un libro digital con enlaces muertos da una impresión de descuido que perdura.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| URL | Indica ubicación y protocolo | La ubicación cambia |
| Deriva de contenido | La página se edita sin avisar | Un enlace «sano» puede engañar |
| Identificador persistente | Nombra y se resuelve por un servicio | Sobrevive a los traslados |
| Copia archivada | Conserva una versión fechada | Permite ver lo que se citó |
| Compromiso institucional | Alguien actualiza el registro | La persistencia no es automática |
| Cita completa | Incluye datos para buscar de otro modo | Si falla el enlace, queda el rastro |

## La idea, paso a paso

### Qué hace una URL

Una **URL**, localizador uniforme de recursos, indica cómo y dónde acceder a algo: un protocolo, un servidor y una ruta dentro de él. Funciona como la dirección de una casa. Si la persona que vivía allí se muda, la dirección sigue existiendo y ya no la encuentra.

Las causas habituales de fallo son prosaicas. El sitio se rediseña y cambian las rutas. La organización se fusiona y cambia de dominio. El dominio no se renueva y lo compra otra persona. Un archivo se renombra. Un contenido se retira por decisión editorial, legal o presupuestaria. Una dirección incluía parámetros de sesión que caducan. Se exige ahora registrarse o pagar.

**Ejemplo.** Un artículo institucional se publica en una ruta con el año y el nombre del departamento. Dos años después el departamento se renombra y el sitio genera direcciones nuevas sin redirigir las antiguas. El texto sigue ahí, con otro nombre, pero cada cita anterior conduce a la nada.

### Qué dice el servidor

Cuando pides una página, el servidor responde con un **código de estado**. Los que más te interesan: 200, la petición se cumplió; 301 y 302, el recurso está en otra dirección, de forma permanente o temporal; 401 o 403, se requiere identificarse o no tienes permiso; 404, no encontrado; 410, ya no está y no va a volver; 500 o 503, el servidor falla o no está disponible.

No te fíes solo del número. Algunos sitios devuelven 200 con un texto que dice «la página no existe», y se llama «falso 404 suave». Otros redirigen cualquier dirección antigua a la portada: técnicamente responde, pero la fuente se perdió. Para auditar hay que mirar el contenido, no solo la respuesta.

Un 503 puede ser una caída temporal. Antes de declarar roto un enlace, vuelve a intentarlo otro día y desde otra conexión. Una auditoría honrada distingue «no respondió hoy» de «comprobado varias veces que ya no está».

### Deriva de contenido

La **deriva de contenido** ocurre cuando la dirección responde pero lo que hay ha cambiado. Una guía oficial que se actualiza, una página sobre una política comercial que se reescribe, un artículo corregido sin nota. Para detectar la deriva necesitas saber qué había cuando citaste: la fecha de consulta, una copia archivada o un extracto breve.

![Matriz de cuatro resultados de un enlace según si responde y si su contenido sigue siendo el citado](../../../assets/diagramas/clases/30-18-2.svg)

La matriz cruza dos preguntas que suelen mezclarse: ¿responde? y ¿dice lo mismo? La conclusión que sostiene es que «responde» es una condición necesaria pero no suficiente. Deja de valer si no hay forma de saber qué decía la fuente en el momento de citar; entonces solo puedes decir que responde hoy.

### Nombre frente a ubicación

La solución conceptual es separar el nombre del recurso de su ubicación. Un nombre persistente no cambia; un servicio intermedio, llamado **resolutor**, traduce el nombre a la dirección vigente.

![Comparación entre una URL que indica dónde está un recurso y un identificador persistente que lo nombra con independencia del lugar](../../../assets/diagramas/clases/30-18-3.svg)

La comparación muestra dónde se produce la fragilidad. Sostiene que la persistencia depende de que alguien mantenga la traducción. Deja de valer si se cree que un identificador persistente es eterno por sí mismo: si nadie actualiza el registro, el nombre resolverá a un lugar muerto. La persistencia es un compromiso de una organización, no una propiedad mágica del código.

### El recorrido de una resolución

Sigue el camino completo de una cita con identificador. Quien lee ve en la nota una cadena estable. Al pulsarla o teclearla, la petición no va al servidor de la editorial ni de la universidad, sino al servicio de resolución. Este consulta su registro, encuentra la dirección que el responsable haya declarado como vigente y envía allí a quien lee. Si mañana la institución cambia de plataforma, modifica el registro una vez y todas las citas impresas en el mundo siguen apuntando bien.

![Secuencia de cuatro pasos: la cita guarda el identificador, se consulta el resolutor, este devuelve la dirección vigente y se abre el recurso](../../../assets/diagramas/clases/30-18-1.svg)

La secuencia muestra que el intermediario es el elemento que absorbe los cambios. La conclusión que sostiene es que la cita no tiene que corregirse cuando el recurso se muda, siempre que alguien actualice el registro. Deja de valer en dos casos: si el intermediario deja de operar o si el responsable no mantiene la dirección. En ambos la cadena seguirá siendo correcta y no llevará a nada útil.

De este recorrido sale una consecuencia práctica para quien audita. Un identificador que no abre puede fallar en tres puntos distintos, y cada uno pide una acción diferente: el servicio de resolución puede estar temporalmente caído, el registro puede apuntar a una dirección antigua o el recurso puede haber sido retirado. Anota en cuál falla, porque en el segundo caso tiene sentido avisar al responsable para que corrija el registro, algo que muchas veces agradecen.

### URN

Un **URN**, nombre uniforme de recursos, es un identificador con la forma `urn:espacio:nombre`, pensado para nombrar de manera persistente e independiente de la ubicación. La especificación que define su sintaxis es la RFC 8141, publicada en 2017. Cada **espacio de nombres** tiene sus reglas; por ejemplo, existe uno para los ISBN, de modo que un ISBN puede expresarse como URN.

Un URN no se abre por sí solo en el navegador como una página corriente. Necesita que alguien ofrezca resolución para ese espacio. Varias bibliotecas nacionales mantienen servicios de este tipo para sus publicaciones. Si no hay resolutor para tu URN, sigue identificando pero no te lleva a ninguna parte.

### DOI

El **DOI**, identificador de objeto digital, es un identificador persistente gestionado mediante agencias de registro, con una norma, ISO 26324, cuya edición vigente conviene comprobar. Tiene un prefijo asignado a una organización y un sufijo que ella elige. Se resuelve a través del servicio de doi.org, de modo que una referencia escrita como `https://doi.org/` seguido del DOI lleva a la página que el registrante haya indicado.

El registrante se compromete a mantener actualizada esa dirección y los metadatos. Si una revista cambia de plataforma, actualiza el registro y las citas antiguas siguen funcionando. Si una organización desaparece sin transferir sus contenidos, el DOI puede dejar de resolver a algo útil.

Para una editorial que quiere asignar DOI a sus libros o capítulos, el camino pasa por una agencia de registro y sus condiciones y tarifas, que cambian; verifica su vigencia. Antes de decidirlo, pregúntate quién mantendrá las direcciones dentro de diez años.

### Otras soluciones

Existen otros sistemas. Los **ARK** son identificadores pensados para objetos de archivos y bibliotecas. Los servicios de tipo **PURL** ofrecen direcciones que se redirigen. Algunos repositorios asignan identificadores propios estables, a menudo basados en el sistema Handle, que también está detrás del DOI. Cada uno tiene una comunidad y unas condiciones. No elijas por moda: elige por quién lo mantiene y por cuánto confías en que lo haga.

### Copias archivadas

Cuando no hay identificador, puede haber una **copia archivada** de la página. El Internet Archive mantiene un servicio que guarda capturas fechadas de muchas páginas y permite pedir que se capture una. Hay servicios de enlaces permanentes orientados a citas académicas y jurídicas. Son útiles, con límites: no capturan todo, pueden fallar con contenido interactivo, pueden retirar capturas y no sustituyen la fuente original.

La costumbre útil es capturar en el momento de citar, no cuando ya se rompió. Anota la dirección original, la de la copia y la fecha. Respeta los derechos y las condiciones de uso: una captura para comprobar una cita no te autoriza a republicar el contenido.

### Fallos que no son del enlace

Algunos problemas se confunden con enlaces rotos y no lo son. Un filtro de una red corporativa o educativa puede bloquear una dirección que funciona desde casa. Un certificado caducado hace que el navegador muestre una advertencia; el recurso existe, pero quien lee puede no atreverse a continuar, y con razón. Una página que exige aceptar condiciones o registrarse no está muerta, pero deja de ser accesible para quien no tiene cuenta. Una web que detecta el país puede mostrar otra versión.

Anota estas circunstancias sin convertirlas en «roto». El informe debe decir lo que observaste y desde dónde: «restringido tras registro», «advertencia de certificado», «no accesible desde la red de la oficina; funciona desde otra». La precisión evita que alguien sustituya una fuente que estaba bien.

También ten cuidado con las direcciones sospechosas. Si una cita antigua lleva ahora a una página que no tiene relación con el texto, quizá el dominio cambió de dueño. No sigas enlaces desde esa página ni descargues nada; marca el caso, elimina el vínculo en la siguiente revisión y busca otra alternativa.

### Automatizar la comprobación con prudencia

Existen programas y servicios que revisan muchos enlaces de una vez. Ahorran horas y avisan de los códigos de error evidentes. No detectan la deriva de contenido ni la redirección a la portada, a menos que comparen el texto, y pueden generar falsos positivos cuando un servidor rechaza peticiones automáticas. Trata su informe como una lista de candidatos a revisar, no como un diagnóstico.

Antes de ejecutar uno sobre enlaces ajenos, respeta las normas del sitio y no lances peticiones masivas en poco tiempo. Para veinte o cincuenta enlaces de un libro, abrirlos a mano suele ser más fiable y te obliga a mirar lo que dicen.

Combina los dos enfoques cuando tengas cientos de enlaces: una pasada automática para separar los claramente sanos de los dudosos y una revisión humana de todos los dudosos y de una muestra de los sanos. La muestra de los sanos es la que revela cuántos «sanos» no lo eran.

### Cómo auditar

Un método sencillo y repetible:

1. Reúne todos los enlaces del documento en una tabla, con la nota o página donde aparecen.
2. Si son muchos, elige una muestra declarando cómo: por ejemplo, uno de cada cuatro. Veinte es suficiente para aprender; no para extrapolar con precisión.
3. Abre cada uno y anota fecha, respuesta observada, contenido visto y si coincide con la afirmación del texto.
4. Clasifica el fallo: caído temporalmente, movido, eliminado, restringido, contenido distinto, mal escrito.
5. Busca la alternativa.
6. Decide qué cambiar y quién lo revisa.

Ojo con la causa más humilde: el enlace mal copiado. Un punto final pegado a la dirección, un guion de partición en la maquetación o una letra cambiada rompen un enlace que nunca estuvo roto en la fuente.

### La jerarquía de alternativas

Para cada enlace problemático, prueba en orden. Primero, un identificador persistente del mismo objeto, si existe. Segundo, la nueva ubicación oficial del mismo documento, buscándolo por título y autoría en el sitio de la institución. Tercero, una copia archivada con fecha cercana a la consulta original. Cuarto, otra fuente que respalde la misma afirmación, revisando que diga realmente lo que afirmas. Quinto, si nada sirve, retirar o reformular la afirmación.

El último paso es incómodo y necesario. No se cambia una fuente por cualquier otra que parezca parecida.

### Citar para que dure

Una referencia completa incluye autoría, título, entidad responsable, fecha de publicación o actualización, identificador o dirección y fecha de consulta. Si el enlace falla, esos datos permiten buscar. Prefiere enlaces a la página de referencia del recurso en lugar del archivo directo, que cambia más, y evita direcciones con parámetros de seguimiento. Para fuentes cambiantes, indica la versión o la fecha de la edición.

En el libro impreso, las direcciones largas son frágiles al teclearse. Puedes agrupar referencias en una página de la editorial que mantengas, siempre que de verdad te comprometas a mantenerla. Una página de enlaces abandonada es un fallo más, concentrado.

### Mantenimiento

La persistencia propia se cuida. Si la editorial publica direcciones, define una estructura estable, sin fechas ni nombres de departamento innecesarios, redirige cuando cambies algo y no reutilices una dirección para otro contenido. Revisa los enlaces de tus obras vivas cada cierto tiempo, en particular las digitales, y actualiza en la siguiente reimpresión o edición.

Declara además la fecha en que comprobaste los enlaces. Quien lee sabrá que la comprobación tiene fecha y no una garantía permanente.

### Quién decide el nombre y qué pasa si cambia

Asignar un identificador obliga a decidir qué se identifica. ¿El libro como obra, una edición concreta, un capítulo, un archivo PDF? Si asignas uno solo a «el libro» y después publicas una segunda edición con cambios, quien lo siga puede recibir algo distinto de lo que citó. Muchas organizaciones prefieren asignar identificadores distintos a versiones cuando el contenido cambia de manera sustantiva y enlazarlas entre sí.

Hay además una regla de oro: un identificador asignado no se reutiliza para otra cosa. Si retiras un recurso, el nombre no debe pasar a designar otro; conviene que resuelva a una página que explique qué fue y por qué ya no está. Esa página de retirada, a veces llamada página lápida, es útil porque evita que la persona piense que se equivocó al teclear.

### Lo que no se puede resolver con identificadores

No toda fuente web tiene un identificador persistente ni lo tendrá. Una página de una asociación pequeña, un comentario en una red social, un archivo en un servicio de almacenamiento personal. Para esos casos quedan la copia archivada, la descripción completa y, a veces, la decisión de no depender de una fuente tan frágil para una afirmación importante.

Aplica un criterio proporcional: cuanto más pesa la afirmación en tu libro, más robusta debe ser la fuente. Un dato central apoyado solo en una publicación efímera es un punto débil aunque el enlace funcione hoy.

### Persistencia en el libro digital y en el impreso

En un libro digital un enlace se pulsa, y quien lee espera que funcione. Puedes actualizarlo en una nueva versión del archivo, si la plataforma permite distribuirla y si quienes ya lo compraron la reciben, algo que depende de cada canal y conviene verificar. En un libro impreso no hay actualización: la dirección queda para siempre en esa tirada. Por eso se justifica prestar más atención a las obras impresas y preferir en ellas identificadores persistentes o referencias descriptivas sobre direcciones largas.

Un recurso intermedio es una dirección corta propia de la editorial que redirija a cada fuente. Permite corregir destinos sin reimprimir. A cambio, crea una dependencia: si la editorial deja de mantenerla, todos los enlaces del libro fallan a la vez. Antes de adoptarla, decide quién la cuidará y durante cuánto tiempo.

En ambos formatos, el texto del enlace importa para la accesibilidad: un lector de pantalla puede listar los enlaces fuera de contexto, y una serie de direcciones largas o de «aquí» no orienta. Escribe el título del recurso como texto del enlace y deja la dirección en la referencia completa.

### Cuando el fallo es tuyo: enlaces a tus propios contenidos

Las editoriales publican páginas de recursos, descargas y correcciones de erratas. Cada vez que un libro las cita, asumen la misma obligación que exigen a otros. Antes de imprimir una dirección propia, comprueba que sea corta, sin parámetros, que no contenga el nombre de la campaña ni la fecha y que tenga una política escrita: qué habrá allí, quién lo mantiene, cuánto tiempo como mínimo y qué se mostrará cuando deje de ofrecerse.

Si retiras un recurso, deja la página lápida y explica dónde encontrar lo equivalente, si existe. Una página de error desnuda transmite descuido; una explicación de dos líneas, respeto por quien compró el libro.

### Metadatos que acompañan al identificador

Un identificador persistente vale mucho más cuando viene con metadatos: título, autoría, fecha, tipo de recurso, versión y relaciones con otros objetos. Las agencias de registro de DOI exigen ciertos datos al registrar, y esos datos permiten que catálogos, gestores de referencias y buscadores reconozcan el recurso aunque alguien lo cite de forma incompleta.

Para una editorial esto es parte del mismo oficio que describiste en catalogación: una descripción pobre envejece mal. Si registras un identificador con un título provisional, sin autoría normalizada o con una fecha equivocada, el error se copia a sistemas que no controlas. Antes de registrar, comprueba los datos contra la portada y la página de créditos, y planifica cómo corregirás después. Un nombre de autor escrito de dos maneras en dos registros deshace el trabajo del control de autoridades.

Los identificadores de personas, como ORCID, se pueden incluir en esos metadatos para evitar confusiones entre homónimos. Son voluntarios y los gestiona cada persona, así que no los inventes ni los atribuyas sin su confirmación.

### Repositorios y depósito como fuente estable

Cuando una fuente tiene una copia depositada en un repositorio institucional, esa copia suele ofrecer un identificador y un compromiso de permanencia mejores que una web personal. Muchas investigaciones tienen varias versiones: el manuscrito aceptado, la versión publicada, una corrección posterior. Cita la que leíste y dilo. Si la versión libre del repositorio difiere de la publicada, no des por hecho que las páginas coinciden.

El mismo criterio sirve para tus propios textos. Si la autora publica en su web una versión anterior de un capítulo, conviene que la página enlace a la edición definitiva y declare que no es la misma. Así nadie cita por error un borrador como si fuera el libro.

### Un plan proporcional

No todos los enlaces merecen el mismo esfuerzo. Puedes dividirlos en tres grupos. Los críticos, que sostienen afirmaciones centrales, reciben identificador o copia archivada, comprobación al entregar el texto y revisión en cada reimpresión. Los de apoyo reciben copia archivada cuando sea fácil y revisión en la siguiente edición. Los meramente complementarios, como una lista de lecturas sugeridas, pueden revisarse con menos frecuencia o incluso omitirse si no aportan.

Clasificarlos tiene un coste pequeño y evita el extremo contrario, que consiste en no revisar nada porque revisarlo todo parece imposible. La clasificación la propone quien escribe, porque sabe qué pesa, y la revisa la editorial.

### Comunicar el resultado sin alarmar ni minimizar

Cuando presentes una auditoría, separa lo que afecta a una afirmación del libro de lo que solo afecta a la comodidad de quien consulta. Un enlace caído que sostiene una cifra importante exige acción antes de reimprimir. Un enlace caído de una lectura opcional puede esperar. Indica cuántos casos hay de cada clase, qué has resuelto y qué queda abierto, y propone fechas. Quien decide necesita una lista priorizada, no una nube de errores que parece imposible de corregir.

A la lectora que escribió se le responde con la misma honradez: gracias, se revisaron estos enlaces, estos se corregirán en la próxima edición y para estos te ofrecemos esta alternativa ahora. Es una respuesta corta que demuestra que el aviso sirvió.

## Ejemplo guiado

### Caso: la bibliografía de Marjal

El caso y los resultados son ficticios.

**Paso 1.** Nieves extrae 62 direcciones del libro y elige 20 tomando una de cada tres, aproximadamente, de principio a fin.

**Paso 2.** Las abre en una mañana y vuelve a abrir las que fallan dos días después desde otra red.

**Paso 3. Resultados.** 11 responden y coinciden. 2 redirigen a la portada del sitio: la fuente se perdió. 3 devuelven 404. 2 responden con un contenido distinto, una guía actualizada. 1 pide registro. 1 tenía un punto final pegado.

**Paso 4. Alternativas.** El enlace mal copiado se corrige. Para una de las páginas 404 encuentra el documento en la nueva web de la institución; para otra, una copia archivada de fecha cercana; para la tercera no encuentra nada y revisa si la frase del texto se sostiene con otra fuente. Las dos redirigidas se sustituyen por los documentos en su nuevo lugar, si existen. Para la guía actualizada, decide citar la versión archivada que respaldaba la frase y añadir que hay una versión posterior.

**Paso 5. Conclusión.** «De veinte enlaces de muestra, nueve presentaron algún problema. La muestra no permite dar un porcentaje exacto de las sesenta y dos; justifica revisar todas antes de la segunda edición.»

**Antes y después.** Antes: «Disponible en: servidor/2019/depto/informe.pdf». Después: «Institución Tal (2019). Informe sobre tal cosa. Disponible en la nueva dirección oficial; copia archivada de tal fecha; consultado el día tal». La segunda forma da a quien lee tres caminos.

### Caso 2: un documento que se mueve pero no desaparece

Una nota citaba un informe que ahora tiene DOI. Nieves no sustituye a ciegas: abre el DOI, comprueba que el título, la autoría y la fecha coinciden, y que la versión es la citada. El DOI apunta a una versión revisada; lo anota y decide cuál corresponde según lo que la frase afirmaba.

### Caso 3: el enlace que cambió de sentido

El caso es ficticio. Una nota del libro afirma que cierta institución «recomienda archivar en formato abierto» y cita su página de guías. La dirección responde, el título de la página es el mismo y, a primera vista, todo está bien. Al leer, Nieves descubre que la guía se reescribió y ahora habla de requisitos distintos, sin la frase citada.

No hay error de servidor que lo avise. Lo detectó porque comparó la afirmación del libro con el contenido, que es la parte de la auditoría que ningún programa hace solo. Busca una captura de la época de la consulta, la encuentra, confirma que allí estaba la recomendación y decide citar la versión archivada con su fecha, añadiendo que la institución publicó después otra redacción. Así no atribuye a la institución una posición que quizá ya no sostiene.

### Lo que se anota de cada comprobación

Una fila de la tabla bien rellenada permite que otra persona entienda tu decisión sin preguntarte. Escribe la dirección original tal cual figuraba, la fecha y hora del intento, el código o el mensaje que viste, una frase sobre el contenido observado, la causa que supones y con qué seguridad, la alternativa probada y la decisión final con tu nombre. Distingue siempre la observación de la hipótesis: «la dirección redirige a la portada» es observación; «la institución borró el informe» es hipótesis hasta que lo confirmes.

## Práctica

**Materiales.** Un documento propio o de libre uso con al menos veinte enlaces, o una lista preparada por ti; navegador; hoja de cálculo.

**Tiempo.** Dos a tres horas en dos días.

**Pasos.**

1. Extrae los enlaces y numéralos (20 minutos).
2. Define la muestra y escribe cómo la elegiste (10 minutos).
3. Comprueba cada enlace y anota respuesta, contenido y fecha (60 minutos).
4. Dos días después, repite los fallidos (20 minutos).
5. Busca alternativas siguiendo la jerarquía (50 minutos).
6. Redacta la conclusión y el plan de mantenimiento (20 minutos).

**Entregables.** `auditoria-enlaces.md` y `enlaces.csv` con columnas: número, nota, URL, fecha, respuesta, contenido, causa, alternativa, decisión.

## Ejercicios

**1. Diagnóstico.** Clasifica cinco situaciones: 404, redirección a portada, página actualizada, servidor caído un día, parámetro de sesión. *Criterio:* causa y acción. *Solución comentada:* eliminado o movido; fuente perdida; deriva; comprobar de nuevo; reescribir la dirección limpia.

**2. Nombre o ubicación.** Di cuáles de tres cadenas son URL, URN o DOI. *Criterio:* explicas la forma. *Pista:* el URN empieza por «urn:».

**3. Resolver.** Abre un DOI de una publicación real que tengas a mano y anota a qué llega. *Criterio:* comparas título y autoría con la referencia.

**4. Jerarquía.** Para un enlace muerto inventado, escribe el recorrido de alternativas. *Criterio:* incluyes la opción de reformular.

**5. Referencia resistente.** Reescribe tres referencias. *Criterio:* autoría, título, fecha, identificador o dirección y fecha de consulta.

**6. Política.** Redacta media página sobre enlaces para una editorial. *Criterio:* responsables, frecuencia y qué se hace ante un fallo.

**7. Página lápida.** Redacta el texto que mostraría tu editorial al retirar un recurso citado en un libro. *Criterio:* dice qué fue, desde cuándo no está y dónde encontrar algo equivalente, sin prometer lo que no existe. *Pista:* escribe para alguien que llegó con el libro en la mano.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Declarar roto tras un solo intento | Caída temporal | Repetir en otro día y red |
| Aceptar un 200 sin leer | Falso 404 o portada | Comprobar el contenido |
| Sustituir por una fuente parecida | Prisa | Verificar que respalda la afirmación |
| Creer que un DOI es eterno | Se olvida el mantenimiento | Comprobarlo y saber quién responde |
| Reutilizar una dirección | Se ahorra trabajo | Crear una nueva y redirigir |
| Sin fecha de consulta | Se omite | Anotarla siempre |

El más grave es reemplazar una fuente sin leer la nueva: cambia la prueba de una afirmación sin que nadie lo sepa. El segundo, tratar el enlace como la cita, cuando la cita son todos los datos que permiten encontrarla.

## Autoevaluación

**1. ¿Qué diferencia hay entre URL y URN?**

<details><summary>Respuesta</summary>

La URL indica dónde y cómo acceder; el URN nombra con independencia de la ubicación y necesita un servicio de resolución.

</details>

**2. ¿Qué es la deriva de contenido?**

<details><summary>Respuesta</summary>

El cambio de lo que hay en una dirección que sigue respondiendo.

</details>

**3. ¿Por qué un 200 no basta?**

<details><summary>Respuesta</summary>

Porque puede mostrar un mensaje de error, la portada o un contenido distinto.

</details>

**4. ¿Quién sostiene la persistencia de un DOI?**

<details><summary>Respuesta</summary>

El registrante que actualiza las direcciones y metadatos, junto con el sistema de resolución.

</details>

**5. ¿Cuál es la primera alternativa ante un fallo?**

<details><summary>Respuesta</summary>

Un identificador persistente del mismo objeto, comprobando que corresponda a la versión citada.

</details>

**6. ¿Por qué capturar al citar?**

<details><summary>Respuesta</summary>

Porque después quizá la página ya no exista o haya cambiado.

</details>

**7. ¿Qué indica un 410?**

<details><summary>Respuesta</summary>

Que el recurso ya no está disponible y no se espera que vuelva.

</details>

**8. ¿Cómo eliges una muestra honrada?**

<details><summary>Respuesta</summary>

Con un método declarado y reproducible, sin elegir los enlaces que te parecen sospechosos.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| URL | Uniform Resource Locator | Dirección que localiza un recurso |
| URN | Uniform Resource Name | Nombre persistente independiente de la ubicación |
| DOI | Digital Object Identifier | Identificador persistente gestionado por agencias de registro |
| resolutor | resolver | Servicio que traduce un identificador a una dirección |
| deterioro de enlaces | link rot | Enlaces que dejan de funcionar |
| deriva de contenido | content drift | Cambio del contenido bajo la misma dirección |
| espacio de nombres | namespace | Conjunto de identificadores con reglas propias |
| redirección | redirect | Envío automático a otra dirección |

## Evidencia y criterio de aceptación

El artefacto es `auditoria-enlaces.md` con `enlaces.csv`.

- [ ] Veinte enlaces con estado y fecha.
- [ ] Método de muestreo declarado.
- [ ] Causa del fallo para cada problema.
- [ ] Alternativa persistente o decisión razonada.
- [ ] Segundo intento para los fallidos.
- [ ] Plan de mantenimiento con responsable.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Comprobación | Solo «va» o «no va» | Contenido revisado | Contenido, fecha y reintento |
| Alternativas | Cualquier fuente | Identificador o copia | Verificada contra la afirmación |
| Conclusión | Cifra sin contexto | Muestra declarada | Límites y acción proporcionada |

## Límites

No cubre la configuración técnica de servidores, redirecciones avanzadas ni la asignación operativa de identificadores. La disponibilidad y las tarifas de agencias y servicios cambian: verificar vigencia. Las capturas de terceros están sujetas a derechos y condiciones de uso; depende de la ley aplicable. Uso de IA: un sistema puede proponer referencias que no existen, así que comprueba cada dirección y cada DOI abriéndolo. Accesibilidad: el texto del enlace debe describir el destino.

### ¿Debo enlazar a una copia archivada en lugar de la original?

Es útil dar las dos cuando la original es cambiante. La original sigue siendo la referencia; la copia documenta lo que viste.

### ¿Los enlaces acortados son aceptables?

En publicaciones duraderas conviene evitarlos: añaden otro punto de fallo y ocultan el destino.

### ¿Sirve poner la fecha de consulta si el enlace ya está roto?

Sí. La fecha permite buscar capturas cercanas y saber qué versión de un documento se usó.

### ¿Quién debe hacer el mantenimiento en una editorial pequeña?

Alguien con nombre, aunque sea la misma persona que coordina las reimpresiones. Lo que importa es que la tarea aparezca en el calendario y no dependa de que una lectora escriba.

### ¿Sirve una captura de pantalla como prueba?

Sirve como recuerdo de lo que viste, con su fecha, pero es fácil de cuestionar y no permite a quien lee comprobarlo. Una copia en un servicio de archivo de acceso público es mejor cuando existe.

### ¿Qué hago si la institución responsable desapareció?

Busca si sus documentos pasaron a otra entidad o a un archivo. Si no, apóyate en una copia archivada y declara la situación en la nota. Si no hay copia, revisa si la afirmación puede sostenerse de otro modo.

### ¿Con qué frecuencia conviene revisar?

Depende de cuánto cambien las fuentes y de cuánto pese el enlace. Una revisión anual de las obras vivas y otra antes de cada reimpresión es un punto de partida razonable que puedes ajustar con lo que encuentres.

### ¿Puedo pedir a la institución que repare el enlace?

Sí. Un correo breve con la dirección antigua, el título del documento y dónde fue citado suele bastar. No siempre habrá respuesta, así que no retrases la corrección de tu edición esperando. Si responden con una dirección nueva, compruébala antes de usarla y anota de dónde salió, porque esa constancia forma parte del historial de la referencia.

### ¿Qué enlace pongo si hay varios para el mismo documento?

Prefiere el identificador persistente cuando exista y apunte a la versión que leíste. Si hay varias copias sin identificador, elige la de la entidad responsable del contenido antes que la de un tercero que lo reproduce, porque es quien puede corregirlo o retirarlo y quien da contexto. Anota en tu archivo de trabajo las demás como respaldo, sin llenar la página impresa con todas. Si el texto del tercero difiere del original, no uses el tercero para respaldar la afirmación: comprueba siempre qué versión dice exactamente lo que tú dices.

### ¿Qué digo si un enlace no se puede recuperar?

Dilo con claridad. Indica que la fuente ya no está disponible, qué versión consultaste y en qué fecha, y qué otra evidencia sostiene la afirmación, si la hay. Quien lee valorará mejor una nota honrada que una dirección que aparenta funcionar. Si ninguna otra fuente respalda la frase, considera suavizarla o retirarla en la próxima edición. Conserva además el registro de la comprobación junto al archivo del libro. En la siguiente edición no tendrás que empezar de cero y podrás distinguir los enlaces que fallan por primera vez de los que ya dieron problemas, señal de que conviene sustituir esa fuente.

## Fuentes

- RFC 8141, *Uniform Resource Names (URNs)*, IETF, 2017. Qué respalda: sintaxis y principios de los URN (oficial, consultada el 2026-12-26).
- ISO 26324:2025, *Information and documentation — Digital object identifier system*. Qué respalda: el sistema DOI (sugerida, no consultada en esta versión).
- DOI Foundation, *DOI Handbook*. Qué respalda: funcionamiento de la resolución y responsabilidades de los registrantes (sugerida, no consultada en esta versión).
- Internet Archive, servicio Wayback Machine. Qué respalda: capturas fechadas de páginas web (sugerida, no consultada en esta versión).
- Jonathan Zittrain, Kendra Albert y Lawrence Lessig, estudio sobre el deterioro de enlaces en citas jurídicas. Qué respalda: la existencia del problema en citas académicas (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

La persistencia continúa el trabajo de ISSN, DOI, ORCID y otros identificadores, y es parte de Bibliotecas digitales y repositorios. Con Preservación digital: formatos, migración y OAIS comparte la idea de que un compromiso vale más que un formato.

La siguiente clase, Gestión de fondos editoriales históricos, reúne lo aprendido sobre archivo, conservación física y digital e identificadores para ocuparse del catálogo antiguo de una editorial.

---

<div align="center">

**[← Clase 30.17](../../30/17/README.md) · [📘 Bloque 30](../../../partes/30-bibliotecologia-catalogacion-y-preservacion.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 30.19 →](../../30/19/README.md)**

[⏮ Bloque 29](../../../partes/29-revistas-y-publicaciones-seriadas.md) · [Bloque 31 ⏭](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
