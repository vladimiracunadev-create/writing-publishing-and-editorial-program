"""Clases desarrolladas: lectura, validación y figuras SVG de data/clases/BB/CC.md (bloque/clase).

Formato: un bloque ```json inicial con {"figuras": [...]} y después el cuerpo Markdown
con las secciones obligatorias. Cada figura se inserta con {{figura:N}}.
"""
import json
import re
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
DIR = ROOT / "data/clases"
MIN_PALABRAS = 5000
SECCIONES = ["Antes de empezar", "Resultados de aprendizaje", "Por qué importa", "La idea, paso a paso",
             "Ejemplo guiado", "Práctica", "Ejercicios", "Errores comunes", "Autoevaluación",
             "Glosario", "Evidencia y criterio de aceptación", "Límites", "Fuentes", "Conexiones y siguiente paso"]
TIPOS = {"flujo": (3, 7), "ciclo": (3, 6), "comparacion": (2, 3), "matriz": (4, 4), "capas": (3, 6)}


def ruta(c):
    """Archivo de la clase de código «BB.CC» (bloque.clase)."""
    b, n = c.split(".")
    return DIR / b / f"{n}.md"


def existentes():
    """Códigos «BB.CC» de todas las clases escritas."""
    return [f"{f.parent.name}.{f.stem}" for f in sorted(DIR.glob("*/*.md"))]


def leer(c):
    """(meta, cuerpo) de la clase «BB.CC», o None si no hay archivo."""
    f = ruta(c)
    if not f.is_file():
        return None
    t = f.read_text(encoding="utf-8")
    m = re.match(r"\s*```json\n(.*?)\n```\n(.*)$", t, re.S)
    if not m:
        raise ValueError("falta el bloque ```json inicial")
    return json.loads(m.group(1)), m.group(2).strip()


def prosa(cuerpo):
    s = re.sub(r"```.*?```", "", cuerpo, flags=re.S)
    s = re.sub(r"^## Fuentes.*?(?=^## |\Z)", "", s, flags=re.S | re.M)
    s = re.sub(r"\{\{figura:\d+\}\}|</?[a-zA-Z][^>\n]*>|^#+ .*$|^\|[-: |]+\|$", "", s, flags=re.M)
    return re.sub(r"\s+", " ", s).strip()


def palabras(cuerpo):
    return len(re.findall(r"\w+(?:[-’']\w+)*", prosa(cuerpo)))


def repetidos(ids):
    """Párrafos largos idénticos entre clases distintas (relleno)."""
    visto, malos = {}, []
    for n in ids:
        try:
            r = leer(n)
        except (ValueError, json.JSONDecodeError):
            continue
        if not r:
            continue
        for p in r[1].split("\n\n"):
            p = p.strip()
            if len(p.split()) > 30:
                if p in visto and visto[p] != n:
                    malos.append((visto[p], n, p[:60]))
                visto.setdefault(p, n)
    return malos


def validar(n):
    try:
        r = leer(n)
    except (ValueError, json.JSONDecodeError) as e:
        return [f"formato inválido: {e}"]
    if r is None:
        return ["falta el archivo"]
    meta, cuerpo = r
    errs = []
    tam = palabras(cuerpo)
    if tam < MIN_PALABRAS:
        errs.append(f"texto de {tam} palabras; mínimo {MIN_PALABRAS} (sin contar Fuentes, código ni títulos)")
    parrafos = [p.strip() for p in cuerpo.split("\n\n") if len(p.split()) > 30]
    if len(parrafos) != len(set(parrafos)):
        errs.append("hay párrafos repetidos")
    titulos = re.findall(r"^## (.+?)\s*$", cuerpo, re.M)
    faltan = [s for s in SECCIONES if s not in titulos]
    if faltan:
        errs.append("faltan secciones: " + ", ".join(faltan))
    # encabezados repetidos entre hermanos (markdownlint MD024)
    ruta_h, vistos = {}, set()
    for almohadillas, h in re.findall(r"^(#{2,6}) +(.+?) *$", re.sub(r"^```.*?^```", "", cuerpo, flags=re.M | re.S), re.M):
        nivel = len(almohadillas)
        clave = (tuple(ruta_h.get(n) for n in range(2, nivel)), nivel, h)
        if clave in vistos:
            errs.append("encabezado repetido: " + h)
            break
        vistos.add(clave)
        ruta_h = {n: v for n, v in ruta_h.items() if n < nivel}
        ruta_h[nivel] = h
    if re.search(r"^# ", re.sub(r"```.*?```", "", cuerpo, flags=re.S), re.M):
        errs.append("no uses encabezados de nivel 1")
    if re.search(r"\]\((?!https://|#)", cuerpo):
        errs.append("no uses enlaces relativos (los añade el generador)")
    sin_bloques = re.sub(r"^```.*?^```", "", cuerpo, flags=re.M | re.S)
    for linea in sin_bloques.split("\n"):
        if any(c != c.strip() for c in re.findall(r"(?<!`)`([^`]+)`(?!`)", linea)):
            errs.append("código en línea con espacios en los bordes (usa '[ ]')")
            break
    if re.search(r"^> {2,}(?![-*+ ]|\d+[.)])", cuerpo, re.M):
        errs.append("cita con varios espacios tras '>' (usa '> &emsp;' para sangrar)")
    figs = meta.get("figuras", [])
    if not 2 <= len(figs) <= 3:
        errs.append("de 2 a 3 figuras")
    for i, f in enumerate(figs, 1):
        t = f.get("tipo")
        if t not in TIPOS:
            errs.append(f"figura {i}: tipo debe ser {'/'.join(TIPOS)}")
            continue
        mn, mx = TIPOS[t]
        el = f.get("elementos", [])
        if not mn <= len(el) <= mx:
            errs.append(f"figura {i} ({t}): de {mn} a {mx} elementos")
        if any(not e.get("t") or len(e["t"]) > 34 or len(e.get("d", "")) > 90 for e in el):
            errs.append(f"figura {i}: cada elemento lleva t (≤34) y d (≤90)")
        if not f.get("titulo") or len(f.get("alt", "")) < 40:
            errs.append(f"figura {i}: falta titulo o alt (≥40 caracteres)")
        if f"{{{{figura:{i}}}}}" not in cuerpo:
            errs.append(f"figura {i}: falta el marcador {{{{figura:{i}}}}} en el texto")
    return errs


# ---------- SVG ----------
FONT = 'font-family="Helvetica,Arial,sans-serif"'
PAL = [("#ece6ff", "#7c5cff"), ("#dcebff", "#1f6feb"), ("#d9f2e3", "#2e8b57"), ("#fff4d6", "#b97f00")]


def _wrap(txt, ancho):
    out, cur = [], ""
    for w in txt.split():
        if cur and len(cur) + 1 + len(w) > ancho:
            out.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    return out + ([cur] if cur else [])


def _caja(x, y, w, h, e, i, ancho):
    fill, stroke = PAL[i % len(PAL)]
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="1.6"/>']
    ty = y + 24
    for ln in _wrap(e["t"], ancho):
        o.append(f'<text x="{x+12}" y="{ty}" font-size="14" font-weight="bold" fill="#1a1a2e" {FONT}>{escape(ln)}</text>')
        ty += 17
    ty += 3
    for ln in _wrap(e.get("d", ""), int(ancho * 1.18)):
        o.append(f'<text x="{x+12}" y="{ty}" font-size="12" fill="#333" {FONT}>{escape(ln)}</text>')
        ty += 15
    return "".join(o)


def _alto(e, ancho):
    return 36 + 17 * len(_wrap(e["t"], ancho)) + 15 * len(_wrap(e.get("d", ""), int(ancho * 1.18)))


def svg(f):
    t, el = f["tipo"], f["elementos"]
    W, top = 720, 56
    body = []
    if t in ("flujo", "capas"):
        y = top
        for i, e in enumerate(el):
            x, w = (90, 540) if t == "flujo" else (30 + i * 22, 660 - i * 44)
            ancho = int((w - 24) / 8.6)
            h = _alto(e, ancho)
            body.append(_caja(x, y, w, h, e, i, ancho))
            y += h
            if i < len(el) - 1:
                if t == "flujo":
                    body.append(f'<line x1="360" y1="{y+2}" x2="360" y2="{y+22}" stroke="#7c5cff" stroke-width="2.5" marker-end="url(#a)"/>')
                    y += 28
                else:
                    y += 8
        H = y + 24
    else:
        cols = len(el) if t == "comparacion" else 2 if t == "matriz" else (2 if len(el) == 4 else 3)
        gap = 44 if t == "ciclo" else 18
        w = (W - 60 - (cols - 1) * gap) // cols
        ancho = int((w - 24) / 8.4)
        h = max(_alto(e, ancho) for e in el)
        filas = (len(el) + cols - 1) // cols
        pos = []
        for i in range(len(el)):
            r, c = divmod(i, cols)
            if t == "ciclo" and r % 2:
                c = cols - 1 - c  # recorrido en zigzag para que las flechas sean cortas
            pos.append((30 + c * (w + gap), top + r * (h + gap)))
        for i, e in enumerate(el):
            x, y = pos[i]
            body.append(_caja(x, y, w, h, e, i, ancho))
        H = top + filas * h + (filas - 1) * gap + 26
        if t == "ciclo":
            for i in range(len(el) - 1):
                (x1, y1), (x2, y2) = pos[i], pos[i + 1]
                if y1 == y2:
                    a, b = (x1 + w + 3, x2 - 5) if x2 > x1 else (x1 - 3, x2 + w + 5)
                    body.append(f'<line x1="{a}" y1="{y1+h/2}" x2="{b}" y2="{y1+h/2}" stroke="#7c5cff" stroke-width="2.5" marker-end="url(#a)"/>')
                else:
                    body.append(f'<line x1="{x1+w/2}" y1="{y1+h+3}" x2="{x2+w/2}" y2="{y2-5}" stroke="#7c5cff" stroke-width="2.5" marker-end="url(#a)"/>')
            body.append(f'<text x="30" y="{H+8}" font-size="12" fill="#555" {FONT}>↻ tras el último paso se vuelve al primero</text>')
            H += 26
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img">'
            f'<title>{escape(f["titulo"])}</title><desc>{escape(f["alt"])}</desc>'
            '<defs><marker id="a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#7c5cff"/></marker></defs>'
            f'<rect width="{W}" height="{H}" rx="14" fill="#fbfaff" stroke="#7c5cff"/>')
    tit = f'<text x="30" y="36" font-size="18" font-weight="bold" fill="#2b1f6b" {FONT}>{escape(f["titulo"])}</text>'
    return head + tit + "".join(body) + "</svg>\n"
