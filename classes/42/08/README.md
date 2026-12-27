<div align="center">

# 📗 Clase 42.08 — Hojas de cálculo para editores

**Bloque 42 · Datos, analítica y economía editorial · clase 8 de 18**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 42.07](../../42/07/README.md) · [📘 Bloque 42](../../../partes/42-datos-analitica-y-economia-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 42.09 →](../../42/09/README.md)**

[⏮ Bloque 41](../../../partes/41-historia-del-libro-y-de-la-edicion.md) · [Bloque 43 ⏭](../../../partes/43-critica-y-teoria-literaria.md)

</div>

---

**Roles que más usan esta parte:** [Gerente comercial y de ventas](../../../roles/gerente-comercial-ventas.md) · [Gerente de marketing editorial](../../../roles/gerente-marketing-editorial.md) · [Analista de datos editoriales](../../../roles/analista-datos-editoriales.md)

## Antes de empezar

Hasta ahora has usado la hoja de cálculo como apoyo sin explicar cómo ordenarla. Esta clase la trata como lo que es: la herramienta diaria con la que un editor o un autor registra, comprueba y resume sus datos. De las clases de software y producción editorial traes la idea de versiones y de flujo de trabajo; de las clases anteriores, los indicadores que vas a calcular.

El caso conductor es la editorial inventada **Ediciones Faro de Tinta**. La editora ficticia Lucía Paredes recibe de la distribuidora un archivo de ventas. Las fechas están escritas como texto, el mismo libro aparece con tres nombres distintos, hay filas de subtotales en medio y celdas combinadas en la cabecera. Sumar la columna da un número que no coincide con la factura. Antes de analizar nada tiene que limpiar.

Vas a producir `ventas.xlsx` (o su equivalente en la hoja que uses): un **libro de cálculo con datos limpios, cinco fórmulas explicadas, una tabla dinámica y una hoja de documentación**. Los nombres de las funciones de esta clase son los de las versiones en español de las hojas de cálculo más comunes; cambian según el programa y el idioma, así que verifica los tuyos.

## Resultados de aprendizaje

Al terminar la clase podrás:

1. Diseñar una tabla ordenada con una fila por hecho y una columna por atributo.
2. Limpiar un archivo real: fechas en texto, nombres inconsistentes, duplicados y filas intrusas.
3. Escribir y explicar fórmulas de suma, promedio, porcentaje, conteo condicional y búsqueda.
4. Construir una tabla dinámica que resuma ventas por género y mes, e interpretar sus resultados.
5. Aplicar validación de datos para prevenir errores de entrada.
6. Documentar fuentes, fórmulas, versiones y decisiones para que otra persona pueda revisar el libro.

## Por qué importa

Casi todos los errores en datos de una editorial pequeña nacen en la hoja: una fila que no entra en la suma, una fecha que se entiende al revés, un número escrito como texto que la función ignora sin avisar. La hoja no protesta: entrega un resultado con la misma apariencia de seguridad cuando está mal que cuando está bien.

Aprender unas pocas reglas de orden evita la mayor parte de esos problemas y, además, hace que el trabajo sobreviva a quien lo hizo. Un libro documentado se puede revisar, corregir y heredar.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Tabla ordenada | Una fila por hecho, una columna por dato | Permite filtrar, sumar y resumir sin trampas |
| Limpieza | Unificar tipos, nombres y duplicados | El cálculo parte de datos sucios si no |
| Fórmulas | Calculan a partir de referencias | Rehacen el resultado al cambiar el dato |
| Tabla dinámica | Agrupa y resume por campos | Explora sin escribir cada suma |
| Validación | Restringe lo que se puede escribir | Previene errores en el origen |
| Documentación | Explica fuentes y decisiones | Permite confiar y heredar |

## La idea, paso a paso

### Qué es una tabla ordenada

Una **tabla ordenada** tiene una sola fila de encabezados, una columna por atributo y una fila por hecho. En ventas, un hecho es un movimiento: «el 3 de marzo, 12 ejemplares del título X hacia la librería Y». Cada columna contiene un solo tipo de cosa: fecha, ISBN, título, canal, cantidad, precio.

Lo que rompe el orden es habitual en archivos hechos para mirar y no para calcular: celdas combinadas para que «se vea bonito», filas en blanco para separar, subtotales entre los datos, dos tablas en la misma hoja, colores que significan algo sin una columna que lo diga. La regla es separar: una hoja para datos, sin adornos, y otra para presentar.

El color es el ejemplo más traicionero. Si una fila amarilla significa «devolución», ninguna fórmula lo sabe y quien no vea el color tampoco. Añade una columna «tipo de movimiento» con valores «entrega» y «devolución».

### Claves que identifican

Para unir y agrupar necesitas claves estables. El **ISBN** identifica una publicación en un formato. Para una obra con varios formatos conviene además un **código de obra** propio. El título escrito a mano es una mala clave: un acento, un espacio o una mayúscula lo convierten en otro libro para la hoja.

Guarda el ISBN como **texto**, no como número. Si la hoja lo interpreta como número puede mostrarlo en notación científica o perder ceros iniciales en otros códigos. Los identificadores no se suman.

### Fechas, números y el problema del idioma

Una fecha puede llegar como texto: «03/04/2026». ¿Es el 3 de abril o el 4 de marzo? Depende de la convención del archivo. Las hojas de cálculo interpretan según su configuración regional y pueden convertir unas fechas y dejar otras como texto, sin aviso. Un indicio: las fechas reales se alinean por defecto de una manera y el texto de otra, y las fórmulas de mes devuelven error.

Lo mismo ocurre con los números: «1.200» puede ser mil doscientos o uno coma dos. Antes de importar, revisa el separador decimal y de miles, y el separador de campos en archivos de texto separados por comas o por punto y coma. Importa con la opción que permita declarar el tipo de cada columna.

Cuando sea posible, escribe las fechas en el formato año-mes-día, que no admite confusión y se ordena bien incluso como texto.

### La capa original y la copia limpia

Nunca edites el archivo tal como llegó. Guárdalo con un nombre que incluya la fecha y trabaja sobre una copia. Si algo sale mal, puedes volver al origen y comparar. Este hábito, que parece burocrático, resuelve las discusiones de «¿esto ya venía así?».

![Cuatro capas de un libro de cálculo: datos originales, datos limpios, cálculos y presentación, cada una alimentada por la anterior](../../../assets/diagramas/clases/42-08-1.svg)

La figura muestra cuatro capas que se alimentan en una sola dirección. La conclusión que sostiene es que los datos fluyen hacia la presentación y nunca al revés. Deja de valer si alguien escribe un número a mano en la capa de presentación: desde ese momento el libro contiene dos verdades.

### La limpieza paso a paso

![Secuencia de limpieza: revisar la estructura, tipar fechas y números, unificar nombres, buscar duplicados y comprobar totales](../../../assets/diagramas/clases/42-08-2.svg)

La secuencia propone un orden: primero la estructura, luego los tipos, después los nombres y duplicados, y al final la conciliación. Sostiene la idea de que no sirve buscar duplicados si el mismo libro se escribe de tres maneras. Deja de valer como fórmula fija: algunos archivos exigen volver atrás tras conciliar y descubrir filas mal tipadas.

**Estructura.** Elimina filas de título, subtotales y filas en blanco de la copia; descombina celdas; deja un encabezado. **Tipos.** Convierte fechas y cantidades; revisa que ninguna celda numérica sea texto. **Nombres.** Recorta espacios sobrantes con la función de limpieza de espacios y unifica con una tabla de correspondencias: «Faros del sur», «Faros del Sur» y «FAROS DEL SUR» deben llevar al mismo código de obra. **Duplicados.** Antes de borrar, comprueba que sean duplicados y no dos entregas iguales el mismo día. **Totales.** Compara la suma limpia con el total del archivo de origen o de la factura.

Anota cada transformación: «se eliminaron 6 filas de subtotal; se convirtieron 214 fechas; se unificaron 3 variantes de un título; 2 filas marcadas como posible duplicado, confirmadas con la distribuidora».

### Referencias: relativas y absolutas

Una fórmula se escribe apuntando a celdas. Al copiarla, las **referencias relativas** se desplazan: si en la fila 2 dice B2*C2, en la 3 dirá B3*C3. Las **referencias absolutas**, marcadas con el signo de dólar, no se mueven: $H$1 sigue siendo H1 en todas las filas. Usa absolutas para parámetros comunes, como el porcentaje de descuento, y colócalos en una hoja de parámetros con su nombre. Un número fijo dentro de una fórmula, como 0,5, es un parámetro escondido que nadie encontrará cuando cambie el acuerdo.

### Cinco fórmulas y para qué sirven

Supón columnas en la hoja «datos»: A fecha, B código de obra, C canal, D tipo de movimiento, E cantidad.

**Suma condicionada.** Para las entregas de la obra FAR01: =SUMAR.SI.CONJUNTO(datos!E:E; datos!B:B; "FAR01"; datos!D:D; "entrega"). Suma E solo donde se cumplen todas las condiciones. La versión con un solo criterio es SUMAR.SI.

**Conteo condicionado.** =CONTAR.SI.CONJUNTO(datos!B:B; "FAR01"; datos!D:D; "devolución") cuenta filas de devolución, no ejemplares. Distinguir contar filas de sumar cantidades evita un error frecuente.

**Promedio.** =PROMEDIO.SI(datos!D:D; "entrega"; datos!E:E) calcula la cantidad media por movimiento de entrega. No es la venta media por mes; para eso necesitas agrupar por mes primero.

**Porcentaje.** Si en H2 tienes entregas y en I2 devoluciones, =SI(H2=0; "sin entregas"; I2/H2) devuelve la tasa y evita la división por cero con un mensaje. Da formato de porcentaje a la celda, sin multiplicar por 100 a mano.

**Búsqueda.** Para traer el género de una obra desde la hoja «obras»: =BUSCARV(B2; obras!A:C; 3; FALSO). El FALSO exige coincidencia exacta; sin él puede devolver un valor equivocado sin avisar. En versiones recientes existe BUSCARX, que permite buscar en cualquier dirección y definir qué mostrar si no encuentra. Envuelve la búsqueda con SI.ERROR solo para mostrar un mensaje útil, nunca para ocultar silenciosamente un problema.

Los separadores entre argumentos, punto y coma o coma, dependen de la configuración regional.

### Cuadres y controles automáticos

Añade una hoja de controles con fórmulas que deban dar cero o verdadero: suma de la hoja limpia menos total del original; número de filas con género no encontrado; cantidades negativas donde no deberían; fechas fuera del periodo. Cuando un control falle, se ve antes de que lo vea otra persona. Es más fiable que la buena memoria.

### Tablas dinámicas

Una **tabla dinámica** agrupa los datos por uno o más campos y calcula un resumen: suma, conteo, promedio. La ayuda de Google Sheets consultada el 2026-12-26 explica que sirve para reducir un gran conjunto de datos y examinar relaciones, que requiere encabezados en cada columna y que se actualiza cuando cambian las celdas de origen; otras hojas de cálculo ofrecen la misma idea, con diferencias en cómo se actualizan.

Para el ejemplo del temario: filas «género», columnas «mes», valores «suma de cantidad», filtro «tipo = entrega». En segundos tienes las entregas por género y mes. Con cifras inventadas, podrías ver que narrativa breve entregó 140 en marzo y 90 en abril, y divulgación 210 y 260. Antes de interpretar: ¿el filtro excluye devoluciones o las resta?, ¿los meses vienen de fechas reales?, ¿hay celdas sin género que aparecen como «(vacío)»?

![Dos maneras de resumir datos: fórmulas que calculan casillas concretas y tablas dinámicas que reagrupan la información con pocos clics](../../../assets/diagramas/clases/42-08-3.svg)

La comparación contrapone la fórmula con la tabla dinámica. Lo que se ve es que una muestra la lógica en la casilla y la otra reagrupa rápido sin escribirla. La conclusión es que se complementan: la dinámica explora, las fórmulas fijan lo que se informará. Deja de valer si la tabla dinámica no se actualiza tras añadir filas: algunas requieren ampliar el rango o refrescar.

### Filtros y ordenar sin romper

Los filtros ocultan filas para mirar un subconjunto; ojo, las fórmulas normales suman también las ocultas. Para sumar solo lo visible se usan funciones específicas como SUBTOTALES. Al ordenar, selecciona toda la tabla: ordenar una columna sola desordena la relación entre campos y es uno de los errores más difíciles de detectar después.

### Validación de datos

La **validación** restringe lo que una celda admite: una lista de canales, un número entero mayor que cero, una fecha dentro del periodo. Es la forma más barata de calidad, porque impide el error en el momento de escribir. Para el canal, una lista desplegable con «distribuidora», «feria», «web» evita «Feria», «ferias» y «Fería».

Combina validación con una nota que diga qué hacer si el caso no está en la lista. Sin salida, la persona escribirá cualquier cosa para que la celda la deje avanzar.

### Nombres, versiones y colaboración

Nombra los archivos con fecha en formato año-mes-día y una descripción corta: `2026-03-31_ventas_distribuidora_original.csv`. Evita «final», «final2» y «definitivo de verdad». Si trabajas en un servicio en línea, aprende a usar su historial de versiones, pero no confíes solo en él: exporta copias en fechas de cierre.

Si varias personas editan, acuerda quién carga qué. Dos personas corrigiendo nombres a la vez, con criterios distintos, deshacen el trabajo.

### La hoja de documentación

La primera pestaña explica el libro: propósito, fuentes con fecha de consulta, hojas y su contenido, definiciones de cada columna, lista de transformaciones, fórmulas principales con su explicación, controles y su estado, responsable y fecha de actualización. Un párrafo de «límites»: qué datos faltan y qué no debe concluirse.

No necesita ser larga. Necesita estar al día. Una documentación que describe el libro de hace tres meses engaña más que la ausencia.

### Funciones de texto y de fecha que ahorran trabajo

Muchas limpiezas se resuelven con funciones de texto. **ESPACIOS** recorta espacios sobrantes al principio, al final y repetidos entre palabras. **MAYUSC**, **MINUSC** y **NOMPROPIO** ayudan a comparar variantes, aunque NOMPROPIO puede capitalizar mal preposiciones y siglas: no la uses a ciegas para títulos. **SUSTITUIR** reemplaza una cadena por otra, útil para quitar una coletilla como «(tapa)». **IZQUIERDA**, **DERECHA** y **EXTRAE** toman partes de un código.

Con fechas, **AÑO**, **MES** y **DIA** extraen partes y **FECHA** las compone. Si MES devuelve un error, la celda es texto. Para agrupar por mes en una columna auxiliar es útil construir una clave como «2026-04», que se ordena correctamente. Escribe en la documentación qué columnas auxiliares añadiste y por qué.

Trabaja siempre en una columna nueva y conserva la original. Si una transformación sale mal, comparas y corriges sin haber perdido nada.

### Errores de la hoja y cómo leerlos

Los mensajes de error no son un fracaso; son pistas. **#¡DIV/0!** indica una división por cero o por celda vacía. **#N/A** dice que una búsqueda no encontró el valor, a menudo por un código mal escrito. **#¡VALOR!** aparece cuando se opera con texto. **#¡REF!** señala una referencia a una celda que se borró. **#¿NOMBRE?** suele deberse a un nombre de función mal escrito o de otro idioma.

La tentación es envolver todo con SI.ERROR y devolver cero. Es una mala idea: un libro no encontrado se convierte en ventas cero sin que nadie lo note. Si usas SI.ERROR, haz que devuelva un texto como «código no encontrado» y cuenta esas celdas en la hoja de controles.

### Probar fórmulas con casos conocidos

Antes de confiar en una fórmula, pruébala con cinco filas inventadas cuyo resultado calcules a mano. Incluye casos límite: una fila vacía, una devolución sin entregas, una fecha del último día del periodo, un título con dos formatos. Si la fórmula responde bien, extiéndela. Guarda el caso de prueba en una pestaña: servirá cuando cambies algo.

Este hábito es especialmente útil con fórmulas que sugiere una herramienta automática. La sugerencia puede funcionar en el caso normal y fallar en el límite, que es donde están los errores que cuestan dinero.

### Calidad de datos: medirla además de limpiarla

Limpiar una vez no basta si el problema se repite. Mide la calidad en cada carga con cuatro cuentas sencillas: filas con campos obligatorios vacíos, filas con tipos inválidos, variantes nuevas de un título que no están en la tabla de correspondencias y diferencias entre totales. Anótalas en una tabla con la fecha de carga.

Con el tiempo verás patrones. Si cada mes llegan variantes nuevas del mismo título, conviene pedir a quien lo envía que use el ISBN o un código fijo. Esa conversación ahorra más trabajo que cualquier fórmula. La causa de un dato sucio suele estar en el origen, y corregirla allí es más barato que repararlo después.

### Unir dos archivos

Con frecuencia necesitas juntar, por ejemplo, las ventas de la distribuidora con las de las ferias. La forma segura es **apilar** ambas en una tabla con las mismas columnas y una columna «fuente», no colocarlas lado a lado. Antes de apilar, alinea nombres de columnas, unidades, formatos de fecha y el significado de cada tipo de movimiento. La columna de fuente permite separar después y detectar qué archivo introdujo un problema.

Para añadir atributos, como género o formato, usa una tabla de referencia de obras y una búsqueda por código. No escribas el género a mano en cada fila de ventas: terminará con tres grafías y habrá que limpiar de nuevo.

### Unidades y moneda dentro de la tabla

Cada columna numérica debe indicar su unidad en el encabezado: «cantidad (ejemplares)», «precio (moneda local, con impuestos)». Si hay varias monedas, añade una columna de moneda y no sumes columnas mezcladas. Si conviertes, hazlo en una columna nueva con el tipo de cambio y su fecha en la tabla de parámetros. Nunca sobrescribas el importe original con el convertido.

### Ventas netas y movimientos negativos

Hay dos diseños válidos para devoluciones. En el primero, la cantidad siempre es positiva y el tipo dice si es entrega o devolución; las netas se calculan como entregas menos devoluciones con dos sumas condicionadas. En el segundo, las devoluciones llevan cantidad negativa y la suma simple da las netas. El segundo es cómodo y frágil: basta que alguien ingrese una devolución positiva para inflar las ventas. Elige uno, escríbelo en la documentación y añade una validación que lo haga cumplir.

En el ejemplo de Faro de Tinta se usa el primero, porque permite además contar devoluciones por cliente sin interpretar signos.

### Presentar sin destruir los datos

La hoja de resumen puede tener formato, títulos y notas. Puede redondear para mostrar, pero el cálculo debe conservar los decimales: redondear antes de sumar acumula diferencias. Muestra el periodo y la fecha de corte en el encabezado del resumen. Si alguien imprime o exporta a PDF, verá a qué fecha corresponde.

### Compartir el libro

Antes de enviar una hoja a otra persona, revisa tres cosas. Que no contenga datos personales ni confidenciales innecesarios, incluidas pestañas ocultas y comentarios. Que las fórmulas no dependan de archivos en tu computador. Y que se abra en la herramienta de quien la recibe sin perder funciones. Si solo debe leer, envía una copia en formato de solo lectura con la documentación incluida.

### Gráficos dentro de la hoja y sus límites

La hoja puede crear gráficos en pocos clics, y es cómodo para explorar. Antes de enviarlos, revisa que el rango incluya solo lo que quieres, que los ejes tengan unidad y que el título diga qué se ve. Un gráfico que sigue apuntando al rango antiguo puede omitir los datos nuevos sin aviso. La siguiente clase se ocupa de elegir y diseñar gráficos; aquí basta saber que un gráfico es tan bueno como los datos limpios que lo alimentan, y que no debe contener cifras que no existan en una tabla revisable.

### Cuánto tiempo invertir en limpiar

No todo archivo merece la misma dedicación. Si la decisión es menor y reversible, basta limpiar lo que afecta al cálculo que necesitas y declarar el resto como pendiente. Si se trata de regalías que se pagarán a una autora, la limpieza debe ser completa y revisada por una segunda persona, porque un error tiene consecuencias para alguien que confía en tu número. Ajusta el rigor al riesgo y escribe el criterio.

### Proteger datos personales

Una hoja con compradores de tu web contiene datos personales. Guarda solo lo que necesitas, limita quién puede abrir el archivo, no lo envíes por correo sin protección y borra lo que ya no tengas motivo para conservar, según la ley aplicable. Para analizar ventas normalmente no necesitas nombres ni correos: quítalos de la copia de análisis.

### Nombrar rangos y hojas

Los nombres claros ahorran errores. Llama a las hojas «original», «datos», «obras», «parametros», «calculos», «resumen», «controles» y «documentacion», sin espacios ni tildes si vas a intercambiar archivos entre programas. Si tu herramienta permite nombrar rangos, un nombre como «descuento» hace que una fórmula se lea casi como una frase. Cuando los datos crecen, usar la función de «tabla» de tu programa, que extiende fórmulas y rangos automáticamente, evita que la última fila nueva quede fuera de la suma, uno de los fallos más difíciles de notar.

No cambies el nombre de una columna sin revisar las fórmulas y la documentación. Si el proveedor de los datos cambia el encabezado, ajusta la importación en un solo lugar.

### El ritmo de carga y el cierre del periodo

La limpieza se vuelve ligera si tiene un ritmo. Define un día de carga, por ejemplo el primer lunes del mes, y una lista corta: guardar el original, copiar a la capa limpia, aplicar las reglas, ejecutar los controles, actualizar la dinámica y anotar la fecha. Cuando un periodo esté cerrado, consérvalo sin modificaciones y trabaja el siguiente aparte. Si llega una corrección de un mes pasado, regístrala como un movimiento de ajuste con su fecha, no reescribiendo el original: así los informes ya entregados siguen siendo explicables.

Escribe también quién aprueba un cierre. En una editorial de una persona es ella misma, pero la casilla la obliga a mirar los controles antes de dar el dato por bueno.

### Cuándo la hoja ya no basta

Con pocos miles de filas, una hoja funciona bien. Si varias personas capturan a la vez, el volumen crece mucho o necesitas permisos finos, conviene una base de datos o un sistema de gestión editorial. No es un fracaso de la hoja: es haberla superado. Migrar es más fácil si tus datos ya son tablas ordenadas con claves estables.

### Fórmulas sugeridas por inteligencia artificial

Un asistente puede proponer fórmulas y explicar errores. Verifica siempre: pruébala con un caso pequeño cuyo resultado conozcas a mano, mira cómo responde a celdas vacías y a texto, y no pegues datos personales ni confidenciales en servicios sin autorización. Declara el uso en la plantilla. Una fórmula plausible puede estar mal en un detalle, como el tipo de coincidencia de una búsqueda.

## Ejemplo guiado

### Caso: el archivo de la distribuidora

Datos inventados.

**Antes.** El archivo tiene título en la primera fila, encabezados combinados, subtotales por librería y fechas como «3-abr» en unas filas y «04/03/2026» en otras. La suma de la columna de cantidades da 2.380; la factura, 1.190.

**Paso 1: copia.** Lucía guarda el original sin tocar.

**Paso 2: estructura.** Elimina título, filas en blanco y subtotales. Al quitar los subtotales, la suma baja de 2.380 a 1.190: la diferencia se explicaba porque los subtotales duplicaban el total.

**Paso 3: tipos.** Convierte fechas. Las ambiguas las confirma con la distribuidora, que aclara que usa día-mes-año.

**Paso 4: nombres.** Crea una tabla de correspondencia:

| Como venía | Código |
| --- | --- |
| Faros del sur | FAR01 |
| Faros del Sur | FAR01 |
| FAROS DEL SUR (tapa) | FAR01 |

**Paso 5: tipo de movimiento.** Las devoluciones venían con signo negativo y un color. Añade la columna «tipo» y deja la cantidad en positivo con su tipo.

**Paso 6: cuadrar.** Entregas menos devoluciones coincide con lo facturado neto. Los controles dan cero.

**Paso 7: tabla dinámica.** Entregas por género y mes, filtradas por tipo.

**Después.** La hoja de documentación anota: «Fuente: archivo de la distribuidora del periodo marzo-abril. Transformaciones: se quitaron subtotales y título; 17 fechas confirmadas; 3 variantes unificadas. Límite: los datos son entregas al canal, no ventas a lector».

### Cómo se ve la hoja de controles

Una muestra inventada de la pestaña de controles de Lucía:

| Control | Fórmula resumida | Esperado | Estado |
| --- | --- | --- | --- |
| Total limpio menos total original | suma limpia menos 1.190 | 0 | Correcto |
| Filas sin código de obra | contar vacíos en la columna de código | 0 | Correcto |
| Fechas fuera del periodo | contar fechas antes o después | 0 | 2 por revisar |
| Tipos de movimiento no válidos | contar distintos de entrega o devolución | 0 | Correcto |

Las dos fechas fuera del periodo no se borran: son devoluciones de entregas del periodo anterior, así que Lucía las mantiene con una nota y ajusta el control para que las distinga. Un control que avisa de algo legítimo no está mal; obliga a explicarlo una vez.

### La tabla dinámica, leída

La dinámica de entregas por género y mes podría quedar así, con cifras inventadas:

| Género | Marzo | Abril | Total |
| --- | --- | --- | --- |
| Narrativa breve | 140 | 90 | 230 |
| Divulgación | 210 | 260 | 470 |
| Total | 350 | 350 | 700 |

Lucía anota que el total mensual no cambió, aunque la composición sí. Esta es una buena razón para no mirar solo totales. También escribe el límite: son entregas al canal en dos meses, y dos meses no permiten hablar de tendencia.

### La entrada de documentación, palabra por palabra

Así queda el comienzo de la primera pestaña, como muestra inventada: «Propósito: saber las entregas netas por género y mes de marzo y abril para decidir la próxima entrega. Fuente: archivo de la distribuidora, recibido y guardado sin cambios. Columnas: fecha del movimiento, código de obra, canal, tipo, cantidad en ejemplares. Transformaciones: se quitaron título y subtotales; se confirmaron fechas ambiguas; se unificaron variantes del título. Límite: no son ventas a lector». Quien abra el libro dentro de un año sabrá qué está mirando antes de leer un solo número.

### Caso breve: la planilla de un autor

Ignacio Reyes, ficticio, registra sus ventas en mano en una libreta. Pasa a una hoja con cuatro columnas: fecha, lugar, cantidad, precio cobrado. Añade validación para que la cantidad sea un entero positivo. Con una tabla dinámica por lugar descubre que los talleres venden más que las ferias, con solo seis eventos, de modo que lo anota como indicio y no como regla.

## Práctica

### Taller: limpiar, calcular, documentar

**Materiales.** Un archivo de ventas propio o inventado con al menos 200 filas y con defectos a propósito: fechas mixtas, nombres inconsistentes, un duplicado, un subtotal.

**Tiempo.** 150 minutos.

1. **Original (5 min).** Guarda la copia intacta.
2. **Diagnóstico (15 min).** Lista los defectos antes de corregir.
3. **Limpieza (40 min).** Sigue el orden de la figura y anota cada transformación.
4. **Validación (10 min).** Agrega listas y restricciones a las columnas de entrada.
5. **Fórmulas (30 min).** Escribe las cinco y explica cada una en la documentación.
6. **Tabla dinámica (20 min).** Género por mes, con filtro.
7. **Controles (15 min).** Crea la hoja de cuadres.
8. **Documentación (15 min).** Redacta la primera pestaña.

**Entregables.** `ventas.xlsx` u hoja equivalente con las pestañas original, limpia, cálculos, resumen, controles y documentación.

**Comprobación.** Pide a otra persona que cambie una cantidad en la hoja limpia y compruebe que el resumen se actualiza. Si algún número no cambia, busca dónde quedó escrito a mano y reemplázalo por una referencia.

**Al terminar.** Cierra el libro, ábrelo de nuevo y lee solo la documentación y el resumen. Si desde allí no puedes decir qué se sumó, de dónde vino y qué falta, completa la documentación antes de dar el trabajo por entregado.

**Si partes de cero.** Puedes generar las 200 filas con una tabla inventada de diez títulos, tres canales y seis meses. Introduce los defectos al final, a mano, y guarda una lista de ellos; después pídele a otra persona que los encuentre sin ver la lista. Comparar ambas listas enseña qué defectos se ocultan mejor.

## Ejercicios

### 1. Diagnóstico

Ante una tabla inventada con celdas combinadas, dos formatos de fecha y un subtotal, enumera defectos y consecuencias.

**Criterio de aceptación:** cada defecto con su efecto en un cálculo. **Pista:** piensa en sumar, filtrar y ordenar.

### 2. Referencia absoluta

Escribe la fórmula de ingreso neto en la fila 2 con cantidad en E2, precio en F2 y descuento en la celda H1 de la hoja de parámetros, para copiar hacia abajo.

**Criterio:** el descuento no se desplaza. **Solución comentada:** =E2*F2*(1-parametros!$H$1).

### 3. Contar o sumar

En devoluciones hay cuatro filas con cantidades 10, 5, 8 y 2. ¿Qué devuelven CONTAR y SUMA?

**Criterio:** distingues filas de ejemplares. **Solución comentada:** 4 y 25.

### 4. Búsqueda que miente

Explica qué puede pasar con BUSCARV sin el argumento de coincidencia exacta y cómo lo comprobarías.

**Criterio:** un caso de prueba concreto. **Pista:** busca un código que no exista y observa si devuelve algo.

### 5. Documenta un libro ajeno

Recibe de un compañero una hoja sin documentación y escribe la primera pestaña solo a partir de lo que puedes observar, marcando lo que no sabes.

**Criterio:** separa hechos de suposiciones. **Pista:** escribe preguntas donde no haya respuesta.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| La suma no coincide con la factura | Subtotales incluidos o filas fuera del rango | Elimina subtotales y usa columnas completas o tablas |
| Fechas que no se ordenan | Texto en lugar de fecha | Convierte declarando el formato |
| Un libro contado tres veces | Nombres distintos | Tabla de correspondencia y código de obra |
| Resultado cambia al copiar la fórmula | Falta referencia absoluta | Usa el signo de dólar en parámetros |
| Datos desalineados tras ordenar | Se ordenó solo una columna | Selecciona la tabla entera |
| Nadie entiende el archivo | Sin documentación | Primera pestaña con fuentes y reglas |

El error más peligroso es la búsqueda aproximada que devuelve un valor verosímil y falso, porque nada avisa. El más frecuente es la mezcla de formatos al importar. Contra ambos, los controles automáticos son la mejor defensa: comparar totales y contar valores no encontrados lleva segundos.

## Autoevaluación

**1. ¿Qué caracteriza una tabla ordenada?**

<details><summary>Respuesta</summary>

Un encabezado, una columna por atributo, una fila por hecho y un tipo por columna, sin celdas combinadas ni subtotales intercalados.

</details>

**2. ¿Por qué guardar el ISBN como texto?**

<details><summary>Respuesta</summary>

Porque es un identificador y no se calcula; como número puede mostrarse mal o perder caracteres.

</details>

**3. ¿Qué diferencia CONTAR de SUMA en devoluciones?**

<details><summary>Respuesta</summary>

CONTAR cuenta filas o celdas; SUMA suma las cantidades. Cuatro filas pueden representar veinticinco ejemplares.

</details>

**4. ¿Qué hace una referencia absoluta?**

<details><summary>Respuesta</summary>

Mantiene fija la celda al copiar la fórmula, útil para parámetros comunes.

</details>

**5. ¿Para qué sirve una tabla dinámica?**

<details><summary>Respuesta</summary>

Para agrupar y resumir datos por campos, como género y mes, sin escribir cada suma, y para explorar combinaciones.

</details>

**6. ¿Qué previene la validación de datos?**

<details><summary>Respuesta</summary>

Errores de entrada como valores fuera de lista, cantidades imposibles o fechas fuera de periodo.

</details>

**7. ¿Qué debe contener la documentación?**

<details><summary>Respuesta</summary>

Propósito, fuentes con fecha, definiciones, transformaciones, fórmulas, controles, responsable y límites.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Tabla ordenada | tidy table | Una fila por hecho y una columna por atributo. |
| Referencia absoluta | absolute reference | Celda que no cambia al copiar la fórmula. |
| Tabla dinámica | pivot table | Resumen agrupado y reorganizable. |
| Validación de datos | data validation | Restricción de lo que se puede ingresar. |
| Clave | key | Campo que identifica de forma estable. |
| Conciliación | reconciliation | Comprobar que dos totales coinciden. |
| Duplicado | duplicate | Registro repetido por error. |
| Control | check | Fórmula que verifica una condición esperada. |

## Evidencia y criterio de aceptación

**Artefacto:** libro de cálculo con datos limpios, cinco fórmulas explicadas, una tabla dinámica y una hoja de documentación.

Lista de verificación:

- Original sin modificar.
- Datos limpios como tabla ordenada con claves.
- Cinco fórmulas explicadas en la documentación.
- Tabla dinámica de género por mes.
- Controles que dan cero o verdadero.
- Documentación con fuentes, transformaciones y límites.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Números escritos a mano y sin explicación |
| Suficiente | Datos limpios, fórmulas y dinámica funcionando |
| Sólido | Además, controles, validación y transformaciones rastreables |

## Límites

No es un curso completo de hoja de cálculo ni de bases de datos, y no cubre automatización con guiones. Los nombres de funciones, separadores y menús cambian entre programas, versiones e idiomas; verifica en la ayuda de tu herramienta. Los datos personales deben tratarse según la ley aplicable, y esto no es asesoría legal.

En accesibilidad, usa encabezados reales, evita celdas combinadas, no comuniques con color solamente y describe los gráficos con texto. Respeta las licencias de los datos que te entreguen terceros. La inteligencia artificial puede ayudar, pero cada fórmula se verifica y su uso se declara.

### ¿Qué hago con las filas que no entiendo?

No las borres ni las adivines. Márcalas con una columna de estado, por ejemplo «por confirmar», exclúyelas de la suma principal con un criterio visible y muestra cuántas son y cuánto representan. Pregunta a quien originó el dato. Si nunca obtienes respuesta, decide con una regla escrita y declárala en el informe, de modo que quien lo lea sepa que el total tiene una parte dudosa de cierto tamaño.

### ¿Excel, LibreOffice o una hoja en línea?

Cualquiera sirve para lo de esta clase. Elige la que puedas compartir con tu equipo y mantener. Comprueba la compatibilidad de fórmulas si intercambian archivos.

### ¿Qué hago si la distribuidora cambia el formato?

Guarda el archivo nuevo como original, compara columnas con el anterior, ajusta la importación y documenta el cambio con su fecha. No intentes forzar el formato nuevo en las columnas viejas sin verificar qué significa cada una; una columna con el mismo nombre puede haber cambiado de contenido.

### ¿Debo automatizar la limpieza?

Si se repite cada mes con el mismo formato, puede convenir. Primero escribe los pasos a mano; automatiza cuando sean estables.

## Fuentes

- Ayuda de Google Sheets sobre tablas dinámicas: qué hacen, requisitos de encabezados y actualización (oficial, consultada el 2026-12-26).
- Documentación de la hoja de cálculo que uses (Microsoft Excel, LibreOffice Calc u otra): nombres y comportamiento de funciones (sugerida, no consultada en esta versión).
- Hadley Wickham, «Tidy Data», artículo sobre la organización de datos tabulares: base de la idea de tabla ordenada (sugerida, no consultada en esta versión).
- Agencia Internacional del ISBN, Manual del usuario del ISBN: el identificador por publicación y formato como clave (sugerida, no consultada en esta versión).
- W3C, Pautas de Accesibilidad para el Contenido Web (WCAG) 2.2: criterio sobre no usar solo color, aplicable a presentaciones (oficial, consultada el 2026-12-26).

## Conexiones y siguiente paso

Se vincula con Software y producción editorial, con Indicadores de ventas y rotación y con Panel de control editorial, que se construye sobre libros como este.

La siguiente clase, Visualización de datos editoriales, toma las tablas limpias y muestra cómo convertirlas en gráficos que se entiendan y no engañen, con escalas, títulos y accesibilidad cuidados.

---

<div align="center">

**[← Clase 42.07](../../42/07/README.md) · [📘 Bloque 42](../../../partes/42-datos-analitica-y-economia-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 42.09 →](../../42/09/README.md)**

[⏮ Bloque 41](../../../partes/41-historia-del-libro-y-de-la-edicion.md) · [Bloque 43 ⏭](../../../partes/43-critica-y-teoria-literaria.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
