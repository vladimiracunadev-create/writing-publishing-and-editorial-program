<div align="center">

# 📗 Clase 27.19 — Descubribilidad en buscadores y catálogos

**Bloque 27 · Metadatos, identificadores y descubribilidad · clase 19 de 22**

![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=flat-square)

**[← Clase 27.18](../../27/18/README.md) · [📘 Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 27.20 →](../../27/20/README.md)**

[⏮ Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [Bloque 28 ⏭](../../../partes/28-publicacion-cientifica-y-editorial-academica.md)

</div>

---

**Roles que más usan esta parte:** [Redactor/a y copywriter](../../../roles/redactor-copywriter.md) · [Indexador/a y documentalista](../../../roles/indexador-documentalista.md) · [Ingeniero/a de publicación digital (EPUB)](../../../roles/ingeniero-publicacion-digital.md) · [Especialista en XML/JATS](../../../roles/especialista-xml-jats.md) · [Especialista en metadatos e ONIX](../../../roles/especialista-metadatos-onix.md) · [Bibliotecario/a y catalogador/a](../../../roles/bibliotecario-catalogador.md)

## Antes de empezar

Has trabajado palabras clave y categorías en tiendas, la sinopsis y el SEO, la calidad de los datos, los metadatos internos y el control de nombres. Todo apuntaba a una misma pregunta: cuando alguien busca, ¿aparece tu libro? En esta clase la respondes con una prueba, no con una intuición.

El caso es inventado. Javier Lagos ha publicado *Pan de masa madre en casa*. Está convencido de que su ficha es buena porque, al escribir el título exacto en la tienda donde lo vende, el libro aparece el primero. Su prima, que hornea desde hace un año, buscó «por qué no me sube el pan de masa madre» y no lo vio. Tampoco está en el catálogo de la biblioteca de su ciudad con ese título.

Vas a producir `prueba-busqueda.md`: diez consultas, los resultados anotados en condiciones declaradas y una lista de mejoras propuestas, priorizada.

## Resultados de aprendizaje

Al terminar esta clase podrás:

1. Descomponer la descubribilidad en condiciones verificables: existencia, recogida, comprensión, coincidencia y elección.
2. Distinguir búsquedas de un libro conocido, por necesidad y de exploración, y diseñar consultas para cada una.
3. Ejecutar una prueba de búsqueda reproducible con condiciones registradas.
4. Explicar qué son los datos estructurados en una página web y qué no garantizan.
5. Atribuir un resultado a causas plausibles sin prometer posiciones.
6. Proponer mejoras ordenadas por esfuerzo y efecto esperado, con una forma de comprobarlas.

## Por qué importa

Un libro que existe pero no se encuentra está, para casi todos los efectos, fuera de la conversación. Y la causa rara vez es única. Puede que la palabra que usa el lector no esté en ninguna parte de tu ficha; que esté, pero en un campo que el sistema no consulta; que el sistema no tenga la ficha actualizada; o que aparezca y nadie la elija porque la descripción no dice para quién es.

También importa lo que no puedes saber. Los sistemas de búsqueda no publican cómo ordenan exactamente los resultados, cambian sin avisar y personalizan según quien busca. Quien te promete «la primera posición» promete algo que no controla. Lo que sí controlas es que el dato exista, sea cierto y esté donde se busca.

| Tema | Mecanismo | Por qué importa |
| --- | --- | --- |
| Existencia del dato | El término o hecho está escrito en algún sitio | Sin él no hay coincidencia posible |
| Recogida | El sistema lo recibe o rastrea | Un dato no recogido no cuenta |
| Estructura | El sistema distingue qué es cada cosa | Permite mostrarlo y filtrarlo |
| Lenguaje del lector | La consulta usa sus palabras | Une la necesidad con la ficha |
| Medición | Prueba repetida en condiciones anotadas | Separa efecto de impresión |

## La idea, paso a paso

### Qué es la descubribilidad

La **descubribilidad** es la probabilidad práctica de que una persona que podría querer un libro llegue a él a través de los medios donde busca. No es lo mismo que la visibilidad de una campaña, ni que las ventas. Un libro puede ser muy fácil de encontrar por su título y casi imposible de descubrir por su tema.

![Secuencia de cinco etapas por las que un libro debe pasar para aparecer: existir, estar recogido, ser entendido, coincidir y ser elegido](../../../assets/diagramas/clases/27-19-1.svg)

La secuencia muestra las condiciones encadenadas. Sostiene que un fallo en cualquiera corta el recorrido, y que por eso conviene diagnosticar en orden: no tiene sentido pulir la descripción si la ficha no ha llegado al catálogo. No representa un algoritmo: los sistemas mezclan señales de muchas clases y algunas, como el comportamiento de otros compradores, no dependen de tus metadatos.

### Tres formas de buscar

![Comparación entre buscar un libro conocido, buscar por tema y explorar sin una meta precisa](../../../assets/diagramas/clases/27-19-2.svg)

La comparación distingue tres intenciones que piden datos distintos. Sostiene que una sola ficha debe servir a las tres y que las pruebas deben incluirlas todas. Deja de valer como categorías puras: una persona empieza explorando, recuerda medio título y termina en una búsqueda precisa.

Quien busca un **libro conocido** escribe el título, el autor o el ISBN, a veces con errores. Importan la coincidencia exacta, las formas de nombre y que no haya fichas duplicadas. Quien busca **por necesidad** escribe su problema: «pan sin amasar», «cuento para niño que no quiere dormir». Importan las palabras de la descripción, las palabras clave y la materia. Quien **explora** entra en una categoría o sigue una serie. Importan la clasificación, los datos de serie y que la portada y el título se entiendan en miniatura.

### El lenguaje del lector

La mayor parte de las faltas de coincidencia se deben a que la ficha habla como el editor y la persona habla como la persona. Javier escribió «fermentación natural y desarrollo del gluten»; su prima escribió «no sube». Ambas cosas hablan de lo mismo.

Para recoger ese lenguaje, pregunta a lectores reales cómo buscarían, mira las preguntas que te hacen en presentaciones o talleres, fíjate en las sugerencias de autocompletado de los buscadores, sabiendo que varían según quién y desde dónde, y revisa qué dicen reseñas de libros parecidos, sin copiar texto. Anota las frases con su origen.

Después incorpóralas **donde sea verdad**. Si el libro no resuelve por qué no sube el pan, no uses esa frase para atraer. Si lo resuelve en un capítulo, dilo en la descripción: «incluye un capítulo sobre las causas de que la masa no suba». Es una frase legible para una persona y coincide con la consulta.

**Contraejemplo.** Añadir «no sube, no leva, pan plano, problemas pan» en la descripción como lista suelta. Se lee como ruido, puede incumplir las reglas de la tienda y desmerece el libro.

### Las variantes de una misma búsqueda

La gente escribe sin tildes, con errores, en singular o plural, con sinónimos regionales. Los buscadores toleran parte de eso, pero no todo ni del mismo modo. No llenes la ficha con errores a propósito: deja que el sistema haga lo suyo y cubre, en el texto natural, los sinónimos que de verdad usa tu público. Para un libro de cocina en español, el mismo ingrediente o utensilio puede llamarse de forma distinta en cada país, y si vendes en varios conviene decidir cuál usas en el título y cuáles mencionas en la descripción.

### Dónde se busca

Haz una lista de los lugares donde tu público busca de verdad: la tienda en línea donde compra, la web de una librería, el catálogo de la biblioteca, un buscador general, una red social o un foro. Cada lugar tiene sus propios datos. Lo que el catálogo de la biblioteca consulta son sus registros, con sus materias; lo que un buscador general rastrea son páginas web; lo que una tienda consulta son sus fichas.

**Decisión.** No puedes estar en todas partes ni controlarlas. Elige las tres o cuatro donde está tu público y ocúpate de que allí el dato sea correcto. Una ficha impecable en un lugar que nadie usa no descubre nada.

### Cómo recoge cada sistema

Una tienda recibe datos de ti o de un distribuidor. Una biblioteca incorpora registros al catalogar. Un buscador general **rastrea** páginas: sigue enlaces, lee el contenido y lo **indexa**, es decir, lo guarda en una estructura para recuperarlo. Si tu página no es accesible, pide registro para verla, bloquea el rastreo o no está enlazada desde ningún sitio, puede no entrar en el índice. Y entrar lleva tiempo: no esperes resultados el mismo día.

Muchas herramientas de buscadores permiten comprobar si una página está indexada. Úsalas si tienes una web propia; sus condiciones y su funcionamiento cambian, así que lee su documentación vigente.

### La página propia del libro

Una página propia por libro, con dirección estable, te da un lugar que controlas. Debería tener el título, subtítulo, autoría, descripción, índice o muestra, datos del producto (formato, ISBN, páginas, fecha), cómo conseguirlo y, si hay, un extracto. Cada libro en su página y no todos en una lista, porque una lista larga no dice de qué trata ninguno.

El texto de la página debe ser texto, no imágenes con letras. Las imágenes llevan texto alternativo. El título de la pestaña nombra el libro. Son cosas modestas que ayudan a la vez a las personas, a los lectores de pantalla y a los buscadores.

### Datos estructurados

Un buscador lee una página y debe adivinar qué palabra es el título y cuál el autor. Los **datos estructurados** le dan esa información en un formato que las máquinas entienden. El vocabulario más extendido para ello es schema.org, que tiene un tipo para libros con propiedades como nombre, autor, ISBN, formato, número de páginas, idioma y editorial.

Un ejemplo ilustrativo en JSON-LD, una forma habitual de incluirlos:

```json
{
  "@context": "https://schema.org",
  "@type": "Book",
  "name": "Pan de masa madre en casa",
  "author": {"@type": "Person", "name": "Javier Lagos"},
  "inLanguage": "es",
  "workExample": {
    "@type": "Book",
    "isbn": "9789569990038",
    "bookFormat": "https://schema.org/Paperback",
    "numberOfPages": 176
  }
}
```

El ISBN es ficticio. Los datos deben coincidir con lo que la persona ve en la página: marcar un dato que no está visible o que no es cierto puede llevar al buscador a ignorarlos o a penalizar, según sus reglas.

Dos límites importantes. Primero, marcar **no garantiza** que el buscador muestre nada especial. Segundo, no todas las funciones enriquecidas están disponibles para cualquiera. La función de libros de Google que permite comprar o tomar prestado desde los resultados, según su documentación consultada, está limitada a proveedores admitidos con un catálogo amplio que envían un flujo de datos; una página de autor no accede a ella solo por añadir marcado. Verifica vigencia.

### Obra, edición y duplicados

Un lector no debería ver tres fichas sueltas del mismo libro. En tiendas y catálogos, la obra y sus formatos se enlazan mediante datos coherentes: mismo título, misma autoría, ISBN distintos por formato. En el marcado de la página puedes declarar la obra y sus ejemplares, como en el ejemplo. Si el sistema crea fichas duplicadas, suele deberse a diferencias en título o nombre; corrige la fuente y pide la unión.

### Buscar tu libro sin engañarte

Cuando pruebas tú, los resultados pueden estar sesgados: historial, ubicación, sesión iniciada, idioma del dispositivo. Para reducirlo, usa una ventana privada, anota el país o la ciudad desde la que buscas, la fecha y el dispositivo, y, si puedes, pide a una o dos personas que hagan las mismas consultas. Ninguna condición elimina toda variación. Registrarlas permite comparar de forma honesta.

Anota de cada consulta: si aparece tu libro, en qué posición aproximada o a partir de qué pantalla, qué datos muestra (título completo, autoría, portada, precio) y qué aparece en su lugar. Ese último dato es muy informativo: los libros que salen dicen qué lenguaje y qué categoría entiende el sistema.

### El ciclo de la prueba

![Ciclo de cuatro pasos para mejorar la descubribilidad: definir consultas, ejecutarlas, anotar resultados y cambiar un factor](../../../assets/diagramas/clases/27-19-3.svg)

El ciclo convierte la preocupación por «no me encuentran» en una rutina con cuatro pasos. Sostiene la disciplina de cambiar una cosa cada vez y anotar las condiciones, porque sin ambas no se puede comparar una vuelta con otra. Deja de valer como experimento controlado: no puedes fijar lo que hacen los sistemas ni lo que hacen tus competidores entre dos pruebas. Úsalo para aprender y descartar explicaciones, no para demostrar causas.

Fija antes de empezar qué considerarás un avance. Puede ser que el libro aparezca para una consulta donde antes no estaba, que muestre el título completo, que deje de salir una ficha duplicada. Son logros verificables, a diferencia de «estar más arriba».

### Lo que se ve antes de entrar

Cuando el libro aparece, la persona decide con muy poco: la portada en pequeño, el título, quizá el subtítulo, la autoría, el precio y unas líneas. Esa es la parte de la ficha que más trabaja. Mírala en el teléfono, porque allí se recortan textos que en el ordenador se ven enteros.

Pregúntate: ¿se entiende de qué trata sin abrir nada?, ¿se lee el título en la miniatura?, ¿la primera frase de la descripción dice algo o gasta espacio en elogios? Un título hermoso y opaco puede funcionar si el subtítulo aclara; si el subtítulo se corta, la persona no sabrá que el libro habla de pan. Este es el punto donde las decisiones de diseño y de metadatos se encuentran.

### Recoger el lenguaje con un método sencillo

Para no depender de tu memoria, haz una lista de unas veinte frases con su origen. Cuatro fuentes bastan para empezar: preguntas que te hacen en persona, mensajes de lectores, sugerencias de autocompletado anotadas con fecha y lugar, y los índices de libros parecidos, leídos para aprender qué temas se nombran, sin copiar nada.

Agrupa las frases por necesidad: problema, público, situación y objeto. «No sube» y «queda denso» son problema; «primera vez» es público; «sin amasadora» es situación; «hogaza» es objeto. La agrupación revela huecos: si no tienes ninguna frase de situación, quizá tu descripción tampoco la tenga. Después marca cuáles responde el libro de verdad y descarta las demás. Lo que queda alimenta título, subtítulo, descripción, palabras clave y materias, repartido según lo que cada campo admite.

No conviertas la lista en una receta que se repite en todos tus libros. Cada uno responde a necesidades distintas, y repetir los mismos términos genéricos en todo el catálogo hace que ninguno destaque.

### Datos ajenos sobre tu libro

No todo lo que se muestra lo escribiste tú. Las tiendas añaden categorías, los catálogos materias, otras webs copian descripciones antiguas y los buscadores eligen qué fragmento enseñar. Vigilar la descubribilidad incluye mirar qué dicen otros.

Cuando encuentres un dato incorrecto, sigue el orden de la corrección: identifica la fuente de la que se alimenta, corrige allí y avisa a quien lo muestra. Una descripción antigua repetida en varios sitios suele venir de un solo feed que no se actualizó. Si una web copió tu texto sin permiso, es una cuestión de derechos que se trata aparte.

### Buscadores de respuestas

Algunas personas ya no miran una lista de enlaces: preguntan a un asistente y reciben un texto. Esas respuestas pueden apoyarse en páginas, en datos estructurados, en catálogos o en ninguna fuente clara, y pueden equivocarse al atribuir un libro a un autor o al describirlo. No conoces con certeza qué usan ni cómo, y cambian con rapidez.

Lo sensato es lo mismo que antes: datos ciertos, consistentes, en páginas accesibles y con autoría clara. Puedes incluir en tu prueba una o dos preguntas a un asistente, anotando cuál y la fecha, y comprobar la exactitud de lo que responde. Si afirma algo falso sobre tu libro, documéntalo; no supongas que corregir tu página lo cambiará pronto.

### Prioridades cuando el tiempo es poco

Ordena las tareas en tres niveles. Primero, que el libro se encuentre por título, autor e ISBN en los lugares principales, sin duplicados ni datos erróneos: es lo mínimo y lo más fácil de comprobar. Segundo, que la descripción y la materia respondan a las necesidades que cubre. Tercero, que exista una página propia cuidada, con marcado, si tienes un sitio que mantener.

Una página que nadie actualizará puede acabar mostrando precios y fechas viejos, y entonces resta. Si no puedes mantenerla, concentra el esfuerzo en las fichas donde ya está tu público.

### Las categorías como caminos

Quien explora no escribe nada: recorre. Entra en «Cocina», baja a «Panadería» y mira lo que hay. Para aparecer en ese recorrido, el libro tiene que estar en el estante virtual correcto. Una categoría demasiado amplia lo entierra entre miles de títulos; una demasiado estrecha o equivocada lo coloca donde nadie con ese interés pasará.

Para probarlo, recorre tú las categorías que asignaste y mira qué libros hay alrededor. Si son de otro tema, algo falla en tu elección o en cómo la tienda la interpreta. Las tiendas pueden reasignar categorías por su cuenta, así que comprueba la que realmente muestran, no la que enviaste. El recorrido también revela si tu portada y tu título se distinguen junto a sus vecinos.

Las **series** son otro camino. Quien termina un libro suele buscar el siguiente, y la serie con su número es lo que los une. Si los datos de serie difieren entre volúmenes, el enlace se rompe justo cuando el lector está más dispuesto a seguir. Revisa que el nombre sea idéntico y la numeración, sin huecos inexplicados.

### Cuando hay muchos libros con el mismo título

Títulos como «Pan» o «Huerto» coinciden con centenares de obras, canciones y películas. La búsqueda por título deja de ser suficiente. Tienes pocas armas y todas están en los datos: un subtítulo específico, la autoría bien escrita, la materia y el ISBN. En tu página y en tus comunicaciones, acompaña siempre el título con el autor, para que la combinación sea la que se busque.

Antes de fijar un título, haz la prueba: búscalo como si ya existiera y mira con qué compite. No se trata de evitar toda coincidencia, que es imposible, sino de saber si tu libro tendrá que ser encontrado por otra vía. Es mucho más barato descubrirlo antes de imprimir.

### La frecuencia de la revisión

No pruebes cada día. Los resultados fluctúan y mirar a diario produce ansiedad y decisiones precipitadas. Un ritmo razonable es repetir la batería tras un cambio, con el plazo que hayas fijado, y además cada pocos meses o cuando haya un hecho relevante: una nueva edición, una campaña, una queja, un cambio de plataforma.

Guarda cada batería con su fecha. Con tres o cuatro rondas verás patrones que una sola no muestra: consultas en las que nunca aparece, consultas que dependen del día, datos que se deterioran solos. Ese registro es también tu defensa cuando alguien pregunte por qué el libro no está donde esperaba: puedes mostrar qué se probó, en qué condiciones y qué se hizo.

### Coste y honestidad del encargo

Si haces este trabajo para otra persona, acuerda por escrito qué entregarás: las consultas, los resultados con sus condiciones, las causas probables y las mejoras. Deja fuera las promesas sobre posiciones o ventas. Explica que parte de lo que se observa depende de terceros y que el informe describe una fotografía.

Quien te contrata suele querer una respuesta simple. Puedes dársela sin mentir: «hoy se encuentra por título y autor; no se encuentra por las tres necesidades que probamos; estas dos cosas están en tu mano y esta otra no». Es más útil que una puntuación y resiste mejor una segunda mirada.

### Qué atribuir a qué

Que no aparezca puede tener varias causas. Si no está ni buscando el título exacto, el problema es de recogida o de ficha: no ha llegado, está retirada o el título difiere. Si aparece por título pero no por necesidad, el problema está en el lenguaje y la materia. Si aparece en una tienda y no en otra, mira qué datos recibió cada una. Si aparece y no lo eligen, revisa portada, descripción y precio.

No concluyas que un cambio produjo un resultado porque vino después. Los resultados se mueven solos. Cambia una cosa, espera un plazo, repite las mismas consultas y describe lo observado con prudencia: «tras añadir la frase, el libro aparece en la primera pantalla para esta consulta en dos de tres pruebas».

### Lo que no conviene hacer

Comprar reseñas, inflar palabras clave, usar nombres de otros autores, crear páginas falsas o repetir términos sin sentido puede dar un efecto pasajero y acabar en sanciones de la plataforma, en la pérdida de confianza de tu público o en problemas legales. Además, degrada el sistema que tú mismo usas como lector.

### La descubribilidad en la biblioteca

El catálogo de una biblioteca permite buscar por título, autor y materia, y a veces por texto de sus registros, no por el contenido del libro. Si tu libro está catalogado con materias acertadas, quien busque «panadería casera» puede hallarlo aunque el título no lo diga. No controlas las materias, pero sí que el registro tenga datos correctos, como viste en la clase sobre bibliotecas, y que tu resumen sea preciso si la institución lo incorpora.

### Qué no dice un buen resultado

Aparecer es una condición, no un objetivo final. Un libro puede salir primero en una consulta que casi nadie hace, o salir en una consulta frecuente y atraer a personas a quienes no sirve, que lo devolverán o lo reseñarán con decepción. Por eso conviene acompañar cada resultado favorable con la pregunta de si la persona que hizo esa búsqueda quedaría satisfecha al recibir el libro.

Tampoco te dice cuántas personas buscan así. Las herramientas que estiman volúmenes de búsqueda dan aproximaciones de origen variable, y para un libro de nicho pueden no tener datos. Si las usas, trata sus cifras como indicios, anota la herramienta y la fecha, y no las conviertas en previsiones de venta.

## Ejemplo guiado

### Caso: las diez consultas de Javier

Todo es ficticio, incluidos los resultados.

**Paso 1, consultas.** Javier escribe diez, de tres tipos:

| N.º | Consulta | Tipo |
| --- | --- | --- |
| 1 | Pan de masa madre en casa | Conocido |
| 2 | javier lagos pan | Conocido |
| 3 | por qué no sube el pan de masa madre | Necesidad |
| 4 | pan sin amasadora | Necesidad |
| 5 | masa madre para principiantes | Necesidad |
| 6 | cómo alimentar la masa madre | Necesidad |
| 7 | libros de panadería casera | Exploración |
| 8 | regalo para quien hace pan | Exploración |
| 9 | ISBN del libro | Conocido |
| 10 | masa madre sin gluten | Control |

La última es un control: el libro no trata el pan sin gluten, así que no debería aparecer y, si aparece, la ficha promete algo que no da.

**Paso 2, ejecutar.** En la tienda y en un buscador, en ventana privada, desde su ciudad, con fecha anotada.

**Paso 3, resultados (tienda).** Aparece en 1, 2 y 9; no en 3 a 8. En 10 no aparece, que es correcto. En el buscador general, solo la consulta 1 lleva a la tienda; no tiene página propia.

**Paso 4, diagnóstico.** La descripción dice «fermentación natural y desarrollo del gluten» y no menciona que la masa no suba, que no requiere amasadora ni el nivel. La categoría es «Cocina» general. El libro sí tiene un capítulo de problemas y un recetario sin máquina.

**Paso 5, cambios, antes y después.** Antes:

> «Un recorrido por la fermentación natural y el desarrollo del gluten para lograr una miga excelente».

Después:

> «¿Tu pan no sube o queda denso? Aprende a cuidar tu masa madre y a hacer pan sin amasadora, paso a paso, aunque sea tu primera vez. Incluye un capítulo sobre los problemas más comunes y cómo resolverlos».

Cambia además la categoría a una de panadería, añade palabras clave sobre situación y nivel, y crea una página propia con datos estructurados.

**Paso 6, repetir.** Tres semanas después, en las mismas condiciones, aparece en la consulta 5 en la segunda pantalla y en la 3 en ninguna. Javier no concluye que el cambio fracasó: la 3 compite con muchos contenidos de recetas en la web; su página está recién creada y aún no sabe si está indexada. Comprueba eso primero y programa otra prueba.

**Paso 7, informe.** Prioriza: (1) confirmar la indexación de la página, (2) pedir a la biblioteca que revise la materia, (3) probar la consulta 4 con un cambio en las palabras clave. Deja fuera la consulta 8, que depende de campañas y no de datos.

### Caso: la novela que se busca por el nombre equivocado

Un segundo caso, también inventado. Una novela juvenil se llama *La isla de Nur*, y su autora firma como «Carmen Ibar». Las lectoras la buscan como «la isla de Nur libro» y algunas como «Nur la isla». En una tienda aparece; en la web de una librería, no.

La editora pide a la librería la ficha que tiene. El título figura como «Isla de Nur, La», con el artículo al final, herencia de una ordenación alfabética antigua, y el buscador interno de esa web no lo entiende así. Además, la autoría figura como «C. Ibar». La editora envía a su distribuidora el título tal como debe mostrarse y la forma de ordenación en su campo aparte, y la forma preferida del nombre.

Tres semanas después repite las consultas. La primera encuentra el libro; la segunda, no. No atribuye la segunda a un fallo de sus datos: invertir las palabras es una consulta que ese buscador quizá no resuelve. Lo anota como límite del sistema y no lo compensa añadiendo «Nur la isla» a la descripción, que sería ruido para quien lee.

El caso muestra que una forma de presentación y una forma de ordenación son dos datos, y que confundirlos puede esconder un libro que está perfectamente descrito.

## Práctica

### Taller: prueba de búsqueda

**Materiales.** Un libro propio o ajeno que conozcas; dos lugares de búsqueda; una ventana privada; una hoja.

**Tiempo.** Unos 90 minutos, más una repetición en dos o tres semanas.

1. **Lenguaje (15 min).** Pregunta a dos personas cómo lo buscarían sin decirles el título.
2. **Consultas (15 min).** Escribe diez: tres de libro conocido, cinco por necesidad, una de exploración y una de control.
3. **Ejecución (30 min).** Registra condiciones y resultados en ambos lugares.
4. **Diagnóstico (20 min).** Para cada ausencia, la causa más probable y la prueba que la confirmaría.
5. **Plan (10 min).** Tres mejoras con esfuerzo, efecto esperado, cómo se medirá y cuándo.

**Entregables.** `prueba-busqueda.md` con la tabla de consultas, resultados y mejoras.

## Ejercicios

### 1. Clasifica consultas

Clasifica «el libro del pan de Lagos», «pan integral fácil», «novedades de cocina».

**Criterio:** tipo y dato de la ficha que más importa para cada una. **Pista:** la primera es un libro conocido con memoria parcial.

### 2. Traduce al lector

Convierte «técnicas de laminado para repostería» en cuatro consultas de aficionado.

**Criterio:** frases cotidianas y ciertas para el libro. **Solución comentada:** «cómo hacer hojaldre en casa», «masa de cruasán paso a paso», por ejemplo, si el libro las cubre.

### 3. Diagnostica

El libro sale por título en la tienda pero no en el buscador general. Enumera tres causas y cómo comprobarlas.

**Criterio:** incluye indexación, ausencia de página propia y diferencias de datos. **Pista:** una tienda puede no permitir que todas sus páginas se indexen.

### 4. Mide con prudencia

Tras cambiar la descripción, un resultado mejora. Redacta la conclusión.

**Criterio:** describe observación, condiciones y otras causas posibles; no atribuye con certeza. **Pista:** «en esta prueba se observó», no «el cambio logró».

### 5. Marcado honesto

Corrige unos datos estructurados que declaran una valoración de cinco estrellas inventada y un formato que no existe.

**Criterio:** se eliminan ambos y se explica que el marcado describe lo visible y cierto. **Solución comentada:** las valoraciones solo se marcan si son reales y se muestran, según las reglas del buscador.

## Errores comunes

| Síntoma | Causa | Cómo corregirlo |
| --- | --- | --- |
| «Aparece primero» y nadie lo encuentra | Solo se probó el título exacto | Probar por necesidad y exploración |
| Descripción con lista de términos | Se escribe para la máquina | Frases verdaderas que respondan a la consulta |
| Resultados que no se repiten | No se anotaron condiciones | Registrar fecha, lugar, sesión y dispositivo |
| Se atribuye todo a un cambio | Sin control ni plazo | Cambiar una cosa y repetir |
| Marcado sin efecto | Se esperaba un resultado garantizado | Tratarlo como ayuda de comprensión, no como promesa |
| Dos fichas del mismo libro | Datos distintos entre fuentes | Unificar título y nombre y pedir la unión |

El error más común es probarse a uno mismo: escribir el título exacto y quedar satisfecho. La pregunta que importa es cómo busca quien aún no sabe que tu libro existe.

El más dañino es prometer posiciones. Un autor o un cliente que esperaba estar primero sentirá que fallaste aunque hayas hecho bien el trabajo. Promete lo verificable: datos correctos, presencia donde corresponde y pruebas repetidas.

## Autoevaluación

**1. ¿Qué condiciones encadenadas hacen que un libro se descubra?**

<details><summary>Respuesta</summary>

Que el dato exista, se recoja, se entienda, coincida con la consulta y permita elegir.

</details>

**2. ¿Qué datos importan más a quien busca por necesidad?**

<details><summary>Respuesta</summary>

La descripción, las palabras clave y la materia, escritas con el lenguaje de quien busca.

</details>

**3. ¿Los datos estructurados garantizan un resultado enriquecido?**

<details><summary>Respuesta</summary>

No. Ayudan al buscador a entender la página, pero mostrar algo especial depende de sus reglas y, para algunas funciones, de haber sido admitido.

</details>

**4. ¿Para qué sirve una consulta de control?**

<details><summary>Respuesta</summary>

Para detectar que la ficha no promete cosas que el libro no trata y para vigilar el ruido.

</details>

**5. ¿Por qué usar ventana privada y anotar condiciones?**

<details><summary>Respuesta</summary>

Para reducir el sesgo del historial y la personalización y poder comparar pruebas, sin suponer que desaparece.

</details>

**6. ¿Qué concluyes si el libro aparece en la segunda pantalla tras un cambio?**

<details><summary>Respuesta</summary>

Solo que se observó ahí en esas condiciones. Conviene repetir y considerar otras causas antes de atribuirlo al cambio.

</details>

**7. ¿Puede un libro estar en el catálogo y no encontrarse por tema?**

<details><summary>Respuesta</summary>

Sí, si no tiene materias o son genéricas; entonces solo se halla por título o autor.

</details>

## Glosario

| Término | Inglés | Definición |
| --- | --- | --- |
| Descubribilidad | discoverability | Posibilidad práctica de que quien podría querer un libro llegue a él. |
| Rastreo | crawling | Recorrido automático de páginas por un buscador. |
| Indexación | indexing | Almacenamiento organizado de contenido para recuperarlo. |
| Datos estructurados | structured data | Información marcada con un vocabulario que las máquinas entienden. |
| Consulta | query | Texto que una persona escribe para buscar. |
| Búsqueda de libro conocido | known-item search | Búsqueda de un libro que ya se sabe que existe. |
| JSON-LD | JSON-LD | Formato para incluir datos enlazados en una página. |

## Evidencia y criterio de aceptación

El artefacto es `prueba-busqueda.md`: una prueba de búsqueda con diez consultas, resultados anotados y mejoras propuestas.

Lista de verificación:

- Hay diez consultas de los tres tipos, con una de control.
- Cada prueba anota fecha, lugar, sesión y dispositivo.
- Se registra qué aparece en lugar del libro.
- Cada ausencia tiene una causa probable y cómo comprobarla.
- Las mejoras llevan esfuerzo, efecto esperado y fecha de revisión.
- No se prometen posiciones.

| Criterio | Insuficiente | Suficiente | Sólido |
| --- | --- | --- | --- |
| Consultas | Solo títulos | Tres tipos | Lenguaje recogido de personas reales |
| Registro | Impresiones | Condiciones y resultados | Repetido y con segunda persona |
| Mejoras | Genéricas | Ligadas a causas | Priorizadas y comprobables |

## Límites

No explica cómo ordena resultados ningún buscador o tienda, porque no es público y cambia. No cubre publicidad de pago ni estrategia de marketing, que pertenecen al bloque de marketing. Las funciones de buscadores y tiendas, sus condiciones y disponibilidad varían por país y fecha.

La inteligencia artificial está cambiando cómo algunas personas buscan, mediante respuestas generadas que citan o no las fuentes; no des por hecho su comportamiento. Si la usas para proponer consultas, contrástalas con lectores reales y declara su uso. En accesibilidad, una página de libro debe funcionar con lector de pantalla y teclado. En privacidad, no registres datos de las personas que participan en tus pruebas más allá de lo necesario. En derechos, el texto de la página y los extractos deben ser tuyos o autorizados.

### ¿Cuánto tarda en notarse un cambio?

Depende del sistema. Algunos actualizan en días, otros en semanas, y un buscador puede tardar en volver a rastrear. Fija una fecha de revisión y no saques conclusiones antes.

### ¿Vale la pena una página propia para un solo libro?

Si vas a mantenerla, suele valer como lugar estable donde dar datos ciertos y enlazar los puntos de venta. Si no vas a actualizarla, una ficha correcta en los lugares donde está tu público rinde más que una página abandonada.

### ¿Qué hago si mi libro nunca aparece para una consulta que me importa?

Primero comprueba que el libro responda de verdad a esa necesidad; si solo la roza, deja la consulta. Si responde, mira qué aparece en su lugar y qué tienen esos resultados que tú no: palabras en la descripción, una categoría más precisa, una página con más contenido sobre el tema. Algunas consultas están ocupadas por artículos, vídeos o recetas gratuitas, y un libro no siempre puede competir allí. Entonces busca consultas vecinas donde la persona quiera un libro, como «libro para aprender» seguido del tema, o dirige el esfuerzo a otro canal, como la recomendación de una librería o una biblioteca. Anota la decisión para no volver a discutirla cada mes y revísala si cambia el libro o el canal.

### ¿Sirve de algo pedir a conocidos que busquen y compren?

Buscar para ayudarte a probar, anotando lo que ven, es útil. Simular demanda con compras o clics coordinados puede incumplir las condiciones de la plataforma, distorsiona lo que intentas medir y engaña a otros lectores. Si les pides ayuda, pídeles observación y sinceridad.

### ¿Quién debe hacer la prueba dentro de un equipo?

Conviene que la diseñe quien conoce el libro y la ejecute alguien que no lo tenga tan presente. Así las consultas reflejan el contenido y los resultados se miran sin la expectativa de encontrarlo.

## Fuentes

- Schema.org, tipo Book. Qué respalda: las propiedades de libro del ejemplo de datos estructurados (sugerida, no consultada en esta versión).
- Google Search Central, documentación de datos estructurados de libros (https://developers.google.com/search/docs/appearance/structured-data/book). Qué respalda: que las acciones de libros están limitadas a proveedores admitidos (oficial, consultada el 2026-12-26).
- W3C, JSON-LD 1.1. Qué respalda: el formato del ejemplo (sugerida, no consultada en esta versión).
- IFLA, modelo de referencia bibliotecaria IFLA LRM. Qué respalda: las tareas de usuario de encontrar e identificar (sugerida, no consultada en esta versión).

## Conexiones y siguiente paso

Esta clase comprueba el efecto de Palabras clave y categorías en tiendas y de Sinopsis, texto de ventas y SEO, y depende de Calidad de metadatos y auditoría y de Datos de autoridad y control de nombres. Se amplía en el bloque de bibliotecología con los catálogos en línea y el descubrimiento, y en el de marketing con la comunidad.

El siguiente paso es Gestión de metadatos a escala. Las mejoras que propusiste para un libro son manejables a mano; para cientos hace falta un sistema que las aplique sin contradicciones.

---

<div align="center">

**[← Clase 27.18](../../27/18/README.md) · [📘 Bloque 27](../../../partes/27-metadatos-identificadores-y-descubribilidad.md) · [📋 Índice](../../README.md) · [🏠 Inicio](../../../README.md) · [Clase 27.20 →](../../27/20/README.md)**

[⏮ Bloque 26](../../../partes/26-digital-publishing-epub-y-accesibilidad.md) · [Bloque 28 ⏭](../../../partes/28-publicacion-cientifica-y-editorial-academica.md)

[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)

Contenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.

</div>
