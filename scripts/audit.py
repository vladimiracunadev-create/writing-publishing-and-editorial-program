#!/usr/bin/env python3
"""Auditoría estructural del programa (solo biblioteca estándar).

Comprueba que el currículo es coherente: clases numeradas desde 01 en cada bloque, partes de
tamaño variable, CSV, JSON y manifiesto alineados, y que todos los enlaces relativos de los Markdown
apuntan a archivos existentes.  Uso: python scripts/audit.py
"""
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors: list[str] = []

# 1. Currículo (fuente de verdad: data/curriculum.json) y manifiesto
data = json.loads((ROOT / "data/curriculum.json").read_text(encoding="utf-8"))
manifest = json.loads((ROOT / "data/manifest.json").read_text(encoding="utf-8"))
total = len(data)
for x in data:
    if x.get("code") != f"{x['part']:02d}.{x['lesson']:02d}" or "id" in x:
        errors.append(f"código de clase incorrecto: {x.get('code')}")
for p_ in {x["part"] for x in data}:
    if [x["lesson"] for x in data if x["part"] == p_] != list(range(1, sum(x["part"] == p_ for x in data) + 1)):
        errors.append(f"bloque {p_:02d}: las clases no van desde 01 sin huecos")
parts = sorted({x["part"] for x in data})
if parts != list(range(1, len(parts) + 1)):
    errors.append("las partes no son consecutivas desde 1")
sizes = [sum(1 for x in data if x["part"] == p) for p in parts]
if (manifest["classes"], manifest["parts"], manifest["part_sizes"]) != (total, len(parts), sizes):
    errors.append("data/manifest.json no coincide con curriculum.json")
if manifest["version"] != (ROOT / "VERSION").read_text().strip():
    errors.append("manifest.version distinto de VERSION")
if len(set(sizes)) < 2:
    errors.append("todas las partes miden igual: el currículo debe ser de tamaño variable")

# 2. Una carpeta por clase (bloque/clase) y CSV alineado
for x in data:
    if not (ROOT / "classes" / f"{x['part']:02d}" / f"{x['lesson']:02d}" / "README.md").is_file():
        errors.append(f"falta la clase {x['code']}")
if len(list((ROOT / "classes").glob("*/*/README.md"))) != total:
    errors.append("classes/ no tiene exactamente las clases del currículo")
with open(ROOT / "data/curriculum.csv", encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))
if len(rows) != total or any(r["code"] != x["code"] or r["title"] != x["title"] for r, x in zip(rows, data)):
    errors.append("CSV y JSON difieren")

# 2a. Sin restos de la numeración acumulada (salvo la tabla de equivalencias)
for f in list(ROOT.rglob("*.md")) + list((ROOT / "data/partes").glob("*.json")):
    if ".git" in f.parts or f.name == "EQUIVALENCIAS-NUMERACION.md":
        continue
    s = f.read_text(encoding="utf-8")
    if re.search(r"classes/\d{4}|\[(?:0\d{3}|10\d\d)[\] ]|[Cc]lases? (?:0\d{3}|10\d\d)\b(?! (?:clases|palabras))", s):
        errors.append(f"{f.relative_to(ROOT)}: queda una referencia con la numeración antigua")


# 2b. Roles: catálogo, fichas completas y secciones obligatorias
roles = json.loads((ROOT / "data/roles.json").read_text(encoding="utf-8"))
slugs = {s for _, _, rs in roles for s, _, _ in rs}
if manifest.get("roles") != len(slugs):
    errors.append("manifest.roles no coincide con data/roles.json")
SECCIONES = ["Qué es y por qué importa", "Un día en el cargo", "Qué decide", "Entregables", "Competencias",
             "Cómo se diferencia", "Ruta de formación", "Progresión", "Condiciones de trabajo", "Errores frecuentes",
             "Señales de que estás listo", "Referencias de partida"]
for s in sorted(slugs):
    f = ROOT / "roles" / f"{s}.md"
    if not f.is_file():
        errors.append(f"falta la ficha roles/{s}.md")
        continue
    txt = f.read_text(encoding="utf-8")
    for sec in SECCIONES:
        if sec not in txt:
            errors.append(f"roles/{s}.md: falta la sección «{sec}»")
    if re.search(r"\b\d[\d.,]*\s?(USD|CLP|EUR|€|\$)", txt):
        errors.append(f"roles/{s}.md: parece contener cifras monetarias (prohibido)")
for f in (ROOT / "roles").glob("*.md"):
    if f.stem != "README" and f.stem not in slugs:
        errors.append(f"roles/{f.name} no está en data/roles.json")

# 2c. Codificación UTF-8 y sin mojibake
for md in ROOT.rglob("*.md"):
    if ".git" in md.parts:
        continue
    try:
        s = md.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        errors.append(f"{md.relative_to(ROOT)}: no es UTF-8")
        continue
    if "Ã" in s or "â€" in s:
        errors.append(f"{md.relative_to(ROOT)}: posible mojibake")


# 2d. Menciones "Parte NN · Título" coherentes con el currículo (detecta numeraciones obsoletas)
ptitle = {}
for x in data:
    ptitle[x["part"]] = x["part_title"]
mencion = re.compile(r"Parte (\d{1,2}) · ([^\]\n(|)]+)")
for md in ROOT.rglob("*.md"):
    if ".git" in md.parts or "classes" in md.parts:
        continue
    for num, name in mencion.findall(md.read_text(encoding="utf-8")):
        n = int(num)
        if n not in ptitle or not ptitle[n].startswith(name.strip().rstrip(".,;:")):
            errors.append(f"{md.relative_to(ROOT)}: «Parte {num} · {name.strip()}» no coincide con el currículo")


# 2e. Banco de autoevaluación
bank = json.loads((ROOT / "autoevaluaciones/preguntas.json").read_text(encoding="utf-8"))["preguntas"]
for q in bank:
    if len(q["opciones"]) != 4 or q["respuesta"] not in range(4) or q["parte"] not in ptitle or not q["explicacion"]:
        errors.append(f"autoevaluaciones: pregunta {q.get('id')} mal formada")
if len({q["id"] for q in bank}) != len(bank):
    errors.append("autoevaluaciones: ids repetidos")


# 2f. Guías pedagógicas de los bloques (data/partes/NN.json)
sys.path.insert(0, str(ROOT / "scripts"))
from partes_schema import validar as _validar_bloque  # noqa: E402
con_guia = 0
for n_ in parts:
    if (ROOT / "data/partes" / f"{n_:02d}.json").is_file():
        con_guia += 1
        for e_ in _validar_bloque(n_):
            errors.append(f"data/partes/{n_:02d}.json: {e_}")

# 2g. Clases desarrolladas
from clases import validar as _validar_clase, repetidos as _repetidos, existentes as _existentes, DIR as _DIRC  # noqa: E402
_codigos = _existentes()
_nc = len(_codigos)
_validos = {x["code"] for x in data}
for c_ in _codigos:
    if c_ not in _validos:
        errors.append(f"data/clases: {c_} no está en el currículo")
    for e_ in _validar_clase(c_):
        errors.append(f"data/clases {c_}: {e_}")
if list(_DIRC.glob("*.md")):
    errors.append("data/clases: hay archivos fuera de la carpeta de su bloque")
for a_, b_, ini_ in _repetidos(_codigos):
    errors.append(f"párrafo repetido entre las clases {a_} y {b_}: {ini_}…")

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
print(f"OK: {total} clases en {len(parts)} partes (tamaños {min(sizes)}-{max(sizes)}), datos alineados, {con_guia}/{len(parts)} bloques con guía completa, {_nc} clases desarrolladas, enlaces válidos.")
