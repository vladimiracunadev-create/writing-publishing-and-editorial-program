<div align="center">

# 📗 Clase 20.17 — Originales para imprenta: PDF/X

**Bloque 20 · Construcción integral de un libro · clase 17 de 23**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 20.16](../../20/16/README.md) · [📘 Bloque 20](../../../partes/20-construccion-integral-de-un-libro.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 20.18 →](../../20/18/README.md)**

[⏮ Bloque 19](../../../partes/19-correccion-y-edicion-profesional.md) · [Bloque 21 ⏭](../../../partes/21-editorial-tradicional-y-cargos.md)

</div>

---

**Roles que más usan esta parte:** [Autor/a independiente (autopublicado)](../../../roles/autor-independiente.md) · [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Jefe/a de proyectos editoriales](../../../roles/jefe-proyectos-editoriales.md) · [Diseñador/a editorial y maquetador/a](../../../roles/disenador-editorial-maquetador.md) · [Ilustrador/a](../../../roles/ilustrador.md) · [Diseñador/a de cubiertas](../../../roles/disenador-cubiertas.md)

## Antes de empezar

Tienes un interior maquetado con estilos, imágenes registradas, una cubierta desplegada y un informe de prueba de color. Ahora hay que convertir todo eso en los archivos que la imprenta abrirá. Es el momento en que un descuido deja de ser un borrador y se convierte en ejemplares.

El caso conductor es inventado. Elena Herrera exporta su libro de viajes con la opción «guardar como PDF» del programa que usó para escribir. Abre bien en su ordenador. La imprenta responde dos días después: el formato de página es tamaño carta, hay una fuente sin incrustar, las fotografías tienen poca resolución, la cubierta no tiene sangrado y el lomo falta. Elena no entiende cómo un archivo puede verse perfecto y estar mal.

Vas a producir `interior-imprenta.pdf` y `cubierta-imprenta.pdf`, preparados según una especificación concreta, y `informe-preflight.md`, con lo que se comprobó, lo que falló y cómo se corrigió.

Si no dispones de un programa que exporte PDF/X o que verifique, puedes aprender el método con un visor y las propiedades del documento, declarando qué no pudiste comprobar. Declararlo es parte de la competencia.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar qué es PDF/X y qué problemas de intercambio intenta resolver.
2. Traducir la especificación de una imprenta en ajustes de exportación.
3. Configurar formato, sangrado y cajas de página correctamente.
4. Comprobar fuentes incrustadas, resolución de imágenes, color y transparencias.
5. Interpretar un informe de verificación previa y decidir qué errores bloquean.
6. Entregar archivos identificados, con nota de versión y registro de lo comprobado.

## Por qué importa

Un PDF puede verse correcto en pantalla porque el programa que lo muestra completa lo que falta: sustituye una fuente, suaviza una imagen, representa colores que la prensa no tiene. La producción no completa: reproduce o falla. La verificación previa existe para que el fallo aparezca en tu mesa, donde cuesta minutos.

Además, el archivo es el punto en que cambian las manos. Quien lo recibe no conoce tu intención. Todo lo que no esté dentro del archivo o en la nota que lo acompaña, no existe para él.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| PDF/X | Restringe el PDF para intercambio gráfico | Reduce ambigüedades en producción |
| Especificación | Requisitos propios del taller | Es lo que se evalúa al recibir |
| Cajas de página | Definen corte y sangrado | Evitan bordes blancos y cortes de texto |
| Incrustación de fuentes | La letra viaja dentro del archivo | Evita sustituciones |
| Color e imágenes | Perfil de salida, resolución y cobertura | Determinan el resultado impreso |
| Preflight | Comprobación contra una lista de reglas | Detecta antes de producir |

## La idea, paso a paso

### Qué es un PDF y por qué no basta

**PDF**, formato de documento portátil, describe páginas con posiciones fijas: texto, fuentes, imágenes y vectores. Está normalizado como ISO 32000. Su amplitud es su fuerza y también su problema: un PDF puede contener vídeo, formularios, comentarios, fuentes ausentes, colores sin definir o contraseñas. Muchas de esas cosas no tienen sentido en una prensa.

**PDF/X** es una familia de normas, la serie ISO 15930, que define subconjuntos del PDF para el intercambio de contenido gráfico destinado a imprimir. En lugar de inventar otro formato, restringe el existente y obliga a declarar ciertos datos. Un archivo conforme dice, por ejemplo, para qué condición de impresión está preparado, lleva sus fuentes incrustadas y define su tamaño de corte.

Conviene un aviso desde el principio. Conforme no significa bueno. Un PDF/X puede tener erratas, imágenes borrosas, el lomo mal calculado o un texto demasiado cerca del borde. La norma reduce una clase de errores técnicos; no revisa tu libro.

### De dónde viene el problema

Para entender la norma sirve imaginar la situación que intenta evitar. Un diseñador envía un archivo a un taller. En su equipo las fuentes están instaladas, los enlaces apuntan a sus carpetas y su programa sabe qué quiere decir cada color. En el equipo del taller no existe nada de eso. Si el archivo depende de algo que se quedó fuera, el taller tiene que adivinar o preguntar, y si adivina mal, lo descubre cuando las planchas están hechas.

La solución es pedir que el archivo sea **autosuficiente** y **no ambiguo**. Autosuficiente: todo lo necesario para reproducirlo viaja dentro. No ambiguo: cada dato que podría interpretarse de dos maneras, como el tamaño final o la condición de color, está declarado. Las reglas concretas de PDF/X son la forma técnica de exigir esas dos cosas. Si recuerdas los dos principios, podrás razonar ante un caso que ninguna lista previó.

**Ejemplo.** Un interior enlaza un dibujo que está en una memoria externa. El PDF exportado con la memoria desconectada lleva solo una vista reducida: no es autosuficiente en la calidad necesaria. **Contraejemplo:** un archivo grande, con las imágenes completas dentro, puede tardar más en enviarse y ser exactamente lo que hace falta. El peso, por sí solo, no es un defecto.

### La familia PDF/X

Las variantes más citadas difieren sobre todo en dos puntos: qué color admiten y qué hacen con las transparencias.

**PDF/X-1a** es la más restrictiva: color en CMYK y tintas directas, sin RGB. Las transparencias deben haberse **acoplado**, es decir, convertido en zonas opacas. **PDF/X-3** permite además color gestionado mediante perfiles, con lo que la conversión puede hacerse más tarde. **PDF/X-4** permite transparencias y capas sin acoplar y color gestionado; es la más flexible de las tres y requiere que el sistema de la imprenta la procese bien.

![Comparación entre PDF/X-1a, PDF/X-3 y PDF/X-4 según el color que admiten y el tratamiento de las transparencias](../../../assets/diagramas/clases/20-17-3.svg)

La comparación ayuda a entender por qué un taller pide una y rechaza otra: depende de su flujo de producción. No es una escala de calidad en la que un número mayor sea siempre mejor. Deja de bastar cuando la imprenta publica ajustes propios, o cuando pide un PDF corriente con condiciones concretas; entonces manda su especificación.

### La especificación de la imprenta

Antes de exportar, pide por escrito o localiza el documento vigente. Debe contestar: norma o ajuste requerido; tamaño de corte; sangrado; margen de seguridad; perfil o condición de salida; cobertura máxima; resolución mínima; si quiere páginas sueltas o enfrentadas; marcas de corte sí o no; un archivo para interior y otro para cubierta; plantilla de cubierta y grosor del papel; nombres de archivo y vía de entrega.

Si falta un dato, pregúntalo. Adivinar un sangrado o un perfil es la forma habitual de rehacer. Las plataformas de autopublicación publican guías con requisitos propios que cambian; anota la fecha en que las consultaste.

### Leer una especificación

Las especificaciones están escritas para quien ya conoce el oficio. Conviene traducir cada línea a una acción y a una forma de comprobarla. «Sangrado 3 mm en tres lados» se convierte en: configurar el documento así, extender fondos, y medir en el PDF que la página es mayor que el corte en esa cantidad solo en esos lados. «TAC máximo 300 %» significa: la suma de las cuatro tintas en cualquier punto no debe pasar de esa cifra, y se revisa con la herramienta de cobertura.

Haz una tabla de tres columnas, requisito, acción y comprobación. Las filas que no puedas rellenar son preguntas para la imprenta. Cuando la respuesta llegue por mensaje, cópiala en la tabla con la fecha. Esa tabla es tu perfil de control aunque no tengas un programa de preflight, y si lo tienes, sirve para comprobar que el perfil automático mide lo mismo que se pidió.

Ten cuidado con las contradicciones. Puede ocurrir que la guía general de un servicio diga una cosa y la plantilla generada para tu libro otra. No elijas por tu cuenta: pregunta y guarda la respuesta.

### Tamaño, sangrado y cajas

El documento de maquetación debe tener desde el principio el tamaño final del libro, no un folio con el libro dibujado dentro. El sangrado se configura en el documento o al exportar, y los elementos que llegan al borde deben extenderse hasta él. Activarlo sin haber extendido las imágenes produce una franja blanca fuera del corte, que ante la mínima desviación aparecerá en el libro.

Un PDF para producción puede declarar varias **cajas** por página. La de medios es el lienzo total; la de sangrado, hasta dónde llega lo que se imprime; la de corte, el tamaño final. La zona de seguridad no es una caja del formato: es una disciplina tuya.

![Capas anidadas que muestran la caja de medios, la caja de sangrado, la caja de corte y la zona de seguridad de una página preparada para imprenta](../../../assets/diagramas/clases/20-17-1.svg)

Las capas muestran que cada borde tiene un papel distinto. Lo que sostiene la figura es que el texto vive en la zona interior y los fondos llegan hasta la exterior. No representa el pliegue del lomo ni las zonas de una tapa dura, que requieren la plantilla del taller.

Las **marcas de corte** son líneas fuera de la página que señalan dónde cortar. Algunos talleres las quieren y otros las rechazan. Si se incluyen, deben quedar fuera del sangrado.

En el interior, lo habitual es entregar páginas sueltas en orden, no pliegos enfrentados: la imposición la hace la imprenta. En libros encuadernados sin costura, el sangrado del lado del lomo puede tratarse de forma especial; pregunta.

### El tamaño que se ve y el tamaño que es

Un truco sencillo para comprobar el formato es abrir las propiedades de la página en el visor, que suele informar su medida. Atención: según el visor puede mostrar el lienzo con sangrado o el corte. Compara la cifra con lo que esperas en cada caso. Para un libro de 140 por 210 con 3 milímetros de sangrado en los cuatro lados, el lienzo mide 146 por 216.

Si la cifra es la de un folio, el problema está en el ajuste del documento o en haber exportado a través de una impresora virtual, que coloca la página dentro del tamaño de papel configurado. Exporta con la función propia del programa, no imprimiendo a PDF, salvo que no haya otra vía y hayas definido un tamaño de papel exacto. Y nunca actives «ajustar a la página», que escala el contenido y altera cuerpo y márgenes.

Comprueba también que todas las páginas midan lo mismo. Una portada importada de otro documento, con unas décimas de diferencia, puede bloquear el proceso o quedar mal centrada.

### Fuentes

**Incrustar** una fuente es incluirla en el archivo. Se puede incrustar entera o solo los caracteres usados, lo que se llama subconjunto y es habitual. Si no se incrusta, el equipo que abra el archivo la sustituirá por otra, con letras de otro ancho: las líneas cambian, las páginas se desplazan y algunos signos desaparecen.

Compruébalo en las propiedades del documento del visor, donde suele haber un apartado de fuentes que indica cuáles están incrustadas. Revisa también las que vienen dentro de gráficos importados, que son las que se escapan. Si una licencia impide incrustar, cambia de fuente. Convertir texto en trazados evita el problema de la sustitución a costa de perder texto seleccionable y calidad de representación en cuerpos pequeños; úsalo solo en casos como un rótulo de cubierta, y conserva una copia editable.

### Imágenes

Verifica la **resolución efectiva** de cada imagen, la que resulta a su tamaño en la página. Un preflight puede avisar de las que estén por debajo del umbral que elijas. Revisa también que la exportación no las **remuestree** a una resolución menor para reducir peso: muchos ajustes pensados para correo o web lo hacen sin preguntar. Y vigila la compresión, que en calidad baja produce halos alrededor de las letras de las capturas.

Una imagen enlazada que se movió de carpeta puede exportarse como su vista previa de baja calidad. Antes de exportar, comprueba que todos los enlaces estén presentes y actualizados.

### Color

La salida se declara mediante una **intención de salida**, el dato que dice para qué condición de impresión se preparó el archivo. Elige la que indique el taller. Comprueba que un interior en negro sea de verdad solo negro: es muy común que una imagen en grises o un texto pegado desde otro documento vaya en cuatro tintas. Eso puede encarecer la impresión, porque la página se cuenta como color, y emborronar el texto.

El panel de **vista previa de separaciones**, si tu programa lo tiene, muestra cada tinta por separado. Si al apagar el negro sigues viendo el texto, no es negro puro. También permite medir la cobertura total y localizar zonas que superen el máximo.

Las tintas directas no previstas, por ejemplo heredadas de un logotipo, deben convertirse o declararse. Un archivo con una quinta tinta inesperada puede generar una plancha más o un error.

### Transparencias, sobreimpresión y líneas finas

Las sombras, los degradados con desvanecido y los objetos semitransparentes son **transparencias**. Si la norma exige acoplarlas, el proceso puede producir líneas finísimas o convertir texto cercano en imagen; revisa esas zonas ampliadas.

**Sobreimprimir** significa que una tinta se imprime encima de otra sin vaciar lo que hay debajo. El negro suele sobreimprimirse para evitar filetes blancos; si un objeto blanco está marcado para sobreimprimir, desaparecerá. Es un error invisible en una vista normal y visible en la vista previa de sobreimpresión.

Las líneas demasiado finas, habituales en gráficos reducidos, pueden no imprimirse. Fija un grosor mínimo al preparar las figuras.

### Cuando el origen es un procesador de texto

Muchos libros se componen en procesadores de texto, y se pueden obtener buenos archivos si se conocen los límites. Define el tamaño de página final, márgenes simétricos y estilos; activa la incrustación de fuentes en las opciones de exportación; desactiva la compresión de imágenes, que algunos programas aplican por defecto al guardar el documento; y revisa que los encabezados de cada sección sean los previstos.

Lo que suele faltar es control del color, sangrado y conformidad PDF/X. Para un interior de texto en negro sin elementos al corte, puede que la imprenta o la plataforma acepte un PDF corriente con fuentes incrustadas: pregúntalo. Si exige PDF/X o hay fondos a sangre y color, hará falta otra herramienta o un profesional. Convertir un PDF ordinario a PDF/X con una utilidad puede funcionar, pero la conversión cambia colores y aplana elementos: revisa el resultado como un archivo nuevo, página por página.

### Exportar con método

Crea o importa un **ajuste de exportación** con los valores acordados y guárdalo con nombre. Así cada exportación es idéntica y no dependes de recordar diez casillas. Nombra los archivos con título breve, parte y versión: `viajes-interior-v3.pdf`. Evita nombres como «final» o «definitivo de verdad».

Exporta desde el original. No corrijas el PDF a mano salvo caso excepcional y acordado, porque el original quedará desactualizado y el siguiente envío recuperará el error.

### Preflight

La **comprobación previa** o *preflight* analiza el archivo contra un conjunto de reglas: conformidad, fuentes, resolución, color, tamaño de página, sangrado. Los programas profesionales de edición de PDF la incluyen, y algunos de maquetación tienen una verificación en vivo antes de exportar.

Un informe distingue errores y advertencias según el perfil elegido. No todo aviso bloquea: una imagen decorativa apenas bajo el umbral puede aceptarse, una fuente ausente no. Para cada aviso anota la decisión. Un informe en verde solo significa que pasaron las reglas que se comprobaron; si el perfil no mide la distancia del texto al corte, nadie la midió.

Completa con una **revisión visual** a toda página: recorre el PDF en miniaturas para ver páginas en blanco no previstas, imágenes ausentes o saltos extraños, y amplía aperturas, tablas y páginas con figuras. Comprueba el número total de páginas y que coincida con el usado para calcular el lomo.

![Secuencia de seis pasos: pedir especificaciones, preparar el documento, exportar, verificar con preflight, corregir en origen y entregar con nota](../../../assets/diagramas/clases/20-17-2.svg)

El flujo pone la corrección en el origen y devuelve a la exportación cada vez que algo falla. Sostiene que el PDF es un producto derivado, no el lugar donde se trabaja. Deja de aplicarse así cuando el original se ha perdido y solo queda el PDF; entonces cualquier retoque es delicado y conviene que lo haga un profesional.

### El archivo de cubierta

La cubierta es un solo documento con contracubierta, lomo y frente, más solapas si las hay, del tamaño exacto de la plantilla. No la entregues como tres archivos salvo que se pida. Oculta o elimina las guías de la plantilla antes de exportar: imprimir la plantilla rosa de la plataforma encima de la cubierta es un error real y fácil de cometer. Revisa el código de barras a tamaño real y que el texto del lomo esté centrado en el ancho definitivo.

### Qué hacer cuando rechazan el archivo

Un rechazo es información. Pide el mensaje exacto y la página afectada. Reproduce el problema en tu equipo antes de cambiar nada: si no lo ves, es que tu comprobación mide otra cosa, y conviene ajustar la herramienta o preguntar cómo lo detectaron. Corrige solo lo señalado y lo que dependa de ello, exporta una versión nueva y vuelve a pasar la lista completa, porque un cambio de ajuste para resolver un aviso puede crear otro.

Si la imprenta ofrece arreglarlo por su cuenta, pregunta qué modificará, cuánto cuesta y si te enviará el archivo resultante para aprobarlo. Aceptar un arreglo sin verlo es firmar a ciegas. Anota en el informe quién hizo cada cambio, porque en la siguiente reimpresión tu original seguirá conteniendo el fallo si no lo corriges también allí.

### Proteger y entregar

No pongas contraseña ni restricciones: impiden procesar el archivo y la norma no las admite. Elimina comentarios y anotaciones. Acompaña la entrega con una nota: nombres de archivo, número de páginas, formato, papel, acabado, norma usada, pendientes y persona de contacto. Di expresamente qué versión sustituye a cuál.

Guarda lo enviado sin modificarlo. Cuando la imprenta pida un cambio, genera una versión nueva; no sobrescribas.

### Construir tu propia lista de control

El preflight automático y tu revisión visual se complementan mejor si sabes de antemano qué comprueba cada uno. Divide la lista en tres grupos. **Lo que mide la máquina:** fuentes, tamaño de página, resolución, color, transparencias, conformidad. **Lo que solo ves tú:** que la imagen sea la correcta, que el título del lomo sea el actual, que no queden guías o notas visibles, que una tabla no se haya partido de forma absurda. **Lo que solo sabe alguien externo:** el grosor real del papel, el máximo de tinta, el múltiplo de páginas.

Para cada control anota cómo se hace y qué resultado se acepta. «Revisar fuentes» no es un control completo; «abrir propiedades, apartado de fuentes, todas deben figurar como incrustadas» sí lo es. Una lista escrita así puede ejecutarla otra persona y da el mismo resultado, que es lo que la convierte en prueba y no en opinión.

Revisa la lista después de cada proyecto. Cada fallo que se escapó merece una línea nueva; cada control que nunca detectó nada y no responde a un riesgo real puede fusionarse con otro. Si la lista crece sin límite, se acaba marcando sin mirar, que es peor que tener pocas preguntas bien elegidas.

### Orden de las comprobaciones

El orden ahorra trabajo. Primero lo que, si falla, obliga a rehacer la maqueta: formato, márgenes, número de páginas. Después lo que obliga a sustituir materiales: fuentes e imágenes. Luego color y transparencias, que se resuelven con ajustes. Al final, los detalles visuales. Si empiezas por retocar un aviso de color y después descubres que el formato era otro, habrás trabajado dos veces.

Deja además un margen entre la última exportación y el envío. Exportar de madrugada y mandar sin abrir es la receta de los errores que más avergüenzan. Abre el archivo que vas a enviar, el mismo, no uno parecido de la carpeta, y mira al menos la primera página, la página de derechos, una apertura, la última y la cubierta. Cinco minutos bastan y han evitado muchas reimpresiones.

## Ejemplo guiado

Volvamos al archivo ficticio de Elena.

### Paso 1: especificación

Obtiene de la imprenta: corte 140 por 210, sangrado de 3 milímetros, PDF/X-4, un perfil de salida indicado para su papel, resolución de 300 ppp en fotos, interior en negro, páginas sueltas sin marcas y cubierta en archivo aparte según plantilla.

### Paso 2: preparar

Crea el documento al tamaño final, pasa el texto con estilos, sustituye una fuente cuya licencia no permitía incrustación, pide los originales de cuatro fotos, convierte el interior a grises y extiende hasta el sangrado las dos ilustraciones a toda página.

### Paso 3: exportar

Guarda el ajuste como «imprenta-viajes» y exporta `viajes-interior-v1.pdf`.

### Paso 4: verificar

| Hallazgo | Gravedad | Corrección |
| --- | --- | --- |
| Página 34 con texto en cuatro tintas | Error | Aplicar negro puro al estilo pegado |
| Mapa a 180 ppp | Error | Sustituir por el vectorial |
| Viñeta a 260 ppp | Aviso | Aceptada: decorativa y pequeña |
| 161 páginas | Aviso | Ajustar a lo que admite la imprenta |
| Folio a 2 mm del corte en una página | Visual | Corregir la maestra |

El último no lo detectó el programa: apareció en la revisión visual.

### Paso 5: segunda vuelta

Exporta la versión 2. El total queda en 160 páginas tras ajustar una blanca. Recalcula el lomo con el grosor confirmado, ajusta la cubierta, oculta la plantilla y exporta. Comprueba fuentes en ambos archivos.

### Paso 6: entrega

Escribe la nota:

> Adjunto interior v2, 160 páginas, y cubierta v2, lomo calculado con el grosor que me confirmaron. PDF/X-4 con el perfil indicado. Sin marcas. La viñeta de la página 12 está algo por debajo de 300 ppp y la acepto. Sustituyen a cualquier envío anterior.

El texto es ficticio; el formato de la nota sirve como modelo.

### Antes y después

Antes: un PDF de oficina en tamaño carta que se veía bien. Después: dos archivos del tamaño correcto, con fuentes dentro, color controlado, un informe y una nota. La diferencia no está en el aspecto en pantalla, sino en lo que el taller puede asumir sin preguntar.

### Segundo caso: la cubierta que falló por poco

Nicolás Duarte, ficticio, entrega una cubierta que pasa el preflight y es devuelta. El fondo llega justo al corte, sin sangrado, porque él amplió el lienzo pero no la imagen. Además el lomo se calculó con 200 páginas y el interior final tiene 232. El programa no podía saber ninguna de las dos cosas tal como estaba configurado. Nicolás añade a su lista dos controles humanos: mirar el borde del sangrado en cada lado y comparar las páginas del interior con las usadas en la plantilla.

### Preguntas frecuentes

**¿Puedo enviar el archivo del programa en lugar del PDF?** Algunos talleres lo aceptan, pero entonces necesitan fuentes, imágenes enlazadas y la misma versión del programa, y el control pasa a sus manos. El PDF preparado es la entrega habitual.

**¿Cuánto debe pesar un PDF de imprenta?** No hay una cifra correcta. Depende de las imágenes. Un interior con fotografías puede pesar cientos de megas. Si la plataforma impone un límite, reduce con criterio, sin bajar de la resolución necesaria, y revisa después.

**¿Necesito PDF/X para una tirada corta digital?** Depende del proveedor. Muchos aceptan PDF corriente bien preparado. Las comprobaciones de fondo, fuentes, tamaño, sangrado y resolución, valen en cualquier caso.

**¿Sirve abrir el PDF en el móvil para revisarlo?** Sirve para detectar ausencias groseras. No muestra separaciones, sobreimpresión ni cajas, y algunos visores sustituyen o suavizan contenido.

Un matiz sobre las versiones: conserva junto a cada PDF enviado una copia del documento de maquetación en el estado que lo generó, con sus enlaces y la lista de fuentes usadas. Si meses después hay que corregir una línea, partirás exactamente de lo que se imprimió y no de un archivo que siguió cambiando. Muchos programas tienen una función para empaquetar el documento con sus recursos; respeta las condiciones de las licencias al hacerlo y no compartas el paquete como si las fuentes fueran tuyas.

## Práctica

**Materiales:** tu interior y tu cubierta, un programa de maquetación o procesador con exportación a PDF, un visor con propiedades de documento y, si es posible, una herramienta de preflight. **Tiempo estimado:** dos horas y media.

1. **Especificación (20 minutos).** Escribe en una tabla los requisitos de una imprenta o plataforma, con fecha de consulta. Marca lo que no encuentres.
2. **Preparación (35 minutos).** Ajusta tamaño, sangrado, enlaces, fuentes y color.
3. **Exportación (15 minutos).** Guarda el ajuste y exporta la versión 1.
4. **Verificación técnica (30 minutos).** Revisa fuentes, tamaño de página, resolución y color; ejecuta preflight si lo tienes.
5. **Revisión visual (25 minutos).** Miniaturas y ampliación de casos difíciles.
6. **Corrección e informe (25 minutos).** Corrige en origen, exporta la versión 2 y redacta el informe y la nota.

Entrega `interior-imprenta.pdf`, `cubierta-imprenta.pdf`, `informe-preflight.md` y `nota-entrega.md`. Si no alcanzaste la conformidad PDF/X, dilo así; no lo nombres como tal.

## Ejercicios

### Ejercicio 1: conforme no es correcto

Enumera cuatro errores que un PDF/X conforme puede contener.

**Criterio de aceptación:** son de contenido o diseño, no de formato.

**Solución comentada:** una errata, un ISBN equivocado, el lomo mal calculado, texto pegado al corte.

### Ejercicio 2: medidas

Para un corte de 150 por 230 y sangrado de 3 en los cuatro lados, ¿cuánto mide la página con sangrado?

**Criterio de aceptación:** ambas dimensiones.

**Pista:** el sangrado se suma dos veces en cada eje. Resultan 156 por 236.

### Ejercicio 3: diagnóstico

Al abrir el PDF en otro equipo las líneas cambian. Explica la causa probable y la comprobación.

**Criterio de aceptación:** fuente no incrustada y dónde mirarlo.

**Solución comentada:** revisar las propiedades del documento, apartado de fuentes, y volver a exportar incrustando.

### Ejercicio 4: el interior en color

La imprenta dice que tu interior de solo texto tiene 12 páginas en color. Describe cómo las localizas.

**Criterio de aceptación:** menciona separaciones o un informe por página y la corrección en origen.

**Pista:** apaga el negro en la vista de separaciones y mira qué queda.

### Ejercicio 5: aviso o error

Clasifica y decide: comentario olvidado, imagen a 296 ppp, fuente ausente, objeto blanco sobreimpreso.

**Criterio de aceptación:** cada uno con decisión razonada.

**Solución comentada:** fuente ausente y blanco sobreimpreso bloquean; el comentario se elimina; 296 ppp se acepta.

### Ejercicio 6: la nota

Redacta la nota de entrega de tu libro.

**Criterio de aceptación:** otra persona identifica qué imprimir y con qué características sin preguntarte.

**Pista:** incluye versión, páginas, formato, papel y pendientes.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Página de tamaño equivocado | Se diseñó en folio y se redujo | Documento al tamaño de corte |
| Filete blanco en el borde | Sangrado sin extender el fondo | Ampliar objetos hasta el sangrado |
| Letra sustituida | Fuente no incrustada | Incrustar o cambiar de fuente |
| Fotos blandas | Remuestreo al exportar | Usar ajuste de imprenta, no de web |
| Interior cobrado como color | Elementos en cuatro tintas | Negro puro y grises reales |
| Plantilla impresa en la cubierta | No se ocultaron las guías | Ocultar la capa antes de exportar |
| Vuelve un error ya corregido | Se retocó el PDF y no el original | Corregir siempre en origen |

El error más costoso es el lomo calculado antes de cerrar las páginas. El más frecuente, exportar con el ajuste por defecto.

Vigila también el fallo de método que consiste en corregir todos los avisos sin entenderlos, usando las reparaciones automáticas del programa de PDF. Algunas cambian colores, convierten texto en trazados o aplanan páginas enteras. Si aplicas una, compara antes y después con las páginas afectadas ampliadas, y anótala. Preferir la corrección en el original sigue siendo la regla, porque allí ves qué estás cambiando y por qué.

## Autoevaluación

1. ¿Qué es PDF/X?

<details><summary>Respuesta</summary>

Una familia de normas ISO que restringe el PDF para intercambiar contenido destinado a imprimir de forma fiable.

</details>

2. ¿Un PDF/X garantiza un libro sin errores?

<details><summary>Respuesta</summary>

No. Controla requisitos técnicos; no revisa contenido, diseño ni datos.

</details>

3. ¿Qué diferencia principal hay entre X-1a y X-4?

<details><summary>Respuesta</summary>

X-1a se limita a CMYK y tintas directas sin transparencias vivas; X-4 admite color gestionado y transparencias.

</details>

4. ¿Para qué sirve la caja de corte?

<details><summary>Respuesta</summary>

Declara el tamaño final de la página.

</details>

5. ¿Qué es un subconjunto de fuente?

<details><summary>Respuesta</summary>

La incrustación solo de los caracteres utilizados.

</details>

6. ¿Cómo detectas que un negro no es puro?

<details><summary>Respuesta</summary>

Con la vista de separaciones: aparece en tintas distintas de la negra.

</details>

7. ¿Qué significa un preflight sin errores?

<details><summary>Respuesta</summary>

Que el archivo cumple las reglas comprobadas por ese perfil, y nada más.

</details>

8. ¿Por qué no sobrescribir un archivo enviado?

<details><summary>Respuesta</summary>

Porque se pierde la referencia de qué recibió la imprenta y con qué se compara un problema.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| PDF/X | PDF/X | Subconjunto normalizado de PDF para artes gráficas |
| Caja de corte | TrimBox | Tamaño final de la página |
| Caja de sangrado | BleedBox | Límite de lo que se imprime más allá del corte |
| Incrustación | embedding | Inclusión de la fuente dentro del archivo |
| Acoplado | flattening | Conversión de transparencias en elementos opacos |
| Intención de salida | output intent | Condición de impresión declarada en el archivo |
| Sobreimpresión | overprint | Impresión de una tinta sobre otra sin vaciado |
| Comprobación previa | preflight | Análisis del archivo contra reglas antes de producir |
| Remuestreo | resampling | Cambio del número de píxeles de una imagen |
| Marcas de corte | crop marks | Líneas que señalan dónde cortar |

## Evidencia y criterio de aceptación

**Artefacto:** PDF de interior y de cubierta con `informe-preflight.md`.

Lista de verificación:

- La especificación usada está escrita y fechada.
- Tamaño de corte y sangrado coinciden con ella.
- Todas las fuentes están incrustadas.
- Las imágenes cumplen la resolución o la excepción está justificada.
- El color corresponde a lo pedido.
- El lomo usa el número final de páginas.
- Hay revisión visual, versión y nota de entrega.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | PDF exportado por defecto, sin comprobar |
| Suficiente | Archivos según especificación, con informe de lo verificado |
| Sólido | Además ajuste guardado, decisiones por cada aviso y límites declarados |

Junto a la lista, escribe siempre una línea final de alcance: «No se comprobó lo siguiente». Puede incluir la cobertura de tinta, la conformidad formal o las cajas de página, según tus herramientas. Esa línea no resta valor al trabajo; permite que quien recibe el archivo sepa dónde mirar y evita que un silencio se interprete como una garantía.

## Límites

No se enseña un programa concreto ni preimpresión avanzada, imposición o flujos de taller. Los acabados especiales requieren archivos auxiliares que define cada imprenta. Las normas se revisan y las especificaciones comerciales cambian; verifica la vigencia.

### Accesibilidad

El PDF de imprenta no es un PDF accesible. La accesibilidad de la versión digital pide estructura etiquetada, orden de lectura y texto alternativo, y se trata en Archivos digitales: EPUB y PDF. No reutilices sin revisar.

### Uso de IA

Un asistente puede ayudarte a entender un aviso o a preparar una lista. No ha abierto tu archivo salvo que se lo entregues, y un manuscrito inédito no debe subirse a servicios sin valorar sus condiciones. Verifica sus explicaciones con la documentación del programa.

### Derechos y ética

Incrustar una fuente y entregar una imagen requieren licencias que lo permitan. No declares conforme un archivo que no has verificado.

## Fuentes

- Organización Internacional de Normalización, serie ISO 15930 (PDF/X). Qué respalda: definición y variantes de PDF/X. (oficial; ficha confirmada: https://doi.org/10.3403/bsiso15930; consultada el 2026-12-25; contenido no consultado)
- Organización Internacional de Normalización, ISO 32000 (PDF). Qué respalda: estructura del formato y cajas de página. (sin confirmar)
- Ghent Workgroup, especificaciones de preflight para artes gráficas. Qué respalda: criterios de verificación previa. (verificada: https://gwg.org/; consultada el 2026-12-25)
- PDF Association, materiales sobre PDF y sus subconjuntos normalizados. Qué respalda: relación entre PDF y normas derivadas. (sin confirmar)
- Helmut Kipphan, *Handbook of Print Media*. Qué respalda: preimpresión, imposición y producción. (ficha confirmada: http://catalogue.bnf.fr/ark:/12148/cb377597329; consultada el 2026-12-25; contenido no consultado)
- International Color Consortium, especificación de perfiles ICC. Qué respalda: perfiles e intención de salida. (oficial; verificada: https://www.color.org/icc_specs2/; consultada el 2026-12-25)

## Conexiones y siguiente paso

Esta clase aplica lo decidido en Maquetación: mancha, márgenes y retícula, Ilustraciones, figuras y permisos y Pruebas de color y ploteado. Los archivos y el informe entran en el Dossier de producción y se comprueban de nuevo en la Lista de verificación final antes de publicar.

Ya tienes el libro de papel listo para producir. El mismo contenido puede leerse en pantalla, pero con reglas distintas. Es el asunto de Archivos digitales: EPUB y PDF.

---

<div align="center">

**[← Clase 20.16](../../20/16/README.md) · [📘 Bloque 20](../../../partes/20-construccion-integral-de-un-libro.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 20.18 →](../../20/18/README.md)**

[⏮ Bloque 19](../../../partes/19-correccion-y-edicion-profesional.md) · [Bloque 21 ⏭](../../../partes/21-editorial-tradicional-y-cargos.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
