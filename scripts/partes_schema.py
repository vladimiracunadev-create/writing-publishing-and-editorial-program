"""Validación del contenido pedagógico de cada bloque (data/partes/NN.json)."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LISTAS = ["trata", "lugar", "antes", "hilo", "debates", "estudiar"]


def palabras(s):
    return len(str(s).split())


def validar(n, data=None, titulos=None):
    """Devuelve la lista de problemas del bloque n (vacía si todo está bien)."""
    if titulos is None:
        cur = json.loads((ROOT / "data/curriculum.json").read_text(encoding="utf-8"))
        titulos = [x["title"] for x in cur if x["part"] == n]
    f = ROOT / "data/partes" / f"{n:02d}.json"
    errs = []
    if data is None:
        if not f.is_file():
            return [f"falta data/partes/{n:02d}.json"]
        try:
            data = json.loads(f.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            return [f"JSON inválido: {e}"]
    if data.get("parte") != n:
        errs.append("campo parte incorrecto")
    if palabras(data.get("resumen", "")) < 5:
        errs.append("resumen vacío")
    mins = {"trata": 4, "lugar": 2, "antes": 2, "hilo": 2, "debates": 2, "estudiar": 2}
    for k in LISTAS:
        v = data.get(k)
        if not isinstance(v, list) or len(v) < mins[k] or any(palabras(p) < 25 for p in v):
            errs.append(f"{k}: se esperan ≥{mins[k]} párrafos de ≥25 palabras")
    if not isinstance(data.get("prerrequisitos"), list) or any(not isinstance(p, int) or p >= n or p < 1 for p in data["prerrequisitos"]):
        errs.append("prerrequisitos: lista de partes menores que la actual")
    prosa = sum(len(str(x)) for k in LISTAS for x in (data.get(k) or []))
    if prosa < 5000:
        errs.append(f"texto narrativo (trata, lugar, antes, hilo, debates, estudiar) = {prosa} caracteres; mínimo 5000")
    cl = data.get("clases", [])
    if [c.get("t") for c in cl] != titulos:
        errs.append(f"clases: deben ser {len(titulos)} entradas con los títulos exactos y en orden (hay {len(cl)})")
    for c in cl:
        if palabras(c.get("d", "")) < 60 or palabras(c.get("e", "")) < 3:
            errs.append(f"clase «{c.get('t')}»: descripción <60 palabras o evidencia vacía")
    fases = data.get("fases", [])
    pos = 1
    if not (2 <= len(fases) <= 4):
        errs.append("fases: 2 a 4")
    for fa in fases:
        if fa.get("desde") != pos or fa.get("hasta", 0) < pos or fa.get("color") not in ("amber", "blue", "green", "violet"):
            errs.append("fases: contiguas, desde 1, con color válido")
            break
        pos = fa["hasta"] + 1
    if fases and pos != len(titulos) + 1:
        errs.append("fases: no cubren todas las clases")
    chk = {"conceptos": (4, "t", "d"), "ejemplos": (2, "t", "d"), "errores": (5, "error", "correccion"), "glosario": (8, "es", "def"),
           "referencias": (5, "ref", "uso")}
    for k, (m, a, b) in chk.items():
        v = data.get(k, [])
        if len(v) < m or any(not x.get(a) or not x.get(b) for x in v):
            errs.append(f"{k}: mínimo {m} entradas completas")
    for k, m in (("al_terminar", 6), ("cierre", 5)):
        if len(data.get(k, [])) < m:
            errs.append(f"{k}: mínimo {m}")
    for r in data.get("referencias", []):
        if r.get("estado") not in ("sugerida", "oficial"):
            errs.append("referencias: estado debe ser sugerida u oficial")
            break
    if not isinstance(data.get("propuestas"), list):
        errs.append("propuestas: lista (puede ser vacía)")
    else:
        for p in data["propuestas"]:
            if p.get("despues_de") not in titulos:
                errs.append(f"propuestas: «despues_de» debe ser un título existente ({p.get('titulo')})")
    return errs
