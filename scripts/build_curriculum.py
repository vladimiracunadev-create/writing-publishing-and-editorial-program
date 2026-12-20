#!/usr/bin/env python3
"""Genera clases, datos y documentos derivados desde curriculum_source.py.

Uso: python3 scripts/build_curriculum.py
Escribe: classes/NNNN/README.md, classes/README.md, data/curriculum.{json,csv},
data/manifest.json, docs/PROGRAMA-MAESTRO.md y los bloques marcados del README.
"""
import csv
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from curriculum_source import PARTS  # noqa: E402

VERSION = (ROOT / "VERSION").read_text().strip()
TPL = (ROOT / "scripts/templates/clase.md").read_text(encoding="utf-8")
TAIL = (ROOT / "scripts/templates/maestro-cola.md").read_text(encoding="utf-8")
W = 4
fmt = lambda n: f"{n:0{W}d}"

parts, lessons, n = [], [], 0
for pi, (title, desc, body) in enumerate(PARTS, 1):
    titles = [l.strip() for l in body.strip().splitlines() if l.strip()]
    first = n + 1
    for li, t in enumerate(titles, 1):
        n += 1
        lessons.append(dict(id=n, part=pi, lesson=li, title=t))
    parts.append(dict(n=pi, title=title, desc=desc, first=first, last=n, count=len(titles)))
total = n

# --- clases
shutil.rmtree(ROOT / "classes", ignore_errors=True)
for L in lessons:
    p = parts[L["part"] - 1]
    prev_ = f"[← {fmt(L['id']-1)}](../{fmt(L['id']-1)}/README.md)" if L["id"] > 1 else "—"
    next_ = f"[{fmt(L['id']+1)} →](../{fmt(L['id']+1)}/README.md)" if L["id"] < total else "—"
    head = (
        f"# Clase {fmt(L['id'])} — {L['title']}\n\n"
        f"**Parte {p['n']:02d} · {p['title']} · clase {L['lesson']}/{p['count']}**\n\n"
        f"[🏠 Programa](../../README.md) · [📋 Índice de clases](../README.md) · {prev_} · {next_}\n\n"
        f"## Propósito\n"
        f"Construir una competencia utilizable sobre **{L['title']}**, dentro de la parte "
        f"«{p['title']}», conectándola con lectura, escritura, edición, producción o negocio del libro según corresponda.\n\n"
    )
    d = ROOT / "classes" / fmt(L["id"])
    d.mkdir(parents=True)
    (d / "README.md").write_text(head + TPL, encoding="utf-8")

idx = ["# 📋 Índice de clases\n",
       f"**{total} clases en {len(parts)} partes** de tamaño variable (de {min(p['count'] for p in parts)} a {max(p['count'] for p in parts)} clases por parte, según el alcance de cada tema).\n"]
for p in parts:
    idx.append(f"\n## Parte {p['n']:02d} — {p['title']} · {p['count']} clases\n\n_{p['desc']}_\n")
    for L in lessons:
        if L["part"] == p["n"]:
            idx.append(f"- [{fmt(L['id'])} · {L['title']}]({fmt(L['id'])}/README.md)")
(ROOT / "classes/README.md").write_text("\n".join(idx) + "\n", encoding="utf-8")

# --- datos
(ROOT / "data/curriculum.json").write_text(json.dumps(
    [dict(L, part_title=parts[L["part"] - 1]["title"]) for L in lessons], ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
with open(ROOT / "data/curriculum.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "part", "lesson", "title", "part_title"])
    for L in lessons:
        w.writerow([L["id"], L["part"], L["lesson"], L["title"], parts[L["part"] - 1]["title"]])
sizes = [p["count"] for p in parts]
(ROOT / "data/manifest.json").write_text(json.dumps({
    "program": "Programa Integral del Libro y la Edición",
    "version": VERSION, "classes": total, "parts": len(parts), "routes": 29, "atlas": 3,
    "part_size_min": min(sizes), "part_size_max": max(sizes),
    "part_sizes": sizes,
    "non_regression": ["IA editorial y científica", "adaptación audiovisual/escénica/transmedia",
                       "publicación científica", "autopublicación y plataformas"],
}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

# --- programa maestro
pm = [f"# Programa maestro\n\n## {len(parts)} partes · {total} clases\n",
      "El tamaño de cada parte depende de su alcance; el programa no es un número cerrado y crece añadiendo clases en [`scripts/curriculum_source.py`](../scripts/curriculum_source.py).\n"]
for p in parts:
    pm.append(f"{p['n']:02d}. **{p['title']}** — clases {fmt(p['first'])}–{fmt(p['last'])} ({p['count']})")
(ROOT / "docs/PROGRAMA-MAESTRO.md").write_text("\n".join(pm) + "\n\n" + TAIL, encoding="utf-8")

# --- README: tabla de partes y cifras
rows = ["| # | Parte | Clases | Total |", "|--:|---|---|--:|"]
for p in parts:
    rows.append(f"| {p['n']:02d} | {p['title']} | [{fmt(p['first'])}–{fmt(p['last'])}](classes/{fmt(p['first'])}/README.md) | {p['count']} |")
rd = (ROOT / "README.md").read_text(encoding="utf-8")
rd = re.sub(r"<!-- partes:inicio -->.*?<!-- partes:fin -->", lambda m: "<!-- partes:inicio -->\n" + "\n".join(rows) + "\n<!-- partes:fin -->", rd, flags=re.S)
rd = rd.replace("{TOTAL}", str(total))
(ROOT / "README.md").write_text(rd, encoding="utf-8")
print(f"{len(parts)} partes, {total} clases, tamaños {min(sizes)}–{max(sizes)} ({len(set(sizes))} distintos)")
