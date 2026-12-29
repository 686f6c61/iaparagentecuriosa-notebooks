"""Comprueba los avisos portátiles del material mixto sin ejecutar código."""
import ast
import base64
import io
import json
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parents[1]
POLICY = "https://iaparagentecuriosa.com/licencia/"
paths = sorted((ROOT).glob("Facsímil */*.ipynb")) + [ROOT / "00-antes-de-empezar.ipynb"]
assert (ROOT / "LICENSE").read_bytes() == (ROOT / "LICENSES/MIT.txt").read_bytes()
assert "Creative Commons Attribution 4.0 International" in (ROOT / "LICENSES/CC-BY-4.0.txt").read_text()
assert "CC-BY-4.0" in (ROOT / "LICENSING.md").read_text()
for p in paths:
    nb = json.loads(p.read_bytes())
    scope = nb["metadata"]["facsimil_licencias"]
    assert scope["author"] == "686f6c61" and scope["policy"] == POLICY, p
    assert scope["original_code_spdx"] == "MIT" and scope["original_educational_content_spdx"] == "CC-BY-4.0", p
    first = "".join(nb["cells"][0]["source"])
    assert first.count("**Licencias y atribución:**") == 1 and POLICY in first, p
    assert "Los datos y otros recursos de terceros conservan sus avisos y condiciones" in first, p
    if p.parent.name.startswith("Facsímil ") and int(p.parent.name[-2:]) > 12:
        code = next(c for c in nb["cells"] if c["cell_type"] == "code")
        tree = ast.parse("".join(code["source"]))
        encoded = next(n.value for n in tree.body if isinstance(n, ast.Assign)
                       and isinstance(n.targets[0], ast.Name) and n.targets[0].id == "encoded")
        raw = base64.b64decode(ast.literal_eval(encoded), validate=True)
        with zipfile.ZipFile(io.BytesIO(raw)) as archive:
            notice = archive.read("LICENCIAS.md").decode()
            assert "CC-BY-4.0" in notice and "MIT" in notice and POLICY in notice, p
            assert "MIT License" in archive.read("LICENSE").decode(), p
            assert "[LICENCIAS.md](LICENCIAS.md)" in archive.read("README.md").decode(), p
print(f"{len(paths)} cuadernos: licencia, atribución y avisos de kits correctos.")
