"""Glosarios del programa. Lo llama build_curriculum.py.

Fuentes: la tabla «## Glosario» de cada clase (data/clases), data/roles.json y
data/glosario/{niveles,oficio,pares}.json. Escribe docs/GLOSARIO.md, docs/glosarios/
(salvo esencial.md, que se mantiene a mano) y assets/glosarios.svg.
"""
import json
import re
import unicodedata
from html import escape
from pathlib import Path

R = Path(__file__).resolve().parent.parent
OUT = R / "docs" / "glosarios"
TIPOS = ["imprenta y producción", "edición y corrección", "derechos y contratos", "comercial y distribución",
         "digital y metadatos", "escritura y escena", "latinismo y abreviatura"]
AVISO = ("> ⚠️ **Material de estudio, no es fuente.** Las definiciones orientan la lectura; verifica en la norma o la obra "
         "de referencia antes de citar. No las ha revisado una persona experta.")
NAV = "[📖 Todos los glosarios](../GLOSARIO.md) · [🏠 README principal](../../README.md)"


def clave(s):
    s = unicodedata.normalize("NFD", s.lower()).replace("n\u0303", "n~")
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn")
    return re.sub(r"[^a-z0-9~ ]", "", s).strip()


def letra(s):
    k = clave(s)
    return k[0] if k[:1].isalpha() else "0"


def celda(s):
    return s.strip().replace("\\|", "|").replace("|", "\\|").replace("<", "&lt;").replace("\n", " ")


def datos(nombre):
    p = R / "data" / "glosario" / f"{nombre}.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else []


def terminos_de_clases():
    """{clave: {"t": término, "en": inglés, "def": definición, "clases": [códigos]}}"""
    T = {}
    for f in sorted((R / "data" / "clases").glob("*/*.md")):
        m = re.search(r"^## Glosario\n(.*?)(?=^## |\Z)", f.read_text(encoding="utf-8"), re.M | re.S)
        filas = [l for l in (m.group(1) if m else "").split("\n") if l.startswith("|")][2:]
        for l in filas:
            c = [x.strip() for x in re.split(r"(?<!\\)\|", l.strip().strip("|"))]
            if len(c) < 3 or not clave(c[0]):
                continue
            d = T.setdefault(clave(c[0]), {"t": c[0].strip("*"), "en": c[1], "def": c[2], "clases": []})
            cod = f"{f.parent.name}.{f.stem}"
            if cod not in d["clases"]:
                d["clases"].append(cod)
    return T


def enlaces(clases, n=4):
    s = " · ".join(f"[{c}](../../classes/{c.replace('.', '/')}/README.md)" for c in clases[:n])
    return s + (f" · +{len(clases) - n}" if len(clases) > n else "")


def pagina(nombre, titulo, intro, cuerpo):
    (OUT / f"{nombre}.md").write_text("\n".join([f"# {titulo}", "", NAV, "", intro, "", AVISO, ""] + cuerpo).rstrip() + "\n",
                                      encoding="utf-8")


def tabla(cols, filas):
    return ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)] + ["| " + " | ".join(f) + " |" for f in filas] + [""]


def por_letra(items, campo, fila, cols):
    grupos = {}
    for d in sorted(items, key=lambda d: clave(d[campo])):
        grupos.setdefault(letra(d[campo]), []).append(d)
    nom = lambda l: "0-9" if l == "0" else l.upper()
    out = [" · ".join(f"[{nom(l)}](#{nom(l).lower()})" for l in sorted(grupos)), ""]
    for l in sorted(grupos):
        out += [f"## {nom(l)}", ""] + tabla(cols, [fila(d) for d in grupos[l]])
    return out


def generar(parts):
    OUT.mkdir(parents=True, exist_ok=True)
    for p in OUT.glob("*.md"):
        if p.name != "esencial.md":
            p.unlink()
    T = terminos_de_clases()
    todos = list(T.values())
    niveles, oficio, pares = datos("niveles"), datos("oficio"), datos("pares")
    roles = json.loads((R / "data" / "roles.json").read_text(encoding="utf-8"))
    indice = []  # (grupo, icono y nombre, archivo, para quién, entradas)

    fila = lambda d: [f"**{celda(d['t'])}**", celda(d["en"]), celda(d["def"]), enlaces(d["clases"])]
    cols = ["Término", "Inglés", "Definición", "Clases"]
    letras = {}
    for d in todos:
        letras.setdefault(letra(d["t"]), []).append(d)
    nombre_letra = lambda l: "0-9" if l == "0" else l.replace("n~", "ñ").upper()
    for l, ds in letras.items():
        pagina(f"letra-{nombre_letra(l).lower()}", f"🔎 Diccionario: {nombre_letra(l)}", f"**{len(ds)} términos** de las clases.",
               tabla(cols, [fila(d) for d in sorted(ds, key=lambda d: clave(d["t"]))]))

    bloques = []
    for p in parts:
        n = f"{p['n']:02d}"
        ds = sorted([d for d in todos if any(c.startswith(n + ".") for c in d["clases"])], key=lambda d: clave(d["t"]))
        if not ds:
            continue
        pagina(f"bloque-{n}", f"🧱 Glosario del bloque {n}: {p['title']}",
               f"**{len(ds)} términos**. [Ir a la guía del bloque](../../partes/{p['file']}).",
               tabla(cols, [[f"**{celda(d['t'])}**", celda(d["en"]), celda(d["def"]),
                             enlaces([c for c in d["clases"] if c.startswith(n + ".")])] for d in ds]))
        bloques.append((n, p["title"], len(ds)))

    if niveles:
        pagina("simple", "📘 Glosario simple", f"**{len(niveles)} términos esenciales** en lenguaje cotidiano, para quien empieza.",
               por_letra(niveles, "termino", lambda d: [f"**{celda(d['termino'])}**", celda(d["simple"])], ["Término", "En palabras simples"]))
        pagina("profesional", "📕 Glosario profesional", f"**{len(niveles)} términos esenciales** con la precisión que pide el oficio.",
               por_letra(niveles, "termino", lambda d: [f"**{celda(d['termino'])}**", celda(d["profesional"])], ["Término", "Definición profesional"]))
        indice += [("Empezar", "📘 Glosario simple", "simple", "Quien empieza", len(niveles)),
                   ("Empezar", "📕 Glosario profesional", "profesional", "Quien ya trabaja en el oficio", len(niveles))]
    indice.append(("Empezar", "⭐ Glosario esencial", "esencial", "Repaso rápido de lo central",
                   sum(1 for l in (OUT / "esencial.md").read_text(encoding="utf-8").split("\n") if l.startswith("| **"))))

    if oficio:
        malos = [d["expresion"] for d in oficio if d["tipo"] not in TIPOS]
        assert not malos, f"oficio.json: tipo inválido en {malos[:5]}"
        cuerpo = []
        for t in TIPOS:
            ds = sorted([d for d in oficio if d["tipo"] == t], key=lambda d: clave(d["expresion"]))
            if ds:
                cuerpo += [f"## {t.capitalize()}", ""] + tabla(["Expresión", "Qué significa", "Cómo se usa"],
                    [[f"**{celda(d['expresion'])}**", celda(d["significado"]), celda(d["uso"])] for d in ds])
        pagina("oficio", "🗣️ Vocabulario del oficio", f"**{len(oficio)} expresiones** de imprenta, edición, contratos, librería y escena. Los ejemplos son ficticios.", cuerpo)
        indice.append(("Oficio", "🗣️ Vocabulario del oficio", "oficio", "Quien entra a una editorial o imprenta", len(oficio)))

    if pares:
        pb = lambda bs: " · ".join(f"[{b:02d}](../../partes/{parts[b - 1]['file']})" for b in bs)
        pagina("pares", "🔀 Conceptos frente a frente", f"**{len(pares)} pares** que se usan como si fueran lo mismo.",
               tabla(["Concepto", "Frente a", "La diferencia", "Bloques"],
                     [[f"**{celda(d['a'])}**", f"**{celda(d['b'])}**", celda(d["diferencia"]), pb(d["bloques"])]
                      for d in sorted(pares, key=lambda d: clave(d["a"]))]))
        conf = {}
        for d in pares:
            for x, y in ((d["a"], d["b"]), (d["b"], d["a"])):
                conf.setdefault(clave(x), [x, []])[1].append(y)
        items = [{"t": v[0], "o": sorted(set(v[1]), key=clave)} for v in conf.values()]
        pagina("se-confunden", "⚖️ Se suelen confundir", f"**{len(items)} términos** y con qué no confundirlos. La diferencia se explica en [frente a frente](pares.md).",
               por_letra(items, "t", lambda d: [f"**{celda(d['t'])}**", ", ".join(celda(o) for o in d["o"])], ["Término", "No confundir con"]))
        indice += [("Oficio", "🔀 Conceptos frente a frente", "pares", "Quien repasa para evaluarse", len(pares)),
                   ("Oficio", "⚖️ Se suelen confundir", "se-confunden", "Quien duda de un término", len(items))]

    ingles = [d for d in todos if clave(d["en"]) and clave(d["en"]) != clave(d["t"])]
    iguales = [d for d in todos if clave(d["en"]) and clave(d["en"]) == clave(d["t"])]
    pagina("ingles", "🌐 Inglés – español", f"**{len(ingles)} equivalencias** para leer en inglés. La traducción depende del contexto.",
           por_letra(ingles, "en", lambda d: [celda(d["en"]), f"**{celda(d['t'])}**", enlaces(d["clases"], 2)], ["Inglés", "Español", "Clases"]))
    sig = [d for d in todos if re.search(r"\b[A-ZÁÉÍÓÚ]{2,}\d*\b", d["t"])]
    pagina("siglas", "🔤 Siglas y abreviaturas", f"**{len(sig)} términos** con sigla.", tabla(cols, [fila(d) for d in sorted(sig, key=lambda d: clave(d["t"]))]))
    pagina("anglicismos", "🌍 Voces que se usan en inglés", f"**{len(iguales)} términos** que el oficio usa sin traducir.",
           tabla(cols, [fila(d) for d in sorted(iguales, key=lambda d: clave(d["t"]))]))
    cuerpo, nroles = [], 0
    for _, familia, rs in roles:
        cuerpo += [f"## {familia}", ""] + [f"- **[{r[1]}](../../roles/{r[0]}.md)**" for r in rs] + [""]
        nroles += len(rs)
    pagina("actores", "👥 Quién es quién en el mundo del libro", f"**{nroles} cargos y oficios**, cada uno con su ficha.", cuerpo)
    indice += [("Idiomas y siglas", "🌐 Inglés – español", "ingles", "Quien lee en inglés", len(ingles)),
               ("Idiomas y siglas", "🌍 Voces en inglés", "anglicismos", "Jerga internacional", len(iguales)),
               ("Idiomas y siglas", "🔤 Siglas y abreviaturas", "siglas", "Consulta rápida", len(sig)),
               ("Oficio", "👥 Quién es quién", "actores", "Quien no conoce los cargos", nroles)]

    hub = ["# 📖 Glosarios", "", "[🏠 README principal](../README.md) · [👋 Empieza aquí](EMPIEZA-AQUI.md)", "",
           "![Los glosarios del programa](../assets/glosarios.svg)", "",
           f"El mundo del libro habla varios lenguajes: el de la escritura, el del taller, el de la imprenta, el de los contratos y el inglés del sector. "
           f"Las clases definen **{len(todos)} términos**. Elige según lo que buscas.", ""]
    for grupo in ["Empezar", "Oficio", "Idiomas y siglas"]:
        hub += [f"## {grupo}", ""] + tabla(["Glosario", "Para quién", "Entradas"],
            [[f"[{n}](glosarios/{a}.md)", q, str(k)] for g, n, a, q, k in indice if g == grupo])
    hub += ["## 🔎 Diccionario por letra", "",
            " · ".join(f"[{nombre_letra(l)}](glosarios/letra-{nombre_letra(l).lower()}.md)" for l in sorted(letras)), "",
            "## 🧱 Por bloque", "", "El mismo término puede cambiar de sentido según el área.", ""]
    hub += tabla(["Bloque", "Términos"], [[f"[{n} · {t}](glosarios/bloque-{n}.md)", str(k)] for n, t, k in bloques])
    hub += [AVISO, "", "## Cómo estudiar con los glosarios", "", "1. Tapa la definición profesional y reconstrúyela desde la simple.",
            "2. Escribe un ejemplo ficticio y un caso que quede fuera.", "3. Repasa los conceptos frente a frente.", "4. Vuelve a los 7 y a los 30 días.", "",
            "## Cómo se mantienen", "", "Se **generan** con `python3 scripts/build_curriculum.py` desde el glosario de cada clase y "
            "[`data/glosario/`](../data/glosario/); solo [esencial.md](glosarios/esencial.md) se edita a mano."]
    (R / "docs" / "GLOSARIO.md").write_text("\n".join(hub) + "\n", encoding="utf-8")
    svg(indice, len(todos))
    return {n for n, _, _ in bloques}


def svg(indice, total):
    filas = (len(indice) + 1) // 2
    h = 110 + filas * 62
    o = [f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 960 {h}' font-family='Segoe UI, Helvetica, Arial, sans-serif' role='img'>"
         f"<title>Los glosarios del programa</title><desc>Cada glosario y su número de entradas.</desc><rect width='960' height='{h}' rx='16' fill='#f8fafc'/>"
         f"<text x='30' y='44' font-size='21' font-weight='700' fill='#5b21b6'>Los glosarios del programa</text>"
         f"<text x='30' y='68' font-size='14' fill='#475569'>{total} términos definidos en las clases</text>"]
    for i, (_, n, _, _, k) in enumerate(indice):
        x, y = 30 + (i % 2) * 456, 88 + (i // 2) * 62
        o.append(f"<rect x='{x}' y='{y}' width='444' height='50' rx='10' fill='#fff' stroke='#7c5cff' stroke-width='1.6'/>"
                 f"<text x='{x + 18}' y='{y + 31}' font-size='15' fill='#0f172a'>{escape(n)}</text>"
                 f"<text x='{x + 426}' y='{y + 31}' text-anchor='end' font-size='15' font-weight='700' fill='#5b21b6'>{k}</text>")
    (R / "assets" / "glosarios.svg").write_text("".join(o) + "</svg>\n", encoding="utf-8")
