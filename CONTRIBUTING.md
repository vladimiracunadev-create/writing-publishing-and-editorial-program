# 🤝 Guía de contribución

¡Gracias por querer mejorar el programa! Toda contribución debe respetar el [Código de conducta](CODE_OF_CONDUCT.md).

## Formas de ayudar
- 🐞 Corregir errores de contenido, ortografía o enlaces.
- 📚 Aportar fuentes verificables (con fecha de consulta) a [`sources/`](sources/FUENTES.md).
- ✍️ Desarrollar una clase o ficha de atlas con contenido propio.
- 🧭 Proponer rutas, cargos o ejercicios.

## Flujo
1. Abre un *issue* (usa las plantillas) o comenta uno existente.
2. Haz un *fork* y crea una rama: `git checkout -b mejora/clase-123`.
3. Cambia lo mínimo necesario y ejecuta la auditoría:
   ```bash
   python3 scripts/audit.py
   ```
4. Abre un *pull request* que explique qué cambia y por qué.

## Criterios de calidad
- **Fuentes primarias** o documentación oficial; las políticas comerciales llevan fecha de consulta.
- **No copiar** textos con derechos: se estudian mecanismos, no se reproducen voces ni obras.
- **Mantener la estructura** de cada clase (propósito, resultados, taller, errores, ejercicios, evidencia, evaluación).
- **Declarar el uso de IA** (herramienta, propósito, verificación humana, decisión final).
- Español claro; no renumerar clases ni romper enlaces.

## Licencia de las contribuciones
El contenido aportado se licencia bajo [CC BY-NC-SA 4.0](LICENSE-CONTENT.md); el código, bajo [MIT](LICENSE).
