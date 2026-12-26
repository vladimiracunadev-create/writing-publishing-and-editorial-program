<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 42 — Datos, analítica y economía editorial

**Programa Integral del Libro y la Edición · 50 bloques · 1097 clases · versión 0.1.0**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../CHANGELOG.md) [![bloque](https://img.shields.io/badge/bloque-42%2F50-7c5cff?style=flat-square)](README.md) [![clases](https://img.shields.io/badge/clases%20del%20bloque-18-1f6feb?style=flat-square)](#-las-clases) [![horas](https://img.shields.io/badge/horas%20aprox.-36-2e8b57?style=flat-square)](../docs/syllabus.md) [![estado](https://img.shields.io/badge/clases-fichas%20(plantilla)-e67e22?style=flat-square)](../docs/ESTADO.md) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) · [👋 Empieza](../docs/EMPIEZA-AQUI.md) · [📚 Los 50 bloques](../README.md#-los-50-bloques) · [📋 Clases](../classes/README.md) · [👥 Roles](../roles/README.md) · [🧭 Rutas](../paths/README.md) · [📖 Glosario](../docs/GLOSARIO.md) · [📎 Fuentes](../sources/README.md) · [❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

**[← 41 Historia del libro y de la edición](41-historia-del-libro-y-de-la-edicion.md) · [📚 Todos los bloques](../README.md#-los-50-bloques) · [🏠 README principal](../README.md) · [43 Crítica y teoría literaria →](43-critica-y-teoria-literaria.md)**

</div>

---
<!-- cabecera:fin -->

![Mapa de las 18 clases del bloque 42](../assets/diagramas/partes/42-mapa.svg)

> **En una frase:** Aprenderás a reunir, leer y presentar datos del libro, y a usarlos con prudencia para decidir sobre catálogo, precio, tirada y carrera de autor.

## 🧭 De qué trata

Este bloque trata de cómo tomar decisiones editoriales con evidencia en lugar de intuición sola. Un editor decide qué publicar, cuántos ejemplares imprimir, a qué precio vender y dónde invertir en promoción. Un autor decide si se autopublica, cómo fija el precio y qué campaña hacer. En ambos casos hay datos: ventas, devoluciones, lecturas, visitas, reseñas. El bloque enseña dónde están esos datos, cómo se leen y qué no dicen.

La primera mitad se ocupa de las fuentes y las herramientas básicas. Parte de las fuentes de datos editoriales, los indicadores de ventas y rotación, el análisis de mercado y los estudios de lectura. Sigue con el panel de control editorial, la analítica de plataformas de autopublicación y la analítica web y de campañas. Cierra esa etapa con las hojas de cálculo, la visualización y la estadística básica, que son el taller de trabajo de todo el resto.

La segunda mitad pasa a decidir y a entender el sistema. Aborda el pronóstico de ventas y de tirada, la elasticidad de precios, el análisis de catálogo y portafolio, y luego tres miradas económicas: la de la industria del libro, la del autor y la de las plataformas y sus algoritmos. Una clase dedicada a la ética y la privacidad de los datos recuerda que detrás de cada número hay personas lectoras, y el proyecto final reúne todo en un informe de analítica de un catálogo.

No hace falta ser matemático. Se usan operaciones simples, porcentajes, promedios y gráficos claros, y se insiste en razonar antes que en calcular. Muchos errores editoriales vienen de leer mal un número sencillo, como confundir ventas con ingresos o un pico con una tendencia. Se trabaja con hojas de cálculo comunes y con datos que puedes conseguir o simular; no se requieren programas especiales.

El bloque también marca límites. Un dato describe lo que pasó, no siempre por qué pasó. Los datos de ventas de muchos mercados son incompletos o privados, y las plataformas no muestran todo. Por eso se enseña a declarar qué datos se usan, de dónde vienen, qué faltan y con qué grado de confianza se concluye. Las cifras de mercado cambian: toda cifra concreta que uses debe llevar fuente y fecha de consulta.

## 📍 Por qué está en ese lugar de la ruta

![Lugar del bloque 42 en el programa](../assets/diagramas/partes/42-contexto.svg)

Este bloque se apoya en la parte de gestión: La editorial como empresa, Dirección y gerencia editorial, Cadena de suministro, distribución y ventas y Marketing del libro y comunidad. Da por sabido que conoces cómo funciona el negocio del libro y qué decisiones se toman. También se beneficia de Autor profesional y negocio y de Autopublicación y plataformas online, porque muchas de las analíticas que se tratan salen de esas plataformas. Aquí aprendes a medirlas.

Se ubica después de esas partes porque los datos solo cobran sentido cuando sabes qué preguntas hacerles. Una cifra de rotación no dice nada a quien no conoce el ciclo de un título, la devolución o el stock. Por eso las clases de análisis retoman conceptos ya vistos y los traducen a indicadores, tablas y gráficos con los que se puede trabajar y discutir.

Lo que habilita después es la evaluación y la carrera. Evaluación, portafolio y simuladores usa informes y decisiones basadas en datos como evidencia, y Carrera, innovación y proyecto final se apoya en la capacidad de dimensionar un proyecto editorial con números. Además, enlaza con Historia del libro y de la edición, que da perspectiva a las cifras, y con Ética, sostenibilidad y responsabilidad editorial, que fija límites al uso de datos de lectores.

## 🎒 Antes de empezar

Necesitas una hoja de cálculo (cualquiera sirve: de escritorio o en línea), una carpeta para guardar tus conjuntos de datos con fecha y fuente, y una libreta donde anotes preguntas antes de mirar números. Es recomendable contar con datos reales o simulados de un catálogo pequeño: ventas por título y mes, precios, tiradas y devoluciones. Si no tienes datos propios, usa los de ejemplo del repositorio o crea un conjunto ficticio claramente marcado como tal.

Usa las plantillas para registrar cada análisis: pregunta, fuente, fecha de consulta, método y conclusión con su grado de confianza. Si empleas un asistente de IA para limpiar datos, generar fórmulas o redactar un resumen, decláralo en la plantilla de uso de IA y verifica cada cálculo a mano o con una segunda fórmula. Una IA puede producir cifras plausibles pero inventadas, y en este bloque un número falso es un error grave.

## 🗺️ Mapa del bloque

El bloque tiene **18 clases** en **4 fases**. La figura muestra cada fase y el rango de clases que cubre; el mapa del principio muestra cada clase en su orden.

![Fases del bloque 42](../assets/diagramas/partes/42-fases.svg)

```mermaid
flowchart LR
  F0["Fuentes, indicadores y mercado<br/>clases 1–5"]
  F1["Plataformas, hojas de cálculo y estadística<br/>clases 6–10"]
  F2["Pronóstico, precio y catálogo<br/>clases 11–13"]
  F3["Economía, ética y proyecto<br/>clases 14–18"]
  F0 --> F1 --> F2 --> F3
```

## 📋 Las clases

| # | Clase | Evidencia que deja | Estado |
|--:|---|---|---|
| 1 | [42.01 · Fuentes de datos editoriales](../classes/42/01/README.md) | Inventario de diez fuentes con tipo, cobertura, fecha, costo, limitaciones y uso posible. | 📝 ficha (por desarrollar) |
| 2 | [42.02 · Indicadores de ventas y rotación](../classes/42/02/README.md) | Tabla de indicadores para tres títulos con fórmulas, valores y una lectura de cada diferencia. | 📝 ficha (por desarrollar) |
| 3 | [42.03 · Análisis de mercado del libro](../classes/42/03/README.md) | Informe de una página sobre un segmento con tamaño estimado, competidores, canales y fuentes citadas. | 📝 ficha (por desarrollar) |
| 4 | [42.04 · Estudios de lectura y hábitos](../classes/42/04/README.md) | Ficha crítica de un estudio de lectura con metodología, hallazgos, límites y uso editorial posible. | 📝 ficha (por desarrollar) |
| 5 | [42.05 · Panel de control editorial](../classes/42/05/README.md) | Panel de una hoja con ocho indicadores, definiciones, fuente, frecuencia y una decisión que cada uno apoya. | 📝 ficha (por desarrollar) |
| 6 | [42.06 · Analítica de plataformas de autopublicación](../classes/42/06/README.md) | Informe comparativo de los datos disponibles en tres plataformas con definiciones y fecha de consulta. | 📝 ficha (por desarrollar) |
| 7 | [42.07 · Analítica web y de campañas](../classes/42/07/README.md) | Plan de medición de una campaña con objetivo, métricas, fuente de datos y criterio de éxito. | 📝 ficha (por desarrollar) |
| 8 | [42.08 · Hojas de cálculo para editores](../classes/42/08/README.md) | Libro de cálculo con datos limpios, cinco fórmulas explicadas, una tabla dinámica y una hoja de documentación. | 📝 ficha (por desarrollar) |
| 9 | [42.09 · Visualización de datos editoriales](../classes/42/09/README.md) | Tres gráficos de un mismo conjunto con título, escala, lectura y una versión corregida de un gráfico engañoso. | 📝 ficha (por desarrollar) |
| 10 | [42.10 · Estadística básica para decisiones editoriales](../classes/42/10/README.md) | Cuaderno de ejercicios con cinco casos resueltos y una explicación de en qué caso no se debe concluir. | 📝 ficha (por desarrollar) |
| 11 | [42.11 · Pronóstico de ventas y de tirada](../classes/42/11/README.md) | Hoja de pronóstico con tres escenarios, supuestos escritos, tirada recomendada y riesgo de cada decisión. | 📝 ficha (por desarrollar) |
| 12 | [42.12 · Elasticidad de precios](../classes/42/12/README.md) | Análisis de un cambio de precio con unidades, ingresos antes y después y una conclusión con límites. | 📝 ficha (por desarrollar) |
| 13 | [42.13 · Análisis de catálogo y portafolio](../classes/42/13/README.md) | Matriz de catálogo con clasificación de veinte títulos y una acción propuesta y justificada para cada grupo. | 📝 ficha (por desarrollar) |
| 14 | [42.14 · Economía de la industria del libro](../classes/42/14/README.md) | Diagrama de reparto del precio de un libro con supuestos explícitos y fuente de cada porcentaje. | 📝 ficha (por desarrollar) |
| 15 | [42.15 · Economía del autor](../classes/42/15/README.md) | Modelo de punto de equilibrio de un libro con costos, precio, margen y ejemplares necesarios. | 📝 ficha (por desarrollar) |
| 16 | [42.16 · Economía de plataformas y algoritmos](../classes/42/16/README.md) | Análisis de dependencia de plataformas de un catálogo con riesgos, alternativas y fecha de consulta. | 📝 ficha (por desarrollar) |
| 17 | [42.17 · Ética y privacidad de datos](../classes/42/17/README.md) | Política de datos de una página con qué se recopila, para qué, cuánto tiempo y cómo se protege. | 📝 ficha (por desarrollar) |
| 18 | [42.18 · Proyecto: informe de analítica de un catálogo](../classes/42/18/README.md) | Informe de ocho a diez páginas con libro de cálculo, gráficos, recomendaciones y declaración de IA. | 📝 ficha (por desarrollar) |

## 📖 Clase por clase

Cada descripción responde a la pregunta de la clase, su idea central, un ejemplo, lo que suele costar y con qué se conecta. Las clases de este bloque son hoy **fichas de estudio** con plantilla común; su contenido propio está en el [ROADMAP](../ROADMAP.md).

### 01. Fuentes de datos editoriales

Responde a dónde se consiguen datos fiables sobre libros, ventas y lectores. Distingue datos propios (ventas, devoluciones, web), de terceros (paneles de venta, estadísticas de ISBN, organismos del libro, encuestas) y públicos (catálogos de bibliotecas, estadísticas oficiales). Un ejemplo: una editorial pequeña cruza sus ventas con el registro de títulos nuevos del país para ver su cuota. Lo que cuesta es valorar la calidad: muestra, fecha, definición y sesgo de cada fuente. Se conecta con Metadatos, identificadores y descubribilidad, con Análisis de mercado del libro y con Ética y privacidad de datos.

**Evidencia:** Inventario de diez fuentes con tipo, cobertura, fecha, costo, limitaciones y uso posible. · [Abrir la clase →](../classes/42/01/README.md)

### 02. Indicadores de ventas y rotación

Responde a qué números describen la salud de un título o de un catálogo. Se definen unidades vendidas, ingresos, devoluciones, ventas netas, rotación de inventario, días de stock y margen por título. Un ejemplo: dos títulos venden lo mismo, pero uno tiene devoluciones altas y deja menos ingreso neto. Cuesta no confundir ventas brutas con netas ni comparar periodos distintos. Se une a Cadena de suministro, distribución y ventas, a La editorial como empresa y a Panel de control editorial, que reúne estos indicadores.

**Evidencia:** Tabla de indicadores para tres títulos con fórmulas, valores y una lectura de cada diferencia. · [Abrir la clase →](../classes/42/02/README.md)

### 03. Análisis de mercado del libro

Responde a cómo es el espacio donde se compite: tamaño, segmentos, canales, tendencias y competidores. Se enseña a delimitar el mercado (género, idioma, formato, país), a estimar su tamaño con fuentes citadas y a ubicar la oferta propia. Un ejemplo: una editorial de divulgación científica compara sus títulos con los de otras casas en las mismas categorías. Cuesta distinguir mercado total de mercado alcanzable y evitar cifras sin fuente. Se vincula con Fuentes de datos editoriales, con Géneros y tipos de libros y con Marketing del libro y comunidad.

**Evidencia:** Informe de una página sobre un segmento con tamaño estimado, competidores, canales y fuentes citadas. · [Abrir la clase →](../classes/42/03/README.md)

### 04. Estudios de lectura y hábitos

Responde a quién lee, cuánto, en qué formato y por qué, según encuestas y estudios. Se aprende a leer una ficha técnica de encuesta (muestra, margen, preguntas, fecha) y a distinguir lectura por gusto, por estudio y por trabajo. Un ejemplo: una encuesta dice que el porcentaje de lectores creció, pero cambió la definición de lector y no son comparables. Cuesta interpretar resultados de estudios sin caer en generalizaciones. Se relaciona con Psicología del lector, con Análisis de mercado del libro y con Estadística básica para decisiones editoriales; las cifras deben llevar fuente y fecha.

**Evidencia:** Ficha crítica de un estudio de lectura con metodología, hallazgos, límites y uso editorial posible. · [Abrir la clase →](../classes/42/04/README.md)

### 05. Panel de control editorial

Responde a cómo reunir en una sola vista los números que importan para decidir. Se diseña un panel con pocos indicadores bien elegidos: ventas, rotación, devoluciones, cobertura de stock y novedades. Un ejemplo: un responsable abre el panel cada lunes y detecta que un título con alta devolución necesita una acción. Cuesta resistir la tentación de medir todo y no priorizar. Se une a Indicadores de ventas y rotación, a Dirección y gerencia editorial y a Visualización de datos editoriales, que mejora su lectura.

**Evidencia:** Panel de una hoja con ocho indicadores, definiciones, fuente, frecuencia y una decisión que cada uno apoya. · [Abrir la clase →](../classes/42/05/README.md)

### 06. Analítica de plataformas de autopublicación

Responde a qué datos entregan las plataformas de autopublicación y cómo interpretarlos. Se ven informes de ventas, páginas leídas, regalías, ranking y reseñas, y sus límites: definiciones propias, retrasos y falta de datos del lector. Un ejemplo: un autor observa que las páginas leídas suben tras una promoción y las ventas no. Cuesta que cada plataforma defina y publique distinto. Se conecta con Autopublicación y plataformas online, con Autor profesional y negocio y con Economía de plataformas y algoritmos; las condiciones y los informes cambian y deben verificarse.

**Evidencia:** Informe comparativo de los datos disponibles en tres plataformas con definiciones y fecha de consulta. · [Abrir la clase →](../classes/42/06/README.md)

### 07. Analítica web y de campañas

Responde a cómo medir si una web, un boletín o una campaña funcionan. Se trabajan visitas, fuentes de tráfico, conversión, costo por resultado y pruebas A/B sencillas. Un ejemplo: dos correos con distinto asunto se envían a mitades de la lista para ver cuál tiene más clics. Cuesta distinguir correlación de causa, no sacar conclusiones con listas muy pequeñas y respetar la privacidad en el seguimiento de lectores. Se une a Marketing del libro y comunidad, a Metadatos, identificadores y descubribilidad y a Ética y privacidad de datos.

**Evidencia:** Plan de medición de una campaña con objetivo, métricas, fuente de datos y criterio de éxito. · [Abrir la clase →](../classes/42/07/README.md)

### 08. Hojas de cálculo para editores

Responde a cómo usar la hoja de cálculo como herramienta diaria. Se practican tablas ordenadas, fórmulas de suma, promedio y porcentaje, tablas dinámicas, filtros, validación de datos y buenas prácticas de nombres y control de versiones. Un ejemplo: una tabla dinámica resume las ventas por género y mes en segundos. Cuesta la limpieza de datos: celdas mezcladas, fechas en texto, duplicados. Se vincula con Software y producción editorial, con Indicadores de ventas y rotación y con Visualización de datos editoriales.

**Evidencia:** Libro de cálculo con datos limpios, cinco fórmulas explicadas, una tabla dinámica y una hoja de documentación. · [Abrir la clase →](../classes/42/08/README.md)

### 09. Visualización de datos editoriales

Responde a cómo mostrar números para que se entiendan y no engañen. Se eligen tipos de gráfico según la pregunta, se cuidan escalas, títulos, colores y accesibilidad, y se evitan decoraciones que distorsionan. Un ejemplo: una barra truncada que exagera una diferencia pequeña se sustituye por una escala desde cero. Cuesta no sobrecargar y decidir qué comunicar. Se relaciona con Panel de control editorial, con Hojas de cálculo para editores y con Digital publishing, EPUB y accesibilidad, donde la accesibilidad también se aplica a los gráficos.

**Evidencia:** Tres gráficos de un mismo conjunto con título, escala, lectura y una versión corregida de un gráfico engañoso. · [Abrir la clase →](../classes/42/09/README.md)

### 10. Estadística básica para decisiones editoriales

Responde a qué conceptos estadísticos bastan para no engañarse. Se explican media, mediana, dispersión, muestra, correlación, causalidad y variabilidad aleatoria. Un ejemplo: un título vende un 20 por ciento más un mes, pero la variación normal de ese título es similar; no hay señal clara. Cuesta aceptar la incertidumbre y no sacar conclusiones con pocos datos. Se une a Estudios de lectura y hábitos, a Pronóstico de ventas y de tirada y a Elasticidad de precios, que la necesitan para razonar con prudencia.

**Evidencia:** Cuaderno de ejercicios con cinco casos resueltos y una explicación de en qué caso no se debe concluir. · [Abrir la clase →](../classes/42/10/README.md)

### 11. Pronóstico de ventas y de tirada

Responde a cuántos ejemplares conviene imprimir o cuánto se espera vender. Se usan series históricas, títulos comparables, preventas y escenarios (bajo, medio y alto), con márgenes de incertidumbre. Un ejemplo: para un libro nuevo se toman ventas de tres títulos similares y se ajusta por promoción prevista. Cuesta aceptar que el pronóstico es una estimación y que subestimar o sobreestimar tienen costos distintos. Se enlaza con Tipografía, diseño y producción física, que fija costos de impresión, con Cadena de suministro, distribución y ventas y con Estadística básica para decisiones editoriales.

**Evidencia:** Hoja de pronóstico con tres escenarios, supuestos escritos, tirada recomendada y riesgo de cada decisión. · [Abrir la clase →](../classes/42/11/README.md)

### 12. Elasticidad de precios

Responde a cómo cambia la demanda cuando cambia el precio. La idea central es que algunos títulos y públicos son muy sensibles al precio y otros casi no; se estima con pruebas, promociones pasadas o comparaciones. Un ejemplo: bajar el precio digital de un título de fondo aumenta unidades, pero reduce ingreso unitario, y se compara el efecto total. Cuesta separar el efecto del precio del de otras variables, como la promoción. Se une a Economía de la industria del libro, a Economía del autor y a Analítica de plataformas de autopublicación; los precios de plataformas deben verificarse.

**Evidencia:** Análisis de un cambio de precio con unidades, ingresos antes y después y una conclusión con límites. · [Abrir la clase →](../classes/42/12/README.md)

### 13. Análisis de catálogo y portafolio

Responde a qué títulos sostienen la editorial y cuáles conviene revisar. Se clasifican títulos por ingreso, margen, antigüedad y rotación, se aplica el principio de que pocos títulos concentran gran parte de las ventas y se decide qué reimprimir, reeditar o descatalogar. Un ejemplo: un título antiguo de bajo costo y venta constante se mantiene aunque no sea novedad. Cuesta separar valor económico de valor cultural, que también cuenta. Se vincula con Dirección y gerencia editorial, con Edición moderna: colecciones y bolsillo y con Pronóstico de ventas y de tirada.

**Evidencia:** Matriz de catálogo con clasificación de veinte títulos y una acción propuesta y justificada para cada grupo. · [Abrir la clase →](../classes/42/13/README.md)

### 14. Economía de la industria del libro

Responde a cómo se reparte el dinero a lo largo de la cadena del libro. Se estudia el precio de tapa y su distribución entre autor, editorial, distribución, librería, impresión e impuestos, junto con la concentración, la consignación y las devoluciones. Un ejemplo: un libro vendido en consignación obliga a la editorial a asumir el riesgo de devolución. Cuesta que los porcentajes varían por país, acuerdo y canal, y no deben tomarse como regla universal. Se une a Cadena de suministro, distribución y ventas, a La editorial como empresa y a Edición en el siglo XX: grandes casas.

**Evidencia:** Diagrama de reparto del precio de un libro con supuestos explícitos y fuente de cada porcentaje. · [Abrir la clase →](../classes/42/14/README.md)

### 15. Economía del autor

Responde a cómo un autor obtiene ingresos y cuánto cuesta producir un libro. Se tratan anticipos, regalías, ingresos por autopublicación, charlas, talleres, becas y costos de edición y promoción. Un ejemplo: un autor autopublicado calcula cuántos ejemplares debe vender para recuperar los costos de corrección, diseño e impresión. Cuesta ser realista, porque la mayoría de los libros vende poco; no se dan cifras de ingresos ni promesas. Se conecta con Autor profesional y negocio, con Autopublicación y plataformas online y con Historia de los derechos de autor.

**Evidencia:** Modelo de punto de equilibrio de un libro con costos, precio, margen y ejemplares necesarios. · [Abrir la clase →](../classes/42/15/README.md)

### 16. Economía de plataformas y algoritmos

Responde a cómo las plataformas y sus algoritmos influyen en qué libros se ven y se venden. Se explican las tiendas en línea, las recomendaciones, el efecto de reseñas y rankings, la dependencia de un solo canal y el poder de negociación de las plataformas. Un ejemplo: un cambio de política de una tienda altera la visibilidad de un catálogo entero. Cuesta que los algoritmos no son públicos y solo se infieren; las reglas cambian y se deben verificar. Se une a Metadatos, identificadores y descubribilidad, a Autopublicación y plataformas y a IA aplicada al ecosistema editorial.

**Evidencia:** Análisis de dependencia de plataformas de un catálogo con riesgos, alternativas y fecha de consulta. · [Abrir la clase →](../classes/42/16/README.md)

### 17. Ética y privacidad de datos

Responde a qué se puede hacer con los datos de lectores y autores y qué no. Se tratan consentimiento, minimización, anonimización, uso razonable de datos de compra y de lectura, y la normativa aplicable sobre datos personales, que depende del país. Un ejemplo: una editorial con boletín guarda solo los datos necesarios y permite darse de baja fácilmente. Cuesta equilibrar utilidad comercial y respeto de la intimidad; no es asesoría legal. Se vincula con Ética, sostenibilidad y responsabilidad editorial, con Analítica web y de campañas y con Psicología del lector.

**Evidencia:** Política de datos de una página con qué se recopila, para qué, cuánto tiempo y cómo se protege. · [Abrir la clase →](../classes/42/17/README.md)

### 18. Proyecto: informe de analítica de un catálogo

Es la entrega final del bloque: un informe sobre el catálogo de una editorial real, o uno simulado, con datos de al menos veinte títulos. Debe incluir pregunta de decisión, fuentes con fecha, limpieza de datos, indicadores, dos gráficos legibles, un pronóstico o análisis de precio, recomendaciones y límites. Criterio de aceptación: cada conclusión puede rastrearse hasta una tabla o fuente, se declaran los datos faltantes, se evitan afirmaciones causales sin respaldo y se incluye declaración de uso de IA. Integra todas las clases anteriores.

**Evidencia:** Informe de ocho a diez páginas con libro de cálculo, gráficos, recomendaciones y declaración de IA. · [Abrir la clase →](../classes/42/18/README.md)

## 🔑 Conceptos clave paso a paso

### Dato, indicador y decisión

Un dato es un valor registrado, como los ejemplares vendidos en una semana. Un indicador es un dato transformado para comparar, como la rotación o el porcentaje de devoluciones. Una decisión es lo que haces gracias a él. Para evitar análisis inútiles, parte siempre de la decisión y pregúntate qué indicador la apoyaría. Si no puedes nombrar la decisión, probablemente no necesitas ese número.

### Ventas brutas, netas y devoluciones

Las ventas brutas cuentan todo lo que salió hacia los puntos de venta. Las netas descuentan lo devuelto. En un sistema de consignación, un título puede parecer exitoso por sus envíos y fracasar cuando llegan las devoluciones. Por eso cualquier análisis debe aclarar de qué ventas habla y en qué periodo. Una tabla de brutas, devoluciones y netas por título lo resuelve y evita conclusiones apresuradas.

### Rotación y stock

La rotación indica cuánto tarda un inventario en venderse. Si una editorial imprime mil ejemplares y vende cien al mes, el stock dura diez meses. Un stock que no rota inmoviliza dinero y espacio; un stock insuficiente hace perder ventas. Para decidir reimpresiones, compara los días de stock con el tiempo que tarda una reimpresión. El cálculo es sencillo, pero exige datos fiables de ventas y de inventario.

### Correlación y causa

Dos cosas pueden subir juntas sin que una cause la otra. Una campaña coincide con un aumento de ventas, pero también coincidió con la temporada navideña. Para sospechar causa, pregunta si la causa precede al efecto, si hay explicación plausible y si se descartaron otras variables. Las pruebas sencillas, como comparar grupos o periodos, ayudan, pero casi nunca prueban de forma definitiva en un negocio tan pequeño.

### Escenarios e incertidumbre

Un pronóstico único engaña porque oculta la incertidumbre. Un escenario bajo, uno medio y uno alto muestran el rango razonable. Para armarlos, define supuestos escritos: ventas por mes, efecto de la promoción, estacionalidad. Luego decide con el peor caso en mente: ¿qué pérdida soportas? Así se convierte la incertidumbre en una decisión informada y no en un número falsamente preciso.

### Calidad y procedencia del dato

No todos los datos valen lo mismo. Antes de usar uno, registra quién lo produjo, cuándo, con qué definición y con qué cobertura. Un dato de una plataforma puede excluir ventas fuera de ella; una encuesta puede sobre representar a quienes ya leen. Anotar la procedencia no es burocracia: permite a otras personas reproducir tu análisis y a ti desconfiar a tiempo de lo que no se sostiene.

## 🧪 Ejemplos guiados

### Ejemplo: decidir una reimpresión

Una editorial tiene un título con trescientos ejemplares en stock. 1) Calcula las ventas netas de los últimos seis meses: sesenta al mes de promedio. 2) Calcula los días de stock: cinco meses. 3) Averigua que la reimpresión tarda dos meses. 4) Considera que se acerca una temporada alta y construye tres escenarios de venta. 5) Compara el costo de reimprimir mil con el de imprimir quinientos. 6) Decide reimprimir quinientos y anota el supuesto. Conclusión: la decisión no depende de un número aislado sino de stock, plazo, temporada y costo, y queda documentada para revisarla después.

### Ejemplo: leer una campaña de correo

Un autor envía un boletín a su lista y obtiene diez por ciento de clics. 1) Anota objetivo: ventas de un libro. 2) Registra tamaño de lista, aperturas y clics. 3) Compara con envíos anteriores y descubre que el promedio previo fue similar. 4) Revisa las ventas de la semana y ve un aumento pequeño. 5) Considera que otras acciones ocurrieron a la vez y no atribuye todo al correo. 6) Propone una prueba con dos asuntos distintos en el próximo envío. Conclusión: con datos limitados, la prudencia consiste en no atribuir causa y en diseñar una prueba que aporte información.

### Ejemplo: construir un punto de equilibrio para un autor

Una autora calcula si le conviene autopublicar. 1) Lista costos fijos: corrección, diseño, maquetación, ISBN y promoción. 2) Anota el precio de venta y el ingreso por ejemplar que recibe tras comisiones de la plataforma, verificando la política vigente. 3) Divide los costos fijos por el ingreso por ejemplar y obtiene los ejemplares necesarios. 4) Compara esa cifra con ventas de títulos similares. 5) Construye un escenario conservador. 6) Decide qué costos puede reducir sin perder calidad. Conclusión: el cálculo no garantiza ventas, pero muestra el riesgo y permite decidir con los ojos abiertos.

### Ejemplo: corregir un gráfico engañoso

Un informe muestra una barra que sube con una escala que empieza en noventa. 1) Se detecta que la diferencia real entre dos años es de tres por ciento. 2) Se rehace el gráfico con escala desde cero y la diferencia parece pequeña, como corresponde. 3) Se añade un título que dice lo que muestra y no lo que se quiere sugerir. 4) Se cambia el color por uno con contraste suficiente y se añade una etiqueta numérica. 5) Se escribe una línea de lectura debajo. 6) Se verifica con una persona que no conoce el tema. Conclusión: un gráfico honesto no impresiona, informa.

## ⚠️ Errores frecuentes y malentendidos

| Error frecuente | Por qué ocurre | Cómo corregirlo |
|---|---|---|
| Usar ventas brutas como si fueran ventas netas | No se descuentan devoluciones o no se explicita qué cuenta. | Separa brutas, devoluciones y netas en una tabla y declara cuál usas en cada conclusión. |
| Concluir causa a partir de coincidencia | Se atribuye un aumento a la última acción realizada. | Lista otras variables posibles, compara periodos o grupos y formula la conclusión como hipótesis. |
| Usar una cifra de mercado sin fuente ni fecha | Se copia de un artículo o de un asistente de IA. | Cita la fuente primaria, anota la fecha de consulta y marca como no verificada la cifra que no puedas rastrear. |
| Pronosticar con un solo número | Se busca precisión que los datos no permiten. | Presenta tres escenarios con supuestos y decide con base en el costo de equivocarse. |
| Gráficos con escalas truncadas o colores sin contraste | Se prioriza el impacto visual sobre la lectura. | Usa escala desde cero en barras, títulos descriptivos, contraste suficiente y verifica con otra persona. |
| Interpretar el precio de un solo cambio como elasticidad | No se controlan promoción, temporada ni novedades. | Compara con periodos sin otras acciones y declara el límite de la estimación. |
| Recoger datos de lectores sin necesidad ni aviso | Se piensa que más datos siempre es mejor. | Aplica minimización, informa para qué se usan, ofrece baja fácil y revisa la normativa aplicable. |
| Hojas de cálculo con datos sucios y sin documentación | Se trabaja rápido sin ordenar. | Limpia duplicados y formatos, usa una hoja de documentación con fuentes y fórmulas, y guarda versiones. |

## 📖 Glosario del bloque

| Término | Inglés | Definición |
|---|---|---|
| **indicador** | indicator | Número construido a partir de datos para comparar o seguir un aspecto del negocio. |
| **rotación de inventario** | inventory turnover | Rapidez con que se vende el stock en un periodo. |
| **devolución** | return | Ejemplar que la librería regresa a la editorial o distribuidora sin venderlo. |
| **venta neta** | net sales | Ventas brutas menos devoluciones. |
| **consignación** | consignment | Sistema en que la librería paga solo lo que vende y devuelve el resto. |
| **tirada** | print run | Cantidad de ejemplares que se imprimen de una edición. |
| **regalía** | royalty | Porcentaje que el autor recibe por la venta de su obra según el contrato. |
| **punto de equilibrio** | break-even point | Nivel de ventas en que los ingresos igualan los costos. |
| **elasticidad de precio** | price elasticity | Medida de cuánto cambia la demanda cuando cambia el precio. |
| **correlación** | correlation | Relación en que dos variables cambian juntas, sin implicar que una cause la otra. |
| **prueba A/B** | A/B test | Comparación de dos versiones de algo entre grupos similares para ver cuál funciona mejor. |
| **panel de control** | dashboard | Vista que reúne pocos indicadores clave para seguir un negocio. |
| **minimización de datos** | data minimization | Principio de recoger solo los datos personales necesarios para un fin definido. |

Glosario general: [docs/GLOSARIO.md](../docs/GLOSARIO.md).

## ✅ Al terminar podrás

- Podrás identificar y evaluar fuentes de datos editoriales indicando cobertura, fecha y sesgos.
- Podrás calcular e interpretar ventas netas, devoluciones, rotación y días de stock.
- Podrás delimitar un segmento del mercado del libro y estimar su tamaño con fuentes citadas.
- Podrás diseñar un panel de control con indicadores ligados a decisiones.
- Podrás limpiar datos y construir tablas dinámicas y gráficos legibles en una hoja de cálculo.
- Podrás distinguir correlación de causa y aplicar estadística básica sin sobreinterpretar.
- Podrás elaborar un pronóstico por escenarios y una recomendación de tirada.
- Podrás analizar un catálogo y proponer acciones por grupo de títulos.
- Podrás construir un punto de equilibrio para un libro y explicar sus supuestos.
- Podrás entregar un informe de analítica con límites, ética de datos y declaración de IA.

## 🧵 El hilo entre las clases

El bloque avanza de los datos a las decisiones. Primero responde dónde están los números (Fuentes de datos editoriales), qué miden (Indicadores de ventas y rotación) y en qué entorno se mueven (Análisis de mercado del libro y Estudios de lectura y hábitos). Luego los reúne en una vista útil con Panel de control editorial, de modo que quien dirige pueda mirar cada semana lo esencial.

La segunda etapa se centra en el oficio de manejar datos. Analítica de plataformas de autopublicación y Analítica web y de campañas muestran fuentes específicas; Hojas de cálculo para editores, Visualización de datos editoriales y Estadística básica para decisiones editoriales dan las herramientas para limpiar, mostrar y razonar. Con ellas se pasa a decidir: Pronóstico de ventas y de tirada, Elasticidad de precios y Análisis de catálogo y portafolio.

La última parte levanta la vista al sistema: Economía de la industria del libro, Economía del autor y Economía de plataformas y algoritmos explican por qué los números son como son y quién los controla. Ética y privacidad de datos pone límites, y Proyecto: informe de analítica de un catálogo une todo en un informe verificable.

## 💬 Debates abiertos y límites

Una discusión de fondo es cuánto debe guiar el dato a una editorial. Hay quienes defienden decidir por criterio literario y olfato, y quienes proponen decidir con modelos y métricas. La experiencia muestra que ambas cosas se complementan: los datos describen lo ocurrido, pero no dicen qué merece publicarse. Este bloque adopta la posición de usar datos para informar, no para sustituir, el juicio editorial, y esa postura es discutible.

Los datos editoriales son desiguales. En algunos países existen paneles de ventas y estadísticas oficiales detalladas; en otros, casi nada, y las editoriales pequeñas trabajan con sus propios registros. Los porcentajes de reparto del precio, los plazos de pago y las condiciones de consignación varían según país y contrato, y las políticas de plataformas cambian sin aviso. Toda cifra o condición concreta debe verificarse con fuente y fecha de consulta antes de usarla.

También hay tensiones éticas. Los datos de lectura pueden revelar intimidades, y las plataformas concentran información que los autores y editoriales no ven. El uso de datos personales está regulado de forma distinta según el lugar; este bloque no es asesoría legal y conviene consultar la normativa local. Por último, el uso de IA para analizar datos exige verificar cada cifra: un resultado plausible no es un resultado correcto.

## 🎓 Cómo estudiar el bloque

Estudia el bloque con datos en la mano. Después de leer cada clase, aplica la idea a un conjunto pequeño, propio o simulado, y registra pregunta, método y conclusión en la plantilla. Un ritmo útil son dos sesiones semanales de práctica con la hoja de cálculo y una de lectura y reflexión. Conviene mantener un solo libro de cálculo que crezca durante todo el bloque, para que el proyecto final surja de lo ya hecho.

Si una fórmula o un cálculo no cuadra, reduce el problema: usa tres títulos y dos meses, calcula a mano y compara con la hoja. Si un concepto estadístico se resiste, busca un ejemplo numérico muy pequeño. Si no tienes datos reales, simúlalos y márcalos como ficticios, para que nadie los confunda con información del mercado.

Usa la evidencia de cada clase como parte del informe final: la tabla de indicadores, el panel, el pronóstico y el punto de equilibrio se reaprovechan. Al terminar, haz una autoevaluación: toma una conclusión de tu informe y comprueba que puedes rastrearla hasta un dato, que declaraste su fuente y que señalaste su límite. Si no, vuelve a la clase correspondiente antes de entregar.

Plantillas útiles: [evidencia de clase](../templates/evidencia-de-clase.md) · [declaración de uso de IA](../templates/declaracion-uso-ia.md) · [todas las plantillas](../templates/README.md). Evaluación: [rúbrica](../docs/rubrica-evaluacion.md) · [autoevaluación](../autoevaluaciones/README.md).

## 🏁 Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando se cumplan **todas** estas condiciones:

- [ ] Existe un inventario de fuentes con cobertura, fecha, costo y limitaciones.
- [ ] Hay una tabla de indicadores con fórmulas y una lectura comentada de cada resultado.
- [ ] Existe un panel de una hoja con indicadores ligados a decisiones.
- [ ] El libro de cálculo contiene datos limpios, tablas dinámicas, gráficos legibles y una hoja de documentación.
- [ ] Hay un pronóstico por tres escenarios con supuestos escritos y una recomendación de tirada.
- [ ] Existe un modelo de punto de equilibrio y un análisis de catálogo con acciones propuestas.
- [ ] El informe final distingue datos de interpretaciones, declara datos faltantes y evita afirmaciones causales sin respaldo.
- [ ] Se incluye una política de datos y la declaración de uso de IA completa.

## 👥 Roles que más usan este bloque

- [Gerente comercial y de ventas](../roles/gerente-comercial-ventas.md)
- [Gerente de marketing editorial](../roles/gerente-marketing-editorial.md)
- [Analista de datos editoriales](../roles/analista-datos-editoriales.md)

## 🧩 Propuestas para completar el bloque

Tras el análisis del bloque, estas clases ampliarían su cobertura. Se registran como propuestas y se incorporan al currículo cuando se desarrollan ([cómo proponer](../CONTRIBUTING.md)).

| Clase propuesta | Motivo | Iría después de |
|---|---|---|
| Calidad y limpieza de datos editoriales | Los datos reales llegan desordenados y el bloque la menciona dentro de las hojas de cálculo, pero merece una clase propia con prácticas y listas de verificación. | Hojas de cálculo para editores |
| Proyección financiera y presupuesto de un título | Falta unir el pronóstico de ventas con costos, flujo de caja y presupuesto de un libro concreto. | Pronóstico de ventas y de tirada |

## 📚 Referencias y fuentes

Cómo leer el estado: **oficial** = norma, ley u organismo de referencia; **sugerida** = obra de partida **no consultada directamente en esta versión**: verifica la edición y la vigencia antes de citarla. Política general: [sources/README.md](../sources/README.md).

| Fuente | Qué respalda en este bloque | Estado |
|---|---|---|
| Cámara Chilena del Libro y organismos equivalentes de cada país, estadísticas del libro y registros de ISBN | Fuentes sectoriales para dimensionar mercado y producción de títulos; verificar disponibilidad y vigencia. | oficial |
| CERLALC (Centro Regional para el Fomento del Libro en América Latina y el Caribe), estudios sobre el libro y la lectura | Referencia regional sobre producción, comercio y hábitos de lectura. | oficial |
| Agencia Internacional del ISBN, Manual del usuario del ISBN (edición vigente) | Respalda el uso de identificadores para cruzar datos por título. | oficial |
| Edward Tufte, The Visual Display of Quantitative Information | Principios clásicos de visualización honesta de datos. | sugerida |
| Darrell Huff, Cómo mentir con estadísticas | Introducción clásica a los engaños habituales con números y gráficos. | sugerida |
| John Thompson, Merchants of Culture | Estudio sobre la economía y la estructura de la edición comercial angloamericana, con limitaciones de contexto. | sugerida |
| Documentación oficial de las plataformas de autopublicación y de las hojas de cálculo utilizadas | Define cómo se calculan los informes y las funciones; verificar vigencia y fecha de consulta. | sugerida |

Licencia del contenido educativo original: CC BY-NC-SA 4.0 ([LICENSE-CONTENT.md](../LICENSE-CONTENT.md)).

<!-- pie:inicio -->
---

<div align="center">

**[← 41 Historia del libro y de la edición](41-historia-del-libro-y-de-la-edicion.md) · [📚 Todos los bloques](../README.md#-los-50-bloques) · [🏠 README principal](../README.md) · [43 Crítica y teoría literaria →](43-critica-y-teoria-literaria.md)**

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
