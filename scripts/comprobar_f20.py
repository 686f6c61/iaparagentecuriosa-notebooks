#!/usr/bin/env python3
"""Comprueba los veinticuatro cuadernos de F20, con ZIP reproducible y ejecución real.

La serie F20 no usa la plantilla de la edición 1.1: el kit es la fuente de
código, pruebas y evidencia. Los 35 anteriores conservan sus propios controles.
"""
import argparse
import ast
import base64
import hashlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import zipfile
from urllib.parse import quote

import nbformat

ROOT = Path(__file__).resolve().parents[1]
FOLDER = ROOT / "Facsímil 20"
MANIFEST = json.loads((ROOT / "scripts/f20-manifest.json").read_text())


def verify(path, expected):
    data = path.read_bytes()
    assert hashlib.sha256(data).hexdigest() == expected["notebook_sha256"], path
    nb = nbformat.reads(data.decode("utf-8"), as_version=4)
    nbformat.validate(nb)
    assert len(nb.cells) == expected["cells"], path
    assert nb.cells[0].cell_type == "markdown"
    number = int(path.name[:2])
    assert f"capítulo {number}" in nb.cells[0].source
    assert f"https://iaparagentecuriosa.com/fasciculo-20/#capitulo-{number:02d}" in nb.cells[0].source
    code = [c for c in nb.cells if c.cell_type == "code"]
    assert all(c.execution_count is None and not c.outputs for c in code)
    trees = [ast.parse(c.source) for c in code]
    encoded = next(n.value for n in trees[0].body if isinstance(n, ast.Assign)
                   and isinstance(n.targets[0], ast.Name) and n.targets[0].id == "encoded")
    raw = base64.b64decode(ast.literal_eval(encoded), validate=True)
    assert hashlib.sha256(raw).hexdigest() == expected["kit_sha256"], path
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        assert archive.testzip() is None
        names = archive.namelist()
        assert len(names) == len(set(names))
        assert all(not Path(n).is_absolute() and ".." not in Path(n).parts for n in names)
        assert "Makefile" in names and "README.md" in names
        assert any(n.startswith("tests/") and n.endswith(".py") for n in names)
    calls = [[e.value for e in node.elts[:2]] for tree in trees for node in ast.walk(tree)
             if isinstance(node, ast.List) and len(node.elts) >= 2 and all(isinstance(e, ast.Constant) for e in node.elts[:2])]
    if number == 24:
        assert calls.index(["make", "validate"]) < calls.index(["make", "score"])
        assert ["make", "run"] not in calls
    else:
        assert ["make", "run"] in calls
    assert ["make", "test"] in [[e.value for e in n.elts[:2]] for t in trees for n in ast.walk(t)
                               if isinstance(n, ast.List) and len(n.elts) >= 2
                               and all(isinstance(e, ast.Constant) for e in n.elts[:2])]
    readme = (ROOT / "README.md").read_text()
    rel = quote(path.relative_to(ROOT).as_posix(), safe="/")
    assert f"https://colab.research.google.com/github/686f6c61/iaparagentecuriosa-notebooks/blob/main/{rel}" in readme
    assert f"https://raw.githubusercontent.com/686f6c61/iaparagentecuriosa-notebooks/main/{rel}" in readme
    return code


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ejecutar", action="store_true", help="ejecutar todas las celdas, en procesos aislados")
    args = parser.parse_args()
    assert len(MANIFEST) == 24 and {p.name for p in FOLDER.glob("*.ipynb")} == set(MANIFEST)
    assert sorted(int(n[:2]) for n in MANIFEST) == list(range(1, 25))
    for name, expected in sorted(MANIFEST.items()):
        code = verify(FOLDER / name, expected)
        if args.ejecutar:
            with tempfile.TemporaryDirectory(prefix="f20-ci-") as temp:
                script = Path(temp) / "run.py"
                # Mantener celdas separadas, tal y como haría el kernel.
                script.write_text("\n".join(f"exec(compile({c.source!r}, {name+':'+str(i)!r}, 'exec'), globals())"
                                            for i, c in enumerate(code)), encoding="utf-8")
                env = dict(__import__("os").environ, MPLBACKEND="Agg", TMPDIR=temp,
                           PYTHONDONTWRITEBYTECODE="1", OMP_NUM_THREADS="2", OPENBLAS_NUM_THREADS="2")
                subprocess.run([sys.executable, str(script)], cwd=temp, env=env, check=True, timeout=600)
        print(f"OK {name}: formato, ZIP, enlaces" + (", ejecución y pruebas" if args.ejecutar else ""), flush=True)


if __name__ == "__main__":
    main()
