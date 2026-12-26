# 🗄️ Preservación digital editorial

> Guía para que libros, artículos y archivos de producción sigan siendo legibles y auténticos con el paso del tiempo: diferencia entre backup, archivo y preservación; integridad de los datos, redundancia, migración y servicios de preservación.
> Es para editoriales, revistas, autores y bibliotecas que necesitan pasar de «tenemos copias» a «podemos demostrar que la obra se conserva».

## 🧭 Por qué importa

- El software, los formatos y los soportes se vuelven obsoletos; un archivo que hoy abre puede no abrir en diez años.
- Reeditar, traducir, vender derechos y cumplir requisitos de accesibilidad exige conservar fuentes, no solo productos finales.
- Revistas y repositorios suelen comprometerse con indexadores a preservar su contenido (ver [SCHOLARLY-PUBLISHER](SCHOLARLY-PUBLISHER.md) y [JATS](JATS.md)).
- Una pérdida no se nota hasta que se necesita el archivo; la prevención es la única estrategia.

## 🧩 Conceptos clave

| Término | Definición | Error común |
|---|---|---|
| Backup | Copia para recuperar datos tras un fallo reciente | Llamarlo «archivo» |
| Archivo | Conservación organizada de documentos con valor duradero | Un disco lleno de carpetas |
| Preservación digital | Conjunto de acciones para mantener acceso y autenticidad a largo plazo | Creer que basta con guardar bits |
| Fixity | Verificación de que un archivo no ha cambiado | Comprobarla una sola vez |
| Checksum / hash | Huella numérica calculada sobre un archivo | Guardarla en el mismo lugar que el archivo sin protegerla |
| Redundancia | Copias en soportes y ubicaciones distintas | Dos copias en la misma habitación |
| Migración | Cambio planificado de formato o soporte | Esperar a la obsolescencia |
| Obsolescencia | Pérdida de capacidad de abrir un formato o leer un soporte | Pensar que afecta solo a formatos antiguos |
| LOCKSS, CLOCKSS, Portico | Servicios y redes de preservación de contenido académico | Tratarlos como sinónimos intercambiables |
| OAIS | Modelo de referencia para sistemas de archivo digital | Pensar que es un software |

## 🔧 Cómo se hace

1. **Inventaria**: qué obras, qué versiones, qué fuentes (manuscrito, diseño, imágenes, fuentes tipográficas, XML, audio) y su valor.
2. **Define una política**: qué se conserva, por cuánto tiempo, en qué formatos y quién responde.
3. **Elige formatos abiertos** y documentados cuando sea posible; conserva también el formato nativo y las fuentes tipográficas con licencia.
4. **Genera checksums** al ingresar cada archivo y guárdalos en un manifiesto aparte.
5. **Aplica redundancia**: varias copias en soportes y ubicaciones distintas, al menos una fuera de línea o inmutable.
6. **Verifica con calendario**: recalcula checksums y restaura una muestra periódicamente.
7. **Documenta metadatos**: procedencia, versión, formato, derechos, relaciones entre archivos (ver [METADATOS](METADATOS.md)).
8. **Monitorea formatos en riesgo** y planifica migraciones; conserva el original tras migrar.
9. **Para contenido académico**, depositar en servicios de preservación y en repositorios (ver [30.17 · Preservación digital: formatos, migración y OAIS](../classes/30/17/README.md)).
10. **Asegura persistencia de enlaces** con identificadores estables (ver [IDENTIFICADORES](IDENTIFICADORES.md) y [30.18 · Persistencia de enlaces y URN](../classes/30/18/README.md)).
11. **Planifica la continuidad**: quién accede si falta la persona responsable; qué pasa si cierra la editorial.

## ⚖️ Decisiones y criterios

| Situación | Opción | Cuándo conviene | Riesgo |
|---|---|---|---|
| Autor con pocas obras | Carpeta ordenada, tres copias y checksums simples | Escala pequeña | Falta de verificación periódica |
| Editorial mediana | Almacenamiento con versionado y respaldo externo | Muchas obras activas | Costo y gestión |
| Revista académica | Depósito en servicio de preservación | Compromiso con indexadores | Dependencia del servicio |
| Formato propietario | Mantener nativo y exportar a formato abierto | Maquetaciones complejas | Pérdida de fidelidad |
| Archivo de producción | Conservar fuente + entregables | Reediciones | Volumen de datos |
| Obsolescencia anunciada | Migrar con validación | Antes del fin de soporte | Alterar el contenido |
| Material con restricción de derechos | Preservar con metadatos de acceso restringido | Contratos y datos sensibles | Exposición accidental |

## ⚠️ Errores frecuentes

- **Síntoma:** copia que no restaura → **causa:** nunca probada → **corrección:** simulacro de restauración con registro.
- **Síntoma:** archivo corrupto detectado tarde → **causa:** sin fixity → **corrección:** checksums y verificación periódica.
- **Síntoma:** pérdida por un desastre local → **causa:** copias en el mismo lugar → **corrección:** copia geográficamente separada.
- **Síntoma:** no se encuentra la versión definitiva → **causa:** versionado improvisado → **corrección:** convención de nombres y repositorio con historial.
- **Síntoma:** maquetación que no abre → **causa:** solo se conservó el programa nativo antiguo → **corrección:** exportar a formato abierto y conservar fuentes.
- **Síntoma:** enlaces rotos en citas → **causa:** URL sin persistencia → **corrección:** identificadores persistentes y redirecciones.

## ✅ Lista de verificación

- [ ] Inventario de obras, versiones y fuentes.
- [ ] Política de preservación aprobada.
- [ ] Formatos abiertos además del nativo.
- [ ] Checksums generados y manifiesto protegido.
- [ ] Al menos tres copias, en dos soportes distintos y una ubicación separada.
- [ ] Verificación de integridad con calendario.
- [ ] Restauración probada.
- [ ] Metadatos de procedencia y derechos.
- [ ] Plan de migración de formatos en riesgo.
- [ ] Depósito en servicios o repositorios cuando corresponda.
- [ ] Plan de continuidad y accesos de emergencia.

## 🎓 Dónde se aprende en el programa

Partes: [Parte 30 · Bibliotecología, catalogación y preservación](../partes/30-bibliotecologia-catalogacion-y-preservacion.md) y [Parte 29 · Revistas y publicaciones seriadas](../partes/29-revistas-y-publicaciones-seriadas.md).

- [24.28 · Copias de seguridad y gestión de archivos](../classes/24/28/README.md)
- [24.10 · Control de versiones con Git para textos](../classes/24/10/README.md)
- [29.13 · Archivo y preservación de números anteriores](../classes/29/13/README.md)
- [30.15 · Archivística básica para editoriales](../classes/30/15/README.md)
- [30.16 · Preservación física: conservación y restauración](../classes/30/16/README.md)
- [30.17 · Preservación digital: formatos, migración y OAIS](../classes/30/17/README.md)
- [30.18 · Persistencia de enlaces y URN](../classes/30/18/README.md)
- [30.19 · Gestión de fondos editoriales históricos](../classes/30/19/README.md)

## 👥 Roles relacionados

[Archivista y preservación digital](../roles/archivista-preservacion-digital.md) · [Bibliotecario catalogador](../roles/bibliotecario-catalogador.md) · [Ingeniero de publicación digital](../roles/ingeniero-publicacion-digital.md) · [Editor de revista](../roles/editor-revista.md)

## 📚 Referencias de partida

- ISO 14721, modelo de referencia OAIS — verificar edición vigente.
- Digital Preservation Coalition, manual de preservación digital — verificar edición.
- Library of Congress, recomendaciones de formatos (Recommended Formats Statement) — verificar.
- Documentación de LOCKSS, CLOCKSS y Portico — verificar condiciones y cobertura.
- Guías de la regla de copias múltiples (por ejemplo «3-2-1») de fuentes de TI — verificar.

[← Documentación](README.md) · [🏠 Programa](../README.md)
