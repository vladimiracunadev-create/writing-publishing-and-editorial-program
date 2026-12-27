<div align="center">

# 📗 Clase 24.18 — Illustrator, Inkscape y vectores

**Bloque 24 · Software y producción editorial · clase 18 de 29**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 24.17](../../24/17/README.md) · [📘 Bloque 24](../../../partes/24-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.19 →](../../24/19/README.md)**

[⏮ Bloque 23](../../../partes/23-autopublicacion-y-plataformas-online.md) · [Bloque 25 ⏭](../../../partes/25-tipografia-diseno-y-produccion-fisica.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Jefe/a de proyectos editoriales](../../../roles/jefe-proyectos-editoriales.md) · [Diseñador/a editorial y maquetador/a](../../../roles/disenador-editorial-maquetador.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Director/a de audiolibro y productor/a de audio](../../../roles/director-produccion-audio.md)

## Antes de empezar

En la clase sobre tratamiento de imagen trabajaste con rejillas de píxeles y viste su límite: el detalle está fijado y ampliar no lo crea. También preparaste un plano escaneado y quedó planteado que redibujarlo limpio pediría otra técnica. Esta clase es esa técnica: el **dibujo vectorial**.

El caso conductor es ficticio. Andrés Villar escribe un manual breve sobre cómo organizar un huerto comunitario. Necesita cuatro elementos gráficos: un diagrama del ciclo de rotación de cultivos, un mapa esquemático de las parcelas, un logotipo sencillo para la asociación y un dibujo lineal de un bancal elevado con sus medidas. Ha hecho el diagrama con formas en un procesador, lo ha pegado como imagen y en la prueba impresa las letras salen borrosas.

Vas a producir un diagrama vectorial exportado a PDF para la versión impresa y a SVG para el libro digital, con las fuentes convertidas en trazados o incrustadas y una decisión explicada sobre cuál de las dos cosas hiciste. Las herramientas de referencia son Illustrator, comercial, e Inkscape, de código abierto. Sus funciones y condiciones cambian y no se consultaron para esta versión; revísalas en la documentación oficial y anota la fecha.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar qué guarda un archivo vectorial y por qué se amplía sin perder definición.
2. Dibujar con formas básicas y trazados de curvas controlando nodos y manejadores.
3. Construir un diagrama legible al tamaño final y sin depender del color.
4. Decidir entre texto vivo, texto convertido a trazados y fuente incrustada.
5. Exportar a PDF y a SVG y comprobar cada salida fuera del programa.
6. Escribir la descripción accesible de un gráfico.
7. Reconocer cuándo un gráfico no debe ser vectorial.

## Por qué importa

Los libros que explican algo suelen necesitar mostrarlo: procesos, relaciones, lugares, proporciones. Un diagrama claro ahorra páginas de texto. Un diagrama borroso, con letras de tres tamaños y flechas que se cruzan, hace dudar de todo el libro.

Los vectores resuelven además un problema de producción: el mismo archivo sirve para media página impresa, para un cartel de la asociación y para la pantalla de un lector, sin rehacerlo. Eso solo funciona si está bien construido y si se exporta pensando en cada destino.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Descripción por trazos | Se guardan puntos, curvas y atributos | Escala sin pérdida de definición |
| Nodos y curvas | Puntos de ancla con manejadores | Permiten formas suaves y editables |
| Texto en gráficos | Vivo, trazado o incrustado | Decide apariencia, edición y accesibilidad |
| Formatos PDF y SVG | Cada uno para un entorno | Afecta imprenta y libro digital |
| Legibilidad | Tamaño, contraste y orden | Es lo que hace útil el gráfico |

## La idea, paso a paso

### Qué es un vector

Un dibujo vectorial no guarda puntos de color en una rejilla. Guarda **instrucciones**: aquí empieza una línea, pasa por aquí, curva hacia allá, termina en este punto; su grosor es este y su color es aquel. Para mostrarlo, el programa o la impresora calculan los píxeles que corresponden al tamaño elegido.

Por eso al ampliar no aparecen cuadros: el cálculo se rehace para el nuevo tamaño. Un círculo sigue siendo un círculo.

![Comparación entre una imagen de píxeles y un dibujo vectorial al ampliarlos, con lo que cada uno conserva y lo que pierde](../../../assets/diagramas/clases/24-18-1.svg)

La comparación explica la diferencia de raíz. No implica que el vector sea mejor para todo: una fotografía tiene millones de variaciones que no se describen bien con trazos, y convertirla en vector produce un resultado distinto, parecido a un cartel. Tampoco significa que un archivo llamado vectorial lo sea entero; puede contener una imagen de píxeles dentro, y esa parte se comporta como tal.

Para comprobarlo, amplía mucho en un visor. Si los bordes siguen nítidos, hay vectores; si se convierten en escalones, hay píxeles.

### Formas, trazados, nodos

Los programas ofrecen **formas básicas**: rectángulos, elipses, polígonos, líneas. Con ellas se construye buena parte de un diagrama.

Para lo demás está el **trazado**, una línea definida por **nodos**, o puntos de ancla. Entre dos nodos el segmento puede ser recto o curvo. Las curvas se controlan con **manejadores**, unas palancas que salen del nodo y marcan en qué dirección y con cuánta fuerza sale la curva. Se llaman **curvas de Bézier**.

Dos reglas prácticas evitan el aspecto tembloroso de los primeros dibujos. Usa **los menos nodos posibles**: una curva suave con dos nodos bien puestos es mejor que una con diez. Y coloca los nodos en los extremos de las curvas, donde cambian de dirección, no en medio de una panza.

Cada trazado tiene un **relleno**, el color de su interior, y un **contorno**, la línea. El contorno tiene grosor, forma de los extremos y de las esquinas, y puede ser discontinuo. El grosor es una fuente de problemas cuando se escala: hay que decidir si al reducir el dibujo los contornos se reducen con él o conservan su grosor. Comprueba esa opción en tu programa.

Las imprentas suelen indicar un **grosor mínimo de línea** que pueden reproducir con seguridad. Una línea muy fina puede verse en pantalla, porque el monitor siempre dibuja al menos un píxel, y desaparecer en papel. Pregunta el valor y no uses contornos de grosor cero o «el más fino posible».

Las operaciones **booleanas** combinan formas: unir, restar, intersecar. Con un círculo y un rectángulo restado se hace una puerta de arco. Son más precisas que dibujar a mano la forma final.

### Alinear, distribuir y agrupar

Un diagrama se ve profesional cuando las cosas que deben estar alineadas lo están. Usa las órdenes de **alinear** y **distribuir**, las guías y el ajuste a la rejilla. El ojo detecta diferencias pequeñas aunque no sepa nombrarlas.

**Agrupa** lo que va junto, como una caja y su texto, y usa **capas** para separar, por ejemplo, el fondo, las formas, las flechas y los rótulos. Nombrar capas parece burocracia hasta que hay que traducir los rótulos a otro idioma y basta con sustituir una capa.

### Un diagrama empieza por una frase

Antes de dibujar, escribe en una frase qué debe entender el lector. Para Andrés: «Cada parcela recibe una familia de cultivos distinta cada temporada y el ciclo vuelve a empezar al cuarto periodo». Esa frase decide la forma: hay un ciclo, hay cuatro momentos, hay un orden.

Si no puedes escribir la frase, el problema no se arregla con diseño.

![Seis pasos en secuencia para hacer un diagrama vectorial: decidir qué muestra, bocetar, construir, rotular, probar al tamaño final y exportar en dos formatos](../../../assets/diagramas/clases/24-18-2.svg)

El recorrido pone el boceto antes de las herramientas y la prueba antes de la exportación final. La prueba reducida y en gris es la que más correcciones provoca. El esquema supone un diagrama de autor; si el gráfico representa datos, hay además que verificar los datos y la escala, algo que la figura no muestra.

### Legibilidad: tamaño, contraste y color

Un rótulo legible a tamaño de pantalla completa puede ser microscópico a media página. **Diseña al tamaño final**: crea el lienzo con las medidas que tendrá en el libro y escribe el texto con el cuerpo que se imprimirá. Si luego reduces el gráfico al 60 %, un texto de diez puntos queda en seis.

El **contraste** entre texto y fondo debe ser claro. Y el color nunca puede ser la única señal: en un libro en una tinta, en un lector de tinta electrónica o para una persona que no distingue ciertos colores, «las parcelas verdes» y «las rojas» pueden ser iguales. Añade una diferencia de forma, de trama, de grosor o, mejor, un rótulo.

Prueba el gráfico en gris: imprímelo o conviértelo y mira si aún se entiende.

El **orden de lectura** visual también cuenta. En una lengua que se lee de izquierda a derecha, se espera que un proceso avance así o de arriba abajo. Un ciclo se dibuja en el sentido de las agujas del reloj por costumbre; si lo haces al revés, ten un motivo. Y numera los pasos cuando el orden importe.

Las **flechas** deben significar siempre lo mismo. Si unas indican secuencia y otras causa, dibújalas distintas y explícalo, o separa en dos diagramas.

### Mapas esquemáticos

Un mapa de parcelas no necesita la precisión de un plano técnico, pero sí coherencia. Decide primero qué pregunta responde. «¿Dónde está mi parcela y por dónde llego al agua?» pide parcelas numeradas, el grifo, las entradas y los caminos. No pide cada árbol.

**Esquematizar es elegir qué omitir.** Di al lector lo que has hecho: una línea como «croquis no a escala» evita que alguien mida sobre él. Si el mapa sí está a escala, incluye una barra de escala gráfica, que sigue siendo cierta cuando el dibujo se amplía o reduce, mientras que un texto como «1:100» deja de serlo en cuanto cambia el tamaño de la página o de la pantalla.

Incluye la orientación si ayuda a ubicarse, con una señal del norte o, a veces mejor para el lector local, el nombre de la calle que queda a cada lado. Los símbolos se explican en una **leyenda** próxima, y cada símbolo se usa para una sola cosa. Si puedes rotular directamente sobre el objeto, hazlo: ir y venir a la leyenda cansa.

Si partes de un mapa publicado o de una imagen de un servicio de mapas, revisa sus condiciones de uso antes de calcar. Que se vea en una pantalla no autoriza a reproducirlo. Y piensa en la privacidad: un mapa que indica quién cultiva cada parcela junto a la dirección exacta del huerto quizá diga más de lo que las personas quieren.

### Un logotipo sencillo

El logotipo es el caso donde el vector es casi obligatorio, porque se usará en una lomera, en un cartel y en una camiseta. La prueba decisiva es doble: que se reconozca muy pequeño y que funcione en una sola tinta.

Construye con pocas formas. Evita líneas finas y detalles que se cierren al reducir. Prepara al menos una versión en negro y otra en blanco sobre fondo oscuro. Define un área libre alrededor para que no se pegue a otros elementos, y anota la fuente si incluye texto. Para el logotipo sí suele convenir entregar una copia con el texto trazado, porque lo usarán personas sin tu fuente.

No tomes un icono de una biblioteca gráfica sin leer su licencia; muchas permiten usarlo en un documento y no como marca. Y antes de darlo por propio, comprueba que no se parece demasiado a una marca conocida. Para registrarlo o protegerlo hace falta asesoramiento según la ley aplicable.

### Un dibujo técnico sencillo con medidas

El bancal elevado es un dibujo de línea que además informa de medidas. Aquí la consistencia es la regla. Elige una vista, por ejemplo alzado frontal o una perspectiva simple, y no mezcles. Dibuja con las proporciones reales, usando las coordenadas del programa: si el bancal mide 120 por 80 centímetros, dibuja en proporción 120 a 80.

Las **cotas** son las líneas que indican una medida, con marcas en sus extremos y el número. Se colocan fuera del objeto, sin cruzar otras, todas con la misma unidad y con el mismo estilo. Pon la unidad una vez o en cada cota, pero sin ambigüedad. Un lector que va a comprar madera confiará en esos números, así que verifícalos contra el objeto o el plano original y pide a otra persona que los lea. Un error de cota no se ve como un error de diseño: parece un dato.

Usa dos grosores, uno para los bordes visibles y otro más fino para cotas y líneas auxiliares, ambos por encima del mínimo que imprima tu máquina.

### El texto dentro de un vector

Aquí hay una decisión con consecuencias.

![Comparación de tres formas de tratar el texto de un gráfico vectorial: como texto vivo, convertido a trazados o con la fuente incrustada](../../../assets/diagramas/clases/24-18-3.svg)

Con **texto vivo**, puedes corregir una errata o traducir en un minuto. Si el archivo se abre donde falta la fuente, se sustituye y las medidas cambian: un rótulo se sale de su caja. **Convertir a trazados**, también llamado convertir a contornos o a curvas, transforma cada letra en una forma. Se ve igual en todas partes, pero deja de ser texto: no se busca, no lo lee un lector de pantalla, no se corrige sin rehacer y a cuerpos pequeños puede verse algo más grueso en pantalla. **Incrustar la fuente** conserva el texto y su aspecto, siempre que el formato lo permita y la licencia lo autorice.

La figura no dicta una respuesta. La práctica que protege es esta: **conserva siempre el archivo maestro con texto vivo** y convierte, si hace falta, solo una copia de salida. Si conviertes en el maestro y guardas, has perdido la posibilidad de corregir.

Para PDF de imprenta lo habitual es incrustar. Algunas imprentas o casos, como un logotipo que circulará por muchas manos, aconsejan trazados. Para SVG dentro de un EPUB, el soporte de fuentes varía según el lector; prueba las dos opciones. Si conviertes a trazados en SVG, compensa la pérdida de texto con descripción accesible.

### Jerarquía dentro del gráfico

No todo en un diagrama pesa igual. El lector mira primero lo más grande, lo más oscuro o lo más aislado. Si eso no coincide con lo importante, el gráfico guía mal. Decide tres niveles como máximo: lo principal, lo secundario y lo auxiliar.

En el ciclo de cultivos lo principal son las cuatro familias y el sentido del giro. Lo secundario, el número de temporada. Lo auxiliar, una nota sobre el descanso del suelo. A cada nivel le corresponde un tratamiento constante: contorno más grueso y letra algo mayor para lo principal; contorno fino y letra normal para lo secundario; letra menor, sin caja, para lo auxiliar, siempre que siga siendo legible.

El espacio en blanco también ordena. Las cosas cercanas se leen como relacionadas y las separadas como independientes. Si el número de una temporada queda a la misma distancia de dos cajas, nadie sabe a cuál pertenece. Acércalo claramente a la suya. Muchos problemas que se intentan resolver con líneas, recuadros o colores se resuelven moviendo las cosas.

Una prueba rápida: entorna los ojos o reduce la vista hasta que no puedas leer. Las manchas que sigan destacando son lo que el lector verá primero. Si destaca una flecha decorativa o el borde de un fondo, quítale peso.

### Color en vectores

Define los colores como muestras con nombre y aplícalas, para cambiarlos en un solo lugar. Para imprenta a color, acuerda si trabajas en valores de cuatricromía o si entregas en color de pantalla y convierten ellos. Las **tintas planas** son tintas premezcladas, con referencias de catálogo, útiles para logotipos con color exacto; encarecen y complican, así que úsalas solo con acuerdo.

En interior a una tinta, los porcentajes de gris muy bajos pueden desaparecer y los muy altos empastarse junto a texto negro. Usa pocos grises y bien separados.

Las **transparencias** y efectos como sombras pueden comportarse de forma distinta según la norma de PDF elegida. Un diagrama de libro casi nunca los necesita.

Cuidado con la **sobreimpresión**, un atributo que hace que una tinta se imprima encima de otra sin reservar el fondo. Aplicada a un elemento blanco, lo hace desaparecer al imprimir. Revisa la vista de sobreimpresión si tu programa o tu visor la ofrece.

### Formatos: el maestro, PDF y SVG

El **maestro** se guarda en el formato del programa: AI en Illustrator; SVG con datos propios en Inkscape, que puede exportar además un SVG más limpio. Los intercambios entre programas vectoriales conservan las formas en general y pueden perder efectos, capas o texto; comprueba.

**PDF** conserva vectores y fuentes incrustadas y es el formato habitual para colocar en la maqueta impresa. Ajusta el tamaño de página al dibujo, para que no arrastre márgenes invisibles.

**SVG** es un formato de texto basado en XML, definido por el W3C, que los navegadores y muchos lectores de EPUB interpretan. EPUB 3 lo admite como tipo de contenido básico. Al ser texto, puede abrirse con un editor. Un SVG sencillo se parece a esto:

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 100">
  <title>Dos parcelas</title>
  <rect x="10" y="20" width="80" height="60" fill="none" stroke="black"/>
  <rect x="110" y="20" width="80" height="60" fill="none" stroke="black"/>
</svg>
```

El atributo `viewBox` define el sistema de coordenadas y permite que el dibujo se adapte al ancho disponible. Si en lugar de eso el archivo fija solo un ancho y un alto en píxeles, puede salirse de la pantalla de un teléfono. Revisa que exista.

Los SVG exportados pueden traer datos internos del editor, rutas de archivos vinculados o imágenes incrustadas. Usa la opción de exportación simple u optimizada si la hay, y abre el resultado. Si el dibujo enlaza una imagen externa, en el libro faltará.

### Accesibilidad del gráfico

Quien no ve el diagrama necesita la información que transmite, no una lista de sus formas. Escribe el texto alternativo desde la frase inicial y añade los elementos necesarios. Para el de Andrés: «Ciclo de cuatro temporadas: leguminosas, después hortalizas de hoja, después de fruto, después de raíz, y vuelta a leguminosas».

Si el gráfico es complejo, como el mapa de parcelas, el texto alternativo breve se completa con una descripción en el propio libro: una tabla con parcela, cultivo y responsable sirve a todos.

Dentro del SVG puedes incluir `title` y `desc`, pero el soporte varía según cómo se inserte la imagen y según el lector. No dependas solo de eso: el atributo de texto alternativo en la etiqueta de imagen del EPUB sigue siendo importante.

### El gráfico en un lector con modo oscuro

Un dibujo de línea negra con fondo transparente, muy habitual al exportar SVG, puede volverse invisible si el lector pone el fondo negro y no altera la imagen. Las soluciones tienen costes. Añadir un rectángulo de fondo claro al dibujo garantiza la lectura y produce un bloque luminoso en una pantalla oscura. Usar estilos dentro del SVG que respondan a la preferencia de color depende de que el lector los respete, cosa que no puedes suponer. Para un libro, el fondo claro explícito es la opción más predecible. Sea cual sea la tuya, pruébala.

El ancho también cambia. En un teléfono, un diagrama pensado para media página puede quedar en pocos centímetros. Si tiene mucho texto, divídelo en dos diagramas o reorganízalo en vertical para la edición digital. Que el vector escale sin pixelarse no significa que sus letras sigan siendo legibles: la nitidez y el tamaño son cosas distintas.

### Mantener y traducir

Un gráfico de un manual se corrige: cambia una temporada, se añade una parcela, se traduce a otra lengua de la comunidad. Para que eso sea barato, nombra el maestro con claridad, guarda junto a él las salidas y apunta la versión. Deja holgura en las cajas, porque el texto traducido suele ocupar un espacio distinto, a menudo mayor. Ten los rótulos en una capa propia.

Cuando corrijas, vuelve a exportar **ambas** salidas. El error típico es actualizar el PDF del libro impreso y dejar el SVG del digital con el dato antiguo. Una lista con el nombre de cada gráfico, la fecha de la última corrección y las dos exportaciones hechas lo evita.

### Cuándo no usar vectores

Para fotografías, pinturas, acuarelas, texturas y escaneados de documentos cuyo valor está en el aspecto original. El **vectorizado automático** de un dibujo escaneado genera a menudo cientos de nodos irregulares; a veces es útil como punto de partida para un logotipo simple, y casi siempre pide limpieza manual. Calcar encima, con pocos nodos, suele dar mejor resultado. Y vectorizar un dibujo ajeno no te hace autor de él.

## Ejemplo guiado

El caso es inventado.

**Paso 1. La frase.** Andrés escribe la frase del ciclo.

**Paso 2. Boceto.** En papel dibuja cuatro cajas en cuadrado y flechas en el sentido del reloj. Prueba también una línea recta con una flecha de retorno y la descarta porque el retorno parece un paso especial.

**Paso 3. Lienzo.** Crea en Inkscape un documento de 110 por 90 milímetros, el hueco previsto.

**Paso 4. Construcción.** Cuatro rectángulos iguales, alineados y distribuidos. Cuatro flechas con el mismo estilo. Capas: cajas, flechas, rótulos.

**Antes y después.** El diagrama original tenía cuatro colores, textos en tres tamaños, sombras y una flecha que atravesaba una caja. El nuevo tiene un solo tamaño de letra, cajas blancas con contorno, números del 1 al 4 y una trama distinta en la caja de leguminosas, que es la que inicia el ciclo.

**Paso 5. Prueba.** Imprime a tamaño real. El rótulo «hortalizas de hoja» queda apretado. Lo parte en dos líneas en lugar de reducir la letra. En gris se entiende.

**Paso 6. Salidas.** Guarda el maestro con texto vivo. Exporta PDF con la fuente incrustada para la maqueta. Para el EPUB, hace una copia, convierte el texto a trazados tras ver que en un lector la fuente se sustituía y el rótulo se salía, y exporta SVG simple.

**Paso 7. Comprobación.** Amplía el PDF: bordes nítidos; las propiedades muestran la fuente. Abre el SVG en un navegador, reduce la ventana y el dibujo se adapta. En el lector de prueba, escribe el texto alternativo y lo escucha con la lectura en voz alta.

**Decisión registrada.** «PDF: fuente incrustada. SVG: trazados, por sustitución observada en el lector A. La descripción textual cubre la pérdida de texto. Si se traduce, se parte del maestro».

### Segundo caso: el mapa de parcelas

El mismo manual ficticio necesita el mapa. Andrés tiene una foto de una hoja donde alguien dibujó las parcelas a mano, con nombres de pila escritos encima. Coloca la foto en una capa bloqueada, baja su opacidad y traza encima rectángulos para cada parcela, sin seguir los temblores del original: redondea a una disposición regular porque el mapa es esquemático, y lo declara.

Sustituye los nombres por números del 1 al 12 y pone la correspondencia en una tabla del libro, solo con las personas que aceptaron aparecer. Marca el grifo con un círculo y la palabra «agua» al lado, sin depender del color azul. Añade las dos entradas con el nombre de la calle.

Antes, el mapa decía «Marta, zona verde». Después, dice «parcela 7», y la tabla dice qué se cultiva en ella esta temporada. La versión nueva se puede actualizar cada temporada cambiando solo la tabla, y no expone a nadie que no quiso figurar. Al probarlo, una vecina pregunta dónde está el compostador: faltaba, y lo añade a la capa de elementos comunes.

## Práctica

**Materiales.** Inkscape o Illustrator con licencia legítima, papel para bocetar, un visor de PDF, un navegador y un lector de EPUB. Una fuente cuya licencia permita incrustar.

**Tiempo estimado.** Unas tres horas.

1. **Frase y boceto (20 minutos).** En `diagrama-idea.md`.
2. **Lienzo al tamaño final (10 minutos).**
3. **Formas y alineación (50 minutos).**
4. **Rótulos (20 minutos).**
5. **Prueba reducida y en gris (20 minutos).** Anota cambios.
6. **Exportaciones (30 minutos).** `diagrama.pdf` y `diagrama.svg`, más el maestro.
7. **Comprobación y descripción (30 minutos).** Redacta `diagrama-notas.md` con la decisión sobre fuentes, el texto alternativo y las pruebas.

**Entregables.** Maestro, PDF, SVG y los dos documentos.

## Ejercicios

**1. Vector o no.** Clasifica: logotipo, retrato, mapa de senderos, acuarela, partitura, gráfico de barras.

*Criterio de aceptación:* cada respuesta explica qué se conserva o se pierde.

*Solución comentada:* logotipo, mapa, partitura y gráfico van bien en vectores; retrato y acuarela, en píxeles. Una partitura antigua escaneada puede tener valor como documento y quedarse en píxeles.

**2. Pocos nodos.** Calca una hoja con menos de ocho nodos.

*Criterio de aceptación:* la forma se reconoce y las curvas no tienen quiebros.

*Pista:* pon nodos en la punta, la base y los puntos más anchos.

**3. Sin color.** Convierte a gris un gráfico que use color para distinguir categorías y repáralo.

*Criterio de aceptación:* una persona que no vio el original identifica las categorías.

**4. La fuente que falta.** Abre tu SVG con texto vivo en un equipo o entorno sin la fuente y describe el efecto.

*Criterio de aceptación:* registro de lo ocurrido y decisión justificada.

*Pista:* puedes simularlo cambiando en una copia el nombre de la familia por uno inexistente.

**5. Descripción.** Escribe el texto alternativo y una tabla equivalente para un mapa de seis parcelas.

*Criterio de aceptación:* se puede responder «quién cuida la parcela del norte» sin ver el mapa.

**6. Línea mínima.** Dibuja líneas de cinco grosores e imprímelas.

*Criterio de aceptación:* indicas desde cuál se ven con seguridad en tu impresora y por qué eso no sustituye el dato de la imprenta.

*Solución comentada:* cada máquina reproduce de forma distinta; tu prueba orienta y la especificación manda.

**7. Cotas verificables.** Dibuja un objeto de tu casa a escala con tres medidas y pide a alguien que lo mida y lo compare.

*Criterio de aceptación:* las proporciones coinciden con las medidas rotuladas y las unidades son inequívocas.

*Pista:* dibuja en las coordenadas del programa con una equivalencia sencilla, por ejemplo una unidad por cada centímetro real.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Letras borrosas en el diagrama | Se exportó o pegó como mapa de bits | Exportar a PDF o SVG y verificar ampliando |
| Rótulos ilegibles | Se redujo tras diseñar | Diseñar al tamaño final |
| Texto desbordado en otro equipo | Fuente sustituida | Incrustar o trazar una copia |
| No se puede corregir una errata | Se trazó el maestro | Conservar maestro con texto vivo |
| Líneas que desaparecen al imprimir | Contorno demasiado fino | Usar el grosor mínimo indicado |
| SVG que no se adapta | Sin `viewBox` o tamaño fijo | Revisar la exportación |
| Categorías indistinguibles | Solo se usó color | Añadir forma, trama o rótulo |

El más costoso es trazar el texto en el único archivo. Aparece semanas después, cuando hay que cambiar «primavera» por «otoño» para otra región y toca rehacer cada letra. El segundo es dar por vectorial algo que no lo es: un PDF puede contener una captura de pantalla y conservar la extensión que tranquiliza.

## Autoevaluación

**1. ¿Por qué un vector no se pixela al ampliar?**

<details><summary>Respuesta</summary>

Porque guarda la descripción de las formas y los píxeles se calculan de nuevo para cada tamaño.

</details>

**2. ¿Qué controlan los manejadores de un nodo?**

<details><summary>Respuesta</summary>

La dirección y la amplitud con que la curva entra y sale del nodo.

</details>

**3. ¿Qué pierdes al convertir texto a trazados?**

<details><summary>Respuesta</summary>

La posibilidad de editarlo, buscarlo y que se lea como texto. Se gana estabilidad visual.

</details>

**4. ¿Por qué diseñar al tamaño final?**

<details><summary>Respuesta</summary>

Porque al escalar después cambian el cuerpo de letra y los grosores, y lo legible puede dejar de serlo.

</details>

**5. ¿Para qué sirve `viewBox`?**

<details><summary>Respuesta</summary>

Define las coordenadas del dibujo y permite ajustarlo al espacio disponible conservando proporciones.

</details>

**6. ¿Qué debe decir el texto alternativo de un diagrama?**

<details><summary>Respuesta</summary>

La información que el diagrama transmite en ese punto, con su orden y relaciones, no la descripción de sus formas.

</details>

**7. ¿Cómo compruebas que un archivo es realmente vectorial?**

<details><summary>Respuesta</summary>

Ampliándolo mucho y, si es necesario, abriéndolo en el programa para ver sus objetos.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| gráfico vectorial | vector graphic | Dibujo descrito mediante formas y trazados matemáticos |
| nodo | node, anchor point | Punto que define un trazado |
| curva de Bézier | Bézier curve | Curva controlada por puntos y manejadores |
| contorno | stroke | Línea que recorre una forma |
| relleno | fill | Color o trama del interior |
| convertir a trazados | convert to outlines | Transformar letras en formas |
| tinta plana | spot color | Tinta premezclada de color definido |
| SVG | Scalable Vector Graphics | Formato vectorial basado en XML |
| sobreimpresión | overprint | Impresión de una tinta sobre otra sin reserva |

## Evidencia y criterio de aceptación

El artefacto es un diagrama vectorial exportado a PDF y SVG con las fuentes convertidas o incrustadas.

Lista de verificación:

- La frase que resume el diagrama está escrita y el diagrama la cumple.
- El maestro conserva texto vivo y capas.
- El PDF mantiene bordes nítidos y fuentes incrustadas o trazadas, según lo declarado.
- El SVG tiene `viewBox`, no depende de archivos externos y se adapta.
- Se entiende en gris y al tamaño final.
- Hay texto alternativo y, si es complejo, descripción ampliada.
- La licencia de la fuente está comprobada.

Rúbrica:

- **Insuficiente:** imagen pixelada, ilegible o sin explicar el tratamiento de fuentes.
- **Suficiente:** dos exportaciones correctas, legibles y descritas.
- **Sólido:** además, decisiones probadas en dos entornos y maestro preparado para corregir o traducir.

## Límites

No se enseña ilustración artística, diseño de identidad ni cartografía. Un mapa esquemático no sirve para orientarse con precisión ni sustituye datos oficiales de propiedad o límites. El soporte de SVG y de fuentes en lectores varía y cambia; prueba en los que te importen.

Los generadores de imágenes con IA producen a menudo mapas de bits y rótulos erróneos; si usas alguno para ideas, redibuja y verifica cada dato, y declara su uso. No vectorices un logotipo o un dibujo ajeno para usarlo sin permiso.

En accesibilidad, contraste, texto alternativo y señales que no dependan del color son requisitos de diseño y no un añadido final. En derechos, un logotipo puede implicar marcas registradas; su protección depende de la ley aplicable y esto no es asesoría legal.

### Preguntas frecuentes

**¿Puedo hacer diagramas en un procesador de textos?** Para uno muy simple sí, pero comprueba cómo se exporta. Muchas veces acaba convertido en píxeles o se descoloca al convertir a EPUB.

**¿Debo entregar el SVG como archivo o insertarlo en la página?** Depende de tu herramienta de EPUB y de los lectores. Como archivo referenciado suele ser más sencillo de mantener.

**¿Qué hago si alguien me envía un logotipo como imagen pequeña?** Pide el archivo vectorial a quien lo diseñó o a la organización. Si no existe, se puede redibujar con su autorización, comparando con cuidado las proporciones y dejando constancia de que es una reconstrucción y no el original.

**¿Sirve el mismo archivo para la cubierta?** Los elementos vectoriales sí; las exigencias de color y sangre de la cubierta son propias y hay que revisarlas aparte.

**¿Cómo sé si mi diagrama se entiende?** Enséñaselo a alguien que no conozca el tema y pídele que explique en voz alta lo que ve, sin ayudarle. Compara su explicación con la frase que escribiste al principio. Donde se desvíe hay un problema de orden, de rótulo o de jerarquía. No le preguntes si le gusta: esa respuesta no dice si lo entendió. Dos o tres personas bastan para descubrir los tropiezos más evidentes de un gráfico pequeño, y cada cambio merece probarse de nuevo con alguien que no haya visto la versión anterior.

**¿Puedo pedir ayuda a un diseñador solo para una parte?** Sí. Entrega tu frase, el boceto, las medidas finales y los datos verificados, y acordad por escrito qué archivos recibirás y para qué usos. Un encargo claro ahorra rondas y evita que, al reimprimir, solo tengas una imagen que nadie puede corregir.

## Fuentes

- W3C, Scalable Vector Graphics (SVG) 1.1 y siguientes. Respalda la estructura del formato y `viewBox`. (oficial; verificada: https://www.w3.org/TR/SVG11/; consultada el 2026-12-25).
- W3C, EPUB 3.3. Respalda el uso de SVG en el libro digital. (oficial; verificada: https://www.w3.org/TR/epub-33/; consultada el 2026-12-25).
- W3C, Web Content Accessibility Guidelines (WCAG) 2.2. Respalda texto alternativo, contraste y uso del color. (oficial; verificada: https://www.w3.org/TR/WCAG22/; consultada el 2026-12-25).
- Documentación oficial de Inkscape. Respalda nodos, trazados y exportación. (ficha confirmada: https://inkscape.org/learn/; consultada el 2026-12-25; contenido no consultado; la página confirma que existen manuales).
- Documentación oficial de Adobe Illustrator. Respalda trazados, muestras y exportación. (verificada: https://helpx.adobe.com/illustrator/desktop.html; consultada el 2026-12-25).
- Tavmjong Bah, Inkscape: Guide to a Vector Drawing Program. Respalda técnicas de dibujo vectorial. (ficha confirmada: https://lccn.loc.gov/2011010197; consultada el 2026-12-25; contenido no consultado).
- Edward R. Tufte, The Visual Display of Quantitative Information. Respalda criterios de claridad en gráficos. (ficha confirmada: https://lccn.loc.gov/2001271866; consultada el 2026-12-25; contenido no consultado).

## Conexiones y siguiente paso

Complementa Photoshop, GIMP y tratamiento de imagen y se relaciona con Ilustrador/a y portadista, sobre el encargo a profesionales, y con Imágenes, fuentes y multimedia en EPUB. Los diagramas que hagas aquí se colocarán en la maqueta como aprendiste en Adobe InDesign.

La siguiente, Kindle Create, vuelve al texto completo y a la preparación de un libro para una plataforma concreta, donde las imágenes y gráficos que preparas tendrán que comportarse bien en un entorno que no controlas del todo.

---

<div align="center">

**[← Clase 24.17](../../24/17/README.md) · [📘 Bloque 24](../../../partes/24-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.19 →](../../24/19/README.md)**

[⏮ Bloque 23](../../../partes/23-autopublicacion-y-plataformas-online.md) · [Bloque 25 ⏭](../../../partes/25-tipografia-diseno-y-produccion-fisica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
