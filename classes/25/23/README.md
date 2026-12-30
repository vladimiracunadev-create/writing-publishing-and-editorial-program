<div align="center">

# 📗 Clase 25.23 — Automatización editorial: macros, scripts y plantillas

**Bloque 25 · Software y producción editorial · clase 23 de 29**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 25.22](../../25/22/README.md) · [📘 Bloque 25](../../../partes/25-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 25.24 →](../../25/24/README.md)**

[⏮ Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [Bloque 26 ⏭](../../../partes/26-tipografia-diseno-y-produccion-fisica.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Jefe/a de proyectos editoriales](../../../roles/jefe-proyectos-editoriales.md) · [Diseñador/a editorial y maquetador/a](../../../roles/disenador-editorial-maquetador.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Director/a de audiolibro y productor/a de audio](../../../roles/director-produccion-audio.md)

## Antes de empezar

Ya trabajas con estilos en un procesador, con Markdown y Pandoc, con Git para guardar la historia de un texto y con HTML y CSS dentro de un EPUB. En cada una de esas clases apareció un trabajo repetitivo que hiciste a mano: buscar dobles espacios, convertir guiones en rayas, renombrar archivos, escribir la misma orden de conversión. Aquí aprendes a decidir cuáles delegar y cómo hacerlo sin romper nada.

El caso conductor es el de Bruno Ledesma, personaje inventado, que prepara para una editorial pequeña un volumen de relatos de nueve autores. Recibe nueve archivos con nueve costumbres distintas: unos usan comillas rectas, otros angulares, algunos separan escenas con tres asteriscos y otros con una línea vacía, y los nombres de archivo van desde «cuento.docx» hasta «ULTIMO de verdad (2).docx». La primera vez limpió todo a mano y tardó dos tardes. Al tercer autor ya no recordaba qué criterio había aplicado al primero.

Vas a producir un archivo llamado `limpieza-documentada.md`, con la descripción de un script o una macro, ejemplos de entrada y salida y el resultado de la prueba sobre una copia, junto con el propio código y una plantilla.

No necesitas saber programar. Los ejemplos usan Python porque se lee casi como una lista de instrucciones, pero la idea central vale para cualquier herramienta. Si nunca has usado la línea de comandos, repasa la clase sobre Pandoc antes de ejecutar nada.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Decidir qué tareas automatizar según su frecuencia, su carácter mecánico y el riesgo de equivocarse.
2. Describir una tarea como reglas precisas, incluidas sus excepciones.
3. Usar búsqueda y sustitución con patrones sencillos y prever coincidencias no deseadas.
4. Leer línea por línea un script o una macro antes de ejecutarlo.
5. Probar sobre una copia, comparar diferencias y registrar los cambios.
6. Diseñar una plantilla que prevenga errores en lugar de corregirlos después.
7. Reconocer cuándo una automatización debe señalar en vez de modificar.

## Por qué importa

La repetición cansa y el cansancio introduce errores distintos en cada página. Una regla bien probada aplica el mismo criterio a la primera y a la última. Pero una regla mal pensada aplica el mismo error trescientas veces, en silencio, y puede que nadie lo vea hasta que el libro esté impreso.

Esa doble cara es la razón de la clase. Automatizar no es «hacerlo más rápido», sino convertir un criterio en algo explícito, comprobable y repetible. Aun cuando no llegues a escribir código, el ejercicio de definir la regla mejora tu hoja de estilo editorial.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Selección de tareas | Se valora frecuencia, juicio y riesgo | Evita invertir donde no rinde o donde daña |
| Búsqueda con patrones | Una expresión describe familias de texto | Potente y capaz de coincidir de más |
| Macros | Acciones guardadas dentro de un programa | Repiten pasos en el propio documento |
| Scripts | Instrucciones que leen y escriben archivos | Procesan muchos libros de una vez |
| Plantillas | Estructura y estilos ya definidos | Previenen el desorden en el origen |
| Registro | Se anota qué cambió y cuánto | Permite revisar y deshacer |

## La idea, paso a paso

### Qué es automatizar

Automatizar es describir un trabajo con suficiente precisión como para que una máquina lo ejecute sin decidir nada por su cuenta. La condición clave es la última: la máquina no interpreta. Donde tú lees «corrige las comillas», ella necesita saber qué carácter busca, cuál pone, cuándo abre y cuándo cierra y qué hace con los casos raros.

Por eso el primer beneficio aparece antes de escribir código. Al intentar formular la regla descubres que no la tenías. Bruno creía que quería «unificar los separadores de escena». Al escribirlo, tuvo que decidir qué hacer con una línea vacía que no separaba escenas, sino que precedía a una carta citada dentro de un cuento.

### Elegir qué automatizar

![Cuatro cuadrantes que cruzan frecuencia de la tarea con la necesidad de juicio humano para decidir si automatizarla](../../../assets/diagramas/clases/25-23-1.svg)

La matriz cruza dos preguntas: cuántas veces haces la tarea y cuánto juicio requiere. Su conclusión es que la automatización completa pertenece a un solo cuadrante, lo frecuente y mecánico, y que en lo frecuente con juicio la máquina debe limitarse a señalar candidatos. La figura deja de valer cuando el riesgo de un error es muy alto: una tarea frecuente y mecánica sobre cifras de dosis o sobre créditos legales merece revisión humana aunque parezca trivial.

Ejemplos del primer cuadrante: quitar espacios al final de línea, renombrar archivos según un patrón, ejecutar siempre la misma conversión. Del segundo: localizar repeticiones de una palabra, detectar rayas de diálogo mal espaciadas, encontrar nombres propios escritos de dos formas. Del tercero: preparar el paquete de entrega una vez al año. Del cuarto: decidir si un arcaísmo se conserva.

Hay una pregunta adicional útil: si la regla falla, ¿lo veré? Un fallo visible, como un archivo que no se genera, es barato. Un fallo invisible, como una palabra cambiada dentro de una frase que sigue teniendo sentido, es caro.

### De la tarea a la regla

Antes de elegir herramienta, escribe la regla en frases. Una buena descripción tiene cuatro partes: qué se busca, con qué se sustituye, dónde se aplica y qué se exceptúa. Añade dos ejemplos positivos, que deben cambiar, y dos negativos, que no deben cambiar.

Para los espacios dobles parece trivial: «donde haya dos o más espacios seguidos, dejar uno». ¿Y en un poema con espaciado intencional? ¿Y en un bloque de código de un manual? La regla completa dice: «en párrafos de prosa, excluyendo versos y bloques de código».

Los ejemplos negativos son los que más enseñan. Si tu regla convierte el guion en raya de diálogo, el negativo es una palabra compuesta como «teórico-práctico» y un intervalo como «1914-1918», que tienen sus propios signos según la norma que sigas.

### Buscar y sustituir bien

La herramienta más accesible es la de buscar y sustituir del procesador o del editor. Usada con cuidado resuelve mucho. Dos hábitos la hacen segura: primero, busca sin sustituir y mira cuántas coincidencias hay y cuáles son; segundo, sustituye de una en una las primeras antes de pulsar «reemplazar todo».

Las **expresiones regulares** son patrones que describen familias de textos. Con muy pocas piezas se llega lejos:

| Pieza | Significa |
| --- | --- |
| `.` | Cualquier carácter |
| `+` | Una o más repeticiones de lo anterior |
| `*` | Cero o más repeticiones |
| `^` y `$` | Comienzo y final de línea |
| `[abc]` | Uno cualquiera de esos caracteres |
| `( )` | Grupo que se puede reutilizar |

Así, `[ ]{2,}` encuentra dos o más espacios, y `[ ]+$` encuentra espacios al final de una línea. La sintaxis varía entre programas: el comodín de un procesador de textos no es idéntico al de un editor de código. Comprueba la ayuda de tu herramienta.

El peligro principal es la codicia: un patrón como `".*"` para hallar texto entre comillas abarca desde la primera comilla hasta la última de la línea, tragándose lo que hay en medio. La versión contenida, `"[^"]*"`, dice «comilla, cualquier cosa que no sea comilla y comilla».

### Las tareas editoriales que mejor se prestan

Conviene tener un mapa concreto, porque «automatizar la edición» es demasiado vago. Hay cinco familias que se repiten en casi cualquier proyecto.

La primera es la **higiene tipográfica**: espacios sobrantes, tabulaciones al comienzo de párrafo, párrafos vacíos usados como separación, comillas rectas. Son mecánicas en su mayor parte, con excepciones en versos, código y citas que deben transcribirse tal cual.

La segunda es la **unificación de criterios**: cómo se escriben los separadores de escena, las abreviaturas o ciertos términos. Aquí la máquina puede aplicar una decisión, pero la decisión ya tiene que estar tomada y escrita en el libro de estilo.

La tercera son las **comprobaciones**: que cada llamada tenga nota, que la numeración de figuras sea correlativa, que todos los capítulos tengan título, que las comillas y paréntesis que se abren se cierren. No cambian nada y por eso son las más seguras. Si tienes que elegir por dónde empezar, empieza por una comprobación.

La cuarta es la **producción de formatos**: convertir, empaquetar, nombrar salidas con fecha y versión. La quinta es el **inventario**: listar los archivos de una carpeta con su tamaño y fecha, contar palabras por capítulo, detectar imágenes por debajo de cierta medida.

Fíjate en que solo las dos primeras modifican el texto. Las otras tres leen o generan archivos nuevos y, por tanto, arriesgan poco.

### Una comprobación que no modifica nada

Este ejemplo revisa que las llamadas de nota en Markdown y sus definiciones coincidan. No escribe ningún archivo.

```python
import re
import sys
from pathlib import Path

texto = Path(sys.argv[1]).read_text(encoding="utf-8")
definicion = r"^\[\^([^\]]+)\]:"
notas = set(re.findall(definicion, texto, flags=re.M))
cuerpo = re.sub(definicion, "", texto, flags=re.M)
llamadas = set(re.findall(r"\[\^([^\]]+)\]", cuerpo))

print("Llamadas sin nota:", sorted(llamadas - notas))
print("Notas sin llamada:", sorted(notas - llamadas))
```

El mecanismo es comparar dos conjuntos: lo que se cita y lo que está definido. Lo que está en uno y no en otro es un problema. La misma idea sirve para figuras mencionadas y figuras presentes, o para entradas de bibliografía citadas y listadas.

Sus límites también enseñan. El programa no sabe si la nota correcta acompaña a la llamada correcta: si intercambiaste dos textos, los conjuntos siguen coincidiendo. Una comprobación automática demuestra la ausencia de un tipo de fallo, no la corrección del contenido. Escríbelo así en tu documentación para que nadie lea «sin errores» donde solo dice «sin llamadas huérfanas».

### Comillas: el ejemplo que parece fácil

Convertir comillas rectas en tipográficas ilustra casi todos los problemas. La regla ingenua dice: la primera comilla abre y la siguiente cierra. Basta una comilla suelta, como la que indica pulgadas en una medida o una errata sin pareja, para que a partir de ahí todas queden invertidas.

Una regla mejor mira el contexto de cada signo: si lo precede un espacio, un comienzo de línea o un paréntesis que abre, es de apertura; en otro caso, de cierre. Falla menos y sigue fallando en casos raros. Por eso se le añade una comprobación: contar en cada párrafo las comillas de apertura y de cierre y listar los párrafos donde no cuadran, teniendo presente que una cita larga de varios párrafos puede abrir en uno y cerrar en otro.

Además, qué comillas usar es una decisión editorial. En español es habitual preferir las angulares en primer nivel y las inglesas dentro de ellas, pero hay libros de estilo que deciden otra cosa. El programa no decide: aplica.

Y queda el territorio donde no debes tocar: código, atributos de HTML y bloques de metadatos usan comillas rectas con una función técnica. Sustituirlas rompe el archivo. La macro o el script tiene que saltarse esas zonas, y la muestra de prueba tiene que contener una para demostrar que lo hace.

### Qué hacer cuando algo sale mal

Tarde o temprano una regla dañará algo. Lo que determina el coste es cuánto tardas en verlo y si puedes volver. Ante un daño, detente antes de arreglar a mano encima. Recupera la versión anterior desde la copia o el control de versiones, añade el caso que falló a la muestra, corrige la regla y vuelve a ejecutar desde el original.

Arreglar la salida a mano tiene una trampa: si más tarde vuelves a ejecutar el script sobre el origen, tus arreglos desaparecen. Las correcciones manuales van en el origen, o en una lista de excepciones que el script respeta, nunca solo en el resultado.

Si el daño se descubre tarde, cuando ya se ha seguido trabajando sobre el texto, no sirve restaurar sin más, porque perderías el trabajo posterior. Compara la versión anterior al script con la inmediatamente posterior para aislar qué cambió la regla, y revierte esos puntos en la versión actual uno a uno. Es tedioso, y es el mejor argumento para revisar las diferencias el mismo día.

### Automatizar en un equipo

Una macro que solo está en tu ordenador no unifica nada si otras tres personas trabajan sin ella. Cuando el proceso es compartido, decide quién ejecuta la limpieza y en qué momento. Lo más ordenado suele ser una sola pasada al recibir los originales, antes de la corrección, y avisar a los autores de qué se normalizó.

Ejecutar una sustitución masiva a mitad de una ronda de correcciones mezcla cambios mecánicos con decisiones humanas y hace ilegible el control de cambios. Si hay que hacerlo, hazlo como paso separado, con su propio registro, y con las revisiones anteriores ya resueltas.

### Macros: repetir dentro de un programa

Una **macro** es una secuencia de acciones guardada dentro de un programa, grabada o escrita. Los procesadores de texto habituales permiten grabarlas; Word usa el lenguaje VBA y LibreOffice tiene su propio entorno de macros, con varios lenguajes posibles. Google Docs permite automatizar con Apps Script, que se ejecuta en la nube con permisos sobre tu cuenta.

Grabar es la forma más fácil de empezar y produce código frágil: registra exactamente lo que hiciste, incluidas las posiciones del cursor. Si la segunda vez el documento es distinto, la macro puede actuar en el sitio equivocado. Conviene leer lo grabado y sustituir movimientos por instrucciones de buscar.

Las macros tienen un problema de seguridad que no es teórico: un documento con macros puede contener instrucciones que dañen el equipo. Por eso los programas las bloquean por defecto. No habilites macros de un archivo que no sabes de dónde viene, y no desactives la protección para que «deje de molestar». Guarda tus propias macros separadas de los manuscritos ajenos.

### Scripts: procesar archivos

Un **script** es un pequeño programa que se ejecuta fuera de tus aplicaciones. Trabaja muy bien con texto plano, como Markdown o XHTML, y mal con formatos binarios o empaquetados que no sabe abrir sin ayuda. Este es uno completo, breve y prudente:

```python
import re
import sys
from pathlib import Path

origen = Path(sys.argv[1])
destino = origen.with_name(origen.stem + "-limpio.md")

texto = origen.read_text(encoding="utf-8")
texto, finales = re.subn(r"[ \t]+$", "", texto, flags=re.M)
texto, dobles = re.subn(r"(?<=\S) {2,}(?=\S)", " ", texto)
separador = r"^(?!\*\*\*$)[ \t]*(?:\*[ \t]*){3}$"
texto, escenas = re.subn(separador, "***", texto, flags=re.M)

if destino.exists():
    sys.exit(f"Ya existe {destino}; no lo sobrescribo.")
destino.write_text(texto, encoding="utf-8")
print(f"Finales: {finales}. Dobles: {dobles}. Separadores: {escenas}.")
```

Léelo como prosa. Las tres primeras líneas cargan herramientas. Después toma el nombre del archivo que le indiques y prepara un nombre de salida distinto. Lee el texto declarando la codificación. Aplica tres reglas y cuenta cuántas veces actuó cada una. Antes de escribir, comprueba que no vaya a pisar un archivo. Al final informa.

Fíjate en dos detalles. El salto de línea de Markdown se puede expresar con dos espacios al final, así que la primera regla los borraría: si tu texto usa ese recurso, la regla está mal para ti y hay que cambiarla. Y la segunda regla solo actúa entre dos caracteres visibles, para no destruir la sangría de listas anidadas. Estas son las excepciones que la descripción previa debía capturar.

### Los conteos como alarma

El informe final no es decoración. Si esperabas una veintena de dobles espacios y aparecen cuatro mil, algo coincide de más. Si esperabas cambios en los separadores de escena y el contador marca cero, el patrón no reconoce la forma que usan. Un número inesperado obliga a mirar antes de seguir.

Mejor todavía es comparar los dos archivos. Una herramienta de diferencias, o Git como viste en su clase, muestra línea por línea lo que cambió:

```bash
git diff --no-index --word-diff relato.md relato-limpio.md
```

La opción de comparar por palabras hace visibles cambios pequeños dentro de párrafos largos.

### El ciclo seguro

![Ciclo de cinco fases: copiar, probar en una muestra, revisar las diferencias, aplicar al conjunto y registrar, con vuelta al inicio](../../../assets/diagramas/clases/25-23-2.svg)

El ciclo muestra que la prueba no es un trámite previo sino parte de la tarea: se copia, se prueba en una muestra difícil, se revisan diferencias, se aplica y se registra, y la siguiente tanda vuelve a empezar. La conclusión es que ningún script se ejecuta por primera vez sobre el único ejemplar. Deja de valer como garantía cuando los archivos nuevos traen situaciones que la muestra no tenía, y por eso se revisan los conteos cada vez.

La muestra de prueba se construye a propósito. Debe contener los casos normales y los difíciles: un verso, una lista anidada, una dirección de internet, una cifra con guion, comillas dentro de comillas. Guárdala y añade un caso cada vez que descubras un fallo. Con el tiempo se convierte en tu red de seguridad.

Una buena automatización es además **idempotente**: ejecutarla dos veces da el mismo resultado que ejecutarla una. Si cada pasada añade un espacio antes de la raya, la regla está mal formulada. Probarlo cuesta un minuto.

### Renombrar y organizar en lote

Los nombres de archivo son un buen primer territorio. Un patrón como «número de orden, apellido, título corto y versión» permite ordenar y localizar. Evita espacios, acentos y signos en los nombres, que dan problemas al pasar entre sistemas.

El script de renombrado prudente primero muestra lo que haría, sin hacerlo. A eso se le llama **ejecución en seco**. Solo cuando la lista se ve correcta se vuelve a ejecutar pidiendo el cambio real. Si dos archivos acabarían con el mismo nombre, debe detenerse.

### Encadenar pasos y orden de las reglas

Cuando varias reglas conviven, el orden importa. Si primero conviertes dos guiones seguidos en raya y después unificas los espacios alrededor de las rayas, obtienes un resultado; al revés, los guiones dobles se quedan sin ajustar. Escribe el orden y la razón.

Para la cadena de producción, basta guardar las órdenes en un archivo que las ejecute en secuencia y que se detenga si una falla: limpiar, convertir, validar. Un fallo que no detiene la cadena es peor que no automatizar, porque produce un archivo final a partir de un paso roto.

### Plantillas: prevenir en lugar de corregir

![Comparación de las tres formas de automatizar según dónde viven, qué hacen mejor y qué límite tiene cada una](../../../assets/diagramas/clases/25-23-3.svg)

La comparación distingue dos formas de actuar sobre el texto y una que actúa antes de que exista. La conclusión es que una plantilla con estilos definidos evita buena parte de la limpieza posterior. La figura deja de valer si nadie usa la plantilla: un autor puede pegar desde otro documento y traer su formato consigo.

Una **plantilla** es un documento de partida con estilos, secciones y marcadores de lugar. Para el volumen de relatos, puede tener estilos para título, autor, párrafo, primer párrafo, separador de escena y carta citada, con una página de instrucciones de diez líneas. Debe ser corta: cuanto más pida, menos se respetará.

También hay plantillas de salida: la hoja CSS del EPUB, el documento de referencia que Pandoc usa para el formato de un DOCX, el archivo de metadatos del libro. Versiónalas como cualquier otro texto.

### Código que no escribiste

Puedes encontrar scripts en foros o pedírselos a un asistente de IA. Es una manera legítima de empezar, con condiciones. Lee cada línea y pregunta qué hace cada una. Busca especialmente las que borran, mueven, sobrescriben o envían datos por la red. Si no entiendes una, no ejecutes el programa. Pruébalo en una carpeta aislada con copias.

Un asistente puede proponer un patrón que parece correcto y falla en un caso, o inventar una opción que no existe. Y si para pedir ayuda pegas párrafos de un manuscrito ajeno en un servicio externo, puedes estar rompiendo un compromiso de confidencialidad. Describe el problema con un ejemplo inventado. Registra el uso en la declaración de IA.

### Documentar para quien venga después

Una automatización sin documentación dura lo que dura tu memoria. Bastan cinco cosas: qué hace, qué no hace, cómo se ejecuta, qué requiere y un ejemplo de entrada y salida. Añade la fecha y la versión de la herramienta con la que se probó. Los comentarios dentro del código explican el porqué de una excepción, que es lo que no se puede deducir leyendo.

### Cuándo dejar de automatizar

Si mantener el script te cuesta más que hacer la tarea, o si cada libro obliga a modificarlo, quizá la tarea no era mecánica. No hay deshonra en volver a una lista de verificación. La medida es el trabajo total, con su revisión incluida.

Estima así: tiempo manual por vez multiplicado por las veces previstas, frente a tiempo de escribir, probar, revisar y mantener. No necesitas precisión; necesitas evitar gastar una tarde en ahorrar diez minutos al año. A veces compensa igual, porque la consistencia vale más que el tiempo, y entonces dilo así.

### Una nota sobre la confianza

Una automatización que lleva meses funcionando invita a no mirarla. Ese es el momento delicado. Cambia la versión del programa, llega un autor que escribe de otra manera o alguien usa la carpeta para algo que no previste, y la regla sigue ejecutándose sin protestar. Conserva el informe de conteos aunque ya te aburra, vuelve a pasar la muestra después de actualizar cualquier herramienta y revisa una vez por proyecto si la regla sigue respondiendo a una necesidad. Una regla que ya no hace falta se retira: cada paso que sobra es un sitio más donde algo puede torcerse.

Lo mismo vale para quien hereda el proceso. Antes de ejecutarlo por primera vez, debería poder leer qué hace, probarlo en la muestra y ver el resultado esperado. Si la única forma de saber qué hace un script es lanzarlo sobre un libro, todavía no está terminado.

## Ejemplo guiado

Los textos, nombres y cifras de este ejemplo son ficticios.

Bruno describe su primera tarea: unificar los separadores de escena de nueve relatos. Encontró estas formas:

```text
* * *
***
   *  *  *
—————
(línea vacía doble)
```

Escribe la regla: «una línea que contenga solo tres asteriscos, con o sin espacios, se sustituye por tres asteriscos seguidos. Las líneas de rayas y las líneas vacías dobles no se cambian automáticamente: se listan para revisarlas». Es decir, divide la tarea entre lo mecánico y lo que requiere juicio.

Construye una muestra llamada `muestra.md`:

```text
El bote tocó la orilla.

* * *

Querida Nora:

  *  *  *
Nadie contestó durante años,  ni siquiera su hermano.
—————
```

Aplica el script anterior, al que añade una lista de líneas sospechosas:

```python
for n, linea in enumerate(texto.splitlines(), 1):
    if re.fullmatch(r"\s*[—–-]{3,}\s*", linea):
        print(f"Revisar línea {n}: posible separador")
```

En la primera ejecución el informe dice: cero finales, tres dobles, dos separadores y una línea para revisar. Esperaba un solo doble espacio, el de «años,  ni». Al comparar entiende los otros dos: estaban entre los asteriscos de la segunda serie, y la regla de los espacios, que actúa antes, los redujo. No hay daño, pero el número queda explicado antes de seguir.

Conviene saber por qué la regla de separadores usa `[ \t]` y no `\s`. En un primer borrador Bruno escribió `^\s*(\*\s*){3}$` y la comparación mostró que habían desaparecido las líneas en blanco que rodeaban cada separador: `\s` incluye también los saltos de línea. En Markdown, tres asteriscos pegados al texto pueden interpretarse de otra manera. Corrigió el patrón para que solo admita espacios y tabulaciones, excluyó las líneas que ya estaban normalizadas para que no contaran como cambio y volvió a ejecutar desde el original, no desde la salida anterior.

Después comprueba la idempotencia: ejecuta el script sobre la salida. La segunda pasada informa cero cambios. Solo entonces lo aplica a copias de los nueve relatos. En el sexto, el contador de separadores marca once, cuando el cuento es de tres escenas. Abre el archivo: el autor usaba tres asteriscos como recurso dentro de un poema visual. La regla era correcta para los demás y errónea para este. Restaura la copia de ese cuento, lo excluye y lo marca para tratarlo a mano.

Su registro queda así:

> Regla 3, separadores. Aplicada a ocho relatos. Excluido el sexto: los asteriscos forman parte del poema. Líneas señaladas para juicio: cuatro; decididas con los autores.

El antes eran cinco costumbres distintas y ningún registro. El después es un criterio escrito, un código que cabe en una pantalla y una excepción documentada.

### Segundo caso: una plantilla que evita la limpieza

Para la siguiente convocatoria, Bruno cambia el orden de las cosas. En lugar de recibir lo que venga y arreglarlo después, envía a los nueve autores una plantilla de una página. El texto de instrucciones, inventado, dice:

> Escribe cada párrafo sin tabulaciones ni espacios al principio. Para cambiar de escena, deja una línea con tres asteriscos. Si tu cuento incluye una carta, usa el estilo llamado «Carta». Si algo de la disposición de tu texto es intencionado, dínoslo en el correo de envío.

La última frase es la que la experiencia anterior le enseñó: el autor del poema visual habría avisado. La plantilla no sustituye al script, que sigue ejecutándose en modo de comprobación al recibir cada original. Lo que cambia es el resultado esperado: ahora un contador distinto de cero indica que alguien no siguió la plantilla o que usó un recurso especial, y ambas cosas merecen una mirada.

Bruno anota además lo que no va a exigir. No pide que los autores configuren márgenes ni interlineado, porque eso se decide en la maqueta. Una plantilla que pide demasiado se abandona, y una abandonada no previene nada.

## Práctica

### Materiales

El texto de prueba del bloque en Markdown, un editor de texto plano, Python o el entorno de macros de tu procesador, y Git o una herramienta de comparación.

### Pasos y tiempos

**1. Inventario (15 minutos).** Anota cinco tareas repetitivas que hayas hecho en este bloque y sitúalas en la matriz.

**2. Regla (20 minutos).** Elige una del primer cuadrante. Escribe en `limpieza-documentada.md` qué busca, qué pone, dónde y qué excluye, con dos ejemplos positivos y dos negativos.

**3. Muestra (15 minutos).** Crea `muestra.md` con casos normales y difíciles.

**4. Construcción (30 minutos).** Escribe la macro o el script. Comenta cada excepción. Haz que cuente los cambios y que no sobrescriba.

**5. Prueba (20 minutos).** Ejecuta sobre la muestra, compara por palabras y corrige. Repite hasta que coincidan los ejemplos.

**6. Idempotencia y aplicación (15 minutos).** Ejecuta dos veces. Aplica a una copia del texto completo y revisa todas las diferencias.

**7. Plantilla (20 minutos).** Crea una plantilla con los estilos o marcas que habrían evitado el problema y una instrucción de diez líneas.

### Entregables

`limpieza-documentada.md`, `muestra.md`, el código, la plantilla y la comparación guardada como `diferencias.txt`.

## Ejercicios

**Ejercicio 1. Clasificar.** Sitúa en la matriz: numerar capítulos, elegir título, comprobar que cada nota tiene llamada, traducir una expresión, exportar tres formatos. Criterio: justificación por frecuencia y juicio. Pista: comprobar no es lo mismo que corregir.

**Ejercicio 2. Ejemplos negativos.** Para la regla «sustituir tres puntos por el signo de puntos suspensivos», escribe tres casos en los que no quieras el cambio. Criterio: cada caso con su razón. Pista: piensa en código, direcciones y citas de una fuente que debe transcribirse tal cual.

**Ejercicio 3. Codicia.** Explica qué encuentra `\(.*\)` en una línea con dos paréntesis y escribe una versión contenida. Solución comentada: la primera va desde el primer paréntesis que abre hasta el último que cierra; `\([^)]*\)` se detiene en el primero que cierra, y sigue sin manejar paréntesis anidados.

**Ejercicio 4. Ejecución en seco.** Diseña en frases un renombrador de imágenes. Criterio: incluye vista previa, detección de colisiones y forma de deshacer. Pista: una tabla de nombre anterior y nuevo sirve para revertir.

**Ejercicio 5. Leer código.** Toma el script de la clase y explica qué pasaría si quitas la comprobación de existencia del destino. Criterio: identificas el riesgo concreto y un escenario.

**Ejercicio 6. Señalar en lugar de cambiar.** Escribe una búsqueda que liste párrafos de más de ciento cincuenta palabras sin modificarlos. Criterio: el archivo de entrada queda idéntico. Pista: basta leer, contar y mostrar número de línea.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Palabras cambiadas dentro de otras | El patrón no delimita la palabra | Añadir límites de palabra y ejemplos negativos |
| Cambios correctos en la muestra y errores en el libro | Muestra sin casos difíciles | Ampliar la muestra con cada fallo |
| Acentos convertidos en signos extraños | Lectura o escritura sin declarar codificación | Usar UTF-8 en ambas y partir del original |
| No se puede volver atrás | Se sobrescribió el único archivo | Escribir en un archivo nuevo y usar control de versiones |
| La macro actúa en otro lugar | Grabó posiciones del cursor | Reescribirla basada en búsquedas |
| Cada pasada añade cambios | La regla no es idempotente | Reformular para que lo ya corregido no coincida |

El error más grave es ejecutar código que no se entiende sobre archivos sin copia. El segundo es confiar en el «reemplazar todo» sin mirar el número de coincidencias. Ambos se evitan con hábitos que cuestan menos de un minuto.

## Autoevaluación

**1. ¿Qué tareas son buenas candidatas a automatizarse por completo?**

<details><summary>Respuesta</summary>

Las frecuentes, mecánicas y bien entendidas, cuyos errores se detectan. Si hay juicio de por medio, conviene que la herramienta señale y la persona decida.

</details>

**2. ¿Para qué sirven los ejemplos negativos?**

<details><summary>Respuesta</summary>

Definen lo que la regla no debe tocar. Obligan a pensar en excepciones antes de que aparezcan como daños.

</details>

**3. ¿Qué significa que un script sea idempotente?**

<details><summary>Respuesta</summary>

Que aplicarlo varias veces produce el mismo resultado que aplicarlo una. Protege contra ejecuciones repetidas por descuido.

</details>

**4. ¿Qué haces si el contador da un número mucho mayor del esperado?**

<details><summary>Respuesta</summary>

No sigues. Comparas entrada y salida, identificas qué coincide de más, corriges el patrón y vuelves a ejecutar desde el original.

</details>

**5. ¿Por qué no habilitar macros de un documento recibido?**

<details><summary>Respuesta</summary>

Porque una macro es código y puede causar daños. Solo se habilita si conoces el origen y la función, y no hay motivo para hacerlo en un manuscrito común.

</details>

**6. ¿Qué aporta una plantilla que no aporta un script?**

<details><summary>Respuesta</summary>

Actúa antes: guía a quien escribe para producir material ordenado, de modo que haya menos que corregir.

</details>

**7. ¿Qué revisas en un código generado por una IA?**

<details><summary>Respuesta</summary>

Cada línea, en especial lo que borra, sobrescribe o envía datos; las opciones usadas, que pueden no existir; y su comportamiento en una muestra aislada.

</details>

**8. ¿Cuándo conviene abandonar una automatización?**

<details><summary>Respuesta</summary>

Cuando escribirla, revisarla y mantenerla cuesta más que la tarea, o cuando los casos cambian tanto que en realidad requiere juicio.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Automatización | automation | Ejecución de una tarea por una máquina según reglas explícitas |
| Macro | macro | Secuencia de acciones guardada dentro de un programa |
| Script | script | Programa breve que procesa archivos o encadena órdenes |
| Expresión regular | regular expression | Patrón que describe un conjunto de cadenas de texto |
| Plantilla | template | Documento de partida con estructura y estilos definidos |
| Ejecución en seco | dry run | Simulación que muestra los cambios sin aplicarlos |
| Idempotencia | idempotence | Propiedad de dar igual resultado al repetir la operación |
| Comparación de archivos | diff | Vista de las diferencias entre dos versiones |
| Codificación | encoding | Forma de representar caracteres como datos, por ejemplo UTF-8 |

## Evidencia y criterio de aceptación

El artefacto es `limpieza-documentada.md` con el código, la muestra, la plantilla y las diferencias. Lista de verificación:

- La regla está escrita con alcance, excepciones y ejemplos de ambos signos.
- El código no sobrescribe el original y cuenta los cambios.
- Se probó en una muestra con casos difíciles.
- Se revisaron las diferencias y se comprobó la idempotencia.
- Las excepciones halladas están documentadas.
- Consta la versión de la herramienta y el uso de IA, si lo hubo.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Código sin explicar, aplicado al original o sin prueba |
| Suficiente | Regla descrita, prueba en copia y cambios revisados |
| Sólido | Muestra ampliada con fallos, idempotente, documentada y con plantilla preventiva |

## Límites

No es un curso de programación ni cubre la automatización de maquetación dentro de programas profesionales, las integraciones entre servicios en línea ni el procesamiento de grandes catálogos. Las macros dependen del programa y de su versión, y las expresiones regulares tienen variantes.

Las reglas ortotipográficas que automatices dependen de la norma y del libro de estilo que adoptes; no todas las editoriales deciden igual. Nunca automatices cambios de sentido sobre texto de otra persona sin acuerdo: la autoría se respeta y las correcciones se hacen visibles. Si usas IA, declara el uso, revisa el código y no subas textos confidenciales. Una plantilla accesible, con estilos reales y lengua declarada, ayuda a que el libro final también lo sea.

### Preguntas frecuentes

**¿Debo aprender a programar para editar libros?** No es obligatorio. Saber describir reglas y leer un script corto ya te permite colaborar con quien lo escriba.

**¿Sirve con archivos de Word?** Un script que procesa texto plano no abre directamente un documento de Word. Puedes usar macros dentro del procesador o convertir antes, revisando lo que se pierde.

## Fuentes

- Documentación oficial de Python, módulos `re` y `pathlib`: respalda las funciones usadas en los ejemplos (oficial; verificada: https://docs.python.org/3/library/re.html , https://docs.python.org/3/library/pathlib.html; consultada el 2026-12-25).
- Documentación oficial de Microsoft sobre macros y VBA en Word: respalda el funcionamiento y las precauciones de las macros (oficial; verificada: https://learn.microsoft.com/en-us/office/vba/library-reference/concepts/getting-started-with-vba-in-office , https://support.microsoft.com/en-us/office/vba/enable-or-disable-macros-in-microsoft-365-files; consultada el 2026-12-25).
- Documentación oficial de LibreOffice sobre macros: respalda su entorno de automatización (oficial; verificada: https://help.libreoffice.org/latest/en-US/text/sbasic/shared/main0601.html; consultada el 2026-12-25).
- Documentación oficial de Pandoc: respalda el uso de plantillas y documentos de referencia (oficial; verificada: https://pandoc.org/MANUAL.html; consultada el 2026-12-25).
- Jeffrey E. F. Friedl, Mastering Regular Expressions: respalda el comportamiento de los patrones y la codicia (ficha confirmada: https://lccn.loc.gov/2007272426; consultada el 2026-12-25; contenido no consultado).

## Conexiones y siguiente paso

Se apoya en Word y estilos, porque los estilos son lo que una macro puede reconocer; en Pandoc y conversión de formatos; y en Control de versiones con Git para textos, que hace visible cada cambio. Anticipa la parte sobre inteligencia artificial aplicada al ecosistema editorial.

Con tus archivos limpios y bien nombrados, aparece la pregunta de escala: qué pasa cuando son cientos, con portadas, contratos y versiones de muchos libros. La siguiente clase, Sistemas de gestión editorial y DAM, trata cómo guardarlos para poder encontrarlos.

---

<div align="center">

**[← Clase 25.22](../../25/22/README.md) · [📘 Bloque 25](../../../partes/25-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 25.24 →](../../25/24/README.md)**

[⏮ Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [Bloque 26 ⏭](../../../partes/26-tipografia-diseno-y-produccion-fisica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
