#!/usr/bin/env python3
"""Genera el índice del README a partir de los cuadernos.

Uso:
  python scripts/generar_readme.py           reescribe el índice del README (lo que hay entre las marcas)
  python scripts/generar_readme.py --check   sale con error si el README no coincide con los cuadernos

Debajo de la lista de cada facsímil van las imágenes de sus cuadernos, reducidas y enlazadas a las enteras. Las
escribe scripts/generar_imagenes.py en docs/img y docs/img/min; si falta alguna, este script lo dice.

Solo necesita la biblioteca estándar. El resto del README se escribe a mano.
"""
import html
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

RAIZ = Path(__file__).resolve().parent.parent
README = RAIZ / "README.md"
REPO = "686f6c61/iaparagentecuriosa-notebooks"
INI = "<!-- índice: generado por scripts/generar_readme.py; no editar a mano -->"
FIN = "<!-- /índice -->"
# Los bloques que lleva toda portada, en este orden.
BLOQUES = ["Qué vas a aprender", "Prerrequisitos", "Cómo se usa este cuaderno", "Cuánto cuesta"]
PAQUETES = {"numpy", "matplotlib", "sklearn", "pydantic", "tiktoken", "torch"}  # lo que hay que instalar
PYPI = {"sklearn": "scikit-learn"}  # nombre del import -> nombre del paquete

# El índice del libro, copiado de la web: el nombre de cada facsímil y el título de sus capítulos.
LIBRO = json.loads((RAIZ / "scripts" / "libro.json").read_text(encoding="utf-8"))
FACSIMILES = {f: v["nombre"] for f, v in LIBRO.items()}


def fuente(celda):
    s = celda["source"]
    return "".join(s) if isinstance(s, list) else s


def enlace_colab(rel):
    return f"https://colab.research.google.com/github/{REPO}/blob/main/{quote(rel, safe='/')}"


def facsimiles_autonomos(raiz, rutas, libro):
    """Descubre los fascículos con contrato y job propios; nunca omite uno sin pruebas.

    La primera edición usa el índice estático libro.json. Una edición posterior
    pertenece al recorrido autónomo únicamente si su manifiesto cubre todos los
    cuadernos y el flujo de CI ejecuta su comprobador. Si falta uno, fallamos
    explícitamente en vez de intentar interpretar su portada como edición 1.1.
    """
    por_carpeta = {}
    for ruta in rutas:
        relativa = ruta.relative_to(raiz)
        if len(relativa.parts) <= 1:
            continue
        nombre = relativa.parts[0]
        if re.fullmatch(r"Facsímil \d{2}", nombre) and nombre not in libro:
            por_carpeta.setdefault(nombre, set()).add(Path(*relativa.parts[1:]).as_posix())
    if not por_carpeta:
        return set()
    workflow = raiz / ".github" / "workflows" / "cuadernos.yml"
    texto = workflow.read_text(encoding="utf-8") if workflow.is_file() else ""
    autonomos = set()
    for nombre, esperados in sorted(por_carpeta.items()):
        numero = int(nombre.split()[-1])
        script = raiz / "scripts" / f"comprobar_f{numero}.py"
        manifest = raiz / "scripts" / f"f{numero}-manifest.json"
        if not script.is_file() or not manifest.is_file():
            raise ValueError(f"{nombre}: falta el comprobador o manifiesto autónomo")
        declarado = json.loads(manifest.read_text(encoding="utf-8"))
        if set(declarado) != esperados:
            raise ValueError(f"{nombre}: el manifiesto no cubre exactamente sus cuadernos")
        bloque = re.search(
            rf"(?m)^  facsimil-{numero}:\s*$([\s\S]*?)(?=^  [\w-]+:\s*$|\Z)", texto
        )
        if bloque is None or not re.search(
            rf"\brun:\s*python\s+scripts/comprobar_f{numero}\.py\s+--ejecutar\b", bloque.group(1)
        ):
            raise ValueError(f"{nombre}: falta el job de ejecución autónoma de CI")
        autonomos.add(nombre)
    return autonomos


def rutas():
    """Cuadernos de edición 1.1; los autónomos tienen contrato y job propio.

    Las carpetas ocultas no cuentan: Jupyter guarda en .ipynb_checkpoints sus
    copias de seguridad, y un entorno virtual puede traer ejemplos.
    """
    candidatas = sorted(p for p in RAIZ.rglob("*.ipynb")
                        if not any(carpeta.startswith(".") for carpeta in p.relative_to(RAIZ).parts[:-1]))
    autonomos = facsimiles_autonomos(RAIZ, candidatas, LIBRO)
    return [p for p in candidatas if p.relative_to(RAIZ).parts[0] not in autonomos]


def leer(ruta):
    """Título, facsímil, capítulos, duración, dependencias y tamaño de un cuaderno, leídos de su portada."""
    nb = json.loads(ruta.read_text(encoding="utf-8"))
    portada = fuente(nb["cells"][0])
    d = {"ruta": str(ruta.relative_to(RAIZ)), "titulo": portada.splitlines()[0].lstrip("# ").strip(),
         "celdas": len(nb["cells"])}
    m = re.search(r"\*\*(Facsímil (\d+)|Cuaderno cero) · ([^*]+)\*\*", portada)
    if not m:
        raise ValueError("la portada no trae la línea «**Facsímil N · Nombre**»")
    d["facsimil"] = f"Facsímil {int(m.group(2)):02d}" if m.group(2) else None
    d["nombre_facsimil"] = m.group(3).strip()
    # Los capítulos se leen solo en el párrafo del facsímil: los prerrequisitos también hablan de capítulos.
    parrafo = portada[m.start():].split("\n\n", 1)[0]
    d["capitulos"] = re.findall(r"(?m)cap[íi]tulos?\s+([^(:.\n]+?)\s*(?=\(|\.|$)", parrafo)
    if d["facsimil"]:
        total = len(LIBRO[d["facsimil"]]["capitulos"])
        fuera = [n for n in capitulos_citados(d["capitulos"]) if not 1 <= n <= total]
        if fuera:
            raise ValueError(f"la portada cita el capítulo {fuera[0]} y {d['facsimil']} tiene {total}")
    t = re.search(r"\b[Uu]nos?\s+[\w\- ]+?(?:minutos|segundos|horas)\b", portada)
    d["tiempo"] = t.group(0).replace("Unos ", "").replace("unos ", "") if t else ""
    imports = set()
    for c in nb["cells"]:
        if c["cell_type"] == "code":
            imports.update(re.findall(r"(?m)^\s*(?:import|from)\s+([A-Za-z_]\w*)", fuente(c)))
    d["paquetes"] = sorted(PYPI.get(i, i) for i in imports if i in PAQUETES)
    return d


def capitulos(lista):
    if len(lista) == 1:
        return f"cap. {lista[0]}"
    return "caps. " + ", ".join(lista[:-1]) + " y " + lista[-1]


def capitulos_citados(lista):
    """Los números de capítulo que hay en lo que cita una portada: «4 a 7» → 4, 5, 6, 7."""
    numeros = []
    for cita in lista:
        tramo = re.fullmatch(r"(\d+)\s+a\s+(\d+)", cita)
        if tramo:
            numeros += range(int(tramo.group(1)), int(tramo.group(2)) + 1)
        else:
            numeros += (int(n) for n in re.findall(r"\d+", cita))
    return sorted(set(numeros))


def entrada(d):
    rel = quote(d["ruta"], safe="/")
    partes = [capitulos(d["capitulos"]) if d["capitulos"] else "",
              d["tiempo"] if d["tiempo"] else "", f"{d['celdas']} celdas",
              ", ".join(f"`{p}`" for p in d["paquetes"]) or "solo biblioteca estándar"]
    return (f"- **{d['titulo']}** — " + " · ".join(p for p in partes if p) +
            f" ([abrir en Colab]({enlace_colab(d['ruta'])}) · "
            f"[descargar](https://raw.githubusercontent.com/{REPO}/main/{rel}))")


def miniatura(d):
    """La vista previa de un cuaderno para el índice: su imagen reducida, que escribe scripts/generar_imagenes.py."""
    return RAIZ / "docs" / "img" / "min" / (Path(d["ruta"]).stem + ".webp")


def sin_miniatura():
    """[(cuaderno, ruta de la vista previa que falta)]: el índice enlaza vistas previas que no existen."""
    return [(d["ruta"], miniatura(d)) for d in map(leer, rutas()) if not miniatura(d).is_file()]


def vista_previa(d):
    """La imagen de un cuaderno, reducida y enlazada a la entera. Tres entran en cada fila, alineadas por arriba."""
    nombre = quote(Path(d["ruta"]).stem)
    titulo = html.escape(d["titulo"].replace("\\*", "*"), quote=True)
    return (f'<a href="docs/img/{nombre}.webp"><img src="docs/img/min/{nombre}.webp" width="32%" align="top" '
            f'alt="{titulo} (cómo se ve al abrirlo y las figuras que dibuja)"></a>')


def tira(grupo):
    """Las vistas previas de los cuadernos de un facsímil, en una fila debajo de su lista."""
    return ["", " ".join(vista_previa(d) for d in grupo)] if grupo else []


def indice():
    cuadernos = sorted((leer(p) for p in rutas()), key=lambda d: (d["facsimil"] or "", d["ruta"]))
    out, actual, grupo = [], object(), []
    for d in cuadernos:
        if d["facsimil"] != actual:
            out += tira(grupo)
            actual, grupo = d["facsimil"], []
            if actual is None:
                out += ["", "### Antes de empezar", ""]
            else:
                if actual not in FACSIMILES:
                    raise ValueError(f"«{actual}» no está en la tabla FACSIMILES de este script")
                if d["nombre_facsimil"] != FACSIMILES[actual]:
                    raise ValueError(f"la portada dice «{actual} · {d['nombre_facsimil']}» y el índice del libro "
                                     f"«{actual} · {FACSIMILES[actual]}»")
                out += ["", f"### {actual} · {FACSIMILES[actual]}", ""]
        out.append(entrada(d))
        grupo.append(d)
    out += tira(grupo)
    return [INI, "",
            "Duración aproximada, número de celdas (de texto y de código) y paquetes de cada cuaderno. En Colab "
            "viene todo preinstalado; en tu ordenador, `pip install -r requirements.txt`. Debajo de cada lista van "
            "esos mismos cuadernos y las figuras que dibujan, en el mismo orden: pulsa una imagen para verla entera."
            ] + out + ["", FIN]


def problemas():
    """Lo que no cuadra entre el README y los cuadernos."""
    try:
        texto = README.read_text(encoding="utf-8")
        if INI not in texto or FIN not in texto:
            return [f"faltan las marcas «{INI}» y «{FIN}»"]
        if texto[:texto.index(INI)] + "\n".join(indice()) + texto[texto.index(FIN) + len(FIN):] != texto:
            return ["el índice no coincide con los cuadernos (ejecuta  python scripts/generar_readme.py)"]
        faltan = [f"falta {m.relative_to(RAIZ)}, la vista previa de «{rel}» en el índice: se escribe con  "
                  f"python scripts/generar_imagenes.py --solo {rel}" for rel, m in sin_miniatura()]
    except (ValueError, OSError) as e:
        return [f"no se ha podido generar el índice: {e}"]
    return faltan


def main():
    texto = README.read_text(encoding="utf-8")
    if INI not in texto or FIN not in texto:
        raise SystemExit(f"README.md no tiene las marcas «{INI}» y «{FIN}»")
    if "--check" in sys.argv:
        mal = problemas()
        print("README al día." if not mal else "\n".join("README: " + m for m in mal))
        raise SystemExit(1 if mal else 0)
    README.write_text(texto[:texto.index(INI)] + "\n".join(indice()) + texto[texto.index(FIN) + len(FIN):],
                     encoding="utf-8")
    print("Índice del README regenerado.")
    faltan = sin_miniatura()
    if faltan:
        print(f"Van {len(faltan)} vistas previas de docs/img/min que no existen: las escribe  "
              f"python scripts/generar_imagenes.py")


if __name__ == "__main__":
    main()
