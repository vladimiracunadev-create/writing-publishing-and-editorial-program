<div align="center">

# 📗 Clase 28.27 — Humanidades digitales y edición digital académica

**Bloque 28 · Publicación científica y editorial académica · clase 27 de 30**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 28.26](../../28/26/README.md) · [📘 Bloque 28](../../../partes/28-publicacion-cientifica-y-editorial-academica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 28.28 →](../../28/28/README.md)**

[⏮ Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [Bloque 29 ⏭](../../../partes/29-revistas-y-publicaciones-seriadas.md)

</div>

---

**Roles que más usan esta parte:** [Divulgador/a científico](../../../roles/divulgador-cientifico.md) · [Editor/a académico y científico](../../../roles/editor-academico-cientifico.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md)

## Antes de empezar

En Edición crítica y aparato filológico estableciste un texto a partir de testimonios y aprendiste que cada decisión debe quedar a la vista. Allí quedó una pregunta abierta: ¿cómo mostrar varios testimonios, sus imágenes, sus notas y las relaciones entre ellos sin que el papel lo impida? La respuesta suele ser digital, y con ella vienen problemas nuevos. Traes además de JATS XML: fundamentos la idea de marcar un texto por su función y de la parte sobre accesibilidad y EPUB la idea de que una publicación digital debe poder usarse.

El caso conductor continúa el de Puerto Calvo. Camila Paz, estudiante inventada, quiere publicar en línea no un poema sino una colección de cuarenta cartas de la autora M. L., con las imágenes, la transcripción y un índice de personas y lugares. La biblioteca, representada por Marina Contreras, también inventada, está interesada, pero pregunta: «¿Quién lo va a mantener dentro de cinco años?».

Vas a producir `ficha-proyecto-digital.md`: una ficha de un proyecto de edición digital con estándares, forma de publicación y plan de preservación.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar qué son las humanidades digitales y en qué se diferencia una edición digital académica de un texto subido a la web.
2. Distinguir marcado de presentación y marcado de significado, y leer un fragmento TEI sencillo.
3. Diseñar un corpus con criterios explícitos y documentar sus límites.
4. Decidir qué datos estructurar y con qué identificadores, y para qué preguntas.
5. Valorar una edición digital con criterios académicos, técnicos y de accesibilidad.
6. Redactar un plan de preservación realista, incluidos responsables, copias y salida.
7. Estimar el coste de mantenimiento de distintas formas de publicar.

## Por qué importa

Muchos proyectos digitales nacen con entusiasmo y mueren en silencio. La web deja de responder, el programa que mostraba las imágenes ya no funciona, la persona que entendía la base de datos se fue, los enlaces de las citas no llevan a ninguna parte. El trabajo intelectual de años queda inaccesible. Al mismo tiempo, cuando están bien hechos, permiten algo que un libro no: comparar testimonios, buscar en miles de páginas, cruzar personas, fechas y lugares, y corregir y ampliar con historial visible.

Para quien edita, el proyecto digital cambia las preguntas. No basta con «¿está bien el texto?»; hay que preguntar en qué formato vive, quién puede leerlo, qué permisos tiene cada imagen y qué pasará cuando nadie pague el servidor.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Codificación | Marcar significado y estructura | Permite reutilizar y conservar |
| Corpus | Selección con criterios | Define lo que se puede afirmar |
| Datos enlazados | Identificadores para personas y lugares | Conecta y desambigua |
| Evaluación | Criterios académicos y técnicos | Reconoce el trabajo y detecta fallos |
| Preservación | Copias, formatos, responsables | Sin ella el proyecto caduca |

## La idea, paso a paso

### Qué son las humanidades digitales

Las **humanidades digitales** son un campo amplio en el que se usan herramientas informáticas para estudiar y publicar textos, imágenes, sonidos y datos culturales, y donde además se reflexiona sobre lo que esas herramientas hacen a las preguntas. No son una disciplina con un único método. Incluyen ediciones digitales, corpus textuales, mapas históricos, bases de datos bibliográficas, análisis de redes, archivos comunitarios y publicaciones en línea.

Una idea sirve para no perderse: la herramienta no decide la pregunta. Contar cuántas veces aparece una palabra en mil novelas puede sugerir una hipótesis, pero no explica por sí solo por qué cambia. El recuento depende de qué novelas están, cómo se leyeron las páginas escaneadas y qué se contó como la misma palabra. Las humanidades digitales son humanidades: la interpretación sigue siendo necesaria y discutible.

### Qué hace académica a una edición digital

Una página con un poema copiado no es una edición digital académica. Lo que la convierte en académica son las mismas exigencias de cualquier edición, más otras propias del medio: fuentes identificadas, criterios declarados, decisiones registradas, autoría y responsabilidades visibles, versiones con fecha, forma de citar estable, revisión por especialistas y un plan para conservar.

La diferencia no es estética. Una edición sencilla, con texto claro, criterios explícitos e identificadores estables, puede ser mejor que una llena de animaciones sin fuentes. La primera pregunta de un evaluador es: ¿puedo saber de dónde viene cada lectura y volver a este lugar dentro de unos años?

### Cuándo no hace falta un proyecto digital

No todo merece convertirse en plataforma. Si el objetivo es que un grupo pequeño lea un texto con notas, un PDF bien estructurado y depositado en un repositorio puede cumplirlo mejor, con menos coste y mejor conservación. El proyecto digital se justifica cuando hay algo que el formato lineal no puede hacer: comparar varios testimonios a voluntad, buscar en un volumen grande, cruzar datos, relacionar imágenes y transcripciones, corregir de forma continua o invitar a otros a aportar.

Antes de empezar, conviene responder una pregunta incómoda: ¿quién usará esto y qué hará que no podría hacer con un libro? Si la respuesta es vaga, el riesgo de construir una web que nadie visite y que alguien tenga que mantener es alto. Un proyecto pequeño, bien documentado y depositado, que puede ampliarse después, suele ser una mejor apuesta que una ambición que no cabe en el calendario ni en el presupuesto.

También hay que contar el trabajo invisible. La transcripción lleva más tiempo de lo previsto; la corrección de la codificación, todavía más; documentar lleva casi siempre el doble de lo que se calculó. Estimar con una muestra, por ejemplo cinco cartas completas de principio a fin, y multiplicar con margen, es mucho más fiable que calcular desde la mesa.

### Las capas de un proyecto

![Cinco capas anidadas de una edición digital: imágenes y fuentes, transcripción codificada, datos y enlaces, presentación web y conservación](../../../assets/diagramas/clases/28-27-1.svg)

Las cinco capas van de las fuentes a la conservación. La conclusión es que la web visible es solo una de ellas, y no la que más tiempo dura: las fuentes documentadas y el texto codificado son el corazón y deben sobrevivir aunque la presentación se rehaga. La figura deja de valer como secuencia de trabajo, porque en la práctica se prueban prototipos de presentación muy pronto, para descubrir qué hace falta codificar, y esos prototipos obligan a volver a capas anteriores.

### Marcar significado, no apariencia

Lo aprendiste con JATS: un archivo marcado describe lo que es cada parte. En humanidades, el conjunto de directrices más extendido es el de la **Text Encoding Initiative (TEI)**. La versión P5 de sus directrices se publica como software abierto y la mantiene la propia organización; al consultarla, la última versión listada era la 4.12.0, de julio de 2026, algo que conviene comprobar de nuevo al iniciar un proyecto.

La idea es etiquetar lo que te importa estudiar. Este fragmento es ilustrativo e inventado:

```xml
<p>El <date when="1933-04-02">2 de abril de 1933</date>,
<persName ref="#ml">M. L.</persName> escribió desde
<placeName ref="#puerto-calvo">Puerto Calvo</placeName>:
<q>no se lo digas a tu <gap reason="deleted"/></q>.</p>
```

No dice que la fecha vaya en cursiva ni que el nombre sea azul. Dice que aquello es una fecha, que aquello es una persona identificada como `#ml` y que aquí hay un hueco por tachadura. La presentación, después, puede mostrar un corchete, una nota o un enlace. Con este archivo, un programa puede listar todas las cartas de 1933 o todas las que mencionan el puerto.

El coste es real: marcar exige decidir qué categorías se usan, aprender las reglas y revisar. No se marca todo. Marca lo que responde a las preguntas del proyecto. Una edición que etiqueta cada color de tinta sin que nadie vaya a preguntar por ello gasta tiempo que faltará en la transcripción.

### Documentar las decisiones de codificación

TEI permite muchas maneras de representar lo mismo. Sin una guía propia, dos personas codifican una tachadura de dos formas y las búsquedas fallan. La **guía de codificación** del proyecto, hermana de la hoja de estilo, dice qué elementos se usan, con qué atributos y con ejemplos. La validación automática comprueba que el archivo cumple la estructura; no comprueba que la decisión sea correcta. Para eso hace falta revisión humana, como al editar el aparato.

### Un fragmento leído con calma

Vale la pena recorrer el fragmento anterior como lo haría quien lo revisa. La etiqueta `p` delimita un párrafo. `date` rodea la fecha escrita y añade un atributo `when` en forma año, mes y día, que permite ordenar aunque el texto diga «2 de abril». `persName` marca que ahí hay un nombre de persona y `ref` apunta a una ficha donde se guarda quién es, con sus variantes. `placeName` hace lo mismo con el lugar. `q` indica que es una cita o discurso reproducido. Y `gap` declara que falta algo, con un motivo: estaba tachado.

Observa dos cosas. El contenido de la fecha se conserva tal como la escribió la autora, mientras el atributo guarda la versión normalizada: se respeta el testimonio y se facilita la búsqueda. Y el hueco no se rellena con una conjetura: se declara. Si el editor quisiera proponer «madre», debería usar una marca distinta, con su responsable y su grado de certeza, como hiciste en la edición en papel. La codificación obliga a ser explícito sobre lo que en una transcripción corriente se resolvería con un par de corchetes ambiguos.

Los errores habituales al empezar son cerrar mal una etiqueta, repetir un identificador, poner atributos que no existen o usar una etiqueta por cómo se ve su resultado. Un validador detecta los tres primeros. El cuarto solo lo detecta una persona que sabe para qué sirve cada elemento.

### Imágenes: el facsímil y su descripción

Las imágenes permiten comprobar. Para que sirvan, necesitan resolución suficiente, nombres consistentes, datos de procedencia y permiso. Existen marcos para compartir y visualizar imágenes entre instituciones, como IIIF, que permiten ampliar y comparar sin descargar archivos enormes. No son obligatorios, pero vale la pena saber que existen antes de construir un visor propio.

La descripción de la imagen importa. Un texto alternativo de una carta manuscrita no puede ser la carta entera, pero debe decir qué es, y la transcripción debe estar junto a ella en texto real. Así, quien no ve la imagen lee el contenido y sabe de dónde proviene.

### Corpus: elegir es afirmar

Un **corpus** es un conjunto de textos reunidos con criterios para estudiarlos. Lo que entra y lo que queda fuera determina qué puedes concluir. Si tu corpus reúne solo lo que se digitalizó, y se digitalizó más lo de las ciudades grandes, tus conclusiones sobre «la prensa de la época» hablan en realidad de una parte.

![Secuencia de cinco pasos para construir un corpus: definir criterios, reunir textos, limpiar, anotar y documentar para su reutilización](../../../assets/diagramas/clases/28-27-2.svg)

El flujo muestra los pasos desde los criterios hasta la documentación. Lo que sostiene es que la documentación no es un añadido final: registrar de dónde vino cada texto y cómo se limpió es lo que permite confiar en un análisis. Deja de valer si el corpus se piensa como algo cerrado; muchos crecen y deben versionarse, para que quien citó un análisis sepa sobre qué conjunto se hizo.

Los textos obtenidos por reconocimiento óptico de caracteres tienen errores, más en impresos viejos o letra manuscrita. Si buscas «puerto» y la máquina leyó «pueito», no lo encontrarás. Medir los errores en una muestra y corregir lo que afecta a tus preguntas es más honesto que ignorarlos.

### Anotar: categorías con reglas

Anotar es añadir a cada texto categorías de análisis: quién es la persona, qué tipo de acto es la carta, qué emoción se expresa. Cuanto más interpretativa la categoría, más importa que dos personas coincidan. La práctica habitual es escribir una guía con ejemplos, que dos anotadores trabajen en una muestra por separado, comparen y ajusten la guía. Lo que no alcance acuerdo se declara como incierto. Una categoría como «tono» suele ser mucho menos estable que «fecha».

### Del texto a las preguntas: qué puede y qué no puede contar la máquina

Una vez que el corpus está codificado, contar parece fácil y ahí empieza el riesgo. Supongamos que en las cartas de M. L. la palabra «puerto» aparece muchas más veces en 1934 que en 1929. Antes de decir que el puerto le preocupaba más, hay que descartar explicaciones más simples: en 1934 quizá se conservaron más cartas, o más largas; una sola carta sobre un accidente puede concentrar la mitad de las apariciones; o una variante de grafía quedó sin reunir en los años anteriores.

Tres precauciones reducen errores. Comparar proporciones y no solo cantidades, por ejemplo apariciones por cada mil palabras. Volver siempre de la cifra al texto, leyendo algunos casos, porque la misma palabra puede usarse como lugar, como metáfora o como nombre de una calle. Y decir con qué datos se hizo la cuenta, en qué versión del corpus y con qué criterios se unificaron las formas. Un gráfico sin esa información se ve convincente y puede ser falso.

Las herramientas automáticas, incluidas las que identifican nombres o agrupan temas, proponen; no verifican. Útiles para explorar, no sustituyen la lectura de quien conoce la lengua y el contexto. Si un resultado de una herramienta va a figurar en la edición, se comprueba en una muestra, se declara cuánto falló y se indica que es automático.

### Datos e identificadores

Las personas y lugares del proyecto pueden tener un identificador propio y, cuando corresponda, un enlace a registros externos, como los de autoridades bibliográficas o bases de datos abiertas. El identificador resuelve dos problemas: distinguir a dos personas llamadas igual y reunir las formas de un mismo nombre. No enlaces a alguien con un registro externo si no tienes pruebas de que es la misma persona; un enlace erróneo se propaga.

Para publicar datos existen formatos sencillos y legibles, como tablas CSV o JSON, además del marcado. Ofrecerlos permite que otros reutilicen sin descifrar tu aplicación. Lo que aprendiste sobre datos abiertos y principios FAIR se aplica aquí: que se encuentren, que se pueda acceder, que se entiendan juntos y que se puedan reutilizar.

### Derechos, personas y sensibilidad

Un proyecto digital multiplica la difusión. Las cartas de una persona fallecida pueden mencionar a descendientes vivos; las imágenes de un archivo tienen condiciones; los materiales de comunidades pueden tener protocolos propios. Antes de publicar se hace un inventario de derechos y sensibilidades, con una decisión por grupo de materiales. Lo que no se pueda abrir puede describirse, o entregarse bajo condiciones, como en los repositorios.

La licencia se decide por separado para texto, imágenes, datos y código. Depende de la ley aplicable; no es asesoría legal.

### Publicar: tres formas y sus costes

![Tres columnas que comparan publicar datos y archivos sencillos, una web estática y una aplicación con base de datos en coste de mantenimiento](../../../assets/diagramas/clases/28-27-3.svg)

Las tres columnas ordenan según cuánto mantenimiento pide cada forma. La conclusión es que la interactividad cuesta: lo más vistoso es lo más frágil si nadie lo cuida. La comparación deja de valer cuando una institución tiene un equipo estable y una infraestructura común para varios proyectos, que reparte el coste.

Un sitio estático, generado a partir de los archivos marcados, es una opción frecuente para proyectos pequeños: rápido, barato de alojar y fácil de archivar. Una aplicación con base de datos ofrece búsquedas complejas, pero necesita actualizaciones de seguridad y alguien que la entienda. En todos los casos, conviene que los archivos fuente se puedan leer sin la aplicación.

### Citar y versionar

Un lector debe poder citar una carta concreta. Para eso se necesitan direcciones estables, numeración de cartas que no cambie al reordenar y versiones con fecha. Cuando se corrige una transcripción, se registra qué cambió y cuándo. El enlace antiguo no debe romperse sin aviso: redirige. Si el proyecto tiene un identificador persistente, el lector no depende del nombre de dominio.

### Preservación: planificar la salida

La preservación se planifica al principio. Contiene cuatro cosas: qué se conserva, dónde, quién responde y qué ocurre cuando el proyecto termina o nadie lo mantiene.

**Qué**: los archivos marcados, las imágenes originales, la guía de codificación, los datos, el código y una descripción de cómo se relacionan. **Dónde**: al menos dos lugares distintos, uno de ellos preferiblemente un repositorio o archivo con compromiso de conservación. **Quién**: un cargo, no solo una persona, con una revisión anual. **Salida**: una versión estática descargable, el depósito de los archivos con sus metadatos y un aviso en la dirección antigua que lleve a ellos.

Una pregunta útil para el plan es: si mañana se apaga el servidor, ¿qué queda y cómo lo encontraría alguien? Si la respuesta es «nada», el plan no existe todavía.

### Evaluar un proyecto

Las evaluaciones de ediciones digitales miran, además del mérito académico: documentación de criterios y codificación, calidad de los datos, navegación y búsqueda, forma de citar, accesibilidad, licencias, sostenibilidad y si los archivos fuente están disponibles. La revisión de un proyecto digital es distinta de la de un artículo: el evaluador debe probar la herramienta, seguir enlaces, buscar un nombre y ver qué devuelve. Un informe puede decir, por ejemplo, que la transcripción es excelente, que la búsqueda no distingue variantes de escritura y que no hay plan de preservación.

### Trabajo en equipo y reconocimiento

Una edición digital rara vez es obra de una persona. Hay quien transcribe, quien codifica, quien programa, quien diseña, quien gestiona permisos y quien revisa. Si el proyecto solo reconoce a quien figura como director, el resto del trabajo desaparece y, con él, la posibilidad de que alguien sepa a quién preguntar por una decisión. Conviene una página de créditos que diga quién hizo qué, con fechas, y que distinga la autoría de la edición de la responsabilidad técnica.

También conviene acordar desde el principio cómo se toman las decisiones de criterio: quién puede modificar la guía de codificación, cómo se registra un cambio y qué pasa con los archivos ya codificados cuando cambia una regla. Si se decide marcar de otra forma las supresiones a mitad del proyecto, hay que volver sobre lo anterior o declarar que conviven dos formas, y lo segundo casi nunca es buena idea. Un registro de cambios con fecha y razón ahorra discusiones repetidas y permite a un sucesor entender por qué las cosas son como son.

### Crecer sin romper

Si el proyecto va a ampliarse, la numeración, los identificadores y la estructura de carpetas deben aguantarlo. Numerar las cartas por orden cronológico estricto obliga a renumerar cuando aparece una nueva anterior a otra; usar números fijos asignados al incorporarse, con la fecha como dato aparte, evita romper citas. Lo mismo vale para las personas: un identificador opaco y estable es más resistente que uno construido con el nombre, que puede corregirse.

### Accesibilidad

Una edición digital académica que excluye no cumple su propósito. Aplican las mismas ideas que viste en el bloque de accesibilidad: texto real, estructura con encabezados, navegación por teclado, contraste, alternativas para imágenes y no depender del color para mostrar variantes. Los aparatos críticos representados solo con colores dejan fuera a quien no los distingue; un símbolo o una etiqueta resuelven el problema.

### Participación de otras personas en la transcripción

Algunos proyectos invitan a voluntarios a transcribir o etiquetar. Puede ampliar mucho lo que se logra y acercar la colección a una comunidad que conoce nombres, lugares y modos de hablar que el equipo ignora. También exige diseño. Hacen falta instrucciones breves con ejemplos, una forma de marcar la duda sin adivinar, una revisión de al menos una muestra y una política sobre el crédito: cómo se nombra a quien colaboró y qué puede hacerse con su trabajo.

No conviene presentar como revisado lo que solo pasó por una persona voluntaria. El estado de cada carta, sin revisar, revisada o verificada contra la imagen, puede figurar junto a su texto y guardarse en el propio archivo. Así el lector sabe cuánto confiar y el equipo sabe qué queda por hacer. Y si la colaboración toca materiales sensibles, los voluntarios deben conocer las reglas sobre privacidad antes de empezar, no después.

### Formatos que sobreviven

Una regla práctica para elegir formatos es preguntar si, dentro de veinte años, alguien sin tu programa podrá abrirlos y entenderlos. Los archivos de texto con codificación Unicode, el XML documentado, las tablas CSV y los formatos de imagen con especificación pública pasan la prueba mejor que las bases de datos exportadas solo por una aplicación concreta. Ningún formato es eterno; lo que se busca es que la migración sea posible porque las reglas están publicadas.

Acompaña cada conjunto de archivos con un documento corto que diga qué es cada carpeta, cómo se relacionan los archivos, qué significan las siglas y qué programa se usó para generar la web. Un archivo de ayuda así parece un detalle menor y suele ser lo que permite a otra persona retomar el trabajo. Comprueba además, una vez al año, que los archivos se abren y que las copias coinciden con los originales: una copia que nadie ha abierto desde que se hizo es una promesa sin verificar, y muchas pérdidas se descubren justo cuando ya no hay de dónde recuperar.

### Presupuesto: partidas que suelen olvidarse

Al pedir apoyo, escribe por separado la digitalización, la transcripción, la codificación, la revisión, el desarrollo, el alojamiento, los permisos, la accesibilidad, la documentación y el mantenimiento posterior. Las dos últimas son las que más se olvidan y las que más pesan al cabo de los años. Si no hay fondos para mantener, dilo y reduce el alcance: un sitio más sencillo con un depósito cuidado cuesta menos de sostener. La frase que conviene evitar es «se mantendrá», sin un cargo y un recurso detrás.

### Cómo citar el trabajo de otros proyectos

Cuando tu edición usa datos, imágenes o transcripciones ajenas, cítalos con la misma precisión que un libro: quién los produjo, título del proyecto, versión o fecha de consulta, dirección o identificador y licencia. Si un proyecto del que dependes desaparece, tu lector debe poder saber al menos qué usaste y cuándo. Guarda una copia cuando la licencia lo permita, y si no lo permite, describe qué comprobaste y en qué fecha. Citar así también reconoce un trabajo que, por ser digital y colectivo, a menudo queda sin crédito.

### Preguntas frecuentes

**¿Necesito saber programar para hacer una edición digital?** No necesariamente al principio. Hay herramientas de publicación que parten de archivos marcados. Sí necesitas entender qué pasa con tus archivos y trabajar con quien los mantenga.

**¿Sirve un archivo de texto plano como fuente?** Para algunos proyectos sí, si registra estructura con reglas claras; con TEI se gana capacidad de descripción a cambio de curva de aprendizaje.

**¿Puedo empezar con un solo texto?** Sí, y es recomendable: codificar, publicar y depositar una sola carta de principio a fin revela problemas de criterio, permisos y herramientas cuando todavía es barato corregirlos.

**¿Quién debería revisar la ficha antes de empezar?** Al menos una persona de la biblioteca o del archivo y otra que vaya a mantener el sitio; ambas ven riesgos que quien investiga suele pasar por alto.

**¿Basta publicar el PDF?** Preserva la apariencia, pero no permite reutilizar ni consultar la estructura.

## Ejemplo guiado

### Las cuarenta cartas de M. L.

Todo es ficticio. Camila presenta a Marina este primer plan: «Haré una página con las cartas y fotos. La puedo tener en un mes».

**Paso 1: preguntas.** Marina pide tres preguntas que el proyecto deba responder. Camila escribe: ¿con quién se carteaba M. L.?, ¿cómo cambia su modo de hablar del puerto entre 1929 y 1936?, ¿qué menciona y luego tacha? Esas preguntas deciden qué codificar: personas, lugares, fechas y supresiones. No marcará colores de tinta.

**Paso 2: corpus.** Criterio: las cuarenta cartas conservadas en ese fondo. Ficha de lo que falta: se sabe de al menos tres cartas citadas por M. L. que no están. Se documenta: el corpus no es toda su correspondencia.

**Paso 3: derechos y personas.** Inventario: imágenes con condiciones del archivo, permiso pendiente; seis cartas mencionan a personas con descendientes; una se refiere a una enfermedad. Decisión: publicar treinta y tres con acceso abierto, seis con nombres modificados y la nota correspondiente, una restringida.

**Paso 4: codificación.** Guía con siete elementos: fecha, persona, lugar, cita, supresión, añadido y lectura insegura. Ana Robles, colega inventada, y Camila codifican por separado cinco cartas y comparan. Discrepan en qué es «añadido» cuando la autora escribe en el margen. La guía añade un ejemplo.

**Paso 5: publicación.** Sitio estático generado desde los archivos marcados, con índice de personas y lugares y una tabla descargable. Cada carta tiene número fijo y dirección estable.

**Paso 6: preservación.** Archivos, guía e imágenes depositados en el repositorio institucional con identificador; copia en el servidor de la biblioteca; responsable: la coordinación de colecciones; revisión cada marzo; si el sitio se cierra, queda el depósito y un aviso en la dirección antigua.

**Paso 7: la ficha.** El resumen de la ficha final:

> Proyecto: Cartas de M. L. (ficticio). Alcance: cuarenta cartas, 1929-1936, con lagunas declaradas. Estándares: TEI P5 para transcripción; texto Unicode; imágenes en formato abierto; tablas CSV de personas y lugares. Publicación: sitio estático. Licencias: texto y datos bajo licencia abierta; imágenes según condiciones del archivo. Accesibilidad: transcripción en texto, navegación por teclado, sin información solo por color. Preservación: depósito, copia, responsable y salida.

**Antes y después.** Antes, un mes y una web. Después, seis meses, menos cartas abiertas de las que Camila imaginaba, y un proyecto que puede seguir existiendo cuando ella ya no esté.

### Lo que pasó un año después

Seguimos el caso ficticio. Doce meses más tarde, Camila ya trabaja en otra institución. La biblioteca detecta tres problemas. El visor de imágenes dejó de funcionar tras una actualización del navegador. Un lector escribe que una carta tiene mal el año. Y la coordinación de colecciones cambió de persona.

El plan resiste en lo esencial. Las imágenes originales y las transcripciones están en el depósito y el sitio estático sigue mostrando el texto, así que nada se perdió; solo falta la ampliación interactiva. Marina, que hereda el proyecto, lee la guía de codificación y el registro de cambios y entiende la estructura en una tarde. Corrige el año, anota: «Se corrige la fecha de la carta 17 a partir del sello postal; la fecha anterior se había leído mal», publica una versión nueva y conserva la anterior. El visor se reemplaza por una imagen ampliable más simple, que hace menos y dura más.

Si no hubiera existido plan, la misma situación habría terminado en una página rota, una transcripción sin historial y nadie que supiera qué archivo era el bueno. La preservación no evita los fallos; hace que sean reparables.

## Práctica

### Taller: ficha de un proyecto digital

**Materiales.** Un conjunto pequeño de textos propios o de dominio público con los que puedas trabajar, un editor de texto y, si lo deseas, un validador de XML. No publiques materiales ajenos.

**Tiempo.** Dos sesiones de 90 minutos.

1. **Preguntas (15 min).** Escribe tres preguntas que el proyecto debe poder responder.
2. **Corpus (25 min).** Criterios de inclusión y exclusión, lo que falta y por qué.
3. **Codificación (40 min).** Marca un texto de diez líneas con al menos cuatro elementos y escribe la guía correspondiente.
4. **Derechos y sensibilidades (20 min).** Tabla por grupo de materiales con decisión.
5. **Publicación (25 min).** Compara dos formas y justifica.
6. **Preservación (30 min).** Qué, dónde, quién, cuándo se revisa y qué pasa al cerrar.
7. **Autoevaluación (25 min).** Aplica los criterios de evaluación a tu ficha.

**Entregables:** `ficha-proyecto-digital.md`, el fragmento codificado y la guía de codificación.

## Ejercicios

### 1. Significado o apariencia

Clasifica: «en cursiva», «título de obra», «negrita», «nombre de barco».

**Criterio:** indica cuáles son marcado de significado y cuál sería la presentación posible.

### 2. Corpus sesgado

Tienes solo periódicos digitalizados de la capital. ¿Qué puedes afirmar?

**Criterio:** delimitas la afirmación a ese conjunto y propones cómo ampliarlo. **Pista:** pregunta qué se digitalizó y por qué.

### 3. Guía que dos personas apliquen

Escribe una regla para marcar tachaduras y pruébala con un compañero.

**Criterio:** ambos producen lo mismo en tres ejemplos.

### 4. Evaluar una edición

Elige una edición digital accesible y redacta un informe de 300 palabras con los criterios.

**Criterio:** menciona cita, fuentes, accesibilidad y preservación, con lo que no pudiste comprobar.

### 5. Plan de salida

Describe qué ocurre si la persona responsable deja la institución.

**Criterio:** existe un cargo, una fecha de revisión y un lugar de depósito.

### 6. Enlace dudoso

Hay dos registros de autoridad para «M. López». ¿Cuál enlazas?

**Criterio:** ninguno sin prueba; describes la evidencia que necesitarías.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Web vistosa sin fuentes | Se empezó por el diseño | Criterios y fuentes antes que la presentación |
| Marcado inconsistente | Sin guía ni revisión cruzada | Guía con ejemplos y muestra doble |
| Conclusiones generales de un corpus parcial | Se olvida cómo se formó | Documentar criterios y límites |
| Proyecto caído al año | Sin responsable ni copia | Plan de preservación desde el inicio |
| Imágenes publicadas sin permiso | Se asume que lo antiguo es libre | Inventario de derechos |
| Enlaces rotos en citas | Direcciones que cambian | Numeración estable y redirecciones |
| Variantes solo por color | No se pensó en accesibilidad | Símbolos o etiquetas además del color |

El error más caro es construir una plataforma sin plan de salida: cuando falla, se pierde lo que era difícil de reunir. El más sutil es el corpus silenciosamente parcial, que produce conclusiones con apariencia de rigor.

## Autoevaluación

**1. ¿Qué diferencia una edición digital académica de un texto en la web?**

<details><summary>Respuesta</summary>

Fuentes identificadas, criterios y decisiones declaradas, responsabilidades, citación estable, versiones y un plan de conservación, además de revisión.

</details>

**2. ¿Qué significa marcar significado y no apariencia?**

<details><summary>Respuesta</summary>

Etiquetar qué es algo, como una persona o una fecha, y dejar para la presentación cómo se ve. Permite reutilizar el archivo en varias salidas.

</details>

**3. ¿Qué garantiza la validación automática y qué no?**

<details><summary>Respuesta</summary>

Que el archivo respeta la estructura definida. No que la transcripción sea correcta ni que la categoría elegida sea la adecuada.

</details>

**4. ¿Por qué documentar lo que falta en un corpus?**

<details><summary>Respuesta</summary>

Porque limita lo que se puede concluir y permite a otros juzgar el sesgo o completar el conjunto.

</details>

**5. ¿Cuáles son las cuatro preguntas de un plan de preservación?**

<details><summary>Respuesta</summary>

Qué se conserva, dónde, quién responde y qué ocurre cuando el proyecto termina o deja de mantenerse.

</details>

**6. ¿Cuándo un sitio estático puede ser mejor que una base de datos?**

<details><summary>Respuesta</summary>

Cuando los recursos para mantenimiento son pocos y la búsqueda necesaria es modesta: depende menos de servidor y es más fácil de archivar.

</details>

**7. ¿Por qué no enlazar identidades por parecido de nombre?**

<details><summary>Respuesta</summary>

Porque puede confundir a personas distintas y propagar el error a otros sistemas; hace falta evidencia.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Humanidades digitales | digital humanities | Campo que usa y reflexiona sobre herramientas informáticas para la investigación cultural. |
| Codificación | encoding | Marcado de un texto según su estructura y significado. |
| TEI | Text Encoding Initiative | Iniciativa y directrices para codificar textos. |
| Corpus | corpus | Conjunto de textos reunidos con criterios para estudiarlos. |
| Anotación | annotation | Adición de categorías o comentarios a los datos. |
| Identificador de autoridad | authority identifier | Referencia estable para una persona, lugar u obra. |
| Sitio estático | static site | Web hecha de archivos ya generados, sin base de datos en ejecución. |
| Preservación | preservation | Acciones para que un recurso siga disponible y comprensible. |

## Evidencia y criterio de aceptación

**Artefacto:** ficha de un proyecto de edición digital con estándares, publicación y plan de preservación (`ficha-proyecto-digital.md`, fragmento codificado y guía).

**Lista de verificación**

- La ficha declara preguntas, corpus, límites y lagunas.
- El fragmento codificado responde a las preguntas y coincide con la guía.
- Los derechos tienen decisión por grupo.
- La forma de publicación está justificada con su coste.
- El plan de preservación dice qué, dónde, quién, cuándo y salida.
- Hay criterios de accesibilidad.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Una web imaginada sin fuentes, límites ni preservación. |
| Suficiente | Ficha completa y coherente con un fragmento codificado. |
| Sólido | Decisiones proporcionadas a recursos, riesgos anticipados y salida comprobable. |

## Límites

No se enseña a programar, a usar TEI en profundidad ni a administrar servidores; la complejidad técnica se aprende con práctica y ayuda. Las versiones de los estándares y de las herramientas cambian: verifica al comenzar. Los derechos, la protección de datos y las licencias dependen de la ley aplicable y requieren asesoramiento en casos reales.

En ética, el acceso digital amplifica daños posibles y las comunidades pueden tener intereses sobre sus materiales. En accesibilidad, diseña desde el inicio. Si usas inteligencia artificial para transcribir, etiquetar o identificar personas, revisa los resultados, registra qué herramienta y versión se usó y no presentes etiquetas automáticas como verificadas. No subas a servicios externos materiales con restricciones sin permiso.

## Fuentes

- Text Encoding Initiative, TEI P5: Guidelines for Electronic Text Encoding and Interchange. Respalda la codificación y la versión mencionada. (oficial, consultada el 2026-12-26)
- International Image Interoperability Framework (IIIF), especificaciones. Respalda el marco para compartir imágenes. (sugerida, no consultada en esta versión)
- W3C, Web Content Accessibility Guidelines (WCAG). Respalda los criterios de accesibilidad. (sugerida, no consultada en esta versión)
- Wilkinson y otros, The FAIR Guiding Principles, Scientific Data, 2016. Respalda los principios de gestión de datos. (sugerida, no consultada en esta versión)
- Susan Schreibman, Ray Siemens y John Unsworth, editores, A Companion to Digital Humanities. Respalda una visión general del campo. (sugerida, no consultada en esta versión)

## Conexiones y siguiente paso

Se apoya en Edición crítica y aparato filológico, JATS XML: fundamentos, la parte sobre publicación digital y accesibilidad y la parte sobre bibliotecología y preservación. Los repositorios y los datos abiertos, ya vistos, son el lugar natural del depósito.

La siguiente clase, Traducción científica, cambia de soporte y de problema: cómo trasladar un texto de investigación a otra lengua conservando exactitud, terminología y el estilo de cada campo.

---

<div align="center">

**[← Clase 28.26](../../28/26/README.md) · [📘 Bloque 28](../../../partes/28-publicacion-cientifica-y-editorial-academica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 28.28 →](../../28/28/README.md)**

[⏮ Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [Bloque 29 ⏭](../../../partes/29-revistas-y-publicaciones-seriadas.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
