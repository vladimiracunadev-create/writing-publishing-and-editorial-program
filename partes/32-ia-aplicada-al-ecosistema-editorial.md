<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 32 — IA aplicada al ecosistema editorial

**Programa Integral del Libro y la Edición · 50 bloques · 1097 clases · versión 0.1.0**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../CHANGELOG.md) [![bloque](https://img.shields.io/badge/bloque-32%2F50-7c5cff?style=flat-square)](README.md) [![clases](https://img.shields.io/badge/clases%20del%20bloque-26-1f6feb?style=flat-square)](#-las-clases) [![horas](https://img.shields.io/badge/horas%20aprox.-52-2e8b57?style=flat-square)](../docs/syllabus.md) [![estado](https://img.shields.io/badge/clases-fichas%20(plantilla)-e67e22?style=flat-square)](../docs/ESTADO.md) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) · [👋 Empieza](../docs/EMPIEZA-AQUI.md) · [📚 Los 50 bloques](../README.md#-los-50-bloques) · [📋 Clases](../classes/README.md) · [👥 Roles](../roles/README.md) · [🧭 Rutas](../paths/README.md) · [📖 Glosario](../docs/GLOSARIO.md) · [📎 Fuentes](../sources/README.md) · [❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

**[← 31 Localización, traducción e internacionalización](31-localizacion-traduccion-e-internacionalizacion.md) · [📚 Todos los bloques](../README.md#-los-50-bloques) · [🏠 README principal](../README.md) · [33 Investigación y documentación →](33-investigacion-y-documentacion.md)**

</div>

---
<!-- cabecera:fin -->

![Mapa de las 26 clases del bloque 32](../assets/diagramas/partes/32-mapa.svg)

> **En una frase:** Aprendes dónde la IA ayuda en el trabajo editorial, dónde falla, cómo registrar y auditar su uso, y cómo proteger derechos, confidencialidad y calidad.

## 🧭 De qué trata

Este bloque trata del uso de la inteligencia artificial en cada etapa del trabajo editorial: ideación, investigación, corrección, edición, traducción, portada, voz sintética y marketing. No promete que la IA haga el trabajo; examina qué puede hacer con utilidad, qué errores comete, qué riesgos legales y éticos trae y cómo se deja constancia de su uso para que una persona pueda responder por el resultado.

Sirve a quien escribe, edita, corrige, traduce, diseña o gestiona una editorial. Para unas personas, la IA es una herramienta de borrador; para otras, una amenaza a su oficio; para muchas, una decisión de política interna que hay que tomar. El bloque ofrece criterios para decidir cuándo usarla, cuándo no y cómo comprobar lo que produce.

La primera mitad define el vocabulario y recorre los usos por etapa: asistida frente a generada, ideación, investigación, consistencia, análisis semántico, corrección, edición asistida, alucinaciones y verificación de datos, traducción con revisión humana, imagen, voz y marketing. Cada clase muestra qué se gana y qué se verifica.

La segunda mitad se ocupa de los sistemas y sus límites: agentes y pipelines con intervención humana, copyright, procedencia y privacidad, políticas de plataformas, comparación entre humano, IA y ambos, auditoría, sesgos, datos de entrenamiento, detectores, métricas de calidad, seguridad de manuscritos y registro de procedencia. Termina con un proyecto humano más IA que se pueda auditar.

## 📍 Por qué está en ese lugar de la ruta

![Lugar del bloque 32 en el programa](../assets/diagramas/partes/32-contexto.svg)

Este bloque cierra el tramo técnico y de producción del programa. Llega después de Corrección y edición profesional (parte 19), porque para evaluar una corrección o edición asistida por IA necesitas saber cómo se hace bien sin ella. También se apoya en Metadatos, identificadores y descubribilidad (parte 27) y en Localización, traducción e internacionalización (parte 31), donde ya se vio la traducción con IA como caso particular.

Da por sabido que entiendes el flujo de un libro desde el original hasta la publicación y que conoces las obligaciones básicas de autoría, citas y derechos. No exige conocimientos de programación ni de aprendizaje automático; las ideas técnicas necesarias se explican en las propias clases.

Habilita varias partes posteriores. Propiedad intelectual y derechos (parte 36) profundiza en los derechos sobre obras generadas y datos de entrenamiento; Ética, sostenibilidad y responsabilidad editorial (parte 48) retoma el debate sobre trabajo, sesgos y transparencia; y Evaluación, portafolio y simuladores (parte 49) usa los registros y auditorías de este bloque.

## 🎒 Antes de empezar

Necesitas un texto propio, de entre dos y cinco mil palabras, con el que practicar, y acceso a una herramienta de IA generativa de tu elección, preferiblemente con una configuración que no use tus textos para entrenamiento. Revisa antes las condiciones de privacidad de la herramienta. Si no puedes usar una, el bloque funciona con ejemplos que otras personas hayan generado y que tú evalúas.

Trabaja con tres hábitos. Primero, no subas a una herramienta externa un manuscrito ajeno sin permiso ni datos personales de nadie. Segundo, guarda cada instrucción dada y cada resultado recibido para poder registrar la procedencia. Tercero, usa la plantilla de declaración de uso de IA del repositorio en todas tus entregas y comprueba a mano cualquier dato, cita o referencia que la IA produzca.

## 🗺️ Mapa del bloque

El bloque tiene **26 clases** en **4 fases**. La figura muestra cada fase y el rango de clases que cubre; el mapa del principio muestra cada clase en su orden.

![Fases del bloque 32](../assets/diagramas/partes/32-fases.svg)

```mermaid
flowchart LR
  F0["Fundamentos y usos por etapa<br/>clases 1–9"]
  F1["Medios, agentes y sistemas con humanos<br/>clases 10–15"]
  F2["Derechos, políticas y evaluación<br/>clases 16–23"]
  F3["Seguridad, procedencia e integración<br/>clases 24–26"]
  F0 --> F1 --> F2 --> F3
```

## 📋 Las clases

| # | Clase | Evidencia que deja | Estado |
|--:|---|---|---|
| 1 | [32.01 · IA y edición: panorama y vocabulario](../classes/32/01/README.md) | Glosario propio de quince términos con una definición simple y un ejemplo editorial de cada uno | 📝 ficha (por desarrollar) |
| 2 | [32.02 · IA asistida vs generada](../classes/32/02/README.md) | Tabla que clasifica diez usos reales como asistencia o generación, con justificación | 📝 ficha (por desarrollar) |
| 3 | [32.03 · Ideación con IA](../classes/32/03/README.md) | Sesión de ideación registrada con instrucciones, resultados, selección razonada y descartes | 📝 ficha (por desarrollar) |
| 4 | [32.04 · Investigación con IA](../classes/32/04/README.md) | Informe que contrasta diez afirmaciones de una IA con fuentes primarias y señala las inexistentes | 📝 ficha (por desarrollar) |
| 5 | [32.05 · Consistencia con IA](../classes/32/05/README.md) | Informe de consistencia de un texto largo con hallazgos confirmados y falsos positivos | 📝 ficha (por desarrollar) |
| 6 | [32.06 · Análisis semántico con IA](../classes/32/06/README.md) | Mapa temático de un texto generado con IA y contrastado con una lectura humana | 📝 ficha (por desarrollar) |
| 7 | [32.07 · Corrección asistida](../classes/32/07/README.md) | Corrección de una página con registro de cada sugerencia aceptada, rechazada y su motivo | 📝 ficha (por desarrollar) |
| 8 | [32.08 · Edición asistida](../classes/32/08/README.md) | Informe de edición de un capítulo con sugerencias de IA evaluadas y decisión final justificada | 📝 ficha (por desarrollar) |
| 9 | [32.09 · Alucinaciones y fact-checking](../classes/32/09/README.md) | Hoja de verificación de veinte datos generados con IA, con fuente y veredicto | 📝 ficha (por desarrollar) |
| 10 | [32.10 · Traducción + revisión humana](../classes/32/10/README.md) | Flujo documentado de un capítulo traducido con borrador, cotejo, correcciones y declaración | 📝 ficha (por desarrollar) |
| 11 | [32.11 · Imagen y portada con IA](../classes/32/11/README.md) | Brief de portada, tres opciones con y sin IA y comparación con criterios de derechos y calidad | 📝 ficha (por desarrollar) |
| 12 | [32.12 · Voz sintética](../classes/32/12/README.md) | Prueba de un minuto de audio sintético evaluado con criterios y nota sobre consentimiento y declaración | 📝 ficha (por desarrollar) |
| 13 | [32.13 · Marketing con IA](../classes/32/13/README.md) | Campaña breve con textos generados, revisados, corregidos y con registro de cambios | 📝 ficha (por desarrollar) |
| 14 | [32.14 · Agentes editoriales](../classes/32/14/README.md) | Especificación de un agente con tarea, herramientas, permisos, límites y puntos de aprobación | 📝 ficha (por desarrollar) |
| 15 | [32.15 · Pipeline multiagente + humano](../classes/32/15/README.md) | Diagrama de un pipeline con etapas, responsables, controles humanos y registro de cada paso | 📝 ficha (por desarrollar) |
| 16 | [32.16 · Copyright, procedencia y privacidad](../classes/32/16/README.md) | Lista de verificación legal y de privacidad para un uso de IA con puntos que requieren asesoría | 📝 ficha (por desarrollar) |
| 17 | [32.17 · Políticas de plataformas sobre IA](../classes/32/17/README.md) | Cuadro de políticas de tres plataformas con fecha de consulta, requisitos y acciones necesarias | 📝 ficha (por desarrollar) |
| 18 | [32.18 · Humano vs IA vs humano+IA](../classes/32/18/README.md) | Experimento de tres variantes de una misma tarea con criterios, resultados y conclusión | 📝 ficha (por desarrollar) |
| 19 | [32.19 · Auditoría de obra asistida](../classes/32/19/README.md) | Informe de auditoría de una obra asistida con hallazgos, riesgos y acciones correctivas | 📝 ficha (por desarrollar) |
| 20 | [32.20 · Sesgos y representación en modelos](../classes/32/20/README.md) | Prueba con diez instrucciones comparables, resultados analizados y medidas de corrección editorial | 📝 ficha (por desarrollar) |
| 21 | [32.21 · Datos de entrenamiento y licencias](../classes/32/21/README.md) | Cláusula modelo sobre IA para contratos de autoría, con notas para revisión legal | 📝 ficha (por desarrollar) |
| 22 | [32.22 · Detección de texto generado: límites](../classes/32/22/README.md) | Prueba de un detector con textos humanos, generados y mixtos, con tasas de error y conclusión | 📝 ficha (por desarrollar) |
| 23 | [32.23 · Evaluación y métricas de calidad editorial con IA](../classes/32/23/README.md) | Rúbrica con cinco criterios, muestra evaluada y resultados con límites de la medición | 📝 ficha (por desarrollar) |
| 24 | [32.24 · Seguridad y confidencialidad de manuscritos](../classes/32/24/README.md) | Política de seguridad para manuscritos con niveles de sensibilidad, herramientas permitidas y responsables | 📝 ficha (por desarrollar) |
| 25 | [32.25 · Registro de procedencia de intervenciones](../classes/32/25/README.md) | Hoja de registro de procedencia completada para un capítulo, con enlaces a las versiones guardadas | 📝 ficha (por desarrollar) |
| 26 | [32.26 · Proyecto humano+IA auditable](../classes/32/26/README.md) | Obra breve con registro de procedencia, declaración de uso de IA, verificación de datos y auditoría | 📝 ficha (por desarrollar) |

## 📖 Clase por clase

Cada descripción responde a la pregunta de la clase, su idea central, un ejemplo, lo que suele costar y con qué se conecta. Las clases de este bloque son hoy **fichas de estudio** con plantilla común; su contenido propio está en el [ROADMAP](../ROADMAP.md).

### 01. IA y edición: panorama y vocabulario

¿De qué se habla cuando se habla de IA en edición? Se distinguen modelos de lenguaje, modelos de imagen, voz sintética y sistemas que combinan herramientas, y se definen términos como instrucción, modelo, alucinación y entrenamiento. Ejemplo: un modelo de lenguaje predice texto verosímil, no consulta una verdad. Cuesta separar lo que hace de lo que parece hacer. Se conecta con IA asistida vs generada y con Alucinaciones y fact-checking, y sirve de base al resto del bloque.

**Evidencia:** Glosario propio de quince términos con una definición simple y un ejemplo editorial de cada uno · [Abrir la clase →](../classes/32/01/README.md)

### 02. IA asistida vs generada

¿Cuándo la IA ayuda y cuándo produce el texto? Asistir es corregir, sugerir o resumir sobre un texto humano; generar es producir contenido nuevo a partir de una instrucción. Ejemplo: pedir una lista de erratas es asistencia; pedir un capítulo es generación. Cuesta marcar el límite en los casos intermedios, como reescribir un párrafo. La distinción afecta a la autoría, a las políticas de plataformas y a la declaración. Se conecta con Copyright, procedencia y privacidad y con Políticas de plataformas sobre IA.

**Evidencia:** Tabla que clasifica diez usos reales como asistencia o generación, con justificación · [Abrir la clase →](../classes/32/02/README.md)

### 03. Ideación con IA

¿Puede la IA ayudar a pensar una idea de libro? Sirve como interlocutor para explorar enfoques, públicos y estructuras, aunque tiende a proponer lo más habitual. Ejemplo: se pide una lista de ángulos para un ensayo sobre bibliotecas y se descartan los más comunes. Cuesta no confundir cantidad con originalidad ni adoptar ideas sin comprobar si ya existen. Se conecta con Oficio de escribir (parte 6), con Escritura avanzada y voz propia (parte 17) y con Registro de procedencia de intervenciones.

**Evidencia:** Sesión de ideación registrada con instrucciones, resultados, selección razonada y descartes · [Abrir la clase →](../classes/32/03/README.md)

### 04. Investigación con IA

¿Puede la IA ser una herramienta de investigación? Puede orientar, resumir y sugerir términos de búsqueda, pero no es fuente primaria y puede inventar referencias. Ejemplo: se le pide una bibliografía y varias obras no existen. Cuesta resistir la tentación de aceptar lo que suena plausible. Toda afirmación debe contrastarse con una fuente verificable. Se conecta con Investigación y documentación (parte 33), con Alucinaciones y fact-checking y con Bibliotecología, catalogación y preservación (parte 30).

**Evidencia:** Informe que contrasta diez afirmaciones de una IA con fuentes primarias y señala las inexistentes · [Abrir la clase →](../classes/32/04/README.md)

### 05. Consistencia con IA

¿Cómo ayuda la IA a mantener coherencia en un texto largo? Puede detectar variaciones de nombres, fechas, cronologías, ortografía de términos o saltos de tono. Ejemplo: señala que un personaje cambia de color de ojos en el capítulo doce. Cuesta que no detecte todo y que marque falsas alarmas. Se conecta con Corrección y edición profesional (parte 19), con Construcción integral de un libro (parte 20) y con Corrección asistida.

**Evidencia:** Informe de consistencia de un texto largo con hallazgos confirmados y falsos positivos · [Abrir la clase →](../classes/32/05/README.md)

### 06. Análisis semántico con IA

¿Qué se puede analizar del sentido de un texto con IA? Se pueden extraer temas, entidades, tono, estructura de argumentos o agrupar pasajes similares. Ejemplo: se agrupan los capítulos de un ensayo por temas y se detecta una repetición. Cuesta no tomar la agrupación como verdad, pues depende del modelo y la instrucción. Se conecta con Lectura crítica y comprensión (parte 5) y con Evaluación y métricas de calidad editorial con IA.

**Evidencia:** Mapa temático de un texto generado con IA y contrastado con una lectura humana · [Abrir la clase →](../classes/32/06/README.md)

### 07. Corrección asistida

¿Hasta dónde llega una corrección con IA? Detecta erratas, concordancias y puntuación, pero también puede cambiar el sentido, normalizar de más o dar por válida una norma que no es. Ejemplo: cambia una forma regional correcta por otra estándar. Cuesta decidir qué sugerencias aceptar. Se compara siempre con una norma consultada. Se conecta con Lengua: gramática, ortografía y puntuación (parte 3), con Corrección y edición profesional (parte 19) y con Consistencia con IA.

**Evidencia:** Corrección de una página con registro de cada sugerencia aceptada, rechazada y su motivo · [Abrir la clase →](../classes/32/07/README.md)

### 08. Edición asistida

¿Qué papel tiene la IA en la edición de fondo? Puede resumir, señalar problemas de estructura o proponer reordenaciones, pero la decisión editorial sigue siendo humana. Ejemplo: sugiere mover un capítulo y la persona editora evalúa el efecto en el ritmo. Cuesta no ceder criterio ni homogeneizar la voz. Se conecta con Corrección y edición profesional (parte 19), con Construcción integral de un libro (parte 20) y con Edición asistida frente a Humano vs IA vs humano+IA.

**Evidencia:** Informe de edición de un capítulo con sugerencias de IA evaluadas y decisión final justificada · [Abrir la clase →](../classes/32/08/README.md)

### 09. Alucinaciones y fact-checking

¿Por qué una IA afirma cosas falsas con seguridad? Porque genera texto verosímil y no comprueba hechos; puede inventar citas, datos y referencias. Ejemplo: atribuye una frase famosa a otra persona. Cuesta detectar errores en temas que no conoces. El fact-checking contrasta cada dato con fuentes primarias y deja registro. Se conecta con Periodismo (parte 11), con Investigación con IA y con Edición con verificación de datos en Artículos, ensayo y no ficción (parte 12).

**Evidencia:** Hoja de verificación de veinte datos generados con IA, con fuente y veredicto · [Abrir la clase →](../classes/32/09/README.md)

### 10. Traducción + revisión humana

¿Cómo se combina la traducción automática con una persona revisora? Se genera un borrador, se coteja con el original, se corrige y se aprueba. Ejemplo: un borrador omite una negación y el cotejo lo detecta. Cuesta mantener atención en textos que suenan bien. El flujo se documenta y se declara. Se conecta con Traducción con IA: límites y revisión humana y con Revisión de traducción y cotejo en la parte 31, y con Registro de procedencia de intervenciones.

**Evidencia:** Flujo documentado de un capítulo traducido con borrador, cotejo, correcciones y declaración · [Abrir la clase →](../classes/32/10/README.md)

### 11. Imagen y portada con IA

¿Qué se debe considerar al usar imágenes generadas para una portada? Calidad, coherencia con el género, derechos, política de la plataforma y reacción del público. Ejemplo: una portada generada contiene detalles anatómicos erróneos que obligan a rehacerla. Cuesta saber qué derechos se obtienen y cómo afecta a ilustradoras e ilustradores. Se conecta con Tipografía, diseño y producción física (parte 25), con Copyright, procedencia y privacidad y con Políticas de plataformas sobre IA.

**Evidencia:** Brief de portada, tres opciones con y sin IA y comparación con criterios de derechos y calidad · [Abrir la clase →](../classes/32/11/README.md)

### 12. Voz sintética

¿Cuándo es adecuado usar una voz generada para un audiolibro? Reduce costos y plazos, pero plantea cuestiones de calidad, interpretación, consentimiento de la voz original y condiciones de las plataformas. Ejemplo: una guía práctica funciona con voz sintética; una novela con muchos personajes pierde matices. Cuesta evaluar la interpretación. Se conecta con Audiolibro y oralidad (parte 35) y con Políticas de plataformas sobre IA.

**Evidencia:** Prueba de un minuto de audio sintético evaluado con criterios y nota sobre consentimiento y declaración · [Abrir la clase →](../classes/32/12/README.md)

### 13. Marketing con IA

¿Qué ayuda ofrece la IA en la promoción de un libro? Puede redactar borradores de textos de ventas, publicaciones y correos, o segmentar mensajes. Ejemplo: genera diez titulares para un boletín y se elige uno tras revisarlo. Cuesta evitar el tono genérico, las promesas falsas y el uso de datos personales sin base. Se conecta con Marketing del libro y comunidad (parte 40) y con Sinopsis, texto de ventas y SEO en la parte 27.

**Evidencia:** Campaña breve con textos generados, revisados, corregidos y con registro de cambios · [Abrir la clase →](../classes/32/13/README.md)

### 14. Agentes editoriales

¿Qué es un agente de IA y qué tareas editoriales podría asumir? Es un sistema que encadena pasos con herramientas, por ejemplo buscar datos, revisar un archivo y producir un informe, con distinto grado de autonomía. Ejemplo: un agente comprueba que cada ISBN de una lista sea válido y avisa de errores. Cuesta definir qué se le permite hacer sin supervisión. Se conecta con Pipeline multiagente + humano y con Seguridad y confidencialidad de manuscritos.

**Evidencia:** Especificación de un agente con tarea, herramientas, permisos, límites y puntos de aprobación · [Abrir la clase →](../classes/32/14/README.md)

### 15. Pipeline multiagente + humano

¿Cómo se organizan varias herramientas y personas en un flujo? Se define cada etapa, quién la hace, qué entra y sale, y dónde interviene una persona con poder de rechazo. Ejemplo: borrador, verificación, corrección y revisión final, con registro en cada paso. Cuesta evitar la dilución de responsabilidad. Debe haber una persona que firma el resultado. Se conecta con Agentes editoriales, con Auditoría de obra asistida y con Registro de procedencia de intervenciones.

**Evidencia:** Diagrama de un pipeline con etapas, responsables, controles humanos y registro de cada paso · [Abrir la clase →](../classes/32/15/README.md)

### 16. Copyright, procedencia y privacidad

¿Qué riesgos legales trae el uso de IA? Intervienen derechos sobre el material de partida, la protección de lo generado, el origen de los datos de entrenamiento y los datos personales en las instrucciones. Ejemplo: subir un manuscrito ajeno a un servicio sin permiso puede violar un contrato. Cuesta que el marco legal difiere por país y cambia; no es asesoría legal. Se conecta con Propiedad intelectual y derechos (parte 36) y con Datos de entrenamiento y licencias.

**Evidencia:** Lista de verificación legal y de privacidad para un uso de IA con puntos que requieren asesoría · [Abrir la clase →](../classes/32/16/README.md)

### 17. Políticas de plataformas sobre IA

¿Qué piden las plataformas de venta y publicación respecto a la IA? Muchas exigen declarar contenido generado, limitan ciertos usos y cambian sus reglas con frecuencia. Ejemplo: una plataforma pide indicar si el texto o las imágenes fueron generados y distingue de la asistencia. Cuesta mantenerse actualizado. Hay que verificar la política vigente antes de cada publicación. Se conecta con IA asistida vs generada y con Metadatos para plataformas de autopublicación en la parte 27.

**Evidencia:** Cuadro de políticas de tres plataformas con fecha de consulta, requisitos y acciones necesarias · [Abrir la clase →](../classes/32/17/README.md)

### 18. Humano vs IA vs humano+IA

¿Cómo saber si una tarea rinde más con una persona, con IA o con ambas? Se compara calidad, tiempo, costo y riesgo con un criterio definido de antemano. Ejemplo: la corrección de erratas mejora con ayuda de IA, pero el juicio sobre la voz del autor se mantiene humano. Cuesta medir con justicia sin dar ventaja a una opción. Se conecta con Evaluación y métricas de calidad editorial con IA y con Auditoría de obra asistida.

**Evidencia:** Experimento de tres variantes de una misma tarea con criterios, resultados y conclusión · [Abrir la clase →](../classes/32/18/README.md)

### 19. Auditoría de obra asistida

¿Cómo se revisa una obra en cuyo proceso intervino la IA? Se reconstruye qué parte se hizo con ayuda, se contrastan datos y citas, se evalúan sesgos y derechos y se verifica la declaración. Ejemplo: se compara el registro de instrucciones con el texto final y se halla un párrafo sin revisar. Cuesta auditar sin un registro previo. Se conecta con Registro de procedencia de intervenciones y con Alucinaciones y fact-checking.

**Evidencia:** Informe de auditoría de una obra asistida con hallazgos, riesgos y acciones correctivas · [Abrir la clase →](../classes/32/19/README.md)

### 20. Sesgos y representación en modelos

¿Por qué los modelos reproducen estereotipos? Aprenden de datos que reflejan desequilibrios de época, idioma y región, y los reproducen al generar. Ejemplo: un modelo asigna profesiones según el género en un cuento. Cuesta detectar sesgos sutiles y corregirlos sin caer en otra simplificación. Se conecta con Ética, sostenibilidad y responsabilidad editorial (parte 48) y con Datos de entrenamiento y licencias.

**Evidencia:** Prueba con diez instrucciones comparables, resultados analizados y medidas de corrección editorial · [Abrir la clase →](../classes/32/20/README.md)

### 21. Datos de entrenamiento y licencias

¿Con qué se entrenan los modelos y qué relación tiene con los derechos de autoría? Se entrenan con grandes colecciones de textos e imágenes; la legalidad y las compensaciones están en discusión y varían por país. Ejemplo: una editorial decide si permite o prohíbe en sus contratos el uso de sus libros para entrenar. Cuesta seguir un panorama que cambia. Se conecta con Propiedad intelectual y derechos (parte 36) y con Copyright, procedencia y privacidad.

**Evidencia:** Cláusula modelo sobre IA para contratos de autoría, con notas para revisión legal · [Abrir la clase →](../classes/32/21/README.md)

### 22. Detección de texto generado: límites

¿Se puede saber con certeza si un texto fue generado por IA? Los detectores dan probabilidades, fallan con falsos positivos y negativos y pueden perjudicar a quien escribe en un segundo idioma. Ejemplo: un texto humano marcado como generado. Cuesta no usar un detector como prueba. La mejor evidencia es un registro de proceso. Se conecta con Registro de procedencia de intervenciones y con Ética, sostenibilidad y responsabilidad editorial (parte 48).

**Evidencia:** Prueba de un detector con textos humanos, generados y mixtos, con tasas de error y conclusión · [Abrir la clase →](../classes/32/22/README.md)

### 23. Evaluación y métricas de calidad editorial con IA

¿Cómo se mide si el resultado asistido por IA es bueno? Se definen criterios (exactitud, claridad, coherencia, estilo, costo, tiempo) y se aplican con una muestra y revisión humana. Ejemplo: se mide el porcentaje de erratas detectadas y el de falsos avisos. Cuesta evitar métricas que parecen precisas pero no miden lo importante. Se conecta con Humano vs IA vs humano+IA y con Calidad de metadatos y auditoría en la parte 27.

**Evidencia:** Rúbrica con cinco criterios, muestra evaluada y resultados con límites de la medición · [Abrir la clase →](../classes/32/23/README.md)

### 24. Seguridad y confidencialidad de manuscritos

¿Qué riesgo corre un manuscrito inédito al pasar por una herramienta externa? Puede almacenarse, usarse para mejorar el servicio o filtrarse. Ejemplo: una editorial prohíbe subir originales a servicios públicos y usa un entorno con condiciones contractuales. Cuesta equilibrar comodidad y protección. Se conecta con Copyright, procedencia y privacidad, con Agentes editoriales y con La editorial como empresa (parte 37).

**Evidencia:** Política de seguridad para manuscritos con niveles de sensibilidad, herramientas permitidas y responsables · [Abrir la clase →](../classes/32/24/README.md)

### 25. Registro de procedencia de intervenciones

¿Cómo se deja constancia de qué hizo la IA y qué hizo una persona? Se anota fecha, herramienta y versión, instrucción, resultado, revisión humana y decisión final. Ejemplo: una hoja de registro vinculada a cada capítulo. Cuesta mantener el hábito durante todo el proceso. Es la base de la auditoría y de la declaración, y se apoya en la plantilla de declaración de uso de IA del repositorio. Se conecta con Auditoría de obra asistida y con Pipeline multiagente + humano.

**Evidencia:** Hoja de registro de procedencia completada para un capítulo, con enlaces a las versiones guardadas · [Abrir la clase →](../classes/32/25/README.md)

### 26. Proyecto humano+IA auditable

Se entrega una obra breve o una sección de un libro producida con un flujo humano más IA: plan de uso, registro de procedencia, verificación de datos, declaración de uso, evaluación de calidad y auditoría final. Criterio de aceptación: una persona externa puede reconstruir qué hizo cada parte, los datos están verificados y los riesgos legales y de confidencialidad quedaron tratados. Cuesta mantener el registro. Integra desde IA asistida vs generada hasta Seguridad y confidencialidad de manuscritos.

**Evidencia:** Obra breve con registro de procedencia, declaración de uso de IA, verificación de datos y auditoría · [Abrir la clase →](../classes/32/26/README.md)

## 🔑 Conceptos clave paso a paso

### Modelo, instrucción y resultado

Un modelo es un sistema entrenado para producir texto, imagen o audio. La instrucción es lo que le pides. El resultado es lo que devuelve, que cambia si cambias la instrucción o el modelo. Por eso guardar las tres cosas permite repetir, evaluar y declarar lo que se hizo.

### Verosímil no es verdadero

Un modelo de lenguaje produce texto que suena correcto porque se parece a lo que ha visto. Eso no implica que sea cierto. Las alucinaciones son afirmaciones falsas que suenan seguras. La defensa es contrastar con fuentes primarias, sobre todo en cifras, citas, nombres y referencias.

### Asistir, generar y decidir

Hay tres verbos distintos. Asistir es ayudar a una persona a mejorar su trabajo. Generar es producir contenido nuevo. Decidir es elegir qué entra en la obra. La IA puede asistir y generar, pero decidir y responder por el resultado sigue siendo humano. Esta idea guía todo el bloque.

### Procedencia

La procedencia es la historia de cómo llegó una obra a su forma final: quién hizo qué, con qué herramienta y cuándo. Un registro de procedencia permite auditar, corregir errores, cumplir políticas y responder preguntas legales o éticas. Sin registro, esa historia se pierde.

### Humano en el circuito

Un flujo con humano en el circuito incluye puntos donde una persona revisa y puede detener el proceso. No basta con que exista; la persona debe tener tiempo, criterio y autoridad para rechazar. Un control humano de formalidad no protege de nada.

### Riesgo proporcional

No todos los usos tienen el mismo riesgo. Pedir sinónimos tiene poco; subir un manuscrito inédito o publicar datos médicos generados tiene mucho. Se asigna más control a lo que tiene más impacto: más verificación, más registro y más autorización.

## 🧪 Ejemplos guiados

### Ejemplo: verificar los datos de un capítulo escrito con ayuda de IA

Una autora usó IA para resumir fuentes de un capítulo sobre historia de la imprenta. Pasos: 1) extrae todas las afirmaciones comprobables: fechas, nombres, cifras y citas; 2) numéralas en una hoja; 3) busca para cada una una fuente primaria o secundaria fiable; 4) marca cada una como confirmada, corregida o no verificable; 5) reescribe lo corregido y elimina lo no verificable; 6) registra el resultado en el registro de procedencia. Hallazgo: tres referencias bibliográficas no existen. Conclusión: nada generado por IA entra en una obra sin verificarse, y el registro demuestra que se hizo.

### Ejemplo: decidir el nivel de control de un uso

Una editorial debe decidir cómo usar IA en tres tareas. Pasos: 1) lista las tareas: sugerir titulares, revisar erratas y resumir manuscritos recibidos; 2) para cada una, evalúa impacto, datos implicados y reversibilidad; 3) los titulares tienen bajo riesgo y revisión simple; 4) las erratas requieren cotejo por una persona; 5) resumir manuscritos implica datos confidenciales y se permite solo en un entorno aprobado con contrato; 6) documenta la política. Conclusión: el control crece con el riesgo; no se aplica la misma regla a todo.

### Ejemplo: comparar tres variantes de una tarea

Se quiere saber cómo corregir mejor un capítulo de 3000 palabras. Pasos: 1) define criterios: erratas detectadas, cambios indebidos y tiempo; 2) crea tres variantes: solo persona, solo IA y persona con IA; 3) antes de empezar, una persona prepara una lista de erratas sembradas; 4) cada variante corrige y se mide; 5) se contrastan resultados. Hallazgo posible: la variante combinada detecta más erratas con menos cambios indebidos, pero la IA sola introduce cambios de estilo. Conclusión: el mejor resultado no es automático, se mide con criterios previos y una muestra.

## ⚠️ Errores frecuentes y malentendidos

| Error frecuente | Por qué ocurre | Cómo corregirlo |
|---|---|---|
| Aceptar referencias y citas que genera la IA | Parecen reales y están bien formateadas. | Comprobar cada referencia en una fuente primaria o catálogo y eliminar las que no existan. |
| Subir manuscritos ajenos a servicios públicos | No se conocen las condiciones de uso ni la política de datos. | Pedir permiso, usar entornos aprobados con condiciones contractuales y no incluir datos personales. |
| No registrar la instrucción ni el resultado | Se considera una conversación informal. | Guardar fecha, herramienta, instrucción, resultado y revisión para poder auditar. |
| Usar un detector como prueba definitiva | Se confunde una probabilidad con una certeza. | Tratar el resultado como un indicio, pedir el registro del proceso y revisar con criterio humano. |
| Control humano de pura formalidad | Una persona firma sin revisar por falta de tiempo o de criterio. | Asignar tiempo, definir qué se revisa y dar a la persona autoridad para rechazar. |
| Declarar de menos o de más el uso de IA | No se distingue asistir de generar. | Aplicar una definición clara y la plantilla de declaración, y verificar la política de la plataforma. |
| Suponer que lo generado queda libre de derechos | Se piensa que nadie lo escribió. | Revisar la ley aplicable y los términos del servicio; consultar asesoría legal en usos comerciales. |
| Trasladar a todo el catálogo un resultado bueno en un caso | Se generaliza a partir de una prueba. | Evaluar con muestra variada, medir con criterios y documentar los límites. |

## 📖 Glosario del bloque

| Término | Inglés | Definición |
|---|---|---|
| **inteligencia artificial generativa** | generative AI | Sistemas que producen texto, imágenes o audio nuevos a partir de una instrucción. |
| **modelo de lenguaje** | language model | Sistema entrenado para predecir y producir texto. |
| **instrucción** | prompt | Texto con el que se le pide una tarea a un modelo. |
| **alucinación** | hallucination | Afirmación falsa o inventada que un modelo presenta con apariencia de verdad. |
| **datos de entrenamiento** | training data | Colección de ejemplos con la que se ajusta un modelo. |
| **procedencia** | provenance | Historia documentada de cómo se creó y modificó una obra. |
| **agente** | agent | Sistema que encadena pasos y usa herramientas para cumplir una tarea. |
| **humano en el circuito** | human in the loop | Diseño de un flujo con puntos de revisión y decisión de una persona. |
| **sesgo** | bias | Tendencia sistemática de un modelo a favorecer o perjudicar ciertos resultados o grupos. |
| **falso positivo** | false positive | Aviso que marca como problema algo que no lo es. |
| **verificación de datos** | fact-checking | Comprobación de afirmaciones contra fuentes fiables. |
| **voz sintética** | synthetic voice | Audio de habla producido por un sistema y no grabado por una persona. |
| **declaración de uso de IA** | AI use statement | Documento que informa qué herramientas de IA se usaron, para qué y con qué revisión. |

Glosario general: [docs/GLOSARIO.md](../docs/GLOSARIO.md).

## ✅ Al terminar podrás

- Podrás diferenciar asistencia y generación con IA y aplicar esa distinción a una declaración.
- Podrás usar la IA para ideación e investigación sin tomar sus resultados como fuente.
- Podrás verificar datos, citas y referencias generados con IA contra fuentes primarias.
- Podrás revisar un texto corregido o traducido con ayuda de IA y registrar cada decisión.
- Podrás evaluar una portada, un audio o un texto de marketing generado con criterios de calidad y derechos.
- Podrás diseñar un flujo con humano en el circuito, con puntos de control reales.
- Podrás identificar riesgos de copyright, privacidad, sesgo y confidencialidad y decidir qué requiere asesoría legal.
- Podrás consultar y resumir la política de plataformas sobre IA con fecha de consulta.
- Podrás mantener un registro de procedencia y auditar una obra asistida.

## 🧵 El hilo entre las clases

El bloque empieza por poner nombre a las cosas. Hay que entender qué es un modelo, por qué alucina y en qué se distingue asistir de generar. Con ese vocabulario, las clases siguientes recorren el trabajo editorial: ideación, investigación, consistencia, análisis, corrección y edición. En cada una se repite la misma pregunta: qué se gana, qué se pierde y qué debe comprobarse.

La siguiente parte salta de las tareas sueltas a los medios y sistemas. Traducción, imagen, voz y marketing muestran que cada producto tiene sus propios riesgos. Los agentes y los pipelines con humanos plantean la pregunta de quién responde cuando muchos pasos se encadenan, y la respuesta es que debe haber siempre una persona identificable que revisa y firma.

El tramo final reúne el marco que da sentido a todo lo anterior: derechos, políticas de plataformas, sesgos, datos de entrenamiento, detectores, métricas, seguridad y procedencia. El proyecto cierra el recorrido con una obra cuyo proceso puede reconstruirse, y esa capacidad de reconstruir es la idea que une todo el bloque.

## 💬 Debates abiertos y límites

Este es uno de los campos más discutidos del programa. Hay quien ve en la IA una herramienta que democratiza el acceso a ayudas editoriales y quien teme por el empleo, la calidad y la voz de la literatura. También se discute si el entrenamiento con obras protegidas es legítimo y cómo debería compensarse a quienes crearon esas obras. Las posiciones son diversas y los tribunales y las leyes de distintos países avanzan en direcciones distintas.

No existe consenso sobre cuánto debe declararse. Algunas plataformas diferencian entre contenido generado y asistido; otras piden declararlo todo. Algunas editoriales prohíben la IA generativa en sus contratos y otras la permiten con condiciones. El bloque propone una práctica prudente, declarar con claridad y verificar, pero no pretende que sea la única respuesta posible.

Los detectores de texto generado, las promesas de productividad y las comparaciones de calidad entre modelos cambian muy deprisa; cualquier dato aquí debe verificarse en su fuente vigente. Este bloque no es asesoría legal: derechos de autor, protección de datos, contratos y responsabilidad dependen de la ley aplicable y del caso concreto.

## 🎓 Cómo estudiar el bloque

Estudia con un texto propio y un cuaderno de registro. Cada vez que uses una herramienta de IA en una clase, anota qué le pediste, qué te devolvió y qué hiciste con ello. Al terminar el bloque, ese cuaderno será la base de tu proyecto y te mostrará dónde la IA te ayudó y dónde te hizo perder tiempo o cometer errores.

Un ritmo razonable son dos clases por semana y una semana de repaso después de la primera fase. Si algo se resiste, por ejemplo evaluar la calidad, reduce el problema: toma diez frases, corrígelas a mano y con IA y compara. Las pruebas pequeñas dan más aprendizaje que un experimento enorme sin criterios claros. Desconfía de tu propia primera impresión y vuelve a revisar al día siguiente.

Usa la evidencia de cada clase como autoevaluación: ¿otra persona podría reconstruir lo que hiciste y por qué? Mantén siempre la declaración de uso de IA al día. Las herramientas y políticas cambian, así que fecha todo lo que consultes y revisa de nuevo antes de publicar cualquier obra.

Plantillas útiles: [evidencia de clase](../templates/evidencia-de-clase.md) · [declaración de uso de IA](../templates/declaracion-uso-ia.md) · [todas las plantillas](../templates/README.md). Evaluación: [rúbrica](../docs/rubrica-evaluacion.md) · [autoevaluación](../autoevaluaciones/README.md).

## 🏁 Para dar el bloque por cerrado

Puedes dar el bloque por cerrado cuando se cumplan **todas** estas condiciones:

- [ ] Existe un glosario propio y una tabla que distingue asistencia y generación en usos reales.
- [ ] Se verificaron datos, citas y referencias de un texto generado con ayuda de IA.
- [ ] Hay informes de corrección o edición asistida con cada sugerencia evaluada.
- [ ] El flujo con humano en el circuito está diagramado con controles y responsables.
- [ ] Se completó una lista de verificación legal y de privacidad con los puntos de asesoría.
- [ ] Se resumieron las políticas de al menos tres plataformas con fecha de consulta.
- [ ] Existe una política de seguridad para manuscritos con niveles de sensibilidad.
- [ ] El proyecto final tiene registro de procedencia, declaración de uso de IA y auditoría externa.

## 👥 Roles que más usan este bloque

- [Especialista en IA editorial](../roles/especialista-ia-editorial.md)

## 🧩 Propuestas para completar el bloque

Tras el análisis del bloque, estas clases ampliarían su cobertura. Se registran como propuestas y se incorporan al currículo cuando se desarrollan ([cómo proponer](../CONTRIBUTING.md)).

| Clase propuesta | Motivo | Iría después de |
|---|---|---|
| Contratos editoriales con cláusulas de IA: autoría, entrenamiento y declaración | Se mencionan las cláusulas, pero conviene una clase dedicada con modelos comparados y puntos de negociación. | Datos de entrenamiento y licencias |
| Accesibilidad con IA: descripción de imágenes y texto alternativo con revisión | Es un uso editorial frecuente y de alto impacto que el bloque no trata de forma específica. | Imagen y portada con IA |

## 📚 Referencias y fuentes

Cómo leer el estado: **oficial** = norma, ley u organismo de referencia; **sugerida** = obra de partida **no consultada directamente en esta versión**: verifica la edición y la vigencia antes de citarla. Política general: [sources/README.md](../sources/README.md).

| Fuente | Qué respalda en este bloque | Estado |
|---|---|---|
| Unión Europea, Reglamento de Inteligencia Artificial (Reglamento (UE) 2024/1689) | Marco regulatorio europeo sobre sistemas de IA y transparencia | oficial |
| NIST, Artificial Intelligence Risk Management Framework (AI RMF 1.0) | Marco de gestión de riesgos de sistemas de IA | oficial |
| UNESCO, Recomendación sobre la ética de la inteligencia artificial, 2021 | Principios éticos internacionales sobre IA | oficial |
| Committee on Publication Ethics (COPE), posición sobre autoría e IA en publicaciones | Reglas de autoría y declaración de IA en publicación | oficial |
| Convenio de Berna para la Protección de las Obras Literarias y Artísticas, texto vigente | Marco internacional de derecho de autor | oficial |
| Bender, Gebru, McMillan-Major y Shmitchell. On the Dangers of Stochastic Parrots, 2021 | Crítica a los riesgos de los grandes modelos de lenguaje | sugerida |
| Políticas de contenido de IA de las plataformas de autopublicación y distribución consultadas (verificar vigencia) | Requisitos de declaración y límites de uso | sugerida |
| Organismos nacionales de derecho de autor, guías sobre obras generadas con IA (verificar vigencia) | Criterios de protección de lo generado según el país | sugerida |

Licencia del contenido educativo original: CC BY-NC-SA 4.0 ([LICENSE-CONTENT.md](../LICENSE-CONTENT.md)).

<!-- pie:inicio -->
---

<div align="center">

**[← 31 Localización, traducción e internacionalización](31-localizacion-traduccion-e-internacionalizacion.md) · [📚 Todos los bloques](../README.md#-los-50-bloques) · [🏠 README principal](../README.md) · [33 Investigación y documentación →](33-investigacion-y-documentacion.md)**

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
