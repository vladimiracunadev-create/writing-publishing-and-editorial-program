# 📘 EPUB profesional

> Guía para construir, validar y publicar ebooks EPUB 3 de calidad editorial: estructura del paquete, HTML y CSS, diseño reflowable y de maquetación fija, escrituras no latinas y accesibilidad.
> Es para quien produce ebooks, supervisa proveedores o necesita entender por qué un archivo funciona en un lector y falla en otro.

## 🧭 Por qué importa

- El EPUB es el formato abierto de referencia para libros electrónicos; un paquete bien construido se lee en muchos dispositivos y se convierte con menos pérdidas a otros formatos.
- Los errores de estructura (navegación, orden, metadatos) se detectan tarde y cuestan rechazos de plataformas y reclamos de lectores.
- Es la base técnica de la accesibilidad (ver [ACCESIBILIDAD](ACCESIBILIDAD.md)) y de la localización (ver [LOCALIZACION](LOCALIZACION.md)).

## 🧩 Conceptos clave

| Término | Definición | Error común |
|---|---|---|
| Paquete EPUB | Archivo comprimido con contenido, estilos, imágenes y descriptores | Tratarlo como un solo HTML largo |
| Package document (OPF) | Declara metadatos, manifest y spine | Editar a mano sin validar |
| Manifest | Lista de todos los recursos del paquete | Dejar archivos huérfanos o referencias rotas |
| Spine | Orden de lectura lineal de los documentos | Confundirlo con la tabla de contenido |
| Navigation document | Tabla de contenido, landmarks y lista de páginas navegables | Omitirla o dejarla incompleta |
| Reflowable | El texto se adapta al dispositivo y a las preferencias del lector | Forzar saltos de página y tamaños |
| Fixed layout | Página con diseño fijo, útil en libros muy visuales | Usarlo para textos largos sin necesidad |
| RTL y escritura vertical | Dirección de lectura de árabe, hebreo, japonés, etc. | Resolverlo solo con CSS visual |
| Ruby | Anotaciones fonéticas sobre caracteres | Reemplazarlo por texto entre paréntesis |
| EPUBCheck | Validador de conformidad del paquete | Creer que valida accesibilidad completa |

## 🔧 Cómo se hace

1. **Parte de una fuente limpia**: manuscrito con estilos semánticos (ver [24.07 · Markdown](../classes/24/07/README.md) y [24.08 · Pandoc y conversión de formatos](../classes/24/08/README.md)).
2. **Decide el tipo**: reflowable por defecto; fixed layout solo si el diseño es contenido.
3. **Construye el paquete**: documentos XHTML, hoja de estilos, imágenes optimizadas, fuentes con licencia de incrustación.
4. **Declara metadatos** en el package document: título, idioma, identificador, responsables, fecha y accesibilidad.
5. **Genera navegación**: tabla de contenido jerárquica, landmarks y, si procede, lista de páginas.
6. **Estiliza con prudencia**: CSS simple, unidades relativas, sin bloquear preferencias del lector; prueba compatibilidad (ver [26.04 · CSS para ebooks y compatibilidad en lectores](../classes/26/04/README.md)).
7. **Cuida multimedia**: imágenes con alt, fuentes subconjuntadas, audio y video solo si el lector lo soporta.
8. **Valida** con EPUBCheck y corrige errores y advertencias.
9. **Prueba en dispositivos y apps reales** (e-ink, móvil, escritorio, Kindle tras conversión).
10. **Archiva** el paquete final con su fuente y su informe de validación.

## ⚖️ Decisiones y criterios

| Situación | Opción | Cuándo conviene | Riesgo |
|---|---|---|---|
| Novela, ensayo, texto largo | Reflowable | Lectura continua | Menos control del diseño |
| Álbum ilustrado, cómic | Fixed layout | Imagen y texto inseparables | Accesibilidad y pruebas más exigentes |
| Fuentes incrustadas | Incrustar solo si aportan | Identidad tipográfica, escrituras especiales | Licencia y peso |
| Idioma RTL o vertical | Declarar dirección y probar en lectores | Árabe, hebreo, japonés | Soporte desigual |
| Distribución por Kindle | Entregar EPUB y dejar que la plataforma convierta, o usar herramientas propias | Según plataforma | Diferencias de render |
| Libro con matemáticas | MathML con alternativa | Texto científico | Lector sin soporte |
| Conversión automática desde Word | Revisar tras convertir | Plazos cortos | Estructura sucia |

## ⚠️ Errores frecuentes

- **Síntoma:** tabla de contenido vacía en el lector → **causa:** sin navigation document o sin encabezados → **corrección:** generar navegación desde la estructura.
- **Síntoma:** texto ilegible en modo oscuro → **causa:** colores fijos en CSS → **corrección:** heredar colores y probar temas.
- **Síntoma:** rechazo de plataforma por errores → **causa:** paquete no validado → **corrección:** EPUBCheck antes de subir.
- **Síntoma:** imágenes borrosas o pesadas → **causa:** resolución mal ajustada → **corrección:** optimizar por uso real.
- **Síntoma:** líneas cortadas en árabe o japonés → **causa:** dirección no declarada → **corrección:** atributos de idioma y dirección y CSS adecuado.
- **Síntoma:** saltos de página extraños → **causa:** saltos duros heredados del impreso → **corrección:** quitar maquetación de papel.

## ✅ Lista de verificación

- [ ] Metadatos completos: título, idioma, identificador, responsables.
- [ ] Spine en orden correcto; sin recursos huérfanos.
- [ ] Navegación jerárquica y landmarks.
- [ ] Estructura semántica de encabezados y listas.
- [ ] CSS con unidades relativas y sin bloqueo de preferencias.
- [ ] Imágenes optimizadas, con alt o marcadas como decorativas.
- [ ] Fuentes con licencia de incrustación.
- [ ] Metadatos de accesibilidad coherentes con pruebas.
- [ ] EPUBCheck sin errores.
- [ ] Prueba en al menos tres entornos.
- [ ] Fuente y paquete final archivados.

## 🎓 Dónde se aprende en el programa

Parte de referencia: [Parte 26 · Digital publishing, EPUB y accesibilidad](../partes/26-digital-publishing-epub-y-accesibilidad.md). Producción de apoyo en [Parte 24 · Software y producción editorial](../partes/24-software-y-produccion-editorial.md).

- [26.02 · EPUB: estructura y paquete](../classes/26/02/README.md)
- [26.03 · EPUB reflowable y fixed layout](../classes/26/03/README.md)
- [26.04 · CSS para ebooks y compatibilidad en lectores](../classes/26/04/README.md)
- [26.05 · Navegación, tabla de contenido y landmarks](../classes/26/05/README.md)
- [26.06 · Imágenes, fuentes y multimedia en EPUB](../classes/26/06/README.md)
- [26.07 · Validación con EPUBCheck](../classes/26/07/README.md)
- [26.08 · Ebooks en Kindle y conversión](../classes/26/08/README.md)
- [26.21 · Proyecto: EPUB3 accesible validado](../classes/26/21/README.md)

## 👥 Roles relacionados

[Ingeniero de publicación digital](../roles/ingeniero-publicacion-digital.md) · [Especialista en accesibilidad editorial](../roles/especialista-accesibilidad.md) · [Diseñador editorial y maquetador](../roles/disenador-editorial-maquetador.md) · [Gerente de producción editorial](../roles/gerente-produccion-editorial.md)

## 📚 Referencias de partida

- W3C, especificación EPUB 3 (paquetes, contenido, navegación) — verificar edición vigente.
- W3C, EPUB Accessibility — verificar edición vigente.
- EPUBCheck (validador de referencia, proyecto W3C) — verificar versión.
- Documentación de las plataformas de venta que uses sobre requisitos de archivo — verificar.
- Plantilla de trabajo: [checklist de prepublicación](../templates/checklist-prepublicacion.md).

[← Documentación](README.md) · [🏠 Programa](../README.md)
