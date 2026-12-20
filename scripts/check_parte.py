#!/usr/bin/env python3
"""Uso: python3 scripts/check_parte.py NN [NN ...]"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from partes_schema import validar  # noqa: E402

bad = 0
for a in sys.argv[1:]:
    e = validar(int(a))
    print(f"Parte {int(a):02d}: " + ("OK" if not e else "\n  - " + "\n  - ".join(e)))
    bad += bool(e)
sys.exit(1 if bad else 0)
