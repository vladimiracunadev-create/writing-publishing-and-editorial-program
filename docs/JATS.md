# 🧬 JATS: XML para artículos científicos

> Guía sobre el uso de JATS (Journal Article Tag Suite), el estándar XML para describir artículos de revistas científicas, y su lugar en el flujo de producción, la indexación y la preservación.
> Es para equipos de revistas, productores y editores académicos que deben pasar de un manuscrito a un artículo estructurado y reutilizable.

## 🧭 Por qué importa

- Un artículo en XML estructurado se convierte a HTML, PDF, EPUB y formatos de intercambio desde una sola fuente.
- Repositorios, bases de datos y servicios de preservación suelen pedir o preferir JATS (verificar requisitos de cada destino).
- Permite enlazar referencias, identificadores, afiliaciones y datos de financiamiento de forma verificable.
- Reduce el costo de rehacer maquetación y mejora la calidad de metadatos para indexación (ver [INDEXACION](INDEXACION.md) y [SCHOLARLY-PUBLISHER](SCHOLARLY-PUBLISHER.md)).

## 🧩 Conceptos clave

| Término | Definición | Error común |
|---|---|---|
| JATS | Familia de esquemas XML para contenido de revistas académicas, mantenida en el ámbito NISO (verificar versión vigente) | Creer que existe una sola variante rígida |
| Front, body, back | Metadatos del artículo; texto principal; referencias y apéndices | Poner metadatos en el cuerpo |
| Article metadata | Título, autoría, afiliaciones, resumen, fechas, licencia, financiamiento | Omitir identificadores de persona o institución |
| Referencias estructuradas | Cada referencia con elementos separados | Dejarlas como texto plano |
| DTD, esquema, perfil | Reglas de validez; perfiles propios de cada editorial | Validar solo contra el esquema base |
| Tagging | Marcado semántico del contenido | Marcar por apariencia |
| Conversión | Paso desde Word o LaTeX a XML | Confiar en conversión automática sin revisión |
| Identificadores | DOI, ORCID, ROR, entre otros | Incluirlos sin comprobar |
| Preservación | Depósito de XML y recursos en archivos confiables | Guardar solo el PDF |
| Perfil de destino | Reglas extra de un indexador o repositorio | Ignorarlas hasta el rechazo |

## 🔧 Cómo se hace

1. **Elige el perfil**: JATS base, variante de publicación y reglas del destino (repositorio, indexador, plataforma).
2. **Normaliza el manuscrito**: estilos, referencias consistentes, figuras y tablas con pies y numeración (ver [28.07 · Preparar un manuscrito para revisión](../classes/28/07/README.md)).
3. **Convierte a XML** con herramienta o proveedor y revisa la salida.
4. **Marca metadatos de front**: título, autoría con identificadores, afiliaciones, resumen, palabras clave, licencia, fechas editoriales y financiamiento.
5. **Estructura cuerpo y back**: secciones, figuras, tablas, ecuaciones y referencias como elementos propios.
6. **Valida** contra esquema y reglas de negocio (identificadores bien formados, referencias citadas, figuras referenciadas).
7. **Genera salidas**: HTML, PDF, EPUB y feeds de depósito.
8. **Registra identificadores** (DOI y metadatos de depósito; ver [IDENTIFICADORES](IDENTIFICADORES.md)).
9. **Deposita y preserva**: repositorio, indexadores y archivo de preservación (ver [PRESERVACION](PRESERVACION.md)).
10. **Versiona correcciones**: fe de erratas y retractaciones con trazabilidad.

## ⚖️ Decisiones y criterios

| Situación | Opción | Cuándo conviene | Riesgo |
|---|---|---|---|
| Revista pequeña sin infraestructura | Proveedor de conversión | Volumen bajo | Dependencia y costos recurrentes |
| Producción propia | XML primero con herramientas libres | Equipo técnico estable | Curva de aprendizaje |
| Plataforma con soporte nativo | Usar exportación de la plataforma | Flujo ya integrado | Salidas incompletas |
| Manuscritos en LaTeX | Conversión específica | Ciencias exactas | Fórmulas mal convertidas |
| Archivo histórico en PDF | Conversión retrospectiva por lotes | Retro-digitalización | Calidad desigual |
| Varios destinos | Perfil común con extensiones | Indexación múltiple | Reglas en conflicto |

## ⚠️ Errores frecuentes

- **Síntoma:** el indexador rechaza el lote → **causa:** perfil distinto al exigido → **corrección:** leer la guía del destino antes de producir.
- **Síntoma:** referencias que no enlazan → **causa:** texto sin estructurar → **corrección:** marcar elementos de cita y validar identificadores.
- **Síntoma:** fórmulas ilegibles en HTML → **causa:** imágenes en lugar de marcado matemático → **corrección:** usar marcado matemático.
- **Síntoma:** autores duplicados en bases → **causa:** sin ORCID ni afiliación normalizada → **corrección:** registrar identificadores y formas de nombre.
- **Síntoma:** diferencias entre PDF y XML → **causa:** correcciones hechas solo en un lado → **corrección:** corregir en la fuente XML y regenerar.
- **Síntoma:** archivos de preservación incompletos → **causa:** sin figuras ni suplementos → **corrección:** depositar paquete completo.

## ✅ Lista de verificación

- [ ] Perfil y versión de JATS definidos y documentados.
- [ ] Metadatos de front completos, con identificadores verificados.
- [ ] Licencia y financiamiento marcados.
- [ ] Referencias estructuradas y citadas en el texto.
- [ ] Figuras, tablas y ecuaciones con identificadores internos.
- [ ] Validación contra esquema y reglas de negocio.
- [ ] Salidas HTML y PDF generadas desde la misma fuente.
- [ ] DOI registrado con metadatos coherentes.
- [ ] Depósito en repositorio e indexadores comprobado.
- [ ] Copia de preservación con XML y recursos.
- [ ] Registro de correcciones y versiones.

## 🎓 Dónde se aprende en el programa

Parte de referencia: [Parte 28 · Publicación científica y editorial académica](../partes/28-publicacion-cientifica-y-editorial-academica.md). Conexiones con [Parte 29 · Revistas y publicaciones seriadas](../partes/29-revistas-y-publicaciones-seriadas.md).

- [28.06 · Estructura de un artículo científico](../classes/28/06/README.md)
- [28.10 · Plataformas editoriales: OJS y otras](../classes/28/10/README.md)
- [28.11 · JATS XML: fundamentos](../classes/28/11/README.md)
- [28.12 · Flujo de producción con XML](../classes/28/12/README.md)
- [28.13 · Citas, referencias y gestores bibliográficos](../classes/28/13/README.md)
- [28.15 · Figuras, tablas y datos suplementarios](../classes/28/15/README.md)
- [28.17 · Indexación: Scopus, Web of Science, DOAJ, SciELO, Redalyc](../classes/28/17/README.md)
- [29.13 · Archivo y preservación de números anteriores](../classes/29/13/README.md)

## 👥 Roles relacionados

[Especialista XML/JATS](../roles/especialista-xml-jats.md) · [Editor académico y científico](../roles/editor-academico-cientifico.md) · [Editor de revista](../roles/editor-revista.md) · [Archivista y preservación digital](../roles/archivista-preservacion-digital.md)

## 📚 Referencias de partida

- NISO, estándar JATS (ANSI/NISO Z39.96) — verificar edición vigente.
- Documentación pública de JATS y de las guías de etiquetado de los destinos de depósito (repositorios, indexadores) — verificar.
- Guías de la agencia de registro de DOI que uses (por ejemplo Crossref) — verificar.
- [Ficha de metadatos](../templates/ficha-de-metadatos.md) del programa.

[← Documentación](README.md) · [🏠 Programa](../README.md)
