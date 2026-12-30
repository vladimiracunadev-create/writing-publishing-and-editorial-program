<div align="center">

# 📗 Clase 51.15 — Capstone: cubierta, interior, EPUB y PDF de impresión

**Bloque 51 · Carrera, innovación y proyecto final · clase 15 de 19**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 51.14](../../51/14/README.md) · [📘 Bloque 51](../../../partes/51-carrera-innovacion-y-proyecto-final.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 51.16 →](../../51/16/README.md)**

[⏮ Bloque 50](../../../partes/50-evaluacion-portafolio-y-simuladores.md) · ⛔ último bloque

</div>

---

**Roles que más usan esta parte:** [Publisher y fundador/a de microeditorial](../../../roles/publisher-microeditor.md)

## Antes de empezar

El texto de *Manos del Molino*, nuestra obra ficticia, está corregido, con su hoja de estilo y sus consultas cerradas. Ahora deja de ser solo texto. Se convierte en un objeto que se toma con las manos y en un archivo que se abre en un teléfono o se escucha con un lector de pantalla. Las dos cosas salen del mismo contenido y obedecen a reglas distintas.

Traes del bloque sobre tipografía, diseño y producción física el formato, la retícula, la caja, los márgenes, el papel y la encuadernación. Traes del bloque de publicación digital, EPUB y accesibilidad la estructura semántica, la navegación, los textos alternativos y la validación. No repetiremos esas técnicas una a una; las pondremos al servicio de un entregable.

Quien maqueta en nuestro caso es Irene Paz, personaje inventado. Tiene diez crónicas, diez fotografías y unos 27.000 palabras.

Vas a producir cuatro archivos o conjuntos: cubierta, interior maquetado, EPUB validado y PDF de impresión, acompañados de una guía de diseño y de dos listas de revisión completas.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Preparar un texto con estilos que alimente tanto la maqueta impresa como el EPUB.
2. Documentar formato, márgenes, tipografías y reglas de composición en una guía.
3. Diseñar una cubierta que informe y funcione en miniatura, con sus medidas calculadas para imprenta.
4. Construir un EPUB con estructura, navegación, metadatos y alternativas, y validarlo.
5. Preparar un PDF de impresión con sangrado, fuentes incrustadas e imágenes adecuadas.
6. Verificar la accesibilidad básica y distinguir validación automática de comprobación humana.
7. Completar una lista de revisión de preprensa con evidencia.

## Por qué importa

Esta es la fase donde un error se vuelve físico. Una crónica sin su último párrafo se imprime doscientas veces. Una cubierta con el lomo mal calculado sale desplazada. Un EPUB sin estructura es un muro de texto para quien no ve la pantalla.

El criterio de aceptación es triple: el EPUB pasa una validación de formato, la accesibilidad básica está verificada y el PDF cumple la lista de preprensa. Fíjate en los verbos: pasar, verificar, cumplir. Ninguno es «parecer».

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Estilos | Etiquetas de función aplicadas al texto | Una fuente para dos salidas |
| Guía de diseño | Decisiones escritas | Coherencia y repetibilidad |
| Validación | Comprobación automática de la norma | Detecta fallos que no se ven |
| Accesibilidad | Contenido utilizable de varias formas | Derecho y calidad de lectura |
| Preprensa | Revisión antes de imprimir | Evita coste y reimpresión |

## La idea, paso a paso

### Partir de una fuente única

La causa más común de incoherencia entre el impreso y el digital es corregir en la maqueta y olvidar el otro archivo. La defensa es una **fuente única**: el texto corregido, con estilos, del que derivan las dos salidas, y un registro de los cambios que se hagan después, para aplicarlos a ambas.

Un **estilo** nombra la función de un fragmento: título de capítulo, primer párrafo, cuerpo, cita, pie de foto. No es «letra grande y negrita», es «esto es un título». El programa de maqueta usa la función para componer y el EPUB para construir la estructura. Limpia antes de empezar: dobles espacios, retornos para empujar, sangrías hechas con tabulador, guiones puestos como rayas.

![Secuencia en la que un texto con estilos alimenta la maqueta impresa y el EPUB, cada uno con su revisión antes de darse por final](../../../assets/diagramas/clases/51-15-1.svg)

La secuencia muestra las dos salidas naciendo de la misma fuente y reuniéndose en una revisión cruzada. Lo que sostiene es que la coherencia se diseña. No es estrictamente lineal: las pruebas de papel devuelven cambios al texto y hay que propagarlos.

### La guía de diseño

Antes de maquetar doce páginas, decide y escribe:

| Decisión | Ejemplo ficticio |
| --- | --- |
| Formato | 13 × 20 cm |
| Márgenes | Interior 18 mm, exterior 15, superior 16, inferior 20 |
| Texto | Serif con licencia que permite imprimir e incrustar, 10,5/14 puntos |
| Títulos y pies | Segunda familia, con jerarquía de dos niveles |
| Párrafos | Sangría salvo el primero; sin línea en blanco |
| Folios | Exteriores, abajo; no en aperturas |
| Imágenes | Una por crónica, a caja, con pie |

Los valores dependen del libro y del presupuesto. Lo que importa es que tengan razón: el margen interior mayor compensa lo que se come la encuadernación; un cuerpo cómodo responde a un público que incluye personas mayores. Compruébalos en una prueba impresa a tamaño real, porque en pantalla todo parece legible.

Registra la **licencia de cada tipografía**. No toda fuente instalada en un equipo autoriza su incrustación en un PDF comercial o en un EPUB.

### Composición del interior

Maqueta una crónica completa como muestra y apruébala antes de seguir. Después, el resto. Vigila:

- **Viudas y huérfanas**: líneas sueltas al principio o al final de página.
- **Cortes de palabra**: que respeten la división silábica del idioma; no más de dos o tres seguidos; cuidado con nombres propios.
- **Ríos** de blanco en texto justificado y líneas muy abiertas.
- **Equilibrio de páginas enfrentadas**.
- **Aperturas** coherentes.
- **Páginas preliminares y finales**: portada, créditos, índice, nota de la autora, agradecimientos.

La **página de créditos** reúne título, autoría, colaboraciones, edición, año, identificadores si los hay, declaración de derechos y datos que exija la normativa del país. En un proyecto de práctica, todo identificador ficticio se rotula como tal.

Imprime pruebas y haz la **corrección de pruebas**: compara con el texto corregido, revisa lo que la maqueta introduce. Marca, corrige y comprueba que la corrección no movió otra cosa.

### Las imágenes

Para imprimir, una fotografía necesita suficientes píxeles para su tamaño final; como referencia habitual se piden alrededor de 300 píxeles por pulgada, pero confirma lo que pide tu imprenta. Ampliar un archivo pequeño no crea detalle. Si el interior va en una tinta, convierte a escala de grises con cuidado y revisa en papel: las sombras tienden a empastarse.

Cada imagen conserva su identificador en la tabla de permisos, con el alcance autorizado. Si solo autorizaron las manos, el recorte no puede ampliar el encuadre.

### La cubierta

La cubierta debe decir qué es el libro antes de que alguien lea la contraportada. Título legible en tamaño de miniatura, autoría, una imagen o una solución tipográfica coherente con el contenido.

Para rústica, el archivo completo abarca contracubierta, lomo y cubierta, más el sangrado. El **ancho del lomo** depende del número de páginas y del grosor del papel: pídelo a la imprenta o calcúlalo con su fórmula, y solo cuando la paginación sea definitiva. Con 144 páginas y un papel determinado, el lomo puede rondar un centímetro, pero la cifra válida es la de tu proveedor.

El **sangrado** es la porción que se extiende más allá del corte, a menudo 3 milímetros por lado, según lo que pida la imprenta. El texto importante queda dentro de un margen de seguridad. Deja el espacio del código de barras si lo habrá, y en el proyecto de práctica no coloques uno que parezca real.

Prueba la cubierta en tres situaciones: a tamaño real sobre una mesa, en miniatura en una pantalla y en escala de grises.

### El EPUB

Un **EPUB** es un paquete que contiene documentos web, estilos, imágenes y metadatos, con un archivo que declara qué hay y en qué orden se lee. La especificación es del W3C; la versión vigente del comprobador en la fecha de consulta de esta clase es EPUBCheck 5.4.0.

Construye con: jerarquía real de encabezados; un documento por crónica; **tabla de contenidos** navegable; idioma declarado en el paquete y, donde cambie, en el fragmento; imágenes con texto alternativo; pies asociados; estilos que no fijen el tamaño de letra en unidades que impidan ampliarlo; y una cubierta declarada como tal.

![Comparación entre el PDF de imprenta, de página fija, y el EPUB de texto adaptable, según qué controla el diseñador y qué controla quien lee](../../../assets/diagramas/clases/51-15-2.svg)

La comparación recuerda que en el EPUB quien lee decide letra, ancho y a veces colores. Sostiene que no tiene sentido reproducir ahí cada ajuste de la página impresa. Deja de valer para los EPUB de diseño fijo, que existen para ciertos libros y tienen otras exigencias de accesibilidad.

### Validar

Ejecuta EPUBCheck sobre el archivo. Lee cada **error** y cada **aviso**: los errores deben quedar en cero; los avisos se resuelven o se explican. Guarda el informe con fecha y versión de la herramienta como evidencia. Si editas después, valida de nuevo.

La validación dice que el paquete cumple las reglas formales. No dice que el texto esté completo, que el orden sea el correcto ni que una alternativa describa la imagen.

### Accesibilidad básica

La especificación **EPUB Accessibility 1.1** del W3C, recomendación publicada en 2024, pide cumplir al menos las pautas WCAG en nivel A, recomienda el nivel AA y exige declarar metadatos de descubrimiento sobre los modos de acceso, las características y los riesgos, además de la declaración de conformidad si se reclama. No declares una conformidad que no hayas comprobado.

Comprobaciones mínimas: encabezados en orden; navegación que lleva a donde dice; texto alternativo significativo, o marca de decorativa; idioma; contraste suficiente, que en las WCAG 2.2 es de al menos 4,5:1 para texto normal y 3:1 para texto grande en nivel AA; que nada dependa solo del color; y una prueba escuchando dos crónicas con un lector de pantalla o la función de lectura de un sistema.

Escribir alternativas es un acto editorial. «Foto» no sirve. «Manos de la encuadernadora tensando un hilo sobre un cuadernillo, junto a una plegadera de madera» dice lo que la imagen aporta.

### El PDF de impresión

Pide a la imprenta sus requisitos antes de exportar: tamaño final, sangrado, marcas, perfil de color, norma PDF si la exige, resolución, negro de texto. Exporta según ellos, no según la configuración por defecto.

Comprueba en el PDF: número y orden de páginas; tamaño y sangrado; **todas las fuentes incrustadas**; imágenes con resolución efectiva suficiente; texto en negro de una sola tinta cuando corresponda; ausencia de objetos fuera de sitio y de comentarios; páginas en blanco intencionadas. Míralo a página completa de principio a fin y luego en pliegos enfrentados.

Un PDF de impresión no es automáticamente un PDF accesible. Si vas a distribuirlo para leer, prepáralo aparte con etiquetas, orden de lectura y marcadores.

![Cuatro capas de comprobación desde la validación automática hasta la lectura por personas, pasando por la accesibilidad y la revisión visual](../../../assets/diagramas/clases/51-15-3.svg)

Las capas van de la comprobación más mecánica, en la base, a la más humana. La conclusión es que cada una ve fallos que las otras no ven. No indica que la de arriba sustituya a las de abajo: una lectura agradable puede convivir con un archivo que ninguna tienda aceptará.

### Pruebas físicas y en dispositivos

Encarga al menos un ejemplar de prueba antes de la tirada. Revisa color, corte, lomo, encuadernación y si se abre con comodidad. Abre el EPUB en al menos dos programas distintos y en un teléfono. Anota diferencias.

### Calcular páginas antes de maquetar

El número de páginas condiciona el precio, el lomo y a veces la encuadernación. Puedes anticiparlo con la muestra: cuenta cuántas palabras caben en una página de texto corrido con tu formato y cuerpo, divide el total y suma aperturas, imágenes, preliminares y finales. En nuestro caso, con unas 260 palabras por página ficticias, 27.000 palabras dan alrededor de 104 páginas de texto; diez aperturas, diez fotografías y unas veinte páginas de preliminares y finales llevan el total a unas 144.

Muchos sistemas de impresión trabajan con pliegos, y el total debe ser múltiplo de cierto número, que depende de la máquina. Pregunta a la imprenta antes de decidir cuántas páginas en blanco sobran. Mover el cuerpo de letra medio punto puede cambiar un pliego entero; si lo haces por dinero, comprueba que sigue siendo cómodo de leer para tu público.

### Color y lo que la pantalla no dice

Una pantalla emite luz y el papel la refleja. Los colores intensos de la cubierta pueden salir más apagados, y dos grises distintos en el monitor pueden confundirse impresos. Pide a la imprenta qué perfil de color usa y conviértelo tú o deja que lo haga, pero sabiendo quién. Revisa en papel, con luz natural si puedes.

No diseñes información que dependa de matices finos. Un título en gris medio sobre una fotografía puede verse elegante en la pantalla del diseñador y desaparecer en la librería. La prueba en escala de grises y en miniatura detecta buena parte de estos fallos antes de gastar.

### Estructura semántica: lo que no se ve

En el EPUB, un título debe estar marcado como título, una lista como lista, una cita como cita. Si un encabezado es solo un párrafo con letra grande, a la vista parece bien y para un lector de pantalla no existe: no podrá saltar de crónica en crónica. Por eso los estilos del origen importan tanto.

Revisa el documento exportado mirando su código o su panel de navegación: la jerarquía debe reflejar el libro, con un nivel para las crónicas y otro para sus apartados si los hay. Comprueba que las notas sean enlaces de ida y vuelta, que las imágenes no estén fuera del flujo de lectura y que los guiones de corte introducidos para el impreso no hayan quedado dentro de las palabras.

### Metadatos dentro del archivo

El paquete EPUB lleva sus propios metadatos: título, autoría, idioma, identificador, fecha de modificación y los de accesibilidad. El PDF tiene propiedades de documento que muchas veces conservan el nombre de un archivo de trabajo o el de quien lo exportó. Revísalos ambos; son lo primero que leerá un catálogo y lo que puede revelar algo que no querías.

Estos datos deben coincidir con la ficha que prepararás en la siguiente clase. Decide desde ahora un solo lugar donde se definen y copia desde él.

### Cambios tardíos

Siempre aparece una errata después de exportar. Trátala con un procedimiento: anótala con su lugar, corrígela en la fuente, aplícala a la maqueta y al EPUB, vuelve a exportar, valida de nuevo, comprueba las páginas afectadas y la anterior y siguiente, sube la versión y registra el cambio. Saltarse pasos porque «es solo una coma» es cómo aparece una línea perdida o una imagen desplazada.

Fija una fecha a partir de la cual solo entran errores graves: datos falsos, nombres mal escritos, permisos, contenido que falta. El resto se anota para una reimpresión.

### Trabajar con la imprenta

Antes de enviar, pregunta por requisitos, plazo, prueba previa, tolerancia de corte, condiciones de reclamación y qué ocurre si el defecto es del archivo. Envía los archivos como piden, con una nota de tamaño, páginas, papel, tirada y acabado. Guarda la confirmación.

Cuando llegue la prueba, compárala con tu lista y no solo con tu impresión general. Aprueba por escrito. Aprobar una prueba suele trasladar la responsabilidad de lo que en ella se veía, así que revisa sin prisa. En el proyecto de práctica, si no contratas imprenta, simula el envío con la lista de requisitos de un proveedor, con su fecha de consulta, y di que no se envió.

### Encuadernación y papel: decidir con el uso delante

La encuadernación afecta a cómo se abre, cuánto dura y cuánto cuesta. La rústica fresada o con adhesivo es habitual y económica; un libro pequeño de pocas páginas puede ir grapado; la costura abre mejor y resiste más, a otro precio. Pide muestras o mira libros que la imprenta haya hecho.

El papel tiene gramaje, color, acabado y grosor. Un papel crema puede cansar menos la vista a algunas personas y restar contraste a las fotografías; uno estucado las reproduce mejor y brilla. No hay elección perfecta: escribe en la guía qué priorizaste. El grosor, además, decide el lomo.

Si el libro se usará de pie, en una cocina o en un taller, o lo abrirán manos mayores, pregúntate si se mantiene abierto y si el acabado de cubierta resiste el roce. Esas preguntas salen del público que describiste en el plan, y la respuesta cabe en dos líneas de la guía.

### El índice y las páginas que se olvidan

El índice se genera desde los estilos de título, de modo que se actualice solo, y aun así se revisa: que los números coincidan, que ningún título quede cortado de forma extraña y que el nivel sea el adecuado. En el EPUB, el índice es navegación y debe llevar al inicio de cada crónica.

Las páginas preliminares suelen maquetarse al final, con prisa. Ten una lista: portadilla, portada, créditos, dedicatoria, índice, nota de la autora. Y al cierre, agradecimientos, créditos de fotografías si no van en los pies y, cuando corresponda, una nota de accesibilidad y la declaración sobre el uso de IA. Comprueba las páginas pares e impares: por costumbre, ciertas aperturas van en página derecha, pero solo si tu guía lo pide y el presupuesto soporta las blancas.

### Probar con quien lee

Entrega el ejemplar de prueba a dos o tres personas del público y observa sin explicar. ¿Encuentran la crónica de la panadera? ¿Acercan el libro a los ojos? ¿Se cierra solo? Con el EPUB, pide que aumenten la letra y que vayan a la quinta crónica. Si puedes contar con alguien que use habitualmente un lector de pantalla, acuerda una compensación por su tiempo y pídele tareas concretas; su experiencia detecta cosas que tu simulación no verá.

Anota lo observado, decide qué se cambia ahora y qué queda como límite declarado.

### Guardar el origen

Junto a cada archivo final conserva el editable del que salió, las fuentes tipográficas en la medida en que la licencia lo permita, las imágenes originales y las exportadas, y una nota con programa y versión. Muchos problemas de reimpresión nacen de tener solo el PDF. Comprueba una vez que puedes reabrir el proyecto en otro equipo, o documenta por qué no.

### Listas que se firman

Una lista de revisión útil tiene para cada punto una condición observable, un resultado, la evidencia y quién lo comprobó con fecha. Evita la columna de casillas marcadas de una sentada. Si un punto no aplica, dilo y por qué. Si falla y decides seguir, escribe la excepción, su efecto y quién la aceptó.

Dos listas bastan aquí: preprensa y accesibilidad. No copies una ajena sin adaptarla; quita lo que no corresponde a tu libro y añade lo que aprendiste, como la comprobación de nombres en los pies. Guarda las dos en el expediente, porque son la prueba de que el criterio de aceptación se comprobó y no solo se declaró.

### La contracubierta y el lomo

La contracubierta responde en pocas líneas de qué trata el libro, para quién y qué encontrará. Escríbela desde el texto corregido, sin prometer lo que no hay: si las crónicas son de diez oficios, no digas «la historia del barrio». Si incluyes una frase de una persona retratada, debe estar en su autorización. Si incluyes un elogio, debe ser real y con permiso; en un proyecto de práctica, no lo inventes.

El lomo, cuando es lo bastante ancho, lleva título, autoría y sello. Compruébalo con el libro de prueba en una estantería junto a otros: la orientación del texto sigue costumbres que difieren entre mercados, así que mira libros de tu entorno. Con lomos muy estrechos es preferible dejarlo liso a que el texto se desplace hacia la cubierta por la tolerancia del plegado.

### Peso de los archivos y rendimiento

Un EPUB con fotografías sin ajustar puede pesar tanto que tarde en abrirse o que un canal lo rechace por tamaño. Exporta las imágenes para pantalla a una resolución razonable, comprueba que sigan viéndose al ampliar y anota el peso final. No uses la misma copia de imprenta. Pregunta a cada canal que pienses usar por sus límites vigentes, porque cambian.

En la web o el envío por correo, un PDF de lectura ligero y etiquetado sirve mejor que el de imprenta. Nómbralo de modo que nadie los confunda.

### Qué entra en la revisión cruzada

Haz una tabla con dos columnas, impreso y digital, y recórrela: título y subtítulo, autoría y créditos, orden de crónicas, primera y última frase de cada una, pies, alternativas, nota, agradecimientos y advertencias. Las diferencias intencionadas, como que el EPUB no tenga folios ni páginas en blanco, se anotan una vez. Las demás son errores. Media hora dedicada a comparar principios y finales de cada crónica detecta párrafos perdidos que ninguna validación encontrará.

### Accesibilidad también en el impreso

La accesibilidad no es solo cosa del archivo digital. En papel influyen el cuerpo y el dibujo de la letra, el interlineado, la longitud de línea, el contraste entre tinta y papel, el brillo del acabado, el peso del libro y si permanece abierto. Un texto sobre una fotografía o en una columna demasiado estrecha excluye a lectores que con otra decisión habrían llegado.

Escribe en la guía qué decidiste pensando en tu público y compruébalo con una prueba a tamaño real. Cuando una mejora choque con el presupuesto, como subir el cuerpo y añadir un pliego, anota la comparación. El EPUB accesible ofrece una alternativa valiosa, y la nota de accesibilidad del libro puede decir dónde conseguirlo, siempre que exista de verdad.

### Cuánto tiempo reservar

La maqueta parece terminada mucho antes de estarlo. Reserva en el calendario una ronda completa de pruebas, otra de verificación de lo corregido, el ajuste de cubierta tras la paginación final, al menos dos ciclos de exportación y validación del EPUB y el plazo de la prueba física, que no depende de ti. Si todo cabe justo en la última semana, el plan ya está en riesgo.

Si el tiempo no alcanza, recorta antes el diseño que las comprobaciones: una maqueta más sencilla y revisada vale más que una vistosa con errores sin detectar. Deja anotado qué simplificaste y por qué, para quien retome los archivos. La simplificación nunca debe alcanzar la estructura del EPUB, la incrustación de fuentes ni la revisión de los nombres. Si una de esas tres cosas no cabe, mueve la fecha y explica el motivo a quien espera el libro.

Anota las horas reales de cada paso. Para un primer libro suelen superar con holgura lo previsto, y ese dato te servirá tanto para la hoja de costos como para tu próxima propuesta de servicio.

### Nombrar y entregar

Archivos finales con versión y fecha: `manos-molino_interior_v05.pdf`. Junto a ellos, la guía, el informe de validación, las listas firmadas y los archivos editables de origen. Sin los editables, el libro no se puede corregir ni reimprimir con seguridad.

### Una última lectura fuera de contexto

Cuando todo pasa las listas, queda mirar los archivos como alguien que no sabe nada de ellos. Envíate el EPUB y el PDF, descárgalos en otro dispositivo y ábrelos desde ahí. Comprueba el nombre que muestra la biblioteca de lectura, la imagen de portada, la primera pantalla y si el índice aparece donde se espera.

Mira lo que se ve antes de abrir: el nombre del archivo, el título en las propiedades, la autoría. Es frecuente que un EPUB correcto aparezca como «sin título» o con el nombre de la plantilla.

Abre el libro impreso de prueba por cinco lugares al azar y lee una página entera en voz alta. Después busca algo concreto, como el pie de la tercera foto, y mide cuánto tardas.

Anota lo que encuentres, aunque decidas no cambiarlo. Si cambias algo, aplica el procedimiento completo de cambios tardíos, con exportación, validación y nueva versión. Fija de antemano que esta lectura es la última y qué clase de hallazgo la reabriría. Sin esa regla, la producción no termina nunca: siempre habrá un corte de línea que podría quedar mejor y una tentación de tocarlo la víspera de la entrega.

## Ejemplo guiado

### Caso: tres problemas antes de imprimir

Personas, informes y medidas son ficticios.

**Paso 1, muestra.** Irene maqueta la crónica de la panadera. En la prueba impresa, el pie de foto a 7 puntos en gris claro no se lee. Antes: 7 puntos, gris al 40 %. Después: 8,5 puntos, gris muy oscuro. Se anota en la guía.

**Paso 2, EPUB.** La primera validación da un error y dos avisos. El error: un identificador repetido en dos documentos. Lo corrige en la fuente de la exportación, no a mano en el paquete, y vuelve a validar: cero errores. Un aviso lo explica en el registro.

**Paso 3, accesibilidad.** Escucha la crónica 1 con lectura en voz alta. Los pies suenan en mitad de una frase porque las imágenes quedaron dentro de un párrafo. Las mueve entre párrafos. La alternativa de la primera foto decía «imagen1»:

> Antes: «imagen1».
>
> Después: «Amalia saca una bandeja de panes redondos del horno de leña; la luz del fuego le ilumina las manos».

**Paso 4, cubierta.** La paginación sube de 140 a 144 al añadir los agradecimientos. El lomo, calculado antes, queda corto. Pide de nuevo la medida y regenera la cubierta. Anota: lomo solo tras paginación definitiva.

**Paso 5, lista de preprensa (extracto).**

| Comprobación | Resultado | Evidencia |
| --- | --- | --- |
| Sangrado según imprenta | Cumple | Captura de propiedades |
| Fuentes incrustadas | Cumple | Informe del programa |
| Imágenes a resolución suficiente | Una no cumple | Foto 7, se repite |
| Páginas múltiplo del pliego | Cumple | 144 |

**Lo que queda escrito.** Junto a la lista, Irene anota dos límites: no probó el EPUB en un dispositivo de tinta electrónica porque no tenía ninguno, y la comprobación con lector de pantalla la hizo ella, que no lo usa a diario. También apunta quién podría hacer esas dos pruebas si el libro se distribuyera. Son exactamente las frases que un auditor agradece, porque dicen dónde mirar si se quiere más garantía.

**Paso 6.** La foto 7 se vuelve a tomar con permiso. Solo entonces se marca el PDF como listo.

### Caso 2: la errata del día anterior

Sigue la ficción. Con el PDF aprobado y el EPUB validado, la encuadernadora ve la prueba y señala que en el pie de su foto pone «Benítes» en lugar de «Benítez».

Es un error grave: es su nombre. Irene lo anota, busca el apellido en todos los archivos y lo encuentra además en el texto alternativo, que se escribió aparte. Corrige en la fuente, actualiza maqueta y EPUB, exporta, valida, revisa las páginas vecinas y la tabla de contenidos, y envía el PDF nuevo a la imprenta con una nota que pide confirmar que sustituye al anterior.

> «v06 del interior y v04 del EPUB: apellido corregido en pie de la foto 2 y en su texto alternativo, detectado por la persona retratada. Validación repetida sin errores. Imprenta confirma sustitución».

Después cambian la rutina: los nombres propios de pies, alternativas y créditos se cotejan contra la lista de formas autorizadas en una pasada específica antes de exportar.

## Práctica

### Taller: cuatro salidas con sus listas

**Materiales.** El texto corregido, un programa de maqueta o procesador con estilos, una herramienta que genere EPUB, EPUBCheck, un lector de pantalla o lectura en voz alta y, si es posible, una impresora.

**Tiempo.** De quince a veinticinco horas para un libro corto.

1. **Limpieza y estilos (2 h).**
2. **Guía de diseño (1 h).**
3. **Muestra y prueba impresa (3 h).**
4. **Interior completo y corrección de pruebas (6 h).**
5. **Cubierta (3 h).** Tras la paginación.
6. **EPUB, metadatos y alternativas (4 h).**
7. **Validación y accesibilidad (2 h).**
8. **PDF y lista de preprensa (2 h).**
9. **Revisión cruzada (1 h).** Mismo contenido en ambas salidas.

**Entregables.** `03-produccion/guia-diseno.md`, cubierta, interior, EPUB, PDF, `informe-epubcheck.txt`, `lista-accesibilidad.md` y `lista-preprensa.md`.

Si no puedes imprimir, hazlo constar; no marques como comprobado lo que no viste.

## Ejercicios

### 1. Estilos

Toma dos páginas sin estilos y aplica los necesarios.

**Criterio de aceptación:** ninguna apariencia se logra con formato manual. **Pista:** muestra los caracteres ocultos.

### 2. Guía

Escribe la de un libro distinto en una página.

**Criterio:** cada decisión con razón. **Solución comentada:** si no puedes justificar un margen, pruébalo impreso.

### 3. Alternativas

Redacta tres para una foto, un diagrama y un adorno.

**Criterio:** el adorno se marca como decorativo. **Pista:** ¿qué perdería quien no la ve?

### 4. Validación

Introduce a propósito un fallo en un EPUB de prueba y lee el mensaje.

**Criterio:** explicas error y arreglo. **Pista:** trabaja sobre una copia.

### 5. Coherencia

Compara diez lugares del PDF y del EPUB.

**Criterio:** registro de diferencias intencionadas y errores. **Pista:** incluye índice, pies y créditos.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Impreso y EPUB difieren | Correcciones en un solo archivo | Fuente única y registro |
| Lomo desplazado | Calculado antes de cerrar páginas | Recalcula al final |
| Letra sustituida en imprenta | Fuente no incrustada | Incrusta y comprueba |
| EPUB válido pero ilegible | Se confió solo en el validador | Lectura humana y accesibilidad |
| Fotos borrosas | Resolución insuficiente | Comprueba antes de maquetar |
| Conformidad declarada sin revisar | Copiar metadatos de una plantilla | Declara solo lo verificado |

El error más costoso es imprimir sin ejemplar de prueba. El más extendido en digital es dar por accesible lo que solo se ha validado.

## Autoevaluación

**1. ¿Qué es una fuente única y qué problema evita?**

<details><summary>Respuesta</summary>

Un texto con estilos del que salen todas las versiones; evita que correcciones queden solo en una.

</details>

**2. ¿Cuándo se calcula el lomo?**

<details><summary>Respuesta</summary>

Con paginación y papel definitivos, con el dato de la imprenta.

</details>

**3. ¿Qué garantiza EPUBCheck?**

<details><summary>Respuesta</summary>

Conformidad formal con la especificación, no calidad de texto ni accesibilidad real.

</details>

**4. ¿Qué contraste mínimo piden las WCAG 2.2 AA para texto normal?**

<details><summary>Respuesta</summary>

4,5:1; para texto grande, 3:1.

</details>

**5. ¿Por qué el PDF de impresión no basta para lectura digital accesible?**

<details><summary>Respuesta</summary>

Suele carecer de etiquetas, orden de lectura y ajuste; está pensado para la imprenta.

</details>

**6. ¿Qué haces con un aviso que no puedes eliminar?**

<details><summary>Respuesta</summary>

Entenderlo, valorar su efecto y explicarlo en el registro.

</details>

**7. ¿Qué entregas además de los archivos finales?**

<details><summary>Respuesta</summary>

Editables, guía, informes, listas y el registro de cambios.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Estilo | style | Etiqueta de función y formato aplicada al texto. |
| Retícula | grid | Estructura que ordena la página. |
| Sangrado | bleed | Extensión más allá del corte. |
| Preprensa | prepress | Revisión y preparación antes de imprimir. |
| EPUB | EPUB | Formato de publicación digital basado en tecnologías web. |
| Validación | validation | Comprobación automática de conformidad. |
| Texto alternativo | alt text | Descripción de una imagen. |
| Incrustación | font embedding | Inclusión de la tipografía en el archivo. |

## Evidencia y criterio de aceptación

El artefacto son cubierta, interior, EPUB validado y PDF de impresión con listas de revisión completas.

**Lista de verificación**

- Guía con formato, márgenes, tipografías y licencias.
- Pruebas corregidas.
- Cubierta con lomo y sangrado según imprenta.
- EPUB sin errores de validación, con informe.
- Accesibilidad básica comprobada por una persona.
- PDF con fuentes incrustadas, sangrado y lista firmada.
- Ambas salidas coherentes.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Archivos exportados sin revisión |
| Suficiente | EPUB validado, accesibilidad básica y lista de preprensa |
| Sólido | Además, prueba física o de varios dispositivos, informes guardados y revisión por otra persona |

## Límites

No se enseña el manejo de un programa concreto. Los requisitos de imprenta y de tiendas cambian: pídelos y anota la fecha. La accesibilidad básica no equivale a una auditoría completa ni a una certificación, y la obligación legal de cumplirla para ciertos productos depende del país y de su normativa vigente.

Las herramientas de inteligencia artificial pueden proponer alternativas de imagen o una cubierta, pero las descripciones se revisan mirando la foto y las imágenes generadas plantean cuestiones de derechos y confianza; declara su uso. En una crónica, no generes retratos de personas reales.

### Preguntas frecuentes

**¿Puedo hacerlo con un procesador de textos?** Para un libro sencillo, con límites en el control de página y color. Comprueba el PDF con la imprenta.

**¿Puedo usar una plantilla descargada?** Sí, si su licencia lo permite y la entiendes. Revisa estilos, márgenes, fuentes incluidas y metadatos heredados, y no declares como tuyas sus decisiones: cita la plantilla en la guía.

**¿Cuántas pruebas en papel debo hacer?** Las necesarias para que la última no traiga sorpresas. Suele bastar una de páginas sueltas para la tipografía y un ejemplar encuadernado antes de la tirada. Si tras ese ejemplar cambias lomo, papel o imágenes, pide otra o declara que ese cambio no se vio impreso.

**¿Qué pasa si no logro quitar un error de validación?** Entonces el criterio no se cumple. Aísla el problema probando con una parte del libro, simplifica el elemento que lo causa o cambia de herramienta. No entregues como validado un archivo que no lo está.

**¿Necesito ISBN para generar el EPUB?** Necesitas un identificador en el paquete; en un proyecto de práctica usa uno propio no registrado y rotúlalo como tal.

## Fuentes

- World Wide Web Consortium, EPUB Accessibility 1.1, recomendación de 17 de octubre de 2024. Qué respalda: el requisito de conformidad con WCAG y los metadatos de accesibilidad. (oficial, consultada el 2026-12-27)
- World Wide Web Consortium, Web Content Accessibility Guidelines (WCAG) 2.2. Qué respalda: los contrastes mínimos y la alternativa textual. (oficial, consultada el 2026-12-27)
- World Wide Web Consortium, EPUBCheck. Qué respalda: la función del comprobador y su versión 5.4.0 en la fecha indicada. (oficial, consultada el 2026-12-27)
- Robert Bringhurst, The Elements of Typographic Style. Qué respalda: los principios de composición de la página. (sugerida, no consultada en esta versión)
- Organización Internacional de Normalización, familia ISO 15930 (PDF/X). Qué respalda: la existencia de normas de intercambio para impresión. (sugerida, no consultada en esta versión)

## Conexiones y siguiente paso

Esta clase se apoya en los bloques de tipografía, diseño y producción física y de publicación digital, EPUB y accesibilidad, y usa el texto de Capstone: informe editorial y corrección.

La siguiente, Capstone: metadatos, ISBN modelado y costos, describe el libro que ahora existe en dos formas y calcula lo que cuesta producirlo.

---

<div align="center">

**[← Clase 51.14](../../51/14/README.md) · [📘 Bloque 51](../../../partes/51-carrera-innovacion-y-proyecto-final.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 51.16 →](../../51/16/README.md)**

[⏮ Bloque 50](../../../partes/50-evaluacion-portafolio-y-simuladores.md) · ⛔ último bloque

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
