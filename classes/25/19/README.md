<div align="center">

# 📗 Clase 25.19 — Kindle Create

**Bloque 25 · Software y producción editorial · clase 19 de 29**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 25.18](../../25/18/README.md) · [📘 Bloque 25](../../../partes/25-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 25.20 →](../../25/20/README.md)**

[⏮ Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [Bloque 26 ⏭](../../../partes/26-tipografia-diseno-y-produccion-fisica.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Jefe/a de proyectos editoriales](../../../roles/jefe-proyectos-editoriales.md) · [Diseñador/a editorial y maquetador/a](../../../roles/disenador-editorial-maquetador.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Director/a de audiolibro y productor/a de audio](../../../roles/director-produccion-audio.md)

## Antes de empezar

En este bloque ya has maquetado con herramientas guiadas y con programas profesionales, y sabes que un libro reajustable no tiene páginas fijas: el lector cambia la letra, el tamaño y el fondo. También sabes que la vista previa orienta pero no prueba. Ahora vas a usar una herramienta hecha por una tienda para su propio ecosistema.

El caso conductor es ficticio. Teresa Molina ha escrito «Cuadernos de una enfermera rural», un libro de memorias breves con dieciséis capítulos, tres listas, dos fotografías y unas pocas notas. Quiere publicarlo en formato digital en la tienda de Amazon y le han dicho que Kindle Create le ayudará a prepararlo sin conocimientos técnicos. Tiene el texto en un documento de procesador con estilos irregulares.

Vas a producir un archivo preparado en la herramienta, una revisión en vista previa y un registro de problemas. El valor de la clase está sobre todo en el registro.

**Aviso sobre vigencia.** Kindle Create, los formatos que admite, los idiomas compatibles, los dispositivos simulados, los requisitos de la tienda y sus condiciones cambian. Las páginas oficiales citadas en Fuentes se consultaron el 2026-12-25, pero aquí no se reproducen sus detalles. Trata cada afirmación sobre la plataforma como algo que debes confirmar en la ayuda oficial y anota la fecha de consulta. Nada de lo que sigue sustituye esas condiciones.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar qué papel cumple una herramienta de preparación de una plataforma y en qué se diferencia de un formato estándar.
2. Verificar los requisitos vigentes antes de preparar el archivo y registrarlos.
3. Limpiar un documento para que la importación reconozca su estructura.
4. Revisar tabla de contenido, imágenes, listas, notas y saltos en la vista previa.
5. Decidir dónde corregir para no perder la fuente única.
6. Escribir un registro de problemas útil, con gravedad y estado.
7. Distinguir un problema de tu archivo de una limitación del entorno.

## Por qué importa

Muchos autores independientes publican su libro digital a través de una plataforma dominante en su mercado. Un archivo mal preparado no suele ser rechazado con una explicación clara: se publica y el lector encuentra una tabla de contenido que no funciona, fotos diminutas, sangrías dobles o un capítulo que empieza en mitad de una pantalla. La reseña habla de ello antes que del libro.

A la vez, una herramienta hecha por una tienda te acerca a su forma de ver los libros. Si toda la preparación vive en su formato, publicar en otro canal exige rehacer parte del trabajo. Saber qué es portable y qué no es parte de la decisión.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Importación | La herramienta interpreta tu documento | La estructura mal declarada se propaga |
| Tabla de contenido | Se construye con los títulos detectados | Es la navegación principal del lector |
| Vista previa | Simula tamaños y ajustes | Descubre problemas antes de publicar |
| Archivo de salida | Formato orientado a la plataforma | Condiciona la reutilización |
| Registro de problemas | Anota síntoma, causa y estado | Permite repetir y mejorar el proceso |

## La idea, paso a paso

### Qué es una herramienta de plataforma

Una **herramienta de plataforma** es un programa que ofrece quien vende o distribuye el libro para ayudarte a prepararlo según sus propias reglas. Su interés y el tuyo coinciden en parte: ambos quieren que el libro se vea bien en sus aparatos. Difieren en que la tienda no tiene por qué facilitarte el mismo archivo para otras.

Kindle Create se presenta como una utilidad de ese tipo: importas un manuscrito, reconoce o marcas los capítulos, aplicas un tema, previsualizas y generas un archivo para subir a la publicación directa de Amazon. Históricamente, ese archivo ha tenido un formato propio, con extensión KPF. Comprueba en la ayuda oficial qué genera hoy, qué acepta como entrada y si el archivo puede usarse fuera.

No confundas tres cosas. **Kindle Create** prepara el contenido. El **previsualizador** de la plataforma, que puede ser una aplicación separada o una función en el proceso de subida, muestra cómo se vería. El **servicio de publicación** recibe el archivo, los metadatos, la cubierta y las condiciones comerciales. Cada uno tiene sus propias comprobaciones.

![Comparación entre el archivo propio de una plataforma y un EPUB estándar según dónde puede usarse y quién puede revisarlo](../../../assets/diagramas/clases/25-19-2.svg)

La comparación sitúa la decisión de fondo. Un EPUB es un estándar abierto que puedes validar, abrir en muchos lectores y entregar a distintos canales, incluida normalmente la propia tienda de Amazon como archivo de entrada, según sus requisitos vigentes. Un archivo propio de plataforma facilita ese canal y puede no servir en otros. La figura no recomienda ninguno: si solo publicarás allí y la herramienta te resuelve el trabajo, puede ser razonable; si publicarás en varios sitios, conviene que tu producto principal sea el estándar.

### El recorrido completo

Antes de entrar en cada paso, mira el conjunto. Preparar un libro para una plataforma no es pulsar un botón de importar, sino una cadena en la que cada eslabón da material al siguiente.

![Seis pasos en secuencia para preparar un libro en una herramienta de plataforma: verificar requisitos, limpiar, importar, ordenar, previsualizar y registrar](../../../assets/diagramas/clases/25-19-1.svg)

La secuencia empieza fuera del programa, por los requisitos, y termina en un documento tuyo, el registro. Esas dos puntas son las que más se saltan. Sin la primera puedes preparar un tipo de libro que no corresponde; sin la última no sabrás qué corregiste cuando publiques la siguiente edición. La figura no incluye la publicación ni lo que ocurre después, como atender un aviso de la tienda o actualizar el libro, que tienen sus propias reglas.

### Verificar requisitos antes de tocar el archivo

El primer paso es de lectura. Busca en la ayuda oficial y anota, con fecha, al menos:

- Qué formatos de entrada admite la herramienta.
- Qué idiomas están soportados para el tipo de libro que harás.
- Qué tipos de libro cubre: reajustable, de réplica impresa, ilustrado.
- Qué requisitos tienen las imágenes y la cubierta.
- Qué límites de tamaño de archivo existen.
- Qué exige la tienda sobre tabla de contenido, enlaces y contenido.
- Qué debe declararse sobre uso de inteligencia artificial, si se exige.
- Qué condiciones comerciales aplican a la publicación.

La última línea no es técnica y es la que más conviene leer despacio. Precios, regalías, exclusividades y derechos concedidos forman parte de un contrato que aceptas. Sus términos cambian; lo que implican depende de tu situación y de la ley aplicable, y esto no es asesoría legal ni financiera. No aceptes una opción de exclusividad sin saber qué te impide hacer y durante cuánto tiempo.

### Reajustable o réplica de impresión

Un libro **reajustable** adapta el texto a la pantalla. Es lo adecuado para narrativa, memorias y ensayo de texto corrido. Un libro de **réplica impresa** conserva la página tal como es, normalmente a partir de un PDF. Sirve cuando la disposición es esencial, como en algunos manuales, pero en un teléfono obliga a ampliar y desplazar, y se pierde la mayor parte de la adaptación.

Teresa tiene texto corrido con pocas imágenes. Le corresponde el reajustable. Si eliges réplica porque «así se ve como mi PDF», pregúntate quién lo leerá en un teléfono.

También en accesibilidad pesa la elección. El texto reajustable permite agrandar y, en muchos casos, leer en voz alta; una página fija dificulta ambas cosas.

### Limpiar el original

La herramienta solo puede reconocer lo que está declarado. Antes de importar, sobre una copia:

1. Aplica el estilo de encabezado a cada título de capítulo y a nada más.
2. Elimina saltos de línea repetidos usados para empezar página; usa salto de página donde corresponda.
3. Quita sangrías hechas con tabuladores o espacios.
4. Convierte las listas escritas a mano en listas reales.
5. Usa notas automáticas.
6. Coloca las imágenes en el punto del texto donde deben aparecer, alineadas con el texto y no flotando.
7. Elimina cabeceras, pies y números de página: en un libro reajustable no tienen sentido.
8. Borra cualquier índice hecho a mano con números de página.

El punto siete sorprende. Quien viene de preparar un libro impreso intenta conservar la numeración. En pantalla no hay una página 34 estable. La navegación se hace por la tabla de contenido y por los sistemas de posición del aparato.

El punto ocho tiene la misma raíz: un índice con «..... 34» es ruido. La tabla de contenido digital se hace con enlaces.

### Importar y revisar la estructura

Al importar, la herramienta puede proponer qué párrafos son títulos de capítulo. Revisa la propuesta uno por uno; no la aceptes en bloque. Busca dos tipos de error: títulos que no detectó y párrafos que tomó por títulos, como una fecha suelta en negrita.

Después mira la **tabla de contenido**. Cuenta entradas. Comprueba el orden. Lee los textos: un título partido en dos líneas puede aparecer como dos entradas o con un salto extraño. Decide si los preliminares deben figurar; la dedicatoria en el índice suele sobrar.

En Teresa, los capítulos combinan número y título: «7. La noche del puente». Si en el original el número y el título son dos párrafos con estilo de encabezado, tendrá treinta y dos entradas en lugar de dieciséis. La corrección se hace uniendo ambos en un párrafo o marcando solo uno como encabezado.

### Estilos y elementos propios de la herramienta

La aplicación suele ofrecer temas y elementos como el título de capítulo, el primer párrafo, la separación de escenas, citas o listas. Úsalos por su función. Aplica un tema cuando la estructura esté correcta, no antes.

No intentes reproducir el diseño de tu libro impreso. El lector puede cambiar la letra; lo que se conserva mejor es la jerarquía: que un título se distinga de un párrafo, que una cita se distinga del texto, que una separación de escena sea visible. Todo lo demás es negociable.

### Imágenes

Las fotografías de Teresa necesitan tres decisiones. Primero, **resolución**: la versión para pantalla, preparada como viste en la clase sobre imagen, suficiente para que se vea bien ampliada sin inflar el archivo. Comprueba los requisitos de la tienda sobre tamaño y peso. Segundo, **tamaño en la página**: la herramienta puede ofrecer pocas opciones; elige la que haga legible la imagen en un teléfono. Tercero, **texto alternativo** y **pie**. Comprueba si la herramienta permite escribir texto alternativo; si no, incluye en el pie o en el texto la información necesaria.

Además, las fotos de pacientes, vecinos o casas de un pueblo pequeño pueden identificar a personas. En un libro de memorias sanitarias esto es especialmente delicado: la confidencialidad profesional y la protección de datos se rigen por normas que debes consultar. Cambiar un nombre no basta si el resto permite reconocer a alguien.

### Listas, notas, tablas y enlaces

Cuatro elementos concentran buena parte de los problemas, y conviene mirarlos uno por uno.

**Listas.** Una lista real tiene una numeración o unas viñetas que genera el sistema. Si se interrumpe con un párrafo explicativo, la numeración puede reiniciarse. Comprueba que el paso cuatro siga siendo el cuatro. En unas memorias sanitarias, una lista que describe un procedimiento desordenado puede confundir, y conviene además recordar al lector que el relato no es una instrucción clínica.

**Notas.** En pantalla, una nota se consulta pulsando su llamada y se vuelve con otro gesto. Prueba las dos direcciones en cada nota; con pocas no cuesta nada. Si hay notas muy largas, pregúntate si ese contenido no debería estar en el texto o en un apéndice.

**Tablas.** Son lo que peor se adapta a una pantalla estrecha. Una tabla de dos columnas suele aguantar; una de cinco se vuelve ilegible o se comprime. Considera convertirla en fichas o en párrafos con los nombres de los campos. No la conviertas en imagen: el texto dejaría de ampliarse, buscarse y leerse en voz alta.

**Enlaces.** Los enlaces internos sirven para la tabla de contenido y para remisiones como «véase el capítulo del puente». Los externos envejecen: una dirección que hoy funciona puede no existir el año próximo, y no puedes corregir un aparato ya en manos de un lector sin publicar una actualización. Incluye pocos, a fuentes estables, y compruébalos antes de generar. Respeta las reglas de la tienda sobre enlaces, que hay que verificar.

### Cubierta, metadatos y muestra

La cubierta se sube normalmente como imagen aparte del interior, con requisitos de dimensiones que fija la plataforma. Consúltalos y anótalos. Diseña pensando en la miniatura: en una lista de resultados el título se verá del tamaño de un sello. Si no se lee ahí, el problema no se arregla con un interior perfecto.

Los **metadatos** son la ficha del libro. Título y autor deben coincidir letra por letra entre cubierta, portada interior y formulario; una diferencia de subtítulo o de tilde puede causar rechazo o confusión. La descripción debe decir de qué trata el libro sin prometer lo que no hay. Las categorías y palabras clave tienen reglas propias de la tienda, que cambian; no uses nombres de otros autores ni marcas para atraer búsquedas.

La **muestra** que algunas tiendas ofrecen antes de comprar suele ser el comienzo del libro. Abre tu archivo y pregunta qué verá quien solo lea las primeras pantallas. Si son portada, derechos, dedicatoria, agradecimientos y un índice largo, casi no verá tu escritura. Mover parte de los preliminares al final es una decisión legítima y frecuente.

### La vista previa

![Ciclo de cuatro pasos de revisión: mirar en un dispositivo simulado, anotar el problema, corregir en el origen correcto y volver a generar](../../../assets/diagramas/clases/25-19-3.svg)

El ciclo insiste en el tercer paso: la corrección se hace donde vive la fuente. Si corriges dentro de la herramienta, el proyecto pasa a ser la fuente y tu documento queda desactualizado; si corriges en el documento, tendrás que reimportar y puede que rehagas ajustes. Decide una regla antes de la primera corrección y escríbela. El ciclo termina cuando una vuelta completa no produce hallazgos nuevos, no cuando te cansas.

En la vista previa, recorre los tamaños simulados que ofrezca, por ejemplo teléfono, tableta y lector de tinta electrónica. Cambia orientación, tamaño de letra y fondo cuando sea posible. Con una lista delante, mira:

- Que la tabla de contenido lleve a cada capítulo.
- Que cada capítulo empiece en pantalla nueva.
- Que no haya sangrías dobles ni líneas en blanco sobrantes.
- Que las separaciones de escena se vean.
- Que las listas conserven su numeración.
- Que las notas salten y permitan volver.
- Que las imágenes no se corten ni queden diminutas.
- Que las comillas, rayas y tildes estén bien.
- Que no haya palabras pegadas o cortadas raras.

La simulación es una aproximación. Si puedes, prueba además el resultado en un aparato o aplicación reales, con los medios que la plataforma ofrezca.

### El registro de problemas

Un problema anotado como «se ve mal» no se puede resolver. Cada entrada debe tener:

- Identificador y fecha.
- Dónde ocurre: capítulo y primeras palabras del párrafo.
- En qué entorno: tipo de vista y ajuste.
- Qué se ve y qué se esperaba.
- Causa probable.
- Gravedad: impide leer, molesta o es estética.
- Acción y estado.

Usa las primeras palabras del párrafo y no un número de página, porque no hay páginas estables. La gravedad ayuda a decidir: una tabla de contenido que no navega se corrige antes de publicar; un adorno ligeramente distinto en una vista puede aceptarse.

Distingue **error del archivo** de **limitación del entorno**. Si el fallo aparece en todas las vistas y desaparece al arreglar el original, era tuyo. Si aparece solo en una vista con un ajuste extremo y el original está limpio, probablemente sea del entorno; documenta y decide si vale la pena un diseño más sencillo que lo evite.

### Límites de la herramienta

No esperes control fino. Las opciones de diseño son reducidas a propósito. Las tablas complejas, las notas abundantes, las fórmulas, los poemas con sangrados y los libros muy ilustrados pueden no resolverse bien. En esos casos la alternativa es preparar un EPUB con otra herramienta, validarlo y revisar en el previsualizador de la plataforma.

Antes de invertir horas, haz la prueba con el peor capítulo. Si no sale, lo sabrás pronto.

### Pedir a otra persona que lea en su aparato

Tu vista previa tiene un sesgo: sabes dónde está todo. Una persona que abre el libro sin saberlo descubre otras cosas. Pide a una o dos que lean unos capítulos en el aparato o la aplicación que usen normalmente, con sus propios ajustes. No les pidas que opinen sobre el diseño; dales tareas concretas: ir al capítulo nueve desde el índice, abrir una nota y volver, ampliar una foto y decir qué ven en ella.

Recoge lo que hagan y no solo lo que digan. Si tardan en encontrar el índice, o no entienden que el adorno separa dos escenas, anótalo. Indica en el registro qué aparato y qué ajustes usaron. Un problema que aparece con letra muy grande es real: hay lectores que la necesitan.

Ten cuidado al repartir el archivo. Es un original inédito con relatos sobre personas. Envíalo solo a quien haga falta, pide que lo borre después y respeta las condiciones de la plataforma sobre copias anteriores a la publicación.

### Actualizar un libro ya publicado

Tarde o temprano alguien señalará una errata. El proceso de actualización debe ser el mismo que el de la primera edición, abreviado: corregir en la fuente, regenerar, revisar el punto y sus alrededores, comprobar el índice y subir la nueva versión según permita la plataforma. No supongas que quienes ya compraron el libro recibirán el cambio automáticamente; cómo se distribuyen las actualizaciones depende de las reglas vigentes.

Mantén una lista de cambios por versión. Si corriges un dato sobre salud o sobre una persona, considera avisarlo en una nota de la edición. Y no introduzcas en una «corrección de erratas» cambios grandes de contenido sin decirlo.

### Guardar y entregar

Conserva tres cosas: el documento fuente, el proyecto de la herramienta y el archivo generado, con fecha y versión en el nombre. Anota la versión de la aplicación. Si la herramienta se actualiza y cambia algo, podrás saber con qué se hizo cada edición.

Antes de subir, revisa los metadatos: título, subtítulo, autor, idioma, descripción. Deben coincidir con el interior y la cubierta. Declara lo que la plataforma pida sobre inteligencia artificial según sus condiciones vigentes, y en tu propio registro aunque no lo pida.

## Ejemplo guiado

El caso es inventado.

**Paso 1. Requisitos.** Teresa lee la ayuda oficial, escribe `requisitos.md` con la fecha y marca dos puntos que no encontró.

**Paso 2. Limpieza.** Sobre una copia, encuentra que los capítulos tienen número y título en párrafos separados y que las fechas de diario están en negrita. Un fragmento ficticio antes de limpiar:

> 7.
> LA NOCHE DEL PUENTE
> &emsp;&emsp;Llamaron a las tres. El río había cubierto el camino.

Después:

> 7. La noche del puente
>
> Llamaron a las tres. El río había cubierto el camino.

El título queda en un solo párrafo con estilo de encabezado, sin mayúsculas tecleadas, y el primer párrafo sin espacios iniciales.

**Paso 3. Importación.** La herramienta propone dieciocho capítulos. Dos son fechas en negrita. Teresa las desmarca y vuelve al original para darles un estilo de párrafo propio, de modo que no vuelva a ocurrir.

**Paso 4. Elementos.** Ajusta las listas de material del botiquín y coloca las dos fotos tras los párrafos que las mencionan. Reemplaza el nombre de una paciente y, además, cambia detalles que la harían reconocible; lo consulta con un profesional y lo anota.

**Paso 5. Vista previa.** En teléfono, una foto horizontal de un grupo se ve demasiado pequeña. En tinta electrónica, la otra pierde las sombras. La lista numerada de un capítulo reinicia en uno tras un párrafo intercalado.

**Paso 6. Registro.** Entradas, resumidas: foto de grupo, «molesta», recortar la versión digital con su consentimiento; sombras, «estética», aclarar la derivada; lista, «molesta», corregir en el original y reimportar.

**Paso 7. Segunda vuelta.** Corrige, regenera y revisa los tres puntos y los capítulos vecinos. Aparece un problema nuevo: una nota que quedó sin enlace tras reimportar. Lo anota y lo corrige.

**Resultado.** Archivo generado con fecha, registro con cuatro incidencias cerradas, una aceptada con razón, y una pregunta pendiente a la ayuda de la plataforma sobre texto alternativo.

### Segundo caso: la lista que se rompe

Un capítulo de Teresa, inventado como todo el libro, describe cómo preparaba su maletín antes de una guardia. En el original escribió los números a mano y, entre el paso dos y el tres, contó una anécdota:

> 1. Revisar la linterna.
>
> 2. Contar las gasas.
>
> La noche que olvidé contarlas aprendí a hacerlo dos veces.
>
> 3. Cargar el termo.

Al convertirlos en lista automática, el programa de texto continúa bien la numeración solo si se le indica que el tercero sigue a la anterior. Teresa lo hace, reimporta y en la vista previa el último paso aparece como «1». La causa probable es que la herramienta interpretó dos listas separadas. Prueba tres soluciones en una copia: integrar la anécdota como parte del segundo elemento, moverla después de la lista o abandonar la numeración y narrar los pasos en prosa.

Elige mover la anécdota después. El orden de los pasos queda intacto y la frase sobre las gasas, al final, cierra mejor. Lo anota: «lista reiniciada tras párrafo intercalado; resuelto reordenando; comprobado en teléfono y tableta». La solución no fue técnica sino editorial, y la autora pudo aceptarla porque el sentido no cambiaba. Si hubiera cambiado, habría buscado otra.

## Práctica

**Materiales.** El texto de prueba del bloque o un capítulo propio, Kindle Create descargado de su sitio oficial si está disponible para tu equipo, la documentación oficial y, si no puedes usarla, otra herramienta que genere un libro reajustable con vista previa, declarándolo. No hace falta publicar nada ni aceptar condiciones comerciales para completar el taller.

**Tiempo estimado.** Unas dos horas y media.

1. **Requisitos (25 minutos).** `requisitos.md` con fecha y pendientes.
2. **Limpieza (25 minutos).** Copia `prueba-kindle.docx` limpia.
3. **Importación y estructura (20 minutos).** Cuenta capítulos y revisa el índice.
4. **Elementos (20 minutos).** Lista, nota, imagen y separación de escena.
5. **Vista previa (30 minutos).** Recorre tres vistas con la lista.
6. **Registro y corrección (30 minutos).** `problemas.md` y segunda vuelta.

**Entregables.** Requisitos, copia limpia, proyecto y archivo generado, y registro de problemas.

## Ejercicios

**1. Qué es portable.** Haz una tabla con lo que conservarías si tuvieras que publicar en otra tienda.

*Criterio de aceptación:* distingue texto, estructura, ajustes de diseño y archivo generado.

*Solución comentada:* texto y estructura del documento fuente viajan; los ajustes hechos solo en la herramienta y el archivo propio pueden no viajar.

**2. Capítulos fantasma.** Introduce una línea en negrita con estilo de encabezado y observa el índice.

*Criterio de aceptación:* predices el efecto y lo corriges en el original.

*Pista:* cualquier párrafo con ese estilo es candidato a capítulo.

**3. Entrada de registro.** Convierte «las fotos se ven raras» en una entrada completa.

*Criterio de aceptación:* otra persona podría reproducir el problema.

**4. Archivo o entorno.** Para tres síntomas, propón cómo averiguar de quién es la causa.

*Criterio de aceptación:* cada prueba cambia una sola cosa.

*Solución comentada:* reducir a un archivo de una página, cambiar de vista y comparar con un EPUB del mismo texto son tres pruebas útiles.

**5. Lectura de condiciones.** Elige una condición de publicación y explica en tus palabras qué te permite y qué te impide.

*Criterio de aceptación:* cita la fuente y la fecha, y señala lo que no entiendes en vez de suponerlo.

**6. Privacidad.** Revisa un pasaje con una persona real y describe qué datos la identificarían juntos.

*Criterio de aceptación:* propones cambios sin falsear el sentido y dices cuándo pedirías consentimiento.

*Pista:* oficio, edad, lugar y fecha combinados identifican más que el nombre.

**7. Segunda vuelta.** Tras corregir, define qué vuelves a mirar además de lo corregido.

*Criterio de aceptación:* incluyes la tabla de contenido y el capítulo siguiente a cada cambio.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Índice con entradas dobles | Número y título como dos encabezados | Unir o dejar un solo encabezado |
| Sangrías dobles | Tabuladores heredados | Limpiar en una copia antes de importar |
| Números de página en mitad del texto | Cabeceras o pies pegados al cuerpo | Eliminarlos del documento |
| Imagen diminuta | Poca consideración de pantalla pequeña | Recortar o elegir un tamaño mayor |
| Correcciones perdidas al reimportar | Dos fuentes a la vez | Fijar la fuente y escribir la regla |
| Archivo que no sirve en otra tienda | Formato propio de plataforma | Mantener además un EPUB estándar |
| Condición aceptada sin leer | Prisa en el proceso de publicación | Leer, fechar y decidir antes de subir |

Los dos errores más graves no son de maquetación. Uno es aceptar condiciones sin entenderlas, que puede limitar lo que haces con tu libro. El otro es exponer a personas reconocibles en un libro de memorias. Ninguna vista previa los detecta.

En lo técnico, el que más se repite es corregir en dos sitios. Se nota solo cuando reaparece una errata que creías eliminada.

## Autoevaluación

**1. ¿En qué se diferencia una herramienta de plataforma de un editor de EPUB?**

<details><summary>Respuesta</summary>

La primera prepara el contenido según las reglas y para el canal de quien la ofrece; el segundo edita un formato estándar que puede usarse en varios canales.

</details>

**2. ¿Por qué se verifican los requisitos antes de limpiar?**

<details><summary>Respuesta</summary>

Porque determinan formatos, tipo de libro e imágenes admitidas; limpiar sin saberlo puede obligar a repetir.

</details>

**3. ¿Cuándo elegirías réplica impresa?**

<details><summary>Respuesta</summary>

Cuando la disposición de la página es esencial y se asume que en pantallas pequeñas la lectura será menos cómoda y menos adaptable.

</details>

**4. ¿Por qué no usar números de página en el registro?**

<details><summary>Respuesta</summary>

Porque un libro reajustable no tiene páginas estables; las primeras palabras de un párrafo localizan el problema.

</details>

**5. ¿Qué haces si un fallo aparece solo en una vista?**

<details><summary>Respuesta</summary>

Comprobar con un caso reducido y otro ajuste si depende del archivo; si es del entorno, documentarlo y valorar un diseño más simple.

</details>

**6. ¿Qué debes conservar tras generar el archivo?**

<details><summary>Respuesta</summary>

El documento fuente, el proyecto, el archivo generado con fecha y la versión de la aplicación.

</details>

**7. ¿Qué demuestra una vista previa sin problemas?**

<details><summary>Respuesta</summary>

Que no se detectaron en las simulaciones revisadas. No garantiza el comportamiento en todos los aparatos ni que se cumplan las condiciones de la tienda.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| herramienta de plataforma | platform tool | Programa de un distribuidor para preparar libros según sus reglas |
| reajustable | reflowable | Contenido que se adapta a pantalla y preferencias |
| réplica impresa | print replica | Libro digital que conserva la disposición de la página |
| previsualizador | previewer | Aplicación o función que simula la presentación |
| KPF | Kindle Package Format | Formato de paquete asociado a Kindle Create; verificar vigencia |
| tabla de contenido | table of contents | Lista enlazada de las divisiones del libro |
| metadatos | metadata | Datos descriptivos como título, autor e idioma |
| registro de problemas | issue log | Lista de hallazgos con lugar, causa y estado |

## Evidencia y criterio de aceptación

El artefacto es un archivo preparado en la herramienta, con revisión en vista previa y notas de problemas.

Lista de verificación:

- Requisitos consultados y fechados, con pendientes marcados.
- Documento fuente limpio y conservado.
- Tabla de contenido completa y navegable.
- Al menos tres vistas revisadas con la lista.
- Registro con lugar, entorno, gravedad y estado.
- Una segunda vuelta documentada.
- Regla de fuente única escrita.

Rúbrica:

- **Insuficiente:** archivo generado sin revisión registrada.
- **Suficiente:** estructura correcta, vista previa revisada y problemas anotados.
- **Sólido:** además, causas distinguidas, portabilidad prevista y condiciones leídas y fechadas.

## Límites

La clase no describe los menús ni las funciones actuales de Kindle Create, y no afirma formatos, idiomas, precios, regalías ni políticas como vigentes: cambian, no se reproducen en esta clase y debes revisarlos y fechar tu consulta. No se enseña el proceso de publicación ni la estrategia comercial.

Los usos tipográficos descritos son convenciones habituales del libro en español, adaptadas a la pantalla; no son normas de la plataforma.

Si usas IA para limpiar o resumir, compara con el original, no subas relatos con datos de salud a servicios externos y declara el uso según las condiciones de la tienda y tu propio registro.

En accesibilidad, texto reajustable, encabezados reales y descripciones de imágenes son el mínimo; no lo garantiza la herramienta. En ética y derechos, las memorias sobre terceros exigen cuidado con la intimidad, y las fotografías requieren permiso de quien corresponda según la ley aplicable.

### Preguntas frecuentes

**¿Puedo subir directamente un EPUB sin usar esta herramienta?** Depende de los formatos que la plataforma admita cuando publiques; consúltalos. Muchos autores preparan un EPUB validado y lo revisan en el previsualizador.

**¿Sirve para el libro en papel?** La preparación del papel tiene requisitos propios. Comprueba en la documentación qué ofrece hoy la herramienta y no lo des por supuesto.

**¿Tengo que publicar para hacer la práctica?** No. Puedes generar el archivo y previsualizarlo sin enviar nada.

**¿La herramienta revisa la ortografía y el contenido por mí?** No cuentes con ello. Aunque señale algunas cosas, la corrección del texto es un trabajo anterior y aparte. Llega a esta etapa con el manuscrito corregido; cada cambio tardío obliga a regenerar y a volver a mirar.

**¿Qué hago si la tienda me avisa de un problema que yo no veo?** Lee el aviso completo, localiza el ejemplo que cite, reprodúcelo en el previsualizador con el archivo exacto que subiste y no con tu copia de trabajo, y anótalo en el registro. Si no logras reproducirlo, pide detalles por el canal de ayuda de la plataforma antes de cambiar cosas al azar, porque cada cambio sin diagnóstico puede introducir un fallo nuevo.

**¿Cuándo debo parar de revisar?** Cuando una vuelta completa por la lista, en las vistas que decidiste, no produce hallazgos de gravedad y los restantes están aceptados por escrito. Fijar ese criterio al principio evita publicar con prisa o no publicar nunca.

**¿Conviene mantener dos libros, uno de plataforma y otro estándar?** Solo si ambos salen de la misma fuente y tienes un paso escrito para actualizar los dos. Mantenerlos a mano por separado garantiza que se distancien con la primera corrección.

**¿Qué hago si la herramienta deja de estar disponible para mi equipo?** Por eso el documento fuente se conserva limpio y al día. Con estilos reales puedes generar un EPUB con otra herramienta, validarlo y revisarlo, y solo tendrás que rehacer las decisiones de diseño que hayas anotado. Si corregiste únicamente dentro del proyecto, exporta o copia el texto mientras puedas y compáralo con tu documento antes de dar ninguno por bueno.

**¿Sirve este registro para otros libros?** Sí. Las causas que se repiten, como encabezados mal usados, pasan a tu lista de limpieza inicial, y así el siguiente manuscrito llega a la herramienta con menos problemas.

## Fuentes

- Ayuda oficial de Kindle Direct Publishing y documentación de Kindle Create. Respalda formatos, requisitos y condiciones vigentes. (verificada: https://www.amazon.com/Kindle-Create/b?node=18292298011; consultada el 2026-12-25).
- Documentación oficial de Kindle Previewer y guía de publicación de Kindle. Respalda la revisión en dispositivos simulados. (verificada: https://kdp.amazon.com/en_US/help/topic/G202131170 , https://kdp.amazon.com/en_US/help/topic/G200645680; consultada el 2026-12-25).
- W3C, EPUB 3.3. Respalda qué es un libro digital estándar y reajustable. (oficial; verificada: https://www.w3.org/TR/epub-33/; consultada el 2026-12-25).
- W3C, Web Content Accessibility Guidelines (WCAG) 2.2. Respalda criterios de estructura y texto alternativo. (oficial; verificada: https://www.w3.org/TR/WCAG22/; consultada el 2026-12-25).
- Documentación oficial de EPUBCheck. Respalda la validación de EPUB. (verificada: https://www.w3.org/publishing/epubcheck/; consultada el 2026-12-25).

## Conexiones y siguiente paso

Se relaciona con Vellum y herramientas de maquetación sencillas, por la maquetación guiada, y con Ebooks en Kindle y conversión, donde se estudia el ecosistema con más detalle. La publicación en sí pertenece a Autopublicación y plataformas online. La calidad final se sistematiza en QA digital.

La siguiente, Sigil, abre la caja: en vez de preparar un libro a través de la interfaz de una tienda, editarás un EPUB por dentro y verás los archivos que hacen que un libro digital tenga índice, orden y estilo.

---

<div align="center">

**[← Clase 25.18](../../25/18/README.md) · [📘 Bloque 25](../../../partes/25-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 25.20 →](../../25/20/README.md)**

[⏮ Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [Bloque 26 ⏭](../../../partes/26-tipografia-diseno-y-produccion-fisica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
