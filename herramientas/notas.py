#!/usr/bin/env python3
"""Notas enlazadas de la casa (MIT, Lucas Mateo Tabares Franco).

Ideas cosechadas de zk (solo ideas, cero codigo GPL): ID unico y enlaces
[[id]], plantillas por tipo, busqueda por etiquetas, enlaces rotos y
huerfanas, indice generado automatico, backlinks y alias.
Uso: notas.py indice|revisar|buscar <etiqueta>|nueva <tipo> <titulo> [dir]
"""
import re, sys, unicodedata
from pathlib import Path
from datetime import date

FM = re.compile(r"^---\n(.*?)\n---\n", re.S)
LINK = re.compile(r"\[\[([A-Za-z0-9][A-Za-z0-9_-]*)(?:\|[^\]]*)?\]\]")

def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-") or "nota"

def parse(path):
    text = Path(path).read_text(encoding="utf-8", errors="replace")
    meta = {}
    m = FM.match(text)
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1); meta[k.strip()] = v.strip()
    tags = [t.strip().lstrip("#") for t in re.split(r"[,\s]+", meta.get("etiquetas", "")) if t.strip()]
    title = meta.get("titulo") or next((l[2:].strip() for l in text.splitlines() if l.startswith("# ")), Path(path).stem)
    return {"id": meta.get("id", Path(path).stem), "titulo": title,
            "tipo": meta.get("tipo", "nota"), "etiquetas": tags,
            "alias": [a.strip() for a in meta.get("alias", "").split(",") if a.strip()],
            "enlaces": LINK.findall(text), "ruta": str(path)}

def collect(root):
    return [parse(p) for p in sorted(Path(root).rglob("*.md")) if "INDICE" not in p.name]

def audit(notes):
    ids = {n["id"] for n in notes} | {a for n in notes for a in n["alias"]}
    broken = [(n["id"], l) for n in notes for l in n["enlaces"] if l not in ids]
    linked = {l for n in notes for l in n["enlaces"]}
    orphans = [n["id"] for n in notes if n["id"] not in linked and not n["enlaces"]]
    dup = sorted({n["id"] for n in notes if [x["id"] for x in notes].count(n["id"]) > 1})
    backlinks = {i: [n["id"] for n in notes if i in n["enlaces"]] for i in ids}
    return {"rotos": broken, "huerfanas": orphans, "duplicados": dup, "backlinks": backlinks}

def index_md(notes):
    a = audit(notes)
    lines = ["# Indice generado automaticamente", "",
             "Generado por `notas.py indice`. No editar a mano.", "",
             "| ID | Titulo | Tipo | Etiquetas | Enlaza a | Enlazada desde |",
             "|---|---|---|---|---|---|"]
    for n in sorted(notes, key=lambda x: x["id"]):
        lines.append(f"| {n['id']} | {n['titulo']} | {n['tipo']} | {', '.join(n['etiquetas'])} | "
                     f"{', '.join(n['enlaces'])} | {', '.join(a['backlinks'].get(n['id'], []))} |")
    lines += ["", f"Notas: {len(notes)}. Enlaces rotos: {len(a['rotos'])}. "
              f"Huerfanas: {len(a['huerfanas'])}. IDs duplicados: {len(a['duplicados'])}."]
    return "\n".join(lines) + "\n"

TEMPLATES = {
 "episodio": "## Concepto\n\n## Analogia de finca\n\n## Ejemplo concreto\n\n## Cierre\n",
 "mision": "## Objetivo\n\n## Evidencia\n\n## Verificacion\n\n## Cierre\n",
 "decision": "## Opciones\n\n## Criterio\n\n## Decision y porque\n\n## Opcion perdedora\n",
 "friccion": "## Que paso\n\n## Reproduccion minima\n\n## Parche o salida\n",
 "leccion": "## Leccion\n\n## Cuando aplica\n\n## Cuando no aplica\n",
 "nota": "## Nota\n",
}

def new_note(tipo, titulo, root="."):
    if tipo not in TEMPLATES: raise SystemExit(f"tipo desconocido: {tipo} ({', '.join(TEMPLATES)})")
    nid = f"{date.today():%Y%m%d}-{slug(titulo)}"
    p = Path(root) / f"{nid}.md"
    if p.exists(): raise SystemExit(f"ya existe: {p}")
    p.write_text(f"---\nid: {nid}\ntitulo: {titulo}\ntipo: {tipo}\netiquetas: \nalias: \n---\n\n# {titulo}\n\n{TEMPLATES[tipo]}", encoding="utf-8")
    return p

def main(argv):
    cmd = argv[1] if len(argv) > 1 else "revisar"
    root = argv[-1] if len(argv) > 2 and Path(argv[-1]).is_dir() else "."
    if cmd == "nueva":
        print(new_note(argv[2], argv[3], argv[4] if len(argv) > 4 else ".")); return 0
    notes = collect(root)
    if cmd == "indice":
        out = Path(root) / "INDICE.md"; out.write_text(index_md(notes), encoding="utf-8"); print(out)
    elif cmd == "buscar":
        tag = argv[2].lstrip("#")
        for n in notes:
            if tag in n["etiquetas"]: print(n["id"], n["titulo"])
    elif cmd == "revisar":
        a = audit(notes)
        print(f"notas={len(notes)} rotos={a['rotos']} huerfanas={a['huerfanas']} duplicados={a['duplicados']}")
        return 1 if a["rotos"] or a["duplicados"] else 0
    else:
        raise SystemExit(__doc__)
    return 0

if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
