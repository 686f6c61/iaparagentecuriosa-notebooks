#!/usr/bin/env python3
"""Genera docs/CAPITULOS-Y-CUADERNOS.md: qué cuaderno practica cada capítulo del libro, y al revés.

Uso:
  python scripts/generar_tabla.py           reescribe la tabla
  python scripts/generar_tabla.py --check   sale con error si la tabla no coincide con los cuadernos

La edición 1.1 obtiene los capítulos de scripts/libro.json; las series autónomas se descubren por sus
portadas y manifiestos, con ajustes editoriales explícitos cuando difiere el título web. Usa el mismo
inventario que el README. Solo necesita la biblioteca estándar.
"""
import sys
from pathlib import Path
from urllib.parse import quote

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts"))
import generar_readme  # noqa: E402

TABLA = RAIZ / "docs" / "CAPITULOS-Y-CUADERNOS.md"
INI = "<!-- Generado por scripts/generar_tabla.py; no editar a mano -->"
WEB = "https://iaparagentecuriosa.com"


def correspondencia():
    """Inventario completo, con la relación real capítulo-cuaderno."""
    cuadernos, biblioteca = generar_readme.inventario()
    por_capitulo = {}
    for d in cuadernos:
        if d["facsimil"]:
            for n in generar_readme.capitulos_citados(d["capitulos"]):
                por_capitulo.setdefault((d["facsimil"], n), []).append(d)
    return por_capitulo, cuadernos, biblioteca


def _cuadernos(ds):
    return "<br>".join(f"[{d['titulo'].replace('|', '&#124;')}](../{quote(d['ruta'], safe='/')})"
                       for d in ds) or "—"


def tabla():
    por_capitulo, cuadernos, biblioteca = correspondencia()
    vinculados, autonomos, total, cubiertos = generar_readme.resumen(cuadernos, biblioteca)
    out = [INI, "",
           "# Capítulos del libro y cuadernos", "",
           f"El libro contiene {len(biblioteca)} fascículos y {total} capítulos; este repositorio los acompaña "
           f"con {vinculados} cuadernos vinculados ({autonomos} kits autónomos) y el "
           "[cuaderno cero](../00-antes-de-empezar.ipynb), que no corresponde a ningún capítulo.", "",
           f"Hay {cubiertos} capítulos con al menos un cuaderno y {total-cubiertos} sin uno específico. "
           "La ausencia de un cuaderno no implica ausencia de actividad o ZIP en el libro. Un cuaderno "
           "de la edición 1.1 puede practicar varios capítulos; en las series autónomas hay uno por capítulo. "
           "Los nombres del libro y del cuaderno pueden diferir: se conservan ambos sin cambiar el archivo.", "",
           "| Fascículo | Capítulos | Con cuaderno | Cuadernos |", "|---|---:|---:|---:|"]
    for f, v in biblioteca.items():
        numero = f[-2:]
        web = f"{WEB}/fasciculo-{numero}/"
        con = sum((f, n) in por_capitulo for n in range(1, len(v["capitulos"])+1))
        cuenta = sum(d["facsimil"] == f for d in cuadernos)
        out.append(f"| [{f} · {v['nombre']}]({web}) | {len(v['capitulos'])} | {con} | {cuenta} |")
    for f, v in biblioteca.items():
        numero = f[-2:]
        out += ["", f"## {f} · {v['nombre']}", "", "| Capítulo | Título del capítulo | Cuadernos |", "|---:|---|---|"]
        for n, titulo in enumerate(v["capitulos"], start=1):
            web = f"{WEB}/fasciculo-{numero}/#capitulo-{n:02d}"
            out.append(f"| {n} | [{titulo.replace('|', '&#124;')}]({web}) | {_cuadernos(por_capitulo.get((f, n), []))} |")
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
