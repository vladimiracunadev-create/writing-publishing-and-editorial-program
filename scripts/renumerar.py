#!/usr/bin/env python3
"""Actualiza la numeración propia de cada bloque tras cambiar el currículo.

Uso (después de editar `curriculum_source.py` y ANTES de regenerar):

    python3 scripts/renumerar.py
    python3 scripts/build_curriculum.py
    python3 scripts/audit.py

Compara `data/curriculum.json` (numeración anterior) con `curriculum_source.py`
(numeración nueva), identifica cada clase por bloque y título, mueve sus archivos
de `data/clases/` y reescribe las referencias en los documentos escritos a mano.
Entiende también la numeración antigua, global, de cuatro cifras.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from curriculum_source import PARTS  # noqa: E402

# Documentos escritos a mano (o con bloques escritos a mano) que citan clases
FUENTES = ["README.md", "AGENTS.md", "CONTRIBUTING.md", "ROADMAP.md", "CHANGELOG.md", "docs/**/*.md",
           "paths/*.md", "roles/*.md", "atlas/*.md", "labs/*.md", "templates/*.md", "sources/*.md",
           "business/*.md", "autoevaluaciones/*.md", "autoevaluaciones/*.json", "data/partes/*.json"]
EXCLUIR = {"docs/EQUIVALENCIAS-NUMERACION.md", "docs/PROGRAMA-MAESTRO.md", "docs/syllabus.md",
           "roles/README.md", "paths/README.md"}


def nueva_numeracion():
    """{(parte, título): (parte, clase)} según curriculum_source."""
    out = {}
    for p, (_, _, cuerpo) in enumerate(PARTS, 1):
        titulos = [t.strip() for t in cuerpo.strip().splitlines() if t.strip()]
        if len(titulos) != len(set(titulos)):
            sys.exit(f"bloque {p:02d}: hay títulos de clase repetidos")
        for i, t in enumerate(titulos, 1):
            out[(p, t)] = (p, i)
    return out


def mapa():
    """Lista de (clave_antigua, bloque, clase) para las clases que siguen existiendo."""
    antes = json.loads((ROOT / "data/curriculum.json").read_text(encoding="utf-8"))
    ahora = nueva_numeracion()
    pares, perdidas = [], []
    for x in antes:
        k = (x["part"], x["title"])
        if k not in ahora:
            perdidas.append(f"{x['part']:02d} · {x['title']}")
            continue
        vieja = f"{x['id']:04d}" if "id" in x else f"{x['part']:02d}.{x['lesson']:02d}"
        pares.append((vieja, *ahora[k]))
    if perdidas:
        sys.exit("Estas clases cambiaron de título o desaparecieron; resuélvelo a mano primero:\n  "
                 + "\n  ".join(perdidas))
    return pares


def archivo(clave):
    if "." in clave:
        b, c = clave.split(".")
        return ROOT / "data/clases" / b / f"{c}.md"
    return ROOT / "data/clases" / f"{clave}.md"


def mover_clases(pares):
    """Mueve los archivos en dos pasos para que ningún destino pise a otro."""
    pendientes = []
    for vieja, b, c in pares:
        origen, destino = archivo(vieja), ROOT / "data/clases" / f"{b:02d}" / f"{c:02d}.md"
        if origen.is_file() and origen != destino:
            tmp = origen.with_suffix(".tmp")
            origen.rename(tmp)
            pendientes.append((tmp, destino, vieja, b, c))
    for tmp, destino, vieja, b, c in pendientes:
        destino.parent.mkdir(parents=True, exist_ok=True)
        t = tmp.read_text(encoding="utf-8")
        # nombres de archivo de evidencia que llevan el número de la clase: «0198-defensa.md»
        t = t.replace(f"`{vieja.replace('.', '-')}-", f"`{b:02d}-{c:02d}-")
        destino.write_text(t, encoding="utf-8")
        tmp.unlink()
    return len(pendientes)


def reescribir(texto, nuevo):
    """nuevo: {clave_antigua: (bloque, clase)}."""
    cod = lambda k: "{:02d}.{:02d}".format(*nuevo[k])
    ruta = lambda k: "classes/{:02d}/{:02d}/".format(*nuevo[k])
    global_ = any("." not in k for k in nuevo)
    num = r"(?:0\d{3}|10\d\d)" if global_ else r"\d\d\.\d\d"
    enlace = r"classes/(\d{4})/" if global_ else r"classes/(\d\d)/(\d\d)/"
    marcas = []

    def guardar(s):
        marcas.append(s)
        return f"\x00{len(marcas) - 1}\x00"

    def por_enlace(m):
        k = m[1] if global_ else f"{m[1]}.{m[2]}"
        return guardar(ruta(k)) if k in nuevo else m[0]

    texto = re.sub(enlace, por_enlace, texto)
    cita = lambda m: guardar(cod(m[0])) if m[0] in nuevo else m[0]
    if global_:
        # cualquier número de cuatro cifras, salvo recuentos («1097 clases», «1000 palabras»)
        texto = re.sub(rf"(?<![\d.,/-])(?<!clases-){num}(?![\d])(?![.,]\d)(?!\s+(?:clases|classes|palabras|\|))", cita, texto)
    else:
        # con «BB.CC» solo se tocan citas reconocibles: «[01.02 ·», «[01.02]», «clase 01.02»
        texto = re.sub(rf"((?:\[|[Cc]lases? |proyecto |\()(?:{num}(?:, | y |–| a ))*){num}",
                       lambda m: re.sub(num, cita, m[0]), texto)
    return re.sub(r"\x00(\d+)\x00", lambda m: marcas[int(m[1])], texto)


def tabla(pares):
    filas = ["# Equivalencias de numeración\n",
             "Hasta la versión 0.1.0 las clases se numeraban de forma acumulada (0001–1097). Desde entonces cada bloque numera las suyas desde 01 y una clase se cita como **bloque.clase**. Esta tabla permite localizar una clase citada con el número antiguo.\n",
             "[🏠 README principal](../README.md) · [📋 Índice de clases](../classes/README.md)\n",
             "| Número anterior | Bloque.clase | Título |", "|---|---|---|"]
    titulos = {v: t for (_, t), v in nueva_numeracion().items()}
    filas += [f"| {v} | {b:02d}.{c:02d} | {titulos[(b, c)]} |" for v, b, c in pares]
    (ROOT / "docs/EQUIVALENCIAS-NUMERACION.md").write_text("\n".join(filas) + "\n", encoding="utf-8")


def actualizar_tabla(nuevo):
    """La primera columna (número anterior) es histórica; la segunda sigue a la clase."""
    f = ROOT / "docs/EQUIVALENCIAS-NUMERACION.md"
    if f.is_file():
        t = re.sub(r"(?m)^(\| \d{4} \| )(\d\d\.\d\d)( \|)",
                   lambda m: m[1] + ("{:02d}.{:02d}".format(*nuevo[m[2]]) if m[2] in nuevo else m[2]) + m[3],
                   f.read_text(encoding="utf-8"))
        f.write_text(t, encoding="utf-8")


def main():
    pares = mapa()
    if all(v == f"{b:02d}.{c:02d}" for v, b, c in pares):
        print("La numeración no cambió: no hay nada que actualizar.")
        return
    nuevo = {v: (b, c) for v, b, c in pares}
    movidas = mover_clases(pares)
    tocados = 0
    for patron in FUENTES:
        for f in ROOT.glob(patron):
            if f.relative_to(ROOT).as_posix() in EXCLUIR:
                continue
            t = f.read_text(encoding="utf-8")
            r = reescribir(t, nuevo)
            if r != t:
                f.write_text(r, encoding="utf-8")
                tocados += 1
    if any("." not in v for v, _, _ in pares):
        tabla(pares)
    else:
        actualizar_tabla(nuevo)
    print(f"{movidas} clases movidas, {tocados} documentos actualizados. Ejecuta ahora build_curriculum.py.")


if __name__ == "__main__":
    main()
