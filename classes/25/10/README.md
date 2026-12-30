<div align="center">

# 📗 Clase 25.10 — Control de versiones con Git para textos

**Bloque 25 · Software y producción editorial · clase 10 de 29**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 25.09](../../25/09/README.md) · [📘 Bloque 25](../../../partes/25-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 25.11 →](../../25/11/README.md)**

[⏮ Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [Bloque 26 ⏭](../../../partes/26-tipografia-diseno-y-produccion-fisica.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Jefe/a de proyectos editoriales](../../../roles/jefe-proyectos-editoriales.md) · [Diseñador/a editorial y maquetador/a](../../../roles/disenador-editorial-maquetador.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Director/a de audiolibro y productor/a de audio](../../../roles/director-produccion-audio.md)

## Antes de empezar

Traes de «Markdown» la idea de un texto plano que cualquier programa puede leer, y el hábito opcional de poner una frase por línea. De «Pandoc y conversión de formatos», la de una receta escrita que se puede repetir. De «LaTeX», un proyecto formado por varios archivos que cambian a menudo. Con todo eso ya tienes el terreno preparado para la herramienta de esta clase.

Git es un sistema de control de versiones: un programa que registra, cuando tú se lo pides, el estado de un conjunto de archivos, junto con un mensaje que explica el cambio, y que permite volver a cualquiera de esos estados, compararlos y trabajar en líneas paralelas. Lo creó Linus Torvalds para desarrollar el núcleo del sistema Linux. Es libre y gratuito. Su vocabulario viene de la programación, pero el problema que resuelve es el de cualquiera que escribe: saber qué cambió, cuándo y por qué.

El caso conductor es ficticio. Segismundo Arrieta reescribe el segundo capítulo de sus memorias de oficio como encuadernador. Tiene archivos llamados «cap2.md», «cap2_bueno.md», «cap2_bueno_final.md» y «cap2_final_ahora_si.md». No sabe cuál es cuál. Quiere además probar contar el capítulo en presente sin perder la versión en pasado.

Vas a producir un repositorio de un capítulo con cinco cambios descritos y una rama fusionada.

## Resultados de aprendizaje

Al finalizar podrás:

1. Explicar qué es un repositorio, una confirmación, una rama y una fusión con tus propias palabras.
2. Iniciar un repositorio y registrar cambios pequeños con mensajes que digan la razón.
3. Consultar el historial y leer las diferencias entre dos estados, incluso dentro de una línea.
4. Recuperar una versión anterior sin destruir el trabajo posterior.
5. Probar una reescritura en una rama y fusionarla o descartarla, resolviendo un conflicto.
6. Reconocer los límites con archivos binarios, privacidad e historial, y distinguir Git de una copia de seguridad.

## Por qué importa

El problema auténtico es el miedo a cambiar. Quien no puede volver atrás, o no confía en poder hacerlo, edita con timidez: añade en lugar de quitar, conserva párrafos muertos, duplica archivos. El resultado son carpetas indescifrables y textos hinchados.

Cuando cada estado importante queda registrado, puedes borrar media página sin ansiedad. Además, el historial con mensajes es una memoria de decisiones: por qué quitaste un personaje, cuándo cambió una fecha, qué pidió la correctora. Esa memoria es útil para ti y para cualquiera que herede el proyecto.

| Tema | Mecanismo | Por qué importa |
|---|---|---|
| Repositorio | Carpeta con su historia | El proyecto y su memoria viajan juntos |
| Confirmación | Estado registrado con mensaje | Puntos a los que volver |
| Diferencias | Comparación línea a línea | Ves exactamente qué cambió |
| Rama | Línea paralela de trabajo | Experimentas sin tocar la versión estable |
| Fusión | Unión de dos líneas | Integra lo que vale |
| Límites | Binarios, historia persistente | Evita expectativas falsas y filtraciones |

## La idea, paso a paso

### Qué guarda Git y qué no

Un repositorio es una carpeta de trabajo más una subcarpeta oculta, llamada `.git`, donde Git almacena la historia. Tus archivos siguen siendo archivos corrientes: los abres y editas como siempre. Git no vigila cada tecla ni guarda solo. Registra el estado cuando tú ejecutas la orden de confirmar.

Esa es la primera diferencia con el historial automático de un documento en línea. Allí las versiones se crean solas y son muchas y anónimas en intención. Aquí son pocas, deliberadas y explicadas. A cambio, si no confirmas, no hay nada que recuperar: lo escrito y perdido entre dos confirmaciones no está en la historia.

Borrar la carpeta `.git` borra toda la historia y deja los archivos actuales. Por eso hay que tratarla como parte del proyecto y no tocar su interior a mano.

### Pensar en instantáneas

Una imagen ayuda a no perderse. Cada confirmación es como una fotografía del conjunto de archivos, tomada cuando tú pulsas el botón, con una nota escrita al dorso. Las fotografías se encadenan: cada una sabe cuál vino antes. Volver atrás es mirar una fotografía antigua; no obliga a tirar las posteriores.

Git aprovecha que entre una foto y otra casi todo suele ser igual, y no guarda copias redundantes de lo que no cambió. Para ti la consecuencia es que confirmar a menudo cuesta poco espacio cuando se trata de texto. No tienes que ahorrar confirmaciones como si fueran carretes.

La imagen tiene un límite. Una fotografía registra un instante, no el camino. Si entre dos confirmaciones probaste tres redacciones y las borraste, ninguna quedó. Cuando dudes de si querrás recuperar algo, confirma antes de quitarlo, aunque el mensaje sea «estado previo a recortar la escena del mercado».

### Instalación y presentación

Instala Git desde su sitio oficial o con el gestor de paquetes de tu sistema, y comprueba la versión.

```text
git --version
git config --global user.name "Nombre que firmará"
git config --global user.email "correo@example.org"
```

Las dos órdenes de configuración indican quién firma cada cambio. Ten presente que esos datos quedan escritos en cada confirmación y viajan con el repositorio. Si vas a publicarlo, decide qué nombre y qué correo quieres que se vean; no hace falta que sean los personales, y es difícil retirarlos después.

Hay aplicaciones con ventanas que hacen lo mismo que las órdenes. Puedes usarlas. Aquí se explican las órdenes porque muestran con claridad los conceptos, que son los mismos en cualquier interfaz.

### Iniciar y mirar

Dentro de la carpeta del capítulo:

```text
git init
git status
```

La primera orden crea el repositorio. La segunda es la que más usarás: dice en qué rama estás, qué archivos cambiaron, cuáles están preparados y cuáles Git todavía no conoce. Cuando dudes, pide el estado. No modifica nada.

Un archivo nuevo aparece como no seguido. Git no lo registrará hasta que se lo pidas. Esto es intencionado: en una carpeta suele haber cosas que no deben entrar en la historia.

### Preparar y confirmar

El registro se hace en dos tiempos. Primero eliges qué cambios formarán parte, con la orden de añadir. Después los confirmas con un mensaje.

```text
git add capitulo2.md
git commit -m "Primera versión completa del capítulo 2"
```

![Cuatro pasos que muestran cómo un cambio pasa de la carpeta de trabajo al área de preparación y de ahí al historial del repositorio](../../../assets/diagramas/clases/25-10-1.svg)

La figura muestra los tres lugares por los que pasa un cambio: la carpeta, el área de preparación y el historial. El área intermedia parece un estorbo hasta que la necesitas. Si en una tarde corregiste erratas y además reescribiste un párrafo, puedes confirmar cada cosa por separado, y así después puedes deshacer una sin la otra. El esquema no muestra los repositorios remotos, que son un cuarto lugar y se tratan más abajo.

Un detalle que confunde: lo que se confirma es lo preparado en el momento de añadir. Si sigues editando después de `git add`, esos cambios nuevos no entran a menos que vuelvas a añadir.

### Mensajes que sirven

El mensaje es lo que leerás dentro de seis meses. Debe decir qué cambió y, sobre todo, por qué. Compara «cambios» con «Quito la anécdota del tren: repetía la idea del párrafo anterior». El segundo te permite decidir si quieres recuperar esa anécdota.

Una forma práctica: una primera línea breve que resume, y si hace falta, una línea en blanco y varias con la explicación. Confirma cambios que tengan una sola intención. Si el mensaje necesita la palabra «y» tres veces, probablemente eran tres confirmaciones.

No confirmes a cada frase ni una vez al mes. Un buen momento es cuando terminas algo que podrías querer deshacer por separado: una escena, una ronda de erratas, la incorporación de las notas de alguien.

### El historial

```text
git log --oneline
```

Muestra una línea por confirmación, con un identificador abreviado y el mensaje, de la más reciente a la más antigua. El identificador es una secuencia de letras y números calculada a partir del contenido; sirve para señalar ese punto exacto.

Puedes pedir la historia de un solo archivo, buscar en los mensajes o ver quién tocó cada línea por última vez con la orden `git blame`. A pesar del nombre, que suena acusador, es útil para recordar cuándo entró una frase y con qué explicación.

Para los hitos conviene poner una etiqueta, que es un nombre fijo para una confirmación: «enviado-a-correctora», «version-impresa-1».

```text
git tag enviado-a-correctora
```

### Nombres de archivo dentro del repositorio

Con Git desaparece la necesidad de codificar la historia en el nombre. «capitulo2_bueno_final_v3» intenta decir cuál es la versión vigente y por qué; el historial lo dice mejor. Dentro del repositorio, cada cosa tiene un solo archivo con un nombre estable y descriptivo, por ejemplo «02-el-taller.md». Las versiones viven en las confirmaciones y los hitos en las etiquetas.

Renombrar es posible y Git suele reconocer que se trata del mismo contenido. Aun así, hazlo en una confirmación propia, sin cambios de texto a la vez, y la historia se seguirá con claridad. Si mueves capítulos enteros a otra carpeta y además los reescribes en la misma confirmación, el programa puede interpretarlo como un archivo borrado y otro nuevo.

La numeración al principio del nombre ayuda a ordenar, pero te obligará a renombrar al insertar un capítulo. Numerar de diez en diez deja huecos. Otra posibilidad es no numerar y declarar el orden en la receta de conversión.

### Leer diferencias

```text
git diff
git diff --word-diff
```

La primera orden compara lo que tienes en la carpeta con lo preparado. Muestra líneas quitadas y añadidas. Con prosa eso puede ser frustrante: si un párrafo entero es una sola línea y cambiaste una coma, verás el párrafo entero quitado y vuelto a poner. La segunda orden marca las palabras que cambiaron dentro de la línea.

La otra solución es la de la frase por línea. Cada frase en su propia línea del archivo hace que las diferencias señalen la frase tocada, sin que el texto convertido cambie, porque las líneas seguidas forman el mismo párrafo. Si empiezas un proyecto nuevo, adopta la costumbre desde el primer día; cambiarla a mitad genera una confirmación enorme que tapa todo lo demás.

Para comparar dos puntos de la historia se indican sus identificadores o etiquetas. Para ver los cambios ya preparados, existe la opción `--staged`.

Las tildes en nombres de archivo y la diferencia de finales de línea entre sistemas pueden producir avisos o diferencias fantasma. Nombres simples y una configuración acordada de finales de línea, que se puede declarar en un archivo del repositorio llamado `.gitattributes`, evitan la mayoría.

### Volver atrás sin destruir

Aquí hay que distinguir intenciones. Si has editado un archivo y quieres descartar esos cambios aún sin confirmar:

```text
git restore capitulo2.md
```

Esta orden elimina trabajo que no está en la historia y no se puede recuperar desde Git. Úsala con la misma atención que un borrado.

Si quieres mirar o recuperar el contenido de un archivo tal como estaba en una confirmación anterior:

```text
git show IDENTIFICADOR:capitulo2.md > copia.md
```

Así obtienes una copia aparte para comparar o copiar un párrafo, sin alterar nada más.

Si quieres deshacer lo que hizo una confirmación concreta, la orden de revertir crea una nueva confirmación que aplica el cambio contrario.

```text
git revert IDENTIFICADOR
```

La historia conserva ambas: lo que se hizo y que se deshizo. Hay órdenes que reescriben la historia. Son potentes y peligrosas, sobre todo cuando el repositorio se comparte. Mientras aprendes, no las necesitas.

### Ramas: probar sin miedo

Una rama es una línea de trabajo con nombre. La principal suele llamarse `main`. Al crear otra, partes del estado actual y lo que confirmes allí no afecta a la principal.

```text
git switch -c presente
```

Ahora estás en la rama «presente». Reescribe, confirma. Cuando vuelvas a la principal, los archivos de la carpeta cambian y muestran la versión en pasado.

```text
git switch main
```

La primera vez impresiona ver cómo el texto «desaparece». No desaparece: está en la otra rama. Antes de cambiar de rama, confirma o aparta tus cambios, para no mezclarlos.

![Ciclo de cinco pasos para crear una rama, reescribir, comparar con la línea principal, decidir entre fusionar o descartar y limpiar](../../../assets/diagramas/clases/25-10-2.svg)

El ciclo muestra el uso sensato de una rama: nace con un propósito y termina con una decisión. Comparar leyendo de corrido es el paso que se suele saltar; las líneas cambiadas no dicen si el capítulo mejoró. El ciclo no sirve para líneas que deben vivir separadas mucho tiempo, como una adaptación para otro público; ahí conviene pensar si no son en realidad dos textos.

### Fusionar y resolver conflictos

Para traer a la principal lo hecho en la rama:

```text
git switch main
git merge presente
```

Si las dos ramas tocaron partes distintas, Git las une solo. Si ambas cambiaron las mismas líneas, no puede decidir y marca un conflicto. En el archivo aparecen las dos versiones, separadas por marcas.

```text
<<<<<<< HEAD
Aprendí a coser cuadernillos en el taller de mi tío.
=======
Aprendo a coser cuadernillos en el taller de mi tío.
>>>>>>> presente
```

La parte de arriba es la versión de la rama actual; la de abajo, la que intentas traer. Resolver significa editar el archivo para dejar el texto que quieres, que puede ser una de las dos, una mezcla o algo nuevo, y borrar las tres líneas de marcas. Después se añade y se confirma.

```text
git add capitulo2.md
git commit -m "Fusiono la prueba en presente en el primer tramo"
```

Un conflicto no es un error: es el sistema pidiendo una decisión humana. Si te agobias, puedes cancelar la fusión con `git merge --abort` y volver al estado anterior.

Ojo con un caso traicionero. Git puede fusionar sin conflicto dos cambios que, juntos, no tienen sentido: en una rama cambiaste el nombre del tío y en otra añadiste un párrafo que usa el nombre antiguo. No tocaron las mismas líneas, así que se unen sin queja. Después de fusionar, lee el resultado.

### Ramas con propósito

Crear ramas es barato, y por eso conviene disciplina. Una rama debería responder a una pregunta: «¿funciona en presente?», «¿qué pasa si el tío no aparece hasta el final?», «ronda de la correctora». Ponle un nombre que la recuerde. Una rama llamada «prueba» no dirá nada dentro de un mes.

Para saber qué ramas existen y en cuál estás, `git branch` las lista y marca la actual. Para borrar una ya integrada, `git branch -d` seguido del nombre. Esa orden se niega a borrar una rama cuyos cambios no estén unidos a otra, y esa negativa es una protección. La variante que fuerza el borrado existe y conviene dejarla para cuando estés seguro de lo que descartas.

No todo experimento merece fusión. Si la prueba no funcionó, anota en unas líneas lo que aprendiste: «el presente cansa en las explicaciones técnicas». Esa nota puede ahorrarte repetir el mismo ensayo en el capítulo cinco. Y a veces de una rama descartada quieres rescatar un solo párrafo: puedes mostrar el archivo tal como estaba allí, igual que harías con una confirmación antigua, y copiar lo que te interesa.

Trabajar con muchas ramas abiertas del mismo capítulo es mala señal. Cuanto más tiempo pasan separadas, más difícil es unirlas, porque cada una sigue cambiando. Decide pronto.

### Qué dejar fuera

Un archivo llamado `.gitignore` lista lo que Git debe ignorar: salidas generadas, archivos temporales, carpetas privadas.

```text
salida/
*.aux
*.log
notas-privadas/
```

La regla general es versionar las fuentes y no lo que se puede regenerar. El PDF que produces desde Markdown no hace falta guardarlo en cada confirmación; la receta sí. Las entregas publicadas puedes conservarlas aparte.

El archivo de exclusiones solo afecta a lo que aún no está en la historia. Si ya confirmaste un archivo, ignorarlo después no lo borra de las confirmaciones pasadas.

### Archivos binarios

Git sirve para texto. Con un documento de procesador, una imagen o un PDF puede guardar versiones, pero no puede mostrarte qué cambió en términos legibles ni fusionar dos variantes. Ante un conflicto habrá que elegir una entera. Además, cada versión de un binario grande ocupa espacio y el repositorio engorda.

Existe una extensión pensada para archivos grandes, conocida como Git LFS, que requiere instalación y, en servicios alojados, está sujeta a condiciones que cambian y que no se consultaron para esta versión. Para un libro, muchas veces basta con guardar las imágenes definitivas una sola vez y mantener los originales pesados fuera del repositorio, con su copia de seguridad.

Si tu flujo obliga a trabajar en documentos de procesador, el control de cambios del propio programa te dará más que Git. Puedes combinar ambos: Git para las fuentes en texto y una carpeta de entregas para lo demás.

### Remotos y colaboración

Un repositorio remoto es otra copia, habitualmente en un servidor o en un servicio de alojamiento, con la que sincronizas el tuyo mediante las órdenes de enviar (`push`) y traer (`pull`). Sirve para colaborar y para tener la historia en otro sitio.

Antes de crear uno, decide si es privado o público. Publicar un manuscrito inédito en un repositorio público lo expone a cualquiera y puede tener consecuencias en concursos o contratos que exigen que la obra no se haya difundido; revisa esas condiciones. Las reglas, los límites y los precios de cada servicio cambian: léelos en la fuente oficial y anota la fecha.

Colaborar con Git exige que las dos personas lo usen. Si tu correctora no quiere, no la obligues: envíale un documento, incorpora sus cambios y confirma con un mensaje que lo diga.

### La ronda con la correctora

Un caso frecuente muestra cómo encajan las piezas. Antes de enviar el capítulo, confirmas y pones una etiqueta que diga «enviado». La correctora trabaja en un documento de procesador que generaste desde tu fuente. Mientras ella corrige, tú no tocas ese capítulo, o si lo haces, lo haces sabiendo que tendrás que conciliarlo.

Cuando vuelve su documento, revisas sus propuestas en el procesador y trasladas a la fuente las que aceptas. Confirmas con un mensaje como «Incorporo corrección de la primera ronda; rechazo el cambio de "cuadernillo" por "pliego" porque en el texto no son lo mismo». Ese mensaje es oro cuando en la segunda ronda reaparece la misma propuesta.

Guarda el documento que ella devolvió en una carpeta de entregas, fuera del repositorio o dentro si pesa poco, como testimonio. Y si prefieres trabajar con una rama, crea una para la ronda a partir de la etiqueta «enviado», aplica allí las correcciones y fusiona con la principal: los cambios que hiciste entretanto y los de ella se unirán, y los choques saldrán como conflictos que decides tú.

### Git no es una copia de seguridad

![Tres columnas que comparan control de versiones, sincronización en la nube y copia de seguridad según lo que protege cada una](../../../assets/diagramas/clases/25-10-3.svg)

La comparación separa tres protecciones que se confunden. Un repositorio solo en tu ordenador desaparece con el ordenador. Una carpeta sincronizada replica también un borrado. Y una copia separada no explica por qué cambió nada. Las tres se complementan. La figura no detalla cuántas copias hacer ni dónde; eso se estudia en «Copias de seguridad y gestión de archivos».

Además, no pongas sin pensar un repositorio dentro de una carpeta que se sincroniza mientras trabajas: la subcarpeta interna tiene muchos archivos pequeños y una sincronización a medias puede dañarla. Si quieres la historia en la nube, usa un remoto.

### La historia recuerda

Lo que confirmaste sigue en la historia aunque lo borres después. Si en una confirmación temprana incluiste el nombre real de una persona, una carta privada o una contraseña, cualquiera con el repositorio puede encontrarlo. Quitarlo exige reescribir la historia, con órdenes avanzadas, y no alcanza las copias que otros ya tengan.

Por eso la prevención es la única defensa cómoda: revisa el estado y las diferencias antes de confirmar, y no metas en el repositorio lo que no quieras conservar. Si se te escapó una credencial, cámbiala de inmediato; borrarla del archivo no basta.

### Un libro entero en un repositorio

Cuando el proyecto crece, conviene una estructura que se entienda de un vistazo: una carpeta para los capítulos, otra para las imágenes definitivas, otra para las recetas de conversión y un archivo de presentación que diga qué es cada cosa. Ese archivo, que por costumbre se llama README, es el primer lugar que mirará quien herede el trabajo, incluido tu yo futuro. Unas líneas bastan: cómo se genera el libro, qué convenciones sigue el texto, qué etiquetas marcan las entregas y qué queda deliberadamente fuera.

Un repositorio para todo el libro permite que una decisión que afecta a varios capítulos, como cambiar el nombre de un personaje, quede en una sola confirmación. Un repositorio por capítulo lo haría imposible y multiplicaría las tareas. Para proyectos distintos, en cambio, usa repositorios distintos, porque sus historias y sus permisos no tienen por qué coincidir: quizá quieras compartir un libro con un colaborador sin enseñarle el otro.

Antes de dar el proyecto por organizado, haz la prueba de la llegada. Copia el repositorio a otra carpeta, como si fueras otra persona, y sigue solo lo que dice el archivo de presentación. Si consigues regenerar el libro, está bien explicado. Si tienes que recordar algo que no está escrito, escríbelo y confirma.

## Ejemplo guiado

El material es ficticio.

### De cuatro archivos a una historia

Segismundo crea la carpeta «memorias», copia dentro solo la versión que considera más completa y la renombra «capitulo2.md». Guarda las otras tres en una carpeta fuera del repositorio. Ejecuta `git init`, escribe un `.gitignore` con la carpeta de salidas y confirma: «Punto de partida: versión más completa del capítulo 2».

Cinco cambios, cinco confirmaciones:

| Nº | Cambio | Mensaje |
|---|---|---|
| 1 | Una frase por línea | Reparto en una frase por línea; no cambia el texto |
| 2 | Erratas | Corrijo tildes y concordancias de la primera parte |
| 3 | Quitar anécdota | Quito el viaje en tren: desviaba del taller |
| 4 | Fecha | Sustituyo «1974» por «a mediados de los setenta»: no puedo comprobar el año |
| 5 | Ampliar oficio | Explico cómo se cose un cuadernillo para quien nunca lo vio |

El cambio 1 va solo y primero, para que las diferencias posteriores sean legibles.

### La prueba en presente

Crea la rama «presente» y reescribe el arranque. Antes:

> El taller olía a cola. Mi tío me sentaba en un banco demasiado alto y yo no llegaba al suelo con los pies.

Después, en la rama:

> El taller huele a cola. Mi tío me sienta en un banco demasiado alto y los pies no me llegan al suelo.

Confirma. Vuelve a `main` y, por separado, corrige en la versión en pasado «un banco demasiado alto» por «el banco del aprendiz», y confirma también. Lee las dos de corrido. El presente funciona en el primer recuerdo y cansa en la parte explicativa. Decide fusionar y conservar el presente solo en la apertura.

Al fusionar aparece un conflicto en la segunda frase. Lo resuelve con una mezcla: «Mi tío me sienta en el banco del aprendiz y los pies no me llegan al suelo». Borra las marcas, lee el párrafo completo, encuentra un verbo que quedó en pasado y debía ir en presente, lo corrige y confirma. Borra la rama «presente», ya integrada, y pone la etiqueta «capitulo2-revisado».

Con la orden de historial ve ocho líneas que cuentan lo que pasó. Los archivos «final_ahora_si» ya no le hacen falta, aunque conserva la copia externa una temporada.

### Leer el historial como editor

Terminada la sesión, Segismundo pide el historial con dibujo de ramas y lo lee como si fuera de otra persona. Encuentra que la confirmación cuatro, la de la fecha, es la que más le importa: cambió un dato por una formulación prudente. Comprueba si el año aparece en otro sitio y lo halla en el pie de una foto. Lo corrige y confirma con una referencia a la decisión anterior.

Esa lectura es una revisión distinta de la del texto. El texto muestra cómo quedó; el historial muestra qué se decidió. Sirve para detectar decisiones aplicadas a medias, como un nombre cambiado en un capítulo y no en los otros, o una escena eliminada a la que alguien sigue aludiendo. Buscar en todos los archivos la palabra afectada después de cada decisión de este tipo lleva un minuto.

También le enseña algo sobre su forma de trabajar. Dos confirmaciones mezclaban erratas con cambios de fondo porque las hizo al final de un día largo. Decide confirmar las erratas en el momento en que termina de corregirlas, sin esperar.

## Práctica

**Materiales:** Git instalado (anota la versión), un editor de texto plano y un capítulo propio de al menos ochocientas palabras en Markdown o texto plano. Trabaja sobre una copia.

**Tiempo orientativo:** dos horas y media.

1. **Preparación (15 minutos).** Copia el capítulo a una carpeta nueva. Configura el nombre y correo que quieras ver en la historia.
2. **Inicio (10 minutos).** Inicia el repositorio, crea `.gitignore` y confirma el punto de partida.
3. **Cinco cambios (50 minutos).** Haz cinco cambios de una sola intención cada uno. Antes de confirmar, mira `git status` y `git diff --word-diff`.
4. **Recuperar (15 minutos).** Extrae a un archivo aparte la primera versión y revierte una confirmación.
5. **Rama (30 minutos).** Prueba una reescritura, confirma en la rama, cambia algo en la principal sobre las mismas líneas y fusiona. Resuelve el conflicto.
6. **Lectura final (10 minutos).** Lee el capítulo completo y comprueba la coherencia.
7. **Informe (10 minutos).** Guarda la salida del historial y escribe qué decidiste y por qué.

**Entregables:** la carpeta del repositorio comprimida (incluida la subcarpeta oculta), «historial.txt» obtenido con `git log --oneline --graph` y «decisiones.md». Antes de compartir, comprueba que no hay datos que no quieras entregar.

## Ejercicios

**1. Mensajes.** Reescribe «arreglos», «más cambios» y «ok». *Criterio de aceptación:* cada uno dice qué cambió y por qué, de modo que puedas decidir si deshacerlo. *Pista:* completa la frase «Con este cambio, el texto ahora…».

**2. Separar intenciones.** Tienes erratas y una escena nueva en el mismo archivo sin confirmar. *Criterio:* logras dos confirmaciones. *Solución comentada:* existe la opción de preparar por fragmentos, `git add -p`, que pregunta trozo a trozo; con una frase por línea los fragmentos se separan mejor.

**3. Recuperar un párrafo.** Borraste un párrafo hace tres confirmaciones. *Criterio:* lo devuelves sin perder lo hecho después. *Pista:* muestra la versión antigua en un archivo aparte y copia solo el párrafo.

**4. Conflicto.** Provoca uno y resuélvelo con una tercera redacción. *Criterio:* no quedan marcas y la confirmación explica la decisión. *Solución:* busca en el archivo las secuencias de ángulos y signos de igual antes de confirmar.

**5. Fusión sin conflicto pero incoherente.** Construye un ejemplo en que la unión sea automática y el texto quede contradictorio. *Criterio:* explicas cómo lo detectarías. *Pista:* cambia un nombre en una rama y añade en otra una mención.

**6. Decidir.** Un libro ilustrado cuyo manuscrito es un documento de procesador con fotos. ¿Recomendarías Git? *Criterio:* distingues qué ganarías y qué no. *Solución comentada:* guardaría versiones pero sin diferencias legibles ni fusión; el control de cambios y una buena política de nombres y copias sirven más.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
|---|---|---|
| No hay versión de ayer | No se confirmó | Confirmar al cerrar cada unidad de trabajo |
| El historial no dice nada | Mensajes genéricos | Escribir la razón del cambio |
| Todo el párrafo aparece cambiado | Párrafo en una sola línea | Usar diferencias por palabras o una frase por línea |
| Marcas extrañas en el libro | Conflicto sin resolver del todo | Buscar las marcas antes de confirmar y convertir |
| Falta un archivo en la historia | No se añadió o está ignorado | Revisar el estado y las exclusiones |
| El repositorio pesa demasiado | Binarios grandes versionados | Dejarlos fuera o usar la extensión para archivos grandes |
| Dato privado en la historia | Se confirmó sin mirar | Prevenir; cambiar credenciales y pedir ayuda para limpiar |

El error más peligroso es usar sin entender órdenes destructivas copiadas de una respuesta rápida. Ante la duda, copia la carpeta entera antes de probar. El segundo es creer que confirmar es respaldar. El tercero es fusionar y no releer.

## Autoevaluación

**1. ¿Qué es una confirmación?**

<details><summary>Respuesta</summary>

Un registro del estado de los archivos preparados, con autor, fecha y mensaje, al que se puede volver o con el que se puede comparar.

</details>

**2. ¿Para qué sirve el área de preparación?**

<details><summary>Respuesta</summary>

Para elegir qué cambios entran en la próxima confirmación y poder separar intenciones distintas.

</details>

**3. ¿Qué diferencia hay entre descartar cambios y revertir una confirmación?**

<details><summary>Respuesta</summary>

Descartar borra ediciones que no están en la historia y no se recuperan desde Git. Revertir crea una nueva confirmación que deshace una anterior, conservando ambas.

</details>

**4. ¿Qué significa un conflicto?**

<details><summary>Respuesta</summary>

Que las dos líneas de trabajo cambiaron las mismas líneas y una persona debe decidir el texto final.

</details>

**5. ¿Una fusión sin conflictos garantiza coherencia?**

<details><summary>Respuesta</summary>

No. Cambios en lugares distintos pueden contradecirse. Hay que releer.

</details>

**6. ¿Por qué es limitado con documentos de procesador?**

<details><summary>Respuesta</summary>

Porque son archivos empaquetados: Git los versiona pero no muestra diferencias legibles ni puede fusionarlos.

</details>

**7. Borraste una carta privada y confirmaste. ¿Desapareció?**

<details><summary>Respuesta</summary>

No. Sigue en las confirmaciones anteriores. Retirarla exige reescribir la historia y no alcanza copias ajenas.

</details>

**8. ¿Basta un repositorio local para proteger el manuscrito?**

<details><summary>Respuesta</summary>

No. Si falla el equipo se pierde todo. Hace falta una copia separada o un remoto, y comprobar que se puede restaurar.

</details>

## Glosario

| Término | Inglés | Definición |
|---|---|---|
| Repositorio | repository | Carpeta de proyecto junto con su historia registrada |
| Confirmación | commit | Estado registrado con un mensaje |
| Área de preparación | staging area | Conjunto de cambios elegidos para la próxima confirmación |
| Diferencia | diff | Comparación entre dos estados de un archivo |
| Rama | branch | Línea de trabajo con nombre |
| Fusión | merge | Unión de los cambios de una rama en otra |
| Conflicto | merge conflict | Cambios que el programa no puede unir sin decisión humana |
| Remoto | remote | Copia del repositorio en otro lugar con la que se sincroniza |
| Etiqueta | tag | Nombre fijo para una confirmación importante |
| Archivo binario | binary file | Archivo que no es texto legible y no se compara línea a línea |

## Evidencia y criterio de aceptación

El artefacto es un repositorio de un capítulo con cinco cambios descritos y una rama fusionada.

**Lista de verificación:**

- Punto de partida y al menos cinco confirmaciones con mensajes que explican la razón.
- Cada confirmación tiene una sola intención.
- Una rama creada, con cambios, y fusionada.
- El conflicto, si lo hubo, resuelto sin marcas residuales.
- Archivo de exclusiones pertinente.
- Sin datos privados ni credenciales en la historia.
- Informe de decisiones.

| Nivel | Descripción |
|---|---|
| Insuficiente | Menos de cinco cambios o mensajes sin contenido |
| Suficiente | Historia legible y rama fusionada |
| Sólido | Además, recupera una versión, revierte un cambio y justifica qué queda fuera del control de versiones |

## Límites

La clase no cubre la reescritura de historia, el trabajo en equipo con revisiones formales ni los flujos propios del desarrollo de programas. Las órdenes mostradas son de uso corriente, pero el comportamiento y los mensajes varían entre versiones y sistemas.

Git no juzga la calidad de un cambio ni sustituye la corrección profesional. Tampoco prueba por sí solo la autoría ante terceros: las fechas y nombres los fija la configuración de cada equipo. Si la prueba de autoría te preocupa, infórmate sobre los mecanismos de tu país; depende de la ley aplicable y esto no es asesoría legal.

Si un asistente de IA te propone órdenes, pregunta qué hace cada una antes de ejecutarla y prueba en una copia. Declara su uso cuando intervenga en el texto. En cuanto a derechos, meter en un repositorio material ajeno y compartirlo equivale a distribuirlo. En accesibilidad, las diferencias coloreadas no bastan para quien no distingue colores: las marcas de texto de la comparación por palabras ayudan.

### Preguntas frecuentes

**¿Necesito una cuenta en algún servicio?** No. Git funciona entero en tu ordenador.

**¿Puedo usarlo con Scrivener?** El proyecto es una carpeta con muchos archivos internos; las diferencias serían poco legibles. Es más útil con fuentes en texto plano o con exportaciones a texto.

## Fuentes

- Scott Chacon y Ben Straub, Pro Git. Qué respalda: repositorios, confirmaciones, ramas, fusiones y remotos. (ficha confirmada: https://git-scm.com/book/en/v2; consultada el 2026-12-25; contenido no consultado; libro publicado en línea por el proyecto Git; se comprobó su índice).
- Documentación oficial de Git, páginas de referencia de cada orden. Qué respalda: las opciones de status, diff, restore, revert, merge y ignore. (oficial; verificada: https://git-scm.com/docs; consultada el 2026-12-25).
- Documentación oficial de Git LFS. Qué respalda: el tratamiento de archivos grandes. (oficial; verificada: https://git-lfs.com/; consultada el 2026-12-25).
- Git, documentación sobre atributos de archivo (gitattributes). Qué respalda: la configuración de finales de línea y comparación. (oficial; verificada: https://git-scm.com/docs/gitattributes; consultada el 2026-12-25).
- CommonMark, especificación. Qué respalda: que las líneas consecutivas forman un mismo párrafo. (oficial; verificada: https://spec.commonmark.org/0.31.2/; consultada el 2026-12-25).

## Conexiones y siguiente paso

Esta clase se conecta con «Markdown», que hace legibles las diferencias, con «Colaboración y control de cambios», que trata el trabajo con otras personas, y con «Copias de seguridad y gestión de archivos», que completa la protección que Git no da.

La siguiente clase es «Reedsy Studio». Cambia el paisaje: de las órdenes escritas a un editor en el navegador que promete escribir y dar forma de libro en un mismo lugar. Llegas con una pregunta útil para evaluarlo: si algo sale mal allí, ¿cómo vuelves atrás y cómo te llevas tu texto?

---

<div align="center">

**[← Clase 25.09](../../25/09/README.md) · [📘 Bloque 25](../../../partes/25-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 25.11 →](../../25/11/README.md)**

[⏮ Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [Bloque 26 ⏭](../../../partes/26-tipografia-diseno-y-produccion-fisica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
