<div align="center">

# 📗 Clase 50.07 — Simulador: dirigir una editorial por un año

**Bloque 50 · Evaluación, portafolio y simuladores · clase 7 de 12**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 50.06](../../50/06/README.md) · [📘 Bloque 50](../../../partes/50-evaluacion-portafolio-y-simuladores.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 50.08 →](../../50/08/README.md)**

[⏮ Bloque 49](../../../partes/49-etica-sostenibilidad-y-responsabilidad-editorial.md) · [Bloque 51 ⏭](../../../partes/51-carrera-innovacion-y-proyecto-final.md)

</div>

---

## Antes de empezar

Has visto cómo una editorial planifica catálogo, calcula costos y punto de equilibrio, gestiona flujo de caja y organiza comités y calendarios, en La editorial como empresa y Dirección y gerencia editorial. Aquí no vas a aprender nada de eso desde cero: vas a ponerlo en marcha al mismo tiempo, con consecuencias que se acumulan. Traes además tu registro de errores, que ahora se completa con un registro de decisiones.

El caso conductor es una editorial inventada, **Ediciones Marea Baja**. Publica narrativa breve y ensayo local. Tiene tres personas en plantilla (dirección editorial, producción y comunicación), colaboradores externos para corrección y diseño, doce títulos en fondo y una caja modesta. Tú la diriges durante doce meses. Todos los datos, precios, plazos y sucesos son ficticios y sirven para entrenar decisiones: no son una proyección de ningún negocio real.

Vas a producir `plan-anual.md`, `registro-decisiones.md` y `balance-final.md`.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Traducir un estado inicial (catálogo, presupuesto, equipo) en un plan anual coherente.
2. Calcular el punto de equilibrio y la contribución de un título con supuestos explícitos.
3. Distinguir resultado y flujo de caja y detectar meses de tensión.
4. Tomar decisiones bajo información incompleta, registrando opciones, supuestos y disparadores de revisión.
5. Ajustar el plan ante imprevistos sin perder coherencia.
6. Cerrar el año con un balance que separe suerte de decisión y extraiga lecciones.

## Por qué importa

Cada concepto de gestión por separado parece sencillo. Juntos, se vuelven difíciles: publicar más mejora el catálogo y agota la caja; reducir la tirada protege el dinero y sube el coste por ejemplar; contratar ayuda alivia al equipo y aumenta los fijos. La simulación obliga a sostener todo a la vez y a descubrir esas tensiones sin que nadie pierda su empleo ni su casa.

El valor no está en «ganar». Está en el registro: qué sabías, qué supusiste, qué elegiste y qué ocurrió. Con eso puedes decir después si decidiste bien o solo tuviste suerte.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Estado inicial | Define recursos y restricciones | Sin él cualquier plan es posible |
| Plan anual | Reparte títulos, dinero y tiempo | Vincula decisiones entre sí |
| Contribución | Lo que un título aporta tras sus costos | Decide qué sostiene la estructura |
| Caja | Entradas y salidas en el tiempo | Una editorial cierra por falta de liquidez, no solo por pérdidas |
| Registro | Opciones, supuestos y disparadores | Permite revisar y aprender |

## La idea, paso a paso

### Las reglas del simulador

La simulación dura un año dividido en cuatro trimestres. En cada uno ocurre lo mismo: lees el estado, sacas un suceso, decides, calculas y ajustas.

![Ciclo trimestral del simulador: leer el estado, recibir un imprevisto, decidir y justificar, calcular el efecto y revisar el plan](../../../assets/diagramas/clases/50-07-1.svg)

El ciclo muestra que cada trimestre termina cambiando el plan y empieza leyendo lo que ese cambio produjo. Lo que se ve es que la decisión no es un acto aislado sino un eslabón: lo que eliges en marzo estrecha lo que puedes elegir en junio. Sostiene que revisar el plan es parte del trabajo y no señal de haberse equivocado. Deja de valer si se juega como ritual y se cambia todo cada trimestre: un plan que no resiste nada tampoco sirve para coordinar.

Reglas básicas. Una decisión no se puede deshacer una vez que genera compromiso: firmar un contrato, enviar a imprenta. Cada decisión se escribe **antes** de conocer su efecto. No puedes usar información de sucesos futuros. Los cálculos se muestran. Si inventas un supuesto, lo anotas como tal. Y si juegas con otra persona, una hace de árbitro: saca sucesos y aplica consecuencias.

Las unidades monetarias (u) son ficticias, para que no las confundas con precios reales.

### El estado inicial

- **Caja:** 40.000 u.
- **Costos fijos:** 4.000 u al mes (sueldos, oficina, servicios): 48.000 al año.
- **Fondo (doce títulos):** aporta, ya descontadas regalías y reimpresiones, unas 2.000 u al mes: 24.000 al año.
- **Título nuevo tipo:** preproducción (edición, corrección, diseño) 3.000 u; impresión 2 u por ejemplar; precio de venta al público 16 u; la editorial cobra 8 u por ejemplar vendido tras descuentos de librería y distribución; regalía de autor de 1,6 u por ejemplar (10 % del precio de venta).
- **Capacidad:** el equipo puede producir como máximo seis títulos nuevos al año sin contratar más ayuda.
- **Cobros:** la librería paga con noventa días de retraso, aproximadamente. Las regalías se liquidan al año siguiente.

Antes de decidir nada, comprueba qué significa esto. Sin ningún título nuevo, el año termina con 24.000 u de ingresos del fondo y 48.000 de gastos fijos: un hueco de 24.000. La editorial no puede sobrevivir haciendo «lo mismo».

### Cuánto aporta un título

Tomemos una tirada de 1.500 ejemplares. Costo de producción: 3.000 de preproducción más 1.500 por 2 u de impresión, 3.000. Total: 6.000 u, pagado antes de vender.

Cada ejemplar vendido deja 8 u de cobro menos 1,6 de regalía, 6,4 u. El **punto de equilibrio** es 6.000 entre 6,4: unos 938 ejemplares vendidos. Si vendes 900, pierdes 240 u. Si vendes 1.200, ganas 1.680 u: 9.600 de cobros menos 1.920 de regalías menos 6.000 de producción.

Fíjate en lo que esto excluye: no hay devoluciones, no hay costo de almacenaje ni de envíos propios ni de promoción. Cada supuesto simplifica, y la simulación te permite añadirlos después. Si además asignas al título una parte de los costos fijos, el equilibrio sube mucho.

Con seis títulos que vendan 1.200 cada uno, la contribución es 10.080 u. Sumada al fondo, 34.080. Contra 48.000 de fijos, faltan 13.920. Este es el primer hallazgo del simulador, y conviene que lo sientas antes de leer soluciones: **un catálogo bien hecho y vendido correctamente puede no sostener la estructura**.

### Resultado y caja no son lo mismo

![Comparación entre el resultado de un título, que suma ingresos y costos de todo el año, y la caja, que mira cuándo entra y sale cada pago](../../../assets/diagramas/clases/50-07-2.svg)

La comparación muestra dos preguntas sobre el mismo dinero. Lo que se ve es que el resultado dice si vale la pena hacer un título y la caja dice si podrás pagar en la fecha en que toca. Sostiene que un proyecto rentable puede ahogar a la editorial si el pago va por delante del cobro. Deja de valer si se olvida que el resultado también tiene supuestos: una venta prevista que no llega estropea las dos cifras.

Veámoslo con el calendario. Supón que publicas dos títulos en cada uno de los tres primeros trimestres y que la producción de cada par cuesta 12.000 u. Los cobros de cada título llegan con retraso: digamos 4.000 u en el segundo trimestre, 9.000 en el tercero y 14.000 en el cuarto.

| Trimestre | Caja inicial | Fondo | Fijos | Producción | Cobros nuevos | Caja final |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 40.000 | 6.000 | 12.000 | 12.000 | 0 | 22.000 |
| 2 | 22.000 | 6.000 | 12.000 | 12.000 | 4.000 | 8.000 |
| 3 | 8.000 | 6.000 | 12.000 | 12.000 | 9.000 | -1.000 |
| 4 | -1.000 | 6.000 | 12.000 | 0 | 14.000 | 7.000 |

En el tercer trimestre la caja queda en negativo. La editorial no puede pagar, aunque los títulos vendan según lo previsto y lo cobrado en el cuarto trimestre la recupere. Además, a fin de año deberá regalías que no se han pagado todavía. Quien mire solo la contribución anual no verá la crisis.

### Las palancas

Frente al hueco y a la tensión de caja, tienes palancas. Cada una tiene coste.

- **Menos títulos o más espaciados.** Reduce inversión; reduce catálogo y la contribución.
- **Tiradas menores.** Menos dinero comprometido; más coste por ejemplar y riesgo de quedarte sin stock.
- **Reducir fijos.** Espacio compartido, jornadas distintas; afecta a personas, tiene obligaciones laborales y quita capacidad.
- **Preventa o financiación colectiva.** Trae caja antes; exige esfuerzo de comunicación y cumplir lo prometido.
- **Coediciones.** Reparte costo y riesgo; reparte también ingresos y control.
- **Fondos concursables o subvenciones.** Pueden aportar mucho; son inciertos y tienen bases y plazos.
- **Ingresos por servicios** (edición para terceros). Aportan caja; compiten por las horas del equipo.
- **Venta directa.** Cobra antes y sin descuento de librería; requiere logística y no debe romper la relación con librerías.

Ninguna es la solución. Tu plan es una combinación y la justificación de cada una. Para evaluarlas, escribe de cada palanca qué dinero mueve, cuándo lo mueve, qué trabajo exige y qué pasaría si falla. Una subvención que no llega, por ejemplo, no solo resta un ingreso: deja también gastos ya comprometidos en su nombre.

### Construir el plan anual

Un plan coherente responde en una página: qué publicarás (cuántos títulos, de qué colección, en qué meses), cuánto cuesta cada uno y cuándo se paga, cómo se cubren los fijos, qué capacidad usa cada mes, qué harás si las ventas son un 25 % menores y qué no vas a hacer.

La última pregunta vale tanto como las demás. Un plan que promete crecer, abrir colección, ir a tres ferias y mejorar la web sin aumentar recursos no es un plan sino una lista de deseos.

Incluye el **calendario de producción** con dependencias: un título para marzo exige manuscrito entregado meses antes, corrección, maquetación, pruebas e imprenta. Calcula hacia atrás desde la fecha de venta, con márgenes. La capacidad es un recurso: dos títulos en la misma quincena de cierre para la persona de producción es un cuello de botella.

### Registrar las decisiones

Cada decisión relevante lleva:

1. Número y trimestre.
2. Situación y pregunta.
3. Opciones consideradas, incluida «no hacer nada».
4. Elegida y razones.
5. Supuestos.
6. Qué dato te haría cambiar (disparador).
7. Efecto esperado en caja, plazos y personas.
8. Efecto observado (se completa después).

Escribir la opción «no hacer nada» obliga a comparar. A menudo es razonable y se omite por el impulso de actuar.

![Cuatro cuadrantes que cruzan el impacto de una decisión con la facilidad de revertirla para repartir el tiempo de análisis](../../../assets/diagramas/clases/50-07-3.svg)

La matriz muestra que no todas las decisiones piden el mismo esfuerzo. Lo que se ve es que el tiempo de análisis depende de impacto y reversibilidad, no de lo que más angustia. Sostiene que puedes ser rápido en lo reversible y lento en lo que compromete. Deja de valer cuando crees que algo es reversible y no lo es: una promesa pública, la relación con un autor o un despido rara vez se deshacen sin costo.

### Sensibilidad: qué supuesto manda

Antes de discutir qué libro publicar, averigua qué cifra cambia más el resultado. Se llama análisis de sensibilidad y aquí cabe en tres cálculos. Parte del título tipo con 1.200 ventas, que gana 1.680 u.

Si las ventas bajan un 10 %, a 1.080, los cobros son 8.640, las regalías 1.728 y el resultado, 912 u: se pierde casi la mitad de la ganancia por una caída pequeña. Si la impresión sube de 2 a 2,4 u por ejemplar, el coste de la tirada de 1.500 pasa de 3.000 a 3.600 y el resultado baja a 1.080. Si la preproducción se reduce en 500 u, el resultado sube a 2.180.

La conclusión es que la venta es el supuesto más frágil y el que más pesa. Eso dirige tu atención: conviene más investigar la demanda que regatear la impresión. Y explica por qué una rebaja de coste que se obtiene reduciendo la calidad de la corrección puede costar ventas y no valer la pena.

Haz la sensibilidad con una sola variable cada vez para ver su efecto. Después, combina dos o tres en el escenario pesimista, porque en la vida suelen ir juntas: si un libro se retrasa, además puede venderse menos.

### La preventa sin autoengaño

La preventa adelanta caja y da una señal temprana de interés, pero tiene reglas. El dinero que entra antes de que el libro exista conlleva una obligación: entregar, en la fecha prometida, lo anunciado. Si el libro no sale, hay que devolver. Por eso no es un ingreso libre hasta que el libro está entregado.

En los números del simulador, una preventa que trae 2.000 u mejora la caja del trimestre, pero no aumenta las ventas totales por sí sola: buena parte de quienes compran antes habrían comprado después. Anota qué parte consideras venta adicional y qué parte solo anticipada. Una proyección que suma la preventa como si fuera todo dinero nuevo cuenta dos veces.

Define también su límite de honestidad: no anuncies una fecha que sabes improbable para cerrar la caja. Es el tipo de decisión que parece resolver un problema y crea uno de confianza que después cuesta más.

### La capacidad del equipo en semanas

Convierte el plan en semanas de trabajo. Supón, de forma ficticia, que cada título exige a la persona de producción seis semanas repartidas y que dispone de unas cuarenta y cuatro semanas efectivas al año, descontando vacaciones, ferias, imprevistos y administración. Seis títulos son treinta y seis semanas: queda margen de ocho. Una subvención que exige un informe, una reimpresión urgente o un autor que entrega tarde consumen ese margen.

Ahora mira la distribución. Si cuatro de los seis títulos se cierran entre septiembre y noviembre para llegar a la campaña de fin de año, las semanas no se reparten, se amontonan. El cuello de botella no aparece en el total anual. Dibuja las semanas de cierre en un calendario y marca las superposiciones antes de decidir fechas.

El mismo razonamiento sirve para la comunicación. Un lanzamiento necesita trabajo antes y después de la fecha, y dos libros en la misma semana compiten entre sí por la atención de librerías y medios.

### Información incompleta

Nunca sabrás las ventas de un título antes de publicarlo. Trabaja con **escenarios**: pesimista, central y optimista, cada uno con sus cifras, y pregunta si el plan sobrevive al pesimista. Si no sobrevive, decide qué harías y cuándo, antes de que ocurra. Un disparador como «si a los tres meses las ventas no llegan a 500, no se reimprime y se reduce la tirada del siguiente» es más útil que una intuición.

Ten cuidado con los **títulos comparables**. Si tu único dato es «el libro parecido vendió mucho», pregunta en qué se parecen de verdad: autor, precio, momento, canales.

### Personas

En una editorial de tres, la ausencia de una persona detiene un proceso. El simulador debe contar la capacidad en horas o semanas y no solo en dinero. Si decides un séptimo título, di quién lo hará, qué deja de hacer y qué pasa si alguien enferma. Las decisiones sobre empleo o condiciones laborales dependen de la ley y de cada contrato; en la simulación no las trates como ajustes de una celda.

### Elegir qué publicar

El plan de Marea Baja no puede llenarse de casillas vacías llamadas «título 1» y «título 2». Aunque los libros sean ficticios, cada uno necesita una ficha mínima: tema, lector esperado, canal principal, estado del manuscrito, razón para estar en el catálogo y supuesto de ventas. Sin esa ficha, la contribución es un número sin origen.

Para elegir entre propuestas, puntúa cada una con cuatro preguntas: ¿encaja en la colección?, ¿tenemos cómo llegar a su lector?, ¿es compatible el costo con lo que podemos vender?, ¿cuánto depende de una condición que no controlamos? Un libro excelente sin canal puede ser una peor decisión que uno correcto con un canal claro, y esa frase merece discutirse, porque una editorial también publica por valor cultural. Si decides publicar algo por razones culturales aunque no se cubra, dilo en el plan y di de dónde sale el dinero que lo sostiene.

### Autores y lectores

Cada decisión afecta a alguien fuera de la oficina. Retrasar un título rompe expectativas de un autor; pagar regalías tarde erosiona la confianza y puede incumplir contrato; subir precios sin explicación afecta a lectores y librerías. Incluye en cada decisión una línea: a quién afecta y cómo se le comunica.

### Sucesos

El árbitro saca un suceso por trimestre. Algunos ejemplos ficticios que puedes usar o mezclar:

- La imprenta avisa de tres semanas de retraso.
- Un título del fondo se menciona en un programa y agota existencias.
- Una subvención que contabas se resuelve negativamente.
- Un autor entrega un manuscrito con seis semanas de retraso.
- Una editorial extranjera pregunta por los derechos de traducción de un título.
- El distribuidor cambia sus plazos de pago.
- La persona de producción pide reducir jornada.
- Una librería importante devuelve un 30 % de un envío.

Para cada suceso, define qué cambia en números o plazos antes de decidir, y no después, para no inventar consecuencias a la medida de tu preferencia.

### El árbitro y las reglas de equidad

Si juegas con otra persona, el árbitro necesita normas para no convertirse en guionista a su favor. Prepara las cartas de suceso antes de empezar, con su efecto numérico escrito. Las sacas al azar. No modificas un efecto porque alguien haya decidido bien o mal. Puedes añadir matices narrativos (quién avisa, por qué medio), pero no cambiar los datos.

Tampoco inventes información que la dirección no pueda conocer y después castigues por no haberla previsto. Si un dato es relevante para decidir, debe estar disponible, aunque sea como probabilidad: «la subvención se resuelve en mayo y en el ejercicio la mitad de las veces se niega». La dirección puede pedir datos, pero cada consulta cuesta tiempo, y el árbitro lo descuenta de la capacidad.

Al final, el árbitro no juzga quién ganó. Señala decisiones sin registro, supuestos que no se anotaron y sucesos cuyo efecto se interpretó generosamente.

### El cierre como reunión

Aunque juegues solo, cierra con una reunión ficticia: imagina que presentas el año a una junta. En cinco minutos cuentas qué se propuso, qué pasó, qué decidiste cuando cambió y qué pides para el año siguiente. Las preguntas incómodas son las mejores: ¿qué harías si repitieran el suceso del distribuidor?, ¿qué título no volverías a aprobar?, ¿qué parte del resultado no controlaste?

Prepara también la lista de obligaciones que pasan al año siguiente: regalías por liquidar, facturas de imprenta, contratos firmados, preventas sin entregar. Un balance que las omite da una imagen mejor de lo que es y la primera semana del año siguiente la corrige con dureza.

Termina con tres propuestas concretas para el segundo año, cada una con su condición. Por ejemplo, mantener cinco títulos solo si la caja de cierre supera un umbral, o abrir una línea de servicios editoriales solo si hay horas libres comprobadas y no supuestas.

### Cerrar el año

El balance final compara plan y realidad en cuatro frentes: catálogo (qué se publicó y qué no), dinero (resultado y caja, con las obligaciones pendientes), personas (carga y capacidad) y relaciones (autores, librerías, lectores). Termina con lecciones: qué decisión cambiarías y por qué, qué fue suerte, qué proceso cambiarías y qué dato te habría ayudado.

Separar **suerte** de **decisión** es lo más difícil. Una decisión puede ser buena y salir mal, y mala y salir bien. Juzga la decisión con la información de entonces y el resultado con la realidad.

### Límites del simulador

Este modelo no tiene impuestos, financiación bancaria, inflación, devoluciones realistas ni competencia. Los números son redondos para poder calcular a mano. Sus resultados entrenan el razonamiento; no dicen cuánto venderá nada.

## Ejemplo guiado

Todo es ficticio.

### Caso 1: el plan de Javiera

Javiera Molina, personaje inventado, dirige Marea Baja. Su primer borrador: seis títulos de 1.500 ejemplares, dos por trimestre en los primeros tres. Calcula contribución: 10.080. No alcanza y la caja se hunde en el tercero.

**Decisión 1, espaciar y reducir.** Opciones: (a) seis títulos como estaban; (b) cinco títulos con dos tiradas de 1.000; (c) seis con preventa; (d) no publicar nada nuevo. Calcula (b): cada título de 1.000 cuesta 3.000 + 2.000 = 5.000, y el equilibrio es 782 ejemplares vendidos. Elige (b) combinada con preventa en dos títulos. Supuesto: la preventa aporta 2.000 u por título antes de imprimir. Disparador: si la preventa del primer título no llega a 1.000 u, no se cuenta con la del segundo.

**Decisión 2, coedición.** Una universidad ficticia ofrece cubrir la mitad de la producción de un ensayo a cambio de 40 % de los cobros. Con un costo de 6.000 y ventas esperadas de 1.200, Marea Baja pondría 3.000, cobraría 60 % de 9.600, 5.760, y pagaría regalías, 1.920, si asume todas. Resultado: 5.760 - 1.920 - 3.000 = 840 frente a 1.680 sin coedición. Gana menos, pero compromete la mitad de dinero. Javiera lo acepta solo para el título de mayor incertidumbre.

Observa que la coedición baja la ganancia esperada y reduce el riesgo. Si las ventas fueran de 800: sin coedición, 6.400 - 1.280 - 6.000 = -880; con coedición, 3.840 - 1.280 - 3.000 = -440. La pérdida se reduce a la mitad.

**Antes:** «Publicaremos más para crecer». **Después:** «Cinco títulos, una coedición en el ensayo incierto, preventa en dos, sin tercera feria. Si al cierre del primer semestre la caja baja de 10.000, el quinto título pasa al año siguiente».

### Caso 2: el suceso del segundo trimestre

El árbitro saca: «un título del fondo aparece en un programa y se agota». Javiera tiene 400 ejemplares y la imprenta tarda cuatro semanas en reimprimir. Opciones: reimprimir 500, 1.500 o nada. Con una venta esperada de 800 en tres meses (muy incierta), reimprimir 1.500 compromete 3.000 u (2 u por ejemplar, sin preproducción) con la caja en 8.000; reimprimir 500, 1.000 u. Elige 500, con disparador: si se agotan en dos semanas, segunda tanda. El efecto observado se completa al trimestre siguiente, y el registro dirá si la prudencia costó ventas.

### Caso 3: la lección de cierre

Javiera termina con caja positiva y una pérdida contable pequeña. Su balance dice: «La decisión de coeditar fue buena con la información disponible; las ventas del fondo por la mención fueron suerte y no las repito en el plan. Cambiaré el proceso: la proyección de caja se actualiza cada mes, no cada trimestre». La última línea es la más valiosa.

### Caso 4: el tercer trimestre, paso a paso

Javiera tiene 8.000 u de caja al inicio del tercer trimestre y el árbitro saca: «el distribuidor amplía su plazo de pago en un mes». El efecto se define antes de decidir: un tercio de los cobros nuevos previstos para este trimestre, 3.000 de los 9.000, se desplaza al siguiente.

Recalcula la caja con la versión original de seis títulos: 8.000 + 6.000 de fondo - 12.000 de fijos - 12.000 de producción + 6.000 de cobros = -4.000. El hueco es mayor que el previsto.

Opciones: (a) pedir a la imprenta pago en dos plazos; (b) posponer un título al año siguiente; (c) negociar un anticipo con el distribuidor; (d) pedir un préstamo, que no está modelado; (e) atrasar pagos a colaboradores, que Javiera descarta por principio y porque dañaría relaciones. Elige (b) para uno de los dos títulos del trimestre: ahorra 6.000 de producción y deja la caja en 2.000. Comunica a la autora afectada la nueva fecha y la razón, y anota el disparador: si en noviembre los cobros no alcanzan lo previsto, el colchón no permite ningún gasto nuevo.

Observa qué se pierde: un título menos reduce la contribución anual y puede dañar la confianza de la autora. La elección no es gratis y el registro debe decirlo. Si Javiera se hubiera limitado a anotar «se pospone un libro», no podría evaluar después si la decisión fue buena.

## Práctica

### Taller: dirige Marea Baja

**Materiales.** Los datos iniciales de esta clase, una hoja de cálculo, cartas de suceso (escríbelas en papeles), tu registro de errores y, si es posible, una persona árbitro.

**Tiempo.** De cuatro a seis horas, repartidas en cuatro sesiones, una por trimestre.

1. **Estado (20 min).** Copia los datos y calcula el hueco sin títulos nuevos.
2. **Plan inicial (60 min).** Una página, calendario y presupuesto mensual de caja.
3. **Escenarios (30 min).** Ventas central y 25 % menor.
4. **Cuatro trimestres (40 min cada uno).** Suceso, decisiones, cálculo y ajuste.
5. **Balance (45 min).** Cuatro frentes y lecciones.
6. **Revisión ajena (20 min).** Alguien lee el registro y pregunta por dos decisiones.

**Entregables.** `plan-anual.md` (con sus versiones), `registro-decisiones.md` y `balance-final.md`. Si usas IA para generar sucesos, revisa que sean coherentes y declara su uso.

## Ejercicios

### 1. Punto de equilibrio

Calcula el equilibrio de un título con preproducción de 4.000, impresión de 2,5 u, tirada de 1.000, cobro de 8 y regalía de 1,6.

**Criterio de aceptación:** muestra el cálculo y lo que excluye. **Pista:** costo total 6.500; contribución 6,4; unos 1.016 ejemplares, más que la tirada. **Solución comentada:** con esa tirada el título no puede cubrirse; hay que cambiar precio, costo, tirada o fuentes de financiación.

### 2. Encuentra el mes de tensión

Con la tabla de caja, adelanta la producción de los dos últimos títulos al primer trimestre y recalcula.

**Criterio:** muestra en qué trimestre la caja es negativa y cuánto. **Pista:** mueve los 12.000 de producción y deja los cobros donde estaban.

### 3. Una coedición

Define términos en que la coedición mejore el resultado si se venden 800 y empeore si se venden 1.200.

**Criterio:** dos cálculos comparados. **Pista:** ajusta la parte de cobros y la de costos.

### 4. Disparadores

Escribe tres disparadores para tu plan con dato, umbral, fecha y acción.

**Criterio:** cada uno se puede comprobar en una fecha. **Pista:** «si las ventas son bajas» no es un umbral.

### 5. La decisión no tomada

Toma una decisión del registro y argumenta por qué «no hacer nada» habría sido mejor o peor.

**Criterio:** compara con los mismos supuestos. **Pista:** incluye el coste de oportunidad.

### 6. Comunicar un retraso

Redacta el mensaje al autor cuando decides posponer un libro.

**Criterio:** explica la razón, la nueva fecha o el proceso para fijarla y lo que se mantiene. **Pista:** no prometas lo que tu caja no sostiene.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Plan rentable y caja en rojo | Se ignora el calendario de cobros | Proyecta la caja mes a mes |
| Todos los títulos venden lo previsto | Sin escenarios | Calcula pesimista y disparadores |
| Se calcula sin fijos | Contribución confundida con ganancia | Suma la estructura al balance |
| Decisiones sin alternativa | Se escribió después del hecho | Registra opciones antes |
| Plan con todo y sin recursos | Falta de prioridad | Escribe qué no se hará |
| Cargar al equipo sin contar horas | Solo se mira dinero | Planifica capacidad por semana |
| Presentar cifras como reales | Se olvida que es ficticio | Rotula datos como simulados |

El error más grave es escribir el registro de decisiones al final. Entonces todo parece haber tenido sentido y no se aprende nada: la memoria reorganiza las razones para que encajen con el resultado.

El segundo es tratar a las personas y los autores como filas. La simulación debe entrenar también cómo se comunica una mala noticia.

## Autoevaluación

**1. ¿Qué te dice que el fondo aporta 24.000 frente a 48.000 de fijos?**

<details><summary>Respuesta</summary>

Que sin títulos nuevos u otras fuentes hay un hueco de 24.000 al año; la estructura no se sostiene solo con lo publicado.

</details>

**2. ¿Por qué seis títulos con 1.200 ventas no bastan?**

<details><summary>Respuesta</summary>

Porque aportan 10.080 u y el hueco es de 24.000. Faltan 13.920, que hay que cubrir con otras palancas o reduciendo fijos.

</details>

**3. ¿Puede una editorial quedar sin caja con títulos rentables?**

<details><summary>Respuesta</summary>

Sí, cuando paga la producción antes de cobrar y los cobros llegan con retraso; la rentabilidad no asegura liquidez.

</details>

**4. ¿Qué ventaja y costo tiene una coedición?**

<details><summary>Respuesta</summary>

Reparte inversión y riesgo, lo que limita pérdidas, pero reparte también ingresos y control, lo que reduce la ganancia esperada.

</details>

**5. ¿Qué es un disparador?**

<details><summary>Respuesta</summary>

Un dato con umbral y fecha que, al cumplirse, activa una acción decidida de antemano.

</details>

**6. ¿Cómo separas suerte de decisión?**

<details><summary>Respuesta</summary>

Juzgando la decisión con la información disponible entonces y, aparte, anotando qué resultados dependieron de hechos que no podías prever.

</details>

**7. ¿Qué se anota antes de conocer el efecto?**

<details><summary>Respuesta</summary>

Opciones, elección, razones, supuestos, disparador y efecto esperado; el observado se añade después.

</details>

**8. ¿Sirve el resultado del simulador para prever ventas?**

<details><summary>Respuesta</summary>

No. Los datos son inventados y el modelo omite factores; sirve para practicar razonamiento y decisión.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Fondo editorial | backlist | Títulos ya publicados que siguen vendiéndose. |
| Contribución | contribution | Cobros de un título menos sus costos directos y regalías. |
| Punto de equilibrio | break-even point | Ventas en las que los cobros cubren los costos considerados. |
| Flujo de caja | cash flow | Entradas y salidas de dinero a lo largo del tiempo. |
| Tirada | print run | Número de ejemplares impresos de una vez. |
| Coedición | co-edition | Acuerdo entre dos entidades para compartir un título. |
| Escenario | scenario | Conjunto de supuestos sobre cómo puede salir algo. |
| Disparador | trigger | Condición comprobable que activa una revisión o acción. |

## Evidencia y criterio de aceptación

El artefacto son el plan anual, el registro de decisiones y el balance final de la editorial simulada. El criterio de aceptación: plan coherente, registro de decisiones y cierre con lecciones.

Lista de verificación:

- Estado inicial copiado y hueco calculado.
- Plan con calendario, caja y capacidad.
- Escenarios central y pesimista.
- Cada trimestre con suceso, decisión registrada antes del efecto y ajuste.
- Versiones del plan conservadas.
- Balance en cuatro frentes, con suerte y decisión separadas.
- Datos rotulados como ficticios.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Coherencia | Metas sin recursos | Recursos y metas compatibles | Incluye lo que no se hará |
| Cálculo | Cifras sin mostrar | Equilibrio y caja correctos | Escenarios y disparadores |
| Registro | Escrito al final | Antes del efecto | Opciones comparadas y observados |
| Aprendizaje | Lista de hechos | Lecciones | Cambios de proceso comprobables |

## Límites

Es un juego de entrenamiento. Los números, plazos y sucesos son inventados; los descuentos, plazos de pago, regalías y costos reales varían mucho entre países, canales y contratos, y debes verificarlos en tu contexto. No es asesoría financiera, fiscal, laboral ni legal.

El modelo simplifica devoluciones, impuestos, financiación y competencia. Si amplías la simulación, añade una complicación por vez para entender su efecto.

Las convenciones de gestión cambian entre microeditoriales, sellos de un grupo y editoriales universitarias; lo que aquí se decide en una tarde en otros lugares pasa por comités.

Sobre ética: simular no autoriza a normalizar pagos tardíos o condiciones abusivas. Sobre IA: si una herramienta calcula o propone, revisa cada número. Sobre accesibilidad: presenta tablas con encabezados y resume en texto lo que muestran.

### ¿Puedo cambiar los datos iniciales?

Sí, si lo haces antes de empezar y los rotulas como ficticios. Cambiarlos a mitad del juego para que el plan funcione anula el ejercicio.

### ¿Se puede jugar en equipo?

Sí, y cambia la experiencia. Asigna papeles: dirección, producción y comunicación, cada uno con intereses legítimos y a veces opuestos. Producción defenderá márgenes de tiempo, comunicación pedirá fechas que coincidan con ferias y dirección mirará la caja. La tarea no es que alguien gane la discusión, sino que las decisiones queden escritas con las objeciones que se desoyeron y por qué. Esa constancia permite revisar después si la objeción tenía razón, sin que nadie tenga que reconstruirla de memoria ni discutir quién la planteó.

### ¿Cuánto detalle debe tener el presupuesto?

El suficiente para que una decisión cambie si el dato cambia. Si una partida es minúscula y no afecta ninguna elección, agrúpala. Si no sabes cuánto cuesta algo importante, escribe un rango, di que es supuesto y busca cómo lo estimarías en la realidad. La precisión falsa, como decimales en una venta adivinada, confunde más de lo que ayuda.

### ¿Qué hago con dos decisiones que se contradicen?

Regístralas y explica la contradicción. A veces revela que cambió un supuesto, y eso es normal. Otras veces revela que una se tomó sin mirar la otra, y entonces el cambio de proceso es simple: antes de cada decisión, releer las anteriores que afectan a la misma caja o al mismo calendario.

### ¿Y si mi editorial quiebra en la simulación?

No es un fracaso del ejercicio. Registra en qué trimestre, por qué y qué decisión anterior lo habría evitado o no.

## Fuentes

- Giles Clark y Angus Phillips, *Inside Book Publishing*, Routledge. Qué respalda: la organización de la actividad editorial, costos y calendario (sugerida, no consultada en esta versión).
- John B. Thompson, *Merchants of Culture*, Polity. Qué respalda: la dinámica económica y las presiones del sector editorial (sugerida, no consultada en esta versión).
- Thomas Woll, *Publishing for Profit*, Chicago Review Press. Qué respalda: la gestión financiera de editoriales pequeñas (sugerida, no consultada en esta versión).
- Annie Duke, *Thinking in Bets*, Portfolio, 2018. Qué respalda: distinguir calidad de la decisión y resultado (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Integra La editorial como empresa y Dirección y gerencia editorial, usa las plantillas de Registro de errores y mejora continua y deja material para la Certificación interna de competencias. El registro de decisiones es también evidencia para el Portafolio profesional del editor.

El siguiente paso es Simulador: crisis editorial. Allí el plan se interrumpe por un incidente y tendrás horas en lugar de meses. Guarda tus disparadores: en una crisis, lo que decidiste con calma ayuda.

---

<div align="center">

**[← Clase 50.06](../../50/06/README.md) · [📘 Bloque 50](../../../partes/50-evaluacion-portafolio-y-simuladores.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 50.08 →](../../50/08/README.md)**

[⏮ Bloque 49](../../../partes/49-etica-sostenibilidad-y-responsabilidad-editorial.md) · [Bloque 51 ⏭](../../../partes/51-carrera-innovacion-y-proyecto-final.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
