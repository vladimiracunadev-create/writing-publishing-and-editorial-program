"""Renderiza la página-guía de un bloque (parte) y sus figuras SVG."""
from xml.sax.saxutils import escape

COLORES = {"amber": ("#fff4d6", "#e6a100"), "blue": ("#dcebff", "#1f6feb"),
           "green": ("#d9f2e3", "#2e8b57"), "violet": ("#ece6ff", "#7c5cff")}
FONT = "font-family=\"Helvetica,Arial,sans-serif\""


def _wrap(txt, ancho, maxl=2):
    palabras, lineas, cur = txt.split(), [], ""
    for w in palabras:
        if len(cur) + len(w) + (1 if cur else 0) <= ancho:
            cur = f"{cur} {w}".strip()
        else:
            if cur:
                lineas.append(cur)
            cur = w
    if cur:
        lineas.append(cur)
    if len(lineas) > maxl:
        lineas = lineas[:maxl]
        lineas[-1] = lineas[-1][: max(0, ancho - 1)].rstrip() + "…"
    return lineas


def fase_de(fases, pos):
    for f in fases:
        if f["desde"] <= pos <= f["hasta"]:
            return f
    return fases[-1]


def svg_mapa(num, titulo, clases, fases):
    cols, cw, ch, gap, x0, y0 = 4, 214, 58, 10, 24, 86
    filas = (len(clases) + cols - 1) // cols
    w = x0 * 2 + cols * cw + (cols - 1) * gap
    h = y0 + filas * (ch + gap) + 40
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img">',
           f'<title>Mapa de clases del bloque {num:02d}: {escape(titulo)}</title>',
           f'<desc>Cuadrícula con las {len(clases)} clases del bloque {num:02d} en orden de estudio; el color indica la fase y el borde grueso, los proyectos de cierre.</desc>',
           f'<rect width="{w}" height="{h}" rx="14" fill="#fbfaff" stroke="#7c5cff"/>',
           f'<text x="{x0}" y="38" font-size="22" font-weight="bold" fill="#2b1f6b" {FONT}>Bloque {num:02d} · {escape(titulo)}</text>',
           f'<text x="{x0}" y="60" font-size="13" fill="#444" {FONT}>{len(clases)} clases en orden de estudio (la cuadrícula se lee de izquierda a derecha)</text>']
    for i, c in enumerate(clases):
        r, k = divmod(i, cols)
        x, y = x0 + k * (cw + gap), y0 + r * (ch + gap)
        f = fase_de(fases, i + 1)
        fill, stroke = COLORES[f["color"]]
        proy = c["t"].startswith(("Proyecto", "Simulador", "Capstone"))
        out.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="9" fill="{fill}" stroke="{stroke}" stroke-width="{3 if proy else 1.4}"/>')
        out.append(f'<text x="{x+10}" y="{y+18}" font-size="12" font-weight="bold" fill="#1a1a2e" {FONT}>{i+1:02d}{" ★" if proy else ""}</text>')
        for j, ln in enumerate(_wrap(c["t"], 31)):
            out.append(f'<text x="{x+10}" y="{y+34+j*14}" font-size="11.5" fill="#222" {FONT}>{escape(ln)}</text>')
    ly = h - 18
    lx = x0
    for f in fases:
        fill, stroke = COLORES[f["color"]]
        out.append(f'<rect x="{lx}" y="{ly-11}" width="14" height="14" rx="3" fill="{fill}" stroke="{stroke}"/>')
        t = f["nombre"][:34]
        out.append(f'<text x="{lx+20}" y="{ly}" font-size="12" fill="#333" {FONT}>{escape(t)}</text>')
        lx += 36 + len(t) * 7
    out.append("</svg>")
    return "\n".join(out)


def svg_fases(num, titulo, fases):
    n = len(fases)
    bw, bh, gap, x0, y0 = 250, 120, 44, 24, 70
    w = x0 * 2 + n * bw + (n - 1) * gap
    h = 230
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img">',
           f'<title>Fases del bloque {num:02d}</title>',
           f'<desc>Secuencia de {n} fases del bloque {num:02d}: {escape(titulo)}. Cada caja indica el rango de clases.</desc>',
           '<defs><marker id="fl" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path d="M0 0L10 5L0 10z" fill="#7c5cff"/></marker></defs>',
           f'<rect width="{w}" height="{h}" rx="14" fill="#fbfaff" stroke="#7c5cff"/>',
           f'<text x="{x0}" y="40" font-size="20" font-weight="bold" fill="#2b1f6b" {FONT}>Fases del bloque {num:02d}</text>']
    for i, f in enumerate(fases):
        x = x0 + i * (bw + gap)
        fill, stroke = COLORES[f["color"]]
        out.append(f'<rect x="{x}" y="{y0}" width="{bw}" height="{bh}" rx="12" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')
        out.append(f'<text x="{x+14}" y="{y0+26}" font-size="12" fill="#555" {FONT}>Fase {i+1}</text>')
        for j, ln in enumerate(_wrap(f["nombre"], 30, 2)):
            out.append(f'<text x="{x+14}" y="{y0+50+j*18}" font-size="15" font-weight="bold" fill="#1a1a2e" {FONT}>{escape(ln)}</text>')
        out.append(f'<text x="{x+14}" y="{y0+bh-16}" font-size="13" fill="#333" {FONT}>clases {f["desde"]}–{f["hasta"]} · {f["hasta"]-f["desde"]+1} clases</text>')
        if i < n - 1:
            out.append(f'<line x1="{x+bw+4}" y1="{y0+bh/2}" x2="{x+bw+gap-6}" y2="{y0+bh/2}" stroke="#7c5cff" stroke-width="2.5" marker-end="url(#fl)"/>')
    out.append("</svg>")
    return "\n".join(out)


def svg_contexto(num, titulo, prereq, siguiente, pname):
    left = [pname[p] for p in prereq][:4]
    h = max(220, 70 + len(left) * 62 + 40)
    w = 900
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img">',
           f'<title>Lugar del bloque {num:02d} en el programa</title>',
           f'<desc>Bloques previos recomendados, el bloque {num:02d} y el bloque siguiente.</desc>',
           '<defs><marker id="fl2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path d="M0 0L10 5L0 10z" fill="#7c5cff"/></marker></defs>',
           f'<rect width="{w}" height="{h}" rx="14" fill="#fbfaff" stroke="#7c5cff"/>',
           f'<text x="24" y="38" font-size="20" font-weight="bold" fill="#2b1f6b" {FONT}>Lugar del bloque en el programa</text>']
    cy = h / 2 + 14
    cx, cwid, chei = 340, 230, 84
    out.append(f'<rect x="{cx}" y="{cy-chei/2}" width="{cwid}" height="{chei}" rx="12" fill="#ece6ff" stroke="#7c5cff" stroke-width="3"/>')
    out.append(f'<text x="{cx+14}" y="{cy-12}" font-size="12" fill="#555" {FONT}>Este bloque · {num:02d}</text>')
    for j, ln in enumerate(_wrap(titulo, 26, 2)):
        out.append(f'<text x="{cx+14}" y="{cy+8+j*17}" font-size="14.5" font-weight="bold" fill="#1a1a2e" {FONT}>{escape(ln)}</text>')
    if left:
        for i, p in enumerate(left):
            y = 66 + i * 62
            out.append(f'<rect x="24" y="{y}" width="236" height="50" rx="9" fill="#dcebff" stroke="#1f6feb"/>')
            out.append(f'<text x="34" y="{y+18}" font-size="11.5" fill="#555" {FONT}>Antes · {p["n"]:02d}</text>')
            ln = _wrap(p["title"], 34, 1)[0]
            out.append(f'<text x="34" y="{y+36}" font-size="12.5" font-weight="bold" fill="#1a1a2e" {FONT}>{escape(ln)}</text>')
            out.append(f'<line x1="262" y1="{y+25}" x2="{cx-4}" y2="{cy}" stroke="#7c5cff" stroke-width="2" marker-end="url(#fl2)"/>')
    else:
        out.append(f'<text x="34" y="{cy+4}" font-size="13" fill="#444" {FONT}>Sin prerrequisitos: punto de entrada</text>')
    if siguiente:
        out.append(f'<rect x="{w-260}" y="{cy-25}" width="236" height="50" rx="9" fill="#d9f2e3" stroke="#2e8b57"/>')
        out.append(f'<text x="{w-250}" y="{cy-7}" font-size="11.5" fill="#555" {FONT}>Después · {siguiente["n"]:02d}</text>')
        out.append(f'<text x="{w-250}" y="{cy+11}" font-size="12.5" font-weight="bold" fill="#1a1a2e" {FONT}>{escape(_wrap(siguiente["title"], 34, 1)[0])}</text>')
        out.append(f'<line x1="{cx+cwid+2}" y1="{cy}" x2="{w-264}" y2="{cy}" stroke="#7c5cff" stroke-width="2.5" marker-end="url(#fl2)"/>')
    out.append("</svg>")
    return "\n".join(out)


def _bul(items):
    return "\n".join(f"- {x}" for x in items)


def render(p, parts, lessons, data, role_list, fmt, nav):
    """p: dict de la parte; data: JSON del bloque; nav: dict con prev/next/enlaces."""
    n, tot = p["n"], len(parts)
    ls = [L for L in lessons if L["part"] == n]
    prev_, next_ = nav["prev"], nav["next"]
    barra = " · ".join([
        f"[← {prev_['n']:02d} {prev_['title']}]({prev_['file']})" if prev_ else "⛔ primer bloque",
        f"[📚 Todos los bloques](../README.md#-los-{tot}-bloques)",
        "[🏠 README principal](../README.md)",
        f"[{next_['n']:02d} {next_['title']} →]({next_['file']})" if next_ else "⛔ último bloque"])
    hrs = int(p["count"] * 2)
    A = f"../assets/diagramas/partes/{n:02d}"
    hecho = nav["desarrolladas"]
    completo = all(L["code"] in hecho for L in ls)
    insignia = "desarrolladas-2e8b57" if completo else "fichas%20(plantilla)-e67e22"
    o = []
    o.append(f'''<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque {n:02d} — {p["title"]}

**Programa Integral del Libro y la Edición · {tot} bloques · {nav["total"]} clases · versión {nav["version"]}**

[![versión](https://img.shields.io/badge/versión-{nav["version"]}-e67e22?style=flat-square)](../CHANGELOG.md) [![bloque](https://img.shields.io/badge/bloque-{n:02d}%2F{tot}-7c5cff?style=flat-square)](README.md) [![clases](https://img.shields.io/badge/clases%20del%20bloque-{p["count"]}-1f6feb?style=flat-square)](#-las-clases) [![horas](https://img.shields.io/badge/horas%20aprox.-{hrs}-2e8b57?style=flat-square)](../docs/syllabus.md) [![estado](https://img.shields.io/badge/clases-{insignia}?style=flat-square)](../docs/ESTADO.md) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) · [👋 Empieza](../docs/EMPIEZA-AQUI.md) · [📚 Los {tot} bloques](../README.md#-los-{tot}-bloques) · [📋 Clases](../classes/README.md) · [👥 Roles](../roles/README.md) · [🧭 Rutas](../paths/README.md) · [📖 Glosario](../docs/GLOSARIO.md) · [📎 Fuentes](../sources/README.md) · [❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

**{barra}**

</div>

---
<!-- cabecera:fin -->

![Mapa de las {p["count"]} clases del bloque {n:02d}]({A}-mapa.svg)

> **En una frase:** {data["resumen"]}

## 🧭 De qué trata

{chr(10).join(chr(10).join([x, ""]) for x in data["trata"]).rstrip()}

## 📍 Por qué está en ese lugar de la ruta

![Lugar del bloque {n:02d} en el programa]({A}-contexto.svg)

{chr(10).join(chr(10).join([x, ""]) for x in data["lugar"]).rstrip()}

## 🎒 Antes de empezar

{chr(10).join(chr(10).join([x, ""]) for x in data["antes"]).rstrip()}

## 🗺️ Mapa del bloque

El bloque tiene **{p["count"]} clases** en **{len(data["fases"])} fases**. La figura muestra cada fase y el rango de clases que cubre; el mapa del principio muestra cada clase en su orden.

![Fases del bloque {n:02d}]({A}-fases.svg)

```mermaid
flowchart LR''')
    ids = []
    for i, f in enumerate(data["fases"]):
        nm = f["nombre"].replace('"', "'")
        o.append(f'  F{i}["{nm}<br/>clases {f["desde"]}–{f["hasta"]}"]')
    o.append("  " + " --> ".join(f"F{i}" for i in range(len(data["fases"]))))
    o.append("```\n")
    o.append("## 📋 Las clases\n")
    o.append("| # | Clase | Evidencia que deja | Estado |")
    o.append("|--:|---|---|---|")
    for i, (L, c) in enumerate(zip(ls, data["clases"]), 1):
        o.append(f"| {i} | [{L['code']} · {L['title']}](../classes/{fmt(L)}/README.md) | {c['e']} | {'✅ desarrollada' if L['code'] in hecho else '📝 ficha (por desarrollar)'} |")
    o.append("\n## 📖 Clase por clase\n")
    o.append("Cada descripción responde a la pregunta de la clase, su idea central, un ejemplo, lo que suele costar y con qué se conecta. " + ("Las clases de este bloque están **desarrolladas** (revisión experta pendiente).\n" if completo else "Las clases de este bloque son hoy **fichas de estudio** con plantilla común; su contenido propio está en el [ROADMAP](../ROADMAP.md).\n"))
    for i, (L, c) in enumerate(zip(ls, data["clases"]), 1):
        o.append(f"### {i:02d}. {L['title']}\n\n{c['d']}\n\n**Evidencia:** {c['e']} · [Abrir la clase →](../classes/{fmt(L)}/README.md)\n")
    o.append("## 🔑 Conceptos clave paso a paso\n")
    for c in data["conceptos"]:
        o.append(f"### {c['t']}\n\n{c['d']}\n")
    o.append("## 🧪 Ejemplos guiados\n")
    for c in data["ejemplos"]:
        o.append(f"### {c['t']}\n\n{c['d']}\n")
    o.append("## ⚠️ Errores frecuentes y malentendidos\n")
    o.append("| Error frecuente | Por qué ocurre | Cómo corregirlo |\n|---|---|---|")
    for e in data["errores"]:
        o.append(f"| {e['error']} | {e['causa']} | {e['correccion']} |")
    o.append("\n## 📖 Glosario del bloque\n")
    o.append("| Término | Inglés | Definición |\n|---|---|---|")
    for g in data["glosario"]:
        o.append(f"| **{g['es']}** | {g.get('en') or '—'} | {g['def']} |")
    o.append(f"\nTodos los términos de sus clases: [glosario del bloque {n:02d}](../docs/glosarios/bloque-{n:02d}.md) · [todos los glosarios](../docs/GLOSARIO.md).\n")
    o.append("## ✅ Al terminar podrás\n\n" + _bul(data["al_terminar"]) + "\n")
    o.append("## 🧵 El hilo entre las clases\n\n" + "\n\n".join(data["hilo"]) + "\n")
    o.append("## 💬 Debates abiertos y límites\n\n" + "\n\n".join(data["debates"]) + "\n")
    o.append("## 🎓 Cómo estudiar el bloque\n\n" + "\n\n".join(data["estudiar"]) + "\n\nPlantillas útiles: [evidencia de clase](../templates/evidencia-de-clase.md) · [declaración de uso de IA](../templates/declaracion-uso-ia.md) · [todas las plantillas](../templates/README.md). Evaluación: [rúbrica](../docs/rubrica-evaluacion.md) · [autoevaluación](../autoevaluaciones/README.md).\n")
    o.append("## 🏁 Para dar el bloque por cerrado\n\nPuedes dar el bloque por cerrado cuando se cumplan **todas** estas condiciones:\n\n" + "\n".join(f"- [ ] {x}" for x in data["cierre"]) + "\n")
    o.append("## 👥 Roles que más usan este bloque\n")
    o.append("\n".join(f"- [{nm}](../roles/{s}.md)" for s, nm in role_list) if role_list else "- Formación transversal para todos los roles.")
    o.append("")
    if data.get("propuestas"):
        o.append("## 🧩 Propuestas para completar el bloque\n")
        o.append("Tras el análisis del bloque, estas clases ampliarían su cobertura. Se registran como propuestas y se incorporan al currículo cuando se desarrollan ([cómo proponer](../CONTRIBUTING.md)).\n")
        o.append("| Clase propuesta | Motivo | Iría después de |\n|---|---|---|")
        for q in data["propuestas"]:
            o.append(f"| {q['titulo']} | {q['motivo']} | {q['despues_de']} |")
        o.append("")
    o.append("## 📚 Referencias y fuentes\n")
    o.append("Cómo leer el estado: **oficial** = norma, ley u organismo de referencia; **sugerida** = obra de partida **no consultada directamente en esta versión**: verifica la edición y la vigencia antes de citarla. Política general: [sources/README.md](../sources/README.md).\n")
    o.append("| Fuente | Qué respalda en este bloque | Estado |\n|---|---|---|")
    for r in data["referencias"]:
        o.append(f"| {r['ref']} | {r['uso']} | {r['estado']} |")
    o.append("\nLicencia del contenido educativo original: CC BY-NC-SA 4.0 ([LICENSE-CONTENT.md](../LICENSE-CONTENT.md)).\n")
    o.append(f'''<!-- pie:inicio -->
---

<div align="center">

**{barra}**

**[Inicio](../README.md)** · **[Clases](../classes/README.md)** · **[Roles](../roles/README.md)** · **[Rutas](../paths/README.md)** ·
**[Glosario](../docs/GLOSARIO.md)** · **[Fuentes](../sources/README.md)** · **[Estado](../docs/ESTADO.md)** ·
**[Cambios](../CHANGELOG.md)** · **[Contribuir](../CONTRIBUTING.md)** · **[Seguridad](../SECURITY.md)** ·
**[Ayuda](../SUPPORT.md)** · **[Licencias](../LICENSING_AUDIT.md)**

<br>

Material educativo. No es asesoría legal ni garantiza empleo o ingresos.

**¿Te resulta útil? ⭐ Dale una estrella al repositorio.**

[![GitHub stars](https://img.shields.io/github/stars/vladimiracunadev-create/writing-publishing-and-editorial-program?style=social)](https://github.com/vladimiracunadev-create/writing-publishing-and-editorial-program/stargazers)

Hecho con 📚 y ☕ por [Vladimir Acuña](https://github.com/vladimiracunadev-create)

</div>
<!-- pie:fin -->
''')
    return "\n".join(o)
