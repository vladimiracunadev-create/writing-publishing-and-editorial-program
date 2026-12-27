<div align="center">

# 📗 Clase 37.09 — Presupuesto anual

**Bloque 37 · La editorial como empresa · clase 9 de 24**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 37.08](../../37/08/README.md) · [📘 Bloque 37](../../../partes/37-la-editorial-como-empresa.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 37.10 →](../../37/10/README.md)**

[⏮ Bloque 36](../../../partes/36-propiedad-intelectual-y-derechos.md) · [Bloque 38 ⏭](../../../partes/38-direccion-y-gerencia-editorial.md)

</div>

---

**Roles que más usan esta parte:** [Editor/a de adquisiciones](../../../roles/editor-adquisiciones.md) · [Editor/a de colección o serie](../../../roles/editor-coleccion.md) · [Gerente / director/a editorial](../../../roles/gerente-editorial.md) · [Gerente comercial y de ventas](../../../roles/gerente-comercial-ventas.md) · [Publisher y fundador/a de microeditorial](../../../roles/publisher-microeditor.md) · [Productor/a audiovisual y escénico](../../../roles/productor-audiovisual-escenico.md)

## Antes de empezar

Ya tienes el plan editorial, las fichas de viabilidad, los costos, los precios, el punto de equilibrio y la proyección de caja. El presupuesto junta todo eso en un solo documento que responde una pregunta: si hacemos lo que pensamos hacer este año, ¿cuánto entrará, cuánto saldrá y qué quedará? Necesitas tus archivos `plan-editorial.md`, `costos.csv` y `caja.csv`.

El caso es Editorial Arrayán, ficticia. Recuerda sus cifras inventadas, en unidades monetarias (um): ingresos esperados de 78.000 entre librerías, venta directa, encargos, derechos y fondos; seis novedades propias con 3.000 de preparación y 2.000 de impresión cada una; encargos con 11.000 de costos; regalías por 6.000; logística, 3.600; estructura, 24.000.

Vas a producir `presupuesto.csv` y `presupuesto-supuestos.md`: un presupuesto anual por título y por mes, con supuestos escritos y una reserva de contingencia.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Construir un presupuesto desde los títulos hacia arriba, no desde una meta.
2. Separar ingresos, costos directos, estructura y reserva.
3. Distribuir las cifras por mes y conectarlas con la caja.
4. Justificar una reserva de contingencia y decidir cuándo usarla.
5. Revisar cada trimestre lo previsto contra lo real y explicar desviaciones.
6. Recalcular cuando cambia un supuesto sin forzar las cifras hacia la meta.

## Por qué importa

Sin presupuesto, las decisiones se toman una a una y nadie sabe si caben juntas. Se aprueba la imprenta de un libro, luego una feria, después un anticipo, y en septiembre no hay dinero. Con presupuesto, cada decisión se compara con lo previsto: ¿cabe?, ¿qué desplaza?

El presupuesto también es una herramienta de conversación. Permite explicar a quien financia, a quien colabora o a un socio por qué se hará cierta cantidad de libros y no más, y qué pasa si las ventas bajan.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| De abajo arriba | Se suma título por título | Las cifras tienen origen |
| Costos directos | Existen solo si hay ese proyecto | Muestran qué aporta cada uno |
| Estructura | Se paga igual | Debe cubrirse con la suma de contribuciones |
| Reserva | Cantidad apartada | Absorbe lo que no se pudo prever |
| Revisión | Comparación periódica | Convierte el plan en aprendizaje |

## La idea, paso a paso

### Qué es un presupuesto

Un **presupuesto** es la traducción del plan a cifras para un periodo: qué se espera ingresar y gastar, por qué y cuándo. No es una predicción exacta ni una promesa. Es una hipótesis ordenada, con supuestos visibles, contra la que se mide lo que ocurre.

Conviene distinguirlo de dos documentos cercanos. La **proyección de caja** muestra cuándo se mueve el dinero. El **estado de resultados** muestra lo que de hecho ocurrió en el periodo según la contabilidad. El presupuesto se prepara antes y se compara con ambos.

### De abajo hacia arriba

Hay dos formas de presupuestar. **De arriba abajo** parte de una meta: queremos ingresar 100.000. **De abajo arriba** parte de los proyectos: este libro venderá tanto, este encargo paga tanto, y se suma. La primera puede ser útil para fijar ambición; la segunda es la que dice si hay algo que la sostenga.

![Secuencia para construir el presupuesto: plan editorial, ingresos y costos por título, encargos, estructura, reserva y comprobación](../../../assets/diagramas/clases/37-09-1.svg)

La secuencia muestra que el presupuesto empieza en el plan y termina en una comprobación. Si no cuadra, se vuelve al plan y se cambian títulos, fechas o gastos, no se infla el ingreso. Deja de valer en partidas sin proyecto, como los gastos generales, que se estiman a partir del historial o de contratos.

### Ingresos por fuente y por título

Cada línea de ingresos lleva tres cosas: el monto, el supuesto y el origen. Los ingresos de librería se calculan como ejemplares vendidos netos de devoluciones por neto por ejemplar. Los de venta directa, por ejemplares por precio. Los encargos, por contrato o propuesta. Los derechos, por licencias conocidas y una parte muy prudente de las posibles. Los fondos, solo los adjudicados como seguros y los postulados marcados aparte.

Para Arrayán: librerías 30.000, venta directa 10.000, encargos 26.000, derechos 3.000 y fondos 9.000. Total, 78.000. Anota que 9.000 de fondos y parte de los 26.000 de encargos todavía no están firmados. Si separas ingresos **seguros** (contratos firmados), **probables** (historial o propuestas avanzadas) y **posibles**, verás cuánto del presupuesto depende de cosas que aún no ocurrieron.

### Costos directos por título

Los **costos directos** existen solo porque existe ese proyecto: preparación, impresión, logística, regalías. Para cada novedad, 3.000 de preparación y 2.000 de impresión. En el año, seis novedades suman 18.000 y 12.000.

Las regalías, 6.000, y la logística, 3.600, se reparten por título según ventas. Los costos de encargos, 11.000, van a cada encargo. Si sumas los directos, 30.000 de títulos, 11.000 de encargos, 6.000 de regalías y 3.600 de logística, obtienes 50.600.

La diferencia entre ingresos y costos directos, 27.400 um, es la **contribución** total: lo que queda para sostener la estructura y la reserva.

### Estructura

Los **costos de estructura** se pagan aunque no salga ningún libro: sueldos, arriendo, servicios, contabilidad, herramientas. En Arrayán, 24.000 al año, 2.000 al mes. Conviene presupuestarlos por concepto, con los contratos vigentes y los aumentos previsibles. No olvides el tiempo de la dirección que no está pagado: si Inés cobra menos de lo que trabaja, anótalo como costo invisible que sostiene el proyecto.

27.400 − 24.000 = 3.400 um. Es el resultado esperado antes de la reserva.

### La reserva de contingencia

La **reserva de contingencia** es una cantidad apartada para lo que no se pudo prever: una imprenta más cara, una ventaja que no llega, una devolución mayor. No es un colchón para cubrir errores de planificación evidentes, ni una partida que se gasta porque está ahí.

Para Arrayán, 3.000 um. Con ella, el resultado previsto baja a 400. Es un margen muy estrecho: cualquiera de los ingresos no firmados que falte lo convierte en pérdida. Ese es un hallazgo, y el presupuesto sirve para verlo.

¿Cuánto reservar? No hay porcentaje universal. Puedes partir de la experiencia, medir cuánto se desviaron los costos en años anteriores o sumar los riesgos identificados por probabilidad y efecto. Justifica la cifra y fija quién autoriza su uso.

### Distribuir por mes

El presupuesto anual no basta. Cada línea se sitúa en el mes en que ocurre el gasto o el ingreso, no necesariamente en que se paga. La caja hace el segundo movimiento. Si el presupuesto dice que se vende en noviembre y la distribuidora paga en febrero, el resultado y la caja discrepan, y eso es correcto.

Arrayán concentra preparación e impresión entre febrero y octubre y los ingresos, al final del año. El presupuesto mensual muestra que la contribución se genera tarde y que la estructura corre pareja: el primer semestre aporta menos de lo que consume.

### Presupuesto por título

Cada título tiene su ficha de presupuesto: ingresos previstos, costos directos, contribución y peso en la estructura. Así puedes ver qué libros aportan, cuáles se sostienen por apoyo y cuáles restan. Un título con contribución negativa no es necesariamente malo si es de misión y está decidido, pero debe aparecer como tal.

**Ejemplo.** «Cuadernos del estero»: ingresos, 850 ejemplares netos a 5,40 = 4.590, más apoyo de 2.000, total 6.590. Costos: 3.000 de preparación, 2.000 de impresión, 850 × 1,20 = 1.020 de regalías y 340 de logística, total 6.360. Contribución: 230 um. Se sostiene por el apoyo.

### Costos que se repiten cada año sin mirar

La estructura tiende a crecer por acumulación. Una herramienta que se suscribió para un proyecto sigue cobrando, un servicio se renueva solo, un espacio se mantiene por costumbre. Una vez al año conviene revisar cada gasto fijo y preguntar si sigue siendo necesario, si hay una alternativa o si conviene renegociar. No es recortar por recortar: es comprobar que cada gasto tiene una función.

También conviene distinguir los gastos que construyen capacidad, como formar a una persona o mejorar los archivos de producción, de los que solo mantienen. Los primeros pueden no dar resultado este año y aun así ser decisiones sensatas. Anótalos aparte para poder defenderlos.

### El presupuesto y la tentación de cumplir la meta

Cuando el total no cuadra, la forma más fácil de arreglarlo es subir las ventas esperadas. Cuesta nada en la hoja y mucho después.

![Comparación entre ajustar el plan cuando la realidad cambia y modificar cifras para que coincidan con una meta deseada](../../../assets/diagramas/clases/37-09-3.svg)

La comparación opone dos reacciones ante el mismo número. Ajustar cambia el plan; maquillar cambia la esperanza. La diferencia se comprueba preguntando qué ocurrió en la realidad que justifique la nueva cifra. Deja de valer cuando de verdad aparece información nueva, como un pedido firmado, que justifica subirla.

Para resistir la tentación, escribe los supuestos antes del total y no toques un supuesto sin anotar la razón. Que otra persona revise los supuestos sin ver el resultado final ayuda.

### Revisión trimestral

El presupuesto se revisa cada trimestre. No se reescribe de cero: se compara, se explica y se decide.

![Ciclo trimestral: comparar previsto y real, explicar desviaciones, decidir, actualizar la proyección y volver a comparar](../../../assets/diagramas/clases/37-09-2.svg)

El ciclo muestra cuatro pasos que se repiten. Lo central es explicar antes de decidir: una desviación puede ser error de estimación, cambio de plan o azar, y cada una pide una respuesta distinta. El ciclo deja de ser suficiente ante una crisis, que exige revisar fuera de calendario.

Conviene conservar el **presupuesto original** sin tocar y crear una **proyección actualizada**. Comparar el original con la realidad enseña a estimar; comparar la proyección con la realidad ayuda a decidir lo que queda del año.

### Desviaciones

Una **desviación** es la diferencia entre lo previsto y lo ocurrido. Se expresa en dinero y, si ayuda, en porcentaje, y se interpreta según importe y causa. Fija de antemano qué desviación merece conversación, por ejemplo más del 10 % o de 500 um en una línea. Sin un umbral, todo parece igualmente urgente o nada lo parece.

**Ejemplo.** Las ventas del segundo trimestre por librería fueron 5.000 cuando se esperaban 5.000: sin desviación. La venta directa fue 1.300 frente a 1.900: −600, 32 %. Causa: se canceló una feria. Decisión: sumar dos presentaciones y bajar el supuesto del tercer trimestre.

### Si una novedad vende menos

El presupuesto es la herramienta para recalcular. Si la novedad de abril vende 400 en lugar de 700, con 5,40 de neto y descontando regalías y logística, se pierden 300 × 3,80 = 1.140 um de contribución. ¿Cuánto queda para la siguiente? Con la reserva de 3.000, el colchón se reduce a 1.860. Decidir si bajar la tirada siguiente, posponer o buscar apoyo es la discusión que el presupuesto permite a tiempo.

### Presupuesto de una casa nueva o sin historial

Sin años anteriores, casi todo es supuesto. Usa cotizaciones reales para costos, escenarios amplios para ventas y una reserva mayor. Marca cada cifra con su grado de certeza. El primer año sirve sobre todo para aprender; el presupuesto del segundo debe apoyarse en lo que ocurrió.

### Escribir un supuesto que se pueda comprobar

Un supuesto útil nombra la cantidad, su origen y cómo se sabrá si fue cierto. «Se venderán bien los libros» no es un supuesto; «el ensayo venderá 850 ejemplares en doce meses, 650 por librerías y 200 directos, según las ventas del título comparable de la casa» sí lo es. Al cabo de tres meses puedes contar cuántos van y preguntar si el ritmo permite llegar.

Conviene anotar para cada uno un grado de confianza y lo que ocurre si falla. Algunos pesan mucho y otros casi nada. El precio de imprenta de una cotización vigente es bastante firme; la fecha en que un cliente institucional apruebe un presupuesto lo es mucho menos, aunque se repita cada año. Ordena los supuestos por efecto y revisa con más frecuencia los primeros.

No escondas supuestos dentro de las fórmulas. Si una celda multiplica por 0,8 sin decir que es el porcentaje vendido, nadie sabrá cambiarlo y el presupuesto dejará de ser discutible.

### Ingresos que dependen de otros

Algunos ingresos dependen de decisiones ajenas. Un encargo depende del presupuesto de la institución y de sus autoridades. Un fondo depende de la evaluación de una comisión. Una venta de derechos depende de que otra editorial quiera el libro. No son menos reales, pero su calendario y probabilidad son distintos.

Para estos casos, muestra dos cifras: con el ingreso y sin él. Si el resultado cambia de signo, escribe qué harás si no llega y en qué fecha límite lo sabrás. En Arrayán, la respuesta del fondo llega a fines de marzo; antes de esa fecha no se firma la traducción. Un presupuesto honesto marca estas puertas y no deja que un gasto dependiente avance sin ellas.

### Costos variables y el volumen

Las regalías y la logística cambian con las ventas. Si presupuestas 6.000 um de regalías con 850 ejemplares del ensayo y 700 de otros títulos, y las ventas bajan, las regalías bajan también, pero no los fijos de título. Por eso una caída de ventas no reduce los costos en la misma proporción: la contribución cae más rápido que los ingresos.

Calcula el presupuesto en tres volúmenes. Con el 80 % de las ventas por librería, Arrayán pierde 6.000 um de ingresos, ahorra quizá 700 en regalías y logística y ve su resultado caer unos 5.300 um: de 400 a −4.900. Esa cuenta dice cuánto margen real hay. La reserva de 3.000 no cubre una caída de ese tamaño, y por eso la casa necesita otras medidas, como posponer una novedad o aumentar encargos.

### Estructura: los costos que nadie presupuesta

Algunas partidas faltan en los presupuestos de primera vez. La renovación de equipos cada cierto número de años. Las licencias de programas. El seguro. La asesoría contable y legal. La formación. Las vacaciones y los reemplazos. Los impuestos y contribuciones sobre las remuneraciones. Las ferias cuya inscripción se paga con meses de antelación.

Una técnica sencilla es revisar los extractos del año anterior y buscar todo lo que se pagó una sola vez y volverá. Otra es preguntar a quien lleva la contabilidad qué pagos no se ven en la operación diaria. Lo que aparezca en la revisión y no estaba, anótalo con su monto y mes.

### El presupuesto como acuerdo de equipo

Si solo una persona conoce las cifras, el presupuesto se convierte en una autorización para decir que no sin explicar. Cuando el equipo participa, entiende por qué hay seis libros y no nueve, qué decisiones dependen de un fondo y qué pasa con la reserva. Eso no significa que todo se vote; significa que las restricciones son visibles.

Acuerda también quién puede autorizar qué. Por ejemplo, un cambio de imprenta dentro del monto previsto lo decide producción; un gasto que excede la línea en más de un umbral requiere a la dirección; el uso de la reserva, una razón escrita. Esos límites pequeños evitan la sorpresa de diciembre.

### Cómo presentar el presupuesto a un financista

Quien pone dinero quiere entender cuatro cosas: qué se hará, cuánto cuesta, de dónde viene el dinero y qué riesgos hay. Presenta una página con el resumen, la tabla y los supuestos principales, y detalle aparte. No ocultes la dependencia de ingresos sin firma: dila y explica el plan de respaldo. Un financista que descubre un riesgo que no se le contó confía menos que uno que lo ve escrito.

No uses cifras que no puedas defender. Si te piden que las proyecciones «se vean mejor», muestra el escenario optimista rotulado como tal, al lado del probable y del prudente, y no reemplaces uno por otro.

### El cierre del año

Al terminar el año, compara el presupuesto original con lo que ocurrió, línea por línea, y escribe tres cosas que aprendiste. Las cifras de ese cierre serán la base del año siguiente: horas reales por libro, tasa real de devoluciones, costo real de impresión por tirada, proporción de ingresos que efectivamente llegó de lo probable. Con dos o tres años de registros, tus supuestos dejan de ser conjeturas generales y pasan a ser datos propios.

No uses el cierre para buscar culpables. Si una persona teme explicar una desviación, la ocultará, y la siguiente estimación será peor. Pide la causa con curiosidad y decide qué cambiar.

### Presupuesto por proyecto y presupuesto de caja juntos

Coloca en la misma hoja, en pestañas separadas, el presupuesto por título y la proyección de caja. Enlaza las fórmulas para que un cambio de fecha de publicación mueva la preparación, la imprenta y los cobros. Cuando las dos están desconectadas, alguien actualiza una y olvida la otra, y el presupuesto dice que hay resultado mientras la caja no tiene fondos en septiembre.

### Presupuesto y decisiones durante el año

El presupuesto no termina cuando se aprueba. Cada propuesta nueva se compara con él. Llega una invitación a una feria en otra región: ¿está prevista?, ¿cuánto cuesta en total, incluidos transporte, estadía y ejemplares?, ¿qué ventas la justificarían?, ¿de qué línea sale si no estaba? Responder esas preguntas en la hoja evita que la suma de pequeñas aprobaciones gaste la reserva sin que nadie lo decidiera.

Una regla útil es que toda decisión no presupuestada tenga una contrapartida: algo que se deja de hacer, un ingreso adicional que se puede documentar o un uso autorizado de la reserva con su razón. No significa que la casa no pueda cambiar de idea. Significa que el cambio se ve.

### El costo del dinero

Si la casa financia parte del año con un préstamo o una línea de crédito, los intereses y comisiones son un gasto que debe figurar. En la hoja de Arrayán, con la línea supuesta de la clase de flujo de caja, los 400 um de intereses y comisiones por año reducirían el resultado previsto de 400 a cero. No es un detalle: muestra que el financiamiento del valle de septiembre consume todo el margen.

Esa cuenta orienta decisiones. Puede convenir pedir cuotas a la imprenta, adelantar un cobro o posponer un título si cuesta menos que el interés. También puede convenir aceptar el interés si el proyecto lo paga con holgura. La comparación solo es posible si el costo aparece en el presupuesto y no escondido en la cuenta bancaria.

### Lo que no cabe en una línea

Algunas cosas importantes no tienen precio fácil. La relación con una librería que acepta presentar a una autora, el aprendizaje de un corrector nuevo, el tiempo de Inés para leer manuscritos sin urgencia. No las inventes como ingresos, pero tampoco las borres. Si el presupuesto elimina por completo el tiempo de lectura porque no factura, la casa deja de tener materia para los años siguientes.

Puedes anotarlas como compromisos no monetarios, con horas. Así, cuando alguien proponga sumar un encargo, se verá que no solo entra dinero: también salen las horas que se habían reservado para otra cosa.

### Cómo explicar el resultado sin asustar ni tranquilizar de más

Un resultado previsto de 400 um sobre 78.000 es un margen de medio punto porcentual. Dicho así puede parecer alarmante; dicho como «cerramos en positivo» suena tranquilo. Ninguna de las dos frases basta. Di ambas cosas: el plan cierra en positivo con los supuestos actuales, y depende de fondos y un encargo sin firmar, de modo que una sola falla lo lleva a pérdida. Añade la medida que tienes preparada y la fecha en que sabrás si la necesitas.

Esa franqueza cuesta un poco la primera vez y ahorra mucho después. Las personas que toman decisiones contigo pueden aportar ideas si ven la fragilidad; no pueden ayudar si se enteran en noviembre.

### Señales de que el presupuesto no sirve

Un presupuesto que nadie consulta, que se actualiza una vez al año, que siempre se cumple exactamente o que nunca se cumple merece atención. El que se cumple exacto puede estar ajustado a posteriori. El que nunca se cumple tiene supuestos mal fundados. El que nadie abre quizá es demasiado complejo: simplifica hasta que las personas que toman decisiones puedan leerlo en cinco minutos.

### El presupuesto de un título de misión

Cuando un título no cubre sus costos, el presupuesto debe decirlo con su propia línea y no diluirlo en el total. Escribe cuánto se espera perder, qué lo compensa y quién lo aprobó. Si el ensayo sobre tejedoras exige 3.000 um de apoyo que aún no está, el presupuesto debe mostrar dos versiones, con fondo y sin fondo, y la regla para seguir adelante.

Esa transparencia protege al proyecto. Cuando los números se ajustan, lo primero que se cancela suele ser lo que no tiene voz en la hoja. Un título de misión escrito, con su costo y su justificación, se puede defender con argumentos; uno escondido se sacrifica sin discusión o, peor, sigue gastando sin que nadie sepa cuánto.

### Ajustar por cambios de precios

Durante el año pueden subir el papel, la energía, los honorarios o el tipo de cambio. El presupuesto original no se corrige retroactivamente, pero la proyección actualizada sí. Cuando una cotización vence, pide otra y anota la diferencia en la línea correspondiente. Si el aumento es general, evalúa si requiere cambiar precio de venta, tirada o calendario, y con qué efecto en las ventas.

Para presupuestar el año siguiente, usa como base los costos reales más recientes y un margen de variación explícito, no una cifra inventada de inflación. Las estadísticas oficiales de precios de tu país pueden orientar, con fecha.

### Cuánto detalle hace falta

El detalle adecuado depende del tamaño de la casa y de las decisiones que se toman. Para un equipo de dos personas, una línea por título y una docena de gastos de estructura suelen bastar; desglosar el papel por gramaje o las reuniones por hora produce una hoja que nadie mantiene. Para un proyecto con un fondo, en cambio, el financista puede exigir un desglose por partida, y conviene construirlo desde el inicio para no rehacerlo al rendir cuentas.

Una prueba práctica: cada línea debe poder cambiar una decisión. Si una cifra nunca haría que hicieras algo distinto, agrúpala con otras. Si una línea agrupada esconde un riesgo, como «otros gastos» de 6.000 um, ábrela.

### Presupuestar la promoción

La promoción suele ser la línea que se improvisa. Se decide cuando el libro ya está en imprenta, y entonces cualquier gasto parece urgente. Presupuéstala por título desde la ficha: presentaciones, envíos a prensa, materiales, inscripción en ferias y el tiempo de quien coordina. Decide también qué se hará si el libro no responde en las primeras semanas, para no gastar más solo porque cuesta aceptar el resultado. Una promoción pequeña y prevista vale más que una grande decidida en el último momento, porque se puede medir contra lo que se esperaba de ella.

Un buen cierre de esta práctica es escribir las tres decisiones que el presupuesto obliga a tomar antes de una fecha concreta. En el caso de Arrayán serían la traducción según el fondo, la sexta novedad según los encargos y el uso de la reserva si la imprenta sube sus precios. Cada una con quién decide y qué dato espera.

## Ejemplo guiado

### Caso 1: el presupuesto de Arrayán

El caso es ficticio. Inés y Tomás construyen la hoja.

**Paso 1, plan.** Seis novedades, tres encargos, ventas de fondo.

**Paso 2, ingresos.** Cinco líneas, total 78.000, con etiqueta seguro, probable o posible. Resultado: 40.000 seguros o con historial, 29.000 probables, 9.000 posibles (los fondos).

**Paso 3, costos directos.** 50.600.

**Paso 4, estructura.** 24.000.

**Paso 5, reserva.** 3.000.

| Línea | um |
| --- | --- |
| Ingresos | 78.000 |
| Preparación de títulos | −18.000 |
| Impresión | −12.000 |
| Regalías | −6.000 |
| Logística | −3.600 |
| Encargos | −11.000 |
| Estructura | −24.000 |
| Reserva | −3.000 |
| Resultado previsto | 400 |

**Paso 6, comprobar.** Sin los fondos, el resultado sería −8.600. Sin un encargo de 12.000 con 5.000 de costos, −6.600. Inés anota dos decisiones condicionadas: la traducción solo se produce con fondo adjudicado, y la sexta novedad se confirma en mayo.

**Antes y después.** Antes: «queremos publicar ocho libros». Después: «con seis y los supuestos actuales, el resultado es de 400 um, y depende de fondos y un encargo sin firmar».

### Caso 2: la revisión de junio

Al 30 de junio, los ingresos reales son 22.900 contra 29.700 previstos para el semestre. La tabla muestra que la mayor diferencia es un encargo que se firmó tarde: 5.600 que pasan a agosto. No es pérdida, es calendario. Pero las librerías vendieron 1.200 menos y la imprenta costó 400 más. Tomás separa las tres causas. El encargo se mueve en la proyección; para las librerías, baja en un 10 % el supuesto del segundo semestre, que era de 16.000, es decir, 1.600 menos; el sobrecosto de imprenta se carga a la reserva, que ya estaba descontada del resultado. Con esos cambios, el resultado previsto pasa de 400 a −2.400 um. Inés decide posponer una novedad de octubre a febrero, lo que ahorra 5.000 este año, a costa de ingresos posteriores. La razón queda escrita.

### Caso 3: el fondo no llega

A fines de marzo, la comisión no adjudica el fondo de traducción, que en la hoja representaba 4.500 de los 9.000 previstos. Inés no corrige la cifra con otra esperanza. Abre la regla escrita: sin fondo, no hay traducción. Quita sus costos de preparación e impresión, 5.000 um, y sus ingresos previstos de librería, unos 3.200 um, sus regalías y logística, unas 700.

El efecto neto, respecto del presupuesto, es: se pierden 4.500 del fondo y 3.200 de ventas, se ahorran 5.700 en costos. El resultado previsto pasa de 400 a −1.600. Inés decide posponer un gasto de estructura no urgente, de 800, y sumar un encargo pequeño en conversación, que anota como probable sin contarlo como seguro. La cifra que presenta es −1.600, con las dos medidas y sus fechas. Así, en junio, cuando se pregunte por el encargo, nadie creerá que ya estaba en el presupuesto.

## Práctica

### Taller: presupuesto anual con revisión

**Materiales.** Tus hojas de plan, costos, reparto y caja; una hoja de cálculo.

**Tiempo.** Unos 150 minutos.

1. **Plan (15 min).** Lista títulos y encargos con fechas.
2. **Ingresos (30 min).** Por fuente, título y mes, con etiqueta de certeza y supuesto.
3. **Costos directos (30 min).** Preparación, impresión, logística, regalías y encargos.
4. **Estructura y reserva (15 min).** Detalle y justificación.
5. **Comprobación (20 min).** Resultado, sensibilidad a la pérdida de una fuente.
6. **Revisión simulada (40 min).** Inventa resultados del segundo trimestre, calcula desviaciones y decide.

**Entregables.** `presupuesto.csv`, `presupuesto-supuestos.md` y `revision-t2.md`.

### Comprobación cruzada

Verifica que los ingresos y costos del presupuesto coinciden con los de las fichas de cada título y que la suma mensual iguala la anual. Las discrepancias indican una cifra escrita a mano.

Antes de entregar, pide a una persona que no haya construido la hoja que la recorra contigo. Que te pregunte de dónde sale una cifra cualquiera, al azar. Si tienes que buscar la respuesta en tu memoria y no en el archivo de supuestos, ese archivo está incompleto. Que cambie una fecha de publicación y observe cuántas líneas se mueven: si no se mueve ninguna, la hoja no está conectada al plan. Esa prueba toma poco tiempo y muestra los huecos que más tarde costarían dinero.

Revisa también que ninguna cifra del presupuesto aparezca solo en la memoria de alguien. Si un monto viene de una conversación, anota con quién, cuándo y qué condiciones se mencionaron, y pide confirmación escrita antes de que de él dependa un gasto. Ese hábito cuesta poco y convierte los acuerdos en algo que se puede comprobar.

## Ejercicios

### 1. Contribución

Ingresos 50.000, directos 32.000, estructura 15.000. ¿Resultado antes de reserva?

**Criterio:** dos pasos. **Solución comentada:** contribución 18.000; resultado 3.000.

### 2. Reserva

Con el resultado anterior, propone reserva de 2.000 y justifícala.

**Criterio:** nombra riesgos. **Pista:** imprenta, devoluciones o atraso de un cliente.

### 3. Seguro, probable, posible

Clasifica: contrato firmado; ventas de un título según historial; fondo postulado.

**Criterio:** razón. **Solución comentada:** seguro, probable, posible.

### 4. Desviación

Previsto 8.000, real 6.500. Calcula y escribe tres causas posibles.

**Criterio:** porcentaje y causas distinguibles. **Solución comentada:** −1.500, 19 %. Volumen, precio o calendario.

### 5. Decidir sin maquillar

Falta 2.000 para cuadrar. Propón tres opciones sin subir ventas.

**Criterio:** cada una con efecto. **Pista:** posponer, reducir tirada, buscar coedición.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Ventas que cuadran el total | Presupuesto desde la meta | Sumar desde los títulos |
| Ingresos posibles contados como seguros | No se etiqueta certeza | Separar y ver el efecto |
| Sin reserva | Optimismo | Apartar y justificar |
| Reserva usada para todo | Sin reglas | Autorización y registro |
| No se revisa | Se hace una vez | Calendario trimestral |
| Solo se ve el año | No se distribuye | Desglosar por mes |

El error más costoso es el primero, porque parece productivo: la hoja queda verde. Lo que queda es un plan que solo funciona en un mundo que no existe.

## Autoevaluación

**1. ¿Qué diferencia hay entre presupuesto y caja?**

<details><summary>Respuesta</summary>

El presupuesto estima ingresos y costos por periodo; la caja, cuándo se cobran y pagan. Pueden discrepar legítimamente.

</details>

**2. ¿Por qué de abajo hacia arriba?**

<details><summary>Respuesta</summary>

Porque cada cifra tiene un proyecto y un supuesto que se puede discutir y comparar.

</details>

**3. ¿Qué es la contribución total?**

<details><summary>Respuesta</summary>

Ingresos menos costos directos; debe cubrir estructura y reserva.

</details>

**4. ¿Cuándo se usa la reserva?**

<details><summary>Respuesta</summary>

Ante imprevistos identificados como tales, con autorización y registro.

</details>

**5. ¿Por qué conservar el presupuesto original?**

<details><summary>Respuesta</summary>

Para medir la calidad de las estimaciones sin que la proyección actualizada borre el error.

</details>

**6. ¿Qué harías si la contribución es menor que la estructura?**

<details><summary>Respuesta</summary>

Cambiar el plan: menos o distintos títulos, más encargos o fondos, menos estructura, con razones.

</details>

**7. ¿Qué es maquillar una cifra?**

<details><summary>Respuesta</summary>

Modificarla para alcanzar una meta sin información nueva que lo justifique.

</details>

**8. ¿Qué causas puede tener una desviación?**

<details><summary>Respuesta</summary>

Estimación equivocada, cambio de plan, calendario o azar; cada una exige respuesta distinta.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Presupuesto | budget | Plan expresado en cifras para un periodo. |
| Costo directo | direct cost | Gasto que existe por un proyecto concreto. |
| Estructura | overhead | Gasto general que no depende de un proyecto. |
| Contribución | contribution | Ingresos menos costos directos. |
| Reserva de contingencia | contingency reserve | Cantidad apartada para imprevistos. |
| Desviación | variance | Diferencia entre lo previsto y lo real. |
| Proyección actualizada | reforecast | Estimación revisada del resto del periodo. |
| Ingreso probable | likely income | Ingreso con historial o propuesta, sin firma. |

## Evidencia y criterio de aceptación

El artefacto es `presupuesto.csv` con `presupuesto-supuestos.md`: presupuesto anual por título y por mes, con supuestos escritos y reserva.

Lista de verificación:

- Ingresos con etiqueta de certeza y supuesto.
- Costos directos por título y encargo.
- Estructura detallada y reserva justificada.
- Distribución mensual coherente.
- Revisión trimestral simulada con desviaciones.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Origen | Totales sin desglose | Por título | Con certeza y fuente |
| Coherencia | No cuadra con fichas | Cuadra | Conectado a la caja |
| Revisión | Ninguna | Compara | Explica y decide |

## Límites

El presupuesto de gestión no reemplaza la contabilidad ni los estados financieros. No calcula impuestos; las obligaciones se ven en la clase siguiente de obligaciones legales, y dependen de la jurisdicción. No es asesoría financiera ni contable.

Las cifras son inventadas; no indican nivel de ingresos ni costos de ningún mercado. Las prácticas sobre ejercicio fiscal, moneda e inflación cambian y deben considerarse localmente.

Sobre ética: no uses presupuestos maquillados para obtener apoyo o crédito, porque puede ser engañoso y tener consecuencias legales. Sobre personas: la remuneración no pagada es un costo real aunque no salga de la caja. Sobre inteligencia artificial: puede ayudar a estructurar la hoja, pero no confíes en sus sumas sin comprobarlas y declara su uso.

### ¿Y si mi casa no tiene historial?

Trabaja con cotizaciones, escenarios amplios y una reserva mayor, y revisa mensualmente el primer año.

### ¿Cuánta reserva es suficiente?

La que cubra los riesgos que identificaste, con una razón. Si no puedes explicar la cifra, revisa la lista de riesgos.

Vuelve a mirar el presupuesto cuando termines la clase siguiente. El inventario que tienes en bodega no aparece como gasto en el año en que lo vendes, pero ocupó dinero cuando se imprimió. Si tu hoja de presupuesto trata toda la impresión como gasto del año, anota que es una simplificación de gestión y que la contabilidad puede registrarla de otra forma. La distinción explica por qué el resultado contable y el presupuestado pueden no coincidir sin que nadie haya cometido un error.

## Fuentes

- Charles T. Horngren, Srikant M. Datar y Madhav V. Rajan, *Contabilidad de costos*, Pearson. Qué respalda: la elaboración de presupuestos y el análisis de desviaciones (sugerida, no consultada en esta versión).
- Richard A. Brealey, Stewart C. Myers y Franklin Allen, *Principios de finanzas corporativas*, McGraw-Hill. Qué respalda: la planificación financiera y la liquidez (sugerida, no consultada en esta versión).
- Albert N. Greco, Clara E. Rodríguez y Robert M. Wharton, *The Culture and Commerce of Publishing in the 21st Century*, Stanford University Press. Qué respalda: la planificación económica de una editorial (sugerida, no consultada en esta versión).
- IFRS Foundation, NIC 7 Estado de flujos de efectivo, https://www.ifrs.org/issued-standards/list-of-standards/ias-7-statement-of-cash-flows/. Qué respalda: la distinción entre flujos de efectivo y transacciones que no mueven efectivo, útil para no confundir presupuesto y caja (oficial, consultada el 2026-12-26).

## Conexiones y siguiente paso

El presupuesto reúne Plan editorial y de catálogo, Costos de producción de un libro, Precio de venta y márgenes, Punto de equilibrio y tirada y Flujo de caja editorial. Sus indicadores se estudian en Indicadores clave de una editorial (KPI) y los riesgos que justifican la reserva, en Riesgo editorial y reputación.

El siguiente paso es Gestión de inventario y devoluciones, donde verás qué pasa con los ejemplares que no se venden y cómo afectan el presupuesto.

---

<div align="center">

**[← Clase 37.08](../../37/08/README.md) · [📘 Bloque 37](../../../partes/37-la-editorial-como-empresa.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 37.10 →](../../37/10/README.md)**

[⏮ Bloque 36](../../../partes/36-propiedad-intelectual-y-derechos.md) · [Bloque 38 ⏭](../../../partes/38-direccion-y-gerencia-editorial.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
