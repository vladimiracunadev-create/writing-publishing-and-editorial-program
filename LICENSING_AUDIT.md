# Auditoría de licencias y propiedad intelectual

**Repositorio:** `vladimiracunadev-create/writing-publishing-and-editorial-program`
**Fecha de corte:** 2026-12-20 · **Versión:** 0.1.0
**Alcance:** árbol Git completo: documentación, currículo, roles, plantillas, scripts, datos y activos gráficos.

## Resultado

| Tipo de material propio | Licencia |
|---|---|
| Scripts (`scripts/`), workflows (`.github/`) y configuración técnica | MIT |
| Contenido educativo: clases, partes, rutas, roles, atlas, plantillas, documentación | CC BY-NC-SA 4.0 |
| Datos (`data/`) | CC BY-NC-SA 4.0 |
| Activos gráficos propios | CC BY-NC-SA 4.0 |
| Obras, marcas, estándares y datos de terceros | Licencia original; fuera de la concesión del proyecto |

## Verificaciones realizadas
- Búsqueda de credenciales y secretos en el árbol: ninguno (reforzado por `gitleaks` en CI).
- Búsqueda de binarios y archivos de procedencia desconocida: ninguno versionado; los `.zip` se excluyen (`.gitignore`).
- Revisión de fragmentos de obras de terceros: no se reproducen textos con derechos.
- Contribuyentes: autor único (Vladimir Acuña), con asistencia de IA declarada en el historial de commits (`Co-Authored-By`).

## Riesgos y pendientes
- Los nombres comerciales se usan de forma descriptiva ([TRADEMARKS.md](TRADEMARKS.md)).
- Las fichas de rol y las listas de referencias mencionan organizaciones y normas: deben revalidarse en cada versión mayor.
- Esta auditoría es un inventario técnico del proyecto; **no es asesoría jurídica**.
