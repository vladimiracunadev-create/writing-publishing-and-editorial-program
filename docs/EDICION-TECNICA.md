# 🧮 Edición técnica

> Guía sobre cómo editar y producir contenidos con ecuaciones, tablas, algoritmos, código, diagramas, referencias, unidades y datos, manteniendo exactitud y consistencia entre formatos.
> Para editores, correctores, autores técnicos y productores de libros científicos, manuales y documentación.

## 🧭 Por qué importa

En un texto técnico un error de signo, una unidad mal escrita o un fragmento de código roto puede invalidar el contenido. Además, estos materiales viajan entre formatos (Word, LaTeX, XML, EPUB, PDF) y cada conversión puede degradar fórmulas, tablas o figuras. La edición técnica combina rigor disciplinar, normalización y control de calidad reproducible.

## 🧩 Conceptos clave

| Término | Definición | Error común |
|---|---|---|
| Nomenclatura | Convenciones de nombres de variables, símbolos y términos. | Cambiar el símbolo de una magnitud entre capítulos. |
| Unidades | Sistema de medida y su escritura (símbolo, espacio, prefijos). | Mezclar sistemas o escribir símbolos como si fueran abreviaturas. |
| LaTeX | Lenguaje de composición con fuerte soporte matemático. | Convertir ecuaciones a imagen y perder accesibilidad. |
| MathML | Estándar de marcado para fórmulas en la web y en EPUB. | Suponer soporte uniforme en todos los lectores. |
| Algoritmo | Procedimiento descrito en pseudocódigo o código. | Mezclar notaciones sin definirlas. |
| Código fuente en el texto | Fragmentos mostrados en monoespaciada con resaltado. | Sin probar que el código funciona. |
| Figura | Diagrama, gráfico o imagen con pie y numeración. | Imágenes con texto ilegible en tamaños pequeños. |
| Tabla | Disposición de datos en filas y columnas. | Usar tablas para diagramar y no para datos. |
| Dataset | Conjunto de datos citable y reproducible. | Citarlo sin versión ni identificador. |
| Referencia cruzada | Mención a figura, tabla, ecuación o sección. | Numeración manual que se desfasa. |

## 🔧 Cómo se hace

1. **Fijar el estándar del libro**: guía de estilo técnica con notación, unidades, abreviaturas, formato de ecuaciones, código y figuras.
2. **Elegir el formato de origen**: procesador con estilos, Markdown con conversión o LaTeX, según complejidad matemática y colaboración.
3. **Normalizar el manuscrito**: numeración automática, referencias cruzadas, estilos para ecuación, código y nota.
4. **Revisar contenido técnico**: especialista que verifica fórmulas, derivaciones, código y datos; el editor no sustituye esa revisión.
5. **Revisar consistencia de símbolos y unidades** con una lista maestra y búsquedas sistemáticas.
6. **Preparar figuras y tablas**: formato vectorial cuando sea posible, texto legible, descripciones alternativas, datos fuente conservados.
7. **Gestionar referencias**: gestor bibliográfico, estilo de citación uniforme y verificación de enlaces o identificadores.
8. **Producir salidas**: PDF de impresión, [EPUB](EPUB-PROFESIONAL.md) con matemática accesible y, si procede, [XML JATS](JATS.md).
9. **QA técnico**: ejecutar el código, recompilar ecuaciones, comparar cifras con la fuente y probar en varios lectores.
10. **Registrar versiones y erratas** con control de cambios y [procedimiento de postpublicación](POSTPUBLICACION.md).

## ⚖️ Decisiones y criterios

| Situación | Opción | Cuándo conviene | Riesgo |
|---|---|---|---|
| Matemática intensiva | LaTeX | Equipo con experiencia | Barrera para autores no técnicos |
| Matemática ocasional | Editor de ecuaciones del procesador | Documentos con pocas fórmulas | Pérdida de calidad en conversión |
| EPUB con fórmulas | MathML con alternativa textual | Se prioriza accesibilidad | Soporte desigual entre lectores |
| Código en el texto | Bloques con resaltado y repositorio asociado | Lectores que ejecutan ejemplos | Código desactualizado respecto del repositorio |
| Datos reproducibles | Dataset depositado con identificador | Obras científicas | Datos sin licencia clara |
| Libros con muchas tablas | Tablas estructuradas con encabezados | Consulta y accesibilidad | Tablas como imagen |
| Documentación de software | Documentación versionada junto al código | Producto en evolución | Divergencia entre versiones |

## ⚠️ Errores frecuentes

- **Síntoma**: símbolos distintos para la misma magnitud. **Causa**: sin tabla de nomenclatura. **Corrección**: lista maestra y revisión por búsqueda.
- **Síntoma**: fórmulas ilegibles en el EPUB. **Causa**: imágenes de baja resolución. **Corrección**: MathML o imágenes vectoriales con texto alternativo.
- **Síntoma**: referencias cruzadas rotas. **Causa**: numeración manual. **Corrección**: campos automáticos.
- **Síntoma**: código que no compila. **Causa**: ejemplos no probados. **Corrección**: pruebas automáticas o ejecución en cada edición.
- **Síntoma**: unidades escritas de forma inconsistente. **Causa**: sin norma. **Corrección**: adoptar el sistema de unidades indicado en la guía y corregir.
- **Síntoma**: figuras con permisos pendientes. **Causa**: tomadas sin licencia. **Corrección**: tabla de permisos desde el inicio.

## ✅ Lista de verificación

- [ ] Guía de estilo técnica aprobada.
- [ ] Tabla de símbolos, unidades y abreviaturas.
- [ ] Numeración y referencias cruzadas automáticas.
- [ ] Revisión técnica por especialista registrada.
- [ ] Ecuaciones verificadas y accesibles.
- [ ] Código probado y asociado a una versión.
- [ ] Figuras con pie, numeración, resolución y texto alternativo.
- [ ] Tablas con encabezados y datos fuente conservados.
- [ ] Referencias normalizadas y comprobadas.
- [ ] Salidas probadas en varios lectores.
- [ ] Registro de erratas y versiones.

## 🎓 Dónde se aprende en el programa

- [Parte 47 · Edición educativa, técnica y especializada](../partes/47-edicion-educativa-tecnica-y-especializada.md).
- [Parte 28 · Publicación científica y editorial académica](../partes/28-publicacion-cientifica-y-editorial-academica.md).
- Clases recomendadas:
  - [47.05 · Edición técnica: manuales y documentación](../classes/47/05/README.md)
  - [47.06 · Documentación de software y APIs](../classes/47/06/README.md)
  - [19.25 · Corrección de textos técnicos](../classes/19/25/README.md)
  - [24.09 · LaTeX](../classes/24/09/README.md)
  - [28.15 · Figuras, tablas y datos suplementarios](../classes/28/15/README.md)
  - [28.16 · Datos abiertos y reproducibilidad](../classes/28/16/README.md)
  - [47.17 · Proyecto: manual técnico o texto educativo completo](../classes/47/17/README.md)

## 👥 Roles relacionados

[Editor académico y científico](../roles/editor-academico-cientifico.md) · [Especialista en XML y JATS](../roles/especialista-xml-jats.md) · [Ingeniero de publicación digital](../roles/ingeniero-publicacion-digital.md) · [Corrector ortotipográfico](../roles/corrector-ortotipografico.md) · [Divulgador científico](../roles/divulgador-cientifico.md)

## 📚 Referencias de partida

Verificar edición vigente antes de citar.

- Sistema Internacional de Unidades, publicación de la oficina internacional competente: verificar edición.
- Recomendaciones de W3C sobre MathML: verificar versión.
- Guías de estilo de la disciplina o de la revista destino.
- Documentación del gestor bibliográfico y del estilo de citación elegido.

---
[← Documentación](README.md) · [🏠 Programa](../README.md)
