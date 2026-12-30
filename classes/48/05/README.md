<div align="center">

# 📗 Clase 48.05 — Edición técnica: manuales y documentación

**Bloque 48 · Edición educativa, técnica y especializada · clase 5 de 17**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 48.04](../../48/04/README.md) · [📘 Bloque 48](../../../partes/48-edicion-educativa-tecnica-y-especializada.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 48.06 →](../../48/06/README.md)**

[⏮ Bloque 47](../../../partes/47-escena-pantalla-y-produccion-de-obras.md) · [Bloque 49 ⏭](../../../partes/49-etica-sostenibilidad-y-responsabilidad-editorial.md)

</div>

---

**Roles que más usan esta parte:** [Mediador/a lector y bibliotecario/a escolar](../../../roles/mediador-lector-bibliotecario-escolar.md) · [Docente y tallerista de escritura](../../../roles/docente-tallerista-escritura.md)

## Antes de empezar

En Edición para lectura inicial y alfabetización aprendiste a quitar obstáculos cuando leer cuesta. Aquí quien lee sabe leer perfectamente, pero tiene las manos ocupadas, una máquina delante y poca paciencia. No busca disfrutar ni estudiar el tema: quiere hacer algo sin equivocarse. De Corrección y edición profesional traes la hoja de estilo, la consistencia terminológica y el cotejo; los vas a usar con más rigor que nunca.

El caso conductor es inventado. Una empresa pequeña fabrica purificadores de aire para oficinas y encarga a la editora técnica Tamara Robledo el manual de usuario. El ingeniero entrega cuatro páginas donde se lee: «Proceder a la sustitución del elemento filtrante, asegurándose previamente de la desconexión del equipo, lo cual es importante por seguridad, retirando la tapa posterior y colocando el nuevo respetando la orientación». Todo es verdad. Ramiro, que hace de persona usuaria, abrió la tapa antes de desenchufar.

Vas a producir un archivo llamado `procedimiento-probado.md`: un procedimiento de ocho pasos, con advertencias, figuras descritas, glosario y el registro de una prueba con alguien que no participó en redactarlo.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Describir a quien usa un manual y la tarea que debe completar, con sus condiciones y riesgos.
2. Distinguir tipos de información técnica: procedimiento, concepto, referencia y resolución de problemas.
3. Redactar pasos numerados con una acción cada uno y resultado observable.
4. Colocar advertencias donde pueden evitar el daño y diferenciar sus niveles de gravedad.
5. Mantener una terminología única y verificable en texto y figuras.
6. Probar un procedimiento con una persona usuaria sin ayudarla y registrar fallos.
7. Planificar versiones, revisión técnica y traducción del manual.

## Por qué importa

Cuando un manual falla, el resultado no es una mala reseña: es una pieza rota, una tarea repetida, una llamada al soporte o una lesión. Y quien paga el error casi nunca es quien lo escribió. Además, un manual malo suele ser invisible para el equipo que lo hizo, porque conoce el equipo, sabe de qué tapa se habla y rellena los huecos sin darse cuenta.

Algunos productos están sujetos a requisitos sobre las instrucciones que los acompañan. Cuáles son, en qué idioma y con qué contenido dependen del tipo de producto y del país. La edición no decide esas obligaciones; las consulta con quien corresponda y no las inventa.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Análisis de usuario | Define quién, dónde y con qué | Determina nivel de detalle y vocabulario |
| Estructura por tareas | Organiza según lo que se quiere lograr | Quien busca encuentra sin leer todo |
| Paso | Una acción con resultado visible | Permite seguir y saber si se acertó |
| Advertencia | Aviso antes del riesgo | Llega a tiempo para evitarlo |
| Prueba de uso | Persona ajena sigue el texto | Revela huecos que el equipo no ve |

## La idea, paso a paso

### Qué es la edición técnica

La **edición técnica** prepara textos cuyo valor depende de su exactitud y de que alguien pueda actuar con ellos: manuales de usuario y de servicio, instrucciones de montaje, procedimientos internos, guías de instalación. Editarlos no es solo corregir la lengua. Es verificar que lo que dice el texto coincide con el objeto, que el orden de los pasos es el orden real, que las figuras muestran la versión actual y que nada esencial se da por sabido.

No es necesario que quien edita domine la ingeniería del producto. Es necesario que sepa preguntar, seguir el texto con el objeto en la mano y señalar lo que no se puede verificar. La exactitud técnica la confirman especialistas; la utilidad la confirma quien usa.

### Quién usa y para qué

Antes del primer paso, escribe el retrato. ¿Es la persona instaladora o quien usa la oficina? ¿Sabe qué es un filtro? ¿Lee de pie, con poca luz, con guantes? ¿Qué herramientas tiene? ¿Ha hecho esto antes? ¿Qué idioma lee mejor? Para Tamara, quien cambia el filtro es una persona de administración, sin formación técnica, que lo hace pocas veces al año. Eso lo decide casi todo: habrá que nombrar las piezas, mostrarlas y explicar cómo reconocer que el cambio terminó.

El mismo producto puede necesitar dos documentos: uno para quien lo usa y otro para quien lo repara. Mezclarlos expone a la persona usuaria a instrucciones que no debe seguir y obliga al técnico a filtrar información elemental.

### La tarea como unidad de organización

Un manual organizado como el producto (capítulo «la tapa», capítulo «el filtro», capítulo «el panel») obliga a quien lee a traducir su necesidad. Un manual organizado por tareas (encender, limpiar, cambiar el filtro, resolver un aviso) responde a la pregunta con la que la persona llega. La norma ISO/IEC/IEEE 26514 trata el diseño de información para usuarios de software y parte precisamente de averiguar qué necesita quien usa; sirve como referencia de enfoque incluso fuera del software, con las adaptaciones necesarias.

Cada tarea se nombra con un verbo: «Cambiar el filtro», no «Filtro». El índice de tareas es el mapa principal; un índice alfabético de términos ayuda a quien conoce el nombre de la pieza.

### Cuatro clases de información

No todo en un manual es procedimiento. Un **procedimiento** dice cómo hacer algo. Un **concepto** explica cómo funciona o por qué. Una **referencia** reúne datos para consultar, como especificaciones o códigos de aviso. La **resolución de problemas** parte de un síntoma y guía a una causa y una acción.

Mezclarlos es un error frecuente. El párrafo del ingeniero intercala un concepto («lo cual es importante por seguridad») en medio de una orden. Separa: la explicación, breve y aparte; la acción, en su paso. Así quien ya sabe por qué no tropieza, y quien quiere saber encuentra la razón.

### Narrar o instruir

![Comparación entre una redacción narrativa que describe el funcionamiento y una redacción instructiva que dice qué hacer en cada paso](../../../assets/diagramas/clases/48-05-3.svg)

La figura opone dos modos de redacción que muchas veces se confunden. Lo que se ve es que narrar describe y instruir ordena. La conclusión: para las tareas, el texto instructivo deja ver dónde empieza y termina cada acción y permite retomar tras una interrupción. La comparación deja de valer cuando la tarea exige comprender para decidir, como diagnosticar una avería con varias causas: ahí hacen falta conceptos además de órdenes.

### Cómo se redacta un paso

Un paso tiene una acción principal, expresada con un verbo en imperativo o en infinitivo, pero siempre el mismo modo en todo el manual. Dice sobre qué se actúa con el nombre exacto de la pieza, dónde está y, si hace falta, cómo. Y declara el resultado esperado cuando permite saber si se hizo bien.

Malo: «Abrir y sacar, teniendo cuidado». Mejor: «Presione las dos pestañas laterales y tire de la tapa posterior hacia usted. La tapa se separa unos centímetros por abajo».

Si un paso lleva «y además», probablemente son dos. Si lleva «según el caso», hace falta una bifurcación explícita: «Si su modelo tiene dos filtros, repita los pasos 4 a 6». No obligues a adivinar.

### El orden importa más que la elegancia

El orden del texto debe ser el orden de la acción. «Antes de abrir la tapa, desenchufe el equipo» obliga a quien lee a reordenar; quien ejecuta mientras lee habrá abierto la tapa. Pon la acción previa antes: «1. Desenchufe el equipo. 2. Abra la tapa». Las condiciones van al principio de la frase: «Si la luz roja parpadea, apague el equipo», y no al final, donde llegan tarde.

### Anatomía del procedimiento

![Cinco capas de un procedimiento: propósito, condiciones previas, advertencias, pasos y comprobación final](../../../assets/diagramas/clases/48-05-2.svg)

La figura ordena lo que un procedimiento completo suele necesitar. Lo que se ve es que los pasos son solo una parte y que antes hay requisitos y riesgos, y después una comprobación. La conclusión para Tamara es que al texto le falta saber qué filtro hace falta y cómo confirmar que quedó bien puesto. La figura no obliga a encabezar cada capa en un procedimiento trivial; encender un equipo puede resolverse en dos líneas sin ninguna de ellas.

El «antes de empezar» evita que alguien descubra a mitad del proceso que necesita un destornillador o el repuesto. Indica el modelo exacto, porque dos equipos parecidos pueden usar filtros distintos.

### Advertencias: lugar, nivel y forma

Una advertencia sirve solo si llega antes de la acción peligrosa. Si afecta a todo el procedimiento, va al principio; si afecta a un paso, va justo antes de ese paso, no detrás ni al final. Debe decir qué peligro, qué consecuencia y qué hacer: «Riesgo de descarga eléctrica. Desenchufe el equipo antes de abrir la tapa».

Distingue gravedad con palabras constantes y con forma, no solo con color. Existen normas que definen palabras de señal y pictogramas para ciertos ámbitos, como las series ANSI Z535 en Estados Unidos o ISO 3864 sobre señales de seguridad; cuál aplica depende del producto y del mercado, y debe confirmarse con especialistas. No mezcles advertencias de daño personal con consejos para alargar la vida del filtro: si todo es «atención», nada lo es.

El contraejemplo típico es la página inicial con veinte advertencias genéricas. Se copia de un producto a otro, nadie la lee y la única que importaba se pierde.

### Terminología: un nombre por cosa

Si el texto dice «tapa posterior», «cubierta trasera» y «panel de acceso» para la misma pieza, quien lee buscará tres piezas. Fija un **glosario de producto** con el término preferido, las variantes prohibidas y, si aplica, la traducción. Usa la función de búsqueda para cazar variantes, como aprendiste con la consistencia. Las etiquetas de la pantalla o del equipo se citan exactamente como aparecen, incluida la mayúscula: si el botón dice «Modo», no escribas «botón de modos».

Coordina el glosario con diseño y soporte: si atención al cliente llama «cartucho» al filtro, alguien tiene que ceder.

### Lenguaje controlado y claro

En sectores con requisitos estrictos se usan lenguajes controlados, como el inglés técnico simplificado definido en la especificación ASD-STE100 para documentación aeronáutica, que restringe vocabulario y estructuras. No es obligatorio para un purificador, pero enseña una idea útil: una palabra, un sentido; frases cortas; voz activa. La norma ISO 24495-1 sobre lenguaje claro propone principios para que quien lee encuentre, entienda y use la información; consulta la versión vigente antes de citar su contenido en detalle.

El lenguaje claro no es lenguaje infantil. «Desconecte el cable de alimentación» es claro; «proceder a la desconexión del suministro» no lo es.

### Figuras que ayudan a hacer

Una figura técnica muestra lo que el texto no puede: dónde está la pestaña, en qué dirección entra el filtro. Para que sirva, usa la versión actual del producto, rotula las piezas con los mismos nombres del glosario, numera igual que los pasos y muestra el punto de vista de quien actúa, no el del fabricante. Una flecha que indica el movimiento vale más que una frase sobre la orientación.

No confíes la información solo al dibujo ni solo al color. Quien usa lector de pantalla necesita el texto completo; quien imprime en gris necesita que las flechas se distingan. Las fotografías envejecen con cambios de diseño; a veces un dibujo de línea es más fácil de mantener.

### Encontrar lo que se necesita

Nadie lee un manual de principio a fin para resolver un problema. Títulos de tarea con verbo, índice de tareas al inicio, referencias cruzadas precisas y una tabla de resolución de problemas permiten llegar rápido. La tabla se organiza por síntoma observable («la luz roja sigue encendida después de cambiar el filtro»), no por causa interna que la persona no conoce.

Toda página debería decir a qué modelo y versión corresponde. Quien encuentra una hoja suelta en un cajón necesita saber si es la suya.

### Verificar contra el objeto

El texto se comprueba con el equipo delante, paso por paso, haciendo exactamente lo escrito. Si hay que hacer algo que no está escrito, falta un paso. Si se hace algo distinto de lo escrito, el paso está mal. Además, una persona especialista debe revisar los datos críticos: tensiones, pares de apriete, compatibilidades, límites de uso. Registra quién revisó, qué versión y cuándo.

No pidas a la inteligencia artificial que complete un dato que no tienes. Puede producir un valor plausible y falso, y en un manual eso es lo más peligroso que puede pasar.

### Probar con una persona usuaria

![Secuencia de seis pasos: identificar quién usa, definir la tarea, observar, redactar pasos, probar con alguien ajeno y corregir](../../../assets/diagramas/clases/48-05-1.svg)

La secuencia muestra que la prueba no es un trámite final, sino parte del diseño. Lo que sostiene es que la observación de una persona ajena revela supuestos que el equipo no puede ver. Deja de valer si quien observa ayuda, explica o corrige durante la prueba: entonces se evalúa a la ayuda, no al texto. Tampoco una sola persona permite afirmar que el manual es seguro; para productos con riesgos, la evaluación de usabilidad y seguridad exige métodos y profesionales específicos.

Protocolo mínimo: explica que pruebas el manual, no a la persona; pide que piense en voz alta; no contestes preguntas sobre cómo hacerlo, anótalas; si hay riesgo, detén la prueba antes de que ocurra. Registra dónde se detuvo, qué releyó, qué hizo distinto. Cada observación se clasifica: texto ambiguo, figura confusa, paso ausente, problema del producto. Esto último es importante: a veces la solución no es explicar mejor una pestaña mal diseñada, sino avisar a ingeniería.

### Versiones, cambios y traducción

Un manual cambia cuando cambia el producto. Mantén un registro de versiones con fecha, cambios y modelos afectados. Cuando una corrección afecta a la seguridad, piensa en cómo llegará a quienes ya compraron: no basta con actualizar el archivo.

Para traducción, escribe frases completas, evita ensamblar mensajes a partir de trozos, deja espacio para textos más largos y entrega el glosario a quien traduce. Las figuras con texto incrustado multiplican el trabajo; usa rótulos numerados y leyendas. Una traducción técnica también se prueba, porque un término mal elegido puede invertir una instrucción.

### Ramas y decisiones dentro de un procedimiento

No todas las tareas son una línea recta. Un equipo puede tener dos modelos, un aviso puede aparecer o no, una pieza puede venir montada. El texto debe decir dónde se bifurca, con qué criterio observable y dónde vuelve a unirse. «Si la etiqueta bajo el equipo dice B2-L, siga en el paso 6. Si dice B2-S, continúe en el paso 4» permite actuar. «Según su modelo, proceda como corresponda» no permite nada.

Cuando las ramas son muchas, una tabla de decisión es más clara que un párrafo lleno de condiciones. Y cuando dos variantes comparten casi todo, evalúa si es mejor un procedimiento con bifurcaciones o dos procedimientos completos. El primero ahorra páginas y aumenta el riesgo de saltarse una rama; el segundo duplica mantenimiento. Decide según las consecuencias de equivocarse de rama: si son graves, separa.

### Cantidades, unidades y tolerancias

Un número sin unidad es un error esperando. Escribe la magnitud y la unidad juntas, con el mismo formato en todo el documento, y respeta el sistema de unidades del público. Si conviene dar equivalencias, indica cuál es la referencia oficial y cuál es la conversión, y revisa la conversión de forma independiente. No redondees un valor técnico para que se lea mejor sin que especialistas confirmen que el redondeo es seguro.

Cuando un valor admite margen, dilo: «entre 5 y 7 milímetros» es distinto de «unos 6 milímetros». La palabra «aproximadamente» en un paso crítico traslada a la persona una decisión que quizá no puede tomar.

### Notas, consejos y excepciones

Además de pasos y advertencias, los manuales acumulan notas. Una nota aclara o informa algo útil que no es un peligro ni una acción obligatoria, como que la luz tarda unos segundos en cambiar. Si una nota contiene una orden, deja de ser nota y pasa a ser paso. Si contiene un riesgo, es advertencia. Revisa cada una con esa pregunta, porque lo que se escribe como «nota» se lee como prescindible.

Las excepciones merecen el mismo cuidado. «No aplica a los modelos anteriores» escondido al pie de la página llega cuando la persona ya actuó; la excepción va en el título o en la primera línea del procedimiento.

### Ayudas de navegación en la página

La maquetación técnica tiene sus propias leyes. Procura que un procedimiento completo quepa en una página o en una doble página, para que no haya que pasar la hoja con las manos sucias. Si se corta, repite el título y el número de paso. Usa números grandes en los pasos, deja aire entre ellos y alinea las figuras con el paso que ilustran. Las advertencias tienen una forma propia y constante, distinta de las notas.

En formato digital, enlaces del índice de tareas a cada procedimiento, búsqueda que encuentre los sinónimos que la gente usa, y un diseño que se lea en el teléfono que la persona sostiene junto al equipo. Comprueba cómo se ve de verdad en una pantalla pequeña, no en el monitor donde lo editaste.

### Guía rápida y manual completo

Muchos productos necesitan una hoja de inicio y un documento completo. La guía rápida recoge lo mínimo para empezar sin peligro y remite con precisión al resto. No debe ser un resumen de todo el manual en letra diminuta. El riesgo es que las dos versiones se contradigan cuando cambia una: genera ambas desde las mismas fuentes siempre que puedas, o registra en la lista de cambios qué partes comparten.

### Reutilización de contenido

Cuando hay varios modelos parecidos, copiar y pegar parece rápido y multiplica los errores: una corrección se aplica en un documento y se olvida en otro. Existen arquitecturas de documentación por temas, como DITA, un estándar de OASIS, que permiten escribir un bloque una vez y usarlo en varios manuales. No son necesarias para un equipo con un solo producto. La idea sí es útil siempre: identifica los bloques comunes, guárdalos en un solo lugar y anota dónde se usan.

El contraejemplo: tres manuales copiados de uno original donde, al cambiar el voltaje de un modelo, se corrigió solo el primero. Nadie había mentido; el sistema permitía que la verdad divergiera.

### Trabajar con ingeniería

Quien diseña el producto es fuente imprescindible y puede tener poco tiempo. Haz preguntas concretas y cerradas cuando sea posible: «¿El cable puede quedar conectado durante el reinicio?» obtiene mejor respuesta que «¿Algo que deba saber sobre seguridad?». Envía el borrador con las dudas marcadas en el margen y pide confirmar o corregir cada una. Guarda las respuestas con fecha, porque serán la prueba de por qué el texto dice lo que dice.

Y devuelve información: lo que observas en las pruebas es un dato de diseño. Una pestaña que todas las personas presionan mal no se arregla con un párrafo más; se arregla, si se puede, en la pieza.

### Quién es responsable de qué

Un manual pasa por varias manos, y si nadie tiene la responsabilidad clara, cada quien supone que otro verificó. Anota en la ficha del documento quién redacta, quién verifica la exactitud técnica, quién aprueba la seguridad, quién prueba con usuarios y quién publica. Las decisiones que implican riesgo no las toma sola la persona editora. Su deber es que la pregunta llegue a quien corresponde y que el documento no salga con dudas disfrazadas de afirmaciones.

### Instrucciones que se miran mientras se hace

La persona no lee el manual como lee este texto. Mira, actúa, vuelve a mirar, busca dónde iba. Ese ir y venir tiene consecuencias de edición: cada paso debe poder reconocerse de un vistazo, el número tiene que ser grande, la primera palabra debe ser el verbo y los pasos no deben parecerse tanto que se confundan. Evita dos pasos consecutivos que empiecen igual y solo difieran en una palabra al final; si no puedes evitarlo, destaca la diferencia con el orden de la frase.

Prevé también la interrupción. Alguien contesta el teléfono en el paso 5 y regresa diez minutos después. Si cada paso declara su resultado visible, puede comprobar cuál fue el último completado mirando el equipo en lugar de fiarse de la memoria.

### Qué dejar fuera

Editar un manual es también decidir lo que no va. La historia de la marca, los principios físicos de la filtración y las ventajas comerciales del producto distraen en medio de una tarea. Pueden vivir en otra parte. La prueba para cada párrafo es práctica: si quien tiene las manos en la máquina lo saltara, ¿haría algo mal o entendería peor una decisión que debe tomar? Si no, no pertenece a la sección de tareas. Ese recorte suele requerir una conversación franca con quien encargó el texto, que a veces ve el manual como escaparate.

### Cuando el manual es interno

No todos los manuales van a clientes. Un procedimiento de una editorial para preparar archivos de imprenta o de un taller para limpiar una prensa sigue las mismas reglas, con una ventaja: quien lo usa está cerca y puedes observar. También tiene un riesgo: como el equipo se conoce, se escribe en clave. Prueba el documento con la persona que llegó la semana pasada. Si puede hacer la tarea sin preguntar, el procedimiento captura conocimiento que antes vivía en la cabeza de alguien, y la organización deja de depender de que esa persona esté disponible.

## Ejemplo guiado

### Caso 1: cambiar el filtro

Los nombres del equipo y las piezas son ficticios. No reproduce instrucciones de ningún producto real.

**Perfil.** Persona de oficina, sin formación técnica, cambio poco frecuente, sin herramientas.

**Borrador del ingeniero**, ya citado: una sola oración con desconexión, advertencia, tapa y orientación mezcladas.

**Versión de Tamara:**

> **Cambiar el filtro del purificador Brisa 2.** Necesita: un filtro nuevo modelo F-20 (etiqueta azul). Tiempo aproximado: cinco minutos.
>
> **Peligro eléctrico.** Desenchufe el equipo antes de abrirlo.
>
> 1. Apague el equipo con el botón de encendido.
> 2. Desenchufe el cable de la pared. Todas las luces quedan apagadas.
> 3. Gire el equipo hasta ver la tapa posterior, la que tiene dos pestañas.
> 4. Presione las dos pestañas y tire de la tapa hacia usted.
> 5. Saque el filtro usado tirando de la cinta.
> 6. Retire el plástico del filtro nuevo.
> 7. Introduzca el filtro con la flecha impresa apuntando hacia el interior del equipo. Entra hasta el fondo sin forzar.
> 8. Encaje la tapa hasta oír dos clics y enchufe el equipo.
>
> **Compruebe:** al encender, la luz verde queda fija. Si la roja sigue encendida, mantenga pulsado «Modo» tres segundos para reiniciar el contador.

**Prueba.** Ramiro, ahora con una compañera que no vio el borrador, la observa. En el paso 4 presiona una sola pestaña, tira y la tapa se atasca. En el paso 6 no encuentra plástico porque el repuesto viene en bolsa. El ingeniero confirma que algunas partidas traen plástico y otras bolsa.

**Cambios.** Paso 4: «Presione a la vez las dos pestañas, una con cada pulgar», y una figura con dos flechas. Paso 6: «Saque el filtro nuevo de su envoltorio y retire cualquier plástico que lo cubra». Se anota la observación y se pide a ingeniería unificar el embalaje.

**Segunda prueba.** Otra persona termina sin dudas en los pasos corregidos, pero pregunta qué hacer con el filtro usado. Se añade una nota sobre su eliminación según las indicaciones locales, que el cliente debe confirmar.

### Caso 2: una tabla de problemas que no ayudaba

La tabla original decía: «Fallo del sensor: contacte al servicio». La persona no sabe que hay un sensor. Tamara reescribe por síntomas: «La luz roja sigue encendida tras cambiar el filtro. Posible causa: no se reinició el contador. Haga: mantenga pulsado Modo tres segundos. Si continúa, contacte al servicio e indique el número de serie, que está bajo el equipo». La diferencia es que la segunda empieza por lo que la persona ve y le da algo que hacer.

### Caso 3: un procedimiento interno de imprenta

En una editorial ficticia, preparar el archivo de cubierta lo hace siempre la misma diseñadora. Cuando se va de vacaciones, Tamara le pide que lo describa y obtiene: «Exportas como siempre, revisas sangres y lo mandas». Tamara observa una preparación y anota diecisiete decisiones que la diseñadora no había mencionado, entre ellas cuál perfil elegir y qué hacer si el lomo cambia.

El borrador pone primero lo que hay que tener: el número final de páginas y el papel confirmado, porque de ellos depende el ancho del lomo. Sigue una rama: si cambió el número de páginas, se recalcula el lomo antes de exportar. Termina con una comprobación visual de tres puntos. Una compañera que nunca preparó una cubierta lo sigue y se detiene al no saber dónde consultar el papel. El procedimiento gana una línea con la ubicación de la ficha del libro. La diseñadora, al leerlo, descubre que ella misma saltaba la verificación del lomo cuando iba con prisa.

## Práctica

### Taller: procedimiento de ocho pasos

**Materiales.** Un objeto o proceso sin riesgo que conozcas (preparar una cafetera apagada y fría, armar un mueble pequeño, configurar una opción de un programa), cámara o papel para figuras, una persona ajena.

**Tiempo.** Unas tres horas.

1. **Perfil y tarea (20 min).** Quién, dónde, qué sabe, qué logra.
2. **Observación (25 min).** Hazlo tú anotando cada micro decisión; si puedes, mira a otra persona hacerlo sin instrucciones.
3. **Borrador (35 min).** Antes de empezar, advertencias, ocho pasos y comprobación.
4. **Glosario (15 min).** Término preferido y variantes prohibidas.
5. **Figuras (30 min).** Dos, con rótulos numerados y descripción textual.
6. **Prueba (30 min).** Persona ajena, sin ayuda, con registro.
7. **Corrección (25 min).** Cambios, motivo y clasificación de cada fallo.

**Entregables.** `procedimiento-probado.md`, `glosario-producto.md` y `registro-prueba.md`.

## Ejercicios

### 1. Parte una oración

Convierte en pasos una oración larga de instrucciones reales o inventadas.

**Criterio de aceptación:** una acción por paso y orden igual al de ejecución. **Pista:** busca gerundios y «previamente»; suelen esconder pasos anteriores.

### 2. Reubica advertencias

Toma una hoja con todas las advertencias al principio y decide cuáles se quedan y cuáles van junto a su paso.

**Criterio:** cada advertencia específica precede a su acción. **Solución comentada:** las generales son pocas; si superan cinco, revisa si de verdad afectan a todo.

### 3. Caza variantes

Busca en un manual real tres nombres para la misma cosa.

**Criterio:** propuesta de término único con lista de apariciones. **Pista:** mira figuras y pantallas, no solo el texto.

### 4. Tabla de síntomas

Escribe cinco problemas partiendo de lo que la persona ve u oye.

**Criterio:** cada fila tiene síntoma observable, causa posible y acción segura. **Pista:** ninguna acción debe exigir abrir partes peligrosas.

### 5. Observa sin ayudar

Dirige una prueba de diez minutos y entrega el registro.

**Criterio:** al menos tres observaciones clasificadas, sin ayudas durante la prueba. **Pista:** si no hubo ningún tropiezo, la persona quizá ya conocía la tarea.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Se actúa antes de leer la condición | La condición va al final | Ponla al inicio del paso |
| Tres nombres para una pieza | Sin glosario | Fija término y busca variantes |
| Advertencias ignoradas | Demasiadas y genéricas | Deja las pertinentes, junto al riesgo |
| Figuras de un modelo antiguo | No se revisaron con el cambio | Vincula figuras a la versión del producto |
| «El usuario se equivoca» | No se probó el texto | Observa y clasifica la causa |
| Datos inventados o supuestos | Falta de especialista | Deja el hueco marcado hasta verificar |

Los más graves son la advertencia tardía y el dato sin verificar, porque su coste lo paga el cuerpo o el equipo de otra persona. Trata cada número como algo que debe tener fuente y revisor, y cada riesgo como algo que debe leerse antes de la acción.

## Autoevaluación

**1. ¿Qué datos del usuario cambian el texto de un procedimiento?**

<details><summary>Respuesta</summary>

Experiencia previa, idioma, entorno, herramientas, frecuencia con que hace la tarea y riesgos. Determinan vocabulario, detalle y figuras.

</details>

**2. ¿Por qué «antes de abrir, desenchufe» es problemático como paso 2?**

<details><summary>Respuesta</summary>

Porque quien ejecuta mientras lee puede abrir antes de llegar a la condición. La acción previa debe ir primero, en su propio paso.

</details>

**3. ¿En qué se diferencia una tabla de problemas útil de una inútil?**

<details><summary>Respuesta</summary>

La útil parte de síntomas observables y ofrece acciones seguras; la inútil nombra causas internas que la persona no puede identificar.

</details>

**4. ¿Qué haces si en la prueba alguien no logra abrir una pestaña aunque el texto es claro?**

<details><summary>Respuesta</summary>

Registrarlo como posible problema de diseño del producto, informar a ingeniería y, mientras tanto, mejorar figura y redacción. No todo se arregla con palabras.

</details>

**5. ¿Por qué no se debe ayudar durante la prueba?**

<details><summary>Respuesta</summary>

Porque la ayuda oculta los huecos del texto. Solo se interviene si hay riesgo para la persona o el equipo.

</details>

**6. ¿Qué facilita la traducción de un manual?**

<details><summary>Respuesta</summary>

Frases completas, un glosario único, rótulos numerados en lugar de texto incrustado y espacio para expansión.

</details>

**7. ¿Qué datos registrarías de una revisión técnica?**

<details><summary>Respuesta</summary>

Persona que revisa, su función, versión del documento y del producto, fecha y observaciones pendientes.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Procedimiento | procedure | Secuencia de acciones para lograr un resultado. |
| Advertencia | warning | Aviso sobre un riesgo que debe leerse antes de actuar. |
| Resolución de problemas | troubleshooting | Información que va del síntoma a la causa y la acción. |
| Glosario de producto | terminology list | Lista de términos preferidos y variantes prohibidas. |
| Lenguaje controlado | controlled language | Variedad de la lengua con vocabulario y reglas restringidos. |
| Prueba de usabilidad | usability test | Observación de personas que intentan una tarea con el producto o su texto. |
| Versión | version | Estado identificado de un documento, con sus cambios. |

## Evidencia y criterio de aceptación

El artefacto es `procedimiento-probado.md`: ocho pasos probados con una persona usuaria.

Lista de verificación:

- Perfil de usuario y tarea descritos.
- Antes de empezar con requisitos y repuestos.
- Ocho pasos con una acción cada uno y orden real.
- Advertencias antes del riesgo, con consecuencia y acción.
- Un solo término por pieza, igual en texto y figuras.
- Figuras con descripción textual.
- Registro de prueba sin ayuda y cambios fechados.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Pasos | Mezclan acciones | Una por paso | Cada uno con resultado verificable |
| Seguridad | Avisos genéricos | Avisos en su lugar | Además revisados por especialista |
| Prueba | Sin probar | Una persona y registro | Dos rondas con cambios justificados |

## Límites

Esta clase no certifica manuales ni evalúa riesgos de un producto. Para equipos eléctricos, médicos, de maquinaria o cualquier producto regulado se necesitan especialistas y la normativa vigente del mercado; esto no es asesoría legal ni de seguridad. No copies advertencias de otro producto ni textos de manuales ajenos.

Al usar inteligencia artificial para redactar o traducir, revisa cada paso contra el objeto y no aceptes valores que no puedas trazar a una fuente. Declara el uso. No subas documentación confidencial de un cliente a servicios externos sin autorización.

La accesibilidad no es opcional por tratarse de un manual: texto real en lugar de imágenes, contraste, descripciones y formatos que permitan ampliar.

### ¿Cuántas figuras necesita un procedimiento?

Tantas como lugares donde el texto obligue a imaginar una posición, una dirección o una forma. Si una figura no resuelve una duda posible, ocupa espacio y habrá que mantenerla. La prueba con usuarios suele indicar con precisión dónde falta una: justo donde la persona se detiene a mirar el equipo.

### ¿Qué hago si el producto todavía no existe?

Redacta contra prototipos y marca cada punto dependiente como provisional. Planifica una verificación completa sobre la versión final antes de publicar. Un manual aprobado sobre un prototipo no está verificado sobre el producto.

## Fuentes

- ISO/IEC/IEEE 26514:2022, *Systems and software engineering. Design and development of information for users*, https://www.iso.org/standard/77451.html. Qué respalda: proceso de diseño de información de usuario a partir de sus necesidades (sugerida, no consultada en esta versión).
- ISO 24495-1:2023, *Plain language. Part 1: Governing principles and guidelines*. Qué respalda: principios de lenguaje claro (sugerida, no consultada en esta versión).
- ASD-STE100, *Simplified Technical English*. Qué respalda: la existencia de un lenguaje controlado para documentación técnica (sugerida, no consultada en esta versión).
- ISO 3864, *Graphical symbols. Safety colours and safety signs*. Qué respalda: la normalización de señales de seguridad (sugerida, no consultada en esta versión).
- John M. Carroll, *The Nurnberg Funnel*, 1990. Qué respalda: el diseño de instrucciones orientadas a la tarea y a la acción (sugerida, no consultada en esta versión).
- W3C, *Web Content Accessibility Guidelines (WCAG) 2.2*, https://www.w3.org/TR/WCAG22/. Qué respalda: alternativas de texto y distinción sin depender del color (oficial, consultada el 2026-12-27).

## Conexiones y siguiente paso

Se apoya en Consistencia: nombres, cronología, datos, en Uso de la hoja de estilo editorial y en Verificación de datos y citas. La estructura por tareas y las pruebas reaparecen en Proyecto: manual técnico o texto educativo completo.

El siguiente paso es Documentación de software y APIs, donde el producto cambia con mucha más frecuencia y el manual vive junto al código.

---

<div align="center">

**[← Clase 48.04](../../48/04/README.md) · [📘 Bloque 48](../../../partes/48-edicion-educativa-tecnica-y-especializada.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 48.06 →](../../48/06/README.md)**

[⏮ Bloque 47](../../../partes/47-escena-pantalla-y-produccion-de-obras.md) · [Bloque 49 ⏭](../../../partes/49-etica-sostenibilidad-y-responsabilidad-editorial.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
