# 🔤 Tipografía y composición del texto

> Guía sobre el oficio de componer texto para lectura continua: espaciado, retícula, jerarquía, justificación, OpenType y composición multilingüe.
> Dirigida a diseñadores, correctores, editores y autores que maquetan sus propios libros y quieren decisiones fundadas, no gustos.

## 🧭 Por qué importa

La tipografía es la interfaz del libro. Un texto mal compuesto cansa, hace perder el hilo y transmite poca confianza aunque el contenido sea excelente. Además, la composición interactúa con la corrección (comillas, rayas, espacios), con la accesibilidad (legibilidad, contraste, tamaño) y con la producción (márgenes, lomo, sangrado). Un criterio tipográfico compartido entre corrector, editor y maquetador evita retrabajo caro en pruebas.

## 🧩 Conceptos clave

| Término | Definición | Error común |
|---|---|---|
| Interletra (tracking) | Espaciado uniforme aplicado a un bloque de texto. | Aumentarlo en texto corrido para «ganar espacio» o «respirar». |
| Kerning (crenado) | Ajuste del espacio entre pares concretos de letras. | Aplicarlo a ojo en todo el cuerpo en lugar de usar el kerning métrico de la fuente. |
| Interlínea (leading) | Distancia vertical entre líneas base. | Fijarla en valor automático sin revisar con la medida de columna. |
| Retícula (grid) | Estructura de columnas, márgenes y líneas base. | Considerarla una jaula rígida y no una guía. |
| Mancha | Área ocupada por el texto en la página. | Decidir márgenes sin relacionarlos con encuadernación y formato. |
| Justificación | Alineación a ambos márgenes con espaciado variable. | Justificar columnas estrechas sin guionado y producir «ríos» de blanco. |
| Guionado (hyphenation) | División de palabras al final de línea según reglas de la lengua. | Usar el diccionario del idioma equivocado o permitir cortes que dañan la lectura. |
| Viudas y huérfanas | Líneas sueltas de un párrafo al inicio o final de página. | Los términos varían según la tradición; acordar la definición en la hoja de estilo. |
| Ríos | Canales de espacio blanco que se alinean verticalmente en el texto justificado. | Corregirlos solo con interletra negativa, que deteriora la textura. |
| OpenType | Formato de fuente con variantes (ligaduras, numerales, versalitas, alternativas). | Activar características sin comprobar que la fuente las incluye y que el EPUB las admite. |
| Numerales de texto vs. de tabla | Cifras con alturas variables o con ancho fijo (tabulares). | Usar cifras de tabla en texto corrido o proporcionales en columnas numéricas. |
| Composición multilingüe | Mezcla de lenguas, escrituras y direcciones de lectura. | Asumir que una fuente cubre todos los caracteres necesarios. |

## 🔧 Cómo se hace

1. **Partir del lector y del uso**: lectura continua, consulta, texto con notas, lectura infantil, lectura en pantalla.
2. **Elegir la fuente de texto**: legible en cuerpo pequeño, con cursiva y negrita reales (no sintéticas), con cobertura completa del alfabeto del libro (tildes, eñes, signos de apertura ¿ ¡, comillas angulares).
3. **Fijar cuerpo, medida e interlínea**: ajustar para que la columna tenga una longitud cómoda de lectura; probar páginas reales, no muestras de una línea.
4. **Construir la retícula y la mancha**: márgenes (interior mayor si hay encuadernación), línea base, ubicación de folios y cabeceras.
5. **Definir jerarquías con estilos de párrafo y carácter**: título, subtítulo, epígrafe, cita en bloque, notas, pies de figura; evitar formatos manuales.
6. **Configurar justificación y guionado**: idioma del texto, límites de guiones consecutivos, espaciado mínimo y máximo; revisar ríos y líneas laxas.
7. **Aplicar tipografía fina**: comillas, rayas, puntos suspensivos, espacios duros, cifras, versalitas para siglas, ligaduras cuando no entren en conflicto con la lectura.
8. **Resolver viudas, huérfanas y balance de página** sin alterar el texto; si es necesario, pedir ajuste editorial.
9. **Revisar pruebas**: impresas a tamaño real; comparar con la hoja de estilo y registrar cambios.

## ⚖️ Decisiones y criterios

| Situación | Opción | Cuándo conviene | Riesgo |
|---|---|---|---|
| Novela de lectura continua | Serifa de texto, justificada con guionado | Páginas con columna suficiente | Ríos si la columna es estrecha |
| Libro con notas y tablas | Familia con numerales tabulares y versalitas | Textos técnicos o académicos | Peso visual alto si se abusa |
| Libro infantil o de lectura inicial | Fuente de formas abiertas y cuerpo mayor | Lectores en formación | Menos densidad por página y más páginas |
| Texto en EPUB reflowable | Dejar al lector elegir fuente y cuerpo | Accesibilidad y preferencias | Perder control del diseño |
| Libro bilingüe o con otras escrituras | Fuentes con cobertura verificada y estilos por idioma | Obras con citas en otras lenguas | Tofu (cuadros vacíos) o glifos de reserva |
| Título de portada | Fuente de display distinta de la de texto | Identidad visual | Mala legibilidad en miniatura de tienda online |
| Poesía | Respetar el verso, sin justificar ni guionar | Siempre | Líneas partidas que alteran el poema |

## ⚠️ Errores frecuentes

- **Síntoma**: líneas con espacios muy desiguales. **Causa**: columna estrecha y guionado desactivado. **Corrección**: activar guionado en el idioma correcto o cambiar a bandera.
- **Síntoma**: comillas rectas o mezcladas. **Causa**: pegado desde procesadores y falta de revisión. **Corrección**: normalizar según la hoja de estilo con búsqueda y reemplazo controlado.
- **Síntoma**: guion en lugar de raya en diálogos. **Causa**: falta de criterio ortotipográfico. **Corrección**: aplicar rayas según la norma de la lengua (verificar edición vigente de la RAE).
- **Síntoma**: cursiva «sintética» inclinada. **Causa**: la familia no tiene cursiva real. **Corrección**: elegir una familia completa.
- **Síntoma**: títulos huérfanos al pie de página. **Causa**: sin control de conservación con el párrafo siguiente. **Corrección**: activar «mantener con el siguiente» en el estilo.
- **Síntoma**: tildes que desaparecen en versalitas o mayúsculas. **Causa**: fuente sin los glifos. **Corrección**: verificar cobertura antes de maquetar.

## ✅ Lista de verificación

- [ ] Fuente con cobertura de todos los caracteres necesarios.
- [ ] Cursiva, negrita y versalitas reales (no sintéticas).
- [ ] Cuerpo, medida e interlínea probados en pruebas a tamaño real.
- [ ] Márgenes consistentes con formato y encuadernación.
- [ ] Estilos de párrafo y carácter definidos; sin formato manual.
- [ ] Guionado configurado en el idioma correcto.
- [ ] Sin ríos evidentes ni líneas sueltas problemáticas.
- [ ] Comillas, rayas y puntos suspensivos según la hoja de estilo.
- [ ] Numerales apropiados al contexto (texto o tabla).
- [ ] Títulos y notas sin separaciones indebidas.
- [ ] Licencia de las fuentes revisada para impresión y para incrustar en EPUB.

## 🎓 Dónde se aprende en el programa

- [Parte 25 · Tipografía, diseño y producción física](../partes/25-tipografia-diseno-y-produccion-fisica.md).
- [Parte 19 · Corrección y edición profesional](../partes/19-correccion-y-edicion-profesional.md), para la ortotipografía del corrector.
- Clases recomendadas:
  - [25.01 · Anatomía de la letra y familias tipográficas](../classes/25/01/README.md)
  - [25.03 · Legibilidad y lectura continua](../classes/25/03/README.md)
  - [25.05 · Espaciado: interletra, interlínea, justificación](../classes/25/05/README.md)
  - [25.06 · Retícula, mancha y márgenes](../classes/25/06/README.md)
  - [25.07 · Jerarquías y estilos de párrafo](../classes/25/07/README.md)
  - [19.20 · Tipografía para correctores: comillas, rayas, espacios](../classes/19/20/README.md)
  - [20.12 · Jerarquía tipográfica interior](../classes/20/12/README.md)

## 👥 Roles relacionados

[Diseñador editorial y maquetador](../roles/disenador-editorial-maquetador.md) · [Corrector ortotipográfico](../roles/corrector-ortotipografico.md) · [Especialista en preprensa](../roles/especialista-preprensa.md) · [Diseñador de cubiertas](../roles/disenador-cubiertas.md) · [Especialista en accesibilidad](../roles/especialista-accesibilidad.md)

## 📚 Referencias de partida

Verificar edición vigente antes de citar.

- Bringhurst, R., *The Elements of Typographic Style*.
- Real Academia Española y Asociación de Academias de la Lengua Española, *Ortografía de la lengua española* (2010) y actualizaciones: para comillas, rayas y signos.
- Unicode Standard y documentación OpenType de los fabricantes de fuentes.
- Hoja de estilo de la editorial: ver [plantilla de hoja de estilo](../templates/hoja-de-estilo.md).

---
[← Documentación](README.md) · [🏠 Programa](../README.md)
