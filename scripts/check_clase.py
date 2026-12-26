#!/usr/bin/env python3
"""Uso: python3 scripts/check_clase.py BLOQUE [CLASE]   (por ejemplo: 3, o 3 12)"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from clases import ROOT, leer, palabras, validar  # noqa: E402

bloque = int(sys.argv[1])
todas = [x["code"] for x in json.loads((ROOT / "data/curriculum.json").read_text(encoding="utf-8")) if x["part"] == bloque]
codigos = [f"{bloque:02d}.{int(sys.argv[2]):02d}"] if len(sys.argv) > 2 else todas
bad = 0
for c in codigos:
    e = validar(c)
    bad += bool(e)
    print(f"{c}: " + (f"OK ({palabras(leer(c)[1])} palabras)" if not e else "; ".join(e)))
sys.exit(1 if bad else 0)
