#!/usr/bin/env python3
"""Genera tarjetas de evidencia autónomas desde el ZIP incorporado, sin ejecutarlo.

--check solo necesita Python. Generar requiere Pillow, rsvg-convert y una fuente
DejaVu Sans (PREVIEW_FONT_DIR si no está instalada en una ruta habitual).
No accede a Internet ni extrae los ZIPs al disco.
"""
import argparse
import ast
import base64
import hashlib
import html
import io
import json
import os
from pathlib import Path
import math
import re
import subprocess
import xml.etree.ElementTree as ET
import zipfile

import generar_readme as catalogo

ROOT = catalogo.RAIZ
MANIFEST = "scripts/previsualizaciones-manifest.json"
RECIPES = "scripts/previsualizaciones-recetas.json"
DEST = Path("docs/img/autonomos")
VERSION = 1
NS = "{http://www.w3.org/2000/svg}"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read_kit(root, d):
    path = root / d["ruta"]
    raw = path.read_bytes()
    nb = json.loads(raw)
    c = next(c for c in nb["cells"] if c["cell_type"] == "code")
    vals = [n.value for n in ast.parse(catalogo.fuente(c)).body if isinstance(n, ast.Assign)
            and isinstance(n.targets[0], ast.Name) and n.targets[0].id == "encoded"]
    if len(vals) != 1:
        raise ValueError(f"{d['ruta']}: ZIP ambiguo")
    kit = base64.b64decode(ast.literal_eval(vals[0]), validate=True)
    spec = json.loads((root / "scripts" / f"f{int(d['facsimil'][-2:])}-manifest.json").read_text())[path.name]
    if sha(raw) != spec["notebook_sha256"] or sha(kit) != spec["kit_sha256"]:
        raise ValueError(f"{d['ruta']}: ZIP o cuaderno fuera del manifiesto")
    return raw, kit


def image_paths(d):
    # El fascículo forma parte de la ruta: varios integradores comparten nombre.
    rel = Path(d["ruta"])
    folder = DEST / f"f{d['facsimil'][-2:]}"
    return folder / (rel.stem + ".webp"), folder / "min" / (rel.stem + ".webp")


def chart_svg(title, unit, rows):
    """Barras horizontales desde valores archivados; eje cero, escala común."""
    esc = html.escape
    w, h = 1080, 115 + len(rows) * 70
    maxval = max(v for _, v in rows)
    if maxval <= 0 or any(not math.isfinite(v) or v < 0 for _, v in rows):
        raise ValueError("gráfico de barras necesita valores finitos no negativos y al menos uno positivo")
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}"><title>{esc(title)}</title>',
           f'<rect width="{w}" height="{h}" fill="white"/>',
           f'<g font-family="DejaVu Sans,sans-serif" fill="#192d42">',
           f'<text x="30" y="46" font-size="29" font-weight="bold">{esc(title)}</text>',
           f'<text x="30" y="79" font-size="21" fill="#506479">{esc(unit)} · escala común desde cero</text>']
    for i, (name, value) in enumerate(rows):
        y = 110 + i * 70
        bw = 480 * value / maxval
        out += [f'<text x="30" y="{y+34}" font-size="23">{esc(name)}</text>',
                f'<rect x="360" y="{y+8}" width="{bw:.3f}" height="34" rx="3" fill="{["#227b91","#507eb1","#bf8948","#6b7b76"][i%4]}"/>',
                f'<text x="865" y="{y+34}" font-size="22">{value:.5g}</text>']
    return ("".join(out) + "</g></svg>").encode()


def line_svg(title, unit, xs, series):
    esc = html.escape
    ymax = max(max(s) for _, s in series)
    if len(xs) < 2 or ymax <= 0 or any(not math.isfinite(y) or y < 0 for _, s in series for y in s):
        raise ValueError("curva inválida")
    if any(len(s) != len(xs) for _, s in series) or any(b <= a for a,b in zip(xs,xs[1:])):
        raise ValueError("abscisas inválidas")
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 600"><rect width="1080" height="600" fill="white"/>',
           f'<title>{esc(title)}</title><g font-family="DejaVu Sans,sans-serif" fill="#192d42">',
           f'<text x="50" y="46" font-weight="bold" font-size="29">{esc(title)}</text>',
           f'<text x="50" y="78" font-size="21">{esc(unit)}</text>']
    for k in range(5):
        y = 460 - 340*k/4
        out += [f'<path d="M110 {y}H1030" stroke="#d7e0e7"/>',
                f'<text x="100" y="{y+7}" font-size="19" text-anchor="end">{ymax*k/4:.3g}</text>']
    for i, x in enumerate(xs):
        px = 110+920*(x-xs[0])/(xs[-1]-xs[0])
        out.append(f'<text x="{px}" y="490" font-size="19" text-anchor="middle">{x}</text>')
    colors = ["#227b91", "#bf8948", "#507eb1", "#6b7b76"]
    for i, (name, series_y) in enumerate(series):
        coords = [(110+920*(x-xs[0])/(xs[-1]-xs[0]),460-340*y/ymax) for x,y in zip(xs,series_y)]
        col = colors[i%len(colors)]
        out.append(f'<polyline points="{" ".join(f"{x:.2f},{y:.2f}" for x,y in coords)}" stroke="{col}" stroke-width="4" fill="none"/>')
        out.extend(f'<circle cx="{x}" cy="{y}" r="5" fill="{col}"/>' for x,y in coords)
        out.append(f'<text x="{90+i*245}" y="566" fill="{col}" font-size="22">{esc(name)}</text>')
    out.append('<text x="570" y="527" text-anchor="middle" font-size="21">Paso de entrenamiento</text></g></svg>')
    return "".join(out).encode()


def get(obj, path):
    for k in path.split("."):
        obj = obj[k]
    if isinstance(obj, bool) or not isinstance(obj, (int, float)):
        raise ValueError(f"no es una medición numérica: {path}")
    return obj


def evidence(z, recipe):
    """Devuelve fuente exacta y SVG/PNG que se mostrará, sin ejecutar el kit."""
    names = z.namelist()
    paths = recipe["sources"]
    if not paths or len(paths) != len(set(paths)):
        raise ValueError("fuentes vacías o duplicadas")
    for p in paths:
        if names.count(p) != 1 or not p.startswith("output/"):
            raise ValueError(f"fuente de salida no encontrada: {p}")
    sources = {p: sha(z.read(p)) for p in paths}
    mode = recipe["mode"]
    if mode == "svg":
        if len(paths) != 1 or not paths[0].endswith(".svg"):
            raise ValueError("fuente SVG inválida")
        raw = z.read(paths[0])
        if re.search(rb"<!DOCTYPE|<!ENTITY", raw, re.I):
            raise ValueError("SVG con declaración XML no permitida")
        tree = ET.fromstring(raw)
        if tree.tag != NS+"svg" or not tree.attrib.get("viewBox"):
            raise ValueError("SVG sin viewBox")
        # No renderizar referencias externas, scripts ni foreignObject.
        for el in tree.iter():
            if el.tag in {NS+"script", NS+"foreignObject"}:
                raise ValueError("SVG con contenido activo")
            for attr, val in el.attrib.items():
                if attr.split("}")[-1].lower().startswith("on"):
                    raise ValueError("SVG con evento")
                if attr.split("}")[-1] == "href" and not val.startswith(("#", "data:image/png;base64,")):
                    raise ValueError("SVG con referencia externa")
        if re.search(rb"@import", raw, re.I) or any(
            not m.strip().strip(b'"').strip(b"'").startswith(b"#")
            for m in re.findall(rb"url\(([^)]*)\)", raw, re.I)
        ):
            raise ValueError("SVG con recursos no permitidos")
        title = tree.find(NS+"title")
        caption = recipe.get("caption") or (title.text if title is not None else tree.attrib.get("aria-label"))
        if not caption:
            raise ValueError("SVG sin descripción")
        return sources, caption, raw
    if mode == "png":
        if any(not p.endswith(".png") for p in paths):
            raise ValueError("fuente PNG inválida")
        return sources, recipe["caption"], None
    if len(paths) != 1 or not paths[0].endswith(".json"):
        raise ValueError("fuente JSON inválida")
    data = json.loads(z.read(paths[0]))
    title, unit = recipe["caption"], recipe["unit"]
    if mode == "bars":
        rows = [(label, get(data, path)) for label, path in recipe["rows"]]
        return sources, title, chart_svg(title, unit, rows)
    if mode == "lines":
        a = data[recipe["array"]]
        xs = [get(row, recipe["x"]) for row in a]
        series = [(label, [get(row,path) for row in a]) for label,path in recipe["series"]]
        return sources, title, line_svg(title, unit, xs, series)
    raise ValueError(f"modo desconocido: {mode}")


def fonts(size, bold=False):
    from PIL import ImageFont
    filename = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    candidates = [Path(os.environ.get("PREVIEW_FONT_DIR", "/usr/share/fonts/truetype/dejavu")) / filename]
    try:
        import matplotlib
        candidates.append(Path(matplotlib.get_data_path()) / "fonts/ttf" / filename)
    except ImportError:
        pass
    for p in candidates:
        if p.is_file():
            return ImageFont.truetype(str(p), size)
    raise ValueError("instala DejaVu Sans o indica PREVIEW_FONT_DIR")


def render(z, recipe, raw, d, caption):
    from PIL import Image, ImageDraw
    # El contenido original se escala proporcionalmente; nunca se recorta.
    if raw is not None:
        png = subprocess.run(["rsvg-convert", "--width", "1296", "--keep-aspect-ratio"],
                             input=raw, check=True, stdout=subprocess.PIPE).stdout
        fig = Image.open(io.BytesIO(png)).convert("RGBA")
    else:
        images = [Image.open(io.BytesIO(z.read(p))).convert("RGBA") for p in recipe["sources"]]
        fig = Image.new("RGBA", (1296, 600), "white")
        draw = ImageDraw.Draw(fig)
        bw = 1296//len(images)
        for i, (im, label) in enumerate(zip(images, recipe["labels"], strict=True)):
            # Los PNG son originales: se amplían por vecino más próximo para ver los píxeles.
            factor = min((bw-32)/im.width, 500/im.height)
            im = im.resize((int(im.width*factor),int(im.height*factor)), Image.Resampling.NEAREST)
            fig.alpha_composite(im,(i*bw+(bw-im.width)//2,20))
            draw.text(((i+.5)*bw,560),label,font=fonts(28,True),anchor="mm",fill="#192d42")
    fig.thumbnail((1296, 900), Image.Resampling.LANCZOS)
    card = Image.new("RGB", (1440, 1100), "#f2f5f7")
    draw = ImageDraw.Draw(card)
    draw.rounded_rectangle((24,24,1416,1076),radius=28,fill="#ffffff",outline="#d5dde5",width=3)
    draw.text((64,52),f"F{d['facsimil'][-2:]} / {d['capitulo']:02d}   ·   IA PARA GENTE CURIOSA",font=fonts(26,True),fill="#287585")
    title = d["titulo"].replace("\\*", "*")
    # Ajustar título a dos líneas sin truncar palabras.
    font = fonts(43,True)
    words = title.split()
    lines = []
    line = ""
    for word in words:
        test = (line+" "+word).strip()
        if line and draw.textlength(test,font=font)>1300:
            lines.append(line);line=word
        else:
            line=test
    if line: lines.append(line)
    if len(lines)>3:
        raise ValueError(f"título demasiado largo: {title}")
    for i,line in enumerate(lines):
        draw.text((64,105+i*52),line,font=font,fill="#192d42")
    start = 105+len(lines)*52+14
    max_h = 1010-start
    fig.thumbnail((1296,max_h),Image.Resampling.LANCZOS)
    card.paste(fig,((1440-fig.width)//2,start+(max_h-fig.height)//2),fig)
    tag = {"bars":"Gráfico derivado de métricas archivadas", "lines":"Gráfico derivado de métricas archivadas",
           "png":"Imágenes originales del laboratorio", "svg":"Figura original del laboratorio"}[recipe["mode"]]
    draw.text((64,1032),tag,font=fonts(24),fill="#506479")
    draw.text((1376,1032),"686f6c61",font=fonts(24,True),anchor="ra",fill="#506479")
    return card


def choose(z, recipe):
    if recipe is not None:
        return recipe
    # Para futuras series: un SVG de output con título es suficiente; de lo
    # contrario se pide receta explícita (no se inventan gráficos ni números).
    svg = sorted(p for p in z.namelist() if p.startswith("output/") and p.endswith(".svg") and p.count("/")==1)
    if not svg:
        raise ValueError("sin SVG directo: añade receta de evidencia")
    return {"mode":"svg","sources":[svg[0]]}


def webp_size(raw):
    """Lee dimensiones del contenedor RIFF (VP8, VP8L o VP8X) sin Pillow."""
    if len(raw)<30 or raw[:4]!=b"RIFF" or raw[8:12]!=b"WEBP" or int.from_bytes(raw[4:8],"little")+8!=len(raw):
        raise ValueError("contenedor WebP inválido")
    kind=raw[12:16]
    if kind==b"VP8 " and raw[23:26]==b"\x9d\x01\x2a":
        return int.from_bytes(raw[26:28],"little")&0x3fff, int.from_bytes(raw[28:30],"little")&0x3fff
    if kind==b"VP8L" and raw[20]==0x2f:
        bits=int.from_bytes(raw[21:25],"little")
        return (bits&0x3fff)+1, ((bits>>14)&0x3fff)+1
    if kind==b"VP8X":
        return int.from_bytes(raw[24:27],"little")+1,int.from_bytes(raw[27:30],"little")+1
    raise ValueError("cabecera WebP no reconocida")


def process(root, generate=False, only=None, refresh_notebooks=False):
    if refresh_notebooks and (generate or only is not None):
        raise ValueError("actualizar solo huellas exige comprobar inventario completo")
    data,_ = catalogo.inventario(root)
    recipes = json.loads((root/RECIPES).read_text())
    path = root/MANIFEST
    old = json.loads(path.read_text()) if path.exists() else {}
    new = {}
    seen = set()
    seen_sources = set()
    actual_paths = set()
    legacy_paths = set()
    autonomous = {d["ruta"] for d in data if d["autonomo"]}
    if only is not None and not only <= autonomous:
        raise ValueError("--solo contiene cuaderno ausente o legado")
    if set(recipes)-autonomous:
        raise ValueError("recetas sin cuaderno")
    if not generate and set(old)!=autonomous:
        raise ValueError("manifiesto de vistas no cubre todos los cuadernos autónomos")
    for d in data:
        if not d["autonomo"]:
            stem = Path(d["ruta"]).stem
            for folder,width,limit in (("docs/img",1920,600_000),("docs/img/min",580,180_000)):
                p = Path(folder)/f"{stem}.webp"
                legacy_paths.add(p)
                raw_image=(root/p).read_bytes()
                w,h=webp_size(raw_image)
                if w!=width or h<=0 or h>5000 or len(raw_image)>limit or len(raw_image)<100:
                    raise ValueError(f"imagen legada fuera de presupuesto: {p}")
                digest=sha(raw_image)
                if digest in seen:
                    raise ValueError(f"imagen duplicada: {p}")
                seen.add(digest)
            continue
        rel = d["ruta"]
        raw, kit = read_kit(root,d)
        full, mini = image_paths(d)
        actual_paths.update((full,mini))
        with zipfile.ZipFile(io.BytesIO(kit)) as z:
            r = choose(z, recipes.get(rel))
            sources, caption, vector = evidence(z,r)
            if set(sources.values()) & seen_sources:
                raise ValueError(f"{rel}: fuente de evidencia duplicada")
            seen_sources.update(sources.values())
            info = {"version":VERSION,"notebook_sha256":sha(raw),"kit_sha256":sha(kit),
                    "recipe":r,"sources_sha256":sources,"caption":caption,
                    "image":str(full),"thumbnail":str(mini)}
            if generate and (only is None or rel in only):
                card = render(z,r,vector,d,caption)
                for p,img,q in [(full,card,87),(mini,card.resize((580,443)),82)]:
                    (root/p).parent.mkdir(parents=True,exist_ok=True)
                    img.save(root/p,"WEBP",quality=q,method=6)
            for name,p,limit,size in [("image",full,420_000,(1440,1100)),("thumbnail",mini,120_000,(580,443))]:
                raw_image=(root/p).read_bytes()
                if webp_size(raw_image)!=size or len(raw_image)>limit or len(raw_image)<100:
                    raise ValueError(f"WebP inválido o fuera de presupuesto: {p}")
                h=sha(raw_image)
                if h in seen:
                    raise ValueError(f"imagen duplicada: {p}")
                seen.add(h)
                info[f"{name}_sha256"]=h
                info[f"{name}_bytes"]=len(raw_image)
            if not generate or (only is not None and rel not in only):
                previous=old.get(rel)
                if refresh_notebooks and previous:
                    previous=dict(previous,notebook_sha256=info["notebook_sha256"])
                if previous!=info:
                    raise ValueError(f"{rel}: vista desactualizada; regenerar")
            new[rel]=info
    legacy_existing = {p.relative_to(root) for folder in ("docs/img","docs/img/min")
                       for p in (root/folder).glob("*.webp")}
    if legacy_existing != legacy_paths:
        raise ValueError("imágenes legadas huérfanas o ausentes")
    existing = {p.relative_to(root) for p in (root/DEST).rglob("*.webp")}
    if existing != actual_paths:
        raise ValueError("imágenes autónomas huérfanas o ausentes")
    if generate or refresh_notebooks:
        path.write_text(json.dumps(new,ensure_ascii=False,indent=2)+"\n")
    return new


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    mode=parser.add_mutually_exclusive_group()
    mode.add_argument("--check",action="store_true")
    mode.add_argument("--actualizar-huellas-cuaderno",action="store_true",
                      help="actualizar únicamente SHA de cuaderno; comprueba ZIP, fuente e imagen byte exactos")
    parser.add_argument("--solo",nargs="+",help="rutas exactas de cuadernos")
    args=parser.parse_args()
    if (args.check or args.actualizar_huellas_cuaderno) and args.solo:
        parser.error("las comprobaciones de huellas requieren inventario completo")
    entries=process(ROOT,not (args.check or args.actualizar_huellas_cuaderno),
                    set(args.solo) if args.solo else None,args.actualizar_huellas_cuaderno)
    print(f"{len(entries)} vistas autónomas verificadas; {sum(e['image_bytes']+e['thumbnail_bytes'] for e in entries.values()):,} bytes.")


if __name__=="__main__":
    main()
