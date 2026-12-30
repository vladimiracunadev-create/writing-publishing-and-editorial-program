#!/usr/bin/env python3
"""Actualiza la numeración propia de cada bloque tras cambiar el currículo.

Uso (después de editar `curriculum_source.py` y ANTES de regenerar):

    python3 scripts/renumerar.py
    python3 scripts/build_curriculum.py
    python3 scripts/audit.py

Compara `data/curriculum.json` (numeración anterior) con `curriculum_source.py`
(numeración nueva), identifica cada clase por el **título de su bloque** y el suyo
(así se puede insertar un bloque entero), mueve sus archivos de `data/clases/` y
reescribe las referencias en los documentos escritos a mano. Si cambian los números
de bloque, mueve también `data/partes/` y los informes de fuentes, y actualiza
«bloque N», «parte N», enlaces a `partes/` y los campos numéricos de `data/`.

    python3 scripts/renumerar.py --simular   # muestra el plan sin tocar nada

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
           "business/*.md", "autoevaluaciones/*.md", "autoevaluaciones/*.json", "data/partes/*.json",
           "data/clases/*/*.md", "data/glosario/*.json"]
EXCLUIR = {"docs/EQUIVALENCIAS-NUMERACION.md", "docs/PROGRAMA-MAESTRO.md", "docs/syllabus.md",
           "roles/README.md", "paths/README.md"}


def nueva_numeracion():
    """{(título del bloque, título): (parte, clase)} según curriculum_source."""
    out = {}
    nombres = [n for n, _, _ in PARTS]
    if len(nombres) != len(set(nombres)):
        sys.exit("hay títulos de bloque repetidos")
    for p, (nombre, _, cuerpo) in enumerate(PARTS, 1):
        titulos = [t.strip() for t in cuerpo.strip().splitlines() if t.strip()]
        if len(titulos) != len(set(titulos)):
            sys.exit(f"bloque {p:02d}: hay títulos de clase repetidos")
        for i, t in enumerate(titulos, 1):
            out[(nombre, t)] = (p, i)
    return out


def mapa():
    """Lista de (clave_antigua, bloque, clase) para las clases que siguen existiendo."""
    antes = json.loads((ROOT / "data/curriculum.json").read_text(encoding="utf-8"))
    ahora = nueva_numeracion()
    pares, perdidas = [], []
    for x in antes:
        k = (x["part_title"], x["title"])
        if k not in ahora:
            perdidas.append(f"{x['part']:02d} · {x['title']}")
            continue
        vieja = f"{x['id']:04d}" if "id" in x else f"{x['part']:02d}.{x['lesson']:02d}"
        pares.append((vieja, *ahora[k]))
    destinos = [(b, c) for _, b, c in pares]
    if len(destinos) != len(set(destinos)):
        sys.exit("dos clases tendrían el mismo destino")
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


def mapa_bloques():
    """{número de bloque anterior: nuevo} solo para los bloques que cambian."""
    antes = json.loads((ROOT / "data/curriculum.json").read_text(encoding="utf-8"))
    nuevos = {n: i for i, (n, _, _) in enumerate(PARTS, 1)}
    out = {}
    for x in antes:
        if x["part_title"] in nuevos and nuevos[x["part_title"]] != x["part"]:
            out[x["part"]] = nuevos[x["part_title"]]
    return out


_SEP = r"(?:\s*(?:,|–|—|-| y | a | al | o | e | u )\s*(?:(?:el|la|los|las) )?)"
_REF = re.compile(rf"(?i)\b((?:bloques?|partes?)\*{{0,2}} +\*{{0,2}})(\d{{1,2}}(?!\d|\.\d)(?:{_SEP}\d{{1,2}}(?!\d|\.\d))*)")


def desplazar_bloques(texto, bm):
    """Actualiza las citas de bloques («parte 23», «bloques 26 y 27», enlaces a partes/)."""
    nn = lambda s: f"{bm[int(s)]:0{len(s)}d}" if int(s) in bm else s
    texto = _REF.sub(lambda m: m[1] + re.sub(r"\d+", lambda n: nn(n[0]), m[2]), texto)
    texto = re.sub(r"\[(\d\d)((?: ·| —)?[^\]\n]*)\](?=\((?:\.\./|\./)*(?:partes/)?\d\d-[a-z])",
                   lambda m: f"[{nn(m[1])}{m[2]}]", texto)
    return re.sub(r"(partes/|glosarios/bloque-|verificacion-fuentes/bloque-)(\d\d)(?=-[a-z]|\.md\b)",
                  lambda m: m[1] + nn(m[2]), texto)


def _lista(m, bm):
    return m[1] + re.sub(r"\d+", lambda n: str(bm.get(int(n[0]), int(n[0]))), m[2]) + m[3]


def desplazar_datos(bm):
    """Campos numéricos de data/ y autoevaluaciones/, sin reformatear los archivos."""
    def editar(ruta, patron, fn=None):
        f = ROOT / ruta
        if f.is_file():
            f.write_text(re.sub(patron, fn or (lambda m: _lista(m, bm)), f.read_text(encoding="utf-8")), encoding="utf-8")

    editar("data/paths.json", r"(\[)([\d,\s]+)(\])")
    editar("data/roles.json", r'(")((?:\d{1,2},)*\d{1,2})(")')
    editar("autoevaluaciones/preguntas.json", r'("parte":\s*)(\d+)()')
    editar("data/glosario/pares.json", r'("bloques":\s*\[)([\d,\s]*)(\])')
    partes = sorted((ROOT / "data/partes").glob("*.json"), reverse=True)
    for f in partes:
        n = int(f.stem)
        rel = f.relative_to(ROOT).as_posix()
        editar(rel, r'("parte":\s*)(\d+)()')
        editar(rel, r'("prerrequisitos":\s*\[)([\d,\s]*)(\])')
    for patron, nombre in (("data/partes/*.json", "{:02d}.json"), ("docs/verificacion-fuentes/bloque-*.md", "bloque-{:02d}.md")):
        for f in sorted(ROOT.glob(patron), reverse=True):
            n = int(f.stem.split("-")[-1])
            if n in bm:
                destino = f.with_name(nombre.format(bm[n]))
                if destino.exists():
                    sys.exit(f"colisión: {destino} ya existe")
                f.rename(destino)


def equivalencias_bloques(pares, bm):
    titulos = {v: t for (_, t), v in nueva_numeracion().items()}
    filas = ["# Equivalencias tras insertar bloques\n",
             "Cuando se inserta un bloque, los posteriores corren un lugar. Esta tabla permite localizar una clase citada con el número anterior.\n",
             "[🏠 README principal](../README.md) · [📋 Índice de clases](../classes/README.md)\n",
             "| Antes | Ahora | Título |", "|---|---|---|"]
    filas += [f"| {v} | {b:02d}.{c:02d} | {titulos[(b, c)]} |" for v, b, c in pares if "." in v and int(v[:2]) in bm]
    (ROOT / "docs/EQUIVALENCIAS-BLOQUES.md").write_text("\n".join(filas) + "\n", encoding="utf-8")


def main():
    simular = "--simular" in sys.argv
    bm = mapa_bloques()
    pares = mapa()
    if all(v == f"{b:02d}.{c:02d}" for v, b, c in pares):
        print("La numeración no cambió: no hay nada que actualizar.")
        return
    nuevo = {v: (b, c) for v, b, c in pares}
    existentes = {f"{f.parent.name}.{f.stem}" for f in (ROOT / "data/clases").glob("*/*.md")}
    huerfanas = sorted(existentes - {v for v, _, _ in pares})
    if huerfanas:
        sys.exit(f"archivos de clase sin correspondencia: {huerfanas[:10]}")
    if simular:
        cambian = [(v, b, c) for v, b, c in pares if v != f"{b:02d}.{c:02d}"]
        print(f"Bloques que cambian: {bm}")
        print(f"Clases que cambian de código: {len(cambian)}")
        for v, b, c in cambian[:5] + cambian[-5:]:
            print(f"  {v} → {b:02d}.{c:02d}")
        return
    movidas = mover_clases(pares)
    tocados = 0
    for patron in FUENTES:
        for f in ROOT.glob(patron):
            if f.relative_to(ROOT).as_posix() in EXCLUIR:
                continue
            t = f.read_text(encoding="utf-8")
            r = reescribir(t, nuevo)
            if bm and f.suffix == ".md" or bm and f.parent.name in ("partes", "glosario"):
                r = desplazar_bloques(r, bm)
            if r != t:
                f.write_text(r, encoding="utf-8")
                tocados += 1
    if any("." not in v for v, _, _ in pares):
        tabla(pares)
    else:
        actualizar_tabla(nuevo)
    if bm:
        desplazar_datos(bm)
        equivalencias_bloques(pares, bm)
    print(f"{movidas} clases movidas, {tocados} documentos actualizados. Ejecuta ahora build_curriculum.py.")


if __name__ == "__main__":
    main()
