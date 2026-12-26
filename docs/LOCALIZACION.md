# 🌐 Localización, traducción e internacionalización

> Guía para llevar un libro a otros idiomas y mercados sin romper su texto, su diseño ni su metadato: diferencia entre traducir, internacionalizar y localizar, y los desafíos de escrituras RTL, CJK, vertical, ruby, tipografía, fechas, monedas, unidades y cubiertas.
> Es para editores, traductores, diseñadores y gestores de derechos que preparan una edición multilingüe.

## 🧭 Por qué importa

- Traducir no basta: un libro traducido puede fallar por tipografía, dirección de lectura, formatos de fecha, referencias culturales o portada inadecuada.
- Internacionalizar desde el origen (archivos y diseño preparados) reduce el costo de cada nueva lengua.
- Las decisiones de localización afectan derechos, precios y metadatos por territorio (ver [METADATOS](METADATOS.md)).
- La traducción asistida e IA acelera el proceso, pero exige revisión humana y trazabilidad (ver [31.16 · Traducción con IA: límites y revisión humana](../classes/31/16/README.md)).

## 🧩 Conceptos clave

| Término | Definición | Error común |
|---|---|---|
| Traducción | Paso del contenido de una lengua a otra | Creer que es la única tarea |
| Internacionalización (i18n) | Preparar archivos y diseño para soportar varias lenguas | Hacerla después de traducir |
| Localización (l10n) | Adaptar contenido y presentación a un mercado concreto | Reducirla a cambiar palabras |
| Unicode | Codificación que permite múltiples escrituras | Usar fuentes que no cubren los caracteres |
| RTL | Escritura de derecha a izquierda (árabe, hebreo) | Voltear solo la alineación |
| CJK | Chino, japonés y coreano | Aplicar reglas de salto de línea del latín |
| Escritura vertical y ruby | Dirección de lectura vertical y anotaciones fonéticas | Resolverlas con imágenes |
| Memoria de traducción | Base de segmentos traducidos reutilizables | Aplicarla a prosa literaria sin criterio |
| Adaptación cultural | Cambio de referencias que el público no comprende | Confundirla con censura |
| Territorio y derechos | Ámbito geográfico y de lengua de una licencia | Vender una traducción sin derechos |

## 🔧 Cómo se hace

1. **Evalúa el título**: texto, imágenes con texto, notas, índice, juegos de palabras, referencias culturales (ver [31.08 · Localización de libros: más allá de traducir](../classes/31/08/README.md)).
2. **Asegura los derechos**: cesión o licencia de traducción y territorio (ver [31.05 · Traducción y derechos: licencias y contratos](../classes/31/05/README.md)).
3. **Elige traductor y flujo**: traducción literaria, técnica o con apoyo de TAO; define revisión y cotejo (ver [31.04 · Revisión de traducción y cotejo](../classes/31/04/README.md)).
4. **Prepara los archivos** (i18n): texto separado de imágenes, fuentes con licencia multilingüe, estilos por idioma.
5. **Define la tipografía**: fuentes con soporte completo, interlineado y pesos adecuados a cada escritura (ver [31.09 · Tipografía multilingüe y codificación Unicode](../classes/31/09/README.md)).
6. **Resuelve la dirección**: RTL, CJK y vertical con maquetación y EPUB que declaren idioma y dirección (ver [31.10 · Escrituras de derecha a izquierda (RTL)](../classes/31/10/README.md) y [31.11 · Escrituras CJK](../classes/31/11/README.md)).
7. **Adapta formatos locales**: fechas, números, monedas, unidades, ortografía regional.
8. **Rediseña cubierta y materiales** según mercado, sin infringir derechos de imagen.
9. **Actualiza metadatos y precios** por territorio (ver [31.13 · Metadatos y precios internacionales](../classes/31/13/README.md)).
10. **Prueba con lectores nativos** y valida la maquetación en dispositivos.
11. **Cierra créditos** del traductor y registros de proceso.

## ⚖️ Decisiones y criterios

| Situación | Opción | Cuándo conviene | Riesgo |
|---|---|---|---|
| Ficción literaria | Traductor literario con revisión editorial | Voz y estilo importan | Plazos largos |
| Texto técnico | TAO con terminología aprobada | Consistencia | Rigidez en prosa |
| Presupuesto bajo | IA con edición humana completa | Textos funcionales | Errores sutiles |
| Idioma RTL | Maquetar desde cero con herramientas compatibles | Árabe, hebreo | Texto mezclado con latino |
| CJK | Especialista en maquetación del idioma | Libros de texto, cómic | Salto de línea incorrecto |
| Cubierta | Rediseño local | Códigos visuales distintos | Costos de diseño |
| Subtítulos de video asociados | Adaptación cultural y técnica | Libros con multimedia | Desfase y límites de caracteres |

## ⚠️ Errores frecuentes

- **Síntoma:** caracteres como cuadros vacíos → **causa:** fuente sin cobertura → **corrección:** elegir fuente multilingüe y probar.
- **Síntoma:** signos de puntuación fuera de lugar en árabe → **causa:** dirección mal declarada → **corrección:** atributos de idioma y dirección y revisión nativa.
- **Síntoma:** fechas ambiguas → **causa:** formato de origen mantenido → **corrección:** adaptar al estándar del mercado.
- **Síntoma:** chistes o refranes que no funcionan → **causa:** traducción literal → **corrección:** adaptación acordada con el autor.
- **Síntoma:** texto desborda en la maqueta → **causa:** expansión del texto no prevista → **corrección:** reservar espacio en el diseño.
- **Síntoma:** reclamos de derechos → **causa:** traducir sin licencia → **corrección:** contrato antes de iniciar.

## ✅ Lista de verificación

- [ ] Derechos de traducción y territorio asegurados.
- [ ] Traductor y revisor definidos, con instrucciones de estilo.
- [ ] Archivos internacionalizados (texto separado, estilos por idioma).
- [ ] Fuentes con cobertura y licencia adecuada.
- [ ] Dirección de escritura declarada y probada.
- [ ] Fechas, números, monedas y unidades adaptados.
- [ ] Cubierta y materiales evaluados.
- [ ] Metadatos y precios por territorio actualizados.
- [ ] Prueba por lector nativo.
- [ ] Crédito del traductor y política de IA documentados.

## 🎓 Dónde se aprende en el programa

Parte de referencia: [Parte 31 · Localización, traducción e internacionalización](../partes/31-localizacion-traduccion-e-internacionalizacion.md).

- [31.01 · Traducción literaria: panorama y oficio](../classes/31/01/README.md)
- [31.08 · Localización de libros: más allá de traducir](../classes/31/08/README.md)
- [31.12 · Idiomas con alfabetos no latinos](../classes/31/12/README.md)
- [31.15 · Traducción asistida (TAO) y memorias de traducción](../classes/31/15/README.md)
- [31.17 · Ética de la traducción: fidelidad y visibilidad del traductor](../classes/31/17/README.md)
- [31.18 · Mercados y territorios editoriales](../classes/31/18/README.md)
- [31.19 · Proyecto: dossier de localización](../classes/31/19/README.md)
- [31.20 · Simulador: lanzar un título en tres idiomas](../classes/31/20/README.md)

## 👥 Roles relacionados

[Traductor literario](../roles/traductor-literario.md) · [Gerente de derechos y licencias](../roles/gerente-derechos-licencias.md) · [Diseñador editorial y maquetador](../roles/disenador-editorial-maquetador.md) · [Ingeniero de publicación digital](../roles/ingeniero-publicacion-digital.md)

## 📚 Referencias de partida

- Unicode Consortium, estándar Unicode — verificar edición vigente.
- W3C, guías de internacionalización y de requisitos de diseño de textos por escritura — verificar.
- Normas de calidad de servicios de traducción (serie ISO 17100) — verificar edición vigente.
- Asociaciones de traductores y códigos de ética profesional — verificar.
- Plantilla: [matriz de derechos](../templates/matriz-de-derechos.md).

[← Documentación](README.md) · [🏠 Programa](../README.md)
