#!/usr/bin/env python3
"""Uso: python3 scripts/check_clase.py DESDE [HASTA]"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from clases import leer, palabras, validar  # noqa: E402

a = int(sys.argv[1])
b = int(sys.argv[2]) if len(sys.argv) > 2 else a
bad = 0
for n in range(a, b + 1):
    e = validar(n)
    bad += bool(e)
    print(f"{n:04d}: " + (f"OK ({palabras(leer(n)[1])} palabras)" if not e else "; ".join(e)))
sys.exit(1 if bad else 0)
