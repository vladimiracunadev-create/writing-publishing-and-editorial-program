<div align="center">

# 📗 Clase 32.15 — Pipeline multiagente + humano

**Bloque 32 · IA aplicada al ecosistema editorial · clase 15 de 26**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 32.14](../../32/14/README.md) · [📘 Bloque 32](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 32.16 →](../../32/16/README.md)**

[⏮ Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [Bloque 33 ⏭](../../../partes/33-investigacion-y-documentacion.md)

</div>

---

**Roles que más usan esta parte:** [Especialista en IA editorial](../../../roles/especialista-ia-editorial.md)

## Antes de empezar

En Agentes editoriales definiste un solo puesto: su tarea, sus herramientas, sus permisos y sus puntos de aprobación. Ahora vas a unir varios puestos, unos ocupados por herramientas y otros por personas, en una línea de trabajo que lleva un texto desde el encargo hasta la publicación. Traes también de Alucinaciones y fact-checking el hábito de cotejar cada dato y de Corrección asistida el de aceptar o rechazar cada sugerencia con un motivo.

El caso conductor es inventado. La editorial de Lucía Ferrer prepara una guía práctica sobre cómo montar un club de lectura en una biblioteca de barrio. Tiene notas de tres entrevistas, un reglamento interno de la biblioteca y ocho semanas. Lucía propone usar herramientas para el borrador y para parte de la corrección. Valeria dibuja en la pizarra cinco cajas con flechas. Mateo mira el dibujo y pregunta: «Si en la página cuarenta dice algo que no es verdad, ¿a quién se le escapó?». Nadie sabe contestar, porque el dibujo tiene flechas pero no tiene nombres ni condiciones para pasar de una caja a otra.

Vas a producir un archivo llamado `pipeline.md` con un diagrama de etapas, la ficha de cada una (quién, qué entra, qué sale, con qué criterio se acepta), los controles humanos, la ruta de los rechazos y el registro que deja cada paso. Es el plano de una obra, en el sentido de la construcción: permite discutir el proceso antes de que haya un texto que defender.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Descomponer un proyecto editorial en etapas con entradas, salidas y responsables definidos.
2. Escribir criterios de paso que otra persona pueda aplicar sin consultarte.
3. Elegir entre una disposición en cadena, en paralelo o con coordinador, y justificarlo.
4. Situar controles humanos con poder real de rechazo y con tiempo para ejercerlo.
5. Reconocer cómo se diluye la responsabilidad y diseñar contra ello.
6. Definir qué pasa cuando algo se rechaza y cuándo se abandona la vía automática.
7. Trazar el registro que permite reconstruir el recorrido de cualquier frase.

## Por qué importa

Una sola herramienta usada con cuidado es fácil de vigilar. Cinco encadenadas no lo son, aunque cada una parezca inofensiva. La primera resume las entrevistas y pierde un «solo si»; la segunda redacta a partir del resumen y convierte la condición en afirmación general; la tercera corrige el estilo y la frase queda impecable; la cuarta comprueba la ortografía. Al final hay un texto pulido que afirma algo que nadie dijo, y ninguna etapa ha hecho nada visiblemente mal.

El riesgo no es solo técnico. Cuando muchas manos tocan un texto, cada una puede suponer que otra miró lo importante. La correctora cree que los datos se verificaron antes; quien verificó cree que miraría la frase final; quien firma ve cuatro casillas marcadas. Este fenómeno existe también en equipos sin ninguna máquina. La automatización lo agrava porque añade eslabones que no dudan en voz alta.

Un pipeline bien diseñado no consiste en poner muchas etapas. Consiste en saber para qué está cada una, qué defecto puede detectar y cuál no, y quién decide cuando dos no están de acuerdo.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Etapa | Transforma una entrada definida en una salida definida | Sin ello no se sabe qué comprobar |
| Criterio de paso | Condición que la salida cumple para avanzar | Convierte «se ve bien» en algo verificable |
| Control humano | Persona con autoridad y tiempo para rechazar | Es donde la responsabilidad se sostiene |
| Ruta de rechazo | Adónde vuelve lo que falla y cuántas veces | Evita parches al final y bucles sin fin |
| Propagación de errores | Lo que entra mal se elabora y se disimula | Obliga a verificar temprano |
| Registro | Huella de versiones y decisiones por etapa | Permite localizar dónde nació un fallo |

## La idea, paso a paso

### Qué es un pipeline y qué no es

Un **pipeline** es una secuencia organizada de etapas en la que la salida de una es la entrada de otra. La palabra viene de la conducción de fluidos, y la metáfora engaña un poco: un texto no es agua que pasa sin cambiar. Cada etapa lo transforma, puede añadir y puede perder.

Cuando se habla de un pipeline **multiagente** se quiere decir que varias de esas etapas las realizan sistemas automáticos, a veces distintos, a veces el mismo modelo con instrucciones diferentes. Conviene no exagerar lo segundo. Si un modelo redacta y el mismo modelo «revisa como editor exigente», tienes dos pasadas, no dos opiniones independientes. Lo que el modelo no sabe, o da por cierto, probablemente tampoco lo note en la segunda.

Un pipeline tampoco es un diagrama. El diagrama es su resumen. Lo que lo constituye son las reglas: qué se entrega, en qué formato, con qué criterio se acepta y quién puede decir que no. Valeria dibujó cajas; faltaba todo lo que va escrito dentro de ellas.

### La ficha de una etapa

Cada etapa se describe con seis datos, y si alguno no se puede rellenar, la etapa no está definida.

**Propósito:** qué añade o qué comprueba, en una frase. «Mejorar el texto» no sirve; «detectar afirmaciones sin fuente» sí. **Entrada:** qué recibe exactamente, con su versión. **Salida:** qué entrega y en qué forma, incluyendo lo que no pudo resolver. **Responsable:** un nombre de persona, también en las etapas automáticas, porque alguien las configura y responde de lo que sale. **Criterio de paso:** la condición para avanzar. **Registro:** qué queda escrito.

La salida merece una atención especial. Una buena etapa entrega su producto y además sus dudas. El borrador automático de la guía puede marcar con corchetes los puntos en que las notas no daban información. La verificación entrega una tabla con cada afirmación, su fuente y su veredicto. Si las dudas no tienen sitio en el formato, desaparecen, y lo que desaparece en una etapa no lo recupera la siguiente.

**Ejemplo.** Etapa de borrador de la guía. Propósito: convertir las notas ordenadas en prosa para personas que coordinan clubes. Entrada: `notas-v2` y el reglamento. Salida: capítulos en borrador, con `[FALTA: ...]` donde no haya material y el nombre de la nota que respalda cada apartado. Responsable: Lucía. Criterio de paso: ningún apartado sin nota de respaldo. Registro: instrucción usada, herramienta, fecha y archivo resultante.

**Contraejemplo.** «Etapa IA: genera el libro. Responsable: el sistema.» No dice de qué, no dice cuándo está bien y pone como responsable a algo que no puede responder.

### Criterios de paso: la puerta entre etapas

Un **criterio de paso** es la condición que una salida debe cumplir para entrar en la etapa siguiente. Es lo que Mateo echaba en falta. Puede ser de tres tipos.

Los **mecánicos** se comprueban con una regla: cada capítulo tiene título, todos los `[FALTA]` están resueltos, las referencias de la lista aparecen en el texto. Son baratos y conviene tener muchos. Los de **cotejo** comparan contra una fuente: cada cifra coincide con el documento de origen, cada cita textual está en la grabación o en las notas. Los de **juicio** valoran: la voz es la que la editorial quiere, el orden ayuda a quien va a organizar su primera sesión.

El error frecuente es pedir a un criterio mecánico lo que solo decide el juicio, o al revés. Contar que todos los apartados tienen un ejemplo no dice si los ejemplos sirven. Pedir a una persona que compruebe a ojo que no queda ningún corchete desperdicia su atención en algo que una búsqueda hace mejor.

Escribe los criterios antes de ver el primer resultado. Si los redactas después, tenderás a describir lo que salió, no lo que necesitabas.

### El contrato entre dos etapas

Entre una etapa y la siguiente hay un traspaso, y los traspasos son el lugar donde más cosas se pierden. Conviene tratar cada uno como un pequeño contrato: qué se entrega, en qué formato, con qué nombre de archivo, qué campos son obligatorios y qué se hace si falta alguno.

En la guía, el traspaso entre el orden de notas y el borrador podría decir así: un archivo por tema; cada nota empieza con un identificador, la persona que lo dijo y la fecha; las condiciones y excepciones van en la misma nota que la afirmación, nunca separadas; lo que la entrevistada pidió no publicar va en otro archivo que la etapa siguiente no recibe.

La última cláusula muestra que el contrato también sirve para lo que no debe pasar. Una etapa no puede filtrar, citar ni deformar lo que nunca le llegó. Recortar la entrada a lo necesario es más seguro que pedir a la etapa que ignore una parte.

Un traspaso mal definido obliga a la etapa receptora a adivinar. Una persona suele preguntar cuando algo no cuadra. Una etapa automática suele continuar, y produce una salida con el mismo aspecto que las demás. Por eso la primera acción de cada etapa debería ser comprobar la entrada: que esté completa, que sea la versión esperada y que no falten campos. Si la comprobación falla, se devuelve sin trabajar.

**Contraejemplo.** «El borrador está en la carpeta compartida» no es un traspaso. En la carpeta hay tres archivos con nombres parecidos, uno de ellos abierto por otra persona. Quien verifica elige el más reciente, que resulta ser una prueba descartada. Toda su tarde de cotejo se hace sobre un texto que no va a publicarse.

### Dónde pueden verificar las personas, y dónde deben

El **control humano** es una etapa o un punto en el que una persona examina y decide. Se suele resumir como «humano en el circuito», y esa frase se ha gastado tanto que conviene precisarla. Para que haya control hacen falta cuatro cosas: que la persona vea lo que necesita para juzgar, que tenga criterio sobre la materia, que tenga tiempo suficiente y que su «no» detenga de verdad el proceso.

Si falta una, hay una firma y no un control. Quien revisa trescientas páginas en una tarde no tiene tiempo. Quien recibe solo el texto final y no las fuentes no puede verificar. Quien sabe que rechazar retrasa la imprenta y se lo reprocharán no tiene autoridad real, aunque el organigrama diga que sí.

Sitúa los controles donde un error es más barato de corregir y más difícil de ver más tarde. En la guía son tres: tras el encargo, para aprobar fuentes y criterios; tras el borrador, para verificar datos antes de que el estilo los disimule; y antes de publicar, para firmar el conjunto.

![Secuencia de seis etapas con responsable alterno: preparación humana, borrador automático, verificación, edición humana, corrección asistida y firma final](../../../assets/diagramas/clases/32-15-1.svg)

La figura alterna responsables: personas al principio, en el centro y al final, y herramientas donde producen o proponen. Sostiene una idea concreta: la verificación va inmediatamente después del borrador, no al final, porque las etapas posteriores trabajan sobre lo verificado. No vale como plantilla universal. Un poemario, un atlas o un libro de texto escolar tendrán otras etapas, y en muchas obras la mejor decisión es que ninguna herramienta redacte.

### Cómo viajan los errores

Un error que entra temprano no permanece igual. Se **elabora**: la etapa siguiente lo usa como base, le añade consecuencias y lo integra en frases bien construidas. Cuanto más avanza, más se parece a una decisión deliberada y más cuesta detectarlo.

Sigamos uno. En la entrevista, la bibliotecaria inventada dice que las sesiones pueden usar la sala grande «si no hay actividad infantil». La nota recoge «puede usarse la sala grande». El borrador escribe: «La biblioteca pone a disposición de los clubes su sala grande». La edición lo convierte en una ventaja destacada al principio del capítulo. Cuando llega a la corrección, la frase es excelente.

De aquí salen tres reglas. Verifica **contra el origen**, no contra la etapa anterior: cotejar el texto con el resumen solo confirma que el resumen se copió bien. Verifica **temprano**. Y conserva el **enlace** entre cada afirmación y su fuente a lo largo del recorrido, de modo que en la página cuarenta todavía puedas preguntar de dónde salió.

### Cadena, paralelo y coordinador

Las etapas se pueden unir de distintas maneras.

![Comparación de tres topologías: en cadena, en paralelo con comparación y con un coordinador que reparte tareas, con la debilidad de cada una](../../../assets/diagramas/clases/32-15-2.svg)

La comparación muestra el precio de cada una. La cadena es la más fácil de seguir y la más expuesta a la propagación. El paralelo, por ejemplo dos correcciones independientes sobre la misma versión, detecta fallos distintos y obliga a alguien a resolver las diferencias. El coordinador, un sistema que decide qué tarea va a quién, se adapta a casos variados y complica la pregunta de Mateo, porque el recorrido cambia de un texto a otro. La comparación deja de ser útil si se toma como ranking: en una misma obra puedes usar cadena para el texto y paralelo para las cifras.

Para casi cualquier editorial pequeña, la recomendación prudente es empezar en cadena, con pocas etapas, y añadir complejidad solo cuando un fallo concreto lo justifique. Cada eslabón nuevo es algo más que configurar, probar, registrar y mantener.

El **paralelo independiente** tiene una condición que se olvida: la independencia. Si la segunda revisora ve las marcas de la primera, o si las dos pasadas usan el mismo modelo con instrucciones casi iguales, tenderán a coincidir en lo que ven y en lo que no ven. Coincidir no es confirmar.

### La dilución de la responsabilidad

**Dilución de la responsabilidad** es el efecto por el que, al repartir un trabajo, cada participante siente que responde de menos y el resultado queda sin dueño. En un pipeline se reconoce por frases como «eso lo mira la etapa siguiente» o «a mí me llegó así».

El diseño puede combatirlo. Primero, **una persona firma el resultado completo**. No firma su etapa: firma la obra. Para hacerlo necesita acceso al registro y poder devolver lo que sea. Segundo, cada etapa declara **qué no comprobó**. Una correctora puede escribir: «revisadas ortografía y puntuación; no verificados datos ni citas». Esa línea impide que la siguiente persona suponga lo contrario. Tercero, los defectos graves tienen **dueño asignado**: datos, derechos, datos personales, accesibilidad. Cuarto, nadie se aprueba a sí mismo en lo importante.

Las herramientas no entran en este reparto como responsables. Puedes decir que una frase la propuso una herramienta, y es útil registrarlo, pero quien la dejó pasar es una persona.

### Qué pasa cuando algo falla

Un diagrama sin camino de vuelta presupone que todo sale bien. La **ruta de rechazo** dice adónde va lo que no cumple el criterio.

![Ciclo de cuatro pasos tras un rechazo: anotar el motivo, devolver a la etapa que lo causó, rehacer, y revisar de nuevo, con límite de vueltas](../../../assets/diagramas/clases/32-15-3.svg)

El ciclo muestra que el rechazo lleva un motivo, vuelve a la etapa que originó el fallo y produce una versión nueva que se revisa otra vez. Lo que sostiene es que corregir al final lo que nació al principio suele dejar restos: se arregla la frase de la página cuarenta y sobrevive la misma idea en el resumen de la contracubierta. No vale para toda errata menor: una coma no justifica volver atrás, y el criterio de qué obliga a regresar también debe estar escrito.

Fija un **máximo de vueltas**. Si un capítulo se ha rechazado dos veces por el mismo motivo, la tercera no será más de lo mismo: una persona toma el texto y lo escribe o lo corrige a mano. Insistir con la herramienta cuesta tiempo y produce variaciones que hay que volver a verificar enteras.

Prevé también la **parada general**: una condición que detiene todo, como descubrir que entró un documento con datos personales que no debía salir de la editorial o que una fuente principal no es fiable.

### Muestreo: cuando no se puede revisar todo

En proyectos grandes, como un catálogo de cientos de fichas, revisar cada salida a fondo puede ser imposible. La alternativa honrada es el **muestreo**: revisar una parte escogida con criterio y dejar escrito que el resto no se miró.

La muestra debe incluir casos elegidos al azar, para descubrir lo que no sospechas, y casos elegidos por riesgo, para mirar donde es más probable el daño: fichas con datos escasos, libros con varios autores, traducciones, textos sobre salud o dinero. Si solo revisas los primeros de la lista, estás midiendo cómo se comporta el sistema con los primeros de la lista.

Decide antes qué harás según lo encontrado. Por ejemplo: un error grave en la muestra detiene la publicación del lote entero y obliga a revisarlo completo; varios errores leves llevan a ajustar la etapa y repetir. Si decides después de ver los resultados, la tentación de considerar leve lo que retrasa el calendario es fuerte.

El muestreo tiene un límite que no se puede disimular. Que una muestra salga limpia no demuestra que el lote lo esté. Para lo que no admite ningún fallo, como dosis, alérgenos o afirmaciones sobre personas reales, se revisa todo o no se automatiza.

### Cambios en el pipeline

Un flujo que funcionó no queda aprobado para siempre. Cambia el modelo que hay detrás de un servicio, cambia la plantilla de las notas, entra una persona nueva o el proyecto siguiente es de otro género. Cualquiera de esos cambios puede alterar lo que cada etapa entrega sin que nadie toque el diagrama.

Guarda un pequeño conjunto de casos de prueba con respuesta conocida, incluidos errores sembrados, y vuelve a pasarlos cuando algo cambie. Anota la versión del pipeline igual que anotas la de un archivo. Así, cuando un fallo aparezca en un libro publicado meses después, podrás saber con qué flujo se hizo y qué otros libros pasaron por el mismo.

### El registro a lo largo del recorrido

Cada etapa deja una línea: fecha, etapa, responsable, herramienta y versión si la hubo, archivo de entrada, archivo de salida, criterio aplicado, resultado y observaciones. Con eso puedes seguir una frase hacia atrás.

Usa nombres de archivo que no mientan. `cap3_v2_verificado.md` sirve; `cap3_final_bueno_AHORA.md` no. No sobrescribas versiones: cada salida es un archivo nuevo o un cambio confirmado en un sistema de control de versiones, que guarda quién cambió qué.

El registro tiene un coste y hay que presupuestarlo. Un registro tan detallado que nadie lo rellena vale menos que uno breve que se completa siempre. La clase Registro de procedencia de intervenciones profundiza en su forma.

### Calcular antes de construir

Antes de adoptar un pipeline, estima el tiempo humano total: configurar, preparar el material, revisar en cada control, resolver rechazos, mantener el registro. Compáralo con hacerlo sin automatizar. A veces la herramienta produce en diez minutos un borrador que exige dos días de verificación, y escribir desde las notas habría llevado día y medio. No hay regla que lo decida de antemano; se mide con un capítulo piloto. La clase Humano vs IA vs humano+IA muestra cómo comparar con honradez.

## Ejemplo guiado

Caso ficticio completo: la guía del club de lectura.

**Antes.** El plan de Valeria: «IA resume entrevistas → IA redacta → IA corrige → Lucía revisa → publicar».

Lo analizamos. La primera flecha transforma la fuente antes de que nadie la vea: es el punto donde se perdió el «si no hay actividad infantil». La revisión única está al final, sobre un texto pulido, y no dice qué revisa Lucía. No hay camino de vuelta. Nadie verifica contra las notas.

**Después.** La versión de `pipeline.md`:

| Etapa | Responsable | Entra | Sale | Criterio de paso |
| --- | --- | --- | --- | --- |
| Encargo | Lucía | Idea y público | Ficha y lista de fuentes aprobadas | Cada fuente tiene permiso de uso |
| Orden de notas | Valeria | Notas originales | Notas por tema, sin resumir condiciones | Cada nota conserva quién lo dijo |
| Borrador | Herramienta (Lucía responde) | Notas y reglamento | Capítulos con huecos marcados | Ningún apartado sin nota de respaldo |
| Verificación | Mateo | Borrador y originales | Tabla de afirmaciones con veredicto | Cero afirmaciones sin resolver |
| Edición | Lucía | Borrador verificado | Versión editada | Cambios de sentido vueltos a verificar |
| Corrección | Mateo con herramienta | Versión editada | Texto corregido y registro | Cada sugerencia aceptada o rechazada |
| Firma | Ana, directora invitada | Obra y registro | Visto bueno o devolución | Muestra cotejada y registro completo |

Fíjate en una fila: la edición puede cambiar el sentido, así que lo cambiado vuelve a verificarse. Sin esa regla, la verificación se hace sobre un texto que ya no existe.

Extracto del registro del capítulo dos:

> Verificación. Versión de entrada `cap2_v1`. Afirmación 7: «la sala grande está disponible para los clubes». Nota original: disponible si no hay actividad infantil. Veredicto: incompleta. Devuelto a borrador. Motivo: se omitió una condición.

La frase corregida dice: «Los clubes pueden usar la sala grande cuando no hay actividad infantil; conviene confirmarlo antes de cada sesión». La segunda parte es una recomendación que añade Lucía, y se registra como decisión editorial, no como dato de la entrevista.

Mateo responde entonces a su propia pregunta. Si la página cuarenta dice algo falso, el registro muestra en qué versión apareció, si la verificación lo miró y con qué veredicto, y quién firmó. No sirve para buscar culpables: sirve para saber qué etapa hay que cambiar.

### Segundo caso: las fichas del fondo

El mismo equipo quiere actualizar las descripciones de ciento veinte libros antiguos, también inventados. Aquí el material es regular y el volumen alto, y el diseño cambia.

La primera etapa es mecánica: un programa extrae de la hoja de catálogo título, autoría, año, páginas y la descripción vigente, y aparta las filas con campos vacíos, que van a una persona. La segunda es automática: se propone una descripción nueva usando únicamente esos campos y la antigua. La tercera vuelve a ser mecánica: comprueba la extensión, que no aparezcan cifras ni nombres que no estén en la entrada y que no figuren palabras vetadas por la editorial, como «imprescindible» o «el mejor». La cuarta es de Valeria: revisa enteras las fichas apartadas y una muestra del resto, mitad al azar y mitad por riesgo. La quinta es la firma de Lucía, que autoriza cargar el lote en la tienda.

En el piloto de diez fichas, la comprobación mecánica detiene una descripción que menciona un premio. El premio no está en los campos de entrada. Puede que el libro lo tenga y la hoja no lo recoja, o puede que se haya inventado. El pipeline no intenta adivinarlo: la ficha va a Valeria, que busca en el archivo de la editorial. No lo encuentra y lo elimina.

Otra ficha supera todas las reglas y Valeria la rechaza: describe como novela un libro de crónicas. Ninguna regla mecánica lo habría visto, porque no hay cifra ni nombre nuevo. De ahí salen dos cambios: añadir el género como campo obligatorio de entrada y revisar entera cualquier ficha cuyo género esté vacío. El segundo caso enseña que la etapa mecánica es barata y ciega a todo lo que no se le pidió mirar.

## Práctica

**Materiales.** Un proyecto real o inventado de extensión corta: un folleto, un capítulo, un catálogo. Papel o editor de texto.

**Paso 1 (15 minutos).** Escribe en `proyecto.md` el objetivo, el público, las fuentes disponibles y los tres fallos que más te dolería publicar.

**Paso 2 (20 minutos).** Dibuja entre cuatro y seis etapas. Para cada fallo del paso 1, señala qué etapa puede detectarlo. Si ninguna puede, añade o cambia una.

**Paso 3 (30 minutos).** Rellena la ficha de seis datos de cada etapa. Toda etapa tiene un nombre de persona.

**Paso 4 (15 minutos).** Escribe los criterios de paso, marcando si son mecánicos, de cotejo o de juicio.

**Paso 5 (15 minutos).** Añade rutas de rechazo, máximo de vueltas y condición de parada.

**Paso 6 (25 minutos).** Simulacro: inserta a propósito un error en el material de partida y recorre tu pipeline en papel. Anota en qué etapa se detecta, con qué criterio, y si llegaría a publicarse.

**Entregables:** `proyecto.md`, `pipeline.md` con diagrama y fichas, y `simulacro.md`.

## Ejercicios

**1. Completa la ficha.** A la etapa «la IA revisa el texto» le falta casi todo. Defínela.
*Criterio de aceptación:* propósito único, entrada con versión, salida con dudas, responsable con nombre, criterio y registro. *Pista:* «revisa» esconde al menos tres tareas distintas.

**2. Ordena los controles.** Tienes presupuesto para una sola revisión humana a fondo en un libro de recetas generado en parte con ayuda. ¿Dónde la pones?
*Criterio de aceptación:* la elección se justifica por la gravedad y visibilidad posterior del error. *Solución comentada:* tras el borrador y contra las recetas originales, porque las cantidades y los alérgenos erróneos son graves y el estilo posterior no los delata. Añade que una sola revisión es poco para este material.

**3. Cambia la topología.** Una editorial quiere detectar erratas en cifras de un anuario. Diseña una disposición en paralelo.
*Criterio de aceptación:* las dos comprobaciones son independientes y se dice quién resuelve discrepancias y qué pasa con lo que ninguna marca.

**4. Encuentra la dilución.** «Yo corrijo, los datos los mira quien venga.» Escribe la línea de registro que evita el problema.
*Criterio de aceptación:* declara lo comprobado y lo no comprobado y nombra a quién corresponde.

**5. Rechazo bien redactado.** Convierte «este capítulo no está bien» en un rechazo utilizable.
*Criterio de aceptación:* qué falla, dónde, según qué criterio, a qué etapa vuelve.

**6. Presupuesto de tiempo.** Estima para tu proyecto las horas humanas con y sin etapas automáticas.
*Criterio de aceptación:* incluye verificación y registro y declara qué cifras son suposiciones tuyas. *Pista:* el piloto de un capítulo reduce la incertidumbre.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Texto pulido con datos falsos | Verificación al final o contra un resumen | Verificar pronto y contra el origen |
| Todos aprueban y nadie responde | No hay firma del conjunto | Una persona firma con acceso al registro |
| Revisiones que no rechazan nunca | Sin tiempo, material o autoridad | Dar las tres cosas o no llamarlo control |
| El mismo fallo vuelve en otra parte | Se parcheó al final | Devolver a la etapa de origen |
| Vueltas sin fin con la herramienta | No hay máximo | Límite y paso a trabajo manual |
| No se sabe qué versión se publicó | Archivos sobrescritos | Versiones identificadas y conservadas |

Los dos primeros son los que llegan al lector. El tercero es el más difícil de admitir, porque sobre el papel el control existe. Una forma de comprobarlo es preguntar cuándo fue la última vez que ese punto devolvió algo y por qué. Si nunca devolvió nada, puede que todo llegue perfecto, pero es más probable que nadie esté mirando.

## Autoevaluación

**1. ¿Por qué dos pasadas del mismo modelo no son dos opiniones independientes?**

<details><summary>Respuesta</summary>

Porque comparten lo que saben y lo que dan por supuesto. Lo que falló en la primera tiene muchas posibilidades de pasar inadvertido en la segunda.

</details>

**2. ¿Qué seis datos definen una etapa?**

<details><summary>Respuesta</summary>

Propósito, entrada, salida, responsable, criterio de paso y registro.

</details>

**3. ¿Por qué verificar contra el origen y no contra la etapa anterior?**

<details><summary>Respuesta</summary>

Porque la etapa anterior puede haber introducido el error. Cotejar contra ella solo confirma que se copió.

</details>

**4. ¿Qué cuatro condiciones hacen real un control humano?**

<details><summary>Respuesta</summary>

Información para juzgar, criterio, tiempo y autoridad para detener.

</details>

**5. ¿Qué es la dilución de la responsabilidad y cómo se reduce?**

<details><summary>Respuesta</summary>

Cada participante supone que otro respondió. Se reduce con una firma sobre el conjunto, declaraciones de lo no comprobado y dueños para los defectos graves.

</details>

**6. ¿Qué pasa si la edición cambia el sentido de una frase verificada?**

<details><summary>Respuesta</summary>

Deja de estar verificada y debe cotejarse de nuevo.

</details>

**7. ¿Para qué sirve un máximo de vueltas?**

<details><summary>Respuesta</summary>

Para no gastar tiempo en variaciones que hay que reverificar y para que una persona tome el control cuando la vía automática no resuelve.

</details>

**8. ¿Cómo compruebas si un pipeline detecta un tipo de fallo?**

<details><summary>Respuesta</summary>

Sembrando ese fallo en material de prueba y observando en qué etapa y con qué criterio se detiene.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Pipeline | pipeline | Secuencia de etapas en la que cada salida alimenta la siguiente |
| Multiagente | multi-agent | Con varias etapas automáticas que realizan tareas distintas |
| Etapa | stage | Unidad del flujo con entrada, salida y responsable |
| Criterio de paso | gate criterion | Condición para avanzar a la etapa siguiente |
| Humano en el circuito | human in the loop | Persona que revisa y puede detener el proceso |
| Propagación de errores | error propagation | Un fallo temprano se elabora en las etapas posteriores |
| Ruta de rechazo | rejection path | Camino definido para lo que no cumple el criterio |
| Coordinador | orchestrator | Componente que reparte tareas entre etapas |
| Dilución de la responsabilidad | diffusion of responsibility | Nadie se siente dueño del resultado repartido |
| Piloto | pilot | Prueba pequeña antes de aplicar el flujo a toda la obra |

## Evidencia y criterio de aceptación

El artefacto es `pipeline.md` con su simulacro. Lista de verificación:

- cada etapa tiene los seis datos y un nombre de persona;
- hay al menos un control con poder de rechazo antes de que el estilo disimule los datos;
- la verificación se hace contra las fuentes;
- existe ruta de rechazo, máximo de vueltas y parada general;
- una persona firma el conjunto;
- el registro permite seguir una frase hasta su origen;
- el simulacro muestra dónde se detiene el error sembrado.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Cajas y flechas sin criterios ni responsables |
| Suficiente | Etapas definidas, controles situados, rechazo previsto y firma |
| Sólido | Además declara lo no comprobado en cada etapa, prueba con errores sembrados y estima el tiempo humano |

## Límites

Un buen diagrama puede dar una sensación de control que el trabajo diario no respalda. Con la prisa del calendario, las etapas se saltan, los criterios se aplican a medias y el registro se rellena de memoria el último día. Conviene revisar a mitad de proyecto si lo que se hace coincide con lo que está escrito, preguntando sin reproches a quienes lo ejecutan. Si una etapa se omite una y otra vez, quizá sobra, quizá cuesta demasiado o quizá protege algo que nadie ha explicado. En cualquiera de los tres casos es mejor cambiar el plano de forma explícita que mantener uno que describe un proceso inexistente, porque quien firme al final creerá que se cumplió.

Tampoco hay que confundir trazabilidad con calidad. Puedes reconstruir paso a paso cómo se produjo un libro mediocre. El registro dice qué ocurrió; el juicio sobre si la obra sirve a sus lectores se hace leyéndola entera, algo que ninguna etapa parcial sustituye.

La clase propone un diseño de trabajo, no una arquitectura informática. No explica cómo conectar herramientas ni compara productos, cuyas funciones cambian con frecuencia y conviene verificar.

Los pipelines funcionan mejor con material regular y criterios claros. En obras donde la voz es el valor principal, como buena parte de la literatura, trocear el trabajo puede empobrecerlo, y no hay criterio de paso que mida bien lo que se pierde. En ese terreno la decisión es editorial y artística.

El registro de quién hizo qué afecta también a las personas que trabajan: puede usarse para aprender o para vigilar. Conviene acordar de antemano su uso, y en algunos lugares la ley laboral o de protección de datos impone condiciones. Depende de la ley aplicable; no es asesoría legal.

La declaración de uso de IA hacia lectores y plataformas tiene reglas propias que se ven en Políticas de plataformas sobre IA. El registro interno es más detallado que esa declaración y le sirve de base.

### Preguntas frecuentes

**¿Cuántas etapas debe tener?** Las que correspondan a fallos distintos que quieres detectar. Si dos etapas buscan lo mismo con el mismo método, fúndelas.

**¿Y si trabajo solo?** Puedes separar las etapas en el tiempo y cambiar de soporte: verificar un día, con las fuentes delante, y corregir otro. Es menos independiente que otra persona y mejor que una sola pasada.

**¿La firma final debe leerlo todo?** Depende del riesgo. En material sensible, sí. En otros casos puede cotejar una muestra y revisar el registro, dejando escrito qué miró.

## Fuentes

- NIST, *Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile* (NIST AI 600-1), 2024. Qué respalda: la existencia de riesgos específicos de la IA generativa que requieren controles; se consultó la ficha de la publicación (oficial, consultada el 2026-12-26).
- OWASP GenAI Security Project, «LLM06:2025 Excessive Agency». Qué respalda: la aprobación humana en acciones de alto impacto y la limitación de permisos (oficial, consultada el 2026-12-26).
- NIST, *Artificial Intelligence Risk Management Framework* (AI RMF 1.0). Qué respalda: asignar funciones y responsabilidades en la gestión de riesgos (sugerida, no consultada en esta versión).
- UNESCO, Recomendación sobre la ética de la inteligencia artificial, 2021. Qué respalda: la supervisión y responsabilidad humanas como principio (sugerida, no consultada en esta versión).
- James Reason, *Human Error*, Cambridge University Press. Qué respalda: la idea de que varias barreras imperfectas pueden dejar pasar un fallo cuando sus huecos coinciden (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Esta clase extiende Agentes editoriales a un flujo completo y usa lo aprendido en Alucinaciones y fact-checking y en Corrección asistida. Prepara Auditoría de obra asistida, que recorrerá el registro hacia atrás, y Registro de procedencia de intervenciones, que le dará forma estable.

Tu pipeline mueve material de un sitio a otro: notas, entrevistas, borradores, a veces originales ajenos. Antes de ponerlo en marcha hay que preguntar de quién es cada cosa, quién puede verla y qué derechos existen sobre lo que sale. Esa es la materia de Copyright, procedencia y privacidad, la clase siguiente.

---

<div align="center">

**[← Clase 32.14](../../32/14/README.md) · [📘 Bloque 32](../../../partes/32-ia-aplicada-al-ecosistema-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 32.16 →](../../32/16/README.md)**

[⏮ Bloque 31](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md) · [Bloque 33 ⏭](../../../partes/33-investigacion-y-documentacion.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
