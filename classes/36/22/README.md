<div align="center">

# 📗 Clase 36.22 — Proyecto: matriz de derechos de un título

**Bloque 36 · Propiedad intelectual y derechos · clase 22 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 36.21](../../36/21/README.md) · [📘 Bloque 36](../../../partes/36-propiedad-intelectual-y-derechos.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 37.01 (otro bloque) →](../../37/01/README.md)**

[⏮ Bloque 35](../../../partes/35-audiolibro-y-oralidad.md) · [Bloque 37 ⏭](../../../partes/37-la-editorial-como-empresa.md)

</div>

---

**Roles que más usan esta parte:** [Escritor/a fantasma (ghostwriter)](../../../roles/escritor-fantasma.md) · [Editor/a de adquisiciones](../../../roles/editor-adquisiciones.md) · [Traductor/a literario](../../../roles/traductor-literario.md) · [Gerente de derechos y licencias](../../../roles/gerente-derechos-licencias.md) · [Agente literario](../../../roles/agente-literario.md) · [Productor/a audiovisual y escénico](../../../roles/productor-audiovisual-escenico.md)

## Antes de empezar

Has recorrido todo el bloque: qué protege el derecho de autor, los derechos morales y patrimoniales, la titularidad, los plazos, las excepciones, los contratos, la cesión y la reversión, los derechos subsidiarios y audiovisuales, las licencias abiertas, los registros, la gestión colectiva, los permisos, el plagio, las marcas, la piratería, las plataformas, la inteligencia artificial, los datos personales, la difamación y la negociación. El proyecto reúne todo en una sola herramienta: la **matriz de derechos** de un título.

El caso conductor es ficticio y completo. La editorial Trigal Claro prepara «Sal y memoria», un libro de relatos y recetas sobre un pueblo costero. Tiene texto de Daniela Orrego, traducción de tres poemas, fotografías de archivo, ilustraciones, una portada, citas, una canción, datos de entrevistados y un futuro audiolibro. La editora Camila debe responder una pregunta simple antes de imprimir: ¿podemos publicar todo esto, en qué formatos y dónde?

Vas a producir `matriz-derechos.md` y `matriz-derechos.csv`: cada elemento con titular, base jurídica, permiso o contrato, territorio, plazo, licencias, riesgos pendientes y un resumen de pasos antes de publicar. El criterio de aceptación es que cada fila tenga fuente o documento de respaldo.

Las leyes y plazos dependen del país. La matriz organiza la información; no la sustituye la asesoría legal.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Inventariar todos los elementos de un título y sus formatos.
2. Atribuir titular y base jurídica a cada elemento con documento de respaldo.
3. Leer el alcance de cada documento y detectar huecos frente al plan de publicación.
4. Separar hechos comprobados de supuestos y marcar los pendientes.
5. Priorizar riesgos y asignar acciones con responsable y fecha.
6. Redactar un resumen de decisión para publicar o no publicar.
7. Mantener la matriz viva en reimpresiones y nuevas ediciones.

## Por qué importa

La información sobre derechos suele estar dispersa: contratos en una carpeta, permisos en correos, fotos en un disco, decisiones en la memoria de una persona que ya no trabaja ahí. El día que llega una oferta de traducción, una reclamación o una reedición, nadie sabe qué se puede hacer. La matriz convierte esa dispersión en una tabla que se puede leer en una tarde.

Además, obliga a decir «no lo sé» con honestidad. Una fila vacía es una tarea; una fila rellenada por suposición es una trampa.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Elemento | Cada cosa que entra en el libro | Nada queda sin dueño |
| Titular | Quién puede autorizar hoy | Define a quién pedir |
| Base jurídica | Por qué puedes usarlo | Sin ella no hay uso |
| Respaldo | Documento o constancia | Permite probar |
| Alcance | Formatos, países, plazo | Evita exceder |
| Riesgo y acción | Qué falta y quién lo hace | Convierte problemas en plan |

## La idea, paso a paso

### La matriz y los otros documentos del bloque

La matriz no nace de cero: recoge piezas que ya fabricaste. El cuadro de titularidad aporta la columna de titular y la cadena; la tabla de plazos, las fechas de dominio público; el registro de permisos, el alcance y los vencimientos; la ficha de gestión colectiva, los usos que se cobran por entidades; la búsqueda de título, la fila del nombre; el protocolo de infracciones, qué hacer si algo sale mal; la cláusula de IA, el uso de herramientas; el registro de tratamientos, los datos; la lista de riesgo legal, las personas reales; y el contrato comentado, las condiciones que firmarás.

Si no tienes alguno de esos documentos, la matriz te muestra exactamente dónde se nota su ausencia. Puedes construir una matriz sin ellos, pero tendrás filas pendientes. Relacionar cada documento con sus filas también evita duplicar: un permiso se anota una vez en el registro y la matriz lo referencia por identificador.

### Qué es la matriz

La **matriz de derechos** es una tabla en la que cada fila es un elemento del título y cada columna una pregunta sobre su uso. No es un contrato ni un registro oficial. Es un instrumento de gestión que remite a los documentos, resume su alcance y señala lo que falta.

Su valor está en las relaciones: al mirar una columna ves, por ejemplo, todos los elementos cuyo permiso no cubre el ebook; al mirar una fila ves la historia de un material.

### Un vocabulario controlado

Una tabla se vuelve inútil si cada persona escribe a su manera. Define listas cerradas para las columnas que se filtran. **Base**: propia, contrato, licencia, permiso, abierta, dominio público, excepción, ninguna. **Estado**: confirmado, pendiente, denegado, sustituido, eliminado. **Formatos**: papel, ebook, audio, promoción, productos. **Riesgo**: grave, medio, leve. Escribe además una nota que explique cada valor y quién puede cambiarlo.

Usa el mismo identificador en la matriz, el nombre del archivo de respaldo y las notas. «E05-portada-cesion.pdf» se encuentra solo; «contrato final v3 bueno.pdf» no. Si un documento cubre varios elementos, anota su identificador en cada fila y el número de cláusula que aplica. Así, cuando alguien pregunte por un elemento, llegarás al párrafo exacto sin releer todo.

Evita celdas con textos largos. Lo que necesite explicación va en una nota aparte, enlazada por el identificador. La tabla debe poder leerse de un vistazo.

### Empieza pequeña y crece

Si la lista de columnas te abruma, comienza con seis: identificador, elemento, base, documento, alcance y pendiente. Con ellas ya puedes detectar lo más grave. Añade las demás cuando el título lo pida: territorio cuando vendas fuera, vencimiento cuando haya licencias con plazo, datos personales cuando haya personas. Una matriz pequeña que se mantiene vale más que una enorme que nadie termina. Lo que no conviene posponer es la columna de documento, porque sin ella todas las demás son solo opiniones.

### Las columnas mínimas

Usa al menos: identificador; elemento; ubicación en el libro; creador; titular actual; tipo de base (autoría propia, contrato, licencia, permiso, licencia abierta, dominio público, excepción); documento y su ubicación; territorio; idioma; formatos; plazo o vencimiento; remuneración y pagos pendientes; crédito; derechos reservados por el autor; registros o identificadores; datos personales y personas reales; riesgo; acción; responsable; fecha; verificado por y cuándo.

Puede parecer mucho. La mayoría de las celdas son cortas y varias se repiten. Una columna menos hoy puede ser la que necesites el día de la oferta.

### Un recorrido físico y uno digital

Haz el inventario dos veces, con dos miradas. La primera sigue el objeto impreso: cubierta, lomo, solapas, guardas, portadilla, créditos, índice, capítulos, notas, apéndices, colofón. La segunda sigue los archivos y los canales: el ebook con sus imágenes y fuentes incrustadas, el audiolibro con sus créditos sonoros, la ficha en tiendas con descripción y miniatura, la muestra gratuita, el material de prensa, las publicaciones en redes.

La segunda mirada descubre materiales que la primera no ve: una imagen que solo aparece en la promoción, una canción en un video de lanzamiento, una foto del autor usada en la página web. Cada uno puede necesitar su propio permiso. Numera los hallazgos en orden de aparición y no los reordenes después: el identificador es estable aunque el elemento cambie de página.

### El inventario: no olvidar lo invisible

Empieza por el libro y no por los contratos. Recorre página por página y también los elementos fuera del texto: portada, contraportada, solapas, título, nombre de colección, tipografías, mapas, gráficos, citas, epígrafes, música, fotografías, ilustraciones, traducciones, prólogo, epílogo, índice, biografía y foto de autor, material promocional, metadatos, sinopsis, códigos, audio y video.

Recuerda que hay elementos que no son obras pero requieren atención: datos de personas entrevistadas, imagen de retratados, nombres de marcas, información sensible.

### Filas de tipos que suelen discutirse

Vale la pena mirar despacio los casos frontera. **Cita**: anota la extensión usada, qué comentas, la fuente y la razón por la que crees que la excepción aplica en tu país. **Material de un familiar**: que lo hayas heredado no significa que tengas derechos sobre el texto o la imagen; identifica quién los tiene. **Texto institucional o público**: no todo documento de una institución es libre; busca la condición de uso. **Contenido generado**: anota la herramienta, sus condiciones y si tiene algo que puedas reclamar como propio. **Elementos propios ya publicados**: si cediste derechos, tu propio texto puede necesitar permiso.

En cada caso, la columna de base no basta con una palabra. Añade una nota breve que explique el razonamiento y quién lo revisó. Un razonamiento escrito puede corregirse; una palabra suelta no.

### La base jurídica de cada uso

Cada fila debe responder por qué puedes usar ese elemento. Las bases típicas son:

**Autoría propia**, con la advertencia de comprobar que no contiene material ajeno. **Contrato** de edición, traducción o ilustración, con sus condiciones. **Licencia** concedida por el titular. **Permiso** específico. **Licencia abierta**, con su atribución y condiciones. **Dominio público**, con fuente de la fecha y el país. **Excepción** legal, con su condición: finalidad, extensión, atribución.

Las dos últimas exigen razonamiento escrito. No pongas «dominio público» sin una fecha de fallecimiento y una norma consultada, ni «cita» sin decir qué comentas.

![Capas de respaldo de una fila de la matriz, desde la afirmación hasta el documento, su alcance y la fecha de verificación](../../../assets/diagramas/clases/36-22-3.svg)

La figura muestra que una fila es una cadena: afirmación, documento, alcance leído y verificación. Sostiene que la fila más débil es la que tiene la afirmación y nada detrás. Deja de valer si se entiende el documento como garantía automática: un contrato puede estar mal firmado o el firmante no tener poder.

### Cómo escribir la cadena

La cadena de titularidad cabe en una frase si la estructuras: «creó A; cedió a B por contrato de tal fecha, para tales usos; B concede a la editorial licencia en tal documento». Cuando hay un salto («B dice que A le cedió, pero no muestra el documento»), escribe el salto como tal. No lo cubras con un «según nos informaron».

Con las herencias, anota quién es heredero, con qué documento se acredita y si hay varios que deban firmar. Con las empresas, anota el nombre legal exacto y quién firmó en su nombre. Una marca comercial no es una persona: el permiso debe venir de quien tiene facultades. Si la cadena pasa por una entidad de gestión, registra qué usos administra y cuáles quedan fuera.

Una cadena rota no siempre bloquea: depende del material, del uso y del riesgo. Pero debe quedar a la vista para que quien decide sepa qué está asumiendo.

### Titularidad: quién puede autorizar hoy

No basta con saber quién creó. Puede haber cesiones posteriores, encargos, relaciones laborales, herencias, cotitularidad y entidades de gestión. Para cada elemento, escribe la cadena: quién creó, a quién cedió, qué se conserva. Si un eslabón falta, anótalo como riesgo.

Las fotografías por encargo merecen atención. En Chile, el artículo 34 de la Ley 17.336 atribuye al que encargó la fotografía realizada por contrato el derecho sobre ella, con la salvedad que la norma indica; otros países difieren. Las ilustraciones pedidas por factura no implican por sí solas una cesión amplia.

### Los formatos que nadie anticipó

El plan cambia. Un libro que nace en papel puede acabar en audio, en una antología, en una edición escolar, en una traducción o en una adaptación. No puedes prever todo, pero puedes dejar preparada la pregunta. Para cada fila marca qué pasaría en tres escenarios cercanos: ebook, audiolibro y venta de traducción. Si un elemento no permite alguno, anótalo ahora, cuando todavía puedes negociarlo con calma.

El audiolibro es un buen ejemplo. Una fotografía o un gráfico no existen en audio, pero una canción citada, una voz de entrevistado o la interpretación de quien narra sí. Una traducción puede requerir nuevo permiso para poemas y citas y otra verificación del plazo de dominio público en el país de destino. Una edición escolar puede activar reglas propias sobre material didáctico.

Esta columna de escenarios no obliga a comprar permisos de todo: obliga a decidir qué compras ahora y qué dejas para después, sabiendo el costo de esperar.

### Leer el plazo desde la fecha correcta

Un plazo de ocho años puede contarse desde la firma, desde la entrega o desde la publicación, y la diferencia puede ser de varios meses. Escribe en la celda el hecho que inicia el cómputo y la fecha calculada. Si la publicación se atrasa, recalcula. Cuando el documento no lo dice, anótalo como duda y pide que se aclare por escrito antes de que importe.

### El alcance contra el plan

Escribe el plan de publicación al lado de la matriz: formatos, países, idiomas, plazo de venta, productos, audiolibro, traducción. Luego recorre las filas y compara. La pregunta no es «¿tenemos permiso?», sino «¿este permiso cubre lo que vamos a hacer?».

Un permiso para «edición impresa en Chile por cinco años» no cubre el ebook vendido mundialmente. La matriz lo vuelve visible antes de publicar.

En Chile, el artículo 20 de la Ley 17.336 pide que una autorización precise los derechos concedidos, el plazo, la remuneración, el número de ejemplares, el territorio y demás limitaciones. Esos campos coinciden con las columnas de alcance; úsalos como lista de control incluso si tu país pide otros.

### Una ficha de dominio público

Para cada elemento que declares libre, adjunta una ficha breve: quién es el autor, fecha de fallecimiento o de publicación según lo que exija la regla, país o países consultados, plazo aplicado, fuente legal y fecha de consulta, y qué versión usas. Si usas una fotografía de una pintura antigua, anota también de dónde salió la fotografía. Si no puedes completar la ficha, el elemento no está confirmado como libre.

No mezcles países. Una obra puede estar libre en uno y protegida en otro, y tu libro puede venderse en ambos. Decide la regla más restrictiva para la venta mundial o limita los territorios. Escribe cuál elegiste y por qué.

### Plazos y dominio público

Las obras ajenas antiguas requieren dos verificaciones: la del autor y la de la versión. Una traducción reciente o una edición anotada pueden estar protegidas aunque el original no. Escribe la fecha de fallecimiento, el plazo aplicable consultado, la fuente y la fecha de consulta. Si el plazo depende del país de venta, decide país por país.

Anota también los vencimientos de tus propias licencias. Pon una alerta antes de que venzan.

### Lo que publicas tú con licencia abierta

Si decides publicar una parte de tu libro con licencia abierta, registra en la matriz qué parte es, qué licencia exacta, desde cuándo y dónde se publicó. Comprueba antes que todo lo incluido en esa parte te permite hacerlo: un poema ajeno o una foto de archivo no quedan bajo tu licencia abierta solo porque estén en tu capítulo. Marca en el propio archivo qué elementos quedan excluidos y con qué condiciones, para que quien reutilice no se lleve lo que no le diste.

### Licencias abiertas y condiciones

Si usas material con licencia abierta, escribe la licencia exacta, la atribución requerida, si permite uso comercial, si admite modificaciones y si obliga a compartir igual. Una condición de «compartir igual» puede afectar a la obra derivada que la incorpora. Si no entiendes el efecto, pregunta antes.

Para tus propias obras, registra con qué licencia se publican; una licencia abierta ya concedida suele no poder retirarse de quienes la recibieron.

### Cuando una fila es una persona

Las filas sobre personas exigen un tono distinto. No escribas juicios ni detalles íntimos en la tabla. Anota el identificador, el pasaje, el tipo de riesgo (honra, intimidad, imagen), el consentimiento o la falta de él y el documento donde está el análisis. La tabla la verán quienes maquetan, venden o negocian, y no necesitan saber la enfermedad de nadie para saber que un pasaje está pendiente.

Cuando el riesgo de una persona real se resuelva, conserva la fila con su estado y la medida adoptada. Si alguien reclama más tarde, podrás mostrar qué viste y qué decidiste.

### Personas, datos y marcas

La matriz no es solo de autoría. Añade filas para personas identificables: su consentimiento, su interés público, el riesgo legal y la revisión. Para datos personales, indica base, plazo y dónde están. Para marcas, nombres y títulos, la búsqueda y su fecha. Para IA, qué contenido se generó o asistió y lo que dice la plataforma.

No copies datos sensibles en la matriz: usa un identificador y guarda la información en un lugar con acceso limitado. La matriz circula más que los expedientes.

### Una segunda tabla para lo que se debe

Conviene separar las obligaciones de los derechos. En una tabla aparte, con el identificador del elemento, anota: qué se debe (dinero, ejemplares, crédito, informe), a quién, cuándo, cómo se comprueba y estado. Así, la matriz responde «¿puedo usarlo?» y la segunda tabla responde «¿qué tengo que cumplir por usarlo?».

Marca en color o con una columna los pagos que condicionan la vigencia, porque si no se cumplen puede perderse el derecho. Comprueba cada trimestre los vencidos y los próximos. Un permiso bien negociado y mal pagado es un problema que se fabrica solo.

### Los pagos y las obligaciones

Un derecho también trae deberes: pagar anticipos o regalías, enviar ejemplares, poner créditos, informar ventas, renovar. Incluye columnas o una tabla aparte de obligaciones con fecha. Un permiso cuyo pago no se hizo puede no estar vigente.

### Escribir el riesgo sin adornos

Una mala entrada de riesgo dice «posible problema legal». Una buena dice: «La foto de la p. 34 muestra a una persona reconocible sin autorización; si se publica, podría reclamar; acción: pedir permiso antes del día fijado; si no llega, sustituir por la foto del muelle». La segunda permite decidir y comprobar.

Cada riesgo necesita una fecha de decisión. Sin fecha, la tarea flota hasta la imprenta. Fija además quién tiene autoridad para asumirlo: no la persona que preparó la tabla, sino quien responde por la publicación. Cuando alguien asume un riesgo, escribe la razón, lo que se sabe y lo que no, y si consultó a un abogado. Si nadie quiere firmarlo, probablemente no deba asumirse.

### El riesgo y su prioridad

![Cuatro cuadrantes que cruzan probabilidad y gravedad de un riesgo de derechos para ordenar el plan de acción](../../../assets/diagramas/clases/36-22-2.svg)

La matriz de riesgo ordena el trabajo. Sostiene que no todos los huecos pesan igual: la falta de permiso para una foto de portada bloquea; una fecha de consulta vieja se corrige en el calendario. Deja de valer cuando se usa para ocultar: asumir un riesgo grave no lo hace pequeño, y la decisión debe estar escrita y firmada por quien tiene autoridad.

Para cada riesgo escribe: qué puede pasar, a quién afecta, qué probabilidad le das y por qué, y qué harás. Las opciones son resolver (conseguir documento), reducir (limitar formatos o países), sustituir, eliminar, o asumir con asesoría.

### Ejemplo de redacción prudente

Compara dos frases. «Todo en orden para publicar» afirma más de lo que sueles saber. «A la fecha indicada, los elementos E01 a E04 y E06 tienen documento que cubre papel y ebook en los países previstos; E05 requiere la cesión firmada antes de imprimir; no se verificó la promoción» dice lo mismo que la tabla y señala el límite. La segunda protege a quien firma y ayuda a quien decide. Escribe el resumen con fechas, identificadores y verbos exactos, y termina con lo que no se revisó.

### El resumen de decisión

Al final, una página para quien decide: estado general (publicar, publicar con condiciones, no publicar todavía), los tres riesgos principales, lo que queda pendiente, los costos previstos y quién firma. Debe poder leerse sin abrir la tabla.

![Secuencia de siete pasos para construir una matriz de derechos: inventariar, identificar titular, base jurídica, alcance, riesgos, acciones y verificación](../../../assets/diagramas/clases/36-22-1.svg)

El flujo resume el proceso completo. Sostiene que la matriz se revisa, no solo se llena. Deja de valer si se piensa como una línea recta: un hallazgo en la fase de riesgos puede volver al inventario.

### Qué pasa cuando cambia algo

Define disparadores que obligan a abrir la matriz: una reimpresión, un formato nuevo, una oferta de derechos, un reclamo, el vencimiento de un permiso, un cambio de ley o de política de una plataforma, la salida de una persona que guardaba información. Para cada uno escribe quién revisa y en cuánto tiempo.

Cuando cambie un dato, no borres el anterior: registra el cambio con fecha. Una historia legible ayuda a entender por qué un libro se publicó como se publicó y qué se sabía entonces.

### Mantenerla viva

La matriz tiene un responsable y un calendario: antes de la maquetación final, antes de imprimir, antes de cada formato nuevo o venta de derechos, y al menos una vez al año. Cada cambio se anota con fecha y autor. Guarda las versiones antiguas: sirven para saber qué se creía y cuándo.

Protege el archivo con permisos de acceso y copias de respaldo, porque reúne información comercial y, a veces, personal.

### Verificar antes de confiar

Una matriz completa puede estar mal. Dedica una parte del tiempo a la **verificación cruzada**: otra persona toma al azar varias filas, abre el documento de respaldo y comprueba que lo que dice la celda está en el documento. Si el permiso dice cinco años y la celda dice ocho, hay un error que conviene encontrar antes de la imprenta.

Verifica también lo que no está. Recorre el libro maquetado y busca elementos sin identificador. Revisa la contraportada y la publicidad. Pregunta a quien maquetó qué recursos añadió, como iconos, texturas o fuentes, que rara vez llegan a la tabla por sí solos.

Anota el resultado: cuántas filas revisaste, qué errores encontraste y cómo los corregiste. Esa nota es evidencia de diligencia y, sobre todo, una forma de mejorar tu propio proceso.

## Ejemplo guiado

### Caso: «Sal y memoria»

Todo es ficticio. Camila inventaría once elementos y completa la matriz. Se muestra un extracto.

| ID | Elemento | Base y respaldo | Alcance | Riesgo y acción |
| --- | --- | --- | --- | --- |
| E01 | Relatos y recetas de Daniela | Contrato de edición firmado | Papel y ebook, mundo en español, 8 años | Sin audiolibro: negociar antes de grabar |
| E02 | Tres poemas traducidos | Permiso del titular del original y contrato con traductor | Papel, Chile | No cubre ebook: pedir ampliación |
| E03 | Cinco fotos de archivo | Licencia del archivo | Interior, papel y ebook, 5 años | Vencimiento: alerta a los 4 años |
| E04 | Ilustraciones de Ruth | Licencia escrita | Libro en todos los idiomas, 8 años | Productos fuera: no usar en mercancía |
| E05 | Portada | Encargo a diseñador sin cesión clara | Desconocido | Grave: firmar cesión o rehacer |
| E06 | Dos citas breves | Excepción de cita con comentario | Según ley del país | Verificar extensión y atribución |
| E07 | Versos de una canción | Sin permiso | Ninguno | Eliminar o pedir |
| E08 | Testimonios de vecinos | Consentimiento escrito de tres de cuatro | Papel y ebook | Uno falta: anonimizar o quitar |

**La portada.** Fue un encargo pagado, sin documento de derechos. Riesgo probable y grave: bloquea. Camila escribe a la diseñadora y acuerdan una licencia para todos los formatos previstos y promoción, por escrito.

**Los poemas.** El permiso es solo en papel. El plan incluye ebook. Camila pide la ampliación y, mientras tanto, anota que la versión digital no incluirá los poemas si no llega antes de la fecha de decisión.

**La canción.** Daniela insiste. Camila muestra que no hay base: se elimina y queda una descripción de la escena.

**El testimonio sin firma.** Se decide anonimizar, cambiar rasgos y, si la persona no responde, omitirlo.

**Resumen de decisión** (ficticio): «Publicar con condiciones. Bloqueos: portada sin cesión y poemas sin ebook. Pendientes: un testimonio, ampliación de audiolibro (no se grabará aún). Costos previstos: ampliación de permisos y cesión de portada. Decide la dirección el día acordado. Revisión legal: testimonios».

### Antes y después

**Antes.** Camila tenía una carpeta con correos y la frase «todo está autorizado». **Después.** Tiene una tabla que muestra que dos elementos no lo están para el plan previsto y uno no tiene base. La diferencia no es la tabla en sí: es que ahora se puede señalar qué falta y quién lo hará.

### Segundo caso: la oferta de traducción

Ficticio. Seis meses después de publicar «Sal y memoria», una editorial de otro país pide los derechos de traducción al italiano. Camila abre la matriz antes de responder.

Filtra la columna de idiomas. El texto de Daniela permite traducción según su contrato, con reparto de ingresos. Las ilustraciones de Ruth cubren todos los idiomas. Las fotos de archivo permiten solo el libro original: hay que pedir ampliación o que la editorial extranjera las pida por su cuenta. Los poemas traducidos al español no se venden: el permiso se refiere al texto en español y el titular del original debe autorizar la versión italiana. La portada depende de la cesión firmada, que incluye otras ediciones. Los testimonios dieron consentimiento para papel y ebook en español: hay que pedirlo para la nueva lengua.

**Antes**, una respuesta apresurada habría sido: «Sí, todo está disponible». **Después**, la respuesta es: «Podemos licenciar el texto y las ilustraciones. Fotografías, poemas y testimonios requieren autorizaciones adicionales que detallamos; estimamos tiempos para cada una». La editorial extranjera puede decidir si las gestiona ella, omite materiales o negocia el precio con ese dato.

### Tercer caso breve: la reimpresión

Ficticio. «Sal y memoria» se agota y la editorial decide reimprimir con 24 páginas nuevas. La editora cree que todo está cubierto.

Abre la matriz. La licencia de las fotos dura cinco años y quedan dos meses. El permiso de los poemas fija una tirada máxima que la primera impresión ya alcanzó. Las nuevas páginas incluyen un mapa que nadie registró. Antes de enviar a imprenta, pide renovación de las fotos, ampliación de la tirada de los poemas y la base del mapa. El calendario se corre dos semanas, pero la reimpresión no nace con tres problemas.

### Cuarto caso breve: el material de prensa

Ficticio. A una semana del lanzamiento de «Sal y memoria», la persona de comunicación prepara un video con la canción que se eliminó del libro, una foto de archivo ampliada como afiche y un fragmento del testimonio de un vecino.

Camila abre la matriz y filtra por formato de promoción. La canción tiene el estado «eliminado»: no se usa. La licencia de la foto cubre el interior del libro, no afiches: pide ampliación o usa la ilustración de Ruth, que sí incluye promoción. El testimonio se autorizó para el libro, no para un video: pide consentimiento nuevo o usa una cita propia de Daniela. En una hora quedan tres decisiones tomadas sin improvisar, y la lección es clara: la matriz sirve también para quienes no escribieron el libro.

## Práctica

### Taller: tu matriz

**Materiales:** un título real o simulado con todos sus materiales, contratos y permisos (ficticios si hace falta), una hoja de cálculo y la ley de referencia. **Tiempo:** una jornada, en dos bloques.

1. (40 minutos) Escribe el plan de publicación: formatos, países, idiomas, productos y plazo.
2. (60 minutos) Inventaría todos los elementos, incluidos los invisibles.
3. (90 minutos) Completa titular, base, documento, alcance y vencimiento; marca «pendiente» donde no hay.
4. (40 minutos) Compara alcance con plan y añade riesgos.
5. (30 minutos) Prioriza con la matriz de riesgo y asigna responsable y fecha.
6. (30 minutos) Escribe el resumen de decisión.
7. (30 minutos) Pide a otra persona que verifique tres filas contra sus documentos.

**Entregables:** `matriz-derechos.csv`, `matriz-derechos.md`, `resumen-decision.md` y una carpeta `respaldos/` con los documentos nombrados por identificador.

### Ampliación del taller: la auditoría inversa

Elige un documento de respaldo al azar y busca en la matriz qué elementos dicen apoyarse en él. Luego abre el documento y marca qué autoriza y qué no. **Criterio de aceptación:** encuentras al menos una diferencia entre lo que la matriz supone y lo que el documento dice, o explicas por escrito por qué no hay ninguna. **Comentario:** la auditoría inversa descubre errores de lectura que la revisión fila por fila deja pasar, porque parte de la prueba y no de la afirmación.

## Ejercicios

### 1. Fila mínima

Completa una fila para una fotografía antigua. **Criterio de aceptación:** creador, titular o búsqueda, base, fuente, alcance y acción. **Pista:** si el fotógrafo es desconocido, la base no puede ser «creo que es libre».

### 2. Alcance contra plan

Con un permiso de cinco años solo en papel y un plan de ebook mundial, señala los huecos. **Criterio:** tres huecos y propuesta.

### 3. Priorizar

Ubica cinco riesgos ficticios. **Criterio:** argumento y qué bloquea.

### 4. Contrato mudo

Una ilustración se pagó sin contrato. **Solución comentada:** no asumas cesión; pide documento o sustituye, y registra el riesgo y la fecha límite.

### 5. Licencia abierta

Incluyes un gráfico con licencia que exige compartir igual. **Criterio:** explica el efecto posible y qué consultarías.

### 6. Resumen de decisión

Redacta una página para una dirección. **Criterio:** estado, tres riesgos, pendientes, costos y firma, sin necesidad de abrir la tabla.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Filas «autorizado» sin documento | Confianza en la memoria | Fuente obligatoria por fila |
| Falta la portada o las tipografías | Inventario desde el texto | Recorrer el objeto y la promoción |
| Permiso válido pero insuficiente | No comparar con el plan | Columna de alcance contra plan |
| Nadie actualiza la tabla | Sin responsable | Dueño y calendario |
| Datos sensibles a la vista | Matriz como expediente | Identificadores y acceso limitado |
| Riesgo «asumido» sin firma | Decisión difusa | Quién y cuándo decide |
| Se olvidan los pagos | Solo derechos | Obligaciones con fecha |

El error más grave es rellenar celdas para que la tabla se vea completa. Una fila incompleta honesta es más útil que una completa inventada.

## Autoevaluación

1. ¿Qué diferencia hay entre creador y titular?

<details><summary>Respuesta</summary>

El creador hizo la obra; el titular es quien tiene hoy el derecho para autorizar, que puede ser otro.

</details>

2. ¿Qué bases jurídicas puede tener una fila?

<details><summary>Respuesta</summary>

Autoría propia, contrato, licencia, permiso, licencia abierta, dominio público o excepción.

</details>

3. ¿Por qué comparar con el plan?

<details><summary>Respuesta</summary>

Porque un permiso puede existir y no cubrir los formatos, países o plazo previstos.

</details>

4. ¿Qué haces con un elemento sin base?

<details><summary>Respuesta</summary>

Conseguirla, sustituir o eliminar; asumir solo con decisión escrita y asesoría.

</details>

5. ¿Cuándo revisar la matriz?

<details><summary>Respuesta</summary>

Antes de maquetar e imprimir, antes de un formato nuevo o venta, y periódicamente.

</details>

6. ¿Qué no debe ir en la matriz?

<details><summary>Respuesta</summary>

Datos personales sensibles en detalle; usa identificadores y guarda aparte.

</details>

7. ¿Qué debe contener el resumen?

<details><summary>Respuesta</summary>

Estado, riesgos principales, pendientes, costos y quién decide.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Matriz de derechos | rights matrix | Tabla de elementos, titulares, bases y alcances |
| Cadena de titularidad | chain of title | Serie de actos que explica quién tiene el derecho |
| Base jurídica | legal basis | Razón que permite un uso |
| Alcance | scope | Formatos, territorios, idiomas y plazo |
| Vencimiento | expiry | Fin de vigencia de un permiso |
| Riesgo | risk | Posibilidad de daño o reclamación |
| Respaldo | supporting document | Documento que prueba una afirmación |
| Debida diligencia | due diligence | Comprobación previa y documentada |

## Evidencia y criterio de aceptación

**Artefacto:** matriz de derechos completa con documentos de respaldo y plan de riesgos.

Lista de verificación:

- Cada fila tiene fuente o documento, o la marca «pendiente» con acción.
- Se compararon alcance y plan de publicación.
- Los riesgos tienen prioridad, responsable y fecha.
- Las personas, datos, marcas y uso de IA se trataron.
- Hay resumen de pasos antes de publicar y revisión profesional indicada.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Tabla parcial con afirmaciones sin respaldo |
| Suficiente | Todas las filas con base y plan de riesgos |
| Sólido | Además, verificación cruzada, resumen de decisión y mantenimiento previsto |

## Límites

La matriz no determina la validez de los contratos ni los plazos de cada país. No reemplaza una revisión legal de los puntos graves. Es tan buena como los documentos que la respaldan y como el hábito de actualizarla.

No uses IA para completar celdas con datos que no puedas comprobar: puede inventar titulares, plazos o normas. Si la usas para ordenar información, declara el uso y protege los datos. En accesibilidad, usa encabezados claros y evita depender solo del color para marcar riesgos. En ética, registra también lo que prefieres no usar aunque fuera legal.

### ¿Sirve la matriz para un autor independiente?

Sí, quizá más: tú reúnes todos los roles. Una tabla pequeña evita sorpresas al publicar en plataformas.

### ¿Qué hago con un libro antiguo sin documentos?

Reconstruye lo que puedas: busca contratos, facturas, correos, colofones y catálogos; pregunta a las personas que participaron; anota la fecha y la fuente de cada dato. Donde no quede prueba, escríbelo así y no lo disimules. Antes de reeditar, prioriza los elementos con mayor riesgo, pide autorizaciones nuevas y consulta. Una matriz con vacíos declarados es un punto de partida honesto para resolverlos.

### ¿Puede una matriz reemplazar el asesoramiento?

No. Ordena hechos y documentos para que la asesoría sea más corta y precisa, y muestra dónde está el riesgo. Decidir si un contrato es válido, si una excepción se aplica o si un parecido es infracción exige conocer la ley y los hechos de un caso concreto.

### ¿Cuánto detalle es suficiente?

El que permita a otra persona entender qué se puede hacer y verificarlo sin preguntarte.

## Fuentes

- Chile, Ley N.º 17.336, artículos 20, 34 y 71 B, BCN Ley Chile (oficial, consultada el 2026-12-26). Respalda: contenido de autorizaciones, fotografías por encargo y cita.
- OMPI, Convenio de Berna para la Protección de las Obras Literarias y Artísticas (sugerida, no consultada en esta versión). Respalda: marco internacional de los derechos.
- OMPI, Tratado sobre Derecho de Autor de 1996 (sugerida, no consultada en esta versión). Respalda: derechos en el entorno digital.
- Creative Commons, textos de las licencias (sugerida, no consultada en esta versión). Respalda: condiciones de licencias abiertas.
- International ISBN Agency, manual del usuario del ISBN (sugerida, no consultada en esta versión). Respalda: identificadores por edición y formato.

## Conexiones y siguiente paso

Este proyecto integra desde Derecho de autor: principios hasta Contratos modelo y negociación. La matriz es el punto de partida para La editorial como empresa y Dirección y gerencia editorial, donde los derechos se gestionan como parte del catálogo, y para Localización, traducción e internacionalización, donde cada mercado vuelve a preguntar qué tienes permiso de hacer.

---

<div align="center">

**[← Clase 36.21](../../36/21/README.md) · [📘 Bloque 36](../../../partes/36-propiedad-intelectual-y-derechos.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 37.01 (otro bloque) →](../../37/01/README.md)**

[⏮ Bloque 35](../../../partes/35-audiolibro-y-oralidad.md) · [Bloque 37 ⏭](../../../partes/37-la-editorial-como-empresa.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
