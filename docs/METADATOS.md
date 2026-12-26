# 🏷️ Metadatos editoriales

> Guía sobre los datos que describen un libro o una publicación y que viajan entre editoriales, distribuidores, librerías, bibliotecas y buscadores: ONIX, Thema, BISAC, MARC 21, BIBFRAME, Dublin Core, Schema.org y metadatos de accesibilidad.
> Es para quien prepara fichas de título, alimenta plataformas o audita la calidad del dato.

## 🧭 Por qué importa

- Un libro sin metadatos correctos no se encuentra, no se compra y no se cataloga, por bueno que sea.
- Los mismos datos alimentan canales distintos con estándares distintos; mantener una sola fuente evita contradicciones.
- La calidad del dato (precio, fecha, formato, clasificación, accesibilidad, derechos) incide en ventas y en la relación con distribuidores y bibliotecas.
- Es la base de la descubribilidad (ver [INDEXACION](INDEXACION.md), [IDENTIFICADORES](IDENTIFICADORES.md) y [BIBLIOTECAS](BIBLIOTECAS.md)).

## 🧩 Conceptos clave

| Término | Definición | Error común |
|---|---|---|
| Metadato | Dato que describe un recurso | Reducirlo al título y al autor |
| ONIX | Estándar XML de intercambio de información de producto del libro, gestionado por EDItEUR (verificar versión) | Creer que lo ve el lector final |
| Thema | Clasificación temática internacional, también de EDItEUR (verificar versión) | Mezclarla con BISAC sin mapa |
| BISAC | Listado de materias usado sobre todo en Norteamérica | Aplicar códigos desactualizados |
| MARC 21 | Formato de registro bibliográfico para catálogos de biblioteca | Pensar que sustituye a ONIX |
| BIBFRAME | Modelo de datos enlazados para el universo bibliográfico | Verlo como reemplazo inmediato de MARC |
| Dublin Core | Conjunto simple de elementos descriptivos | Usarlo sin refinamientos cuando se necesita precisión |
| Schema.org | Vocabulario para marcar páginas web | Marcar datos distintos a los visibles |
| Metadatos de accesibilidad | Declaración de características y modos de acceso | Declararlos sin pruebas |
| Autoridad | Forma controlada de nombres y materias | Escribir el nombre de forma distinta en cada canal |

## 🔧 Cómo se hace

1. **Define la fuente única**: ficha maestra por título (ver [ficha de metadatos](../templates/ficha-de-metadatos.md)).
2. **Completa lo esencial**: identificador, título y subtítulo, responsables con funciones, idioma, formato, páginas, fechas, precio por mercado, derechos territoriales.
3. **Clasifica**: materias con Thema o BISAC según canal; palabras clave coherentes con lo que busca el lector.
4. **Escribe descripciones** para humanos: sinopsis, biografía, extractos, reseñas verificables.
5. **Declara accesibilidad** y derechos (ver [ACCESIBILIDAD](ACCESIBILIDAD.md)).
6. **Mapea por canal**: ONIX a distribuidores y librerías; formularios de plataformas de autopublicación; MARC o Dublin Core a bibliotecas y repositorios; Schema.org en el sitio web.
7. **Valida**: contra el estándar y contra las reglas del receptor.
8. **Publica y monitorea**: confirma que cada canal muestra lo enviado.
9. **Audita periódicamente**: campos vacíos, precios divergentes, fechas, imágenes y enlaces.
10. **Versiona cambios** y comunica actualizaciones con fecha efectiva.

## ⚖️ Decisiones y criterios

| Situación | Opción | Cuándo conviene | Riesgo |
|---|---|---|---|
| Catálogo propio mediano | Base de datos con exportación a ONIX | Muchos títulos y canales | Costo de implementación |
| Autor independiente | Formularios de plataforma + ficha maestra propia | Pocos títulos | Divergencia entre canales |
| Venta en Hispanoamérica y Europa | Thema como clasificación principal | Mercados internacionales | Mapa con BISAC incompleto |
| Mercado norteamericano | BISAC | Distribución allí | Categorías cambiantes |
| Entrega a biblioteca | Registro MARC o Dublin Core | Compra institucional | Datos sin autoridad |
| Sitio web propio | Schema.org coherente con la ficha | Mejor presentación en buscadores | Marcado que no coincide con el texto |

## ⚠️ Errores frecuentes

- **Síntoma:** dos precios distintos para el mismo título → **causa:** actualización manual por canal → **corrección:** fuente única y envío centralizado.
- **Síntoma:** libro mal ubicado en tiendas → **causa:** categorías genéricas o ajenas → **corrección:** clasificar con criterio y revisar el mapa.
- **Síntoma:** el autor aparece con tres grafías → **causa:** sin control de nombres → **corrección:** forma preferida y, cuando exista, identificador de persona.
- **Síntoma:** distribuidor rechaza el feed → **causa:** XML inválido o campos obligatorios vacíos → **corrección:** validar antes de enviar.
- **Síntoma:** descripción copiada de la contraportada con spoilers → **causa:** texto no pensado para búsqueda → **corrección:** redactar para el canal.
- **Síntoma:** fecha de publicación errónea → **causa:** confundir fecha de edición, impresión y lanzamiento → **corrección:** definir y documentar cada fecha.

## ✅ Lista de verificación

- [ ] Ficha maestra completa y firmada por la persona responsable.
- [ ] Identificadores válidos y asociados al formato correcto.
- [ ] Responsables con funciones y forma preferida del nombre.
- [ ] Clasificación temática verificada por canal.
- [ ] Sinopsis, biografía y palabras clave revisadas.
- [ ] Precios y territorios coherentes entre canales.
- [ ] Metadatos de accesibilidad coherentes con lo probado.
- [ ] Derechos y licencias declarados.
- [ ] Validación técnica del feed o registro.
- [ ] Imágenes de portada con la resolución exigida.
- [ ] Auditoría programada.

## 🎓 Dónde se aprende en el programa

Parte de referencia: [Parte 27 · Metadatos, identificadores y descubribilidad](../partes/27-metadatos-identificadores-y-descubribilidad.md). Complemento en [Parte 30 · Bibliotecología, catalogación y preservación](../partes/30-bibliotecologia-catalogacion-y-preservacion.md).

- [27.01 · Qué son los metadatos y por qué importan](../classes/27/01/README.md)
- [27.05 · Clasificaciones temáticas: BISAC, Thema, CDU, Dewey](../classes/27/05/README.md)
- [27.06 · ONIX para libros](../classes/27/06/README.md)
- [27.07 · Registros MARC](../classes/27/07/README.md)
- [27.08 · BIBFRAME y datos enlazados](../classes/27/08/README.md)
- [27.09 · Dublin Core y esquemas simples](../classes/27/09/README.md)
- [27.15 · Calidad de metadatos y auditoría](../classes/27/15/README.md)
- [27.21 · Proyecto: ficha de metadatos completa multicanal](../classes/27/21/README.md)

## 👥 Roles relacionados

[Especialista en metadatos y ONIX](../roles/especialista-metadatos-onix.md) · [Bibliotecario catalogador](../roles/bibliotecario-catalogador.md) · [Gerente comercial y de ventas](../roles/gerente-comercial-ventas.md) · [Especialista en accesibilidad editorial](../roles/especialista-accesibilidad.md)

## 📚 Referencias de partida

- EDItEUR, documentación de ONIX para libros y de Thema — verificar edición vigente.
- BISG, listado BISAC — verificar edición vigente.
- Library of Congress, MARC 21 y BIBFRAME — verificar edición vigente.
- DCMI, Dublin Core — verificar.
- Schema.org, tipos para libros y publicaciones — verificar.
- Plantilla: [ficha de metadatos](../templates/ficha-de-metadatos.md).

[← Documentación](README.md) · [🏠 Programa](../README.md)
