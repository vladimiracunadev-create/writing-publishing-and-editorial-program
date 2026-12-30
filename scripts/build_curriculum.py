#!/usr/bin/env python3
"""Genera clases, datos y documentos derivados desde curriculum_source.py.

Uso: python3 scripts/build_curriculum.py
Escribe: classes/BB/CC/README.md (bloque/clase), classes/README.md, data/curriculum.{json,csv},
data/manifest.json, docs/PROGRAMA-MAESTRO.md y los bloques marcados del README.
"""
import csv
import json
import unicodedata
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from curriculum_source import PARTS  # noqa: E402
from render_parte import render as render_bloque, svg_mapa, svg_fases, svg_contexto  # noqa: E402
from partes_schema import validar as validar_bloque  # noqa: E402
import clases as CL  # noqa: E402

VERSION = (ROOT / "VERSION").read_text().strip()
TPL = (ROOT / "scripts/templates/clase.md").read_text(encoding="utf-8")
TAIL = (ROOT / "scripts/templates/maestro-cola.md").read_text(encoding="utf-8")
ROLES = json.loads((ROOT / "data/roles.json").read_text(encoding="utf-8"))
role_parts = {}  # parte -> [(slug, nombre)]
for fam, fname, rs in ROLES:
    for slug, name, ps in rs:
        for p in ps.split(","):
            role_parts.setdefault(int(p), []).append((slug, name))


def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:60]
fmt = lambda L: f"{L['part']:02d}/{L['lesson']:02d}"  # carpeta de una clase: bloque/clase

parts, lessons = [], []
for pi, (title, desc, body) in enumerate(PARTS, 1):
    titles = [l.strip() for l in body.strip().splitlines() if l.strip()]
    for li, t in enumerate(titles, 1):
        lessons.append(dict(code=f"{pi:02d}.{li:02d}", part=pi, lesson=li, title=t))
    parts.append(dict(n=pi, title=title, desc=desc, count=len(titles)))
total = len(lessons)


def rango(p):
    return f"{p['n']:02d}.01–{p['n']:02d}.{p['count']:02d}"


def nav_clase(i, p):
    """Barras de navegación de la clase i: clase anterior/siguiente y bloque anterior/siguiente."""
    def enlace(j, delante):
        if not 0 <= j < total:
            return "⛔ última clase" if delante else "⛔ primera clase"
        o = lessons[j]
        t = f"Clase {o['code']}" + ("" if o["part"] == p["n"] else " (otro bloque)")
        return f"[{t} →](../../{fmt(o)}/README.md)" if delante else f"[← {t}](../../{fmt(o)}/README.md)"

    def bloque(k, delante):
        if not 1 <= k <= len(parts):
            return "⛔ último bloque" if delante else "⛔ primer bloque"
        t = f"Bloque {k:02d}"
        return f"[{t} {'⏭' if delante else ''}](../../../partes/{parts[k-1]['file']})" if delante else f"[⏮ {t}](../../../partes/{parts[k-1]['file']})"

    clases_ = " · ".join([enlace(i - 1, False), f"[📘 Bloque {p['n']:02d}](../../../partes/{p['file']})",
                         "[📋 Índice](../../README.md)", "[🏠 Inicio](../../../README.md)", enlace(i + 1, True)])
    bloques_ = bloque(p["n"] - 1, False) + " · " + bloque(p["n"] + 1, True)
    return clases_, bloques_

def que_se_estudia(L):
    d = BLOQUES.get(L["part"])
    if not d:
        return ""
    c = d["clases"][L["lesson"] - 1]
    return f"## Qué se estudia en esta clase\n\n{c['d']}\n\n**Evidencia sugerida:** {c['e']}\n\n"


def roles_line(pn):
    rs = role_parts.get(pn, [])
    if not rs:
        return ""
    return "**Roles que más usan esta parte:** " + " · ".join(f"[{n}](../../../roles/{s}.md)" for s, n in rs[:6]) + "\n\n"


# --- contenido pedagógico por bloque (data/partes/NN.json), si existe
BLOQUES = {}
for p_ in parts:
    f_ = ROOT / "data/partes" / f"{p_['n']:02d}.json"
    if f_.is_file():
        d_ = json.loads(f_.read_text(encoding="utf-8"))
        errs_ = validar_bloque(p_["n"], d_, [L["title"] for L in lessons if L["part"] == p_["n"]])
        if errs_:
            print(f"AVISO parte {p_['n']:02d}: contenido pedagógico no válido, se omite: {errs_[:2]}")
        else:
            BLOQUES[p_["n"]] = d_
for p_ in parts:
    p_["file"] = f"{p_['n']:02d}-{slug(p_['title'])}.md"

# --- clases desarrolladas: cada una se publica si su archivo es válido; así, añadir una
# clase a un bloque ya desarrollado no devuelve las demás a ficha
DESARROLLADAS = set()
for L in lessons:
    if CL.ruta(L["code"]).is_file():
        errs_ = CL.validar(L["code"])
        if errs_:
            print(f"AVISO clase {L['code']} no válida, no se publica: {errs_[0]}")
        else:
            DESARROLLADAS.add(L["code"])


def pagina_desarrollada(i, L, p):
    meta, cuerpo = CL.leer(L["code"])
    sv = ROOT / "assets/diagramas/clases"
    sv.mkdir(parents=True, exist_ok=True)
    base = fmt(L).replace("/", "-")
    for k, f in enumerate(meta["figuras"], 1):
        (sv / f"{base}-{k}.svg").write_text(CL.svg(f), encoding="utf-8")
        cuerpo = cuerpo.replace(f"{{{{figura:{k}}}}}", f"![{f['alt']}](../../../assets/diagramas/clases/{base}-{k}.svg)")
    barra, bloques_ = nav_clase(i, p)
    return (f'<div align="center">\n\n# 📗 Clase {L["code"]} — {L["title"]}\n\n'
            f'**Bloque {p["n"]:02d} · {p["title"]} · clase {L["lesson"]} de {p["count"]}**\n\n'
            f'![estado](https://img.shields.io/badge/estado-desarrollada-2e8b57?style=flat-square) ![revisión](https://img.shields.io/badge/revisión_experta-pendiente-e67e22?style=flat-square) ![versión](https://img.shields.io/badge/versión-{VERSION}-7c5cff?style=flat-square)\n\n'
            f'**{barra}**\n\n{bloques_}\n\n</div>\n\n---\n\n{roles_line(L["part"])}{cuerpo}\n\n---\n\n'
            f'<div align="center">\n\n**{barra}**\n\n{bloques_}\n\n[📖 Glosario general](../../../docs/GLOSARIO.md) · [🤖 Declaración de uso de IA](../../../templates/declaracion-uso-ia.md)\n\nContenido educativo bajo [CC BY-NC-SA 4.0](../../../LICENSE-CONTENT.md). No es asesoría legal ni garantiza empleo o ingresos.\n\n</div>\n')


# --- clases
for p_ in parts:
    p_["file"] = f"{p_['n']:02d}-{slug(p_['title'])}.md"
shutil.rmtree(ROOT / "classes", ignore_errors=True)
shutil.rmtree(ROOT / "assets/diagramas/clases", ignore_errors=True)
for i, L in enumerate(lessons):
    p = parts[L["part"] - 1]
    barra, bloques_ = nav_clase(i, p)
    head = (
        f"# Clase {L['code']} — {L['title']}\n\n"
        f"**Bloque {p['n']:02d} · {p['title']} · clase {L['lesson']} de {p['count']}**\n\n"
        f"{barra}\n\n{bloques_}\n\n"
        f"{roles_line(L['part'])}"
        f"{que_se_estudia(L)}"
        f"## Propósito\n"
        f"Construir una competencia utilizable sobre **{L['title']}**, dentro del bloque "
        f"«{p['title']}», conectándola con lectura, escritura, edición, producción o negocio del libro según corresponda.\n\n"
    )
    d = ROOT / "classes" / fmt(L)
    d.mkdir(parents=True)
    pie = f"\n---\n\n{barra}\n\n{bloques_}\n"
    (d / "README.md").write_text(pagina_desarrollada(i, L, p) if L["code"] in DESARROLLADAS else head + TPL.rstrip("\n") + "\n" + pie, encoding="utf-8")

idx = ["# 📋 Índice de clases\n",
       f"**{total} clases en {len(parts)} bloques.** Cada bloque numera sus clases desde 01 y una clase se cita como **bloque.clase**. Son de tamaño variable (de {min(p['count'] for p in parts)} a {max(p['count'] for p in parts)} clases por bloque, según el alcance de cada tema). Numeración anterior: [equivalencias](../docs/EQUIVALENCIAS-NUMERACION.md).\n"]
for p in parts:
    idx.append(f"\n## Parte {p['n']:02d} — {p['title']} · {p['count']} clases\n\n_{p['desc']}_\n")
    for L in lessons:
        if L["part"] == p["n"]:
            idx.append(f"- [{L['code']} · {L['title']}]({fmt(L)}/README.md)")
(ROOT / "classes/README.md").write_text("\n".join(idx) + "\n", encoding="utf-8")

# --- datos
(ROOT / "data/curriculum.json").write_text(json.dumps(
    [dict(L, part_title=parts[L["part"] - 1]["title"]) for L in lessons], ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
with open(ROOT / "data/curriculum.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["code", "part", "lesson", "title", "part_title"])
    for L in lessons:
        w.writerow([L["code"], L["part"], L["lesson"], L["title"], parts[L["part"] - 1]["title"]])
sizes = [p["count"] for p in parts]
(ROOT / "data/manifest.json").write_text(json.dumps({
    "program": "Programa Integral del Libro y la Edición",
    "version": VERSION, "classes": total, "parts": len(parts), "routes": 29, "atlas": 3, "roles": sum(len(r[2]) for r in ROLES), "role_families": len(ROLES),
    "part_size_min": min(sizes), "part_size_max": max(sizes),
    "part_sizes": sizes,
    "non_regression": ["IA editorial y científica", "adaptación audiovisual/escénica/transmedia",
                       "publicación científica", "autopublicación y plataformas"],
}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

# --- programa maestro
pm = [f"# Programa maestro\n\n## {len(parts)} partes · {total} clases\n",
      "El tamaño de cada parte depende de su alcance; el programa no es un número cerrado y crece añadiendo clases en [`scripts/curriculum_source.py`](../scripts/curriculum_source.py).\n"]
for p in parts:
    pm.append(f"{p['n']:02d}. **{p['title']}** — clases {rango(p)} ({p['count']})")
(ROOT / "docs/PROGRAMA-MAESTRO.md").write_text("\n".join(pm) + "\n\n" + TAIL, encoding="utf-8")

# --- glosarios
import glosarios  # noqa: E402
glosarios.generar(parts)
import premios  # noqa: E402
premios.generar(parts)

# --- README: tabla de partes y cifras
rows = ["| Bloque | Tema | Qué se aprende | Clases | Guía |", "|--:|---|---|--:|---|"]
for p in parts:
    resumen = BLOQUES[p["n"]]["resumen"] if p["n"] in BLOQUES else p["desc"]
    rows.append(f"| **{p['n']:02d}** | [{p['title']}](partes/{p['file']}) | {resumen} | [{p['count']}](classes/{p['n']:02d}/01/README.md) | {'📘' if p['n'] in BLOQUES else '📝'}{' ✅ clases' if all(f"{p['n']:02d}.{i:02d}" in DESARROLLADAS for i in range(1, p['count'] + 1)) else ''} |")
rd = (ROOT / "README.md").read_text(encoding="utf-8")
rd = re.sub(r"<!-- partes:inicio -->.*?<!-- partes:fin -->", lambda m: "<!-- partes:inicio -->\n" + "\n".join(rows) + "\n<!-- partes:fin -->", rd, flags=re.S)
rd = rd.replace("{TOTAL}", str(total))
(ROOT / "README.md").write_text(rd, encoding="utf-8")

# --- páginas de parte (mapa de aprendizaje)
shutil.rmtree(ROOT / "partes", ignore_errors=True)
shutil.rmtree(ROOT / "assets/diagramas/partes", ignore_errors=True)
(ROOT / "partes").mkdir()
index = ["# 🗂️ Los bloques del programa\n", "Cada **bloque** (parte) tiene su guía: de qué trata, por qué está en ese lugar, mapa de clases en SVG, clase por clase, conceptos, ejemplos, errores, glosario, cierre y fuentes. Total: **%d bloques · %d clases**.\n\n[🏠 README principal](../README.md) · [📋 Clases](../classes/README.md) · [👥 Roles](../roles/README.md)\n" % (len(parts), total),
         "| # | Bloque | Clases | Horas aprox. | Guía |", "|--:|---|--:|--:|---|"]
HPC = 2.0  # horas estimadas por clase (estudio + práctica)
for p in parts:
    fn = f"{p['n']:02d}-{slug(p['title'])}.md"
    p["file"] = fn
    ls = [L for L in lessons if L["part"] == p["n"]]
    pv = f"[← Parte {p['n']-1:02d}]({parts[p['n']-2]['n']:02d}-{slug(parts[p['n']-2]['title'])}.md)" if p["n"] > 1 else "—"
    nx = f"[Parte {p['n']+1:02d} →]({parts[p['n']]['n']:02d}-{slug(parts[p['n']]['title'])}.md)" if p["n"] < len(parts) else "—"
    rl = role_parts.get(p["n"], [])
    out = [f"# Parte {p['n']:02d} — {p['title']}\n",
           f"[🏠 Programa](../README.md) · [🗂️ Partes](README.md) · [📋 Clases](../classes/README.md) · {pv} · {nx}\n",
           f"> {p['desc']}\n",
           f"**{p['count']} clases** ({rango(p)}) · **~{int(p['count']*HPC)} h** estimadas (≈{p['count']*HPC/10:.1f} semanas a 10 h/semana).\n",
           "## 🧭 Recorrido clase por clase\n",
           "| Orden | Clase | Qué se trabaja | Evidencia |", "|--:|---|---|---|"]
    for L in ls:
        ev = "Artefacto de cierre del proyecto" if L["title"].startswith(("Proyecto", "Simulador", "Capstone")) else "Evidencia de clase (ver plantilla)"
        out.append(f"| {L['lesson']} | [{L['code']}](../classes/{fmt(L)}/README.md) | {L['title']} | {ev} |")
    out += ["", "## 👥 Roles que más usan esta parte\n"]
    out += [f"- [{n}](../roles/{s}.md)" for s, n in rl] or ["- Formación transversal para todos los roles."]
    out += ["", "## 📎 Cómo cerrar la parte\n",
            "1. Reúne la evidencia de cada clase en tu portafolio (plantilla: [evidencia de clase](../templates/evidencia-de-clase.md)).",
            "2. Autoevalúate con la [rúbrica](../docs/rubrica-evaluacion.md).",
            "3. Si usaste IA, completa la [declaración de uso de IA](../templates/declaracion-uso-ia.md).", ""]
    page = "\n".join(out)
    estado = "📝 resumen"
    if p["n"] in BLOQUES:
        d = BLOQUES[p["n"]]
        prev_ = parts[p["n"] - 2] if p["n"] > 1 else None
        next_ = parts[p["n"]] if p["n"] < len(parts) else None
        page = render_bloque(p, parts, lessons, d, rl, fmt, {"prev": prev_, "next": next_, "total": total, "version": VERSION, "desarrolladas": DESARROLLADAS})
        sv = ROOT / "assets/diagramas/partes"
        sv.mkdir(parents=True, exist_ok=True)
        cl_ = [{"t": L["title"]} for L in ls]
        (sv / f"{p['n']:02d}-mapa.svg").write_text(svg_mapa(p["n"], p["title"], cl_, d["fases"]), encoding="utf-8")
        (sv / f"{p['n']:02d}-fases.svg").write_text(svg_fases(p["n"], p["title"], d["fases"]), encoding="utf-8")
        (sv / f"{p['n']:02d}-contexto.svg").write_text(svg_contexto(p["n"], p["title"], d["prerrequisitos"], next_, {x["n"]: x for x in parts}), encoding="utf-8")
        estado = "📘 guía completa"
    (ROOT / "partes" / fn).write_text(page, encoding="utf-8")
    index.append(f"| {p['n']:02d} | [{p['title']}]({fn}) | {p['count']} | ~{int(p['count']*HPC)} | {estado} |")
(ROOT / "partes/README.md").write_text("\n".join(index) + "\n", encoding="utf-8")

# --- syllabus
hrs = int(total * HPC)
sy = ["# 📅 Syllabus y cronograma\n",
      f"Planificación temporal del **Programa Integral del Libro y la Edición** ({total} clases · {len(parts)} partes). Las horas son **estimaciones** de {HPC:g} h por clase (estudio + práctica + evidencia).\n",
      f"> Ritmo de referencia: **~10 h/semana** → programa completo ≈ **{hrs/10/4.33:.0f} meses** ({hrs} h). A tiempo completo (~30 h/semana): ≈ **{hrs/30/4.33:.0f} meses**. No es obligatorio hacerlo entero: usa las [rutas](../paths/README.md) o los [roles](../roles/README.md).\n",
      "## Horas por parte\n", "| Parte | Tema | Clases | Horas aprox. | Semanas @10h |", "|--:|---|--:|--:|--:|"]
for p in parts:
    h = p["count"] * HPC
    sy.append(f"| {p['n']:02d} | [{p['title']}](../partes/{p['file']}) | {p['count']} | ~{int(h)} | {h/10:.1f} |")
sy += ["", f"**Total:** {total} clases · ~{hrs} h", "",
       "## Plan de 40 semanas (itinerario de formación general, 10 h/semana)\n",
       "| Semanas | Foco | Partes |", "|---|---|---|",
       "| 1–6 | Lectura, escritura y lengua | 01–04 |",
       "| 7–12 | Lectura crítica, oficio y narrativa | 05–07 |",
       "| 13–18 | Géneros, poesía, humor, periodismo, ensayo | 08–12 |",
       "| 19–24 | Corrección, edición y construcción del libro | 19–20 |",
       "| 25–30 | Industria, autor, premios, plataformas, software y producción | 21–26 |",
       "| 31–36 | Digital, metadatos, derechos, empresa y marketing | 27, 28, 37, 38, 41 |",
       "| 37–40 | Proyecto final y portafolio | 50–51 |", "",
       "> Itinerario orientativo: las partes no listadas se cursan según la ruta o el rol elegido.", ""]
(ROOT / "docs/syllabus.md").write_text("\n".join(sy), encoding="utf-8")

# --- roles/README.md
pname = {p["n"]: p for p in parts}
FAM_EMOJI = {"creacion": "✍️", "edicion": "📝", "gestion": "🏢", "produccion": "🎨", "conocimiento": "🗃️", "escena": "🎭", "comunidad": "📣", "legal": "⚖️"}
nroles = sum(len(r[2]) for r in ROLES)
ro = ["# 👥 Catálogo de roles profesionales\n",
      f"**{nroles} roles en {len(ROLES)} familias** del ecosistema del libro, la escritura y la adaptación a escena, pantalla y audio. Cada ficha explica qué es el rol (y qué no), su día a día, qué decide, entregables, competencias, ruta de formación **dentro de este programa**, progresión y errores frecuentes.\n",
      "> Las fichas **no prometen empleo ni ingresos** y no incluyen cifras salariales: las condiciones varían por país, empleador y modalidad. Ver [ética e integridad](../ETICA_E_INTEGRIDAD.md).\n",
      "## 🧭 Cómo elegir\n",
      "1. Busca tu **familia** en las tablas de abajo.",
      "2. Lee la ficha del rol y su sección *Cómo se diferencia de los roles vecinos*.",
      "3. Sigue su *Ruta de formación*: enlaza a las partes y clases del programa.",
      "4. Cierra con el [examen por familia](../docs/examen-final-por-rol.md) y el [portafolio](../templates/README.md).\n",
      "## 🔄 Del manuscrito al lector: quién interviene\n",
      "```mermaid",
      "flowchart LR",
      "    A[\"✍️ Autor/a<br/>guionista · poeta\"] --> B[\"📝 Edición<br/>desarrollo · línea · corrección\"]",
      "    B --> C[\"🎨 Diseño y producción<br/>maqueta · cubierta · EPUB\"]",
      "    C --> D[\"🗃️ Metadatos y catálogo<br/>ONIX · bibliotecas\"]",
      "    D --> E[\"📣 Marketing y ventas<br/>prensa · libreros · comunidad\"]",
      "    E --> F[\"📖 Lector/a\"]",
      "    G[\"🏢 Dirección y gestión<br/>gerencia · derechos · proyectos\"] -.coordina.-> B",
      "    G -.coordina.-> C",
      "    G -.coordina.-> E",
      "    H[\"🎭 Escena, audio y pantalla<br/>dirección · actuación · producción\"] <-.adaptaciones y derechos.-> A",
      "```\n"]
for fam, fname, rs in ROLES:
    ro.append(f"## {FAM_EMOJI.get(fam,'•')} {fname} ({len(rs)})\n")
    ro.append("| Rol | Partes principales | Ficha |")
    ro.append("|---|---|---|")
    for slg, name, ps in rs:
        pl = " · ".join(f"[{int(x):02d}](../partes/{pname[int(x)]['file']})" for x in ps.split(","))
        ro.append(f"| **{name}** | {pl} | [Ver ficha](./{slg}.md) |")
    ro.append("")
ro += ["## ⚠️ Roles que se confunden\n",
 "| Si ves… | Distingue… | Fichas |",
 "|---|---|---|",
 "| **Editor/a** | Hay al menos cinco: de *adquisiciones* (decide qué se publica), de *desarrollo* (estructura), de *línea* (frase y estilo), de *colección* (catálogo) y *general/gerente* (negocio). No son intercambiables | [Adquisiciones](./editor-adquisiciones.md) · [Desarrollo](./editor-desarrollo.md) · [Línea](./editor-linea-correccion-estilo.md) · [Colección](./editor-coleccion.md) · [Gerente](./gerente-editorial.md) |",
 "| **Corrector/a** | De estilo (lengua y coherencia) vs. ortotipográfico y de pruebas (último control antes de imprimir) | [Línea](./editor-linea-correccion-estilo.md) · [Ortotipográfico](./corrector-ortotipografico.md) |",
 "| **Gerente editorial, publisher y editor/a general** | Gerente: opera y responde por la gestión; publisher: define estrategia y negocio de la casa o línea; en editoriales pequeñas una persona hace ambos | [Gerente](./gerente-editorial.md) · [Publisher](./publisher-microeditor.md) |",
 "| **Productor/a** | En libros: de producción gráfica/editorial. En cine, teatro y audio: productor/a audiovisual o escénico (financia, organiza, contrata). En transmedia: coordina medios | [Prod. editorial](./gerente-produccion-editorial.md) · [Audiovisual/escénico](./productor-audiovisual-escenico.md) · [Transmedia](./productor-transmedia.md) · [Audio](./director-produccion-audio.md) |",
 "| **Director/a** | De teatro/cine (visión de la obra y actores), de audiolibro (dirige la narración), vs. director/a editorial (gestión de la casa) | [Teatro y cine](./director-teatro-cine.md) · [Audio](./director-produccion-audio.md) · [Editorial](./gerente-editorial.md) |",
 "| **Actor/actriz vs. narrador/a** | El actor trabaja personaje y escena; el narrador de audiolibros sostiene la voz de toda la obra | [Actor/actriz](./actor-actriz.md) · [Narrador/a](./narrador-audiolibros.md) |",
 "| **Escritor/a, guionista y ghostwriter** | Autoría propia, escritura para otro medio con trabajo colectivo y escritura firmada por otra persona | [Escritor/a](./escritor-ficcion.md) · [Guionista](./guionista-cine-tv.md) · [Ghostwriter](./escritor-fantasma.md) |",
 "| **Metadatos, bibliotecario/a e indexador/a** | Metadatos comerciales (venta), catalogación (biblioteca) e indización (índices analíticos) | [Metadatos](./especialista-metadatos-onix.md) · [Catalogador](./bibliotecario-catalogador.md) · [Indexador](./indexador-documentalista.md) |",
 "",
 "## 🏠 Sombreros: una misma persona, varios roles\n",
 "| Tamaño de la organización | Quién suele cubrir qué |",
 "|---|---|",
 "| **Autor/a independiente o microeditorial** | Una persona (o dos) asume edición, producción, metadatos, ventas y marketing; contrata por proyecto corrección, diseño e ilustración |",
 "| **Editorial mediana** | Equipos pequeños: edición (desarrollo y línea), producción, comercial y derechos; freelance para corrección, traducción y diseño |",
 "| **Gran grupo editorial** | Roles especializados y separados; gerencias por área; procesos formales de comité y control |",
 "| **Productora audiovisual o teatral** | Dirección, producción y guion como funciones separadas; los libros se licencian mediante derechos de adaptación |",
 "",
 "## 📝 Cómo se mantienen estas fichas\n",
 "El catálogo vive en [`data/roles.json`](../data/roles.json). Para proponer un rol nuevo, abre un issue con la plantilla de propuesta. Cada ficha se revisa cuando cambia el currículo.\n",
 "[🏠 Programa](../README.md) · [🗂️ Partes](../partes/README.md) · [📅 Syllabus](../docs/syllabus.md)", ""]
(ROOT / "roles").mkdir(exist_ok=True)
(ROOT / "roles/README.md").write_text("\n".join(ro), encoding="utf-8")

# --- rutas: sección "Partes del programa que recorre" generada
PATHS = json.loads((ROOT / "data/paths.json").read_text(encoding="utf-8"))
for name, ps in PATHS.items():
    f = ROOT / "paths" / f"{name}.md"
    txt = f.read_text(encoding="utf-8")
    block = ("<!-- partes:inicio -->\n## Partes del programa que recorre\n"
             + "\n".join(f"- [Parte {x:02d} · {pname[x]['title']}](../partes/{pname[x]['file']}) · clases {rango(pname[x])}" for x in ps)
             + "\n<!-- partes:fin -->")
    if "<!-- partes:inicio -->" in txt:
        txt = re.sub(r"<!-- partes:inicio -->.*?<!-- partes:fin -->", lambda m: block, txt, flags=re.S)
    else:
        txt = re.sub(r"\n## (Partes del programa que recorre|Recorrido recomendado)\n(?:- .*\n?)+", "\n", txt).rstrip("\n") + "\n\n" + block + "\n"
    f.write_text(txt, encoding="utf-8")

# --- paths/README.md y sección de rutas del README: agrupadas por objetivo
GRUPOS = [
    ("📖 Leer y entender la lengua", [
        ("01-lector-critico", "juzgar un libro con argumentos y recomendar lecturas"),
        ("28-historia-lenguaje", "entender de dónde vienen la lengua, la escritura y el libro")]),
    ("✍️ Escribir", [
        ("02-escritor-ficcion", "escribir novela, cuento o relato"),
        ("03-escritor-no-ficcion", "escribir ensayo o libros de no ficción"),
        ("27-poesia-antipoesia", "escribir y leer poesía"),
        ("26-humor-comedia", "escribir humor, sátira o parodia"),
        ("23-periodismo", "informar y verificar hechos"),
        ("24-articulos", "publicar artículos, columnas o críticas"),
        ("29-oratoria-entrevista", "hablar en público, entrevistar y escribir para el oído")]),
    ("🚀 Publicar y difundir tu obra", [
        ("30-escritor-certamenes", "presentarte a premios, concursos y becas"),
        ("06-autor-independiente", "autopublicar tu libro"),
        ("25-marketing-libro", "dar a conocer un libro y llegar a sus lectores"),
        ("12-derechos-propiedad-intelectual", "proteger tu obra y negociar contratos")]),
    ("🏢 Trabajar en la edición de libros", [
        ("05-edicion-editorial", "editar libros dentro o fuera de una editorial"),
        ("04-correccion", "corregir estilo y ortotipografía"),
        ("13-traduccion-literaria", "traducir literatura"),
        ("22-localizacion", "llevar un libro a otros idiomas y países"),
        ("08-diseno-maquetacion", "diseñar y maquetar libros"),
        ("09-produccion-editorial", "coordinar la producción de un libro"),
        ("18-produccion-fisica", "imprimir libros: papel, preprensa y tiradas"),
        ("07-gerencia-editorial", "dirigir una editorial o un sello"),
        ("10-ia-editorial", "usar inteligencia artificial de forma verificable y ética")]),
    ("🔬 Publicaciones digitales, académicas y bibliotecas", [
        ("17-digital-publishing", "construir libros electrónicos de calidad"),
        ("21-accesibilidad", "hacer libros que cualquier persona pueda leer"),
        ("16-metadatos", "lograr que un libro se encuentre en catálogos y tiendas"),
        ("15-bibliotecologia", "catalogar y preservar colecciones"),
        ("19-seriadas", "fundar o producir revistas y boletines"),
        ("14-publicacion-cientifica", "publicar y comunicar investigación"),
        ("20-editorial-cientifica", "dirigir una revista o editorial científica")]),
    ("🎬 Audio, escena y pantalla", [
        ("11-audiolibro-podcast", "producir audiolibros, podcast o ficción sonora"),
        ("ADAPTACION-AUDIOVISUAL-ESCENICA-TRANSMEDIA", "adaptar un libro a cine, serie, teatro, cómic o videojuego")]),
]
_en_grupos = [n for _, g in GRUPOS for n, _ in g]
assert sorted(_en_grupos) == sorted(PATHS), "GRUPOS y data/paths.json no coinciden"


def tablas_rutas(prefijo, nivel):
    out = []
    for grupo, rutas in GRUPOS:
        out += [f"{nivel} {grupo}", "", "| Elígela si quieres… | Ruta | Partes | Horas aprox. |", "|---|---|--:|--:|"]
        for name, meta in rutas:
            h1 = (ROOT / "paths" / f"{name}.md").read_text(encoding="utf-8").splitlines()[0].lstrip("# ").replace("Ruta — ", "").strip()
            horas = int(sum(pname[x]["count"] for x in PATHS[name]) * HPC)
            out.append(f"| {meta[0].upper()}{meta[1:]} | [{h1}]({prefijo}{name}.md) | {len(PATHS[name])} | {horas} |")
        out.append("")
    return out


COMO_ELEGIR = [
    "Una **ruta** es un itinerario: dice qué partes del programa estudiar, y en qué orden, para lograr un objetivo.",
    "",
    "1. Busca en la primera columna lo que quieres hacer.",
    "2. Abre la ruta: tiene etapas, proyectos y la forma de saber que terminaste.",
    "3. Si todavía no dominas lectura y escritura básicas, empieza por las [partes 01 a 06]({partes}).",
    "",
    "Las horas suman todas las clases de las partes de cada ruta (2 h por clase); puedes avanzar a tu ritmo.",
    "",
]
pr = ["# 🧭 Rutas por especialización", ""] + [x.replace("{partes}", "../partes/README.md") for x in COMO_ELEGIR]
pr += tablas_rutas("./", "##")
pr += ["Para elegir según un puesto de trabajo concreto, consulta el [catálogo de roles](../roles/README.md).", "",
       "[🏠 Programa](../README.md)", ""]
(ROOT / "paths/README.md").write_text("\n".join(pr), encoding="utf-8")

readme = ROOT / "README.md"
seccion = [x.replace("{partes}", "partes/README.md") for x in COMO_ELEGIR] + tablas_rutas("paths/", "###")
seccion += ["[Ver las partes que recorre cada ruta →](paths/README.md)"]
txt = readme.read_text(encoding="utf-8")
txt, n = re.subn(r"(<!-- rutas:inicio -->\n).*?(<!-- rutas:fin -->)", lambda m: m[1] + "\n".join(seccion) + "\n" + m[2], txt, flags=re.S)
assert n == 1, "faltan las marcas de rutas en README.md"
readme.write_text(txt, encoding="utf-8")

print(f"{len(parts)} partes, {total} clases, tamaños {min(sizes)}–{max(sizes)} ({len(set(sizes))} distintos)")
