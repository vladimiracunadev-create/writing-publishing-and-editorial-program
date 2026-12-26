<div align="center">

# 📗 Clase 30.06 — Registros MARC en la práctica

**Bloque 30 · Bibliotecología, catalogación y preservación · clase 6 de 24**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 30.05](../../30/05/README.md) · [📘 Bloque 30](../../../partes/30-bibliotecologia-catalogacion-y-preservacion.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 30.07 →](../../30/07/README.md)**

[⏮ Bloque 29](../../../partes/29-revistas-y-publicaciones-seriadas.md) · [Bloque 31 ⏭](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md)

</div>

---

**Roles que más usan esta parte:** [Indexador/a y documentalista](../../../roles/indexador-documentalista.md) · [Bibliotecario/a y catalogador/a](../../../roles/bibliotecario-catalogador.md) · [Archivista y especialista en preservación digital](../../../roles/archivista-preservacion-digital.md) · [Mediador/a lector y bibliotecario/a escolar](../../../roles/mediador-lector-bibliotecario-escolar.md)

## Antes de empezar

En Catalogación descriptiva: RDA e ISBD redactaste la descripción de un libro con la fuente de cada dato. En la clase Registros MARC, del bloque de metadatos, conociste el formato desde la perspectiva de quien publica: qué es un registro y por qué las bibliotecas lo usan. Ahora vas a construir registros tú, campo por campo, y a comprender las decisiones pequeñas que hacen que funcionen o fallen.

Necesitas tres libros de tu colección de práctica, las descripciones de esos libros hechas como en la clase anterior (si no las tienes, hazlas ahora), y un editor de texto o una herramienta de catalogación. Sirven para aprender programas de código abierto con sus manuales, y la documentación oficial de MARC 21 de la Biblioteca del Congreso se puede consultar en línea.

El caso es ficticio: Claudio Riquelme, auxiliar en una biblioteca comunitaria, debe cargar en su catálogo tres libros. El primero es *La huerta en invierno*, de la inventada Ana Morales; el segundo, una traducción, *El faro de los ausentes*; el tercero, un libro de una serie local. Cometerá un par de errores que tú verás venir. Tu producto es `registros-marc.md`: tres registros MARC completos y validados.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar la estructura de un registro MARC 21 bibliográfico: cabecera, campos de control, campos de datos, indicadores y subcampos.
2. Colocar cada dato de una descripción en su campo y subcampo.
3. Elegir correctamente los indicadores más frecuentes, incluido el de caracteres que no se tienen en cuenta al ordenar.
4. Distinguir campos de descripción, de puntos de acceso, de materia, de clasificación y de ejemplar.
5. Validar un registro y diferenciar errores de sintaxis de errores de contenido.
6. Revisar el registro tal como lo verá una persona en el catálogo.

## Por qué importa

Una descripción en prosa puede ser perfecta y, sin embargo, inservible para un sistema. El sistema no sabe que «Ana Morales» es autora si el dato no está en el lugar que la anuncia como tal; no sabe qué ordenar por «huerta» si el artículo «La» no se excluye; no sabe qué materia buscar si la anotaste en una nota.

El formato MARC ha permitido a las bibliotecas compartir registros durante décadas. Un registro bien hecho se reutiliza en muchos catálogos; uno mal hecho se copia con sus fallos. Para quien publica, entender el formato explica por qué un catálogo pide datos tan concretos y por qué un error de metadatos en el origen se arrastra.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Etiquetas | Número de tres cifras que dice qué es el campo | Permite que cualquier sistema lea el dato |
| Indicadores | Dos posiciones con un código | Controlan presentación y ordenación |
| Subcampos | Letras o cifras tras un delimitador | Separan partes de un mismo dato |
| Campos fijos | Posiciones con códigos | Permiten filtrar por lengua, país o fecha |
| Puntos de acceso | Campos que se indizan para buscar | Si falta uno, la búsqueda no encuentra |
| Validación | Control de sintaxis y obligatorios | No garantiza que el dato sea verdadero |

## La idea, paso a paso

### Qué es MARC

**MARC**, de *Machine-Readable Cataloging*, es una familia de formatos para representar e intercambiar información bibliográfica de modo que los programas la puedan leer. **MARC 21** es la versión más extendida, mantenida por la Biblioteca del Congreso de Estados Unidos con la participación de otras instituciones. Se actualiza periódicamente.

Tiene formatos para distintos tipos de datos: bibliográficos, de autoridad, de fondos o ejemplares, de clasificación y de comunidad. En esta clase usamos el bibliográfico. El formato de autoridades aparece en la siguiente.

No confundas MARC con las reglas de catalogación. Las reglas, como RDA, dicen qué registrar y cómo decidirlo; MARC da las casillas. Puedes llenar casillas correctas con datos mal decididos.

### La estructura de un registro

Un registro bibliográfico tiene tres partes.

La **cabecera**, o líder, es una secuencia de posiciones fijas con información sobre el registro: su longitud, su tipo, el nivel bibliográfico, el grado de detalle. En los programas modernos se rellena en parte sola, pero algunas posiciones importan: el tipo de registro y el nivel dicen si es un libro, un recurso sonoro o una publicación seriada.

Los **campos de control**, con etiquetas que empiezan por 00, no llevan indicadores ni subcampos. El 001 es el número de control del registro en el sistema; el 008 contiene códigos en posiciones fijas, como fechas, país de publicación y lengua.

Los **campos de datos**, con etiquetas de 010 en adelante, tienen dos indicadores y uno o más subcampos.

![Cuatro capas anidadas: el registro contiene campos, cada campo tiene indicadores y subcampos, y los subcampos guardan datos](../../../assets/diagramas/clases/30-06-1.svg)

Las capas muestran que la precisión crece hacia dentro: la etiqueta dice qué tipo de dato es, los indicadores cómo tratarlo y los subcampos sus partes. Sostienen que un error en cualquier nivel afecta a la recuperación. Deja de valer para los campos de control, que no tienen indicadores ni subcampos, y para representaciones como MARCXML, que muestran la misma estructura con etiquetas de marcado distintas.

### Cómo se escribe en un editor

Las herramientas y los manuales muestran los campos con convenciones distintas. Aquí usaremos esta: etiqueta, los dos indicadores (con «#» para un espacio en blanco) y los subcampos con el signo dólar. Por ejemplo, inventado:

- 100 1# $a Morales, Ana, $e autora.
- 245 13 $a La huerta en invierno / $c Ana Morales.

Fíjate en que la puntuación de la descripción se incluye dentro del contenido, según las convenciones de MARC 21 con ISBD: el « / » antecede a la mención de responsabilidad. Algunas instituciones han adoptado registros sin puntuación al final de subcampos; la práctica de tu red decide.

### El mapa de campos principales

No necesitas memorizar centenares de etiquetas. Con estas puedes catalogar la mayoría de libros, y el resto se consulta.

- 020: ISBN. Subcampo $a para el número; en ediciones distintas puede repetirse.
- 040: fuente de la catalogación, con la lengua de catalogación y la agencia.
- 041: códigos de lengua, útil en traducciones.
- 080: número de la CDU.
- 082: número de la clasificación Dewey.
- 100: punto de acceso principal de persona.
- 245: título y mención de responsabilidad.
- 246: formas variantes del título.
- 250: mención de edición.
- 264: publicación, distribución, fabricación y fecha de copyright.
- 300: descripción física.
- 336, 337 y 338: tipo de contenido, de medio y de soporte.
- 490: mención de serie transcrita.
- 500: nota general; 505 para contenido; 520 para resumen; 546 para lengua.
- 600, 650, 651 y 655: materias de persona, temáticas, geográficas y de género o forma.
- 700 y 710: puntos de acceso adicionales de personas y entidades.
- 830: punto de acceso de la serie.
- 856: ubicación y acceso electrónico.

Las etiquetas con 9 se reservan para uso local: cada biblioteca decide, y eso conviene documentarlo porque otros sistemas pueden no entenderlas.

### El campo 245 y sus indicadores

El 245 es el más visible. Sus indicadores dicen dos cosas distintas.

El **primer indicador** señala si el título debe generar un punto de acceso adicional: 0 significa que no, 1 que sí. La regla general, con un 100 presente, suele ser 1, porque el título se busca además de la autoría. Cuando no hay autoría principal, el título se convierte en el acceso principal y el indicador cambia según las reglas.

El **segundo indicador** indica cuántos caracteres del comienzo se deben ignorar al ordenar. En español, para «La huerta en invierno», se ignoran «La » (la L, la a y el espacio): tres caracteres, por lo que el indicador es 3. Para «El faro de los ausentes», 3; para «Los días largos», 4; para «Una carta», 4. Si el título no empieza con artículo, 0.

Se cuentan el espacio y, cuando existan, signos que antecedan al texto. Los manuales detallan casos como los signos de apertura de interrogación o las tildes. No confíes en la intuición: comprueba el orden resultante.

Los subcampos habituales son $a para el título, $b para el subtítulo o complemento, $c para la responsabilidad, $n y $p para número y nombre de parte.

**Ejemplo inventado.**

- 245 13 $a La huerta en invierno : $b guía para sembrar cuando hace frío / $c Ana Morales ; ilustraciones de Pedro Sanz.

**Contraejemplo.** Un registro con 245 10 y título «La huerta en invierno». El sistema lo ordenará por la «L», lejos de los demás libros sobre huertas y junto a todos los títulos que comienzan por «La».

### Autoría y puntos de acceso

El 100 contiene el nombre autorizado de la persona principal. Su primer indicador dice la forma del nombre: 0 si se ordena por nombre de pila, 1 si por apellido, 3 si es una familia. Para «Morales, Ana», 1.

Las demás personas con responsabilidad importante van en 700: la ilustradora, el traductor, el prologuista. Cada una con su función, mediante el término en $e o el código en $4, como «trl» para traducción o «ill» para ilustración.

La transcripción «ilustraciones de Pedro Sanz» está en el 245 $c; el acceso normalizado «Sanz, Pedro» va en 700. Son cosas distintas: una reproduce el libro, la otra permite buscar y agrupar.

### Publicación, descripción física y serie

El 264 usa el segundo indicador para señalar la función: 1 para la publicación, 4 para la fecha de copyright, entre otros. Sus subcampos son $a lugar, $b nombre y $c fecha.

- 264 #1 $a Valparaíso : $b Ediciones Faro, $c 2023.
- 264 #4 $c ©2022

Un registro antiguo puede usar el 260, que todavía se encuentra en muchos catálogos.

El 300 registra extensión, detalles físicos y dimensiones: $a 120 páginas : $b ilustraciones en color ; $c 24 cm.

La serie se transcribe en 490 tal como aparece. Si la biblioteca quiere que la serie sea buscable de modo normalizado, se usa el 490 con indicador 1 y se añade el 830.

### Lengua y campos fijos

En un libro traducido, el 041 indica la lengua del texto y la del original: por ejemplo, con primer indicador 1 para señalar que es traducción, $a spa (español) $h por (portugués). En el 008, las posiciones 35 a 37 recogen el código de lengua y las 15 a 17 el país de publicación. Los códigos de lengua y país son listas oficiales; usa el código exacto.

Estos datos parecen invisibles y permiten filtros muy usados: mostrar solo libros en portugués, o publicados en un país, o de un intervalo de años. Un 008 mal rellenado hace desaparecer libros de esos filtros.

### Materias y clasificación

El 650 recoge materias temáticas. Su segundo indicador señala de qué lista proceden: 0 para los encabezamientos de la Biblioteca del Congreso, 4 para no especificada, 7 para una fuente que se indica en el subcampo $2. Si usas una lista en español, suele corresponder el 7 con su código.

- 650 #7 $a Horticultura $2 (código de la lista usada)

El 082 recoge el número Dewey y el 080 el de la CDU. No son materias: son clasificaciones. La signatura de estantería suele registrarse además en los datos de ejemplar.

### Lo que no está en el registro bibliográfico

El código de barras, la ubicación, el estado de préstamo y las notas sobre el ejemplar pertenecen a los **datos de ejemplar o fondos**, no a la descripción de la manifestación. Cada sistema los gestiona en campos o tablas propios. Confundirlos hace que una nota como «falta la portada» se comparta con quienes tienen otro ejemplar sano.

### Copiar registros

Muchas bibliotecas no catalogan desde cero: importan registros de una fuente, mediante protocolos como Z39.50 o SRU, o desde servicios cooperativos. Ahorra trabajo y exige revisión. Comprueba que el registro corresponde a tu edición, que las materias usan tu lista, que los campos locales ajenos se eliminan y que las condiciones de reutilización lo permiten.

### Plantillas: ahorrar sin heredar errores

La mayoría de programas permite crear plantillas por tipo de material, con los campos que casi siempre se usan y algunos valores fijos, como la agencia catalogadora o el código de lengua por defecto. Una buena plantilla ahorra tiempo y evita omisiones. Una mala multiplica errores: si trae «spa» por defecto, las traducciones y los libros en otras lenguas saldrán en español sin que nadie lo note; si trae un año, se heredará hasta que alguien mire.

La regla prudente es dejar vacíos en la plantilla los datos que cambian de un libro a otro y prellenar solo los que nunca cambian en tu colección. Revisa la plantilla cuando detectes el mismo error dos veces.

### Validar

![Secuencia de cinco pasos para crear un registro MARC: describir, mapear a campos, codificar, validar y revisar en el catálogo](../../../assets/diagramas/clases/30-06-2.svg)

El flujo lleva del ejemplar al catálogo. Sostiene que la validación automática es un paso, no el final: tras ella hay que mirar el resultado. Deja de valer en sistemas que rellenan automáticamente muchos campos a partir de formularios, donde los pasos se esconden pero siguen ocurriendo.

Un validador puede detectar campos obligatorios ausentes, indicadores no permitidos, subcampos inexistentes, códigos de lengua que no están en la lista o un ISBN con dígito de control incorrecto. No puede saber si la autora es la correcta, si el año es el de la edición o si la materia describe el libro.

![Cuatro cuadrantes que cruzan si el registro es sintácticamente válido y si sus datos son correctos](../../../assets/diagramas/clases/30-06-3.svg)

La matriz ordena los problemas. Sostiene que el caso más peligroso es el registro válido y falso, porque ninguna alarma suena. Deja de valer como clasificación de la gravedad en general: un error formal que impide la carga puede ser urgente aunque el dato sea bueno. Para detectar el cuadrante falso hacen falta comparación con el ejemplar y muestreo por otra persona.

### El registro visto por el público

Carga el registro y búscalo como lo haría alguien: por título sin artículo, por apellido, por tema, por serie. Mira la ficha pública: ¿se lee la traducción?, ¿aparece la serie?, ¿el subtítulo está donde debe?, ¿la portada es la de tu edición? Lo que un sistema muestra depende de sus reglas de visualización, que no son parte del formato.

### La cabecera y el 008, sin miedo

Los campos fijos asustan porque se escriben como una cadena de caracteres donde cada posición significa algo. La buena noticia es que no hace falta recordarlos: los programas presentan formularios con listas desplegables. La mala es que, si aceptas los valores por defecto, puedes declarar cosas falsas sin verlas.

En la cabecera, dos posiciones merecen atención. La posición 06 indica el tipo de registro, por ejemplo «a» para material textual. La 07 indica el nivel bibliográfico, por ejemplo «m» para una monografía o «s» para una publicación seriada. Si un anuario se codifica como monografía, el sistema no lo tratará como serie.

En el 008, entre otras cosas, se anota un tipo de fecha y una o dos fechas, el país de publicación y la lengua. El tipo de fecha distingue, por ejemplo, una publicación única de una serie en curso o de una fecha probable. Si tienes un año suplido e incierto, el código que elijas debe reflejarlo y el 264 debe coincidir. La coherencia entre campos fijos y variables es una de las comprobaciones más útiles que puedes hacer a mano: el año, la lengua y el país del 008 tienen que decir lo mismo que el 264 y el 041.

### Obligatorios, repetibles y niveles de detalle

Cada campo y subcampo se define como repetible o no. El 245 no se repite, porque cada registro tiene un título propiamente dicho; el 650 sí, porque puede haber varias materias; el 020 se repite cuando hay varios ISBN. Repetir un campo no repetible es un error que la validación suele detectar.

Qué es obligatorio depende del nivel de catalogación que adopte la institución. Un registro mínimo puede bastar para que el libro exista en el catálogo, y uno completo añade puntos de acceso, materias y notas. No confundas mínimo con incompleto a la ligera: decide de antemano qué nivel aplicas a cada tipo de material y por qué. Un fondo local único merece más detalle que un ejemplar de un manual muy difundido que ya tiene registros compartidos.

### Cómo se busca y cómo se indiza

El mismo registro alimenta índices distintos según cómo lo configure el sistema. Lo habitual es que haya un índice de autoría, que toma los campos 100 y 700 y sus equivalentes para entidades; un índice de título, que toma el 245 y las variantes; un índice de materias, los 6XX; un índice de identificadores, el 020 y el 022; y una búsqueda general por palabra que recorre casi todo.

Saber esto ayuda a diagnosticar. Si un libro no aparece al buscar por el traductor, comprueba que el nombre esté en un campo que el índice de autoría lea y no solo dentro del 245 $c. Si no aparece por serie, comprueba el 830. Si no aparece por el título de la cubierta, comprueba el 246. Muchas veces el dato está en el registro, pero en una casilla que el índice no mira.

Las configuraciones cambian entre sistemas. No des por sentado que un campo se indiza: pruébalo.

### Puntos de acceso para entidades y obras

No solo las personas tienen punto de acceso. Cuando una entidad es responsable, como una asociación, se usan el 110 o el 710, y un congreso tiene los suyos. Para relacionar ediciones de una misma obra cuyo título cambió, por ejemplo con una traducción, se usan puntos de acceso de título uniforme, como el 130 o el 240, según el caso. Las reglas de elección son parte de la política y conviene no improvisarlas.

El principio es sencillo: si alguien debe poder agrupar varias publicaciones por un mismo criterio, ese criterio tiene que estar en un campo pensado para ello y escrito siempre igual.

### Intercambio entre sistemas

Los registros viajan en formatos de intercambio. El más antiguo se basa en la norma ISO 2709 y es poco legible a simple vista; MARCXML expresa la misma estructura con marcado XML, más fácil de revisar y procesar. Los dos contienen los mismos campos.

Cuando importes un archivo de registros, revisa antes la codificación de caracteres. Si las tildes y la eñe aparecen como signos extraños, el problema es de codificación, no de catalogación, y cargar miles de registros así los estropea de forma difícil de deshacer. Carga primero una muestra pequeña, mírala en el catálogo y solo entonces el resto. Haz copia de seguridad antes de cualquier carga masiva.

### Decidir reglas locales

Cada biblioteca necesita un documento corto que responda: qué nivel de catalogación aplica a cada tipo de material, qué lista de materias usa y con qué código en el subcampo de fuente, qué campos locales emplea y qué significan, cómo trata las series, cómo forma la signatura y quién revisa. Sin ese documento, los registros dependen de la persona de turno.

### Revisar un registro ajeno: un ejemplo

Este ejemplo es ficticio. Claudio importa un registro de *La huerta en invierno* de otra institución. Antes de aceptarlo lo recorre campo por campo: el 250 dice «primera edición», pero su ejemplar dice segunda; el 300 indica 128 páginas y el suyo tiene 144; el 650 usa una lista en inglés; hay un 952 con una ubicación ajena. No es el mismo libro, o no es la misma manifestación: el registro pertenece a la primera edición. Lo usa como base, corrige edición, fecha, extensión e ISBN, sustituye materias y borra el campo local. El ahorro fue real, pero solo después de leerlo entero.

### MARC y el futuro

Existen iniciativas para pasar a modelos de datos enlazados, como BIBFRAME. La Biblioteca del Congreso ha convertido su catálogo y prevé una convivencia durante un periodo de transición. Aprender MARC sigue teniendo sentido porque hoy es el formato más usado en muchas bibliotecas, y aprender a pensar en entidades y relaciones prepara para lo que venga.

## Ejemplo guiado

### Caso 1: el registro de *La huerta en invierno*

Datos ficticios. Descripción previa: título «La huerta en invierno», subtítulo «guía para sembrar cuando hace frío», autora Ana Morales, ilustraciones de Pedro Sanz, segunda edición, Temuco, Ediciones Raíz, 2024, 144 páginas, 23 cm, colección Cuadernos verdes número 3, texto en español.

**Antes: el primer intento de Claudio.**

- 100 0# $a Ana Morales
- 245 10 $a La huerta en invierno guía para sembrar cuando hace frío
- 650 #4 $a plantar, huerta, invierno, frío
- 500 ## $a Segunda edición. Colección Cuadernos verdes 3.

**Qué falla.** El nombre está en orden directo y con indicador de nombre de pila; el artículo no se excluye; el subtítulo no está en $b; las materias son palabras libres en una sola cadena; edición y serie están en una nota, donde no se buscan.

**Después.**

- 041 0# $a spa
- 100 1# $a Morales, Ana, $e autora.
- 245 13 $a La huerta en invierno : $b guía para sembrar cuando hace frío / $c Ana Morales ; ilustraciones de Pedro Sanz.
- 250 ## $a Segunda edición.
- 264 #1 $a Temuco : $b Ediciones Raíz, $c 2024.
- 300 ## $a 144 páginas : $b ilustraciones ; $c 23 cm.
- 490 1# $a Cuadernos verdes ; $v 3
- 650 #7 $a Horticultura $2 (lista adoptada)
- 700 1# $a Sanz, Pedro, $e ilustrador.
- 830 #0 $a Cuadernos verdes ; $v 3.

Falta el ISBN porque el ejemplo no lo tiene. Claudio no inventa uno: deja el campo fuera y lo anota.

**Comprobación.** Busca «huerta» y aparece; busca «Sanz» y aparece; la serie agrupa el número 3 con los otros dos. La ficha muestra la edición en su lugar.

### Caso 2: una traducción

*El faro de los ausentes*, inventado, traducido del francés. Claudio registra 041 1# $a spa $h fre, el 100 para la autora, el 700 para el traductor con la función correspondiente, el título original en una nota o en un punto de acceso según la regla y el 264 con la fecha de esta edición. Se olvida del 008: el sistema muestra «lengua desconocida». Cuando filtran por traducciones del francés, el libro no aparece. Corrige las posiciones de lengua y país y vuelve a buscar.

### Caso 3: la serie que se fragmenta

La biblioteca ficticia tiene cinco números de *Cuadernos verdes*. Claudio busca la serie y solo aparecen tres. Abre los registros: en uno, la serie está escrita «Cuadernos Verdes» en el 490 sin indicador de acceso; en otro, «Cuadernos verdes. Serie huerta», en una nota.

La corrección se hace en tres movimientos. Primero, comparar con los ejemplares cómo aparece la serie impresa y conservar esa transcripción en el 490 de cada registro. Segundo, fijar la forma normalizada del acceso en el 830, igual en los cinco, con el número de volumen. Tercero, anotar la forma en la política local para que el número seis entre ya bien. La transcripción puede variar porque los libros varían; el acceso no.

Claudio aprende a separar lo que se copia del libro de lo que se normaliza para buscar, que es la misma distinción que hacía con el nombre de la ilustradora.

## Práctica

### Taller: tres registros completos

**Materiales.** Tres libros con sus descripciones; documentación de MARC 21; un editor o programa de catalogación de práctica; lista de materias elegida. Tiempo: 120 minutos.

1. **Mapa (20 min).** Para cada dato de la descripción, escribe etiqueta y subcampo antes de codificar.
2. **Registro (45 min).** Escribe los tres registros en texto con la convención de la clase.
3. **Indicadores (10 min).** Justifica en una línea cada indicador del 100, el 245, el 264 y el 650.
4. **Validación (15 min).** Pasa por un validador o revisa con una lista de obligatorios. Anota cada aviso.
5. **Vista pública (20 min).** Carga en un sistema de práctica o simula la ficha. Busca por tres accesos.
6. **Revisión cruzada (10 min).** Otra persona compara con los ejemplares.

**Entregables.** `registros-marc.md` con los tres registros y `validacion.md` con avisos, correcciones y búsquedas realizadas.

**Regla de honestidad.** No rellenes un campo para que el registro se vea completo. Si no hay ISBN, no hay 020.

## Ejercicios

### 1. Cuenta los caracteres

Di el segundo indicador de: «Los árboles caídos», «Un año sin lluvia», «Aves de la costa», «La otra orilla».

**Criterio:** 4, 3, 0 y 3, con la cuenta explicada. **Pista:** incluye el espacio posterior al artículo; «Un » son tres caracteres y «Los » cuatro.

### 2. Ubica los datos

Coloca: un prólogo de otra persona, la colección, el ISBN de tapa dura, el subtítulo, una nota sobre fotografías en blanco y negro.

**Criterio:** 700 con función, 490 y en su caso 830, 020, 245 $b y 300 $b o nota según corresponda. **Solución comentada:** si las fotografías son un detalle físico, van en 300 $b; una observación sobre su origen, en 500.

### 3. Encuentra el error semántico

Un registro válido tiene año de copyright como fecha de publicación. Explica cómo lo detectarías.

**Criterio:** comparación con el ejemplar y revisión por muestra. **Pista:** el validador no puede saberlo.

### 4. Limpia un registro copiado

Te llega un registro con materias en otra lengua, campos 9XX ajenos y una ubicación de otra biblioteca. Indica qué harías con cada uno.

**Criterio:** verificar correspondencia con la edición, adaptar materias, retirar campos locales y ubicación.

### 5. Ejemplar o manifestación

Decide dónde va: «dedicado a la biblioteca», «falta la página 3», «segunda edición».

**Criterio:** las dos primeras en datos del ejemplar; la tercera en el registro bibliográfico.

### 6. Del registro a la prosa

Toma un registro real de una biblioteca nacional y tradúcelo a una descripción en frases.

**Criterio:** ningún dato se pierde ni se añade. **Pista:** si no sabes qué significa una etiqueta, consulta la documentación y anótalo.

### Un muestreo que sí encuentra cosas

Cuando ya tengas varios registros, revisar todos a fondo cada vez es imposible, y revisar solo los que te parecen raros deja pasar los errores sistemáticos. Una muestra elegida sin criterio de conveniencia, por ejemplo uno de cada diez según el número de control, permite ver patrones: el mismo indicador mal puesto en todos los que cargó una persona, la misma materia genérica, la misma fecha copiada del copyright.

Para cada registro de la muestra compara con el ejemplar cinco cosas: título y subtítulo, responsabilidad, edición y fecha, identificador y materias. Anota el tipo de error, no solo el hecho. Diez errores del mismo tipo señalan una regla que falta o una plantilla mal hecha, y corregir la plantilla ahorra más que corregir los diez registros. Guarda el resultado de cada muestreo con su fecha para ver si la tasa baja. La clase Simulador: auditoría de un catálogo desarrolla este método a mayor escala.

### Cómo leer un registro ajeno sin perderte

Cuando abras por primera vez un registro largo de una biblioteca grande, no intentes entenderlo entero. Sigue un orden: primero el 245 para saber qué es, luego el 100 y los 700 para saber de quién, después el 250 y el 264 para saber qué edición, el 300 para el objeto, el 020 para identificarlo y por último las materias y la clasificación. Lo que sobre, consúltalo en la documentación cuando lo necesites. Verás que los campos desconocidos suelen ser de control interno o de uso local, y que la historia esencial del libro se cuenta con una docena de ellos.

Este ejercicio también te enseña las costumbres de cada institución: cuánto detalle pone, qué lista de materias usa, si registra la lengua original y si distingue las contribuciones. Antes de copiar registros de una fuente, lee varios con esa mirada; así sabrás qué tendrás que corregir siempre y podrás decidir si conviene usarla como base o catalogar desde el ejemplar.

### Qué guardar además del registro

Conserva junto a cada registro nuevo una nota breve con la fuente de los datos que no salieron del ejemplar, la fecha en que catalogaste y la persona que revisó. No tiene por qué estar en el registro público. Sirve cuando alguien pregunte, meses después, por qué pusiste ese año o por qué elegiste esa materia: sin la nota, habrá que reconstruir la decisión desde cero, y a menudo se rehace de manera distinta. Un archivo de texto con una línea por libro basta para una biblioteca pequeña, y la clase Proyecto: catalogar una colección pequeña te pedirá precisamente ese manual de decisiones.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Artículos que ordenan mal | Segundo indicador del 245 en 0 | Contar artículo y espacio |
| Nombres sin apellido primero | Se copia como en la portada | Usar la forma de autoridad en 100 |
| Materias como palabras sueltas | No se usa lista | Un 650 por materia con su fuente |
| Datos de ejemplar en el registro | Se quiere anotar todo junto | Usar datos de fondos o ejemplar |
| Serie solo en nota | No se conoce el 490 y el 830 | Transcribir y dar acceso |
| Campos inventados para rellenar | Se quiere un registro «completo» | Omitir lo que no existe |
| Confiar en la validación | Se cree que válido es correcto | Comparar con el ejemplar |

El error más dañino, a mi juicio, es el dato inventado para completar, porque se comparte y se copia. El más frecuente en catálogos pequeños es el indicador del artículo; no rompe nada a la vista y desordena el catálogo durante años.

## Autoevaluación

**1. ¿Qué diferencia hay entre los campos de control y los de datos?**

<details><summary>Respuesta</summary>

Los de control, con etiquetas 00X, no llevan indicadores ni subcampos; los de datos tienen dos indicadores y uno o más subcampos.

</details>

**2. ¿Cuál es el segundo indicador de «La ciudad vacía» y por qué?**

<details><summary>Respuesta</summary>

3, porque se ignoran la «L», la «a» y el espacio al ordenar.

</details>

**3. ¿Para qué sirve el 700?**

<details><summary>Respuesta</summary>

Para dar acceso normalizado a personas con responsabilidad además de la principal, como ilustradoras o traductores, indicando su función.

</details>

**4. ¿Por qué un registro válido puede ser falso?**

<details><summary>Respuesta</summary>

Porque la validación revisa estructura y códigos, no si el dato corresponde al libro.

</details>

**5. ¿Dónde pondrías el número de la CDU y en qué se diferencia de una materia?**

<details><summary>Respuesta</summary>

En el 080. Es una clasificación para ordenar en el estante; la materia es un término que describe el tema.

</details>

**6. ¿Qué harías con un campo 9XX de otra biblioteca?**

<details><summary>Respuesta</summary>

Retirarlo o revisarlo, porque es de uso local y puede no significar nada en tu sistema.

</details>

**7. ¿Qué información falta si el 008 no registra la lengua?**

<details><summary>Respuesta</summary>

Los filtros por lengua pueden no mostrar el libro, aunque otros campos la mencionen.

</details>

**8. ¿Cuándo se crea un registro nuevo en lugar de añadir un ejemplar?**

<details><summary>Respuesta</summary>

Cuando cambia la manifestación: edición, formato, extensión significativa o identificador, según la política.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| MARC 21 | MARC 21 | Formato para representar e intercambiar datos bibliográficos. |
| Etiqueta | tag | Número de tres cifras que identifica un campo. |
| Indicador | indicator | Código de una posición que modifica el tratamiento del campo. |
| Subcampo | subfield | Parte de un campo, marcada con un delimitador y un código. |
| Cabecera | leader | Posiciones fijas iniciales sobre el registro. |
| Punto de acceso | access point | Dato por el que se busca y se agrupa. |
| Datos de ejemplar | holdings data | Información de cada copia física. |
| Validación | validation | Comprobación de estructura y códigos del registro. |
| Registro copiado | copy cataloguing | Registro tomado de otra institución y adaptado. |

## Evidencia y criterio de aceptación

El artefacto es `registros-marc.md`: tres registros MARC completos y validados de libros de tu colección de práctica.

Lista de verificación:

- Cada registro corresponde a una descripción con fuentes.
- Aparecen título, autoría, publicación, descripción física y materias o justificación de su ausencia.
- Los indicadores están justificados.
- No hay campos con datos inventados.
- La validación y las búsquedas están registradas.
- Otra persona cotejó con los ejemplares.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Campos mal colocados, indicadores sin razón o datos inventados. |
| Suficiente | Tres registros correctos en estructura y coherentes con los libros. |
| Sólido | Además detecta errores propios con búsquedas y documenta sus decisiones locales. |

## Límites

No se reproduce el formato completo ni sus reglas de obligatoriedad, que dependen del nivel de catalogación y de la red. Los códigos de lengua y país y los indicadores se consultan en la documentación vigente. El sistema de tu biblioteca puede exigir campos adicionales. No tratamos la migración entre sistemas, que es un proyecto aparte.

### ¿Puedo generar MARC con IA?

Puede producir texto con aspecto de registro y códigos inventados o indicadores equivocados. Si la usas, decláralo, valida y coteja con el ejemplar cada campo. No importes sin revisar.

Sobre accesibilidad, registra en los campos adecuados los rasgos de accesibilidad que conozcas, como formatos alternativos, con la fuente de ese dato. Sobre derechos, algunos registros tienen condiciones de reutilización.

## Fuentes

- Library of Congress, *MARC 21 Format for Bibliographic Data*. Qué respalda: etiquetas, indicadores y subcampos, incluido el campo 245. (oficial; páginas del campo 245 localizadas en loc.gov el 2026-12-26)
- Library of Congress, listas de códigos MARC para lenguas y países. Qué respalda: los códigos usados en el 008 y el 041. (sugerida, no consultada en esta versión)
- Library of Congress, *BIBFRAME*. Qué respalda: la transición hacia datos enlazados y la convivencia con MARC. (oficial; consultada mediante búsqueda el 2026-12-26)
- ISO 2709, *Format for information exchange*. Qué respalda: la estructura de intercambio de registros. (sugerida, no consultada en esta versión)
- Deborah Byrne, *MARC Manual*. Qué respalda: uso práctico del formato. (sugerida, no consultada en esta versión)

## Conexiones y siguiente paso

Lo aprendido se apoya en Registros MARC, del bloque de metadatos, y en Catalogación descriptiva: RDA e ISBD. Alimenta Catálogos en línea (OPAC) y descubrimiento, donde verás cómo el sistema usa estos campos, y el Proyecto: catalogar una colección pequeña. La clase Datos de autoridad y control de nombres, del bloque de metadatos, prepara la siguiente.

La siguiente, Control de autoridades, explica por qué el nombre del 100 y del 700 no puede ser el que a cada quien se le ocurra, y qué hay detrás de la forma autorizada que has usado aquí casi sin pensar.

---

<div align="center">

**[← Clase 30.05](../../30/05/README.md) · [📘 Bloque 30](../../../partes/30-bibliotecologia-catalogacion-y-preservacion.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 30.07 →](../../30/07/README.md)**

[⏮ Bloque 29](../../../partes/29-revistas-y-publicaciones-seriadas.md) · [Bloque 31 ⏭](../../../partes/31-localizacion-traduccion-e-internacionalizacion.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
