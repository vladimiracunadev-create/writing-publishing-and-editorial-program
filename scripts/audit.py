#!/usr/bin/env python3
"""Auditoría estructural del programa (solo biblioteca estándar).

Comprueba que el currículo es coherente: 500 clases numeradas 001-500,
CSV y JSON alineados, y que todos los enlaces relativos de los Markdown
apuntan a archivos existentes.  Uso: python scripts/audit.py
"""
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors: list[str] = []

# 1. Clases 001..500
for n in range(1, 501):
    if not (ROOT / "classes" / f"{n:03d}" / "README.md").is_file():
        errors.append(f"falta classes/{n:03d}/README.md")

# 2. CSV y JSON alineados
with open(ROOT / "data/curriculum.csv", encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))
data = json.loads((ROOT / "data/curriculum.json").read_text(encoding="utf-8"))
if len(rows) != 500 or len(data) != 500:
    errors.append(f"currículo incompleto: csv={len(rows)} json={len(data)} (se esperaban 500)")
for r, j in zip(rows, data):
    if int(r["id"]) != j["id"] or r["title"] != j["title"]:
        errors.append(f"CSV/JSON difieren en la clase {r['id']}")
        break
if {j["part"] for j in data} != set(range(1, 26)):
    errors.append("las partes no son exactamente 1..25")

# 3. Enlaces relativos
link = re.compile(r"\[[^\]]*\]\(([^)#\s]+)(?:#[^)]*)?\)")
for md in ROOT.rglob("*.md"):
    if ".git" in md.parts:
        continue
    for target in link.findall(md.read_text(encoding="utf-8")):
        if re.match(r"^(https?:|mailto:)", target):
            continue
        if not (md.parent / target).resolve().exists():
            errors.append(f"{md.relative_to(ROOT)}: enlace roto -> {target}")

if errors:
    print("\n".join(errors[:50]))
    print(f"\n{len(errors)} problema(s)")
    sys.exit(1)
print("OK: 500 clases, 25 partes, CSV/JSON alineados, enlaces válidos.")
