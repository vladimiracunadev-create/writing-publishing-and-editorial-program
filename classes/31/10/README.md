<div align="center">

# 📗 Clase 31.10 — Escrituras de derecha a izquierda (RTL)

**Bloque 31 · Localización, traducción e internacionalización · clase 10 de 20**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 31.09](../../31/09/README.md) · [📘 Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 31.11 →](../../31/11/README.md)**

[⏮ Bloque 30](../../../partes/30-bibliotecologia-catalogacion-y-preservacion.md) · [Bloque 32 ⏭](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md)

</div>

---

**Roles que más usan esta parte:** [Traductor/a literario](../../../roles/traductor-literario.md) · [Gerente de derechos y licencias](../../../roles/gerente-derechos-licencias.md) · [Asesor/a de propiedad intelectual](../../../roles/asesor-propiedad-intelectual.md)

## Antes de empezar

En Tipografía multilingüe y codificación Unicode aprendiste que un carácter correcto puede verse mal por la fuente, la codificación o el idioma sin marcar. Aquí se añade un problema distinto: los caracteres están bien, la fuente los tiene y aun así la línea se lee en un orden imposible. Traes además de Localización de libros: más allá de traducir la idea de que las imágenes y la estructura del libro también se adaptan.

No necesitas leer árabe ni hebreo. Sí necesitas asumir un límite: podrás construir una maqueta y detectar muchos fallos estructurales, pero **no podrás aprobar el texto**. Para eso hace falta una persona nativa o competente en la lengua.

El caso conductor es el de Irene Prado, personaje inventado, que prepara un folleto bilingüe en español y árabe para un museo. En la versión árabe, el número de teléfono aparece al revés, los paréntesis parecen cambiados de sitio, el punto final salta al principio de la línea y el folleto se abre por el lado equivocado. El texto árabe lo tradujo una profesional y es correcto. Lo que falló es la composición.

Vas a producir `maqueta-rtl.md`: una maqueta de una página bilingüe con texto de derecha a izquierda (RTL) y de izquierda a derecha (LTR), con revisión de dirección y puntuación.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar la diferencia entre orden lógico y orden visual en un texto bidireccional.
2. Predecir qué pasa con números, signos y fragmentos latinos dentro de una línea RTL.
3. Indicar la dirección con marcado o con caracteres de control según el contexto.
4. Identificar los cambios de maqueta: márgenes, listas, tablas, imágenes, encuadernación y paginación.
5. Construir una página bilingüe y una batería de pruebas de dirección y puntuación.
6. Preparar la revisión por una persona competente en la lengua.
7. Reconocer lo que una maqueta propia no puede garantizar.

## Por qué importa

Un libro mal orientado es desconcertante para sus lectores: números y direcciones erróneas, frases que se leen en orden invertido, un objeto que se hojea al contrario. En textos informativos puede provocar errores graves, como un teléfono invertido o una dosis mal presentada. Y muchos equipos descubren estos fallos tarde, porque quienes maquetan no leen la lengua y el archivo «parece» bien.

Además, millones de personas leen en escrituras de derecha a izquierda. Tratar su composición como un detalle de última hora es una forma de excluirlas.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Orden lógico y visual | El algoritmo reordena por tramos | Explica fallos que parecen aleatorios |
| Dirección base | Marca el sentido del párrafo | Decide dónde quedan signos y alineación |
| Aislamiento | Separa fragmentos de dirección contraria | Evita que un fragmento desordene a sus vecinos |
| Maqueta espejada | Márgenes, orden y lomo invertidos | El libro se comporta como espera su lector |
| Revisión nativa | Juicio sobre forma y sentido | Detecta lo que el código no ve |

## La idea, paso a paso

### Escrituras de derecha a izquierda

El árabe y el hebreo se escriben de derecha a izquierda. El árabe se usa además, con letras adicionales, en otras lenguas como el persa y el urdu. El hebreo se usa para el hebreo y para lenguas como el yidis. Hay más escrituras RTL, pero estas son las más frecuentes en proyectos editoriales.

La escritura **árabe** es cursiva: las letras de una palabra se unen y cambian de forma según estén al principio, en medio, al final o aisladas. La computadora guarda la letra base; el motor de texto elige la forma. Si el programa no hace ese trabajo, las letras aparecen sueltas y en orden inverso, un síntoma inconfundible. El **hebreo** no une las letras, aunque algunas tienen una forma distinta al final de la palabra y puede llevar puntos vocálicos que exigen buen posicionamiento de marcas.

Las vocales breves en árabe y hebreo se escriben a menudo sin marcar en textos corrientes. Cuando se marcan, como en libros infantiles, poesía o textos religiosos, la fuente debe colocar las marcas con precisión y conviene dejar más interlínea.

### Orden lógico y orden visual

La idea que resuelve la mayoría de las confusiones: el texto se **guarda en orden lógico**, es decir, en el orden en que se lee y se pronuncia, no en el orden en que se ve. La primera letra de una palabra árabe es la primera del archivo y aparece a la derecha.

Cuando en una misma línea se mezclan escrituras, el **algoritmo bidireccional de Unicode** (documento conocido como UAX #9) determina el **orden visual**. No es necesario que conozcas sus reglas en detalle. Sí que entiendas que trabaja por tramos, según las propiedades de dirección de cada carácter y la **dirección base** del párrafo.

![Secuencia de cuatro etapas: texto guardado en orden de lectura, tipo de dirección de cada carácter, algoritmo que reordena y línea mostrada](../../../assets/diagramas/clases/31-10-1.svg)

La cadena muestra los cuatro pasos entre lo guardado y lo mostrado. La conclusión es que si la línea se ve desordenada, el texto guardado puede estar perfectamente, y que el remedio suele estar en la dirección indicada, no en reescribir las letras. Deja de valer cuando alguien ha escrito el texto «al revés» a mano para que se vea bien en un programa que no soporta RTL: entonces el archivo está corrupto y hay que reescribirlo.

**Contraejemplo.** Invertir una cadena árabe carácter por carácter para que un programa antiguo la muestre «bien» rompe la búsqueda, la copia, la accesibilidad y la corrección. El síntoma desaparece en la pantalla y el problema queda dentro del libro.

### Caracteres fuertes, débiles y neutros

Los caracteres tienen propiedades de dirección. Las letras árabes, hebreas o latinas son **fuertes**: tienen dirección propia. Las cifras son **débiles**: siguen reglas particulares, y los números se leen habitualmente de izquierda a derecha incluso dentro de una frase árabe o hebrea. Los espacios, la mayoría de la puntuación y algunos símbolos son **neutros**: toman la dirección del contexto.

De aquí nacen los fallos típicos. Un punto final en una frase árabe compuesta con dirección base LTR puede quedar en el lado equivocado. Un número de teléfono con guiones puede mostrarse con los grupos en otro orden. Un nombre de producto latino seguido de paréntesis puede «saltar» de posición. No son caprichos: el algoritmo aplica reglas a neutros que no tienen dirección propia.

Las **cifras** tienen además formas. En muchos países árabes se usan cifras árabe-índicas (٠ a ٩); en otros, como buena parte del Magreb, las cifras europeas. La elección es editorial y depende del público; no la asumas.

### La puntuación y los signos

La escritura árabe tiene signos propios: la coma ، el punto y coma ؛ y el signo de interrogación ؟. Deben ser los caracteres árabes y no los latinos girados a mano. En hebreo se usa en general la puntuación latina, con particularidades propias para abreviaturas y para citar.

Los **paréntesis, corchetes y ángulos** son signos pareados que el algoritmo y la fuente reflejan según la dirección. Por eso, si se ven al revés, probablemente la dirección base o el aislamiento están mal; no los sustituyas por el signo opuesto, porque en otro dispositivo se verán mal.

### La dirección base y el marcado

La **dirección base** es la dirección general de un párrafo o bloque. Determina la alineación y el comportamiento de los neutros. En documentos HTML y en EPUB se indica con el atributo dir («rtl» o «ltr») y se acompaña del atributo de idioma. En programas de maquetación hay controles equivalentes de dirección de párrafo y de documento, cuyos nombres varían.

Para un **fragmento** de dirección contraria dentro de un párrafo, como un título en español dentro de una frase árabe, conviene **aislarlo**: decirle al algoritmo que ese trozo se ordena por dentro y no altera a sus vecinos. En HTML se usa un elemento con su propio dir, o el elemento bdi, pensado para textos cuya dirección no se conoce de antemano, como un nombre introducido por un usuario.

![Comparación entre indicar la dirección con marcado del documento y usar caracteres de control invisibles en texto plano](../../../assets/diagramas/clases/31-10-3.svg)

La comparación opone el marcado a los caracteres de control. La recomendación del W3C es usar marcado siempre que se pueda, sobre todo para bloques, y recurrir a controles cuando no hay marcado, por ejemplo en texto plano o en un atributo. La comparación deja de valer si el programa de destino no admite los controles: entonces hay que probar, no confiar.

### Controles invisibles

Cuando necesites caracteres de control, los que tanto Unicode como el W3C recomiendan para fragmentos incrustados son los de **aislamiento**: U+2067 (aislamiento de derecha a izquierda), U+2066 (de izquierda a derecha), U+2068 (según la primera letra fuerte) y U+2069, que cierra cualquiera de ellos. Los antiguos controles de **incrustación** (como U+202A o U+202B) actúan con demasiada fuerza sobre el entorno. Existen además las marcas U+200E y U+200F, que aportan una dirección puntual, por ejemplo después de un signo neutro, y que rara vez se necesitan si los fragmentos están bien aislados.

Son invisibles: si no los ves, puedes borrarlos sin querer o dejar uno sin cerrar. Activa la vista de caracteres ocultos y documenta dónde los pusiste. Comprueba que el formato de destino los conserve.

### Cómo diagnosticar una línea desordenada

Cuando una línea se ve mal, no empieces por editar el texto. Primero confirma que los caracteres guardados son los correctos: copia la línea a un editor que muestre el texto en orden lógico o revisa sus puntos de código, como hiciste en la clase de Unicode. Si el orden guardado es correcto, el problema está en la dirección o en el aislamiento. Segundo, mira la dirección base del párrafo: un párrafo árabe o hebreo declarado como LTR explica la mayoría de los signos fuera de sitio. Tercero, localiza el fragmento de dirección contraria y aíslalo. Cuarto, vuelve a exportar y compara en el destino.

Cambia una sola cosa cada vez. Si aplicas a la vez una fuente nueva, un control invisible y otra alineación, no sabrás cuál resolvió el fallo ni cuál creó el siguiente. Anota lo que probaste: la próxima línea parecida se resolverá en minutos.

### La maqueta se refleja

Un libro RTL no es un libro LTR con letras distintas. Muchos elementos se reflejan:

![Cuatro capas desde el carácter hasta el objeto físico que cambian al maquetar un libro de derecha a izquierda](../../../assets/diagramas/clases/31-10-2.svg)

Las capas van de la letra al objeto físico. La conclusión es que corregir solo la dirección del párrafo deja el libro incompleto. Deja de valer como regla mecánica: no todo se refleja, como verás enseguida.

El **lomo** queda a la derecha y el libro se abre de izquierda a derecha: la primera página está donde un lector de español vería la última. Márgenes interiores y exteriores se intercambian; los números de página y los encabezados cambian de lado; las columnas se leen de derecha a izquierda; las listas llevan sus viñetas a la derecha; las tablas ordenan sus columnas al revés; las sangrías pasan al otro lado.

En EPUB, la dirección de avance de páginas se declara en el paquete (el atributo page-progression-direction con valor «rtl»), y los lectores pueden tratarlo de forma distinta: pruébalo en varios.

### Lo que no se refleja

No todo se voltea. Una fotografía de personas no se espeja, porque cambiaría la escena y quizá el texto visible en ella. Los relojes, los logotipos, las partituras, las notaciones científicas y muchos números mantienen su orientación. Los íconos que representan dirección, como una flecha de «siguiente», suelen reflejarse; los que representan objetos reales, no necesariamente. Un mapa nunca se refleja: la geografía no cambia de lado.

La regla práctica: pregunta si la imagen representa el **orden de lectura** o representa el **mundo**. Lo primero se adapta; lo segundo se respeta. Pide criterio a la persona de la cultura de destino y al titular de las imágenes.

### Libros bilingües

Una página con dos direcciones pide decisiones: ¿columnas paralelas, texto enfrentado o páginas alternas?, ¿qué lengua queda a la derecha?, ¿por dónde se abre el libro? Si el libro es principalmente en español con un apéndice en árabe, se abre como un libro LTR y el apéndice puede tener su propia dirección dentro de la página. Si es bilingüe a partes iguales, algunas ediciones se abren por ambos lados, cada lengua desde su portada. Cada opción afecta a la paginación y al índice.

Las dos escrituras no tienen la misma altura, peso ni densidad. Ajusta el cuerpo y el interlineado de cada una hasta que el color de la página se vea equilibrado, y no fuerces un mismo número. El texto árabe puede ocupar más o menos espacio que el español según el contenido.

### Justificación y partición

La justificación en árabe no funciona como en español: no se suelen partir palabras con guiones, y la línea se puede ajustar con el espacio entre palabras o alargando ciertas uniones (**kashida**), según las convenciones y las capacidades de la fuente y del programa. Un programa preparado para LTR puede estirar el texto de forma que moleste. Revisa líneas justificadas con alguien que lea la lengua.

### Números, fechas, porcentajes y monedas

Los datos numéricos concentran los problemas porque mezclan caracteres de distinto comportamiento. Un porcentaje, un precio con símbolo de moneda, un rango como «10–18», una temperatura con su signo o una dirección con número y letra pueden mostrarse de formas inesperadas si no se piensa en la dirección. Dos preguntas ordenan las decisiones. La primera es editorial: ¿qué formato esperan los lectores de este país?, ¿qué cifras usan, dónde va el símbolo de moneda, cómo se escriben las fechas y qué calendario aparece? La segunda es técnica: ¿se muestra así en el archivo exportado?

Las fechas merecen especial cuidado. En varios países de habla árabe conviven el calendario gregoriano y el islámico en ciertos contextos; en el ámbito hebreo aparece también el calendario hebreo. No conviertas fechas por tu cuenta: es una decisión del encargo y del especialista. Cuando un dato sea importante, como una cita o un plazo, pide que lo compruebe la persona revisora en la página ya compuesta.

Los rangos tienen una trampa añadida. «10–18» puede leerse en una línea RTL como si empezara por el dieciocho si se fragmenta. Aislar el rango completo como fragmento LTR, o redactar «de las 10 a las 18» en la lengua de destino, son salidas distintas; la primera es técnica, la segunda, de redacción, y ambas deben aprobarse.

### Listas, tablas y gráficos

En una tabla RTL, la primera columna está a la derecha. Si el programa no refleja la tabla y solo alinea el texto a la derecha, el orden de las columnas queda como en el original y el lector lee primero lo último. Comprueba siempre la tabla completa, no una celda. Los gráficos con ejes plantean otra pregunta: ¿el eje horizontal representa tiempo que avanza en el sentido de lectura? En muchos contextos RTL el tiempo se dibuja de derecha a izquierda; en otros se conserva el sentido habitual de los gráficos científicos. No hay regla universal, así que decide con la revisora y aplica el mismo criterio en todo el libro.

Las listas numeradas colocan el número a la derecha del texto, con el punto o paréntesis en la posición que corresponda. Los pasos de una instrucción, si van acompañados de ilustraciones, deben ordenar las imágenes en el mismo sentido que se leen los pasos. Una secuencia de cuatro dibujos colocada de izquierda a derecha en una página RTL invita a seguirlos al revés, y en una instrucción eso puede causar un error.

### Fuentes para árabe y hebreo

Elige fuentes diseñadas para la escritura, no una latina que incluya unas pocas letras como añadido. Comprueba la calidad de las uniones y de las formas finales, el posicionamiento de las vocales y otros signos, y la legibilidad en cuerpo pequeño. Las escrituras árabes tienen estilos caligráficos diversos; un estilo decorativo puede ser adecuado en un título y muy cansado en un texto largo. La preferencia de estilo varía entre regiones y públicos, así que no la decidas solo por estética.

Revisa la licencia igual que con cualquier fuente, en particular la incrustación en PDF y EPUB. Y verifica que la fuente elegida cubre las letras que usa la lengua concreta: el persa y el urdu añaden letras que el árabe no tiene, y una fuente que sirve para uno puede fallar con otro.

### Orden alfabético e índices

El índice de una obra en árabe o hebreo se ordena según el alfabeto de la lengua, no según el latino. Las reglas sobre artículos y prefijos, como el artículo árabe, varían según la convención; no las improvises. Si el libro incluye un índice de nombres propios en ambas lenguas, decide si habrá dos índices o uno con equivalencias, y quién fija la transliteración, asunto que verás en Idiomas con alfabetos no latinos. Los números de página del índice dependen de la maqueta RTL y deben rehacerse al final.

### Probar por etapas

No dejes la prueba para el final. Antes de traducir todo el libro, haz una muestra con un capítulo que contenga los casos difíciles: diálogos, listas, una tabla, cifras, nombres latinos, una cita en otra lengua y una imagen con texto. Con esa muestra eliges programa, fuente y criterios, y los dejas por escrito. Luego, con el texto completo, revisa primero la estructura (dirección base, márgenes, paginación), después los fragmentos mezclados y al final los detalles de forma. Cada vez que se exporte de nuevo, repite la batería: un cambio en la versión del programa o en el formato puede alterar lo que antes estaba bien.

### La cubierta y el lomo

La cubierta de un libro RTL no es una cubierta LTR con el título traducido. Si el libro se abre desde el otro lado, la portada está donde un libro en español tendría la contracubierta, y el orden en que se ven los elementos en la pantalla de una tienda también puede cambiar. El título del lomo sigue la convención de la lengua para escribirse de arriba abajo o al revés, algo que conviene confirmar con la imprenta y con la persona revisora en lugar de copiar la costumbre propia. Pide a la imprenta una prueba física del conjunto de cubierta antes de la tirada: es el único momento en que se ve el libro como objeto, con su pliegue, su lomo y su orden reales.

### Comillas, abreviaturas y otros detalles

Cada lengua tiene sus convenciones para citar, abreviar y marcar énfasis, y no coinciden con las del español. En árabe conviven comillas angulares y otras formas según el país y la editorial; en hebreo se usan signos específicos, el geresh y el gershayim, para abreviaturas y siglas, que no son lo mismo que la comilla simple o doble latina, aunque se parezcan. Sustituirlos por el apóstrofo común es un error que un lector nativo ve de inmediato.

El énfasis también cambia. La cursiva no forma parte natural de la tradición árabe ni de la hebrea, y aplicar una inclinación artificial a letras que no la tienen produce resultados extraños. Lo habitual es usar peso, color, tamaño u otros recursos según la convención editorial. Lo mismo ocurre con las mayúsculas, que estas escrituras no tienen: un título en mayúsculas del original necesita otro modo de jerarquizar, y debe decidirse en la hoja de estilo, no improvisarse en cada página.

Los espacios alrededor de la puntuación siguen reglas propias. Comprueba en las pruebas que no queden signos sueltos al comienzo de una línea y que las abreviaturas no se partan.

### Libros electrónicos y ajustes del lector

En un libro digital, el lector puede cambiar tamaño de letra, márgenes, fuente e incluso, en algunos dispositivos, la alineación. Eso significa que la composición debe resistir cambios: no uses saltos de línea forzados para alinear fragmentos, no simules columnas con espacios y no dependas de que una línea quede en un ancho concreto. Declara la dirección en el marcado y deja que el motor reordene.

Algunas aplicaciones de lectura gestionan mejor que otras el texto bidireccional y la paginación RTL. La compatibilidad cambia con las versiones, así que anota qué probaste, en qué aplicación y en qué fecha, y no prometas un comportamiento que no hayas visto.

### Cómo pedir la revisión y qué hacer con la respuesta

Una revisión útil empieza con un archivo compuesto y exportado, no con un documento de texto. Explica qué quieres comprobar: forma de las letras, saltos de línea, puntuación, cifras, orden de elementos y lectura de fragmentos en otra lengua. Pide que señale el problema sobre la página y, si puede, que describa el efecto, por ejemplo «aquí se lee como si el horario terminara antes de empezar». Con esa descripción puedes buscar la causa.

Cuando lleguen las observaciones, separa las que son de composición, que corriges tú, de las que son de texto, que vuelven a la traductora, y de las que son de estilo o convención, que decide la editorial. Vuelve a exportar y pide verificación de lo corregido: un ajuste de dirección puede mover otra cosa que ya estaba bien.

### Herramientas y sus límites

No todos los programas de maquetación admiten escrituras RTL; algunos necesitan una configuración o una edición regional concreta. Comprueba la documentación vigente antes de comprometer el proyecto y haz una prueba con texto real. Prueba también la exportación a PDF y EPUB y la búsqueda dentro del archivo final.

### La revisión nativa

La maqueta correcta en sentido técnico puede tener errores de forma que solo verá quien lee: letras que no unen como deberían, marcas mal puestas, un número con formato inusual, saltos de línea torpes, una convención editorial de otra región. La revisión debe hacerse sobre las pruebas maquetadas y exportadas, con preguntas concretas. Anota quién revisó, qué dijo y qué se corrigió.

## Ejemplo guiado

### Caso 1: una página bilingüe del museo

Texto español inventado: «Horario: de 10 a 18 h. Reservas: (+34) 900 000 000. Sala «Ríos».»

La traducción al árabe la entrega una profesional; aquí solo trabajamos la composición y no reproducimos el texto árabe. Representamos la frase árabe por partes entre corchetes: [etiqueta árabe de horario] 10–18; [etiqueta de reservas] (+34) 900 000 000; [etiqueta de sala] «Ríos».

**Paso 1, síntomas.** En la primera versión, el teléfono muestra los grupos en otro orden, el paréntesis inicial queda al final y el punto final salta a la derecha.

**Paso 2, causas.** El párrafo árabe tenía dirección base LTR y el número, con signos neutros, se dividió en tramos.

**Paso 3, correcciones.** Se declara el párrafo como RTL con idioma «ar». El número de teléfono se envuelve como fragmento LTR aislado. El nombre «Ríos», en español, se aísla también con su propio idioma.

```html
<p lang="ar" dir="rtl">
  [etiqueta árabe] <bdi dir="ltr">(+34) 900 000 000</bdi> —
  <span lang="es" dir="ltr">Ríos</span>
</p>
```

El código es un esquema con marcadores: en tu maqueta sustituye los corchetes por el texto aprobado. **Paso 4, verificación.** Se exporta, se abre en dos lectores y se envía a la traductora. Ella señala que las cifras del horario, en su país de destino, suelen ir en la forma árabe-índica; el museo decide mantener las europeas para coincidir con la señalética, y lo registra.

**Antes y después.** Antes, un teléfono inservible. Después, número intacto, paréntesis en su sitio y una decisión de cifras documentada.

### Caso 2: la encuadernación

El folleto ficticio se imprime grapado. El equipo coloca la portada árabe donde estaría la portada española. Al hojear, el lector árabe encuentra las páginas en orden inverso. Solución: decidir si es una pieza con dos portadas, una por lengua, cada una con su dirección, y pedir a la imprenta una maqueta física para comprobar antes de tirar. Una maqueta plegada con números de página escritos a mano cuesta minutos y evita el desastre.

### Caso 3: una tabla de horarios

El mismo folleto ficticio incluye una tabla con tres columnas: día, horario y sala. En la primera maqueta, la versión árabe conserva el orden de columnas del español y solo alinea el texto a la derecha. Una persona que lea de derecha a izquierda encuentra primero la sala, luego el horario y al final el día, y la tabla parece invertida.

La corrección es declarar la dirección de la tabla completa, no solo de cada celda. En HTML, poner dir en el elemento de la tabla hace que las columnas se ordenen desde la derecha. Después se revisa cada celda con horarios como «10–18», aislando el rango como fragmento LTR si se fragmenta. Por último, se comprueba en el PDF exportado, porque algunas conversiones pierden la dirección de la tabla aunque el texto quede bien. La revisora confirma el orden y señala que prefiere los nombres de los días sin abreviar. Se registra la decisión en la hoja de localización.

## Práctica

### Taller: maqueta bilingüe

**Materiales.** Un editor de texto o un archivo HTML, un navegador o un programa de maquetación que admita RTL, y un fragmento en árabe o hebreo obtenido de una fuente fiable o proporcionado por alguien que la lea. No escribas la lengua por tu cuenta ni uses traducción automática sin revisión declarada.

**Tiempo.** Unas tres horas.

1. **Plan (20 min).** Decide disposición: columnas, enfrentado o alterno; lengua principal; lado del lomo.
2. **Texto (20 min).** Reúne párrafos, un número de teléfono, una fecha, un precio, un nombre latino y una lista.
3. **Composición (50 min).** Declara idioma y dirección; aísla los fragmentos contrarios.
4. **Batería (30 min).** Prueba punto final, paréntesis, comillas, cifras, porcentaje y una dirección web.
5. **Imágenes (20 min).** Clasifica cada una: refleja orden de lectura o refleja el mundo.
6. **Exportación (20 min).** PDF y, si puedes, EPUB; copia un párrafo y compara.
7. **Revisión (20 min).** Prepara preguntas para una persona competente y registra su respuesta si la obtienes.

**Entregables.** `maqueta-rtl.md` con el plan, el código o capturas, la tabla de pruebas y lo que queda sin verificar.

## Ejercicios

### 1. Lógico o visual

Explica con un ejemplo qué se guarda y qué se ve en una línea con un nombre latino dentro de una frase hebrea.

**Criterio de aceptación:** distingues orden de archivo y de pantalla. **Pista:** el nombre latino se lee de izquierda a derecha dentro de la línea.

### 2. Predice el fallo

Un párrafo árabe con dirección base LTR termina en un punto. ¿Dónde aparecerá probablemente?

**Criterio:** propones la causa y la corrección. **Solución comentada:** el punto es neutro; la solución es declarar RTL en el párrafo, no mover el punto.

### 3. Refleja o no

Clasifica: flecha «siguiente», foto de una calle, reloj, mapa, icono de libro abierto.

**Criterio:** cada uno con razón. **Pista:** orden de lectura frente a mundo.

### 4. Aislamiento

Aísla con marcado un nombre de usuario de dirección desconocida dentro de una frase.

**Criterio:** usas un elemento que no altere a sus vecinos. **Pista:** bdi.

### 5. Maqueta física

Dobla hojas y numera para simular una pieza RTL y compara con una LTR.

**Criterio:** dibujas dónde queda el lomo y la primera página. **Pista:** hazlo con una portada escrita a mano.

### 6. Preguntas a la revisora

Redacta cinco preguntas concretas para quien revise.

**Criterio:** cada una se responde mirando la prueba. **Pista:** cifras, marcas, saltos, signos y convenciones.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Letras árabes sueltas y al revés | El programa no admite la escritura | Cambiar de herramienta o configurar RTL |
| Signos en el lado equivocado | Dirección base errónea | Declarar dir en el párrafo |
| Teléfono o fecha reordenados | Neutros divididos en tramos | Aislar el fragmento |
| Paréntesis «al revés» | Sustituidos a mano | Usar el signo lógico y la dirección correcta |
| Libro que se abre al revés | No se reflejó la paginación | Declarar avance RTL y probar maqueta física |
| Imagen espejada con texto | Reflejo automático | Clasificar imágenes antes de reflejar |

El sexto aparece cuando se aplica una opción de reflejo a todo el documento de una vez. Voltear en bloque ahorra minutos y deja textos ilegibles dentro de las imágenes, así que conviene revisar cada ilustración antes de aceptarlo.

El primero revela que no se probó antes de elegir herramienta, y suele descubrirse cuando ya hay calendario comprometido. El cuarto es insidioso: parece arreglado en el equipo de quien maqueta y falla en el del lector.

## Autoevaluación

Contesta imaginando que no lees la lengua: qué comportamiento observarías en la pantalla, qué probarías para aislar la causa y a quién preguntarías lo que no puedes juzgar. Esa distinción entre lo comprobable por ti y lo que necesita a otra persona es el centro de la clase.

**1. ¿Qué es el orden lógico?**

<details><summary>Respuesta</summary>

El orden en que se guardan los caracteres, igual al de lectura, independiente de cómo se muestran en la línea.

</details>

**2. ¿Por qué un número puede quedar mal en una frase árabe?**

<details><summary>Respuesta</summary>

Las cifras son débiles y los signos neutros se ordenan según el contexto; sin aislamiento, un número con signos puede fragmentarse.

</details>

**3. ¿Qué preferir: marcado o controles?**

<details><summary>Respuesta</summary>

Marcado donde exista, sobre todo para bloques; controles solo donde no haya marcado, y preferiblemente los de aislamiento.

</details>

**4. ¿Qué no se refleja?**

<details><summary>Respuesta</summary>

Fotografías, mapas, logotipos, relojes, notaciones y todo lo que representa el mundo y no el orden de lectura.

</details>

**5. ¿Dónde queda el lomo de un libro RTL?**

<details><summary>Respuesta</summary>

A la derecha; se abre de izquierda a derecha respecto de la costumbre LTR.

</details>

**6. ¿Por qué no invertir caracteres a mano?**

<details><summary>Respuesta</summary>

Corrompe el archivo: rompe búsqueda, copia, accesibilidad y corrección.

</details>

**7. ¿Qué no puedes garantizar sin revisión nativa?**

<details><summary>Respuesta</summary>

La corrección de la lengua, las formas y las convenciones; la maqueta solo comprueba comportamiento técnico.

</details>

**8. ¿Cómo se declara la dirección en HTML?**

<details><summary>Respuesta</summary>

Con el atributo dir, acompañado del atributo de idioma.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| RTL | right-to-left | Escritura de derecha a izquierda. |
| Bidireccional | bidirectional (bidi) | Texto con tramos de ambas direcciones. |
| Orden lógico | logical order | Orden de almacenamiento y lectura. |
| Dirección base | base direction | Dirección general de un párrafo o bloque. |
| Aislamiento | isolation | Separación de un fragmento para que no afecte a sus vecinos. |
| Carácter neutro | neutral character | Sin dirección propia; la toma del contexto. |
| Cifras árabe-índicas | Arabic-Indic digits | Formas de dígitos usadas en muchos países árabes. |
| Kashida | kashida | Alargamiento de una unión para justificar en árabe. |
| Avance de página | page progression | Sentido en que se pasan las páginas. |

## Evidencia y criterio de aceptación

La evidencia es una maqueta de una página bilingüe con texto RTL y LTR, con revisión de dirección y puntuación.

Lista de verificación:

- Idioma y dirección declarados en cada bloque.
- Fragmentos contrarios aislados.
- Batería de signos, cifras, teléfono, fecha y paréntesis probada.
- Disposición y paginación justificadas.
- Imágenes clasificadas antes de reflejar.
- Se declara qué revisó una persona competente y qué no.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Dirección | Invertido o improvisado | Marcado correcto | Probado en varios destinos |
| Maqueta | Solo cambia el texto | Márgenes, listas y lomo | Maqueta física y pruebas de imagen |
| Revisión | No se declara | Preguntas preparadas | Revisión nativa registrada |

## Límites

La clase no enseña árabe ni hebreo ni sus normas ortotipográficas completas, ni el detalle del algoritmo bidireccional. Los comportamientos de programas y lectores cambian con las versiones; comprueba la documentación vigente. **No sustituye la revisión de una persona nativa.**

Las convenciones de cifras, puntuación y justificación varían entre países y editoriales. Sobre inteligencia artificial: no aceptes texto árabe o hebreo generado sin revisión, porque puede parecer correcto y no serlo, y declara su uso. Sobre derechos: las imágenes que se reflejen o modifiquen requieren permiso. Sobre accesibilidad: declarar idioma y dirección es lo que permite a los lectores de pantalla pronunciar bien. Sobre ética: trata estas lenguas con el mismo cuidado que la tuya.

### ¿Si solo hay una cita en árabe, necesito todo esto?

Necesitas idioma, dirección y aislamiento del fragmento, además de una fuente con cobertura y una revisión de la cita.

### ¿Debo traducir el folleto entero antes de probar la maqueta?

No. Basta una muestra con los casos difíciles: un párrafo mezclado, un número de teléfono, una lista, una tabla y una imagen. Con ella se eligen herramienta, fuente y disposición, y se descubren los problemas cuando cambiar todavía es barato. Pide a la traductora esa muestra primero y acuerda que se le paga o se incluye en el encargo, para no convertirla en trabajo gratuito.

### ¿Quién decide si las cifras van en forma árabe-índica?

La editorial, con el consejo de la persona competente y considerando el público. No es una decisión que deba tomar el programa de maquetación por defecto ni quien no conoce la costumbre del país de destino. Anótala en la hoja de estilo para que se aplique igual en todo el libro y en la próxima reimpresión.

### ¿Por qué el archivo se ve bien en mi programa y mal en el lector?

Cada programa aplica el algoritmo y la fuente a su manera. Prueba en destino.

## Fuentes

- Consorcio Unicode, *Unicode Standard Annex #9, Unicode Bidirectional Algorithm* (versión 18.0.0, revisión 52). Qué respalda: el orden visual y la preferencia por aislamientos. https://www.unicode.org/reports/tr9/ (oficial, consultada el 2026-12-26).
- W3C, *Arabic and Persian Layout Requirements* (alreq), nota de grupo en borrador de 2 de octubre de 2025. Qué respalda: requisitos de composición en escritura árabe. https://www.w3.org/TR/alreq/ (oficial, consultada el 2026-12-26).
- W3C, «How to use Unicode controls for bidi text», artículo de internacionalización. Qué respalda: preferir marcado y aislamientos. https://www.w3.org/International/questions/qa-bidi-controls (oficial, consultada el 2026-12-26).
- Consorcio Unicode, *The Unicode Standard*, versión 18.0. Qué respalda: la codificación de los caracteres de estas escrituras (sugerida, no consultada en esta versión).
- W3C, especificación EPUB vigente. Qué respalda: la declaración del avance de página (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Se apoya en Tipografía multilingüe y codificación Unicode y en Localización de libros: más allá de traducir. Las convenciones de otras escrituras siguen en Escrituras CJK y en Idiomas con alfabetos no latinos. La accesibilidad de estos archivos se relaciona con Digital publishing, EPUB y accesibilidad.

El siguiente paso es Escrituras CJK. Allí la dificultad no es la dirección habitual sino el número de caracteres, los saltos de línea sin espacios y la posibilidad de escribir en vertical.

---

<div align="center">

**[← Clase 31.09](../../31/09/README.md) · [📘 Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 31.11 →](../../31/11/README.md)**

[⏮ Bloque 30](../../../partes/30-bibliotecologia-catalogacion-y-preservacion.md) · [Bloque 32 ⏭](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
