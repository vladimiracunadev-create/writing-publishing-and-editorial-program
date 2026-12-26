<div align="center">

# 📗 Clase 28.17 — Indexación: Scopus, Web of Science, DOAJ, SciELO, Redalyc

**Bloque 28 · Publicación científica y editorial académica · clase 17 de 30**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 28.16](../../28/16/README.md) · [📘 Bloque 28](../../../partes/28-publicacion-cientifica-y-editorial-academica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 28.18 →](../../28/18/README.md)**

[⏮ Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [Bloque 29 ⏭](../../../partes/29-revistas-y-publicaciones-seriadas.md)

</div>

---

**Roles que más usan esta parte:** [Divulgador/a científico](../../../roles/divulgador-cientifico.md) · [Editor/a académico y científico](../../../roles/editor-academico-cientifico.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md)

## Antes de empezar

En Datos abiertos y reproducibilidad hablaste de que un conjunto debe poder encontrarse, con identificador y buena descripción. Una revista también necesita que la encuentren, y una de las vías es estar en índices y directorios que la recomiendan, la describen o miden cuánto se la cita. Antes, en Flujo de producción con XML, preparaste los metadatos que esos servicios leen.

El caso conductor es ficticio. *Cuadernos de Cuencas*, la revista donde publicará Tomasa Quilodrán, lleva cinco años y dos números por año. Su comité quiere «entrar a un índice bueno». Ximena Antilef, la editora técnica, pregunta: ¿cuál, para qué y con qué pruebas? Hay respuestas entusiastas y ninguna coincide.

Aprenderás a distinguir qué es indexar, en qué se diferencian Scopus, Web of Science, DOAJ, SciELO y Redalyc, a leer criterios con cuidado, a diagnosticar una revista y a preparar una postulación sin promesas vacías. Producirás una tabla de cinco indexadores con criterios, alcance y vigencia por verificar.

Una advertencia que se repetirá: los criterios cambian. Lo que aquí se describe es orientativo; antes de actuar, abre la página oficial de cada servicio y anota la fecha.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Explicar qué significa que una revista o un artículo estén indexados y qué no significa.
2. Comparar bases de citación selectivas, directorios de acceso abierto y plataformas regionales.
3. Localizar y leer los criterios oficiales de un servicio y registrar la fecha de consulta.
4. Diagnosticar una revista criterio por criterio, distinguiendo incumplimiento de falta de evidencia.
5. Priorizar mejoras que cambien prácticas y no solo apariencias.
6. Reconocer índices falsos y promesas de inclusión.
7. Preparar una tabla comparativa útil para decidir a qué postular.

## Por qué importa

Una revista que no aparece donde busca su comunidad es difícil de descubrir. Para quien escribe, además, muchas instituciones consideran en sus evaluaciones dónde se publica. Eso crea presiones: los comités de revista quieren los índices prestigiosos, y los autores preguntan por ellos antes de enviar.

Esa presión tiene riesgos. Se puede modificar la revista para parecer lo que un criterio pide sin serlo, gastar meses en una postulación inoportuna o creer a una empresa que promete «indexación garantizada». También se puede despreciar el acceso regional o en la propia lengua en favor de un prestigio que no sirve a los lectores de la revista.

La decisión correcta empieza por preguntar para qué. Solo entonces tiene sentido mirar qué exige cada servicio.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Indexar | Incluir registros en una base buscable | Permite descubrir y enlazar |
| Selección | Criterios y comités o revisiones | Hace que la inclusión diga algo |
| Citas | Algunas bases registran quién cita a quién | Alimentan indicadores |
| Acceso abierto | Directorios y plataformas lo priorizan | Define quién puede leer |
| Vigencia | Criterios y estados cambian | Obliga a verificar y fechar |

## La idea, paso a paso

### Qué es indexar

**Indexar** es incorporar los datos de publicaciones a una base que se puede consultar, con una estructura que permite buscar, filtrar y relacionar. Cuando se dice que una revista «está indexada», se quiere decir que sus artículos, o la revista misma, figuran en un servicio determinado. La pregunta que sigue es siempre: ¿en cuál?

No todos los servicios hacen lo mismo. Algunos son **buscadores** que recogen automáticamente lo que encuentran en la web; estar en ellos no implica evaluación. Otros son **directorios** que listan revistas tras revisar que cumplan requisitos. Otros son **bases de citas** que, además de describir cada artículo, registran qué trabajos cita y así permiten calcular indicadores. Y hay **bases temáticas** de una disciplina y **plataformas** que alojan los textos completos.

Indexar no certifica la verdad de los artículos. Una revista en una base muy exigente puede publicar un trabajo erróneo, y una revista ausente puede publicar uno excelente. La inclusión dice algo sobre las prácticas de la revista según los criterios de ese servicio, en un momento dado.

**Contraejemplo.** Una revista anuncia en su portada «indexada en» y enumera diez nombres. Cinco son buscadores que capturan cualquier cosa, tres son servicios que nadie conoce y que venden la inclusión, y dos son reales. La lista larga no informa: confunde.

### Indexar un artículo y catalogar una revista

Conviene separar dos cosas que se dicen con la misma frase. Una es que **la revista** figure en la base: ha pasado, o no, una evaluación como publicación. La otra es que **un artículo** concreto aparezca en la base: eso puede depender de que sus metadatos hayan llegado, de la fecha a partir de la cual se cubre la revista y de la forma en que se procesó. Una revista incluida puede tener artículos antiguos fuera de la cobertura, y un artículo puede encontrarse en un buscador aunque su revista no esté en ninguna base selectiva.

Por eso, cuando alguien pregunta si su artículo estará indexado, la respuesta honrada distingue: la revista está incluida en tal servicio desde tal momento; los artículos se envían de esta forma; la aparición puede tardar, y los plazos de cada servicio no los controla la revista. Y comprueba después. Busca el artículo por su título y su identificador en el servicio, mira que los nombres estén bien y que el enlace lleve al texto correcto.

La comprobación descubre con frecuencia problemas en los metadatos: tildes rotas, autoras duplicadas, resúmenes truncados. Son errores que a veces se originan en tu flujo y que debes corregir en la fuente y volver a enviar, como aprendiste en el flujo con XML.

### Las tres familias

![Comparación entre las bases de citación comerciales y selectivas, el directorio de acceso abierto y las plataformas regionales, con su propósito principal](../../../assets/diagramas/clases/28-17-1.svg)

La comparación agrupa los cinco servicios de la clase según su propósito principal. Sostiene que no compiten en la misma carrera: unos seleccionan y miden citas, otro lista lo abierto, otros dan visibilidad regional. Deja de valer en los bordes: algunos cumplen más de una función y las fronteras cambian.

**Scopus** es una base de resúmenes y citas de Elsevier, una empresa comercial. **Web of Science** es un conjunto de bases de citas de Clarivate, también comercial. Ambas son selectivas: no toda revista entra. El acceso a sus datos suele pagarse por institución.

**DOAJ**, el directorio de revistas de acceso abierto, es un servicio que lista revistas de acceso abierto que cumplen sus criterios. **SciELO** (Scientific Electronic Library Online) es una red de colecciones nacionales y temáticas, con fuerte presencia en América Latina, que publica revistas en acceso abierto con criterios de ingreso y permanencia. **Redalyc** es una infraestructura con sede en México centrada en revistas de acceso abierto de la región y de otros lugares, con criterios propios.

### Scopus

Según la documentación de su editora, Scopus aplica primero requisitos mínimos y luego una evaluación por un consejo de selección de contenidos (conocido por sus siglas en inglés como CSAB). Entre los requisitos mínimos descritos están el contenido revisado por pares con una descripción pública del proceso, publicación regular, ISSN registrado, resúmenes y títulos en inglés y una declaración pública de ética de publicación. La evaluación considera aspectos como la política de la revista, el contenido, su posición en el campo, la regularidad y la disponibilidad en línea. Además, hay reevaluaciones de títulos ya incluidos.

Observa lo que esto implica para *Cuadernos de Cuencas*. Una revista con excelentes artículos en español puede necesitar resúmenes en inglés de buena calidad. Una con números atrasados tiene un problema de regularidad que ninguna página web arregla. Y si la declaración de ética es un texto copiado que nadie aplica, el problema es doble.

### Web of Science

Web of Science publica un proceso de evaluación con criterios de calidad y de impacto. Según Clarivate, son veinticuatro criterios de calidad y cuatro de impacto. Las revistas que cumplen los de calidad entran en una colección denominada Emerging Sources Citation Index, y las que además destacan en impacto pueden pasar a las colecciones principales por áreas. La documentación más reciente indica que las nuevas solicitudes se evalúan con los criterios de calidad. Las colecciones y reglas han cambiado en los últimos años, de modo que lee la versión vigente.

La confusión frecuente es creer que «estar en Web of Science» implica tener factor de impacto, o que todas las colecciones valen lo mismo para una evaluación. Pregunta siempre qué colección y qué reconoce tu institución.

### DOAJ

La guía de postulación de DOAJ establece, entre otros requisitos, que la revista publique activamente investigación, con al menos cinco artículos de investigación al año; que una revista nueva demuestre más de un año de publicación o al menos diez artículos de investigación en acceso abierto; que cada artículo pase control de calidad antes de publicarse, por regla general con al menos dos revisores independientes, y en artes y humanidades puede admitirse la revisión editorial de al menos dos editores; que las condiciones de reutilización estén claras; que se muestren todos los cargos a autores, o que se diga que no hay; que exista ISSN registrado y que coincida el nombre; y que haya editor y consejo editorial identificados con sus afiliaciones.

Consultada el 2026-12-26, esta guía es un buen ejemplo de criterios verificables: cada uno se puede comprobar mirando la web de la revista. Para *Cuadernos*, con dos números al año, la regla de cinco artículos parece fácil, pero conviene contar cuántos son de investigación y cuántos son reseñas o notas.

Una revista puede ser de acceso abierto y no estar en DOAJ, y estar en DOAJ no significa que tenga un indicador de citas.

### SciELO

SciELO se organiza en colecciones, muchas nacionales, coordinadas en una red con criterios comunes de admisión y permanencia que cada colección aplica y puede detallar. Sus documentos abordan el carácter científico, los tipos de documentos, la gestión editorial, la revisión de manuscritos, la puntualidad y el desempeño, entre otros aspectos. Hay versiones distintas por país y por año.

La lección práctica: no busques «los criterios de SciELO» en general. Busca los de la colección de tu país o área y revisa su versión vigente. Además, SciELO trabaja con marcado XML, así que la preparación técnica que viste en las clases anteriores se vuelve relevante.

### Redalyc

Redalyc distingue entre requisitos de admisión y otros criterios muy valorados o deseables. En sus documentos publicados se indica que las revistas no deben cobrar a autores o instituciones por evaluar o procesar artículos, que deben permitir leer, descargar y reutilizar los textos sin periodo de embargo, y que se trabaja con marcado XML JATS, con herramientas propias para quien no lo produzca. Las distintas versiones de sus documentos difieren en algunos umbrales, por ejemplo la antigüedad mínima, así que verifica la versión vigente antes de planificar.

El requisito sobre cobros tiene consecuencias estratégicas: una revista que financia su trabajo con cargos por artículo no puede entrar por esa puerta sin cambiar su modelo. Esto conecta con las vías del acceso abierto que viste en Acceso abierto: vías, licencias y políticas.

### Cobertura, idiomas y sesgos

Las bases no retratan toda la producción científica por igual. Las colecciones comerciales han recibido críticas por cubrir de forma desigual lenguas distintas del inglés, revistas de regiones periféricas y ciertas disciplinas, en particular las que publican en libros. Las plataformas regionales nacieron en parte para dar visibilidad a lo que las grandes bases dejaban fuera.

Esto tiene una consecuencia práctica: la ausencia de un trabajo en una base no dice que no exista ni que sea malo. Si buscas literatura sobre un río de tu región solo en una base comercial, es posible que te falte la investigación local publicada en español en revistas que no están allí. Y si una institución evalúa solo por esas bases, premia un tipo de publicación y castiga otro, lo que influye en qué se investiga y en qué lengua.

La respuesta no es despreciar ninguna base, sino conocer qué cubre cada una antes de usarla para concluir algo, sea en una búsqueda o en una evaluación.

### Leer criterios con cuidado

Un criterio dice menos o más de lo que parece. Conviene clasificar cada uno en tres tipos. Los **verificables**, como tener ISSN. Los **de juicio**, como la calidad del contenido o la diversidad del comité, donde alguien decide. Los **de historia**, como la regularidad, que exigen tiempo y no se arreglan con una modificación rápida.

También conviene distinguir obligatorio de deseable, y «la revista dice que hace» de «la revista puede demostrar que hace». Un comité de revisión pareciera estar descrito si la web dice «revisión doble ciego»; lo demuestran los registros de informes, los plazos y las decisiones, que tu plataforma editorial puede conservar, sin exponer a los revisores.

### Lo que hay detrás de los criterios comunes

Aunque difieran en detalles, muchos criterios comparten preocupaciones. Leerlas como principios ayuda a mejorar la revista incluso sin postular.

**Identidad clara.** La revista tiene un nombre estable, un ISSN registrado que coincide con ese nombre, una editora o institución responsable y una forma de contacto. Cambiar el nombre sin avisar o usar títulos que imitan otros genera desconfianza.

**Proceso de evaluación real y descrito.** Se explica quién evalúa, cómo, con qué plazos aproximados y cómo se manejan los conflictos de interés. Y se puede demostrar con registros.

**Ética declarada y aplicada.** Hay reglas sobre autoría, plagio, datos, correcciones y retractaciones, y alguien que sabe qué hacer cuando llega una denuncia.

**Regularidad.** Los números salen cuando se anuncian. Es el criterio más difícil de fabricar, porque solo se demuestra con el tiempo.

**Apertura y licencias.** Las condiciones de lectura y reutilización se entienden sin abogado.

**Calidad de los datos descriptivos.** Títulos, resúmenes, palabras clave, afiliaciones y referencias completos y correctos, preferiblemente en un formato estructurado.

**Comité con personas reales.** Nombres con afiliación, que saben que figuran y que participan.

Una revista que cumple esto con convicción llega a cualquier postulación con ventaja; la que copia frases para parecerlo suele ser descubierta por las contradicciones.

### Preparar una postulación

![Seis pasos de una revista para postular a un indexador, desde definir para qué quiere estar hasta dar seguimiento a la respuesta](../../../assets/diagramas/clases/28-17-2.svg)

El flujo pone «para qué» antes de los criterios. Sostiene que la elección depende de los lectores y autores que la revista quiere alcanzar. Deja de valer cuando una institución impone un requisito de inclusión como condición de financiación, caso en que el orden de prioridades viene dado, aunque siga haciendo falta el diagnóstico.

El **diagnóstico** es una tabla donde cada criterio recibe uno de tres estados: cumple con evidencia, no cumple, o quizá cumple pero falta evidencia. El tercero es el más engañoso: el comité cree que todo está bien porque recuerda haberlo hecho.

Luego se **corrige de verdad**. Publicar puntualmente dos números seguidos vale más que una declaración de puntualidad. Completar afiliaciones reales del consejo vale más que ampliarlo con nombres que nunca participarán. Si una mejora solo cambia la página web, pregúntate si cambia algo.

### Cuando llega una respuesta negativa

Muchas solicitudes no prosperan a la primera. Una negativa útil explica qué faltó; guárdala entera y compárala con tu diagnóstico. Si el servicio señala algo que tú habías marcado como cumplido, revisa cómo lo comprobaste: quizá tu evidencia era una declaración y no una práctica. Si señala algo que no estaba en los criterios que leíste, comprueba la versión y anota la diferencia.

No respondas con enfado ni discutas cada línea por reflejo. Algunos servicios admiten apelaciones o nuevas postulaciones tras un plazo, cuyas condiciones debes consultar en su documentación. Usa ese tiempo para corregir lo que corresponda y para acumular historia, sobre todo de regularidad. Comunica al comité la razón sin adornos y sin buscar culpables: una negativa es un diagnóstico hecho por alguien externo, y suele ser información más barata que la que darían meses de suposiciones.

También puede ocurrir que la revista decida que ese servicio no es para ella, porque exigiría renunciar a algo que valora. Es una decisión legítima si se toma con los datos delante y se explica a quien envía artículos.

### Permanecer

![Ciclo de cuatro momentos que muestra que estar indexado exige mantener prácticas, ser reevaluado y corregir lo que se deteriora](../../../assets/diagramas/clases/28-17-3.svg)

El ciclo muestra que la inclusión es una relación continuada. Sostiene que la pérdida de regularidad o de calidad puede llevar a la reevaluación o a la salida. No indica los plazos de cada servicio, que varían. Planifica desde el principio quién mantiene las evidencias y quién responde a las consultas.

### Quién hace el trabajo y cuánto cuesta

Postular y mantener la inclusión consume horas que alguien debe tener: reunir evidencias, actualizar la web, enviar metadatos, contestar consultas, vigilar plazos. En una revista pequeña, esas horas suelen recaer en una sola persona que además corrige y maqueta. Si la persona se marcha y nadie heredó el archivo de evidencias, las claves y el calendario, la revista puede perder lo que tanto costó.

Antes de postular, escribe quién es responsable de cada servicio, dónde se guardan las credenciales (nunca en un correo personal), qué se revisa cada trimestre y qué se hace ante una advertencia del servicio. El trabajo invisible de mantener es parte del costo real y conviene decírselo al comité que aprueba la decisión, para que no la tome pensando que se trata de enviar un formulario.

También hay costos para otros. Algunos servicios requieren formatos técnicos que implican pagar a un proveedor o dedicar formación. Sopesa esos gastos frente al beneficio para los lectores, no solo frente al prestigio que se imagina.

### Trampas: índices falsos y promesas

Existen servicios que imitan índices: nombres parecidos a los conocidos, «factores de impacto» inventados a cambio de una cuota, portales que prometen inclusión en días. Ante un servicio desconocido, pregunta: ¿quién lo mantiene?, ¿cómo selecciona?, ¿qué revistas rechaza?, ¿alguna biblioteca o institución reconocida lo usa?, ¿cobra por incluir o por dar un número? Si la respuesta es vaga, no lo anuncies.

También desconfía de intermediarios que garantizan resultados en bases selectivas. Nadie externo puede garantizar la decisión de un comité.

### Cómo contarlo sin exagerar

La forma de anunciar la inclusión es parte del trabajo editorial. Di exactamente qué servicio, desde cuándo y, si aplica, qué colección. Evita «indexada internacionalmente», que no informa, y evita logotipos que no tengas permiso de usar. Si una postulación está en curso, no la presentes como lograda; si la quieres mencionar, dilo como lo que es, una solicitud en evaluación, y solo cuando la política del servicio lo permita.

Cuando se pierde una inclusión, se actualiza la web de inmediato y se avisa a quien tenga envíos pendientes si les afecta. Mantener un logotipo antiguo es engañar, aunque sea por descuido. Y si el motivo fue una práctica que afecta a autores o lectores, conviene decir qué se hará para corregirla.

La comunicación interna importa igual: los comités cambian y las personas nuevas suelen creer lo que dice la portada. Un documento corto con el estado real de cada servicio, fechado, evita que una promesa antigua se repita en una convocatoria de artículos.

### Preguntas frecuentes de autores

Quien envía a una revista suele preguntar tres cosas. «¿Esta revista tiene factor de impacto?»: responde según lo verificado, nombrando el indicador y su fuente, o diciendo que no lo tiene. «¿Contará en mi evaluación?»: cada institución define qué reconoce, así que remite a sus reglas y no des por sentado que un índice basta. «¿Cuándo aparecerá mi artículo en la base?»: explica que los plazos dependen del servicio y ofrece comprobarlo más tarde. Las tres respuestas comparten un principio: no afirmes lo que no puedes verificar.

## Ejemplo guiado

El caso y las cifras de la revista son ficticios. Ximena prepara el diagnóstico de *Cuadernos de Cuencas*.

**Paso 1: el para qué.** El comité discute y escribe: queremos que investigadores e instituciones de la región encuentren y lean la revista, en español, sin pagar, y que los autores que la usan reciban reconocimiento en sus evaluaciones locales. No cobran a los autores; publican con licencia abierta.

**Paso 2: elegir candidatos.** Dado ese propósito, el directorio de acceso abierto y las plataformas regionales son el primer paso. Las bases de citas selectivas quedan como meta posterior, si se cumplen condiciones de regularidad y resúmenes en inglés.

**Paso 3: leer criterios.** Ximena abre las páginas oficiales y anota fecha. Para DOAJ encuentra los requisitos mínimos descritos arriba. Para las plataformas, encuentra versiones con diferencias y marca «por confirmar».

**Paso 4: diagnosticar.** Una fila de su tabla:

| Criterio (DOAJ) | Estado | Evidencia o falta |
| --- | --- | --- |
| Cinco artículos de investigación al año | Cumple | Índice de los dos últimos volúmenes |
| Cargos a autores declarados | No cumple | La web no dice que no hay cargos |
| Consejo con afiliaciones | Falta evidencia | Hay nombres sin institución |
| Condiciones de reutilización | No cumple | No se indica licencia en los artículos |
| ISSN coincide con nombre | Por verificar | Revisar en el portal del ISSN |

**Paso 5: corregir.** Publican en la web que no hay cargos, confirman por escrito afiliación y aceptación de cada miembro, y deciden la licencia con las autoras de artículos ya publicados cuando sea necesario, porque no pueden cambiar retroactivamente sin permiso lo que cedieron. La licencia se aplica a partir de un número determinado.

**Paso 6: lo que no se arregla rápido.** El último número salió con cuatro meses de atraso. No lo pueden borrar. Se fijan fechas de cierre y deciden postular a las bases que ponderan regularidad solo después de dos números puntuales.

**Antes y después.** Antes, el comité quería «un índice bueno» sin saber cuál. Después, tiene una secuencia con prerrequisitos, responsables y fechas, y sabe qué no puede prometer a sus autores. Tomasa, al preguntar si su artículo estará en Scopus, recibe una respuesta honrada: hoy no, y no hay garantía de que la revista ingrese.

### Segundo caso: la carta que ofrece inclusión

Semanas después llega al correo de la revista un mensaje inventado: una empresa ofrece «indexación internacional con factor de impacto en diez días» a cambio de una cuota. El nombre del índice se parece al de un servicio conocido.

Ximena no contesta todavía. Busca al mantenedor y no encuentra una institución identificable. Busca criterios y halla una página genérica sin rechazos ni comité. Pregunta a la biblioteca de la universidad, que no conoce el servicio ni lo usa para evaluar. Las señales no prueban una intención fraudulenta, y ella no acusa a nadie, pero sí prueban que no hay razones para pagar ni para anunciarlo. Archiva el mensaje, deja constancia de la consulta y añade a las instrucciones internas que ninguna inclusión se contrata sin revisar quién la mantiene.

Este caso enseña el procedimiento más que la sospecha: preguntar quién, cómo y para qué, y documentar la respuesta, o la falta de ella.

## Práctica

**Taller: compara cinco indexadores.** Duración orientativa: tres horas.

**Materiales.** Navegador, una hoja de cálculo, una revista real de acceso público (o la inventada de la clase) y las páginas oficiales de Scopus, Web of Science, DOAJ, SciELO y Redalyc.

**Pasos.**

1. (20 minutos) Escribe para qué querría estar indexada la revista elegida: lectores, autores y evaluación.
2. (70 minutos) Para cada servicio, localiza el documento oficial de criterios. Anota la dirección, el título, la versión si la hay y la fecha de consulta. Si no puedes abrirlo, escribe «no verificado».
3. (30 minutos) Completa `indexadores.md` con: tipo de servicio, mantenedor, alcance, cinco criterios principales, costo para la revista si se indica, vigencia.
4. (40 minutos) Diagnostica tu revista frente a dos servicios en `diagnostico.md`, con los tres estados.
5. (20 minutos) Recomienda una secuencia en media página y di qué dato la cambiaría.
6. (15 minutos) Localiza, sin contactar ni pagar, un «índice» sospechoso y explica por qué lo es, sin acusar sin pruebas.

**Entregables.** `indexadores.md`, `diagnostico.md` y `recomendacion.md`.

No copies el texto completo de los criterios: resume con tus palabras y enlaza la fuente.

**Cómo presentar la recomendación al comité.** Una buena recomendación ocupa media página y responde cuatro cosas en este orden: qué propósito se persigue, a qué servicio conviene postular primero y por qué, qué falta para cumplir y quién lo hará, y qué no se puede prometer. Añade un plazo de revisión, no de éxito. El comité aprueba trabajo y mantenimiento, no una etiqueta.

### Preguntas que un comité debe poder contestar

Antes de cerrar la sesión de la práctica, pon a prueba tu recomendación con estas preguntas, escribiendo una o dos frases por cada una. ¿Qué lector nuevo llegará gracias a esta inclusión? ¿Qué cambia para una autora que envía hoy? ¿Qué tendrá que hacer alguien cada año para conservarla? ¿Qué pasará si la solicitud se rechaza? Si alguna respuesta es «no lo sé», averigua antes de decidir o declara la incertidumbre en el documento.

## Ejercicios

**1. ¿Qué dice estar? (básico).** Escribe tres frases de una revista sobre su indexación y di qué prueban. *Criterio:* distingues buscador, directorio y base de citas. *Pista:* pregunta quién rechaza qué.

**2. Clasificar criterios (básico).** Toma diez criterios y márcalos como verificables, de juicio o de historia. *Criterio:* justificas cada uno. *Solución comentada:* regularidad es de historia; ISSN es verificable; calidad del contenido es de juicio.

**3. Evidencia faltante (intermedio).** Para cinco afirmaciones de una web de revista, di qué documento las probaría. *Criterio:* cada evidencia existe o puede producirse sin inventar. *Pista:* registros de la plataforma y calendarios valen.

**4. Cambio de versión (intermedio).** Compara dos versiones de criterios de un servicio, si las encuentras, y señala diferencias. *Criterio:* indicas fecha y fuente de cada una. *Solución comentada:* si solo tienes una, declara que no puedes comparar.

**5. Dilema del cargo (avanzado).** Una revista cobra por artículo y quiere entrar en una plataforma que no lo permite. Analiza opciones. *Criterio:* consideras sostenibilidad, lectores y ética, sin decidir por una sola variable. *Pista:* busca quién paga de verdad.

**6. Respuesta a un autor (avanzado).** Redacta la respuesta a quien pregunta si la revista «sube el currículo». *Criterio:* no promete, no desprecia y remite a las reglas de su institución. *Solución comentada:* cada institución define qué reconoce.

Por último, revisa en tu tabla que cada celda se pueda defender ante alguien que no estuvo en la práctica. Si dice «requiere revisión por pares», debe verse de dónde salió; si dice «vigencia por confirmar», debe quedar claro qué falta abrir. Una tabla honrada con huecos declarados es más útil que una completa que mezcla lo comprobado con lo recordado, porque quien decide sabe exactamente en qué puede confiar y qué tiene que averiguar antes de comprometer tiempo y dinero.

Vuelve a esa tabla antes de la próxima convocatoria de artículos, porque es el momento en que alguien más leerá lo que dice la revista y decidirá a partir de ello si envía o no su trabajo.

Conserva también una copia de cada documento de criterios que hayas consultado, o al menos su título y versión, para poder explicar más adelante sobre qué base se tomó la decisión.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| Portada llena de «índices» | Se confunde buscador con selección | Lista solo lo verificable y di qué es cada uno |
| Postulación rechazada por lo básico | No se leyó la versión vigente | Diagnostica con fecha antes de enviar |
| Web perfecta, práctica igual | Se cambió la apariencia | Exige evidencia de cada criterio |
| Promesa de inclusión a autores | Presión por atraer envíos | Comunica estado real sin plazos inventados |
| Pago por «factor de impacto» desconocido | No se investigó al mantenedor | Pregunta quién selecciona y quién usa el servicio |
| Salida de un índice por abandono | Nadie mantiene tras ingresar | Asigna responsable y calendario |
| Criterios de memoria | Se confía en lo oído | Abre la fuente y anota fecha |

El error más grave es anunciar una indexación que no existe o que ya se perdió: induce a autores a decisiones que afectan sus carreras y destruye la confianza. El segundo es rediseñar la revista para el índice y olvidar a sus lectores: si se abandona la lengua y el tema que la hacían útil, puede ganar una etiqueta y perder su razón de ser.

Una manera útil de prevenir varios de estos errores es llevar un registro único de la revista: por cada servicio, la dirección de los criterios, la fecha de la última consulta, el estado, las evidencias guardadas y la persona responsable. Se revisa antes de cada número. Cuesta poco y evita que la información viva en la memoria de una persona.

## Autoevaluación

**1. ¿Estar indexada garantiza que un artículo es correcto?**

<details><summary>Respuesta</summary>

No. Indica que la revista cumple criterios del servicio en un momento, no que cada afirmación sea verdadera.

</details>

**2. ¿Qué diferencia a DOAJ de Scopus?**

<details><summary>Respuesta</summary>

DOAJ lista revistas de acceso abierto que cumplen sus criterios; Scopus es una base comercial selectiva de resúmenes y citas.

</details>

**3. ¿Por qué hay que anotar la fecha de consulta?**

<details><summary>Respuesta</summary>

Porque criterios, colecciones y estados cambian; sin fecha no se sabe si la información sigue vigente.

</details>

**4. ¿Qué significa «falta evidencia» en un diagnóstico?**

<details><summary>Respuesta</summary>

Que la revista puede estar cumpliendo pero no puede demostrarlo; hay que producir o recuperar la prueba.

</details>

**5. ¿Qué requisito de Redalyc afecta el modelo económico?**

<details><summary>Respuesta</summary>

Según sus documentos, no cobrar a autores o instituciones por evaluar o procesar artículos, lo que debe verificarse en la versión vigente.

</details>

**6. ¿Qué harías ante una empresa que garantiza Web of Science?**

<details><summary>Respuesta</summary>

No contratar esa promesa; la decisión pertenece al proceso de Clarivate y nadie externo puede garantizarla.

</details>

**7. ¿Por dónde empieza una revista abierta en español con poco presupuesto?**

<details><summary>Respuesta</summary>

Por definir sus lectores y luego revisar los criterios de directorios y plataformas regionales afines, corrigiendo prácticas antes de postular.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Indexación | indexing | Inclusión de registros en una base consultable |
| Directorio | directory | Lista de revistas que cumplen requisitos |
| Base de citas | citation index | Base que registra qué trabajos citan a cuáles |
| DOAJ | Directory of Open Access Journals | Directorio de revistas de acceso abierto |
| SciELO | Scientific Electronic Library Online | Red de colecciones de revistas abiertas |
| Redalyc | Redalyc | Infraestructura de revistas de acceso abierto |
| Criterio de admisión | admission criterion | Requisito para ingresar |
| Permanencia | permanence | Condiciones para seguir incluida |
| Periodicidad | publication frequency | Ritmo declarado de publicación |
| ISSN | International Standard Serial Number | Identificador de publicaciones seriadas |

## Evidencia y criterio de aceptación

La evidencia es una **tabla de cinco indexadores con criterios, alcance y vigencia por verificar**.

Lista de verificación:

- Los cinco servicios figuran con tipo, mantenedor y alcance.
- Cada criterio tiene fuente oficial y fecha de consulta, o la marca «no verificado».
- Hay diagnóstico con tres estados para al menos dos servicios.
- La recomendación parte del propósito de la revista.
- No se prometen resultados.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Criterios sin fuente ni fecha, o mezcla de buscadores con bases selectivas |
| Suficiente | Tabla con fuentes y diagnóstico básico |
| Sólido | Secuencia razonada, evidencias identificadas y riesgos de permanencia previstos |

## Límites

La clase no reemplaza la documentación de cada servicio ni asesora sobre decisiones de tu institución. Existen muchos más índices, incluidos los temáticos de cada disciplina, que pueden ser los más relevantes. La descripción de criterios es parcial: resume lo que pudo verificarse y no incluye todos los requisitos. Los servicios comerciales y sus reglas cambian; verifica vigencia.

La discusión sobre cuánto deben pesar estas bases en la evaluación de personas es abierta y la trataremos en la clase siguiente. Las bases comerciales han sido criticadas por cobertura desigual de lenguas, regiones y disciplinas, lo que conviene tener presente al interpretar ausencias.

Si usas inteligencia artificial para resumir criterios, comprueba cada punto en el original: es un dominio donde se inventan requisitos plausibles con facilidad. La accesibilidad de la web de la revista suele ayudar a quienes la evalúan y a quienes la leen. Y no publiques datos personales del comité sin su consentimiento.

### ¿Cuándo tiene sentido no postular todavía?

Cuando el diagnóstico muestra problemas de historia, como atrasos, o cuando el equipo no puede mantener lo que se promete. Postular antes de tiempo consume trabajo y puede dejar un rechazo difícil de revertir de inmediato.

## Fuentes

- DOAJ, *Guide to applying*, sitio doaj.org. Respalda los requisitos mínimos de inclusión citados. (oficial, consultada el 2026-12-26)
- Elsevier, página de política y selección de contenidos de Scopus. Respalda el proceso de requisitos mínimos y evaluación por consejo. (oficial, consultada el 2026-12-26 mediante búsqueda; verificar el texto completo)
- Clarivate, *Journal Evaluation Process and Selection Criteria* de Web of Science. Respalda la existencia de criterios de calidad e impacto y de las colecciones. (oficial, consultada el 2026-12-26 mediante búsqueda; verificar el texto completo)
- SciELO, *Criterios, política y procedimientos para la admisión y la permanencia de revistas*, red y colecciones nacionales. Respalda el enfoque por colecciones. (sugerida, no consultada en esta versión)
- Redalyc, documentos de criterios de evaluación y de postulación. Respalda la política sobre cobros y marcado XML JATS. (sugerida, no consultada en esta versión; verificar la versión vigente)
- Think. Check. Submit., lista de comprobación para revistas. Respalda las preguntas para evaluar indexación y servicios. (oficial, consultada el 2026-12-26)

## Conexiones y siguiente paso

Se apoya en Flujo de producción con XML y en Datos abiertos y reproducibilidad, porque la calidad de los metadatos decide lo que un índice puede mostrar. Se relaciona con Acceso abierto: vías, licencias y políticas y con Metadatos, identificadores y descubribilidad. Volverá en Integridad: plagio, fabricación y revistas depredadoras, donde los índices falsos son una señal de alerta, y en el proyecto final.

La siguiente clase, Indicadores bibliométricos y su crítica, pregunta qué miden las cifras que muchas de estas bases producen y qué se hace con ellas cuando se usan para juzgar revistas, artículos y personas.

---

<div align="center">

**[← Clase 28.16](../../28/16/README.md) · [📘 Bloque 28](../../../partes/28-publicacion-cientifica-y-editorial-academica.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 28.18 →](../../28/18/README.md)**

[⏮ Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [Bloque 29 ⏭](../../../partes/29-revistas-y-publicaciones-seriadas.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
