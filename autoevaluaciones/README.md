# ✅ Autoevaluaciones

Banco inicial de **51 preguntas** de opción múltiple (`preguntas.json`), con la parte del programa, la respuesta y su explicación. Cubre lengua, edición, identificadores y metadatos, EPUB y accesibilidad, derechos, producción gráfica, publicación científica, IA, bibliotecología, narrativa, periodismo, guion, historia del libro, citas y audiolibro.

```bash
python3 scripts/quiz.py                # 10 preguntas al azar
python3 scripts/quiz.py --parte 36 --n 5   # solo derechos
```

- **Aprobación orientativa:** ≥ 70 % por parte, además de la evidencia ([rúbrica](../docs/rubrica-evaluacion.md)).
- Las preguntas verifican **comprensión**, no sustituyen la evidencia de cada clase.
- Algunas respuestas dependen de la legislación local (derechos, plazos); la explicación lo indica. Verifica la ley aplicable.
- Se amplía por parte conforme se desarrollan las clases ([ROADMAP](../ROADMAP.md)). Para aportar preguntas, ver [CONTRIBUTING](../CONTRIBUTING.md): formato `id, parte, pregunta, opciones[4], respuesta (0-3), explicacion`.

[🏠 Programa](../README.md)
