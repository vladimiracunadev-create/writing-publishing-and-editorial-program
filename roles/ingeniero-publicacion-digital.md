# 💻 Ingeniero/a de publicación digital (EPUB)

> Es la persona que construye, valida y distribuye libros digitales (EPUB reflowable y de diseño fijo, conversiones para Kindle, PDF accesibles) a partir del contenido editorial, cuidando estructura, estilo, compatibilidad en lectores y metadatos.
> **No es** un maquetador de impresos ni un desarrollador web genérico: trabaja con estándares de publicación (EPUB, HTML, CSS) y con las limitaciones reales de los dispositivos de lectura.
> **Nivel de entrada:** inicial técnico · **Foco:** producción, validación y automatización de libros digitales · **Formación/credenciales de referencia:** conocimientos de HTML, CSS y XML; formación en diseño, informática, edición o documentación técnica.

## 🧭 Qué es y por qué importa

Un libro digital no es un PDF del libro impreso. Un EPUB es un paquete de documentos XHTML, hojas de estilo, imágenes, fuentes y metadatos, descrito por un archivo de paquete y navegable por una tabla de contenido. Su comportamiento depende del lector (aplicación, dispositivo, tienda), de modo que construir bien significa seguir los estándares y probar en varios entornos.

El ingeniero de publicación digital decide la estructura semántica (encabezados, listas, notas, figuras), escribe CSS prudente que tolere el reflujo, incrusta fuentes con licencia, agrega metadatos (incluidos los de accesibilidad) y valida con EPUBCheck. Además automatiza: un flujo con plantillas, scripts y conversión desde Markdown, Word o XML ahorra tiempo y reduce errores a escala de catálogo.

En una editorial grande, el rol convive con un equipo de producción y proveedores externos de conversión; en una editorial pequeña o de autoría independiente, una sola persona cubre desde el texto hasta la subida a las tiendas; en un proveedor de servicios se atienden muchos clientes con plantillas propias. En todos los casos la calidad se juzga por la experiencia de lectura y por la validez técnica.

| Ámbito | Qué significa en la práctica | Cómo se demuestra |
|---|---|---|
| Estructura semántica | Marcado limpio, orden de lectura, navegación y landmarks | EPUB que supera EPUBCheck y navega correctamente |
| Estilo y compatibilidad | CSS robusto en múltiples lectores y dispositivos | Pruebas en lectores y capturas documentadas |
| Metadatos y distribución | Metadatos EPUB, identificadores y carga a tiendas | Ficha de metadatos coherente en todos los canales |
| Automatización | Pipelines con plantillas y scripts repetibles | Repositorio de plantillas y registro de versiones |

## 🗓️ Un día en el cargo

| Momento | Actividad | Con quién trabaja |
|---|---|---|
| Mañana | Recibir manuscrito final y estilos; convertir a XHTML | Editor/a, maquetador/a |
| Media mañana | Ajustar CSS, tabla de contenido, notas e imágenes | Diseñador/a editorial |
| Mediodía | Validar con EPUBCheck y corregir errores | Equipo de QA |
| Tarde | Probar en lectores, aplicaciones y dispositivos | Especialista en accesibilidad |
| Cierre | Cargar a tiendas y distribuidores con metadatos | Especialista en metadatos |

## ⚖️ Qué decide, qué recomienda y qué ejecuta

| Decide | Recomienda | Ejecuta |
|---|---|---|
| Estructura técnica del EPUB y CSS | Reflowable o fixed layout según el contenido | Conversión, validación y empaquetado |
| Herramientas y flujo de producción | Qué elementos interactivos son viables | Pruebas y correcciones |
| Si un archivo está listo para distribuir | Política de DRM y marca de agua (decide la editorial) | Carga a plataformas |

El diseño visual lo define la dirección de arte; el contenido, edición; las políticas de distribución, la gerencia.

## 📦 Entregables y evidencias

- EPUB final validado, con informe de EPUBCheck.
- Hoja de estilos y plantilla reutilizable.
- Matriz de pruebas de lectores y dispositivos con hallazgos.
- Versiones derivadas: Kindle, PDF accesible, versión para plataformas.
- Metadatos incrustados y ficha para distribuidores.
- Documentación del flujo: scripts, versiones de herramientas, instrucciones.
- Registro de cambios y control de versiones del proyecto.

## 🧩 Competencias y herramientas

| Competencia | Nivel esperado (L0–L10) |
|---|---|
| HTML y CSS para EPUB | L5 en semi-senior; L7 en senior |
| Estructura EPUB y validación | L5–L7 |
| Accesibilidad básica de EPUB | L4–L6 |
| Automatización y conversión (Pandoc, scripts) | L4–L7 |
| Metadatos y distribución | L4–L6 |
| Pruebas y depuración en lectores | L4–L6 |

| Herramientas y estándares | Uso |
|---|---|
| EPUB 3 (W3C) y EPUBCheck | Formato y validación |
| Sigil, Calibre, Atticus, Vellum | Edición y conversión |
| Pandoc, Markdown, scripts | Pipelines automatizados |
| Kindle Create y herramientas de conversión de Amazon | Salida para Kindle |
| Git | Control de versiones |
| Lectores y aplicaciones de prueba | QA de compatibilidad |

## 🔀 Cómo se diferencia de los roles vecinos

| Rol | Diferencia clave | Quién decide |
|---|---|---|
| [Diseñador/a editorial y maquetador/a](./disenador-editorial-maquetador.md) | Maqueta para impresión; el EPUB es fluido y semántico | Dirección de arte en diseño; producción en técnica |
| [Especialista en accesibilidad editorial](./especialista-accesibilidad.md) | Audita y define requisitos de accesibilidad; el ingeniero los implementa | Accesibilidad en criterios; producción en ejecución |
| [Especialista en XML/JATS](./especialista-xml-jats.md) | Trabaja con XML científico y publicación académica | Edición académica |
| [Especialista en metadatos e ONIX](./especialista-metadatos-onix.md) | Gestiona metadatos de distribución; el ingeniero incrusta los de archivo | Metadatos en distribución |
| [Gerente de producción editorial](./gerente-produccion-editorial.md) | Coordina plazos y presupuesto de todos los formatos | Gerencia de producción |

## 🎓 Ruta de formación en este programa

- [Parte 26 · Digital publishing, EPUB y accesibilidad](../classes/26/01/README.md)
  - [26.02 · EPUB: estructura y paquete](../classes/26/02/README.md)
  - [26.03 · EPUB reflowable y fixed layout](../classes/26/03/README.md)
  - [26.04 · CSS para ebooks y compatibilidad en lectores](../classes/26/04/README.md)
  - [26.05 · Navegación, tabla de contenido y landmarks](../classes/26/05/README.md)
  - [26.07 · Validación con EPUBCheck](../classes/26/07/README.md)
  - [26.21 · Proyecto: EPUB3 accesible validado](../classes/26/21/README.md)
- [Parte 24 · Software y producción editorial](../classes/24/01/README.md)
  - [24.08 · Pandoc y conversión de formatos](../classes/24/08/README.md)
  - [24.20 · Sigil](../classes/24/20/README.md)
  - [24.21 · Calibre](../classes/24/21/README.md)
  - [24.22 · HTML/CSS para EPUB](../classes/24/22/README.md)
  - [24.27 · QA digital](../classes/24/27/README.md)
  - [24.29 · Proyecto EPUB + PDF](../classes/24/29/README.md)
- [Parte 27 · Metadatos, identificadores y descubribilidad](../classes/27/01/README.md)
  - [27.02 · ISBN: estructura, asignación y errores](../classes/27/02/README.md)
  - [27.09 · Dublin Core y esquemas simples](../classes/27/09/README.md)
  - [27.12 · Metadatos para plataformas de autopublicación](../classes/27/12/README.md)
  - [27.17 · Metadatos en EPUB y PDF](../classes/27/17/README.md)

## 📈 Progresión de carrera

- **Junior:** convierte y corrige EPUB sencillos, aplica plantillas y valida.
- **Semi-senior:** produce libros complejos (notas, tablas, fixed layout), mantiene plantillas y automatiza.
- **Senior:** diseña flujos de producción de una editorial, define estándares y forma al equipo.
- **Dirección o especialización:** jefatura de producción digital, publicación académica en XML, accesibilidad o desarrollo de herramientas internas.

Empleadores típicos: editoriales, empresas de conversión, distribuidores digitales, universidades y plataformas. En dependencia se trabaja con plantillas y flujos estables; como freelance, se ofrece conversión por título o por catálogo y se debe gestionar la relación con distintas editoriales.

## 🤝 Condiciones de trabajo

- Trabajo mayormente remoto, con revisiones asincrónicas.
- Remuneración: sueldo, o tarifa por título, por página o por hora en freelance; sin cifras de referencia aquí.
- Contratación: contrato de trabajo o de servicios; conviene pactar qué plantillas y scripts son propiedad de quién.
- Los picos coinciden con lanzamientos de catálogo y migraciones masivas.

## ⚠️ Errores frecuentes, riesgos éticos y legales

- Entregar un PDF convertido sin estructura, con texto no reflowable ni accesible.
- Fijar tamaños de fuente y márgenes que impiden el ajuste del lector.
- No incrustar o licenciar correctamente las fuentes.
- Omitir texto alternativo y metadatos de accesibilidad.
- Aplicar DRM sin informar sus implicaciones a la editorial y los lectores (clase 26.19).
- Subir a tiendas sin verificar que identificadores y metadatos coinciden con los del impreso.
- No conservar los archivos fuente ni documentar el flujo.

## ✅ Señales de que estás listo/a

- Has construido un EPUB 3 desde cero que valida sin errores.
- Tienes una plantilla CSS probada en varios lectores.
- Puedes convertir un original de Word o Markdown con un flujo reproducible.
- Has realizado pruebas con un lector de pantalla.
- Generas una versión para Kindle sin perder estructura.
- Mantienes un repositorio con control de versiones.
- Entiendes cuándo conviene fixed layout y cuándo no.
- Documentas tu proceso de modo que otro pueda repetirlo.

## 📚 Referencias de partida

- Especificaciones EPUB 3 del W3C (sugerida, verificar edición vigente).
- EPUBCheck, herramienta de validación mantenida por el W3C (sugerida, verificar versión vigente).
- EPUB Accessibility y WCAG, W3C (sugerida, verificar edición vigente).
- Guías de formato de las plataformas de venta de ebooks (consultar documentación vigente de cada plataforma).
- Liz Castro, *EPUB Straight to the Point* (sugerida, verificar edición vigente).

[← Todos los roles](README.md) · [🏠 Programa](../README.md)
