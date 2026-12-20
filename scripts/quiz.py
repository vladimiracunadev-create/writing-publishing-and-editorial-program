#!/usr/bin/env python3
"""Autoevaluación en terminal. Uso: python3 scripts/quiz.py [--parte N] [--n 10]"""
import argparse
import json
import random
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("--parte", type=int)
ap.add_argument("--n", type=int, default=10)
a = ap.parse_args()
qs = json.loads((Path(__file__).resolve().parent.parent / "autoevaluaciones/preguntas.json").read_text(encoding="utf-8"))["preguntas"]
if a.parte:
    qs = [q for q in qs if q["parte"] == a.parte]
random.shuffle(qs)
ok = 0
for i, q in enumerate(qs[: a.n], 1):
    print(f"\n{i}. [Parte {q['parte']:02d}] {q['pregunta']}")
    for j, o in enumerate(q["opciones"]):
        print(f"   {'abcd'[j]}) {o}")
    r = input("   Tu respuesta: ").strip().lower()[:1]
    if r and "abcd".find(r) == q["respuesta"]:
        ok += 1
        print("   ✅ Correcto.")
    else:
        print(f"   ❌ Era {'abcd'[q['respuesta']]}) {q['opciones'][q['respuesta']]}")
    print(f"   {q['explicacion']}")
n = min(len(qs), a.n)
print(f"\nResultado: {ok}/{n}" + (f" ({100*ok//n}%)" if n else ""))
