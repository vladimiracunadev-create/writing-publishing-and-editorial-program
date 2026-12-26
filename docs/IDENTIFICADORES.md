# 🔢 Identificadores persistentes

> Guía para entender qué identifica cada código del ecosistema editorial: ISBN, ISSN e ISSN-L, DOI, ORCID, ROR, ISNI, ASIN y PMID/PMCID, además de GTIN y códigos de barras.
> Es para quien asigna, registra o valida identificadores y necesita evitar el error más caro: usar uno para lo que no identifica.

## 🧭 Por qué importa

- Un identificador correcto permite que sistemas distintos reconozcan el mismo recurso, persona o institución.
- Uno mal asignado rompe ventas, catálogos, citas y atribución de autoría.
- Cada identificador responde a **una** pregunta; confundirlas es la causa más común de errores.
- Son la columna del dato descrito en [METADATOS](METADATOS.md) y de la indexación (ver [INDEXACION](INDEXACION.md) y [SCHOLARLY-PUBLISHER](SCHOLARLY-PUBLISHER.md)).

## 🧩 Conceptos clave

| Identificador | Qué identifica | Error común |
|---|---|---|
| ISBN | Una edición y formato de un libro como producto | Reutilizarlo en una edición distinta o en otro formato |
| ISSN | Una publicación seriada en un soporte determinado | Usarlo para un artículo o para un libro |
| ISSN-L | Enlaza los ISSN de distintos soportes de la misma serie | Ignorarlo al migrar de impreso a digital |
| DOI | Un objeto (artículo, capítulo, dataset) con enlace persistente | Creer que el DOI «prueba calidad» |
| ORCID | Una persona investigadora | Crear varios perfiles para la misma persona |
| ROR | Una organización (institución, editorial de investigación) | Escribir la afiliación como texto libre |
| ISNI | Una identidad pública (persona u organización) en el ámbito de creación y medios | Confundirlo con ORCID |
| ASIN | Un producto dentro de una tienda concreta | Tratarlo como estándar abierto |
| PMID / PMCID | Registro en PubMed / texto completo en PubMed Central | Suponer que existen para toda revista |
| GTIN y código de barras | Identificación comercial del producto y su representación gráfica | Creer que el código de barras reemplaza al ISBN |

## 🔧 Cómo se hace

1. **Pregunta qué identificas**: ¿edición?, ¿serie?, ¿artículo?, ¿persona?, ¿institución?, ¿producto en tienda?
2. **Libros**: obtén ISBN de la agencia nacional correspondiente; asigna uno por edición y formato (impreso, EPUB, PDF, audio) y regístralo en metadatos y en el depósito legal cuando proceda (ver [27.02 · ISBN: estructura, asignación y errores](../classes/27/02/README.md) y [30.12 · Depósito legal y bibliotecas nacionales](../classes/30/12/README.md)).
3. **Revistas**: solicita ISSN a la agencia correspondiente; mantén ISSN-L entre versiones y cambia el ISSN cuando cambie el título conforme a las reglas vigentes.
4. **Artículos y capítulos**: registra DOI mediante una agencia de registro y mantén el enlace del destino actualizado.
5. **Personas**: invita a autores a registrar su ORCID y a asociarlo al envío; no lo completes por ellos.
6. **Instituciones**: usa ROR para afiliaciones y financiadores.
7. **Identidades creativas**: ISNI cuando existan registros de obras o derechos.
8. **Tiendas**: guarda ASIN u otros códigos de plataforma como referencia interna, no como identificador principal.
9. **Valida** dígito de control y formato antes de publicar.
10. **Registra** cada asignación en un inventario con fecha, responsable y estado.

## ⚖️ Decisiones y criterios

| Situación | Opción | Cuándo conviene | Riesgo |
|---|---|---|---|
| Ebook y libro impreso del mismo título | ISBN distinto por formato | Siempre | Ventas atribuidas al formato equivocado |
| Reimpresión sin cambios de contenido | Mantener ISBN | Cuando no hay cambios sustantivos | Confusión si cambia el precio de forma estructural |
| Nueva edición revisada | Nuevo ISBN | Cambios sustantivos de contenido | Perder reseñas y ventas históricas |
| Revista con versión impresa y en línea | ISSN por soporte con ISSN-L común | Revistas híbridas | Datos separados |
| Revista que cambia de título | Nuevo ISSN según normas | Cambio sustantivo del título | Perder continuidad de citas |
| Manuscrito sin fondos para DOI | Alojar en repositorio con identificador persistente | Autoarchivo | Menor visibilidad |
| Afiliación ambigua | ROR | Cuando existe registro | Datos desactualizados |

## ⚠️ Errores frecuentes

- **Síntoma:** ventas de dos formatos aparecen mezcladas → **causa:** mismo ISBN para formatos distintos → **corrección:** un ISBN por formato.
- **Síntoma:** ISBN rechazado por distribuidor → **causa:** dígito de control inválido o prefijo mal copiado → **corrección:** validar antes de enviar.
- **Síntoma:** enlace DOI lleva a página caída → **causa:** URL de destino no actualizada → **corrección:** actualizar el registro al migrar sitio.
- **Síntoma:** un autor con dos perfiles → **causa:** registros duplicados → **corrección:** fusionar y pedir a la persona que lo gestione.
- **Síntoma:** citas no atribuidas → **causa:** afiliaciones libres sin identificador → **corrección:** usar identificadores normalizados.
- **Síntoma:** código de barras ilegible → **causa:** contraste o tamaño inadecuados → **corrección:** seguir las especificaciones de impresión.

## ✅ Lista de verificación

- [ ] Cada producto tiene el identificador que le corresponde por formato.
- [ ] Dígito de control validado.
- [ ] Inventario de identificadores con fecha y responsable.
- [ ] ISSN e ISSN-L declarados en cada soporte de la revista.
- [ ] DOI registrado y resolviendo al destino correcto.
- [ ] Autoría con ORCID cuando la persona lo ha autorizado.
- [ ] Afiliaciones con ROR cuando exista registro.
- [ ] Metadatos y feed reflejan los mismos identificadores.
- [ ] Depósito legal y registros nacionales al día.
- [ ] Código de barras probado en impresión.

## 🎓 Dónde se aprende en el programa

Parte de referencia: [Parte 27 · Metadatos, identificadores y descubribilidad](../partes/27-metadatos-identificadores-y-descubribilidad.md).

- [27.02 · ISBN: estructura, asignación y errores](../classes/27/02/README.md)
- [27.03 · ISSN, DOI, ORCID y otros identificadores](../classes/27/03/README.md)
- [27.04 · ISNI, GTIN y códigos de barras](../classes/27/04/README.md)
- [27.18 · Datos de autoridad y control de nombres](../classes/27/18/README.md)
- [27.20 · Gestión de metadatos a escala](../classes/27/20/README.md)
- [27.22 · Simulador: corregir un feed ONIX defectuoso](../classes/27/22/README.md)
- [30.18 · Persistencia de enlaces y URN](../classes/30/18/README.md)

## 👥 Roles relacionados

[Especialista en metadatos y ONIX](../roles/especialista-metadatos-onix.md) · [Editor de revista](../roles/editor-revista.md) · [Editor académico y científico](../roles/editor-academico-cientifico.md) · [Bibliotecario catalogador](../roles/bibliotecario-catalogador.md)

## 📚 Referencias de partida

- Agencia Internacional del ISBN y agencias nacionales — verificar edición vigente del manual.
- ISSN International Centre — verificar.
- DOI Foundation y agencias de registro (por ejemplo Crossref, DataCite) — verificar.
- ORCID, ROR, ISNI International Agency — verificar.
- GS1, normas de GTIN y códigos de barras — verificar.

[← Documentación](README.md) · [🏠 Programa](../README.md)
