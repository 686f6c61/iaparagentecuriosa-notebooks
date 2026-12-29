#!/usr/bin/env python3
"""Genera docs/CAPITULOS-Y-CUADERNOS.md: qué cuaderno practica cada capítulo del libro, y al revés.

Uso:
  python scripts/generar_tabla.py           reescribe la tabla
  python scripts/generar_tabla.py --check   sale con error si la tabla no coincide con los cuadernos

Los capítulos de cada facsímil están en scripts/libro.json, copiado del índice de la web. Qué capítulos cita
cada cuaderno se lee en su portada, igual que hace el índice del README. Solo necesita la biblioteca estándar.
"""
import sys
import json
from pathlib import Path
from urllib.parse import quote

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts"))
import generar_readme  # noqa: E402

TABLA = RAIZ / "docs" / "CAPITULOS-Y-CUADERNOS.md"
INI = "<!-- Generado por scripts/generar_tabla.py; no editar a mano -->"
WEB = "https://iaparagentecuriosa.com"


def correspondencia():
    """({(facsímil, capítulo): [cuadernos]}, número de capítulos del libro)."""
    por_capitulo = {}
    for d in sorted((generar_readme.leer(p) for p in generar_readme.rutas()),
                    key=lambda d: (d["facsimil"] or "", d["ruta"])):
        if d["facsimil"]:
            for n in generar_readme.capitulos_citados(d["capitulos"]):
                por_capitulo.setdefault((d["facsimil"], n), []).append(d)
    return por_capitulo, sum(len(v["capitulos"]) for v in generar_readme.LIBRO.values())


def _cuadernos(ds):
    return "<br>".join(f"[{d['titulo']}](../{quote(d['ruta'], safe='/')})" for d in ds) or "—"


def tabla():
    por_capitulo, total = correspondencia()
    cubiertos = len(por_capitulo)
    out = [INI, "",
           "# Capítulos del libro y cuadernos", "",
           f"La edición 1.1 abarca doce facsímiles y {total} capítulos. Cada cuaderno de este repositorio se apoya en "
           "uno o varios, que su portada cita. Aquí está la vista inversa: para cada capítulo, qué cuaderno lo "
           f"practica. Sirve para elegir cuaderno por capítulo y para ver cuáles no tienen ninguno todavía "
           f"({total - cubiertos} de {total}). El cuaderno cero, [Antes de empezar]"
           f"(../00-antes-de-empezar.ipynb), no va con ningún capítulo: enseña a usar el resto.", "",
           "| Facsímil | Capítulos | Con cuaderno | Cuadernos |", "|---|---|---|---|"]
    para_facsimil = {}
    for (f, _), ds in por_capitulo.items():
        for d in ds:
            para_facsimil.setdefault(f, []).append(d["ruta"])
    for f, v in generar_readme.LIBRO.items():
        numero = f[-2:]
        web = f"{WEB}/fasciculo-{numero}/"
        con = sum(1 for n in range(1, len(v["capitulos"]) + 1) if (f, n) in por_capitulo)
        out.append(f"| [{f} · {v['nombre']}]({web}) | {len(v['capitulos'])} | {con} | "
                   f"{len(set(para_facsimil.get(f, [])))} |")
    for f, v in generar_readme.LIBRO.items():
        numero = f[-2:]
        out += ["", f"## {f} · {v['nombre']}", "", "| Capítulo | Título | Cuadernos |", "|---|---|---|"]
        for n, titulo in enumerate(v["capitulos"], start=1):
            web = f"{WEB}/fasciculo-{numero}/#capitulo-{n:02d}"
            out.append(f"| {n} | [{titulo}]({web}) | {_cuadernos(por_capitulo.get((f, n), []))} |")
    for numero, titulo, cantidad in [(13, "Entrenamiento y adaptación", "ocho"), (14, "Series temporales y predicción", "doce"), (15, "IA generativa más allá del texto", "diecinueve"), (16, "Aprendizaje sobre grafos y redes neuronales de grafos (GNN)", "veinte")]:
        notebooks = sorted((RAIZ / f"Facsímil {numero}").glob("*.ipynb"))
        if not notebooks:
            continue
        out += ["", f"## Facsímil {numero} · {titulo}", "",
                f"Los {cantidad} capítulos de esta extensión tienen un cuaderno autónomo, cada uno con un kit verificable.", "",
                "| Capítulo | Título | Cuaderno |", "|---|---|---|"]
        for p in notebooks:
            n = int(p.name[:2])
            fuente = json.loads(p.read_text(encoding="utf-8"))["cells"][0]["source"]
            titulo_c = "".join(fuente).splitlines()[0].lstrip("# ")
            out.append(f"| {n} | [{titulo_c}]({WEB}/fasciculo-{numero}/#capitulo-{n:02d}) | "
                       f"[Cuaderno](../{quote(p.relative_to(RAIZ).as_posix(), safe='/')}) |")
    return "\n".join(out) + "\n"


def problemas():
    """Lo que no cuadra entre la tabla, los cuadernos y el índice del libro."""
    try:
        actual = TABLA.read_text(encoding="utf-8")
        nuevo = tabla()
        if actual != nuevo:
            return ["no coincide con los cuadernos (ejecuta  python scripts/generar_tabla.py)"]
    except (ValueError, OSError) as e:
        return [f"no se ha podido generar: {e}"]
    return []


def main():
    if "--check" in sys.argv:
        mal = problemas()
        print("Tabla al día." if not mal else "\n".join("Tabla: " + m for m in mal))
        raise SystemExit(1 if mal else 0)
    (RAIZ / "docs").mkdir(exist_ok=True)
    TABLA.write_text(tabla(), encoding="utf-8")
    print("Tabla de capítulos y cuadernos regenerada.")


if __name__ == "__main__":
    main()
