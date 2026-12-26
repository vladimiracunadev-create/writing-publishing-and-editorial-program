<div align="center">

# 📗 Clase 27.08 — BIBFRAME y datos enlazados

**Bloque 27 · Metadatos, identificadores y descubribilidad · clase 8 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 27.07](../../27/07/README.md) · [📘 Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 27.09 →](../../27/09/README.md)**

[⏮ Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [Bloque 28 ⏭](../../../partes/28-publicacion-cientifica-y-editorial-academica.md)

</div>

---

**Roles que más usan esta parte:** [Redactor/a y copywriter](../../../roles/redactor-copywriter.md) · [Indexador/a y documentalista](../../../roles/indexador-documentalista.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md) · [Especialista en metadatos e ONIX](../../../roles/especialista-metadatos-onix.md) · [Bibliotecario/a y catalogador/a](../../../roles/bibliotecario-catalogador.md)

## Antes de empezar

En la clase anterior leíste un registro MARC: una ficha con campos numerados que describe un recurso. Viste que un mismo libro en papel y en EPUB tiene registros distintos y que los nombres se controlan con registros de autoridad. Esta clase pregunta qué pasaría si, en lugar de fichas que repiten los mismos textos, cada cosa tuviera su propia dirección y las fichas se enlazaran entre sí. No necesitas programar ni conocer la web semántica.

El caso conductor es inventado. La biblioteca de Emilia Paredes tiene tres registros relacionados con *La sal de los tejados*: la novela en rústica, el EPUB y una traducción al portugués, *O sal dos telhados*. En los tres, el nombre de la autora está escrito como texto, las materias se repiten y nada dice que la traducción procede de la novela, salvo una nota en lenguaje libre. Una lectora busca «la novela en portugués» y no la encuentra.

Al terminar habrás dibujado un libro como obra, instancia y ejemplar, con sus enlaces, y habrás escrito algunas de esas relaciones en una sintaxis sencilla.

## Resultados de aprendizaje

Al terminar podrás:

1. Explicar qué aporta describir con entidades enlazadas frente a fichas aisladas.
2. Definir obra, instancia y ejemplar en BIBFRAME y asignar datos al nivel correcto.
3. Leer una afirmación como sujeto, predicado y objeto.
4. Representar la relación entre una obra, su traducción y sus formatos.
5. Explicar qué es un identificador en forma de URI y para qué sirve.
6. Comparar MARC y BIBFRAME sin exagerar la sustitución.
7. Señalar los riesgos de una conversión automática y cómo revisarla.

## Por qué importa

Las personas no buscan registros: buscan obras, personas, temas y versiones. «Quiero leer cualquier edición de esta novela en mi idioma» es una pregunta sobre relaciones, y un conjunto de fichas aisladas responde mal. Si las relaciones están declaradas, un sistema puede reunir todas las versiones, mostrar la traducción junto al original y evitar que la autora aparezca con tres nombres.

También importa para quien publica: cuanto más claras sean las relaciones entre tus productos y sus identificadores, más fácil será que cualquier sistema, sea de biblioteca o no, los conecte bien.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Entidades | Cada cosa se describe una vez | Evita repetir y contradecir |
| Relaciones | Enlaces con significado | Permiten preguntar «¿qué versiones hay?» |
| URI | Identificador para nombrar en la web | Une datos de fuentes distintas |
| Niveles | Obra, instancia, ejemplar | Ordena qué dato va dónde |
| Transición | Convivencia con MARC | Evita prometer cambios que no existen |

## La idea, paso a paso

### El problema de la ficha que lo repite todo

En una ficha tradicional, el nombre de la autora, el título y la materia están escritos como texto dentro del registro. Si hay cien libros de la misma persona, su nombre se repite cien veces. Si alguien corrige una fecha o una forma, hay que corregirla en cada ficha o confiar en que un sistema lo haga. Y las relaciones entre fichas se escriben a menudo como notas que un programa no interpreta.

Los **datos enlazados** proponen otra forma: cada entidad relevante (una obra, una persona, un lugar, un tema) tiene un identificador propio, y las descripciones son afirmaciones que conectan unos identificadores con otros o con valores. Corregir el nombre en la entidad de la persona se refleja en todo lo que apunta a ella.

![Dos columnas que comparan un registro que repite texto con un conjunto de afirmaciones que enlazan entidades con identificadores](../../../assets/diagramas/clases/27-08-2.svg)

Las dos columnas muestran el cambio de unidad: de la ficha al nodo. La conclusión es que la relación pasa a ser un dato de primera clase. Deja de valer si se cree que enlazar arregla datos malos: un enlace equivocado propaga el error a todo lo conectado.

### Afirmaciones de tres partes

La base técnica habitual es **RDF**, un modelo que expresa cada afirmación como una **tripleta**: sujeto, predicado y objeto. «La sal de los tejados (sujeto) tiene como autora (predicado) a Berta Ocaña (objeto)». El sujeto es una entidad identificada; el predicado, una propiedad definida en un vocabulario; el objeto, otra entidad o un valor literal como una fecha o un título.

```text
ejemplo:obra-sal        a                  bf:Work .
ejemplo:obra-sal        bf:title           "La sal de los tejados" .
ejemplo:inst-rustica    a                  bf:Instance .
ejemplo:inst-rustica    bf:instanceOf      ejemplo:obra-sal .
ejemplo:item-042        bf:itemOf          ejemplo:inst-rustica .
ejemplo:obra-sal-pt     bf:translationOf   ejemplo:obra-sal .
```

El fragmento es inventado y simplificado. En BIBFRAME real, los títulos y las contribuciones son nodos con más estructura, y los prefijos apuntan a direcciones declaradas. Lo que importa ahora es el patrón: cada línea dice una sola cosa.

Los **vocabularios** definen qué significa cada propiedad y cada clase. El prefijo `bf:` indica que la propiedad pertenece al vocabulario de BIBFRAME.

### Identificadores en forma de URI

Para que los datos se puedan enlazar, las entidades se nombran con **URI**, identificadores con formato de dirección. Una persona puede tener un URI en un servicio de autoridades, y tus datos apuntan a él en lugar de repetir su nombre. Los principios clásicos de datos enlazados piden usar URI como nombres, preferiblemente con protocolo web para poder consultarlos, ofrecer información útil al hacerlo y enlazar con otros.

Un URI no es la cosa, es su nombre. Si la dirección deja de responder, los datos siguen nombrando, pero no se puede consultar; por eso la persistencia importa, como viste con el DOI.

### BIBFRAME

**BIBFRAME** (Bibliographic Framework) es un modelo y vocabulario de datos enlazados impulsado por la Biblioteca del Congreso de Estados Unidos con la intención de sustituir progresivamente a MARC. La versión vigente del modelo es la serie 2.x. Su núcleo se organiza en tres niveles principales:

- **Obra** (*Work*): la creación intelectual o artística, con su autoría, lengua y materias, independientemente del soporte.
- **Instancia** (*Instance*): una publicación concreta de la obra, con formato, editorial, fecha e identificadores de producto.
- **Ejemplar** (*Item*): una copia concreta, con ubicación, signatura o condiciones.

Junto a ellos hay entidades como personas y organizaciones, temas y eventos.

![Capas anidadas del modelo BIBFRAME: la obra contiene instancias y cada instancia tiene ejemplares](../../../assets/diagramas/clases/27-08-1.svg)

Las capas ordenan qué dato pertenece a cada nivel: la materia, a la obra; el ISBN, a la instancia; la signatura, al ejemplar. La conclusión es que muchos errores de catálogo son datos puestos en el nivel equivocado. Deja de valer en los casos límite: qué cuenta como obra nueva (una adaptación, una traducción, una edición ampliada) depende de reglas y juicios, y no todos los sistemas los resuelven igual.

Para comparar: el modelo de referencia bibliotecario de la IFLA, el LRM, distingue además la **expresión** entre la obra y la manifestación (por ejemplo, una traducción concreta). BIBFRAME agrupa parte de eso en la obra y usa relaciones entre obras. Son modelos relacionados, no idénticos.

### Dónde va cada dato

Practica con la novela. El título y la autora forman parte de la descripción de la obra, aunque la instancia tenga su propio título si el libro lo presenta de forma distinta. La lengua es de la obra. La fecha de publicación, el editor, el ISBN, las páginas y el formato son de la instancia. El sello de la biblioteca, la estantería y el estado de conservación son del ejemplar.

La **traducción** es una obra relacionada con la original, con su propia lengua y su traductora, y con su propia instancia o instancias. El **EPUB** es otra instancia de la misma obra, no una obra distinta, porque el texto no cambia. Una adaptación teatral, en cambio, sería una obra nueva relacionada.

### Las relaciones hacen el trabajo

Con los enlaces declarados, la pregunta «¿hay versiones de esta novela en portugués?» se resuelve recorriendo relaciones: de la obra original a sus traducciones, y de ellas a sus instancias. La pregunta «¿tienen el EPUB?» recorre las instancias de la obra. Sin relaciones, habría que confiar en la coincidencia de textos.

Una relación debe tener dirección y tipo. «Traducción de» no es lo mismo que «relacionado con». Cuanto más vaga es la relación, menos puede hacer un sistema con ella.

### Qué cambia para quien cataloga

El trabajo deja de ser rellenar una ficha completa y pasa en parte a **buscar entidades ya existentes** y enlazarlas. La persona que cataloga debe decidir a qué entidad apunta: ¿es esta la misma Berta Ocaña o una homónima? Enlazar mal es un error más grave que escribir mal, porque afirma identidad.

Las herramientas pueden sugerir coincidencias por nombre. La coincidencia de texto no prueba identidad; hay que mirar fechas, obras y fuentes.

### Lo que cuesta creer: la transición es gradual

![Secuencia de cuatro etapas de convivencia entre registros MARC y datos enlazados en una biblioteca](../../../assets/diagramas/clases/27-08-3.svg)

El flujo dibuja un proceso de años y no un interruptor. La conclusión es que una biblioteca puede adoptar datos enlazados sin abandonar su catálogo MARC. Deja de valer como descripción de todas las instituciones: cada una avanza a su ritmo y algunas no lo necesitan.

Existen herramientas de conversión de MARC a BIBFRAME, entre ellas las publicadas por la propia Biblioteca del Congreso. Convertir no es traducir a la perfección: muchos datos en MARC están en texto libre, y la conversión debe adivinar qué es persona, qué es tema y qué es nota. Los resultados requieren revisión.

Hay además una dificultad económica y organizativa: cambiar sistemas, formar personal y mantener enlaces cuesta. Por eso MARC sigue en uso, y no conviene presentar BIBFRAME como si ya lo hubiera reemplazado.

### Riesgos de los datos enlazados

Un enlace erróneo puede fusionar dos personas y mezclar sus obras. Un servicio externo del que se depende puede cambiar o dejar de estar disponible. La apertura de datos puede exponer información que no debe publicarse sobre personas vivas. Cada institución decide qué publica y con qué licencia; los datos bibliográficos suelen ser reutilizables, pero las condiciones se deben comprobar. Los aspectos de protección de datos dependen de la ley aplicable.

### Qué puede aprovechar una editorial

No necesitas publicar BIBFRAME. Sí puedes: usar identificadores consistentes para tus productos y personas; declarar en tus datos las relaciones entre ediciones y formatos, que en ONIX tienen su bloque de material relacionado; y mantener estables las direcciones de tus páginas de libro. Todo eso facilita que otros enlacen correctamente.

### Leer una tripleta como una frase

Para no perderte, di en voz alta cada afirmación con el patrón «esto tiene esta propiedad con este valor». «El ejemplar 42 es copia de la instancia rústica». «La instancia rústica es publicación de la obra». «La traducción es traducción de la obra». Si al decirlo la frase suena falsa, el enlace está mal, y es más fácil verlo así que mirando direcciones largas.

Este ejercicio también detecta datos en el nivel equivocado: «la obra tiene ISBN» suena raro porque el ISBN pertenece a una publicación; «el ejemplar tiene traductora» tampoco tiene sentido.

### Modelos, serializaciones y vocabularios

Conviene separar tres cosas que se mezclan al hablar de estos temas. El **modelo** es la idea de obra, instancia y ejemplar. El **vocabulario** es el conjunto de clases y propiedades con nombre. La **serialización** es la forma de escribirlo en un archivo: hay varias, como Turtle, JSON-LD o RDF/XML, que expresan las mismas afirmaciones con distinta sintaxis. Cambiar de serialización no cambia el significado; cambiar de vocabulario puede cambiarlo.

### El recorrido de una pregunta

La manera más clara de ver para qué sirven los enlaces es seguir una pregunta. La lectora inventada quiere «la novela de Berta Ocaña en portugués, en formato digital». Con fichas aisladas, alguien teclea el apellido, mira resultados y lee notas una por una. Con relaciones declaradas, el sistema parte de la persona, encuentra las obras a las que contribuyó, sigue las relaciones de traducción hasta las obras en portugués y de ellas va a sus instancias digitales. Si en alguno de esos saltos falta un enlace, el camino se rompe y la respuesta es «no hay», aunque el libro exista.

Esta es la razón de diseñar pensando en preguntas. Antes de decidir qué relaciones declarar, escribe cuáles quieres poder contestar: ¿qué ediciones hay?, ¿qué otras obras de la misma persona?, ¿qué libros tratan de este lugar?, ¿quién lo tradujo? Cada pregunta exige uno o dos enlaces concretos. Lo que no responda a ninguna pregunta útil puede esperar.

### Entidades y literales

En una tripleta, el objeto puede ser una **entidad**, con su propio identificador y sus propios datos, o un **literal**, un simple valor como un texto o una fecha. «Fecha de publicación 2026» es un literal. «Autora: la entidad persona» es un enlace. La diferencia importa porque solo de una entidad puedes preguntar más cosas. Si la autora es un texto «Berta Ocaña», no puedes saber qué otras obras tiene sin comparar cadenas; si es una entidad, las obras apuntan a ella.

No todo merece ser entidad. El número de páginas o el precio son valores. Las personas, lugares, temas y obras sí suelen serlo, porque se comparten entre descripciones. Un error común de diseño es convertir en texto lo que debía ser entidad y después intentar arreglarlo limpiando cadenas.

### Quién identifica a quién

Los servicios de autoridad publican identificadores para personas, organizaciones y temas. La Biblioteca del Congreso ofrece servicios de este tipo, y existe además el Virtual International Authority File, que agrupa registros de varias bibliotecas nacionales. Enlazar a uno de ellos conecta tu entidad con datos ajenos. Hazlo cuando compruebes que se trata de la misma persona o tema, y guarda la fecha y la fuente del enlace.

Si no hay un identificador adecuado, crea uno propio y estable, no una cadena cualquiera. Una autora local puede no figurar en ningún fichero internacional; tu entidad, con sus datos y fuentes, es mejor que un enlace forzado a alguien parecido.

### Cómo se expresan las contribuciones

En una ficha, la autoría es un campo. En un modelo enlazado, la contribución suele ser en sí misma un nodo que reúne la persona y su función, lo que permite que la misma persona sea autora de una obra, traductora de otra e ilustradora de una tercera. En BIBFRAME se habla de contribución con un agente y un rol. No necesitas escribir esos nodos en este curso, pero sí entender que «quién» y «en calidad de qué» son dos datos distintos, como ya viste en ONIX y en MARC.

### Cómo se compara con ONIX

ONIX describe productos para el comercio y sus relaciones se declaran con identificadores de otros productos. Dos productos ONIX que declaran ser formatos de la misma obra son el germen de lo que un modelo enlazado representaría como dos instancias de una obra. La diferencia está en que ONIX se centra en lo que se vende y no necesita modelar la obra como entidad principal. Si mantienes bien las relaciones en tus envíos, facilitas la reconstrucción de la obra por parte de otros; si no, cada receptor intentará adivinarla por coincidencia de título y autoría, con errores en los casos de títulos repetidos.

### Identidad, igualdad y parecido

Afirmar que dos entidades son la misma es una decisión fuerte, con consecuencias lógicas: todo lo que se dice de una se atribuye a la otra. Por eso conviene distinguir entre «son la misma» y «se parecen» o «están relacionadas». En los datos enlazados hay propiedades para expresar equivalencia estricta y otras más débiles para coincidencias aproximadas. Elegir la estricta por comodidad es un error que se descubre tarde, cuando un catálogo mezcla dos fuentes.

Regla práctica: la equivalencia estricta solo con evidencia clara (mismos identificadores oficiales o fuentes que lo afirman); si tienes dudas, una relación más débil o ninguna.

### Una descripción que envejece

Los datos enlazados no se escriben una vez. Aparecen nuevas ediciones, se corrige una fecha, cambia la forma preferida de un nombre. La ventaja es que corregir la entidad actualiza las descripciones que la usan; el riesgo es que un cambio equivocado también se extiende. Conviene registrar quién cambió qué y cuándo, y poder volver atrás. Esta idea de control de versiones se retoma en Gestión de metadatos a escala.

### Cuándo no hace falta

No todo proyecto necesita datos enlazados. Un folleto de una asociación, con veinte libros y una sola persona que los cuida, puede resolver sus necesidades con una hoja bien ordenada en la que los identificadores y las relaciones estén en columnas. Si esas columnas existen, pasar a un modelo enlazado más adelante es posible; si se han escrito como texto libre, costará mucho. La pregunta útil no es «¿usamos BIBFRAME?», sino «¿nuestros datos tienen identificadores y relaciones que alguien pueda leer sin adivinar?».

### Errores de modelado frecuentes

Además de mezclar niveles, se cometen tres. El primero, crear una obra por cada registro, porque era cómodo al convertir; el resultado es una biblioteca de obras duplicadas. El segundo, reutilizar el identificador de una instancia como si fuera de la obra, lo que impide añadir otros formatos. El tercero, tratar un ejemplar dañado como una edición distinta: el daño es de la copia, no de la publicación. En todos, la prueba es la misma: di en voz alta qué nivel se está describiendo.

### Cómo se escribe en la práctica: dos sintaxis del mismo hecho

Para ver que la serialización no cambia el significado, toma una sola afirmación: «la instancia rústica es publicación de la obra». En la sintaxis Turtle se escribe como una línea de tres partes terminada en punto, como en el fragmento anterior. En JSON-LD se escribe como un objeto con su identificador y una propiedad cuyo valor es otro identificador. Las dos dicen lo mismo y una herramienta puede convertir una en la otra sin pérdidas, siempre que las direcciones de las propiedades estén bien declaradas. Elegir una u otra depende de quién la consume: las páginas web suelen incrustar JSON-LD; quienes modelan a mano encuentran Turtle más legible.

El error frecuente no está en la sintaxis, sino en declarar mal los **prefijos**, las abreviaturas que apuntan a las direcciones completas del vocabulario. Un prefijo mal definido hace que la propiedad signifique otra cosa o nada, sin que nadie lo note al leer las líneas. Las herramientas de validación ayudan, y conviene pasarlas antes de publicar.

### Del catálogo a la web

Los datos enlazados no son solo para bibliotecas. Los buscadores entienden vocabularios comunes para describir cosas en las páginas, como libros, personas y ofertas. Una página de tu libro que declara título, autoría, ISBN y formato de manera estructurada ayuda a que un buscador comprenda qué es cada dato, aunque no promete ninguna posición en los resultados. Ese uso se trata en Descubribilidad en buscadores y catálogos. Aquí basta ver la continuidad: la misma idea de decir las cosas con relaciones claras sirve en distintos contextos.

Conviene no mezclar vocabularios sin saber lo que hacen. El vocabulario de una biblioteca y el de un buscador nombran cosas parecidas con sentidos distintos. Mapearlos exige mirar la definición de cada propiedad, no solo el nombre.

### Mantener la red: tareas y responsables

Un conjunto de datos enlazados necesita cuidado como cualquier otro. Alguien debe revisar enlaces rotos, atender avisos de entidades duplicadas, decidir qué fusionar y qué separar, y documentar el cambio. Si no hay quien lo haga, la red degrada en silencio y las preguntas vuelven a fallar. Antes de proponer un proyecto, calcula cuántas horas al mes dedicarás y quién las cubrirá cuando esa persona no esté. Un modelo pequeño bien mantenido rinde más que uno ambicioso abandonado.

### Una prueba de sensatez para proyectos

Si alguien te propone «pasar todo a datos enlazados», pide tres cosas: las preguntas que no puede contestar hoy, los datos de partida con su calidad real y la persona que mantendrá el resultado. Si las preguntas se contestan con una columna más en la hoja, empieza por ahí. Si los datos de partida están llenos de texto sin identificadores, el primer proyecto es limpiarlos. Si nadie lo mantendrá, no lo publiques todavía.

### Lo que un enlace promete y lo que no

Cuando ves dos cosas conectadas en un sistema, es fácil creer que alguien lo comprobó. No siempre es así. Algunos enlaces los crea una persona con fuentes a la vista; otros, un programa que compara cadenas y asigna una probabilidad; otros, una conversión masiva que nadie revisó. Si tu sistema no guarda cómo se creó cada enlace, los tres tipos se ven iguales y no puedes saber cuáles merecen confianza. Una buena práctica es anotar en cada relación su origen y el grado de revisión: comprobado a mano, sugerido y aceptado, importado sin revisar.

Esta nota cambia la forma de trabajar. Los enlaces comprobados se usan en la interfaz sin reservas; los sugeridos se muestran como tales o se revisan antes; los importados se muestrean periódicamente. Es el mismo principio de procedencia que viste en la primera clase del bloque, aplicado a las relaciones en lugar de a los valores.

### Preguntas que un equipo debería hacerse antes de publicar

Antes de poner datos enlazados a disposición de otros, contesta por escrito: ¿qué licencia permite reutilizarlos?, ¿qué datos personales incluyen y con qué base?, ¿quién atiende un aviso de error y en cuánto tiempo?, ¿qué identificadores se mantendrán si cambia de proveedor?, ¿cómo se retira algo publicado por equivocación? Las dos últimas suelen olvidarse, porque se piensa en publicar y no en deshacer. Un identificador público que desaparece deja rotos los enlaces ajenos, de modo que es preferible marcarlo como sustituido y señalar el nuevo, en vez de borrarlo sin más.

Para una editorial, el ejercicio equivale a preguntar qué pasa con la página de un libro descatalogado. Mantenerla con un aviso claro y la ficha correcta es más útil que devolver un error, porque otros la siguen enlazando y algunos lectores todavía buscan el título.

### Una traducción vista desde distintos lados

Quien traduce suele pedir que su trabajo quede visible. El modelo ayuda, porque la traducción es una obra relacionada con la original y la contribución de la traductora se declara en ella con su función. Así, al buscar a la traductora, aparecen sus obras traducidas, y al buscar la obra original, aparecen sus traducciones con quién las hizo. Pero hay un detalle que no resuelve ningún modelo: los derechos y los acuerdos sobre la traducción no se deducen de la relación bibliográfica. Que dos obras estén enlazadas no significa que haya licencia para una ni para la otra. Esos datos pertenecen a otro tipo de metadatos, que verás en Metadatos de accesibilidad y de derechos.

Cuando la traducción se hizo desde otra traducción y no desde el original, la relación correcta apunta a la versión intermedia, con la información que la sustente. Omitirla crea una genealogía falsa. Si no lo sabes, no lo inventes: enlaza solo lo que la fuente confirme.

### Cómo explicar esto a quien no lo ha visto

Si tienes que presentar la idea a una autora o a una directora, evita las siglas. Puedes decir: hoy cada ficha escribe de nuevo el nombre de la autora y el título; la propuesta es describir cada cosa una vez y decir cómo se relaciona con las demás, para que quien busque una versión o una traducción la encuentre. Añade el coste y la condición: exige identificadores, revisión y alguien que lo mantenga. Con esa explicación honesta, quien decide puede valorar si el problema que tiene justifica el esfuerzo. Prepara además un ejemplo con un solo libro de tu catálogo, dibujado en una hoja, porque una red pequeña y propia convence más que una explicación general sobre la web de los datos. Muestra también una pregunta que hoy no se puede contestar y cómo quedaría respondida.

## Ejemplo guiado

### Caso 1: la novela y su traducción

Todo es ficticio.

**Paso 1: nombrar entidades.** Obra original, obra traducida, autora, traductora, instancia en rústica, instancia EPUB, instancia en portugués, ejemplar de la biblioteca.

**Paso 2: asignar datos.** La materia y la lengua castellana, a la obra original; el portugués y la traductora, a la traducida; los ISBN, a cada instancia; la signatura, al ejemplar.

**Paso 3: declarar relaciones.** Traducción de, instancia de y ejemplar de.

**Paso 4: escribirlo.**

```text
ejemplo:obra-original     bf:language       "spa" .
ejemplo:obra-traducida    bf:language       "por" .
ejemplo:obra-traducida    bf:translationOf  ejemplo:obra-original .
ejemplo:inst-epub         bf:instanceOf     ejemplo:obra-original .
ejemplo:inst-pt           bf:instanceOf     ejemplo:obra-traducida .
```

El ejemplo simplifica la lengua como texto; en la práctica se enlazaría a una entidad de lengua.

**Antes y después.** Antes, tres registros sin relación y una nota en texto libre. Después, una pregunta por versiones en portugués puede recorrer la relación y encontrar la traducción.

**Paso 5: comprobar.** ¿Hay alguna afirmación sin fuente? La relación de traducción se apoya en la página de créditos de la edición portuguesa, que declara el título original. Sin esa fuente, no se crea el enlace.

### Caso 2: una coincidencia peligrosa

Ficticio. La herramienta sugiere enlazar a «Berta Ocaña» de un servicio de autoridades. Emilia mira las obras asociadas: tratan de química y las fechas no coinciden. No es la misma persona. Si hubiera aceptado, la novela habría aparecido entre artículos de química. Crea una entidad nueva o usa la de la red, si existe, y anota la razón.

### Caso 3: una edición ilustrada

Ficticio. Aparece una edición ilustrada de *La sal de los tejados*, con el mismo texto y veinte láminas de Tadeo Ferrer. Emilia duda: ¿otra obra o la misma?

**Análisis.** El texto no cambia; las láminas son una contribución nueva que se publica junto a él. La decisión razonable en este modelo es tratarla como otra instancia de la misma obra textual, declarando la contribución del ilustrador en la instancia o en la obra de las láminas, según las reglas que siga la biblioteca. Lo que no conviene es duplicar la obra sin explicación.

**Antes y después.** Antes: dos obras separadas, sin enlace. Después: dos instancias bajo una obra, con la contribución de Ferrer anotada y la pregunta «¿hay una edición ilustrada?» respondida.

**Lección.** El modelo ayuda a plantear la pregunta; las reglas de la institución la contestan. Documenta la decisión.

## Práctica

### Taller: un libro como red

**Materiales.** Un libro con dos formatos o una traducción, papel o un programa de diagramas, editor de texto.

**Tiempo.** Unos 80 minutos.

1. **Entidades (15 min).** Haz la lista de obras, instancias, ejemplares y personas.
2. **Datos (15 min).** Asigna cada dato a un nivel; marca dudas.
3. **Relaciones (20 min).** Dibuja flechas con nombre.
4. **Tripletas (20 min).** Escribe al menos ocho.
5. **Pruebas (10 min).** Formula tres preguntas y recorre las relaciones para contestarlas.

**Entregables.** `esquema-obra-instancia-ejemplar.md` (con el diagrama o una descripción) y `tripletas.txt`.

## Ejercicios

### 1. ¿Qué nivel?

Clasifica: ISBN, lengua original, signatura, fecha de publicación, materia, encuadernación.

**Criterio de aceptación:** cada una con nivel y razón. **Solución comentada:** ISBN, fecha y encuadernación en la instancia; lengua y materia en la obra; signatura en el ejemplar.

### 2. Nueva obra o instancia

Decide para: edición ilustrada con el mismo texto; adaptación a cómic; reimpresión con erratas corregidas.

**Criterio:** justifica con contenido y forma. **Pista:** la adaptación transforma la creación; la ilustrada puede discutirse.

### 3. Tripletas

Escribe cuatro afirmaciones sobre un libro tuyo con sujeto, predicado y objeto.

**Criterio:** cada una una sola idea y legible como frase.

### 4. Enlace dudoso

Una herramienta propone una coincidencia por nombre. Lista lo que comprobarías.

**Criterio:** fechas, obras, lengua, fuente y decisión documentada.

### 5. Pérdidas al convertir

Toma una nota libre de un registro MARC y di qué dato podría convertirse en relación.

**Criterio:** explica qué se gana y qué requiere revisión.

### 6. Prueba de preguntas

Escribe tres preguntas que tu red debe contestar y comprueba si puede.

**Criterio:** muestra el recorrido de enlaces; si una no se puede, di qué dato falta.

### 7. Preguntas antes de modelar

Escribe cinco preguntas de una lectora y los enlaces que cada una exige.

**Criterio de aceptación:** cada pregunta tiene sus relaciones y no hay enlaces sin uso. **Pista:** si no puedes nombrar la relación, todavía no sabes qué quieres responder.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Cada formato como obra distinta | Confundir obra e instancia | Unir las instancias a una sola obra |
| ISBN puesto en la obra | No separar niveles | Moverlo a la instancia |
| Personas fusionadas | Se enlaza por nombre | Verificar identidad antes de enlazar |
| Relación vaga | Se usa «relacionado» para todo | Elegir la relación precisa |
| Creer que MARC ya no se usa | Se confunde proyecto con realidad | Tratar la transición como gradual |
| Conversión sin revisar | Se confía en la herramienta | Muestrear y corregir resultados |

El más dañino es fusionar personas, porque afirma una identidad falsa y contamina todo lo conectado. El más común es poner cada formato como obra aparte, que impide reunirlos.

## Autoevaluación

**1. ¿Qué es una tripleta?**

<details><summary>Respuesta</summary>

Una afirmación de tres partes: sujeto, predicado y objeto.

</details>

**2. ¿A qué nivel pertenece un ISBN?**

<details><summary>Respuesta</summary>

A la instancia, que es la publicación concreta.

</details>

**3. ¿Qué diferencia obra e instancia?**

<details><summary>Respuesta</summary>

La obra es la creación sin soporte; la instancia es una publicación concreta de ella, con formato, editor e identificadores.

</details>

**4. ¿Para qué un URI?**

<details><summary>Respuesta</summary>

Para nombrar una entidad de forma enlazable, de modo que distintos datos apunten a la misma.

</details>

**5. ¿BIBFRAME ha sustituido a MARC?**

<details><summary>Respuesta</summary>

No en general. Es una transición en curso y ambos conviven; cada institución avanza a su ritmo.

</details>

**6. ¿Qué riesgo tiene enlazar por nombre?**

<details><summary>Respuesta</summary>

Unir personas distintas y atribuirles obras que no son suyas.

</details>

**7. ¿Qué es un EPUB respecto de la rústica?**

<details><summary>Respuesta</summary>

Otra instancia de la misma obra, con su propio identificador, si el texto no cambia.

</details>

**8. ¿Qué pierde una conversión automática?**

<details><summary>Respuesta</summary>

Puede no distinguir bien personas, temas y notas escritos como texto libre, por lo que hay que revisar.

</details>

**9. ¿Por qué importa distinguir entidad y literal?**

<details><summary>Respuesta</summary>

Porque solo de una entidad se puede preguntar más y enlazar otras descripciones; un literal es un valor sin descripción propia.

</details>

**10. ¿Cuándo declarar equivalencia estricta entre dos entidades?**

<details><summary>Respuesta</summary>

Solo con evidencia clara de que son la misma, porque todo lo dicho de una se atribuye a la otra.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Datos enlazados | linked data | Datos publicados con identificadores y relaciones entre entidades. |
| RDF | Resource Description Framework | Modelo para afirmaciones de tres partes. |
| Tripleta | triple | Sujeto, predicado y objeto. |
| URI | Uniform Resource Identifier | Cadena que nombra un recurso. |
| Obra | Work | Creación sin soporte. |
| Instancia | Instance | Publicación concreta de una obra. |
| Ejemplar | Item | Copia concreta. |
| Serialización | serialization | Forma de escribir los datos en un archivo. |

## Evidencia y criterio de aceptación

El artefacto es un esquema que representa un libro como obra, instancia y ejemplar con sus enlaces.

Lista de verificación:

- Al menos una obra, dos instancias y un ejemplar.
- Cada dato en el nivel correcto.
- Enlaces con nombre y dirección.
- Ocho tripletas legibles.
- Cada enlace con su fuente.
- Los ejemplos inventados están marcados.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Niveles | Mezclados | Correctos | Explica casos límite |
| Enlaces | Vagos | Precisos | Con fuente y preguntas que responden |
| Juicio | Ignora MARC | Compara | Señala riesgos de conversión |

## Límites

No enseña RDF ni BIBFRAME a fondo, ni modela todo el vocabulario; los ejemplos están simplificados a propósito. El estado de adopción cambia y varía entre instituciones; verifica en fuentes vigentes antes de afirmar qué usa una biblioteca concreta. La relación con los modelos de la IFLA es aquí una comparación general, no una equivalencia.

Un asistente de IA puede proponer propiedades o URI que no existen; comprueba en el vocabulario oficial y declara el uso. Publicar datos sobre personas está sujeto a la ley aplicable; esto no es asesoría legal.

### ¿Tengo que cambiar mi ficha maestra?

Basta con guardar identificadores y relaciones entre tus productos; eso ya la acerca a un modelo enlazado.

### ¿JSON-LD es lo mismo que BIBFRAME?

No. JSON-LD es una forma de escribir datos enlazados; BIBFRAME es un vocabulario y modelo bibliográfico.

### ¿Y si mi biblioteca sigue solo con MARC?

No pierdes nada por conocer el modelo. Puedes pedir que tus registros incluyan identificadores de autoría cuando existan, que las ediciones se relacionen mediante los campos previstos para ello y que la página de créditos diga con claridad el título original de una traducción. Son datos que hoy ya mejoran la búsqueda y que, si algún día se convierten, llegarán mejor. Lo que no conviene es prometer a una autora que su libro «estará en la red semántica» cuando lo que existe es un registro en un catálogo local. Di lo que hay y lo que podría haber, y distingue ambas cosas por escrito.

Cuando alguien te pregunte si es «mejor» BIBFRAME, contesta con otra pregunta: mejor para responder qué. La respuesta depende de las preguntas de tus lectores y de los recursos de quien mantiene los datos, no del nombre del formato.

### ¿Cómo saber si mis datos están listos para enlazarse?

Haz una prueba de una hora. Toma diez títulos y comprueba si cada persona aparece con una sola forma de nombre, si cada formato tiene su identificador, si las traducciones apuntan a su original y si las fechas y ediciones están en campos separados y no dentro de textos. Cuenta cuántos fallan en cada punto. Ese recuento dice mucho más que cualquier folleto: si la mayoría falla, la primera tarea es limpiar; si casi todo cumple, el salto a un modelo enlazado es una cuestión de herramientas. Guarda el resultado con su fecha y repítelo después de corregir, para ver si el esfuerzo rindió.

## Fuentes

- Library of Congress, *Bibliographic Framework Initiative* y vocabulario BIBFRAME 2. Qué respalda: modelo de obra, instancia y ejemplar (sugerida, no consultada en esta versión).
- W3C, *RDF 1.1 Concepts and Abstract Syntax*. Qué respalda: el modelo de tripletas (sugerida, no consultada en esta versión).
- Tim Berners-Lee, *Linked Data: Design Issues*, W3C, 2006. Qué respalda: principios de datos enlazados (sugerida, no consultada en esta versión).
- IFLA, *IFLA Library Reference Model*, 2017. Qué respalda: niveles de obra, expresión, manifestación y ejemplar (sugerida, no consultada en esta versión).
- Library of Congress, herramientas de conversión de MARC a BIBFRAME. Qué respalda: que la conversión es un proceso específico que requiere revisión (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Se apoya en Registros MARC y en los identificadores vistos antes, y retoma ideas de Control de autoridades, en el bloque de biblioteconomía.

El siguiente paso es Dublin Core y esquemas simples. Después de un modelo rico, verás cuándo basta un puñado de campos y qué se pierde al simplificar.

---

<div align="center">

**[← Clase 27.07](../../27/07/README.md) · [📘 Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 27.09 →](../../27/09/README.md)**

[⏮ Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [Bloque 28 ⏭](../../../partes/28-publicacion-cientifica-y-editorial-academica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
