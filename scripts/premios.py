#!/usr/bin/env python3
"""Catálogo de premios, certámenes y oportunidades.

Fuente: data/premios/*.json. build_curriculum.py llama a generar(), que valida y escribe
data/premios-literarios.json, data/premios-literarios.csv y
atlas/PREMIOS-LITERARIOS-Y-CERTAMENES.md. La salida no depende de la fecha del día.

Consultas (no envían nada ni postulan):
    python3 scripts/premios.py --pais Chile --genero poesía
    python3 scripts/premios.py --abiertas --hoy 2027-01-15     # con cierre posterior a esa fecha
    python3 scripts/premios.py --vencidas                      # «abiertas» cuyo cierre ya pasó
    python3 scripts/premios.py --online --edad 17 --nacionalidad chilena
    python3 scripts/premios.py --ics cierres.ics               # exporta los cierres a un calendario
    python3 scripts/premios.py --enlaces                       # comprueba las URL (usa la red)
"""
import argparse
import csv
import datetime as dt
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FUENTE = ROOT / "data" / "premios"
ESTADOS = ["convocatoria abierta", "convocatoria futura confirmada", "convocatoria cerrada",
           "activo sin convocatoria publicada", "suspendido", "discontinuado", "histórico", "no verificado"]
NIVELES = ["bases oficiales", "página oficial", "fuente secundaria", "no verificado"]
REGIONES = ["España", "Chile", "Cono Sur", "México y Centroamérica", "Andina", "Caribe", "Guinea Ecuatorial",
            "Estados Unidos", "Europa", "Internacional"]
OBLIGATORIOS = ["id", "nombre", "entidad", "pais", "region", "generos", "alcance", "modalidad", "estado", "nivel",
                "actualizado", "ediciones"]
FECHA = re.compile(r"\d{4}-\d{2}(-\d{2})?$")  # el día puede desconocerse


def cargar():
    out = []
    for f in sorted(FUENTE.glob("*.json")):
        out += json.loads(f.read_text(encoding="utf-8"))
    return sorted(out, key=lambda p: p["id"])


def validar(ps):
    errs, ids, nombres = [], set(), {}
    for p in ps:
        i = p.get("id", "?")
        errs += [f"{i}: falta «{k}»" for k in OBLIGATORIOS if p.get(k) in (None, "")]
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", i):
            errs.append(f"{i}: id no válido")
        if i in ids:
            errs.append(f"{i}: id repetido")
        ids.add(i)
        n = (p.get("nombre", "").lower(), p.get("pais"))
        if n in nombres:
            errs.append(f"{i}: duplica el nombre de {nombres[n]}")
        nombres[n] = i
        for campo, validos in (("estado", ESTADOS), ("nivel", NIVELES), ("region", REGIONES)):
            if p.get(campo) not in validos:
                errs.append(f"{i}: {campo} no válido: {p.get(campo)!r}")
        for e in p.get("ediciones") or []:
            for k in ("apertura", "cierre"):  # «fallo» admite texto
                if e.get(k) and not FECHA.match(str(e[k])):
                    errs.append(f"{i}: fecha «{k}» no es AAAA-MM-DD ni AAAA-MM: {e[k]}")
            if e.get("dotacion") is not None and not e.get("moneda"):
                errs.append(f"{i}: dotación sin moneda")
        if p.get("nivel") in ("bases oficiales", "página oficial") and not (p.get("fuente_verificacion") or "").startswith("http"):
            errs.append(f"{i}: nivel {p['nivel']} sin fuente de verificación")
        if p.get("estado") == "convocatoria abierta" and not ultima(p).get("cierre"):
            errs.append(f"{i}: convocatoria abierta sin fecha de cierre")
    return errs


def ultima(p):
    es = p.get("ediciones") or []
    return es[-1] if es else {}


def texto(v):
    if v is None or v == [] or v == "":
        return ""
    if isinstance(v, list):
        return "; ".join(texto(x) for x in v)
    if isinstance(v, bool):
        return "sí" if v else "no"
    if isinstance(v, dict):
        return " ".join(str(x) for x in v.values() if x is not None)
    return str(v)


def celda(v):
    return (texto(v) or "—").replace("|", "\\|").replace("<", "&lt;").replace("\n", " ")


def escribir_csv(ps):
    cab = [k for k in dict.fromkeys(k for p in ps for k in p) if k != "ediciones"]
    ed = list(dict.fromkeys(k for p in ps for e in p.get("ediciones") or [] for k in e))
    with open(ROOT / "data/premios-literarios.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(cab + [f"ultima_{k}" for k in ed])
        for p in ps:
            u = ultima(p)
            w.writerow([texto(p.get(k)) for k in cab] + [texto(u.get(k)) for k in ed])


def ficha(p):
    u = ultima(p)
    dot = f"{u['dotacion']:,.0f}".replace(",", " ") + f" {u['moneda']}" if isinstance(u.get("dotacion"), (int, float)) else None
    web = p.get("web_oficial") or p.get("fuente_verificacion")
    nombre = f"[{celda(p['nombre'])}]({web.replace(')', '%29').replace(' ', '%20')})" if web and web.startswith("http") else celda(p["nombre"])
    return [nombre, celda(p["generos"]), celda(p["modalidad"]), celda(p.get("alcance")), celda(dot or p.get("reconocimiento")),
            celda(p["estado"]), celda(u.get("edicion")), celda(u.get("cierre")), celda(u.get("presentacion")), celda(p["nivel"])]


def atlas(ps):
    cab = ["| Premio u oportunidad | Géneros | Modalidad | Alcance | Recompensa | Estado | Edición vista | Cierre | Presentación | Verificación |",
           "|---|---|---|---|---|---|---|---|---|---|"]
    consultado = max(p["actualizado"] for p in ps)
    regiones = [r for r in REGIONES if any(p["region"] == r for p in ps)]
    o = ["# 🏆 Atlas de premios literarios y certámenes", "",
         "[🏠 README principal](../README.md) · [👤 Autores](AUTORES.md) · [📚 Obras](OBRAS.md) · [🌐 Tradiciones y movimientos](TRADICIONES-TEXTOS-MOVIMIENTOS.md)", "",
         f"**{len(ps)} premios, concursos, becas y fondos** de {len({p['pais'] for p in ps})} países o ámbitos. Última actualización: {consultado}.", "",
         "> ⚠️ **No es una lista de convocatorias vigentes.** Cada fila refleja lo visto en la fecha de consulta. Las bases cambian en cada "
         "edición: abre la fuente oficial antes de decidir o enviar. Incluir un premio no implica que admita tu nacionalidad ni postulación directa.", "",
         "**Verificación:** *bases oficiales* (se abrieron las bases) · *página oficial* (web de la entidad) · *fuente secundaria* · "
         "*no verificado*. Los requisitos completos de cada edición están en [data/premios-literarios.json](../data/premios-literarios.json) "
         "y [CSV](../data/premios-literarios.csv). Cómo leerlo y comprobarlo: [bloque 23](../partes/" + ARCHIVO_BLOQUE + ").", "",
         "## Por región y país", "", " · ".join(f"[{r}](#{r.lower().replace(' ', '-')})" for r in regiones), ""]
    for r in regiones:
        o += [f"## {r}", ""]
        for pais in sorted({p["pais"] for p in ps if p["region"] == r}):
            o += [f"### {pais}" if pais != r else f"### {pais}: todo el catálogo", ""] + cab
            o += ["| " + " | ".join(ficha(p)) + " |" for p in ps if p["region"] == r and p["pais"] == pais] + [""]

    def indice(titulo, clave, orden=None):
        grupos = {}
        for p in ps:
            for k in clave(p):
                grupos.setdefault(k, []).append(p["nombre"])
        sec = [f"## {titulo}", "", "| Categoría | Cuántos | Cuáles |", "|---|--:|---|"]
        for k in (orden or sorted(grupos)):
            if k in grupos:
                sec.append(f"| {celda(k)} | {len(grupos[k])} | {celda(grupos[k])} |")
        return sec + [""]

    o += indice("Por género", lambda p: p["generos"])
    o += indice("Por modalidad", lambda p: p["modalidad"] if isinstance(p["modalidad"], list) else [p["modalidad"]])
    o += indice("Por alcance territorial", lambda p: [p["alcance"]], ["local", "regional", "nacional", "iberoamericano", "internacional"])
    o += indice("Por quién puede postular", lambda p: [p.get("quien_postula") or "sin dato"])
    o += indice("Por tipo de recompensa", lambda p: [p.get("reconocimiento") or "sin dato"] if not isinstance(p.get("reconocimiento"), list) else p["reconocimiento"])

    def exp(p):
        u = ultima(p)
        if p["modalidad"] == "trayectoria" or "trayectoria" in p["modalidad"]:
            return ["premio a la trayectoria"]
        if u.get("principiantes") is True:
            return ["admite principiantes (según la edición vista)"]
        return ["ver bases"]
    o += indice("Por experiencia del autor", exp)
    o += indice("Por estado de la convocatoria", lambda p: [p["estado"]], ESTADOS)
    o += indice("Admiten presentación en línea (edición vista)",
                lambda p: ["en línea o mixta"] if ultima(p).get("presentacion") in ("online", "mixta") else [])
    o += ["## Cómo se amplía", "", "Añade o corrige entradas en [data/premios/](../data/premios/), conserva las ediciones anteriores "
          "(se añade una nueva al final), registra la fecha de consulta y ejecuta `python3 scripts/build_curriculum.py`."]
    return "\n".join(o) + "\n"


ARCHIVO_BLOQUE = ""


def generar(parts):
    global ARCHIVO_BLOQUE
    ps = cargar()
    if not ps:
        return 0
    errs = validar(ps)
    if errs:
        sys.exit("Catálogo de premios no válido:\n  " + "\n  ".join(errs[:30]))
    ARCHIVO_BLOQUE = next(p["file"] for p in parts if p["title"].startswith("Premios literarios"))
    (ROOT / "data/premios-literarios.json").write_text(json.dumps(ps, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    escribir_csv(ps)
    (ROOT / "atlas/PREMIOS-LITERARIOS-Y-CERTAMENES.md").write_text(atlas(ps), encoding="utf-8")
    return len(ps)


def filtrar(ps, a, hoy):
    for p in ps:
        u = ultima(p)
        cierre = u.get("cierre")
        if a.pais and a.pais.lower() not in p["pais"].lower():
            continue
        if a.genero and a.genero.lower() not in texto(p["generos"]).lower():
            continue
        if a.modalidad and a.modalidad.lower() not in texto(p["modalidad"]).lower():
            continue
        if a.abiertas and not (cierre and cierre >= hoy and p["estado"] in ("convocatoria abierta", "convocatoria futura confirmada")):
            continue
        if a.vencidas and not (p["estado"] == "convocatoria abierta" and cierre and cierre < hoy):
            continue
        if a.online and u.get("presentacion") not in ("online", "mixta"):
            continue
        if a.edad is not None and ((u.get("edad_min") or 0) > a.edad or (u.get("edad_max") or 200) < a.edad):
            continue
        if a.nacionalidad and a.nacionalidad.lower() not in texto(u.get("nacionalidades")).lower() + " " + texto(u.get("residencia")).lower():
            continue
        yield p


def ics(ps):
    lin = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//programa-libro//premios//ES"]
    for p in ps:
        c = ultima(p).get("cierre")
        if c and len(c) == 10:
            lin += ["BEGIN:VEVENT", f"UID:{p['id']}-{c}", f"DTSTAMP:{p['actualizado'].replace('-', '')}T000000Z",
                    f"DTSTART;VALUE=DATE:{c.replace('-', '')}", f"SUMMARY:Cierre: {p['nombre']}",
                    f"DESCRIPTION:Comprueba las bases oficiales. {p.get('web_oficial') or ''}", "END:VEVENT"]
    return "\r\n".join(lin + ["END:VCALENDAR"]) + "\r\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for k in ("pais", "genero", "modalidad", "nacionalidad", "ics", "hoy"):
        ap.add_argument(f"--{k}")
    for k in ("abiertas", "vencidas", "online", "enlaces"):
        ap.add_argument(f"--{k}", action="store_true")
    ap.add_argument("--edad", type=int)
    a = ap.parse_args()
    ps = list(filtrar(cargar(), a, a.hoy or dt.date.today().isoformat()))
    ps.sort(key=lambda p: (ultima(p).get("cierre") or "9999", p["nombre"]))
    if a.ics:
        Path(a.ics).write_text(ics(ps), encoding="utf-8", newline="")
    elif a.enlaces:
        from urllib.request import Request, urlopen
        for p in ps:
            url = p.get("web_oficial")
            if not url:
                continue
            try:
                urlopen(Request(url, headers={"User-Agent": "verificador-de-enlaces"}), timeout=20).close()
            except Exception as e:  # noqa: BLE001 - se informa cualquier fallo de red
                print(f"FALLA {p['id']}: {url} ({e})")
    else:
        for p in ps:
            print(f"{ultima(p).get('cierre') or '—':10}  {p['estado']:34}  {p['nombre']} ({p['pais']})")
        print(f"{len(ps)} resultados. Comprueba siempre las bases oficiales.")


if __name__ == "__main__":
    main()
