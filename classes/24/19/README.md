<div align="center">

# 📗 Clase 24.19 — Territorios e idiomas

**Bloque 24 · Autopublicación y plataformas online · clase 19 de 25**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 24.18](../../24/18/README.md) · [📘 Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.20 →](../../24/20/README.md)**

[⏮ Bloque 23](../../../partes/23-premios-literarios-certamenes-internacionales-y-oportunidade.md) · [Bloque 25 ⏭](../../../partes/25-software-y-produccion-editorial.md)

</div>

---

**Roles que más usan esta parte:** [Autor/a independiente (autopublicado)](../../../roles/autor-independiente.md) · [Publisher y fundador/a de microeditorial](../../../roles/publisher-microeditor.md)

## Antes de empezar

Vienes de Pruebas físicas y QA con un libro que ya resiste la mirada de cerca. En Apple Books, Kobo y Google Play Books viste que cada tienda deja marcar países y fijar precios por moneda, y en Precio, impresión y regalías aprendiste a calcular lo que queda de cada venta. Ahora juntas todo con una pregunta: dónde se vende el libro y en qué lengua.

Usaremos dos palabras con precisión. **Territorio** es el país o conjunto de países donde se autoriza la explotación. **Idioma** es la lengua de la edición. No son lo mismo: un libro en español puede venderse en Japón, y una traducción al portugués puede estar autorizada solo para Brasil.

El caso conductor es inventado. Javier Quispe, que vive en Perú, ha escrito una guía sobre reparación de instrumentos de cuerda. Hace dos años firmó un contrato que cedía a una editorial de España la edición impresa para ese país. Ahora quiere vender el ebook en toda Latinoamérica y en España, y un lutier brasileño le propone traducirlo.

Vas a producir `mapa-territorios.md`: un mapa de territorios e idiomas con los derechos disponibles, el canal de cada región y los precios.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Separar derechos territoriales, derechos de idioma y disponibilidad técnica de una tienda.
2. Leer una cesión previa para identificar qué puedes vender y qué no, y qué debes consultar.
3. Fijar precios por moneda con un criterio explícito y revisar normas que afecten al precio.
4. Decidir entre una sola edición en español, una adaptación de variedad o una traducción.
5. Declarar correctamente idioma y variedad en el archivo y en la ficha.
6. Distinguir lo que cubre una traducción autorizada y qué debe acordarse con quien traduce.
7. Construir un mapa revisable con fechas y responsables.

## Por qué importa

Las tiendas ofrecen marcar «todos los territorios» con una casilla. Es cómodo y puede ser incorrecto. Si cediste derechos en un país, vender allí puede incumplir un contrato, aunque la tienda no lo impida. La plataforma no conoce tus acuerdos: confía en lo que declaras.

En sentido contrario, muchos libros quedan sin vender en lugares donde habría lectores porque nadie revisó la lista, porque el precio resultante de una conversión es desproporcionado o porque la ficha usa palabras que allí no se buscan.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Derechos territoriales | Autorización de venta por país | Vender fuera de ellos puede incumplir un contrato |
| Derechos de idioma | La traducción requiere permiso | Una lengua puede estar cedida y otra libre |
| Tiendas por país | Cada tienda opera en ciertos mercados | Marcar un país no garantiza presencia |
| Moneda y precio | Conversión o precio fijado a mano | Afecta acceso y margen |
| Normas locales | Precio fijo, impuestos, contenido | Obligan aunque publiques desde fuera |
| Variedad | Vocabulario, trato y convenciones | Cambia la comprensión y la búsqueda |

## La idea, paso a paso

### El derecho va por delante de la tienda

Quien crea una obra tiene, según la ley aplicable, derechos sobre su explotación, entre ellos reproducirla, distribuirla, comunicarla y autorizar traducciones. Puede autorizar a otros por partes: un formato, una lengua, un territorio, un plazo, con exclusividad o sin ella. Esa divisibilidad es la base de todo el mercado internacional de derechos.

Por eso, antes de preguntar «¿la tienda vende en Chile?», pregunta «¿puedo autorizar la venta en Chile de esta edición en este formato?». La respuesta está en tus contratos.

El Convenio de Berna establece una base internacional de protección entre los países adheridos, incluido el derecho exclusivo del autor a autorizar la traducción. No unifica las leyes: plazos, excepciones y formas de contratar varían. No es asesoría legal; para una duda concreta, acude a un profesional o a la entidad competente de tu país.

![Capas anidadas que van desde tener el derecho hasta que la tienda exista, el precio funcione y el lector pueda entender el libro](../../../assets/diagramas/clases/24-19-1.svg)

La figura coloca las condiciones en capas. En el fondo está el derecho: sin él, nada de lo demás autoriza la venta. Encima, que exista un canal; después, las condiciones locales; en el centro, que un lector entienda y encuentre el libro. La conclusión es que una tienda disponible no prueba que puedas vender y que un derecho disponible no produce ventas. La figura no indica cómo resolver conflictos entre leyes de distintos países, que puede ser asunto complejo.

### Leer un contrato ya firmado

Busca en cada contrato cinco datos. **Qué obra** y qué versiones. **Qué formatos**: impreso, digital, audio. **Qué lenguas**. **Qué territorios**, y si la cesión es exclusiva allí. **Cuánto dura** y cómo termina o revierte.

En el caso de Javier, el contrato dice (texto inventado):

> «El autor cede a la editorial, con carácter exclusivo, la edición impresa en lengua castellana para su venta en España durante cinco años.»

De ahí se sigue que el impreso en España está comprometido. El ebook no se menciona, lo que sugiere que no fue cedido, pero conviene mirar todo el contrato: otra cláusula puede prohibir ediciones «competidoras» o dar a la editorial una opción preferente sobre el formato digital. Tampoco se menciona el portugués. Antes de actuar, Javier debería escribir a la editorial y pedir confirmación por escrito.

Observa también lo que la cláusula no resuelve: ¿puede un lector en España comprar el impreso publicado por Javier a través de una tienda extranjera que envía allí? La exclusividad territorial suele pensarse para impedir precisamente eso. Si activas impresión bajo demanda con distribución mundial, debes excluir España de ese formato cuando la herramienta lo permita, y comprobar que el canal respeta la exclusión.

Si no hay contrato pero sí colaboradores (ilustradora, fotógrafo, traductora), revisa lo que autorizaron. Una licencia de una imagen puede estar limitada a una tirada, un país o un formato. El territorio del libro entero queda limitado por su elemento más restringido.

### Escribir para pedir una confirmación

Cuando el contrato deja dudas, la consulta escrita es tu herramienta. Debe citar la cláusula, describir exactamente lo que quieres hacer y pedir una respuesta a preguntas cerradas. Un modelo ficticio:

> Estimados: según la cláusula tercera de nuestro contrato, cedí la edición impresa en castellano para España. Quiero publicar por mi cuenta el libro electrónico en castellano, con venta mundial, España incluida, y una edición impresa que excluiría España. ¿Confirman que el contrato no les cede el formato electrónico ni les da preferencia sobre él? ¿Consideran que alguna de estas publicaciones compite con la suya? Les agradeceré respuesta antes de tal fecha.

Fijar una fecha ordena tu calendario, pero no convierte el silencio en permiso, salvo que el contrato lo diga expresamente. Guarda el envío y la respuesta junto al contrato. Una llamada amable ayuda a la relación y conviene confirmarla después por escrito con un resumen.

Puede que la respuesta sea negativa o que pidan condiciones: publicar el ebook después de cierta fecha, o no rebajar su precio por debajo de un umbral. Negociar es posible. Lo que no conviene es publicar primero y explicar después.

### Territorios abiertos, exclusivos y vacíos

Los contratos de edición en lenguas compartidas a menudo distinguen territorios **exclusivos** (solo una parte vende allí), **no exclusivos** o abiertos (varias pueden vender ediciones distintas) y **excluidos**. Con el español, que se habla en muchos países, ese reparto importa: dos ediciones de una misma obra podrían coexistir en un país abierto y competir.

Lleva una tabla por formato y lengua con una fila por país o región y tres estados: disponible, comprometido, por confirmar. «Por confirmar» es un estado legítimo y obliga a no vender allí hasta aclararlo, si el riesgo lo justifica.

### Vender derechos en lugar de explotar tú

No todo territorio o lengua tienes que atenderlo por tu cuenta. Otra vía es **ceder o licenciar** a una editorial local: ella edita, produce, distribuye y vende, y tú recibes lo acordado, a menudo un anticipo a cuenta de regalías y después un porcentaje. Pierdes control y parte del ingreso; ganas conocimiento del mercado, librerías y trabajo que no tendrías que hacer.

Para una autora sola, licenciar la edición en papel de un país lejano suele ser más realista que intentar colocar ejemplares desde fuera. Antes de publicar en digital en todo el mundo, piensa si eso reduce el atractivo de tu obra para un editor local: algunos pedirán exclusividad en su territorio para todos los formatos. No hay respuesta única; la decisión depende de si hay un interés concreto o solo una posibilidad remota.

Desconfía de quien ofrece «vender tus derechos internacionales» a cambio de un pago elevado por adelantado sin mostrar a qué editores llega ni qué ha colocado. Una agencia de derechos seria suele explicar su comisión y su forma de trabajo.

### Tiendas por país y entrega real

Que una plataforma distribuya «internacionalmente» no significa que tenga tienda local, moneda local ni medios de pago cómodos en cada país. En algunos lugares el lector compra en una tienda de otro país, paga en otra moneda y puede añadir comisiones de su banco. En otros no puede comprar.

En papel, además, la impresión bajo demanda solo es tan cercana como sus centros de impresión y sus acuerdos. Un ejemplar enviado desde otro continente tarda semanas y el porte puede costar más que el libro. Para países donde tienes lectores pero no hay una buena vía, considera una tirada local, un acuerdo con una librería o la edición digital.

La forma más fiable de comprobarlo es pedir a alguien que viva allí que busque el libro y mire el precio final, incluidos impuestos y envío. Si no conoces a nadie, anota que la disponibilidad no está verificada.

### Precios regionales

Las plataformas suelen permitir fijar un precio por moneda o convertir desde un precio base. La conversión automática produce cifras que no consideran el poder adquisitivo ni las costumbres de precio de cada mercado.

Un criterio razonable combina tres preguntas. ¿Cuánto cuestan libros comparables en esa tienda y esa moneda? Míralo en la propia tienda, con fecha. ¿Cuánto te queda tras comisiones e impuestos? ¿Puedes sostener ese precio sin contradecir condiciones de otros canales?

**Ejemplo ficticio.** Javier fija 9,00 en una moneda de referencia. La conversión da en un país una cifra que equivale a varias veces el precio de guías comparables. Decide fijar manualmente un precio menor allí y acepta un margen más bajo. En otro país, la conversión queda por debajo de lo habitual y la sube ligeramente. Anota ambas decisiones y la fecha.

Los precios distintos tienen efectos: un lector puede notar la diferencia y, en algunos formatos, comprar donde es más barato. Además, ciertas condiciones de plataforma exigen que no ofrezcas el libro más barato en otra tienda. Define si la regla se aplica por moneda y revisa que tu esquema no la incumpla.

Con monedas inestables, el precio fijado envejece rápido. Programa una revisión.

### Calcular lo que queda por región

El mismo libro deja cantidades distintas según el país, porque cambian el impuesto incluido en el precio, la moneda, la comisión y a veces el costo de impresión. Antes de fijar la lista de precios, calcula para cada mercado principal. Todas las cifras son ficticias.

País A: precio al público 10,00 con un impuesto incluido del 10 por ciento sobre la base. La base es 9,09. La tienda entrega el 70 por ciento de la base: 6,36. País B: precio equivalente a 6,00 en tu moneda de referencia, con impuesto del 20 por ciento; la base es 5,00 y te quedan 3,50. Con los mismos porcentajes, una venta en B te deja poco más de la mitad que una en A.

¿Es un problema? No necesariamente. Si en B el precio más bajo permite que el libro se compre, 3,50 es mejor que cero. La decisión es de acceso y de estrategia, y conviene tomarla sabiendo las cifras. Recuerda que algunas tiendas aplican porcentajes distintos según el precio o el país, así que no copies el porcentaje de un mercado a otro sin comprobarlo.

En los informes, las ventas aparecerán en varias monedas. Registra el importe original y el convertido, con la fecha de conversión. Así puedes distinguir una caída de ventas de una caída del tipo de cambio.

### Normas locales que te alcanzan

Varios países tienen leyes de **precio fijo** del libro, por las que quien publica o importa fija un precio de venta al público que los vendedores deben respetar, con márgenes de descuento regulados. España, Francia, Alemania, Argentina y México son ejemplos de países con normas de este tipo, con diferencias importantes entre ellas, por ejemplo respecto del libro digital. Comprueba el texto vigente.

Hay además impuestos al consumo, que las plataformas suelen recaudar en el precio según el país del comprador, y cuyo tratamiento afecta lo que recibes. Existen depósitos legales, obligaciones de accesibilidad (en la Unión Europea, la directiva conocida como Acta Europea de Accesibilidad alcanza a los libros electrónicos, con plazos y excepciones que conviene revisar) y límites de contenido que difieren. Publicar desde otro país no te exime necesariamente. Depende de la ley aplicable; no es asesoría legal.

### Español: una lengua, muchas variedades

La clase Variedades del español: Chile, Latinoamérica, España trabajó este punto. Aquí la decisión es editorial y comercial. Las variedades difieren en léxico, en formas de trato (tú, vos, usted; vosotros o ustedes), en usos verbales y en referencias culturales. La mayoría de los lectores lee sin dificultad textos de otras variedades cuando son claros; la molestia aparece sobre todo en textos instructivos, en diálogos y en materiales infantiles.

En una guía práctica como la de Javier, el problema es concreto: nombres de herramientas y materiales que cambian de un país a otro. Una solución es elegir un término principal y dar el equivalente la primera vez y en un glosario. No necesitas cinco ediciones; necesitas que nadie compre el adhesivo equivocado.

**Contraejemplo.** Sustituir mecánicamente palabras en todo el libro para «neutralizarlo». El resultado puede sonar a ningún sitio, romper citas y alterar nombres propios. La neutralidad absoluta no existe; la claridad sí.

### Convenciones que no son de vocabulario

Adaptar no es solo cambiar palabras. Hay convenciones que confunden más que un término: las **unidades de medida**, la escritura de decimales (con coma o con punto), el formato de las fechas, la moneda de los ejemplos, los números de emergencia, los nombres de normas y de organismos, el calendario escolar y las estaciones del año, que se invierten entre hemisferios.

En una guía de reparación, una medida en pulgadas sin equivalente puede arruinar un instrumento. En un libro de huerta, «sembrar en primavera» es verdad en todas partes y «sembrar en septiembre» no. La solución suele ser escribir de forma que no dependa del lugar (la estación y no el mes, las dos unidades cuando importa) y advertir al comienzo qué convenciones usas.

Las referencias culturales en narrativa piden otro criterio. Un nombre de calle o una comida forman parte del mundo del libro; explicarlos todos lo aplana. Deja lo que el contexto aclara y revisa solo lo que puede llevar a entender lo contrario de lo que quieres decir, incluidas palabras corrientes en un país y ofensivas en otro. Para eso no basta un diccionario: pide a un lector de ese lugar que marque lo que le chirría.

### Adaptar o traducir

![Comparación entre publicar la misma edición, adaptar la variedad de la lengua y traducir, según coste, control y derechos](../../../assets/diagramas/clases/24-19-3.svg)

La comparación ordena tres maneras de llegar a otro público. La misma edición cuesta menos y conserva un solo archivo. La adaptación crea una edición distinta que hay que corregir, identificar y mantener. La traducción crea un texto nuevo en otra lengua, obra derivada que requiere autorización. La figura no dice cuál rinde más; eso depende de la demanda y de quién haga el trabajo.

Una **traducción** la hace una persona que, por lo general, adquiere derechos sobre su texto. Por eso necesitas un contrato que diga: qué obra, a qué lengua, para qué territorios y formatos, por cuánto tiempo, qué se paga (tarifa, porcentaje o ambos), cómo figura el nombre de quien traduce, quién corrige y aprueba, qué pasa si no se publica y cómo terminan las obligaciones. Si el acuerdo es por reparto de ingresos, define la base de cálculo y los informes.

La traducción automática no elimina estas preguntas y añade otras: calidad, declaración de uso según las reglas de cada plataforma y revisión por alguien que domine la lengua. Publicar en una lengua que no puedes leer sin revisor es publicar a ciegas.

### Identificadores, metadatos e idioma declarado

Cada traducción es una publicación distinta y necesita su propio ISBN por formato. Una adaptación de variedad que cambie el contenido de forma sustancial también se trata como edición distinta según las reglas de la agencia.

El idioma se declara en el archivo y en la ficha. En EPUB, el metadato de idioma y los atributos del contenido usan etiquetas estandarizadas (la norma de la IETF conocida como BCP 47), como `es` para español, `es-CL` para español de Chile o `pt-BR` para portugués de Brasil. Los lectores de pantalla usan esa información para elegir la voz y la pronunciación. Si un pasaje está en otra lengua, márcalo. Etiqueta la variedad solo cuando corresponda de verdad.

En la ficha, la descripción y las palabras clave deben usar las palabras con que buscan los lectores de cada mercado. Si una tienda admite una sola descripción para todos los países, incluye el término principal y su equivalente frecuente de forma natural, sin amontonar sinónimos. Indica quién tradujo: es un dato de la obra y una información que el lector agradece.

### Catálogo coherente entre lenguas

Cuando hay varias lenguas, conviene una tabla maestra: título por lengua, ISBN, traductor, territorios, precio, fecha y versión. Si corriges un error de fondo en el original, por ejemplo una medida equivocada, debes avisar a quien tradujo y actualizar las demás versiones. Sin esa tabla, los errores sobreviven en una lengua durante años.

### Un caso de catálogo

Imagina una microeditorial ficticia con seis títulos y dos lenguas. Sin tabla maestra, cada consulta obliga a buscar en correos: si el título tres puede venderse en Argentina, si la traducción del cinco ya venció, qué precio tiene el dos en euros. Con la tabla, una persona responde en un minuto.

Las columnas mínimas son: título, lengua, formato, identificador, contrato de origen, territorios permitidos, territorios excluidos, precio por moneda, fecha de vencimiento, fecha de aviso y responsable. Cada cambio se anota con fecha. La tabla no reemplaza los contratos; indica dónde mirar. Una vez al año alguien la contrasta con las fichas públicas, porque lo que se configuró puede no coincidir con lo que se acordó.

### Plazos, reversión y revisión

Los derechos cambian con el tiempo. La cesión de Javier dura cinco años; al terminar, España puede volver a estar disponible, pero quizá haya ejemplares en venta o un periodo de liquidación. Anota fechas de vencimiento y de aviso. Algunos contratos se renuevan solos si nadie avisa.

![Secuencia de cinco pasos para construir un mapa de territorios e idiomas partiendo de los contratos y terminando en precios por región](../../../assets/diagramas/clases/24-19-2.svg)

La secuencia pone los contratos al principio y los precios casi al final. Se ve que no tiene sentido decidir precios para territorios donde no puedes vender. Sostiene que el mapa es un resultado de varias comprobaciones, no una casilla. Deja de valer si la tratas como algo que se hace una vez: cada nuevo contrato, edición o canal obliga a recorrerla de nuevo.

### Verificar lo que quedó publicado

Configurar no es lo mismo que comprobar. Unos días después de publicar o de cambiar territorios, recorre las fichas. Mira, para cada formato, si aparece en los países previstos y si no aparece en los excluidos; qué precio final ve el comprador; qué idioma declara la ficha; si la descripción conserva tildes y signos; si quien tradujo figura donde corresponde. Las tiendas suelen permitir cambiar de país en el navegador solo de forma parcial, así que la prueba más fiable sigue siendo una persona en el lugar.

Si encuentras el libro donde no debe estar, actúa de inmediato: corrige la configuración, comprueba de nuevo pasado el plazo de propagación, guarda evidencia y, si hubo ventas en un territorio cedido a otro, informa a la parte afectada. Ocultarlo suele empeorar el conflicto. Puede haber copias en catálogos de terceros que se actualizan tarde; anota dónde aparecen y a quién pediste la retirada.

Haz esta verificación también con los libros antiguos. Los contratos vencen, las tiendas abren mercados nuevos y una configuración que incluía «todos los países disponibles» puede haberse extendido sola a lugares que no evaluaste.

Deja el resultado de cada verificación junto al mapa, con fecha, mercado revisado, lo que viste y quién lo miró. Cuando alguien pregunte si el libro estuvo disponible en cierto país, tendrás una respuesta basada en algo más que la memoria.

### Priorizar

No puedes atender todos los mercados. Ordena por indicios: mensajes y ventas, comunidad del tema, lengua, facilidad de entrega y coste de adaptación. Es legítimo vender «donde el derecho y la tienda lo permitan» sin más trabajo y concentrar el esfuerzo (precio ajustado, ficha cuidada, difusión) en dos o tres países.

## Ejemplo guiado

Datos ficticios.

**Antes.** Javier escribe: «Marco todos los países, dejo que la tienda convierta el precio y le digo al lutier que traduzca y vamos a medias».

**Paso 1: inventario.** Contrato con la editorial: impreso en castellano, España, exclusivo, cinco años. Fotografías: tomadas por una amiga que autorizó «el libro», sin decir formatos ni lenguas.

**Paso 2: consultas.** Escribe a la editorial sobre el ebook y la venta del impreso propio a lectores en España. Escribe a la fotógrafa para ampliar la autorización por escrito a ebook, mundial y traducciones.

**Paso 3: tabla.** 

| Formato y lengua | España | Latinoamérica | Brasil | Resto |
| --- | --- | --- | --- | --- |
| Impreso, español | Comprometido | Disponible | Disponible | Disponible |
| Ebook, español | Por confirmar | Disponible | Disponible | Disponible |
| Cualquier formato, portugués | Disponible | Disponible | Disponible | Disponible |

La fila del portugués dice «disponible» en cuanto a la editorial; queda condicionada a las fotografías y a lo que responda sobre ediciones competidoras.

**Paso 4: canales y precio.** Comprueba qué tiendas venden en los tres países donde tiene mensajes. Fija precios manuales en dos de ellos.

**Paso 5: variedad.** Mantiene una sola edición en español y añade un glosario de herramientas con equivalentes.

**Paso 6: traducción.** Propone al lutier un contrato con lengua portuguesa, territorio, formatos, cinco años, porcentaje sobre ingresos netos definidos, informes semestrales, revisión por un tercero lector de portugués y devolución de derechos si no se publica en dieciocho meses.

**Después.**

> Ebook en español: activo en todo territorio salvo España hasta respuesta escrita. Impreso propio: excluye España. Portugués: no se anuncia hasta firmar y tener permiso de fotografías. Revisión del mapa: cada seis meses y al vencer la cesión.

**Tres semanas después, en la ficción.** La editorial confirma por escrito que no tiene derechos sobre el ebook, pero pide que el impreso propio siga sin venderse en España. La fotógrafa autoriza ebook y traducciones, con su nombre en los créditos. Javier activa España para el ebook y actualiza la tabla: esa casilla pasa de «por confirmar» a «disponible», con la fecha y la referencia del correo. El lutier pide que el contrato incluya la posibilidad de imprimir pequeñas tiradas para talleres; lo acuerdan como formato adicional, con informe propio. Nada de esto se habría visto marcando la casilla mundial: cada permiso tenía un borde distinto.

### Segundo caso: la ficha que no se encontraba

Una autora inventada de un libro de recetas vende poco fuera de su país. Al revisar descubre que el título usa el nombre local de un ingrediente principal. No cambia el título, que es parte de su voz, pero añade en la descripción el nombre más extendido. Es una corrección pequeña, honesta y medible: puede observar si cambian las visitas, sin atribuirle con certeza cualquier venta nueva.

## Práctica

**Materiales:** contratos o autorizaciones propias (o los inventados del caso), hoja de cálculo, acceso a las tiendas.

**Tiempo estimado:** dos horas y media.

1. **Inventario (30 minutos).** En `derechos.md`, cada cesión o autorización: obra, formato, lengua, territorio, exclusividad, plazo. Incluye imágenes y colaboraciones.
2. **Territorios objetivo (20 minutos).** Entre tres y seis, con el indicio que los justifica.
3. **Canales (30 minutos).** Para cada territorio y formato, qué canal entrega y en qué moneda; marca lo no verificado.
4. **Precios (30 minutos).** Tres comparables por mercado principal, precio propuesto y lo que queda, con fecha.
5. **Lengua (20 minutos).** Decide edición única, adaptación o traducción; lista cinco términos con variación y cómo los resolverás.
6. **Mapa (20 minutos).** Reúne todo en `mapa-territorios.md`.

**Entregables:** `derechos.md`, la hoja de precios y `mapa-territorios.md`.

## Ejercicios

### 1. Lee la cláusula

«La editorial adquiere los derechos en lengua castellana para todo el mundo, en todos los formatos, por siete años.» ¿Puedes publicar tú el ebook en español en otro país? ¿Y una traducción al francés?

**Criterio de aceptación:** respondes ambas y señalas qué más leerías.

**Solución comentada:** con ese texto, el ebook en español está cedido en todo el mundo. El francés no aparece cedido, pero hay que revisar cláusulas sobre traducciones, opción preferente o ediciones competidoras. Se confirma por escrito.

### 2. Precio regional

Tres comparables ficticios cuestan 4,00, 5,00 y 5,50 en una moneda; la conversión de tu precio base da 11,00. Propón precio y justifica.

**Criterio de aceptación:** razonas con comparables, margen y condiciones de otros canales, sin prometer ventas.

**Pista:** puedes quedar algo por encima si tu libro ofrece más, pero escribe qué es ese «más» y cómo lo verá el lector.

### 3. Glosario de variación

Elige cinco términos de un texto tuyo que cambian entre países.

**Criterio de aceptación:** cada uno con término principal, equivalentes verificados con un hablante o una obra de referencia, y lugar donde se explican.

### 4. Contrato de traducción

Enumera los puntos que acordarías antes de que alguien empiece a traducir.

**Criterio de aceptación:** al menos nueve, incluidos crédito, pago, plazo, aprobación y qué ocurre si no se publica.

### 5. Exclusión de territorio

Describe cómo comprobarías que un formato no se vende en un país excluido.

**Criterio de aceptación:** configuración, verificación desde la mirada de un comprador y registro fechado.

### 6. Lo que queda por región

Precio al público de 12,00 con impuesto incluido del 20 por ciento sobre la base; la tienda entrega el 60 por ciento de la base (cifras ficticias). Calcula lo que recibes y compáralo con un precio de 8,00 en las mismas condiciones.

**Criterio de aceptación:** muestras base y resultado para ambos.

**Solución:** base 10,00 y recibes 6,00; con 8,00, base 6,67 y recibes 4,00. Para que el precio bajo iguale el ingreso total tendría que vender una vez y media más, algo que no puedes asumir sin datos.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Reclamo de una editorial | Se marcó «mundial» sin revisar contratos | Excluir el territorio y aclarar por escrito |
| Precio disparatado en un país | Conversión automática sin revisar | Fijar precio por moneda |
| Traducción que no se puede publicar | No había contrato ni permisos | Acordar antes de empezar |
| Voz de pantalla con pronunciación errónea | Idioma mal declarado en el archivo | Corregir la etiqueta de idioma |
| Errata corregida solo en una lengua | No había tabla maestra | Llevar versiones y avisar a traductores |
| Derechos vencidos sin que nadie lo note | Fechas sin anotar | Calendario de vencimientos |

El más grave es vender donde no se puede. El más costoso a la larga es traducir sin contrato: cuando el libro empieza a venderse, las diferencias sobre quién puede hacer qué aparecen con dinero de por medio.

## Autoevaluación

**1. ¿En qué se distinguen territorio e idioma?**

<details><summary>Respuesta</summary>

El territorio es dónde se autoriza la venta; el idioma, la lengua de la edición. Pueden cederse por separado y combinarse.

</details>

**2. ¿Que una tienda permita marcar un país significa que puedes vender allí?**

<details><summary>Respuesta</summary>

No. La tienda ofrece la función; el derecho depende de tus contratos, de los permisos de colaboradores y de la ley aplicable.

</details>

**3. ¿Cómo afecta una autorización limitada de una imagen?**

<details><summary>Respuesta</summary>

Limita la edición que la contiene: si la imagen solo está autorizada para un formato o país, el libro con ella no puede ir más allá sin ampliar el permiso o sustituirla.

</details>

**4. ¿Por qué no basta la conversión automática de precios?**

<details><summary>Respuesta</summary>

Porque no considera precios habituales, poder adquisitivo, redondeos ni normas locales, y puede cambiar con el tipo de cambio.

</details>

**5. ¿Cuándo conviene adaptar la variedad?**

<details><summary>Respuesta</summary>

Cuando las diferencias afectan la comprensión o el uso, como en instrucciones o materiales infantiles, y la demanda justifica mantener otra edición. A menudo basta un glosario.

</details>

**6. ¿Qué identificador lleva una traducción?**

<details><summary>Respuesta</summary>

ISBN propio para cada formato, distinto del original.

</details>

**7. ¿Para qué sirve declarar bien el idioma en el archivo?**

<details><summary>Respuesta</summary>

Para que las ayudas técnicas pronuncien correctamente, para que las tiendas clasifiquen y para procesar bien cortes de palabra y búsquedas.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Territorio | Territory | País o zona donde se autoriza la explotación |
| Derechos de traducción | Translation rights | Facultad de autorizar versiones en otra lengua |
| Exclusividad | Exclusivity | Autorización que impide a otros explotar lo mismo en ese ámbito |
| Reversión | Reversion | Regreso de los derechos a quien los cedió |
| Obra derivada | Derivative work | Obra creada a partir de otra, como una traducción |
| Precio fijo | Fixed book price | Régimen legal que obliga a respetar un precio de venta fijado |
| Etiqueta de idioma | Language tag | Código normalizado que declara lengua y variedad |
| Variedad | Variety | Forma de una lengua propia de una región o grupo |

## Evidencia y criterio de aceptación

**Artefacto:** `mapa-territorios.md` con derechos disponibles y precios por región.

- [ ] Cada cesión y permiso inventariado con plazo.
- [ ] Estado por formato, lengua y territorio: disponible, comprometido o por confirmar.
- [ ] Canal y moneda por territorio objetivo, con verificación o marca de no verificado.
- [ ] Precios con comparables y fecha.
- [ ] Decisión sobre lengua y variedad.
- [ ] Vencimientos anotados.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | «Mundial» sin revisar derechos |
| Suficiente | Mapa completo con exclusiones y precios justificados |
| Sólido | Además, consultas escritas, plan de idiomas y calendario de revisión |

## Límites

No se enseña a negociar cesiones internacionales ni se detallan las leyes de cada país; el bloque de propiedad intelectual y el de localización profundizan. Precio fijo, impuestos, accesibilidad y restricciones de contenido dependen de la ley aplicable y cambian; no es asesoría legal ni tributaria. Las tiendas modifican países y monedas: verificar vigencia.

Sobre ética, reconoce el trabajo de quien traduce con su nombre y un pago acordado. Si usas inteligencia artificial para traducir o adaptar, decláralo según las reglas de cada plataforma, haz revisar por personas competentes y no envíes manuscritos ajenos a servicios sin autorización. Accesibilidad: declara idioma y cambios de idioma.

### Preguntas frecuentes

**¿Puedo vender en un país donde no conozco las leyes?** Se hace a diario a través de plataformas, pero la responsabilidad no desaparece. Para libros con contenido delicado, investiga antes.

**¿Necesito una edición por país?** Casi nunca. Necesitas saber dónde puedes vender y qué términos pueden confundir.

**¿Qué pasa si la editorial no responde?** El silencio no equivale a permiso. Insiste por escrito y, si hay riesgo, mantén la exclusión y consulta.

## Fuentes

- Organización Mundial de la Propiedad Intelectual, Convenio de Berna para la Protección de las Obras Literarias y Artísticas. Qué respalda: base internacional del derecho de traducción y reproducción. (oficial; verificada: https://www.wipo.int/en/web/treaties/ip/berne/index; consultada el 2026-12-25).
- IETF, BCP 47, etiquetas para identificar idiomas. Qué respalda: forma de declarar lengua y variedad. (oficial; verificada: https://www.rfc-editor.org/info/bcp47/; consultada el 2026-12-25).
- W3C, especificación EPUB 3. Qué respalda: metadato de idioma en el archivo. (oficial; verificada: https://www.w3.org/TR/epub-33/; consultada el 2026-12-25).
- Unión Europea, Directiva (UE) 2019/882 sobre requisitos de accesibilidad de productos y servicios. Qué respalda: obligaciones de accesibilidad que alcanzan a libros electrónicos. (oficial; verificada: http://publications.europa.eu/resource/celex/32019L0882; consultada el 2026-12-25).
- Lynette Owen, Selling Rights, Routledge. Qué respalda: práctica de la venta de derechos territoriales y de traducción. (ficha confirmada: https://lccn.loc.gov/2014027236; consultada el 2026-12-25; contenido no consultado).
- Real Academia Española y Asociación de Academias de la Lengua Española, Diccionario de americanismos. Qué respalda: variación léxica entre países. (verificada: https://www.asale.org/obras-academicas/diccionarios/diccionario-de-americanismos; consultada el 2026-12-25).

## Conexiones y siguiente paso

Se conecta con Variedades del español: Chile, Latinoamérica, España y con Localización, traducción e internacionalización. Retoma Precio, impresión y regalías e ISBN, ASIN, sello y ediciones, y prepara Distribución multicanal e Impuestos y retenciones en plataformas.

El siguiente paso es Comparativa de plataformas. Ya sabes qué puedes vender, dónde y en qué lengua; ahora toca elegir con criterios explícitos por dónde hacerlo.

---

<div align="center">

**[← Clase 24.18](../../24/18/README.md) · [📘 Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 24.20 →](../../24/20/README.md)**

[⏮ Bloque 23](../../../partes/23-premios-literarios-certamenes-internacionales-y-oportunidade.md) · [Bloque 25 ⏭](../../../partes/25-software-y-produccion-editorial.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
