#!/usr/bin/env python3
"""Comprueba formato y plantilla de la edición 1.1; valida también la documentación del catálogo completo: README, tabla de
capítulos y guía. Con --ejecutar, que corren y que la guía sigue diciendo lo que sale.

Uso:
  python scripts/comprobar.py                     comprobaciones rápidas (segundos)
  python scripts/comprobar.py --ejecutar          además ejecuta los cuadernos de la edición 1.1 de arriba abajo
  python scripts/comprobar.py --solo <cuaderno>…  solo esos (ruta con o sin .ipynb, o nombre de archivo);
                                                  no mira el README, la tabla ni la guía
  opciones:  --paralelismo N   --timeout SEGUNDOS

Las comprobaciones rápidas solo necesitan Python 3.12 o superior. Para --ejecutar hacen falta las dependencias
de los cuadernos (requirements.txt) y, además, nbclient e ipykernel (requirements-dev.txt).
"""
import argparse
import ast
import importlib.util
import io
import json
import os
import re
import sys
import tempfile
import time
import tokenize
import traceback
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts"))
import generar_readme  # noqa: E402
import generar_tabla  # noqa: E402
import generar_guia_laboratorios  # noqa: E402
import guia  # noqa: E402

VERSION, FECHA = "1.1", "2026-12-12"   # edición 1.1: coincide con la cita y la ficha de sus cuadernos
WEB = "https://iaparagentecuriosa.com/"
AVISOS_PERMITIDOS = []                 # avisos (Warnings) que se toleran en pantalla, por nombre de clase
# Texto sin tilde a propósito, por cuaderno (archivo sin .ipynb): el corpus del mini-GPT se lee letra a letra.
SIN_TILDE_A_PROPOSITO = {"04-mini-gpt-desde-cero": ["la atencion"]}

H2 = re.compile(r"(?m)^## (.+)$")
H3 = re.compile(r"(?m)^### (.+)$")
PALABRA = re.compile(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]{2,}")
ESCAPES = re.compile(r"\\(?:[0-7]{1,3}|x[0-9a-fA-F]{2}|u[0-9a-fA-F]{4}|U[0-9a-fA-F]{8}|N\{[^}]*\}|[\s\S])")
FSTRING_MIDDLE = getattr(tokenize, "FSTRING_MIDDLE", -1)   # no existe antes de Python 3.12
BYTES = re.compile(r'''^[A-Za-z]{0,2}[bB][\w]*['"]''')
BRUTA = re.compile(r'''^[A-Za-z]{0,2}[rR][\w]*['"]''')
CON_F = re.compile(r'''^[A-Za-z]{0,2}f['"]''')
CLAVE_JSON = re.compile(r'''"[\w\-]+"\s*:''')                # un par «"clave":» con dobles comillas: es JSON
CLAVE_DICT = re.compile(r'''^[\[{].*'[\w\-]+'\s*:''', re.S)  # ...o un diccionario volcado: empieza por { o [
COMILLAS = re.compile(r"""^[A-Za-z]{0,2}['"]{1,3}|['"]{1,3}$""")  # prefijo y comillas de una cadena
NEGRITA = re.compile(r"\*\*")
CURSIVA = re.compile(r"(?<!\*)\*(?!\*)")
DOLAR = re.compile(r"(?<!\\)\$")
CODIGO = re.compile(r"```.*?```|`[^`\n]*`", re.S)      # código en línea y en bloque: ahí los asteriscos no son cursiva
FORMULA = re.compile(r"\$\$.*?\$\$|\$[^$\n]*\$", re.S)  # LaTeX: aquí tampoco
PANTALLA = {"print", "set_title", "set_xlabel", "set_ylabel", "set_xticklabels", "set_yticklabels", "suptitle",
            "title", "text", "annotate", "legend", "bar_label", "xlabel", "ylabel"}
REGEX = {"compile", "match", "fullmatch", "search", "sub", "subn", "findall", "finditer", "split"}
AGUJA = {"startswith", "endswith", "replace", "split", "rsplit", "index", "find", "count"}
# Lo que un cuaderno no debería volver a contener.
PROHIBIDAS = [
    (re.compile(r"!\s*pip\s+install"), "comando de instalación (en Colab no hace falta)"),
    (re.compile(r"686f6c61\.dev"), "dominio antiguo de la web"),
    (re.compile(r"colab\.research\.google\.com/(?!github/686f6c61/iaparagentecuriosa-notebooks/|assets/)"),
     "enlace de Colab que no apunta a este repositorio"),
]
LIMITE_LINEAS = 45       # líneas de código por celda: más engorda la pantalla y cuesta seguirlo
PISTA = "*Pista:*"       # toda pista va así, al final del enunciado de su ejercicio (guia.ejercicios_de los enumera)
SIN_TILDE = str.maketrans("áéíóúÁÉÍÓÚüÜ", "aeiouAEIOUuU")
# Un comentario que trae todo esto es una línea de código comentada («# busqueda(SL, ML)»), no una frase.
CODIGO_COMENTADO = (ast.Call, ast.Subscript, ast.BinOp, ast.Compare, ast.Assign, ast.AugAssign, ast.For, ast.If,
                    ast.Return, ast.Lambda, ast.Dict, ast.List, ast.Tuple, ast.keyword, ast.JoinedStr)


def fuente(celda):
    s = celda["source"]
    return "".join(s) if isinstance(s, list) else s


# ------------------------------------------------------------------------------------------
# Texto visible de una celda de código (comentarios y cadenas), clasificado por el papel que juega
# ------------------------------------------------------------------------------------------

def _nombre(llamada):
    """Nombre de la función a la que se llama: print, set_title, search..."""
    if isinstance(llamada, ast.Call):
        f = llamada.func
        return f.attr if isinstance(f, ast.Attribute) else getattr(f, "id", "")
    return ""


def _es_patron(llamada):
    """La cadena es el patrón de una búsqueda con re, o la aguja de un replace/startswith/split..."""
    f = llamada.func if isinstance(llamada, ast.Call) else None
    return (_nombre(llamada) in REGEX and isinstance(f, ast.Attribute) and getattr(f.value, "id", "") == "re") or \
        _nombre(llamada) in AGUJA


def _clase(nodo, padres):
    """clave (p["accion"]), patron (re.search, .replace), pantalla (print, títulos), fstring o dato (una frase)."""
    p = padres.get(nodo)
    if p is None:
        return "dato"
    if isinstance(p, (ast.JoinedStr, ast.FormattedValue)):
        return "fstring"
    if isinstance(p, ast.Subscript) and p.slice is nodo:
        return "clave"
    if isinstance(p, ast.Dict) and nodo in p.keys:
        return "clave"
    if isinstance(p, ast.keyword):
        return "pantalla" if p.arg == "label" or _nombre(padres.get(p)) in PANTALLA else "dato"
    if isinstance(p, (ast.List, ast.Tuple, ast.Set)):
        return "pantalla" if _nombre(padres.get(p)) in PANTALLA else "dato"
    if isinstance(p, ast.Call) and p.func is not nodo:
        if _es_patron(p):
            return "patron"
        return "pantalla" if _nombre(p) in PANTALLA else "dato"
    return "dato"


def _clases(src):
    """[(desplazamiento inicial, clase)] de cada cadena constante de una celda."""
    try:
        arbol = ast.parse(src)
    except SyntaxError:
        return []
    lineas = src.splitlines(keepends=True)
    comienzos = [0]
    for linea in lineas:
        comienzos.append(comienzos[-1] + len(linea))
    padres = {}
    for nodo in ast.walk(arbol):
        for hijo in ast.iter_child_nodes(nodo):
            padres[hijo] = nodo
    out = []
    for nodo in ast.walk(arbol):
        if isinstance(nodo, ast.Constant) and isinstance(nodo.value, str):
            # col_offset cuenta bytes UTF-8, no caracteres
            out.append((comienzos[nodo.lineno - 1] + len(lineas[nodo.lineno - 1].encode()[:nodo.col_offset].decode()),
                        _clase(nodo, padres)))
    return sorted(out)


def trozos(src):
    """[(inicio, fin, tipo, clase)]: comentarios y cadenas de una celda de código, por posición de carácter.

    clase: clave (p["accion"]), estructura (JSON o diccionario volcado en una cadena), patron (re.search,
    .replace), pantalla (print, títulos), fstring o dato (una frase).

    tipo es «comentario» o «cadena». Las de bytes, las escritas en bruto (r"...", suelen ser patrones) y, con
    Python anterior a 3.12, los f-strings, no aparecen.
    """
    comienzos, pos = [], 0
    for linea in src.splitlines(keepends=True):
        comienzos.append(pos)
        pos += len(linea)
    tipos = {tokenize.COMMENT: "comentario", tokenize.STRING: "cadena", FSTRING_MIDDLE: "cadena"}
    fuera = []
    try:
        for tok in tokenize.generate_tokens(io.StringIO(src).readline):
            tipo = tipos.get(tok.type)
            if not tipo or not tok.string:
                continue
            if tipo == "cadena" and (BYTES.match(tok.string) or BRUTA.match(tok.string)
                                     or (FSTRING_MIDDLE == -1 and CON_F.match(tok.string))):
                continue
            fuera.append((comienzos[tok.start[0] - 1] + tok.start[1], comienzos[tok.end[0] - 1] + tok.end[1], tipo))
    except (tokenize.TokenError, IndentationError, SyntaxError, ValueError):
        return []  # magias o código a medias: las señala la ejecución
    por_clase = _clases(src)
    out = []
    for a, b, tipo in fuera:
        clase = next((c for off, c in por_clase if a <= off <= b), "dato") if tipo == "cadena" else "comentario"
        if tipo == "cadena":
            cuerpo = COMILLAS.sub("", src[a:b]).strip()
            # JSON o diccionario volcado en una cadena: sus claves no se tocan
            if CLAVE_JSON.search(cuerpo) or (cuerpo[:1] in "{[" and CLAVE_DICT.search(cuerpo)):
                clase = "estructura"
        out.append((a, b, tipo, clase))
    return out


def visible(src, cuaderno=None):
    """[(clase, texto)] con lo que una celda de código escribe y el alumno puede llegar a leer.

    Se queda con los comentarios, las cadenas que se enseñan (pantalla, f-strings) y los datos que son frases.
    Una cadena suelta de una palabra suele ser una clave o un identificador (p["accion"], "dificil"): no cuenta.
    `cuaderno` es el nombre del archivo sin .ipynb, para respetar SIN_TILDE_A_PROPOSITO.
    """
    out = []
    for a, b, tipo, clase in trozos(src):
        texto = ESCAPES.sub(" ", src[a:b])
        if cuaderno and any(x in texto for x in SIN_TILDE_A_PROPOSITO.get(cuaderno, ())):
            continue
        if tipo == "comentario" or clase in ("pantalla", "fstring") or \
                (clase == "dato" and len(PALABRA.findall(texto)) >= 2):
            out.append((clase, texto))
    return out


# ------------------------------------------------------------------------------------------
# Comprobaciones de un cuaderno
# ------------------------------------------------------------------------------------------

def cargar_tabla():
    """{palabra sin tilde: palabra correcta}, de scripts/palabras_con_tilde.txt."""
    tabla = {}
    for linea in (RAIZ / "scripts" / "palabras_con_tilde.txt").read_text(encoding="utf-8").splitlines():
        if linea.strip() and not linea.startswith("#"):
            sin, con = linea.split()
            tabla[sin] = con
    return tabla


def _identificantes(texto):
    """Los nombres de una línea de código comentada (llamadas, parámetros, variables), o None si el comentario es
    una frase. «# busqueda(SL, ML)» es código: sus nombres se escriben como en el código, sin tilde."""
    try:
        arbol = ast.parse(texto.lstrip("#").strip())
    except (SyntaxError, ValueError):
        return None
    if not any(isinstance(n, CODIGO_COMENTADO) for n in ast.walk(arbol)):
        return None
    return ({n.id for n in ast.walk(arbol) if isinstance(n, ast.Name)} |
            {n.arg for n in ast.walk(arbol) if isinstance(n, (ast.arg, ast.keyword))} - {None})


def identificadores_de(celdas):
    """Los nombres que usa el código de un cuaderno: funciones, parámetros, variables e importaciones."""
    fuera = set()
    for c in celdas:
        if c["cell_type"] != "code":
            continue
        try:
            arbol = ast.parse(fuente(c))
        except SyntaxError:
            continue
        fuera |= {n.id for n in ast.walk(arbol) if isinstance(n, ast.Name)}
        fuera |= {n.arg for n in ast.walk(arbol) if isinstance(n, ast.arg)}
        fuera |= {n.name for n in ast.walk(arbol) if isinstance(n, (ast.FunctionDef, ast.ClassDef))}
        fuera |= {(n.asname or n.name).split(".")[0] for n in ast.walk(arbol) if isinstance(n, ast.alias)}
    return fuera


def sin_tildes(src, tabla, cuaderno=None, identificadores=frozenset()):
    """[(palabra, corrección)]: palabras sin tilde en el texto visible de una celda. Los nombres de código
    comentado no cuentan («# evalua(…)» llama a la función evalua, no pide una tilde)."""
    patron = re.compile(r"(?<!\w)(" + "|".join(sorted(tabla, key=len, reverse=True)) + r")(?!\w)", re.I)
    fuera = []
    for clase, texto in visible(src, cuaderno):
        nombres = _identificantes(texto) if clase == "comentario" else None

        def es_nombre(palabra):
            return bool(nombres) and palabra in nombres and palabra in identificadores
        for m in patron.finditer(texto):
            if not es_nombre(m.group(0)):
                fuera.append((m.group(0), tabla[m.group(0).lower()]))
        for m in re.finditer(r"(?<!\w)mas(?!\w)", texto, re.I):
            if es_nombre("mas"):
                continue
            # «mas» sin tilde solo es correcto como conjunción («pero»), entre comas o al principio o al final
            if texto[:m.start()].rstrip()[-1:] not in ("", ",", ";") or texto[m.end():].lstrip()[:1] not in ("", ",", ";"):
                fuera.append((m.group(0), "más"))
        for m in re.finditer(r"(?<!\w)QUE(?!\w)", texto):
            if not es_nombre("QUE"):
                fuera.append(("QUE", "QUÉ"))
    return fuera


def tildes_de_mas(src, identificadores):
    """[(con tilde, como es de verdad)]: nombres de código comentado escritos con tilde («# búsqueda(…)», cuando
    la función es busqueda). Al descomentarlos, el alumno recibiría un NameError."""
    planos = {}
    for nombre in identificadores:
        planos.setdefault(nombre.translate(SIN_TILDE), nombre)
    fuera = []
    for clase, texto in visible(src):
        nombres = _identificantes(texto) if clase == "comentario" else None
        fuera += [(n, planos[n.translate(SIN_TILDE)]) for n in sorted(nombres or ())
                  if n not in identificadores and n.translate(SIN_TILDE) in planos]
    return fuera


def _posicion_bloques(portada):
    """Orden en que aparecen en la portada los bloques de generar_readme.BLOQUES."""
    bloques = [b.strip() for b in H3.findall(portada)]
    return [bloques.index(b) if b in bloques else -1 for b in generar_readme.BLOQUES]


def _posicion_cierres(celdas):
    """(ejercicios, errores comunes, qué te llevas): posición de cada cierre entre los epígrafes «## N. …»."""
    secciones = [s.strip() for c in celdas for s in H2.findall(fuente(c))]
    ejercicios = next((k for k, s in enumerate(secciones)
                       if re.fullmatch(r"\d+\. (?:" + "|".join(guia.CIERRES) + ")", s)), None)
    return ejercicios, _posicion(secciones, "Errores comunes"), _posicion(secciones, "Qué te llevas")


def _posicion(secciones, titulo):
    return next((k for k, s in enumerate(secciones) if re.fullmatch(r"\d+\. " + titulo, s)), None)


def _formato_markdown(texto):
    """[(qué se cuenta, cuántos marcadores)] de negritas, cursivas y $, sin mirar el código ni los caracteres escapados."""
    limpio = CODIGO.sub("", texto).replace("\\*", "").replace("\\$", "")
    return (("negritas", len(NEGRITA.findall(limpio))),
            ("cursivas", len(CURSIVA.findall(FORMULA.sub("", limpio).replace("**", "")))),
            ("$ de fórmula", len(DOLAR.findall(limpio))))


def comprobar_cuaderno(ruta, tabla):
    """Lista de problemas de un cuaderno."""
    rel = str(ruta.relative_to(RAIZ))
    mal = []
    try:
        nb = json.loads(ruta.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        return [f"{rel}: no es JSON válido ({e})"]
    celdas = nb.get("cells", [])
    if not celdas:
        return [f"{rel}: no tiene celdas"]
    ids = [c.get("id") for c in celdas]
    if any(not i for i in ids):
        mal.append(f"{rel}: hay celdas sin id")
    if len(set(ids)) != len(ids):
        mal.append(f"{rel}: ids de celda repetidos")
    mal += [f"{rel} [{i}]: celda vacía" for i, c in enumerate(celdas) if not fuente(c).strip()]
    try:
        import nbformat
        try:
            nbformat.validate(nb)
        except nbformat.ValidationError as e:
            mal.append(f"{rel}: no pasa la validación de nbformat ({str(e).splitlines()[0][:120]})")
    except ImportError:
        pass

    # Portada (celda 0), cita (celda 1) y cierres
    portada = fuente(celdas[0]) if celdas[0]["cell_type"] == "markdown" else ""
    if not portada.startswith("# "):
        mal.append(f"{rel}: la celda 0 no es una portada de markdown con «# Título»")
    esperado = generar_readme.enlace_colab(rel)
    if f"]({esperado})" not in portada:
        mal.append(f"{rel}: a la portada le falta la insignia «Abrir en Colab» apuntando a {esperado}")
    pos = _posicion_bloques(portada)
    for bloque, k in zip(generar_readme.BLOQUES, pos):
        if k < 0:
            mal.append(f"{rel}: a la portada le falta «### {bloque}»")
    presentes = [k for k in pos if k >= 0]
    if presentes != sorted(presentes):
        mal.append(f"{rel}: los bloques de la portada no están en el orden {generar_readme.BLOQUES}")
    cita = fuente(celdas[1]) if len(celdas) > 1 and celdas[1]["cell_type"] == "markdown" else ""
    ficha = f"Web del facsímil: {WEB} · Autor: @686f6c61 · Fecha: {FECHA} · Versión: {VERSION}"
    if not cita.startswith("> ") or ficha not in cita:
        mal.append(f"{rel}: la celda 1 debe ser la cita con «{ficha}»")
    ejercicios, errores, lleva = _posicion_cierres(celdas)
    if ejercicios is None or errores is None or lleva is None:
        mal.append(f"{rel}: faltan cierres («Pruébalo tú», «Errores comunes», «Qué te llevas»)")
    elif not ejercicios < errores < lleva:
        mal.append(f"{rel}: los cierres no van en el orden ejercicios → errores comunes → qué te llevas")
    final = fuente(celdas[-1]) + fuente(celdas[-2])
    if f"**Fecha:** {FECHA}" not in final or f"**Versión:** {VERSION}" not in final:
        mal.append(f"{rel}: la ficha final no lleva fecha {FECHA} y versión {VERSION}")

    # Texto: prohibiciones, formato del markdown, tildes del código, dependencias, celdas largas
    identificadores = identificadores_de(celdas)
    for i, c in enumerate(celdas):
        texto = fuente(c)
        for patron, porque in PROHIBIDAS:
            if patron.search(texto):
                mal.append(f"{rel} [{i}]: {porque}: «{patron.search(texto).group(0)[:60]}»")
        if c["cell_type"] == "markdown":
            for nombre, n in _formato_markdown(texto):
                if n % 2:
                    mal.append(f"{rel} [{i}]: número impar de {nombre}")
        elif c["cell_type"] == "code":
            lineas = len(texto.split("\n")) - texto.endswith("\n")
            if lineas > LIMITE_LINEAS:
                mal.append(f"{rel} [{i}]: celda de código de {lineas} líneas (máximo {LIMITE_LINEAS}): pártela "
                           "donde acaba una definición o empieza un experimento")
            faltan = sin_tildes(texto, tabla, ruta.stem, identificadores)
            if faltan:
                mal.append(f"{rel} [{i}]: sin tilde en el código: " +
                           ", ".join(f"«{a}» → «{b}»" for a, b in faltan[:8]) + (" …" if len(faltan) > 8 else ""))
            de_mas = tildes_de_mas(texto, identificadores)
            if de_mas:
                mal.append(f"{rel} [{i}]: código comentado con tilde de más: " +
                           ", ".join(f"«{a}» es «{b}»" for a, b in de_mas[:6]))

    # Ejercicios: todos con pista
    ejercicios = guia.ejercicios_de(celdas)
    if not ejercicios:
        mal.append(f"{rel}: «Pruébalo tú» no tiene ejercicios (una lista que empiece en la columna 0)")
    for ejercicio in ejercicios:
        if PISTA not in ejercicio:
            mal.append(f"{rel}: al ejercicio «{' '.join(ejercicio.split())[:50]}…» le falta la pista («{PISTA} …», "
                       "comprobada ejecutando)")
    primera = next((i for i, c in enumerate(celdas) if c["cell_type"] == "code"), None)
    if primera is None:
        mal.append(f"{rel}: no tiene celdas de código")
    else:
        try:
            reales = generar_readme.leer(ruta)["paquetes"]
        except ValueError as e:
            reales, mal = None, mal + [f"{rel}: {e}"]
        declaradas = re.search(r"(?m)^# Necesita: (.*)$", fuente(celdas[primera]))
        if reales is not None:
            if not declaradas:
                mal.append(f"{rel} [{primera}]: la primera celda de código no declara sus dependencias («# Necesita:»)")
            else:
                # «# Necesita: numpy, matplotlib» o «# Necesita: nada (solo la biblioteca estándar)»
                puestas = [p for p in re.findall(r"[\w\-]+", re.sub(r"\(.*?\)", "", declaradas.group(1)))
                           if p != "nada"]
                if sorted(puestas) != sorted(reales):
                    mal.append(f"{rel} [{primera}]: declara {puestas or 'solo biblioteca estándar'} e importa "
                               f"{reales or 'solo biblioteca estándar'}")
    return mal


# ------------------------------------------------------------------------------------------
# Ejecución
# ------------------------------------------------------------------------------------------

def ejecutar_uno(args):
    """Ejecuta un cuaderno en un kernel limpio: (ruta relativa, problemas, segundos)."""
    ruta, timeout = args
    rel = str(ruta.relative_to(RAIZ))
    from nbclient import NotebookClient
    from nbclient.exceptions import CellExecutionError, CellTimeoutError, DeadKernelError
    from nbformat import NO_CONVERT, read

    nb = read(str(ruta), as_version=NO_CONVERT)
    problemas, t0 = [], time.perf_counter()
    with tempfile.TemporaryDirectory(prefix="comprobar_") as trabajo:
        cliente = NotebookClient(nb, timeout=timeout, kernel_name="python3", resources={"metadata": {"path": trabajo}})
        try:
            cliente.execute()
        except (CellExecutionError, CellTimeoutError, DeadKernelError) as e:
            problemas.append(str(e).splitlines()[-1][:200] if str(e) else type(e).__name__)
        except Exception as e:  # noqa: BLE001
            problemas.append("".join(traceback.format_exception(e))[-400:])
    avisos = set()
    for i, celda in enumerate(nb.cells):
        if celda.cell_type != "code":
            continue
        for o in celda.get("outputs", []):
            if o.get("output_type") == "error":
                problemas.insert(0, f"[{i}] {o.get('ename')}: {str(o.get('evalue'))[:160]}")
            if o.get("output_type") == "stream" and o.get("name") == "stderr":
                for m in re.finditer(r"(?m)^\s*(?:\S*/)?(\w+Warning): (.*)", "".join(o.get("text", ""))):
                    if m.group(1) not in AVISOS_PERMITIDOS:
                        avisos.add(f"[{i}] {m.group(1)}: {m.group(2)[:100]}")
    # La guía: las cifras de «Qué debería salir» de este cuaderno tienen que salir de verdad.
    texto_guia = guia.leer_guia() if not problemas else None
    seccion = next((s for s in guia.secciones(texto_guia) if s["ruta"] == rel), None) if texto_guia else None
    if seccion and "Qué debería salir" in seccion["partes"]:
        fuera = guia.sin_salida(seccion["partes"]["Qué debería salir"], guia.salidas(nb))
        if fuera:
            problemas.append("guía: «Qué debería salir» cita cifras que no salen al ejecutarlo: " +
                             ", ".join(f"«{c}»" for c in fuera[:6]) + (" …" if len(fuera) > 6 else ""))
    return rel, problemas + sorted(avisos), round(time.perf_counter() - t0, 1)


def ejecutar(paralelismo, timeout, rutas):
    """Ejecuta los cuadernos a la vez: [(ruta, problemas, segundos)]."""
    for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
        os.environ.setdefault(v, "2")
    os.environ.setdefault("PYDEVD_DISABLE_FILE_VALIDATION", "1")  # ipykernel arranca el depurador y ensucia stderr
    rutas = sorted(rutas)
    # Los kernels escriben en stderr avisos propios («Kernel is running over TCP without encryption») que no
    # son de los cuadernos: se apartan. Lo que imprimen las celdas llega por otro canal y se sigue mirando.
    guardado = os.dup(2)
    try:
        with open(os.devnull, "w") as agujero, ProcessPoolExecutor(max_workers=paralelismo) as pool:
            os.dup2(agujero.fileno(), 2)
            try:
                resultados = [f.result() for f in as_completed([pool.submit(ejecutar_uno, (r, timeout)) for r in rutas])]
            finally:
                os.dup2(guardado, 2)
    finally:
        os.close(guardado)
    return sorted(resultados)


def _resolver(nombre):
    """La ruta de un cuaderno pedido con --solo: relativa a la carpeta actual o a la raíz, con o sin .ipynb."""
    for base in (Path.cwd(), RAIZ):
        for sufijo in (".ipynb", ""):
            ruta = (base / (nombre + sufijo)).resolve()
            if ruta.is_file():
                return ruta
    parecidos = [p for p in generar_readme.rutas() if p.name == nombre or p.stem == nombre]
    if len(parecidos) == 1:
        return parecidos[0]
    raise SystemExit(f"--solo: no encuentro «{nombre}» (prueba con la ruta desde la raíz del repositorio)")


def main():
    analizador = argparse.ArgumentParser(description="Comprueba los cuadernos del repositorio.")
    analizador.add_argument("--ejecutar", action="store_true", help="ejecuta también los cuadernos de la edición 1.1")
    analizador.add_argument("--solo", nargs="+", metavar="CUADERNO",
                            help="comprueba solo estos cuadernos (ruta con o sin .ipynb, o nombre de archivo)")
    analizador.add_argument("--paralelismo", type=int, default=min(4, os.cpu_count() or 1))
    analizador.add_argument("--timeout", type=int, default=600, help="segundos de espera por celda al ejecutar")
    args = analizador.parse_args()
    if sys.version_info < (3, 12):
        print("Aviso: con Python anterior a 3.12 no se revisan los f-strings ni las cadenas en bruto.")
    rutas = [_resolver(n) for n in args.solo] if args.solo else generar_readme.rutas()
    tabla = cargar_tabla()
    problemas = [m for ruta in rutas for m in comprobar_cuaderno(ruta, tabla)]
    if not args.solo:
        problemas += ["README: " + m for m in generar_readme.problemas()]
        problemas += ["tabla: " + m for m in generar_tabla.problemas()]
        problemas += ["guía autónoma: " + m for m in generar_guia_laboratorios.problemas()]
        texto_guia = guia.leer_guia()
        if texto_guia is None:
            problemas.append("guía: falta docs/GUIA-DOCENTE.md")
        else:
            problemas += ["guía: " + m for m in guia.problemas(texto_guia, [f for f in map(guia.ficha, rutas) if f])]
    que = "Formato, plantilla, tildes, pistas, enlaces, dependencias, README, tabla de capítulos y guía"
    if problemas:
        print(f"{len(problemas)} problema{'s' if len(problemas) != 1 else ''}:")
        for m in problemas:
            print("  -", m)
    else:
        n = len(rutas)
        print(f"{que}: bien en {n} cuaderno{'s' if n != 1 else ''}.")
    if args.ejecutar:
        if importlib.util.find_spec("nbclient") is None or importlib.util.find_spec("ipykernel") is None:
            raise SystemExit("Para --ejecutar hacen falta nbclient e ipykernel:  pip install -r requirements-dev.txt")
        resultados = ejecutar(args.paralelismo, args.timeout, rutas)
        for rel, ms, t in resultados:
            print(f"{'FALLA ' if ms else 'OK    '}{t:>7.1f} s  {rel}" + "".join(f"\n         {m}" for m in ms))
        print(f"Ejecución: {sum(1 for _, ms, _ in resultados if not ms)} de {len(resultados)} cuadernos terminan "
              f"sin errores ni avisos.")
        problemas += [f"{rel}: {m}" for rel, ms, _ in resultados for m in ms]
    raise SystemExit(1 if problemas else 0)


if __name__ == "__main__":
    main()
