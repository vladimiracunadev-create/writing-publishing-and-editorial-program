# 🛠️ Software para escribir, editar y producir libros

> Guía para elegir y combinar herramientas de escritura, maquetación, EPUB y control de calidad según el flujo de trabajo, no por moda.
> Para autores, editores y productores que necesitan un conjunto de herramientas reproducible y sostenible.

## 🧭 Por qué importa

Una herramienta no hace un libro, pero una mala elección genera deuda: archivos propietarios que no se pueden migrar, estilos manuales que rompen la conversión a EPUB, versiones perdidas, colaboración caótica. El criterio central del programa es la competencia real: poder producir un manuscrito con estilos consistentes, un PDF de impresión correcto, un EPUB navegable y un paquete versionado, con la herramienta que sea.

## 🧩 Conceptos clave

| Término | Definición | Error común |
|---|---|---|
| Estilos | Formatos con nombre que definen la estructura (título, cita, nota). | Dar formato a mano en lugar de aplicar estilos. |
| Marcado ligero (Markdown) | Texto plano con convenciones simples de estructura. | Esperar maquetación precisa solo con Markdown. |
| LaTeX | Sistema de composición con control fino, usado en textos técnicos. | Usarlo sin necesidad en obras sin fórmulas ni notas complejas. |
| Maquetación (DTP) | Composición de páginas con retícula y control tipográfico. | Maquetar en un procesador de texto sin estilos. |
| EPUB reflowable | Formato digital que se adapta a la pantalla. | Diseñarlo como si fuera una página fija. |
| Preflight | Revisión técnica automática del PDF antes de imprenta. | Considerar suficiente «se ve bien en pantalla». |
| Control de versiones | Registro de cambios y recuperación de estados previos. | Guardar copias con nombres como «final_definitivo2». |
| Formato abierto | Especificación pública que permite abrir el archivo sin una herramienta concreta. | Ignorar la portabilidad al elegir. |
| Dependencia | Grado en que el flujo se rompe si una herramienta cambia o desaparece. | Evaluarla solo por precio. |

## 🔧 Cómo se hace

1. **Describir el flujo completo** de la obra: escritura, edición, corrección, maquetación, EPUB, PDF, entrega, archivo.
2. **Clasificar las necesidades**: texto narrativo, no ficción con notas, libro técnico, libro ilustrado, libro de poesía.
3. **Elegir la herramienta de escritura** según estilos, colaboración y exportación; sostener un único archivo maestro.
4. **Definir estilos y plantillas** antes de escribir mucho: título, subtítulo, cita, nota, dedicatoria, créditos.
5. **Elegir la ruta de producción**: procesador con plantilla, herramienta de libros sencilla, maquetación profesional, composición técnica o flujo basado en texto y conversión.
6. **Producir EPUB** con revisión del código, navegación y metadatos, y validarlo ([EPUB profesional](EPUB-PROFESIONAL.md)).
7. **Producir PDF de impresión** con dimensiones, sangrado, perfil de color y preflight.
8. **Controlar versiones y respaldos**: nomenclatura, copias en más de un lugar, registro de cambios.
9. **Documentar el flujo** para poder reproducirlo con otra persona o dentro de un año.

### Familias de herramientas que se estudian

| Familia | Herramientas de ejemplo |
|---|---|
| Escritura y organización | Word, Google Docs, LibreOffice Writer, Scrivener, Obsidian |
| Texto estructurado o técnico | Markdown, Pandoc, LaTeX, Git |
| Diseño y producción | Reedsy Studio, Atticus, Vellum, Adobe InDesign, Affinity Publisher, Scribus, Kindle Create |
| Imagen y vectores | Photoshop, GIMP, Illustrator, Inkscape |
| EPUB y QA | Sigil, Calibre, HTML/CSS, EPUBCheck, preflight de PDF |
| Gestión | Notion, Trello, Airtable, sistemas DAM |

## ⚖️ Decisiones y criterios

Se evalúa cada herramienta por curva de aprendizaje, control tipográfico, colaboración, automatización, formatos, plataforma, costo, accesibilidad y dependencia.

| Situación | Opción | Cuándo conviene | Riesgo |
|---|---|---|---|
| Novela con edición colaborativa | Procesador con control de cambios | Editor y autor trabajan en un mismo archivo | Formato manual que contamina la conversión |
| Manuscrito largo con estructura compleja | Herramienta de escritura por escenas o notas | Autor que reorganiza mucho | Exportaciones que exigen limpieza |
| Libro técnico con fórmulas y referencias | LaTeX o flujo Markdown con Pandoc | Equipos con perfil técnico | Curva de aprendizaje alta |
| Autopublicación con presupuesto bajo | Herramienta guiada para libros | Plantillas aceptables | Poco control tipográfico |
| Libro ilustrado o complejo | Maquetación profesional | Calidad de página prioritaria | Costo y necesidad de formación |
| Entrega a varias plataformas | Un EPUB validado más PDF | Distribución multicanal | Archivos distintos sin fuente única |
| Equipo distribuido | Sistema de gestión y carpeta compartida con nomenclatura | Varios colaboradores | Pérdida de versiones sin disciplina |

## ⚠️ Errores frecuentes

- **Síntoma**: el EPUB trae saltos y formatos raros. **Causa**: formato manual en el manuscrito. **Corrección**: limpiar, aplicar estilos y regenerar.
- **Síntoma**: el PDF cambia al abrir en otra máquina. **Causa**: fuentes no incrustadas. **Corrección**: incrustar fuentes y ejecutar preflight.
- **Síntoma**: pérdida de trabajo. **Causa**: un solo respaldo o ninguno. **Corrección**: regla de copias en al menos dos lugares distintos.
- **Síntoma**: versiones superpuestas. **Causa**: edición simultánea sin control. **Corrección**: un archivo maestro y política de edición.
- **Síntoma**: herramienta abandonada por el proveedor. **Causa**: dependencia no evaluada. **Corrección**: preferir formatos abiertos y exportar periódicamente.
- **Síntoma**: licencias vencidas a mitad del proyecto. **Causa**: sin inventario. **Corrección**: registrar licencias, renovación y alternativas.

## ✅ Lista de verificación

- [ ] Flujo descrito de punta a punta.
- [ ] Un archivo maestro identificado.
- [ ] Estilos definidos antes del trabajo masivo.
- [ ] Hoja de estilo compartida con el equipo.
- [ ] EPUB validado y probado en más de un lector.
- [ ] PDF con fuentes incrustadas, sangrado y preflight.
- [ ] Tabla de contenidos funcional.
- [ ] Imágenes con resolución y texto alternativo.
- [ ] Control de versiones y respaldos en dos o más ubicaciones.
- [ ] Inventario de licencias y alternativas.
- [ ] Documento de reproducción del paquete.

## 🎓 Dónde se aprende en el programa

- [Parte 24 · Software y producción editorial](../partes/24-software-y-produccion-editorial.md).
- [Parte 26 · Digital publishing, EPUB y accesibilidad](../partes/26-digital-publishing-epub-y-accesibilidad.md).
- Clases recomendadas:
  - [24.01 · Elegir herramientas: criterios y flujo de trabajo](../classes/24/01/README.md)
  - [24.02 · Word y estilos](../classes/24/02/README.md)
  - [24.07 · Markdown](../classes/24/07/README.md)
  - [24.08 · Pandoc y conversión de formatos](../classes/24/08/README.md)
  - [24.10 · Control de versiones con Git para textos](../classes/24/10/README.md)
  - [24.14 · Adobe InDesign](../classes/24/14/README.md)
  - [24.27 · QA digital](../classes/24/27/README.md)
  - [24.29 · Proyecto EPUB + PDF](../classes/24/29/README.md)

## 👥 Roles relacionados

[Diseñador editorial y maquetador](../roles/disenador-editorial-maquetador.md) · [Ingeniero de publicación digital](../roles/ingeniero-publicacion-digital.md) · [Especialista en preprensa](../roles/especialista-preprensa.md) · [Gerente de producción editorial](../roles/gerente-produccion-editorial.md) · [Jefe de proyectos editoriales](../roles/jefe-proyectos-editoriales.md)

## 📚 Referencias de partida

Verificar edición vigente antes de citar.

- Documentación oficial de cada herramienta: versión y fecha de consulta registradas por quien la use.
- Especificaciones abiertas de EPUB y de accesibilidad publicadas por W3C.
- Manual de estilo y hoja de estilo de la editorial.

---
[← Documentación](README.md) · [🏠 Programa](../README.md)
