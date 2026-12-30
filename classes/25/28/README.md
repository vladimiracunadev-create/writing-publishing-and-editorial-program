<div align="center">

# 📗 Clase 25.28 — Copias de seguridad y gestión de archivos

**Bloque 25 · Software y producción editorial · clase 28 de 29**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 25.27](../../25/27/README.md) · [📘 Bloque 25](../../../partes/25-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 25.29 →](../../25/29/README.md)**

[⏮ Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [Bloque 26 ⏭](../../../partes/26-tipografia-diseno-y-produccion-fisica.md)

</div>

---

**Roles que más usan esta parte:** [Gerente de producción editorial](../../../roles/gerente-produccion-editorial.md) · [Jefe/a de proyectos editoriales](../../../roles/jefe-proyectos-editoriales.md) · [Diseñador/a editorial y maquetador/a](../../../roles/disenador-editorial-maquetador.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Director/a de audiolibro y productor/a de audio](../../../roles/director-produccion-audio.md)

## Antes de empezar

En este bloque acumulaste manuscritos, maquetas, imágenes, scripts, registros y archivos probados. Aprendiste a guardar la historia de un texto con Git, a ordenar activos y a versionar en colaboración. Falta la pregunta que casi nadie se hace hasta que es tarde: si ahora mismo tu equipo dejara de encender, ¿qué perderías y cuánto tardarías en volver a trabajar?

El caso conductor es el de Mercedes Olmedo, autora inventada, que lleva tres años con una novela y sus materiales de investigación. Guarda todo en su portátil y «también en la nube», porque una carpeta se sincroniza sola. Un martes selecciona por error la carpeta de entrevistas y la borra. No lo nota hasta seis semanas después. La sincronización replicó el borrado, y la papelera del servicio ya se había vaciado.

Vas a producir un archivo llamado `plan-copias.md`, con ubicaciones, frecuencias, nomenclatura, responsables y una prueba de restauración registrada.

Necesitas una segunda unidad de almacenamiento o un segundo servicio, aunque sea para practicar con una carpeta pequeña. Los planes, plazos de conservación y precios de los servicios en la nube cambian y no se consultaron para esta versión: revisa las condiciones del tuyo y anota la fecha.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Inventariar qué materiales no podrías reconstruir.
2. Distinguir sincronización, copia de seguridad, control de versiones y archivo.
3. Diseñar un esquema con varias copias, en medios y lugares distintos.
4. Fijar frecuencia y retención según cuánto puedes perder y cuánto puedes esperar.
5. Organizar carpetas y nombres para que lo restaurado se entienda.
6. Ejecutar y registrar una prueba de restauración.
7. Prever fallos humanos, robo, cifrado malicioso y pérdida de acceso a cuentas.

## Por qué importa

Los soportes fallan, los equipos se pierden, las personas borran sin querer y las cuentas se bloquean. No se sabe cuándo, y por eso la protección no puede depender de acordarse después.

En el mundo del libro, lo que está en juego no es solo tu texto. Guardas originales de otras personas, permisos, contratos y archivos que ya se imprimieron. Perderlos puede impedir una reimpresión o dejarte sin prueba de una autorización.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Inventario | Se lista lo que hay y su valor | Evita proteger lo trivial y olvidar lo único |
| Varias copias | Fallos independientes no coinciden | Un solo incidente no destruye todo |
| Versiones retenidas | Se guardan estados anteriores | Permite volver antes del error |
| Automatización | La copia ocurre sin memoria humana | Lo manual se olvida cuando hay prisa |
| Restauración | Se recupera y se abre | Es la única prueba de que la copia sirve |
| Accesos | Claves y recuperación previstas | Una copia inaccesible no existe |

## La idea, paso a paso

### Qué puede salir mal

Conviene nombrar las amenazas, porque cada protección cubre unas y no otras. El **fallo del soporte**: un disco o una memoria dejan de funcionar. El **error humano**: borrar, sobrescribir, guardar encima de la versión buena. La **pérdida física**: robo, incendio, inundación, olvido en un transporte. El **programa malicioso** que cifra archivos y pide un pago. La **pérdida de acceso**: olvidas una contraseña, pierdes el teléfono que confirmaba tu identidad o el proveedor suspende la cuenta. Y la **corrupción silenciosa**: un archivo se daña sin que nadie lo abra durante meses.

Una segunda carpeta en el mismo disco protege, con suerte, del error humano. No protege de nada más. La pregunta útil ante cualquier plan es: ¿qué incidente se llevaría a la vez el original y las copias?

### Inventario: qué no puedes reconstruir

No todo vale igual. Haz tres grupos. **Irreemplazable**: manuscritos, notas, grabaciones, fotografías propias, contratos, permisos, archivos tal como se enviaron a imprenta. **Costoso de reconstruir**: maquetas, hojas de estilo, bases de datos de investigación, configuraciones. **Recuperable**: programas descargables, materiales públicos que puedes volver a obtener.

El primer grupo merece más copias y más comprobaciones. Pregunta también por lo que vive fuera de tus carpetas: documentos que solo existen en un editor en línea, notas en el teléfono, correos con autorizaciones, mensajes con correcciones, el tablero del proyecto. Lo que está en un servicio y nunca exportaste depende enteramente de él.

Mercedes descubre al inventariar que la lista de personas entrevistadas, con sus permisos, solo está en mensajes de su teléfono.

### Cuatro cosas que se confunden

![Comparación entre sincronización, copia de seguridad y archivo definitivo según lo que hace cada uno ante un borrado](../../../assets/diagramas/clases/25-28-2.svg)

La comparación responde qué pasa cuando algo se borra. La **sincronización** busca que varios lugares estén iguales: es excelente para trabajar desde dos equipos y por eso mismo propaga errores. La **copia de seguridad** conserva estados pasados para regresar a ellos. El **archivo**, en sentido de conservación, guarda lo terminado de modo estable. La conclusión es que una carpeta sincronizada no basta. La figura deja de valer en parte cuando el servicio de sincronización conserva versiones y papelera: entonces cumple algo de la función de copia, con el plazo y los límites que sus condiciones establezcan, que debes conocer.

El cuarto concepto es el **control de versiones**, como Git: registra la historia de archivos que tú confirmas. Es magnífico para texto y deja fuera lo no confirmado y, a menudo, los archivos grandes. Un repositorio subido a un servicio es una copia del texto en otro lugar, no del proyecto entero.

### El esquema de tres, dos y uno

Una regla muy difundida dice: al menos **tres** copias de los datos, contando el original; en al menos **dos** medios o sistemas distintos; y **una** fuera del lugar habitual.

![Capas de protección del trabajo: el original en uso, una copia local en otro medio y una copia en otro lugar físico](../../../assets/diagramas/clases/25-28-1.svg)

Las capas muestran que cada copia añade protección contra un tipo de incidente. La conclusión es que la copia local sirve para recuperar deprisa y la remota para sobrevivir a lo que arrasa el lugar. La figura deja de valer si las tres copias comparten un punto de fallo, por ejemplo si todas se administran desde una cuenta cuya contraseña está solo en el equipo perdido.

Los números son un mínimo razonable, no una garantía. Si hay riesgo de programa malicioso, añade una copia **desconectada** o que no se pueda modificar después de escrita: un disco que se enchufa para copiar y se guarda, o un almacenamiento que bloquee los cambios. Una unidad conectada siempre puede ser cifrada junto con el original.

Para una persona, una combinación práctica: copia automática a un disco externo, servicio de copias en otro lugar y un segundo disco que se actualiza de vez en cuando y se guarda en casa de alguien de confianza. Si ese disco contiene datos ajenos, cífralo.

### Frecuencia y retención

Dos preguntas fijan el calendario. ¿Cuánto trabajo aceptas perder? Si un día, copia al menos a diario; si una hora, necesitas algo continuo. ¿Cuánto puedes esperar para volver? Si mañana tienes entrega, descargar cientos de gigas desde un servicio puede tardar demasiado, y la copia local es la que te salva. En el ámbito técnico estas dos preguntas se llaman objetivo de punto y de tiempo de recuperación.

La **retención** es cuánto conservas las versiones antiguas. El caso de Mercedes muestra su importancia: descubrió el borrado semanas después. Si solo se guarda la última copia, o siete días, el error tardío es irrecuperable. Un esquema escalonado conserva copias diarias de las últimas semanas, mensuales de un año y anuales de lo cerrado. Ajusta los plazos a tu ritmo y a tu espacio.

Cuidado también con la retención excesiva de datos personales: si una persona pide que se borre una grabación, las copias antiguas forman parte del problema. Anota dónde pueden estar y qué dice la ley aplicable.

### Qué copiar exactamente

Copia la carpeta de trabajo completa: fuentes editables, no solo los PDF; imágenes originales, no solo las reducidas; hojas de estilo, plantillas, scripts, archivos de metadatos, registros de decisiones. Añade exportaciones de lo que vive en línea, en formatos abiertos cuando sea posible: un documento en línea exportado, el tablero en una tabla, las notas en texto.

Las tipografías y los programas tienen licencias; guarda las licencias y los datos para reinstalar, respetando lo que permitan.

Si usas una biblioteca de Calibre o una base de datos, ciérrala antes de copiarla a mano, para no guardar un estado a medias.

### Nombres y carpetas que sobreviven a la restauración

Una copia restaurada a toda prisa tiene que entenderse. La estructura por proyecto y los nombres con identificador, tipo y versión que diseñaste para los activos sirven aquí. Coloca en la raíz un archivo de texto que explique qué es cada carpeta, qué programas y versiones abren lo principal y dónde están las demás copias.

Separa lo vivo de lo cerrado. Cuando un libro se publica, crea un paquete de cierre con fuente, salidas aprobadas, permisos y nota de versiones, y márcalo como de solo lectura. Ese paquete se copia a los tres sitios y ya no se toca.

Las rutas larguísimas, los caracteres especiales y las diferencias entre sistemas sobre mayúsculas pueden causar fallos al restaurar en otro equipo. Nombres sencillos evitan sorpresas.

### Automatizar y vigilar

La copia que depende de tu memoria se saltará la semana de la entrega, que es la de más riesgo. Los sistemas operativos incluyen utilidades de copia y hay programas dedicados. Configura el calendario y, sobre todo, mira si terminó. Muchos fallan en silencio durante meses: el disco se llenó, la sesión caducó o una carpeta quedó fuera al reorganizar.

Si escribes tu propio script, aplica lo que aprendiste en automatización: que no borre en destino sin preguntar, que pruebe primero en seco y que informe de cuántos archivos copió.

```bash
rsync -a --dry-run trabajo/ /ruta/del/disco/trabajo/
```

Esta orden muestra con `--dry-run` una simulación sin copiar. Añade opciones de borrado en destino solo si entiendes que entonces el destino deja de protegerte de lo borrado en el origen.

### Comprobar la restauración

![Ciclo de cuatro pasos: copiar según calendario, verificar que la copia se hizo, restaurar una muestra y anotar el resultado](../../../assets/diagramas/clases/25-28-3.svg)

El ciclo muestra que la tarea no termina al copiar. La conclusión es que solo una restauración demuestra que la copia sirve, y que se hace en una ubicación distinta, nunca encima del original. La figura deja de valer como prueba total: restaurar una muestra no garantiza cada archivo, así que conviene una restauración completa de vez en cuando.

Una prueba útil: elige al azar algunos archivos de distintos tipos y antigüedad, restáuralos en una carpeta nueva o en otro equipo, ábrelos con el programa correspondiente y compara. Para verificar identidad, usa sumas de verificación como viste en la gestión de activos. Cronometra cuánto tardas. Anota qué faltó.

Prueba además el escenario incómodo: sin tu equipo. ¿Puedes entrar al servicio desde otro? ¿Dónde está el código de recuperación? ¿La clave del disco cifrado está en el disco que se perdió?

### Accesos, claves y otras personas

Las cuentas son parte del plan. Usa un gestor de contraseñas, activa la verificación en dos pasos y guarda los códigos de recuperación en un lugar separado. No escribas contraseñas dentro del documento del plan: indica dónde están.

El cifrado protege la confidencialidad y añade un riesgo: sin la clave, la copia se pierde. Decide quién más puede recuperarla. Para una editorial, el acceso no puede depender de una sola persona. Para una autora, vale la pena dejar previsto quién podría acceder si ella no puede, con las formalidades que la ley aplicable requiera; no es asesoría legal.

### Los archivos que llegan de otras personas

Tu plan suele pensar en lo que tú produces y olvida lo que recibes. Un original enviado por una autora, una ilustración de un colaborador, un permiso firmado: muchas veces existen solo como adjunto en un correo o como enlace temporal que caduca.

La regla es traerlos a tu estructura el día que llegan. Guarda el archivo y también el mensaje que lo acompaña cuando tenga valor de acuerdo. Un enlace de transferencia no es un almacenamiento: vence. Un archivo compartido por otra persona desde su cuenta puede desaparecer cuando ella la reorganice; si lo necesitas, descarga una copia a la tuya.

Esto trae obligaciones. Custodias datos y obras ajenas, así que limita quién accede, cifra lo sensible cuando salga de tu lugar habitual y acuerda qué se elimina al terminar. Conservar para siempre no es por sí mismo una virtud.

### El teléfono, las notas y las cuentas

Buena parte del trabajo creativo nace en el teléfono: ideas dictadas, fotografías de un documento en un archivo, grabaciones de entrevistas. Comprueba qué hace de verdad la copia de tu teléfono. Algunas incluyen las fotos y no los audios de una aplicación concreta, o conservan los datos solo mientras la suscripción está activa. No lo supongas: busca en la copia un archivo reciente.

Establece una descarga periódica a tu carpeta de proyecto. Una entrevista grabada se traslada ese mismo día, con un nombre que incluya fecha y un identificador en lugar del nombre completo de la persona si la confidencialidad lo pide.

Las cuentas son otro punto. Enumera las que guardan algo que no podrías reconstruir: correo, almacenamiento, repositorio, herramienta de tareas, tienda o plataforma donde publicas. Para cada una, anota cómo se recupera el acceso y con qué frecuencia exportas sus datos. Un proveedor puede cerrar un servicio, cambiar condiciones o bloquear una cuenta por error. No es frecuente para una persona concreta y es grave cuando ocurre.

### Cuánto cuesta y cuánto ocupa

Un plan que no puedes sostener se abandona. Calcula el volumen: el texto ocupa casi nada, las imágenes de alta resolución bastante y el audio o el vídeo mucho. Con esa cifra decides qué capacidad necesitas, contando las versiones retenidas.

Puedes tratar los grupos de forma distinta. El texto y los permisos, que son pequeños e irreemplazables, se copian con frecuencia a muchos sitios sin coste apreciable. Los materiales grandes que no cambian se copian una vez a dos sitios y se verifican de vez en cuando. Los que se pueden generar de nuevo, como miniaturas o salidas intermedias, se excluyen, después de comprobar que de verdad se pueden regenerar.

Compara el coste anual del plan con lo que costaría rehacer lo perdido, incluido lo que no se puede rehacer a ningún precio. No necesitas el equipo más caro: necesitas que funcione sin que lo atiendas cada día.

Antes de contratar, mira qué pasa al dejar de pagar, cuánto tarda una descarga completa y si el servicio conserva versiones de archivos borrados y durante cuánto. Esas condiciones cambian y no se consultaron para esta versión: léelas y anota la fecha.

### Un equipo pequeño

Cuando son varias personas, el fallo típico es la suposición. Cada una cree que otra copia. Nombra a una responsable del plan y a una suplente. La responsable no hace necesariamente las copias: comprueba que ocurren, ejecuta la prueba y actualiza el documento.

Acuerda dónde se trabaja. Lo que alguien guarda solo en su equipo personal está fuera del plan. Cuando una persona deja el proyecto, se revisa qué tiene, se traspasa y se retiran sus accesos, sin borrar sus archivos antes de confirmar que están copiados.

Escribe también a quién avisar y en qué orden cuando algo falla. En un momento de nervios, una lista corta impresa vale más que un documento detallado guardado en el equipo que no enciende.

### Corrupción silenciosa

Un archivo dañado que nadie abre se copia dañado una y otra vez, hasta que las versiones sanas caducan. Para los materiales cerrados e importantes, guarda una lista de sumas de verificación y compárala periódicamente.

```bash
sha256sum cerrado/*.pdf > huellas.txt
sha256sum -c huellas.txt
```

La primera orden crea la lista; la segunda comprueba meses después que cada archivo sigue igual. Si una huella no coincide y nadie modificó el archivo, restaura desde otra copia y sospecha del soporte. Guarda la lista con las copias, y ten presente que solo detecta cambios: no repara nada.

Con fotografías y audio, abrir una muestra de los antiguos complementa la comprobación, porque permite ver además si todavía tienes con qué abrirlos.

### Qué hacer cuando ocurre

Ante una pérdida, lo primero es no empeorarla. Deja de escribir en el soporte dañado o donde borraste. Pausa la sincronización, para que no propague más. Identifica qué falta y desde cuándo. Restaura en una ubicación nueva, verifica y solo entonces reemplaza.

Si sospechas un programa malicioso, desconecta el equipo de la red y no conectes los discos de copia hasta que esté limpio. Pide ayuda técnica. Si hay datos de otras personas afectados, puede haber obligaciones de aviso según el país.

Un disco con fallos físicos puede recuperarse en servicios especializados, con coste y sin garantía. Seguir intentándolo en casa suele reducir las posibilidades.

### Migrar para que siga abriéndose

Conservar un archivo que nada puede abrir sirve de poco. Cada cierto tiempo revisa soportes y formatos: copia a medios nuevos, abre muestras antiguas y exporta a formatos abiertos o ampliamente admitidos lo que dependa de un programa concreto. Guarda la fuente original y la exportación.

## Ejemplo guiado

La autora, los archivos, los plazos y los resultados son ficticios.

Mercedes reconstruye lo que puede de las entrevistas a partir de correos y de una memoria USB vieja. Recupera nueve de catorce. Después escribe su plan.

Antes:

> Todo en el portátil. Carpeta sincronizada con la nube. Alguna vez copio a un USB.

Primero inventaría: manuscrito, entrevistas, permisos, fotografías de archivo familiar, notas, lista de personas. Saca los permisos del teléfono y los guarda como documentos. Ordena la carpeta:

```text
novela/
  LEEME.txt
  01-texto/
  02-entrevistas/
  03-permisos/
  04-imagenes-originales/
  05-cerrado/
```

Después decide: pierde como máximo un día de trabajo y quiere volver a escribir en una tarde. El plan queda así:

| Copia | Dónde | Frecuencia | Retención | Cómo se comprueba |
| --- | --- | --- | --- | --- |
| Original | Portátil | — | — | — |
| Local | Disco externo A | Diaria, automática al conectar | Versiones de 60 días | Informe semanal |
| Remota | Servicio de copias | Continua | Según el plan contratado, revisado | Prueba mensual |
| Desconectada | Disco B cifrado, en casa de su hermana | Trimestral | Cuatro estados | Restauración al cambiarlo |

La carpeta sincronizada sigue, pero ya no la cuenta como copia.

A las tres semanas hace su primera prueba: restaura desde el servicio tres archivos en el ordenador de su hermana. Descubre que no puede entrar porque el código llega al teléfono y lo había dejado en casa. Anota el fallo, guarda códigos de recuperación impresos en un sobre y repite. La segunda vez restaura los tres; una imagen abre, el manuscrito abre y una entrevista no, porque el original ya estaba dañado. La busca en la versión de un mes antes y la recupera. Sin retención no habría existido.

> Prueba 2. Tres archivos, dos abren, uno recuperado de versión anterior. Tiempo: 25 minutos. Acción: comprobar el resto de las entrevistas.

### Segundo caso: una editorial pequeña cambia de equipo

La situación también es ficticia. Lucas, que maqueta para una editorial de dos personas, estrena ordenador y la semana siguiente su socia Delia necesita reimprimir un título del año anterior. El archivo de imprenta está en la copia. La maqueta abre, pero avisa de que faltan una tipografía y cuatro imágenes.

Nada se había perdido del todo. La fuente estaba instalada solo en el equipo antiguo, y las imágenes vivían en una carpeta del escritorio que no entraba en la copia. El plan protegía la carpeta de trabajo; el trabajo se había ido fuera de ella.

Recuperan las imágenes del disco antiguo, que por fortuna no habían borrado, y vuelven a obtener la tipografía según su licencia. Luego cambian tres cosas. Los enlaces de cada maqueta apuntan solo dentro de la carpeta del título. El paquete de cierre incluye una lista de fuentes con su procedencia. Y la prueba de restauración deja de consistir en abrir un documento suelto: ahora se restaura un título entero en el otro equipo y se exporta su PDF.

Esa última prueba es más lenta y mucho más informativa. No pregunta si los archivos están, sino si con ellos se puede volver a trabajar. Para un proyecto de texto plano, la versión equivalente es restaurar la carpeta y ejecutar el guion que genera las salidas.

Delia añade al plan una regla sobre los equipos antiguos: no se borran ni se regalan hasta que una restauración completa en el nuevo haya salido bien, y entonces se borran de forma que los datos ajenos no queden accesibles. La fecha de esa comprobación queda anotada.

### Revisar el plan cuando cambia el trabajo

Un plan describe una situación que se mueve. Revísalo al cambiar de equipo o de servicio, al empezar un proyecto con materiales distintos, como audio, al incorporar o despedir a alguien y después de cualquier incidente, aunque terminara bien.

La revisión son cuatro preguntas: qué hay ahora que no estaba, qué carpeta o cuenta quedó fuera, cuándo fue la última restauración y quién sabe hacerla además de ti. Con las respuestas, actualiza la tabla y fecha el cambio. Si llevas un año sin tocar el documento y has cambiado de programas, es muy probable que ya no describa lo que ocurre.

Cuando un incidente real te obligue a restaurar, apunta después cuánto tardaste, qué faltó y qué pensaste que tenías y no tenías. Es la mejor prueba que harás, y conviene no desperdiciarla.

### Versiones finales que no se tocan

Hay archivos que, una vez cerrados, deben quedar fijos: el interior que se envió a imprenta, el EPUB publicado, el permiso firmado. Guárdalos en una carpeta aparte, con permisos de solo lectura, con su fecha y su huella. Si hace falta corregir, se crea una versión nueva; la anterior se conserva.

Esto evita el accidente más discreto de todos, que es abrir el archivo definitivo para mirar algo, mover una cosa sin querer y guardar. La copia de ese día replicará el cambio, y solo la versión retenida y la huella permitirán notarlo y deshacerlo.

El paquete de cierre lleva una nota que responde qué es, cuándo se cerró, con qué programas y versiones se hizo y qué licencias lo acompañan. No necesita más de media página. Quien lo abra dentro de cinco años, quizá tú, sabrá por dónde empezar.

### Cuando el plan es demasiado

También se puede fallar por exceso. Cinco destinos, tres programas y un calendario que nadie recuerda producen avisos que se ignoran y discos que no se sabe qué contienen. Si no puedes explicar tu plan en un minuto, simplifícalo.

Un plan mínimo y honrado para quien escribe puede ser: copia automática diaria a un disco, un servicio en otro lugar que conserve versiones, una exportación mensual de lo que vive en línea y una restauración de tres archivos el primer día de cada mes. Son cuatro frases. Se amplía cuando el volumen o el riesgo lo justifiquen, por ejemplo al custodiar materiales de terceros o al depender otras personas de tus archivos.

Cada elemento que añadas debe responder a una amenaza que hoy no esté cubierta. Si el segundo servicio protege de lo mismo que el primero, quizá aporta menos que un disco desconectado. Vuelve a la pregunta del principio: qué incidente se llevaría todo a la vez.

Y empieza hoy con lo que tienes. Copiar ahora la carpeta del manuscrito a otro soporte, y abrir esa copia, protege más que un diseño excelente que sigue pendiente. El plan completo se escribe después, sin la angustia de no tener nada.

## Práctica

### Materiales

Una carpeta de proyecto de prueba, un segundo medio o servicio, el registro del repositorio y, opcionalmente, Git.

### Pasos y tiempos

**1. Inventario (20 minutos).** Clasifica en irreemplazable, costoso y recuperable.

**2. Amenazas (10 minutos).** Para cada una de la clase, di qué copia te protegería.

**3. Plan (30 minutos).** Define ubicaciones, frecuencia, retención, cifrado, accesos y responsable.

**4. Orden (20 minutos).** Ajusta carpetas y nombres y escribe el archivo de explicación.

**5. Copia (20 minutos).** Configúrala y verifica que terminó.

**6. Desastre simulado (25 minutos).** Con archivos de prueba, borra uno y sobrescribe otro. Restaura ambos en una ubicación nueva y ábrelos.

**7. Registro (10 minutos).** Anota tiempo, fallos, cambios y fecha de la siguiente prueba.

### Entregables

`plan-copias.md`, `LEEME.txt` y `prueba-restauracion.md`.

## Ejercicios

**Ejercicio 1. ¿Qué protege?** Para una segunda partición, una carpeta sincronizada y un disco guardado fuera, di qué amenazas cubre cada uno. Criterio: nombras al menos una que no cubre.

**Ejercicio 2. Detección tardía.** Con copias diarias retenidas siete días, ¿qué pasa si descubres un borrado al mes? Criterio: propones una retención y explicas su coste en espacio.

**Ejercicio 3. Sin equipo.** Escribe los pasos para recuperar el manuscrito si hoy te roban portátil y teléfono. Solución comentada: debe incluir acceso a la cuenta sin el teléfono y un lugar para la clave de cifrado; si falta, ese es el hueco.

**Ejercicio 4. Git no basta.** Lista qué materiales de tu proyecto quedan fuera de un repositorio de texto. Criterio: cada uno tiene su copia prevista.

**Ejercicio 5. Cierre de un libro.** Define el contenido del paquete de cierre. Criterio: alguien podría preparar una reimpresión con él.

**Ejercicio 6. Fallo silencioso.** Diseña un aviso que te diga que llevas una semana sin copia. Criterio: no depende de que te acuerdes de mirar.

### Lo que debes poder contestar hoy

Cierra el plan con una comprobación de cinco respuestas, sin mirar el equipo. Dónde está la copia más reciente del manuscrito. De qué fecha es. Cómo entrarías en ella sin tu teléfono. Cuándo abriste por última vez un archivo recuperado. Quién, además de ti, sabría hacerlo.

Si una respuesta es «creo que» o «debería», conviértela en una tarea con fecha. La seguridad que da un plan escrito es engañosa mientras nadie haya visto sus resultados. Mercedes, al terminar el suyo, apunta en el calendario el primer día de cada mes la palabra «restaurar», y deja junto al sobre de códigos una hoja con los pasos que su hermana podría seguir. No es un sistema sofisticado. Es uno que ha visto funcionar.

Haz la misma prueba dentro de tres meses. Las respuestas envejecen con cada equipo nuevo, cada servicio y cada carpeta creada con prisa fuera de su sitio. Cinco minutos de preguntas detectan esa deriva antes de que la descubra un fallo.

Si trabajas con otras personas, contesta las cinco preguntas en voz alta con ellas. Las discrepancias entre lo que cada una cree son, casi siempre, el primer hallazgo útil.

### Ejemplo de registro de pruebas

Un registro útil cabe en pocas líneas y se lee de un vistazo. Cada prueba anota la fecha, desde qué copia se restauró, qué se pidió, qué se obtuvo, cuánto tardó y qué se hará. Los datos que siguen son inventados:

| Fecha | Copia | Pedido | Resultado | Acción |
| --- | --- | --- | --- | --- |
| 3 de abril | Disco A | Manuscrito de la semana anterior | Abre; coincide | Ninguna |
| 2 de mayo | Servicio remoto | Permiso firmado y dos fotografías | Una foto no aparece | Incluir la carpeta que faltaba |
| 4 de junio | Disco B | Paquete de cierre completo | Restaurado en 40 minutos | Anotar el tiempo en el plan |

La fila de mayo es la que justifica todo el registro. Muestra un hueco que ningún informe de «copia completada» habría señalado, porque el programa copió correctamente lo que se le había pedido. El error estaba en lo que no se le pidió.

Anota también las pruebas que salen bien. Si un día algo falla, la última fila correcta dice desde cuándo puedes fiarte de cada copia y acota dónde buscar la causa. Un registro con una sola línea de hace dos años informa de lo contrario: que nadie ha vuelto a mirar.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| El borrado desapareció también de la copia | Solo había sincronización o espejo | Copias con versiones retenidas |
| La copia tiene meses de antigüedad | Era manual | Automatizar y avisar |
| No se puede abrir lo restaurado | Nunca se probó o faltan programas | Restaurar periódicamente y anotar versiones |
| Se perdió todo en el mismo incidente | Copias en el mismo lugar | Una fuera y otra desconectada |
| Clave perdida | Cifrado sin plan de recuperación | Guardar la clave aparte y prever acceso |
| Falta justo lo nuevo | Carpeta creada fuera de lo copiado | Copiar la raíz y revisar tras reorganizar |

El error más extendido es llamar copia a la sincronización. El más traicionero es no haber restaurado nunca: se descubre que no servía justo cuando hace falta.

## Autoevaluación

**1. ¿Por qué una carpeta sincronizada no basta?**

<details><summary>Respuesta</summary>

Porque replica cambios y borrados. Solo protege de ellos si conserva versiones durante un plazo suficiente y conocido.

</details>

**2. Explica el esquema de tres, dos y uno.**

<details><summary>Respuesta</summary>

Tres copias contando el original, en dos medios distintos, una fuera del lugar habitual. Reduce la probabilidad de que un incidente afecte a todas.

</details>

**3. ¿Qué aporta la retención?**

<details><summary>Respuesta</summary>

Permite volver a un estado anterior a un error descubierto tarde.

</details>

**4. ¿Qué demuestra una restauración?**

<details><summary>Respuesta</summary>

Que los archivos probados se pueden recuperar y abrir, con los accesos y en el tiempo observados.

</details>

**5. ¿Para qué una copia desconectada?**

<details><summary>Respuesta</summary>

Para que un programa malicioso o una orden errónea no puedan alcanzarla.

</details>

**6. ¿Git sustituye a la copia de seguridad?**

<details><summary>Respuesta</summary>

No. Guarda la historia de lo confirmado, sobre todo texto; no cubre lo no confirmado ni, necesariamente, archivos grandes o externos.

</details>

**7. ¿Qué haces primero al borrar algo importante?**

<details><summary>Respuesta</summary>

Detener la escritura y la sincronización, identificar qué falta y restaurar en una ubicación nueva.

</details>

**8. ¿Qué riesgo añade cifrar?**

<details><summary>Respuesta</summary>

Perder la clave deja la copia inservible. Hay que prever su custodia.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Copia de seguridad | backup | Duplicado que permite recuperar datos perdidos o dañados |
| Sincronización | synchronisation | Mecanismo que mantiene iguales varios lugares |
| Retención | retention | Tiempo durante el que se conservan versiones |
| Restauración | restore | Recuperación de datos desde una copia |
| Copia externa | off-site copy | Copia guardada en otro lugar físico |
| Copia desconectada | offline copy | Copia no accesible desde el equipo de trabajo |
| Cifrado | encryption | Protección que exige una clave para leer |
| Objetivo de punto de recuperación | recovery point objective | Cuánto trabajo se acepta perder |
| Objetivo de tiempo de recuperación | recovery time objective | Cuánto se acepta tardar en volver |

## Evidencia y criterio de aceptación

El artefacto es `plan-copias.md` con su prueba registrada. Lista de verificación:

- Inventario con lo irreemplazable señalado.
- Al menos tres copias, dos medios y una fuera.
- Frecuencia y retención justificadas.
- Accesos y claves previstos sin escribir contraseñas.
- Copia automática con aviso de fallo.
- Restauración ejecutada, con fecha, resultado y tiempo.
- Fecha de la siguiente prueba.

| Nivel | Descripción |
| --- | --- |
| Insuficiente | Una sola copia o solo sincronización, sin prueba |
| Suficiente | Esquema completo y restauración de muestra |
| Sólido | Prueba sin el equipo habitual, fallos corregidos y calendario |

## Límites

No se trata la seguridad informática en profundidad, la preservación digital institucional ni la recuperación forense de soportes. La preservación se desarrolla en la parte de bibliotecología.

Ningún plan garantiza que no habrá pérdida. Las funciones y plazos de cada servicio cambian; revisa los tuyos. El tratamiento y conservación de datos personales depende de la ley aplicable. Haz que el plan sea utilizable por personas con distintas capacidades: instrucciones claras, en texto, sin depender de colores ni capturas. Si una IA te sugiere órdenes de copia o borrado, no las ejecutes sin entenderlas y probarlas en seco, y declara el uso.

### Preguntas frecuentes

**¿La nube es segura?** Protege de lo que ocurre en tu casa y no de perder la cuenta ni de todos tus errores. Es una pieza del plan.

**¿Cada cuánto probar?** Lo bastante a menudo para que un fallo no pase meses sin verse; una vez al mes una muestra y una vez al año algo completo es un punto de partida.

## Fuentes

- Agencia de Ciberseguridad y Seguridad de las Infraestructuras de Estados Unidos (CISA), orientaciones sobre copias de seguridad: respalda el esquema de tres, dos y uno (oficial; verificada: https://www.cisa.gov/sites/default/files/publications/data_backup_options.pdf; consultada el 2026-12-25).
- NIST Special Publication 800-34, planificación de contingencias: respalda las nociones de objetivos de recuperación y pruebas (oficial; ficha confirmada: https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final; consultada el 2026-12-25; contenido no consultado; se consultó la ficha y el resumen de la publicación).
- Library of Congress, orientaciones de preservación digital: respaldan la migración de soportes y formatos (oficial; ficha confirmada: https://www.loc.gov/digital-preservation/; consultada el 2026-12-25; contenido no consultado; la página presenta los recursos de preservación; no se revisó la guía de migración).
- Documentación oficial de rsync: respalda las opciones citadas, incluida la simulación (oficial; verificada: https://download.samba.org/pub/rsync/rsync.1; consultada el 2026-12-25).
- Scott Chacon y Ben Straub, Pro Git: respalda el alcance del control de versiones (ficha confirmada: https://git-scm.com/book/en/v2; consultada el 2026-12-25; contenido no consultado; se comprobó su índice).

## Conexiones y siguiente paso

Se apoya en Sistemas de gestión editorial y DAM y en Control de versiones con Git para textos, y prepara el Dossier de producción de la parte sobre construcción del libro.

Ya puedes elegir herramientas, escribir, convertir, maquetar, colaborar, probar y proteger. La siguiente clase, Proyecto EPUB + PDF, reúne todo en una sola entrega verificable.

---

<div align="center">

**[← Clase 25.27](../../25/27/README.md) · [📘 Bloque 25](../../../partes/25-software-y-produccion-editorial.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 25.29 →](../../25/29/README.md)**

[⏮ Bloque 24](../../../partes/24-autopublicacion-y-plataformas-online.md) · [Bloque 26 ⏭](../../../partes/26-tipografia-diseno-y-produccion-fisica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
