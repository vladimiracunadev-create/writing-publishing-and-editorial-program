<div align="center">

# 📗 Clase 08.31 — Libros técnicos y manuales

**Bloque 08 · Géneros y tipos de libros · clase 31 de 39**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 08.30](../../08/30/README.md) · [📘 Bloque 08](../../../partes/08-generos-y-tipos-de-libros.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 08.32 →](../../08/32/README.md)**

[⏮ Bloque 07](../../../partes/07-narrativa-storytelling-y-personajes.md) · [Bloque 09 ⏭](../../../partes/09-poesia-y-antipoesia.md)

</div>

---

**Roles que más usan esta parte:** [Escritor/a de ficción](../../../roles/escritor-ficcion.md) · [Guionista de cómic y novela gráfica](../../../roles/guionista-comic-novela-grafica.md) · [Ilustrador/a](../../../roles/ilustrador.md)

## Antes de empezar

En las clases anteriores viste libros que se usan con las manos ocupadas y libros que enseñan a un grupo dentro de un currículo. El libro técnico comparte rasgos con ambos: se usa mientras se hace algo y se propone que el lector aprenda. Tiene, además, una dificultad propia: aquello de lo que habla cambia, y a veces cambia antes de que el libro llegue a la librería.

Traes del libro de cocina la disciplina de la receta probada y del libro educativo la del objetivo comprobable. Vas a usar las dos. No necesitas programar; el caso usa una hoja de cálculo y unos pocos comandos que explicamos. Los nombres de productos y versiones del caso son ficticios, para que nada de esto se tome como instrucción sobre un programa real.

El caso conductor: Tomás Urrea, técnico inventado de una cooperativa agrícola, ha escrito durante dos años apuntes para sus compañeros sobre una herramienta de registro de cosechas llamada Surco, que hemos inventado. Quiere convertirlos en un manual para otras cooperativas. Sus apuntes funcionan cuando él está al lado. Fuera de su oficina, la mitad de los pasos fallan.

Al terminar tendrás `estructura-manual.md`, con la estructura de un manual, la versión a la que se aplica y ejercicios reproducibles con su resultado esperado.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Distinguir tutorial, guía de tarea, referencia y explicación, y decidir qué necesita cada lector.
2. Declarar el alcance de un manual: herramienta, versión, entorno y lo que queda fuera.
3. Escribir procedimientos con pasos atómicos, resultado esperado y recuperación ante fallos.
4. Preparar ejercicios que otra persona pueda reproducir desde cero.
5. Probar el manuscrito en un entorno limpio y registrar lo que falla.
6. Separar el contenido duradero del que caduca y planificar actualizaciones y erratas.
7. Tratar con responsabilidad las advertencias, la seguridad y el código ajeno.

## Por qué importa

Quien abre un manual suele tener un problema delante. No lee para pasar la tarde: necesita que algo funcione. Si el paso cuatro no produce lo que el libro dice, el lector no sabe si se equivocó él, si su equipo es distinto o si el libro está mal. Cada una de esas dudas le cuesta tiempo y, a veces, datos.

La confianza es el capital del género. Un manual desactualizado puede ser peor que no tener ninguno, porque el lector cree en él y aplica con seguridad algo que ya no corresponde. La salida no es prometer vigencia eterna, sino decir con precisión a qué se aplica el texto y cómo saber si todavía sirve.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Tipos de documentación | Cada necesidad pide otra forma | Evita el texto que mezcla todo y no sirve para nada |
| Alcance y versión | Se declara qué se probó y dónde | El lector sabe si le aplica |
| Procedimiento | Acción, resultado y salida de error | Permite seguir y detectar desvíos |
| Reproducibilidad | Entorno y datos de partida definidos | El ejercicio funciona lejos del autor |
| Prueba en limpio | Alguien sigue solo lo escrito | Revela lo que el autor hace sin pensar |
| Orden y consulta | Estructura, índice y referencias | Se entra por cualquier página |
| Actualización | Separar lo estable y mantener erratas | El contenido caduca |

## La idea, paso a paso

### Qué es un libro técnico

Un **libro técnico** enseña a usar una herramienta, un método o un sistema, o a resolver problemas en un campo aplicado. Un **manual** es su forma más orientada al uso: se consulta para hacer. La frontera con el libro académico está en la finalidad, pues aquí se quiere que algo se pueda ejecutar, y con la divulgación, en que el lector piensa actuar.

Su promesa tiene tres partes: exactitud, orden y vigencia declarada. Exactitud: lo que dice que pasará, pasa. Orden: se puede aprender de principio a fin o entrar por el problema. Vigencia declarada: se sabe cuándo y con qué versión fue verdad.

El contraejemplo es el texto que cuenta la experiencia de alguien con una herramienta, lleno de opiniones y sin un paso que se pueda repetir. Puede ser interesante, pero no es un manual.

### Cuatro necesidades distintas

Los apuntes de Tomás mezclan en una misma página un recorrido para principiantes, una lista de todas las opciones de exportación, su teoría sobre por qué conviene registrar al final del día y la solución a un error concreto. Un lector con prisa no encuentra nada.

El marco **Diátaxis**, propuesto por Daniele Procida para organizar documentación, distingue cuatro tipos según lo que la persona necesita.

![Cuatro cuadrantes del marco Diátaxis: tutorial, guía de tarea, referencia y explicación, según si el lector aprende o trabaja y si necesita actuar o comprender](../../../assets/diagramas/clases/08-31-1.svg)

La matriz cruza dos preguntas: si el lector está aprendiendo o trabajando, y si necesita hacer o comprender. La conclusión que sostiene es que un apartado que intenta atender dos cuadrantes a la vez suele fallar en ambos: la explicación interrumpe los pasos y los pasos cortan el razonamiento. La matriz no es una plantilla de capítulos ni exige cuatro partes iguales; un manual corto puede tener un tutorial de cinco páginas y una referencia de dos. Tampoco prohíbe la frase explicativa dentro de un procedimiento cuando evita un daño.

El **tutorial** lleva de la mano. Elige él el camino, usa datos de ejemplo, evita bifurcaciones y garantiza un resultado visible pronto. Su éxito es que el lector termine y confíe. La **guía de tarea** supone que ya sabes lo básico y quieres lograr algo: «registrar una cosecha parcial», «corregir un registro duplicado». Va al grano y admite variantes. La **referencia** describe el objeto: cada comando, cada campo, sus valores y límites, con forma regular para encontrar rápido. La **explicación** responde por qué: por qué Surco separa lote de parcela, qué se gana y qué se pierde.

Para Tomás, la decisión es un manual con tres partes: primeros pasos (tutorial), tareas frecuentes (guías) y referencia, con recuadros de explicación breves donde una decisión lo pida.

### Saber quién lee

Antes de escribir un paso, define al lector por lo que sabe y lo que quiere. «Usuarios de Surco» no alcanza. «Persona encargada del registro en una cooperativa, que usa hojas de cálculo, nunca ha abierto una terminal y debe cargar las cosechas de la semana» sí alcanza, porque decide cosas: habrá que explicar qué es una terminal o evitarla, se puede suponer que sabe qué es una columna y no que sabe qué es un formato de archivo de texto separado por comas.

Declara los **prerrequisitos** al comienzo, en forma comprobable: «puedes copiar un archivo de una carpeta a otra». Y di qué hará quien no los cumpla.

### Alcance, versión y entorno

La primera página útil de un manual técnico dice a qué se aplica. Una versión mínima contiene: nombre de la herramienta, versión exacta con que se probó, sistema operativo y versión, idioma de la interfaz, permisos necesarios, fecha de la última comprobación y lo que el libro no cubre.

Muchos programas usan números de versión con tres partes, y existe una convención llamada **versionado semántico** en la que un cambio en la primera cifra indica incompatibilidad, en la segunda nuevas funciones compatibles y en la tercera correcciones. No todos la siguen, y los que la siguen pueden equivocarse. No deduzcas compatibilidad del número: compruébala.

En el ejemplo ficticio: «Probado con Surco 4.2.1 en un equipo con sistema de escritorio actualizado a la fecha de la prueba, interfaz en español. Con la versión 3 los menús son distintos y los pasos de importación no funcionan. Última comprobación: la fecha que anotes aquí».

Dile al lector cómo averiguar su versión antes de que ejecute nada. Es el primer paso de todos.

### Anatomía de un procedimiento

Un **procedimiento** es una secuencia de acciones que lleva de un estado conocido a otro. Sus piezas:

- un título que nombra la meta del lector, con verbo;
- las condiciones de partida;
- las advertencias que afectan al conjunto;
- pasos numerados, uno por acción;
- el resultado esperado, al menos al final y en los puntos donde puede torcerse;
- qué hacer si no ocurre.

Un paso es **atómico** cuando contiene una sola acción que se puede completar y comprobar. «Abre la configuración, activa la sincronización, elige la carpeta compartida y reinicia» son cuatro pasos disfrazados de uno. Si el lector falla, no sabe dónde.

Nombra los elementos tal como aparecen en pantalla y distínguelos tipográficamente de tu prosa. Pon la condición antes de la acción: «Si el lote ya existe, elige *Añadir*», no «Elige *Añadir* si el lote ya existe», porque muchos lectores actúan al leer el verbo.

Mira un ejemplo completo y ficticio:

> **Comprobar la versión y cargar el archivo de ejemplo**
>
> Antes de empezar: tienes Surco instalado y el archivo `cosechas-ejemplo.csv` en tu carpeta de documentos.
>
> 1. Abre Surco.
> 2. En el menú *Ayuda*, elige *Acerca de*. Debe leerse «4.2». Si es otra cifra mayor o menor, consulta la nota de versiones antes de seguir.
> 3. Cierra la ventana.
> 4. En el menú *Datos*, elige *Importar*.
> 5. Selecciona `cosechas-ejemplo.csv`.
> 6. Pulsa *Aceptar*.
>
> Resultado esperado: la tabla muestra 12 registros y el total de la columna *Kilos* es 840.
>
> Si ves 13 registros, la casilla *La primera fila contiene títulos* está desmarcada. Deshaz la importación y repite desde el paso 4.

El número 840 no está para adornar. Le permite al lector saber, sin preguntar a nadie, si hizo bien las cosas.

### Código, comandos y archivos

Cuando el manual incluye comandos o código, ciertas reglas evitan la mayoría de los tropiezos. Presenta el código en bloques con fuente de ancho fijo. No permitas que el procesador de texto sustituya las comillas rectas por comillas tipográficas ni los guiones por rayas: un solo carácter cambiado hace fallar el comando. Indica qué es literal y qué debe reemplazar el lector. Muestra la salida esperada en un bloque distinto del comando, para que nadie copie la respuesta como si fuera una orden.

```text
surco --version
```

Salida esperada en nuestro programa inventado:

```text
Surco 4.2.1
```

El código largo conviene ponerlo también en un repositorio descargable, con una etiqueta que corresponda a la edición del libro. Así el lector no transcribe y tú puedes corregir. Declara la licencia del código: que esté impreso no significa que se pueda reutilizar en cualquier proyecto. La licencia del libro y la del código pueden ser distintas. Si tomas fragmentos de otros, comprueba su licencia y atribuye.

En papel, cuida el corte de línea. Una línea partida por el diseño puede leerse como dos comandos. Marca la continuación o reescribe el ejemplo para que quepa.

### Reproducibilidad: que funcione sin ti

Un ejercicio es **reproducible** cuando otra persona, partiendo de lo que el libro entrega, obtiene el mismo resultado. Exige cuatro cosas: un punto de partida definido, datos incluidos, pasos completos y un resultado verificable.

Los ejercicios de Tomás decían «carga las cosechas de la semana». ¿De qué semana? ¿Con qué datos? El lector no puede saber si su total es correcto. La versión reproducible entrega un archivo de ejemplo de doce filas y pide el total por parcela, y publica las cifras esperadas.

Cuida las dependencias ocultas. La fecha de hoy, el idioma del sistema, el separador decimal, la zona horaria, los permisos de una carpeta o una conexión a red pueden cambiar el resultado. Si el ejercicio usa fechas, fíjalas en los datos. Si depende de la coma decimal, dilo.

### Probar en un entorno limpio

El autor tiene su equipo lleno de ajustes que olvidó haber hecho. Por eso su manual le funciona. Un **entorno limpio** es un equipo, cuenta o máquina virtual sin esas huellas.

![Ciclo de prueba de un manual: preparar un entorno nuevo, seguir el texto al pie de la letra, anotar cada desviación, corregir el manuscrito y restablecer el entorno](../../../assets/diagramas/clases/08-31-2.svg)

El ciclo muestra que cada fallo vuelve al manuscrito y que la prueba se repite desde cero. La conclusión es que el manual está probado cuando alguien lo completa sin ayuda y sin correcciones a mitad de camino, no cuando el autor arregló el equipo del probador. El ciclo tiene un límite: una pasada limpia demuestra que funciona en ese entorno. No demuestra que funcione en otros sistemas, con datos mayores o con permisos distintos; eso se declara o se prueba aparte.

Haz la prueba con dos tipos de persona: alguien como tu lector, que muestra dónde no se entiende, y alguien experto, que detecta lo inexacto o peligroso. Pide que hablen en voz alta mientras avanzan y no los rescates. Cada vez que preguntan «¿y ahora?», falta una frase.

### Cuando las cosas salen mal

Un manual que solo describe el camino feliz abandona al lector justo cuando más lo necesita. Para los fallos frecuentes, escribe una tabla: qué se ve, causa probable, cómo comprobarla y qué hacer. Copia los mensajes de error tal como aparecen, porque el lector los buscará en el índice o con la búsqueda.

Las **advertencias** se colocan antes de la acción peligrosa, no después. Dicen qué puede pasar y cómo evitarlo: «Importar con la opción *Reemplazar* borra los registros actuales. Haz una copia antes (procedimiento de respaldo)». No abuses: si cada página tiene tres avisos en rojo, nadie lee el que importa. Gradúa según el daño: información, precaución, peligro.

Cuando el tema implica electricidad, maquinaria, productos químicos, salud o seguridad informática, el riesgo exige revisión competente y puede haber normas aplicables. Existen normas sobre la preparación de instrucciones de uso, como IEC/IEEE 82079-1, que conviene conocer si escribes para un producto. La responsabilidad legal depende de la ley aplicable; no es asesoría legal.

### Orden y consulta

El manual se lee salteado. Ayuda con: un índice de contenidos que nombre tareas y no solo funciones; un índice analítico que incluya los sinónimos que usa el lector («borrar», «eliminar», «quitar») y remita al término oficial; referencias cruzadas; encabezados de página; y numeración estable de procedimientos.

Cada procedimiento debe poder entenderse solo, o decir qué otro hace falta. Evita el «como vimos antes»: el lector quizá no lo vio.

La consistencia es parte del orden. Un nombre por cada cosa. Si el menú dice *Lote*, no escribas «partida» para variar. Lleva una hoja de estilo con los términos, la forma de escribir botones, unidades y fechas. Las guías de estilo de documentación publicadas por grandes empresas de tecnología sirven como punto de partida, sin que haya que adoptarlas enteras.

### Capturas e ilustraciones

Una captura orienta, pero caduca pronto y no se puede buscar ni leer en voz alta. Úsala donde la posición en pantalla importa, recorta a lo necesario, señala el elemento y repite en el texto la información esencial. Con datos de ejemplo siempre: nunca publiques nombres, correos, claves ni datos reales de clientes visibles en una captura. Revisa también barras de navegador, pestañas y notificaciones.

### Lo que envejece y lo que no

No todo el libro caduca a la misma velocidad.

![Capas de un manual técnico ordenadas desde la que cambia más rápido, capturas y menús, hasta la que cambia más despacio, principios](../../../assets/diagramas/clases/08-31-3.svg)

Las capas sostienen una decisión de diseño: cuanto más rápido cambia algo, menos conviene repartirlo por todo el libro. Concentra las capturas y los detalles de interfaz donde puedas actualizarlos, y deja que los conceptos se escriban sin depender de ellos. La figura no es una ley: hay herramientas cuyos comandos duran décadas y otras cuyo modelo conceptual cambia de una versión a otra.

El plan de actualización responde a preguntas concretas. ¿Cada cuánto revisas? ¿Quién? ¿Qué cambio de la herramienta obliga a nueva edición y cuál se resuelve con una nota en la web? ¿Dónde se publican las **erratas**? ¿Cómo sabe el lector qué tirada tiene? La impresión bajo demanda y el libro digital permiten corregir sin agotar existencias, pero entonces conviven copias distintas y debes numerar las revisiones.

El calendario de publicación también cuenta. Entre el último borrador y la venta pueden pasar meses. Pacta con la editorial una ventana de comprobación justo antes de imprimir y decide qué ocurre si aparece una versión mayor de la herramienta en medio.

### Estructura de un manual

Una estructura de partida, adaptable: portada con versión; cómo usar este libro; requisitos e instalación; tutorial inicial; tareas frecuentes ordenadas por el flujo de trabajo; tareas de administración; solución de problemas; referencia; glosario; índice; notas de versión y erratas. El orden sigue la vida del lector: primero instala, luego logra algo, luego repite, luego resuelve.

### Escribir la referencia

La referencia parece la parte mecánica y suele ser la que más errores guarda. Su virtud es la regularidad: cada entrada tiene los mismos campos en el mismo orden, para que el ojo sepa dónde mirar. Para una orden o una función, un molde posible es nombre, qué hace en una frase, cómo se escribe, qué parámetros admite, qué valor toma cada uno si no se indica, qué devuelve, qué errores puede dar y un ejemplo mínimo.

Ese molde obliga a contestar preguntas que la explicación deja pasar. ¿El parámetro es obligatorio? ¿Qué ocurre si está vacío? ¿El límite de registros es de la herramienta o de la licencia? Cuando no sabes la respuesta, la casilla vacía te manda a comprobarla. No rellenes por analogía con otra orden parecida.

La referencia además tiene que ser completa dentro del alcance que declaraste. Si solo recoges las opciones que usas, llámalo «opciones frecuentes». Un lector que busca una opción en algo titulado «referencia» y no la encuentra concluirá que no existe.

Una parte de la referencia puede generarse automáticamente desde la propia herramienta, cuando esta describe sus órdenes. Ahorra transcripciones, pero el texto generado suele ser lacónico y repite lo que el nombre ya dice. Alguien debe leerlo y completarlo, y registrar con qué versión se generó.

### Progresión: del primer éxito a la autonomía

Un manual que solo enumera tareas deja al lector dependiendo del libro. Uno que además construye criterio le permite resolver casos que no aparecen.

La progresión útil empieza por un éxito pequeño y temprano: en los primeros minutos, algo visible funciona. Sigue con las tareas habituales, cada una apoyada en la anterior. Después introduce variaciones deliberadas: el mismo informe con otro periodo, la misma carga con un archivo que trae un error. Y termina con casos abiertos donde el lector tiene que elegir el procedimiento.

Los ejercicios con error sembrado son especialmente valiosos en lo técnico. Entregas un archivo con una fila duplicada y pides encontrar por qué el total no cuadra. El lector practica el diagnóstico, que es lo que hará en la vida real. La solución explica el método de búsqueda, no solo cuál era la fila.

Cuida la dependencia entre capítulos. Si el ejercicio del capítulo seis usa los datos que el lector modificó en el cuatro, un solo desliz arruina todo lo posterior, y quien entra por el capítulo seis no puede empezar. Entrega un punto de partida descargable para cada capítulo, o indica cómo reconstruirlo en pocos pasos.

### La revisión técnica y la cadena de edición

El manual necesita dos lecturas que no se sustituyen. La **revisión técnica** la hace alguien que conoce la herramienta y ejecuta lo escrito: comprueba que sea verdad y que no sea peligroso. La corrección de estilo mira la claridad, la consistencia y la ortografía, y puede introducir errores sin saberlo si toca un bloque de código o renombra un botón para evitar una repetición.

Por eso conviene entregar al corrector una hoja con lo intocable: comandos, nombres de menús, rutas, mensajes. Y conviene que los cambios de la corrección vuelvan a pasar por quien sabe la materia cuando tocan un paso.

En la composición pide que los bloques de código no se partan entre páginas si caben enteros, que la numeración de pasos no se reinicie por error y que el índice apunte a las páginas definitivas. Revisa el archivo digital copiando tú mismo un comando y ejecutándolo: es la comprobación más barata y la que más sorpresas da.

### Encontrar al editor y al lector

Los libros técnicos se publican en editoriales especializadas, en sellos universitarios, a través de organizaciones que forman a sus miembros o por autopublicación. Una propuesta convincente dice quién es el lector, qué problema tiene, qué existe ya (incluida la documentación gratuita del fabricante) y qué añade el libro: orden, idioma, contexto de un oficio, casos reales, recuperación de fallos. «Explica la herramienta» no basta cuando la herramienta se explica sola en la web.

Para Tomás, lo que ningún manual genérico ofrece es el flujo de una cooperativa: la semana con feriados, el envío a la central, la parcela que cambia de dueño. Ese es el centro de su propuesta. La demanda, en cambio, es pequeña, y lo razonable es pensar en una tirada corta o bajo demanda y en un sitio con archivos de ejemplo y erratas. Las condiciones de cada canal cambian; verifica su vigencia.

## Ejemplo guiado

### Caso: de apunte de oficina a procedimiento publicable

Apunte original de Tomás, inventado:

> «Para cerrar la semana: exporta como siempre, ojo con las fechas, y si sale raro cambia lo de la coma. Después súbelo.»

Paso 1, meta del lector: enviar el resumen semanal de cosechas a la cooperativa central.

Paso 2, lo implícito: «como siempre» (qué formato), «ojo con las fechas» (qué puede pasar), «sale raro» (qué se ve), «lo de la coma» (qué ajuste), «súbelo» (adónde y cómo).

Paso 3, condiciones: registros de la semana cargados, permiso de exportación, carpeta de envío.

Paso 4, reescritura:

> **Exportar el resumen semanal**
>
> Antes de empezar: todos los registros de la semana están cargados. Versión probada: Surco 4.2.
>
> 1. En el menú *Informes*, elige *Resumen semanal*.
> 2. En *Semana*, selecciona la fecha del lunes.
> 3. Pulsa *Exportar*.
> 4. En *Separador decimal*, elige *Coma*.
> 5. Guarda el archivo como `resumen-AAAA-MM-DD.csv`, con la fecha del lunes.
> 6. Ábrelo y comprueba que la columna *Kilos* muestra números, no fechas.
>
> Resultado esperado: una fila por parcela y una última fila con el total, igual al que muestra Surco en pantalla.
>
> Si los kilos aparecen como fechas o sin decimales, el programa de hoja de cálculo interpretó mal el separador. No guardes el archivo desde la hoja de cálculo: ciérralo y repite desde el paso 3.

Paso 5, envío, como procedimiento aparte, porque tiene sus propias condiciones y errores.

Paso 6, prueba: una compañera nueva lo sigue. No sabe cuál es «la fecha del lunes» cuando la semana empezó en feriado. Se añade: «la del lunes de calendario, aunque haya sido feriado».

La versión final es más larga. Ahorra una llamada por semana y por cooperativa.

### Contraejemplo: exactitud sin orden

Imagina un manual que documenta, con perfecta exactitud, los sesenta comandos en orden alfabético y nada más. Es una referencia impecable y un mal libro de aprendizaje: el lector que quiere cerrar la semana no sabe cuáles de los sesenta necesita ni en qué orden. La exactitud es necesaria y no suficiente.

## Práctica

### Taller: estructura de un manual con versión y ejercicios reproducibles

Materiales: una herramienta que uses de verdad (una aplicación gratuita, una hoja de cálculo, una máquina doméstica sencilla), un segundo equipo o una cuenta de usuario nueva, y una persona dispuesta a probar. No uses datos reales de terceros.

1. (15 minutos) Define lector, meta y prerrequisitos. Anota herramienta, versión, sistema y fecha.
2. (20 minutos) Haz el inventario de tareas y clasifícalas en tutorial, guía, referencia o explicación.
3. (20 minutos) Escribe el índice del manual con una frase por sección.
4. (30 minutos) Redacta dos procedimientos completos con resultado esperado y recuperación.
5. (20 minutos) Crea un archivo de datos de ejemplo y un ejercicio con solución numérica o visible.
6. (30 minutos) Prueba en limpio con la otra persona, sin intervenir. Registra fallos.
7. (20 minutos) Corrige, repite la prueba del paso que falló y escribe el plan de actualización en media página.

Entregables: `estructura-manual.md`, `datos-ejemplo.csv`, `registro-pruebas.md` y `plan-actualizacion.md`.

## Ejercicios

**1. Clasificar.** Asigna a uno de los cuatro tipos: «Cómo restablecer tu clave», «Por qué se usan copias incrementales», «Lista de atajos», «Tu primer presupuesto en diez minutos». *Criterio:* cada asignación se justifica por la necesidad del lector. *Solución:* guía, explicación, referencia y tutorial.

**2. Atomizar.** Divide «Conecta el aparato, instala el controlador, reinicia y prueba la impresión» en pasos verificables. *Criterio:* cada paso tiene una acción y al menos dos tienen resultado visible. *Pista:* ¿cómo sabes que el controlador se instaló?

**3. Encontrar lo oculto.** Escribe cómo preparas algo en tu teléfono, pide a alguien que lo siga y anota lo que faltaba. *Criterio:* al menos tres supuestos descubiertos y corregidos. *Pista:* mira permisos, idioma y ubicación de archivos.

**4. Advertencia.** Redacta un aviso para un paso que borra datos. *Criterio:* aparece antes de la acción, dice el daño y la forma de evitarlo en menos de treinta palabras. *Pista:* evita «ten cuidado».

**5. Versiones.** Escribe la nota de alcance de tu manual para alguien que usa la versión anterior. *Criterio:* dice qué funciona, qué no y cómo comprobarlo, sin suponer lo que no probaste. *Pista:* «no probado» es una respuesta válida.

**6. Índice analítico.** Elige diez tareas y anota las palabras con que un lector las buscaría. *Criterio:* cada entrada tiene al menos un sinónimo con remisión. *Pista:* pregunta a alguien cómo pediría ayuda.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| El lector no sabe si el libro le sirve | Falta versión y entorno | Declarar alcance y fecha de comprobación |
| Funciona solo en el equipo del autor | Ajustes ocultos | Probar en entorno limpio |
| Se pierden en mitad de un paso | Varias acciones juntas | Separar y dar resultado esperado |
| El comando falla al copiarlo | Comillas o guiones sustituidos | Desactivar correcciones automáticas y probar desde el archivo final |
| Nadie encuentra la solución | Orden por funciones y sin sinónimos | Organizar por tareas e indexar el lenguaje del lector |
| El libro caduca de golpe | Detalles de interfaz repartidos | Concentrarlos y planificar erratas |

El error más grave es publicar un paso que no se ha ejecutado tal como está impreso. Es frecuente corregir una línea «obvia» en la última ronda sin probarla. Todo cambio en un comando o en una secuencia vuelve a la prueba, y conviene probar desde las pruebas de imprenta, porque la composición puede alterar caracteres.

El segundo es callar la incertidumbre. Si no probaste en otro sistema, dilo. El lector puede decidir con esa información; no puede decidir con una promesa falsa.

## Autoevaluación

**1. ¿Qué diferencia un tutorial de una guía de tarea?**

<details><summary>Respuesta</summary>

El tutorial enseña a alguien que empieza, elige el camino y garantiza un resultado. La guía ayuda a quien ya sabe lo básico a lograr una meta concreta y admite variantes.

</details>

**2. ¿Por qué declarar la versión exacta?**

<details><summary>Respuesta</summary>

Porque menús, comandos y comportamientos cambian. La versión permite al lector saber si el texto le aplica y distinguir su error de una diferencia de producto.

</details>

**3. ¿Qué aporta el resultado esperado?**

<details><summary>Respuesta</summary>

Permite verificar de forma autónoma y detectar el desvío en el punto donde ocurre, antes de acumular errores.

</details>

**4. ¿Por qué no basta con que el autor pruebe en su equipo?**

<details><summary>Respuesta</summary>

Su equipo conserva configuraciones, archivos y costumbres que hacen pasar pasos incompletos. Solo un entorno limpio y otra persona revelan lo que falta.

</details>

**5. ¿Dónde va una advertencia?**

<details><summary>Respuesta</summary>

Antes de la acción que puede causar daño, con la consecuencia y la forma de evitarla. Después ya es tarde.

</details>

**6. ¿Qué conviene concentrar y por qué?**

<details><summary>Respuesta</summary>

Lo que cambia rápido, como capturas y detalles de interfaz, para poder actualizarlo sin reescribir los conceptos.

</details>

**7. ¿Puede un manual exacto ser malo?**

<details><summary>Respuesta</summary>

Sí, si no está organizado según lo que el lector quiere hacer. Una referencia completa no enseña por sí sola un flujo de trabajo.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Manual | manual / handbook | Libro orientado a usar algo o resolver tareas |
| Tutorial | tutorial | Recorrido guiado para aprender haciendo |
| Guía de tarea | how-to guide | Pasos para lograr una meta concreta |
| Referencia | reference | Descripción exacta y consultable de los elementos |
| Procedimiento | procedure | Secuencia de acciones de un estado a otro |
| Entorno limpio | clean environment | Equipo o cuenta sin configuraciones previas |
| Reproducibilidad | reproducibility | Que otra persona obtenga el mismo resultado |
| Versionado semántico | semantic versioning | Convención de tres cifras según el tipo de cambio |
| Errata | erratum | Corrección publicada de un error |
| Hoja de estilo | style sheet | Registro de decisiones de escritura de la obra |

## Evidencia y criterio de aceptación

Artefacto: la estructura de un manual con versión indicada y ejercicios reproducibles.

Lista de verificación:

- Lector, prerrequisitos, versión, entorno y fecha declarados.
- Índice organizado por tareas, con el tipo de cada sección.
- Dos procedimientos con pasos atómicos, resultado y recuperación.
- Un ejercicio con datos incluidos y solución verificable.
- Registro de una prueba en limpio hecha por otra persona.
- Plan de actualización y lugar para las erratas.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Índice de funciones sin versión ni pasos probados |
| Suficiente | Versión declarada y ejercicios que se pueden seguir |
| Sólido | Además, probado en limpio, con fallos corregidos, límites declarados y plan de mantenimiento |

## Límites

No enseñamos aquí redacción técnica en profundidad, documentación de interfaces de programación ni normas sectoriales; la parte sobre edición educativa, técnica y especializada amplía. El programa Surco, sus menús y sus cifras son inventados. No sirven como instrucción sobre ningún producto.

Las garantías, responsabilidades por daños y obligaciones de instrucciones de un producto dependen de la ley aplicable y de normas del sector; no es asesoría legal. Las marcas de terceros se mencionan según las reglas que correspondan, y las capturas de interfaces pueden estar sujetas a condiciones del titular.

La inteligencia artificial genera con soltura comandos, opciones y parámetros que no existen. No publiques nada que no hayas ejecutado y declara su uso. No pegues en servicios externos código o datos confidenciales de un cliente o empleador.

Accesibilidad: texto real para comandos, nunca imágenes; contraste suficiente; instrucciones que no dependan solo del color o de la posición; texto alternativo en capturas.

### ¿Vale la pena un libro si la herramienta cambia tanto?

Depende de la proporción entre conceptos y detalles. Si el valor está en la forma de pensar y en procedimientos estables, sí. Si es una lista de botones, quizá convenga documentación en línea, que se corrige en el día.

### ¿Debo explicar cada concepto antes del primer paso?

No. Explica antes solo lo que el lector necesita para no equivocarse al actuar, y deja el resto para cuando tenga una experiencia a la que aplicarlo. Quien ya importó un archivo entiende mucho mejor una explicación sobre formatos que quien todavía no vio ninguno. Si un concepto es indispensable para evitar un daño, como saber que una opción sobrescribe datos, ese va delante, breve y sin adornos, y el desarrollo completo se enlaza por su título.

### ¿Qué hago si no puedo probar en todas las plataformas?

Prueba a fondo en una, declárala y di que las demás no se comprobaron. Si conoces diferencias, anótalas con la palabra «según la documentación» cuando no las hayas visto funcionar. Es preferible un manual estrecho y fiable a uno que promete tres sistemas y falla en dos. Más adelante puedes sumar un apéndice probado por alguien que use el otro sistema, con su nombre en los créditos y su fecha de comprobación.

## Fuentes

- Procida, D., Diátaxis, marco para la documentación técnica: https://diataxis.fr. Qué respalda: la distinción entre tutorial, guía, referencia y explicación. (verificada: https://diataxis.fr/; consultada el 2026-12-27).
- IEC/IEEE 82079-1, preparación de información para el uso de productos. Qué respalda: la existencia de principios normalizados para instrucciones y advertencias. (ficha confirmada: https://doi.org/10.1109/ieeestd.2019.8715838; consultada el 2026-12-27; contenido no consultado).
- ISO/IEC/IEEE 26514, información para usuarios de sistemas y software. Qué respalda: el diseño y desarrollo de documentación de usuario. (ficha confirmada: https://doi.org/10.1109/ieeestd.2022.9690115; consultada el 2026-12-27; contenido no consultado).
- Versionado Semántico 2.0.0: https://semver.org. Qué respalda: la convención de numeración de tres partes. (verificada: https://semver.org/; consultada el 2026-12-27).
- Google developer documentation style guide. Qué respalda: convenciones de redacción de procedimientos y de elementos de interfaz. (verificada: https://developers.google.com/style/procedures , https://developers.google.com/style/ui-elements; consultada el 2026-12-27).
- W3C, Web Content Accessibility Guidelines (WCAG) 2.2. Qué respalda: accesibilidad de la versión digital. (oficial; verificada: https://www.w3.org/TR/WCAG22/; consultada el 2026-12-27).

## Conexiones y siguiente paso

Esta clase hereda la receta comprobable de «Libros prácticos y de cocina» y la alineación de «Libros de texto y educativos». La parte sobre edición educativa, técnica y especializada profundiza en la producción de este tipo de obras.

En «Libros académicos y monografías» la prueba cambia de naturaleza. Allí no se ejecuta un paso para ver si funciona: se rastrea una cita, se examina un método y se somete el argumento a colegas. La obligación de decir hasta dónde llega lo que afirmas, que aquí practicaste con las versiones, seguirá igual de vigente.

---

<div align="center">

**[← Clase 08.30](../../08/30/README.md) · [📘 Bloque 08](../../../partes/08-generos-y-tipos-de-libros.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 08.32 →](../../08/32/README.md)**

[⏮ Bloque 07](../../../partes/07-narrativa-storytelling-y-personajes.md) · [Bloque 09 ⏭](../../../partes/09-poesia-y-antipoesia.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
