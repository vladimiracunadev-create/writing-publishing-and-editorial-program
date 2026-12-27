<div align="center">

# 📗 Clase 50.16 — Capstone: metadatos, ISBN modelado y costos

**Bloque 50 · Carrera, innovación y proyecto final · clase 16 de 19**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 50.15](../../50/15/README.md) · [📘 Bloque 50](../../../partes/50-carrera-innovacion-y-proyecto-final.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 50.17 →](../../50/17/README.md)**

[⏮ Bloque 49](../../../partes/49-evaluacion-portafolio-y-simuladores.md) · ⛔ último bloque

</div>

---

**Roles que más usan esta parte:** [Publisher y fundador/a de microeditorial](../../../roles/publisher-microeditor.md)

## Antes de empezar

El libro existe en dos formas, rústica y EPUB. Ahora hay que describirlo para que alguien lo encuentre, identificarlo sin confundir formas y saber cuánto cuesta hacerlo y a qué precio podría venderse. Son tres tareas de precisión, y las tres delatan de inmediato las incoherencias acumuladas.

Traes del bloque de metadatos, identificadores y descubribilidad los campos, las materias y el papel de cada identificador. Traes del bloque de datos, analítica y economía editorial los costes, el margen y los escenarios. Traes de Emprendimiento editorial la cuenta del punto de equilibrio.

El caso es *Manos del Molino*, obra inventada de Nadia Solano: diez crónicas, 144 páginas, rústica de 13 × 20 cm y EPUB. Alguien ha escrito en la maqueta un número de trece cifras copiado de un libro que tenía en la mesa «para que se vea como quedará». Eso es exactamente lo que no se puede hacer.

Vas a producir la ficha de metadatos, un ISBN modelado, rotulado como ejemplo y no asignado, y la hoja de costos de producción y precio con supuestos y tres escenarios de tirada.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Redactar una ficha de metadatos coherente para cada forma del libro.
2. Escribir descripción, materias y palabras clave que ayuden a encontrar sin engañar.
3. Explicar qué identifica un ISBN y qué no, y calcular su dígito de control.
4. Modelar un ISBN claramente rotulado como ficticio.
5. Construir una hoja de costos con fijos, variables, supuestos y su origen.
6. Calcular coste unitario, precio tentativo, ingreso neto y punto de equilibrio.
7. Comparar tres tiradas y comprobar la coherencia entre todos los documentos.

## Por qué importa

Un libro mal descrito es un libro invisible: aparece en la sección equivocada, con otro título o sin cubierta. Un identificador usado mal mezcla productos en sistemas que no perdonan. Y una hoja de costos sin supuestos es una cifra que nadie puede revisar.

El criterio de aceptación pide que los metadatos sean coherentes entre formatos, que el ISBN modelado no se presente como real y que los costes tengan supuestos declarados y tres escenarios de tirada. Coherencia, honestidad y trazabilidad.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Metadatos | Datos estructurados sobre cada producto | Permiten encontrar, pedir y catalogar |
| ISBN | Identificador de una forma concreta | Evita confundir productos |
| Coste | Fijo, variable y propio | Muestra lo que hay que cubrir |
| Precio | Decisión con coste, mercado y canal | Determina lo que entra |
| Tirada | Cantidad que se imprime | Equilibra unitario y riesgo |

## La idea, paso a paso

### Qué son los metadatos del libro

Los **metadatos** son la información que describe un producto editorial y que circula separada de él. Un librero decide si pide un libro sin haberlo visto; una biblioteca lo cataloga; un buscador lo muestra o no. Todo eso depende de datos.

En el sector existe un estándar de intercambio para comunicar información de productos, **ONIX for Books**, mantenido por EDItEUR, cuya versión vigente en la fecha de consulta era la 3.1.3. No necesitas generar un mensaje ONIX para este proyecto, pero conviene organizar la ficha pensando en que cada dato tenga su campo y su forma controlada.

### Un producto, una fila

El error de raíz es tratar «el libro» como una sola cosa. La obra es una; los **productos** son varios: la rústica y el EPUB se piden, se venden y se catalogan por separado. Cada uno necesita su fila con los datos comunes y los propios.

| Campo | Común | Rústica | EPUB |
| --- | --- | --- | --- |
| Título y subtítulo | Sí | | |
| Autoría y colaboraciones | Sí | | |
| Idioma | Sí | | |
| Descripción y materias | Sí | | |
| Identificador | | Propio | Propio |
| Forma del producto | | Rústica | EPUB 3 |
| Medidas, páginas, peso | | Sí | No aplica; extensión equivalente si se declara |
| Tamaño del archivo | | No | Sí |
| Accesibilidad | | Según el diseño | Características declaradas |
| Precio y disponibilidad | | Propio | Propio |

![Secuencia en la que la ficha maestra de metadatos alimenta los créditos, los archivos, el catálogo y las hojas de venta, con una comprobación de coherencia](../../../assets/diagramas/clases/50-16-1.svg)

La secuencia muestra una ficha maestra de la que salen los demás documentos. La conclusión es que un error se corrige en el origen y no en cada destino por separado. Deja de valer una vez los datos han salido hacia terceros: las copias de tiendas y catálogos pueden tardar en actualizarse o no hacerlo, así que conviene acertar antes de enviar.

### Título, autoría y colaboraciones

Escribe el título exactamente como en la portada, con el subtítulo en su campo. No metas palabras de reclamo en el título. Cada colaborador con su función: autora, fotógrafa, editor. Usa una sola forma de cada nombre.

### La descripción

La descripción sirve a quien decide. Las dos primeras líneas deben decir qué es el libro, porque a menudo se cortan. Después, contenido concreto, a quién interesa y qué incluye. Evita superlativos que no se pueden comprobar.

> Antes: «Un libro imprescindible y emocionante que no te puedes perder».
>
> Después: «Diez crónicas sobre personas que ejercen hoy su oficio en el barrio del Molino: una panadera, una encuadernadora, un afilador y otras. Cada una sigue una jornada de trabajo y va acompañada de una fotografía».

Ten una versión larga, de unas 120 a 150 palabras, y una corta, de unas 30. Son textos editoriales: se corrigen como el resto.

### Materias y palabras clave

Las **materias** son categorías de un esquema controlado. Un esquema internacional del libro es **Thema**, de EDItEUR, cuya versión 1.7 se publicó el 28 de octubre de 2026; otros mercados usan otros, como BISAC en el ámbito norteamericano. Elige el que use tu mercado, anota la versión y busca los códigos en el esquema oficial: no los escribas de memoria.

Elige la materia más precisa que sea verdadera, con una o dos secundarias. Para crónicas sobre oficios, la forma literaria y el tema social son candidatos; comprueba los códigos concretos antes de ponerlos.

Las **palabras clave** recogen cómo buscaría alguien: oficios, barrio, encuadernación artesanal. No repitas el título ni añadas nombres de autores famosos ni temas que el libro no trata.

### El ISBN: qué identifica

El **ISBN** es el número internacional que identifica una forma concreta de una publicación de un editor determinado. Según la Agencia Internacional del ISBN, cada forma de producto, como la rústica, el EPUB o el PDF, debe identificarse por separado, y el ISBN es solo un identificador: no otorga protección legal ni derechos de autor. Algunos países lo exigen por ley para ciertos usos; consulta a la agencia de tu país.

Los reales los asignan las agencias nacionales o regionales a los editores. No se inventan, no se toman de otro libro y no se reutilizan.

### Su estructura y su dígito de control

![Cinco capas que muestran los elementos de un ISBN de trece dígitos: prefijo, grupo de registro, titular, publicación y dígito de control](../../../assets/diagramas/clases/50-16-2.svg)

La figura separa los cinco elementos de un ISBN de trece dígitos: el prefijo, hoy 978 o 979; el grupo de registro; el elemento del titular; el de publicación; y el dígito de control. Las longitudes de los tres centrales varían, por lo que los guiones no se colocan a ojo. Las capas ilustran jerarquía y no anchuras reales.

El **dígito de control** se calcula con módulo 10 y pesos alternos 1 y 3 sobre los doce primeros dígitos. Se suman los productos, se toma el resto de dividir por 10 y se resta de 10; si el resultado es 10, el dígito es 0.

**Ejemplo con doce dígitos inventados: 979-0-00000-000-?** Los dígitos son 9,7,9,0,0,0,0,0,0,0,0,0. Con pesos 1,3,1,3...: 9×1 + 7×3 + 9×1 + 0 = 39. El resto de 39 entre 10 es 9, y 10 − 9 = 1. El número completaría como 979-0-00000-000-1. Atención: el grupo que empieza por 979-0 se usa para partituras en otro sistema de identificación, así que este número sirve solo para mostrar el cálculo y sería un mal modelo para un libro.

### Cómo modelar sin suplantar

En el proyecto necesitas enseñar que sabes construirlo y que no lo confundes con uno real. La opción más segura es un **patrón con marcas**: `978-XX-XXXXX-XX-C`, con la explicación de cada bloque. Si quieres mostrar el cálculo con cifras, hazlo en la hoja de ejercicio, con el rótulo «EJEMPLO, NO ASIGNADO» junto al número cada vez que aparezca, y no lo pongas en los metadatos de un archivo que pueda circular, ni en un código de barras, ni en la cubierta.

En los créditos escribe: «ISBN: ejemplo de práctica, no asignado». En el paquete EPUB usa como identificador otro tipo, como un identificador único generado, no un ISBN fingido.

Una comprobación de aritmética no hace real un número: un dígito de control correcto solo dice que la suma cuadra.

### Otros datos que se olvidan

Fecha de publicación prevista o ficticia, nombre del sello, lugar, edición, territorio de venta, público, medidas y peso, precio con moneda e indicación de impuestos, disponibilidad, obras relacionadas, información de accesibilidad y advertencias de contenido cuando proceda.

El **depósito legal**, donde existe, es una obligación distinta del ISBN, con su propio trámite. No confundas sus números.

### La hoja de costos

Separa cuatro bloques. **Preparación** (fijos por obra): edición, corrección, diseño, maqueta, fotografías, conversión, pruebas. **Impresión** (dependen de la tirada). **Variables por venta**: comisiones, envíos, derechos. **Generales**: la parte de herramientas y gestión que asignas a este libro. Añade el **trabajo propio** con un valor por hora y un margen para imprevistos.

Cada fila tiene importe, origen y fecha. El origen puede ser un presupuesto real, un precio público, una estimación por horas o un supuesto. Marca cuál.

### Tres tiradas

![Comparación de tiradas de 100, 200 y 400 ejemplares según coste por unidad, dinero inmovilizado y riesgo de sobrantes](../../../assets/diagramas/clases/50-16-3.svg)

La comparación recuerda que bajar el coste unitario cuesta dinero inmovilizado. No hay una tirada correcta en abstracto: depende de las reservas, los actos previstos y el espacio. Las etiquetas describen tendencias; los importes reales los da una imprenta.

Con cifras **ficticias** en unidades monetarias (u.m.): preparación 1.100, que incluye un valor modesto para el trabajo propio; imprenta de 100 ejemplares, 450; de 200, 700; de 400, 1.160.

| Tirada | Imprenta | Total con preparación | Coste por ejemplar |
| --- | --- | --- | --- |
| 100 | 450 | 1.550 | 15,50 |
| 200 | 700 | 1.800 | 9,00 |
| 400 | 1.160 | 2.260 | 5,65 |

El unitario cae, pero la columna total sube. Y el unitario solo es real para quien vende todos los ejemplares. Con 400 impresos y 150 vendidos, el coste por ejemplar vendido es 2.260 entre 150, unas 15.

### Precio, neto y equilibrio

El precio se decide mirando coste, libros comparables, público y canales. Calcula sobre precio sin impuestos. Ejemplo ficticio: precio 14; venta directa deja 14; librería con 35 % de descuento deja 9,10. Con una mezcla supuesta de 60 % directa y 40 % librería, neto medio: 8,40 + 3,64 = 12,04.

Derechos para la autora, supuestos en 10 % del neto: 1,20. Con tirada de 200, los costes fijos y de imprenta suman 1.800. Cada venta aporta 12,04 − 1,20 = 10,84. Se recuperan con 167 ejemplares (1.800 / 10,84 ≈ 166,1, redondeado hacia arriba). Quedan 33 de margen sobre la tirada, sin contar regalos, depósitos legales, ejemplares de la personas retratadas ni devoluciones. Si de 200 se regalan 25, solo 175 pueden venderse y el margen casi desaparece. Esa frase vale más que el decimal.

Haz la misma cuenta para 100 y 400, y para el EPUB, cuyo coste es sobre todo preparación y comisión.

### Escenarios y sensibilidad

Para cada tirada, estima ventas prudente, central y favorable, ancladas en algo observado. Cambia un supuesto cada vez, como el descuento o el número de regalos, y mira qué le pasa al resultado. Señala el supuesto que más pesa: ese es el que hay que comprobar primero.

### Datos comunes y datos que divergen

Al cotejar rústica y EPUB conviene separar lo que debe ser idéntico de lo que puede diferir. Título, autoría, idioma, descripción base y materias suelen coincidir. Identificador, forma, medidas o tamaño, precio, fecha de disponibilidad y características de accesibilidad son propios. Escribe en la ficha, junto a cada campo, si es común o propio. Así, cuando cambie la descripción, sabrás que hay que actualizar dos filas, y cuando cambie el precio de una, no tocarás la otra por inercia.

Las cubiertas también se declaran: la imagen de catálogo del EPUB suele ser solo el frente, mientras el archivo de imprenta incluye lomo y contracubierta. No envíes el segundo donde piden el primero.

### Fechas, territorios y disponibilidad

La **fecha de publicación** es la de puesta a disposición del público que declaras, no la de terminar la maqueta ni la de la imprenta. Si la adelantas en el catálogo y el libro no está, generas pedidos que no puedes servir. En práctica, escribe «fecha simulada».

El **territorio** indica dónde puedes vender, y depende de los derechos que tengas. La **disponibilidad** dice si se puede pedir ahora, si está por publicarse, agotado o descatalogado. Son datos que envejecen: asigna a alguien la tarea de actualizarlos y una fecha de revisión. Un libro agotado que aparece como disponible produce reclamaciones.

### Audiencia y advertencias

Declara para quién es el libro sin inventar rangos. Si es de interés general para personas adultas, dilo. Los campos de edad se reservan para obras donde orientan de verdad, como las infantiles. Las advertencias de contenido, cuando proceden, se redactan de forma descriptiva y breve.

### Metadatos de accesibilidad

El EPUB debe contar qué ofrece: por qué vías se accede a su contenido, qué características tiene, como texto alternativo, índice navegable o estructura de encabezados, y si presenta riesgos como destellos. Añade un resumen legible para personas. Estos datos salen de tu lista de comprobación de la clase anterior, no de una plantilla. Si las alternativas están incompletas, no declares que existen para todas las imágenes. Una declaración falsa es peor que ninguna, porque alguien elegirá el libro confiando en ella.

### Cómo sale el precio de referencia

No hay fórmula única. Una práctica útil es acotar por abajo y por arriba. Por abajo, el precio que, con tu descuento y derechos, deja un aporte por ejemplar suficiente para alcanzar el equilibrio con ventas creíbles. Por arriba, lo que el público paga por libros comparables, que miras y anotas con fecha, sin copiar una cifra de memoria. Entre ambos decides y escribes la razón. Si el suelo queda por encima del techo, el problema no se arregla con el precio: hay que cambiar el producto, el coste o el plan.

En algunos países existen normas sobre precio fijo de venta del libro y sobre descuentos permitidos, además de tipos de impuesto distintos para papel y digital. No los presupongas; consulta la norma aplicable.

### El EPUB también cuesta

Es un error tratar la edición digital como gratuita porque no se imprime. Tiene conversión, descripciones de imagen, validación, pruebas, actualizaciones y comisión de la plataforma, además de la parte de edición y diseño que le asignes. Decide cómo repartes los costes comunes entre ambas formas y aplícalo igual en los escenarios. Repartir todo al impreso hace parecer al EPUB milagroso y al papel inviable, y las dos conclusiones serían falsas. Muestra también la cuenta del conjunto, que no depende del reparto.

### La hoja de cálculo que otra persona puede revisar

Construye la hoja para que se lea sola. Una pestaña o bloque de supuestos, con cada valor una sola vez: descuento, mezcla de canales, derechos, precio, regalos. Otra de costos con su origen. Otra de resultados que solo contenga fórmulas. Si escribes un número a mano dentro de una fórmula, nadie lo encontrará cuando cambie.

Pon unidades en los encabezados, distingue con texto, no solo con color, lo que es dato, supuesto y cálculo, y redondea al final. Añade una fila de control: la suma de ejemplares vendidos, regalados, depositados y en existencia debe dar la tirada. Si no da, hay un error o ejemplares sin explicar.

| Destino de 200 ejemplares (ficticio) | Unidades |
| --- | --- |
| Venta directa prevista | 96 |
| Venta en librerías prevista | 54 |
| Ejemplares para personas retratadas | 10 |
| Difusión y regalos | 12 |
| Depósitos y archivo | 6 |
| Existencia sin destino | 22 |

Con este reparto se prevén 150 ventas, por debajo del equilibrio de 167 calculado antes. La tabla dice algo que el coste unitario ocultaba: tal como está, el proyecto pierde en el escenario central. Las salidas son subir algo el precio si el mercado lo admite, reducir preparación, aumentar la venta directa o aceptar la pérdida como inversión declarada. Cualquiera es legítima; fingir que no existe no lo es.

### Ingresos que aún no son dinero

Las ventas a librerías suelen liquidarse tiempo después, y en depósito solo se cobra lo vendido, con posibles devoluciones. La imprenta, en cambio, cobra pronto. Anota en qué mes sale y entra cada importe. Un proyecto puede recuperar su inversión en el papel y quedarse sin caja por el camino.

Las aportaciones de apoyo, como preventas o ayudas, se registran aparte con sus condiciones. Una preventa es una obligación de entregar, y una ayuda pública suele exigir justificación y plazos.

### Cuánto confiar en cada cifra

No todas las filas merecen la misma confianza. Marca cada una como confirmada, presupuestada o estimada. Si la mayor parte del total está estimada, dilo junto al resultado, y ofrece un intervalo en lugar de una cifra exacta. «Entre 1.700 y 2.100» es más honesto que «1.846,50» cuando tres partidas son conjeturas.

Antes de comprometer la tirada, convierte en presupuesto escrito las dos partidas más grandes que aún sean estimación. Es el paso más barato para reducir la incertidumbre.

### Nombres de archivo y de campo

Un detalle evita muchos errores: usa en la ficha, en la hoja y en los nombres de archivo el mismo identificador interno del proyecto y de cada producto, por ejemplo `MDM-RUS` y `MDM-EPUB`. No es un ISBN ni pretende parecerlo; sirve para que una fila de ventas, un archivo y una ficha se reconozcan entre sí aunque nunca haya identificadores oficiales.

### Impresión por demanda como alternativa

La **impresión por demanda** fabrica ejemplares según se piden. Evita el dinero inmovilizado y las cajas sin abrir, a cambio de un coste por ejemplar normalmente más alto y de menos opciones de papel, formato o acabado. Puede encajar si la demanda es incierta o dispersa, y poco si necesitas cien ejemplares juntos para una presentación a buen precio.

Añádela a tu comparación como un cuarto escenario si tu entorno la ofrece, con las condiciones del proveedor y su fecha de consulta. Comprueba plazos, gastos de envío, control de calidad y qué identificadores exige o proporciona: un identificador facilitado por una plataforma puede tener limitaciones de uso fuera de ella. Lee esas condiciones antes de decidir.

### Reimpresión y segunda edición

Una **reimpresión** repite el libro con, como mucho, correcciones menores; una **nueva edición** cambia el contenido de forma apreciable o su forma, y eso suele requerir identificador propio. Los criterios concretos los marca la agencia del ISBN correspondiente, así que consulta antes de decidir. En la ficha, anota el número de impresión y la edición, y guarda qué cambió en cada una.

Presupuestar una reimpresión es más barato que la primera tirada porque la preparación ya está hecha, pero no es solo imprenta: hay que corregir, exportar, revisar pruebas y actualizar datos.

### Sacar de la hoja una decisión

La hoja no sirve si no termina en una frase. Escribe al final: la tirada elegida, el precio, el número de ventas que la sostiene, el supuesto más frágil, la señal que te haría cambiar y la fecha en que lo revisarás. Por ejemplo, en ficción: «200 ejemplares a 14 u.m.; hacen falta 167 ventas; hoy solo preveo 150; antes de encargar, cierro cuarenta reservas más o rebajo la preparación; reviso el día 20».

Quien lea esa frase puede discutirla. Quien lea solo una tabla de veinte filas tiene que adivinar qué decidiste.

### Quién mantiene los datos después

La ficha no termina con la publicación. Cambia el precio, se agota la tirada, aparece una reseña que puedes citar con permiso, se corrige una errata en una reimpresión o la autora cambia la forma de su nombre. Define quién actualiza la ficha maestra, con qué frecuencia la revisa y a qué destinos debe propagar cada cambio.

Lleva una lista de destinos: los archivos, tu página, cada tienda o distribuidor, los catálogos donde figure. Anota en cada uno la fecha de la última actualización. Sin esa lista, los datos viejos sobreviven donde nadie se acuerda de mirar.

### Errores de descripción que se pagan

Una materia equivocada coloca el libro ante quien no lo quiere. Una descripción que promete una guía práctica cuando son crónicas genera decepción y devoluciones. Unas palabras clave con nombres famosos ajenos pueden incumplir las reglas de las plataformas y confunden a quien busca; comprueba sus políticas vigentes antes de cargar datos.

Antes de enviar, léele la descripción a alguien que no conozca el proyecto y pídele que te diga con sus palabras qué libro espera recibir. Si no coincide con el que hiciste, corrige la descripción. Esa prueba cuesta cinco minutos y revisa lo único que ninguna validación automática puede ver: si lo que dices del libro es verdad para quien lo lee por primera vez.

### Qué mirar en un presupuesto de imprenta

Para comparar dos presupuestos, comprueba que piden lo mismo: formato, número de páginas, papel de interior y cubierta, tintas, acabado, encuadernación, cantidad, pruebas, embalaje, transporte, impuestos y plazo. Uno puede parecer más barato porque no incluye el envío o la prueba física. Pregunta también cuál es la tolerancia de cantidad entregada, ya que algunas condiciones admiten recibir algo más o algo menos, y cómo se factura.

Guarda cada presupuesto con fecha y validez en el expediente, y en la hoja copia solo el total y su desglose. Si el dato es simulado, el archivo lo dice en su primera línea, para que nadie lo tome por una oferta de una empresa real.

Cuando tengas solo un presupuesto, dilo. Una sola oferta no permite saber si es cara; pide al menos otra antes de comprometer dinero de verdad.

### Cuando colaboran varias personas

El orden y la forma de los nombres en los metadatos no son un detalle técnico: deciden quién aparece cuando alguien busca. Acuerda antes quién figura como autoría y quién como colaboración, en qué orden y con qué función, y que coincida con el contrato y la página de créditos.

Pide a cada persona la forma exacta de su nombre, con tildes, segundo apellido si lo usa o seudónimo, y cópiala sin reescribirla. Dos variantes del mismo nombre pueden aparecer en un catálogo como dos personas.

Distingue funciones. Quien fotografía no es autora de las crónicas, y quien corrige no es coautora. Si una persona retratada contó su historia, su lugar es el que se haya acordado, como un agradecimiento; incluirla como autora cambiaría la descripción de la obra y podría tener efectos que nadie negoció.

En nuestra ficción, Nadia Solano figura como autora del texto y de las fotografías, Tomás Vera como editor e Irene Paz como diseñadora. La ficha, los créditos y los acuerdos dicen lo mismo. Comprobarlo cuesta unos minutos en el cotejo y evita la corrección más incómoda que existe, la de un nombre propio mal puesto en un libro que ya circula y en catálogos que no puedes editar tú.

### El cotejo de coherencia

Antes de cerrar, compara en una tabla título, subtítulo, autoría, edición, páginas, formato, precio e identificador en: portada, cubierta, créditos, ficha, EPUB, PDF, hoja de costos y plan. Cualquier diferencia no explicada es un error. Las 144 páginas de la maqueta son las 144 de la ficha y las del presupuesto de imprenta.

## Ejemplo guiado

### Caso: la ficha de Manos del Molino

Todos los datos son ficticios.

**Paso 1, detectar.** El número copiado de otro libro se elimina de la maqueta, de la cubierta y del EPUB. Se busca en todos los archivos y se anota el cambio.

**Paso 2, ficha maestra (extracto).**

> Título: *Manos del Molino*. Subtítulo: *Crónicas de oficios*.
> Autora: Nadia Solano. Edición: Tomás Vera. Diseño: Irene Paz. Fotografías: Nadia Solano.
> Idioma: español.
> Rústica: 13 × 20 cm, 144 páginas, precio de práctica 14 u.m.
> EPUB: EPUB 3, accesibilidad según lista, precio de práctica 6 u.m.
> Identificador: ejemplo de práctica, no asignado.

**Paso 3, descripción.** Se escribe la larga y la corta. La primera versión corta decía «la historia del barrio»; se cambia a «diez crónicas de oficios del barrio del Molino» porque el libro no es una historia.

**Paso 4, materias.** Se consulta el esquema elegido, se anota versión y códigos comprobados en la fecha; se descartan dos categorías atractivas que no describen el contenido.

**Paso 5, costos.** Cada fila con origen: presupuesto ficticio de imprenta, horas registradas, supuestos.

**Paso 6, decisión.** Con 58 reservas inventadas y un acto confirmado, se elige 200. Se anota: «No 400: aunque el unitario es menor, en el escenario prudente sobrarían más de 250 ejemplares».

**Paso 7, cotejo.** Se descubre que la cubierta dice «Crónicas de oficio», en singular. Se corrige en la ficha maestra, que era la correcta, y se regenera la cubierta.

### Caso 2: un comprador que no encuentra el libro

Seguimos en la ficción. Antes de dar por cerrada la ficha, Nadia pide a un librero amigo que busque el libro solo con ella delante, imaginando que un cliente pregunta por «ese de la gente que trabaja en el barrio».

Con la primera versión, el librero duda: la descripción empieza hablando de la memoria y el tiempo, y la materia principal es de ensayo. No sabe si es historia local, fotografía o narrativa.

> Antes: «La memoria de un lugar se guarda en las manos de quienes lo habitan».
>
> Después: «Crónicas breves sobre diez oficios que se ejercen hoy en el barrio del Molino. Con una fotografía por capítulo».

La frase poética pasa a la contracubierta, donde acompaña a un libro que ya se ha identificado. La materia principal se cambia a la forma literaria que mejor describe las crónicas, comprobada en el esquema, y «oficios artesanales» entra como palabra clave. El librero responde que ahora sabría en qué mesa ponerlo. Es una sola persona y no prueba nada sobre el mercado, pero descubrió una ambigüedad que ninguna revisión de erratas habría visto.

### Caso 3: el supuesto que movía todo

Ficción otra vez. Nadia presenta su hoja: con 200 ejemplares, el libro se recupera. Tomás pide ver los supuestos y cambia tres valores, de uno en uno.

Primero, sube el descuento de librería de 35 a 45 %. El neto de librería baja de 9,10 a 7,70 y el neto medio de 12,04 a 11,48. Con derechos del 10 %, el aporte pasa a 10,33 y el equilibrio sube de 167 a 175.

Segundo, vuelve al 35 % y cambia la mezcla a 30 % directa y 70 % librería. El neto medio queda en 10,57, el aporte en 9,51 y el equilibrio en 190, casi toda la tirada.

Tercero, deja la mezcla inicial y suma 300 u.m. de maqueta que Nadia había dado por «gratis». El total es 2.100 y el equilibrio, 194.

La conclusión escrita es que la mezcla de canales y el trabajo no contado pesan más que el descuento. Nadia decide comprobar primero cuánto puede vender directamente, con una preventa corta, antes de fijar la tirada. No sabe aún la respuesta, y lo dice.

## Práctica

### Taller: ficha, identificador y costos

**Materiales.** Los archivos finales, hoja de cálculo, el esquema de materias de tu mercado, uno o dos presupuestos de imprenta o precios públicos fechados.

**Tiempo.** Unas cinco horas.

1. **Ficha maestra (60 min).** Una fila por producto.
2. **Descripciones (45 min).** Larga y corta.
3. **Materias y palabras (30 min).** Con esquema y versión.
4. **ISBN modelado (30 min).** Patrón y ejercicio de cálculo rotulado.
5. **Costos (60 min).** Cuatro bloques y origen.
6. **Tres tiradas y escenarios (45 min).**
7. **Cotejo de coherencia (30 min).**

**Entregables.** `04-metadatos-costos/ficha-metadatos.md`, `isbn-modelado.md` y `costos.csv`.

## Ejercicios

### 1. Descripción

Reescribe una contraportada llena de adjetivos.

**Criterio de aceptación:** las dos primeras líneas dicen qué es. **Pista:** responde qué, sobre quién y para quién.

### 2. Dígito de control

Calcula el de 978000000000.

**Criterio:** muestras la suma. **Solución comentada:** 9×1 + 7×3 + 8×1 = 38; 10 − 8 = 2. Es aritmética de práctica, no un número asignado.

### 3. Coste por vendido

Con 300 impresos, 2.000 de coste total y 120 vendidos, calcula.

**Criterio:** unas 16,7 por vendido frente a 6,7 por impreso. **Pista:** explica la diferencia.

### 4. Sensibilidad

Sube el descuento de librería de 35 a 50 % y recalcula.

**Criterio:** nuevo equilibrio y conclusión. **Pista:** recalcula el neto medio.

### 5. Caza incoherencias

Introduce tres en copias de tus documentos y pide a otra persona que las halle.

**Criterio:** tabla de cotejo completa. **Pista:** páginas, subtítulo, precio.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Un identificador para dos formas | Se piensa en la obra | Uno por producto |
| Número real en una maqueta de práctica | Se copió para rellenar | Patrón rotulado |
| Datos distintos en cada documento | No hay ficha maestra | Un origen y cotejo |
| Coste sin origen | Cifra de memoria | Fuente y fecha por fila |
| Precio calculado con impuestos | Se usa el de venta al público | Base sin impuestos |
| Tirada elegida por el unitario | No se mira el total | Escenario prudente |

El error inaceptable es el segundo: un identificador ajeno puede acabar en un sistema y mezclar tu libro con otro.

## Autoevaluación

**1. ¿Por qué la rústica y el EPUB llevan identificadores distintos?**

<details><summary>Respuesta</summary>

Son productos distintos que se piden, venden y catalogan por separado.

</details>

**2. ¿Da el ISBN derechos sobre la obra?**

<details><summary>Respuesta</summary>

No; es un identificador, sin protección legal ni de autoría.

</details>

**3. ¿Un dígito de control correcto prueba que un ISBN existe?**

<details><summary>Respuesta</summary>

No, solo que la aritmética es consistente.

</details>

**4. ¿Qué es la ficha maestra?**

<details><summary>Respuesta</summary>

El único lugar donde se define cada dato, del que se copian los demás documentos.

</details>

**5. ¿Por qué el coste unitario puede engañar?**

<details><summary>Respuesta</summary>

Supone vender toda la tirada; el coste por ejemplar vendido puede ser mucho mayor.

</details>

**6. ¿Qué debe llevar cada fila de costos?**

<details><summary>Respuesta</summary>

Importe, origen, fecha y si es presupuesto, dato o supuesto.

</details>

**7. ¿Cómo se elige una materia?**

<details><summary>Respuesta</summary>

La más precisa que sea verdadera, del esquema del mercado, comprobando el código y la versión.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Metadatos | metadata | Datos estructurados que describen un producto. |
| ISBN | ISBN | Número que identifica una forma de una publicación. |
| Dígito de control | check digit | Cifra calculada para detectar errores. |
| Materia | subject | Categoría de un esquema controlado. |
| ONIX | ONIX | Formato estándar de intercambio de datos de productos. |
| Tirada | print run | Número de ejemplares impresos. |
| Coste unitario | unit cost | Coste total dividido entre unidades. |
| Sensibilidad | sensitivity | Cambio del resultado al variar un supuesto. |

## Evidencia y criterio de aceptación

El artefacto son la ficha de metadatos, el ISBN modelado rotulado como ejemplo y la hoja de costos.

**Lista de verificación**

- Una fila por producto con datos comunes y propios.
- Descripción larga y corta, materias con esquema y versión.
- Ningún identificador real ni número que pueda pasar por real.
- Costos con origen y fecha.
- Tres tiradas, neto, equilibrio y escenarios.
- Cotejo de coherencia sin diferencias abiertas.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Datos sueltos, cifras sin origen |
| Suficiente | Ficha coherente, ISBN rotulado y tres escenarios |
| Sólido | Además, sensibilidad, supuesto crítico y cotejo revisado por otra persona |

## Límites

No se asignan identificadores ni se da asesoría fiscal. Las obligaciones de ISBN, depósito legal, precio del libro, impuestos y etiquetado varían por país. Los importes son ficticios. Las versiones de estándares citadas corresponden a la fecha de consulta y cambian.

La inteligencia artificial puede proponer descripciones y palabras clave, pero tiende a exagerar y puede inventar códigos de materia o números: comprueba cada código en su esquema, no le pidas identificadores y declara el uso.

### Preguntas frecuentes

**¿Puedo pedir un ISBN real para el proyecto?** Solo si vas a publicar de verdad y eres quien corresponde según tu agencia. No es necesario para aprobar.

**¿Debo ofrecer un descuento por la compra del impreso y el EPUB juntos?** Es una decisión comercial posible si tus canales la permiten y la norma de precios aplicable no lo impide. Si la incluyes, calcula su efecto en la hoja como una línea más, con el neto real de ese lote, y no la presentes como disponible hasta haberla probado.

**¿Y si la imprenta cambia el precio después?** Actualiza la fila con fecha y recalcula los tres escenarios. Conserva la versión anterior: muestra cuánto se movió el equilibrio y ayuda a decidir si el precio de venta aguanta. Los presupuestos tienen plazo de validez, así que anótalo.

**¿Incluyo mi trabajo como coste si no me pago?** Sí, en una fila aparte. Puedes mostrar el resultado con y sin él, pero sin esa fila un libro parece rentable cuando en realidad lo sostienen tus noches.

**¿El código de barras es el ISBN?** El código de barras representa gráficamente un número, normalmente derivado del ISBN. En práctica no generes uno que parezca válido.

## Fuentes

- Agencia Internacional del ISBN, «What is an ISBN?». Qué respalda: la estructura de cinco elementos, el cálculo módulo 10, la identificación separada de cada forma y que no confiere protección legal. (oficial, consultada el 2026-12-27)
- EDItEUR, ONIX for Books. Qué respalda: la versión 3.1.3 como vigente. (oficial, consultada el 2026-12-27)
- EDItEUR, Thema, versión 1.7 publicada el 28 de octubre de 2026. Qué respalda: el esquema internacional de materias y su versión. (oficial, consultada el 2026-12-27)
- Book Industry Study Group, códigos BISAC. Qué respalda: la existencia de otro esquema de materias usado en algunos mercados. (sugerida, no consultada en esta versión)
- Thomas Woll, Publishing for Profit. Qué respalda: la estructura de costes por título y la tirada. (sugerida, no consultada en esta versión)

## Conexiones y siguiente paso

Esta clase se apoya en los bloques de metadatos y de datos y economía editorial, y usa los archivos de Capstone: cubierta, interior, EPUB y PDF de impresión.

La siguiente, Capstone: contrato modelo, plan multicanal y marketing, fija las condiciones entre quienes hacen el libro y decide por dónde y cómo llegará a sus lectores.

---

<div align="center">

**[← Clase 50.15](../../50/15/README.md) · [📘 Bloque 50](../../../partes/50-carrera-innovacion-y-proyecto-final.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 50.17 →](../../50/17/README.md)**

[⏮ Bloque 49](../../../partes/49-evaluacion-portafolio-y-simuladores.md) · ⛔ último bloque

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
