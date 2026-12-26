# ♿ Accesibilidad editorial

> Guía para producir libros y publicaciones que puedan leerse con lectores de pantalla, ampliación, teclado, braille refrescable, voz sintética o adaptaciones tipográficas.
> Va dirigida a quien diseña, edita, maqueta o audita ebooks y PDF, y a quien debe cumplir requisitos de compra de bibliotecas, universidades y distribuidores.

## 🧭 Por qué importa

- **Es lectura, no decoración.** Una parte relevante de los lectores usa tecnología asistiva, y otra parte se beneficia de lo mismo (letra grande, contraste, lectura en movimiento).
- **Es requisito de mercado.** Bibliotecas, programas educativos y licitaciones piden cada vez más metadatos de accesibilidad y conformidad declarada; en la Unión Europea, la Directiva de Accesibilidad (European Accessibility Act) alcanza a los libros electrónicos (verificar edición vigente y calendario de aplicación).
- **Es más barata al inicio.** Un libro «nacido accesible» se resuelve en el flujo de edición; remediar un archivo ya cerrado multiplica el trabajo.
- **Marco internacional.** El Tratado de Marrakech facilita formatos accesibles para personas ciegas o con discapacidad para leer texto impreso; conviene conocer sus límites y su relación con las excepciones de derecho de autor (ver [Parte 36](../partes/36-propiedad-intelectual-y-derechos.md)).

## 🧩 Conceptos clave

| Término | Definición | Error común |
|---|---|---|
| Born accessible | Libro diseñado desde el manuscrito para ser accesible, sin remediación posterior | Creer que se logra «pasando un validador» al final |
| Estructura semántica | Uso de encabezados, listas, tablas y énfasis con su etiqueta real, no con formato visual | Simular títulos con negrita y tamaño |
| Orden de lectura | Secuencia lógica que sigue el lector de pantalla, distinta de la posición visual | Maquetar columnas o cajas que se leen en desorden |
| Texto alternativo | Descripción breve de una imagen con función informativa | Escribir «imagen de…» o repetir el pie de foto |
| Descripción extendida | Explicación larga de gráficos, mapas o diagramas complejos | Meter todo en el atributo alt |
| Navegación | Tabla de contenido, landmarks y números de página equivalentes a la edición impresa | Omitir la tabla navegable o dejarla con enlaces rotos |
| Metadatos de accesibilidad | Declaración de modos de acceso, características, peligros y resumen | Declarar «accesible» sin haber probado |
| Contraste y tipografía | Relación de luminancia, tamaño relativo, espaciado ajustable por el lector | Fijar colores y tamaños que bloquean la personalización |
| Lenguaje claro | Sintaxis y vocabulario comprensibles para el público objetivo | Confundirlo con simplificar el contenido |
| Tecnología asistiva | Lectores de pantalla, ampliadores, control por voz, braille | Probar solo con una herramienta |

## 🔧 Cómo se hace

1. **Define el nivel objetivo** con el cliente o la plataforma: WCAG (nivel A, AA o AAA según corresponda) y el perfil de accesibilidad de EPUB (verificar edición vigente de ambos).
2. **Estructura el manuscrito** con estilos semánticos desde el procesador de texto o el formato fuente; evita saltos de nivel de encabezado.
3. **Prepara las imágenes**: clasifica cada una como informativa, decorativa o compleja; redacta alt o descripción según función, no según apariencia.
4. **Controla el orden de lectura** y la navegación: tabla de contenido, listas de figuras, landmarks y, si el libro tiene equivalente impreso, la correspondencia de páginas.
5. **Cuida lo visual**: contraste suficiente, ninguna información solo por color, tipografía que respete el ajuste del dispositivo.
6. **Declara los metadatos** de accesibilidad coherentes con lo probado (ver [METADATOS](METADATOS.md) y [EPUB-PROFESIONAL](EPUB-PROFESIONAL.md)).
7. **Valida automáticamente** (EPUBCheck, verificadores de accesibilidad) y **prueba manualmente** con al menos dos lectores de pantalla y una app de lectura.
8. **Prueba con personas usuarias** cuando el proyecto lo permita; registra hallazgos y decisiones.
9. **Documenta** en una declaración de accesibilidad: qué se cumple, qué no y cómo reportar barreras.

## ⚖️ Decisiones y criterios

| Situación | Opción | Cuándo conviene | Riesgo |
|---|---|---|---|
| Libro principalmente textual | EPUB reflowable accesible | Casi siempre | Perder control del diseño |
| Libro muy ilustrado o infantil | Fixed layout con capa de texto y alt | Cuando el diseño es parte del contenido | Peor soporte en lectores; más trabajo de pruebas |
| Gráfico complejo | Alt breve + descripción extendida en el texto | Datos, mapas, esquemas | Duplicar contenido sin necesidad |
| PDF existente | Remediar etiquetado o ofrecer EPUB | PDF como único formato disponible | Etiquetado automático incorrecto |
| Matemáticas | MathML con respaldo | Textos científicos y educativos | Soporte desigual del lector |
| Audiolibro | Texto sincronizado o transcripción | Cuando se ofrece versión multimodal | Voz sintética sin revisión |
| Presupuesto limitado | Priorizar estructura, alt y navegación | Primera versión | Declarar más de lo probado |

## ⚠️ Errores frecuentes

- **Síntoma:** el lector de pantalla lee «imagen» sin sentido → **causa:** alt vacío o genérico en imágenes informativas → **corrección:** clasificar y describir según función.
- **Síntoma:** no se puede saltar entre capítulos → **causa:** tabla de contenido solo visual → **corrección:** navegación semántica con enlaces funcionales.
- **Síntoma:** el texto no se agranda → **causa:** tamaños fijos en píxeles → **corrección:** unidades relativas y ausencia de bloqueos.
- **Síntoma:** el PDF «pasa» pero es ilegible → **causa:** etiquetas automáticas sin revisión → **corrección:** revisar árbol de etiquetas y orden de lectura.
- **Síntoma:** reclamos de la biblioteca compradora → **causa:** metadatos que prometen más de lo cumplido → **corrección:** declarar solo lo verificado.
- **Síntoma:** tablas incomprensibles → **causa:** tablas usadas para maquetar o sin encabezados → **corrección:** tablas de datos con celdas de encabezado.

## ✅ Lista de verificación

- [ ] Estructura de encabezados lógica y sin saltos.
- [ ] Todas las imágenes clasificadas; las informativas tienen alt o descripción.
- [ ] Orden de lectura probado con lector de pantalla.
- [ ] Tabla de contenido y landmarks funcionales.
- [ ] Contraste verificado y color no es el único portador de información.
- [ ] Idioma declarado a nivel de documento y en pasajes en otra lengua.
- [ ] Tablas con encabezados; sin tablas de maquetación.
- [ ] Metadatos de accesibilidad coherentes con las pruebas.
- [ ] Validación automática sin errores relevantes.
- [ ] Prueba manual en al menos dos entornos.
- [ ] Declaración de accesibilidad y canal de contacto.

## 🎓 Dónde se aprende en el programa

Parte de referencia: [Parte 26 · Digital publishing, EPUB y accesibilidad](../partes/26-digital-publishing-epub-y-accesibilidad.md). Ver también [Parte 27 · Metadatos, identificadores y descubribilidad](../partes/27-metadatos-identificadores-y-descubribilidad.md).

- [26.09 · PDF accesible](../classes/26/09/README.md)
- [26.10 · Accesibilidad: principios WCAG y EPUB Accessibility](../classes/26/10/README.md)
- [26.11 · Texto alternativo y descripciones de imágenes](../classes/26/11/README.md)
- [26.12 · Estructura semántica y orden de lectura](../classes/26/12/README.md)
- [26.13 · Lectores de pantalla y pruebas con usuarios](../classes/26/13/README.md)
- [26.14 · Dislexia, baja visión y otras necesidades](../classes/26/14/README.md)
- [26.15 · Metadatos de accesibilidad](../classes/26/15/README.md)
- [26.22 · Auditoría de accesibilidad de un libro existente](../classes/26/22/README.md)

## 👥 Roles relacionados

[Especialista en accesibilidad editorial](../roles/especialista-accesibilidad.md) · [Ingeniero de publicación digital](../roles/ingeniero-publicacion-digital.md) · [Diseñador editorial y maquetador](../roles/disenador-editorial-maquetador.md) · [Especialista en metadatos y ONIX](../roles/especialista-metadatos-onix.md)

## 📚 Referencias de partida

- W3C, Web Content Accessibility Guidelines (WCAG) — verificar edición vigente.
- W3C, EPUB Accessibility y EPUB Accessibility Techniques — verificar edición vigente.
- DAISY Consortium, materiales de producción accesible — verificar.
- Tratado de Marrakech (OMPI) — verificar estado de ratificación por país.
- Directiva (UE) de Accesibilidad (European Accessibility Act) — verificar edición vigente.
- Ficha de trabajo: [ficha de metadatos](../templates/ficha-de-metadatos.md) y [checklist de prepublicación](../templates/checklist-prepublicacion.md).

[← Documentación](README.md) · [🏠 Programa](../README.md)
