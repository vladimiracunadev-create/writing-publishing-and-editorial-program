<div align="center">

# 📗 Clase 33.04 — Búsqueda avanzada y operadores

**Bloque 33 · Investigación y documentación · clase 4 de 18**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 33.03](../../33/03/README.md) · [📘 Bloque 33](../../../partes/33-investigacion-y-documentacion.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 33.05 →](../../33/05/README.md)**

[⏮ Bloque 32](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md) · [Bloque 34 ⏭](../../../partes/34-psicologia-del-lector.md)

</div>

---

**Roles que más usan esta parte:** [Escritor/a de no ficción y ensayista](../../../roles/escritor-no-ficcion-ensayista.md) · [Periodista y cronista](../../../roles/periodista-cronista.md) · [Divulgador/a científico](../../../roles/divulgador-cientifico.md) · [Editor/a académico y científico](../../../roles/editor-academico-cientifico.md)

## Antes de empezar

En la clase Búsqueda en catálogos y bases de datos aprendiste qué contiene cada recurso, cómo buscar por campos y cómo registrar lo que haces. Aquí vas a hablarle al buscador con más precisión. No hace falta saber programar ni memorizar fórmulas: hace falta entender qué le pides a una máquina y qué entiende ella.

El caso conductor es el de Inés Carballo, personaje inventado, que prepara un libro de divulgación sobre la conservación de pescado en un pueblo costero ficticio, Cala Fría. Escribe «conservas» en un buscador y le salen recetas, tiendas y precios. Nada sobre cómo se trabajaba en las fábricas hacia 1920. Cambia a «historia conservas» y aparecen empresas actuales contando su propia leyenda. Inés tiene la sensación de que hay algo que no encuentra porque no sabe pedirlo.

Vas a producir `cuaderno-consultas.md`: cinco consultas refinadas, con la cadena exacta que usaste y cuántos resultados útiles dio cada una.

## Resultados de aprendizaje

Al terminar podrás:

1. Traducir una pregunta a una cadena de búsqueda con conceptos separados y sinónimos.
2. Usar frase exacta, exclusión, restricción por sitio, por tipo de archivo y por fecha, comprobando que el servicio las admite.
3. Combinar condiciones con lógica Y, O y NO y predecir su efecto.
4. Distinguir ruido de silencio y elegir el ajuste correcto para cada uno.
5. Buscar con vocabulario de época y en otras lenguas para alcanzar fuentes antiguas.
6. Registrar consultas y resultados de modo que otra persona las repita.
7. Reconocer los límites de los operadores y del orden de los resultados.

## Por qué importa

La diferencia entre una buena y una mala consulta no es el ingenio: es la claridad sobre lo que quieres. Una cadena vaga devuelve lo más popular, y lo popular rara vez es lo que un libro necesita. Una cadena precisa lleva a la tesis que citó el documento, al informe institucional en formato archivo, a la noticia antigua.

También hay un motivo de honestidad. Si tu libro afirma que «no hay estudios», el lector merece saber cómo los buscaste. Un cuaderno de consultas convierte una frase de impresión en una afirmación con alcance.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Frase exacta | Las palabras juntas y en orden | Elimina coincidencias sueltas |
| Exclusión | Quitar un término que arrastra ruido | Limpia sin reescribir |
| Restricción por sitio o tipo | Limitar el origen o el formato | Acerca a instituciones y documentos |
| Sinónimos con O | Unir variantes de un concepto | Recupera lo descrito con otras palabras |
| Iteración | Cambiar una cosa y observar | Aprende cómo responde el servicio |

## La idea, paso a paso

### Qué hace un buscador con tus palabras

Cuando escribes una consulta, el sistema no comprende tu intención como lo haría una persona. Compara tus términos con un índice, aplica reglas propias de coincidencia y ordena los resultados según criterios que incluyen relevancia estimada, popularidad, idioma, ubicación e historial, entre otros. Puede añadir sinónimos, corregir lo que cree que es un error o ignorar palabras muy comunes.

Por eso una consulta es una hipótesis: «creo que si pido esto me devolverá aquello». El resultado la confirma o la desmiente. El oficio consiste en leer la respuesta para corregir la pregunta, no en esperar que acierte a la primera.

Las reglas varían según el servicio y cambian con el tiempo. Lo que funciona en un buscador web puede no funcionar en un catálogo o en una base de artículos. La costumbre sana es mirar la ayuda del servicio que usas y probar el operador con un caso cuyo resultado conoces.

### Descomponer la pregunta en conceptos

Antes de escribir, parte tu pregunta en **conceptos**. La de Inés es: ¿cómo se conservaba el pescado en las fábricas de Cala Fría hacia 1920 y quién trabajaba en ellas? Los conceptos son: el producto (pescado, sardina), el proceso (conservación, salazón, escabeche, lata), el lugar (Cala Fría, la comarca), el periodo (hacia 1920) y las personas (operarias, trabajadoras, jornaleras).

Para cada concepto escribe una lista de formas de decirlo. No solo sinónimos actuales: también palabras de época, plurales, femeninos, nombres comerciales y términos en otras lenguas. Esa lista es el material con el que construirás cadenas. Sin ella, tu búsqueda depende de la primera palabra que se te ocurrió.

### Frase exacta

Las comillas piden que las palabras aparezcan juntas y en ese orden. «fábrica de conservas» evita páginas donde «fábrica» y «conservas» aparecen lejos y sin relación. Es útil para nombres, títulos, expresiones fijas y frases cuya procedencia quieres rastrear.

Su límite es que descarta variaciones. Si el documento dice «fábrica de las conservas» o «fábricas conserveras», la frase exacta no lo encuentra. Úsala para lo que sabes que se escribe así; para lo incierto, combina varias frases con O o quita las comillas.

Un uso muy potente: pegar entre comillas una oración sospechosa de haber sido copiada para ver dónde aparece. Puede mostrar el origen de una frase repetida o, al menos, que circula de forma idéntica. Comprueba la fecha de cada aparición antes de decidir cuál fue primero; los buscadores no garantizan la fecha.

### Excluir

El signo menos pegado al término, en los buscadores que lo admiten, quita los resultados que lo contienen: conservas -receta. Es la forma más rápida de limpiar un ruido constante. Si tu término es ambiguo («banco», «cabo»), excluir el sentido que no quieres ayuda mucho.

Cuidado: excluir es destructivo. Una página sobre la fábrica que mencione de pasada una receta desaparecerá. Excluye palabras que casi solo aparezcan en lo que no quieres y, después, compara con la búsqueda sin exclusión para ver qué perdiste.

### Restringir por sitio y por tipo de archivo

El operador site: limita los resultados a un dominio o a una terminación. Puede servirte para buscar solo en la web de una universidad, de un archivo o de un organismo: sardina salazón site:una-universidad.ejemplo. Es como preguntar a una sola institución.

El operador filetype: pide un formato, por ejemplo PDF. Muchos informes, tesis e inventarios se publican así. conservas industriales filetype:pdf suele acercar a documentos más extensos que las páginas corrientes, aunque un PDF no es por ello más fiable.

La documentación de ayuda de Google consultada para esta clase describe las comillas, site:, el signo menos, filetype:, before: y after:, y advierte que no debe dejarse espacio entre el operador y su término. Verifica su vigencia antes de fiarte, y no asumas que otros buscadores usan la misma sintaxis.

### Fechas

Restringir por fecha parece perfecto para una investigación histórica y suele confundir. En un buscador web, la fecha se refiere a la publicación o actualización de la página, no al momento de los hechos. Una página de este año puede tratar de 1920. Limitar la búsqueda a páginas antiguas no te dará documentos antiguos.

Para periodos históricos, pon el periodo en las palabras («1920», «años veinte») y usa recursos con fecha del documento: hemerotecas digitales, bibliotecas, archivos. En las bases de artículos, el filtro de fecha es del año de publicación del estudio.

### Lógica: Y, O, NO

La mayoría de buscadores combinan por defecto las palabras como **Y**: quieren todas. Muchas bases de datos permiten escribir los operadores AND, OR y NOT, a veces en mayúsculas y con paréntesis.

**O** sirve para sinónimos: (sardina OR boquerón) amplía. **Y** sirve para cruzar conceptos: (sardina OR boquerón) AND (salazón OR escabeche) AND (fábrica OR conservera). **NO** sirve para excluir. Los paréntesis agrupan, igual que en aritmética: sin ellos, el sistema puede interpretar otra cosa.

![Comparación de tres operadores lógicos: intersección, unión y exclusión, con su efecto sobre el número de resultados](../../../assets/diagramas/clases/33-04-3.svg)

La figura compara los tres operadores por su efecto. Sostiene la regla de diseño más útil: O dentro de un concepto, Y entre conceptos. Deja de valer si se da por supuesto que todos los servicios respetan los paréntesis o las mayúsculas; algunos los ignoran sin avisar, y conviene probarlo con una consulta de control.

### Truncamiento y comodines

Muchas bases de datos permiten truncar: conserv* recupera conserva, conservas, conservero, conservación. Algunas usan el asterisco para un número variable de caracteres y el signo de interrogación para uno. Útil para plurales y derivados, especialmente en catálogos y bases académicas.

Riesgo: conserv* también recupera «conservador» y «conservatorio». Cuanto más corta la raíz, más ruido. Si tu buscador no admite truncamiento, escribe las formas a mano con O. No todos los buscadores generales admiten comodines como tú esperas; compruébalo.

### Proximidad

Algunas bases permiten pedir que dos términos aparezcan cerca, con operadores del tipo NEAR o W/n, según el servicio. Es intermedio entre la frase exacta y el Y suelto: «sardina» a pocas palabras de «salazón» suele indicar relación. No es universal; consulta la ayuda.

### Vocabulario de época

Las fuentes antiguas usan sus palabras. Para una fábrica de 1920 puede haber «conservería», «fábrica de salazón», «aceitado», «envasado», «operarias», «obreras». Los nombres de oficios, enfermedades, unidades y lugares cambian. Extrae términos de documentos de la época que ya tengas y de estudios sobre ella. Cada documento leído alimenta la siguiente consulta.

Atención a la ortografía: textos antiguos pueden tener grafías distintas y el reconocimiento de caracteres en hemerotecas puede leer mal palabras. Prueba variantes plausibles del error de lectura, como confundir «rn» con «m».

### Ruido y silencio

**Ruido** es recibir muchos resultados que no sirven. **Silencio** es no recibir los que existen. Se curan con movimientos opuestos, y confundirlos es el error más habitual.

Contra el ruido: frase exacta, exclusión, un concepto más con Y, restricción por sitio o tipo, término más específico. Contra el silencio: quitar restricciones, sinónimos con O, truncamiento, otra lengua, otro recurso, términos más generales.

![Cuatro cuadrantes que cruzan muchos o pocos resultados con alta o baja pertinencia para decidir el siguiente ajuste](../../../assets/diagramas/clases/33-04-2.svg)

La matriz sitúa cuatro situaciones y la acción de cada una. Sostiene que el diagnóstico va antes del ajuste. Deja de valer si se miden solo cifras: cien resultados pertinentes pueden ser demasiados para un día y dos pueden bastar para una subpregunta menor.

### Una cosa cada vez

Para aprender de una búsqueda, cambia una sola cosa entre una consulta y la siguiente. Si añades comillas, excluyes dos palabras y cambias el sitio a la vez, no sabrás qué produjo el resultado. Anota la cadena, el recurso, la fecha, cuántos resultados te parecieron útiles entre los primeros veinte y qué viste de nuevo.

![Ciclo de cinco pasos en el que se lanza una consulta, se leen resultados, se diagnostica el ruido o el silencio y se reformula](../../../assets/diagramas/clases/33-04-1.svg)

El ciclo muestra la iteración. Sostiene que el final de una consulta es el comienzo de la siguiente. Deja de valer cuando alcanzas la saturación: si varias vueltas no traen nada nuevo, cambia de recurso o da por buena la cobertura y escríbelo.

### El buscador no es neutral

El orden de resultados favorece lo enlazado, lo reciente o lo comercialmente optimizado. Las respuestas resumidas automáticas pueden mezclar o inventar y no sustituyen a la fuente. Si un buscador muestra un resumen, ábrelo como pista y verifica en el documento original. Si usas un asistente conversacional para sugerir cadenas, pruébalas tú: puede proponer operadores que no existen.

Varía además la ventana: usa otro buscador, una sesión sin historial o un catálogo. Lo que dos herramientas distintas recuperan es menos dependiente de una sola manera de ordenar.

### Leer la página de resultados

La respuesta a una consulta es un documento que también se lee. Mira la dirección antes de hacer clic: dice quién publica. Mira el fragmento que muestra: ¿coinciden tus términos en la misma frase o están dispersos? Mira qué tipos de sitio dominan: si casi todo son tiendas, tu término tiene un sentido comercial que domina el índice y necesitas otro. Si dominan páginas que repiten la misma frase, sospecha un origen común.

Los anuncios se distinguen de los resultados ordinarios con una etiqueta, a veces discreta. No son una señal de calidad. Las sugerencias de búsquedas relacionadas son, en cambio, una fuente útil de sinónimos.

### Buscar en otras lenguas

Para muchos temas hay investigación en inglés, portugués, francés o italiano. Traduce conceptos y no palabras: un traductor automático puede elegir el sentido equivocado de «conserva». Comprueba el término en un título o resumen académico. Anota en tu cadena la lengua usada y, si no puedes leer un resultado, anótalo como «identificado, no leído», en lugar de ignorarlo.

### Guardar lo encontrado

Un resultado puede desaparecer. Cuando algo importe, guarda la referencia completa, la fecha de consulta y, si es lícito, una copia. El servicio Wayback Machine del Internet Archive tiene una función para archivar una página concreta a petición; según su ayuda, guarda esa página una vez, no el sitio entero. Comprueba después que la copia existe y que se ve completa.

### Del lenguaje de la pregunta al lenguaje del documento

Una pregunta está escrita como tú hablas; un documento está escrito como hablaba quien lo produjo. Entre ambos hay un salto que se salva con una pregunta intermedia: ¿qué palabras usaría el autor del texto que quiero encontrar? Quien redactó una licencia industrial no escribiría «trabajo femenino precario», escribiría tal vez «establecimiento para el aderezo y envasado de pescados». Un periodista escribiría «las obreras de las salazones». Un estudioso actual, «mano de obra femenina en la industria conservera».

Haz tres columnas: la palabra de tu pregunta, la del documento de la época y la del estudio actual. Cada columna alimenta un recurso distinto: la de época, las hemerotecas y los archivos; la académica, las bases de artículos; la corriente, el buscador general. Si usas solo la tercera, los archivos parecerán vacíos; si usas solo la primera, los estudios modernos no aparecerán.

### Consultas de identidad: nombres, lugares y organizaciones

Buscar una persona o una empresa tiene sus reglas. El nombre completo entre comillas es un buen comienzo, pero las variantes son muchas: apellido antes que nombre, iniciales, grafías alternativas, nombre de casada, razón social que cambió. La fábrica «Conservas Hermanos Ríos» pudo llamarse antes «Ríos y Compañía». Busca ambas y anota de dónde sacaste la variante.

Para lugares, considera nombres antiguos, divisiones administrativas que han cambiado y formas en otra lengua. Cruza el nombre del lugar con un segundo dato (oficio, fecha, institución) para evitar homónimos. Cuando dos personas o dos pueblos comparten nombre, el dato de contexto es lo único que los separa, y sin él acabarás atribuyendo a uno los hechos del otro.

### Consultas de origen: frases, imágenes y cifras

No siempre buscas un tema; a veces buscas de dónde salió algo. Para una frase atribuida, busca su texto entre comillas y también una parte pequeña y distintiva, porque la atribución puede cambiar la redacción. Para una cifra, busca el número junto con las unidades y el sujeto («ocho mil cajas» con «sardina»), y también escrito con letras. Para una imagen, algunos buscadores permiten buscar por ella; úsalo para hallar usos anteriores, sabiendo que no garantiza el primero.

El objetivo de estas consultas es llegar a un origen identificable. Cuando encuentres la aparición más antigua que puedas, sigue sin afirmar que es el origen: puede haber otra no digitalizada.

### Consultas en bases de datos

En una base de artículos o un catálogo, las consultas se construyen con campos: título, resumen, autor, materia, año. Buscar en «título» es más estricto que en «todo el texto»: menos resultados y más centrados. Prueba primero en título y resumen; si apenas hay resultados, amplía al texto completo.

Muchas permiten guardar la consulta y repetirla, o avisarte cuando aparezcan documentos nuevos. Guarda la cadena como texto en tu cuaderno además de en el servicio, porque las cuentas se cierran y las interfaces cambian. Cuando exportes resultados, anota el número total y la fecha: dentro de seis meses la cifra será otra y tu registro debe explicar cuál era la de ahora.

### Lo que los operadores no hacen

Un operador ajusta la coincidencia, no la calidad. Una frase exacta en un sitio dudoso sigue siendo dudosa. Restringir a un tipo de archivo no vuelve fiable un documento. Y ningún operador te muestra lo que no está indexado: documentos tras un formulario, contenidos en imágenes sin texto, fondos sin digitalizar o páginas que piden no ser rastreadas.

Por eso el cuaderno de consultas tiene una última columna: «qué no pudo encontrar este método». Para Inés: no ve las actas municipales en papel, ni las fotografías sin descripción textual, ni las grabaciones sin transcripción. Esa columna le dice qué canal abrir después.

### Ética y cortesía de la consulta

Una consulta queda registrada en muchos servicios. Si investigas un asunto sensible (salud, delitos, datos de personas), piensa qué escribes y desde dónde, y no incluyas datos personales de terceros en la cadena si no hace falta. Cuando un sitio pide que no se automaticen consultas o limita el acceso, respétalo: recoger resultados en masa con programas puede violar sus condiciones. La investigación para un libro rara vez necesita automatizar nada.

### Construir una cadena paso a paso

Para que no parezca magia, mira cómo se arma una cadena completa para la subpregunta «qué operarias trabajaban en las conserveras de la comarca». Primero, los conceptos: la persona (operaria, obrera, trabajadora), la actividad (conserva, salazón) y el lugar (Cala Fría, la comarca). Segundo, las variantes de cada uno unidas con O: (operaria OR obrera OR trabajadora), (conserva OR conservería OR salazón). Tercero, el cruce con Y entre grupos. Cuarto, el ajuste a la sintaxis del recurso: en un buscador web quizá no hagan falta los Y, porque combina por defecto; en una base, probablemente sí.

Antes de lanzarla, pregúntate qué resultado esperas ver. Si esperas actas y obtienes recetas, la cadena pide algo que el índice interpreta de otro modo, y sabrás por dónde ajustar. Si no esperas nada en concreto, cualquier cosa parecerá buena.

### Cuando el resultado parece demasiado bueno

A veces la primera búsqueda devuelve justo la frase que querías: «las operarias ganaban la mitad que los hombres». Es el momento de desconfiar. Una consulta formulada con tu hipótesis dentro atrae las páginas que la afirman, porque el buscador premia la coincidencia de palabras, no la verdad. Si escribes «abandono de los enfermos», aparecerán textos sobre abandono; los que describen cuidado usarán otras palabras y quedarán fuera.

El remedio es lanzar siempre una segunda consulta que no contenga la conclusión: «salarios operarias conserveras», «jornal obreras salazón». Y una tercera con la hipótesis contraria. Compara qué aparece en cada una y anótalo. Si solo la consulta cargada encuentra apoyo, tienes una pista muy débil. Si las tres coinciden en una fuente con datos, has ganado algo de confianza.

### Cambiar de idioma y de formato dentro de la misma estrategia

Para asegurar que no dependes de un solo tipo de documento, repite la cadena central con distintos formatos: páginas, documentos descargables, imágenes, noticias. Cada formato tiene su población: las noticias dan hechos recientes y declaraciones; los documentos descargables, informes y tesis; las imágenes, objetos y lugares. Un mismo asunto puede estar ausente en uno y abundante en otro.

Si tu tema se discutió en otra lengua, adapta también los operadores a lo que admita el servicio y prueba los términos en ambas. No es raro que un estudio en portugués o en italiano sobre industrias conserveras compare con casos españoles y te dé un marco que la literatura local no ofrece. Anótalo como comparación, no como prueba de lo que pasó en tu lugar.

### Alertas y búsquedas que se repiten

Un libro tarda meses y la literatura sigue creciendo. Muchos buscadores y bases ofrecen avisos cuando aparece algo nuevo para una consulta. Activa uno o dos con tus cadenas más productivas y revisa lo que llega en una fecha fija, no cada vez que suene. Si el servicio no ofrece avisos, anota en tu calendario repetir las consultas antes de entregar el manuscrito. Compara el resultado con el registro anterior para ver solo lo nuevo.

La repetición final sirve también como control: si aparece un estudio que contradice tu tesis, es mucho mejor encontrarlo tú antes de publicar que leerlo en una reseña. Escribe en el método de tu libro la fecha de la última búsqueda, porque fija hasta dónde llega lo que afirmas.

### Un error de lectura del reconocimiento de texto

En las hemerotecas digitales conviene un truco más: mirar la imagen de una página en la que sabes que aparece tu término y ver qué texto reconoció el sistema, si ofrece esa capa. Puede que «conserva» haya quedado como «conferva» o que una palabra partida al final de línea se haya leído como dos. Con dos o tres ejemplos de esos fallos puedes construir variantes que recuperen noticias invisibles para la búsqueda normal. Anótalas en la lista de vocabulario, marcadas como «lectura errónea», para no confundirlas con formas que de verdad se usaban.

Del mismo modo, los titulares y los anuncios se leen peor que el cuerpo del texto, porque usan tipografías llamativas. Si buscas publicidad de una fábrica, hojea las páginas de anuncios de unas cuantas fechas en lugar de confiar en el buscador, y anota qué fechas revisaste.

### Cuándo pedir ayuda

Hay un momento en que refinar más no rinde: la consulta está bien, el vocabulario es amplio y sigue el silencio. Entonces el problema puede no ser la cadena, sino que la información no está indexada o no existe. Antes de seguir, pregunta a una persona: un bibliotecario de referencia, el archivo municipal, una asociación de estudios locales. Lleva tu cuaderno. Verán enseguida qué recurso no probaste, qué término usa su fondo o qué documento nunca se digitalizó. Cinco líneas bien escritas sobre lo intentado valen más que una hora de consultas nuevas.

### Comparar dos consultas para aprender

Una forma sencilla de mejorar es ejecutar dos versiones de la misma consulta y mirar qué cambia. Deja fija la pregunta y altera una sola cosa: un sinónimo, unas comillas, un filtro de sitio. Anota qué resultados aparecen en una y no en la otra y pregúntate por qué. Con pocas comparaciones descubrirás qué palabras usa de verdad tu tema y cuáles solo usas tú. Guarda la versión que mejor responda y, junto a ella, una línea sobre lo que deja fuera, para no confundir una búsqueda afinada con una búsqueda completa.

## Ejemplo guiado

Inés refina una consulta. Los resultados descritos son ficticios.

**Consulta 1.** conservas Cala Fría. Resultados: tiendas, turismo, una página de una marca. Útiles en los primeros veinte: 1. Diagnóstico: ruido comercial.

**Consulta 2.** «fábrica de conservas» «Cala Fría» -tienda -receta. Útiles: 4, incluida una página de una asociación vecinal con fotos. Cambió: frase exacta y dos exclusiones. Nota: repetir sin exclusiones para ver qué se perdió.

**Consulta 3.** («salazón» OR «conservería») «Cala Fría». Aparece un artículo sobre salazones en la comarca. Útiles: 5.

**Consulta 4.** conservas «Cala Fría» filetype:pdf. Un inventario municipal ficticio en PDF que menciona licencias industriales entre 1915 y 1930. Útiles: 2, pero muy buenos.

**Consulta 5.** En una hemeroteca digital: operarias conservas Cala. Sin resultados. Prueba: «obreras» y «fábrica de salazón». Aparece una noticia de 1919 sobre un paro. Útiles: 1, decisivo.

La tabla final de Inés:

| N.º | Cadena exacta | Recurso | Útiles de 20 | Qué aprendió |
| --- | --- | --- | --- | --- |
| 1 | conservas Cala Fría | buscador | 1 | El término arrastra tiendas |
| 2 | «fábrica de conservas» «Cala Fría» -tienda -receta | buscador | 4 | La frase exacta limpia |
| 3 | («salazón» OR «conservería») «Cala Fría» | buscador | 5 | La industria se nombra como salazón |
| 4 | conservas «Cala Fría» filetype:pdf | buscador | 2 | Hay un inventario municipal |
| 5 | obreras «fábrica de salazón» | hemeroteca | 1 | El vocabulario de época es «obreras» |

Su lista inicial de términos tenía tres palabras; al terminar, once. La quinta consulta no habría salido nunca sin la tercera, que le enseñó el vocabulario.

**Lo que Inés revisa después.** Repite la segunda consulta sin las exclusiones y descubre que una de ellas había borrado una página de un antiguo empleado que mencionaba, de paso, una receta de escabeche que se hacía en la fábrica. La guarda: era un testimonio con nombres de secciones de trabajo que no aparecían en ningún otro sitio. Desde entonces anota junto a cada exclusión «probada sin ella: sí o no».

**El hallazgo del inventario.** El PDF municipal menciona licencias, no operarias. Inés no lo estira: anota que prueba la existencia de establecimientos autorizados en esos años, no cuántas personas trabajaban ni cómo. Para eso necesitará padrones, nóminas o testimonios, que irán a su lista de búsqueda en archivos.

**La noticia del paro.** La hemeroteca da un recorte de 1919. Antes de usarlo, lee el número siguiente y el anterior: la primera nota hablaba de «incidentes» y la segunda corregía la hora y el número de establecimientos afectados. Cita la versión corregida y deja constancia de la primera.

Un segundo caso breve. Un autor quiere localizar el origen de la frase «leer es el viaje más barato». La busca entre comillas, encuentra muchas apariciones sin autor y algunas con tres autores distintos. Busca después «el viaje más barato» con cada nombre y con «libro», sin encontrar una obra concreta que la contenga. Conclusión provisional: atribución dudosa; no la citará como de nadie sin una fuente que la documente, y si la usa dirá que circula sin autor verificado.

Un tercer caso, sobre silencio. Una investigadora busca «mujeres lectoras siglo dieciocho» y obtiene muy poco en una base. Prueba con «lectoras», «público femenino» y «biblioteca de señoras», añade el nombre de una región y aparecen estudios sobre inventarios de bienes. La pregunta era buena; las palabras, no.

## Práctica

**Materiales:** tu pregunta y sus subpreguntas, un buscador general, un catálogo o base y una hemeroteca o biblioteca digital si la hay; 90 minutos.

**Paso 1 (15 minutos).** Descompón una subpregunta en conceptos y escribe variantes de cada uno.

**Paso 2 (10 minutos).** Escribe la cadena de partida, ingenua, y anota sus resultados.

**Paso 3 (30 minutos).** Haz cuatro consultas más, cambiando una cosa cada vez: frase exacta, exclusión, O entre sinónimos, restricción por sitio o tipo.

**Paso 4 (15 minutos).** Prueba un recurso distinto con el mejor vocabulario hallado.

**Paso 5 (10 minutos).** Repite la consulta con exclusión sin la exclusión y compara.

**Paso 6 (10 minutos).** Redacta un párrafo con lo aprendido y qué falta.

**Entregables:** `cuaderno-consultas.md` con cinco consultas como la tabla de Inés y la lista de vocabulario antes y después.

**Cómo valorar un resultado útil.** Define el criterio antes de contar, para que las cifras de distintas consultas sean comparables: útil es el resultado que aporta un dato, un documento o un término nuevo para tu subpregunta. Una página que repite lo que ya tienes no cuenta, aunque sea correcta. Una que solo te regala una palabra de época sí cuenta, y conviene marcarlo aparte, porque su valor es para la siguiente consulta.

Cuidado: antes de afirmar que un operador funciona, compruébalo con un caso cuyo resultado conozcas.

## Ejercicios

**Ejercicio 1.** Escribe tres versiones de una consulta sobre tu tema: ancha, media y estrecha. Criterio: cada una cambia un elemento y anotas el efecto. Pista: empieza por quitar o añadir un concepto.

**Ejercicio 2.** Construye una cadena con paréntesis para «efectos de la lectura en voz alta en niños pequeños». Criterio: O dentro de cada concepto, Y entre conceptos. Solución orientativa: («lectura en voz alta» OR «lectura compartida») AND (niños OR infancia OR preescolar) AND (lenguaje OR vocabulario), ajustada a la sintaxis del recurso.

**Ejercicio 3.** Toma una frase repetida en internet y busca su origen con frase exacta. Criterio: registras tres apariciones con su fecha y dices qué no puedes concluir.

**Ejercicio 4.** Explica por qué filtrar por «páginas anteriores a 1950» no sirve para hallar periódicos de 1920. Criterio: distingues fecha de publicación de la página y fecha del documento.

**Ejercicio 5.** Diagnostica: 30 000 resultados sobre «cabo» cuando investigas un cabo geográfico. Propón dos ajustes. Criterio: uno añade contexto y otro excluye, con su riesgo.

**Ejercicio 6.** Entrega tu cuaderno a otra persona y pídele repetir dos consultas. Criterio: explicas las diferencias que encuentre.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Miles de resultados genéricos | Término ambiguo o único | Añadir concepto y frase exacta |
| Ningún resultado | Restricciones excesivas | Retirar filtros uno a uno |
| Faltan documentos conocidos | Falta vocabulario de época | Añadir variantes con O |
| Desaparecen textos buenos | Exclusión demasiado amplia | Comparar con y sin exclusión |
| Filtro de fecha inútil | Se confunde fecha de página y de hechos | Usar hemerotecas y términos de periodo |
| No se sabe qué funcionó | Se cambian varias cosas a la vez | Iterar de a una y anotar |

El más grave es suponer que la sintaxis que funciona en un sitio funciona en todos. Un catálogo puede ignorar tus comillas o tratar el signo menos como texto, sin avisar. La prueba de control con un caso conocido cuesta un minuto.

El segundo es tomar el resumen automático o el primer resultado como la respuesta. La búsqueda termina cuando abres la fuente y compruebas que dice lo que parecía.

## Autoevaluación

1. ¿Qué diferencia hay entre ruido y silencio?

<details><summary>Respuesta</summary>

Ruido: muchos resultados que no sirven. Silencio: no recuperas documentos pertinentes que existen. Se corrigen con ajustes opuestos.

</details>

2. ¿Dónde se usa O y dónde Y?

<details><summary>Respuesta</summary>

O entre sinónimos de un mismo concepto; Y entre conceptos distintos.

</details>

3. ¿Qué riesgo tiene excluir un término?

<details><summary>Respuesta</summary>

Se eliminan documentos útiles que lo mencionan de pasada. Conviene comparar la búsqueda con y sin exclusión.

</details>

4. ¿Qué significa restringir por sitio?

<details><summary>Respuesta</summary>

Limitar los resultados a un dominio o terminación concretos, por ejemplo el de una institución, si el buscador admite ese operador.

</details>

5. ¿Por qué cambiar una sola cosa entre consultas?

<details><summary>Respuesta</summary>

Para saber qué produjo el cambio y aprender cómo responde el servicio.

</details>

6. ¿Qué hay que comprobar antes de fiarse de un operador?

<details><summary>Respuesta</summary>

Que el servicio lo admite y con qué sintaxis, en su ayuda vigente y con una consulta de control.

</details>

7. ¿Cómo aprovechas un documento antiguo para buscar mejor?

<details><summary>Respuesta</summary>

Extrayendo de él nombres de oficios, procesos y lugares tal como se escribían y añadiéndolos como variantes.

</details>

8. ¿Qué indica que has llegado a la saturación?

<details><summary>Respuesta</summary>

Varias consultas con términos y recursos distintos ya no traen documentos nuevos pertinentes; conviene escribir ese criterio.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Operador | search operator | Símbolo o palabra que ajusta cómo se interpreta la consulta |
| Frase exacta | exact phrase | Palabras juntas y en orden, entre comillas |
| Operadores lógicos | boolean operators | Y, O, NO para combinar condiciones |
| Truncamiento | truncation | Recuperar varias terminaciones de una raíz |
| Proximidad | proximity search | Exigir que dos términos estén cerca |
| Ruido | noise | Resultados no pertinentes |
| Silencio | missed results | Documentos pertinentes no recuperados |
| Saturación | saturation | Punto en que nuevas búsquedas no aportan |

## Evidencia y criterio de aceptación

Entrega `cuaderno-consultas.md` con cinco consultas refinadas, la cadena exacta y los resultados útiles de cada una.

Lista de verificación:

- Cada consulta anota cadena literal, recurso y fecha.
- Se cambió una cosa por vez y se dice cuál.
- Hay al menos un uso de frase exacta, uno de O y uno de restricción o exclusión.
- El vocabulario final es más amplio que el inicial.
- Se indica qué quedó sin encontrar.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Consultas sueltas sin cadena exacta ni conteo. |
| Suficiente | Cinco consultas registradas con operadores básicos. |
| Sólido | Además, diagnóstico de ruido y silencio, comparación con exclusiones y vocabulario de época. |

## Límites

La sintaxis y el comportamiento de los buscadores cambian; lo descrito es orientativo y debe verificarse en la ayuda de cada servicio. Los conteos aproximados de resultados que muestran algunos buscadores no son fiables como medida; cuenta tú los útiles en una muestra. Los ejemplos del pueblo, las fábricas y los documentos son inventados.

No uses operadores para acceder a información que no está destinada a ser pública ni a datos personales; que algo sea encontrable no autoriza a usarlo. La protección de datos y el acceso dependen de la ley aplicable y no es asesoría legal. Declara la ayuda de herramientas de inteligencia artificial y verifica cada propuesta. Presenta las cadenas en texto, no como capturas, para que sean legibles con lector de pantalla.

### Preguntas frecuentes

**¿Sirve buscar imágenes?** Sí, como pista: una imagen puede llevar a un fondo o a una publicación. Localiza siempre el origen y sus condiciones de uso.

**¿Cuántos resultados hay que revisar?** No hay un número universal. Fija uno por consulta, por ejemplo veinte, para poder comparar consultas entre sí.

**¿Conviene guardar las cadenas que fallaron?** Sí. Una cadena fallida con su explicación evita repetirla y enseña cómo nombra las cosas el recurso. Además, si tu libro dice que no se encontró algo, las consultas fallidas son parte de la prueba de que lo intentaste con seriedad.

## Fuentes

- Google, ayuda de búsqueda web sobre cómo refinar búsquedas. Qué respalda: los operadores de frase exacta, exclusión, sitio, tipo de archivo y fechas y la regla de no dejar espacio. (oficial, consultada el 2026-12-26) https://support.google.com/websearch/answer/2466433
- Internet Archive, ayuda sobre el uso de la Wayback Machine. Qué respalda: la función de archivar una página a petición y su alcance. (oficial, consultada el 2026-12-26) https://help.archive.org/help/using-the-wayback-machine/
- Cochrane, Cochrane Handbook for Systematic Reviews of Interventions, capítulo sobre búsqueda y selección de estudios. Qué respalda: combinar con O dentro de un concepto y con Y entre conceptos, y la cautela ante NO. (oficial, consultada el 2026-12-26) https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-04
- Ayuda de las bases de datos académicas que uses. Qué respalda: truncamiento, proximidad y sintaxis propios. (sugerida, no consultada en esta versión)
- Umberto Eco, Cómo se hace una tesis, edición en español. Qué respalda: la búsqueda paulatina a partir de lo encontrado. (sugerida, no consultada en esta versión)

## Conexiones y siguiente paso

Ya sabes pedir con precisión en buscadores y bases. Hay un saber que no está en ninguno: cartas, registros, periódicos antiguos y recuerdos. Archivos, hemerotecas y fuentes orales enseña a llegar a él. Después, Gestión de notas y bibliografía te ayudará a no perder lo hallado, y Revisión sistemática y estado del arte mostrará cómo se formaliza una estrategia de búsqueda.

---

<div align="center">

**[← Clase 33.03](../../33/03/README.md) · [📘 Bloque 33](../../../partes/33-investigacion-y-documentacion.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 33.05 →](../../33/05/README.md)**

[⏮ Bloque 32](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md) · [Bloque 34 ⏭](../../../partes/34-psicologia-del-lector.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
