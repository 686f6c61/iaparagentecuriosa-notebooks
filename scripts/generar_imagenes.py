#!/usr/bin/env python3
"""Genera docs/img/: la imagen de cada cuaderno para su sección de la guía (docs/GUIA-DOCENTE.md).

Cada imagen trae el principio del cuaderno tal como se ve en Jupyter al abrirlo (título, insignia de Colab y
presentación) y, debajo, las figuras que dibuja al ejecutarse de arriba abajo, en orden. Deja además una copia
reducida en docs/img/min: es la vista previa que lleva el índice del README, enlazada a la imagen entera.

Uso:
  python scripts/generar_imagenes.py                    todos los cuadernos de la edición 1.1
  python scripts/generar_imagenes.py --solo <cuaderno>…  solo esos (ruta con o sin .ipynb, o nombre de archivo)
  opciones:  --paralelismo N   --timeout SEGUNDOS

Para ejecutar los cuadernos necesita lo mismo que comprobar.py --ejecutar. Además, nbconvert, Pillow y Google
Chrome o Chromium, que es quien dibuja la portada (lo busca en el PATH; o en la variable de entorno CHROME).
Hace falta conexión: la insignia de Colab y MathJax, que compone las fórmulas, se descargan la primera vez.
"""
import argparse
import atexit
import base64
import importlib.util
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import traceback
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts"))
import generar_readme  # noqa: E402

DESTINO = RAIZ / "docs" / "img"
MINIATURAS = DESTINO / "min"                     # la vista previa del índice del README
FORMATO = "webp"
ANCHO, ESCALA = 960, 2      # puntos de la página · píxeles por punto
ANCHO_MINI = 580            # el doble de como se ve en el README
MARGEN, HUECO, TIRA = 48, 16, 64                # puntos
LIBRE = ANCHO - 2 * MARGEN                      # 864: ancho útil
COLUMNA, ALTO = LIBRE // 2, 300                 # sitio de una figura en una fila de dos
ANCHA = 2.4                                     # relación entre su ancho y su alto
ALTO_ANCHA = 440                                # alto máximo de una figura que ocupa la fila entera
INSIGNIA = "https://colab.research.google.com/assets/colab-badge.svg"

# Celda que se añade al ejecutar, para que las figuras salgan a doble resolución sin cambiar de tamaño.
AJUSTE = """\
# (Celda que añade scripts/generar_imagenes.py: las mismas figuras, a 200 puntos por pulgada.)
import matplotlib as _mpl


def _dpi_alto(*_):
    _mpl.rcParams["figure.dpi"] = 200
    _mpl.rcParams["savefig.dpi"] = 200
    _cs = get_ipython().configurables
    for _c in (_cs.values() if hasattr(_cs, "values") else _cs):
        if type(_c).__name__ == "InlineBackendConfig":
            _c.rc.update({"figure.dpi": 200, "savefig.dpi": 200})


get_ipython().events.register("pre_run_cell", _dpi_alto)
"""

# La portada, sin la barra de nbconvert y con una columna de texto cómoda.
CSS = """\
<style>
html, body { margin: 0 !important; padding: 0 !important; background: #fff !important; }
#header, #footer, #toolbar, #menubar, #site > div.header.bar, #site > div.footer.bar { display: none !important; }
#site { height: auto !important; }
#notebook { padding: 0 !important; margin: 0 !important; border: none !important; box-shadow: none !important;
            overflow: visible !important; }
#notebook-container { width: 960px !important; padding: 36px 48px 40px !important; margin: 0 !important;
                      border: none !important; box-shadow: none !important; background: #fff !important; }
.cell { padding: 0 !important; margin: 0 !important; border: none !important; }
div.text_cell_render { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue",
                       Arial, sans-serif !important; font-size: 17px !important; line-height: 1.6 !important;
                       max-width: none !important; outline: none !important; }
div.text_cell_render h1 { font-size: 30px !important; line-height: 1.25 !important; margin: 0 0 16px !important;
                          font-weight: 700 !important; }
</style>
"""

# Un testigo en la esquina de la página: pasa a verde cuando las imágenes han cargado y MathJax ha compuesto.
# Así se sabe si la captura se hizo con la página entera, mirando el propio pantallazo.
TESTIGO = """\
<div id="testigo" style="position:fixed;left:0;top:0;width:12px;height:12px;background:#d11"></div>
<script>
(function () {
    var testigo = document.getElementById("testigo");
    function revisar() {
        var rota = Array.prototype.some.call(document.images,
                                             function (i) { return !i.complete || !i.naturalWidth; });
        var formulas = document.querySelectorAll('script[type^="math/tex"]').length;
        var compuestas = document.querySelectorAll(".MathJax, mjx-container").length;
        if (rota || (formulas && !compuestas)) { setTimeout(revisar, 100); return; }
        testigo.style.background = "#1a1";
    }
    revisar();
})();
</script>
</body>
"""


def encontrar_chrome():
    """El ejecutable de Chrome o Chromium, o None."""
    for nombre in filter(None, [os.environ.get("CHROME"), "google-chrome", "google-chrome-stable", "chromium",
                                "chromium-browser", "chrome"]):
        hallado = shutil.which(nombre) or (nombre if Path(nombre).is_file() else None)
        if hallado:
            return hallado
    return None


def resolver(nombre):
    """La ruta de un cuaderno pedido con --solo: relativa a la carpeta actual o a la raíz, con o sin .ipynb."""
    for base in (Path.cwd(), RAIZ):
        for sufijo in (".ipynb", ""):
            ruta = (base / (nombre + sufijo)).resolve()
            if ruta.is_file():
                if ruta not in {p.resolve() for p in generar_readme.rutas()}:
                    raise SystemExit("--solo admite cuadernos de la edición 1.1. "
                                     "Para kits autónomos usa scripts/generar_previsualizaciones.py.")
                return ruta
    parecidos = [p for p in generar_readme.rutas() if p.name == nombre or p.stem == nombre]
    if len(parecidos) == 1:
        return parecidos[0]
    raise SystemExit(f"--solo: no encuentro «{nombre}» (prueba con la ruta desde la raíz del repositorio)")


def insignia():
    """La insignia «Abrir en Colab» como data URI, para que la captura no dependa de esa descarga (None si falla)."""
    from urllib.request import urlopen

    try:
        with urlopen(INSIGNIA, timeout=15) as r:
            return "data:image/svg+xml;base64," + base64.b64encode(r.read()).decode("ascii")
    except Exception:  # noqa: BLE001
        return None


_PERFIL = None


def _perfil():
    """Una carpeta de perfil de Chrome por proceso, reutilizada de un cuaderno al siguiente (MathJax se descarga una vez)."""
    global _PERFIL
    if _PERFIL is None:
        _PERFIL = tempfile.mkdtemp(prefix="imagen_perfil_")
        atexit.register(shutil.rmtree, _PERFIL, ignore_errors=True)
    return _PERFIL


def presentacion(ruta):
    """El principio de la portada de un cuaderno, hasta su primer epígrafe «### …», como cuaderno de una celda."""
    from nbformat.v4 import new_markdown_cell, new_notebook

    portada = json.loads(ruta.read_text(encoding="utf-8"))["cells"][0]["source"]
    lineas = ("".join(portada) if isinstance(portada, list) else portada).split("\n")
    corte = next((i for i, linea in enumerate(lineas) if linea.startswith("### ")), len(lineas))
    return new_notebook(cells=[new_markdown_cell("\n".join(lineas[:corte]).strip() + "\n")])


def capturar(cuaderno, chrome, insignia_uri):
    """La primera pantalla del cuaderno en Jupyter, tal como la dibuja el navegador, sin el blanco del final."""
    from PIL import Image, ImageChops, ImageDraw
    from nbconvert import HTMLExporter

    html, _ = HTMLExporter(template_name="classic").from_notebook_node(cuaderno)
    if insignia_uri:
        html = html.replace(INSIGNIA, insignia_uri)
    fin = html.rindex("</body>")
    html = html[:fin] + TESTIGO + html[fin + len("</body>"):]
    with tempfile.TemporaryDirectory(prefix="imagen_") as d:
        pagina = Path(d) / "cuaderno.html"
        pagina.write_text(html.replace("</head>", CSS + "</head>"), encoding="utf-8")
        subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={_perfil()}",
                        f"--force-device-scale-factor={ESCALA}", f"--window-size={ANCHO},3000",
                        "--virtual-time-budget=20000", f"--screenshot={d}/captura.png", pagina.as_uri()],
                       capture_output=True, timeout=120, check=True)
        with Image.open(Path(d) / "captura.png") as im:
            imagen = im.convert("RGB")
    rojo, verde, _ = imagen.getpixel((6 * ESCALA, 6 * ESCALA))     # el testigo
    if verde < 150 or rojo > 100:
        raise RuntimeError("la portada no llegó a dibujarse entera (insignia o fórmulas sin cargar): "
                           "comprueba la conexión y vuelve a probar")
    ImageDraw.Draw(imagen).rectangle((0, 0, 12 * ESCALA, 12 * ESCALA), fill="white")
    fondo = tuple(imagen.getpixel((imagen.width - 1, imagen.height - 1)))
    contenido = ImageChops.difference(imagen, Image.new("RGB", imagen.size, fondo)).getbbox()
    return imagen.crop((0, 0, imagen.width, min(imagen.height, (contenido[3] if contenido else 0) + MARGEN // 2 * ESCALA)))


def figuras_de(nb):
    """Las imágenes que dibuja el cuaderno al ejecutarse, en orden."""
    from PIL import Image

    out = []
    for celda in nb.cells:
        if celda.cell_type != "code":
            continue
        for o in celda.get("outputs", []):
            png = o.get("data", {}).get("image/png")
            if png:
                out.append(Image.open(io.BytesIO(base64.b64decode(png if isinstance(png, str) else "".join(png))))
                           .convert("RGB"))
    return out


def colocar(figuras):
    """Dónde va cada figura, en puntos desde la franja de título: [(x, y, ancho, alto, figura)] y el alto total.
    Filas de dos; una figura ancha ocupa la fila entera, y la que se queda sola en una fila va centrada."""
    filas, fila = [], []
    for fig in figuras:
        if fig.width >= ANCHA * fig.height:
            filas += [fila] if fila else []
            filas.append([fig])
            fila = []
        else:
            fila.append(fig)
            if len(fila) == 2:
                filas.append(fila)
                fila = []
    if fila:
        filas.append(fila)
    celdas, y = [], TIRA + HUECO
    for fila in filas:
        entera = len(fila) == 1 and fila[0].width >= ANCHA * fila[0].height
        ancho, tope = (LIBRE, ALTO_ANCHA) if entera else (COLUMNA, ALTO)
        alto = max(round(fig.height * min(ancho / fig.width, tope / fig.height)) for fig in fila)
        x0 = MARGEN if entera or len(fila) == 2 else (ANCHO - COLUMNA) // 2
        celdas += [(x0 + k * (COLUMNA + HUECO), y, ancho, alto, fig) for k, fig in enumerate(fila)]
        y += alto + HUECO
    return celdas, y - HUECO + MARGEN


def _fuente():
    """DejaVu Sans 15 puntos, que trae matplotlib (no depende de las fuentes del ordenador)."""
    from matplotlib import font_manager
    from PIL import ImageFont

    return ImageFont.truetype(font_manager.findfont("DejaVu Sans"), 15 * ESCALA)


def componer(captura, figuras):
    """La imagen del cuaderno: la captura arriba y, si las hay, las figuras debajo."""
    from PIL import Image, ImageDraw

    celdas, alto_figuras = colocar(figuras)
    alto = captura.height // ESCALA + (TIRA + HUECO + alto_figuras if figuras else 0)
    imagen = Image.new("RGB", (ANCHO * ESCALA, alto * ESCALA), "white")
    imagen.paste(captura, (0, 0))
    if not figuras:
        return imagen
    d = ImageDraw.Draw(imagen)
    y = captura.height
    d.rectangle((0, y, imagen.width, y + TIRA * ESCALA), fill=(243, 244, 246))
    d.line((0, y, imagen.width, y), fill=(200, 203, 208), width=ESCALA)
    d.text((MARGEN * ESCALA, y + (TIRA - 20) // 2 * ESCALA),
           f"Figuras que dibuja el cuaderno al ejecutarse, en orden ({len(figuras)})", font=_fuente(), fill=(70, 74, 80))
    for x, y_f, ancho, alto_c, fig in celdas:
        escala = min(ancho * ESCALA / fig.width, alto_c * ESCALA / fig.height)
        tam = (round(fig.width * escala), round(fig.height * escala))
        x0 = x * ESCALA + (ancho * ESCALA - tam[0]) // 2
        y0 = y + y_f * ESCALA + (alto_c * ESCALA - tam[1]) // 2
        imagen.paste(fig.resize(tam, Image.LANCZOS), (x0, y0))
    return imagen


def miniatura(imagen, ruta):
    """Escribe en docs/img/min la misma imagen reducida, para el índice del README."""
    from PIL import Image

    MINIATURAS.mkdir(parents=True, exist_ok=True)
    reducida = imagen.resize((ANCHO_MINI, round(imagen.height * ANCHO_MINI / imagen.width)), Image.LANCZOS)
    reducida.save(MINIATURAS / f"{ruta.stem}.{FORMATO}", FORMATO, quality=75, method=6)


def generar(ruta, timeout, chrome, insignia_uri):
    """Ejecuta un cuaderno y escribe su imagen en docs/img: el número de figuras que lleva."""
    from nbclient import NotebookClient
    from nbformat import NO_CONVERT, read
    from nbformat.v4 import new_code_cell

    nb = read(str(ruta), as_version=NO_CONVERT)
    nb.cells.insert(0, new_code_cell(AJUSTE))
    with tempfile.TemporaryDirectory(prefix="imagen_") as trabajo:
        NotebookClient(nb, timeout=timeout, kernel_name="python3", resources={"metadata": {"path": trabajo}}).execute()
    figuras = figuras_de(nb)
    imagen = componer(capturar(presentacion(ruta), chrome, insignia_uri), figuras)
    imagen.save(DESTINO / f"{ruta.stem}.{FORMATO}", FORMATO, quality=80, method=6)
    miniatura(imagen, ruta)
    return len(figuras)


def uno(args):
    """Ejecuta un cuaderno y escribe su imagen: (ruta relativa, problemas, segundos, figuras)."""
    ruta, timeout, chrome, insignia_uri = args
    t0, problemas, n = time.perf_counter(), [], 0
    try:
        n = generar(ruta, timeout, chrome, insignia_uri)
    except Exception as e:  # noqa: BLE001
        problemas = [str(e).splitlines()[-1][:200] if str(e) else "".join(traceback.format_exception(e))[-300:]]
    return str(ruta.relative_to(RAIZ)), problemas, round(time.perf_counter() - t0, 1), n


def main():
    analizador = argparse.ArgumentParser(description="Genera las imágenes de los cuadernos para la guía.")
    analizador.add_argument("--solo", nargs="+", metavar="CUADERNO",
                            help="solo estos cuadernos (ruta con o sin .ipynb, o nombre de archivo)")
    analizador.add_argument("--paralelismo", type=int, default=min(4, os.cpu_count() or 1))
    analizador.add_argument("--timeout", type=int, default=600, help="segundos de espera por celda al ejecutar")
    args = analizador.parse_args()
    falta = [m for m in ("nbclient", "ipykernel", "nbconvert", "matplotlib", "PIL")
             if importlib.util.find_spec(m) is None]
    if falta:
        raise SystemExit(f"Faltan dependencias: {', '.join(falta)}.  pip install -r requirements.txt "
                         "-r requirements-dev.txt nbconvert")
    chrome = encontrar_chrome()
    if not chrome:
        raise SystemExit("Hace falta Google Chrome o Chromium para dibujar la portada (o la variable de entorno "
                         "CHROME con la ruta del ejecutable).")
    rutas = [resolver(n) for n in args.solo] if args.solo else generar_readme.rutas()
    DESTINO.mkdir(parents=True, exist_ok=True)
    insignia_uri = insignia()
    for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
        os.environ.setdefault(v, "2")
    os.environ.setdefault("PYDEVD_DISABLE_FILE_VALIDATION", "1")  # ipykernel arranca el depurador y ensucia stderr
    # Los kernels escriben en stderr avisos propios que no son de los cuadernos: se apartan, como en comprobar.py.
    resultados = []
    with open(os.devnull, "w") as agujero:
        guardado = os.dup(2)
        try:
            os.dup2(agujero.fileno(), 2)
            with ProcessPoolExecutor(max_workers=args.paralelismo) as pool:
                pendientes = [pool.submit(uno, (r, args.timeout, chrome, insignia_uri)) for r in rutas]
                resultados = [f.result() for f in as_completed(pendientes)]
        finally:
            os.dup2(guardado, 2)
            os.close(guardado)
    fallos = 0
    for rel, problemas, t, n in sorted(resultados):
        fallos += bool(problemas)
        imagen = DESTINO / (Path(rel).stem + "." + FORMATO)
        tam = imagen.stat().st_size // 1024 if imagen.exists() else 0
        print(f"{'FALLA' if problemas else 'OK   '}{t:>7.1f} s  {n:>2} figuras  {tam:>5} KB  {rel}"
              + "".join(f"\n         {m}" for m in problemas))
    print(f"Imágenes: {len(resultados) - fallos} de {len(resultados)} escritas en docs/img."
          + ("" if fallos or args.solo else "  Si un cuaderno no se ejecuta limpio, su imagen no sale: "
                                              "pásale antes comprobar.py --ejecutar."))
    if not args.solo:
        cuadernos = {r.stem for r in rutas}
        for carpeta in (DESTINO, MINIATURAS):
            sobran = sorted(p.name for p in carpeta.glob("*." + FORMATO) if p.stem not in cuadernos)
            if sobran:
                print(f"Aviso: en {carpeta.relative_to(RAIZ)} hay imágenes de cuadernos que ya no existen: "
                      + ", ".join(sobran))
    raise SystemExit(1 if fallos else 0)


if __name__ == "__main__":
    main()
