<div align="center">

# 📗 Clase 26.24 — Proyecto: especificación técnica para imprenta

**Bloque 26 · Tipografía, diseño y producción física · clase 24 de 24**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 26.23](../../26/23/README.md) · [📘 Bloque 26](../../../partes/26-tipografia-diseno-y-produccion-fisica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 27.01 (otro bloque) →](../../27/01/README.md)**

[⏮ Bloque 25](../../../partes/25-software-y-produccion-editorial.md) · [Bloque 27 ⏭](../../../partes/27-digital-publishing-epub-y-accesibilidad.md)

</div>

---

**Roles que más usan esta parte:** [Corrector/a ortotipográfico y de pruebas](../../../roles/corrector-ortotipografico.md) · [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Diseñador/a editorial y maquetador/a](../../../roles/disenador-editorial-maquetador.md) · [Ilustrador/a](../../../roles/ilustrador.md) · [Diseñador/a de cubiertas](../../../roles/disenador-cubiertas.md) · [Especialista en preprensa y producción gráfica](../../../roles/especialista-preprensa.md)

## Antes de empezar

Este es el cierre del bloque sobre tipografía, diseño y producción física. Traes de las clases anteriores las piezas sueltas: la letra y la legibilidad, el espaciado y la retícula, las jerarquías, la cubierta y el color, la resolución y el PDF/X, el papel, el formato, la encuadernación, los acabados, los métodos de impresión, la preprensa, las pruebas, los costos, la cotización, el diagnóstico de defectos, la sostenibilidad y la accesibilidad impresa. Ahora las unes en un solo documento.

El caso conductor es este. Zoe Ibáñez, personaje inventado, publica su primera novela, «La orilla de los relojes», con una pequeña cooperativa. El manuscrito está corregido y cerrado. La cooperativa quiere pedir presupuesto a tres imprentas y ya ha recibido una primera respuesta con diez preguntas: ¿formato? ¿papel? ¿cuántas páginas? ¿color? ¿quién prepara la cubierta? Cada pregunta sin contestar retrasa el pedido y abre la puerta a que cada imprenta suponga algo distinto. Zoe necesita un documento que no obligue a preguntar.

Vas a producir `especificacion-imprenta.md`, con su maqueta de muestra en PDF y su solicitud de cotización. El criterio de aceptación del bloque es exigente y claro: una imprenta podría cotizar y fabricar el libro sin hacer preguntas, y un tercero podría calcular el costo unitario con los supuestos declarados.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Redactar una especificación técnica completa de un libro impreso, con unidades y sin ambigüedades.
2. Justificar cada decisión física por el uso y el público del libro.
3. Calcular lomo, desplegado de cubierta, peso y costo unitario, dejando claro qué datos son supuestos.
4. Entregar una maqueta de muestra que demuestre formato, márgenes, cuerpo y jerarquías.
5. Preparar una solicitud de cotización que permita comparar ofertas sobre la misma base.
6. Probar el documento con una persona ajena y corregirlo según sus preguntas.
7. Llevar un registro de versiones y cambios que evite producir sobre datos viejos.

## Por qué importa

Una especificación vaga no ahorra tiempo: lo traslada al momento más caro. Si la imprenta supone el papel, lo descubrirás en la tirada. Si cada taller entiende otra cosa por «tapa blanda con solapas», sus precios no serán comparables y elegirás el más barato sin saber qué compras. Si nadie escribió la fibra o el grosor, el lomo de la cubierta puede quedar mal, como viste en la autopsia.

El documento también protege. Cuando algo sale distinto a lo pactado, lo escrito y firmado es la referencia. No sustituye un contrato ni las condiciones generales de la imprenta, y el valor legal depende de la ley aplicable; no es asesoría legal. Pero es la memoria común de lo que se acordó.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Precisión | Cada dato con unidad y sin adjetivos | Evita suposiciones distintas |
| Coherencia | Lomo, papel y páginas concuerdan | Impide cubiertas mal calculadas |
| Supuestos | Lo no confirmado se marca | Se sabe qué puede cambiar el precio |
| Comparabilidad | Todas las imprentas reciben lo mismo | Permite decidir con criterio |
| Versiones | Cada cambio tiene número y fecha | Nadie fabrica sobre un documento viejo |

## La idea, paso a paso

### Qué es una especificación técnica

Una especificación técnica es la descripción completa de lo que se va a fabricar, escrita para quien lo fabrica. No es la ficha comercial del libro, que habla de la historia y del autor, ni el archivo de diseño. Responde a la pregunta: con solo este documento y los archivos, ¿puedo producir el objeto correcto y saber cuánto costará?

Tiene tres rasgos. Es concreta: dice «15 por 23 centímetros», no «formato mediano». Es comprobable: cada dato se puede verificar en el ejemplar recibido. Es cerrada en lo decidido y explícita en lo abierto: lo que aún falta se declara como pendiente, con responsable y fecha.

Contraejemplo: «Queremos un libro bonito, en buen papel, como el de tal colección». Suena útil y no lo es: «buen papel» no tiene gramaje, color ni volumen, y la imprenta no tiene ese ejemplar.

### Del uso a las decisiones

Antes de escribir medidas, escribe para qué servirá el libro. Una novela que se leerá de principio a fin, se llevará en el bolso y quizá se preste pide cuerpo cómodo, papel ahuesado, peso moderado y una encuadernación que aguante varias lecturas. Un recetario pide que abra plano y resista manchas. Ese párrafo inicial ayuda a la imprenta a proponer alternativas y te ayuda a ti a rechazar los adornos que no sirven al uso.

Cada decisión posterior lleva una frase de razón. No para convencer a la imprenta, sino para que, cuando haya que cambiar algo por costo o por disponibilidad, sepas qué puede ceder y qué no.

### Las capas del documento

![Niveles anidados de un documento técnico, desde la identificación del libro hasta los supuestos y la trazabilidad de los cambios](../../../assets/diagramas/clases/26-24-2.svg)

El orden va de lo general a lo particular y termina en lo que puede cambiar. La imprenta encuentra primero qué libro es y a quién preguntar; al final, lo que todavía es supuesto. Las capas no son independientes: un cambio en el papel, que está en la segunda, altera el lomo, el peso, el precio y el plazo. Por eso la última capa registra cambios.

### Identificación y versión

Título, autor, edición, idioma, persona de contacto, fecha, número de versión. Si ya tienes ISBN, anótalo; si no, escribe «pendiente», porque afecta al código de barras de la contracubierta. Añade quién aprueba las pruebas: una sola persona con nombre evita aprobaciones cruzadas.

### Formato y mancha

El formato se escribe como ancho por alto, en ese orden, y se dice que es el formato final ya cortado. La mancha se define con los cuatro márgenes, indicando cuál es el interior y cuál el exterior. En el ejemplo de Zoe, 15 por 23 centímetros con margen interior de 22 milímetros, exterior de 18, superior de 18 e inferior de 22 deja una mancha de 110 por 190 milímetros. Comprobación: 150 menos 22 menos 18 son 110; 230 menos 18 menos 22 son 190.

El margen interior es mayor porque un libro fresado no abre del todo plano. Si cambiaras a cosido, podrías revisarlo.

### Tipografía y estilos

Para la imprenta, lo que importa son las fuentes incrustadas en el PDF y que no haya sustituciones. Para quien revisa, los estilos: familia y cuerpo del texto, interlineado, sangría, títulos de parte y capítulo, encabezados, folios, notas. En el ejemplo: romana de lectura a 11 puntos con interlineado de 14, sangría de primera línea, capítulos que empiezan en página impar, sin cabeceras en esas páginas.

Con interlineado de 14 puntos, que equivale a unos 4,9 milímetros, una mancha de 190 admite cerca de 38 líneas. Es un cálculo de planificación que la maqueta real confirma. Las licencias de las fuentes también importan: comprueba que permiten incrustarlas en un PDF para impresión.

### Extensión

Indica el número total de páginas, incluidas portadillas, créditos y blancas, y si debe ser múltiplo de algún número. En muchos procesos el interior se organiza en cuadernillos o pliegos, y un total como 256 encaja con múltiplos de 16 o 32, pero la exigencia depende de la máquina y del método. Pregúntalo, y si no lo sabes, escribe «múltiplo requerido: a confirmar».

### Papeles

Para interior y cubierta escribe por separado tipo, color, superficie, gramaje, volumen (o grosor de hoja) y, si la quieres, certificación. Añade la orientación de la fibra: paralela al lomo. En el ejemplo, interior ahuesado sin estucar de 80 gramos con volumen 1,5, y cubierta de cartulina de 250 gramos. Si no quieres un fabricante concreto, escribe «o equivalente, con muestra para aprobar». La palabra «equivalente» sin muestra es una puerta abierta.

### El lomo: calcular y confirmar

El grosor de una hoja se aproxima multiplicando el gramaje por el volumen y dividiendo entre mil: 80 gramos por 1,5 da 0,12 milímetros. Con 256 páginas hay 128 hojas, de modo que el bloque mide unos 15,4 milímetros. La cartulina de cubierta añade un poco; para planificar, Zoe escribe 16 milímetros.

Escribe así: «lomo estimado 16 mm; la imprenta confirma con el papel definitivo antes de cerrar la cubierta». Esa frase es la que habría evitado el título desplazado de la autopsia.

### Cubierta desplegada

El ancho del archivo de cubierta suma sangrado izquierdo, contraportada, lomo, portada y sangrado derecho: 3 más 150 más 16 más 150 más 3, es decir, 322 milímetros. El alto es 230 más 3 arriba y 3 abajo, 236. Si lleva solapas de 90 milímetros cada una, se suman 180 al ancho: 502. Las solapas pueden requerir ajustes para el plegado, así que se pide la plantilla a la imprenta. El sangrado de 3 milímetros es un valor habitual que la imprenta debe confirmar.

Indica además qué va en cada zona: qué texto en el lomo y en qué sentido se lee (la convención varía entre tradiciones editoriales), dónde va el código de barras y qué zona se deja libre de elementos importantes cerca de los cortes y de los hendidos.

### Encuadernación y acabados

Nombra el sistema con precisión: rústica fresada con cola, o cosida con hilo y encolada, o tapa dura. Añade el tipo de cola si tienes una preferencia y por qué. En acabados, indica la película o barniz, si es mate o brillante, qué cara y cualquier estampado o relieve, con su archivo aparte. Un acabado sin archivo de máscara claro es una fuente frecuente de dudas.

### Color y archivos

Di cuántas tintas lleva cada parte: interior en una tinta, negro; cubierta en cuatricromía, con o sin tinta directa. Pide el perfil de color que la imprenta usa y decláralo en la especificación cuando lo confirme. Para los archivos, indica la norma de PDF acordada, por ejemplo PDF/X-4 si la imprenta la admite, con fuentes incrustadas, sangrado de 3 milímetros en la cubierta y en páginas con imagen a sangre, resolución de imágenes suficiente para el tamaño final, y páginas sueltas en lugar de pliegos enfrentados, salvo que se pida lo contrario. Nombra los archivos de forma inequívoca, con versión: `interior_v3.pdf` y `cubierta_v3.pdf`.

### Pruebas

Di qué pruebas quieres y qué se aprueba en cada una: prueba digital de interior para revisar paginación y cortes, prueba de color de cubierta o prueba de contrato si el color es crítico, y un ejemplar de muestra o una maqueta en blanco para comprobar lomo y apertura. Indica quién firma y en cuánto tiempo responde. Añade que ningún cambio posterior a la aprobación se hace sin escrito.

### Tiradas, plazos y entrega

Pide precios para varias tiradas, por ejemplo 500, 1.000 y 1.500, para ver cómo cambia el costo unitario. Di la fecha de entrega deseada y cuánto plazo necesita la imprenta desde que aprueba la prueba. Describe la entrega: dirección genérica o ciudad, si hay descarga en planta baja, cómo embalar, cuántos ejemplares por caja, si las cajas deben llevar etiqueta. Pregunta qué se considera tolerancia de cantidad, porque algunas imprentas entregan algo más o menos de lo pedido y lo facturan; la práctica y los límites dependen del proveedor.

No pongas datos personales innecesarios. La ciudad basta para cotizar el flete; la dirección exacta puede enviarse al confirmar.

### Condiciones y supuestos

Pide que la oferta separe impuestos, flete y preparación; que indique validez en días, forma de pago y qué ocurre si cambia el número de páginas. Lista tus supuestos: precio de papel, lomo, ausencia de color en el interior. Las condiciones y precios comerciales cambian; no se consultó ninguna imprenta ni plataforma para esta clase, así que verifica cada una y anota la fecha en la propia especificación.

### Costo unitario: que un tercero pueda rehacerlo

Declara la fórmula. Costo unitario igual a la suma de costos fijos, más el costo variable por ejemplar multiplicado por la tirada, más el flete, dividida entre los ejemplares que recibes. Los ejemplares de merma que no recibes no se cuentan en el divisor. Los costos editoriales (corrección, diseño) se presentan aparte para no mezclar fabricación y edición.

![Secuencia de siete pasos para redactar una especificación técnica, desde definir el uso hasta pedir cotización y revisar](../../../assets/diagramas/clases/26-24-1.svg)

La secuencia coloca el cálculo después de la maqueta por una razón: la maqueta decide las páginas, y las páginas deciden papel, lomo, peso y precio. La figura es lineal, aunque en la práctica vuelves a la maqueta cuando el precio no cuadra. Deja de servir como receta si el libro tiene desplegables, encartes o materiales especiales; ahí la imprenta participa desde el principio.

### La maqueta de muestra

No hace falta maquetar el libro entero. Basta con un conjunto representativo: portadilla, página de créditos, apertura de capítulo, dos páginas enfrentadas de texto, una página con la nota o el elemento más difícil y la cubierta desplegada con las guías. Se exporta a PDF con marcas y se imprime a tamaño real para leerla. Si la letra cansa en la muestra, cambiará en la tirada.

### Variante accesible

Si has prometido una edición en letra grande, escríbela como especificación hermana: mismo libro, otra identificación de edición, otras páginas y volúmenes, otra cotización. No la escondas como nota al pie de la principal, o nadie la presupuestará.

### Probar el documento

Entrega la especificación a alguien que no haya participado y pídele que conteste cinco preguntas sin hablar contigo: ¿cuántas páginas? ¿qué papel interior? ¿cuánto mide el archivo de cubierta? ¿qué se aprueba antes de imprimir? ¿cuánto cuesta cada ejemplar a mil? Cada duda es un hueco.

![Ciclo de cuatro pasos que muestra cómo las preguntas y las cotizaciones devuelven cambios al documento](../../../assets/diagramas/clases/26-24-3.svg)

El ciclo recuerda que la primera versión rara vez es la última. Lo importante es que todas las imprentas coticen la misma versión; si respondes a una de ellas con un dato nuevo, envíalo a las demás con un número nuevo. No sigas el ciclo sin límite: fija una fecha a partir de la cual no hay cambios, salvo errores graves.

### Créditos, código de barras y elementos que dependen de terceros

Hay datos que no decide ni el diseñador ni la imprenta y que suelen llegar tarde. La página de créditos reúne título, autoría, edición, año, nombres de quienes intervinieron, ISBN, depósito legal cuando exista esa obligación y, a veces, la indicación del lugar de impresión. Qué es obligatorio depende del país, así que se confirma con la agencia o el organismo correspondiente; no es asesoría legal. En la especificación, anota qué campos faltan y quién los trae.

El código de barras de la contracubierta se genera a partir del ISBN y, en algunos mercados, lleva un complemento de precio. Necesita un tamaño legible, contraste suficiente y un área libre alrededor; un código sobre un fondo oscuro o una fotografía puede no leerse en la librería. Pide en la prueba que se escanee. Si el libro lleva un precio impreso, decide antes quién lo aprueba: cambiarlo después obliga a rehacer la cubierta o a pegar etiquetas.

Las imágenes, las ilustraciones y las fuentes tienen titulares. El documento técnico no es el lugar para negociar permisos, pero sí para registrar que están confirmados antes de enviar archivos, porque una tirada impresa con una imagen sin licencia no se corrige con una fe de erratas.

### Gestionar los cambios

Durante la producción casi siempre algo cambia: el papel no está disponible, el texto gana una hoja, la autora pide otra foto. El problema no es el cambio, es el cambio sin rastro. Para cada uno anota qué se modifica, por qué, quién lo pide, quién lo aprueba y qué más se ve afectado.

La última columna es la que evita errores. Un cambio de papel toca grosor, lomo, cubierta, peso, cajas y precio. Añadir páginas toca el múltiplo, el lomo, el costo y tal vez el plazo. Cambiar el acabado puede exigir otra prueba. Una regla práctica: si el cambio altera una cifra que aparece en más de un sitio, búscala en todo el documento y en los archivos antes de cerrar la versión.

Distingue además entre cambios antes y después de aprobar la prueba. Antes cuestan sobre todo tiempo; después pueden costar material ya fabricado, y la responsabilidad de pagarlo depende de lo pactado. Por eso la especificación dice en qué momento se considera cerrada.

### Reimprimir: la especificación no termina en la primera tirada

Un libro que se vende vuelve a imprimirse, a veces meses o años después, con otra persona al mando o con otra imprenta. Si solo quedan correos sueltos, habrá que reconstruir las decisiones de memoria. Al cerrar el pedido, archiva juntos la versión final de la especificación, los archivos exactos que se aprobaron, la prueba firmada, un ejemplar de referencia de la tirada y una nota con lo que falló o se improvisó.

El ejemplar de referencia vale mucho: permite comparar color, papel y apertura de la reimpresión con algo que se puede tocar. Guárdalo sin usar, lejos del sol y de la humedad, con la fecha y el número de pedido escritos en una tarjeta.

Antes de repetir, no copies sin mirar. Comprueba que el papel sigue disponible, que las normas de archivo de la imprenta no cambiaron, que el precio se ha vuelto a cotizar y que el texto incorpora las erratas detectadas. Si cambian las páginas o el papel, recalcula lomo y cubierta. Una reimpresión con «lo mismo de la otra vez» es la ocasión habitual en que reaparece un lomo descentrado.

### Comparar las respuestas

Cuando lleguen las ofertas, no las leas en el orden en que están escritas: cópialas a una tabla con las filas de tu especificación. Así aparecen las omisiones. Una imprenta puede haber cotizado un papel distinto, no incluir el laminado o dar el precio sin preparación. Marca cada celda como igual, distinta o no contestada, y pide que las distintas y las vacías se corrijan sobre la misma versión.

Con las bases iguales, el precio es un criterio entre varios. Mira también el plazo, la prueba incluida, las tolerancias, la forma de pago, la distancia de entrega y lo que dice sobre reclamos. Una oferta algo más cara con prueba de color y muestra física puede ahorrar una reimpresión. No conviertas esta frase en regla: depende del riesgo de tu libro. Anota la decisión y su motivo en `cambios.md` o en un apartado final, para que la próxima vez no empieces desde cero.

### Lo que no conviene escribir

Evita adjetivos sin medida («resistente», «premium»), marcas de papel obsoletas copiadas de otro proyecto, instrucciones contradictorias entre el texto y la plantilla, medidas sin unidad y frases que delegan sin decirlo («lo habitual»). Tampoco escribas como hecho lo que no confirmaste.

### Las tolerancias y la recepción

Una especificación completa dice también cómo se comprobará que el pedido es correcto. Ningún proceso físico es exacto: el corte, el plegado, el registro y el color tienen variaciones. Pregunta a la imprenta qué variación considera normal en cada uno y escríbela en el documento. Sin ese acuerdo, cualquier diferencia se discute después, con la tirada ya en el almacén.

Describe además el control de recepción en tres líneas: cuántos ejemplares se abrirán y de qué cajas, qué se mide (formato, grosor, alineación del lomo, paginación, apertura a 180 grados, coincidencia del color con la prueba) y en qué plazo se comunica un problema. Ese control usa lo aprendido en la autopsia. No es desconfianza, es la manera de detectar un fallo cuando todavía se puede corregir, antes de que los libros salgan hacia las librerías.

### Sostenibilidad dentro del documento

Las decisiones de impacto no van en un anexo de buenas intenciones. Van donde se ejecutan: en la línea del papel, la certificación y la constancia que se pide; en la de tirada, el criterio de demanda prevista; en la de embalaje, cajas ajustadas. Si algo de ello se va a declarar en los créditos, la especificación indica el texto exacto y la prueba que lo respalda, y recuerda que el uso de logotipos de certificación tiene reglas propias.

## Ejemplo guiado

Caso ficticio completo: «La orilla de los relojes».

### Antes: la primera solicitud

«Hola, necesito imprimir mi novela, unas 250 páginas, tamaño normal, papel bueno, tapa blanda, con brillo. ¿Cuánto sale?»

Faltan formato, páginas exactas, papel, color, archivos, tirada y plazo. «Con brillo» puede ser laminado brillante, barniz o estampado.

### Después: la especificación, versión 2

**Identificación.** Novela «La orilla de los relojes», Zoe Ibáñez, primera edición, español. Contacto y aprobación: coordinadora de la cooperativa. Versión 2. ISBN pendiente.

**Uso.** Lectura continua, transporte en bolso, varios préstamos previstos.

**Formato y mancha.** 150 por 230 milímetros. Márgenes interior 22, exterior 18, superior 18, inferior 22.

**Extensión.** 256 páginas, incluidas preliminares y blancas. Múltiplo requerido a confirmar.

**Texto.** Romana 11 sobre 14 puntos, sangría, capítulos en impar. Fuentes incrustadas.

**Interior.** Una tinta, negro. Papel ahuesado sin estucar, 80 gramos, volumen 1,5, fibra paralela al lomo, con certificación forestal y constancia en factura.

**Cubierta.** Cartulina de 250 gramos, cuatricromía a una cara, laminado mate, fibra paralela al lomo, solapas de 90 milímetros. Lomo estimado 16 milímetros, a confirmar. Archivo de 502 por 236 milímetros con solapas, según plantilla de la imprenta.

**Encuadernación.** Rústica fresada; cotizar como alternativa la cosida.

**Archivos.** PDF/X-4 si la imprenta lo admite, sangrado de 3 milímetros, imágenes a la resolución final.

**Pruebas.** Prueba digital de interior, prueba de color de cubierta y un ejemplar de muestra. Aprobación escrita en cinco días hábiles.

**Tiradas y entrega.** Precios para 500, 1.000 y 1.500. Entrega en la ciudad de la cooperativa, cajas de hasta 15 kilos, plazo deseado de cuatro semanas desde la aprobación.

**Condiciones.** Separar preparación, variable, flete e impuestos. Indicar validez, forma de pago, tolerancia de cantidad y precio por cada 16 páginas más.

Las 15 kilos por caja son una petición de manipulación de la cooperativa, no una norma.

### Peso y cajas

El interior pesa 128 hojas por 0,0345 metros cuadrados por 80 gramos, unos 353 gramos. La cubierta, con solapas, mide 0,502 por 0,236, unos 0,118 metros cuadrados, que a 250 gramos son unos 30 gramos. El ejemplar ronda 385 gramos con cola. Una caja de 15 kilos admite unos 38 ejemplares, así que la cooperativa pide cajas de 36 para dejar margen de embalaje.

### Costo de planificación

Supuestos inventados, en unidades monetarias (u.m.): preparación fija 600; variable por ejemplar 2,20 (papel 0,90, impresión 0,70, cubierta y encuadernación 0,60); flete 110 para 500, 150 para 1.000 y 200 para 1.500; sin impuestos.

| Tirada | Cuenta | Costo unitario |
| --- | --- | --- |
| 500 | (600 + 1.100 + 110) / 500 | 3,62 u.m. |
| 1.000 | (600 + 2.200 + 150) / 1.000 | 2,95 u.m. |
| 1.500 | (600 + 3.300 + 200) / 1.500 | 2,73 u.m. |

Pasar de 1.000 a 1.500 baja 0,22 por ejemplar y obliga a pagar 1.150 u.m. más en total (4.100 frente a 2.950). Si las ventas previstas rondan 700, la tirada de 1.000 ya deja margen y la de 1.500 invita a sobrar. La decisión se escribe con su razón.

### La prueba del documento

Un compañero lee la versión 2 y pregunta: «¿el lomo se lee de arriba abajo o al revés?» y «¿las solapas llevan color por dentro?». Zoe no lo había dicho. La versión 3 añade ambos datos y una lista de cambios: «v3: sentido del lomo; interior de cubierta en blanco».

### Segundo caso: un recetario que no puede usar la misma plantilla

Caso ficticio y breve. La misma cooperativa quiere un recetario de 96 páginas con fotografías a color. Alguien propone copiar la especificación de la novela y cambiar el título.

Antes: 150 por 230, interior en una tinta, papel ahuesado sin estucar, rústica fresada, márgenes iguales.

El uso cambia todo. El libro estará abierto en una cocina, se manchará, se consultará por recetas sueltas y muestra fotografías. La copia falla en cuatro puntos: el interior necesita cuatricromía; un ahuesado sin estucar apaga las fotos, aunque un estucado brillante podría reflejar la luz de la cocina; la rústica fresada no abre plano; y las imágenes a sangre requieren sangrado en el interior, no solo en la cubierta.

Después: 170 por 240 milímetros, interior a color sobre papel estucado mate de gramaje a decidir con muestra, encuadernación que abra plano (se cotizan cosida y anillada), imágenes con sangrado de 3 milímetros y prueba de color también del interior. El margen interior se define tras ver la maqueta abierta. El gramaje queda como pendiente con responsable y fecha, y no se disimula con una cifra.

La lección es que la plantilla sirve para no olvidar campos, no para copiar respuestas. Cada campo se vuelve a decidir desde el uso.

## Práctica

Taller de tres a cuatro horas; puedes repartirlo en dos sesiones.

Materiales: un manuscrito propio o ficticio, un programa de maquetación o de texto, impresora, regla, hoja de cálculo y las plantillas de ficha técnica y solicitud de cotización del repositorio.

1. (20 minutos) Escribe uso, público y vida esperada en un párrafo.
2. (40 minutos) Completa las capas del documento con unidades; marca pendientes.
3. (45 minutos) Compón la maqueta de muestra y la cubierta desplegada con guías.
4. (30 minutos) Imprime a tamaño real, lee y ajusta.
5. (30 minutos) Calcula lomo, peso y costo para tres tiradas con supuestos.
6. (20 minutos) Redacta la solicitud de cotización.
7. (30 minutos) Haz que otra persona conteste las cinco preguntas y publica la versión siguiente.

Entregables: `especificacion-imprenta.md`, `maqueta-muestra.pdf`, `costos.csv`, `solicitud-cotizacion.md` y `cambios.md`.

## Ejercicios

### Ejercicio 1: cazar vaguedades

Reescribe «papel bueno, tapa blanda resistente, tamaño bolsillo». Criterio de aceptación: cada expresión se vuelve dato con unidad o pendiente. Pista: bolsillo no es una medida.

### Ejercicio 2: lomo

Libro de 320 páginas, papel de 90 gramos y volumen 1,3. Criterio de aceptación: muestra el cálculo. Solución: 0,117 milímetros por hoja, 160 hojas, unos 18,7 milímetros de bloque, a confirmar.

### Ejercicio 3: cubierta

Formato 140 por 210, lomo 19, sangrado 3, sin solapas. Criterio de aceptación: ancho y alto del archivo. Solución: 305 por 216 milímetros.

### Ejercicio 4: costo

Fijos 500, variable 1,80, flete 90, tirada 800. Criterio de aceptación: fórmula y resultado. Solución: (500 + 1.440 + 90) / 800, unos 2,54 u.m.

### Ejercicio 5: comparar ofertas

Dos ofertas ficticias difieren en 8 %. Una omite flete. Criterio de aceptación: las pones sobre la misma base y dices qué preguntarías. Pista: pide la misma versión de especificación.

### Ejercicio 6: cambio de papel

Te ofrecen un sustituto de 80 gramos con volumen 1,8. Criterio de aceptación: recalculas lomo, dices qué cambia en la cubierta y qué muestra pides. Solución: 0,144 milímetros por hoja, unos 18,4 de bloque; cambia la cubierta y conviene versión nueva.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| La imprenta pregunta lo esencial | Faltan datos | Usar las capas como lista |
| Ofertas no comparables | Cada taller recibió algo distinto | Una sola versión fechada |
| Cubierta descentrada | Lomo supuesto | Confirmar con papel definitivo |
| Costo que nadie puede rehacer | Sin fórmula ni supuestos | Escribir cuenta y unidades |
| Archivos confundidos | Nombres sin versión | Nombrar con número y fecha |
| Precio sin flete ni impuestos | No se pidió desglose | Exigir partidas separadas |
| Maqueta que no se imprime | Se aprueba en pantalla | Leer a tamaño real |

El error más grave es el del lomo supuesto, porque afecta a toda la tirada y se ve en cada ejemplar. El más común es pedir precio antes de cerrar la maqueta, que obliga a rehacer las cotizaciones.

## Autoevaluación

1. ¿Qué hace que una especificación sea distinta de una ficha comercial?

<details><summary>Respuesta</summary>

Describe el objeto y su fabricación con datos comprobables para quien lo produce; no vende la obra.

</details>

2. ¿Por qué se escribe el uso antes de las medidas?

<details><summary>Respuesta</summary>

Porque justifica las decisiones y permite saber qué puede ceder si cambia el costo.

</details>

3. ¿Cómo se estima el grosor de una hoja?

<details><summary>Respuesta</summary>

Gramaje por volumen entre mil, en milímetros; la imprenta confirma el dato real.

</details>

4. ¿Cuánto mide el ancho de una cubierta sin solapas?

<details><summary>Respuesta</summary>

Dos anchos de página más el lomo más el sangrado de ambos lados.

</details>

5. ¿Por qué se piden tres tiradas?

<details><summary>Respuesta</summary>

Para ver cómo se reparte la preparación y decidir sin fiarse solo del unitario.

</details>

6. ¿Qué se hace si una imprenta plantea una duda?

<details><summary>Respuesta</summary>

Se corrige el documento, se numera la versión y se envía a todas.

</details>

7. ¿Qué datos del presupuesto deben separarse?

<details><summary>Respuesta</summary>

Preparación, variable, flete e impuestos, además de validez, pago y tolerancia de cantidad.

</details>

8. ¿Cuándo está lista la especificación?

<details><summary>Respuesta</summary>

Cuando una persona ajena puede responder las preguntas clave y rehacer el costo sin consultarte.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Especificación técnica | technical specification | Descripción completa de lo que se fabricará |
| Solicitud de cotización | request for quotation | Pedido formal de precio sobre una base definida |
| Desplegado de cubierta | cover spread | Archivo con contraportada, lomo, portada y sangrados |
| Lomo | spine | Franja que une las cubiertas sobre el bloque |
| Volumen del papel | bulk | Grosor relativo al peso, en centímetros cúbicos por gramo |
| Sangrado | bleed | Imagen que excede el corte para evitar bordes blancos |
| Costo unitario | unit cost | Costo de fabricación dividido por ejemplares recibidos |
| Tolerancia | tolerance | Variación aceptada respecto de lo pactado |
| PDF/X | PDF/X | Familia de normas de PDF para intercambio en impresión |
| Versión | version | Estado identificado y fechado de un documento |

## Evidencia y criterio de aceptación

El artefacto es `especificacion-imprenta.md` junto con `maqueta-muestra.pdf`, `costos.csv` y `solicitud-cotizacion.md`.

Lista de verificación:

- Identificación, versión y responsable de aprobación.
- Formato, márgenes, extensión, tipografías y estilos.
- Papeles de interior y cubierta con gramaje, volumen y fibra.
- Encuadernación, acabados, color, archivos y pruebas.
- Lomo y desplegado calculados y marcados como a confirmar.
- Tiradas, plazos, entrega y condiciones.
- Costo unitario reproducible con supuestos.
- Prueba con una persona ajena y cambios registrados.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Faltan datos esenciales o hay medidas sin unidad |
| Suficiente | Se puede cotizar y rehacer el costo |
| Sólido | Además compara alternativas, controla versiones y justifica por el uso |

## Límites

Esta clase no reemplaza el consejo de una imprenta, que conoce sus máquinas, ni cubre libros con troqueles complejos, desplegables o materiales especiales. Las medidas, los múltiplos de página y las normas de archivo que acepta cada taller varían. Los precios, plazos, plantillas y condiciones de proveedores y plataformas cambian: no se consultaron para esta versión, revísalos y anota la fecha.

Lo contractual depende de la ley aplicable; no es asesoría legal. Si usas IA para redactar o calcular, verifica cada cifra a mano y decláralo. Ética: no envíes a tres imprentas una especificación que sabes que nunca encargarás sin avisar que es un estudio. Accesibilidad: incluye la variante en letra grande si se prometió. Derechos: confirma licencias de fuentes e imágenes antes de entregar archivos.

### Preguntas frecuentes

¿Puedo dejar campos en blanco? Márcalos como pendientes con responsable y fecha.

¿Qué hago si no conozco el volumen del papel? Pide la ficha al proveedor o una maqueta en blanco.

## Fuentes

- ISO 15930 (serie), PDF/X: respalda los requisitos de archivos para impresión. (oficial; ficha confirmada: https://committee.iso.org/standard/55843.html , https://committee.iso.org/committee/52214/x/catalogue/p/1/u/0/w/0/d/0; consultada el 2026-12-25; contenido no consultado; las fichas respaldan la atribución general).
- ISO 216, formatos de papel: respalda la referencia a tamaños normalizados. (oficial; ficha confirmada: https://committee.iso.org/standard/36631.html; consultada el 2026-12-25; contenido no consultado; las fichas respaldan la atribución general).
- ISO 12647 (serie), control de procesos gráficos: respalda la referencia a pruebas y control de color. (ficha confirmada: https://committee.iso.org/standard/57816.html , https://committee.iso.org/standard/57833.html; consultada el 2026-12-25; contenido no consultado; las fichas respaldan la atribución general).
- Helmut Kipphan, Handbook of Print Media (Springer): respalda la descripción de procesos de impresión y acabado. (ficha confirmada: https://lccn.loc.gov/2001034398; consultada el 2026-12-25; contenido no consultado).
- Robert Bringhurst, The Elements of Typographic Style: respalda criterios de mancha y composición. (ficha confirmada: https://lccn.loc.gov/2004053913; consultada el 2026-12-25; contenido no consultado).
- Forest Stewardship Council (FSC) y PEFC, estándares de cadena de custodia: respaldan la mención de certificación del papel. (oficial; verificada: https://fsc.org/en/chain-of-custody , https://cdn.pefc.org/pefc.org/media/2020-02/66954288-f67f-4297-9912-5a62fcc50ddf/23621b7b-3a5d-55c9-be4d-4e6a5f61c789.pdf; consultada el 2026-12-25).

## Conexiones y siguiente paso

Este proyecto reúne el bloque: Retícula, mancha y márgenes; Color: RGB, CMYK y Pantone; Resolución, formatos de imagen y PDF/X; Papel: tipos, gramaje y volumen; Preprensa: sangrado, trazado y troquel; Cálculo de costos de producción; Cotización y trato con imprentas; Autopsia de un libro físico defectuoso; y Libros accesibles impresos: braille y letra grande. Se conecta también con las clases de cadena de suministro y distribución, donde el peso, las cajas y la tirada vuelven a importar.

El siguiente paso es la clase Del libro físico al libro digital. Allí el formato deja de ser fijo: el texto se adapta a la pantalla y algunas decisiones que aquí escribiste en milímetros pasan a ser estructura. Guarda tu especificación; te servirá de contraste para ver qué se conserva y qué cambia cuando el libro deja de tener lomo.

---

<div align="center">

**[← Clase 26.23](../../26/23/README.md) · [📘 Bloque 26](../../../partes/26-tipografia-diseno-y-produccion-fisica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 27.01 (otro bloque) →](../../27/01/README.md)**

[⏮ Bloque 25](../../../partes/25-software-y-produccion-editorial.md) · [Bloque 27 ⏭](../../../partes/27-digital-publishing-epub-y-accesibilidad.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
