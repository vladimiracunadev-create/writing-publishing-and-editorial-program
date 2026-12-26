<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 27 — Metadatos, identificadores y descubribilidad

**Programa Integral del Libro y la Edición · 50 bloques · 1097 clases · versión 0.1.0**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../CHANGELOG.md) [![bloque](https://img.shields.io/badge/bloque-27%2F50-7c5cff?style=flat-square)](README.md) [![clases](https://img.shields.io/badge/clases%20del%20bloque-22-1f6feb?style=flat-square)](#-las-clases) [![horas](https://img.shields.io/badge/horas%20aprox.-44-2e8b57?style=flat-square)](../docs/syllabus.md) [![estado](https://img.shields.io/badge/clases-fichas%20(plantilla)-e67e22?style=flat-square)](../docs/ESTADO.md) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) · [👋 Empieza](../docs/EMPIEZA-AQUI.md) · [📚 Los 50 bloques](../README.md#-los-50-bloques) · [📋 Clases](../classes/README.md) · [👥 Roles](../roles/README.md) · [🧭 Rutas](../paths/README.md) · [📖 Glosario](../docs/GLOSARIO.md) · [📎 Fuentes](../sources/README.md) · [❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

**[← 26 Digital publishing, EPUB y accesibilidad](26-digital-publishing-epub-y-accesibilidad.md) · [📚 Todos los bloques](../README.md#-los-50-bloques) · [🏠 README principal](../README.md) · [28 Publicación científica y editorial académica →](28-publicacion-cientifica-y-editorial-academica.md)**

</div>

---
<!-- cabecera:fin -->

![Mapa de las 22 clases del bloque 27](../assets/diagramas/partes/27-mapa.svg)

> **En una frase:** Aprendes a describir un libro con datos fiables (ISBN, ONIX, clasificaciones, MARC) para que librerías, bibliotecas y buscadores lo encuentren y lo traten bien.

## 🧭 De qué trata

Este bloque trata de la información que viaja junto al libro: título, autoría, formato, precio, materia, fecha, derechos, accesibilidad y descripción. A ese conjunto se le llama metadatos. Un libro sin metadatos correctos puede estar impreso, bien editado y bien diseñado, y aun así no aparecer en la búsqueda de una tienda, no llegar a una biblioteca o venderse con el precio equivocado.

El bloque sirve a quien publica y a quien distribuye. Si publicas, aprendes a preparar la ficha del título una sola vez y a reutilizarla en varios canales sin contradicciones. Si trabajas en una librería, una distribuidora o una biblioteca, aprendes a leer esos datos, detectar errores y pedir correcciones con argumentos concretos.

La primera mitad presenta las piezas básicas. Empieza por qué es un metadato, sigue con los identificadores (ISBN, ISSN, DOI, ORCID, ISNI, GTIN y códigos de barras) y con los sistemas de clasificación (BISAC, Thema, CDU, Dewey). Después pasa a los formatos de intercambio: ONIX para el comercio, MARC y BIBFRAME para bibliotecas y Dublin Core para esquemas sencillos.

La segunda mitad lleva todo a la práctica. Trata las palabras clave y categorías en tiendas, la sinopsis y el SEO, las exigencias de cada tipo de canal, la auditoría de calidad, los metadatos de accesibilidad y derechos, los datos dentro de EPUB y PDF, el control de nombres y la gestión a escala. Termina con un proyecto de ficha multicanal y un simulador donde corriges un feed ONIX defectuoso.

## 📍 Por qué está en ese lugar de la ruta

![Lugar del bloque 27 en el programa](../assets/diagramas/partes/27-contexto.svg)

Este bloque va después de Digital publishing, EPUB y accesibilidad (parte 26) porque ya sabes que un archivo EPUB lleva metadatos internos y que la accesibilidad se declara con datos. Aquí amplías esa idea: los metadatos no viven solo dentro del archivo, también circulan entre sistemas comerciales y bibliotecarios.

Da por sabido que entiendes qué es un libro como producto (formatos, ediciones, tiradas) y cómo se produce, algo que viste en Software y producción editorial (parte 24) y Tipografía, diseño y producción física (parte 25). También conviene recordar la cadena de autoría y edición de Editorial tradicional y cargos (parte 21) y de Autopublicación y plataformas online (parte 23).

Habilita varias partes posteriores. Bibliotecología, catalogación y preservación (parte 30) profundiza en MARC, autoridades y catálogos. Cadena de suministro, distribución y ventas (parte 39) depende de que el feed llegue limpio al distribuidor. Marketing del libro y comunidad (parte 40) y Datos, analítica y economía editorial (parte 42) usan la descubribilidad y la calidad de datos como base.

## 🎒 Antes de empezar

No necesitas programar, pero sí leer con calma un archivo estructurado. Conviene tener a mano un libro real tuyo o de práctica, con portada, página de créditos y datos de edición, y una hoja de cálculo para armar fichas. Si puedes abrir un archivo XML en un editor de texto, mucho mejor: verás ONIX y MARC sin miedo.

Adopta tres hábitos desde el principio. Primero, una sola fuente de verdad: una ficha maestra por título de la que salgan las demás. Segundo, anotar la fecha y el origen de cada dato que consultes en una política comercial, porque cambian y hay que verificar vigencia. Tercero, usar las plantillas del repositorio para tus entregables y, si te apoyas en un asistente de IA para redactar sinopsis o revisar datos, registrarlo con la declaración de uso de IA y comprobar cada dato a mano.

## 🗺️ Mapa del bloque

El bloque tiene **22 clases** en **4 fases**. La figura muestra cada fase y el rango de clases que cubre; el mapa del principio muestra cada clase en su orden.

![Fases del bloque 27](../assets/diagramas/partes/27-fases.svg)

```mermaid
flowchart LR
  F0["Núcleo: identificadores, clasificaciones y formatos<br/>clases 1–9"]
  F1["Aplicación por canal y descubribilidad<br/>clases 10–16"]
  F2["Formatos de archivo, autoridad y escala<br/>clases 17–20"]
  F3["Integración: proyecto y simulador<br/>clases 21–22"]
  F0 --> F1 --> F2 --> F3
```

## 📋 Las clases

| # | Clase | Evidencia que deja | Estado |
|--:|---|---|---|
| 1 | [27.01 · Qué son los metadatos y por qué importan](../classes/27/01/README.md) | Inventario de metadatos de un libro real, clasificado en descriptivos, administrativos y técnicos | 📝 ficha (por desarrollar) |
| 2 | [27.02 · ISBN: estructura, asignación y errores](../classes/27/02/README.md) | Hoja con ISBN de cada formato de un título y verificación del dígito de control | 📝 ficha (por desarrollar) |
| 3 | [27.03 · ISSN, DOI, ORCID y otros identificadores](../classes/27/03/README.md) | Tabla que asigna el identificador adecuado a cinco objetos editoriales, con justificación | 📝 ficha (por desarrollar) |
| 4 | [27.04 · ISNI, GTIN y códigos de barras](../classes/27/04/README.md) | Código de barras generado y comprobado para un ISBN, más nota sobre su zona de silencio | 📝 ficha (por desarrollar) |
| 5 | [27.05 · Clasificaciones temáticas: BISAC, Thema, CDU, Dewey](../classes/27/05/README.md) | Un mismo libro clasificado en BISAC, Thema y CDU, con una nota sobre diferencias | 📝 ficha (por desarrollar) |
| 6 | [27.06 · ONIX para libros](../classes/27/06/README.md) | Registro ONIX de un título leído y anotado, con cada bloque identificado | 📝 ficha (por desarrollar) |
| 7 | [27.07 · Registros MARC](../classes/27/07/README.md) | Registro MARC básico de un libro con campos, indicadores y subcampos explicados | 📝 ficha (por desarrollar) |
| 8 | [27.08 · BIBFRAME y datos enlazados](../classes/27/08/README.md) | Esquema que representa un libro como obra, instancia y ejemplar, con sus enlaces | 📝 ficha (por desarrollar) |
| 9 | [27.09 · Dublin Core y esquemas simples](../classes/27/09/README.md) | Tabla de correspondencia entre campos Dublin Core y campos de una ficha ONIX | 📝 ficha (por desarrollar) |
| 10 | [27.10 · Palabras clave y categorías en tiendas](../classes/27/10/README.md) | Lista justificada de siete palabras clave y dos categorías para un título, con fecha de consulta | 📝 ficha (por desarrollar) |
| 11 | [27.11 · Sinopsis, texto de ventas y SEO](../classes/27/11/README.md) | Sinopsis larga y corta de un título, con una lista de términos buscables incorporados | 📝 ficha (por desarrollar) |
| 12 | [27.12 · Metadatos para plataformas de autopublicación](../classes/27/12/README.md) | Ficha maestra y tabla de equivalencias campo a campo para dos plataformas | 📝 ficha (por desarrollar) |
| 13 | [27.13 · Metadatos para librerías y distribuidores](../classes/27/13/README.md) | Ficha de producto lista para enviar a un distribuidor, con dimensiones, peso, precio y fecha | 📝 ficha (por desarrollar) |
| 14 | [27.14 · Metadatos para bibliotecas](../classes/27/14/README.md) | Página de créditos revisada con los datos que una biblioteca necesita para catalogar | 📝 ficha (por desarrollar) |
| 15 | [27.15 · Calidad de metadatos y auditoría](../classes/27/15/README.md) | Informe de auditoría con muestra, criterios, errores hallados y acciones correctivas | 📝 ficha (por desarrollar) |
| 16 | [27.16 · Metadatos de accesibilidad y de derechos](../classes/27/16/README.md) | Declaración de accesibilidad y de derechos de un título, con la evidencia de cada afirmación | 📝 ficha (por desarrollar) |
| 17 | [27.17 · Metadatos en EPUB y PDF](../classes/27/17/README.md) | Archivo EPUB y PDF con metadatos internos corregidos y comprobados con un visor | 📝 ficha (por desarrollar) |
| 18 | [27.18 · Datos de autoridad y control de nombres](../classes/27/18/README.md) | Tabla de autoridad con forma preferida, variantes e identificadores de tres autorías | 📝 ficha (por desarrollar) |
| 19 | [27.19 · Descubribilidad en buscadores y catálogos](../classes/27/19/README.md) | Prueba de búsqueda con diez consultas, resultados anotados y mejoras propuestas | 📝 ficha (por desarrollar) |
| 20 | [27.20 · Gestión de metadatos a escala](../classes/27/20/README.md) | Diseño de flujo de metadatos con fuente maestra, validación, responsables y frecuencia | 📝 ficha (por desarrollar) |
| 21 | [27.21 · Proyecto: ficha de metadatos completa multicanal](../classes/27/21/README.md) | Ficha maestra más cuatro versiones por canal, con lista de verificación firmada | 📝 ficha (por desarrollar) |
| 22 | [27.22 · Simulador: corregir un feed ONIX defectuoso](../classes/27/22/README.md) | Feed ONIX corregido más informe con cada error, su causa y su corrección | 📝 ficha (por desarrollar) |

## 📖 Clase por clase

Cada descripción responde a la pregunta de la clase, su idea central, un ejemplo, lo que suele costar y con qué se conecta. Las clases de este bloque son hoy **fichas de estudio** con plantilla común; su contenido propio está en el [ROADMAP](../ROADMAP.md).

### 01. Qué son los metadatos y por qué importan

¿Qué es exactamente un metadato y quién lo usa? La idea central es que son datos sobre el libro, no el libro, y que cada sistema (tienda, biblioteca, buscador) decide qué mostrar según ellos. Ejemplo: una novela con subtítulo mal cargado aparece truncada en una web de ventas y no coincide con el registro de la biblioteca. Suele costar distinguir los metadatos descriptivos, administrativos y técnicos. Se conecta con ISBN: estructura, asignación y errores, que es el identificador más conocido, y con Calidad de metadatos y auditoría, donde se mide cuánto se cumple lo aprendido aquí.

**Evidencia:** Inventario de metadatos de un libro real, clasificado en descriptivos, administrativos y técnicos · [Abrir la clase →](../classes/27/01/README.md)

### 02. ISBN: estructura, asignación y errores

¿Cómo se identifica de forma única una edición? El ISBN es un número de 13 dígitos dividido en elementos (prefijo, grupo, editor, título y dígito de control) que identifica una edición y formato concretos, no la obra. Ejemplo: el mismo libro en tapa blanda y en EPUB lleva dos ISBN distintos. Lo difícil es saber cuándo una revisión exige un ISBN nuevo y cuándo no, y verificar el dígito de control. Las reglas de asignación dependen de la agencia nacional. Enlaza con ISNI, GTIN y códigos de barras y con Metadatos para librerías y distribuidores.

**Evidencia:** Hoja con ISBN de cada formato de un título y verificación del dígito de control · [Abrir la clase →](../classes/27/02/README.md)

### 03. ISSN, DOI, ORCID y otros identificadores

¿Qué identificador sirve para una revista, un artículo o una persona investigadora? El ISSN identifica publicaciones seriadas, el DOI identifica un objeto digital de forma persistente y el ORCID identifica a una persona autora. Ejemplo: un artículo se cita con su DOI aunque la revista cambie de web. Cuesta entender que identificar no es lo mismo que localizar. Prepara el terreno para Persistencia de enlaces y URN en la parte 30 y para Indexación y visibilidad de revistas en la parte 29, y se contrasta con ISBN: estructura, asignación y errores.

**Evidencia:** Tabla que asigna el identificador adecuado a cinco objetos editoriales, con justificación · [Abrir la clase →](../classes/27/03/README.md)

### 04. ISNI, GTIN y códigos de barras

¿Cómo se identifica a una entidad creadora y cómo lee un producto la caja registradora? El ISNI identifica a personas y organizaciones públicas del mundo creativo; el GTIN es el número comercial de producto, y en libros el ISBN se codifica como código de barras EAN. Ejemplo: un libro con el código ilegible pasa lento por caja o se rechaza. Cuesta distinguir identificación de producto, de obra y de persona. Se relaciona con ISBN: estructura, asignación y errores y con Datos de autoridad y control de nombres.

**Evidencia:** Código de barras generado y comprobado para un ISBN, más nota sobre su zona de silencio · [Abrir la clase →](../classes/27/04/README.md)

### 05. Clasificaciones temáticas: BISAC, Thema, CDU, Dewey

¿Cómo se dice de qué trata un libro en un idioma que entiendan todos los sistemas? BISAC se usa sobre todo en el comercio norteamericano, Thema es un esquema internacional pensado para el comercio, y CDU y Dewey ordenan colecciones de bibliotecas. Ejemplo: una guía de cocina vegana puede llevar un código BISAC de cocina y otro Thema equivalente. Cuesta elegir el nivel adecuado de detalle. Conecta con Palabras clave y categorías en tiendas y con Sistemas de clasificación: Dewey y CDU en la parte 30.

**Evidencia:** Un mismo libro clasificado en BISAC, Thema y CDU, con una nota sobre diferencias · [Abrir la clase →](../classes/27/05/README.md)

### 06. ONIX para libros

¿Cómo se envía la ficha de un libro a muchos clientes sin reescribirla? ONIX es un estándar XML para describir productos del comercio del libro: cada título es un producto con bloques de descripción, colecciones, derechos, suministro y precio. Ejemplo: una editorial envía un feed ONIX semanal a su distribuidor. Lo que suele costar es leer la estructura anidada y las listas de códigos, que se actualizan por versión. Se conecta con Metadatos para librerías y distribuidores y es la base del Simulador: corregir un feed ONIX defectuoso.

**Evidencia:** Registro ONIX de un título leído y anotado, con cada bloque identificado · [Abrir la clase →](../classes/27/06/README.md)

### 07. Registros MARC

¿Cómo describen los libros las bibliotecas? MARC es un formato de registro con campos numerados, indicadores y subcampos, por ejemplo un campo de título, otro de autoría y otro de materia. Ejemplo: el mismo libro tiene un registro MARC en la biblioteca nacional que otras bibliotecas copian. Cuesta leer los códigos sin tabla a la vista. Prepara Registros MARC en la práctica en la parte 30 y se compara con ONIX para libros, pensado para vender, mientras MARC está pensado para catalogar.

**Evidencia:** Registro MARC básico de un libro con campos, indicadores y subcampos explicados · [Abrir la clase →](../classes/27/07/README.md)

### 08. BIBFRAME y datos enlazados

¿Qué cambia si los registros dejan de ser fichas aisladas y pasan a enlazarse? BIBFRAME es un modelo pensado para sustituir progresivamente a MARC mediante datos enlazados: obra, instancia y ejemplar, con relaciones entre entidades. Ejemplo: una obra traducida se enlaza con su original y con otras ediciones. Cuesta aceptar que una transición así es gradual y que MARC sigue vivo. Se relaciona con Registros MARC y con Dublin Core y esquemas simples, y retoma ideas de Control de autoridades en la parte 30.

**Evidencia:** Esquema que representa un libro como obra, instancia y ejemplar, con sus enlaces · [Abrir la clase →](../classes/27/08/README.md)

### 09. Dublin Core y esquemas simples

¿Cuándo basta un conjunto pequeño de campos? Dublin Core define elementos básicos (título, creador, fecha, tema, formato, derechos) usados en repositorios y archivos digitales. Ejemplo: un archivo de folletos históricos describe cada pieza con quince elementos. Cuesta decidir qué se pierde al simplificar y cómo se mapea a esquemas ricos. Se une con BIBFRAME y datos enlazados y con Metadatos en EPUB y PDF, donde estos campos simples aparecen dentro de los archivos.

**Evidencia:** Tabla de correspondencia entre campos Dublin Core y campos de una ficha ONIX · [Abrir la clase →](../classes/27/09/README.md)

### 10. Palabras clave y categorías en tiendas

¿Cómo ayudas a que la tienda muestre tu libro a quien lo busca? Las palabras clave son términos que describen tema, público y situación de lectura, y las categorías son los lugares del catálogo donde se muestra. Ejemplo: una novela histórica gana alcance al nombrar época y lugar. Cuesta no repetir el título ni prometer lo que el libro no ofrece. Las reglas de cada tienda cambian: verificar vigencia. Se conecta con Clasificaciones temáticas: BISAC, Thema, CDU, Dewey y con Sinopsis, texto de ventas y SEO.

**Evidencia:** Lista justificada de siete palabras clave y dos categorías para un título, con fecha de consulta · [Abrir la clase →](../classes/27/10/README.md)

### 11. Sinopsis, texto de ventas y SEO

¿Qué texto sirve a la vez a una persona lectora y a un buscador? La sinopsis cuenta de qué trata el libro; el texto de ventas ayuda a decidir; el SEO consiste en que la redacción use términos que la gente realmente busca. Ejemplo: una descripción que abre con el problema del público lector rinde más que una que abre con elogios. Cuesta evitar frases publicitarias y spoilers. Se conecta con Palabras clave y categorías en tiendas y con Descubribilidad en buscadores y catálogos.

**Evidencia:** Sinopsis larga y corta de un título, con una lista de términos buscables incorporados · [Abrir la clase →](../classes/27/11/README.md)

### 12. Metadatos para plataformas de autopublicación

¿Qué pide cada plataforma y qué se debe preparar antes? Las plataformas de autopublicación piden título, subtítulo, serie, autoría, descripción, categorías, palabras clave, derechos, precios por territorio y datos del archivo. Ejemplo: un subtítulo con palabras de relleno puede ser rechazado por incumplir normas. Cuesta mantener coherencia entre plataformas con campos distintos. Las condiciones cambian, así que hay que verificar vigencia. Se relaciona con Autopublicación y plataformas online (parte 23) y con Metadatos para librerías y distribuidores.

**Evidencia:** Ficha maestra y tabla de equivalencias campo a campo para dos plataformas · [Abrir la clase →](../classes/27/12/README.md)

### 13. Metadatos para librerías y distribuidores

¿Qué necesitan quienes compran y reciben el libro físico? Librerías y distribuidores trabajan con ISBN, formato, dimensiones, peso, disponibilidad, precio, descuento, fecha de publicación y estado del producto. Ejemplo: un peso mal indicado altera el cálculo de envío. Cuesta anticipar la fecha de publicación y comunicar cambios de precio a tiempo. Se conecta con ONIX para libros, con ISBN: estructura, asignación y errores y con Cadena de suministro, distribución y ventas en la parte 39.

**Evidencia:** Ficha de producto lista para enviar a un distribuidor, con dimensiones, peso, precio y fecha · [Abrir la clase →](../classes/27/13/README.md)

### 14. Metadatos para bibliotecas

¿Qué datos hacen que una biblioteca pueda adquirir y catalogar tu libro? Las bibliotecas esperan datos claros de título, autoría, edición, páginas, materia y, en muchos países, el depósito legal. Ejemplo: una página de créditos ordenada acelera la catalogación. Cuesta entender que la biblioteca puede describir el libro de otra forma que la tienda. Se conecta con Registros MARC, con Depósito legal y bibliotecas nacionales en la parte 30 y con Clasificaciones temáticas: BISAC, Thema, CDU, Dewey.

**Evidencia:** Página de créditos revisada con los datos que una biblioteca necesita para catalogar · [Abrir la clase →](../classes/27/14/README.md)

### 15. Calidad de metadatos y auditoría

¿Cómo sabes que tus datos están bien y no solo que existen? La calidad se mide con criterios: completitud, exactitud, coherencia entre canales, actualidad y formato válido. Ejemplo: auditar cien títulos y descubrir que quince tienen fechas de publicación contradictorias. Cuesta definir qué cuenta como error y qué como decisión. Se apoya en Qué son los metadatos y por qué importan y prepara Gestión de metadatos a escala y el Simulador: corregir un feed ONIX defectuoso.

**Evidencia:** Informe de auditoría con muestra, criterios, errores hallados y acciones correctivas · [Abrir la clase →](../classes/27/15/README.md)

### 16. Metadatos de accesibilidad y de derechos

¿Cómo declaras qué puede hacer cada persona lectora con tu libro y qué puede hacerse legalmente con él? Los metadatos de accesibilidad indican si hay descripciones de imágenes, navegación estructurada o formato adaptado; los de derechos indican licencia, territorios y restricciones. Ejemplo: un EPUB con textos alternativos declarados facilita su compra por centros educativos. Cuesta no declarar más de lo que el archivo cumple. Se relaciona con Digital publishing, EPUB y accesibilidad (parte 26) y con Propiedad intelectual y derechos (parte 36).

**Evidencia:** Declaración de accesibilidad y de derechos de un título, con la evidencia de cada afirmación · [Abrir la clase →](../classes/27/16/README.md)

### 17. Metadatos en EPUB y PDF

¿Qué datos lleva el archivo por dentro y cuáles puede ver el sistema que lo recibe? Un EPUB contiene un paquete con título, idioma, identificador y fecha; un PDF tiene propiedades de documento. Ejemplo: un PDF que conserva como título el nombre de un archivo temporal aparece mal en los buscadores. Cuesta recordar que el dato interno puede contradecir al externo. Se conecta con Metadatos de accesibilidad y de derechos y con Dublin Core y esquemas simples, que inspira buena parte de esos campos.

**Evidencia:** Archivo EPUB y PDF con metadatos internos corregidos y comprobados con un visor · [Abrir la clase →](../classes/27/17/README.md)

### 18. Datos de autoridad y control de nombres

¿Cómo evitas que la misma persona aparezca de cinco formas distintas? El control de nombres fija una forma preferida de nombre y registra variantes y identificadores. Ejemplo: un autor con apellidos compuestos figura bajo apellidos diferentes en cada tienda. Cuesta decidir la forma preferida cuando hay seudónimos o transliteraciones. Se relaciona con ISNI, GTIN y códigos de barras, con ISSN, DOI, ORCID y otros identificadores y con Control de autoridades en la parte 30.

**Evidencia:** Tabla de autoridad con forma preferida, variantes e identificadores de tres autorías · [Abrir la clase →](../classes/27/18/README.md)

### 19. Descubribilidad en buscadores y catálogos

¿Por qué una persona encuentra un libro y no otro con la misma búsqueda? La descubribilidad depende de que el dato exista, sea correcto, esté estructurado y se publique donde se busca: tiendas, catálogos, buscadores. Ejemplo: una página de libro con datos estructurados facilita que el buscador entienda título, autoría y formato. Cuesta medir resultados sin prometer posiciones. Se conecta con Sinopsis, texto de ventas y SEO y con Catálogos en línea (OPAC) y descubrimiento en la parte 30.

**Evidencia:** Prueba de búsqueda con diez consultas, resultados anotados y mejoras propuestas · [Abrir la clase →](../classes/27/19/README.md)

### 20. Gestión de metadatos a escala

¿Qué cambia cuando pasas de diez títulos a mil? A escala hace falta un sistema: una base maestra, validaciones automáticas, control de versiones, roles y un calendario de actualización. Ejemplo: cambiar el precio de una colección entera sin tocar ficha por ficha. Cuesta resistir la tentación de arreglar a mano en cada canal. Se apoya en Calidad de metadatos y auditoría y en ONIX para libros, y prepara Datos, analítica y economía editorial (parte 42).

**Evidencia:** Diseño de flujo de metadatos con fuente maestra, validación, responsables y frecuencia · [Abrir la clase →](../classes/27/20/README.md)

### 21. Proyecto: ficha de metadatos completa multicanal

Se entrega una ficha maestra de un título real o ficticio que sirve para cuatro destinos: tienda, distribuidor, biblioteca y archivo digital. Debe incluir identificadores, clasificaciones, descripción, palabras clave, derechos, accesibilidad y datos de producto, con el mapeo a cada canal. Criterio de aceptación: ningún campo contradice a otro, el ISBN y su código de barras son válidos y cada afirmación tiene respaldo. Cuesta mantener coherencia al adaptar textos. Integra lo visto desde ISBN: estructura, asignación y errores hasta Metadatos de accesibilidad y de derechos.

**Evidencia:** Ficha maestra más cuatro versiones por canal, con lista de verificación firmada · [Abrir la clase →](../classes/27/21/README.md)

### 22. Simulador: corregir un feed ONIX defectuoso

Recibes un feed ONIX con errores sembrados: un ISBN con dígito erróneo, un precio sin moneda, una fecha imposible, una clasificación inexistente y una afirmación de accesibilidad sin sustento. Tu tarea es localizar cada fallo, explicar su efecto en un canal y corregirlo. Criterio de aceptación: el archivo vuelve a validar y el informe justifica cada cambio. Cuesta no arreglar lo que no entiendes. Aplica ONIX para libros, Calidad de metadatos y auditoría y Metadatos para librerías y distribuidores.

**Evidencia:** Feed ONIX corregido más informe con cada error, su causa y su corrección · [Abrir la clase →](../classes/27/22/README.md)

## 🔑 Conceptos clave paso a paso

### Metadato, dato y registro

Un dato es un hecho suelto, como un título o un precio. Un metadato es un dato que describe a otro objeto, en este caso el libro. Un registro es el conjunto ordenado de metadatos de un objeto. Pensar así te ayuda a ver que una ficha de libro es un registro, y que cada campo debe responder a una pregunta concreta: quién, qué, cuándo, cómo, bajo qué condiciones.

### Identificar no es describir

Un identificador, como el ISBN o el DOI, es una etiqueta única que permite reconocer un objeto sin ambigüedad. Describir es explicar cómo es ese objeto. Un buen sistema usa ambas cosas: el identificador evita confundir dos libros y la descripción permite elegirlos. Un libro puede tener muchos identificadores a la vez, cada uno con su propósito.

### Esquemas y mapeo

Cada comunidad usa un esquema, es decir, una lista de campos y reglas: ONIX en el comercio, MARC en bibliotecas, Dublin Core en repositorios. Mapear es decir qué campo de un esquema corresponde a cuál de otro. Casi nunca hay equivalencia perfecta, así que se anota qué se pierde o se aproxima. Un mapeo bien documentado evita errores silenciosos.

### Vocabularios controlados

Un vocabulario controlado es una lista cerrada de valores permitidos, como los códigos de materia o de idioma. Evita que cada persona escriba lo mismo de modo distinto. Su costo es que no cubre todo y se actualiza por versiones. Por eso conviene guardar la versión usada y la fecha de consulta.

### Calidad como propiedad medible

Calidad de datos no significa «se ve bien». Se mide: ¿están todos los campos obligatorios?, ¿coinciden entre canales?, ¿se validan contra el esquema?, ¿están al día? Con una lista de criterios y una muestra, puedes dar un porcentaje de cumplimiento y decidir qué corregir primero.

### Una fuente de verdad

Si cada canal tiene su propia copia editada a mano, tarde o temprano se contradicen. La solución es una ficha maestra desde la cual se generan las demás. Cuando algo cambia, se cambia en un solo lugar y se propaga. Es más lento al inicio, pero ahorra errores cuando el catálogo crece.

## 🧪 Ejemplos guiados

### Ejemplo: revisar el ISBN de una edición nueva

Una editorial pequeña publica un ensayo en tapa blanda y EPUB. Pasos: 1) anota el ISBN de cada formato; 2) comprueba que sean distintos, porque son productos distintos; 3) calcula el dígito de control de cada uno con la regla de pesos alternos 1 y 3 y compáralo con el último dígito; 4) genera el código de barras y verifica que se lee con una aplicación de escaneo; 5) copia los mismos números en la página de créditos y en la ficha de distribución. Hallazgo posible: el EPUB comparte ISBN con la tapa blanda. Corrección: asignar uno nuevo antes de enviar nada. Conclusión: los identificadores se resuelven antes que cualquier otro metadato porque todo lo demás cuelga de ellos.

### Ejemplo: mapear una ficha a dos canales

Tienes una ficha maestra con título, subtítulo, autoría, materia, descripción de 600 caracteres y precio. Una tienda admite descripciones de hasta 4000 caracteres y la biblioteca no usa descripción comercial. Pasos: 1) lista los campos de la ficha; 2) para la tienda, copia título, subtítulo y descripción, y añade categorías; 3) para la biblioteca, traduce la materia a un código de clasificación y conserva autoría y edición; 4) anota lo que se pierde (la biblioteca no recibe el texto de ventas); 5) revisa que ambos canales muestren el mismo título y la misma fecha. Conclusión: el mapeo no es copiar; es decidir qué dato se usa, cuál se adapta y cuál se descarta.

### Ejemplo: auditoría rápida de cien fichas

Una distribuidora sospecha que sus fichas tienen errores. Pasos: 1) define criterios (ISBN válido, fecha coherente, precio con moneda, materia presente, descripción no vacía); 2) toma una muestra aleatoria de cien fichas; 3) revisa cada una y marca el criterio que falla; 4) cuenta fallos por criterio y por origen; 5) prioriza: primero lo que bloquea la venta (ISBN, precio), después lo que reduce la visibilidad (materia, descripción). Resultado posible: las fechas fallan por un formato distinto en una importación. Conclusión: una auditoría útil no solo cuenta errores, también encuentra la causa común que los produce.

## ⚠️ Errores frecuentes y malentendidos

| Error frecuente | Por qué ocurre | Cómo corregirlo |
|---|---|---|
| Usar el mismo ISBN para formatos distintos | Se piensa que el ISBN identifica la obra y no la edición y formato. | Asignar un ISBN a cada formato y registrar la relación entre ellos en la ficha. |
| Copiar la descripción de otra tienda sin revisarla | Se busca ahorrar tiempo y se hereda texto promocional o inexacto. | Redactar una descripción propia desde la ficha maestra y adaptar la longitud a cada canal. |
| Cambiar datos a mano solo en un canal | Es la vía más rápida cuando hay un error urgente. | Corregir primero en la ficha maestra y volver a generar las salidas para todos los canales. |
| Declarar accesibilidad que el archivo no cumple | Se rellena el campo para pasar una validación sin comprobar el archivo. | Declarar solo lo verificado y guardar la evidencia de cada afirmación. |
| Elegir categorías por popularidad y no por contenido | Se quiere aparecer donde hay más tráfico. | Escoger categorías que describan de verdad el libro y comprobar las reglas vigentes de la tienda. |
| Confundir nombre preferido con nombre de portada | No se distingue la forma de presentación de la forma normalizada. | Registrar ambas: la forma preferida para control de autoridad y la de portada como variante. |
| Olvidar la versión de las listas de códigos | Se supone que los códigos no cambian. | Anotar la versión y la fecha de consulta y revisar actualizaciones antes de cada envío grande. |
| No validar el archivo antes de enviarlo | Se confía en que, si se ve bien, está bien. | Pasar una validación contra el esquema y una revisión manual de campos críticos antes de cada envío. |

## 📖 Glosario del bloque

| Término | Inglés | Definición |
|---|---|---|
| **metadato** | metadata | Dato que describe un objeto, por ejemplo el título, el formato o el precio de un libro. |
| **ISBN** | ISBN | Número de 13 dígitos que identifica una edición y formato concretos de un libro. |
| **ISSN** | ISSN | Número que identifica una publicación seriada, como una revista. |
| **DOI** | DOI | Identificador persistente de un objeto digital que se resuelve a su ubicación actual. |
| **ORCID** | ORCID | Identificador único de una persona investigadora o autora. |
| **GTIN** | GTIN | Número comercial que identifica un producto y se representa en código de barras. |
| **ONIX** | ONIX | Estándar en formato XML para describir libros y su suministro en el comercio. |
| **MARC** | MARC | Formato de registro bibliográfico con campos numerados que usan las bibliotecas. |
| **BISAC** | BISAC | Lista de códigos de materia usada sobre todo en el comercio del libro norteamericano. |
| **Thema** | Thema | Esquema internacional de clasificación temática para el comercio del libro. |
| **vocabulario controlado** | controlled vocabulary | Lista cerrada de términos o códigos permitidos para un campo. |
| **control de autoridad** | authority control | Práctica de fijar una forma preferida para cada nombre o tema y enlazar sus variantes. |
| **mapeo** | mapping | Tabla que indica qué campo de un esquema corresponde a qué campo de otro. |
| **feed** | feed | Archivo de datos que se envía de forma periódica de un sistema a otro. |

Glosario general: [docs/GLOSARIO.md](../docs/GLOSARIO.md).

## ✅ Al terminar podrás

- Podrás explicar qué metadatos necesita un libro y para qué sirve cada grupo.
- Podrás verificar un ISBN y decidir cuándo corresponde asignar uno nuevo.
- Podrás elegir el identificador adecuado (ISBN, ISSN, DOI, ORCID, ISNI, GTIN) para cada objeto.
- Podrás clasificar un libro con un esquema temático y justificar el nivel de detalle.
- Podrás leer un registro ONIX y un registro MARC e identificar sus bloques principales.
- Podrás redactar una sinopsis útil para personas lectoras y buscadores sin frases publicitarias.
- Podrás armar una ficha maestra y adaptarla a plataformas, librerías y bibliotecas.
- Podrás auditar una muestra de fichas y priorizar las correcciones.
- Podrás declarar accesibilidad y derechos solo con lo que puedes comprobar.

## 🧵 El hilo entre las clases

El bloque empieza con una pregunta simple: ¿qué sabe el mundo sobre tu libro además del libro mismo? De ahí salen los identificadores, que son la forma de nombrar sin ambigüedad: el ISBN para la edición, el ISSN para la serie, el DOI para el objeto digital y el ORCID o el ISNI para las personas. Con esa base, las clasificaciones dicen de qué trata y sirven para ubicar el título en un mapa común.

Luego el bloque cambia de escala y pasa a los formatos de intercambio. ONIX lleva la ficha por el comercio, MARC y BIBFRAME la llevan por las bibliotecas y Dublin Core ofrece una versión sencilla para archivos y repositorios. Cada formato nació para una comunidad con necesidades distintas, y por eso el trabajo del equipo editorial consiste en traducir sin deformar.

La segunda mitad pone todo a trabajar. Las palabras clave, la sinopsis y las plataformas muestran cómo cada canal impone sus reglas. La auditoría, los datos de accesibilidad y derechos, los metadatos internos del archivo y el control de nombres convierten la ficha en un activo cuidado. El proyecto y el simulador cierran el recorrido: primero construyes una ficha completa, después corriges la de otra persona.

## 💬 Debates abiertos y límites

Un debate abierto es cuánto detalle conviene declarar. Algunas personas prefieren fichas minimalistas por rapidez; otras defienden fichas muy ricas porque aumentan la descubribilidad. Ninguna posición es correcta en todos los casos: depende del tipo de libro, del canal y de los recursos del equipo. Lo importante es que lo declarado sea cierto y coherente.

También hay discusión sobre el paso de MARC a modelos de datos enlazados como BIBFRAME. Quienes lo apoyan señalan que permite conectar obras, personas y ediciones; quienes dudan apuntan el costo de migrar sistemas y la fiabilidad de los enlaces. La convivencia entre ambos modelos durará años, y las prácticas varían por país e institución.

Las clasificaciones temáticas muestran sesgos de época y de región: lo que un esquema trata como tema central, otro lo coloca en la periferia. Y las políticas de las plataformas sobre palabras clave, categorías y uso de IA cambian con frecuencia, por lo que cualquier cifra o regla aquí debe verificarse en la fuente vigente. Este bloque describe prácticas profesionales; no es asesoría legal sobre derechos, depósito legal ni protección de datos, que dependen de la ley aplicable.

## 🎓 Cómo estudiar el bloque

Estudia el bloque con un libro concreto sobre la mesa. En cada clase, rellena el campo o el formato que estés viendo con los datos de ese libro. Así, al terminar tendrás una ficha viva, y no solo apuntes. Si no tienes un libro propio, usa uno ficticio con datos completos y acompáñalo de una carpeta de evidencias.

Un ritmo razonable son dos o tres clases por semana, con una pausa de repaso tras los identificadores y otra tras los formatos de intercambio. Si ONIX o MARC se resisten, no los memorices: lee un registro real campo por campo y pregunta qué respondería cada uno. Después compáralo con otro registro del mismo libro y anota diferencias.

Usa cada evidencia como autoevaluación. Antes de pasar a otra clase, comprueba si tu entregable cumple su criterio: ¿otra persona podría reproducir tu resultado? Si te apoyas en un asistente de IA para borradores o revisiones, declara su uso y verifica a mano los datos críticos, porque un modelo puede inventar códigos o reglas que parecen verosímiles.

Plantillas útiles: [evidencia de clase](../templates/evidencia-de-clase.md) · [declaración de uso de IA](../templates/declaracion-uso-ia.md) · [todas las plantillas](../templates/README.md). Evaluación: [rúbrica](../docs/rubrica-evaluacion.md) · [autoevaluación](../autoevaluaciones/README.md).

## 🏁 Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando se cumplan **todas** estas condiciones:

- [ ] Existe una ficha maestra completa de un título, con identificadores válidos y descripción propia.
- [ ] El ISBN y su código de barras de cada formato han sido verificados y son consistentes.
- [ ] La ficha se ha adaptado al menos a una plataforma, un distribuidor y una biblioteca con su mapeo documentado.
- [ ] Se ha leído y anotado un registro ONIX y un registro MARC de un mismo libro.
- [ ] Se ha realizado una auditoría de muestra con criterios, resultados y plan de corrección.
- [ ] Las declaraciones de accesibilidad y derechos están respaldadas por evidencia.
- [ ] El feed ONIX del simulador valida y el informe de correcciones está completo.
- [ ] Cualquier uso de IA queda declarado y los datos generados con ella fueron comprobados.

## 👥 Roles que más usan este bloque

- [Redactor/a y copywriter](../roles/redactor-copywriter.md)
- [Indexador/a y documentalista](../roles/indexador-documentalista.md)
- [Ingeniero/a de publicación digital (EPUB)](../roles/ingeniero-publicacion-digital.md)
- [Especialista en XML/JATS](../roles/especialista-xml-jats.md)
- [Especialista en metadatos e ONIX](../roles/especialista-metadatos-onix.md)
- [Bibliotecario/a y catalogador/a](../roles/bibliotecario-catalogador.md)
- [Especialista en IA editorial](../roles/especialista-ia-editorial.md)

## 🧩 Propuestas para completar el bloque

Tras el análisis del bloque, estas clases ampliarían su cobertura. Se registran como propuestas y se incorporan al currículo cuando se desarrollan ([cómo proponer](../CONTRIBUTING.md)).

| Clase propuesta | Motivo | Iría después de |
|---|---|---|
| Datos estructurados y marcado semántico en páginas de libro | La descubribilidad en buscadores depende de cómo se publican los datos en la web, un tema solo tocado de pasada. | Descubribilidad en buscadores y catálogos |

## 📚 Referencias y fuentes

Cómo leer el estado: **oficial** = norma, ley u organismo de referencia; **sugerida** = obra de partida **no consultada directamente en esta versión**: verifica la edición y la vigencia antes de citarla. Política general: [sources/README.md](../sources/README.md).

| Fuente | Qué respalda en este bloque | Estado |
|---|---|---|
| Agencia Internacional del ISBN, Manual del usuario del ISBN, edición vigente | Estructura, asignación y reglas del ISBN | oficial |
| EDItEUR, Especificación ONIX para libros y listas de códigos, versión vigente | Estructura de registros de producto y listas de códigos | oficial |
| EDItEUR, Thema: esquema internacional de clasificación temática, versión vigente | Clasificación temática para el comercio internacional | oficial |
| Biblioteca del Congreso de Estados Unidos, MARC 21 Format for Bibliographic Data | Campos, indicadores y subcampos de MARC | oficial |
| Dublin Core Metadata Initiative, Dublin Core Metadata Element Set | Conjunto básico de elementos descriptivos | oficial |
| ORCID, documentación de identificadores de personas investigadoras | Identificación de personas autoras e investigadoras | oficial |
| Fundación Internacional del DOI, DOI Handbook | Identificadores persistentes de objetos digitales | oficial |
| W3C, EPUB Accessibility, especificación vigente | Metadatos de accesibilidad en EPUB | oficial |
| Documentación de ayuda de las plataformas de autopublicación y de las tiendas consultadas | Reglas de campos, categorías y palabras clave (verificar vigencia) | sugerida |

Licencia del contenido educativo original: CC BY-NC-SA 4.0 ([LICENSE-CONTENT.md](../LICENSE-CONTENT.md)).

<!-- pie:inicio -->
---

<div align="center">

**[← 26 Digital publishing, EPUB y accesibilidad](26-digital-publishing-epub-y-accesibilidad.md) · [📚 Todos los bloques](../README.md#-los-50-bloques) · [🏠 README principal](../README.md) · [28 Publicación científica y editorial académica →](28-publicacion-cientifica-y-editorial-academica.md)**

**[Inicio](../README.md)** · **[Clases](../classes/README.md)** · **[Roles](../roles/README.md)** · **[Rutas](../paths/README.md)** ·
**[Glosario](../docs/GLOSARIO.md)** · **[Fuentes](../sources/README.md)** · **[Estado](../docs/ESTADO.md)** ·
**[Cambios](../CHANGELOG.md)** · **[Contribuir](../CONTRIBUTING.md)** · **[Seguridad](../SECURITY.md)** ·
**[Ayuda](../SUPPORT.md)** · **[Licencias](../LICENSING_AUDIT.md)**

<br>

Material educativo. No es asesoría legal ni garantiza empleo o ingresos.

**¿Te resulta útil? ⭐ Dale una estrella al repositorio.**

[![GitHub stars](https://img.shields.io/github/stars/vladimiracunadev-create/writing-publishing-and-editorial-program?style=social)](https://github.com/vladimiracunadev-create/writing-publishing-and-editorial-program/stargazers)

Hecho con 📚 y ☕ por [Vladimir Acuña](https://github.com/vladimiracunadev-create)

</div>
<!-- pie:fin -->
