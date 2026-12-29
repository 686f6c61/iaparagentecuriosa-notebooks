#!/usr/bin/env python3
"""La guía para quien enseña (docs/GUIA-DOCENTE.md): la lee y comprueba que está al día.

Cada cuaderno de la edición 1.1 tiene una sección en la guía, así:

    ### El título del cuaderno, tal como está en su portada
    `Facsímil NN/nombre-del-cuaderno.ipynb`

    ![Principio del cuaderno y figuras que dibuja](img/nombre-del-cuaderno.webp)

    **Qué debería salir.** Ejecutado de arriba abajo, sin cambiar nada:
    - …
    - …

    **Ejercicios.**
    1. …

    **Tropiezos habituales.**
    - …

    **Para la clase.**
    …

La imagen de cada sección está en docs/img y la escribe scripts/generar_imagenes.py: cómo se ve el cuaderno al
abrirlo y las figuras que dibuja al ejecutarse.

comprobar.py comprueba que todo cuaderno de la edición 1.1 tiene su sección, en el orden del índice del README, con su imagen, las
cuatro partes y una respuesta por ejercicio. Y con --ejecutar, que las cifras de «Qué debería salir» salen de
verdad al ejecutar el cuaderno: si un experimento cambia, la guía no puede quedarse atrás sin que se note.

Las cifras entre comillas invertidas no se comprueban: se usan para valores orientativos que cambian entre
corridas o entre ordenadores (un tiempo de ejecución, por ejemplo).

Aquí vive también la lista de ejercicios de un cuaderno (ejercicios_de), porque la guía responde a esos
ejercicios y el comprobador les exige la pista. Un ejercicio es un elemento de lista que empieza en la columna
0 dentro de la sección «Pruébalo tú»; lo que va sangrado (siguientes de un enunciado, subviñetas) es suyo.
"""
import json
import re
import sys
from collections import Counter
from decimal import Decimal
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts"))
import generar_readme  # noqa: E402

GUIA = RAIZ / "docs" / "GUIA-DOCENTE.md"
ETIQUETAS = ["Qué debería salir", "Ejercicios", "Tropiezos habituales", "Para la clase"]
ETIQUETA = re.compile(r"(?m)^\*\*(" + "|".join(ETIQUETAS) + r")\.\*\*")
CABECERA = re.compile(r"(?m)^(#{1,3}) (.+)$")
RUTA = re.compile(r"`([^`\n]+\.ipynb)`")
IMAGEN = re.compile(r"\A!\[[^\]\n]*\]\((img/[^)\s]+)\)[ \t]*\n")   # la imagen del cuaderno, justo debajo de la ruta
CODIGO = re.compile(r"```.*?```|`[^`\n]*`", re.S)
TITULO_EJERCICIO = re.compile(r"^(?:\d+\.|-)\s+\*\*(.+?)\.?\*\*")
VIÑETA = re.compile(r"(?m)^-\s+\S")
NUMERADO = re.compile(r"(?m)^\d+\.\s+\S")

CIERRES = [r"Pru[eé]balo t[uú]", r"Ahora r[oó]mpelo t[uú]"]       # epígrafes de la sección de ejercicios
H2 = re.compile(r"(?m)^## (.+)$")
ITEM_EJERCICIO = re.compile(r"(?m)^(?:\d+\.|-)\s+\S")   # ejercicio: elemento de lista que empieza en la columna 0


# ------------------------------------------------------------------------------------------
# Los ejercicios de un cuaderno
# ------------------------------------------------------------------------------------------

def seccion_ejercicios(celdas):
    """El texto de la sección «Pruébalo tú», desde su epígrafe hasta el siguiente «## …»."""
    inicio = re.compile(r"(?m)^## \d+\. (?:" + "|".join(CIERRES) + r")\s*$")
    trozos, dentro = [], False
    for c in celdas:
        if c["cell_type"] != "markdown":
            continue
        s = c["source"]
        texto = "".join(s) if isinstance(s, list) else s
        if not dentro:
            m = inicio.search(texto)
            if not m:
                continue
            dentro, texto = True, texto[m.end():]
        siguiente = H2.search(texto)
        trozos.append(texto[:siguiente.start()] if siguiente else texto)
        dentro = dentro and not siguiente
    return "\n\n".join(trozos)


def ejercicios_de(celdas):
    """El texto de cada ejercicio de la sección «Pruébalo tú», en orden: cada elemento de lista que empieza en la
    columna 0, con lo que le sigue hasta el próximo."""
    texto = seccion_ejercicios(celdas)
    cortes = [m.start() for m in ITEM_EJERCICIO.finditer(texto)]
    return [texto[a:b].strip() for a, b in zip(cortes, cortes[1:] + [len(texto)])]


def ficha(ruta):
    """(ruta relativa, título, ejercicios) de un cuaderno, o None si no se puede leer: lo que problemas() necesita."""
    ruta = Path(ruta).resolve()
    try:
        nb = json.loads(ruta.read_text(encoding="utf-8"))
        return (str(ruta.relative_to(RAIZ)), generar_readme.leer(ruta)["titulo"], ejercicios_de(nb["cells"]))
    except (ValueError, OSError, KeyError, IndexError):
        return None


# ------------------------------------------------------------------------------------------
# La guía: leerla
# ------------------------------------------------------------------------------------------

def leer_guia():
    """El texto de la guía, o None si todavía no existe."""
    try:
        return GUIA.read_text(encoding="utf-8")
    except OSError:
        return None


def secciones(texto):
    """Las secciones de cuaderno de la guía, en el orden en que aparecen.

    [{ruta, titulo, imagen, partes: {etiqueta: texto}, orden: [etiquetas], repetidas: [etiquetas], suelto: texto}].
    Una sección empieza por un epígrafe «### …» seguido de la ruta del cuaderno entre comillas invertidas y de su
    imagen (o de nada, y entonces falta).
    """
    out = []
    cabeceras = list(CABECERA.finditer(texto))
    for k, m in enumerate(cabeceras):
        fin = cabeceras[k + 1].start() if k + 1 < len(cabeceras) else len(texto)
        if len(m.group(1)) != 3:
            continue
        cuerpo = texto[m.end():fin]
        primera = re.search(r"\S.*", cuerpo)
        ruta = RUTA.fullmatch(primera.group(0).strip()) if primera else None
        if not ruta:
            continue
        resto = cuerpo[primera.end():].lstrip("\n")
        imagen = IMAGEN.match(resto)
        resto = resto[imagen.end():] if imagen else resto
        marcas = list(ETIQUETA.finditer(resto))
        partes, orden, repetidas = {}, [], []
        for j, e in enumerate(marcas):
            fin_e = marcas[j + 1].start() if j + 1 < len(marcas) else len(resto)
            if e.group(1) in partes:
                repetidas.append(e.group(1))
                partes[e.group(1)] += "\n" + resto[e.start():fin_e]
            else:
                partes[e.group(1)] = resto[e.end():fin_e]
                orden.append(e.group(1))
        out.append({"ruta": ruta.group(1), "titulo": _aplanar(m.group(2)), "imagen": imagen.group(1) if imagen else None,
                    "partes": partes, "orden": orden, "repetidas": repetidas,
                    "suelto": resto[:marcas[0].start()] if marcas else resto})
    return out


# ------------------------------------------------------------------------------------------
# La guía: comprobarla
# ------------------------------------------------------------------------------------------

def _aplanar(texto):
    return " ".join(texto.split())


def _items(texto, patron):
    cortes = [m.start() for m in patron.finditer(texto)]
    return [_aplanar(texto[a:b]) for a, b in zip(cortes, cortes[1:] + [len(texto)])]


def problemas_de(rel, titulo, ejercicios, s):
    """Los problemas de la sección `s` de un cuaderno en la guía (sin ejecutar nada)."""
    mal, partes = [], s["partes"]
    if s["titulo"] != titulo:
        mal.append(f"la guía titula la sección de «{rel}» «{s['titulo']}» y su portada dice «{titulo}»")
    esperada = "img/" + Path(rel).stem + ".webp"
    if s["imagen"] is None:
        mal.append(f"a la sección de «{rel}» en la guía le falta su imagen, justo debajo de la ruta: "
                   f"«![…]({esperada})»")
    elif s["imagen"] != esperada:
        mal.append(f"la imagen de la sección de «{rel}» en la guía es «{s['imagen']}» y debería ser «{esperada}»")
    elif not (GUIA.parent / esperada).is_file():
        mal.append(f"falta docs/{esperada}: se genera con  python scripts/generar_imagenes.py --solo {rel}")
    faltan = [e for e in ETIQUETAS if e not in partes]
    if faltan:
        mal.append(f"a la sección de «{rel}» en la guía le falta «**{faltan[0]}.**»")
    repetidas = sorted(set(s["repetidas"]))
    if repetidas:
        mal.append(f"la sección de «{rel}» en la guía repite «**{repetidas[0]}.**»")
    if not faltan and s["orden"] != ETIQUETAS:
        mal.append(f"las partes de «{rel}» en la guía no van en este orden: " +
                   ", ".join(f"**{e}.**" for e in ETIQUETAS))
    if s["suelto"].strip():
        mal.append(f"en la sección de «{rel}» de la guía hay texto suelto antes de «**{ETIQUETAS[0]}.**» "
                   "(va dentro de una de las cuatro partes)")
    if "Qué debería salir" in partes:
        if len(_items(partes["Qué debería salir"], VIÑETA)) < 2:
            mal.append(f"«Qué debería salir» de «{rel}» necesita al menos dos viñetas")
        if not cifras(partes["Qué debería salir"]):
            mal.append(f"«Qué debería salir» de «{rel}» no cita ninguna cifra de la salida")
    if "Ejercicios" in partes:
        respuestas = _items(partes["Ejercicios"], NUMERADO)
        if len(respuestas) != len(ejercicios):
            mal.append(f"«Ejercicios» de «{rel}» trae {len(respuestas)} respuestas y el cuaderno tiene "
                       f"{len(ejercicios)} ejercicio{'s' if len(ejercicios) != 1 else ''}")
        for ejercicio, respuesta in zip(ejercicios, respuestas):
            m = TITULO_EJERCICIO.match(ejercicio)
            if m and _aplanar(m.group(1)) not in respuesta:
                mal.append(f"en «Ejercicios» de «{rel}», la respuesta de «{m.group(1)}» no lleva su título")
    if "Tropiezos habituales" in partes and not _items(partes["Tropiezos habituales"], VIÑETA):
        mal.append(f"«Tropiezos habituales» de «{rel}» no tiene ninguna viñeta")
    if "Para la clase" in partes and len(partes["Para la clase"].split()) < 20:
        mal.append(f"«Para la clase» de «{rel}» es demasiado corto")
    return mal


def problemas(texto, cuadernos):
    """Lo que no cuadra entre la guía y los cuadernos, sin ejecutar nada.

    `cuadernos` es [(ruta relativa, título, ejercicios)], en el orden del índice del README.
    """
    halladas = secciones(texto)
    cuenta = Counter(s["ruta"] for s in halladas)
    mal = [f"la guía tiene una sección de «{rel}», que no es un cuaderno del repositorio"
           for rel in cuenta if rel not in {c[0] for c in cuadernos}]
    mal += [f"la guía repite la sección de «{rel}»" for rel, n in cuenta.items() if n > 1]
    posicion = []
    for rel, titulo, ejercicios in cuadernos:
        s = next((s for s in halladas if s["ruta"] == rel), None)
        if s is None:
            mal.append(f"la guía no tiene la sección de «{rel}»")
        else:
            posicion.append(halladas.index(s))
            mal += problemas_de(rel, titulo, ejercicios, s)
    if posicion != sorted(posicion):
        mal.append("las secciones de la guía no siguen el orden del índice del README")
    return mal


# ------------------------------------------------------------------------------------------
# Las cifras de «Qué debería salir», contra lo que imprime el cuaderno
# ------------------------------------------------------------------------------------------

# Lo que numera partes del cuaderno no es un resultado: «en la sección 4», «el paso 2».
REFERENCIA = re.compile(
    r"(?i)\b(?:secci[oó]n|secciones|cap[íi]tulo|cap[íi]tulos|apartado|pasos?|celdas?|figuras?|ejercicios?|"
    r"l[íi]neas?|versi[oó]n|experimentos?|ep[íi]grafes?|cuadernos?|facs[íi]miles?)\s+(?:n[ºo°]\s*\.?\s*)?$")
SUPERINDICE = str.maketrans("⁻⁰¹²³⁴⁵⁶⁷⁸⁹", "-0123456789")   # el exponente de 10¹³ o de 10⁻⁶
BASE = r"\d+(?:[.,]\d+)*"
# Una cifra: 0,72 · 10.000 · 10¹³ · 9,9 × 10¹³ · 1e-13
CIFRA = re.compile(r"(?<![\w.,])(?P<base>" + BASE + r")?(?:\s*[×x·*]\s*)?10(?P<exponente>[⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)"
                   r"|(?<![\w.,])(?P<simple>" + BASE + r")(?P<notacion>[eE][+-]?\d+)?")
NUMERO = re.compile(r"-?\d+(?:[.,]\d+)?(?:[eE][+-]?\d+)?")


def salidas(nb):
    """Todo el texto que escriben las celdas de un cuaderno ya ejecutado (un dict, como lo guarda nbformat)."""
    trozos = []
    for celda in nb["cells"]:
        if celda["cell_type"] != "code":
            continue
        for o in celda.get("outputs", []):
            if o.get("output_type") == "stream":
                trozos.append(o.get("text", ""))
            elif "text/plain" in o.get("data", {}):
                trozos.append(o["data"]["text/plain"])
    return "\n".join(t if isinstance(t, str) else "".join(t) for t in trozos)


def _valores(token):
    """Lo que puede valer una cifra escrita con punto o coma: «1.234» es 1,234 o mil doscientos treinta y cuatro."""
    token = token.replace(",", ".")
    valores = {Decimal(token)}
    if re.fullmatch(r"\d{1,3}(?:\.\d{3})+", token):
        valores.add(Decimal(token.replace(".", "")))
    return valores


def _numeros(texto):
    """Los valores absolutos de todas las cifras de un texto (lo que imprime un cuaderno)."""
    fuera = set()
    for t in NUMERO.findall(texto):
        try:
            fuera.update(abs(v) for v in _valores(t))
        except ArithmeticError:  # infinito o NaN
            pass
    return fuera


def cifras(texto):
    """Las cifras de «Qué debería salir» que tienen que salir también al ejecutar el cuaderno:
    [(tal como se escriben, valores posibles, es un orden de magnitud)]."""
    fuera = []
    texto = CODIGO.sub(" ", texto)
    for m in CIFRA.finditer(texto):
        if REFERENCIA.search(texto[:m.start()]):
            continue
        if m.group("simple") is not None:
            fuera.append((m.group(0), _valores(m.group(0).replace(",", ".")), False))
        else:
            exponente = int(m.group("exponente").translate(SUPERINDICE))
            fuera.append((m.group(0), {b * Decimal(10) ** exponente for b in _valores(m.group("base") or "1")}, True))
    return fuera


def _cuadra(valor, numeros):
    paso = Decimal(1).scaleb(valor.as_tuple().exponent)   # la última cifra escrita: 1, 0,1, 0,01…
    return any(abs(o - valor) <= paso / 2 for o in numeros)


def sin_salida(texto, salidas_):
    """Las cifras de un «Qué debería salir» que no aparecen en las salidas de un cuaderno ejecutado."""
    numeros = _numeros(salidas_)
    fuera = []
    for escrito, valores, magnitud in cifras(texto):
        if magnitud:
            if not any(v / 3 <= o <= v * 3 for v in valores for o in numeros):
                fuera.append(escrito)
        elif not any(_cuadra(v, numeros) for v in valores):
            fuera.append(escrito)
    return fuera
