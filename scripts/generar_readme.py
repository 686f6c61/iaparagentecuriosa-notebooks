#!/usr/bin/env python3
"""Genera el índice del README a partir de los cuadernos.

Uso:
  python scripts/generar_readme.py           reescribe el índice del README (lo que hay entre las marcas)
  python scripts/generar_readme.py --check   sale con error si el README no coincide con los cuadernos

Los cuadernos de la edición 1.1 conservan sus imágenes. Las series autónomas tienen vistas de evidencia y se descubren de sus
manifiestos y jobs de CI: los requisitos se leen del ZIP incorporado, no de una lista manual.

Solo necesita la biblioteca estándar. El resto del README se escribe a mano.
"""
import ast
import base64
import hashlib
import html
import io
import zipfile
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
    # Un manifiesto registrado sin sus cuadernos tampoco debe desaparecer del inventario.
    registrados = {f"Facsímil {int(m.group(1)):02d}" for p in (raiz / "scripts").glob("f*-manifest.json")
                   if (m := re.fullmatch(r"f(\d+)-manifest\.json", p.name))}
    if registrados - set(por_carpeta):
        raise ValueError(f"manifiestos sin cuadernos autónomos: {sorted(registrados-set(por_carpeta))}")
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


def rutas_todas(raiz=RAIZ):
    """Archivos de cuaderno visibles: conserva el inventario completo."""
    return sorted(p for p in raiz.rglob("*.ipynb")
                  if not any(carpeta.startswith(".") or carpeta == "venv" for carpeta in p.relative_to(raiz).parts[:-1]))


def rutas():
    """Cuadernos de edición 1.1; los autónomos tienen contrato y job propio.

    Las carpetas ocultas no cuentan: Jupyter guarda en .ipynb_checkpoints sus
    copias de seguridad, y un entorno virtual puede traer ejemplos.
    """
    candidatas = rutas_todas()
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


def vista_previa(d, previews=None):
    """La imagen de un cuaderno, reducida y enlazada a la entera. Tres entran en cada fila, alineadas por arriba."""
    if d.get("autonomo"):
        if previews is None or d["ruta"] not in previews:
            raise ValueError(f"{d['ruta']}: falta vista de evidencia; ejecuta generar_previsualizaciones.py")
        p = previews[d["ruta"]]
        alt = html.escape(f"{d['titulo']} — {p['caption']} (evidencia del kit)", quote=True)
        return (f'<a href="{quote(p["image"], safe="/")}"><img src="{quote(p["thumbnail"], safe="/")}" '
                f'width="32%" align="top" alt="{alt}"></a>')
    nombre = quote(Path(d["ruta"]).stem)
    titulo = html.escape(d["titulo"].replace("\\*", "*"), quote=True)
    return (f'<a href="docs/img/{nombre}.webp"><img src="docs/img/min/{nombre}.webp" width="32%" align="top" '
            f'alt="{titulo} (vista previa histórica de presentación y figuras)"></a>')


def tira(grupo, previews=None):
    """Las vistas previas de los cuadernos de un facsímil, en una fila debajo de su lista."""
    return ["", " ".join(vista_previa(d, previews) for d in grupo)] if grupo else []


def leer_autonomo(ruta, raiz=RAIZ):
    """Metadatos y requisitos del ZIP real, sin instalar, extraer ni ejecutar código."""
    rel = ruta.relative_to(raiz).as_posix()
    nombre = ruta.parent.name
    n = int(nombre.split()[-1])
    raw = ruta.read_bytes()
    nb = json.loads(raw)
    portada = fuente(nb["cells"][0])
    m = re.search(r"\*\*Facsímil (\d+) · (.+?) — capítulo (\d+)\*\*", portada)
    if not m or int(m.group(1)) != n or int(m.group(3)) != int(ruta.name[:2]):
        raise ValueError(f"{rel}: portada, fascículo y capítulo no coinciden")
    capitulo = int(m.group(3))
    web = f"https://iaparagentecuriosa.com/fasciculo-{n:02d}/#capitulo-{capitulo:02d}"
    if web not in portada:
        raise ValueError(f"{rel}: enlace al capítulo ausente o incorrecto")
    manifest = json.loads((raiz / "scripts" / f"f{n}-manifest.json").read_text())
    datos = manifest[ruta.name]
    if hashlib.sha256(raw).hexdigest() != datos["notebook_sha256"] or len(nb["cells"]) != datos["cells"]:
        raise ValueError(f"{rel}: cuaderno o celdas no coinciden con el manifiesto")
    codigos = [fuente(c) for c in nb["cells"] if c["cell_type"] == "code"]
    arboles = [ast.parse(c) for c in codigos]
    valores = [n.value for n in arboles[0].body if isinstance(n, ast.Assign)
               and isinstance(n.targets[0], ast.Name) and n.targets[0].id == "encoded"]
    if len(valores) != 1:
        raise ValueError(f"{rel}: no hay un único ZIP literal")
    kit = base64.b64decode(ast.literal_eval(valores[0]), validate=True)
    if hashlib.sha256(kit).hexdigest() != datos["kit_sha256"]:
        raise ValueError(f"{rel}: ZIP no coincide con la huella declarada")
    with zipfile.ZipFile(io.BytesIO(kit)) as z:
        if z.namelist().count("requirements.txt") != 1:
            raise ValueError(f"{rel}: requisitos ausentes o ambiguos")
        requisitos = [l.strip() for l in z.read("requirements.txt").decode().splitlines()
                      if l.strip() and not l.lstrip().startswith("#")]
    if any(not re.fullmatch(r"[A-Za-z0-9_.-]+==[^\s]+", r) for r in requisitos):
        raise ValueError(f"{rel}: requisito del kit sin versión exacta")
    parrafos = portada.split("\n\n")
    pregunta = parrafos[2].strip() if len(parrafos) > 2 else ""
    evidencia = [fuente(c).split("\n", 1)[1].strip() for c in nb["cells"]
                 if c["cell_type"] == "markdown" and re.match(
                     r"^## (?:\d+\. )?(?:Leer(?: e interpretar)?|Interpretar) la evidencia", fuente(c), re.I)]
    if not pregunta or len(evidencia) != 1 or not evidencia[0]:
        raise ValueError(f"{rel}: falta pregunta o sección de evidencia")
    llamadas = {tuple(e.value for e in l.elts[:2])
                for a in arboles for l in ast.walk(a)
                if isinstance(l, ast.List) and len(l.elts) >= 2
                and all(isinstance(e, ast.Constant) and isinstance(e.value, str) for e in l.elts[:2])}
    return {"ruta": rel, "titulo": portada.splitlines()[0].lstrip("# ").strip(),
            "facsimil": nombre, "nombre_facsimil": m.group(2), "capitulos": [str(capitulo)],
            "capitulo": capitulo, "celdas": len(nb["cells"]), "tiempo": "",
            "paquetes": requisitos, "autonomo": True, "pregunta": pregunta,
            "evidencia": evidencia[0], "fases": ("make", "validate") in llamadas
            and ("make", "score") in llamadas}


def inventario(raiz=RAIZ, libro=LIBRO, ajustes=None):
    """Un único catálogo: plantilla 1.1 intacta + cualquier serie autónoma cubierta por CI.

    Solo los nombres que difieren del índice web necesitan una excepción editorial.
    F20 y siguientes se descubrirán automáticamente al añadir el conjunto y su CI.
    """
    if ajustes is None:
        p = raiz / "scripts" / "ajustes-titulos-autonomos.json"
        ajustes = json.loads(p.read_text()) if p.is_file() else {}
    candidatas = rutas_todas(raiz)
    autonomos = facsimiles_autonomos(raiz, candidatas, libro)
    desconocidos = set(ajustes) - autonomos
    if desconocidos:
        raise ValueError(f"ajustes de título sin fascículo: {sorted(desconocidos)}")
    cuadernos = []
    for ruta in candidatas:
        familia = ruta.relative_to(raiz).parts[0]
        if familia in autonomos:
            cuadernos.append(leer_autonomo(ruta, raiz))
        else:
            d = leer(ruta)
            d["autonomo"] = False
            cuadernos.append(d)
    bibli = dict(libro)
    for f in sorted(autonomos):
        ds = sorted((d for d in cuadernos if d["facsimil"] == f), key=lambda d: d["capitulo"])
        if [d["capitulo"] for d in ds] != list(range(1, len(ds)+1)):
            raise ValueError(f"{f}: la serie autónoma debe cubrir capítulos consecutivos desde 1")
        nombres = {d["nombre_facsimil"] for d in ds}
        if len(nombres) != 1:
            raise ValueError(f"{f}: títulos de portada inconsistentes")
        ajuste = ajustes.get(f, {})
        nombre = next(iter(nombres))
        if ajuste.get("portada", nombre) != nombre:
            raise ValueError(f"{f}: la portada cambió; revisar ajuste editorial")
        cambios = ajuste.get("capitulos", {})
        if set(cambios) - {str(d["capitulo"]) for d in ds}:
            raise ValueError(f"{f}: ajuste de capítulo inexistente")
        titulos = []
        for d in ds:
            c = cambios.get(str(d["capitulo"]), {})
            if c.get("cuaderno", d["titulo"]) != d["titulo"]:
                raise ValueError(f"{d['ruta']}: título de cuaderno cambió; revisar ajuste editorial")
            titulos.append(c.get("libro", d["titulo"]))
        bibli[f] = {"nombre": ajuste.get("libro", nombre), "capitulos": titulos}
    return sorted(cuadernos, key=lambda d: (d["facsimil"] or "", d["ruta"])), dict(sorted(bibli.items()))


def resumen(cuadernos, biblioteca):
    vinculados = sum(d["facsimil"] is not None for d in cuadernos)
    autonomos = sum(d["autonomo"] for d in cuadernos)
    total = sum(len(v["capitulos"]) for v in biblioteca.values())
    cubiertos = {(d["facsimil"], n) for d in cuadernos if d["facsimil"]
                 for n in capitulos_citados(d["capitulos"])}
    return vinculados, autonomos, total, len(cubiertos)


def indice():
    cuadernos, biblioteca = inventario()
    previews = json.loads((RAIZ / "scripts/previsualizaciones-manifest.json").read_text())

    vinculados, autonomos, total, cubiertos = resumen(cuadernos, biblioteca)
    out = [INI, "",
           f"**{vinculados} cuadernos vinculados a los {len(biblioteca)} fascículos "
           f"más el cuaderno cero: {len(cuadernos)} archivos en total.**",
           f"De {total} capítulos, {cubiertos} tienen al menos un cuaderno y {total-cubiertos} no tienen uno específico; "
           f"{autonomos} cuadernos son kits autónomos. Consulta la "
           "[correspondencia completa de capítulos](docs/CAPITULOS-Y-CUADERNOS.md).", "",
           "El índice incluye celdas, capítulos y dependencias reales; en los kits autónomos las versiones "
           "se leen del ZIP incorporado, no de una lista manual. Las duraciones y capturas históricas "
           "corresponden a la edición 1.1; las tarjetas de los kits autónomos muestran una figura "
           "original o un gráfico derivado de métricas archivadas. Pulsa una imagen para verla a tamaño completo. "
           "Los resultados son evidencia de referencia, no promesas de una nueva ejecución.", "",
           "| Fascículo | Capítulos | Con cuaderno | Cuadernos en este índice |",
           "|---|---:|---:|---:|"]
    for f, v in biblioteca.items():
        ds = [d for d in cuadernos if d["facsimil"] == f]
        con = len({n for d in ds for n in capitulos_citados(d["capitulos"])})
        out.append(f"| [{f} · {v['nombre']}](https://iaparagentecuriosa.com/fasciculo-{f[-2:]}/) | "
                   f"{len(v['capitulos'])} | {con} | [{len(ds)}](#fasciculo-{f[-2:]}) |")
    for f in [None, *biblioteca]:
        ds = [d for d in cuadernos if d["facsimil"] == f]
        if f:
            out += ["", f'<a name="fasciculo-{f[-2:]}"></a>']
        out += ["", "### Antes de empezar" if f is None else f"### {f} · {biblioteca[f]['nombre']}", ""]
        if not ds:
            out.append("Sin cuadernos propios todavía. Consulta los laboratorios del libro.")
            continue
        if not ds[0]["autonomo"] and f and any(d["nombre_facsimil"] != biblioteca[f]["nombre"] for d in ds):
            raise ValueError(f"{f}: el título de la portada no concuerda con el índice")
        out.extend(entrada(d) for d in ds)
        out += tira(ds, previews)
        if ds[0]["autonomo"]:
            out += ["", f"Kit exacto y verificación SHA-256 en cada cuaderno. "
                    f"[Guía de prácticas](docs/GUIA-LABORATORIOS.md#facsimil-{f[-2:]}). "
                    f"Valida y ejecuta la serie con `python scripts/comprobar_f{int(f[-2:])}.py --ejecutar`."]
    return out + ["", FIN]


def problemas():
    """Lo que no cuadra entre el README y los cuadernos."""
    try:
        texto = README.read_text(encoding="utf-8")
        if INI not in texto or FIN not in texto:
            return [f"faltan las marcas «{INI}» y «{FIN}»"]
        if texto[:texto.index(INI)] + "\n".join(indice()) + texto[texto.index(FIN) + len(FIN):] != texto:
            return ["el índice no coincide con los cuadernos (ejecuta  python scripts/generar_readme.py)"]
        # Cada enlace aparece una sola vez; una antigua lista manual fuera de las marcas fallaría.
        cuadernos, _ = inventario()
        for d in cuadernos:
            rel = quote(d["ruta"], safe="/")
            for url in (enlace_colab(d["ruta"]), f"https://raw.githubusercontent.com/{REPO}/main/{rel}"):
                if texto.count(url + ")") != 1:
                    return [f"{d['ruta']}: enlace ausente o duplicado"]
        import generar_previsualizaciones
        generar_previsualizaciones.process(RAIZ)
        faltan = [f"falta {m.relative_to(RAIZ)}, la vista previa de «{rel}» en el índice: se escribe con  "
                  f"python scripts/generar_imagenes.py --solo {rel}" for rel, m in sin_miniatura()]
    except (ValueError, OSError, KeyError, IndexError, TypeError, SyntaxError, zipfile.BadZipFile) as e:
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
