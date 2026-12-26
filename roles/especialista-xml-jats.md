# 🧬 Especialista en XML/JATS

> Es quien estructura contenido académico y científico en XML (principalmente JATS) para que artículos, libros y actas se publiquen en múltiples formatos (HTML, PDF, EPUB), se depositen en repositorios e índices y sean reutilizables por máquinas.
> **No es** un desarrollador web general ni un editor de contenido: no decide qué se publica, sino cómo se marca, valida y entrega el contenido ya aprobado.
> **Nivel de entrada:** intermedio técnico · **Foco:** marcado XML, validación y flujos de producción editorial académica · **Formación/credenciales de referencia:** documentación, informática, edición científica o bibliotecología con conocimientos de XML.

## 🧭 Qué es y por qué importa

La publicación científica se basa cada vez más en un flujo "XML primero": el artículo se estructura una vez en XML semántico y de él se derivan las salidas. JATS (Journal Article Tag Suite), mantenido bajo el marco de NISO, es el estándar más difundido para artículos de revistas; existen familias asociadas para libros (BITS) y otras variantes. Un buen marcado permite depositar en PubMed Central, indexar en bases de datos y cumplir requisitos de interoperabilidad de repositorios.

El especialista recibe el manuscrito aceptado y los metadatos (autores, filiaciones, ORCID, financiamiento, licencias), los estructura, marca referencias y citas, vincula figuras y tablas, valida contra la DTD o el esquema, y produce las salidas. También mantiene las hojas de transformación (XSLT) y las reglas de calidad. Su trabajo reduce errores manuales y costos de producción a escala.

El perfil varía. En editoriales científicas grandes hay un equipo de producción con herramientas propias; en revistas universitarias o de acceso abierto, una persona puede coordinar el flujo con plataformas como OJS y proveedores externos; en servicios de composición se atienden muchas revistas con plantillas. En todos los casos importa la consistencia, la validación y el cumplimiento de requisitos de indexadores.

| Ámbito | Qué significa en la práctica | Cómo se demuestra |
|---|---|---|
| Marcado semántico | Estructurar front, body y back con etiquetas correctas | XML que valida y refleja fielmente el manuscrito |
| Metadatos y referencias | Autores, filiaciones, identificadores, licencias y bibliografía normalizada | Registros que pasan controles de indexadores |
| Transformaciones | XSLT y herramientas para generar HTML, PDF y EPUB | Salidas reproducibles desde el mismo XML |
| Control de calidad | Validación, reglas y chequeos automáticos | Informe de validación sin errores críticos |

## 🗓️ Un día en el cargo

| Momento | Actividad | Con quién trabaja |
|---|---|---|
| Mañana | Recibir artículos aceptados y revisar metadatos | Editor/a de revista |
| Media mañana | Marcar o convertir a JATS y normalizar referencias | Corrector/a, autores |
| Mediodía | Validar y resolver errores del esquema | Equipo técnico |
| Tarde | Generar salidas y revisar pruebas de página | Maquetador/a, ingeniero/a de publicación |
| Cierre | Depositar en repositorios e indexadores | Documentalista, editor/a académico |

## ⚖️ Qué decide, qué recomienda y qué ejecuta

| Decide | Recomienda | Ejecuta |
|---|---|---|
| Cómo se marca un elemento ambiguo dentro de las reglas | Perfil JATS y reglas de estilo del flujo | Marcado, validación y transformación |
| Si el archivo cumple requisitos técnicos de entrega | Cambios a la plantilla de manuscritos para facilitar el marcado | Depósito en repositorios y envío a indexadores |
| Qué herramientas de conversión se usan | Políticas de identificadores y licencias | Mantenimiento de XSLT y scripts |

El contenido y su aceptación corresponden al editor/a académico y al comité; las políticas de licencia, a la dirección de la revista.

## 📦 Entregables y evidencias

- XML JATS validado por artículo.
- Guía de estilo y perfil de marcado de la publicación.
- Hojas XSLT y scripts de conversión documentados.
- Informe de validación y de errores por lote.
- Salidas derivadas: HTML, PDF, EPUB y metadatos para indexadores.
- Registro de identificadores (DOI, ORCID) y verificación de enlaces.
- Archivo de preservación con XML y recursos asociados.

## 🧩 Competencias y herramientas

| Competencia | Nivel esperado (L0–L10) |
|---|---|
| XML, DTD/esquemas y JATS | L5 en semi-senior; L7 en senior |
| XSLT y automatización | L4–L7 |
| Normalización de referencias y metadatos | L4–L6 |
| Conocimiento de indexadores y repositorios | L4–L6 |
| Control de calidad y validación | L4–L6 |
| Comprensión de la publicación académica | L3–L5 |

| Herramientas y estándares | Uso |
|---|---|
| JATS (NISO Z39.96) y BITS | Marcado de artículos y libros |
| Editores XML y validadores | Edición y validación |
| XSLT, XPath, Python | Transformación y automatización |
| Crossref, ORCID, DOI | Identificadores y depósito |
| OJS y plataformas editoriales | Flujo de revistas |
| Gestores bibliográficos y estilos de citas | Normalización de referencias |

## 🔀 Cómo se diferencia de los roles vecinos

| Rol | Diferencia clave | Quién decide |
|---|---|---|
| [Editor/a académico y científico](./editor-academico-cientifico.md) | Decide contenido y aceptación; el especialista lo estructura | El editor/a académico |
| [Ingeniero/a de publicación digital (EPUB)](./ingeniero-publicacion-digital.md) | Se centra en EPUB y HTML; usa XML como entrada a veces | Producción digital |
| [Editor/a de revista y publicaciones seriadas](./editor-revista.md) | Gestiona el ciclo editorial; coordina con el especialista | Dirección de la revista |
| [Indexador/a y documentalista](./indexador-documentalista.md) | Organiza y recupera información; el especialista marca y entrega | Documentación y edición conjuntamente |
| [Especialista en metadatos e ONIX](./especialista-metadatos-onix.md) | Trabaja metadatos comerciales de libros; el especialista, metadatos académicos | Cada ámbito |

## 🎓 Ruta de formación en este programa

- [Parte 28 · Publicación científica y editorial académica](../classes/28/01/README.md)
  - [28.01 · Ecosistema de la publicación científica](../classes/28/01/README.md)
  - [28.10 · Plataformas editoriales: OJS y otras](../classes/28/10/README.md)
  - [28.11 · JATS XML: fundamentos](../classes/28/11/README.md)
  - [28.12 · Flujo de producción con XML](../classes/28/12/README.md)
  - [28.13 · Citas, referencias y gestores bibliográficos](../classes/28/13/README.md)
  - [28.17 · Indexación: Scopus, Web of Science, DOAJ, SciELO, Redalyc](../classes/28/17/README.md)
- [Parte 26 · Digital publishing, EPUB y accesibilidad](../classes/26/01/README.md)
  - [26.02 · EPUB: estructura y paquete](../classes/26/02/README.md)
  - [26.07 · Validación con EPUBCheck](../classes/26/07/README.md)
  - [26.09 · PDF accesible](../classes/26/09/README.md)
  - [26.10 · Accesibilidad: principios WCAG y EPUB Accessibility](../classes/26/10/README.md)
- [Parte 27 · Metadatos, identificadores y descubribilidad](../classes/27/01/README.md)
  - [27.03 · ISSN, DOI, ORCID y otros identificadores](../classes/27/03/README.md)
  - [27.09 · Dublin Core y esquemas simples](../classes/27/09/README.md)
  - [27.15 · Calidad de metadatos y auditoría](../classes/27/15/README.md)
  - [27.18 · Datos de autoridad y control de nombres](../classes/27/18/README.md)

## 📈 Progresión de carrera

- **Junior:** marca artículos con herramientas y plantillas, corrige errores de validación.
- **Semi-senior:** mantiene flujos completos, escribe transformaciones y coordina depósitos.
- **Senior:** diseña la arquitectura de producción de una editorial o de varias revistas, define perfiles JATS propios.
- **Dirección o especialización:** jefatura de producción académica, infraestructura de publicación abierta o consultoría en flujos XML.

Empleadores típicos: editoriales científicas, editoriales universitarias, consorcios de revistas, empresas de composición y repositorios institucionales. En dependencia el trabajo es más estable y especializado; como freelance se ofrece conversión y consultoría a revistas con recursos limitados.

## 🤝 Condiciones de trabajo

- Trabajo remoto muy frecuente y orientado a lotes.
- Remuneración: sueldo; en freelance, tarifa por artículo, por página o por hora; sin cifras de referencia aquí.
- Contratación: contrato de trabajo o de servicios; los scripts y transformaciones deben tener pactada su titularidad.
- Picos asociados a cierres de números y a plazos de indexación.

## ⚠️ Errores frecuentes, riesgos éticos y legales

- Marcar solo para que valide, sin reflejar fielmente la estructura del contenido.
- Referencias mal normalizadas que rompen el enlace a DOI o a bases de datos.
- Omitir licencias o declaraciones de financiamiento y conflictos de interés.
- Modificar el contenido del autor durante el marcado sin comunicarlo.
- No conservar el XML original ni versiones, dificultando correcciones y retractaciones (clase 28.20).
- Pasar por alto datos personales en metadatos o ficheros suplementarios (clase 42.17).
- Depender de una herramienta propietaria sin plan de salida.

## ✅ Señales de que estás listo/a

- Has marcado un artículo completo en JATS que valida.
- Escribiste al menos una transformación XSLT a HTML o a otro formato.
- Normalizas referencias y las vinculas a DOI.
- Entiendes los requisitos de al menos un indexador.
- Puedes explicar la diferencia entre DTD y esquema en tu flujo.
- Has generado un informe de calidad por lote.
- Documentaste tu perfil de marcado y reglas.
- Conoces los riesgos de retractación y corrección sobre el XML publicado.

## 📚 Referencias de partida

- JATS, ANSI/NISO Z39.96 (sugerida, verificar edición vigente).
- Documentación de JATS4R, recomendaciones de uso (sugerida, verificar vigencia).
- Documentación de Crossref y ORCID (sugerida, verificar vigencia).
- COPE, Committee on Publication Ethics, para integridad editorial (sugerida, verificar vigencia).
- Declaración de Budapest sobre acceso abierto (sugerida, verificar edición vigente).

[← Todos los roles](README.md) · [🏠 Programa](../README.md)
